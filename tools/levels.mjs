// 모험 100단계를 짓는다. 모양과 목표는 손으로 정하고, 움직임 수와 별 기준은 컴퓨터가 단계마다 수십 판씩 두어 본 결과로 정한다
import{Engine,Bot,rng}from'../web/engine.js';import{writeFileSync,readFileSync}from'fs';import{Worker,isMainThread,parentPort,workerData}from'worker_threads';
import{MASK,PAT,make,soften}from'../web/levelkit.js';
// 단계: [색 수, 빈칸, 목표, 놓을 것{서리1,서리2,돌,큰돌,사슬,그림자,유물}]
const S=t=>({score:t}),C=(...a)=>Object.fromEntries(a.map(([c,n])=>['c'+c,n]));
const LV=[
 // 1 수정 동굴
 [5,'o',S(3000)],[5,'o',C([0,15])],[5,'o',C([4,20],[2,20])],[5,'corner',S(5000)],[5,'corner',C([3,24],[0,24])],[5,'round',C([1,20],[4,20],[2,20])],[5,'hole',C([0,34],[3,34])],[5,'cross',S(9000)],[5,'waist',C([4,36],[1,36])],0,
 [6,'o',C([5,22])],[6,'corner',C([0,24],[5,24])],[6,'heart',S(9000)],[6,'eyes',C([2,20],[3,20],[4,20])],[6,'notch',C([5,34],[1,34])],[6,'ring',C([0,26],[4,26])],[6,'split',S(12000)],[6,'tower',C([3,30],[5,30],[1,30])],[6,'round',C([2,38],[0,38])],0,
 // 2 서리 협곡
 [5,'o',{frost:1},{f1:'mid'}],[5,'o',{frost:1},{f1:'row2'}],[5,'corner',{frost:1},{f1:'cross'}],[5,'o',{frost:1},{f1:'check'}],[5,'round',{frost:1},{f1:'all'}],[5,'o',{frost:1},{f1:'rim'}],[6,'hole',{frost:1,...C([4,26])},{f1:'dia'}],[6,'waist',{frost:1},{f1:'low'}],[6,'heart',{frost:1},{f1:'all'}],0,
 [6,'o',{frost:1},{f2:'mid'}],[6,'corner',{frost:1},{f1:'all',f2:'four'}],[6,'cross',{frost:1},{f2:'cross'}],[6,'split',{frost:1,...C([5,24])},{f1:'side'}],[6,'step',{frost:1},{f2:'diag'}],[6,'vase',{frost:1},{f1:'low',f2:'row1'}],[6,'ring',{frost:1},{f1:'all',f2:'cor'}],[6,'tower',{frost:1},{f2:'low'}],[6,'round',{frost:1,...C([0,30])},{f2:'dia'}],0,
 // 3 호박 사막
 [5,'o',{stone:true},{s:'row1'}],[5,'o',{stone:true},{s:'four'}],[5,'corner',{stone:true},{s:'band'}],[5,'o',{stone:true,...C([1,22])},{s:'cor'}],[5,'hole',{stone:true},{s:'rim'}],[6,'o',{stone:true},{S:'four',s:'row1'}],[6,'waist',{stone:true,...C([2,24])},{s:'bars'}],[6,'round',{stone:true},{S:'mid'}],[6,'step',{stone:true},{S:'dots'}],0,
 [6,'o',{stone:true,frost:1},{s:'mid',f1:'mid'}],[6,'cross',{stone:true},{S:'band'}],[6,'notch',{frost:1},{s:'pair',f1:'low'}],[6,'heart',{stone:true,...C([0,28])},{s:'vee'}],[6,'o',{frost:1},{S:'dots',f2:'dots'}],[6,'split',{stone:true},{s:'side'}],[6,'vase',{frost:1,stone:true},{s:'low',f1:'row2'}],[6,'corner',{stone:true},{S:'row2'}],[6,'tower',{stone:true,frost:1},{S:'four',f2:'four'}],0,
 // 4 바다 유적
 [5,'o',{relic:2},{r:[2,1]}],[5,'corner',{relic:3},{r:[3,2]}],[5,'waist',{relic:3},{r:[3,2],c:'four'}],[5,'o',C([4,26],[3,26]),{c:'cross'}],[5,'round',{relic:3},{r:[3,2],s:'row1'}],[6,'o',{frost:1},{c:'mid',f1:'mid'}],[6,'hole',{relic:4},{r:[4,2],f1:'row1'}],[6,'heart',C([5,34],[4,34]),{c:'diag'}],[6,'step',{relic:4},{r:[4,2],c:'band'}],0,
 [6,'o',{relic:3,frost:1},{r:[3,1],f1:'row2'}],[6,'split',{relic:4},{r:[4,2],s:'arch'}],[6,'cross',{frost:1},{c:'dia',f1:'all'}],[6,'corner',{relic:5},{r:[5,3],c:'dots'}],[6,'ring',{stone:true},{c:'side',s:'dia'}],[6,'vase',{relic:4,...C([4,30])},{r:[4,2]}],[6,'eyes',{relic:5},{r:[5,2],S:'row1'}],[6,'round',{frost:1},{c:'rim',f2:'dia'}],[5,'notch',{relic:4,frost:1},{r:[4,2],f1:'low'}],0,
 // 5 별의 심연
 [5,'o',{shade:true},{x:'row1'}],[5,'o',{shade:true},{x:'four'}],[5,'corner',{shade:true,...C([5,0])},{x:'mid'}],[5,'round',{relic:3},{r:[3,1],x:'row1'}],[6,'o',{shade:true},{x:'cor'}],[6,'hole',{frost:1},{x:'pair',f1:'dia'}],[6,'waist',{shade:true,stone:true},{x:'row1',s:'band'}],[6,'heart',{shade:true},{x:'dia'}],[6,'step',{frost:1},{x:'four',f2:'diag'}],0,
 [6,'o',{relic:4,frost:1},{r:[4,2],f1:'low',s:'pair'}],[6,'cross',{shade:true,frost:1},{x:'band',f1:'cross'}],[6,'split',{stone:true},{S:'four',c:'rim'}],[5,'corner',{relic:4},{r:[4,2],x:'pair'}],[6,'vase',{shade:true},{x:'low'}],[6,'tower',{frost:1},{f2:'all',c:'dots'}],[6,'corner',{stone:true,shade:true},{S:'mid',x:'row1'}],[6,'eyes',{relic:5,frost:1},{r:[5,2],f2:'cross',s:'row1'}],[6,'o',{frost:1,stone:true,shade:true},{f1:'all',s:'dots',x:'four'}],0];
export const opt=(l,seed,m)=>({seed,colors:l.n,lay:l.lay,frost:l.frost,goals:l.g,relics:l.rel,moves:m});
const play=(l,seed,m,eye)=>{const e=new Engine(opt(l,seed,m)),b=new Bot(e,{eye,lo:0,hi:.02},seed+5);let n=0;while(!e.over&&n<90000&&e.used<(m==null?75:140)){e.tick();n++;e.ev.length=0;if(!e.busy)b.step(1);if(m==null&&e.goalsMet())return[e.used,e.score];}return[e.over=='win'?e.used:999,e.score,e.over]};

const EYE=.7;
if(!isMainThread){for(const i of workerData){const hard=i%10==7||i%10==8,easy=i%10==0||i<3,P=easy?.95:hard?.62:.80,T=60,cap=hard?34:30;let l,u,vs=soften(make(LV[i])),st=0;for(const x of vs){l=x;u=Array.from({length:st==vs.length-1?T:T},(_,k)=>k%3&&st<vs.length&&0?0:play(l,k*13+i,null,EYE)[0]).sort((a,b)=>a-b);if(u[Math.floor(P*T)]<=cap)break;st++}
    l.m=Math.max(8,Math.min(45,u[Math.floor(P*T)]+1));if(hard)l.h=1;
    const r=Array.from({length:T},(_,k)=>play(l,k*17+i+999,l.m,EYE)),w=r.filter(x=>x[2]=='win').map(x=>x[1]).sort((a,b)=>a-b),rd=x=>Math.round(x/500)*500;l.st=[rd(w[Math.floor(w.length*.35)]||3000),rd(w[Math.floor(w.length*.78)]||6000)];if(l.st[1]<=l.st[0])l.st[1]=l.st[0]+1000;l.p=Math.round(w.length/T*100);parentPort.postMessage([i,l,u[T>>1],st])}}
else{const only=process.argv.slice(2).map(x=>x-1),out=only.length?JSON.parse(readFileSync(new URL('../web/levels.json',import.meta.url))):Array(100),J=[[],[]];let todo=0;if(LV.length!=100)throw Error('단계 수 '+LV.length);let k=0;LV.forEach((l,i)=>{if(only.length&&!only.includes(i))return;if(l)todo++,J[k++%2].push(i);else{const d=(i+1)/10-1;out[i]={duel:[0,0,1,1,2,2,3,3,4,4][d],t:60}}});let n=0;
  for(const j of J){const w=new Worker(new URL(import.meta.url),{workerData:j});w.on('message',([i,l,a,b])=>{out[i]=l;n++;const p=l.p;delete l.p;console.log(String(i+1).padStart(3),l.m+'수','중간',a,'순하게',b,'통과',p+'%','별',l.st.join('/'),JSON.stringify(l.g))});w.on('exit',()=>{if(n==todo&&n){n=0;writeFileSync(new URL('../web/levels.json',import.meta.url),'['+out.map(x=>JSON.stringify(x)).join(',\n')+']\n')}})}}
