# 화면에 나올 수 있는 한국어 열쇠를 모두 모은다
import re,pathlib
W=pathlib.Path(__file__).parent.parent/'web'
SKIP={'위쪽b'}
def keys():
    K=[];add=lambda k:k not in K and K.append(k)
    pg=(W/'page.html').read_text()
    for x in re.findall(r'data-ta?="([^"]*)"',pg):add(x)
    for f in('base','app','game','learn','meta','online','view','garden','yard','journey','room','reward-config','reward-fx'):
        t=(W/(f+'.js')).read_text()
        for l in t.split('\n'):
            if l.strip().startswith('//'):continue
            for q in re.findall(r"'([^'\n]*[가-힣][^'\n]*)'",l):add(q)
    return K
if __name__=='__main__':
    for k in keys():print(k)
