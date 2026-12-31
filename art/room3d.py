#!/usr/bin/env python3
"""내 방을 3D로 짓고 굽는다. python art/room3d.py 폴더 배율 표본수 [base:벽지|소품:모양|dome:번호 …]. 좌표는 가로 1000, 세로 -470~1830"""
import sys, pathlib, json; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit3d import *
from bpy_extras.object_utils import world_to_camera_view
OUT = pathlib.Path(sys.argv[1]); SC = float(sys.argv[2]); SPP = int(sys.argv[3]); WHAT = sys.argv[4:]; FW, FH = 1000, 2300; W, H = 1080, 2484
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; COL[0] = sc.collection; pi = math.pi
X0, YB, HS, HR = 3.4, 3.0, 9.2, 9.2           # 반너비, 뒷벽, 벽 높이
cz = lambda x: HS+(HR-HS)*(1-abs(x)/X0)
hz = lambda x, y: 0
PT = [(0,0)]*300
def WOODF(): return mat('#cfa67c', .5, vary=.07, noise=.5, scale=3, c2='#b0845c', bump=.10)
STN = lambda: mat('#d8cbb8', .85, vary=.35, noise=.35, scale=5, c2='#a89c90', bump=.4)
WP = [('#f3d9d6','#e9bfc0','#fbf3ea'), ('#dfe7d6','#c2d2b8','#fbf6ea'), ('#dcdcec','#bfc3de','#faf4ee')]
def base(v):
    a, b, tr = WP[v]; wall = mat(a, .95, noise=.18, scale=1.4, c2='#ffffff'); TR = mat(tr, .6, noise=.12, c2='#e8dcc9'); BM = mat('#f6ecdc', .6, noise=.3, scale=5, c2='#e2d0b6', bump=.12); FL = WOODF(); OK_ = mat('#d8b48c', .6, noise=.5, scale=4, c2='#b98f66', bump=.2)
    ob(mesh([(-X0,-9,-.05),(X0,-9,-.05),(X0,YB,-.05),(-X0,YB,-.05)], [(0,1,2,3)]), mat('#8a6444', .8), smooth=False); y = -8.7
    while y < YB:                                 # 마루널
        x = -X0-R.random()*1.2
        while x < X0: l = R.uniform(1.2, 2.1); box(FL, x+l/2, y+.15, -.06, l-.008, .292, .06, .008); x += l
        y += .30
    # 뒷벽: 아치 창을 비운다
    wx, ww, w0, w1 = -.12, 1.02, 1.05, 2.55; T = [(wx+ww*math.cos(pi*i/24), w1+ww*math.sin(pi*i/24)) for i in range(25)]
    def quad(m, P): ob(mesh([(p[0], YB, p[1]) for p in P], [tuple(range(len(P)))]), m, smooth=False)
    quad(wall, [(-X0,0),(wx-ww,0),(wx-ww,w1),(-X0,HS)]); quad(wall, [(wx+ww,0),(X0,0),(X0,HS),(wx+ww,w1)]); quad(wall, [(wx-ww,0),(wx+ww,0),(wx+ww,w0),(wx-ww,w0)])
    for i in range(24): p, q = T[i], T[i+1]; f = lambda t: (X0*(1-2*t/24), cz(X0*(1-2*t/24))); quad(wall, [p, f(i), f(i+1), q])
    ST = mat(b, .95, noise=.2, c2='#ffffff')          # 벽지: 줄무늬와 작은 꽃다발
    for i in range(17):
        x = -X0+.2+i*.42; low = 3.78 if abs(x-wx) < ww+.12 else 1.06; box(ST, x, YB-.004, low, .13, .012, 9-low, .001)
        for j in range(17):
            xx = x+.21; z = 1.42+j*.46+(i%2)*.23
            if xx > X0-.08 or abs(xx-wx) < ww+.24 and z < 3.85: continue
            ob(FLW[('rosep','bell','cherry')[v]], None, (xx, YB-.02, z), (pi/2, i+j, 0), (.17,.17,.08)); [ob(FLW['leafl'], None, (xx+s*.05, YB-.014, z-.05), (pi/2, 0, s*2.2), (.20,.20,.08)) for s in (-1,1)]
    sl = math.atan2(HR-HS, X0); LN = math.hypot(HR-HS, X0)
    for s in (-1, 1):
        ob(mesh([(s*X0, -8, 0),(s*X0, YB, 0),(s*X0, YB, HS),(s*X0, -8, HS)], [(0,1,2,3)]), wall, smooth=False)
        box(TR, s*(X0-.04), -2.5, 4.42, .08, 11, .12, .02); box(TR, s*(X0-.03), -2.5, 0, .06, 11, .2, .02); box(TR, s*(X0-.03), -2.5, 1.02, .07, 11, .07, .02)
        for i in range(12): box(TR, s*(X0-.02), 2.6-i*.85, .2, .05, .09, .84, .015)
    box(TR, 0, YB-.04, 4.42, 2*X0, .08, .12, .02); [box(OK_, 0, y, 5.02, 2*X0, .24, .26, .04) for y in (2.55, .55)]; [box(OK_, s*(X0-.14), y, 4.55, .16, .18, .62, .03, (0, s*.7, 0)) for s in (-1,1) for y in (2.55, .55)]
    for x0, x1 in ((-X0, X0),): box(TR, 0, YB-.03, 0, 2*X0, .06, .2, .02); [box(TR, (p+q)/2, YB-.03, 1.02, q-p, .08, .07, .02) for p, q in ((-X0, wx-ww-.1),(wx+ww+.1, X0))]; [box(TR, -X0+.38+i*.52, YB-.02, .2, .09, .05, .84, .015) for i in range(13)]
    for i in range(4): x = -2.55+i*1.7; [box(BM, x, YB-.05, 0, .01, .01, .01, .001)]
    # 창: 틀, 살, 턱
    for r, w in ((ww+.07, .085),): tube(TR, [(wx-r, YB-.05, w0),(wx-r, YB-.05, w1)]+[(wx-r*math.cos(pi*i/14), YB-.05, w1+r*math.sin(pi*i/14)) for i in range(15)]+[(wx+r, YB-.05, w1),(wx+r, YB-.05, w0)], w)
    for x in (-.51, 0, .51): box(TR, wx+x, YB+.02, w0, .045 if x else .07, .05, (w1-w0+math.sqrt(ww*ww-x*x)), .012)
    for z in (1.55, 2.05, 2.55): box(TR, wx, YB+.02, z, 2*ww, .05, .045, .012)
    box(TR, wx, YB-.16, w0-.09, 2*ww+.5, .42, .09, .03); L = {}
    for x in (-.78, .72):
        lathe(mat('#cf8a6c', .8), [(0,0),(.12,0),(.16,.24),(.18,.24),(.18,.28),(.14,.28),(.13,.22),(0,.22)], wx+x, YB-.2, w0, 24)
        for _ in range(26): L.setdefault(R.choice(('rosep+','cherryw+','leafl','leaf','daisy+')), []).append(((wx+x+R.gauss(0,.05), YB-.2+R.gauss(0,.04), w0+.2), up(.45), R.uniform(.34,.5), R.random()*6))
    [scatter(k, q) for k, q in L.items()]
    # 창밖 언덕과 나무
    for x, y, z, r in ((-2.2,9,.2,1.5),(0,10,-.3,1.4),(1.9,9,.1,1.5),(-1.5,7,-1.3,1.2),(.6,7,-1.4,1.2)): cloud([(x,y,z,r),(x+r*.8,y,z-.2,r*.7),(x-r*.8,y,z-.2,r*.7)], 'leafl', 40, 1.2, '#6f9c63', ('cherryw','cherry'), .16, .7)
    for i in range(20):                           # 기념 선반(백 단계마다 하나씩)
        pass
    for j in range(4): box(BM, 2.25, YB-.17, 2.30+j*.50, 1.72, .30, .055, .02); [box(BM, 2.25+s*.72, YB-.10, 2.18+j*.50, .05, .18, .13, .015) for s in (-1,1)]
def slot(i): return 2.25-.68+(i%5)*.34, YB-.18, 2.36+(i//5)*.50
from items3d import wire as w1, around, foot, garland, fuzzy, FUR, eyes, GOLD, IV
import items3d, roomitems
def light():
    w = D.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = lin('#ffeedd'); b.inputs[1].default_value = .50
    s = D.lights.new('s', 'SUN'); s.energy = 3.5; s.angle = .16; s.color = lin('#ffe3bd')[:3]; o = D.objects.new('s', s); sc.collection.objects.link(o); o.rotation_euler = (math.radians(47), math.radians(4), math.radians(-34))
    a = D.lights.new('a', 'AREA'); a.energy = 170; a.size = 2.0; a.color = lin('#fff1dd')[:3]; o = D.objects.new('a', a); sc.collection.objects.link(o); o.location = (-.1, 4.0, 3.6); o.rotation_euler = (math.radians(-62), 0, 0)
    c = D.cameras.new('c'); c.sensor_fit = 'VERTICAL'; c.angle_y = 2*math.atan(.318*FH/FW); o = D.objects.new('c', c); sc.collection.objects.link(o); o.location = (0,-10.6,7.9); o.rotation_euler = (Vector((0,-.05,.45))-o.location).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; return o
cam = light(); flowers(); bpy.context.view_layer.update()
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = int(SC*100); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
cy = sc.cycles; cy.samples = SPP; cy.use_denoising = True; cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.transparent_max_bounces = 6; cy.caustics_reflective = cy.caustics_refractive = False; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .05
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .55
def shot(p): r.filepath = str(p); bpy.ops.render.render(write_still=True)
def scr(p): q = world_to_camera_view(sc, cam, Vector(p)); return q.x*FW, (1-q.y)*FH-470
def shell(wall):                                      # 그림자만 받는 방
    m = mat('#d9b48c', .9); f = [ob(mesh([(-X0,-8,0),(X0,-8,0),(X0,YB,0),(-X0,YB,0)], [(0,1,2,3)]), m), ob(mesh([(-X0,YB,0),(X0,YB,0),(X0,YB,HS),(0,YB,HR),(-X0,YB,HS)], [(0,1,2,3,4)]), m)]+[ob(mesh([(s*X0,-8,0),(s*X0,YB,0),(s*X0,YB,HS),(s*X0,-8,HS)], [(0,1,2,3)]), m) for s in (-1,1)]
    for o in f[1:]*(not wall): o.hide_render = True
    for o in f: o.is_shadow_catcher = True
w1(globals()); roomitems.wire(globals()); from roomitems import ROOM, RPOS
for a in WHAT:
    k, _, v = a.partition(':'); v = int(v or 0); c = D.collections.new(a); sc.collection.children.link(c); COL[0] = c; R.seed(a if k != 'base' else 'base'); r.use_border = False
    if k == 'base':
        base(v)
        for o in c.objects: o.visible_shadow = not (o.type == 'MESH' and len(o.data.polygons) == 1)
        shot(OUT/f'base_{v}.png'); sc.collection.children.unlink(c); print('base', v, flush=True); continue
    e = D.objects.new('e', None); c.objects.link(e); x, y, z, rz = (*slot(v), 0) if k == 'dome' else RPOS[k]; ROOM[k](v)
    for o in list(c.objects):
        if o is not e and not o.parent: o.parent = e
    e.location = (x, y, z); e.rotation_euler = (0, 0, rz); (None if k in ('gift','key','canopy','chand','lights') else shell(k in ('curtain','frames','lights','fire','shelf','aqua','dome'))); bpy.context.view_layer.update(); P = []
    for i in bpy.context.evaluated_depsgraph_get().object_instances:
        o = i.object
        if o.type in ('MESH', 'CURVE') and not o.is_shadow_catcher and not (not i.is_instance and o.parent and o.parent.instance_type == 'FACES') and not (o.instance_type == 'FACES' and not i.is_instance): P += [scr(i.matrix_world @ Vector(b)) for b in o.bound_box]
    x0, x1 = min(p[0] for p in P), max(p[0] for p in P); y0, y1 = min(p[1] for p in P), max(p[1] for p in P); m = 8 if k == 'dome' else 30; g = 0 if k == 'dome' else (y1-y0)*.35
    bx = [max(0, x0-m), max(-470, y0-m-g*.25), min(1000, x1+m+g), min(1830, y1+m)]; r.use_border = True; r.use_crop_to_border = True; r.border_min_x, r.border_max_x = bx[0]/FW, bx[2]/FW; r.border_min_y, r.border_max_y = 1-(bx[3]+470)/FH, 1-(bx[1]+470)/FH
    n = f'{k}_{v}'; shot(OUT/f'{n}.png'); f = scr(e.location); json.dump(dict(x=round(f[0],1), y=round(f[1],1), box=[round(q,1) for q in bx]), open(OUT/f'{n}.json', 'w')); print(n, [round(q) for q in bx], flush=True); sc.collection.children.unlink(c)
