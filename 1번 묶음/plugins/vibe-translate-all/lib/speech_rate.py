"""낭독 길이 예측·글자 예산 (tts-dub length-forecaster용). 계산은 여기서만 한다. 낭독은 1.0배 속도를 지킨다(0.9배는 답답함). 원고가 영상보다 짧으면
오디오를 만들기 전에 미리 알아내서 원고를 늘린다(만든 뒤 다시 만들면 크레딧 낭비).

사용법 (python -X utf8 lib/speech_rate.py ...)
  estimate --tts <textonly> --timecoded <timecoded.md> --regions <regions.json> --lang <code>
           [--voice <보이스 키>] [--model <모델>]  (생략하면 내 복제 보이스 my_voice와 레지스트리 모델) [--out <forecast.json>]
      원고(한 줄 = 한 블록)를 보정표(assets/speech_rate.json)의 초당 글자 수로 나눠 낭독 길이를 예측하고,
      낭독 구간(regions.dub)과 비교해 모자라는 글자 수와 블록별 글자 예산(어느 블록에 몇 글자)을 낸다.
      [태그]는 글자 수에서 뺀다. 종료 코드: 0 맞음(늘릴 필요 없음), 3 늘려야 함, 4 김(1.0배로 넘침), 2 오류.
  record --job-dir <dir> [--voice <보이스 키>]
      실제 생성 결과(tts_requests.json의 길이 + chunk 글자 수)로 보정표에 한 줄을 더한다(다음 예측이 정확해짐).
  show
      보정표 요약.
"""
import json
import os
import re
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = os.path.join(ROOT, "assets", "speech_rate.json")
TAG = re.compile(r"\[[^\[\]]+\]")
TC = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")


REGISTRY = os.path.join(ROOT, "assets", "voice_registry.json")


def _registry():
    try:
        return json.load(open(REGISTRY, encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}


def default_voice(lang):
    """보정표의 voice 키: 크리에이터 본인 복제 보이스(my_voice)."""
    return "my_voice"


def default_model():
    return _registry().get("my_voice", {}).get("model", "eleven_v4")


def load_table():
    if os.path.exists(TABLE):
        return json.load(open(TABLE, encoding="utf-8"))
    return {"_note": "", "fill_target": 0.93, "fill_ok_low": 0.88, "fill_ok_high": 1.0, "samples": []}


def speak_chars(s):
    return len(re.sub(r"\s+", " ", TAG.sub(" ", s)).strip())


def rate_for(tbl, lang, voice, model):
    """초당 글자 수. 같은 언어·보이스·모델 → 같은 언어·보이스(다른 모델) → 같은 언어 순으로 찾고, 글자 가중 평균."""
    ss = tbl.get("samples", [])
    for cond, label in ((lambda s: s["lang"] == lang and s["voice"] == voice and s["model"] == model, "exact"),
                        (lambda s: s["lang"] == lang and s["voice"] == voice, "same_voice_other_model"),
                        (lambda s: s["lang"] == lang, "same_lang_other_voice")):
        m = [s for s in ss if cond(s)]
        if m:
            c = sum(s["chars"] for s in m)
            d = sum(s["sec"] for s in m)
            return c / d, label, len(m)
    return None, "none", 0


def parse_tc(path):
    t = open(path, encoding="utf-8-sig").read()
    out = []
    for m in TC.finditer(t):
        g = list(map(int, m.groups()))
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        out.append((a, b))
    return out


def cmd_estimate(a):
    tbl = load_table()
    lines = [l for l in open(a["tts"], encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n") if l.strip()]
    tcs = parse_tc(a["timecoded"])
    if len(tcs) != len(lines):
        print(json.dumps({"error": "블록 수 다름: 원고 %d줄 vs 타임코드 %d개" % (len(lines), len(tcs))}, ensure_ascii=False))
        return 2
    reg = json.load(open(a["regions"], encoding="utf-8"))["regions"]
    dub_sec = reg["dub"]["sec"]
    dub_start = reg["dub"]["start_sample"] / 48000.0
    cps, basis, n = rate_for(tbl, a["lang"], a.get("voice") or default_voice(a["lang"]), a.get("model") or default_model())
    if cps is None:
        print(json.dumps({"error": "보정표에 이 언어(%s) 기록이 없음. 원고 앞 4줄로 속도 샘플을 만든 뒤 record로 채울 것" % a["lang"]},
                         ensure_ascii=False))
        return 2
    chars = [speak_chars(l) for l in lines]
    total = sum(chars)
    pred = total / cps
    fill = pred / dub_sec
    target = float(tbl.get("fill_target", 0.93))
    lo, hi = float(tbl.get("fill_ok_low", 0.88)), float(tbl.get("fill_ok_high", 1.0))
    need = max(0, int(round((dub_sec * target - pred) * cps)))
    # 블록별 창: 타임코드 구간(다음 블록 시작까지), 마지막 블록은 낭독 구간 끝까지
    dub_end = dub_start + dub_sec
    wins = []
    for i, (s, e) in enumerate(tcs):
        nxt = tcs[i + 1][0] if i + 1 < len(tcs) else dub_end
        wins.append(max(0.0, min(nxt, dub_end) - max(s, dub_start)))
    scale = dub_sec / max(sum(wins), 1e-9)
    wins = [w * scale for w in wins]
    gaps = [max(0.0, w * target - c / cps) for w, c in zip(wins, chars)]
    gsum = sum(gaps)
    budget = [int(round(need * g / gsum)) if gsum > 0 and need > 0 else 0 for g in gaps]
    diff = need - sum(budget)
    if diff and budget:
        k = max(range(len(gaps)), key=lambda i: gaps[i])
        budget[k] += diff
    blocks = [{"block": i + 1, "window_sec": round(w, 2), "chars": c, "pred_sec": round(c / cps, 2),
               "add_chars": b} for i, (w, c, b) in enumerate(zip(wins, chars, budget))]
    status = "ok" if lo <= fill <= hi else ("short" if fill < lo else "long")
    res = {"status": status, "lang": a["lang"], "voice": a.get("voice") or default_voice(a["lang"]), "model": a.get("model") or default_model(),
           "chars_per_sec": round(cps, 3), "rate_basis": basis, "rate_samples": n,
           "uncertainty": "±5%" if basis == "exact" else "±10~15% (다른 모델/보이스 기록으로 추정)",
           "speak_chars": total, "pred_sec": round(pred, 1), "dub_sec": round(dub_sec, 3),
           "fill_ratio": round(fill, 3), "fill_target": target, "ok_band": [lo, hi],
           "add_chars_total": need if status == "short" else 0,
           "add_ratio": round(need / max(total, 1), 3) if status == "short" else 0,
           "tempo_if_unchanged": round(min(1.0, pred / dub_sec), 3) if status != "long" else round(pred / dub_sec, 3),
           "blocks": blocks if status == "short" else []}
    if a.get("out"):
        with open(a["out"], "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    slim = dict(res)
    slim["blocks"] = "[%d개 블록, add_chars 상위: %s]" % (len(res["blocks"]), ", ".join(
        "#%d +%d" % (b["block"], b["add_chars"]) for b in sorted(res["blocks"], key=lambda b: -b["add_chars"])[:8]))
    print(json.dumps(slim, ensure_ascii=False, indent=1))
    return {"ok": 0, "short": 3, "long": 4}[status]


def cmd_record(a):
    j = a["job_dir"]
    reqs = json.load(open(os.path.join(j, "tts_requests.json"), encoding="utf-8"))
    if isinstance(reqs, dict):  # {"chunks": [...]} 형식도 받는다(2026-11-29 zh-TW)
        reqs = reqs.get("chunks") or []
    while len(reqs) == 1 and isinstance(reqs[0], list):  # [[...]] 한 겹 더 싼 형식(2026-11-29 ar)
        reqs = reqs[0]
    job = json.load(open(os.path.join(j, "job.json"), encoding="utf-8"))
    lang = job.get("language", {}).get("code") or job.get("root", {}).get("language", {}).get("code")
    tts = job.get("stages", {}).get("tts", {})
    model = tts.get("model", "?")
    chars, sec = 0, 0.0
    for r in reqs:
        n = r.get("chunk") or r.get("index")
        p = os.path.join(j, "chunk_%s.txt" % n)
        chars += speak_chars(open(p, encoding="utf-8").read())
        sec += float(r.get("duration_sec") or r.get("duration") or r.get("sec"))
    tbl = load_table()
    key = (os.path.abspath(j), model)
    tbl["samples"] = [s for s in tbl["samples"] if (os.path.abspath(s.get("job_dir", "")), s.get("model")) != key]
    tbl["samples"].append({"lang": lang, "voice": a.get("voice") or tts.get("voice_key") or default_voice(lang), "model": model, "chars": chars,
                           "sec": round(sec, 3), "cps": round(chars / sec, 3), "job_dir": j,
                           "at": datetime.now().isoformat(timespec="seconds")})
    with open(TABLE, "w", encoding="utf-8") as f:
        json.dump(tbl, f, ensure_ascii=False, indent=1)
    print(json.dumps({"recorded": tbl["samples"][-1]}, ensure_ascii=False))
    return 0


def cmd_show(a):
    tbl = load_table()
    print(json.dumps(tbl, ensure_ascii=False, indent=1))
    return 0


def parse(argv):
    a, pos, i = {}, [], 0
    while i < len(argv):
        if argv[i].startswith("--"):
            a[argv[i][2:].replace("-", "_")] = argv[i + 1]
            i += 2
        else:
            pos.append(argv[i])
            i += 1
    return a, pos


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    a, _ = parse(argv[1:])
    return {"estimate": cmd_estimate, "record": cmd_record, "show": cmd_show}[argv[0]](a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
