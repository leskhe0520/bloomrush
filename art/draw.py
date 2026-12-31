#!/usr/bin/env python3
"""bloom.js 의 그림을 크롬으로 그려 /tmp/art 와 /tmp/fl 에 둔다"""
import base64, io, pathlib, sys
from PIL import Image, ImageEnhance
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).parent; A = pathlib.Path('/tmp/art'); L = pathlib.Path('/tmp/fl'); A.mkdir(exist_ok=True); L.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.set_content('<script>'+(R/'bloom.js').read_text()+'</script>')
    def soft(m): r = ImageEnhance.Color(m.convert('RGB')).enhance(.80); r = Image.blend(r, Image.new('RGB', r.size, (255, 246, 232)), .13).convert('RGBA'); r.putalpha(m.getchannel('A')); return r
    def get(S, k, o='{}'): return soft(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'async()=>b64(draw({S},{k!r},{o}))')))).convert('RGBA'))
    if 'test' in sys.argv:
        S = 288; W = Image.new('RGBA', (S*8, S*3), (154, 178, 152, 255))
        for k in range(8):
            for r, f in enumerate((0, 4)): W.alpha_composite(get(S, k, f'{{f:{f}}}'), (k*S, r*S))
            W.alpha_composite(get(144, k).resize((48, 48), Image.LANCZOS), (k*56+10, 2*S+20)); W.alpha_composite(get(144, k, '{field:1}'), (k*130, 2*S+110))
        for i, (k, o) in enumerate((('vine', '{}'), ('rock', '{n:2}'), ('rock', '{n:1}'), ('vase', '{}'), ('thorn', '{}'))): W.alpha_composite(get(240, k, o), (1080+i*240, 2*S+20))
        W.convert('RGB').save('/tmp/fl.png')
    else:
        for k in range(8):
            for f in range(16): (A/f'g{k}_{f:02d}.rgba').write_bytes(get(144, k, f'{{f:{f}}}').tobytes())
            for j in range(4): (L/f'f{k}_{j}.rgba').write_bytes(get(200, k, f'{{field:{j}}}').tobytes())
        for i, (k, o) in enumerate((('rock', '{n:2}'), ('rock', '{n:1}'), ('vase', '{}'), ('vine', '{}'), ('thorn', '{}'))): (A/f't{i}.rgba').write_bytes(get(144, k, o).tobytes())
        for k in range(8): get(640, k).save(A/f'big{k}.png')
    b.close()
