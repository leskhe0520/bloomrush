"""소품 18가지. 함수마다 모양 v 0~2. 앞은 -y, 단위는 대략 미터"""
ITEM = {}
def wire(g): globals().update({k: v for k, v in g.items() if k not in ('ITEM', 'wire')})
def it(f): ITEM[f.__name__] = f; return f
import math; pi = math.pi
def WOOD(v): return [mat('#b98457', .7, noise=.55, scale=7, c2='#8a5a38', bump=.3), mat('#fbf6ec', .55, noise=.25, scale=6, c2='#e6dccb', bump=.12), mat('#8fb8a6', .6, noise=.35, scale=6, c2='#6f9c8a', bump=.15)][v]
IV = lambda: mat('#fbf5ea', .5, noise=.2, scale=5, c2='#e9decd'); GOLD = lambda: mat('#e2b45c', .28, metal=1)
def around(ks, r0, r1, n, s=(.3,.5), sq=1, y0=0, cond=None, z=-.05):
    L = {}
    for _ in range(n):
        a = R.random()*TAU; r = R.uniform(r0, r1); x, y = math.cos(a)*r, math.sin(a)*r*sq+y0
        if cond and not cond(x, y): continue
        L.setdefault(R.choice(ks), []).append(((x, y, z), up(.2), R.uniform(*s), R.random()*6))
    [scatter(k, q) for k, q in L.items()]
def foot(r, n=40, sq=1, y0=0, cond=None): around(('grass','grass2','grass'), r*.8, r*1.15, n, (.6,1.0), sq, y0, cond)
def garland(pts, ks, n, r=.07, s=(.28,.42), face=(0,-1,.4)):
    L = {}
    for _ in range(n):
        t = R.random()*(len(pts)-1); i = min(len(pts)-2, int(t)); p = Vector(pts[i]).lerp(Vector(pts[i+1]), t-i); d = Vector((R.gauss(0,1), R.gauss(0,1), R.gauss(0,1))).normalized(); L.setdefault(R.choice(ks), []).append((p+d*r*R.uniform(.7,1.2), d+Vector(face)*.8, R.uniform(*s), R.random()*6))
    [scatter(k, q) for k, q in L.items()]
KS = [('rosep','cherryw','rose'), ('bell','lilac','tulip'), ('sun','lily','tulipy')]
@it
def bed(v, part):
    S = STN(); n = 22
    for i in range(n): a = TAU*i/n; stone(S, math.cos(a)*1.75, math.sin(a)*1.0, .06, .27, .20, .17, a+pi/2)
    lathe(mat('#6b4a35', 1, noise=.5, scale=9, c2='#4d3324'), [(0,.22),(.8,.20),(1,.05)]).scale = (1.65,.92,1); L = {}; ks = [('rosep','cherryw','rosew','rosep','lav'), ('tulip','bell','lilac','tulipp','lav'), ('sun','lily','tulipy','daisy','sun')][v]
    for _ in range(330):
        a = R.random()*TAU; r = math.sqrt(R.random()); y = math.sin(a)*r*.88; L.setdefault(R.choice(ks), []).append(((math.cos(a)*r*1.58, y, .1), up(.14), .52+.26*(y+.8)/1.6+R.uniform(-.07,.09), R.uniform(-.5,.5)))
    [scatter(k+'+', q) for k, q in L.items()]; around(('leaf','leafl'), 0, 1.5, 120, (.7,1.1), .58, 0, None, .22); foot(1.85, 60, .62)
@it
def mail(v, part):
    c = [('#e8879d','#fff3ec'),('#86b2d8','#fff8ec'),('#edc268','#fffaf0')][v]; W = WOOD(1); box(W, 0, 0, 0, .15, .15, 1.45, .03); m = mat(c[0], .35, coat=.4); n = 16; pr = [(-.3,0),(.3,0)]+[(math.cos(pi*i/n)*.3, .3+math.sin(pi*i/n)*.3) for i in range(n+1)]; k = len(pr)
    bevel(ob(mesh([(p[0], y, p[1]) for y in (-.45,.45) for p in pr], [list(range(k)), list(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]), m, (0,0,1.45), smooth=False), .035); box(mat(c[1], .5), 0, -.47, 1.53, .42, .03, .36, .05); ball(GOLD(), 0, -.50, 1.86, .04); box(mat('#d8566a', .4), .33, .05, 1.70, .03, .05, .42, .01); box(mat('#d8566a', .4), .33, -.07, 1.98, .03, .28, .16, .01); box(W, 0, 0, 1.38, .5, .8, .08, .02)
    garland([(0,-.09,.1),(.05,-.1,.6),(-.05,-.1,1.25)], ('leaf','leafl',KS[v][0]), 44, .09, (.26,.4)); around([k+'+' for k in KS[v]]+['daisy+'], .1, .55, 26, (.5,.75), .7); foot(.4, 26)
@it
def bench(v, part):
    W = WOOD(v); M = mat(['#6b4a35','#d9ccb8','#e9dfcd'][v], .6)
    for s in (-1,1): [box(M, s*1.0, y, 0, .11, .11, h, .025) for y, h in ((-.38,.92),(.36,1.42))]; box(W, s*1.0, -.03, .90, .14, .95, .08, .03); box(M, s*1.0, 0, .40, .08, .75, .09, .02)
    for i in range(4): box(W, 0, -.36+i*.2, .52, 2.15, .17, .075, .025)
    for i in range(3): box(W, 0, .36+i*.035, .74+i*.24, 2.15, .07, .18, .03, (-.13,0,0))
    c = [('#e9a3b1','#fbeadf'),('#9fbfe0','#f7d9dc'),('#f0cf86','#fff6e6')][v]
    for x, k, r in ((-.58,0,.12),(-.16,1,-.15)): q = box(mat(c[k], .9, noise=.2, scale=20, c2='#ffffff', bump=.2), x, .15, .62, .50, .18, .44, .085, (-.28,0,r))
    box(mat('#fff8ec', .9), .55, -.05, .60, .5, .42, .05, .02); lathe(mat('#fffaf2', .3), [(0,0),(.12,.0),(.15,.12),(.13,.12),(.1,.03)], .55, -.05, .65, 24); ball(mat('#c98a4a', .3), .55, -.05, .73, .115, .115, .02); foot(1.1, 40, .5); around(('daisy+','daisyp+','lav+'), .9, 1.35, 24, (.4,.6), .6)
@it
def lamp(v, part):
    M = [mat('#4b5a5c', .45, metal=.5), mat('#c79a50', .35, metal=.9), mat('#f7efe2', .5)][v]; lathe(M, [(.0,0),(.27,0),(.27,.09),(.17,.15),(.13,.34),(.075,.42),(.055,1.2),(.075,1.24),(.05,1.3),(.045,2.55),(.12,2.62),(.0,2.62)], n=24)
    G = mat('#ffdf9c', .2, glow=5); lathe(G, [(.0,2.68),(.15,2.68),(.20,3.08),(0,3.08)], n=6); [tube(M, [(math.cos(a)*.16,math.sin(a)*.16,2.64),(math.cos(a)*.22,math.sin(a)*.22,3.1)], .017) for a in [TAU*i/6 for i in range(6)]]; lathe(M, [(0,3.42),(.03,3.38),(.05,3.30),(.18,3.2),(.31,3.08),(.29,3.06),(0,3.08)], n=6); ball(M, 0, 0, 3.46, .045)
    for s in (-1,1):
        tube(M, [(0,0,2.2),(s*.25,0,2.5),(s*.52,0,2.45),(s*.52,0,2.3)], .022); tube(M, [(s*.52,0,2.32),(s*.52,0,2.12)], .01); lathe(mat('#8a6446', .9), [(0,1.82),(.12,1.84),(.21,2.02),(.19,2.02),(0,1.98)], s*.52, 0, 0, 20); L = {}
        for _ in range(60): d = Vector((R.gauss(0,1), R.gauss(0,1), abs(R.gauss(0,1))-.35)).normalized(); L.setdefault(R.choice(KS[v][:2]+('leaf','leafl')), []).append((Vector((s*.52,0,2.02))+d*.27, d+Vector((0,-.4,0)), R.uniform(.28,.4), R.random()*6))
        [scatter(k, q) for k, q in L.items()]
    foot(.3, 26); around(('daisy+','lav+'), .25, .6, 16, (.4,.6))
def fuzzy(objs, m, vox=.028, sm=8):
    bpy.context.view_layer.update(); me = fuse([raw(o) for o in objs]); me.materials.clear(); o = ob(me, m); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = sm; return o
FUR = lambda c, c2: mat(c, .85, noise=.35, scale=5, c2=c2, bump=.10)
def eyes(y, z, dx, r, tilt=0):
    for s in (-1,1): ball(mat('#2c1d22', .08, coat=1), s*dx, y, z, r, r*.55, r*1.2, (0,0,s*.25)); ball(mat('#ffffff', .3, glow=1.5), s*dx-.018, y-r*.55, z+r*.45, r*.28, r*.15, r*.28)
@it
def cat(v, part):
    a, b, d = [('#fffaf2','#f3e4d6','#f2b8b8'),('#eeb06e','#e39a55','#fff4e4'),('#8f93a6','#7b8096','#fbf6f0')][v]; m = FUR(a, b); N = mat('#000', 1); W = FUR('#fffaf2', '#f5eade')
    fuzzy([ball(N,0,.10,.36,.33,.38,.38), ball(N,0,-.02,.62,.24,.24,.24), ball(N,0,-.08,.94,.36,.32,.30)]+[ball(N,s*.17,-.20,.16,.095,.11,.17) for s in (-1,1)]+[ball(N,s*.17,-.28,.06,.11,.14,.075) for s in (-1,1)]+[ball(N,s*.26,.10,.17,.17,.26,.18) for s in (-1,1)]+[lathe(N, [(0,.0),(.145,.0),(.10,.13),(.02,.27),(0,.28)], s*.21, -.04, 1.13, 16, (0,s*.28,0)) for s in (-1,1)]+[tube(N, [(.15,.42,.12),(.45,.45,.10),(.62,.2,.14),(.60,-.05,.24),(.52,-.14,.36)], .085)], m)
    fuzzy([ball(N,0,-.335,.86,.15,.09,.095), ball(N,0,-.20,.50,.17,.13,.2)], W, .02, 4) if v else None; eyes(-.375, .955, .145, .052); ball(mat('#e58a98', .5), 0, -.425, .895, .026, .02, .018)
    for s in (-1,1): tube(mat('#5c4038', .8), [(0,-.43,.875),(s*.03,-.42,.85),(s*.065,-.40,.86)], .006); ball(mat('#f3a9ae', .9), s*.235, -.335, .87, .05, .02, .03); lathe(mat('#f2b3b8', .9), [(0,0),(.075,0),(.01,.17)], s*.205, -.115, 1.17, 12, (0,s*.28,0)); [tube(mat('#fffaf2', .5), [(s*.16,-.39,.87+k*.025),(s*.40,-.40,.88+k*.05)], .003) for k in (-1,0,1)]
    if v == 1: [tube(FUR('#d07f3c','#c06f30'), [(x-.06,-.31-abs(x)*-.35,1.10+abs(x)*-.3),(x,-.30-abs(x)*-.3,1.17-abs(x)*.3)], .014) for x in (-.12,.03,.17)]
    lathe(mat(['#d9657c','#6d9fd0','#e8b549'][v], .5), [(.235,.69),(.262,.70),(.262,.745),(.235,.755)], 0, -.03, 0, 32); ball(GOLD(), 0, -.29, .68, .05); garland([(.1,-.28,.7),(.2,-.24,.72)], (KS[v][0],), 2, .02, (.22,.25)); foot(.42, 26, 1, .05)
@it
def rabbit(v, part):
    a, b = [('#fffaf4','#f2e6dc'),('#dcb68c','#cba074'),('#b9b4c2','#a59fb2')][v]; N = mat('#000', 1); m = FUR(a, b); W = FUR('#fffaf4', '#f6ece2')
    fuzzy([ball(N,0,.12,.34,.33,.40,.35), ball(N,0,-.10,.44,.24,.24,.27), ball(N,0,-.17,.80,.28,.27,.25)]+[ball(N,s*.24,.12,.18,.17,.28,.19) for s in (-1,1)]+[ball(N,s*.13,-.30,.09,.075,.13,.08) for s in (-1,1)]+[ball(N,s*.14,-.06,1.18,.085,.055,.32,(.12,s*.2,0)) for s in (-1,1)], m); ball(W, 0, .52, .34, .13); fuzzy([ball(N,0,-.41,.73,.11,.06,.075), ball(N,0,-.30,.44,.15,.08,.18)], W, .02, 3)
    for s in (-1,1): ball(mat('#f0b4ba', .9), s*.142, -.118, 1.19, .042, .02, .23, (.12,s*.2,0)); ball(mat('#f3a9ae', .9), s*.185, -.385, .73, .045, .02, .03); tube(mat('#5c4038', .8), [(0,-.47,.72),(s*.025,-.465,.695),(s*.05,-.455,.70)], .006)
    eyes(-.40, .82, .125, .048); ball(mat('#e58a98', .5), 0, -.47, .752, .024, .018, .016); L = {}
    for i in range(16): t = TAU*i/16; L.setdefault((KS[v]+('leafl','daisy'))[i%5], []).append(((math.cos(t)*.21, -.13+math.sin(t)*.19, 1.0+.03*math.sin(t*3)), (math.cos(t)*.8, math.sin(t)*.8-.5, .7), .27, t))
    [scatter(k, q) for k, q in L.items()]; foot(.44, 28, 1, .05); around(('daisy+','daisyp+'), .5, .85, 14, (.35,.5))
@it
def arch(v, part):
    W = WOOD(1); w = 1.25; h = 1.75; f = lambda r, y: [(-r,y,0),(-r,y,h*.6)]+[(-math.cos(pi*i/12)*r, y, h+math.sin(pi*i/12)*r) for i in range(13)]+[(r,y,h*.6),(r,y,0)]
    for y in (-.28,.28): tube(W, f(w,y), .055)
    for i in range(6): [box(W, s*w, 0, .25+i*.3, .05, .56, .05, .01) for s in (-1,1)]
    for i in range(9): a = pi*(i+.5)/9; box(W, -math.cos(a)*w, 0, h+math.sin(a)*w-.025, .05, .6, .05, .01, (0,pi/2-a,0))
    k = KS[v]; garland(f(w+.02,-.05), ('leaf','leafl','leaf','leaf'), 520, .24, (.45,.75)); garland(f(w+.02,-.12), k+k[:2], 230, .27, (.32,.50)); [around([k[0]+'+','lav+','daisy+'], .1, .5, 0) for _ in (0,)]
    for s in (-1,1): L = {}; [L.setdefault(R.choice((k[0]+'+','lav+','daisy+','grass','grass2')), []).append(((s*w+R.gauss(0,.24), R.gauss(-.1,.22), -.04), up(.2), R.uniform(.5,.8), R.random()*6)) for _ in range(34)]; [scatter(q, l) for q, l in L.items()]
@it
def bird(v, part):
    W = WOOD(0); box(W, 0, 0, 0, .13, .13, 1.75, .03); c = [('#fbeee2','#dd8a98'),('#f6f3ea','#7ea6cc'),('#fff6dc','#e2ae54')][v]; B = mat(c[0], .7, noise=.25, c2='#ecd9c2'); bevel(ob(mesh([(x*.36,y*.32,z) for y in (-1,1) for x, z in ((-1,0),(1,0),(1,.62),(0,.98),(-1,.62))], [(0,1,2,3,4),(9,8,7,6,5),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)]), B, (0,0,1.75), smooth=False), .025); t = mat(c[1], .75, vary=.4)
    for s in (-1,1):
        for r in range(4):
            for i in range(4): q = box(t, s*(.05+r*.135), -.36+i*.24, 2.72-r*.13, .20, .235, .035, .012); q.rotation_euler = (0, s*.77, 0)
    ball(mat('#4a332a', 1), 0, -.325, 2.10, .115, .03, .115); lathe(W, [(.12,0),(.155,0),(.155,.04),(.12,.04)], 0, -.33, 2.10, 24, (pi/2,0,0)); tube(W, [(0,-.3,1.93),(0,-.56,1.93)], .022); box(W, 0, 0, 1.70, .9, .78, .07, .02)
    b = [('#8fb9e0','#6f9fd0'),('#f0c25c','#e0a83e'),('#e58a90','#d57078')][v]; N = mat('#000', 1); fuzzy([ball(N,.46,-.40,1.88,.13,.15,.13), ball(N,.46,-.49,2.03,.105), ball(N,.46,-.20,1.86,.045,.17,.03,(.3,0,0))], FUR(*b), .014, 4); ball(FUR('#fff4e6','#f7e2cc'), .46, -.475, 1.87, .09, .08, .09); [ball(mat('#241a1e', .1, coat=1), .46+s*.052, -.575, 2.05, .017) for s in (-1,1)]; lathe(mat('#eda13a', .5), [(0,.075),(.028,0)], .46, -.585, 2.02, 10, (pi/2,0,0)); garland([(0,-.08,.1),(.06,-.08,.8),(-.04,-.08,1.55)], ('leaf','leafl',KS[v][0]), 70, .10, (.28,.44)); around([k+'+' for k in KS[v]], .1, .55, 22, (.5,.7), .8); foot(.35, 26)
@it
def swing(v, part):
    W = WOOD(v); H_ = 2.75; P = lambda s: (s*.98, 0, H_)
    if part != 'seat':
        for s in (-1,1): [tube(W, [(s*1.28,y,0),(s*.98,0,H_+.06)], .062) for y in (-.72,.72)]; tube(W, [(s*1.19,-.5,.85),(s*1.19,.5,.85)], .04)
        tube(W, [(-1.2,0,H_),(1.2,0,H_)], .075); garland([(-1.2,-.05,H_),(0,-.05,H_+.04),(1.2,-.05,H_)], ('leaf','leafl','leaf')+KS[v]+KS[v][:1], 250, .17, (.40,.62)); [garland([(s*1.03,-.12,H_-.4),(s*1.2,-.55,.7)], ('leaf','leafl','leaf',KS[v][0]), 60, .10, (.32,.5)) for s in (-1,1)]
        for s in (-1,1): L = {}; [L.setdefault(R.choice(('daisy+','lav+',KS[v][0]+'+','grass','grass2')), []).append(((s*1.28+R.gauss(0,.18), y+R.gauss(0,.16), -.04), up(.2), R.uniform(.45,.7), R.random()*6)) for y in (-.72,.72) for _ in range(12)]; [scatter(q, l) for q, l in L.items()]
        if not part: return
    RO = mat('#d9bd8c', .9, bump=.4, scale=40); [tube(RO, [(s*.62,0,H_-.05),(s*.62,0,.72)], .022) for s in (-1,1)]; box(W, 0, 0, .64, 1.5, .52, .09, .03); c = ['#eba8b4','#a9c4e2','#f3d692'][v]; box(mat(c, .9, bump=.2, scale=20), 0, 0, .73, 1.18, .44, .13, .06); box(mat('#fff6ea', .9, bump=.2, scale=20), -.28, .08, .84, .44, .16, .38, .075, (-.25,0,.12)); [garland([(s*.62,-.03,2.5),(s*.62,-.03,.8)], ('leaf','leafl','leafl')+KS[v][:2], 70, .055, (.24,.36)) for s in (-1,1)]
@it
def fount(v, part):
    S = [mat('#efe9df', .6, noise=.35, scale=4, c2='#cfc5b8', bump=.15), mat('#f3d9d6', .5, noise=.3, scale=4, c2='#e2b9b8', bump=.12), mat('#f0dfb6', .5, noise=.3, scale=4, c2='#d9bf86', bump=.12)][v]; A = mat('#8fd0dc', .06, noise=.4, scale=3, c2='#c6ecee', coat=1, bump=.12)
    lathe(S, [(1.22,0),(1.30,.06),(1.22,.14),(1.18,.36),(1.32,.46),(1.34,.54),(1.26,.58),(1.12,.56),(1.08,.30),(0,.28)], n=64); lathe(A, [(0,.47),(1.12,.47)], n=48); lathe(S, [(.34,.3),(.34,.42),(.22,.52),(.15,.72),(.20,.92),(.13,1.06),(.18,1.16),(.55,1.28),(.70,1.40),(.72,1.46),(.66,1.48),(.52,1.38),(0,1.34)], n=48); lathe(A, [(0,1.43),(.66,1.43)], n=40); lathe(S, [(.14,1.38),(.09,1.6),(.12,1.74),(.07,1.82),(.12,1.90),(.31,2.0),(.33,2.05),(.27,2.05),(0,1.98)], n=32); lathe(A, [(0,2.035),(.28,2.035)], n=24); ball(S, 0, 0, 2.16, .10, .10, .13)
    L = {}
    for i in range(46): a = TAU*i/46+R.gauss(0,.05); L.setdefault(R.choice(KS[v]+('leaf','leafl')), []).append(((math.cos(a)*1.30, math.sin(a)*1.30, .57), (math.cos(a)*.6, math.sin(a)*.6-.3, 1), R.uniform(.30,.44), a))
    for _ in range(12): a = R.random()*TAU; r = R.uniform(.45,1.0); L.setdefault(KS[v][0], []).append(((math.cos(a)*r, math.sin(a)*r, .48), (0,0,1), .28, a))
    [scatter(k, q) for k, q in L.items()]
@it
def tea(v, part):
    c = ['#e9a0b0','#9dbfe2','#f0cd80'][v]; W = WOOD(1); T = mat(c, .85, bump=.12, scale=24); CR = mat('#fffaf0', .85, bump=.12, scale=24); f = 26; n = 104
    lathe(W, [(0,0),(.3,0),(.3,.05),(.07,.1),(.05,.95),(0,.95)], n=20); lathe(CR, [(0,.98),(.80,.98),(.83,.95),(.86,.66)], n=n, wob=lambda a, t: 1+(.05*math.cos(a*13) if t > .9 else 0)); lathe(T, [(0,.99),(.55,.99),(.56,.985)], n=48); tube(W, [(0,.0,.95),(0,.0,3.0)], .035)
    # 양산
    for g in range(8):
        v_ = []; k = 9; a0 = TAU*g/8+TAU/16; [v_.append((math.cos(a0+TAU/8*j/6)*r*(1-.05*math.sin(pi*j/6)*t), math.sin(a0+TAU/8*j/6)*r*(1-.05*math.sin(pi*j/6)*t), 3.0-.62*t**1.9+.03)) for i in range(k) for j in range(7) for t in (i/(k-1),) for r in (1.55*t,)]; o = ob(mesh(v_, [(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(k-1) for j in range(6)]), (T, CR)[g%2]); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .015
        for j in range(3): a = a0+TAU/8*(j+.5)/3; ball((T, CR)[g%2], math.cos(a)*1.50, math.sin(a)*1.50, 2.39, .135, .03, .12, (0,0,a+pi/2), 14)
    ball(GOLD(), 0, 0, 3.07, .06)
    for s in (-1,1):
        x = s*1.28; lathe(W, [(0,.55),(.30,.55),(.32,.58),(.30,.61),(0,.61)], x, -.05, 0, 28); lathe(T, [(0,.61),(.25,.61),(.27,.65),(.2,.69),(0,.70)], x, -.05, 0, 28); [tube(W, [(x+math.cos(a)*.22,-.05+math.sin(a)*.22,.56),(x+math.cos(a)*.29,-.05+math.sin(a)*.29,0)], .025) for a in (.8,2.4,4,5.5)]; tube(W, [(x+s*.24,-.30,.6),(x+s*.33,-.30,1.15),(x+s*.36,-.05,1.36),(x+s*.33,.20,1.15),(x+s*.24,.20,.6)], .028); tube(W, [(x+s*.26,-.05,.6),(x+s*.35,-.05,1.33)], .02)
    P = mat('#fffdf8', .15, coat=1); lathe(P, [(0,1.0),(.10,1.0),(.17,1.08),(.17,1.18),(.10,1.26),(.05,1.27),(.05,1.29),(0,1.30)], -.30, -.12, 0, 28); ball(GOLD(), -.30, -.12, 1.325, .025); tube(P, [(-.15,-.14,1.10),(-.04,-.15,1.14),(.0,-.15,1.24)], .026); tube(P, [(-.46,-.12,1.2),(-.57,-.12,1.2),(-.57,-.12,1.08),(-.46,-.12,1.08)], .014)
    for x, y in ((.12,-.52),(-.52,.32),(.58,.12)): lathe(P, [(0,1.0),(.13,1.005),(.14,1.015),(.04,1.015),(.055,1.03),(.085,1.11),(.075,1.11),(.05,1.04)], x, y, 0, 24); ball(mat('#b9793f', .2), x, y, 1.09, .07, .07, .008)
    lathe(P, [(0,1.0),(.05,1.0),(.03,1.07),(.22,1.10),(.23,1.115),(0,1.105)], .30, -.18, 0, 32); lathe(mat('#fdf0dc', .7), [(0,1.11),(.16,1.11),(.16,1.24),(.15,1.255),(0,1.255)], .30, -.18, 0, 32); lathe(mat(c, .5), [(.0,1.265),(.15,1.265),(.166,1.25),(.166,1.22)], .30, -.18, 0, 48, wob=lambda a, t: 1+.03*math.cos(a*9)*(t > .9)); [ball(mat('#d8405a', .25, coat=1), .30+math.cos(a)*.10, -.18+math.sin(a)*.10, 1.285, .03) for a in [TAU*i/6 for i in range(6)]]
    garland([(-1.5,-.1,2.42),(-1,-1.12,2.42),(0,-1.52,2.42),(1,-1.12,2.42),(1.5,-.1,2.42)], ('leafl',KS[v][0],KS[v][1]), 34, .05, (.24,.34)); foot(1.3, 46, .5); around(('daisy+','lav+','daisyp+'), 1.2, 1.7, 26, (.4,.6), .6)
@it
def pond(v, part):
    w = lambda a: 1+.10*math.sin(a*2+.6)+.07*math.sin(a*3+1.9); n = 34; RX, RY = 2.0, 1.15; lathe(mat('#5f9fa6', .04, noise=.6, scale=1.4, c2='#a5dbd6', coat=1, bump=.10), [(0,.05),(1,.05)], n=60, wob=lambda a, t: w(a)).scale = (RX, RY, 1); S = STN()
    for i in range(n): a = TAU*i/n; r = w(a)*R.uniform(1.0,1.07); stone(S, math.cos(a)*RX*r, math.sin(a)*RY*r, .05, R.uniform(.19,.30), R.uniform(.15,.22), R.uniform(.12,.20), a+pi/2)
    G = mat('#6fae62', .5, noise=.4, scale=3, c2='#9ccc7a')
    for x, y, r in ((-.9,.25,.34),(-.35,-.35,.28),(.75,.15,.38),(1.15,-.35,.24),(-1.25,-.25,.22),(.2,.5,.22)):
        a0 = R.random()*6; ob(mesh([(0,0,0)]+[(math.cos(a0+.3+(TAU-.6)*i/24)*r, math.sin(a0+.3+(TAU-.6)*i/24)*r, .012) for i in range(25)], [(0,i+1,i+2) for i in range(24)]), G, (x,y,.075))
    c = [('#e88aa6','#ffe6ee'),('#f2e3d6','#fffdf8'),('#ecb65e','#fff0c0')][v]; lo = fuse([(petals([dict(n=8,L=.34,W=.09,tip='point',up=.35,curl=-.4,cup=.6,c=c),dict(n=8,L=.31,W=.085,tip='point',up=.75,curl=-.3,cup=.6,a=.4,c=c),dict(n=6,L=.26,W=.075,tip='point',up=1.15,curl=-.2,cup=.6,a=.2,c=c)]), Matrix.Identity(4)), (petals([dict(n=9,L=.07,W=.02,up=.9,c=('#e8a92e','#ffd968'))]), Matrix.Translation((0,0,.04)))]); scatter(lo, [((-.9,.25,.10),(0,-.1,1),1.0,0),((.78,.12,.10),(.05,-.1,1),1.15,1),((-.32,-.36,.10),(0,-.1,1),.72,2)])
    K = mat('#f08a4a', .3, noise=.7, scale=3, c2='#fff3e2', coat=1)
    for x, y, a in ((.15,-.15,.5),(.42,-.62,2.8)): ball(K, x, y, .055, .19, .065, .03, (0,0,a)); ob(mesh([(0,0,0),(.13,.07,0),(.13,-.07,0)], [(0,1,2)]), K, (x+math.cos(a)*.17, y+math.sin(a)*.17, .06), (0,0,a))
    cond = lambda x, y: y > .1 or abs(x) > 1.6; around(('fern','grass','lav+','bell+','grass2',KS[v][1]+'+'), 2.05, 2.45, 90, (.42,.72), .60, .1, cond); foot(2.15, 50, .60)
    for i in range(7): x = -1.6+i*.13+R.gauss(0,.04); y = 1.05+R.gauss(0,.08); h = R.uniform(.9,1.35); tube(mat('#7fae5e', .7), [(x,y,0),(x+.03,y,h)], .014); lathe(mat('#8a5a36', .9), [(0,0),(.035,.01),(.035,.2),(0,.22)], x+.03, y, h-.05, 10)
@it
def cart(v, part):
    c = ['#dd8c9c','#86b7a4','#a99ad6'][v]; W = mat(c, .6, noise=.35, scale=6, c2='#f7ebe0', bump=.2); B = WOOD(0); 
    for y in (-.46,.46): [box(W, 0, y, .62+i*.17, 1.75, .06, .155, .02) for i in range(3)]
    for x in (-.86,.86): [box(W, x, 0, .62+i*.17, .06, .9, .155, .02) for i in range(3)]
    box(B, 0, 0, .56, 1.8, .98, .08, .02); [box(B, x, y, .55, .09, .09, .72, .02) for x in (-.88,.88) for y in (-.49,.49)]
    for x in (-.52,.52):
        for y in (-.60,.60): lathe(B, [(.33,-.05),(.42,-.05),(.42,.05),(.33,.05),(.33,-.05)], x, y, .42, 32, (pi/2,0,0)); lathe(B, [(0,-.08),(.08,-.08),(.08,.08),(0,.08)], x, y, .42, 16, (pi/2,0,0)); [box(B, x+math.cos(a)*.21, y, .42+math.sin(a)*.21-.02, .30, .05, .045, .01, (0,-a,0)) for a in [pi*i/4 for i in range(8)]]
    [tube(B, [(.85,y,.72),(1.5,y*.9,.95),(1.85,y*.8,1.0)], .035) for y in (-.36,.36)]; tube(B, [(1.85,-.3,1.0),(1.85,.3,1.0)], .035); L = {}; ks = [('rosep','cherryw','lav','daisy','rosew','tulipp'),('sun','lily','daisy','tulipy','lav'),('bell','lilac','tulip','cherryw','rosep')][v]
    for _ in range(270): x, y = R.uniform(-.78,.78), R.uniform(-.38,.38); L.setdefault(R.choice(ks), []).append(((x, y, .82), (x*.35, y*.7-.12, 1), R.uniform(.52,.80), R.uniform(-.5,.5)))
    [scatter(k+'+', q) for k, q in L.items()]; garland([(-.85,-.52,1.08),(0,-.55,1.02),(.85,-.52,1.08)], ('leaf','leafl',ks[0],ks[1]), 90, .10, (.34,.48)); foot(1.0, 50, .65)
@it
def fence(v, part):
    W = [WOOD(1), mat('#f3cfd2', .6, noise=.25, c2='#fbe8e4'), mat('#cfe0e6', .6, noise=.25, c2='#eef5f4')][v]; k = KS[v]; pt = PT[-1]; gx = min(PT, key=lambda p: abs(p[1]+7.75))[0]
    for s in (-1,1):
        x0 = gx+s*1.05; xs = [x0+s*i*.40 for i in range(16)]
        for i, x in enumerate(xs): z = hz(x, -7.75)-.05; big = i == 0; w = .13 if big else .10; h = 1.15 if big else .86+.05*math.sin(i*1.3); box(W, x, 0, z, w*1.7, .07 if not big else .2, h, .025); (ball(W, x, 0, z+h+.10, .13) if big else ball(W, x, 0, z+h, .085, .035, .09))
        for zz in (.28,.62): tube(W, [(x, .05, hz(x,-7.75)+zz) for x in (xs[0],xs[5],xs[10],xs[-1])], .035)
        garland([(x, -.06, hz(x,-7.75)+.50+.18*math.sin(i*1.1)) for i, x in enumerate(xs)], ('leaf','leafl','leaf')+k, 460, .20, (.28,.44)); L = {}
        for _ in range(130): x = R.uniform(min(xs), max(xs)); L.setdefault(R.choice((k[0]+'+',k[1]+'+','daisy+','lav+','grass','grass2')), []).append(((x, R.uniform(-.55,-.1), hz(x,-7.9)-.05), up(.18), R.uniform(.38,.62), R.random()*6))
        [scatter(q, l) for q, l in L.items()]
@it
def tree(v, part):
    B = mat('#8f6a50', .9, noise=.6, scale=6, c2='#6a4a38', bump=.6); tube(B, [(0,0,-.1),(.1,0,.9),(-.08,0,1.9),(.05,0,2.9)], .23, rad=[1.5,1.0,.85,.6]); [tube(B, [(0,0,1.7),(x*.5,y,2.4),(x,y,3.2)], .12, rad=[1,.8,.4]) for x, y in ((-1.1,0),(1.1,.1),(.3,-.7))]; [tube(B, [(0,0,.15),(math.cos(a)*.35,math.sin(a)*.35,.05),(math.cos(a)*.65,math.sin(a)*.65,-.1)], .10, rad=[1,.8,.3]) for a in (.3,1.9,3.4,5)]
    lf, fl, co = [('leafp',('cherry','cherryw','cherry'),'#d98aa2'),('leafv',('lilac','lilac','bell'),'#9a82cc'),('leafy',('tulipy','daisy','sun'),'#d9a64a')][v]; cloud([(0,0,3.9,1.25),(-1.15,-.05,3.35,.95),(1.15,.05,3.4,.98),(-.55,-.55,3.05,.80),(.6,-.6,3.1,.82),(-.6,.2,4.45,.85),(.65,.1,4.5,.86),(0,.0,5.0,.72),(-1.65,0,3.0,.55),(1.7,0,3.05,.55)], lf, 62, 1.0, co, fl, .42, .56); L = {}
    for _ in range(80): a = R.random()*TAU; r = R.uniform(.2,1.7); L.setdefault(lf, []).append(((math.cos(a)*r, math.sin(a)*r*.8, .06), up(.3), R.uniform(.3,.55), a))
    [scatter(k, q) for k, q in L.items()]; foot(.5, 40); around(('daisy+','lav+'), .5, 1.1, 24, (.4,.6))
@it
def gaz(v, part):
    W = WOOD(1); c = ['#de8f9c','#8db0d6','#b3a2dc'][v]; n = 8; r = 1.55; h = 2.15; lathe(STN(), [(0,.24),(1.85,.24),(1.88,.2),(1.88,0)], n=n); lathe(WOOD(0), [(0,.28),(1.72,.28),(1.74,.24)], n=n); A = [TAU*(i+.5)/n for i in range(n)]
    for i, a in enumerate(A):
        x, y = math.cos(a)*r, math.sin(a)*r; lathe(W, [(.11,.26),(.11,.42),(.07,.48),(.06,h),(.10,h+.08),(.12,h+.2),(0,h+.2)], x, y, 0, 16); b = A[(i+1)%n]; X, Y = math.cos(b)*r, math.sin(b)*r; tube(W, [(x,y,h+.12),(X,Y,h+.12)], .07)
        if i != 5: [tube(W, [(x,y,z),(X,Y,z)], .035) for z in (.50,.98)]; [tube(W, [(x+(X-x)*t,y+(Y-y)*t,.5),(x+(X-x)*t,y+(Y-y)*t,.98)], .02) for t in (.2,.35,.5,.65,.8)]
        garland([(x,y,h),((x+X)/2,(y+Y)/2,h-.24),(X,Y,h)], ('leaf','leafl')+KS[v][:2], 46, .07, (.30,.46), (x*.4,y*.4-.6,.3))
    tl = raw(box(mat(c, .7, vary=.35, noise=.25, c2='#f6ddd8'), 0, 0, 0, .27, .34, .045, .02))[0]; lathe(mat(c, .8), [(1.92,h+.16),(.08,h+1.40),(0,h+1.40)], n=48)
    for q in range(10):
        t = q/10; rr = 1.95-1.78*t; zz = h+.20+1.25*t; k = max(6, int(TAU*rr/.27))
        for i in range(k): a = TAU*(i+.5*(q%2))/k; o = ob(tl, None, (math.cos(a)*rr, math.sin(a)*rr, zz), smooth=False); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Quaternion((0,0,1), a+pi/2) @ Quaternion((1,0,0), .60)
    lathe(W, [(.16,h+1.36),(.12,h+1.5),(.05,h+1.56),(.09,h+1.66),(.02,h+1.86),(0,h+1.88)], n=20); around([KS[v][0]+'+','lav+','daisy+','leaf'], 1.9, 2.3, 100, (.5,.8), 1, 0, lambda x, y: not (y < -1.2 and abs(x) < .9)); foot(1.95, 50); lathe(WOOD(0), [(0,.66),(.36,.66),(.36,.62),(0,.62)], 0, 0, 0, 24); tube(W, [(0,0,.28),(0,0,.64)], .05); L = [((R.gauss(0,.1),R.gauss(0,.1),.68), up(.4), .42, 1) for _ in range(6)]; scatter(KS[v][0]+'+', L)
@it
def ball_(v, part):
    c = [('#e8909e','#fff1e4'),('#8fb6dc','#fff2c8'),('#b6a3de','#ffe1e4')][v]; n = 96; pr = [(0,2.7),(.35,2.68),(.80,2.5),(1.12,2.15),(1.25,1.70),(1.18,1.25),(.92,.80),(.60,.42),(.36,.18),(.34,.15)]; M = [mat(q, .55, noise=.12, scale=3, c2='#ffffff') for q in c]; o = lathe(M[0], pr, n=n, wob=lambda a, t: 1-.035*abs(math.cos(a*6))); o.data.materials.append(M[1]); [setattr(p, 'material_index', int((i%n)/n*12)%2) for i, p in enumerate(o.data.polygons)]; s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
    lathe(mat('#e2b45c', .4, metal=.8), [(.36,.13),(.385,.14),(.385,.20),(.36,.21)], n=40); K = mat('#c08a55', .85, noise=.6, scale=16, c2='#8e5f38', bump=.7); lathe(K, [(0,-.95),(.25,-.95),(.29,-.88),(.33,-.55),(.29,-.55),(.24,-.86)], n=28); lathe(mat('#8e5f38', .8), [(.29,-.56),(.35,-.56),(.35,-.50),(.29,-.50)], n=28); [tube(mat('#a8815a', .9), [(math.cos(a)*.33,math.sin(a)*.33,-.52),(math.cos(a)*.35,math.sin(a)*.35,.16)], .012) for a in [TAU*i/6 for i in range(6)]]
    garland([(math.cos(a)*1.10,math.sin(a)*1.10,1.02+.10*math.cos(a*12)) for a in [pi+pi*i/24 for i in range(25)]], ('leafl','leaf')+KS[v][:2], 90, .05, (.34,.5)); L = {}; [L.setdefault(R.choice(KS[v]+('leaf',)), []).append(((math.cos(a)*.31, math.sin(a)*.31, -.48), (math.cos(a), math.sin(a)-.4, .8), .34, a)) for a in [TAU*i/18 for i in range(18)]]; [scatter(k, q) for k, q in L.items()]
ITEM['ball'] = ITEM.pop('ball_')
