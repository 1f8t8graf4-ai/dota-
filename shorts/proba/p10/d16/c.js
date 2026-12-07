"use strict";
/* «Духless» v16 — главы 03 «Всё обратно» и 04 «Никто» (К44–К69). План — dlx8/сценарий-v16-06.12.md. */
// К44 · три луча краснеют, все трое шагают к тебе
DV.sc[44]=(c,u,S,tp)=>DV.beams(c,u,tp,{red:1,d:2.3,step:c1out(c1cl((u-.55)/.35))});
// К45 · шеф ночью у окна: разворачивается, бросает на стол приказ
K16.office=(c,tp,o={})=>{c.fillStyle='#05070d';c.fillRect(0,0,W,H);c.save();c.beginPath();c.rect(60,140,960,1260);c.clip();c.save();c.translate(540,770);c.scale(1.1,1.1);c.translate(-540,-900);g1cityWin(c,tp,{});c.restore();c.restore();
  c.fillStyle='#0a0c12';for(const x of [60,380,700,1010])c.fillRect(x,140,14,1260);c.fillRect(60,760,960,10);c.fillStyle='rgba(60,110,200,.14)';c.fillRect(60,140,960,1260);};
DV.sc[45]=(c,u,S,tp)=>{K16.office(c,tp);const tn=c1cl((u-.05)/.3);pers3(c,lp(560,520,tn),1500,1050,{w:1.32,col:'#05060a',rim:'#7fa7ff',ra:.6,sd:tn>.5?1:-1});
  c.fillStyle=lg(c,0,1420,0,H,[[0,'#24180f'],[1,'#120c07']]);c.fillRect(0,1420,W,500);c.fillStyle='rgba(120,160,230,.12)';c.fillRect(0,1420,W,6);
  const pk=c1cl((u-.45)/.5),px=lp(560,520,pk),py=lp(1300,1640,c1out(pk)),ps=lp(.5,1.25,pk);if(u>.45){c.save();c.translate(px,py);c.rotate(lp(-.4,.05,pk));c.scale(ps,ps*lp(.3,.62,pk));c.fillStyle='#f2f0ea';c.fillRect(-210,-150,420,300);
    txt(c,'ПРИКАЗ',0,-90,{font:'900 44px Mont',fill:'#1d2430'});txt(c,'об увольнении',0,-44,{font:'700 26px Man',fill:'#3a4454'});for(let i=0;i<5;i++){c.fillStyle='rgba(40,50,70,.25)';c.fillRect(-170,0+i*26,340-(i%2)*80,8);}c.restore();}};
// К46 · контракт шефа продлён до 2017-го; маркер сам перечёркивает «ПЕНСИЯ!»
K16.contract=()=>K16.paperBuf('contract',1000,1300,(x,w,h)=>{x.fillStyle='#f7f5ef';x.fillRect(0,0,w,h);x.fillStyle='#1f4fa6';x.beginPath();x.arc(90,90,40,0,TAU);x.fill();txt(x,'М',90,92,{font:'900 50px Mont',fill:'#fff'});
  txt(x,'МЕГАПОЛИС',145,92,{font:'900 40px Mont',fill:'#1f4fa6',align:'left'});txt(x,'ДОПОЛНИТЕЛЬНОЕ СОГЛАШЕНИЕ',w/2,230,{font:'900 40px Mont',fill:'#1d2430'});txt(x,'к трудовому договору председателя правления',w/2,280,{font:'600 24px Man',fill:'#5a6474'});
  for(let i=0;i<6;i++){x.fillStyle='rgba(40,50,70,.22)';x.fillRect(80,360+i*44,w-160-(i%3)*90,12);}txt(x,'КОНТРАКТ ПРОДЛЁН',w/2,700,{font:'900 64px Mont',fill:'#1d2430'});txt(x,'ДО 2017 г.',w/2,790,{font:'900 92px Mont',fill:'#b3121b'});
  for(let i=0;i<4;i++){x.fillStyle='rgba(40,50,70,.22)';x.fillRect(80,900+i*44,w-160-(i%2)*120,12);}x.strokeStyle='#1a3f9e';x.lineWidth=4;x.beginPath();x.moveTo(600,1180);x.bezierCurveTo(660,1120,700,1220,760,1150);x.bezierCurveTo(800,1110,820,1190,880,1160);x.stroke();});
DV.sc[46]=(c,u,S,tp)=>{c.fillStyle='#0d0f14';c.fillRect(0,0,W,H);if(u<.8){const P=K16.contract(),z=lp(1.25,1.45,u/.8);c.save();c.translate(540,940);c.scale(z,z);c.rotate(-.03);c.translate(-500,-740);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(16,22,1000,1300);c.drawImage(P,0,0);c.restore();
    c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,300,300,0,300,300,900,[[0,'rgba(120,160,255,.16)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();return;}
  const P=K16.cal(),k=c1cl((u-.8)/1),z=1.7;c.save();c.translate(540,1000);c.scale(z,z);c.translate(-560,-650);c.drawImage(P,0,0);const xx=60+(35%7)*100,yy=250+Math.floor(35/7)*100;c.strokeStyle='rgba(208,38,42,.85)';c.lineWidth=7;c.beginPath();c.ellipse(xx,yy,44,40,0,0,TAU);c.stroke();
  txt(c,'ПЕНСИЯ!',xx-40,yy+70,{font:'700 48px Cav',fill:'#c62026'});const mk=c1cl(k/.6);c.strokeStyle='#111';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(xx-150,yy+90);c.lineTo(xx-150+260*mk,yy+50-20*mk);c.stroke();c.restore();
  c.fillStyle='rgba(20,40,90,.25)';c.fillRect(0,0,W,H);};
// К47 · тот же «Рай» рентгеном: сканер сверху вниз, под виллами ряды бочек со знаком опасности; штамп
DV.sc[47]=(c,u,S,tp)=>{const sk=c1cl((u-.05)/.9),sy=lp(-40,H+40,sk),x=DV.buf(3),R=RAI6.scene(x,u+1.2,tp,{tags:0,arch:0,E:k=>[lp(-1500,500,k),-6200,lp(5000,11000,c1io(k))],d:4.4});
  c.drawImage(x.canvas,0,0);c.save();c.beginPath();c.rect(0,0,W,sy);c.clip();c.filter='grayscale(1) brightness(.55) sepia(1) hue-rotate(75deg) saturate(2.6)';c.drawImage(x.canvas,0,0);c.filter='none';
  const {cam,E}=R;for(const v of RAI6.V){if(v.z<E[2]+2500)continue;for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const p=cam.P(v.x+i*520,0,v.z+j*420);if(p[2]<300||p[1]>H+50)continue;const s=p[3],bw=210*s,bh=300*s;
      c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(p[0],p[1],bw*.8,bw*.25,0,0,TAU);c.fill();c.fillStyle='#8a4c18';c.fillRect(p[0]-bw/2,p[1]-bh,bw,bh);c.fillStyle='#b0662a';c.beginPath();c.ellipse(p[0],p[1]-bh,bw/2,bw*.18,0,0,TAU);c.fill();
      c.fillStyle='rgba(60,30,10,.6)';c.fillRect(p[0]-bw/2,p[1]-bh*.66,bw,bh*.06);c.fillRect(p[0]-bw/2,p[1]-bh*.33,bw,bh*.06);
      if((i+j+v.id+3)%3===0){c.fillStyle='#f5d31a';c.beginPath();c.moveTo(p[0],p[1]-bh*.8);c.lineTo(p[0]+bw*.32,p[1]-bh*.28);c.lineTo(p[0]-bw*.32,p[1]-bh*.28);c.closePath();c.fill();c.fillStyle='#111';c.fillRect(p[0]-1.5*s*8,p[1]-bh*.62,3*s*8,bh*.18);}}}
  c.restore();c.fillStyle='rgba(140,255,180,.95)';c.fillRect(0,sy-3,W,6);c.fillStyle=lg(c,0,sy-180,0,sy,[[0,'rgba(140,255,180,0)'],[1,'rgba(140,255,180,.4)']]);c.fillRect(0,sy-180,W,180);
  const st=c1cl((u-2.2)/.25);if(st>0){c.save();c.translate(720,1220);c.rotate(-.16);const z=lp(1.6,1,c1out(st));c.scale(z,z);c.globalAlpha=st;c.fillStyle='rgba(255,255,255,.85)';rr(c,-330,-110,660,220,18);c.fill();c.strokeStyle='#d0141c';c.lineWidth=10;rr(c,-330,-110,660,220,18);c.stroke();
    txt(c,'ПОЛИГОН ХИМОРУЖИЯ',0,-30,{font:'900 52px Mont',fill:'#d0141c'});txt(c,'1930-е',0,50,{font:'900 56px Mont',fill:'#d0141c'});c.restore();}};
DV.sy[47]=1500;
// К48 · турникет: «ДОСТУП ЗАКРЫТ»
DV.sc[48]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#cfd6dc'],[1,'#8d969e']]);c.fillRect(0,0,W,H);c.fillStyle='#6f7880';c.fillRect(0,1500,W,420);
  c.save();K16.push(c,u/1.3,1,1.06,540,1000);for(const x of [200,760]){c.fillStyle=lg(c,x,0,x+120,0,[[0,'#7c858d'],[.5,'#eef2f5'],[1,'#7c858d']]);c.fillRect(x,700,120,820);}
  c.fillStyle='rgba(200,230,255,.35)';c.fillRect(320,880,210,420);c.fillRect(550,880,210,420);c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=4;c.strokeRect(320,880,210,420);c.strokeRect(550,880,210,420);
  c.fillStyle='#22262b';rr(c,720,760,200,150,14);c.fill();const red=u>.3;c.fillStyle=red?'#ff2a2a':'#4a4f57';c.beginPath();c.arc(760,800,14,0,TAU);c.fill();if(red){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,760,800,0,760,800,120,[[0,'rgba(255,40,40,.7)'],[1,'rgba(0,0,0,0)']]);c.fillRect(600,680,320,240);c.restore();}
  c.fillStyle='#0d2a16';c.fillRect(790,820,110,60);if(red)txt(c,'ДОСТУП',845,838,{font:'800 17px Man',fill:'#ff4a4a'}),txt(c,'ЗАКРЫТ',845,862,{font:'800 17px Man',fill:'#ff4a4a'});
  const pk=c1out(c1cl(u/.3)),bounce=u>.6?Math.sin((u-.6)*9)*Math.exp(-(u-.6)*2.5)*.25:0;c.save();c.translate(lp(640,820,pk),lp(1900,1080,pk));c.rotate(-.1+bounce);c.strokeStyle='#2050a8';c.lineWidth=26;c.beginPath();c.moveTo(0,-60);c.lineTo(lp(-80,-30,pk),900);c.stroke();
  c.fillStyle='#f4f4f1';rr(c,-140,-60,280,180,16);c.fill();c.fillStyle='#1f4fa6';c.beginPath();c.arc(-90,-10,26,0,TAU);c.fill();txt(c,'М',-90,-8,{font:'900 30px Mont',fill:'#fff'});txt(c,'МЕГАПОЛИС',-50,-14,{font:'900 26px Mont',fill:'#1f4fa6',align:'left'});txt(c,'№ 0451',-110,60,{font:'800 30px Man',fill:'#1d2430',align:'left'});c.restore();c.restore();};
// К49 · в дверях клуба — толпа тех, кого Миша позвал в долю
DV.sc[49]=(c,u,S,tp)=>{c.save();D13.shot(c,'full',1.33,1.34,tp);c.restore();c.setTransform(1,0,0,1,0,0);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,1100,0,540,1100,700,[[0,'rgba(255,230,180,.7)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const k=c1cl(u/2);for(let i=0;i<10;i++){const r=rng(i+7),x=330+i*45+r()*20,f=i<3?k:0,h=lp(520,600,f)+r()*60,y=lp(1300,1420,f)+r()*20;pers3(c,x,y,h,{w:1+r()*.2,col:'#06060a',rim:'#ffe2b0',ra:.5,up:i===4&&u>1.4?[.7]:null});
    if(i%3===1&&u>1){c.fillStyle='rgba(170,210,255,.85)';c.fillRect(x+30*h/1000,y-h*.68,16,24);}}};
// К50 · картонка «ДО ОТКРЫТИЯ» отрывается, лампочка гаснет
DV.sc[50]=(c,u,S,tp)=>{c.save();D13.shot(c,'full',1.33,1.34,tp);c.restore();c.setTransform(1,0,0,1,0,0);const fl=u<.3?1:u<.5?(Math.sin(tp*70)>0?1:.2):0;
  c.save();c.translate(780,500);const tk=c1cl(u/.25);c.rotate(.05+tk*.5);c.fillStyle='#b99b72';c.fillRect(-170,-70,340,140);txt(c,'ДО ОТКРЫТИЯ',0,-22,{font:'700 46px Cav',fill:'#1d1d22'});txt(c,'30 ДНЕЙ',0,34,{font:'700 60px Cav',fill:'#b3121b'});c.restore();
  c.fillStyle=`rgba(0,0,0,${1-fl*.9})`;c.fillRect(0,0,W,H);};
// К51 · табло вылета: «03:00 · ПОСАДКА» (v10)
DV.sc[51]=(c,u,S,tp)=>DV.f10(c,F10board,tp,c1cl(u/2.7));
// К52 · Вадим зол: бьёт по столу, толкает стакан
DV.sc[52]=(c,u,S,tp)=>{c.save();const sh=u>.45&&u<.75?14*Math.sin(tp*60)*(1-(u-.45)/.3):0;c.translate(sh,0);DV.ch1(c,'vadim',18.2+u*.6);c.restore();c.fillStyle='rgba(120,0,0,.16)';c.fillRect(0,0,W,H);};
// К53 · сумка с пачками долларов в жёстком свете
DV.sc[53]=(c,u,S,tp)=>{c.fillStyle='#08080a';c.fillRect(0,0,W,H);K16.beam(c,tp,540,-40,1300,60,420,'#f4f6ff',.35,4);c.save();K16.push(c,u/1,1,1.05,540,1180);
  c.fillStyle='rgba(0,0,0,.6)';c.beginPath();c.ellipse(540,1460,470,70,0,0,TAU);c.fill();c.fillStyle=lg(c,0,980,0,1460,[[0,'#1b1c20'],[1,'#0b0b0d']]);rr(c,100,980,880,480,60);c.fill();
  c.fillStyle='#0e0f12';c.beginPath();c.moveTo(120,1000);c.lineTo(960,1000);c.lineTo(900,900);c.lineTo(180,900);c.closePath();c.fill();
  for(let i=0;i<5;i++)for(let j=0;j<2;j++){const x=200+i*140,y=880+j*30-(i%2)*10;c.fillStyle='#9fb39c';c.fillRect(x,y,130,64);c.fillStyle='#e6dfc8';c.fillRect(x+48,y,30,64);txt(c,'$10 000',x+63,y+32,{font:'800 13px Man',fill:'#3a2a10'});}
  c.strokeStyle='#c9c9c9';c.lineWidth=5;c.setLineDash([10,8]);c.beginPath();c.moveTo(120,1000);c.lineTo(960,1000);c.stroke();c.setLineDash([]);
  c.strokeStyle='#121316';c.lineWidth=26;for(const x of [340,740]){c.beginPath();c.moveTo(x-80,990);c.quadraticCurveTo(x,820,x+80,990);c.stroke();}c.fillStyle='#d6d9de';c.fillRect(500,1100,80,40);
  if(u>.4){const k=c1cl((u-.4)/.5);for(let i=0;i<6;i++){K16.bill(c,lp(560,300+i*90,k),lp(860,700+i*25,k),.45,-.4+i*.3);}}c.restore();};
// К54 · из-за плеча: Вадим застывает, рука отпускает стакан; свет над сумкой гаснет
DV.sc[54]=(c,u,S,tp)=>{DV.ch1(c,'vadim',17.4);c.fillStyle=`rgba(0,0,0,${.25+.45*c1cl((u-2.3)/.5)})`;c.fillRect(0,0,W,H);
  K16.blur(c,g=>{g.fillStyle='#030305';g.beginPath();g.moveTo(-80,1100);g.bezierCurveTo(140,1000,360,1100,430,1400);g.lineTo(480,1920);g.lineTo(-80,1920);g.closePath();g.fill();g.beginPath();g.ellipse(120,880,170,200,0,0,TAU);g.fill();},12,1);};
// К55 · утро: айфон на тумбочке — «Вадим · вызов…» → «Абонент недоступен»; в паузе — выстрел за кадром
DV.sc[55]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#9aa6b2'],[1,'#4f5862']]);c.fillRect(0,0,W,H);c.fillStyle='#d9dee4';c.fillRect(620,0,460,1100);c.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<9;i++)c.fillRect(620,i*120,460,50);
  c.fillStyle='#5a4232';c.fillRect(0,1240,W,680);c.fillStyle='#3c2c22';c.fillRect(0,1240,W,24);c.save();K16.push(c,u/2.4,1,1.05,540,1200);
  const st=u<1.3?0:1,pulse=u<1.3&&Math.sin(u*TAU*1.2)>0?1:0;phone4s16(c,540,1180,520,-.1,(x,w,h)=>{x.fillStyle=lg(x,0,0,0,h,[[0,'#2b2f38'],[1,'#07080b']]);x.fillRect(0,0,w,h);K16.ios(x,w,h,{time:'08:12',bat:.34});
    txt(x,'Вадим',w/2,h*.16,{font:`700 ${h*.05|0}px Man`,fill:'#fff'});txt(x,st?'Абонент недоступен':'вызов…',w/2,h*.23,{font:`500 ${h*.032|0}px Man`,fill:st?'#ff6b6b':'#c9d2de'});
    for(let i=0;i<6;i++){const bx=w*(.12+(i%3)*.27),by=h*(.38+Math.floor(i/3)*.16);x.fillStyle='rgba(255,255,255,.08)';rr(x,bx,by,w*.22,h*.12,12);x.fill();}
    x.fillStyle='#d6312b';rr(x,w*.1,h*.78,w*.8,h*.09,14);x.fill();txt(x,'Завершить',w/2,h*.825,{font:`700 ${h*.032|0}px Man`,fill:'#fff'});
    if(pulse&&!st){x.fillStyle='rgba(255,255,255,.06)';x.fillRect(0,0,w,h);}});c.restore();};
// К56 · луч Вадима мигает и гаснет
DV.sc[56]=(c,u,S,tp)=>DV.beams(c,1.1,tp,{red:1,step:1,off:[0,0,c1cl((u-.1)/.6)]});
/* ================= 04 · НИКТО ================= */
// К57 · ночная дорога к больнице, сумка на сиденье (v7)
DV.sc[57]=(c,u,S,tp)=>{P11.car(c,tp,{hosp:c1cl(u/1.2)*.6});const sl=u>.8?(u-.8)*80:0;c.save();c.translate(sl,0);c.fillStyle='#0b0b0d';rr(c,580,1450,520,330,40);c.fill();c.strokeStyle='#1d1e22';c.lineWidth=20;c.beginPath();c.moveTo(700,1460);c.quadraticCurveTo(840,1350,980,1460);c.stroke();
  const fl=Math.max(0,Math.sin(tp*7));c.fillStyle=`rgba(255,200,120,${.18*fl})`;c.fillRect(580,1450,520,330);c.restore();K16.rain(c,tp,40,5,.25);};
// К58 · ночной коридор больницы → дверь «РЕАНИМАЦИЯ», красная лампа; к двери приносит рисунок Лёши
DV.sc[58]=(c,u,S,tp)=>{const k=c1io(c1cl(u/1.6));P11.hosp(c,tp,{u:k});c.fillStyle='rgba(10,30,60,.55)';c.fillRect(0,0,W,H);
  const dz=c1cl((u-1.4)/.5);if(dz>0){c.save();c.globalAlpha=dz;c.fillStyle='#cfd8dc';c.fillRect(300,560,480,980);c.fillStyle='#b5c0c4';c.fillRect(536,560,8,980);c.fillStyle='rgba(30,40,50,.35)';c.fillRect(380,700,120,200);c.fillRect(580,700,120,200);
    c.fillStyle='#1d58a8';rr(c,330,440,420,90,10);c.fill();txt(c,'РЕАНИМАЦИЯ',540,486,{font:'900 50px Mont',fill:'#fff'});const on=u>1.85;c.fillStyle=on?'#ff2a2a':'#5a2a2a';c.beginPath();c.arc(540,390,30,0,TAU);c.fill();
    if(on){c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,390,0,540,390,300,[[0,'rgba(255,40,40,.6)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);}c.restore();}
  if(u>2.3){const pk=c1cl((u-2.3)/.5);c.save();c.translate(lp(1200,700,pk),lp(1500,1650,pk));c.rotate(lp(1,.2,pk));c.fillStyle='#fbfaf6';c.fillRect(-90,-110,180,220);c.strokeStyle='#e2242c';c.lineWidth=5;c.beginPath();c.arc(0,-20,40,0,TAU);c.stroke();txt(c,'ЛЁША',20,70,{font:'700 34px Cav',fill:'#2a2a6a'});c.restore();}};
// К59 · сумка тяжело падает перед дверью; камера отъезжает
DV.sc[59]=(c,u,S,tp)=>{const sh=u>.1&&u<.25?10*Math.sin(tp*80):0;c.save();c.translate(sh,0);const z=lp(1,.85,c1io(c1cl((u-.4)/1.4)));c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);
  DV.sc[58](c,2.9,S,tp);const fk=c1cl(u/.12);c.fillStyle='rgba(0,0,0,.55)';c.beginPath();c.ellipse(540,1700,330,40,0,0,TAU);c.fill();c.fillStyle='#0d0d10';rr(c,250,lp(1300,1440,fk),580,lp(300,270,fk),50);c.fill();
  c.strokeStyle='#1d1e22';c.lineWidth=18;c.beginPath();c.moveTo(380,lp(1310,1450,fk));c.quadraticCurveTo(540,lp(1180,1600,fk),700,lp(1310,1450,fk));c.stroke();c.restore();
  if(u>.9){const fl=Math.sin(tp*25)>.7?.25:0;c.fillStyle=`rgba(0,0,0,${fl})`;c.fillRect(0,0,W,H);}};
DV.tr[60]=['flash','#2f5bff'];
// К60–К61 · дождь, синие мигалки; Юля уходит в дождь и исчезает
DV.sc[60]=(c,u,S,tp)=>{K16.street(c,tp,{lx:300});const bl=Math.sin(tp*TAU*1.6)>0;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,bl?200:880,1500,0,bl?200:880,1500,900,[[0,bl?'rgba(40,90,255,.6)':'rgba(255,40,60,.45)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const k=c1cl((u-.5)/1.3),s=lp(1,.55,k),tn=c1cl((u-.4)/.3);K16.persF(c,560,lp(1560,1260,k),860*s,{rim:bl?'#6f95ff':'#ff6f7d',flip:tn>.5?1:0});
  c.fillStyle='#8a7a5e';c.fillRect(560+40*s,lp(1560,1260,k)-680*s,200*s,140*s);K16.rain(c,tp,140,6,.4);};
DV.sc[61]=(c,u,S,tp)=>{K16.street(c,tp,{lx:300});const bl=Math.sin(tp*TAU*1.6)>0;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,bl?200:880,1500,0,bl?200:880,1500,900,[[0,bl?'rgba(40,90,255,.6)':'rgba(255,40,60,.45)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const a=1-c1cl(u/.6);if(a>0){c.save();c.globalAlpha=a;K16.persF(c,560,1250,470,{rim:bl?'#6f95ff':'#ff6f7d',flip:1});c.restore();}K16.rain(c,tp,160,7,.42);};
// К62 · мусорный бак под фонарём в дождь (v10); крышка грохочет
DV.sc[62]=(c,u,S,tp)=>{const sh=u>.3&&u<.5?12*Math.sin(tp*70):0;c.save();c.translate(sh,0);DV.f10(c,F10dump,tp,c1cl(u/1.6));c.restore();K16.rain(c,tp,150,8,.45);
  if(u>.7){c.save();c.fillStyle='rgba(200,215,235,.35)';const r=rng(Math.floor(tp*30));for(let i=0;i<8;i++){c.beginPath();c.arc(r()*W,r()*H,20+60*r(),0,TAU);c.fill();}c.restore();}};
DV.tr[63]=['dive',[540,900]];
// К63 · изнутри бака: крышка опускается, фонарь сжимается в полоску, веки закрываются
DV.sc[63]=(c,u,S,tp)=>{c.fillStyle='#050608';c.fillRect(0,0,W,H);const k=c1io(c1cl(u/1.3)),gap=lp(700,40,k);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,380,0,540,380,700,[[0,'rgba(255,214,150,.9)'],[1,'rgba(0,0,0,0)']]);
  c.beginPath();c.moveTo(0,0);c.lineTo(W,0);c.lineTo(W,gap);c.lineTo(0,gap*1.15);c.closePath();c.fill();c.restore();c.fillStyle='#1a3a22';c.beginPath();c.moveTo(-40,gap);c.lineTo(W+40,gap*.85);c.lineTo(W+40,gap*.85+120);c.lineTo(-40,gap+140);c.closePath();c.fill();
  K16.rain(c,tp,60,9,.3*(1-k));K16.bags(c,tp,99,1300,2100,10,{});if(u>1.2)c3lids(c,1-c1cl((u-1.2)/.5));};
DV.tr[64]=['lids'];
// К64 · кольцо: те же веки — та же плита пресса
DV.sc[64]=(c,u,S,tp)=>X16.truck(c,.2+u*.3,tp);
// К65 · плита останавливается; вставка: все три луча погасли
DV.sc[65]=(c,u,S,tp)=>{if(u>1.4&&u<2.0){c.fillStyle='#030304';c.fillRect(0,0,W,H);c.fillStyle=lg(c,0,1300,0,H,[[0,'#08080b'],[1,'#101015']]);c.fillRect(0,1300,W,620);return;}X16.truck(c,.65,tp);if(u<.3){c.save();c.globalAlpha=.4*(1-u/.3);c.fillStyle='#fff';c.fillRect(0,0,W,H);c.restore();}};
// К66 · в тёмном кузове загорается айфон: «Юля · мобильный»
K16.incoming=(u,acc)=>(x,w,h)=>{x.fillStyle=lg(x,0,0,0,h,[[0,'#2b2f38'],[1,'#07080b']]);x.fillRect(0,0,w,h);K16.ios(x,w,h,{time:'06:31',bat:.05});x.fillStyle='rgba(0,0,0,.4)';x.fillRect(0,h*.035,w,h*.2);
  txt(x,'Юля',w/2,h*.11,{font:`700 ${h*.055|0}px Man`,fill:'#fff'});txt(x,acc?'00:01':'мобильный',w/2,h*.18,{font:`500 ${h*.03|0}px Man`,fill:'#c9d2de'});
  x.fillStyle='rgba(0,0,0,.55)';x.fillRect(0,h*.84,w,h*.16);x.fillStyle='rgba(255,255,255,.15)';rr(x,w*.08,h*.875,w*.84,h*.085,h*.04);x.fill();const sk=acc?1:0,kx=lp(w*.1,w*.72,sk);
  x.fillStyle=lg(x,0,h*.88,0,h*.95,[[0,'#7fe07a'],[1,'#2fa82a']]);rr(x,kx,h*.882,w*.18,h*.071,h*.03);x.fill();txt(x,'Ответить',w*.62,h*.918,{font:`600 ${h*.03|0}px Man`,fill:'rgba(255,255,255,.75)',a:1-sk});};
DV.sc[66]=(c,u,S,tp)=>{X16.truck(c,.66,tp);c.fillStyle='rgba(0,0,0,.6)';c.fillRect(0,0,W,H);const vib=Math.sin(u*TAU*2)>.3?4:0;c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,1150,0,540,1150,700,[[0,'rgba(255,200,140,.35)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  phone4s16(c,540+vib*Math.sin(tp*80),1150+u*6,470,.14,K16.incoming(u,false));};
// К67 · ползунок уезжает, «Буду»; плита уходит вверх, в кузов заходит утро
DV.sc[67]=(c,u,S,tp)=>{const up=c1io(c1cl((u-.9)/.7));X16.truck(c,lp(.66,0,up),tp);c.fillStyle=`rgba(0,0,0,${.6-.45*up})`;c.fillRect(0,0,W,H);c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,0,0,800,[[0,`rgba(255,240,215,${.7*up})`],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  phone4s16(c,540,1150,470,.14,K16.incoming(u,u>.25));};
// К68 · рассвет, низкий ракурс: край мусоровоза, ты уходишь по улице; «МАКС АНДРЕЕВ»
DV.sc[68]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#8e9aa6'],[.5,'#c9cdd0'],[.62,'#a7adb3'],[1,'#3f454c']]);c.fillRect(0,0,W,H);
  for(const sd of [-1,1])for(let i=0;i<7;i++){const k=Math.pow(.7,i),x=540+sd*lp(60,560,k),w0=lp(30,500,k);c.fillStyle=`rgba(${70+i*10},${78+i*10},${88+i*10},1)`;c.fillRect(sd<0?x-w0:x,lp(900,0,k),w0,lp(260,1200,k));}
  c.fillStyle=lg(c,0,1150,0,H,[[0,'#6f777f'],[1,'#2a2f35']]);c.beginPath();c.moveTo(500,1150);c.lineTo(580,1150);c.lineTo(1300,H);c.lineTo(-220,H);c.closePath();c.fill();
  c.fillStyle='rgba(255,255,255,.12)';c.fillRect(0,1150,W,4);c.save();c.globalAlpha=.55;c.fillStyle='rgba(225,230,235,.5)';c.fillRect(0,880,W,320);c.restore();
  const wk=c1cl((u-.05)/2.1),s=lp(1,.42,wk),y=lp(1700,1250,wk),x=lp(430,560,wk);c.fillStyle='rgba(0,0,0,.25)';c.beginPath();c.ellipse(x,y+4,120*s,16*s,0,0,TAU);c.fill();pers3(c,x,y,900*s,{w:1.05,col:'#1b1d22',rim:'#ffe6c8',ra:.35,ph:Math.sin(tp*TAU*.9)*.4});
  const tk=c1cl((u-1.2)/1),tx=lp(0,-560,tk*tk);c.save();c.translate(tx,0);c.fillStyle='#2c6a3e';c.fillRect(-60,600,380,1400);c.fillStyle='#24572f';for(let y=650;y<1900;y+=110)c.fillRect(-60,y,380,10);c.fillStyle='#c44a1e';c.fillRect(-60,1700,380,70);
  const bl=Math.sin(tp*TAU*1.5)>0;c.fillStyle=bl?'#ff9a2a':'#7a4a20';c.beginPath();c.arc(250,560,40,0,TAU);c.fill();if(bl){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,250,560,0,250,560,300,[[0,'rgba(255,150,40,.6)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-60,260,700,600);c.fillStyle=rg(c,300,1840,0,300,1840,260,[[0,'rgba(255,150,40,.35)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,1650,700,280);c.restore();}
  c.fillStyle='#ff2a2a';c.fillRect(250,1300,50,90);c.restore();
  const ta=c1cl((u-.6)/.3);if(ta>0)txt(c,'МАКС АНДРЕЕВ',540,520,{font:'900 112px Mont',fill:'#ffffff',a:ta,sw:12,stroke:'rgba(20,22,26,.85)'});};
DV.hide[68]=1;
// К69 · «ДУХLESS» и «ЧАСТЬ 2 →»
DV.sc[69]=(c,u,S,tp)=>{DV.sc[68](c,2.2+u*.4,S,tp);c.fillStyle=`rgba(0,0,0,${.35*c1cl(u/.5)})`;c.fillRect(0,0,W,H);const a=c1cl(u/.3);txt(c,'ДУХLESS',540,760,{font:'900 150px Mont',fill:'#fff',a,sw:14,stroke:'rgba(10,10,12,.9)'});
  const b=c1cl((u-1.4)/.3);if(b>0){c.save();c.globalAlpha=b;c.fillStyle='#ffd23f';rr(c,300,1240,480,120,60);c.fill();txt(c,'ЧАСТЬ 2 →',540,1302,{font:'900 64px Mont',fill:'#14161b'});c.restore();}};
DV.hide[69]=1;
