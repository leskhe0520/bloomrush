// ───────── 강의와 문제집 ─────────
import{$,store,obj,dialog,close,toast,icon,face,tr,X}from'./base.js';import{Engine,ROW,COL,BURST,PRISM}from'./engine.js';import{G,begin,praise,result}from'./game.js';import*as A from'./audio.js';import*as M from'./meta.js';import PZ from'./puzzles.json';
// 바탕은 저절로 이어지지 않는 무늬. 그 위에 보여 줄 꽃만 얹는다. at: 'x,y색' 목록
const board=at=>{const b=Array.from({length:64},(_,i)=>((i&7)+2*(i>>3))%5+1);for(const s of at.split(' ')){const m=s.match(/^(\d)(\d)(\d)$/);if(m)b[+m[2]*8+ +m[1]]=+m[3]}return b.join('')};const p=(x,y)=>y*8+x;
// 걸음: t 말, b 판, sp 특수 꽃[[칸,종류]], mv 밀어 볼 곳, mark 비추기, o 판의 다른 설정, task [할 일, 판단], n 몇 번
export const LES=[
 ['첫 손길','밀어서 셋을 잇기',[
  {t:'안녕하세요, 저는 모닝이에요. 블룸러쉬는 이웃한 두 꽃을 맞바꿔 같은 꽃을 셋 넘게 잇는 놀이예요.',b:board('230 330 440 370')},
  {t:'빛나는 장미를 위로 밀어 보세요. 가로로 셋이 이어져요.',b:board('230 330 440'),mv:[p(4,4),p(4,3)]},
  {t:'이어진 꽃은 사라지고, 위의 꽃이 내려와 빈자리를 채워요. 이어지지 않는 꽃은 밀어도 제자리로 돌아와요.'},
  {t:'이제 마음대로 세 번 이어 보세요.',task:e=>e.used>=3}]],
 ['바람꽃','넷을 한 줄로',[
  {t:'같은 꽃 넷을 한 줄로 이으면 바람꽃이 생겨요. 장미를 위로 밀어 보세요.',b:board('230 330 440 530'),mv:[p(4,4),p(4,3)]},
  {t:'가로로 이으면 가로 바람, 세로로 이으면 세로 바람이에요. 양 끝의 화살표가 터질 방향을 알려 줘요.'},
  {t:'바람꽃도 같은 색과 이으면 한 줄을 통째로 쓸어 버려요. 터뜨려 보세요.',b:board('230 330 440'),sp:[[p(3,3),ROW]],mv:[p(4,4),p(4,3)]},
  {t:'이번에는 직접 바람꽃을 하나 만들어 보세요. 둘 둘 사이에 하나를 끼우면 돼요.',pick:m=>m.s==1||m.s==2,task:e=>e.made[1]+e.made[2]>0}]],
 ['폭죽꽃','ㄱ, ㄴ, ㅗ 모양으로',[
  {t:'가로와 세로가 만나는 모양으로 다섯을 이으면 폭죽꽃이 생겨요. 장미를 왼쪽으로 밀어 보세요.',b:board('310 320 430 130 230'),mv:[p(4,3),p(3,3)]},
  {t:'폭죽꽃은 둘레 두 칸까지 마름모꼴로 터뜨려요. 바위나 서리가 뭉친 곳에 좋아요.'},
  {t:'터뜨려 보세요.',b:board('330 430 540'),sp:[[p(4,3),BURST]],mv:[p(5,4),p(5,3)]}]],
 ['무지개꽃','다섯을 한 줄로',[
  {t:'다섯을 한 줄로 이으면 가장 귀한 무지개꽃이 생겨요. 장미를 위로 밀어 보세요.',b:board('130 230 340 430 530'),mv:[p(3,4),p(3,3)]},
  {t:'무지개꽃은 색이 없어서 어떤 꽃과도 바꿀 수 있어요. 바꾼 꽃과 같은 색이 판에서 모두 사라져요.',b:board('440 120 610 550 260 700 070'),sp:[[p(3,4),PRISM]],mv:[p(3,4),p(4,4)]},
  {t:'판에 가장 많은 색, 또는 목표에 있는 색과 바꾸는 것이 요령이에요.'}]],
 ['섞으면 두 배','특수 꽃끼리 합치기',[
  {t:'특수 꽃 둘이 붙어 있으면 색이 달라도 바꿀 수 있어요. 바람과 바람는 십자로 터져요.',b:board(''),sp:[[p(3,4),ROW],[p(4,4),COL]],mv:[p(3,4),p(4,4)]},
  {t:'바람과 폭발은 가로 세 줄과 세로 세 줄을 쓸어요.',b:board(''),sp:[[p(3,4),ROW],[p(4,4),BURST]],mv:[p(3,4),p(4,4)]},
  {t:'무지개꽃과 바람을 합치면 그 색이 모두 바람으로 바뀌어 한꺼번에 터져요!',b:board('440 120 610 550 260 700 070'),sp:[[p(3,4),PRISM],[p(4,4),ROW]],mv:[p(3,4),p(4,4)]},
  {t:'무지개꽃 둘을 합치면 판이 통째로 터지는 꽃폭풍이에요.',b:board(''),sp:[[p(3,4),PRISM],[p(4,4),PRISM]],mv:[p(3,4),p(4,4)]},
  {t:'그래서 특수 꽃이 생기면 바로 쓰지 말고, 곁에 하나 더 만들어 합칠 수 있는지 먼저 살펴보세요.'}]],
 ['연쇄의 비밀','아래를 건드리면 위가 움직인다',[
  {t:'떨어진 꽃이 또 이어지면 연쇄예요. 연쇄가 길수록 점수가 몇 배로 커져요.',b:board('250 350 460 226 346 446'),mv:[p(4,6),p(4,5)]},
  {t:'아래쪽에서 이으면 위의 꽃이 많이 움직여 연쇄가 잘 나요. 위쪽에서 이으면 판이 그대로라 다음 수를 계산하기 좋아요.'},
  {t:'아래쪽 세 줄에서 두 번 이어 보세요.',pick:m=>m.a>39&&m.b>39,task:e=>e.used>=2,allow:(a,b)=>(a>>3)>4||(b>>3)>4}]],
 ['빨리 찾는 눈','두 가지 모양만 외우기',[
  {t:'둘 수 있는 자리는 딱 두 모양이에요. 첫째는 나란한 둘과, 그 끝에서 한 칸 비켜선 하나.',b:board('230 330 440'),mark:[p(2,3),p(3,3),p(4,4)]},
  {t:'둘째는 한 칸 건너 둘과, 그 사이에서 비켜선 하나예요.',b:board('230 430 340'),mark:[p(2,3),p(4,3),p(3,4)]},
  {t:'판 전체를 훑지 말고 한 가지 색만 골라 나란한 둘을 찾으세요. 눈이 훨씬 덜 바빠요.'},
  {t:'연습해 볼까요? 다섯 번 이어 보세요.',task:e=>e.used>=5}]],
 ['러쉬!','빠르게 이어 불붙이기',[
  {t:'60초 러쉬와 겨루기에는 러쉬 막대가 있어요. 쉬지 않고 이으면 차오르고, 쉬면 조금씩 줄어요.'},
  {t:'가득 차면 8초 동안 러쉬! 점수가 두 배가 되고, 이을 때마다 둘레의 꽃도 덩달아 터져요.'},
  {t:'위의 꽃이 터지고 떨어지는 동안에도 멈춰 있는 꽃은 움직일 수 있어요. 기다리지 말고 다른 곳을 이으세요.'},
  {t:'러쉬를 한 번 일으켜 보세요.',o:{rush:1,colors:5},task:e=>e.rushes>0}]],
 ['서리, 바위, 덩굴','가로막는 것들 치우기',[
  {t:'서리는 그 위에서 꽃을 이으면 녹아요. 두꺼운 서리는 두 번 녹여야 해요.',b:board('230 330 440'),o:{frost:'0'.repeat(24)+'00222000'+'0'.repeat(32)},mv:[p(4,4),p(4,3)]},
  {t:'바위는 움직일 수 없지만, 바로 옆에서 꽃을 이으면 부서져요.',b:board('230 330 440'),st:[p(1,3),p(2,2),p(5,3),p(3,2)],mv:[p(4,4),p(4,3)]},
  {t:'덩굴에 묶인 꽃은 밀 수 없어요. 옆의 꽃을 밀어 함께 이으면 덩굴이 풀려요.',b:board('230 330 440'),ch:[p(2,3),p(3,3)],mv:[p(4,4),p(4,3)]}]],
 ['꽃병과 가시','내리고 막기',[
  {t:'꽃병은 맨 아랫줄까지 내려보내야 해요. 꽃병 아래의 꽃을 없애면 내려와요.',b:board('350 360 470'),re:[p(3,4)],mv:[p(4,7),p(3,7)]},
  {t:'가시는 한 수마다 한 칸씩 번져요. 옆에서 꽃을 이으면 사라지고, 그 수에는 번지지 않아요.',b:board('230 330 440'),sh:[p(1,3),p(5,3)],mv:[p(4,4),p(4,3)]},
  {t:'가시가 보이면 무엇보다 먼저 치우세요. 내버려 두면 판이 금세 좁아져요.'}]],
 ['단계를 깨는 요령','점수보다 목표',[
  {t:'모험에서는 점수보다 목표가 먼저예요. 큰 연쇄보다 목표에 닿는 작은 이음이 나을 때가 많아요.'},
  {t:'처음 몇 수는 특수 꽃을 모으고, 목표가 손에 닿을 때 한꺼번에 터뜨리세요.'},
  {t:'남은 수는 마지막 러쉬에서 모두 특수 꽃으로 바뀌어요. 일찍 끝낼수록 별이 많아져요.'},
  {t:'구석과 가장자리는 손이 잘 닿지 않아요. 그쪽 서리와 바위부터 치우면 끝이 편해요.'}]],
 ['겨루기에서 이기기','덩굴을 보내고 견디기',[
  {t:'겨루기에서는 모두에게 똑같은 꽃이 쏟아져요. 이기고 지는 것은 눈과 손에 달렸어요.'},
  {t:'특수 꽃을 만들거나 세 번 넘게 연쇄하면 상대의 꽃에 덩굴이 걸려요. 무지개꽃은 세 배로 세요.'},
  {t:'덩굴이 날아오면 당황하지 말고, 덩굴 꽃 둘 옆에 자유로운 꽃 하나를 밀어 넣어 한꺼번에 푸세요.',b:board('230 330 440'),ch:[p(2,3),p(3,3)],mv:[p(4,4),p(4,3)]},
  {t:'끝나기 10초 전에는 아껴 둔 특수 꽃을 모두 터뜨리세요. 이제 어떤 꽃도 겁나지 않을 거예요!'}]]];
let cur=null;
const engine=s=>{const o={seed:7+(s.t.length*31),colors:7,board:s.b,sp:s.sp,...(s.b?{}:{colors:5}),...s.o};let e=new Engine(o);if(s.task)for(let n=0;n<400&&e.moveList().filter(s.pick||(()=>true)).length<2;n++){o.seed++;e=new Engine(o)}for(const i of s.st||[]){const q=e.g[i];q.k=1;q.c=-1;q.hp=1}for(const i of s.ch||[])e.g[i].ch=1;for(const i of s.re||[]){const q=e.g[i];q.k=2;q.c=-1;e.relIn=e.relLeft=1;o.relics=[1,1]}for(const i of s.sh||[]){const q=e.g[i];q.k=3;q.c=-1}return e};
export{engine as lessonEngine};
function panel(t,btn){const c=$('coach');c.hidden=false;c.innerHTML=`${face(4)}<div><p>${t}</p><div class="cb">${btn}</div></div>`;X.layout?.()}
export function lesson(k){let i=0;const L=LES[k];const go=()=>{const s=L[2][i];if(!s){const d=obj(store.get('learn',{})),first=!d[k];d[k]=Date.now();store.set('learn',d);M.badges();result({win:1,title:tr('강의를 마쳤어요!'),fire:1,html:`<p class="sub">${tr(L[0])}</p>`,coin:first?M.coins(20):0,noAgain:!0,next:null,home:learnBox2});if(k<LES.length-1){const r=$('dl').querySelector('.row');const b=document.createElement('button');b.className='bt go';b.textContent=tr('다음 강의');b.onclick=()=>{close();lesson(k+1)};r.prepend(b)}return}
    let ok=!s.mv&&!s.task;const old=G.c?.k=='lesson'&&!s.b&&!s.o&&!s.task?G.bs[0].e:null;const mk=()=>engine(s);const next=()=>`<button class="bt go" id="cN">${tr(i==L[2].length-1?'마치기':'다음')}</button>`,bar=`<span class="dots">${L[2].map((_,j)=>`<i class="${j<=i?'on':''}"></i>`).join('')}</span>`;
    const draw=()=>{panel(tr(s.t),`${bar}${ok?next():s.task?`<button class="bt" id="cR">${tr('판 다시 놓기')}</button>`:`<button class="bt" id="cS">${tr('보여 주기')}</button>`}`);const c=$('coach'),on=(q,f)=>{const b=c.querySelector(q);if(b)b.onclick=()=>{A.tap();f()}};on('#cN',()=>{i++;go()});on('#cR',go);on('#cS',()=>{const[a,b]=s.mv;G.bs[0]?.e.swap(a,b)})};
    const ctl={k:'lesson',w:k%5,title:tr(L[0]),allow:(a,b)=>s.mv?s.mv.includes(a)&&s.mv.includes(b)&&!ok:s.allow?s.allow(a,b):!!s.task,ev(v){if(v.k=='move')G.bs[0].v.tut=null;if(!ok&&(s.mv?v.k=='rest':s.task?.(G.bs[0].e))){ok=true;praise(tr('잘했어요!'),'c1');A.star(0);draw()}}};
    if(old){Object.assign(G.c,ctl);G.bs[0].v.tut=null;G.bs[0].v.mark=s.mark||null}else{begin(ctl,[mk()]);X.scr='game'}const v=G.bs[0].v;v.tut=s.mv||null;v.mark=s.mark||(s.mv?s.mv:null);if(s.mv)v.mark=null;draw()};X.go('game');go()}
const learnBox2=()=>{X.go('home');learnBox()};
// ── 문제집: 정해진 수 안에 특수 꽃 만들기 ──
const PN={1:'바람꽃',3:'폭죽꽃',4:'무지개꽃'};
export function puzzle(k,daily){const q=PZ[k];X.go('game');const start=()=>{const s={t:'p'+k,b:q.b,o:{colors:7}},e=engine(s);let ok=false;const want=q.s==1?()=>e.made[1]+e.made[2]:()=>e.made[q.s];
    const say=t=>{panel(t,`<button class="bt" id="cH">${tr('귀띔')}</button><button class="bt" id="cR">${tr('다시')}</button>`);$('coach').querySelector('#cH').onclick=()=>{if(e.used==0){G.bs[0].v.hint=q.a[0];A.tap()}else if(q.a[1]&&e.used==1)G.bs[0].v.hint=q.a[1]};$('coach').querySelector('#cR').onclick=start};
    begin({k:'puzzle',w:k%5,title:tr('문제 {0}',k+1),allow:()=>!ok&&e.used<q.n,ev(v){if(v.k=='make'&&!ok&&want()){ok=true;const d=obj(store.get('pz',{})),first=!d[k];d[k]=1;store.set('pz',d);M.badges();praise(tr('정답!'),'c3');A.win();setTimeout(()=>{if(G.c?.k!='puzzle')return;let n=k+1;while(n<PZ.length&&d[n])n++;panel(tr('맞았어요!'),`<button class="bt" id="cL">${tr('목록')}</button>${n<PZ.length?`<button class="bt go" id="cN">${tr('다음 문제')}</button>`:''}`);$('coach').querySelector('#cL').onclick=()=>{X.go('home');puzzleBox()};const b=$('coach').querySelector('#cN');if(b)b.onclick=()=>puzzle(n);if(first)M.coins(5);M.pop()},900)}else if(v.k=='rest'&&!ok&&e.used>=q.n){A.bad();toast(tr('다른 길이 있어요. 다시 해 보세요.'));setTimeout(()=>G.c?.k=='puzzle'&&!ok&&start(),900)}}},[e]);say(tr(q.n>1?'두 수 만에 {0:을/를} 만들어 보세요.':'한 수로 {0:을/를} 만들어 보세요.',tr('s:'+PN[q.s])))};start()}
export function puzzleBox(){const d=obj(store.get('pz',{})),n=Object.keys(d).length;const s=dialog(tr('문제집'),`<p class="sub">${tr('{0}개 가운데 {1}개를 풀었어요.',PZ.length,n)}</p>${[1,2].map(m=>`<h3>${tr(m>1?'두 수 문제':'한 수 문제')}</h3><div class="pzl">${PZ.map((q,i)=>q.n==m?`<button class="${d[i]?'on':''}" data-i="${i}" aria-label="${tr('문제 {0}',i+1)}">${i+1}</button>`:'').join('')}</div>`).join('')}`,{wide:true});s.onclick=e=>{const i=e.target.dataset?.i;if(i!=null&&e.target.closest('.pzl')){close();puzzle(+i)}}}
export function learnBox(){const d=obj(store.get('learn',{}));const s=dialog(tr('배우기'),`<div class="les">${LES.map((l,i)=>`<button data-l="${i}" class="${d[i]?'on':''}"><b>${i+1}</b><span>${tr(l[0])}<small>${tr(l[1])}</small></span>${d[i]?icon('ok'):''}</button>`).join('')}</div><div class="row"><button class="bt go" id="lP">${tr('문제집')} · ${PZ.length}</button></div>`,{wide:true});s.querySelector('.les').onclick=e=>{const b=e.target.closest('button');if(b){close();lesson(+b.dataset.l)}};s.querySelector('#lP').onclick=puzzleBox}
