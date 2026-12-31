#!/usr/bin/env python3
"""tools/lang/text.txt -> web/lang/{en,ja,zh,tw,es}.json
한 줄: 한국어¦영어¦일본어¦중국어(간체)¦스페인어[¦번체]. 번체는 비우면 간체에서 옮긴다. 빠진 글, 남는 글, 자리가 어긋난 글이 있으면 멈춘다"""
import json,re,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from i18n_keys import keys
from opencc import OpenCC
_cc=OpenCC('s2tw')
TWD=dict(x.split('=')for x in '設備=裝置 屏幕=螢幕 鏈接=連結 網絡=網路 文件=檔案 聯機=連線 教程=教學 二維碼=QR碼 菜單=選單 設置=設定 導入=匯入 導出=匯出 粘貼=貼上 注冊=註冊 振動=震動 打開=開啟 宝石=寶石 臺=台'.split())
class cc:
    @staticmethod
    def convert(s):
        s=_cc.convert(s)
        for a,b in TWD.items():s=s.replace(a,b)
        return s
R=pathlib.Path(__file__).parent;W=R.parent/'web/lang';T={};bad=0;draft='--draft'in sys.argv;G='en ja zh es tw'.split()
def no(*a):
    global bad;bad+=1;print('✗',*a)
f=R/'lang/text.txt'
for l in (f.read_text().split('\n') if f.exists() else []):
    if l:
        k,*v=l.split('¦')
        if len(v)==4:v.append(cc.convert(v[2]))
        if len(v)!=5:no('칸 수',l);continue
        if k in T and T[k]!=v:no('겹침',k)
        T[k]=v
K=set(keys());P=lambda k:re.sub('^[a-z]:','',k)
for k in K:
    if k not in T and not any(P(t)==k and t!=k for t in T):no('번역 없음',k)
for k in T:
    if P(k) not in K and k not in K and not k.startswith('d:'):no('쓰지 않는 글',k)
hole=lambda s:sorted(set(re.findall(r'\{(\d)',s)))
for k,v in T.items():
    for g,s in zip(G,v):
        if hole(k)!=hole(s):no('자리 다름',g,k,s)
        if re.search('[가-힣]',s):no('한글 남음',g,s)
        if g in('zh','tw') and re.search('[ぁ-んァ-ヶ]',s):no('가나',s)
        if g in('ja','zh','tw') and re.search('[,!?;](?![0-9])',s):no('반각 부호',g,s)
W.mkdir(exist_ok=True)
for j,g in enumerate(G):(W/f'{g}.json').write_text(json.dumps({k:v[j].replace("'",'’') for k,v in T.items()},ensure_ascii=False,indent=0)+'\n')
print('글',len(T),'문제',bad);sys.exit(1 if bad and not draft else 0)
