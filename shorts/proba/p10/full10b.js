"use strict";
/* «Духless» v10 — полный ролик, часть B: сцены второй половины (стройка, больница, вокзал, крах, финал). Монтаж — full10.js. */

/* ---------- стройка клуба: Миша мелко в зале, неон будущего клуба загорается и сыплется в «−600 000 $» ---------- */
const F10LM={d:[.55,-.8],rim:'#ffd6a8',ra:.95,rw:6,back:true,ka:.32,sa:.8,tint:['#2a1c14',.25]};
// tl: t0 — начало, tN — неон зажигается, tB — мигает и гаснет, tP — искры летят, tA — долетели (всё в секундах ролика)
function F10site(c,t,tl){const u=t-tl.t0,cu=1.75+(t-tl.tN+.2),cam=siteCam(cu),g=BUF[2];reset(g);siteEnv(g,cam,cu,t>tl.tP?lp(0,.45,cl((t-tl.tP)/.4)):0);
  const segs=neon(cam,cu),n=segs.length;
  const on=i=>{const s=tl.tN+i/n*.75;if(t<s)return 0;let k=cl((t-s)/.12);if(t>tl.tB){const f=(t-tl.tB)/.3;k*=f>1?0:(H1(Math.floor(t*40)+i*.3)>.45+f*.5?1:0)*(1-f*.6);}return k;};
  // Миша в зале: в профиль, ладонь «давай»
  const mp=cam.P(-120,0,430),ga=E.ioC(cl((u-.25)/.5)),fl=u>.8&&u<1.8?Math.max(0,Math.sin((u-.8)*TAU*1.6))*.6:0,mb=t>tl.tN?lp(0,5,cl((t-tl.tN)/.6)):0,ma=t>tl.tP?cl(1-(t-tl.tP)/.3):1;
  if(mp[2]>3&&ma>0){g.save();g.globalAlpha=ma;MAN.draw(g,mp[0],mp[1],180*mp[3],{who:'misha',view:'side',gest:'palm',ga,fl,L:F10LM,shadow:.55,refl:.12,blur:mb});g.restore();}
  if(t>tl.tN-.05&&t<tl.tB+.35)neonDraw(g,segs,cam,cu,on);
  reset(c);const bf=t<tl.tN-.3?5:lp(5,0,E.ioC(cl((t-tl.tN+.3)/.6)));c.save();if(bf>.3)c.filter=`blur(${bf.toFixed(1)}px)`;c.drawImage(g.canvas,0,0);c.restore();
  if(t>tl.tP){const segs0=neon(siteCam(1.75+(tl.tB-tl.tN+.15)),0),T=txtPts(),K=Math.min(760,T.pts.length),r=rng(5),src=[];
    for(let i=0;i<K;i++){const s=segs0[Math.floor(r()*segs0.length)],k=r();src.push([lp(s[0][0],s[1][0],k),lp(s[0][1],s[1][1],k),s[2]]);}
    const f=cl((t-tl.tP)/(tl.tA-tl.tP)),fa=t<tl.tA?1:cl(1-(t-tl.tA)/.35);
    if(fa>0){c.save();c.globalCompositeOperation='screen';c.lineCap='round';const P=(i,dd)=>{const p=T.pts[i],s=src[i];return [lp(s[0],p[0],dd)+Math.sin(i+dd*6)*40*(1-dd),lp(s[1],p[1],dd)-Math.sin(dd*Math.PI)*140*H1(i*.7)];};
      for(let i=0;i<K;i++){const d=E.ioC(cl(f*1.2-H1(i*1.3)*.2)),d0=E.ioC(cl(f*1.2-H1(i*1.3)*.2-.05)),a1=P(i,d),a0=P(i,d0);c.strokeStyle=d>.9?'#ff5a3c':src[i][2];c.globalAlpha=fa*(.55+.45*H1(i));c.lineWidth=3.2;c.beginPath();c.moveTo(a0[0],a0[1]);c.lineTo(a1[0],a1[1]);c.stroke();}c.restore();}
    if(t>tl.tA-.12)bigNumP(c,cl((t-tl.tA+.12)/.2),Math.max(0,1-(t-tl.tA)/.5));}
  finP(c,0,'#ffa860','#1e2c44',.18,.78);}

/* ---------- тот же зал после краха: без неона, в дверях толпа «владельцев» ---------- */
function F10crowd(c,t,u){const cam=C3([lp(0,30,u),-160,lp(900,1220,E.ioS(u))],[10,-150,2300],950),g=BUF[2];reset(g);siteEnv(g,cam,2.8,.25);
  const dq=fq(g,cam,[[-230,0,2290],[230,0,2290],[230,-310,2290],[-230,-310,2290]],'#dfe8f0');if(dq){g.save();g.globalCompositeOperation='screen';const m=[(dq[0][0]+dq[2][0])/2,(dq[0][1]+dq[2][1])/2];glowDot(g,m[0],m[1],520,'#cfe2ff',.55);g.restore();}
  pool(g,cam.P(0,0,2100)[0],cam.P(0,0,2100)[1],300,60,'#d8e6ff',.5);
  const L={d:[0,-1],rim:'#e8f2ff',ra:1,rw:5,back:true,ka:.05,sa:.95,tint:['#05070a',.6]},W_=['vadim','chief','max','misha','vadim','chief','max','vadim','chief','max'];
  for(let i=0;i<10;i++){const x=-200+i*44+10*Math.sin(t*.7+i),z=2230-(i%3)*60,p=cam.P(x,0,z);if(p[2]<=3)continue;MAN.draw(g,p[0],p[1],175*p[3]*(.94+.1*H1(i)),{who:W_[i],view:'back',L,shadow:.4,walk:i%3?undefined:(t*.4+i*.3)%1});}
  haze3(g,cam,1500,-200,.08,'#cfdcff',6,4,t);reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ff9a50','#1e2c44',.14,.8);}

/* ---------- ночной коридор больницы: Макс с сумкой идёт к реанимации; o.bag — низко у двери, сумка одна ---------- */
const F10LH={d:[0,-1],rim:'#d6f3ff',ra:.8,rw:5,back:true,ka:.4,sa:.78,tint:['#1c3a3a',.25]};
function F10hosp(c,t,u,o={}){const walkE=3.0,zM=760+170*Math.min(u,walkE)-(u>walkE-.5?85*E.inQ(cl((u-walkE+.5)/.5)):0);
  const bagV=!!o.bag,bu=o.bu||0,camZ=bagV?lp(1290,1130,E.outC(bu)):lp(330,1000,E.outC(cl(u/5.8))),camY=bagV?lp(-70,-110,E.outC(bu)):-150;
  const cam=bagV?C3([20,camY,camZ],[0,-40,1500],1100):C3([0,camY,camZ],[0,-140,camZ+1000],1060),camz=camZ,FOG=h3('#030707'),D=1300,LAMPS=[300,620,940,1260],fl=(H1(Math.floor(t*14))>.82)?.35:1;
  const lamp=z=>{let s=0;for(const zl of LAMPS){const d=(z-zl)/68;s+=(zl===940?fl:1)/(1+d*d*d*d);}return s;};
  const g=BUF[2];reset(g);g.fillStyle='#030606';g.fillRect(0,0,WW,HH);
  const low=z=>s3(surf(h3('#030a0a'),h3('#2f6a62'),.02+.5*lamp(z),z,camz,FOG,D)),up=z=>s3(surf(h3('#060909'),h3('#9fb7b2'),.02+.55*lamp(z),z,camz,FOG,D));
  corridor(g,cam,{z0:Math.max(60,camz+10),z1:1500,n:120,xl:-150,xr:150,h:290,ceil:z=>s3(surf(h3('#040606'),h3('#b9c9c5'),.02+.6*lamp(z),z,camz,FOG,D)),floor:z=>s3(surf(h3('#030606'),h3('#46625e'),.02+.45*lamp(z),z,camz,FOG,D)),wallL:up,wallR:up,end:s3(h3('#0d1615'))});
  for(const x of [-149,149])corridor(g,cam,{z0:Math.max(60,camz+10),z1:1500,n:90,xl:x,xr:x,h:110,[x<0?'wallL':'wallR']:low});
  grid3(g,cam,{plane:'floor',x0:-150,x1:150,z0:Math.max(60,camz+10),z1:1500,s:50,camz,D,col:'#000000',a:.35,w:1.4});
  for(const x of [-147,147])ln3(g,cam,[x,-112,Math.max(60,camz+10)],[x,-112,1500],'#3a2e22',6);
  for(const z of LAMPS){if(z<camz)continue;const k=z===940?fl:1;fq(g,cam,[[-45,-289,z-40],[45,-289,z-40],[45,-289,z+40],[-45,-289,z+40]],rgba('#e8fbff',.9*k));glow3(g,cam,[0,-285,z],230,'#cfefff',.5*k);refl3(g,cam,[0,-285,z],120,'#bfe6ff',.32*k,5);}
  for(let i=4;i>=0;i--)for(const sd of [-1,1]){const z0=260+i*250+(sd>0?110:0),z1=z0+100,x=sd*149,f=1-fogK(z0-camz,D);if(z1<camz)continue;
    fq(g,cam,[[x,0,z0],[x,0,z1],[x,-212,z1],[x,-212,z0]],s3(m3(h3('#2a2f2c'),FOG,1-f)));fq(g,cam,[[x,-140,z0+30],[x,-140,z1-30],[x,-190,z1-30],[x,-190,z0+30]],s3(m3(h3('#0b1418'),FOG,1-f)));}
  fq(g,cam,[[-110,0,1499],[110,0,1499],[110,-235,1499],[-110,-235,1499]],'#1b2523');
  for(const sd of [-1,1]){fq(g,cam,[[sd*6,0,1498],[sd*104,0,1498],[sd*104,-228,1498],[sd*6,-228,1498]],'#2c3634');
    const w=fq(g,cam,[[sd*30,-120,1497],[sd*84,-120,1497],[sd*84,-200,1497],[sd*30,-200,1497]],'#bfe9ea');if(w){g.save();PP(g,w);g.clip();g.fillStyle='rgba(120,200,210,.35)';g.fillRect(0,0,WW,HH);g.restore();}
    fq(g,cam,[[sd*14,-96,1497],[sd*30,-96,1497],[sd*30,-110,1497],[sd*14,-110,1497]],'#8a9894');}
  glow3(g,cam,[0,-160,1490],260,'#9fe6ee',.35);texPlane(g,cam,signTex(),[-80,-262,1496],[160,0,0],[0,30,0],6,2);glow3(g,cam,[0,-248,1490],180,'#ffffff',.25);
  const rp=.75+.25*Math.sin(t*TAU*.8);glow3(g,cam,[0,-280,1494],34,'#ff2a1a',1.2*rp);glow3(g,cam,[0,-280,1494],260,'#ff2a1a',.45*rp);refl3(g,cam,[0,-280,1494],140,'#ff2a1a',.35*rp,5);
  if(!bagV){const q=cam.P(16,0,zM),hgt=180*q[3],ph=u<walkE?(u*.95)%1:undefined,drop=cl((u-3.15)/.45),bow=E.ioS(cl((u-3.7)/.9));
    MAN.draw(g,q[0],q[1],hgt,{who:'max',view:'back',walk:ph,bag:1,drop,bow,L:F10LH,shadow:.55,refl:.2});}
  else{// сумка на полу в луче
    const b=cam.P(10,0,1440),s=b[3];pool(g,b[0],b[1],150*s,34*s,'#cfefff',.5);g.save();g.translate(b[0],b[1]);g.scale(s,s);g.fillStyle='rgba(0,0,0,.6)';g.beginPath();g.ellipse(0,2,64,10,0,0,TAU);g.fill();
      g.fillStyle=LG(g,0,-60,0,0,[[0,'#2a2e33'],[1,'#0b0c0e']]);RR(g,-58,-52,116,52,20);g.fill();g.strokeStyle='rgba(200,230,240,.5)';g.lineWidth=1.6;g.beginPath();g.moveTo(-48,-44);g.lineTo(48,-44);g.stroke();
      g.strokeStyle='#0b0c0e';g.lineWidth=6;g.beginPath();g.moveTo(-26,-50);g.quadraticCurveTo(0,-80,26,-50);g.stroke();g.fillStyle='rgba(255,60,40,.25)';g.fillRect(-58,-52,116,8);g.restore();}
  haze3(g,cam,900,-200,.08,'#bfe6ff',6,3,t);reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ffb07a','#0f3a44',.16,.82);}

/* ---------- светлый коридор больницы: Макс-клоун идёт со спины ---------- */
function F10clownWalk(c,t,u){const E3=[lp(-20,0,u),-158,lp(0,140,u)],T3=[-10,-150,1000];P11.hosp(c,t,{E:E3,T:T3});const cam=C3(E3,T3,1000),z=lp(330,560,u),p=cam.P(10,0,z);
  if(p[2]>3)MAN.draw(c,p[0],p[1],180*p[3],{who:'clown',view:'back',walk:(t*.95)%1,L:{d:[0,-1],rim:'#ffffff',ra:.8,rw:5,back:true,ka:.35,sa:.6,tint:['#5a7a7a',.12]},shadow:.45,refl:.15});
  finP(c,0,'#ffb07a','#3a5a60',.1,.6);}
// костюм на вешалке, крупно — нос: без медсестры
function F10costume(c,t,k,nose){const pa=window.personA;window.personA=undefined;try{P11.costume(c,t,{k,nose});}finally{window.personA=pa;}finP(c,0,'#ffb07a','#3a5a60',.1,.62);}

/* ---------- линолеум крупно: огромные ботинки клоуна, падает «100 $» ---------- */
let F10BILL=null;function F10billTex(){if(F10BILL)return F10BILL;const cv=mkc(620,264),x=cv.getContext('2d');x.fillStyle=LG(x,0,0,620,264,[[0,'#d9dccb'],[.5,'#c4cbb4'],[1,'#b9c0a8']]);x.fillRect(0,0,620,264);
  x.strokeStyle='#4a5a40';x.lineWidth=6;x.strokeRect(14,14,592,236);x.lineWidth=1.5;x.strokeRect(26,26,568,212);x.fillStyle='rgba(60,80,50,.18)';x.beginPath();x.ellipse(310,132,76,92,0,0,TAU);x.fill();
  x.strokeStyle='#4a5a40';x.lineWidth=2;x.beginPath();x.ellipse(310,132,76,92,0,0,TAU);x.stroke();x.fillStyle='#3a4a32';x.font='900 64px Mont';x.textAlign='center';x.fillText('100',90,90);x.fillText('100',530,230);
  x.font='700 18px Mont';x.fillText('THE UNITED STATES OF AMERICA',310,40);x.fillStyle='rgba(40,60,40,.5)';x.beginPath();x.arc(310,120,30,0,TAU);x.fill();x.fillRect(278,148,64,40);return F10BILL=cv;}
function F10floor(c,t,u){const cam=C3([0,-300,-230],[0,0,110],1150);c.fillStyle='#0c1212';c.fillRect(0,0,WW,HH);
  const lino=cache('f10lino',800,800,(x,w,h)=>{x.fillStyle='#9fb6ae';x.fillRect(0,0,w,h);for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.fillStyle=(i+j)%2?'#a9c0b6':'#93aaa2';x.fillRect(i*200,j*200,200,200);}
    for(let i=0;i<5000;i++){x.fillStyle=`rgba(${H1(i)>.5?255:20},${H1(i)>.5?255:30},${H1(i)>.5?255:30},${.08*H1(i*3)})`;x.fillRect(H1(i*1.7)*w,H1(i*2.9)*h,2,2);}x.strokeStyle='rgba(0,0,0,.18)';x.lineWidth=2;for(let i=0;i<=4;i++){x.beginPath();x.moveTo(i*200,0);x.lineTo(i*200,h);x.stroke();x.beginPath();x.moveTo(0,i*200);x.lineTo(w,i*200);x.stroke();}});
  for(const [ox,oz] of [[-1200,1700],[-400,1700],[400,1700],[-1200,900],[-400,900],[400,900],[-1200,100],[-400,100],[400,100]])texPlane(c,cam,lino,[ox,0,oz],[800,0,0],[0,0,-800],6,6);
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,560,1050,200,1300,[[0,'rgb(255,255,255)'],[1,'rgb(60,70,70)']]);c.fillRect(0,0,WW,HH);c.restore();
  // купюра: падает, кувыркаясь, ложится
  const land=1.25,fk=cl(u/land),y=lp(-200,1080,E.inQ(fk))+(u>land?Math.exp(-(u-land)*9)*Math.sin((u-land)*30)*-8:0),flip=u<land?Math.cos(u*7.5):1,rot=lp(-.9,.12,fk)+(u<land?.25*Math.sin(u*5):0),x=540+lp(160,-20,fk)+(u<land?60*Math.sin(u*4.2):0);
  const sd=lp(.05,.55,fk);c.save();c.globalAlpha=sd;c.filter=`blur(${lp(30,6,fk).toFixed(0)}px)`;c.fillStyle='#000';c.beginPath();c.ellipse(lp(600,540,fk),1110,230*lp(1.4,1,fk),40,0,0,TAU);c.fill();c.restore();
  c.save();c.translate(x,y);c.rotate(rot);c.scale(lp(1.15,1,fk),Math.max(.06,Math.abs(flip))*(u<land?1:.62));const B=F10billTex();c.drawImage(B,-B.width*.42,-B.height*.42,B.width*.84,B.height*.84);
  c.fillStyle=`rgba(0,0,0,${flip<0?.25:0})`;c.fillRect(-B.width*.42,-B.height*.42,B.width*.84,B.height*.84);c.restore();
  // ботинки клоуна снизу, огромные
  for(const sx of [-1,1]){c.save();c.translate(540+sx*250,1820);c.rotate(sx*.18);c.fillStyle='rgba(0,0,0,.45)';c.filter='blur(16px)';c.beginPath();c.ellipse(0,40,260,80,0,0,TAU);c.fill();c.filter='none';
    c.fillStyle=LG(c,0,-120,0,120,[[0,'#ff5040'],[.55,'#c81e16'],[1,'#5a0806']]);c.beginPath();c.ellipse(0,0,240,130,0,0,TAU);c.fill();c.fillStyle='rgba(255,220,200,.35)';c.beginPath();c.ellipse(-60,-60,120,30,-.2,0,TAU);c.fill();
    c.fillStyle='#f2c22a';c.fillRect(-60,40,120,200);c.restore();}
  dof(c,{px:10,top:.4,m0:.45,m1:.75,bot:.85});vignette(c,.7);}

/* ---------- клоун нагибается за купюрой, спереди размытые дети ---------- */
function F10bow(c,t,u){c.drawImage(bgBlur('f10bowbg',g=>P11.hosp(g,0,{E:[0,-150,40],T:[0,-150,1000]}),10),0,0);c.fillStyle='rgba(20,40,40,.22)';c.fillRect(0,0,WW,HH);
  const L={d:[.5,-.85],rim:'#ffffff',ra:.85,rw:5,back:true,ka:.3,sa:.6,tint:['#3a5a5a',.12]};
  MAN.draw(c,250,1500,470,{who:'clown',view:'side',L,shadow:.4,refl:.1});
  const bw=E.ioS(cl((u-.2)/.8));MAN.draw(c,720,1540,600,{who:'clown',view:'side',flip:true,bend:bw*.85,L,shadow:.5,refl:.12});
  c.save();c.translate(520,1556);c.rotate(.1);const B=F10billTex();c.drawImage(B,-62,-14,124,28);c.restore();
  for(const [x,h,b] of [[150,520,9],[420,470,11],[880,540,10]])MAN.draw(c,x,1960,h,{who:'lyosha',view:'back',L:{d:[0,-1],rim:'#cfe8ff',ra:.5,rw:4,back:true,ka:.05,sa:.95,tint:['#05080a',.75]},shadow:0,blur:b});
  finP(c,0,'#ffb07a','#3a5a60',.12,.7);}

/* ---------- раковина: вода смывает грим в слив; o.nose — красный нос на краю ---------- */
function F10sink(c,t,u,o={}){const z=o.nose?lp(1.55,1.7,u):lp(1,1.08,u),cx=o.nose?820:540,cy=o.nose?1180:1100;c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy);
  tilesW(c,-720,-450,2520,1700,90,'#e9eeec','#c9d2cf');c.fillStyle=LG(c,0,0,0,1250,[[0,'rgba(0,30,30,.0)'],[1,'rgba(0,30,30,.18)']]);c.fillRect(-720,-450,2520,1700);
  c.fillStyle=LG(c,0,1180,0,HH,[[0,'#f4f6f5'],[.1,'#d8dedc'],[1,'#7a8684']]);c.beginPath();c.ellipse(540,1250,500,170,0,0,TAU);c.fill();c.fillRect(-720,1250,2520,900);
  c.fillStyle=RG(c,540,1280,40,430,[[0,'#9aa6a4'],[.6,'#c9d2cf'],[1,'#eef2f1']]);c.beginPath();c.ellipse(540,1270,410,120,0,0,TAU);c.fill();
  // вихрь грима к сливу
  c.save();c.beginPath();c.ellipse(540,1270,400,114,0,0,TAU);c.clip();const sp=t*3.2;for(let i=0;i<46;i++){const a=i*.55+sp,r=(1-((i/46+t*.25)%1))*360,x=540+Math.cos(a)*r,y=1280+Math.sin(a)*r*.28;
    c.strokeStyle=i%3===0?'rgba(255,255,255,.75)':rgba(i%2?'#d8261c':'#e8402f',.55*(r/360));c.lineWidth=4+10*(r/360);c.beginPath();c.arc(540,1280,r,a,a+.7);c.stroke();}c.restore();
  c.fillStyle='#3a4442';c.beginPath();c.ellipse(540,1290,34,11,0,0,TAU);c.fill();
  // кран и струя
  c.fillStyle=LG(c,500,0,580,0,[[0,'#8a9492'],[.5,'#f4f8f8'],[1,'#7a8482']]);RR(c,505,980,70,170,20);c.fill();RR(c,480,960,120,40,14);c.fill();
  c.fillStyle='rgba(220,240,255,.55)';c.fillRect(530+Math.sin(t*40)*1.5,1150,20,140);c.fillStyle='rgba(255,255,255,.7)';c.fillRect(536,1150,5,140);
  if(o.nose){c.save();c.translate(830,1196);c.fillStyle='rgba(0,0,0,.35)';c.filter='blur(8px)';c.beginPath();c.ellipse(4,40,52,14,0,0,TAU);c.fill();c.filter='none';
    c.fillStyle=RG(c,-14,-16,6,58,[[0,'#ff8a7a'],[.35,'#e8261c'],[1,'#7a0806']]);c.beginPath();c.arc(0,0,50,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(-16,-20,12,7,-.5,0,TAU);c.fill();c.restore();}
  c.restore();c.save();reset(c);c.globalCompositeOperation='multiply';c.fillStyle=RG(c,540,900,300,1300,[[0,'rgb(255,255,255)'],[1,'rgb(90,110,110)']]);c.fillRect(0,0,WW,HH);c.restore();vignette(c,.6);}

/* ---------- больничный туалет: Лёша у окна в контровом свете; o.away — уходит в светлую дверь ---------- */
function F10lyosha(c,t,u,o={}){c.fillStyle='#0d1414';c.fillRect(0,0,WW,HH);const away=!!o.away;
  tilesW(c,0,0,WW,1500,96,'#9fb2b0','#7d908e');c.fillStyle='rgba(6,16,18,.55)';c.fillRect(0,0,WW,1500);
  const wx=away?380:300,ww=away?320:560,wy=away?700:430,wh=away?820:760,glow=away?1-.85*cl((u-1.9)/.9):1;
  c.fillStyle=`rgba(236,248,250,${.95*glow})`;c.fillRect(wx,wy,ww,wh);if(!away){c.fillStyle='rgba(200,225,230,.6)';c.fillRect(wx+ww/2-6,wy,12,wh);c.fillRect(wx,wy+wh/2-6,ww,12);}
  c.save();c.globalCompositeOperation='screen';glowDot(c,wx+ww/2,wy+wh/2,900,'#d8f4ff',.6*glow);beam(c,wx+ww/2,wy+wh*.3,Math.PI/2+.12,.5,1500,'#dff6ff',.22*glow);c.restore();
  c.fillStyle=LG(c,0,1500,0,HH,[[0,'#4a5a58'],[.1,'#253030'],[1,'#0a0f0f']]);c.fillRect(0,1500,WW,HH-1500);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,1500,0,HH,[[0,`rgba(220,245,255,${.35*glow})`],[1,'rgba(220,245,255,0)']]);c.beginPath();c.moveTo(wx,1500);c.lineTo(wx+ww,1500);c.lineTo(wx+ww+260,HH);c.lineTo(wx-260,HH);c.closePath();c.fill();c.restore();
  const L={d:[0,-1],rim:'#ffffff',ra:1,rw:7,back:true,ka:.05,sa:.95,tint:['#0a1214',.55]};
  if(!away)MAN.draw(c,640,1640,560,{who:'lyosha',view:'side',flip:true,L,shadow:.5,refl:.15});
  else{const k=E.ioS(cl(u/2.2)),y=lp(1720,1500,k),h=lp(620,330,k);MAN.draw(c,540,y,h,{who:'lyosha',view:'back',walk:(t*.8)%1,L,shadow:.5,refl:.12});}
  dust(c,t*20,wx+ww/2,wy,Math.PI/2,1.2,1200,40,7,.4*glow);vignette(c,.75);}

/* ---------- вокзал ночью: Юля и Макс друг напротив друга; o.red — красный свет на Макса, o.go — поезд уходит ---------- */
function F10vok(c,t,u,o={}){const pz=o.pz??0,E3=[lp(120,150,pz),-165,lp(0,260,pz)],T3=[lp(40,140,pz),-175,1600],g=BUF[2];reset(g);P11.vok(g,t,{E:E3,T:T3,noY:true});const cam=C3(E3,T3,1100);
  const L={d:[0,-1],rim:o.red?'#ff5a4a':'#bcd8ff',ra:1,rw:6,back:true,ka:.1,sa:.92,tint:[o.red?'#2a0606':'#0c1420',.4]};
  const pm=cam.P(70,0,620),py=cam.P(250,0,620);if(pm[2]>3)MAN.draw(g,pm[0],pm[1],180*pm[3],{who:'max',view:'side',L,shadow:.5,refl:.25});
  if(py[2]>3&&!o.noY)MAN.draw(g,py[0],py[1],180*py[3],{who:'yulia',view:'side',flip:true,L:{...L,rim:'#cfe4ff',tint:['#0c1420',.4]},shadow:.5,refl:.25});
  if(o.go>0){g.save();g.globalCompositeOperation='screen';for(let i=0;i<14;i++){const y=900+i*18,x=((t*2600+i*370)%2600)-800;g.fillStyle=LG(g,x,0,x+700,0,[[0,'rgba(255,230,180,0)'],[.5,`rgba(255,230,180,${.35*o.go})`],[1,'rgba(255,230,180,0)']]);g.fillRect(x,y,700,6);}g.restore();}
  reset(c);c.drawImage(g.canvas,0,0);if(o.red){c.save();c.globalCompositeOperation='multiply';c.fillStyle=rgba('#ff2a1a',.55*o.red);c.fillRect(0,0,WW,HH);c.restore();c.save();c.globalCompositeOperation='screen';glowDot(c,pm[0],pm[1]-300,700,'#ff3020',.35*o.red);c.restore();}
  finP(c,0,'#ff9a50','#18304a',.14,.8);}

/* ---------- один в темноте, вокруг смыкается красное кольцо ---------- */
function F10ring(c,t,u){const cam=C3([0,-700,-700],[0,0,420],1000);c.fillStyle='#050405';c.fillRect(0,0,WW,HH);
  const f=cam.P(0,0,420);c.save();c.globalCompositeOperation='screen';glowDot(c,f[0],f[1],700,'#ff2a1a',.18);c.restore();pool(c,f[0],f[1],360,90,'#ffd6c0',.25);
  const R=lp(900,230,E.ioS(cl(u/2.1)));for(const [rr,a,w] of [[R,1,10],[R*1.15,.35,5],[R*1.35,.15,3]]){const pts=[];for(let i=0;i<=72;i++){const aa=i/72*TAU;pts.push(cam.P(Math.cos(aa)*rr,0,420+Math.sin(aa)*rr));}
    if(pts.some(p=>p[2]<=3))continue;c.save();c.globalCompositeOperation='screen';c.strokeStyle=rgba('#ff3020',a);c.lineWidth=w;c.shadowColor='#ff2010';c.shadowBlur=30;c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();c.restore();}
  MAN.draw(c,f[0],f[1],300,{who:'max',view:'back',L:{d:[0,-1],rim:'#ff6a50',ra:.9,rw:4,back:true,ka:.05,sa:.95,tint:['#140404',.5]},shadow:.6,refl:.2});vignette(c,.85);}

/* ---------- бумага на столе: заключение с красным штампом ---------- */
function F10stamp(c,x,y,txt,sub,k,ang=-.16,col='rgba(200,24,30,.88)'){if(k<=0)return;const s=lp(2.4,1,E.outC(cl(k/.35))),a=cl(k/.12);c.save();reset(c);c.translate(x,y);c.rotate(ang);c.scale(s,s);c.globalAlpha=a;
  font(c,{f:'O',w:700,s:84,ls:4});const w=Math.max(c.measureText(txt).width,sub?tm(c,sub,{f:'O',w:700,s:52,ls:4}):0)+80,h=sub?200:130;c.strokeStyle=col;c.lineWidth=10;RR(c,-w/2,-h/2,w,h,14);c.stroke();c.lineWidth=3;RR(c,-w/2+12,-h/2+12,w-24,h-24,8);c.stroke();
  c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';c.fillText(txt,0,sub?-30:4);if(sub){font(c,{f:'O',w:700,s:52,ls:4});c.fillText(sub,0,52);}
  c.globalCompositeOperation='destination-out';for(let i=0;i<160;i++){c.fillStyle=`rgba(0,0,0,${.5*H1(i*3.3)})`;c.fillRect((H1(i)-.5)*w,(H1(i*7.1)-.5)*h,3+8*H1(i*2),2+5*H1(i*5));}c.restore();}
function F10paper(c,t,u,o){c.fillStyle='#070605';c.fillRect(0,0,WW,HH);const cam=cam3({...lookAt([lp(-10,6,u),-128,lp(14,32,u)],[0,0,96],1300,lp(.05,-.02,u)),cx:540,cy:900});
  texPlane(c,cam,walnut10(),[-200,2,280],[400,0,0],[0,0,-330],8,10);c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,540,900,200,1100,[[0,'rgb(255,245,230)'],[1,'rgb(40,32,26)']]);c.fillRect(0,0,WW,HH);c.restore();
  {const w=o.w||124,d=o.d||176,zc=o.zc??(o.w?100:62);texPlane(c,cam,o.tex,[-w/2,0,zc+d/2],[w,0,0],[0,0,-d],8,10);}beam(c,200,-200,-.3,.6,2000,'#ffe2b0',.3);
  F10stamp(c,o.sx||560,o.sy||1020,o.st,o.sub,o.k,o.ang);dof(c,{px:12,top:.95,m0:.3,m1:.72,bot:.8});}
// пропуск «МЕГАПОЛИС»: доступ гаснет
function F10passTex(off){return cache('f10pass'+(off?1:0),860,540,(x,w,h)=>{x.fillStyle='#f4f2ec';RR(x,0,0,w,h,36);x.fill();x.fillStyle='#1f2a44';x.fillRect(0,0,w,110);x.fillStyle='#fff';x.font='800 50px Man';x.letterSpacing='10px';x.fillText('МЕГАПОЛИС',40,74);x.letterSpacing='0px';
  x.fillStyle='#cfd5de';RR(x,40,150,210,250,16);x.fill();x.fillStyle='#8a94a4';x.beginPath();x.arc(145,240,52,0,TAU);x.fill();x.beginPath();x.ellipse(145,380,92,70,0,Math.PI,TAU);x.fill();
  x.fillStyle='#16181d';x.font='800 50px Man';x.fillText('АНДРЕЕВ',290,210);x.font='600 38px Man';x.fillText('Максим',290,262);x.fillStyle='#5a6070';x.font='500 30px Man';x.fillText('Отдел продаж · этаж 42',290,320);
  x.fillStyle=off?'#c0262d':'#2bb34a';x.fillRect(0,430,w,110);x.fillStyle='#fff';x.font='800 50px Osw';x.letterSpacing='6px';x.textAlign='center';x.fillText(off?'ДОСТУП ЗАКРЫТ':'ДОСТУП РАЗРЕШЁН',w/2,505);});}

/* ---------- табло вылета: отсчёт «04:00:00» ---------- */
function F10board(c,t,u){c.fillStyle=LG(c,0,0,0,HH,[[0,'#06070a'],[1,'#0c0e14']]);c.fillRect(0,0,WW,HH);c.save();c.globalCompositeOperation='screen';c.drawImage(bokeh('f10air',WW,HH,26,['#9fc8ff','#ffffff','#ffb060'],30,120,57,6),0,0);c.restore();
  const z=lp(1,1.06,u);c.save();reset(c);c.translate(540,880);c.scale(z,z);c.translate(-540,-880);c.fillStyle='#0b0d11';RR(c,40,420,1000,920,24);c.fill();c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=3;c.stroke();
  tx(c,'ВЫЛЕТ · DEPARTURES',540,500,{f:'O',w:600,s:44,c:'#ffd27a',ls:6});
  const R=[['SU 520','ДУБАЙ','03:59','ПОСАДКА'],['EK 132','ДУБАЙ','04:10','РЕГИСТРАЦИЯ'],['TK 414','СТАМБУЛ','04:25','ПО ПЛАНУ'],['LH 1447','ФРАНКФУРТ','05:05','ПО ПЛАНУ']];
  R.forEach((r,i)=>{const y=600+i*92,hl=i===0;c.fillStyle=hl?'rgba(255,200,90,.1)':'rgba(255,255,255,.03)';c.fillRect(70,y-56,940,80);
    tx(c,r[0],100,y,{f:'J',w:700,s:36,c:hl?'#ffd27a':'#e8e4da',al:'left'});tx(c,r[1],330,y,{f:'J',w:700,s:36,c:hl?'#ffd27a':'#e8e4da',al:'left'});tx(c,r[2],700,y,{f:'J',w:700,s:36,c:'#e8e4da',al:'left'});tx(c,r[3],990,y,{f:'J',w:600,s:28,c:hl?(Math.sin(t*8)>0?'#ff6b5a':'#7a2a22'):'#8a94a4',al:'right'});});
  const sec=Math.max(0,4*3600-Math.floor(u*1.6)),hh=Math.floor(sec/3600),mm=Math.floor(sec%3600/60),ss=sec%60,s=[String(hh).padStart(2,'0'),String(mm).padStart(2,'0'),String(ss).padStart(2,'0')].join('');
  const prev=Math.max(0,4*3600-Math.floor(u*1.6)+1),p=[String(Math.floor(prev/3600)).padStart(2,'0'),String(Math.floor(prev%3600/60)).padStart(2,'0'),String(prev%60).padStart(2,'0')].join(''),fk=(u*1.6)%1;
  const X=[127,253,419,545,711,837];for(let i=0;i<6;i++)K7.flap(c,X[i],1000,116,190,p[i],s[i],p[i]===s[i]?1:cl(fk*3),{col:'#ffe7b0'});
  tx(c,':',394,1128,{f:'O',w:700,s:120,c:'#ffe7b0'});tx(c,':',686,1128,{f:'O',w:700,s:120,c:'#ffe7b0'});tx(c,'ДО ВЫЛЕТА МИШИ',540,1290,{f:'J',w:500,s:30,c:'rgba(255,230,200,.8)',ls:5});
  c.restore();vignette(c,.7);}

/* ---------- Вадим и Макс в профиль друг против друга, между ними красная волна ---------- */
function F10duel(c,t,u){c.drawImage(bgBlur('f10duelbg',g=>P11.empty(g,0,{view:'bag'}),14),0,0);c.fillStyle='rgba(10,4,4,.5)';c.fillRect(0,0,WW,HH);
  const L={d:[0,-1],rim:'#ff6a50',ra:1,rw:6,back:true,ka:.08,sa:.9,tint:['#1a0606',.45]},push=E.ioS(cl(u/1.8));c.save();reset(c);c.translate(540,1300);c.scale(1+.05*push,1+.05*push);c.translate(-540,-1300);
  pool(c,540,1700,420,70,'#ffb0a0',.25);MAN.draw(c,290,1700,640,{who:'max',view:'side',L,shadow:.5,refl:.12});MAN.draw(c,800,1700,640,{who:'vadim',view:'side',flip:true,gest:'palm',ga:.6,L,shadow:.5,refl:.12});
  c.save();c.globalCompositeOperation='screen';for(let k=0;k<4;k++){c.strokeStyle=rgba('#ff3020',.55-.1*k);c.lineWidth=6-k;c.shadowColor='#ff2010';c.shadowBlur=24;c.beginPath();for(let x=380;x<=700;x+=6){const a=(x-380)/320,y=1080+Math.sin(x*.05-t*18+k)*60*Math.sin(a*Math.PI)*(.6+.4*Math.abs(n1(t*6+k)));x===380?c.moveTo(x,y):c.lineTo(x,y);}c.stroke();}c.restore();
  // сумка между ними
  c.save();c.translate(545,1700);c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(0,4,110,16,0,0,TAU);c.fill();c.fillStyle=LG(c,0,-90,0,0,[[0,'#24262b'],[1,'#0a0b0d']]);RR(c,-96,-86,192,86,30);c.fill();c.strokeStyle='#0a0b0d';c.lineWidth=9;c.beginPath();c.moveTo(-40,-84);c.quadraticCurveTo(0,-130,40,-84);c.stroke();c.restore();
  c.restore();finP(c,0,'#ff7a50','#2a0e18',.18,.82);}

/* ---------- купюры разлетаются ---------- */
function F10money(c,t,u){c.fillStyle='#090404';c.fillRect(0,0,WW,HH);c.save();c.globalCompositeOperation='screen';glowDot(c,540,1100,900,'#ff2a1a',.3);c.restore();const B=F10billTex(),r=rng(13);
  for(let i=0;i<46;i++){const a=-Math.PI/2+(r()-.5)*2.4,sp=900+1100*r(),k=cl(u*1.2-r()*.25),x=540+Math.cos(a)*sp*k,y=1500+Math.sin(a)*sp*k+900*k*k,rot=r()*TAU+k*(r()-.5)*12,fl=Math.cos(k*(8+r()*10)+r()*6),s=.5+.5*r();
    if(k<=0)continue;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s*Math.max(.08,Math.abs(fl)));c.globalAlpha=cl(1.6-k);c.drawImage(B,-B.width/2,-B.height/2);c.fillStyle=`rgba(80,0,0,${.35+.3*(fl<0)})`;c.fillRect(-B.width/2,-B.height/2,B.width,B.height);c.restore();}
  vignette(c,.8);}

/* ---------- мусорный бак под фонарём, крышка закрывается ---------- */
function F10dump(c,t,u){c.fillStyle=LG(c,0,0,0,HH,[[0,'#040508'],[.6,'#0a0c12'],[1,'#030305']]);c.fillRect(0,0,WW,HH);
  c.fillStyle='#0c0d12';c.fillRect(0,0,WW,1380);for(let j=0;j<24;j++)for(let i=0;i<12;i++){c.fillStyle=`rgba(40,30,30,${.25*H2(i,j)})`;c.fillRect(i*92+(j%2)*46,j*58,86,52);}
  c.fillStyle=LG(c,0,1380,0,HH,[[0,'#16161c'],[1,'#050507']]);c.fillRect(0,1380,WW,HH-1380);
  c.save();c.globalCompositeOperation='screen';beam(c,760,180,Math.PI/2+.1,.42,1500,'#ffcf8a',.35);glowDot(c,760,190,240,'#ffd8a0',.9);pool(c,620,1500,420,90,'#ffb35c',.5);c.restore();
  c.fillStyle='#1a1a1e';c.fillRect(752,0,14,190);c.fillStyle='#2a2a30';RR(c,712,180,96,26,8);c.fill();
  // бак
  c.fillStyle=LG(c,250,0,830,0,[[0,'#12241a'],[.55,'#2f5a40'],[1,'#0e1c14']]);c.beginPath();c.moveTo(270,1080);c.lineTo(830,1080);c.lineTo(800,1520);c.lineTo(300,1520);c.closePath();c.fill();
  c.strokeStyle='rgba(255,210,150,.35)';c.lineWidth=3;c.beginPath();c.moveTo(270,1080);c.lineTo(830,1080);c.stroke();for(const y of [1200,1350])c.fillRect(290,y,520,6);
  c.fillStyle='#0a0a0c';for(const x of [330,770]){c.beginPath();c.arc(x,1530,30,0,TAU);c.fill();}
  // мешки внутри и крышка
  const op=1-E.ioS(cl(u/1.4)),ang=lp(0,-1.45,op);bagBlob(c,420,1072,80,'#0b0c0e','#7a7f88',.2,4);bagBlob(c,620,1068,90,'#121316','#8a8f98',-.3,7);
  c.save();c.translate(270,1080);c.rotate(ang);c.fillStyle=LG(c,0,-40,0,20,[[0,'#3a6a4c'],[1,'#14281c']]);RR(c,-6,-34,572,40,8);c.fill();c.strokeStyle='rgba(255,210,150,.4)';c.lineWidth=3;c.beginPath();c.moveTo(0,-34);c.lineTo(566,-34);c.stroke();c.restore();
  if(op<.05){c.save();c.globalAlpha=cl((.05-op)*20);c.fillStyle='rgba(255,220,180,.25)';c.fillRect(280,1060,540,8);c.restore();}
  rain(c,t,.6,{n:200});vignette(c,.85);}

/* ---------- титры финала ---------- */
function F10title(c,t,u,o){if(o.dark)c.fillStyle=`rgba(0,0,0,${o.dark})`,c.fillRect(0,0,WW,HH);
  if(o.name>0)F10big(c,'МАКС АНДРЕЕВ',860,{k:o.name,s:132,depth:12,from:1.15,shine:cl(o.name*.6),a:o.nameA??1});
  if(o.logo>0){const k=o.logo;c.save();reset(c);c.globalAlpha=cl(k*3);const s=lp(1.2,1,E.outB(cl(k),1.3));c.translate(540,880);c.scale(s,s);font(c,{f:'O',w:700,s:210,ls:8});c.textAlign='center';c.textBaseline='middle';
    const wd=c.measureText('ДУХLESS').width,wl=c.measureText('LESS').width;c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=30;c.fillStyle='#f4efe6';c.textAlign='left';c.fillText('ДУХ',-wd/2,0);c.shadowColor='rgba(255,40,30,.8)';c.shadowBlur=40;c.fillStyle='#ff3b30';c.fillText('LESS',wd/2-wl,0);c.restore();
    const k2=cl((k-.35)/.4);if(k2>0){c.save();reset(c);c.globalAlpha=k2;font(c,{f:'J',w:600,s:46,ls:8});c.textAlign='center';c.textBaseline='middle';c.fillStyle='#ffd27a';c.shadowColor='rgba(0,0,0,.9)';c.shadowBlur=14;c.fillText('ЧАСТЬ 2 →',540+10*Math.sin(t*5)*k2,1080);c.restore();}}}
