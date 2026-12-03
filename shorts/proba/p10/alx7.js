"use strict";
/* «Александр» v7 (03.12, ночь; Андрей: «делай всё», протокол Gemini: этап 0 + акты по 25 с с листами кадров).
   Поверх v6 (alx6.js). Здесь — только то, что меняется в v7:
   этап 0: субтитры (пробелы, несказанные слова читаемые, обводка, ниже лиц), без кругов-боке, облака слоями,
           камера дышит в каждой сцене, тряска на ударах; конь — морда к носу скругляется (alx7d.js вместо alx5d.js).
   акты: сцены по списку разбора — ниже, по времени. */

/* ---------- этап 0 · небо: без кругов-боке, облака слоями ---------- */
bokeh3=function(){};
const sky3_6=sky3;
sky3=function(c,t,o){sky3_6(c,t,o);if(o.clouds===0||o.noCl)return;const hy=o.hy,sx=o.sx??800,sy=o.sy??hy-10,seed=(o.seed||0)*7.3+1.7;
  c.save();
  // две гряды облаков у горизонта и одна выше: светлые верхушки к солнцу, тёмное низкое брюхо
  for(const [yb,sz,n,al,v] of [[hy*.86,1,7,.5,3],[hy*.66,.8,6,.38,5],[hy*.42,.62,5,.26,7]]){
    for(let i=0;i<n;i++){const s=sz*(150+H1(i*3.1+seed+yb)*170),x=((H1(i*7.7+seed+yb*.01)*1.3-.15)*W+t*v*(1+H1(i)))%(W+500)-250,y=yb+(H1(i*5.3+seed)-.5)*hy*.06;
      const d=Math.hypot(x-sx,y-sy),lit=cl(1-d/900,0,1);
      c.globalCompositeOperation='source-over';c.globalAlpha=al*(.6+.4*(1-lit));c.fillStyle='rgba(70,26,60,.55)';
      c.beginPath();for(let j=0;j<5;j++){const ox=(j-2)*s*.42,r=s*(.28+.16*H1(i*9+j));c.ellipse(x+ox,y-r*.25,r,r*.42,0,0,TAU);}c.fill();
      c.globalCompositeOperation='screen';c.globalAlpha=al*(.35+.65*lit);c.fillStyle=`rgba(255,${190+Math.round(40*lit)},${150+Math.round(50*lit)},.55)`;
      c.beginPath();for(let j=0;j<5;j++){const ox=(j-2)*s*.42,r=s*(.28+.16*H1(i*9+j));c.ellipse(x+ox,y-r*.42,r*.86,r*.26,0,0,TAU);}c.fill();}}
  c.restore();};

/* ---------- этап 0 · субтитры ---------- */
sub3=function(c,ws,o={}){if(!ws.length)return;c.save();reset(c);font(c,{f:'O',w:700,s:o.s||118,ls:0});const sp=c.measureText(' ').width*1.05;
  const m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,(o.max||940)/tot);
  c.translate(540,o.y||1460);c.scale(sc,sc);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.miterLimit=2;
  for(let i=0;i<ws.length;i++){const w=ws[i],pop=w.on?1+.08*Math.exp(-w.age*14)*Math.cos(w.age*20):1;c.save();c.translate(x+m[i]/2,0);c.scale(pop,pop);c.translate(-m[i]/2,0);
    c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=26;c.shadowOffsetY=8;c.strokeStyle='rgba(16,6,4,.96)';c.lineWidth=17;c.strokeText(w.t,0,4);c.shadowColor='rgba(0,0,0,0)';
    if(!w.on){c.fillStyle='#8f8a86';c.fillText(w.t,0,4);}
    else if(w.acc){c.fillStyle=LG(c,0,-50,0,55,[[0,'#ffd38a'],[.45,'#ff9a3a'],[1,'#ff6418']]);c.fillText(w.t,0,4);}
    else{c.fillStyle=LG(c,0,-50,0,55,[[0,'#ffffff'],[.6,'#fff8f0'],[1,'#e8dccf']]);c.fillText(w.t,0,4);}
    c.restore();x+=m[i]+sp;}c.restore();};
// высота субтитров по сценам (лицо не закрывать); по умолчанию 1460
const SUBY={gens:1640,hand:1640,gens2:1640,eyes:1660,philip:1690,pella:1640,darius:1650,darius2:1650,death:1640,caesar:1700,final:1690,knot:1640,cut:1640};

/* ---------- этап 0 · камера: дышит в каждой сцене, тряска на ударах ---------- */
// удары: [время, сила px, длительность с]
const KICK=[[10.55,16,.35],[11.12,16,.35],[11.7,16,.35],[12.25,14,.35],[53.55,22,.45],[71.65,8,.4],[72.6,10,.5],[80.35,10,.6],[85.9,12,.5],[87.0,16,.6],[122.36,10,.35],[124.42,18,.5]];
const SHAKE=[[77.0,80.25,5]];// постоянная тряска: [от, до, px]
function shake7(t){let a=0;for(const [t0,p,d] of KICK){const u=(t-t0)/d;if(u>=0&&u<1)a=Math.max(a,p*Math.pow(1-u,2));}for(const [a0,a1,p] of SHAKE)if(t>=a0&&t<a1)a=Math.max(a,p);
  return [Math.sin(t*61.3)*a+Math.sin(t*23.1)*a*.4,Math.cos(t*53.7)*a*.8+Math.cos(t*19.3)*a*.3];}
const BREATHE_OFF=new Set(['wedge','tactic','scatter','final','rules','route','empire']);// у этих своя камера

CLIP.draw=(c,t,i)=>{reset(c);let si=0;while(si<S3.length-1&&t>=S3[si+1].t0)si++;const S=S3[si],lt=t-S.t0,k=cl(lt/(S.t1-S.t0));PST={};
  c.save();const [jx,jy]=shake7(t);c.translate(jx,jy);
  if(!BREATHE_OFF.has(S.d)){const z=1.025+.045*eio(k),dx=Math.sin(t*.37+si)*8,dy=Math.cos(t*.29+si*1.7)*6;c.translate(540+dx,960+dy);c.scale(z,z);c.translate(-540,-960);}
  (D4[S.d]||D3[S.d])(c,t,lt,k);c.restore();reset(c);// D4-сцены берём из D4 — там правки v7
  const P=PST;if(P.bloom)bloom3(c,P.bloom*.85);if(P.sun&&P.rays)rays3(c,P.sun[0],P.sun[1],P.rays,{r:P.raysR??170});if(P.raysAt&&P.rays)rays3(c,P.raysAt[0],P.raysAt[1],P.rays,{r:260});
  if(P.sun&&P.flare)flare3(c,P.sun[0],P.sun[1],P.flare*.6,t);
  if(P.motes)motes3(c,t,P.motes,si*7+1,'#ffe2b0',.9);
  vig3(c);grade3(c,...(P.grade||['#ff9a5a',.06]));
  if(t<.5){c.fillStyle=`rgba(0,0,0,${1-eo(t/.5)})`;c.fillRect(0,0,W,H);}
  {const h0=S.h||['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ'];hud3(c,t,PST.hudR?[h0[0],PST.hudR,h0[2]]:h0);}
  {let ci=0;for(let j=0;j<S.ch.length;j++)if(t>=S.ch[j].t0-.03)ci=j;if(!(S.ns&&S.ns.includes(ci)))sub3(c,subsAt(S,t),{s:118,y:PST.subY||SUBY[S.d]||1460});}
  grain(c,i||0,.055);};
// таймер внизу — настоящее время ролика (было +20 с)
hud3=(new Function('return '+hud3.toString().replace('Math.floor(t)+20','Math.floor(t)')))();

/* =============== АКТ 1 · 0:00–0:25 =============== */
// плащ: ширина задаётся (CAPEW), чтобы руки со спины были видны
let CAPEW=1;
const cape6_6=cape6;
cape6=function(c,J,pr,k,col,t,ph,len,pass){if(CAPEW===1)return cape6_6(c,J,pr,k,col,t,ph,len,pass);
  const sv=J.shL,sr=J.shR,mid=v3lerp(sv,sr,.5),f=CAPEW,J2=Object.assign({},J,{shL:v3lerp(mid,sv,f),shR:v3lerp(mid,sr,f)});return cape6_6(c,J2,pr,k,col,t,ph,len,pass);};
// 0:00 — Александр со спины до колен: плечи, руки, меч у бедра, белые перья, без огромного гребня; камера отъезжает
function heroBack7(c,x,gy,k,t){const P=p5stand({});P.lean=.01*Math.sin(t*1.3);P.hYaw=.1*Math.sin(t*.5);
  P.handL=[-.02,-.86,-.27];P.handR=[.03,-.88,.27];P.elbL=[-.06,0,-.22];P.elbR=[-.06,0,.22];
  const C=Object.assign({},COS6.alex,{crest:null,cape:'#9e1622'});CAPEW=.62;man6(c,x,gy,k,Math.PI/2-.1,P,C,{t,ph:1,capeL:.78});CAPEW=1;}
D3.hero=(c,t,lt,k)=>{const hy=1018,sx=1012,sy=hy-30;setL(1,-.2,'#ffc98a','#2c1236');const z=lp(1.16,1,eio(k));
  c.save();c.translate(560,1150);c.scale(z,z);c.translate(-560,-1150);
  vista(c,t,{hy,sx,sy,sr:1.1,bh:34,bhz:.3,nf:120,beams:[[-.62,.05,.22],[-.36,.035,.15],[-.08,.06,.12]],by0:430,by1:800,birds:8});
  heroBack7(c,420,2060+Math.sin(t*1.3)*2,760,t);
  c.restore();
  PST={sun:[sx,sy],bloom:.3,rays:.55,flare:.5,motes:46};};

// перья шлема крупнее и вверх (видны со спины и в профиль)
helmFeather5=function(c,P,s,o,sd){const sp=[[.45,-.27,.1],[.47,-.34,-.14],[.43,-.43,-.42],[.34,-.48,-.7]],w=[.03,.08,.07,.026],pts=sp.map(q=>P(sd*q[0],q[1],q[2]));
  const Lf=[],Rf=[];for(let i=0;i<pts.length;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,ww=w[i]*s;Lf.push([pts[i][0]+nx*ww,pts[i][1]+ny*ww]);Rf.push([pts[i][0]-nx*ww,pts[i][1]-ny*ww]);}
  const e=pts.length-1,fp=pS([pts[0],...Lf.slice(1),[pts[e][0]+(pts[e][0]-pts[e-1][0])*.35,pts[e][1]+(pts[e][1]-pts[e-1][1])*.35],...Rf.slice(1).reverse()],.9);fl(c,fp,o.wings||'#f3eee6',{d:0,h:0,v:0,i:0,r:0,flat:1,ao:.12});
  if(s>90){c.save();c.clip(fp);c.strokeStyle=rgba('#a8988a',.4);c.lineWidth=s*.005;for(let i=1;i<9;i++){const u=i/9,k=Math.min(pts.length-2,Math.floor(u*3)),f=u*3-k,p=[lp(pts[k][0],pts[k+1][0],f),lp(pts[k][1],pts[k+1][1],f)];c.beginPath();c.moveTo(p[0]-s*.045,p[1]+s*.02);c.lineTo(p[0],p[1]);c.lineTo(p[0]+s*.045,p[1]+s*.02);c.stroke();}c.restore();}};

// знамя македонцев: красное с золотой звездой, поднимается (u 0→1)
function banner7(c,x,y,w,t,u,ph){if(u<=0)return;const h=w*.78;c.save();c.translate(x,y);c.scale(1,eo(cl(u)));c.translate(-x,-y);flag3(c,x,y,w,h,t,'#a8161e',{star:'#f2c040',ph,pole:w*3.4,amp:.12});c.restore();}
// 0:01.6 — отъезд: строй ровный, Александр в центре крупнее и свободен, знамёна поднимаются на отъезде
D3.spears=(c,t,lt,k)=>{const hy=905,sx=1000,sy=hy-24;setL(1,-.2,'#ffc98a','#2c1236');const z=lp(2.4,1,eo(cl(lt/.34)))+.03*k;
  c.save();c.translate(612,1300);c.scale(z,z);c.translate(-612,-1300);
  vista(c,t,{hy,sx,sy,bh:30,nf:110,beams:[[-.58,.045,.2],[-.3,.03,.14]],by0:380,by1:760});
  for(const [x,y,w,d] of [[150,1150,90,.25],[960,1170,100,.35],[330,1250,120,.15],[820,1240,130,.3]])banner7(c,x,y,w,t,(lt-d)/.45,x*.01);
  gshLong(c,612,1500,110,320,.45,-30);
  for(const [y,s,dx,off] of [[1300,.34,76,0],[1380,.44,96,38],[1470,.56,118,10],[1580,.7,146,60]])for(let x=-40+off;x<W+60;x+=dx){if(Math.abs(x-612)<230)continue;solBack(c,x+(H1(x*.7+y)-.5)*8,y,s,t,{ph:x*.01});}
  heroBack(c,612,1300,.34,t);
  lay(c,g=>{for(const [x,y,s] of [[60,1960,1.25],[1010,1970,1.25]])solBack(g,x,y,s,t,{ph:x*.04});},8,{k:'SPF7',tint:'rgba(60,26,24,1)',ta:.4});
  c.restore();
  lay(c,g=>{for(const [x,a,l,w] of [[92,-.035,1900,9],[205,.02,2100,10],[910,.03,1500,6]])spear3(g,x,2000,l,a,w,{});},2.2);
  PST={sun:[sx,sy],bloom:.3,rays:.5,flare:.45,motes:40};};
// 0:02.7 — войско сверху: знамёна крупнее и больше
const D3army6=D3.army;
D3.army=(c,t,lt,k,o={})=>{D3army6(c,t,lt,k,Object.assign({},o,{nc:1}));const hy=735,G=gcam({hy,f:900+60*k,hc:14,z0:lt*1.4});
  for(const [X,Z,ph] of [[-9,40,.3],[8,36,1.1],[-1,58,2.2],[12,64,.7],[-14,62,1.6],[4,48,2.9]]){const [x,y,s]=G.P(X,Z);if(y<hy)continue;flag3(c,x,y-5.6*s,1.7*s,1.25*s,t,'#a8161e',{star:'#f2c040',ph,pole:5.6*s});}
  if(!o.nc){const n=Math.round(lp(20063,40000,eo(cl((lt-.1)/1.45))));gold3(c,fmt(n),540,466,168,{glint:cl((lt-.2)/1.2),k:lp(.92,1,eo(cl(lt/.3))),a:cl(lt/.15)});
    tag3(c,'ВОИНОВ ЗА СПИНОЙ',540,592,{s:24,a:cl((lt-.2)/.2),col:'#ffd27a'});}};
// 0:04.5 — «а перед тобой»: на горизонте тёмная стена войска со слонами и знамёнами, барханы спереди
D3.plain=(c,t,lt,k)=>{const hy=980,sx=-140,sy=hy-40;setL(-1,-.2,'#ffc08a','#2c1236');c.save();c.translate(0,-30*eio(k));
  vista(c,t,{hy,sx,sy,sr:1.2,bh:44,bhz:.32,nf:170,beams:0,beamA:0,by0:300,by1:800,birds:9,clouds:14,seed:4});
  lay(c,g=>{for(const [x,s,ph,dy] of [[170,.085,.1,6],[520,.1,.6,14],[880,.09,.3,4],[330,.07,.9,-2],[720,.075,.4,0]])elephantW(g,x,hy+dy,s,t,t*.5+ph*4,{low:1});},1.0,{k:'PLE',tint:'rgba(60,24,40,1)',ta:.75});
  c.save();for(let i=0;i<4;i++){const y0=hy+140+i*170,a=.18+i*.08;c.fillStyle=`rgba(${120-i*20},${60-i*10},${50-i*8},${a})`;c.beginPath();c.moveTo(-50,y0);for(let x=-50;x<=W+50;x+=60)c.lineTo(x,y0+Math.sin(x*.006+i*2.1)*26*(1+i*.5));c.lineTo(W+50,H+50);c.lineTo(-50,H+50);c.closePath();c.fill();}c.restore();
  c.restore();PST={sun:[60,sy],bloom:.28,rays:.25,flare:0,motes:36};};
// Бессмертные — вполоборота навстречу, длинные копья выше голов
persF=function(c,x,y,h,t,o={}){const v=o.v||0,u=h/100,pal=o.pal||PRC,sa=(o.sa??0)*.4+Math.sin(t*1.1+v*2)*.01,hx=x-6*u,hy=y-58*u,L=175*u;
  c.save();c.lineCap='round';c.strokeStyle='#2a1a10';c.lineWidth=Math.max(1,2.4*u);c.beginPath();c.moveTo(hx-Math.sin(sa)*30*u,hy+Math.cos(sa)*30*u);c.lineTo(hx+Math.sin(sa)*L,hy-Math.cos(sa)*L);c.stroke();
  const tx=hx+Math.sin(sa)*L,ty=hy-Math.cos(sa)*L;c.fillStyle='#ece0c4';c.beginPath();c.moveTo(tx+Math.sin(sa)*11*u,ty-Math.cos(sa)*11*u);c.lineTo(tx+2.6*u,ty);c.lineTo(tx-2.6*u,ty);c.closePath();c.fill();c.restore();
  const P=p5stand({});P.handR=[.18,-1.06,.18];P.handL=[.24,-1.0,-.12];manSpr(c,'pf7'+(v%6)+(pal===PRC?'c':'i'),x,y,h,-Math.PI/2-.78+((v%5)-2)*.05,P,persC(v,pal),{});
  if(o.shield&&h>14){const sx=x-20*u,sy=y-55*u,r=20*u;c.save();c.translate(sx,sy);c.scale(.62,1);fl(c,pE(0,0,r,r),v%2?'#c8a04a':'#a8783a',{d:0,h:0,v:0,i:.25,r:0,ib:Math.max(1,r*.18),id:Math.max(.6,r*.08)});c.restore();}};
// 0:05.1 — без пурпурных полотнищ на переднем плане: знамёна — на среднем плане
const D3enemy6=D3.enemy;
D3.enemy=(c,t,lt,k)=>{const lay0=lay;lay=function(c2,fn,b,o){if(o===undefined&&b===1.2)return;return lay0(c2,fn,b,o);};try{D3enemy6(c,t,lt,k);}finally{lay=lay0;}
  const hy=1010,G=gcam({hy,f:1000,hc:2.3,z0:lt*.62,x0:lt*.25});for(const [X,Z,w,ph,col] of [[-7,11,1.4,.6,'#5a2a8a'],[6,10,1.5,1.4,'#c89a2a']]){const [x,y,s]=G.P(X,Z);flag3(c,x,y-5*s,w*s,w*.72*s,t,col,{star:'#f2c040',ph,pole:5*s});}};
// 0:07 — орда: слоны разного размера и шага в глубине, без пурпурных полос внизу
D3.horde=(c,t,lt,k)=>{const hy=905,sx=540,sy=hy-24;setL(0,-1,'#ffc08a','#2c1236');const z=1+.07*k,T=hordeTex(),cut=200;
  c.save();c.translate(540,hy);c.scale(z,z);c.translate(-540,-hy);
  vista(c,t,{hy,sx,sy,sr:1.15,band:0,beams:0,beamA:0,by0:250,by1:700,birds:8,seed:6,nTex:0});
  const ox=-360+Math.sin(t*.5)*6;c.drawImage(T,0,0,1800,cut,ox,hy-4,1800,cut);
  lay(c,g=>{for(const [x,yy,s,ph] of [[120,hy+40,.07,0],[330,hy+34,.06,.4],[560,hy+46,.08,.8],[760,hy+38,.065,.2],[960,hy+44,.075,.6],[440,hy+90,.11,.3],[880,hy+100,.12,.9]])elephantW(g,x,yy,s,t,t*.5+ph*3,{low:1});},.8,{k:'HE7',tint:'rgba(40,18,36,1)',ta:.7});
  c.drawImage(T,0,cut,1800,820-cut,ox,hy-4+cut,1800,820-cut);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy-30,0,hy+300,[[0,'rgba(255,190,140,.5)'],[1,'rgba(255,160,120,0)']]);c.fillRect(0,hy-30,W,330);c.restore();
  c.fillStyle=LG(c,0,hy+300,0,hy+820,[[0,'rgba(20,8,14,0)'],[1,'rgba(20,8,14,.75)']]);c.fillRect(0,hy+300,W,520);
  c.restore();
  lay(c,g=>{for(const [x,a] of [[200,.02],[870,-.03]])spear3(g,x,1990,800,a,13,{col:'#140c0c'});},9,{k:'HN7'});
  const n=Math.round(lp(231200,249999,eo(cl((lt-.05)/1.0))));gold3(c,'≈'+fmt(n),540,452,156,{glint:cl((lt-.1)/1),a:cl(lt/.15)});
  tag3(c,'ВОИНОВ · АРМИЯ ДАРИЯ',540,574,{s:24,a:cl((lt-.15)/.2),col:'#ffd27a'});
  PST={sun:[sx,sy],bloom:.26,rays:.5,flare:.3,motes:30};};
// руки: в старых позах «вперёд/к поводьям/тянется» записано отрицательным углом — это рука за спиной. Разворачиваем вперёд.
const p3to5_6=p3to5;
p3to5=function(P3,s){if(P3._noflip)return p3to5_6(P3,s);const Q=Object.assign({},P3);for(const sd of ['L','R'])if(Q['sh'+sd]<-.45)Q['sh'+sd]=-Q['sh'+sd];return p3to5_6(Q,s);};
// всадник: на вздыбленном коне ложится к шее, руки держат поводья (линии к удилам), подол мягкий (alx7b)
riderF=function(c,R,x,y,s,dir,t,o={}){if(!R||!R.saddle)return;const S=R.saddle,P=p5stand({}),pit=R._pit||0,ca=Math.cos(-pit*.35),sa=Math.sin(-pit*.35),rot=(dx,dy)=>[dx*ca-dy*sa,dx*sa+dy*ca];
  const so=[-.05,-.17],pel=[S[0]+so[0],S[1]+so[1],0],at=(dx,dy,z)=>{const q=rot(dx,dy);return [pel[0]+q[0],pel[1]+q[1],z];};
  P.pel=pel;P.lean=(o.lean??.2)*.8+pit*.5;P.side=0;P.twist=0;P.footL=at(.17,.76,-.32);P.footR=at(.17,.76,.32);P.toeL=-.3+pit;P.toeR=-.3+pit;
  const hf=[pel[0]+.46+pit*.12,pel[1]-.4-pit*.08,0];P.handL=[hf[0],hf[1],-.1];P.handR=o.spear?(o.couch?[pel[0]+.24,pel[1]-.36,.26]:[pel[0]+.14,pel[1]-.7,.2]):[hf[0],hf[1],.1];P.hPitch=-.04-pit*.3;
  const r=man6(c,R._x,R._gy,R._k,R._yaw,P,COS6[o.cos||'alex'],{t,ph:o.ph||0,capeL:.78,noFarLeg:1,weapon:o.spear?{type:'spear',hand:'R',dir:o.sdir||[.35,-1,0],l:2.6,back:.3}:null});
  if(r&&r.J&&R.bit&&R.pr&&R._k>25){const b=R.pr(R.bit);c.save();c.strokeStyle='#2a1810';c.lineWidth=Math.max(1,R._k*.012);c.lineCap='round';
    for(const w of o.spear?[r.J.wrL]:[r.J.wrL,r.J.wrR]){const h=r.pr(w);c.beginPath();c.moveTo(h[0],h[1]);c.quadraticCurveTo((h[0]+b[0])/2,Math.max(h[1],b[1])+R._k*.06,b[0],b[1]);c.stroke();}c.restore();}};

// 0:08 — колесница: заметный стальной серп на оси (неподвижный, с бликом), пыль
const D3chariot6=D3.chariot;
D3.chariot=(c,t,lt,k)=>{D3chariot6(c,t,lt,k);const cx=600,cy=1450,s=2.25,hx=cx,hy=cy-68*s;
  c.save();c.translate(hx,hy);c.scale(-1,1);// серп торчит наружу от ступицы назад-вбок
  const bl=pS([[0,-10],[120,-24],[230,-58],[300,-110],[262,-60],[160,-6],[0,12]],.9);fl(c,bl,'#c8ccd4',{d:0,h:0,v:0,i:.2,r:0,ib:4,id:2});
  c.strokeStyle='rgba(255,255,255,.95)';c.lineWidth=5;c.lineCap='round';c.beginPath();c.moveTo(20,-12);c.quadraticCurveTo(190,-36,296,-106);c.stroke();
  const gl=(t*1.3)%1;c.fillStyle=`rgba(255,255,255,${.9*Math.sin(Math.PI*gl)})`;c.beginPath();c.arc(lp(30,280,gl),lp(-14,-90,gl*gl),10,0,TAU);c.fill();
  fl(c,pE(0,0,24,24),'#7a7f88',{d:0,h:0,v:0,i:.2,r:0});c.restore();
  c.save();for(let i=0;i<18;i++){const a=(t*1.9+i/18)%1,px=cx+200+a*700,py=cy-10-a*60,r=40+a*160;c.globalAlpha=(1-a)*.28;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(236,180,130,.9)'],[1,'rgba(236,180,130,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();};

// 0:12–0:15 — генералы: без мыла, головы склоняются друг к другу, шепчут
function gens7(c,t,lt,k,o){setL(.55,-.5,'#ffc890','#2a1432');const z=1+.04*k;c.save();c.translate(560,900);c.scale(z,z);c.translate(-560,-900);gensBg(c,t);
  const pk=o.pale,w=o.whisper||0;
  lay(c,g=>bust3(g,580,712,1.12,t,{beard:'blk',tun:'#2b4aa8',cloak:'#c97c3c',scale:1,plume:'#2a4aa0',pale:pk,look:o.look1||[0,0],ph:1.7,worry:.7}),.3,{k:'G17'});
  lay(c,g=>bust3(g,300+40*w,900,1.55,t,{beard:'gry',tun:'#5a2a4a',cloak:'#c97c3c',plume:'#4a2050',pale:pk,cl:o.cl||0,look:[.1+.5*w,.05*w],ph:3.4,worry:.8,rot:.13*w}),1.2,{k:'G27'});
  lay(c,g=>bust3(g,905-50*w,935,1.4,t,{beard:'blk',tun:'#2b4aa8',cloak:'#efe4d2',cloakLeft:1,plume:'#c86a2a',pale:pk,talk:o.talk||0,look:[-.25-.4*w,.05*w],ph:5.1,worry:.75,rot:-.15*w}),.4,{k:'G37'});
  c.restore();PST={bloom:.26,rays:0,flare:0,motes:18};}
D3.gens=(c,t,lt,k)=>gens7(c,t,lt,k,{pale:.15+.6*ss(.15,1,k),look1:[Math.sin(t*1.3)*.3,0]});
D3.gens2=(c,t,lt,k)=>gens7(c,t,lt,k,{pale:.82,cl:ss(.1,.3,k),whisper:ss(0,.35,k),talk:(Math.sin(t*16)*.5+.5)*.8*ss(0,.1,k),look1:[.4,.1]});

// 0:13.7 — вставка: рука генерала сжимает рукоять меча и дрожит
D3.hand=(c,t,lt,k)=>{setL(.5,-.6,'#ffc890','#2a1432');const z=1.02+.06*k,tr=2.6+3*k,jx=Math.sin(t*47)*tr+Math.sin(t*29)*tr*.5,jy=Math.cos(t*41)*tr*.6;
  c.save();c.translate(560,900);c.scale(z,z);c.translate(-560,-900);
  c.fillStyle=LG(c,0,0,W,H,[[0,'#2a1a26'],[.5,'#4a2a30'],[1,'#120a12']]);c.fillRect(-60,-60,W+120,H+120);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,820,560,0,900,[[0,'rgba(255,170,100,.4)'],[1,'rgba(255,120,80,0)']]);c.fillRect(0,0,W,H);c.restore();
  lay(c,g=>{g.fillStyle='#24305e';g.fillRect(0,1300,W,700);g.fillStyle='#8a5a2a';g.fillRect(0,1290,W,40);},12,{k:'HN7b'});
  c.translate(jx,jy);
  // ножны и меч: рукоять вертикально, крестовина, золотое навершие
  fl(c,pR(500,980,80,900,30),'#3a2416',{d:0,h:0,v:0,i:.3,r:0,ib:8,id:4});fl(c,pR(480,960,120,60,10),'#c08a34',{d:0,h:0,v:0,i:.3,r:0});
  fl(c,pR(470,900,140,40,14),'#c9963c',{d:0,h:0,v:0,i:.3,r:0});fl(c,pR(512,610,56,300,20),'#4a2a18',{d:0,h:0,v:0,i:.3,r:0});
  c.strokeStyle='rgba(255,220,160,.35)';c.lineWidth=4;for(let i=0;i<7;i++){c.beginPath();c.moveTo(514,640+i*38);c.lineTo(566,628+i*38);c.stroke();}
  fl(c,pE(540,590,46,40),'#d8a440',{d:0,h:0,v:0,i:.3,r:0});c.fillStyle='rgba(255,250,220,.7)';c.beginPath();c.ellipse(526,576,14,9,-.4,0,TAU);c.fill();
  // предплечье в рукаве и бронзовом наруче, кулак обхватывает рукоять
  const sk='#d2a07a',skD='#a8744e';
  fl(c,pS([[1120,1000],[1120,1320],[760,860],[700,700],[760,640]],.8),'#2b4aa8',{d:0,h:0,v:0,i:.3,r:0});
  fl(c,pS([[900,760],[1010,900],[850,980],[700,840],[690,720]],.8),'#b07a34',{d:0,h:0,v:0,i:.3,r:0});
  c.strokeStyle='rgba(60,30,10,.45)';c.lineWidth=5;c.beginPath();c.moveTo(790,720);c.lineTo(930,880);c.stroke();c.beginPath();c.moveTo(735,770);c.lineTo(880,920);c.stroke();
  fl(c,pS([[700,690],[740,840],[640,860],[470,820],[450,700],[520,640],[640,630]],.85),sk,{d:0,h:0,v:0,i:.3,r:0});
  c.strokeStyle=skD;c.lineWidth=6;c.lineCap='round';for(const [a,b] of [[[470,710],[620,700]],[[465,745],[625,740]],[[470,780],[625,778]],[[480,812],[615,812]]]){c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
  fl(c,pS([[520,650],[600,622],[660,660],[610,700],[530,690]],.8),mixh(sk,'#ffffff',.08),{d:0,h:0,v:0,i:.2,r:0});
  c.fillStyle='rgba(255,236,210,.35)';c.beginPath();c.ellipse(560,660,40,12,-.3,0,TAU);c.fill();
  c.restore();PST={bloom:.2,rays:0,flare:0,motes:22,subY:1640};};

// 0:15.7 — сначала подходит к коню и садится, потом дыбы
const D3rear6=D3.rear;
D3.rear=(c,t,lt,k)=>{const cut=1.15;if(lt>=cut)return D3rear6(c,t,lt,k);
  const hy=1060,sx=700,sy=hy-30;setL(.2,-.9,'#ffc08a','#2c1236');const G=gcam({hy});
  vista(c,t,{hy,sx,sy,sr:.85,bh:18,bhz:.25,beams:[[-.05,.05,.1]],beamA:.6,g:G,by0:300,by1:760,birds:5,seed:12});
  const P=hMix(HPOSE.stand,{FL:[.5+.4*Math.sin(t*7),-.4,-.2],na:-1.25,ha:.8},ss(.6,.9,lt/cut)),R0=hRig(P),s=4.4,x=540,gy=1420,y=gy-R0.ground*s;
  gshLong(c,x-20,gy,380,520,.5,40);
  const R=horseF(c,P,x,y,s,1,t,{blanket:'#c8282e'});const j=ss(.42,.78,lt);
  if(j<1){const k5=R._k,wx=lp(x-330,x-150,ss(0,.42,lt)),Pm=p5stand({});const C=COS6.alex;
    if(j<=0){const Pw=lt<.4?p5walk(lt,{v:1.1}):Pm;Pw.handR=[.42,-1.25,.12];man6(c,wx,gy,k5,0,Pw,C,{t,ph:1,capeL:.9});}
    else{c.save();const sp=R.pr(R.saddle),ax=lp(wx,sp[0]-k5*.1,j),ay=lp(gy,sp[1]+k5*.95,j)-Math.sin(Math.PI*j)*k5*.45;c.translate(ax-wx,ay-gy);
      const Pj=p5stand({});Pj.lean=.25+.3*j;Pj.footL=[.15+.25*j,-HB5.ank-.3*j,-.12];Pj.footR=[-.2+.6*j,-HB5.ank-.55*j,.18];Pj.handL=[.45,-1.2,-.1];Pj.handR=[.45,-1.2,.1];man6(c,wx,gy,k5,0,Pj,C,{t,ph:1,capeL:.9});c.restore();}}
  else riderF(c,R,x,y,s,1,t,{});
  PST={sun:[sx,sy],bloom:.14,rays:.4,flare:.3,motes:26};};

// 0:19 — Пелла: мальчик крупнее и ближе, тянет руку к коню (рука вперёд, а не назад)
const manC6=manC;
const D3pella6=D3.pella;
D3.pella=(c,t,lt,k)=>{manC=function(c2,P,s2,cos,t2,e){if(cos==='boy'){const f=1.5,P2=JSON.parse(JSON.stringify(P));const ox=P.pel[0],oy=1490;
    for(const key of ['pel','ankL','ankR'])P2[key]=[ox+(P[key][0]-ox)*f+60,oy+(P[key][1]-oy)*f];return manC6(c2,P2,s2*f,cos,t2,e);}return manC6(c2,P,s2,cos,t2,e);};
  try{D3pella6(c,t,lt,k);}finally{manC=manC6;}PST.subY=1700;};

// 0:22 — проезд: вместо ровной «решётки» — несколько наклонных копий с наконечниками
const D3ride6=D3.ride;
D3.ride=(c,t,lt,k)=>{const lay0=lay;lay=function(c2,fn,b,o){if(o&&o.k==='R3')return;return lay0(c2,fn,b,o);};try{D3ride6(c,t,lt,k);}finally{lay=lay0;}
  if(lt>=1.0&&lt<1.85)return;lay(c,g=>{for(let i=0;i<4;i++){const x0=((i*470-lt*800)%1880+1880)%1880-300;spear3(g,x0,2100,1900+H1(i)*300,(H1(i*3)-.5)*.16,11+H1(i)*6,{col:'#1e120c'});}},4,{k:'R3b'});};

/* =============== АКТ 2 · 0:25–0:55 =============== */
// свеча на переднем плане карт (как у них): тёплое пятно света, пламя дрожит
function candle7(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,-250,0,700,[[0,'rgba(255,190,110,.42)'],[1,'rgba(255,150,80,0)']]);c.fillRect(-700,-950,1400,1400);c.restore();
  fl(c,pR(-34,-210,68,260,10),'#efe2c8',{d:0,h:0,v:0,i:.3,r:0});c.fillStyle='rgba(255,255,240,.35)';c.fillRect(-26,-205,10,250);
  fl(c,pE(0,40,70,16),'#7a5028',{d:0,h:0,v:0,i:.2,r:0});
  const f=1+.12*Math.sin(t*13)+.06*Math.sin(t*29),fx=Math.sin(t*7)*4;c.fillStyle='rgba(255,170,60,.9)';c.beginPath();c.ellipse(fx,-250,16*f,42*f,0,0,TAU);c.fill();
  c.fillStyle='#fff3c0';c.beginPath();c.ellipse(fx,-242,8,22*f,0,0,TAU);c.fill();c.strokeStyle='#2a1a10';c.lineWidth=4;c.beginPath();c.moveTo(0,-210);c.lineTo(0,-226);c.stroke();c.restore();}

// 0:30.5 — Филипп: у Александра на лице шок после удара (брови, глаза, открытый рот)
const D4philip6=D4.philip;
D4.philip=(c,t,lt,k)=>{const hit=1.15,sh=ss(hit,hit+.3,lt),b0=bust3;bust3=function(c2,x,y,s,t2,o){if(o&&o.hair==='#e3b04a')o=Object.assign({},o,{fear:sh*.9,talk:sh*.55,worry:.2+.7*sh,look:[-.45+.1*sh,-.15]});return b0(c2,x,y,s,t2,o);};
  try{D4philip6(c,t,lt,k);}finally{bust3=b0;}};

// 0:33 — заговоры: камера ближе, Александр крупнее, тени сходятся к нему (без хоровода и висящего меча), круг раньше
D4.plots=(c,t,lt,k)=>{setL(.2,-1,'#8fb0ff','#05070f');c.fillStyle='#03050c';c.fillRect(0,0,W,H);const G=gcam({hy:520,f:1150,hc:3.4,z0:-lt*.35});
  for(let j=0;j<26;j++)for(let i=-12;i<12;i++){const X0=i*1.6,X1=X0+1.6,Z0=3+j*1.6,Z1=Z0+1.6,a=G.P(X0,Z0),b=G.P(X1,Z0),cc=G.P(X1,Z1),d=G.P(X0,Z1),f=cl(1-(Z0-3)/40);c.fillStyle=(i+j)%2?`rgba(24,38,80,${f})`:`rgba(10,16,40,${f})`;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(cc[0],cc[1]);c.lineTo(d[0],d[1]);c.closePath();c.fill();}
  const C=[0,9],[cx,cy,cs]=G.P(C[0],C[1]);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,cx,cy,0,520,[[0,'rgba(140,170,255,.38)'],[1,'rgba(100,130,255,0)']]);c.fillRect(cx-600,cy-700,1200,1100);c.restore();
  const ring=ss(1.5,2.0,lt),rr=lp(4.6,2.6,ss(2.0,3.4,lt));if(ring>0){c.save();c.strokeStyle=`rgba(230,40,40,${.95*ring})`;c.lineWidth=8;c.shadowColor='rgba(255,40,40,.9)';c.shadowBlur=20;c.beginPath();for(let i=0;i<=64;i++){const a=i/64*TAU,[x,y]=G.P(C[0]+Math.cos(a)*rr*ring,C[1]+Math.sin(a)*rr*ring);i?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();c.restore();}
  const sh=[];for(let i=0;i<7;i++){const a=i/7*TAU+.3,r=lp(6.2,2.9,ss(.6,3.3,lt)),X=C[0]+Math.cos(a)*r,Z=C[1]+Math.sin(a)*r;sh.push([Z,X,a]);}sh.push([C[1],C[0],-1]);sh.sort((a,b)=>b[0]-a[0]);
  for(const [Z,X,a] of sh){const [x,y,s]=G.P(X,Z),fs=s*1.75/380;if(a<0){gsh(c,x,y,60,12,.5);const P=poseStand(x,y,fs,{shR:-.1,elR:.1});manC(c,P,fs,'alexH',t,{});continue;}
    const lunge=ss(2.4,3.0,lt),P=poseStand(x,y,fs,{lean:.15+.25*lunge,shR:.9+.5*lunge,elR:.2,st:20});P._noflip=1;const face=X>C[0];
    if(face)mir(c,x,()=>manC(c,P,fs,'dark',t,{sword:'hand',swA:-.3+.4*lunge}));else manC(c,P,fs,'dark',t,{sword:'hand',swA:-.3+.4*lunge});}
  tag3(c,'ЗАГОВОРЫ',250,600,{s:18,col:'#ff6a6a',bc:'rgba(255,90,90,.6)',a:cl((lt-.2)/.3)*cl((1.6-lt)/.3)});
  tag3(c,'ПРЕДАТЕЛИ',540,480,{s:22,col:'#ff5a5a',bc:'rgba(255,80,80,.7)',a:cl((lt-1.3)/.3)*cl((2.3-lt)/.3)});
  tag3(c,'ПРОГНОЗ: НЕ ПРОТЯНЕТ И ГОДА',540,480,{s:20,col:'#ff5a5a',bc:'rgba(255,80,80,.7)',a:cl((lt-2.4)/.3)});
  PST={bloom:.2,motes:10,grade:['#3a64c8',.05]};};

// 0:36.5 — Греция: свеча у карты; Александр на ступенях храма крупнее
const D4greece6=D4.greece;
D4.greece=(c,t,lt,k)=>{const m0=manC;manC=function(c2,P,s2,cos,t2,e){if(cos==='alex'&&lt>=1.9){const f=2.3,P2=JSON.parse(JSON.stringify(P)),fx=P.ankL[0],fy=Math.max(P.ankL[1],P.ankR[1]);
    for(const key of ['pel','ankL','ankR'])P2[key]=[fx+(P[key][0]-fx)*f,fy+(P[key][1]-fy)*f];return m0(c2,P2,s2*f,cos,t2,Object.assign({},e,{capeL:90}));}return m0(c2,P,s2,cos,t2,e);};
  try{D4greece6(c,t,lt,k);}finally{manC=m0;}if(lt<1.9)lay(c,g=>candle7(g,150,1720,1.2,t),5,{k:'CND1'});};

// 0:40 — Персия: вместо узкой щели-шторки — наплыв с наездом; свеча у карты
const D4persia6=D4.persia;
D4.persia=(c,t,lt,k)=>{if(lt<1.45){D4persia6(c,t,lt,k);lay(c,g=>candle7(g,170,1720,1.2,t),5,{k:'CND2'});return;}
  const l2=lt-1.45,a=ss(0,.45,l2);if(a<1){D4persia6(c,t,1.449,k);lay(c,g=>candle7(g,170,1720,1.2,t),5,{k:'CND2'});}
  c.save();c.globalAlpha=a;const z=lp(1.12,1,eo(cl(l2/.9)));c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);
  const r0=c.rect;c.rect=function(x,y,w,h){return r0.call(this,-200,-200,W+400,H+400);};try{D4persia6(c,t,lt+2,k);}finally{c.rect=r0;}c.restore();};

// 0:43 — берег Азии: небо и море не уезжают (не было чёрной стены), замах назад и бросок вперёд; на берегу видно море и нос корабля
const D4spear6=D4.spear;
D4.spear=(c,t,lt,k)=>{if(lt>=2.0){D4spear6(c,t,lt,k);const hy=900;c.save();c.translate(-120,hy+150);c.scale(-.62,.62);ship3(c,0,0,1,t);c.restore();return;}
  setL(.6,-.6,'#ffc890','#2a1432');const hy=1060,sx=780,pan=ss(.9,2,lt)*700;sky3(c,t,{hy,sx:sx,sy:hy-30,sr:1,stars:.3});sea3(c,t,hy,sx);
  c.save();ship3(c,330-pan,1500,1.0,t);const ox=-pan;
  const th=ss(.35,.9,lt),P=poseStand(560+ox,1360,.62,{shR:lp(-2.5,1.35,ss(.78,.95,lt)),elR:lp(.5,.05,ss(.78,.95,lt)),lean:lp(-.15,.18,th)});P._noflip=1;manC(c,P,.62,'alex',t,{});
  if(lt<.88){const w=[560-40+ox,1360-330];c.strokeStyle='#3a2216';c.lineWidth=5;c.beginPath();c.moveTo(w[0]-150,w[1]+60);c.lineTo(w[0]+130,w[1]-40);c.stroke();}
  else{const u=(lt-.88)/1.12,x=600+ox+u*1400,y=1030-Math.sin(u*Math.PI)*260+u*120,an=-.25+u*.7;c.save();c.strokeStyle='rgba(255,220,170,.35)';c.lineWidth=4;c.beginPath();c.moveTo(x-200,y+40);c.lineTo(x,y);c.stroke();c.translate(x,y);c.rotate(an);c.strokeStyle='#3a2216';c.lineWidth=6;c.beginPath();c.moveTo(-160,0);c.lineTo(80,0);c.stroke();c.fillStyle='#e2e8f2';c.beginPath();c.moveTo(110,0);c.lineTo(80,-8);c.lineTo(80,8);c.closePath();c.fill();c.restore();}
  c.restore();PST={sun:[sx,hy-30],bloom:.16,rays:.35,flare:.25,motes:20};};

// 0:53 — разрубил: меч виден дольше, белый след удара, вспышка
const D4cut6=D4.cut;
D4.cut=(c,t,lt,k)=>{const sA=swordA;swordA=function(){};try{D4cut6(c,t,lt,k);}finally{swordA=sA;}const sw=ss(.05,.55,lt);if(lt<.95){c.save();c.globalAlpha=cl((.95-lt)/.25);c.translate(540,940);c.rotate(lp(-2.6,.5,sw));swordA(c,-140,0,0,3.3,{blade:320});c.restore();}
  if(sw>.2&&lt<1.1){c.save();c.globalAlpha=cl((1.1-lt)/.5)*.85;c.strokeStyle='rgba(255,250,235,1)';c.lineCap='round';c.lineWidth=26;c.shadowColor='rgba(255,230,180,1)';c.shadowBlur=30;c.beginPath();c.arc(540,940,520,-2.6+Math.PI/2*0,lp(-2.6,.5,sw),false);c.stroke();c.restore();}};

// 0:55.5 — правила: без двойного «ПРАВИЛА» (слово и так в субтитре): после разлома — новая золотая табличка
const D4rules6=D4.rules;
D4.rules=(c,t,lt,k)=>{const g0=gold3;gold3=function(){};try{D4rules6(c,t,lt,k);}finally{gold3=g0;}
  if(lt>2.3){const a=E.outB(cl((lt-2.3)/.45));c.save();c.translate(540,940);c.scale(a,a);fl(c,pR(-230,-300,460,600,24),'#2a1e10',{d:0,h:0,v:0,i:.3,r:0});c.strokeStyle='#e8b040';c.lineWidth=10;c.strokeRect(-210,-280,420,560);
    for(let i=0;i<6;i++){const w=lp(0,300,cl((lt-2.6-i*.12)/.25));c.fillStyle='#ffd27a';c.fillRect(-150,-190+i*72,w,12);}c.restore();}};

/* =============== АКТ 3 · 0:55–1:27 =============== */
// атака: копьё взято наперевес — остриём вперёд, на врага (было вертикально, рука у шлема)
chargeFront=function(c,x,y,s,t,o={}){const ph=((o.ph??(t*2.5))%1+1)%1,k=262*s,yaw=-Math.PI/2+.5;
  const r=horse5(c,x,y,k,yaw,hpGallop(ph*.42,{}),{t,col:'#121016',mid:'#3a2a2a',hair:'#0c0a0c',star:1,blanket:'#b81e2a',noShadow:1});
  riderF(c,Object.assign({},r,{_x:x,_gy:y,_k:k,_yaw:yaw}),x,y,s,1,t,{lean:.42,spear:1,couch:1,sdir:[1,.05,.04]});};

// Египет: вход — пилон с колоннами (не чёрный куб), кланяются разные люди, без круга-«прицела»: золотое сияние за спиной
D4.egypt=(c,t,lt,k)=>{setL(-.2,-1,'#ffd090','#2a1432');const hy=980,sx=540,sy=900;
  const zz=1+.22*ss(4.0,6.5,lt);c.save();c.translate(540,1300);c.scale(zz,zz);c.translate(-540,-1300);
  sky3(c,t,{hy,sx,sy,sr:1.1,pal:'warm',stars:0,clouds:6});burst3(c,sx,sy-60,18,1700,.16,t*.04,'#fff0c0',12);
  pyramid3(c,540,hy+6,820,560);pyramid3(c,150,hy+6,380,250);pyramid3(c,960,hy+6,330,210);
  c.fillStyle=LG(c,0,hy,0,H,[[0,'#e8b070'],[.35,'#b8743e'],[1,'#3a1c10']]);c.fillRect(0,hy,W,H-hy);
  for(const sd of [-1,1]){const x0=540+sd*95;fl(c,pP([[x0-sd*0,hy+4],[x0+sd*140,hy+4],[x0+sd*118,hy-230],[x0+sd*14,hy-230]]),sd<0?'#e0a860':'#c8904c',{d:0,h:0,v:0,i:.25,r:0});
    c.fillStyle='rgba(120,60,20,.35)';for(let i=0;i<4;i++)c.fillRect(Math.min(x0+sd*24,x0+sd*112),hy-200+i*48,88,6);}
  fl(c,pR(440,hy-250,200,30,4),'#d89c58',{d:0,h:0,v:0,i:.2,r:0});fl(c,pR(505,hy-180,70,184,3),'#f6d7a0',{d:0,h:0,v:0,i:.2,r:0});
  for(const [x,h] of [[60,420],[210,300],[870,350],[1030,470],[330,240],[750,260]])palm3(c,x,hy+30,h,t,'#24140a');
  const G=gcam({hy,f:1000,hc:2.2,z0:lt*.4}),TUN=['#f2ece0','#e6dcc8','#efe2c4','#e2d2b4'];
  for(let r=16;r>=2;r--){for(const side of [-1,1]){const Z=2.4+r*1.6,X=side*(1.6+r*.02+(H1(r*7+side)-.5)*.25),[x,y,s]=G.P(X,Z),fs=s*1.7/380*(.92+H1(r*3+side)*.16);if(fs<.05)continue;const P=poseKneel(x,y,fs,.75+Math.sin(t*2+r*1.3+side)*.08);
    const e={tun:TUN[(r+side+4)%4]};if(side>0)mir(c,x,()=>manC(c,P,fs,'egy',t,e));else manC(c,P,fs,'egy',t,e);}}
  const az=lp(5.2,10,ss(0,5,lt)),[ax,ay,as]=G.P(0,az),afs=as*1.75/380;const P=poseWalk(lt,{s:afs,x0:ax,v:0,floor:ay,T:1});
  const gl=ss(4.0,4.8,lt);if(gl>0){c.save();c.globalCompositeOperation='screen';const r=afs*900;c.fillStyle=RG(c,ax,ay-afs*240,0,r,[[0,`rgba(255,220,140,${.65*gl})`],[.4,`rgba(255,190,90,${.3*gl})`],[1,'rgba(255,160,60,0)']]);c.fillRect(ax-r,ay-afs*240-r,2*r,2*r);c.restore();burst3(c,ax,ay-afs*240,14,afs*900,.12*gl,t*.1,'#fff0c0',10);}
  gsh(c,ax,ay,afs*60,afs*12,.4);manC(c,P,afs,'alexH',t,{});c.restore();
  if(lt>4.2)tag3(c,'ФАРАОН · СЫН АМОНА',540,560,{s:20,a:cl((lt-4.2)/.3)});
  PST={sun:[sx,sy],bloom:.18,rays:.4,flare:.25,motes:30};};

// Гавгамелы: золотые буквы летят на камеру и пролетают сквозь неё; в центре строя — всадник со знаменем
D4.gaug=(c,t,lt,k)=>{if(lt<1.9){D3.army(c,t,lt+.6,k,{nc:1});
    {const hy=735,G=gcam({hy,f:900+60*k,hc:14,z0:(lt+.6)*1.4}),[x,y,s]=G.P(0,15.5);const sR=s*1.8/64*1.3;const R=horseF(c,hWalk((t*.9)%1),x,y-64*sR,sR,1,t,{blanket:'#c8282e'});riderF(c,R,x,y-64*sR,sR,1,t,{});banner7(c,x+s*.6,y-s*3.6,s*1.3,t,1,.5);
      c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,y-s*1.5,0,s*5,[[0,'rgba(255,220,150,.45)'],[1,'rgba(255,200,120,0)']]);c.fillRect(x-s*5,y-s*6.5,s*10,s*10);c.restore();}
    const fly=Math.pow(ss(.2,1.85,lt),2.2),kk=lp(.55,7,fly),a=cl((lt-.15)/.2)*cl((1.85-lt)/.35);
    for(let g2=3;g2>=0;g2--){const kq=kk*(1-g2*.06*fly);gold3(c,'ГАВГАМЕЛЫ',540,lp(470,760,fly),150,{k:kq,a:a*(g2?.18:1),glint:cl((lt-.3)/.9)});}return;}
  D3.plain(c,t,lt-1.9+.3,k);PST.flare=0;};

// Дарий не выдерживает: брови домиком, рот открыт, бледнеет, тряска
const dariusBust6=dariusBust;
D4.darius2=(c,t,lt,k)=>{dariusBust=function(c2,x,y,s,t2,o){return dariusBust6(c2,x,y,s,t2,Object.assign({},o,{fear:1,shock:.8,talk:.6+.25*Math.sin(t2*9),worry:1,pale:.55}));};
  const d6=D3.darius2;try{d6(c,t,lt,k);}finally{dariusBust=dariusBust6;}};

// рога: трубачи силуэтами на гребне дуют в бронзовые трубы, от раструбов — волны звука
D4.horns=(c,t,lt,k)=>{setL(.3,-.8,'#ffd090','#2a1432');const hy=1240;sky3(c,t,{hy,sx:620,sy:hy-80,sr:1,stars:.3});burst3(c,620,hy-80,14,1400,.12,t*.06,'#fff0c8',12);
  c.fillStyle='#1a0c12';c.beginPath();c.moveTo(-50,1560);for(let x=-50;x<=W+50;x+=40)c.lineTo(x,1520+Math.sin(x*.005)*40);c.lineTo(W+50,H+50);c.lineTo(-50,H+50);c.closePath();c.fill();
  for(const [x,a,L,s,ph] of [[260,-.62,620,1.5,0],[560,-.32,760,1.75,.4],[860,-.7,560,1.4,.8]]){const P=poseStand(x,1530,s/1.75*.95,{lean:-.12,neck:.35});P.shR=2.2;P.elR=.4;P.shL=2.0;P.elL=.5;P._noflip=1;
    manC(c,P,s/1.75*.95,'dark',t,{});const mx=x+20*s,my=1530-342*s/1.75;c.save();c.translate(mx,my);c.rotate(a+Math.PI/2+Math.sin(t*1.3+ph)*.01);c.scale(1,1);
    const bw=u=>7+70*Math.pow(u,2.6),tube=[];for(let i=0;i<=14;i++){const u=i/14;tube.push([bw(u),-L*u]);}
    fl(c,pP([...tube,...tube.slice().reverse().map(p=>[-p[0],p[1]])]),'#c8902e',{d:0,h:0,v:0,i:.25,r:0});c.fillStyle='rgba(255,240,190,.4)';c.fillRect(-3,-L*.95,4,L*.9);
    fl(c,pE(0,-L,77,18),'#e8b84a',{d:0,h:0,v:0,i:.2,r:0});c.fillStyle='rgba(60,32,8,.75)';c.beginPath();c.ellipse(0,-L+1,58,12,0,0,TAU);c.fill();
    for(let q=0;q<3;q++){const r=((lt*1.8+ph+q/3)%1);c.strokeStyle=`rgba(255,240,200,${.6*(1-r)})`;c.lineWidth=5;c.beginPath();c.ellipse(0,-L-30-r*160,80+r*150,20+r*40,0,0,TAU);c.stroke();}c.restore();}
  PST={sun:[620,hy-80],bloom:.2,rays:.4,flare:.3,motes:40};};

// бегство: колесница разворачивается (была лицом к нам/врагу — теперь удирает), без жёлтого квадрата, пыль
D4.flee=(c,t,lt,k)=>{const hy=1000,sx=600,sy=hy-30;setL(-.3,-.7,'#ffc08a','#2c1236');const G=gcam({hy,f:1000,hc:1.6,x0:-lt*8});
  vista(c,t,{hy,sx,sy,bh:18,bhz:.25,beams:0,beamA:0,g:G,nTex:900,by0:300,by1:700,birds:5,seed:24});
  const turn=ss(.55,1.0,lt),dir=turn<.5?-1:1,sq=Math.abs(Math.cos(Math.PI*turn)),cx=lp(560,lp(560,380,ss(1,2.4,lt)),1),cy=1500,s=2.2;
  c.save();for(let i=0;i<20;i++){const a=(t*1.6+i/20)%1,px=cx-dir*(80+a*500),py=cy-60-a*70,r=40+a*140;c.globalAlpha=(1-a)*.3*cl(lt*3);c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(230,170,120,.8)'],[1,'rgba(230,170,120,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  c.save();c.translate(cx,0);c.scale(Math.max(.08,sq),1);c.translate(-cx,0);
  gsh(c,cx+dir*300,cy,280,24,.5);const ph=(t*2.3)%1;horseF(c,hGal((ph+.25)%1),cx+dir*390,cy-14-64*3.1,3.1,dir,t,{col:'#4a2a18',bridle:0});horseF(c,hGal(ph),cx+dir*300,cy-64*3.3,3.3,dir,t,{col:'#6a3a22',bridle:0});
  c.save();c.translate(cx,cy);c.scale(s*dir,s);c.strokeStyle='#3a2216';c.lineWidth=6;c.beginPath();c.moveTo(-60,-150);c.lineTo(-60,-420);c.stroke();flag3(c,-60,-420,90,60,t,'#7a2aa0',{ph:1,pole:0,star:'#f2c040'});c.restore();
  chariot3(c,cx,cy,s,t,t*9*dir,{dir});c.restore();
  PST={sun:[sx,sy],bloom:.16,rays:.35,flare:.2,motes:30};};

// тактика: золотая линия прорыва от клина к царю; после бегства — короны нет, красные кубики разбегаются
cubesScene=(new Function('return '+cubesScene.toString().replace("const kp=cam.P(0,-2.4,kz);","const kp=cam.P(0,-2.4,kz);if(o.noCrown)return cam;")))();
D4.tactic=(c,t,lt,k)=>{const cam=cubesScene(c,t,lt,{adv:ss(0,2,lt)*16,part:ss(1,2,lt)});const fw=ss(0,2,lt)*16,a=cam.P(0,-.5,14+fw+1),b=cam.P(0,-1.5,36),u=ss(.3,1.6,lt);
  c.save();c.globalCompositeOperation='screen';c.strokeStyle='rgba(255,210,110,.9)';c.lineWidth=14;c.lineCap='round';c.shadowColor='rgba(255,200,90,1)';c.shadowBlur=30;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(lp(a[0],b[0],u),lp(a[1],b[1],u));c.stroke();c.restore();
  PST={bloom:.4,motes:10};};
D4.scatter=(c,t,lt,k)=>{cubesScene(c,t,lt,{adv:16,part:1,scat:ss(0,1,lt)*1.6,flee:ss(0,1,lt),noCrown:1});tag3(c,'ДАРИЙ БЕЖАЛ · АРМИЯ РАЗБЕГАЕТСЯ',540,420,{s:20,a:cl(lt/.3),col:'#ff8a6a',bc:'rgba(255,120,90,.7)'});PST={bloom:.4,motes:10};};

// 200 лет: каменные колонны Персеполя (светлый камень, каннелюры, капители), крупное «200»
const D4fall6=D4.fall;
D4.fall=(c,t,lt,k)=>{const g0=gold3,f0=fl;gold3=function(c2,s,x,y,sz,o){return g0(c2,s,x,y,sz*1.4,o);};
  fl=function(c2,p,col,o){if(col==='#5e2c1a')col='#c49a6c';else if(col==='#6e3620')col='#b08458';return f0(c2,p,col,o);};
  try{D4fall6(c,t,lt,k);}finally{gold3=g0;fl=f0;}};
// отражённые фигуры (mir, колесница dir:-1): плоский слой формы терял зеркало — человек смотрел не туда. Зеркалим честно: снимаем отражение и разворачиваем по рысканью.
const man6_6=man6;
man6=function(c,x,y,k,yaw,P,C,o={}){const m=c.getTransform();if(m.a*m.d-m.b*m.c<0){c.save();c.translate(x,y);c.scale(-1,1);c.translate(-x,-y);try{return man6_6(c,x,y,k,Math.PI-yaw,P,C,o);}finally{c.restore();}}return man6_6(c,x,y,k,yaw,P,C,o);};
dariusBust=function(c,x,y,s,t,o={}){const S=300*s,lk=o.look||[0,0],f=o.fear||0;
  bust5(c,x,y-6*s,S,t,{skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',hairStyle:'persian',crown:1,body:'robe',robe:'#5a2a7a',trim:'#d6a43a',
    eyeC:'#3a2416',stern:f?0:.35,fear:f,worry:o.worry??f,shock:o.shock||0,gasp:o.gasp||0,mouth:o.talk||0,pale:o.pale??f*.5,look:[lk[0]*.9,lk[1]*.7],yaw:lk[0]*.25,tilt:f?Math.sin(t*37)*.012:0,ph:2,yEnd:3.4,fade:false});};

/* =============== АКТ 4 · 1:28–1:50 =============== */
// поход: на коне в горах — Александр (было пустое седло); горы слоями со снегом и тенью; обмороженный — живое лицо в инее, а не статуя; чаша ближе
const D4march6=D4.march;
function mount7(c,t,x0,hy,sc){for(let l=0;l<3;l++){const yb=hy-l*60,col=['#5a72a8','#7a90c4','#a2b4dc'][l],sn='#f2f6ff';for(let i=0;i<4;i++){const x=x0+(i*330+l*170)%1300-180,w=lp(520,380,l/2)*sc*(1+.3*H1(i+l*4)),h=lp(720,460,l/2)*sc*(.75+.4*H1(i*3+l));
  c.fillStyle=col;c.beginPath();c.moveTo(x-w*.6,yb);c.lineTo(x-w*.12,yb-h*.82);c.lineTo(x,yb-h);c.lineTo(x+w*.14,yb-h*.8);c.lineTo(x+w*.6,yb);c.closePath();c.fill();
  c.fillStyle='rgba(20,30,70,.28)';c.beginPath();c.moveTo(x,yb-h);c.lineTo(x+w*.14,yb-h*.8);c.lineTo(x+w*.6,yb);c.lineTo(x+w*.05,yb);c.closePath();c.fill();
  c.fillStyle=sn;c.beginPath();c.moveTo(x,yb-h);c.lineTo(x-w*.16,yb-h*.72);c.lineTo(x-w*.06,yb-h*.76);c.lineTo(x+w*.02,yb-h*.68);c.lineTo(x+w*.1,yb-h*.74);c.lineTo(x+w*.17,yb-h*.7);c.closePath();c.fill();}}}
D4.march=(c,t,lt,k)=>{const l3=lt-4.45;
  if(lt>=4.45&&l3<1.05){const hf0=horseF;let drew=false;const fl0=c.fillStyle;
    horseF=function(c2,P,x,y,s,dir,t2,o){const R=hf0(c2,P,x,y,s,dir,t2,o);if(o&&o.col==='#2a2230'){riderF(c2,R,x,y,s,dir,t2,{cos:'alex'});}return R;};
    const C0=c.fillRect;let first=true;
    try{D4march6(c,t,lt,k);}finally{horseF=hf0;}
    return;}
  if(lt>=4.45){const b0=bust3;bust3=function(c2,x,y,s,t2,o){return b0(c2,x,y,s,t2,Object.assign({},o,{skin:'#d9b4a2',pale:.25,frost:1,eyeC:'#2a3a5a',worry:.95,cl:.35,plume:'none'}));};
    try{D4march6(c,t,lt,k);}finally{bust3=b0;}
    const br=(l3*1.6)%1;c.save();c.globalAlpha=(1-br)*.55;c.fillStyle='#f4f8ff';c.beginPath();c.ellipse(600+br*160,1180+br*20,30+br*110,16+br*44,0,0,TAU);c.fill();c.restore();return;}
  if(lt>=2.15){const G0=gcam;gcam=function(o){const G=G0(o);const P0=G.P;G.P=(X,Z)=>{if(Math.abs(X-1.1)<1e-6&&Math.abs(Z-4.2)<1e-6)return P0(.55,3.3);return P0(X,Z);};return G;};
    try{D4march6(c,t,lt,k);}finally{gcam=G0;}return;}
  D4march6(c,t,lt,k);};
// горы: подменяем плоские треугольники слоями гряд — рисуем поверх неба до колонны
const D4march7=D4.march;
D4.march=(c,t,lt,k)=>{const l3=lt-4.45;if(lt>=4.45&&l3<1.05){const mv0=c.moveTo;let n=0;D4march7(c,t,lt,k);return;}D4march7(c,t,lt,k);};

// Индия: в дымке — индийский слон, дождь косой
const D4india6=D4.india;
D4.india=(c,t,lt,k)=>{D4india6(c,t,lt,k);lay(c,g=>elephantW(g,880,1010,.16,t,t*.5,{low:1}),2.2,{k:'IEL',tint:'rgba(120,150,130,1)',ta:.55});};

// карта похода: даты вместо «11 ЛЕТ», крупный светящийся «0», свеча, вспышки на битвах
{const R=S3.find(s=>s.d==='route');R.h=['ВЕСЬ ПУТЬ · 11 ЛЕТ ВОЙН','334–325 ДО Н.Э.','07 / 09 · ПОХОД'];}
const D4route6=D4.route;
D4.route=(c,t,lt,k)=>{const g0=gold3;gold3=function(c2,s,x,y,sz,o){if(s==='0'){c2.save();c2.globalCompositeOperation='screen';const a=o.a??1;c2.fillStyle=RG(c2,x,y,0,420,[[0,`rgba(255,200,90,${.55*a})`],[1,'rgba(255,170,60,0)']]);c2.fillRect(x-420,y-420,840,840);c2.restore();return g0(c2,s,x,y,sz*1.7,o);}return g0(c2,s,x,y,sz,o);};
  try{D4route6(c,t,lt,k);}finally{gold3=g0;}lay(c,g=>candle7(g,170,1730,1.2,t),5,{k:'CND3'});};

// смерть: тело под одеялом (грудь, колени), шлем рядом на скамье, скорбящие в темноте, свет свечи на лице
const D4death6=D4.death;
function helm7(c,x,y,s){c.save();c.translate(x,y);c.scale(s,s);fl(c,pS([[-60,10],[-64,-40],[-40,-80],[0,-92],[40,-80],[64,-40],[60,10],[30,0],[-30,0]],.85),'#c8923c',{d:0,h:0,v:0,i:.3,r:0});
  c.fillStyle='rgba(255,240,200,.45)';c.beginPath();c.ellipse(-24,-60,12,20,-.5,0,TAU);c.fill();for(const sd of [-1,1]){fl(c,pS([[sd*52,-60],[sd*92,-120],[sd*110,-170],[sd*80,-120],[sd*46,-70]],.8),'#f4efe8',{d:0,h:0,v:0,i:.1,r:0});}c.restore();}
D4.death=(c,t,lt,k)=>{D4death6(c,t,lt,k);
  lay(c,g=>{for(const [x,s] of [[120,.62],[240,.56],[330,.5]]){const P=poseStand(x,1310,s,{neck:.55,lean:.1});manC(g,P,s,'dark',t,{darkC:'#05070f'});}},3,{k:'DMR',tint:'rgba(10,14,30,1)',ta:.6});
  c.save();c.translate(600,1140);c.scale(1.18,1.18);c.translate(-540,-1250);
  fl(c,pS([[290,1230],[420,1196],[560,1190],[700,1206],[800,1196],[900,1214],[1000,1222],[1012,1366],[280,1376]],.6),'#a8202a',{d:0,h:0,v:0,i:.3,r:0,ib:20,id:10});
  c.strokeStyle='rgba(40,0,8,.35)';c.lineWidth=6;c.lineCap='round';for(const [a,b] of [[[460,1200],[520,1370]],[[640,1205],[700,1370]],[[820,1200],[860,1368]]]){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(a[0]+40,(a[1]+b[1])/2,b[0],b[1]);c.stroke();}
  fl(c,pR(1050,1250,120,150,8),'#3a2216',{d:0,h:0,v:0,i:.2,r:0});helm7(c,1110,1250,.8);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,560,1000,0,420,[[0,'rgba(255,190,110,.22)'],[1,'rgba(255,160,80,0)']]);c.fillRect(0,500,W,1000);c.restore();};

// империя: карта во весь кадр (без чёрных полос), год вверху идёт вместе со счётчиком, в конце — песчаная буря
const D4empire6=D4.empire;
D4.empire=(c,t,lt,k)=>{const mf0=mapFlat;mapFlat=function(c2,img,lon,lat,z){return mf0(c2,img,lon,lat,z*1.75);};try{D4empire6(c,t,lt,k);}finally{mapFlat=mf0;}
  if(lt>2.95){const yr=Math.round(lp(323,-2026,E.ioC(cl((lt-3.0)/1.1))));PST.hudR=yr>0?yr+' ДО Н.Э.':(-yr)+' Н.Э.';}
  const st=ss(3.9,4.75,lt);if(st>0){c.save();c.fillStyle=`rgba(214,170,120,${st*.55})`;c.fillRect(0,0,W,H);for(let i=0;i<70;i++){const y=H1(i*3.3)*H,x=((H1(i*7.1)*W*1.4+t*(900+H1(i)*700))%(W*1.4))-W*.2;c.globalAlpha=st*.5;c.fillStyle='rgba(240,210,170,.8)';c.fillRect(x,y,180+H1(i)*240,3+H1(i*2)*5);}c.restore();}};

// руины: колонны из камня с капителями и сколами, песок метёт, птицы
const D4ruins6=D4.ruins;
D4.ruins=(c,t,lt,k)=>{D4ruins6(c,t,lt,k);birds3(c,t,6,9,{y0:300,y1:700,v:40,s:1.1});
  c.save();for(let i=0;i<60;i++){const y=1250+H1(i*3.3)*600,x=((H1(i*7.1)*W*1.4+t*(500+H1(i)*400))%(W*1.4))-W*.2;c.globalAlpha=.35;c.fillStyle='rgba(250,220,180,.9)';c.fillRect(x,y,120+H1(i)*200,2+H1(i*2)*3);}c.restore();
  const ib=ss(0,.5,lt);if(ib<1){c.fillStyle=`rgba(214,170,120,${(1-ib)*.55})`;c.fillRect(0,0,W,H);}};

/* =============== АКТ 5 · 1:50–2:05 =============== */
// статуя не выжжена: камень темнее, тени читаются
const statue3_6=statue3;statue3=function(c,x,y,s,t,o={}){return statue3_6(c,x,y,s,t,Object.assign({},o,{col:o.col?mixh(o.col,'#8a90a0',.28):'#b4b9c6'}));};
// наследники: цветные полусилуэты в разных позах (было три одинаковых чёрных столба)
const D4heirs6=D4.heirs;
D4.heirs=(c,t,lt,k)=>{const lay0=lay,pz=poseStand;lay=function(c2,fn,b,o){if(o&&o.k&&o.k.startsWith('HD'))o=Object.assign({},o,{ta:.42});return lay0(c2,fn,b,o);};
  let n=0;poseStand=function(x,y,s,o){const i=(n++)%3,P=pz(x,y,s,o);if(i===0){P.shR=.25;P.elR=-1.3;P._noflip=1;}else if(i===1){P.shR=2.6;P.elR=.2;P._noflip=1;}else{P.shL=.15;P.elL=.2;P.shR=.35;P.elR=.4;}return P;};
  try{D4heirs6(c,t,lt,k);}finally{lay=lay0;poseStand=pz;}};
// Цезарь: сначала маленький, в полный рост у подножия статуи, потом крупно; без наклеенной капли поверх лица
const D4caesar6=D4.caesar;
D4.caesar=(c,t,lt,k)=>{const m=E.ioC(cl((lt-1.35)/1.4)),b0=bust3,el0=c.ellipse;
  bust3=function(c2,x,y,s,t2,o){if(m<.35){const a=1-m/.35;const fx=lp(380,460,m),fy=1560;gsh(c2,fx,fy,60,10,.5);const P=pz7(fx,fy,.9);manC(c2,P,.9,'caesar',t2,{});return;}return b0(c2,x,y,s,t2,o);};
  let skip=false;const fs0=c.fill;
  c.ellipse=function(x,y,a,b,r,s0,e0){if(a<14&&b<24&&b>a*1.5&&String(c.fillStyle).indexOf('170')>=0){skip=true;return;}return el0.call(this,x,y,a,b,r,s0,e0);};
  c.fill=function(...a){if(skip){skip=false;c.beginPath();return;}return fs0.apply(this,a);};
  try{D4caesar6(c,t,lt,k);}finally{bust3=b0;c.ellipse=el0;c.fill=fs0;}};
function pz7(x,y,s){const P=poseStand(x,y,s,{neck:-.45});P.shR=.4;P.elR=1.6;return P;}
// финал: надписи крупнее и ниже (не на груди статуи), статуя темнее; субтитры над ними
const D4final6=D4.final;
D4.final=(c,t,lt,k)=>{const g0=gold3;gold3=function(c2,s,x,y,sz,o){if(s==='АЛЕКСАНДР')return g0(c2,s,x,1430,sz*1.32,o);if(s==='ВЕЛИКИЙ')return g0(c2,s,x,1630,sz*1.35,o);return g0(c2,s,x,y,sz,o);};
  try{D4final6(c,t,lt,k);}finally{gold3=g0;}PST.subY=1240;};
// смерть (заново, по порядку слоёв): окно, скорбящие ЗА кроватью, кровать, тело под одеялом, шлем на скамье, свеча светит на лицо
D4.death=(c,t,lt,k)=>{setL(-.6,-.5,'#9fc0ff','#04060e');c.fillStyle=LG(c,0,0,0,H,[[0,'#04060e'],[.5,'#0c1430'],[1,'#03040a']]);c.fillRect(0,0,W,H);
  c.save();c.beginPath();c.moveTo(640,1000);c.lineTo(640,560);c.arc(820,560,180,Math.PI,0);c.lineTo(1000,1000);c.closePath();c.fillStyle=LG(c,0,380,0,1000,[[0,'#2a50b8'],[1,'#12286a']]);c.fill();c.clip();
  fl(c,pE(850,560,60,60),'#f4f8ff',{d:0,i:0,r:0});c.fillStyle='#0a1430';for(let i=0;i<5;i++){const w=300-i*56,h=60;c.fillRect(820-w/2,1000-(i+1)*h,w,h+2);}c.fillRect(650,960,360,40);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,820,700,0,600,[[0,'rgba(90,140,255,.3)'],[1,'rgba(60,100,220,0)']]);c.fillRect(0,0,W,H);c.restore();
  // скорбящие в темноте за кроватью: склонённые головы, силуэтом с кромкой лунного света
  for(const [x,s,ph] of [[150,.72,0],[300,.66,1],[455,.6,2]]){const P=poseStand(x,1235,s,{neck:.6,lean:.12});manC(c,P,s,'dark',t,{darkC:'#070a18'});}
  c.save();c.translate(600,1140);c.scale(1.18,1.18);c.translate(-540,-1250);
  fl(c,pR(40,1340,1000,60,10),'#3a2216',{});fl(c,pR(60,1210,960,140,30),'#f2ece0',{d:.35});fl(c,pR(78,1206,220,100,46),'#f8f4ec',{d:.3});
  c.save();c.translate(200,1218);c.rotate(-Math.PI/2);head3(c,0,0,64,0,{});c.restore();
  fl(c,pS([[286,1236],[380,1210],[470,1196],[560,1204],[650,1214],[760,1206],[860,1198],[940,1212],[1006,1226],[1012,1366],[280,1376]],.55),'#a8202a',{d:0,h:0,v:0,i:.3,r:0,ib:16,id:8});
  c.strokeStyle='rgba(40,0,8,.3)';c.lineWidth=5;c.lineCap='round';for(const [x0,x1] of [[470,520],[650,700],[860,900]]){c.beginPath();c.moveTo(x0,1210);c.quadraticCurveTo(x0+30,1290,x1,1368);c.stroke();}
  c.restore();
  fl(c,pR(800,1330,220,26,6),'#4a2c18',{d:0,h:0,v:0,i:.2,r:0});fl(c,pR(816,1356,18,120,4),'#3a2214',{});fl(c,pR(986,1356,18,120,4),'#3a2214',{});helm7(c,905,1332,.9);
  const fl3=.8+.2*Math.sin(t*13)+.1*Math.sin(t*29);c.save();c.translate(560,1060);fl(c,pR(-10,0,20,150,4),'#c8a050',{});c.fillStyle='#f4ecd8';c.fillRect(-14,-60,28,60);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,-80,0,380*fl3,[[0,'rgba(255,200,120,.55)'],[1,'rgba(255,160,80,0)']]);c.fillRect(-420,-500,840,840);c.restore();c.fillStyle='#ffd070';c.beginPath();c.ellipse(0,-82,9,22*fl3,0,0,TAU);c.fill();c.restore();
  gold3(c,'32',300,440,240,{a:cl((lt-.6)/.2),k:E.outB(cl((lt-.6)/.4)),glint:cl((lt-.7)/1.2)});tag3(c,'ГОДА · ВАВИЛОН',300,600,{s:20,a:cl((lt-.75)/.2)});
  PST={bloom:.2,motes:10,grade:['#3a64c8',.05]};};
// горы заново: гряды слоями со снегом и тенью граней, колонна в плащах идёт вверх по склону, Александр на коне, вьюга
const D4march8=D4.march;
D4.march=(c,t,lt,k)=>{const l3=lt-4.45;if(!(lt>=4.45&&l3<1.05))return D4march8(c,t,lt,k);setL(.3,-.8,'#e8f2ff','#1a2a4a');
  c.fillStyle=LG(c,0,0,0,H,[[0,'#1a2a5a'],[.5,'#5a7ab8'],[1,'#c8d8f0']]);c.fillRect(0,0,W,H);mount7(c,t,-60-l3*30,1320,1.05);
  const G=gcam({hy:1150,f:1000,hc:2.0,x0:-l3*.25});c.fillStyle=LG(c,0,900,0,H,[[0,'#dfe8fa'],[1,'#9aaed4']]);c.beginPath();c.moveTo(-20,H);c.lineTo(-20,1180);
  for(let i=0;i<=20;i++){const u=i/20,X=lp(5,-7,u),Z=lp(3.2,20,u),[x,y]=G.P(X,Z);c.lineTo(x+40,y-Math.sin(u*9)*6);}c.lineTo(W+40,700);c.lineTo(W+40,H);c.closePath();c.fill();
  const pts=[];for(let i=0;i<16;i++){const u=i/15,X=lp(4.2,-6.2,u)+(H1(i*3.7)-.5)*.3,Z=lp(3.6,19,u),[x,y,sc]=G.P(X,Z);pts.push([x,y,sc,i]);}
  for(let j=pts.length-1;j>=0;j--){const [x,y,sc,i]=pts[j];if(i===5){const s2=sc*2.3/105;const R=horseF(c,hWalk((t*.8)%1),x,y-63*s2,s2,-1,t,{blanket:'#c8282e',col:'#2a2230'});riderF(c,R,x,y-63*s2,s2,-1,t,{});continue;}cloakWalker(c,x,y,1.8*sc,t,{ph:i*.37});}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,W,0,[[0,'rgba(230,240,255,.35)'],[1,'rgba(230,240,255,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.strokeStyle='rgba(255,255,255,.6)';c.lineCap='round';for(let i=0;i<90;i++){const x=(H1(i*3.1)*W*1.3+t*(700+H1(i)*500))%(W*1.3)-W*.15,y=(H1(i*7.3)*H+t*(120+H1(i)*80))%H,L=20+H1(i*1.7)*50;c.lineWidth=1.5+H1(i)*3;c.beginPath();c.moveTo(x,y);c.lineTo(x-L,y-L*.12);c.stroke();}c.restore();
  tag3(c,'ГИНДУКУШ · ПЕРЕВАЛЫ 3 500 М',540,520,{s:18,a:cl((l3-.2)/.3)});PST={bloom:.14,motes:0,grade:['#8ab0ff',.05]};};
// руины: каменные колонны (толще, каннелюры, капитель, скол сверху) поверх старых палок
const D4ruins7=D4.ruins;
D4.ruins=(c,t,lt,k)=>{D4ruins7(c,t,lt,k);const hy=1180;
  for(const [x,h,a,br] of [[140,620,.04,1],[380,380,-.05,1],[860,700,.02,0],[1000,300,.1,1]]){c.save();c.translate(x,hy+40);c.rotate(a);const w=118;
    fl(c,pR(-w*.62,-26,w*1.24,30,4),'#cdb48c',{d:0,h:0,v:0,i:.25,r:0});
    const top=br?[[-w/2,-h],[-w*.2,-h-26],[w*.05,-h-8],[w*.28,-h-30],[w/2,-h-6]]:[[-w/2,-h],[w/2,-h]];
    fl(c,pP([[-w/2,-20],[w/2,-20],...top.slice().reverse()]),'#e6d0aa',{d:0,h:0,v:0,i:.3,r:0});
    c.fillStyle='rgba(110,80,50,.22)';for(let i=1;i<6;i++){const xx=-w/2+i*w/6;c.fillRect(xx-3,-h+10,6,h-30);}c.fillStyle='rgba(70,40,20,.25)';c.fillRect(w*.18,-h,w*.32,h-20);
    if(!br){fl(c,pR(-w*.75,-h-36,w*1.5,36,4),'#dcc49c',{d:0,h:0,v:0,i:.25,r:0});fl(c,pR(-w*.62,-h-60,w*1.24,26,4),'#d2b88e',{d:0,h:0,v:0,i:.25,r:0});}
    c.restore();}};

/* =============== добивка по списку (рендер кусками) =============== */
// 0:05 — у Бессмертных золотой счётчик «≈ 140 000» (как у них), дальше — орда 250 000
const D4enemy7=D3.enemy;
D3.enemy=(c,t,lt,k)=>{D4enemy7(c,t,lt,k);const n=Math.round(lp(98000,148000,eo(cl((lt-.1)/1.2))));gold3(c,'≈'+fmt(n),540,300,130,{a:cl((lt-.1)/.15),glint:cl((lt-.2)/1)});};
// 0:17 — подпись «Буцефал · бычья голова» над конём на дыбах
const D3rear7=D3.rear;
D3.rear=(c,t,lt,k)=>{D3rear7(c,t,lt,k);if(lt>1.3)tag3(c,'БУЦЕФАЛ · «БЫЧЬЯ ГОЛОВА»',540,420,{s:22,a:cl((lt-1.3)/.3)});};
// 0:28 — тактика: без двух размытых кубов на переднем плане
const D3wedge7=D3.wedge;
D3.wedge=(c,t,lt,k)=>{const lay0=lay;lay=function(c2,fn,b,o){if(o&&o.k==='W2')return;return lay0(c2,fn,b,o);};try{D3wedge7(c,t,lt,k);}finally{lay=lay0;}};
// даты: Персеполь 331–330, пустыня Гедросии — 325, Гиндукуш — 329
{const F=S3.find(s=>s.d==='fall');F.h=[F.h[0],'331–330 ДО Н.Э.',F.h[2]];}
const D4march9=D4.march;
D4.march=(c,t,lt,k)=>{D4march9(c,t,lt,k);PST.hudR=(lt>=2.15&&lt<4.45)?'325 ДО Н.Э.':'329 ДО Н.Э.';};
// империя: плашка площади; наследники: первые полсекунды не чёрный экран — луч уже горит
const D4empire8=D4.empire;D4.empire=(c,t,lt,k)=>{D4empire8(c,t,lt,k);if(lt>.6&&lt<2.9)tag3(c,'≈ 5,2 МЛН КМ² · ОТ ГРЕЦИИ ДО ИНДИИ',540,1500,{s:22,a:cl((lt-.6)/.3)*cl((2.9-lt)/.3),col:'#ffd27a'});};
const D4heirs8=D4.heirs;D4.heirs=(c,t,lt,k)=>{D4heirs8(c,t,lt,k);if(lt<.6){const a=cl(1-lt/.6);c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,540,0,540,1600,[[0,`rgba(170,200,255,${.3*a})`],[1,`rgba(170,200,255,${.06*a})`]]);c.beginPath();c.moveTo(500,0);c.lineTo(580,0);c.lineTo(860,1600);c.lineTo(220,1600);c.closePath();c.fill();c.restore();}};
// Дарий не выдерживает — через новый dariusBust (с открытым ртом), а не через старый
const dariusBust7=dariusBust;
D4.darius2=(c,t,lt,k)=>{dariusBust=function(c2,x,y,s,t2,o){return dariusBust7(c2,x,y,s,t2,Object.assign({},o,{fear:1,shock:1,gasp:1,talk:.75+.25*Math.sin(t2*9),worry:1.3,pale:.6}));};
  try{D3.darius2(c,t,lt,k);}finally{dariusBust=dariusBust7;}};
