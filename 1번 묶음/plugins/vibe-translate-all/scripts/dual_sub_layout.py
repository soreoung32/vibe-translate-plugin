#!/usr/bin/env python3
"""
dual_sub_layout.py - 확정 영어 자막의 줄 나눔 + 한국어·영어 이중자막 배치 (표준 라이브러리만 사용)

사용법
  python3 .claude/scripts/dual_sub_layout.py <영상제목> [--en 파일] [--ko 파일] [--out-dir 폴더] [--draft-dir 폴더]
                                              [--max-line 42] [--max-lines 2]

기본 경로
  영어(확정본): Draft/<영상제목>/07_final_en.srt
  한국어:       Input/<영상제목>/<영상제목>.srt
  결과:         Output/<영상제목>/<영상제목>_en.srt, _en.txt(같은 내용), _이중자막.srt
  보고:         Draft/<영상제목>/07_layout_report.md

하는 일 (단어는 하나도 바꾸지 않음. 줄바꿈 위치만 정함)
  - 영어가 42자 이하면 한 줄. 넘으면 의미 단위(문장부호 뒤 > 접속사·전치사 앞 > 짝을 깨지 않는 곳)에서
    두 줄로 나누고, 같은 조건이면 위 줄이 조금 짧은 쪽을 고른다.
  - 한국어는 글자를 바꾸지 않는다. 한 줄이 32자(--ko-max-line)를 넘거나 3줄 이상이면
    문장부호·연결어미 뒤 띄어쓰기에서 2줄로 나눈다.
  - 한국어 위, 영어 아래로 블록 번호대로 짝지어 이중자막을 만든다.
  - 마지막에 줄 수·글자 수 검사와 "줄바꿈을 빼면 확정본과 글자 하나까지 같은지" 대조를 한다.

자동으로 처리하지 못한 블록(어디서 끊어도 42자를 넘음, 한 블록에 화자가 둘)은 보고서에 적고 종료 코드 1.
그 블록만 dual-sub-designer(또는 4→5→6단계)로 보내면 된다.
종료 코드: 모두 통과 0 / 확인할 블록 있음 1 / 파일 오류 2
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from subtitle_check import NO_LINE_END, TIME_RE  # noqa: E402

TAG_RE = re.compile(r"<[^>]+>|\{\\[^}]+\}")

# 끊는 곳 우선순위 (점수가 낮을수록 좋음)
SENTENCE_END = (".", "?", "!", "…", "~")          # 문장 끝 뒤: 0
CLAUSE_PUNCT = (",", ";", ":", "—", "–")          # 쉼표 등 뒤: 10 (+5 뒤가 절의 시작이 아니면)
CLAUSE_START = {                                  # 접속사·의문사 앞: 20
    "and", "but", "so", "or", "because", "'cause", "cause", "when", "while", "if", "then",
    "which", "who", "whom", "whose", "where", "why", "how", "what", "that", "though",
    "although", "unless", "until", "since", "after", "before", "once", "whether", "plus",
    "who's", "what's", "where's", "how's", "that's",
}
STRICT_NO_END = {"a", "an", "the", "to", "of", "in", "on", "at", "for", "with", "from", "by",
                 "about", "into", "my", "your", "his", "their", "our", "its", "even", "only", "as"}  # 접속사 앞이라도 줄 끝에 못 옴
ARTICLES = {"a", "an", "the"}  # 명사구 시작 앞: 90
OK_BEFORE_CLAUSE = {"you", "it", "her", "him", "them", "me", "us", "this", "that", "do", "does",
                    "did", "all", "more", "really"}  # 줄 끝에 와도 되는 경우 (목적어·동사 끝)
SUBJECTS = {"i", "you", "we", "they", "he", "she", "it", "i'm", "you're", "we're", "they're",
            "he's", "she's", "it's", "that's", "there's", "there", "this", "well", "like", "anyway"}
PREPOSITIONS = {"to", "with", "for", "from", "about", "at", "on", "in", "into", "without",
                "by", "of", "over", "under", "through", "during", "around", "than"}  # 앞: 35
OBJECT_START = {"my", "your", "his", "her", "their", "our", "its", "the", "a", "an",
                "me", "him", "them", "us", "it", "this", "that", "these", "those"}


def norm(w):
    return w.lower().replace("’", "'").strip('"“”()[]')


def read_srt(path):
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
        number = lines[idx - 1].strip() if idx > 0 else str(len(blocks) + 1)
        text = [l.strip() for l in lines[idx + 1:] if l.strip()]
        blocks.append({"no": number, "time": lines[idx].strip(), "lines": text})
    if not blocks:
        print(f"SRT 블록을 찾지 못했습니다: {path}")
        sys.exit(2)
    return blocks


def split_en(text, max_line):
    """(줄 목록, 문제 설명 또는 None)"""
    if len(text) <= max_line:
        return [text], None
    words = text.split(" ")
    best = None
    for i in range(1, len(words)):
        top, bottom = " ".join(words[:i]), " ".join(words[i:])
        if len(top) > max_line or len(bottom) > max_line:
            continue
        prev_raw = words[i - 1].rstrip('"”\')]')
        prev, nxt = norm(words[i - 1]), norm(words[i])
        if prev_raw.endswith(SENTENCE_END):
            rank = 0
        elif prev_raw.endswith(CLAUSE_PUNCT):
            rank = 16 if nxt in SUBJECTS else 20 if nxt in CLAUSE_START else 25
        elif nxt in CLAUSE_START and prev not in STRICT_NO_END and (prev not in NO_LINE_END or prev in OK_BEFORE_CLAUSE):
            rank = 20
        elif prev in NO_LINE_END:
            continue
        elif nxt in PREPOSITIONS:
            rank = 35
        elif nxt in ARTICLES:
            rank = 90
        else:
            rank = 100 + (20 if nxt in OBJECT_START else 0)
        if (top.count('"') + top.count("“")) % 2 == 1:
            rank += 50  # 따옴표 안에서 끊기
        score = rank + 0.3 * abs(len(top) - len(bottom)) + (2 if len(top) > len(bottom) else 0)
        if best is None or score < best[0]:
            best = (score, top, bottom)
    if best:
        return [best[1], best[2]], None
    # 규칙대로 끊을 곳이 없음: 가장 고른 위치로 저장만 해 두고 보고
    cut = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    lines = [" ".join(words[:cut]), " ".join(words[cut:])]
    return lines, f"어디서 끊어도 한 줄이 {max_line}자를 넘거나 단어 짝이 깨짐 ({len(text)}자)"


KO_STRONG_END = ("요", "죠", "니다", "구요", "거든")                      # 문장 끝 어미 뒤: 8
KO_WEAK_END = ("고", "서", "며", "면", "니까", "는데", "지만", "도")  # 연결어미 뒤: 18
KO_CONNECTORS = ("근데", "그런데", "그래서", "그리고", "왜냐하면", "왜냐면", "아무튼", "그러니까", "근데,")  # 앞: 10


def split_ko(lines, max_lines, ko_max_line):
    """원래 줄이 2줄 이하이고 한 줄이 ko_max_line자 이하면 그대로. 길거나 3줄 이상이면 의미 단위에서 2줄로."""
    if len(lines) <= max_lines and all(len(l) <= ko_max_line for l in lines):
        return lines
    if len(lines) == 2 and max_lines >= 2:
        return lines  # 이미 2줄로 나뉘어 있으면 원래 줄바꿈을 존중
    words = " ".join(lines).split(" ")
    if len(words) < 2:
        return lines

    def score(i):
        prev = words[i - 1].rstrip('"\'”’)')
        if prev.endswith((".", "?", "!", "…", "~")):
            rank = 0
        elif prev.endswith(","):
            rank = 5
        elif prev.endswith(KO_STRONG_END):
            rank = 8
        elif words[i].startswith(KO_CONNECTORS):
            rank = 10
        elif prev.endswith(KO_WEAK_END) or (prev.endswith("데") and not prev.startswith(KO_CONNECTORS)):
            rank = 18
        else:
            rank = 40
        top, bottom = " ".join(words[:i]), " ".join(words[i:])
        if (top.count('"') + top.count("“")) % 2 == 1:
            rank += 50  # 따옴표 안에서 끊기
        short = 20 if min(len(top), len(bottom)) < 0.25 * (len(top) + len(bottom)) else 0
        return rank + short + 0.25 * abs(len(top) - len(bottom))

    cut = min(range(1, len(words)), key=score)
    return [" ".join(words[:cut]), " ".join(words[cut:])]


def main():
    p = argparse.ArgumentParser(description="이중자막 줄 나눔·배치")
    p.add_argument("video")
    p.add_argument("--en")
    p.add_argument("--ko")
    p.add_argument("--out-dir")
    p.add_argument("--draft-dir")
    p.add_argument("--max-line", type=int, default=42)
    p.add_argument("--max-lines", type=int, default=2)
    p.add_argument("--ko-max-line", type=int, default=32,
                   help="한국어 한 줄이 이 글자 수를 넘으면 의미 단위에서 2줄로 나눔 (기본 32)")
    a = p.parse_args()
    v = a.video.strip("/\\")
    en_path = a.en or os.path.join("Draft", v, "07_final_en.srt")
    ko_path = a.ko or os.path.join("Input", v, f"{v}.srt")
    out_dir = a.out_dir or os.path.join("Output", v)
    draft_dir = a.draft_dir or os.path.join("Draft", v)

    en, ko = read_srt(en_path), read_srt(ko_path)
    if len(en) != len(ko):
        print(f"블록 수가 다릅니다: 영어 {len(en)} / 한국어 {len(ko)}. 배치하지 않았어요.")
        sys.exit(2)
    mismatch = [e["no"] for e, k in zip(en, ko)
                if e["no"] != k["no"] or TIME_RE.search(e["time"]).groups() != TIME_RE.search(k["time"]).groups()]
    if mismatch:
        print(f"블록 번호나 타임코드가 다른 블록: {', '.join(mismatch[:20])}. 배치하지 않았어요.")
        sys.exit(2)

    en_out, dual_out, two_line, problems = [], [], [], []
    for e, k in zip(en, ko):
        text = " ".join(TAG_RE.sub("", l) for l in e["lines"]).strip()
        text = re.sub(r" {2,}", " ", text)
        if any(l.lstrip().startswith("-") for l in k["lines"]) and len(k["lines"]) >= 2:
            problems.append((e["no"], "한국어에 화자가 둘(줄 앞 '-')이라 영어도 화자별로 나눠야 함", text))
        en_lines, issue = split_en(text, a.max_line)
        if issue:
            problems.append((e["no"], issue, text))
        if len(en_lines) == 2:
            two_line.append((e["no"], " / ".join(en_lines)))
        # 단어 대조
        if " ".join(en_lines) != text:
            problems.append((e["no"], "줄 나눔 뒤 글자가 확정본과 다름", text))
        ko_lines = split_ko(k["lines"], a.max_lines, a.ko_max_line)
        if "".join(ko_lines).replace(" ", "") != "".join(k["lines"]).replace(" ", ""):
            problems.append((e["no"], "한국어 글자가 원문과 다름", " ".join(k["lines"])))
        en_out.append(f"{e['no']}\n{e['time']}\n" + "\n".join(en_lines))
        dual_out.append(f"{e['no']}\n{e['time']}\n" + "\n".join(ko_lines + en_lines))

    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(draft_dir, exist_ok=True)
    en_srt = os.path.join(out_dir, f"{v}_en.srt")
    body_en = "\n\n".join(en_out) + "\n"
    for path, body in ((en_srt, body_en), (os.path.join(out_dir, f"{v}_en.txt"), body_en),
                       (os.path.join(out_dir, f"{v}_이중자막.srt"), "\n\n".join(dual_out) + "\n")):
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)

    report = [f"# 이중자막 배치 보고 — {v}", "",
              "- 작성: dual_sub_layout.py (단어는 바꾸지 않고 줄바꿈 위치만 정함)",
              f"- 기준: 영어 한 줄 {a.max_line}자, 한국어 한 줄 {a.ko_max_line}자를 넘으면 2줄, "
              f"언어별 최대 {a.max_lines}줄, 한국어 위·영어 아래",
              f"- 전체 {len(en)}블록 / 영어 두 줄 {len(two_line)}블록 / 확인할 블록 {len(problems)}개", ""]
    report += ["## 확인할 블록", ""]
    if problems:
        report += ["| 블록 번호 | 문제 | 영어 |", "|---|---|---|"]
        report += [f"| {n} | {why} | {t.replace('|', '/')} |" for n, why, t in problems]
    else:
        report.append("없음 (모든 블록 통과, 확정본과 글자 하나까지 같음)")
    report += ["", "## 두 줄로 나눈 블록", ""]
    report += ["| 블록 번호 | 줄 나눔 결과 |", "|---|---|"] + [f"| {n} | {t.replace('|', '/')} |" for n, t in two_line]
    with open(os.path.join(draft_dir, "07_layout_report.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(report) + "\n")

    print(f"저장: {out_dir}/{v}_en.srt, {v}_en.txt, {v}_이중자막.srt / 보고: {draft_dir}/07_layout_report.md")
    print(f"전체 {len(en)}블록, 영어 두 줄 {len(two_line)}블록")
    if problems:
        print(f"확인할 블록 {len(problems)}개:")
        for n, why, _ in problems:
            print(f"- 블록 {n}: {why}")
        sys.exit(1)
    print("확인할 블록 없음")


if __name__ == "__main__":
    main()
