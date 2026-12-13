"use strict";
/* d18 · глава 4 «Питер» (67,5–90,6 с): вокзал (широко — кадры v16 K40/K43), Юля в профиль на перроне, ты со спины в дверях вагона,
   отражение в стекле, двери закрываются; ночной Питер с поднятым мостом, переговорная, цитата у окна; три телефона разом. */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k,SC=D.sc,U=D.u;
  const wAt=(pre,id)=>{const w=window.PLAN18.words.find(w=>w.w.toLowerCase().startsWith(pre)&&(!id||true));return w?w.a:0;};
  /* ---------- мужчина в костюме со спины: голова с ушами, шея, покатые плечи, руки отдельно от корпуса (просвет), брюки; o.step — правая нога на ступеньке ---------- */
  K.manPath=(c,X,Y,st)=>{c.beginPath();
    // корпус-пиджак
    c.moveTo(X(-.065),Y(1.5));c.quadraticCurveTo(X(-.14),Y(1.49),X(-.2),Y(1.455));c.quadraticCurveTo(X(-.235),Y(1.43),X(-.222),Y(1.36));c.lineTo(X(-.19),Y(1.2));c.lineTo(X(-.176),Y(.95));c.lineTo(X(-.186),Y(.7));
    c.lineTo(X(.186),Y(.7));c.lineTo(X(.176),Y(.95));c.lineTo(X(.19),Y(1.2));c.lineTo(X(.222),Y(1.36));c.quadraticCurveTo(X(.235),Y(1.43),X(.2),Y(1.455));c.quadraticCurveTo(X(.14),Y(1.49),X(.065),Y(1.5));c.closePath();
    // руки
    for(const s of [-1,1]){c.moveTo(X(s*.2),Y(1.455));c.quadraticCurveTo(X(s*.258),Y(1.44),X(s*.27),Y(1.36));c.lineTo(X(s*.278),Y(1.15));c.lineTo(X(s*.268),Y(.84));
      c.quadraticCurveTo(X(s*.276),Y(.74),X(s*.238),Y(.71));c.quadraticCurveTo(X(s*.214),Y(.74),X(s*.218),Y(.84));c.lineTo(X(s*.222),Y(1.05));c.lineTo(X(s*.206),Y(1.22));c.lineTo(X(s*.2),Y(1.36));c.closePath();}
    // ноги
    c.moveTo(X(-.17),Y(.72));c.lineTo(X(-.168),Y(.4));c.lineTo(X(-.158),Y(.07));c.lineTo(X(-.178),Y(0));c.lineTo(X(-.05),Y(0));c.lineTo(X(-.046),Y(.06));c.lineTo(X(-.03),Y(.4));c.lineTo(X(-.012),Y(.72));c.closePath();
    const f=st*.3;c.moveTo(X(.012),Y(.72));c.lineTo(X(.03+st*.03),Y(.42+f*.4));c.lineTo(X(.046),Y(.06+f));c.lineTo(X(.05),Y(f));c.lineTo(X(.178),Y(f));c.lineTo(X(.158),Y(.07+f));c.lineTo(X(.168+st*.02),Y(.42+f*.4));c.lineTo(X(.17),Y(.72));c.closePath();
    // шея и голова
    c.moveTo(X(-.056),Y(1.47));c.lineTo(X(-.05),Y(1.57));c.lineTo(X(.05),Y(1.57));c.lineTo(X(.056),Y(1.47));c.closePath();
    c.moveTo(X(.097),Y(1.665));c.ellipse(X(0),Y(1.665),(X(.097)-X(0)),(X(.118)-X(0)),0,0,TAU);};
  K.suitBack=(c,x,y,k,o)=>{o=o||{};const rim=o.rim||[1,.85,.6],ri=o.ri??.85,X=v=>x+v*k,Y=v=>y-v*k,st=o.step||0;
    c.save();if(o.blur)c.filter=`blur(${o.blur}px)`;K.manPath(c,X,Y,st);c.fillStyle=css(rim,ri);c.fill();
    c.translate(Math.max(1,k*.012),Math.max(.5,k*.004));K.manPath(c,X,Y,st);c.fillStyle=lg(c,X(-.3),0,X(.3),0,[[0,'#0b0c0f'],[.5,'#14161b'],[1,'#1b1e25']]);c.fill();c.translate(-Math.max(1,k*.012),-Math.max(.5,k*.004));
    c.fillStyle=css(rim,ri*.5);for(const s of [-1,1]){c.beginPath();c.ellipse(X(s*.098),Y(1.655),k*.018,k*.034,0,0,TAU);c.fill();}
    c.strokeStyle='rgba(0,0,0,.55)';c.lineWidth=Math.max(1,k*.006);c.beginPath();c.moveTo(X(0),Y(1.45));c.lineTo(X(0),Y(.72));c.moveTo(X(-.17),Y(1.46));c.quadraticCurveTo(X(0),Y(1.43),X(.17),Y(1.46));c.stroke();
    c.fillStyle='rgba(30,26,22,.9)';c.beginPath();c.ellipse(X(0),Y(1.71),k*.093,k*.075,0,Math.PI,0);c.fill();c.restore();};
  /* голова и плечи — для отражений в стекле */
  K.bustPath=(c,x,y,s)=>{c.beginPath();c.ellipse(x,y,s*.36,s*.46,0,0,TAU);c.moveTo(x-s*.18,y+s*.4);c.lineTo(x-s*.2,y+s*.62);c.quadraticCurveTo(x-s*.9,y+s*.66,x-s*1.3,y+s*.82);c.quadraticCurveTo(x-s*1.55,y+s*.95,x-s*1.6,y+s*2.2);
    c.lineTo(x+s*1.6,y+s*2.2);c.quadraticCurveTo(x+s*1.55,y+s*.95,x+s*1.3,y+s*.82);c.quadraticCurveTo(x+s*.9,y+s*.66,x+s*.2,y+s*.62);c.lineTo(x+s*.18,y+s*.4);c.closePath();};
  /* ---------- вокзал: размытые окна вагона и фонари перрона ---------- */
  function bokeh(c,t,o){o=o||{};const sh=o.sh||0,x=D.buf(7);x.fillStyle=lg(x,0,0,0,H,[[0,'#0a0d14'],[.55,'#141823'],[1,'#07080b']]);x.fillRect(0,0,W,H);
    for(let i=0;i<9;i++){const px=((i*260+sh)%2340+2340)%2340-600,py=820;x.fillStyle='rgba(255,214,150,.85)';rr(x,px,py,190,120,14);x.fill();x.fillStyle='rgba(255,240,210,.9)';rr(x,px+20,py+18,150,40,8);x.fill();}
    x.fillStyle='rgba(40,52,70,.9)';x.fillRect(0,760,W,40);x.fillRect(0,960,W,260);
    for(let i=0;i<5;i++){const px=(i*330+sh*.4+80)%1400-160;glow(x,px,330,260,[1,.72,.38],.8);x.fillStyle='rgba(255,200,130,.95)';x.beginPath();x.arc(px,330,26,0,TAU);x.fill();}
    x.fillStyle='rgba(255,255,255,.06)';for(let i=0;i<30;i++){x.beginPath();x.arc(hsh(i)*W,hsh(i*3)*H,4+hsh(i*7)*30,0,TAU);x.fill();}
    c.save();c.filter=`blur(${o.blur??18}px)`;c.drawImage(x.canvas,-40,-40,W+80,H+80);c.restore();
    c.fillStyle=lg(c,0,1250,0,H,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.65)']]);c.fillRect(0,1250,W,H-1250);}
  function breath(c,x,y,lt,on){if(!on)return;const tk=Math.max(0,Math.sin(lt*8));for(let i=0;i<3;i++){const q=((lt*1.3+i/3)%1);c.fillStyle=`rgba(235,240,255,${(.16*(1-q)*tk).toFixed(3)})`;c.beginPath();c.ellipse(x-q*160,y-q*40,40+q*90,20+q*40,-.1,0,TAU);c.fill();}}
  /* 29–30 · Юля в профиль на перроне: «В твоём идеальном мире — есть место больным?» */
  const yuliaPlat=(c,lt,d,t,z0,z1,sh)=>{bokeh(c,t,{sh:sh+lt*14});const z=lerp(z0,z1,E.ioS(lt/d)),x=470,y=930,s=280;c.save();c.translate(560,1000);c.scale(z,z);c.translate(-560,-1000);
    glow(c,x+200,y-40,520,[1,.7,.4],.22);c.save();c.translate(-7,-4);K.hoodSil(c,x,y,s);c.fillStyle='rgba(255,205,150,.95)';c.fill();c.restore();K.hoodSil(c,x,y,s);c.fillStyle=lg(c,x-s,0,x+s*1.4,0,[[0,'#0d0c0e'],[1,'#060507']]);c.fill();
    c.strokeStyle='rgba(255,210,160,.3)';c.lineWidth=s*.05;c.beginPath();c.moveTo(x+.5*s,y-1.05*s);c.quadraticCurveTo(x-.1*s,y-1.1*s,x-.38*s,y-.62*s);c.stroke();
    breath(c,x-.85*s,y+.42*s,lt,true);c.restore();};
  SC.yulia_ask=(c,lt,d,t)=>yuliaPlat(c,lt,d,t,1,1.06,0);
  SC.window_refl=(c,lt,d,t)=>yuliaPlat(c,lt,d,t,1.32,1.4,-120);
  /* 31 · ты со спины шагаешь в вагон: светлый тамбур, ступеньки */
  function door(c,t,o){o=o||{};c.fillStyle='#0b0d12';c.fillRect(0,0,W,H);
    c.fillStyle=lg(c,0,0,W,0,[[0,'#1b2331'],[.5,'#2a3446'],[1,'#1b2331']]);c.fillRect(0,0,W,1500);
    for(const x of [60,900]){c.fillStyle='rgba(255,226,170,.8)';rr(c,x,420,120,230,16);c.fill();glow(c,x+60,535,220,[1,.8,.5],.35);}
    const dx=330,dw=420,dy=300,dh=1260;c.fillStyle=lg(c,0,dy,0,dy+dh,[[0,'#fff2d8'],[.6,'#f0d9b0'],[1,'#b99a6a']]);c.fillRect(dx,dy,dw,dh);
    c.fillStyle='rgba(90,70,45,.35)';c.fillRect(dx+40,dy+120,dw-80,520);c.fillStyle='rgba(255,255,255,.5)';c.fillRect(dx+60,dy+60,dw-120,24);
    c.strokeStyle='#5c6577';c.lineWidth=16;c.strokeRect(dx,dy,dw,dh);glow(c,dx+dw/2,dy+dh*.4,520,[1,.9,.7],.45);
    c.fillStyle='#3b4250';for(let i=0;i<2;i++){c.fillRect(dx-20-i*30,dy+dh+i*70,dw+40+i*60,22);}
    c.fillStyle=lg(c,0,1500,0,H,[[0,'#2a2c31'],[1,'#0d0e10']]);c.fillRect(0,1500,W,H-1500);c.fillStyle='#d8b23a';c.fillRect(0,1500,W,18);
    c.save();c.globalAlpha=.25;c.translate(0,3018);c.scale(1,-1);c.drawImage(c.canvas,0,1100,W,400,0,1118,W,400);c.restore();}
  SC.max_back=(c,lt,d,t)=>{const z=1+.06*E.ioS(lt/d);c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);door(c,t);
    const st=E.ioS(clamp((lt-.15)/.6));K.suitBack(c,540,1640-st*40,600,{rim:[1,.9,.7],ri:.95,step:st});c.restore();};
  /* 32 · отражение в стекле двери: силуэт головы и плеч поверх огней перрона */
  SC.max_refl=(c,lt,d,t)=>{bokeh(c,t,{sh:-lt*60,blur:22});c.fillStyle='rgba(6,8,12,.55)';c.fillRect(0,0,W,H);
    const x=560,y=880,s=300;c.save();c.globalCompositeOperation='screen';const g=lg(c,x-s,0,x+s,0,[[0,'rgba(120,100,80,.35)'],[1,'rgba(40,36,34,.15)']]);
    K.bustPath(c,x,y,s);c.fillStyle=g;c.fill();c.strokeStyle='rgba(255,220,170,.3)';c.lineWidth=5;c.beginPath();c.ellipse(x,y,s*.36,s*.46,0,-2.3,.2);c.stroke();c.restore();
    c.strokeStyle='#2a2f38';c.lineWidth=70;rr(c,90,150,900,1420,90);c.stroke();c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=6;rr(c,130,190,820,1340,60);c.stroke();
    c.fillStyle='rgba(255,255,255,.05)';c.beginPath();c.moveTo(200,190);c.lineTo(420,190);c.lineTo(160,900);c.lineTo(130,900);c.closePath();c.fill();};
  /* 33 · двери закрываются: Юля за стеклом на перроне */
  SC.doors=(c,lt,d,t,S)=>{const tk=(wAt('калека')||S.a+.9)-S.a,k=E.ioC(clamp((lt-(tk-.55))/.6));
    c.fillStyle=lg(c,0,0,0,H,[[0,'#090b10'],[1,'#151922']]);c.fillRect(0,0,W,H);
    // перрон за дверью
    c.save();c.beginPath();c.rect(140,180,800,1460);c.clip();bokeh(c,t,{blur:6,sh:-30});c.fillStyle=lg(c,0,1200,0,1640,[[0,'#3a3f48'],[1,'#202328']]);c.fillRect(140,1200,800,440);
    c.fillStyle='#d8b23a';c.fillRect(140,1190,800,14);K.hoodBack(c,560,1330,330,0,{rim:[1,.8,.55],ri:.85,body:[.07,.08,.07],front:true});c.restore();
    // створки
    const lw=400*k;for(const s of [-1,1]){const x0=s<0?140:940-lw;c.fillStyle=lg(c,x0,0,x0+lw,0,[[0,'#3a4150'],[1,'#2a303c']]);c.fillRect(x0,180,lw,1460);
      if(lw>120){const wx=s<0?x0+lw-300:x0+40;c.fillStyle='rgba(180,200,230,.14)';rr(c,wx,330,260,560,30);c.fill();c.strokeStyle='#1b1f27';c.lineWidth=12;rr(c,wx,330,260,560,30);c.stroke();}
      c.fillStyle='#1a1d24';c.fillRect(s<0?x0+lw-14:x0,180,14,1460);}
    if(k>.98&&lt-tk<.2){c.fillStyle='rgba(255,255,255,.12)';c.fillRect(0,0,W,H);}
    c.strokeStyle='#5c6577';c.lineWidth=28;c.strokeRect(140,180,800,1460);};
  /* ---------- 34–37 · ночной Питер: Нева, разведённый мост, шпиль, набережная ---------- */
  const FAC=[];{let x=-300;while(x<1700){const w=90+hsh(x)*160,h=140+hsh(x*3)*110;FAC.push([x,w,h]);x+=w+4;}}
  function refl(c,x,y0,len,col,w,t,a){const n=14;for(let j=0;j<n;j++){const q=j/n,yy=y0+q*len,ww=w*(1-q*.55)*(.55+.45*Math.sin(t*4.3+j*1.7+x*.07)),jx=Math.sin(t*2.1+j*.9+x)*7*q;
      c.fillStyle=css(col,a*(1-q*.8));c.fillRect(x+jx-ww/2,yy,ww,len/n*.45);}}
  D.piter=(c,o)=>{o=o||{};const z=o.z||1,cx=o.cx??540,cy=o.cy??900,ang=o.ang??1.15,t=o.t||0;c.save();c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy);
    c.fillStyle=lg(c,0,-300,0,980,[[0,'#050812'],[.65,'#141d36'],[1,'#3a3045']]);c.fillRect(-500,-500,2300,1600);
    for(let i=0;i<70;i++){c.fillStyle=`rgba(255,255,255,${(.15+hsh(i)*.45).toFixed(2)})`;c.fillRect(-400+hsh(i*3)*2000,-400+hsh(i*5)*800,2,2);}
    const by=860,L=[];
    // дальний берег: дворцы с подсветкой; Петропавловский шпиль
    for(const [x,w,h] of FAC){c.fillStyle='#24242d';c.fillRect(x,by-h,w,h);c.fillStyle='rgba(255,205,140,.22)';c.fillRect(x,by-h,w,7);c.fillStyle='rgba(255,200,130,.08)';c.fillRect(x,by-h+7,w,h-7);
      for(let r=0;r<3;r++)for(let q=0;q<Math.floor(w/26);q++){if(hsh(x*7+r*13+q)>.5)continue;const wx=x+8+q*26,wy=by-h+24+r*40;c.fillStyle='rgba(255,205,130,.9)';c.fillRect(wx,wy,12,20);if(r===2&&hsh(wx)>.6)L.push([wx+6,[1,.8,.5],10,.35]);}}
    c.fillStyle='#1b1b23';c.fillRect(760,by-210,260,210);c.fillStyle='rgba(255,210,140,.25)';c.fillRect(760,by-210,260,6);
    c.fillStyle='#1d1d25';c.beginPath();c.moveTo(872,by-210);c.lineTo(908,by-210);c.lineTo(890,by-700);c.closePath();c.fill();
    c.fillStyle=lg(c,874,0,906,0,[[0,'#8a5a14'],[.5,'#ffd36a'],[1,'#8a5a14']]);c.beginPath();c.moveTo(878,by-230);c.lineTo(902,by-230);c.lineTo(890,by-690);c.closePath();c.fill();
    c.strokeStyle='#ffd36a';c.lineWidth=4;c.beginPath();c.moveTo(890,by-690);c.lineTo(890,by-735);c.moveTo(878,by-718);c.lineTo(902,by-718);c.stroke();glow(c,890,by-450,240,[1,.8,.35],.45);L.push([890,[1,.78,.35],18,.55]);
    glow(c,560,by-40,1000,[1,.6,.3],.2);
    // вода
    c.fillStyle=lg(c,0,by,0,1500,[[0,'#0b1222'],[1,'#03050a']]);c.fillRect(-500,by,2300,900);c.strokeStyle='rgba(150,170,220,.06)';c.lineWidth=2;for(let i=0;i<40;i++){const yy=by+10+i*i*.5;c.beginPath();c.moveTo(-500,yy);c.lineTo(1800,yy+Math.sin(i+t)*2);c.stroke();}
    // мост: пролёты, опоры, разведённые крылья с огнями
    const my=by+30;c.fillStyle='#121419';c.fillRect(-500,my-22,820,30);c.fillRect(800,my-22,1000,30);for(const x of [-260,40,290,800,1040,1320]){c.fillRect(x,my,62,150);}
    for(const [x0,s] of [[320,1],[800,-1]]){c.save();c.translate(x0,my-8);c.rotate(-s*ang);const lx=s>0?0:-240;c.fillStyle='#171920';c.fillRect(lx,-30,240,40);c.strokeStyle='#262a33';c.lineWidth=4;
      for(let q=0;q<6;q++){c.beginPath();c.moveTo(lx+q*40,-30);c.lineTo(lx+q*40+20,10);c.stroke();}c.fillStyle='rgba(255,220,150,.95)';for(let q=0;q<7;q++){const px=(s>0?12:-228)+q*36;c.beginPath();c.arc(px,-36,6,0,TAU);c.fill();glow(c,px,-36,34,[1,.85,.5],.35);}c.restore();}
    for(let q=0;q<13;q++){for(const x of [-480+q*62,830+q*70]){c.fillStyle='#0e0f13';c.fillRect(x-2,my-60,4,40);c.fillStyle='rgba(255,220,150,.95)';c.beginPath();c.arc(x,my-62,7,0,TAU);c.fill();glow(c,x,my-62,46,[1,.85,.5],.45);L.push([x,[1,.82,.5],12,.55]);}}
    for(const [x,col,w,a] of L)refl(c,x,my+20,lerp(200,520,hsh(x)),col,w,t,a);
    c.restore();};
  SC.piter=(c,lt,d,t)=>{const k=E.ioS(lt/d);D.piter(c,{z:lerp(.92,1.25,k),cx:lerp(560,720,k),cy:lerp(880,820,k),t});
    // гранитный парапет и фонарь — передний план
    c.save();c.filter='blur(5px)';c.fillStyle=lg(c,0,1500,0,H,[[0,'#2e2c2a'],[1,'#121110']]);c.fillRect(-20,1500-k*60,W+40,500);c.fillStyle='#0d0d0d';c.fillRect(1040-k*40,400-k*80,26,1300);glow(c,1053-k*40,420-k*80,180,[1,.8,.5],.8);c.restore();};
  /* переговорная: окно на мост, стол со стаканами, силуэты; ты у окна со спины */
  function office(c,t,o){o=o||{};c.fillStyle='#07080b';c.fillRect(0,0,W,H);const wx=o.wx??-40,wy=o.wy??180,ww=o.ww??1160,wh=o.wh??900;
    c.save();c.beginPath();c.rect(wx,wy,ww,wh);c.clip();D.piter(c,{z:o.pz||.95,cx:o.pcx||600,cy:o.pcy||860,ang:o.ang,t});c.fillStyle='rgba(0,0,0,.15)';c.fillRect(wx,wy,ww,wh);c.restore();
    c.fillStyle='#0f1116';for(let i=0;i<=4;i++)c.fillRect(wx+i*ww/4-8,wy,16,wh);c.fillRect(wx,wy-10,ww,20);c.fillRect(wx,wy+wh-10,ww,24);}
  SC.piter_office=(c,lt,d,t)=>{const z=1+.05*E.ioS(lt/d);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);office(c,t);
    // стол и стаканы
    c.fillStyle=lg(c,0,1150,0,H,[[0,'#1a1714'],[1,'#0b0a09']]);c.beginPath();c.moveTo(-60,1300);c.lineTo(1140,1300);c.lineTo(1140,H);c.lineTo(-60,H);c.closePath();c.fill();
    c.fillStyle='rgba(255,190,120,.14)';c.fillRect(-60,1300,1200,10);
    for(const [x,y,s] of [[180,1420,1],[420,1480,1.15],[700,1440,1.05],[930,1500,1.2]]){c.fillStyle='rgba(200,220,255,.16)';rr(c,x-26*s,y-80*s,52*s,90*s,10*s);c.fill();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=3;rr(c,x-26*s,y-80*s,52*s,90*s,10*s);c.stroke();c.fillStyle='rgba(255,220,170,.35)';c.fillRect(x-20*s,y-40*s,40*s,4);}
    // силуэты за столом (размыты)
    c.save();c.filter='blur(7px)';for(const [x,s] of [[110,1],[330,1.05],[860,1.1]]){c.fillStyle='#050507';c.beginPath();c.arc(x,1150*s-60,70*s,0,TAU);c.fill();rr(c,x-150*s,1180*s-60,300*s,400,90*s);c.fill();}c.restore();
    K.suitBack(c,640,1330,420,{rim:[1,.82,.55],ri:.8});c.restore();};
  SC.piter_quote=(c,lt,d,t)=>{const k=E.ioS(lt/d);office(c,t,{pz:1.15,pcx:560,pcy:880,ang:lerp(1.15,.85,k)});
    c.save();const z=1.02+.04*k;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);K.suitBack(c,360,2150,780,{rim:[1,.82,.55],ri:.8});c.restore();};
  SC.piter_quote2=(c,lt,d,t)=>{const k=E.ioS(lt/d);D.piter(c,{z:lerp(1.6,1.75,k),cx:600,cy:960,ang:lerp(.85,.6,k),t});
    c.fillStyle='rgba(4,6,10,.35)';c.fillRect(0,0,W,H);const x=620,y=820,s=330;c.save();c.globalCompositeOperation='screen';
    K.bustPath(c,x,y,s);
    c.fillStyle=lg(c,x-s,0,x+s,0,[[0,'rgba(140,120,100,.22)'],[1,'rgba(60,55,50,.1)']]);c.fill();c.restore();
    c.fillStyle='rgba(255,255,255,.04)';c.beginPath();c.moveTo(80,0);c.lineTo(380,0);c.lineTo(60,H);c.lineTo(0,H);c.closePath();c.fill();};
  /* ---------- 38 · три телефона на столе разом: «Шеф», «Миша», «Вадим» ---------- */
  U.inCall=(o)=>{const PW=760,PH=1600,x=U.c('scrIn',PW,PH);x.fillStyle=lg(x,0,0,0,PH,[[0,o.c1||'#3a2f4a'],[.6,'#15131c'],[1,'#0a090d']]);x.fillRect(0,0,PW,PH);
    U.status(x,{time:o.time||'21:14',bat:.71,bars:3,batC:'#30d158'});x.textAlign='center';x.textBaseline='middle';x.fillStyle='rgba(235,235,245,.6)';x.font='500 36px Mont';x.fillText('мобильный',PW/2,250);
    x.fillStyle='#fff';x.font='600 104px Mont';x.fillText(o.name,PW/2,350);
    for(const [cx,col,lab,rot] of [[PW/2-200,'#ff3b30','Отклонить',2.36],[PW/2+200,'#30d158','Принять',0]]){x.fillStyle=col;x.beginPath();x.arc(cx,PH-330,86,0,TAU);x.fill();
      x.save();x.translate(cx,PH-330);x.rotate(rot);x.fillStyle='#fff';x.beginPath();x.moveTo(-34,-10);x.quadraticCurveTo(0,-32,34,-10);x.lineTo(28,8);x.lineTo(12,2);x.lineTo(10,-8);x.quadraticCurveTo(0,-12,-10,-8);x.lineTo(-12,2);x.lineTo(-28,8);x.closePath();x.fill();x.restore();
      x.fillStyle='#fff';x.font='500 30px Mont';x.fillText(lab,cx,PH-205);}
    x.fillStyle='rgba(255,255,255,.55)';rr(x,PW/2-110,PH-26,220,9,5);x.fill();return x;};
  SC.calls3=(c,lt,d,t)=>{c.fillStyle=lg(c,0,0,W,H,[[0,'#2a1e14'],[1,'#120c08']]);c.fillRect(0,0,W,H);
    c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=3;for(let i=0;i<26;i++){c.beginPath();c.moveTo(0,i*80+hsh(i)*40);c.bezierCurveTo(300,i*80+40,700,i*80-30,W,i*80+hsh(i*3)*50);c.stroke();}
    const P3=[['Шеф',260,520,-.12,'#3a2f4a',0],['Миша',760,820,.1,'#2a3a4a',.12],['Вадим',330,1260,.06,'#4a2f2f',.24]];
    for(const [nm,x,y,a,c1,dl] of P3){const on=lt>dl,vib=on?Math.sin(lt*95+x)*5:0,sc=.42,w=820*sc,h=1660*sc;
      c.save();c.translate(x+vib,y);c.rotate(a);c.fillStyle='rgba(0,0,0,.55)';c.filter='blur(18px)';rr(c,-w/2+20,-h/2+30,w,h,60);c.fill();c.filter='none';
      if(on)glow(c,0,0,520,[.7,.6,1],.25);const scr=on?U.inCall({name:nm,c1}):(()=>{const q=U.c('scrIn',760,1600);q.fillStyle='#000';q.fillRect(0,0,760,1600);return q;})();
      c.drawImage(U.phone(scr),-w/2,-h/2,w,h);c.restore();}
    if(lt<.1){c.fillStyle=`rgba(255,255,255,${(.3*(1-lt/.1)).toFixed(3)})`;c.fillRect(0,0,W,H);}};
})();
