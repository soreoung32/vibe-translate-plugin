"""TTS 원고(타임코드 없는 txt) 만들기·검사 (Python 표준 라이브러리만 사용).

/multi-language의 TTS 원고 단계에서 쓴다. 자막과 달리 TTS 원고는 글자 수를 줄이지 않은
전체 번역이고, 타임코드·블록 번호 없이 한 블록 = 한 줄로 저장한다.

사용법
  english <slug>
      컨텍스트 팩 blocks.json의 SOURCE_EN(04_revised + 최종 판정 수정, 줄이기 전)으로
      영어 TTS 원고를 만든다.
      → multi-language result/<slug>/English (영어)/<slug>_english_tts.txt
      → multi-language result/<slug>/English (영어)/_work/05_tts_final_timecoded.md  (타임코드 있는 사본, SRT 블록 형식)
      → multi-language result/<slug>/English (영어)/_work/05_tts_final_textonly.md   (텍스트만, 한 블록 = 한 줄)

  english-draft <slug> [--override <json>] [--dry-run]
      /vibe-translate ✅ 직후용. 컨텍스트 팩 없이 Draft/<slug>/의 04_revised·04_fitted·07_final_en으로
      같은 SOURCE_EN을 만들어 위 english와 같은 3개 파일을 쓴다. 판정 수정과 줄이기가 겹친 블록은
      종료 코드 2로 목록을 보여 주고, --override {"블록번호": "줄이지 않은 문장"}을 받아야 만든다.
      --dry-run: 쓰지 않고 이미 있는 파일과 같은지만 비교.

  changed <tts.srt> <subtitle.srt>
      TTS 번역 SRT에서 검증된 자막 SRT와 글이 다른 블록 번호를 출력한다
      (줄바꿈·공백 차이는 무시). back-checker는 이 블록만 다시 검증한다.

  build <verified tts.srt> --reference <Draft/<slug>/07_final_en.srt> --out <txt>
        --final-md <_work/05_tts_final_timecoded.md> [--nospace]
      역검증(✅)을 통과한 TTS SRT를 검사(블록 수·번호·타임코드가 FINAL_EN과 같은지, 빈 블록 없음)한 뒤
      타임코드 없는 txt(한 블록 = 한 줄, 빈 줄 없음), 같은 내용의 _textonly.md, 타임코드 있는 _timecoded.md(바이트 그대로 복사)를 만든다.
      --nospace: 한 블록 안의 여러 줄을 띄어쓰기 없이 잇는다 (일본어·중국어).

  tags-check <tagged.txt> <plain textonly>
      감정 태그본(<slug>_<언어>_tts_tagged.txt)이 원고 글자를 하나도 바꾸지 않았는지 검사한다
      (줄 수 같음, 줄마다 [태그]를 지운 글 = 원고, 태그는 영어 소문자). 실패는 종료 코드 2.

  mirror [<slug>]
      이미 만든 TTS 원고(<언어 폴더>/<slug>_<언어>_tts.txt, 감정 태그본 _tts_tagged.txt)를 전부 'Text for TTS/<언어 폴더>/'로 복사한다.
      english·english-draft·build도 새 원고를 만들 때 같은 곳에 자동으로 복사한다.

이미 있는 파일은 덮어쓰지 않는다 (종료 코드 3). 검사 실패는 종료 코드 2.
"""
import argparse, hashlib, json, os, re, shutil, sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

TC = re.compile(r'^\s*(\d{2}:\d{2}:\d{2}[,.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,.]\d{3})')


def read_srt(path):
    text = open(path, encoding='utf-8-sig').read().replace('\r\n', '\n').replace('\r', '\n')
    blocks = []
    for chunk in re.split(r'\n\s*\n', text.strip()):
        lines = chunk.split('\n')
        if len(lines) < 2 or not lines[0].strip().isdigit():
            raise SystemExit(f'SRT 형식 오류 ({path}): {chunk[:60]!r}')
        m = TC.match(lines[1])
        if not m:
            raise SystemExit(f'타임코드 형식 오류 ({path}) 블록 {lines[0].strip()}')
        blocks.append({'id': int(lines[0]), 'start': m.group(1).replace('.', ','),
                       'end': m.group(2).replace('.', ','),
                       'lines': [l.strip() for l in lines[2:] if l.strip()]})
    return blocks


def joined(b, nospace=False):
    return ('' if nospace else ' ').join(b['lines']).strip()


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def refuse_existing(*paths):
    for p in paths:
        if p and os.path.exists(p):
            print(f'이미 있음, 덮어쓰지 않음: {p}', file=sys.stderr)
            sys.exit(3)


def check_structure(blocks, ref):
    errs = []
    if len(blocks) != len(ref):
        errs.append(f'블록 수 다름: {len(blocks)} vs FINAL_EN {len(ref)}')
    for a, b in zip(blocks, ref):
        if a['id'] != b['id']:
            errs.append(f'블록 번호 다름: {a["id"]} vs {b["id"]}')
        elif (a['start'], a['end']) != (b['start'], b['end']):
            errs.append(f'블록 {a["id"]} 타임코드 다름')
        if not a['lines']:
            errs.append(f'블록 {a["id"]} 비어 있음')
    return errs


def write_txt(path, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MIRROR = os.path.join(ROOT, 'Text for TTS')


def mirror_copy(out):
    """TTS 원고 txt를 'Text for TTS/<언어 폴더>/'에도 복사한다 (찾기 쉽게, 원본은 그대로).
    여기는 사본만 두는 곳이라, 같은 내용이면 건너뛰고 원본이 바뀌었으면 사본을 원본에 맞춰 바꾼다."""
    lang = os.path.basename(os.path.dirname(os.path.abspath(out)))
    dst = os.path.join(MIRROR, lang, os.path.basename(out))
    state = 'copied'
    if os.path.exists(dst):
        if sha(dst) == sha(out):
            return 'same', dst
        state = 'updated'
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(out, dst)
    if sha(dst) != sha(out):
        os.remove(dst)
        print(f'Text for TTS 복사본 체크섬 불일치: {dst}', file=sys.stderr)
        return 'error', dst
    return state, dst


TAG = re.compile(r'\[([^\[\]]+)\]')


def strip_tags(s):
    return norm(TAG.sub(' ', s))


def cmd_tags_check(a):
    """감정 태그본이 원고 글자를 하나도 바꾸지 않았는지 검사한다 (tts-dub emotion-director 결과용).
    줄 수가 같고, 줄마다 [태그]를 지운 글이 원고 줄과 같아야 한다(공백 차이만 허용).
    태그는 영어 소문자·공백·쉼표만(ElevenLabs v3/v4 오디오 태그 형식)."""
    tagged = open(a.tagged, encoding='utf-8-sig').read().replace('\r\n', '\n').strip('\n').split('\n')
    plain = open(a.plain, encoding='utf-8-sig').read().replace('\r\n', '\n').strip('\n').split('\n')
    errs = []
    if len(tagged) != len(plain):
        errs.append(f'줄 수 다름: 태그본 {len(tagged)} vs 원고 {len(plain)}')
    tags, lines_with = [], 0
    for i, (t, p) in enumerate(zip(tagged, plain), 1):
        if strip_tags(t) != norm(p) and strip_tags(t).replace(' ', '') != norm(p).replace(' ', ''):
            errs.append(f'{i}번째 줄 글자가 다름:\n    원고: {norm(p)[:80]}\n    태그본(태그 뺌): {strip_tags(t)[:80]}')
        found = TAG.findall(t)
        if found:
            lines_with += 1
        for g in found:
            tags.append(g.strip())
            if not re.fullmatch(r"[a-z][a-z ,']*", g.strip()):
                errs.append(f'{i}번째 줄 태그 형식 오류 [{g}] (영어 소문자 단어만)')
    if errs:
        print('검사 실패:\n- ' + '\n- '.join(errs), file=sys.stderr)
        sys.exit(2)
    counts = {}
    for g in tags:
        counts[g] = counts.get(g, 0) + 1
    top = ', '.join(f'[{k}] {v}' for k, v in sorted(counts.items(), key=lambda kv: -kv[1])[:12])
    print(f'통과: {len(plain)}줄, 태그 {len(tags)}개(태그 있는 줄 {lines_with}개), 원고 글자 변경 없음')
    print(f'많이 쓴 태그: {top}')


def cmd_mirror(a):
    base = os.path.join(ROOT, 'multi-language result')
    stats = {}
    for slug in sorted(os.listdir(base)):
        if a.slug and slug != a.slug:
            continue
        sdir = os.path.join(base, slug)
        if not os.path.isdir(sdir):
            continue
        for lang in sorted(os.listdir(sdir)):
            ldir = os.path.join(sdir, lang)
            if lang.startswith('_') or not os.path.isdir(ldir):
                continue
            for fn in sorted(os.listdir(ldir)):
                if fn.endswith(('_tts.txt', '_tts_tagged.txt', '_tts_expanded.txt')):
                    st, dst = mirror_copy(os.path.join(ldir, fn))
                    stats[st] = stats.get(st, 0) + 1
    print(f'Text for TTS: {MIRROR}')
    print('결과: ' + ', '.join(f'{k} {v}' for k, v in sorted(stats.items())))
    if stats.get('error'):
        sys.exit(2)


def textonly_path(final_md):
    if not final_md.endswith('_timecoded.md'):
        print('--final-md 이름은 ..._timecoded.md 여야 함', file=sys.stderr)
        sys.exit(2)
    return final_md[:-len('_timecoded.md')] + '_textonly.md'


def cmd_english(a):
    base = os.path.join('multi-language result', a.slug)
    pack = os.path.join(base, '_context', 'blocks.json')
    ref_path = os.path.join('Draft', a.slug, '07_final_en.srt')
    folder = os.path.join(base, 'English (영어)')
    out = os.path.join(folder, f'{a.slug}_english_tts.txt')
    final_md = os.path.join(folder, '_work', '05_tts_final_timecoded.md')
    text_md = textonly_path(final_md)
    refuse_existing(out, final_md, text_md)
    data = json.load(open(pack, encoding='utf-8'))
    blocks = [{'id': int(b['id']), 'start': b['start'], 'end': b['end'],
               'lines': [norm(b.get('en_source') or '')] if norm(b.get('en_source') or '') else []}
              for b in data['blocks']]
    errs = check_structure(blocks, read_srt(ref_path))
    if errs:
        print('검사 실패:\n- ' + '\n- '.join(errs), file=sys.stderr)
        sys.exit(2)
    os.makedirs(os.path.dirname(final_md), exist_ok=True)
    with open(final_md, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n\n'.join(f'{b["id"]}\n{b["start"]} --> {b["end"]}\n{b["lines"][0]}' for b in blocks) + '\n')
    write_txt(out, [b['lines'][0] for b in blocks])
    write_txt(text_md, [b['lines'][0] for b in blocks])
    origins = {}
    for b in data['blocks']:
        origins[b.get('source_origin', '?')] = origins.get(b.get('source_origin', '?'), 0) + 1
    print(f'영어 TTS 원고: {out}')
    print(f'Text for TTS 사본: {mirror_copy(out)[1]}')
    print(f'블록 {len(blocks)}개, 글자 수 {sum(len(b["lines"][0]) for b in blocks)}, SOURCE_EN 출처 {origins}')
    print(f'타임코드 있는 사본: {final_md}')
    print(f'텍스트만 있는 사본: {text_md}')


def cmd_english_draft(a):
    """컨텍스트 팩 없이 Draft 파일만으로 SOURCE_EN을 다시 만든다 (/vibe-translate ✅ 직후용).
    블록마다: 최종 판정이 영어를 안 바꿨으면(07_final_en == 04_fitted) 04_revised,
    바꿨고 그 블록이 줄이기 전과 같았으면(04_fitted == 04_revised) 07_final_en,
    바꿨는데 줄이기도 했던 블록은 --override JSON({"블록번호": "문장"})이 있어야 한다."""
    d = os.path.join('Draft', a.slug)
    R = read_srt(os.path.join(d, '04_revised.srt'))
    F = read_srt(os.path.join(d, '04_fitted.srt'))
    Z = read_srt(os.path.join(d, '07_final_en.srt'))
    errs = check_structure(R, Z) + check_structure(F, Z)
    if errs:
        print('검사 실패:\n- ' + '\n- '.join(errs), file=sys.stderr)
        sys.exit(2)
    over = json.load(open(a.override, encoding='utf-8')) if a.override else {}
    blocks, origins, conflicts = [], {}, []
    for r, f, z in zip(R, F, Z):
        rt, ft, zt = norm(joined(r)), norm(joined(f)), norm(joined(z))
        if str(r['id']) in over:
            txt, org = norm(over[str(r['id'])]), 'override'
        elif zt == ft:
            txt, org = rt, '04_revised'
        elif ft == rt:
            txt, org = zt, '07_final_en(판정 수정, 줄이지 않은 블록)'
        else:
            conflicts.append({'id': r['id'], '04_revised': rt, '04_fitted': ft, '07_final_en': zt})
            continue
        origins[org] = origins.get(org, 0) + 1
        blocks.append({'id': z['id'], 'start': z['start'], 'end': z['end'], 'lines': [txt]})
    if conflicts:
        print('판정 수정과 길이 줄이기가 겹친 블록: --override 필요', file=sys.stderr)
        print(json.dumps(conflicts, ensure_ascii=False, indent=1))
        sys.exit(2)
    folder = os.path.join('multi-language result', a.slug, 'English (영어)')
    out = os.path.join(folder, f'{a.slug}_english_tts.txt')
    final_md = os.path.join(folder, '_work', '05_tts_final_timecoded.md')
    text_md = textonly_path(final_md)
    timecoded = '\n\n'.join(f'{b["id"]}\n{b["start"]} --> {b["end"]}\n{b["lines"][0]}' for b in blocks) + '\n'
    textonly = '\n'.join(b['lines'][0] for b in blocks) + '\n'
    if a.dry_run:
        for p, want in ((final_md, timecoded), (text_md, textonly), (out, textonly)):
            have = open(p, encoding='utf-8').read() if os.path.exists(p) else None
            print(f'{"같음" if have == want else ("없음" if have is None else "다름")}: {p}')
        print(f'블록 {len(blocks)}개, 글자 수 {sum(len(b["lines"][0]) for b in blocks)}, 출처 {origins}')
        return
    refuse_existing(out, final_md, text_md)
    os.makedirs(os.path.dirname(final_md), exist_ok=True)
    with open(final_md, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(timecoded)
    write_txt(out, [b['lines'][0] for b in blocks])
    write_txt(text_md, [b['lines'][0] for b in blocks])
    print(f'영어 TTS 원고: {out}')
    print(f'Text for TTS 사본: {mirror_copy(out)[1]}')
    print(f'블록 {len(blocks)}개, 글자 수 {sum(len(b["lines"][0]) for b in blocks)}, 출처 {origins}')
    print(f'타임코드 있는 사본: {final_md}')
    print(f'텍스트만 있는 사본: {text_md}')


def cmd_changed(a):
    tts, sub = read_srt(a.tts), read_srt(a.subtitle)
    errs = check_structure(tts, sub)
    if errs:
        print('검사 실패:\n- ' + '\n- '.join(errs), file=sys.stderr)
        sys.exit(2)
    ids = [t['id'] for t, s in zip(tts, sub) if norm(joined(t)) != norm(joined(s))
           and joined(t, True).replace(' ', '') != joined(s, True).replace(' ', '')]
    print(f'바뀐 블록 {len(ids)}/{len(tts)}개')
    print('IDS: ' + (','.join(map(str, ids)) if ids else '(없음)'))


def cmd_build(a):
    text_md = textonly_path(a.final_md)
    refuse_existing(a.out, a.final_md, text_md)
    blocks = read_srt(a.srt)
    errs = check_structure(blocks, read_srt(a.reference))
    if errs:
        print('검사 실패:\n- ' + '\n- '.join(errs), file=sys.stderr)
        sys.exit(2)
    multi = [b['id'] for b in blocks if len(b['lines']) > 1]
    write_txt(a.out, [norm(joined(b, a.nospace)) for b in blocks])
    write_txt(text_md, [norm(joined(b, a.nospace)) for b in blocks])
    os.makedirs(os.path.dirname(a.final_md), exist_ok=True)
    shutil.copyfile(a.srt, a.final_md)
    if sha(a.srt) != sha(a.final_md):
        os.remove(a.final_md)
        print('복사본 체크섬 불일치, 다시 실행하세요', file=sys.stderr)
        sys.exit(2)
    print(f'TTS 원고: {a.out}')
    print(f'Text for TTS 사본: {mirror_copy(a.out)[1]}')
    print(f'블록 {len(blocks)}개, 글자 수 {sum(len(norm(joined(b, a.nospace))) for b in blocks)}')
    print(f'타임코드 있는 사본: {a.final_md} (sha256 {sha(a.final_md)[:16]}…)')
    print(f'텍스트만 있는 사본: {text_md}')
    if multi:
        print(f'여러 줄이라 한 줄로 이은 블록 {len(multi)}개 (TTS 번역은 원래 한 블록 = 한 줄이어야 함)')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    e = sp.add_parser('english'); e.add_argument('slug'); e.set_defaults(f=cmd_english)
    ed = sp.add_parser('english-draft'); ed.add_argument('slug'); ed.add_argument('--override')
    ed.add_argument('--dry-run', action='store_true'); ed.set_defaults(f=cmd_english_draft)
    c = sp.add_parser('changed'); c.add_argument('tts'); c.add_argument('subtitle'); c.set_defaults(f=cmd_changed)
    b = sp.add_parser('build'); b.add_argument('srt')
    b.add_argument('--reference', required=True); b.add_argument('--out', required=True)
    b.add_argument('--final-md', required=True); b.add_argument('--nospace', action='store_true')
    b.set_defaults(f=cmd_build)
    m = sp.add_parser('mirror'); m.add_argument('slug', nargs='?'); m.set_defaults(f=cmd_mirror)
    tc = sp.add_parser('tags-check'); tc.add_argument('tagged'); tc.add_argument('plain'); tc.set_defaults(f=cmd_tags_check)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
