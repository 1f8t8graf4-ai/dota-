"use strict";
/* «Александр» v5 — лицо в матовом 2D (03.12; Андрей: «всё ахуенно, кроме морды васянов»; Gemini: «пластиковые 3D-градиенты,
   микро-глаза, точки-ноздри; в профиль пустое яйцо с носом»). Как у Династии (0:30, 1:10, 1:58), но суровее и без румянца:
   кожа — один ровный цвет (мягкую тень по краю формы даёт formFlat вокруг всей фигуры), черты — плоские формы:
   глаз — миндаль с белком, крупной радужкой, зрачком, бликом и толстой линией века, над ним мягкая тень века;
   брови — плоские полосы, у переносицы толще и ниже; нос — мягкая тень сбоку и тень под кончиком (без точек-ноздрей);
   рот — линия и тень нижней губы. Голова — объём по сечениям (HD5), поэтому любой поворот: в профиль глаз, бровь и рот
   стоят на своих местах. Волосы, борода, шлемы — участки поверхности: рисуются только грани, обращённые к нам
   (объединение четырёхугольников одним заполнением, без швов), поэтому лицо ничем не закрывается и маска лица не нужна.
   face5(c,x,y,s,t,o): x,y — середина линии глаз, s — высота головы (px). */
// y, полуширина, щёки вперёд, затылок назад, средняя линия лица (насколько выступает лоб/нос/губы/подбородок)
const HD5=[[-.5,0,0,0,0],[-.47,.19,.15,.22,.15],[-.42,.27,.25,.32,.26],[-.34,.322,.32,.38,.33],[-.24,.343,.355,.41,.36],[-.12,.348,.372,.42,.385],[-.06,.348,.38,.42,.396],
  [-.02,.347,.382,.415,.376],[.04,.344,.388,.405,.408],[.1,.338,.392,.39,.442],[.16,.33,.394,.37,.47],[.2,.324,.393,.345,.5],[.24,.317,.39,.31,.444],[.28,.308,.385,.27,.428],
  [.32,.297,.378,.22,.434],[.35,.287,.37,.18,.412],[.38,.274,.36,.14,.422],[.42,.252,.35,.09,.395],[.46,.214,.338,.04,.39],[.49,.155,.318,.01,.345],[.5,.085,.295,0,.3]];
const FACE_CRACK=[[-.04,-.55,.2],[-.08,-.42,.3],[-.06,-.3,.35],[-.12,-.18,.37],[-.15,-.07,.38],[-.19,.02,.34],[-.17,.1,.36],[-.22,.2,.34],[-.19,.3,.33]];
// поворот головы → экран. yaw (+ — к нашему правому краю), pitch (+ — кивок вниз), tilt (наклон к плечу)
function hd5P(x,y,s,yaw,pitch,tilt){const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),ct=Math.cos(tilt),st=Math.sin(tilt);
  return (px,py,pz)=>{const X=px*cy+pz*sy,Z=-px*sy+pz*cy,Y=py*cp-Z*sp,Z2=py*sp+Z*cp,xr=X*ct-Y*st,yr=X*st+Y*ct;return [x+xr*s,y+yr*s,Z2];};}
// контур объёма по сечениям: на каждом уровне — крайние точки кольца (и средней линии лица)
function hd5Outline(P,levels,scaleF,keelK){const Ls=[],Rs=[];for(const [y,w,f,b,kl] of levels){let L=null,R=null;const sc=scaleF?scaleF(y):1;
    for(let i=0;i<40;i++){const a=i/40*TAU,xx=w*Math.cos(a)*sc,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*sc,p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}
    if(keelK&&kl){const p=P(0,y,kl*sc);if(p[0]<L[0])L=p;if(p[0]>R[0])R=p;}Ls.push(L);Rs.push(R);}
  return [...Rs,...Ls.reverse()];}
const hd5Lerp=(lv,y)=>{if(y<=lv[0][0])return lv[0];for(let i=1;i<lv.length;i++)if(y<=lv[i][0]){const a=lv[i-1],b=lv[i],u=cl((y-a[0])/(b[0]-a[0]||1),0,1);return a.map((v,k)=>lp(v,b[k],u));}return lv[lv.length-1];};
// поверхность лица в точке (x,y): глубина z на этой высоте (по эллипсу сечения + средняя линия)
function hd5Z(x,y){const [,w,f,,kl]=hd5Lerp(HD5,y),u=cl(Math.abs(x)/(w||1e-3),0,.999),ze=f*Math.sqrt(1-u*u),zk=kl*Math.max(0,1-Math.abs(x)/.1);return Math.max(ze,zk*.98);}
// точка поверхности головы на высоте y под углом a (a=π/2 — лицо, a=-π/2 — затылок), раздутая от центра в th раз
function hd5Surf(y,a,th=1){const [,w,f,b]=hd5Lerp(HD5,cl(y,-.5,.5)),sa=Math.sin(a);return [w*Math.cos(a)*th,-.02+(y+.02)*th,(sa>0?f:b)*sa*th];}
// участок поверхности: при каждом угле a — от yT(a) до yB(a); грани к нам (F) и от нас (B) — каждое одним путём (объединение без швов)
function hd5Patch(P,surf,yT,yB,o={}){const N=o.n||64,K=o.k||10,cols=[];
  for(let i=0;i<=N;i++){const a=i/N*TAU,t0=yT(a),t1=yB(a);if(!(t1-t0>1e-3)){cols.push(null);continue;}const q=[];for(let k=0;k<=K;k++)q.push(P(...surf(lp(t0,t1,k/K),a)));cols.push(q);}
  const F=new Path2D(),B=new Path2D();let nf=0,nb=0,bx=[1e9,1e9,-1e9,-1e9];
  for(let i=0;i<N;i++){const A=cols[i],C=cols[i+1];if(!A||!C)continue;for(let k=0;k<K;k++){const q=[A[k],C[k],C[k+1],A[k+1]];let ar=0;for(let j=0;j<4;j++){const p=q[j],r=q[(j+1)%4];ar+=p[0]*r[1]-r[0]*p[1];}
    if(Math.abs(ar)<1e-7)continue;const T=ar<0?F:B;T.moveTo(q[0][0],q[0][1]);for(let j=1;j<4;j++)T.lineTo(q[j][0],q[j][1]);T.closePath();if(ar<0)nf++;else nb++;
    for(const p of q){bx[0]=Math.min(bx[0],p[0]);bx[1]=Math.min(bx[1],p[1]);bx[2]=Math.max(bx[2],p[0]);bx[3]=Math.max(bx[3],p[1]);}}}
  F.n=nf;B.n=nb;F.b=bx;B.b=bx;return {F,B};}

function face5(c,x,y,s,t,o={}){const yaw=o.yaw||0,pitch=o.pitch??-.08,tilt=o.tilt||0,P=hd5P(x,y,s,yaw,pitch,tilt),sy=Math.sin(yaw),cy=Math.cos(yaw),sp=Math.sin(pitch),cp=Math.cos(pitch);
  const dep=(nx,ny,nz)=>{const l=Math.hypot(nx,ny,nz)||1;return (ny*sp+(-nx*sy+nz*cy)*cp)/l;};
  const marble=!!o.marble,pale=cl(o.pale||0,0,1),fear=o.fear||0,shock=o.shock||0,sad=o.sad||0,worry=cl((o.worry||0)+fear*.6+sad*.5,0,1.4),frost=o.frost||0;
  let sk=marble?(o.stone||'#d9d2c4'):(o.skin||'#d6a07a');if(pale)sk=mixh(sk,'#b9c4d4',pale*.55);if(frost)sk=mixh(sk,'#a9bcd6',frost*.4);
  const skD=mixh(sk,marble?'#4e4e5a':'#5a2a2a',.34),lidC=mixh(sk,marble?'#6a6a72':'#6a3226',.2),lipC=marble?mixh(sk,'#77736a',.2):mixh(sk,'#8a3634',.32),lineC=marble?'#6c675e':'#2a130e';
  const hairC=marble?mixh(sk,'#77757a',.12):(o.hair||'#3a2416'),back=dep(0,0,1)<-.3;
  const mouth=cl((o.mouth||0)+shock*.6+fear*.4,0,1),dropY=mouth*.07,LV=HD5.map(l=>l[0]>.33?[l[0]+dropY*(l[0]-.33)/.17,...l.slice(1)]:l);
  const head=pS(hd5Outline(P,LV,null,true),.9),FL={d:0,h:0,v:0,i:0,r:0,flat:1};
  const st=o.hairStyle||'short',helm=o.helm||null,coverHead=helm==='hood'||helm==='nemes';
  // уши: дальнее — за головой, ближнее — после волос
  const earV=sd=>dep(sd,0,-.15);
  const ear=(sd)=>{const e=P(sd*.346,.11,-.03),cen=P(sd*.346+sd*.35,.11,-.03-.94),dir=Math.sign(cen[0]-e[0])||sd,w2=s*(.036+.11*Math.max(0,earV(sd))),h2=.125*s;
    const ep=pS([[0,-.85],[.3,-1.0],[.75,-.95],[1.0,-.55],[1.02,0],[.8,.6],[.45,.95],[.1,.9],[0,.55]].map(([u,v])=>[e[0]+dir*w2*u,e[1]+h2*v]),1);
    c.save();c.fillStyle=mixh(sk,marble?'#8a8680':'#a8584a',.1);c.fill(ep);c.restore();
    if(s>70){c.strokeStyle=rgba(skD,.55);c.lineWidth=s*.011;c.lineCap='round';c.beginPath();c.moveTo(e[0]+dir*w2*.35,e[1]-h2*.5);c.quadraticCurveTo(e[0]+dir*w2*.85,e[1]-h2*.35,e[0]+dir*w2*.62,e[1]+h2*.2);c.quadraticCurveTo(e[0]+dir*w2*.42,e[1]+h2*.45,e[0]+dir*w2*.5,e[1]+h2*.6);c.stroke();}};
  if(!coverHead)for(const sd of [-1,1])if(earV(sd)<=.12&&earV(sd)>-.75)ear(sd);
  // волосы (участок поверхности), борода, шлемы — функции участков
  const nape=st==='long'?.44:st==='persian'?.34:.17,hl=o.hairline??-.26;
  const hairY=a=>{const z=Math.sin(a),xs=Math.abs(Math.cos(a));if(z>0)return lp(hl,.0,Math.pow(xs,2.2))+(o.fringe?.08*(1-xs):0)+(st==='anastole'&&xs<.18?-.035*(1-xs/.18):0);return lp(.02,nape,Math.pow(-z,.8));};
  const hairTh=y=>1.06+.05*cl((-y-.15)/.35,0,1)+(st==='curly'||st==='anastole'?.025:0)+(st==='long'||st==='persian'?.02:0);
  const hairS=(yy,a)=>hd5Surf(yy,a,hairTh(yy)),hairP=(!helm||helm===1||helm==='boeo'||helm==='phry')&&st!=='bald'?hd5Patch(P,hairS,()=>-.5,hairY,{n:72,k:12}):null;
  if(hairP&&hairP.B.n){c.save();c.fillStyle=mixh(hairC,'#000000',.12);c.fill(hairP.B);c.restore();}
  // шлемы и уборы: задние грани — до головы (видны за ней), передние — после лица
  const HT=helmGeo5(P,s,o,helm);if(HT)HT.back(c);
  if(o.beard&&!back)beard5(c,P,s,t,o,mouth,dropY,dep,'back');
  fl(c,head,sk,Object.assign({},FL,{ao:.18}));
  if(!back)faceFeat5(c,P,s,t,o,{sk,skD,lidC,lipC,lineC,marble,pale,fear,shock,sad,worry,frost,mouth,dropY,hairC,yaw,sy,cy,dep,head});
  if(o.beard&&!back)beard5(c,P,s,t,o,mouth,dropY,dep,'front');
  if(hairP&&hairP.F.n){const hp=new Path2D();hp.addPath(hairP.F);hp.addPath(hairLobes5(P,s,o,hairS,hairY,dep));hp.b=hairP.F.b;fl(c,hp,hairC,Object.assign({},FL,{ao:.2}));hairDeco5(c,P,s,t,hairC,o,hp,hairS,hairY,dep);}
  if(!coverHead)for(const sd of [-1,1])if(earV(sd)>.12&&!(st==='long'||st==='persian')&&!(helm==='phry'))ear(sd);
  if(HT)HT.front(c);
  if(o.band){const q=[];for(let i=0;i<=40;i++){const a=i/40*TAU;q.push(P(Math.cos(a)*.37,-.24,Math.sin(a)*.4));}c.strokeStyle=o.band;c.lineWidth=s*.045;c.beginPath();let on=0;q.forEach(p=>{if(p[2]<-.05){on=0;return;}on?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);on=1;});c.stroke();}
  if(o.crown)crown5(c,P,s,yaw,o);
  if(o.laurel)laurel5(c,P,s,yaw,back);
  if(o.crack){c.save();c.clip(head);const q=FACE_CRACK.map(p=>P(p[0],p[1],p[2]));c.strokeStyle=rgba('#4a463e',.78);c.lineWidth=s*.008;c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();
    c.strokeStyle=rgba('#ffffff',.35);c.lineWidth=s*.004;c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0]+s*.005,p[1]):c.moveTo(p[0]+s*.005,p[1]));c.stroke();c.restore();}
  if(frost&&o.breath!==0&&!back){for(let i=0;i<3;i++){const ph=((t*.7+i/3)%1),m=P(0,.36,.55);c.fillStyle=rgba('#e6f0ff',.22*(1-ph)*frost);c.beginPath();c.arc(m[0]+sy*(ph*.2+.05)*s,m[1]-ph*.06*s,(.04+ph*.08)*s,0,TAU);c.fill();}}
  return {P,head};}

// черты лица плоскими формами: тень века, глаз, бровь, нос, рот; морщины, пот, слеза. Каждая черта видна, только пока её поверхность смотрит на нас
function faceFeat5(c,P,s,t,o,v){const {sk,skD,lidC,lipC,lineC,marble,fear,shock,sad,worry,frost,mouth,dropY,hairC,sy,dep,head}=v;
  const SP=(x,y,dz=0)=>P(x,y,hd5Z(x,y)+dz),nAt=(x,y)=>{const [,w,f]=hd5Lerp(HD5,y);return [x/(w*w||1),0,Math.sqrt(Math.max(0,1-(x/(w||1))**2))/(f||1)];};
  const visAt=(x,y)=>{const n=nAt(x,y);return dep(n[0],n[1],n[2]);};
  const soft=(path,col,a,bl)=>{if(a<=0)return;c.save();if(bl>.4)c.filter=`blur(${bl}px)`;c.fillStyle=rgba(col,a);c.fill(path);c.restore();};
  c.save();c.clip(head);
  // ---- глаза (03.12, Gemini: «подводка и стрелки, белые белки с микро-зрачками — маньячный взгляд»): простой спокойный глаз —
  //      приглушённый белок, крупная тёмная радужка, верхнее веко цветом кожи прикрывает её верх, тонкая мягкая линия века без стрелки;
  //      удивление и страх — бровями и ртом, глаз почти не меняется ----
  const blink=o.blink!==undefined?o.blink:(()=>{const ph=(t+(o.ph||0)*1.37)%3.1;return ph<.16?Math.sin(ph/.16*Math.PI):0;})();
  const look=o.look||[0,0],lidUp=cl(.4-shock*.18-fear*.14+sad*.14+(o.stern||0)*.1+(o.sleepy||0)*.3,.12,.78),wide=(fear+shock)*.3;
  for(const sd of [-1,1]){const nv=visAt(sd*.145,.02);if(nv<-.05)continue;
    const I=SP(sd*.072,.03,.006),O=SP(sd*.224,.016,.004),T=SP(sd*.146,-.017-wide*.02,.008),B=SP(sd*.142,.054+wide*.006,.006);
    const wE=Math.hypot(O[0]-I[0],O[1]-I[1]);if(wE<s*.012)continue;
    const mx=(I[0]+O[0])/2,my=(I[1]+O[1])/2,U=[2*T[0]-mx,2*T[1]-my],L=[2*B[0]-mx,2*B[1]-my],lk=cl(lidUp*.62+blink*1.1,0,1),Ld=[lp(U[0],L[0],lk),lp(U[1],L[1],lk)];
    const eye=new Path2D();eye.moveTo(I[0],I[1]);eye.quadraticCurveTo(U[0],U[1],O[0],O[1]);eye.quadraticCurveTo(L[0],L[1],I[0],I[1]);eye.closePath();
    {const up=s*.03,g=new Path2D();g.moveTo(I[0],I[1]);g.quadraticCurveTo(U[0],U[1]-up*1.2,O[0],O[1]-up*.2);g.quadraticCurveTo(U[0],U[1]+up*.3,I[0],I[1]);soft(g,lidC,marble?.18:.2,s*.012);}
    if(lk<.97){c.save();c.clip(eye);c.fillStyle=marble?mixh(sk,'#ffffff',.06):mixh(sk,'#f2ebe3',.74);c.fill(eye);
      const ic=SP(sd*.148+look[0]*.026-sd*.003,.021+look[1]*.01,.015),ir=.036*s,rx=ir*cl(nv*1.05,.25,1),ec=o.eyeC||'#4a3220';
      if(marble){c.fillStyle=rgba('#857f70',.28);c.beginPath();c.ellipse(ic[0],ic[1],rx,ir,0,0,TAU);c.fill();}
      else{c.fillStyle=mixh(ec,'#0c0806',.38);c.beginPath();c.ellipse(ic[0],ic[1],rx,ir,0,0,TAU);c.fill();c.fillStyle=mixh(ec,'#050302',.72);c.beginPath();c.ellipse(ic[0],ic[1],rx*.5,ir*.5,0,0,TAU);c.fill();
        c.fillStyle=rgba('#ffffff',.6);c.beginPath();c.arc(ic[0]+rx*.32,ic[1]-ir*.36,ir*.15,0,TAU);c.fill();}
      const lid=new Path2D();lid.moveTo(I[0],I[1]);lid.quadraticCurveTo(U[0],U[1],O[0],O[1]);lid.quadraticCurveTo(Ld[0],Ld[1],I[0],I[1]);lid.closePath();c.fillStyle=mixh(sk,'#5a2e22',.1);c.fill(lid);c.restore();}
    else{c.fillStyle=mixh(sk,'#5a2e22',.1);c.fill(eye);}
    c.strokeStyle=rgba(marble?'#6c675e':mixh(sk,'#2a120a',.62),marble?.5:.85);c.lineCap='round';c.lineWidth=s*.0085;c.beginPath();c.moveTo(I[0],I[1]);c.quadraticCurveTo(Ld[0],Ld[1],O[0],O[1]);c.stroke();
    if(o.wet&&lk<.97){c.strokeStyle=rgba('#f6eeee',.55);c.lineWidth=s*.005;c.beginPath();c.moveTo(lp(I[0],L[0],.25),lp(I[1],L[1],.25)+s*.003);c.quadraticCurveTo(L[0],L[1]+s*.002,lp(O[0],L[0],.25),lp(O[1],L[1],.25)+s*.002);c.stroke();}
    // бровь — прямая плотная полоса, низко над глазом
    {const st2=(o.stern||0),b0=-.068+st2*.01-worry*.035-shock*.04,b1=-.084-shock*.045-worry*.008,b2=-.076-shock*.03+worry*.012;
      const A=SP(sd*.046,b0,.016),M=SP(sd*.14,b1,.016),Z=SP(sd*.238,b2,.006),tA=s*(.046+(o.browW||0)),tM=s*(.04+(o.browW||0)*.8),tZ=s*.026;
      const bp=pS([[A[0],A[1]-tA*.5],[M[0],M[1]-tM*.5],[Z[0],Z[1]-tZ*.5],[Z[0]+(Z[0]-M[0])*.05,Z[1]],[Z[0],Z[1]+tZ*.5],[M[0],M[1]+tM*.5],[A[0],A[1]+tA*.5],[A[0]-(M[0]-A[0])*.04,A[1]]],.5);
      c.fillStyle=marble?mixh(sk,'#6a665c',.2):(o.brow||mixh(hairC,'#2a1408',.48));c.fill(bp);
      if(frost){c.strokeStyle=rgba('#ffffff',.88*frost);c.lineWidth=s*.008;for(let i=0;i<8;i++){const u=i/7,p=[lp(A[0],Z[0],u),lp(A[1],Z[1],u)];c.beginPath();c.moveTo(p[0],p[1]-tM*.3);c.lineTo(p[0]+(H1(i+sd)-.5)*s*.02,p[1]-tM*.95);c.stroke();}}}}
  // ---- нос: одна мягкая тень вдоль спинки с теневой стороны и тень под кончиком ----
  {const lx=LT.x||1,sd0=0,ridge=[],side={};for(const sd of [-1,1])side[sd]=[];for(let i=0;i<=6;i++){const u=i/6,yy=lp(.1,.222,u);ridge.push(P(sd0*.012,yy,hd5Z(0,yy)));for(const sd of [-1,1]){const xx=sd*lp(.028,.064,u);side[sd].push(P(xx,yy,hd5Z(xx,yy)));}}
    const ssd=(side[-1][3][0]<side[1][3][0])===(lx>0)?-1:1,sv=visAt(ssd*.05,.1);
    if(sv>-.02){const g=new Path2D();ridge.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=side[ssd].length-1;i>=0;i--)g.lineTo(side[ssd][i][0],side[ssd][i][1]);g.closePath();soft(g,skD,marble?.24:.3,s*.012);}
    const nb=[],nn=8;for(let i=0;i<=nn;i++){const u=i/nn,xx=lp(-.072,.072,u),yy=.236+.012*Math.sin(u*Math.PI);if(visAt(xx,yy)>-.02)nb.push(P(xx,yy,hd5Z(xx,yy)+.004));}
    if(nb.length>1){const g=new Path2D(),hh=s*.018;nb.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=nb.length-1;i>=0;i--){const u=nb.length>1?i/(nb.length-1):.5;g.lineTo(nb[i][0],nb[i][1]+hh*(.35+.65*Math.sin(u*Math.PI)));}g.closePath();soft(g,skD,marble?.3:.42,s*.006);}
    // в профиль — крыло носа: короткая мягкая дуга
    if(Math.abs(sy)>.55){const sd=sy>0?-1:1,a=SP(sd*.06,.2,.004),b=SP(sd*.05,.238,.004);c.strokeStyle=rgba(skD,.5);c.lineWidth=s*.01;c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5)-sd*s*.012,lp(a[1],b[1],.5),b[0],b[1]);c.stroke();}}
  // ---- рот: линия и тень нижней губы; открытый — тёмная полость с зубами ----
  {const gp=o.gasp||0,cn=(sad*.024+fear*.012+gp*.05)-(o.smile||0)*.02+(o.stern||0)*.004,wsp=o.whisper?Math.max(0,.012+.014*Math.sin(t*16)*Math.sin(t*5.3))*o.whisper:0,op=mouth*.075+wsp+gp*.045,sq=1-shock*.3-fear*.1-gp*.12;
    const N=9,pts=[];for(let i=0;i<=N;i++){const u=i/N,xx=lp(-.104,.104,u)*sq,yy=.346+cn*Math.pow(Math.abs(xx)/.104,1.6)+(o.smile||0)*-.004;pts.push({x:xx,y:yy,p:SP(xx,yy,.006),v:visAt(xx,yy)});}
    const vis2=pts.filter(q=>q.v>-.02);
    if(op>.006&&vis2.length>1){const top=vis2.map(q=>SP(q.x,q.y-.004,.006)),bot=vis2.map(q=>SP(q.x,q.y+op*(1-Math.pow(Math.abs(q.x)/.104,2)*.75),.002));
      const g=new Path2D();top.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=bot.length-1;i>=0;i--)g.lineTo(bot[i][0],bot[i][1]);g.closePath();c.fillStyle=marble?'#8a8478':'#300c0e';c.fill(g);
      c.save();c.clip(g);const m0=SP(0,pts[0].y+.006,.006);c.fillStyle=marble?'#cfc8bb':'#efe6da';c.fillRect(m0[0]-s*.2,m0[1]-s*.02,s*.4,s*Math.min(op*.32,.02)+s*.012);
      if(op>.03&&!marble){const mb=SP(0,.346+op*.9,.002);c.fillStyle='#a8404a';c.beginPath();c.ellipse(mb[0],mb[1],s*.05,s*op*.3,0,0,TAU);c.fill();}c.restore();}
    if(vis2.length>1){// верхняя губа чуть темнее, нижняя губа и тень под ней
      const up=vis2.map(q=>SP(q.x*.92,q.y-.016*(1-Math.pow(Math.abs(q.x)/.104,2)),.008));const g=new Path2D();vis2.forEach((q,i)=>i?g.lineTo(q.p[0],q.p[1]):g.moveTo(q.p[0],q.p[1]));for(let i=up.length-1;i>=0;i--)g.lineTo(up[i][0],up[i][1]);g.closePath();soft(g,lipC,marble?.2:.3,s*.003);
      const lo=vis2.map(q=>SP(q.x*.85,q.y+op+.03*(1-Math.pow(Math.abs(q.x)/.104,2)),.008));const g2=new Path2D();vis2.forEach((q,i)=>{const p=SP(q.x,q.y+op,.006);i?g2.lineTo(p[0],p[1]):g2.moveTo(p[0],p[1]);});for(let i=lo.length-1;i>=0;i--)g2.lineTo(lo[i][0],lo[i][1]);g2.closePath();soft(g2,lipC,marble?.22:.42,s*.004);
      const sh=SP(0,.392+op,.004);if(visAt(0,.392)>0){c.save();c.filter=`blur(${s*.008}px)`;c.fillStyle=rgba(skD,marble?.22:.3);c.beginPath();c.ellipse(sh[0],sh[1],s*.05*Math.max(.3,Math.abs(v.cy)),s*.014,0,0,TAU);c.fill();c.restore();}
      c.strokeStyle=rgba(marble?lineC:mixh(sk,'#2a100c',.7),marble?.6:.82);c.lineWidth=s*.01;c.lineCap='round';c.lineJoin='round';c.beginPath();vis2.forEach((q,i)=>i?c.lineTo(q.p[0],q.p[1]):c.moveTo(q.p[0],q.p[1]));c.stroke();}}
  // морщины лба (тревога), пот, слеза
  if(worry>.3&&!marble){c.strokeStyle=rgba(skD,.3*cl(worry,0,1));c.lineWidth=s*.007;for(const yy of [-.2,-.155]){const a=SP(-.09,yy),b=SP(.09,yy);if(visAt(0,yy)<0)continue;c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),lp(a[1],b[1],.5)-s*.012,b[0],b[1]);c.stroke();}}
  if(o.sweat){for(const [px,py,ph] of [[.2,-.2,0],[-.24,-.1,.5],[.27,.03,.25],[-.05,-.22,.75]]){const yy=py+((t*.12+ph)%1)*.08;if(visAt(px,yy)<0)continue;const p=SP(px,yy,.01);c.fillStyle=rgba('#ffffff',.7*o.sweat);c.beginPath();c.ellipse(p[0],p[1],s*.009,s*.014,0,0,TAU);c.fill();c.fillStyle=rgba('#7a8aa0',.35*o.sweat);c.beginPath();c.ellipse(p[0]+s*.003,p[1]+s*.006,s*.007,s*.009,0,0,TAU);c.fill();}}
  if(o.tear){const sd=o.tearSide||1,u=cl(o.tear,0,1);if(visAt(sd*.14,.1)>0){const a=SP(sd*.12,.07,.01),b=SP(sd*.135,.07+.12*u,.01);c.strokeStyle=rgba('#e8f2fa',.32);c.lineWidth=s*.014;c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5)+sd*s*.01,lp(a[1],b[1],.5),b[0],b[1]);c.stroke();
    c.fillStyle=rgba('#ffffff',.8);c.beginPath();c.ellipse(b[0],b[1],s*.009,s*.012,0,0,TAU);c.fill();}}
  c.restore();}

// волосы (03.12, Gemini: «жёлтая резиновая шапочка для плавания»): живой край — кудри-лепестки по силуэту и по линии роста (чёлка),
// у Александра — приподнятая прядь надо лбом (анастоле); внутри — редкие тёмные завитки, без «чешуи»
function hairLobes5(P,s,o,surf,hairY,dep){const st=o.hairStyle||'short',curl=st==='curly'||st==='anastole',path=new Path2D(),R=s*(curl?.046:st==='bald'?0:.028);if(!R)return path;
  // лепестки — против часовой стрелки, как передние грани участка: одно заполнение без «дыр»
  const add=(p,r)=>{path.moveTo(p[0]+r,p[1]);path.arc(p[0],p[1],r,0,TAU,true);path.closePath();};
  // по силуэту: на каждой высоте — крайние слева и справа точки кольца волос
  for(let yy=-.48;yy<=.42;yy+=.028){let L=null,Rr=null,La=0,Ra=0;for(let i=0;i<96;i++){const a=i/96*TAU;if(yy>hairY(a)-.01)continue;const p=P(...surf(yy,a));if(!L||p[0]<L[0]){L=p;La=a;}if(!Rr||p[0]>Rr[0]){Rr=p;Ra=a;}}
    // только настоящий край силуэта (нормаль почти поперёк взгляда), а не волосы с затылка поверх щёк
    const onRim=a=>{const q=surf(yy,a);return Math.abs(dep(q[0],q[1]+.02,q[2]))<.35;};if(L&&!onRim(La))L=null;if(Rr&&!onRim(Ra))Rr=null;
    const kk=yy<-.25?1:lp(1,.62,cl((yy+.25)/.3,0,1));if(L)add(L,R*kk*(.85+.3*H1(yy*91)));if(Rr)add(Rr,R*kk*(.85+.3*H1(yy*57+3)));}
  {let T=null;for(let i=0;i<48;i++){const a=i/48*TAU;for(let yy=-.5;yy<=Math.min(-.3,hairY(a));yy+=.02){const p=P(...surf(yy,a));if(!T||p[1]<T[1])T=p;}}if(T)add(T,R*1.05);}
  // чёлка: лепестки по линии роста спереди
  for(let i=0;i<=12;i++){const a=Math.PI/2+(i/12-.5)*1.5,v=dep(Math.cos(a),0,Math.sin(a));if(v<.15)continue;const yy=hairY(a)-.014,p=P(...surf(yy,a));add([p[0],p[1]+R*.15],R*(.7+.3*H1(i*5.7)));}
  if(st==='anastole'&&dep(0,0,1)>-.2){const p=P(...surf(hairY(Math.PI/2)-.04,Math.PI/2));add([p[0],p[1]-R*.7],R*1.45);add([p[0]-R*1.05,p[1]-R*.25],R*1.1);add([p[0]+R*1.05,p[1]-R*.25],R*1.1);}
  return path;}
function hairDeco5(c,P,s,t,col,o,path,surf,hairY,dep){if(s<60)return;const st=o.hairStyle||'short',curl=st==='curly'||st==='anastole';c.save();c.clip(path);c.lineCap='round';
  const dk=mixh(col,'#2a1406',.34);for(let i=0;i<(curl?9:6);i++){const a=Math.PI/2+(H1(i*3.7)-.5)*3.6,yy=-.46+H1(i*5.3)*.38;if(yy>hairY(a)-.06)continue;if(dep(Math.cos(a),(yy+.02)*1.5,Math.sin(a))<.1)continue;const p=P(...surf(yy,a)),r=s*(curl?.034:.05);
    c.strokeStyle=rgba(dk,curl?.22:.2);c.lineWidth=s*(curl?.007:.006);c.beginPath();if(curl)c.arc(p[0],p[1],r,Math.PI*(.15+H1(i)*.2),Math.PI*(1.15+H1(i)*.3));else{c.moveTo(p[0]-r,p[1]);c.quadraticCurveTo(p[0],p[1]-r*.5,p[0]+r,p[1]+r*.2);}c.stroke();}
  c.restore();}

// борода — участок поверхности от висков по щекам до подбородка (длинная — ещё и ниже подбородка); рот рисуется поверх
function beard5(c,P,s,t,o,mouth,dropY,dep,part){const col=o.beard,st=o.beardStyle||'short',L=st==='long'?.3:st==='persian'?.26:0;
  const yT=a=>{const z=Math.sin(a);if(z<-.3)return 1;return z>0?lp(.06,.278,z):.06+(-z)*.4;},yB=a=>{const z=Math.sin(a);if(z<-.3)return 0;return z>0?lp(.3,.5,Math.pow(z,.75)):.3-(-z)*.3;};
  const surf=(yy,a)=>{const p=hd5Surf(yy,a,1.045+(yy>.4?.03:0));if(yy>.33)p[1]+=dropY*(Math.min(yy,.5)-.33)/.17;return p;};
  const BP=hd5Patch(P,surf,yT,yB,{n:72,k:10});
  if(part==='back'){if(BP.B.n){c.save();c.fillStyle=mixh(col,'#000000',.15);c.fill(BP.B);c.restore();}return;}
  if(BP.F.n)fl(c,BP.F,col,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.15});
  // ниже подбородка (длинная, персидская): кольца, уходящие вниз и чуть вперёд
  if(L>0){const R=[];for(let i=0;i<=8;i++){const u=i/8,yy=.47+L*u+dropY,w=lp(.2,.06,Math.pow(u,1.6)),q=[];for(let j=0;j<24;j++){const a=j/24*TAU;q.push(P(w*Math.cos(a),yy,lp(.25,.2,u)+lp(.12,.04,u)*Math.sin(a)+u*.05));}R.push(q.map(p=>[p[0],p[1]]));}
    const polys=[];for(let i=0;i<R.length-1;i++)polys.push(hull2(R[i].concat(R[i+1])));const path=new Path2D();for(const q of polys){path.moveTo(q[0][0],q[0][1]);for(let j=1;j<q.length;j++)path.lineTo(q[j][0],q[j][1]);path.closePath();}
    fl(c,path,col,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.15});
    if(s>70){c.save();c.clip(path);c.strokeStyle=rgba(mixh(col,'#000000',.45),.5);c.lineWidth=s*.008;c.lineCap='round';for(let r=0;r<6;r++)for(let i=0;i<5;i++){const u=(i+.5)/5,yy=.5+L*(r+.5)/6+dropY,p=P(lp(-.13,.13,u)*(1-r*.08),yy,.33);if(st==='persian'){c.beginPath();c.arc(p[0],p[1],s*.016,0,Math.PI*1.5);c.stroke();}else{c.beginPath();c.moveTo(p[0],p[1]-s*.02);c.quadraticCurveTo(p[0]+s*.01,p[1],p[0],p[1]+s*.02);c.stroke();}}c.restore();}}
  if(s>70&&BP.F.n){c.save();c.clip(BP.F);c.strokeStyle=rgba(mixh(col,'#000000',.45),.45);c.lineWidth=s*.007;c.lineCap='round';for(let r=0;r<3;r++)for(let i=0;i<9;i++){const u=(i+.5)/9,xx=lp(-.27,.27,u),yy=.36+r*.045;if(dep(xx,0,.4)<0)continue;const p=P(xx,yy+dropY*(yy-.33)/.17,hd5Z(xx,Math.min(yy,.5))+.05);
      if(st==='persian'){c.beginPath();c.arc(p[0],p[1],s*.015,0,Math.PI*1.5);c.stroke();}else{c.beginPath();c.moveTo(p[0],p[1]-s*.016);c.quadraticCurveTo(p[0]+s*.01,p[1],p[0],p[1]+s*.016);c.stroke();}}c.restore();}
  // рот поверх бороды: тёмная щель и нижняя губа цветом губ, чтобы рот читался
  const gp=o.gasp||0,op=mouth*.075+gp*.04,pts=[];for(let i=0;i<=8;i++){const u=i/8,xx=lp(-.09,.09,u)*(1-gp*.3),yy=.346+gp*(.03*(1-Math.sin(u*Math.PI))-.022*Math.sin(u*Math.PI));if(dep(xx*2.5,0,1)>-.02)pts.push(P(xx,yy,hd5Z(xx,yy)+.06));}
  if(pts.length>1){const sk=o.skin||'#d6a07a',lipC=mixh(sk,'#8a3634',.35);if(op>.006){const g=new Path2D();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=pts.length-1;i>=0;i--){const u=i/(pts.length-1);g.lineTo(pts[i][0],pts[i][1]+s*op*Math.sin(u*Math.PI));}g.closePath();c.fillStyle='#2a0a0c';c.fill(g);
      c.save();c.clip(g);c.fillStyle='#efe6da';c.fillRect(pts[0][0]-s,pts[0][1]-s*.01,s*2,s*Math.min(op*.3,.02)+s*.01);c.restore();}
    const lo=new Path2D();pts.forEach((p,i)=>{const u=i/(pts.length-1);i?lo.lineTo(p[0],p[1]+s*op*Math.sin(u*Math.PI)):lo.moveTo(p[0],p[1]);});for(let i=pts.length-1;i>=0;i--){const u=i/(pts.length-1);lo.lineTo(pts[i][0],pts[i][1]+s*op*Math.sin(u*Math.PI)+s*.026*Math.sin(u*Math.PI));}lo.closePath();c.fillStyle=lipC;c.fill(lo);
    c.strokeStyle=rgba('#1a0806',.8);c.lineWidth=s*.01;c.lineCap='round';c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();}}

// шлемы и уборы участками поверхности: back(c) — задние грани (до головы), front(c) — передние (после лица)
function helmGeo5(P,s,o,helm){if(!helm)return null;const t=o.t||0;
  const ell=(cy0,rx,ry,rzf,rzb,lean)=>(yy,a)=>{const u=cl((yy-cy0)/ry,-1,1),r=Math.sqrt(Math.max(0,1-u*u)),sa=Math.sin(a);return [rx*r*Math.cos(a),yy,(sa>0?rzf:rzb)*r*sa+(lean?lean(yy):0)];};
  if(helm===1||helm==='boeo'){const hc=o.helmC||'#cf973e',dome=ell(-.18,.44,.46,.47,.5),rim=a=>{const z=Math.sin(a);return z>0?lp(-.17,-.1,Math.pow(Math.abs(Math.cos(a)),1.5)):lp(-.1,.02,-z);};
    const D=hd5Patch(P,dome,()=>-.64,rim,{n:72,k:12}),ring=(r,y0,dy)=>{const q=[];for(let i=0;i<48;i++){const a=i/48*TAU;q.push(P(Math.cos(a)*r,y0+(dy?dy(a):0),Math.sin(a)*r*1.06));}return q;};
    const brimDy=a=>{const z=Math.sin(a);return z>0?lp(-.06,0,Math.abs(Math.cos(a))):lp(0,.1,-z);};const fBehind=sd=>P(sd*.45,-.31,-.14)[2]<P(0,-.31,0)[2]+.05;
    return {back(c){c.save();c.fillStyle=mixh(hc,'#000000',.25);if(D.B.n)c.fill(D.B);c.restore();if(o.wings!==null)for(const sd of [-1,1])if(fBehind(sd))helmFeather5(c,P,s,o,sd);
        const q=ring(.52,-.1,brimDy);fl(c,pS(q,.9),mixh(hc,'#000000',.2),{d:0,h:0,v:0,i:0,r:0,flat:1,ao:0});},
      front(c){if(D.F.n){fl(c,D.F,hc,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.22});c.save();c.clip(D.F);c.strokeStyle=rgba('#7a4a14',.4);c.lineWidth=s*.014;c.beginPath();let on=0;ring(.4,-.21,a=>{const z=Math.sin(a);return z>0?0:.05*(-z);}).forEach(p=>{if(p[2]<0){on=0;return;}on?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);on=1;});c.stroke();
          const hl=P(-.14,-.4,.32);c.fillStyle=rgba('#fff2c8',.22);c.beginPath();c.ellipse(hl[0],hl[1],s*.1,s*.05,-.3,0,TAU);c.fill();c.restore();}
        // передняя кромка полей
        const outer=ring(.52,-.1,brimDy),inner=ring(.4,-.15,a=>{const z=Math.sin(a);return z>0?lp(-.02,.05,Math.abs(Math.cos(a))):.1;}),q=[],q2=[];for(let i=0;i<48;i++)if(outer[i][2]>-.02)q.push(outer[i]);for(let i=47;i>=0;i--)if(inner[i][2]>-.02)q2.push(inner[i]);
        if(q.length>3)fl(c,pS([...q,...q2],.8),hc,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.18});
        if(o.crest!==null)helmCrest5(c,P,s,o);if(o.wings!==null)for(const sd of [-1,1])if(!fBehind(sd))helmFeather5(c,P,s,o,sd);}};}
  if(helm==='phry'){const hc=o.helmC||'#c48a3a',surf=(yy,a)=>{if(yy>=-.2)return hd5Surf(yy,a,1.1);const [,w,f,b]=hd5Lerp(HD5,-.2),u=cl((-.2-yy)/.42,0,1),r=Math.sqrt(Math.max(0,1-u*u)),sa=Math.sin(a);return [w*1.1*r*Math.cos(a),yy,(sa>0?f:b)*1.1*r*sa+Math.max(0,-.32-yy)*1.1];};
    const rim=a=>{const z=Math.sin(a);return z>0?lp(-.18,.3,Math.pow(Math.abs(Math.cos(a)),1.4)):lp(.3,.12,-z);},D=hd5Patch(P,surf,()=>-.62,rim,{n:72,k:12});
    return {back(c){if(D.B.n){c.save();c.fillStyle=mixh(hc,'#000000',.22);c.fill(D.B);c.restore();}},front(c){if(D.F.n)fl(c,D.F,hc,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.2});
      if(o.crest){const q=[];for(let i=0;i<=10;i++){const u=i/10,ph=lp(.3,.95,u)*Math.PI;q.push(P(0,-.1-.68*Math.sin(ph),.62*Math.cos(ph)+(u<.4?(.4-u)*.3:0)));}c.strokeStyle=o.crest;c.lineWidth=s*.11;c.lineCap='round';c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();}}};}
  if(helm==='hood'||helm==='nemes'){const nem=helm==='nemes',hc=o.helmC||(nem?'#f0e6cc':'#efe2c4'),surf=(yy,a)=>{if(yy>=-.45)return hd5Surf(yy,a,1.1);const u=cl((-.45-yy)/.15,0,1),p=hd5Surf(-.45,a,1.1);const r=Math.sqrt(Math.max(0,1-u*u));return [p[0]*r,yy,p[2]*r];};
    const top=nem?-.23:-.2,rim=a=>{const z=Math.sin(a),xs=Math.abs(Math.cos(a));if(z>0&&xs<.82)return top+(nem?.0:.0);return nem?(z>0?.34:.34):.47;},D=hd5Patch(P,surf,()=>-.6,rim,{n:80,k:14});
    return {back(c){if(D.B.n){c.save();c.fillStyle=mixh(hc,'#000000',.2);c.fill(D.B);c.restore();}},front(c){if(!D.F.n)return;fl(c,D.F,hc,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.2});
      if(nem&&s>40){c.save();c.clip(D.F);c.strokeStyle=rgba(o.stripe||'#2a4a8a',.75);c.lineWidth=s*.03;for(let k=-14;k<14;k++){const a=P(-.6,-.6+k*.07,.4),b=P(.6,-.6+k*.07,.4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();}}};}
  return null;}
// гребень (конский волос): основание по средней линии купола; в анфас — широкий веер, а не палочка
function helmCrest5(c,P,s,o){const col=o.crest||'#c0262e',sec=[];for(let i=0;i<=16;i++){const u=i/16,ph=lp(.22,.95,u)*Math.PI,sn=Math.sin(ph),cs=Math.cos(ph),rz=cs>0?.47:.5,by=-.18-.46*sn,bz=rz*cs,
      hh=.15*Math.sin(Math.PI*Math.min(1,u*1.2))+.035,nl=Math.hypot(sn/.46,cs/rz)||1,ny=-sn/.46/nl,nz=cs/rz/nl,dr=u>.8?(u-.8)*.5:0;
    sec.push([P(-.035,by,bz),P(.035,by,bz),P(.055,by+ny*hh+dr,bz+nz*hh),P(-.055,by+ny*hh+dr,bz+nz*hh)]);}
  const path=new Path2D();for(let i=0;i<sec.length-1;i++){const q=hull2(sec[i].concat(sec[i+1]).map(p=>[p[0],p[1]]));path.moveTo(q[0][0],q[0][1]);for(let j=1;j<q.length;j++)path.lineTo(q[j][0],q[j][1]);path.closePath();}
  fl(c,path,col,{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.14});
  if(s>70){c.save();c.clip(path);c.lineCap='round';for(let i=0;i<=16;i++){const q=sec[i],m0=[(q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2],m1=[(q[2][0]+q[3][0])/2,(q[2][1]+q[3][1])/2];c.strokeStyle=rgba(i%2?'#5a0a12':'#ff8a8a',i%2?.35:.16);c.lineWidth=s*.008;c.beginPath();c.moveTo(m0[0],m0[1]);c.lineTo(m1[0],m1[1]);c.stroke();}c.restore();}}
// перо сбоку шлема: уложено назад вдоль купола (не «заячьи уши»), изгиб наружу
function helmFeather5(c,P,s,o,sd){const sp=[[.45,-.27,.1],[.45,-.31,-.14],[.39,-.34,-.42],[.27,-.35,-.68]],w=[.024,.058,.05,.018],pts=sp.map(q=>P(sd*q[0],q[1],q[2]));
  const Lf=[],Rf=[];for(let i=0;i<pts.length;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,ww=w[i]*s;Lf.push([pts[i][0]+nx*ww,pts[i][1]+ny*ww]);Rf.push([pts[i][0]-nx*ww,pts[i][1]-ny*ww]);}
  const e=pts.length-1,fp=pS([pts[0],...Lf.slice(1),[pts[e][0]+(pts[e][0]-pts[e-1][0])*.35,pts[e][1]+(pts[e][1]-pts[e-1][1])*.35],...Rf.slice(1).reverse()],.9);fl(c,fp,o.wings||'#f3eee6',{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.12});
  if(s>90){c.save();c.clip(fp);c.strokeStyle=rgba('#a8988a',.4);c.lineWidth=s*.005;for(let i=1;i<9;i++){const u=i/9,k=Math.min(pts.length-2,Math.floor(u*3)),f=u*3-k,p=[lp(pts[k][0],pts[k+1][0],f),lp(pts[k][1],pts[k+1][1],f)];c.beginPath();c.moveTo(p[0]-s*.045,p[1]+s*.02);c.lineTo(p[0],p[1]);c.lineTo(p[0]+s*.045,p[1]+s*.02);c.stroke();}c.restore();}}
function crown5(c,P,s,yaw,o){const gc=o.crownC||'#e2b440',N=32,y0=-.2,y1=-.58,bot=[],top=[];for(let i=0;i<N;i++){const a=i/N*TAU;bot.push(P(Math.cos(a)*.37,y0,Math.sin(a)*.4));top.push(P(Math.cos(a)*.4,y1,Math.sin(a)*.42));}
  let li=0,ri=0;for(let i=0;i<N;i++){if(bot[i][0]<bot[li][0])li=i;if(bot[i][0]>bot[ri][0])ri=i;}
  const arc=(ring)=>{const q=[];for(let k=0;k<=N;k++){const i=(ri+k)%N;q.push(ring[i]);if(i===li)break;}return q;};
  const fb=arc(bot),ft=arc(top);const body=pS([...fb,...ft.slice().reverse()],.4),F={d:0,h:0,v:0,i:0,r:0,flat:1,ao:.18};fl(c,body,gc,F);
  const tl=pS(top,.6);fl(c,tl,mixh(gc,'#5a3a10',.35),F);
  c.fillStyle=mixh(gc,'#000000',.1);for(let i=0;i<N;i+=2){const p=top[i];if(p[2]<-.05)continue;c.beginPath();c.moveTo(p[0]-s*.028,p[1]+s*.004);c.lineTo(p[0],p[1]-s*.06);c.lineTo(p[0]+s*.028,p[1]+s*.004);c.closePath();c.fill();}
  // пурпурная лента с жемчугом
  c.save();c.clip(body);c.lineCap='butt';const band=[];for(let i=0;i<=N;i++){const a=i/N*TAU;band.push(P(Math.cos(a)*.38,-.3,Math.sin(a)*.41));}
  c.strokeStyle=o.crownBand||'#5a2a6a';c.lineWidth=s*.07;c.beginPath();let on=0;for(const p of band){if(p[2]<-.02){on=0;continue;}on?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);on=1;}c.stroke();
  c.fillStyle='#f4ead6';for(let i=0;i<N;i+=2){const p=band[i];if(p[2]<.05)continue;c.beginPath();c.arc(p[0],p[1],s*.017,0,TAU);c.fill();}c.restore();}
function laurel5(c,P,s,yaw,back){const leaf=(p,ang,L,W,col)=>{c.save();c.translate(p[0],p[1]);c.rotate(ang);c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(L*.5,-W,L,0);c.quadraticCurveTo(L*.5,W,0,0);c.closePath();c.fillStyle=col;c.fill();
    c.strokeStyle=rgba('#6a4a10',.45);c.lineWidth=Math.max(.5,W*.18);c.beginPath();c.moveTo(L*.1,0);c.lineTo(L*.85,0);c.stroke();c.restore();};
  const ring=a=>P(Math.cos(a)*.37,-.27+.02*Math.cos(a*2),Math.sin(a)*.41);
  for(const sd of [1,-1])for(let i=0;i<12;i++){const u=i/11,a=-Math.PI/2+sd*u*Math.PI*.96,p=ring(a),q=ring(a+sd*.12);if(p[2]<-.04&&!back)continue;
    const ang=Math.atan2(q[1]-p[1],q[0]-p[0]);leaf(p,ang-.55,s*.085,s*.03,i%2?'#d6b04a':'#b98e2e');leaf(p,ang+.55,s*.085,s*.03,i%2?'#b98e2e':'#d6b04a');}}

/* ---------- бюст (03.12, Gemini: «вырез платья с голыми плечами и шишками», «пластиковые градиенты») ----------
   Шея, трапеции, плечи с дельтами и грудь — один объём по сечениям (без отдельных трубок рук — от них были «шишки» на углах).
   Одежда — участок той же поверхности от основания шеи вниз: туника и панцирь закрывают плечи до самой шеи, рукава — по бокам,
   ниже рукава видна рука. Свет — матовый: ровные цвета, одна мягкая тень по краю силуэта (formFlat). */
// y, полуширина, грудь вперёд, спина назад, —, сдвиг центра назад (в долях высоты головы)
const BODY5=[[.26,.235,.2,.21,0,-.02],[.4,.24,.2,.22,0,-.03],[.52,.25,.205,.23,0,-.04],[.6,.3,.21,.24,0,-.06],[.68,.44,.23,.27,0,-.08],[.76,.6,.27,.31,0,-.1],
  [.84,.7,.31,.33,0,-.11],[.94,.76,.38,.37,0,-.11],[1.1,.77,.44,.4,0,-.1],[1.35,.75,.46,.41,0,-.09],[1.65,.71,.44,.39,0,-.08],[1.98,.67,.42,.37,0,-.08]];
function bodyOutline5(P,lv,y0,sc=1){const Ls=[],Rs=[];for(const [y,w,f,b,,z0] of lv){if(y<y0)continue;let L=null,R=null;for(let i=0;i<40;i++){const a=i/40*TAU,xx=w*Math.cos(a)*sc,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*sc+z0,p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}Ls.push(L);Rs.push(R);}return [...Rs,...Ls.reverse()];}
function body5Surf(y,a,th=1){const [,w,f,b,,z0]=hd5Lerp(BODY5,cl(y,.26,1.98)),sa=Math.sin(a);return [w*Math.cos(a)*th,y,(sa>0?f:b)*sa*th+z0];}
function bust5(c,x,y,s,t,o={}){
  // цельный бюст: плоские цвета в один слой, одна мягкая тень по краю силуэта, без бликов и цилиндрических градиентов
  if(!o.raw&&!window.FLAT5&&!o.shaded&&typeof formFlat==='function'){const q=Object.assign({},o,{raw:1});const YE0=Math.max(2.05,o.yEnd||0);formFlat(c,[x-s*1.45,y-s*1.25,x+s*1.45,y+s*(YE0+.05)],g=>bust5(g,x,y,s,t,q),Object.assign({d:0,h:0,v:0,i:.3,r:0,ib:s*.07,id:s*.035,ao:.2,aoBlur:Math.max(1,s*.025),aoOff:s*.012,fade:o.fade===false?null:[y+s*(YE0-.55),y+s*YE0]},o.light||{}));return;}
  const YE=Math.max(2.05,o.yEnd||0),BL=YE>2.05?BODY5.concat([[YE,.67,.42,.37,0,-.08]]):BODY5,br=Math.sin(t*1.9+(o.ph||0))*s*.006,yaw=o.yaw||0,by=o.bodyYaw??yaw*.45,PB=hd5P(x,y+br,s,by,o.bodyPitch??-.06,0),cbY=Math.cos(by);
  let sk=o.marble?(o.stone||'#d9d2c4'):(o.skin||'#d6a07a');if(o.pale)sk=mixh(sk,'#b9c4d4',o.pale*.55);if(o.frost)sk=mixh(sk,'#a9bcd6',o.frost*.4);
  const F0={d:0,h:0,v:0,i:0,r:0,flat:1};
  // плащ за спиной (если есть) — задние и передние грани участка на спине, до тела
  if(o.cloak&&!o.marble){const CP=hd5Patch(PB,(yy,a)=>body5Surf(yy,a,1.07),a=>Math.sin(a)<-.05?.66:9,()=>YE,{n:64,k:8});c.save();c.fillStyle=mixh(o.cloak,'#000000',.25);if(CP.B.n)c.fill(CP.B);c.restore();if(CP.F.n)fl(c,CP.F,o.cloak,Object.assign({},F0,{ao:.15}));}
  const body=pS(bodyOutline5(PB,BL,0),.8);fl(c,body,sk,Object.assign({},F0,{ao:.15}));
  // тень от головы на шею — по линии челюсти
  const PH=hd5P(x,y+br*.5,s,yaw,o.pitch??-.08,o.tilt||0),jaw=[[-.29,.33],[-.23,.42],[-.14,.48],[0,.505],[.14,.48],[.23,.42],[.29,.33]].map(([a,b])=>PH(a,b,hd5Z(a,b)));
  c.save();c.clip(body);c.fillStyle=rgba(o.marble?'#4a4a52':'#3a1420',.38);c.beginPath();jaw.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=jaw.length-1;i>=0;i--)c.lineTo(jaw[i][0],jaw[i][1]+s*.1);c.closePath();c.filter=`blur(${Math.max(1,s*.022)}px)`;c.fill();c.filter='none';c.restore();
  // одежда: туника/панцирь от основания шеи; рукава по бокам до локтевой трети, ниже — рука
  const bodyC=o.marble?sk:(o.body==='cuir'?(o.cuir||'#c9963e'):o.body==='robe'?(o.robe||'#6a2a6a'):o.body==='toga'?(o.toga||'#efe8dc'):(o.lino||'#efe6d4'));
  const sleeveC=o.marble?sk:(o.body==='robe'?(o.sleeves||o.robe||'#6a2a6a'):o.body==='toga'?(o.toga||'#efe8dc'):(o.tun||'#b81e2a')),longSl=o.body==='robe'||o.body==='toga';
  const neck=a=>{const z=Math.sin(a);if(o.body==='toga')return z>0?lp(.63,.7,z*z):.61;return z>0?lp(.61,o.body==='robe'?.645:.67,Math.pow(z,2.2)):.61;};
  const isArm=a=>Math.abs(Math.cos(a))>.86,cs=th=>(yy,a)=>body5Surf(yy,a,th);
  const torso=hd5Patch(PB,cs(1.012),a=>isArm(a)&&!longSl?9:neck(a),()=>YE,{n:72,k:12});
  const sleeve=longSl?null:hd5Patch(PB,cs(1.018),a=>Math.abs(Math.cos(a))>.8?.7:9,()=>1.24,{n:72,k:8});
  if(torso.F.n)fl(c,torso.F,bodyC,Object.assign({},F0,{ao:.12}));
  if(sleeve&&sleeve.F.n)fl(c,sleeve.F,sleeveC,Object.assign({},F0,{ao:.12}));
  // ворот: тонкая кайма по краю выреза
  if(!o.marble&&torso.F.n){const q=[];for(let i=0;i<=48;i++){const a=i/48*TAU;if(isArm(a)&&!longSl){q.push(null);continue;}const p=PB(...body5Surf(neck(a)+.012,a,1.014)),n=Math.sin(a)*cbY;q.push(n>-.15?p:null);}
    c.save();c.strokeStyle=o.body==='cuir'?mixh(bodyC,'#3a2410',.4):mixh(bodyC,'#000000',.18);c.lineWidth=s*.022;c.lineCap='round';c.beginPath();let on=0;for(const p of q){if(!p){on=0;continue;}on?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);on=1;}c.stroke();c.restore();}
  if(torso.F.n){c.save();c.clip(torso.F);
    if(o.body==='lino'&&!o.marble){const band=hd5Patch(PB,cs(1.02),a=>isArm(a)?9:1.58,a=>isArm(a)?0:1.64,{n:72,k:2});if(band.F.n){c.fillStyle=o.trim||'#b81e2a';c.fill(band.F);}}
    if(o.scale&&!o.marble){for(let r=0;r<11;r++)for(let i=-12;i<=12;i++){const u=i/12*Math.PI/2+(r%2)*.06,p=PB(Math.sin(u)*.98,.92+r*.09,Math.cos(u)*.46-.1);if(p[2]<0)continue;c.fillStyle=mixh(bodyC,'#000000',.08+.06*((i+r)%2));c.beginPath();c.arc(p[0],p[1],s*.05,0,Math.PI);c.fill();}}
    if(o.body==='robe'&&!o.marble){const st=hd5Patch(PB,cs(1.03),a=>Math.abs(a-Math.PI/2)<.17?.66:9,()=>YE,{n:96,k:6});if(st.F.n){c.fillStyle=o.trim||'#d6a43a';c.fill(st.F);for(let i=0;i<5;i++){const p=PB(0,.95+i*.2,.47);if(p[2]<0)continue;c.fillStyle=rgba('#f6e2a0',.85);c.beginPath();c.arc(p[0],p[1],s*.028,0,TAU);c.fill();}}}
    if(o.body==='toga'&&!o.marble){c.strokeStyle=rgba('#7a6a50',.24);c.lineWidth=s*.02;for(let i=0;i<5;i++){const a=PB(-.92+i*.1,.85,.22),b=PB(.5,1.95,.42);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),lp(a[1],b[1],.35),b[0],b[1]);c.stroke();}}
    if(o.marble){c.strokeStyle=rgba('#7a746a',.28);c.lineWidth=s*.016;for(let i=0;i<5;i++){const a=PB(-.92+i*.12,.86,.22),b=PB(.6,1.95,.42);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),lp(a[1],b[1],.3),b[0],b[1]);c.stroke();}}
    c.restore();}
  // руки: мягкая складка-тень по границе торса и руки с обеих сторон
  {const ab=Math.acos(.8),z0=PB(0,1.4,0)[2];c.save();c.clip(body);c.filter=`blur(${Math.max(.6,s*.012)}px)`;c.lineCap='round';c.strokeStyle=rgba(o.marble?'#4a4a52':'#2a1020',.3);c.lineWidth=s*.03;
    for(const a of [ab,Math.PI-ab,-ab,-(Math.PI-ab)]){const fac=PB(Math.cos(a),1.4,Math.sin(a))[2]-z0;if(fac<.12)continue;c.beginPath();for(let i=0;i<=10;i++){const yy=lp(.98,Math.min(YE,3.2),i/10),p=PB(...body5Surf(yy,a,1.03));i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);}c.stroke();}c.restore();}
  if(o.cloak&&!o.marble){const pin=PB(.6,.82,.3);if(pin[2]>0){c.fillStyle='#e3b040';c.beginPath();c.arc(pin[0],pin[1],s*.055,0,TAU);c.fill();c.fillStyle='#a8742e';c.beginPath();c.arc(pin[0],pin[1],s*.025,0,TAU);c.fill();}}
  return face5(c,x,y+br*.5,s,t,o);}
