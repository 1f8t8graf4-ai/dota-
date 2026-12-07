"use strict";
/* «Духless» v16 — правки по Супер-ТЗ Андрея и Gemini (07.12): перекрывает кадры a.js / b.js / c.js, грузится последним.
   Люди — только на риге Макса (d16/ppl.js), без «иконок» и «спичек». */
if(Q.get('pt'))PP16.test();

/* ---------- три луча (К22, К44, К56): шеф, Миша, Вадим из рига — силуэты в контровом свете ---------- */
const FX16={};
FX16.ease=(tp,a,d)=>c1io(c1cl((tp-a)/d));
// папка в руке и стакан — рисуются в слой героя (становятся частью силуэта)
FX16.folder=(g,R,Q)=>{const p=Q.pix(R.AN.hand.W),d=R.AN.hand.d,a=Math.atan2(-d[1],d[0]);g.save();g.translate(p[0],p[1]);g.rotate(a);g.fillStyle='#1a1b20';g.fillRect(-10,-52,150,104);g.fillStyle='#2a2c33';g.fillRect(-10,-52,150,10);g.restore();};
FX16.glass=(g,R,Q)=>{const p=Q.pix(R.AN.hand.W);g.save();g.translate(p[0],p[1]-18);g.fillStyle='#1c1e24';g.beginPath();g.moveTo(-26,-40);g.lineTo(26,-40);g.lineTo(22,30);g.lineTo(-22,30);g.closePath();g.fill();g.restore();};
DV.beams=(c,u,tp,o={})=>{const red=o.red||0,off=o.off||[0,0,0],step=o.step||0;c.fillStyle='#040406';c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,1300,0,H,[[0,'#08080b'],[1,'#121218']]);c.fillRect(0,1300,W,620);
  const tx=lp(70,-70,c1io(c1cl(u/(o.d||1.1))));c.save();c.translate(tx,0);
  const L=[[190,'#ffcf8a','boss',35.9],[545,'#ff5aa8','misha',36.2],[900,'#d7e4f2','vadim',36.5]];
  L.forEach(([x,col,who,t0],i)=>{const on=1-off[i];if(on<=0)return;const cc=red?'#ff2a2a':col,fl=off[i]>0&&off[i]<1?(Math.sin(tp*60)>0?1:.25):1;c.save();c.globalAlpha=on*fl;
    K16.beam(c,tp,x,-40,1470,40,240,cc,.42,i+3);
    const y=1430+step*70,h=820+step*60,ch=PP16.ch(who),s=PP16.stride(who),k=red?FX16.ease(u,.55,.3):0,hx=-k*s*.55;
    const g0=red?1:FX16.ease(tp,t0,.35),reach=red?FX16.ease(u,1.25,.4):g0;
    const P=PP16.stand(who,tp,{hx,ph:i,look:-2});
    if(k>0){P.fn=[hx-.0*s+.14*ch.lk-k*s*.45,ch.AH+.25*ch.lk*Math.sin(Math.PI*k)];P.tl=1.5+5*k;}
    if(who==='boss'){P.an={a1:lp(3,red?-10:24,reach),e:lp(11,red?40:78,reach)};if(red&&u>.95&&u<1.25)P.an={a1:lp(24,-10,c1cl((u-.95)/.3)),e:40};}
    if(who==='misha'){const wv=Math.sin(tp*9)*.5+.5;P.an={a1:lp(3,red?36:16,reach),e:red?34:lp(10,lp(112,138,wv),reach)};}
    if(who==='vadim'){P.an={a1:lp(3,red?36:14,reach),e:red?34:lp(11,104,reach)};}
    c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(x,y+6,170,26,0,0,TAU);c.fill();
    const prop=who==='boss'&&!(red&&u>1.1)?FX16.folder:who==='vadim'&&!red?FX16.glass:null;
    const R=PP16.fig(c,who,P,{x,y,h,sil:'#0c0c10',rim:cc,rimU:[.25,-1],rimW:7,prop,t:tp});
    if(who==='vadim'&&!red){const p=R.scr.hn;c.save();c.globalCompositeOperation='screen';c.fillStyle='rgba(230,150,60,.75)';c.fillRect(p[0]-20,p[1]-28,40,22);c.restore();}
    if(who==='boss'&&red&&u>1.1){const k2=c1cl((u-1.1)/.3);c.save();c.translate(lp(x-200,x-260,k2),lp(y-560,y-10,k2*k2));c.rotate(lp(0,1.3,k2));c.fillStyle='#1a1b20';c.fillRect(-75,-52,150,104);c.strokeStyle=rgba(cc,.7);c.lineWidth=3;c.strokeRect(-75,-52,150,104);c.restore();}
    c.restore();});c.restore();};

/* ---------- вокзал (К40–К43): место из pv11 без людей, Юля и Макс — из рига ---------- */
FX16.vok=(c,tp,o={})=>{const pz=o.pz??0,E3=[lp(120,150,pz),-165,lp(0,260,pz)],T3=[lp(40,140,pz),-175,1600],g=DV.buf(5);
  P11.vok(g,tp,{E:E3,T:T3,noY:true});const cam=C3(E3,T3,1100);c.drawImage(g.canvas,0,0);
  if(o.go>0){c.save();c.globalCompositeOperation='screen';for(let i=0;i<14;i++){const y=900+i*18,x=((tp*2600+i*370)%2600)-800;c.fillStyle=lg(c,x,0,x+700,0,[[0,'rgba(255,230,180,0)'],[.5,`rgba(255,230,180,${.35*o.go})`],[1,'rgba(255,230,180,0)']]);c.fillRect(x,y,700,6);}c.restore();}
  for(const p of o.people||[]){const pm=cam.P(p.x,0,p.z);if(pm[2]<=3)continue;const h=p.cm*pm[3];
    c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(pm[0],pm[1]+3,h*.16,h*.022,0,0,TAU);c.fill();
    PP16.fig(c,p.who,p.P,Object.assign({x:pm[0],y:pm[1],h,flip:p.flip,tint:['#0c1420',.42],rim:'#bcd8ff',rimU:[p.flip?-.4:.4,-1],rimW:Math.max(2,h*.012),t:tp},p.o||{}));}
  return cam;};
// голова и плечи героя крупно: голова по центру в (hx, hy), высота головы hh (px)
FX16.bust=(c,who,P,hx,hy,hh,o={})=>{const ch=PP16.ch(who),S=hh/(1.1*ch.hs),h=S*ch.top_y,y=hy+(ch.RH[1]+.5*ch.hs)*S;
  return PP16.fig(c,who,P,Object.assign({x:hx,y,h},o));};
DV.sc[40]=(c,u,S,tp)=>{const pz=c1io(c1cl(u/1.3));
  FX16.vok(c,tp,{pz,people:[{who:'max',x:70,z:620,cm:179,P:PP16.stand('max',tp,{look:-2}),flip:1},{who:'yulia',x:250,z:620,cm:169,P:PP16.stand('yulia',tp,{ph:1.3})}]});
  const k=c1cl((u-.4)/.5);if(k>0&&k<1){c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,lp(-400,1400,k)-300,0,lp(-400,1400,k)+300,0,[[0,'rgba(255,250,230,0)'],[.5,'rgba(255,250,230,.55)'],[1,'rgba(255,250,230,0)']]);c.fillRect(0,0,W,H);c.restore();}
  K16.snow(c,tp,70,11,.6,60);};
// К41 · Юля в профиль под фонарём: поднимает глаза, поправляет лямку, ветер в волосах
DV.sc[41]=(c,u,S,tp)=>{K16.blur(c,g=>FX16.vok(g,tp,{pz:.9}),14,.55);c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,420,260,0,420,260,700,[[0,'rgba(255,214,150,.5)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const look=lp(-14,4,c1io(c1cl((u-.1)/.4)));const P=PP16.stand('yulia',tp,{look,an:{a1:lp(3,22,FX16.ease(u,.7,.4)),e:lp(11,110,FX16.ease(u,.7,.4))}});
  FX16.bust(c,'yulia',P,500,760,470,{flip:1,tint:['#1a1420',.3],rim:'#ffd6a0',rimU:[-.6,-1],rimW:9,t:tp,blink:Math.max(0,1-Math.abs(u-1.6)/.08)});
  K16.snow(c,tp,90,12,.7,60);};
// К42 · голос Макса: микронаезд на Юлю, взгляд холодеет, по ней всё быстрее бегут окна уходящей электрички
DV.sc[42]=(c,u,S,tp)=>{c.fillStyle='#07080c';c.fillRect(0,0,W,H);const sp=lp(80,900,c1cl(u/2.6));c.save();for(let i=0;i<8;i++){const x=((i*330-tp*sp)%2640+2640)%2640-400;c.fillStyle='rgba(255,226,170,.75)';c.fillRect(x,420,240,420);c.fillStyle='rgba(255,226,170,.2)';c.fillRect(x-20,400,280,460);}c.restore();
  c.fillStyle='rgba(6,8,12,.5)';c.fillRect(0,0,W,H);const z=lp(1,1.08,c1io(c1cl(u/2.6)));c.save();c.translate(560,900);c.scale(z,z);c.translate(-560,-900);
  const P=PP16.stand('yulia',tp,{look:lp(0,-6,FX16.ease(u,.8,.6))});FX16.bust(c,'yulia',P,520,780,480,{flip:1,tint:['#101830',.45],rim:'#ffe2b0',rimU:[1,-.6],rimW:8,t:tp});c.restore();
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<4;i++){const x=((i*560-tp*sp*1.2)%2240+2240)%2240-500;c.fillStyle=lg(c,x,0,x+260,0,[[0,'rgba(255,230,180,0)'],[.5,`rgba(255,230,180,${.16+.1*c1cl(u/2.6)})`],[1,'rgba(255,230,180,0)']]);c.fillRect(x,300,260,1300);}c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(120,170,255,${.12*c1cl((u-.8)/1)})`;c.fillRect(0,0,W,H);c.restore();K16.snow(c,tp,60,14,.5,60);};
// К43 · Юля в вагоне, двери со стеклом съезжаются (резина, шипение), поезд уходит; ты один на платформе
DV.sc[43]=(c,u,S,tp)=>{if(u<1.6){const dk=c1io(c1cl((u-.85)/.55)),gap=lp(430,0,dk),mv=u>1.35?Math.pow((u-1.35)/.25,2)*260:0;
    c.fillStyle='#0a0c10';c.fillRect(0,0,W,H);c.save();c.translate(-mv,0);
    // салон за дверью: тёплый свет, поручень, Юля в профиль
    c.fillStyle=lg(c,0,300,0,1500,[[0,'#f3d9a6'],[1,'#b89466']]);c.fillRect(-200,300,1480,1200);c.fillStyle='rgba(120,90,50,.35)';c.fillRect(-200,560,1480,8);
    FX16.bust(c,'yulia',PP16.stand('yulia',tp,{look:-4}),560,760,300,{flip:0,tint:['#3a2a18',.25],rim:'#fff1d0',rimU:[.5,-1],rimW:5,t:tp});
    c.fillStyle='#2c6a3e';c.fillRect(-200,0,1480,300);c.fillRect(-200,1500,1480,420);c.fillStyle='#b8452e';c.fillRect(-200,1580,1480,70);
    for(const sd of [-1,1]){const x0=sd<0?540-gap/2-470:540+gap/2;c.fillStyle='#4a535a';c.fillRect(x0,300,470,1200);c.fillStyle='#1a2024';c.fillRect(sd<0?x0+470-16:x0,300,16,1200);
      c.fillStyle='rgba(20,26,30,.55)';rr(c,x0+70,380,330,560,26);c.fill();c.save();rr(c,x0+70,380,330,560,26);c.clip();c.fillStyle='rgba(255,226,170,.28)';c.fillRect(x0+70,380,330,560);
      c.fillStyle='rgba(255,255,255,.22)';c.beginPath();c.moveTo(x0+70,700);c.lineTo(x0+260,380);c.lineTo(x0+330,380);c.lineTo(x0+70,820);c.closePath();c.fill();c.restore();
      c.strokeStyle='#14181b';c.lineWidth=10;rr(c,x0+70,380,330,560,26);c.stroke();}
    c.restore();if(mv>0){c.fillStyle=`rgba(0,0,0,${c1cl(mv/260)*.4})`;c.fillRect(0,0,W,H);}}
  else{const k=c1cl((u-1.6)/1.4);FX16.vok(c,tp,{pz:lp(1,.4,k),go:1-k,people:[{who:'max',x:120,z:700,cm:179,P:PP16.stand('max',tp,{look:-6}),flip:1,o:{sil:'#07080b',rim:'#ffd6a0',rimW:3}}]});
    c.fillStyle=`rgba(4,6,10,${.2+.2*k})`;c.fillRect(0,0,W,H);}};

/* ---------- больница (К29–К39): коридор сбоку, Юля, клоун — Макс в гриме, дети и Лёша — из рига ---------- */
// Лёша после химии: лысый, маска под подбородком, жёлтая рубашка в клетку (как в фильме)
FX16.lesha=()=>PP16.ch('lesha');   // 07.12: Лёша — голова с листа Gemini (лысый, маска под подбородком), жёлтая фланелевая рубашка в клетку, как в фильме
FX16.kid=i=>{FX16._k=FX16._k||[];if(!FX16._k[i]){const L=PP16.ch('lesha'),T=[['#c84b4b','#9c3434'],['#e0b34a','#b38a2f'],['#5b86c8','#41679f'],['#7aa36b','#5b7f4f']][i%4],Hh=[['#3a2a1e','#22170f'],['#8a6236','#5f4122'],['#c99a5a','#9c733e'],['#2b211b','#18110c']][i%4];
  FX16._k[i]=Object.assign({},L,{gm:undefined,plaid:0,top:'tee',col:Object.assign({},L.col,{top:T,stripe:'rgba(0,0,0,0)',hair:Hh,hairH:Hh[0]})});}return FX16._k[i];};   // другие дети — старая голова «boy», футболки
// коридор сбоку: стена (кафель снизу), двери, лампы, линолеум с отражениями; sc — сдвиг (px), o.door — дверь «ДЕТСКОЕ ОТДЕЛЕНИЕ» в x
FX16.hall=(c,tp,sc,o={})=>{const floor=1480;c.fillStyle='#e8ece8';c.fillRect(0,0,W,floor);
  c.fillStyle=lg(c,0,0,0,150,[[0,'#cfd6d4'],[1,'#e8ece8']]);c.fillRect(0,0,W,150);
  for(let i=-1;i<4;i++){const x=((i*620-sc*.98)%1860+1860)%1860-400;c.fillStyle='#fbfcf6';rr(c,x,20,300,34,8);c.fill();c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x+150,40,0,x+150,40,520,[[0,'rgba(250,255,245,.35)'],[1,'rgba(250,255,245,0)']]);c.fillRect(x-400,0,1100,900);c.restore();}
  c.fillStyle='#5fa39a';c.fillRect(0,900,W,floor-900);c.strokeStyle='rgba(255,255,255,.18)';c.lineWidth=3;
  for(let y=960;y<floor;y+=60){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}for(let x=((-sc)%80+80)%80;x<W;x+=80){c.beginPath();c.moveTo(x,900);c.lineTo(x,floor);c.stroke();}
  c.fillStyle='#d9dedb';c.fillRect(0,880,W,22);c.fillStyle='rgba(0,0,0,.12)';c.fillRect(0,902,W,6);
  const door=(x,lab)=>{c.fillStyle='#3b2a1f';c.fillRect(x-10,420,340,floor-420+4);c.fillStyle=lg(c,x,0,x+320,0,[[0,'#6a4a35'],[.5,'#7a573e'],[1,'#5e4130']]);c.fillRect(x,432,320,floor-432);
    c.fillStyle='rgba(0,0,0,.18)';for(const yy of [560,900,1240])c.fillRect(x+30,yy,260,4);c.fillStyle='#c9d4d6';rr(c,x+95,500,130,190,10);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x+105,510,30,170);
    c.fillStyle='#c9b48a';c.fillRect(x+262,940,44,14);c.fillStyle='#3b2a1f';c.fillRect(x-10,floor-12,340,12);
    if(lab){c.fillStyle='#1f4f8f';rr(c,x+340,560,330,150,10);c.fill();c.strokeStyle='#fff';c.lineWidth=4;rr(c,x+350,570,310,130,8);c.stroke();txt(c,'ДЕТСКОЕ',x+505,618,{font:'900 42px Mont',fill:'#fff'});txt(c,'ОТДЕЛЕНИЕ',x+505,668,{font:'900 42px Mont',fill:'#fff'});}};
  for(let i=-1;i<4;i++){const x=((i*900-sc)%2700+2700)%2700-700;if(o.door==null)door(x,false);}
  if(o.door!=null)door(o.door,true);
  c.fillStyle=lg(c,0,floor,0,H,[[0,'#8ea5a2'],[1,'#6d8582']]);c.fillRect(0,floor,W,H-floor);
  c.save();c.globalCompositeOperation='screen';for(let i=-1;i<4;i++){const x=((i*620-sc*.98)%1860+1860)%1860-400;c.fillStyle=lg(c,0,floor,0,H,[[0,'rgba(240,250,245,.22)'],[1,'rgba(240,250,245,0)']]);c.fillRect(x+60,floor,180,H-floor);}c.restore();
  c.fillStyle='rgba(0,0,0,.18)';c.fillRect(0,floor,W,8);};
// К29 · Юля ведёт клоуна по коридору: оба идут, Юля машет «иди за мной», красные ботинки
DV.sc[29]=(c,u,S,tp)=>{const v=230,sc=tp*v;FX16.hall(c,tp,sc);const y=1760,hJ=1000,hM=1080;
  const ph=(tp*v)/(2*PP16.stride('yulia')*hJ/PP16.ch('yulia').top_y),phm=(tp*v)/(2*PP16.stride('clown')*hM/PP16.ch('clown').top_y);
  const PJ=PP16.walk('yulia',ph%1,{});const wv=FX16.ease(u,.85,.3);if(wv>0){PJ.af={a1:lp(PJ.af.a1,-38,wv),e:lp(16,lp(70,110,Math.sin(tp*10)*.5+.5),wv)};}
  PP16.fig(c,'clown',PP16.walk('clown',(phm+.3)%1,{}),{x:330,y,h:hM,flip:1,shadow:.5,t:tp,tint:['#dfe9e6',.06]});
  PP16.fig(c,'yulia',PJ,{x:800,y:y-20,h:hJ,flip:1,shadow:.5,t:tp,tint:['#dfe9e6',.06]});};
// К30 · табличка «ДЕТСКОЕ ОТДЕЛЕНИЕ», тёмная дверь распахивается — за ней тёплая игровая
DV.sc[30]=(c,u,S,tp)=>{const sc=lp(0,260,c1io(c1cl(u/1.6))),dx=360-sc;FX16.hall(c,tp,sc,{door:dx});const dk=c1out(c1cl((u-.6)/.55));
  if(dk>0){c.save();c.beginPath();c.rect(dx,432,320,1480-432);c.clip();c.fillStyle=lg(c,dx,432,dx,1480,[[0,'#f4cf95'],[1,'#d79b57']]);c.fillRect(dx,432,320,1048);
    for(let i=0;i<7;i++){const r=rng(i+40);c.fillStyle=`rgba(255,240,210,${.25+.3*r()})`;c.beginPath();c.arc(dx+r()*320,500+r()*900,20+40*r(),0,TAU);c.fill();}c.restore();
    c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,dx,1480,dx-200,H,[[0,`rgba(255,210,150,${.5*dk})`],[1,'rgba(255,210,150,0)']]);c.beginPath();c.moveTo(dx,1480);c.lineTo(dx+320,1480);c.lineTo(dx+520,H);c.lineTo(dx-200,H);c.closePath();c.fill();c.restore();
    const w=320*(1-dk*.82);c.fillStyle=lg(c,dx,0,dx+w,0,[[0,'#5e4130'],[1,'#7a573e']]);c.fillRect(dx,432,w,1048);c.fillStyle='#2a1d15';c.fillRect(dx+w-8,432,8,1048);}};
// тёплая полутёмная игровая (размытый фон): лампа, окно, мягкие игрушки силуэтами
FX16.play=(g,tp,o={})=>{g.fillStyle=lg(g,0,0,0,H,[[0,'#3a2a24'],[.6,'#2a1f1c'],[1,'#1a1413']]);g.fillRect(0,0,W,H);
  g.fillStyle=rg(g,o.lx??780,o.ly??520,0,o.lx??780,o.ly??520,620,[[0,'rgba(255,196,120,.55)'],[1,'rgba(255,196,120,0)']]);g.fillRect(0,0,W,H);
  g.fillStyle='rgba(150,180,210,.25)';g.fillRect(80,300,300,420);g.fillStyle='#2a201c';g.fillRect(222,300,16,420);g.fillRect(80,500,300,14);
  g.fillStyle='#4a3830';g.fillRect(0,1240,W,H-1240);g.fillStyle='rgba(0,0,0,.25)';g.fillRect(0,1240,W,10);
  for(const[x,y,r,col]of[[620,1180,90,'#7a4e3c'],[700,1110,60,'#7a4e3c'],[860,1190,70,'#58604a'],[930,1150,46,'#58604a'],[330,1200,60,'#6a5a72']]){g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,TAU);g.fill();}};
// К31 · другой клоун (без головы): бабочка, мешок «РУБ.», перчатка бросает купюру — фон: тёплая игровая, без «домино»
DV.sc[31]=(c,u,S,tp)=>{K16.blur(c,g=>FX16.play(g,tp),14,.9);
  c.save();K16.push(c,u/1,1,1.04,620,800);const lean=Math.sin(u*3)*6;c.translate(lean,0);
  c.fillStyle='#14161b';c.beginPath();c.moveTo(380,-40);c.bezierCurveTo(330,80,250,140,230,360);c.lineTo(200,1500);c.lineTo(1150,1500);c.lineTo(1120,300);c.bezierCurveTo(1080,120,990,60,920,-40);c.closePath();c.fill();
  c.fillStyle='rgba(255,200,140,.12)';c.beginPath();c.moveTo(380,-40);c.bezierCurveTo(330,80,250,140,230,360);c.lineTo(214,1500);c.lineTo(240,1500);c.lineTo(256,360);c.bezierCurveTo(276,160,350,80,400,-40);c.closePath();c.fill();
  c.fillStyle='#f2f2ef';c.beginPath();c.moveTo(560,-40);c.lineTo(760,-40);c.lineTo(720,520);c.lineTo(600,520);c.closePath();c.fill();
  c.fillStyle='#d1121c';c.beginPath();c.moveTo(660,130);c.lineTo(470,40);c.lineTo(450,240);c.closePath();c.fill();c.beginPath();c.moveTo(660,130);c.lineTo(850,40);c.lineTo(870,240);c.closePath();c.fill();c.beginPath();c.ellipse(660,140,46,56,0,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.25)';c.beginPath();c.ellipse(530,110,40,12,-.4,0,TAU);c.fill();
  c.fillStyle='#8a6a3e';c.beginPath();c.moveTo(900,-40);c.bezierCurveTo(1180,60,1180,520,960,640);c.bezierCurveTo(880,520,860,200,900,-40);c.fill();txt(c,'РУБ.',1010,360,{font:'900 64px Mont',fill:'#2a1d10'});
  const fk=c1cl((u-.55)/.35),ax=lp(820,600,fk),ay=lp(900,700,fk);c.strokeStyle='#14161b';c.lineWidth=110;c.lineCap='round';c.beginPath();c.moveTo(980,620);c.quadraticCurveTo(900,900,ax,ay);c.stroke();
  c.fillStyle='#f6f6f2';c.beginPath();c.ellipse(ax-30,ay,80,62,-.4,0,TAU);c.fill();c.beginPath();c.ellipse(ax+20,ay-50,26,40,.5,0,TAU);c.fill();
  if(u<.6)K16.bill(c,ax-70,ay+10,.9,-.3);c.restore();
  if(u>=.6){const k=c1cl((u-.6)/.4);K16.bill(c,lp(560,540,k),lp(700,960,k),lp(.9,4.2,k*k),-.3+k*2,{});}};
// купюра 100 $ крупно и подробно (для пола и кармана)
FX16.bill=(c,x,y,s,ang,o={})=>{c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);const w=520,h=222;
  if(o.shadow){c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.ellipse(14,22,w*.52,h*.52,0,0,TAU);c.fill();}
  c.fillStyle=lg(c,-w/2,-h/2,w/2,h/2,[[0,'#d6dccb'],[.5,'#c4ccb7'],[1,'#cbd2bf']]);c.fillRect(-w/2,-h/2,w,h);
  c.strokeStyle='#7b8c76';c.lineWidth=4;c.strokeRect(-w/2+12,-h/2+12,w-24,h-24);c.lineWidth=1.5;c.strokeStyle='rgba(90,110,90,.55)';for(let i=0;i<14;i++){c.beginPath();c.moveTo(-w/2+20,-h/2+30+i*12);c.lineTo(-w/2+120,-h/2+30+i*12);c.stroke();}
  c.fillStyle='#e2e6d8';c.beginPath();c.ellipse(-10,0,68,84,0,0,TAU);c.fill();c.strokeStyle='#6d7e6a';c.lineWidth=4;c.beginPath();c.ellipse(-10,0,68,84,0,0,TAU);c.stroke();
  c.fillStyle='#556553';c.beginPath();c.ellipse(-12,-16,30,36,0,0,TAU);c.fill();c.beginPath();c.moveTo(-58,70);c.quadraticCurveTo(-12,8,36,70);c.closePath();c.fill();c.fillStyle='#e2e6d8';c.beginPath();c.ellipse(-2,-20,10,14,0,0,TAU);c.fill();
  c.fillStyle='#3d6f8e';c.fillRect(120,-h/2,16,h);c.fillStyle='#b8873a';c.beginPath();c.arc(170,40,26,0,TAU);c.fill();c.strokeStyle='#8a6428';c.lineWidth=3;c.stroke();
  for(const[xx,yy,sz]of[[-w/2+52,-h/2+44,36],[w/2-56,-h/2+44,36],[-w/2+52,h/2-40,36],[w/2-64,h/2-46,58]])txt(c,'100',xx,yy,{font:`900 ${sz}px Man`,fill:'#43543f'});
  txt(c,'THE UNITED STATES OF AMERICA',40,-h/2+34,{font:'800 17px Man',fill:'#4a5b46'});txt(c,'ONE HUNDRED DOLLARS',60,h/2-24,{font:'800 15px Man',fill:'#4a5b46'});
  c.fillStyle='#6b7f63';txt(c,'LB 41753220 A',150,-34,{font:'700 18px Man',fill:'#5e6f58'});
  if(o.crumple){c.strokeStyle='rgba(50,60,50,.28)';c.lineWidth=3;for(let i=0;i<7;i++){c.beginPath();c.moveTo(-w/2+i*80,-h/2);c.lineTo(-w/2+i*80+50,h/2);c.stroke();}c.fillStyle='rgba(0,0,0,.08)';c.fillRect(-w/2,-h/2,w*.4,h);}
  c.restore();};
// К32 · купюра планирует и ложится на линолеум рядом с твоим красным ботинком (крупно, сверху)
DV.sc[32]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#7d8a86'],[1,'#5f6c69']]);c.fillRect(0,0,W,H);c.strokeStyle='rgba(255,255,255,.06)';c.lineWidth=2;for(let x=0;x<W;x+=180){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,620,700,0,620,700,900,[[0,'rgba(255,235,200,.25)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  const k=c1cl(u/1.4),e=c1io(k),x=lp(380,520,e)+Math.sin(u*6)*70*(1-k),y=lp(260,820,e),ang=lp(.9,-.14,e)+Math.sin(u*7)*.5*(1-k),sy=lp(.35,1,e),sc=lp(2.0,1.55,e);
  c.save();c.translate(x,y);c.scale(1,sy);FX16.bill(c,0,0,sc,ang,{shadow:k>.85,crumple:1});c.restore();
  // красный клоунский ботинок сверху: огромный круглый нос, шнуровка, рант, штанина
  c.save();c.translate(lp(860,830,c1cl(u/1.8)),1640);c.rotate(-.32);
  c.fillStyle='rgba(0,0,0,.3)';c.beginPath();c.ellipse(20,40,250,330,0,0,TAU);c.fill();
  c.fillStyle='#2a0a0c';c.beginPath();c.moveTo(-200,40);c.bezierCurveTo(-250,-260,-130,-420,0,-420);c.bezierCurveTo(130,-420,250,-260,200,40);c.lineTo(150,420);c.lineTo(-150,420);c.closePath();c.fill();
  c.fillStyle=lg(c,-200,-400,200,200,[[0,'#f04a4e'],[.6,'#c81d25'],[1,'#8e1218']]);c.beginPath();c.moveTo(-185,40);c.bezierCurveTo(-232,-245,-122,-398,0,-398);c.bezierCurveTo(122,-398,232,-245,185,40);c.lineTo(135,420);c.lineTo(-135,420);c.closePath();c.fill();
  c.fillStyle='rgba(255,255,255,.42)';c.beginPath();c.ellipse(-80,-260,70,120,-.35,0,TAU);c.fill();
  c.strokeStyle='rgba(60,0,0,.5)';c.lineWidth=5;c.setLineDash([14,10]);c.beginPath();c.moveTo(-160,40);c.bezierCurveTo(-200,-230,-110,-372,0,-372);c.bezierCurveTo(110,-372,200,-230,160,40);c.stroke();c.setLineDash([]);
  c.fillStyle='#7a0e14';rr(c,-70,-60,140,300,40);c.fill();c.strokeStyle='#f3efe6';c.lineWidth=9;for(let i=0;i<4;i++){c.beginPath();c.moveTo(-60,-30+i*60);c.lineTo(60,0+i*60);c.moveTo(60,-30+i*60);c.lineTo(-60,0+i*60);c.stroke();}
  c.fillStyle='#16181e';c.fillRect(-170,330,340,200);c.fillStyle='#22252d';c.fillRect(-170,330,340,22);c.restore();};
// поза «нагибается за купюрой» (поза 7 рига): k — 0 стоит … 1 тянется к купюре
FX16.pick=(who,tp,k)=>{const Z=window.D10P,ch=PP16.ch(who),gy=Z.FAR.gy,q=Z.poseP(7,Z.CHS.max).P;const S0=PP16.stand(who,tp);const R0=Z.build(ch,Object.assign({},S0,{an:{},af:{}}));
  const P=Object.assign({},S0,{hx:lp(S0.hx,q.hx,k),hy:lp(R0.H[1],q.hy,c1io(k)),tl:lp(1.5,q.tl,k),look:lp(0,q.look,k),fn:[lp(S0.fn[0],q.fn[0],k),q.fn[1]+.25*ch.lk*Math.sin(Math.PI*c1cl(k*1.4))],ff:[lp(S0.ff[0],q.ff[0],k),lp(S0.ff[1],q.ff[1],k)],frf:lp(0,q.frf||0,k)});
  const R1=Z.build(ch,Object.assign({},P,{an:{},af:{}})),T=[R1.LN.A[0]-.95,.2];P.an={a1:3,e:11,w:k,k:0,T,dir:250};P.af={a1:-4,e:13,w:k*.9,k:1,T:[R1.LN.A[0]-.35,.24],dir:185};P._bill=[T[0]-.1,.02];return P;};
// К33–К34 · полутёмная игровая: клоун (Макс) нагибается к купюре, спереди дети — сначала размыты, потом в фокусе
FX16.bow=(c,u,tp,k,foc)=>{K16.blur(c,g=>FX16.play(g,tp,{lx:700,ly:520}),lp(3,9,foc),.95);const y=1420,h=1180,x=600;
  const P=FX16.pick('clown',tp,k),S=h/PP16.ch('clown').top_y;
  const bx=x+(P._bill[0]-P.hx)*S,by=y-P._bill[1]*S;
  if(!(k>.98&&u>.4)){c.save();c.filter=`blur(${lp(0,6,foc)}px)`;c.translate(bx,by);c.scale(1,.35);FX16.bill(c,0,0,.42,0);c.restore();}
  c.save();c.filter=`blur(${lp(0,7,foc)}px)`;c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(x,y+6,h*.22,h*.03,0,0,TAU);c.fill();c.restore();
  PP16.fig(c,'clown',P,{x,y,h,tint:['#3a2414',.22],rim:'#ffcf8f',rimU:[.6,-1],rimW:6,blur:lp(0,7,foc),t:tp});
  // дети на переднем плане (профиль, по грудь): двое слева смотрят на клоуна, один справа
  const kids=[[120,2780,0,1,0],[430,2860,1,1,.4],[960,2800,2,0,.8]];kids.forEach(([kx,ky,i,fl,ph],j)=>{const turn=foc*(j===0?1:j===1?-1:0),away=j===2?FX16.ease(u,.6,.5)*foc:0;
    const Pk=PP16.stand(FX16.kid(i),tp,{ph,look:lp(-4,20,away)});PP16.fig(c,FX16.kid(i),Pk,{x:kx,y:ky,h:1650,flip:(fl^(turn<-.5?1:0))?1:0,tint:['#1a1210',lp(.55,.35,foc)],rim:'#ffcf8f',rimU:[.4,-1],rimW:5,blur:lp(10,0,foc),t:tp});});};
DV.sc[33]=(c,u,S,tp)=>FX16.bow(c,u,tp,FX16.ease(u,.05,.9),0);
DV.sc[34]=(c,u,S,tp)=>FX16.bow(c,u,tp,1,FX16.ease(u,.3,.5));
// К36 · Лёша по грудь в профиль на подоконнике, мягкий свет из окна; поворачивает голову, улыбается, кивает на нос
DV.sc[36]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#dfe9ee'],[1,'#b9c8cf']]);c.fillRect(0,0,W,H);
  c.fillStyle='#f6fbff';c.fillRect(140,160,800,1100);c.fillStyle=rg(c,540,700,0,540,700,700,[[0,'rgba(255,255,255,.9)'],[1,'rgba(255,255,255,0)']]);c.fillRect(0,0,W,H);
  c.fillStyle='#c9d4d8';c.fillRect(140,690,800,26);c.fillRect(526,160,26,1100);c.fillStyle='#aeb9bd';c.fillRect(100,1260,880,60);c.fillStyle='#8f9a9e';c.fillRect(100,1320,880,24);
  const look=u<.45?lp(0,-10,c1io(u/.45)):u<.85?-10:lp(-10,16,FX16.ease(u,.85,.3));const P=PP16.stand(FX16.lesha(),tp,{look,an:{a1:8,e:30},af:{a1:-6,e:24}});
  FX16.bust(c,FX16.lesha(),P,520,720,330,{flip:1,tint:['#3c4650',.2],rim:'#ffffff',rimU:[-.3,-1],rimW:7,t:tp,blink:Math.max(0,1-Math.abs(u-.7)/.07)});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,0,W,0,[[0,'rgba(255,255,255,.18)'],[1,'rgba(255,255,255,0)']]);c.fillRect(0,0,W,H);c.restore();};
// К37 · тёмная деревянная дверь, крупно нагрудный карман клоунского пиджака, из него торчит мятая 100 $
DV.sc[37]=(c,u,S,tp)=>{c.fillStyle=lg(c,0,0,W,0,[[0,'#3a281c'],[.5,'#4a3324'],[1,'#33231a']]);c.fillRect(0,0,W,H);c.strokeStyle='rgba(20,12,8,.35)';c.lineWidth=3;
  for(let i=0;i<26;i++){const x=i*44+Math.sin(i)*10;c.beginPath();c.moveTo(x,0);c.bezierCurveTo(x+16,500,x-12,1200,x+10,H);c.stroke();}
  c.save();K16.push(c,u/2.7,1,1.14,560,820);const sw=Math.sin(u*4.2)*.035*Math.exp(-u*.5)+(u>.7?.025*Math.sin((u-.7)*7):0);c.translate(560,-200);c.rotate(sw);c.translate(-560,200);
  c.fillStyle='#262a35';c.beginPath();c.moveTo(-60,-40);c.lineTo(1140,-40);c.lineTo(1140,H+60);c.lineTo(-60,H+60);c.closePath();c.fill();
  for(let i=0;i<9;i++){const r=rng(i+70);c.strokeStyle=`rgba(255,255,255,${.04+.04*r()})`;c.lineWidth=18+20*r();c.beginPath();c.moveTo(r()*1080,-40);c.bezierCurveTo(r()*1080,600,r()*1080,1200,r()*1080,H);c.stroke();c.strokeStyle=`rgba(0,0,0,${.18+.12*r()})`;c.lineWidth=10+14*r();c.beginPath();c.moveTo(r()*1080,-40);c.bezierCurveTo(r()*1080,700,r()*1080,1300,r()*1080,H);c.stroke();}
  c.fillStyle='#2a2d38';c.beginPath();c.moveTo(-60,-40);c.lineTo(300,-40);c.lineTo(520,700);c.lineTo(420,1100);c.lineTo(-60,1100);c.closePath();c.fill();c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=6;c.beginPath();c.moveTo(300,-40);c.lineTo(520,700);c.lineTo(420,1100);c.stroke();
  const pk=[560,860,420,290],bk=Math.sin(u*3.1)*.03;FX16.bill(c,pk[0]+pk[2]/2-10,pk[1]-80,.95,-.24+bk,{crumple:1});
  c.fillStyle='#22252f';c.beginPath();c.moveTo(pk[0],pk[1]);c.lineTo(pk[0]+pk[2],pk[1]-14);c.lineTo(pk[0]+pk[2]+6,pk[1]+pk[3]);c.lineTo(pk[0]-4,pk[1]+pk[3]+10);c.closePath();c.fill();
  c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=4;c.setLineDash([10,8]);c.beginPath();c.moveTo(pk[0]+12,pk[1]+14);c.lineTo(pk[0]+pk[2]-12,pk[1]+2);c.stroke();c.setLineDash([]);
  c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.moveTo(pk[0],pk[1]);c.lineTo(pk[0]+pk[2],pk[1]-14);c.lineTo(pk[0]+pk[2],pk[1]+6);c.lineTo(pk[0],pk[1]+20);c.closePath();c.fill();c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,800,500,0,800,500,800,[[0,'rgba(255,220,170,.16)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();};
// К39 · Лёша в пижаме идёт по коридору к светлому проёму, оглядывается, машет; свет гаснет
DV.sc[39]=(c,u,S,tp)=>{const lt=1-c1cl((u-1.3)/.6),sc=tp*40;FX16.hall(c,tp,sc);const dx=820;
  c.fillStyle='#2a1d15';c.fillRect(dx-10,420,300,1064);c.fillStyle=`rgba(255,250,232,${.95*lt+.05})`;c.fillRect(dx,432,280,1048);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,dx+140,900,0,dx+140,900,700,[[0,`rgba(255,250,230,${.6*lt})`],[1,'rgba(255,250,230,0)']]);c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,1480,0,H,[[0,`rgba(255,248,225,${.45*lt})`],[1,'rgba(255,248,225,0)']]);c.beginPath();c.moveTo(dx,1480);c.lineTo(dx+280,1480);c.lineTo(dx+480,H);c.lineTo(dx-260,H);c.closePath();c.fill();c.restore();
  const L=FX16.lesha(),h=900,walk=u<.75,ph=(tp*1.15)%1,x=lp(300,560,c1cl(u/.75));
  const P=walk?PP16.walk(L,ph,{}):PP16.stand(L,tp,{look:-6,af:{a1:-30+Math.sin(tp*10)*6,e:lp(40,120,Math.sin(tp*10)*.5+.5)}});
  PP16.fig(c,L,P,{x,y:1760,h,flip:1,shadow:.5,tint:['#1a2026',lp(.35,.2,lt)],rim:'#fff8e0',rimU:[1,-.3],rimW:6,t:tp});
  if(lt<1){c.fillStyle=`rgba(0,0,0,${.4*(1-lt)})`;c.fillRect(0,0,W,H);}};
// К35 · раковина под углом: струя, грим белым и красным уходит водоворотом в слив, красный нос катится по краю; поворот к окну — Лёша
DV.sc[35]=(c,u,S,tp)=>{const pan=FX16.ease(u,1.55,.6);c.save();c.translate(-pan*700,0);
  c.fillStyle='#dfe7e9';c.fillRect(-100,0,W+900,H);c.strokeStyle='rgba(120,140,145,.25)';c.lineWidth=3;for(let x=-100;x<W+900;x+=120){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}for(let y=0;y<H;y+=120){c.beginPath();c.moveTo(-100,y);c.lineTo(W+900,y);c.stroke();}
  // окно справа (за поворотом) и Лёша на подоконнике
  c.fillStyle='#f8fcff';c.fillRect(1180,260,560,900);c.fillStyle='#c4ced2';c.fillRect(1180,700,560,20);c.fillRect(1450,260,20,900);c.fillStyle='#a9b4b8';c.fillRect(1150,1160,620,46);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,1460,700,0,1460,700,700,[[0,'rgba(255,255,255,.7)'],[1,'rgba(255,255,255,0)']]);c.fillRect(800,0,1300,H);c.restore();
  if(pan>0){const L=FX16.lesha(),P=Object.assign(PP16.stand(L,tp,{look:-4}),{});PP16.fig(c,L,P,{x:1420,y:1170+.0,h:640,flip:0,sil:'#2a3138',rim:'#ffffff',rimU:[.5,-1],rimW:5,t:tp});}
  // раковина: обод, чаша, слив, кран
  const cx=540,cy=1080,RX=430,RY=230;c.fillStyle='rgba(0,0,0,.18)';c.beginPath();c.ellipse(cx+20,cy+60,RX+30,RY+40,0,0,TAU);c.fill();
  c.fillStyle=lg(c,0,cy-RY,0,cy+RY+120,[[0,'#ffffff'],[1,'#cfd8db']]);c.beginPath();c.ellipse(cx,cy,RX,RY,0,0,TAU);c.fill();c.fillRect(cx-RX,cy,2*RX,120);c.beginPath();c.ellipse(cx,cy+120,RX,RY,0,0,Math.PI);c.fill();
  c.fillStyle=lg(c,0,cy-RY*.8,0,cy+RY*.8,[[0,'#9fb0b5'],[.5,'#dfe8ea'],[1,'#f4f8f9']]);c.beginPath();c.ellipse(cx,cy+8,RX*.82,RY*.74,0,0,TAU);c.fill();
  c.save();c.beginPath();c.ellipse(cx,cy+8,RX*.82,RY*.74,0,0,TAU);c.clip();
  for(let i=0;i<26;i++){const a0=i*.9+tp*3.2,r0=1-((tp*.55+i*.037)%1),col=i%3===0?'rgba(214,40,46,.55)':'rgba(255,255,255,.75)';c.strokeStyle=col;c.lineWidth=lp(10,3,1-r0);c.beginPath();
    for(let j=0;j<=12;j++){const t=j/12,r=lp(r0,r0*.55,t),a=a0+t*2.4;c.lineTo(cx+Math.cos(a)*RX*.8*r,cy+24+Math.sin(a)*RY*.7*r);}c.stroke();}
  c.fillStyle='rgba(200,40,45,.25)';c.beginPath();c.ellipse(cx,cy+24,RX*.3,RY*.25,0,0,TAU);c.fill();c.restore();
  c.fillStyle='#6f7b80';c.beginPath();c.ellipse(cx,cy+26,46,24,0,0,TAU);c.fill();c.fillStyle='#262c30';c.beginPath();c.ellipse(cx,cy+28,30,15,0,0,TAU);c.fill();
  c.fillStyle=lg(c,cx-40,0,cx+40,0,[[0,'#8a9599'],[.5,'#eef3f5'],[1,'#7c878b']]);rr(c,cx-34,cy-RY-120,68,140,14);c.fill();c.beginPath();c.moveTo(cx-20,cy-RY-110);c.quadraticCurveTo(cx-20,cy-RY-200,cx+90,cy-RY-200);c.lineTo(cx+90,cy-RY-160);c.quadraticCurveTo(cx+20,cy-RY-160,cx+20,cy-RY-110);c.closePath();c.fill();
  const sx=cx+80;c.fillStyle=lg(c,sx-14,0,sx+14,0,[[0,'rgba(200,225,240,.35)'],[.5,'rgba(255,255,255,.85)'],[1,'rgba(200,225,240,.35)']]);c.beginPath();c.moveTo(sx-12,cy-RY-165);
  for(let y=cy-RY-165;y<cy+10;y+=20)c.lineTo(sx-12+Math.sin(y*.05+tp*30)*3,y);c.lineTo(sx+12,cy+10);c.lineTo(sx+12,cy-RY-165);c.closePath();c.fill();
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<8;i++){const a=tp*7+i;c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.arc(sx+Math.cos(a)*40,cy+6+Math.sin(a)*14,4,0,TAU);c.fill();}c.restore();
  // нос катится по краю
  const nk=c1cl((u-.85)/.7),na=lp(-2.6,-1.4,c1out(nk)),nx=cx+Math.cos(na)*RX*.9,ny=cy+Math.sin(na)*RY*.9-10;if(u>.85){c.save();c.translate(nx,ny);c.rotate(nk*8);c.fillStyle=rg(c,-12,-14,4,0,0,46,[[0,'#ff6a6e'],[1,'#b5121a']]);c.beginPath();c.arc(0,0,44,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.arc(-14,-16,12,0,TAU);c.fill();c.restore();}
  c.restore();};
