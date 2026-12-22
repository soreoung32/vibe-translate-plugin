#!/usr/bin/env python3
"""
Add the subtitle text of the languages a short will show to blocks.json.
Read-only for every subtitle file: nothing is translated, re-worded or written back.

  english / korean  -> taken from <title>_이중자막.srt (already in blocks.json as en / ko)
  any other language -> the confirmed /multi-language result:
      <ml-dir>/<English (한국어)>/<title>_<id>_<YYYYMMDD-HHMM>.srt   (newest one;
      files ending in _do_not_upload are never used)

Every language file must have exactly the same blocks as the dual subtitle file
(same count, same numbers, same start/end times). If not, it stops (exit 2):
a short never shows subtitles whose timing was not confirmed.

Usage:
  python add_languages.py --blocks blocks.json --title "<title>" \
      --ml-dir "multi-language result/<title>" --pairs "french:english,japanese:english" \
      [--languages ../languages.json]
  --pairs: comma-separated top:bottom pairs. Language words may be ids (french),
           Korean names (프랑스어), aliases (불어, 일어, 중국어) or codes (fr).
  --list:  only print which languages have a confirmed SRT for this title, then exit.

Writes blocks.json back with blocks[i]["texts"] = {lang_id: {"text":..., "lines":[...]}}
and top-level "pairs": [{"top": id, "bottom": id, "label": "프랑스어+영어", "slug": "fr-en"}].
Exit codes: 0 ok, 2 missing / unconfirmed / mismatched subtitles (stop and tell the user), 1 usage error.
"""
import argparse
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TIME = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
STAMP = re.compile(r"_(\d{8}-\d{4})\.srt$")


def to_ms(h, m, s, ms):
    return ((int(h) * 60 + int(m)) * 60 + int(s)) * 1000 + int(ms.ljust(3, "0")[:3])


def norm(s):
    return re.sub(r"[\s_()\-]+", "", s.strip().lower())


def load_langs(path):
    langs = json.load(open(path, encoding="utf-8"))["languages"]
    index = {}
    for L in langs:
        for a in [L["id"], L["ko"], L["name"], L["code"]] + L.get("aliases", []):
            index.setdefault(norm(a), L)
    return langs, index


def resolve(word, index):
    w = norm(word)
    if w in index:
        return index[w]
    for suf in ("어", "語", "語言"):
        if w.endswith(suf) and w[:-len(suf)] in index:
            return index[w[:-len(suf)]]
    return None


def parse_srt(path):
    text = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n").replace("\r", "\n")
    out = []
    for pos, raw in enumerate(b for b in re.split(r"\n\s*\n", text.strip()) if b.strip()):
        lines = raw.split("\n")
        ti = next((k for k, l in enumerate(lines[:3]) if TIME.search(l)), None)
        if ti is None:
            out.append({"label": str(pos + 1), "bad": "no timing line"})
            continue
        m = TIME.search(lines[ti])
        body = [l.strip() for l in lines[ti + 1:] if l.strip()]
        out.append({"label": lines[0].strip() if ti == 1 else str(pos + 1),
                    "startMs": to_ms(*m.groups()[:4]), "endMs": to_ms(*m.groups()[4:]),
                    "lines": body})
    return out


def final_srt(ml_dir, title, L):
    folder = os.path.join(ml_dir, L["folder"])
    if not os.path.isdir(folder):
        return None, f"folder not found: {folder}"
    found = []
    for p in glob.glob(os.path.join(glob.escape(folder), "*.srt")):
        name = os.path.basename(p)
        if not name.startswith(f"{title}_{L['id']}_"):
            continue
        if "do_not_upload" in name:
            return None, f"{name} is marked _do_not_upload (this language was left out of the upload)"
        m = STAMP.search(name)
        if m:
            found.append((m.group(1), p))
    if not found:
        return None, ("no confirmed SRT (only work files). /multi-language has not finished "
                      f"this language for this video: {folder}")
    return sorted(found)[-1][1], None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blocks", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--ml-dir", required=True)
    ap.add_argument("--pairs", default="english:korean")
    ap.add_argument("--languages", default=os.path.join(HERE, "..", "languages.json"))
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    langs, index = load_langs(args.languages)

    if args.list:
        ready = []
        for L in langs:
            if L["source"] == "dual":
                ready.append({"id": L["id"], "ko": L["ko"], "file": "<title>_이중자막.srt"})
                continue
            p, why = final_srt(args.ml_dir, args.title, L)
            if p:
                ready.append({"id": L["id"], "ko": L["ko"], "file": p})
        print(json.dumps({"status": "ok", "ready": ready}, ensure_ascii=False, indent=2))
        return

    data = json.load(open(args.blocks, encoding="utf-8"))
    blocks = data["blocks"]
    reasons, pairs, needed = [], [], {}
    for item in [x for x in args.pairs.split(",") if x.strip()]:
        if ":" not in item:
            sys.exit(f"bad pair '{item}' (use top:bottom)")
        t, b = item.split(":", 1)
        lt, lb = resolve(t, index), resolve(b, index)
        for w, L in ((t, lt), (b, lb)):
            if L is None:
                reasons.append(f"unknown language '{w.strip()}' (not in languages.json)")
        if lt and lb:
            if lt["id"] == lb["id"]:
                reasons.append(f"pair {item}: top and bottom are the same language")
                continue
            pairs.append({"top": lt["id"], "bottom": lb["id"],
                          "label": f"{lt['ko']}+{lb['ko']}",
                          "slug": f"{lt['code'].split('-')[0].lower()}-{lb['code'].split('-')[0].lower()}"})
            needed[lt["id"]], needed[lb["id"]] = lt, lb

    files = {}
    for lid, L in needed.items():
        if L["source"] == "dual":
            continue
        p, why = final_srt(args.ml_dir, args.title, L)
        if not p:
            reasons.append(f"{L['ko']} ({L['name']}): {why}")
            continue
        files[lid] = p
        sb = parse_srt(p)
        if len(sb) != len(blocks):
            reasons.append(f"{L['ko']}: {len(sb)} blocks, but the dual subtitle file has {len(blocks)} "
                           "(made from a different version of the English subtitles)")
            continue
        bad = []
        for x, y in zip(blocks, sb):
            if y.get("bad"):
                bad.append(f"block {y['label']}: {y['bad']}")
            elif (x["startMs"], x["endMs"]) != (y["startMs"], y["endMs"]):
                bad.append(f"block {x['srt_index']}: time {x['startMs']}-{x['endMs']} ms vs {y['startMs']}-{y['endMs']} ms")
            elif x["srt_index"] != y["label"]:
                bad.append(f"block number {x['srt_index']} vs {y['label']}")
            elif not y["lines"]:
                bad.append(f"block {x['srt_index']}: empty text")
        if bad:
            reasons.append(f"{L['ko']}: timing does not match the dual subtitle file in {len(bad)} block(s): "
                           + "; ".join(bad[:5]))
            continue
        for x, y in zip(blocks, sb):
            x.setdefault("texts", {})[lid] = {"text": " ".join(y["lines"]), "lines": y["lines"]}

    if reasons:
        print(json.dumps({"status": "mismatch", "reasons": reasons, "files": files},
                         ensure_ascii=False, indent=2))
        sys.exit(2)

    for x in blocks:
        t = x.setdefault("texts", {})
        t["english"] = {"text": x["en"], "lines": x.get("en_lines", [x["en"]])}
        t["korean"] = {"text": x["ko"], "lines": x.get("ko_lines", [x["ko"]])}
    data["pairs"] = pairs
    data["language_files"] = files
    json.dump(data, open(args.blocks, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps({"status": "ok", "pairs": pairs, "files": files}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
