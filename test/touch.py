"""폰처럼 손가락으로: 처음 온 사람이 1단계를 깰 때까지. 그래픽칩이 되는 기기, 안 되는 기기, 도중에 죽는 기기"""
from lib import *
def go(p, name, args, init=''):
    b = p.chromium.launch(args=args); c = b.new_context(**{**p.devices['Galaxy S9+'],'locale':'ko-KR','device_scale_factor':3}); g = page(b, ctx=c, met=False, init=init); cdp = c.new_cdp_session(g)
    def touch(a, z=None, n=5):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':a[0],'y':a[1]}]})
        for i in range(1, n+1 if z else 0): cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':a[0]+(z[0]-a[0])*i/n,'y':a[1]+(z[1]-a[1])*i/n}]}); g.wait_for_timeout(10)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    def tap(s): r = g.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}", s); touch(r)
    tap('#w2'); g.wait_for_selector('#pin .now'); g.wait_for_timeout(600); tap('#pin .now'); g.wait_for_selector('#lvG'); g.wait_for_timeout(400); tap('#lvG'); g.wait_for_timeout(1500); n = 0
    M = "(()=>{const e=T.G.bs[0]?.e,v=T.G.bs[0]?.v;if(!e||e.over||e.fin)return null;const m=e.moveList()[0];return m&&[v.P(m.a%8+.5,(m.a>>3)+.5),v.P(m.b%8+.5,(m.b>>3)+.5),e.used]})()"
    mode0 = g.evaluate('T.GL.mode')
    while n < 20:
        g.wait_for_function('!T.G.bs[0]||T.G.bs[0].e.over||!T.G.bs[0].e.busy', timeout=60000); m = g.evaluate(M)
        if not m: break
        if n == 2 and name == '도중에 죽음': g.evaluate("document.getElementById('gl').getContext('webgl2').getExtension('WEBGL_lose_context').loseContext()"); g.wait_for_timeout(500)
        touch(m[0], m[1])
        try: g.wait_for_function(f'!T.G.bs[0]||T.G.bs[0].e.used>{m[2]}', timeout=15000)
        except Exception: print(name, n, m, g.evaluate('(()=>{const b=T.G.bs[0],e=b.e;return{scr:T.X.scr,dlg:document.getElementById("dlg").open,used:e.used,sel:b.v.sel,busy:e.busy,dirty:e.dirty,over:e.over,fin:e.fin,moves:e.moves,sw:e.swaps,pause:T.G.pause,cd:T.G.cd,el:document.elementFromPoint('+str(m[0][0])+','+str(m[0][1])+')?.id,dpr:T.GL.dpr,mode:T.GL.mode}})()'), g.errs); g.screenshot(path='/tmp/fail.png'); raise
        n += 1
        if n == 3: g.screenshot(path=str(SHOT/f'touch_{len(name)}.png'))
    g.wait_for_function('document.getElementById("dlg").open', timeout=60000); print(name, mode0, '→', g.evaluate('T.GL.mode'), f'{n}번 밀어', g.inner_text('#dl h2'), g.errs); assert not g.errs; b.close()
with sync_playwright() as p: go(p, '그래픽칩', ARGS); go(p, '없음', ['--disable-gpu','--disable-3d-apis']); go(p, '도중에 죽음', ARGS)
