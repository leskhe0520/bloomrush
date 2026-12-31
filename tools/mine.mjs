// 문제집: 답이 하나뿐인 한 수 문제와, 새로 떨어지는 젬과 상관없이 풀리는 두 수 문제를 찾는다
import{Engine,rng,shape}from'../web/engine.js';import{writeFileSync}from'fs';
const settle=e=>{let n=0;do{e.tick();n++}while((e.busy||e.dirty)&&n<3000)};const kind=s=>s==2?1:s;const r=rng(20261229);const out={1:{1:[],3:[],4:[]},2:{1:[],3:[],4:[]}},need={1:{1:22,3:20,4:18},2:{1:0,3:30,4:30}};
const full=()=>[1,2].every(n=>[1,3,4].every(s=>out[n][s].length>=need[n][s]));let t=0;
while(!full()){t++;const e=new Engine({seed:r()*2**32,colors:6});const b=e.g.map(p=>p.c).join('');const L=e.moveList();if(L.length<4)continue;const best=Math.max(...L.map(m=>m.s));const k=kind(best);
  if(best>0){const w=L.filter(m=>kind(m.s)==k);if(w.length==1&&out[1][k].length<need[1][k])out[1][k].push({b,s:k,n:1,a:[[w[0].a,w[0].b]]});continue}
  for(const s of[4,3]){if(out[2][s].length>=need[2][s])continue;const sol=[];for(const m of L){let same=null;for(const seed of[1,2,3]){const x=new Engine({seed,colors:7,board:b});x.swap(m.a,m.b);settle(x);const f=x.moveList().filter(z=>kind(z.s)==s).map(z=>z.a*64+z.b);if(x.best>1||x.made.some(Boolean)){same=[];break}same=same?same.filter(z=>f.includes(z)):f}if(same.length)sol.push([[m.a,m.b],[same[0]>>6,same[0]&63]])}if(sol.length==1){out[2][s].push({b,s,n:2,a:sol[0]});break}}}
const all=[...[1,3,4].flatMap(s=>out[1][s]).sort((a,b)=>a.s-b.s),...[3,4].flatMap(s=>out[2][s])];writeFileSync(new URL('../web/puzzles.json',import.meta.url),'['+all.map(x=>JSON.stringify(x)).join(',\n')+']\n');console.log('살핀 판',t,'문제',all.length);
