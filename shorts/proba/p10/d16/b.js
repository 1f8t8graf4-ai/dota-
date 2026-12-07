"use strict";
/* «Духless» v16 — глава 02 «Ничего не нужно» (К24–К43): Юля, больница, вокзал. План — dlx8/сценарий-v16-06.12.md. */
DV.f10=(c,f,tp,u,o)=>{c.save();try{f(c,tp,u,o);}finally{c.restore();c.setTransform(1,0,0,1,0,0);}};
/* ночная улица: фонари вглубь, снег */
K16.street=(c,tp,o={})=>{const vx=o.vx??540,vy=o.vy??820;c.fillStyle=lg(c,0,0,0,H,[[0,'#04060c'],[.45,'#0b1020'],[1,'#07080c']]);c.fillRect(0,0,W,H);
  for(const sd of [-1,1]){c.fillStyle='#090b12';c.beginPath();c.moveTo(540+sd*560,0);c.lineTo(vx+sd*40,vy-120);c.lineTo(vx+sd*40,vy+40);c.lineTo(540+sd*560,H);c.closePath();c.fill();
    for(let i=0;i<10;i++){const k=1-i/10,x=lp(vx+sd*40,540+sd*520,k),y0=lp(vy-110,40,k),y1=lp(vy+20,1500,k);for(let j=0;j<5;j++){const yy=lp(y0,y1,(j+.5)/6),on=(i*7+j*3+(sd>0?1:0))%4!==0;if(on){c.fillStyle=`rgba(255,${190+20*((i+j)%3)},120,${.25+.4*k})`;c.fillRect(x-sd*20*k,yy,26*k+3,34*k+3);}}}}
  c.fillStyle=lg(c,0,vy,0,H,[[0,'#151a24'],[1,'#2a2f3a']]);c.beginPath();c.moveTo(vx-30,vy+30);c.lineTo(vx+30,vy+30);c.lineTo(1300,H);c.lineTo(-220,H);c.closePath();c.fill();
  for(let i=0;i<7;i++){const k=Math.pow(.62,i),x=lp(vx,o.lx??170,k),y=lp(vy+20,1700,k),h=900*k;c.strokeStyle='#14161c';c.lineWidth=Math.max(1,14*k);c.beginPath();c.moveTo(x,y);c.lineTo(x,y-h);c.lineTo(x+60*k,y-h);c.stroke();
    c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x+60*k,y-h,0,x+60*k,y-h,260*k+20,[[0,'rgba(255,214,150,.9)'],[.2,'rgba(255,190,110,.35)'],[1,'rgba(255,190,110,0)']]);c.fillRect(x-300,y-h-300,700,700);
    c.fillStyle=rg(c,x+60*k,y,0,x+60*k,y,420*k+20,[[0,'rgba(255,200,140,.35)'],[1,'rgba(255,200,140,0)']]);c.fillRect(x-500,y-200,1100,400);c.restore();}};
// К24 · Юля под фонарём, банка краски, капля падает в снег
DV.sc[24]=(c,u,S,tp)=>{c.save();K16.push(c,u/2.6,1,1.06,560,1300);K16.street(c,tp,{lx:330});
  const hx=600,hy=1560;c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.ellipse(hx,hy+6,170,26,0,0,TAU);c.fill();
  K16.persF(c,hx,hy,820,{rim:'#ffd9a0',sd:1,flip:u>.6?1:0});const shk=u>1.2&&u<1.6?8*Math.sin(tp*50):0,cx=hx+150+shk,cy=hy-330;
  c.strokeStyle='#0b0b0d';c.lineWidth=5;c.beginPath();c.arc(cx,cy-46,34,Math.PI,0);c.stroke();c.fillStyle=lg(c,cx-34,0,cx+34,0,[[0,'#3c3f45'],[.5,'#9aa0a8'],[1,'#2c2f35']]);c.fillRect(cx-34,cy-46,68,84);
  c.fillStyle='#c4141c';c.fillRect(cx-34,cy-46,68,16);c.beginPath();c.moveTo(cx+20,cy-30);c.quadraticCurveTo(cx+26,cy,cx+22,cy+20);c.lineTo(cx+16,cy-30);c.fill();
  const dk=c1cl((u-1.6)/.4);if(dk>0&&dk<1){c.fillStyle='#d1161e';c.beginPath();c.ellipse(cx+22,lp(cy+40,hy,dk*dk),7,11,0,0,TAU);c.fill();}
  if(u>2.0){c.fillStyle='#b0121a';c.beginPath();c.ellipse(cx+22,hy,lp(4,16,c1cl((u-2)/.2)),5,0,0,TAU);c.fill();}
  K16.snow(c,tp,110,9,.75,70);c.restore();};
// К25 · страница Юли на айфоне 4S: «19 лет»
DV.sc[25]=(c,u,S,tp)=>{K16.blur(c,g=>K16.street(g,tp,{lx:330}),12,.5);c.save();K16.push(c,u/.9,1,1.06,540,880);
  phone4s16(c,540,940,640,-.05,(x,w,h)=>{x.fillStyle='#edf0f4';x.fillRect(0,0,w,h);const sb=K16.ios(x,w,h,{time:'23:12',bat:.6});
    x.fillStyle='#46689a';x.fillRect(0,sb,w,h*.08);txt(x,'Юлия',w/2,sb+h*.04,{font:`700 ${h*.032|0}px Man`,fill:'#fff'});
    x.fillStyle='#fff';x.fillRect(0,sb+h*.08,w,h*.32);x.fillStyle='#22262c';rr(x,w*.06,sb+h*.11,w*.3,w*.3,10);x.fill();
    x.strokeStyle='#e9e9e9';x.lineWidth=w*.025;x.lineCap='round';const ax=w*.21,ay=sb+h*.11+w*.15;x.beginPath();x.moveTo(ax-w*.05,ay+w*.08);x.lineTo(ax-w*.05,ay-w*.02);x.lineTo(ax+w*.05,ay-w*.02);x.lineTo(ax+w*.05,ay+w*.08);x.stroke();x.fillStyle='#e23b4b';x.beginPath();x.arc(ax,ay-w*.07,w*.035,0,TAU);x.fill();
    txt(x,'Юлия',w*.42,sb+h*.14,{font:`800 ${h*.036|0}px Man`,fill:'#1d2430',align:'left'});
    const hy=sb+h*.2;const mk=c1cl((u-.35)/.3);x.fillStyle='rgba(255,224,40,.7)';x.fillRect(w*.41,hy-h*.022,w*.38*mk,h*.044);txt(x,'19 лет, Москва',w*.42,hy,{font:`700 ${h*.03|0}px Man`,fill:'#2f3640',align:'left'});
    txt(x,'«Мир можно сделать лучше»',w*.42,sb+h*.26,{font:`italic 500 ${h*.024|0}px Man`,fill:'#5a6474',align:'left'});
    for(let i=0;i<4;i++){x.fillStyle='#fff';x.fillRect(0,sb+h*.42+i*h*.1,w,h*.095);x.fillStyle='#c7ccd4';x.fillRect(w*.06,sb+h*.45+i*h*.1,w*.5,h*.016);x.fillRect(w*.06,sb+h*.48+i*h*.1,w*.7,h*.012);}});c.restore();};
// К26 · дама в белой шубе со спины: брызги алой краски, капли стекают по ворсу
DV.sc[26]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#2a1a10'],[1,'#120b07']]);c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';const r0=rng(4);for(let i=0;i<22;i++){c.fillStyle=`rgba(255,${180+60*r0()|0},120,${.1+.12*r0()})`;c.beginPath();c.arc(r0()*W,r0()*900+100,30+70*r0(),0,TAU);c.fill();}c.restore();
  c.fillStyle='#f3efe8';c.fillRect(0,1640,W,280);const hit=u>.5,sh=hit&&u<1.9?0:0,jump=u>1.85?-26*Math.sin(c1cl((u-1.85)/.3)*Math.PI):0;
  c.save();K16.push(c,u/2.4,1,1.05,560,1000);c.translate(0,jump);
  // шея, ухо с серьгой, светлый пучок
  c.fillStyle='#e7bfa0';c.beginPath();c.moveTo(330,560);c.lineTo(470,560);c.lineTo(500,820);c.lineTo(310,820);c.closePath();c.fill();c.fillStyle='rgba(120,70,50,.25)';c.fillRect(310,700,190,120);
  c.fillStyle='#d9b26a';c.beginPath();c.ellipse(390,420,150,170,.1,0,TAU);c.fill();c.beginPath();c.ellipse(420,250,90,80,0,0,TAU);c.fill();c.strokeStyle='rgba(150,110,50,.6)';c.lineWidth=5;for(let i=0;i<7;i++){c.beginPath();c.arc(390,420,60+i*12,-2.6,-1.2);c.stroke();}
  c.fillStyle='#e0b394';c.beginPath();c.ellipse(500,560,26,40,.2,0,TAU);c.fill();c.fillStyle='#e8c14e';c.beginPath();c.arc(508,620,14,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(504,616,4,0,TAU);c.fill();
  // шуба: ворс слоями
  const coat=new Path2D();coat.moveTo(60,1920);coat.bezierCurveTo(40,1300,120,860,320,760);coat.bezierCurveTo(480,690,700,720,900,800);coat.bezierCurveTo(1100,880,1180,1100,1200,1920);coat.closePath();
  c.fillStyle='#ece9e3';c.fill(coat);c.save();c.clip(coat);const r=rng(8);for(let i=0;i<1100;i++){const x=40+r()*1160,y=680+r()*1240,L=40+r()*70,a=1.25+r()*.6;c.strokeStyle=r()<.55?'rgba(255,255,255,.6)':'rgba(165,160,152,.4)';c.lineWidth=2+r()*3;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+L*.25,y+L*.5,x+Math.cos(a)*L*.4,y+L);c.stroke();}
  c.fillStyle='rgba(90,80,70,.18)';c.fillRect(0,1500,W,420);
  // краска: брызги, потёки
  if(hit){const k=c1out(c1cl((u-.5)/.35)),R=rng(41);c.fillStyle='#c00d17';c.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,rr=(170+90*R())*k*(i%2?1:.8);c.lineTo(640+Math.cos(a)*rr*1.25,940+Math.sin(a)*rr*.8);}c.closePath();c.fill();
    for(let i=0;i<16;i++){const a=R()*TAU,d=(220+260*R())*k;c.beginPath();c.ellipse(640+Math.cos(a)*d*1.2,940+Math.sin(a)*d*.75,8+16*R(),6+10*R(),a,0,TAU);c.fill();}
    const dk=c1cl((u-.85)/1.3);for(let i=0;i<8;i++){const x=520+i*36+R()*20,y0=980+R()*80,L=dk*(160+220*R());c.strokeStyle='#b00b14';c.lineWidth=10+8*R();c.lineCap='round';c.beginPath();c.moveTo(x,y0);c.quadraticCurveTo(x+6,y0+L*.5,x+2,y0+L);c.stroke();c.fillStyle='#b00b14';c.beginPath();c.arc(x+2,y0+L,9,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(x-3,y0+L*.4,3,9,0,0,TAU);c.fill();}
    c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(600,900,40,12,-.4,0,TAU);c.fill();}
  c.restore();c.restore();
  // летящая волна краски до удара
  if(u>.3&&u<.6){const k=c1cl((u-.3)/.25);c.fillStyle='#c80e18';c.beginPath();c.moveTo(lp(-80,500,k),lp(700,880,k));c.quadraticCurveTo(lp(100,600,k),lp(560,820,k),lp(240,760,k),lp(620,920,k));c.quadraticCurveTo(lp(60,560,k),lp(760,980,k),lp(-80,500,k),lp(760,920,k));c.fill();}
  if(u>1.2){for(let i=0;i<6;i++){const rr=rng(i+60),x=200+rr()*700,y=1700+rr()*160;c.fillStyle='#b50c15';c.beginPath();c.ellipse(x,y,c1cl((u-1.2)/.3)*(14+18*rr()),6+7*rr(),0,0,TAU);c.fill();}}
  if(u<.6){const hk=c1cl(u/.4);K16.blur(c,g=>{g.fillStyle='#0a0708';g.save();g.translate(lp(-300,0,hk),520);g.rotate(lp(-.3,.8,c1cl((u-.25)/.25)));g.fillRect(-300,-40,320,80);g.fillStyle='#3d4148';g.fillRect(20,-70,110,140);g.restore();},6,1);}
  K16.blur(c,g=>{g.fillStyle='rgba(220,230,240,.22)';g.beginPath();g.moveTo(900,1000);g.lineTo(1140,980);g.lineTo(1120,1920);g.lineTo(900,1920);g.closePath();g.fill();g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=8;g.stroke();},18,1);};
// К27 · бар «Квартал 44»: из-за плеча — Юля в профиль в розовом неоне
K16.bar44=(c,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#120a14'],[1,'#07050a']]);c.fillRect(0,0,W,H);
  c.fillStyle='#1d1f1c';c.fillRect(640,260,400,520);c.strokeStyle='#5a4126';c.lineWidth=22;c.strokeRect(640,260,400,520);
  c.save();c.globalAlpha=.8;for(let i=0;i<5;i++){c.fillStyle='rgba(235,235,230,.55)';c.fillRect(690,320+i*86,180+((i*53)%120),10);c.fillRect(690,340+i*86,120,6);}c.restore();
  c.save();c.font='italic 900 110px Mont';c.textAlign='center';c.shadowColor='#ff3fa4';c.shadowBlur=40;c.fillStyle='#ffd0ea';const fl=.9+.1*Math.sin(tp*31);c.globalAlpha=fl;c.fillText('КВАРТАЛ 44',470,200);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,380,200,0,380,200,900,[[0,'rgba(255,60,160,.45)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.fillStyle='#2a1a1a';c.fillRect(0,1350,W,600);c.fillStyle='rgba(255,90,170,.18)';c.fillRect(0,1350,W,8);};
DV.sc[27]=(c,u,S,tp)=>{c.save();K16.push(c,u/2,1,1.05,700,900);K16.bar44(c,tp);const tn=c1io(c1cl((u-.6)/.4)),nd=u>1.1?Math.sin((u-1.1)*9)*.6:0;
  K16.prof(c,760,980,1.25,{hair:'long',rim:'#ff7ac0',turn:tn*.6,nod:nd,ra:.9,flip:1});
  c.fillStyle='#e9e3d6';c.fillRect(660,1300,150,150);c.fillStyle='#c8bfae';c.fillRect(660,1300,150,26);c.strokeStyle='#e9e3d6';c.lineWidth=16;c.beginPath();c.arc(640,1370,40,Math.PI*.5,Math.PI*1.5);c.stroke();
  c.fillStyle='#08070a';c.beginPath();c.ellipse(820,1380,60,40,.3,0,TAU);c.fill();c.beginPath();c.ellipse(640,1400,60,40,-.3,0,TAU);c.fill();c.restore();
  K16.blur(c,g=>{g.fillStyle='#050406';g.beginPath();g.moveTo(-60,900);g.bezierCurveTo(140,860,320,980,380,1300);g.lineTo(420,1920);g.lineTo(-60,1920);g.closePath();g.fill();g.beginPath();g.ellipse(120,760,150,180,0,0,TAU);g.fill();},10,1);};
// К28 · меловая доска: «СЛАБЫЙ · ЖАДНЫЙ · ВЫСОКОМЕРНЫЙ» пишется само
DV.sc[28]=(c,u,S,tp)=>{const step=u<.4?0:u<.7?1:2,z=1+.08*step+.03*c1out(c1cl((u-[0,.4,.7][step])/.12));c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
  c.fillStyle='#5a4126';c.fillRect(40,260,1000,1300);c.fillStyle='#1f2420';c.fillRect(80,300,920,1220);c.fillStyle='rgba(255,255,255,.04)';for(let i=0;i<8;i++)c.fillRect(80+i*120,300,60,1220);
  const WD=[['СЛАБЫЙ',.0,560],['ЖАДНЫЙ',.4,860],['ВЫСОКОМЕРНЫЙ',.7,1160]];
  WD.forEach(([s,a,y])=>{const k=c1cl((u-a)/.32);if(k<=0)return;c.save();c.font=`700 ${s.length>8?118:150}px Cav`;const w=c.measureText(s).width;c.beginPath();c.rect(540-w/2-20,y-120,(w+40)*k,240);c.clip();
    txt(c,s,540,y,{font:`700 ${s.length>8?118:150}px Cav`,fill:'rgba(240,238,228,.92)'});c.restore();
    if(k<1){const r=rng(Math.floor(tp*30)+y);c.fillStyle='rgba(240,238,228,.6)';for(let i=0;i<10;i++){c.beginPath();c.arc(540-w/2+(w)*k+r()*30,y+40+r()*120,2+r()*3,0,TAU);c.fill();}}});
  c.restore();};DV.hide[28]=1;
// К29 · коридор больницы: Юля впереди, твои огромные клоунские ботинки
DV.sc[29]=(c,u,S,tp)=>{DV.f10(c,F10clownWalk,tp,u/1.4);if(u>1.15){const k=c1cl((u-1.15)/.25);c.save();c.globalAlpha=k;c.fillStyle='rgba(225,236,236,.0)';
  for(const [x,ph] of [[360,0],[720,.5]]){const st=Math.sin((tp*2.4+ph)*Math.PI);c.save();c.translate(x,lp(2100,1700,k)-Math.max(0,st)*40);c.fillStyle='#d4141c';c.beginPath();c.ellipse(0,0,190,90,0,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(-60,-40,70,22,-.2,0,TAU);c.fill();c.restore();}c.restore();}};
// К30 · табличка «ДЕТСКОЕ ОТДЕЛЕНИЕ», дверь в игровую распахивается
DV.sc[30]=(c,u,S,tp)=>{K16.blur(c,g=>P11.hosp(g,tp,{u:.6}),6,1);c.save();K16.push(c,u/1.6,1.05,1.12,540,900,-120*u,0);
  c.fillStyle='#e9eef0';c.fillRect(560,500,520,1100);c.fillStyle='#cdd6da';c.fillRect(560,500,16,1100);const dk=c1out(c1cl((u-.6)/.5));
  c.save();c.translate(576,500);c.transform(1-dk*.7,0,0,1,0,0);c.fillStyle='#f6f8f8';c.fillRect(0,0,480,1100);c.fillStyle='#0d1a22';c.beginPath();c.arc(240,360,90,0,TAU);c.fill();c.restore();
  if(dk>0){c.save();c.beginPath();c.rect(576+480*(1-dk*.7),500,480*dk*.7,1100);c.clip();const cols=['#f2c230','#e2473b','#3a8ee6','#55b85a'];for(let i=0;i<8;i++){c.fillStyle=cols[i%4];c.fillRect(620+(i%4)*110,1300-(i>3?120:0),100,100);}c.restore();}
  c.fillStyle='#1d58a8';rr(c,90,620,420,200,14);c.fill();c.strokeStyle='#fff';c.lineWidth=5;rr(c,104,634,392,172,10);c.stroke();txt(c,'ДЕТСКОЕ',300,690,{font:'900 56px Mont',fill:'#fff'});txt(c,'ОТДЕЛЕНИЕ',300,760,{font:'900 56px Mont',fill:'#fff'});c.restore();};
// К31 · другой клоун без головы: бабочка, мешок «РУБ.», перчатка бросает купюру
DV.sc[31]=(c,u,S,tp)=>{K16.blur(c,g=>{g.fillStyle='#f4efe4';g.fillRect(0,0,W,H);const cols=['#f2c230','#e2473b','#3a8ee6','#55b85a'];for(let i=0;i<14;i++){g.fillStyle=cols[i%4];g.fillRect((i*157)%1000,900+(i%3)*160,150,150);}},16,.95);
  c.save();K16.push(c,u/1,1,1.04,620,800);const lean=Math.sin(u*3)*6;c.translate(lean,0);
  c.fillStyle='#14161b';c.beginPath();c.moveTo(380,-40);c.bezierCurveTo(330,80,250,140,230,360);c.lineTo(200,1500);c.lineTo(1150,1500);c.lineTo(1120,300);c.bezierCurveTo(1080,120,990,60,920,-40);c.closePath();c.fill();
  c.fillStyle='#f2f2ef';c.beginPath();c.moveTo(560,-40);c.lineTo(760,-40);c.lineTo(720,520);c.lineTo(600,520);c.closePath();c.fill();
  c.fillStyle='#d1121c';c.beginPath();c.moveTo(660,130);c.lineTo(470,40);c.lineTo(450,240);c.closePath();c.fill();c.beginPath();c.moveTo(660,130);c.lineTo(850,40);c.lineTo(870,240);c.closePath();c.fill();c.beginPath();c.ellipse(660,140,46,56,0,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.25)';c.beginPath();c.ellipse(530,110,40,12,-.4,0,TAU);c.fill();
  c.fillStyle='#8a6a3e';c.beginPath();c.moveTo(900,-40);c.bezierCurveTo(1180,60,1180,520,960,640);c.bezierCurveTo(880,520,860,200,900,-40);c.fill();txt(c,'РУБ.',1010,360,{font:'900 64px Mont',fill:'#2a1d10'});
  const fk=c1cl((u-.55)/.35),ax=lp(820,600,fk),ay=lp(900,700,fk);c.strokeStyle='#14161b';c.lineWidth=110;c.lineCap='round';c.beginPath();c.moveTo(980,620);c.quadraticCurveTo(900,900,ax,ay);c.stroke();
  c.fillStyle='#f6f6f2';c.beginPath();c.ellipse(ax-30,ay,80,62,-.4,0,TAU);c.fill();c.beginPath();c.ellipse(ax+20,ay-50,26,40,.5,0,TAU);c.fill();
  if(u<.6)K16.bill(c,ax-70,ay+10,.9,-.3);c.restore();
  if(u>=.6){const k=c1cl((u-.6)/.4);K16.bill(c,lp(560,540,k),lp(700,960,k),lp(.9,4.2,k*k),-.3+k*2,{});}
  c.save();c.fillStyle='#f2d230';c.fillRect(-20,1560,520,400);c.fillStyle='#d1121c';for(let i=0;i<10;i++){c.beginPath();c.arc(30+(i%4)*130,1620+Math.floor(i/4)*120,30,0,TAU);c.fill();}c.restore();};
DV.tr[32]=['hard'];
// К32 · купюра планирует к твоему красному ботинку (v10)
DV.sc[32]=(c,u,S,tp)=>DV.f10(c,F10floor,tp,u/1.8);
// К33–К34 · клоун нагибается, спереди размытые дети (v10 — «клоун реально нагнулся»)
DV.sc[33]=(c,u,S,tp)=>DV.f10(c,F10bow,tp,c1cl(u/1.3)*.7);
DV.sc[34]=(c,u,S,tp)=>{DV.f10(c,F10bow,tp,.7+c1cl(u/1.2)*.3);};
// К35 · раковина: грим смывается в слив, нос катится (v10) → к окну
DV.sc[35]=(c,u,S,tp)=>DV.f10(c,F10sink,tp,c1cl(u/2.2),{nose:u>.9});
// К36 · Лёша на подоконнике против света (v10)
DV.sc[36]=(c,u,S,tp)=>DV.f10(c,F10lyosha,tp,c1cl(u/1.3));
// К37 · клоунский костюм на крючке, из кармана торчит 100 $
DV.sc[37]=(c,u,S,tp)=>{c.fillStyle='#dfe6e6';c.fillRect(0,0,W,H);c.fillStyle='#cfd8d8';for(let i=0;i<12;i++)c.fillRect(0,i*160,W,4);c.save();K16.push(c,u/2.7,1,1.2,640,760);
  c.fillStyle='#b9c3c4';c.fillRect(180,0,720,H);c.fillStyle='#aab4b5';c.fillRect(180,0,10,H);c.fillStyle='#9aa3a6';c.beginPath();c.arc(540,300,22,0,TAU);c.fill();
  const sw=Math.sin(u*4.2)*.06*Math.exp(-u*.5)+(u>.7?.05*Math.sin((u-.7)*7):0);c.translate(540,300);c.rotate(sw);c.translate(-540,-300);
  c.strokeStyle='#8a9396';c.lineWidth=10;c.beginPath();c.moveTo(540,300);c.lineTo(540,360);c.stroke();
  c.fillStyle='#f2c818';c.beginPath();c.moveTo(380,380);c.lineTo(700,380);c.lineTo(820,1500);c.lineTo(260,1500);c.closePath();c.fill();
  c.fillStyle='#d1121c';for(let i=0;i<22;i++){const rr=rng(i+3);c.beginPath();c.arc(330+rr()*420,440+rr()*1000,26,0,TAU);c.fill();}
  c.fillStyle='#fff';for(let i=0;i<8;i++){c.beginPath();c.ellipse(400+i*36,385,40,26,i*.5,0,TAU);c.fill();}
  c.fillStyle='#e6b410';c.fillRect(560,560,150,130);c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=3;c.strokeRect(560,560,150,130);
  K16.bill(c,630,540,.62,-.5,{crumple:1});c.fillStyle='#e6b410';c.fillRect(560,600,150,90);c.restore();};
// К38 · рисунок мелками «ЛЁША» на стене коридора
DV.sc[38]=(c,u,S,tp)=>{c.fillStyle='#d9e6e2';c.fillRect(0,0,W,H);c.fillStyle='#b9cdc7';c.fillRect(0,1200,W,720);c.save();K16.push(c,u/1.2,1,1.18,540,900,0,40);
  for(const [x,y,col] of [[60,300,'#f7f2e6'],[840,420,'#f2efe8']]){c.save();c.translate(x,y);c.rotate(.06);c.fillStyle=col;c.fillRect(0,0,240,300);c.strokeStyle='#e2473b';c.lineWidth=8;c.beginPath();c.arc(120,140,60,0,TAU);c.stroke();c.restore();}
  const lift=u<.5?Math.sin(u/.5*Math.PI)*30:0;c.save();c.translate(270,420);c.rotate(-.03);c.fillStyle='rgba(0,0,0,.18)';c.fillRect(14,16,560,720);c.fillStyle='#fbfaf6';c.beginPath();c.moveTo(0,0);c.lineTo(560,0);c.lineTo(560,720);c.lineTo(0,720-lift);c.closePath();c.fill();
  c.fillStyle='rgba(235,215,160,.85)';for(const [x,y,a] of [[-20,-10,-.6],[500,-10,.6],[500,690,-.6]]){c.save();c.translate(x+40,y+20);c.rotate(a);c.fillRect(-40,-14,80,28);c.restore();}
  c.lineCap='round';c.lineJoin='round';c.strokeStyle='#f0b52a';c.lineWidth=14;for(let i=0;i<9;i++){c.beginPath();c.moveTo(150+i*30,200);c.lineTo(130+i*36,130-((i%2)*20));c.stroke();}
  c.strokeStyle='#4a4a4a';c.lineWidth=8;c.beginPath();c.arc(280,300,120,0,TAU);c.stroke();c.fillStyle='#e2242c';c.beginPath();c.arc(280,310,34,0,TAU);c.fill();
  c.strokeStyle='#2a2a2a';c.lineWidth=7;c.beginPath();c.arc(235,265,10,0,TAU);c.stroke();c.beginPath();c.arc(325,265,10,0,TAU);c.stroke();c.strokeStyle='#e2242c';c.lineWidth=9;c.beginPath();c.arc(280,330,60,.3,Math.PI-.3);c.stroke();
  c.strokeStyle='#3a8ee6';c.lineWidth=9;c.beginPath();c.moveTo(280,420);c.lineTo(280,600);c.moveTo(280,470);c.lineTo(180,540);c.moveTo(280,470);c.lineTo(380,540);c.moveTo(280,600);c.lineTo(220,690);c.moveTo(280,600);c.lineTo(340,690);c.stroke();
  txt(c,'ЛЁША',420,650,{font:'700 84px Cav',fill:'#2a2a6a'});c.restore();c.restore();};
// К39 · Лёша уходит к светлому проёму, оглядывается, машет; свет гаснет
DV.sc[39]=(c,u,S,tp)=>{P11.hosp(c,tp,{u:.3});const z=c1cl(u/1.9),lt=1-c1cl((u-1.3)/.6);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,880,0,540,880,260,[[0,`rgba(255,255,240,${.9*lt})`],[1,'rgba(255,255,240,0)']]);c.fillRect(0,0,W,H);c.restore();
  const s=lp(1,.62,z),y=lp(1500,1180,z),ph=(tp*1.4)%1;pers3(c,540,y,560*s,{w:.78,col:'#0a1012',rim:'#ffffff',ra:.5*lt,ph:Math.sin(ph*TAU)*.3,up:u>.75&&u<1.3?[.5]:null});
  if(lt<1){c.fillStyle=`rgba(0,0,0,${.35*(1-lt)})`;c.fillRect(0,0,W,H);}};
// К40 · ночной вокзал: наезд сквозь пар, луч фар через кадр (v10)
DV.sc[40]=(c,u,S,tp)=>{DV.f10(c,F10vok,tp,c1cl(u/1.3),{pz:c1io(c1cl(u/1.3))});const k=c1cl((u-.4)/.5);if(k>0&&k<1){c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,lp(-400,1400,k)-300,0,lp(-400,1400,k)+300,0,[[0,'rgba(255,250,230,0)'],[.5,'rgba(255,250,230,.55)'],[1,'rgba(255,250,230,0)']]);c.fillRect(0,0,W,H);c.restore();}};
// К41 · Юля в профиль под фонарём, снег, пар
DV.sc[41]=(c,u,S,tp)=>{K16.blur(c,g=>DV.f10(g,F10vok,tp,.9,{pz:.9}),14,.55);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,560,300,0,560,300,700,[[0,'rgba(255,214,150,.5)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  K16.prof(c,560,1120,1.6,{hair:'long',rim:'#ffd6a0',turn:c1cl((u-.1)/.4)*.3,nod:u>1.3?Math.sin((u-1.3)*6)*.4:0,flip:1});K16.snow(c,tp,90,12,.7,60);};
// К42 · голос Макса: из-за плеча — Юля смотрит, взгляд холодеет; окна электрички плывут
DV.sc[42]=(c,u,S,tp)=>{c.fillStyle='#07080c';c.fillRect(0,0,W,H);const sp=lp(80,900,c1cl(u/2.6));c.save();for(let i=0;i<8;i++){const x=((i*330-tp*sp)%2640+2640)%2640-400;c.fillStyle='rgba(255,226,170,.75)';c.fillRect(x,520,240,380);c.fillStyle='rgba(255,226,170,.2)';c.fillRect(x-20,500,280,420);}c.restore();
  c.fillStyle='rgba(6,8,12,.45)';c.fillRect(0,0,W,H);const z=lp(1,1.08,c1io(c1cl(u/2.6)));c.save();c.translate(700,1000);c.scale(z,z);c.translate(-700,-1000);
  K16.prof(c,720,1040,1.35,{hair:'long',rim:'#ffd6a0',turn:.35,flip:1,col:'#0a0b10'});c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(120,170,255,${.12*c1cl((u-.8)/1)})`;c.fillRect(0,0,W,H);c.restore();
  K16.blur(c,g=>{g.fillStyle='#030305';g.beginPath();g.moveTo(-80,1000);g.bezierCurveTo(120,900,330,1000,400,1300);g.lineTo(460,1920);g.lineTo(-80,1920);g.closePath();g.fill();g.beginPath();g.ellipse(110,820,170,200,0,0,TAU);g.fill();},10,1);K16.snow(c,tp,60,14,.5,60);};
DV.post[42]={bloom:.2};
// К43 · Юля входит в вагон, двери съезжаются, электричка уходит; ты один на платформе
DV.sc[43]=(c,u,S,tp)=>{if(u<1.6){c.fillStyle='#0a0c10';c.fillRect(0,0,W,H);c.fillStyle='#2c6a3e';c.fillRect(0,0,W,H);c.fillStyle='#b8452e';c.fillRect(0,1280,W,90);
    const dk=c1io(c1cl((u-.9)/.5)),gap=lp(420,0,dk);c.fillStyle='rgba(255,226,170,.6)';c.fillRect(540-gap/2,300,gap,1200);if(u<1)pers3(c,560,1500,lp(900,820,u),{w:.85,col:'#0b0d10',rim:'#ffe2a8',ra:.6});
    for(const sd of [-1,1]){const x=sd<0?540-gap/2-440:540+gap/2;c.fillStyle='#3a4248';c.fillRect(x,300,440,1200);c.fillStyle='#1c2226';c.fillRect(sd<0?x+440-14:x,300,14,1200);c.fillStyle='rgba(255,226,170,.5)';c.fillRect(x+80,420,280,420);}}
  else{const k=c1cl((u-1.6)/1.4);DV.f10(c,F10vok,tp,1,{pz:lp(1,.4,k)});c.fillStyle=`rgba(4,6,10,${.25+.2*k})`;c.fillRect(0,0,W,H);pers3(c,540,1460,lp(420,300,k),{w:.95,col:'#06070a',rim:'#ffd6a0',ra:.5});}};
DV.tr[44]=['train'];
