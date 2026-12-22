#!/usr/bin/env python3
"""
Parse a vibe-translate dual subtitle file (<title>_이중자막.srt) and check that it
matches the source video. Read-only: never modifies the SRT or the video.

Block layout produced by vibe-translate:
    N
    HH:MM:SS,mmm --> HH:MM:SS,mmm
    한국어 줄 (1-2 lines, contain Hangul)
    English line(s) (1+ lines, no Hangul)

Usage:
    python3 parse_srt.py --srt FILE --video FILE --output blocks.json

Exit codes: 0 = ok, 2 = mismatch / unusable subtitles (stop and tell the user), 1 = usage error.
"""
import argparse
import json
import re
import subprocess
import sys

HANGUL = re.compile(r"[\uac00-\ud7a3\u3131-\u318e]")
TIME = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")


def to_ms(h, m, s, ms):
    return ((int(h) * 60 + int(m)) * 60 + int(s)) * 1000 + int(ms.ljust(3, "0")[:3])


def parse(path):
    text = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n").replace("\r", "\n")
    raw_blocks = [b for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    blocks, problems = [], []
    for pos, raw in enumerate(raw_blocks):
        lines = [l for l in raw.split("\n")]
        # find the timing line (normally line 2)
        ti = next((k for k, l in enumerate(lines[:3]) if TIME.search(l)), None)
        if ti is None:
            problems.append(f"block #{pos + 1}: no timing line")
            continue
        m = TIME.search(lines[ti])
        start = to_ms(*m.groups()[:4])
        end = to_ms(*m.groups()[4:])
        body = [l.strip() for l in lines[ti + 1:] if l.strip()]
        ko, en = [], []
        k = 0
        while k < len(body) and HANGUL.search(body[k]):
            ko.append(body[k])
            k += 1
        en = body[k:]
        label = lines[0].strip() if ti == 1 else str(pos + 1)
        if not ko:
            problems.append(f"block {label}: no Korean line")
        if not en:
            problems.append(f"block {label}: no English line")
        if any(HANGUL.search(l) for l in en):
            problems.append(f"block {label}: Korean text after English lines")
        if end <= start:
            problems.append(f"block {label}: end <= start")
        blocks.append({
            "pos": len(blocks),            # 0-based position, used for segment selection
            "srt_index": label,            # number written in the SRT
            "startMs": start,
            "endMs": end,
            "ko": " ".join(ko),            # text kept exactly; only line breaks joined
            "en": " ".join(en),
            "ko_lines": ko,
            "en_lines": en,
        })
    return blocks, problems


def probe_duration(video):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
        capture_output=True, text=True,
    )
    try:
        return float(out.stdout.strip().split(",")[0]) * 1000
    except ValueError:
        return None


def silences(video, noise_db=-35, min_d=0.4):
    """Return list of (startMs, endMs) silent intervals via ffmpeg silencedetect."""
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn", "-map", "0:a:0",
         "-af", f"silencedetect=noise={noise_db}dB:d={min_d}", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    res, cur = [], None
    for line in out.stderr.splitlines():
        m = re.search(r"silence_start:\s*(-?[\d.]+)", line)
        if m:
            cur = float(m.group(1)) * 1000
        m = re.search(r"silence_end:\s*([\d.]+)", line)
        if m and cur is not None:
            res.append((max(0.0, cur), float(m.group(1)) * 1000))
            cur = None
    if cur is not None:
        res.append((cur, float("inf")))
    return res, out.returncode


def speech_ratio(blocks, sil, offset_ms, dur_ms):
    """Fraction of subtitle-covered time that is NOT silent, with subtitles shifted by offset."""
    total = spoken = 0.0
    for b in blocks:
        s = max(0.0, b["startMs"] + offset_ms)
        e = min(dur_ms, b["endMs"] + offset_ms)
        if e <= s:
            continue
        silent = sum(max(0.0, min(e, se) - max(s, ss)) for ss, se in sil)
        total += e - s
        spoken += (e - s) - silent
    return spoken / total if total else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--srt", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--no-audio-check", action="store_true")
    args = ap.parse_args()

    reasons, warnings = [], []
    blocks, problems = parse(args.srt)
    if not blocks:
        reasons.append("SRT has no usable subtitle blocks")
    if problems:
        reasons.extend(problems[:20])
        if len(problems) > 20:
            reasons.append(f"... and {len(problems) - 20} more block problems")

    for a, b in zip(blocks, blocks[1:]):
        if b["startMs"] < a["startMs"]:
            reasons.append(f"blocks out of order at SRT {a['srt_index']} -> {b['srt_index']}")
        elif b["startMs"] < a["endMs"]:
            warnings.append(f"blocks overlap: SRT {a['srt_index']} ends after {b['srt_index']} starts "
                            "(a short cannot cut between them)")

    dur = probe_duration(args.video)
    result = {"video_duration_ms": dur}
    if dur is None:
        reasons.append("could not read video duration with ffprobe")
    elif blocks:
        last_end = max(b["endMs"] for b in blocks)
        result["last_subtitle_end_ms"] = last_end
        if last_end > dur + 1000:
            reasons.append(f"subtitles end at {last_end / 1000:.1f}s but the video is only {dur / 1000:.1f}s "
                           "(probably subtitles of a different video)")
        elif last_end < dur * 0.5:
            reasons.append(f"subtitles end at {last_end / 1000:.1f}s, less than half of the "
                           f"{dur / 1000:.1f}s video (subtitles incomplete or for a different cut)")

    if dur and blocks and not args.no_audio_check:
        sil, rc = silences(args.video)
        if rc != 0:
            warnings.append("audio check skipped: could not analyze audio track")
        else:
            base = speech_ratio(blocks, sil, 0, dur)
            best_off, best = 0, base
            for off in range(-5000, 5001, 250):
                r = speech_ratio(blocks, sil, off, dur)
                if r > best + 1e-9:
                    best_off, best = off, r
            result["speech_ratio"] = round(base, 3)
            result["best_offset_ms"] = best_off
            result["best_offset_speech_ratio"] = round(best, 3)
            if base < 0.5:
                reasons.append(f"only {base:.0%} of subtitle time has speech in the video audio "
                               "(subtitles do not line up with the video)")
            elif abs(best_off) >= 750 and best - base >= 0.10:
                reasons.append(f"subtitles look shifted by about {best_off / 1000:+.2f}s "
                               f"(speech {base:.0%} as-is vs {best:.0%} shifted)")

    result.update({
        "status": "mismatch" if reasons else "ok",
        "reasons": reasons,
        "warnings": warnings,
        "block_count": len(blocks),
        "blocks": blocks,
    })
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    summary = {k: v for k, v in result.items() if k != "blocks"}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    sys.exit(2 if reasons else 0)


if __name__ == "__main__":
    main()
