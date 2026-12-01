"use strict";
/* лист проб людей v11 (иконки): node render.mjs f11demo all <папка> shots 0.3 */
CLIP.fonts=['700 30px Osw'];
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{reset(c);c.fillStyle='#0d0f14';c.fillRect(0,0,W,H);
  const cell=(i,j,bg,fn,lab)=>{const x=i*360,y=j*640;c.save();c.beginPath();c.rect(x,y,360,640);c.clip();c.fillStyle=bg(x,y);c.fillRect(x,y,360,640);fn(x,y);c.restore();c.fillStyle='#fff';c.font='700 24px Osw';c.fillText(lab,x+12,y+30);};
  const dawn=(x,y)=>LG(c,0,y,0,y+640,[[0,'#2e4470'],[.55,'#d98a5c'],[.75,'#f5c27c'],[1,'#2a1c1a']]);
  cell(0,0,dawn,(x,y)=>MAN.draw(c,x+180,y+560,230,{who:'max',view:'back',L:{d:[0,-1],rim:'#ffd6a0',ra:1,rw:4,back:1,ka:.12,sa:.6,tint:['#1a2236',.25]},refl:.18}),'МАКС · ОКНО');
  cell(1,0,(x,y)=>RG(c,x+260,y+300,20,420,[[0,'#4a3220'],[1,'#0b0a0c']]),(x,y)=>MAN.draw(c,x+150,y+560,250,{who:'misha',view:'side',gest:'palm',ga:1,fl:(Math.sin(t*6)*.5+.5),L:{d:[.9,-.4],rim:'#ffd2a0',ra:.95,rw:4,ka:.45,sa:.55}}),'МИША · ЛАДОНЬ');
  cell(2,0,(x,y)=>LG(c,0,y,0,y+640,[[0,'#0e2422'],[1,'#071010']]),(x,y)=>MAN.draw(c,x+180,y+560,200,{who:'max',view:'back',walk:(t*.95)%1,bag:1,L:{d:[0,-1],rim:'#d6f3ff',ra:.85,rw:3,ka:.3,sa:.5},refl:.2}),'МАКС · КОРИДОР');
  cell(0,1,(x,y)=>LG(c,0,y,0,y+640,[[0,'#1a1020'],[1,'#3a1830']]),(x,y)=>{MAN.draw(c,x+110,y+560,210,{who:'yulia',view:'side',L:{d:[.2,-1],rim:'#ff7ac0',ra:.9,rw:3,back:1,ka:.15,sa:.6}});MAN.draw(c,x+260,y+560,220,{who:'max',view:'side',flip:1,L:{d:[-.2,-1],rim:'#ff7ac0',ra:.9,rw:3,back:1,ka:.15,sa:.6}});},'БАР · ПАРА');
  cell(1,1,(x,y)=>LG(c,0,y,0,y+640,[[0,'#e8efe9'],[1,'#7f948f']]),(x,y)=>MAN.draw(c,x+180,y+560,230,{who:'clown',view:'back',walk:(t*.9)%1,L:{d:[0,-1],rim:'#ffffff',ra:.6,rw:3,ka:.3,sa:.35}}),'КЛОУН');
  cell(2,1,(x,y)=>LG(c,x,0,x+360,0,[[0,'#0b1220'],[1,'#3a5578']]),(x,y)=>MAN.draw(c,x+150,y+560,240,{who:'lyosha',view:'side',L:{d:[1,-.3],rim:'#cfe6ff',ra:1,rw:4,back:1,ka:.1,sa:.6}}),'ЛЁША · ОКНО');
  cell(0,2,(x,y)=>RG(c,x+180,y+200,20,500,[[0,'#6b4a2a'],[1,'#120c0a']]),(x,y)=>MAN.draw(c,x+180,y+560,240,{who:'chief',view:'side',L:{d:[.8,-.6],rim:'#ffc890',ra:.9,rw:4,ka:.45,sa:.55}}),'ШЕФ');
  cell(1,2,(x,y)=>LG(c,0,y,0,y+640,[[0,'#200608'],[1,'#3a0a0c']]),(x,y)=>{MAN.draw(c,x+100,y+560,220,{who:'vadim',view:'side',gest:'palm',ga:.6,L:{d:[.3,-1],rim:'#ff5a4a',ra:.9,rw:3,back:1,ka:.15,sa:.6}});MAN.draw(c,x+265,y+560,225,{who:'max',view:'side',flip:1,L:{d:[-.3,-1],rim:'#ff5a4a',ra:.9,rw:3,back:1,ka:.15,sa:.6}});},'ССОРА');
  cell(2,2,(x,y)=>LG(c,0,y,0,y+640,[[0,'#9aa4ad'],[1,'#3a3c40']]),(x,y)=>MAN.draw(c,x+180,y+560,220,{who:'max',view:'side',walk:(t*.95)%1,L:{d:[-.6,-.8],rim:'#ffb070',ra:.85,rw:3,ka:.3,sa:.5}}),'ИДЁТ · ПРОФИЛЬ');
};
