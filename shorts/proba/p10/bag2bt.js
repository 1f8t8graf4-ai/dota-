"use strict";
/* лист сумки «Сумки» v2: четыре положения под ночным светом — проверка рисовки */
CLIP.draw=(c,t,i)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#1a1d26'],[1,'#2b2f3a']]);c.fillRect(0,0,W,H);
  const L=[{d:[.6,.8,-.3],col:[1,.78,.5],I:1.1},{d:[-.7,.3,.4],col:[.55,.65,1],I:.45}],amb=[.35,.4,.55];
  const views=[[CAM([0,.9,-1.25],0,-28,1100,{cx:540,cy:470}),{pos:[0,.15,0],yaw:162,open:1,flop:1,wet:0}],
    [CAM([0,.6,-1.3],0,-6,1150,{cx:540,cy:1400}),{pos:[0,.45,0],yaw:194,roll:-8,grip:[0,.78,0],wet:1}]];
  for(const [C,o] of views){o.L=L;o.amb=amb;const yS=0;
    // пол под первой
    if(!o.grip){c.save();const S=[[-1,0,-.3],[1,0,-.3],[1,0,1.2],[-1,0,1.2]].map(p=>P(C,p));c.beginPath();S.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle='#14161c';c.fill();c.restore();duffelShadow(c,C,o,0,.7);}
    duffel3(c,C,o);}
  txt(c,'сумка v2',60,80,{font:'800 40px Mont',align:'left'});};
