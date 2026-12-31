"""정원을 짓는 연장: 재질, 덩어리, 꽃잎, 잎 구름, 흩뿌리기 (Blender 5, pip install bpy)"""
import bpy, math, random
from mathutils import Vector, Matrix, Quaternion
TAU = math.tau; D = bpy.data; R = random.Random(7); COL = [None]
def lin(h):
    if not isinstance(h, str): return tuple(h)+((1,) if len(h) == 3 else ())
    h = '#'+''.join(c*2 for c in h[1:]) if len(h) == 4 else h; v = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v)+(1,)
_m = {}
# 재질: vary 는 낱개마다, noise 는 겉면을 따라 색이 흔들리는 정도
def mat(c, rough=.7, vary=0, noise=0, scale=6, glow=0, metal=0, trans=0, c2=None, bump=0, attr=False, coat=0):
    k = (str(c), rough, vary, noise, scale, glow, metal, trans, str(c2), bump, attr, coat)
    if k in _m: return _m[k]
    m = D.materials.new('m'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; out = n['Material Output']
    if attr: s = n.new('ShaderNodeVertexColor'); s.layer_name = 'c'; col = s.outputs['Color']
    else: s = n.new('ShaderNodeRGB'); s.outputs[0].default_value = lin(c); col = s.outputs[0]
    if noise or bump: tc = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 5; l.new(tc.outputs['Object'], t.inputs['Vector'])
    if noise:
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .35; mr.inputs[2].default_value = .65; mr.inputs[4].default_value = noise; l.new(t.outputs[0], mr.inputs[0]); l.new(mr.outputs[0], x.inputs[0]); l.new(col, x.inputs[6]); x.inputs[7].default_value = lin(c2 or '#000000'); col = x.outputs[2]
    if vary:
        o = n.new('ShaderNodeObjectInfo'); h = n.new('ShaderNodeHueSaturation'); a = n.new('ShaderNodeMapRange'); a.inputs[3].default_value = .5-vary*.12; a.inputs[4].default_value = .5+vary*.12; q = n.new('ShaderNodeMapRange'); q.inputs[3].default_value = 1-vary*.8; q.inputs[4].default_value = 1+vary*.6; f = n.new('ShaderNodeMath'); f.operation = 'FRACT'; g = n.new('ShaderNodeMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = 17.3
        l.new(o.outputs['Random'], a.inputs[0]); l.new(o.outputs['Random'], g.inputs[0]); l.new(g.outputs[0], f.inputs[0]); l.new(f.outputs[0], q.inputs[0]); l.new(a.outputs[0], h.inputs['Hue']); l.new(q.outputs[0], h.inputs['Value']); l.new(col, h.inputs['Color']); col = h.outputs[0]
    l.new(col, b.inputs['Base Color'])
    if bump: u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .05; l.new(t.outputs[0], u.inputs['Height']); l.new(u.outputs[0], b.inputs['Normal'])
    if glow: b.inputs['Emission Strength'].default_value = glow; l.new(col, b.inputs['Emission Color'])
    if trans: tr = n.new('ShaderNodeBsdfTranslucent'); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans; l.new(col, tr.inputs[0]); l.new(b.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    _m[k] = m; return m
def ob(me, m=None, loc=(0,0,0), rot=(0,0,0), sc=(1,1,1), smooth=True):
    o = D.objects.new('o', me); COL[0].objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = sc if hasattr(sc, '__len__') else (sc,)*3
    if m and not me.materials: me.materials.append(m)
    if smooth and hasattr(me, 'polygons'): me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return o
def mesh(v, f): me = D.meshes.new('x'); me.from_pydata([tuple(p) for p in v], [], f); me.update(); return me
def bevel(o, w, seg=3): b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; return o
def box(m, x, y, z, w, d, h, r=.04, rot=(0,0,0)):
    a, b, c = w/2, d/2, h/2; me = mesh([(sx*a, sy*b, sz*c) for sz in (-1,1) for sy in (-1,1) for sx in (-1,1)], [(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]); return bevel(ob(me, m, (x,y,z+c), rot), min(r, w*.45, d*.45, h*.45))
def ball(m, x, y, z, rx, ry=None, rz=None, rot=(0,0,0), n=24):
    ry = ry or rx; rz = rz or rx; v = []; f = []; k = n//2
    for i in range(k+1):
        for j in range(n): a = math.pi*i/k; b = TAU*j/n; v.append((math.sin(a)*math.cos(b)*rx, math.sin(a)*math.sin(b)*ry, math.cos(a)*rz))
    for i in range(k):
        for j in range(n): f.append((i*n+j, (i+1)*n+j, (i+1)*n+(j+1)%n, i*n+(j+1)%n))
    return ob(mesh(v, f), m, (x,y,z), rot)
# 물레: [(반지름, 높이)…]
def lathe(m, prof, x=0, y=0, z=0, n=48, rot=(0,0,0), wob=None):
    v = []; f = []
    for i, (r, h) in enumerate(prof):
        for j in range(n): a = TAU*j/n; q = r*(wob(a, i/(len(prof)-1)) if wob else 1); v.append((q*math.cos(a), q*math.sin(a), h))
    for i in range(len(prof)-1):
        for j in range(n): f.append((i*n+j, i*n+(j+1)%n, (i+1)*n+(j+1)%n, (i+1)*n+j))
    return ob(mesh(v, f), m, (x,y,z), rot)
def tube(m, pts, r=.05, x=0, y=0, z=0, res=6, cyc=False, rad=None):
    c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = res; c.use_fill_caps = True; s = c.splines.new('NURBS' if len(pts) > 2 else 'POLY'); s.points.add(len(pts)-1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = rad[i] if rad else 1
    if len(pts) > 2: s.use_endpoint_u = True; s.order_u = min(4, len(pts)); s.use_cyclic_u = cyc
    o = D.objects.new('t', c); COL[0].objects.link(o); o.location = (x,y,z); c.materials.append(m); return o
# ── 꽃잎: 길이 방향 t, 너비 방향 s 로 짠 얇은 판. 밑동에서 끝으로 색이 번진다 ──
def petals(rings, seg=(7,5)):
    v = []; f = []; c = []; T, S = seg
    for r in rings:
        n, L, W = r['n'], r['L'], r['W']; tip = r.get('tip', 'round'); up = r.get('up', .3); curl = r.get('curl', .3); cup = r.get('cup', .25); a0 = r.get('a', 0); r0 = r.get('r0', 0); z0 = r.get('z', 0); c0, c1 = lin(r['c'][0]), lin(r['c'][1])
        for i in range(n):
            a = a0+TAU*i/n+R.uniform(-1,1)*r.get('j', .04); e = Quaternion((0,0,1), a); b = len(v); th = up; px, pz = r0, z0
            for t in range(T+1):
                u = t/T; w = W*{'round': math.sin(math.pi*min(1, .10+u*.92))**.62*(.55+.45*u), 'point': math.sin(math.pi*(.06+.94*u))**.9, 'notch': math.sin(math.pi*min(1, .08+u*.80))**.7*(.5+.6*u), 'heart': math.sin(math.pi*min(1, .06+u*.80))**.8*(.3+.9*u)}[tip]
                if t: px += math.cos(th)*L/T; pz += math.sin(th)*L/T; th -= curl/T*(1+u)
                for s in range(S+1):
                    q = s/S*2-1; back = 0
                    if tip in ('notch', 'heart') and u > .7: back = (1-abs(q))**1.5*(u-.7)/.3*L*(.20 if tip == 'notch' else .26)
                    p = e @ Vector((px-back, q*w, pz+cup*w*q*q)); v.append(p); k = u**.8; c.append([c0[h]*(1-k)+c1[h]*k for h in range(3)]+[1])
            for t in range(T):
                for s in range(S): x = b+t*(S+1)+s; f.append((x, x+1, x+S+2, x+S+1))
    me = mesh(v, f); at = me.color_attributes.new('c', 'FLOAT_COLOR', 'POINT')
    for i, x in enumerate(c): at.data[i].color = x
    me.materials.append(mat('petal', .55, vary=.22, trans=.28, attr=True)); return me
def fuse(meshes):
    """여러 그물(재질 포함)을 하나로"""
    v = []; f = []; mi = []; mats = []; cols = []
    for me, M in meshes:
        b = len(v); v += [M @ p.co for p in me.vertices]; q = len(mats); mats += list(me.materials); at = me.color_attributes.get('c'); cols += [tuple(at.data[i].color) for i in range(len(me.vertices))] if at else [(1,1,1,1)]*len(me.vertices)
        for p in me.polygons: f.append([b+i for i in p.vertices]); mi.append(q+p.material_index)
    o = mesh(v, f); [o.materials.append(m) for m in mats]; o.polygons.foreach_set('material_index', mi); o.polygons.foreach_set('use_smooth', [True]*len(f)); at = o.color_attributes.new('c', 'FLOAT_COLOR', 'POINT')
    for i, c in enumerate(cols): at.data[i].color = c
    return o
def raw(o): dg = bpy.context.evaluated_depsgraph_get(); me = D.meshes.new_from_object(o.evaluated_get(dg)); M = o.matrix_basis.copy(); D.objects.remove(o); return me, M
FLW = {}
def flowers():
    I = Matrix.Identity(4); core = lambda c, r, h, z=.03: raw(ball(mat(c, .8, noise=.5, scale=40, c2='#7a4a10'), 0, 0, z, r, r, h, n=12)); G = mat('#6fae5e', .6, vary=.3, trans=.2)
    def leaf(L=.6, W=.13, up=1.0, n=2, a=0, curl=1.2): return petals([dict(n=n, L=L, W=W, tip='point', up=up, curl=curl, cup=.5, a=a, c=('#3f7d45', '#8fc46a'))]), I
    def stem(h): me, M = raw(tube(G, [(0,0,-h), (.01,.01,-h/2), (0,0,0)], .018)); return me, M
    P = petals
    F = {'rose': lambda a, b, c: [(P([dict(n=6, L=.42, W=.27, up=.35, curl=.9, cup=.5, c=(a,b)), dict(n=5, L=.36, W=.23, up=.85, curl=.9, cup=.7, a=.5, c=(a,b), z=.02), dict(n=4, L=.29, W=.19, up=1.2, curl=.8, cup=.9, a=.2, c=(c,a), z=.04), dict(n=3, L=.22, W=.14, up=1.45, curl=.6, cup=1.1, a=.9, c=(c,a), z=.05)]), I)],
         'lily': lambda a, b, c: [(P([dict(n=3, L=.5, W=.11, tip='point', up=.7, curl=1.3, c=(a,b)), dict(n=3, L=.52, W=.14, tip='point', up=.8, curl=1.4, a=TAU/6, z=.01, c=(a,b))]), I), core('#c9702a', .05, .10, .08)],
         'sun': lambda a, b, c: [(P([dict(n=16, L=.42, W=.075, tip='point', up=.15, curl=.3, r0=.08, c=(a,b)), dict(n=15, L=.36, W=.075, tip='point', up=.35, curl=.4, r0=.08, a=.2, z=.02, c=(a,b))]), I), core('#6b3f1c', .17, .07)],
         'bell': lambda a, b, c: [(P([dict(n=5, L=.44, W=.25, tip='point', up=.55, curl=.8, cup=.2, c=(a,b))]), I), core('#fff0b0', .05, .06, .06)],
         'cherry': lambda a, b, c: [(P([dict(n=5, L=.42, W=.21, tip='notch', up=.35, curl=.35, cup=.3, c=(a,b))]), I), core('#f2c14e', .055, .05, .05)],
         'daisy': lambda a, b, c: [(P([dict(n=13, L=.34, W=.06, up=.2, curl=.3, r0=.06, c=(a,b))]), I), core('#f0b93a', .10, .06)],
         'tulip': lambda a, b, c: [(P([dict(n=3, L=.56, W=.24, up=1.15, curl=-.55, cup=.75, r0=.05, c=(a,b)), dict(n=3, L=.54, W=.23, up=1.2, curl=-.5, cup=.75, r0=.05, a=TAU/6, c=(a,b))]), I)]}
    pal = {'rose': ('#c93a55', '#ee8795', '#a52341'), 'rosew': ('#f3c4c0', '#fff3ec', '#eeb0a8'), 'rosep': ('#e77f9c', '#fbc4d2', '#d9607f'), 'lily': ('#e07a30', '#ffc48a', ''), 'sun': ('#eda21c', '#ffdc6a', ''), 'bell': ('#5668c8', '#a9b8f5', ''), 'cherry': ('#ec86a6', '#ffe3ea', ''), 'cherryw': ('#f6d8dd', '#fffaf8', ''), 'daisy': ('#ffffff', '#fffdf6', ''), 'daisyp': ('#e88ab0', '#ffd0e0', ''), 'tulip': ('#8a57c8', '#d9b2f2', ''), 'tulipp': ('#e2658a', '#ffc2cc', ''), 'tulipy': ('#eeb032', '#ffe79a', ''), 'lilac': ('#a487dc', '#e4d4fa', '')}
    base = {'rosew': 'rose', 'rosep': 'rose', 'cherryw': 'cherry', 'daisyp': 'daisy', 'tulipp': 'tulip', 'tulipy': 'tulip', 'lilac': 'cherry'}
    for k, c in pal.items():
        head = fuse(F[base.get(k, k)](*c)); FLW[k] = head; h = .8; up = base.get(k, k) == 'tulip'; X = Matrix.Translation((0,0,h)) @ (Matrix.Rotation(.0 if up else .55, 4, 'X')); l = leaf(.62, .09, 1.15, 3, R.random()*6, .8) if up else leaf(.34, .10, .5, 3, R.random()*6)
        FLW[k+'+'] = fuse([(head, X), (stem(h)[0], Matrix.Translation((0,0,h))), l]+([] if up else [(l[0], Matrix.Translation((0,0,.35)) @ Matrix.Rotation(1, 4, 'Z') @ Matrix.Scale(.7, 4))]))
    # 라벤더, 풀, 잎다발
    v = []
    for i in range(26): a = i*2.4; z = .45+i*.022; v.append((petals([dict(n=3, L=.075, W=.035, up=.5, c=('#7f63c4', '#c3aef0'))], (2,2)), Matrix.Translation((math.cos(a)*.035, math.sin(a)*.035, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(.9, 4, 'Y')))
    FLW['lav+'] = fuse(v+[(stem(.5)[0], Matrix.Translation((0,0,.5))), leaf(.42, .03, 1.3, 6, 0, .5)])
    def tuft(n, h, w, c): return petals([dict(n=1, L=h*R.uniform(.6,1.1), W=w, tip='point', up=R.uniform(.95,1.5), curl=R.uniform(.3,1.1), a=R.random()*TAU, r0=R.uniform(0,.10), cup=.6, c=c) for _ in range(n)], (4,2))
    FLW['grass'] = tuft(11, .34, .016, ('#4d8a3f', '#a9d068')); FLW['grass2'] = tuft(9, .26, .020, ('#5b9a48', '#c3dc7c')); FLW['fern'] = tuft(12, .55, .05, ('#3f7d45', '#8fc873'))
    lf = lambda c: petals([dict(n=1, L=R.uniform(.20,.30), W=.085, tip='point', up=R.uniform(.1,1.1), curl=.6, a=i*2.4, cup=.4, r0=R.uniform(0,.07), c=c) for i in range(6)], (3,2))
    for k, c in {'leaf': ('#3f7a42', '#86bd62'), 'leafl': ('#5e9a4e', '#b6d980'), 'leafd': ('#2f6a48', '#6fa968'), 'leafp': ('#e58aa8', '#ffdce6'), 'leafv': ('#9d7fd6', '#e6d8fb'), 'leafy': ('#e8b23a', '#fff0b0')}.items(): FLW[k] = lf(c)
# 흩뿌리기: 낱개마다 작은 네모를 만들고 그 자리에 본을 찍는다. L = [(자리, 위쪽, 크기, 돌림)…]
def scatter(name, L):
    if not L: return None
    v = []; f = []
    for p, n, s, a in L:
        q = Vector((0,0,1)).rotation_difference(Vector(n).normalized()) @ Quaternion((0,0,1), a); b = len(v)
        for x, y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)): v.append(Vector(p)+q @ Vector((x*s, y*s, 0)))
        f.append((b, b+1, b+2, b+3))
    o = ob(mesh(v, f), smooth=False); c = ob(FLW[name] if isinstance(name, str) else name, smooth=False); c.parent = o; o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False; return o
def one(k, x, y, z, s=1, n=(0,0,1), a=None): scatter(k, [((x,y,z), n, s, R.random()*TAU if a is None else a)])
up = lambda t=.25: (R.gauss(0,t), R.gauss(0,t)-.05, 1)
# 잎 구름: 겹친 공 겉에만 잎과 꽃을 붙인다
def cloud(blobs, leaf='leaf', n=60, s=1, core='#3c6b3e', fl=(), fn=0, fs=.5):
    L = []; F = {}
    for i, (x, y, z, r) in enumerate(blobs):
        ball(mat(core, .9), x, y, z, r*.86, n=16)
        for h in range(int(n*r*r*4)):
            d = Vector((R.gauss(0,1), R.gauss(0,1), R.gauss(0,1))).normalized(); p = Vector((x,y,z))+d*r*R.uniform(.88,1.03)
            if d.z < -.6 or any((p-Vector(b[:3])).length < b[3]*.9 for j, b in enumerate(blobs) if j != i): continue
            t = d+Vector((R.gauss(0,.4), R.gauss(0,.4), R.gauss(0,.4)+.25)); (F.setdefault(R.choice(fl), []).append((p+d*.04, d+Vector((0,-.35,.2)), fs*R.uniform(.8,1.2), R.random()*TAU)) if fl and R.random() < fn else L.append((p, t, s*R.uniform(.75,1.3), R.random()*TAU)))
    scatter(leaf, L); [scatter(k, q) for k, q in F.items()]
def stone(m, x, y, z, a, b, h, rot=0):
    o = ball(m, x, y, z, a, b, h, (0,0,rot), 14)
    for q in o.data.vertices: q.co *= 1+.13*math.sin(q.co.x*9+x*5)*math.cos(q.co.y*8+y*7)
    return o
