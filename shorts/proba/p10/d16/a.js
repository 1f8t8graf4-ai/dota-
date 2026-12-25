"use strict";
/* «Духless» v16 — главы 00 «Мусоровоз» и 01 «Все хотят» (К1–К23). План кадров — dlx8/сценарий-v16-06.12.md. */
// сцены главы 01 v3 — живые люди (video_1); C2A0 — их вид до подмен v15
DV.ch1=(c,name,t)=>{const f=C2A[name];if(C2A0[name])C2A[name]=C2A0[name];try{c14shot(c,c14idx(name),t);}finally{C2A[name]=f;}c.setTransform(1,0,0,1,0,0);};
/* ================= 00 · МУСОРОВОЗ ================= */
// К1 · веки открываются — плита пресса над тобой (v15)
DV.sc[1]=(c,u,S,tp)=>{X16.truck(c,Math.min(2.12,u*2.13/2.7),tp);if(u<.65)c3lids(c,c1out(c1cl(u/.62)));};
// К2 · кузов сбоку: плита ползёт, мешки, банка, твой ботинок спереди
DV.sc[2]=(c,u,S,tp)=>{c.save();K16.push(c,u/1.4,1,1.05,540,1000);K16.shake(c,tp,3+4*(u>.05&&u<.25));
  c.fillStyle='#0a0c0f';c.fillRect(-60,-60,W+120,H+120);
  for(let x=-120;x<1260;x+=150){c.fillStyle=lg(c,x,0,x+46,0,[[0,'#1d2228'],[.5,'#2a3038'],[1,'#14181d']]);c.fillRect(x,240,46,1120);c.fillStyle='#0b0d10';for(let y=300;y<1340;y+=120){c.beginPath();c.arc(x+23,y,5,0,TAU);c.fill();}}
  c.fillStyle='#050608';c.fillRect(-60,-60,W+120,300);c.fillStyle='rgba(230,236,245,.9)';c.fillRect(-60,236,W+120,6);
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<5;i++){const x=120+i*230;c.fillStyle=lg(c,x,240,x,900,[[0,'rgba(220,230,245,.16)'],[1,'rgba(220,230,245,0)']]);c.beginPath();c.moveTo(x,240);c.lineTo(x+40,240);c.lineTo(x+160,900);c.lineTo(x+40,900);c.closePath();c.fill();}c.restore();
  K16.beacon(c,tp,.28,700);
  const jerk=u<.05?0:u<.25?(u-.05)/.2*90:90+Math.max(0,u-.25)*45,xp=250+jerk;
  K16.bags(c,tp,77,1080,1700,22,{lit:1,white:1});
  // плита пресса
  c.fillStyle=lg(c,-300,0,xp,0,[[0,'#2c3036'],[.85,'#4a4f57'],[1,'#3a3e45']]);c.fillRect(-300,330,xp+300,1180);
  for(let x=-260;x<xp-70;x+=90){c.fillStyle='rgba(0,0,0,.28)';c.fillRect(x,330,16,1180);}
  c.fillStyle='rgba(120,60,30,.35)';for(let i=0;i<6;i++){c.fillRect(xp-260+i*36,420+i*130,6,90+i*20);}
  c.save();c.beginPath();c.rect(xp-64,330,64,1180);c.clip();c.fillStyle='#f2c418';c.fillRect(xp-64,330,64,1180);c.fillStyle='#141414';for(let y=250;y<1600;y+=110){c.beginPath();c.moveTo(xp-64,y);c.lineTo(xp,y-64);c.lineTo(xp,y-10);c.lineTo(xp-64,y+54);c.closePath();c.fill();}c.restore();
  for(const y of [560,1120]){c.fillStyle=lg(c,0,y-34,0,y+34,[[0,'#6d737b'],[.35,'#e8ecf0'],[.6,'#9aa0a8'],[1,'#3c4046']]);c.fillRect(-300,y-34,xp-40+300,68);}
  // мусор перед плитой и банка
  const r=rng(5);for(let i=0;i<14;i++){const yy=1150+r()*420,fall=(tp*120+r()*400)%300;c.fillStyle=['#3a3d42','#5b5248','#8a8f96'][i%3];c.fillRect(xp+4+r()*40,yy+fall*.2,10+r()*14,8+r()*10);}
  if(u>.45){const k=u-.45,cx=xp+40+k*420,rot=k*9;c.save();c.translate(cx,1560);c.rotate(rot);c.fillStyle=lg(c,0,-34,0,34,[[0,'#d9dde2'],[.5,'#9aa1a9'],[1,'#c82c2c']]);c.fillRect(-70,-34,140,68);c.fillStyle='#e8ebee';c.beginPath();c.ellipse(70,0,12,34,0,0,TAU);c.fill();c.restore();}
  c.restore();
  // ботинок спереди — размыт
  K16.blur(c,g=>{const dy=u>.9&&u<1.1?-18*Math.sin((u-.9)/.2*Math.PI):0;g.save();g.translate(860,1780+dy);g.rotate(-.18);g.fillStyle='#050506';g.beginPath();g.moveTo(-260,40);g.quadraticCurveTo(-250,-120,-40,-130);g.quadraticCurveTo(150,-120,240,-20);g.quadraticCurveTo(260,40,200,60);g.lineTo(-260,60);g.closePath();g.fill();
    g.fillStyle='rgba(255,170,90,.3)';g.beginPath();g.ellipse(-60,-100,120,18,-.1,0,TAU);g.fill();g.fillStyle='#1a1a1c';g.fillRect(-270,40,520,30);g.restore();},14,.9);};
// К3 · «Помогите! Давит!» — набор «03» (v15)
DV.sc[3]=(c,u,S,tp)=>X16.ear(c,u*1.83/2.0,tp);
// К4 · «Дышите глубже» — идёт вызов, тень плиты сползает по экрану
DV.sc[4]=(c,u,S,tp)=>{X16.call(c,u,tp);const k=c1cl((u-.5)/1.2);c.save();c.fillStyle=lg(c,0,-200+1300*k,0,300+1300*k,[[0,'rgba(0,0,0,.72)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,-200+1300*k+500);
  const r=rng(3);c.fillStyle='rgba(200,190,170,.55)';for(let i=0;i<26;i++){const y=(r()*900+u*260*(.6+r()))%1100+300;c.beginPath();c.arc(300+r()*480,y,1.5+r()*2.5,0,TAU);c.fill();}c.restore();};
// К5 · ни работы · ни лучшего друга · ни денег — три вещи в мусоре
DV.sc[5]=(c,u,S,tp)=>{const seg=u<.8?0:u<1.9?1:2,su=seg===0?u:seg===1?u-.8:u-1.9,slide=(seg===0?0:seg===1?1:2)*1080+(su<.14?-(1-c1out(su/.14))*1080*.6:0);
  K16.blur(c,g=>{g.fillStyle='#0b0c0e';g.fillRect(0,0,W,H);g.save();g.translate(-slide*.25,0);K16.bags(g,tp,21,200,1900,30,{lit:1,white:1});g.restore();K16.beacon(g,tp,.2,960);},7,.8);
  c.save();c.translate(seg===0?600:540,980);c.rotate(-.04);const sw=c1out(c1cl(su/.16)),dx=(1-sw)*-600;c.translate(dx,0);
  if(seg===0){c.rotate(-.12+.02*su);c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.ellipse(20,40,300,190,0,0,TAU);c.fill();
    c.save();c.rotate(.42);c.fillStyle='#2050a8';c.fillRect(-940,-28,680,56);for(let i=0;i<3;i++)txt(c,'МЕГАПОЛИС',-860+i*220,1,{font:'800 26px Man',fill:'rgba(255,255,255,.85)',ls:3});c.restore();
    c.fillStyle='#f4f4f1';rr(c,-280,-175,560,350,28);c.fill();c.fillStyle='#1f4fa6';c.beginPath();c.arc(-200,-95,46,0,TAU);c.fill();txt(c,'М',-200,-93,{font:'900 56px Mont',fill:'#fff'});
    txt(c,'МЕГАПОЛИС',-135,-108,{font:'900 46px Mont',fill:'#1f4fa6',align:'left'});txt(c,'БАНК',-135,-62,{font:'700 26px Man',fill:'#4a5a78',align:'left',ls:6});
    txt(c,'ПРОПУСК № 0451',-240,40,{font:'800 40px Man',fill:'#1d2430',align:'left'});c.fillStyle='#2b2f36';c.fillRect(-280,95,560,46);
    c.strokeStyle='rgba(40,40,40,.7)';c.lineWidth=3;c.beginPath();c.moveTo(-120,-175);c.lineTo(-60,-60);c.lineTo(-90,40);c.lineTo(10,175);c.stroke();
    K16.bag(c,250,-120,260,'#141619',9,0);}
  else if(seg===1){phone4s16(c,0,-20,520,.1,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);const sb=K16.ios(x,w,h,{op:'МТС',time:'05:47',bat:.09});
      x.fillStyle=lg(x,0,sb,0,sb+h*.08,[[0,'#b8c4d6'],[1,'#6e84a6']]);x.fillRect(0,sb,w,h*.08);txt(x,'Недавние',w/2,sb+h*.04,{font:`700 ${h*.032|0}px Man`,fill:'#fff'});
      const rows=[['03','сегодня','#1d2430'],['Вадим (6)','сегодня','#1d2430'],['Вадим (4)','вчера','#1d2430'],['Вадим','вчера','#1d2430'],['Мама','пн','#1d2430']];
      rows.forEach((r,i)=>{const y=sb+h*.08+i*h*.1;x.fillStyle=i%2?'#fff':'#fbfbfd';x.fillRect(0,y,w,h*.1);x.fillStyle='#d6d9de';x.fillRect(0,y+h*.1-1,w,1);
        txt(x,r[0],w*.07,y+h*.05,{font:`700 ${h*.036|0}px Man`,fill:r[2],align:'left'});txt(x,r[1],w*.93,y+h*.05,{font:`500 ${h*.026|0}px Man`,fill:'#2f6fd6',align:'right'});});
      x.fillStyle=lg(x,0,h*.9,0,h,[[0,'#3a3d42'],[1,'#151618']]);x.fillRect(0,h*.9,w,h*.1);
      if(su>.75){x.fillStyle=`rgba(0,0,0,${c1cl((su-.75)/.3)})`;x.fillRect(0,0,w,h);}});}
  else{c.rotate(.06);c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(10,60,360,220,0,0,TAU);c.fill();
    for(const s of [-1,1]){c.fillStyle=lg(c,0,-170,0,170,[[0,'#6b4127'],[1,'#3a2212']]);rr(c,s<0?-340:10,-170,330,340,18);c.fill();c.setLineDash([10,8]);c.strokeStyle='rgba(230,200,160,.55)';c.lineWidth=3;rr(c,(s<0?-340:10)+14,-156,302,312,12);c.stroke();c.setLineDash([]);}
    for(let i=0;i<4;i++){c.fillStyle='rgba(0,0,0,.25)';rr(c,30,-140+i*70,270,52,8);c.fill();c.strokeStyle='rgba(255,220,180,.25)';c.lineWidth=2;c.beginPath();c.moveTo(34,-140+i*70+6);c.lineTo(296,-140+i*70+6);c.stroke();}
    c.fillStyle='rgba(0,0,0,.3)';rr(c,-320,-150,290,300,10);c.fill();
    if(su>.2){const k=c1cl((su-.2)/.35),cx=lp(-120,60,k),cy=lp(-40,250,k*k);c.save();c.translate(cx,cy);c.scale(1,k>.95?.35:Math.max(.35,Math.abs(Math.cos(k*9))));c.fillStyle=rg(c,-10,-10,0,0,0,46,[[0,'#f0e3b0'],[1,'#a88c3c']]);c.beginPath();c.arc(0,0,46,0,TAU);c.fill();txt(c,'10',0,2,{font:'800 34px Man',fill:'#6b5520'});c.restore();}}
  c.restore();K16.beacon(c,tp,.18,980);};
// К6 · «А ведь ещё недавно…» — перемотка: кадры ролика задом наперёд, в конце веки закрываются
DV.sc[6]=(c,u,S,tp)=>{const R=[[58,1.6],[40,.9],[32,.6],[17,.4],[13,.6],[7,1.2]];
  if(u<.3){DV.sc[5](c,2.55,DV.shots[DV.byK(5)],tp-u);c.save();c.globalAlpha=.5*c1cl(u/.3);c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}
  else if(u<1.8){const j=Math.min(5,Math.floor((u-.3)/.25)),[k,lu]=R[j],i=DV.byK(k),Sh=DV.shots[i],x=DV.buf(3),fu=lu-((u-.3)%.25)*2.2;
    DV.shot(x,i,Sh.a+Math.max(0,fu));c.save();const z=1.04+.03*Math.sin(u*50);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.filter='saturate(.55) contrast(1.15) brightness(.9)';c.drawImage(x.canvas,0,0);c.filter='none';c.restore();}
  else{c.fillStyle='#000';c.fillRect(0,0,W,H);}
  const r=rng(Math.floor(tp*30));c.save();for(let i=0;i<5;i++){c.fillStyle=`rgba(255,255,255,${.04+.08*r()})`;c.fillRect(0,r()*H,W,2+r()*30);}c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,r()*H,W,14);c.restore();
  if(u>1.55)c3lids(c,1-c1cl((u-1.55)/.3));};
/* ================= 01 · ВСЕ ХОТЯТ ================= */
// К7 · переговорная (глава 01 v3: все трое толкают бумаги)
DV.sc[7]=(c,u,S,tp)=>DV.ch1(c,'meet',.9+u);DV.tr[7]=['lids'];
// К8 · айфон на стеклянном столе: три уведомления
K16.lock=(t0,u)=>(x,w,h)=>{x.fillStyle=lg(x,0,0,0,h,[[0,'#0b1a33'],[.6,'#1c2f52'],[1,'#0a1222']]);x.fillRect(0,0,w,h);
  for(let i=0;i<9;i++){const r=rng(i+4);x.fillStyle=`rgba(150,190,255,${.08+.08*r()})`;x.beginPath();x.arc(r()*w,h*(.5+.5*r()),w*(.05+.1*r()),0,TAU);x.fill();}
  K16.ios(x,w,h,{time:'09:14',bat:.82,bar:'rgba(0,0,0,.35)'});x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,h*.035,w,h*.17);
  txt(x,'09:14',w/2,h*.1,{font:`300 ${h*.1|0}px Man`,fill:'#fff'});txt(x,'среда, 11 апреля',w/2,h*.175,{font:`600 ${h*.03|0}px Man`,fill:'#e8eef8'});
  const N=[['Шеф','Зайди ко мне. Срочно'],['Миша','Брат, есть тема'],['Вадим','Вечером в VIP?']];
  N.forEach(([a,b],i)=>{const k=c1out(c1cl((u-.15-i*.5)/.22));if(k<=0)return;const y=h*.26+i*h*.13-(1-k)*h*.06;x.save();x.globalAlpha=k;x.fillStyle='rgba(10,14,22,.78)';rr(x,w*.05,y,w*.9,h*.115,w*.04);x.fill();
    x.fillStyle=lg(x,0,y+h*.02,0,y+h*.07,[[0,'#86e06a'],[1,'#2fa82a']]);rr(x,w*.09,y+h*.02,w*.11,w*.11,w*.025);x.fill();x.fillStyle='#fff';x.beginPath();x.ellipse(w*.145,y+h*.02+w*.05,w*.035,w*.026,0,0,TAU);x.fill();
    txt(x,a,w*.25,y+h*.038,{font:`800 ${h*.03|0}px Man`,fill:'#fff',align:'left'});txt(x,b,w*.25,y+h*.078,{font:`500 ${h*.027|0}px Man`,fill:'#dfe6f2',align:'left'});txt(x,'сейчас',w*.9,y+h*.038,{font:`500 ${h*.022|0}px Man`,fill:'#9fb0c8',align:'right'});x.restore();});
  x.fillStyle='rgba(0,0,0,.45)';x.fillRect(0,h*.86,w,h*.14);x.fillStyle='rgba(255,255,255,.16)';rr(x,w*.08,h*.895,w*.84,h*.07,h*.02);x.fill();txt(x,'разблокируйте',w*.55,h*.93,{font:`500 ${h*.026|0}px Man`,fill:'rgba(255,255,255,.7)'});};
DV.sc[8]=(c,u,S,tp)=>{K16.blur(c,g=>DV.ch1(g,'meet',2.6+u*.3),16,.55);c.fillStyle='rgba(8,12,18,.35)';c.fillRect(0,0,W,H);
  const vib=[.15,.65,1.15].some(a=>u>a&&u<a+.25)?5:0;c.save();K16.push(c,u/2,1,1.05,540,980);
  c.fillStyle='rgba(0,0,0,.5)';c.filter='blur(18px)';c.beginPath();c.ellipse(560,1060,330,560,-.17,0,TAU);c.fill();c.filter='none';
  phone4s16(c,540+vib*Math.sin(tp*80),990+u*4,560,-.17+vib*.002*Math.sin(tp*70),K16.lock(0,u));c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,0,W,H,[[0,'rgba(120,170,230,.12)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(120,170,230,.06)']]);c.fillRect(0,0,W,H);c.restore();};
// К9 · анкета «Мегаполиса»: камера скачет по полям, ручка обводит «29», маркер подчёркивает нули
K16.anketa=()=>K16.paperBuf('anketa',1000,1414,(x,w,h)=>{x.fillStyle='#f7f5ef';x.fillRect(0,0,w,h);
  x.fillStyle='#1f4fa6';x.beginPath();x.arc(90,90,44,0,TAU);x.fill();txt(x,'М',90,92,{font:'900 54px Mont',fill:'#fff'});txt(x,'МЕГАПОЛИС',150,74,{font:'900 44px Mont',fill:'#1f4fa6',align:'left'});txt(x,'БАНК',150,114,{font:'700 22px Man',fill:'#4a5a78',align:'left',ls:6});
  txt(x,'АНКЕТА СОТРУДНИКА',w/2,210,{font:'900 40px Mont',fill:'#1d2430'});txt(x,'КРЕДИТНЫЙ ДЕПАРТАМЕНТ',w/2,258,{font:'700 24px Man',fill:'#5a6474',ls:4});
  const F=[['Фамилия, имя',''],['Возраст','29'],['Отдел','кредитный, корп. клиенты'],['Стаж в банке','6 лет'],['Годовой доход','свыше € 100 000'],['Семейное положение','холост'],['Подпись','']];
  F.forEach(([a,b],i)=>{const y=340+i*150;x.strokeStyle='#9aa3b0';x.lineWidth=2;x.strokeRect(60,y,w-120,120);x.fillStyle='#eef0f3';x.fillRect(60,y,300,120);
    txt(x,a,80,y+60,{font:'700 28px Man',fill:'#3a4454',align:'left'});if(b)txt(x,b,390,y+64,{font:'700 54px Cav',fill:'#1a3f9e',align:'left'});});
  for(let i=0;i<9;i++){x.fillStyle='rgba(40,50,70,.18)';x.fillRect(60,1420-120+i*0,0,0);}
  x.fillStyle='rgba(60,70,90,.25)';for(let i=0;i<5;i++)x.fillRect(80,1400-60+i*0,0,0);});
DV.sc[9]=(c,u,S,tp)=>{const P=K16.anketa(),ph=u<1.1?0:1,k=ph?c1out(c1cl((u-1.1)/.18)):0,fy=lp(340+150+60,340+4*150+60,k),z=2.05;
  c.fillStyle='#0d1015';c.fillRect(0,0,W,H);const drawP=(g)=>{g.save();g.translate(540,900);g.scale(z,z);g.rotate(-.04);g.translate(-500,-fy);
    g.fillStyle='rgba(0,0,0,.5)';g.fillRect(14,20,1000,1414);g.drawImage(P,0,0);g.fillStyle='rgba(255,255,255,.08)';g.beginPath();g.moveTo(0,0);g.lineTo(700,0);g.lineTo(0,900);g.closePath();g.fill();
    // ручка обводит «29»
    const ck=c1cl((u-.4)/.55);if(ck>0){g.strokeStyle='#d0262a';g.lineWidth=7;g.lineCap='round';g.beginPath();g.ellipse(430,340+150+62,70,46,-.1,-1.2,-1.2+TAU*ck*1.05);g.stroke();}
    // маркер под нулями
    const mk0=1.3;for(let i=0;i<5;i++){const kk=c1cl((u-mk0-i*.12)/.1);if(kk<=0)continue;const x0=[598,632,690,724,758][i];g.fillStyle='rgba(255,226,40,.55)';g.fillRect(x0-14,340+4*150+86,30*kk+4,16);}
    g.restore();};
  K16.blur(c,drawP,7,.95);c.save();c.beginPath();c.rect(0,760,W,300);c.clip();drawP(c);c.restore();
  if(ph&&k<1){c.save();c.globalAlpha=.35*(1-k);c.filter='blur(14px)';drawP(c);c.restore();}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,800,300,0,800,300,900,[[0,'rgba(255,240,210,.14)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};
// К10 · шеф: подаётся вперёд, протягивает ручку, стучит по строке подписи
DV.sc[10]=(c,u,S,tp)=>DV.ch1(c,'boss',5.4+u);
// К11 · календарь «30 · ПЕНСИЯ!»
K16.cal=()=>K16.paperBuf('cal',760,820,(x,w,h)=>{x.fillStyle='#fbfaf6';x.fillRect(0,0,w,h);x.fillStyle='#c62026';x.fillRect(0,0,w,150);
  txt(x,'АПРЕЛЬ',w/2,70,{font:'900 64px Mont',fill:'#fff'});txt(x,'МЕГАПОЛИС · 2012',w/2,124,{font:'700 24px Man',fill:'rgba(255,255,255,.85)',ls:4});
  const D=['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'];D.forEach((d,i)=>txt(x,d,60+i*100,190,{font:'800 24px Man',fill:i>4?'#c62026':'#56606e'}));
  for(let d=1;d<=30;d++){const p=d+5,col=p%7,row=Math.floor(p/7),xx=60+col*100,yy=250+row*100;txt(x,String(d),xx,yy,{font:'700 40px Man',fill:col>4?'#c62026':'#20262e'});
    if(d<20){x.strokeStyle='rgba(30,30,30,.65)';x.lineWidth=4;x.beginPath();x.moveTo(xx-24,yy-22);x.lineTo(xx+24,yy+22);x.moveTo(xx+24,yy-22);x.lineTo(xx-24,yy+22);x.stroke();}}});
DV.sc[11]=(c,u,S,tp)=>{K16.blur(c,g=>DV.ch1(g,'boss',6.6+u*.5),14,.6);c.fillStyle='rgba(6,8,10,.35)';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,180,520,0,180,520,520,[[0,'rgba(120,230,170,.22)'],[.4,'rgba(255,200,120,.12)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const P=K16.cal(),k=c1io(c1cl(u/1.6)),z=lp(1.05,1.75,k);c.save();c.translate(540,1000);c.scale(z,z);c.translate(-lp(380,560,k),-lp(420,650,k));
  c.fillStyle='rgba(0,0,0,.45)';c.fillRect(18,30,760,820);c.drawImage(P,0,0);for(let i=0;i<14;i++){c.strokeStyle='#8d939b';c.lineWidth=5;c.beginPath();c.ellipse(40+i*52,0,12,20,0,Math.PI*.9,Math.PI*2.1);c.stroke();}
  const ck=c1cl((u-.15)/.5),fl=.8+.2*Math.sin(u*14);const xx=60+(35%7)*100,yy=250+Math.floor(35/7)*100;c.strokeStyle=`rgba(208,38,42,${fl})`;c.lineWidth=7;c.lineCap='round';c.beginPath();c.ellipse(xx,yy,44,40,0,-1.4,-1.4+TAU*ck);c.stroke();
  txt(c,'ПЕНСИЯ!',xx-40,yy+70,{font:'700 48px Cav',fill:'#c62026',a:c1cl((u-.4)/.3)});c.restore();};
// К13 · подпись не глядя, веки закрываются
DV.sc[13]=(c,u,S,tp)=>{DV.ch1(c,'doc',8.6+u*1.05);if(u>.95)c3lids(c,1-c1io(c1cl((u-.95)/.45)));};
// К14 · ночная Тверская → двери клуба в плёнке, неон «MISHA» не горит
K16.door=(c,t,u)=>{c.fillStyle='#0b0b10';c.fillRect(0,0,W,H);
  for(let i=0;i<9;i++){c.fillStyle=i%2?'#15141b':'#121118';c.fillRect(0,i*220,W,220);}
  c.fillStyle='#050507';c.fillRect(250,700,580,1220);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,1300,0,540,1300,520,[[0,'rgba(255,220,160,.45)'],[1,'rgba(0,0,0,0)']]);c.fillRect(250,700,580,1220);c.restore();
  for(let i=0;i<9;i++){const x=262+i*64,sw=12*Math.sin(t*2.2+i*1.3);c.fillStyle=`rgba(200,215,230,${.1+.05*(i%3)})`;c.beginPath();c.moveTo(x,700);c.lineTo(x+60,700);c.lineTo(x+60+sw,1920);c.lineTo(x+sw,1920);c.closePath();c.fill();
    c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=2;c.beginPath();c.moveTo(x+30,700);c.lineTo(x+30+sw,1920);c.stroke();}
  const L='MISHA',fl=Math.random?0:0;c.save();c.font='italic 900 190px Mont';c.textAlign='center';c.lineWidth=10;c.strokeStyle='#3b2d36';c.strokeText(L,540,520);
  const on=(Math.sin(t*37)>.92)?.5:0;c.strokeStyle=`rgba(255,90,170,${.12+on})`;c.lineWidth=5;c.strokeText(L,540,520);c.restore();
  c.fillStyle='#2a2a30';for(const x of [300,780])c.fillRect(x,600,12,110);};
DV.sc[14]=(c,u,S,tp)=>{if(u<.62){const k=u/.62,z=lp(0,5200,c1io(k));P11.tver(c,tp,{E:[1050,-175,z],T:[lp(200,1600,c1cl((k-.5)/.5)),-1500,16000+z]});K16.snow(c,tp,90,3,.6,120);}
  else{const k=c1cl((u-.62)/.38);c.save();K16.push(c,k,1.15,1.6,540,1100);K16.door(c,tp,u);c.restore();}};
DV.tr[15]=['dive',[540,1200]];
// К15 · Миша у входа: наклоняется, машет «давай» (глава 01 v3)
DV.sc[15]=(c,u,S,tp)=>DV.ch1(c,'misha',12.2+u);
// К16–К17 · клуб битком → рубильник → пусто (v13)
DV.sc[16]=(c,u,S,tp)=>{c.save();D13.shot(c,'full',u,1.34,tp);c.restore();c.setTransform(1,0,0,1,0,0);};
DV.sc[17]=(c,u,S,tp)=>{c.save();D13.shot(c,'full',Math.min(1.33,.9+u),1.34,tp);c.restore();c.setTransform(1,0,0,1,0,0);
  if(u>.25){const k=c1out(c1cl((u-.25)/.2));c.save();c.translate(780,560);c.rotate(.05);c.globalAlpha=k;c.fillStyle='#b99b72';c.fillRect(-170,-70,340,140);c.strokeStyle='rgba(60,40,20,.5)';c.lineWidth=3;c.strokeRect(-170,-70,340,140);
    txt(c,'ДО ОТКРЫТИЯ',0,-22,{font:'700 46px Cav',fill:'#1d1d22'});txt(c,'30 ДНЕЙ',0,34,{font:'700 60px Cav',fill:'#b3121b'});c.restore();}};
DV.tr[16]=['hard'];DV.tr[17]=['hard'];
// К18–К19 · касса: ящик пустой, счётчик бежит до −600 000 $, монета кружится (глава 01 v3)
DV.sc[18]=(c,u,S,tp)=>DV.ch1(c,'till',14.0+u*1.15);
DV.sc[19]=(c,u,S,tp)=>DV.ch1(c,'till',14.0+1.2*1.15+u*1.1);DV.tr[19]=['hard'];
// К20 · Вадим: крутит стакан, поднимает его прямо в камеру (глава 01 v3)
DV.sc[20]=(c,u,S,tp)=>DV.ch1(c,'vadim',16.8+u);
// К21 · переводы по 300 000 $ (айфон 4S, v15)
DV.sc[21]=(c,u,S,tp)=>DV.ch1(c,'transfer',19.4+u*.9);
// К22 · три луча: шеф, Миша, Вадим — тройка ролика (вернётся в К44, К56, К65)
DV.beams=(c,u,tp,o={})=>{const red=o.red||0,off=o.off||[0,0,0],step=o.step||0;c.fillStyle='#040406';c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,1300,0,H,[[0,'#08080b'],[1,'#121218']]);c.fillRect(0,1300,W,620);
  const tx=lp(60,-60,c1io(c1cl(u/(o.d||1.1))));c.save();c.translate(tx,0);
  const P=[[220,'#ffcf8a','boss',1.28],[540,'#ff5aa8','misha',1],[860,'#d7e4f2','vadim',.88]];
  P.forEach(([x,col,who,wd],i)=>{const on=1-off[i];if(on<=0)return;const cc=red?'#ff2a2a':col,fl=off[i]>0&&off[i]<1?(Math.sin(tp*60)>0?1:.2):1;c.save();c.globalAlpha=on*fl;
    K16.beam(c,tp,x,-40,1460,40,230,cc,.42,i+3);const y=1420+step*90,h=820+step*40;
    c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(x,y+6,170,26,0,0,TAU);c.fill();
    pers3(c,x,y,h,{w:wd,rim:cc,sd:i===0?-1:1,ra:.8,up:who==='misha'?[-.4]:who==='vadim'?[.55]:null});
    if(who==='misha'){c.fillStyle='rgba(240,240,245,.85)';c.beginPath();c.moveTo(x-34,y-h*.83);c.lineTo(x+34,y-h*.83);c.lineTo(x+12,y-h*.62);c.lineTo(x-12,y-h*.62);c.closePath();c.fill();}
    if(who==='boss'){c.fillStyle='#2a2420';c.fillRect(x-130,y-h*.62,90,120);c.strokeStyle=rgba(cc,.8);c.lineWidth=3;c.strokeRect(x-130,y-h*.62,90,120);}
    if(who==='vadim'){const gx=x+(120+80*.55)*h/1000,gy=y-(1080+180*.55)*h/1000;c.fillStyle=rgba(cc,.6);c.fillRect(gx-22,gy-50,44,56);c.fillStyle='rgba(200,140,60,.8)';c.fillRect(gx-20,gy-20,40,24);}
    c.restore();});c.restore();};
DV.sc[22]=(c,u,S,tp)=>DV.beams(c,u,tp,{d:1.1});
// К23 · карта касается терминала — «ОДОБРЕНО», чек ползёт; веки закрываются (глава 01 v3)
DV.sc[23]=(c,u,S,tp)=>{DV.ch1(c,'card',21.6+u*.66);if(u>1.3)c3lids(c,1-c1io(c1cl((u-1.3)/.45)));};
