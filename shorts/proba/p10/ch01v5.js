"use strict";
/* «Духless», глава 01 v5 (30.11; Андрей: «руки точно» — набор cart.js; лица — из v3).
   Всё как v3, но все кисти (gHand — раскрытая, gFist — кулак со стаканом) рисует CART.hand:
   плоские, с тоном тени и тонкой обводкой, пальцы по суставам. Миша и Вадим жестикулируют по тексту.
   N=777 node render.mjs ch01v5 vip out.mp4 */
// раскрытая кисть: gHand(c,S,x,y,ang,L,Wd,col,sh,o) — запястье в (x,y), пальцы вдоль ang, большой палец к +y (flip — к −y)
gHand=function(c,S,x,y,ang,L,Wd,col,sh,o={}){const P=CART.POSE,cu=Math.max(0,Math.min(1,(o.curl||0)*2.2)),
    pose=o.pose||(o.curl>.6?CART.mix(P.grip,P.fist,(o.curl-.6)/.4):CART.mix(P.relax,P.rest,Math.min(1,(o.curl||0)*2.5)));
  CART.hand(c,{x,y,ang:ang+Math.PI/2,s:L/.82,side:o.flip?1:-1,pose,view:o.view||'back',skin:col,shade:sh,ol:S.ol,lw:S.lw/S.s,cast:o.cast?.8:0});};
// кулак вокруг стакана (вид спереди): пальцы обхватывают, костяшки к зрителю
gFist=function(c,S,x,y,sz,col,sh,o={}){const s=sz*1.15,k=o.flip?-1:1;
  CART.hand(c,{x:x-k*sz*.55,y:y+sz*.05,ang:k*Math.PI/2,s,side:k,pose:CART.POSE.grip,view:'side',skin:col,shade:sh,ol:S.ol,lw:S.lw/S.s});};
