"use strict";
/* prop6.js — предметы «Духless» v6 для хватов (30.11): стакан виски (прозрачный — палец за стеклом виден сквозь виски),
   ручка, чёрная карта, айфон 4S (2012), лист договора. Предметы — реализм до мелочей, тонкая тонированная обводка, один свет. */
const P6=(()=>{
  const lp=(a,b,k)=>a+(b-a)*k;
  // стакан: (x,yb) — низ по центру, R — полуширина, h — высота, e — сплюснутость эллипса (вид чуть сверху), lvl — уровень виски 0..1
  function glass(c,x,yb,R,h,o={}){const e=o.e??.16,ry=R*e,yt=yb-h,lv=o.lvl??.55,yl=yb-h*lv*.86-h*.1,ink=o.ol||'#1a1418',tilt=o.tilt||0;
    c.save();c.translate(x,yb);c.rotate(tilt);c.translate(-x,-yb);
    // тень на столе
    if(o.cast!==false){c.save();c.fillStyle='rgba(4,6,10,.35)';c.filter=`blur(${R*.18}px)`;c.beginPath();c.ellipse(x+R*.35,yb+ry*.4,R*1.1,ry*1.3,0,0,7);c.fill();c.restore();}
    // виски: тело + поверхность (полупрозрачное — за ним видно палец)
    const liq=o.liq||['rgba(214,128,38,.80)','rgba(150,72,18,.86)'];
    c.save();c.beginPath();c.moveTo(x-R*.94,yl);c.lineTo(x-R*.9,yb-h*.08);c.ellipse(x,yb-h*.08,R*.9,ry*.9,0,Math.PI,0,true);c.lineTo(x+R*.94,yl);c.ellipse(x,yl,R*.94,ry*.94,0,0,Math.PI,false);c.closePath();
    c.fillStyle=lg(c,x-R,0,x+R,0,[[0,liq[1]],[.35,liq[0]],[.7,liq[0]],[1,liq[1]]]);c.fill();c.restore();
    // лёд
    if(o.ice!==false){[[-.32,-.02,.34,.2],[.22,.05,.3,-.25]].forEach(([dx,dy,s,r])=>{const cx=x+R*dx,cy=yl+ry*.2+R*dy,d=R*s;c.save();c.translate(cx,cy);c.rotate(r);
      c.beginPath();c.moveTo(-d,-d*.2);c.lineTo(-d*.2,-d*.9);c.lineTo(d,-d*.3);c.lineTo(d*.3,d*.7);c.closePath();c.fillStyle='rgba(255,236,206,.55)';c.fill();c.strokeStyle='rgba(255,250,240,.7)';c.lineWidth=1.6;c.stroke();
      c.beginPath();c.moveTo(-d*.2,-d*.9);c.lineTo(d*.05,-d*.15);c.lineTo(d,-d*.3);c.strokeStyle='rgba(255,255,255,.55)';c.stroke();c.restore();});}
    c.beginPath();c.ellipse(x,yl,R*.94,ry*.94,0,0,7);c.fillStyle='rgba(255,196,110,.55)';c.fill();c.strokeStyle='rgba(255,226,170,.8)';c.lineWidth=1.6;c.stroke();
    // стекло: толстое дно, стенки, кромка, блики
    c.beginPath();c.ellipse(x,yb-h*.05,R*.98,ry,0,0,Math.PI);c.lineTo(x-R*.98,yb-h*.11);c.ellipse(x,yb-h*.11,R*.95,ry*.95,0,Math.PI,0,true);c.closePath();c.fillStyle='rgba(225,240,255,.28)';c.fill();
    c.beginPath();c.moveTo(x-R,yt);c.lineTo(x-R*.98,yb-h*.05);c.ellipse(x,yb-h*.05,R*.98,ry,0,Math.PI,0,true);c.lineTo(x+R,yt);c.ellipse(x,yt,R,ry,0,0,Math.PI,false);c.closePath();
    c.fillStyle='rgba(200,225,255,.07)';c.fill();c.lineWidth=o.lw||2.2;c.strokeStyle=ink;c.stroke();
    c.beginPath();c.ellipse(x,yt,R,ry,0,0,7);c.strokeStyle=ink;c.stroke();c.beginPath();c.ellipse(x,yt+1.2,R*.96,ry*.86,0,.1,Math.PI-.1);c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=1.6;c.stroke();
    c.fillStyle='rgba(255,255,255,.32)';c.fillRect(x-R*.78,yt+ry,R*.1,h*.78);c.fillStyle='rgba(255,255,255,.14)';c.fillRect(x-R*.6,yt+ry,R*.05,h*.7);
    c.fillStyle='rgba(255,255,255,.22)';c.fillRect(x+R*.7,yt+ry*1.4,R*.07,h*.6);
    c.restore();}
  // ручка: от кончика T к верху Q, w — толщина
  function pen(c,T,Q,w,o={}){const a=Math.atan2(Q[1]-T[1],Q[0]-T[0]),L=Math.hypot(Q[0]-T[0],Q[1]-T[1]),ink=o.ol||'#141016';
    c.save();c.translate(T[0],T[1]);c.rotate(a);c.lineJoin='round';
    // перо
    c.beginPath();c.moveTo(0,0);c.lineTo(L*.1,-w*.42);c.lineTo(L*.1,w*.42);c.closePath();c.fillStyle='#d8d2c4';c.fill();c.lineWidth=1.6;c.strokeStyle=ink;c.stroke();
    c.fillStyle='#9a9384';c.beginPath();c.moveTo(L*.02,0);c.lineTo(L*.1,w*.42);c.lineTo(L*.1,w*.1);c.closePath();c.fill();
    // корпус: чёрный лак, золотые кольца
    rr(c,L*.1,-w/2,L*.9,w,w*.45);c.fillStyle='#16161c';c.fill();c.lineWidth=1.8;c.strokeStyle=ink;c.stroke();
    c.fillStyle='rgba(255,255,255,.28)';c.fillRect(L*.13,-w*.32,L*.84,w*.12);
    [[.1,.035],[.5,.03],[.9,.025]].forEach(([k,d])=>{c.fillStyle='#d4b25a';c.fillRect(L*k,-w/2,L*d,w);c.fillStyle='rgba(255,240,190,.6)';c.fillRect(L*k,-w*.32,L*d,w*.14);});
    c.restore();}
  // чёрная карта: центр (x,y), w×h, поворот ang
  function card(c,x,y,w,h,ang,o={}){c.save();c.translate(x,y);c.rotate(ang||0);rr(c,-w/2,-h/2,w,h,h*.08);
    c.fillStyle=lg(c,-w/2,-h/2,w/2,h/2,[[0,'#2c2c34'],[.5,'#121218'],[1,'#20202a']]);c.fill();c.lineWidth=1.8;c.strokeStyle=o.ol||'#0a0a0e';c.stroke();
    rr(c,-w*.36,-h*.16,w*.16,h*.22,h*.03);c.fillStyle='#c9a85a';c.fill();c.strokeStyle='rgba(60,40,10,.6)';c.lineWidth=1;c.stroke();
    c.font=`600 ${h*.12}px Man`;c.fillStyle='rgba(220,220,230,.55)';c.textAlign='right';c.fillText('BLACK',w*.42,h*.38);
    c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w*.1,-h/2);c.lineTo(-w*.25,h/2);c.lineTo(-w/2,h/2);c.closePath();c.fill();c.restore();}
  // айфон 4S лицом к нам: (x,y) — центр, w — ширина корпуса, ang — поворот, scr(c,sx,sy,sw,sh) — экран
  function iphone(c,x,y,w,ang,scr,o={}){const h=w*1.93;c.save();c.translate(x,y);c.rotate(ang||0);
    if(o.cast){c.save();c.fillStyle='rgba(4,6,10,.4)';c.filter=`blur(${w*.08}px)`;rr(c,-w/2+w*.08,-h/2+w*.12,w,h,w*.16);c.fill();c.restore();}
    rr(c,-w/2,-h/2,w,h,w*.17);c.fillStyle='#b9bec6';c.fill();c.lineWidth=1.8;c.strokeStyle=o.ol||'#121318';c.stroke();
    rr(c,-w/2+w*.035,-h/2+w*.035,w-w*.07,h-w*.07,w*.15);c.fillStyle='#0c0d10';c.fill();
    const sx=-w*.43,sy=-h*.36,sw=w*.86,sh=h*.72;c.fillStyle='#05060a';c.fillRect(sx,sy,sw,sh);
    if(scr){c.save();c.beginPath();c.rect(sx,sy,sw,sh);c.clip();scr(c,sx,sy,sw,sh);c.restore();}
    c.beginPath();c.arc(0,h*.43,w*.075,0,7);c.strokeStyle='#3a3c44';c.lineWidth=w*.012;c.stroke();rr(c,-w*.035,h*.43-w*.035,w*.07,w*.07,w*.012);c.strokeStyle='#5a5c64';c.lineWidth=w*.008;c.stroke();
    rr(c,-w*.1,-h*.425,w*.2,w*.02,w*.01);c.fillStyle='#24262c';c.fill();c.beginPath();c.arc(-w*.18,-h*.425,w*.016,0,7);c.fill();
    c.fillStyle='rgba(255,255,255,.06)';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w*.2,-h/2);c.lineTo(-w*.2,h*.1);c.lineTo(-w/2,h*.2);c.closePath();c.fill();
    c.restore();}
  // лист: центр (x,y), w×h, ang; lines — сколько строк текста
  function sheet(c,x,y,w,h,ang,o={}){c.save();c.translate(x,y);c.rotate(ang||0);
    c.save();c.fillStyle='rgba(4,6,10,.3)';c.filter=`blur(${w*.03}px)`;c.fillRect(-w/2+w*.03,-h/2+w*.04,w,h);c.restore();
    c.fillStyle=o.col||'#efeee8';c.fillRect(-w/2,-h/2,w,h);c.lineWidth=1.6;c.strokeStyle=o.ol||'#1a1d24';c.strokeRect(-w/2,-h/2,w,h);
    const n=o.lines||9;for(let i=0;i<n;i++){const yy=-h*.38+i*h*.076;c.fillStyle=i===0?'#2a2f3a':'#9a9fa8';c.fillRect(-w*.38,yy,w*(i===0?.5:(.62+((i*37)%17)/100)),i===0?h*.02:h*.012);}
    c.restore();}
  return {glass,pen,card,iphone,sheet};})();
