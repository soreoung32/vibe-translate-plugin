#!/usr/bin/env python3
"""
Pick which >=70 candidates to actually make, so total CPU generation time stays
within a time budget. Raises the score cutoff (70 -> 75 -> 80 -> 85 -> 90) until the
estimate fits; if even 90 does not fit, keeps the highest scores that fit (at least 1).

Time estimate per segment = FIXED_SEC + SEC_PER_SEC * short_length_sec * pairs
(pairs = how many language pairs each segment is rendered in, e.g. 3 for
French+English, Japanese+English, Chinese+English; the budget covers all of them).
Defaults are a conservative CPU-only guess; once a short has been made,
record_timing.py stores the measured rate of this computer in ~/.vibe-shorts/timing.json
and that is used instead.

Usage:
  python3 budget.py --blocks blocks.json --candidates candidates.json \
      --output selection.json [--budget-min 30] [--pairs 1]
Output: selection.json (same format as candidates.json, chosen ones only) and a JSON report.
"""
import argparse
import json
import os

DEFAULT_FIXED_SEC = 20      # ffprobe, face-track start-up, file moves
DEFAULT_SEC_PER_SEC = 3.0   # face tracking + one-pass FFmpeg render, per second of short (CPU guess)
TIMING = os.path.join(os.path.expanduser("~"), ".vibe-shorts", "timing.json")
CUTOFFS = [70, 75, 80, 85, 90]


def length_sec(c, blocks):
    a, b = c["first_pos"], c["last_pos"]
    return (max(x["endMs"] for x in blocks[a:b + 1]) - blocks[a]["startMs"]) / 1000 + 0.3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blocks", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--budget-min", type=float,
                    default=float(os.environ.get("VS_TIME_BUDGET_MIN", 30)))
    ap.add_argument("--pairs", type=int, default=1, help="language pairs rendered per segment")
    args = ap.parse_args()
    pairs = max(1, args.pairs)

    blocks = json.load(open(args.blocks, encoding="utf-8"))["blocks"]
    cands = json.load(open(args.candidates, encoding="utf-8"))["segments"]

    fixed, rate, source = DEFAULT_FIXED_SEC, DEFAULT_SEC_PER_SEC, "default guess"
    if os.path.exists(TIMING):
        t = json.load(open(TIMING))
        if t.get("sec_per_sec"):
            fixed, rate = t.get("fixed_sec", fixed), t["sec_per_sec"]
            source = f"measured ({t.get('samples', '?')} shorts)"

    for c in cands:
        c["_len"] = length_sec(c, blocks)
        c["_est"] = fixed + rate * c["_len"] * pairs

    budget = args.budget_min * 60
    total_all = sum(c["_est"] for c in cands)

    chosen, cutoff = None, None
    for co in CUTOFFS:
        pick = [c for c in cands if c["score"] >= co]
        if pick and sum(c["_est"] for c in pick) <= budget:
            chosen, cutoff = pick, co
            break
    if chosen is None:  # even 90+ too slow (or none >= 90): best scores that fit, at least 1
        chosen, acc = [], 0.0
        for c in sorted(cands, key=lambda c: -c["score"]):
            if not chosen or acc + c["_est"] <= budget:
                chosen.append(c)
                acc += c["_est"]
        cutoff = min(c["score"] for c in chosen) if chosen else None

    chosen_ids = {c["id"] for c in chosen}
    clean = lambda c: {k: v for k, v in c.items() if not k.startswith("_")}
    json.dump({"segments": [clean(c) for c in cands if c["id"] in chosen_ids]},
              open(args.output, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print(json.dumps({
        "estimate_source": source,
        "sec_per_short_second": rate,
        "budget_min": args.budget_min,
        "pairs": pairs,
        "candidates": len(cands),
        "estimate_all_min": round(total_all / 60, 1),
        "cutoff_used": cutoff,
        "chosen": len(chosen),
        "videos_total": len(chosen) * pairs,
        "estimate_chosen_min": round(sum(c["_est"] for c in chosen) / 60, 1),
        "excluded": [{"id": c["id"], "score": c["score"], "len_sec": round(c["_len"]),
                      "est_min": round(c["_est"] / 60, 1)}
                     for c in cands if c["id"] not in chosen_ids],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
