"""tts-dub 공용: 설정, 제목 매칭, 길이 파싱, 언어 폴더·파일명, 경로 탐색, 배치 순서, job.json.

기획서 v2.3의 2.4(제목 매칭), 2.5(길이), 2.6(경로), 2.7·10장(파일명), 2.11(배치), 2.12(슬러그)를
코드로 옮긴 것. 판단(후보가 여러 개일 때 묻기)은 에이전트가 하고, 이 파일은 계산만 한다.

사용법 (항상 python -X utf8 lib/naming.py ...)
  match <제목>                      Input 폴더명 매칭 결과(JSON)
  duration <길이 문자열>            초 단위로 변환 (예: 10:47, 642.167, 9분 12초)
  discover <제목> [--lang L ...]    언어 폴더·스크립트·산출물 경로·완료 여부·job 폴더
  pending                           배치 대상(미처리) 영상 목록, 폴더 생성시각 오름차순
  job-update <job_dir> <stage> <json>   job.json의 stages.<stage>에 값 병합
  job-show <job_dir>                job.json 출력
"""
import difflib
import hashlib
import json
import os
import re
import sys
import time
import unicodedata

LIB = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(LIB)


# ---------------------------------------------------------------- 설정
def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def config():
    c = load_json(os.path.join(REPO, "assets", "config.json"), {}) or {}
    c.setdefault("data_root", REPO)
    c.setdefault("video_root", "Input")
    if c["video_root"] and not os.path.isabs(c["video_root"]):
        c["video_root"] = os.path.join(c["data_root"], c["video_root"])
    c.setdefault("sample_rate", 48000)
    return c


def data_path(*parts):
    return os.path.join(config()["data_root"], *parts)


def asset_path(*parts):
    return os.path.join(config()["data_root"], "assets", *parts)


# ---------------------------------------------------------------- 제목 매칭 (2.4)
_QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"',
                         "–": "-", "—": "-", "−": "-"})


def norm_key(s):
    """NFC -> 전각/반각 통일(NFKC) -> 앞뒤 공백 제거 -> 소문자 -> 따옴표·대시 통일
    -> 글자·숫자가 아닌 것(공백, 밑줄, 하이픈, 가운뎃점, 마침표, 괄호, 따옴표) 제거."""
    s = unicodedata.normalize("NFC", s or "")
    s = unicodedata.normalize("NFKC", s).strip().lower().translate(_QUOTES)
    return re.sub(r"[\W_]+", "", s)


def match_title(query, names):
    """names 중 query에 해당하는 폴더를 찾는다. 결과 dict:
    status = matched | ask | none, folder, method, score, candidates[(name, score)]"""
    names = list(names)
    q = unicodedata.normalize("NFC", (query or "").strip())
    exact = [n for n in names if unicodedata.normalize("NFC", n) == q]
    if len(exact) == 1:
        return _res("matched", exact[0], "exact", 1.0)
    qk = norm_key(q)
    if not qk:
        return _res("none", None, None, 0.0)
    keyed = [n for n in names if norm_key(n) == qk]
    if len(keyed) == 1:
        return _res("matched", keyed[0], "normalized", 1.0)
    if len(keyed) > 1:
        return _res("ask", None, "normalized_tie", 1.0, [(n, 1.0) for n in keyed])
    scored = sorted(((n, round(difflib.SequenceMatcher(None, qk, norm_key(n)).ratio(), 3))
                     for n in names), key=lambda x: (-x[1], x[0]))
    part = [n for n in names if norm_key(n) and (qk in norm_key(n) or norm_key(n) in qk)]
    if len(part) == 1:
        sc = dict(scored)[part[0]]
        return _res("matched", part[0], "partial", sc)
    if len(part) > 1:
        return _res("ask", None, "partial_tie", 0.0, [(n, dict(scored)[n]) for n in part][:3])
    if scored:
        best = scored[0]
        second = scored[1][1] if len(scored) > 1 else 0.0
        if best[1] >= 0.90 and best[1] - second >= 0.05:
            return _res("matched", best[0], "similarity", best[1])
        return _res("ask" if best[1] > 0 else "none", None, "similarity_low", best[1], scored[:3])
    return _res("none", None, None, 0.0)


def _res(status, folder, method, score, candidates=None):
    return {"status": status, "folder": folder, "method": method, "score": score,
            "candidates": [{"name": n, "score": s} for n, s in (candidates or [])]}


def input_folders():
    root = data_path("Input")
    if not os.path.isdir(root):
        return []
    return [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]


# ---------------------------------------------------------------- 길이 (2.5)
DURATION_FORMATS = ["10:47", "1:02:03", "642.167", "647초", "10분 47초", "1시간 2분 3초"]


def parse_duration(text):
    """사용자 입력 길이를 초(float)로. 실패하면 ValueError."""
    t = unicodedata.normalize("NFKC", str(text)).strip().lower().replace(" ", "")
    if not t:
        raise ValueError("empty")
    if re.fullmatch(r"\d+(\.\d+)?", t):
        return float(t)
    m = re.fullmatch(r"(?:(\d+):)?(\d{1,2}):(\d{1,2}(?:[.,]\d+)?)", t)
    if m:
        h = int(m.group(1) or 0)
        return h * 3600 + int(m.group(2)) * 60 + float(m.group(3).replace(",", "."))
    m = re.fullmatch(r"(?:(\d+)(?:시간|h))?(?:(\d+)(?:분|m|min))?(?:(\d+(?:\.\d+)?)(?:초|s|sec))?", t)
    if m and any(m.groups()):
        return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + float(m.group(3) or 0)
    raise ValueError("unrecognized duration: %r (allowed: %s)" % (text, ", ".join(DURATION_FORMATS)))


TC_RE = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")


def srt_bounds(path):
    """SRT의 첫 타임코드(첫 큐 시작)와 마지막 타임코드(마지막 큐 종료)를 초로."""
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        tcs = TC_RE.findall(f.read())
    if not tcs:
        raise ValueError("no timecode in " + path)
    conv = lambda t: int(t[0]) * 3600 + int(t[1]) * 60 + int(t[2]) + int(t[3]) / 1000
    return conv(tcs[0]), conv(tcs[-1]), len(tcs) // 2


def find_srt(title):
    """Input/<제목>/ 아래: 부모 폴더명이 output인 .srt 먼저, 없으면 모든 .srt. 여러 개면 수정 시각 최신."""
    base = data_path("Input", title)
    found = []
    for dp, _, fs in os.walk(base):
        for f in fs:
            if f.lower().endswith(".srt"):
                found.append(os.path.join(dp, f))
    pref = [p for p in found if os.path.basename(os.path.dirname(p)).lower() == "output"]
    pool = pref or found
    if not pool:
        return None, []
    pool.sort(key=lambda p: (os.path.getmtime(p), p), reverse=True)
    return pool[0], pool


# ---------------------------------------------------------------- 언어 폴더·파일명 (2.7, 10장)
def lang_table():
    return (load_json(asset_path("language_table.json"), {}) or {}).get("languages", {})


def lang_info(folder):
    """언어 폴더명 -> {folder, en, ko, code, rate, nospace, file}. 표에도 없고 'English (한국어)' 형식도
    아니면 None(사람에게 영문·한글 표기 확인)."""
    tbl = lang_table()
    m = re.fullmatch(r"\s*(.+?)\s*\((.+)\)\s*", folder)
    en, ko = (m.group(1), m.group(2)) if m else (folder.strip(), None)
    row = None
    for name, r in tbl.items():
        if name.lower() == en.lower() or r.get("code", "").lower() == en.lower() or r.get("ko") == en:
            row, en = r, name
            break
    if row is None and not ko:
        return None
    row = row or {}
    ko = ko or row.get("ko")
    file = re.sub(r"[\s()（）]", "", en + ko) + ".wav"
    return {"folder": folder, "en": en, "ko": ko, "code": row.get("code") or slugify(en, 12).lower(),
            "rate": row.get("rate"), "nospace": bool(row.get("nospace")), "file": file}


FORBIDDEN = r'[<>:"/\\|?*\x00-\x1f]'


def slugify(s, limit=40):
    s = unicodedata.normalize("NFC", s).strip()
    s = re.sub(FORBIDDEN, "", s)
    s = re.sub(r"\s+", "_", s)
    s = re.sub(r"[^\w\-]", "", s)
    return s[:limit] or "untitled"


def job_slug(title):
    h = hashlib.sha1(unicodedata.normalize("NFC", title).encode("utf-8")).hexdigest()[:8]
    return "%s_%s" % (slugify(title), h)


def find_script(lang_dir):
    """_work/05_tts_final_textonly.* (접두 일치). .txt 우선, 다음 .md."""
    work = os.path.join(lang_dir, "_work")
    if not os.path.isdir(work):
        return None
    c = [f for f in os.listdir(work) if f.startswith("05_tts_final_textonly.")]
    if not c:
        return None
    c.sort(key=lambda f: ({".txt": 0, ".md": 1}.get(os.path.splitext(f)[1].lower(), 2), f))
    return os.path.join(work, c[0])


def ml_video_dir(title):
    root = data_path("multi-language result")
    if not os.path.isdir(root):
        return None
    names = [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]
    r = match_title(title, names)
    return os.path.join(root, r["folder"]) if r["status"] == "matched" else None


def discover(title, langs=None):
    """한 영상의 언어 폴더(바로 아래에 있으면서 _work를 가진 폴더)마다 경로·상태."""
    out = {"title": title, "ml_dir": None, "languages": [], "problems": []}
    vd = ml_video_dir(title)
    if not vd:
        out["problems"].append("multi-language result 아래에 영상 폴더 없음")
        return out
    out["ml_dir"] = vd
    dirs = sorted(d for d in os.listdir(vd)
                  if os.path.isdir(os.path.join(vd, d, "_work")) and not d.startswith("_"))
    lower = {}
    for d in dirs:
        lower.setdefault(d.lower(), []).append(d)
    for k, v in lower.items():
        if len(v) > 1:
            out["problems"].append("대소문자만 다른 언어 폴더: " + ", ".join(v))
    if langs:
        want = [l.lower() for l in langs]
        def hit(d):
            li = lang_info(d) or {}
            return any(w in (d.lower(), (li.get("en") or "").lower(), (li.get("code") or "").lower(),
                             (li.get("ko") or "")) for w in want)
        dirs = [d for d in dirs if hit(d)]
    slug = job_slug(title)
    for d in dirs:
        li = lang_info(d)
        script = find_script(os.path.join(vd, d))
        entry = {"folder": d, "lang": li, "script": script}
        if li:
            adir = data_path("Audio files", title, d)
            entry["audio_dir"] = adir
            entry["audio_path"] = os.path.join(adir, li["file"])
            entry["done"] = os.path.isdir(adir) and any(f.lower().endswith(".wav") for f in os.listdir(adir))
            entry["job_dir"] = data_path("jobs", slug, li["code"])
        else:
            entry["done"] = False
            out["problems"].append("언어 표기 확인 필요: " + d)
        out["languages"].append(entry)
    return out


# ---------------------------------------------------------------- 배치 (2.11)
def ctime(p):
    st = os.stat(p)
    return getattr(st, "st_birthtime", None) or st.st_ctime


def pending():
    rows = []
    for t in input_folders():
        p = data_path("Input", t)
        d = discover(t)
        todo = [l for l in d["languages"] if l.get("script") and not l.get("done") and l.get("lang")]
        has_script = any(l.get("script") for l in d["languages"])
        rows.append({"title": t, "ctime": ctime(p), "mtime": os.path.getmtime(p),
                     "languages_total": len(d["languages"]), "todo": [l["folder"] for l in todo],
                     "reason": None if todo else ("번역(05_tts_final_textonly) 없음" if not has_script else "완료")})
    rows.sort(key=lambda r: (r["ctime"], r["mtime"], r["title"]))
    for r in rows:
        r["created"] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(r["ctime"]))
    return {"pending": [r for r in rows if r["todo"]], "skipped": [r for r in rows if not r["todo"]]}


# ---------------------------------------------------------------- job.json (5.4)
def job_update(job_dir, stage, values):
    path = os.path.join(job_dir, "job.json")
    job = load_json(path, None) or {"job_id": os.path.basename(os.path.dirname(job_dir)) + "_" +
                                    os.path.basename(job_dir), "stages": {}, "notes": []}
    if stage in ("root", "_root"):
        job.update(values)
    else:
        st = job.setdefault("stages", {}).setdefault(stage, {})
        st.update(values)
        st["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    save_json(path, job)
    return job


def emit(obj):
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    cmd, a = argv[0], argv[1:]
    if cmd == "match":
        emit(match_title(" ".join(a), input_folders()))
    elif cmd == "duration":
        try:
            emit({"seconds": parse_duration(" ".join(a))})
        except ValueError as e:
            emit({"error": str(e), "allowed": DURATION_FORMATS})
            return 2
    elif cmd == "discover":
        langs, rest = [], []
        i = 0
        while i < len(a):
            if a[i] == "--lang":
                langs.append(a[i + 1]); i += 2
            else:
                rest.append(a[i]); i += 1
        r = match_title(" ".join(rest), input_folders())
        if r["status"] != "matched":
            emit({"match": r})
            return 2
        d = discover(r["folder"], langs or None)
        d["match"] = r
        emit(d)
    elif cmd == "pending":
        emit(pending())
    elif cmd == "job-update":
        emit(job_update(a[0], a[1], json.loads(a[2])))
    elif cmd == "job-show":
        emit(load_json(os.path.join(a[0], "job.json"), {}))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
