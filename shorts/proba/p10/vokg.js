// «Духless» — вокзал, вариант 4 (09.12; Андрей: «попробуй сделать ещё как Gemini говорит»):
// Юля и Макс — ровно те куклы из g3.js (лист «3 гота»): та же геометрия лица, глаз, волос, парки и костюма.
// Убрано только: румянец, язык. Свет — ночной: куклы приглушены холодным, тёплый контровой от окон вагона.
// Сидят на скамейке у вагона (ноги сидя — в том же стиле: шарнирные трубки с контуром), потом Юля крупно.
//   ролик: N=150 NW=4 node render.mjs vokg - out.mp4      кадры: node render.mjs vokg - <папка> shots 1,3.5
const YU0=Object.assign({},YU,{blush:0}),MX0=Object.assign({},MX,{blush:0});
function legsSit(c,x,y,s,P,mx){// бёдра к нам (короткие), голени вниз, обувь как у куклы
  c.save();c.translate(x,y);c.scale(s,s);c.lineJoin='round';c.lineCap='round';const lw=Math.max(.24,2.7/s);
  const col=mx?P.suit:P.jeans;
  for(const sx of [-1,1]){limb(c,[[sx*4.2,-40],[sx*4.1,-22]],[mx?6.2:5.2],col,lw);
    c.save();c.translate(sx*4.2,-19.6);c.beginPath();c.moveTo(-3.1,1.4);c.bezierCurveTo(-3.3,-1.6,-1.6,-2.9,0,-2.9);c.bezierCurveTo(1.6,-2.9,3.3,-1.6,3.1,1.4);c.closePath();fs(c,P.shoe,lw);
    c.beginPath();c.moveTo(-3.2,.6);c.lineTo(3.2,.6);c.lineWidth=lw*.8;c.strokeStyle=mx?'#55525a':P.sole;c.stroke();c.restore();}
  // бёдра к камере: короткий блок от таза к коленям, колени — круглые торцы
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*.4,-48);c.lineTo(sx*(mx?8:7.4),-48);c.lineTo(sx*(mx?8.4:7.8),-41.5);c.lineTo(sx*.6,-41.5);c.closePath();fs(c,col,lw);
    c.beginPath();c.ellipse(sx*4.3,-41.2,(mx?4.1:3.7),2.6,0,0,TAU);fs(c,col,lw);
    c.lineWidth=lw*.7;c.strokeStyle=mx?P.suitSh:P.jeansSh;c.beginPath();c.ellipse(sx*4.3,-41.4,(mx?2.6:2.3),1.3,0,Math.PI*1.1,Math.PI*1.9);c.stroke();}
  c.restore();}
function nightDolls(c,draw,glow){// куклы в отдельный слой → ночной свет поверх → в кадр
  const f=G3.fg,fc=f.getContext('2d');reset(fc);fc.clearRect(0,0,1080,1920);draw(fc);
  fc.globalCompositeOperation='source-atop';
  fc.fillStyle='rgba(40,52,88,.38)';fc.fillRect(0,0,1080,1920);// ночь: холодная тень
  fc.fillStyle=lg(fc,0,0,1080,0,[[0,'rgba(255,165,85,.28)'],[.45,'rgba(255,165,85,0)'],[1,'rgba(150,180,255,.12)']]);fc.fillRect(0,0,1080,1920);
  fc.globalCompositeOperation='source-over';
  c.save();c.shadowColor=glow;c.shadowBlur=22;c.drawImage(f,0,0);c.restore();}
function vlabel(c,a,b){txt(c,a,540,96,{font:'800 34px Rub',fill:'#e9e4dc'});txt(c,b,540,140,{font:'600 23px Rub',fill:'#b4b0a8'});}

function g4wide(c,t){g3station(t);const z=1.04-.03*Math.min(1,t/2.6);
  c.save();c.translate(540,1250);c.scale(z,z);c.translate(-540,-1250);
  c.save();c.filter='blur(3px)';c.drawImage(G3.bg,0,0);c.restore();
  const seat=1560,s=6.4,mxX=395,yuX=690;
  for(const y of [seat-260,seat-190,seat-120]){c.fillStyle='#5f4a3a';c.fillRect(190,y,700,34);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(190,y+28,700,6);}
  c.fillStyle='#15171c';c.fillRect(210,seat-270,20,420);c.fillRect(850,seat-270,20,420);
  c.fillStyle='#6a523f';c.fillRect(176,seat-4,728,40);c.fillStyle='rgba(0,0,0,.3)';c.fillRect(176,seat+34,728,8);
  const yS={br:Math.sin(t*2.4)*.35,sway:Math.sin(t*1.9)*.5,blink:blinkAt(t,[1.0,2.3]),look:-1,brow:.6,smile:0,mouth:talk(t,.4,2.1,13),noLegs:1,armL:[-4,-22],armR:[-4,-22]};
  const mS={br:Math.sin(t*2.1+1)*.3,blink:blinkAt(t,[1.6]),look:1,brow:.2,smile:0,mouth:t>2.15&&t<2.5?talk(t,2.15,2.5,13):0,noLegs:1,armL:[-4,-24],armR:[-4,-24]};
  nightDolls(c,k=>{const o=seat+47*s+4;legsSit(k,mxX,o,s,MX0,true);doll(k,mxX,o,s,MX0,mS);legsSit(k,yuX,o,s*.95,YU0,false);doll(k,yuX,o,s*.95,YU0,yS);},'rgba(255,150,70,.18)');
  c.save();c.translate(540,seat+47*s-19*s+16);c.scale(1,.12);spot(c,0,0,420,'rgba(0,0,0,.45)');c.restore();
  c.restore();}
function g4close(c,t){const u=t-2.6,pz=1+.12*Math.max(0,1-u/.14)+.04*Math.min(1,u/2.4),sk=u<.25?Math.sin(u*90)*6*(1-u/.25):0;
  // фон: тот же перрон в боке
  g3station(t);c.save();c.filter='blur(18px)';c.drawImage(G3.bg,-160,-700,1400,2700);c.restore();
  c.save();c.globalCompositeOperation='lighter';
  for(let k=0;k<20;k++){const x=rnd(k*2.3)*1080,y=300+rnd(k*4.1)*900,r=40+rnd(k*6.7)*70,w=rnd(k*9.1)<.7;
    c.fillStyle=rg(c,x,y,r*.7,x,y,r,[[0,`rgba(${w?'255,190,120':'160,190,255'},${.06+.07*rnd(k*3.9)})`],[1,'rgba(0,0,0,0)']]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();
  const S={br:Math.sin(t*2.4)*.35,sway:Math.sin(t*1.9)*.5,blink:blinkAt(t,[3.5,4.6]),look:-.25,brow:1,smile:0,mouth:talk(t,2.75,4.3,15)};
  nightDolls(c,k=>{k.save();k.translate(540+sk,960);k.scale(pz,pz);k.translate(-540,-960);doll(k,540,960+88*40,40,YU0,S);k.restore();},'rgba(255,160,80,.35)');}
CLIP.draw=(c,t,i)=>{reset(c);g3init();
  if(t<2.6)g4wide(c,t);else g4close(c,t);
  g3postRow(c,i);vlabel(c,'ВАРИАНТ 4 · Юля и Макс из g3.js как есть','без румянца и языка, ночной свет, сидят у вагона → Юля крупно');};
function spot(c,x,y,r,colr){c.fillStyle=rg(c,x,y,0,x,y,r,[[0,colr],[1,'rgba(0,0,0,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
