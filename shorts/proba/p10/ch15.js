"use strict";
/* «Духless» v14 — первые 40 с по сценарию 10.2 (06.12; Андрей: «мусоровоз в начале хороший, рай улучшить, остальное хз»;
   «самое главное — сцены в 2.5D, как архив в v15 и Тверская»; тест 20 с на главе 01 — «да»).
   Сборка из того, что Андрей принял:
     0–12,5   мусоровоз и перемотка — v13 (duh10.js, стиль v13, сцены без его HUD и субтитров: window.D13);
     люди     — живые из главы 01 v3 (ch01 → ch01v2 → ch01v3): говорят, моргают, двигают бумаги; время сцены пересчитано под 10.2;
     места    — Тверская, клуб, «29», доход — v11/v13;
     «Рай»    — новый: тёмный генплан под наклоном (2.5D, «mode 7» полосами), светящиеся дороги, свет в домах, машины, цены, tilt-shift;
     переходы — ch14 (лист в камеру, веки, проезды со смазом, нырок в «0», нырок в виски) + нырок в макет, удар-наезд на склейке.
   HUD и субтитры — одни на весь ролик (стиль главы 01, без «2012»).
   Кадры: node render.mjs ch15 v13 <папка> shots t1,…   Ролик: N=1194 NW=4 node render.mjs ch15 v13 out.mp4 */

const VL15=window.D13.VL;
// [начало, конец, вид, имя, время сцены главы 01 на начале, скорость]   вид: v — сцена v13, c — живая глава 01, r — «Рай»
const S15=[[0,1.96,'v','pov'],[1.96,4.09,'v','truck'],[4.09,5.92,'v','ear'],[5.92,7.93,'v','call'],[7.93,10.49,'v','items'],[10.49,12.5,'v','rewind'],
  [12.5,16.42,'c','meet',.9,1],[16.42,17.61,'v','tower'],[17.61,18.98,'v','zeros'],[18.98,21.4,'c','boss',4.8,1],[21.4,23.82,'r','paradise'],
  [23.82,25.58,'c','doc',8.6,1],[25.58,26.92,'v','tverskaya'],[26.92,28.26,'c','misha',12.06,1],[28.26,29.6,'v','full'],[29.6,31.12,'v','hole'],
  [31.12,33.39,'c','vadim',16.8,1],[33.39,35.84,'c','transfer',19.4,.9],[35.84,37.18,'c','card',21.6,.9],[37.18,38.7,'c','pay',24.0,1],[38.7,39.8,'v','paint']];
const L15={meet:'БАНК «МЕГАПОЛИС» · 09:14',boss:'КАБИНЕТ ШЕФА · 19:05',doc:'КАБИНЕТ ШЕФА · 19:06',misha:'КЛУБ MISHA · VIP',vadim:'КЛУБ MISHA · VIP',
  transfer:'КЛУБ MISHA · VIP',card:'БАР VELVET · 01:20',pay:'ТВЕРСКАЯ · 03:47'};
const loc15=i=>{const S=S15[i];if(L15[S[3]])return L15[S[3]];const v=VL15.find(l=>Math.abs(l[0]-S[0])<.01);return v?v[2]:'';};
// переход в кадр i: [вид, …]
const T15={1:['cutz'],2:['cutz'],3:['cutz'],4:['cutz'],5:['cutz'],6:['lidsc'],7:['sheet'],8:['cutz'],9:['whip',1],10:['dive',[700,1640]],11:['sheet'],
  12:['lids'],13:['whip',-1],14:['whipv',1],15:['cut'],16:['zero'],17:['glass'],18:['whipv',1],19:['whip',1],20:['lidsc']};
const TW15={cutz:[0,.24],lids:[.4,.45],lidsc:[.4,0],sheet:[.32,.3],whip:[.17,.17],whipv:[.17,.17],dive:[.3,.3],zero:[.5,.35],glass:[.4,.25],cut:[0,0]};
const i15=t=>{let i=0;while(i+1<S15.length&&t>=S15[i+1][0])i++;return i;};

/* ---------- кадр сцены в буфер ---------- */
let B15=null;
function b15(k){if(!B15)B15=[0,1,2,3].map(()=>mk(W,H));const x=B15[k].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function s15(c,i,t,pre){const [t0,t1,kind,name,o0,rate]=S15[i];
  if(kind==='c')return c14shot(c,c14idx(name),o0+(t-t0)*(rate||1),pre);
  if(kind==='v'){let u=Math.max(0,Math.min(t-t0,t1-t0-.001));if(name==='rewind')u=Math.min(u,1.49);
    c.save();window.D13.shot(c,name,u,t1-t0,t);c.restore();c.setTransform(1,0,0,1,0,0);return null;}
  raiDraw(c,t-t0,t);return null;}

/* =====================================================================
   «РАЙ МИЛЛИОНЕРОВ» — 2.5D: генплан ночью под наклоном
   ===================================================================== */
let RAI=null;
const raiIn=(P,x,y)=>{let s=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])s=!s;}return s;};
function raiLine(P){const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return L;}
function raiAt(P,L,s){s=((s%L[L.length-1])+L[L.length-1])%L[L.length-1];let i=1;while(i<L.length-1&&L[i]<s)i++;const k=(s-L[i-1])/((L[i]-L[i-1])||1),a=P[i-1],b=P[i];
  return [lp(a[0],b[0],k),lp(a[1],b[1],k),Math.atan2(b[1]-a[1],b[0]-a[0])];}
function raiBuild(){if(RAI)return RAI;const N=2048,cv=mk(N,N),x=cv.getContext('2d'),r=rng(77);
  // земля: тёмная, пятна рельефа
  x.fillStyle='#090e14';x.fillRect(0,0,N,N);
  for(let i=0;i<70;i++){const px=r()*N,py=r()*N,rr=120+r()*320;x.fillStyle=RG(x,px,py,0,rr,[[0,'rgba(22,34,44,.35)'],[1,'rgba(22,34,44,0)']]);x.fillRect(px-rr,py-rr,2*rr,2*rr);}
  // озеро — неровное, не круг
  const LC=[1190,860],lake=[];for(let i=0;i<96;i++){const a=i/96*TAU,k=1+.17*Math.sin(3*a+1)+.11*Math.sin(5*a+2.4)+.05*Math.sin(11*a);lake.push([LC[0]+Math.cos(a)*300*k,LC[1]+Math.sin(a)*205*k]);}
  // дорога вокруг озера — дальше от берега на юге (там участки и парк), не кольцом-мишенью
  const loop=lake.map(([px,py],i)=>{const a=i/96*TAU,dx=px-LC[0],dy=py-LC[1],l=Math.hypot(dx,dy),off=175+70*Math.max(0,Math.sin(a))+35*Math.sin(2*a+.7);return [px+dx/l*off,py+dy/l*off];});
  loop.push(loop[0]);
  const blv=[];for(let i=0;i<=40;i++){const k=i/40;blv.push([lp(990,1170,k)+140*Math.sin(k*Math.PI*.9),lp(2060,1500,k)]);}   // бульвар от въезда
  const west=[];for(let i=0;i<=50;i++){const k=i/50;west.push([380+170*Math.sin(k*Math.PI*1.4+.3),lp(1980,180,k)]);}
  const link=[];for(let i=0;i<=20;i++){const k=i/20;link.push([lp(west[22][0],loop[50][0],k),lp(west[22][1],loop[50][1],k)+60*Math.sin(k*Math.PI)]);}
  const culs=[];for(const ix of [6,15,24,33,58,67,76,86]){const p=loop[ix],q=loop[ix+1],dx=p[0]-LC[0],dy=p[1]-LC[1],l=Math.hypot(dx,dy),len=170+r()*90,bend=(r()-.5)*.6;
    const P=[];for(let j=0;j<=12;j++){const k=j/12,a=Math.atan2(dy,dx)+bend*k;P.push([p[0]+Math.cos(a)*len*k,p[1]+Math.sin(a)*len*k]);}culs.push(P);}
  const roads=[loop,blv,west,link,...culs];
  // лес по краю посёлка и пятнами
  for(let i=0;i<5200;i++){const px=r()*N,py=r()*N,dc=Math.hypot(px-1150,py-1000);if(dc<720+120*Math.sin(Math.atan2(py-1000,px-1150)*3)&&r()>.08)continue;if(raiIn(lake,px,py))continue;
    const rr=5+r()*9;x.fillStyle=r()>.5?'#0e1c17':'#10211a';x.beginPath();x.arc(px,py,rr,0,TAU);x.fill();x.fillStyle='rgba(60,110,80,.12)';x.beginPath();x.arc(px-rr*.3,py-rr*.3,rr*.5,0,TAU);x.fill();}
  // парк у озера
  x.fillStyle='rgba(18,40,30,.55)';x.beginPath();lake.forEach(([px,py],i)=>{const dx=px-LC[0],dy=py-LC[1],l=Math.hypot(dx,dy),q=[px+dx/l*60,py+dy/l*60];i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]);});x.closePath();x.fill();
  // вода
  x.beginPath();lake.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=RG(x,LC[0],LC[1],20,360,[[0,'#0c2a36'],[1,'#081a24']]);x.fill();
  x.save();x.shadowColor='#3fd8e8';x.shadowBlur=14;x.strokeStyle='rgba(80,220,235,.75)';x.lineWidth=3;x.stroke();x.restore();
  for(const off of [-22,-48]){x.beginPath();lake.forEach(([px,py],i)=>{const dx=px-LC[0],dy=py-LC[1],l=Math.hypot(dx,dy),q=[px+dx/l*off,py+dy/l*off];i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]);});x.closePath();x.strokeStyle='rgba(80,220,235,.16)';x.lineWidth=1.5;x.stroke();}
  // дороги: тёмное полотно, тонкая светящаяся ось, фонари
  const lamps=[];
  for(const P of roads){x.lineJoin='round';x.lineCap='round';x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.strokeStyle='#131a23';x.lineWidth=30;x.stroke();x.strokeStyle='#26354a';x.lineWidth=31.5;x.globalCompositeOperation='destination-over';x.stroke();x.globalCompositeOperation='source-over';
    x.save();x.shadowColor='#ffb34d';x.shadowBlur=10;x.strokeStyle='rgba(255,182,80,.9)';x.lineWidth=3;x.stroke();x.restore();
    const L=raiLine(P);for(let s=30;s<L[L.length-1];s+=70){const [px,py,a]=raiAt(P,L,s),sd=(Math.round(s/70)%2?1:-1)*20;lamps.push([px-Math.sin(a)*sd,py+Math.cos(a)*sd]);}}
  for(const P of culs){const e=P[P.length-1];x.fillStyle='#131a23';x.beginPath();x.arc(e[0],e[1],34,0,TAU);x.fill();x.strokeStyle='rgba(255,182,80,.7)';x.lineWidth=2.5;x.beginPath();x.arc(e[0],e[1],16,0,TAU);x.stroke();}
  for(const [px,py] of lamps){x.fillStyle=RG(x,px,py,0,14,[[0,'rgba(255,214,140,.55)'],[1,'rgba(255,214,140,0)']]);x.fillRect(px-14,py-14,28,28);x.fillStyle='#ffe2a8';x.beginPath();x.arc(px,py,2.6,0,TAU);x.fill();}
  // участки и дома вдоль дорог
  const plots=[],near=(px,py,m)=>roads.some(P=>P.some(q=>Math.hypot(q[0]-px,q[1]-py)<m));
  for(const P of [loop,...culs,blv]){const L=raiLine(P);for(let s=50;s<L[L.length-1]-20;s+=118){const [px,py,a]=raiAt(P,L,s);
    for(const sd of [-1,1]){const cx=px-Math.sin(a)*sd*92,cy=py+Math.cos(a)*sd*92;
      if(raiIn(lake,cx,cy)||lake.some(q=>Math.hypot(q[0]-cx,q[1]-cy)<95))continue;if(plots.some(p=>Math.hypot(p.x-cx,p.y-cy)<112))continue;if(near(cx,cy,58))continue;
      plots.push({x:cx,y:cy,a:a+(sd>0?0:Math.PI),v:r(),on:.1+r()*1.7});}}}
  for(const p of plots){x.save();x.translate(p.x,p.y);x.rotate(p.a);
    x.fillStyle='rgba(16,30,24,.9)';x.fillRect(-48,-58,96,116);x.strokeStyle='rgba(70,100,130,.55)';x.lineWidth=1.5;x.strokeRect(-48,-58,96,116);
    for(let k=0;k<6;k++){x.fillStyle='#10231b';x.beginPath();x.arc(-40+((k*37)%80),48-((k*23)%20),6,0,TAU);x.fill();}
    const hw=p.v>.5?52:44,hh=p.v>.5?34:40;x.fillStyle='#1a2533';x.fillRect(-hw/2,-30,hw,hh);x.fillRect(p.v>.5?hw/2-18:-hw/2,-30+hh-4,18,22);
    x.strokeStyle='#6f8fb0';x.lineWidth=2;x.strokeRect(-hw/2,-30,hw,hh);x.strokeStyle='rgba(111,143,176,.5)';x.lineWidth=1.2;x.beginPath();x.moveTo(-hw/2,-30+hh/2);x.lineTo(hw/2,-30+hh/2);x.stroke();
    x.save();x.shadowColor='#3fe0f0';x.shadowBlur=8;x.fillStyle='#147b8a';x.fillRect(-14,20,28,13);x.restore();x.strokeStyle='rgba(120,240,250,.8)';x.lineWidth=1.2;x.strokeRect(-14,20,28,13);
    x.restore();}
  // въезд: арка
  x.strokeStyle='rgba(255,210,140,.8)';x.lineWidth=4;x.beginPath();x.arc(990,1990,46,Math.PI,0);x.stroke();
  RAI={cv,N,lake,LC,loop,roads,plots,cars:[[loop,0,90],[loop,700,-80],[loop,1500,110],[blv,0,120],[blv,400,95],[west,200,140],[west,900,-120],[link,0,70]].map(([P,o,v])=>({P,L:raiLine(P),o,v}))};
  return RAI;}
// камера: k 0…1 — из макета (низко, почти сверху) — вверх и с наклоном над всем посёлком
function raiCam(k){const e=1-Math.pow(1-k,3),th=lp(1.38,.6,e),h=lp(150,860,e),yaw=lp(-Math.PI/2+.3,-Math.PI/2-.16,e);
  const tg=[lp(1060,1170,e),lp(1360,1030,e)],F=[Math.cos(yaw),Math.sin(yaw)],R=[-F[1],F[0]],d=h/Math.tan(th);
  return {th,h,F,R,C:[tg[0]-F[0]*d,tg[1]-F[1]*d],f:1000,cy:960};}
function raiP(m,X,Y){const rx=X-m.C[0],ry=Y-m.C[1],d=rx*m.F[0]+ry*m.F[1],u=rx*m.R[0]+ry*m.R[1],s=Math.sin(m.th),co=Math.cos(m.th),z=d*co+m.h*s;
  if(z<8)return null;return [540+m.f*u/z,m.cy+m.f*(m.h*co-d*s)/z,m.f/z];}
let RB=null;
function raiDraw(c,u,T){const R=raiBuild(),k=Math.min(1,u/2.3),m=raiCam(k);if(!RB)RB=[mk(W,H),mk(W,H)];
  const g=RB[0].getContext('2d');reset(g);const s=Math.sin(m.th),co=Math.cos(m.th),yh=m.cy-m.f*s/co;
  // небо и далёкий город на горизонте
  g.fillStyle=LG(g,0,yh-700,0,yh+40,[[0,'#04060a'],[.75,'#0b1522'],[1,'#1a2a3a']]);g.fillRect(0,0,W,H);
  if(yh>0){const r=rng(5);for(let i=0;i<260;i++){const xx=r()*W,yy=yh-2-Math.pow(r(),3)*26;g.fillStyle=`rgba(255,${190+r()*50|0},130,${.35+r()*.5})`;g.fillRect(xx,yy,2,2);}}
  g.fillStyle='#090e14';g.fillRect(0,Math.max(0,yh),W,H);
  // земля — полосами (mode 7)
  const ST=3;for(let y=Math.max(0,Math.ceil(yh)+1);y<H;y+=ST){const y0=y+ST/2,q=(y0-m.cy)/m.f,den=s+q*co;if(den<=1e-4)continue;
    const d=m.h*(co-q*s)/den,z=d*co+m.h*s,a=m.f/z,kk=-m.f*m.h/(z*z),P0=[m.C[0]+m.F[0]*d,m.C[1]+m.F[1]*d];
    const A=a*m.R[0],Cc=a*m.R[1],B=kk*m.F[0],D=kk*m.F[1];
    g.save();g.beginPath();g.rect(0,y,W,ST+.6);g.clip();g.setTransform(A,B,Cc,D,540-(A*P0[0]+Cc*P0[1]),y0-(B*P0[0]+D*P0[1]));g.drawImage(R.cv,0,0);g.restore();}
  // живое: свет в домах зажигается, машины едут, вода бликует
  g.save();g.globalCompositeOperation='lighter';
  for(const p of R.plots){if(u<p.on-.25)continue;const q=raiP(m,p.x,p.y);if(!q||q[1]<yh||q[1]>H+60||q[0]<-80||q[0]>W+80)continue;const a=c1cl((u-p.on+.25)/.25)*(.75+.25*Math.sin(T*3+p.v*9));
    const r1=40*q[2];g.fillStyle=RG(g,q[0],q[1],0,r1*1.6,[[0,`rgba(255,196,120,${.42*a})`],[1,'rgba(255,196,120,0)']]);g.fillRect(q[0]-r1*1.6,q[1]-r1*1.6,r1*3.2,r1*3.2);
    g.fillStyle=`rgba(255,226,170,${.85*a})`;g.fillRect(q[0]-6*q[2],q[1]-9*q[2],12*q[2],5*q[2]);}
  for(const cr of R.cars){const sp=cr.o+T*cr.v;for(const dd of [0,9]){const [px,py,an]=raiAt(cr.P,cr.L,sp+dd*Math.sign(cr.v));const q=raiP(m,px-Math.sin(an)*6,py+Math.cos(an)*6);if(!q||q[1]<yh)continue;
      const rr=Math.max(2,10*q[2]);g.fillStyle=RG(g,q[0],q[1],0,rr*2.2,[[0,dd?'rgba(255,70,60,.8)':'rgba(255,250,235,.95)'],[1,'rgba(255,250,235,0)']]);g.fillRect(q[0]-rr*2.2,q[1]-rr*2.2,rr*4.4,rr*4.4);}}
  {const r=rng(31);for(let i=0;i<26;i++){const a=r()*TAU,rr=r()*.8,px=R.LC[0]+Math.cos(a)*260*rr,py=R.LC[1]+Math.sin(a)*180*rr,q=raiP(m,px,py);if(!q||q[1]<yh)continue;
    const al=Math.max(0,Math.sin(T*1.7+i*2.3))**3*.5;if(al<.02)continue;g.strokeStyle=`rgba(150,240,255,${al})`;g.lineWidth=Math.max(1,2*q[2]);g.beginPath();g.moveTo(q[0]-26*q[2],q[1]);g.lineTo(q[0]+26*q[2],q[1]);g.stroke();}}
  g.restore();
  // дымка к горизонту
  if(yh>-200){g.fillStyle=LG(g,0,yh,0,yh+520,[[0,'rgba(26,40,56,.92)'],[1,'rgba(26,40,56,0)']]);g.fillRect(0,Math.max(0,yh),W,520);}
  // tilt-shift: верх и низ кадра размыты, резко — середина
  const g2=RB[1].getContext('2d');reset(g2);g2.clearRect(0,0,W,H);g2.filter='blur(10px)';g2.drawImage(RB[0],0,0);g2.filter='none';
  g2.globalCompositeOperation='destination-in';g2.fillStyle=LG(g2,0,0,0,H,[[0,'rgba(0,0,0,1)'],[.3,'rgba(0,0,0,1)'],[.42,'rgba(0,0,0,0)'],[.64,'rgba(0,0,0,0)'],[.82,'rgba(0,0,0,1)'],[1,'rgba(0,0,0,1)']]);g2.fillRect(0,0,W,H);g2.globalCompositeOperation='source-over';
  c.save();reset(c);c.drawImage(RB[0],0,0);c.drawImage(RB[1],0,0);
  // цены над участками — по одной, как бирки
  const tg=[1170,1030],pick=R.plots.map(p=>({p,d:Math.hypot(p.x-tg[0],p.y-tg[1])})).sort((a,b)=>a.d-b.d).slice(0,9).filter((_,j)=>j%2===0).map(o=>o.p);
  const PR=['€ 3,8 МЛН','€ 4,2 МЛН','€ 5,1 МЛН','€ 2,9 МЛН','€ 6,4 МЛН'];
  pick.forEach((p,j)=>{const ap=.75+j*.24;if(u<ap)return;const q=raiP(m,p.x,p.y);if(!q||q[1]<300||q[1]>1290||q[0]<90||q[0]>990)return;const kk=c1out(c1cl((u-ap)/.22));
    const y1=q[1]-110*kk;c.strokeStyle='rgba(255,210,140,.8)';c.lineWidth=2;c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(q[0],y1+26);c.stroke();c.fillStyle='#ffd28a';c.beginPath();c.arc(q[0],q[1],5,0,TAU);c.fill();
    c.save();c.translate(q[0],y1);c.scale(.6+.4*kk,.6+.4*kk);c.font='800 30px Man';const w=c.measureText(PR[j]).width+36;
    c.fillStyle='rgba(8,12,18,.9)';c.beginPath();c.roundRect(-w/2,-26,w,52,26);c.fill();c.strokeStyle='#ffc76a';c.lineWidth=2.5;c.stroke();
    txt(c,PR[j],0,1,{font:'800 30px Man',fill:'#ffffff'});c.restore();});
  c.restore();}

/* =====================================================================
   переходы
   ===================================================================== */
function tr15(c,t,i,tc,T){const A=i-1,B=i,[kind,arg]=T,w=TW15[kind],pre=t<tc;
  if(kind==='cutz'){const k=c1cl((t-tc)/w[1]),z=1+.07*Math.pow(1-k,2),x=b15(0);s15(x,B,t);const sh=8*(1-k)*Math.sin(t*90);
    c.save();c.translate(540+sh,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();return;}
  if(kind==='lids'||kind==='lidsc'){if(pre){const op=1-Math.pow(c1cl((t-(tc-w[0]))/w[0]),1.6),x=b15(0);s15(x,A,t);c.drawImage(x.canvas,0,0);c3lids(c,op);return;}
    const k=c1cl((t-tc-.05)/.45),x=b15(1);s15(x,B,t);const bl=14*(1-k);if(bl>.3){c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.filter='none';}else c.drawImage(x.canvas,0,0);c3lids(c,c1out(k));return;}
  if(kind==='sheet'){if(pre){const k=c1cl((t-(tc-w[0]))/w[0]),x=b15(0);G14.sheet=null;s15(x,A,t);c.drawImage(x.canvas,0,0);c.fillStyle=`rgba(0,0,0,${.35*k*k})`;c.fillRect(0,0,W,H);
      const Q0=(S15[A][3]==='meet'&&G14.sheet)||[[420,2020],[660,2020],[640,1900],[440,1900]];for(let j=3;j>=0;j--){const kj=Math.pow(c1cl(k-j*.045),2.2);c14paper(c,c14lerpQ(Q0,C14QF,kj),j?.22:1);}return;}
    const k=c1cl((t-tc)/w[1]),x=b15(1);s15(x,B,t);c.drawImage(x.canvas,0,0);
    for(let j=3;j>=0;j--){const kj=eio(c1cl(k-j*.05)),dy=-2600*kj,rr=-.18*kj,Q=C14QF.map(p=>{const xx=p[0]-540,yy=p[1]-930,cr=Math.cos(rr),sr=Math.sin(rr);return [540+xx*cr-yy*sr,930+xx*sr+yy*cr+dy];});c14paper(c,Q,j?.22:1);}return;}
  if(kind==='whip'||kind==='whipv'){const d=.17,p=c1cl((t-(tc-d))/(2*d)),dir=arg||1,vert=kind==='whipv',D=vert?H:W;
    const sp=p<.8?eio(p/.8)*1.035:1.035-.035*c1out((p-.8)/.2),s=D*sp,v=D*(eio(c1cl(p+.02))-eio(c1cl(p-.02)))/.04/(2*d);
    const a=b15(0),b=b15(1);s15(a,A,t);s15(b,B,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(320,v/30*.55),n=L>6?11:1;
    for(let j=0;j<n;j++){const o=-dir*s+dir*(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(a.canvas,0,o);c.drawImage(b.canvas,0,o+dir*H);}else{c.drawImage(a.canvas,o,0);c.drawImage(b.canvas,o+dir*W,0);}}
    c.globalAlpha=1;return;}
  if(kind==='dive'){if(pre){const k=c1cl((t-(tc-w[0]))/w[0]),p=arg,z=1+5*Math.pow(k,2.2),cx=lp(p[0],540,k*k),cy=lp(p[1],960,k*k),x=b15(0);
      s15(x,A,t,new DOMMatrix().translate(cx,cy).scale(z,z).translate(-p[0],-p[1]));c.drawImage(x.canvas,0,0);
      if(k>.15){c.save();c.globalAlpha=.28;for(const zz of [1.06,1.13]){c.save();c.translate(540,960);c.scale(zz,zz);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}c.restore();}return;}
    const k=c1cl((t-tc)/w[1]),x=b15(1);s15(x,B,t);const z=1+.3*Math.pow(1-k,2);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();
    if(k<.6){c.save();c.globalAlpha=.25*(1-k/.6);c.translate(540,960);c.scale(z*1.08,z*1.08);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}return;}
  if(kind==='zero'){if(pre){const k=c1cl((t-(tc-w[0]))/w[0]),Z=z15(),z=Math.exp(Math.log(240)*Math.pow(k,2.1)),P={x:540-Z.w/2*Z.sc+Z.x*Z.sc,y:900};
      const cx=lp(P.x,540,c1io(k)),cy=lp(P.y,960,c1io(k)),bg=b15(2);g1club(bg,t,{neon:0});bg.setTransform(1,0,0,1,0,0);bg.fillStyle='rgba(4,5,8,.7)';bg.fillRect(0,0,W,H);
      const zb=Math.min(z,6);c.save();c.translate(cx,cy);c.scale(zb,zb);c.translate(-P.x,-P.y);c.drawImage(bg.canvas,0,0);c.restore();
      c.save();c.translate(cx,cy);c.scale(z,z);c.translate(-P.x,-P.y);g1num(c,'−600 000 $',900,{k:1,s:124,col:'#ff3b3b',max:900});c.restore();
      const x=b15(1);s15(x,B,tc+.02);c.save();c.beginPath();c.ellipse(cx,cy,Z.rx*Z.sc*z,Z.ry*Z.sc*z,0,0,TAU);c.clip();const bz=1.6-.45*k;c.translate(cx,cy);c.scale(bz,bz);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();return;}
    const k=c1cl((t-tc)/w[1]),x=b15(1);s15(x,B,t);const z=1.15-.15*c1out(k);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();return;}
  if(kind==='glass'){if(pre){const k=c1cl((t-(tc-w[0]))/w[0]),x0=b15(0);G14.glass=null;s15(x0,A,t);const g=G14.glass||[700,1100,40];
      const z=Math.exp(Math.log(28)*Math.pow(k,2)),cx=lp(g[0],540,c1io(k)),cy=lp(g[1],960,c1io(k)),x=b15(1);s15(x,A,t,new DOMMatrix().translate(cx,cy).scale(z,z).translate(-g[0],-g[1]));
      c.drawImage(x.canvas,0,0);const a=c1cl((k-.4)/.6);if(a>0){c.fillStyle=`rgba(176,122,52,${.9*a})`;c.fillRect(0,0,W,H);}return;}
    const k=c1cl((t-tc)/w[1]),x=b15(1);s15(x,B,t);const z=1.18-.18*c1out(k);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();
    c.fillStyle=`rgba(176,122,52,${.9*(1-c1out(k))})`;c.fillRect(0,0,W,H);return;}
  const x=b15(0);s15(x,pre?A:B,t);c.drawImage(x.canvas,0,0);}
let Z15=null;
function z15(){if(Z15)return Z15;const x=mk(10,10).getContext('2d');font(x,{f:'T',w:900,s:124});x.letterSpacing='0px';const s='−600 000 $',w=x.measureText(s).width,pre=x.measureText(s.slice(0,6)).width,z=x.measureText('0').width;
  x.textBaseline='middle';const m=x.measureText('0');Z15={w,x:pre+z/2,sc:Math.min(1,900/w),rx:z*.17,ry:(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)*.27};return Z15;}

/* =====================================================================
   субтитры по словам 10.2 (вид главы 01) и HUD
   ===================================================================== */
const W15=[],SUB15=[];
{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюя]/gi)||[]).length)+.6;
  VL15.forEach((l,li)=>{const ph=l[3];if(!ph||li+1>=VL15.length)return;const a=l[0]+.08,b=VL15[li+1][0]-.12,ws=ph.split(/\s+/).filter(w=>/[А-Яа-яЁё0-9]/.test(w)),T=ws.reduce((x,w)=>x+syl(w),0);
    let acc=0;ws.forEach(w=>{const wa=a+(b-a)*acc/T;acc+=syl(w);W15.push({a:wa,b:a+(b-a)*acc/T,w:w.replace(/\*/g,''),key:/\*/.test(w),li});});});
  const STOP=/^(и|а|в|во|на|по|за|с|со|к|ко|у|о|об|от|до|из|не|ни|что|как|перед|под|над|при|для|без|же|то|ты|вы|все|всё|его|её|их|твои|твою|твой|тебе|тебя|ведь|ещё)$/i;let cur=[];
  const fl=()=>{if(cur.length){SUB15.push({ids:cur.slice(),a:W15[cur[0]].a,b:W15[cur[cur.length-1]].b});cur=[];}};
  W15.forEach((w,i)=>{if(cur.length&&W15[cur[0]].li!==w.li)fl();cur.push(i);const clean=w.w.replace(/[«»"]/g,''),len=cur.map(j=>W15[j].w).join(' ').length,end=/[.,:—–!…]$/.test(clean);
    if(end||((cur.length>=3||len>14)&&!STOP.test(clean.replace(/[^А-Яа-яЁё-]/g,''))))fl();});fl();}
function sub15(c,t,y0){const S=SUB15.filter(s=>t>=s.a-.02&&t<s.b+.22).pop();if(!S)return;const lt=t-S.a,sc=1+.06*Math.exp(-lt*20);
  const words=S.ids.map(i=>({i,s:W15[i].w.replace(/[«»"]/g,'').replace(/[:,;.—!…]+$/,'').toUpperCase()}));c.save();c.font='900 84px Mont';
  const sp=22,lines=[];let line=[],lw=0;for(const w of words){const ww=c.measureText(w.s).width;if(line.length&&lw+sp+ww>920){lines.push([line,lw]);line=[];lw=0;}line.push(Object.assign(w,{ww}));lw+=(line.length>1?sp:0)+ww;}lines.push([line,lw]);
  c.translate(540,y0-(lines.length-1)*48);c.scale(sc,sc);
  lines.forEach(([L,w],li)=>{let x=-w/2;for(const o of L){const on=t>=W15[o.i].a-.02;txt(c,o.s,x+o.ww/2,li*96,{font:'900 84px Mont',fill:on?(W15[o.i].key?'#ffd23f':'#ffffff'):'rgba(205,210,218,.7)',sw:14,stroke:'rgba(6,8,12,.95)'});x+=o.ww+sp;}});c.restore();}
const SUBY15={pov:1450,truck:1450,ear:1500,call:1500,items:1500,rewind:1450,tower:1500,zeros:1520,tverskaya:1450,full:1450,hole:1500,paradise:1400};
function hud15(c,t,loc){c.save();c.fillStyle=LG(c,0,0,0,220,[[0,'rgba(4,6,10,.55)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,220);c.fillStyle=LG(c,0,1700,0,H,[[0,'rgba(4,6,10,0)'],[1,'rgba(4,6,10,.6)']]);c.fillRect(0,1700,W,220);
  if(loc){c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();txt(c,loc,82,93,{font:'700 30px Man',fill:'rgba(255,255,255,.92)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});}
  const y=1810,x0=60,x1=1020,k=c1cl(t/39.8);c.fillStyle='rgba(255,255,255,.18)';c.fillRect(x0,y,x1-x0,3);c.fillStyle='#ffd23f';c.fillRect(x0,y,(x1-x0)*.25*k,3);
  for(let i=0;i<=4;i++){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(x0+(x1-x0)*i/4-1,y-6,2,15);}
  txt(c,'01 / 04 · ВСЕ ХОТЯТ',x0,y-30,{font:'700 24px Man',fill:'rgba(255,255,255,.8)',align:'left',ls:3});c.restore();}

/* ---------- кадр ---------- */
CLIP.draw=(c,t)=>{const i=i15(t),S=S15[i],nx=S15[i+1],TA=T15[i],TB=nx&&T15[i+1];reset(c);
  if(TB&&t>nx[0]-TW15[TB[0]][0])tr15(c,t,i+1,nx[0],TB);
  else if(TA&&t<S[0]+TW15[TA[0]][1])tr15(c,t,i,S[0],TA);
  else{const x=b15(0);s15(x,i,t);c.drawImage(x.canvas,0,0);}
  reset(c);
  if(S[2]==='c')fin10(c,t,{...C1FIN[C1FK[S[3]]],gr:.03});else{vignette(c,.42);grain(c,Math.floor(t*30),.035);}
  reset(c);if(S[3]!=='paint')hud15(c,t,loc15(i));if(t>12.35&&t<13.85)c1card(c,t-12.35);
  if(S[3]!=='paint')sub15(c,t,SUBY15[S[3]]||1400);};
