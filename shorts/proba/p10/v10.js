"use strict";
/* «Духless» v10 (28.11) — 6 пробных кадров по `Духless-ПРИНЯТО.md`: места из v7 (pv11.js), предметы уровня DL_EN_claude,
   люди — ppl10.js (условно, как у «Династии», без кукол). Старые файлы не трогаем: что меняется — копия здесь.
   Кадры: node render.mjs v10 <кадр> <папка> shots 1   (кадры: cast, meet, doc, club, vip, phone, wc) */
const V10={};
CLIP.draw=(c,t)=>{const k=Q.get('style'),f=V10[k];if(f)f(c,t);};
// общая отделка кадра: цвет, виньетка, свечение, зерно
function fin10(c,t,o={}){if(o.grade!==false)grade(c,o.warm||'#ff9a3c',o.cool||'#1b3b6b',o.ga??.14);vignette(c,o.vig??.5);if(o.bloom!==0)lightBloom(c,o.bloom??.22);grain(c,Math.floor(t*30),o.gr??.035);}

/* ---------- лист героев: проверка лиц ---------- */
V10.cast=(c,t)=>{c.fillStyle=LG(c,0,0,0,HH,[[0,'#2a2f38'],[1,'#121418']]);c.fillRect(0,0,WW,HH);
  const L=[['max',-.3,'stern',{k:'suit',c1:'#1d2027',c2:'#e9e6df'}],['misha',.25,'smirk',{k:'shirt',c1:'#f0ede6',c2:'#f0ede6'}],['vadim',-.2,'flat',{k:'sweater',c1:'#3c4f6e'}],
    ['boss',.3,'flat',{k:'suit',c1:'#2c2f36',c2:'#e8eaee',tie:'#6a1f2a'}],['m1',-.35,'flat',{k:'suit',c1:'#23262d',c2:'#dfe3e8',tie:'#1f2f4a'}],['w1',.3,'flat',{k:'suit',c1:'#2a2530',c2:'#efe8e2'}]];
  L.forEach(([f,tt,mood,cloth],i)=>{const x=200+(i%3)*340,y=420+Math.floor(i/3)*800;
    c.fillStyle=RG(c,x,y+60,20,380,[[0,'rgba(255,240,220,.12)'],[1,'rgba(0,0,0,0)']]);c.fillRect(x-300,y-300,600,700);
    PPL.bust(c,f,{x,y,s:1.25,t:tt,lit:-1,key:'#ffe8cc',rim:'#9fd0ff',rs:1,ra:.75,mood,cloth,amb:.3});
    c.fillStyle='rgba(255,255,255,.55)';c.font='600 28px Man';c.textAlign='center';c.fillText(f,x,y+470);});
  fin10(c,t,{bloom:0});};

/* ---------- общее для кадров v10 ---------- */
const U10=.115;   // см на единицу человека PPL (голова — 200 единиц = 23 см)
// человек по пояс: o.h — центр головы в мире (см), остальное — как PPL.bust
function bustAt(c,cam,type,o){const p=cam.P(o.h[0],o.h[1],o.h[2]);if(p[2]<=3)return null;PPL.bust(c,type,{...o,x:p[0],y:p[1],s:p[3]*U10});return p;}
// высокая спинка кресла из чёрной кожи за спиной сидящего (x,z — центр кресла)
function chair10(c,cam,x,z,o={}){const w=o.w||27,y0=o.y0??-48,y1=o.y1??-134,zz=z+(o.dz??18);
  const q=pj(cam,[[x-w,y0,zz],[x+w,y0,zz],[x+w,y1,zz],[x-w,y1,zz]]);if(!q)return;const sc=q[0][3],r=10*sc;
  c.save();c.beginPath();c.roundRect(q[3][0],q[3][1],q[1][0]-q[3][0],q[1][1]-q[3][1],[r,r,r*.5,r*.5]);
  c.fillStyle=LG(c,q[3][0],0,q[1][0],0,[[0,'#141519'],[.45,'#2b2d33'],[1,'#101115']]);c.fill();c.clip();
  c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=1.2*sc;for(let i=1;i<5;i++){const yy=lp(q[3][1],q[1][1],i/5);c.beginPath();c.moveTo(q[3][0],yy);c.lineTo(q[1][0],yy);c.stroke();}
  c.fillStyle=LG(c,0,q[3][1],0,q[3][1]+34*sc,[[0,'rgba(255,255,255,.2)'],[1,'rgba(255,255,255,0)']]);c.fillRect(q[3][0],q[3][1],q[1][0]-q[3][0],34*sc);c.restore();}
// столешница: орех, волокно вдоль стола
function walnut10(){return cache('walnut10',700,2200,(x,w,h)=>{x.fillStyle=LG(x,0,0,w,0,[[0,'#4a2a19'],[.5,'#5d3620'],[1,'#47281a']]);x.fillRect(0,0,w,h);const r=rng(21);
  for(let i=0;i<420;i++){const x0=r()*w,a=.05+r()*.16,wd=.6+r()*2.6,dark=r()<.6;x.strokeStyle=dark?`rgba(30,14,6,${a})`:`rgba(150,95,55,${a*.7})`;x.lineWidth=wd;x.beginPath();x.moveTo(x0,0);
    for(let y=0;y<=h;y+=60)x.lineTo(x0+Math.sin(y/(420+r()*160)+i)*2.4*(.5+r()),y);x.stroke();}
  for(let i=0;i<14;i++){const cx=r()*w,cy=r()*h,rw=20+r()*40;x.strokeStyle='rgba(30,14,6,.18)';x.lineWidth=1.5;for(let k=0;k<6;k++){x.beginPath();x.ellipse(cx,cy,rw*(1-k*.13),rw*3.5*(1-k*.13),0,0,TAU);x.stroke();}}
  x.globalAlpha=.08;x.drawImage(noiseTex('pap',256,256,6,3),0,0,w,h);x.globalAlpha=1;});}
// стакан воды: стекло, уровень воды, блики (x,z — центр дна на столе, y0 — высота стола)
function glass10(c,cam,x,z,y0,o={}){const r=o.r||3.6,h=o.h||11,lv=o.lv??.62,b=cam.P(x,y0,z),t=cam.P(x,y0-h,z),q=b[3],R=r*q,dyE=R*.32;
  c.save();c.translate(b[0],0);
  c.fillStyle='rgba(0,0,0,.22)';c.beginPath();c.ellipse(R*.4,b[1]+R*.1,R*1.25,dyE*1.2,0,0,TAU);c.fill();
  const yw=lp(b[1],t[1],lv);
  c.fillStyle=LG(c,-R,0,R,0,[[0,'rgba(180,205,225,.32)'],[.4,'rgba(230,240,250,.14)'],[1,'rgba(150,175,200,.36)']]);c.beginPath();c.moveTo(-R,yw);c.lineTo(-R*.92,b[1]);c.ellipse(0,b[1],R*.92,dyE*.9,0,Math.PI,0,true);c.lineTo(R,yw);c.ellipse(0,yw,R,dyE,0,0,Math.PI);c.closePath();c.fill();
  c.fillStyle='rgba(210,230,245,.35)';c.beginPath();c.ellipse(0,yw,R,dyE,0,0,TAU);c.fill();
  c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=Math.max(1,.25*q);c.beginPath();c.moveTo(-R,t[1]);c.lineTo(-R*.92,b[1]);c.moveTo(R,t[1]);c.lineTo(R*.92,b[1]);c.stroke();
  c.beginPath();c.ellipse(0,t[1],R,dyE,0,0,TAU);c.stroke();
  c.fillStyle='rgba(255,255,255,.7)';c.fillRect(-R*.62,t[1]+R*.3,Math.max(1,R*.14),(b[1]-t[1])*.7);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(R*.5,t[1]+R*.5,Math.max(1,R*.08),(b[1]-t[1])*.5);
  c.restore();}
// раскрытый ноутбук, крышкой к нам (люди смотрят в экран)
function laptop10(c,cam,x,z,y0,a=0){const w=16,d=11,ca=Math.cos(a),sa=Math.sin(a),P=(u,v,yy)=>[x+u*ca-v*sa,yy,z+u*sa+v*ca];
  const base=pj(cam,[P(-w,-d,y0-.3),P(w,-d,y0-.3),P(w,d,y0-.3),P(-w,d,y0-.3)]),lid=pj(cam,[P(-w,-d,y0-1),P(w,-d,y0-1),P(w,-d-3,y0-22),P(-w,-d-3,y0-22)]);
  if(base){PP(c,base);c.fillStyle='#8d9299';c.fill();}
  if(lid){PP(c,lid);c.fillStyle=LG(c,lid[3][0],lid[3][1],lid[1][0],lid[1][1],[[0,'#c3c8ce'],[.5,'#9ba1a8'],[1,'#767c84']]);c.fill();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=1;c.stroke();
    const m=cam.P(...P(0,-d-1.5,y0-11.5));c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(m[0],m[1],1.1*m[3],0,TAU);c.fill();}}
// блокнот с ручкой
function pad10(c,cam,x,z,y0,a=0){const ca=Math.cos(a),sa=Math.sin(a),P=(u,v)=>[x+u*ca-v*sa,y0-.4,z+u*sa+v*ca];const q=pj(cam,[P(-7.5,10.5),P(7.5,10.5),P(7.5,-10.5),P(-7.5,-10.5)]);if(!q)return;
  c.save();c.filter='blur(3px)';c.fillStyle='rgba(0,0,0,.3)';PP(c,q.map(p=>[p[0]+3,p[1]+2]));c.fill();c.restore();PP(c,q);c.fillStyle='#f3f1ea';c.fill();
  c.strokeStyle='rgba(120,140,170,.45)';c.lineWidth=1;for(let i=1;i<10;i++){const a1=cam.P(...P(-6.5,10.5-i*2)),b1=cam.P(...P(6.5,10.5-i*2));c.beginPath();c.moveTo(a1[0],a1[1]);c.lineTo(b1[0],b1[1]);c.stroke();}
  const t0=cam.P(...P(-6,9)),t1=cam.P(...P(-5,6));c.strokeStyle='#1a2a6a';c.lineWidth=1.2;c.beginPath();c.moveTo(t0[0],t0[1]);c.lineTo(t1[0],t1[1]);c.stroke();
  const p0=cam.P(...P(8.5,-6)),p1=cam.P(...P(9.5,8));penDraw(c,p0[0],p0[1],Math.atan2(p1[1]-p0[1],p1[0]-p0[0]),Math.hypot(p1[0]-p0[0],p1[1]-p0[1]));}
// лист, обращённый к камере: центр C, ширина/высота (см), наклон верха от камеры tilt, поворот вокруг вертикали yaw
function sheetFacing(cam,C,o={}){const E=[cam.o.x,cam.o.y,cam.o.z],d=PPL.n([E[0]-C[0],0,E[2]-C[2]]);let U=PPL.n([-d[2],0,d[0]]);if(U[0]<0)U=U.map(v=>-v);
  if(o.yaw){const ca=Math.cos(o.yaw),sa=Math.sin(o.yaw);U=[U[0]*ca-U[2]*sa,0,U[0]*sa+U[2]*ca];}
  const N=PPL.n([d[0],0,d[2]]),V=PPL.n([N[0]*(o.tilt||0),1,N[2]*(o.tilt||0)]);
  if(o.roll){const cr=Math.cos(o.roll),sr=Math.sin(o.roll),U2=PPL.v(PPL.v([0,0,0],U,cr),V,sr),V2=PPL.v(PPL.v([0,0,0],V,cr),U,-sr);U=U2;V.splice(0,3,...V2);}
  const w=o.w,h=o.h,O=PPL.v(PPL.v(C,U,-w/2),V,-h/2);return {O,U:U.map(v=>v*w),V:V.map(v=>v*h),u:U,v:V,N};}

/* ---------- кадр 1: переговорная — «Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят» ---------- */
// Глаза Макса во главе стола. По бокам люди повернулись к тебе: ближний слева двигает договор, ближняя справа показывает,
// где подписать; дальше держат перед тобой распечатку и папку; в конце стола шеф против окна двигает к тебе макет посёлка.
function slideTex10(){return cache('slide10',1188,840,(x,w,h)=>{x.fillStyle='#fbfaf7';x.fillRect(0,0,w,h);
  x.fillStyle='#1f2a44';x.font='800 54px Man';x.fillText('РАЙ МИЛЛИОНЕРОВ',60,104);x.font='500 26px Man';x.fillStyle='#5a6378';x.fillText('Коттеджный посёлок · Новорижское ш., 18 км',62,146);
  x.fillStyle='#b3262d';x.fillRect(60,170,1068,4);
  // столбики доходности
  const B=[[2012,.32],[2013,.46],[2014,.61],[2015,.78],[2016,.94]];B.forEach(([y,v],i)=>{const bx=90+i*120,bh=v*420;x.fillStyle=i===4?'#c8962e':'#2c4a7c';x.fillRect(bx,680-bh,78,bh);x.fillStyle='#5a6378';x.font='600 24px Man';x.fillText(String(y),bx+2,716);});
  x.strokeStyle='#9aa3b5';x.lineWidth=2;x.beginPath();x.moveTo(70,680);x.lineTo(700,680);x.stroke();
  x.fillStyle='#1f2a44';x.font='800 110px Man';x.fillText('+38%',730,420);x.font='600 30px Man';x.fillStyle='#5a6378';x.fillText('доходность в год',740,470);
  x.fillStyle='#2c4a7c';for(let i=0;i<4;i++)x.fillRect(740,540+i*36,i===3?220:330,12);
  x.fillStyle='#1f2a44';x.font='800 30px Man';x.letterSpacing='6px';x.fillText('МЕГАПОЛИС',60,800);x.letterSpacing='0px';});}
function folderTex10(){return cache('folder10',700,960,(x,w,h)=>{x.fillStyle=LG(x,0,0,w,h,[[0,'#1c3260'],[1,'#13234a']]);x.fillRect(0,0,w,h);x.globalAlpha=.12;x.drawImage(noiseTex('pap',256,256,6,3),0,0,w,h);x.globalAlpha=1;
  x.fillStyle='#f4f1e8';x.fillRect(110,200,480,240);x.strokeStyle='#c8962e';x.lineWidth=4;x.strokeRect(126,216,448,208);
  x.fillStyle='#1f2a44';x.font='800 46px Man';x.textAlign='center';x.fillText('КРЕДИТНОЕ ДЕЛО',w/2,300);x.font='600 34px Man';x.fillStyle='#b3262d';x.fillText('№ 4471/12 · СРОЧНО',w/2,370);
  x.fillStyle='rgba(255,255,255,.08)';x.fillRect(0,0,26,h);});}
// макет посёлка: основа с газоном, дорога, пруд, домики с крышами, деревья, табличка
function maquette10(c,cam,cx,cz,y0){const W=42,D=30,H=5;
  box3(c,cam,[cx-W,cx+W,y0,y0-H,cz-D,cz+D],{top:'#6f9a5c',front:'#efece4',left:'#d9d5cb',right:'#d9d5cb'});
  const top=y0-H;
  const road=pj(cam,[[cx-W,top-.1,cz-4],[cx+W,top-.1,cz-4],[cx+W,top-.1,cz+4],[cx-W,top-.1,cz+4]]);if(road){PP(c,road);c.fillStyle='#b9b6ad';c.fill();}
  const pond=cam.P(cx+24,top-.1,cz+16);c.fillStyle='#5f8fb5';c.beginPath();c.ellipse(pond[0],pond[1],9*pond[3],3*pond[3],0,0,TAU);c.fill();
  const H2=[];for(let i=0;i<5;i++)for(const side of [-1,1])H2.push([cx-34+i*15,cz+side*14]);
  H2.sort((a,b)=>b[1]-a[1]);
  for(const [x,z] of H2){if(Math.hypot(x-cx-24,z-cz-16)<10)continue;box3(c,cam,[x-4.5,x+4.5,top,top-6,z-4,z+4],{top:'#f6f3ea',front:'#f3efe4',left:'#dcd7cb',right:'#dcd7cb'});
    const r=pj(cam,[[x-5.2,top-6,z-4.6],[x+5.2,top-6,z-4.6],[x,top-10,z-4.6]]);if(r){PP(c,r);c.fillStyle='#a8442f';c.fill();}
    const r2=pj(cam,[[x-5.2,top-6,z-4.6],[x,top-10,z-4.6],[x,top-10,z+4.6],[x-5.2,top-6,z+4.6]]);if(r2){PP(c,r2);c.fillStyle='#7d2f20';c.fill();}}
  for(let i=0;i<7;i++){const x=cx-38+i*12.5,z=cz+D-4,p=cam.P(x,top-4,z);c.fillStyle=RG(c,p[0]-p[3],p[1]-p[3],0,3.4*p[3],[[0,'#7fb267'],[1,'#3f6e33']]);c.beginPath();c.arc(p[0],p[1],3.2*p[3],0,TAU);c.fill();}
  const s=pj(cam,[[cx-16,y0-.5,cz-D-.2],[cx+16,y0-.5,cz-D-.2],[cx+16,y0-4,cz-D-.2],[cx-16,y0-4,cz-D-.2]]);if(s){PP(c,s);c.fillStyle='#16181d';c.fill();
    const m=cam.P(cx,y0-2.2,cz-D-.3);c.fillStyle='#d9b45a';c.font=`700 ${Math.max(5,1.6*m[3])}px Man`;c.textAlign='center';c.textBaseline='middle';c.fillText('РАЙ МИЛЛИОНЕРОВ',m[0],m[1]);c.textAlign='left';c.textBaseline='alphabetic';}}

// телефон: чёрное стекло, тонкая рамка, экран — письмо «Согласуйте сегодня» (текстура 710×1470, углы прозрачные)
function phoneTex10(){return cache('phone10',710,1470,(x,w,h)=>{x.clearRect(0,0,w,h);RR(x,0,0,w,h,96);x.fillStyle='#0b0c0f';x.fill();RR(x,4,4,w-8,h-8,92);x.strokeStyle='#3a3d44';x.lineWidth=5;x.stroke();
  x.save();RR(x,26,26,w-52,h-52,76);x.clip();x.fillStyle='#f4f5f8';x.fillRect(0,0,w,h);
  x.fillStyle='#000';RR(x,w/2-90,48,180,52,26);x.fill();
  x.fillStyle='#111';x.font='600 30px Man';x.fillText('10:02',70,92);x.fillRect(w-150,74,40,18);x.fillRect(w-100,72,46,22);
  x.fillStyle='#1a6ff0';x.font='600 32px Man';x.fillText('‹ Входящие',56,190);
  x.fillStyle='#111';x.font='800 50px Man';x.fillText('Кредит «Рай',56,290);x.fillText('миллионеров»',56,350);
  x.fillStyle='#d23a2e';RR(x,56,384,150,44,10);x.fill();x.fillStyle='#fff';x.font='800 26px Man';x.fillText('СРОЧНО',78,416);
  x.fillStyle='#2c4a7c';x.beginPath();x.arc(96,500,40,0,TAU);x.fill();x.fillStyle='#fff';x.font='700 34px Man';x.textAlign='center';x.fillText('ПШ',96,512);x.textAlign='left';
  x.fillStyle='#111';x.font='700 32px Man';x.fillText('Шеф',154,492);x.fillStyle='#777';x.font='500 26px Man';x.fillText('кому: вам · 09:58',154,530);
  x.fillStyle='#222';x.font='500 32px Man';['Макс, нужна ваша подпись','по кредиту застройщику —','сегодня до 12:00.','','Без неё сделка встанет.'].forEach((l,i)=>x.fillText(l,56,640+i*50));
  x.fillStyle='#1a6ff0';RR(x,56,940,w-112,110,26);x.fill();x.fillStyle='#fff';x.font='800 40px Man';x.textAlign='center';x.fillText('Согласовать',w/2,1008);
  x.strokeStyle='#1a6ff0';x.lineWidth=4;RR(x,56,1080,w-112,100,26);x.stroke();x.fillStyle='#1a6ff0';x.font='700 36px Man';x.fillText('Открыть договор',w/2,1144);x.textAlign='left';
  x.fillStyle='rgba(0,0,0,.85)';RR(x,w/2-110,h-70,220,10,5);x.fill();x.restore();
  x.save();RR(x,26,26,w-52,h-52,76);x.clip();x.fillStyle=LG(x,0,0,w,h,[[0,'rgba(255,255,255,.0)'],[.48,'rgba(255,255,255,.0)'],[.5,'rgba(255,255,255,.16)'],[.62,'rgba(255,255,255,0)']]);x.fillRect(0,0,w,h);x.restore();});}
// жёлтый стикер-закладка «ПОДПИСЬ» со стрелкой
function flagTex10(){return cache('flag10',420,150,(x,w,h)=>{x.fillStyle='#ffd23f';x.beginPath();x.moveTo(0,0);x.lineTo(w-60,0);x.lineTo(w,h/2);x.lineTo(w-60,h);x.lineTo(0,h);x.closePath();x.fill();
  x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,0,70,h);x.fillStyle='#3a2a00';x.font='800 58px Man';x.fillText('ПОДПИСЬ',92,96);});}

V10.meet=(c,t,o={})=>{const E=o.E||[0,-122,0],cam=C3(E,o.T||[0,-58,400],o.f||980,o.roll||0);
  const TY=-74,TZ0=16,TZ1=388,wz=470,RW=220,RH=330,LD=[.35,-.9],TX=72;
  // окно во всю стену: небо, город, Москва-Сити
  c.fillStyle='#1d222a';c.fillRect(0,0,WW,HH);
  const wq=pj(cam,[[-RW,0,wz],[RW,0,wz],[RW,-RH,wz],[-RW,-RH,wz]]);
  if(wq){c.save();PP(c,wq);c.clip();const top=wq[2][1],bot=wq[0][1];c.fillStyle=LG(c,0,top,0,bot,[[0,'#6f97c2'],[.55,'#c0d2e3'],[1,'#ebe5da']]);c.fillRect(0,0,WW,HH);
    cityFar(c,bot-(bot-top)*.17,{col:'#9fb0bf',seed:4});const cx=(wq[0][0]+wq[1][0])/2+80,sc=(bot-top)/1000;cityDay11(c,cx,bot-(bot-top)*.15,sc);
    c.fillStyle=LG(c,0,top,0,bot,[[0,'rgba(230,240,250,0)'],[.7,'rgba(230,236,240,.42)'],[1,'rgba(240,236,228,.68)']]);c.fillRect(0,0,WW,HH);
    glowDot(c,wq[0][0]+(wq[1][0]-wq[0][0])*.8,top+(bot-top)*.1,600,'#fff6e0',.45);c.restore();}
  corridor(c,cam,{z0:-20,z1:wz,n:64,xl:-RW,xr:RW,h:RH,
    floor:z=>s3(m3(h3('#262a31'),h3('#565c64'),z/wz*.6)),ceil:z=>s3(m3(h3('#5d646c'),h3('#b9c0c6'),z/wz)),
    wallL:z=>s3(m3(h3('#6a5644'),h3('#c8b8a4'),z/wz*.9)),wallR:z=>s3(m3(h3('#5e4c3d'),h3('#bba996'),z/wz*.9))});
  for(const xw of [-RW,RW])for(let z=40;z<wz;z+=70)ln3(c,cam,[xw,0,z],[xw,-RH,z],'rgba(40,28,18,.25)',1.4);
  for(const x of [-RW,-80,80,RW])ln3(c,cam,[x,0,wz],[x,-RH,wz],'#2a2f36',10);ln3(c,cam,[-RW,-RH,wz],[RW,-RH,wz],'#2a2f36',12);
  for(const z of [60,200,340]){fq(c,cam,[[-110,-RH+1,z],[110,-RH+1,z],[110,-RH+1,z+12],[-110,-RH+1,z+12]],'rgba(255,252,245,.95)');glow3(c,cam,[0,-RH+4,z],170,'#fff6e6',.22);}
  // шеф: стоит в конце стола против окна, наклонился к макету
  const bossH=[4,-142,414];
  bustAt(c,cam,'boss',{h:bossH,t:.04,lit:1,key:'#ffe9cf',rim:'#fff4e0',rs:1,ra:.95,amb:.8,mood:'flat',look:[0,.15],down:'none',len:720,cloth:{k:'suit',c1:'#2c2f36',c2:'#e8eaee',tie:'#6a1f2a'}});
  // люди: [тип, x кресла, z, наклон, одежда, лицо, что держит]
  const SEAT=[['m1',-92,158,.85,{k:'suit',c1:'#1d2433',c2:'#e9ecef',tie:'#3a4a6a'},'smile','phone'],['w1',92,152,.8,{k:'suit',c1:'#2a2530',c2:'#efe8e2'},'flat','point'],
    ['m3',-92,240,.5,{k:'suit',c1:'#2b2e35',c2:'#e3e6ea',tie:'#5a2230'},'flat','sheet'],['m2',92,246,.55,{k:'suit',c1:'#20252e',c2:'#dfe3e8'},'smirk','folder'],
    ['w2',-90,322,.25,{k:'suit',c1:'#1e1d22',c2:'#e8e2dc'},'flat','table'],['m4',90,326,.25,{k:'suit',c1:'#2d3036',c2:'#e3e6ea',tie:'#1f2f4a'},'flat','table']];
  for(const s of [...SEAT].sort((a,b)=>b[2]-a[2]))chair10(c,cam,s[1],s[2]);
  // стол: орех, отражение окна, пятна света от ламп
  texPlane(c,cam,walnut10(),[-TX,TY,TZ1],[2*TX,0,0],[0,0,-(TZ1-TZ0)],6,26);
  const tq=pj(cam,[[-TX,TY,TZ1],[TX,TY,TZ1],[TX,TY,TZ0],[-TX,TY,TZ0]]);
  if(tq){c.save();PP(c,tq);c.clip();c.globalCompositeOperation='screen';const a=cam.P(0,TY,TZ1),b=cam.P(0,TY,150);
    c.fillStyle=LG(c,0,a[1],0,b[1],[[0,'rgba(235,240,248,.7)'],[1,'rgba(235,240,248,0)']]);const w0=cam.P(-64,TY,TZ1),w1=cam.P(64,TY,TZ1),w2=cam.P(50,TY,150),w3=cam.P(-50,TY,150);
    c.beginPath();c.moveTo(w0[0],w0[1]);c.lineTo(w1[0],w1[1]);c.lineTo(w2[0],w2[1]);c.lineTo(w3[0],w3[1]);c.closePath();c.fill();
    for(const z of [60,200,340]){const p=cam.P(0,TY,z);c.fillStyle=RG(c,p[0],p[1],0,80*p[3],[[0,'rgba(255,248,236,.18)'],[1,'rgba(255,248,236,0)']]);c.fillRect(0,0,WW,HH);}c.restore();}
  // макет и руки шефа на нём
  const MZ=356;maquette10(c,cam,0,MZ,TY);
  for(const sd of [-1,1]){const S=[4+sd*17,-126,412],El=[4+sd*29,-101,400],Wr=[sd*30,-80.5,384];PPL.sleeve3(c,cam,S,El,Wr,{col:'#2c2f36',ws:10,we:8.6,ww:7,lit:1,cuff:'#e8eaee'});
    PPL.hand3(c,cam,{O:Wr,eu:[-sd*.2,.05,-1],ew:[0,-1,0],side:sd>0?-1:1,sk:PPL.T.boss.skin,L:LD,k:.95});}
  // на столе: стаканы, ноутбук, блокноты
  glass10(c,cam,-50,300,TY);glass10(c,cam,52,296,TY);glass10(c,cam,-48,214,TY);glass10(c,cam,48,220,TY);
  laptop10(c,cam,48,322,TY,-.5);pad10(c,cam,-46,330,TY,.3);pad10(c,cam,-44,250,TY,.2);pad10(c,cam,42,180,TY,-.25);glass10(c,cam,-30,120,TY,{lv:.5});
  // люди
  const ppl=SEAT.map(([f,x,z,ln,cl0,mood,hold])=>{const sd=Math.sign(x);return {f,x,z,ln,cl0,mood,hold,sd,h:[x-sd*20*ln,-124+9*ln,z-12*ln]};}).sort((a,b)=>b.z-a.z);
  for(const p of ppl){const tt=-p.sd*(.3+.14*p.ln),lit=p.sd>0?-1:1,inner=-p.sd,sk=PPL.T[p.f].skin,col=p.cl0.c1,cuff=p.cl0.c2,H=p.h,shoulder=ss=>[H[0]+ss*17,H[1]+16,H[2]+2];
    const down='both',elbow=ss=>[H[0]+ss*19,H[1]+44,H[2]+3];
    bustAt(c,cam,p.f,{h:H,t:tt,lit,key:'#fff1dc',rim:'#eaf2ff',rs:lit,ra:.55,amb:.3,mood:p.mood,look:[-p.sd*.6,.2],cloth:p.cl0,down,tilt:-p.sd*.06*p.ln});
    if(p.hold==='table'){// руки сложены на столе
      for(const ss of [-1,1]){const S=shoulder(ss),Wr=[H[0]-p.sd*24+ss*6,TY-1.6,H[2]-18],El=[H[0]+ss*18-p.sd*4,TY-4,H[2]-4];PPL.sleeve3(c,cam,S,El,Wr,{col,ws:11,we:9.5,ww:8,cuff,lit});
        PPL.hand3(c,cam,{O:Wr,eu:[-p.sd*.45-ss*.5,0,-.7],ew:[0,-1,0],side:ss>0?-1:1,sk,L:LD,k:.9});}}
    if(p.hold==='sheet'){// держит перед тобой распечатку с графиком
      const SH=sheetFacing(cam,[H[0]+26,H[1]+26,H[2]-26],{w:29.7,h:21,tilt:.12,roll:-.05}),C4=[SH.O,PPL.v(SH.O,SH.U),PPL.v(PPL.v(SH.O,SH.U),SH.V),PPL.v(SH.O,SH.V)];
      const eL=PPL.v(SH.O,SH.V,.66),eR=PPL.v(PPL.v(SH.O,SH.U),SH.V,.66);
      for(const [ss,ed] of [[-1,eL],[1,eR]]){const El=elbow(ss),Wr=PPL.v(PPL.v(ed,SH.v,3),SH.N,-2),M=PPL.v(El,[Wr[0]-El[0],Wr[1]-El[1],Wr[2]-El[2]],.5);PPL.sleeve3(c,cam,El,M,Wr,{col,ws:10,we:9.2,ww:8,cuff,lit:1});}
      c.save();c.filter='blur(6px)';c.fillStyle='rgba(0,0,0,.25)';PP(c,pj(cam,C4).map(q=>[q[0]+7,q[1]+9]));c.fill();c.restore();
      texPlane(c,cam,slideTex10(),SH.O,SH.U,SH.V,8,6);
      for(const [ss,ed] of [[-1,eL],[1,eR]])PPL.thumb3(c,cam,PPL.v(PPL.v(PPL.v(ed,SH.u,ss*.3),SH.v,3),SH.N,.3),PPL.v(PPL.v([0,0,0],SH.v,-1),SH.u,-ss*.55),{sk,L:4.6,w:2});}
    if(p.hold==='folder'){// протягивает папку «Кредитное дело»
      const SH=sheetFacing(cam,[H[0]-34,H[1]+30,H[2]-34],{w:23,h:31,tilt:.22,roll:.08,yaw:-.2}),corner=PPL.v(SH.O,SH.V,.86);
      const El=elbow(inner),Wr=PPL.v(PPL.v(corner,SH.u,-1.5),SH.N,-2),M=PPL.v(El,[Wr[0]-El[0],Wr[1]-El[1],Wr[2]-El[2]],.5);PPL.sleeve3(c,cam,El,M,Wr,{col,ws:10,we:9.2,ww:8,cuff,lit});
      const C4=[SH.O,PPL.v(SH.O,SH.U),PPL.v(PPL.v(SH.O,SH.U),SH.V),PPL.v(SH.O,SH.V)];c.save();c.filter='blur(6px)';c.fillStyle='rgba(0,0,0,.25)';PP(c,pj(cam,C4).map(q=>[q[0]+7,q[1]+9]));c.fill();c.restore();
      texPlane(c,cam,folderTex10(),SH.O,SH.U,SH.V,6,8);
      PPL.thumb3(c,cam,PPL.v(PPL.v(PPL.v(corner,SH.u,.4),SH.v,3),SH.N,.3),PPL.v(PPL.v([0,0,0],SH.v,-.6),SH.u,.8),{sk,L:4.8,w:2.1});}
    if(p.hold==='phone'){// показывает тебе письмо в телефоне
      const SH=sheetFacing(cam,[H[0]+30,H[1]+20,H[2]-44],{w:7.4,h:15.2,tilt:.1,roll:-.12}),eR=PPL.v(PPL.v(SH.O,SH.U),SH.V,.62);
      const El=elbow(inner),Wr=PPL.v(PPL.v(eR,SH.v,6),SH.N,-2),M=PPL.v(El,[Wr[0]-El[0],Wr[1]-El[1],Wr[2]-El[2]],.5);PPL.sleeve3(c,cam,El,M,Wr,{col,ws:10.4,we:9.6,ww:8.6,cuff,lit:1});
      const C4=[SH.O,PPL.v(SH.O,SH.U),PPL.v(PPL.v(SH.O,SH.U),SH.V),PPL.v(SH.O,SH.V)];c.save();c.filter='blur(7px)';c.fillStyle='rgba(0,0,0,.3)';PP(c,pj(cam,C4).map(q=>[q[0]+8,q[1]+10]));c.fill();c.restore();
      texPlane(c,cam,phoneTex10(),SH.O,SH.U,SH.V,4,8);
      PPL.thumb3(c,cam,PPL.v(PPL.v(PPL.v(eR,SH.u,.5),SH.v,2.5),SH.N,.25),PPL.v(PPL.v([0,0,0],SH.v,-.55),SH.u,-.85),{sk,L:5.4,w:2.3});}
    if(p.hold==='point'){// показывает пальцем на договор перед тобой: «подпиши»
      const El=elbow(inner),Wr=[H[0]-p.sd*30,TY-17,H[2]-50],M=PPL.v(El,[Wr[0]-El[0],Wr[1]-El[1],Wr[2]-El[2]],.5);PPL.sleeve3(c,cam,El,M,Wr,{col,ws:10,we:9,ww:7.6,cuff,lit});
      const w=cam.P(...Wr),tg=cam.P(6,TY,46);PPL.hand2(c,w[0],w[1],w[3]*1.02,Math.atan2(tg[1]-w[1],tg[0]-w[0]),{sk,pose:'point',flip:p.sd>0});}
  }
  // перед тобой: договор (ещё без подписи), закладка «ПОДПИСЬ», пропуск на ленте
  const KC=[-1,TY-.3,54],KA=-.06,ca=Math.cos(KA),sa=Math.sin(KA),KW=21,KH=29.7;
  const KO=[KC[0]-KW/2*ca+KH/2*sa,KC[1],KC[2]-KW/2*sa+KH/2*ca],KU=[KW*ca,0,KW*sa],KV=[-KH*sa,0,-KH*ca];
  const K4=[KO,PPL.v(KO,KU),PPL.v(PPL.v(KO,KU),KV),PPL.v(KO,KV)];c.save();c.filter='blur(12px)';c.fillStyle='rgba(20,8,0,.45)';PP(c,pj(cam,K4.map(q=>[q[0]+1.4,TY,q[2]+1.2])));c.fill();c.restore();
  texPlane(c,cam,contractTex10(0),KO,KU,KV,10,14);
  {const F0=PPL.v(PPL.v(KO,KU,.98),KV,.9),fq2=pj(cam,[F0,PPL.v(F0,[KU[0]/KW*7,0,KU[2]/KW*7]),PPL.v(PPL.v(F0,[KU[0]/KW*7,0,KU[2]/KW*7]),[KV[0]/KH*2.5,0,KV[2]/KH*2.5]),PPL.v(F0,[KV[0]/KH*2.5,0,KV[2]/KH*2.5])]);
    if(fq2){texPlane(c,cam,flagTex10(),[F0[0],TY-.5,F0[2]],[KU[0]/KW*7,0,KU[2]/KW*7],[KV[0]/KH*2.5,0,KV[2]/KH*2.5],3,2);}}
  {const PO=[-38,TY-.6,82],PA=.3,pc=Math.cos(PA),ps=Math.sin(PA),PU=[7.2*pc,0,7.2*ps],PV=[-15*ps,0,-15*pc],PO2=[PO[0]-PU[0]/2-PV[0]/2,PO[1],PO[2]-PU[2]/2-PV[2]/2];
    const Q=pj(cam,[PO2,PPL.v(PO2,PU),PPL.v(PPL.v(PO2,PU),PV),PPL.v(PO2,PV)]);if(Q){c.save();c.filter='blur(6px)';c.fillStyle='rgba(10,4,0,.5)';PP(c,Q.map(q=>[q[0]+3,q[1]+3]));c.fill();c.restore();}
    texPlane(c,cam,lockTex10(),PO2,PU,PV,3,6);}
  if(!KZ)KZ=pass10();
  const bd={x:24,z:34,w:8.6,d:13.6,h:.35,r:.6,a:.32,top:badgeTex(),side0:'#05070c',side1:'#4a5a7a',shOff:[.7,0,.5],nx:5,ny:7};
  const camT={P:(x,y,z)=>cam.P(x,TY+y,z),o:{x:E[0],y:E[1]-TY,z:E[2]}};
  {const tp=[bd.x+Math.sin(bd.a)*(bd.d/2-.6),bd.z+Math.cos(bd.a)*(bd.d/2-.6)];lanyard(c,{P:(x,y,z)=>cam.P(x,TY+y+1.5,z)},[tp,[tp[0]+3,tp[1]+5],[tp[0]-2,tp[1]+11],[tp[0]+6,tp[1]+17],[tp[0]+18,tp[1]+20]],1.5);}
  slabShadow(c,camT,bd,6,.5);const BT=slab(c,camT,bd);sheen(c,BT,.55,.35,1.1,.12);
  coffee10(c,cam,-31,50,TY);
  punch(c,1.06,1.02);fin10(c,t,{warm:'#ffcf9a',cool:'#5c7896',ga:.14,vig:.42,bloom:.2});
};
// фото на пропуск: голова Макса из ppl10 на светлом фоне
function pass10(){const cv=mkc(420,520),x=cv.getContext('2d');x.fillStyle=LG(x,0,0,0,520,[[0,'#dfe6ef'],[1,'#b9c4d2']]);x.fillRect(0,0,420,520);
  PPL.bust(x,'max',{x:210,y:250,s:1.45,t:-.12,lit:-1,key:'#ffffff',amb:.2,mood:'flat',look:[.1,0],cloth:{k:'suit',c1:'#1d2027',c2:'#f2f2ef',tie:'#2a3550'}});return cv;}
// чашка кофе на блюдце (x,z — центр, y0 — стол)
function coffee10(c,cam,x,z,y0){const b=cam.P(x,y0,z),q=b[3],R=4.2*q,Hc=6.5*q,ey=.42;
  c.save();c.filter=`blur(${4*q/3}px)`;c.fillStyle='rgba(20,8,0,.4)';c.beginPath();c.ellipse(b[0]+1.2*q,b[1]+.6*q,8.4*q,8.4*q*ey,0,0,TAU);c.fill();c.restore();
  c.fillStyle=LG(c,b[0]-8*q,0,b[0]+8*q,0,[[0,'#f4f2ee'],[.6,'#e2ded6'],[1,'#b9b4ab']]);c.beginPath();c.ellipse(b[0],b[1],8*q,8*q*ey,0,0,TAU);c.fill();
  c.strokeStyle='rgba(0,0,0,.12)';c.lineWidth=q*.3;c.beginPath();c.ellipse(b[0],b[1]-.2*q,5.4*q,5.4*q*ey,0,0,TAU);c.stroke();
  const yb=b[1]-.8*q,yt=yb-Hc;
  c.strokeStyle='#e9e5dd';c.lineWidth=1.3*q;c.beginPath();c.ellipse(b[0]+R*1.15,(yb+yt)/2,1.8*q,2.2*q,0,-Math.PI/2,Math.PI/2);c.stroke();
  c.fillStyle=LG(c,b[0]-R,0,b[0]+R,0,[[0,'#fbfaf7'],[.55,'#ebe7df'],[1,'#c4beb4']]);c.beginPath();c.moveTo(b[0]-R,yt);c.lineTo(b[0]-R*.82,yb);c.ellipse(b[0],yb,R*.82,R*.82*ey,0,Math.PI,0,true);c.lineTo(b[0]+R,yt);c.ellipse(b[0],yt,R,R*ey,0,0,Math.PI);c.closePath();c.fill();
  c.fillStyle='#f6f4ef';c.beginPath();c.ellipse(b[0],yt,R,R*ey,0,0,TAU);c.fill();
  c.fillStyle=RG(c,b[0]-R*.2,yt-R*.05,0,R*.9,[[0,'#8a5a32'],[.6,'#5a3418'],[1,'#3a200c']]);c.beginPath();c.ellipse(b[0],yt+.25*q,R*.86,R*.86*ey,0,0,TAU);c.fill();
  c.fillStyle='rgba(230,200,160,.55)';c.beginPath();c.ellipse(b[0]-R*.15,yt+.1*q,R*.45,R*.45*ey*.8,0,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.75)';c.fillRect(b[0]-R*.72,yt+R*.4,Math.max(1,R*.12),Hc*.55);}
// телефон Макса: экран блокировки, 10:02, уведомления
function lockTex10(){return cache('lock10',710,1470,(x,w,h)=>{x.clearRect(0,0,w,h);RR(x,0,0,w,h,96);x.fillStyle='#0b0c0f';x.fill();
  x.save();RR(x,26,26,w-52,h-52,76);x.clip();x.fillStyle=LG(x,0,0,0,h,[[0,'#1d2a4a'],[.6,'#0e1426'],[1,'#05070d']]);x.fillRect(0,0,w,h);
  x.fillStyle=RG(x,w*.7,h*.25,0,w,[[0,'rgba(120,160,255,.35)'],[1,'rgba(120,160,255,0)']]);x.fillRect(0,0,w,h);
  x.fillStyle='#000';RR(x,w/2-90,48,180,52,26);x.fill();
  x.fillStyle='#fff';x.textAlign='center';x.font='600 34px Man';x.fillText('пятница, 13 апреля',w/2,230);x.font='300 190px Man';x.fillText('10:02',w/2,420);x.textAlign='left';
  const N=[['Миша','Вечером в «Бункере»? Есть тема'],['Альфа-Банк','Списание 18 400 ₽'],['Шеф','Жду в переговорной. Срочно']];
  N.forEach(([a,b],i)=>{const y=560+i*170;x.fillStyle='rgba(255,255,255,.18)';RR(x,40,y,w-80,148,36);x.fill();x.fillStyle='#4a7ae0';RR(x,64,y+30,58,58,14);x.fill();
    x.fillStyle='#fff';x.font='700 30px Man';x.fillText(a,144,y+60);x.font='500 28px Man';x.fillStyle='rgba(255,255,255,.85)';x.fillText(b,144,y+104);x.font='500 22px Man';x.fillStyle='rgba(255,255,255,.5)';x.textAlign='right';x.fillText('сейчас',w-70,y+58);x.textAlign='left';});
  x.fillStyle='rgba(255,255,255,.85)';RR(x,w/2-110,h-70,220,10,5);x.fill();x.restore();});}

/* ---------- кадр 2: договор крупно — «Нужен кредит. Ты киваешь» ---------- */
// Тот же стол переговорной сверху: кредитный договор «Мегаполиса», подпись идёт росчерком, ручка без руки уходит за край кадра,
// рядом пропуск TOP EXECUTIVE и кофе. Свет — день из окна сверху.
V10.doc=(c,t,o={})=>{const TY=-74,E=o.E||[4,-113,34],cam=C3(E,o.T||[1,TY,58],o.f||1480,o.roll??-.07),LD=[.35,-.9];
  c.fillStyle='#2a170c';c.fillRect(0,0,WW,HH);
  texPlane(c,cam,walnut10(),[-80,TY,200],[160,0,0],[0,0,-220],8,20);
  // свет из окна: тёплое пятно сверху, к камере темнее
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,0,HH,[[0,'rgba(235,240,248,.28)'],[.45,'rgba(235,240,248,.06)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,WW,HH);c.restore();
  // кофе слева сверху, пропуск справа
  coffee10(c,cam,-22,86,TY);
  if(!KZ)KZ=pass10();
  const bd={x:17,z:36,w:8.6,d:13.6,h:.35,r:.6,a:.5,top:badgeTex(),side0:'#05070c',side1:'#4a5a7a',shOff:[.7,0,.5],nx:5,ny:7};
  const camT={P:(x,y,z)=>cam.P(x,TY+y,z),o:{x:E[0],y:E[1]-TY,z:E[2]}};
  {const tp=[bd.x+Math.sin(bd.a)*(bd.d/2-.6),bd.z+Math.cos(bd.a)*(bd.d/2-.6)];lanyard(c,{P:(x,y,z)=>cam.P(x,TY+y+1.5,z)},[tp,[tp[0]+3,tp[1]+5],[tp[0]-2,tp[1]+11],[tp[0]+6,tp[1]+17],[tp[0]+18,tp[1]+20]],1.5);}
  slabShadow(c,camT,bd,8,.5);const BT=slab(c,camT,bd);sheen(c,BT,.4,.35,1.1,.12);
  // договор: подпись идёт (9 из 12 штрихов)
  const sig=o.sig??9/12,KC=[-1,TY-.3,54],KA=-.06,ca=Math.cos(KA),sa=Math.sin(KA),KW=21,KH=29.7;
  const KO=[KC[0]-KW/2*ca+KH/2*sa,KC[1],KC[2]-KW/2*sa+KH/2*ca],KU=[KW*ca,0,KW*sa],KV=[-KH*sa,0,-KH*ca];
  const K4=[KO,PPL.v(KO,KU),PPL.v(PPL.v(KO,KU),KV),PPL.v(KO,KV)];c.save();c.filter='blur(16px)';c.fillStyle='rgba(20,8,0,.5)';PP(c,pj(cam,K4.map(q=>[q[0]+1.2,TY,q[2]-1.4])));c.fill();c.restore();
  texPlane(c,cam,contractTex10(Math.round(sig*12)/12),KO,KU,KV,12,16);
  const tx=(px,py)=>PPL.v(PPL.v(KO,KU,px/900),KV,py/1270);
  {const F0=PPL.v(PPL.v(KO,KU,.98),KV,.9);texPlane(c,cam,flagTex10(),[F0[0],TY-.5,F0[2]],[KU[0]/KW*7,0,KU[2]/KW*7],[KV[0]/KH*2.5,0,KV[2]/KH*2.5],3,2);}
  // ручка: кончик на конце росчерка, тело уходит вправо вниз за край (руки нет)
  const SP=[[345,1172],[362,1140],[372,1176],[384,1132],[398,1170],[420,1150],[452,1160],[470,1128],[480,1168],[520,1150],[560,1162],[610,1148]],nS=Math.max(1,Math.round(sig*(SP.length-1)));
  const tip=tx(...SP[nS]);tip[1]=TY-.35;const dir=PPL.n([.62,-.42,-.5]),end=PPL.v(tip,dir,16),a=cam.P(...tip),b=cam.P(...end);
  {const s0=cam.P(tip[0],TY-.3,tip[2]),s1=cam.P(tip[0]+9,TY-.3,tip[2]-2.5);c.save();c.filter=`blur(${.6*s0[3]}px)`;c.strokeStyle='rgba(10,4,0,.5)';c.lineCap='round';c.lineWidth=.9*s0[3];c.beginPath();c.moveTo(s0[0],s0[1]);c.lineTo(s1[0],s1[1]);c.stroke();c.restore();}
  penDraw(c,a[0],a[1],Math.atan2(b[1]-a[1],b[0]-a[0]),Math.hypot(b[0]-a[0],b[1]-a[1]));
  // свет из окна пятном на листе, края стола в тени
  {const m=cam.P(0,TY,60);c.save();reset(c);c.globalCompositeOperation='multiply';c.fillStyle=RG(c,m[0],m[1]-120,160,1250,[[0,'rgb(255,250,242)'],[.55,'rgb(170,150,135)'],[1,'rgb(50,40,36)']]);c.fillRect(0,0,WW,HH);c.restore();}
  dof(c,{px:14,top:.85,m0:.22,m1:.78,bot:.7});
  punch(c,1.08,1.04);fin10(c,t,{warm:'#ffc58a',cool:'#3a4a6a',ga:.16,vig:.55,bloom:.18});
};
// кредитный договор с настоящим текстом (раскладка как у v7: подпись — в тех же точках)
function contractTex10(sig){return cache('contract10_'+sig,900,1270,(x,w,h)=>{x.fillStyle=LG(x,0,0,w,h,[[0,'#f7f3ea'],[1,'#e9e2d2']]);x.fillRect(0,0,w,h);
  for(let i=0;i<2500;i++){x.fillStyle=`rgba(120,100,70,${.03*H1(i)})`;x.fillRect(H1(i*3.1)*w,H1(i*7.3)*h,1+H1(i)*3,1);}
  x.fillStyle='#1f2a44';x.font='800 46px Man';x.letterSpacing='6px';x.fillText('МЕГАПОЛИС',70,110);x.letterSpacing='0px';x.font='500 18px Man';x.fillStyle='#54607a';x.fillText('Русско-французский банк · Москва',72,142);
  x.fillStyle='#b3262d';x.fillRect(70,160,760,3);
  x.fillStyle='#16181d';x.font='700 30px Man';x.fillText('КРЕДИТНЫЙ ДОГОВОР № 4471/12',70,230);x.font='500 20px Man';x.fillStyle='#3a3e46';x.fillText('г. Москва',70,272);x.textAlign='right';x.fillText('«13» апреля 2012 г.',830,272);x.textAlign='left';
  const T=[['h','1. ПРЕДМЕТ ДОГОВОРА'],['p','1.1. Банк предоставляет Заёмщику кредит в сумме 50 000 000 (пятьдесят миллионов) рублей на строительство коттеджного посёлка «Рай миллионеров», а Заёмщик обязуется вернуть кредит и уплатить проценты.'],
    ['p','1.2. Процентная ставка — 11,5 % годовых. Срок кредита — 36 месяцев с даты выдачи.'],['h','2. ОБЕСПЕЧЕНИЕ'],['p','2.1. Обеспечение — залог земельного участка площадью 48 га, Московская область, Новорижское шоссе, 18 км.'],
    ['h','3. РЕШЕНИЕ КРЕДИТНОГО ОТДЕЛА'],['p','3.1. Заёмщик проверен. Риски оценены как низкие. Выдачу кредита согласовать.'],
    ['h','4. ОТВЕТСТВЕННОСТЬ'],['p','4.1. Кредитный инспектор, подписавший договор, отвечает за полноту проверки Заёмщика и предмета залога.'],['p','4.2. Заёмщик отвечает за использование кредита не по назначению в соответствии с законодательством РФ.'],
    ['h','5. ЗАКЛЮЧИТЕЛЬНЫЕ ПОЛОЖЕНИЯ'],['p','5.1. Договор вступает в силу с момента подписания. Составлен в двух экземплярах, имеющих равную силу.'],
    ['p','Банк: ОАО «Мегаполис»          Заёмщик: ООО «Рай-Девелопмент»']];
  let y=322;for(const [k,txt] of T){if(k==='h'){y+=10;x.font='700 20px Man';x.fillStyle='#16181d';x.fillText(txt,70,y);y+=34;continue;}
    x.font='400 19px Man';x.fillStyle='#2b2f38';let line='';for(const wd of txt.split(' ')){const tt=line?line+' '+wd:wd;if(x.measureText(tt).width>760){x.fillText(line,70,y);y+=29;line=wd;}else line=tt;}if(line){x.fillText(line,70,y);y+=29;}y+=10;}
  x.font='700 21px Man';x.fillStyle='#16181d';x.fillText('Кредитный инспектор:',70,1150);x.font='400 19px Man';x.fillText('М. Андреев',70,1180);x.strokeStyle='#3a3e46';x.lineWidth=1.2;x.beginPath();x.moveTo(330,1180);x.lineTo(620,1180);x.stroke();
  x.save();x.translate(720,1120);x.rotate(-.2);x.strokeStyle='rgba(40,60,150,.75)';x.lineWidth=5;x.beginPath();x.arc(0,0,88,0,TAU);x.stroke();x.lineWidth=2;x.beginPath();x.arc(0,0,70,0,TAU);x.stroke();
  x.fillStyle='rgba(40,60,150,.75)';x.font='700 17px Man';x.textAlign='center';x.fillText('МЕГАПОЛИС',0,6);x.font='600 11px Man';for(let i=0;i<16;i++){x.save();x.rotate(i/16*TAU);x.fillText('•',0,-78);x.restore();}x.restore();
  if(sig>0){x.strokeStyle='#14246b';x.lineCap='round';x.lineJoin='round';const P=[[345,1172],[362,1140],[372,1176],[384,1132],[398,1170],[420,1150],[452,1160],[470,1128],[480,1168],[520,1150],[560,1162],[610,1148]];
    const nS=Math.max(1,Math.round(sig*(P.length-1)));for(let i=1;i<=nS;i++){x.lineWidth=2.2+2.4*Math.sin(i*1.7)**2;x.beginPath();x.moveTo(P[i-1][0],P[i-1][1]);x.quadraticCurveTo((P[i-1][0]+P[i][0])/2+6,(P[i-1][1]+P[i][1])/2-8,P[i][0],P[i][1]);x.stroke();}
    if(sig>=1){x.lineWidth=2;x.beginPath();x.moveTo(350,1188);x.bezierCurveTo(450,1200,560,1182,640,1192);x.stroke();}}
});}

// фон Тверской — копия v7 (P11.tver) без входа в клуб: небо, Кремль, дорога, дома, фонари, фары, машины
function tverBG10(c,t,cam,E){const camz=E[2],FOG=h3('#241a2c'),D=9000;
  // небо: тёмно-синее, у горизонта — оранжевое свечение города
  c.fillStyle=LG(c,0,0,0,HH,[[0,'#03050c'],[.35,'#0b1230'],[.48,'#3b2443'],[.52,'#5a2f3a'],[.6,'#0c0a14'],[1,'#050508']]);c.fillRect(0,0,WW,HH);
  const LZ=[];for(let z=2200;z<23000;z+=1700)LZ.push(z);const lamp=z=>lampSum(z,LZ,500);
  // Кремль в конце
  const kp=cam.P(-150,0,19000);kremlinWall(c,kp[0]-2600*kp[3],kp[0]+2600*kp[3],kp[1],kp[3]);spasskaya(c,kp[0],kp[1],kp[3]);
  haze3(c,cam,20000,-800,.25,'#ff9a70',10,3,t);
  // дорога и тротуары
  corridor(c,cam,{z0:60,z1:24000,n:160,xl:-1700,xr:1700,h:4000,floor:z=>s3(surf(h3('#0a090f'),h3('#4a3a48'),.12+.45*lamp(z),z,camz,FOG,D))});
  for(const sd of [-1,1]){const x0=sd*1200;fq(c,cam,[[x0,-15,60],[x0,-15,24000],[x0+sd*8,0,24000],[x0+sd*8,0,60]],'#1a1820');}
  // разметка
  for(let z=200;z<20000;z+=600){const fz=1-fogK(z-camz,D);fq(c,cam,[[-12,-1,z],[12,-1,z],[12,-1,z+300],[-12,-1,z+300]],rgba('#e9e3d0',.5*fz));}
  // дома: фасады по обе стороны, окна
  for(const sd of [-1,1]){let z=200;let k=0;while(z<23000){const len=900+H1(k*3.1+sd)*1400,hgt=2300+H1(k*7.7+sd)*1100,z1=z+len,fz=1-fogK(z-camz,D);
      const X=sd*1700,base=m3(h3(sd<0?'#2a2228':'#241e26'),FOG,(1-fz)*.85);
      fq(c,cam,[[X,0,z],[X,0,z1],[X,-hgt,z1],[X,-hgt,z]],s3(base));
      // карниз
      fq(c,cam,[[X,-hgt,z],[X,-hgt,z1],[X-sd*60,-hgt-40,z1],[X-sd*60,-hgt-40,z]],s3(k3(base,1.3)));
      // окна
      if(fz>.08)for(let wz=z+120;wz<z1-120;wz+=260)for(let wy=-420;wy>-hgt+220;wy-=300){const on=H1(wz*.013+wy*.07+sd*5)>.45,col=on?(H1(wz+wy)>.6?'#ffcf86':'#ffb35c'):'#141018';
        fq(c,cam,[[X-sd*1,wy,wz],[X-sd*1,wy,wz+110],[X-sd*1,wy-170,wz+110],[X-sd*1,wy-170,wz]],s3(m3(h3(col),FOG,(1-fz)*(on?.5:.8))));}
      // витрины на первом этаже
      fq(c,cam,[[X-sd*1,-60,z+80],[X-sd*1,-60,z1-80],[X-sd*1,-300,z1-80],[X-sd*1,-300,z+80]],s3(m3(h3(H1(k+sd)>.5?'#ffd7a0':'#ffb88a'),FOG,(1-fz)*.55+(z<1500?.35:0))));
      glow3(c,cam,[X-sd*200,-180,(z+z1)/2],300,'#ffc890',.25*fz);refl3(c,cam,[X-sd*120,-180,(z+z1)/2],260,'#ffc08a',.3*fz,4.5);
      z=z1+40;k++;}}
  // фонари: столбы у бордюров, двойные плафоны
  for(let i=LZ.length-1;i>=0;i--){const z=LZ[i],fz=1-fogK(z-camz,D);for(const sd of [-1,1]){const x=sd*1260;
    ln3(c,cam,[x,0,z],[x,-950,z],rgba('#1c1a22',fz),22);ln3(c,cam,[x,-950,z],[x-sd*180,-1000,z],rgba('#1c1a22',fz),12);
    glow3(c,cam,[x-sd*180,-985,z],520,'#ffb35c',.45*fz);glow3(c,cam,[x-sd*180,-985,z],70,'#fff0d0',.95*fz);
    refl3(c,cam,[x-sd*180,-985,z],300,'#ffb35c',.35*fz,3.2);}}
  // фары: слева навстречу белые, справа — красные стоп-сигналы, полосами
  c.save();c.globalCompositeOperation='screen';for(let lane=0;lane<4;lane++){const x=lane<2?-950+lane*400:250+(lane-2)*400,col=lane<2?'#fff4dc':'#ff2a2a';
    for(let z=300;z<16000;z+=140){const fz=1-fogK(z-camz,D),p=cam.P(x,-70,z),q=cam.P(x,-70,z+120);if(p[2]<=3)continue;const a=(.35+.65*H1(z*.01+lane))*fz*(H1(z*.003+lane*2)>.35?1:0);
      c.strokeStyle=rgba(col,a*.8);c.lineWidth=Math.max(1,10*p[3]);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();
      refl3(c,cam,[x,-70,z],50,col,a*.25,4);}}c.restore();
  // машины: уезжающая (стоп-сигналы) и встречная (фары)
  const car=(x,z,dir,body)=>{const fz=1-fogK(z-camz,D),bc=s3(m3(h3(body),FOG,(1-fz)*.7));
    box3(c,cam,[x-90,x+90,-20,-120,z,z+440],{top:bc,left:bc,right:bc,front:s3(k3(m3(h3(body),FOG,(1-fz)*.7),.8)),back:bc});
    box3(c,cam,[x-75,x+75,-120,-185,z+110,z+330],{top:'#0b0c10',left:'#14161c',right:'#14161c',front:'#191b22',back:'#191b22'});
    const lz=dir>0?z:z+440,col=dir>0?'#ff2a2a':'#fff6e0';for(const sx of [-62,62]){glow3(c,cam,[x+sx,-85,lz-2],dir>0?60:140,col,.9*fz);refl3(c,cam,[x+sx,-85,lz],dir>0?70:160,col,.5*fz,5);}
    if(dir<0)beam(c,cam.P(x,-85,z)[0],cam.P(x,-85,z)[1],Math.PI,.8,300,'#fff2d8',.12);};
  car(-750,5200,-1,'#1c1f26');car(600,3600,1,'#101114');car(-350,9800,-1,'#22232a');car(320,12500,1,'#18191d');
}

/* ---------- кадр 3: «Вниз. Тверская. Клуб» — ты идёшь мимо очереди, охранник снимает канат ---------- */
// Ночная Тверская из v7: мокрый асфальт, фонари, фары, в конце — Кремль. Справа клуб VELVET: вертикальный неон, дверь светится,
// очередь за канатом оборачивается на тебя, охранник на красной дорожке отстёгивает канат — проходи.
function velvetFacade10(){return cache('velF10',900,1100,(x,w,h)=>{// фасад у двери: камень, дверь (x 300…600, y 640…1100), козырёк
  x.fillStyle=LG(x,0,0,0,h,[[0,'#120d14'],[1,'#1c1218']]);x.fillRect(0,0,w,h);
  x.globalAlpha=.25;for(let j=0;j<h;j+=46)for(let i=(j/46%2)*60;i<w;i+=120){x.fillStyle=(i+j)%3?'#2a1c22':'#1a1216';x.fillRect(i+2,j+2,116,42);}x.globalAlpha=1;
  const d0=300,d1=600,dt=640,db=1100;x.fillStyle=LG(x,0,dt,0,db,[[0,'#ffb07a'],[.4,'#ff4f9a'],[1,'#5a1440']]);x.fillRect(d0,dt,d1-d0,db-dt);
  x.save();x.beginPath();x.rect(d0,dt,d1-d0,db-dt);x.clip();x.fillStyle='rgba(255,240,225,.7)';x.beginPath();x.ellipse(450,dt+50,170,70,0,0,TAU);x.fill();
  const r=rng(9);for(let i=0;i<6;i++){const px=d0+30+i*50+r()*14,ph=200+r()*70;x.fillStyle='rgba(40,6,30,.85)';x.beginPath();x.ellipse(px,db-ph-22,15,19,0,0,TAU);x.fill();x.beginPath();x.moveTo(px-28,db);x.quadraticCurveTo(px-30,db-ph+24,px,db-ph);x.quadraticCurveTo(px+30,db-ph+24,px+28,db);x.closePath();x.fill();}
  x.restore();x.strokeStyle='#c9a24a';x.lineWidth=10;x.strokeRect(d0-5,dt-5,d1-d0+10,db-dt+10);
  // козырёк и лампочки
  x.fillStyle='#050507';x.fillRect(200,560,500,50);x.fillStyle='rgba(255,215,160,.9)';for(let i=0;i<6;i++){x.beginPath();x.arc(240+i*84,606,7,0,TAU);x.fill();}
  // горизонтальный неон над козырьком
  x.font='700 120px Osw';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';
  x.save();x.shadowColor='#ff2e8f';x.shadowBlur=40;x.strokeStyle='#ff2e8f';x.lineWidth=14;x.globalAlpha=.55;x.strokeText('VELVET',450,470);x.restore();
  x.save();x.shadowColor='#ff2e8f';x.shadowBlur=14;x.strokeStyle='#ff4aa6';x.lineWidth=6;x.strokeText('VELVET',450,470);x.restore();x.fillStyle='#ffe4f2';x.fillText('VELVET',450,470);
  x.font='600 30px Man';x.letterSpacing='14px';x.fillStyle='#8adfff';x.fillText('CLUB · TVERSKAYA',450,545);x.letterSpacing='0px';});}
function carpet10(){return cache('carp10',400,800,(x,w,h)=>{x.fillStyle='#6a0c18';x.fillRect(0,0,w,h);x.globalAlpha=.25;x.drawImage(noiseTex('pap',256,256,6,3),0,0,w,h);x.globalAlpha=1;
  x.fillStyle='rgba(255,120,140,.25)';x.fillRect(0,0,10,h);x.fillRect(w-10,0,10,h);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(14,0,6,h);x.fillRect(w-20,0,6,h);});}
V10.club=(c,t,o={})=>{const E=o.E||[1275,-165,300],cam=C3(E,o.T||[1430,-300,2400],o.f||980,o.roll||0),FX=1700;
  tverBG10(c,t,cam,E);
  // фасад клуба у двери (поверх фасада дома): x=1700, z 1150…1600 (текстура читается слева направо — U против z)
  const z0=1150,z1=1600;texPlane(c,cam,velvetFacade10(),[FX-1,-1100*.42,z1],[0,0,-(z1-z0)],[0,1100*.42,0],6,6);
  const dc=cam.P(FX-2,-130,1375);glowDot(c,dc[0],dc[1],420*dc[3],'#ff4f9a',.6);beam(c,dc[0],dc[1]-80*dc[3],Math.PI*.6,.9,700*dc[3],'#ff8ab0',.25);
  // вертикальная неоновая вывеска на кронштейне
  {const np=cam.P(1610,-1150,1120),nq=cam.P(1610,-560,1120);if(np[2]>3){const h=nq[1]-np[1],w=h*.2;ln3(c,cam,[FX,-1000,1120],[1610,-1000,1120],'#18121a',10);
    c.fillStyle='#120812';c.fillRect(np[0]-w/2,np[1],w,h);c.strokeStyle='#2a1a24';c.lineWidth=3;c.strokeRect(np[0]-w/2,np[1],w,h);glowDot(c,np[0],np[1]+h/2,h*.95,'#ff2e8f',.5);
    c.save();c.translate(np[0],np[1]);font(c,{f:'O',w:700,s:w*.72});c.textAlign='center';c.textBaseline='middle';c.shadowColor='#ff2e8f';c.shadowBlur=26;c.fillStyle='#ffd1ea';'VELVET'.split('').forEach((ch,i)=>c.fillText(ch,0,h*(.1+i*.16)));c.restore();
    refl3(c,cam,[1610,-850,1120],320,'#ff2e8f',.4,4);}}
  // красная дорожка от двери к бордюру
  texPlane(c,cam,carpet10(),[1240,-.5,1460],[FX-1240,0,0],[0,0,-180],6,4);
  refl3(c,cam,[FX-10,-130,1375],300,'#ff4f9a',.45,5);
  // очередь — за дверью вдоль стены, за канатом; все оборачиваются на тебя
  const qx=1560,posts=[];for(let z=1480;z<=2400;z+=150)posts.push(z);
  const Q=[['w4',1630,2280,'dress','#5a1030'],['m5',1650,2140,'trousers','#16171c'],['w3',1615,2000,'dress','#101014'],['m2',1655,1860,'trousers','#1a1c22'],['w2',1620,1720,'dress','#2a0e1e'],['m1',1650,1590,'trousers','#15161b']];
  for(let i=posts.length-1;i>=0;i--){stanchion(c,cam,qx,posts[i],100);if(i<posts.length-1)rope3(c,cam,[qx,-92,posts[i]],[qx,-92,posts[i+1]],12);
    for(const q of Q)if(q[2]>posts[i]&&q[2]<=posts[i]+150){const [f,x,z,legs,lc]=q,hp=cam.P(x,-163,z);
      PPL.full(c,f,{x:hp[0],y:hp[1],s:hp[3]*U10,legs,lc,t:-.5,lit:1,key:'#ffd2e4',rim:'#ff4aa6',rs:1,ra:.85,amb:.6,mood:H1(z)>.5?'smirk':'flat',look:[-.6,.1],
        cloth:legs==='dress'?{k:'shirt',c1:lc,c2:PPL.mix(lc,'#ffffff',.1)}:{k:'suit',c1:'#16171c',c2:'#d9dce2'},down:'both'});}}
  // поперечный канат: охранник отстегнул его со своей стойки — путь к двери открыт
  const pA=[1215,640],pB=[1480,700];
  const gH=[1440,-172,760],hp=cam.P(...gH),hand=[1392,-104,700];
  stanchion(c,cam,pB[0],pB[1],100);
  PPL.full(c,'guard',{x:hp[0],y:hp[1],s:hp[3]*U10,legs:'trousers',lc:'#08080a',t:-.22,lit:1,key:'#ffd2c8',rim:'#ffb070',rs:1,ra:.9,amb:.58,mood:'stern',look:[-.45,.1],sh:1.3,len:540,
    cloth:{k:'suit',c1:'#0a0a0d',c2:'#18181c',tie:'#050506'},down:'R'});
  {const ear=cam.P(gH[0]-8.5,-171,gH[2]-2),s0=ear[3];c.strokeStyle='rgba(210,220,235,.65)';c.lineWidth=Math.max(1,.3*s0);c.beginPath();for(let i=0;i<=24;i++){const k=i/24;const xx=ear[0]-3*s0*k+Math.sin(k*30)*.7*s0,yy=ear[1]+k*15*s0;i?c.lineTo(xx,yy):c.moveTo(xx,yy);}c.stroke();}
  {const el=[gH[0]-24,-122,gH[2]-14],h=cam.P(...hand);PPL.sleeve3(c,cam,[gH[0]-21,-155,gH[2]],el,hand,{col:'#0a0a0d',ws:13,we:11,ww:9,cuff:'#18181c',lit:1});
    rope3(c,cam,[pA[0],-92,pA[1]],[hand[0]-2,hand[1]+2,hand[2]],30);
    const e=cam.P(...el);PPL.hand2(c,h[0],h[1],h[3]*1.05,Math.atan2(h[1]-e[1],h[0]-e[0]),{sk:PPL.T.guard.skin,pose:'fist'});
    // латунный крюк каната в кулаке
    c.fillStyle=RG(c,h[0]-2,h[1]+6*h[3],1,3*h[3],[[0,'#fff1b8'],[1,'#8a6418']]);c.beginPath();c.arc(h[0]+2*h[3],h[1]+5*h[3],2.4*h[3],0,TAU);c.fill();}
  stanchion(c,cam,pA[0],pA[1],100);
  // мокрый асфальт перед тобой: отражения неона и двери, круги от капель
  refl3(c,cam,[1610,-900,1120],520,'#ff2e8f',.55,7);refl3(c,cam,[FX-10,-150,1375],380,'#ff7ab0',.4,7);refl3(c,cam,[1440,-120,760],200,'#ffb070',.2,6);
  c.save();c.strokeStyle='rgba(255,190,220,.22)';c.lineWidth=1.2;for(let i=0;i<16;i++){const q=cam.P(lp(1150,1450,H1(i*3.3)),-.2,lp(420,700,H1(i*7.1))),r=(2+4*H1(i*1.7))*q[3];c.beginPath();c.ellipse(q[0],q[1],r,r*.3,0,0,TAU);c.stroke();}c.restore();
  c.save();reset(c);c.fillStyle=LG(c,0,HH*.78,0,HH,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.55)']]);c.fillRect(0,0,WW,HH);c.restore();
  rain(c,t,.7,{n:110});
  haze3(c,cam,2600,-300,.08,'#ffb0d0',8,9,t);
  punch(c,1.12,1.12);fin10(c,t,{warm:'#ff8a4c',cool:'#1d1f55',ga:.16,vig:.62,bloom:.34});
};

/* ---------- кадр 4: вип — «В вип-зоне ждёт Миша. Дыра в шестьсот тысяч» ---------- */
// Глаза Макса на диване вип-зоны. Напротив Миша (лысый, невысокий) подался вперёд и тычет в салфетку «600 000 $ · 30 дней»,
// слева Вадим (пухлый, светлый) смеётся и поднимает бокал. Тебе наливают: бутылка в салфетке справа, струя в бокал.
// За диваном — клуб: лучи в дыму, толпа силуэтами, огни.
function napkinTex10(){return cache('napkin10',600,600,(x,w,h)=>{x.fillStyle='#f6f3ec';x.fillRect(0,0,w,h);
  x.strokeStyle='rgba(0,0,0,.06)';x.lineWidth=2;for(let i=0;i<w;i+=12){x.beginPath();x.moveTo(i,0);x.lineTo(i,h);x.stroke();}
  x.strokeStyle='rgba(0,0,0,.1)';x.lineWidth=3;x.beginPath();x.moveTo(w/2,0);x.lineTo(w/2,h);x.moveTo(0,h/2);x.lineTo(w,h/2);x.stroke();
  x.fillStyle='rgba(200,40,90,.55)';x.font='700 34px Man';x.textAlign='center';x.fillText('VELVET',w/2,70);
  x.fillStyle='#1c2a6e';x.font='600 118px Cav';x.fillText('600 000 $',w/2,300);x.font='600 72px Cav';x.fillText('30 дней →',w/2,420);
  x.strokeStyle='#1c2a6e';x.lineWidth=5;x.beginPath();x.moveTo(120,320);x.bezierCurveTo(250,345,380,330,500,318);x.stroke();
  x.beginPath();x.ellipse(w/2,280,250,120,-.05,0,TAU);x.stroke();
  x.fillStyle='rgba(180,120,60,.22)';x.beginPath();x.ellipse(470,500,70,60,0,0,TAU);x.fill();});}
V10.vip=(c,t,o={})=>{const E=o.E||[0,-118,0],cam=C3(E,o.T||[2,-66,220],o.f||1250,o.roll||-.02),ac='#ff2f8e',ac2='#3fd6ff',LD=[.5,-.85];
  // клуб за диваном: лучи, толпа, огни — в размытии
  blurred(c,14,g=>{g.fillStyle=LG(g,0,0,0,HH,[[0,'#0a0410'],[.55,'#1c0a26'],[1,'#07030a']]);g.fillRect(0,0,WW,HH);
    for(let i=0;i<7;i++)beam(g,90+i*150,-60,(i-3)*.12+Math.sin(t+i)*.1,.22,1300,[ac,ac2,'#ffffff'][i%3],.7);
    for(let i=0;i<24;i++)sil(g,(i+.5)*WW/24,560+H1(i)*50,.4,{col:'#09040d',up:H1(i*5)>.5?.8:0,both:H1(i*9)>.7,side:H1(i)>.5?1:-1});});
  const bb=bokeh('vip10',WW,HH,50,[ac,ac2,'#ffd25a','#ffffff'],20,90,9,3);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.7;c.drawImage(bb,0,0);c.restore();
  // диван напротив: дуга, бархат, стёжка, неоновая подсветка по краю
  const R=118,zc=205,arc=(y,r,a0,a1,n=40)=>{const P=[];for(let i=0;i<=n;i++){const a=lp(a0,a1,i/n);P.push(cam.P(Math.sin(a)*r,y,zc+Math.cos(a)*r));}return P;};
  const back=[...arc(-108,R,-1.75,1.75),...arc(-42,R-6,1.75,-1.75)];
  c.fillStyle=LG(c,0,cam.P(0,-108,zc+R)[1],0,cam.P(0,-42,zc+R)[1],[[0,'#8c1426'],[.5,'#5a0a16'],[1,'#2a040b']]);PP(c,back);c.fill();
  c.save();PP(c,back);c.clip();c.strokeStyle='rgba(0,0,0,.4)';c.lineWidth=2.5;for(let a=-1.7;a<=1.7;a+=.17){const p0=cam.P(Math.sin(a)*R,-108,zc+Math.cos(a)*R),p1=cam.P(Math.sin(a)*(R-6),-42,zc+Math.cos(a)*(R-6));c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(p1[0],p1[1]);c.stroke();}
  for(let y=-98;y<-45;y+=13){const L=arc(y,R-2,-1.7,1.7);c.beginPath();L.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();}
  c.globalCompositeOperation='screen';const L2=arc(-108,R,-1.7,1.7);c.strokeStyle=rgba(ac,.55);c.lineWidth=5;c.beginPath();L2.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();c.restore();
  const seat=[...arc(-42,R-6,-1.75,1.75),...arc(-38,R-62,1.75,-1.75)];c.fillStyle='#3a0610';PP(c,seat);c.fill();
  // Вадим: слева, смеётся, поднял бокал
  const VH=[-58,-112,190];
  bustAt(c,cam,'vadim',{h:VH,t:.4,lit:1,key:'#ffc89a',rim:'#3fd6ff',rs:-1,ra:.75,amb:.34,mood:'smile',look:[.55,.15],tilt:-.04,cloth:{k:'sweater',c1:'#3c4f6e'},down:'L'});
  {const el=[VH[0]+20,-82,VH[2]-4],wr=[VH[0]+30,-110,VH[2]-22];PPL.sleeve3(c,cam,[VH[0]+20,-98,VH[2]],el,wr,{col:'#3c4f6e',ws:12,we:11,ww:9.5,cuff:false,lit:1});
    const w=cam.P(...wr),gl=w[3];flute(c,w[0]+1*gl,w[1]+3*gl,23*gl,.62,t,{foam:.3});PPL.hand2(c,w[0]-2*gl,w[1]+5*gl,gl*.95,-1.4,{sk:PPL.T.vadim.skin,pose:'fist'});}
  // Миша: напротив, подался вперёд, тычет пальцем в салфетку
  const MH=[6,-108,212];
  bustAt(c,cam,'misha',{h:MH,t:-.06,lit:1,key:'#ffc89a',rim:'#ff4aa6',rs:-1,ra:.9,amb:.4,mood:'smirk',look:[-.05,.3],tilt:.03,cloth:{k:'shirt',c1:'#1a1418',c2:PPL.T.misha.skin,chain:1},down:'R'});
  // стол: тёмное стекло, свеча, ведро, салфетка
  const TY=-45,tq=fq(c,cam,[[-62,TY,62],[62,TY,62],[62,TY,150],[-62,TY,150]],'rgba(14,10,18,.94)');
  if(tq){c.save();PP(c,tq);c.clip();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,tq[2][1],0,tq[0][1],[[0,'rgba(255,80,160,.3)'],[.6,'rgba(120,60,160,.12)'],[1,'rgba(60,200,255,.1)']]);c.fillRect(0,0,WW,HH);
    c.globalAlpha=.5;c.save();c.translate(0,tq[2][1]);c.scale(1,-.45);c.drawImage(bokeh('vip10',WW,HH,50,[ac,ac2,'#ffd25a','#ffffff'],20,90,9,3),0,-HH*.9);c.restore();c.globalAlpha=1;
    const cp=cam.P(-46,TY,104);c.fillStyle=RG(c,cp[0],cp[1],0,260,[[0,'rgba(255,180,100,.35)'],[1,'rgba(255,180,100,0)']]);c.fillRect(0,0,WW,HH);c.restore();
    c.strokeStyle='rgba(255,220,190,.55)';c.lineWidth=2.5;PP(c,tq);c.stroke();}
  {const p=cam.P(-46,TY,104);c.fillStyle='rgba(255,230,190,.85)';c.fillRect(p[0]-2.4*p[3],p[1]-6*p[3],4.8*p[3],6*p[3]);glowDot(c,p[0],p[1]-7*p[3],34*p[3],'#ffb060',.6);glowDot(c,p[0],p[1]-7*p[3],3*p[3],'#fff4d0',1);}
  const NC=[-20,TY-.2,124],NA=.28,na=Math.cos(NA),nb=Math.sin(NA),NW=15;
  texPlane(c,cam,napkinTex10(),[NC[0]-NW/2*na-NW/2*nb,NC[1],NC[2]-NW/2*nb+NW/2*na],[NW*na,0,NW*nb],[NW*nb,0,-NW*na],5,5);
  {const w0=cam.P(MH[0]-6,-58,NC[2]+18),tg=cam.P(NC[0]+1,TY,NC[2]),sc=w0[3],an=Math.atan2(tg[1]-w0[1],tg[0]-w0[0]),w=[tg[0]-Math.cos(an)*16.9*sc,tg[1]-Math.sin(an)*16.9*sc],wr=unproj10(cam,w[0],w[1],-58),el=[(MH[0]-18+wr[0])/2-4,-76,(MH[2]+wr[2])/2+4];
    PPL.sleeve3(c,cam,[MH[0]-18,-94,MH[2]-4],el,wr,{col:'#1a1418',ws:11,we:10,ww:8.6,cuff:false,lit:1});PPL.hand2(c,w[0],w[1],sc,an,{sk:PPL.T.misha.skin,pose:'point',flip:true});}
  {const bx=44,bz=128,b=cam.P(bx,TY,bz),q=b[3],r=11*q,hb=22*q,tp=b[1]-hb;
    c.fillStyle=LG(c,b[0]-r,0,b[0]+r,0,[[0,'#3c3f45'],[.25,'#e9ecf1'],[.4,'#9aa0a8'],[.75,'#5a5e66'],[1,'#2a2c31']]);c.beginPath();c.moveTo(b[0]-r,tp);c.lineTo(b[0]-r*.86,b[1]);c.ellipse(b[0],b[1],r*.86,r*.26,0,Math.PI,0,true);c.lineTo(b[0]+r,tp);c.closePath();c.fill();
    c.fillStyle='#d8dde4';c.beginPath();c.ellipse(b[0],tp,r,r*.3,0,0,TAU);c.fill();c.fillStyle='rgba(225,242,255,.95)';for(let i=0;i<10;i++){c.beginPath();c.arc(b[0]+(H1(i)-.5)*r*1.4,tp+(H1(i*3)-.5)*r*.4,2.4*q,0,TAU);c.fill();}}
  // твой бокал на столе: наливают — бутылка в белой салфетке сверху справа (официант за кадром)
  {const fb=cam.P(14,TY,88),q=fb[3],G=flute(c,fb[0],fb[1],24*q,.55,t,{foam:.9}),ly=lp(G.cupB-10,G.rim+48*24*q/900,.55);
    const nk=[fb[0]+7*q,G.rim-13*q],bs=30*q/744,ang=-3.72;
    c.save();c.lineCap='round';c.strokeStyle=LG(c,nk[0],nk[1],fb[0],ly,[[0,'rgba(255,224,140,.95)'],[1,'rgba(255,210,110,.85)']]);c.lineWidth=1.1*q;c.beginPath();c.moveTo(nk[0],nk[1]);c.quadraticCurveTo(nk[0]-1*q,nk[1]+6*q,fb[0]+1*q,ly);c.stroke();
    c.strokeStyle='rgba(255,255,235,.8)';c.lineWidth=.3*q;c.beginPath();c.moveTo(nk[0]-.3*q,nk[1]+.4*q);c.quadraticCurveTo(nk[0]-1.4*q,nk[1]+6*q,fb[0]+.6*q,ly);c.stroke();c.restore();
    for(let i=0;i<10;i++){const a=-Math.PI/2+(H1(i*3.3)-.5)*1.6,r=(1+3*H1(i*5.1))*q;glowDot(c,fb[0]+Math.cos(a)*r,ly-.6*q+Math.sin(a)*r*.5,.7*q,'#fff1c0',.8);}
    bottle(c,nk[0],nk[1],ang,bs);
    // рука официанта за кадром: чёрный рукав, кисть в салфетке
    {const th=ang+Math.PI,ex=nk[0]+Math.cos(th)*760*bs,ey=nk[1]+Math.sin(th)*760*bs;c.save();c.strokeStyle='#0b0a0d';c.lineCap='round';c.lineWidth=11*q;c.beginPath();c.moveTo(ex,ey);c.lineTo(WW+80,ey-120);c.stroke();
      c.strokeStyle='rgba(255,90,170,.35)';c.lineWidth=1.2*q;c.beginPath();c.moveTo(ex,ey-5.2*q);c.lineTo(WW+80,ey-125-5*q);c.stroke();c.strokeStyle='#f2efe8';c.lineWidth=11.5*q;c.beginPath();c.moveTo(ex,ey);c.lineTo(ex+Math.cos(-.35)*2*q,ey+Math.sin(-.35)*2*q);c.stroke();c.restore();}
    c.save();c.translate(nk[0],nk[1]);c.rotate(ang+Math.PI);c.scale(bs,bs);c.globalCompositeOperation='screen';c.strokeStyle='rgba(255,90,170,.55)';c.lineWidth=10;c.beginPath();c.moveTo(150,-19);c.bezierCurveTo(230,-22,260,-74,330,-80);c.lineTo(720,-82);c.stroke();c.strokeStyle='rgba(90,210,255,.35)';c.beginPath();c.moveTo(330,80);c.lineTo(720,82);c.stroke();c.restore();
    c.save();c.translate(nk[0],nk[1]);c.rotate(ang+Math.PI);c.scale(bs,bs);c.fillStyle=LG(c,0,-90,0,90,[[0,'#d9d6cf'],[.4,'#fbfaf6'],[1,'#bdb8ae']]);c.beginPath();c.moveTo(380,-88);c.lineTo(700,-96);c.lineTo(760,-10);c.lineTo(700,96);c.lineTo(380,88);c.closePath();c.fill();
    c.strokeStyle='rgba(0,0,0,.14)';c.lineWidth=5;for(let i=0;i<6;i++){c.beginPath();c.moveTo(410+i*50,-70);c.lineTo(430+i*50,70);c.stroke();}c.restore();}
  dof(c,{px:10,top:.7,m0:.3,m1:.6,bot:.2});
  punch(c,1.1,1.16);fin10(c,t,{warm:'#ff6aa0',cool:'#20306b',ga:.14,vig:.62,bloom:.3});
};

// экранная точка → точка мира на горизонтальной плоскости y (подбор Ньютоном)
function unproj10(cam,sx,sy,y){let x=0,z=200;for(let i=0;i<30;i++){const p=cam.P(x,y,z),px=cam.P(x+1,y,z),pz=cam.P(x,y,z+1),a=px[0]-p[0],b=pz[0]-p[0],cc=px[1]-p[1],d=pz[1]-p[1],ex=sx-p[0],ey=sy-p[1],det=a*d-b*cc;if(Math.abs(det)<1e-9)break;
  x+=(ex*d-b*ey)/det;z+=(a*ey-cc*ex)/det;if(Math.abs(ex)+Math.abs(ey)<.05)break;}return [x,y,z];}

/* ---------- кадр 5: телефон — «Ты звонишь сказать, что всё вернул. Гудки» ---------- */
// Ночь, машина. Телефон в держателе на панели: исходящий «Вадим», 03:47, батарея 9 %. За лобовым — Москва в дожде и расфокусе,
// на пассажирском — открытая сумка с пачками долларов. Рук нет.
function callTex10(){return cache('call10',710,1470,(x,w,h)=>{x.clearRect(0,0,w,h);RR(x,0,0,w,h,96);x.fillStyle='#0b0c0f';x.fill();RR(x,4,4,w-8,h-8,92);x.strokeStyle='#3a3d44';x.lineWidth=5;x.stroke();
  x.save();RR(x,26,26,w-52,h-52,76);x.clip();
  // фон: фото Вадима размыто
  const av=mkc(240,240),g=av.getContext('2d');g.fillStyle='#3c4f6e';g.fillRect(0,0,240,240);PPL.bust(g,'vadim',{x:120,y:110,s:.9,t:.15,lit:-1,key:'#ffffff',amb:.25,mood:'smile',look:[.05,0],cloth:{k:'sweater',c1:'#3c4f6e'}});
  x.filter='blur(40px) brightness(.55) saturate(1.2)';x.drawImage(av,-200,-100,w+400,h+200);x.filter='none';x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,0,w,h);
  x.fillStyle='#000';RR(x,w/2-90,48,180,52,26);x.fill();
  x.fillStyle='#fff';x.font='600 30px Man';x.fillText('03:47',70,92);x.fillStyle='#ff3b30';RR(x,w-122,72,52,22,6);x.fill();x.fillStyle='#fff';x.font='700 16px Man';x.fillText('9',w-104,89);
  // аватар
  x.save();x.beginPath();x.arc(w/2,330,120,0,TAU);x.clip();x.drawImage(av,w/2-120,210,240,240);x.restore();x.strokeStyle='rgba(255,255,255,.25)';x.lineWidth=3;x.beginPath();x.arc(w/2,330,121,0,TAU);x.stroke();
  x.textAlign='center';x.fillStyle='#fff';x.font='600 74px Man';x.fillText('Вадим',w/2,540);x.font='500 34px Man';x.fillStyle='rgba(255,255,255,.7)';x.fillText('вызов…',w/2,596);
  // кнопки
  const B=[['звук выкл.',0],['клавиши',1],['динамик',2],['добавить',3],['FaceTime',4],['контакты',5]];
  B.forEach(([t2,i])=>{const bx=w/2+((i%3)-1)*190,by=900+Math.floor(i/3)*200;x.fillStyle=i===2?'rgba(255,255,255,.85)':'rgba(255,255,255,.2)';x.beginPath();x.arc(bx,by,62,0,TAU);x.fill();
    x.fillStyle=i===2?'#111':'#fff';x.font='700 30px Man';x.fillText(['◐','⠿','♪','+','▶','☰'][i],bx,by+10);x.fillStyle='rgba(255,255,255,.85)';x.font='500 22px Man';x.fillText(t2,bx,by+96);});
  x.fillStyle='#ff3b30';x.beginPath();x.arc(w/2,1300,74,0,TAU);x.fill();x.save();x.translate(w/2,1300);x.rotate(2.36);x.fillStyle='#fff';x.beginPath();x.roundRect(-34,-10,68,22,10);x.fill();x.restore();
  x.textAlign='left';x.restore();
  x.save();RR(x,26,26,w-52,h-52,76);x.clip();x.fillStyle=LG(x,0,0,w,h,[[0,'rgba(255,255,255,0)'],[.45,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.12)'],[.6,'rgba(255,255,255,0)']]);x.fillRect(0,0,w,h);x.restore();});}
V10.phone=(c,t,o={})=>{
  // лобовое стекло: ночной город в расфокусе, дождь
  c.fillStyle=LG(c,0,0,0,HH,[[0,'#05060c'],[.3,'#0c1022'],[.5,'#1a1424'],[1,'#030305']]);c.fillRect(0,0,WW,HH);
  blurred(c,22,g=>{g.fillStyle=LG(g,0,0,0,1100,[[0,'#060814'],[.6,'#151a30'],[1,'#2a1c22']]);g.fillRect(0,0,WW,1100);
    for(let i=0;i<9;i++){const x=i*130+40,hh=300+H1(i*3)*500;g.fillStyle='#0a0c16';g.fillRect(x,820-hh,110,hh);for(let k=0;k<20;k++){if(H1(i*31+k)>.45)continue;g.fillStyle=H1(k*7+i)>.5?'#ffcf86':'#ffb35c';g.fillRect(x+12+(k%3)*32,820-hh+30+Math.floor(k/3)*48,16,24);}}
    g.fillStyle='#120e14';g.fillRect(0,820,WW,300);});
  c.save();c.globalCompositeOperation='screen';
  const BK=[[300,820,90,'#ff2a2a',.9],[380,830,70,'#ff2a2a',.8],[700,800,60,'#ffb35c',.7],[860,760,110,'#ffd9a0',.6],[160,700,80,'#4affb0',.5],[560,760,50,'#ff2a2a',.7],[980,840,70,'#ffb35c',.6],[60,840,120,'#ff8a40',.45]];
  for(const [x,y,r,col,a] of BK){c.fillStyle=RG(c,x,y,0,r,[[0,rgba(col,a)],[.6,rgba(col,a*.55)],[1,rgba(col,0)]]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  c.restore();
  // капли на стекле
  for(let i=0;i<140;i++){const x=H1(i*1.7)*WW,y=H1(i*3.9)*1000,r=2+5*H1(i*5.3);c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.arc(x-r*.3,y-r*.35,r*.3,0,TAU);c.fill();}
  // дворник
  c.save();c.strokeStyle='#050507';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(-40,1060);c.lineTo(820,620);c.stroke();c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=3;c.beginPath();c.moveTo(-40,1050);c.lineTo(820,610);c.stroke();c.restore();
  // панель: кожа, изгиб, блики от города
  c.save();c.beginPath();c.moveTo(0,1080);c.bezierCurveTo(300,1020,780,1010,WW,1060);c.lineTo(WW,HH);c.lineTo(0,HH);c.closePath();
  c.fillStyle=LG(c,0,1010,0,HH,[[0,'#2a2630'],[.08,'#141218'],[1,'#050506']]);c.fill();c.clip();
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,1010,0,1120,[[0,'rgba(255,120,90,.25)'],[1,'rgba(255,120,90,0)']]);c.fillRect(0,1000,WW,140);
  c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=2;c.beginPath();c.moveTo(0,1150);c.bezierCurveTo(300,1100,780,1090,WW,1140);c.stroke();c.restore();
  // руль слева, в расфокусе
  c.save();c.filter='blur(6px)';c.strokeStyle='#0a0a0d';c.lineWidth=90;c.beginPath();c.arc(-120,1500,520,-1.2,.6);c.stroke();c.strokeStyle='rgba(255,170,120,.18)';c.lineWidth=6;c.beginPath();c.arc(-120,1500,560,-1.1,-.2);c.stroke();c.restore();
  // решётка обдува и держатель
  const cx=600,cy=1180;c.fillStyle='#0b0b0e';RR(c,cx-190,cy-30,380,120,24);c.fill();c.strokeStyle='rgba(220,225,235,.45)';c.lineWidth=4;RR(c,cx-190,cy-30,380,120,24);c.stroke();
  c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=3;for(let i=0;i<5;i++){c.beginPath();c.moveTo(cx-170,cy-6+i*22);c.lineTo(cx+170,cy-6+i*22);c.stroke();}
  // телефон в держателе
  const ph=callTex10(),pw=410,phh=pw*1470/710,px=cx-pw/2+10,py=cy-phh+40;
  c.save();c.translate(px+pw/2,py+phh/2);c.rotate(-.04);c.translate(-pw/2,-phh/2);
  c.save();c.filter='blur(18px)';c.fillStyle='rgba(0,0,0,.6)';RR(c,16,26,pw,phh,56);c.fill();c.restore();
  c.drawImage(ph,0,0,pw,phh);
  c.fillStyle='#16161a';RR(c,-14,phh*.42,22,150,8);c.fill();RR(c,pw-8,phh*.42,22,150,8);c.fill();c.fillStyle='#0c0c0f';RR(c,pw/2-50,phh-10,100,60,12);c.fill();
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,pw,phh,[[0,'rgba(255,120,90,.0)'],[.7,'rgba(255,120,90,.0)'],[.85,'rgba(255,140,110,.12)'],[1,'rgba(255,120,90,0)']]);RR(c,0,0,pw,phh,56);c.fill();c.restore();
  // свечение экрана на панели
  glowDot(c,cx,cy+60,380,'#8fa6ff',.18);
  // сумка на пассажирском: чёрный нейлон, молния раскрыта, пачки сотен в банковских лентах
  c.save();c.translate(800,1600);c.rotate(-.1);
  c.save();c.filter='blur(14px)';c.fillStyle='rgba(0,0,0,.7)';c.beginPath();c.ellipse(40,250,420,90,0,0,TAU);c.fill();c.restore();
  c.fillStyle=LG(c,0,-120,0,300,[[0,'#1b1b20'],[1,'#060608']]);c.beginPath();c.moveTo(-330,-40);c.bezierCurveTo(-240,-130,280,-140,400,-50);c.lineTo(430,300);c.lineTo(-360,300);c.closePath();c.fill();
  c.fillStyle='#050506';c.beginPath();c.moveTo(-300,-40);c.bezierCurveTo(-220,-110,260,-118,370,-50);c.bezierCurveTo(250,-20,-200,-10,-300,-40);c.fill();
  const bill=(x,y,a,w)=>{c.save();c.translate(x,y);c.rotate(a);const h=w*.44;c.fillStyle=LG(c,0,0,0,h,[[0,'#dfe5d2'],[1,'#a4b097']]);c.fillRect(-w/2,-h/2,w,h);c.strokeStyle='rgba(90,110,80,.5)';c.lineWidth=1.5;c.strokeRect(-w/2+5,-h/2+5,w-10,h-10);
    c.fillStyle='rgba(70,100,70,.45)';c.beginPath();c.ellipse(0,0,h*.32,h*.38,0,0,TAU);c.fill();c.fillStyle='#4a6a46';c.font=`800 ${h*.3}px Osw`;c.fillText('100',-w/2+8,-h/2+h*.34);c.fillText('100',w/2-h*.62,h/2-8);
    c.fillStyle=LG(c,0,-h/2,0,h/2,[[0,'#d9ad4a'],[1,'#9a7420']]);c.fillRect(-w*.08,-h/2,w*.16,h);c.restore();};
  for(let r=0;r<2;r++)for(let k=0;k<5;k++)bill(-240+k*130+r*40,-70+r*36-Math.abs(k-2)*6,-.05+H1(k+r*7)*.12,140);
  bill(220,-112,.5,140);bill(-20,-118,-.35,140);
  // ручки, молния, складки нейлона
  c.lineCap='round';for(const [x0,x1,yy] of [[-180,40,-150],[60,280,-160]]){c.strokeStyle='#0a0a0c';c.lineWidth=22;c.beginPath();c.moveTo(x0,-56);c.bezierCurveTo(x0+20,yy-120,x1-20,yy-120,x1,-60);c.stroke();c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=4;c.beginPath();c.moveTo(x0+4,-62);c.bezierCurveTo(x0+24,yy-118,x1-24,yy-118,x1-4,-66);c.stroke();}
  c.strokeStyle='rgba(180,180,190,.5)';c.lineWidth=3;c.setLineDash([4,4]);c.beginPath();c.moveTo(-330,-36);c.bezierCurveTo(-240,-10,300,-14,400,-44);c.stroke();c.setLineDash([]);
  c.fillStyle='#b9bcc4';RR(c,360,-52,26,40,6);c.fill();
  c.strokeStyle='rgba(255,255,255,.07)';c.lineWidth=10;for(const x of [-200,40,260]){c.beginPath();c.moveTo(x,20);c.quadraticCurveTo(x+40,140,x+10,290);c.stroke();}
  c.globalCompositeOperation='screen';c.fillStyle=RG(c,-100,-120,0,400,[[0,'rgba(140,160,255,.25)'],[1,'rgba(140,160,255,0)']]);c.fillRect(-400,-200,900,500);
  c.strokeStyle='rgba(210,210,220,.35)';c.lineWidth=5;c.beginPath();c.moveTo(-300,-44);c.bezierCurveTo(-220,-118,260,-124,372,-54);c.stroke();c.restore();
  vignette(c,.6);grain(c,Math.floor(t*30),.04);lightBloom(c,.2);
};

/* ---------- кадр 6: туалет клуба — «Ты поднимаешь глаза на зеркало — и нравишься себе» ---------- */
// Зеркало в латунной раме на чёрном мраморе. В зеркале — туалет клуба из v7 (кабинки, розовая щель двери, мигает лампа) и Макс:
// довольная ухмылка, свет сверху. На переднем плане белый мрамор: раковина, латунный кран, чёрная карта и белая дорожка, свёрнутая сотня.
function marbleTex10(){return cache('marble10',900,500,(x,w,h)=>{x.fillStyle=LG(x,0,0,w,h,[[0,'#e6e1da'],[1,'#cfc8bf']]);x.fillRect(0,0,w,h);const r=rng(17);
  for(let i=0;i<16;i++){let px=r()*w,py=r()*h,ang=(r()-.5)*.8;x.strokeStyle=`rgba(${100+r()*40},${96+r()*40},${92+r()*40},${.14+r()*.22})`;x.lineWidth=.8+r()*2.2;x.beginPath();x.moveTo(px,py);
    for(let k=0;k<10;k++){ang+=(r()-.5)*.6;const nx=px+Math.cos(ang)*60,ny=py+Math.sin(ang)*30;x.quadraticCurveTo((px+nx)/2+(r()-.5)*20,(py+ny)/2+(r()-.5)*14,nx,ny);px=nx;py=ny;}x.stroke();}
  x.globalAlpha=.1;x.drawImage(noiseTex('pap',256,256,6,3),0,0,w,h);x.globalAlpha=1;});}
// стена с кабинками за спиной — то, что видно в зеркале (рисуется в прямоугольник M)
function stallsBG10(c,t,M,o={}){const cx=M.x+M.w/2,hy=M.y+M.h*.46,fl=o.flick??1;
  c.fillStyle='#0c0a0e';c.fillRect(M.x,M.y,M.w,M.h);
  // потолок, пол в перспективе
  c.fillStyle=LG(c,0,M.y,0,hy,[[0,'#171218'],[1,'#0e0b10']]);c.beginPath();c.moveTo(M.x,M.y);c.lineTo(M.x+M.w,M.y);c.lineTo(cx+M.w*.36,hy-M.h*.2);c.lineTo(cx-M.w*.36,hy-M.h*.2);c.closePath();c.fill();
  c.fillStyle=LG(c,0,hy+M.h*.24,0,M.y+M.h,[[0,'#120e12'],[1,'#060507']]);c.beginPath();c.moveTo(M.x,M.y+M.h);c.lineTo(M.x+M.w,M.y+M.h);c.lineTo(cx+M.w*.36,hy+M.h*.24);c.lineTo(cx-M.w*.36,hy+M.h*.24);c.closePath();c.fill();
  // плитка на полу: линии к точке схода
  c.strokeStyle='rgba(0,0,0,.55)';c.lineWidth=2;for(let i=-8;i<=8;i++){c.beginPath();c.moveTo(cx+i*M.w*.045,hy+M.h*.24);c.lineTo(cx+i*M.w*.16,M.y+M.h);c.stroke();}
  // задняя стена: ряд кабинок из чёрного лака
  const bx0=cx-M.w*.36,bx1=cx+M.w*.36,by0=hy-M.h*.2,by1=hy+M.h*.24,n=5,dw=(bx1-bx0)/n;
  c.fillStyle='#1a151c';c.fillRect(bx0,by0,bx1-bx0,by1-by0);
  for(let i=0;i<n;i++){const x0=bx0+i*dw+dw*.06,x1=x0+dw*.88,y0=by0+(by1-by0)*.12,y1=by1-(by1-by0)*.05;
    c.fillStyle=LG(c,x0,0,x1,0,[[0,'#100d12'],[.5,'#231d26'],[1,'#0e0b10']]);c.fillRect(x0,y0,x1-x0,y1-y0);
    c.fillStyle='rgba(255,210,170,.12)';c.fillRect(x0+(x1-x0)*.18,y0,(x1-x0)*.05,y1-y0);
    c.fillStyle='#c9a24a';c.fillRect(x1-(x1-x0)*.16,(y0+y1)/2,(x1-x0)*.06,(y1-y0)*.08);
    const busy=i===1||i===3;c.fillStyle=busy?'#ff2a2a':'#2dff86';c.beginPath();c.arc(x1-(x1-x0)*.13,(y0+y1)/2-(y1-y0)*.06,(x1-x0)*.03,0,TAU);c.fill();glowDot(c,x1-(x1-x0)*.13,(y0+y1)/2-(y1-y0)*.06,(x1-x0)*.12,busy?'#ff2a2a':'#2dff86',.4);
    c.fillStyle=`rgba(255,170,110,${busy?.45:.18})`;c.fillRect(x0,y1,x1-x0,(by1-y1)*.6);}
  // розовый неон по верху кабинок, лампы на потолке (одна мигает)
  c.strokeStyle='#ff4aa6';c.lineWidth=4;c.beginPath();c.moveTo(bx0,by0+(by1-by0)*.08);c.lineTo(bx1,by0+(by1-by0)*.08);c.stroke();glowDot(c,cx,by0+(by1-by0)*.08,M.w*.5,'#ff2e8f',.35);
  for(let i=0;i<3;i++){const lx=cx+(i-1)*M.w*.22,ly=M.y+M.h*.1+i%2*6,on=i===2?fl:1;c.fillStyle=`rgba(255,240,215,${.9*on})`;c.beginPath();c.ellipse(lx,ly,M.w*.03,M.w*.008,0,0,TAU);c.fill();glowDot(c,lx,ly,M.w*.18,'#ffd9a0',.35*on);}
  // стены по бокам: кафель
  for(const sd of [-1,1]){const xa=sd<0?M.x:M.x+M.w,xb=sd<0?bx0:bx1;c.fillStyle=LG(c,xa,0,xb,0,[[0,'#1a1418'],[1,'#120e12']]);c.beginPath();c.moveTo(xa,M.y);c.lineTo(xb,by0);c.lineTo(xb,by1);c.lineTo(xa,M.y+M.h);c.closePath();c.fill();
    c.strokeStyle='rgba(0,0,0,.5)';c.lineWidth=2;for(let k=1;k<8;k++){const f=k/8;c.beginPath();c.moveTo(lp(xa,xb,f),lp(M.y,by0,f));c.lineTo(lp(xa,xb,f),lp(M.y+M.h,by1,f));c.stroke();}}}
V10.wc=(c,t,o={})=>{c.fillStyle='#07060a';c.fillRect(0,0,WW,HH);
  c.fillStyle=LG(c,0,0,WW,HH,[[0,'#141016'],[1,'#07060a']]);c.fillRect(0,0,WW,HH);
  c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;for(let i=0;i<10;i++){c.beginPath();c.moveTo(H1(i)*WW,0);c.bezierCurveTo(H1(i*3)*WW,500,H1(i*5)*WW,1200,H1(i*7)*WW,HH);c.stroke();}
  // зеркало: в нём кабинки за спиной и Макс
  const M={x:60,y:150,w:960,h:1300};
  c.save();c.beginPath();c.rect(M.x,M.y,M.w,M.h);c.clip();
  blurred(c,5,g=>stallsBG10(g,t,M,{flick:.3}));
  PPL.bust(c,'max',{x:560,y:760,s:1.78,t:.24,hr:-.05,lit:-1,key:'#ffe0b8',rim:'#ff4aa6',rs:1,ra:.95,amb:.5,mood:'smirk',look:[-.3,.04],blurS:1.78,cloth:{k:'suit',c1:'#141519',c2:'#ece9e2'},down:'both',len:600});
  // верхний свет: глаза в тени надбровий, блик на лбу
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=LG(c,0,560,0,M.y+M.h,[[0,'rgb(255,255,255)'],[.45,'rgb(225,210,205)'],[1,'rgb(140,120,130)']]);c.fillRect(M.x,560,M.w,M.y+M.h-560);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,420,0,560,[[0,'rgba(255,214,170,.2)'],[1,'rgba(255,214,170,0)']]);c.fillRect(0,0,WW,HH);c.restore();
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,M.x,M.y,M.x+M.w,M.y+M.h,[[0,'rgba(255,255,255,0)'],[.36,'rgba(255,245,235,.08)'],[.4,'rgba(255,245,235,.02)'],[1,'rgba(255,255,255,0)']]);c.fillRect(0,0,WW,HH);
  c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,255,255,.04)';c.lineWidth=16;for(let i=0;i<4;i++){c.beginPath();c.arc(220+i*160,1440,140+i*26,Math.PI*1.12,Math.PI*1.55);c.stroke();}
  for(let i=0;i<34;i++){const x=M.x+H1(i*2.3)*M.w,y=M.y+M.h-H1(i*5.1)*170,r=1.5+3*H1(i*7.7);c.fillStyle='rgba(255,255,255,.16)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  c.restore();
  c.strokeStyle=LG(c,M.x,0,M.x+M.w,0,[[0,'#6a4e1c'],[.5,'#f1d48c'],[1,'#5a3f14']]);c.lineWidth=18;c.strokeRect(M.x-9,M.y-9,M.w+18,M.h+18);
  c.fillStyle='#fff3dc';RR(c,240,92,600,20,10);c.fill();glowDot(c,540,102,560,'#ffbf70',.55);
  // столешница: белый мрамор, взгляд почти горизонтально — дальний край у зеркала
  const cam=C3([0,-30,0],[0,-30,100],1000,-.015),TZ0=8,TZ1=64;
  texPlane(c,cam,marbleTex10(),[-90,0,TZ1],[180,0,0],[0,0,-(TZ1-TZ0)],8,10);
  // раковина и латунный кран
  {const sc=cam.P(-24,0,56),R=17*sc[3],r=5*sc[3];c.fillStyle=RG(c,sc[0],sc[1]+r*.3,2,R,[[0,'#bdb7b0'],[.7,'#e6e1db'],[1,'#a29c94']]);c.beginPath();c.ellipse(sc[0],sc[1],R,r,0,0,TAU);c.fill();
    c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=2;c.stroke();c.fillStyle='#444';c.beginPath();c.ellipse(sc[0],sc[1]+r*.2,R*.07,r*.14,0,0,TAU);c.fill();
    // латунный кран «гусиная шея»: стойка, дуга, излив вниз к чаше
    const P=[[-24,0,64],[-24,-14,64],[-24,-21,62],[-24,-22,58.5],[-24,-19.5,56],[-24,-16,55.5]].map(q=>cam.P(...q)),k=P[0][3];
    const pipe=(w,col)=>{c.strokeStyle=col;c.lineWidth=w*k;c.lineCap='butt';c.lineJoin='round';c.beginPath();c.moveTo(P[0][0],P[0][1]);c.lineTo(P[1][0],P[1][1]);c.bezierCurveTo(P[2][0],P[2][1],P[3][0],P[3][1],P[4][0],P[4][1]);c.lineTo(P[5][0],P[5][1]);c.stroke();};
    c.fillStyle=LG(c,P[0][0]-3*k,0,P[0][0]+3*k,0,[[0,'#6a4e1c'],[.5,'#f6dc98'],[1,'#5a3f14']]);c.beginPath();c.ellipse(P[0][0],P[0][1],3*k,1*k,0,0,TAU);c.fill();
    pipe(2.4,'#6a4e1c');pipe(1.6,'#c9a24a');pipe(.5,'#fff1c0');
    c.fillStyle='#5a3f14';c.beginPath();c.ellipse(P[5][0],P[5][1],1.1*k,.4*k,0,0,TAU);c.fill();}
  // чёрная карта под углом, белая дорожка, свёрнутая сотня
  {const C0=[12,-.15,46],A=-.4,ca=Math.cos(A),sa=Math.sin(A),CW=8.56,CH=5.4,O=[C0[0]-CW/2*ca-CH/2*sa,C0[1],C0[2]-CW/2*sa+CH/2*ca];
    const U=[CW*ca,0,CW*sa],V=[CH*sa,0,-CH*ca];c.save();c.filter='blur(5px)';c.fillStyle='rgba(0,0,0,.45)';PP(c,pj(cam,[O,PPL.v(O,U),PPL.v(PPL.v(O,U),V),PPL.v(O,V)]).map(q=>[q[0]+6,q[1]+6]));c.fill();c.restore();
    texPlane(c,cam,cardTex(),O,U,V,4,3);
    const l0=cam.P(-4,-.2,49),l1=cam.P(8,-.2,52),lw=.5*l0[3];c.save();c.strokeStyle='rgba(250,250,252,.95)';c.lineCap='round';c.lineWidth=lw;c.beginPath();c.moveTo(l0[0],l0[1]);c.lineTo(l1[0],l1[1]);c.stroke();
    c.fillStyle='rgba(250,250,252,.6)';for(let i=0;i<24;i++){const k=H1(i*3.3),p=[lp(l0[0],l1[0],k)+(H1(i*5.1)-.5)*lw*2.4,lp(l0[1],l1[1],k)+(H1(i*7.3)-.5)*lw*1.2];c.beginPath();c.arc(p[0],p[1],.6+H1(i)*1.4,0,TAU);c.fill();}c.restore();
    const r0=cam.P(20,-.8,56),r1=cam.P(28,-.8,53),rr=.85*r0[3];c.save();c.lineCap='round';c.strokeStyle='#9fae95';c.lineWidth=rr*2;c.beginPath();c.moveTo(r0[0],r0[1]);c.lineTo(r1[0],r1[1]);c.stroke();
    c.strokeStyle='#c9cfbf';c.lineWidth=rr*1.1;c.beginPath();c.moveTo(r0[0],r0[1]-rr*.4);c.lineTo(r1[0],r1[1]-rr*.4);c.stroke();c.fillStyle='#3d5a3a';c.beginPath();c.ellipse(r0[0],r0[1],rr*.55,rr,Math.atan2(r1[1]-r0[1],r1[0]-r0[0]),0,TAU);c.fill();c.restore();}
  c.save();reset(c);c.globalCompositeOperation='multiply';c.fillStyle=RG(c,560,1460,200,1100,[[0,'rgb(255,248,240)'],[.6,'rgb(150,135,125)'],[1,'rgb(40,32,30)']]);c.fillRect(0,1440,WW,HH-1440);c.restore();
  punch(c,1.1,1.08);fin10(c,t,{warm:'#ff9a6a',cool:'#2a1b3b',ga:.14,vig:.62,bloom:.26});
};
