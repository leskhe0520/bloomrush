"""보상: 매니저의 갈래(무광고, 끝까지 봄, 취소, 실패, 응답 없음, 두 번 누르기, 판을 떠남)와 게임 연결"""
from lib import *
from PIL import Image
LOSE = "(()=>{const e=T.G.bs[0].e;e.moves=0;e.busy=e.dirty=true})()"
FAKE = "T.RW.CFG.AD_ENABLED=true;T.RW.CFG.LOAD_TIMEOUT=400;window.cb=null;window.shown=0;T.RW.use({show(t,c){shown++;window.cb=c}})"
def main():
    with sync_playwright() as p:
        b = launch(p); n = [0]
        def S(): n[0] += 1; g.screenshot(path=f'/tmp/rw{n[0]}.png')
        st = {'cfg':{'mu':0},'coin':500,'tools':{'hammer':1,'hand':1,'mix':1},'lv':{str(i):{'s':2,'b':1} for i in range(20)}}
        ev = lambda s: g.evaluate(s); L = lambda t: ev(f"T.RW.left('{t}')"); idle = lambda: g.wait_for_function("T.G.on&&T.G.bs[0].e.canTool()", timeout=20000); dl = lambda: g.wait_for_function('document.getElementById("dlg").open', timeout=20000)
        g = page(b, dpr=2, st=st); ev("T.X.go('game');T.playLevel(12)"); g.wait_for_timeout(1500); idle()
        # 부스터 셋
        for k, lim in (('cross',1),('bomb',0)):
            m = ev('T.G.bs[0].e.moves'); g.click('#side [data-k=boost]'); g.wait_for_timeout(300); g.click(f'[data-b={k}]'); g.wait_for_timeout(150)
            if k == 'cross': S()
            g.click('#bG'); g.wait_for_timeout(450)
            if k == 'cross': S()
            assert L('booster') == lim and ev('T.G.boost.k') == k
            i = ev("T.G.bs[0].e.g.findIndex((p,i)=>p&&p.k==0&&i>17&&i<46&&i%8>0&&i%8<7)"); c0 = ev('T.G.bs[0].e.cleared'); q = ev(f"(()=>{{const r=T.G.bs[0].v.r;return[r.x+({i}%8+.5)*r.s,r.y+(({i}>>3)+.5)*r.s]}})()"); g.mouse.click(*q); g.wait_for_timeout(330)
            if k == 'bomb': S()
            idle(); print(k, '지운 꽃', ev('T.G.bs[0].e.cleared')-c0); assert ev('T.G.boost') is None and ev('T.G.bs[0].e.moves') == m and ev('T.G.bs[0].e.cleared')-c0 >= 5
        g.click('#side [data-k=boost]'); assert not ev('document.getElementById("dlg").open'), '다 쓴 부스터가 열림'
        r = ev("(()=>{const e=T.G.bs[0].e,p=e.g.find(p=>p&&p.k==0&&p.c>=0),n=e.g.filter(q=>q&&q.k==0&&q.c==p.c).length,c=e.cnt[p.c];window.w=[p.c,c,n];return e.boost('color',p.i)})()"); assert r; idle(); assert ev('T.G.bs[0].e.cnt[w[0]]-w[1]>=w[2]'), '같은 꽃이 남음'
        # 섞기: 공짜 2번, 그다음 가진 것 1번, 그다음 사기 창
        for left, stock in ((1,1),(0,1),(0,0)):
            c = ev("T.G.bs[0].e.g.map(p=>p?.id).join()"); g.click('#side [data-k=mix]'); g.wait_for_timeout(200)
            if left: S()
            assert L('shuffle') == left and ev('T.M.tools().mix') == stock and ev("T.G.bs[0].e.g.map(p=>p?.id).join()") != c; assert ev('T.G.bs[0].e.g.every((p,i)=>!p||p.i==i)'); idle()
        g.click('#side [data-k=mix]'); g.wait_for_timeout(200); assert g.is_visible('#bY'); g.click('#dl [data-x]')
        # 이어하기 한 번, 그다음은 코인
        ev(LOSE); dl(); g.wait_for_timeout(900); S(); g.click('#fR'); g.wait_for_timeout(500); S(); assert ev('T.G.bs[0].e.moves') == 5 and L('continue') == 0; ev(LOSE); dl(); assert not g.query_selector('#fR'); g.click('#fM'); g.wait_for_timeout(300); assert ev('T.G.bs[0].e.moves') == 5; ev(LOSE); dl(); g.click('#fA'); g.wait_for_timeout(300); assert L('continue') == 1 and L('booster') == 2, '새 판에 횟수가 안 돌아옴'
        # 60초 러쉬 +15초
        ev("T.X.go('game');T.playBlitz();T.G.cd=.01"); g.wait_for_timeout(300); ev("(()=>{const e=T.G.bs[0].e,m=e.moveList()[0];e.swap(m.a,m.b)})()"); g.wait_for_timeout(1500); ev("T.G.bs[0].e.time=.05"); dl(); g.wait_for_timeout(700); S(); g.click('#fR'); g.wait_for_timeout(500); t = ev('T.G.bs[0].e.time'); assert 13 < t <= 15 and ev('T.G.bs[0].e.over') is None, t; ev("(()=>{const e=T.G.bs[0].e;e.busy=false;const m=e.moveList()[0];return e.swap(m.a,m.b)})()"); g.wait_for_timeout(300); ev("T.G.bs[0].e.time=.05"); dl(); assert g.is_visible('#rA'), '두 번째에는 결과가 바로'; assert not g.errs, g.errs; print('무광고 확인')
        # 광고 켬
        g = page(b, dpr=2, st=st); ev(FAKE); ev("T.X.go('game');T.playLevel(12)"); g.wait_for_timeout(1500); idle(); ev(LOSE); dl(); g.wait_for_timeout(300); assert '광고' in g.inner_text('#fR'); S()
        ev("document.querySelector('#fR').click();document.querySelector('#fR').click()"); assert ev('shown') == 1 and g.is_disabled('#fR'); g.wait_for_timeout(600); assert not g.is_disabled('#fR') and L('continue') == 1, '응답 없음 뒤'; ev("cb.onReward()"); assert L('continue') == 1, '늦은 응답이 먹힘'
        g.click('#fR'); ev("cb.onOpen()"); assert ev('T.G.pause'); g.wait_for_timeout(600); ev("cb.onCancel();cb.onReward()"); assert L('continue') == 1 and not ev('T.G.pause') and g.is_visible('#fR')
        g.click('#fR'); ev("cb.onError('nofill')"); assert L('continue') == 1; g.click('#fR'); ev("cb.onOpen();cb.onReward();cb.onReward()"); g.wait_for_timeout(200); assert L('continue') == 0 and ev('T.G.bs[0].e.moves') == 5; idle()
        g.click('#side [data-k=mix]'); assert ev('shown') == 4 and ev('T.M.tools().mix') == 0; g.wait_for_timeout(200); idle(); g.click('#side [data-k=mix]'); assert ev('shown') == 5; ev("T.X.go('game');T.playLevel(12);cb.onReward()"); assert L('shuffle') == 2, '떠난 판의 보상'
        ev("T.RW.use(null);T.RW.requestReward('booster',()=>{window.bad=1},()=>{},w=>{window.why=w})"); assert ev('why') and not ev('window.bad'); assert not g.errs, g.errs; print('광고 갈래 확인')
        W = Image.new('RGB', (390*n[0], 844)); [W.paste(Image.open(f'/tmp/rw{i+1}.png').convert('RGB').resize((390,844)), (i*390,0)) for i in range(n[0])]; W.save('/tmp/rwa.png')
main()
