"""세 대가 한 방에서: 모이기, 두 편, 컴퓨터, 겨루기, 새로 고침, 방장 이탈, 순위, 한 번 더. 먼저 node test/fake_broker.cjs"""
import sys, time
from lib import *
BR = 'window.__brokers=["ws://127.0.0.1:9001"];window.__relays=[];window.__ice=[];' + ('delete window.RTCPeerConnection;' if 'relay' in sys.argv else '')
with sync_playwright() as p:
    b = launch(p); P = [page(b, url=URL+'#t-abc123', init=BR, st={'cfg':{'nick':n,'a':a,'mu':0}}, loc=l) for n, a, l in (('은석',4,'ko-KR'),('Mia',0,'en-US'),('さくら',5,'ja-JP'))]
    for g in P: g.wait_for_function('T.O.N?.st?.seats.length==3', timeout=40000)
    P[0].wait_for_timeout(500); print('모임', P[0].evaluate('T.O.N.st.seats.map(s=>s.n)'), '직접', P[0].evaluate('T.O.N.net.info()'))
    P[1].click('[name=t][value="60"] + span'); P[1].click('[name=bots][value="1"] + span'); P[0].wait_for_function('T.O.N.st.opt.t==60&&T.O.N.st.opt.bots==1'); P[0].screenshot(path=str(SHOT/'net_lobby.png'))
    P[2].click('[data-k=say]'); P[2].click('[data-i="6"]'); P[0].wait_for_function('document.getElementById("toast").textContent'); print('한마디', P[0].inner_text('#toast'))
    P[2].click('[data-k=go]')
    for g in P: g.wait_for_function('T.G.c?.k=="net"', timeout=15000)
    for i, g in enumerate(P): g.evaluate(f'window.__ms={[350,600,900][i]}'); g.evaluate(AUTO)
    P[0].wait_for_timeout(14000); P[0].screenshot(path=str(SHOT/'net_play.png'))
    v = lambda g: g.evaluate('[T.G.bs[0].e.score,...T.G.riv.map(r=>[r.n,r.sc,!!r.bd,!!r.off])]')
    for g in P: print(v(g))
    s = P[1].evaluate('T.G.bs[0].e.score'); P[1].reload(); P[1].wait_for_function('window.T&&T.G.c?.k=="net"', timeout=30000); P[1].wait_for_timeout(500); s2 = P[1].evaluate('T.G.bs[0].e.score'); print('새로 고침', s, '→', s2); assert s2 >= s*.7; P[1].evaluate('window.__ms=600'); P[1].evaluate(AUTO)
    h = P[0].evaluate('T.O.N.st.host'); k = [g.evaluate('T.O.N.P.id') for g in P].index(h); print('방장', k); P[k].close(); R = [g for i, g in enumerate(P) if i != k]
    R[0].wait_for_function(f'T.O.N.st.host!="{h}"', timeout=60000); print('방장 바뀜')
    for g in R: g.wait_for_function('document.getElementById("dlg").open&&document.querySelector(".rank")', timeout=120000)
    R[0].wait_for_timeout(1500); R[0].screenshot(path=str(SHOT/'net_end.png')); L = [g.evaluate('[...document.querySelectorAll(".rank li")].map(x=>x.querySelector("em").textContent)') for g in R]; print('순위', L, [g.inner_text('.rank') for g in R][0].replace('\n',' ')); assert [x.replace(',','') for x in L[0]] == [x.replace(',','') for x in L[1]]
    R[0].click('#rA')
    for g in R: g.wait_for_function('T.O.N?.st?.ph=="lobby"', timeout=20000)
    R[1].wait_for_timeout(1500); print('다시 방으로', [g.evaluate('T.X.scr') for g in R], [g.evaluate('!!document.getElementById("nB")') for g in R]); R[0].click('[name=team][value="1"] + span'); R[1].wait_for_function('T.O.N.st.opt.team==1', timeout=15000); R[1].wait_for_timeout(700); R[1].screenshot(path=str(SHOT/'net_team.png'))
    for g in R: print(g.errs); assert not g.errs
