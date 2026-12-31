#!/usr/bin/env python3
"""나의 정원을 3D로 짓고 굽는다. base: 바탕, 숫자: 소품. python art/yard3d.py 내보낼폴더 배율 표본수 [base|소품:모양 …]"""
import sys, pathlib, json; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit3d import *
from bpy_extras.object_utils import world_to_camera_view
OUT = pathlib.Path(sys.argv[1]); SC = float(sys.argv[2]); SPP = int(sys.argv[3]); WHAT = sys.argv[4:] or ['base']; W, H = 1080, 1469
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; COL[0] = sc.collection
sst = lambda a, b, x: (lambda t: t*t*(3-2*t))(min(1, max(0, (x-a)/(b-a))))
def hz(x, y): return .10*math.sin(x*.7+1)*math.cos(y*.5)+1.0*sst(8.5, 15, y)+.5*sst(6, 11, abs(x))+.14*math.sin(x*.31+y*.23)
PATH = [(-2.7,6.4),(-2.35,5.2),(-1.3,3.9),(.2,2.7),(.9,1.0),(.8,-.8),(.1,-2.6),(-.3,-4.4),(.1,-6.4),(.5,-8.6),(.6,-11),(.2,-13.4),(.1,-16)]
def pth(n=300):
    o = []
    for i in range(n):
        u = i/(n-1)*(len(PATH)-1); k = min(len(PATH)-2, int(u)); t = u-k; p = [PATH[max(0, min(len(PATH)-1, k+j))] for j in (-1,0,1,2)]; o.append(tuple(.5*(2*p[1][c]+(p[2][c]-p[0][c])*t+(2*p[0][c]-5*p[1][c]+4*p[2][c]-p[3][c])*t*t+(3*p[1][c]-p[0][c]-3*p[2][c]+p[3][c])*t**3) for c in (0,1)))
    return o
PT = pth(); FC = (.95, .55)
dp = lambda x, y: min(min(math.hypot(x-a, y-b) for a, b in PT[::4])-.62, math.hypot(x-FC[0], y-FC[1])-1.75)
def terrain(m):
    v = []; f = []; nx, ny = 90, 100
    for j in range(ny+1):
        for i in range(nx+1): x = -14+28*i/nx; y = -16+31.5*j/ny; v.append((x, y, hz(x, y)))
    for j in range(ny):
        for i in range(nx): a = j*(nx+1)+i; f.append((a, a+1, a+nx+2, a+nx+1))
    return ob(mesh(v, f), m)
STN = lambda: mat('#d8cbb8', .85, vary=.35, noise=.35, scale=5, c2='#a89c90', bump=.4)
# 자리: 소품 (x, y, 돌림)
POS = dict(bed=(3.2,-5.55,-.10), mail=(-1.45,-6.75,.18), bench=(-3.5,-1.45,.32), lamp=(2.75,3.1,0), cat=(-1.2,-2.35,.3), arch=(-1.95,4.65,-.25), bird=(.75,5.6,-.2), swing=(-3.95,2.1,.22), fount=(*FC,0), tea=(3.95,.75,0), rabbit=(.25,-5.0,-.25), pond=(-3.0,-4.7,.10), cart=(3.3,-2.75,-.22), fence=(0,-7.75,0), tree=(5.6,5.4,0), gaz=(3.4,7.9,0), ball=(1.75,9,4.2), bow=(0,0,0))
def meadow(area, dens, avoid=lambda x, y: False, names=('grass','grass2')):
    x0, y0, x1, y1 = area; L = {k: [] for k in names}
    for _ in range(int((x1-x0)*(y1-y0)*dens)):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1)
        if avoid(x, y): continue
        L[R.choice(names)].append(((x, y, hz(x, y)-.02), up(.2), R.uniform(.55,1.05), R.random()*TAU))
    [scatter(k, q) for k, q in L.items()]
def drift(cx, cy, r, ks, n, s=(.35,.6), sq=.6):
    L = {}
    for _ in range(n):
        a = R.random()*TAU; q = abs(R.gauss(0,.5))*r; x, y = cx+math.cos(a)*q, cy+math.sin(a)*q*sq
        if dp(x, y) < .05: continue
        L.setdefault(R.choice(ks), []).append(((x, y, hz(x, y)-.03), up(.16), R.uniform(*s), R.uniform(-.5,.5)))
    [scatter(k+'+', q) for k, q in L.items()]
def house(x=-2.9, y=8.6):
    z = hz(x, y-1.6)-.1; P = mat('#f7ecd9', .9, noise=.35, scale=2.2, c2='#e6cfae', bump=.25); WD = mat('#9a6a45', .7, noise=.5, scale=9, c2='#6e4629', bump=.3); WH = mat('#fffaf0', .5)
    w, d, h = 4.7, 3.3, 2.35; box(P, x, y, z, w, d, h, .10); box(STN(), x, y, z-.2, w+.16, d+.16, .5, .08)
    # 박공벽과 지붕널
    rh = 2.0; me = mesh([(sx*(w/2-.03), sy, sz) for sx in (-1,1) for sy, sz in ((-d/2,0),(d/2,0),(0,rh-.15))], [(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]); ob(me, P, (x,y,z+h-.03), smooth=False)
    tl = raw(box(mat('#d98a80', .75, vary=.42, noise=.3, scale=4, c2='#c26e6c'), 0, 0, 0, .34, .46, .055, .025))[0]; tl.polygons.foreach_set('use_smooth', [False]*len(tl.polygons)); sl = math.atan2(rh+.1, d/2+.0); LN = math.hypot(rh+.1, d/2)+.42
    for s in (-1, 1):
        L = []
        for r in range(int(LN/.27)+1):
            t = r*.27; cy = s*(t*math.cos(sl)); cz = rh+.12-t*math.sin(sl)
            for i in range(18): L.append(((x-w/2-.28+(i+.5*(r%2))*.31, y+cy, z+h+cz), (0, s*math.sin(sl)+.10*s, math.cos(sl)), 1, 0 if s < 0 else math.pi))
        v = []
        for p, n, _, a in L:
            q = Vector((0,0,1)).rotation_difference(Vector(n).normalized()); o = ob(tl, None, p, smooth=False); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q @ Quaternion((0,0,1), R.gauss(0,.03))
    for i in range(16): o = lathe(mat('#cf7f78', .75, vary=.3), [(.0,0),(.13,.0),(.12,.38),(0,.38)], x-w/2-.2+i*.335, y, z+h+rh+.12, 14, (0,math.pi/2,0))
    for s in (-1,1):
        for e in (-1,1): tube(WH, [(0,0,rh+.05),(0,s*(d/2+.32),-.42)], .075, x+e*(w/2+.26), y, z+h)
    # 굴뚝
    for i in range(6):
        for j in range(3): box(mat('#c9b6a4', .85, vary=.4, noise=.3, c2='#a08c7c'), x+1.05+j*.21+(i%2)*.06, y+.55, z+h+1.05+i*.235, .20, .56, .22, .05)
    box(mat('#b79f8b', .8), x+1.29, y+.55, z+h+2.45, .85, .74, .13, .04); lathe(mat('#cf8a6c', .8), [(0,0),(.17,0),(.14,.32),(.10,.32),(.10,.1)], x+1.29, y+.55, z+h+2.55, 20)
    # 문과 창
    f = y-d/2; DR = mat('#7fae9f', .5, noise=.25, scale=7, c2='#5c8c80')
    def arc(m, cx, cz, ww, hh, t, dy, r=.03):
        n = 14; pr = [(-ww/2,0),(ww/2,0)]+[(math.cos(a)*ww/2, hh-ww/2+math.sin(a)*ww/2) for a in [math.pi*i/n for i in range(n+1)]]; k = len(pr); me = mesh([(p[0], s*t/2, p[1]) for s in (-1,1) for p in pr], [list(range(k)), list(range(2*k-1,k-1,-1))]+[(i, k+i, k+(i+1)%k, (i+1)%k) for i in range(k)]); return bevel(ob(me, m, (cx, f+dy, cz), smooth=False), r, 2)
    arc(WD, x+.2, z+.12, 1.16, 1.98, .16, -.02); arc(DR, x+.2, z+.12, .94, 1.85, .12, -.09)
    for i in (-1,0,1): box(mat('#689a8c', .6), x+.2+i*.235, f-.155, z+.2, .02, .02, 1.3, .005)
    ball(mat('#ffd98a', .3, glow=1.6), x+.2, f-.15, z+1.56, .17, .04, .17); ball(mat('#d9ab55', .25, metal=1), x+.52, f-.2, z+.95, .05); box(STN(), x+.2, f-.45, z-.05, 1.5, .7, .17, .05)
    GL = mat('#ffe3a6', .15, glow=1.15, noise=.5, scale=1.6, c2='#ffb978')
    def win(cx, cz, ww=.86, hh=.98, box_=True, fy=f):
        box(WD, cx, fy-.0, cz-.07, ww+.2, .16, hh+.16, .03); box(GL, cx, fy-.06, cz, ww, .08, hh, .01); box(WH, cx, fy-.11, cz, .05, .05, hh, .01); box(WH, cx, fy-.11, cz+hh*.55, ww, .05, .05, .01)
        for s in (-1,1): box(WH, cx+s*ww/2, fy-.11, cz-.02, .07, .07, hh+.06, .015); box(DR, cx+s*(ww/2+.27), fy-.05, cz-.05, .36, .08, hh+.1, .02); [box(mat('#689a8c', .6), cx+s*(ww/2+.27), fy-.10, cz+.06+i*.15, .27, .03, .05, .01) for i in range(6)]
        for s in (0,1): box(WH, cx, fy-.11, cz+s*(hh-.04)-.02, ww+.1, .07, .07, .015)
        if box_: box(WD, cx, fy-.27, cz-.30, ww+.34, .32, .24, .03); L = {}; [L.setdefault(R.choice(('rosep','cherry','daisy','bell','leafl','leaf','rose')), []).append(((cx+R.uniform(-.5,.5), fy-.27+R.uniform(-.16,.10), cz-.05+R.uniform(-.05,.17)), (R.gauss(0,.4),-.8,.8), R.uniform(.26,.42), R.random()*6)) for _ in range(46)]; [scatter(k, q) for k, q in L.items()]
    win(x-1.35, z+.85); win(x+1.62, z+.85, .74)
    # 다락창
    dz = z+h+.35; dy = f+.42; box(P, x-.55, dy+.42, dz, 1.15, 1.0, .95, .05); win(x-.55, dz+.17, .5, .56, False, dy-.09)
    for s in (-1,1):
        for r in range(4):
            for i in range(4): q = ob(tl, None, (x-.55+s*(.10+r*.21), dy-.12+i*.31, dz+1.44-r*.19), smooth=False); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Quaternion((0,1,0), s*.72) @ Quaternion((0,0,1), math.pi/2)
    # 덩굴장미
    L = {}
    def vine(pts, n, r):
        for _ in range(n): t = R.random()*(len(pts)-1); i = min(len(pts)-2, int(t)); p = Vector(pts[i]).lerp(Vector(pts[i+1]), t-i)+Vector((R.gauss(0,r), -abs(R.gauss(0,.05)), R.gauss(0,r))); L.setdefault(R.choice(('leaf','leaf','leafl','leaf','rosep','cherryw','rosep')), []).append((p, (R.gauss(0,.4),-1,.35), R.uniform(.36,.62), R.random()*6))
    vine([(x-2.3,f-.08,z),(x-2.35,f-.1,z+1.2),(x-2.2,f-.12,z+2.1),(x-1.2,f-.2,z+2.35),(x-.5,f-.16,z+2.3),(x+.2,f-.14,z+2.2),(x+.95,f-.12,z+1.9)], 330, .12); [scatter(k, q) for k, q in L.items()]
def base():
    terrain(mat('#7fb25a', .95, noise=.6, scale=.9, c2='#a7c766'))
    meadow((-9.5,-15.5,9.5,8.8), 150, lambda x, y: dp(x, y) < .02 or (abs(x+2.9) < 2.4 and y > 6.95)); meadow((-13,8.5,13,15.3), 70, lambda x, y: abs(x+2.9) < 2.4 and y < 10.3)
    # 돌길과 둥근 마당
    dirt = mat('#d9bf97', .95, noise=.5, scale=3, c2='#c2a479'); v = []; f = []
    for i in range(0, 300, 3): a = PT[i]; b = PT[min(299, i+3)]; q = Vector((b[0]-a[0], b[1]-a[1])).normalized() if a != b else q; [v.append((a[0]-q.y*s*.66, a[1]+q.x*s*.66, hz(a[0]-q.y*s*.66, a[1]+q.x*s*.66)+.022)) for s in (-1,1)]
    for i in range(len(v)//2-1): f.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    ob(mesh(v, f), dirt); lathe(dirt, [(0,.04),(1.85,.035),(1.9,-.1)], *FC, hz(*FC)); S = STN(); pl = []
    for r, n in ((.55,6),(1.05,11),(1.55,16)): [stone(S, FC[0]+math.cos(a)*r, FC[1]+math.sin(a)*r, hz(*FC)+.05, .235, .21, .07, a) for a in [TAU*(i+.5*(n%2))/n for i in range(n)]]
    t = 0
    while t < 298:
        a = PT[int(t)]; q = Vector((PT[int(t)+1][0]-a[0], PT[int(t)+1][1]-a[1])).normalized()
        if math.hypot(a[0]-FC[0], a[1]-FC[1]) > 2.0:
            for s in (-.34, .32): r = R.uniform(.22,.31); x, y = a[0]-q.y*s+R.gauss(0,.05), a[1]+q.x*s+R.gauss(0,.07); stone(S, x, y, hz(x, y)+.03, r*1.1, r*.85, .075, math.atan2(q.y, q.x)+R.gauss(0,.4))
        t += 9.4
    house()
    # 뒤쪽 숲과 울타리 숲
    for i in range(24):
        x = -13+i*1.13+R.gauss(0,.2); y = 13.2+R.gauss(0,.7); r = R.uniform(.8,1.45); z = hz(x, y); k = R.choice(('leaf','leafl','leafd','leafl'))
        if -5.6 < x < -.2: y = 14.2
        cloud([(x,y,z+r*.8,r),(x+r*.7,y-.2,z+r*.55,r*.72),(x-r*.65,y+.1,z+r*.5,r*.75)], k, 95, .85, '#4c7a48', ('cherryw','cherry') if i%5 == 2 else (), .3, .62)
    for x, y, r in ((-6.4,7.2,.8),(-5.9,6.4,.55),(.4,8.0,.62),(1.1,8.6,.8),(7.6,8.4,.9),(8.3,2.6,.8),(-7.4,3.2,.85),(-7.0,-1.6,.75),(7.2,-3.4,.7),(-6.6,-5.9,.75),(6.8,-6.9,.8),(8.5,6.6,1.0)): z = hz(x, y); cloud([(x,y,z+r*.6,r),(x+r*.8,y-.15,z+r*.4,r*.68),(x-r*.7,y-.1,z+r*.4,r*.7)], R.choice(('leaf','leafl')), 46, 1.0, '#44713f', R.choice((('rosep','cherryw'),('daisy',),('bell','lilac'),('rosew','rosep'))), .14, .62)
    # 꽃무리: 길을 따라, 집 앞, 가장자리
    for x, y, r, ks, n in ((-4.5,6.55,1.0,('lav','rosep','daisy'),90),(-.9,6.5,.8,('tulipp','daisy','lav'),70),(.9,4.3,.9,('daisy','bell'),50),(-3.2,3.6,.9,('daisyp','daisy'),46),(-1.1,1.6,.9,('lav','cherryw'),60),(2.9,-.9,.8,('tulipy','daisy'),40),(-1.6,-.9,.7,('bell','daisy'),40),(1.6,-2.5,.8,('rosep','cherryw','daisy'),50),(-1.5,-5.0,.7,('daisy','tulipp'),40),(1.6,-6.2,.7,('lav','daisy'),44),(-5.8,-3.6,1.0,('daisy','lilac'),50),(6.4,.3,1.0,('daisyp','daisy'),46),(6.2,-4.6,.8,('bell','lav'),44),(-1.6,-8.2,.8,('tulip','daisy'),46),(2.4,-8.4,.9,('rosep','daisy'),46),(-5.6,-8.4,1.1,('lav','daisyp'),60),(5.4,-8.6,1.1,('tulipy','cherryw'),60),(5.2,5.9,1.0,('daisy','lilac'),50),(-6.4,1.0,.9,('tulip','daisy'),44),(-3.4,-10.4,1.2,('rosep','lav','daisy'),90),(3.5,-10.6,1.2,('bell','daisy','cherryw'),90),(-1.9,-12.2,1.0,('tulipp','daisy'),70),(2.3,-12.4,1.0,('lav','rosep','daisy'),80),(-3.9,-12.9,1.1,('daisyp','lilac'),70),(4.2,-12.9,1.1,('tulipy','daisy'),70)): drift(x, y, r, ks, n)
    # 길섶 꽃띠
    L = {}
    for _ in range(620):
        a = PT[R.randrange(0, 292)]; x, y = a[0]+R.choice((-1,1))*(.80+abs(R.gauss(0,.34))), a[1]+R.gauss(0,.1); k = math.sin(a[1]*1.1+(1.7 if x > a[0] else 0))
        if dp(x, y) < .10 or y > 6.7: continue
        L.setdefault(R.choice(('lav','daisy','lav') if k > .45 else ('rosep','cherryw','daisy') if k > -.3 else ('bell','daisyp','daisy')), []).append(((x, y, hz(x, y)-.05), up(.18), R.uniform(.30,.56), R.uniform(-.6,.6)))
    [scatter(k+'+', q) for k, q in L.items()]
    L = {}
    for _ in range(520):
        x, y = R.uniform(-9,9), R.uniform(-15,11)
        if dp(x, y) > .1 and not (abs(x+2.9) < 2.5 and y > 6.8): L.setdefault(R.choice(('daisy','daisy','daisyp','cherryw','lilac')), []).append(((x, y, hz(x, y)-.12), up(.15), R.uniform(.22,.36), R.uniform(-.5,.5)))
    [scatter(k+'+', q) for k, q in L.items()]
from items3d import ITEM, wire
wire(globals())
def light():
    w = D.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('#cfe2ff'); w.node_tree.nodes['Background'].inputs[1].default_value = .72
    s = D.lights.new('s', 'SUN'); s.energy = 4.3; s.angle = .05; s.color = lin('#ffe2b4')[:3]; o = D.objects.new('s', s); sc.collection.objects.link(o); o.rotation_euler = (math.radians(52), math.radians(6), math.radians(-52))
    c = D.cameras.new('c'); c.angle_y = math.radians(34.5); c.sensor_fit = 'VERTICAL'; o = D.objects.new('c', c); sc.collection.objects.link(o); o.location = (0,-22,12.4); o.rotation_euler = (Vector((0,1.9,0))-o.location).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; return o
cam = light(); flowers(); bpy.context.view_layer.update()
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = int(SC*100); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.threads_mode = 'AUTO'
cy = sc.cycles; cy.samples = SPP; cy.use_denoising = True; cy.max_bounces = 5; cy.diffuse_bounces = 3; cy.transparent_max_bounces = 6; cy.caustics_reflective = cy.caustics_refractive = False; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .42
def shot(p): r.filepath = str(p); bpy.ops.render.render(write_still=True)
def scr(p): q = world_to_camera_view(sc, cam, Vector(p)); return q.x*1000, (1-q.y)*1360
root = sc.collection; SCL = dict(pond=.84, tea=.94, cart=.94, swing=.95, ball=.92, mail=.92)
for a in WHAT:
    c = D.collections.new(a); root.children.link(c); COL[0] = c; R.seed(a); r.use_border = False
    if a == 'base':
        # 세로로 긴 폰을 채우도록 아래로 EXT 만큼 더 넓게 굽는다. 소품 자리는 그대로다
        base(); EXT = 560; k = (1360+EXT)/1360; cd = cam.data; f0 = scr((0,0,0)); cd.sensor_height = 24; ang = cd.angle_y; cd.sensor_height *= k; cd.lens = 12/math.tan(ang/2); cd.shift_y = -(EXT/2)/(1360+EXT); r.resolution_y = round(H*k); bpy.context.view_layer.update()
        q = world_to_camera_view(sc, cam, Vector((0,0,0))); print('맞춤', f0, q.x*1000, (1-q.y)*(1360+EXT), flush=True); shot(OUT/'base.png'); root.children.unlink(c); continue
    k, _, v = a.partition(':'); part = k.partition('.')[2]; k = k.partition('.')[0]; x, y, rz = POS[k]; air = k == 'ball'
    e = D.objects.new('e', None); c.objects.link(e); ITEM[k](int(v), part)
    for o in list(c.objects):
        if o is not e and not o.parent: o.parent = e
    e.location = (x, y, hz(x, y)) if not air else (x, y, rz); e.rotation_euler = (0, 0, 0 if air else rz); e.scale = (SCL.get(k, 1),)*3
    if not air and not part: t = terrain(mat('#7fb25a', .95)); t.is_shadow_catcher = True
    bpy.context.view_layer.update(); P = []; dg = bpy.context.evaluated_depsgraph_get()
    for i in dg.object_instances:
        o = i.object
        if o.type in ('MESH', 'CURVE') and not o.is_shadow_catcher and not (not i.is_instance and o.parent and o.parent.instance_type == 'FACES') and not (o.instance_type == 'FACES' and not i.is_instance): P += [scr(i.matrix_world @ Vector(b)) for b in o.bound_box]
    x0, x1 = min(p[0] for p in P), max(p[0] for p in P); y0, y1 = min(p[1] for p in P), max(p[1] for p in P); w = x1-x0; bx = [max(0, x0-14), max(0, y0-14-(0 if air or part else (y1-y0)*.12)), min(1000, x1+(14 if air or part else 24+(y1-y0)*1.05)), min(1360, y1+(14 if air or part else 26))]
    r.use_border = True; r.use_crop_to_border = True; r.border_min_x, r.border_max_x = bx[0]/1000, bx[2]/1000; r.border_min_y, r.border_max_y = 1-bx[3]/1360, 1-bx[1]/1360
    n = f"{k}{'_'+part if part else ''}_{v}"; shot(OUT/f'{n}.png'); f = scr(e.location); json.dump(dict(x=round(f[0],1), y=round(f[1],1), box=[round(q,1) for q in bx], hit=[round(q,1) for q in (x0,y0,x1,y1)], piv=[round(q,1) for q in scr(e.matrix_world @ Vector((0,0,2.75)))]), open(OUT/f'{n}.json', 'w')); print(n, bx, flush=True); root.children.unlink(c)
