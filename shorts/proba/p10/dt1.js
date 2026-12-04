"use strict";
/* «Духless» — проба toon (01.12, Андрей: «нарисуй в стиле каких-то скиллов… качественно, как в Династии»).
   Люди — мультяшные, но целиком: руки, ноги, рот с зубами. Обводка одной толщины на любом плане, плоский цвет,
   тень одним пятном, контровой свет от источника в кадре; фон — той же рукой.
   Приёмы движка — по toon.js (стиль scifi-toon библиотеки Lemo-Opuscar), шаг — по gait.ts (скилл line-art-animation).
   Кадры: node render.mjs dt1 - <папка> shots 1,6,12;  ролик: N=… node render.mjs dt1 - out.mp4

   Код по мотивам (MIT):
   toon.js — Copyright (c) 2026 SecondFirst Pty Ltd, trading as LemoLab (github.com/lemomo-ai/lemo-opuscar);
   gait.ts — Copyright (c) 2026 JDhruv14 (line-art-animation).
   Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
   documentation files (the "Software"), to deal in the Software without restriction, including without limitation
   the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to
   permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright
   notice and this permission notice shall be included in all copies or substantial portions of the Software.
   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND. */
(function(){
const PI=Math.PI;
/* ================= движок ================= */
const T={g:null,M:[1,0,0,1,0,0],ST:[],boil:0,amp:.75,sid:0,lw:5,INK:'#1b1520'};
const push=()=>T.ST.push(T.M.slice()),pop=()=>{T.M=T.ST.pop();};
function tr(x,y){const M=T.M;T.M=[M[0],M[1],M[2],M[3],M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]];}
function rot(a){const M=T.M,c=Math.cos(a),s=Math.sin(a);T.M=[M[0]*c+M[2]*s,M[1]*c+M[3]*s,-M[0]*s+M[2]*c,-M[1]*s+M[3]*c,M[4],M[5]];}
function sc(sx,sy){if(sy===undefined)sy=sx;const M=T.M;T.M=[M[0]*sx,M[1]*sx,M[2]*sy,M[3]*sy,M[4],M[5]];}
const txp=(x,y)=>{const M=T.M;return[M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]];};
const zoom=()=>{const M=T.M;return Math.sqrt(Math.abs(M[0]*M[3]-M[1]*M[2]));};
function tframe(t,g){T.g=g;T.boil=Math.floor(t*10+1e-6)%3;T.sid=0;T.M=[1,0,0,1,0,0];T.ST.length=0;}
const fr=x=>x-Math.floor(x);
const hsh=n=>fr(Math.sin(n*12.9898+78.233)*43758.5453);
function vn(x){const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hsh(i),hsh(i+1),u);}
// точки фигур (локальные координаты)
function El(cx,cy,rx,ry,n,a0){n=n||Math.max(18,Math.min(96,Math.round((rx+ry)*zoom()*.3)));a0=a0||0;const p=[];for(let i=0;i<n;i++){const a=a0+i/n*TAU;p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry]);}return p;}
function A(cx,cy,rx,ry,a0,a1,n){n=n||20;const p=[];for(let i=0;i<=n;i++){const a=lerp(a0,a1,i/n);p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry]);}return p;}
function S(c,closed,k){if(closed===undefined)closed=true;k=k||8;const n=c.length,out=[],P=i=>closed?c[(i+n)%n]:c[Math.max(0,Math.min(n-1,i))],m=closed?n:n-1;
  for(let i=0;i<m;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t;
    out.push([0,1].map(d=>.5*(2*p1[d]+(-p0[d]+p2[d])*t+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*t2+(-p0[d]+3*p1[d]-3*p2[d]+p3[d])*t3)));}}
  if(!closed)out.push(c[n-1]);return out;}
function Qd(a,c,b,n){n=n||14;const p=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t;p.push([u*u*a[0]+2*u*t*c[0]+t*t*b[0],u*u*a[1]+2*u*t*c[1]+t*t*b[1]]);}return p;}
const R=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
function RR(x,y,w,h,r){r=Math.min(r,w/2,h/2);const p=[],c=[[x+w-r,y+r,-PI/2],[x+w-r,y+h-r,0],[x+r,y+h-r,PI/2],[x+r,y+r,PI]];for(const [cx,cy,a] of c)for(let i=0;i<=6;i++){const b=a+i/6*PI/2;p.push([cx+Math.cos(b)*r,cy+Math.sin(b)*r]);}return p;}
const mv=(p,dx,dy)=>p.map(q=>[q[0]+dx,q[1]+dy]);
// трубка по ломаной оси (рукав, штанина): оси — точки, ширины — по точкам, края скруглены
function tube(axis,ws,caps){const c=S(axis,false,10),n=c.length,L=[],Rr=[];const wAt=i=>{const u=i/(n-1)*(ws.length-1),k=Math.min(ws.length-2,Math.floor(u));return lerp(ws[k],ws[k+1],u-k);};
  for(let i=0;i<n;i++){const a=c[Math.max(0,i-1)],b=c[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;const w=wAt(i)/2;L.push([c[i][0]-dy*w,c[i][1]+dx*w]);Rr.push([c[i][0]+dy*w,c[i][1]-dx*w]);}
  const out=[...L];const e=c[n-1],e0=c[n-2],ea=Math.atan2(e[1]-e0[1],e[0]-e0[0]);if(!caps||caps[1])out.push(...A(e[0],e[1],ws[ws.length-1]/2,ws[ws.length-1]/2,ea+PI/2,ea-PI/2,8).slice(1,-1));
  out.push(...Rr.reverse());const s=c[0],s1=c[1],sa=Math.atan2(s1[1]-s[1],s1[0]-s[0]);if(!caps||caps[0])out.push(...A(s[0],s[1],ws[0]/2,ws[0]/2,sa-PI/2,sa-PI*1.5,8).slice(1,-1));return out;}
// экран: перевод, передискретизация, «живая» линия
function scr(pts,closed){const s=pts.map(p=>txp(p[0],p[1])),out=[],step=6;let acc=0;const n=closed?s.length:s.length-1;out.push(s[0]);
  for(let i=0;i<n;i++){const a=s[i],b=s[(i+1)%s.length],d=Math.hypot(b[0]-a[0],b[1]-a[1]);let pos=step-acc;while(pos<d){const u=pos/d;out.push([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u]);pos+=step;}acc=d-(pos-step);}
  if(!closed)out.push(s[s.length-1]);return out;}
function boilP(s,closed,amp,seed){if(amp<=0||s.length<3)return s;const n=s.length,out=new Array(n);
  for(let i=0;i<n;i++){const ia=closed?s[(i-1+n)%n]:s[Math.max(0,i-1)],ib=closed?s[(i+1)%n]:s[Math.min(n-1,i+1)];let nx=-(ib[1]-ia[1]),ny=ib[0]-ia[0];const l=Math.hypot(nx,ny)||1;nx/=l;ny/=l;
    const x=i*6/40;let v=vn(x+seed)*2-1;if(closed){v=lerp(v,vn(x-n*6/40+seed)*2-1,i/n);}const d=(v*.85+(vn(x*2.3+seed*1.7+50)*2-1)*.3)*amp;out[i]=[s[i][0]+nx*d,s[i][1]+ny*d];}return out;}
function pth(s,closed){const P=new Path2D();P.moveTo(s[0][0],s[0][1]);for(let i=1;i<s.length;i++)P.lineTo(s[i][0],s[i][1]);if(closed)P.closePath();return P;}
// главная: залить → тень/свет внутри (clip) → обвести. fill — цвет или функция (градиент в экранных координатах)
function shp(pts,o){o=o||{};const closed=o.closed!==false,id=T.sid++;const seed=hsh(id*1.37+3)*90+T.boil*23.7;
  let s=scr(pts,closed);s=boilP(s,closed,(o.boil===undefined?1:o.boil)*T.amp,seed);const P=pth(s,closed),g=T.g;g.setTransform(1,0,0,1,0,0);
  if(o.alpha!==undefined)g.globalAlpha=o.alpha;
  if(o.fill&&closed){g.fillStyle=typeof o.fill==='function'?o.fill():o.fill;g.fill(P);}
  if(o.shade){g.save();g.clip(P);o.shade(P);g.restore();g.setTransform(1,0,0,1,0,0);}
  if(o.stroke!==false&&o.line!==null){g.lineWidth=(o.lw===undefined?T.lw:o.lw);g.lineJoin='round';g.lineCap='round';g.strokeStyle=o.line||T.INK;g.stroke(P);}
  if(o.alpha!==undefined)g.globalAlpha=1;return P;}
const fo=(pts,fill,o)=>shp(pts,Object.assign({},o||{},{fill,stroke:false}));
const st=(pts,lw,o)=>shp(pts,Object.assign({},o||{},{closed:false,lw:lw||T.lw}));
// градиенты в локальных координатах
function LGl(x0,y0,x1,y1,stops){const a=txp(x0,y0),b=txp(x1,y1);return lg(T.g,a[0],a[1],b[0],b[1],stops);}
function RGl(x,y,r,stops){const a=txp(x,y),z=zoom();return rg(T.g,a[0],a[1],0,a[0],a[1],r*z,stops);}
function sideSh(pts,base,shadow,dx,dy){fo(pts,shadow,{boil:.35});fo(mv(pts,dx,dy),base,{boil:.35});}
// плоская тень и контровой свет внутри фигуры: тень — та же фигура, сдвинутая к свету; свет — полоска по краю со стороны источника
function shadeIn(pts,col,dx,dy){fo(mv(pts,dx,dy),col,{boil:.4});}
function rimIn(pts,rim,base,dx,dy){fo(pts,rim,{boil:.3});fo(mv(pts,dx,dy),base,{boil:.3});}
const ink=(a)=>`rgba(27,21,32,${a})`;
// ровный тонкий контровой свет по всему краю (внутри фигуры)
function edge(P,col,w){const g=T.g;g.save();g.setTransform(1,0,0,1,0,0);g.lineWidth=w*2;g.lineJoin='round';g.strokeStyle=col;g.stroke(P);g.restore();}

/* ================= общее ================= */
function sfont(w,s,f){return `${w} ${s}px ${f}`;}
function glow(c,x,y,r,col,a){c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=a===undefined?1:a;c.fillStyle=rg(c,x,y,0,x,y,r,[[0,col],[.25,rgba(col,.45)],[.6,rgba(col,.12)],[1,rgba(col,0)]]);c.fillRect(x-r,y-r,2*r,2*r);c.restore();}
function rgba(hex,a){if(hex.startsWith('rgba'))return hex;const h=hex.replace('#','');const n=parseInt(h.length===3?h.split('').map(x=>x+x).join(''):h,16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`;}
function dust(c,t,n,col,seed,a,box){c.save();reset(c);c.globalCompositeOperation='screen';const [bx,by,bw,bh]=box||[0,0,W,H];
  for(let i=0;i<n;i++){const r0=hsh(seed+i*3.1),r1=hsh(seed+i*7.3),r2=hsh(seed+i*1.7);const x=bx+fr(r0+t*(.004+.01*r2)+Math.sin(t*.5+i)*.01)*bw,y=by+fr(r1-t*(.006+.012*r0))*bh,r=1.5+r2*r2*5;
    c.globalAlpha=a*(.4+.6*Math.abs(Math.sin(t*.8+i*1.3)));c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();}
// виньетка Династии: тяжёлая сверху и снизу
function dyVig(c,top,bot){c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,`rgba(4,4,8,${top})`],[.12,`rgba(4,4,8,${top*.35})`],[.28,'rgba(4,4,8,0)'],[.68,'rgba(4,4,8,0)'],[.86,`rgba(4,4,8,${bot*.55})`],[1,`rgba(4,4,8,${bot})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,0,W,0,[[0,'rgba(4,4,8,.45)'],[.14,'rgba(4,4,8,0)'],[.86,'rgba(4,4,8,0)'],[1,'rgba(4,4,8,.45)']]);c.fillRect(0,0,W,H);c.restore();}

/* ================= Макс ================= */
// Ноги на y=0, рост ≈ 950, вид со спины, контровой свет. P: {br — вдох 0..1, tilt — наклон головы, rim — цвет кромки, light — сдвиг к свету}
const MX={skin:'#e7b08f',skinS:'#b97f62',hair:'#2b1d17',hairS:'#1a1210',suit:'#2c3b57',suitS:'#1b2639',shirt:'#eef0f2',shirtS:'#c9ced6',shoe:'#17141a',shoeS:'#0d0b10',bag:'#16161b',bagS:'#0c0c10'};
function maxBack(P){const br=P.br||0,L=P.light||[-7,3],rim=P.rim||'#ffd38c',rimC='rgba(255,226,180,.55)';
  const sT='#34466a',sB='#1a2336',skin='#9c624f',ear='#c8684e';
  const suitG=(y0,y1)=>()=>LGl(0,y0,0,y1,[[0,sT],[1,sB]]);
  fo(S([[-120,-6],[120,-6],[200,60],[150,190],[-150,190],[-200,60]]),'rgba(4,5,10,.5)',{boil:0}); // тень на полу — к нам
  // ноги: левая чуть согнута (вес на правой)
  const legs=[[-1,[-46,-452],[-42,-246],[-48,-38]],[1,[46,-456],[50,-244],[54,-36]]];
  for(const [sx,hp,kn,an] of legs){const tl=tube([hp,kn,an],[96,72,60],[0,1]);
    shp(tl,{fill:suitG(-450,0),shade:P0=>{edge(P0,'rgba(255,214,160,.35)',1.8);fo(tl,'rgba(255,200,140,.55)');fo(mv(tl,-3.2,L[1]),suitG(-450,0),{boil:.3});
      fo(tube([[hp[0]-sx*16,hp[1]],[kn[0]-sx*16,kn[1]],[an[0]-sx*14,an[1]]],[30,24,20]),'rgba(10,14,24,.35)',{boil:.3});}});
    st(Qd([kn[0]-20,kn[1]+14],[kn[0]+2,kn[1]+24],[kn[0]+20,kn[1]+12]),2.6,{line:ink(.55)});st(Qd([an[0]-24,an[1]-26],[an[0],an[1]-18],[an[0]+24,an[1]-26]),2.4,{line:ink(.45)});
    const sh=S([[an[0]-30,an[1]+12],[an[0]-27,an[1]-12],[an[0]+27,an[1]-12],[an[0]+31,an[1]+12],[an[0]+24,an[1]+36],[an[0]-24,an[1]+36]]);
    shp(sh,{fill:MX.shoe,shade:P0=>{edge(P0,'rgba(255,214,160,.5)',2);fo(R(an[0]-40,an[1]+26,80,14),'#050407');}});
  }
  const by=-br*4;
  // руки: плечо — локоть в сторону — кисть в кармане брюк
  for(const sx of [-1,1]){const sh=[sx*104,-716+by],el=[sx*128,-562],wr=[sx*84,-476];const arm=tube([sh,el,wr],[64,56,48],[1,0]);
    shp(arm,{fill:suitG(-720,-470),shade:P0=>{edge(P0,rimC,2.2);fo(arm,rim);fo(mv(arm,(sx>0?L[0]:-L[0]*.4),L[1]),suitG(-720,-470),{boil:.3});
      fo(tube([[sh[0]-sx*14,sh[1]+22],[el[0]-sx*18,el[1]],[wr[0]-sx*12,wr[1]]],[22,18,14]),'rgba(10,14,24,.4)',{boil:.3});}});
    st(Qd([el[0]-sx*24,el[1]-20],[el[0]-sx*4,el[1]-4],[el[0]-sx*20,el[1]+16]),2.6,{line:ink(.6)});}
  // пиджак: плечи покатые, талия, полы чуть шире бёдер, шлица
  const J=S([[-40,-754+by],[-84,-742+by],[-110,-718+by],[-108,-664],[-96,-604],[-90,-560],[-94,-500],[-98,-440],[-96,-414],[-40,-408],[0,-410],[40,-408],[96,-414],[98,-440],[94,-500],[90,-560],[96,-604],[108,-664],[110,-718+by],[84,-742+by],[40,-754+by]]);
  shp(J,{fill:suitG(-760,-410),shade:P0=>{edge(P0,rimC,2.4);fo(J,rim);fo(mv(J,L[0],L[1]+1),suitG(-760,-410),{boil:.3});
    fo(S([[-130,-760],[-60,-750],[-70,-600],[-64,-420],[-140,-420]]),'rgba(8,12,22,.32)',{boil:.35});
    fo(R(-140,-440,280,36),'rgba(8,12,22,.35)',{boil:.3});}});
  st([[0,-750+by],[0,-472]],3,{line:ink(.75)});st([[0,-472],[6,-410]],3,{line:ink(.75)});
  st(Qd([-90,-560],[-56,-550],[-26,-556]),2.6,{line:ink(.45)});st(Qd([90,-560],[56,-550],[26,-556]),2.6,{line:ink(.45)});
  st(Qd([-104,-700],[-96,-640],[-92,-600]),2.4,{line:ink(.4)});st(Qd([104,-700],[96,-640],[92,-600]),2.4,{line:ink(.4)});
  // шея (уходит в затылок) и воротники
  const nk=S([[-40,-748+by],[-34,-860],[34,-860],[40,-748+by]]);shp(nk,{fill:skin,stroke:false,shade:P0=>{edge(P0,'rgba(255,190,140,.6)',2.4);fo(R(-60,-790+by,120,40),'rgba(40,20,20,.35)',{boil:.3});}});
  st([[-40,-748+by],[-35,-820]],4.6);st([[40,-748+by],[35,-820]],4.6);
  const col=S([[-40,-782+by],[0,-788+by],[40,-782+by],[48,-754+by],[0,-748+by],[-48,-754+by]]);shp(col,{fill:'#a7afba',shade:P0=>edge(P0,'rgba(255,240,214,.8)',2.4)});
  const jc=S([[-64,-760+by],[0,-772+by],[64,-760+by],[78,-742+by],[0,-750+by],[-78,-742+by]]);shp(jc,{fill:sT,shade:P0=>{edge(P0,rimC,2);fo(jc,rim);fo(mv(jc,L[0],L[1]),sT);}});
  push();tr(0,-806+by);rot(P.tilt||0);sc(1.06);headBack2({skin,ear,rim});pop();
}
// голова со спины: уши на просвет, стрижка — короткий затылок с переходом, объём сверху; начало координат — у линии роста волос
function headBack2(c){
  for(const sx of [-1,1]){const x=sx*60;const e=S([[x,-74],[x+sx*14,-82],[x+sx*19,-60],[x+sx*15,-38],[x+sx*5,-26],[x-sx*2,-34]]);
    shp(e,{fill:c.ear,lw:4.2,shade:P0=>{fo(mv(e,-sx*4,0),'#ee9066',{boil:.3});st(A(x+sx*9,-54,5,13,-PI/2,PI/2),2.2,{line:'rgba(90,30,20,.55)'});}});}
  const hG=()=>LGl(0,-170,0,0,[[0,'#3c2b22'],[.78,'#22170f'],[.9,'#4a3328'],[1,'#7a5040']]);
  const hr=S([[-60,-34],[-68,-78],[-68,-118],[-56,-148],[-30,-166],[4,-172],[38,-166],[60,-146],[70,-116],[70,-78],[60,-36],[44,-12],[22,-2],[0,2],[-22,-2],[-44,-12]]);
  shp(hr,{fill:hG,lw:4.8,shade:P0=>{edge(P0,'rgba(255,190,120,.45)',2.2);fo(hr,'#d29458');fo(mv(hr,-6,3),hG,{boil:.3});
    for(let i=0;i<8;i++){const x=-54+i*15.5;st(Qd([x+2,-160],[x+10,-118],[x+5,-64]),2,{line:'rgba(8,5,5,.5)'});}}});
}

/* ================= сцена 1: окно Сити на рассвете ================= */
const HZ=800; // горизонт — на уровне глаз
function tower(o){// o: x, w, top, kind, d (ширина теневой грани), side: солнце слева(1)/справа(0)
  const {x,w,top}=o,b=HZ+700,k=o.kind,d=o.d||w*.35,L=o.left;
  const prof=(x0,w0)=>k==='fed'?[[x0,b],[x0,top+120],[x0+w0*.42,top+30],[x0+w0*.5,top-300],[x0+w0*.58,top+20],[x0+w0,top+80],[x0+w0,b]]
    :k==='merc'?[[x0,b],[x0,top+90],[x0+w0*.16,top+64],[x0+w0*.16,top+22],[x0+w0*.5,top],[x0+w0*.84,top+22],[x0+w0*.84,top+64],[x0+w0,top+90],[x0+w0,b]]
    :k==='oko'?[[x0,b],[x0,top+70],[x0+w0*.62,top],[x0+w0,top+36],[x0+w0,b]]
    :[[x0,b],[x0,top],[x0+w0,top+14],[x0+w0,b]];
  const lit=o.c1||'#c0765e',dark=o.c0||'#3d3554';
  // теневая грань — со стороны от солнца
  const sx=L?x+w-2:x-d+2;shp(prof(sx,d),{fill:()=>LGl(0,top,0,HZ+80,[[0,dark],[1,rgba(dark,.9)]]),lw:o.lw||2,line:o.line||'rgba(30,18,34,.4)',boil:.3,shade:()=>{
    for(let y=top+60;y<HZ+80;y+=30)fo(R(sx,y,d,3),'rgba(255,200,150,.07)',{boil:0});}});
  shp(prof(x,w),{fill:()=>LGl(0,top,0,HZ+80,[[0,o.c2||'#6b4f6a'],[.55,lit],[1,o.c3||'#e7a072']]),lw:o.lw||2,line:o.line||'rgba(30,18,34,.4)',boil:.3,shade:()=>{
    if(k==='evo')for(let i=-3;i<26;i++){const y=top+i*46;fo([[x-10,y],[x+w+10,y+64],[x+w+10,y+72],[x-10,y+8]],'rgba(255,236,200,.28)',{boil:0});}
    else{for(let y=top+40;y<HZ+80;y+=24)fo(R(x,y,w,2.6),'rgba(70,40,60,.22)',{boil:0});for(let xx=x+w/6;xx<x+w;xx+=w/6)fo(R(xx,top,2,1200),'rgba(70,40,60,.18)',{boil:0});}
    fo(R(L?x:x+w-(o.rim||12),top-320,(o.rim||12),1500),'rgba(255,232,180,.7)',{boil:.2}); // кромка к солнцу
    fo(R(L?x+w*.55:x,top,w*.45,1200),'rgba(60,30,60,.18)',{boil:0});
  }});}
// гостиница «Украина» через реку — сталинская высотка
function ukraina(x,yb,s){push();tr(x,yb);sc(s);const c='#7a4e5e',cl='#b67766';
  const body=[[-150,0],[-150,-120],[-110,-120],[-110,-190],[-60,-190],[-60,-290],[-36,-290],[-36,-360],[-22,-360],[-20,-420],[-8,-420],[-4,-470],[0,-560],[4,-470],[8,-420],[20,-420],[22,-360],[36,-360],[36,-290],[60,-290],[60,-190],[110,-190],[110,-120],[150,-120],[150,0]];
  shp(body,{fill:()=>LGl(0,-560,0,0,[[0,c],[1,'#5c3c50']]),lw:1.6,line:'rgba(40,20,40,.35)',boil:.2,shade:()=>{fo(R(0,-600,200,700),'rgba(255,200,150,.22)',{boil:0});for(let y=-180;y<0;y+=14)fo(R(-150,y,300,2),'rgba(40,20,40,.18)',{boil:0});}});
  fo(El(0,-472,6,6,10),'#ffd88a',{boil:0});pop();}
function scene1(c,t){const g=c;const u=t/4.6;
  const z=lerp(1.0,1.18,E.ioS(u)),camx=lerp(40,-30,E.ioS(u)),camy=lerp(20,-50,E.ioS(u));
  push();tr(540,900);sc(z);tr(-540+camx,-900+camy);
  // небо: высоко — синее, к горизонту — золото
  fo(R(-300,-600,1700,HZ+600),()=>LGl(0,-200,0,HZ+10,[[0,'#16223f'],[.35,'#2f3359'],[.62,'#8a4e64'],[.8,'#e07b55'],[.92,'#ffbd72'],[1,'#ffe1a2']]),{boil:0,stroke:false});
  // облака-ленты, снизу подсвечены
  for(const [x0,y0,w0,sp] of [[-80,360,520,6],[520,250,640,4],[150,520,380,8],[700,600,300,5]]){const x=x0+t*sp;push();
    shp(S([[x,y0],[x+w0*.3,y0-16],[x+w0*.7,y0-12],[x+w0,y0+2],[x+w0*.7,y0+14],[x+w0*.3,y0+12]]),{fill:'rgba(120,80,110,.55)',stroke:false,boil:.4,shade:()=>fo(R(x-20,y0+4,w0+40,30),'rgba(255,180,120,.55)',{boil:.3})});pop();}
  // солнце — прямо за головой Макса
  const sx=470,sy=HZ-6,sp=txp(sx,sy);glow(g,sp[0],sp[1],950*z,'#ff9c4a',.8);glow(g,sp[0],sp[1],330*z,'#ffe8b8',.95);
  fo(El(sx,sy,50,50,48),'#fffaf0',{boil:0});
  // Москва внизу: слои кварталов в дымке, река с золотой дорожкой, мост, машины
  const lay=(y0,h0,col,seed,n,win)=>{for(let i=0;i<n;i++){const x=-320+i*(1760/n)+hsh(seed+i)*30,w=1760/n*(.7+hsh(seed+i*2)*.5),h=h0*(.4+hsh(seed+i*3)*.9);
      fo(R(x,y0-h,w,h+400),col,{boil:0});if(win)for(let k=0;k<4;k++)if(hsh(seed+i*7+k)>.55)fo(R(x+w*hsh(seed+i+k*9)*.8,y0-h*hsh(seed+k+i*5),5,4),'rgba(255,214,140,.7)',{boil:0});}};
  fo(R(-320,HZ-2,1760,600),'#b0646a',{boil:0});
  lay(HZ+16,30,'#9c5a66',11,34,0);lay(HZ+50,40,'#82506a',23,26,1);
  fo(S([[-320,HZ+120],[200,HZ+96],[760,HZ+104],[1440,HZ+140],[1440,HZ+232],[760,HZ+196],[200,HZ+190],[-320,HZ+228]]),()=>LGl(0,HZ+96,0,HZ+232,[[0,'#f0a476'],[1,'#b8686c']]),{boil:0});
  fo(El(sx,HZ+150,150,34,40),()=>RGl(sx,HZ+150,150,[[0,'rgba(255,246,220,.85)'],[.5,'rgba(255,220,170,.35)'],[1,'rgba(255,220,170,0)']]),{boil:0,stroke:false});for(let i=0;i<5;i++){const y=HZ+124+i*14,w=150-i*18+Math.sin(t*2.2+i)*14;fo(R(sx+90+Math.sin(t*1.5+i)*10,y,w*.5,2.4),'rgba(255,246,220,.5)',{boil:0});fo(R(sx-90-w*.5+Math.sin(t*1.3+i)*10,y,w*.5,2.4),'rgba(255,246,220,.5)',{boil:0});}
  fo(R(-320,HZ+150,1760,10),'#5c3a52',{boil:0});for(let x=-300;x<1440;x+=120)fo(A(x+60,HZ+160,58,26,PI,TAU,10),'#5c3a52',{boil:0});
  for(let i=0;i<16;i++){const L2=fr(i*.137+t*(i%2?.07:-.06));const x=lerp(-300,1440,L2);fo(El(x,HZ+148,3.2,2.2,8),i%2?'#ffe6a8':'#ff6a4a',{boil:0});}
  lay(HZ+330,90,'#5a3a58',37,16,1);lay(HZ+520,120,'#3e2a48',51,12,1);
  // башни Сити — соседи: слева ОКО, справа «Эволюция» и «Федерация» со шпилем; через реку — «Украина»
  ukraina(170,HZ+40,.62);
  tower({x:720,w:110,top:470,kind:'evo',c0:'#4c3c5e',c2:'#7a5a78',c1:'#d08a72',c3:'#f2b07a',left:1,d:40});
  tower({x:930,w:280,top:120,kind:'fed',c0:'#241f3a',c2:'#3c3254',c1:'#6e4762',c3:'#a96a6a',left:1,d:110,lw:3,line:'rgba(24,14,28,.65)',rim:20});
  tower({x:-130,w:210,top:250,kind:'oko',c0:'#2a2440',c2:'#3e3456',c1:'#7a4e66',c3:'#b8756c',left:0,d:80,lw:2.6,line:'rgba(24,14,28,.6)'});
  // птицы
  for(let i=0;i<6;i++){const bx=fr(.17*i+t*.045)*1400-160,by=HZ-260+i*44+Math.sin(t*1.8+i)*12,fl=Math.sin(t*13+i*2.3);st([[bx-11,by-6*fl],[bx,by],[bx+11,by-6*fl]],2.6,{line:'rgba(38,22,40,.85)',boil:0});}
  // блики на стекле
  g.save();reset(g);g.globalCompositeOperation='screen';for(const [x0,w,a] of [[60,110,.09],[250,26,.08],[880,150,.06]]){const p0=txp(x0,-200);g.fillStyle=`rgba(255,236,214,${a})`;g.beginPath();g.moveTo(p0[0],0);g.lineTo(p0[0]+w*z,0);g.lineTo(p0[0]+w*z-520,H);g.lineTo(p0[0]-520,H);g.closePath();g.fill();}g.restore();
  // рама: стойки, ригель внизу
  const fcol='#16141c';for(const x of [-40,330,760,1110])shp(R(x-15,-700,30,2400),{fill:fcol,lw:3,shade:()=>fo(R(x+7,-700,8,2400),'rgba(255,190,120,.55)',{boil:0})});
  shp(R(-300,1560,1700,34),{fill:fcol,lw:3,shade:()=>fo(R(-300,1560,1700,7),'rgba(255,200,130,.6)',{boil:0})});
  // пол: тёмный, полированный — в нём отражения окна
  fo(R(-300,1594,1700,700),'#1b1720',{boil:0});
  g.save();reset(g);const f0=txp(0,1594);for(const [x0,x1,a0] of [[-25,315,.32],[345,745,.5],[775,1095,.3]]){const p0=txp(x0,0)[0],p1=txp(x1,0)[0];
    g.fillStyle=lg(g,0,f0[1],0,H,[[0,`rgba(255,184,110,${a0})`],[.35,`rgba(220,120,100,${a0*.35})`],[1,'rgba(120,60,80,0)']]);g.fillRect(p0,f0[1],p1-p0,H-f0[1]);}
  const rx=txp(sx+40,0)[0];g.fillStyle=lg(g,0,f0[1],0,H,[[0,'rgba(255,240,200,.55)'],[.5,'rgba(255,200,140,.1)'],[1,'rgba(255,200,140,0)']]);g.fillRect(rx-26*z,f0[1],52*z,H-f0[1]);g.restore();
  // Макс: поворот головы на «уведомления», дыхание
  const br=.5+.5*Math.sin(t*TAU/3.4),tilt=lerp(0,.07,E.ioS(inv(1.9,2.6,t)))-lerp(0,.04,E.ioS(inv(3.4,4.2,t)));
  push();tr(440,1868);sc(1.2);maxBack({br,tilt,rim:'#ffcf88',light:[-7,3]});pop();
  glow(g,sp[0],sp[1]+10*z,300*z,'#ffd9a0',.42); // свет обнимает голову и плечи
  // уведомления на стекле — кто что хочет
  const N=[[1.3,'ШЕФ','подпись',250,520],[1.75,'МИША','деньги',760,600],[2.2,'ВАДИМ','доля',230,700]];
  for(const [t0,name,what,x,y] of N){const a=inv(t0,t0+.22,t);if(a<=0)continue;const s2=E.outB(a,2.4),wb=Math.sin((t-t0)*42)*Math.exp(-(t-t0)*6)*5;
    push();tr(x+wb,y);sc(.6+.4*s2);shp(RR(-150,-46,300,92,26),{fill:'rgba(26,26,36,.78)',lw:2.5,line:'rgba(255,226,190,.6)',boil:0,alpha:a});shp(RR(-132,-28,56,56,14),{fill:'#3fbf6a',lw:2,line:'rgba(0,0,0,.3)',boil:0,alpha:a});pop();
    const p=txp(x+wb,y),zz=zoom()*(.6+.4*s2);g.save();reset(g);g.globalAlpha=a;g.fillStyle='#fff';g.font=sfont(800,31*zz,'Man');g.textAlign='left';g.textBaseline='middle';g.fillText(name,p[0]-60*zz,p[1]-13*zz);
    g.fillStyle='rgba(255,224,180,.92)';g.font=sfont(600,24*zz,'Man');g.fillText('хочет: '+what,p[0]-60*zz,p[1]+18*zz);
    g.fillStyle='#fff';g.beginPath();g.ellipse(p[0]-104*zz,p[1]-2*zz,14*zz,11*zz,0,0,TAU);g.fill();g.beginPath();g.moveTo(p[0]-114*zz,p[1]+6*zz);g.lineTo(p[0]-118*zz,p[1]+16*zz);g.lineTo(p[0]-104*zz,p[1]+8*zz);g.fill();g.restore();}
  pop();
  // размытая рама спереди слева
  g.save();reset(g);g.filter='blur(16px)';g.fillStyle='#07070b';g.fillRect(-60,-40,120,H+80);g.fillStyle='rgba(255,180,100,.16)';g.fillRect(52,-40,16,H+80);g.filter='none';g.restore();
  dust(g,t,50,'#ffe2b0',3,.55,[300,350,760,1300]);
}

/* ================= профиль головы (общий для Миши и Макса) ================= */
// Смотрит вправо. Начало координат — шарнир челюсти у уха. o: {pts — контур [x,y,w] (w — доля поворота с челюстью), jaw (рад), brow, blink, look, col:{skin,skinS,skinL,lip,brow,stub}, ...}
function rotAbout(p,c,a){const dx=p[0]-c[0],dy=p[1]-c[1],co=Math.cos(a),si=Math.sin(a);return[c[0]+dx*co-dy*si,c[1]+dx*si+dy*co];}
function profHead(o){const C=o.col,ja=o.jaw||0,pv=[-6,-16];
  const out=o.pts.map(q=>{const r=rotAbout([q[0],q[1]],pv,ja*q[2]);return r;});
  const Hd=S(out);
  // ухо — за контуром? нет: поверх головы, сзади
  const hs=shp(Hd,{fill:C.skin,shade:P0=>{
      sideSh(Hd,C.skin,C.skinS,o.L[0],o.L[1]); // тень серпом — с дальней от света стороны
      if(o.shine)fo(S([[-40,-138],[4,-158],[48,-144],[24,-136],[-6,-134]]),C.skinL,{boil:.3}); // блик лысины
      if(o.stub)fo(S([[0,0],[44,26],[96,34],[108,64],[60,86],[0,56]].map(q=>rotAbout(q,pv,ja*.8))),C.stub,{boil:.35}); // щетина
      if(o.inner)o.inner(ja,pv);
      // рот: щель/раскрытый рот между губами
      const ul=o.mouth[0],corner=o.mouth[1],ll=rotAbout(o.mouth[2],pv,ja);
      if(ja>.03){const m=[ul,[ul[0]-6,ul[1]+3],corner,[ll[0]-8,ll[1]-1],ll];const M2=S([ul,[lerp(ul[0],corner[0],.5),ul[1]+2],corner,[lerp(ll[0],corner[0],.5),ll[1]+1],ll],true,6);
        shp(M2,{fill:'#3a1418',lw:3.2,shade:()=>{fo(R(corner[0]-4,ul[1]-2,ul[0]-corner[0]+10,8+ja*30),'#f6f1e6',{boil:.2});fo(El(lerp(corner[0],ll[0],.55),ll[1]+2,14,7+ja*20,14),'#d9606e',{boil:.2});}});}
      else st(Qd(ul,[lerp(ul[0],corner[0],.5),ul[1]+3],corner),3.2);
    }});
  // глаз
  const e=o.eye,bl=o.blink||0;
  if(bl>.85)st(Qd([e[0]-14,e[1]],[e[0]-2,e[1]+5],[e[0]+12,e[1]+1]),3.4);
  else{const ry=13*(1-bl);const EYE=S([[e[0]-18,e[1]],[e[0]-4,e[1]-ry],[e[0]+14,e[1]-ry*.45],[e[0]+16,e[1]+1],[e[0]+2,e[1]+ry*.75]]);
    shp(EYE,{fill:'#fbf8f2',lw:3.2,shade:()=>{fo(El(e[0]+7+(o.look||0)*3,e[1]+1,8,11,16),C.iris||'#3a2a20',{boil:.2});fo(El(e[0]+8,e[1]+1,4,5.5,10),'#0c0a0a',{boil:.1});fo(El(e[0]+10,e[1]-4,2.2,2.2,8),'#fff',{boil:0});
      fo(R(e[0]-24,e[1]-18,48,7+ry*.3),rgba(C.skinS,.85),{boil:.2});}});
    st(Qd([e[0]-20,e[1]-1],[e[0]-4,e[1]-ry-4],[e[0]+17,e[1]-ry*.5]),4); st(Qd([e[0]-12,e[1]+ry*.9],[e[0]+2,e[1]+ry+3],[e[0]+12,e[1]+ry*.4]),2,{line:ink(.4)});// веки
  }
  // бровь
  const b=o.browP,br=o.brow||0;shp(S([[b[0]-26,b[1]+4-br*4],[b[0]-6,b[1]-6-br*9],[b[0]+20,b[1]-4-br*7],[b[0]+24,b[1]+2-br*5],[b[0]-2,b[1]+2-br*8],[b[0]-24,b[1]+9-br*3]]),{fill:C.brow,lw:2.6,boil:.4});
  // ноздря, носогубная, ухо
  st(Qd(o.nostril[0],o.nostril[1],o.nostril[2]),3);
  st(Qd(o.fold[0],o.fold[1],rotAbout(o.fold[2],pv,ja*.5)),2.6,{line:ink(.55)});
  const ea=o.ear;const ER=S([[ea[0]-12,ea[1]-30],[ea[0]+8,ea[1]-36],[ea[0]+18,ea[1]-14],[ea[0]+12,ea[1]+14],[ea[0]+2,ea[1]+26],[ea[0]-10,ea[1]+16],[ea[0]-16,ea[1]-6]]);
  shp(ER,{fill:C.skin,lw:4,shade:()=>{fo(mv(ER,-5,-3),C.skinS,{boil:.3});st(Qd([ea[0]+6,ea[1]-22],[ea[0]-6,ea[1]-6],[ea[0]+4,ea[1]+12]),2.4,{line:ink(.6)});}});
  return hs;}

/* ================= Миша ================= */
// по пояс, профиль вправо. Начало координат — талия. P: {jaw, nod, brow, blink, beck (0..1 — пальцы «давай»), arm (0..1 — рука вперёд), L — сдвиг тени}
const MI={skin:'#d99d74',skinS:'#a96a4c',skinL:'#ffdcb8',shirt:'#f4efe6',shirtS:'#c4b8ad',shirtL:'#ffffff',brow:'#2a1c16',stub:'rgba(80,54,44,.16)',belt:'#1a1416',gold:'#e8b84a',goldS:'#a77a24'};
const MI_HEAD=[[-64,30,0],[-92,-20,0],[-98,-80,0],[-80,-128,0],[-40,-158,0],[10,-164,0],[56,-148,0],[84,-116,0],[96,-86,0],[92,-70,0],[100,-56,0],[124,-24,0],[134,-6,0],[122,4,0],[108,4,0],[112,14,0],[106,22,0],
  [110,28,1],[104,38,1],[114,54,1],[106,74,1],[72,86,.95],[34,80,.7],[-2,56,.25],[-30,50,0]];
function misha(P){const L=P.L||[10,-7];
  push();tr(4,-566);rot(P.nod||0);const NK=S([[-70,-36],[-74,30],[-76,100],[-76,200],[100,200],[94,96],[84,42],[44,30],[-30,-6]]);shp(NK,{fill:MI.skin,shade:()=>{sideSh(NK,MI.skin,MI.skinS,12,-4);st(Qd([-80,64],[-62,74],[-44,66]),2.4,{line:ink(.5)});st(Qd([-84,96],[-64,104],[-44,98]),2.4,{line:ink(.45)});}});pop();
  const T0=S([[-74,-472],[-112,-370],[-108,-230],[-96,-100],[-92,6],[112,6],[128,-110],[132,-240],[118,-360],[86,-446],[52,-478]]);
  shp(T0,{fill:MI.shirt,shade:P0=>{sideSh(T0,MI.shirt,MI.shirtS,L[0]*1.4,L[1]);
    for(const [x0,y0,x1,y1] of [[-60,-300,-40,-40],[0,-250,20,-30],[70,-210,80,-40]])st(Qd([x0,y0],[x0+(x1-x0)*.4+12,(y0+y1)/2],[x1,y1]),2.4,{line:'rgba(110,100,95,.45)'});
    fo(S([[-20,-460],[60,-380],[40,-200],[-30,-150]]),'rgba(120,110,110,.18)',{boil:.3}); // тень от руки на груди
    if(P.rim)edge(P0,P.rim,3);}});
  st(S([[76,-450],[96,-360],[110,-240],[108,-110],[106,0]],false),3,{line:'rgba(110,100,95,.6)'});
  for(const y of [-330,-230,-130,-40])shp(El(104+(y>-300?4:0),y,5,5,10),{fill:'#e9e6dd',lw:2});
  fo(S([[60,-482],[78,-410],[96,-478]]),MI.skin,{boil:.3});fo(S([[60,-482],[70,-446],[74,-470]]),MI.skinS,{boil:.3});st(Qd([62,-478],[74,-440],[92,-476]),3.2,{line:MI.gold,boil:.3});
  const COL=S([[-70,-470],[-30,-506],[30,-504],[60,-476],[36,-460],[-30,-470]]);shp(COL,{fill:MI.shirt,lw:4,shade:()=>fo(mv(COL,-6,6),MI.shirtS,{boil:.3})});
  shp(S([[30,-504],[66,-476],[94,-420],[66,-440],[46,-474]]),{fill:MI.shirtL,lw:3.6});
  shp(R(-96,-40,226,40),{fill:MI.belt,lw:3.6,shade:()=>fo(R(-96,-40,226,8),'rgba(255,255,255,.12)')});shp(RR(96,-46,34,46,6),{fill:'#c9ccd2',lw:3,shade:()=>fo(R(104,-38,18,30),MI.belt)});
  // голова на толстой шее — кивок вокруг основания шеи
  push();tr(4,-566);rot(P.nod||0);tr(0,-40);
  profHead({pts:MI_HEAD,jaw:P.jaw||0,brow:P.brow||0,blink:P.blink||0,look:P.look||0,L:[5,-3],shine:1,stub:0,col:MI,
    eye:[74,-60],browP:[70,-82],mouth:[[108,22],[86,20],[108,28]],nostril:[[118,-4],[108,-10],[106,2]],fold:[[104,-14],[90,4],[90,24]],ear:[-34,-46]});
  pop();
  // рука: плечо — локоть — запястье, рукав закатан до локтя; кисть ладонью вверх
  const a=P.arm===undefined?1:P.arm,bob=P.bob||0;
  const sh=[-6,-420],el=[lerp(10,44,a),lerp(-210,-268,a)],wr=[lerp(40,250,a),lerp(-100,-318+bob,a)];
  const UA=tube([sh,[lerp(sh[0],el[0],.55)+10,lerp(sh[1],el[1],.55)],el],[104,90,80],[1,1]);
  shp(UA,{fill:MI.shirt,shade:P0=>{sideSh(UA,MI.shirt,MI.shirtS,L[0]*1.4,L[1]);st(Qd([sh[0]+24,sh[1]+50],[sh[0]+38,sh[1]+96],[el[0]-6,el[1]-30]),2.4,{line:'rgba(110,100,95,.45)'});if(P.rim)edge(P0,P.rim,3);}});
  const FA=tube([el,[lerp(el[0],wr[0],.5),lerp(el[1],wr[1],.5)-8],wr],[72,64,52],[1,1]);
  shp(FA,{fill:MI.skin,shade:()=>{sideSh(FA,MI.skin,MI.skinS,4,-8);for(let i=0;i<6;i++){const u=.2+i*.11;const p0=[lerp(el[0],wr[0],u),lerp(el[1],wr[1],u)-10];st([[p0[0],p0[1]],[p0[0]+7,p0[1]-3]],1.6,{line:'rgba(60,36,28,.45)'});}}});
  const ang=Math.atan2(wr[1]-el[1],wr[0]-el[0]);push();tr(el[0],el[1]);rot(ang);const RC=RR(-30,-48,52,96,18);shp(RC,{fill:MI.shirt,shade:()=>{fo(R(-30,12,60,40),MI.shirtS);st([[-6,-46],[-6,46]],2.4,{line:'rgba(110,100,95,.5)'});}});pop();
  push();tr(lerp(el[0],wr[0],.86),lerp(el[1],wr[1],.86));rot(ang);shp(RR(-12,-31,24,62,6),{fill:MI.gold,lw:3.4,shade:()=>fo(R(-12,6,24,30),MI.goldS)});pop();
  push();tr(wr[0],wr[1]);rot(ang*.6-.08);sc(.92);hand({beck:P.beck||0,col:MI});pop();
}
// кисть ладонью вверх, пальцы вперёд (вправо), большой палец сверху; beck — пальцы сгибаются к ладони
function hand(o){const C=o.col,b=o.beck||0;
  const palm=S([[-6,-26],[34,-34],[74,-30],[86,-10],[82,14],[46,24],[6,20],[-8,4]]);
  // пальцы: мизинец — ниже и короче; сгиб в двух суставах
  const F=[[84,-24,40,15],[88,-8,44,14.5],[86,7,40,14],[78,20,32,12.5]];
  const finger=(f,i)=>{const [x0,y0,len,w]=f,c1=b*(.9+i*.12),a1=-c1*1.1,a2=a1-c1*1.2;const j1=[x0+Math.cos(a1)*len*.55,y0+Math.sin(a1)*len*.55],tip=[j1[0]+Math.cos(a2)*len*.5,j1[1]+Math.sin(a2)*len*.5];
    const Fg=tube([[x0-6,y0],j1,tip],[w,w*.92,w*.82],[0,1]);shp(Fg,{fill:C.skin,lw:3.6,shade:()=>{fo(mv(Fg,0,5),C.skinS,{boil:.3});st([[j1[0]-2,j1[1]-w*.35],[j1[0]+3,j1[1]-w*.3]],1.6,{line:ink(.5)});}});};
  for(let i=3;i>=0;i--)finger(F[i],i);
  shp(palm,{fill:C.skin,lw:3.8,shade:()=>{fo(mv(palm,0,9),C.skinS,{boil:.3});fo(S([[14,-14],[50,-18],[70,-10],[56,6],[20,6]]),rgba(C.skinL,.7),{boil:.3});st(Qd([16,2],[40,-10],[70,-4]),2,{line:ink(.4)});}});
  // большой палец — вверх и вперёд
  const th=tube([[14,-24],[34,-48],[52,-60+b*6]],[24,20,16],[0,1]);shp(th,{fill:C.skin,lw:3.6,shade:()=>fo(mv(th,4,6),C.skinS,{boil:.3})});
}

/* ================= сцена 2: стройка клуба Миши ================= */
// неоновая трубка: широкое свечение + яркая сердцевина; k — доля прорисовки (0..1)
function neon(c,pts,col,k,a){if(k<=0||a<=0)return;const q=pts.map(p=>txp(p[0],p[1]));let L=0;const d=[0];for(let i=1;i<q.length;i++){L+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);d.push(L);}
  const end=L*Math.min(1,k);c.save();reset(c);c.globalCompositeOperation='screen';c.lineJoin='round';c.lineCap='round';c.beginPath();c.moveTo(q[0][0],q[0][1]);
  for(let i=1;i<q.length;i++){if(d[i]<=end)c.lineTo(q[i][0],q[i][1]);else{const u=(end-d[i-1])/(d[i]-d[i-1]);c.lineTo(lerp(q[i-1][0],q[i][0],u),lerp(q[i-1][1],q[i][1],u));break;}}
  for(const [w,al] of [[26,.10],[14,.22],[6,.6]]){c.globalAlpha=al*a;c.strokeStyle=col;c.lineWidth=w*zoom();c.stroke();}c.globalAlpha=a;c.strokeStyle='#fff';c.lineWidth=2.2*zoom();c.stroke();c.restore();}
function clubNeon(c,t,k,off){// k: 0..1 — зажигается; off: 0..1 — гаснет
  const A_=(t0)=>clamp((k-t0)/.35)*(1-off)*(off>0?(.6+.4*Math.sin(t*60)):1);const pk='#ff4fb8',cy='#3ff2ff',am='#ffc25a';
  // барная стойка и полки с бутылками
  neon(c,[[560,1290],[1040,1290],[1040,1360],[560,1360],[560,1290]],cy,A_(0)*1.2,A_(0)>0?1:0);
  for(let i=0;i<7;i++){const x=600+i*62;neon(c,[[x,1150],[x,1100],[x+8,1086],[x+8,1066],[x+18,1066],[x+18,1086],[x+26,1100],[x+26,1150],[x,1150]],am,A_(.15)*1.3,1);}
  neon(c,[[580,1160],[1030,1160]],am,A_(.12)*1.2,1);
  // сцена-арка и диджей-пульт
  neon(c,[[640,1040],[640,760],[700,690],[900,690],[960,760],[960,1040]],pk,A_(.25)*1.1,1);
  neon(c,[[730,980],[870,980],[870,1030],[730,1030],[730,980]],pk,A_(.32)*1.2,1);
  // диско-шар
  const db=[810,620];neon(c,[[db[0],520],[db[0],578]],cy,A_(.38),1);
  for(let i=0;i<=16;i++){const a=i/16*TAU;if(i>0)neon(c,[[db[0]+Math.cos(a-TAU/16)*42,db[1]+Math.sin(a-TAU/16)*42],[db[0]+Math.cos(a)*42,db[1]+Math.sin(a)*42]],cy,A_(.38)*1.3,1);}
  // танцпол — сетка в перспективе
  for(let i=0;i<=6;i++){const u=i/6;neon(c,[[lerp(520,380,u),1420+u*0],[lerp(520,380,u)+0,1420],[lerp(520,380,u),1420],[lerp(1080,1180,u)*0+lerp(560,1000,u),1420],[lerp(400,1120,u),1640]],pk,0,0);}
  for(let j=0;j<5;j++){const y=1430+j*52,w=lerp(560,760,j/4);neon(c,[[820-w/2,y],[820+w/2,y]],pk,A_(.45)*1.4,.8);}
  for(let i=0;i<7;i++){const u=i/6;neon(c,[[lerp(540,1100,u),1430],[lerp(440,1200,u),1640]],pk,A_(.5)*1.4,.8);}
  // танцующие силуэты
  for(let i=0;i<3;i++){const x=650+i*150,y=1420,ph=t*6+i*1.9,up=Math.sin(ph)*16,arm=Math.sin(ph*.5+i);const col=i%2?cy:pk,a=A_(.55+i*.06);
    neon(c,[[x-22,y],[x-6,y-110+up*.3],[x+6,y-110+up*.3],[x+22,y]],col,a*1.3,1);neon(c,[[x,y-118+up*.3],[x,y-170+up*.5]],col,a*1.3,1);
    neon(c,[[x-34,y-210-arm*30],[x,y-160+up*.5],[x+34,y-220+arm*30]],col,a*1.3,1);const hp=txp(x,y-196+up*.5);if(a>0){c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=Math.min(1,a);c.strokeStyle=col;c.lineWidth=8;c.beginPath();c.arc(hp[0],hp[1],20*zoom(),0,TAU);c.stroke();c.restore();}}
}
function scene2(c,t){const g=c,d=6;
  // фокус: сначала резкий Миша и мягкий фон, потом наоборот
  const rack=E.ioS(inv(2.0,2.7,t)),neonK=inv(2.1,3.7,t),off=E.inQ(inv(4.3,4.9,t)),num=inv(4.75,5.15,t);
  const cz=lerp(1,1.06,E.ioS(t/d));
  // ---- фон в своём слое (для размытия) ----
  const BG=scene2.BG||(scene2.BG=mk(W,H)),bx=BG.getContext('2d');reset(bx);bx.clearRect(0,0,W,H);T.g=bx;push();tr(540,960);sc(cz);tr(-540,-960);
  fo(R(-100,-100,1300,2200),()=>LGl(0,0,0,1920,[[0,'#10131b'],[.45,'#1b2130'],[1,'#0c0e14']]),{boil:0});
  // дальняя стена: бетон с опалубочными швами, проёмы, арматура
  for(let y=240;y<1400;y+=110)fo(R(-100,y,1300,3),'rgba(255,255,255,.035)',{boil:0});
  for(const [x,w] of [[60,150],[380,200],[760,170]])shp(R(x,620,w,520),{fill:'#0a0c12',lw:3,line:'rgba(0,0,0,.6)',shade:()=>fo(R(x,620,w,520),()=>LGl(0,620,0,1140,[[0,'rgba(60,90,140,.35)'],[1,'rgba(10,12,18,0)']]))});
  for(const x of [-20,320,700,1060]){shp(R(x-52,160,104,1300),{fill:()=>LGl(0,160,0,1460,[[0,'#2a303e'],[1,'#151821']]),lw:3,line:'rgba(8,8,12,.85)',shade:()=>{fo(R(x+18,160,34,1300),'rgba(0,0,0,.28)');for(let y=300;y<1400;y+=90)fo(R(x-52,y,104,2),'rgba(0,0,0,.25)');}});
    for(let i=0;i<4;i++)st([[x-30+i*20,160],[x-30+i*20,110]],3,{line:'#6a4a3a'});}
  // потолочные балки и провода
  fo(R(-100,100,1300,60),'#0b0d12',{boil:0});for(const [x0,x1,yy] of [[-100,500,190],[400,1200,170]])st(Qd([x0,yy],[(x0+x1)/2,yy+60],[x1,yy]),2.4,{line:'#07080c'});
  // пол — бетон, лужи-отражения
  fo(R(-100,1400,1300,600),()=>LGl(0,1400,0,1920,[[0,'#171a22'],[1,'#0d0f14']]),{boil:0});
  // строительные мелочи: леса, мешки, ведро, бирка «до открытия»
  for(const x of [880,1000])st([[x,1400],[x,840]],6,{line:'#3a3328'});for(const y of [900,1050,1200])st([[860,y],[1030,y]],6,{line:'#3a3328'});st([[880,1050],[1000,1200]],4,{line:'#3a3328'});
  for(const [x,y] of [[120,1440],[200,1450],[160,1410]])shp(RR(x-46,y-30,92,58,16),{fill:'#5a5448',lw:3,shade:()=>fo(R(x-46,y+6,92,22),'rgba(0,0,0,.25)')});
  // неоновый клуб, который ещё не построен
  clubNeon(bx,t,neonK,off);
  // лампы-переноски — тёплые пятна
  for(const [x,y,ph] of [[330,440,0],[760,380,1.3],[1000,560,2.1]]){const sw=Math.sin(t*1.3+ph)*.05;push();tr(x,0);rot(sw);st([[0,0],[0,y-30]],3,{line:'#07080c'});const bp=txp(0,y);pop();
    glow(bx,bp[0],bp[1],340,'#ffb45a',.55*(1-neonK*.5));glow(bx,bp[0],bp[1],80,'#fff0c8',.9);push();tr(x,0);rot(sw);shp(El(0,y,20,26,20),{fill:'#fff3c8',lw:3});st([[-22,y-18],[22,y-18]],3);st([[-24,y+2],[24,y+2]],2.6);pop();}
  // бирка на колонне
  if(neonK>.55){const a=clamp((neonK-.55)/.2);push();tr(700,880);rot(-.06);sc(lerp(.8,1,E.outB(a)));shp(RR(-110,-60,220,120,8),{fill:'#f3e9cf',lw:3.4,alpha:a*(1-off),shade:()=>fo(R(-110,-60,220,26),'#d9473a')});pop();
    const p=txp(700,880),zz=zoom(),a2=a*(1-off);bx.save();reset(bx);bx.globalAlpha=a2;bx.translate(p[0],p[1]);bx.rotate(-.06);bx.scale(zz*lerp(.8,1,E.outB(a)),zz*lerp(.8,1,E.outB(a)));bx.textAlign='center';bx.textBaseline='middle';
      bx.fillStyle='#fff';bx.font=sfont(800,26,'Man');bx.fillText('ДО ОТКРЫТИЯ',0,-48);bx.fillStyle='#2a1c16';bx.font=sfont(800,64,'Osw');bx.fillText('30 ДНЕЙ',0,12);bx.restore();}
  dust(bx,t,30,'#ffcf9a',9,.35,[0,300,1080,1200]);
  pop();
  // ---- Миша в своём слое ----
  const FG=scene2.FG||(scene2.FG=mk(W,H)),fx=FG.getContext('2d');reset(fx);fx.clearRect(0,0,W,H);T.g=fx;push();tr(540,960);sc(cz);tr(-540,-960);
  const W0=[[.05,.42],[.55,.95],[1.05,1.45],[1.55,1.95],[2.6,3.0],[3.1,3.5],[4.4,4.8],[4.9,5.4]];let jaw=0;for(const [a0,a1] of W0){const u=inv(a0,a1,t);if(u>0&&u<1)jaw=Math.max(jaw,Math.sin(u*PI*3)**2*.2);}
  const nod=.05*Math.sin(Math.max(0,t-.3)*7)*Math.exp(-Math.max(0,t-.3)*1.2)+(t>4.4?-.03*E.ioS(inv(4.4,4.9,t)):0);
  const beck=Math.max(0,Math.sin(Math.max(0,t-.4)*6.2))*.9*(t<2.4?1:0)*(1-inv(2.2,2.4,t));
  const rim=neonK>0?rgba('#ff6fc8',.55*neonK*(1-off)):null;
  push();tr(250,1960);sc(1.9);misha({jaw,nod,brow:.5+.5*Math.sin(t*3)+(t>4.4?.6:0),blink:(t%2.7<.12)?1:0,beck,arm:1-E.ioS(inv(4.4,5.0,t))*.35,bob:Math.sin(t*6.2)*6*(t<2.4?1:0),rim});pop();
  pop();T.g=g;
  // ---- сборка: фон размыт, пока говорит Миша; Миша мягче, когда смотрим на клуб ----
  reset(g);const bb=lerp(9,0,rack),fb=lerp(0,3.5,rack);
  g.filter=bb>.3?`blur(${bb}px)`:'none';g.drawImage(BG,0,0);g.filter='none';
  g.globalAlpha=1;g.filter=fb>.3?`blur(${fb}px) brightness(${lerp(1,.85,rack)})`:'none';g.drawImage(FG,0,0);g.filter='none';
  // бирка — текстом поверх
  // −600 000 $ — неон собирается в цифру
  if(num>0){const a=E.outB(num,1.6),gx=640,gy=330;g.save();g.translate(gx,gy);g.scale(.6+.4*a,.6+.4*a);g.globalAlpha=Math.min(1,num*1.4);g.textAlign='center';g.textBaseline='middle';
    g.font=sfont(700,150,'Osw');g.shadowColor='rgba(255,40,40,.85)';g.shadowBlur=50;g.fillStyle='#ff3a3a';g.fillText('−600 000 $',0,0);g.shadowBlur=0;g.fillStyle=lg(g,0,-80,0,80,[[0,'#ffb0a0'],[1,'#ff2a2a']]);g.fillText('−600 000 $',0,0);
    g.font=sfont(600,30,'JBM');g.letterSpacing='6px';g.fillStyle='rgba(255,220,210,.85)';g.fillText('ДЫРА В КАССЕ',0,104);g.restore();}
}

/* ================= шаг (по gait.ts, MIT) ================= */
function mkGait(o){const period=o.period||1,duty=o.duty||.62,Sx=o.stride,lift=o.lift,heelOff=o.heelOff||15,thigh=o.thigh,shin=o.shin,ankleY=o.ankleY,ground=0,toe=o.toe;
  const reach=(thigh+shin)*.983,restHip=ankleY-reach,speed=Sx/(duty*period);
  const smooth=(e0,e1,x)=>{const t=clamp((x-e0)/(e1-e0));return t*t*(3-2*t);},mj=s2=>s2*s2*s2*(10-15*s2+6*s2*s2);
  const knee=(hip,an)=>{const dx=an[0]-hip[0],dy=an[1]-hip[1],d=Math.min(Math.hypot(dx,dy),thigh+shin-.01),th=Math.atan2(dy,dx),al=Math.acos(clamp((thigh*thigh+d*d-shin*shin)/(2*thigh*d),-1,1));
    const c1=[hip[0]+thigh*Math.cos(th-al),hip[1]+thigh*Math.sin(th-al)],c2=[hip[0]+thigh*Math.cos(th+al),hip[1]+thigh*Math.sin(th+al)];return c1[0]>c2[0]?c1:c2;};
  const foot=u=>{u=((u%1)+1)%1;if(u<duty){const x=Sx/2-Sx*u/duty,peel=smooth(duty-.14,duty,u),th=heelOff*peel*PI/180,px=x+toe,py=ground,ox=-toe,oy=ankleY-ground;
      return{ankle:[px+ox*Math.cos(th)-oy*Math.sin(th),py+ox*Math.sin(th)+oy*Math.cos(th)],pitch:heelOff*peel,stance:true};}
    const s2=(u-duty)/(1-duty);return{ankle:[-Sx/2+Sx*mj(s2),ankleY-lift*Math.pow(Math.sin(PI*s2),1.2)],pitch:heelOff*Math.pow(1-smooth(0,.55,s2),1.4),stance:false};};
  return{speed,period,pose(ph,go){if(go===undefined)go=1;const raw=[foot(ph),foot(ph+.5)];
    if(go<1)raw.forEach((f,i)=>{const rest=i?-14:14;f.ankle=[rest+(f.ankle[0]-rest)*go,ankleY+(f.ankle[1]-ankleY)*go];f.pitch*=go;f.stance=true;});
    let hipY=restHip;for(const f of raw)if(f.stance){const dx=f.ankle[0];hipY=Math.max(hipY,f.ankle[1]-Math.sqrt(Math.max(1,reach*reach-dx*dx)));}
    const hip=[0,hipY];const feet=raw.map(f=>Object.assign(f,{knee:knee(hip,f.ankle)}));return{hip,feet,bob:hipY-restHip};}};}
const MXG=mkGait({period:1.04,duty:.62,stride:230,lift:30,heelOff:15,thigh:222,shin:222,ankleY:-18,toe:40});

/* ================= Макс сбоку (идёт вправо) ================= */
const MX_HEAD=[[-58,30,0],[-82,-24,0],[-86,-84,0],[-72,-128,0],[-38,-156,0],[4,-164,0],[44,-152,0],[68,-126,0],[78,-98,0],[84,-82,0],[80,-70,0],[86,-60,0],[100,-34,0],[110,-18,0],[102,-10,0],[94,-8,0],[96,2,0],[90,10,0],
  [94,16,1],[88,26,1],[96,42,1],[90,60,1],[58,72,.95],[24,66,.7],[-6,46,.25],[-30,42,0]];
const MXC={skin:'#d9a184',skinS:'#a8705a',skinL:'#f4c7a8',brow:'#1e1410',stub:'rgba(60,40,36,.2)',iris:'#4a3426'};
function maxSide(P){const pose=P.pose,h=pose.hip,lean=P.lean||.05,sw=P.swing||0,go=P.go===undefined?1:P.go;
  const suit='#33456a',suitS='#1d2842',suitD='#162034',L=[0,-6];
  const leg=(f,far)=>{const col=far?suitD:suit,hp=[h[0]+(far?-8:8),h[1]],T1=tube([hp,f.knee,f.ankle],[92,72,58],[1,1]);
    shp(T1,{fill:col,shade:()=>{sideSh(T1,col,far?'#0f1626':suitS,-3,L[1]);st(Qd([f.knee[0]-14,f.knee[1]-10],[f.knee[0]+4,f.knee[1]],[f.knee[0]-6,f.knee[1]+16]),2.4,{line:ink(.5)});}});
    push();tr(f.ankle[0]+40,0);rot(f.pitch*PI/180);tr(-(f.ankle[0]+40),0);
    const sh=S([[f.ankle[0]-26,f.ankle[1]-14],[f.ankle[0]+20,f.ankle[1]-18],[f.ankle[0]+70,f.ankle[1]+2],[f.ankle[0]+88,f.ankle[1]+12],[f.ankle[0]+84,f.ankle[1]+22],[f.ankle[0]-28,f.ankle[1]+22]]);
    shp(sh,{fill:far?'#0e0c12':'#17141a',shade:()=>{fo(R(f.ankle[0]-40,f.ankle[1]+12,140,14),'#050407');fo(S([[f.ankle[0]+24,f.ankle[1]-12],[f.ankle[0]+60,f.ankle[1]-2],[f.ankle[0]+40,f.ankle[1]]]),'rgba(255,255,255,.18)');}});pop();};
  const sh0=[h[0]+12+lean*300,h[1]-298],ang=a=>[Math.sin(a),Math.cos(a)];
  // дальняя рука — за корпусом, машет в противофазе
  {const a0=-sw*.45,el=[sh0[0]+Math.sin(a0)*170,sh0[1]+Math.cos(a0)*170],a1=a0-.25-sw*.1,wr=[el[0]+Math.sin(a1)*160,el[1]+Math.cos(a1)*160];
    const FA=tube([[sh0[0]-6,sh0[1]+20],el,wr],[62,54,46],[1,0]);shp(FA,{fill:suitD,shade:()=>sideSh(FA,suitD,'#0c1220',-3,-5)});
    push();tr(wr[0],wr[1]);rot(-a1+PI/2);fist(MXC,'#8a5c4a');pop();}
  const fr0=pose.feet[0].ankle[0]>pose.feet[1].ankle[0]?0:1;leg(pose.feet[1-fr0],1);leg(pose.feet[fr0],0);
  // пиджак в профиль
  const J=S([[sh0[0]-66,sh0[1]+6],[sh0[0]-12,sh0[1]-20],[sh0[0]+44,sh0[1]-6],[sh0[0]+86,sh0[1]+60],[sh0[0]+88,sh0[1]+170],[h[0]+76,h[1]-40],[h[0]+80,h[1]+58],[h[0]-10,h[1]+64],[h[0]-74,h[1]+50],[h[0]-74,h[1]-80],[sh0[0]-86,sh0[1]+120]]);
  shp(J,{fill:()=>LGl(0,sh0[1],0,h[1]+60,[[0,'#3a4e78'],[1,suit]]),shade:P0=>{sideSh(J,suit,suitS,4,-8);st(S([[sh0[0]+40,sh0[1]-4],[sh0[0]+28,sh0[1]+90],[sh0[0]+54,sh0[1]+200]],false),2.6,{line:ink(.55)});
    shp(El(h[0]+58,h[1]-56,4,4,8),{fill:'#0f1626',lw:2});st(Qd([h[0]-50,h[1]-10],[h[0],h[1]+4],[h[0]+50,h[1]-6]),2.4,{line:ink(.45)});}});
  // шея, воротник
  const NK=tube([[sh0[0]+8,sh0[1]-6],[sh0[0]+18,sh0[1]-70]],[64,58],[0,0]);shp(NK,{fill:MXC.skin,shade:()=>sideSh(NK,MXC.skin,MXC.skinS,6,0)});
  shp(S([[sh0[0]-18,sh0[1]-30],[sh0[0]+40,sh0[1]-20],[sh0[0]+46,sh0[1]+4],[sh0[0]-22,sh0[1]-4]]),{fill:'#d8dde3',lw:3.4,shade:P0=>fo(R(sh0[0]-30,sh0[1]-12,90,20),'#aeb6c2')});
  // голова — в профиль, с опущенным взглядом
  push();tr(sh0[0]+22,sh0[1]-92);rot(P.bow||0);sc(.92);
  profHead({pts:MX_HEAD,jaw:P.jaw||0,brow:P.brow||0,blink:P.blink||0,look:P.look||0,L:[4,-5],shine:0,stub:1,col:MXC,
    eye:[58,-66],browP:[56,-86],mouth:[[92,12],[74,10],[92,18]],nostril:[[104,-14],[96,-18],[94,-8]],fold:[[92,-24],[80,-6],[82,14]],ear:[-30,-52],
    inner:()=>{}});
  // волосы: укладка с объёмом спереди, виски короткие
  const HR=S([[-84,-40],[-90,-96],[-74,-140],[-36,-174],[16,-184],[58,-174],[86,-150],[96,-126],[76,-118],[54,-128],[30,-132],[0,-128],[-26,-118],[-40,-98],[-46,-66],[-60,-40],[-70,-14]]);
  shp(HR,{fill:'#2a1c16',lw:4.6,shade:()=>{fo(mv(HR,6,8),'#3e2a20',{boil:.3});fo(mv(HR,10,14),'#2a1c16',{boil:.3});for(let i=0;i<6;i++)st(Qd([-60+i*24,-150+i*2],[-30+i*24,-170+i*2],[10+i*22,-160]),2,{line:'rgba(10,6,6,.5)'});}});
  pop();
  // ближняя рука с сумкой
  {const a0=sw*.16+(P.armDrop||0),el=[sh0[0]+10+Math.sin(a0)*168,sh0[1]+36+Math.cos(a0)*168],a1=a0+.12,wr=[el[0]+Math.sin(a1)*156,el[1]+Math.cos(a1)*156];
    P.wrist=wr;
    if(P.bag)P.bag(wr);
    const UA=tube([[sh0[0]+8,sh0[1]+30],el,wr],[66,58,48],[1,0]);shp(UA,{fill:suit,shade:P0=>{sideSh(UA,suit,suitS,-6,-4);st(Qd([el[0]-16,el[1]-8],[el[0]+2,el[1]+4],[el[0]-6,el[1]+18]),2.4,{line:ink(.5)});}});
    shp(RR(wr[0]-22,wr[1]-18,44,22,8),{fill:'#e9edf1',lw:3}); // манжета рубашки
    push();tr(wr[0],wr[1]+16);rot(-a1);fist(MXC,MXC.skinS,P.open||0);pop();}
}
// кулак, сжимающий ручки (сбоку); open — разжимается
function fist(C,sh,open){open=open||0;const F=S([[-24,-10],[18,-14],[30,4],[28,34+open*20],[12,48+open*26],[-16,44],[-28,22]]);
  shp(F,{fill:C.skin,lw:3.8,shade:()=>{fo(mv(F,-6,-6),sh,{boil:.3});for(let i=0;i<3;i++)st(Qd([8,8+i*12],[22,10+i*12+open*8],[26,14+i*12+open*12]),2.2,{line:ink(.55)});}});}
// спортивная сумка с деньгами
function bag(at,ang,squash){push();tr(at[0],at[1]);rot(ang||0);sc(1+(squash||0)*.12,1-(squash||0)*.12);
  st(Qd([-40,0],[0,-50],[40,0]),9,{line:'#0d0c10'});
  const B=RR(-120,40,240,130,40);shp(B,{fill:()=>LGl(0,40,0,170,[[0,'#2a2a32'],[1,'#121217']]),shade:()=>{fo(R(-120,120,240,60),'rgba(0,0,0,.35)');st([[-110,74],[110,74]],3,{line:'#3a3a44'});
    fo(R(-40,40,80,140),'rgba(255,255,255,.04)');for(const x of [-70,70])fo(R(x-12,48,24,120),'#1a1a20');}});
  shp(RR(-20,62,40,16,5),{fill:'#9a9aa6',lw:2.4});pop();}

/* ================= сцена 3: ночной коридор больницы ================= */
function scene3(c,t){const g=c,d=5.8;
  // интеграл шага: фаза и путь (кадры считаются в любом порядке)
  const t1=3.5,t2=4.25,goAt=x=>1-E.ioS(inv(t1,t2,x));let ph=0,X=0;const dt=1/240;for(let x=0;x<t;x+=dt){const gg=goAt(x);ph+=dt/MXG.period*gg;X+=MXG.speed*gg*dt;}
  const go=goAt(t),pose=MXG.pose(ph+.15,go);const SC=.86,worldX=X*SC;
  // камера ведёт Макса, у двери останавливается
  const camX=Math.min(worldX,MXG.speed*SC*3.0)+lerp(0,40,E.ioS(inv(3.6,5.8,t))),cz=lerp(1,1.07,E.ioS(inv(3.8,5.8,t)));
  const DOOR=MXG.speed*SC*3.0+300;
  push();tr(540,1100);sc(cz);tr(-540-camX+380,-1100);
  // стена: внизу кафель, сверху краска; холодный ночной свет
  fo(R(camX-400,0,2000,1660),()=>LGl(0,200,0,1660,[[0,'#1c2a2f'],[.42,'#41585c'],[.43,'#2f4a4a'],[1,'#22393b']]),{boil:0});
  const x0=Math.floor((camX-500)/60)*60;for(let x=x0;x<camX+1700;x+=60)fo(R(x,1130,2,530),'rgba(0,0,0,.18)',{boil:0});for(let y=1130;y<1660;y+=60)fo(R(camX-400,y,2000,2),'rgba(0,0,0,.18)',{boil:0});
  fo(R(camX-400,1122,2000,10),'#5f7c7a',{boil:0});
  // поручень
  shp(R(camX-400,1300,2000,16),{fill:'#9fb3ae',lw:2.6,line:'rgba(0,0,0,.5)',boil:0});
  // лампы на потолке — лужи света на стене
  const l0=Math.floor((camX-600)/520)*520;for(let x=l0;x<camX+1700;x+=520){const lp=txp(x+260,190);glow(g,lp[0],lp[1]+260*cz,620*cz,'#bfe8e2',.22);
    shp(RR(x+170,170,180,22,6),{fill:'#eaffff',lw:3,boil:0});fo(S([[x+180,192],[x+340,192],[x+520,1120],[x],[1120]].slice(0,4).concat([[x,1120]])),'rgba(200,245,240,.06)',{boil:0});}
  // двери палат
  const d0=Math.floor((camX-700)/700)*700+180;for(let x=d0;x<camX+1700;x+=700){if(Math.abs(x-DOOR)<500)continue;
    shp(R(x,640,230,1020),{fill:'#506663',lw:3.4,shade:()=>{fo(R(x+16,656,198,988),'#5e7673');fo(R(x+70,720,90,150),'#0e1a1c');fo(R(x+70,720,30,150),'rgba(160,220,210,.15)');}});
    shp(R(x+190,1160,26,10),{fill:'#c9d3d0',lw:2});const tp=txp(x+115,600);g.save();reset(g);g.fillStyle='rgba(230,245,240,.7)';g.font=sfont(700,26*cz,'JBM');g.textAlign='center';g.fillText(String(300+((x/700)|0)%40),tp[0],tp[1]);g.restore();}
  // часы 03:47
  {const cx=DOOR-380,cy=500;shp(El(cx,cy,56,56,36),{fill:'#e6efec',lw:4,shade:()=>{st([[cx,cy],[cx+26,cy+18]],5);st([[cx,cy],[cx-6,cy-40]],4);}});}
  // дверь в реанимацию, табло, красная лампа
  const lampA=.75+.25*Math.sin(t*5);
  shp(R(DOOR-24,560,440,1100),{fill:'#2b3d3d',lw:4,shade:()=>{for(const xx of [DOOR,DOOR+200])shp(R(xx,620,192,1040),{fill:'#7f9692',lw:3.4,shade:()=>{fo(R(xx+34,700,124,300),'#cfe6e0');fo(R(xx+34,700,124,300),()=>LGl(xx,700,xx+124,1000,[[0,'rgba(255,255,255,.4)'],[1,'rgba(160,200,195,.1)']]));fo(R(xx+18,1180,156,24),'#5f7473');}});}});
  shp(RR(DOOR+6,430,380,96,10),{fill:'#f4f7f6',lw:4,boil:0});const sp2=txp(DOOR+196,478);g.save();reset(g);g.fillStyle='#d4222c';g.font=sfont(700,54*cz,'Osw');g.textAlign='center';g.textBaseline='middle';g.fillText('РЕАНИМАЦИЯ',sp2[0],sp2[1]);g.restore();
  const lp2=txp(DOOR+196,380);glow(g,lp2[0],lp2[1],420*cz*lampA,'#ff2a2a',.6*lampA);shp(El(DOOR+196,380,26,20,20),{fill:'#ff4040',lw:3,boil:0});
  // пол — линолеум с отражениями
  fo(R(camX-400,1660,2000,600),()=>LGl(0,1660,0,2200,[[0,'#2c3b3a'],[1,'#121a1a']]),{boil:0});
  for(let x=l0;x<camX+1700;x+=520)fo(R(x+200,1700,120,200),'rgba(200,245,240,.07)',{boil:0});
  const rp=txp(DOOR+196,1700);g.save();reset(g);g.fillStyle=rg(g,rp[0],rp[1],0,rp[0],rp[1],360*cz,[[0,`rgba(255,40,40,${.28*lampA})`],[1,'rgba(255,40,40,0)']]);g.fillRect(rp[0]-400*cz,rp[1]-40,800*cz,600);g.restore();
  // Макс и сумка
  const drop=t>4.45,fall=E.inQ(inv(4.45,4.72,t)),land=Math.max(0,t-4.72);
  const sw=Math.sin(ph*TAU)*go;
  push();tr(worldX,1660);sc(SC);
  let wr=null;const P={pose,lean:.06,swing:sw,go,bow:lerp(.06,.2,E.ioS(inv(4.7,5.5,t))),blink:((t%3.1)<.12)?1:0,brow:lerp(0,.8,E.ioS(inv(4.6,5.2,t))),
    armDrop:drop?lerp(0,-.06,fall):0,open:drop?E.outQ(inv(4.45,4.6,t)):0,bag:drop?null:(w=>{wr=w;const bA=-Math.sin(ph*TAU-.9)*.16*go;bag([w[0],w[1]+24],bA);})};
  maxSide(P);
  if(drop){const w=P.wrist;const y=lerp(w[1]+24,-170,fall),sq=land>0?Math.exp(-land*9)*Math.cos(land*30)*.8:0;bag([w[0]+18,Math.min(-170,y)],fall*.04,sq);}
  pop();
  pop();
  dust(g,t,26,'#cfeee8',5,.25,[0,300,1080,1300]);
}

/* ================= HUD, субтитры, склейки ================= */
const TXT=[[0,4.6,'Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят.',['глаза','хотят.']],
  [4.6,10.6,'Друг Миша хочет твои деньги: до открытия клуба месяц, а в кассе дыра в шестьсот тысяч долларов.',['деньги:','месяц,','шестьсот','тысяч','долларов.']],
  [10.6,16.4,'Ты везёшь деньги Лёше — но он в реанимации и уже не проснётся. Сумка остаётся у входа.',['Лёше','реанимации','проснётся.','входа.']]];
const HUDT=[['МОСКВА-СИТИ','07:40'],['КЛУБ МИШИ','СТРОЙКА'],['БОЛЬНИЦА','03:47']];
const syl=w=>Math.max(1,(w.toLowerCase().match(/[аеёиоуыэюя]/g)||[]).length);
const WORDS=[];for(const [a0,a1,tx,acc] of TXT){const ws=tx.split(' ').filter(w=>w!=='—');let tot=0;const dur=ws.map(w=>{const d=.11+syl(w)*.12+(/[,.:—]$/.test(w)?.16:0);tot+=d;return d;});
  const k=(a1-a0-.55)/tot;let t=a0+.2;const ch=[];let cur=[];ws.forEach((w,i)=>{const it={t:w,a:t,b:t+dur[i]*k,acc:acc.includes(w)};t+=dur[i]*k;cur.push(it);if(cur.length>=3||/[,.:]$/.test(w)||(cur.length===2&&syl(w)>3)){ch.push(cur);cur=[];}});if(cur.length)ch.push(cur);WORDS.push(...ch);}
function subs(c,t){const ch=WORDS.find(cw=>t>=cw[0].a-.05&&t<cw[cw.length-1].b+.12);if(!ch)return;c.save();reset(c);c.font=sfont(700,92,'Osw');const sp=c.measureText(' ').width*.9;
  const m=ch.map(w=>c.measureText(w.t.toUpperCase()).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ch.length-1),k=Math.min(1,960/tot);c.translate(540,1500);c.scale(k,k);let x=-tot/2;c.textBaseline='middle';c.textAlign='left';
  const pop2=E.outB(clamp((t-ch[0].a+.05)/.14),2.2);c.scale(.9+.1*pop2,.9+.1*pop2);
  for(let i=0;i<ch.length;i++){const w=ch[i],on=t>=w.a,s2=w.t.toUpperCase();c.lineJoin='round';c.lineWidth=16;c.strokeStyle='rgba(6,6,10,.82)';c.strokeText(s2,x,0);
    if(!on)c.fillStyle='rgba(170,170,176,.55)';else if(w.acc){c.fillStyle=lg(c,0,-40,0,40,[[0,'#ffd27a'],[1,'#ff7a12']]);}else c.fillStyle='#ffffff';
    c.shadowColor=on&&w.acc?'rgba(255,90,0,.6)':'rgba(0,0,0,0)';c.shadowBlur=on&&w.acc?26:0;c.fillText(s2,x,0);c.shadowBlur=0;x+=m[i]+sp;}c.restore();}
function hud(c,t,k){const [pl,tm]=HUDT[k];c.save();reset(c);c.shadowColor='rgba(0,0,0,.85)';c.shadowBlur=10;const bl=(Math.floor(t*2)%2)?.45:1;
  c.fillStyle=`rgba(255,80,50,${bl})`;c.beginPath();c.arc(70,128,6,0,TAU);c.fill();c.font=sfont(600,22,'JBM');c.letterSpacing='3px';c.textAlign='left';c.textBaseline='alphabetic';
  c.fillStyle='#ffa040';c.fillText(pl,88,136);const w=c.measureText(pl).width;c.fillStyle='rgba(235,235,235,.55)';c.fillText(' · ',88+w,136);c.fillStyle='rgba(235,235,235,.85)';c.fillText(tm,88+w+c.measureText(' · ').width,136);
  c.textAlign='right';c.font=sfont(600,42,'JBM');c.fillStyle='rgba(245,245,245,.95)';c.fillText('2012',W-66,142);c.restore();}

/* ================= кадр ================= */
const SHOTS=Q.get('style')==='m'?[[0,6,scene2]]:Q.get('style')==='c'?[[0,5.8,scene3]]:[[0,4.6,scene1],[4.6,10.6,scene2],[10.6,16.4,scene3]];
CLIP.fonts=['800 30px Man','600 24px Man','700 98px Osw','700 92px Osw','600 22px JBM','600 42px JBM'];
CLIP.init=async()=>{};
CLIP.draw=(c,t,i)=>{tframe(t,c);let k=0;for(let j=0;j<SHOTS.length;j++)if(t>=SHOTS[j][0])k=j;const sh=SHOTS[k];
  sh[2](c,t-sh[0]);reset(c);dyVig(c,.9,.92);
  // склейка: вспышка-хлопок на стыке
  for(let j=1;j<SHOTS.length;j++){const d=t-SHOTS[j][0];if(d>=-.05&&d<.12){c.save();reset(c);c.globalAlpha=d<0?(d+.05)/.05*.6:(1-d/.12)*.6;c.fillStyle='#fff';c.fillRect(0,0,W,H);c.restore();}}
  if(SHOTS.length>1){hud(c,t,k);subs(c,t);}grain(c,i,.045);};
})();
