"use strict";
/* «Духless» v16 — Супер-ТЗ (07.12), вторая часть: вещи и оставшиеся люди. Грузится после d16/fix.
   Люди в рост — только риг Макса (PP16), силуэты — заливка рига с контровым светом. */

/* ---------- мешки: разные по цвету, размеру, наклону и форме (не одинаковые шары) ---------- */
K16.bagCols=['#0d0e10','#1c2a20','#1d2638','#2c2f35','#141618','#3a2a1e','#22252b'];
{const bag0=K16.bag;K16.bag=(g,x,y,s,col,seed,lit=0)=>{const r=rng(seed*7+3),a=(r()-.5)*.7,sx=.82+.4*r();g.save();g.translate(x,y);g.rotate(a);g.scale(sx,1/Math.sqrt(sx));g.translate(-x,-y);bag0(g,x,y,s,col,seed,lit);g.restore();};}

/* ---------- К10 · на столе шефа вместо ночного плана — глянцевый проспект «Рая» днём ---------- */
window.raiPlanTex=function(){if(FX16.broch)return FX16.broch;const b=mk(W,H),bx=b.getContext('2d');RAI6.scene(bx,1.5,3.2,{tags:0,birds:0});
  const cv=mk(1600,1000),x=cv.getContext('2d');x.drawImage(b,0,430,1080,675,0,0,1600,1000);
  x.fillStyle='#faf8f2';x.fillRect(0,770,1600,230);x.fillStyle='#c9a227';x.fillRect(0,770,1600,10);
  txt(x,'РАЙ МИЛЛИОНЕРОВ',800,870,{font:'900 112px Mont',fill:'#1d2430'});txt(x,'коттеджный посёлок · ипотека банка «Мегаполис»',800,950,{font:'600 42px Man',fill:'#6b7380'});
  x.fillStyle=lg(x,0,0,1600,1000,[[0,'rgba(255,255,255,.22)'],[.35,'rgba(255,255,255,0)'],[.8,'rgba(255,255,255,0)'],[1,'rgba(255,255,255,.12)']]);x.fillRect(0,0,1600,1000);
  x.fillStyle='rgba(30,20,10,.28)';x.fillRect(0,0,1600,1000);FX16.broch=cv;return cv;};

/* ---------- К11 · календарь целиком: 1–30 апреля 2012, 1–19 зачёркнуты, «30» обводится — «ПЕНСИЯ!» ---------- */
DV.sc[11]=(c,u,S,tp)=>{K16.blur(c,g=>DV.ch1(g,'boss',6.6+u*.5),14,.6);c.fillStyle='rgba(6,8,10,.35)';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,180,520,0,180,520,520,[[0,'rgba(120,230,170,.22)'],[.4,'rgba(255,200,120,.12)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const P=K16.cal(),k=c1io(c1cl(u/1.6)),z=lp(1.1,1.4,k);c.save();c.translate(540,900);c.scale(z,z);c.translate(-lp(380,335,k),-lp(410,520,k));
  c.fillStyle='rgba(0,0,0,.45)';c.fillRect(18,30,760,820);c.drawImage(P,0,0);for(let i=0;i<14;i++){c.strokeStyle='#8d939b';c.lineWidth=5;c.beginPath();c.ellipse(40+i*52,0,12,20,0,Math.PI*.9,Math.PI*2.1);c.stroke();}
  const ck=c1cl((u-.15)/.5),fl=.8+.2*Math.sin(u*14),xx=60,yy=750;c.strokeStyle=`rgba(208,38,42,${fl})`;c.lineWidth=7;c.lineCap='round';c.beginPath();c.ellipse(xx,yy,46,40,0,-1.4,-1.4+TAU*ck);c.stroke();
  const pa=c1cl((u-.4)/.3);if(pa>0){c.save();c.translate(xx+190,yy-8);c.rotate(-.06);txt(c,'ПЕНСИЯ!',0,0,{font:'700 64px Cav',fill:'#c62026',a:pa});c.strokeStyle=`rgba(198,32,38,${pa})`;c.lineWidth=5;c.beginPath();c.moveTo(-120,-6);c.lineTo(-66,-10);c.stroke();c.restore();}
  c.restore();};
/* К46 · тот же календарь целиком, «ПЕНСИЯ!» перечёркнута маркером (после «продлён до 2017») */
{const s46=DV.sc[46];DV.sc[46]=(c,u,S,tp)=>{if(u<.8)return s46(c,u,S,tp);c.fillStyle='#0d0f14';c.fillRect(0,0,W,H);
  const P=K16.cal(),k=c1cl((u-.8)/1),z=1.35;c.save();c.translate(540,880);c.scale(z,z);c.translate(-360,-520);c.drawImage(P,0,0);
  const xx=60,yy=750;c.strokeStyle='rgba(208,38,42,.85)';c.lineWidth=7;c.beginPath();c.ellipse(xx,yy,46,40,0,0,TAU);c.stroke();
  c.save();c.translate(xx+190,yy-8);c.rotate(-.06);txt(c,'ПЕНСИЯ!',0,0,{font:'700 64px Cav',fill:'#c62026'});c.restore();
  const mk2=c1cl(k/.6);c.strokeStyle='#111';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(xx+70,yy+10);c.lineTo(xx+70+300*mk2,yy-30*mk2);c.stroke();c.restore();
  c.fillStyle='rgba(20,40,90,.25)';c.fillRect(0,0,W,H);};}

/* ---------- К16–К17 · клуб: маленькой кассы «0,00» в центре больше нет; рубильник — без белой вспышки ---------- */
{const t0=till16;window.till16=function(){if(FX16.noTill)return;return t0.apply(this,arguments);};}
DV.sc[16]=(c,u,S,tp)=>{FX16.noTill=1;try{c.save();D13.shot(c,'full',Math.min(u,.94),1.34,tp);c.restore();}finally{FX16.noTill=0;}c.setTransform(1,0,0,1,0,0);};
DV.sc[17]=(c,u,S,tp)=>{FX16.noTill=1;try{c.save();D13.shot(c,'full',u<.12?.94:Math.min(1.33,1.08+(u-.12)*.6),1.34,tp);c.restore();}finally{FX16.noTill=0;}c.setTransform(1,0,0,1,0,0);
  if(u>=.12&&u<.2){c.fillStyle='rgba(0,0,0,.92)';c.fillRect(0,0,W,H);}
  if(u>.25){const k=c1out(c1cl((u-.25)/.2));c.save();c.translate(780,560);c.rotate(.05);c.globalAlpha=k;c.fillStyle='rgba(0,0,0,.35)';c.fillRect(-160,-56,340,140);c.fillStyle='#b99b72';c.fillRect(-170,-70,340,140);c.strokeStyle='rgba(60,40,20,.5)';c.lineWidth=3;c.strokeRect(-170,-70,340,140);
    txt(c,'ДО ОТКРЫТИЯ',0,-22,{font:'700 46px Cav',fill:'#1d1d22'});txt(c,'30 ДНЕЙ',0,34,{font:'700 60px Cav',fill:'#b3121b'});c.restore();}};
{const s49=DV.sc[49];DV.sc[49]=null;FX16.s49bg=(c,tp)=>{FX16.noTill=1;try{c.save();D13.shot(c,'full',1.33,1.34,tp);c.restore();}finally{FX16.noTill=0;}c.setTransform(1,0,0,1,0,0);};}

/* ---------- К23 · бар: чёрная карта «•••• 4471» крупно касается терминала, чек ползёт; тёплое боке бутылок ---------- */
FX16.card=(c,x,y,s,a)=>{c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);const w=640,h=404;
  c.fillStyle='rgba(0,0,0,.45)';rr(c,-w/2+14,-h/2+22,w,h,30);c.fill();
  c.fillStyle=lg(c,-w/2,-h/2,w/2,h/2,[[0,'#24262c'],[.5,'#0d0e11'],[1,'#1b1c21']]);rr(c,-w/2,-h/2,w,h,30);c.fill();
  c.strokeStyle='rgba(255,255,255,.14)';c.lineWidth=3;rr(c,-w/2,-h/2,w,h,30);c.stroke();
  c.fillStyle=lg(c,-w/2+60,-40,-w/2+150,30,[[0,'#e9cf86'],[.5,'#b38d3c'],[1,'#e2c278']]);rr(c,-w/2+60,-50,96,74,12);c.fill();c.strokeStyle='rgba(90,60,20,.5)';c.lineWidth=2;for(const yy of[-26,0])c.beginPath(),c.moveTo(-w/2+60,yy),c.lineTo(-w/2+156,yy),c.stroke();
  c.strokeStyle='rgba(220,224,230,.75)';c.lineWidth=5;for(let i=0;i<3;i++){c.beginPath();c.arc(-w/2+200,-12,16+i*14,-.7,.7);c.stroke();}
  txt(c,'•••• •••• •••• 4471',0,90,{font:'700 44px JBM',fill:'#d9dde3'});txt(c,'MEGAPOLIS',-w/2+50,-h/2+58,{font:'900 34px Mont',fill:'#c9a227',align:'left',ls:3});
  txt(c,'WORLD ELITE',w/2-40,h/2-46,{font:'800 24px Man',fill:'rgba(220,224,230,.7)',align:'right',ls:2});
  c.fillStyle=lg(c,-w/2,-h/2,w/2,-h/2+120,[[0,'rgba(255,255,255,.16)'],[1,'rgba(255,255,255,0)']]);rr(c,-w/2,-h/2,w,h*.4,30);c.fill();c.restore();};
DV.sc[23]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#1c1008'],[.6,'#0e0805'],[1,'#060403']]);c.fillRect(0,0,W,H);
  // боке бутылок за стойкой — тёплое, без неона
  c.save();c.globalCompositeOperation='screen';const r=rng(23);for(let i=0;i<34;i++){const x=r()*W+Math.sin(tp*.4+i)*8,y=120+r()*900,rad=26+70*r(),a=.08+.16*r(),cl=r()<.25?'255,236,190':r()<.5?'255,170,80':'230,140,60';
    c.fillStyle=rg(c,x,y,0,x,y,rad,[[0,`rgba(${cl},${a})`],[.75,`rgba(${cl},${a*.8})`],[1,`rgba(${cl},0)`]]);c.beginPath();c.arc(x,y,rad,0,TAU);c.fill();}c.restore();
  // стойка: лак, отражения
  c.fillStyle=lg(c,0,1180,0,H,[[0,'#2a1810'],[.05,'#3a2216'],[1,'#120a06']]);c.fillRect(0,1180,W,H-1180);c.fillStyle='rgba(255,200,140,.18)';c.fillRect(0,1180,W,4);
  // терминал
  const tx=560,ty=1180;c.fillStyle='rgba(0,0,0,.55)';c.beginPath();c.ellipse(tx,ty+8,250,40,0,0,TAU);c.fill();
  c.fillStyle=lg(c,tx-190,0,tx+190,0,[[0,'#1a1c20'],[.5,'#2d3036'],[1,'#17181c']]);rr(c,tx-190,ty-640,380,640,46);c.fill();c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=3;rr(c,tx-190,ty-640,380,640,46);c.stroke();
  const paid=u>.62,sw=paid?1:0;c.fillStyle=paid?'#0f2a19':'#0f1a26';rr(c,tx-150,ty-600,300,240,18);c.fill();
  if(!paid){txt(c,'Приложите',tx,ty-520,{font:'700 34px Man',fill:'#cfe3ff'});txt(c,'карту',tx,ty-476,{font:'700 34px Man',fill:'#cfe3ff'});c.strokeStyle='rgba(200,225,255,.8)';c.lineWidth=4;for(let i=0;i<3;i++){c.beginPath();c.arc(tx-20,ty-410,10+i*12,-.8,.8);c.stroke();}}
  else{const pk=c1out(c1cl((u-.62)/.2));c.fillStyle=`rgba(80,220,130,${pk})`;c.beginPath();c.arc(tx,ty-520,40*pk,0,TAU);c.fill();c.strokeStyle='#0f2a19';c.lineWidth=9;c.beginPath();c.moveTo(tx-18,ty-522);c.lineTo(tx-4,ty-506);c.lineTo(tx+22,ty-538);c.stroke();
    txt(c,'ОДОБРЕНО',tx,ty-430,{font:'800 40px Man',fill:'#8ff0b0',a:pk});txt(c,'84 600 ₽',tx,ty-386,{font:'700 30px JBM',fill:'#d8ffe6',a:pk});}
  for(let rr2=0;rr2<4;rr2++)for(let k=0;k<3;k++){c.fillStyle='#3d4047';rr(c,tx-132+k*92,ty-330+rr2*76,80,58,10);c.fill();txt(c,['1','2','3','4','5','6','7','8','9','*','0','#'][rr2*3+k],tx-92+k*92,ty-300+rr2*76,{font:'700 30px Man',fill:'#c8ccd3'});}
  // чек ползёт из щели сверху
  const rk=c1cl((u-.7)/1.1);if(rk>0){const L=rk*420;c.save();c.beginPath();c.rect(tx-150,ty-640-L-10,300,L+12);c.clip();c.fillStyle='#f3f0e8';c.fillRect(tx-120,ty-640-L,240,L+6);c.fillStyle='rgba(40,40,50,.45)';
    for(let i=0;i<9;i++){const yy=ty-640-L+40+i*44;if(yy>ty-650)break;c.fillRect(tx-96,yy,120+(i*37%80),8);c.fillRect(tx+50,yy,46,8);}c.restore();c.fillStyle='#0b0c0e';c.fillRect(tx-140,ty-648,280,10);}
  // карта: из-за кадра — касание — назад; волна контакта
  const k1=c1io(c1cl(u/.55)),back=c1io(c1cl((u-.8)/.6)),bump=u>.55&&u<.75?Math.sin((u-.55)/.2*Math.PI)*.04:0;
  const cx=lp(lp(1180,640,k1),290,back),cy=lp(lp(1700,700,k1),1250,back),s=lp(lp(1.35,.8,k1),.64,back)-bump,ang=lp(lp(.5,-.12,k1),-.32,back);
  if(u>.5&&u<1.0){const wk=(u-.5)/.5;c.save();c.globalCompositeOperation='screen';for(let i=0;i<3;i++){const rr3=60+wk*260+i*60;c.strokeStyle=`rgba(160,220,255,${.35*(1-wk)})`;c.lineWidth=6;c.beginPath();c.arc(tx,ty-480,rr3,0,TAU);c.stroke();}c.restore();}
  FX16.card(c,cx,cy,s,ang);
  // мягкий свет лампы сверху
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,620,300,0,620,300,1100,[[0,'rgba(255,214,160,.16)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  if(u>1.3)c3lids(c,1-c1io(c1cl((u-1.3)/.45)));};

/* ---------- К24 · Юля ночью под фонарём, трясёт баллончик; капля краски падает ---------- */
FX16.can=(g,R,Q)=>{const p=Q.pix(R.AN.hand.W);g.save();g.translate(p[0],p[1]);g.rotate(-.12);g.fillStyle=lg(g,-18,0,18,0,[[0,'#5c6068'],[.45,'#c9ced6'],[1,'#4a4e55']]);g.fillRect(-18,-64,36,96);g.fillStyle='#c4141c';g.fillRect(-18,-64,36,18);g.fillStyle='#d8dbe0';g.fillRect(-6,-78,12,14);g.restore();};
DV.sc[24]=(c,u,S,tp)=>{c.save();K16.push(c,u/2.6,1,1.06,560,1300);K16.street(c,tp,{lx:330});
  const hx=560,hy=1600,h=1000;c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.ellipse(hx,hy+6,180,28,0,0,TAU);c.fill();
  const shk=u>.6&&u<1.6?Math.sin(tp*34):0,P=PP16.stand('yulia',tp,{look:lp(-6,4,FX16.ease(u,1.5,.4)),an:{a1:36+4*shk,e:96+14*shk},af:{a1:-6,e:18}});
  const R=PP16.fig(c,'yulia',P,{x:hx,y:hy,h,flip:1,tint:['#120e1a',.55],rim:'#ffd9a0',rimU:[-.8,-1],rimW:9,prop:FX16.can,t:tp,blink:Math.max(0,1-Math.abs(u-2.1)/.08)});
  const n=R.scr.hn,dk=c1cl((u-1.65)/.45);if(dk>0&&dk<1){c.fillStyle='#d1161e';c.beginPath();c.ellipse(n[0]+6,lp(n[1]+40,hy,dk*dk),7,11,0,0,TAU);c.fill();}
  if(u>2.1){c.fillStyle='#b0121a';c.beginPath();c.ellipse(n[0]+6,hy,lp(4,18,c1cl((u-2.1)/.2)),5,0,0,TAU);c.fill();}
  K16.snow(c,tp,110,9,.75,70);c.restore();};

/* ---------- К26 · шуба: плечи по-человечески, клякса краски — живая, рваная, с бликами и неровными потёками ---------- */
DV.sc[26]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#2a1a10'],[1,'#120b07']]);c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';const r0=rng(4);for(let i=0;i<22;i++){c.fillStyle=`rgba(255,${180+60*r0()|0},120,${.1+.12*r0()})`;c.beginPath();c.arc(r0()*W,r0()*900+100,30+70*r0(),0,TAU);c.fill();}c.restore();
  const hit=u>.5,jump=u>1.85?-22*Math.sin(c1cl((u-1.85)/.3)*Math.PI):0;c.save();K16.push(c,u/2.4,1,1.05,560,1000);c.translate(0,jump);
  // шея, ухо с серьгой, светлый пучок — спиной к нам
  c.fillStyle='#e2b99a';c.beginPath();c.moveTo(352,520);c.bezierCurveTo(350,640,340,720,318,790);c.lineTo(498,790);c.bezierCurveTo(478,720,470,640,470,520);c.closePath();c.fill();
  c.fillStyle='rgba(120,70,50,.22)';c.fillRect(318,690,180,100);
  c.fillStyle='#d9b26a';c.beginPath();c.ellipse(410,410,150,165,.08,0,TAU);c.fill();c.beginPath();c.ellipse(430,232,92,82,0,0,TAU);c.fill();c.strokeStyle='rgba(150,110,50,.55)';c.lineWidth=5;for(let i=0;i<7;i++){c.beginPath();c.arc(410,410,60+i*12,-2.6,-1.2);c.stroke();}
  c.fillStyle='#e0b394';c.beginPath();c.ellipse(522,540,24,38,.2,0,TAU);c.fill();c.fillStyle='#e8c14e';c.beginPath();c.arc(528,598,13,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(524,594,4,0,TAU);c.fill();
  // шуба: покатые плечи, воротник, ворс
  const coat=new Path2D();coat.moveTo(-80,1920);coat.lineTo(-80,1180);coat.bezierCurveTo(-40,980,90,880,250,820);coat.bezierCurveTo(330,790,370,760,410,770);coat.bezierCurveTo(470,780,560,790,660,820);
  coat.bezierCurveTo(880,880,1060,980,1160,1180);coat.lineTo(1160,1920);coat.closePath();
  c.fillStyle='#ece9e3';c.fill(coat);c.save();c.clip(coat);const r=rng(8);for(let i=0;i<1200;i++){const x=-60+r()*1220,y=760+r()*1160,L=40+r()*70,a=1.25+r()*.6;c.strokeStyle=r()<.55?'rgba(255,255,255,.6)':'rgba(165,160,152,.4)';c.lineWidth=2+r()*3;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+L*.25,y+L*.5,x+Math.cos(a)*L*.4,y+L);c.stroke();}
  c.fillStyle=rg(c,410,800,0,410,800,260,[[0,'rgba(120,100,80,.25)'],[1,'rgba(120,100,80,0)']]);c.fillRect(0,600,W,500);c.fillStyle='rgba(90,80,70,.18)';c.fillRect(0,1500,W,420);
  // краска: рваная клякса (шум по краю), брызги разного размера, потёки разной длины, мокрые блики
  if(hit){const k=c1out(c1cl((u-.5)/.35)),R=rng(41),cx=650,cy=1010,N=90,pts=[];for(let i=0;i<N;i++){const a=i/N*TAU,n1=Math.sin(a*3+1.3)*.18+Math.sin(a*7+.4)*.1+Math.sin(a*13+2.1)*.06,fing=R()<.12?.35*R():0;pts.push([a,(200*(1+n1+fing))*k]);}
    c.fillStyle='#c00d17';c.beginPath();pts.forEach(([a,rr4],i)=>{const x=cx+Math.cos(a)*rr4*1.3,y=cy+Math.sin(a)*rr4*.85;i?c.lineTo(x,y):c.moveTo(x,y);});c.closePath();c.fill();
    for(let i=0;i<26;i++){const a=R()*TAU,d=(240+300*R())*k,sz=3+14*R()*R();c.beginPath();c.ellipse(cx+Math.cos(a)*d*1.25,cy+Math.sin(a)*d*.8,sz*(1+R()),sz,a,0,TAU);c.fill();}
    const dk=c1cl((u-.85)/1.3);for(let i=0;i<7;i++){const x=cx-170+i*58+R()*40,y0=cy+60+R()*90,L=dk*(80+300*R()*R()),wd=6+10*R();c.strokeStyle='#b00b14';c.lineWidth=wd;c.lineCap='round';c.beginPath();c.moveTo(x,y0);c.bezierCurveTo(x+8*R(),y0+L*.35,x-6*R(),y0+L*.7,x+3,y0+L);c.stroke();c.fillStyle='#b00b14';c.beginPath();c.ellipse(x+3,y0+L,wd*.75,wd*.95,0,0,TAU);c.fill();}
    c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(cx-70,cy-60,46,12,-.35,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.3)';c.beginPath();c.ellipse(cx+90,cy+30,22,7,-.5,0,TAU);c.fill();c.beginPath();c.ellipse(cx-160,cy+40,14,5,-.3,0,TAU);c.fill();}
  c.restore();c.restore();
  // летящая волна краски до удара
  if(u>.25&&u<.62){const k=c1cl((u-.25)/.3);c.save();c.fillStyle='#c00d17';c.beginPath();c.ellipse(lp(1300,700,k),lp(1300,1020,k),lp(60,210,k),lp(40,120,k),-.4,0,TAU);c.fill();c.restore();}};

/* ---------- К27 · бар «Квартал 44»: Юля (риг) по грудь в профиль, розовая кромка неона; кивает, бросает слова ---------- */
DV.sc[27]=(c,u,S,tp)=>{c.save();K16.push(c,u/2,1,1.05,700,900);K16.bar44(c,tp);c.restore();
  const nd=u>1.0?Math.sin((u-1.0)*9)*3:0,look=lp(-8,6,FX16.ease(u,.5,.4))+nd;
  const P=PP16.stand('yulia',tp,{look,an:{a1:lp(4,30,FX16.ease(u,.9,.35)),e:lp(12,100,FX16.ease(u,.9,.35))}});
  FX16.bust(c,'yulia',P,620,780,500,{flip:1,tint:['#1a0d18',.35],rim:'#ff7ac0',rimU:[.8,-.6],rimW:10,t:tp,blink:Math.max(0,1-Math.abs(u-.4)/.08)});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,1000,500,0,1000,500,700,[[0,'rgba(255,90,170,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};

/* ---------- К45 · шеф у окна (риг): стоит спиной к городу, оборачивается; приказ летит к тебе ---------- */
{const s45=DV.sc[45];DV.sc[45]=(c,u,S,tp)=>{K16.office(c,tp);const tn=c1cl((u-.05)/.3);
  c.fillStyle=lg(c,0,1420,0,H,[[0,'#24180f'],[1,'#120c07']]);c.fillRect(0,1420,W,500);c.fillStyle='rgba(120,160,230,.12)';c.fillRect(0,1420,W,6);
  const P=PP16.stand('boss',tp,{look:lp(-10,4,tn),an:{a1:lp(6,26,c1cl((u-.3)/.3)),e:lp(14,70,c1cl((u-.3)/.3))}});
  c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(520,1506,200,30,0,0,TAU);c.fill();
  PP16.fig(c,'boss',P,{x:520,y:1500,h:1120,sil:'#05060a',rim:'#7fa7ff',rimU:[.2,-1],rimW:9,t:tp});
  const pk=c1cl((u-.45)/.5),px=lp(600,520,pk),py=lp(1060,1640,c1out(pk)),ps=lp(.45,1.25,pk);if(u>.45){c.save();c.translate(px,py);c.rotate(lp(-.4,.05,pk));c.scale(ps,ps*lp(.3,.62,pk));c.fillStyle='#f2f0ea';c.fillRect(-210,-150,420,300);
    txt(c,'ПРИКАЗ',0,-90,{font:'900 44px Mont',fill:'#1d2430'});txt(c,'об увольнении',0,-44,{font:'700 26px Man',fill:'#3a4454'});for(let i=0;i<5;i++){c.fillStyle='rgba(40,50,70,.25)';c.fillRect(-170,0+i*26,340-(i%2)*80,8);}c.restore();}};}

/* ---------- К49 · толпа вкладчиков (риг): тёмные силуэты в тёплом контровом, один трясёт кулаком, горят телефоны ---------- */
DV.sc[49]=(c,u,S,tp)=>{FX16.s49bg(c,tp);c.fillStyle='rgba(0,0,0,.38)';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,1000,0,540,1000,760,[[0,'rgba(255,230,180,.55)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const k=c1cl(u/2),who=['vadim','boss','max','vadim','max','boss','max','vadim','boss','max'],r=rng(49);
  const L=who.map((w,i)=>{const back=i%2===0,x=90+i*100+(r()-.5)*30,h=(back?560:680)+r()*60,y=(back?1300:1400)+r()*20+(i<3?lp(0,60,k):0),fl=x<540?1:0;return{w,i,x,y,h,fl,ph:r()*3};}).sort((a,b)=>a.y-b.y);
  for(const p of L){const fist=p.i===5&&u>.7,phone=p.i%3===1&&!fist,sh=fist?Math.sin(tp*14):0;
    const P=PP16.stand(p.w,tp,{ph:p.ph,look:(p.fl?6:-6),an:fist?{a1:158+6*sh,e:28+10*sh}:phone?{a1:22,e:118}:{a1:6,e:14}});
    c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.ellipse(p.x,p.y+4,p.h*.17,p.h*.025,0,0,TAU);c.fill();
    const R=PP16.fig(c,p.w,P,{x:p.x,y:p.y,h:p.h,flip:p.fl,sil:'#07070b',rim:'#ffe2b0',rimU:[p.fl?.6:-.6,-1],rimW:6,t:tp});
    if(phone&&u>.5){const q=R.scr.hn;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,q[0],q[1]-20,0,q[0],q[1]-20,110,[[0,'rgba(150,200,255,.5)'],[1,'rgba(0,0,0,0)']]);c.fillRect(q[0]-120,q[1]-140,240,240);c.restore();c.fillStyle='rgba(190,220,255,.95)';rr(c,q[0]-10,q[1]-44,20,34,4);c.fill();}}};

/* ---------- К60–К61 · Юля уходит под дождём сквозь мигалки (риг, кромка синяя / красная), в К61 растворяется ---------- */
FX16.yWalk=(c,tp,x,y,h,o={})=>{const ch=PP16.ch('yulia'),S=h/ch.top_y,ph=(o.dist||0)/(2*PP16.stride('yulia')*S),bl=Math.sin(tp*TAU*1.6)>0;
  c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(x,y+4,h*.16,h*.022,0,0,TAU);c.fill();
  PP16.fig(c,'yulia',PP16.walk('yulia',ph,{arm:16}),{x,y,h,sil:'#06070c',rim:bl?'#6f95ff':'#ff6f7d',rimU:[bl?-.8:.8,-.6],rimW:Math.max(3,h*.009),alpha:o.alpha,t:tp});
  // отражение на мокром асфальте
  c.save();c.globalAlpha=.16*(o.alpha??1);c.translate(0,2*y);c.scale(1,-1);PP16.fig(c,'yulia',PP16.walk('yulia',ph,{arm:16}),{x,y,h,sil:bl?'#2a3c8a':'#8a2a36',t:tp});c.restore();};
FX16.police=(c,tp)=>{K16.street(c,tp,{lx:300});const bl=Math.sin(tp*TAU*1.6)>0;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,bl?200:880,1500,0,bl?200:880,1500,900,[[0,bl?'rgba(40,90,255,.6)':'rgba(255,40,60,.45)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};
DV.sc[60]=(c,u,S,tp)=>{FX16.police(c,tp);const v=150,d=u*v;FX16.yWalk(c,tp,lp(720,720-1.8*v,c1cl(u/1.8)),1480,lp(980,900,c1cl(u/1.8)),{dist:d});K16.rain(c,tp,140,6,.4);};
DV.sc[61]=(c,u,S,tp)=>{FX16.police(c,tp);const d=1.8*150+u*110,a=1-c1cl((u-.2)/.6);if(a>0)FX16.yWalk(c,tp,lp(450,360,c1cl(u/.9)),1330,lp(640,600,c1cl(u/.9)),{dist:d,alpha:a});K16.rain(c,tp,160,7,.42);};

/* ---------- К62 · бак: без «пузырей» на весь кадр — мелкие капли на объективе ---------- */
DV.sc[62]=(c,u,S,tp)=>{const sh=u>.3&&u<.5?12*Math.sin(tp*70):0;c.save();c.translate(sh,0);DV.f10(c,F10dump,tp,c1cl(u/1.6));c.restore();K16.rain(c,tp,150,8,.45);
  const r=rng(62);c.save();for(let i=0;i<14;i++){const x=r()*W,y=r()*H*.9,rad=6+16*r()*r();if(u<.2+r()*.6)continue;c.fillStyle='rgba(210,225,240,.10)';c.beginPath();c.arc(x,y,rad,0,TAU);c.fill();c.strokeStyle='rgba(20,24,30,.35)';c.lineWidth=2;c.beginPath();c.arc(x,y+1,rad,.3,Math.PI-.3);c.stroke();
    c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(x-rad*.35,y-rad*.35,Math.max(1.2,rad*.22),0,TAU);c.fill();}c.restore();};

/* ---------- К65 · вставка «все погасли»: пустая сцена, три мёртвых прожектора, следы на полу ---------- */
{const s65=DV.sc[65];DV.sc[65]=(c,u,S,tp)=>{if(!(u>1.4&&u<2.0))return s65(c,u,S,tp);c.fillStyle='#030304';c.fillRect(0,0,W,H);c.fillStyle=lg(c,0,1300,0,H,[[0,'#08080b'],[1,'#101015']]);c.fillRect(0,1300,W,620);
  const tx=lp(0,-30,(u-1.4)/.6);c.save();c.translate(tx,0);for(const[x,col]of[[190,'#ffcf8a'],[545,'#ff5aa8'],[900,'#d7e4f2']]){c.fillStyle='#16171c';rr(c,x-46,40,92,70,12);c.fill();c.fillStyle=rgba(col,.08);c.beginPath();c.ellipse(x,112,34,10,0,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.03)';c.beginPath();c.ellipse(x,1436,170,26,0,0,TAU);c.fill();}
  c.save();c.globalCompositeOperation='screen';const r=rng(65);for(let i=0;i<40;i++){const x=r()*W,y=200+r()*1100+Math.sin(tp*.6+i)*20;c.fillStyle=`rgba(220,220,235,${.04+.06*r()})`;c.beginPath();c.arc(x,y,1.5+2*r(),0,TAU);c.fill();}c.restore();c.restore();};}

/* ---------- К68–К69 · финал: низкий ракурс с мокрого асфальта; слева край заднего борта с мигалкой и паром; ты уходишь в рассветную улицу ---------- */
FX16.fin=mk(W,H);
DV.sc[68]=(c,u,S,tp)=>{const hz=1010;c.fillStyle=lg(c,0,0,0,hz,[[0,'#8fa1b4'],[.6,'#c9c6c2'],[1,'#f0cfa8']]);c.fillRect(0,0,W,hz);
  // дома по бокам в перспективе к рассвету
  for(const sd of[-1,1])for(let i=0;i<8;i++){const k=Math.pow(.72,i),x=540+sd*lp(46,620,k),w0=lp(26,560,k),top=lp(hz-160,-80,k);c.fillStyle=`rgb(${58+i*12},${64+i*12},${74+i*12})`;c.fillRect(sd<0?x-w0:x,top,w0,hz-top+4);
    c.fillStyle=`rgba(255,214,160,${.12+.05*Math.sin(i*3.1)})`;for(let j=0;j<4;j++)c.fillRect((sd<0?x-w0:x)+w0*(.2+.18*j),top+40+j*60,w0*.08,lp(10,40,k));}
  c.fillStyle=rg(c,540,hz,0,540,hz,520,[[0,'rgba(255,224,180,.85)'],[1,'rgba(255,224,180,0)']]);c.fillRect(0,hz-520,W,620);
  // мокрый асфальт: отражение неба и улицы, лужи
  c.fillStyle=lg(c,0,hz,0,H,[[0,'#8a8f96'],[.12,'#4c5157'],[1,'#15171a']]);c.fillRect(0,hz,W,H-hz);
  c.save();c.globalAlpha=.35;c.translate(0,2*hz);c.scale(1,-1);c.fillStyle=rg(c,540,hz,0,540,hz,420,[[0,'rgba(255,224,180,.9)'],[1,'rgba(255,224,180,0)']]);c.fillRect(0,hz-420,W,420);c.restore();
  c.strokeStyle='rgba(255,255,255,.06)';c.lineWidth=2;for(let i=1;i<12;i++){const y=hz+Math.pow(i/12,2)*(H-hz);c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}
  // ты: идёшь вглубь улицы и сворачиваешь за угол
  const wk=c1cl((u-.05)/2.1),h=lp(560,300,wk),x=lp(470,720,wk),y=lp(1180,hz+40,wk),ch=PP16.ch('max'),Sx=h/ch.top_y,ph=(tp*190)/(2*PP16.stride('max')*Sx);
  const g=FX16.fin.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);PP16.fig(g,'max',PP16.walk('max',ph,{arm:14}),{x,y,h,flip:1,sil:'#121418',rim:'#ffe6c8',rimU:[.9,-.5],rimW:5,t:tp,alpha:1-c1cl((wk-.86)/.14)});
  c.drawImage(FX16.fin,0,0);c.save();c.globalAlpha=.22;c.translate(0,2*y);c.scale(1,-1);c.drawImage(FX16.fin,0,0);c.restore();
  // слева — край заднего борта мусоровоза: мигалка, пар
  c.fillStyle=lg(c,-40,0,190,0,[[0,'#16301e'],[.85,'#2c5a38'],[1,'#3a6c46']]);c.fillRect(-40,0,230,H);c.fillStyle='rgba(0,0,0,.35)';for(let yy=120;yy<H;yy+=150)c.fillRect(-40,yy,230,10);
  c.fillStyle='#c44a1e';c.fillRect(-40,1640,230,60);c.fillStyle='#ff2a2a';c.fillRect(120,1200,44,80);
  const bl=Math.sin(tp*TAU*1.5)>0;c.fillStyle=bl?'#ff9a2a':'#7a4a20';c.beginPath();c.arc(130,420,36,0,TAU);c.fill();
  if(bl){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,130,420,0,130,420,420,[[0,'rgba(255,150,40,.6)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,700,900);c.fillStyle=rg(c,200,1700,0,200,1700,380,[[0,'rgba(255,150,40,.28)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,1350,800,570);c.restore();}
  c.save();c.globalCompositeOperation='screen';const r=rng(68);for(let i=0;i<9;i++){const q=((tp*.22+r())%1),x0=150+q*260+r()*80,y0=lp(1760,900,q),rad=lp(60,220,q);c.fillStyle=rg(c,x0,y0,0,x0,y0,rad,[[0,`rgba(235,235,240,${.16*(1-q)})`],[1,'rgba(235,235,240,0)']]);c.beginPath();c.arc(x0,y0,rad,0,TAU);c.fill();}c.restore();
  const ta=c1cl((u-.6)/.3);if(ta>0)txt(c,'МАКС АНДРЕЕВ',540,520,{font:'900 112px Mont',fill:'#ffffff',a:ta,sw:12,stroke:'rgba(20,22,26,.85)'});};

/* ---------- К50 · клуб без маленькой кассы; субтитры над телефоном, а не на его кнопках (К3–К5, К55, К66–К67) ---------- */
{const s50=DV.sc[50];DV.sc[50]=(c,u,S,tp)=>{FX16.noTill=1;try{s50(c,u,S,tp);}finally{FX16.noTill=0;}};}
Object.assign(DV.sy,{3:330,4:330,5:420,55:400,66:400,67:400});
