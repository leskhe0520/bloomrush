"""내 방 소품. 모양 v 0~2 (0 장미, 1 하늘, 2 꿀)"""
ROOM = {}
def wire(g): globals().update({k: v for k, v in g.items() if k not in ('ROOM', 'RPOS', 'wire')})
def it(f): ROOM[f.__name__.rstrip('_')] = f; return f
import math
pi = math.pi
# 자리 (x, y, z, 돌림)
RPOS = dict(rug=(.15,-2.75,0,0), bed=(-1.95,.75,0,0), curtain=(-.12,2.92,0,0), lights=(0,2.7,0,0), frames=(-2.3,2.95,0,0), plant=(.95,2.15,0,0), lamp=(-2.95,-1.15,0,0), table=(.1,-2.7,0,0), vanity=(-2.35,-2.75,0,.85), sofa=(2.05,-2.75,0,-.95), shelf=(2.88,.25,0,-1.2), cat=(.1,-6.0,0,.2),
  teddy=(-.4,-.35,0,.25), gram=(2.6,-1.15,0,-.6), fire=(2.25,2.66,0,0), egg=(1.75,-5.35,0,-.35), piano=(-1.55,-5.55,0,.5), canopy=(-1.95,.75,0,0), chand=(.1,-.9,0,0), aqua=(-.35,2.35,0,0), rose=(.95,-4.35,0,0))
C3 = [('#e59aa8','#fbe3e2','#c96f82'), ('#9dbbe0','#e6eef8','#6d93c6'), ('#ecc479','#fdf1d6','#d39f48')]
CL = lambda c, b=.25: mat(c, .92, noise=.18, scale=9, c2='#ffffff', bump=b)
FK = [('rosep','cherryw','rose'), ('bell','lilac','daisy'), ('sun','tulipy','daisy')]
WH = lambda: mat('#fbf4e8', .5, noise=.15, scale=5, c2='#eadcc6'); OAK = lambda: mat('#c4956a', .55, noise=.5, scale=5, c2='#9b6d46', bump=.15); GLD = lambda: mat('#e2b45c', .28, metal=1)
def puff(m, x, y, z, w, d, h, rot=(0,0,0)):
    o = box(m, x, y, z, w, d, h, min(w,d,h)*.42, rot); o.modifiers['b'].segments = 6; s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1; return o
def bunch(ks, x, y, z, n, r, s=(.3,.45), pl=''):
    L = {}; [L.setdefault(R.choice(ks), []).append(((x+R.gauss(0,r), y+R.gauss(0,r), z+abs(R.gauss(0,r*.4))), up(.45), R.uniform(*s), R.random()*6)) for _ in range(n)]; [scatter(k+pl, q) for k, q in L.items()]
@it
def rug(v):
    a, b, c = C3[v]
    for r, z, m in ((1.72,.012,a),(1.58,.022,b),(1.18,.030,a),(1.06,.038,b)): lathe(CL(m,.5), [(0,z),(r-.03,z),(r,z*.5),(r,0)], n=80, wob=lambda q, t, r=r: 1+(.028*math.cos(q*16) if r > 1.6 else 0))
    for i in range(14): q = TAU*i/14; ob(FLW[FK[v][i%2]], None, (math.cos(q)*1.36, math.sin(q)*1.36, .05), (0,0,q), (.42,.42,.10))
    ob(FLW[FK[v][0]], None, (0,0,.05), (0,0,0), (1.1,1.1,.14))
@it
def bed(v):
    a, b, c = C3[v]; W = WH(); box(W, 0, 0, .18, 2.0, 2.9, .20, .05); [box(W, x, y, 0, .13, .13, .3, .03) for x in (-.9,.9) for y in (-1.35,1.35)]
    n = 18; pr = [(-1.05,0),(1.05,0)]+[(math.cos(pi*i/n)*1.05, .95+math.sin(pi*i/n)*.62) for i in range(n+1)]; k = len(pr); bevel(ob(mesh([(p[0], y, p[1]) for y in (1.36,1.50) for p in pr], [list(range(k)), list(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]), W, smooth=False), .03); lathe(CL(b,.3), [(0,0),(.72,0),(.80,.05),(.72,.10),(0,.13)], 0, 1.36, 1.05, 40, (pi/2,0,0)).scale = (1,1,.62); [ball(GLD(), math.cos(q)*.45, 1.25, 1.05+math.sin(q)*.27, .035) for q in [TAU*i/6 for i in range(6)]]
    puff(CL('#fffaf2'), 0, 0, .36, 1.94, 2.75, .34); puff(CL(b,.4), 0, -.38, .50, 2.10, 2.05, .32); puff(CL(a,.4), 0, -.95, .62, 2.16, .95, .24)
    for i in range(11): puff(CL(b,.3), -.96+i*.192, -1.46, .30, .22, .10, .42)
    for x, y, z, m, w in ((-.5,1.02,.66,'#fffaf2',.86),(.5,1.02,.66,'#fffaf2',.86),(-.36,.72,.72,a,.62),(.38,.72,.72,b,.62)): puff(CL(m), x, y, z, w, .24, .50, (-.5,0,R.gauss(0,.05)))
    ball(CL(c), 0, .52, .84, .19, .15, .15); L = {}; [L.setdefault(R.choice(FK[v][:2]), []).append(((R.uniform(-.9,.9), R.uniform(-1.3,0), .87), (0,0,1), .17, R.random()*6)) for _ in range(20)]; [scatter(k, q) for k, q in L.items()]
@it
def curtain(v):
    a, b, c = C3[v]; tube(GLD(), [(-1.75,-.13,3.86),(1.75,-.13,3.86)], .035); [ball(GLD(), s*1.78, -.13, 3.86, .075) for s in (-1,1)]
    for s in (-1,1):
        V = []; n, m = 60, 26
        for j in range(m+1):
            t = j/m; z = 3.84-t*3.72; tie = math.exp(-((z-1.75)/.42)**2); w = .78*(1-.62*tie)+.10*t
            for i in range(n+1): u = i/n; x = s*(1.72-u*w-(0 if tie < .01 else .0)); V.append((x, -.13-.075*(1-.5*tie)*math.sin(u*TAU*6.5)-.02, z))
        o = ob(mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]), mat(a, .85, noise=.12, scale=20, c2='#ffffff', trans=.35)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .012; lathe(CL(c), [(.17,-.05),(.20,0),(.17,.05)], s*1.57, -.15, 1.75, 24).scale = (1,.6,1); ob(FLW[FK[v][0]], None, (s*1.52, -.31, 1.75), (pi/2,0,0), .5)
    V = []; n = 90
    for j in range(9):
        t = j/8
        for i in range(n+1): u = i/n; V.append((-1.75+3.5*u, -.24-.05*math.sin(u*TAU*13)*(.4+t), 3.96-t*(.42+.16*abs(math.sin(u*pi*5)))))
    q = ob(mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(8) for i in range(n)]), CL(b,.1)).modifiers.new('s', 'SOLIDIFY'); q.thickness = .012
@it
def lights(v):
    G = mat(['#ffdca0','#fff0c8','#ffcf8a'][v], .3, glow=7); W = mat('#6f8a5c', .8)
    for y, s0 in ((-.30,1.0),(-2.30,1.0)):
        for a, b in (((-3.3,5.02),(-1.1,5.02)),((-1.1,5.02),(1.1,5.02)),((1.1,5.02),(3.3,5.02))):
            P = [(a[0]+(b[0]-a[0])*t, y, a[1]+(b[1]-a[1])*t-.55*math.sin(pi*t)) for t in [i/12 for i in range(13)]]; tube(W, P, .012)
            for i in range(1,12): p = P[i]; ball(G, p[0], p[1]-.02, p[2]-.09, .052, .052, .068, n=12); ball(GLD(), p[0], p[1]-.02, p[2]-.02, .025, n=8)
            L = {}; [L.setdefault(R.choice(('leafl','leaf',FK[v][0],FK[v][1])), []).append(((p[0]+(q[0]-p[0])*.5, y, p[2]+(q[2]-p[2])*.5), (R.gauss(0,.5),-1,.3), .30, R.random()*6)) for p, q in zip(P, P[1:])]; [scatter(k, q) for k, q in L.items()]
@it
def frames(v):
    F = [GLD(), WH(), OAK()][v]
    for i, (x, z, w, h, k) in enumerate(((-.38,2.02,.62,.80,FK[v][0]),(.40,2.10,.56,.56,FK[v][1]),(.36,2.80,.62,.80,FK[v][2]),(-.36,3.0,.52,.52,'cherryw'))):
        box(F, x, -.03, z, w, .06, h, .02); box(mat('#fffaf0', .9), x, -.065, z+.05, w-.10, .02, h-.10, .004); s = min(w,h)*.80; ob(FLW[k], None, (x, -.085, z+h/2), (pi/2,0,0), (s,s,s*.35)); [ob(FLW['leafl'], None, (x+s*.2*q, -.08, z+h/2-s*.42), (pi/2,0,q), (.5,.5,.2)) for q in (-1,1)]
@it
def plant(v):
    P = [mat('#e7a7a0', .6), mat('#a9bfd8', .6), mat('#f3e6cc', .6)][v]; lathe(P, [(0,0),(.22,0),(.28,.10),(.31,.42),(.34,.46),(.34,.52),(.28,.52),(.27,.44),(0,.42)], n=36); G = ('#2f7a4c','#7dbb6a'); L = []
    for i in range(17): a = i*2.4; h = .75+.07*i; q = .22+.025*i; tube(mat('#5d9a58', .7), [(0,0,.42),(math.cos(a)*q*.3,math.sin(a)*q*.3,h*.7),(math.cos(a)*q,math.sin(a)*q,h)], .013); L.append((petals([dict(n=1,L=.50+.012*i,W=.17,tip='point',up=.35,curl=1.1,cup=.35,a=a,c=G)], (8,5)), Matrix.Translation((math.cos(a)*q, math.sin(a)*q, h))))
    ob(fuse(L), None); bunch(('leaf','leafl'), 0, 0, .45, 22, .10, (.4,.6)); [ob(FLW[FK[v][0]], None, (math.cos(a)*.30, math.sin(a)*.30-.03, .56), (.5*math.sin(a)+.6,0,a), .34) for a in (4,4.7,5.4)]
@it
def lamp(v):
    a, b, c = C3[v]; M = [GLD(), WH(), OAK()][v]; lathe(M, [(0,0),(.27,0),(.27,.05),(.05,.09),(.03,.14),(.03,2.0),(0,2.0)], n=32); G = mat(a, .9, noise=.3, c2='#fff6e0', glow=.75); lathe(G, [(.20,2.42),(.27,2.25),(.42,1.80)], n=64, wob=lambda q, t: 1+.03*math.cos(q*18)*t); lathe(G, [(.41,1.80),(.26,2.25),(.19,2.42)], n=40); ball(mat('#ffe9b8', .3, glow=9), 0, 0, 1.98, .10); [ball(mat(c, .6), math.cos(q)*.42, math.sin(q)*.42, 1.755, .026, n=8) for q in [TAU*i/26 for i in range(26)]]; L = {}
    for i in range(26): t = i/26; q = t*TAU*4; L.setdefault(('leafl','leaf',FK[v][0])[i%3], []).append(((math.cos(q)*.05, math.sin(q)*.05, .15+t*1.55), (math.cos(q),math.sin(q),.5), .26, q))
    [scatter(k, q) for k, q in L.items()]
@it
def table(v):
    W = WH(); a, b, c = C3[v]; lathe(W, [(0,.50),(.72,.50),(.75,.53),(.72,.565),(0,.565)], n=64); lathe(W, [(.05,0),(.07,.05),(.05,.25),(.09,.48),(0,.48)], n=20); [tube(W, [(0,0,.16),(math.cos(q)*.24,math.sin(q)*.24,.10),(math.cos(q)*.42,math.sin(q)*.42,.02)], .03) for q in (.5,2.6,4.7)]; lathe(CL('#fffaf0',.4), [(0,.572),(.40,.572),(.42,.568)], n=60, wob=lambda q, t: 1+.05*math.cos(q*12)*t)
    P = mat('#fffdf8', .15, coat=1); lathe(P, [(0,.575),(.07,.575),(.12,.65),(.12,.74),(.05,.80),(0,.82)], -.30, -.05, 0, 28); ball(GLD(), -.30, -.05, .835, .02); tube(P, [(-.20,-.05,.66),(-.12,-.05,.70),(-.09,-.05,.77)], .02); tube(P, [(-.41,-.05,.74),(-.49,-.05,.73),(-.48,-.05,.64),(-.41,-.05,.64)], .011)
    for x, y in ((-.05,-.42),(.42,-.28)): lathe(P, [(0,.572),(.10,.575),(.11,.585),(.03,.585),(.045,.60),(.07,.66),(.06,.66)], x, y, 0, 24); ball(mat('#b9793f', .2), x, y, .645, .055, .055, .007)
    lathe(P, [(0,.575),(.05,.58),(.03,.66),(.23,.69),(.24,.70),(0,.70)], .18, .12, 0, 40); lathe(mat('#fdf0dc', .7), [(0,.70),(.18,.70),(.18,.86),(0,.87)], .18, .12, 0, 40); lathe(mat(a, .45), [(0,.885),(.17,.885),(.188,.86),(.188,.80)], .18, .12, 0, 60, wob=lambda q, t: 1+.03*math.cos(q*10)*(t > .9)); [ball(mat('#d8405a', .25, coat=1), .18+math.cos(q)*.12, .12+math.sin(q)*.12, .905, .032) for q in [TAU*i/7 for i in range(7)]]; ob(FLW[FK[v][0]], None, (.18,.12,.89), (0,0,0), .3)
    lathe(mat('#cfe0e6', .1, coat=1), [(0,.575),(.06,.575),(.08,.66),(.05,.78),(.06,.80),(0,.80)], -.10, .36, 0, 24); bunch(FK[v][:2]+('leafl',), -.10, .36, .82, 26, .075, (.24,.34))
@it
def vanity(v):
    W = WH(); a, b, c = C3[v]; box(W, 0, 0, .74, 1.55, .58, .07, .025); [box(W, x, y, 0, .08, .08, .75, .02) for x in (-.68,.68) for y in (-.2,.2)]; box(W, 0, .02, .54, 1.45, .50, .20, .02)
    for x in (-.48,0,.48): box(mat(b, .55), x, -.245, .575, .42, .02, .14, .012); ball(GLD(), x, -.27, .645, .026)
    n = 40; F = [(math.cos(TAU*i/n)*.42, .20, 1.46+math.sin(TAU*i/n)*.52) for i in range(n+1)]; tube(GLD(), F, .038); lathe(mat('#dfe9ee', .05, metal=.9), [(0,0),(1,0)], 0, .19, 1.46, 48, (pi/2,0,0)).scale = (.41,.51,1); [ob(FLW[FK[v][i%2]], None, (math.cos(q)*.44, .14, 1.46+math.sin(q)*.54), (pi/2,0,q), .30) for i, q in enumerate([1.1,1.45,1.8,2.1,-.6,-.9])]; box(W, 0, .2, .80, .5, .14, .16, .03)
    for x, h, m in ((-.55,.20,a),(-.42,.13,c),(-.62,.10,b)): lathe(mat(m, .12, coat=1), [(0,.81),(.05,.81),(.055,.81+h*.6),(.02,.81+h*.8),(.02,.81+h),(0,.81+h)], x, -.05+R.gauss(0,.05), 0, 20); ball(GLD(), x, -.05, .82+h, .025, n=10)
    lathe(mat('#fffdf8', .2, coat=1), [(0,.81),(.10,.81),(.10,.87),(.11,.88),(0,.90)], .45, -.1, 0, 28); lathe(mat('#cfe0e6', .1, coat=1), [(0,.81),(.055,.81),(.07,.90),(.05,1.0),(0,1.0)], .62, .08, 0, 20); bunch(FK[v]+('leafl',), .62, .08, 1.03, 22, .06, (.22,.32))
    puff(CL(a,.35), 0, -.72, .38, .62, .52, .18); lathe(W, [(0,.36),(.27,.36),(.27,.40),(0,.40)], 0, -.72, 0, 32); [tube(W, [(math.cos(q)*.2,-.72+math.sin(q)*.18,.37),(math.cos(q)*.25,-.72+math.sin(q)*.23,0)], .028) for q in (.8,2.4,3.9,5.5)]
@it
def sofa(v):
    a, b, c = C3[v]; M = CL(a, .3); puff(M, 0, 0, .18, 1.62, .95, .32); puff(M, 0, .40, .30, 1.68, .30, .82, (-.10,0,0)); [puff(M, s*.80, .0, .20, .28, .98, .55) for s in (-1,1)]; [puff(CL(b,.35), s*.33, -.06, .44, .66, .80, .20) for s in (-1,1)]; [lathe(OAK(), [(0,0),(.035,0),(.05,.2),(0,.2)], x, y, 0, 14) for x in (-.7,.7) for y in (-.36,.36)]
    puff(CL('#fffaf2'), -.42, .20, .62, .46, .18, .42, (-.3,0,.2)); puff(CL(c), .40, .20, .62, .44, .18, .40, (-.3,0,-.2)); ob(FLW[FK[v][0]], None, (-.42,.07,.86), (1.25,0,.2), .42); puff(CL('#fff6ea',.6), .80, -.10, .70, .36, .62, .08)
@it
def shelf(v):
    W = [WH(), WH(), OAK()][v]; w, h = 1.75, 2.35; box(W, 0, .17, 0, w, .04, h, .01); [box(W, s*(w/2-.03), 0, 0, .06, .40, h, .02) for s in (-1,1)]; [box(W, 0, 0, z, w, .40, .05, .015) for z in (.02,.60,1.18,1.76,2.32)]; box(W, 0, 0, 2.36, w+.12, .46, .06, .02); BK = ['#d98c98','#8fb0d4','#eac07a','#8fb8a0','#b7a3d6','#f2e4cf','#c9776a','#7f9cc0']
    for z in (.08,.66,1.24,1.82):
        x = -w/2+.10; gap = R.uniform(.3,1.0)
        while x < w/2-.16:
            if gap < x+w/2 < gap+.34: x += .36; continue
            t = R.uniform(.045,.085); hh = R.uniform(.28,.42); box(mat(R.choice(BK), .7, noise=.15, c2='#ffffff'), x+t/2, -.02, z, t-.006, .27, hh, .008, (0, .0 if R.random() < .9 else .12, 0)); x += t
        gx = -w/2+gap+.17; q = int(z*10)%4
        if q == 0: lathe(mat('#f3e6cc', .5), [(0,z),(.07,z),(.10,z+.12),(0,z+.12)], gx, -.02, 0, 20); bunch(('leafl','leaf',FK[v][0]), gx, -.02, z+.15, 22, .06, (.26,.36))
        elif q == 1: ball(GLD(), gx, -.02, z+.17, .10); lathe(GLD(), [(0,z),(.07,z),(.02,z+.05),(0,z+.07)], gx, -.02, 0, 16)
        else: lathe(mat(C3[v][0], .15, coat=1), [(0,z),(.06,z),(.09,z+.10),(.03,z+.20),(.045,z+.25),(0,z+.25)], gx, -.02, 0, 24)
    lathe(mat('#e7d3b8', .8, bump=.4, scale=30), [(0,2.42),(.16,2.42),(.20,2.62),(0,2.62)], -.45, 0, 0, 28); L = {}
    for _ in range(90): t = R.random(); L.setdefault(R.choice(('leaf','leafl')), []).append(((-.45+R.gauss(0,.16+.10*t), -.16-.10*t+R.gauss(0,.05), 2.66-t*.75), (R.gauss(0,.4),-1,.3), R.uniform(.28,.42), R.random()*6))
    [scatter(k, q) for k, q in L.items()]; bunch(FK[v][:2], .45, 0, 2.52, 26, .11, (.32,.46))
@it
def cat(v):
    a, b, c = C3[v]; K = mat('#c79a66', .85, noise=.6, scale=16, c2='#98693f', bump=.8); lathe(K, [(0,0),(.62,0),(.72,.08),(.74,.22),(.66,.27),(.60,.20),(.56,.08),(0,.06)], n=56); puff(CL(b,.4), 0, 0, .06, 1.15, 1.15, .20); f = [('#fffaf2','#f1e2d2'),('#a3a6b6','#8d90a2'),('#eeb06e','#e19a54')][v]; m = FUR(*f); N = mat('#000', 1)
    fuzzy([ball(N,.08,.10,.30,.36,.31,.19), ball(N,-.24,-.12,.34,.20,.185,.17)]+[lathe(N, [(0,0),(.075,0),(.055,.07),(0,.15)], -.24+s*.115, -.08, .46, 14, (0,s*.25,0)) for s in (-1,1)]+[tube(N, [(.38,.18,.25),(.46,-.08,.24),(.28,-.28,.25),(.05,-.33,.26),(-.08,-.30,.27)], .065)]+[ball(N,-.10,-.28,.23,.10,.07,.05)], m, .022, 6)
    for s in (-1,1): tube(mat('#4a3230', .8), [(-.24+s*.105,-.292,.355),(-.24+s*.075,-.303,.34),(-.24+s*.04,-.300,.355)], .007); ball(mat('#f3a9ae', .9), -.24+s*.12, -.27, .30, .03, .014, .018)
    ball(mat('#e58a98', .5), -.24, -.306, .315, .017, .013, .012); lathe(mat(c, .5), [(.13,-.02),(.15,0),(.13,.02)], -.20, -.06, .25, 24, (0,-.35,0)); ball(CL(c,.6), .62, -.62, .13, .13); tube(mat(c, .9), [(.62,-.70,.03),(.40,-.84,.015),(.10,-.76,.015),(-.20,-.88,.015)], .012)
@it
def teddy(v):
    f = [('#d8a878','#c8935f'),('#f3e3cf','#e8d2b8'),('#b98d6a','#a57853')][v]; m = FUR(*f); N = mat('#000', 1); L = FUR('#fff1df', '#f3dcc0'); a, b, c = C3[v]
    fuzzy([ball(N,0,0,.42,.36,.32,.38), ball(N,0,-.03,.98,.33,.30,.29)]+[ball(N,s*.25,.02,1.21,.12,.07,.12) for s in (-1,1)]+[ball(N,s*.36,-.12,.54,.12,.15,.23,(0.5,s*-.5,0)) for s in (-1,1)]+[ball(N,s*.23,-.36,.15,.145,.24,.145) for s in (-1,1)], m, .028, 6)
    fuzzy([ball(N,0,-.27,.90,.15,.12,.115), ball(N,0,-.22,.42,.22,.13,.24)], L, .02, 4); [ball(L, s*.23, -.575, .16, .095, .035, .095) for s in (-1,1)]; [ball(L, s*.25, -.045, 1.21, .07, .03, .07) for s in (-1,1)]; eyes(-.305, 1.02, .115, .034); ball(mat('#5a3a30', .3, coat=1), 0, -.385, .945, .04, .03, .03); tube(mat('#5a3a30', .8), [(0,-.39,.92),(0,-.392,.88),(.045,-.375,.865)], .007); [ball(CL(c), s*.11, -.30, .70, .12, .05, .075, (0,s*.35,0)) for s in (-1,1)]; ball(CL(c), 0, -.33, .70, .045); ob(FLW[FK[v][0]], None, (.20,-.12,1.26), (.9,.3,0), .34)
@it
def gram(v):
    W = [OAK(), WH(), mat('#8a5a3c', .5, noise=.4, c2='#5f3a24')][v]; lathe(WH(), [(0,.62),(.42,.62),(.44,.65),(.42,.68),(0,.68)], n=48); lathe(WH(), [(.05,0),(.22,.02),(.05,.08),(.045,.6),(0,.6)], n=24); box(W, 0, 0, .68, .56, .56, .22, .035); lathe(mat('#2f2a30', .3, coat=.6), [(0,.915),(.23,.915),(.23,.925),(0,.925)], n=48); lathe(mat(C3[v][0], .5), [(0,.93),(.075,.93)], n=24); G = GLD(); tube(G, [(.20,.20,.90),(.22,.22,1.10),(.12,.16,1.24),(0,.02,1.30)], .032)
    o = lathe(G, [(.035,0),(.05,.12),(.09,.26),(.20,.40),(.40,.50)], 0, .02, 1.28, 72, (-1.05,0,.35), wob=lambda q, t: 1+.06*math.cos(q*8)*t*t); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; tube(G, [(.20,.20,1.0),(.08,-.05,1.0),(.05,-.10,.94)], .014); tube(G, [(.28,0,.78),(.40,0,.78),(.40,0,.68)], .014); [ob(FLW[FK[v][i%2]], None, (-.22+.1*i, -.30, .70), (1.3,0,i), .24) for i in range(5)]
@it
def fire(v):
    S = [mat('#fbf1e6', .7, noise=.25, scale=3, c2='#ecd6c6', bump=.1), mat('#eceff2', .7, noise=.25, scale=3, c2='#cfd8e0', bump=.1), mat('#f0dfc4', .7, noise=.3, scale=3, c2='#d9bf98', bump=.1)][v]; [box(S, s*.68, 0, 0, .34, .50, 1.18, .035) for s in (-1,1)]; box(S, 0, 0, .98, 1.70, .50, .32, .035); box(S, 0, -.04, 1.28, 1.92, .64, .10, .03); box(S, 0, -.12, 0, 1.92, .85, .07, .02); box(mat('#4a3a36', 1, noise=.4, c2='#2a2020'), 0, .20, .05, 1.05, .06, .95, .01)
    B = mat('#7a5238', .9, noise=.6, scale=9, c2='#3f2a1e', bump=.7); [tube(B, [(x0,-.02+y,z),(x1,-.02-y,z+.03)], .065) for x0, x1, y, z in ((-.32,.32,.07,.14),(-.30,.30,-.09,.13),(-.22,.24,.02,.25))]
    for i in range(13): x = R.gauss(0,.15); h = R.uniform(.20,.46)*(1-abs(x)*1.4); ball(mat(R.choice(('#ffb347','#ff8a3a','#ffd56b')), .5, glow=R.uniform(4,8)), x, -.02+R.gauss(0,.05), .30+h*.32, .055, .045, h*.5, (0,x*.8,0), 12)
    p = D.lights.new('f', 'POINT'); p.energy = 26; p.color = lin('#ff9a4a')[:3]; p.shadow_soft_size = .2; o = D.objects.new('f', p); COL[0].objects.link(o); o.location = (0,-.25,.45); garl = [(-.95,-.34,1.28),(-.4,-.38,1.18),(0,-.39,1.15),(.4,-.38,1.18),(.95,-.34,1.28)]; garland(garl, ('leaf','leafl')+FK[v][:2], 130, .07, (.28,.42))
    for x, h in ((-.72,.30),(-.60,.20),(.68,.26)): lathe(mat('#fffaf0', .5), [(0,1.38),(.04,1.38),(.04,1.38+h),(0,1.38+h)], x, -.08, 0, 14); ball(mat('#ffcf6b', .4, glow=9), x, -.08, 1.43+h, .018, .018, .04, n=10)
    lathe(mat(C3[v][0], .15, coat=1), [(0,1.38),(.05,1.38),(.09,1.48),(.05,1.60),(0,1.60)], .48, -.06, 0, 24); bunch(FK[v]+('leafl',), .48, -.06, 1.64, 24, .08, (.26,.38))
@it
def egg(v):
    K = [WH(), mat('#d9b98c', .8, noise=.3, scale=10, c2='#b9935f'), OAK()][v]; a, b, c = C3[v]; lathe(K, [(0,0),(.52,0),(.52,.04),(.05,.07),(0,.07)], 0, .45, 0, 48); tube(K, [(0,.45,.05),(0,.78,.9),(0,.80,1.9),(0,.50,2.55),(0,.10,2.62)], .045); tube(K, [(0,.10,2.62),(0,.05,2.35)], .015)
    f = lambda q, t: (math.cos(q)*math.sin(t)*.68, math.sin(q)*math.sin(t)*.60, 1.38-math.cos(t)*.98)
    for i in range(20): q = TAU*i/20; P = [f(q, .25+t*2.75/14) for t in range(15)]; P = [p for p in P if not (p[1] < -.24 and .72 < p[2] < 2.02)]; (len(P) > 2) and [tube(K, s, .014) for s in ([p for p in P if p[2] < 1.4],[p for p in P if p[2] >= 1.4]) if len(s) > 1]
    for j in range(13): t = .35+j*.19; P = [f(pi*.5+(TAU*i/40-pi), t) for i in range(41)]; P = [p for p in P if not (p[1] < -.22 and .72 < p[2] < 2.02)]; tube(K, P, .012)
    tube(K, [(math.cos(q)*.56, -.30, 1.38+math.sin(q)*.70) for q in [TAU*i/40 for i in range(41)]], .035); puff(CL(b,.4), 0, 0, .56, 1.0, .85, .24); puff(CL(a,.4), 0, .28, .74, .86, .26, .72, (-.2,0,0)); puff(CL(c), .22, .02, .78, .38, .16, .34, (-.3,0,-.25)); garland([(math.cos(q)*.57, -.31, 1.38+math.sin(q)*.71) for q in [pi*.15+pi*.95*i/16 for i in range(17)]], ('leaf','leafl','leaf')+FK[v][:2], 190, .09, (.28,.44))
@it
def piano(v):
    M = [mat('#fbf6ef', .12, coat=1), mat('#f0ccd2', .15, coat=1), mat('#3a3038', .10, coat=1)][v]; P = [(-.80,-.62),(.80,-.62),(.80,.25),(.62,.62),(.36,.80),(.22,1.12),(-.10,1.42),(-.52,1.44),(-.78,1.20),(-.80,.7)]; k = len(P)
    def slab(z, h, s=1, rot=(0,0,0), loc=(0,0,0)): return bevel(ob(mesh([(p[0]*s,p[1]*s,z+q) for q in (0,h) for p in P], [list(range(k-1,-1,-1)), list(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]), M, loc, rot, smooth=False), .03, 4)
    slab(.70, .30); lid = slab(0, .035, 1.0, (0,-.62,0), (0,0,1.02)); lid.location = (-.80,0,1.0); lid.data.transform(Matrix.Translation((.80,0,0))); tube(GLD(), [(.55,.3,1.0),(.36,.3,1.86)], .013); lathe(GLD(), [(0,0),(.5,0)], -.05, .45, .985, 32).scale = (1.15,1.5,1); [box(mat('#8a6a3a', .4, metal=1), -.45+i*.07, .45, .992, .006, 1.25-abs(i-6)*.05, .004, .001) for i in range(14)]; box(M, 0, -.72, .70, 1.62, .26, .10, .02); [box(M, s*.79, -.72, .78, .07, .28, .14, .02) for s in (-1,1)]; box(mat('#fffdf6', .2, coat=1), 0, -.75, .80, 1.46, .20, .025, .004); [box(mat('#2a2428', .3, coat=1), -.68+i*.0405*1.75, -.70, .82, .026, .12, .025, .004) for i in range(20) if i%7 not in (2,6)]; [lathe(M, [(.0,0),(.035,0),(.045,.06),(.05,.3),(.085,.70),(0,.70)], x, y, 0, 20) for x, y in ((-.66,-.5),(.66,-.5),(-.40,1.15))]
    box(M, 0, -.40, 1.02, .70, .03, .34, .01, (-.25,0,0)); box(mat('#fffdf2', .9), 0, -.43, 1.05, .50, .01, .28, .003, (-.25,0,0)); puff(CL(C3[v][0],.3), 0, -1.30, .44, .80, .36, .12); [lathe(M, [(0,0),(.03,0),(.04,.46),(0,.46)], x, -1.30+y, 0, 14) for x in (-.33,.33) for y in (-.12,.12)]; lathe(mat('#cfe0e6', .1, coat=1), [(0,1.0),(.06,1.0),(.09,1.10),(.05,1.24),(0,1.24)], -.62, -.35, 0, 24); bunch(FK[v]+('leafl',), -.62, -.35, 1.28, 34, .10, (.28,.42))
@it
def canopy(v):
    a, b, c = C3[v]; m = mat(b, .85, trans=.45, noise=.1, c2='#ffffff'); lathe(GLD(), [(.40,4.02),(.44,4.05),(.44,4.13),(.40,4.16)], 0, 1.0, 0, 48); ball(GLD(), 0, 1.0, 4.34, .07); [tube(GLD(), [(math.cos(q)*.42,1.0+math.sin(q)*.42,4.13),(math.cos(q)*.25,1.0+math.sin(q)*.25,4.27),(0,1.0,4.33)], .018) for q in [TAU*i/6 for i in range(6)]]
    for s in (-1,1):
        V = []; n, k = 46, 24
        for j in range(k+1):
            t = j/k; z = 4.05-t*3.95; e = t**.75
            for i in range(n+1): u = i/n; fx = s*(.10+.32*math.sin(u*pi/2)); fy = 1.0+.42*math.cos(u*pi)*-1*.9; tx = s*(1.02+.12*u); ty = 1.42-u*1.75; w = .055*math.sin(u*TAU*8)*(.4+t); V.append((fx+(tx-fx)*e+w*.8, fy+(ty-fy)*e, z))
        q = ob(mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)]), m).modifiers.new('s', 'SOLIDIFY'); q.thickness = .008
    garland([(math.cos(q)*.46, 1.0+math.sin(q)*.46, 4.08) for q in [pi+pi*i/16 for i in range(17)]], ('leafl','leaf')+FK[v][:2], 90, .08, (.32,.48))
@it
def chand(v):
    G = [GLD(), mat('#e8ecf2', .2, metal=1), mat('#e0a08c', .3, metal=1)][v]; z = 4.25; tube(G, [(0,0,9),(0,0,z+.55)], .018); lathe(G, [(0,z-.35),(.05,z-.30),(.12,z-.12),(.05,z+.05),(.09,z+.22),(.03,z+.42),(0,z+.55)], n=32); C = mat('#eef6ff', .03, coat=1, glow=.25)
    for i in range(8):
        q = TAU*i/8; c, s = math.cos(q), math.sin(q); tube(G, [(c*.08,s*.08,z),(c*.38,s*.38,z-.20),(c*.72,s*.72,z-.08),(c*.80,s*.80,z+.10)], .022); lathe(G, [(0,z+.10),(.09,z+.13),(.07,z+.10)], c*.80, s*.80, 0, 18); lathe(mat('#fffaf0', .5), [(0,z+.12),(.03,z+.12),(.03,z+.32),(0,z+.32)], c*.80, s*.80, 0, 12); ball(mat('#ffd98a', .3, glow=12), c*.80, s*.80, z+.39, .032, .032, .07, n=12); [ball(C, c*x, s*x, zz, .028, .028, .05, n=8) for x, zz in ((.80,z-.0),(.80,z-.11),(.55,z-.27),(.35,z-.30))]
    for i in range(24): q = TAU*i/24; [ball(C, math.cos(q)*r, math.sin(q)*r, z+h, .022, .022, .036, n=8) for r, h in ((.22,.34),(.36,.20),(.18,-.42))]
    ball(C, 0, 0, z-.46, .06, .06, .09); garland([(math.cos(q)*.45, math.sin(q)*.45, z-.10) for q in [TAU*i/20 for i in range(21)]], ('leafl','leaf')+FK[v][:2], 90, .06, (.24,.36))
@it
def aqua(v):
    W = [WH(), OAK(), WH()][v]; box(W, 0, 0, 0, 1.12, .46, .62, .03); [box(mat(C3[v][1], .6), s*.27, -.235, .08, .46, .02, .46, .01) for s in (-1,1)]; [ball(GLD(), s*.07, -.255, .32, .022) for s in (-1,1)]; A = mat('#a9dfe6', .05, noise=.3, scale=2, c2='#d8f4f2', coat=1, glow=.35); box(A, 0, .10, .64, 1.0, .24, .58, .01); G = mat('#f4fbff', .04, metal=.3); [tube(G, [(x,y,.64),(x,y,1.28)], .012) for x in (-.5,.5) for y in (-.2,.2)]; [tube(G, [(-.5,y,z),(.5,y,z)], .012) for y in (-.2,.2) for z in (.64,1.28)]; box(mat('#f0dcb0', .9, bump=.6, scale=40), 0, -.05, .64, .98, .34, .07, .02)
    for i in range(34): x = R.uniform(-.44,.44); h = R.uniform(.15,.42); tube(mat(R.choice(('#4f9a62','#7fbf6a','#d98aa2')), .6), [(x,-.02+R.gauss(0,.04),.70),(x+.03,-.03,.70+h*.5),(x-.02,-.03,.70+h)], .012)
    for x, z, c, d in ((-.22,1.0,'#f08a4a',1),(.18,.90,'#f2c14e',-1),(.02,1.12,'#e87f9c',1),(.34,1.08,'#7fa8e0',-1)): m = mat(c, .3, coat=1, glow=.2); ball(m, x, -.10, z, .068, .028, .044); ob(mesh([(0,0,0),(-.07*d,0,.045),(-.07*d,0,-.045)], [(0,1,2)]), m, (x-.055*d,-.10,z)); ball(mat('#241a1e', .1), x+.045*d, -.13, z+.01, .009, n=8)
    [stone(STN(), x, -.10, .70, .07, .05, .05) for x in (-.38,-.05,.27)]; bunch(FK[v]+('leafl','leaf'), .40, .05, 1.32, 30, .10, (.28,.42))
@it
def rose(v):
    G = GLD(); lathe(mat('#fbf4ea', .3, noise=.4, scale=3, c2='#dccbb4', coat=.5), [(0,0),(.36,0),(.36,.08),(.25,.14),(.21,.20),(.21,.72),(.27,.80),(.33,.86),(.33,.92),(0,.92)], n=48); lathe(G, [(.30,.92),(.31,.95),(.28,.97),(0,.97)], n=48); c = [('#e8b04a','#ffe9a8','#c98a2a'),('#d9486a','#ff9fb4','#a82848'),('#6f8fe0','#d3e0ff','#4a66b8')][v]; k = mat('#5d8a4e' if v else '#d9a83e', .4, metal=0 if v else .9); tube(k, [(0,0,.97),(.03,0,1.25),(0,0,1.56)], .018)
    f = petals([dict(n=6,L=.24,W=.155,up=.35,curl=.9,cup=.5,c=c[:2]),dict(n=5,L=.21,W=.135,up=.85,curl=.9,cup=.7,a=.5,z=.01,c=c[:2]),dict(n=4,L=.17,W=.11,up=1.2,curl=.8,cup=.9,a=.2,z=.02,c=(c[2],c[0])),dict(n=3,L=.13,W=.08,up=1.45,curl=.6,cup=1.1,a=.9,z=.03,c=(c[2],c[0]))]); ob(f, None, (0,0,1.56), (.35,0,0), 1.15); [ob(FLW['leaf'], None, (x,0,z), (0,r,0), .7) for x, z, r in ((.08,1.25,.6),(-.06,1.38,-.6))]; ob(f, None, (.14,-.12,.99), (.2,.3,1), .35); g = mat('#ffffff', .02, coat=1); gl = g.copy(); n = gl.node_tree; n.nodes['Principled BSDF'].inputs['Alpha'].default_value = .10; lathe(gl, [(.27,.97),(.275,1.55),(.25,1.78),(.16,1.94),(0,1.99)], n=48); ball(G, 0, 0, 2.02, .035); [ball(mat('#ffe7a0', .3, glow=8), math.cos(q)*R.uniform(.08,.2), math.sin(q)*.15, R.uniform(1.02,1.7), .009, n=6) for q in [i*2.4 for i in range(16)]]
DK = ['cherry','sun','tulip','rose','bell','lily','rosew','lilac','daisyp','tulipy','rosep','cherryw','tulipp','daisy','rose','bell','sun','lilac','cherry','rosep']
@it
def dome(v):
    G = GLD(); m = [WH(), mat('#e8b9c0', .4), mat('#b9cbe4', .4), GLD()][v//5]; lathe(m, [(0,0),(.115,0),(.115,.025),(.10,.04),(0,.04)], n=32); k = DK[v]; ob(FLW[k], None, (0,-.01,.17), (.75,0,v), .20 if k not in ('tulip','tulipp','tulipy') else .22); tube(mat('#6fa05e', .6), [(0,0,.04),(.005,0,.10),(0,0,.17)], .006); ob(FLW['leafl'], None, (.02,-.01,.07), (0,.3,v), .22); g = mat('#ffffff', .02, coat=1); gl = g.copy(); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .12; lathe(gl, [(.095,.04),(.10,.22),(.085,.30),(.045,.35),(0,.365)], n=36); ball(G, 0, 0, .378, .014, n=10)
@it
def gift(v):
    a, b = [('#eba5b2','#fff3e6'),('#a3bfe4','#fff6e4'),('#eac06c','#e07f95')][v%3]; M = mat(a, .45, noise=.12, scale=4, c2='#ffffff', coat=.3); B = mat(b, .3, coat=.6); s = 1.15; box(M, 0, 0, 0, s, s, .86, .05); box(B, 0, 0, .0, .22, s+.03, .865, .01); box(B, 0, 0, .0, s+.03, .22, .865, .01)
    for i in range(14): q = R.uniform(-.48,.48); ob(FLW[('daisy','cherryw','daisy')[v%3]], None, (q, -s/2-.012, R.uniform(.1,.75)), (pi/2,0,i), (.20,.20,.05)) if abs(q) > .2 else None
    def bow(z, rot=(0,0,0), loc=(0,0,0)):
        for k in range(6):
            q = TAU*k/6+.3; p = [(0,0,z),(math.cos(q)*.22,math.sin(q)*.22,z+.26),(math.cos(q)*.46,math.sin(q)*.46,z+.20),(math.cos(q)*.40,math.sin(q)*.40,z+.03),(0,0,z)]; o = tube(B, p, .07); o.scale = (1,1,1)
        ball(B, 0, 0, z+.10, .11)
    if v < 3: box(M, 0, 0, .82, s+.12, s+.12, .22, .05); box(B, 0, 0, .822, .23, s+.15, .222, .01); box(B, 0, 0, .822, s+.15, .23, .222, .01); bow(1.05); bunch(FK[v%3]+('leafl',), 0, -.10, 1.20, 9, .10, (.30,.42))
    else:
        G = mat('#ffe9a8', .4, glow=6); box(G, 0, 0, .70, s-.14, s-.14, .10, .02); c = Matrix.Translation((.95,.35,.45)) @ Matrix.Rotation(1.15, 4, 'Y') @ Matrix.Rotation(.3, 4, 'Z')
        for m, w, d, h in ((M,s+.12,s+.12,.22),(B,.23,s+.15,.225),(B,s+.15,.23,.225)): o = box(m, 0, 0, 0, w, d, h, .04); o.matrix_basis = c @ Matrix.Translation((0,0,h/2))
        L = {}; [L.setdefault(R.choice(FK[v%3]+('daisy','cherryw','leafl')), []).append(((R.gauss(0,.24), R.gauss(0,.24), .92+abs(R.gauss(0,.22))), up(.5), R.uniform(.36,.56), R.random()*6)) for _ in range(70)]; [scatter(k, q) for k, q in L.items()]; [ball(G, R.gauss(0,.35), R.gauss(0,.2), 1.2+abs(R.gauss(0,.4)), .025, n=8) for _ in range(20)]
@it
def key(v):
    G = GLD(); tube(G, [(math.cos(q)*.24, 0, 1.20+math.sin(q)*.24) for q in [TAU*i/24 for i in range(25)]], .055); [tube(G, [(math.cos(q)*.13, 0, 1.20+math.sin(q)*.13+0), (math.cos(q)*.24,0,1.20+math.sin(q)*.24)], .03) for q in (pi/2, pi*7/6, pi*11/6)]; ob(FLW['rosep'], None, (0,-.05,1.20), (pi/2,0,0), .5); tube(G, [(0,0,.96),(0,0,.25)], .05); [box(G, .11, 0, z, .20, .07, .08, .01) for z in (.28,.42)]; ball(G, 0, 0, .90, .085); B = mat('#eba5b2', .5); [ball(B, s*.15, -.06, 1.50, .15, .05, .09, (0,s*.4,0)) for s in (-1,1)]; ball(B, 0, -.08, 1.50, .055); [tube(B, [(0,-.07,1.47),(s*.10,-.07,1.30),(s*.18,-.07,1.12)], .028) for s in (-1,1)]
RPOS.update(gift=(0,-1.2,0,.5), key=(0,-1.2,.2,.25))
