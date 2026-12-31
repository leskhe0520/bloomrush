// ───────── 여러 언어 ─────────
// 한국어 문장이 곧 열쇠다. {0} 자리에 값이 들어가고, 한국어에서는 {0:이/가}처럼 받침에 맞는 토씨가,
// 영어와 스페인어에서는 {0#game#games}처럼 수에 맞는 꼴이 붙는다. 'r:루비'의 앞머리는 같은 글자의 다른 뜻을 가른다
import en from'./lang/en.json';import ja from'./lang/ja.json';import zh from'./lang/zh.json';import tw from'./lang/tw.json';import es from'./lang/es.json';
const D={ko:{},en,ja,zh,tw,es};export const LANGS=[['ko','한국어'],['en','English'],['ja','日本語'],['zh','简体中文'],['tw','繁體中文'],['es','Español']];
// 기기 언어 목록을 차례로 보고, 지원하는 언어가 없으면 영어
export function detect(){for(const l of navigator.languages?.length?navigator.languages:[navigator.language||'en']){const s=String(l).toLowerCase(),k=s.split('-')[0];if(k=='zh')return/hant|tw|hk|mo/.test(s)?'tw':'zh';if(D[k])return k}return'en'}
const saved=()=>{try{const l=JSON.parse(localStorage.getItem('gemrush.cfg'))?.lang;return D[l]?l:null}catch{return null}};
export let L=saved()||detect();export const setL=l=>{L=D[l]?l:'en';document.documentElement.lang={zh:'zh-Hans',tw:'zh-Hant'}[L]||L};
export const josa=(w,a,b)=>{w=String(w);const e=w[w.length-1],c=w.charCodeAt(w.length-1)-44032;const j=c>=0&&c<11172?c%28:/[013678]/.test(e)?(/[178]/.test(e)?8:1):0;return w+(j&&!(j==8&&a=='으로')?a:b)};
export const miss=new Set;
export function tr(k,...a){let s=D[L][k]??D[L][k.replace(/^[a-z]:/,"")];if(s==null){if(L!='ko')miss.add(k);s=k.replace(/^[a-z]:/,'')}
  return a.length?s.replace(/\{(\d)(?:([:#])([^}]*))?\}/g,(_,i,o,x)=>o==':'?josa(a[i],...x.split('/')):o=='#'?x.split('#')[a[i]==1?0:1]:a[i]):s}
export const num=n=>Math.round(n).toLocaleString({ko:'ko-KR',en:'en-US',ja:'ja-JP',zh:'zh-CN',tw:'zh-TW',es:'es-ES'}[L]);
// 제목 글꼴은 언어마다 두툼한 것으로, 본문은 한국어와 라틴 글자만 담아 온 글꼴로, 한자권은 기기에 든 고딕으로
const HEAD={ko:'GemHead',en:'GemHead',es:'"Gem ES"',ja:'"Gem JA"',zh:'"Gem ZH"',tw:'"Gem TW"'},BODY={ko:'"Apple SD Gothic Neo","Malgun Gothic"',en:'system-ui',es:'system-ui',ja:'"Hiragino Sans","Noto Sans JP","Noto Sans CJK JP","Yu Gothic UI",Meiryo',zh:'"PingFang SC","Noto Sans SC","Noto Sans CJK SC","Microsoft YaHei"',tw:'"PingFang TC","Noto Sans TC","Noto Sans CJK TC","Microsoft JhengHei"'};
export async function dress(){const e=document.documentElement,q=(a,f)=>document.querySelectorAll(`[${a}]`).forEach(f);setL(L);e.style.setProperty('--hd',`${L=='ko'||L=='es'?'':'GemNum,'}${HEAD[L]},GemHead,${BODY[L]},sans-serif`);e.style.setProperty('--bd',`GemSans,${BODY[L]},sans-serif`);document.title=tr('블룸러쉬');q('data-t',x=>x.textContent=tr(x.dataset.t));q('data-ta',x=>x.setAttribute('aria-label',tr(x.dataset.ta)));
  await Promise.all([document.fonts.load('40px GemHead','0꽃A'),document.fonts.load('40px '+HEAD[L],tr('블룸러쉬')),...[500,700,800].map(w=>document.fonts.load(w+' 16px GemSans','가A'))]).catch(()=>{})}
