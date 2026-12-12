"use strict";
/* лист людей «Сумки» v2: позы крупно на сером — для проверки рисовки */
CLIP.draw=(c,t,i)=>{c.fillStyle='#3a3d44';c.fillRect(0,0,W,H);const k=420;
  const pose=Math.round(t);
  if(pose===0){man2(c,300,1800,k,{who:'vadim',v:'f',t:-.4,ls:1,lh:[-.6,1.36],lb:-1,lhand:'point',rh:[.25,.92],mo:.6,ang:1,look:[-.6,.1]});man2(c,800,1800,k,{who:'max',v:'b',t:.2,ls:-1,lh:[-.24,.88],rh:[.27,.9]});}
  if(pose===1){man2(c,330,1800,k,{who:'max',v:'s',dir:1,ls:1,rh:[.34,1.3],rb:-1,rhand:'grip',farH:[.1,1.0]});man2(c,760,1800,k,{who:'vadim',v:'s',dir:-1,ls:1,rh:[-.05,.9],farH:[.05,.92],mo:0,ang:.3});}
  if(pose===2){man2(c,300,1800,k,{who:'vadim',v:'f',t:.45,ls:1,rh:[.17,1.62],rb:-1,rhand:'ear',lh:[-.24,.9]});man2(c,780,1800,k,{who:'vadim',v:'f',t:-.65,ls:1,lh:[-.24,.88],rh:[.24,.88]});}
  txt(c,'поза '+pose,60,80,{font:'800 40px Mont',align:'left'});};
