# Vibe Translate (플러그인 하나에 스킬 4개)

한 번 설치하면 아래 네 스킬과 작업자 24명이 함께 들어와요.

| 스킬 | 하는 일 |
|---|---|
| `/vibe-translate` | 한국어 대본 → 영어 자막, 한·영 이중자막, 한·영 제목·설명 (작업자 8명) |
| `/multi-language` | 확정한 영어 자막 → 42개 언어 중 고른 언어의 자막·제목·설명·TTS 원고, 유튜브 업로드 순서 폴더 (작업자 5명) |
| `/tts-dub` | ElevenLabs로 복제한 내 목소리로, 유튜브 영상 길이와 정확히 같은 언어별 더빙 WAV (작업자 12명, ElevenLabs 필요) |
| `/vibe-shorts` | 확정한 이중자막·다국어 자막을 그대로 써서, 얼굴을 찾아 9:16으로 자른 세로 쇼츠(기본 영어 위·한국어 아래 고정 자막, "독일어, 스페인어랑 한국어로"처럼 언어 조합도 가능). 70점 이상 구간 전부, 너무 오래 걸리면 기준 점수를 올림 (FFmpeg·OpenCV 필요, 처음 실행할 때 설치를 도와줘요) |

설치: 채팅창에 `/plugins` → Marketplaces 탭에서 `soreoung32/vibe-translate-plugin` 추가 → Plugins 탭에서 **Vibe Translate** 하나만 Install.

목록에는 `/vibe-translate:multi-language`처럼 보일 수 있어요. 같은 명령이에요. "번역해줘", "다국어로 번역해줘", "더빙 오디오 만들어줘"처럼 말로 해도 실행돼요.

자세한 사용법은 저장소 첫 화면의 README를 보세요. 라이선스: 개인 학습·사용 목적만 허용, 재배포·공유·판매 금지 ([LICENSE](../../LICENSE)).
