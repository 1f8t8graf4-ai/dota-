"use strict";
/* «Духless» — минута (10.12): новые сцены. M6F[имя](c, lt — секунды от начала кадра, dur, t — время ролика, o).
   Люди: лицо в анфас — крупно и детально (m60/ppl.js), остальные — силуэтом, сзади, мелко. */
window.M6F={};
{
const F6=window.M6F,MP=window.M6P;
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,L=(a,b,k)=>a+(b-a)*k,io=k=>{k=cl(k);return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;},eo=k=>1-Math.pow(1-cl(k),3);
const hh=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
const S0={ol:'#0c0f17',lw:2.3,flat:true};
function person(c,fn,x,y,s,P){c.save();c.translate(x,y);c.scale(s,s);fn(c,{...S0,s},P);c.restore();}
// огни в расфокусе: фон за крупными планами
function bokeh(c,t,o){const G=o.g||[[0,'#0d1424'],[1,'#05070c']];c.fillStyle=LG(c,0,0,0,H,G);c.fillRect(0,0,W,H);
  const n=o.n||26,cols=o.cols||['#ffcf8a','#8ab8ff','#ff8ac8'];c.save();c.globalCompositeOperation='screen';
  for(let i=0;i<n;i++){const r=(o.rmin||40)+hh(i*3.1)*(o.rmax||120),x=((hh(i*7.7)*1.4-.2)*W+t*(o.v||14)*(.4+hh(i)))%(W+300)-150,y=(o.y0||160)+hh(i*5.3)*(o.yh||900),a=(o.a||.32)*(.4+.6*hh(i*9.1))*(.85+.15*Math.sin(t*1.7+i));
    c.fillStyle=rg(c,x,y,0,x,y,r,[[0,rgba(cols[i%cols.length],a)],[.62,rgba(cols[i%cols.length],a*.75)],[1,rgba(cols[i%cols.length],0)]]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();}
function lit(c,x,y,r,col,a){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,y,0,x,y,r,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.fillRect(0,0,W,H);c.restore();}
const env=(k,t)=>{const E=window.VO60.env[k];if(!E)return 0;const i=Math.round((t-E.a)*30);return i>=0&&i<E.e.length?E.e[i]:0;};
const blink=(t,ph)=>{const x=(t+ph)%3.4;return x<.12?.1:1;};
/* ---------- Юля: улица ночью (фон — огни), бар (неон) ---------- */
F6.yu=(c,lt,dur,t,o)=>{const bar=o.bg==='bar';
  if(bar){bokeh(c,t,{g:[[0,'#1a0d1e'],[.6,'#0d0712'],[1,'#050307']],cols:['#ff4fa8','#ffb35c','#a85cff','#ff4fa8'],n:30,a:.36,y0:120,yh:1000,v:8});
    c.save();c.globalCompositeOperation='screen';c.filter='blur(14px)';c.strokeStyle='rgba(255,80,170,.85)';c.lineWidth=18;c.beginPath();c.moveTo(-40,430);c.bezierCurveTo(260,380,420,520,700,450);c.stroke();c.filter='none';c.restore();}
  else{bokeh(c,t,{g:[[0,'#0b1220'],[.7,'#070b14'],[1,'#030408']],cols:['#ffcf8a','#8ab8ff','#ffd8a8','#6f9cff'],n:28,a:.3,v:-18});
    c.save();c.globalAlpha=.5;for(let i=0;i<46;i++){const x=(hh(i*3.3)*W+t*14*(1+hh(i)))%W,y=(hh(i*7.1)*H+t*(60+60*hh(i*2.2)))%H;c.fillStyle='rgba(235,242,255,.7)';c.beginPath();c.arc(x,y,1.4+2.4*hh(i*5),0,TAU);c.fill();}c.restore();}
  let dx=0,look=0,tilt=.012*Math.sin(t*1.3),browUp=0,mouth='flat',talk=0,open=.48*blink(t,.7);
  if(o.look==='away'){const k=io((lt-1.25)/.45);dx=L(-1.3,.1,k);look=L(-.62,0,k);}
  if(o.turn){const k=io((lt-.9)/.5);dx=L(1.6,0,k);look=L(.6,.05,k);}
  if(o.talk){talk=env('yu',t)*.95;mouth='smirk';browUp=1;dx=.25*Math.sin(t*2.1);tilt=.03*Math.sin(t*1.9)-.02;}
  if(o.arrog){tilt=-.06+.01*Math.sin(t*2);open=.36*blink(t,.4);look=-.1;}
  if(o.num){open=.5*blink(t,.2);}
  const s=o.s||22.5,cx=540,cy=o.cy||1080;
  person(c,MP.yulia,cx,cy,s,{dx,look,tilt,browUp,mouth,talk,open,ty:46});
  lit(c,bar?140:940,bar?520:420,560,bar?'#ff6ab8':'#9ec4ff',.12);
  if(o.num){const k=eo((lt-.08)/.22),sc=L(1.5,1,k);c.save();c.translate(540,470);c.scale(sc,sc);c.globalAlpha=cl(k*1.4);
    txt(c,'19',0,0,{font:'900 330px Mont',fill:'#ffd23f',sw:16,stroke:'rgba(10,8,4,.9)',shadow:'rgba(255,190,60,.55)',sb:46});
    txt(c,'ЛЕТ',0,200,{font:'800 54px Mont',fill:'#fff3d0',ls:14,sw:8,stroke:'rgba(10,8,4,.9)'});c.restore();}};
/* ---------- Лёша: туалет больницы, свет из окна ---------- */
F6.le=(c,lt,dur,t,o)=>{c.fillStyle=LG(c,0,0,0,H,[[0,'#9fb3ae'],[.55,'#7d928e'],[1,'#3c4847']]);c.fillRect(0,0,W,H);
  c.save();c.filter='blur(10px)';c.strokeStyle='rgba(60,80,78,.45)';c.lineWidth=5;for(let x=-40;x<W+80;x+=118){c.beginPath();c.moveTo(x,0);c.lineTo(x+20,H);c.stroke();}for(let y=0;y<H;y+=118){c.beginPath();c.moveTo(0,y);c.lineTo(W,y+12);c.stroke();}
  c.fillStyle='rgba(240,250,255,.85)';c.fillRect(-60,180,330,640);c.filter='none';c.restore();
  lit(c,120,480,900,'#eef8ff',.35);
  const talk=env('le',t),s=o.close?25.5:22.5,cy=o.close?1110:1090,smile=.75+.25*Math.sin(t*1.1);
  person(c,MP.lesha,540,cy,s,{dx:.35*Math.sin(t*1.6),look:.05,tilt:.025*Math.sin(t*1.4),talk,smile,open:.52*blink(t,1.3),ty:42});};
/* ---------- ресторан: Юля (за кадром) выплёскивает краску на шубу богачки ---------- */
// мех: гладкий контур (сплайн), пушистый край кругами, мягкая тень, ворс короткими дугами — без колючек
function smooth(c,P){const n=P.length;c.beginPath();c.moveTo(P[0][0],P[0][1]);for(let i=0;i<n-1;i++){const a=P[Math.max(0,i-1)],b=P[i],d=P[i+1],e=P[Math.min(n-1,i+2)];
  c.bezierCurveTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1]);}c.closePath();}
function furBlob(c,pts,col,sh,seed,puff){const n=pts.length;
  c.save();c.fillStyle=col;for(let i=0;i<n-1;i++){const p=pts[i],q=pts[i+1];for(let j=0;j<7;j++){const k=j/7,x=L(p[0],q[0],k),y=L(p[1],q[1],k),r=(puff||18)*(.7+.6*hh(seed+i*7+j));
    c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}}
  smooth(c,pts);c.fill();c.clip();
  c.fillStyle=LG(c,0,0,W,0,[[0,'rgba(255,255,255,.18)'],[.5,'rgba(0,0,0,0)'],[1,rgba(sh,.45)]]);c.fillRect(0,0,W,H);
  c.lineWidth=2.4;c.lineCap='round';for(let i=0;i<260;i++){const x=hh(seed+i*1.7)*W,y=hh(seed+i*2.9)*H,r=10+12*hh(i*5.1),a=hh(i*3.3)*TAU;
    c.strokeStyle=i%4?rgba(sh,.18):'rgba(255,255,255,.35)';c.beginPath();c.arc(x,y,r,a,a+1.1);c.stroke();}
  c.restore();}
F6.resto=(c,lt,dur,t,o)=>{const hit=.58,e=lt-hit;
  let shx=0,shy=0;if(e>0){const a=Math.exp(-e*8);shx=a*16*Math.sin(e*60);shy=a*10*Math.sin(e*53+1);}c.save();c.translate(shx,shy);
  c.fillStyle=LG(c,0,0,0,H,[[0,'#1d120b'],[.5,'#120b07'],[1,'#080504']]);c.fillRect(-40,-40,W+80,H+80);
  for(let x=-40;x<W+80;x+=170){c.fillStyle=rgba('#2a1a10',.8);c.fillRect(x,0,8,980);}
  bokeh(c,t,{g:[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,0)']],cols:['#ffcf7a','#ffe2a8','#ffb45c'],n:22,a:.4,y0:40,yh:520,rmin:30,rmax:90,v:4});
  for(const [x,y] of [[300,160],[780,120]]){lit(c,x,y,260,'#ffd38a',.4);c.fillStyle='rgba(255,236,196,.9)';c.beginPath();c.arc(x,y,24,0,TAU);c.fill();}
  // стол за ней: скатерть, бокалы, свеча
  c.fillStyle=LG(c,0,930,0,1160,[[0,'#d9cfc0'],[1,'#9d9282']]);c.beginPath();c.moveTo(-40,960);c.lineTo(W+40,940);c.lineTo(W+40,1180);c.lineTo(-40,1200);c.fill();
  const shake=e>0&&e<.6?Math.exp(-e*7)*Math.sin(e*70)*6:0;
  for(const [x,h,cc] of [[170,150,'#e8eef4'],[880,170,'#e8eef4'],[760,120,'#f4e9dc']]){c.save();c.translate(x+shake,930);c.strokeStyle=rgba(cc,.8);c.lineWidth=4;c.beginPath();c.moveTo(-26,-h);c.quadraticCurveTo(-28,-h*.45,0,-h*.38);c.quadraticCurveTo(28,-h*.45,26,-h);c.moveTo(0,-h*.38);c.lineTo(0,0);c.moveTo(-22,0);c.lineTo(22,0);c.stroke();
    c.fillStyle='rgba(150,20,40,.55)';c.beginPath();c.moveTo(-24,-h*.62);c.quadraticCurveTo(0,-h*.48,24,-h*.62);c.quadraticCurveTo(0,-h*.42,-24,-h*.62);c.fill();c.restore();}
  {const fl=1+.12*Math.sin(t*23)+.06*Math.sin(t*41);c.fillStyle='#efe6d6';c.fillRect(600,860,26,80);lit(c,613,850,170*fl,'#ffcf7a',.5);c.fillStyle='#ffe9a8';c.beginPath();c.ellipse(613,846,8*fl,18*fl,0,0,TAU);c.fill();}
  // богачка со спины: шуба (белый песец), тёмные волосы в пучке, серёжка
  const jolt=e>0?Math.exp(-e*5)*(1-Math.exp(-e*30)):0,turn=e>0?eo(e/.35)*1:0;
  c.save();c.translate(0,-jolt*26);
  const coat=[[120,1990],[160,1640],[220,1360],[300,1170],[410,1080],[540,1050],[670,1080],[780,1170],[860,1360],[920,1640],[960,1990]];
  furBlob(c,coat,'#ece6dd','#8c8274',11,22);
  c.save();smooth(c,coat);c.clip();
  c.fillStyle=LG(c,0,1000,0,1980,[[0,'rgba(255,255,255,0)'],[1,'rgba(60,52,44,.45)']]);c.fillRect(0,900,W,1100);
  c.fillStyle='rgba(90,80,70,.28)';c.beginPath();c.moveTo(540,1100);c.quadraticCurveTo(560,1500,520,1980);c.lineTo(600,1980);c.quadraticCurveTo(600,1500,560,1100);c.fill();c.restore();
  // голова и пучок
  c.save();c.translate(540+turn*22,850);c.rotate(turn*.08);
  c.fillStyle='#d2a893';c.fillRect(-46,60,92,90);c.fillStyle='rgba(120,80,70,.35)';c.fillRect(10,60,36,90);
  c.fillStyle='#1c1412';c.beginPath();c.ellipse(0,0,112,132,0,0,TAU);c.fill();c.beginPath();c.arc(-6,-134,68,0,TAU);c.fill();
  c.strokeStyle='rgba(120,96,84,.5)';c.lineWidth=3;for(let i=0;i<9;i++){c.beginPath();c.arc(-6,-134,24+i*4.5,-.6+i*.2,1.4+i*.25);c.stroke();}
  c.strokeStyle='rgba(255,210,170,.4)';c.lineWidth=7;c.beginPath();c.ellipse(0,0,110,130,0,Math.PI*1.1,Math.PI*1.55);c.stroke();
  c.fillStyle='#c79b86';c.beginPath();c.ellipse(-108,14,16,28,0,0,TAU);c.fill();
  c.fillStyle='#fff';c.beginPath();c.arc(-110,50,8,0,TAU);c.fill();lit(c,-110,50,46,'#ffffff',.75);c.restore();
  furBlob(c,[[330,1110],[390,1020],[470,985],[540,978],[610,985],[690,1020],[750,1110],[650,1150],[540,1130],[430,1150],[330,1110]],'#f3eee6','#8c8274',29,20);
  // краска: попадание, растёт пятно, капли текут
  if(e>0){const g=eo(e/.12),cx=650,cy=1120;c.save();c.fillStyle='#c4141f';c.beginPath();
    for(let i=0;i<=40;i++){const a=i/40*TAU,r=(110+60*hh(i*3.7)+(i%5===0?90*hh(i):0))*g;i?c.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r*.8):c.moveTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r*.8);}c.closePath();c.fill();
    for(let i=0;i<14;i++){const x=cx-120+hh(i*4.4)*250,l=cl((e-.08)/1.2)*(120+260*hh(i*7.3)),w=8+12*hh(i);c.fillRect(x-w/2,cy+20,w,l);c.beginPath();c.arc(x,cy+20+l,w*.75,0,TAU);c.fill();}
    c.fillStyle='rgba(255,140,140,.45)';c.beginPath();c.ellipse(cx-30,cy-40,60*g,18*g,-.3,0,TAU);c.fill();
    for(let i=0;i<46;i++){const a=-Math.PI*.95+hh(i*2.3)*Math.PI*1.4,v=500+900*hh(i*6.1),tt=Math.min(e,1.2),x=cx+Math.cos(a)*v*tt,y=cy+Math.sin(a)*v*tt+900*tt*tt,r=5+12*hh(i*8.8);
      if(y<H+30){c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}}c.restore();}
  c.restore();
  // струя из-за кадра слева: от ведра к шубе
  if(lt>.12&&lt<hit+.3){const k=cl((lt-.12)/(hit-.12)),k0=cl((lt-.12-.24)/(hit-.12)),P=u=>{const x=L(-160,650,u),y=L(520,1120,u)-Math.sin(u*Math.PI)*260;return [x,y];};
    c.save();c.fillStyle='#c4141f';c.strokeStyle='#c4141f';c.lineCap='round';
    for(let j=0;j<16;j++){const u=L(k0,k,j/15),p=P(u);c.lineWidth=46+44*(j/15);if(j){const q=P(L(k0,k,(j-1)/15));c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(p[0],p[1]);c.stroke();}}
    const h=P(k);c.beginPath();c.arc(h[0],h[1],64,0,TAU);c.fill();for(let j=0;j<8;j++){const u=L(k0,k,hh(j*3.1)),p=P(u);c.beginPath();c.arc(p[0]+(hh(j*5.5)-.5)*90,p[1]+(hh(j*7.7)-.5)*90,8+10*hh(j),0,TAU);c.fill();}c.fillStyle='rgba(255,160,160,.5)';c.beginPath();c.ellipse(h[0]-12,h[1]-16,18,10,-.5,0,TAU);c.fill();c.restore();}
  c.restore();};
/* ---------- вход в детское отделение: Юля ведёт клоуна, силуэты со спины ---------- */
function walker(c,x,y,s,ph,who){const b=Math.abs(Math.sin(ph))*10,sw=Math.sin(ph)*.32;c.save();c.translate(x,y-b);c.scale(s,s);
  const ink='#07080c',rim='rgba(255,236,200,.85)';
  const leg=(side,a,w0,w1,len,shoe)=>{c.save();c.translate(side*w0,-len);c.rotate(a);c.fillStyle=ink;c.beginPath();c.moveTo(-w0*.55,0);c.lineTo(w0*.55,0);c.lineTo(w1*.5,len);c.lineTo(-w1*.5,len);c.fill();
    c.beginPath();c.ellipse(shoe*.25,len,shoe,shoe*.42,0,0,TAU);c.fill();c.restore();};
  if(who==='yu'){leg(-1,sw,34,26,330,34);leg(1,-sw,34,26,330,34);
    c.fillStyle=ink;c.beginPath();c.moveTo(-120,-320);c.lineTo(120,-320);c.lineTo(108,-720);c.quadraticCurveTo(0,-800,-108,-720);c.fill();
    c.beginPath();c.ellipse(0,-820,60,72,0,0,TAU);c.fill();c.beginPath();c.moveTo(-64,-820);c.quadraticCurveTo(-80,-650,-56,-560);c.lineTo(56,-560);c.quadraticCurveTo(80,-650,64,-820);c.fill();
    c.strokeStyle=rim;c.lineWidth=5;c.beginPath();c.ellipse(0,-820,60,72,0,Math.PI*1.15,Math.PI*1.85);c.stroke();
    c.save();c.strokeStyle='rgba(220,200,170,.9)';c.lineWidth=4;for(let i=0;i<34;i++){const a=Math.PI*(1.05+.9*i/33),r=118+8*hh(i);c.beginPath();c.moveTo(Math.cos(a)*r*.95,-720+Math.sin(a)*48);c.lineTo(Math.cos(a)*(r+16),-720+Math.sin(a)*60-6);c.stroke();}c.restore();}
  else{leg(-1,sw,56,70,320,80);leg(1,-sw,56,70,320,80);
    c.fillStyle=ink;c.beginPath();c.moveTo(-150,-320);c.lineTo(150,-320);c.lineTo(140,-730);c.quadraticCurveTo(0,-790,-140,-730);c.fill();
    c.beginPath();c.ellipse(0,-830,58,66,0,0,TAU);c.fill();
    for(let i=0;i<22;i++){const a=Math.PI*(.85+1.3*i/21),r=70+10*hh(i);const x=Math.cos(a)*r,y=-840+Math.sin(a)*r*.9;c.fillStyle='#160b05';c.beginPath();c.arc(x,y,30,0,TAU);c.fill();
      c.strokeStyle='rgba(255,160,90,.9)';c.lineWidth=4;c.beginPath();c.arc(x,y,30,Math.PI*1.1,Math.PI*1.8);c.stroke();}
    c.strokeStyle=rim;c.lineWidth=5;c.beginPath();c.moveTo(-150,-330);c.lineTo(-142,-725);c.moveTo(150,-330);c.lineTo(142,-725);c.stroke();}
  c.restore();}
F6.walk=(c,lt,dur,t)=>{c.fillStyle='#0b0e14';c.fillRect(0,0,W,H);const vx=540,vy=760;
  c.fillStyle=LG(c,0,vy,0,H,[[0,'#1b2230'],[1,'#0a0d13']]);c.beginPath();c.moveTo(-200,H);c.lineTo(vx-120,vy+150);c.lineTo(vx+120,vy+150);c.lineTo(W+200,H);c.fill();
  c.fillStyle='#141a24';c.beginPath();c.moveTo(-200,-100);c.lineTo(vx-120,vy-260);c.lineTo(vx-120,vy+150);c.lineTo(-200,H);c.fill();c.beginPath();c.moveTo(W+200,-100);c.lineTo(vx+120,vy-260);c.lineTo(vx+120,vy+150);c.lineTo(W+200,H);c.fill();
  for(let i=0;i<5;i++){const k=Math.pow(.62,i),y=L(vy-260,-60,k),x0=L(vx-120,-200,k),x1=L(vx+120,W+200,k);c.fillStyle=rgba('#e8f2ff',.5*k);c.fillRect(x0+(x1-x0)*.32,y-6,(x1-x0)*.36,10*k+3);}
  c.fillStyle='#fff6e2';c.fillRect(vx-118,vy-250,236,400);lit(c,vx,vy-60,620,'#fff0d0',.55);
  c.fillStyle='#2d67b0';c.fillRect(vx-112,vy-330,224,60);txt(c,'ДЕТСКОЕ',vx,vy-312,{font:'800 26px Mont',fill:'#fff'});txt(c,'ОТДЕЛЕНИЕ',vx,vy-285,{font:'800 22px Mont',fill:'#fff'});
  c.save();c.globalAlpha=.35;c.fillStyle=LG(c,0,vy+150,0,H,[[0,'#fff0d0'],[1,'rgba(255,240,208,0)']]);c.beginPath();c.moveTo(vx-118,vy+150);c.lineTo(vx+118,vy+150);c.lineTo(vx+300,H);c.lineTo(vx-300,H);c.fill();c.restore();
  const ph=lt*7.4,s=L(1,.86,lt/dur);
  walker(c,410,1820,s,ph,'yu');walker(c,690,1830,s*1.02,ph+Math.PI,'cl');
  c.fillStyle='#07080c';c.save();c.translate(550,1820-520*s);c.beginPath();c.ellipse(0,0,34*s,22*s,0,0,TAU);c.fill();c.restore();};
/* ---------- туалет детской больницы: зеркало — Макс-клоун, за ним Лёша ---------- */
F6.wc=(c,lt,dur,t,o)=>{const fl=(Math.sin(t*37)>.92&&lt<.5)?.82:1;
  c.fillStyle=LG(c,0,0,0,H,[[0,'#b8cdc6'],[1,'#8ea49d']]);c.fillRect(0,0,W,H);
  c.strokeStyle='rgba(90,112,106,.55)';c.lineWidth=3;for(let x=0;x<W;x+=96){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}for(let y=0;y<H;y+=96){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}
  const mx=130,my=210,mw=820,mh=960;c.fillStyle='#5c6268';c.fillRect(mx-16,my-16,mw+32,mh+32);
  c.save();c.beginPath();c.rect(mx,my,mw,mh);c.clip();
  // в зеркале: кабинки, окно, свет
  c.fillStyle=LG(c,0,my,0,my+mh,[[0,'#a7bbb6'],[1,'#74888a']]);c.fillRect(mx,my,mw,mh);
  c.strokeStyle='rgba(80,100,98,.5)';c.lineWidth=2;for(let x=mx;x<mx+mw;x+=70){c.beginPath();c.moveTo(x,my);c.lineTo(x,my+mh);c.stroke();}
  c.fillStyle='#62707a';c.fillRect(mx+20,my+230,170,700);c.fillStyle='#56636c';c.fillRect(mx+200,my+230,8,700);
  c.fillStyle='rgba(240,250,255,.92)';c.fillRect(mx+560,my+120,200,420);lit(c,mx+660,my+330,520,'#f2fbff',.45);
  c.strokeStyle='#8a979c';c.lineWidth=6;c.strokeRect(mx+560,my+120,200,420);c.beginPath();c.moveTo(mx+660,my+120);c.lineTo(mx+660,my+540);c.stroke();
  // Лёша у окна (мелко): выходит из-за кабинки на «лысый»
  {const k=o.react?1:eo((lt-.5)/.45),x=L(mx+720,mx+640,k);c.save();c.globalAlpha=cl(k*1.6);person(c,MP.lesha,x,my+640,6.2,{dx:-.6,look:-.4,talk:0,smile:.3,open:.5,ty:26});c.restore();}
  // Макс-клоун: смотрит вниз, на «говорит» поднимает глаза
  {const up=o.react?eo(lt/.35):eo((lt-1.5)/.4);person(c,MP.maxClown,mx+330,my+700,15.5,{dx:.4,look:L(-.1,.25,up),open:L(.16,.34,up),tilt:L(.05,0,up),ty:30});}
  c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.moveTo(mx,my+300);c.lineTo(mx+300,my);c.lineTo(mx+420,my);c.lineTo(mx,my+420);c.fill();
  c.restore();
  // раковина и кран, капля
  c.fillStyle='#e9eef0';c.beginPath();c.moveTo(160,1260);c.lineTo(920,1260);c.quadraticCurveTo(900,1480,540,1500);c.quadraticCurveTo(180,1480,160,1260);c.fill();
  c.fillStyle='#c7d0d4';c.fillRect(160,1248,760,24);c.fillStyle='#9aa5aa';c.fillRect(510,1160,60,100);c.fillRect(470,1150,140,26);
  {const k=(t*1.6)%1;c.fillStyle='rgba(190,220,235,.9)';c.beginPath();c.ellipse(540,1290+k*150,6,10,0,0,TAU);c.fill();}
  c.fillStyle=`rgba(0,0,0,${1-fl})`;c.fillRect(0,0,W,H);};
/* ---------- клуб Миши: зал v14 (без кассы) и табло «до открытия — 30 дней» на слове «месяц» ---------- */
F6.club=(c,lt,dur,t)=>{FX16.noTill=1;try{c.save();m6s15(c,14,L(28.26,29.6,lt/dur));c.restore();}finally{FX16.noTill=0;}
  const k=cl((lt-.72)/.3);if(k<=0)return;const e=eo(k),b=1+.08*Math.sin(Math.min(1,k)*Math.PI);
  c.save();c.translate(540,780);c.scale(b,e*b);c.fillStyle='rgba(12,9,6,.92)';c.beginPath();c.roundRect(-300,-190,600,380,26);c.fill();
  c.strokeStyle='#d8b05a';c.lineWidth=5;c.stroke();c.strokeStyle='rgba(216,176,90,.35)';c.lineWidth=2;c.beginPath();c.moveTo(-270,8);c.lineTo(270,8);c.stroke();
  txt(c,'ДО ОТКРЫТИЯ',0,-130,{font:'800 44px Mont',fill:'#f3d9a0',ls:6});
  txt(c,'30',0,10,{font:'900 230px Mont',fill:'#ffd23f',shadow:'rgba(255,190,60,.6)',sb:40});
  txt(c,'ДНЕЙ',0,140,{font:'800 56px Mont',fill:'#fff3d0',ls:10});c.restore();};
/* ---------- финал: темнота, линия монитора, «продолжение следует» ---------- */
F6.end=(c,lt)=>{c.fillStyle='#000';c.fillRect(0,0,W,H);const y=900,beats=[.18,.98];
  c.save();c.strokeStyle='rgba(120,255,170,.9)';c.lineWidth=5;c.shadowColor='rgba(120,255,170,.8)';c.shadowBlur=18;c.beginPath();
  const head=cl(lt/1.5)*W;for(let x=0;x<=head;x+=6){let yy=y;for(const b of beats){const bx=b/1.5*W,d=x-bx;if(d>-60&&d<70)yy+=d<-20?(d+60)*.4:d<0?-(d+20)*5.5+16:d<30?-110+d*7.4:d<70?(70-d)*.9-10:0;}
    x?c.lineTo(x,yy):c.moveTo(x,yy);}c.stroke();
  c.fillStyle='rgba(200,255,220,.95)';c.beginPath();c.arc(head,y,7,0,TAU);c.fill();c.restore();
  const a=cl((lt-.55)/.5);txt(c,'ПРОДОЛЖЕНИЕ СЛЕДУЕТ',540,1120,{font:'800 44px Mont',fill:`rgba(240,240,240,${a})`,ls:10});};
/* ---------- купюра 100 $: как настоящая (Андрей на v16: «как из банка приколов») ---------- */
(typeof FX16!=='undefined')&&(FX16.bill=(c,x,y,s,ang,o={})=>{c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);const w=520,h=222;
  if(o.shadow){c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(10,h*.5+16,w*.5,22,0,0,TAU);c.fill();}
  c.beginPath();c.roundRect(-w/2,-h/2,w,h,6);c.fillStyle=LG(c,-w/2,-h/2,w/2,h/2,[[0,'#dfe4d3'],[.45,'#d0d9c5'],[1,'#c3ccb6']]);c.fill();
  c.save();c.clip();c.fillStyle='rgba(236,186,140,.28)';c.beginPath();c.ellipse(120,0,150,110,0,0,TAU);c.fill();c.fillStyle='rgba(150,190,220,.22)';c.beginPath();c.ellipse(-170,10,120,120,0,0,TAU);c.fill();
  c.strokeStyle='rgba(110,130,110,.35)';c.lineWidth=1;for(let i=0;i<26;i++){c.beginPath();for(let x=-w/2;x<=w/2;x+=8){const yy=-h/2+8+i*8+3*Math.sin(x*.05+i);x===-w/2?c.moveTo(x,yy):c.lineTo(x,yy);}c.stroke();}
  c.fillStyle='rgba(70,80,74,.75)';c.beginPath();c.ellipse(-60,-6,46,58,0,0,TAU);c.fill();c.fillStyle='rgba(205,210,196,.9)';c.beginPath();c.ellipse(-62,-26,24,22,0,0,TAU);c.fill();
  c.fillStyle='rgba(70,80,74,.8)';c.beginPath();c.moveTo(-104,52);c.quadraticCurveTo(-60,8,-16,52);c.lineTo(-16,90);c.lineTo(-104,90);c.fill();
  c.fillStyle='#4f7fd0';c.fillRect(34,-h/2,16,h);c.fillStyle='rgba(255,255,255,.6)';for(let yy=-h/2+8;yy<h/2;yy+=26){c.fillRect(37,yy,10,8);}
  c.fillStyle='#b07a3a';c.font='900 64px Mont';c.textAlign='right';c.textBaseline='alphabetic';c.fillText('100',w/2-16,h/2-14);
  c.fillStyle='#43554a';c.font='800 26px Mont';c.textAlign='left';c.fillText('100',-w/2+14,-h/2+34);c.font='700 13px Man';c.letterSpacing='2px';c.fillText('THE UNITED STATES OF AMERICA',-w/2+70,-h/2+24);c.letterSpacing='0px';
  c.font='italic 700 15px Man';c.fillText('ONE HUNDRED DOLLARS',60,h/2-18);
  if(o.crumple){c.fillStyle='rgba(255,255,255,.12)';c.beginPath();c.moveTo(-w/2,-20);c.lineTo(w/2,30);c.lineTo(w/2,50);c.lineTo(-w/2,0);c.fill();c.fillStyle='rgba(0,0,0,.08)';c.beginPath();c.moveTo(-80,-h/2);c.lineTo(-40,h/2);c.lineTo(-10,h/2);c.lineTo(-50,-h/2);c.fill();}
  c.restore();c.strokeStyle='rgba(80,96,84,.7)';c.lineWidth=2;c.beginPath();c.roundRect(-w/2,-h/2,w,h,6);c.stroke();c.restore();});
}
