#!/usr/bin/env python3
"""구운 방(폴더)을 잘라 web/room/*.webp 와 web/room.json 으로"""
import sys, json, pathlib, numpy as np
from PIL import Image, ImageFilter
S = pathlib.Path(sys.argv[1]); R = pathlib.Path(__file__).parent.parent; O = R/'web/room'; O.mkdir(exist_ok=True); [f.unlink() for f in O.glob('*.webp')]; D = {}
for f in sorted(S.glob('base_*.png')): b = Image.open(f).convert('RGBA'); K = 1000/b.width; b.save(O/(f.stem+'.webp'), quality=82, alpha_quality=90, method=6)
T = 34
for f in sorted(S.glob('*_*.json')):
    j = json.loads(f.read_text()); im = Image.open(f.with_suffix('.png')).convert('RGBA'); gift = f.stem.split('_')[0] in ('gift','key'); t = 6 if gift else T
    im.putalpha(im.getchannel('A').point(lambda v: 0 if v < t else round((v-t+1)*255/(256-t)))); A = np.asarray(im).copy(); h, w = A.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(xx, w-1-xx), np.minimum(yy, h-1-yy))/(12. if f.stem[:4] == 'dome' else 70.); ed = np.clip(e, 0, 1); ed = ed*ed*(3-2*ed)*(.3 if f.stem.split('_')[0] in ('dome','lamp') else .85); al = A[..., 3].astype('f4'); A[..., 3] = np.where((al < 200) & (not gift), al*ed, al).astype('u1'); im = Image.fromarray(A); a = A[..., 3]; bx = Image.fromarray(((a > 4)*255).astype('u1')).getbbox(); c = im.crop(bx)
    if gift: s = 480/max(c.size); c = c.resize((round(c.width*s), round(c.height*s)), Image.LANCZOS) if s < 1 else c; n = 'gift_key' if f.stem[0] == 'k' else f.stem; c.save(O/(n+'.webp'), quality=86, alpha_quality=90, method=6); continue
    hd = Image.fromarray(((a > 205)*255).astype('u1')).filter(ImageFilter.MinFilter(3)).getbbox() or bx; X, Y = round(j['box'][0]/K), round((j['box'][1]+470)/K); q = lambda r: [round((r[0]+X)*K, 1), round((r[1]+Y)*K-470, 1), round((r[2]-r[0])*K, 1), round((r[3]-r[1])*K, 1)]
    c.save(O/(f.stem+'.webp'), quality=84, alpha_quality=88, method=6); D[f.stem] = dict(p=[j['x'], j['y']], b=q(bx), h=q(hd))
(R/'web/room.json').write_text(json.dumps(D, separators=(',', ':'))); print(len(D), sum(f.stat().st_size for f in O.glob('*'))//1024, 'KB')
