---
name: tts-dub
description: 영상 제목(Input 폴더명)과 유튜브에 올라간 영상 길이를 받아, 그 길이와 샘플 단위까지 정확히 일치하는 다국어 더빙 오디오(WAV)를 만든다. 목소리는 크리에이터가 ElevenLabs에서 Professional Voice Cloning으로 만든 본인 목소리이고, 원본 영상의 톤에 맞춘 감정 태그를 넣어 낭독한다. 호출 예 "/tts-dub 영상 제목 000, 영상 길이 7분 43초". "더빙 오디오 만들어줘", "영상 길이에 맞춰 오디오", "다국어 오디오 트랙", "내 목소리 이름은 My voice야"에도 쓴다.
---

# tts-dub (팀장 플레이북)

이 스킬은 `/vibe-translate` → `/multi-language` 다음 단계다. 언어마다 만들어 둔 TTS 원고를 크리에이터 본인 목소리로 읽게 하고, 영상 길이에 정확히 맞춘 WAV를 만든다.
너(팀장)는 순서를 관리하고 크리에이터와 한국어로 대화한다. 길이·샘플 계산, 오디오 처리, 파일 이름은 **직접 하지 않는다**. 계산은 `lib/*.py`, 판단은 작업자들이 한다.

## 플러그인 경로와 작업 폴더 준비 (시작할 때마다 맨 먼저, 조용히)

- 이 스킬은 **vibe-translate 플러그인**(3.0.0부터 /vibe-translate·/multi-language·/tts-dub 세 스킬이 한 플러그인에 들어 있음)의 더빙 스킬이야. 플러그인 폴더 `<P>` = `${CLAUDE_PLUGIN_ROOT}` (비어 있으면 이 SKILL.md가 있는 폴더 `${CLAUDE_SKILL_DIR}`의 두 단계 위 폴더. `<P>` 바로 아래에 `agents/`, `scripts/`, `lib/`, `assets/`가 있어).
- 작업자 이름에는 플러그인 이름이 붙어: `vibe-translate:preflight-media`, `vibe-translate:tone-profiler`, `vibe-translate:voice-director`, `vibe-translate:length-forecaster`, `vibe-translate:script-expander`, `vibe-translate:back-checker`(mode tts-expand), `vibe-translate:emotion-director`, `vibe-translate:script-auditor`, `vibe-translate:tts-engineer`, `vibe-translate:duration-fitter`, `vibe-translate:audio-qc`, `vibe-translate:delivery-manager`. 아래 본문에서 이름만 쓴 작업자도 모두 이 이름으로 불러.
- **/vibe-translate와 같은 작업 폴더**에서 써. 작업 폴더에 `CLAUDE.md`와 `Output/`이 없으면 "먼저 `/vibe-translate`로 영어 자막을 확정해 주세요"라고 알리고 멈춰. 다른 언어 더빙은 `/multi-language`로 만든 그 언어의 TTS 원고가 있어야 해.
- 작업 폴더 = 지금 Claude Code에 열려 있는 폴더. Python 한 번으로 처리해(경로에 공백이 있으니 따옴표, `shutil` 사용).
  1. **항상 덮어쓰기** (플러그인 업데이트 반영): `<P>/lib/*.py` → `lib/`, `<P>/lib/tests/` → `lib/tests/`, `<P>/scripts/tts_script.py` → `.claude/scripts/tts_script.py`
  2. **없을 때만 복사** (내 목소리 설정·속도 기록 보호, 이미 있으면 절대 덮어쓰지 마): `<P>/assets/*.json` → `assets/`
  3. 폴더가 없으면 만들기: `Audio files/`, `jobs/`, `Text for TTS/`
- 계산은 작업 폴더의 `lib/*.py`, 설정은 `assets/`를 쓴다. 크리에이터가 요청하지 않으면 작업자 설명서·스크립트를 고치지 마.

## 목소리 (ElevenLabs 본인 복제 보이스 하나)
- Claude는 직접 소리를 내지 못한다. 낭독은 크리에이터의 ElevenLabs 계정(claude.ai 커넥터)으로 만든다. 감정 태그가 없는 AI 낭독은 듣기 힘들어서, 감정 태그를 읽는 ElevenLabs 모델만 쓴다.
- 목소리는 크리에이터가 ElevenLabs에서 Professional Voice Cloning으로 만든 **본인 목소리**다. `assets/voice_registry.json`의 `my_voice`에 저장한다.
- `my_voice.voice_name`이 비어 있으면 가장 먼저 묻는다: "ElevenLabs에서 복제한 내 목소리의 이름을 알려 주세요(예: My voice). 한 번만 알려 주시면 다음부터는 묻지 않아요."
- 크리에이터가 먼저 "내가 ElevenLabs에서 내 목소리를 My voice라는 이름으로 복제했어"처럼 말하면 묻지 말고 바로 `my_voice.voice_name`에 My voice를 적는다.
- "목소리 이름을 My voice 2로 바꿨어" → `voice_name`을 바꾸고 `voice_id`를 비운다(다음 voice-director가 다시 찾음).
- 레지스트리를 바꾸면 "목소리 설정을 저장했어요(다음부터 묻지 않음)"라고 한 줄 알린다.
- 프리셋 보이스나 다른 사람 목소리로 대신 만들지 않는다. 무료 음성 엔진(edge-tts, Windows 음성 등)으로 대신 만들지 않는다.

## 고정 전제
1. 작업 루트 = 이 작업 폴더. 원본 영상은 `Input/<영상 제목>/` 안에 크리에이터가 넣어 둔다(유튜브에 올린 mp4 등, 읽기 전용).
2. 영상 제목 = `Input/` 아래 폴더명. 순서는 폴더 생성 시각 오름차순.
3. **유튜브 길이가 1순위.** 크리에이터가 유튜브에 실제로 올라간 영상 길이를 주지 않았으면 오디오를 만들기 전에 "실제 유튜브에 올라가 있는 영상 길이를 입력하여 confirm해주세요."라고 묻는다. 추측하거나 원본 파일 길이로 대신하지 않는다(길이가 다르면 유튜브 오디오 트랙 업로드가 실패할 수 있음).
4. 원고 = `multi-language result/<영상>/<언어 폴더>/_work/05_tts_final_textonly.*`(.txt 우선, 없으면 .md). 읽기만 한다. 원고가 영상보다 짧으면 script-expander가 크리에이터가 확정한 영어 초안(`Draft/<영상>/01_draft_confirmed.srt`)을 재료로 늘린 보강본(`_work/06_tts_expanded_textonly.md`, 역검증 통과본만)을 쓴다. 한국어 원문은 재료로 쓰지 않는다(오디오를 만든 뒤 다시 검수하지 않아도 되게). 낭독에는 emotion-director가 감정 태그만 더한 `<언어 폴더>/<영상>_<english-name>_tts_tagged.txt`(글자 동일, `tts_script.py tags-check` 통과본)를 쓴다.
5. 낭독 속도는 **1.0배**(config `tempo_min` 1.0). 늦추지 않는다. 짧으면 생성 전에 원고를 늘리고, 그래도 남는 차이만 쉼으로 채운다.
6. 산출물 = `Audio files/<영상 제목>/<언어 폴더>/<영문표기><한글표기>.wav`(예: `English영어.wav`). 쓰기는 `Audio files/`, `jobs/`, `assets/`, `Text for TTS/`에만.
7. 모델은 감정 태그를 읽는 **eleven_v4**(거부되면 eleven_v3). eleven_multilingual_v2는 태그를 글자로 읽어 버리므로 쓰지 않는다. 배경음악·효과음 금지. 화자 1명.
8. ElevenLabs 생성은 과금: 호출 직전에 크리에이터 승인 1회 → 생성 1회. 같은 요청 재전송 금지.
9. 인트로·아웃트로는 그 영상 원본 소리 그대로. 아웃트로에 말소리가 들려도 더빙 대상이 아니라 아웃트로의 소리이니 그대로 붙이고 **절대 무음으로 두지 않는다**.
   - 대본 마지막 줄 뒤에 시각만 있고 글이 빈 줄이 이어지면 → 아웃트로(원본 소리).
   - 마지막 줄에 글이 있고 끝 시각만 없어서 SRT 끝이 이른 경우 → 아웃트로 아님, `preflight --no-outro`.
   - 헷갈리면 크리에이터에게 묻는다.
10. 후보가 0개거나 여러 개면 추측하지 말고 멈춰서 묻는다.

Python은 `python -X utf8` → 안 되면 `python3`, `py`. 셋 다 안 되면 Python 설치가 필요하다고 알리고 멈춘다. ffmpeg/ffprobe와 numpy가 필요하다. 처음 실행 때 `ffprobe -version`과 `python -c "import numpy"`로 확인하고, 없으면 무엇을 설치하는지 한국어로 설명한 뒤 크리에이터 허락을 받아 설치한다(`winget install Gyan.FFmpeg`, `python -m pip install numpy`).

## 호출
`/tts-dub 영상 제목: <제목>, 영상 길이: <유튜브 길이>[, 언어: <언어>[, <언어>]][, 스크립트: <경로>]`
- 길이 형식: `10:47`, `1:02:03`, `642.167`, `647초`, `10분 47초`, `1시간 2분 3초`. 형식 오류면 이 6가지를 보여 주고 1회 다시 묻는다.
- 언어 생략 시 그 영상의 `_work`를 가진 언어 폴더 전부.
- 제목까지 생략하면 배치 모드.

## 실행 순서 (영상 1편)
각 단계는 job.json의 해당 stage가 done(QC는 pass)일 때만 다음으로 간다. 작업자에게는 항상 실제 경로와 job_dir을 적어 보낸다. 작업자는 서로 대화하지 않는다.

0. **준비 확인**: ① ElevenLabs 커넥터가 이 세션에 있는지(`creative_list_voices` 같은 도구) 확인. 없으면 "claude.ai 설정 > 커넥터에서 ElevenLabs를 연결(로그인)해 주세요"라고 알리고 멈춘다. ② 목소리 이름(`my_voice.voice_name`)이 없으면 위 "목소리"대로 묻는다.
1. **파싱** → 접수 한 줄: "tts-dub 접수 — 제목 X, 목소리 <이름>, 언어 Z, 목표 T초"
2. **폴더 매칭·언어 탐색**: `python -X utf8 lib/naming.py discover "<제목>" [--lang <언어> ...]`
   - `match.status`가 ask/none이면 후보 3개를 보여 주고 고르게 한다.
   - `problems`(표기 모르는 언어 등)가 있으면 묻는다. 모르는 언어는 영문·한글 표기를 받아 `assets/language_table.json`에 추가.
   - **영어 원고가 없으면** (vibe-translate 2.0 이하로 만든 영상): `Output/<영상>/<영상>_en.srt`와 `Draft/<영상>/07_final_en.srt`가 있으면 팀장이 `python -X utf8 .claude/scripts/tts_script.py english-draft "<영상>"`으로 바로 만든다(작업자 호출 없음). 종료 코드 2(판정 수정과 길이 줄이기가 겹친 블록)면 그 블록 목록을 보여 주고, vibe-translate 플러그인을 2.1.0 이상으로 업데이트한 뒤 `/vibe-translate`에서 "영어 TTS 원고 만들어줘"라고 하면 된다고 안내하고 그 영상의 영어는 건너뛴다.
   - 다른 언어 원고가 없으면 "'다국어 이어서 해줘'(`/multi-language`)를 하면 TTS 원고가 만들어져요"라고 알리고 그 언어는 건너뛴다. 모든 언어에 원고가 없으면 멈춘다.
3. **구간 확정** → **preflight-media** (영상당 1회): 제목, 유튜브 길이. 유튜브 길이가 없으면 먼저 묻는다(전제 3). `preflight "<제목>" --duration <유튜브 길이> --youtube`. 원본이 없으면 "Input\<영상 제목>\ 폴더에 원본 영상(mp4)을 넣어 주세요"라고 전한다. 보여 줄 것: 원본 정밀 길이 표(파일 전체, 영상·오디오 스트림), 전체 초, 인트로·낭독·아웃트로 초, 원본 경로, 유튜브 길이와 원본 차이.
3-T. **원본 톤 분석** → **tone-profiler** mode profile (영상당 1회, 감정은 그 영상 원본의 톤을 따른다): 영상 제목, 영상 job 폴더(regions.json 있는 곳), 한국어 SRT, 언어 job_dir 목록. 원본은 `Input/<영상 제목>/`. 보여 줄 것: 화자 표현 폭과 전체 톤 한 줄, 들뜬·차분한 블록(한국어 원문 앞부분). 원본이 없으면 멈추고 알린다(원본 없이 감정을 추측하지 않음).
4. 언어마다(순차. 단 오디오를 만들지 않는 준비 단계 4-L~5는 4~5개 언어씩 병렬 허용) job_dir = discover의 `job_dir`. 먼저 `python -X utf8 lib/naming.py job-update "<job_dir>" root '{"language":{"folder":"..","en":"..","ko":"..","code":".."},"video":{"title":"..","regions":"<regions.json>"}}'`
4-0. **목소리 확정** → **voice-director**: job_dir, 언어 폴더·코드, 같은 영상의 다른 언어 job_dir, (있으면) 크리에이터가 알려 준 목소리 이름. 후보가 여럿이면 1회 묻고, 계정에서 못 찾으면 "ElevenLabs 계정에 '<이름>' 목소리가 없어요. ElevenLabs의 My Voices에 보이는 이름을 다시 알려 주세요"라고 묻는다.
4-L. **낭독 길이 예측** → **length-forecaster** mode forecast: job_dir, 원고 textonly·timecoded, regions.json, 언어 코드, 모델. 보여 줄 것: 예측 길이 vs 낭독 구간, 채움 비율, 더할 글자 수, 속도 근거·불확실성(첫 생성 전에는 참고값이라 ±10~15%).
   - ok → 4-E. long → 4-E(fitter가 최대 1.2배로 맞춤, 넘으면 크리에이터에게 보고). short → 4-X.
4-X. **원고 보강** → **script-expander** (회차 N=1): slug, 언어, 언어 폴더, job_dir, `<job_dir>/forecast.json`, 원고 timecoded. 보여 줄 것: 목표 vs 늘린 글자(달성률), 대표 예시 3개를 한국어로.
4-V. **보강 검증** → `python -X utf8 .claude/scripts/tts_script.py changed "<06_tts_expanded_r<N>.srt>" "<05_tts_final_timecoded.md>"` → **back-checker** mode tts-expand. 🔁면 그 블록만 script-expander 다음 회차 → 다시 검증, 최대 3회차. 해결 안 되면 그 블록을 한국어로 보여 주고 ① 보강 빼고 원래 문장 쓰기 ② 멈추기를 묻는다.
   - ✅면 팀장이 실행: `python -X utf8 .claude/scripts/tts_script.py build "<06_tts_expanded_r<N>.srt>" --reference "Draft/<slug>/07_final_en.srt" --out "<언어 폴더>/<slug>_<english-name>_tts_expanded.txt" --final-md "<언어 폴더>/_work/06_tts_expanded_timecoded.md"` (일본어·중국어는 `--nospace`). 그다음 length-forecaster를 보강본으로 한 번 더 돌린다.
4-E. **감정 연출** → **emotion-director**: slug, 언어, 언어 폴더, job_dir, 3-T의 톤 브리프 `original_tone_brief.md`·`original_tone.json` 경로(반드시), 원고(보강본이 있으면 그것, 없으면 05 원고). 받은 뒤 팀장이 `python -X utf8 .claude/scripts/tts_script.py tags-check "<tagged>" "<textonly>"`로 다시 확인. 보여 줄 것: 기본 말투, 태그 수·비율, 대표 블록 3개(한국어로 어떤 느낌인지).
5. **스크립트 계량** → **script-auditor**: 스크립트 = 4-E의 태그본, job_dir, 낭독 초(`regions.dub.sec`), 언어 폴더명.
6. **크레딧 승인** (팀장이 직접): 먼저 `account_get_usage`로 남은 크레딧을 보고, 청크마다 `creative_generate_speech`를 `estimate_only: true`로 불러 크레딧을 받는다(무료). 목소리 이름, 모델, 언어, 글자 수, 청크 수, 크레딧을 "크레딧 약 N개 사용(남은 크레딧 M개)"으로 보여 주고 ① 생성하기 ② 멈추기. 남은 크레딧보다 많으면 생성하지 않고 알린다. 배치에서는 "영상 1편의 남은 언어 전체"를 한 번에 승인받아도 된다. 이미 `tts_raw_*`가 있고 요청 해시가 같으면 승인 없이 재사용.
7. **낭독 생성** → **tts-engineer**: job_dir, `approved: yes`, 승인된 청크 번호. 보여 줄 것: "낭독 원본 m:ss(초)".
7-C. **속도 보정 기록** → **length-forecaster** mode calibrate: job_dir (다음 예측이 내 목소리 기준으로 정확해짐).
8. **길이 정합·구간 합성** → **duration-fitter**: job_dir, regions.json, tts_raw 목록. 보여 줄 것: "쉼 N곳에 X초 배분 → 낭독 Y초", "인트로 a + 낭독 b + 아웃트로 c = d초".
8-T. **원본 톤 비교** → **tone-profiler** mode verify. audio-qc와 같은 메시지에서 함께 불러도 된다. 보여 줄 것: 원본 대비 더빙 표현 폭, "원본보다 밋밋함/과장됨". 참고용(판정 아님).
9. **검수** → **audio-qc**: job_dir, 파일명(discover의 `lang.file`), 언어의 첫 실행이면 `--repro`. AC-15(디지털 무음)이 fail이면 절대 전달하지 않는다. fail이면 담당만 다시(최대 2회), 그래도 fail이면 보고하고 그 언어는 건너뛴다.
10. **전달** → **delivery-manager**: job_dir, discover의 `audio_path`.
11. 언어마다 완료 보고: 체크리스트 pass/fail + "한국어 언어명 / English name / 파일명" + 사람 청취 확인 목록.

채팅에는 단계마다 한두 줄만. 상세 로그는 job_dir의 json에 있다.

## 배치 모드 (`/tts-dub`만)
1. `python -X utf8 lib/naming.py pending` → 미처리 영상 목록(생성 시각 오름차순).
2. 표로 보여 주고 1회 확인. 영상마다 유튜브 길이를 한 번에 묻는다. 크레딧 승인은 따로 받는다.
3. 여러 언어를 만들 때는 먼저 남은 크레딧을 확인하고, 잔액을 넘기 전에 멈춘다. 남은 언어는 다음 크레딧 충전 뒤 "tts-dub 이어서 해줘"로 이어 간다.
4. 영상 하나의 언어를 모두 끝낸 뒤 다음 영상. 한 편이 실패해도 사유를 남기고 다음 편으로. 크레딧 부족만 즉시 중단.
5. 끝나면 `python -X utf8 lib/build_report.py summary`.
6. 재개: 다시 실행하면 `.wav`가 있는 언어는 건너뛰고, 이미 만든 낭독 원본은 재사용한다(중복 과금 없음).

## 오류 처리
| 상황 | 대응 |
|---|---|
| ElevenLabs 커넥터 없음 | 연결 안내 후 멈춤 |
| 목소리 이름 없음 | 이름 묻기 |
| 이름을 계정에서 못 찾음 | 이름 다시 묻기, 프리셋으로 대체 금지 |
| 유튜브 길이 없음 | 전제 3 질문 |
| 작업 폴더에 vibe-translate 결과 없음 | `/vibe-translate` 안내 후 멈춤 |
| 원본 영상 없음 | "Input\<영상 제목>\에 원본 영상을 넣어 주세요" 후 그 영상만 중단 |
| 낭독이 구간보다 20% 넘게 김 | 문장을 줄이지 않음. 보고(영상 길이 확인 또는 번역 단계로 되돌리기) |
| QC fail | 해당 항목만 재실행, 2회 실패 시 보고 |
| 크레딧 부족 | 큐 정지, 남은 언어 목록 보고 |
| "다시 만들어줘"인데 .wav가 이미 있음 | 지우지 말고 묻기: ① 기존 파일을 `_이전본`으로 이름 바꿔 두고 새로 만들기 ② 그만두기 |

## 파일
- `lib/naming.py` 매칭·길이·경로·job.json / `lib/fit_duration.py` preflight·audit·fit / `lib/speech_rate.py` 길이 예측 / `lib/prosody_compare.py` 원본 톤 / `lib/verify_audio.py` QC / `lib/build_report.py` 전달·요약 / `lib/tests/`
- `assets/voice_registry.json` 내 목소리, `config.json` 설정, `video_sources.json` 원본 등록표, `language_table.json` 언어 표기, `speech_rate.json` 속도 보정표
- `jobs/<영상 슬러그>_<해시8>/regions.json`, `jobs/.../<언어코드>/` script.txt, script_audit.json, chunk_n.txt, tts_raw_n.*, tts_requests.json, fit_plan.json, output.wav, qc_report.json, delivery.json, job.json
