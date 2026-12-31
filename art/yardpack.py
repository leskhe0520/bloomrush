#!/usr/bin/env python3
"""구운 정원(폴더)을 잘라 web/yard/*.webp 와 web/yard.json 으로. 좌표는 가로 1000 기준"""
import sys, json, pathlib, numpy as np
from PIL import Image, ImageFilter
S = pathlib.Path(sys.argv[1]); R = pathlib.Path(__file__).parent.parent; O = R/'web/yard'; O.mkdir(exist_ok=True); [f.unlink() for f in O.glob('*.webp')]
b = Image.open(S/'base.png').convert('RGBA'); K = 1000/b.width; b.save(O/'base.webp', quality=80, alpha_quality=90, method=6); D = {}
for f in sorted(S.glob('*_*.json')):
    j = json.loads(f.read_text()); im = Image.open(f.with_suffix('.png')).convert('RGBA'); a = np.asarray(im)[..., 3]; bx = Image.fromarray(((a > 12)*255).astype('u1')).getbbox(); hd = Image.fromarray(((a > 215)*255).astype('u1')).filter(ImageFilter.MinFilter(3)).getbbox(); X, Y = round(j['box'][0]/K), round(j['box'][1]/K)
    c = im.crop(bx); al = c.getchannel('A').point(lambda v: 0 if v < 13 else round((v-12)*255/243)); c.putalpha(al); c.save(O/(f.stem+'.webp'), quality=84, alpha_quality=88, method=6); q = lambda t: [round((t[0]+X)*K, 1), round((t[1]+Y)*K, 1), round((t[2]-t[0])*K, 1), round((t[3]-t[1])*K, 1)]
    D[f.stem] = dict(p=[j['x'], j['y']], b=q(bx), h=q(hd), **({'v': j['piv']} if 'swing' in f.stem else {}))
(R/'web/yard.json').write_text(json.dumps(D, separators=(',', ':'))); print(len(D), sum(f.stat().st_size for f in O.glob('*'))//1024, 'KB')
