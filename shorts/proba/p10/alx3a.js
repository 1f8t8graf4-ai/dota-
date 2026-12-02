"use strict";
/* «Александр» v3 — движок верхнего слоя (02.12). Разбор Андрея и Gemini: у Династии такие же простые формы, но на каждой —
   мягкий объём, свет солнца на краях, тень на земле, честный блюр по глубине, рандом вместо сетки, зерно, пыль, боке.
   Здесь: пул холстов, свет сцены, контуры (эллипс, прямоугольник, гладкая кривая, конечность), шейдер формы shp(),
   шейдер целого силуэта uni(), слой с блюром lay(), пост: блум и обтекание светом, лучи от солнца с перекрытием, боке, зерно;
   небо, земля, полоса войска на горизонте, птицы, субтитры как у них, золотые цифры в объёме, плашки. */

/* ---------- пул холстов ---------- */
const A3P={};
function pcv(k,w=W,h=H){w=Math.ceil(w);h=Math.ceil(h);let cv=A3P[k];if(!cv||cv.width!==w||cv.height!==h){cv=mkc(w,h);A3P[k]=cv;}const g=cv.getContext('2d');reset(g);g.clearRect(0,0,w,h);return g;}

/* ---------- свет сцены: направление НА свет (экран), цвет света, цвет тени ---------- */
const LT={x:1,y:-.1,col:'#ffcf8a',sh:'#2c1236'};
function setL(dx,dy,col,sh){const l=Math.hypot(dx,dy)||1;LT.x=dx/l;LT.y=dy/l;if(col)LT.col=col;if(sh)LT.sh=sh;}
// экранный вектор → локальный (с учётом поворота/масштаба/зеркала холста); третье — масштаб
function ldir(c,vx=LT.x,vy=LT.y){const m=c.getTransform(),det=(m.a*m.d-m.b*m.c)||1;const x=(m.d*vx-m.c*vy)/det,y=(-m.b*vx+m.a*vy)/det,l=Math.hypot(x,y)||1;return [x/l,y/l,Math.sqrt(Math.abs(det))];}

/* ---------- контуры (Path2D с рамкой .b) ---------- */
function bbOf(p){let a=1e9,b=1e9,c2=-1e9,d=-1e9;for(const q of p){if(q[0]<a)a=q[0];if(q[1]<b)b=q[1];if(q[0]>c2)c2=q[0];if(q[1]>d)d=q[1];}return [a,b,c2,d];}
function pE(x,y,rx,ry,r=0){const p=new Path2D();p.ellipse(x,y,Math.abs(rx),Math.abs(ry),r,0,TAU);const m=Math.max(Math.abs(rx),Math.abs(ry));p.b=[x-m,y-m,x+m,y+m];return p;}
function pR(x,y,w,h,r){const p=new Path2D();p.roundRect(x,y,w,h,r);p.b=[x,y,x+w,y+h];return p;}
function pP(q){const p=new Path2D();p.moveTo(q[0][0],q[0][1]);for(let i=1;i<q.length;i++)p.lineTo(q[i][0],q[i][1]);p.closePath();p.b=bbOf(q);return p;}
// гладкая кривая через точки (Катмулл–Ром → Безье)
function pS(q,tn=1,closed=true){const p=new Path2D(),n=q.length,P=i=>closed?q[((i%n)+n)%n]:q[Math.max(0,Math.min(n-1,i))],m=closed?n:n-1,k=tn/6;
  p.moveTo(q[0][0],q[0][1]);
  for(let i=0;i<m;i++){const a=P(i-1),b=P(i),c2=P(i+1),d=P(i+2);p.bezierCurveTo(b[0]+(c2[0]-a[0])*k,b[1]+(c2[1]-a[1])*k,c2[0]-(d[0]-b[0])*k,c2[1]-(d[1]-b[1])*k,c2[0],c2[1]);}
  if(closed)p.closePath();p.b=bbOf(q);return p;}
// смешать два hex → hex (можно смешивать дальше)
const mixh=(h1,h2,k)=>{const a=parseInt(h1.slice(1),16),b=parseInt(h2.slice(1),16),m=(q)=>Math.round(lp(a>>q&255,b>>q&255,k));return '#'+((1<<24)|(m(16)<<16)|(m(8)<<8)|m(0)).toString(16).slice(1);};
// временно другой свет (спрайты), потом вернуть
function withL(dx,dy,fn){const sv={x:LT.x,y:LT.y,col:LT.col,sh:LT.sh};setL(dx,dy);try{return fn();}finally{Object.assign(LT,sv);}}
const nrm=(x,y)=>{const l=Math.hypot(x,y)||1;return [x/l,y/l];};
// конечность / шея / хвост: ломаная с толщинами → гладкий контур со скруглёнными концами
function pL(q,ws,cap=1,tn=1){const n=q.length,L=[],R=[];
  for(let i=0;i<n;i++){const a=q[Math.max(0,i-1)],b=q[Math.min(n-1,i+1)],[dx,dy]=nrm(b[0]-a[0],b[1]-a[1]),w=ws[i]/2;L.push([q[i][0]-dy*w,q[i][1]+dx*w]);R.push([q[i][0]+dy*w,q[i][1]-dx*w]);}
  const e=q[n-1],e0=q[n-2],s=q[0],s1=q[1],ue=nrm(e[0]-e0[0],e[1]-e0[1]),us=nrm(s[0]-s1[0],s[1]-s1[1]);
  const pts=[...L];if(cap)pts.push([e[0]+ue[0]*ws[n-1]*.5*cap,e[1]+ue[1]*ws[n-1]*.5*cap]);pts.push(...R.reverse());if(cap)pts.push([s[0]+us[0]*ws[0]*.5*cap,s[1]+us[1]*ws[0]*.5*cap]);
  return pS(pts,tn);}
// точка по углу θ (0 — вниз, + — вперёд по x) и длине
const sgp=(p,th,l)=>[p[0]+Math.sin(th)*l,p[1]+Math.cos(th)*l];

/* ---------- шейдер формы: объём по свету, низ темнее, внутренняя тень с теневой стороны, кромка света, блик ---------- */
function shp(c,p,col,o={}){if(window.FLAT5&&!o.keep){flatFill(c,p,col,o);return;}const b=p.b||[0,0,W,H],[lx,ly,k]=ldir(c);c.save();c.fillStyle=col;c.fill(p);if(o.flat){c.restore();return;}c.clip(p);
  const cx=(b[0]+b[2])/2,cy=(b[1]+b[3])/2,R=Math.hypot(b[2]-b[0],b[3]-b[1])*.5+1,x0=b[0]-6,y0=b[1]-6,w0=b[2]-b[0]+12,h0=b[3]-b[1]+12;
  const d=o.d??.42,hi=o.h??.26,v=o.v??.2;
  c.globalCompositeOperation='multiply';
  if(d>0){c.fillStyle=LG(c,cx+lx*R,cy+ly*R,cx-lx*R,cy-ly*R,[[0,'#ffffff'],[o.dk??.36,'#ffffff'],[1,mixc('#ffffff',o.sc||LT.sh,d)]]);c.fillRect(x0,y0,w0,h0);}
  if(v>0){const [dx,dy]=ldir(c,0,1);c.fillStyle=LG(c,cx-dx*R,cy-dy*R,cx+dx*R,cy+dy*R,[[0,'#ffffff'],[o.vk??.42,'#ffffff'],[1,mixc('#ffffff','#1c0e1a',v)]]);c.fillRect(x0,y0,w0,h0);}
  c.globalCompositeOperation='screen';
  if(hi>0){c.fillStyle=LG(c,cx+lx*R,cy+ly*R,cx+lx*R*.05,cy+ly*R*.05,[[0,rgba(o.lc||LT.col,hi)],[1,rgba(o.lc||LT.col,0)]]);c.fillRect(x0,y0,w0,h0);}
  if(o.s){const [sx,sy,rx,ry,a,rot]=o.s;c.save();c.translate(sx,sy);if(rot)c.rotate(rot);c.scale(1,ry/rx);c.fillStyle=RG(c,0,0,0,rx,[[0,`rgba(255,255,255,${a})`],[.5,`rgba(255,255,255,${a*.35})`],[1,'rgba(255,255,255,0)']]);c.fillRect(-rx,-rx,2*rx,2*rx);c.restore();}
  if(o.fx)o.fx(c);
  c.globalCompositeOperation='source-over';
  const iA=o.i??.3,rA=o.r??.42;
  if(iA>0||rA>0){const ib=o.ib??12,id=o.id??7,rb=o.rb??4,rd=o.rd??3.5,m=(Math.max(ib+id,rb+rd))*3;
    const q=new Path2D();q.rect(x0-m,y0-m,w0+2*m,h0+2*m);q.addPath(p);
    if(iA>0){c.shadowColor=rgba(o.ic||LT.sh,iA);c.shadowBlur=ib*k;c.shadowOffsetX=LT.x*id*k;c.shadowOffsetY=LT.y*id*k;c.fillStyle=o.ic||LT.sh;c.fill(q,'evenodd');}
    if(rA>0){const rc=o.rc||LT.col;c.shadowColor=rgba(rc,rA);c.shadowBlur=rb*k;c.shadowOffsetX=-LT.x*rd*k;c.shadowOffsetY=-LT.y*rd*k;c.fillStyle=rc;c.fill(q,'evenodd');}}
  c.restore();}
// мягкая линия-складка внутри формы
function fold(c,q,w,col,a,bl=0){c.save();c.strokeStyle=rgba(col,a);c.lineWidth=w;c.lineCap='round';c.lineJoin='round';if(bl)c.filter=`blur(${bl}px)`;c.beginPath();c.moveTo(q[0][0],q[0][1]);for(let i=1;i<q.length;i++)c.lineTo(q[i][0],q[i][1]);c.stroke();c.restore();}

/* ---------- шейдер целого силуэта (конь, слон): кромка света по краю со стороны солнца + ореол, тень по краю с другой, объём ---------- */
// fn(g) рисует плоский силуэт (части могут быть разных цветов) в координатах холста c. bb — рамка на экране (ускоряет).
function uni(c,fn,o={}){const bb=o.bb||[0,0,W,H],bx=Math.max(0,Math.floor(bb[0])),by=Math.max(0,Math.floor(bb[1])),bw=Math.min(W,Math.ceil(bb[2]))-bx,bh=Math.min(H,Math.ceil(bb[3]))-by;if(bw<=0||bh<=0)return;
  const g=pcv('U0'),m=c.getTransform();g.setTransform(m.a,m.b,m.c,m.d,m.e-bx,m.f-by);fn(g);g.setTransform(1,0,0,1,0,0);
  const S=g.canvas,d=o.rd??5;
  // объём: тёмная сторона от света и низ (поверх силуэта, альфа силуэта сохраняется)
  g.globalCompositeOperation='source-atop';
  if(o.d!==0){const R=Math.hypot(bw,bh)*.5,cx=(o.cx??bw/2),cy=(o.cy??bh/2),dd=o.d??.5;
    g.fillStyle=LG(g,cx+LT.x*R,cy+LT.y*R,cx-LT.x*R,cy-LT.y*R,[[0,rgba(LT.sh,0)],[.38,rgba(LT.sh,0)],[1,rgba(LT.sh,dd)]]);g.fillRect(0,0,bw,bh);
    g.fillStyle=LG(g,0,bh*.45,0,bh,[[0,'rgba(18,8,20,0)'],[1,`rgba(18,8,20,${o.v??.35})`]]);g.fillRect(0,0,bw,bh);
    if(o.hl!==0){g.fillStyle=LG(g,cx+LT.x*R,cy+LT.y*R,cx,cy,[[0,rgba(LT.col,o.hl??.18)],[1,rgba(LT.col,0)]]);g.fillRect(0,0,bw,bh);}}
  // тень по краю с теневой стороны
  if(o.i!==0){const s=pcv('U2');s.drawImage(S,0,0,bw,bh,0,0,bw,bh);s.globalCompositeOperation='destination-out';s.drawImage(S,0,0,bw,bh,LT.x*d*3,LT.y*d*3,bw,bh);
    s.globalCompositeOperation='source-in';s.fillStyle=LT.sh;s.fillRect(0,0,bw,bh);
    g.globalCompositeOperation='source-atop';g.globalAlpha=o.i??.55;g.filter=`blur(${d*1.6}px)`;g.drawImage(s.canvas,0,0,bw,bh,0,0,bw,bh);g.filter='none';g.globalAlpha=1;}
  // кромка света + ореол
  if(o.r!==0){const e=pcv('U1');e.drawImage(S,0,0,bw,bh,0,0,bw,bh);e.globalCompositeOperation='destination-out';e.drawImage(S,0,0,bw,bh,-LT.x*d,-LT.y*d,bw,bh);
    e.globalCompositeOperation='source-in';e.fillStyle=o.rc||LT.col;e.fillRect(0,0,bw,bh);
    g.globalCompositeOperation='source-atop';g.globalAlpha=o.r??.95;g.filter='blur(1px)';g.drawImage(e.canvas,0,0,bw,bh,0,0,bw,bh);
    g.globalCompositeOperation='screen';g.globalAlpha=(o.r??.95)*(o.halo??.5);g.filter=`blur(${d*2.2}px)`;g.drawImage(e.canvas,0,0,bw,bh,0,0,bw,bh);g.filter='none';g.globalAlpha=1;}
  if(o.post)o.post(g,bw,bh);
  c.save();reset(c);if(o.blur>.3)c.filter=`blur(${o.blur}px)`;c.globalAlpha=o.a??1;c.drawImage(S,0,0,bw,bh,bx,by,bw,bh);c.restore();}

/* ---------- слой с размытием по глубине (честный блюр, не полупрозрачность) ---------- */
function lay(c,fn,blur=0,o={}){if(blur<.4&&!o.tint&&!o.a){fn(c);return;}
  const sc=blur>7?.5:1,k=(o.k||'L')+sc,g=pcv(k,W*sc,H*sc),m=c.getTransform();g.setTransform(m.a*sc,m.b*sc,m.c*sc,m.d*sc,m.e*sc,m.f*sc);fn(g);
  if(o.tint){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.globalAlpha=o.ta??1;g.fillStyle=o.tint;g.fillRect(0,0,W*sc,H*sc);}
  c.save();reset(c);if(blur>=.4)c.filter=`blur(${blur*sc}px)`;c.globalAlpha=o.a??1;c.drawImage(g.canvas,0,0,W,H);c.restore();}

/* ---------- тени на земле ---------- */
function gsh(c,x,y,rx,ry,a=.5,col='#1a0a10'){c.save();c.translate(x,y);c.scale(1,ry/rx);c.fillStyle=RG(c,0,0,0,rx,[[0,rgba(col,a)],[.55,rgba(col,a*.55)],[1,rgba(col,0)]]);c.fillRect(-rx,-rx,2*rx,2*rx);c.restore();}
// длинная тень к зрителю (солнце за объектом): клин от точки опоры вниз
function gshLong(c,x,y,w,len,a=.45,lean=0){c.save();const g=LG(c,0,y,0,y+len,[[0,`rgba(20,8,16,${a})`],[1,'rgba(20,8,16,0)']]);c.fillStyle=g;c.beginPath();c.moveTo(x-w*.5,y);c.lineTo(x+w*.5,y);c.lineTo(x+w*.9+lean,y+len);c.lineTo(x-w*.9+lean,y+len);c.closePath();c.filter='blur(6px)';c.fill();c.restore();}

/* ---------- пост: блум/обтекание светом, лучи, боке, пыль, виньетка, зерно ---------- */
function bloom3(c,a=.3,o={}){const b=pcv('PB',270,480);b.filter=`brightness(${o.bt??.78}) contrast(${o.bc??3.2}) saturate(${o.bs??1.25}) blur(${o.bb??8}px)`;b.drawImage(c.canvas,0,0,270,480);b.filter='none';
  c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=a;c.drawImage(b.canvas,0,0,W,H);
  const b2=pcv('PB2',135,240);b2.filter='blur(9px)';b2.drawImage(b.canvas,0,0,135,240);b2.filter='none';c.globalAlpha=a*(o.wide??.7);c.drawImage(b2.canvas,0,0,W,H);c.restore();}
function zoomB(src,key,sx,sy,len,n){const d=pcv(key,270,480);d.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const k=1+len*i/(n-1);d.globalAlpha=1.25/n;d.setTransform(k,0,0,k,sx*(1-k),sy*(1-k));d.drawImage(src,0,0);}d.setTransform(1,0,0,1,0,0);d.globalAlpha=1;return d.canvas;}
// лучи от солнца: яркое в кадре размазывается от солнца — силуэты перекрывают лучи сами
function rays3(c,sx,sy,a=.6,o={}){const s=pcv('PR0',270,480);s.filter=`brightness(${o.rt??.55}) contrast(${o.rc??7}) saturate(1.4)`;s.drawImage(c.canvas,0,0,270,480);s.filter='none';
  // только яркое у солнца: радиальная маска, силуэты перекрывают сами
  const R=(o.r??170);s.globalCompositeOperation='destination-in';s.fillStyle=RG(s,sx/4,sy/4,0,R,[[0,'rgba(0,0,0,1)'],[.45,'rgba(0,0,0,.6)'],[1,'rgba(0,0,0,0)']]);s.fillRect(0,0,270,480);
  if(o.mask){s.fillStyle=o.mask(s);s.fillRect(0,0,270,480);}
  const r1=zoomB(s.canvas,'PR1',sx/4,sy/4,o.l1??.18,10),r2=zoomB(r1,'PR2',sx/4,sy/4,o.l2??.6,12);
  c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=a;c.drawImage(r2,0,0,W,H);c.restore();}
// веер лучей за героем (как графика у них): медленно вращается
function burst3(c,x,y,n,len,a,rot=0,col='#ffe2b0',bl=10){c.save();c.globalCompositeOperation='screen';c.filter=`blur(${bl}px)`;for(let i=0;i<n;i++){const an=rot+i/n*TAU,w=TAU/n*(.28+.16*H1(i*3.3)),al=a*(.5+.5*H1(i*7.1));
  c.fillStyle=RG(c,x,y,0,len,[[0,rgba(col,al)],[.5,rgba(col,al*.4)],[1,rgba(col,0)]]);c.beginPath();c.moveTo(x,y);c.arc(x,y,len,an-w/2,an+w/2);c.closePath();c.fill();}c.restore();}
// блик объектива: радужная полоса у солнца и призраки по линии через центр
function flare3(c,sx,sy,a=.5,t=0){c.save();reset(c);c.globalCompositeOperation='screen';
  const g=c.createLinearGradient(sx-60,0,sx+60,0);['rgba(255,60,60,0)','rgba(255,90,60,.5)','rgba(255,220,90,.55)','rgba(120,255,140,.45)','rgba(90,170,255,.45)','rgba(170,110,255,.35)','rgba(170,110,255,0)'].forEach((s,i)=>g.addColorStop(i/6,s));
  c.globalAlpha=a*.55;c.fillStyle=g;c.filter='blur(14px)';c.fillRect(sx-60,sy-760,120,1300);c.filter='none';
  const vx=W/2-sx,vy=H*.46-sy;for(const [f,r,al,col] of [[.35,46,.18,'#ffb070'],[.7,24,.22,'#9fd0ff'],[1.15,90,.1,'#ff9fd0'],[1.5,34,.16,'#b0ffb8']]){const x=sx+vx*f,y=sy+vy*f;c.globalAlpha=a*al;c.fillStyle=RG(c,x,y,0,r,[[0,rgba(col,.0)],[.75,rgba(col,.55)],[.9,rgba(col,.8)],[1,rgba(col,0)]]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  c.restore();}
const BKC={};
function bokSpr(col){if(BKC[col])return BKC[col];const cv=mkc(128,128),g=cv.getContext('2d');g.fillStyle=RG(g,64,64,0,64,[[0,rgba(col,.42)],[.72,rgba(col,.5)],[.86,rgba(col,.85)],[.94,rgba(col,.3)],[1,rgba(col,0)]]);g.fillRect(0,0,128,128);BKC[col]=cv;return cv;}
// боке: мягкие диски разного размера, медленно плывут; y0..y1 — полоса кадра
function bokeh3(c,t,n,seed,cols,a=1,o={}){c.save();reset(c);c.globalCompositeOperation='screen';const y0=o.y0??0,y1=o.y1??H;
  for(let i=0;i<n;i++){const h=H1(seed+i*13.7),r=(o.r0??10)+H1(seed+i*5.1)**2.2*(o.r1??80);const x=((H1(seed+i*3.3)*1.3-.15)*W+Math.sin(t*.35+i)*26+t*(o.vx??6)*(.5+h)+W*2)%(W*1.3)-W*.15;
    const y=y0+H1(seed+i*7.9)*(y1-y0)+Math.cos(t*.3+i*1.3)*22-t*(o.vy??7)*(.4+h);
    c.globalAlpha=a*(.12+.38*H1(seed+i*2.9))*(.7+.3*Math.sin(t*1.1+i*2.1));c.drawImage(bokSpr(cols[i%cols.length]),x-r,y-r,2*r,2*r);}
  c.restore();}
// пылинки в лучах: мелкие яркие точки, дрейф
function motes3(c,t,n,seed,col='#ffe2b0',a=1,o={}){c.save();reset(c);c.globalCompositeOperation='screen';const y0=o.y0??0,y1=o.y1??H;
  for(let i=0;i<n;i++){const x=(H1(seed+i*3.1)*W+t*(o.vx??14)*(0.5+H1(i))+Math.sin(t*.7+i)*14+W*4)%W,y=(y0+H1(seed+i*7.3)*(y1-y0)-t*(o.vy??10)*(.5+H1(i*5))+Math.sin(t*.5+i*3)*10),r=1+H1(seed+i*1.7)**3*4;
    c.globalAlpha=a*(.25+.6*H1(seed+i*9.1))*(.5+.5*Math.sin(t*2+i));c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  c.restore();}
// виньетка как у них: чёрное сверху и снизу, бока темнее
function vig3(c,a=1){c.save();reset(c);c.fillStyle=LG(c,0,0,0,H,[[0,`rgba(4,4,8,${.96*a})`],[.065,`rgba(4,4,8,${.7*a})`],[.17,`rgba(4,4,8,${.18*a})`],[.3,'rgba(4,4,8,0)'],[.62,'rgba(4,4,8,0)'],[.8,`rgba(4,4,8,${.5*a})`],[.93,`rgba(4,4,8,${.88*a})`],[1,`rgba(4,4,8,${.97*a})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=LG(c,0,0,W,0,[[0,`rgba(4,4,8,${.62*a})`],[.16,'rgba(4,4,8,0)'],[.84,'rgba(4,4,8,0)'],[1,`rgba(4,4,8,${.62*a})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=RG(c,W/2,H*.48,H*.3,H*.75,[[0,'rgba(0,0,0,0)'],[1,`rgba(0,0,0,${.35*a})`]]);c.fillRect(0,0,W,H);c.restore();}
// цветокор: S-кривая и тёплый тон
function grade3(c,warm='#ff9a5a',a=.07){c.save();reset(c);c.globalCompositeOperation='soft-light';c.globalAlpha=a;c.fillStyle=warm;c.fillRect(0,0,W,H);c.restore();}

/* ---------- небо на закате ---------- */
const SKY={
  dusk:[[0,'#0e1032'],[.22,'#1f1f58'],[.4,'#432c70'],[.56,'#833c74'],[.7,'#c85758'],[.82,'#ec824a'],[.92,'#fca85a'],[1,'#ffd08a']],
  late:[[0,'#0f1233'],[.3,'#272465'],[.55,'#5f3378'],[.75,'#b94b66'],[.9,'#f0844e'],[1,'#ffc06a']],
  warm:[[0,'#3b2a5c'],[.3,'#8a4a6e'],[.55,'#d8705a'],[.8,'#f7a557'],[1,'#ffd98e']]};
function sky3(c,t,o){const hy=o.hy,sx=o.sx??800,pal=SKY[o.pal||'dusk'];
  c.fillStyle=LG(c,0,o.top??-200,0,hy+30,pal);c.fillRect(-200,(o.top??-200),W+400,hy+230-(o.top??-200));
  // солнце: огромное тёплое свечение, ядро
  const sy=o.sy??hy-10,sr=o.sr??1;
  c.save();c.globalCompositeOperation='screen';
  c.fillStyle=RG(c,sx,sy,0,900*sr,[[0,'rgba(255,180,105,.34)'],[.35,'rgba(255,140,80,.13)'],[1,'rgba(255,120,80,0)']]);c.fillRect(-200,-200,W+400,hy+400);
  c.fillStyle=RG(c,sx,sy,0,300*sr,[[0,'rgba(255,245,200,.85)'],[.25,'rgba(255,215,140,.45)'],[1,'rgba(255,190,110,0)']]);c.fillRect(sx-400*sr,sy-400*sr,800*sr,800*sr);
  c.fillStyle=RG(c,sx,sy,0,70*sr,[[0,'rgba(255,255,245,1)'],[.6,'rgba(255,250,215,.95)'],[1,'rgba(255,235,170,0)']]);c.fillRect(sx-80*sr,sy-80*sr,160*sr,160*sr);
  c.restore();
  // перистые полосы облаков
  c.save();c.globalCompositeOperation='screen';const cs=o.clouds??10;
  for(let i=0;i<cs;i++){const y=hy*(.22+.62*H1(i*4.1+(o.seed||0))),w=380+H1(i*2.7)*700,x=(H1(i*9.3+(o.seed||0))*1.4-.2)*W+t*(4+3*H1(i)),h=4+H1(i*5.5)*12,al=.08+.16*H1(i*7.7)*(y/hy);
    c.fillStyle=LG(c,x-w/2,0,x+w/2,0,[[0,'rgba(255,190,170,0)'],[.3,`rgba(255,200,180,${al})`],[.7,`rgba(255,215,190,${al})`],[1,'rgba(255,190,170,0)']]);c.beginPath();c.ellipse(x,y,w/2,h,0,0,TAU);c.fill();
    c.fillStyle=`rgba(80,30,80,${al*.6})`;c.beginPath();c.ellipse(x+20,y+h*1.2,w*.4,h*.6,0,0,TAU);c.fill();}
  c.restore();
  // звёзды у верха
  if(o.stars!==0){c.save();for(let i=0;i<40;i++){const x=H1(i*3.7)*W,y=H1(i*8.1)*hy*.45,a=(.2+.5*H1(i*2.3))*(.6+.4*Math.sin(t*2+i))*(1-y/(hy*.45));c.fillStyle=`rgba(255,240,230,${a*(o.stars??.6)})`;c.fillRect(x,y,2,2);}c.restore();}}
// птицы: «галочки», машут крыльями
function birds3(c,t,n,seed,o={}){c.save();c.strokeStyle=o.col||'rgba(40,16,30,.8)';c.lineCap='round';c.lineJoin='round';
  for(let i=0;i<n;i++){const s=(o.s??1)*(.5+H1(seed+i*3.3)*.9),x=((H1(seed+i*5.1)*W*1.2+t*(o.v??40)*(.6+H1(i))*(o.dir??1))%(W*1.3)+W*1.3)%(W*1.3)-W*.15,y=(o.y0??300)+H1(seed+i*7.7)*((o.y1??900)-(o.y0??300))+Math.sin(t*1.3+i)*8;
    const f=Math.sin(t*(9+H1(i*2)*4)+i*2.1),w=14*s,hh=6*s*f;c.lineWidth=2.6*s;c.beginPath();c.moveTo(x-w,y-hh);c.quadraticCurveTo(x-w*.4,y-hh*.3-2*s,x,y+1.5*s);c.quadraticCurveTo(x+w*.4,y-hh*.3-2*s,x+w,y-hh);c.stroke();}
  c.restore();}

/* ---------- земля: равнина в перспективе, полосы света от солнца, крапинки, камни ---------- */
// проекция земли: горизонт hy, высота камеры hc, фокус f; точка (X, Z) → [x, y, масштаб пикс/м]
function gcam(o){const hy=o.hy,f=o.f??1100,hc=o.hc??10,cx=o.cx??W/2,x0=o.x0??0,z0=o.z0??0;return {hy,f,hc,cx,P:(X,Z)=>{const z=Math.max(.3,Z-z0);return [cx+f*(X-x0)/z,hy+f*hc/z,f/z];},Z:y=>f*hc/Math.max(1,y-hy)+z0};}
function ground3(c,t,o){const hy=o.hy,sx=o.sx??800;
  c.fillStyle=LG(c,0,hy,0,H+200,o.pal||[[0,'#eeb07c'],[.04,'#d88a56'],[.14,'#a8603a'],[.34,'#6a3424'],[.6,'#2c1416'],[1,'#0c070a']]);c.fillRect(-200,hy,W+400,H+400-hy);
  // блеск солнца у горизонта
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,hy,0,600,[[0,'rgba(255,215,150,.3)'],[.4,'rgba(255,170,100,.1)'],[1,'rgba(255,150,90,0)']]);c.save();c.translate(sx,hy);c.scale(1.6,.32);c.translate(-sx,-hy);c.fillRect(sx-700,hy-700,1400,1400);c.restore();
  // полосы света по земле от солнца
  if(o.beams!==0)for(const [a0,w,al] of (o.beamList||[[-.42,.05,.16],[-.18,.03,.12],[.12,.06,.1]])){const len=2400;c.fillStyle=LG(c,sx,hy,sx+Math.sin(a0)*len,hy+Math.cos(a0)*len,[[0,`rgba(255,215,160,${al*(o.beams??1)})`],[1,'rgba(255,200,150,0)']]);
    c.beginPath();c.moveTo(sx,hy);c.lineTo(sx+Math.sin(a0-w)*len,hy+Math.cos(a0-w)*len);c.lineTo(sx+Math.sin(a0+w)*len,hy+Math.cos(a0+w)*len);c.closePath();c.fill();}
  c.restore();
  // фактура: крапинки и штрихи в перспективе
  if(o.tex!==0){const G=o.g||gcam({hy,f:1100,hc:10});c.save();for(let i=0;i<(o.nTex??700);i++){const X=(H1(i*3.13+7)-.5)*160,Z=1.5+H1(i*7.77+1)**1.6*120;const [x,y,s]=G.P(X,Z);if(y>H+20||x<-50||x>W+50)continue;
    const l=H1(i*1.9),r=Math.max(.6,s*(.025+.05*H1(i*5.3)));c.fillStyle=l<.6?`rgba(60,24,18,${.25+.25*H1(i*2.2)})`:`rgba(255,215,170,${.12+.2*H1(i*4.4)})`;c.beginPath();c.ellipse(x,y,r*2.4,r*.7,0,0,TAU);c.fill();}c.restore();}}
// камни/галька с объёмом и тенью
function pebbles3(c,t,G,n,seed,o={}){c.save();for(let i=0;i<n;i++){const X=(H1(seed+i*3.7)-.5)*(o.wx??40),Z=(o.z0??2)+H1(seed+i*5.9)**1.3*(o.zr??30);const [x,y,s]=G.P(X,Z);if(y>H+40)continue;
    const r=s*(.05+.09*H1(seed+i*2.2))*(o.k??1),jy=(o.jump?o.jump(i,X,Z):0)*s;
    gsh(c,x+r*.4,y+r*.15,r*1.5,r*.45,.45);
    c.fillStyle=RG(c,x-r*.3,y-r*.55-jy,r*.1,r*1.2,[[0,o.hi||'#8a5a42'],[.6,o.col||'#4a2a22'],[1,o.dk||'#2a1414']]);c.beginPath();c.ellipse(x,y-r*.45-jy,r,r*.72,0,0,TAU);c.fill();}c.restore();}

/* ---------- полоса войска на горизонте: тысячи крошечных фигур, копья, флажки, дымка ---------- */
function band3(c,t,o){const hy=o.hy,x0=o.x0??-40,x1=o.x1??W+40,h=o.h??26,cols=o.cols||['#3a2440','#5a2a3a','#2c2a50','#6a3a2a'],flags=o.flags||['#c03030','#3050c0','#e0b040','#7a3aa0','#e06030'];
  c.save();const n=Math.floor((x1-x0)/2.2);
  for(let i=0;i<n;i++){const x=x0+i*2.2+H1(i*3.1)*2,hh=h*(.55+.45*H1(i*7.3)),y=hy+(o.dy??0)+H1(i*1.7)*3;c.fillStyle=cols[i%cols.length];c.fillRect(x,y-hh,2.4,hh);}
  c.strokeStyle='rgba(40,25,40,.75)';c.lineWidth=1.2;c.beginPath();for(let i=0;i<n/3;i++){const x=x0+H1(i*5.7)*(x1-x0),y=hy+(o.dy??0);c.moveTo(x,y-h*.4);c.lineTo(x+H1(i)*2-1,y-h*(1.4+H1(i*2.3)*.9));}c.stroke();
  for(let i=0;i<(o.nf??60);i++){const x=x0+H1(i*9.1+3)*(x1-x0),y=hy+(o.dy??0)-h*(1.3+H1(i*4.4)*.9),w=7+H1(i*2.9)*6,wv=Math.sin(t*4+i)*1.5;c.fillStyle=flags[i%flags.length];c.beginPath();c.moveTo(x,y);c.lineTo(x+w,y+2+wv);c.lineTo(x,y+5);c.closePath();c.fill();c.fillStyle='rgba(30,20,30,.8)';c.fillRect(x-.6,y,1.2,h*.9);}
  // дымка горизонта
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy-h*2.4,0,hy+h,[[0,'rgba(255,190,150,0)'],[.6,`rgba(255,180,150,${(o.haze??.35)*.55})`],[1,'rgba(255,190,150,.05)']]);c.fillRect(x0,hy-h*2.4,x1-x0,h*3.4);
  c.restore();}

/* ---------- субтитры как у них: кусок 1–3 слова капсом, сказанное белым, ключевое оранжевым, несказанное бледным ---------- */
function sub3(c,ws,o={}){if(!ws.length)return;c.save();reset(c);font(c,{f:'O',w:700,s:o.s||124,ls:0});const sp=c.measureText(' ').width*.62;
  const m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,(o.max||960)/tot);
  c.translate(540,o.y||1232);c.scale(sc,sc);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.miterLimit=2;
  for(let i=0;i<ws.length;i++){const w=ws[i],pop=w.on?1+.1*Math.exp(-w.age*14)*Math.cos(w.age*20):1;c.save();c.translate(x+m[i]/2,0);c.scale(pop,pop);c.translate(-m[i]/2,0);
    if(!w.on){c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=14;c.fillStyle='rgba(255,246,236,.26)';c.fillText(w.t,0,4);}
    else{c.shadowColor='rgba(0,0,0,.75)';c.shadowBlur=22;c.shadowOffsetY=8;c.strokeStyle='rgba(28,10,6,.92)';c.lineWidth=13;c.strokeText(w.t,0,4);c.shadowColor='rgba(0,0,0,0)';
      if(w.acc){c.fillStyle=LG(c,0,-50,0,55,[[0,'#ffd38a'],[.45,'#ff9a3a'],[1,'#ff6418']]);c.fillText(w.t,0,4);}
      else{c.fillStyle=LG(c,0,-50,0,55,[[0,'#ffffff'],[.6,'#fff8f0'],[1,'#e8dccf']]);c.fillText(w.t,0,4);}}
    c.restore();x+=m[i]+sp;}c.restore();}

/* ---------- золотые цифры в объёме: выдавливание, обводка, градиент, фактура, блик ---------- */
function gold3(c,str,x,y,s,o={}){const g=pcv('G3',W,Math.ceil(s*2.2));font(g,{f:'O',w:700,s});g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.miterLimit=2;
  const cy=s*1.0,dep=Math.round(s*.085);
  // тень под цифрами
  g.save();g.shadowColor='rgba(20,6,0,.65)';g.shadowBlur=s*.25;g.shadowOffsetY=s*.12;g.fillStyle='#3a1606';g.fillText(str,W/2+dep*.3,cy+dep);g.restore();
  // выдавливание вниз-вправо
  for(let i=dep;i>0;i--){g.fillStyle=mixc('#5a2208','#a85412',1-i/dep);g.fillText(str,W/2+i*.3,cy+i);}
  g.strokeStyle='#3a1606';g.lineWidth=s*.075;g.strokeText(str,W/2,cy);
  // лицо цифр
  const f=pcv('G4',W,Math.ceil(s*2.2));font(f,{f:'O',w:700,s});f.textAlign='center';f.textBaseline='middle';
  f.fillStyle=LG(f,0,cy-s*.5,0,cy+s*.5,[[0,'#fffbe0'],[.18,'#fff0a8'],[.5,'#ffd25a'],[.78,'#f6a72e'],[1,'#e07c14']]);f.fillText(str,W/2,cy);
  f.globalCompositeOperation='source-atop';
  // фаска сверху: светлый край
  f.fillStyle='rgba(255,255,240,.55)';f.fillText(str,W/2,cy-s*.025);f.fillStyle=LG(f,0,cy-s*.5,0,cy+s*.5,[[0,'#fff6c8'],[.18,'#ffe98f'],[.5,'#ffcb4e'],[.78,'#f29f26'],[1,'#da7410']]);f.fillText(str,W/2,cy+s*.012);
  // фактура
  for(let i=0;i<260;i++){const xx=W/2+(H1(i*3.3)-.5)*s*str.length*.6,yy=cy+(H1(i*7.1)-.5)*s;f.fillStyle=H1(i*2.2)<.5?'rgba(160,80,10,.18)':'rgba(255,255,220,.22)';f.fillRect(xx,yy,2+H1(i)*3,1.5);}
  // бегущий блик
  if(o.glint!=null){const gx=W/2+(o.glint*2-1)*s*str.length*.45;f.fillStyle=LG(f,gx-s*.4,0,gx+s*.4,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.75)'],[1,'rgba(255,255,255,0)']]);f.fillRect(0,0,W,s*2.2);}
  g.drawImage(f.canvas,0,0);
  c.save();c.translate(x,y);c.scale(o.k??1,o.k??1);c.globalAlpha*=o.a??1;c.drawImage(g.canvas,-W/2,-cy);c.restore();}
// плашка: тёмная, тонкая золотая рамка, моноширинный текст капсом
function tag3(c,txt,x,y,o={}){c.save();font(c,{f:'J',w:700,s:o.s||22,ls:3});const w=c.measureText(txt).width+(o.px??26),h=(o.s||22)*1.75;c.globalAlpha*=o.a??1;
  c.fillStyle='rgba(18,10,8,.82)';c.strokeStyle=o.bc||'rgba(255,190,90,.75)';c.lineWidth=2;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,4);c.fill();c.stroke();
  c.fillStyle=o.col||'#ffb24a';c.textAlign='center';c.textBaseline='middle';c.fillText(txt,x+1.5,y+1);
  if(o.br){c.strokeStyle='rgba(255,230,190,.85)';c.lineWidth=3;const [bx,by,bw,bh]=o.br,L=22;for(const [px,py,dx,dy] of [[bx,by,1,1],[bx+bw,by,-1,1],[bx,by+bh,1,-1],[bx+bw,by+bh,-1,-1]]){c.beginPath();c.moveTo(px,py+dy*L);c.lineTo(px,py);c.lineTo(px+dx*L,py);c.stroke();}}
  c.restore();}
