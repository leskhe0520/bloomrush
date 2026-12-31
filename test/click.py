"""화면을 건너뛰지 않고 진짜 단추만 눌러서 모든 길을 간다. 시간만 빨리 감는다. 끝에는 아무 데나 마구 누르기"""
import random
from lib import *
FF = "(k=>{const G=T.G;let n=0;while(G.on&&!G.done&&n<60*400){T.pump(1/60);n++;if(k&&n%40==0&&G.cd<=0)for(const b of G.bs){const m=b.e.moveList()[0];if(m)b.e.swap(m.a,m.b)}}return G.bs[0]?.e.over})"
def main():
    with sync_playwright() as p:
        b = launch(p); g = page(b, st={'lv':{str(i):{'s':1,'b':1} for i in range(8)},'coin':900,'cfg':{'mu':0}}); vis = lambda s: g.is_visible(s)
        def play(name):
            g.wait_for_timeout(250); assert vis('#game') and not vis('#map') and not vis('#home') and g.evaluate('T.G.on'), name+': 게임 화면이 안 나옴'
            r = g.evaluate("(()=>{const v=T.G.bs[0].v.r;return[v.x,v.y,v.s]})()"); assert r[2] > 20 and r[0] >= 0 and r[1] > 40, (name, r)
        def dlg():
            g.wait_for_function('document.getElementById("dlg").open', timeout=9000); g.wait_for_timeout(250); 
            if vis('#fE'): g.click('#fE'); g.wait_for_timeout(300)
            return g.inner_text('#dl h2')
        def node(n): g.evaluate(f"document.querySelector('#pin [data-n=\"{n}\"]').scrollIntoView({{block:'center'}})"); g.dispatch_event(f'#pin [data-n="{n}"]', 'click'); g.wait_for_timeout(150)
        # 모험: 지도 → 카드 → 놀이 → 다음 단계 → 겨루기 단계 → 다음
        g.click('#mAdv'); node(8); g.click('#lvG'); play('9단계')
        for t in range(12):
            r = g.evaluate(FF+'(1)'); d = dlg()
            if r == 'win': break
            g.click('#fA'); play('다시 하기')
        print('9단계', d); g.click('#rN'); g.wait_for_timeout(200); assert vis('#lvG'); g.click('#lvG'); play('10단계 겨루기'); g.evaluate(FF+'(1)'); print('10단계', dlg()); g.click('#rG'); g.wait_for_timeout(300); g.click('#gB'); g.wait_for_selector('#gD', state='visible', timeout=9000); g.click('#gD'); g.wait_for_timeout(200); g.click('#lvG'); play('11단계'); g.evaluate("T.G.bs[0].e.moves=0;T.G.bs[0].e.busy=true;T.G.bs[0].e.dirty=true"); g.evaluate(FF+'(0)'); print('실패 창', dlg()); g.click('#fR'); g.wait_for_timeout(500); play('5수 더'); assert g.evaluate('T.G.bs[0].e.moves') == 5; g.evaluate("T.G.bs[0].e.moves=0;T.G.bs[0].e.busy=true;T.G.bs[0].e.dirty=true"); g.evaluate(FF+'(0)'); dlg(); g.click('#fA'); play('실패 뒤 다시'); g.click('#gMenu'); g.click('#uA'); play('메뉴에서 다시'); g.click('#gMenu'); g.click('#uX'); g.wait_for_timeout(200); assert vis('#map') and not vis('#game'); node(0); g.click('#lvG'); play('지난 단계'); g.evaluate(FF+'(1)'); dlg(); g.click('#rH'); g.wait_for_timeout(200); assert vis('#map'); g.click('#pBack'); assert vis('#home'); print('모험 길 확인')
        for i, pre in (('mBlitz',None),('mDaily',None),('mDuel','#dG'),('mTwo','#dG'),('mClas',None),('mZen',None)):
            g.click('#'+i); 
            if pre: g.click(pre)
            play(i); g.click('#gMenu'); g.wait_for_timeout(100); g.click('#uR'); assert not g.evaluate('T.G.pause'); g.click('#gMenu'); g.click('#uS'); g.wait_for_timeout(150); g.click('#dl [data-x]'); g.wait_for_timeout(200); assert not g.evaluate('T.G.pause'), i+' 설정 뒤 멈춤'
            if i != 'mZen':
                g.click('#gMenu'); g.click('#uA'); play(i+' 다시')
                if i != 'mClas': g.evaluate(FF+'(1)'); dlg(); g.click('#rA'); play(i+' 한 번 더'); g.evaluate(FF+'(1)'); dlg(); g.click('#rH'); g.wait_for_timeout(150); assert vis('#home'), i; print(i, '확인'); continue
            g.click('#gMenu'); g.click('#uX'); g.wait_for_timeout(150); assert vis('#home'), i; print(i, '확인')
        g.click('#mLearn'); g.click('.les [data-l="10"]'); play('강의')
        for k in range(4): g.click('#cN'); g.wait_for_timeout(120)
        dlg(); g.click('#dl .bt.go'); play('다음 강의'); g.click('#gMenu'); g.click('#uX'); dlg(); g.click('#lP'); g.click('.pzl [data-i="0"]'); play('문제'); g.click('#gMenu'); g.click('#uX'); dlg(); g.click('#dl [data-x]'); print('강의, 문제 길 확인'); assert not g.errs, g.errs
        # 마구 누르기
        random.seed(5); J = "(()=>{const o=[...document.querySelectorAll(document.getElementById('dlg').open?'#dl button,#dl label':'main:not([hidden]) button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&!e.disabled&&!['mNet','bI','bO','rS','yPic','bZ','gB'].includes(e.id)&&!e.classList.contains('lk0')});return o.length})()"
        for k in range(500):
            if random.random() < .45 and g.evaluate('T.G.on') and not g.evaluate('document.getElementById("dlg").open'):
                x, y = random.randint(5, 385), random.randint(150, 700); g.mouse.move(x, y); g.mouse.down(); g.mouse.move(x+random.choice([-45,0,45]), y+random.choice([-45,0,45])); g.mouse.up()
                if random.random() < .15: g.evaluate("for(let i=0;i<1500;i++)T.pump(1/60)")
            else: g.evaluate("(q)=>{const o=[...document.querySelectorAll(document.getElementById('dlg').open?'#dl button,#dl label':'main:not([hidden]) button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&!e.disabled&&!['mNet','bI','bO','rS','yPic','bZ','gB'].includes(e.id)&&!e.classList.contains('lk0')});o[q*o.length|0]?.click()}", random.random())
            s = g.evaluate("[T.X.scr,T.G.on,['home','map','game','yard'].filter(k=>!document.getElementById(k).hidden).join()]"); assert s[2] == s[0] and s[1] == (s[0]=='game') and not g.errs, (k, s, g.errs[:2])
        print('마구 누르기 500번 확인')
main()
