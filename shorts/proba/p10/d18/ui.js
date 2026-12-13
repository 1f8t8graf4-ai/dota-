"use strict";
/* d18 · экраны и бумажки: современный айфон (рамка, остров, строка статуса) и его экраны — набор номера, звонок, «абонент недоступен»,
   пропуск банка, чёрная карта, чек терминала. Всё рисуется в свой холст и кладётся в кадр аффинно (U.put) — на предмет в 3D или на весь экран. */
window.D8=window.D8||{};
(()=>{const D=window.D8,U=D.u={};
  const SF='Mont';
  U.cv={};U.c=(k,w,h)=>{let c=U.cv[k];if(!c||c.width!==w||c.height!==h){c=U.cv[k]=mk(w,h);}const x=c.getContext('2d');reset(x);x.clearRect(0,0,w,h);return x;};
  /* картинка на параллелограмм: p0 — левый верх, p1 — правый верх, p3 — левый низ (экранные точки) */
  U.put=(c,img,p0,p1,p3,a)=>{const w=img.width,h=img.height;c.save();c.globalAlpha=a===undefined?1:a;c.setTransform((p1[0]-p0[0])/w,(p1[1]-p0[1])/w,(p3[0]-p0[0])/h,(p3[1]-p0[1])/h,p0[0],p0[1]);c.drawImage(img,0,0);c.restore();};
  /* ---------- айфон ---------- */
  const PW=760,PH=1600;  // экран телефона в своих пикселях (≈ 393×827 pt ×1,93)
  U.status=(x,o)=>{o=o||{};x.fillStyle=o.ink||'#fff';x.font=`600 34px ${SF}`;x.textBaseline='middle';x.textAlign='left';x.fillText(o.time||'5:47',72,62);
    // сеть, вайфай, батарея
    const bx=PW-150;for(let i=0;i<4;i++){x.globalAlpha=i<(o.bars??2)?1:.3;x.fillRect(bx-95+i*13,70-8-i*5,9,10+i*5);}x.globalAlpha=1;
    x.strokeStyle=o.ink||'#fff';x.lineWidth=2.5;rr(x,bx,50,56,26,8);x.stroke();x.fillStyle=o.batC||'#ff453a';rr(x,bx+4,54,Math.max(4,48*(o.bat??.04)),18,5);x.fill();x.fillStyle=o.ink||'#fff';x.fillRect(bx+58,58,4,10);
    x.fillStyle='#000';rr(x,PW/2-118,26,236,70,35);x.fill();};
  U.phone=(screen)=>{const F=U.c('phoneF',PW+60,PH+60);// рамка вокруг экрана
    F.fillStyle=lg(F,0,0,PW+60,0,[[0,'#3b3d42'],[.08,'#8e9096'],[.5,'#56585d'],[.92,'#9a9ca2'],[1,'#3b3d42']]);rr(F,0,0,PW+60,PH+60,118);F.fill();
    F.fillStyle='#050506';rr(F,10,10,PW+40,PH+40,110);F.fill();F.save();rr(F,30,30,PW,PH,92);F.clip();F.drawImage(screen.canvas,30,30);
    // стекло: мягкий отсвет
    F.fillStyle=lg(F,0,0,PW,PH,[[0,'rgba(255,255,255,.06)'],[.45,'rgba(255,255,255,0)'],[1,'rgba(255,255,255,.03)']]);F.fillRect(30,30,PW,PH);F.restore();return F.canvas;};
  /* трещина по стеклу (в своих пикселях экрана) */
  U.crack=(x,seed)=>{x.save();x.strokeStyle='rgba(255,255,255,.38)';x.lineWidth=1.6;const r=rng(seed||5),cx=PW*.78,cy=PH*.2;
    for(let k=0;k<7;k++){let px=cx,py=cy,a=r()*TAU;x.beginPath();x.moveTo(px,py);for(let j=0;j<6+r()*6;j++){a+=(r()-.5)*.8;const l=40+r()*90;px+=Math.cos(a)*l;py+=Math.sin(a)*l;x.lineTo(px,py);}x.stroke();}
    x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=1;x.translate(1.5,1.5);x.restore();};
  const ico=(x,kind,cx,cy,r)=>{x.save();x.translate(cx,cy);x.strokeStyle='#fff';x.fillStyle='#fff';x.lineWidth=r*.09;x.lineCap='round';x.lineJoin='round';
    if(kind==='mute'){x.beginPath();x.roundRect(-r*.16,-r*.42,r*.32,r*.56,r*.16);x.fill();x.beginPath();x.arc(0,-r*.04,r*.3,0,Math.PI);x.stroke();x.beginPath();x.moveTo(0,r*.26);x.lineTo(0,r*.42);x.stroke();x.beginPath();x.moveTo(-r*.42,-r*.42);x.lineTo(r*.42,r*.42);x.stroke();}
    else if(kind==='keys'){for(let i=0;i<3;i++)for(let j=0;j<3;j++){x.beginPath();x.arc((i-1)*r*.3,(j-1)*r*.3,r*.09,0,TAU);x.fill();}}
    else if(kind==='spk'){x.beginPath();x.moveTo(-r*.4,-r*.14);x.lineTo(-r*.2,-r*.14);x.lineTo(0,-r*.34);x.lineTo(0,r*.34);x.lineTo(-r*.2,r*.14);x.lineTo(-r*.4,r*.14);x.closePath();x.fill();
      for(const k of [.2,.36]){x.beginPath();x.arc(r*.02,0,r*k,-.8,.8);x.stroke();}}
    else if(kind==='add'){x.beginPath();x.moveTo(-r*.34,0);x.lineTo(r*.34,0);x.moveTo(0,-r*.34);x.lineTo(0,r*.34);x.stroke();}
    else if(kind==='cam'){x.beginPath();x.roundRect(-r*.42,-r*.22,r*.56,r*.44,r*.08);x.fill();x.beginPath();x.moveTo(r*.18,-r*.06);x.lineTo(r*.42,-r*.22);x.lineTo(r*.42,r*.22);x.lineTo(r*.18,r*.06);x.closePath();x.fill();}
    else if(kind==='user'){x.beginPath();x.arc(0,-r*.14,r*.17,0,TAU);x.fill();x.beginPath();x.arc(0,r*.42,r*.32,Math.PI,0);x.fill();}
    else if(kind==='end'){x.rotate(2.36);x.beginPath();x.moveTo(-r*.36,-r*.1);x.quadraticCurveTo(0,-r*.32,r*.36,-r*.1);x.lineTo(r*.3,r*.08);x.lineTo(r*.14,r*.02);x.lineTo(r*.12,-r*.08);x.quadraticCurveTo(0,-r*.12,-r*.12,-r*.08);x.lineTo(-r*.14,r*.02);x.lineTo(-r*.3,r*.08);x.closePath();x.fill();}
    x.restore();};
  /* звонок: o.name, o.sub (строка под именем), o.blur — фон-картинка */
  U.callScreen=(o)=>{const x=U.c('scr',PW,PH);x.fillStyle=lg(x,0,0,0,PH,[[0,'#2a2f3a'],[.5,'#1a1d24'],[1,'#0d0e12']]);x.fillRect(0,0,PW,PH);
    if(o.glow){x.fillStyle=rg(x,PW*.5,PH*.25,10,PW*.5,PH*.25,PW,[[0,o.glow],[1,'rgba(0,0,0,0)']]);x.fillRect(0,0,PW,PH);}
    U.status(x,o);x.textAlign='center';x.fillStyle='#fff';x.font=`600 96px ${SF}`;x.fillText(o.name,PW/2,300);
    x.fillStyle='rgba(235,235,245,.6)';x.font=`500 40px ${SF}`;x.fillText(o.sub,PW/2,385);
    if(o.btns!==false){const ks=[['mute','звук выкл.'],['keys','клавиши'],['spk','динамик'],['add','добавить'],['cam','FaceTime'],['user','контакты']];
      ks.forEach(([k,l],i)=>{const cx=PW/2+(i%3-1)*210,cy=PH-640+Math.floor(i/3)*235;x.fillStyle=k==='spk'&&o.spk?'rgba(255,255,255,.9)':'rgba(255,255,255,.16)';x.beginPath();x.arc(cx,cy,72,0,TAU);x.fill();
        if(k==='spk'&&o.spk){x.save();x.globalCompositeOperation='destination-out';ico(x,k,cx,cy,72);x.restore();}else ico(x,k,cx,cy,72);
        x.fillStyle='#fff';x.font=`500 26px ${SF}`;x.fillText(l,cx,cy+102);});
      x.fillStyle='#ff3b30';x.beginPath();x.arc(PW/2,PH-215,76,0,TAU);x.fill();ico(x,'end',PW/2,PH-215,80);}
    x.fillStyle='rgba(255,255,255,.55)';rr(x,PW/2-110,PH-26,220,9,5);x.fill();if(o.crack)U.crack(x,o.crack);return x;};
  /* набор номера: o.num — набранные цифры, o.press — какая кнопка нажата (подсветка) */
  U.dialScreen=(o)=>{const x=U.c('scr',PW,PH);x.fillStyle='#000';x.fillRect(0,0,PW,PH);U.status(x,o);x.textAlign='center';x.textBaseline='middle';
    x.fillStyle='#fff';x.font=`400 92px ${SF}`;x.fillText(o.num||'',PW/2,330);if(o.num==='112'){x.fillStyle='#ff453a';x.font=`600 30px ${SF}`;x.fillText('Экстренный вызов',PW/2,410);}
    const K=['1','2','3','4','5','6','7','8','9','*','0','#'],L=['','ABC','DEF','GHI','JKL','MNO','PQRS','TUV','WXYZ','','+',''];
    K.forEach((k,i)=>{const cx=PW/2+(i%3-1)*215,cy=620+Math.floor(i/3)*200,on=o.press===k;x.fillStyle=on?'rgba(255,255,255,.62)':'rgba(255,255,255,.17)';x.beginPath();x.arc(cx,cy,82,0,TAU);x.fill();
      x.fillStyle='#fff';x.font=`400 76px ${SF}`;x.fillText(k,cx,cy-(L[i]?10:0));if(L[i]){x.font=`600 20px ${SF}`;x.fillText(L[i],cx,cy+40);}});
    x.fillStyle=o.calling?'#30d158':'#30d158';x.beginPath();x.arc(PW/2,1430,82,0,TAU);x.fill();x.save();x.translate(PW/2,1430);x.scale(-1,1);ico(x,'end',0,0,84);x.restore();
    if(o.crack)U.crack(x,o.crack);return x;};
  /* ---------- бумажки и карты (в своих пикселях, 1 мм = 10 px) ---------- */
  U.pass=()=>{const x=U.c('pass',856,540);x.fillStyle='#f3f4f2';rr(x,0,0,856,540,32);x.fill();
    x.fillStyle='#123f8c';x.fillRect(0,0,856,120);x.fillStyle='#fff';x.font=`800 52px ${SF}`;x.textAlign='left';x.textBaseline='middle';x.fillText('МЕГАПОЛИС',48,62);x.font=`600 22px ${SF}`;x.fillText('банк',380,72);
    x.fillStyle='#c9ccd2';rr(x,48,160,200,250,12);x.fill();x.fillStyle='#9ea3ab';x.beginPath();x.arc(148,250,52,0,TAU);x.fill();x.beginPath();x.ellipse(148,380,92,70,0,Math.PI,0);x.fill();
    x.fillStyle='#1d2430';x.font=`700 36px ${SF}`;x.fillText('Вице-президент',290,200);x.fillStyle='#596273';x.font=`500 26px ${SF}`;x.fillText('Корпоративный блок',290,248);x.fillText('Пропуск № 0029',290,290);
    x.fillStyle='#cdb67a';rr(x,700,170,96,72,10);x.fill();x.strokeStyle='rgba(0,0,0,.25)';x.lineWidth=2;for(let i=1;i<3;i++){x.beginPath();x.moveTo(700,170+24*i);x.lineTo(796,170+24*i);x.stroke();}
    x.save();x.translate(428,400);x.rotate(-.08);x.fillStyle='rgba(214,32,32,.92)';x.fillRect(-460,-46,920,92);x.fillStyle='#fff';x.font=`900 50px ${SF}`;x.textAlign='center';x.fillText('ДОСТУП ЗАКРЫТ',0,4);x.restore();
    // грязь
    x.fillStyle='rgba(60,45,30,.22)';for(let i=0;i<14;i++){x.beginPath();x.ellipse(hsh(i*3)*856,hsh(i*5)*540,10+hsh(i)*40,6+hsh(i*7)*18,hsh(i*9)*3,0,TAU);x.fill();}return x.canvas;};
  U.card=()=>{const x=U.c('card',856,540);x.fillStyle=lg(x,0,0,856,540,[[0,'#1b1c20'],[.5,'#0c0c0e'],[1,'#202126']]);rr(x,0,0,856,540,34);x.fill();
    x.strokeStyle='rgba(255,255,255,.06)';for(let i=0;i<40;i++){x.beginPath();x.moveTo(0,i*14);x.lineTo(856,i*14+40);x.stroke();}
    x.fillStyle='#d6c08a';rr(x,90,190,120,92,14);x.fill();x.strokeStyle='rgba(0,0,0,.3)';x.lineWidth=2;for(let i=1;i<3;i++){x.beginPath();x.moveTo(90,190+30*i);x.lineTo(210,190+30*i);x.stroke();}
    x.fillStyle='#d8d8dc';x.font=`700 34px ${SF}`;x.textAlign='left';x.textBaseline='middle';x.fillText('MEGAPOLIS · PRIVATE',90,90);x.font=`600 44px ${SF}`;x.fillText('•••• •••• •••• 0029',90,380);
    x.font=`600 26px ${SF}`;x.fillStyle='#8a8b90';x.fillText('12/14',90,450);x.textAlign='right';x.font=`800 italic 46px ${SF}`;x.fillStyle='#e8e8ea';x.fillText('VISA',800,460);return x.canvas;};
  U.receipt=(o)=>{o=o||{};const x=U.c('rcpt',420,760);x.fillStyle='#e9e6dd';x.fillRect(0,0,420,760);x.fillStyle='#2b2b2b';x.textAlign='center';x.textBaseline='middle';x.font=`700 30px JBM`;
    const L=[['VELVET',0],['Москва, Тверская',1],['',0],['ОПЛАТА КАРТОЙ',0],['•••• 0029',1],['СУММА: 186 400 ₽',0],['',0],['ОТКАЗ',2],['недостаточно',1],['средств',1]];
    L.forEach(([s,k],i)=>{x.font=k===2?`800 62px JBM`:k===1?`500 26px JBM`:`700 30px JBM`;x.fillStyle=k===2?'#b3121f':'#2b2b2b';x.fillText(s,210,70+i*62);});
    x.fillStyle='rgba(0,0,0,.08)';for(let i=0;i<10;i++)x.fillRect(0,hsh(i*3)*760,420,2+hsh(i)*5);return x.canvas;};
})();
