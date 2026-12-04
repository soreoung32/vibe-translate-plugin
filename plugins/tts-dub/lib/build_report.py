"""tts-dub 전달·요약 (SA-07, 11.3).

사용법
  python -X utf8 lib/build_report.py deliver --job-dir <dir> --dest <Audio files/<영상>/<언어 폴더>/<파일명>>
      QC가 pass인 output.wav만 최종 경로로 복사(.part -> os.replace), 크기·MD5·3종 표기 기록 -> delivery.json
  python -X utf8 lib/build_report.py summary
      jobs/*/*/job.json을 모아 영상·언어별 요약표 -> jobs/_report.md
"""
import hashlib
import os
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naming as nm  # noqa: E402

UPLOAD_NOTES = [
    "YouTube Studio > 자막/오디오 > 오디오 트랙 추가에서 WAV 원본을 그대로 올린다.",
    "확장자와 내용이 같은지 확인한다(내려받을 때 .mp3로 저장되면 이름을 .wav로 바꾸지 말고 원본 WAV를 다시 쓴다).",
    "처리 중 95%에서 멈추면 30분까지 기다린다.",
    "새로고침 뒤에도 같으면 그 트랙을 지우고 다시 올린다.",
    "그래도 같으면 자동 더빙 설정을 끄고 다시 올린다. 판단은 사람이 한다.",
]


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def deliver(job_dir, dest):
    qc = nm.load_json(os.path.join(job_dir, "qc_report.json"), {}) or {}
    if qc.get("verdict") != "pass":
        return {"status": "refused", "reason": "QC가 pass가 아님: %s" % qc.get("failed")}
    name = os.path.basename(dest)
    li = nm.lang_info(os.path.basename(os.path.dirname(dest))) or {}
    if name != li.get("file"):
        return {"status": "refused", "reason": "파일명 규칙 불일치: %s (기대 %s)" % (name, li.get("file"))}
    src = os.path.join(job_dir, "output.wav")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest + ".part")
    os.replace(dest + ".part", dest)
    if md5(src) != md5(dest):
        return {"status": "failed", "reason": "복사 후 MD5 불일치"}
    plan = nm.load_json(os.path.join(job_dir, "fit_plan.json"), {})
    out = {"status": "done", "final_name": name, "path": dest, "size_bytes": os.path.getsize(dest),
           "md5": md5(dest), "duration_sec": plan.get("final_sec"),
           "labels": {"ko": li.get("ko"), "en": li.get("en"), "filename": name},
           "manual_checks": qc.get("manual", []), "upload_notes": UPLOAD_NOTES,
           "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}
    nm.save_json(os.path.join(job_dir, "delivery.json"), out)
    return out


def summary():
    root = nm.data_path("jobs")
    rows = []
    if os.path.isdir(root):
        for v in sorted(os.listdir(root)):
            vd = os.path.join(root, v)
            if not os.path.isdir(vd) or v.startswith("_"):
                continue
            R = nm.load_json(os.path.join(vd, "regions.json"), {}) or {}
            for l in sorted(os.listdir(vd)):
                j = nm.load_json(os.path.join(vd, l, "job.json"))
                if not j:
                    continue
                st = j.get("stages", {})
                rows.append({"video": R.get("title", v), "lang": (j.get("language") or {}).get("folder", l),
                             "total": R.get("total_sec"), "source": R.get("source"),
                             "qc": (st.get("qc") or {}).get("status"),
                             "delivery": (st.get("delivery") or {}).get("status"),
                             "reason": "; ".join(j.get("notes", [])[-2:])})
    lines = ["# tts-dub 요약", "", "| 순번 | 영상 제목 | 언어 | 길이(출처) | QC | 전달 | 메모 |", "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        lines.append("| %d | %s | %s | %s (%s) | %s | %s | %s |" % (
            i, r["video"], r["lang"], "%.3f초" % r["total"] if r["total"] else "-", r["source"] or "-",
            r["qc"] or "-", r["delivery"] or "-", r["reason"] or ""))
    path = os.path.join(root, "_report.md")
    os.makedirs(root, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return {"report": path, "rows": rows}


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv else None
    if argv[:1] == ["deliver"]:
        r = deliver(opt("--job-dir"), opt("--dest"))
        nm.emit(r)
        return 0 if r["status"] == "done" else 2
    if argv[:1] == ["summary"]:
        nm.emit(summary())
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
