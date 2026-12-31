"""나의 정원, 꽃말 도감, 꽃다발, 매일 선물을 진짜 단추로만 확인한다"""
from lib import *
from PIL import Image
IDS = 'bed mail bench lamp cat arch bird swing fount tea rabbit pond cart fence tree gaz ball bow'.split()
def main():
    with sync_playwright() as p:
        b = launch(p); S = lambda g, n: g.screenshot(path=str(SHOT/f'yard_{n}.png'))
        g = page(b, dpr=2, st={'gift':{},'coin':100,'cfg':{'mu':0},'lv':{str(i):{'s':3,'b':1} for i in range(4)},'st':{'cc':[120,40,700,0,2600,99,0]}})
        g.wait_for_selector('#gG'); g.wait_for_timeout(400); S(g,'gift'); c0 = g.evaluate("T.store.get('coin',0)"); g.click('#gG'); g.wait_for_timeout(300); assert g.evaluate("T.store.get('coin',0)") == c0+30; assert not g.is_visible('#mGift')
        g.wait_for_timeout(2600); S(g,'home')
        g.reload(); g.wait_for_function('window.T'); g.wait_for_timeout(500); assert not g.evaluate("document.getElementById('dlg').open"), '선물이 두 번'
        g.click('#mBook'); g.wait_for_timeout(900); S(g,'book'); c = g.evaluate("T.store.get('coin',0)"); assert c - c0 in (360, 390), c; g.click('#dl [data-x]'); g.click('#mBook'); g.wait_for_timeout(200); assert g.evaluate("T.store.get('coin',0)") == c; g.click('#dl [data-x]')
        (g.click('#mBook'), g.wait_for_timeout(250), g.click('#mBou')); g.wait_for_timeout(300)
        for i in (1,2,3,4): g.click(f'[data-f="{i}"]')
        g.click('[data-w="3"]'); g.fill('#bS', '늘 곁에 있어 줘서 정말 고마워요, 우리 오래 행복해요'); g.wait_for_timeout(200); S(g,'bouquet')
        with g.expect_download() as d: g.click('#bZ')
        d.value.save_as(SHOT/'bouquet.png'); print('꽃다발', Image.open(SHOT/'bouquet.png').size); g.click('#dl [data-x]')
        # 정원: 별 12개로 놓고, 모자라면 못 놓고, 모양을 바꾼다
        g.click('#mYard'); g.wait_for_timeout(500); assert g.inner_text('#yStar') == '12'; S(g,'0')
        g.click('#yNext button >> nth=0'); g.wait_for_timeout(400); g.click('[data-v="1"]'); g.wait_for_timeout(300); S(g,'pick'); g.click('#yOk'); g.wait_for_timeout(200); assert g.inner_text('#yStar') == '10' and g.evaluate("T.store.get('yard').bed") == 1
        for _ in range(2): g.click('#yTog'); g.wait_for_timeout(350); g.click('#yNext button >> nth=0'); g.click('#yOk'); g.wait_for_timeout(200)
        assert g.inner_text('#yStar') == '3'; g.click('#yTog'); g.wait_for_timeout(350); g.click('#yNext button >> nth=0'); assert not g.evaluate("document.getElementById('dlg').open"); g.click('#yBack'); assert g.is_visible('#home'); assert not g.errs, g.errs
        with_all = {k:i%3 for i,k in enumerate(IDS)}
        g = page(b, dpr=2, st={'cfg':{'mu':0,'nick':'은석'},'lv':{str(i):{'s':3,'b':1} for i in range(100)},'yard':with_all}); g.click('#mYard'); g.wait_for_timeout(700); S(g,'full')
        with g.expect_download() as d: g.click('#yPic')
        d.value.save_as(SHOT/'garden.png'); g.wait_for_timeout(100)
        g.mouse.click(*g.evaluate("T.Y.spot('fount',-80)")); g.wait_for_timeout(300); assert g.is_visible('#yOk'), '소품이 안 눌림'; g.click('[data-v="2"]'); g.click('#yOk'); assert g.evaluate("T.store.get('yard').fount") == 2
        f = g.evaluate("new Promise(r=>{let n=0,t=performance.now();const k=()=>{n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(k)};k()})"); print('초당', f); assert not g.errs, g.errs
        # 망가진 저장값
        for y in ('"x"','[1]','{"bed":9,"zz":1}','null'):
            g = page(b, st={'yard':json.loads(y),'book':json.loads(y),'gift':json.loads(y),'bou':json.loads(y)}); g.wait_for_timeout(200)
            if g.is_visible('#gG'): g.click('#gG')
            (g.click('#mBook'), g.wait_for_timeout(250), g.click('#mBou')); g.click('#dl [data-x]'); g.click('#mBook'); g.click('#dl [data-x]'); g.click('#mYard'); g.wait_for_timeout(200); assert not g.errs, (y, g.errs)
        # 단계를 깬 뒤 정원으로
        g = page(b, st={'lv':{str(i):{'s':3,'b':1} for i in range(8)}}); g.click('#mAdv'); g.evaluate("document.querySelector('#pin [data-n=\"8\"]').click()"); g.click('#lvG')
        for _ in range(12):
            r = g.evaluate("(()=>{const G=T.G;let n=0;while(G.on&&!G.done&&n<24000){T.pump(1/60);n++;if(n%40==0&&G.cd<=0){const m=G.bs[0].e.moveList()[0];if(m)G.bs[0].e.swap(m.a,m.b)}}return G.bs[0].e.over})()"); g.wait_for_function('document.getElementById("dlg").open'); g.wait_for_timeout(300)
            if r == 'win': break
            g.click('#fA')
        S(g,'win'); g.click('#rY'); g.wait_for_timeout(300); assert g.is_visible('#yard') and not g.is_visible('#game'); print('정원, 도감, 꽃다발, 선물 확인')
        o = [Image.open(SHOT/f'yard_{n}.png').convert('RGB').resize((390,844)) for n in ('gift','home','book','bouquet','0','pick','full','win')]; W = Image.new('RGB',(1560,1688)); [W.paste(x,(i%4*390,i//4*844)) for i,x in enumerate(o)]; W.save('/tmp/ga.png')
def T(g, k): return g.evaluate(f"(()=>{{const i=T.Y.items().find(i=>i.id=='{k}');return[i.x,i.y]}})()")
main()
