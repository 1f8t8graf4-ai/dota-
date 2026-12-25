"use strict";
/* «Александр» v5 — лист основ. node render.mjs alx5t <cloth|…> <папка> shots t1,t2,… ; ролик: N=… node render.mjs alx5t <стиль> out.mp4 */
CLIP.init=async()=>{};
const PXM=420/1.8; // пикселей на метр при s=1 (рост 1,8 м = 420 px)
CLIP.draw=(c,t)=>{reset(c);const k=Q.get('style');
  if(k==='cloth')clothTest(c,t);
  if(k==='men')menTest(c,t);
  if(k==='faces')facesTest(c,t);
  if(k==='heads')headsTest(c,t);
  if(k==='horse')horseTest(c,t);
  if(k==='hgal')horseGait(c,t,1);
  if(k==='alex4')alex4Test(c,t);
  if(k==='eleph')elephTest(c,t);
  if(k==='ewalk'){setL(-.7,-.45,'#ffc890','#2a1432');const hy=600,EP=epWalk(t),kk=190;sky3(c,t,{hy,sx:300});ground3(c,t,{hy,sx:300,g:gcam({hy})});
    c.save();for(let i=0;i<40;i++){const gx=((i*137-t*EP.v*kk)%1400+1400)%1400-160,gy=1420+((i*53)%300);c.fillStyle=rgba('#3a1a10',.35);c.beginPath();c.ellipse(gx,gy,10+(i%5)*4,3,0,0,TAU);c.fill();}c.restore();
    elephant5(c,560,1450,kk,0,EP,{t,tower:1,dust:1});vig3(c,.5);}
  if(k==='hwalk')horseGait(c,t,0);
  if(k==='face2'){setL(.7,-.5,'#ffd8a8','#2a1432');const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#24324e');g.addColorStop(.5,'#1a2440');g.addColorStop(1,'#141a30');c.fillStyle=g;c.fillRect(0,0,W,H);
    c.save();c.beginPath();c.rect(0,0,W,958);c.clip();bust5(c,540,330,440,t,{skin:'#e3ad80',hair:'#c98f4c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.2,ph:1,blink:0,fade:false});c.restore();
    c.fillStyle=rgba('#000000',.35);c.fillRect(0,958,W,4);
    c.save();c.beginPath();c.rect(0,962,W,958);c.clip();bust5(c,540,1300,430,t,{skin:'#c99064',hair:'#1a100a',beard:'#1a100a',crown:1,body:'robe',robe:'#5a2a7a',trim:'#d6a43a',eyeC:'#3a2416',stern:.3,ph:2,blink:0,fade:false});c.restore();}
  if(k==='cmpface'){setL(.7,-.5,'#ffd8a8','#2a1432');c.fillStyle='#1c2a4a';c.fillRect(0,0,W,H);
    bust5(c,300,520,430,t,{skin:'#e3ad80',hair:'#c98f4c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.2,ph:1,blink:0});
    bust5(c,800,560,400,t,{skin:'#c99064',hair:'#1a100a',beard:'#1a100a',crown:1,body:'robe',robe:'#5a2a7a',trim:'#d6a43a',eyeC:'#3a2416',stern:.3,ph:2,blink:0});
    bust5(c,300,1420,430,t,{yaw:.62,bodyYaw:.62,skin:'#e3ad80',hair:'#c98f4c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.2,ph:3,blink:0});
    bust5(c,800,1420,430,t,{yaw:Math.PI/2,bodyYaw:Math.PI/2,skin:'#e3ad80',hair:'#c98f4c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.2,ph:4,blink:0});}
  if(k==='heye'){setL(-.7,-.45,'#ffc890','#2a1432');c.fillStyle='#7a4a3a';c.fillRect(0,0,W,H);horse5(c,-120,1230,560,0,hpStand(),{t});horse5(c,-60,1960,430,0,hpGallop(t),{t,speed:9});}
  if(k==='hdbg'){setL(-.7,-.45,'#ffc890','#2a1432');c.fillStyle='#806050';c.fillRect(0,0,W,H);horse5(c,420,1200,380,0,hpStand(),{t,dbg:1});}};

/* ---------- проверка ткани: идёт, скачет, флаг ---------- */
function clothTest(c,t){setL(.8,-.3,'#ffcf8a','#2c1236');const hy=760;sky3(c,t,{hy,sx:860});ground3(c,t,{hy,sx:860,g:gcam({hy})});
  // 1) идёт вправо, ветер слабый навстречу
  {const s=1,k=PXM*s,floor=1080,v=95,WP=poseWalk(t,{s,x0:120,v,floor,T:.95});const sh=add(WP.pel,dirA(Math.PI-WP.lean,(MB.torso-8)*s));
    const body=tt=>{const P=poseWalk(tt,{s,x0:120,v,floor,T:.95}),S2=add(P.pel,dirA(Math.PI-P.lean,(MB.torso-8)*s));return {sh:[S2[0]/k,S2[1]/k,0],pel:[P.pel[0]/k,P.pel[1]/k,0],fwd:1,half:.19,r:.16};};
    const sp=clothSpecCape(body,{L:1.0,W:.85,sig:'walk',wind:windGust(1.6,[-1,0,0])});const S=clothAt('walk',t,sp),o={ox:0,oy:0,s:k,yaw:.35,col:'#a3121f',trim:'#e0b04a',rim:'#ffb070',light:[-.2,-.8,.55]};
    clothDraw(c,S,Object.assign({pass:'back',zcut:.05},o));man3(c,WP,s,Object.assign({},COS.alexH,{t}));clothDraw(c,S,Object.assign({pass:'front',zcut:.05},o));}
  // 2) всадник на скаку: камера едет с ним, мир — 9 м/с
  {const k=PXM*.9,vx=9,bx=640,by=1500,f=2.3,body=tt=>{const ph=TAU*f*tt,bob=.05*Math.sin(ph),pit=.04*Math.sin(ph+1);return {sh:[vx*tt,by/k-1.02+bob,0],pel:[vx*tt-.06,by/k-.45+bob,0],fwd:1,half:.19,r:.16};};
    const horseCap=tt=>{const ph=TAU*f*tt,bob=.04*Math.sin(ph);return [{a:[vx*tt+.55,by/k-.2+bob,0],b:[vx*tt-.75,by/k-.25+bob,0],r:.36}];};
    const sp=clothSpecCape(body,{L:1.05,W:.9,sig:'ride',caps:horseCap,wind:windGust(1.2,[1,0,0])});const S=clothAt('ride',t,sp);
    const o={ox:bx,oy:0,s:k,yaw:.45,pitch:.38,cx:vx*t,col:'#a3121f',trim:'#e0b04a',rim:'#ffb070',light:[-.2,-.8,.55]};
    c.fillStyle='#2a1a1e';const B=body(t),hx=bx+(B.sh[0]-vx*t)*k,hy2=B.sh[1]*k;
    c.save();c.globalAlpha=.9;c.beginPath();c.ellipse(hx+10,hy2+330,190,70,0,0,TAU);c.fill();c.restore();
    clothDraw(c,S,Object.assign({pass:'back',zcut:.05},o));
    c.fillStyle='#e9dccb';c.beginPath();c.ellipse(hx+6,hy2+60,26,62,.15,0,TAU);c.fill();c.fillStyle='#e0ac7a';c.beginPath();c.arc(hx+16,hy2-24,24,0,TAU);c.fill();
    clothDraw(c,S,Object.assign({pass:'front',zcut:.05},o));}
  // 3) флаг на древке, ветер вправо с порывами
  {const k=PXM*.8,px=860,top=[px/k,820/k,0],bot=[px/k,(820+130)/k,0];c.strokeStyle='#3a2216';c.lineWidth=7;c.beginPath();c.moveTo(px,800);c.lineTo(px,1250);c.stroke();
    const sp=clothSpecFlag(top,bot,{W:.95,sig:'flag',v:6.5,dir:-1});const S=clothAt('flag',t,sp);clothDraw(c,S,{ox:0,oy:0,s:k,yaw:.2,col:'#8a1420',trim:'#e0b04a',trimSides:1,rim:'#ffb070',light:[-.2,-.8,.6],flip:1});}
  vig3(c,.8);}

/* ---------- люди: ракурсы и размеры ---------- */
function menTest(c,t){setL(.7,-.45,'#ffd2a0','#2a1432');const hy=520;sky3(c,t,{hy,sx:860});ground3(c,t,{hy,sx:860,g:gcam({hy})});
  const big=470/1.78;// рост 470 px
  const yaws=[0,-.6,-Math.PI/2,Math.PI*.5];
  // ряд 1: Александр в четырёх ракурсах, крупно
  yaws.forEach((yw,i)=>{const P=p5stand({});man5(c,140+i*270,1040,big*.95,yw,P,COS5.alex,{t,ph:i});});
  // ряд 2: македонец с копьём и щитом (идёт), перс, египтянин, полководец
  const k2=330/1.78,W2=p5walk(t,{v:1.2});
  man5(c,140,1480,k2,0,Object.assign(W2,{handR:[.32,-1.02,.18],elbR:[-.4,.4,.6]}),COS5.mac,{weapon:{type:'spear',hand:'R',dir:[.12,-1,0],l:3.8}});
  man5(c,400,1480,k2,-.5,p5stand({handR:[.26,-1.0,.22]}),COS5.pers,{weapon:{type:'spear',hand:'R',dir:[.05,-1,0],l:2.3}});
  man5(c,660,1480,k2,-.9,p5kneel(1,{bow:.5}),COS5.egy,{});
  man5(c,900,1480,k2,-Math.PI/2+.25,p5stand({}),COS5.gen,{});
  // ряд 3: мелко — строй, все разные: рост, шаг, наклон копья, поворот
  for(let i=0;i<9;i++){const h=1+(H1(i*4.7)-.5)*.12,k3=(140-i*6)*h/1.78,x=80+i*110,yaw=-.35+H1(i*3.1)*.5,C=i%3===2?COS5.gen:COS5.mac,walk=H1(i*9.1)>.5;
    const P=walk?p5walk(t+H1(i)*2,{v:1.1+.3*H1(i*2.2)}):p5stand({st:.06+.06*H1(i*1.3),lean:.01+.04*H1(i*6.1)});P.handR=[.24+.08*H1(i*2.9),-1.0,.2];P.elbR=[-.4,.4,.6];
    man5(c,x,1860,k3,yaw,P,C,{weapon:{type:'spear',hand:'R',dir:[.02+.16*(H1(i*5.3)-.3),-1,0],l:3.4+.6*H1(i*7.7)}});}
  vig3(c,.6);}

/* ---------- лица крупно ---------- */
function facesTest(c,t){setL(.75,-.5,'#ffd8a8','#2a1432');c.fillStyle='#1a1424';c.fillRect(0,0,W,H);
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2a1c34');g.addColorStop(1,'#120c18');c.fillStyle=g;c.fillRect(0,0,W,H);
  const S=230;
  bust5(c,270,330,S,t,{yaw:.32,helm:1,skin:'#e3ad80',hair:'#e2b04c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',cloak:'#a3121f',stern:.4,ph:1});
  bust5(c,800,330,S,t,{yaw:-.2,skin:'#e6b08a',hair:'#d9a640',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',shock:cl((t-.6)*2,0,1),ph:2});
  bust5(c,270,900,S,t,{yaw:.25,skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',crown:1,body:'robe',robe:'#6a2a6a',trim:'#d6a43a',eyeC:'#3a2416',stern:.5,ph:3});
  bust5(c,800,900,S,t,{yaw:-.15,skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',crown:1,body:'robe',robe:'#6a2a6a',trim:'#d6a43a',eyeC:'#3a2416',fear:1,pale:.55,look:[Math.sin(t*5)*.7,0],tilt:Math.sin(t*37)*.012,ph:4});
  bust5(c,270,1470,S,t,{yaw:.45,tilt:.1,skin:'#d8a274',hair:'#4a3020',beard:'#3a2416',body:'cuir',scale:1,cuir:'#b89a6a',worry:.8,pale:.4,whisper:1,look:[.8,.1],ph:5});
  bust5(c,800,1470,S,t,{yaw:-.25,pitch:.08,skin:'#d4a070',hair:'#2a1a12',hairStyle:'short',fringe:1,laurel:1,body:'toga',sad:1,wet:1,tear:cl(t/2,0,1),tearSide:-1,eyeC:'#3a2416',ph:6});
  vig3(c,.6);}

/* ---------- голова, шея и плечи в четырёх ракурсах (как просил Gemini) ---------- */
function headsTest(c,t){setL(.7,-.5,'#ffd8a8','#2a1432');const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#3a2440');g.addColorStop(1,'#140c18');c.fillStyle=g;c.fillRect(0,0,W,H);
  const S=190,Y=[330,830,1380],yaws=[Math.PI/2,.62,0,Math.PI];
  const A={helm:1,skin:'#e3ad80',hair:'#e2b04c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.3};
  yaws.forEach((yw,i)=>{const x=150+i*260;bust5(c,x,Y[0],S*.82,t,Object.assign({},A,{yaw:yw,bodyYaw:yw,ph:i}));});
  const B={skin:'#e3ad80',hair:'#d9a640',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino'};
  yaws.forEach((yw,i)=>{const x=150+i*260;bust5(c,x,Y[1],S*.82,t,Object.assign({},B,{yaw:yw,bodyYaw:yw,ph:i+4}));});
  const D={skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',crown:1,body:'robe',robe:'#6a2a6a',trim:'#d6a43a',eyeC:'#3a2416',hairStyle:'persian'};
  yaws.forEach((yw,i)=>{const x=150+i*260;bust5(c,x,Y[2],S*.82,t,Object.assign({},D,{yaw:yw,bodyYaw:yw,ph:i+8}));});
  vig3(c,.5);}

/* ---------- конь: ракурсы и позы; аллюры — по одному коню в кадре (чистые ячейки листа) ---------- */
function horseTest(c,t){setL(-.7,-.45,'#ffc890','#2a1432');const hy=520;sky3(c,t,{hy,sx:300});ground3(c,t,{hy,sx:300,g:gcam({hy})});
  const k=300/1.5;
  horse5(c,300,860,k*.95,0,hpStand(),{t});
  horse5(c,830,860,k*.8,-Math.PI/2+.35,hpStand({neck:.05}),{t});
  horse5(c,330,1840,k*.9,0,hpRear(cl(t/1.2,0,1)),{t});
  horse5(c,820,1840,k*.8,-Math.PI/2,hpStand(),{t});
  horse5(c,560,1340,k*.75,Math.PI/2-.4,hpStand({head:.1}),{t});
  vig3(c,.6);}
// один конь по центру, камера едет с ним: style hgal | hwalk
function horseGait(c,t,gal){setL(-.7,-.45,'#ffc890','#2a1432');const hy=640,v=gal?9:1.6;c.save();sky3(c,t,{hy,sx:300});c.restore();
  // земля бежит назад — видно скорость
  ground3(c,t,{hy,sx:300,g:gcam({hy})});c.save();for(let i=0;i<40;i++){const gx=((i*137-t*v*190)%1400+1400)%1400-160,gy=1250+((i*53)%330);c.fillStyle=rgba('#3a1a10',.35);c.beginPath();c.ellipse(gx,gy,10+(i%5)*4,3,0,0,TAU);c.fill();}c.restore();
  horse5(c,560,1300,250,0,gal?hpGallop(t):hpWalk(t),{t,speed:v});vig3(c,.5);}

/* ---------- Александр: четыре ракурса в рост и голова крупно — матовое 2D ---------- */
function alex4Test(c,t){setL(.7,-.45,'#ffd8a8','#2a1432');const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#5a3a4a');g.addColorStop(.55,'#2a1a28');g.addColorStop(1,'#140c16');c.fillStyle=g;c.fillRect(0,0,W,H);
  c.fillStyle=rgba('#000000',.25);c.fillRect(0,1080,W,4);
  const yaws=[0,-.62,-Math.PI/2,Math.PI/2],big=640/1.78,lbl=['профиль','три четверти','анфас','спина'];
  yaws.forEach((yw,i)=>{man5(c,140+i*268,1000,big,yw,p5stand({}),COS5.alex,{t,ph:i});});
  const A={helm:1,skin:'#e3ad80',hair:'#e2b04c',hairStyle:'anastole',eyeC:'#3b5fa8',body:'lino',stern:.3};
  [Math.PI/2,.62,0,Math.PI].forEach((yw,i)=>{bust5(c,140+i*268,1330,168,t,Object.assign({},A,{yaw:yw,bodyYaw:yw,ph:i}));});
  c.save();font(c,{f:'O',w:600,s:30,ls:2});c.textAlign='center';c.fillStyle=rgba('#f2e2c8',.7);lbl.forEach((s,i)=>c.fillText(s.toUpperCase(),140+i*268,1860));c.restore();
  vig3(c,.45);}

/* ---------- боевой слон: ракурсы и ход ---------- */
function elephTest(c,t){setL(-.7,-.45,'#ffc890','#2a1432');const hy=520;sky3(c,t,{hy,sx:300});ground3(c,t,{hy,sx:300,g:gcam({hy})});
  const k=118;
  elephant5(c,330,1000,k,0,epWalk(t),{t,tower:1,dust:1});
  elephant5(c,860,1000,k*.8,-Math.PI/2+.4,epStand(),{t,tower:1});
  elephant5(c,290,1760,k*.9,-Math.PI/2,epWalk(t+.5),{t,tower:1,dust:1});
  elephant5(c,790,1760,k*.85,Math.PI/2-.45,epStand({trunk:.3,curl:.8}),{t,tower:1});
  vig3(c,.6);}
