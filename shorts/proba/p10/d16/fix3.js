"use strict";
/* «Духless» v16 — К29 и К39 переснято приёмами «Династии» (08.12; Андрей: «к их походке нет доёбов — почему?», «сам думай»).
   Разбор их ходьбы: шаг в полный рост сбоку на ярком свету — самый палевный ракурс, они его почти не показывают;
   ходьба у них — по пояс с плывущим фоном, со спины и мелко, силуэтом в контровом свете, коротко.
   К29 «А потом ведёт тебя клоуном…» — по пояс, камера едет с ними: Юля впереди тянет клоуна за руку, коридор вечерний и проносится со смазом.
   К39 «Ему осталось, может, месяц.» — коридор К58 ночью (тот, что принят), Лёша маленький, со спины, медленно уходит к окну;
   силуэт с кромкой света, отражение в полу, лампы гаснут к камере.
   Шаг — PP16.walk2 (d16/gait.js). Старые кадры (d16/fix.js) — QX='&k16old=1'. */
{const Q=new URLSearchParams(location.search);
if(!Q.get('k16old')){
const FX3={};window.FX3=FX3;
// экранная точка (X,Y) → точка рига для героя, нарисованного PP16.fig(…, {x,y,h,flip})
FX3.hand=(k,P,o,far)=>{const ch=PP16.ch(k),S=o.h/ch.top_y,R=window.D10P.build(ch,P),w=(far?R.AF:R.AN).hand.W,X0=(w[0]-(P.hx||0))*S;
  return[o.flip?o.x-X0:o.x+X0,o.y-w[1]*S];};
FX3.rig=(k,P,o,X,Y)=>{const ch=PP16.ch(k),S=o.h/ch.top_y;return[(P.hx||0)+(o.flip?(o.x-X):(X-o.x))/S,(o.y-Y)/S];};

// ---------- К29 ----------
DV.sc[29]=(c,u,S,tp)=>{
  const T=PP16.period('yulia'),ph=tp/T,bobY=7*Math.sin(TAU*2*(ph-.1)),pan=tp*PP16.floorV('yulia')*(2430/PP16.ch('yulia').top_y)*.62;
  c.save();c.translate(0,bobY);
  // фон: коридор крупно, проносится — смаз по ходу
  const Z=1.6,bg=(g,off)=>{g.save();g.translate(540,960);g.scale(Z,Z);g.translate(-540,-860);FX16.hall(g,tp,pan/Z+off);g.restore();};
  for(let i=0;i<5;i++){c.globalAlpha=i?.32:1;bg(c,(i-2)*7);}c.globalAlpha=1;
  // вечер: свет приглушён, холоднее, сверху лампа тёплым пятном
  c.save();c.globalCompositeOperation='multiply';c.fillStyle='#6b7684';c.fillRect(0,-40,W,H+80);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,620,140,0,620,140,900,[[0,'rgba(255,226,180,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,-40,W,H+80);c.restore();
  // герои: смотрят вправо, Юля впереди тянет за руку, клоун упирается; руки — прямой кинематикой, клоун встаёт так, чтобы кисти сошлись
  const hM=2050,hJ=hM*PP16.ch('yulia').top_y/PP16.ch('clown').top_y,y=2300,oJ={x:760,y,h:hJ,flip:1,t:tp};
  const PJ=PP16.walk2('yulia',ph,{tl:6}),PM=PP16.walk2('clown',ph+.37,{tl:-3,look:4});
  PJ.an={a1:-30+2*Math.sin(TAU*2*ph),e:16,k:0,dir:20};
  const hj=FX3.hand('yulia',PJ,oJ);let best=null;
  for(let a=5;a<=80;a+=1){PM.an={a1:a,e:24,k:0,dir:160};const hm=FX3.hand('clown',PM,{x:0,y,h:hM,flip:1});const d=Math.abs(hm[1]-hj[1]);if(!best||d<best[0])best=[d,a,hm];}
  PM.an={a1:best[1],e:24,k:0,dir:160};PM.af={a1:-6+3*Math.sin(TAU*ph),e:14};
  const oM={x:hj[0]-best[2][0]-26,y,h:hM,flip:1,t:tp};
  const look={tint:['#2a3442',.14],rim:'#ffe6c2',rimU:[.25,-1],rimW:6,shadow:0};
  PP16.fig(c,'clown',PM,Object.assign({},oM,look,{dark:.08}));
  PP16.fig(c,'yulia',PJ,Object.assign({},oJ,look));
  c.restore();
  // сверху и снизу — темнее (как у «Династии»: свет на героях, края в тени)
  c.fillStyle=lg(c,0,0,0,H,[[0,'rgba(5,7,10,.45)'],[.22,'rgba(5,7,10,0)'],[.78,'rgba(5,7,10,0)'],[1,'rgba(5,7,10,.55)']]);c.fillRect(0,0,W,H);};

// ---------- К39 ----------
// Лёша со спины: силуэт с кромкой, шаг маленький — покачивание таза и плеч, одна стопа отрывается пяткой
FX3.kidBack=(g,ph)=>{// единицы — см, начало — между стоп на полу, y вверх отрицательный
  const sw=Math.sin(TAU*ph),bob=-1.1*Math.abs(Math.cos(TAU*ph)),hx=1.6*sw,tilt=-.035*sw;
  const leg=(sd,lift)=>{const x=sd*6.2+hx*.35;g.fillStyle='#3a3d45';g.beginPath();g.moveTo(x-4.6,-60+bob);g.lineTo(x+4.6,-60+bob);g.lineTo(x+3.6,-6-lift);g.lineTo(x-3.6,-6-lift);g.closePath();g.fill();
    g.fillStyle='#1d2230';rr(g,x-4.4,-7.5-lift,8.8,7.5,2.6);g.fill();if(lift>.8){g.fillStyle='#c9ced6';g.fillRect(x-3.8,-1.6-lift,7.6,1.6);}};
  const lR=Math.max(0,sw)*5,lL=Math.max(0,-sw)*5;leg(-1,lL);leg(1,lR);
  g.save();g.translate(hx,bob);g.rotate(tilt);
  g.fillStyle='#3a3d45';rr(g,-13.5,-70,27,13,5);g.fill();
  // рубашка: плечи вперёд (сутулый), подол навыпуск
  g.fillStyle='#c8992f';g.beginPath();g.moveTo(-15.5,-99);g.quadraticCurveTo(0,-104,15.5,-99);g.lineTo(15,-56);g.lineTo(-15,-56);g.closePath();g.fill();
  g.strokeStyle='rgba(70,40,20,.55)';g.lineWidth=1.1;for(let x=-12;x<=12;x+=6){g.beginPath();g.moveTo(x,-100);g.lineTo(x*.95,-57);g.stroke();}for(let y=-94;y<=-60;y+=7){g.beginPath();g.moveTo(-15,y);g.lineTo(15,y);g.stroke();}
  for(const sd of [-1,1]){const a=sd*.06+.04*Math.sin(TAU*ph+(sd>0?Math.PI:0));g.save();g.translate(sd*14.5,-97);g.rotate(a);
    g.fillStyle='#b8892a';rr(g,-3.4,0,6.8,33,3.2);g.fill();g.fillStyle='#e9c9b2';g.beginPath();g.arc(0,35,3.2,0,TAU);g.fill();g.restore();}
  g.fillStyle='#e6c3ab';g.fillRect(-3.8,-106,7.6,8);
  g.translate(0,1.5);// голова чуть ниже — опущена
  g.fillStyle='#efcfb8';g.beginPath();g.ellipse(0,-115.5,10,11.4,0,0,TAU);g.fill();
  for(const sd of [-1,1]){g.beginPath();g.ellipse(sd*10.2,-114,2.1,3.4,0,0,TAU);g.fill();}
  g.strokeStyle='rgba(170,215,230,.9)';g.lineWidth=.8;for(const sd of [-1,1]){g.beginPath();g.moveTo(sd*9.6,-117);g.quadraticCurveTo(sd*7,-121,sd*3,-119.5);g.stroke();}// петли маски за ушами
  g.restore();};
let KB=null;
FX3.kid=(c,X,Y,s,ph,o={})=>{if(!KB)KB=[mk(W,H),mk(W,H)];const g=KB[0].getContext('2d'),r=KB[1].getContext('2d');
  for(const x of [g,r]){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.clearRect(0,0,W,H);}
  g.save();g.translate(X,Y);g.scale(s,s);FX3.kidBack(g,ph);g.restore();
  // силуэт: свет — сзади (окно и лампы), к нам — тёмная сторона, цвет рубашки угадывается
  g.globalCompositeOperation='source-atop';g.fillStyle=o.dark||'rgba(9,13,20,.8)';g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';
  const w=Math.max(1.5,2.2*s);r.drawImage(KB[0],0,0);r.globalCompositeOperation='destination-out';r.drawImage(KB[0],0,w*.9);r.drawImage(KB[0],w*.6,w*.3);r.drawImage(KB[0],-w*.6,w*.3);
  r.globalCompositeOperation='source-in';r.fillStyle=o.rim||'#d6e6ff';r.fillRect(0,0,W,H);
  // отражение в полу и тень
  c.save();c.globalAlpha=.13;c.translate(0,2*Y);c.scale(1,-1);c.drawImage(KB[0],0,0);c.restore();
  c.save();c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(X,Y,20*s,3.2*s,0,0,TAU);c.fill();c.restore();
  c.drawImage(KB[0],0,0);c.save();c.globalCompositeOperation='lighter';c.globalAlpha=o.rimA??.85;c.filter=`blur(${(w*.5).toFixed(1)}px)`;c.drawImage(KB[1],0,0);c.filter='none';c.drawImage(KB[1],0,0);c.restore();};
DV.sc[39]=(c,u,S,tp)=>{const k=c1io(c1cl(u/1.9)),E=[-8,-128,lp(0,95,k)],Tg=[-10,-138,1000];
  P11.hosp(c,tp,{E,T:Tg});const cam=C3(E,Tg,1000,0);
  // Лёша уходит: медленно, мелкими шагами
  // лампы гаснут к камере: темнее всё, кроме окна в конце
  const off=c1cl((u-.95)/.8),wc=cam.P(0,-170,1399);
  if(off>0){c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(40,52,70,${(.85*off).toFixed(3)})`;c.fillRect(0,0,W,H);c.restore();
    c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,wc[0],wc[1],0,wc[0],wc[1],260,[[0,`rgba(120,150,210,${.35*off})`],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();}
  // Лёша уходит: медленно, мелкими шагами
  const z=lp(330,440,c1cl(u/1.9)),p=cam.P(-18,0,z),s=p[3];
  FX3.kid(c,p[0],p[1],s,tp/1.25,{dark:`rgba(8,12,18,${(.8+.14*off).toFixed(3)})`,rim:off>.5?'#b3cbff':'#d6e6ff'});};
DV.post[39]={bloom:.34,vig:.62};
}}
