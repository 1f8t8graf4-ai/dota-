"use strict";
/* «Духless», тест 20 с (06.12; Андрей: «v13 — слайдшоу; в главе 01 люди живые, говорят, кадры норм — переходы как у Боба, режиссура»).
   База — глава 01 v3 (ch01.js → ch01v2.js → ch01v3.js: люди анфас говорят, моргают, двигают бумаги; VIP; HUD; сабы).
   Поверх неё — только переходы и режиссура, без «вспышек» и сухих склеек:
     4.8  переговорная → шеф: средний лист со стола летит в камеру, закрывает кадр и улетает вверх — под ним шеф;
     8.6  шеф → договор: нырок в договор (как было);
     10.4 договор → Миша: на «не глядя» веки закрываются, открываются уже в клубе (картинка из размытия);
     14.0 Миша → касса: быстрый проезд вниз со смазом и пружиной;
     16.8 касса → Вадим: камера ныряет в «0» из «−600 000 $», внутри нуля — VIP;
     19.3 конец: Вадим поднимает стакан — камера ныряет в виски.
   Режиссура: резкий наезд на лицо на ключевых словах (ХОТЯТ, ПОДПИСЬ, РАЙ, ДЕНЬГИ, МЕСЯЦ, ДЫРА, ВАДИМ, ТОГО ЖЕ), толчок в долю,
   тряска на ударах — из v2/v3. «2012» в HUD убран (правило Андрея).
   Кадры: node render.mjs ch14 vip <папка> shots 4.7,4.9,…   Ролик: N=600 NW=4 node render.mjs ch14 vip out.mp4 */

const C14END=20;
const G14={cur:null,sheet:null,glass:null};

/* ---------- запоминаем, где на экране средний лист и стакан Вадима ---------- */
{const f=c1sheet;c1sheet=function(c,cam,cx,cz,y,w,h,ang,lit){f(c,cam,cx,cz,y,w,h,ang,lit);
  if(G14.cur!=='meet'||cx!==0)return;const ca=Math.cos(ang),sa=Math.sin(ang),pt=(u,v)=>cam.P(cx+u*ca-v*sa,y,cz+u*sa+v*ca),M=c.getTransform();
  G14.sheet=[pt(-w/2,-h/2),pt(w/2,-h/2),pt(w/2,h/2),pt(-w/2,h/2)].map(p=>{const q=M.transformPoint(new DOMPoint(p[0],p[1]));return [q.x,q.y];});};}
{const f=c2vadimGlass;c2vadimGlass=function(c,S,P,VA){f(c,S,P,VA);const L=P.lift||0,lx=3.5*L,ly=-15*L,vs=VA[3],gs=1+.28*L,M=c.getTransform();
  const q=M.transformPoint(new DOMPoint(VA[0]+(-1.8+lx)*vs,VA[1]+(P.ty+12.4+ly)*vs-4.3*vs*gs));G14.glass=[q.x,q.y,3.8*vs*gs*Math.hypot(M.a,M.b)];};}

/* ---------- режиссура: резкий наезд на лицо на ключевом слове; наезды копятся внутри кадра ---------- */
// [время слова, кадр, x, y лица на экране, сила]
const C14PUNCH=[[4.43,'meet',512,790,.10],[5.59,'boss',540,800,.09],
  [11.70,'misha',300,920,.10],[13.64,'misha',300,980,.06],[14.86,'till',540,1050,.08],[15.49,'till',540,360,.05],
  [17.39,'vadim',640,740,.09],[18.13,'vadim',640,760,.06]];
{const base=c2M;c2M=function(name,t,u){const M=base(name,t,u);let z=1,fx=540,fy=960,w=0;
  for(const [tp,nm,x,y,a] of C14PUNCH){if(nm!==name||t<tp-.04)continue;const k=c1out(c1cl((t-tp+.04)/.16));z*=1+a*k;fx=lp(fx,x,k);fy=lp(fy,y,k);}
  if(z===1)return M;return new DOMMatrix().translate(fx,fy).scale(z,z).translate(-fx,-fy).multiply(M);};}

/* ---------- HUD без «2012» ---------- */
c1hud=function(c,t,loc){c.save();c.fillStyle=LG(c,0,0,0,220,[[0,'rgba(4,6,10,.55)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,220);c.fillStyle=LG(c,0,1700,0,H,[[0,'rgba(4,6,10,0)'],[1,'rgba(4,6,10,.6)']]);c.fillRect(0,1700,W,220);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();
  txt(c,loc,82,93,{font:'700 30px Man',fill:'rgba(255,255,255,.92)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});
  const y=1810,x0=60,x1=1020,k=c1cl(t/C1DUR);c.fillStyle='rgba(255,255,255,.18)';c.fillRect(x0,y,x1-x0,3);c.fillStyle='#ffd23f';c.fillRect(x0,y,(x1-x0)*.25*k,3);
  for(let i=0;i<=4;i++){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(x0+(x1-x0)*i/4-1,y-6,2,15);}
  txt(c,'01 / 04 · ВСЕ ХОТЯТ',x0,y-30,{font:'700 24px Man',fill:'rgba(255,255,255,.8)',align:'left',ls:3});c.restore();};

/* ---------- кадр в буфер; pre — матрица поверх (зум внутри сцены — вектором, без «мыла») ---------- */
let C14B=null;
function c14buf(i){if(!C14B)C14B=[mk(W,H),mk(W,H),mk(W,H)];const x=C14B[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function c14shot(c,i,t,pre){G14.cur=C1SH[i][2];if(pre)c.setTransform(pre);const M=c2shot(c,i,t);c.setTransform(1,0,0,1,0,0);return M;}
const c14idx=n=>C1SH.findIndex(s=>s[2]===n);

/* ---------- 4.8: лист со стола летит в камеру и улетает вверх ---------- */
const C14QF=(()=>{const cx=540,cy=930,w=1560,h=2180,r=-.07,c=Math.cos(r),s=Math.sin(r),P=(u,v)=>[cx+u*c-v*s,cy+u*s+v*c];
  return [P(-w/2,h/2),P(w/2,h/2),P(w/2,-h/2),P(-w/2,-h/2)];})();   // низ-лево, низ-право, верх-право, верх-лево
function c14paper(c,Q,a){const [BL,BR,TR,TL]=Q;c.save();c.globalAlpha=a??1;
  c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=40;c.shadowOffsetY=24;c.beginPath();Q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle='#eef0ec';c.fill();c.restore();
  c.beginPath();Q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.save();c.clip();
  // содержимое — в системе листа 1000×1414: верх-лево → (0,0)
  c.transform((TR[0]-TL[0])/1000,(TR[1]-TL[1])/1000,(BL[0]-TL[0])/1414,(BL[1]-TL[1])/1414,TL[0],TL[1]);
  c.fillStyle=LG(c,0,0,1000,1414,[[0,'rgba(255,255,255,.5)'],[1,'rgba(150,140,120,.18)']]);c.fillRect(0,0,1000,1414);
  txt(c,'БАНК «МЕГАПОЛИС»',90,120,{font:'800 34px Man',fill:'#6a7280',align:'left',ls:4});
  txt(c,'КРЕДИТНЫЙ ДОГОВОР',90,210,{font:'900 64px Mont',fill:'#22262e',align:'left'});
  txt(c,'№ 4471/12',90,280,{font:'700 34px Man',fill:'#4a505c',align:'left'});
  const r=rng(9);for(let i=0;i<16;i++){const y=380+i*52+(i>5?40:0)+(i>11?40:0);c.fillStyle=i===0||i===6||i===12?'#3a404c':'#a4a9b0';c.fillRect(90,y,i===0||i===6||i===12?360:600+r()*220,i===0||i===6||i===12?14:9);}
  c.strokeStyle='#2d4a9a';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(560,1290);for(let k=0;k<9;k++)c.lineTo(580+k*36,1290-(k%2?36:-6));c.stroke();
  c.fillStyle='#a4a9b0';c.fillRect(90,1310,320,4);c.fillRect(560,1310,340,4);
  c.restore();c.beginPath();Q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.strokeStyle='rgba(20,24,32,.35)';c.lineWidth=2;c.stroke();c.restore();}
const c14lerpQ=(A,B,k)=>A.map((p,i)=>[lp(p[0],B[i][0],k),lp(p[1],B[i][1],k)]);
function c14sheetTr(c,t,tc){const i1=c14idx('boss'),i0=i1-1;
  if(t<tc){const k=c1cl((t-(tc-.32))/.32),A=c14buf(0);c14shot(A,i0,t);c.drawImage(A.canvas,0,0);
    c.fillStyle=`rgba(0,0,0,${.35*k*k})`;c.fillRect(0,0,W,H);
    const Q0=G14.sheet||[[470,1640],[610,1640],[600,1560],[480,1560]];
    for(let j=3;j>=0;j--){const kj=Math.pow(c1cl(k-j*.045),2.2);c14paper(c,c14lerpQ(Q0,C14QF,kj),j?.22:1);}}
  else{const k=c1cl((t-tc)/.3),B=c14buf(1);c14shot(B,i1,t);c.drawImage(B.canvas,0,0);
    for(let j=3;j>=0;j--){const kj=eio(c1cl(k-j*.05)),dy=-2600*kj,rr=-.18*kj;const Q=C14QF.map(p=>{const x=p[0]-540,y=p[1]-930,cr=Math.cos(rr),sr=Math.sin(rr);return [540+x*cr-y*sr,930+x*sr+y*cr+dy];});
      c14paper(c,Q,j?.22:1);}}}

/* ---------- 10.4: веки закрываются на «не глядя» — открываются в клубе ---------- */
function c14lidTr(c,t,tc){const i1=c14idx('misha'),i0=i1-1;
  if(t<tc){const op=1-Math.pow(c1cl((t-9.98)/.38),1.6),A=c14buf(0);c14shot(A,i0,t);c.drawImage(A.canvas,0,0);c3lids(c,op);}
  else{const k=c1cl((t-tc-.05)/.45),op=c1out(k),B=c14buf(1);c14shot(B,i1,t);const bl=14*(1-k);
    if(bl>.3){c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(B.canvas,0,0);c.filter='none';}else c.drawImage(B.canvas,0,0);c3lids(c,op);}}

/* ---------- 14.0: проезд вниз со смазом и пружиной ---------- */
function c14whip(c,t,tc){const i1=c14idx('till'),i0=i1-1,d=.17,p=c1cl((t-(tc-d))/(2*d));
  const sp=p<.8?eio(p/.8)*1.035:1.035-.035*c1out((p-.8)/.2),s=H*sp,v=H*(eio(c1cl(p+.02))-eio(c1cl(p-.02)))/.04/(2*d);
  const A=c14buf(0),B=c14buf(1);c14shot(A,i0,t);c14shot(B,i1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);
  const L=Math.min(320,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);c.drawImage(A.canvas,0,o);c.drawImage(B.canvas,0,o+H);}c.globalAlpha=1;}

/* ---------- 16.8: нырок в «0» из «−600 000 $», внутри нуля — VIP ---------- */
let C14Z=null;
function c14zero(){if(C14Z)return C14Z;const x=mk(10,10).getContext('2d');x.font='900 124px Mont';x.letterSpacing='0px';
  const s='−600 000 $',w=x.measureText(s).width,pre=x.measureText(s.slice(0,6)).width,z=x.measureText('0');
  x.textBaseline='middle';const m=x.measureText('0'),cy=318+(m.actualBoundingBoxDescent-m.actualBoundingBoxAscent)/2;
  C14Z={x:540-w/2+pre+z.width/2,y:cy,rx:z.width*.17,ry:(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)*.27};return C14Z;}
function c14zeroTr(c,t,tc){const i0=c14idx('till'),i1=i0+1,Z=c14zero();
  if(t<tc){const k=c1cl((t-(tc-.5))/.5),A=c14buf(0),A0=c14buf(2),M=c14shot(A0,i0,t),P=M.transformPoint(new DOMPoint(Z.x,Z.y)),sc=Math.hypot(M.a,M.b);
    const z=Math.exp(Math.log(260)*Math.pow(k,2.1)),cx=lp(P.x,540,c1io(k)),cy=lp(P.y,960,c1io(k));
    const pre=new DOMMatrix().translate(cx,cy).scale(z,z).translate(-P.x,-P.y);c14shot(A,i0,t,pre);c.drawImage(A.canvas,0,0);
    const B=c14buf(1);c14shot(B,i1,tc+.02);c.save();c.beginPath();c.ellipse(cx,cy,Z.rx*sc*z,Z.ry*sc*z,0,0,TAU);c.clip();
    const bz=1.6-.45*k;c.translate(cx,cy);c.scale(bz,bz);c.translate(-540,-960);c.drawImage(B.canvas,0,0);c.restore();}
  else{const k=c1cl((t-tc)/.35),B=c14buf(1);c14shot(B,i1,t);const z=1.15-.15*c1out(k);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(B.canvas,0,0);c.restore();}}

/* ---------- 19.0: Вадим поднимает стакан — нырок в виски ---------- */
function c14glassOut(c,t){const i=c14idx('vadim'),k=c1cl((t-18.98)/.44),A=c14buf(0);c14shot(A,i,t);
  const g=G14.glass||[700,1100,40];if(k<=0){c.drawImage(A.canvas,0,0);return;}
  const z=Math.exp(Math.log(30)*Math.pow(k,2)),cx=lp(g[0],540,c1io(k)),cy=lp(g[1],960,c1io(k));
  const B=c14buf(1);c14shot(B,i,t,new DOMMatrix().translate(cx,cy).scale(z,z).translate(-g[0],-g[1]));c.drawImage(B.canvas,0,0);
  const a=c1cl((k-.45)/.55);if(a>0){c.fillStyle=`rgba(176,122,52,${.85*a})`;c.fillRect(0,0,W,H);}}

/* ---------- кадр ---------- */
const C14TR={4.8:'sheet',10.4:'lids',14.0:'whip',16.8:'zero'};
CLIP.draw=(c,t)=>{let i=0;while(i+1<C1SH.length&&t>=C1SH[i+1][0])i++;if(t>=19.4)i=c14idx('vadim');const [a,,name,,loc]=C1SH[i],nx=C1SH[i+1],tn=nx?nx[0]:1e9;
  const win={sheet:[.32,.3],lids:[.45,.5],whip:[.17,.17],zero:[.5,.35]};
  const tr=C14TR[tn]&&t>tn-win[C14TR[tn]][0]?[C14TR[tn],tn]:C14TR[a]&&t<a+win[C14TR[a]][1]?[C14TR[a],a]:null;
  if(tr){const [k,tc]=tr;if(k==='sheet')c14sheetTr(c,t,tc);else if(k==='lids')c14lidTr(c,t,tc);else if(k==='whip')c14whip(c,t,tc);else c14zeroTr(c,t,tc);}
  else if(a===8.6&&t<a+.3)c2in(c,i,t,a,.3,.38,'255,236,210',.85,.16);
  else if(nx&&nx[0]===8.6&&t>8.3)c2diveOut(c,i,t,8.6);
  else if(name==='vadim'&&t>=18.98)c14glassOut(c,t);
  else{G14.cur=name;c2shot(c,i,t);}
  fin10(c,t,{...C1FIN[C1FK[name]],gr:.03});
  c1hud(c,t,loc);c1card(c,t);if(t<19.45)c1subs(c,t);
  if(t>19.5){c.fillStyle=`rgba(4,3,2,${c1cl((t-19.5)/.35)})`;c.fillRect(0,0,W,H);}};
