// ───────── 보상 매니저: 게임과 광고 사이의 유일한 문 ─────────
// 게임은 requestReward 만 부른다. 광고가 있는지, 어느 회사 것인지 모른다
import{CFG,LABEL}from'./reward-config.js';export{CFG};
let used={},lock=null,round=0,provider=null;const subs=[];
const tell=s=>subs.forEach(f=>f(s));
export const on=f=>subs.push(f);                 // f('idle'|'loading'|'open'|'close')
export const use=p=>{provider=p};                // p = {show(type,{onOpen,onReward,onCancel,onError})}
export const reset=()=>{used={};round++;lock=null;tell('idle')};  // 새 판마다
export const left=t=>Math.max(0,CFG.LIMIT[t]-(used[t]||0));
export const loading=()=>lock?.type||null;
export const label=k=>LABEL[k][CFG.AD_ENABLED?'ad':'free'];
// 모아 둔 도구가 있을 때 무엇부터 쓸까: 무광고면 공짜 보상부터, 광고가 있으면 가진 것부터(광고를 억지로 보이지 않는다)
export const source=(t,stock=0)=>{const r=left(t)>0;return CFG.AD_ENABLED?(stock>0?'stock':r?'reward':null):(r?'reward':stock>0?'stock':null)};
const none=()=>{};
// 반환값: 요청을 받아들였으면 true. onSuccess 가 false 를 돌려주면(판이 움직이는 중 등) 횟수를 깎지 않는다
export function requestReward(type,onSuccess,onCancel=none,onError=none){
  if(lock||left(type)<=0)return false;           // 두 번 누르기, 다 쓴 보상
  const my=lock={type,round};let timer=0,opened=false,done=false;
  const end=(kind,why)=>{if(done)return;done=true;clearTimeout(timer);if(lock===my)lock=null;if(opened)tell('close');
    if(my.round===round){if(kind=='ok'){if(onSuccess()!==false)used[type]=(used[type]||0)+1}else if(kind=='cancel')onCancel();else onError(why)}tell('idle')};
  if(!CFG.AD_ENABLED){end('ok');return true}
  tell('loading');timer=setTimeout(()=>end('error','timeout'),CFG.LOAD_TIMEOUT);
  try{if(!provider)throw new Error('no provider');provider.show(type,{onOpen(){if(done||opened)return;opened=true;clearTimeout(timer);tell('open')},onReward:()=>end('ok'),onCancel:()=>end('cancel'),onError:w=>end('error',w)})}catch(e){end('error',e.message)}
  return true}
