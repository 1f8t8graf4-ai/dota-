"use strict";
/* «Духless» v16 — общие вещи для мест d16/a.js, b.js, c.js: наезд камеры, размытый слой, мешки, силуэты, лучи, снег, дождь,
   экраны iOS 5 для айфона 4S, бумага, купюра. Всё рисуется заново каждый кадр (кадры считаются в любом порядке). */
window.DV=window.DV||{sc:{},tr:{},sy:{},hide:{},post:{}};
const K16={};
K16.push=(c,k,z0,z1,cx=540,cy=960,dx=0,dy=0)=>{const z=lp(z0,z1,k);c.translate(cx+dx*k,cy+dy*k);c.scale(z,z);c.translate(-cx,-cy);};
K16.shake=(c,t,a)=>{if(a>0)c.translate(a*Math.sin(t*61),a*.7*Math.cos(t*47));};
K16.blur=(c,draw,px,br=1)=>blur16(c,draw,`blur(${px}px) brightness(${br})`);
K16.ease=(u,a,d)=>c1io(c1cl((u-a)/d));
/* мешок с мусором: неровный, завязанные «ушки», складки, блики */
K16.bag=(g,x,y,s,col,seed,lit=0)=>{const r=rng(seed),n=14,P=[],sq=.62+.12*r();
  for(let i=0;i<n;i++){const a=-Math.PI/2+i/n*TAU,top=Math.max(0,-Math.sin(a)),rr=s*(.48+.12*r())*(1-.18*top);P.push([x+Math.cos(a)*rr*1.12,y+Math.sin(a)*rr*sq+(Math.sin(a)>0?s*.05:0)]);}
  const ny=y-s*sq*.5;g.save();
  g.fillStyle=col;g.beginPath();g.moveTo(P[0][0],P[0][1]);for(let i=1;i<=n;i++){const p=P[i%n],q=P[(i+1)%n];g.quadraticCurveTo(p[0],p[1],(p[0]+q[0])/2,(p[1]+q[1])/2);}g.closePath();g.fill();
  g.save();g.clip();g.fillStyle=lg(g,x,y-s*.6,x,y+s*.6,[[0,'rgba(255,255,255,.10)'],[.6,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.45)']]);g.fillRect(x-s*1.3,y-s,s*2.6,s*2);
  g.strokeStyle='rgba(0,0,0,.55)';g.lineWidth=s*.03;for(let i=0;i<6;i++){const dx=(i-2.5)*s*.16;g.beginPath();g.moveTo(x+dx*.25,ny+s*.06);g.quadraticCurveTo(x+dx*.9,y-s*.1,x+dx*1.5+s*.05*r(),y+s*.25);g.stroke();}
  for(let i=0;i<5;i++){const hx=x+(r()-.5)*s*.9,hy=y+(r()-.6)*s*.5,L=s*(.12+.22*r());g.strokeStyle=`rgba(225,232,240,${.18+.3*r()})`;g.lineWidth=s*(.012+.02*r());g.beginPath();g.moveTo(hx,hy);g.quadraticCurveTo(hx+L*.5,hy-L*.35,hx+L,hy-L*.1);g.stroke();}
  if(lit){g.globalCompositeOperation='screen';g.fillStyle=rg(g,x+s*.5,y-s*.2,0,x+s*.5,y-s*.2,s*.8,[[0,`rgba(255,150,60,${.22*lit})`],[1,'rgba(255,150,60,0)']]);g.fillRect(x-s*1.3,y-s,s*2.6,s*2);}
  g.restore();
  // горловина: скрученная шейка, узел и два «ушка»
  g.fillStyle=col;g.beginPath();g.moveTo(x-s*.07,ny+s*.08);g.lineTo(x-s*.04,ny-s*.1);g.lineTo(x+s*.05,ny-s*.1);g.lineTo(x+s*.08,ny+s*.08);g.closePath();g.fill();
  g.beginPath();g.ellipse(x,ny-s*.12,s*.07,s*.05,0,0,TAU);g.fill();
  for(const sd of [-1,1]){g.beginPath();g.moveTo(x,ny-s*.13);g.quadraticCurveTo(x+sd*s*.16,ny-s*.3,x+sd*s*.26,ny-s*.12);g.quadraticCurveTo(x+sd*s*.18,ny-s*.08,x+sd*s*.04,ny-s*.1);g.closePath();g.fill();
    g.strokeStyle='rgba(225,232,240,.28)';g.lineWidth=s*.015;g.beginPath();g.moveTo(x+sd*s*.04,ny-s*.16);g.quadraticCurveTo(x+sd*s*.14,ny-s*.26,x+sd*s*.22,ny-s*.16);g.stroke();}};
K16.bagCols=['#0d0e10','#121416','#16181b','#101511','#1a1c1f'];
K16.bags=(g,t,seed,y0,y1,n,o={})=>{const r=rng(seed),L=[];for(let i=0;i<n;i++)L.push([r()*1300-110,lp(y0,y1,r()),150+170*r(),Math.floor(r()*5),seed*31+i]);L.sort((a,b)=>a[1]-b[1]);
  for(const b of L){const white=o.white&&b[4]%9===0;K16.bag(g,b[0],b[1],b[2],white?'#b9bcc2':K16.bagCols[b[3]],b[4],o.lit?Math.max(0,Math.sin(t*7.85+b[0]*.004)):0);}};
/* оранжевая мигалка: полоса света бежит по кадру */
K16.beacon=(c,t,a=.32,y=960)=>{const x=540+760*Math.sin(t*7.85);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,y,0,x,y,700,[[0,`rgba(255,140,30,${a})`],[1,'rgba(255,140,30,0)']]);c.fillRect(0,0,W,H);c.restore();};
/* силуэт в профиль по грудь: o.hair — 'long' | 'short' | 'bald'; o.rim — цвет кромки; o.turn — поворот головы к камере 0..1, o.nod — кивок */
K16.prof=(c,x,y,s,o={})=>{c.save();c.translate(x,y);c.scale(s*(o.flip?-1:1),s);const col=o.col||'#07080b',hair=o.hair||'short',tn=o.turn||0,nd=o.nod||0;
  const B=new Path2D();B.moveTo(-170,420);B.bezierCurveTo(-170,240,-120,170,-40,150);B.lineTo(40,150);B.bezierCurveTo(120,170,170,240,170,420);B.closePath();
  const N=new Path2D();N.moveTo(-34,160);N.lineTo(-30,60);N.lineTo(34,60);N.lineTo(40,165);N.closePath();
  const Hd=new Path2D();Hd.ellipse(4+18*tn,-40+6*nd,74-8*tn,92,0,0,TAU);
  const F=new Path2D();F.moveTo(70-30*tn,-80);F.quadraticCurveTo(96-30*tn,-60,92-30*tn,-34);F.lineTo(108-36*tn,-6);F.lineTo(90-30*tn,4);F.quadraticCurveTo(92-30*tn,22,84-30*tn,30);F.quadraticCurveTo(88-30*tn,52,62-26*tn,74);F.lineTo(30,90);F.closePath();
  const Hr=new Path2D();if(hair==='long'){Hr.moveTo(-74,-60);Hr.bezierCurveTo(-90,-150,40,-170,78,-90);Hr.bezierCurveTo(70,-70,40,-90,20,-60);Hr.bezierCurveTo(-10,0,-20,120,-60,260);Hr.bezierCurveTo(-120,250,-110,140,-100,40);Hr.closePath();}
  else if(hair==='short'){Hr.moveTo(-74,-50);Hr.bezierCurveTo(-80,-140,40,-160,76,-96);Hr.bezierCurveTo(50,-92,10,-110,-20,-96);Hr.lineTo(-60,-20);Hr.closePath();}
  c.save();c.translate(0,6*nd);c.fillStyle=col;c.fill(Hd);c.fill(F);if(hair!=='bald')c.fill(Hr);c.restore();c.fillStyle=col;c.fill(N);c.fill(B);
  if(o.rim){c.save();c.globalCompositeOperation='source-atop';for(const S of [Hd,F,N,B]){c.save();c.clip(S);c.fillStyle=o.rim;c.globalAlpha=o.ra??.85;c.fill(S);c.globalAlpha=1;c.translate(-14,0);c.fillStyle=col;c.fill(S);c.restore();}c.restore();}
  c.restore();};
/* силуэт в рост — женщина с длинными волосами (поверх pers3) */
K16.persF=(c,x,y,h,o={})=>{pers3(c,x,y,h,Object.assign({w:.86},o));const k=h/1000;c.save();c.translate(x,y);c.scale(k*(o.flip?-1:1),k);c.fillStyle=o.col||'#07060a';
  c.beginPath();c.moveTo(-62,-930);c.bezierCurveTo(-80,-1000,80,-1010,64,-920);c.bezierCurveTo(84,-860,96,-760,70,-690);c.lineTo(-70,-690);c.bezierCurveTo(-96,-770,-84,-860,-62,-930);c.fill();
  if(o.rim){c.globalCompositeOperation='source-atop';c.fillStyle=o.rim;c.globalAlpha=.5;c.fillRect(30,-1010,50,330);}c.restore();};
/* луч сверху с пылью */
K16.beam=(c,t,x,top,bot,w0,w1,col,a=.5,seed=1)=>{c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,x,top,x,bot,[[0,rgba(col,a)],[1,rgba(col,0)]]);
  c.beginPath();c.moveTo(x-w0,top);c.lineTo(x+w0,top);c.lineTo(x+w1,bot);c.lineTo(x-w1,bot);c.closePath();c.fill();
  const r=rng(seed);for(let i=0;i<40;i++){const yy=lp(top,bot,(r()+t*.03*(.5+r()))%1),ww=lp(w0,w1,(yy-top)/(bot-top)),xx=x+(r()*2-1)*ww*.9;c.fillStyle=rgba(col,.35*r()*a);c.beginPath();c.arc(xx,yy,1.5+2*r(),0,TAU);c.fill();}
  c.fillStyle=rg(c,x,bot,0,x,bot,w1*1.2,[[0,rgba(col,a*.7)],[1,rgba(col,0)]]);c.fillRect(x-w1*1.3,bot-w1*.4,w1*2.6,w1*.8);c.restore();};
K16.snow=(c,t,n,seed,a=.8,sp=90)=>{const r=rng(seed);c.save();c.fillStyle=`rgba(235,240,250,${a})`;for(let i=0;i<n;i++){const x=(r()*1200+Math.sin(t*.8+i)*30)%1200-60,y=(r()*2000+t*sp*(.6+r()))%2000-40,s=1.5+3*r();c.beginPath();c.arc(x,y,s,0,TAU);c.fill();}c.restore();};
K16.rain=(c,t,n,seed,a=.35)=>{const r=rng(seed);c.save();c.strokeStyle=`rgba(200,215,235,${a})`;c.lineWidth=2;c.beginPath();for(let i=0;i<n;i++){const x=(r()*1300+t*90)%1300-110,y=(r()*2100+t*2400*(.8+.4*r()))%2100-90;c.moveTo(x,y);c.lineTo(x-14,y+60);}c.stroke();c.restore();};
/* экраны iOS 5: строка статуса */
K16.ios=(x,w,h,o={})=>{const sb=h*.035;x.fillStyle=o.bar||'rgba(0,0,0,.85)';x.fillRect(0,0,w,sb);const f=`600 ${sb*.62|0}px Man`;
  txt(x,o.op||'МТС  3G',w*.04,sb/2,{font:f,fill:'#fff',align:'left'});txt(x,o.time||'05:47',w/2,sb/2,{font:`700 ${sb*.66|0}px Man`,fill:'#fff'});
  const bx=w*.84,bw=w*.11,bh=sb*.5,lvl=o.bat??.09;x.strokeStyle='#fff';x.lineWidth=1.5;x.strokeRect(bx,sb/2-bh/2,bw,bh);x.fillStyle=lvl<.15?'#ff3b30':'#fff';x.fillRect(bx+2,sb/2-bh/2+2,(bw-4)*lvl,bh-4);x.fillRect(bx+bw,sb/2-bh/4,3,bh/2);return sb;};
/* купюра 100 $ */
K16.bill=(c,x,y,s,ang,o={})=>{c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s*(o.sy??1));const w=320,h=136;c.fillStyle='#c9d2c3';c.fillRect(-w/2,-h/2,w,h);
  c.strokeStyle='#6f8070';c.lineWidth=3;c.strokeRect(-w/2+8,-h/2+8,w-16,h-16);c.fillStyle='#9aab98';c.beginPath();c.ellipse(-20,0,42,52,0,0,TAU);c.fill();c.fillStyle='#5f6f60';c.beginPath();c.ellipse(-20,-6,22,28,0,0,TAU);c.fill();
  for(const [xx,yy] of [[-w/2+30,-h/2+26],[w/2-30,-h/2+26],[-w/2+30,h/2-26],[w/2-30,h/2-26]])txt(c,'100',xx,yy,{font:'800 26px Man',fill:'#3d4c3f'});
  c.fillStyle='rgba(70,90,74,.5)';c.fillRect(60,-30,90,6);c.fillRect(60,-14,70,6);c.fillStyle='#d8b65a';c.fillRect(-w/2+60,-h/2,10,h);
  if(o.crumple){c.strokeStyle='rgba(60,70,60,.35)';c.lineWidth=2;for(let i=0;i<6;i++){c.beginPath();c.moveTo(-w/2+i*55,-h/2);c.lineTo(-w/2+i*55+30,h/2);c.stroke();}}c.restore();};
/* бумага с текстом в буфер: строки [[текст, x, y, шрифт, цвет]] */
K16.paperBuf=(key,w,h,draw)=>{K16._pb=K16._pb||{};if(!K16._pb[key]){const cv=mk(w,h),x=cv.getContext('2d');draw(x,w,h);K16._pb[key]=cv;}return K16._pb[key];};
