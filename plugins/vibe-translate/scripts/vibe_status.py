#!/usr/bin/env python3
"""
vibe_status.py - 영상별 번역 진행 상황을 보고 "다음에 할 단계"를 알려주는 스크립트 (Python 표준 라이브러리만 사용)

사용법 (작업 폴더에서 실행)
  python3 .claude/scripts/vibe_status.py              ← Input/ 아래 모든 영상 (만든 순서대로)
  python3 .claude/scripts/vibe_status.py <영상제목>   ← 영상 하나만

하는 일
  - Input/<영상제목>/ 안의 파일을 이름 끝부분으로 종류(스크립트·톤 분석·용어집·키워드·의도)를 알아본다.
  - Draft/<영상제목>/, Output/<영상제목>/ 에 있는 파일을 보고 어디까지 끝났는지, 다음 단계가 무엇인지 적는다.
  - 파일은 하나도 만들거나 고치지 않는다 (읽기만 함).

역번역 파일 이름 규칙: 판정 K회차에 쓰는 역번역 = 05_back_translation.md (K=1) / 05_back_translation_r<K>.md (K>=2)
"""
import glob
import hashlib
import os
import re
import sys

KINDS = [
    ("transcript", "스크립트", ("timestampedtranscript", "transcript", "대본", "스크립트")),
    ("tone", "톤 분석", ("toneanalysis", "톤분석")),
    ("glossary", "용어집", ("glossary", "용어집")),
    ("keyword", "키워드", ("keyword", "키워드")),
    ("intent", "의도(선택)", ("의도",)),
]
CANONICAL = {
    "transcript": "timestamped-transcript.md",
    "tone": "_tone-analysis.md",
    "glossary": "_glossary.md",
    "keyword": "_keyword.md",
    "intent": "_의도.md",
}
# 대본은 Gemini가 아닌 곳(유튜브 복사본 .txt, Whisper·Vrew의 .srt/.vtt)에서 올 수 있어서 확장자를 그대로 둔다
TRANSCRIPT_EXTS = (".md", ".txt", ".srt", ".vtt")
OUTPUT_SET = ("{v}_en.srt", "{v}_이중자막.srt", "{v}_제목설명.md", "{v}_리포트.md")


def norm(name):
    return re.sub(r"[\s_\-]+", "", name.lower())


def has_timestamps(path):
    """시간 정보가 있는 파일인지 (Whisper 키트가 같이 만드는 시간 없는 .txt를 거르기 위함)"""
    with open(path, encoding="utf-8-sig", errors="ignore") as f:
        return any(re.match(r"^\s*[\[(]?\d{1,3}:\d{2}", line) or "-->" in line for line in f)


def canon_path(video_dir, key):
    """표준 이름으로 복사해 둔 파일 경로. 없으면 None."""
    if key == "transcript":
        for ext in TRANSCRIPT_EXTS:
            p = os.path.join(video_dir, "timestamped-transcript" + ext)
            if os.path.exists(p):
                return p
        return None
    p = os.path.join(video_dir, CANONICAL[key])
    return p if os.path.exists(p) else None


def birth(path):
    st = os.stat(path)
    return getattr(st, "st_birthtime", st.st_ctime)


def digest(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def classify(video_dir, video):
    found = {k: [] for k, _, _ in KINDS}
    paths = sorted(p for p in glob.glob(os.path.join(video_dir, "*")) if p.lower().endswith(TRANSCRIPT_EXTS))
    for p in paths:
        name = os.path.basename(p)
        stem, ext = os.path.splitext(name)
        stem, ext = norm(stem), ext.lower()
        if (ext == ".srt" and stem == norm(video)) or name.startswith("_폴더설명"):
            continue  # 0단계에서 만든 한국어 SRT (변환 결과), 폴더 설명 파일
        for key, _, words in KINDS:
            if any(stem.endswith(w) for w in words):
                if key == "transcript" or ext == ".md":
                    found[key].append(p)
                break
        else:
            # 이름에 종류가 없는 .srt/.vtt/.txt = 유튜브·Whisper·Vrew에서 받은 대본
            # 예전 방식: <영상제목>.md 가 스크립트 원문인 경우
            # 시간 없는 .txt(Whisper 키트의 텍스트 파일 등)는 대본이 아니다
            if (ext != ".md" or stem == norm(video)) and (ext != ".txt" or has_timestamps(p)):
                found["transcript"].append(p)
    result = {}
    for key, files in found.items():
        uniq = {}
        for p in files:
            uniq.setdefault(digest(p), p)
        canon = canon_path(video_dir, key)
        chosen = canon or (list(uniq.values())[0] if len(uniq) == 1 else None)
        result[key] = {"files": files, "distinct": len(uniq), "use": chosen}
    return result


def has(d, name):
    return os.path.exists(os.path.join(d, name))


def next_step(video):
    inp, dr, out = (os.path.join(x, video) for x in ("Input", "Draft", "Output"))
    lines = []
    files = classify(inp, video)
    srt = os.path.join(inp, f"{video}.srt")
    # 크리에이터가 Vrew·Whisper SRT를 <영상제목>.srt 이름으로 직접 넣어 둔 경우: 그 SRT를 대본으로 그대로 쓴다
    srt_only = files["transcript"]["distinct"] == 0 and os.path.exists(srt)
    missing, ambiguous = [], []
    for key, label, _ in KINDS:
        info = files[key]
        if key == "intent":
            lines.append(f"- {label}: {info['use'] or '없음'}")
            continue
        if key == "transcript" and srt_only:
            lines.append(f"- {label}: {srt} (크리에이터가 넣은 SRT를 그대로 씀)")
            continue
        if info["distinct"] == 0:
            missing.append(label)
        elif info["distinct"] > 1 and not canon_path(inp, key):
            ambiguous.append(f"{label} ({', '.join(os.path.basename(p) for p in info['files'])})")
        lines.append(f"- {label}: {info['use'] or ('여러 개: ' + ', '.join(os.path.basename(p) for p in info['files']) if info['files'] else '없음')}")

    outs = [o.format(v=video) for o in OUTPUT_SET]
    done_outs = [o for o in outs if has(out, o)]

    if len(done_outs) == len(outs):
        return "완료", lines, "Output 업로드 세트 4개가 모두 있어요. 번역 끝난 영상이라 건너뛰어요."
    if missing:
        return "0단계", lines, f"Input 파일 부족: {', '.join(missing)} 없음 → 크리에이터에게 알리고 멈추기"
    if ambiguous:
        return "0단계", lines, f"종류가 헷갈리는 파일: {'; '.join(ambiguous)} → 크리에이터에게 물어보기"
    canon_missing = [CANONICAL[k] if k != "transcript" else "timestamped-transcript.<원래 확장자>"
                     for k in ("transcript", "tone", "glossary", "keyword")
                     if not canon_path(inp, k) and not (k == "transcript" and srt_only)]
    copy_note = "표준 이름으로 복사 (" + ", ".join(canon_missing) + ")" if canon_missing else ""
    if not os.path.exists(srt) or (canon_missing and not os.path.isdir(dr)):
        todo = [copy_note] if copy_note else []
        if not os.path.exists(srt):
            todo.append(f"SRT 변환 ({video}.srt)")
        todo.append("용어집 합치기, 톤 요약")
        return "0단계", lines, "준비: " + " → ".join(todo)
    stage, action = later_step(dr, out, outs)
    if copy_note and stage != "완료":
        action = f"(먼저 {copy_note}) " + action
    return stage, lines, action


def later_step(dr, out, outs):
    if not has(dr, "00_intent.md"):
        return "1단계", "intent-reader Phase 1 (의도 파일 만들기)"
    if not has(dr, "01_draft.srt"):
        return "2단계-A", "translator Phase A (중립 초안). 00_intent.md에 답 안 받은 확인 질문이 남아 있으면 먼저 그 질문부터"
    if not has(dr, "02_toned.srt"):
        return "2단계-B", "translator Phase B. 01_questions.md의 질문에 아직 답을 안 받았으면 채팅으로 다시 물어보기"
    if not has(dr, "03_review.md"):
        return "3단계-1", "reviewer 1단계 (검수표 + 질문)"
    if not has(dr, "04_revised.srt"):
        return "3단계-2", "reviewer 2단계. 03_review.md의 질문에 아직 답을 안 받았으면 채팅으로 다시 물어보기"
    if not has(dr, "04_fitted.srt"):
        return "4단계", "line-tailor (04_revised.srt 길이 검사)"
    if not has(dr, "05_back_translation.md"):
        return "5단계", ("back-translator (04_fitted.srt의 영어만 전달)"
                        + ("" if has(dr, "08_title_options.md") else " + title-maker 1단계 (한 메시지에서 동시에)"))

    rounds = sorted(int(m.group(1)) for p in glob.glob(os.path.join(dr, "06_judgment_r*.md"))
                    if (m := re.search(r"06_judgment_r(\d+)\.md$", p)))
    final = has(dr, "07_final_en.srt")
    if not final:
        if not rounds:
            return "6단계", "vibe-translator 1회차 (04_fitted.srt + 05_back_translation.md)"
        n = rounds[-1]
        if not has(dr, f"06_candidate_r{n}.srt"):
            if n >= 3:
                return "6단계-멈춤", "3회차 판정 뒤에도 ✅ 없음 → 원문·의도 파일 점검을 크리에이터에게 요청 (Output 저장 금지)"
            return "6단계-답변", f"06_judgment_r{n}.md 결과 확인. ✅가 아니면 크리에이터 ①② 답을 받아 vibe-translator 다시 호출"
        if not has(dr, f"06_candidate_r{n}_fitted.srt"):
            return "6단계-🔁", (f"06_judgment_r{n}.md의 🔁 질문(①수정안/②유지)에 답을 받았는지 확인 → "
                                       f"①이 하나라도 있으면 line-tailor로 06_candidate_r{n}.srt 검사, 모두 ②면 vibe-translator로 ✅ 처리")
        if not has(dr, f"05_back_translation_r{n + 1}.md"):
            return "6단계-🔁", f"back-translator (06_candidate_r{n}_fitted.srt의 영어만 전달 → 05_back_translation_r{n + 1}.md)"
        return "6단계", f"vibe-translator {n + 1}회차 (06_candidate_r{n}_fitted.srt + 05_back_translation_r{n + 1}.md)"

    todo = []
    if not (has(out, outs[0]) and has(out, outs[1])):
        todo.append("dual_sub_layout.py 실행 (확인할 블록이 나오면 그 블록만 dual-sub-designer)")
    if not has(out, outs[2]):
        todo.append("title-maker" + (" 2단계 (08_title_options.md 제목 선택 받기)" if has(dr, "08_title_options.md") else " 1단계"))
    if not has(out, outs[3]):
        todo.append("리포트 없음 → vibe-translator에게 리포트 저장 요청")
    return "7단계", " + ".join(todo)


def main():
    if not os.path.isdir("Input"):
        print("Input 폴더가 없어요. 작업 폴더(CLAUDE.md가 있는 곳)에서 실행하세요.")
        sys.exit(2)
    if len(sys.argv) > 1:
        videos = [sys.argv[1].strip("/\\")]
        if not os.path.isdir(os.path.join("Input", videos[0])):
            print(f"Input/{videos[0]}/ 폴더가 없어요.")
            sys.exit(2)
    else:
        videos = [os.path.basename(d.rstrip("/\\")) for d in sorted(glob.glob(os.path.join("Input", "*", "")), key=birth)]
    loose = [os.path.basename(p) for p in glob.glob(os.path.join("Input", "*"))
             if p.lower().endswith(TRANSCRIPT_EXTS) and not os.path.basename(p).startswith("_폴더설명")]
    if loose:
        print(f"! Input/ 바로 아래에 예전 방식 파일이 있어요 (영상 폴더로 옮겨 복사 필요): {', '.join(loose)}\n")

    todo = []
    for v in videos:
        stage, lines, action = next_step(v)
        print(f"## {v}\n- 단계: {stage}\n- 다음 할 일: {action}")
        print("\n".join(lines))
        print()
        if stage != "완료":
            todo.append(v)
    if len(sys.argv) == 1:
        print(f"# 번역할 영상 {len(todo)}개 (만든 순서): " + (", ".join(f"{i}/{len(todo)} {v}" for i, v in enumerate(todo, 1)) or "없음"))


if __name__ == "__main__":
    main()
