#!/usr/bin/env python3
"""
glossary_merge.py - 영상별 용어집을 총 용어집(Glossary/glossary.md)에 합치는 스크립트 (Python 표준 라이브러리만 사용)

사용법
  python3 .claude/scripts/glossary_merge.py Input/<영상제목>_glossary.md [Glossary/glossary.md]

규칙
  - 영상별 용어집은 마크다운 표 또는 "* **용어**: 설명" 목록 둘 다 읽는다.
    목록에 영어가 없으면 영어 칸을 "(미정: 번역가가 정함)"으로 넣는다.
  - 마크다운 표는 열 이름이 달라도 된다.
      한국어 칸: 한국어 / 용어 / 단어 / 표현 / Korean / Term
      영어 칸:   영어 / English / 번역
      설명 칸:   뜻 / 맥락 / 설명 / 의미 / 비고 / Note / Context
  - 총 용어집에 없는 한국어 용어만 총 용어집 표 끝에 한 줄씩 추가한다 (총 용어집 형식으로 맞춰서).
  - 같은 한국어 용어가 이미 있는데 영어 번역이 다르면 덮어쓰지 않고 "충돌"로 보고한다.
    → 메인 에이전트가 크리에이터에게 채팅으로 어느 쪽을 쓸지 물어본다.
  - 용어 비교는 공백·대소문자를 무시한다.
  - 총 용어집이 없으면 기본 표 형식으로 새로 만든다.
"""
import os
import re
import sys

KO_KEYS = ("한국어", "용어", "단어", "표현", "korean", "term")
EN_KEYS = ("영어", "english", "번역", "translation")
NOTE_KEYS = ("뜻", "맥락", "설명", "의미", "비고", "note", "context", "meaning")

DEFAULT_HEADER = (
    "# Glossary\n\n"
    "**번역 규칙:** 번역 전 반드시 이 용어집을 참고하고, 아래 단어는 \"영어 번역\" 칸의 표현을 그대로 쓸 것.\n\n"
    "| 한국어 | 영어 번역 | 뜻·쓰는 맥락 |\n|---|---|---|\n"
)


def norm(s):
    return re.sub(r"\s+", "", s).lower()


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def is_sep(cells):
    return all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c) and any(cells)


def find_col(header, keys, exclude=()):
    for i, h in enumerate(header):
        hl = h.lower()
        if i in exclude:
            continue
        if any(k in hl for k in keys):
            return i
    return None


def read_tables(path):
    """파일 안의 모든 표에서 (ko, en, note) 목록을 돌려준다."""
    entries = []
    lines = open(path, encoding="utf-8-sig").read().splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and is_sep(split_row(lines[i + 1])):
            header = split_row(lines[i])
            ko = find_col(header, KO_KEYS)
            en = find_col(header, EN_KEYS, exclude=(ko,))
            note = find_col(header, NOTE_KEYS, exclude=(ko, en))
            if ko is None:
                ko = 0
            if en is None:
                en = 1 if len(header) > 1 and ko != 1 else None
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                c = split_row(lines[i])
                get = lambda j: c[j] if j is not None and j < len(c) else ""
                term = get(ko).strip("*` ")
                if term:
                    entries.append((term, get(en), get(note)))
                i += 1
            continue
        i += 1
    return entries


BULLET_RE = re.compile(r"^\s*[-*+]\s+\*\*(.+?)\*\*\s*[:：\-–—]\s*(.*)$")
EN_IN_TERM_RE = re.compile(r"\(([A-Za-z][^()]*)\)")
UNDECIDED = "(미정: 번역가가 정함)"


def read_bullets(path):
    """'* **용어**: 설명' 형식의 목록에서 (ko, en, note)를 돌려준다. 영어 칸이 없으면 미정으로 둔다."""
    entries = []
    for line in open(path, encoding="utf-8-sig"):
        m = BULLET_RE.match(line)
        if not m:
            continue
        term, note = m.group(1).strip(), m.group(2).strip()
        en = ""
        e = EN_IN_TERM_RE.search(term)
        if e and re.search(r"[가-힣]", term):
            en = e.group(1).strip()
        entries.append((term, en or UNDECIDED, note))
    return entries


def main():
    if len(sys.argv) not in (2, 3):
        print("사용법: python3 glossary_merge.py <영상별_glossary.md> [Glossary/glossary.md]")
        sys.exit(2)
    src = sys.argv[1]
    master = sys.argv[2] if len(sys.argv) == 3 else os.path.join("Glossary", "glossary.md")
    if not os.path.exists(src):
        print(f"영상별 용어집을 찾지 못했습니다: {src}")
        sys.exit(2)

    new_entries = read_tables(src) + read_bullets(src)
    if not new_entries:
        print(f"# 용어집 합치기: {src}\n용어를 찾지 못했습니다. 영상별 용어집이 마크다운 표나 '* **용어**: 설명' 목록 형식인지 확인하세요.")
        sys.exit(2)

    if not os.path.exists(master):
        os.makedirs(os.path.dirname(master) or ".", exist_ok=True)
        open(master, "w", encoding="utf-8").write(DEFAULT_HEADER)
    text = open(master, encoding="utf-8-sig").read()
    existing = {norm(k): (k, e) for k, e, _ in read_tables(master)}

    added, conflicts, same = [], [], []
    seen = set()
    for term, en, note in new_entries:
        key = norm(term)
        if key in seen:
            continue
        seen.add(key)
        if key in existing:
            old_term, old_en = existing[key]
            if en and en != UNDECIDED and norm(en) != norm(old_en):
                conflicts.append((old_term, old_en, en))
            else:
                same.append(old_term)
        else:
            added.append((term, en, note))

    if added:
        new_rows = "".join(f"| {t} | {e} | {n} |\n" for t, e, n in added)
        lines = text.splitlines(keepends=True)
        last_row = max((i for i, l in enumerate(lines) if l.strip().startswith("|")), default=None)
        if last_row is None:
            text = text.rstrip("\n") + "\n\n| 한국어 | 영어 번역 | 뜻·쓰는 맥락 |\n|---|---|---|\n" + new_rows
        else:
            if not lines[last_row].endswith("\n"):
                lines[last_row] += "\n"
            lines.insert(last_row + 1, new_rows)
            text = "".join(lines)
        open(master, "w", encoding="utf-8").write(text)

    print(f"# 용어집 합치기: {src} → {master}")
    print(f"영상 용어 {len(seen)}개 중 새로 추가 {len(added)}개, 이미 있음 {len(same)}개, 충돌 {len(conflicts)}개")
    if added:
        print("\n## 새로 추가한 용어")
        for t, e, _ in added:
            print(f"- {t} → {e}")
        if any(e == UNDECIDED for _, e, _ in added):
            print("\n영어 번역이 비어 있는 용어는 \"(미정: 번역가가 정함)\"으로 넣었어요. 번역가가 문맥에 맞게 정하고, 최종 리포트의 용어집 후보에서 크리에이터가 확정해요.")
    if conflicts:
        print("\n## 충돌 (총 용어집은 그대로 둠. 크리에이터에게 확인 필요)")
        for t, old, new in conflicts:
            print(f"- {t}: 총 용어집 \"{old}\" / 이번 영상 용어집 \"{new}\"")


if __name__ == "__main__":
    main()
