#!/usr/bin/env python3
"""다섯 정원: 하늘, 언덕, 물과 눈 위에 /tmp/fl 의 꽃을 멀리서 가까이로 심는다"""
import math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
N = 1280; S = 200; rs = np.random.RandomState
FL = {(k,j): Image.frombytes('RGBA', (S,S), open(f'/tmp/fl/f{k}_{j}.rgba','rb').read()) for k in range(8) for j in range(4)}
lerp = lambda a, b, t: tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def noise(w, h, cells, seed, oct=5):
    r = rs(seed); out = np.zeros((h, w)); a = .5; c = cells
    for _ in range(oct):
        g = r.rand(int(c[1])+2, int(c[0])+2).astype('f4'); out += a*np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)); a *= .5; c = (c[0]*2, c[1]*2)
    return out
def grad(stops):
    y = np.linspace(0, 1, N); im = np.zeros((N, N, 3), 'f4')
    for c in range(3): im[..., c] = np.interp(y, [s[0] for s in stops], [s[1][c] for s in stops])[:, None]
    return im
def glow(im, x, y, r, c, k):
    Y, X = np.mgrid[0:N, 0:N]; d = np.hypot(X-x, Y-y)/r; im += (np.exp(-d*d*2.2)*k)[..., None]*np.array(c, 'f4'); return im
def clouds(im, seed, c, k, y1, lo=.48, hi=.72, sq=2.6):
    n = noise(N, N, (4, 4*sq), seed, 6); m = np.clip((n-lo)/(hi-lo), 0, 1); m = m*m*(3-2*m)*np.clip((y1-np.linspace(0, 1, N))/.25, 0, 1)[:, None]*k; sh = np.clip((np.roll(n, -14, 0)-lo)/(hi-lo), 0, 1); col = np.array(c, 'f4')*(1-.05*sh[..., None]); return np.maximum(im*(1-m[..., None])+col*m[..., None], im*.985)
def hill(im, y, amp, seed, c0, c1, freq=3, tex=.12, haze=None, hz=0):
    r = rs(seed); x = np.linspace(0, 1, N); h = sum(math.pow(.5, i)*np.sin(x*freq*(1.7**i)*6.28+r.rand()*6.28) for i in range(4))*amp+y*N; Y = np.arange(N)[:, None]; m = np.clip(Y-h[None], 0, 1.5)/1.5; t = np.clip((Y-h[None])/(N*.22), 0, 1)
    n = noise(N, N, (26, 60), seed+9, 4)-.47; col = np.array(c0, 'f4')*(1-t[..., None])+np.array(c1, 'f4')*t[..., None]; col = col*(1+tex*4*n[..., None]); rim = np.exp(-np.clip(Y-h[None], 0, 99)/7.)[..., None]; col = col+rim*24
    if haze is not None: col = col*(1-hz)+np.array(haze, 'f4')*hz
    return im*(1-m[..., None])+col*m[..., None]
tint = lambda s, c, k, d=1.: Image.merge('RGBA', [ch.point(lambda v, i=i: int(min(255, (v*(1-k)+c[i]*k)*d))) for i, ch in enumerate(s.split()[:3])]+[s.split()[3]])
def blades(W, y, s, r, c0, c1, n, dark=1.):
    k = 2; h = int(s*1.5)+8; L = Image.new('RGBA', (N*k, h*k)); d = ImageDraw.Draw(L)
    for _ in range(n):
        x = r.uniform(-20, N+20); q = r.uniform(.45, 1)*s; w = max(1.2, s*.055)*r.uniform(.7, 1.3); b = r.uniform(-.45, .45)*q; t = r.random(); c = tuple(int(v*dark*r.uniform(.8, 1.12)) for v in lerp(c0, c1, t)); pts = []; back = []
        for i in range(7):
            u = i/6; X = x+b*u*u; Yy = h-q*u; ww = w*(1-u)**.8; pts.append(((X-ww)*k, Yy*k)); back.append(((X+ww)*k, Yy*k))
        d.polygon(pts+back[::-1], fill=c+(255,))
    W.alpha_composite(L.resize((N, h), Image.LANCZOS), (0, max(0, int(y-h)+0))) if y-h >= 0 and y <= N+h else None
def field(im, hor, kinds, seed, haze, g0, g1, rows=26, dens=1., fmin=9, fmax=205, grass=True, dark=None, hzk=.75, sparse=1.):
    r = random.Random(seed); W = Image.fromarray(np.clip(im, 0, 255).astype('u1')).convert('RGBA')
    for i in range(rows):
        t = i/(rows-1); y = hor*N+(N*1.06-hor*N)*t**1.75; s = fmin+(fmax-fmin)*t**1.55; hz = hzk*(1-t)**1.8; L = Image.new('RGBA', (N, N))
        if grass:
            for _ in range(2): blades(L, min(N, y+s*.45), s*(.95-.42*max(0, t-.6)/.4), r, lerp(g0, haze, hz), lerp(g1, haze, hz), int(260*(1-t)**.6+75))
        n = int(N/(s*.80)*dens*(sparse if t > .5 else 1))+1; X = [(j+r.uniform(.05, .95))*N/n for j in range(n)]; r.shuffle(X)
        for x in X:
            k = r.choice(kinds); q = s*r.uniform(.72, 1.12)*(1.15 if k == 5 else 1); f = FL[(k if isinstance(k, int) else k[0], r.randrange(4))]
            if not isinstance(k, int): f = tint(f, k[1], k[2])
            if r.random() < .5: f = f.transpose(Image.FLIP_LEFT_RIGHT)
            f = f.resize((max(4, int(q)),)*2, Image.LANCZOS); f = tint(f, haze, hz)
            if dark: f = tint(f, dark[0], dark[1], dark[2])
            px, py = int(x-q/2), int(y-q*.62+r.uniform(-.25, .25)*s)
            if q > 40:
                sh = Image.new('RGBA', f.size, (10, 30, 20, 0)); sh.putalpha(f.getchannel('A').point(lambda v: v*4//10)); L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(q*.05)), (max(0, px), min(N-1, max(0, py+int(q*.10))))) if 0 <= px < N-1 and py+int(q*.1) < N-1 else None
            C = Image.new('RGBA', (N, N)) if px < 0 or py < 0 else None
            if C is not None: C.paste(f, (px, py)); L.alpha_composite(C)
            elif px < N and py < N: L.alpha_composite(f, (px, py))
        if t > .86: L = L.filter(ImageFilter.GaussianBlur((t-.86)*34))
        W.alpha_composite(L)
    return W
def branch(W, seed, side, kinds, tone=1., wood=((92, 58, 48), (140, 96, 80)), size=1.):
    r = random.Random(seed); k = 2; L = Image.new('RGBA', (N*k, N*k)); d = ImageDraw.Draw(L); tips = []
    def go(x, y, a, l, w, dep):
        for i in range(int(l/9)):
            x2, y2 = x+math.cos(a)*9, y+math.sin(a)*9; c = lerp(wood[0], wood[1], .5+.5*math.sin(i*.9)); d.line((x*k, y*k, x2*k, y2*k), fill=tuple(int(v*tone) for v in c)+(255,), width=int(max(2, w*k))); d.ellipse(((x2-w/2)*k, (y2-w/2)*k, (x2+w/2)*k, (y2+w/2)*k), fill=tuple(int(v*tone) for v in c)+(255,)); x, y = x2, y2; a += r.uniform(-.13, .13)+(.012 if side > 0 else -.012); w *= .984
            if dep and i and i % 8 == 0: go(x, y, a+r.choice((-1, 1))*r.uniform(.5, .95), l*r.uniform(.42, .62), w*.62, dep-1)
            if i % 2 == 0 and w < 17: tips.append((x, y))
        tips.append((x, y))
    if side > 0: go(-20, 130, .10, 560*size, 27, 2); go(-20, 20, .42, 330*size, 18, 2)
    else: go(N+20, 90, math.pi-.12, 480*size, 24, 2); go(N+20, 10, math.pi-.5, 260*size, 15, 2)
    W.alpha_composite(L.resize((N, N), Image.LANCZOS))
    for dep in range(2):
        for x, y in tips:
            for _ in range(2):
                q = r.uniform(30, 62)*(1.15 if dep else .9); f = FL[(r.choice(kinds), r.randrange(4))].rotate(r.uniform(0, 360), Image.BICUBIC).resize((int(q),)*2, Image.LANCZOS); f = tint(f, (255, 255, 255), 0, tone*(1.02 if dep else .84)); px, py = int(x+r.uniform(-26, 26)-q/2), int(y+r.uniform(-24, 30)-q/2)
                if 0 <= px < N-70 and 0 <= py < N-70: W.alpha_composite(f, (px, py))
    return W
def dots(W, n, seed, c, s0, s1, y0, y1, blur=.6, a=230):
    r = random.Random(seed); L = Image.new('RGBA', (N, N), c+(0,)); d = ImageDraw.Draw(L)
    for _ in range(n): x, y, s = r.uniform(0, N), r.uniform(y0*N, y1*N), r.uniform(s0, s1); d.ellipse((x-s, y-s, x+s, y+s), fill=c+(int(a*r.uniform(.4, 1)),))
    W.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur))); return W
def rays(W, x, y, c, k, seed):
    Y, X = np.mgrid[0:N, 0:N]; a = np.arctan2(Y-y, X-x); r = rs(seed); v = sum(np.sin(a*f+r.rand()*6.28) for f in (9, 17, 31, 43))/4; m = np.clip(v, 0, 1)**1.5*np.exp(-np.hypot(X-x, Y-y)/(N*.8))*k; im = np.asarray(W.convert('RGB')).astype('f4'); im = 255-(255-im)*(1-m[..., None]*np.array(c)/255.); return Image.fromarray(np.clip(im, 0, 255).astype('u1')).convert('RGBA')
def petals(W, seed, kind, n, dim=1.):
    r = random.Random(seed)
    for _ in range(n):
        s = r.uniform(12, 30); L = Image.new('RGBA', (120, 120)); d = ImageDraw.Draw(L); c = r.choice(kind); d.ellipse((30, 12, 90, 108), fill=tuple(int(v*dim) for v in c)+(235,)); d.ellipse((48, 30, 78, 100), fill=tuple(min(255, int(v*dim)+18) for v in c)+(120,)); L = L.rotate(r.uniform(0, 360), Image.BICUBIC).resize((int(s), int(s*r.uniform(.5, 1))), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.5)); W.alpha_composite(L, (r.randrange(N-40), r.randrange(int(N*.75))))
    return W
def g0():
    im = grad([(0, (120, 192, 250)), (.30, (186, 224, 255)), (.52, (255, 232, 236))]); im = glow(im, 860, 250, 420, (255, 236, 200), .42); im = clouds(im, 3, (255, 252, 252), .92, .60)
    im = hill(im, .47, 22, 5, (168, 208, 200), (150, 200, 170), 1.3, haze=(236, 232, 244), hz=.45); im = hill(im, .52, 26, 8, (140, 206, 130), (110, 184, 100), 1.7, haze=(236, 236, 236), hz=.18)
    W = field(im, .56, [6, 6, 5, 6, 0, 5, (6, (255, 255, 255), .5)], 11, (214, 232, 214), (66, 150, 58), (140, 206, 84)); W = rays(W, 860, 200, (255, 244, 214), .30, 4); W = branch(W, 21, 1, [6]); W = branch(W, 8, -1, [6], size=.8); return petals(W, 5, [(255, 186, 208), (255, 214, 226)], 46)
def g1():
    im = grad([(0, (112, 164, 226)), (.32, (184, 214, 246)), (.54, (240, 236, 250))]); im = glow(im, 400, 330, 420, (255, 226, 214), .40); im = clouds(im, 14, (250, 252, 255), .8, .58)
    im = hill(im, .44, 40, 4, (176, 200, 232), (206, 222, 244), 1.6, .06, (226, 234, 250), .40); im = hill(im, .53, 26, 6, (226, 236, 252), (198, 216, 244), 1.4, .05)
    W = Image.fromarray(np.clip(im, 0, 255).astype('u1')).convert('RGBA'); r = random.Random(5)
    for i in range(34):
        t = i/33; s = 60+150*t; x = r.choice((r.uniform(-60, 440), r.uniform(840, N))) if t > .35 else r.uniform(0, N); y = N*(.54+.07*t); L = Image.new('RGBA', (300, 400)); d = ImageDraw.Draw(L); d.rectangle((142, 340, 158, 396), fill=(110, 86, 90, 255))
        for j in range(6):
            w = 34+j*20; yy = 20+j*56; d.polygon([(150, yy), (150-w, yy+92), (150+w, yy+92)], fill=(62+j*3, 118+j*2, 128, 255)); d.polygon([(150, yy), (150-w, yy+92), (150-w*.55, yy+72), (150-w*.25, yy+86), (150, yy+64), (150+w*.3, yy+82), (150+w*.6, yy+66), (150+w, yy+92)], fill=(244, 249, 255, 255))
        L = tint(L, (216, 228, 248), .62*(1-t)); W.alpha_composite(L.resize((int(s*.75), int(s)), Image.LANCZOS), (max(0, min(N-1, int(x))), int(y-s)))
    im = np.asarray(W.convert('RGB')).astype('f4'); im = hill(im, .60, 14, 9, (248, 251, 255), (204, 220, 246), 1.2, .04)
    W = field(im, .63, [4, 6, (4, (235, 245, 255), .35), (6, (240, 246, 255), .4), (0, (255, 235, 245), .18), (5, (240, 240, 255), .2)], 3, (232, 240, 252), (214, 230, 246), (255, 255, 255), rows=20, dens=.62, sparse=.8); W = branch(W, 4, 1, [6], 1.0, ((112, 92, 100), (226, 234, 246)), .8); return dots(W, 330, 3, (255, 255, 255), 1.5, 6, 0, 1, 1.2)
def g2():
    im = grad([(0, (92, 140, 226)), (.22, (246, 176, 150)), (.40, (255, 206, 120)), (.55, (255, 238, 180))]); im = glow(im, 640, 560, 560, (255, 214, 120), .75); im = clouds(im, 31, (255, 214, 178), .85, .52, sq=4); im = glow(im, 640, 560, 105, (255, 255, 230), 1.6)
    im = hill(im, .50, 20, 5, (214, 160, 92), (190, 150, 70), 1.5, haze=(255, 220, 150), hz=.45); im = hill(im, .535, 12, 7, (190, 172, 70), (150, 158, 50), 1.8, haze=(255, 224, 150), hz=.2)
    W = field(im, .555, [2, 2, 2, 2, 1, 2], 17, (255, 216, 130), (96, 134, 36), (180, 190, 60), dens=1.15); W = rays(W, 640, 540, (255, 226, 150), .42, 6); return dots(W, 90, 8, (255, 240, 170), 1.5, 5, .2, .95, 1.6)
def g3():
    im = grad([(0, (74, 176, 196)), (.26, (160, 224, 220)), (.44, (246, 246, 220))]); im = glow(im, 760, 380, 420, (255, 244, 200), .5); im = clouds(im, 8, (244, 254, 250), .7, .46)
    im = hill(im, .37, 34, 3, (118, 180, 172), (90, 160, 140), 1.4, haze=(214, 240, 230), hz=.5); im = hill(im, .43, 30, 12, (70, 154, 110), (52, 130, 92), 2.2, haze=(200, 236, 214), hz=.22)
    h = int(N*.485); im[h:] = im[:h][::-1][:N-h] if N-h <= h else np.concatenate([im[:h][::-1], np.repeat(im[:1], N-2*h, 0)]); Y = np.arange(N)[:, None]; n = noise(N, N, (6, 90), 5, 4); X = np.arange(N)[None]; sx = np.clip(X+(n-.47)*90, 0, N-1).astype(int); w = im[np.broadcast_to(Y, (N, N)), sx]; t = np.clip((Y-h)/(N-h), 0, 1)[..., None]; w = w*(.86-.25*t)+np.array((16, 120, 130), 'f4')*(.12+.30*t)+(np.clip(n-.60, 0, 1)*330)[..., None]; im = np.where((Y >= h)[..., None], w, im)
    W = Image.fromarray(np.clip(im, 0, 255).astype('u1')).convert('RGBA'); r = random.Random(12)
    for i in range(74):
        t = (i/73); y = h+16+(N*1.03-h)*t**1.7; s = 26+250*t**1.4; x = r.uniform(-.05, 1.0)*N; L = Image.new('RGBA', (400, 200)); d = ImageDraw.Draw(L); c = r.choice(((58, 156, 78), (84, 178, 80), (44, 138, 84))); d.ellipse((10, 26, 390, 190), fill=(10, 70, 70, 120)); d.ellipse((10, 14, 390, 176), fill=tuple(int(v*.72) for v in c)+(255,)); d.ellipse((12, 10, 388, 166), fill=c+(255,)); a0 = r.uniform(0, 360)
        for q in range(16): a = q*math.pi/8; d.line((200, 88, 200+186*math.cos(a), 88+76*math.sin(a)), fill=tuple(min(255, v+34) for v in c)+(160,), width=3)
        d.polygon([(200, 88), (200+260*math.cos(a0), 88+110*math.sin(a0)), (200+260*math.cos(a0+.32), 88+110*math.sin(a0+.32))], fill=(0, 0, 0, 0)); L = tint(L, (200, 236, 220), .45*(1-t)).resize((int(s), int(s*.5)), Image.LANCZOS); C = Image.new('RGBA', (N, N)); C.paste(L, (int(x-s/2), int(y-s*.25)), L)
        if r.random() < .5:
            q = s*.62; col = r.choice(((255, 150, 190), (255, 236, 244), (250, 120, 170), (255, 214, 120))); f = tint(FL[(7, r.randrange(1, 4))].convert('L').convert('RGBA') if 0 else FL[(7, 2+r.randrange(2))], col, .28, 1.02).resize((int(q), int(q)), Image.LANCZOS); C.alpha_composite(f, (max(0, int(x-q/2)), max(0, int(y-q*.72)))) if x-q/2 < N-1 and y-q*.72 < N-1 else None
        W.alpha_composite(C.filter(ImageFilter.GaussianBlur((t-.88)*22)) if t > .88 else C)
    W = branch(W, 31, -1, [6], .98, size=.75); W = rays(W, 760, 300, (240, 255, 230), .26, 9); return dots(W, 70, 4, (255, 255, 230), 1.5, 4, .3, .95, 1.5)
def g4():
    im = grad([(0, (26, 22, 74)), (.28, (64, 46, 130)), (.46, (150, 92, 176)), (.56, (232, 150, 190))]); r = rs(3)
    for _ in range(620): x, y = r.randint(0, N-2), int(r.rand()**1.3*N*.46); im[y:y+1+(r.rand() < .12), x:x+1+(r.rand() < .12)] += 90+165*r.rand()
    im = glow(im, 900, 215, 330, (190, 180, 255), .55); im = clouds(im, 22, (134, 100, 186), .55, .56, sq=4); Y, X = np.mgrid[0:N, 0:N]; d = np.hypot(X-900, Y-215); m = np.clip((84-d)/1.5, 0, 1)[..., None]; n = noise(N, N, (30, 30), 6, 4)[..., None]; im = im*(1-m)+np.array((255, 246, 220), 'f4')*(.86+.24*n)*m
    im = hill(im, .50, 26, 5, (92, 66, 140), (70, 54, 120), 1.4, haze=(190, 130, 190), hz=.3); im = hill(im, .545, 16, 9, (50, 56, 110), (36, 44, 92), 1.8)
    W = field(im, .57, [4, 5, 6, 4, 5, (6, (210, 200, 255), .3), (0, (255, 120, 200), .3)], 29, (120, 90, 170), (30, 62, 84), (62, 108, 120), dark=((70, 60, 170), .24, .94)); a = np.asarray(W.convert('RGB')).astype('f4'); b = np.asarray(W.convert('RGB').filter(ImageFilter.GaussianBlur(20))).astype('f4'); W = Image.fromarray(np.clip(255-(255-a)*(1-b/255*.34), 0, 255).astype('u1')).convert('RGBA'); W = dots(W, 120, 6, (255, 240, 150), 5, 13, .5, 1, 7, 170); return dots(W, 120, 6, (255, 252, 214), 1.5, 3.4, .5, 1, .8, 255)
if __name__ == '__main__':
    for i, f in enumerate((g0, g1, g2, g3, g4)):
        if len(sys.argv) > 1 and str(i) not in sys.argv[1:]: continue
        f().convert('RGB').save(f'/tmp/art/garden{i}.png'); print(i, flush=True)
