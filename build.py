#!/usr/bin/env python3
"""web/ -> docs/index.html (글꼴, 그림까지 한 파일에 담는다)"""
import base64, html, io, json, pathlib, subprocess, sys
from fontTools import subset
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).parent; rd = lambda p: (R/p).read_text()
subprocess.run(['python3', 'tools/lang_build.py'] + sys.argv[1:], cwd=R, check=True)
js = subprocess.run(['npx','esbuild','web/app.js','--bundle','--minify','--target=es2022','--loader:.webp=binary','--legal-comments=none'], cwd=R, capture_output=True, text=True)
if js.returncode: raise SystemExit(js.stderr)
js = js.stdout.replace('</script', '<\\/script')
T = {k: json.loads(rd(f'web/lang/{k}.json')) for k in ('en','ja','zh','tw','es')}
src = ''.join(rd(p.relative_to(R)) for p in (R/'web').glob('*') if p.suffix in ('.js','.html'))
basic = {chr(i) for i in range(32,127)} | set('★☆×·–—…✓¡¿‘’“”')
def font(paths, text):
    out = []
    for p in paths:
        f = TTFont(p); have = set(f.getBestCmap()); t = [ord(c) for c in text if ord(c) in have]
        if not t: continue
        o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern']; o.hinting = False; o.drop_tables += ['GSUB']; o.name_IDs = [0,13,14]
        s = subset.Subsetter(o); s.populate(unicodes=t); s.subset(f); b = io.BytesIO(); f.flavor = 'woff2'; f.save(b); out.append((b.getvalue(), t)); text = {c for c in text if ord(c) not in have}
    return out
css = ''
def face(name, w, fs):
    global css
    for b, t in fs: css += f"@font-face{{font-family:{name};font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{base64.b64encode(b).decode()}) format('woff2');unicode-range:{','.join('U+%X'%u for u in sorted(t))}}}"
nm = R/'node_modules'; files = lambda p, g: sorted((str(x) for x in (nm/'@fontsource'/p/'files').glob(g)), key=lambda x: ('latin' not in x, x))
short = lambda d, n=24: {c for k, v in d.items() if len(k) < n for c in v}
latin = basic | {c for k in ('en','es') for v in T[k].values() for c in v if ord(c) < 0x3000}
kor = {c for c in src if 0xac00 <= ord(c) < 0xd7a4}
face('GemHead', 400, font(files('black-han-sans','*-400-*.woff2'), kor | latin))
face('GemNum', 400, font(files('black-han-sans','*latin-400-*.woff2'), latin))
face("'Gem ES'", 400, font(files('dela-gothic-one','*latin*-400-*.woff2'), basic | short(T['es'], 40)))
face("'Gem JA'", 400, font(files('dela-gothic-one','*-400-*.woff2'), short(T['ja'])))
face("'Gem ZH'", 400, font(files('noto-sans-sc','*-900-normal.woff2'), short(T['zh'])))
face("'Gem TW'", 400, font(files('noto-sans-tc','*-900-normal.woff2'), short(T['tw'])))
for w, n in ((500,'Medium'),(700,'Bold'),(800,'ExtraBold')): face('GemSans', f'{w}' if w != 500 else '500 600', font([str(nm/f'pretendard/dist/web/static/woff2/Pretendard-{n}.woff2')], kor | latin))
page = rd('web/page.html').replace('/*CSS*/', css + rd('web/style.css')).replace('<!--HEAD-->', f'<script type="text/plain" id="lic">{html.escape(rd("vendor/LICENSES.txt"))}</script>').replace('/*APP*/', js)
D = R/'docs'; D.mkdir(exist_ok=True); (D/'index.html').write_text(page); (D/'.nojekyll').touch()
import shutil; shutil.rmtree(D/'yard', ignore_errors=True); shutil.copytree(R/'web/yard', D/'yard'); shutil.rmtree(D/'room', ignore_errors=True); shutil.copytree(R/'web/room', D/'room')
for f in ('sw.js','manifest.json'): (D/f).write_text(rd('web/'+f))
for k, d in T.items():
    m = json.loads(rd('web/manifest.json')); n = d.get('젬러쉬', 'Bloom Rush'); m.update(name=n, short_name=n, description=d.get('d:소개', ''), lang={'zh':'zh-Hans','tw':'zh-Hant'}.get(k, k)); (D/f'manifest-{k}.json').write_text(json.dumps(m, ensure_ascii=False))
print(len(css)//1024, 'KB 글꼴,', len(js)//1024, 'KB 코드,', len(page)//1024, 'KB')
