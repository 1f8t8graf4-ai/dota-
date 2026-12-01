"use strict";
/* лист проб людей v10: node render.mjs f10demo all <папка> shots 0 */
CLIP.fonts=['700 40px Oswald'];
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{reset(c);c.fillStyle='#101218';c.fillRect(0,0,W,H);
  // 1. Макс со спины у окна: контровой тёплый свет, холодная заливка
  c.save();c.beginPath();c.rect(0,0,540,960);c.clip();
  c.fillStyle=LG(c,0,0,0,960,[[0,'#f3b26b'],[.6,'#c9744a'],[1,'#2a1a1a']]);c.fillRect(0,0,540,960);
  FIG.back(c,270,900,700,{breath:t,LT:{L:[0,-1],R:[0,-1],rc:'#ffd9a8',ra:.95,rw:7,ka:.25,sa:.85,fill:['#3a5a8a',.25]},shadowA:.55});
  c.restore();
  // 2–3. Макс идёт по коридору, две фазы шага, сумка
  for(const [i,ph] of [[0,.1],[1,.62]]){c.save();c.beginPath();c.rect(540,i*480,270,480);c.clip();c.fillStyle=LG(c,0,i*480,0,i*480+480,[[0,'#16302f'],[1,'#0a1414']]);c.fillRect(540,i*480,270,480);
    FIG.back(c,675,i*480+455,400,{walk:ph,bag:1,LT:{L:[0,-1],R:[0,-1],rc:'#d8f2ff',ra:.8,rw:6,ka:.45,sa:.75}});c.restore();}
  c.save();c.beginPath();c.rect(810,0,270,480);c.clip();c.fillStyle='#14161c';c.fillRect(810,0,270,480);
  FIG.back(c,945,455,400,{bag:1,drop:.7,LT:{L:[0,-1],R:[0,-1],rc:'#d8f2ff',ra:.8,rw:6,ka:.45,sa:.75}});c.restore();
  c.save();c.beginPath();c.rect(810,480,270,480);c.clip();c.fillStyle='#14161c';c.fillRect(810,480,270,480);
  FIG.back(c,945,935,400,{walk:.35,LT:{L:[.6,-.8],R:[-.8,-.5],rc:'#ffe0b0',ra:.8,rw:6,ka:.6,sa:.7}});c.restore();
  // 4–6. Миша в профиль: рука выходит, ладонь вверх, «давай»
  const LM={L:[.75,-.55],R:[-.9,-.3],rc:'#9fc7ff',ra:.85,rw:5,ka:.65,sa:.8,hot:'#ffe2c0'};
  for(const [i,o] of [[0,{arm:0,talk:.6,brow:0}],[1,{arm:1,talk:.3,brow:1}],[2,{arm:1,flick:1,talk:.8,brow:1,blink:0}]]){
    c.save();c.beginPath();c.rect(i*360,960,360,960);c.clip();c.fillStyle=RG(c,i*360+300,1300,20,600,[[0,'#3a2a1c'],[1,'#0b0a0c']]);c.fillRect(i*360,960,360,960);
    FIG.side(c,i*360+70,1100,.62,{...o,LT:LM});c.restore();}
  c.fillStyle='#fff';c.font='700 30px Oswald';c.fillText('СПИНА · ОКНО',20,40);c.fillText('ШАГ · СУМКА',555,40);c.fillText('СУМКА ПАДАЕТ',825,40);c.fillText('ПРОФИЛЬ · ЖЕСТ «ДАВАЙ»',20,1000);
};
