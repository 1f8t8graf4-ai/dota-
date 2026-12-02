"use strict";
/* «Духless» v11 — часть C: места и сцены 0:42–2:07 (шуба, бар, больница, Лёша, вокзал, расплата, помойка, финал). */

/* ---------- шуба: богачка со спины, по меху стекает краска ---------- */
function g1furScene(c,t,u){g1grad(c,[[0,'#3a2c24'],[.6,'#2a1f1a'],[1,'#120d0b']]);
  // ресторан: окно с тёплым светом, вывеска
  c.fillStyle='#4a3a2e';c.fillRect(80,180,920,900);c.fillStyle='#ffcf8a';c.fillRect(120,220,840,820);
  c.fillStyle='rgba(120,70,30,.5)';for(const x of [400,680])c.fillRect(x,220,16,820);c.fillRect(120,620,840,14);
  for(let i=0;i<5;i++){c.fillStyle='rgba(60,30,15,.55)';c.beginPath();c.arc(200+i*170,820,46,Math.PI,TAU);c.fill();c.fillRect(160+i*170,820,80,140);}
  c.fillStyle='#1b120d';c.fillRect(0,1080,WW,HH);txt(c,'RESTAURANT',540,150,{font:'700 54px Play',fill:'#ffe0a8',ls:10,shadow:'rgba(255,170,80,.8)',sb:30});
  g1full(c,'rich',560,1820,1180,{view:'back',rim:'#ffd8a6'});
  // мех: ворс по контуру
  c.save();c.translate(560,1820);c.scale(1.18,1.18);c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=4;for(let i=0;i<60;i++){const y=-860+i*12,x=128+3*Math.sin(i*1.7);c.beginPath();c.moveTo(x,y);c.lineTo(x+10,y+6);c.stroke();c.beginPath();c.moveTo(-x,y);c.lineTo(-x-10,y+6);c.stroke();}c.restore();
  // краска
  const k=cl(u/.5);if(k>0){c.save();c.translate(560,1820);c.scale(1.18,1.18);c.fillStyle='#c4101c';c.beginPath();c.ellipse(-10,-760,150*E.outB(k),110*E.outB(k),-.2,0,TAU);c.fill();
    for(let i=0;i<9;i++){const x=-130+i*32,len=(80+H1(i)*360)*cl((u-.15)/1.3);c.fillRect(x,-760,12+H1(i+3)*14,len);c.beginPath();c.arc(x+10,-760+len,10+H1(i+3)*6,0,TAU);c.fill();}
    for(let i=0;i<14;i++){const a=H1(i*2.3)*TAU,r=(150+H1(i)*120)*E.outC(k);c.beginPath();c.arc(Math.cos(a)*r-10,-760+Math.sin(a)*r*.7,6+H1(i+1)*12,0,TAU);c.fill();}
    c.fillStyle='rgba(255,180,170,.35)';c.beginPath();c.ellipse(-50,-800,50,24,-.3,0,TAU);c.fill();c.restore();}
  // визитка падает
  const vk=cl((u-.8)/.7);if(vk>0){c.save();c.translate(lp(760,820,vk),lp(900,1580,E.inQ(vk)));c.rotate(lp(.6,-.2,vk));c.fillStyle='#f4f0e6';c.fillRect(-120,-70,240,140);
    txt(c,'Юлия',0,-12,{font:'700 40px Play',fill:'#1b1b1b'});txt(c,'«Мир без меха»',0,32,{font:'600 22px Man',fill:'#c4101c'});c.restore();}}

/* ---------- бар «Квартал 44»: Юля и Макс друг против друга ---------- */
function g1bar(c,t,u,o={}){g1grad(c,[[0,'#1a0c1e'],[.6,'#2a0f28'],[1,'#0e070f']]);
  c.save();c.globalCompositeOperation='screen';c.drawImage(bokeh('g1bar',WW,HH,30,['#ff3caa','#7a5cff','#ff8a3c'],24,90,5,4),0,0);c.restore();
  // бутылки на полках
  for(let r=0;r<3;r++)for(let i=0;i<11;i++){const x=40+i*96,y=330+r*170;c.fillStyle=['#2f6b3a','#7a2a1a','#c4a24a','#3a4a7a'][(i+r)%4];RR(c,x,y-90,40,90,8);c.fill();c.fillRect(x+14,y-120,12,30);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(x+6,y-80,6,60);}
  c.fillStyle='#3a1c2a';for(let r=0;r<3;r++)c.fillRect(0,330+r*170,WW,14);
  txt(c,'КВАРТАЛ 44',540,170,{font:'900 84px Mont',fill:'#ffd0ec',ls:6,shadow:'rgba(255,60,170,1)',sb:40});
  // стойка
  c.fillStyle='#2a1520';c.fillRect(0,1230,WW,HH);c.fillStyle='#ff3caa';c.globalAlpha=.6;c.fillRect(0,1230,WW,6);c.globalAlpha=1;
  // стаканы
  for(const x of [430,650]){c.fillStyle='rgba(255,255,255,.16)';RR(c,x-40,1110,80,120,10);c.fill();c.fillStyle='rgba(200,120,40,.7)';c.fillRect(x-36,1170,72,56);c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=3;c.strokeRect(x-40,1110,80,120);}
  g1side(c,'yulia',240,860,1.05,{d:1,mouth:{open:o.yt||0},rim:'#ff7ac0',brow:o.ybr||0});
  g1side(c,'max',850,860,1.05,{d:-1,rim:'#ff7ac0',brow:o.mbr||0,blink:o.mbl||0});}

/* ---------- больница: коридор с детскими рисунками ---------- */
function g1hall(c,t,o={}){const night=o.night;g1grad(c,night?[[0,'#0c1418'],[1,'#060a0c']]:[[0,'#cfe6e0'],[1,'#a9c9c2']]);
  const vp=[540,820];c.fillStyle=night?'#122026':'#e3f0ec';c.beginPath();c.moveTo(0,0);c.lineTo(vp[0]-120,vp[1]-160);c.lineTo(vp[0]+120,vp[1]-160);c.lineTo(WW,0);c.closePath();c.fill();
  c.fillStyle=night?'#0f1a1e':'#bcd9d2';c.beginPath();c.moveTo(0,0);c.lineTo(vp[0]-120,vp[1]-160);c.lineTo(vp[0]-120,vp[1]+160);c.lineTo(0,HH);c.closePath();c.fill();
  c.fillStyle=night?'#0d171a':'#b2d1ca';c.beginPath();c.moveTo(WW,0);c.lineTo(vp[0]+120,vp[1]-160);c.lineTo(vp[0]+120,vp[1]+160);c.lineTo(WW,HH);c.closePath();c.fill();
  c.fillStyle=night?'#1a2428':'#8fb0a8';c.beginPath();c.moveTo(0,HH);c.lineTo(vp[0]-120,vp[1]+160);c.lineTo(vp[0]+120,vp[1]+160);c.lineTo(WW,HH);c.closePath();c.fill();
  // полоса панелей вдоль стен
  c.fillStyle=night?'#1d3a3a':'#5fa59a';for(const s of [-1,1]){c.beginPath();c.moveTo(s<0?0:WW,1250);c.lineTo(vp[0]+s*120,vp[1]+60);c.lineTo(vp[0]+s*120,vp[1]+80);c.lineTo(s<0?0:WW,1330);c.closePath();c.fill();}
  // плитка пола
  c.strokeStyle=night?'rgba(255,255,255,.04)':'rgba(255,255,255,.25)';c.lineWidth=3;for(let i=-6;i<=6;i++){c.beginPath();c.moveTo(vp[0]+i*20,vp[1]+160);c.lineTo(540+i*260,HH);c.stroke();}
  // лампы на потолке
  for(let i=0;i<5;i++){const k=i/5,y=lp(30,vp[1]-150,k*k),w=lp(360,60,k);c.fillStyle=night?(i===2?'#c9e8ff':'#2a3a40'):'#ffffff';RR(c,540-w/2,y,w,lp(40,8,k),6);c.fill();if(!night||i===2)g1glow(c,540,y,w*.8,night?'#a8d8ff':'#ffffff',night?.4:.35);}
  // детские рисунки
  if(!night)for(const [s,y,col] of [[-1,640,'#ffd23f'],[-1,900,'#ff6a5a'],[1,700,'#3aa0ff'],[1,980,'#4ad06a']]){c.save();const x=s<0?150:930;c.translate(x,y);c.rotate(s*-.06);c.fillStyle='#fff';c.fillRect(-90,-70,180,140);
    c.fillStyle=col;c.beginPath();c.arc(-30,-20,26,0,TAU);c.fill();c.strokeStyle=col;c.lineWidth=6;c.beginPath();c.moveTo(-60,50);c.lineTo(0,-10);c.lineTo(60,50);c.stroke();c.fillStyle='#4ad06a';c.fillRect(-90,52,180,18);c.restore();}
  // дверь в конце
  c.fillStyle=night?'#2a1416':'#e9e4da';c.fillRect(vp[0]-80,vp[1]-130,160,290);if(o.reanim){c.fillStyle='#ff2a2a';RR(c,vp[0]-110,vp[1]-200,220,52,8);c.fill();txt(c,'РЕАНИМАЦИЯ',vp[0],vp[1]-162,{font:'900 30px Mont',fill:'#fff'});g1glow(c,vp[0],vp[1]-175,200,'#ff2a2a',.6+.2*Math.sin(t*3));}
  c.fillStyle=night?'#ff9a9a':'#6fa8c8';c.fillRect(vp[0]-6,vp[1]-110,12,40);}

/* ---------- туалет больницы: зеркало ---------- */
function g1wc(c,t,o={}){g1grad(c,[[0,'#b9d4d2'],[1,'#8fb2b0']]);c.strokeStyle='rgba(255,255,255,.45)';c.lineWidth=4;for(let x=0;x<WW;x+=90){c.beginPath();c.moveTo(x,0);c.lineTo(x,HH);c.stroke();}for(let y=0;y<HH;y+=90){c.beginPath();c.moveTo(0,y);c.lineTo(WW,y);c.stroke();}
  // зеркало
  c.fillStyle='#d8dcdc';RR(c,150,180,780,900,20);c.fill();c.fillStyle=LG(c,0,200,0,1060,[[0,'#6f8a8c'],[1,'#4a6264']]);RR(c,170,200,740,860,14);c.fill();
  c.save();RR(c,170,200,740,860,14);c.clip();o.mirror&&o.mirror(c);c.fillStyle='rgba(255,255,255,.08)';c.beginPath();c.moveTo(170,200);c.lineTo(500,200);c.lineTo(170,700);c.fill();c.restore();
  // раковина
  c.fillStyle='#f4f6f6';RR(c,190,1120,700,150,40);c.fill();c.fillStyle='#d7dddd';c.beginPath();c.ellipse(540,1150,300,46,0,0,TAU);c.fill();c.fillStyle='#b9c4c4';c.beginPath();c.ellipse(540,1152,280,38,0,0,TAU);c.fill();
  c.fillStyle='#c9cfd2';c.fillRect(522,1060,36,80);c.fillRect(522,1060,110,26);c.fillStyle='rgba(255,255,255,.6)';c.fillRect(528,1066,8,60);
  // грим в раковине: белые и красные разводы
  c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(460,1150,90,14,.1,0,TAU);c.fill();c.fillStyle='rgba(220,40,40,.7)';c.beginPath();c.ellipse(600,1155,70,10,-.1,0,TAU);c.fill();
  if(o.nose){const k=E.outB(cl(o.nose));c.fillStyle='#e01e1e';c.beginPath();c.arc(720,lp(1000,1110,k),36,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.arc(708,lp(990,1098,k),10,0,TAU);c.fill();c.fillStyle='rgba(0,0,0,.2)';c.beginPath();c.ellipse(728,1146,34,8,0,0,TAU);c.fill();}
  c.fillStyle='#e6ecec';c.fillRect(0,1270,WW,HH);}

/* ---------- вокзал ночью: платформа, поезд ---------- */
function g1station(c,t,o={}){g1grad(c,[[0,'#08101e'],[.6,'#121c30'],[1,'#0a0e16']]);
  // поезд за героями
  const go=o.go||0,tx0=-go*2400;c.fillStyle='#2e3a4e';c.fillRect(tx0-200,560,2600,520);c.fillStyle='#c8242c';c.fillRect(tx0-200,900,2600,40);
  for(let i=0;i<14;i++){const x=tx0-160+i*190;c.fillStyle='#ffe2a0';RR(c,x,640,140,150,12);c.fill();g1glow(c,x+70,715,120,'#ffcf7a',.35);c.fillStyle='rgba(40,30,20,.5)';c.fillRect(x,700,140,6);}
  if(go>0){c.save();c.globalCompositeOperation='screen';for(let i=0;i<10;i++){c.fillStyle=`rgba(255,220,160,${.08*go})`;c.fillRect(0,600+i*44,WW,6);}c.restore();}
  // колонны и фонари
  for(const x of [80,1000]){c.fillStyle='#1a2232';c.fillRect(x-30,0,60,1300);}c.fillStyle='#141b28';c.fillRect(0,0,WW,120);
  for(const x of [300,780]){c.fillStyle='#fff3d0';RR(c,x-60,120,120,22,6);c.fill();g1beam(c,x,140,0,100,500,900,'#ffe0a8',.18);}
  c.fillStyle='#1c222c';c.fillRect(0,1080,WW,HH);c.fillStyle='#ffd23f';c.fillRect(0,1080,WW,16);
  txt(c,'ЛЕНИНГРАДСКИЙ ВОКЗАЛ',540,90,{font:'800 34px Man',fill:'rgba(255,240,210,.7)',ls:6});}

/* ---------- кольцо «все хотят обратно» ---------- */
/* ---------- документ-заключение (плоско, спереди) ---------- */
function g1report(c,t,k,stamp){g1grad(c,[[0,'#2a1c12'],[1,'#120c08']]);c.fillStyle='rgba(255,200,120,.08)';c.beginPath();c.ellipse(540,900,700,500,0,0,TAU);c.fill();
  c.save();c.translate(540,940+(1-E.outC(k))*900);c.rotate(-.03);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-370,-500,760,1040);c.fillStyle='#f4f0e6';c.fillRect(-380,-510,760,1040);
  txt(c,'ЗАКЛЮЧЕНИЕ',0,-420,{font:'900 50px Mont',fill:'#1b1b1b',ls:4});txt(c,'экспертизы грунта · посёлок «Рай миллионеров»',0,-370,{font:'600 26px Man',fill:'#555'});
  c.fillStyle='#1b1b1b';c.fillRect(-320,-340,640,3);
  const rows=[['Участок','Рублёвское ш., 18 км'],['Площадь','42 га'],['Пробы','67 шт.'],['Иприт, люизит','превышение ×140'],['Мышьяк','превышение ×38'],['История','военный полигон, 1930-е']];
  rows.forEach(([a,b],i)=>{const y=-280+i*70;txt(c,a,-320,y,{font:'600 28px Man',fill:'#333',align:'left'});txt(c,b,320,y,{font:'800 28px Man',fill:i===3||i===4?'#b8101c':'#1b1b1b',align:'right'});c.fillStyle='rgba(0,0,0,.12)';c.fillRect(-320,y+18,640,2);});
  c.fillStyle='rgba(0,0,0,.45)';for(let i=0;i<6;i++)c.fillRect(-320,170+i*34,i===5?380:640-H1(i)*80,8);
  txt(c,'Вывод: строительство жилья запрещено.',-320,420,{font:'800 28px Man',fill:'#b8101c',align:'left'});
  c.restore();
  if(stamp>0){const s=lp(2.2,1,E.outC(cl(stamp/.3))),a=cl(stamp/.1);c.save();c.translate(560,1020);c.rotate(-.18);c.scale(s,s);c.globalAlpha=a;c.strokeStyle='rgba(200,20,30,.9)';c.lineWidth=12;RR(c,-330,-110,660,220,20);c.stroke();
    txt(c,'ПОЛИГОН ХИМОРУЖИЯ',0,-10,{font:'900 58px Mont',fill:'rgba(200,20,30,.92)'});txt(c,'1930-е',0,66,{font:'900 50px Mont',fill:'rgba(200,20,30,.92)'});c.restore();}}

/* ---------- табло вылета ---------- */
function g1board(c,t,u){g1grad(c,[[0,'#0a0c12'],[1,'#05060a']]);c.save();c.translate(540,880);c.fillStyle='#14161c';RR(c,-470,-420,940,840,24);c.fill();
  txt(c,'ВЫЛЕТ · DEPARTURES',-430,-350,{font:'800 32px Man',fill:'#ffd23f',align:'left',ls:4});
  const R=[['DUBAI','EK 132','04:05','ПОСАДКА'],['LONDON','BA 235','05:40','ВОВРЕМЯ'],['PARIS','AF 1845','06:15','ВОВРЕМЯ'],['ISTANBUL','TK 414','06:50','ВОВРЕМЯ']];
  R.forEach((r,i)=>{const y=-270+i*90,hl=i===0;c.fillStyle=hl?'#22262e':'#191c22';c.fillRect(-440,y-50,880,76);
    [r[0],r[1],r[2]].forEach((s,j)=>{const x=[-430,-140,90][j];for(let q=0;q<s.length;q++){c.fillStyle='#0b0c10';c.fillRect(x+q*34,y-40,30,56);txt(c,s[q],x+q*34+15,y+2,{font:'700 34px JBM',fill:hl?'#ffffff':'#c9ced6'});}});
    txt(c,r[3],420,y,{font:'800 26px Man',fill:hl?'#34c759':'#8e8e93',align:'right'});});
  const left=Math.max(0,4*3600-(t-87.73)*640),hh=Math.floor(left/3600),mm=Math.floor(left%3600/60),ss_=Math.floor(left%60),T=[hh,mm,ss_].map(v=>String(v).padStart(2,'0')).join(':');
  txt(c,'ДО ВЫЛЕТА',0,170,{font:'800 34px Man',fill:'#8e8e93',ls:6});for(let q=0;q<T.length;q++){const x=-280+q*80;c.fillStyle=T[q]===':'?'transparent':'#0b0c10';c.fillRect(x-36,210,72,120);txt(c,T[q],x,300,{font:'800 96px JBM',fill:'#ffffff'});}c.restore();}

/* ---------- сумка с деньгами ---------- */
function g1bag(c,t,u,o={}){g1grad(c,[[0,'#120d0a'],[1,'#070505']]);g1beam(c,540,-50,0,120,900,1400,'#ffe2b0',.25);g1glow(c,540,1150,520,'#ffcf8a',.25);
  c.fillStyle='#2a1f18';c.fillRect(0,1300,WW,HH);c.save();c.translate(540,1180);
  c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(0,140,440,60,0,0,TAU);c.fill();
  c.fillStyle='#1b1c20';RR(c,-400,-120,800,260,60);c.fill();c.fillStyle='#26272c';RR(c,-400,-120,800,90,[60,60,0,0]);c.fill();
  c.fillStyle='#8e9096';c.fillRect(-380,-70,760,10);for(let x=-370;x<370;x+=18)c.fillRect(x,-74,8,18);
  // пачки
  for(let r=0;r<2;r++)for(let i=0;i<6;i++){const x=-330+i*112,y=-150-r*36;c.fillStyle='#a8c49a';RR(c,x,y,104,58,6);c.fill();c.fillStyle='#e9e4da';c.fillRect(x+40,y,22,58);c.fillStyle='#6f8f62';c.fillRect(x+6,y+8,30,6);txt(c,'100',x+82,y+38,{font:'800 18px Man',fill:'#3b5a33'});}
  c.strokeStyle='#111';c.lineWidth=18;c.beginPath();c.moveTo(-220,-120);c.quadraticCurveTo(-200,-330,0,-330);c.quadraticCurveTo(200,-330,220,-120);c.stroke();c.restore();
  dyDust(c,t,24,'#ffe0b0',6,.7);}

/* ---------- ночной город: одно окно гаснет навсегда ---------- */
function g1lastWin(c,t,off){g1grad(c,[[0,'#04070f'],[1,'#0b1226']]);const b=g1sky('lw',1300,1000,{col:'#0e1528',wmin:140,wmax:240,hmin:500,hmax:950,seed:41,kind:'old',win:'#ffcf7a',lit:.12,ws:40,gap:12});c.drawImage(b,-110,700);
  const k=cl(1-off);c.fillStyle=`rgba(255,207,122,${k})`;c.fillRect(600,1120,30,36);g1glow(c,615,1138,160,'#ffcf7a',k*.9);}

/* ---------- дождь и мигалки ---------- */
function g1rain(c,t,n=160,a=.5){c.save();c.strokeStyle=`rgba(200,220,255,${a})`;c.lineWidth=3;for(let i=0;i<n;i++){const x=(H1(i)*WW+t*120)%WW,y=(H1(i+7)*HH+t*(1400+H1(i)*500))%HH;c.beginPath();c.moveTo(x,y);c.lineTo(x-10,y+50);c.stroke();}c.restore();}
function g1street(c,t,o={}){const dawn=o.dawn;g1grad(c,dawn?[[0,'#2c3a5a'],[.5,'#c88a6a'],[.7,'#f2b07a'],[1,'#3a2c2a']]:[[0,'#05070d'],[.6,'#0d1220'],[1,'#06080c']]);
  const b=g1sky('st'+(dawn?'d':'n'),1300,1000,{col:dawn?'#3a3a4e':'#0c1220',wmin:160,wmax:260,hmin:500,hmax:950,seed:dawn?13:17,kind:'old',win:dawn?null:'#ffcf7a',lit:.18,ws:44,gap:10});c.drawImage(b,-110,220);
  c.fillStyle=dawn?'#2a2428':'#0b0f16';c.fillRect(0,1180,WW,HH);c.fillStyle=dawn?'rgba(255,190,140,.25)':'rgba(120,160,255,.06)';c.fillRect(0,1180,WW,8);
  // фонари
  for(const x of [140,940]){c.fillStyle='#1a1d22';c.fillRect(x-8,500,16,700);c.fillStyle=dawn?'#ffe8c0':'#ffd890';c.beginPath();c.arc(x,500,18,0,TAU);c.fill();if(!dawn){g1glow(c,x,500,180,'#ffcf7a',.6);g1beam(c,x,510,0,30,320,700,'#ffcf7a',.12);}}
  if(o.police){const ph=Math.floor(t*6)%2;c.save();c.globalCompositeOperation='screen';c.fillStyle=ph?'rgba(40,90,255,.35)':'rgba(255,30,40,.3)';c.fillRect(0,0,WW,HH);
    for(let i=0;i<8;i++){c.fillStyle=ph?'rgba(80,140,255,.5)':'rgba(255,60,60,.45)';c.fillRect(((t*900+i*200)%1400)-200,1190+i*60,260,10);}c.restore();}
  // отражения на мокром асфальте
  if(!dawn){c.save();c.globalAlpha=.2;c.translate(0,2360);c.scale(1,-1);c.beginPath();c.rect(0,1180,WW,740);c.clip();c.drawImage(b,-110,220);c.restore();}
  if(o.truck!=null){const x=o.truck;c.save();c.translate(x,1180);c.fillStyle='#3b6b3a';c.fillRect(-260,-360,420,320);c.fillStyle='#2a2e34';c.fillRect(160,-260,180,220);c.fillStyle='#8fb7d8';c.fillRect(200,-240,110,90);
    c.fillStyle='#111';for(const wx of [-160,40,260]){c.beginPath();c.arc(wx,-30,46,0,TAU);c.fill();}c.fillStyle='#ffd23f';c.fillRect(-260,-370,420,16);g1glow(c,330,-80,140,'#ffe8b0',.7);g1glow(c,60,-370,70,'#ff9a2a',.5+.5*Math.sin(t*6));c.restore();}}
/* ---------- мусорный бак ---------- */
function g1dump(c,t,k){g1grad(c,[[0,'#04060a'],[1,'#0a0d12']]);g1beam(c,820,-40,.25,60,400,1400,'#ffcf8a',.16);g1glow(c,820,0,220,'#ffcf8a',.5);
  c.fillStyle='#0e1218';c.fillRect(0,1350,WW,HH);c.fillStyle='rgba(200,220,255,.05)';for(let x=0;x<WW;x+=120)c.fillRect(x,0,4,1350);
  c.save();c.translate(540,1200);c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(0,170,430,50,0,0,TAU);c.fill();
  c.fillStyle='#2f5a3a';c.beginPath();c.moveTo(-380,-180);c.lineTo(380,-180);c.lineTo(340,160);c.lineTo(-340,160);c.closePath();c.fill();c.fillStyle='#244a2e';c.beginPath();c.moveTo(80,-180);c.lineTo(380,-180);c.lineTo(340,160);c.lineTo(60,160);c.closePath();c.fill();
  c.fillStyle='rgba(0,0,0,.25)';for(const x of [-250,-80,90,250])c.fillRect(x,-160,14,300);
  txt(c,'МУСОР',-120,40,{font:'900 56px Mont',fill:'rgba(255,255,255,.55)'});
  // Макс внутри (видна голова и плечо), крышка закрывается
  g1bust(c,'max',-60,-230,.55,{blink:k>.6?1:g1blink(t,113),rim:'#ffcf8a'});
  const la=lp(-1.25,0,E.ioS(k));c.save();c.translate(-390,-190);c.rotate(la);c.fillStyle='#1d3a24';RR(c,0,-30,790,40,10);c.fill();c.restore();
  c.restore();}

/* ---------- титры ---------- */
function g1title(c,t,u){const nk=cl(u/.4)*cl((123.91-t)/.25),lk=cl((t-123.91)/.45);
  if(nk>0){txt(c,'ТЕБЯ ЗОВУТ',540,820,{font:'800 44px Man',fill:`rgba(255,255,255,${.8*nk})`,ls:10});g1num(c,'МАКС АНДРЕЕВ',940,{k:nk,s:120,max:980});}
  if(lk>0){c.save();c.globalAlpha=lk;txt(c,'ДУХLESS',540,880,{font:'900 170px Mont',fill:'#ffffff',sw:20,stroke:'rgba(6,8,12,.95)'});txt(c,'ЧАСТЬ 2 →',540,1010,{font:'800 56px Man',fill:'#ffd23f',ls:10,sw:10,stroke:'rgba(6,8,12,.95)'});c.restore();}}
