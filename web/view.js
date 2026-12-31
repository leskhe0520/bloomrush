// ───────── 판 하나를 그리고, 엔진이 알려 온 일을 빛과 조각으로 바꾼다 ─────────
import{put,solid,line,SP}from'./gl.js';import{RGB,cfg}from'./base.js';import{ROW,COL,BURST,PRISM,STONE,RELIC,SHADE,unpack,shape}from'./engine.js';
const CREAM=[1,.97,.88],TAU=Math.PI*2,X=i=>i&7,Y=i=>i>>3,cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),W3=[1,1,1],GOLD=[1,.84,.4];
const back=x=>1+2.7*(x-1)**3+1.7*(x-1)**2,out3=x=>1-(1-x)**3;
export const FRAME=[[1,.98,.93],[.96,.84,.58],[.95,.72,.79],[.66,.80,.62],[.80,.73,.94]];
export class View{
  constructor(e){this.set(e);this.r={x:0,y:0,s:40,f:false};this.parts=[];this.fx=[];this.t=0;this.shk=0;this.flash=0;this.heat=0;this.sel=-1;this.hint=null;this.anim=new Map;this.sq=new Map;this.cur=-1;this.mark=null;this.dim=0;this.grow=0}
  set(e){this.e=e;this.top=Array.from({length:8},(_,x)=>{let y=0;while(y<8&&!e.mask[y*8+x])y++;return y});this.sel=-1;this.hint=null;this.anim?.clear();this.sq?.clear()}
  place(x,y,size,f=false){this.r={x,y,s:size/8,f}}
  // 판 칸 자리 → 화면
  P(x,y){const r=this.r;return r.f?[r.x+(8-x)*r.s,r.y+(8-y)*r.s]:[r.x+x*r.s,r.y+y*r.s]}
  at(px,py){const r=this.r;let x=(px-r.x)/r.s,y=(py-r.y)/r.s;if(r.f){x=8-x;y=8-y}if(x<0||y<0||x>=8||y>=8)return-1;const i=(y|0)*8+(x|0);return this.e.mask[i]?i:-1}
  s(sp,x,y,w,h,a,c,al,ad,wh){const[p,q]=this.P(x,y),s=this.r.s;put(sp,p+this.dx,q+this.dy,w*s,h*s,(a||0)+(this.r.f?Math.PI:0),c,al,ad,wh)}
  l(x0,y0,x1,y1,w,c,al){const[a,b]=this.P(x0,y0),[d,e]=this.P(x1,y1);line(a+this.dx,b+this.dy,d+this.dx,e+this.dy,w*this.r.s,c,al)}
  shake(n){if(!cfg.calm)this.shk=Math.min(.6,this.shk+n*.42)}
  shards(x,y,c,n=6,v=5){if(cfg.calm)n=Math.min(2,n);const q=RGB[c]||W3;for(let i=0;i<n&&this.parts.length<700;i++){const a=rnd(TAU),s=rnd(.3,1)*v;this.parts.push({sp:SP.SHARD,x:x+Math.cos(a)*.15,y:y+Math.sin(a)*.15,vx:Math.cos(a)*s,vy:Math.sin(a)*s-1.5,g:3.1,dr:2.1,sw:rnd(.8,2.2),p:rnd(TAU),l:rnd(1,1.9),t:0,z:rnd(.20,.40),r:rnd(TAU),w:rnd(-7,7),c:q,ad:0})}}
  sparks(x,y,c,n=6,v=4,l=.6){if(cfg.calm)n=Math.min(2,n);for(let i=0;i<n&&this.parts.length<700;i++){const a=rnd(TAU),s=rnd(.1,1)*v;this.parts.push({sp:SP.SPARK,x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,g:0,dr:3,l:rnd(.5,1)*l,t:0,z:rnd(.25,.6),r:rnd(TAU),w:rnd(-3,3),c,ad:1})}}
  add(k,l,x){this.fx.push({k,l,t:0,...x})}
  take(ev){for(const v of ev){const i=v.i,x=X(i)+.5,y=Y(i)+.5;switch(v.k){
    case'match':{const c=RGB[v.c];for(const j of v.cs)this.add('glow',.55,{x:X(j)+.5,y:Y(j)+.5,c,z:2.1});if(v.i!=null)this.add('ring',.7,{x:X(v.i)+.5,y:Y(v.i)+.5,c:CREAM,z:2.2+v.n*.35,al:.55});this.shake(.03*v.chain);break}
    case'die':this.shards(x,y,v.c,v.to==null?6:3);break;
    case'make':{const c=RGB[v.c];this.add('ring',.45,{x,y,c,z:2.6});this.sparks(x,y,c,10,5);this.shake(.08);break}
    case'bolt':{const c=RGB[(i*5+this.t|0)%7];this.add('bolt',.7,{i,row:v.row,c});this.shake(.2);for(let k=0;k<8;k++){const px=v.row?k+.5:x,py=v.row?y:k+.5;this.shards(px,py,(k+i)%7,2,3.4)}break}
    case'burst':{const z=v.r>2?9:5.4;this.add('ring',.55,{x,y,c:CREAM,z});this.add('ring',.95,{x,y,c:[1,.78,.80],z:z*1.3,al:.6});this.add('glow',.7,{x,y,c:[1,.88,.72],z:z*1.15});for(let k=0;k<7;k++)this.shards(x,y,k,v.r>2?6:3,v.r>2?11:7);this.shake(v.r>2?.7:.38);break}
    case'prism':this.add('spin',.9,{x,y});this.shake(.3);break;
    case'beam':if(v.a>=0)this.add('zap',.32,{a:v.a,b:v.b,c:RGB[v.c]||W3});break;
    case'turn':this.add('ring',.35,{x,y,c:W3,z:1.8});break;
    case'nova':this.flash=.32;for(let k=0;k<4;k++)this.add('ring',.9+k*.15,{x,y,c:RGB[k+1],z:9+k*4});this.shake(1);break;
    case'combo':this.add('glow',.6,{x,y,c:W3,z:5});break;
    case'score':if(v.n>=90)this.add('num',.95,{x:cl(x,1,7),y:cl(y,.7,7.6),n:v.n,z:cl(.34+Math.log10(v.n/60)*.2,.34,.95)});break;
    case'thaw':this.shards(x,y,-1,5,4);this.add('glow',.3,{x,y,c:[.7,.9,1],z:1.6});break;
    case'stone':for(let k=0;k<9;k++)this.parts.push({sp:SP.STONE,x,y,vx:rnd(-4,4),vy:rnd(-5,1),g:17,l:rnd(.4,.8),t:0,z:rnd(.14,.34),r:rnd(TAU),w:rnd(-9,9),c:W3,ad:0});this.shake(.1);break;
    case'crack':this.shards(x,y,-1,5,3);this.shake(.06);break;
    case'shade':this.sparks(x,y,[.75,.3,1],12,4);break;case'creep':this.add('glow',.7,{x,y,c:[.7,.2,1],z:2.6});break;
    case'unchain':for(let k=0;k<6;k++)this.parts.push({sp:SP.SHARD,x,y,vx:rnd(-4,4),vy:rnd(-5,1),g:17,l:.6,t:0,z:rnd(.1,.2),r:rnd(TAU),w:rnd(-9,9),c:[.45,.85,.3],ad:0});break;
    case'chained':for(const j of v.l)this.add('ring',.5,{x:X(j)+.5,y:Y(j)+.5,c:[1,.35,.35],z:2});this.shake(.4);break;
    case'relic':this.sparks(x,y,GOLD,26,7,1);this.add('glow',.7,{x,y,c:GOLD,z:4});break;
    case'time':this.add('num',1.1,{x,y,n:'+'+v.n,z:.62,c:[.5,1,.8]});break;
    case'rush':this.flash=.22;this.shake(.5);break;
    case'hammer':this.add('ring',.5,{x,y,c:W3,z:3.4});this.shake(.4);break;
    case'land':if(v.v>3)this.sq.set(i,{t:0,a:Math.min(.21,v.v*.0135)});break;
    case'bad':this.sel=-1;break;case'shuffle':this.grow=.45;break}}}
  // 고른 꽃을 옮기면 특수 꽃이 생기는 곳을 미리 알린다
  ahead(i){const e=this.e,o=[];if(!e.free(i))return o;const C=e.colors();for(const j of[i-1,i+1,i-8,i+8]){if(j<0||j>63||Math.abs(X(i)-X(j))+Math.abs(Y(i)-Y(j))!=1||!e.free(j))continue;const t=C[i];C[i]=C[j];C[j]=t;const s=Math.max(shape(C,i)?.[0]||0,shape(C,j)?.[0]||0);C[j]=C[i];C[i]=t;if(s)o.push([j,s,e.g[i].c])}return o}
  badge(j,s,c){const k=.5+.5*Math.sin(this.t*4),x=X(j)+.5,y=Y(j)+.5;this.s(SP.GLOW,x,y,1.8+.2*k,1.8+.2*k,0,CREAM,.22+.2*k,.8);this.s(SP.SEL,x,y,1.04+.05*k,1.04+.05*k,0,CREAM,.95);const u=x+.30,v=y-.30,z=.62+.05*k;this.s(SP.DOT,u,v,z*1.02,z*1.02,0,W3,1);
    if(s==PRISM)this.s(7*16+((this.t*9|0)%16),u,v,z*.85,z*.85);else if(s==BURST){this.s(SP.SPARK,u,v,z*1.25,z*1.25,this.t,[.93,.60,.28],1);this.s(SP.GLOW,u,v,z*.6,z*.6,0,[1,.72,.38],1)}else for(const d of[-1,1])this.s(SP.ARROW,u+(s==ROW?d*.12:0),v+(s==COL?d*.12:0),.25,.25,(s==COL?Math.PI/2:0)+(d<0?Math.PI:0),[.42,.66,.50],1)}
  // 보상을 받으면 판 위로 꽃잎이 쏟아진다
  shower(){for(let k=0;k<26;k++)this.shards(rnd(.3,7.7),rnd(-.3,1.6),k%7,1,3);this.add('ring',1,{x:4,y:4,c:CREAM,z:12,al:.6})}
  // 한 장면 앞으로
  step(dt){this.t+=dt;const e=this.e;this.shk=Math.max(0,this.shk-dt*2.4);this.flash=Math.max(0,this.flash-dt*2.2);this.grow=Math.max(0,this.grow-dt);this.heat+=((e.rushT>0?1:0)-this.heat)*Math.min(1,dt*5);
    for(const p of this.parts){p.t+=dt;p.vy+=p.g*dt;if(p.dr){const d=Math.exp(-p.dr*dt);p.vx*=d;p.vy*=d}p.x+=(p.vx+(p.sw?Math.sin(p.t*4.5+p.p)*p.sw:0))*dt;p.y+=p.vy*dt;p.r+=p.w*dt}this.parts=this.parts.filter(p=>p.t<p.l);for(const f of this.fx)f.t+=dt;this.fx=this.fx.filter(f=>f.t<f.l);for(const[k,v]of this.sq)(v.t+=dt)>.55&&this.sq.delete(k);
    for(const[k,v]of this.anim)v+dt>1?this.anim.delete(k):this.anim.set(k,v+dt);
    if(!cfg.calm&&Math.random()<dt*2.4){const p=e.g[Math.random()*64|0];if(p&&p.k==0&&p.s!=PRISM&&!this.anim.has(p.id))this.anim.set(p.id,0)}
    if(this.heat>.3&&!cfg.calm&&Math.random()<dt*20){const s=Math.random()*4|0,u=rnd(8);this.parts.push({sp:SP.GLOW,x:s==0?0:s==1?8:u,y:s==2?0:s==3?8:u,vx:rnd(-.4,.4),vy:rnd(-3,-1),g:-2,l:rnd(.5,1),t:0,z:rnd(.3,.7),r:0,w:0,c:[1,rnd(.78,.9),.6],ad:.6})}}
  gemAt(p,x,y,z,al,wh=0){const t=this.t;
    if(p.s==BURST){const k=.5+.5*Math.sin(t*5+p.id);this.s(SP.GLOW,x,y,1.75+.2*k,1.75+.2*k,0,[1,.86,.62],al*.75,.8)}
    else if(p.s==PRISM){const h=t*.35+p.id*.2;this.s(SP.GLOW,x,y,1.9,1.9,0,[.6+.4*Math.cos(h*TAU),.6+.4*Math.cos((h-.33)*TAU),.6+.4*Math.cos((h-.67)*TAU)],al*.75,1)}
    const an=this.anim.get(p.id),fr=p.s==PRISM?(t*9+p.id*3|0)%16:an!=null?Math.min(15,an*16|0):0;const q=this.sq.get(p.i),sy=p.st==0&&p.dy>0?1+Math.min(.11,p.v*.0075):q&&p.st==0?1-q.a*Math.exp(-q.t*6.5)*Math.cos(q.t*21):1;
    this.s((p.s==PRISM?7:p.c)*16+fr,x,y+(1-sy)*.45,.97*z*(2-sy),.97*z*sy,0,W3,al,0,wh);
    if(p.s==ROW||p.s==COL){const v=p.s==COL,a=v?Math.PI/2:0,k=.5+.5*Math.sin(t*7+p.id);this.s(SP.BEAM,x,y,1.02*z,(.50+.10*k)*z,a,W3,al*(.75+.25*k),.8);const m=((t*1.1+p.id*.37)%1)*.10+.37;for(const d of[-1,1])this.s(SP.ARROW,x+(v?0:d*m),y+(v?d*m:0),.31*z,.31*z,a+(d<0?Math.PI:0),W3,al)}
    if(p.s==BURST){const k=.6+.4*Math.sin(t*6+p.id);this.s(SP.GLOW,x,y,.8*z,.8*z,0,[1,.9,.6],al*k*.8,1);for(let j=0;j<3;j++){const a=t*2.6+j*TAU/3+p.id;this.s(SP.SPARK,x+Math.cos(a)*.38*z,y+Math.sin(a)*.38*z,.52*z,.52*z,a,[1,.85,.45],al,1)}}
    if(an!=null){const f=Math.sin(an*Math.PI);this.s(SP.SPARK,x-.2+an*.35,y-.22,.62*f,.62*f,an*2,W3,al*f,1)}
    if(p.tm)this.s(SP.CLOCK,x+.26,y+.26,.5*z,.5*z,0,p.tm>3?[1,.7,.75]:W3,al)}
  draw(fr=0){const e=this.e,r=this.r,a=this.shk*this.shk*r.s*.35;this.dx=a?rnd(-a,a):0;this.dy=a?rnd(-a,a):0;const M=e.mask,H=this.heat;
    // 판은 뒤 그림판(bed)에 있다. 러쉬 때만 은은하게 데운다
    if(H>.02)for(let i=0;i<64;i++)if(M[i])this.s(SP.GLOW,X(i)+.5,Y(i)+.5,1.9,1.9,0,[1,.90,.66],H*(.30+.06*Math.sin(this.t*3+X(i))),.4);
    for(let i=0;i<64;i++)if(e.frost[i])this.s(e.frost[i]>1?SP.ICE2:SP.ICE1,X(i)+.5,Y(i)+.5,.985,.985,0,W3,.92);
    if(this.mark)for(const i of this.mark){const k=.5+.5*Math.sin(this.t*6);this.s(SP.GLOW,X(i)+.5,Y(i)+.5,1.9,1.9,0,GOLD,.35+.4*k,1)}
    if(e.o.relics){for(let x=0;x<8;x++){let y=7;while(y>=0&&!M[y*8+x])y--;if(y>=0){const k=.5+.5*Math.sin(this.t*3+x);this.s(SP.ARROW,x+.5,y+1.1+.05*k,.24,.24,Math.PI/2,GOLD,.5+.4*k)}}}
    const g0=this.grow>0?1-Math.sin(this.grow/.45*Math.PI)*.9:1;
    // 조각: 움직이는 것은 위에
    for(let pass=0;pass<2;pass++)for(let i=0;i<64;i++){const p=e.g[i];if(!p)continue;const up=p.st==1&&p.top||p.st==2&&p.to!=null;if((up?1:0)!=pass)continue;let x=X(i)+.5+p.ox,y=Y(i)+.5+p.oy-(p.dy>0?Math.max(0,p.dy-p.v*fr):0),z=g0,al=1,wh=0;
      const over=this.top[X(i)]+.5-y;if(over>0)al=cl(1-over*1.25);if(al<=0)continue;
      if(p.st==1&&p.top)z*=1+.13*Math.sin(Math.max(Math.abs(p.ox),Math.abs(p.oy))*Math.PI);
      if(p.st==2){const f=cl(1-p.t/(p.got?.45:.2));if(p.got){y+=f*.9;al*=1-f*f;z*=1+f*.3}else if(p.to!=null){const k=f*f;x+=(X(p.to)-X(i))*k;y+=(Y(p.to)-Y(i))*k;z*=1-.35*f;wh=f*.7}else{z*=f<.3?1+f*.6:1.18*(1-(f-.3)/.7);wh=cl(f*1.6,0,.5);al*=1-f*f*f}}
      if(p.st==3){const f=1-p.t/.2;wh=1-f;z*=1+.35*Math.sin(f*Math.PI)}if(p.born){z*=1-p.born/.3;p.born=Math.max(0,p.born-.016)}
      if(this.sel==i){z*=1.06;const k=.5+.5*Math.sin(this.t*8);this.s(SP.SEL,x,y,1.02+.05*k,1.02+.05*k,0,GOLD,1);if(!this.anim.has(p.id))this.anim.set(p.id,0)}
      if(this.hint&&this.hint.includes(i)){const o=this.hint[0]==i?this.hint[1]:this.hint[0],k=Math.max(0,Math.sin(this.t*3))*.10;x+=(X(o)-X(i))*k;y+=(Y(o)-Y(i))*k;{const m=.5+.5*Math.sin(this.t*3);this.s(SP.GLOW,x,y,1.8,1.8,0,CREAM,.35+.45*m,.55);this.s(SP.SPARK,x+.27,y-.27,.62*m,.62*m,this.t,W3,m,.8)}}
      if(p.k==STONE)this.s(p.hp>1?SP.STONE:SP.CRACK,x,y,.98*z,.98*z,0,W3,al,0,wh);else if(p.k==RELIC){this.s(SP.GLOW,x,y,1.4,1.4,0,GOLD,.35*al,1);this.s(SP.RELIC,x,y,.98*z,.98*z,0,W3,al,0,wh)}else if(p.k==SHADE){const k=1+.05*Math.sin(this.t*3+i);this.s(SP.SHADE,x,y,z*k,z*k,0,W3,al,0,wh)}else{this.gemAt(p,x,y,z,al,wh);if(p.ch)this.s(SP.CHAIN,x,y,1.02,1.02,0,W3,al)}}
    if(this.cur>=0)this.s(SP.SEL,X(this.cur)+.5,Y(this.cur)+.5,1.08,1.08,0,W3,.9);
    if(this.tut){const[a,b]=this.tut,k=(this.t*.8)%1,f=out3(cl(k*1.6)),x=X(a)+.5+(X(b)-X(a))*f,y=Y(a)+.5+(Y(b)-Y(a))*f,q=k>.8?(1-k)*5:1;this.s(SP.GLOW,x,y,1.3,1.3,0,W3,.55*q,1);this.s(SP.RING,x,y,.85,.85,0,W3,.9*q,1)}
    if(this.sel>=0&&!e.busy)for(const a of this.ahead(this.sel))this.badge(...a);else if(this.hint&&!e.busy){const[a,b]=this.hint,t=this.ahead(a).find(x=>x[0]==b);if(t)this.badge(...t)}
    // 빛
    for(const f of this.fx){const k=f.t/f.l,q=1-k;switch(f.k){
      case'glow':this.s(SP.GLOW,f.x,f.y,f.z*(.6+.4*k),f.z*(.6+.4*k),0,f.c,q*.8,1);break;case'ring':{const z=f.z*out3(k);this.s(SP.RING,f.x,f.y,z,z,0,f.c,q*(f.al||.8),.75);break}
      case'bolt':{const g=out3(cl(k*2.4)),x=X(f.i)+.5,y=Y(f.i)+.5,w=1.35*q+.1;if(f.row){this.l(x-(x+.3)*g,y,x+(8.3-x)*g,y,w,f.c,q*.8);this.l(x-(x+.3)*g,y,x+(8.3-x)*g,y,w*.45,W3,q)}else{this.l(x,y-(y+.3)*g,x,y+(8.3-y)*g,w,f.c,q*.8);this.l(x,y-(y+.3)*g,x,y+(8.3-y)*g,w*.45,W3,q)}break}
      case'zap':{const x0=X(f.a)+.5,y0=Y(f.a)+.5,x1=X(f.b)+.5,y1=Y(f.b)+.5,n=5,nx=-(y1-y0),ny=x1-x0,L=Math.hypot(nx,ny)||1;let a=x0,b=y0;for(let j=1;j<=n;j++){const u=j/n,o=.42*Math.sin(u*Math.PI),c=x0+(x1-x0)*u+nx/L*o,d=y0+(y1-y0)*u+ny/L*o;this.l(a,b,c,d,.42*q,f.c,q*.8);this.l(a,b,c,d,.14*q,CREAM,q);a=c;b=d}this.s(SP.GLOW,x1,y1,1.8*q,1.8*q,0,f.c,q,1);break}
      case'spin':for(let j=0;j<7;j++){const a=f.t*9+j*TAU/7,d=.9*Math.sin(k*Math.PI);this.s(SP.SPARK,f.x+Math.cos(a)*d,f.y+Math.sin(a)*d,1.1*q,1.1*q,a,RGB[j],q,1)}break;
      case'num':{const s=String(f.n),z=f.z*(k<.18?back(k/.18):1),w=z*.62,y=f.y-k*.8,al=k>.7?(1-k)/.3:1,fl=1;for(let j=0;j<s.length;j++){const c=s[j]=='+'?SP.PLUS:SP.D0+ +s[j];this.s(c,f.x+(j-(s.length-1)/2)*w,y,z*1.35,z*1.35,0,f.c||(z>.6?GOLD:W3),al)}break}}}
    for(const p of this.parts){const q=1-p.t/p.l;this.s(p.sp,p.x,p.y,p.z*(.4+.6*q),p.z*(.4+.6*q),p.r,p.c,Math.min(1,q*1.8),p.ad)}
    if(this.flash>0)for(let i=0;i<64;i++)if(M[i]){const[p,q]=this.P(X(i)+.5,Y(i)+.5);solid(p-r.s/2,q-r.s/2,r.s,r.s,CREAM,this.flash*.6,.4)}
    if(this.dim>0)for(let i=0;i<64;i++)if(M[i]){const[p,q]=this.P(X(i)+.5,Y(i)+.5);solid(p-r.s/2,q-r.s/2,r.s+.4,r.s+.4,[.02,.03,.08],this.dim)}}
}
// 남의 판을 작게
export function mini(s,x,y,z){const c=z/8;solid(x-1,y-1,z+2,z+2,[.51,.625,.53],.95);for(let i=0;i<64;i++){const p=unpack(s[i]);if(!p)continue;const px=x+(X(i)+.5)*c,py=y+(Y(i)+.5)*c;put(p.k==STONE?SP.CRACK:p.k==RELIC?SP.RELIC:p.k==SHADE?SP.SHADE:(p.s==PRISM?7:p.c)*16,px,py,c*.98,c*.98);if(p.s&&p.s!=PRISM)put(SP.GLOW,px,py,c*1.3,c*1.3,0,W3,.7,1);if(p.ch)put(SP.CHAIN,px,py,c,c)}}

// ───────── 판의 바탕: 둥근 테두리를 두른 꽃밭 한 장. 자리나 모양이 바뀔 때만 다시 그린다 ─────────
let bk='';export function bed(cv,views,dpr){const k=innerWidth+'/'+innerHeight+'/'+dpr+cfg.frame+views.map(v=>[v.r.x|0,v.r.y|0,v.r.s.toFixed(2),v.r.f,v.e.mask.map(Number).join('')]).join();const v0=views[0];cv.style.transform=v0&&(v0.dx||v0.dy)?`translate(${v0.dx.toFixed(1)}px,${v0.dy.toFixed(1)}px)`:'';if(k==bk)return;bk=k;const w=Math.round(innerWidth*dpr),h=Math.round(innerHeight*dpr);cv.width=w;cv.height=h;const g=cv.getContext('2d');g.scale(dpr,dpr);const F=FRAME[cfg.frame]||FRAME[0],css=(m=1)=>`rgb(${F.map(c=>c*m*255|0)})`;
  for(const v of views){const{x,y,s,f}=v.r,M=v.e.mask;if(!s)continue;g.save();if(f){g.translate(x+8*s,y+8*s);g.rotate(Math.PI)}else g.translate(x,y);const p=outline(M,s,s*.30);
    g.save();g.shadowColor='rgba(44,62,48,.42)';g.shadowBlur=s*.5*dpr;g.shadowOffsetY=s*.12*dpr*(f?-1:1);g.lineJoin='round';g.lineWidth=s*.30;g.strokeStyle=css();g.stroke(p);g.restore();g.lineWidth=s*.30;g.strokeStyle=css(.86);g.stroke(p);g.lineWidth=s*.22;g.strokeStyle=css();g.stroke(p);
    g.fillStyle='#75907b';g.fill(p);g.save();g.clip(p);for(let i=0;i<64;i++)if(M[i]){g.fillStyle=(X(i)+Y(i))&1?'#7f9a84':'#89a48d';g.beginPath();g.roundRect(X(i)*s+s*.03,Y(i)*s+s*.03,s*.94,s*.94,s*.2);g.fill()}g.lineWidth=s*.10;g.strokeStyle='rgba(50,72,56,.28)';g.stroke(p);g.restore();g.restore()}}
// 칸들의 바깥선을 따라가며 모서리를 둥글린다
function outline(M,s,r){const at=(x,y)=>x>=0&&y>=0&&x<8&&y<8&&M[y*8+x],E=new Map,add=(a,b,c,d)=>{const k=a+','+b;E.has(k)||E.set(k,[]);E.get(k).push([c,d])};for(let y=0;y<8;y++)for(let x=0;x<8;x++)if(at(x,y)){if(!at(x,y-1))add(x,y,x+1,y);if(!at(x+1,y))add(x+1,y,x+1,y+1);if(!at(x,y+1))add(x+1,y+1,x,y+1);if(!at(x-1,y))add(x,y+1,x,y)}
  const p=new Path2D;while(E.size){const st=E.keys().next().value,L=[];let c=st.split(',').map(Number),d=[0,0];for(let n=0;n<300;n++){const k=c+'',o=E.get(k);if(!o)break;let j=0;if(o.length>1&&(d[0]||d[1])){j=o.findIndex(q=>(q[0]-c[0])==-d[1]&&(q[1]-c[1])==d[0]);if(j<0)j=0}const q=o.splice(j,1)[0];if(!o.length)E.delete(k);const e=[q[0]-c[0],q[1]-c[1]];if(e[0]!=d[0]||e[1]!=d[1])L.push(c);d=e;c=q;if(c+''==st&&!(E.get(st)))break}
    const N=L.length;if(N>2&&(L[0][0]==L[N-1][0]&&L[0][0]==L[1][0]||L[0][1]==L[N-1][1]&&L[0][1]==L[1][1]))L.shift();const n=L.length;if(n<4)continue;const m=(a,b)=>[(a[0]+b[0])/2*s,(a[1]+b[1])/2*s],a=m(L[n-1],L[0]);p.moveTo(...a);for(let i=0;i<n;i++){const u=L[i],w=m(u,L[(i+1)%n]);p.arcTo(u[0]*s,u[1]*s,w[0],w[1],r);p.lineTo(...w)}p.closePath()}return p}
