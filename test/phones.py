"""실제 폰 크기와 노치, 홈 막대 여백을 흉내 내어 화면마다 잘림, 겹침, 작은 단추를 찾는다"""
import sys
from lib import *
src = (ROOT/'test/sizes.py').read_text(); CHK = src[src.index('CHK = """')+9:src.index('"""\nlangs')]
PH = {'아이폰 SE':(375,667,20,0,2),'아이폰 13 mini':(375,812,50,34,3),'아이폰 16':(393,852,59,34,3),'아이폰 16 Pro Max':(440,956,62,34,3),'갤럭시 S':(360,780,32,20,3),'갤럭시 S Ultra':(412,915,34,20,3),'갤럭시 A 작은 화면':(320,640,24,16,2),'폴드 접음':(344,882,30,20,3),'폴드 폄':(690,829,30,20,2.5),'플립':(360,880,34,20,3),'아이패드':(820,1180,24,20,2),'아이폰 가로':(852,393,0,21,3),'갤럭시 가로':(780,360,0,16,3)}
def main():
    bad = 0
    with sync_playwright() as p:
        b = launch(p)
        for n, (w, h, t, m, d) in PH.items():
            side = 59 if w > h else 0; g = page(b, w=w, h=h, dpr=d, touch=True, st={'lv':{str(i):{'s':3,'b':1} for i in range(44)},'cfg':{'mu':0,'calm':1},'yard':{'bed':0,'mail':1,'cat':2,'fount':0}}); g.add_style_tag(content=f':root{{--sat:{t}px!important;--sab:{m}px!important;--sal:{side}px!important;--sar:{side}px!important}}'); g.evaluate("dispatchEvent(new Event('resize'))")
            def look(k, scr, wait=260):
                nonlocal bad
                g.wait_for_timeout(wait); r = g.evaluate(CHK+f"('{scr}')")
                if scr != 'dlg': r += g.evaluate(f"(()=>{{const o=[];for(const e of document.querySelectorAll('#{scr} button')){{const r=e.getBoundingClientRect();if(r.width&&!e.closest('#path')&&(r.top<{t}-1||r.bottom>{h}-{m}+1||r.left<{side}-1||r.right>{w}-{side}+1))o.push('노치나 막대에 가림 '+e.id+e.textContent.slice(0,9))}}return o.slice(0,4)}})()")
                if r: bad += len(r); print(n, k, r)
                if n in ('아이폰 16','갤럭시 S','폴드 폄','아이폰 가로'): g.screenshot(path=str(SHOT/f'ph_{n}_{k}.png'))
            look('첫 화면','home'); g.evaluate("T.X.go('yard')"); look('정원','yard',500); g.evaluate("T.store.set('mile',{10:1});T.Y.visit('room')"); look('내 방','yard',500); g.evaluate("T.X.go('map')"); look('지도','map'); g.evaluate("T.X.go('game');T.playLevel(26)"); look('모험','game',900); s = g.evaluate('T.G.bs[0].v.r.s'); g.evaluate("T.X.go('game');T.playBlitz()"); look('러쉬','game'); g.evaluate("T.X.go('home');T.close();T.Y.bouquet()"); look('꽃다발','dlg'); g.evaluate("T.close();document.getElementById('mSet').click()"); look('설정','dlg')
            print(f'{n} {w}x{h} 칸 {s:.0f}px' + (' (손끝에 작음)' if s < 36 else '')); 
            if g.errs: print(g.errs[:2]); bad += 1
            g.close()
    print('문제', bad)
main()
