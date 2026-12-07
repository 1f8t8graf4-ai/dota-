"use strict";
/* «Духless» v16 — кисть (Gemini через Андрея: «убрать культяпки, оставив движение: нормальный сгиб в локте
   + аккуратная упрощённая кисть — большой палец + собранная форма остальных, без растопыренных палок»).
   Кисть — один силуэт: ладонь и сомкнутые пальцы одной формой (кончики чуть сужаются и скругляются, при curl — подогнуты),
   большой палец отдельно; одна мягкая тень снизу, тонкая складка у костяшек. Те же параметры, что у gHand из gv11. */
(function(){const old=gHand;
gHand=function(c,S,x,y,ang,L,Wd,col,sh,o={}){c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  const w=Wd/2,cu=Math.max(0,Math.min(1,o.curl||0)),pl=L*.5,fe=L*(1-.22*cu),tip=w*.78;
  // ладонь + пальцы одной формой
  const P=['M',0,-w*.74,'C',pl*.45,-w*.92,pl*.9,-w*1.0,pl*1.02,-w*.94,
           'C',fe*.86,-w*.9,fe*.98,-tip*.62,fe,-tip*.1,'C',fe*1.01,tip*.4,fe*.94,tip*.82,fe*.8,tip*.94,
           'C',pl*1.1,w*1.0,pl*.7,w*.98,pl*.4,w*.9,'C',pl*.2,w*.86,pl*.05,w*.8,0,w*.72,'Z'];
  if(o.cast){gP(c,P);c.save();c.shadowColor='rgba(6,14,24,.45)';c.shadowBlur=14;c.shadowOffsetY=10;c.fillStyle=col;c.fill();c.restore();}
  gP(c,P);gInk(c,S,col);
  gIn(c,P,()=>{c.fillStyle=sh;c.beginPath();c.ellipse(pl*.9,w*1.05,L*.75,w*.55,0,0,TAU);c.fill();});
  gP(c,P);gInk(c,S,null);
  // складка у костяшек и намёк на сомкнутые пальцы — только у кончиков, без «сарделек»
  gLine(c,S,['M',pl*1.0,-w*.7,'Q',pl*1.1,0,pl*1.0,w*.62],.35,rgba(S.ol,.35));
  gLine(c,S,['M',fe*.86,-tip*.22,'L',fe*.97,-tip*.18],.3,rgba(S.ol,.3));
  // большой палец — отдельно, прижат к ладони
  const th=['M',pl*.12,w*.55,'C',pl*.42,w*1.12,pl*.78,w*1.32,pl*1.0,w*1.16,'C',pl*1.1,w*1.04,pl*1.02,w*.86,pl*.84,w*.78,'C',pl*.62,w*.7,pl*.38,w*.5,pl*.22,w*.32,'Z'];
  gP(c,th);gInk(c,S,col,.95);gIn(c,th,()=>{c.fillStyle=sh;c.fillRect(pl*.1,w*.95,L,w);});gP(c,th);gInk(c,S,null,.8);
  c.restore();};
window.gHand16old=old;})();
