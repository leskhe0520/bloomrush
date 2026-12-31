// 판을 수천 번 돌려 규칙이 지켜지는지 확인한다
import{Engine,Bot,RIVALS,shape,N}from'../web/engine.js';
const check=(e,w)=>{const C=e.colors();e.g.forEach((p,i)=>{if(!!p!==e.mask[i])throw Error(w+' 빈칸 '+i);if(p&&(p.i!==i||p.dy||p.st))throw Error(w+' 자리 '+i);if(!e.over&&shape(C,i))throw Error(w+' 남은 줄 '+i)})};
const lay='##....##'+'.s....s.'+'..c..c..'+'...xx...'+'........'+'.S.##.S.'+'........'+'r......r';let mv=0,t0=Date.now(),tk=0;const M=[0,0,0,0,0];let combos=0;
for(let g=0;g<150;g++){const o={seed:g,colors:5+g%3,moves:40,lay:g%2?lay.replace(/r/g,'.').replace('........','.r....r.'):undefined,frost:g%3?'2'.repeat(64):undefined,relics:g%2?[4,2]:undefined,goals:{score:1e9}};
  const e=new Engine(o),b=new Bot(e,{eye:g%4?.6:1,lo:.1,hi:.3},g);let n=0;while(!e.over&&n<60*600){e.tick();n++;if(g%2||!e.busy)b.step();if(!e.busy&&!e.dirty&&!e.over)check(e,'판'+g);e.ev.length=0}if(!e.over)throw Error('끝나지 않음 '+g+JSON.stringify(e.save()));tk+=n;mv+=e.used;e.made.forEach((x,i)=>M[i]+=x);combos+=e.combos}
console.log('움직임',mv,'틱',tk,'ms/틱',((Date.now()-t0)/tk).toFixed(4),'특수 젬',M.join(),'합치기',combos);
const run=()=>{const e=new Engine({seed:7,time:60,rush:1}),b=new Bot(e,RIVALS[5],3);while(!e.over){e.tick();b.step()}return e.score+e.pack()};if(run()!==run())throw Error('씨앗이 같은데 결과가 다르다');
for(const[i,r]of RIVALS.entries()){let s=0,ru=0;for(let g=0;g<12;g++){const e=new Engine({seed:g,time:90,rush:1}),b=new Bot(e,r,g+9);while(!e.over){e.tick();b.step()}s+=e.score;ru+=e.rushes}console.log('상대',i,'90초 평균',Math.round(s/12),'러쉬',(ru/12).toFixed(1))}
