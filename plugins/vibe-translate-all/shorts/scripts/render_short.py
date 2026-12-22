#!/usr/bin/env python3
"""
Render one short in a single FFmpeg pass (no Remotion / Node / Chrome):
  source video  ->  face-aware 9:16 framing (plan.json)  ->  static bilingual subtitles (ASS)
  ->  1080x1920 H.264 High + AAC 192k, loudness -14 LUFS.

Subtitles: one block at a time, English on top, Korean below, bottom of the frame,
no animation. Korean = Noto Sans CJK KR Bold, English = Inter Bold (both bundled in ../fonts).
Text is used exactly as given in segments.json (from the confirmed _이중자막.srt).

Usage:
  python render_short.py --video V --segments segments.json --plan plan.json --id 1 \
      --fonts-dir ../fonts --workdir TMP --output OUT.mp4 [--force]
Exit codes: 0 ok, 1 error, 3 output exists (ask before overwriting).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

OUT_W, OUT_H = 1080, 1920


def ass_time(ms):
    cs = max(0, int(round(ms / 10)))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def ass_text(t):
    # keep the words as they are; only neutralise characters that ASS treats as commands
    return t.replace("\\", "\uff3c").replace("{", "\uff5b").replace("}", "\uff5d").replace("\n", " ")


def write_ass(path, captions):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {OUT_W}
PlayResY: {OUT_H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Bi,Noto Sans CJK KR,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,2,60,60,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for c in captions:
        parts = []
        if c.get("en"):
            parts.append("{\\fnInter\\fs46}" + ass_text(c["en"]))
        if c.get("ko"):
            parts.append("{\\fnNoto Sans CJK KR\\fs52}" + ass_text(c["ko"]))
        if not parts:
            continue
        lines.append(f"Dialogue: 0,{ass_time(c['startMs'])},{ass_time(c['endMs'])},Bi,,0,0,0,,"
                     + "\\N".join(parts))
    with open(path, "w", encoding="utf-8-sig") as f:
        f.write(head + "\n".join(lines) + "\n")


def piecewise(shots, key):
    """if(lt(t,t1),v0,if(lt(t,t2),v1,...)) for crop x."""
    expr = str(shots[-1][key])
    for sh in reversed(shots[:-1]):
        expr = f"if(lt(t,{sh['t1']:.3f}),{sh[key]},{expr})"
    return expr


def build_filter(shots, W, H):
    cw = min(int(H * 9 / 16) // 2 * 2, W // 2 * 2)
    crop_shots = [s for s in shots if s["mode"] == "crop"]
    fit_shots = [s for s in shots if s["mode"] != "crop"]
    fit_chain = (
        "split=2[fb][ff];"
        f"[fb]scale={OUT_W // 4}:{OUT_H // 4}:force_original_aspect_ratio=increase,"
        f"crop={OUT_W // 4}:{OUT_H // 4},gblur=sigma=12,eq=brightness=-0.12,"
        f"scale={OUT_W}:{OUT_H},setsar=1[fbg];"
        f"[ff]scale={OUT_W}:{OUT_H}:force_original_aspect_ratio=decrease,setsar=1[ffg];"
        "[fbg][ffg]overlay=(W-w)/2:(H-h)/2"
    )
    x_expr = piecewise(crop_shots if crop_shots else shots, "x")
    crop_chain = f"crop=w={cw}:h={H}:x='{x_expr}':y=0,scale={OUT_W}:{OUT_H},setsar=1"

    if not fit_shots:
        return f"[0:v]{crop_chain}[base]"
    if not crop_shots:
        return f"[0:v]{fit_chain}[base]"
    # mixed: crop windows only where a face was found; fit elsewhere
    x_expr = piecewise(shots, "x")
    crop_chain = f"crop=w={cw}:h={H}:x='{x_expr}':y=0,scale={OUT_W}:{OUT_H},setsar=1"
    enable = "+".join(f"gte(t,{s['t0']:.3f})*lt(t,{s['t1']:.3f})" for s in crop_shots)
    return (f"[0:v]split=2[va][vb];[va]{crop_chain}[crp];[vb]{fit_chain}[fit];"
            f"[fit][crp]overlay=0:0:enable='{enable}'[base]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--segments", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--id", required=True, type=int)
    ap.add_argument("--fonts-dir", required=True)
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--preset", default="medium")
    args = ap.parse_args()

    out = os.path.abspath(args.output)
    if os.path.exists(out) and not args.force:
        print(json.dumps({"status": "exists", "output": out}, ensure_ascii=False))
        sys.exit(3)

    seg = next((s for s in json.load(open(args.segments, encoding="utf-8"))["segments"]
                if int(s["id"]) == args.id), None)
    if seg is None:
        sys.exit(f"segment {args.id} not in segments.json")
    plan = json.load(open(args.plan, encoding="utf-8"))
    W, H = plan["source"]["w"], plan["source"]["h"]
    shots = plan["segments"][str(args.id)]["shots"]

    # work inside workdir with relative names, so FFmpeg filter paths never need escaping
    wd = os.path.abspath(args.workdir)
    os.makedirs(os.path.join(wd, "fonts"), exist_ok=True)
    for f in os.listdir(args.fonts_dir):
        if f.lower().endswith((".otf", ".ttf")):
            dst = os.path.join(wd, "fonts", f)
            if not os.path.exists(dst):
                shutil.copy2(os.path.join(args.fonts_dir, f), dst)
    ass_name = f"sub_{args.id:02d}.ass"
    write_ass(os.path.join(wd, ass_name), seg["captions"])

    graph = build_filter(shots, W, H) + f";[base]subtitles={ass_name}:fontsdir=fonts[v]"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    part = out[:-4] + ".part.mp4"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-ss", f"{seg['start']:.3f}", "-t", f"{seg['duration']:.3f}", "-i", os.path.abspath(args.video),
           "-filter_complex", graph, "-map", "[v]", "-map", "0:a:0?",
           "-c:v", "libx264", "-preset", args.preset, "-crf", "18", "-maxrate", "14M", "-bufsize", "24M",
           "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p",
           "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", part]
    r = subprocess.run(cmd, cwd=wd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        if os.path.exists(part):
            os.remove(part)
        print(json.dumps({"status": "failed", "stderr": r.stderr[-2000:], "filter": graph}, ensure_ascii=False))
        sys.exit(1)
    os.replace(part, out)

    pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                         "stream=codec_type,codec_name,width,height:format=duration,size", "-of", "json", out],
                        capture_output=True, text=True, encoding="utf-8")
    info = json.loads(pr.stdout)
    print(json.dumps({"status": "ok", "output": out,
                      "duration": round(float(info["format"]["duration"]), 2),
                      "size_mb": round(int(info["format"]["size"]) / 1048576, 1),
                      "streams": info["streams"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
