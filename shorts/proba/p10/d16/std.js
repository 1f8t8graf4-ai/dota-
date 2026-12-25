"use strict";
/* «Духless» — стандарт v17, тестовый кусок 16,4–27,4 с (08.12; Андрей: «го», хваты — да, шеф анфас — тест).
   Сведено с Gemini: полный рост сбоку — только в 2–3 сценах действия; диалоги — восьмёркой, через силуэт слушателя и предметы;
   светлые сцены — на тёмную основу и свет от ламп (как коридор К58), цветная кромка вместо белой; камера идёт за пером и маркером;
   резкий поворот камеры со смазом, шторка из центра, перевод фокуса.
   К9  анкета на тёмном столе под лампой, камера за кончиком маркера: обводит «29» → подчёркивает «€ 100 000» → отъезд.
   К10 шеф анфас (портрет Gemini → контуры, people12/trace_front.py → d16/shef_front.js): смотрит тебе в глаза, моргает,
       взгляд вниз на договор и снова на тебя; лампа слева, тень справа, кромка от окна.  &k10=prof — шеф профилем через силуэт Макса.
   К11 календарь на тёмной стене под лампой.  К13 договор на тёмном столе, камера за пером подписи, веки закрываются.
   К15 Миша профилем, в руке стакан (хват), спереди тёмный силуэт Макса — зеркально К10, «восьмёрка».
   Старые кадры — QX='&std0=1'. Лаборатория анфаса: QX='&std=front' (моргание, брови, рот «Вы уволены, Макс»). */
{const Q=new URLSearchParams(location.search);
const STD={};window.STD=STD;
const clr=x=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.clearRect(0,0,W,H);};
const sm=x=>x*x*(3-2*x),cl1=x=>x<0?0:x>1?1:x,bump=(u,a,b,r=.08)=>sm(cl1((u-a)/r))*(1-sm(cl1((u-b)/r)));

/* ---------- портрет анфас: контуры + движение кусками картинки ---------- */
function fPaths(F){if(F._p)return F._p;F._p=F.L.map(([col,ps])=>{const p=new Path2D();for(const a of ps){p.moveTo(a[0],a[1]);for(let i=2;i<a.length;i+=2)p.lineTo(a[i],a[i+1]);p.closePath();}return[col,p];});return F._p;}
let FB=null,FB0=null,FBM=null;
// o: blink 0..1 (у обоих глаз), lids 0..1 (веки опущены — смотрит вниз), brow — подъём бровей (+ вверх, − хмурится), frown — внутренние концы вниз (рад),
//    mouth 0..1 — рот открыт, light — {x} сторона лампы (−1 слева), rimR/rimL — цвет кромки, shade — сила тени
STD.front=(c,F,M,o={})=>{if(!FB){FB=mk(W,H);FB0=mk(W,H);FBM=mk(W,H);}
  const f=FB.getContext('2d'),f0=FB0.getContext('2d'),fm=FBM.getContext('2d'),X=F.X,Mi=M.inverse();
  clr(f);f.setTransform(M);for(const[col,p]of fPaths(F)){f.fillStyle=col;f.fill(p,'evenodd');}
  const snap=()=>{clr(f0);f0.drawImage(FB,0,0);};
  const patch=(cx,cy,rx,ry,T,core,top)=>{snap();clr(fm);fm.save();fm.setTransform(M.multiply(T));fm.beginPath();fm.rect(cx-rx,cy-ry,2*rx,2*ry);fm.clip();
    fm.setTransform(M.multiply(T).multiply(Mi));fm.drawImage(FB0,0,0);fm.globalCompositeOperation='destination-in';fm.setTransform(M.multiply(T));fm.translate(cx,cy);fm.scale(rx,ry);
    const g=fm.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,'#000');g.addColorStop(core,'#000');g.addColorStop(1,'rgba(0,0,0,0)');fm.fillStyle=g;fm.fillRect(-1,-1,2,2);fm.restore();
    if(top!=null){fm.save();fm.setTransform(M.multiply(T));fm.globalCompositeOperation='destination-out';fm.fillRect(cx-rx-5,cy-ry-5,2*rx+10,top-(cy-ry-5));fm.restore();}
    f.setTransform(1,0,0,1,0,0);f.drawImage(FBM,0,0);};
  // брови: подъём и хмурость — поворот вокруг внешнего конца
  const bu=o.brow||0,fr=o.frown||0;if(bu||fr)X.brows.forEach(([cx,cy,rx,ry],i)=>{const px=i?cx+rx*.9:cx-rx*.9,s=i?-1:1;
    patch(cx,cy,rx+26,ry+24,new DOMMatrix().translate(0,-bu*9).translate(px,cy).rotate(s*fr*57.3).translate(-px,-cy),.55);});
  // рот: щель между губами, нижняя губа и подбородок опускаются (верх куска — по линии губ, жёстко)
  const mo=o.mouth||0;if(mo>.02){const[mx,my,hw]=X.mouth,d=15*mo;f.save();f.setTransform(M);f.beginPath();f.moveTo(mx-hw*.86,my+1);f.quadraticCurveTo(mx,my-3,mx+hw*.86,my+1);
      f.quadraticCurveTo(mx,my+d*1.25+2,mx-hw*.86,my+1);f.closePath();f.fillStyle='#3a1515';f.fill();f.clip();
      if(d>5){f.fillStyle='#e9e1d7';f.fillRect(mx-hw*.5,my-4,hw,Math.min(6,d*.32)+4);}f.restore();
    patch(mx,my+70,190,125,new DOMMatrix().translate(0,d),.62,my);}
  // веки: опущены (смотрит вниз) и моргание
  X.eyes.forEach(([cx,cy,rx,ry])=>{const b=Math.max(o.blink||0,(o.lids||0)*.42);if(b<.04)return;f.save();f.setTransform(M);f.beginPath();f.ellipse(cx,cy,rx*1.08,ry*1.45,0,0,TAU);f.clip();
    const y0=cy-ry*1.5,ly=lp(cy-ry*.95,cy+ry*.95,b);f.fillStyle=X.lid;f.fillRect(cx-rx*1.2,y0,rx*2.4,ly-y0);
    f.fillStyle='rgba(190,130,102,.55)';f.fillRect(cx-rx*1.2,ly-ry*.7,rx*2.4,ry*.25);
    f.strokeStyle=X.lash;f.lineWidth=3.6;f.lineCap='round';f.beginPath();f.moveTo(cx-rx*1.02,ly-ry*.35*(1-b));f.quadraticCurveTo(cx,ly+ry*.3*b,cx+rx*1.02,ly-ry*.35*(1-b));f.stroke();f.restore();});
  // свет: тень на дальней от лампы стороне — одним плоским пятном
  if(o.shade!==0){const sd=o.light||-1,a=o.shade??.3;f.save();f.setTransform(M);f.globalCompositeOperation='source-atop';f.fillStyle=`rgba(12,16,34,${a})`;f.beginPath();
    const P=sd<0?[[548,170],[760,150],[800,1200],[560,1200],[592,860],[640,700],[618,520],[560,330]]:[[352,170],[140,150],[100,1200],[340,1200],[308,860],[260,700],[282,520],[340,330]];
    f.moveTo(P[0][0],P[0][1]);for(const p of P.slice(1))f.lineTo(p[0],p[1]);f.closePath();f.fill();f.restore();}
  c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(FB,0,0);
  // кромка: с одной стороны холодная от окна, с другой — тёплая от лампы
  const rim=(dx,col,a)=>{clr(fm);fm.drawImage(FB,0,0);fm.globalCompositeOperation='destination-out';fm.drawImage(FB,dx,0);fm.drawImage(FB,dx*.6,dx>0?3:-3);
    fm.globalCompositeOperation='source-in';fm.fillStyle=col;fm.fillRect(0,0,W,H);c.globalCompositeOperation='lighter';c.globalAlpha=a;c.drawImage(FBM,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';};
  if(o.rimR)rim(-(o.rimW||6),o.rimR,o.rimRA??.75);if(o.rimL)rim(o.rimW||6,o.rimL,o.rimLA??.45);
  c.restore();};
STD.fM=(x,y,s,rot=0)=>new DOMMatrix().translate(x,y).rotate(rot).scale(s).translate(-450,-600);

/* ---------- общий свет: лампа (тёмная основа + пятно света) ---------- */
STD.lamp=(c,x,y,r,o={})=>{c.save();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='multiply';
  c.fillStyle=rg(c,x,y,0,x,y,r,[[0,o.c0||'#fff4e4'],[o.k||.42,o.c1||'#d9c0a0'],[1,o.c2||'#10141c']]);c.fillRect(0,0,W,H);
  c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,y,0,x,y,r*.75,[[0,o.glow||'rgba(255,196,128,.14)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};
// размытые огни города за окном (буфер один раз)
let BOK=null;STD.bokeh=(c,x,y,w,h,a=1)=>{if(!BOK){BOK=mk(540,960);const b=BOK.getContext('2d'),r=rng(41);b.fillStyle='#0a1220';b.fillRect(0,0,540,960);
    for(let i=0;i<120;i++){const px=r()*540,py=200+r()*760*r(),s=2+r()*9,warm=r()<.55;b.fillStyle=warm?`rgba(255,${170+r()*60|0},${90+r()*60|0},${.25+r()*.5})`:`rgba(${120+r()*60|0},${170+r()*50|0},255,${.2+r()*.45})`;b.beginPath();b.arc(px,py,s,0,TAU);b.fill();}
    const t=mk(540,960),tx=t.getContext('2d');tx.filter='blur(7px)';tx.drawImage(BOK,0,0);BOK=t;}
  c.save();c.globalAlpha=a;c.drawImage(BOK,x,y,w,h);c.restore();};

/* ---------- К10 · шеф анфас ---------- */
const F10=()=>window.SHEF_F;
STD.office=(c,tp,o={})=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#0d1118'],[1,'#07090d']]);c.fillRect(0,0,W,H);
  // окно справа: ночной город размыт; рама и жалюзи тенью
  STD.bokeh(c,560,120,620,1300,.9);c.fillStyle='rgba(6,8,12,.85)';for(const x of [560,760,960])c.fillRect(x,120,22,1300);c.fillRect(560,110,620,26);
  c.fillStyle=lg(c,560,0,1080,0,[[0,'rgba(7,9,13,.9)'],[.25,'rgba(7,9,13,0)']]);c.fillRect(560,110,520,1320);
  // шкаф слева: корешки папок в темноте, тёплый край от лампы
  const r=rng(5);for(let i=0;i<4;i++){const y=220+i*300;c.fillStyle='#120e0b';c.fillRect(-20,y,500,16);for(let x=10;x<470;){const w=26+r()*30,h=150+r()*90;c.fillStyle=`hsl(${20+r()*20},${18+r()*14}%,${7+r()*6}%)`;c.fillRect(x,y-h,w,h);x+=w+3;}}
  c.fillStyle=lg(c,0,0,520,0,[[0,'rgba(6,8,12,.2)'],[1,'rgba(6,8,12,.75)']]);c.fillRect(0,0,560,1500);};
STD.desk=(c,y0,o={})=>{c.fillStyle=lg(c,0,y0,0,H,[[0,'#2b1c12'],[1,'#120b07']]);c.fillRect(0,y0,W,H-y0);c.fillStyle='rgba(255,210,150,.16)';c.fillRect(0,y0,W,5);
  const r=rng(9);c.strokeStyle='rgba(10,6,3,.35)';c.lineWidth=2;for(let i=0;i<14;i++){const y=y0+20+r()*(H-y0);c.beginPath();c.moveTo(0,y);c.bezierCurveTo(300,y+r()*14-7,700,y+r()*14-7,W,y+r()*10-5);c.stroke();}};
STD.bankLamp=(c,x,y,s,glow=1)=>{c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle='#8a6a2e';c.fillRect(-8,-150,16,150);c.beginPath();c.ellipse(0,0,95,22,0,0,TAU);c.fill();c.fillStyle='#b8913f';c.fillRect(-8,-150,5,150);
  c.fillStyle='#0f3b25';c.beginPath();c.moveTo(-170,-150);c.quadraticCurveTo(-150,-235,0,-238);c.quadraticCurveTo(150,-235,170,-150);c.closePath();c.fill();
  c.fillStyle='#1d6b45';c.beginPath();c.moveTo(-150,-160);c.quadraticCurveTo(-120,-220,0,-224);c.quadraticCurveTo(-90,-205,-112,-160);c.closePath();c.fill();
  c.fillStyle=`rgba(255,226,160,${.95*glow})`;c.beginPath();c.ellipse(0,-150,166,14,0,0,TAU);c.fill();c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,y-150*s,0,x,y-150*s,520*s,[[0,`rgba(255,200,120,${.45*glow})`],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};
STD.paperTop=(c,x,y,w,h,rot,o={})=>{c.save();c.translate(x,y);c.rotate(rot);c.fillStyle='rgba(0,0,0,.45)';c.fillRect(-w/2+10,-h/2+14,w,h);c.fillStyle='#ece6da';c.fillRect(-w/2,-h/2,w,h);
  c.fillStyle='#1f4fa6';c.fillRect(-w/2+30,-h/2+30,w*.3,10);c.fillStyle='rgba(40,46,60,.45)';for(let i=0;i<7;i++)c.fillRect(-w/2+30,-h/2+70+i*28,w*(i%3?.75:.55),6);c.restore();};
DV.sy=DV.sy||{};
const sc10front=(c,u,S,tp)=>{const F=F10();STD.office(c,tp);
  // шеф: голова и плечи по центру, за столом; лёгкий наезд, кивок вниз к договору на «подпись»
  const z=lp(1,1.06,c1io(cl1(u/1.2))),look=bump(u,.5,.92,.1),nod=look*2.2+.5*Math.sin(tp*1.3);
  const M=STD.fM(540,890+look*14,1.2*z,nod*.35).translate(0,0);
  STD.front(c,F,M,{blink:Math.max(bump(u,.28,.4,.05),0),lids:look,brow:-.35*look+.25*bump(u,1.0,1.4,.1),frown:.05,light:-1,shade:.32,rimR:'#7fa6ff',rimRA:.45,rimL:'#ff9a3c',rimLA:.16,rimW:4});
  // стол, на нём договор и ручка; лампа слева — даёт свет на лицо слева
  STD.desk(c,1560);STD.paperTop(c,620,1760,560,300,-.06);c.save();c.translate(760,1700);c.rotate(-.5);c.fillStyle='#16171c';c.fillRect(-150,-7,300,14);c.fillStyle='#c9a95a';c.fillRect(-150,-7,40,14);c.restore();
  STD.lamp(c,240,1100,1300,{c0:'#fff0dc',c1:'#c8ae92',c2:'#151a24',k:.38});
  STD.bankLamp(c,90,1700,1.0);};
const sc10prof=(c,u,S,tp)=>{STD.office(c,tp);STD.desk(c,1480);
  // шеф профилем (смотрит влево — на Макса), протягивает ручку; Макс — тёмный силуэт слева спереди, фокус с него на шефа
  const P=PP16.stand2('boss',tp,{s:{tl:10,look:2}});P.an={a1:72+4*Math.sin(tp*2),e:16,k:0,grip:'pen',dev:4};P.af={a1:30,e:70,k:.6,dir:200};
  const rk=c1io(cl1(u/.35));K16.blur(c,g=>PP16.fig(g,'boss',P,{x:700,y:3150,h:2700,bx:980,t:tp,rim:'#9fc0ff',rimU:[1,-.2],rimW:5,tint:['#1a2230',.12]}),lp(10,0,rk),1);
  STD.paperTop(c,560,1600,420,200,.05);STD.lamp(c,980,1200,1200,{c2:'#141922'});STD.bankLamp(c,960,1520,1.0);
  const PM=PP16.stand2('max',tp);K16.blur(c,g=>PP16.fig(g,'max',PM,{x:-30,y:6200,h:5200,flip:1,sil:'#06080c',rim:'#ffcf8a',rimU:[1,-.4],rimW:8}),lp(0,12,rk),1);};
if(!Q.get('std0')){DV.sc[10]=(c,u,S,tp)=>(Q.get('k10')==='prof'?sc10prof:sc10front)(c,u,S,tp);
DV.post[10]={bloom:.3,vig:.66};DV.sy[10]=1500;}

/* ---------- документы на тёмном столе: камера за кончиком пера ---------- */
let DESK=null;const deskTex=()=>{if(DESK)return DESK;DESK=mk(1400,1600);const x=DESK.getContext('2d'),r=rng(17);x.fillStyle='#2a1b11';x.fillRect(0,0,1400,1600);
  for(let i=0;i<70;i++){const y=r()*1600;x.strokeStyle=`rgba(${r()<.5?'12,7,3':'70,46,26'},${.12+r()*.2})`;x.lineWidth=1+r()*3;x.beginPath();x.moveTo(0,y);
    for(let px=0;px<=1400;px+=100)x.lineTo(px,y+9*Math.sin(px*.004+i)+r()*3);x.stroke();}return DESK;};
// перо (маркер / ручка) сверху: кончик в (0,0) в координатах бумаги, тело уходит вправо-вверх; h — насколько поднято
STD.pen=(g,x,y,h,o={})=>{const L=o.L||520,Wd=o.w||32,a=o.a??-.95,s=1+.1*h;g.save();g.translate(x+(26+60*h),y+(30+70*h));g.rotate(a);g.scale(s,s);
  g.fillStyle=`rgba(0,0,0,${.38-.18*h})`;g.fillRect(14,-Wd/2,L,Wd);g.restore();
  g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle=o.tip||'#2a1414';g.beginPath();g.moveTo(0,0);g.lineTo(28,-8);g.lineTo(28,8);g.closePath();g.fill();
  g.fillStyle=o.ring||'#c9ccd2';g.fillRect(28,-Wd/2+3,26,Wd-6);g.fillStyle=o.body||'#b51f27';g.fillRect(54,-Wd/2,L-54,Wd);
  g.fillStyle='rgba(255,255,255,.28)';g.fillRect(62,-Wd/2+5,L-80,5);g.fillStyle='rgba(0,0,0,.25)';g.fillRect(54,Wd/2-7,L-54,7);
  if(o.cap){g.fillStyle=o.cap;g.fillRect(L-110,-Wd/2-2,110,Wd+4);}g.restore();};
// камера по точке: экранная точка (sx,sy) = точка бумаги (px,py), масштаб z, поворот бумаги rot
const camT=(px,py,z,rot,sx=540,sy=900)=>new DOMMatrix().translate(sx,sy).scale(z).rotate(rot*57.2958).translate(-px,-py);
const avgPath=(f,u,w=.16,n=6)=>{let x=0,y=0;for(let i=0;i<n;i++){const p=f(u-w*i/(n-1));x+=p[0];y+=p[1];}return[x/n,y/n];};
STD.docShot=(c,o)=>{// o: paper, path(u)->[x,y,h], cam(u)->[px,py,z], ink(g,u), u, blurN — подкадры смаза камеры
  const draw=(g,cu,a)=>{const[px,py,z]=o.cam(cu),M=camT(px,py,z,o.rot??-.04);g.save();g.globalAlpha=a;g.setTransform(M);g.drawImage(deskTex(),-900,-900,2800,3200);
    g.fillStyle='rgba(0,0,0,.5)';g.fillRect(16,22,1000,1414);g.drawImage(o.paper,0,0);if(o.ink)o.ink(g,o.u);const p=o.path(o.u);STD.pen(g,p[0],p[1],p[2],o.pen||{});g.restore();};
  c.fillStyle='#0b0907';c.fillRect(0,0,W,H);const n=o.blurN||1;for(let j=0;j<n;j++)draw(c,o.u-j*.007,1/(j+1));
  const[px,py,z]=o.cam(o.u),M=camT(px,py,z,o.rot??-.04),L=M.transformPoint(new DOMPoint(o.lampAt[0],o.lampAt[1]));
  STD.lamp(c,L.x,L.y,(o.lampR||700)*z,{c2:'#0e1016',k:.36});};

// К9 · анкета: обвести «29», подчеркнуть «€ 100 000»
const E29=(k)=>{const t=-1.2+TAU*1.05*k,r=-.1,cx=430,cy=552,a=70,b=46;return[cx+a*Math.cos(t)*Math.cos(r)-b*Math.sin(t)*Math.sin(r),cy+a*Math.cos(t)*Math.sin(r)+b*Math.sin(t)*Math.cos(r)];};
const UL=(k)=>[575+225*k,1031-5*k+2.5*Math.sin(k*9)];
const p9=(u)=>{if(u<.3){const k=sm(u/.3),e=E29(0);return[lp(780,e[0],k),lp(300,e[1],k),1-k];}
  if(u<.95){const e=E29((u-.3)/.65);return[e[0],e[1],0];}
  if(u<1.3){const k=sm((u-.95)/.35),a=E29(1),b=UL(0);return[lp(a[0],b[0],k),lp(a[1],b[1],k),Math.sin(Math.PI*k)*.9];}
  if(u<1.85){const e=UL(sm((u-1.3)/.55));return[e[0],e[1],0];}
  const k=sm(cl1((u-1.85)/.4)),e=UL(1);return[lp(e[0],1050,k),lp(e[1],760,k),k];};
const sc9=(c,u,S,tp)=>{const P=K16.anketa();
  STD.docShot(c,{paper:P,u,path:p9,lampAt:[520,700],lampR:760,blurN:u>.95&&u<1.3?8:1,
    cam:cu=>{const t=avgPath(p9,Math.min(cu,1.95)),zt=u<.3?lp(1.7,2.3,sm(cu/.3)):2.3-.3*Math.sin(Math.PI*cl1((cu-.95)/.35)),k=sm(cl1((cu-1.95)/.55));
      return[lp(t[0],500,k),lp(t[1],720,k),lp(zt,1.02,k)];},
    ink:(g,uu)=>{const ck=cl1((uu-.3)/.65);if(ck>0){g.strokeStyle='#c8222a';g.lineWidth=7;g.lineCap='round';g.lineJoin='round';g.beginPath();for(let i=0;i<=60*ck;i++){const e=E29(i/60);i?g.lineTo(e[0],e[1]):g.moveTo(e[0],e[1]);}g.stroke();}
      const uk=cl1((uu-1.3)/.55);if(uk>0){g.strokeStyle='rgba(200,34,42,.95)';g.lineWidth=8;g.beginPath();for(let i=0;i<=40*uk;i++){const e=UL(sm(i/40));i?g.lineTo(e[0],e[1]):g.moveTo(e[0],e[1]);}g.stroke();}},
    pen:{body:'#b51f27',cap:'#7a1218'}});};

// К13 · договор: подпись «Кредитный инспектор», камера за пером; «не глядя» — веки закрываются
K16.contract17=()=>K16.paperBuf('contract17',1000,1414,(x,w,h)=>{x.fillStyle='#f6f3ec';x.fillRect(0,0,w,h);
  txt(x,'МЕГАПОЛИС',80,110,{font:'900 46px Mont',fill:'#31394a',align:'left',ls:4});txt(x,'Банк «Мегаполис» · Москва',80,150,{font:'600 24px Man',fill:'#7a8292',align:'left'});
  txt(x,'14 апреля 2012 г.',w-80,150,{font:'600 24px Man',fill:'#7a8292',align:'right'});
  txt(x,'КРЕДИТНЫЙ ДОГОВОР',80,250,{font:'800 48px Mont',fill:'#1d2430',align:'left'});txt(x,'№ 4471/12',80,300,{font:'700 30px Man',fill:'#3a4454',align:'left'});
  const S=[['1. Предмет договора','Кредит на строительство коттеджного','посёлка «Рай миллионеров»'],['2. Сумма и срок','',''],['3. Обеспечение','','']];
  S.forEach(([a,b,cc],i)=>{const y=390+i*230;txt(x,a,80,y,{font:'700 30px Man',fill:'#2a3240',align:'left'});if(b)txt(x,b,80,y+44,{font:'500 26px Man',fill:'#4a5262',align:'left'});if(cc)txt(x,cc,80,y+80,{font:'500 26px Man',fill:'#4a5262',align:'left'});
    x.fillStyle='rgba(60,70,90,.3)';for(let j=0;j<3;j++)x.fillRect(80,y+(b?110:50)+j*34,w-160-(j===2?260:0),5);});
  txt(x,'Кредитный инспектор:',80,1130,{font:'600 24px Man',fill:'#5a6474',align:'left'});txt(x,'Заёмщик:',560,1130,{font:'600 24px Man',fill:'#5a6474',align:'left'});
  x.fillStyle='#8c94a2';x.fillRect(80,1200,380,3);x.fillRect(560,1200,360,3);txt(x,'(подпись)',80,1234,{font:'500 20px Man',fill:'#9aa1ad',align:'left'});txt(x,'(подпись)',560,1234,{font:'500 20px Man',fill:'#9aa1ad',align:'left'});
  x.strokeStyle='#28408f';x.lineWidth=3.5;x.lineCap='round';x.lineJoin='round';x.beginPath();SIGB.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();});
// подпись — угловатая, деловая: заглавная «М» пиками, мелкий зигзаг, петля вверх, длинный росчерк; перо идёт с постоянной скоростью
const SIGP=[[0,10],[13,-40],[24,6],[37,-36],[49,10],[58,-5],[66,5],[76,-13],[84,4],[96,-11],[106,4],[118,-34],[110,12],[128,-3],[144,-15],[154,3],[170,-13],[182,3],[200,-17],[211,1],[312,-26]].map(p=>[110+p[0],1182+p[1]]);
const SIGL=[0];for(let i=1;i<SIGP.length;i++)SIGL.push(SIGL[i-1]+Math.hypot(SIGP[i][0]-SIGP[i-1][0],SIGP[i][1]-SIGP[i-1][1]));
const SIG=(s)=>{const d=Math.max(0,Math.min(1,s))*SIGL[SIGL.length-1];let i=1;while(i<SIGL.length-1&&SIGL[i]<d)i++;const m=(d-SIGL[i-1])/(SIGL[i]-SIGL[i-1]||1);return[lp(SIGP[i-1][0],SIGP[i][0],m),lp(SIGP[i-1][1],SIGP[i][1],m)];};
const SIGB=[[0,8],[10,-30],[20,4],[30,-26],[42,6],[56,-10],[70,4],[84,-22],[78,8],[98,-4],[118,-12],[130,2],[230,-18]].map(p=>[590+p[0],1180+p[1]]);
const p13=(u)=>{if(u<.1){const k=sm(u/.1),e=SIG(0);return[lp(300,e[0],k),lp(1000,e[1],k),1-k];}
  if(u<.82){const e=SIG((u-.1)/.72);return[e[0],e[1],0];}
  if(u<.95){const k=(u-.82)/.13,e=SIG(1);return[lp(e[0]-280,e[0]+20,sm(k)),1204+3*Math.sin(k*6),0];}
  const k=sm(cl1((u-.95)/.4)),e=SIG(1);return[e[0]+20+120*k,1204-160*k,k];};
const sc13=(c,u,S,tp)=>{const P=K16.contract17(),cl=cl1((u-.95)/.45);
  STD.docShot(c,{paper:P,u,path:p13,lampAt:[420,1060],lampR:760,
    cam:cu=>{const t=avgPath(p13,Math.min(cu,1.05),.18),z=lp(1.8,2.35,sm(cl1(cu/.15)));return[t[0]+30,t[1]-40,z];},
    ink:(g,uu)=>{const k=cl1((uu-.1)/.72);g.strokeStyle='#1f3a92';g.lineWidth=4.5;g.lineCap='round';g.lineJoin='round';
      if(k>0){g.beginPath();for(let i=0;i<=120*k;i++){const e=SIG(i/120);i?g.lineTo(e[0],e[1]):g.moveTo(e[0],e[1]);}g.stroke();}
      const f=cl1((uu-.82)/.13);if(f>0){const e=SIG(1);g.beginPath();g.moveTo(e[0]-280,1204);g.lineTo(lp(e[0]-280,e[0]+20,sm(f)),1204);g.stroke();}},
    pen:{body:'#15161b',ring:'#c9a95a',tip:'#c5ccd6',L:560,w:26,a:-.85}});
  if(cl>0){c.save();c.globalAlpha=cl*.6;c.filter='blur(10px)';c.drawImage(c.canvas,0,0);c.restore();c3lids(c,1-c1io(cl));}};

// К11 · календарь на тёмной стене кабинета под лампой; последние 4 дня зачёркиваются маркером живьём, потом «30» в круге
K16.cal17=()=>K16.paperBuf('cal17',760,820,(x,w,h)=>{x.fillStyle='#fbfaf6';x.fillRect(0,0,w,h);x.fillStyle='#c62026';x.fillRect(0,0,w,150);
  txt(x,'АПРЕЛЬ',w/2,70,{font:'900 64px Mont',fill:'#fff'});txt(x,'МЕГАПОЛИС · 2012',w/2,124,{font:'700 24px Man',fill:'rgba(255,255,255,.85)',ls:4});
  const D=['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'];D.forEach((d,i)=>txt(x,d,60+i*100,190,{font:'800 24px Man',fill:i>4?'#c62026':'#56606e'}));
  x.strokeStyle='rgba(60,70,90,.12)';x.lineWidth=2;for(let r=0;r<6;r++)for(let q=0;q<7;q++)x.strokeRect(12+q*100,206+r*100,96,96);
  for(let d=1;d<=30;d++){const[xx,yy]=CX11(d);txt(x,String(d),xx,yy,{font:'700 40px Man',fill:(d+5)%7>4?'#c62026':'#20262e'});
    if(d<16)crossD(x,xx,yy,1,d);}});
const CX11=(d)=>{const p=d+5;return[60+(p%7)*100,250+Math.floor(p/7)*100];};
const crossD=(x,xx,yy,k,d)=>{const j=Math.sin(d*12.9)*3;x.strokeStyle='rgba(28,28,30,.72)';x.lineWidth=5;x.lineCap='round';const a=Math.min(1,k*2),b=Math.max(0,k*2-1);
  x.beginPath();x.moveTo(xx-24,yy-22+j);x.lineTo(xx-24+48*a,yy-22+j+44*a);if(b>0){x.moveTo(xx+24,yy-22-j);x.lineTo(xx+24-48*b,yy-22-j+44*b);}x.stroke();};
let WALL11=null;const wall11=()=>{if(WALL11)return WALL11;WALL11=mk(W,H);const x=WALL11.getContext('2d'),r=rng(41);
  x.fillStyle='#140d09';x.fillRect(0,0,W,H);for(let i=0;i<4;i++){const px=i*270;x.fillStyle=i%2?'#1b120c':'#180f0a';x.fillRect(px+6,0,258,H);
    for(let k=0;k<26;k++){const gx=px+10+r()*248;x.strokeStyle=`rgba(${r()<.5?'8,5,3':'60,38,22'},${.18+r()*.2})`;x.lineWidth=1+r()*2.5;x.beginPath();x.moveTo(gx,0);for(let y=0;y<=H;y+=120)x.lineTo(gx+6*Math.sin(y*.004+k)+r()*2,y);x.stroke();}
    x.fillStyle='rgba(255,210,160,.05)';x.fillRect(px+6,0,3,H);x.fillStyle='rgba(0,0,0,.45)';x.fillRect(px+261,0,9,H);}
  return WALL11;};
const sc11=(c,u,S,tp)=>{c.drawImage(wall11(),0,0);
  const P=K16.cal17(),k=c1io(c1cl(u/1.6)),pn=.012*[0,1,2,3].reduce((a,j)=>a+bump(u,.06+j*.1,.13+j*.1,.03),0)+.02*bump(u,.5,.62,.05),
    z=lp(1.12,1.42,k)*(1+pn),tx=lp(380,310,k),ty=lp(440,560,k);c.save();c.translate(540,900);c.scale(z,z);c.translate(-tx,-ty);
  c.fillStyle='rgba(0,0,0,.55)';c.fillRect(24,36,760,820);c.drawImage(P,0,0);
  c.fillStyle='#2b2e33';c.fillRect(30,-16,700,18);c.fillStyle='rgba(255,255,255,.18)';c.fillRect(30,-16,700,3);for(let i=0;i<8;i++){c.strokeStyle='#9aa0a8';c.lineWidth=4;c.beginPath();c.arc(70+i*88,-4,10,Math.PI*.95,Math.PI*2.05);c.stroke();}
  for(let j=0;j<4;j++){const d=16+j,kk=c1cl((u-.04-j*.1)/.09);if(kk>0){const[xx,yy]=CX11(d);crossD(c,xx,yy,kk,d);}}
  const[ox,oy]=CX11(30),ck=c1cl((u-.48)/.42),fl=.85+.15*Math.sin(u*14);c.strokeStyle=`rgba(208,38,42,${fl})`;c.lineWidth=7;c.lineCap='round';c.beginPath();c.ellipse(ox,oy,46,40,0,-1.4,-1.4+TAU*ck);c.stroke();
  const pa=c1cl((u-.86)/.25);if(pa>0){c.save();c.translate(ox+190,oy-8);c.rotate(-.06);c.scale(.8+.2*c1out(pa),.8+.2*c1out(pa));txt(c,'ПЕНСИЯ!',0,0,{font:'700 64px Cav',fill:'#c62026',a:pa});c.restore();}c.restore();
  const lx=540+(380-tx)*z,ly=900+(380-ty)*z;STD.lamp(c,lx-60,ly+120,1150,{c2:'#0e0b0a',k:.4});};

// К15 · Миша профилем, в руке стакан; спереди справа — тёмный силуэт Макса (зеркально К10)
const sc15=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#120a14'],[1,'#07060a']]);c.fillRect(0,0,W,H);
  const r=rng(3);for(let y=0;y<H;y+=46)for(let x=(y/46%2)*50-50;x<W;x+=100){c.fillStyle=`rgba(${40+r()*20|0},${22+r()*10|0},${30+r()*10|0},.5)`;c.fillRect(x+2,y+2,96,42);}
  // дверь клуба справа: проём светится тёплым, свет растекается по кирпичу
  c.fillStyle='#08060a';c.fillRect(700,380,330,1300);c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,380,0,1680,[[0,'rgba(255,170,90,.55)'],[1,'rgba(255,120,60,.25)']]);c.fillRect(730,410,270,1270);
  c.fillStyle=rg(c,865,1000,0,865,1000,620,[[0,'rgba(255,150,80,.28)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.font='italic 900 150px Mont';c.textAlign='center';c.shadowColor='#ff3f9e';c.shadowBlur=40;c.fillStyle='#ff9fd0';c.fillText('MISHA',360,300);c.restore();
  STD.lamp(c,360,520,1350,{c0:'#ffe6f2',c1:'#a8809c',c2:'#0e070e',glow:'rgba(255,90,170,.14)',k:.32});
  // Миша: смотрит вправо, на Макса; стакан у груди, другой рукой — «давай»
  const P=PP16.stand2('misha',tp,{s:{tl:4,look:-2}});P.an={a1:24,e:98,k:0,grip:'glass',dev:32+2*Math.sin(tp*2)};P.af={a1:34+5*Math.sin(tp*3.2),e:58,k:.25,dir:150};
  const rk=c1io(cl1(u/.3));
  K16.blur(c,g=>PP16.fig(g,'misha',P,{x:300,y:2900,h:2350,flip:1,bx:900,t:tp,rim:'#ff5fb0',rimU:[-1,-.4],rimW:3,tint:['#2a1630',.24]}),lp(8,0,rk),1);
  // Макс — тёмный силуэт справа спереди (затылок и плечо), не в фокусе
  const PM=PP16.stand2('max',tp,{s:{look:-3}});K16.blur(c,g=>PP16.fig(g,'max',PM,{x:1180,y:5600,h:4600,bx:300,sil:'#05060a',rim:'#ffa26a',rimU:[-1,-.2],rimW:5}),lp(2,14,rk),1);};

if(!Q.get('std0')){DV.sc[9]=sc9;DV.sc[11]=sc11;DV.sc[13]=sc13;DV.sc[15]=sc15;
  DV.tr[10]=['whip',1];DV.tr[12]=['portal'];DV.tr[13]=['whipv',1];
  for(const k of [9,11,13])DV.post[k]={bloom:.3,vig:.66};DV.post[15]={bloom:.4,vig:.6};DV.sy[9]=1500;DV.sy[13]=1500;DV.sy[15]=1720;}

/* ---------- лаборатория анфаса ---------- */
if(Q.get('std')==='front'){
  const draw=(c,t)=>{reset(c);c.fillStyle='#0b0e14';c.fillRect(0,0,W,H);const F=F10(),u=t%2.4;
    // «Вы уволены, Макс» — слоги рта по времени
    const syl=[[.30,.42,.7],[.48,.58,.5],[.62,.72,.8],[.76,.86,.6],[.9,1.02,.75],[1.22,1.42,.9]];let m=0;for(const[a,b,v]of syl)m=Math.max(m,v*bump(u,a,b,.04));
    const M=STD.fM(540,900,1.2,0);STD.front(c,F,M,{blink:bump(u,1.7,1.82,.05),frown:.12*bump(u,.2,1.6,.15),brow:-.4*bump(u,.2,1.6,.15),mouth:m,light:-1,shade:.3,rimR:'#8fb4ff',rimL:'#ffc27a'});
    STD.lamp(c,200,1000,1400,{c2:'#151a24'});txt(c,'«ВЫ УВОЛЕНЫ, МАКС»',540,1700,{font:'900 64px Mont',fill:'#fff',sw:12,stroke:'rgba(6,8,12,.95)'});
    bloom16(c,.28);vig(c,.6,.3);};
  Object.defineProperty(CLIP,'draw',{get:()=>draw,set(){},configurable:true});Object.defineProperty(DV,'frames',{get:()=>()=>72,set(){},configurable:true});}
}
