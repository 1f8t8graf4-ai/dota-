"use strict";
/* Пробный лист набора cart.js: позы кисти, рука от плеча, Миша и Вадим с эмоциями. node render.mjs cartdemo - <папка> shots 0 */
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{c.fillStyle='#252b36';c.fillRect(0,0,W,H);
  c.fillStyle='#f2efe8';c.font='800 34px Man';c.textAlign='left';c.fillText('Кисти — позы и повороты',40,60);
  const P=CART.POSE,names=['open','rest','push','tap','grip','pinch','point','fist'];
  names.forEach((n,i)=>{const x=110+(i%4)*250,y=250+Math.floor(i/4)*300,ang=[-.2,.3,-.6,.9,.1,-.3,.5,0][i];
    CART.hand(c,{x,y,ang,s:150,pose:P[n],view:i===4?'side':'back'});c.fillStyle='#9aa3b2';c.font='600 24px Man';c.textAlign='center';c.fillText(n,x,y+60);});
  c.textAlign='left';c.fillStyle='#f2efe8';c.font='800 34px Man';c.fillText('Рука от плеча: локоть сгибается сам',40,760);
  [[0,'#e8ecf2','#aab4c3'],[1,'#2a3247','#1b2132']].forEach(([j,cc,cs])=>{const S=[180+j*460,830],T=[420+j*460,1010];
    CART.arm(c,{S,T,a:170,b:170,cloth:{c:cc,s:cs},hand:{pose:j?P.grip:P.tap},side:1,bend:j?1:-1});});
  c.fillStyle='#f2efe8';c.fillText('Миша и Вадим: как реф, но не 1 в 1',40,1150);
  const ex=[{},{mouth:.9,mw:.8},{blink:1},{brows:1,look:1},{smile:1}],lb=['спокойно','говорит «А»','моргнул','брови вверх','ухмылка'];
  ex.forEach((e,i)=>{CART.head(c,{x:120+i*210,y:1330,s:80,F:CART.CH.misha,turn:.35,light:-1,...e});
    CART.head(c,{x:120+i*210,y:1640,s:80,F:CART.CH.vadim,turn:-.35,light:1,...e});
    c.fillStyle='#9aa3b2';c.font='600 22px Man';c.textAlign='center';c.fillText(lb[i],120+i*210,1810);});
};
