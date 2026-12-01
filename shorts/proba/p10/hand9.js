"use strict";
/* Руки v9 (01.12, «Духless»). Форма кисти — с листа-образца Gemini (только силуэт: hand9_art.js, выгрузка hand9_ext.py),
   рисунок — наш, тремя стилями:
   dyn   «Династия+» — плоско, мягкий градиент по свету, без контура;
   night «Ночь»      — как принятые nightB: холодный свет, тень одним пятном, тонкий контур, светлая кромка;
   kino  «Кино»      — объём как в v15: градиент, глубокая тень у края, блик, тёплый контровой свет.
   HAND9.ST[стиль] — палитры; HAND9.part(c,P,T,pal,S,o) — заливка формы; HAND9.pose(c,имя,T,S) — поза как на листе;
   HAND9.hand(c,имя,i,o) — только кисть с манжетой: o.w — запястье на экране, o.dir — куда уходит предплечье (рад), o.k — масштаб. */
const HAND9=(()=>{
  const A=window.HAND9_ART;
  const hexA=(h,a)=>{if(h.startsWith('rgba'))return h;const n=parseInt(h.slice(1),16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`;};
  const ST={
    dyn:{id:'dyn',name:'Династия+',ol:null,lw:0,shade:'soft',L:[.6,.8],
      skin:{b:'#EEB58E',s:'#C98366',d:'#A3604C',hi:'#FFE1C8',ln:'rgba(150,80,60,.55)'},
      slv:{b:'#30364A',s:'#1D2130',d:'#151821',hi:'#5A6480'},
      cuf:{b:'#F6F3EC',s:'#C5CCD8',d:'#A6AEBE',hi:'#FFFFFF'},
      paper:{b:'#F8F5EE',s:'#D8D1C5',ln:'#BAB2A5'},desk:{b:'#A0704D',s:'#7C5237',ln:'#8C5F40'},
      glass:{liq:'#D9822B',liq2:'#B4581A',edge:'rgba(255,255,255,.75)',body:'rgba(220,235,245,.35)'},
      metal:'#C9CED6',ink:'#2B2521',bg:'#EFE9DF',bg2:'#E3DACC',pen:'#1F2A44'},
    night:{id:'night',name:'Ночь',ol:'#0C0F17',lw:2.4,shade:'hard',L:[.62,.78],rimL:[-.72,.69],
      skin:{b:'#DDB09A',s:'#8C6870',d:'#6A4F5D',hi:'#F4D4C4',rim:'rgba(200,220,255,.9)',ln:'rgba(12,15,23,.8)'},
      slv:{b:'#1E2436',s:'#11151F',d:'#0A0D14',hi:'#3B4662',rim:'rgba(175,200,245,.75)'},
      cuf:{b:'#CBD4E4',s:'#7D8AA3',d:'#5F6B82',hi:'#EEF3FB',rim:'rgba(230,240,255,.8)'},
      paper:{b:'#D6DEEB',s:'#8B97AD',ln:'#7B879D'},desk:{b:'#3C312F',s:'#251D1D',ln:'#30272A'},
      glass:{liq:'#C9762A',liq2:'#8A4A1C',edge:'rgba(225,238,255,.85)',body:'rgba(150,175,210,.25)'},
      metal:'#9AA6BA',ink:'#E8EDF6',bg:'#141A27',bg2:'#1C2334',pen:'#121A2E'},
    kino:{id:'kino',name:'Кино',ol:null,lw:0,shade:'vol',L:[.55,.83],rimL:[-.8,.6],
      skin:{b:'#E2A282',s:'#985747',d:'#6B3A31',hi:'#FFE9D6',rim:'rgba(255,196,128,.95)',ln:'rgba(105,52,40,.5)'},
      slv:{b:'#272B35',s:'#121419',d:'#08090C',hi:'#6A7385',rim:'rgba(255,190,120,.7)'},
      cuf:{b:'#EFEAE2',s:'#A1998F',d:'#776F66',hi:'#FFFFFF',rim:'rgba(255,214,160,.85)'},
      paper:{b:'#F1E7D6',s:'#A69882',ln:'#9A8C77'},desk:{b:'#70462C',s:'#3C2215',ln:'#5B3824'},
      glass:{liq:'#E08A2E',liq2:'#9C4A14',edge:'rgba(255,240,220,.9)',body:'rgba(255,230,200,.18)'},
      metal:'#D8D2CA',ink:'#F5EADC',bg:'#16110E',bg2:'#241B15',pen:'#1A1A22'}
  };
  // сглаженный контур: середины рёбер — опорные точки, вершины — ручки (мелкие ступеньки уходят, углы скругляются)
  function sp(c,P,T,dx=0,dy=0){const n=P.length,q=i=>{const r=T(P[(i%n+n)%n]);return [r[0]+dx,r[1]+dy];},m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];
    const a=m(q(n-1),q(0));c.moveTo(a[0],a[1]);for(let i=0;i<n;i++){const v=q(i),b=m(v,q(i+1));c.quadraticCurveTo(v[0],v[1],b[0],b[1]);}c.closePath();}
  function bbox(P,T){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const p of P){const q=T(p);x0=Math.min(x0,q[0]);y0=Math.min(y0,q[1]);x1=Math.max(x1,q[0]);y1=Math.max(y1,q[1]);}return [x0,y0,x1,y1];}
  // одна форма стилем S: заливка, свет, тень серпом (форма минус она же, сдвинутая к свету), кромка, контур
  function part(c,P,T,pal,S,o={}){const k=o.k||1,L=o.L||S.L,d=(o.d||7)*k,[x0,y0,x1,y1]=bbox(P,T),cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.max(x1-x0,y1-y0)/2+1;
    c.save();
    if(o.cast){c.save();c.filter=`blur(${o.cast.b*k}px)`;c.globalAlpha=o.cast.a;c.fillStyle=o.cast.col||'#000';c.beginPath();sp(c,P,T,o.cast.dx*k,o.cast.dy*k);c.fill();c.restore();}
    if(S.ol){c.beginPath();sp(c,P,T);c.lineWidth=S.lw*2*k;c.lineJoin='round';c.strokeStyle=S.ol;c.stroke();}
    c.beginPath();sp(c,P,T);c.fillStyle=pal.b;c.fill();
    c.save();c.beginPath();sp(c,P,T);c.clip();
    if(S.shade!=='hard'){const g=c.createLinearGradient(cx-L[0]*R,cy-L[1]*R,cx+L[0]*R,cy+L[1]*R);
      g.addColorStop(0,hexA(pal.hi||'#ffffff',S.shade==='vol'?.28:.18));g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,hexA(pal.s,S.shade==='vol'?.62:.42));
      c.fillStyle=g;c.fillRect(x0-4,y0-4,x1-x0+8,y1-y0+8);}
    c.save();if(S.shade!=='hard')c.filter=`blur(${(S.shade==='vol'?4.5:3)*k}px)`;
    c.beginPath();sp(c,P,T);sp(c,P,T,-L[0]*d,-L[1]*d);c.fillStyle=S.shade==='hard'?pal.s:hexA(pal.s,.8);c.fill('evenodd');c.restore();
    if(S.shade==='vol'){c.save();c.filter=`blur(${2.2*k}px)`;c.beginPath();sp(c,P,T);sp(c,P,T,-L[0]*d*.42,-L[1]*d*.42);c.fillStyle=hexA(pal.d,.55);c.fill('evenodd');c.restore();
      const hx=cx-L[0]*R*.4,hy=cy-L[1]*R*.4,hg=c.createRadialGradient(hx,hy,0,hx,hy,R*.6);hg.addColorStop(0,hexA(pal.hi||'#fff',.42));hg.addColorStop(1,hexA(pal.hi||'#fff',0));c.fillStyle=hg;c.fillRect(x0,y0,x1-x0,y1-y0);}
    if(pal.rim&&S.rimL){const r=S.rimL,w=(S.shade==='hard'?2.4:3.4)*k;c.save();if(S.shade!=='hard')c.filter=`blur(${.9*k}px)`;
      c.beginPath();sp(c,P,T);sp(c,P,T,r[0]*w,r[1]*w);c.fillStyle=pal.rim;c.fill('evenodd');c.restore();}
    c.restore();c.restore();}
  // линии между пальцами — короткие мягкие штрихи (без ногтей и складок)
  function lines(c,Ls,T,S,k){c.save();c.lineCap='round';
    for(const q of Ls){const a=T([q[0],q[1]]),m=T([q[2],q[3]]),b=T([q[4],q[5]]),ctl=[2*m[0]-(a[0]+b[0])/2,2*m[1]-(a[1]+b[1])/2];
      c.strokeStyle=S.skin.ln;c.lineWidth=(S.ol?1.5:2.3)*k;if(S.shade==='vol')c.filter=`blur(${.5*k}px)`;
      c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(ctl[0],ctl[1],b[0],b[1]);c.stroke();}
    c.restore();}
  // ---------- предметы ----------
  const lp=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];
  function quadPath(c,Q){c.beginPath();c.moveTo(Q[0][0],Q[0][1]);for(let i=1;i<4;i++)c.lineTo(Q[i][0],Q[i][1]);c.closePath();}
  function orderQ(Q){const cx=Q.reduce((s,p)=>s+p[0],0)/4,cy=Q.reduce((s,p)=>s+p[1],0)/4;return Q.slice().sort((a,b)=>Math.atan2(a[1]-cy,a[0]-cx)-Math.atan2(b[1]-cy,b[0]-cx));}
  function paper(c,Q,S,k,lines=7){Q=orderQ(Q);c.save();c.filter=`blur(${6*k}px)`;c.globalAlpha=S.id==='dyn'?.18:.45;c.fillStyle='#000';c.translate(5*k,8*k);quadPath(c,Q);c.fill();c.restore();
    if(S.ol){quadPath(c,Q);c.lineWidth=S.lw*k;c.strokeStyle=S.ol;c.stroke();}
    quadPath(c,Q);c.fillStyle=S.paper.b;c.fill();
    if(S.shade!=='hard'){const g=c.createLinearGradient(Q[0][0],Q[0][1],Q[2][0],Q[2][1]);g.addColorStop(0,'rgba(255,255,255,.25)');g.addColorStop(1,hexA(S.paper.s,.35));c.fillStyle=g;quadPath(c,Q);c.fill();}
    // строки текста: Q[0]-Q[1] — верх
    c.strokeStyle=S.paper.ln;c.lineWidth=2*k;c.lineCap='round';
    for(let i=0;i<lines;i++){const t=.22+i*.085;if(t>.86)break;const a=lp(Q[0],Q[3],t),b=lp(Q[1],Q[2],t),l=i===lines-1?.45:.84-(i%3)*.08;c.globalAlpha=.7;c.beginPath();const p0=lp(a,b,.12),p1=lp(a,b,.12+(l-.12));c.moveTo(p0[0],p0[1]);c.lineTo(p1[0],p1[1]);c.stroke();}
    c.globalAlpha=1;
    if(S.ol){quadPath(c,Q);c.lineWidth=S.lw*k;c.strokeStyle=S.ol;c.stroke();}}
  function desk(c,Q,S,k){Q=orderQ(Q);quadPath(c,Q);c.fillStyle=S.desk.b;c.fill();
    c.save();quadPath(c,Q);c.clip();const g=c.createLinearGradient(Q[0][0],Q[0][1],Q[3][0],Q[3][1]);g.addColorStop(0,'rgba(255,255,255,.12)');g.addColorStop(1,hexA(S.desk.s,.6));c.fillStyle=g;c.fillRect(-5000,-5000,10000,10000);
      c.strokeStyle=S.desk.ln;c.lineWidth=2*k;for(let i=1;i<9;i++){const a=lp(Q[0],Q[3],i/9),b=lp(Q[1],Q[2],i/9+.02*Math.sin(i*2.1));c.globalAlpha=.55;c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2,(a[1]+b[1])/2+3*k*Math.sin(i),b[0],b[1]);c.stroke();}
    c.restore();if(S.ol){quadPath(c,Q);c.lineWidth=S.lw*k;c.strokeStyle=S.ol;c.stroke();}}
  // ручка: центр, длина, толщина, угол оси к кончику
  function pen(c,cx,cy,L,Wd,ang,S,k){c.save();c.translate(cx,cy);c.rotate(ang);const w=Math.max(Wd*.62,8*k),h=L;
    c.save();c.filter=`blur(${3*k}px)`;c.globalAlpha=.3;c.fillStyle='#000';c.beginPath();c.roundRect(-h/2+4*k,-w/2+7*k,h,w,w/2);c.fill();c.restore();
    if(S.ol){c.beginPath();c.roundRect(-h/2,-w/2,h*.86,w,w/2);c.lineWidth=S.lw*2*k;c.strokeStyle=S.ol;c.stroke();}
    c.beginPath();c.moveTo(h*.36,-w*.42);c.lineTo(h*.5,0);c.lineTo(h*.36,w*.42);c.closePath();c.fillStyle=S.metal;c.fill();
    c.beginPath();c.roundRect(-h/2,-w/2,h*.86,w,w/2);c.fillStyle=S.pen;c.fill();
    c.fillStyle='rgba(255,255,255,.28)';c.beginPath();c.roundRect(-h/2+w*.3,-w*.38,h*.7,w*.22,w*.11);c.fill();
    c.fillStyle=S.metal;c.fillRect(-h*.44,-w*.62,h*.3,w*.18);c.fillRect(h*.22,-w/2,h*.07,w);c.restore();}
  // стакан с виски по коробке жидкости (x,y,w,h) — экранные
  function glass(c,x,y,w,h,S,k){const gx=x-7*k,gw=w+14*k,top=y-h*1.05,bot=y+h+7*k,G=S.glass;
    c.save();c.filter=`blur(${5*k}px)`;c.globalAlpha=.3;c.fillStyle='#000';c.beginPath();c.ellipse(gx+gw/2+6*k,bot+3*k,gw*.55,7*k,0,0,Math.PI*2);c.fill();c.restore();
    c.fillStyle=G.body;c.beginPath();c.roundRect(gx,top,gw,bot-top,5*k);c.fill();
    const lg=c.createLinearGradient(gx,y,gx,bot);lg.addColorStop(0,G.liq);lg.addColorStop(1,G.liq2);c.fillStyle=lg;c.beginPath();c.roundRect(gx+3*k,y,gw-6*k,bot-y-4*k,4*k);c.fill();
    c.fillStyle='rgba(255,255,255,.55)';c.save();c.translate(gx+gw*.3,y+h*.25);c.rotate(.25);c.fillRect(-9*k,-9*k,18*k,18*k);c.restore();c.save();c.translate(gx+gw*.62,y+h*.12);c.rotate(-.3);c.fillRect(-8*k,-8*k,16*k,16*k);c.restore();
    c.strokeStyle=S.ol||G.edge;c.lineWidth=(S.ol?S.lw:2.2)*k;c.beginPath();c.roundRect(gx,top,gw,bot-top,5*k);c.stroke();
    c.fillStyle=G.edge;c.globalAlpha=.65;c.fillRect(gx+gw*.12,top+6*k,4*k,bot-top-14*k);c.globalAlpha=1;
    c.strokeStyle=G.edge;c.lineWidth=1.6*k;c.beginPath();c.ellipse(gx+gw/2,top,gw/2,4.5*k,0,0,Math.PI*2);c.stroke();}
  // iPhone 4S: центр, длина, ширина, угол оси к верху экрана; scr(c,w,h) — экран в своих координатах
  function phone(c,cx,cy,L,Wd,ang,S,k,scr){c.save();c.translate(cx,cy);c.rotate(ang+Math.PI/2);const w=Wd*1.02,h=L*1.02;
    c.save();c.filter=`blur(${6*k}px)`;c.globalAlpha=.32;c.fillStyle='#000';c.beginPath();c.roundRect(-w/2+6*k,-h/2+9*k,w,h,10*k);c.fill();c.restore();
    if(S.ol){c.beginPath();c.roundRect(-w/2,-h/2,w,h,10*k);c.lineWidth=S.lw*2*k;c.strokeStyle=S.ol;c.stroke();}
    c.fillStyle=S.metal;c.beginPath();c.roundRect(-w/2,-h/2,w,h,10*k);c.fill();
    c.fillStyle='#0E1013';c.beginPath();c.roundRect(-w/2+2.5*k,-h/2+2.5*k,w-5*k,h-5*k,8*k);c.fill();
    const sw=w*.84,sh=h*.66,sy=-h/2+h*.17;c.save();c.translate(-sw/2,sy);c.beginPath();c.rect(0,0,sw,sh);c.clip();(scr||phoneScr)(c,sw,sh,S,k);c.restore();
    c.strokeStyle='#2A2E35';c.lineWidth=2*k;c.beginPath();c.arc(0,h/2-h*.085,h*.045,0,Math.PI*2);c.stroke();
    c.fillStyle='#2A2E35';c.beginPath();c.roundRect(-w*.12,-h/2+h*.075,w*.24,3*k,1.5*k);c.fill();
    if(S.shade!=='hard'){const g=c.createLinearGradient(-w/2,-h/2,w/2,h/2);g.addColorStop(0,'rgba(255,255,255,.18)');g.addColorStop(.45,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.roundRect(-w/2,-h/2,w,h,10*k);c.fill();}
    c.restore();}
  function phoneScr(c,w,h,S,k){c.fillStyle='#F2F3F6';c.fillRect(0,0,w,h);c.fillStyle='#D3D6DC';c.fillRect(0,0,w,h*.12);
    const b=(y,r,col,ww)=>{c.fillStyle=col;c.beginPath();c.roundRect(r?w-ww-w*.06:w*.06,y,ww,h*.11,6*k);c.fill();};
    b(h*.2,0,'#E2E4E8',w*.62);b(h*.36,1,'#5AC85F',w*.56);b(h*.52,0,'#E2E4E8',w*.5);b(h*.68,1,'#5AC85F',w*.64);}
  // ---------- поза целиком (как на листе) ----------
  function pose(c,name,T,S,k){const a=A[name],E=a.extra||{};
    if(E.desk)desk(c,E.desk.map(T),S,k);
    if(E.paper)paper(c,E.paper.map(T),S,k);
    if(E.whisky){const [x,y,w,h]=E.whisky,p=T([x,y]);glass(c,p[0],p[1],w*k,h*k,S,k);}
    if(E.phone){const [cx,cy,L,Wd,ang]=E.phone,p=T([cx,cy]);phone(c,p[0],p[1],L*k,Wd*k,ang,S,k);}
    const onTable=!!(E.paper||E.desk);
    a.sleeve.forEach(P=>part(c,P,T,S.slv,S,{k,d:10}));
    a.cuff.forEach(P=>part(c,P,T,S.cuf,S,{k,d:4}));
    a.skin.forEach(P=>part(c,P,T,S.skin,S,{k,d:9,cast:onTable?{dx:6,dy:10,b:6,a:S.id==='dyn'?.2:.42}:null}));
    lines(c,a.lines,T,S,k);
    if(E.pen){const [cx,cy,L,Wd,ang]=E.pen,p=T([cx,cy]);pen(c,p[0],p[1],L*k,Wd*k,ang,S,k);}}
  // ---------- только кисть (для сцен): запястье и направление предплечья берём из манжеты и рукава образца ----------
  const cen=P=>{let x=0,y=0;for(const p of P){x+=p[0];y+=p[1];}return [x/P.length,y/P.length];};
  function anchor(name,i){const a=A[name],cf=a.cuff[i]||a.cuff[0],sl=a.sleeve[i]||a.sleeve[0],sk=a.skin[i]||a.skin[0],w=cen(cf),s=cen(sl),f=cen(sk);
    return {w,dirSleeve:Math.atan2(s[1]-w[1],s[0]-w[0]),dirHand:Math.atan2(f[1]-w[1],f[0]-w[0])};}
  function hand(c,name,i,o){const a=A[name],S=o.S,k=o.k,an=anchor(name,i),rot=o.dir-an.dirSleeve,cs=Math.cos(rot),sn=Math.sin(rot),fl=o.flip?-1:1;
    const T=p=>{let x=(p[0]-an.w[0])*k,y=(p[1]-an.w[1])*k;if(o.flip){const r=an.dirSleeve,ca=Math.cos(-2*r),sa=Math.sin(-2*r);[x,y]=[x*ca+y*sa,x*sa-y*ca];}return [o.w[0]+x*cs-y*sn,o.w[1]+x*sn+y*cs];};
    if(o.cuff!==false)part(c,a.cuff[i]||a.cuff[0],T,S.cuf,S,{k,d:4});
    part(c,a.skin[i]||a.skin[0],T,S.skin,S,{k,d:9,cast:o.cast||null});
    lines(c,a.lines.filter(q=>{const sk=a.skin[i]||a.skin[0],[x0,y0,x1,y1]=bbox(sk,p=>p);return q[2]>=x0&&q[2]<=x1&&q[3]>=y0&&q[3]<=y1;}),T,S,k);
    return T;}
  return {ST,part,lines,pose,hand,anchor,paper,desk,pen,glass,phone,hexA,sp};
})();
