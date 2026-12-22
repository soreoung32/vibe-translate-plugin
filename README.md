# Vibe Translate (AI 바이브 번역)

한국어 유튜브 영상의 대본을 **영어 자막 · 한·영 이중자막 · 제목·설명**으로, 원하면 **최대 42개 언어 자막**, **내 목소리 다국어 더빙 오디오**, **이중자막 세로 쇼츠**까지 만들어 주는 Claude Code 플러그인이에요.
일반 번역기처럼 문장을 한 번에 옮기지 않고, 의도 파악 → 번역 → 검수 → 글자수 → 역번역 → 최종 판정을 서브에이전트가 단계별로 나눠 맡아요. 중간에 필요한 확인은 채팅창에서 **한국어로, 클릭해서** 고르면 돼요.

**플러그인 하나(vibe-translate)만 설치하면 아래 스킬 4개가 모두 들어와요.**

| 스킬 | 하는 일 |
|---|---|
| **/vibe-translate** | 한→영 자막 팀 (작업자 8명): 영어 자막, 이중자막, 제목·설명 |
| **/multi-language** | 영어 → 다국어 팀 (작업자 5명): 42개 언어 자막, 언어별 제목·설명, 더빙용 TTS 원고, 유튜브 업로드 순서 폴더 |
| **/tts-dub** | 더빙 오디오 팀 (작업자 12명): ElevenLabs로 복제한 **내 목소리**로, 영상 길이와 정확히 같은 언어별 WAV (ElevenLabs 필요) |
| **/vibe-shorts** | 확정한 자막을 **문구 그대로** 써서 세로 쇼츠(1080x1920): 얼굴을 찾아 9:16으로 자르고, 두 언어 고정 자막(기본 영어 위·한국어 아래, /multi-language로 확정한 언어끼리도 조합 가능 예: 프랑스어+영어). 70점 이상 구간을 점수·이유와 함께 보여 주고 전부 만들어요 |

## 준비물

- Claude 구독 (Pro 이상, Claude Code 사용 가능)
- VS Code + Claude Code 확장
- Python 3 (없으면 처음 실행할 때 설치를 도와줘요)
- 영상마다 파일 4개
  - **대본 1개**: 이미 올린 영상은 유튜브 "더보기" → "스크립트 표시"를 시간째 복사해 `.txt`로 저장 / 올리기 전(Windows)은 [Whisper 키트](whisper-kit.zip)로 `.srt` 만들기 / CapCut 오디오 추출 → Vrew `.srt`
  - **Gemini Notebook 파일 3개**: 용어집(`_glossary`), 톤 분석(`_tone-analysis`), 키워드(`_keyword`). 처음 실행하면 작업 폴더에 생기는 `Gemini 프롬프트/`의 `_EN` 프롬프트를 쓰세요.
- (tts-dub을 쓸 때만) ElevenLabs 유료 요금제 + **Professional Voice Cloning으로 만든 내 목소리** + claude.ai 설정 → 커넥터에서 ElevenLabs 연결, 영상마다 원본 영상 파일(mp4)과 유튜브에 올라간 영상 길이. ffmpeg도 필요해요(없으면 처음 실행할 때 설치를 도와줘요).
- (vibe-shorts를 쓸 때만) 원본 영상 파일(mp4 등)과 FFmpeg·OpenCV. 둘 다 없으면 처음 실행할 때 클릭 한 번으로 설치를 도와줘요(Ubuntu·Node 등 다른 설치는 필요 없어요). 영상은 내 컴퓨터 안에서만 처리되고 어디에도 업로드되지 않아요.

## 설치 (한 번만)

1. VS Code에서 번역 작업에 쓸 **빈 폴더**를 열어요. ([파일] → [폴더 열기], "작성자를 신뢰합니까?" → 예)
2. Claude Code 채팅창에 **`/plugins`** 를 입력해 **Manage plugins** 창을 열어요. (`/plugin`이 아니라 끝에 **s**)
3. **Marketplaces** 탭에서 아래 주소를 추가해요.

```
soreoung32/vibe-translate-plugin
```

4. **Plugins** 탭에서 **Vibe Translate** → Install. **이것 하나만 설치하면** /multi-language, /tts-dub과 작업자 24명이 함께 들어와요.
5. VS Code 창을 닫았다가 다시 열어요.
6. 채팅창에 **"처음이에요"** → 작업 폴더(Input, Output, 용어집, Gemini 프롬프트, Whisper 키트)를 만들고 사용법을 안내해요.

<details>
<summary>Manage plugins 창이 안 열리면 (터미널로 설치, Windows, git 필요)</summary>

VS Code [터미널] → [새 터미널]에서:

```
$c = (Get-ChildItem "$env:USERPROFILE\.vscode\extensions\anthropic.claude-code-*\resources\native-binary\claude.exe" | Select-Object -Last 1).FullName
& $c plugin marketplace add soreoung32/vibe-translate-plugin
& $c plugin install vibe-translate@vibe-translate-market
```

설치가 끝나면 Claude Code 채팅창을 새로 열어요.
</details>

> 예전에 **Multi-language**나 **TTS Dub**을 따로 설치했다면 `/plugins` → Plugins 탭에서 그 둘은 Uninstall 하세요. 이제 Vibe Translate 하나에 들어 있어요.

## 사용법

1. 파일 4개를 채팅창에 끌어다 놓고 **"번역해줘"** (또는 `Input/<영상제목>/`에 넣고 `/vibe-translate`)
2. 중간 질문은 클릭해서 고르기 (말로 설명하고 싶으면 "기타")
3. 끝나면 `Output/<영상제목>/`에 4개 파일: `_en.srt`(영어 자막), `_이중자막.srt`(한국어 위·영어 아래), `_제목설명.md`, `_리포트.md`
4. 다른 언어: **"다국어로 번역해줘"** 또는 `/multi-language` → 전체 42개 / 추천 9개 / 직접 입력 중 선택 → `multi-language result/<영상제목>/_youtube-upload/`에 유튜브 스튜디오 순서로 정리
5. 더빙 오디오: 원본 영상(mp4)을 `Input/<영상제목>/`에 넣고 **"더빙 오디오 만들어줘"** 또는 `/tts-dub 영상 제목: <영상제목>, 영상 길이: <유튜브에 보이는 길이>`
   - 처음 한 번 "내가 ElevenLabs에서 내 목소리를 My voice라는 이름으로 복제했어"처럼 목소리 이름을 알려 주면 다음부터 묻지 않아요.
   - 만들기 전에 크레딧을 숫자로 보여 주고 승인을 받아요. 결과는 `Audio files/<영상제목>/<언어>/`(예: `English영어.wav`) → 유튜브 스튜디오 "오디오 트랙"에 올리기
6. 쇼츠: 원본 영상을 `Input/<영상제목>/`에 넣고(채팅창에 올릴 필요 없어요) **`/vibe-shorts <영상제목>`**
   - `Output/<영상제목>/_이중자막.srt`를 그대로 써요. 자막이 없거나 영상과 시간이 안 맞으면 멈추고 알려 줘요.
   - 70점 이상 구간을 점수·이유와 함께 보여 준 뒤 전부 만들어요. 너무 많아 30분이 넘을 것 같으면 기준 점수를 올리고, 뺀 구간을 알려 줘요("나머지도 만들어"로 추가).
   - 이 컴퓨터에서 처음이면 1개를 먼저 만들어 확인받고 나머지를 만들어요. 결과는 `Shorts/<영상제목>/`.
   - 다른 언어 조합: **`/vibe-shorts <영상제목> 프랑스어, 일본어랑 영어로`** → 프랑스어+영어, 일본어+영어 두 벌. `/multi-language`로 그 언어를 먼저 확정해야 해요(확정 안 됐거나 시간이 다르면 멈추고 알려 줘요). 결과는 `Shorts/<영상제목>/프랑스어+영어/`처럼 조합별 폴더.

> 슬래시 명령이 목록에 `/vibe-translate:vibe-translate`, `/vibe-translate:multi-language`, `/vibe-translate:tts-dub`처럼 보일 수 있어요. 같은 명령이에요. "번역해줘", "다국어로 번역해줘"처럼 말로 해도 실행돼요.

자주 쓰는 말: "가로 통째로 넣어줘"(쇼츠를 자르지 않고 가로 화면 그대로) · "이어서 해줘"(멈춘 단계부터) · "전부 번역해줘"(Input의 영상 전부) · "블록 5 이렇게 바꿔줘" · "정밀 모드로 번역해줘"(다른 AI로 교차 역번역) · "Whisper 키트 설치해줘"

## 작업자

**/vibe-translate** (한→영): intent-reader 의도 파악가 → translator 번역가(1차 중립 · 2차 톤) → reviewer 검수자(9가지 기준) → line-tailor 글자수 편집자(초당 17자 · 블록당 84자) → back-translator 역번역가(원문 없이 영→한) → vibe-translator 바이브번역가(의도 대조 판정, 최대 3회) → dual-sub-designer 이중자막 배치 + title-maker 제목·설명 작가

**/multi-language** (영→다국어): context-builder(영상당 1번) → linguist(언어당 1번, 42개 기본 프로필 포함) → localizer(영상×언어) → language-specialist(질문에 대신 답) → back-checker(먼저 역번역 후 대조, 모두 통과해야 저장, 최대 3회) → 자막이 통과하면 TTS 원고(줄이지 않은 전체 번역)

**/tts-dub** (더빙 오디오): preflight-media(유튜브 길이로 인트로·낭독·아웃트로 구간 확정) → tone-profiler(원본 영상에서 내 말투 재기) → length-forecaster(1.0배로 읽으면 몇 초인지 미리 예측) → script-expander + back-checker(짧으면 확정 영어 초안의 말로 원고 보강, 검증) → emotion-director(원본 톤대로 감정 태그) → script-auditor → voice-director(내 복제 목소리 찾기) → 크레딧 승인 → tts-engineer(ElevenLabs 낭독) → duration-fitter(샘플 단위 길이 맞춤) → audio-qc(15개 항목 자동 검사) → delivery-manager

## 업데이트

`/plugins` → **Marketplaces** 탭 → vibe-translate-market 새로고침. 작업 폴더의 Input·Output·용어집·`CLAUDE.md`(채널 정보)는 그대로 남고, 스크립트와 참고 문서만 새 버전으로 바뀌어요.

## 알아 둘 점

- 번역은 내 Claude 구독 사용량 안에서 돌아가요. 영상이 길거나 언어가 많으면 한도에 걸려 멈출 수 있어요. 한도가 풀린 뒤 "이어서 해줘".
- multi-language 작업자는 Opus 모델을 써서 사용량이 많아요. 언어 수를 나눠서 돌리는 걸 권해요.
- tts-dub의 음성 생성은 내 ElevenLabs 크레딧을 써요(대략 원고 1글자 = 1크레딧, 10분 영상 1개 언어에 약 9,000). 남은 크레딧을 넘기 전에 멈추고, 다음 충전 뒤 "tts-dub 이어서 해줘"로 이어 가요. 본인 목소리만 복제하세요.
- 원본 파일은 고치거나 지우지 않아요. 작업 폴더 `Input/`에 복사해서 써요.

## 라이선스

개인 학습·사용 목적으로만 사용할 수 있고, 재배포·공유·판매·상업적 이용은 금지돼요. 자세한 내용은 [LICENSE](LICENSE)를 확인하세요.

허락 없는 복제·배포·전송·변경 시 관련 법령에 따라 처벌받을 수 있습니다. 또한, 파일 별로 개인 식별 워터마크가 있어 무단 복제 시 추적이 가능합니다.

Unauthorized copying, distribution, transmission, or modification may be subject to penalties under applicable laws. In addition, each file carries a personal identification watermark, so unauthorized copies can be traced.
