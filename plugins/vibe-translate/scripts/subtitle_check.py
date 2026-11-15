#!/usr/bin/env python3
"""
subtitle_check.py - 영어 자막 SRT 검사 스크립트 (표준 라이브러리만 사용)

사용법
  python3 .claude/scripts/subtitle_check.py cps   <파일.srt> [--cps 17] [--max-line 42] [--max-lines 2]
  python3 .claude/scripts/subtitle_check.py lines <파일.srt> [--max-line 42] [--max-lines 2]

cps   : 블록마다 재생 시간(초) x CPS = 최대 글자 수를 계산하고,
        영어 글자 수(공백 포함, 줄바꿈 제외)가 최대 글자 수 또는
        2줄 x 42자(=84자)를 넘는 블록을 찾는다. 84자 이하라도
        의미 단위(문장부호 뒤, 접속사·전치사 앞)에서 끊었을 때 두 줄이
        모두 42자 안에 들어오지 않는 블록도 찾는다. (line-tailor가 사용)
lines : 줄 나눔이 끝난 파일에서 영어 줄이 한 줄 42자, 2줄을 넘는
        블록을 찾는다. 이중자막 파일이면 한글이 들어간 줄은 한국어로
        보고 영어 줄만 검사하고, 한국어 줄 수도 함께 보여준다.
        (dual-sub-designer가 사용)

결과는 마크다운 표로 출력한다. 문제가 없으면 마지막 줄에 "초과 블록 없음".
종료 코드: 문제 없음 0 / 초과 블록 있음 1 / 파일 오류 2
"""
import argparse
import math
import re
import sys

TIME_RE = re.compile(
    r"(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})\s*-->\s*(\d{1,2}):(\d{2}):(\d{2})[,.](\d{1,3})"
)
HANGUL_RE = re.compile(r"[가-힣ㄱ-ㆎ]")
TAG_RE = re.compile(r"<[^>]+>|\{\\[^}]+\}")


def to_seconds(h, m, s, ms):
    ms = ms.ljust(3, "0")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def parse_srt(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            raw = f.read()
    except OSError as e:
        print(f"파일을 열 수 없습니다: {e}")
        sys.exit(2)
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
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
        text = [TAG_RE.sub("", l).strip() for l in lines[idx + 1:]]
        text = [l for l in text if l]
        blocks.append({"no": number, "dur": max(end - start, 0.0), "lines": text})
    if not blocks:
        print("SRT 블록을 찾지 못했습니다. 파일 형식을 확인하세요.")
        sys.exit(2)
    return blocks


def split_lang(lines):
    ko = [l for l in lines if HANGUL_RE.search(l)]
    en = [l for l in lines if not HANGUL_RE.search(l)]
    return ko, en


BREAK_BEFORE = {
    "and", "but", "so", "or", "because", "'cause", "cause", "when", "while", "if", "that",
    "which", "who", "where", "like", "then", "than", "to", "with", "for", "from", "about",
    "at", "on", "in", "into", "after", "before", "until", "since", "as", "without", "just",
}
NO_LINE_END = {  # 줄 끝에 오면 짝(관사-명사, 전치사-목적어, 조동사-동사, 주어-동사)이 깨지는 말
    "a", "an", "the", "to", "of", "in", "on", "at", "for", "with", "from", "by", "about", "into",
    "my", "your", "his", "her", "their", "our", "its", "this", "that", "these", "those",
    "i", "you", "we", "they", "he", "she", "it", "i'm", "you're", "we're", "they're", "it's",
    "is", "are", "was", "were", "be", "been", "am", "can", "can't", "could", "will", "would",
    "should", "do", "does", "did", "don't", "doesn't", "didn't", "not", "have", "has", "had",
    "very", "so", "just", "and", "but", "or", "if", "when", "like", "than", "some", "any",
    "no", "every", "all", "more", "most", "really", "gonna", "wanna", "kinda",
}
PUNCT_END = (",", ".", "?", "!", ":", ";", "—", "-", "…", '"')


def natural_two_line_split(text, max_line):
    """두 줄 모두 max_line 이하가 되는 끊는 위치를 찾는다. 의미 단위(문장부호 뒤, 접속사·전치사 앞)를 먼저 고르고,
    없으면 짝(관사-명사, 전치사-목적어, 조동사-동사 등)을 깨지 않는 곳을 고른다. 둘 다 없으면 None."""
    words = text.split(" ")
    best = None
    for i in range(1, len(words)):
        top, bottom = " ".join(words[:i]), " ".join(words[i:])
        if len(top) > max_line or len(bottom) > max_line:
            continue
        prev, nxt = words[i - 1], words[i].lower().strip('"(')
        prev_clean = prev.lower().strip('"(')
        if prev.endswith(PUNCT_END) or nxt in BREAK_BEFORE:
            score = abs(len(top) - len(bottom))
        elif prev_clean not in NO_LINE_END:
            score = 100 + abs(len(top) - len(bottom))  # 의미 단위는 아니지만 짝(관사-명사 등)을 깨지 않는 곳
        else:
            continue
        if True:
            if best is None or score < best[0]:
                best = (score, top, bottom)
    return best


def cmd_cps(args):
    blocks = parse_srt(args.file)
    cap_total = args.max_line * args.max_lines
    rows = []
    for b in blocks:
        _, en = split_lang(b["lines"])
        text = " ".join(en)
        n = len(text)
        limit = min(math.floor(b["dur"] * args.cps), cap_total)
        no_split = (
            n <= limit and args.max_lines == 2 and n > args.max_line
            and natural_two_line_split(text, args.max_line) is None
        )
        if n > limit or no_split:
            reason = []
            if n > math.floor(b["dur"] * args.cps):
                reason.append(f"CPS {n / b['dur']:.1f}" if b["dur"] > 0 else "재생 시간 0초")
            if n > cap_total:
                reason.append(f"{args.max_lines}줄x{args.max_line}자 초과")
            if no_split:
                reason.append(f"어디서 끊어도 한 줄이 {args.max_line}자를 넘거나 단어 짝이 깨짐 (2줄 나눔 불가)")
            rows.append((b["no"], f"{b['dur']:.2f}", n, limit, n - limit if n > limit else "-", ", ".join(reason), text))
    print(f"# CPS 검사 결과: {args.file}")
    print(f"기준: 초당 {args.cps}자, 블록당 최대 {cap_total}자 ({args.max_lines}줄 x {args.max_line}자) / 전체 {len(blocks)}블록\n")
    if not rows:
        print("초과 블록 없음")
        return 0
    print("| 블록 번호 | 재생 시간(초) | 현재 글자 수 | 최대 글자 수 | 줄여야 할 글자 수 | 이유 | 현재 영어 자막 |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
    print(f"\n초과 블록 {len(rows)}개")
    return 1


def cmd_lines(args):
    blocks = parse_srt(args.file)
    rows = []
    for b in blocks:
        ko, en = split_lang(b["lines"])
        problems = []
        if len(en) > args.max_lines:
            problems.append(f"영어 {len(en)}줄")
        long = [l for l in en if len(l) > args.max_line]
        if long:
            problems.append("영어 줄 " + ", ".join(f"{len(l)}자" for l in long))
        if len(ko) > args.max_lines:
            problems.append(f"한국어 {len(ko)}줄")
        if not en:
            problems.append("영어 줄 없음")
        if problems:
            rows.append((b["no"], "; ".join(problems), " / ".join(b["lines"])))
    print(f"# 줄 나눔 검사 결과: {args.file}")
    print(f"기준: 영어 한 줄 {args.max_line}자, 언어별 최대 {args.max_lines}줄 / 전체 {len(blocks)}블록\n")
    if not rows:
        print("초과 블록 없음")
        return 0
    print("| 블록 번호 | 문제 | 현재 자막 |")
    print("|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
    print(f"\n초과 블록 {len(rows)}개")
    return 1


def main():
    p = argparse.ArgumentParser(description="영어 자막 SRT 검사")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cps")
    c.add_argument("file")
    c.add_argument("--cps", type=float, default=17)
    c.add_argument("--max-line", type=int, default=42)
    c.add_argument("--max-lines", type=int, default=2)
    l = sub.add_parser("lines")
    l.add_argument("file")
    l.add_argument("--max-line", type=int, default=42)
    l.add_argument("--max-lines", type=int, default=2)
    a = p.parse_args()
    sys.exit(cmd_cps(a) if a.cmd == "cps" else cmd_lines(a))


if __name__ == "__main__":
    main()
