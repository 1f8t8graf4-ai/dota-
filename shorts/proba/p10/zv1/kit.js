"use strict";
/* zv1 · общее: панорама Москвы (Кремль — Сити), бумага, стол, телефон, стакан, перо. Всё рисуется кодом, без картинок. */
window.ZK=(()=>{const K={};
  const R=(i,s)=>hsh(i*1.37+(s||0)*7.31);
  const rgb=(h)=>[parseInt(h.slice(1,3),16)/255,parseInt(h.slice(3,5),16)/255,parseInt(h.slice(5,7),16)/255];
  K.rgb=rgb;
  /* ---------------- Москва: полоса 3600×1200, горизонт (верх реки) на y=900 ----------------
     tod: 0 — ночь, 1 — вечер (закат за Сити). Кэш на каждый tod. */
  const PW=3600,PH=1200,HZ=900,PC={};
  function glassTower(c,x,w,h,o){// стеклянная башня: основание x..x+w на HZ, верх — многоугольник
    const top=o.top||[[x,HZ-h],[x+w,HZ-h]],pts=[[x,HZ+20],...top,[x+w,HZ+20]];
    c.save();poly(c,pts);c.clip();
    c.fillStyle=lg(c,x,0,x+w,0,o.g);c.fillRect(x-5,HZ-h-200,w+10,h+260);
    // отражения — полосы неба наискось
    c.globalAlpha=o.refl||.18;for(let i=0;i<5;i++){const yy=HZ-h*(.15+i*.2);c.fillStyle=o.rc||'rgba(255,220,180,1)';c.beginPath();c.moveTo(x-5,yy);c.lineTo(x+w+5,yy-w*.5);c.lineTo(x+w+5,yy-w*.5+h*.05);c.lineTo(x-5,yy+h*.05);c.fill();}
    c.globalAlpha=1;
    // сетка этажей и окна
    const fl=o.fl||14;c.strokeStyle=o.grid||'rgba(10,16,30,.35)';c.lineWidth=1.2;for(let y=HZ;y>HZ-h-200;y-=fl){c.beginPath();c.moveTo(x,y);c.lineTo(x+w,y);c.stroke();}
    for(let xx=x;xx<x+w;xx+=o.col||9){c.beginPath();c.moveTo(xx,HZ);c.lineTo(xx,HZ-h-200);c.stroke();}
    const lit=o.lit||.25;for(let y=HZ-fl,j=0;y>HZ-h-200;y-=fl,j++)for(let xx=x+2,i=0;xx<x+w-4;xx+=o.col||9,i++){const r=R(i*131+j*17,x);if(r<lit){c.fillStyle=r<lit*.25?o.cool||'rgba(190,220,255,.8)':o.warm||'rgba(255,205,140,.85)';c.fillRect(xx,y+3,(o.col||9)-3,fl-6);}}
    // тень по одной грани
    c.fillStyle=lg(c,x,0,x+w,0,[[0,'rgba(0,0,0,0)'],[.55,'rgba(0,0,0,0)'],[1,o.shade||'rgba(5,8,20,.45)']]);c.fillRect(x,HZ-h-200,w,h+260);
    c.restore();
    if(o.light){c.strokeStyle=o.light;c.lineWidth=2;c.beginPath();c.moveTo(top[0][0],top[0][1]);for(const p of top)c.lineTo(p[0],p[1]);c.stroke();}
  }
  function redLight(c,x,y,a){c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,y,0,x,y,14);g.addColorStop(0,`rgba(255,60,40,${a})`);g.addColorStop(1,'rgba(255,60,40,0)');c.fillStyle=g;c.fillRect(x-14,y-14,28,28);c.restore();}
  function moskva(tod){if(PC[tod])return PC[tod];const cv=mk(PW,PH),c=cv.getContext('2d');const nt=tod===0;
    // небо в полосе прозрачное — небо рисует кадр; тут только город и река
    // дальний город: дымка, низкие кварталы
    for(let L=1;L<3;L++){const base=[[44,54,82],[30,38,62],[22,27,46]][L],dz=nt?1:1.35,col=`rgb(${base.map(v=>Math.round(v*dz+(nt?0:(L===0?40:20)))).join(',')})`;
      let x=-20;let i=0;while(x<PW){const w=30+R(i,L)*90,h=(L===0?40:L===1?70:100)+R(i+5,L)*(L===0?60:110);c.fillStyle=col;c.fillRect(x,HZ-h+L*6,w+2,h+30);
        const lr=nt?.32:.1;for(let y=HZ-h+L*6+6;y<HZ+10;y+=9)for(let xx=x+3;xx<x+w-3;xx+=7)if(R(xx*3+y,L)<lr){c.fillStyle=R(xx+y,9)<.7?`rgba(255,200,130,${nt?.75:.5})`:`rgba(200,225,255,${nt?.6:.4})`;c.fillRect(xx,y,3,3);}
        x+=w+(R(i+9,L)<.2?20:0);i++;}
      if(L===0){c.fillStyle=nt?'rgba(40,50,90,.35)':'rgba(230,150,120,.28)';c.fillRect(0,HZ-200,PW,230);}}
    // ---- Кремль (x 250–1350) ----
    const kx0=250,kx1=1350,wallH=52,brick=nt?'#5a2620':'#8e3a2c',brickD=nt?'#3a1814':'#5e241b';
    c.fillStyle=brickD;c.fillRect(kx0,HZ-wallH,kx1-kx0,wallH+30);c.fillStyle=brick;c.fillRect(kx0,HZ-wallH,kx1-kx0,10);
    for(let x=kx0;x<kx1;x+=22){c.fillStyle=brick;poly(c,[[x,HZ-wallH],[x+4,HZ-wallH-14],[x+8,HZ-wallH-10],[x+12,HZ-wallH-14],[x+16,HZ-wallH]]);c.fill();}
    // соборы за стеной: белые объёмы и золотые купола
    const gold=nt?['#ffd27a','#a8742a']:['#ffe2a0','#c08a36'];
    const domes=[[640,HZ-150,26],[690,HZ-170,32],[740,HZ-150,26],[700,HZ-120,20],[900,HZ-130,22],[950,HZ-140,26],[1000,HZ-125,20]];
    c.fillStyle=nt?'#b9b3a6':'#efe6d4';c.fillRect(600,HZ-130,180,90);c.fillRect(870,HZ-115,160,80);
    c.fillStyle=nt?'#8d877c':'#cfc3ab';c.fillRect(600,HZ-130,60,90);
    // Иван Великий
    c.fillStyle=nt?'#c9c2b4':'#f4ecdc';c.fillRect(800,HZ-300,46,230);c.fillRect(806,HZ-345,34,50);c.fillStyle=nt?'#99928a':'#d6cab3';c.fillRect(800,HZ-300,15,230);
    for(const [x,y,r] of domes.concat([[823,HZ-352,20]])){c.fillStyle=lg(c,x-r,0,x+r,0,[[0,gold[1]],[.35,gold[0]],[1,gold[1]]]);c.beginPath();c.moveTo(x-r,y+r*.6);c.quadraticCurveTo(x-r*1.15,y-r*.6,x,y-r*1.35);c.quadraticCurveTo(x+r*1.15,y-r*.6,x+r,y+r*.6);c.fill();c.fillStyle=gold[0];c.fillRect(x-1.2,y-r*1.35-16,2.4,16);c.fillRect(x-6,y-r*1.35-10,12,2);}
    // башни стены: тело кирпич, шатёр зелёный, звезда
    const tw=(x,h,w,star)=>{c.fillStyle=brick;c.fillRect(x-w/2,HZ-h,w,h+20);c.fillStyle=brickD;c.fillRect(x+w*.15,HZ-h,w*.35,h+20);
      c.fillStyle=nt?'#1e4a3a':'#2f6b52';poly(c,[[x-w*.62,HZ-h],[x,HZ-h-h*.9],[x+w*.62,HZ-h]]);c.fill();c.fillStyle=nt?'#163628':'#21503c';poly(c,[[x,HZ-h],[x,HZ-h-h*.9],[x+w*.62,HZ-h]]);c.fill();
      if(star){const sy=HZ-h-h*.9-12;c.save();c.translate(x,sy);c.fillStyle='#ff3b2e';c.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,rr=k%2?5:12;c.lineTo(Math.cos(a)*rr,Math.sin(a)*rr);}c.fill();c.restore();
        c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,sy,0,x,sy,40);g.addColorStop(0,'rgba(255,70,50,.55)');g.addColorStop(1,'rgba(255,70,50,0)');c.fillStyle=g;c.fillRect(x-40,sy-40,80,80);c.restore();}};
    tw(kx0+10,80,40,false);tw(470,95,42,true);tw(1340,90,44,true);tw(1120,72,36,false);
    // Спасская: ярусы, часы, шатёр, звезда
    {const x=560,h=210;c.fillStyle=brick;c.fillRect(x-38,HZ-h,76,h+20);c.fillRect(x-30,HZ-h-60,60,62);c.fillRect(x-22,HZ-h-110,44,52);c.fillStyle=brickD;c.fillRect(x+6,HZ-h,32,h+20);c.fillRect(x+4,HZ-h-60,26,62);
      c.fillStyle=nt?'#2a2a3a':'#1b2340';c.beginPath();c.arc(x,HZ-h+28,19,0,TAU);c.fill();c.strokeStyle=gold[0];c.lineWidth=3;c.stroke();c.strokeStyle=gold[0];c.lineWidth=2;c.beginPath();c.moveTo(x,HZ-h+28);c.lineTo(x,HZ-h+16);c.moveTo(x,HZ-h+28);c.lineTo(x+9,HZ-h+30);c.stroke();
      c.fillStyle=nt?'#1e4a3a':'#2f6b52';poly(c,[[x-26,HZ-h-110],[x,HZ-h-235],[x+26,HZ-h-110]]);c.fill();
      const sy=HZ-h-250;c.save();c.translate(x,sy);c.fillStyle='#ff3b2e';c.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,rr=k%2?6:15;c.lineTo(Math.cos(a)*rr,Math.sin(a)*rr);}c.fill();c.restore();
      c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,sy,0,x,sy,60);g.addColorStop(0,'rgba(255,70,50,.6)');g.addColorStop(1,'rgba(255,70,50,0)');c.fillStyle=g;c.fillRect(x-60,sy-60,120,120);c.restore();}
    if(nt){// подсветка стены и соборов снизу
      c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,0,HZ-260,0,HZ,[[0,'rgba(255,180,90,0)'],[1,'rgba(255,170,90,.22)']]);c.fillRect(kx0,HZ-260,kx1-kx0,260);c.restore();}
    // ---- сталинская высотка (x ~1700) ----
    {const x=1720,st=nt?'#5e5a58':'#c9b9a3',sd=nt?'#3c3836':'#97866f';
      const tier=(w,y0,h)=>{c.fillStyle=st;c.fillRect(x-w/2,y0-h,w,h);c.fillStyle=sd;c.fillRect(x+w*.18,y0-h,w*.32,h);
        const lr=nt?.45:.12;for(let y=y0-h+6;y<y0-4;y+=10)for(let xx=x-w/2+5;xx<x+w/2-5;xx+=9)if(R(xx*7+y,4)<lr){c.fillStyle='rgba(255,210,140,.8)';c.fillRect(xx,y,4,5);}};
      tier(320,HZ,150);tier(220,HZ-150,90);tier(150,HZ-240,80);tier(100,HZ-320,70);tier(60,HZ-390,60);
      c.fillStyle=sd;poly(c,[[x-22,HZ-450],[x,HZ-560],[x+22,HZ-450]]);c.fill();c.fillStyle=gold[0];c.fillRect(x-2,HZ-610,4,60);
      const sy=HZ-618;c.save();c.translate(x,sy);c.fillStyle=nt?'#ff4a3a':'#e8b860';c.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,rr=k%2?6:14;c.lineTo(Math.cos(a)*rr,Math.sin(a)*rr);}c.fill();c.restore();
      c.fillStyle=st;c.fillRect(x-300,HZ-90,140,90);c.fillRect(x+160,HZ-90,140,90);}
    // ---- Москва-Сити (x 2350–3250) ----
    const G=nt?{a:'#16243f',b:'#2b4a78',c:'#4d6f9e',d:'#13203a'}:{a:'#2f3f5e',b:'#6c86a8',c:'#e6b48a',d:'#29344c'};
    const lit=nt?.42:.12;
    glassTower(c,2350,110,420,{g:[[0,G.d],[.4,G.b],[1,G.a]],lit,top:[[2350,HZ-420],[2460,HZ-440]],fl:13,col:9,refl:nt?.12:.22});                       // «Город столиц» низкая
    glassTower(c,2480,95,610,{g:[[0,G.a],[.5,G.c],[1,G.d]],lit,top:[[2480,HZ-600],[2527,HZ-690],[2575,HZ-610]],fl:12,col:8,refl:nt?.1:.25});            // «Эволюция»
    glassTower(c,2600,130,860,{g:[[0,G.d],[.35,G.b],[.7,G.c],[1,G.a]],lit,top:[[2600,HZ-830],[2665,HZ-900],[2730,HZ-860]],fl:12,col:9,refl:nt?.12:.28}); // «Федерация»
    c.fillStyle='#cfd8e6';c.fillRect(2664,HZ-990,3,95);redLight(c,2665,HZ-992,.95);
    glassTower(c,2745,110,760,{g:[[0,nt?'#3a2a1c':'#7a5228'],[.5,nt?'#7a5a32':'#e0a85a'],[1,nt?'#2a1e14':'#6a4420']],lit,top:[[2745,HZ-700],[2800,HZ-790],[2855,HZ-720]],fl:12,col:8,warm:'rgba(255,215,150,.9)',refl:.2});   // «Меркурий» (бронза)
    glassTower(c,2870,120,700,{g:[[0,G.a],[.6,G.b],[1,G.d]],lit,top:[[2870,HZ-690],[2930,HZ-720],[2990,HZ-700]],fl:12,col:9,refl:nt?.1:.22});                                                 // «ОКО»
    glassTower(c,3005,90,520,{g:[[0,G.d],[.5,G.b],[1,G.a]],lit,top:[[3005,HZ-520],[3095,HZ-505]],fl:12,col:9});
    glassTower(c,3110,140,380,{g:[[0,G.a],[.5,G.c],[1,G.d]],lit,top:[[3110,HZ-380],[3250,HZ-370]],fl:13,col:10});
    for(const [x,y] of [[2527,HZ-692],[2800,HZ-792],[2930,HZ-722],[3050,HZ-522]])redLight(c,x,y,.85);
    // ---- набережная и река ----
    c.fillStyle=nt?'#1b1d26':'#3b3238';c.fillRect(0,HZ,PW,22);
    c.fillStyle=lg(c,0,HZ+22,0,PH,nt?[[0,'#0b1020'],[1,'#05070d']]:[[0,'#3e3b52'],[.5,'#2a2940'],[1,'#191826']]);c.fillRect(0,HZ+22,PW,PH-HZ);
    // фонари набережной
    for(let x=10;x<PW;x+=46){c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,HZ+4,0,x,HZ+4,16);g.addColorStop(0,'rgba(255,200,120,.9)');g.addColorStop(1,'rgba(255,200,120,0)');c.fillStyle=g;c.fillRect(x-16,HZ-12,32,32);c.restore();}
    // мост: арка с огнями (x 1350–2250)
    c.strokeStyle=nt?'#2c2a30':'#4a3e42';c.lineWidth=16;c.beginPath();c.moveTo(1350,HZ+40);c.quadraticCurveTo(1800,HZ-60,2250,HZ+40);c.stroke();
    c.lineWidth=6;c.beginPath();c.moveTo(1350,HZ+20);c.lineTo(2250,HZ+20);c.stroke();
    for(let k=0;k<=16;k++){const u=k/16,x=1350+900*u,y=(1-u)*(1-u)*(HZ+40)+2*u*(1-u)*(HZ-60)+u*u*(HZ+40);c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,y,0,x,y,12);g.addColorStop(0,'rgba(255,215,150,.9)');g.addColorStop(1,'rgba(255,215,150,0)');c.fillStyle=g;c.fillRect(x-12,y-12,24,24);c.restore();}
    PC[tod]=cv;return cv;}

  /* дальний город без ориентиров: полоса PW×PH, горизонт HZ */
  const FC={};K.far=tod=>{if(FC[tod])return FC[tod];const cv=mk(PW,PH),c=cv.getContext('2d'),nt=tod===0;
    for(let L=0;L<2;L++){const base=[[40,50,78],[30,38,62]][L],col=`rgb(${base.map(v=>Math.round(v*(nt?1:1.5)+(nt?0:50))).join(',')})`;let x=-20,i=0;
      while(x<PW){const w=24+R(i,L+20)*70,h=30+R(i+5,L+20)*(L?120:70);c.fillStyle=col;c.fillRect(x,HZ-h,w+2,h+30);
        for(let y=HZ-h+5;y<HZ;y+=8)for(let xx=x+3;xx<x+w-3;xx+=6)if(R(xx*3+y,L+30)<(nt?.3:.08)){c.fillStyle=`rgba(255,205,140,${nt?.7:.45})`;c.fillRect(xx,y,2,3);}
        x+=w+2;i++;}
      if(L===0){c.fillStyle=nt?'rgba(30,40,80,.5)':'rgba(235,160,125,.45)';c.fillRect(0,HZ-200,PW,230);}}
    FC[tod]=cv;return cv;};
  /* кусок полосы [bx0,bx1] в масштабе s: bx0 → экранный x, горизонт → Yh; dark — затемнить (для дымки ставим haze) */
  K.crop=(c,cv,bx0,bx1,s,x,Yh,o)=>{o=o||{};const y0=o.y0??0,y1=o.y1??K.HZ+(o.below??60);c.save();c.globalAlpha=o.a??1;c.drawImage(cv,bx0,y0,bx1-bx0,y1-y0,x,Yh-(K.HZ-y0)*s,(bx1-bx0)*s,(y1-y0)*s);
    if(o.haze){c.globalAlpha=o.haze;c.globalCompositeOperation='source-atop';}c.restore();};
  K.moskva=moskva;K.PW=PW;K.PH=PH;K.HZ=HZ;
  /* небо: tod 0 ночь, 1 закат */
  K.sky=(c,tod,y0,y1)=>{c.fillStyle=lg(c,0,y0,0,y1,tod?[[0,'#1c2640'],[.45,'#4f4a6a'],[.75,'#c9826a'],[1,'#f2b27a']]:[[0,'#04060e'],[.6,'#0d1430'],[1,'#2a2a48']]);c.fillRect(0,0,W,H);};
  /* отражения огней в реке: (прямоугольник кадра, где река) */
  K.river=(c,t,x0,y0,w,h,sx,ox)=>{c.save();c.beginPath();c.rect(x0,y0,w,h);c.clip();c.globalCompositeOperation='lighter';
    for(let i=0;i<120;i++){const px=((R(i,3)*PW*sx-ox)%(w+200)+w+200)%(w+200)-100+x0,warm=R(i,5)<.7,len=h*(.25+R(i,6)*.6),ww=2+R(i,7)*5;
      for(let k=0;k<6;k++){const yy=y0+k*len/6,wob=Math.sin(t*3+i+k*1.3)*ww*.8;c.fillStyle=warm?`rgba(255,190,110,${.18*(1-k/6)})`:`rgba(170,200,255,${.14*(1-k/6)})`;c.fillRect(px+wob,yy,ww*(1+k*.15),len/6-2);}}
    c.restore();};
  /* ---------------- бумага: содержимое во внеэкранный холст + перенос матрицей (аффинно) ---------------- */
  const SH={};K.sheet=(key,w,h,draw)=>{if(SH[key])return SH[key];const cv=mk(w,h),x=cv.getContext('2d');draw(x,w,h);SH[key]=cv;return cv;};
  /* положить лист: центр (x,y), ширина на экране ww, поворот a, «наклон к нам» squash (1 — сверху), тень */
  K.lay=(c,cv,x,y,ww,a,sq,sh)=>{const k=ww/cv.width;c.save();c.translate(x,y);c.rotate(a||0);c.scale(k,k*(sq||1));
    if(sh!==0){c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=40*(sh||1)/k;c.shadowOffsetY=18*(sh||1)/k;c.fillStyle='#000';c.fillRect(-cv.width/2,-cv.height/2,cv.width,cv.height);c.restore();}
    c.drawImage(cv,-cv.width/2,-cv.height/2);c.restore();};
  /* текст на бумаге */
  K.pt=(x,s,px,py,o)=>{o=o||{};x.save();x.font=o.font||'600 28px Man';x.fillStyle=o.fill||'#1c2230';x.textAlign=o.align||'left';x.textBaseline='alphabetic';x.letterSpacing=(o.ls||0)+'px';x.fillText(s,px,py);x.restore();};
  K.paper=(x,w,h,tint)=>{x.fillStyle=tint||'#f6f2e8';x.fillRect(0,0,w,h);const r=rng(w+h);for(let i=0;i<900;i++){x.fillStyle=`rgba(120,100,70,${r()*.035})`;x.fillRect(r()*w,r()*h,1+r()*3,1+r()*3);}
    x.fillStyle=lg(x,0,0,w,h,[[0,'rgba(255,255,255,.25)'],[1,'rgba(0,0,0,.06)']]);x.fillRect(0,0,w,h);};
  K.lines=(x,x0,y0,w,n,step,col)=>{const r=rng(x0+y0);for(let i=0;i<n;i++){x.fillStyle=col||'rgba(40,46,60,.35)';x.fillRect(x0,y0+i*step,w*(.55+r()*.45),5);}};
  /* ---------------- стол: тёмный орех + пятно лампы ---------------- */
  K.table=(c,ox,oy,s,lamp)=>{c.fillStyle=lg(c,0,0,W,H,[[0,'#2a1a12'],[.5,'#1a100b'],[1,'#0d0806']]);c.fillRect(0,0,W,H);
    c.save();c.translate(ox,oy);c.scale(s,s);const r=rng(77);for(let i=0;i<220;i++){const y=r()*2600-500;c.strokeStyle=`rgba(${r()<.5?'90,55,35':'15,8,5'},${.25+r()*.25})`;c.lineWidth=1+r()*3;c.beginPath();c.moveTo(-600,y);c.bezierCurveTo(200,y+r()*40-20,700,y+r()*60-30,1700,y+r()*40-20);c.stroke();}c.restore();
    if(lamp){c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,lamp[0],lamp[1],0,lamp[0],lamp[1],lamp[2],[[0,'rgba(255,190,120,.42)'],[.5,'rgba(255,160,90,.16)'],[1,'rgba(255,150,80,0)']]);c.fillRect(0,0,W,H);c.restore();}};
  /* стакан сверху (r — радиус ободка): лёд, виски, блик */
  K.glassTop=(c,x,y,r,t,full)=>{c.save();c.fillStyle='rgba(0,0,0,.45)';ell(c,x+r*.25,y+r*.3,r*1.05,r*1.05);c.fill();
    c.fillStyle='rgba(210,225,240,.10)';ell(c,x,y,r,r);c.fill();
    if(full){c.fillStyle=rg(c,x-r*.2,y-r*.2,0,x,y,r*.92,[[0,'rgba(230,150,60,.95)'],[1,'rgba(140,70,20,.95)']]);ell(c,x,y,r*.9,r*.9);c.fill();
      for(const [dx,dy,s,a] of [[-.25,-.15,.42,.3],[.22,.18,.38,-.2],[.1,-.35,.3,.8]]){c.save();c.translate(x+dx*r,y+dy*r);c.rotate(a+t*.05);c.fillStyle='rgba(240,248,255,.55)';rr(c,-s*r/2,-s*r/2,s*r,s*r,s*r*.25);c.fill();c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=2;c.stroke();c.restore();}}
    c.strokeStyle='rgba(235,245,255,.75)';c.lineWidth=Math.max(2,r*.07);ell(c,x,y,r,r);c.stroke();
    c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=Math.max(1.5,r*.04);c.beginPath();c.arc(x,y,r*.93,-2.4,-1.4);c.stroke();c.restore();};
  /* перо (самопишущее, как в «Подписи»): кончик в (x,y), направление a */
  K.pen=(c,x,y,a,s)=>{s=s||1;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);
    c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(60,26,260,16,.06,0,TAU);c.fill();
    c.fillStyle=lg(c,0,-14,0,14,[[0,'#d9b45a'],[.5,'#fff2c0'],[1,'#8a6420']]);c.beginPath();c.moveTo(0,0);c.lineTo(40,-9);c.lineTo(46,9);c.closePath();c.fill();
    c.fillStyle=lg(c,0,-16,0,16,[[0,'#2a2f3a'],[.45,'#6b7484'],[1,'#0d1016']]);rr(c,44,-15,330,30,14);c.fill();
    c.fillStyle=lg(c,0,-16,0,16,[[0,'#b88a30'],[.5,'#ffe7a3'],[1,'#7a5618']]);c.fillRect(150,-15,10,30);c.fillRect(330,-15,8,30);c.restore();};
  /* телефон на столе (сверху): экран — функция scr(x,w,h) */
  K.phone=(c,x,y,a,w,scr,lit)=>{const h=w*2.05;c.save();c.translate(x,y);c.rotate(a);c.fillStyle='rgba(0,0,0,.5)';rr(c,-w/2+10,-h/2+16,w,h,w*.13);c.fill();
    c.fillStyle=lg(c,-w/2,0,w/2,0,[[0,'#1a1c22'],[.5,'#2c2f36'],[1,'#121318']]);rr(c,-w/2,-h/2,w,h,w*.13);c.fill();c.strokeStyle='rgba(200,210,225,.35)';c.lineWidth=2;c.stroke();
    const sw=w*.88,sh=h*.86;c.save();rr(c,-sw/2,-sh/2,sw,sh,w*.06);c.clip();c.fillStyle='#05070b';c.fillRect(-sw/2,-sh/2,sw,sh);if(scr){c.translate(-sw/2,-sh/2);scr(c,sw,sh);}c.restore();
    c.fillStyle='rgba(255,255,255,.06)';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w*.1,-h/2);c.lineTo(-w/2,h*.1);c.fill();c.restore();
    if(lit){c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,x,y,0,x,y,w*1.6,[[0,`rgba(140,180,255,${.22*lit})`],[1,'rgba(140,180,255,0)']]);c.fillRect(x-w*2,y-w*3,w*4,w*6);c.restore();}};
  return K;})();
