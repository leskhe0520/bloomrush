// ───────── 보상 연출: 알림, 통통 튀기, 소리. 보상 단추의 글과 잠금도 여기서 칠한다 ─────────
import{icon,tr,cfg}from'./base.js';import*as RW from'./reward.js';import*as A from'./audio.js';
export const hooks={playRewardSound:A.reward};   // 다른 소리로 바꿀 자리
export function bounce(el){if(!el)return;el.classList.remove('rw-hit');void el.offsetWidth;el.classList.add('rw-hit');setTimeout(()=>el.classList.remove('rw-hit'),1100)}
let old=null;export function celebrate(ic,text,target){old?.remove();const d=old=document.createElement('div');d.className='rw-pop';d.setAttribute('role','status');d.innerHTML=`<i>${icon(ic)}</i><span><small>${tr('보상 획득!')}</small><b>${text}</b></span>`;document.body.append(d);setTimeout(()=>{d.remove();if(old===d)old=null},2100);hooks.playRewardSound();A.buzz([20,40,30]);const t=typeof target=='string'?document.querySelector(target):target;bounce(t)}
// <button data-rw="continue" data-lb="continue"> 처럼 써 두면 글, 그림, 불러오는 중, 다 씀 상태를 맞춘다
export function paint(root=document){for(const b of root.querySelectorAll('[data-rw]')){const t=b.dataset.rw,l=RW.label(b.dataset.lb||t),w=RW.loading();b.disabled=!!w;b.classList.toggle('rw-load',w==t);b.innerHTML=icon(l.icon)+`<span>${tr(w==t?'불러오는 중…':l.text)}</span>`}}
RW.on(()=>paint());
