// ───────── 규칙과 진행 ─────────
// 화면과 상관없이 혼자 도는 판. 1/60초씩 똑같이 나아가므로 같은 씨앗, 같은 손이면 언제나 같은 결과가 나온다.
// 연쇄가 터지는 동안에도 멈춰 있는 꽃은 움직일 수 있다
export const W=8,H=8,N=64,DT=1/60;
export const ROW=1,COL=2,BURST=3,PRISM=4;          // 특수 꽃
export const GEM=0,STONE=1,RELIC=2,SHADE=3;        // 조각의 종류
const G=46,VM=17,SWAP=.15,DIE=.2,FORM=.2;
export const rng=s=>{let a=s>>>0;const f=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};f.get=()=>a;f.set=x=>{a=x};return f};
export const hash=s=>{let h=2166136261;for(const c of String(s))h=Math.imul(h^c.charCodeAt(0),16777619);return h>>>0};
const X=i=>i&7,Y=i=>i>>3,near=(a,b)=>Math.abs(X(a)-X(b))+Math.abs(Y(a)-Y(b))==1;
const nb=i=>{const o=[];if(X(i))o.push(i-1);if(X(i)<7)o.push(i+1);if(Y(i))o.push(i-8);if(Y(i)<7)o.push(i+8);return o};
const NB=Array.from({length:N},(_,i)=>nb(i));
// 색 배열에서 i를 지나는 줄을 센다 → [모양(0,1,2,3,4), 칸들] 또는 null
export function shape(C,i){const c=C[i];if(c<0)return null;let l=i,r=i,u=i,d=i;while(X(l)&&C[l-1]==c)l--;while(X(r)<7&&C[r+1]==c)r++;while(u>7&&C[u-8]==c)u-=8;while(d<56&&C[d+8]==c)d+=8;
  const h=r-l+1,v=(d-u)/8+1;if(h<3&&v<3)return null;const s=[];if(h>2)for(let k=l;k<=r;k++)s.push(k);if(v>2)for(let k=u;k<=d;k+=8)if(k!=i||h<3)s.push(k);return[h>4||v>4?PRISM:h>2&&v>2?BURST:h==4?ROW:v==4?COL:0,s]}
const BASE=[0,0,0,60,120,200,300,420,560,700,900];
export class Engine{
  // o: seed, colors, lay(64자), frost(64자), goals, moves, time, rush, timeGem, over('none'이면 둘 곳이 없을 때 끝), relics:[모두, 한번에], board(색 문자열)
  constructor(o={}){this.o=o;const s=o.seed??Math.random()*2**32>>>0;this.r=rng(s);this.cr=Array.from({length:8},(_,i)=>rng(s*31+i*7919+5));this.nc=o.colors||7;this.nid=1;
    const L=o.lay||'.'.repeat(N);this.mask=Array.from(L,c=>c!='#');this.frost=Array.from(o.frost||'0'.repeat(N),Number);this.g=Array(N).fill(null);this.q=[];this.ev=[];this.colTag=Array(8).fill(0);this.swaps=[];
    this.score=0;this.t=0;this.moves=o.moves??null;this.time=o.time??null;this.used=0;this.chain=0;this.best=0;this.busy=false;this.dirty=true;this.over=null;this.fin=0;this.turn=false;this.shadeHit=false;this.rush=0;this.rushT=0;this.sp=0;this.spT=0;this.lvl=1;this.lp=0;this.made=[0,0,0,0,0];this.cnt=Array(7).fill(0);this.left={};this.out=0;this.cleared=0;this.rushes=0;this.combos=0;this.noInput=false;
    this.relLeft=o.relics?o.relics[0]:0;this.relDone=0;this.relIn=0;this.fill(L,o.board);
    const g=o.goals||{};for(const k in g)this.left[k]=g[k];if(g.frost)this.left.frost=this.frost.reduce((a,b)=>a+b,0);if(g.stone===true)this.left.stone=this.g.reduce((a,p)=>a+(p?.k==STONE?1:0),0);if(g.shade)this.left.shade=this.g.reduce((a,p)=>a+(p?.k==SHADE?1:0),0);if(g.relic)this.left.relic=this.relLeft}
  mk(c,k=0,x={}){return{id:this.nid++,c,k,s:0,hp:k==STONE?1:0,ch:0,dy:0,v:0,st:0,t:0,ox:0,oy:0,tag:0,sw:0,i:0,...x}}
  put(i,p){this.g[i]=p;if(p)p.i=i}
  col(x){return(Math.floor(this.cr[x]()*this.nc)+(this.o.rot||0))%7}
  any(){return((this.r()*this.nc|0)+(this.o.rot||0))%7}
  fill(L,B){for(let tries=0;tries<200;tries++){for(let i=0;i<N;i++){const m=L[i];if(m=='#'){this.g[i]=null;continue}
        if(m=='s'||m=='S'){this.put(i,this.mk(-1,STONE,{hp:m=='S'?2:1}));continue}if(m=='x'){this.put(i,this.mk(-1,SHADE));continue}if(m=='r'){this.put(i,this.mk(-1,RELIC));continue}
        let c;if(B){const b=B[i];c=+b}else{let n=0;do c=this.col(X(i));while(n++<30&&(X(i)>1&&this.g[i-1]?.c==c&&this.g[i-2]?.c==c||Y(i)>1&&this.g[i-8]?.c==c&&this.g[i-16]?.c==c))}
        this.put(i,this.mk(c,0,{ch:m=='c'?1:0}))}
      if(B||this.hasMove())break}
    if(B&&this.o.sp)for(const[i,s]of this.o.sp){this.g[i].s=s;if(s==PRISM)this.g[i].c=-1}this.relIn=this.g.filter(p=>p?.k==RELIC).length}
  emit(k,x){this.ev.push({k,...x})}
  idle(p){return p&&p.st==0&&p.dy==0}
  colors(){const C=new Int8Array(N);for(let i=0;i<N;i++){const p=this.g[i];C[i]=p&&p.k==0&&p.s!=PRISM&&p.st==0&&p.dy==0?p.c:-1}return C}
  free(i){const p=this.g[i];return this.idle(p)&&(p.k==GEM||p.k==RELIC)&&!p.ch}
  // ── 움직이기 ──
  legal(a,b,C=this.colors()){if(!this.free(a)||!this.free(b))return false;const p=this.g[a],q=this.g[b];if(p.k==0&&q.k==0&&(p.s==PRISM||q.s==PRISM||p.s&&q.s))return true;const x=C[a];C[a]=C[b];C[b]=x;const r=shape(C,a)||shape(C,b);C[b]=C[a];C[a]=x;return!!r}
  swap(a,b){if(this.over||this.fin||this.noInput||this.moves!==null&&this.moves<=this.swaps.filter(s=>!s.back).length||this.time!==null&&this.time<=0)return false;if(!near(a,b)||!this.free(a)||!this.free(b))return false;this.exch(a,b);this.swaps.push({a,b,t:SWAP});this.emit('swap',{a,b});this.busy=true;return true}
  exch(a,b){const p=this.g[a],q=this.g[b];this.put(a,q);this.put(b,p);p.ox=X(a)-X(b);p.oy=Y(a)-Y(b);q.ox=-p.ox;q.oy=-p.oy;p.st=q.st=1;p.top=1;q.top=0}
  doSwaps(){for(const s of[...this.swaps]){s.t-=DT;const p=this.g[s.b],q=this.g[s.a],f=Math.max(0,s.t/SWAP),e=f*f*(3-2*f);for(const[z,g]of[[p,1],[q,-1]])if(z&&z.st==1){z.ox=(X(s.a)-X(s.b))*g*e;z.oy=(Y(s.a)-Y(s.b))*g*e}
      if(s.t>0)continue;this.swaps.splice(this.swaps.indexOf(s),1);for(const z of[p,q])if(z&&z.st==1){z.st=0;z.ox=z.oy=0}this.dirty=true;if(s.back||!p||!q||!this.idle(p)||!this.idle(q))continue;
      const both=p.k==0&&q.k==0,combo=both&&(p.s==PRISM||q.s==PRISM||p.s&&q.s);const C=this.colors();if(!combo&&!shape(C,s.a)&&!shape(C,s.b)){this.exch(s.a,s.b);this.swaps.push({a:s.a,b:s.b,t:SWAP,back:1});this.emit('bad',{a:s.a,b:s.b});continue}
      this.used++;if(this.moves!==null)this.moves--;this.turn=true;this.emit('move',{});p.sw=q.sw=1;p.tag=q.tag=0;this.relic(p);this.relic(q);this.speed();if(combo)this.combine(p,q,s.b)}}
  speed(){if(this.spT>0)this.sp=Math.min(10,this.sp+1);else this.sp=0;this.spT=2.6;if(this.sp>1&&this.o.rush){this.score+=this.sp*20*this.mul();if(this.sp%5==0)this.emit('speed',{n:this.sp})}}
  mul(){return(this.rushT>0?2:1)*(this.o.level?this.lvl:1)}
  gain(n,i,big){n=Math.round(n)*this.mul();this.score+=n;if(big)this.emit('score',{n,i,big});if('score'in this.left)this.left.score=Math.max(0,this.o.goals.score-this.score)}
  // ── 맞추기 ──
  match(){const C=this.colors(),seen=new Uint8Array(N),runs=[];for(let y=0;y<8;y++)for(let x=0;x<6;){const i=y*8+x;let n=1;if(C[i]>=0)while(x+n<8&&C[i+n]==C[i])n++;if(n>2)runs.push({h:1,n,c:Array.from({length:n},(_,k)=>i+k)});x+=n}
    for(let x=0;x<8;x++)for(let y=0;y<6;){const i=y*8+x;let n=1;if(C[i]>=0)while(y+n<8&&C[i+n*8]==C[i])n++;if(n>2)runs.push({h:0,n,c:Array.from({length:n},(_,k)=>i+k*8)});y+=n}
    if(!runs.length){for(const p of this.g)if(this.idle(p))p.tag=p.sw=0;return}
    const own=new Map;let gs=[];for(const r of runs){const hit=[...new Set(r.c.map(i=>own.get(i)).filter(Boolean))];let g={runs:[r],c:new Set(r.c)};for(const h of hit){g.runs.push(...h.runs);h.c.forEach(i=>g.c.add(i));gs=gs.filter(z=>z!=h)}g.c.forEach(i=>own.set(i,g));gs.push(g)}
    for(const g of gs)this.pop(g);for(const p of this.g)if(this.idle(p))p.tag=p.sw=0}
  pop(g){const cs=[...g.c],ps=cs.map(i=>this.g[i]),n=cs.length,mx=Math.max(...g.runs.map(r=>r.n)),hv=g.runs.some(r=>r.h)&&g.runs.some(r=>!r.h),sp=mx>4?PRISM:hv?BURST:mx==4?(g.runs[0].h?ROW:COL):0,ch=Math.max(...ps.map(p=>p.tag))+1,c=ps[0].c;
    this.chain=Math.max(this.chain,ch);this.best=Math.max(this.best,ch);const cross=cs.filter(i=>g.runs.filter(r=>r.c.includes(i)).length>1);let pv=-1;
    if(sp){const ok=i=>!this.g[i].ch,pick=l=>l.find(i=>ok(i)&&!this.g[i].s)??l.find(ok);pv=pick(cs.filter(i=>this.g[i].sw))??pick(cross)??pick([...cs].sort((a,b)=>Math.abs(cs.indexOf(a)-(n-1)/2)-Math.abs(cs.indexOf(b)-(n-1)/2)))??-1}
    const mid=pv>=0?pv:cs[n>>1];this.emit('match',{c,cs,n,chain:ch,sp,i:mid});this.gain(BASE[Math.min(10,n)]*ch,mid,true);if(ch>=3)this.out+=ch>=5?2:1;
    if(this.o.rush&&!this.fin){if(this.rushT<=0){this.rush+=.075+.035*(n-3)+.02*(ch-1)+.004*this.sp;if(this.rush>=1){this.rush=0;this.rushT=8;this.rushes++;this.emit('rush',{})}}}
    const adj=new Set;for(const i of cs)for(const j of NB[i])if(!g.c.has(j)){const k=this.g[j]?.k;if(k==STONE||k==SHADE)adj.add(j);else if(this.rushT>0&&!sp&&this.g[j]&&this.r()<.34)this.q.push({t:.06,i:j,ch})}
    for(const i of cs){const p=this.g[i];if(i==pv){this.thaw(i);this.count(p.c);if(p.s)this.blow(i,p.s,p.c,ch);p.s=sp;p.st=3;p.t=FORM;p.tm=0;if(sp==PRISM)p.c=-1;this.made[sp]++;this.out+=sp==PRISM?3:sp==BURST?2:1;this.emit('make',{i,s:sp,c,from:cs})}else this.kill(i,ch,pv>=0?pv:null)}
    for(const j of adj)this.kill(j,ch)}
  thaw(i){if(this.frost[i]>0){this.frost[i]--;if(this.left.frost)this.left.frost--;this.gain(30,i);this.emit('thaw',{i,n:this.frost[i]})}}
  count(c){if(c<0)return;this.cnt[c]++;this.cleared++;const k='c'+c;if(this.left[k]>0){this.left[k]--;}}
  // 칸 하나를 터뜨린다. to가 있으면 그리로 빨려 들어간다
  kill(i,ch=1,to=null){const p=this.g[i];if(!p||p.st==2||p.st==3)return;if(p.k==RELIC)return;if(p.st==1){p.st=0;p.ox=p.oy=0}
    if(p.k==STONE){if(--p.hp>0)return this.emit('crack',{i});if(this.left.stone)this.left.stone--;this.gain(50,i);this.emit('stone',{i})}
    else if(p.k==SHADE){this.shadeHit=true;if(this.left.shade)this.left.shade--;this.gain(50,i);this.emit('shade',{i})}
    else{this.thaw(i);if(p.ch){p.ch=0;this.gain(20,i);return this.emit('unchain',{i})}
      this.count(p.c);if(to===null)this.gain(20*Math.min(ch,5),i);if(p.tm&&this.time!==null&&!this.fin){this.time=Math.min(99,this.time+p.tm);this.emit('time',{i,n:p.tm})}this.emit('die',{i,c:p.c,to,dy:p.dy});if(p.s){const s=p.s;p.s=0;this.blow(i,s,p.c,ch)}}
    p.st=2;p.t=DIE;p.to=to;this.colTag[X(i)]=ch;this.busy=true}
  hits(l,ch){for(const[i,t]of l)if(i>=0&&i<N&&this.mask[i])this.q.push({t,i,ch})}
  line(i,row,ch){const l=[];for(let k=0;k<8;k++)l.push(row?[Y(i)*8+k,Math.abs(k-X(i))*.026]:[k*8+X(i),Math.abs(k-Y(i))*.026]);this.hits(l,ch);this.emit('bolt',{i,row})}
  ball(i,r,ch){const l=[];for(let j=0;j<N;j++){const d=Math.abs(X(j)-X(i))+Math.abs(Y(j)-Y(i));if(d<=r)l.push([j,.03+d*.032])}this.hits(l,ch);this.emit('burst',{i,r})}
  common(){const n=Array(7).fill(0);for(const p of this.g)if(p&&p.k==0&&p.c>=0&&p.st!=2)n[p.c]++;return n.indexOf(Math.max(...n))}
  zap(i,c,ch,mode){const L=this.g.filter(p=>p&&p.k==0&&p.c==c&&p.st!=2&&p.i!=i).sort((a,b)=>Math.hypot(X(a.i)-X(i),Y(a.i)-Y(i))-Math.hypot(X(b.i)-X(i),Y(b.i)-Y(i)));const T=.12+L.length*.035;L.forEach((p,k)=>{this.q.push({t:.05+k*.035,p,ch,turn:mode,beam:i});this.q.push({t:mode?T+.18+k*.07:T,p,ch})});this.emit('prism',{i,c});return T}
  blow(i,s,c,ch){this.busy=true;if(s==ROW)this.line(i,true,ch);else if(s==COL)this.line(i,false,ch);else if(s==BURST)this.ball(i,2,ch);else this.zap(i,this.common(),ch)}
  combine(p,q,at){this.combos++;const a=Math.min(p.s,q.s),b=Math.max(p.s,q.s),i=at,o=p.s==PRISM?q:p,ch=1;const use=()=>{for(const z of[p,q]){z.s=0;this.emit('die',{i:z.i,c:z.c,to:null,dy:0});this.count(z.c);this.thaw(z.i);z.st=2;z.t=DIE;this.colTag[X(z.i)]=1}};
    this.emit('combo',{i,a,b});this.out+=b==PRISM?(a==PRISM?6:a?4:2):b==BURST?3:2;
    if(b==PRISM){if(a==PRISM){use();const l=[];for(let j=0;j<N;j++)l.push([j,.1+Math.hypot(X(j)-X(i),Y(j)-Y(i))*.075]);this.hits(l,2);this.gain(3000,i,true);this.emit('nova',{i})}
      else{const c=o.c,s=o.s;use();o.st=2;this.zap(i,c,s?2:1,s||0);this.gain(s?1000:300,i,true)}}
    else if(b==BURST&&a==BURST){use();this.ball(i,4,2);this.gain(800,i,true)}
    else if(b==BURST){use();for(let k=-1;k<2;k++){if(Y(i)+k>=0&&Y(i)+k<8)this.line(i+k*8,true,2);if(X(i)+k>=0&&X(i)+k<8)this.line(i+k,false,2)}this.gain(600,i,true)}
    else{use();this.line(i,true,2);this.line(i,false,2);this.gain(400,i,true)}this.busy=true}
  // ── 한 걸음 ──
  tick(){if(this.over)return;this.t+=DT;if(this.spT>0)this.spT-=DT;if(this.rushT>0){this.rushT-=DT;if(this.rushT<=0)this.emit('rushend',{})}else if(this.rush>0)this.rush=Math.max(0,this.rush-DT*.028);
    if(this.time!==null&&this.time>0&&!this.fin&&!this.hold){const a=this.time;this.time=Math.max(0,a-DT);if(a<=10&&Math.ceil(a)!=Math.ceil(this.time)&&this.time>0)this.emit('sec',{n:Math.ceil(this.time)});if(this.time<=0){this.emit('timeup',{});this.busy=true}}
    if(!this.busy&&!this.dirty)return;
    if(this.q.length){const now=[];for(const z of this.q)if((z.t-=DT)<=0)now.push(z);if(now.length){this.q=this.q.filter(z=>z.t>0);for(const z of now){if(z.p){if(z.p.st==2||this.g[z.p.i]!==z.p)continue;if(z.turn!==undefined){if(z.turn&&!z.p.ch){z.p.s=z.turn==BURST?BURST:this.r()<.5?ROW:COL;this.emit('turn',{i:z.p.i})}this.emit('beam',{a:z.beam,b:z.p.i,c:z.p.c})}else this.kill(z.p.i,z.ch)}else this.kill(z.i,z.ch)}}}
    this.doSwaps();for(const p of this.g)if(p&&p.st>1){p.t-=DT;if(p.t<=0){if(p.st==3){p.st=0;this.dirty=true}else this.g[p.i]=null}}
    if(!this.q.length)this.fall();
    let mv=false;for(let x=0;x<8;x++){let pb=99,vb=0;for(let y=7;y>=0;y--){const p=this.g[y*8+x];if(!p){continue}if(p.dy>0){mv=true;if(p.st==0){p.v=Math.min(VM,p.v+G*DT);p.dy-=p.v*DT}if(y-p.dy>pb-1){p.dy=y-pb+1;p.v=Math.min(p.v,vb)}if(p.dy<=1e-6){p.dy=0;this.emit('land',{i:p.i,v:p.v});p.v=0;this.dirty=true;this.relic(p)}}pb=y-p.dy;vb=p.v}}
    if(this.dirty){this.dirty=false;this.match();if(this.swaps.length)this.dirty=true}
    if(!mv&&!this.q.length&&!this.swaps.length&&!this.dirty&&this.g.every((p,i)=>p?p.st==0&&p.dy==0:!this.mask[i]))this.quiet()}
  relic(p){if(p.k!=RELIC)return;let j=p.i+8;while(j<N&&!this.mask[j])j+=8;if(j<N)return;p.st=2;p.t=.45;p.got=1;this.relDone++;this.relIn--;this.relLeft--;if(this.left.relic)this.left.relic--;this.gain(500,p.i,true);this.emit('relic',{i:p.i})}
  fall(){for(let x=0;x<8;x++){let up=0;for(let y=7;y>=0;y--){const i=y*8+x;if(!this.mask[i]||this.g[i])continue;let j=i-8;while(j>=0&&!this.g[j])j-=8;if(j>=0){const p=this.g[j];if(p.st!=0)break;this.g[j]=null;if(p.dy==0)p.v=0;p.dy+=y-Y(j);this.put(i,p);p.tag=Math.max(p.tag,this.colTag[x])}
        else{const p=this.spawn(x);let top=0;for(let k=y+1;k<8;k++){const q=this.g[k*8+x];if(q){top=Math.min(top,k-q.dy);break}}p.dy=y-Math.min(-1,top-1);const ab=this.g[i+8];p.v=ab&&ab.dy>0?ab.v:0;this.put(i,p);p.tag=this.colTag[x];up++}}}}
  spawn(x){const o=this.o;if(o.relics&&this.relLeft>this.relIn&&this.relIn<o.relics[1]&&this.r()<.12){this.relIn++;return this.mk(-1,RELIC)}const p=this.mk(this.col(x));if(o.timeGem&&(this.tb||0)<45&&this.r()<1/38){p.tm=this.r()<.25?5:3;this.tb=(this.tb||0)+p.tm}return p}
  goalsMet(){const k=Object.keys(this.left);return k.length>0&&k.every(x=>this.left[x]<=0)}
  specials(){return this.g.filter(p=>p&&p.k==0&&p.s)}
  quiet(){this.busy=false;this.colTag.fill(0);const ch=this.chain;this.chain=0;if(this.o.level&&!this.fin){this.lp=this.score-this.lb();while(this.score>=this.need(this.lvl)){this.lvl++;if(this.lvl>3)this.nc=7;this.emit('level',{n:this.lvl})}}
    if(this.fin||this.time===0||this.goalsMet()){if(!this.fin){this.fin=1;this.won=this.goalsMet();this.emit('finale',{n:this.moves||0,won:this.won});if(this.won&&this.moves>0){const L=this.g.filter(p=>p&&p.k==0&&!p.s&&!p.ch);let k=0;while(this.moves>0&&L.length&&k<24){const p=L.splice(this.r()*L.length|0,1)[0];this.moves--;const t=.35+k*.09;this.q.push({t,p,ch:1,turn:this.r()<.3?BURST:ROW,beam:-1});k++}this.gain((this.moves)*500,27);this.moves=0;this.q.forEach(()=>0);this.busy=true;return}}
      const S=this.specials().filter(p=>!p.ch);if(S.length){S.forEach((p,k)=>this.q.push({t:.12+k*.13,p,ch:1}));this.busy=true;return}
      this.over=this.time===0&&!Object.keys(this.left).length?'end':this.won?'win':'lose';this.emit('over',{r:this.over});return}
    if(this.turn){this.turn=false;if(!this.shadeHit)this.creep();this.shadeHit=false;this.emit('rest',{chain:ch})}
    if(this.moves!==null&&this.moves<=0){this.over='lose';this.emit('over',{r:'lose'});return}
    if(!this.hasMove()){if(this.o.over=='none'){this.over='end';this.emit('over',{r:'end',stuck:1})}else this.shuffle()}}
  lb(){return this.lvl<2?0:this.need(this.lvl-1)}need(l){return 4000*l*(l+1)/2+1500*(l-1)*l*(l+1)/3}
  creep(){const S=this.g.filter(p=>p?.k==SHADE);if(!S.length)return;const o=[];for(const p of S)for(const j of NB[p.i]){const q=this.g[j];if(q&&q.k==0&&!q.s&&!q.ch)o.push([p.i,j])}if(!o.length)return;const[a,j]=o[this.r()*o.length|0];this.put(j,this.mk(-1,SHADE,{born:.3}));if(this.left.shade!=null)this.left.shade++;this.emit('creep',{a,i:j})}
  // 섞어도 둘 곳이 없으면(바위와 사슬에 갇힘) 가로막는 것을 몇 개씩 치우며 다시 섞는다
  shuffle(){let ok=false;for(let r=0;r<12&&!ok;r++){if(r){const B=this.g.filter(p=>p&&(p.k==STONE||p.k==SHADE||p.ch));for(let k=0;k<5&&B.length;k++){const p=B.splice(this.r()*B.length|0,1)[0];if(p.ch)p.ch=0;else{if(p.k==STONE&&this.left.stone)this.left.stone--;if(p.k==SHADE&&this.left.shade)this.left.shade--;p.k=0;p.c=this.any();p.hp=0}}}
      const L=this.g.filter(p=>p&&p.k==0&&!p.ch);for(let n=0;n<80&&!ok;n++){const s=L.map(p=>p.i);for(let k=s.length-1;k>0;k--){const j=this.r()*(k+1)|0;[s[k],s[j]]=[s[j],s[k]]}L.forEach((p,k)=>this.put(s[k],p));if(n>30)for(const p of L)if(!p.s)p.c=this.any();const C=this.colors();let bad=false;for(let i=0;i<N&&!bad;i++)if(shape(C,i))bad=true;ok=!bad&&this.hasMove()}}
    this.emit('shuffle',{});this.dirty=true;this.busy=true}
  // ── 보상: 이어하기, 다시 섞기, 부스터. 왜 불렸는지는 모른다 ──
  extend({moves=0,time=0}){if(this.moves!==null)this.moves=Math.max(0,this.moves)+moves;if(this.time!==null)this.time=Math.max(0,this.time)+time;this.over=null;this.fin=0;this.won=false;this.busy=this.dirty=true}
  // 저절로 섞기와 달리 여러 번 섞어 보고 둘 곳이 많고 특수 꽃이 나올 판을 고른다
  remix(){if(!this.canTool())return false;const G=()=>this.g.map(p=>p&&[p,p.c]);let best=null,bv=-1;const ev=this.ev;for(let k=0;k<10;k++){this.ev=[];this.shuffle();const L=this.moveList(),v=L.length+L.filter(m=>m.s).length*6;if(v>bv){bv=v;best=G()}}best.forEach((q,i)=>{this.g[i]=null;if(q){q[0].c=q[1];this.put(i,q[0])}});this.ev=ev;this.emit('shuffle',{by:1});this.dirty=this.busy=true;return true}
  boost(k,i){const p=this.g[i];if(!this.canTool()||!this.mask[i]||!p||!this.idle(p)||k=='color'&&(p.k!=GEM||p.c<0))return false;this.busy=true;
    if(k=='cross'){this.line(i,true,2);this.line(i,false,2)}
    else if(k=='bomb'){const l=[];for(let y=-1;y<2;y++)for(let x=-1;x<2;x++)if(X(i)+x>=0&&X(i)+x<8&&Y(i)+y>=0&&Y(i)+y<8)l.push([i+y*8+x,.04+.04*(Math.abs(x)+Math.abs(y))]);this.hits(l,2);this.emit('burst',{i,r:3})}
    else{const T=this.zap(i,p.c,2);this.q.push({t:T,p,ch:2})}return true}
  // ── 도구와 방해 ──
  canTool(){return!this.over&&!this.fin&&!this.busy}
  hammer(i){const p=this.g[i];if(!p||p.k==RELIC||!this.idle(p))return false;this.emit('hammer',{i});if(p.k==STONE)p.hp=1;this.busy=true;this.kill(i,1);return true}
  force(a,b){if(!near(a,b)||!this.idle(this.g[a])||!this.idle(this.g[b]))return false;const p=this.g[a],q=this.g[b];p.ch=q.ch=0;this.put(a,q);this.put(b,p);p.sw=q.sw=1;this.emit('swap',{a,b});this.dirty=true;this.busy=true;if(p.k==0&&q.k==0&&(p.s==PRISM||q.s==PRISM||p.s&&q.s))this.combine(p,q,b);for(const z of[p,q])if(z.st==0)this.relic(z);return true}
  receive(n){const L=this.g.filter(p=>p&&p.k==0&&!p.s&&!p.ch&&p.st==0),have=this.g.filter(p=>p?.ch).length;n=Math.min(n,16-have,L.length);const o=[];while(n-->0&&L.length){const p=L.splice(this.r()*L.length|0,1)[0];p.ch=1;o.push(p.i)}if(o.length){this.emit('chained',{l:o});if(!this.busy)this.busy=this.dirty=true}return o.length}
  // ── 둘 만한 곳 찾기 ──
  hasMove(){const C=this.colors();for(let i=0;i<N;i++){if(X(i)<7&&this.legal(i,i+1,C))return true;if(i<56&&this.legal(i,i+8,C))return true}return false}
  moveList(){const C=this.colors(),o=[],L=this.left,SV=[0,7,7,11,22];const val=(cs,c)=>{let v=0;for(const i of cs){const p=this.g[i];v+=1+Y(i)*.05;if(p?.s)v+=6;if(p?.ch)v+=2.5;if(this.frost[i]&&L.frost)v+=3.2;for(const j of NB[i]){const q=this.g[j];if(q?.k==STONE)v+=L.stone?2.4:.8;if(q?.k==SHADE)v+=3.2}if(L.relic)for(let j=i-8;j>=0;j-=8)if(this.g[j]?.k==RELIC)v+=2.2}if(L['c'+c]>0)v+=cs.length*1.3;return v};
    const go=(a,b)=>{if(!this.free(a)||!this.free(b))return;const p=this.g[a],q=this.g[b];if(p.k==0&&q.k==0&&(p.s==PRISM||q.s==PRISM||p.s&&q.s)){const x=Math.min(p.s,q.s),y=Math.max(p.s,q.s);o.push({a,b,v:y==PRISM?(x==PRISM?70:x?42:16+(L['c'+Math.max(p.c,q.c)]>0?8:0)):y==BURST?26:18,s:-1});return}
      const x=C[a];C[a]=C[b];C[b]=x;const A=shape(C,a),B=shape(C,b);let v=0,s=0;if(A){v+=val(A[1],C[a])+SV[A[0]];s=A[0]}if(B){v+=val(B[1],C[b])+SV[B[0]];s=Math.max(s,B[0])}C[b]=C[a];C[a]=x;if(A||B)o.push({a,b,v,s,c:[...(A?A[1]:[]),...(B?B[1]:[])]})};
    for(let i=0;i<N;i++){if(X(i)<7)go(i,i+1);if(i<56)go(i,i+8)}return o.sort((a,b)=>b.v-a.v)}
  // ── 작게 접기: 남에게 보여 줄 판, 이어 하기 ──
  pack(){let s='';for(let i=0;i<N;i++){const p=this.g[i];let v=0;if(p&&p.st!=2)v=p.k==STONE?59:p.k==RELIC?60:p.k==SHADE?61:p.s==PRISM?58:1+p.c+7*p.s+(p.ch?28:0);s+=AB[v]}return s}
  save(){if(this.busy||this.over)return null;return{b:this.pack(),score:this.score,lvl:this.lvl,used:this.used,seed:[this.r.get(),...this.cr.map(r=>r.get())],best:this.best,cleared:this.cleared,made:this.made,cnt:this.cnt}}
  load(d){for(let i=0;i<N;i++){const u=unpack(d.b[i]);this.put(i,u?this.mk(u.c,u.k,{s:u.s,ch:u.ch,hp:u.k==STONE?1:0}):null)}Object.assign(this,{score:d.score,lvl:d.lvl,used:d.used,best:d.best,cleared:d.cleared,made:d.made,cnt:d.cnt});this.r.set(d.seed[0]);this.cr.forEach((r,i)=>r.set(d.seed[i+1]));if(this.o.level&&this.lvl>3)this.nc=7;this.busy=this.dirty=true}
}
const AB='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';
export function unpack(ch){let v=AB.indexOf(ch);if(v<=0)return null;if(v==59)return{k:1,c:-1,s:0,ch:0};if(v==60)return{k:2,c:-1,s:0,ch:0};if(v==61)return{k:3,c:-1,s:0,ch:0};if(v==58)return{k:0,c:-1,s:4,ch:0};v--;const c=v>=28?1:0;v%=28;return{k:0,c:v%7,s:v/7|0,ch:c}}
export const okPack=s=>typeof s=='string'&&/^[0-9a-zA-Z]{64}$/.test(s);
// ───────── 컴퓨터 ─────────
// 생각하는 시간과 눈썰미가 다르다. 눈썰미가 낮으면 좋은 자리를 놓치고 눈에 띄는 자리를 고른다
export class Bot{constructor(e,k,seed){this.e=e;this.k=k;this.r=rng(seed??Math.random()*2**32);this.w=1.2+this.r()}
  pick(){const L=this.e.moveList();if(!L.length)return null;const see=L.filter(()=>this.r()<this.k.eye);const l=see.length?see:[L[this.r()*L.length|0]];return l[0]}
  step(dt=DT){this.w-=dt;if(this.w>0)return;const m=this.pick();if(m&&this.e.swap(m.a,m.b)){this.w=this.k.lo+this.r()*(this.k.hi-this.k.lo)}else this.w=.15}}
export const RIVALS=[{c:2,eye:.10,lo:2.3,hi:4.2},{c:1,eye:.18,lo:1.8,hi:3.1},{c:3,eye:.28,lo:1.35,hi:2.4},{c:4,eye:.42,lo:1.0,hi:1.8},{c:5,eye:.62,lo:.72,hi:1.3},{c:0,eye:.85,lo:.5,hi:.9},{c:6,eye:1,lo:.3,hi:.55}];
