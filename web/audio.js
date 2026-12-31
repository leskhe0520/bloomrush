// ───────── 소리: 유리와 종 소리를 그 자리에서 만든다 ─────────
import{cfg}from'./base.js';
let A=null,out,mus,nz,wet;
export function wake(){if(!A){try{try{if(navigator.audioSession)navigator.audioSession.type='ambient'}catch{}A=new(window.AudioContext||webkitAudioContext)}catch{return}const c=A.createDynamicsCompressor();c.threshold.value=-16;c.ratio.value=5;c.connect(A.destination);out=A.createGain();out.connect(c);mus=A.createGain();mus.connect(c);
    // 동굴의 울림
    const cv=A.createConvolver(),n=A.sampleRate*2.2|0,ir=A.createBuffer(2,n,A.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);let lp=0;for(let i=0;i<n;i++){const t=i/n;lp=lp*(.25+.6*t)+(Math.random()*2-1)*(.75-.6*t);d[i]=lp*(1-t)**3.4}}cv.buffer=ir;wet=A.createGain();wet.gain.value=.24;out.connect(wet);mus.connect(wet);wet.connect(cv);cv.connect(c);nz=A.createBuffer(1,A.sampleRate,A.sampleRate);const d=nz.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
  if(A.state!='running')A.resume().catch(()=>{});vol()}
export function vol(){if(!A)return;const on=cfg.snd!==false;out.gain.value=on?cfg.fx:0;mus.gain.setTargetAtTime((on?cfg.mu:0)*.42,A.currentTime,.2);if(cfg.mu>0&&!mt)music()}
document.addEventListener('visibilitychange',()=>{if(!A)return;document.hidden?A.suspend():A.resume().catch(()=>{})});
const ok=()=>A&&A.state=='running'&&cfg.fx>0&&cfg.snd!==false;
function tone(f,t,d,g,type='sine',f2,dst=out){const o=A.createOscillator(),v=A.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);v.gain.setValueAtTime(.0001,t);v.gain.exponentialRampToValueAtTime(g,t+.004);v.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(v);v.connect(dst);o.start(t);o.stop(t+d+.02)}
function noise(t,d,g,f,q=1,type='bandpass',f2,dst=out){const s=A.createBufferSource(),b=A.createBiquadFilter(),v=A.createGain();s.buffer=nz;b.type=type;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+d);b.Q.value=q;v.gain.setValueAtTime(g,t);v.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(b);b.connect(v);v.connect(dst);s.start(t,Math.random()*.8);s.stop(t+d+.02)}
const bell=(f,t,g=.3,d=.7,dst=out)=>{tone(f,t,d,g,'sine',0,dst);tone(f*2.76,t,d*.45,g*.32,'sine',0,dst);tone(f*5.4,t,d*.2,g*.16,'sine',0,dst)};
// 칼림바처럼 둥근 소리. 효과음의 바탕
const kal=(f,t,g=.3,d=.9,dst=out)=>{tone(f,t,d,g,'sine',0,dst);tone(f*2,t,d*.5,g*.20,'sine',0,dst);tone(f*3.01,t,d*.16,g*.10,'sine',0,dst);tone(f*.5,t,d*.35,g*.22,'sine',0,dst)};
// 꽃잎이 스치는 소리
const rustle=(t,d,g,f=2600)=>noise(t,d,g,f,.6,'bandpass',f*.55);
const SC=[0,2,4,7,9,12,14,16,19,21,24,26,28],hz=n=>523.25*2**(n/12);
let last={};const lim=(k,ms)=>{const n=performance.now();if(n-(last[k]||0)<ms)return false;last[k]=n;return true};
export function match(ch,n,sp=0){if(!ok())return;const t=A.currentTime,i=Math.min(ch-1+Math.min(sp,5),9);for(let k=0;k<Math.min(3,n-1);k++)kal(hz(SC[Math.min(12,i+k)]-5),t+k*.06,.27-.04*k);rustle(t,.16,.05)}
export function shatter(){if(!ok()||!lim('sh',45))return;rustle(A.currentTime,.13,.045,2200+Math.random()*1800)}
export function swap(){if(!ok())return;const t=A.currentTime;rustle(t,.12,.06,1500);tone(440,t,.09,.06,'sine',587)}
export function bad(){if(!ok())return;const t=A.currentTime;kal(294,t,.13,.2);kal(262,t+.09,.12,.25)}
export function land(v){if(!ok()||!lim('ld',38))return;tone(300+Math.random()*70,A.currentTime,.07,Math.max(.004,Math.min(.07,v*.0045)),'sine',210)}
export function make(s){if(!ok())return;const t=A.currentTime,b=s>3?[0,2,4,7,9,12,16]:s==3?[0,4,7,12]:[0,4,9];b.forEach((n,k)=>kal(hz(n),t+k*.06,.22,1.2));noise(t,.5,.03,3000,.8,'bandpass',7000)}
export function bolt(){if(!ok()||!lim('bo',60))return;const t=A.currentTime;for(let k=0;k<6;k++)kal(hz(SC[k+1]),t+k*.032,.12,.6);noise(t,.5,.11,700,.7,'bandpass',2600)}
export function boom(big){if(!ok()||!lim('bm',60))return;const t=A.currentTime,d=big?.8:.45;tone(130,t,d,.42,'sine',55);noise(t,d,.13,900,.5,'lowpass',200);[0,4,7,12].forEach((n,k)=>kal(hz(n-5),t+.03+k*.03,.14,big?1.6:1))}
export function prism(){if(!ok())return;const t=A.currentTime;for(let k=0;k<12;k++)kal(hz(SC[k]),t+k*.05,.13,.9);noise(t,.9,.035,1200,1.2,'bandpass',6000)}
export function zap(){if(!ok()||!lim('zp',45))return;zk=(zk+1)%10;kal(hz(SC[zk]+5),A.currentTime,.10,.4)}let zk=0;
export function nova(){if(!ok())return;boom(true);const t=A.currentTime;[0,4,7,9,12,16,19,24].forEach((n,k)=>kal(hz(n),t+k*.06,.2,2.2))}
export function ice(){if(!ok()||!lim('ic',40))return;const t=A.currentTime;noise(t,.12,.09,5200,2);bell(2093,t,.07,.3)}
export function rock(){if(!ok()||!lim('rk',50))return;const t=A.currentTime;noise(t,.16,.24,420,.8);tone(150,t,.14,.28,'sine',80)}
export function chain(){if(!ok()||!lim('cn',50))return;const t=A.currentTime;for(let k=0;k<3;k++){tone(520-k*60,t+k*.05,.08,.10,'triangle');rustle(t+k*.05,.07,.07,1800)}}
export function dark(){if(!ok())return;const t=A.currentTime;kal(196,t,.16,.5);kal(185,t+.12,.14,.6)}
export function relic(){if(!ok())return;const t=A.currentTime;[0,7,12,16,24].forEach((n,k)=>bell(hz(n),t+k*.08,.3,1.3))}
export function rush(){if(!ok())return;const t=A.currentTime;noise(t,.6,.09,600,.8,'bandpass',4500);[0,2,4,7,9,12,16,19].forEach((n,k)=>kal(hz(n),t+k*.055,.22,1.3))}
export function tick(n){if(!ok())return;kal(n<4?1046:784,A.currentTime,.14,.18)}
export function go(k){if(!ok())return;bell(k?587:1175,A.currentTime,.4,k?.4:1.1)}
export function star(i){if(!ok())return;const t=A.currentTime;[0,4,7].forEach((n,k)=>bell(hz(n+[0,5,9][i]),t+k*.05,.32,1.1))}
export function win(){if(!ok())return;const t=A.currentTime;[[0,0],[4,.11],[7,.22],[12,.33],[11,.5],[12,.62],[16,.74],[19,.86]].forEach(([n,d])=>{bell(hz(n),t+d,.34,1.2);tone(hz(n-12),t+d,.3,.10,'triangle')})}
export function reward(){if(!ok())return;const t=A.currentTime;[0,4,7,12].forEach((n,k)=>kal(hz(n),t+k*.075,.30,1));[16,19,24].forEach((n,k)=>bell(hz(n),t+.34+k*.05,.13,1.4));noise(t+.30,.7,.03,3200,.8,'bandpass',7500)}
// 광고가 떠 있는 동안 소리를 멈춘다
export const hush=q=>{if(A)q?A.suspend():A.resume().catch(()=>{})};
export function lose(){if(!ok())return;const t=A.currentTime;[7,5,3,0].forEach((n,k)=>bell(hz(n-12),t+k*.2,.32,1.1))}
export function tap(){if(!ok())return;const t=A.currentTime;kal(784,t,.09,.12)}
export function coin(){if(!ok()||!lim('co',50))return;const t=A.currentTime;bell(1568,t,.14,.3);bell(2093,t+.05,.14,.4)}
// ── 음악: 세계마다 화음과 가락이 다르고, 러쉬 때는 북이 붙는다. 그때그때 새로 짓는다 ──
const SONG=[{b:84,r:[0,-3,-7,-5],q:[0,4,7,11,14],o:220},{b:72,r:[0,-2,-5,-7],q:[0,7,9,14,16],o:246.9},{b:92,r:[0,1,-2,0],q:[0,3,7,8,12],o:196},{b:76,r:[0,5,-2,3],q:[0,3,7,10,14],o:207.7},{b:66,r:[0,-4,-9,-2],q:[0,3,7,14,15],o:185}];
let mt=0,nx=0,st=0,mel=3;export const mood={w:0,hot:false,play:false};
function music(){nx=A.currentTime+.1;mt=setInterval(()=>{if(A.state!='running'||cfg.mu<=0||cfg.snd===false){nx=Math.max(nx,A.currentTime+.1);return}if(nx<A.currentTime-1)nx=A.currentTime+.05;while(nx<A.currentTime+.35){const S=SONG[mood.w]||SONG[0],bpm=S.b*(mood.hot?1.14:mood.play?1.08:1),d=60/bpm/2,t=nx,k=st%16,bar=(st/16|0)%4,root=S.o*2**(S.r[bar]/12),n=x=>root*2**(x/12);
      if(k==0){for(const[i,x]of S.q.slice(0,4).entries()){const o=A.createOscillator(),v=A.createGain(),f=A.createBiquadFilter();o.type=i%2?'sine':'triangle';o.frequency.value=n(x)/(i?1:2);o.detune.value=i*5-7;f.type='lowpass';f.frequency.value=520+i*110;v.gain.setValueAtTime(.0001,t);v.gain.linearRampToValueAtTime(.055,t+d*5);v.gain.linearRampToValueAtTime(.0001,t+d*17);o.connect(f);f.connect(v);v.connect(mus);o.start(t);o.stop(t+d*17.1)}tone(n(-12)/1,t,d*7,.20,'sine',0,mus)}
      if(k==8)tone(n(-5),t,d*5,.13,'sine',0,mus);const den=mood.hot?1:mood.play?.72:.5;if(k%2==0?Math.random()<den+.2:Math.random()<den*.45){mel=Math.max(0,Math.min(9,mel+[-2,-1,-1,1,1,2,3][Math.random()*7|0]));if(k==0)mel=2;kal(n(S.q[mel%5]+12*(mel/5|0)+12),t,.075+(k%4==0?.03:0),1.1,mus)}
      if(mood.play&&k%4==0){tone(110,t,.16,mood.hot?.26:.14,'sine',60,mus)}if(mood.hot){if(k%2)noise(t,.035,.04,7000,1,'highpass',0,mus);if(k%8==4)noise(t,.10,.08,1900,.8,'bandpass',0,mus)}nx+=d;st++}},110)}
// 소리 단추: 어느 화면에서나 한 번에 끄고 켠다
export const toggle=()=>{cfg.snd=cfg.snd===false;wake();vol();return cfg.snd};
export const buzz=p=>{if(cfg.buzz)try{navigator.vibrate?.(p)}catch{}};
