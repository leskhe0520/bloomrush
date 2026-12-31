"""화면 크기와 언어마다 넘침, 겹침, 잘림, 옮기지 않은 글을 찾는다"""
import sys
from lib import *
SZ = [(320,568),(360,640),(360,780),(390,844),(430,932),(600,960),(717,512),(768,1024),(820,1180),(568,320),(667,375),(844,390),(1024,600),(1024,768),(1280,720),(1440,900),(1920,1080)]
CHK = """(scr=>{const o=[],W=innerWidth,H=innerHeight,vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!='hidden'};
 const root=scr=='dlg'?document.getElementById('dl'):document.getElementById(scr);for(const e of root.querySelectorAll('*')){if(e.closest('svg')&&e.tagName!='svg'||!vis(e)||e.closest('#path')||e.matches('.vh'))continue;const r=e.getBoundingClientRect();const t=e.tagName+'#'+e.id+'.'+(e.className.baseVal??e.className)+':'+(e.textContent||'').trim().slice(0,26);
  if(r.left<-1.5||r.right>W+1.5)o.push('가로 넘침 '+t);if(scr!='dlg'&&!e.closest('#coach')&&(r.top<-1.5||r.bottom>H+1.5))o.push('세로 넘침 '+t);
  if(!e.children.length&&(e.textContent||'').trim()&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline'&&getComputedStyle(e).textOverflow!='ellipsis')o.push('글 넘침 '+t);
  if((e.tagName=='BUTTON'||e.matches('.seg span'))&&e.scrollHeight>e.clientHeight+3)o.push('단추 넘침 '+t);if(e.tagName=='BUTTON'&&scr!='game'&&(r.height<38||r.width<38)&&!e.matches('.lk,.bf button'))o.push('작은 단추 '+t+' '+r.height)}
 if(scr=='game'){const a=T.G.bs.map(b=>b.v.r);for(const r of a){if(r.s<(a.length>1?20:26))o.push('작은 판 '+r.s.toFixed(1));for(const id of['bar','hud','side','coach']){const e=document.getElementById(id);if(e.hidden||!e.innerHTML)continue;if(T.G.c.local&&id=='bar'&&W>H)continue;const q=e.getBoundingClientRect();if(q.width&&r.x+r.s*8>q.left+3&&r.x<q.right-3&&r.y+r.s*8>q.top+3&&r.y<q.bottom-3&&!(T.G.c.local&&id=='hud'&&W<H))o.push('판과 겹침 '+id)}}}return[...new Set(o)].slice(0,6)})"""
langs = sys.argv[1].split(',') if len(sys.argv) > 1 else ['ko']; szs = SZ if len(sys.argv) < 3 else [SZ[int(i)] for i in sys.argv[2].split(',')]
LOC = {'ko':'ko-KR','en':'en-US','ja':'ja-JP','zh':'zh-CN','tw':'zh-TW','es':'es-ES'}; bad = 0
with sync_playwright() as p:
    b = launch(p)
    for l in langs:
        g = page(b, loc=LOC[l], st={'lv':{str(i):{'s':2,'b':9000} for i in range(44)},'top.blitz':[[123450,'2026-12-01']],'cfg':{'mu':0,'calm':1},'daily':{'2026-12-28':1234},'yard':{'bed':0,'mail':1,'cat':2,'fount':0},'st':{'cc':[120,700,2600,40,99999,99,700]}})
        for w, h in szs:
            g.set_viewport_size({'width':w,'height':h})
            def look(n, scr, wait=260):
                global bad
                g.wait_for_timeout(wait); r = g.evaluate(CHK+f"('{scr}')"); miss = g.evaluate('[...(T.miss||[])]')
                if r: bad += len(r); print(l, f'{w}x{h}', n, r)
                if l in ('en','ko') and (w,h) in ((390,844),(844,390),(1280,720),(320,568),(820,1180)) or l != 'ko' and w == 390: g.screenshot(path=str(SHOT/f'sz_{l}_{w}x{h}_{n}.png'))
            g.evaluate("T.close();T.X.go('home')"); look('home','home')
            g.evaluate("T.X.go('map')"); look('map','map')
            g.evaluate("T.X.go('yard')"); look('yard','yard'); g.evaluate("T.store.set('mile',{10:1});T.Y.visit('room')"); look('room','yard'); g.evaluate("T.Y.visit('yard')"); g.evaluate("document.querySelector('#yNext .ok').click()"); look('pick','dlg',160); g.evaluate("T.close()")
            g.evaluate("T.X.go('game');T.playLevel(26)"); look('level','game',900)
            g.evaluate("T.X.go('game');T.playBlitz()"); look('blitz','game')
            g.evaluate("T.X.go('game');T.playDuel({op:[6],t:60,atk:1})"); look('duel1','game'); g.evaluate("T.X.go('game');T.playDuel({op:[4,5,6],t:60,atk:1})"); look('duel3','game')
            g.evaluate("T.X.go('game');T.race({k:'net',t:90,seed:5,riv:1,rivals:[0,1,2,3,4,5,6].map(b=>({b,n:'WWWWWWWWWWWW'}))});T.G.riv.forEach((r,i)=>r.e.score=123456*(i+1))"); look('net8','game')
            g.evaluate("T.X.go('game');T.playLocal({t:60,atk:1})"); look('local','game')
            for k in ((5,1),(11,2)): g.evaluate(f"T.X.go('home');T.lesson({k[0]});" + "document.getElementById('cN')?.click();"*k[1]); look(f'les{k[0]}','game')
            g.evaluate("T.X.go('home')")
            for i in ('mRec','mShop','mSet','mLearn','mDuel','mTwo','mBook','mTrack'): g.evaluate(f"document.getElementById('{i}').click()"); look(i,'dlg',160); g.evaluate('T.close()')
            g.evaluate("T.levelCard(19)"); look('card','dlg',160); g.evaluate('T.close();T.Y.bouquet()'); look('mBou','dlg',160); g.evaluate("T.close();T.levelCard(27)"); look('card2','dlg',160); g.evaluate("T.close();T.X.go('home');T.store.set('gift',{});T.Y.home();T.Y.gift()"); look('gift','dlg',160); g.evaluate("T.close()"); look('homeg','home',160)
        m = g.evaluate('[...T.miss]'); 
        if m: print(l, '옮기지 않은 글', m); bad += 1
        if g.errs: print(g.errs[:3]); bad += 1
        g.close()
print('문제', bad)
