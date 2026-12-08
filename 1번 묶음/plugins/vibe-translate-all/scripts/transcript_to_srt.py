#!/usr/bin/env python3
"""
transcript_to_srt.py - 한국어 대본(타임스탬프 .md/.txt, 또는 .srt/.vtt)을 표준 SRT로 바꾸는 스크립트 (Python 표준 라이브러리만 사용)

사용법
  python3 .claude/scripts/transcript_to_srt.py Input/<영상제목>/timestamped-transcript.<md|txt|srt|vtt> Input/<영상제목>/<영상제목>.srt
  (출력 경로를 생략하면 입력 파일과 같은 이름의 .srt로 저장. 입력이 .srt면 출력 경로를 꼭 따로 적어야 함)

받는 형식 1: 타임스탬프 대본 (.md/.txt, 유튜브 "스크립트 표시" 복사본 등)
  0:000초안녕하세요 너무 더워요.        ← "분:초" 다음에 같은 시간이 한글로 한 번 더 붙어 있어도 됨
  1:031분 3초되게 꼬실 때 그 특징 있어요.
  3:003분보면 Rachel McAdams랑
  1:02:03 텍스트                       ← "시:분:초"도 가능
  [01:05] 텍스트                        ← 대괄호·괄호로 감싼 시간도 가능
  7:13 7분 13초                         ← 글자 없는 줄 = 말이 없는 구간 (블록을 만들지 않고 끝 시간으로만 씀)
  7:40                                  ← 맨 마지막 시간만 있는 줄 = 영상 끝
  0:05                                  ← 시간과 말이 다른 줄에 있어도 됨 (유튜브 복사본에 흔함)
  5초
  제가 처음 그걸 깨달았을 때가

받는 형식 2: 자막 파일 (.srt/.vtt, Whisper·Vrew 등에서 내려받은 것)
  - 블록 번호는 1부터 다시 매기고, 시간 표기는 SRT 형식(00:00:00,000)으로 맞춘다.
  - .vtt의 WEBVTT 머리줄, NOTE/STYLE 블록, 시간 뒤의 위치 설정(align:start 등)은 버린다.

규칙
  - 형식 1: 각 줄의 시작 시간 = 그 줄의 타임스탬프, 끝 시간 = 다음 줄의 타임스탬프
  - 형식 1: 시간 뒤에 붙은 "N분 N초" / "N초" / "N분" 표기는 앞의 시간과 일치할 때만 지운다 (본문 숫자는 보존)
  - 형식 1: '#', '>', '---'로 시작하는 줄과 빈 줄은 무시
  - 형식 1: 마지막 텍스트 줄 뒤에 시간이 없으면 끝 시간을 글자 수로 추정하고 경고를 출력
  - 형식 2: 블록의 시작·끝 시간은 원래 파일 그대로 쓴다. 말이 없는 블록은 뺀다.
  - 텍스트 내용은 한 글자도 바꾸지 않는다 (오탈자 수정은 하지 않음)
"""
import os
import re
import sys

TS_RE = re.compile(r"^\s*[\[(]?(?:(\d{1,2}):)?(\d{1,3}):(\d{2})[\])]?")
KO_LABEL_RE = re.compile(r"^\s*(?:(\d+)\s*시간\s*)?(?:(\d+)\s*분\s*)?(?:(\d+)\s*초)?")
CUE_RE = re.compile(
    r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})\s*-->\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})"
)


def to_srt_time(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def ko_label_sec(m):
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)


def parse(path):
    rows = []  # (start_sec, text)
    for raw in open(path, encoding="utf-8-sig"):
        line = raw.rstrip("\n")
        if not line.strip() or line.lstrip().startswith(("#", ">", "---")):
            continue
        m = TS_RE.match(line)
        if not m:
            if rows and line.strip():
                # 시간만 있던 줄 바로 다음의 "5초" 같은 한글 시간 표기는 지운다
                if not rows[-1][1]:
                    lab = KO_LABEL_RE.match(line)
                    if lab and lab.group(0).strip() and not line[lab.end():].strip() and ko_label_sec(lab) == rows[-1][0]:
                        continue
                # 타임스탬프 없는 줄은 앞 줄의 이어지는 말로 붙인다
                rows[-1] = (rows[-1][0], (rows[-1][1] + " " + line.strip()).strip())
            continue
        h = int(m.group(1) or 0)
        mi, se = int(m.group(2)), int(m.group(3))
        start = h * 3600 + mi * 60 + se
        rest = line[m.end():]
        lab = KO_LABEL_RE.match(rest)
        if lab and lab.group(0).strip() and ko_label_sec(lab) == start:
            rest = rest[lab.end():]
        rows.append((start, rest.strip()))
    return rows


def cue_sec(h, m, s, ms):
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def parse_cues(path):
    """.srt/.vtt 자막 파일에서 (시작, 끝, 텍스트) 목록을 돌려준다. 텍스트 줄바꿈은 그대로 둔다."""
    blocks = []
    lines = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n").replace("\r", "\n").split("\n")
    i = 0
    while i < len(lines):
        m = CUE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        g = m.groups()
        start, end = cue_sec(*g[0:4]), cue_sec(*g[4:8])
        i += 1
        text = []
        while i < len(lines) and lines[i].strip() and not CUE_RE.match(lines[i]):
            text.append(lines[i].rstrip())
            i += 1
        # 다음 블록의 번호 줄이 텍스트 끝에 붙어 읽힌 경우 떼어 낸다
        if text and re.fullmatch(r"\d+", text[-1].strip()) and i < len(lines) and CUE_RE.match(lines[i]):
            text.pop()
        blocks.append((start, end, "\n".join(text).strip()))
    return blocks


def is_subtitle_file(path):
    if path.lower().endswith((".srt", ".vtt")):
        return True
    with open(path, encoding="utf-8-sig") as f:
        return any(CUE_RE.match(line) for line in f)


def from_transcript(rows, warnings):
    for (a, _), (b, _) in zip(rows, rows[1:]):
        if b < a:
            warnings.append(f"시간이 거꾸로 된 곳: {to_srt_time(a)} → {to_srt_time(b)}")
    blocks = []
    for i, (start, text) in enumerate(rows):
        if not text:
            continue  # 말 없는 구간 / 영상 끝 표시
        if i + 1 < len(rows):
            end = rows[i + 1][0]
        else:
            end = start + min(max(len(text) / 12, 2), 7)
            warnings.append(f"마지막 블록의 끝 시간이 없어 {to_srt_time(end)}로 추정했어요. 영상과 대조하세요.")
        if end <= start:
            warnings.append(f"{to_srt_time(start)} 블록의 길이가 0초예요. 타임스탬프를 확인하세요.")
            end = start + 1
        if end - start > 12:
            warnings.append(f"{to_srt_time(start)} 블록이 {end - start:.0f}초로 길어요 (다음 타임스탬프까지 말이 없을 수 있음).")
        blocks.append((start, end, text))
    return blocks


def from_cues(cues, warnings):
    blocks = []
    for start, end, text in cues:
        if not text:
            continue
        if end <= start:
            warnings.append(f"{to_srt_time(start)} 블록의 끝 시간이 시작보다 빨라요. 1초로 맞췄어요.")
            end = start + 1
        if end - start > 12:
            warnings.append(f"{to_srt_time(start)} 블록이 {end - start:.0f}초로 길어요.")
        if blocks and start < blocks[-1][0]:
            warnings.append(f"시간이 거꾸로 된 곳: {to_srt_time(blocks[-1][0])} → {to_srt_time(start)}")
        elif blocks and start < blocks[-1][1]:
            warnings.append(f"{to_srt_time(start)} 블록이 앞 블록과 겹쳐요 (앞 블록 끝 {to_srt_time(blocks[-1][1])}).")
        blocks.append((start, end, text))
    return blocks


def main():
    if len(sys.argv) not in (2, 3):
        print("사용법: python3 transcript_to_srt.py <입력.md|.txt|.srt|.vtt> [출력.srt]")
        sys.exit(2)
    src = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) == 3 else re.sub(r"\.(md|txt|vtt)$", "", src, flags=re.I) + ".srt"
    if os.path.abspath(out) == os.path.abspath(src):
        print("입력과 출력이 같은 파일이에요. 원본을 지키기 위해 출력 경로를 따로 적어 주세요.")
        sys.exit(2)

    warnings = []
    if is_subtitle_file(src):
        kind = "자막 파일"
        cues = parse_cues(src)
        if not cues:
            print("자막 시간(00:00:00,000 --> 00:00:00,000)을 찾지 못했습니다. 형식을 확인하세요.")
            sys.exit(2)
        blocks = from_cues(cues, warnings)
        skipped = len(cues) - len(blocks)
    else:
        kind = "타임스탬프 대본"
        rows = parse(src)
        if not rows:
            print("타임스탬프가 있는 줄을 찾지 못했습니다. 형식을 확인하세요.")
            print("(Whisper 키트를 썼다면 같은 이름의 .srt 파일을 쓰세요. .txt에는 시간이 없어요.)")
            sys.exit(2)
        blocks = from_transcript(rows, warnings)
        skipped = len(rows) - len(blocks)

    with open(out, "w", encoding="utf-8") as f:
        for n, (s, e, t) in enumerate(blocks, 1):
            f.write(f"{n}\n{to_srt_time(s)} --> {to_srt_time(e)}\n{t}\n\n")

    print(f"# 변환 결과: {src} → {out}")
    print(f"입력 형식: {kind}")
    print(f"블록 {len(blocks)}개 (말 없는 구간 {skipped}개 제외)")
    if warnings:
        print("\n## 확인할 점")
        for w in warnings:
            print(f"- {w}")
    else:
        print("\n확인할 점 없음")


if __name__ == "__main__":
    main()
