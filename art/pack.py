#!/usr/bin/env python3
"""/tmp/art 의 그림을 한 장(web/art/gems.webp)과 배경, 아이콘, 공유 그림으로 묶는다
python3 art/draw.py && python3 art/gardens.py"""
import pathlib, math
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
import numpy as np, io
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).parent.parent; A = pathlib.Path('/tmp/art'); O = R/'web/art'; O.mkdir(exist_ok=True); (R/'docs').mkdir(exist_ok=True); S = 144; C = 148
rd = lambda n: Image.frombytes('RGBA', (S, S), (A/n).read_bytes())
sheet = Image.new('RGBA', (C*16, C*9))
for k in range(8):
    for f in range(16): sheet.paste(rd(f'g{k}_{f:02d}.rgba'), (f*C+2, k*C+2))
for i, n in enumerate((0, 1, 2, 3, 4)):
    sheet.paste(rd(f't{n}.rgba'), (i*C+2, 8*C+2))
sheet.save(O/'gems.webp', quality=88, alpha_quality=95, method=6)
for k in range(7): Image.open(A/f'big{k}.png').resize((360, 360), Image.LANCZOS).save(O/f'f{k}.webp', quality=86, method=6)
bgs = []
for k in range(5):
    im = Image.open(A/f'garden{k}.png').convert('RGB'); im = Image.blend(ImageEnhance.Color(im).enhance(.62), Image.new('RGB', im.size, (252, 246, 230) if k < 4 else (226, 214, 232)), .30 if k < 4 else .34); bgs.append(im); im.resize((1080, 1080), Image.LANCZOS).save(O/f'bg{k}.webp', quality=80, method=6)
# 아이콘: 벚꽃 언덕 위의 꽃 셋
def big(k, z, f=0): return Image.open(A/f'big{k}.png').rotate((f % 5-2)*5, Image.BICUBIC).resize((z, z), Image.LANCZOS)
def glow(W, x, y, r, c):
    g = Image.new('RGBA', W.size, c[:3]+(0,)); ImageDraw.Draw(g).ellipse((x-r, y-r, x+r, y+r), fill=c); W.alpha_composite(g.filter(ImageFilter.GaussianBlur(r*.45)))
ic = bgs[0].crop((560, 300, 1200, 940)).resize((512, 512)).convert('RGBA'); glow(ic, 256, 270, 200, (255, 246, 250, 190))
for k, z, x, y, f in ((2, 220, 34, 60, 0), (4, 214, 268, 62, 0), (3, 150, 330, 290, 0), (6, 170, 28, 296, 0), (0, 312, 100, 144, 0)):
    g = big(k, z, f); sh = Image.new('RGBA', g.size, (90, 10, 50, 0)); sh.putalpha(g.getchannel('A').point(lambda v: v*5//10)); ic.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)), (x, y+10)); ic.alpha_composite(g, (x, y))
ic.convert('RGB').save(R/'docs/icon-512.png', optimize=True); ic.resize((180, 180), Image.LANCZOS).convert('RGB').save(R/'docs/icon-180.png', optimize=True); ic.resize((192, 192), Image.LANCZOS).convert('RGB').save(R/'docs/icon-192.png', optimize=True)
def fnt(sz, lang='latin'):
    f = TTFont(R/f'node_modules/@fontsource/black-han-sans/files/black-han-sans-{lang}-400-normal.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); b.seek(0); return ImageFont.truetype(b, sz)
og = bgs[0].resize((1200, 1200)).crop((0, 220, 1200, 850)).convert('RGBA'); glow(og, 600, 220, 330, (255, 244, 248, 200))
for i, k in enumerate((5, 0, 1, 2, 3, 4, 6)): og.alpha_composite(big(k, 168, (i*3) % 16), (int(16+i*166), int(400+34*math.sin(i*1.1))))
d = ImageDraw.Draw(og)
for t, y, z, l, c in (('BLOOM RUSH', 286, 84, 'latin', (176, 82, 108)), ('블룸러쉬', 68, 196, 'korean', (78, 112, 84))):
    f = fnt(z, l); w = d.textlength(t, font=f); d.text(((1200-w)/2, y+6), t, font=f, fill=(255, 255, 255)); d.text(((1200-w)/2, y), t, font=f, fill=c)
og.convert('RGB').save(R/'docs/og.png', optimize=True)
