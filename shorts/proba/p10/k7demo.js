"use strict";
/* Лист проб kit7: node render.mjs k7demo - <папка> shots 1 */
CLIP.fonts=['900 40px Mont','700 40px Man','700 40px Cav','700 40px Osw','600 40px JBM'];
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{c.fillStyle='#000';c.fillRect(0,0,W,H);const PW=540,PH=640;
  const panel=(i,fn)=>{const x=(i%2)*PW,y=Math.floor(i/2)*PH;c.save();c.beginPath();c.rect(x,y,PW,PH);c.clip();c.translate(x,y);fn(c);c.restore();};
  // 1. телефон на тёмном стекле
  panel(0,g=>{g.fillStyle=LG(g,0,0,0,PH,[[0,'#0d1422'],[1,'#03050a']]);g.fillRect(0,0,PW,PH);
    const cam=cam3({...lookAt([0,-520,-210],[0,0,40],1300,0),cx:270,cy:320});
    const face=K7.phoneFace('d1',(x,sx,sy,sw,sh)=>{K7.lockBg(x,sx,sy,sw,sh);K7.status(x,sx,sy,sw);tx(x,'09:14',sx+sw/2,sy+sh*.22,{f:'M',w:300,s:sw*.26,c:'#fff'});
      K7.notif(x,sx,sy+sh*.36,sw,{a:'Шеф',b:'Зайди ко мне. Срочно',ic:'#2bb34a'});K7.notif(x,sx,sy+sh*.36+sw*.21,sw,{a:'Пропущенные',b:'7 вызовов',ic:'#e0453a',g:'☎'});});
    const P=cam.P(0,0,40);K7.screenGlow(g,P[0],P[1],260,'#5a8cff',.35);
    K7.phone3(g,cam,{x:0,z:40,w:58,a:.18,face,sheenK:.4});});
  // 2. стаканы
  panel(1,g=>{g.fillStyle=LG(g,0,0,0,PH,[[0,'#1a0f18'],[.62,'#120a10'],[1,'#050306']]);g.fillRect(0,0,PW,PH);
    g.drawImage(bokeh('k7d',PW,420,26,['#ff4fa8','#ffb35a','#9a7bff'],14,60,5,4),0,0);
    g.fillStyle=LG(g,0,430,0,PH,[[0,'#1c1620'],[1,'#07050a']]);g.fillRect(0,430,PW,PH-430);
    K7.reflect(g,470,x=>{K7.tumbler(x,{x:180,yb:470,R:80,h:170,lvl:.45,t:1});K7.tumbler(x,{x:360,yb:470,R:80,h:170,lvl:.45,t:1.5,light:1});});
    K7.tumbler(g,{x:180,yb:470,R:80,h:170,lvl:.45,t:1});K7.tumbler(g,{x:360,yb:470,R:80,h:170,lvl:.45,t:1.5,light:1});});
  // 3. доска и полароид
  panel(2,g=>{g.drawImage(K7.cork(),0,0,PW,PH);const im=mkc(200,200),ix=im.getContext('2d');ix.fillStyle=LG(ix,0,0,0,200,[[0,'#3a3f55'],[1,'#121420']]);ix.fillRect(0,0,200,200);
    K7.polaroid(g,180,260,200,-.08,im,'ШЕФ — подпись');K7.polaroid(g,380,300,180,.07,im,'МИША — деньги');K7.pin(g,180,150,12);K7.pin(g,380,200,12);K7.thread(g,180,150,380,200,1,80);});
  // 4. цифры
  panel(3,g=>{g.fillStyle='#120607';g.fillRect(0,0,PW,PH);K7.bigNum(g,'−600 000 $',270,280,{s:96,depth:10,glow:'rgba(255,60,40,.5)'});
    tx(g,'В КАССЕ КЛУБА',270,370,{f:'J',w:600,s:26,c:'rgba(255,200,190,.8)',ls:8});});
  // 5. табло
  panel(4,g=>{g.fillStyle='#0b0b0f';g.fillRect(0,0,PW,PH);K7.flap(g,120,200,140,200,3,3,0);K7.flap(g,280,200,140,200,1,0,.3);});
  // 6. неон
  panel(5,g=>{g.fillStyle='#120c12';g.fillRect(0,0,PW,PH);K7.neonText(g,'Misha',270,250,{font:'700 150px Cav',col:'#ff3fa8',lw:9,on:1});K7.neonText(g,'CLUB',270,400,{font:'300 70px Osw',col:'#7fdcff',lw:5,on:.0,ls:20});});
  // подписи
  for(let i=0;i<6;i++)tx(c,['телефон 4S','стаканы','доска','цифры','табло','неон'][i],(i%2)*PW+20,Math.floor(i/2)*PH+40,{f:'M',w:700,s:26,c:'rgba(255,255,255,.7)',al:'left'});};
