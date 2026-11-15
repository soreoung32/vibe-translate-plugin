"""YouTube 스튜디오 업로드 순서대로 업로드용 폴더를 만든다 (원본 언어 폴더는 건드리지 않음, 복사만 함).

사용법: python3 .claude/scripts/youtube_upload_order.py <slug>
- 순서표: multi-language-reference/language-config.md 의 "YouTube 스튜디오 업로드 순서" 표
- 결과: multi-language result/<slug>/_youtube-upload/<순서>_<YouTube 표시 이름>/ 에
  최종 자막 SRT(가장 최근 것, _do_not_upload 제외)와 제목·설명 파일을 그대로 복사
- 복사 뒤 SHA-256으로 원본과 같은지 확인한다. 이미 있는 _youtube-upload 폴더는 새로 만든다.
"""
import hashlib, os, re, shutil, sys

slug = sys.argv[1]
cfg = open('multi-language-reference/language-config.md', encoding='utf-8').read()
sec = cfg.split('## YouTube 스튜디오 업로드 순서', 1)[1].split('\n## ', 1)[0]
rows = re.findall(r'^\| (\d{2}) \| ([^|]+?) \| ([^|]+?) \|$', sec, re.M)
assert rows, 'order table not found'
base = os.path.join('multi-language result', slug)
out = os.path.join(base, '_youtube-upload')
if os.path.isdir(out):
    shutil.rmtree(out)
os.makedirs(out)

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

missing = []
for num, yt, folder in rows:
    src = os.path.join(base, folder)
    if not os.path.isdir(src):
        missing.append(f'{num} {yt}: 언어 폴더 없음'); continue
    files = os.listdir(src)
    srts = sorted(f for f in files if f.startswith(slug + '_') and f.endswith('.srt') and 'do_not_upload' not in f)
    tds = [f for f in files if f.endswith('_title-description.md')]
    dst = os.path.join(out, f'{num}_{yt}')
    os.makedirs(dst)
    picked = ([srts[-1]] if srts else []) + tds
    if not srts: missing.append(f'{num} {yt}: 최종 SRT 없음')
    if not tds: missing.append(f'{num} {yt}: 제목·설명 없음')
    for f in picked:
        shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
        assert sha(os.path.join(src, f)) == sha(os.path.join(dst, f)), f
    print(f'{num}_{yt}: {len(picked)}개')
print('폴더', len(rows), '개 생성. 빠진 것:', missing or '없음')
