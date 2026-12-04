# 다국어 제목·설명 만들기 (다국어 자막을 끝낸 영상)

> CLAUDE.md §10에서 옮긴 문서야 (내용은 그대로). `/multi-language` 6단계와 "언어마다 제목·설명 만들어줘" 요청에서 이 문서를 따라.


크리에이터가 "언어마다 제목·설명 만들어줘"처럼 요청하면 이 순서대로 해. 다국어 작업자(localizer, back-checker)와 규칙은 `multi-language-reference/`(`working-principles.md`, `language-config.md`)를 따르고, 두 작업자는 Agent 도구에 `model: "opus"`를 넘겨 호출해.

1. **대상 언어:** `multi-language-reference/language-config.md`의 번역 대상 언어만 만들어. "뺀 언어"는 만들지 않아.
2. **원문:** `Output/<영상제목>/<영상제목>_제목설명.md`를 반드시 참고해. 영어 제목·설명(English Title, English Description)이 번역 기준이고, 한국어 제목·설명은 의도 확인용이야. 용어와 결정은 `multi-language result/<영상제목>/_context/context-pack.md`를 따라.
3. **제목 규칙:**
   - 영어 제목의 핵심 문장만 옮겨. 괄호 ( ), 【 】, ｜ 뒤에 붙는 덧붙임은 넣지 않아. (예: "처음 혼자 떠난 여행 (전혀 예상하지 못함)"이 아니라 "처음 혼자 떠난 여행"까지만)
   - 100자 이하, 핵심 말은 앞 60자 안. 그 언어 유튜브에서 자연스러운 제목으로 초월번역하고, 영어보다 과장하거나 낚시하지 않아.
4. **설명 규칙:**
   - 영어 설명과 같은 구조로 써: 첫 두 줄 요약, 이야기 문단, 챕터, 해시태그.
   - 챕터 시간은 영어와 똑같이 두고 챕터 이름만 옮겨.
   - 해시태그는 그 언어에서 실제로 쓰는 것 3~5개로 바꿔.
5. **진행 순서:**
   1. localizer가 언어 4~5개씩 묶어서 `<언어 폴더>/_work/04_title_description.md`를 써 (Title, Description, Notes).
   2. back-checker가 원문을 보기 전에 먼저 영어·한국어로 역번역하고, 그다음 원문과 대조해 판정해 → `_work/04_title_description_backcheck_r<N>.md`.
   3. 🔁면 localizer가 지적받은 문장만 고쳐 `_work/04_title_description_r<N>.md`로 저장하고, back-checker가 다시 판정해. 최대 3회차.
   4. ✅면 팀장이 Title과 Description만 그대로 뽑아 `<언어 폴더>/<영상제목>_<english-name-lowercase-hyphens>_title-description.md`로 저장해. 글자를 새로 쓰지 않아. 프랑스어는 문장부호 앞 줄바꿈 없는 공백(U+00A0)만 스크립트로 넣어.
6. **번역 지시에 미리 넣을 주의점:**
   - 원문에 없는 성적 뉘앙스가 생기지 않게 해. 특히 "같이 잤다·침대를 함께 썼다"처럼 여러 언어에서 성관계를 돌려 말하는 표현이 되는 말을 조심해.
   - 원문의 대비와 감정 세기를 유지해.
7. **크리에이터에게 보여줄 것:** 언어별 제목, 고친 곳(한국어 재번역 포함), 원어민 확인을 권하는 곳, 법적으로 민감한 나라의 언어. 올릴지는 크리에이터가 정해.
8. **업로드 방지:** 번역 대상에서 뺀 언어의 최종 파일에는 이름 끝에 `_do_not_upload`를 붙여 (`language-config.md` 참고).
9. **업로드용 폴더 (YouTube 스튜디오 순서):**
   - 자막과 제목·설명이 모두 끝나면 `python3 .claude/scripts/youtube_upload_order.py <영상제목>`을 실행해.
   - 결과는 `multi-language result/<영상제목>/_youtube-upload/<순서>_<YouTube 표시 이름>/` 폴더야. 폴더마다 최종 SRT와 제목·설명 파일이 들어가.
   - 순서는 `language-config.md`의 "YouTube 스튜디오 업로드 순서" 표를 따라. 원래 언어 폴더는 그대로 두고 복사만 해.
   - 언어를 넣거나 빼면 그 표도 함께 고쳐.
   - 끝나면 크리에이터에게 폴더 위치와 빠진 파일을 알려줘.

