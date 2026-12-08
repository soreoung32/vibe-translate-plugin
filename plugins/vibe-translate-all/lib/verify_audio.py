"""tts-dub 오디오 검수 (기획서 v2.3의 3.2 합격 기준, SA-06). 측정으로만 판정한다.

사용법
  python -X utf8 lib/verify_audio.py check --job-dir <dir> --name <English영어.wav> [--repro]
      job_dir의 output.wav, fit_plan.json, job.json, script.txt를 읽어 AC 항목을 검사
      -> qc_report.json (verdict: pass | fail, manual: 사람 청취가 필요한 항목)
  python -X utf8 lib/verify_audio.py riff <wav>
      RIFF 청크 목록만 출력

자동 검사: AC-1 길이, AC-2 샘플 수, AC-3 포맷, AC-4 RIFF 청크, AC-5 피크·클리핑(낭독 구간),
AC-6 역전사(whisper_python 설정 시), AC-8 파일명, AC-9 재현성(--repro), AC-10 보이스,
AC-12 구간 합, AC-13 원본 구간 동일성, AC-14 이음새, 긴 무음 수, 라우드니스(기록).
사람 확인: AC-7 음악·효과음, AC-11 청크 이음새, (Whisper 없으면) AC-6.
"""
import difflib
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naming as nm  # noqa: E402
import fit_duration as fd  # noqa: E402

SR = fd.SR


def riff_chunks(path):
    out = []
    with open(path, "rb") as f:
        head = f.read(12)
        if len(head) < 12 or head[:4] != b"RIFF" or head[8:12] != b"WAVE":
            return None
        while True:
            h = f.read(8)
            if len(h) < 8:
                break
            cid, size = h[:4].decode("latin-1"), struct.unpack("<I", h[4:])[0]
            out.append({"id": cid, "size": size})
            f.seek(size + (size & 1), 1)
    return out


def read_frames(path):
    with wave.open(path, "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").reshape(-1, w.getnchannels())


def loudness(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True)
    err = p.stderr.decode("utf-8", "replace")
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    return (float(i[-1]) if i else None), (float(tp[-1]) if tp else None)


def whisper_text(path, lang_code):
    py = nm.config().get("whisper_python") or ""
    if not py or not os.path.exists(py):
        return None
    code = ("import sys\nfrom faster_whisper import WhisperModel\n"
            "m=WhisperModel('small',compute_type='int8')\n"
            "seg,_=m.transcribe(sys.argv[1],language=(sys.argv[2] or None))\n"
            "sys.stdout.reconfigure(encoding='utf-8')\nprint(' '.join(s.text.strip() for s in seg))\n")
    p = subprocess.run([py, "-c", code, path, (lang_code or "").split("-")[0]], capture_output=True)
    return p.stdout.decode("utf-8", "replace").strip() if p.returncode == 0 else None


def words(s):
    return re.findall(r"\w+", s.lower())


def check(job_dir, name, repro=False):
    wav = os.path.join(job_dir, "output.wav")
    plan = nm.load_json(os.path.join(job_dir, "fit_plan.json"), {})
    job = nm.load_json(os.path.join(job_dir, "job.json"), {}) or {}
    rep = {"verdict": None, "wav": wav, "notes": [], "manual": []}
    fails = []

    def put(k, ok, **kw):
        res = ("pass" if ok else "fail") if isinstance(ok, (bool, np.bool_)) else ok
        rep[k] = {"result": res, **kw}
        if res == "fail":
            fails.append(k)

    if not os.path.exists(wav) or not plan:
        rep["verdict"] = "fail"
        rep["notes"].append("output.wav 또는 fit_plan.json 없음")
        return rep
    total = plan["total_samples"]
    reg = plan["regions"]
    info = fd.probe(wav)
    dur = float(info["format"]["duration"])
    put("AC-1", abs(dur - total / SR) < 5e-7, value="%.6f" % dur, target="%.6f" % (total / SR))
    a = read_frames(wav)
    put("AC-2", len(a) == total, samples=len(a), target=total)
    st = [s for s in info["streams"] if s.get("codec_type") == "audio"][0]
    put("AC-3", st.get("codec_name") == "pcm_s16le" and int(st.get("sample_rate", 0)) == SR
        and int(st.get("channels", 0)) == 2, codec=st.get("codec_name"), sample_rate=st.get("sample_rate"),
        channels=st.get("channels"))
    ch = riff_chunks(wav) or []
    put("AC-4", [c["id"] for c in ch] == ["fmt ", "data"], chunks=[c["id"] for c in ch])
    b1 = reg["intro"]["samples"]
    b2 = b1 + reg["dub"]["samples"]
    d = a[b1:b2].astype(np.float64) / 32768.0
    peak = float(np.abs(d).max()) if len(d) else 0.0
    clipped = int((np.abs(d) > 0.999).sum())
    peak_db = 20 * np.log10(max(peak, 1e-9))
    put("AC-5", clipped == 0 and peak_db <= -0.5, peak_db=round(peak_db, 2), clipped=clipped,
        scope="낭독 구간(인트로·아웃트로는 원본 그대로라 검사 제외)")
    whole_clip = int((np.abs(a.astype(np.int32)) >= 32735).sum())
    if whole_clip:
        rep["notes"].append("원본 구간(인트로/아웃트로)에 0.999 넘는 샘플 %d개: 원본 그대로 유지" % whole_clip)
    # AC-6
    script = os.path.join(job_dir, "script.txt")
    lang = (job.get("language") or {})
    txt = whisper_text(wav, lang.get("code") or lang.get("bcp47")) if os.path.exists(script) else None
    if txt is None:
        put("AC-6", "manual", reason="Whisper 미설정(assets/config.json whisper_python) -> 처음·마지막 문장 청취 확인")
        rep["manual"].append("AC-6 첫 문장과 마지막 문장이 들리는지 확인")
    else:
        ref = words(open(script, encoding="utf-8").read())
        hyp = words(txt)
        ratio = difflib.SequenceMatcher(None, ref, hyp).ratio()
        put("AC-6", ratio >= 0.98, word_match=round(ratio, 4))
    put("AC-7", "manual", reason="배경음악·효과음 없음은 사람 청취 1회")
    rep["manual"].append("AC-7 배경음악·효과음이 없는지 청취")
    put("AC-8", bool(re.fullmatch(r"[A-Za-z]+[가-힣]+\.wav", name or "")), name=name)
    if repro:
        rdir = os.path.join(job_dir, "_repro")
        r = fd.fit(plan["srcs"], plan["regions_path"], rdir, os.path.join(rdir, "output.wav"))
        h1, h2 = fd.sha256_file(wav), fd.sha256_file(r["wav_path"])
        put("AC-9", h1 == h2, sha_first=h1[:16], sha_second=h2[:16])
        os.remove(r["wav_path"])
    else:
        put("AC-9", "skipped", reason="--repro 없이 실행")
    # AC-10: 크리에이터 본인 복제 보이스(my_voice)로 만들었는지
    reg_v = (nm.load_json(nm.asset_path("voice_registry.json"), {}) or {}).get("my_voice", {})
    tts = (job.get("stages") or {}).get("tts") or {}
    vid = tts.get("voice_id")
    put("AC-10", bool(vid) and vid == reg_v.get("voice_id"), voice_id=vid, registry=reg_v.get("voice_id"),
        voice_name=tts.get("voice_name"))
    if (tts.get("chunks") or 1) > 1:
        put("AC-11", "manual", reason="청크 %d개: 경계 전후 10초 청취" % tts.get("chunks"))
        rep["manual"].append("AC-11 청크 경계 전후 청취")
    else:
        put("AC-11", "pass", reason="청크 1개(경계 없음)")
    s = reg["intro"]["samples"] + reg["dub"]["samples"] + reg["outro"]["samples"]
    put("AC-12", s == total == len(a), intro=reg["intro"]["samples"], dub=reg["dub"]["samples"],
        outro=reg["outro"]["samples"], total=total)
    if reg["intro"]["samples"] or reg["outro"]["samples"]:
        src = (plan.get("original") or {}).get("path")
        o = fd.decode_stereo_s16(src)  # 캐시가 아니라 원본에서 새로 디코딩
        oi, oo, _ = fd.cut_regions(o, b1, b2, total)
        # fit과 같은 디지털 무음 가드를 적용한 원본과 비교(소리가 있는 샘플은 가드가 바꾸지 않음)
        oi, _ = fd.guard_digital_silence(oi, "intro")
        oo, _ = fd.guard_digital_silence(oo, "outro")
        pad = int(round(float(plan.get("youtube_tail_pad_sec") or 0) * SR))
        if pad:
            # 유튜브 길이가 원본보다 길어 끝을 잡음으로 채운 경우: 원본이 있는 부분만 비교(끝 페이드 30ms 제외)
            fade = int(SR * float(fd.CFG.get("gap_fill_fade_ms", 30)) / 1000)
            k = max(0, len(oo) - pad - fade)
            same = (hashlib.sha256(a[:b1].tobytes()).digest() == hashlib.sha256(oi.tobytes()).digest()
                    and hashlib.sha256(a[b2:b2 + k].tobytes()).digest() == hashlib.sha256(oo[:k].tobytes()).digest())
            put("AC-13", same, region_hash_match=same, source=src, youtube_tail_pad_sec=round(pad / SR, 3))
        else:
            same = (hashlib.sha256(a[:b1].tobytes()).digest() == hashlib.sha256(oi.tobytes()).digest()
                    and hashlib.sha256(a[b2:].tobytes()).digest() == hashlib.sha256(oo.tobytes()).digest())
            put("AC-13", same, region_hash_match=same, source=src)
        jumps = []
        for b in (b1, b2):
            if 0 < b < len(a):
                jumps.append(round(float(np.abs(a[b].astype(np.int32) - a[b - 1].astype(np.int32)).max()) / 32768, 4))
        # 가드 잡음(-72dBFS ≈ ±8 LSB)이 경계에 올 수 있어 32 LSB(-60dBFS)까지 허용
        fade_ok = abs(int(a[b1][0])) <= 32 and abs(int(a[b2 - 1][0])) <= 32
        click = any(j > 0.1 for j in jumps)
        res = True if fade_ok and not click else ("warn" if fade_ok else False)
        put("AC-14", res, seam_jumps=jumps, fade_ms=plan.get("seam_fade_ms"), fade_ok=fade_ok)
        if res == "warn":
            rep["manual"].append("AC-14 이음새 청취: 원본 쪽 경계 진폭이 커서(원본은 고치지 않음) 확인 필요")
    else:
        put("AC-13", "n/a", reason="인트로·아웃트로 없음")
        put("AC-14", "n/a", reason="이음새 없음")
    mono = d.mean(axis=1).astype(np.float32) if len(d) else np.zeros(0, np.float32)
    long_sil = fd.find_gaps(mono, min_sec=3.0)
    rep["long_silences"] = len(long_sil)
    if len(long_sil) >= 5:
        fails.append("silence")
        rep["notes"].append("3초 넘는 무음 %d개(5개 이상): 배분 실패" % len(long_sil))
    # AC-15 디지털 무음(2026-11-29): 모든 채널이 정확히 0인 구간. 유튜브 오디오 트랙 "처리 실패" 원인.
    # 파형이 0을 지나는 낱개 샘플은 세지 않고, guard_min_ms(10ms) 이상 이어진 0 구간만 센다.
    # 기준 근거: 업로드 성공 파일의 최장 0 구간 0.15초, 실패 파일(v3)은 2.04초짜리 95곳(144초, 32%).
    zmax = float(fd.CFG.get("ac15_max_zero_run_ms", 200)) / 1000
    zlim = float(fd.CFG.get("ac15_max_zero_ratio", 0.01))
    zr = fd.zero_runs(a, max(1, int(round(float(fd.CFG.get("guard_min_ms", 10)) / 1000 * fd.SR))))
    zlen = [(e - s) / fd.SR for s, e in zr]
    longest = max(zlen) if zlen else 0.0
    ztotal = sum(zlen)
    zratio = ztotal / (len(a) / fd.SR) if len(a) else 0.0
    ok15 = longest <= zmax and zratio <= zlim
    put("AC-15", ok15, longest_zero_run_sec=round(longest, 4), zero_total_sec=round(ztotal, 3),
        zero_ratio=round(zratio, 5), limit_run_sec=zmax, limit_ratio=zlim,
        runs_over_limit=[(round(s / fd.SR, 3), round((e - s) / fd.SR, 3)) for s, e in zr if (e - s) / fd.SR > zmax][:10])
    if not ok15:
        rep["notes"].append("AC-15 완전한 디지털 무음이 남아 있음(최장 %.3f초, 전체 %.3f초): 유튜브 업로드 실패 위험"
                            % (longest, ztotal))
    lufs, tp = loudness(wav)
    rep["lufs"], rep["true_peak_dbfs"] = lufs, tp
    if lufs is not None and abs(lufs + 16) > 1:
        rep["notes"].append("통합 음량 %.1f LUFS (권장 -16±1, 기록만)" % lufs)
    rep["verdict"] = "fail" if fails else "pass"
    rep["failed"] = fails
    nm.save_json(os.path.join(job_dir, "qc_report.json"), rep)
    return rep


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    if argv[0] == "riff":
        nm.emit(riff_chunks(argv[1]))
        return 0
    if argv[0] == "check":
        a = argv[1:]
        r = check(fd._opt(a, "--job-dir"), fd._opt(a, "--name"), "--repro" in a)
        nm.emit(r)
        return 0 if r["verdict"] == "pass" else 2
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
