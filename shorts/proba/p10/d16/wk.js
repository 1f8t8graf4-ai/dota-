"use strict";
/* Лаборатория шага (08.12): QX='&wk=1' — шаг, '&wk=2' — стойка. Сверху — как было (PP16.walk / stand), снизу — v2 (d16/gait.js).
   Под каждым героем едет пол с его скоростью: если стопа опоры стоит на месте относительно пола — не скользит.
   Кадры: QX='&wk=1' node render.mjs d16 - <папка> shots 0,0.1,…   Ролик: QX='&wk=1' N=180 NW=4 node render.mjs d16 - out.mp4 */
{const Q=new URLSearchParams(location.search),WK=+Q.get('wk')||0;
if(WK){
  const HEROES=(Q.get('who')||'max,clown,yulia,lesha').split(','),H0=+Q.get('wh')||600;
  const top=k=>PP16.ch(k).top_y,colW=W/HEROES.length;
  const floor=(c,x0,x1,y,off)=>{c.fillStyle='#262a33';c.fillRect(x0,y,x1-x0,6);c.fillStyle='rgba(255,255,255,.22)';
    for(let x=x0-80+((off%80)+80)%80;x<x1;x+=80)c.fillRect(x,y+10,34,5);};
  // wk=3 — один кадр ролика отдельно: &sc=<номер кадра>, время t — секунды от начала кадра (по плану); &all=1 — с субтитрами и свечением не нужно
  const one=(c,t)=>{reset(c);const k=+Q.get('sc'),S=DV.shots.find(s=>s.k===k);c.fillStyle='#000';c.fillRect(0,0,W,H);c.save();DV.sc[k](c,t,S,S.a+t);c.restore();reset(c);
    const P=DV.post[k]||{};bloom16(c,P.bloom??.28);vig(c,P.vig??.5,.3);grain(c,Math.floor(t*30),.032);};
  const draw=WK===3?one:(c,t)=>{reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#2b3140'],[1,'#151820']]);c.fillRect(0,0,W,H);
    txt(c,WK===1?'ШАГ':'СТОЙКА',540,70,{font:'900 46px Mont',fill:'#fff'});
    const rows=[['БЫЛО',900],['СТАЛО',1800]];
    rows.forEach(([lab,y],r)=>{txt(c,lab,40,y-H0-40,{font:'800 34px Mont',fill:r?'#ffd23f':'rgba(255,255,255,.6)',align:'left'});
      HEROES.forEach((k,i)=>{const ch=PP16.ch(k),h=H0*top(k)/top('max'),S=h/ch.top_y,x=colW*(i+.5)+34;let P,V=0;
        if(WK===1){if(r===0){const T=PP16.period(k),s=1.75*ch.lk;P=PP16.walk(k,t/T);V=s/(.5*T);}
          else{const T=PP16.period(k);P=PP16.walk2(k,t/T);V=PP16.floorV(k);}}
        else P=r===0?PP16.stand(k,t):PP16.stand2(k,t,{ph:i*1.3});
        floor(c,x-colW/2+8,x+colW/2-8,y,t*V*S);
        PP16.fig(c,k,P,{x,y,h,shadow:.5,t,blink:(t*.7+i*.31)%3.1<.12?1:0});});});};
  const frames=()=>Math.round((+Q.get('wt')||6)*30);
  // d16.js грузится после нас и сам задаёт CLIP.draw / DV.frames — закрепляем свои
  Object.defineProperty(CLIP,'draw',{get:()=>draw,set(){},configurable:true});Object.defineProperty(DV,'frames',{get:()=>frames,set(){},configurable:true});}}
