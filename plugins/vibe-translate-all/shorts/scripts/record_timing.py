#!/usr/bin/env python3
"""
Record how long one short actually took (cut + render + export) so budget.py can
use the real speed of this machine next time.

Usage: python3 record_timing.py --short-sec 46.3 --elapsed-sec 270
Prints the updated rate. Keeps a running average in ~/.vibe-shorts/timing.json
"""
import argparse
import json
import os

TIMING = os.path.join(os.path.expanduser("~"), ".vibe-shorts", "timing.json")
FIXED_SEC = 20

ap = argparse.ArgumentParser()
ap.add_argument("--short-sec", type=float, required=True)
ap.add_argument("--elapsed-sec", type=float, required=True)
a = ap.parse_args()

os.makedirs(os.path.dirname(TIMING), exist_ok=True)
t = json.load(open(TIMING)) if os.path.exists(TIMING) else {}
n = t.get("samples", 0)
new_rate = max(0.5, (a.elapsed_sec - FIXED_SEC) / max(a.short_sec, 1))
rate = (t.get("sec_per_sec", new_rate) * n + new_rate) / (n + 1) if n else new_rate
t.update({"fixed_sec": FIXED_SEC, "sec_per_sec": round(rate, 2), "samples": n + 1})
json.dump(t, open(TIMING, "w"), indent=2)
print(json.dumps(t))
