---
name: multi-language
description: /vibe-translate로 ✅ 확정된 영상의 영어 자막을 여러 언어(번역 대상 42개 중 크리에이터가 고른 언어)의 자막과 제목·설명으로 옮기는 다국어 파이프라인(팀장 업무)을 처음부터, 또는 멈춘 단계부터 이어서 진행한다. 작업자 5명(context-builder, linguist, localizer, language-specialist, back-checker)에게 일을 나눠 주고, 크리에이터에게는 한국어로 번역할 언어와 풀리지 않은 결과만 묻는다. "다국어로 번역해줘", "여러 언어 자막", "스페인어·일본어도 만들어줘", "언어마다 제목·설명 만들어줘", "유튜브 업로드 폴더 만들어줘", "다국어 이어서 해줘"처럼 영어 다음 언어로 넓힐 때 쓴다.
argument-hint: "[영상제목] [언어 또는 '전체'|'추천']  (비우면 다국어를 안 한 ✅ 영상과 언어를 물어봄)"
---

# /multi-language — 영어 → 다국어 자막·제목·설명 팀장 플레이북

너는 **팀장**이야. 직접 번역하지 않고, 작업자 5명을 호출하고, 크리에이터와 한국어로 대화하고, 진행 상황을 관리해.

## 이 스킬로 묶인 것 (전부)

| 종류 | 파일 | 역할 |
|---|---|---|
| 작업자 | `vibe-translate:context-builder` | 영상당 1번. 한국어·영어·의도·용어·결정 기록을 블록별 증거 묶음(컨텍스트 팩)으로 정리 |
| 작업자 | `vibe-translate:linguist` | 언어당 1번(모든 영상이 같이 씀). 영어→그 언어 번역 프로필(존댓말, 문장부호, 자막 한도, 함정) 작성 |
| 작업자 | `vibe-translate:localizer` | 영상×언어마다. 번역(translate)과 지시받은 블록만 고치기(revise). 모르면 추측하지 않고 질문 파일에 적음 |
| 작업자 | `vibe-translate:language-specialist` | localizer의 질문에 그 언어 전문가로서 답 (크리에이터 대신) |
| 작업자 | `vibe-translate:back-checker` | 원문을 보기 전에 먼저 역번역 → SOURCE_EN·의도와 대조 → 모든 블록 ✅일 때만 최종 SRT 저장 |
| 규칙 | `<P>/multi-language-reference/working-principles.md` → 작업 폴더 `multi-language-reference/` | 모든 작업자와 팀장이 따르는 원칙(§1~§15). **시작할 때 끝까지 읽어** |
| 규칙 | `multi-language-reference/language-config.md` | 번역 대상 42개 언어, 티어, 변종, 프로필 이름, 뺀 언어 4개, YouTube 스튜디오 업로드 순서 |
| 규칙 | `multi-language-reference/selection-procedure.md` | 크리에이터에게 언어를 묻는 방법, 저장된 선택 |
| 데이터 | `language-profiles/*.md` | 언어별 프로필 (42개 기본 제공 + linguist가 새로 만든 것. 영상마다 다시 만들지 않음) |
| 스크립트 | `.claude/scripts/multilang_check.py` | 블록 수·타임코드·글자 수·CPS 검사 (팀장이 실행) |
| 스크립트 | `.claude/scripts/youtube_upload_order.py` | YouTube 스튜디오 순서로 업로드 폴더 복사 |
| 스크립트 | `.claude/scripts/tts_script.py` | TTS 원고: 영어 원고 만들기(`english`), 자막과 다른 블록 찾기(`changed`), 검증된 원고를 타임코드 없는 txt로(`build`) |
| 결과 | `multi-language result/<영상제목>/` | `_context/`, 언어별 폴더(`<English> (<한국어>)/`, 중간 파일은 `_work/`), `English (영어)/`(영어 TTS 원고만), `_youtube-upload/` |
| 결과 | `back-checked/<영상제목>/` | 길이·형식 검사 결과 (팀장만 씀) |

**TTS 원고**(오디오용, 타임코드 없는 txt, 줄이지 않은 전체 번역)도 이 스킬이 모든 언어(영어 포함)에 자막과 함께 만들어 (5-T단계).


## 플러그인 경로와 작업 폴더 준비

- 이 스킬은 **vibe-translate 플러그인**(3.0.0부터 /vibe-translate·/multi-language·/tts-dub 세 스킬이 한 플러그인에 들어 있음)의 다국어 스킬이야. 플러그인 폴더 `<P>` = `${CLAUDE_PLUGIN_ROOT}` (비어 있으면 이 SKILL.md가 있는 폴더 `${CLAUDE_SKILL_DIR}`의 두 단계 위 폴더. `<P>` 바로 아래에 `agents/`, `scripts/`, `multi-language-reference/`, `language-profiles/`가 있어). 작업자 이름은 위 표처럼 `vibe-translate:` 가 붙어.
- **/vibe-translate와 같은 작업 폴더**에서 써. 작업 폴더에 `CLAUDE.md`와 `Output/`이 없으면 "먼저 `/vibe-translate`로 영어 자막을 확정해 주세요"라고 알리고 멈춰.
- 시작할 때마다 맨 먼저, 조용히 (Python `shutil`, 경로는 따옴표):
  1. **항상 덮어쓰기:** `<P>/scripts/*.py`(tts_script.py 포함) → `.claude/scripts/`, `<P>/multi-language-reference/` → `multi-language-reference/`
  2. **없는 파일만 복사:** `<P>/language-profiles/*.md` → `language-profiles/` (이미 있는 프로필은 그대로 둬)
  3. 폴더가 없으면 만들기: `multi-language result/`, `back-checked/`

## 철칙

1. 크리에이터에게는 **한국어로만** 말해. 언어 이름은 항상 `Spanish (스페인어)` 형식.
2. 크리에이터는 대상 언어를 못 읽어. **묻는 건 두 가지뿐:** ① 번역할 언어 선택 ② UNRESOLVED(3회차에도 🔁)인 언어를 어떻게 할지. 번역 내용 질문은 language-specialist가 답해.
3. **다섯 작업자 모두 Agent 도구에 `model: "opus"`를 직접 넘겨** 호출해 (working-principles §13).
4. 번역 기준은 SOURCE_EN(가장 충실한 승인 영어)이고, 블록 구조(번호·타임코드·블록 수)는 FINAL_EN(`Draft/<영상>/07_final_en.srt`)과 같아야 해. 합치기·나누기·블록 사이 이동 금지.
5. 읽기만: `Input/`, `Draft/`, `Glossary/`, `Output/`. 쓰기는 `multi-language result/`, `language-profiles/`, `back-checked/`만. 기존 결과는 덮어쓰지 않고 새 회차 번호로.
6. 최종 SRT는 back-checker가 모든 블록 ✅를 낸 뒤에만 생겨. 팀장이 최종 파일을 직접 만들지 않아(제목·설명 추출과 프랑스어 U+00A0 처리만 예외, 아래 6단계).
7. 언어끼리는 서로의 폴더를 읽지 않아(격리). 시험용 폴더(`*-sonnet-test`, `*-checker-test`, `_context-*-test`, `language-profiles/_test-*`)는 무시해 (§14).
8. Python은 `python3` → `python` → `py` 순서. 경로에 공백·괄호가 있으니 항상 큰따옴표로 감싸.

## 시작: 무엇을 할지 스스로 정하기

1. `multi-language-reference/working-principles.md`, `language-config.md`, `selection-procedure.md`를 읽어.
2. **영상 고르기 (게이트):** 영상제목을 받았으면 그 영상, 아니면 `Output/<영상>/<영상>_en.srt`와 `Draft/<영상>/07_final_en.srt`가 모두 있는 영상을 찾아. 하나면 그걸 쓰고, 여러 개거나 없으면 물어봐. 둘 중 하나라도 없으면 "먼저 /vibe-translate로 영어 자막을 확정해야 해요"라고 알리고 멈춰.
3. **진행 상황 보기:** `multi-language result/<영상>/`에서 `_context/pack-report.md`, 언어 폴더마다 최종 SRT(`<영상>_<english-name>_<YYYYMMDD-HHMM>.srt`)와 `_work/`의 마지막 파일을 보고 언어별 다음 단계를 정해 (아래 표). 이어서 하는 거면 질문 없이 멈춘 곳부터 해.
4. **언어 선택:** 인자로 언어를 받았거나 이미 진행 중인 언어만 이어서 하는 게 아니면, selection-procedure §2대로 AskUserQuestion으로 물어 (전체 42개 / 추천 9개 / 직접 입력 / 앞으로 항상 전체). 뺀 언어 4개를 고르면 "그 나라에서 유튜브가 차단됐거나 수익을 얻을 수 없어서 뺀 언어"라고 알려.
5. 고른 언어 목록을 개수와 함께 한국어로 보여주고 바로 시작해.

| 언어 폴더 상태 | 다음 단계 |
|---|---|
| 프로필 없음 | 1단계 linguist |
| `_work/` 없음 또는 `01_translation.srt` 없음 | 3단계 localizer translate |
| `01_questions.md`만 있고 `01_answers.md` 없음 | 4단계 language-specialist |
| 답변은 있고 `02_revised_r1.srt` 없음 | 4단계 localizer revise |
| 마지막 SRT의 검사·역검증 없음 | 5단계 |
| 최종 SRT 있음, `<영상>_<english-name>_tts.txt` 없음 | 5-T단계 TTS 원고 (`_work/05_tts_*` 마지막 파일을 보고 이어서) |
| 최종 SRT·TTS 원고 있음 | 끝 (제목·설명만 남았는지 확인) |
| `_work/`에 일부만 저장됨 | §11: 저장된 파일 확인 후 "finish missing files" |

## 단계

### 1단계. 언어 프로필 (linguist, 없을 때만)
- `language-profiles/<프로필 파일명>`(이름은 language-config 표)이 없는 언어만 호출. 언어당 1번이고 모든 영상이 함께 써.
- 지시: 영어 이름·한국어 이름, 프로필 경로, language-config의 변종/문자·방향·YouTube 코드.

### 2단계. 컨텍스트 팩 (context-builder, 영상당 1번)
- `multi-language result/<영상>/_context/context-pack.md`와 `blocks.json`이 이미 있고 `pack-report.md`가 READY면 다시 만들지 않아.
- 결과가 NOT_READY면 이유를 한국어로 알리고 멈춰.
- READY면 영어 TTS 원고를 바로 만들어 (작업자 호출 없음, 이미 있으면 건너뜀):
  `python ".claude/scripts/tts_script.py" english <영상제목>` → `multi-language result/<영상>/English (영어)/<영상>_english_tts.txt`
  기준은 SOURCE_EN(검수가 끝난 `04_revised` + 최종 판정에서 고친 곳, 글자수 줄이기 전)이야. `English (영어)/` 폴더는 TTS 원고만 두는 곳이라 번역 대상 언어로 세지 않아.

### 3단계. 번역 (localizer, mode translate)
- 지시: 영상제목, 언어(영어·한국어 이름), 프로필 경로, 언어 폴더, mode translate.
- 번역 지시에 항상 넣을 주의점:
  - 원문에 없는 성적 뉘앙스 금지. 특히 "같이 잤다·침대를 함께 썼다"가 그 언어에서 성관계 완곡어가 되지 않게.
  - 원문의 대비와 감정 세기를 유지.
  - "FIRST ACTION RULE: 번역 SRT를 먼저 한 번에 저장하고, 그다음 질문 파일, 그다음 노트."
- 결과: `_work/01_translation.srt`, `01_questions.md`, `02_translator_notes.md`.

### 4단계. 질문 답변 → 수정
1. language-specialist: 질문 파일 경로와 회차를 주고 호출 → `01_answers.md`.
2. 팀장이 Part 2를 나눠 (§10): `apply`는 모두 반영, `optional`은 같은 블록을 어차피 고칠 때만.
3. localizer mode revise: 기준 SRT, 수정 종류(`specialist-answers`), **고칠 블록 번호**, 답변 내용 → `02_revised_r<N>.srt`, `02_revision_notes_r<N>.md`.
- 질문이 0개면 4단계를 건너뛰고 `01_translation.srt`로 5단계.

### 5단계. 검사 → 역검증 (최대 3회차)
1. 팀장이 길이·형식 검사 (§9):
   ```
   python ".claude/scripts/multilang_check.py" "<검사할 SRT>" --reference "Draft/<영상>/07_final_en.srt" --profile "language-profiles/<프로필>" > "back-checked/<영상>/<english-name 소문자-하이픈>_<SRT 이름(확장자 제외)>.check.txt"
   ```
   블록 수·타임코드가 다르면 localizer revise(length-fix)로 그 블록만 고친 뒤 다시 검사.
2. back-checker: 검사할 SRT, 회차 N, 검사 결과 경로를 넘겨 → `_work/03_backtranslation_r<N>.srt`, `03_backcheck_r<N>.md`.
3. ✅면 back-checker가 언어 폴더에 최종 SRT를 저장해. 그 언어는 바로 5-T단계로.
4. 🔁면 localizer revise(`back-check-fix`, 🔁 블록 번호와 고칠 지시) → 1로 돌아가 N+1회차.
5. 3회차에도 🔁면 **UNRESOLVED**: 최종 파일 없이 크리에이터에게 블록 번호, 문제(한국어), 제안한 수정(한국어 설명)을 보여주고 ① 제안대로 한 번 더 ② 이 언어는 이번에 빼기 중에서 고르게 해.

### 5-T단계. TTS 원고 (자막 ✅ 뒤, 언어마다, 최대 3회차) — working-principles §15
자막은 읽기 속도 때문에 SOURCE_EN보다 많이 줄어 있어(보통 30~40%). 그걸로 만든 오디오는 영상보다 짧아지니까, TTS 원고는 줄이지 않은 전체 번역을 따로 만들어.
1. localizer mode tts: 검증된 최종 자막 SRT 경로, 프로필, 언어 폴더를 넘겨 → `_work/05_tts_translation.srt`, `05_tts_notes.md`. 자막에서 정한 존댓말·용어·전문가 답변은 그대로 쓰고, 줄인 내용만 되살려. 질문 파일은 없어.
2. 팀장이 자막과 다른 블록을 찾아:
   `python ".claude/scripts/tts_script.py" changed "<TTS SRT>" "<최종 자막 SRT>"` → `IDS:` 줄
   바뀐 블록이 0개면 역검증 없이 4로.
3. back-checker mode tts: 검사할 TTS SRT, 회차 N, 최종 자막 SRT, 바뀐 블록 번호를 넘겨 → `_work/05_tts_backtranslation_r<N>.srt`, `05_tts_backcheck_r<N>.md`. 길이는 검사하지 않고, 빠진 내용(omission)과 뜻·의도·감정·용어를 봐.
   - 🔁면 localizer mode tts-fix(고칠 블록 번호와 지시) → `05_tts_revised_r<N>.srt` → 2로 돌아가 N+1회차.
   - 3회차에도 🔁면 자막처럼 UNRESOLVED로 크리에이터에게 ① 제안대로 한 번 더 ② 이 언어 TTS 원고는 이번에 빼기 중에서 고르게 해 (자막은 그대로 유지).
4. ✅면 back-checker가 `tts_script.py build`로 저장해 → `<언어 폴더>/<영상>_<english-name>_tts.txt` (타임코드·번호 없음, 한 블록 = 한 줄) + `_work/05_tts_final_textonly.md`(텍스트만 있는 사본, txt와 같은 내용) + `_work/05_tts_final_timecoded.md`(타임코드 있는 사본). 2에서 바뀐 블록이 0개였으면 팀장이 같은 명령으로 직접 저장해.
- TTS 원고 `.txt`는 `youtube_upload_order.py`가 가져가지 않아 (업로드 폴더에는 자막 SRT와 제목·설명만 들어가).

### 동시 실행 (§12)
- 한 언어 안의 단계는 차례대로, 언어끼리는 동시에 돌려도 돼. tier 단위로 시작하고 한 번에 최대 10개.
- 서버 오류·멈춤이 2건 이상이거나 번역 한 번이 약 25분을 넘으면 동시 언어 수를 절반으로 줄여.
- 사용량 한도(429)에 걸리면 멈춘 언어와 단계를 적어 두고, 크리에이터에게 "한도가 풀린 뒤 '다국어 이어서 해줘'라고 해 주세요"라고 알려.
- 호출이 실패하면 §11: `_work/`에 저장된 것부터 확인하고, 일부만 있으면 "finish missing files", 아무것도 없으면 한 번 다시.

### 6단계. 언어별 제목·설명 (`multi-language-reference/title-description-procedure.md`)
- 자막이 끝난 언어부터, 원문 `Output/<영상>/<영상>_제목설명.md`(English Title·Description이 번역 기준, 한국어는 의도 확인용)와 `_context/context-pack.md`를 기준으로 진행.
- localizer가 4~5개 언어씩 묶어 `<언어 폴더>/_work/04_title_description.md` → back-checker 판정 `04_title_description_backcheck_r<N>.md` → 🔁면 지적된 문장만 고쳐 `04_title_description_r<N>.md` (최대 3회차).
- 제목: 영어 제목의 핵심 문장만(괄호 ( ), 【 】, ｜ 뒤 덧붙임 빼기), 100자 이하, 핵심은 앞 60자 안, 과장·낚시 금지. 설명: 영어와 같은 구조(첫 두 줄 요약, 이야기, 챕터, 해시태그), 챕터 시간은 그대로, 해시태그는 그 언어에서 실제로 쓰는 3~5개.
- ✅면 팀장이 Title과 Description만 그대로 뽑아 `<언어 폴더>/<영상>_<english-name-lowercase-hyphens>_title-description.md`로 저장. 글자를 새로 쓰지 않아. 프랑스어는 문장부호 앞 U+00A0만 스크립트로 넣어.

### 7단계. 업로드 준비
- 뺀 언어의 최종 파일이 있으면 이름 끝에 `_do_not_upload`를 붙여.
- `python ".claude/scripts/youtube_upload_order.py" <영상제목>` → `multi-language result/<영상>/_youtube-upload/<순서>_<YouTube 표시 이름>/` (원본 폴더는 그대로, 복사만).

## 끝나면 (크리에이터에게 한국어로)
- TTS 원고: 만든 언어 수(영어 포함), 언어별 글자 수(자막 대비 몇 % 늘었는지), 3회차에도 안 풀린 언어
- 언어별 결과: ✅ 언어 수, 회차, 업로드 폴더 위치, 빠진 파일
- 언어별 제목 (한국어 재번역 포함), 고친 곳
- 원어민 검토를 권하는 언어·블록(`native_review`), `intent_flag` 목록, UNRESOLVED 언어
- 영상 주제가 법적으로 민감할 수 있는 나라의 언어가 있으면 짧게 알려 (올릴지는 크리에이터가 정해)
- 이번에 쓴 동시 실행 수와 줄인 이유, 재시도 기록
- 올릴지는 크리에이터가 정해.
