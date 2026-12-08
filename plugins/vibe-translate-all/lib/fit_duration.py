"""tts-dub 길이 정합 엔진 (기획서 v2.3의 2.16, 7장). 길이·샘플·배분 계산은 전부 여기서만 한다.

사용법 (python -X utf8 lib/fit_duration.py ...)
  preflight <제목> [--duration <길이>] [--no-outro]
      SRT와 입력 길이로 인트로·낭독·아웃트로 구간(샘플 단위)을 확정하고, 필요하면 Input/<영상제목>/에서
      원본을 찾는다 -> jobs/<슬러그>/regions.json
      --no-outro: 마지막 자막 뒤를 아웃트로(원본 소리)로 붙이지 않고 영상 끝까지 낭독 구간으로 둔다.
        대본이 마지막 줄의 시작 시각만 있어 SRT 끝이 실제 말보다 이른 영상용(크리에이터 확인 후에만).
  video-length <제목>
      Input/<영상제목>/의 원본 영상을 ffprobe로 정밀 측정(마이크로초): 파일 전체 길이, 영상·오디오 스트림의
      시작·길이·끝, 가변 프레임 여부 -> recommended_sec(= 파일 전체 길이). preflight도 자동으로 재고,
      목표 길이가 원본과 0.5ms 넘게 다르면 ask로 멈춘다.
  audit <스크립트> --job-dir <dir> --dub-sec <초> --lang-folder <언어 폴더명>
      스크립트를 계량하고 TTS 청크(문단 경계)를 만든다 -> script.txt, chunk_<n>.txt, script_audit.json
  fit --src <tts_raw_1> [--src <tts_raw_2> ...] --regions <regions.json> --job-dir <dir> [--out <wav>]
      청크를 150ms 무음으로 잇고, 낭독 구간 길이에 정확히 맞춘 뒤(시간 신장 + 쉼 배분),
      인트로·아웃트로를 원본에서 잘라 붙여 output.wav를 만든다 -> fit_plan.json
  register-template --job-dir <dir> --part intro|outro
      (사람 승인 후에만) 그 job의 인트로/아웃트로 구간을 assets/brand/<part>.wav 로 등록

종료 코드: 0 성공, 2 사람 확인 필요(ask/blocked), 1 오류.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naming as nm  # noqa: E402

CFG = nm.config()
SR = int(CFG.get("sample_rate", 48000))
MEDIA_EXT = {".mp4", ".mov", ".mkv", ".m4v", ".avi", ".webm", ".mts", ".wav", ".mp3", ".m4a", ".aac", ".flac"}
VIDEO_EXT = {".mp4", ".mov", ".mkv", ".m4v", ".avi", ".webm", ".mts"}


class NeedsHuman(Exception):
    pass


# ---------------------------------------------------------------- 공통
class JobLock:
    """잡 폴더 단위 잠금. os.mkdir 은 원자적이라 동시 실행을 한 번만 통과시킨다."""

    def __init__(self, job_dir, stale_hours=6):
        self.path = os.path.join(job_dir, ".lock")
        self.stale = stale_hours * 3600

    def __enter__(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        try:
            os.mkdir(self.path)
        except FileExistsError:
            if time.time() - os.path.getmtime(self.path) > self.stale:
                shutil.rmtree(self.path, ignore_errors=True)
                os.mkdir(self.path)
            else:
                raise RuntimeError("이미 실행 중인 잡: " + self.path)
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.path, ignore_errors=True)


def run(cmd, data=None):
    p = subprocess.run(cmd, input=data, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError("명령 실패: %s\n%s" % (" ".join(cmd[:6]), p.stderr.decode("utf-8", "replace")[-800:]))
    return p.stdout


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,codec_name,sample_rate,channels",
               "-of", "json", path])
    return json.loads(out.decode("utf-8"))


def probe_duration(path):
    return float(probe(path)["format"]["duration"])


def sha256_file(path, block=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(block), b""):
            h.update(b)
    return h.hexdigest()


def decode_mono(path):
    raw = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-vn",
               "-ac", "1", "-ar", str(SR), "-f", "f32le", "pipe:1"])
    return np.frombuffer(raw, dtype=np.float32).copy()


def audio_start_offset(path):
    """영상 파일에서 오디오가 영상보다 늦게 시작하는 초(영상 타임라인 기준). 오디오만 있는 파일은 0.
    2026-11-29: 아이패드로 녹화한 원본(가변 프레임)은 오디오가 0.027188초 늦게 시작하는데,
    ffmpeg 디코딩은 그 지연을 버려 아웃트로가 화면보다 27ms 앞당겨지고 길이도 모자랐다."""
    try:
        out = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time", "-of", "json", path])
        ss = json.loads(out.decode("utf-8")).get("streams", [])
    except Exception:  # noqa: BLE001
        return 0.0
    starts = {}
    for s in ss:
        t = s.get("codec_type")
        try:
            v = float(s.get("start_time"))
        except (TypeError, ValueError):
            continue
        if t in ("video", "audio") and t not in starts:
            starts[t] = v
    if "video" not in starts or "audio" not in starts:
        return 0.0
    return max(0.0, starts["audio"] - min(starts.values()))


def decode_stereo_s16(path):
    """원본 오디오(첫 오디오 스트림)를 48kHz 스테레오 s16으로 디코딩만 한다(볼륨·EQ 없음).
    영상 파일에서 오디오가 늦게 시작하면 그만큼 앞에 0을 채워 영상 타임라인에 맞춘다
    (그 0은 완성 단계의 디지털 무음 가드가 들리지 않는 잡음으로 바꾼다)."""
    raw = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-vn", "-map", "0:a:0",
               "-ac", "2", "-ar", str(SR), "-f", "s16le", "pipe:1"])
    a = np.frombuffer(raw, dtype="<i2").reshape(-1, 2).copy()
    pad = int(round(audio_start_offset(path) * SR))
    if pad > 0:
        a = np.vstack([np.zeros((pad, 2), "<i2"), a])
    return a


def atempo_chain(t):
    fs = []
    while t < 0.5:
        fs.append(0.5); t /= 0.5
    while t > 2.0:
        fs.append(2.0); t /= 2.0
    fs.append(t)
    return ",".join("atempo=%.6f" % f for f in fs)


def stretch(x, tempo):
    """피치 유지 시간 신장. raw 입력 포맷 옵션은 반드시 -i 앞."""
    if abs(tempo - 1.0) < 1e-9:
        return x
    raw = run(["ffmpeg", "-hide_banner", "-loglevel", "error",
               "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0",
               "-af", atempo_chain(tempo), "-f", "f32le", "-ac", "1", "-ar", str(SR), "pipe:1"],
              data=x.astype(np.float32).tobytes())
    return np.frombuffer(raw, dtype=np.float32).copy()


def gap_threshold_db(x):
    """쉼 판정 임계값. 기본은 config의 -35dB. 원본에 잡음 바닥이 있으면(복제 보이스 녹음 환경 등)
    -35dB 아래로 내려가는 곳이 없어 쉼이 0개가 되므로, 10ms 프레임 피크의 하위 10% 값 + 6dB를
    잡음 바닥 기준으로 쓰되 [-35, -20]dB 범위로 제한한다. (2026-11-27 영어 실측: 하위 10% -28.8dB → 쉼 0개)"""
    base = float(CFG.get("silence_threshold_db", -35.0))
    if not CFG.get("silence_threshold_adaptive", True):
        return base
    fr = SR // 100
    n = len(x) // fr
    if n < 10:
        return base
    pk = np.abs(x[:n * fr]).reshape(n, fr).max(axis=1)
    p10 = float(np.percentile(20 * np.log10(np.maximum(pk, 1e-9)), 10))
    return round(max(base, min(float(CFG.get("silence_threshold_max_db", -20.0)), p10 + 6.0)), 2)


def room_tone(seg, n):
    """쉼에 늘릴 n샘플을 그 쉼 자신의 소리로 채운다(앞뒤로 뒤집어 이어 붙여 이음새가 튀지 않게).
    디지털 무음을 넣으면 잡음 바닥이 있는 원본에서 배경이 뚝 끊겨 들린다."""
    if n <= 0:
        return np.zeros(0, np.float32)
    if len(seg) < 2 or not CFG.get("gap_fill_room_tone", True):
        return np.zeros(n, np.float32)
    pair = np.concatenate([seg[::-1], seg])
    reps = n // len(pair) + 1
    return np.tile(pair, reps)[:n].astype(np.float32)


_QUIET_RNG = None


def quiet_fill(n):
    """늘린 쉼을 채울 소리. 디지털 무음(모든 샘플 0)이 아니라 들리지 않는 아주 작은 고른 잡음(기본 -72dBFS RMS).
    2026-11-29: 쉼을 완전한 0으로 채운 파일(무음 95곳, 전체의 32%)이 유튜브 오디오 트랙 업로드에서
    '처리 실패', 0 구간이 없는 파일은 정상 업로드 → 완전한 0을 길게 두지 않는다. 시드 고정(재현성 AC-9)."""
    global _QUIET_RNG
    if n <= 0:
        return np.zeros(0, np.float32)
    if _QUIET_RNG is None:
        _QUIET_RNG = np.random.default_rng(20261129)
    amp = 10 ** (float(CFG.get("gap_fill_noise_dbfs", -72.0)) / 20)
    return (_QUIET_RNG.standard_normal(n) * amp).astype(np.float32)


def find_gaps(x, thr_db=None, min_sec=None):
    """쉼 구간(샘플 좌표). 10ms 프레임 최대 진폭이 임계값(-35dB) 미만인 구간이 min_sec 이상 이어진 곳.
    맨 앞(0.2초 이전 시작)과 맨 끝(끝 0.05초 안에서 끝남)은 제외."""
    thr_db = CFG.get("silence_threshold_db", -35.0) if thr_db is None else thr_db
    min_sec = CFG.get("silence_min_sec", 0.15) if min_sec is None else min_sec
    fr = SR // 100
    n = len(x) // fr
    if n == 0:
        return []
    peaks = np.abs(x[:n * fr]).reshape(n, fr).max(axis=1)
    silent = peaks < 10 ** (thr_db / 20)
    gaps, i = [], 0
    while i < n:
        if silent[i]:
            j = i
            while j < n and silent[j]:
                j += 1
            s, e = i * fr, j * fr
            if (e - s) >= min_sec * SR and s > 0.2 * SR and e < len(x) - 0.05 * SR:
                gaps.append((s, e))
            i = j
        else:
            i += 1
    return gaps


def trailing_silence(x, thr_db=None):
    thr = 10 ** ((CFG.get("silence_threshold_db", -35.0) if thr_db is None else thr_db) / 20)
    loud = np.nonzero(np.abs(x) >= thr)[0]
    return len(x) - (int(loud[-1]) + 1 if len(loud) else 0)


def allocate(total, weights, cap):
    """total 샘플을 weights 비례로 나눈다(구간당 cap 상한, 넘친 몫은 다른 구간으로).
    정수 배분은 최대 잔여법으로 결정론적. 반환 (alloc 정수 배열, 남은 양).
    cap은 하나의 수 또는 구간마다의 상한 배열."""
    w = np.asarray(weights, dtype=np.float64)
    k = len(w)
    cap = np.broadcast_to(np.asarray(cap, dtype=np.float64), (k,)).copy()
    share = np.zeros(k)
    active = np.ones(k, dtype=bool)
    remaining = float(total)
    while remaining > 1e-9 and active.any():
        s = remaining * w * active / w[active].sum()
        over = active & (share + s > cap)
        if not over.any():
            share += s
            remaining = 0.0
            break
        remaining -= float((cap[over] - share[over]).sum())
        share[over] = cap[over]
        active &= ~over
    base = np.floor(share).astype(np.int64)
    left = int(total) - int(base.sum()) - int(round(remaining))
    frac = share - base
    order = sorted(range(k), key=lambda i: (-frac[i], i))
    for i in order:
        if left <= 0:
            break
        if base[i] + 1 <= cap[i]:
            base[i] += 1
            left -= 1
    return base, int(total) - int(base.sum())


# ---------------------------------------------------------------- preflight (SA-01)
def preflight(title_query, duration_text=None, no_outro=False, youtube=False):
    m = nm.match_title(title_query, nm.input_folders())
    if m["status"] != "matched":
        return {"status": "ask", "reason": "제목 폴더를 정하지 못함", "match": m}
    title = m["folder"]
    notes = []
    srt, all_srt = nm.find_srt(title)
    if len(all_srt) > 1:
        notes.append("SRT %d개 중 최신 파일 사용: %s" % (len(all_srt), os.path.basename(srt)))
    t_first = t_last = None
    if srt:
        t_first, t_last, ncue = nm.srt_bounds(srt)
    if duration_text not in (None, ""):
        try:
            T = nm.parse_duration(duration_text)
        except ValueError as e:
            return {"status": "ask", "reason": "길이 형식 오류", "error": str(e), "allowed": nm.DURATION_FORMATS}
        source = "user"
    elif srt:
        T = t_last + float(CFG.get("srt_tail_pad_sec", 0.0))
        source = "srt_end"
    else:
        return {"status": "blocked", "title": title, "reason": "SRT 없음, 길이 미입력 -> 영상 길이를 입력해 주세요"}
    if srt is None:  # 길이만 있고 SRT가 없으면 구간 분할 없이 전체를 낭독으로
        t_first, t_last = 0.0, T
        notes.append("SRT 없음: 인트로·아웃트로 없이 전체를 낭독 구간으로 처리")
    if T + 1e-6 < t_last:
        return {"status": "ask", "title": title,
                "reason": "입력 길이(%.3f초)가 마지막 자막 종료(%.3f초)보다 짧음" % (T, t_last)}
    rmin = float(CFG.get("region_min_sec", 0.3))
    intro_end = t_first if t_first >= rmin else 0.0
    if 0 < t_first < rmin:
        notes.append("인트로 %.3f초 < %.1f초 -> 없음으로 처리" % (t_first, rmin))
    outro_len = T - t_last
    dub_end = t_last if outro_len >= rmin else T
    if 0 < outro_len < rmin:
        notes.append("아웃트로 %.3f초 < %.1f초 -> 없음으로 처리" % (outro_len, rmin))
    if no_outro and outro_len > 0:
        dub_end = T
        notes.append("--no-outro: 마지막 자막 뒤 %.3f초도 낭독 구간으로 둠(원본 소리 붙이지 않음)" % outro_len)
    total = int(round(T * SR))
    b1, b2 = int(round(intro_end * SR)), int(round(dub_end * SR))
    regions = {"intro": {"sec": b1 / SR, "samples": b1, "start_sample": 0},
               "dub": {"sec": (b2 - b1) / SR, "samples": b2 - b1, "start_sample": b1},
               "outro": {"sec": (total - b2) / SR, "samples": total - b2, "start_sample": b2}}
    for k in ("intro", "outro"):
        if regions[k]["sec"] > 120:
            notes.append("%s 구간이 120초를 넘음(%.1f초)" % (k, regions[k]["sec"]))
    warning = None
    if source == "srt_end":
        warning = ("SRT 기준 %.3f초로 맞췄습니다. 실제 영상과 다르면 영상 길이를 함께 입력해 주세요." % T)
    res = {"status": "ok", "title": title, "match": m, "total_sec": total / SR, "source": source,
           "srt_path": srt, "t_first": t_first, "t_last": t_last, "regions": regions,
           "total_samples": total, "sample_rate": SR, "warning": warning, "notes": notes}
    need = regions["intro"]["samples"] > 0 or regions["outro"]["samples"] > 0
    res["original"] = {"needed": need}
    if need:
        orig = find_original(title, T)
        res["original"].update(orig)
        if orig["status"] != "bound":
            res["status"] = orig["status"]
            res["reason"] = orig.get("reason")
    # 원본 정밀 길이 목표 길이가 원본 파일 길이와 0.5ms 넘게 다르면 멈추고 묻는다.
    opath = res["original"].get("path")
    if not opath:
        try:
            o2 = find_original(title, None)
            opath = o2.get("path") if o2.get("status") == "bound" else None
        except Exception:  # noqa: BLE001
            opath = None
    if opath:
        try:
            L = measure_video_length(opath)
            res["original_length"] = L
            diff = T - (L["container_sec"] or T)
            # 크리에이터가 확인한 '유튜브에 실제로 올라간 영상 길이'(--youtube)가
            # 하드드라이브 원본과 다르면 유튜브 길이를 따른다. 원본보다 길면 아웃트로 원본 소리 뒤를 들리지 않는 잡음으로 채운다.
            if youtube and source == "user":
                res["youtube_confirmed"] = True
                if abs(diff) > 0.0005:
                    res["original_tail_pad_sec"] = max(0.0, diff)
                    notes.append("유튜브 길이 %.3f초를 따름(하드드라이브 원본 %.6f초와 %+.3f초 차이)%s"
                                 % (T, L["container_sec"], diff,
                                    "; 원본이 끝난 뒤 %.3f초는 들리지 않는 잡음으로 채움" % diff if diff > 0 else ""))
            elif abs(diff) > 0.0005 and res["status"] == "ok":
                res["status"] = "ask"
                res["reason"] = ("목표 길이 %.6f초(%s)가 원본 파일 길이 %.6f초와 %+.6f초 다름. "
                                 "원본 길이로 맞추려면 --duration %.6f 로 다시 실행"
                                 % (T, source, L["container_sec"], diff, L["container_sec"]))
        except Exception as e:  # noqa: BLE001
            notes.append("원본 정밀 길이 측정 실패: %s" % e)
    else:
        notes.append("원본을 찾지 못해 정밀 길이를 재지 못함(Input/<영상제목>/ 폴더에 원본 영상이 있는지 확인)")
    jdir = nm.data_path("jobs", nm.job_slug(title))
    res["regions_path"] = os.path.join(jdir, "regions.json")
    nm.save_json(res["regions_path"], res)
    return res


def _media_with_audio(paths):
    out = []
    for p in paths:
        try:
            info = probe(p)
        except RuntimeError:
            continue
        if any(s.get("codec_type") == "audio" for s in info.get("streams", [])):
            out.append({"path": p, "duration": float(info["format"]["duration"]),
                        "video": os.path.splitext(p)[1].lower() in VIDEO_EXT})
    return out


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _rate(v):
    try:
        n, d = str(v).split("/")
        return float(n) / float(d) if float(d) else None
    except (ValueError, ZeroDivisionError):
        return _num(v)


def measure_video_length(path):
    """원본 영상의 정확한 길이(마이크로초 단위). 더빙 목표 길이는
    Input/<영상제목>/의 원본을 ffprobe로 정밀 측정해 정한다. 파일 전체(컨테이너) 길이 = 가장 늦게 끝나는 스트림의 끝."""
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration,start_time:stream=index,codec_type,start_time,duration,nb_frames,"
               "avg_frame_rate,r_frame_rate,sample_rate",
               "-of", "json", path])
    info = json.loads(out.decode("utf-8"))
    fmt = info.get("format", {})
    total = _num(fmt.get("duration"))
    res = {"path": path, "container_sec": round(total, 6) if total is not None else None,
           "video": None, "audio": None, "vfr": False, "notes": []}
    for s in info.get("streams", []):
        kind = s.get("codec_type")
        if kind not in ("video", "audio") or res[kind] is not None:
            continue
        st, du = _num(s.get("start_time")) or 0.0, _num(s.get("duration"))
        d = {"start_sec": round(st, 6), "duration_sec": round(du, 6) if du is not None else None,
             "end_sec": round(st + du, 6) if du is not None else None}
        if kind == "video":
            r, avg = _rate(s.get("r_frame_rate")), _rate(s.get("avg_frame_rate"))
            d.update({"nominal_fps": round(r, 3) if r else None, "avg_fps": round(avg, 3) if avg else None,
                      "frames": int(s["nb_frames"]) if str(s.get("nb_frames", "")).isdigit() else None})
            if r and avg and abs(r - avg) / r > 0.01:
                res["vfr"] = True
                res["notes"].append("가변 프레임(공칭 %.3f fps, 평균 %.3f fps)" % (r, avg))
        else:
            d["sample_rate"] = int(s["sample_rate"]) if str(s.get("sample_rate", "")).isdigit() else None
            if st > 0.0005:
                res["notes"].append("원본 오디오가 %.6f초 늦게 시작" % st)
        res[kind] = d
    ends = [x["end_sec"] for x in (res["video"], res["audio"]) if x and x.get("end_sec") is not None]
    if total is None and ends:
        total = max(ends)
        res["container_sec"] = round(total, 6)
    if res["video"] and res["audio"] and res["video"]["end_sec"] is not None and res["audio"]["end_sec"] is not None:
        diff = res["audio"]["end_sec"] - res["video"]["end_sec"]
        if abs(diff) > 0.0005:
            res["notes"].append("영상과 오디오 끝이 %.6f초 다름" % diff)
    res["recommended_sec"] = res["container_sec"]
    res["recommended_samples"] = int(round(total * SR)) if total is not None else None
    return res


def video_length(title_query):
    """`video-length <제목>`: 원본을 찾아(등록표 → Input\\<제목>) 정밀 길이를 잰다."""
    m = nm.match_title(title_query, nm.input_folders())
    title = m["folder"] if m["status"] == "matched" else title_query
    orig = find_original(title, None)
    if orig.get("status") != "bound":
        return dict(orig, title=title)
    r = measure_video_length(orig["path"])
    r.update({"status": "ok", "title": title, "match": orig.get("match")})
    return r


def find_original(title, T):
    reg_path = nm.asset_path("video_sources.json")
    reg = nm.load_json(reg_path, {"sources": {}}) or {"sources": {}}
    e = reg.get("sources", {}).get(title)
    if e and os.path.isfile(e.get("path", "")):
        return {"status": "bound", "path": e["path"], "match": "registry"}
    vroot = CFG.get("video_root") or ""
    if not os.path.isdir(vroot):
        return {"status": "blocked", "reason": "원본 영상 폴더(%s)를 찾을 수 없음. Input/<영상제목>/ 폴더에 원본 영상을 넣어 주세요." % vroot}
    subs = [d for d in os.listdir(vroot) if os.path.isdir(os.path.join(vroot, d))]
    mt = nm.match_title(title, subs)
    method, cands = None, []
    if mt["status"] == "matched":
        folder = os.path.join(vroot, mt["folder"])
        files = [os.path.join(folder, f) for f in sorted(os.listdir(folder))
                 if os.path.splitext(f)[1].lower() in MEDIA_EXT]
        cands = _media_with_audio(files)
        if len(cands) == 0 and files:
            return {"status": "blocked", "reason": "원본에 오디오 스트림이 없음: " + folder}
        method = "title"
        if len(cands) > 1 and T is not None:
            near = [c for c in cands if abs(c["duration"] - T) <= 0.5]
            cands = near or cands
        if len(cands) > 1:
            vids = [c for c in cands if c["video"]]
            if len(vids) == 1:
                cands, method = vids, "title+video"
    if not cands and T is None:
        return {"status": "blocked",
                "reason": "%s\\%s 에 원본을 넣어 주세요. 넣은 뒤 다시 실행하면 자동으로 찾습니다." % (vroot, title)}
    if not cands:
        pool = []
        for dp, dns, fs in os.walk(vroot):
            if dp[len(vroot):].count(os.sep) > 2:
                dns[:] = []
                continue
            pool += [os.path.join(dp, f) for f in fs if os.path.splitext(f)[1].lower() in MEDIA_EXT]
        cands = [c for c in _media_with_audio(pool) if abs(c["duration"] - T) <= 0.5]
        method = "duration"
    if len(cands) == 1:
        c = cands[0]
        reg.setdefault("sources", {})[title] = {"path": c["path"], "match": method,
                                                 "duration": c["duration"],
                                                 "bound_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
        nm.save_json(reg_path, reg)
        out = {"status": "bound", "path": c["path"], "match": method, "duration": c["duration"]}
        if T is not None and abs(c["duration"] - T) > 0.5:
            out["warning"] = "원본 길이 %.3f초가 전체 길이 %.3f초와 0.5초 넘게 다름" % (c["duration"], T)
        return out
    if len(cands) > 1:
        return {"status": "ask", "reason": "원본 후보가 여러 개", "candidates": cands[:5]}
    return {"status": "blocked",
            "reason": "%s\\%s 에 원본을 넣어 주세요. 넣은 뒤 다시 실행하면 자동으로 찾습니다." % (vroot, title)}


# ---------------------------------------------------------------- audit (SA-02)
SENT_RE = re.compile(r"(?<=[.!?。！？])\s+|(?<=[。！？])")


def split_sentences(text):
    return [s for s in SENT_RE.split(text) if s.strip()]


def audit(script, job_dir, dub_sec, lang_folder):
    li = nm.lang_info(lang_folder) or {}
    with open(script, encoding="utf-8-sig") as f:
        text = f.read().replace("\r\n", "\n").strip("\n")
    os.makedirs(job_dir, exist_ok=True)
    frozen = os.path.join(job_dir, "script.txt")
    if os.path.exists(frozen):
        with open(frozen, encoding="utf-8") as f:
            if f.read() != text:
                raise NeedsHuman("스크립트 내용이 이전 job과 다름: 사람 확인 후 job 폴더를 새로 만들어야 함 (" + frozen + ")")
    else:
        with open(frozen, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    paras = [p for p in text.split("\n") if p.strip()]
    words = len(text.split())
    spoken = sum(1 for ch in text if ch.isalnum())
    limit = int(CFG.get("tts_chunk_chars", 4000))
    units = []
    for i, p in enumerate(paras, 1):
        if len(p) <= limit:
            units.append((i, p))
        else:
            for s in split_sentences(p):
                if len(s) > limit:
                    raise NeedsHuman("한 문장이 %d자를 넘어 문장 중간을 자르지 않고는 청킹할 수 없음 (문단 %d)" % (limit, i))
                units.append((i, s))
    chunks, cur = [], []
    for u in units:
        if cur and sum(len(x[1]) + 1 for x in cur) + len(u[1]) > limit:
            chunks.append(cur); cur = []
        cur.append(u)
    if cur:
        chunks.append(cur)
    all_sents = split_sentences(text.replace("\n", " "))
    out_chunks, consumed = [], 0
    for n, ch in enumerate(chunks, 1):
        body = "\n".join(x[1] for x in ch)
        path = os.path.join(job_dir, "chunk_%d.txt" % n)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)
        k = len(split_sentences(body.replace("\n", " ")))
        prev = " ".join(all_sents[max(0, consumed - 3):consumed]) if n > 1 else ""
        nxt = " ".join(all_sents[consumed + k:consumed + k + 1]) if n < len(chunks) else ""
        consumed += k
        out_chunks.append({"index": n, "chars": len(body), "start_para": ch[0][0], "end_para": ch[-1][0],
                           "path": path, "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
                           "previous_text": prev, "next_text": nxt})
    rate = li.get("rate") or 12.5
    est = spoken / rate
    notes = []
    target_wpm = round(words / (dub_sec / 60), 1) if dub_sec else None
    if not li.get("nospace") and target_wpm:
        if target_wpm < 120:
            notes.append("속도가 느려 부자연스러울 수 있음, 문장 부호 확인 권장")
        if target_wpm > 190:
            notes.append("과속, 분할 낭독 또는 속도 조절 필요")
    speed = 0.95 if est < 0.95 * dub_sec else 1.0
    risk = sorted(set(re.findall(r"\b\d[\d,.:%]*\b", text)))[:30]
    risk += sorted(set(re.findall(r"[\"“”「」『』][^\"“”「」『』]{1,40}[\"“”「」『』]", text)))[:20]
    if li.get("code") not in ("en", None):
        risk += sorted(set(re.findall(r"\b[A-Za-z][A-Za-z'\-]{2,}\b", text)))[:30]
    res = {"script_source": script, "script_frozen": frozen, "lang": li, "chars": len(text),
           "chars_engine": len(text), "spoken_chars": spoken, "words": words, "paragraphs": len(paras),
           "dub_sec": dub_sec, "target_wpm": target_wpm,
           "target_cps": round(spoken / dub_sec, 2) if dub_sec else None,
           "est_natural_sec": round(est, 1), "recommended_speed": speed,
           "single_call": len(out_chunks) == 1, "chunks": out_chunks, "risk_terms": risk, "notes": notes}
    nm.save_json(os.path.join(job_dir, "script_audit.json"), res)
    return res


# ---------------------------------------------------------------- fit (SA-05)
def choose_tempo(n0, N, notes):
    tmin, tmax = float(CFG.get("tempo_min", 0.90)), float(CFG.get("tempo_max", 1.20))
    if n0 > N:
        t = n0 / N
        if t > tmax:
            raise NeedsHuman("낭독이 구간보다 %.0f%% 김(tempo %.3f > %.2f). 문장을 줄이지 않으므로 사람 판단 필요"
                             % ((t - 1) * 100, t, tmax))
        return round(t, 6)
    d = (N - n0) / n0
    if d <= 0.05:
        return 1.0
    if d >= 0.40:
        notes.append("부족분 %.0f%% (40%% 이상): tempo %.2f + 쉼 대량 배분, 사람 청취 확인 필요" % (d * 100, tmin))
    return round(max(tmin, 1.0 / (1.0 + d / 2.0)), 6)


def fit_dub(srcs, N, notes):
    global _QUIET_RNG
    _QUIET_RNG = None  # 실행마다 같은 잡음(같은 입력 -> 같은 파일)
    gap = quiet_fill(int(round(CFG.get("tts_chunk_gap_ms", 150) / 1000 * SR)))  # 청크 사이도 완전한 0 금지
    parts = []
    # 청크 이음새: 각 청크 앞뒤를 짧게 페이드해 150ms 무음으로 이어질 때 뚝 끊기는 느낌을 줄인다(2026-11-29).
    cf = int(round(float(CFG.get("chunk_edge_fade_ms", 40)) / 1000 * SR))
    for i, s in enumerate(srcs):
        c = decode_mono(s)
        if len(srcs) > 1 and cf > 0 and len(c) > 2 * cf:
            c = c.copy()
            if i:
                c[:cf] *= np.linspace(0.0, 1.0, cf, dtype=np.float32)
            if i < len(srcs) - 1:
                c[-cf:] *= np.linspace(1.0, 0.0, cf, dtype=np.float32)
        if i:
            parts.append(gap)
        parts.append(c)
    x = np.concatenate(parts) if parts else np.zeros(0, np.float32)
    if len(x) == 0:
        raise RuntimeError("TTS 원본이 비어 있음")
    n0 = len(x)
    ceil = 10 ** (float(CFG.get("peak_ceiling_db", -1.0)) / 20)
    # 원본이 작게 나온 경우(예: 복제 보이스 녹음이 작음) 쉼 판정(-35dB 절대값) 전에 피크를 상한까지 올린다.
    # 그러지 않으면 작은 말소리가 쉼으로 잡혀 단어 사이·중간에 무음이 들어간다. (2026-11-27 일본어 실측: 원본 피크 -20.4dB)
    pre_gain = 1.0
    if CFG.get("dub_normalize_peak", True):
        p0 = float(np.abs(x).max())
        if 0 < p0 < ceil:
            pre_gain = ceil / p0
            x = (x * pre_gain).astype(np.float32)
            if pre_gain > 1.12:  # 1dB 넘게 올렸을 때만 기록
                notes.append("TTS 원본이 작아(피크 %.1fdB) 낭독 전체를 %+.1fdB 올림(피크 %.1fdB 기준)"
                             % (20 * np.log10(p0), 20 * np.log10(pre_gain), float(CFG.get("peak_ceiling_db", -1.0))))
    tempo = choose_tempo(n0, N, notes)
    y = stretch(x, tempo)
    n1 = len(y)
    thr_db = gap_threshold_db(y)
    if thr_db > float(CFG.get("silence_threshold_db", -35.0)):
        notes.append("원본에 잡음 바닥이 있어 쉼 판정 기준을 %.1fdB로 올림(기본 %.0fdB)"
                     % (thr_db, float(CFG.get("silence_threshold_db", -35.0))))
    gaps = find_gaps(y, thr_db=thr_db)
    deficit = N - n1
    added = np.zeros(len(gaps), dtype=np.int64)
    tail = 0
    if deficit > 0:
        if len(gaps) >= 3:
            # 늘리는 양 상한(구간당 +3초)과 함께, 원래 쉼 + 늘린 쉼 합계도 상한(기본 2.9초) 안으로.
            # QC(AC: 3초 넘는 무음 5개 미만)에서 원래 길던 쉼에 +3초가 붙어 넘친 사례 때문.
            add_cap = float(CFG.get("gap_max_add_sec", 3.0)) * SR
            tot_cap = float(CFG.get("gap_max_total_sec", 2.9)) * SR
            caps = [max(0.0, min(add_cap, tot_cap - (e - s))) for s, e in gaps]
            added, left = allocate(deficit, [e - s for s, e in gaps], caps)
            if left > 0:
                tail = left
                notes.append("모든 쉼이 상한(3초)에 닿아 %.3f초를 끝 무음으로 둠" % (left / SR))
        else:
            tail = deficit
            notes.append("쉼 구간 %d개(3개 미만) -> 끝 무음 %.3f초 허용" % (len(gaps), deficit / SR))
        # gap_fill_room_tone=false: 늘린 쉼을 그 쉼의 소리(숨소리 포함)로 반복하지 않고 디지털 무음으로 채우되,
        # 앞뒤를 짧게 페이드해 배경이 뚝 끊기지 않게 한다.
        # (반복된 숨소리가 "헥, 헥, 헥"처럼 들려 거슬림)
        use_rt = CFG.get("gap_fill_room_tone", True)
        fade_n = int(round(float(CFG.get("gap_fill_fade_ms", 30)) / 1000 * SR))
        pieces, prev, fade_in = [], 0, 0
        for (s, e), ex in zip(gaps, added):
            mid = (s + e) // 2
            seg = y[prev:mid].copy()
            if fade_in:
                f = min(fade_in, len(seg))
                seg[:f] *= np.linspace(0.0, 1.0, f, dtype=np.float32)
                fade_in = 0
            if ex and not use_rt:
                f = min(fade_n, mid - s, len(seg))
                if f > 0:
                    seg[-f:] *= np.linspace(1.0, 0.0, f, dtype=np.float32)
                pieces.append(seg)
                pieces.append(quiet_fill(int(ex)))
                fade_in = min(fade_n, e - mid)
            else:
                pieces.append(seg)
                if ex:
                    pieces.append(room_tone(y[s:e], int(ex)))
            prev = mid
        last = y[prev:].copy()
        if fade_in:
            f = min(fade_in, len(last))
            last[:f] *= np.linspace(0.0, 1.0, f, dtype=np.float32)
        pieces.append(last)
        if tail:
            pieces.append(np.zeros(tail, dtype=np.float32))
        y = np.concatenate(pieces)
    elif deficit < 0:
        excess = -deficit
        ts = max(0, trailing_silence(y) - int(0.05 * SR))
        cut = min(excess, ts)
        if cut:
            y = y[:len(y) - cut]
            excess -= cut
        if excess > 0:
            keep = int(0.10 * SR)
            room = [max(0, (e - s) - keep) for s, e in gaps]
            if sum(room) < excess:
                raise NeedsHuman("구간보다 %.3f초 김, 줄일 쉼이 부족" % (excess / SR))
            rm, _ = allocate(excess, room, max(room) if room else 0)
            pieces, prev = [], 0
            for (s, e), r in zip(gaps, rm):
                mid = (s + e) // 2
                pieces.append(y[prev:mid - int(r) // 2])
                prev = mid + (int(r) - int(r) // 2)
            pieces.append(y[prev:])
            y = np.concatenate(pieces)
    if len(y) != N:  # 반올림 잔여(수 샘플)는 끝에서 흡수
        y = y[:N] if len(y) > N else np.concatenate([y, np.zeros(N - len(y), np.float32)])
    fade = int(round(CFG.get("seam_fade_ms", 5) / 1000 * SR))
    if fade and N > 2 * fade:
        ramp = np.linspace(0.0, 1.0, fade, endpoint=False, dtype=np.float32)
        y = y.copy()
        y[:fade] *= ramp
        y[-fade:] *= ramp[::-1]
    peak = float(np.abs(y).max()) if N else 0.0
    gain = 1.0
    if peak > ceil:
        gain = ceil / peak
        y = (y * gain).astype(np.float32)
    add_sec = added / SR
    long_pauses = [((e - s) + a) / SR for (s, e), a in zip(gaps, added)]
    stats = {"raw_sec": n0 / SR, "tempo": tempo, "stretched_sec": n1 / SR, "gaps": len(gaps),
             "gap_total_sec": round(sum(e - s for s, e in gaps) / SR, 3),
             "added_sec": round(float(added.sum() + tail) / SR, 3), "tail_silence_sec": round(tail / SR, 3),
             "add_per_gap_sec": ({"min": round(float(add_sec.min()), 3), "median": round(float(np.median(add_sec)), 3),
                                  "max": round(float(add_sec.max()), 3)} if len(add_sec) else None),
             "pauses_over_1_5s_ratio": round(sum(p > 1.5 for p in long_pauses) / len(long_pauses), 3) if long_pauses else 0.0,
             "dub_peak_db": round(20 * np.log10(max(peak * gain, 1e-9)), 2), "gain_applied": round(gain, 4),
             "pre_gain_db": round(20 * np.log10(pre_gain), 2),
             "gap_threshold_db": thr_db,
             "gap_fill": "room_tone" if CFG.get("gap_fill_room_tone", True) else "quiet_noise_fade",
             "seam_fade_ms": CFG.get("seam_fade_ms", 5)}
    if stats["pauses_over_1_5s_ratio"] > 0.20:
        notes.append("1.5초 넘는 쉼이 %.0f%% (20%% 초과): 청취 확인 권장" % (stats["pauses_over_1_5s_ratio"] * 100))
    return y, stats


def original_cache(src, job_root):
    """원본 디코딩 결과를 영상 단위로 캐시. 재사용 조건은 원본 파일 해시 일치."""
    h = sha256_file(src)
    d = os.path.join(job_root, "_source")
    os.makedirs(d, exist_ok=True)
    # v2: 오디오 시작 지연을 반영한 디코딩(2026-11-29). 예전 캐시(지연 미반영)는 쓰지 않는다.
    path = os.path.join(d, "original_v2_%s.s16" % h[:16])
    if os.path.exists(path):
        return np.fromfile(path, dtype="<i2").reshape(-1, 2), h
    a = decode_stereo_s16(src)
    for f in os.listdir(d):
        if f.startswith("original_") and f.endswith(".s16"):
            os.remove(os.path.join(d, f))
    a.tofile(path + ".part")
    os.replace(path + ".part", path)
    return a, h


_GUARD_SEEDS = {"intro": 101, "dub": 202, "outro": 303}


def zero_runs(frames, min_samples):
    """모든 채널이 정확히 0인 구간 [(시작, 끝)] (min_samples 이상만). frames: (n, ch) int16 또는 (n,)."""
    if len(frames) == 0:
        return []
    z = (frames == 0) if frames.ndim == 1 else np.all(frames == 0, axis=1)
    d = np.diff(np.concatenate([[0], z.astype(np.int8), [0]]))
    st, en = np.where(d == 1)[0], np.where(d == -1)[0]
    return [(int(s), int(e)) for s, e in zip(st, en) if e - s >= min_samples]


def guard_digital_silence(frames, part):
    """디지털 무음 가드(2026-11-29, 모든 영상 공통). 유튜브 오디오 트랙은 완전한 0(디지털 무음)이 길게 있으면
    '처리 실패'가 났다(쉼을 0으로 채운 파일: 무음 95곳·32%). 그래서 어느 구간이든
    모든 채널이 0인 구간이 guard_min_ms 이상이면 들리지 않는 고른 잡음(gap_fill_noise_dbfs)으로 바꾼다.
    소리가 있는 샘플은 한 개도 바꾸지 않는다. 구간(part)·위치별 시드라 같은 입력이면 같은 결과(AC-9),
    verify_audio도 원본 인트로·아웃트로에 같은 가드를 적용해 비교한다(AC-13)."""
    if not CFG.get("digital_silence_guard", True) or len(frames) == 0:
        return frames, 0
    min_n = max(1, int(round(float(CFG.get("guard_min_ms", 10)) / 1000 * SR)))
    runs = zero_runs(frames, min_n)
    if not runs:
        return frames, 0
    out = frames.copy()
    amp = 10 ** (float(CFG.get("gap_fill_noise_dbfs", -72.0)) / 20) * 32767.0
    filled = 0
    for s, e in runs:
        rng = np.random.default_rng([_GUARD_SEEDS.get(part, 909), s])
        n = e - s
        noise = np.round(rng.standard_normal(n) * amp)
        noise[noise == 0] = 1.0  # 잡음 자체가 0이 되지 않게
        noise = np.clip(noise, -32768, 32767).astype("<i2")
        out[s:e] = noise[:, None] if out.ndim == 2 else noise
        filled += n
    return out, filled


def cut_regions(orig, b1, b2, total):
    """원본(스테레오 s16)에서 인트로 [0,b1)과 아웃트로 [b2,total)을 자른다. 원본 오디오가 조금 짧으면
    모자란 샘플만 0으로 채운다(AAC 앞뒤 패딩 차이 등). 반환 (intro, outro, 채운 샘플 수)."""
    intro, outro = orig[:b1], orig[b2:total]
    short = (b1 - len(intro)) + (total - b2 - len(outro))
    if short:
        intro = np.vstack([intro, np.zeros((b1 - len(intro), 2), "<i2")])
        outro = np.vstack([outro, np.zeros((total - b2 - len(outro), 2), "<i2")])
    return intro, outro, short


def corr(a, b):
    n = min(len(a), len(b))
    if n < SR // 10:
        return 0.0
    a = a[:n:4].astype(np.float64); b = b[:n:4].astype(np.float64)
    a -= a.mean(); b -= b.mean()
    den = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / den) if den else 0.0


def write_wav(path, frames_s16):
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.ascontiguousarray(frames_s16, dtype="<i2").tobytes())


def fit(srcs, regions_path, job_dir, out=None):
    R = nm.load_json(regions_path)
    if not R or R.get("status") != "ok":
        raise NeedsHuman("regions.json 상태가 ok가 아님: " + str(regions_path))
    reg, total = R["regions"], R["total_samples"]
    out = out or os.path.join(job_dir, "output.wav")
    notes = []
    with JobLock(job_dir):
        y, stats = fit_dub(srcs, reg["dub"]["samples"], notes)
        dub = np.round(np.clip(y, -1.0, 1.0) * 32767.0).astype("<i2")
        dub = np.column_stack([dub, dub])
        intro = np.zeros((0, 2), "<i2")
        outro = np.zeros((0, 2), "<i2")
        src_info = {}
        if reg["intro"]["samples"] or reg["outro"]["samples"]:
            src = (R.get("original") or {}).get("path")
            if not src or not os.path.isfile(src):
                raise NeedsHuman("원본이 필요한데 경로가 없음: " + str(src))
            orig, h = original_cache(src, os.path.dirname(regions_path))
            b1 = reg["intro"]["samples"]
            b2 = b1 + reg["dub"]["samples"]
            intro, outro, short = cut_regions(orig, b1, b2, total)
            if short and R.get("youtube_confirmed") and len(orig) < total and len(orig) > b2:
                # 유튜브 영상이 원본보다 길다: 아웃트로 원본 소리는 끝까지 그대로, 그 뒤만 짧은 페이드 + 들리지 않는 잡음.
                have = len(orig) - b2
                fade = min(have, int(SR * float(CFG.get("gap_fill_fade_ms", 30)) / 1000))
                if fade:
                    ramp = np.linspace(1.0, 0.0, fade)[:, None]
                    outro[have - fade:have] = (outro[have - fade:have].astype(np.float64) * ramp).astype("<i2")
                pad = quiet_fill(total - b2 - have)
                outro[have:] = np.round(np.clip(pad, -1.0, 1.0) * 32767.0).astype("<i2")[:, None] if pad.ndim == 1 else pad
                notes.append("유튜브 길이에 맞춰 원본이 끝난 뒤 %.3f초를 들리지 않는 잡음으로 채움" % (short / SR))
                stats["youtube_tail_pad_sec"] = short / SR
                short = 0
            if short > 0.05 * SR:
                raise NeedsHuman("원본 오디오가 전체 길이보다 %.3f초 짧음" % (short / SR))
            if short:
                notes.append("원본 오디오 끝이 %d샘플(%.1fms) 짧아 0으로 채움" % (short, short / SR * 1000))
            src_info = {"path": src, "sha256": h,
                        "intro_sha256": hashlib.sha256(intro.tobytes()).hexdigest(),
                        "outro_sha256": hashlib.sha256(outro.tobytes()).hexdigest()}
            tmpl = {}
            for part, seg in (("intro", intro), ("outro", outro)):
                tp = nm.asset_path("brand", part + ".wav")
                if len(seg) == 0:
                    continue
                if os.path.exists(tp):
                    t = decode_mono(tp)
                    c = corr(seg.mean(axis=1) / 32768.0, t)
                    tmpl[part] = {"template": tp, "corr": round(c, 3), "known": c >= 0.90}
                    if c < 0.90:
                        notes.append("이 영상은 새 %s입니다(상관도 %.2f). 템플릿으로 등록할까요?" % (part, c))
                else:
                    tmpl[part] = {"template": None, "known": None}
                    notes.append("%s 템플릿 없음: 등록할까요? (판정용으로만 쓰임)" % part)
            src_info["templates"] = tmpl
        # 디지털 무음 가드: 어느 구간이든 완전한 0 구간을 남기지 않는다(유튜브 오디오 트랙 처리 실패 방지).
        guarded = {}
        intro, guarded["intro"] = guard_digital_silence(intro, "intro")
        dub, guarded["dub"] = guard_digital_silence(dub, "dub")
        outro, guarded["outro"] = guard_digital_silence(outro, "outro")
        if any(guarded.values()):
            notes.append("디지털 무음 가드: 완전한 0 구간 %s 샘플을 들리지 않는 잡음으로 바꿈"
                         % ", ".join("%s %d(%.1fms)" % (k, v, v / SR * 1000) for k, v in guarded.items() if v))
        stats["digital_silence_guarded_samples"] = guarded
        full = np.vstack([intro, dub, outro])
        if len(full) != total or len(intro) + len(dub) + len(outro) != total:
            raise RuntimeError("구간 합 불일치: %d+%d+%d != %d" % (len(intro), len(dub), len(outro), total))
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        part = out + ".part"
        write_wav(part, full)
        with wave.open(part, "rb") as w:
            nf = w.getnframes()
        dur = probe_duration(part)
        if nf != total or abs(dur - total / SR) > 0.0005:
            os.remove(part)
            raise RuntimeError("길이 불일치: %d샘플/%.6f초 != %d" % (nf, dur, total))
        os.replace(part, out)
    plan = {"wav_path": out, "srcs": srcs, "regions_path": regions_path, "regions": reg, "total_samples": total, "final_sec": total / SR,
            "sample_rate": SR, "original": src_info, "job_dir": job_dir, "notes": notes, **stats}
    nm.save_json(os.path.join(job_dir, "fit_plan.json"), plan)
    return plan


def register_template(job_dir, part):
    plan = nm.load_json(os.path.join(job_dir, "fit_plan.json"))
    reg = plan["regions"]
    s, n = reg[part]["start_sample"], reg[part]["samples"]
    if not n:
        raise NeedsHuman("%s 구간이 없음" % part)
    with wave.open(plan["wav_path"], "rb") as w:
        w.setpos(s)
        data = w.readframes(n)
    dst = nm.asset_path("brand", part + ".wav")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    write_wav(dst + ".part", np.frombuffer(data, "<i2").reshape(-1, 2))
    os.replace(dst + ".part", dst)
    return {"template": dst, "sec": n / SR}


# ---------------------------------------------------------------- CLI
def _opt(a, name, multi=False, default=None):
    vals = [a[i + 1] for i, x in enumerate(a) if x == name and i + 1 < len(a)]
    return vals if multi else (vals[-1] if vals else default)


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    cmd, a = argv[0], argv[1:]
    try:
        if cmd == "preflight":
            pos = []
            i = 0
            while i < len(a):
                if a[i] == "--duration":
                    i += 2
                elif a[i] in ("--no-outro", "--youtube"):
                    i += 1
                else:
                    pos.append(a[i]); i += 1
            r = preflight(" ".join(pos), _opt(a, "--duration"), "--no-outro" in a, "--youtube" in a)
            nm.emit(r)
            return 0 if r["status"] == "ok" else 2
        if cmd == "video-length":
            r = video_length(" ".join(a))
            nm.emit(r)
            return 0 if r.get("status") == "ok" else 2
        if cmd == "audit":
            nm.emit(audit(a[0], _opt(a, "--job-dir"), float(_opt(a, "--dub-sec")), _opt(a, "--lang-folder")))
            return 0
        if cmd == "fit":
            nm.emit(fit(_opt(a, "--src", True), _opt(a, "--regions"), _opt(a, "--job-dir"), _opt(a, "--out")))
            return 0
        if cmd == "register-template":
            nm.emit(register_template(_opt(a, "--job-dir"), _opt(a, "--part")))
            return 0
    except NeedsHuman as e:
        nm.emit({"status": "ask", "reason": str(e)})
        return 2
    except Exception as e:  # noqa: BLE001
        nm.emit({"status": "failed", "reason": str(e)})
        return 1
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
