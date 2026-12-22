#!/usr/bin/env python3
"""
Turn Claude's chosen block ranges into render-ready segments with subtitles
re-timed so each short starts at 0 s. Subtitle text is copied unchanged.

selection.json:
{
  "segments": [
    {"id": 1, "first_pos": 12, "last_pos": 18, "score": 84, "reason": "..."},
    ...
  ]
}
first_pos / last_pos are the 0-based "pos" values from blocks.json (inclusive).

Usage:
    python3 make_segments.py --blocks blocks.json --selection selection.json \
        --output segments.json [--end-pad-ms 300]

Exit codes: 0 ok, 2 invalid selection (fix it and re-run).
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blocks", required=True)
    ap.add_argument("--selection", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--end-pad-ms", type=int, default=300,
                    help="extra video after the last block, never reaching the next block")
    args = ap.parse_args()

    data = json.load(open(args.blocks, encoding="utf-8"))
    blocks = data["blocks"]
    dur = data.get("video_duration_ms") or float("inf")
    sel = json.load(open(args.selection, encoding="utf-8"))["segments"]

    errors, out, used = [], [], {}
    for s in sel:
        sid, a, b = s["id"], s["first_pos"], s["last_pos"]
        if not (0 <= a <= b < len(blocks)):
            errors.append(f"segment {sid}: block range {a}-{b} out of bounds (0-{len(blocks) - 1})")
            continue
        for p in range(a, b + 1):
            if p in used:
                errors.append(f"segment {sid}: block {p} already used by segment {used[p]} (overlap)")
            used[p] = sid
        first, last = blocks[a], blocks[b]
        start = first["startMs"]
        end = max(x["endMs"] for x in blocks[a:b + 1])
        # never cut through a neighbouring block
        if a > 0 and blocks[a - 1]["endMs"] > start:
            errors.append(f"segment {sid}: previous block (pos {a - 1}) is still on screen at the start")
        nxt = blocks[b + 1]["startMs"] if b + 1 < len(blocks) else dur
        if nxt < end:
            errors.append(f"segment {sid}: next block (pos {b + 1}) starts before this segment ends")
        end_video = min(end + args.end_pad_ms, max(end, nxt), dur)

        captions = [{
            "srt_index": x["srt_index"],
            "en": x["en"],
            "ko": x["ko"],
            "texts": x.get("texts", {}),   # other languages from add_languages.py (unchanged text)
            "startMs": x["startMs"] - start,
            "endMs": x["endMs"] - start,
        } for x in blocks[a:b + 1]]

        out.append({
            "id": sid,
            "first_pos": a,
            "last_pos": b,
            "srt_range": f"{first['srt_index']}-{last['srt_index']}",
            "start": start / 1000,
            "end": end_video / 1000,
            "duration": (end_video - start) / 1000,
            "score": s.get("score"),
            "reason": s.get("reason", ""),
            "captions": captions,
        })

    if errors:
        print(json.dumps({"status": "invalid", "errors": errors}, ensure_ascii=False, indent=2))
        sys.exit(2)

    out.sort(key=lambda x: x["id"])
    json.dump({"segments": out, "pairs": data.get("pairs", [])}, open(args.output, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps({"status": "ok", "segments": [
        {k: v for k, v in x.items() if k != "captions"} for x in out]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
