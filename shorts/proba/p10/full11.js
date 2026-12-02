"use strict";
/* «Духless» v11 — полный ролик (01.12, ночь), без голоса. Сценарий и время — те же, что у v10 (scen10_tl.js, 2:07).
   Стиль: предметы, HUD и субтитры — как в главе 01 v3; места — плоско, крупно, как у Династии; люди — простые, одинаковые весь ролик.
   Код: full11a.js (люди, телефон iOS, цифры, HUD, субтитры), full11b.js (места 0:00–0:42), full11c.js (0:42–2:07).
   Ролик:  N=3810 NW=3 node render.mjs full11 vip <выход.mp4>     Кадры:  node render.mjs full11 vip <папка> shots 2,5,9 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','700 40px Cav','700 40px Osw','600 40px JBM','500 28px JBM','700 40px Play','italic 700 40px Play'];
G1P.sil={sk:'#141820',ss:'#0f1218',sd:'#0b0d12',hair:'bald',brow:'#0b0d12',suit:'#12151c',suitS:'#0d1016',shirt:'#1a1e26',tie:null,eye:'#0b0d12'};
const W1=F10wt;
const G1S=[
 [0,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>g1truck(c,t,{pull:ss(1.1,3.7,t),press:lp(.05,.3,u/4.09),blink:t<.45?1:cl(1-(t-.45)/.25)})],
 [4.09,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{g1soft(c,12,.5,b=>g1truck(b,t,{pull:1,press:.32+u*.02}));const tc=W1(1,'дыш'),calm=t>tc,kc=E.ioS(cl((t-tc)/.5));
   g1phone(c,t,{name:'Скорая помощь',av:'03',avc:'#c8242c',sub:calm?'Оператор':'Экстренный вызов',timer:'00:0'+Math.min(9,Math.floor(u+1)),th:calm?'grey':'red',md:'call',wave:calm?.1:.95,spk:1,k:cl(u/.35),sc:lp(.8,.7,kc),dy:lp(-70,170,kc),clock:'05:52'});G1SUBY=1720;
   if(calm)g1num(c,'ДЫШИТЕ ГЛУБЖЕ',300,{k:cl((t-tc)/.35),s:104,col:'#e6eaee',max:960});}],
 [7.93,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{g1soft(c,16,.62,b=>g1truck(b,t,{pull:1,press:.34}));G1SUBY=1600;const a=W1(2,'работ'),b=W1(2,'друг'),d=W1(2,'денег');
   g1pass(c,540,400,1.45,cl((t-a)/.35),t>a+.45);g1contact(c,540,860,1.25,cl((t-b)/.35));g1bankcard(c,540,1330,1.4,cl((t-d)/.35),t>d+.4);G1SUBY=1700;}],
 [10.49,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{const tw=12.95;if(t<tw){g1truck(c,t,{pull:1-E.ioS(cl(u/2.2)),press:.34,blink:ss(tw-.45,tw-.15,t)});
   c.save();c.globalCompositeOperation='screen';for(let i=0;i<8;i++){const y=(H1(i)*HH+t*900)%HH;c.fillStyle='rgba(255,255,255,.07)';c.fillRect(0,y,WW,6+H1(i+2)*14);}c.restore();g1fl(c,(t-(tw-.25))*4,'#fff4e0');}
   else{const k=E.ioC(cl((t-tw)/.5)),x=lp(WW,0,k),tmp=BUF[1];reset(tmp);G1CW(tmp,t);c.save();reset(c);g1truck(c,t,{pull:0,press:.34,blink:1});c.beginPath();c.rect(x,0,WW-x,HH);c.clip();c.drawImage(tmp.canvas,0,0);c.restore();
     g1fl(c,.8*(1-k),'#fff4e0');}}],
 [13.73,'МОСКВА-СИТИ · УТРО',(c,t,u)=>{G1CW(c,t);const N=[['все','Шеф','Зайди ко мне. Есть дело.','#5e5ce6'],['вокруг','Миша','Брат, выручай. Срочно!','#ff9f0a'],['хотят','Вадим','Вечером в VELVET?','#34c759']];
   N.forEach(([p,n,m,ic],i)=>g1notif(c,120+i*196,cl((t-W1(4,p))/.3),n,m,{ic}));}],
 [17.64,'МОСКВА-СИТИ · УТРО',(c,t,u)=>{g1soft(c,10,.45,b=>G1CW(b,t));const up=E.ioS(cl((t-W1(5,'доход')+.1)/.3));
   g1num(c,'29',lp(780,520,up),{k:cl(u/.3),s:lp(330,210,up),cap:'ЛЕТ',cs:lp(46,34,up)});const k2=cl((t-W1(5,'пять'))/.35);if(k2>0)g1num(c,'€ █00 000',960,{k:k2,s:150,col:'#ffd23f',cap:'В ГОД',cs:36});}],
 [20.20,'КАБИНЕТ ШЕФА · ВЕЧЕР',(c,t,u)=>{const z=lp(1,1.06,u/1.56);g1push(c,540,880,z,()=>{dpRoom(c,t);dpChief(c,t,{blink:g1blink(t,20.9)});dpDesk(c,t);dpLamp(c,t);const k=ss(.25,1.2,u);dpPaper(c,k,t);
   dpArm(c,-1,420,1210);dpArm(c,1,lp(650,700,eo(k)),lp(1205,1250,eo(k)));});}],
 [21.76,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»',(c,t,u)=>{g1village(c,t,{z:lp(.4,.78,E.ioS(cl(u/1.55))),a:t*.06,lamps:.25+u*.2});g1fl(c,.7-u*3,'#ffe2b0');}],
 [23.31,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»',(c,t,u)=>g1village(c,t,{z:lp(.78,2.1,E.inQ(cl(u/1.74))),a:t*.06,lamps:.55+u*.25,cy:lp(960,1240,E.inQ(cl(u/1.74)))})],
 [25.05,'БАНК «МЕГАПОЛИС»',(c,t,u)=>g1c1(c,'doc',8.6+u*1.8/1.75,cl(u/1.75))],
 [26.80,'ТВЕРСКАЯ · НОЧЬ',(c,t,u)=>{const k=E.ioS(cl(u/1.35));P11.tver(c,t,{E:[lp(1050,1330,k),lp(-175,-165,k),lp(0,2250,E.inQ(cl(u/1.35)))],T:[lp(200,1700,k),lp(-1500,-190,k),lp(16000,3150,k)]});if(u>1.05)g1fl(c,(u-1.05)*3.2,'#ffc6e6');}],
 [28.15,'КЛУБ МИШИ · СТРОЙКА',(c,t,u)=>{const tk=W1(8,'касс')-.05;if(t<tk){const nk=W1(8,'клуб'),on=t>nk&&t<nk+1.1?(.6+.4*Math.sin(t*40)*Math.sin(t*13)):0;
     g1push(c,540,900,lp(1,1.05,u/2.8),()=>{g1club(c,t,{neon:on});g1bust(c,'misha',470,720,1.05,{mouth:{open:g1talk(t,28.3,tk-.2)},brow:.2,blink:g1blink(t,29.2),rim:'#ffcf8a'});});g1fl(c,.9-u*3,'#ffc6e6');}
   else g1c1(c,'till',14+(t-tk)*2.8/(32.35-tk),cl((t-tk)/(32.35-tk)));}],
 [32.35,'МОСКВА-СИТИ · НОЧЬ',(c,t,u)=>g1push(c,540,960,lp(1,1.05,u/2.27),()=>{g1vip(c,t);g1bust(c,'max',300,780,.86,{look:1,mouth:{smile:.3},rim:'#ff7ac0',blink:g1blink(t,33.4)});
   g1bust(c,'vadim',790,760,.9,{look:-1,mouth:{smile:.8,open:g1talk(t,32.5,33.6)*.5},rim:'#8ab8ff'});})],
 [34.62,'МОСКВА-СИТИ · НОЧЬ',(c,t,u)=>g1c1(c,'transfer',19.4+u*2.2/2.44,cl(u/2.44))],
 [37.06,'VELVET · НОЧЬ',(c,t,u)=>{if(t<38.3)g1c1(c,'card',21.6+u*1.2/1.24,cl(u/1.24));else g1c1(c,'pay',24+(t-38.3)*1.9/1.63,cl((t-38.3)/1.63));}],
 [39.93,'МОСКВА · ВЕЧЕР',(c,t,u)=>{g1push(c,540,900,lp(1,1.06,u/2.63),()=>{g1eve(c,t);g1bust(c,'yulia',540,740,1.08,{brow:.25,mouth:{smile:.15},blink:g1blink(t,40.9),look:-.3,rim:'#ffb070'});});F10splash(c,cl((t-41.75)/.81),5);}],
 [42.56,'МОСКВА · ВЕЧЕР',(c,t,u)=>{c.fillStyle='#b80f1a';c.fillRect(0,0,WW,HH);c.fillStyle='#8f0a14';for(let i=0;i<14;i++){const x=H1(i)*WW,len=(300+H1(i+5)*1200)*cl(u/1.5);c.fillRect(x,0,30+H1(i+2)*50,len);c.beginPath();c.arc(x+30,len,30,0,TAU);c.fill();}
   c.fillStyle='rgba(255,120,110,.2)';c.fillRect(0,0,WW,600);g1num(c,'19',860,{k:cl(u/.3),s:520,col:'#ffffff',cap:'ЛЕТ',cs:50});}],
 [44.29,'РЕСТОРАН «ПУШКИН» · ВЕЧЕР',(c,t,u)=>g1push(c,540,960,lp(1,1.06,u/1.73),()=>g1furScene(c,t,u))],
 [46.02,'БАР «КВАРТАЛ 44» · 21:00',(c,t,u)=>{const ws=[['СЛАБЫЙ','слаб',520],['ЖАДНЫЙ','жадн',640],['ВЫСОКОМЕРНЫЙ','высокомер',760]];const t0=W1(12,'тебе');let n=0;for(const w of ws)if(t>W1(12,w[1]))n++;
   g1push(c,540,960,lp(1,1.05,u/3.64),()=>g1bar(c,t,u,{yt:g1talk(t,t0,49.4)*.8,ybr:-.5,mbr:n/3,mbl:g1blink(t,47.1)}));
   for(const [s,p,y] of ws){const k=(t-W1(12,p))/.3;if(k>0)g1num(c,s,y,{k,s:84,max:620,col:'#ffffff',from:1.6});}}],
 [49.66,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{g1soft(c,8,.25,b=>g1hall(b,t));const nk=cl((t-50.45)/.3);g1bust(c,'clown',540,760,1.05,{nonose:true,mouth:{smile:.2},brow:.5,blink:g1blink(t,50.0)});
   if(nk>0){const s=E.outB(nk)*1.05;c.fillStyle='#e01e1e';c.beginPath();c.arc(540,760+52*1.05,26*s,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.arc(540-9*s,760+43*1.05,7*s,0,TAU);c.fill();}}],
 [51.06,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{const k=u/1.59;g1hall(c,t);g1full(c,'yulia',lp(700,640,k),lp(1700,1560,k),lp(900,720,k),{view:'back',walk:(t*1.1+.5)%1});g1full(c,'clown',lp(420,480,k),lp(1840,1620,k),lp(1150,900,k),{view:'back',walk:(t*1.1)%1});}],
 [52.65,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{g1grad(c,[[0,'#8fb6ae'],[1,'#6f9890']]);c.strokeStyle='rgba(255,255,255,.18)';c.lineWidth=4;for(let x=-400;x<WW+400;x+=140){c.beginPath();c.moveTo(540+(x-540)*.4,500);c.lineTo(x,HH);c.stroke();}for(let y=520;y<HH;y+=lp(40,140,(y-500)/1400)*1.6){c.beginPath();c.moveTo(0,y);c.lineTo(WW,y);c.stroke();}
   c.fillStyle='rgba(0,0,0,.25)';c.beginPath();c.ellipse(760,1500,300,60,0,0,TAU);c.fill();c.fillStyle='#3fb34f';c.beginPath();c.moveTo(660,-20);c.lineTo(880,-20);c.lineTo(900,1250);c.lineTo(640,1250);c.closePath();c.fill();c.fillStyle='#2a7a35';c.beginPath();c.moveTo(800,-20);c.lineTo(880,-20);c.lineTo(900,1250);c.lineTo(810,1250);c.closePath();c.fill();
   for(let i=0;i<9;i++){c.fillStyle=['#ffd23f','#ff4a4a','#3aa0ff'][i%3];c.beginPath();c.arc(690+H1(i)*170,80+i*125,16,0,TAU);c.fill();}
   c.fillStyle='#ffd23f';RR(c,620,1210,300,70,20);c.fill();c.fillStyle='rgba(0,0,0,.15)';for(let x=630;x<920;x+=40)c.fillRect(x,1214,14,62);
   c.fillStyle='#2a1a14';c.beginPath();c.moveTo(980,1560);c.lineTo(260,1560);c.quadraticCurveTo(170,1560,170,1500);c.lineTo(980,1500);c.closePath();c.fill();
   c.fillStyle='#e01e1e';c.beginPath();c.moveTo(980,1510);c.lineTo(980,1330);c.quadraticCurveTo(900,1270,760,1280);c.quadraticCurveTo(560,1290,420,1320);c.quadraticCurveTo(190,1350,180,1460);c.quadraticCurveTo(178,1510,240,1510);c.closePath();c.fill();
   c.fillStyle='#b01414';c.beginPath();c.moveTo(980,1510);c.lineTo(980,1330);c.quadraticCurveTo(900,1300,820,1310);c.lineTo(760,1510);c.closePath();c.fill();
   c.fillStyle='rgba(255,255,255,.4)';c.beginPath();c.ellipse(320,1360,90,24,-.2,0,TAU);c.fill();
   c.strokeStyle='#fff';c.lineWidth=10;c.lineCap='round';for(let i=0;i<3;i++){c.beginPath();c.moveTo(600+i*50,1300);c.lineTo(640+i*50,1340);c.moveTo(640+i*50,1300);c.lineTo(600+i*50,1340);c.stroke();}
   const fk=cl(u/1.3),bx=lp(420,360,fk)+60*Math.sin(u*3),by=lp(-200,1460,E.inQ(fk)),br=lp(.9,-.15,fk)+.3*Math.sin(u*4)*(1-fk);c.save();c.translate(bx,by);c.rotate(br);c.scale(.9,lp(.6,.9,fk));c.drawImage(F10billTex(),-310,-132);c.restore();
   if(fk>=1){c.fillStyle='rgba(0,0,0,.2)';c.beginPath();c.ellipse(360,1520,260,24,0,0,TAU);c.fill();}}],
 [54.36,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{g1soft(c,6,.15,b=>g1hall(b,t));c.save();c.translate(330,1830);c.rotate(-.15);c.scale(.55,.55);c.drawImage(F10billTex(),-310,-132);c.restore();
   g1full(c,'clown',740,1840,1100,{view:'side',d:-1,bend:.85*ss(.15,1.2,u)});
   c.save();c.filter='blur(6px)';for(let i=0;i<6;i++){const x=60+i*190,y=1840+20*Math.sin(i),r=120+H1(i)*30;c.fillStyle='#1c2428';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle=['#2a1e18','#c9a46a','#3a2a20','#1a1a1a'][i%4];c.beginPath();c.arc(x,y-30,r*.92,Math.PI,TAU);c.fill();}c.restore();}],
 [56.07,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{g1soft(c,10,.5,b=>{g1hall(b,t);g1full(b,'clown',740,1840,1100,{view:'side',d:-1,bend:.85});});g1num(c,'€ █00 000',620,{k:cl(u/.3),s:120,col:'#ffd23f',cap:'В ГОД',cs:32});
   g1num(c,'100 $',1000,{k:cl((u-.45)/.3),s:230,col:'#ff4a3d',cap:'ПОД НОГИ',cs:36});}],
 [57.97,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>{if(t<59.97)g1push(c,540,900,lp(1,1.08,u/2),()=>g1wc(c,t,{mirror:m=>g1bust(m,'clown',540,600,.95,{nonose:true,brow:.7,mouth:{},blink:g1blink(t,58.9),rim:'#d6f3ff'})}));
   else g1push(c,720,1100,lp(1.5,1.7,(t-59.97)/2),()=>g1wc(c,t,{nose:cl((t-60.1)/.4),mirror:m=>g1bust(m,'clown',540,600,.95,{nonose:true,brow:.7})}));}],
 [61.98,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>{g1soft(c,10,.25,b=>g1wc(b,t,{}));g1bust(c,'lyosha',540,740,1.12,{mouth:{open:g1talk(t,62.1,63.9,9)*.7,smile:.6},blink:g1blink(t,63.1),look:.2,rim:'#d6f3ff'});}],
 [64.17,'БОЛЬНИЦА · ПАЛАТА',(c,t,u)=>{g1grad(c,[[0,'#cfe2e8'],[1,'#9fb8be']]);c.fillStyle='#f2f6f6';c.fillRect(140,200,800,780);c.fillStyle=LG(c,0,220,0,960,[[0,'#bfe0ff'],[1,'#ffe6c8']]);c.fillRect(170,230,740,720);c.fillStyle='#e8eef0';c.fillRect(530,230,20,720);c.fillRect(170,580,740,18);
   g1glow(c,540,600,600,'#fff6e0',.4);const nk=cl((t-64.7)/.35),dim=ss(65.6,66.4,t)*.18;
   g1bust(c,'clown',330,860,.82,{nonose:true,look:1,mouth:{smile:lp(.2,.9,nk)},brow:.3});g1bust(c,'lyosha',760,900,.82,{look:-1,mouth:{smile:lp(.5,1,nk),open:nk>0&&nk<1?.4:0},blink:g1blink(t,66.2)});
   if(nk>0){const x=lp(330,760,E.ioS(nk)),y=lp(860+52*.82,900+52*.82,E.ioS(nk))-180*Math.sin(nk*Math.PI);c.fillStyle='#e01e1e';c.beginPath();c.arc(x,y,24,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.arc(x-8,y-8,7,0,TAU);c.fill();}
   g1dk(c,dim);}],
 [67.26,'ЛЕНИНГРАДСКИЙ ВОКЗАЛ · НОЧЬ',(c,t,u)=>g1push(c,540,900,lp(1,1.08,u/3.74),()=>{g1station(c,t,{});g1side(c,'yulia',300,780,1.0,{d:1,mouth:{open:g1talk(t,67.4,70.8)*.8},rim:'#ffe0a8'});g1side(c,'max',800,780,1.0,{d:-1,rim:'#ffe0a8',blink:g1blink(t,69.3)});})],
 [71.00,'ЛЕНИНГРАДСКИЙ ВОКЗАЛ · НОЧЬ',(c,t,u)=>{g1soft(c,12,.35,b=>g1station(b,t,{}));c.fillStyle='rgba(160,10,20,.32)';c.fillRect(0,0,WW,HH);
   g1push(c,540,800,lp(1,1.1,u/3.38),()=>g1bust(c,'max',540,760,1.1,{mouth:{open:g1talk(t,71.1,73.6)*.7,smile:.25},brow:-.45,rim:'#ff5a4a',blink:g1blink(t,72.6)}));}],
 [74.38,'ЛЕНИНГРАДСКИЙ ВОКЗАЛ · НОЧЬ',(c,t,u)=>{g1soft(c,8,.3,b=>g1station(b,t,{go:cl((u-.3)/2)}));g1bust(c,'yulia',540,760,1.08,{mouth:{open:g1talk(t,74.5,76.4)*.7},brow:.55,blink:g1blink(t,75.9),rim:'#ffe0a8'});}],
 [76.64,'МОСКВА · 2012',(c,t,u)=>{g1grad(c,[[0,'#140608'],[1,'#060203']]);const sh=Math.sin(t*50)*4*ss(76.9,77.2,t);c.save();c.translate(sh,0);g1bust(c,'max',540,1000,.95,{brow:1,blink:g1blink(t,78.1),rim:'#ff5a4a'});c.restore();
   [['Шеф','Пропущенный вызов (3)'],['Миша','Пропущенный вызов (7)'],['Вадим','Где мои деньги?']].forEach(([n,m],i)=>g1notif(c,120+i*196,cl((t-76.85-i*.4)/.3),n,m,{red:1,ic:'#ff3b30',when:'только что'}));}],
 [78.92,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ» · ПОД ЗЕМЛЁЙ',(c,t,u)=>g1village(c,t,{xr:1,z:lp(.55,1.15,E.ioS(cl(u/2.31))),a:t*.06})],
 [81.23,'БАНК «МЕГАПОЛИС»',(c,t,u)=>g1report(c,t,cl(u/.5),t-W1(21,'полигон'))],
 [83.54,'КАБИНЕТ ШЕФА · УТРО',(c,t,u)=>{const tu=W1(21,'уволен');dpRoom(c,t);g1bust(c,'chief',540,620,.85,{brow:-1,mouth:{open:g1talk(t,W1(21,'вы')-.05,85.8)*.8},rim:'#ffc3a8'});
   G1SUBY=1640;g1pass(c,540,1100,1.05,cl((t-(tu-.45))/.35),false);if(t>tu){const k=t-tu,s=lp(2.2,1,E.outC(cl(k/.3)));c.save();c.translate(560,1120);c.rotate(-.18);c.scale(s,s);c.globalAlpha=cl(k/.1);c.strokeStyle='rgba(200,20,30,.92)';c.lineWidth=12;RR(c,-230,-70,460,140,16);c.stroke();txt(c,'УВОЛЕН',0,26,{font:'900 84px Mont',fill:'rgba(200,20,30,.94)'});c.restore();}}],
 [86.02,'КЛУБ МИШИ · СТРОЙКА',(c,t,u)=>g1push(c,540,960,lp(1,1.06,u/1.71),()=>{g1club(c,t,{neon:0});c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,WW,HH);
   for(let i=0;i<10;i++){const row=i%2,x=110+i*96+30*Math.sin(i*2),y=row?1560:1760,h=(row?560:760)*(.9+.2*H1(i));g1full(c,'sil',x,y,h,{view:'back',rim:'#ffcf8a',shadow:false,walk:row?null:(t*.3+i*.2)%1});}})],
 [87.73,'ШЕРЕМЕТЬЕВО · НОЧЬ',(c,t,u)=>g1board(c,t,u)],
 [89.43,'',(c,t,u)=>{g1grad(c,[[0,'#06070a'],[1,'#0c0e14']]);const off=t>90.15;g1phone(c,t,{name:'Миша',av:'М',avc:'#ff9f0a',sub:'вызов…',th:off?'red':'grey',md:off?'off':'call',k:cl(u/.3),sc:.8,dy:-70,clock:'04:12'});G1SUBY=1720;}],
 [91.32,'КВАРТИРА · НОЧЬ',(c,t,u)=>g1push(c,540,1100,lp(1,1.08,u/1.75),()=>g1bag(c,t,u))],
 [93.06,'КВАРТИРА · НОЧЬ',(c,t,u)=>{g1grad(c,[[0,'#1a0808'],[1,'#080303']]);const sh=g1talk(t,93.2,94.7,13);
   for(let i=0;i<26;i++){const a=sh*(.4+.6*Math.abs(Math.sin(t*14+i*.7))),hh=20+380*a;c.fillStyle=`rgba(255,${60-40*a|0},40,${.5+.5*a})`;RR(c,320+i*18,960-hh/2,10,hh,5);c.fill();}
   c.save();c.translate(sn(t,1)*8*sh,0);g1side(c,'vadim',220,760,1.0,{d:1,mouth:{open:sh},brow:-1,rim:'#ff7a5a'});c.restore();g1side(c,'max',860,760,1.0,{d:-1,brow:-.3,rim:'#ff7a5a'});}],
 [94.81,'КВАРТИРА · НОЧЬ',(c,t,u)=>{g1grad(c,[[0,'#140808'],[1,'#060303']]);g1bust(c,'max',540,820,1.05,{mouth:{smile:.55},brow:-.5,look:.4,rim:'#ff7a5a'});
   for(let i=0;i<12;i++){const ph=u*1.3+H1(i),x=(H1(i*3)*1300-100)+Math.sin(ph*3+i)*80,y=(ph*900+H1(i)*1900)%2100-100;c.save();c.translate(x,y);c.rotate(ph*3+i);c.scale(.32,.32);c.drawImage(F10billTex(),-310,-132);c.restore();}
   const k=(t-W1(23,'помучайся'))/.35;if(k>0)g1num(c,'ПОМУЧАЙСЯ',360,{k,s:150,col:'#ff3b30',max:980});}],
 [96.74,'',(c,t,u)=>{g1grad(c,[[0,'#06070a'],[1,'#0c0e14']]);const off=t>97.55;g1phone(c,t,{name:'Вадим',av:'В',avc:'#34c759',sub:'вызов…',th:off?'red':'blue',md:off?'off':'call',k:cl(u/.3),sc:.8,dy:-70,clock:'08:14'});G1SUBY=1720;}],
 [98.15,'МОСКВА · УТРО',(c,t,u)=>{g1lastWin(c,t,ss(99.3,99.9,t));g1dk(c,cl((t-100.1)/.7)*.95);}],
 [100.89,'ДЕТСКАЯ БОЛЬНИЦА · НОЧЬ',(c,t,u)=>{const k=cl(u/3.78);g1hall(c,t,{night:1,reanim:1});g1full(c,'max',lp(440,470,k),lp(1880,1460,k),lp(1180,720,k),{view:'back',walk:(t*1)%1,rim:'#ff8a8a'});
   c.fillStyle='#16171b';const bx=lp(440,470,k)+lp(150,92,k),by=lp(1880,1460,k)-lp(380,232,k);RR(c,bx-lp(80,50,k),by,lp(160,100,k),lp(120,74,k),12);c.fill();g1dk(c,1-u/.45);}],
 [104.67,'ДЕТСКАЯ БОЛЬНИЦА · НОЧЬ',(c,t,u)=>{const k=cl(u/2.06);g1push(c,540,700,2.1,()=>{g1hall(c,t,{night:1,reanim:1});c.fillStyle='#16171b';RR(c,560,935,70,48,6);c.fill();c.fillStyle='rgba(255,255,255,.15)';c.fillRect(566,945,58,4);});
   g1full(c,'max',540,lp(1500,2050,k),lp(700,1300,k),{view:'front',walk:(t)%1,rim:'#ff8a8a',mouth:{}});}],
 [106.73,'МОСКВА · НОЧЬ',(c,t,u)=>{g1push(c,540,960,lp(1,1.06,u/2.07),()=>g1street(c,t,{police:1}));g1rain(c,t);}],
 [108.80,'МОСКВА · НОЧЬ',(c,t,u)=>{g1soft(c,8,.35,b=>g1street(b,t,{police:1}));g1bust(c,'yulia',540,780,1.08,{brow:-.9,mouth:{open:g1talk(t,109.0,110.8)*.6},look:-.5,rim:'#7aa8ff'});g1rain(c,t,120,.45);
   const k=(t-W1(27,'помойк'))/.35;if(k>0)g1num(c,'НА ПОМОЙКЕ',330,{k,s:140,col:'#ff3b30',max:980});}],
 [111.05,'МОСКВА · НОЧЬ',(c,t,u)=>g1dump(c,t,cl(u/1.5))],
 [112.65,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{g1truck(c,t,{pull:1,press:lp(.36,.6,u/1.79),blink:t<113.5?1:cl(1-(t-113.5)/.25)});g1fl(c,.5-u*2,'#ffb070');}],
 [114.44,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{g1truck(c,t,{pull:lp(1,.55,E.ioS(cl(u/3))),press:.6+Math.min(u,.25)*.08,blink:g1blink(t,115.8)});g1dk(c,.3*cl(u/2.4));}],
 [117.67,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{g1soft(c,12,.6,b=>g1truck(b,t,{pull:.55,press:.62}));g1phone(c,t,{name:'Юля',av:'Ю',avc:'#c8242c',sub:'входящий вызов',th:'warm',md:'in',k:cl(u/.35),sc:.8,dy:-70,clock:'05:58'});G1SUBY=1720;}],
 [119.57,'МОСКВА · РАССВЕТ',(c,t,u)=>{const k=cl(u/2.07);g1street(c,t,{dawn:1,truck:lp(1100,980,k)});g1full(c,'max',lp(520,520,k),lp(1840,1560,k),lp(1150,820,k),{view:'back',walk:(t*.9)%1,rim:'#ffd0a0'});}],
 [121.64,'МОСКВА · РАССВЕТ',(c,t,u)=>{g1soft(c,lp(0,10,cl(u/1.2)),lp(0,.45,cl(u/1.2)),b=>{g1street(b,t,{dawn:1,truck:980});g1full(b,'max',520,1560,820,{view:'back',walk:(t*.9)%1,rim:'#ffd0a0'});});g1title(c,t,u);g1dk(c,cl((t-SCEN10.T+.5)/.5));}],
];
// Сити утром (и в шторке)
function G1CW(c,t){const u=t-13.73;g1push(c,540,900,lp(1,1.06,cl(u/3.9)),()=>{g1cityWin(c,t,{px:-20*u});g1bust(c,'max',540,800,1.08,{blink:t<13.95?1:Math.max(cl(1-(t-13.95)/.25),g1blink(t,15.9)),look:lp(0,.4,cl(u/3)),rim:'#ffd0a0'});});}
// склейки со смазом
const G1NOSM=new Set([0,4.09,13.73,17.64,28.15,42.56,59.97,89.43,96.74,98.15,100.89,114.44,117.67,121.64]);
function g1smear(c,t){let best=null;for(let i=1;i<G1S.length;i++){const B=G1S[i][0];if(G1NOSM.has(B))continue;const d=t-B;if(d>=-.12&&d<.12){best=[d,i];break;}}
  if(!best)return;const [d,i]=best,dir=i%2?1:-1,k=d<0?(d+.12)/.12:1-d/.12,cv=BUF[0];reset(cv);cv.drawImage(c.canvas,0,0);reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);
  c.save();c.filter=`blur(${(20*k).toFixed(0)}px)`;c.drawImage(cv.canvas,(d<0?-1:1)*dir*k*280,0);c.restore();}

CLIP.init=async()=>{banner&&banner();signTex&&signTex();txtPts&&txtPts();F10billTex();g1villTex(false);g1villTex(true);g1bagT();};
CLIP.draw=(c,t,i)=>{reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);G1SUBY=1400;let k=0;while(k+1<G1S.length&&t>=G1S[k+1][0])k++;const [a,lab,fn]=G1S[k];
  c.save();fn(c,t,t-a);c.restore();reset(c);g1smear(c,t);vignette(c,.4);
  if(t<121.64)g1hud(c,t,lab);g1sub(c,t);grain(c,i||0,.045);};
