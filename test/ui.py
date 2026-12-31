"""모든 놀이 방법을 끝까지 둬 본다. 시간은 빨리 감는다"""
from lib import *
FAST = """(max=>{const G=T.G;let n=0;while(G.on&&!G.done&&n<max){T.pump(1/60);n++;if(n%7==0&&G.cd<=0)for(const b of G.bs){const m=b.e.moveList()[0];if(m)b.e.swap(m.a,m.b)}}return[n,G.done,G.bs[0]?.e.score]})"""
def main():
    with sync_playwright() as p:
        b = launch(p); g = page(b, st={'lv':{str(i):{'s':1,'b':1} for i in range(99)},'coin':5000})
        def run(name, js, shot=None, until='dlg.open'):
            g.evaluate(f"T.close();T.X.go('game');{js}"); r = g.evaluate(FAST+'(60*400)'); g.wait_for_function('document.getElementById("dlg").open', timeout=9000); g.wait_for_timeout(700)
            t = g.inner_text('#dl h2'); print(name, r, '→', t, g.errs[:2]); assert not g.errs
            if shot: g.wait_for_timeout(1500); g.screenshot(path=str(SHOT/f'{shot}.png'))
        run('60초','T.playBlitz()','blitz_end'); run('오늘','T.playDaily()','daily_end'); run('겨루기','T.playDuel({op:[0,3,5],t:60,atk:1})','duel_end'); run('둘이서','T.playLocal({t:60,atk:1})','local_end')
        for n in (0,9,25,45,65,85,99): run(f'{n+1}단계', f'T.playLevel({n})', f'lv{n+1}_end' if n in (0,9) else None)
        # 클래식: 이어 하기
        g.evaluate("T.close();T.X.go('game');T.playClassic(true)"); g.evaluate(FAST+'(3000)'); g.evaluate("(()=>{for(let i=0;i<900;i++)T.pump(1/60)})()"); s = g.evaluate("[T.G.bs[0].e.score,T.G.bs[0].e.pack()]"); g.evaluate("T.X.go('home');T.X.go('game');T.playClassic()"); g.wait_for_timeout(300); s2 = g.evaluate("[T.G.bs[0].e.score,T.G.bs[0].e.pack()]"); print('클래식 이어 하기', s[0], s==s2); assert s == s2
        g.evaluate("T.X.go('home');T.X.go('game');T.playZen()"); g.evaluate(FAST+'(2000)')
        # 도구
        g.evaluate("T.X.go('home');T.X.go('game');T.playLevel(3)"); g.wait_for_timeout(600); g.click('#side [data-k=hammer]'); bx = g.evaluate("(()=>{const v=T.G.bs[0].v;return v.P(4.5,4.5)})()"); g.mouse.click(*bx); g.wait_for_timeout(1500); print('망치', g.evaluate("T.M.tools()")); assert g.evaluate("T.M.tools().hammer") == 2
        g.wait_for_function('!T.G.bs[0].e.busy'); g.click('#side [data-k=mix]'); g.wait_for_timeout(900); assert g.evaluate("T.M.tools().mix") == 3 and g.evaluate("T.RW.left('shuffle')") == 1
        g.wait_for_function('!T.G.bs[0].e.busy')
        # 실제로 밀어 보기
        m = g.evaluate("(()=>{const e=T.G.bs[0].e,v=T.G.bs[0].v,m=e.moveList()[0];return[v.P(m.a%8+.5,(m.a>>3)+.5),v.P(m.b%8+.5,(m.b>>3)+.5),e.moves]})()"); g.mouse.move(*m[0]); g.mouse.down(); g.mouse.move(*m[1], steps=4); g.mouse.up(); g.wait_for_timeout(1500); assert g.evaluate("T.G.bs[0].e.moves") == m[2]-1; print('밀기 확인')
        m = g.evaluate("(()=>{const e=T.G.bs[0].e,v=T.G.bs[0].v,m=e.moveList()[0];return[v.P(m.a%8+.5,(m.a>>3)+.5),v.P(m.b%8+.5,(m.b>>3)+.5),e.moves]})()"); g.wait_for_function("!T.G.bs[0].e.busy"); g.mouse.click(*m[0]); g.mouse.click(*m[1]); g.wait_for_timeout(900); print('눌러서 바꾸기', g.evaluate("T.G.bs[0].e.moves"), m[2])
        # 강의: 걸음마다 시킨 대로
        for k in range(12):
            g.evaluate(f"T.close();T.X.go('home');T.lesson({k})"); steps = g.evaluate(f"T.LES[{k}][2].length")
            for i in range(steps):
                g.wait_for_timeout(120); bad = g.evaluate(f"(()=>{{const s=T.LES[{k}][2][{i}];if(!s.b&&!s.task)return null;const e=T.lessonEngine(s);const C=e.colors();const o=[];for(let y=0;y<8;y++)for(let x=0;x<8;x++){{const i=y*8+x;if(x<6&&C[i]>=0&&C[i]==C[i+1]&&C[i]==C[i+2])o.push('h'+i);if(y<6&&C[i]>=0&&C[i]==C[i+8]&&C[i]==C[i+16])o.push('v'+i)}}if(s.mv&&!e.legal(...s.mv))o.push('막힌 수');if((s.task||s.mark)&&!e.moveList().some(s.pick||(()=>true)))o.push('둘 곳 없음');return o}})()")
                assert not bad, (k, i, bad)
                if k in (3,8,9) and i in (0,1): g.screenshot(path=str(SHOT/f'les{k}_{i}.png'))
                if g.query_selector('#cN') is None: g.evaluate(f"(()=>{{const s=T.LES[{k}][2][{i}],G=T.G,c=G.c;if(s.mv)G.bs[0].e.swap(...s.mv);for(let n=0;n<60*240&&!document.getElementById('cN');n++){{T.pump(1/60);if(s.task&&n%9==0){{const m=G.bs[0].e.moveList().filter(m=>!s.allow||s.allow(m.a,m.b))[0];if(m)G.bs[0].e.swap(m.a,m.b)}}}}}})()")
                assert g.query_selector('#cN'), (k, i, '넘어가지 않음'); g.click('#cN')
            g.wait_for_function('document.getElementById("dlg").open'); assert not g.errs, g.errs
        print('강의 12강 통과')
        # 문제: 답대로 두기
        for k in range(0, 120, 7):
            r = g.evaluate(f"(()=>{{T.close();T.X.go('home');T.puzzle({k});const G=T.G,e=G.bs[0].e;let ok=false;const q=T.PZ[{k}];for(const a of q.a){{e.swap(...a);for(let n=0;n<600;n++)T.pump(1/60)}}return !!JSON.parse(localStorage.getItem('gemrush.pz'))[{k}]}})()"); assert r, k
        print('문제집 통과'); g.wait_for_timeout(1200)
        # 창 모두 열어 보기
        g.evaluate("T.X.go('home')")
        for i in ('mRec','mShop','mSet','mLearn','mDuel','mTwo'): g.click('#'+i); g.wait_for_timeout(350); g.screenshot(path=str(SHOT/f'{i}.png')); g.evaluate('T.close()')
        assert not g.errs, g.errs; print('끝')
main()
