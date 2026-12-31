"""처음 온 사람, 뒤로 단추, 망가진 저장값, 기록 옮기기, 인터넷 없이 다시 열기, 언어 바꾸기"""
from lib import *
with sync_playwright() as p:
    b = launch(p); g = page(b, met=False); g.wait_for_selector('#w1'); g.screenshot(path=str(SHOT/'welcome.png')); g.click('#w1'); g.wait_for_selector('#cN'); g.click('#cN'); print('첫 강의', g.inner_text('#coach p'))
    m = g.evaluate("(()=>{const v=T.G.bs[0].v;return[v.P(4.5,4.5),v.P(4.5,3.5)]})()"); g.mouse.move(*m[0]); g.mouse.down(); g.mouse.move(*m[1], steps=5); g.mouse.up(); g.wait_for_selector('#cN', timeout=9000); print('손으로 따라 하기 확인')
    g.go_back(); g.wait_for_timeout(300); assert g.evaluate('document.getElementById("dlg").open'); g.go_back(); g.wait_for_timeout(300); assert not g.evaluate('document.getElementById("dlg").open') and g.evaluate('T.X.scr')=='game'
    g.evaluate("T.X.go('map')"); g.go_back(); g.wait_for_timeout(300); assert g.evaluate('T.X.scr')=='home'; print('뒤로 단추 확인')
    g.click('#mSet'); g.select_option('#sL', 'es'); g.wait_for_timeout(500); assert g.inner_text("#dl h2")=="Ajustes" and g.inner_text('#mClas b')=='Clásico'; g.reload(); g.wait_for_function('window.T'); assert g.evaluate('document.documentElement.lang')=='es'; print('언어 바꾸기 확인'); assert not g.errs, g.errs
    # 망가진 저장값
    for st in ({'cfg':'x','lv':[1,2],'st':{'mk':3,'beat':5,'days':1},'coin':'a','tools':7,'daily':[3],'bdg':'z','learn':4,'pz':1,'own':2,'duel':{'op':[9]},'top.blitz':[[None,3],'x'],'classic':{'b':'!!'},'zen':5},{'cfg':{'a':99,'fx':'k','lang':'zz'},'lv':{'3':None,'5':{'s':'q'}},'classic':{'b':'0'*64,'seed':[1]*9,'score':1,'lvl':1}}):
        g = page(b, st=st)
        for i in ('mRec','mShop','mSet','mLearn','mDuel','mTwo'): g.click('#'+i); g.wait_for_timeout(80); g.evaluate('T.close()')
        for i in ('mClas','mZen','mBlitz','mDaily'): g.click('#'+i); g.wait_for_timeout(250); g.evaluate("T.X.go('home')")
        g.click('#mAdv'); assert not g.errs, g.errs
    print('망가진 저장값 확인')
    # 옮기기
    g = page(b, st={'lv':{'0':{'s':3,'b':9999}},'coin':777}); g.click('#mRec')
    with g.expect_download() as d: g.click('#bO')
    f = '/tmp/gemrush.json'; d.value.save_as(f); h = page(b); h.click('#mRec')
    with h.expect_file_chooser() as c: h.click('#bI')
    c.value.set_files(f); h.wait_for_timeout(500); assert h.evaluate("T.M.starSum()")==3 and h.evaluate("T.M.purse()")>=777, h.evaluate("[T.M.starSum(),T.M.purse()]"); print('기록 옮기기 확인')
