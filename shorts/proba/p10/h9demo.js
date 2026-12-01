"use strict";
/* Лист рук v9: node render.mjs h9demo dyn|night|kino <папка> shots 0 — 8 поз с листа Gemini, нарисованных нашим стилем */
CLIP.fonts=['700 30px Man','800 30px Man','900 60px Mont'];
CLIP.init=async()=>{};
const H9D=(()=>{const A=window.HAND9_ART,NAMES=[['sign','ПОДПИСЫВАЕТ'],['push','ТОЛКАЕТ ЛИСТ'],['glass','ДЕРЖИТ СТАКАН'],['spread','РАЗВОДИТ РУКАМИ'],['point','УКАЗЫВАЕТ ПАЛЬЦЕМ'],['fist','КУЛАК'],['flat','ЛАДОНЬ НА СТОЛЕ'],['phone','ДЕРЖИТ ТЕЛЕФОН']];
  function draw(c){const S=HAND9.ST[Q.get('style')]||HAND9.ST.dyn,TOP=170,CW=540,CH=(H-TOP)/4;
    c.fillStyle=S.bg;c.fillRect(0,0,W,H);
    txt(c,'Руки · '+S.name,W/2,92,{font:'900 64px Mont',fill:S.ink});
    NAMES.forEach(([n,label],i)=>{const x0=(i%2)*CW,y0=TOP+Math.floor(i/2)*CH,a=A[n],E=a.extra||{};
      c.save();c.beginPath();c.rect(x0,y0,CW,CH);c.clip();
      const bg=c.createRadialGradient(x0+CW/2,y0+CH*.42,10,x0+CW/2,y0+CH*.42,CW*.75);bg.addColorStop(0,S.bg2);bg.addColorStop(1,S.bg);c.fillStyle=bg;c.fillRect(x0,y0,CW,CH);
      // рамка содержимого по образцу → в клетку
      let P=[];a.skin.forEach(s=>P=P.concat(s));a.sleeve.forEach(s=>P=P.concat(s));a.cuff.forEach(s=>P=P.concat(s));
      ['paper','desk'].forEach(q=>{if(E[q])P=P.concat(E[q]);});if(E.whisky){const [x,y,w,h]=E.whisky;P.push([x,y-h*1.1],[x+w,y+h+8]);}
      if(E.phone){const [cx,cy,L]=E.phone;P.push([cx-L*.55,cy-L*.55],[cx+L*.55,cy+L*.55]);}
      let bx0=1e9,by0=1e9,bx1=-1e9,by1=-1e9;for(const p of P){bx0=Math.min(bx0,p[0]);by0=Math.min(by0,p[1]);bx1=Math.max(bx1,p[0]);by1=Math.max(by1,p[1]);}
      const k=Math.min((CW-70)/(bx1-bx0),(CH-120)/(by1-by0),1.6),ox=x0+CW/2-(bx0+bx1)/2*k,oy=y0+(CH-70)/2-(by0+by1)/2*k+8;
      HAND9.pose(c,n,p=>[ox+p[0]*k,oy+p[1]*k],S,k);
      c.restore();
      txt(c,label,x0+CW/2,y0+CH-38,{font:'700 30px Man',fill:S.ink,ls:1});
      c.fillStyle=HAND9.hexA(S.ink,.18);if(i%2===0)c.fillRect(x0+CW-1,y0+16,2,CH-32);if(i<6)c.fillRect(x0+24,y0+CH-1,CW-48,2);});
    if(S.id==='kino'){vig(c,.45);grain(c,3,.05);}}
  return {draw};})();
CLIP.draw=(c)=>H9D.draw(c);
