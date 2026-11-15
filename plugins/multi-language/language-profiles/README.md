# language-profiles (언어별 프로필)

언어마다 파일 1개입니다. 한 번 만들면 모든 영상에서 재사용합니다 (영상·채널과 무관).

- 파일명: `<영어이름-소문자-하이픈> (<한국어명>).md`  예: `spanish (스페인어).md`, `traditional-chinese (중국어 번체).md`
- 작성: linguist 에이전트가 언어당 1번 작성합니다.
- 읽기: localizer, language-specialist, back-checker, 길이·형식 검사 스크립트가 읽습니다.
- 이미 있는 파일은 덮어쓰지 않습니다. 사람이 검수를 끝낸 파일(`native_reviewed: true`)은 `.proposed.md`로만 제안합니다.
- 언어 이름은 항상 "English (한국어)" 형식으로 씁니다.
