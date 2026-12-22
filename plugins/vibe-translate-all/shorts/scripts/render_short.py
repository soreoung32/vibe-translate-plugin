#!/usr/bin/env python3
"""
Render one short in a single FFmpeg pass (no Remotion / Node / Chrome):
  source video  ->  face-aware 9:16 framing (plan.json)  ->  static bilingual subtitles (ASS)
  ->  1080x1920 H.264 High + AAC 192k, loudness -14 LUFS.

Subtitles: one block at a time, two languages (default English on top, Korean below;
any pair with --top / --bottom), bottom of the frame, no animation. Fonts come from
../fonts (Inter, Noto Sans CJK KR/JP/TC, Noto Sans <script>); see ../languages.json.
Text is used exactly as given in segments.json (confirmed _이중자막.srt and
/multi-language SRTs); only line breaks are chosen for the vertical frame.

Usage:
  python render_short.py --video V --segments segments.json --plan plan.json --id 1 \
      --fonts-dir ../fonts --workdir TMP --output OUT.mp4 [--top french --bottom english] [--force]
Exit codes: 0 ok, 1 error, 2 subtitle text missing for a language, 3 output exists (ask before overwriting).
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


HERE = os.path.dirname(os.path.abspath(__file__))
TEXT_W = OUT_W - 2 * 60          # usable subtitle width (MarginL/R = 60)
BREAK_AFTER = set("、，。！？!?」』）)・；;：:…　 ")


def load_languages(path):
    return {L["id"]: L for L in json.load(open(path, encoding="utf-8"))["languages"]}


def load_coverage(fonts_dir):
    """{family: {"em": float, "ranges": [[lo, hi], ...] or None}} from fonts/coverage.json."""
    p = os.path.join(fonts_dir, "coverage.json")
    if not os.path.exists(p):
        return {}
    return json.load(open(p, encoding="utf-8"))["fonts"]


def covers(cov, fam, ch):
    rng = (cov.get(fam) or {}).get("ranges")
    if rng is None:             # CJK fonts (KR/JP/TC): treated as covering everything we show
        return True
    cp = ord(ch)
    lo, hi = 0, len(rng) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if cp < rng[mid][0]:
            hi = mid - 1
        elif cp > rng[mid][1]:
            lo = mid + 1
        else:
            return True
    return False


def font_runs(text, fam, size, cov, fallback="Inter"):
    """Split text into runs: the language's font, and Inter for Latin letters, digits and
    punctuation the script font does not have (e.g. 'YouTube' inside a Hindi line).
    Inter runs get the size that matches the script font's letter size (libass scales
    each font by its own line height). Spaces stay with the current run."""
    em = lambda f: (cov.get(f) or {}).get("em") or 0.7
    fb_size = max(1, round(size * em(fam) / em(fallback)))
    out, cur = [], None
    for ch in text:
        if ch.isspace() and cur is not None:
            f = cur
        elif covers(cov, fam, ch) or not covers(cov, fallback, ch):
            f = fam
        else:
            f = fallback
        if f != cur:
            out.append("{\\fn" + f + "\\fs" + str(size if f == fam else fb_size) + "}")
            cur = f
        out.append(ch)
    return "".join(out)


def char_w(ch):
    return 0.55 if ord(ch) < 0x2E80 else 1.0


def split_nospace(line, size):
    """Japanese / Chinese lines have no spaces, so the renderer cannot wrap them.
    Keep the subtitle file's own line breaks, and split a line that is wider than the
    vertical frame into even parts, preferably after punctuation. Words are not changed."""
    max_units = TEXT_W / size
    width = sum(char_w(c) for c in line)
    if width <= max_units:
        return [line]
    parts = int(width // max_units) + 1
    target = width / parts
    res, cur, cw = [], "", 0.0
    for i, ch in enumerate(line):
        cur += ch
        cw += char_w(ch)
        rest = line[i + 1:]
        if len(res) < parts - 1 and rest:
            if (cw >= target - 3 and ch in BREAK_AFTER) or cw >= target + 0.5:
                res.append(cur)
                cur, cw = "", 0.0
    if cur:
        res.append(cur)
    return res


def ass_text(t):
    # keep the words as they are; only neutralise characters that ASS treats as commands
    return t.replace("\\", "\uff3c").replace("{", "\uff5b").replace("}", "\uff5d").replace("\n", " ")


def caption_text(c, L):
    t = (c.get("texts") or {}).get(L["id"])
    if t is None:  # segments made before languages existed: en / ko only
        key = {"english": "en", "korean": "ko"}.get(L["id"])
        v = c.get(key) if key else None
        return {"text": v, "lines": [v]} if v else None
    return t


def write_ass(path, captions, top, bottom, langs, cov):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {OUT_W}
PlayResY: {OUT_H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Bi,Noto Sans CJK KR,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,2,60,60,300,-1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events, missing = [], []
    for c in captions:
        parts = []
        for lid in (top, bottom):
            L = langs[lid]
            t = caption_text(c, L)
            if not t or not t.get("text"):
                missing.append(f"{lid} @ SRT {c.get('srt_index')}")
                continue
            if L.get("nospace"):
                rows = [r for line in t["lines"] for r in split_nospace(line, L["size"])]
            else:
                rows = [t["text"]]
            parts.append("\\N".join(font_runs(ass_text(r), L["font"], L["size"], cov) for r in rows))
        if not parts:
            continue
        events.append(f"Dialogue: 0,{ass_time(c['startMs'])},{ass_time(c['endMs'])},Bi,,0,0,0,,"
                      + "\\N".join(parts))
    with open(path, "w", encoding="utf-8-sig") as f:
        f.write(head + "\n".join(events) + "\n")
    return missing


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
    ap.add_argument("--top", default="english", help="language id shown on top (languages.json)")
    ap.add_argument("--bottom", default="korean", help="language id shown below")
    ap.add_argument("--languages", default=os.path.join(HERE, "..", "languages.json"))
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
    ass_name = f"sub_{args.id:02d}_{args.top}-{args.bottom}.ass"
    langs = load_languages(args.languages)
    for lid in (args.top, args.bottom):
        if lid not in langs:
            sys.exit(f"unknown language id '{lid}' (see languages.json)")
    missing = write_ass(os.path.join(wd, ass_name), seg["captions"], args.top, args.bottom,
                        langs, load_coverage(args.fonts_dir))
    if missing:
        print(json.dumps({"status": "missing_text", "missing": missing[:20],
                          "hint": "run add_languages.py with this pair before make_segments.py"},
                         ensure_ascii=False))
        sys.exit(2)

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
