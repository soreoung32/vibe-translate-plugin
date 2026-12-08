Whisper 로컬 전사 키트 (Windows, CPU용)

[처음 한 번]
1. 파이썬 3.9 이상이 없으면 https://www.python.org/downloads/ 에서 설치
   (설치 화면에서 "Add python.exe to PATH" 반드시 체크)
2. setup.bat 더블클릭 -> 가상환경 + faster-whisper + medium 모델(약 1.5GB) 설치

[사용법]
- 음성/영상 파일을 transcribe.bat 위로 끌어다 놓기 (여러 개 가능)
- 원본 파일과 같은 폴더에 .txt(텍스트), .srt(자막) 생성
- Vibe Translate 번역에는 .srt 파일을 쓰세요 (.txt에는 시간이 없어요)

[옵션 - 명령 프롬프트에서]
  venv\Scripts\python.exe transcribe.py 파일.mp3 --model small --language en
  --model    tiny / base / small / medium(기본) / large-v3
  --language ko(기본) / en / zh / auto(자동 감지)

[문제가 생기면]
- 전사 중 av 관련 오류가 나면 fix.bat 더블클릭 후 다시 시도
- "Windows의 PC 보호" 창이 뜨면 [추가 정보] -> [실행]

[참고]
- GPU가 없어서 CPU로 돌아가므로 medium 기준 대략 오디오 길이와 비슷하거나 더 걸릴 수 있음
- 더 빠르게: --model small, 더 정확하게: --model large-v3 (느리고 약 3GB)
- ffmpeg 별도 설치 불필요
