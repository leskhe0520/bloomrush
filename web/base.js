// ───────── 두루 쓰는 것들 ─────────
import{tr,num}from'./i18n.js';export{tr,num};
export const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
export const store={get(k,d){try{return JSON.parse(localStorage.getItem('gemrush.'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('gemrush.'+k,JSON.stringify(v))}catch{}},del(k){try{localStorage.removeItem('gemrush.'+k)}catch{}}};
export const obj=v=>v&&typeof v=='object'&&!Array.isArray(v)?v:{};export const int=(v,a,b)=>Number.isInteger(v)&&v>=a&&v<=b;
const DC={nick:'',a:4,fx:1,mu:.6,buzz:1,hint:1,mark:0,calm:0,rest:1,theme:-1,frame:0};
export const cfg={...DC,...obj(store.get('cfg',{}))};if(!int(cfg.a,0,6))cfg.a=4;for(const k of['fx','mu'])if(!(cfg[k]>=0&&cfg[k]<=1))cfg[k]=DC[k];
export const save=()=>store.set('cfg',cfg);
export const icon=i=>`<svg aria-hidden="true"><use href="#i-${i}"/></svg>`;
export const X={faces:[],gems:[],go:()=>{},scr:'load'}; // 얼굴, 꽃 그림, 화면 바꾸기
export const COL=['#cf5a6a','#e0894a','#d3a12c','#5a9e68','#6d8bd2','#9873c4','#dc88a6'];export const RGB=[[.94,.45,.50],[1,.68,.42],[1,.86,.48],[.58,.84,.56],[.60,.72,.97],[.77,.60,.93],[1,.76,.85]];
export const gem=c=>`<img class="gm" src="${X.gems[c]||''}" alt="${tr('g:'+GN[c])}">`;export const GN=['장미','나리','해바라기','클로버','도라지꽃','튤립','벚꽃'];
export const face=c=>`<img class="fc" src="${X.faces[c]||''}" alt="">`;
let tt=0;export function toast(t,ms=2600){const e=$('toast');e.textContent=t;try{if(e.matches(':popover-open'))e.hidePopover();e.showPopover()}catch{}e.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>e.classList.remove('on'),ms)}
export const tell=t=>{$('live').textContent=t};
let shut=null;export function dialog(title,html,{wide,onclose,noX,cls=''}={}){const d=$('dlg');if(shut){const f=shut;shut=null;f()}d.className=cls+(wide?' wide':'');$('dl').innerHTML=(title!=null?`<div class="hd"><h2>${title}</h2>${noX?'':`<button class="ic" data-x aria-label="${tr('닫기')}">${icon('x')}</button>`}</div>`:'')+html;shut=onclose||null;d.dataset.nox=noX?1:'';if(!d.open)d.showModal();$('dl').scrollTop=0;return $('dl')}
export function close(){const d=$('dlg');if(d.open){d.close();const f=shut;shut=null;f?.()}}
export const opened=()=>$('dlg').open;
export function wireDialog(){const d=$('dlg');d.addEventListener('close',()=>{if(d.open)return;const f=shut;shut=null;f?.()});d.addEventListener('cancel',e=>{if(d.dataset.nox)e.preventDefault()});d.addEventListener('click',e=>{if(e.target.closest('[data-x]')||e.target===d&&!d.dataset.nox)close()})}
export const seg=(k,list,v)=>`<div class="seg" role="radiogroup">${list.map(([x,t])=>`<label><input type="radio" name="${k}" value="${x}" ${x==v?'checked':''}><span>${t}</span></label>`).join('')}</div>`;
export const tog=(k,t,d,v)=>`<label class="tg"><div><b>${t}</b>${d?`<small>${d}</small>`:''}</div><input type="checkbox" name="${k}" ${v?'checked':''}><i></i></label>`;
export const RN=['로즈','나리','써니','클로','모닝','튤리','체리'];export const rname=c=>tr('n:'+RN[c]);
// 지금 열린 주소. 저장소 이름이 바뀌어도 초대와 자랑에 맞는 주소가 들어간다
// 앱으로 감쌌을 때(Capacitor)는 주소가 기기 안쪽이라 공개 주소를 쓴다
export const app=()=>!!window.Capacitor?.isNativePlatform?.();
export const here=()=>!app()&&/^https?:/.test(location.protocol)&&!/claude/.test(location.hostname)?location.origin+location.pathname:'https://leskhe0520.github.io/bloomrush/';
export const today=(d=new Date)=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
