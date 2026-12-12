"use strict";
/* «Духless» — «Сумка», первые 30 с (12.12; Андрей: «делай про сумку — один в нашем стиле, другой в стиле васяна на GPT»).
   Один сценарий, один звук, одни субтитры — два вида: ?style=nb (наш: 2,5D, мягкий объём лица без полосы 50/50, зерно)
   и ?style=gp (как у GPT: большие головы, плоский цвет, HUD «● МОСКВА · НОЧЬ / 2012», субтитры Oswald капсом).
   Голоса нет — субтитры по черновому времени (2,6 слова/с). Ссора по Андрею: Макс приехал с деньгами, Вадим обвиняет,
   Макс молча трясёт сумкой, решает придержать, «помучайся» — уже из отъезжающей машины.
   Кадры: node render.mjs bag1 nb|gp <папка> shots t1,… ; ролик: N=900 NW=4 node render.mjs bag1 nb|gp out.mp4 */
CLIP.fonts=['900 40px Mont','800 40px Mont','italic 800 40px Mont','600 40px Mont','700 40px Osw','600 40px JBM'];
const GP=Q.get('style')==='gp';
const B1io=E.ioC,B1o=E.outC;
/* ---------- сценарий: кадры и субтитры (время, текст, ключевые слова) ---------- */
const SH=[['seat',0,4.3],['call',4.3,7.6],['wind',7.6,10.6],['yell',10.6,15.2],['shake',15.2,18.2],['grip',18.2,21.6],['drive',21.6,25.6],['mirror',25.6,30.2]];
const SUB=[
 [0.30,1.50,'В сумке на заднем сиденье —',[]],[1.50,2.60,'деньги, которые ждёт',['деньги,']],[2.60,4.10,'твой лучший друг.',['лучший','друг.']],
 [4.45,6.00,'Месяц назад ты сам',['сам']],[6.00,7.45,'позвал его в дело.',['в','дело.']],
 [7.75,9.00,'Теперь он ждёт',[]],[9.00,10.45,'у подъезда',['подъезда']],
 [10.75,12.20,'и кричит, что это ты',['кричит,']],[12.20,13.40,'его втянул,',['втянул,']],[13.40,15.05,'что вы с Мишей заодно.',['заодно.']],
 [15.35,17.95,'Ты молча встряхиваешь сумкой.',['молча']],
 [18.30,19.65,'И посреди его крика',[]],[19.65,21.45,'решаешь: не сейчас.',['не','сейчас.']],
 [21.75,23.10,'Уже отъезжая, бросаешь:',[]],[23.10,25.45,'«Получишь завтра. Помучайся».',['«Помучайся».'],1],
 [25.85,27.40,'Ты ещё не знаешь,',[]],[27.40,29.90,'что это ваш последний разговор.',['последний']]];
/* ---------- общий набор ---------- */
const OFF=mk(W,H),OX=OFF.getContext('2d');
function cam(c,z,fx,fy,dx,dy){c.translate(540+(dx||0),960+(dy||0));c.scale(z,z);c.translate(-fx,-fy);}
function hsh(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function rain(c,t,n,seed,o){o=o||{};const v=o.v||2600,L=o.L||70,a=o.a||.35,sl=o.sl||.18;c.save();c.strokeStyle=o.col||'rgba(200,215,235,1)';c.lineCap='round';
  for(let i=0;i<n;i++){const r1=hsh(i*3.1+seed),r2=hsh(i*7.7+seed),r3=hsh(i*1.3+seed);const sp=v*(.7+.6*r3),y=((r2*(H+300)+t*sp)%(H+300))-150,x=((r1*(W+300)+y*sl)%(W+300))-150;
    c.globalAlpha=a*(.4+.6*r3);c.lineWidth=(o.w||2)*(.6+r3*.8);c.beginPath();c.moveTo(x,y);c.lineTo(x+L*sl*(.7+r3*.6),y+L*(.7+r3*.6));c.stroke();}c.restore();}
function drops(c,t,x0,y0,x1,y1,n,seed,o){o=o||{};c.save();c.beginPath();c.rect(x0,y0,x1-x0,y1-y0);c.clip();
  for(let i=0;i<n;i++){const r1=hsh(i*2.3+seed),r2=hsh(i*5.9+seed),r3=hsh(i*9.1+seed),mv=r3>.82?(t*(40+r3*120))%(y1-y0):0;
    const x=x0+r1*(x1-x0),y=y0+((r2*(y1-y0)+mv)%(y1-y0)),r=(GP?5:3)+r3*(GP?9:7);
    if(GP){c.fillStyle='rgba(190,215,240,.22)';ell(c,x,y,r*.8,r);c.fill();c.fillStyle='rgba(255,255,255,.45)';ell(c,x-r*.25,y-r*.35,r*.25,r*.3);c.fill();continue;}
    c.fillStyle=rg(c,x-r*.3,y-r*.4,0,x,y,r,[[0,'rgba(255,255,255,.55)'],[.35,'rgba(180,200,225,.18)'],[1,'rgba(20,30,45,.35)']]);ell(c,x,y,r*.85,r);c.fill();
    c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=1;c.stroke();}c.restore();}
function bokeh(c,t,n,seed,x0,y0,x1,y1,cols,vx,o){o=o||{};c.save();c.beginPath();c.rect(x0,y0,x1-x0,y1-y0);c.clip();c.globalCompositeOperation=GP?'source-over':'screen';
  for(let i=0;i<n;i++){const r1=hsh(i*4.7+seed),r2=hsh(i*8.3+seed),r3=hsh(i*2.9+seed),w=x1-x0+300;const x=x0-150+(((r1*w+t*vx*(.6+r3*.8))%w)+w)%w,y=y0+r2*(y1-y0),r=(o.r0||22)+r3*((o.r1||70)-(o.r0||22));
    const col=cols[i%cols.length];if(GP){c.globalAlpha=.55;c.fillStyle=col;ell(c,x,y,r*.7,r*.7);c.fill();continue;}
    c.globalAlpha=(o.a||.5)*(.5+.5*r3);c.fillStyle=rg(c,x,y,0,x,y,r,[[0,col],[.55,col],[1,'rgba(0,0,0,0)']]);ell(c,x,y,r,r);c.fill();}c.restore();}
/* полосы света от фонарей по салону: pos — пройденный путь (растёт, пока машина едет) */
function bands(c,pos,a,x0,y0,x1,y1){c.save();c.beginPath();c.rect(x0,y0,x1-x0,y1-y0);c.clip();c.globalCompositeOperation=GP?'source-over':'screen';
  const per=900;for(let k=-2;k<4;k++){const x=x1+300-((pos%per)+per)%per-k*per;c.save();c.translate(x,y0);c.transform(1,0,-.55,1,0,0);
    c.fillStyle=GP?`rgba(255,226,160,${a*.16})`:lg(c,-160,0,160,0,[[0,'rgba(255,214,150,0)'],[.5,`rgba(255,214,150,${a})`],[1,'rgba(255,214,150,0)']]);c.fillRect(-160,0,320,y1-y0);c.restore();}c.restore();}
/* ---------- люди: наш стиль (nb) — взрослые пропорции, мягкий объём по скуле, без полосы 50/50 ---------- */
const SK={b:'#d7a789',m:'#b98068',d:'#8f5a4c',lip:'#a5615a'};
function softShade(c,draw,col,blur){c.save();c.filter=`blur(${blur}px)`;c.fillStyle=col;draw();c.fill();c.restore();}
/* голова: (x,y) — центр, s — масштаб (высота лица ≈ 270·s), o: tw — поворот (−1 влево … 1), mo — рот 0…1, look — взгляд [dx,dy], ang — злость, blond */
function headNB(c,x,y,s,o){o=o||{};const tw=o.tw||0,fx=tw*30,mo=o.mo||0,lk=o.look||[0,0],ag=o.ang===undefined?1:o.ang;c.save();c.translate(x,y);c.scale(s,s);
  const face=()=>{c.beginPath();c.moveTo(-6+fx*.2,-150);c.bezierCurveTo(60,-152,100-fx*.3,-100,100-fx*.35,-30);c.bezierCurveTo(100-fx*.35,40,80-fx*.2,95,30+fx*.5,128);
    c.bezierCurveTo(12+fx*.5,138,-14+fx*.5,138,-30+fx*.5,128);c.bezierCurveTo(-80-fx*.1,96,-98-fx*.25,40,-98-fx*.2,-30);c.bezierCurveTo(-98-fx*.2,-100,-62,-152,-6+fx*.2,-150);c.closePath();};
  // шея и тень от челюсти
  c.fillStyle=SK.m;c.beginPath();c.moveTo(-50+fx*.3,80);c.lineTo(50+fx*.3,80);c.lineTo(58+fx*.3,190);c.lineTo(-58+fx*.3,190);c.closePath();c.fill();
  softShade(c,()=>{ell(c,fx*.4,120,70,34);},'rgba(70,35,35,.55)',10);
  // уши
  for(const sd of [-1,1]){const ex=sd*(98+(sd*fx>0?-fx*.25:fx*.15));c.fillStyle=SK.m;ell(c,ex,-8,15,30);c.fill();c.fillStyle='rgba(90,45,40,.4)';ell(c,ex+sd*2,-6,7,18);c.fill();}
  face();c.fillStyle=lg(c,0,-150,0,130,[[0,SK.b],[.6,SK.b],[1,SK.m]]);c.fill();
  c.save();face();c.clip();
  // объём: мягкая тень по дальней скуле и виску (не полосой по носу)
  softShade(c,()=>{c.beginPath();c.moveTo(150,-170);c.bezierCurveTo(70-fx*.6,-120,52-fx*.6,-20,66-fx*.4,60);c.bezierCurveTo(70,110,40,150,150,170);c.closePath();},'rgba(110,55,55,.42)',16);
  softShade(c,()=>{ell(c,-62+fx*.4,10,26,42);},'rgba(255,225,200,.18)',14); // блик на ближней скуле
  softShade(c,()=>{ell(c,fx,-36,80,18);},'rgba(100,50,50,.28)',9);           // глазницы под бровями
  c.restore();
  // глаза
  const ey=-24,ex=43,ew=24,eh=13;for(const sd of [-1,1]){const cx=fx+sd*ex*(1-sd*tw*.12),tp=eh*(1-.18*ag),ix=cx+lk[0]*8,iy=ey+lk[1]*6;
    const eye=()=>{c.beginPath();c.moveTo(cx-ew,ey+1);c.bezierCurveTo(cx-ew*.5,ey-tp,cx+ew*.5,ey-tp,cx+ew,ey+1);c.bezierCurveTo(cx+ew*.4,ey+eh*.75,cx-ew*.4,ey+eh*.75,cx-ew,ey+1);c.closePath();};
    c.save();eye();c.fillStyle='#e6dbcf';c.fill();c.clip();c.fillStyle='#5b6670';ell(c,ix,iy,11,11);c.fill();c.fillStyle='#2f383f';ell(c,ix,iy,11,11);c.globalAlpha=.4;c.fill();c.globalAlpha=1;
    c.fillStyle='#101317';ell(c,ix,iy,5,5);c.fill();c.fillStyle='rgba(255,255,255,.85)';ell(c,ix-4,iy-4,2.6,2.6);c.fill();
    c.fillStyle='rgba(70,35,30,.45)';c.beginPath();c.moveTo(cx-ew,ey+1);c.bezierCurveTo(cx-ew*.5,ey-tp,cx+ew*.5,ey-tp,cx+ew,ey+1);c.lineTo(cx+ew,ey-4+lk[1]*4);c.bezierCurveTo(cx+ew*.5,ey-tp+7,cx-ew*.5,ey-tp+7,cx-ew,ey-4+lk[1]*4);c.closePath();c.fill();c.restore();
    c.strokeStyle='#2c1b18';c.lineWidth=4.6;c.lineCap='round';c.beginPath();c.moveTo(cx-ew,ey+1);c.bezierCurveTo(cx-ew*.5,ey-tp,cx+ew*.5,ey-tp,cx+ew,ey+1);c.stroke();
    c.strokeStyle='rgba(120,70,60,.55)';c.lineWidth=2;c.beginPath();c.moveTo(cx-ew*.8,ey+5);c.quadraticCurveTo(cx,ey+eh*.85,cx+ew*.8,ey+5);c.stroke();
    c.strokeStyle='rgba(110,60,50,.4)';c.lineWidth=2.2;c.beginPath();c.moveTo(cx-ew*.85,ey-tp-3);c.quadraticCurveTo(cx,ey-tp-9,cx+ew*.85,ey-tp-3);c.stroke();
    // брови: внутренний край (к переносице) опущен от злости
    const xin=cx-sd*24,xo=cx+sd*30,by=ey-34;c.fillStyle=o.blond?'#8f6c3e':'#2e2420';c.beginPath();
    c.moveTo(xo,by-1);c.quadraticCurveTo((xo+xin)/2,by-8+4*ag,xin,by+5+11*ag);c.lineTo(xin,by+14+11*ag);c.quadraticCurveTo((xo+xin)/2,by+3+4*ag,xo,by+8);c.closePath();c.fill();}
  // нос — тень сбоку и снизу
  softShade(c,()=>{c.beginPath();c.moveTo(fx+4,-12);c.lineTo(fx+14,42);c.lineTo(fx-2,50);c.closePath();},'rgba(110,55,50,.45)',4);
  c.fillStyle='rgba(90,40,40,.5)';ell(c,fx-9,47,5,3);c.fill();ell(c,fx+11,47,5,3);c.fill();c.strokeStyle='rgba(110,55,50,.35)';c.lineWidth=2.4;c.beginPath();c.moveTo(fx-14,40);c.quadraticCurveTo(fx-18,50,fx-8,53);c.stroke();
  // рот
  const my=80,mw=28+10*mo;c.save();c.translate(fx*.9,my);
  if(mo>.05){c.fillStyle='#3a1416';c.beginPath();c.moveTo(-mw,0);c.quadraticCurveTo(0,-6,mw,0);c.quadraticCurveTo(0,12+30*mo,-mw,0);c.closePath();c.fill();
    c.fillStyle='#e9e2d8';c.beginPath();c.moveTo(-mw*.8,1);c.quadraticCurveTo(0,-3,mw*.8,1);c.lineTo(mw*.7,4+3*mo);c.quadraticCurveTo(0,2+3*mo,-mw*.7,4+3*mo);c.closePath();c.fill();}
  else{c.strokeStyle='#7a3d38';c.lineWidth=3.4;c.lineCap='round';c.beginPath();c.moveTo(-mw,2*ag);c.quadraticCurveTo(0,-2,mw,2*ag);c.stroke();}
  c.fillStyle='rgba(165,97,90,.55)';ell(c,0,12+26*mo,mw*.75,6);c.fill();c.restore();
  // волосы: Вадим — светлые, пробор, зачёс вбок
  const hc=o.blond?['#cfa86a','#9b7a45','#ecd09a']:['#2b221d','#17120f','#4a3a30'];
  c.fillStyle=hc[0];c.beginPath();c.moveTo(-104,-30);c.bezierCurveTo(-112,-120,-60,-182,8,-180);c.bezierCurveTo(78,-178,112,-120,104,-34);c.bezierCurveTo(96,-84,70,-118,40,-122);
  c.bezierCurveTo(10,-104,-40,-118,-60,-96);c.bezierCurveTo(-78,-80,-92,-60,-104,-30);c.closePath();c.fill();
  c.fillStyle=hc[1];c.beginPath();c.moveTo(60,-150);c.bezierCurveTo(98,-128,110,-80,104,-34);c.bezierCurveTo(96,-84,80,-112,52,-124);c.closePath();c.fill();
  c.strokeStyle=hc[2];c.lineWidth=5;c.lineCap='round';c.globalAlpha=.7;for(const k of [0,1,2]){c.beginPath();c.moveTo(-30+k*22,-168+k*4);c.quadraticCurveTo(20+k*20,-160,70+k*8,-118+k*6);c.stroke();}
  c.globalAlpha=1;c.restore();}
/* туловище в пиджаке; (x,y) — середина плеч, s; o.col — цвет пиджака, o.tie */
function torsoNB(c,x,y,s,o){o=o||{};const jc=o.col||['#262b36','#161a22','#3a4152'];c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle=lg(c,-260,0,260,0,[[0,jc[2]],[.45,jc[0]],[1,jc[1]]]);c.beginPath();c.moveTo(-70,-10);c.bezierCurveTo(-170,0,-235,20,-250,90);c.lineTo(-270,700);c.lineTo(270,700);c.lineTo(250,90);c.bezierCurveTo(235,20,170,0,70,-10);c.closePath();c.fill();
  c.fillStyle='#e9e6e1';c.beginPath();c.moveTo(-58,-14);c.lineTo(0,120);c.lineTo(58,-14);c.lineTo(36,-30);c.lineTo(0,40);c.lineTo(-36,-30);c.closePath();c.fill();
  c.fillStyle=o.tie||'#6e1f28';c.beginPath();c.moveTo(-14,30);c.lineTo(14,30);c.lineTo(24,260);c.lineTo(0,300);c.lineTo(-24,260);c.closePath();c.fill();
  c.fillStyle='rgba(0,0,0,.25)';c.beginPath();c.moveTo(-14,30);c.lineTo(14,30);c.lineTo(10,52);c.lineTo(-10,52);c.closePath();c.fill();
  c.fillStyle=jc[1];for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*60,-12);c.lineTo(sd*120,40);c.lineTo(sd*70,250);c.lineTo(sd*8,330);c.lineTo(sd*30,120);c.closePath();c.fill();}
  c.strokeStyle='rgba(255,225,180,.18)';c.lineWidth=3;c.beginPath();c.moveTo(-70,-10);c.bezierCurveTo(-170,0,-235,20,-250,90);c.stroke();
  c.restore();}
/* фигура в рост (мелко): h — рост, ph — фаза шага, phone — телефон у уха 0…1 */
function figNB(c,x,y,h,o){o=o||{};const u=h/7.6,ph=o.ph||0,wk=o.wk||0,sw=Math.sin(ph)*wk;c.save();c.translate(x,y);
  c.fillStyle='rgba(0,0,0,.35)';ell(c,0,0,u*1.6,u*.25);c.fill();
  const leg=(sd)=>{const a=sw*sd*.35;c.save();c.translate(sd*u*.32,-u*3.6);c.rotate(a);c.fillStyle='#1b1f27';c.fillRect(-u*.28,0,u*.56,u*3.55);c.fillStyle='#0c0d10';c.fillRect(-u*.3,u*3.45,u*.75,u*.2);c.restore();};
  leg(-1);leg(1);
  c.fillStyle='#2a303c';rr(c,-u*.95,-u*6.45,u*1.9,u*3.0,u*.5);c.fill();
  c.fillStyle='#e9e6e1';c.beginPath();c.moveTo(-u*.28,-u*6.42);c.lineTo(0,-u*5.7);c.lineTo(u*.28,-u*6.42);c.closePath();c.fill();
  const arm=(sd,up)=>{c.save();c.translate(sd*u*.85,-u*6.2);c.rotate(up?(sd>0?-2.3:2.3):-sw*sd*.3);c.fillStyle='#232833';rr(c,-u*.22,0,u*.44,u*2.6,u*.2);c.fill();c.fillStyle=SK.m;ell(c,0,u*2.7,u*.22,u*.26);c.fill();
    if(up){c.fillStyle='#111';rr(c,-u*.18,u*2.55,u*.36,u*.6,u*.08);c.fill();}c.restore();};
  arm(-1,false);arm(1,(o.phone||0)>.5);
  c.fillStyle=SK.m;rr(c,-u*.18,-u*6.75,u*.36,u*.4,u*.1);c.fill();
  c.fillStyle=SK.b;ell(c,0,-u*7.15,u*.48,u*.58);c.fill();c.fillStyle='rgba(110,55,55,.35)';ell(c,u*.18,-u*7.1,u*.28,u*.5);c.fill();
  c.fillStyle=o.blond?'#cfa86a':'#2b221d';c.beginPath();c.ellipse(-u*.05,-u*7.42,u*.5,u*.32,-.15,Math.PI,0);c.fill();
  if(o.rim){c.strokeStyle='rgba(255,210,150,.55)';c.lineWidth=Math.max(1.5,u*.08);c.beginPath();c.ellipse(0,-u*7.15,u*.5,u*.6,0,-2.6,-.6);c.stroke();}
  c.restore();}
/* кисть, держит ручки сумки (вид снаружи, тыльная сторона; большой палец за ручками — его не видно) */
function handNB(c,x,y,s,sq){c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle='#e9e6e1';rr(c,-210,-190,150,120,18);c.fill();c.fillStyle='#22262f';c.beginPath();c.moveTo(-420,-260);c.lineTo(-170,-215);c.lineTo(-160,-60);c.lineTo(-420,-10);c.closePath();c.fill();
  c.strokeStyle='rgba(255,220,170,.22)';c.lineWidth=4;c.beginPath();c.moveTo(-420,-260);c.lineTo(-170,-215);c.stroke();
  c.fillStyle=lg(c,0,-170,0,40,[[0,SK.b],[1,SK.m]]);c.beginPath();c.moveTo(-90,-170);c.bezierCurveTo(-20,-200,80,-190,130,-150);c.lineTo(150,-60);c.bezierCurveTo(120,-20,-60,-10,-110,-50);c.closePath();c.fill();
  c.strokeStyle='#0e1014';c.lineWidth=34;c.lineCap='butt';c.beginPath();c.moveTo(-135,30);c.lineTo(175,30);c.stroke();
  for(let k=0;k<4;k++){const fx=-60+k*55,fw=48-k*3,top=-70+k*6-sq*6,fl=112-k*6;c.fillStyle=lg(c,fx,top,fx,top+fl,[[0,SK.b],[.55,SK.m],[1,SK.d]]);rr(c,fx-fw/2,top,fw,fl,fw*.48);c.fill();
    c.fillStyle='rgba(80,38,34,.55)';ell(c,fx,top+fl-14,fw*.42,13);c.fill();
    c.fillStyle='rgba(255,230,205,.35)';ell(c,fx-4,top+10,fw*.32,10);c.fill();c.strokeStyle='rgba(90,45,40,.35)';c.lineWidth=2.5;c.beginPath();c.moveTo(fx-fw*.35,top+68);c.quadraticCurveTo(fx,top+74,fx+fw*.35,top+68);c.stroke();}
  c.strokeStyle=`rgba(255,230,205,${.15+.25*sq})`;c.lineWidth=4;for(let k=0;k<3;k++){c.beginPath();c.moveTo(-50+k*55,-150);c.lineTo(-35+k*55,-80);c.stroke();}
  c.restore();}
/* ---------- люди: стиль GPT (gp) — большая голова, плоский цвет, одна мягкая тень ---------- */
const GSK={b:'#f3c7a5',m:'#e3a983',d:'#c98a6a'};
function headGP(c,x,y,s,o){o=o||{};const tw=o.tw||0,fx=tw*30,mo=o.mo||0,lk=o.look||[0,0],ag=o.ang===undefined?1:o.ang;c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle=GSK.m;rr(c,-46+fx*.2,90,92,90,30);c.fill();
  for(const sd of [-1,1]){c.fillStyle=GSK.m;ell(c,sd*150,10,24,36);c.fill();}
  c.fillStyle=GSK.b;c.beginPath();c.moveTo(0,-170);c.bezierCurveTo(110,-170,158,-100,156,0);c.bezierCurveTo(154,90,90,150,0,152);c.bezierCurveTo(-90,150,-154,90,-156,0);c.bezierCurveTo(-158,-100,-110,-170,0,-170);c.closePath();c.fill();
  c.save();c.clip();c.fillStyle='rgba(205,130,100,.35)';c.beginPath();c.ellipse(150,30,90,190,0,0,TAU);c.fill();c.restore();
  c.fillStyle='rgba(240,140,130,.35)';ell(c,-88+fx,52,26,14);c.fill();ell(c,88+fx,52,26,14);c.fill();
  for(const sd of [-1,1]){const cx=fx+sd*58;c.fillStyle='#2a2522';ell(c,cx+lk[0]*6,6+lk[1]*6,17,22);c.fill();c.fillStyle='#fff';ell(c,cx+lk[0]*6-6,-2+lk[1]*6,6,7);c.fill();
    c.fillStyle='#6a4a2a';c.save();c.translate(cx,-40);c.rotate(sd*-.32*ag);rr(c,-30,-8,60,15,7);c.fill();c.restore();}
  c.fillStyle=GSK.d;ell(c,fx+4,58,9,6);c.fill();
  c.save();c.translate(fx,98);if(mo>.05){c.fillStyle='#7a2a2a';ell(c,0,4,22+6*mo,6+16*mo);c.fill();c.fillStyle='#fff';c.fillRect(-16,-4,32,6);}else{c.strokeStyle='#7a3a32';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(-18,4);c.quadraticCurveTo(0,-4*ag,18,4);c.stroke();}c.restore();
  c.fillStyle=o.blond?'#e8c27a':'#3a2a22';c.beginPath();c.moveTo(-160,-10);c.bezierCurveTo(-170,-150,-60,-215,30,-205);c.bezierCurveTo(130,-195,175,-110,160,-20);c.bezierCurveTo(140,-90,100,-120,40,-118);
  c.bezierCurveTo(0,-100,-80,-130,-110,-100);c.bezierCurveTo(-130,-80,-150,-50,-160,-10);c.closePath();c.fill();
  c.fillStyle='rgba(255,255,255,.28)';c.beginPath();c.ellipse(-30,-170,70,16,-.2,0,TAU);c.fill();c.restore();}
function torsoGP(c,x,y,s,o){o=o||{};c.save();c.translate(x,y);c.scale(s,s);c.fillStyle=o.col||'#2f3a52';c.beginPath();c.moveTo(-60,-6);c.bezierCurveTo(-150,0,-190,30,-195,100);c.lineTo(-200,520);c.lineTo(200,520);c.lineTo(195,100);c.bezierCurveTo(190,30,150,0,60,-6);c.closePath();c.fill();
  c.fillStyle='#ffffff';c.beginPath();c.moveTo(-48,-8);c.lineTo(0,90);c.lineTo(48,-8);c.closePath();c.fill();c.fillStyle=o.tie||'#b2323a';c.beginPath();c.moveTo(-12,20);c.lineTo(12,20);c.lineTo(20,190);c.lineTo(0,215);c.lineTo(-20,190);c.closePath();c.fill();
  c.fillStyle='rgba(0,0,0,.18)';for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*50,-8);c.lineTo(sd*95,40);c.lineTo(sd*20,240);c.closePath();c.fill();}c.restore();}
function figGP(c,x,y,h,o){o=o||{};const u=h/3.1,ph=o.ph||0,wk=o.wk||0,sw=Math.sin(ph)*wk;c.save();c.translate(x,y);c.fillStyle='rgba(0,0,0,.3)';ell(c,0,0,u*.7,u*.1);c.fill();
  for(const sd of [-1,1]){c.save();c.translate(sd*u*.16,-u*.9);c.rotate(sw*sd*.4);c.fillStyle='#1d2433';rr(c,-u*.11,0,u*.22,u*.9,u*.1);c.fill();c.restore();}
  c.fillStyle='#2f3a52';rr(c,-u*.42,-u*1.75,u*.84,u*.95,u*.25);c.fill();c.fillStyle='#fff';c.beginPath();c.moveTo(-u*.12,-u*1.75);c.lineTo(0,-u*1.45);c.lineTo(u*.12,-u*1.75);c.closePath();c.fill();
  for(const sd of [-1,1]){c.save();c.translate(sd*u*.4,-u*1.65);c.rotate(sd>0&&(o.phone||0)>.5?-2.4:-sw*sd*.3);c.fillStyle='#2a3449';rr(c,-u*.09,0,u*.18,u*.7,u*.09);c.fill();c.fillStyle=GSK.m;ell(c,0,u*.74,u*.1,u*.1);c.fill();c.restore();}
  headGP(c,0,-u*2.35,u/340,{blond:o.blond,tw:o.tw||0,ang:.6});c.restore();}
function handGP(c,x,y,s,sq){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle='#2f3a52';c.beginPath();c.moveTo(-420,-260);c.lineTo(-150,-210);c.lineTo(-140,-50);c.lineTo(-420,0);c.closePath();c.fill();
  c.strokeStyle='#141823';c.lineWidth=40;c.beginPath();c.moveTo(-135,10);c.lineTo(185,10);c.stroke();
  c.fillStyle='#fff';rr(c,-190,-200,90,150,30);c.fill();c.fillStyle=GSK.b;rr(c,-110,-190,270,200,90);c.fill();c.fillStyle='rgba(200,120,90,.35)';rr(c,-110,-40,270,50,25);c.fill();
  c.strokeStyle=GSK.d;c.lineWidth=7;c.lineCap='round';for(let k=0;k<3;k++){c.beginPath();c.moveTo(-30+k*60,-40-sq*6);c.lineTo(-30+k*60,10);c.stroke();}c.restore();}
const HEAD=GP?headGP:headNB,TORSO=GP?torsoGP:torsoNB,FIG=GP?figGP:figNB,HAND=GP?handGP:handNB;
/* ---------- предметы и места ---------- */
function bagShape(c,x,y,w,h){c.beginPath();c.moveTo(x-w/2+h*.35,y-h/2);c.lineTo(x+w/2-h*.35,y-h/2);c.quadraticCurveTo(x+w/2,y-h/2,x+w/2,y);c.quadraticCurveTo(x+w/2,y+h/2,x+w/2-h*.3,y+h/2);
  c.lineTo(x-w/2+h*.3,y+h/2);c.quadraticCurveTo(x-w/2,y+h/2,x-w/2,y);c.quadraticCurveTo(x-w/2,y-h/2,x-w/2+h*.35,y-h/2);c.closePath();}
function bag(c,x,y,w,h,o){o=o||{};c.save();c.translate(x,y);if(o.rot)c.rotate(o.rot);c.translate(-x,-y);
  if(!GP){c.save();c.filter='blur(14px)';c.fillStyle='rgba(0,0,0,.6)';ell(c,x,y+h*.52,w*.5,h*.12);c.fill();c.restore();}
  bagShape(c,x,y,w,h);c.fillStyle=GP?'#39425a':lg(c,x,y-h/2,x,y+h/2,[[0,'#2c313b'],[.45,'#191c23'],[1,'#0b0c10']]);c.fill();
  if(!GP){c.save();bagShape(c,x,y,w,h);c.clip();c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;for(let i=0;i<14;i++){c.beginPath();c.moveTo(x-w/2+i*w/13,y-h/2);c.quadraticCurveTo(x-w/2+i*w/13+10,y,x-w/2+i*w/13,y+h/2);c.stroke();}
    c.fillStyle=rg(c,x-w*.15,y-h*.25,0,x-w*.15,y-h*.25,w*.5,[[0,'rgba(255,255,255,.10)'],[1,'rgba(255,255,255,0)']]);c.fillRect(x-w,y-h,w*2,h*2);c.restore();}
  for(const sd of [-1,1]){c.fillStyle=GP?'#1a1e29':'#121419';ell(c,x+sd*(w/2-h*.06),y,h*.12,h*.46);c.fill();}
  c.strokeStyle=GP?'#3d4456':'#4a505c';c.lineWidth=GP?8:6;c.beginPath();c.moveTo(x-w*.42,y-h/2+6);c.lineTo(x+w*.42,y-h/2+6);c.stroke();
  if(!GP){c.strokeStyle='rgba(200,205,215,.35)';c.lineWidth=2;c.setLineDash([3,4]);c.beginPath();c.moveTo(x-w*.42,y-h/2+6);c.lineTo(x+w*.42,y-h/2+6);c.stroke();c.setLineDash([]);}
  const zx=x+w*(o.zip===undefined?.18:o.zip);c.fillStyle=GP?'#d6d9e0':lg(c,zx-10,0,zx+10,0,[[0,'#8e939c'],[.5,'#e7e9ee'],[1,'#7b8089']]);rr(c,zx-9,y-h/2+2,18,40,5);c.fill();
  if(!o.noHandles){c.strokeStyle=GP?'#141823':'#0e1014';c.lineWidth=GP?24:20;c.lineCap='round';for(const sd of [-1,1]){c.beginPath();c.moveTo(x+sd*w*.22,y-h/2+4);c.bezierCurveTo(x+sd*w*.2,y-h/2-h*.55,x-sd*w*.02,y-h/2-h*.6,x-sd*w*.06,y-h/2+4);c.stroke();}}
  c.restore();}
function street(c,t,o){o=o||{};// фасад с подъездом и козырьком (координаты кадра 1080×1920), o.dy — сдвиг
  c.save();c.translate(o.dx||0,o.dy||0);
  c.fillStyle=GP?lg(c,0,0,0,1300,[[0,'#16233a'],[1,'#22324c']]):lg(c,0,0,0,1300,[[0,'#0a0f19'],[1,'#141c29']]);c.fillRect(-400,-200,1900,1500);
  for(let r=0;r<7;r++)for(let k=0;k<8;k++){const wx=-300+k*230,wy=40+r*165,on=hsh(r*11+k*3)>.55;c.fillStyle=on?(GP?'#f2c56a':'rgba(255,196,120,.85)'):(GP?'#1b2a44':'#0d131d');rr(c,wx,wy,120,100,GP?10:3);c.fill();
    if(on&&!GP){c.fillStyle='rgba(255,180,100,.15)';c.fillRect(wx-20,wy-20,160,140);}}
  // подъезд
  const dx=540;c.fillStyle=GP?'#1a2338':'#0b0e14';c.fillRect(dx-260,760,520,560);
  c.fillStyle=GP?'#5a3a28':lg(c,dx,820,dx,1320,[[0,'#4a3122'],[1,'#22160f']]);c.fillRect(dx-130,830,260,490);
  c.fillStyle=GP?'#f7d9a0':'rgba(255,214,150,.75)';c.fillRect(dx-100,860,200,200);c.fillStyle=GP?'#5a3a28':'#2c1d14';c.fillRect(dx-4,860,8,200);
  c.fillStyle=GP?'#2a3550':'#1a1f29';c.beginPath();c.moveTo(dx-330,760);c.lineTo(dx+330,760);c.lineTo(dx+300,700);c.lineTo(dx-300,700);c.closePath();c.fill();
  // лампа под козырьком и конус
  c.fillStyle='#fff2d0';ell(c,dx,772,40,10);c.fill();
  c.save();c.globalCompositeOperation=GP?'source-over':'screen';c.fillStyle=lg(c,dx,770,dx,1400,[[0,GP?'rgba(255,230,170,.35)':'rgba(255,214,150,.42)'],[1,'rgba(255,214,150,0)']]);
  c.beginPath();c.moveTo(dx-40,775);c.lineTo(dx+40,775);c.lineTo(dx+340,1420);c.lineTo(dx-340,1420);c.closePath();c.fill();c.restore();
  // мокрый тротуар
  c.fillStyle=GP?'#2a3550':lg(c,0,1300,0,1600,[[0,'#151b26'],[1,'#07090d']]);c.fillRect(-400,1310,1900,700);
  c.save();c.globalAlpha=GP?.35:.4;c.translate(0,2620);c.scale(1,-1);c.fillStyle=GP?'#f7d9a0':'rgba(255,214,150,.6)';c.fillRect(dx-100,1560,200,200);c.restore();
  if(!GP){c.fillStyle=rg(c,dx,1330,0,dx,1330,420,[[0,'rgba(255,200,130,.28)'],[1,'rgba(255,200,130,0)']]);c.fillRect(dx-500,1300,1000,300);}
  c.restore();}
function car(c,x,y,s,o){o=o||{};const spin=o.spin||0;c.save();c.translate(x,y);c.scale(s,s);
  if(!GP){c.save();c.filter='blur(16px)';c.fillStyle='rgba(0,0,0,.7)';ell(c,0,10,430,40);c.fill();c.restore();}
  c.fillStyle=GP?'#1f2638':lg(c,0,-260,0,0,[[0,'#2c323e'],[.5,'#14171e'],[1,'#07080b']]);c.beginPath();c.moveTo(-430,-40);c.lineTo(-440,-120);c.quadraticCurveTo(-430,-150,-360,-160);
  c.lineTo(-210,-170);c.quadraticCurveTo(-140,-260,-40,-262);c.lineTo(150,-258);c.quadraticCurveTo(220,-250,280,-170);c.lineTo(400,-150);c.quadraticCurveTo(445,-140,445,-90);c.lineTo(440,-40);c.closePath();c.fill();
  c.fillStyle=GP?'#3b5577':lg(c,-150,-250,250,-170,[[0,'#1d2533'],[1,'#384458']]);c.beginPath();c.moveTo(-190,-172);c.quadraticCurveTo(-130,-246,-40,-248);c.lineTo(140,-245);c.quadraticCurveTo(200,-238,252,-172);c.closePath();c.fill();
  c.fillStyle=GP?'#1f2638':'#0b0d12';c.fillRect(30,-248,14,80);
  if(!GP){c.strokeStyle='rgba(255,220,170,.25)';c.lineWidth=3;c.beginPath();c.moveTo(-360,-160);c.lineTo(-210,-170);c.quadraticCurveTo(-140,-260,-40,-262);c.lineTo(150,-258);c.stroke();}
  // фары и стопы
  c.fillStyle=GP?'#fff4c8':'#fff6dd';rr(c,-446,-122,26,24,6);c.fill();c.fillStyle=o.brake?'#ff3030':'#9a1a1a';rr(c,420,-128,26,30,6);c.fill();
  if(o.brake&&!GP){c.fillStyle=rg(c,440,-112,0,440,-112,140,[[0,'rgba(255,40,40,.55)'],[1,'rgba(255,40,40,0)']]);c.fillRect(300,-250,300,280);}
  for(const wx of [-270,270]){c.fillStyle='#0a0b0e';ell(c,wx,-30,78,78);c.fill();c.fillStyle=GP?'#9aa3b5':'#5a606b';ell(c,wx,-30,46,46);c.fill();
    c.strokeStyle=GP?'#5d6678':'#2a2e36';c.lineWidth=8;for(let k=0;k<5;k++){const a=spin+k*TAU/5;c.beginPath();c.moveTo(wx,-30);c.lineTo(wx+Math.cos(a)*42,-30+Math.sin(a)*42);c.stroke();}
    if((o.v||0)>.3&&!GP){c.fillStyle='rgba(90,96,107,.35)';ell(c,wx,-30,46,46);c.fill();}}
  c.restore();}
function phone(c,x,y,w,u){const h=w*2.05;c.save();c.translate(x,y);
  c.fillStyle=GP?'#1a1d24':lg(c,-w/2,0,w/2,0,[[0,'#2a2d33'],[.5,'#0c0d10'],[1,'#25282e']]);rr(c,-w/2,-h/2,w,h,w*.14);c.fill();
  const sx=-w*.43,sy=-h*.36,sw=w*.86,shh=h*.72;c.fillStyle=GP?'#f2f2f5':'#e9ecf0';c.fillRect(sx,sy,sw,shh);
  c.fillStyle=GP?'#dfe3ea':'#d5d9e0';c.fillRect(sx,sy,sw,64);txt(c,'Вадим',0,sy+34,{font:'800 34px Mont',fill:'#20242c'});
  const bub=(k,right,lines,col,tc)=>{const a=B1o(inv(k,k+.12,u));if(a<=0)return;c.save();c.globalAlpha=a;const bw=sw*.9,bh=26+lines.length*36,bx=right?sx+sw-bw-16:sx+16,by=sy+90+(k>.3?170:0)+((1-a)*20);
    c.fillStyle=col;rr(c,bx,by,bw,bh,22);c.fill();lines.forEach((L,i)=>txt(c,L,bx+bw/2,by+31+i*36,{font:'700 26px Mont',fill:tc}));c.restore();};
  bub(.05,true,['Есть дело. Клуб Миши.','Вложимся по триста?'],'#3a8bf7','#fff');bub(.42,false,['Я в деле.'],'#e1e4ea','#1f232b');
  const a=B1o(inv(.72,.86,u));if(a>0){c.save();c.globalAlpha=a;const by=sy+90+400;c.fillStyle='#fff';rr(c,sx+16,by,sw-32,150,20);c.fill();c.strokeStyle='#d0d4db';c.lineWidth=3;c.stroke();
    txt(c,'ПЕРЕВОД · КЛУБ',0,by+40,{font:'700 24px Mont',fill:'#7b818c',ls:3});txt(c,'300 000 $',0,by+98,{font:'900 56px Mont',fill:'#1f232b'});c.restore();}
  if(!GP){c.fillStyle=lg(c,-w/2,-h/2,w/2,h/2,[[0,'rgba(255,255,255,.12)'],[.4,'rgba(255,255,255,0)'],[1,'rgba(255,255,255,0)']]);rr(c,-w/2,-h/2,w,h,w*.14);c.fill();}
  c.fillStyle='#000';ell(c,0,h*.43,w*.07,w*.07);c.fill();c.restore();}
/* ---------- кадры ---------- */
const SC={};
const BG=GP?'#101a2c':'#06080c';
SC.seat=(c,lt,d)=>{const u=lt/d,z=1+.14*B1io(u);c.fillStyle=BG;c.fillRect(0,0,W,H);c.save();cam(c,z,545,930);
  // заднее стекло: улица уезжает влево
  c.save();rr(c,150,250,780,390,60);c.clip();c.fillStyle=GP?lg(c,0,250,0,640,[[0,'#1d3150'],[1,'#30476b']]):lg(c,0,250,0,640,[[0,'#08101c'],[1,'#1a2333']]);c.fillRect(150,250,780,390);
  bokeh(c,lt,16,3,150,300,930,600,GP?['#f6c96b','#ff8a6a','#ffffff']:['rgba(255,190,110,.9)','rgba(255,90,70,.8)','rgba(230,235,255,.8)'],-520,{r0:14,r1:46,a:.7});
  drops(c,lt,150,250,930,640,42,5);c.restore();
  c.strokeStyle=GP?'#0b1322':'#020305';c.lineWidth=26;rr(c,150,250,780,390,60);c.stroke();
  // спинка заднего сиденья
  c.fillStyle=GP?'#2a2f3d':lg(c,0,600,0,1010,[[0,'#24262b'],[1,'#121317']]);rr(c,40,610,1000,420,70);c.fill();
  if(!GP){c.strokeStyle='rgba(0,0,0,.45)';c.lineWidth=5;for(let k=1;k<8;k++){c.beginPath();c.moveTo(40+k*125,640);c.lineTo(40+k*125,1010);c.stroke();}
    c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;for(let k=1;k<8;k++){c.beginPath();c.moveTo(46+k*125,640);c.lineTo(46+k*125,1010);c.stroke();}}
  for(const hx of [240,840]){c.fillStyle=GP?'#2a2f3d':'#1b1d22';rr(c,hx-90,520,180,130,40);c.fill();}
  // подушка сиденья
  c.fillStyle=GP?'#232836':lg(c,0,1000,0,1400,[[0,'#1d1f24'],[1,'#0a0b0d']]);c.beginPath();c.moveTo(20,1010);c.lineTo(1060,1010);c.lineTo(1120,1420);c.lineTo(-40,1420);c.closePath();c.fill();
  bag(c,545,950,560,250,{zip:.2});
  c.restore();
  bands(c,lt*1150,GP?.9:.32,0,200,W,1500);
  // передние сиденья у краёв кадра, не в фокусе
  for(const sd of [-1,1]){c.save();c.fillStyle=GP?'#0c1424':'#030405';if(!GP)c.filter='blur(6px)';c.beginPath();const x0=sd<0?-60:1140;c.moveTo(x0,1180);c.quadraticCurveTo(x0-sd*-260,1150,x0-sd*-300,1500);c.lineTo(x0-sd*-260,1950);c.lineTo(x0,1950);c.closePath();c.fill();c.restore();}};
SC.call=(c,lt,d)=>{const u=lt/d;c.fillStyle=GP?'#141d30':'#0a0b0e';c.fillRect(0,0,W,H);
  if(!GP){c.fillStyle=lg(c,0,0,W,H,[[0,'#1d1f24'],[1,'#08090b']]);c.fillRect(0,0,W,H);c.strokeStyle='rgba(0,0,0,.4)';c.lineWidth=4;for(let k=0;k<9;k++){c.beginPath();c.moveTo(k*140,0);c.lineTo(k*140-200,H);c.stroke();}}
  c.save();cam(c,1+.05*u,540,860,0,0);c.translate(540,860);c.rotate(-.06+.03*u);c.translate(-540,-860);
  if(!GP){c.save();c.filter='blur(20px)';c.fillStyle='rgba(0,0,0,.7)';rr(c,280,180,560,1180,70);c.fill();c.restore();}
  phone(c,540,770,540,u);c.restore();bands(c,lt*1150,GP?.6:.22,0,0,W,H);};
SC.wind=(c,lt,d)=>{const u=lt/d,z=1.02+.1*B1io(u);c.fillStyle=BG;c.fillRect(0,0,W,H);
  const stop=Math.min(lt,.9),pos=1150*(stop-stop*stop/1.8);   // машина тормозит и встаёт
  c.save();cam(c,z,540,980);street(c,lt,{dy:-60});
  const walk=lt>.3;FIG(c,540+Math.sin(lt*1.4)*70,1320-60,GP?300:330,{blond:1,ph:lt*5.5,wk:walk?.9:0,phone:lt>1.2?1:0,rim:1,tw:Math.cos(lt*1.4)>0?-.3:.3});
  rain(c,lt,90,11,{a:GP?.25:.3,L:60});c.restore();
  // лобовое стекло: капли, дворник, стойки, панель
  drops(c,lt,0,0,W,1300,GP?50:80,9);
  const wa=lt>1.0&&lt<1.7?Math.sin((lt-1.0)/.7*Math.PI):0;c.save();c.translate(260,1290);c.rotate(-Math.PI*.04-wa*1.25);c.fillStyle=GP?'#0b1322':'#020203';rr(c,-10,-760,20,760,8);c.fill();c.restore();
  c.fillStyle=GP?'#0b1322':'#020203';c.beginPath();c.moveTo(0,0);c.lineTo(150,0);c.lineTo(40,1300);c.lineTo(0,1300);c.closePath();c.fill();c.beginPath();c.moveTo(W,0);c.lineTo(W-150,0);c.lineTo(W-40,1300);c.lineTo(W,1300);c.closePath();c.fill();
  c.fillStyle=GP?'#0e1628':lg(c,0,1270,0,1920,[[0,'#121418'],[1,'#030304']]);c.beginPath();c.moveTo(0,1290);c.quadraticCurveTo(540,1230,W,1290);c.lineTo(W,H);c.lineTo(0,H);c.closePath();c.fill();
  bands(c,pos,GP?.8:.3,0,1230,W,H);
  // подпись: кто это
  const la=B1o(inv(.55,.85,lt))*(1-inv(2.6,3,lt));if(la>0){c.save();c.globalAlpha=la;const fx=(540+Math.sin(lt*1.4)*70-540)*z+540,fy=(1260-60-330-980)*z+960;
    if(GP){c.fillStyle='rgba(10,16,28,.85)';rr(c,fx+60,fy-110,300,96,20);c.fill();txt(c,'ВАДИМ',fx+210,fy-82,{font:'700 34px Osw',fill:'#ffd23a',ls:2});txt(c,'ЛУЧШИЙ ДРУГ',fx+210,fy-42,{font:'600 22px JBM',fill:'#c9d2e0',ls:2});}
    else{c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=2;c.beginPath();c.moveTo(fx+20,fy+30);c.lineTo(fx+90,fy-60);c.lineTo(fx+330,fy-60);c.stroke();txt(c,'ВАДИМ',fx+96,fy-92,{font:'800 38px Mont',fill:'#fff',align:'left',ls:4});
      txt(c,'лучший друг',fx+98,fy-30,{font:'600 30px Mont',fill:'rgba(230,235,245,.8)',align:'left'});}c.restore();}};
const talk=(lt,a,b)=>lt<a||lt>b?0:Math.max(0,Math.abs(Math.sin(lt*13.1)*.6+Math.sin(lt*7.3)*.4));
function vadimMid(c,lt,x,y,s,o){o=o||{};// Вадим по пояс: кричит, на «втянул» тычет пальцем в тебя
  const pt=o.point||0,jab=Math.sin(lt*9)*.5+.5;
  TORSO(c,x,y+(GP?150:175)*s,s*(GP?1.08:1),{col:GP?'#30405e':['#2a3040','#171b25','#414a5e']});
  // рука к тебе: плечо → локоть → кисть, палец указывает влево-вниз
  if(pt>0){const sx=x-(GP?165:190)*s,sy=y+(GP?240:250)*s,hx=x-(GP?260:270)*s-26*jab*s*pt,hy=y+(GP?200:175)*s+8*jab*s,ex=x-(GP?215:235)*s,ey=y+(GP?360:385)*s;
    c.save();c.globalAlpha=Math.min(1,pt*2);c.strokeStyle=GP?'#2a3852':'#232937';c.lineCap='round';c.lineJoin='round';c.lineWidth=(GP?78:72)*s;c.beginPath();c.moveTo(sx,sy);c.lineTo(ex,ey);c.lineTo(hx+30*s,hy);c.stroke();
    c.fillStyle='#e9e6e1';ell(c,hx+34*s,hy,16*s,30*s);c.fill();
    const sk=GP?GSK:SK;c.fillStyle=sk.b;ell(c,hx,hy,32*s,26*s);c.fill();c.fillStyle=sk.m;rr(c,hx-76*s,hy-11*s,60*s,20*s,10*s);c.fill();   // указательный палец
    c.fillStyle=sk.m;ell(c,hx-6*s,hy-22*s,15*s,10*s);c.fill();   // большой палец сверху, к нам
    if(!GP){c.fillStyle='rgba(110,55,55,.35)';ell(c,hx+6*s,hy+10*s,24*s,12*s);c.fill();}c.restore();}
  HEAD(c,x,y,s*(GP?1:1),{blond:1,tw:o.tw===undefined?-.3:o.tw,mo:o.mo||0,look:o.look||[-.5,.15],ang:o.ang===undefined?1:o.ang});}
function maxBack(c,x,y,s,o){o=o||{};c.save();if(!GP)c.filter='blur(5px)';c.translate(x,y);c.scale(s,s);
  c.fillStyle=GP?'#202a40':'#0c0e13';c.beginPath();c.moveTo(-380,260);c.bezierCurveTo(-330,160,-200,120,-90,110);c.lineTo(90,110);c.bezierCurveTo(200,120,340,170,380,270);c.lineTo(420,1300);c.lineTo(-420,1300);c.closePath();c.fill();
  c.fillStyle=GP?'#cf9d7d':'#5a3c33';c.fillRect(-60,40,120,90);
  if(GP){c.fillStyle='#2a1f1a';ell(c,0,-60,150,150);c.fill();c.fillStyle=GSK.m;ell(c,-150,-30,22,34);c.fill();ell(c,150,-30,22,34);c.fill();}
  else{c.fillStyle='#4a3229';ell(c,-118,-20,16,30);c.fill();ell(c,118,-20,16,30);c.fill();c.fillStyle='#120e0c';c.beginPath();c.ellipse(0,-50,112,132,0,0,TAU);c.fill();
    c.strokeStyle='rgba(255,205,140,.55)';c.lineWidth=5;c.beginPath();c.ellipse(0,-50,112,132,0,-2.4,-.9);c.stroke();c.beginPath();c.moveTo(90,110);c.bezierCurveTo(200,120,340,170,380,270);c.stroke();}
  c.restore();}
SC.yell=(c,lt,d)=>{const u=lt/d,z=1.04+.12*B1io(u);c.fillStyle=BG;c.fillRect(0,0,W,H);c.save();cam(c,z,600,820);
  c.save();c.translate(-120,-140);c.scale(1.35,1.35);c.translate(-140,-60);if(!GP)c.filter='blur(3px)';street(c,lt,{});c.restore();
  rain(c,lt,70,21,{a:GP?.2:.25,L:50});
  const pt=B1o(inv(1.4,1.9,lt)),mo=talk(lt,.1,4.5)*(.6+.4*inv(.8,1.4,lt));
  vadimMid(c,lt,660,640,GP?.95:1.05,{point:pt,mo,look:[-.55,.2],tw:-.3});
  rain(c,lt,50,23,{a:GP?.3:.4,L:110,w:3});
  maxBack(c,190,880,GP?1.05:1.15,{});c.restore();};
SC.shake=(c,lt,d)=>{const u=lt/d;c.fillStyle=BG;c.fillRect(0,0,W,H);
  const sh=[.3,.85,1.4].reduce((a,k)=>a+Math.exp(-Math.max(0,lt-k)*9)*(lt>k?1:0)*Math.sin((lt-k)*40),0);
  c.save();cam(c,1.05+.05*u,560,760);
  c.save();c.translate(-200,-260);c.scale(1.6,1.6);c.translate(-150,-100);if(!GP)c.filter='blur(6px)';street(c,lt,{});c.restore();
  const down=B1o(inv(.35,.75,lt));vadimMid(c,lt,720,420,GP?1.05:1.2,{point:0,mo:talk(lt,0,.4),look:[-.3,lerp(.2,1,down)],tw:-.25,ang:lerp(1,.4,down)});
  rain(c,lt,60,31,{a:GP?.25:.35,L:90,w:2.5});
  bag(c,520,1080+sh*16,640,290,{rot:sh*.07,noHandles:true,zip:-.1});
  c.strokeStyle=GP?'#141823':'#0e1014';c.lineWidth=GP?26:22;c.lineCap='round';for(const sd of [-1,1]){const ex=560+(sd<0?-135:175)*(GP?.42:.46),ey=800+30*(GP?.42:.46)+sh*8;c.beginPath();c.moveTo(520+sd*130,950+sh*16);c.quadraticCurveTo(520+sd*120,860+sh*12,ex,ey);c.stroke();}
  HAND(c,560,800+sh*8,GP?.42:.46,0);c.restore();};
SC.grip=(c,lt,d)=>{const u=lt/d;c.fillStyle=BG;c.fillRect(0,0,W,H);const sq=B1o(inv(.6,1.1,lt)),pull=B1io(inv(1.7,3.2,lt));
  c.save();cam(c,1.0+.06*u,540,860);
  c.save();if(!GP)c.filter='blur(14px)';c.translate(-100,-200);c.scale(1.5,1.5);c.translate(-100,-80);street(c,lt,{});c.restore();
  c.save();if(!GP)c.filter='blur(10px)';vadimMid(c,lt,700,420,GP?1.1:1.25,{point:.0,mo:talk(lt,0,3.4),look:[-.4,.1],tw:-.3});c.restore();
  c.save();c.translate(-pull*260,pull*420);
  c.strokeStyle=GP?'#141823':'#0e1014';c.lineWidth=GP?60:52;c.lineCap='round';const hs=GP?1.0:1.1;c.beginPath();c.moveTo(470,1225);c.quadraticCurveTo(445,1060,600-135*hs,880+30*hs);c.stroke();c.beginPath();c.moveTo(700,1225);c.quadraticCurveTo(760,1060,600+175*hs,880+30*hs);c.stroke();
  bag(c,580,1420,900,420,{noHandles:true,zip:.1});HAND(c,600,880,GP?1.0:1.1,sq);c.restore();
  rain(c,lt,40,41,{a:GP?.25:.3,L:120,w:3});c.restore();};
SC.drive=(c,lt,d)=>{const u=lt/d;c.fillStyle=BG;c.fillRect(0,0,W,H);const go=Math.max(0,lt-.35),dx=go*go*190,v=Math.min(1,go*1.2),pan=Math.min(dx,260)*.4;
  c.save();cam(c,1.08,540+0*u,980,pan,0);
  c.save();c.translate(260,-80);street(c,lt,{});c.restore();
  FIG(c,800,1300,GP?260:280,{blond:1,ph:0,wk:0,rim:1,tw:-.4});
  car(c,520-dx,1390,GP?.95:1,{spin:-dx/80,brake:lt<.6,v});
  if(go>0&&!GP){c.save();c.globalCompositeOperation='screen';for(let k=0;k<14;k++){const r=hsh(k*3.7)*1;c.fillStyle=`rgba(200,215,235,${.25*v})`;ell(c,520-dx+290+r*120+(lt*400%80),1370-r*70,8+r*14,4+r*6);c.fill();}c.restore();}
  rain(c,lt,90,51,{a:GP?.25:.35,L:80});c.restore();};
SC.mirror=(c,lt,d)=>{const u=lt/d;c.fillStyle=GP?'#0d1626':'#050608';c.fillRect(0,0,W,H);
  // боковое стекло: улица уезжает
  c.save();c.beginPath();c.rect(0,180,W,1180);c.clip();c.fillStyle=GP?'#1a2a46':'#0a0f18';c.fillRect(0,180,W,1180);
  bokeh(c,lt,18,61,0,300,W,1250,GP?['#f6c96b','#ffffff']:['rgba(255,190,110,.9)','rgba(230,235,255,.8)'],-900,{r0:20,r1:70,a:.6});drops(c,lt,0,180,W,1360,70,13);c.restore();
  // зеркало
  const mx=600,my=860;c.save();c.translate(mx,my);c.rotate(-.05);c.fillStyle=GP?'#1a2134':'#0b0c0f';rr(c,-370,-245,720,490,160);c.fill();
  rr(c,-340,-220,660,440,140);c.clip();
  const k=.95-.5*B1o(inv(0,3.6,lt));c.save();if(!GP)c.filter='brightness(1.45) saturate(1.1)';c.translate(0,20);c.scale(-k,k);c.translate(-540,-1060);street(c,lt,{});FIG(c,540,1310,GP?280:310,{blond:1,rim:1});c.restore();
  c.fillStyle=GP?'rgba(20,30,50,.12)':'rgba(10,14,22,.12)';c.fillRect(-320,-200,640,420);
  if(!GP){c.fillStyle=lg(c,-300,-185,280,185,[[0,'rgba(255,255,255,.14)'],[.35,'rgba(255,255,255,0)']]);c.fillRect(-300,-185,580,370);}c.restore();
  // рама двери и полосы света
  c.fillStyle=GP?'#0b1322':'#020203';c.fillRect(0,1360,W,560);c.fillRect(0,0,W,190);
  bands(c,lt*1300,GP?.8:.3,0,0,W,H);
  const k2=inv(26.9-25.6,27.6-25.6,lt);if(k2>0){c.fillStyle=`rgba(0,0,0,${.35*k2})`;c.fillRect(0,0,W,H);}};
/* ---------- субтитры, HUD ---------- */
/* субтитр: слова загораются по черновому времени; длинная фраза — в две строки */
function subLines(c,ws,maxW){const sp=c.measureText(' ').width,wd=ws.map(w=>c.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);
  if(tot<=maxW)return [[0,ws.length]];let best=1,bd=1e9;for(let k=1;k<ws.length;k++){const a=wd.slice(0,k).reduce((x,y)=>x+y,0)+sp*(k-1),b=tot-a-sp;const d=Math.max(a,b);if(d<bd){bd=d;best=k;}}return [[0,best],[best,ws.length]];}
function subsDraw(c,t,gp){const S=SUB.filter(s=>t>=s[0]-.03&&t<s[1]+.12).pop();if(!S)return;const lt=t-S[0],dur=S[1]-S[0],raw=S[2].split(' '),ws=gp?raw.map(w=>w.toUpperCase()):raw,
  keys=gp?S[3].map(k=>k.toUpperCase()):S[3],n=ws.length,sc=gp?1:1+.06*Math.exp(-lt*18),fs=gp?80:74,lh=fs*1.12;
  c.save();c.font=gp?`700 ${fs}px Osw`:(S[4]?'italic 800 ':'900 ')+fs+'px Mont';c.textBaseline='middle';const LN=subLines(c,ws,900),sp=c.measureText(' ').width;
  c.translate(540,gp?1170:1330);c.scale(sc,sc);
  LN.forEach(([a,b],li)=>{const part=ws.slice(a,b),w=part.reduce((x,y)=>x+c.measureText(y).width,0)+sp*(part.length-1);let x=-w/2;const y=(li-(LN.length-1)/2)*lh;
    part.forEach((wd,j)=>{const idx=a+j,on=lt>=dur*(idx/n)-.02,ww=c.measureText(wd).width,key=keys.includes(wd);
      if(gp){c.globalAlpha=on?1:0;c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=14;c.fillStyle=key?'#ffd23a':'#ffffff';c.fillText(wd,x,y);}
      else{c.globalAlpha=1;c.lineJoin='round';c.lineWidth=10;c.strokeStyle='rgba(0,0,0,.55)';c.strokeText(wd,x,y);c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=18;
        c.fillStyle=!on?'rgba(205,210,218,.55)':key?'#ffd23f':'#ffffff';c.fillText(wd,x,y);c.shadowBlur=0;}
      x+=ww+sp;});});c.restore();}
const subsNB=(c,t)=>subsDraw(c,t,false),subsGP=(c,t)=>subsDraw(c,t,true);
function hudGP(c,t){c.save();txt(c,'● МОСКВА · НОЧЬ',60,92,{font:'600 26px JBM',fill:'rgba(235,240,250,.85)',align:'left',ls:2});c.fillStyle='#ff3b3b';ell(c,67,92,7,7);c.fill();
  txt(c,'2012',1020,92,{font:'600 26px JBM',fill:'rgba(235,240,250,.85)',align:'right',ls:2});
  txt(c,'СУМКА',60,1720,{font:'600 22px JBM',fill:'rgba(235,240,250,.75)',align:'left',ls:3});
  for(let k=0;k<6;k++){c.fillStyle=k<1+Math.floor(t/5)?'#ffd23a':'rgba(255,255,255,.25)';c.fillRect(60+k*160,1752,140,5);}c.restore();}
/* ---------- монтаж ---------- */
CLIP.init=async()=>{};
CLIP.draw=(c,t,i)=>{let k=SH.findIndex(s=>t>=s[1]&&t<s[2]);if(k<0)k=t<0?0:SH.length-1;const [nm,a,b]=SH[k],lt=t-a;
  reset(OX);OX.clearRect(0,0,W,H);SC[nm](OX,lt,b-a);
  const cut=lt<.14&&k>0?1-lt/.14:0;c.drawImage(OFF,0,0);
  if(cut>0){c.save();c.globalAlpha=.22*cut;const dir=k%2?1:-1;for(let j=1;j<6;j++)c.drawImage(OFF,dir*j*28*cut,0);c.restore();}
  if(!GP){grain(c,i,.07);vig(c,.55,.3);}
  if(GP)hudGP(c,t);
  (GP?subsGP:subsNB)(c,t);
  if(t<.25){c.fillStyle=`rgba(0,0,0,${1-t/.25})`;c.fillRect(0,0,W,H);}};
