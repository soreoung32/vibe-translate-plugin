"""낭독 오디오의 표현력(감정이 실린 정도)을 수치로 비교한다. tts-dub emotion-director가 참고용 오디오와
우리 결과를 비교할 때 쓴다. 계산만 하고 파일은 읽기만 한다.

사용법
  python -X utf8 lib/prosody_compare.py <참고 오디오> <비교할 오디오> [...] [--json <out.json>]
  python -X utf8 lib/prosody_compare.py blocks <원본 영상 또는 오디오> --srt <한국어 SRT> [--json <out.json>]
      원본 영상(화자 본인 목소리)의 블록별 표현 정도(크기·크기 변화·음높이 폭)를 화자 자신의 평균과 비교해
      animated / normal / calm으로 표시한다. 감정 태그의 세기를 '이 영상의 원래 톤'에 맞추는 근거.

보는 수치 (사람이 '감정이 없다/있다'고 느끼는 차이는 주로 크기 대비와 말이 차지하는 비율에서 나온다)
  loudness_std_db_in_speech     말하는 구간 안에서 크기가 얼마나 오르내리는지(강조·속삭임·웃음). 클수록 표현이 큼
  loudness_range_p10_p90_db     말하는 구간의 작은 소리~큰 소리 폭
  speech_ratio                  전체 시간 중 말소리 비율(쉼이 많을수록 작음)
  pauses_ge_0.3s, pause_*       0.3초 이상 쉼의 개수·길이
  f0_* (참고용)                 자기상관으로 잰 음높이 폭. 단순 추정이라 옥타브 오류가 있을 수 있어 판단 근거로 단독 사용 금지
"""
import json
import subprocess
import sys

import numpy as np

FF = "ffmpeg"  # fit_duration.py와 같이 PATH의 ffmpeg 사용
SR = 16000


def load(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "pipe:1"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    return x / max(float(np.abs(x).max()), 1e-9)


def f0_track(x, hop=0.01, win=0.04, fmin=75, fmax=500):
    h, w = int(hop * SR), int(win * SR)
    lo, hi = int(SR / fmax), int(SR / fmin)
    out = []
    win_fn = np.hanning(w)
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] * win_fn
        if np.sqrt(np.mean(fr ** 2)) < 0.01:
            out.append(np.nan)
            continue
        ac = np.correlate(fr, fr, "full")[w - 1:]
        if ac[0] <= 0:
            out.append(np.nan)
            continue
        k = int(np.argmax(ac[lo:hi])) + lo
        out.append(SR / k if ac[k] / ac[0] > 0.45 else np.nan)
    return np.array(out)


def analyze(path, f0_sec=240.0):
    x = load(path)
    dur = len(x) / SR
    fr = int(0.05 * SR)
    n = len(x) // fr
    db = 20 * np.log10(np.maximum(np.sqrt(np.mean(x[:n * fr].reshape(n, fr) ** 2, axis=1)), 1e-9))
    speech = db > np.percentile(db, 15) + 10
    runs, c = [], 0
    for s in speech:
        if not s:
            c += 1
        else:
            if c * 0.05 >= 0.3:
                runs.append(c * 0.05)
            c = 0
    f0 = f0_track(x[: int(min(dur, f0_sec) * SR)])
    v = f0[~np.isnan(f0)]
    st = 12 * np.log2(v / np.median(v)) if len(v) else np.array([0.0])
    sp = db[speech] if speech.any() else np.array([0.0])
    return {
        "file": path, "dur_sec": round(dur, 1),
        "speech_ratio": round(float(speech.mean()), 3),
        "speech_sec": round(float(speech.sum()) * 0.05, 1),
        "pauses_ge_0.3s": len(runs),
        "pause_median_s": round(float(np.median(runs)), 2) if runs else 0.0,
        "pause_p90_s": round(float(np.percentile(runs, 90)), 2) if runs else 0.0,
        "loudness_std_db_in_speech": round(float(np.std(sp)), 2),
        "loudness_range_p10_p90_db": round(float(np.percentile(sp, 90) - np.percentile(sp, 10)), 2),
        "f0_median_hz_ref_only": round(float(np.median(v)), 1) if len(v) else None,
        "f0_range_p5_p95_semitones_ref_only": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 2),
    }


TC = None


def parse_srt_windows(path):
    import re
    t = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n").strip()
    pat = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")
    out = []
    for chunk in re.split(r"\n\s*\n", t):
        lines = chunk.split("\n")
        m = pat.search(chunk)
        if not m or not lines[0].strip().isdigit():
            continue
        g = list(map(int, m.groups()))
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        text = " ".join(l.strip() for l in lines[2:] if l.strip())
        out.append({"block": int(lines[0]), "start": a, "end": b, "text": text})
    return out


def block_profile(media, srt, out=None):
    """원본 영상(화자 본인 목소리)의 블록별 표현 정도. emotion-director가 '이 영상의 톤'을 잡는 데 쓴다.
    다른 영상이나 다른 도구의 오디오가 아니라, 같은 영상의 원본만 기준으로 한다."""
    x = load(media)
    wins = parse_srt_windows(srt)
    fr = int(0.05 * SR)
    n = len(x) // fr
    db = 20 * np.log10(np.maximum(np.sqrt(np.mean(x[:n * fr].reshape(n, fr) ** 2, axis=1)), 1e-9))
    floor = np.percentile(db, 15) + 10
    speech_all = db[db > floor]
    rows = []
    for w in wins:
        a, b = int(w["start"] / 0.05), int(min(w["end"], len(x) / SR) / 0.05)
        seg = db[a:b]
        sp = seg[seg > floor] if len(seg) else np.array([])
        f0 = f0_track(x[int(w["start"] * SR): int(min(w["end"], len(x) / SR) * SR)])
        v = f0[~np.isnan(f0)]
        st = 12 * np.log2(v / np.median(v)) if len(v) > 10 else np.array([0.0])
        rows.append({"block": w["block"], "start": round(w["start"], 2), "end": round(w["end"], 2),
                     "speech_ratio": round(float(len(sp)) / max(len(seg), 1), 3),
                     "loud_mean_db": round(float(np.mean(sp)), 2) if len(sp) else None,
                     "loud_std_db": round(float(np.std(sp)), 2) if len(sp) > 3 else None,
                     "f0_range_st": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 2) if len(v) > 10 else None,
                     "ko": w["text"][:60]})

    def z(key):
        vals = np.array([r[key] for r in rows if r[key] is not None], dtype=float)
        mu, sd = (float(vals.mean()), float(vals.std()) or 1.0) if len(vals) else (0.0, 1.0)
        return lambda r: 0.0 if r[key] is None else (r[key] - mu) / sd
    zl, zs, zf = z("loud_mean_db"), z("loud_std_db"), z("f0_range_st")
    for r in rows:
        s = (zl(r) + zs(r) + zf(r)) / 3.0
        r["animation_z"] = round(s, 2)
        r["level"] = "animated" if s >= 0.7 else ("calm" if s <= -0.7 else "normal")
    summary = {"media": media, "srt": srt, "blocks": len(rows),
               "speaker_loudness_std_db_in_speech": round(float(np.std(speech_all)), 2) if len(speech_all) else None,
               "animated": [r["block"] for r in rows if r["level"] == "animated"],
               "calm": [r["block"] for r in rows if r["level"] == "calm"],
               "note": "원본 화자 기준 상대값. animated = 이 화자가 평소보다 크게·높낮이 크게 말한 블록. "
                       "배경음악이 섞인 구간은 값이 흐트러질 수 있음."}
    res = {"summary": summary, "rows": rows}
    if out:
        with open(out, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def main(argv):
    if argv and argv[0] == "blocks":
        a = argv[1:]
        media = a[0]
        srt = a[a.index("--srt") + 1]
        out = a[a.index("--json") + 1] if "--json" in a else None
        return block_profile(media, srt, out)
    out = None
    if "--json" in argv:
        i = argv.index("--json")
        out = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) < 2:
        print(__doc__)
        return 1
    rows = [analyze(p) for p in argv]
    ref = rows[0]
    for r in rows[1:]:
        r["vs_reference"] = {
            "loudness_std_ratio": round(r["loudness_std_db_in_speech"] / max(ref["loudness_std_db_in_speech"], 1e-9), 2),
            "speech_ratio_diff": round(r["speech_ratio"] - ref["speech_ratio"], 3),
        }
    res = {"reference": ref, "compared": rows[1:]}
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
