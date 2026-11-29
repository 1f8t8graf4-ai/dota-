"use strict";
/* «Духless», глава 01 v3 (29.11, Андрей на v2: «картинки тупо статичные везде; добавь анимации в том старом стиле, просто наложив на наш»).
   Старый стиль — POV v7 (Duhless_POV3_v7): лучи прожекторов в дымке, боке, пылинки в свете, блики-вспышки линзы,
   предметы переднего плана проплывают мимо камеры, двойное моргание в начале, камера ездит сильнее.
   Всё это — слоем поверх v2 (ch01v2.js + ch01.js не меняются, только крючки C2H в v2 — в v2 они пустые).
   N=777 node render.mjs ch01v3 vip|flat out.mp4 */

/* ---------- камера сильнее: больше наезд, дрожь и толчок в долю ---------- */
Object.assign(C2CAM,{meet:[[0,540,960,1.04,-.006],[1,540,960,1.13,.006]],boss:[[0,540,960,1.03,0],[1,540,945,1.13,0]],
  misha:[[0,540,960,1.04,-.008],[1,540,960,1.15,.008]],vadim:[[0,540,960,1.04,.008],[1,540,960,1.15,-.008]],
  card:[[0,540,1010,1.08,.035],[1,560,990,1.2,-.025]],pay:[[0,520,1060,1.08,.035],[1,520,1010,1.24,-.015]]});
c2M=function(name,t,u){const [x,y,z,r]=c2key(C2CAM[name],u),h=c2hh(t,(C2HHA[name]??.8)*1.45),s=c2shake(t),bt=t%C2BT,bp=t>=0?Math.exp(-bt*12):0,zz=z*(1+.011*bp);
  return new DOMMatrix().translate(540+h[0]+s[0],960+h[1]+s[1]+3*bp).rotate((r+h[2]+s[2])*180/Math.PI).scale(zz,zz).translate(-x,-y);};

/* ---------- слои ---------- */
let C3B=null,C3F=null;
// маленький холст: что нарисовано в нём и растянуто ×4 — само мягкое, как в дымке
function c3small(){if(!C3B)C3B=mk(270,480);const x=C3B.getContext('2d');reset(x);x.clearRect(0,0,270,480);x.scale(.25,.25);return x;}
function c3put(c,a,op){c.save();c.globalCompositeOperation=op||'screen';c.globalAlpha=a??1;c.drawImage(C3B,0,0,270,480,-4,-4,W+8,H+8);c.restore();}
// лучи прожекторов: [x, y, угол, размах, скорость, фаза, ширина у пола, цвет, яркость]
function c3beams(c,t,L,a){const g=c3small();g.globalCompositeOperation='lighter';
  for(const [x,y,a0,amp,sp,ph,w,col,al] of L){const an=a0+amp*Math.sin(t*sp+ph),len=2800;g.save();g.translate(x,y);g.rotate(an);
    const gr=g.createLinearGradient(0,0,0,len);gr.addColorStop(0,rgba(col,al));gr.addColorStop(.5,rgba(col,al*.38));gr.addColorStop(1,rgba(col,0));
    g.fillStyle=gr;g.beginPath();g.moveTo(-w*.06,0);g.lineTo(w*.06,0);g.lineTo(w,len);g.lineTo(-w,len);g.closePath();g.fill();g.restore();
    g.fillStyle=RG(g,x,y,0,170,[[0,rgba(col,Math.min(1,al*1.6))],[1,rgba(col,0)]]);g.fillRect(x-170,y-170,340,340);}
  c3put(c,a);}
// свет из окна: широкие полосы веером от источника
function c3rays(c,t,o){const g=c3small(),r=rng(o.seed||3);g.globalCompositeOperation='lighter';
  for(let i=0;i<o.n;i++){const an=o.ang+(r()-.5)*o.spread+.035*Math.sin(t*(.25+r()*.35)+i),w=o.w0+r()*o.w1,al=o.a*(.45+.55*Math.max(0,Math.sin(t*(.35+r()*.5)+i*2.1)));
    g.save();g.translate(o.x+(r()-.5)*o.xs,o.y);g.rotate(an);const gr=g.createLinearGradient(0,0,0,o.len);gr.addColorStop(0,rgba(o.col,al));gr.addColorStop(1,rgba(o.col,0));
    g.fillStyle=gr;g.beginPath();g.moveTo(-w*.3,0);g.lineTo(w*.3,0);g.lineTo(w*.6,o.len);g.lineTo(-w*.6,o.len);g.closePath();g.fill();g.restore();}
  c3put(c,1);}
// боке: мягкие круги со светлой кромкой, плывут и дышат
function c3bokeh(c,t,o){const r=rng(o.seed||7);c.save();c.globalCompositeOperation='screen';
  for(let i=0;i<o.n;i++){const R=o.r0+r()*(o.r1-o.r0),col=o.cols[(r()*o.cols.length)|0],sp=.2+r()*.6,ph=r()*TAU,x0=(o.x0??0)+r()*(o.w??W),y0=(o.y0??0)+r()*(o.h??H);
    const x=x0+Math.sin(t*sp*.7+ph)*(o.dx??40)+(o.vx??0)*t,y=y0+Math.cos(t*sp*.5+ph)*(o.dy??30)+(o.vy??0)*t,a=o.a*(.45+.55*Math.sin(t*sp*1.7+ph*3)**2);
    const span=W+2*R,xx=(((x+R)%span)+span)%span-R;
    c.fillStyle=RG(c,xx,y,R*.5,R,[[0,rgba(col,a*.8)],[.86,rgba(col,a)],[1,rgba(col,0)]]);c.beginPath();c.arc(xx,y,R,0,TAU);c.fill();}
  c.restore();}
// пылинки в свете; clip — где свет
function c3dust(c,t,o){const r=rng(o.seed||11);c.save();if(o.clip){o.clip(c);c.clip();}c.globalCompositeOperation='screen';
  for(let i=0;i<o.n;i++){const x0=(o.x0??0)+r()*(o.w??W),y0=(o.y0??0)+r()*(o.h??H),sp=.15+r()*.5,ph=r()*TAU,s=(o.s0??1.2)+r()*(o.s1??3);
    const x=x0+Math.sin(t*sp+ph)*36+t*(o.vx??5),y=y0-t*(o.vy??12)*sp+Math.cos(t*sp*1.3+ph)*18,a=o.a*(.25+.75*Math.max(0,Math.sin(t*1.9*sp+ph*2)));
    const xx=(o.x0??0)+((((x-(o.x0??0))%(o.w??W))+(o.w??W))%(o.w??W)),yy=(o.y0??0)+((((y-(o.y0??0))%(o.h??H))+(o.h??H))%(o.h??H));
    c.fillStyle=rgba(o.col||'#fff2dc',a);c.beginPath();c.arc(xx,yy,s,0,TAU);c.fill();}
  c.restore();}
// блик линзы: ореол, длинная горизонтальная полоса, «призраки» к центру кадра
function c3flare(c,x,y,s,col,a){if(a<=.01)return;c.save();c.globalCompositeOperation='screen';
  c.fillStyle=RG(c,x,y,0,190*s,[[0,rgba('#ffffff',.85*a)],[.12,rgba(col,.55*a)],[1,rgba(col,0)]]);c.fillRect(x-190*s,y-190*s,380*s,380*s);
  c.save();c.translate(x,y);c.scale(1,.028);c.fillStyle=RG(c,0,0,0,1000*s,[[0,rgba(col,.5*a)],[.4,rgba(col,.14*a)],[1,rgba(col,0)]]);c.fillRect(-1000*s,-1000*s,2000*s,2000*s);c.restore();
  const dx=540-x,dy=960-y;[[.45,44,.1],[.8,20,.16],[1.25,80,.06],[1.6,34,.09]].forEach(([k,R,al])=>{const gx=x+dx*k,gy=y+dy*k;c.fillStyle=RG(c,gx,gy,R*s*.3,R*s,[[0,rgba(col,al*a*.5)],[.85,rgba(col,al*a)],[1,rgba(col,0)]]);c.beginPath();c.arc(gx,gy,R*s,0,TAU);c.fill();});
  c.restore();}
// передний план: рисуем мелко и растягиваем — получается не в фокусе
function c3fg(c,draw,a){if(!C3F)C3F=mk(90,160);const g=C3F.getContext('2d');reset(g);g.clearRect(0,0,90,160);g.scale(1/12,1/12);draw(g);c.save();c.globalAlpha=a??1;c.drawImage(C3F,0,0,90,160,-12,-12,W+24,H+24);c.restore();}
function c3glass(g,x,y,s,liq){g.save();g.translate(x,y);g.scale(s,s);   // стакан: x,y — низ по центру
  g.fillStyle='rgba(190,215,235,.28)';g.beginPath();g.moveTo(-95,-330);g.lineTo(95,-330);g.lineTo(80,0);g.lineTo(-80,0);g.closePath();g.fill();
  g.fillStyle=liq||'rgba(150,190,220,.35)';g.beginPath();g.moveTo(-90,-200);g.lineTo(90,-200);g.lineTo(80,0);g.lineTo(-80,0);g.closePath();g.fill();
  g.fillStyle='rgba(255,255,255,.75)';g.fillRect(-70,-320,18,300);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(50,-300,10,260);
  g.strokeStyle='rgba(235,245,255,.7)';g.lineWidth=10;g.beginPath();g.ellipse(0,-330,95,22,0,0,TAU);g.stroke();g.restore();}
function c3bottle(g,x,y,s,col,lab){g.save();g.translate(x,y);g.scale(s,s);   // бутылка: x,y — низ
  g.fillStyle=col;g.beginPath();g.moveTo(-110,0);g.lineTo(-110,-520);g.quadraticCurveTo(-110,-640,-40,-700);g.lineTo(-40,-900);g.lineTo(40,-900);g.lineTo(40,-700);g.quadraticCurveTo(110,-640,110,-520);g.lineTo(110,0);g.closePath();g.fill();
  if(lab){g.fillStyle=lab;g.fillRect(-110,-380,220,190);}g.fillStyle='#c9a24a';g.fillRect(-44,-900,88,90);
  g.fillStyle='rgba(255,255,255,.55)';g.fillRect(-80,-640,22,600);g.fillStyle='rgba(255,255,255,.25)';g.fillRect(60,-560,12,500);g.restore();}
// веки: двойное моргание, как в v7
function c3lids(c,op){if(op>=1)return;const hcl=H/2*(1-op);c.fillStyle='#05070b';c.beginPath();c.moveTo(-60,-60);c.lineTo(W+60,-60);c.lineTo(W+60,hcl);c.quadraticCurveTo(W/2,hcl+90*(1-op),-60,hcl);c.fill();
  c.beginPath();c.moveTo(-60,H+60);c.lineTo(W+60,H+60);c.lineTo(W+60,H-hcl);c.quadraticCurveTo(W/2,H-hcl-90*(1-op),-60,H-hcl);c.fill();}
const c3eyes=t=>c1out(c1cl((t-.9)/.6))*(1-c2k(t,[[1.52,0],[1.62,1],[1.7,1],[1.92,0]]));
const c3bx=t=>t<15?lp(-40,230,c1io(c1cl((t-10.4)/3.6))):lp(1130,900,c1io(c1cl((t-16.8)/2.6)));   // бутылка переднего плана: свой проход в каждом кадре
const c3beat=t=>t>=0?Math.exp(-(t%C2BT)*7):0;
const C3CLUB=[[-160,-260,.62,.26,.7,0,340,'#ff3fa4',.55],[-60,-300,.35,.22,.95,1.7,280,'#8f6bff',.5],[1240,-260,-.62,.26,.75,2.4,340,'#3f9bff',.55],[1120,-300,-.32,.24,.9,4,280,'#ff3fa4',.45],[540,-360,0,.4,.55,.9,260,'#c47bff',.38]];

/* ---------- 1. переговорная: солнце бьёт через стекло — полосы света, пыль, блик на стекле, стакан воды проплывает ---------- */
C2H.meetBg=(c,t,cam,wall)=>{c.save();PP(c,wall);c.clip();const r=rng(5);c.globalCompositeOperation='screen';
  for(let i=0;i<34;i++){const x=r()*W,y=120+r()*620,a=Math.max(0,Math.sin(t*(1.2+r()*2.4)+r()*TAU))**6*.9,s=6+r()*10;if(a<.03)continue;
    c.fillStyle=rgba('#fffbe8',a);c.beginPath();c.moveTo(x,y-s);c.lineTo(x+s*.18,y);c.lineTo(x,y+s);c.lineTo(x-s*.18,y);c.closePath();c.fill();c.beginPath();c.moveTo(x-s,y);c.lineTo(x,y+s*.18);c.lineTo(x+s,y);c.lineTo(x,y-s*.18);c.closePath();c.fill();}
  c.restore();};
C2H.meetFg=(c,t,cam)=>{const e=c3eyes(t);if(e<=0)return;
  c3rays(c,t,{x:760,y:-260,ang:.42,spread:.55,n:7,xs:500,w0:120,w1:260,len:2600,col:'#fff1d6',a:.17*e,seed:5});
  c3dust(c,t,{n:110,a:.75*e,y0:200,h:1500,seed:12,s0:1.6,s1:3.6});
  const fx=870+40*Math.sin(t*.6);c3flare(c,fx,300,1,'#ffd9a8',(.5+.25*Math.sin(t*2.3))*e);
  c3bokeh(c,t,{n:7,r0:30,r1:80,cols:['#ffffff','#d6e8ff'],a:.07*e,y0:80,h:700,seed:21});
  c3fg(c,g=>c3glass(g,lp(1080,900,c1io(t/4.8)),2010,1.35,'rgba(160,200,230,.35)'),.8*e);};

/* ---------- 2. шеф: город за окном мигает, летит самолёт; лампа бликует, пыль в её свете ---------- */
C2H.bossBg=(c,t,cam,wq)=>{c.save();PP(c,wq);c.clip();c.globalCompositeOperation='screen';const r=rng(17);
  for(let i=0;i<120;i++){const x=r()*W,y=r()*H*.6,on=Math.sin(t*(.6+r()*1.8)+r()*TAU)>.2;if(!on)continue;const a=.35+.5*r();c.fillStyle=rgba(r()>.5?'#ffd08a':'#fff0c8',a);c.fillRect(x,y,3,3);}
  c3bokeh(c,t,{n:9,r0:16,r1:46,cols:['#ffb060','#ffe0a0','#ff8a50'],a:.16,x0:200,w:700,y0:120,h:500,seed:31,dx:25,dy:12});
  const px=lp(980,80,c1cl((t-4.8)/3.8)),py=230+40*Math.sin(t*.3),bl=Math.sin(t*9)>.6;c.fillStyle=bl?'#ff4040':'rgba(255,80,80,.35)';c.beginPath();c.arc(px,py,5,0,TAU);c.fill();
  if(Math.sin(t*9+2)>.8){c.fillStyle='#ffffff';c.beginPath();c.arc(px+14,py,4,0,TAU);c.fill();}c.restore();};
C2H.bossFg=(c,t,cam)=>{const b=cam.P(-40,-76-30+6,120),fl=1+.08*Math.sin(t*23)*Math.sin(t*7.3);
  c3flare(c,b[0],b[1],.9,'#ffc070',.55*fl);
  c3dust(c,t,{n:70,a:.6,seed:41,clip:cc=>{cc.beginPath();cc.arc(b[0],b[1]+260,520,0,TAU);}});
  c3rays(c,t,{x:b[0],y:b[1],ang:-.25,spread:1.1,n:5,xs:40,w0:60,w1:140,len:1400,col:'#ffcf8a',a:.08,seed:43});};

/* ---------- 3. договор: тёплый свет лампы полосами, пыль, блик на кончике ручки ---------- */
function c3docFx(c,t,st){c3rays(c,t,{x:-160,y:-200,ang:-.75,spread:.4,n:6,xs:300,w0:140,w1:240,len:2800,col:'#ffd7a0',a:.09,seed:st});
  c3dust(c,t,{n:80,a:.5,seed:st+1,col:'#ffe8c8'});c3bokeh(c,t,{n:6,r0:40,r1:110,cols:['#ffcf90','#ffe6c0'],a:.07,seed:st+2});}

/* ---------- 4/6. вип: прожекторы клуба через стекло по стене, боке, бутылка на переднем плане, вспышки в долю ---------- */
C2H.vipBg=(c,t,cam,LPp)=>{const bp=c3beat(t);c3beams(c,t,C3CLUB,.85+.3*bp);
  c3bokeh(c,t,{n:10,r0:18,r1:60,cols:['#ff4fb0','#5f8fff','#c07bff','#ffffff'],a:.14,y0:0,h:1100,seed:51,dx:60,dy:30});};
C2H.vipFg=(c,t,cam,LPp,MI,VA)=>{const bp=c3beat(t);
  c3flare(c,LPp[0],LPp[1],1.1,'#cfe4ff',.4+.15*Math.sin(t*1.7));
  c3bokeh(c,t,{n:9,r0:50,r1:130,cols:['#ff4fb0','#5f8fff','#ffffff'],a:.07,seed:57,dx:90,dy:40,vx:-14});
  c3fg(c,g=>c3bottle(g,c3bx(t),2200,1.05,'#0d2a1c','#c9b27a'),.8);
  if(t>=0&&Math.floor(t/C2BT)%2===0){c.save();c.fillStyle=`rgba(255,235,250,${.06*bp})`;c.fillRect(-W,-H,3*W,3*H);c.restore();}};

/* ---------- 2D-кадры: слой поверх ---------- */
const C3OV={
  doc:(c,t)=>c3docFx(c,t,61),doc2:(c,t)=>c3docFx(c,t,71),
  till:(c,t)=>{const sw=540+90*Math.sin((t-14)*1.7);c3dust(c,t,{n:90,a:.55,seed:81,col:'#dce8ff',clip:cc=>{cc.beginPath();cc.arc(sw,980,860,0,TAU);}});
    c3rays(c,t,{x:sw,y:-300,ang:0,spread:.5,n:4,xs:80,w0:180,w1:220,len:2600,col:'#cfe0ff',a:.07,seed:83});
    const fl=Math.sin(t*37)*Math.sin(t*11.3)>.82?.18:0;if(fl){c.save();c.fillStyle=`rgba(0,0,0,${fl})`;c.fillRect(-W,-H,3*W,3*H);c.restore();}},
  transfer:(c,t)=>{c3beams(c,t,C3CLUB,.45);c3bokeh(c,t,{n:11,r0:28,r1:90,cols:['#ff4fb0','#5f8fff','#ffffff'],a:.11,seed:91,dx:70,vx:-10});
    c3fg(c,g=>c3glass(g,lp(1090,960,c1cl((t-19.4)/2.2)),2060,1.3,'rgba(150,90,30,.55)'),.8);},
  pay:(c,t)=>{c3bokeh(c,t,{n:12,r0:28,r1:90,cols:['#ff4fb0','#5f8fff','#ffd28a'],a:.11,seed:95,dx:70,vx:-12});
    const k=c1cl((t-24)/1.9),x=lp(-300,1400,k);c.save();c.globalCompositeOperation='screen';c.translate(x,960);c.rotate(.5);c.fillStyle=LG(c,-160,0,160,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.12)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-160,-1600,320,3200);c.restore();},
  card:(c,t)=>{c3bokeh(c,t,{n:14,r0:20,r1:70,cols:['#ff4fb0','#ffb060','#ffffff'],a:.13,y0:120,h:1000,seed:99,dx:50});
    c3beams(c,t,[[200,-200,.25,.18,.7,0,380,'#ff3fa4',.22],[880,-200,-.25,.18,.65,2,380,'#7f5bff',.2]],.8);
    if(t>=21.98){const d=t-21.98;c3flare(c,540,960,1.2,'#7dffb0',.8*Math.exp(-d*3));}}};
for(const k of Object.keys(C3OV)){for(const SC of [C2A,C2F]){const f=SC[k];if(!f)continue;SC[k]=(c,t,u)=>{f(c,t,u);C3OV[k](c,t);};}}

/* ---------- плоский стиль: те же слои поверх (без 3D-камеры — места на глаз) ---------- */
{const m=C2F.meet;C2F.meet=(c,t,u)=>{m(c,t,u);const e=c3eyes(t);if(e>0){c3rays(c,t,{x:760,y:-260,ang:.42,spread:.55,n:7,xs:500,w0:120,w1:260,len:2600,col:'#fff1d6',a:.11*e,seed:5});
    c3dust(c,t,{n:90,a:.55*e,y0:200,h:1500,seed:12});c3flare(c,870+40*Math.sin(t*.6),300,1,'#ffd9a8',(.5+.25*Math.sin(t*2.3))*e);
    c3fg(c,g=>c3glass(g,lp(1080,900,c1io(t/4.8)),2010,1.35),.8*e);}if(t>1.45&&t<2)c3lids(c,c3eyes(t));};}
{const b=C2F.boss;C2F.boss=(c,t,u)=>{b(c,t,u);const px=lp(-36,30,c1io(u));c3flare(c,171+px,1000,.9,'#ffc070',.5);
    c3dust(c,t,{n:70,a:.6,seed:41,clip:cc=>{cc.beginPath();cc.arc(171+px,1250,520,0,TAU);}});};}
C2H.fvipBg=(c,t)=>{c3beams(c,t,C3CLUB,.85+.3*c3beat(t));c3bokeh(c,t,{n:10,r0:18,r1:60,cols:['#ff4fb0','#5f8fff','#c07bff','#ffffff'],a:.14,y0:0,h:1100,seed:51,dx:60,dy:30});};
for(const k of ['misha','vadim']){const f=C2F[k];C2F[k]=(c,t,u)=>{f(c,t,u);c3bokeh(c,t,{n:9,r0:50,r1:130,cols:['#ff4fb0','#5f8fff','#ffffff'],a:.07,seed:57,dx:90,dy:40,vx:-14});
  c3fg(c,g=>c3bottle(g,c3bx(t),2200,1.05,'#0d2a1c','#c9b27a'),.8);};}

/* ---------- второе моргание (вип): веки поверх переговорной ---------- */
{const m=C2A.meet;C2A.meet=(c,t,u)=>{m(c,t,u);const e=c3eyes(t);if(t>1.45&&t<2)c3lids(c,e);};}
