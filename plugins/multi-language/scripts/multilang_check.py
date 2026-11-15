#!/usr/bin/env python3
"""
multilang_check.py - /multi-language 번역 SRT 길이·형식 검사 (표준 라이브러리만 사용)

사용법
  python3 .claude/scripts/multilang_check.py <번역.srt> --reference <07_final_en.srt> --profile "<language-profiles/파일.md>"
  python3 .claude/scripts/multilang_check.py <번역.srt> --reference <07_final_en.srt> --max-lines 2 --max-chars-per-line 42 --max-cps 17
  옵션: --json <결과.json>  (플래그된 블록 목록을 JSON으로 저장)
        --show-duration-notes  (표시 시간 참고 목록을 블록별로 모두 출력. 기본은 한 줄 요약)

검사 항목
  구조  : 블록 수, 블록 번호, 타임코드가 reference(원본 영어 SRT)와 같은지, 빈 블록이 없는지
  길이  : 줄 수, 줄당 글자 수, 읽기 속도(CPS) (언어 프로필 subtitle_limits 기준)
  참고  : 최소·최대 표시 시간은 타임코드가 정하므로 플래그하지 않고 참고로만 출력
  형식  : 줄 앞뒤 공백, 연속 공백, 화자 대시 줄 수가 reference와 같은지

프로필의 subtitle_limits를 읽고, 명령줄 옵션이 있으면 옵션이 우선한다.
글자 수 세는 방식: counting=characters(코드포인트, 결합 부호 제외) | graphemes(근사) | words,
count_spaces, count_punctuation을 따른다. 프로필 값이 없으면 영어 기준(2줄, 42자, CPS 17)을 쓰고 경고한다.

종료 코드: 문제 없음 0 / 플래그된 블록 있음 1 / 파일·인자 오류 2
"""
import argparse
import json
import re
import sys
import unicodedata

# Windows 콘솔·리다이렉트(>)에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 고정한다.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

TIME_RE = re.compile(
    r"(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})\s*-->\s*(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})"
)
TAG_RE = re.compile(r"<[^>]+>|\{\\[^}]+\}")
DASH_CHARS = "-‐‑‒–—―"
BIDI_CHARS = "‎‏‪‫‬‭‮⁦⁧⁨⁩؜"


def to_seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def read_text(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            return f.read()
    except OSError as e:
        print(f"파일을 열 수 없습니다: {e}")
        sys.exit(2)


def parse_srt(path):
    raw = read_text(path).replace("\r\n", "\n").replace("\r", "\n")
    blocks = []
    for chunk in re.split(r"\n\s*\n", raw.strip()):
        lines = chunk.split("\n")
        idx = next((i for i, l in enumerate(lines) if TIME_RE.search(l)), None)
        if idx is None:
            continue
        m = TIME_RE.search(lines[idx])
        start = to_seconds(*m.group(1, 2, 3, 4))
        end = to_seconds(*m.group(5, 6, 7, 8))
        number = lines[idx - 1].strip() if idx > 0 else str(len(blocks) + 1)
        blocks.append({
            "no": number,
            "tc": lines[idx].strip(),
            "dur": max(end - start, 0.0),
            "lines": [TAG_RE.sub("", l) for l in lines[idx + 1:] if l.strip() != ""],
        })
    if not blocks:
        print(f"SRT 블록을 찾지 못했습니다: {path}")
        sys.exit(2)
    return blocks


def parse_scalar(v):
    v = v.split("#")[0].strip()
    if v.lower() in ("null", "none", "~", ""):
        return None
    if v.lower() == "true":
        return True
    if v.lower() == "false":
        return False
    try:
        return int(v)
    except ValueError:
        pass
    try:
        return float(v)
    except ValueError:
        pass
    return v.strip("'\"")


def load_limits(profile_path):
    text = read_text(profile_path).replace("\r\n", "\n")
    lines = text.split("\n")
    start = next((i for i, l in enumerate(lines) if l.strip().startswith("subtitle_limits:")), None)
    if start is None:
        return {}
    base = len(lines[start]) - len(lines[start].lstrip())
    limits = {}
    for l in lines[start + 1:]:
        if not l.strip():
            continue
        indent = len(l) - len(l.lstrip())
        if indent <= base or l.strip().startswith("```"):
            break
        s = l.strip()
        if s.startswith("-") or ":" not in s:
            continue
        k, v = s.split(":", 1)
        limits[k.strip()] = parse_scalar(v)
    return limits


def is_punct(ch):
    return unicodedata.category(ch).startswith("P")


def count_chars(line, counting, count_spaces, count_punct):
    line = "".join(c for c in line if c not in BIDI_CHARS)
    if counting == "words":
        return len(line.split())
    n = 0
    for c in line:
        if unicodedata.category(c) in ("Mn", "Me") and counting == "graphemes":
            continue
        if unicodedata.category(c) in ("Mn", "Me") and counting == "characters":
            continue
        if c.isspace():
            if count_spaces:
                n += 1
            continue
        if is_punct(c) and not count_punct:
            continue
        n += 1
    return n


def starts_with_dash(line):
    return line.strip()[:1] in DASH_CHARS or line.strip()[:1] in "•"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("srt")
    ap.add_argument("--reference", help="원본 영어 SRT (07_final_en.srt): 블록 수·번호·타임코드 비교용")
    ap.add_argument("--profile", help="언어 프로필 .md (subtitle_limits를 읽음)")
    ap.add_argument("--max-lines", type=int)
    ap.add_argument("--max-chars-per-line", type=int)
    ap.add_argument("--max-cps", type=float)
    ap.add_argument("--json", help="결과 JSON 저장 경로")
    ap.add_argument("--show-duration-notes", action="store_true",
                    help="표시 시간 참고 목록을 블록별로 모두 출력 (기본은 한 줄 요약)")
    a = ap.parse_args()

    limits = load_limits(a.profile) if a.profile else {}
    warnings = []
    if a.profile and not limits:
        warnings.append("프로필에서 subtitle_limits를 찾지 못했습니다. 기본값(영어 기준)을 씁니다.")
    max_lines = a.max_lines or limits.get("max_lines")
    max_cpl = a.max_chars_per_line or limits.get("max_chars_per_line")
    max_cps = a.max_cps or limits.get("max_cps")
    if max_lines is None or max_cpl is None or max_cps is None:
        warnings.append("일부 한도가 없어 영어 기준(2줄, 42자, CPS 17)으로 대체했습니다.")
    max_lines = max_lines or 2
    max_cpl = max_cpl or 42
    max_cps = max_cps or 17
    counting = limits.get("counting") or "characters"
    count_spaces = limits.get("count_spaces")
    count_spaces = True if count_spaces is None else bool(count_spaces)
    count_punct = limits.get("count_punctuation")
    count_punct = True if count_punct is None else bool(count_punct)
    min_dur = limits.get("min_duration_sec")
    max_dur = limits.get("max_duration_sec")
    if str(limits.get("confidence", "")).lower() == "low":
        warnings.append("프로필의 자막 한도 신뢰도가 low입니다. 한도는 추정값입니다.")

    target = parse_srt(a.srt)
    flags = {}  # no -> list of (type, detail)

    def flag(no, kind, detail):
        flags.setdefault(no, []).append((kind, detail))

    structural = []
    info = []
    ref = None
    if a.reference:
        ref = parse_srt(a.reference)
        if len(ref) != len(target):
            structural.append(f"블록 수 불일치: reference {len(ref)} / 번역 {len(target)}")
        for i, (r, t) in enumerate(zip(ref, target)):
            if r["no"] != t["no"]:
                flag(t["no"], "구조", f"블록 번호 불일치 (reference {r['no']})")
            if r["tc"] != t["tc"]:
                flag(t["no"], "구조", f"타임코드 불일치 (reference {r['tc']})")

    for i, b in enumerate(target):
        no = b["no"]
        if not b["lines"]:
            flag(no, "구조", "빈 블록")
            continue
        if len(b["lines"]) > max_lines:
            flag(no, "줄 수", f"{len(b['lines'])}줄 > 최대 {max_lines}줄")
        total = 0
        for j, l in enumerate(b["lines"], 1):
            n = count_chars(l, counting, count_spaces, count_punct)
            total += n
            if n > max_cpl:
                flag(no, "줄 길이", f"{j}번째 줄 {n}자 > 최대 {max_cpl}자")
            if l != l.strip():
                flag(no, "형식", f"{j}번째 줄 앞뒤 공백")
            if "  " in l.strip():
                flag(no, "형식", f"{j}번째 줄 연속 공백")
        if b["dur"] > 0:
            cps = total / b["dur"]
            if cps > max_cps:
                flag(no, "읽기 속도", f"{cps:.1f} CPS > {max_cps:g} (글자 {total}, {b['dur']:.2f}초)")
        # 표시 시간은 타임코드(고정)가 정하므로 번역으로 고칠 수 없다. 참고 정보로만 모은다.
        if min_dur is not None and b["dur"] < min_dur:
            info.append(f"블록 {no}: 표시 시간 {b['dur']:.2f}초 < 최소 {min_dur:g}초")
        if max_dur is not None and b["dur"] > max_dur:
            info.append(f"블록 {no}: 표시 시간 {b['dur']:.2f}초 > 최대 {max_dur:g}초")
        if ref is not None and i < len(ref):
            rd = sum(1 for l in ref[i]["lines"] if starts_with_dash(l))
            td = sum(1 for l in b["lines"] if starts_with_dash(l))
            if rd != td:
                flag(no, "화자 대시", f"대시 줄 수 {td}개 (reference {rd}개)")

    print(f"# multilang_check: {a.srt}")
    print(f"- 한도: 최대 {max_lines}줄 / 줄당 {max_cpl}자 / CPS {max_cps:g} / 세는 방식 {counting}, 공백 {'포함' if count_spaces else '제외'}, 문장부호 {'포함' if count_punct else '제외'}")
    for w in warnings:
        print(f"- 경고: {w}")
    for s in structural:
        print(f"- 구조 오류: {s}")
    print(f"- 블록 {len(target)}개 검사, 플래그된 블록 {len(flags)}개")
    if flags:
        print("\n| 블록 | 유형 | 내용 |\n|---|---|---|")
        for no in sorted(flags, key=lambda x: int(x) if x.isdigit() else 10**9):
            for kind, detail in flags[no]:
                print(f"| {no} | {kind} | {detail} |")
    if info:
        print(f"\n참고: 표시 시간 한도를 벗어난 블록 {len(info)}개 (타임코드가 정하므로 번역으로 고칠 수 없음, 판정에 쓰지 않음)")
        if a.show_duration_notes:
            for line in info:
                print(f"- {line}")
    if not flags and not structural:
        print("\n초과 블록 없음")

    if a.json:
        out = {"srt": a.srt, "structural": structural, "warnings": warnings,
               "flagged": {no: [{"type": k, "detail": d} for k, d in v] for no, v in flags.items()}}
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
    sys.exit(1 if (flags or structural) else 0)


if __name__ == "__main__":
    main()
