"use strict";
/* d18 · глава 2 «Все хотят» (13,9–38,1 с): переговорная, уведомления, кабинет шефа, стройка клуба Миши, табло, сейф, банк, бар с Вадимом,
   переводы, отражение троих, терминал. Личное дело, календарь, «Рай» и подпись — готовые кадры теста 08.12 через мост (d18/bridge.js).
   Люди — силуэты против света (K.sil): лица в тени, только кромка света; руки не крупно. */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k,SC=D.sc,U=D.u;
  /* ---------- силуэт человека: x,y — центр головы, s — высота головы (px); o.body — цвет тела, o.rim — цвет кромки, o.side — откуда свет (−1 слева, 1 справа)
     o.hair: 'grey' | 'bald' | 'blond' | 'dark'; o.wide — ширина плеч; o.glass — бокал у груди; o.chair — спинка кресла */
  K.sil=(c,x,y,s,o)=>{o=o||{};const side=o.side??1,wd=o.wide||1,body=o.body||[.02,.022,.03],rim=o.rim||[1,.85,.65],ri=o.ri??.9,pr=o.prof||0,fat=o.fat||0;
    const head=(dx)=>{const X=x+dx;if(pr){// профиль: затылок, лоб, нос, губы, подбородок
        const d=pr;c.moveTo(X-d*s*.42,y-s*.05);c.bezierCurveTo(X-d*s*.46,y-s*.5,X-d*s*.05,y-s*.66,X+d*s*.28,y-s*.42);c.lineTo(X+d*s*.36,y-s*.12);c.lineTo(X+d*s*.47,y+s*.04);c.lineTo(X+d*s*.38,y+s*.1);
        c.lineTo(X+d*s*.4,y+s*.2);c.lineTo(X+d*s*.35,y+s*.26);c.lineTo(X+d*s*.36,y+s*.34);c.bezierCurveTo(X+d*s*.3,y+s*.5,X+d*s*.1,y+s*.52,X-d*s*.02,y+s*.46);
        c.lineTo(X-d*s*.06,y+s*.62);c.lineTo(X-d*s*.38,y+s*.62);c.bezierCurveTo(X-d*s*.44,y+s*.4,X-d*s*.48,y+s*.2,X-d*s*.42,y-s*.05);c.closePath();return;}
      c.moveTo(X-s*.36,y-s*.05);c.bezierCurveTo(X-s*.4,y-s*.48,X-s*.2,y-s*.6,X,y-s*.6);c.bezierCurveTo(X+s*.2,y-s*.6,X+s*.4,y-s*.48,X+s*.36,y-s*.05);
      c.quadraticCurveTo(X+s*.44,y-s*.02,X+s*.4,y+s*.14);c.quadraticCurveTo(X+s*.37,y+s*.17,X+s*.33,y+s*.15);c.bezierCurveTo(X+s*.3,y+s*.4,X+s*.14,y+s*.52,X,y+s*.52);
      c.bezierCurveTo(X-s*.14,y+s*.52,X-s*.3,y+s*.4,X-s*.33,y+s*.15);c.quadraticCurveTo(X-s*.37,y+s*.17,X-s*.4,y+s*.14);c.quadraticCurveTo(X-s*.44,y-s*.02,X-s*.36,y-s*.05);c.closePath();};
    const trunk=(dx)=>{const X=x+dx,sw=s*(1.32+fat*.25)*wd,nw=s*(.23+fat*.08);
      c.moveTo(X-nw,y+s*.36);c.lineTo(X+nw,y+s*.36);c.lineTo(X+nw*1.15,y+s*.72);
      c.bezierCurveTo(X+sw*.6,y+s*.78,X+sw*.92,y+s*.86,X+sw,y+s*1.12);c.quadraticCurveTo(X+sw*1.06,y+s*1.4,X+sw*1.04,y+s*1.9);   // плечо → рука
      c.lineTo(X+sw*1.0+fat*s*.2,H+60);c.lineTo(X-sw*1.0-fat*s*.2,H+60);c.lineTo(X-sw*1.04,y+s*1.9);c.quadraticCurveTo(X-sw*1.06,y+s*1.4,X-sw,y+s*1.12);
      c.bezierCurveTo(X-sw*.92,y+s*.86,X-sw*.6,y+s*.78,X-nw*1.15,y+s*.72);c.closePath();};
    const all=(dx)=>{c.beginPath();head(dx);trunk(dx);};
    c.save();if(o.blur)c.filter=`blur(${o.blur}px)`;const off=Math.max(2,s*.045);
    all(0);c.fillStyle=css(rim,ri);c.fill();all(-side*off);c.fillStyle=css(body);c.fill();
    // щель между рукой и корпусом (видно фон) — тень
    for(const sd of [-1,1]){const X=x-side*off+sd*s*(1.32+fat*.25)*wd*.86;c.strokeStyle=css(mul(body,.4));c.lineWidth=Math.max(1,s*.03);c.beginPath();c.moveTo(X,y+s*1.45);c.quadraticCurveTo(X-sd*s*.06,y+s*2.4,X-sd*s*.02,H);c.stroke();}
    if(o.suit){c.save();all(-side*off);c.clip();c.fillStyle=lg(c,x-side*s*1.6,0,x+side*s*1.6,0,[[0,css(mul(o.suit,.3))],[.55,css(mul(o.suit,.62))],[1,css(o.suit)]]);c.fillRect(x-s*2.5,y+s*.62,s*5,H);
      c.fillStyle=css(mul(o.suit,.2));c.beginPath();c.moveTo(x-s*.22,y+s*.72);c.lineTo(x,y+s*1.9);c.lineTo(x+s*.22,y+s*.72);c.closePath();c.fill();
      c.strokeStyle=css(mul(o.suit,.45));c.lineWidth=Math.max(1,s*.025);for(const sd of [-1,1]){c.beginPath();c.moveTo(x+sd*s*.25,y+s*.75);c.lineTo(x+sd*s*.5,y+s*1.25);c.lineTo(x+sd*s*.12,y+s*1.9);c.stroke();}c.restore();}
    else if(!pr){c.fillStyle=css(mix(body,[.9,.9,.92],.25));c.beginPath();c.moveTo(x-s*.18,y+s*.72);c.lineTo(x,y+s*1.05);c.lineTo(x+s*.18,y+s*.72);c.closePath();c.fill();}  // ворот рубашки
    // волосы по типу
    const hc=o.hair==='grey'?[.6,.6,.62]:o.hair==='blond'?[.82,.68,.4]:[.04,.035,.03];
    if(o.hair&&o.hair!=='bald'){c.save();c.beginPath();head(-side*off);c.clip();c.fillStyle=lg(c,x-side*s*.4,0,x+side*s*.4,0,[[0,css(mul(hc,.25))],[1,css(mul(hc,o.hair==='dark'?1:.85))]]);
      c.beginPath();if(o.hair==='blond'){c.moveTo(x-s*.5,y-s*.05);c.quadraticCurveTo(x-s*.45,y-s*.7,x+s*.1,y-s*.66);c.quadraticCurveTo(x+s*.55,y-s*.6,x+s*.5,y-s*.12);c.quadraticCurveTo(x+s*.1,y-s*.42,x-s*.1,y-s*.3);c.quadraticCurveTo(x-s*.35,y-s*.2,x-s*.5,y-s*.05);}
      else if(o.hair==='grey'){c.moveTo(x-s*.5,y);c.quadraticCurveTo(x-s*.5,y-s*.7,x,y-s*.68);c.quadraticCurveTo(x+s*.5,y-s*.7,x+s*.5,y);c.quadraticCurveTo(x+s*.25,y-s*.42,x,y-s*.44);c.quadraticCurveTo(x-s*.25,y-s*.42,x-s*.5,y);}
      else{c.moveTo(x-s*.5,y-s*.1);c.quadraticCurveTo(x-s*.48,y-s*.7,x,y-s*.66);c.quadraticCurveTo(x+s*.48,y-s*.7,x+s*.5,y-s*.1);c.quadraticCurveTo(x,y-s*.46,x-s*.5,y-s*.1);}
      c.fill();c.restore();}
    if(o.hair==='bald'){c.fillStyle=rg(c,x+side*s*.16,y-s*.32,0,x+side*s*.16,y-s*.32,s*.22,[[0,css(rim,.5*ri)],[1,css(rim,0)]]);c.fillRect(x-s,y-s,s*2,s*1.2);}
    if(o.glass){const gx=x+side*s*.55,gy=y+s*1.55,gs=s*.42;c.fillStyle=css(mix(body,rim,.1));c.beginPath();c.ellipse(gx,gy+gs*.55,gs*.62,gs*.48,0,0,TAU);c.fill();   // кисть у бокала
      c.fillStyle=lg(c,0,gy-gs*.2,0,gy+gs*.5,[[0,'rgba(255,170,70,.95)'],[1,'rgba(140,60,15,.95)']]);rr(c,gx-gs*.42,gy-gs*.12,gs*.84,gs*.62,gs*.08);c.fill();
      c.strokeStyle=css(rim,.85);c.lineWidth=Math.max(1,s*.025);rr(c,gx-gs*.45,gy-gs*.6,gs*.9,gs*1.12,gs*.1);c.stroke();c.fillStyle='rgba(255,255,255,.45)';c.fillRect(gx-gs*.33,gy-gs*.5,gs*.08,gs*.9);}
    c.restore();};
  /* ---------- люди моделью «Сумки» (bag2p man2): Миша в белом, шеф ---------- */
  if(window.PPL&&window.PEO){}
  try{PPL.misha={hair:[.7,.53,.44],hairD:[.6,.45,.37],jk:[.86,.85,.82],sh:[.1,.1,.12],tie:[.1,.1,.12],skin:[.74,.56,.46],coat:0};
    PEO.misha={jk:[.84,.83,.8],tr:[.8,.79,.76],sh:[.1,.1,.12],tie:[.12,.12,.14],skin:[.74,.56,.46],coat:0};}catch(e){console.error('PPL '+e);}
  /* ---------- 11 · веки открываются: переговорная на 40-м этаже, утро ---------- */
  function cityDay(c,yH,o){o=o||{};c.fillStyle=lg(c,0,0,0,yH,[[0,'#8fb3d8'],[.7,'#d9e6ef'],[1,'#f3efe6']]);c.fillRect(0,0,W,yH+400);
    for(let i=0;i<26;i++){const x=hsh(i*3.3)*W*1.3-120,w=40+hsh(i*5.1)*110,h=200+hsh(i*7.7)*(i%5===0?900:420),gl=hsh(i*9);
      c.fillStyle=lg(c,x,0,x+w,0,[[0,`rgba(${150+gl*40|0},${170+gl*30|0},${190+gl*20|0},.9)`],[1,`rgba(${110+gl*30|0},${130+gl*30|0},${160+gl*20|0},.9)`]]);c.fillRect(x+(o.px||0)*(.3+hsh(i)*.4),yH-h,w,h+400);}
    c.fillStyle='rgba(255,250,235,.35)';c.fillRect(0,yH-60,W,460);}
  SC.eyes_office=(c,lt,d,t)=>{const L=K.layer('off');cityDay(L,1150,{px:-lt*30});
    // рамы окна
    L.fillStyle='#2b2f36';for(const x of [180,620,1040])L.fillRect(x,0,26,H);L.fillRect(0,1150,W,30);
    // стол стеклом — отражение окна
    L.fillStyle=lg(L,0,1180,0,H,[[0,'rgba(40,46,56,.95)'],[1,'rgba(10,12,16,1)']]);L.fillRect(0,1180,W,H);L.save();L.globalAlpha=.25;L.translate(0,2360);L.scale(1,-1);L.drawImage(L.canvas,0,0,W,1180,0,0,W,1180);L.restore();
    // коллеги тянутся к тебе — силуэты против окна, размыты
    const lean=E.outC(lt/d);const ppl=[[170,820,105,-1,'dark'],[410,790,95,1,'grey'],[680,800,100,1,'dark'],[930,830,112,-1,'blond']];
    for(const [x,y,s,sd,hr] of ppl){K.sil(L,x+(540-x)*.08*lean,y+30*lean,s*(1+.1*lean),{side:sd,hair:hr,rim:[1,.95,.85],ri:.75,blur:11,fat:hr==='grey'?.6:0});}
    c.drawImage(L.canvas,0,0);c.save();c.globalCompositeOperation='screen';glow(c,820,520,520,[1,.95,.85],.55);c.restore();
    const bl=12*(1-E.outC(clamp(lt/.55)));if(bl>.3){const x=D.buf(5);x.drawImage(c.canvas,0,0);c.clearRect(0,0,W,H);c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.filter='none';}
    D.lidsOpen(c,lt,.5);};
  /* ---------- 12 · по стеклянному столу к тебе едут папки, планшет, телефоны ---------- */
  function slab(c,C,cen,w,h,ang,img,col,thick){const ca=Math.cos(ang),sa=Math.sin(ang),u=[ca*w/2,0,-sa*w/2],v=[sa*h/2,0,ca*h/2];
    const p0=K.add(K.sub(cen,u),v),p1=K.add(K.add(cen,u),v),p3=K.sub(K.sub(cen,u),v),p2=K.sub(K.add(cen,u),v);
    const sh=[p0,p1,p2,p3].map(p=>[p[0]+.01,p[1]-thick+.001,p[2]+.01]);fill3(c,C,sh,'rgba(0,0,0,.35)');
    fill3(c,C,[p0,p1,p2,p3].map(p=>[p[0],p[1]+thick,p[2]]),css(col));if(img){const A=P(C,[p0[0],p0[1]+thick,p0[2]]),B=P(C,[p1[0],p1[1]+thick,p1[2]]),Cc=P(C,[p3[0],p3[1]+thick,p3[2]]);if(A[2]>.05)U.put(c,img,A,B,Cc);}}
  let TAB=null;const tablet=()=>{if(TAB)return TAB;const x=U.c('tab',640,460);x.fillStyle='#0f1520';x.fillRect(0,0,640,460);x.strokeStyle='#2ee07a';x.lineWidth=6;x.beginPath();
    for(let i=0;i<=12;i++){const y=380-i*24-Math.sin(i*1.3)*30;i?x.lineTo(40+i*48,y):x.moveTo(40,y);}x.stroke();x.fillStyle='#e8eef7';x.font='800 40px Mont';x.fillText('+340%',40,70);x.font='500 24px Mont';x.fillStyle='#8ea0b8';x.fillText('Рай Девелопмент · прогноз',40,108);TAB=x.canvas;return TAB;};
  let FOLD=null;const folder=(col,txt)=>{const x=U.c('fold'+txt,560,400);x.fillStyle=col;x.fillRect(0,0,560,400);x.fillStyle='rgba(255,255,255,.9)';x.fillRect(60,60,300,90);x.fillStyle='#222';x.font='800 34px Mont';x.fillText(txt,80,118);return x.canvas;};
  SC.office_slide=(c,lt,d,t)=>{const z=1+.06*E.ioS(lt/d);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
    // стеклянный стол сверху: тёмное стекло, в нём полосы окна и отражение неба
    c.fillStyle=lg(c,0,0,W,H,[[0,'#2a3240'],[.5,'#141a24'],[1,'#07090d']]);c.fillRect(-100,-100,W+200,H+200);
    c.save();c.globalCompositeOperation='screen';for(let i=0;i<4;i++){const x=-200+i*380+t*6;c.fillStyle=lg(c,x,0,x+260,0,[[0,'rgba(200,220,255,0)'],[.5,'rgba(200,220,255,.16)'],[1,'rgba(200,220,255,0)']]);
      c.beginPath();c.moveTo(x,-100);c.lineTo(x+260,-100);c.lineTo(x+60,H+100);c.lineTo(x-200,H+100);c.closePath();c.fill();}c.restore();
    // предметы едут к тебе (к низу кадра) с разных сторон и встают на «хотят»
    const k=E.outC(clamp(lt/(d*.8))),mb=1-k;const its=[[folder('#1d4fa8','ДОГОВОР'),-380,-300,260,1240,.35,-.25,560],[folder('#b31d2b','СМЕТА'),1450,-200,800,1180,-.4,.2,520],
      [tablet(),540,-600,560,900,.0,-.05,600],[null,-300,1500,300,1560,.6,.1,190],[null,1400,1650,820,1600,-.5,-.15,190]];
    for(const [img,x0,y0,x1,y1,a0,a1,w] of its){for(let j=mb>.05?3:1;j>0;j--){const kk=clamp(k-(j-1)*.04*mb),x=lerp(x0,x1,kk),y=lerp(y0,y1,kk),a=lerp(a0,a1,kk),h=img?w*img.height/img.width:w*2.05;
        c.save();c.globalAlpha=j>1?.3:1;c.translate(x,y);c.rotate(a);c.fillStyle='rgba(0,0,0,.55)';c.filter='blur(18px)';c.fillRect(-w/2+16,-h/2+24,w,h);c.filter='none';
        if(img)c.drawImage(img,-w/2,-h/2,w,h);else{c.fillStyle='#0b0c0f';rr(c,-w/2,-h/2,w,h,w*.16);c.fill();c.fillStyle='#1d2330';rr(c,-w/2+8,-h/2+8,w-16,h-16,w*.13);c.fill();
          c.fillStyle='rgba(255,255,255,.85)';rr(c,-w/2+22,-h/2+90,w-44,64,16);c.fill();c.fillStyle='#34c759';c.beginPath();c.arc(-w/2+50,-h/2+122,14,0,TAU);c.fill();}
        c.restore();}}
    c.restore();};
  /* ---------- 13 · уведомления сыплются ---------- */
  const NT=[{who:'Шеф',txt:'Зайди ко мне. Срочно.',col:'#34c759',ic:'✉'},{who:'Миша',txt:'Брат, нужен на минуту',col:'#2f80ed',ic:'✈'},{who:'Вадим',txt:'Ну что, ты в деле?',col:'#34c759',ic:'✉'},{who:'Банк «Мегаполис»',txt:'Совещание в 10:00',col:'#123f8c',ic:'М'},{who:'Миша',txt:'Пропущенный вызов (3)',col:'#30d158',ic:'☎'}];
  SC.notifs=(c,lt,d,t)=>{const L=K.layer('ntb');cityDay(L,1000,{px:-t*20});K.blurTo(c,L,14);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,W,H);
    const ph=U.phone(U.lock({n:lt*5.5+.6,list:NT})),hh=1500,s=hh/ph.height,w=ph.width*s;c.save();c.translate(540+Math.sin(t*20)*2,950);c.rotate(-.03);c.drawImage(ph,-w/2,-hh/2,w,hh);c.restore();};
  /* ---------- 16 · кабинет шефа вечером: силуэт в кресле против окна, папка едет к тебе под лампой ---------- */
  SC.boss=(c,lt,d,t)=>{const z=1+.05*E.ioS(lt/d);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
    // окно: Сити в сумерках
    c.fillStyle=lg(c,0,0,0,1100,[[0,'#0b1430'],[.6,'#2a2550'],[1,'#7a4a5a']]);c.fillRect(0,0,W,1150);
    for(let i=0;i<18;i++){const x=hsh(i*2.3)*W*1.2-80,w=50+hsh(i*4.7)*120,h=300+hsh(i*6.1)*(i%4===0?800:450);c.fillStyle=`rgba(${20+hsh(i)*20|0},${24+hsh(i*3)*20|0},${46+hsh(i*5)*30|0},1)`;c.fillRect(x,1100-h,w,h+100);
      for(let j=0;j<h/26;j++)for(let q=0;q<w/22;q++){if(hsh(i*99+j*7+q*3)<.32){c.fillStyle=`rgba(255,${190+hsh(j+q)*50|0},${120+hsh(i+j)*60|0},${(.4+.5*hsh(j*q+i)).toFixed(2)})`;c.fillRect(x+q*22+4,1100-h+j*26+6,10,12);}}}
    c.fillStyle='#14161c';for(const x of [0,360,720,1060])c.fillRect(x,0,26,1150);
    // кресло и шеф силуэтом
    c.fillStyle='#08080a';rr(c,300,380,480,900,90);c.fill();c.fillStyle=lg(c,300,0,780,0,[[0,'rgba(120,60,40,.25)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(120,60,40,.18)']]);rr(c,300,380,480,900,90);c.fill();
    K.sil(c,540,575,150,{side:-1,hair:'grey',wide:1.1,fat:1,rim:[.85,.75,1],ri:.75});
    // стол и лампа
    c.fillStyle=lg(c,0,1150,0,H,[[0,'#2a1a12'],[1,'#0a0604']]);c.fillRect(0,1150,W,H-1150);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,240,1260,20,240,1260,620,[[0,'rgba(255,190,110,.55)'],[1,'rgba(255,190,110,0)']]);c.fillRect(0,1100,W,820);c.restore();
    c.fillStyle='#1c1d20';c.beginPath();c.moveTo(120,1250);c.lineTo(330,1250);c.lineTo(280,1150);c.lineTo(170,1150);c.closePath();c.fill();c.fillStyle='#3a6a3a';c.beginPath();c.ellipse(225,1150,110,28,0,Math.PI,0);c.fill();glow(c,225,1170,180,[1,.8,.5],.5);
    // папка едет к тебе (без рук: шеф толкает, она скользит)
    const k=E.outC(clamp((lt-.15)/.9)),fy=lerp(1230,1560,k),fs=lerp(.75,1.25,k);c.save();c.translate(560,fy);c.scale(fs,fs*.55);c.rotate(-.08*(1-k));c.fillStyle='rgba(0,0,0,.5)';c.filter='blur(14px)';c.fillRect(-250,-150,520,330);c.filter='none';
    c.fillStyle='#1d3f7a';c.fillRect(-260,-170,520,340);c.fillStyle='rgba(255,255,255,.85)';c.fillRect(-180,-110,240,70);c.fillStyle='#16233a';c.font='800 30px Mont';c.fillText('КРЕДИТ',-160,-62);c.restore();c.restore();};
  /* ---------- 20 · стройка клуба ночью: Миша в белом костюме ---------- */
  function construction(c,t,o){o=o||{};c.fillStyle='#07080b';c.fillRect(0,0,W,H);
    // плёнка светится от прожекторов за ней
    for(let i=0;i<5;i++){const x=i*240-40,sw=Math.sin(t*1.3+i)*16;c.fillStyle=lg(c,x,0,x+260,0,[[0,'rgba(170,190,220,.05)'],[.5,`rgba(190,205,230,${(.18+.08*Math.sin(t*2+i)).toFixed(3)})`],[1,'rgba(170,190,220,.05)']]);
      c.beginPath();c.moveTo(x,150);c.quadraticCurveTo(x+130+sw,700,x+10,1300);c.lineTo(x+250,1300);c.quadraticCurveTo(x+130-sw,700,x+240,150);c.closePath();c.fill();}
    glow(c,860,380,520,[.75,.85,1],.35);
    // колонны и перекрытие
    c.fillStyle='#14161b';c.fillRect(0,0,W,150);for(const x of [80,900]){c.fillStyle=lg(c,x,0,x+120,0,[[0,'#101216'],[1,'#26292f']]);c.fillRect(x,150,120,1200);}
    // пол: бетон, переноски, кабели
    c.fillStyle=lg(c,0,1250,0,H,[[0,'#1a1b1f'],[1,'#060607']]);c.fillRect(0,1250,W,H);for(let i=0;i<4;i++){const x=120+i*260,y=1300+hsh(i)*120;glow(c,x,y,120,[1,.7,.35],.45);c.fillStyle='#ffcf7a';c.fillRect(x-8,y-14,16,22);}
    c.strokeStyle='rgba(0,0,0,.7)';c.lineWidth=8;c.beginPath();c.moveTo(0,1500);c.bezierCurveTo(300,1460,500,1620,1080,1540);c.stroke();
    // неон «MISHA» ещё не горит: трубки серые
    c.save();c.font='900 150px Mont';c.textAlign='center';c.strokeStyle='rgba(120,120,130,.5)';c.lineWidth=7;c.strokeText('MISHA',540,330);c.fillStyle=`rgba(255,60,160,${o.neon||0})`;c.fillText('MISHA',540,330);c.restore();
    // искры сварки
    if(o.sparks!==false){c.save();c.globalCompositeOperation='lighter';const sx=880,sy=560,ph=t*2.3%1;for(let i=0;i<40;i++){const h=hsh(i*3.7),a=-1.2+h*2.4,v=200+hsh(i*5)*500,tt=(ph+hsh(i*7))%1;
      const x=sx+Math.cos(a)*v*tt,y=sy+Math.sin(a)*v*tt+500*tt*tt;c.fillStyle=`rgba(255,${200+h*55|0},120,${(1-tt).toFixed(2)})`;c.fillRect(x,y,3,3+tt*10);}glow(c,sx,sy,140*(.6+.4*Math.sin(t*40)),[1,.9,.6],.7);c.restore();}}
  SC.misha=(c,lt,d,t)=>{construction(c,t,{});const z=1+.06*E.ioS(lt/d);c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);
    const k=430,fx=560,fy=1640,beck=Math.sin(lt*7)*.5+.5,mo=Math.max(.1,Math.abs(Math.sin(lt*11)*.5+Math.sin(lt*6.3)*.4));
    const LM=K.layer('mi');const R=man2(LM,fx,fy,k,{who:'misha',v:'f',t:.3,ls:1,rimA:.8,rimC:[.8,.9,1],amb:.5,mo,ang:.4,look:[-.2,.05],rh:[.28,1.3],rhand:'grip',lh:[-.27,.9],lb:-1});c.drawImage(LM.canvas,0,0);
    if(R&&R.rh)tumbler(c,R.rh[0]+k*.03,R.rh[1]+k*.03,k*.085,.05,.45);c.restore();};
  /* ---------- 21 · табло «до открытия»: флажки 31 → 30 ---------- */
  function flip(c,x,y,w,h,a,b,k){c.save();c.fillStyle='#0c0c0e';rr(c,x,y,w,h,14);c.fill();c.font=`900 ${h*.82|0}px Mont`;c.textAlign='center';c.textBaseline='middle';
    const top=(s)=>{c.save();c.beginPath();c.rect(x,y,w,h/2);c.clip();c.fillStyle='#f2f2f0';c.fillText(s,x+w/2,y+h/2+h*.04);c.restore();},bot=(s)=>{c.save();c.beginPath();c.rect(x,y+h/2,w,h/2);c.clip();c.fillStyle='#e2e2de';c.fillText(s,x+w/2,y+h/2+h*.04);c.restore();};
    top(k<.5?a:b);bot(k<.5?a:(k<1?a:b));if(k<1){if(k<.5){const s=1-k*2;c.save();c.translate(0,y+h/2);c.scale(1,s);c.translate(0,-(y+h/2));top(a);c.restore();}else{const s=(k-.5)*2;c.save();c.translate(0,y+h/2);c.scale(1,s);c.translate(0,-(y+h/2));bot(b);c.restore();}}
    c.fillStyle='rgba(0,0,0,.6)';c.fillRect(x,y+h/2-2,w,4);c.restore();}
  SC.board_30=(c,lt,d,t)=>{construction(c,t,{});c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,W,H);const k=clamp((lt-.45)/.35),z=1.02+.04*lt/d;c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
    c.fillStyle='#1b1c20';rr(c,130,560,820,640,30);c.fill();c.strokeStyle='#33363d';c.lineWidth=6;rr(c,130,560,820,640,30);c.stroke();
    txt(c,'ДО ОТКРЫТИЯ',540,650,{font:'800 58px Mont',fill:'#ffcf3f'});flip(c,250,720,270,360,'3','3',1);flip(c,560,720,270,360,'1','0',k);txt(c,'ДНЕЙ',540,1140,{font:'800 56px Mont',fill:'#e8e8e8'});
    glow(c,540,900,520,[1,.8,.4],.12);c.restore();};
  /* ---------- 22 · сейф пустой ---------- */
  SC.safe=(c,lt,d,t)=>{c.fillStyle='#050506';c.fillRect(0,0,W,H);const open=E.outB(clamp(lt/.55),1.2),fx=540+Math.sin(t*3)*40,fy=900;
    // нутро сейфа
    c.fillStyle='#16181c';c.fillRect(220,520,640,860);c.fillStyle='#0d0e10';c.fillRect(250,550,580,800);c.fillStyle='#24272d';for(const y of [820,1090])c.fillRect(250,y,580,18);
    c.strokeStyle='#8a6a3a';c.lineWidth=7;c.beginPath();c.ellipse(560,1072,38,14,.2,0,TAU);c.stroke();   // резинка от пачки
    // луч фонаря
    c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,fx,fy,10,fx,fy,560,[[0,'rgba(255,240,210,.85)'],[1,'rgba(255,240,210,0)']]);c.fillRect(0,0,W,H);c.restore();c.fillStyle='rgba(120,110,95,.18)';c.fillRect(250,550,580,800);
    // дверца открывается к нам (вид: левый край — петли)
    const dw=640*(1-open*.92),dx=220;c.fillStyle=lg(c,dx,0,dx+dw,0,[[0,'#3a3e45'],[1,'#1a1c20']]);c.beginPath();c.moveTo(dx,520);c.lineTo(dx+dw,520-open*60);c.lineTo(dx+dw,1380+open*60);c.lineTo(dx,1380);c.closePath();c.fill();
    if(dw>120){c.fillStyle='#9a9ea6';c.beginPath();c.arc(dx+dw*.62,950,Math.max(8,dw*.1),0,TAU);c.fill();}
    c.strokeStyle='#2a2d33';c.lineWidth=40;c.strokeRect(200,500,680,900);K.dust(c,K.look([0,0,0],[0,0,1],900),t,[[-.5,-.5,1],[.5,.5,2]],90,5,p=>.7,[1,.95,.85],{r:.003});};
  /* ---------- 23 · банк клуба: баланс падает ---------- */
  SC.minus600=(c,lt,d,t)=>{c.fillStyle='#07080a';c.fillRect(0,0,W,H);construction(c,t,{sparks:false});c.fillStyle='rgba(0,0,0,.6)';c.fillRect(0,0,W,H);
    const k=E.ioC(clamp(lt/.9)),bal=612400-600000*k,op={t:'Снятие наличных',s:'партнёр · касса клуба',v:'−600 000 $',k:clamp((lt-.2)/.3)};
    const ph=U.phone(U.bank({bal,red:k>.5,ops:[op,{t:'Аренда помещения',s:'вчера',v:'−42 000 $',col:'#8a8f9a',ic:'↗'}]})),hh=1480,s=hh/ph.height,w=ph.width*s;
    c.save();c.translate(540,960);c.rotate(.03);c.scale(1+.04*lt/d,1+.04*lt/d);c.drawImage(ph,-w/2,-hh/2,w,hh);c.restore();
};
  /* ---------- 24 · бар: Вадим в профиль, стаканы чокаются ---------- */
  function bar(c,t){c.fillStyle='#0a0705';c.fillRect(0,0,W,H);// полки с бутылками в подсветке
    for(let r=0;r<3;r++){const y=260+r*230;c.fillStyle='rgba(255,170,80,.16)';c.fillRect(0,y+150,W,10);for(let i=0;i<14;i++){const x=20+i*78+hsh(r*30+i)*20,h=120+hsh(i*3+r)*50,col=[.5+hsh(i)*.4,.25+hsh(i*2)*.3,.08];
      c.fillStyle=css(col,.55);rr(c,x,y+150-h,46,h,10);c.fill();glow(c,x+23,y+150-h*.6,40,[1,.7,.35],.18);}}
    for(let i=0;i<9;i++)glow(c,hsh(i*5)*W,120+hsh(i*7)*900,60+hsh(i)*80,[1,.6+hsh(i*3)*.3,.3],.2);
    c.fillStyle=lg(c,0,1250,0,H,[[0,'#1a0d07'],[.1,'#0a0503'],[1,'#030201']]);c.fillRect(0,1250,W,H);c.fillStyle='rgba(255,180,100,.35)';c.fillRect(0,1250,W,4);}
  function tumbler(c,x,y,s,tilt,fill){c.save();c.translate(x,y);c.rotate(tilt);c.fillStyle='rgba(255,255,255,.08)';rr(c,-s*.5,-s*1.1,s,s*1.15,s*.12);c.fill();
    c.fillStyle=lg(c,0,-s*.5,0,s*.05,[[0,'rgba(240,150,50,.85)'],[1,'rgba(150,70,20,.95)']]);rr(c,-s*.46,-s*(fill||.45),s*.92,s*((fill||.45)+.02),s*.1);c.fill();
    c.strokeStyle='rgba(255,240,220,.6)';c.lineWidth=Math.max(1,s*.04);rr(c,-s*.5,-s*1.1,s,s*1.15,s*.12);c.stroke();c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-s*.38,-s*1.0,s*.08,s*.9);
    c.fillStyle='rgba(220,235,255,.55)';rr(c,-s*.3,-s*.62,s*.34,s*.3,s*.06);c.fill();c.restore();}
  SC.vadim_bar=(c,lt,d,t)=>{bar(c,t);const L=K.layer('vb');K.sil(L,720,640,150,{side:-1,prof:-1,hair:'blond',rim:[1,.75,.45],ri:.9,body:[.05,.04,.035]});K.blurTo(c,L,3);
    const k=E.outB(clamp((lt-.75)/.35),2.2),hit=lt>1.08;const g1=lerp(250,470,k),g2=lerp(860,640,k);tumbler(c,g1,1420,230,hit?-.1:-.02,.42);tumbler(c,g2,1420,230,hit?.1:.03,.45);
    if(hit){const a=clamp(1-(lt-1.08)/.3);c.save();c.globalCompositeOperation='lighter';glow(c,555,1200,200,[1,.9,.7],.6*a);c.restore();}};
  /* ---------- 25 · два телефона на стойке: переводы по 300 000 ---------- */
  SC.transfer2=(c,lt,d,t)=>{bar(c,t);c.fillStyle='rgba(0,0,0,.4)';c.fillRect(0,0,W,H);
    for(const [cx,del,rot] of [[300,.15,-.06],[790,.6,.05]]){const ph=U.phone(U.sent({k:clamp((lt-del)/.7),to:'ООО «Миша клаб»'})),hh=980,s=hh/ph.height,w=ph.width*s;
      c.save();c.translate(cx,980);c.rotate(rot);c.transform(1,0,0,.92,0,0);c.drawImage(ph,-w/2,-hh/2,w,hh);c.restore();
      c.save();c.globalAlpha=.18;c.translate(cx,980+hh+40);c.scale(1,-.35);c.rotate(-rot);c.drawImage(ph,-w/2,-hh/2,w,hh);c.restore();}};
  /* ---------- 26 · ночное окно: за твоей спиной в стекле — шеф, Миша, Вадим ---------- */
  SC.three=(c,lt,d,t)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#050915'],[1,'#120d1c']]);c.fillRect(0,0,W,H);
    for(let i=0;i<220;i++){const x=hsh(i*3.1)*W,y=700+hsh(i*5.3)*1000,s=2+hsh(i*7)*6;c.fillStyle=`rgba(255,${170+hsh(i)*70|0},${100+hsh(i*2)*80|0},${(.3+.6*hsh(i*9)).toFixed(2)})`;c.fillRect(x,y,s,s);}
    for(let i=0;i<14;i++)glow(c,hsh(i*11)*W,760+hsh(i*13)*800,40+hsh(i)*50,[1,.65,.35],.22);
    const k=E.outC(lt/d),L=K.layer('thr');L.globalAlpha=1;
    for(const [x,s,hr,suit,ft] of [[230,140,'grey',null,1],[540,128,'bald',[.5,.5,.5],0],[850,132,'blond',null,0]])K.sil(L,x,680-k*20,s*(1+.12*k),{side:x<540?1:-1,hair:hr,suit,fat:ft,rim:[.9,.8,.7],ri:.5,body:[.1,.1,.12]});
    c.save();c.globalCompositeOperation='screen';c.globalAlpha=.55;c.filter='blur(2px)';c.drawImage(L.canvas,0,0);c.restore();
    c.fillStyle='rgba(140,160,200,.06)';c.fillRect(0,0,W,H);c.strokeStyle='rgba(180,190,210,.25)';c.lineWidth=6;c.beginPath();c.moveTo(540,0);c.lineTo(540,H);c.stroke();};
  /* ---------- 27 · карта касается терминала: ресторан, клуб, бутик — «ОПЛАЧЕНО» ---------- */
  function terminal(c,x,y,s,scr,bg){c.save();c.translate(x,y);c.fillStyle='rgba(0,0,0,.55)';c.filter='blur(20px)';rr(c,-s*.55,-s*.6,s*1.2,s*1.5,40);c.fill();c.filter='none';
    c.fillStyle=lg(c,-s*.5,0,s*.5,0,[[0,'#1c1d21'],[1,'#2d2f35']]);rr(c,-s*.5,-s*.62,s,s*1.42,s*.08);c.fill();c.drawImage(scr,-s*.42,-s*.54,s*.84,s*.62);
    c.fillStyle='#111216';for(let i=0;i<12;i++){c.beginPath();c.arc(-s*.28+(i%3)*s*.28,s*.24+Math.floor(i/3)*s*.13,s*.05,0,TAU);c.fill();}c.restore();}
  SC.pay=(c,lt,d,t)=>{const seg=Math.min(2,Math.floor(lt/(d/3))),u=(lt-seg*d/3)/(d/3);const BG=[['#2a1608','#0a0502','ресторан','18 400 ₽'],['#22062a','#07020a','клуб','64 000 ₽'],['#e9e6e1','#9b968e','бутик','312 000 ₽']][seg];
    c.fillStyle=lg(c,0,0,0,H,[[0,BG[0]],[1,BG[1]]]);c.fillRect(0,0,W,H);for(let i=0;i<10;i++)glow(c,hsh(i*7+seg)*W,hsh(i*3+seg)*900,80+hsh(i)*90,seg===1?[1,.2,.8]:[1,.8,.5],seg===2?.08:.25);
    const ok=u>.45;terminal(c,540,980,620,U.term({ok,sum:BG[3]}),BG);
    const cx=lerp(1300,640,E.outC(clamp(u/.45))),cy=lerp(1500,820,E.outC(clamp(u/.45)));const cd=U.card();c.save();c.translate(cx,cy);c.rotate(-.35);c.drawImage(cd,-260,-164,520,328);c.restore();
    if(ok){const a=clamp(1-(u-.45)/.4);c.save();c.globalCompositeOperation='lighter';glow(c,540,850,300,[.3,1,.55],.5*a);c.restore();}};
})();
