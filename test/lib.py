import json, pathlib, http.server, threading, functools
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).parent.parent; SHOT = ROOT/'test/shots'; SHOT.mkdir(exist_ok=True)
ARGS = ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
class _Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
_srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_Q, directory=str(ROOT/'docs'))); threading.Thread(target=_srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{_srv.server_port}/'
# 새 사람으로 연다. st 에 저장값을 넣어 두면 그 상태로 시작한다
def page(b, w=390, h=844, url=URL, st=None, init='', ctx=None, loc='ko-KR', touch=False, met=True, dpr=1):
    c = ctx or b.new_context(viewport={'width':w,'height':h}, locale=loc, has_touch=touch, device_scale_factor=dpr); g = c.new_page(); g.errs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('console', lambda m: m.type=='error' and 'net::' not in m.text and 'WebSocket' not in m.text and g.errs.append(m.text))
    s = dict(st or {}); 
    if met: s['met'] = 1; s.setdefault('gift', {'d':'9999-12-31','n':0})
    g.add_init_script('window.__t=t=>window.T=t;window.__brokers=window.__brokers||[];window.__relays=window.__relays||[];' + init + f'if(!localStorage.getItem("gemrush.seen")){{localStorage.setItem("gemrush.seen","1");const s={json.dumps(s)};for(const k in s)localStorage.setItem("gemrush."+k,JSON.stringify(s[k]))}}')
    g.goto(url); g.wait_for_function('window.T', timeout=60000); return g
# 컴퓨터처럼 스스로 두게 한다
AUTO = "window.__auto=setInterval(()=>{const G=T.G;if(!G.on||G.pause||G.cd>0)return;for(const b of G.bs){const m=b.e.moveList()[0];if(m)b.e.swap(m.a,m.b)}},window.__ms||120)"
def launch(p, **k): return p.chromium.launch(args=ARGS, **k)
