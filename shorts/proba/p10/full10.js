"use strict";
/* «Духless» v10 — полный ролик под Династию (01.12, ночь), без голоса: картинка, субтитры по словам, HUD.
   Сценарий и время — dlx8/scen10.py (окно scen10_tl.js: python3 dlx8/scen10.py js > scen10_tl.js). Сцены — full10a.js, full10b.js.
   Ролик:  N=3810 NW=3 node render.mjs full10 all <выход.mp4>     Кадры:  node render.mjs full10 all <папка> shots 2,5,9 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','700 40px Cav','700 40px Osw','300 40px Osw','600 40px JBM','500 28px JBM','700 40px Play','italic 700 40px Play'];

const F10T=SCEN10.T;
// фон: прежняя сцена, размытая и затемнённая
function F10soft(c,px,dk,fn){const b=BUF[1];reset(b);b.fillStyle='#000';b.fillRect(0,0,WW,HH);fn(b);reset(c);c.save();c.filter=`blur(${px}px) brightness(${1-dk})`;c.drawImage(b.canvas,0,0);c.restore();}
const F10DK=(c,a)=>{if(a<=0)return;c.save();reset(c);c.fillStyle=`rgba(0,0,0,${cl(a)})`;c.fillRect(0,0,WW,HH);c.restore();};
const F10FL=(c,a,col='#ffffff')=>{if(a<=0)return;c.save();reset(c);c.globalCompositeOperation='screen';c.fillStyle=rgba(col,cl(a));c.fillRect(0,0,WW,HH);c.restore();};

/* ---------- сцены по времени: [начало, место в HUD, рисовать(c,t,u)] ---------- */
const F10S=[
 [0,'МУСОРОВОЗ · МОСКВА',(c,t)=>truck(c,t)],
 [4.09,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{F10soft(c,10,.35,b=>truck(b,4.09+u*.35));const calm=t>5.92;
   F10phone(c,t,{name:'Скорая',av:'03',sub:calm?'Оператор':'Экстренный вызов',th:calm?'grey':'red',md:'call',wave:calm?.12:.95,timer:'00:0'+Math.min(9,Math.floor(u+3)),k:cl(u/.35),sc:calm?lp(1,.9,E.ioS(cl((t-5.92)/.6))):1,dy:calm?lp(0,420,E.ioS(cl((t-5.92)/.6))):0,ang:-.05+(calm?0:.008*Math.sin(t*31)),clock:'03:47'});
   if(calm){F10DK(c,.45*cl((t-5.92)/.3));F10big(c,'ДЫШИТЕ ГЛУБЖЕ',430,{st:'flat',s:118,k:cl((t-5.92)/.35),col:'#d6dbe0',w:500,ls:14,from:1.08});}}],
 [7.93,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{F10soft(c,14,.55,b=>truck(b,4.6+u*.2));F10icons(c,t);}],
 [10.49,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{truck(c,lp(4.2,5.3,cl(u/2.46)));
   if(t>=12.95){const k=E.ioC(cl((t-12.95)/.5)),x=lp(WW,0,k),tmp=BUF[1];reset(tmp);F10win(tmp,t-13.73);
     c.save();reset(c);c.beginPath();c.rect(x,0,WW-x,HH);c.clip();c.drawImage(tmp.canvas,0,0);c.restore();
     if(k<1){c.save();reset(c);c.globalCompositeOperation='screen';c.fillStyle=LG(c,x-60,0,x+20,0,[[0,'rgba(255,220,180,0)'],[.7,'rgba(255,230,200,.85)'],[1,'rgba(255,255,255,0)']]);c.fillRect(x-60,0,80,HH);c.restore();}}}],
 [13.73,'МОСКВА-СИТИ · УТРО',(c,t)=>F10win(c,t-13.73)],
 [17.64,'МОСКВА-СИТИ · УТРО',(c,t,u)=>{F10soft(c,9,.45,b=>F10win(b,t-13.73));const k2=cl((t-19.08)/.35),up=E.ioS(cl((t-18.83)/.3));
   F10big(c,'29',lp(860,560,up),{k:cl(u/.3),s:lp(330,200,up),cap:'ЛЕТ',cs:lp(44,32,up)});
   if(k2>0)F10big(c,'€ █00 000',1000,{k:k2,s:150,cap:'В ГОД',cs:36,shine:cl((t-18.9)/.8)});}],
 [20.20,'КАБИНЕТ ШЕФА · ВЕЧЕР',(c,t,u)=>F10office(c,u)],
 [21.76,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»',(c,t,u)=>{const k=cl(u/1.55);C7.paradise(c,t,k*.9);
   if(k>.78){const z=1+3*E.inQ((k-.78)/.22),b=BUF[0];reset(b);b.drawImage(c.canvas,0,0);reset(c);c.save();c.translate(560,1250);c.scale(z,z);c.translate(-560,-1250);c.filter=`blur(${((z-1)*4).toFixed(1)}px)`;c.drawImage(b.canvas,0,0);c.restore();F10FL(c,(k-.85)*3,'#ffe2b0');}}],
 [23.31,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»',(c,t,u)=>{F10village(c,cl(u/1.74),{z0:-500,z1:1300,t});F10FL(c,.6-u*2.4,'#ffe2b0');}],
 [25.05,'БАНК «МЕГАПОЛИС»',(c,t,u)=>C7.sign(c,8.6+u,cl(u/1.75))],
 [26.80,'ТВЕРСКАЯ · НОЧЬ',(c,t,u)=>{const k=E.ioS(cl(u/1.35));P11.tver(c,t,{E:[lp(1050,1330,k),lp(-175,-165,k),lp(0,2250,E.inQ(cl(u/1.35)))],T:[lp(200,1700,k),lp(-1500,-190,k),lp(16000,3150,k)]});
   if(u>1.05)F10FL(c,(u-1.05)*3.2,'#ffc6e6');}],
 [28.15,'КЛУБ МИШИ · СТРОЙКА',(c,t,u)=>{F10site(c,t,{t0:28.15,tN:29.49,tB:30.62,tP:30.83,tA:31.65});F10FL(c,.9-u*3,'#ffc6e6');}],
 [32.35,'МОСКВА-СИТИ · НОЧЬ',(c,t,u)=>F10nightWin(c,t,u)],
 [34.62,'МОСКВА-СИТИ · НОЧЬ',(c,t,u)=>C7.invest(c,19.7+u,cl(u/2.44))],
 [37.06,'VELVET · НОЧЬ',(c,t,u)=>C7.pay(c,23.0+u,cl(u/2.87))],
 [39.93,'МОСКВА · ВЕЧЕР',(c,t,u)=>{F10street(c,t,{md:'night',cz:lp(0,120,u/2.6),man:{who:'yulia',view:'side',walk:(t*.9)%1,x:lp(-330,240,u/2.63),z:640}});F10splash(c,cl((t-41.75)/.81),5);}],
 [42.56,'МОСКВА · ВЕЧЕР',(c,t,u)=>{c.fillStyle='#b80f1a';c.fillRect(0,0,WW,HH);c.save();c.globalCompositeOperation='multiply';c.drawImage(F10furTex(),0,0);c.restore();
   c.fillStyle=LG(c,0,0,0,HH,[[0,'rgba(255,120,110,.25)'],[1,'rgba(40,0,0,.5)']]);c.fillRect(0,0,WW,HH);F10big(c,'19',900,{st:'flat',k:cl(u/.3),s:560,col:'#fff4ea',w:700,ls:0,glow:'rgba(60,0,0,.8)',gb:40,cap:'ЛЕТ',cs:44,cy:290});vignette(c,.75);}],
 [44.29,'РЕСТОРАН · ВЕЧЕР',(c,t,u)=>F10fur(c,t,cl(u/1.73))],
 [46.02,'БАР «КВАРТАЛ 44» · 21:00',(c,t,u)=>{F10bar(c,t,u);const W_=[['СЛАБЫЙ','слаб',560],['ЖАДНЫЙ','жадн',680],['ВЫСОКОМЕРНЫЙ','высокомер',800]];
   for(const [s,p,y] of W_){const k=(t-F10wt(12,p))/.3;if(k>0)F10big(c,s,y,{st:'flat',x:650,k,s:84,col:'#ffffff',w:700,ls:6,glow:'rgba(255,40,120,.75)',gb:30,from:1.6,sh:Math.max(0,1-k*2)*.5});}}],
 [49.66,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>F10costume(c,t,cl(u/1.4),cl((t-50.45)/.35))],
 [51.06,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>F10clownWalk(c,t,cl(u/1.59))],
 [52.65,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>F10floor(c,t,u)],
 [54.36,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>F10bow(c,t,u)],
 [56.07,'ДЕТСКАЯ БОЛЬНИЦА',(c,t,u)=>{F10soft(c,10,.5,b=>F10bow(b,t,1.7));F10big(c,'€ █00 000',640,{k:cl(u/.3),s:118,cap:'В ГОД',cs:30,a:.85});
   F10big(c,'100 $',1010,{st:'flat',k:cl((u-.45)/.3),s:220,col:'#ffffff',w:700,ls:2,glow:'rgba(255,40,30,.7)',gb:40,cap:'ПОД НОГИ',cs:34});}],
 [57.97,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>F10sink(c,t,cl(u/2))],
 [59.97,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>F10sink(c,t,cl(u/2),{nose:1})],
 [61.98,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>F10lyosha(c,t,u)],
 [64.17,'БОЛЬНИЦА · ТУАЛЕТ',(c,t,u)=>F10lyosha(c,t,u,{away:1})],
 [67.26,'ВОКЗАЛ · НОЧЬ',(c,t,u)=>F10vok(c,t,u,{pz:.8*E.ioS(cl(u/3.74))})],
 [71.00,'ВОКЗАЛ · НОЧЬ',(c,t,u)=>F10vok(c,t,u,{pz:lp(.8,1,E.ioS(cl(u/3.38))),red:cl(u/.25)})],
 [74.38,'ВОКЗАЛ · НОЧЬ',(c,t,u)=>F10vok(c,t,u,{pz:1,go:cl((u-.25)/.6)})],
 [76.64,'МОСКВА · 2012',(c,t,u)=>F10ring(c,t,u)],
 [78.92,'ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»',(c,t,u)=>F10village(c,cl(u/2.31),{z0:900,z1:2100,y:-1250,tz:1700,gate:-1,x:cl((t-79.45)/.7),t})],
 [81.23,'БАНК «МЕГАПОЛИС»',(c,t,u)=>F10paper(c,t,cl(u/2.31),{tex:K7.doc('rep','Заключение экспертизы',{sub:'Грунт · посёлок «Рай миллионеров»'}),st:'ПОЛИГОН ХИМОРУЖИЯ',sub:'1930-е',k:t-81.85,sx:540,sy:960})],
 [83.54,'БАНК «МЕГАПОЛИС»',(c,t,u)=>F10paper(c,t,cl(u/2.48),{tex:F10passTex(t>84.25&&!(t<84.5&&Math.sin(t*60)>0)),w:88,d:55,st:'УВОЛЕН',k:t-F10wt(21,'уволен'),sx:560,sy:1000,ang:-.2})],
 [86.02,'КЛУБ МИШИ · СТРОЙКА',(c,t,u)=>F10crowd(c,t,cl(u/1.71))],
 [87.73,'ШЕРЕМЕТЬЕВО · НОЧЬ',(c,t,u)=>F10board(c,t,u)],
 [89.43,'',(c,t,u)=>{c.fillStyle='#05060a';c.fillRect(0,0,WW,HH);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.6;c.drawImage(bokeh('f10ph2',WW,HH,30,['#ffb35c','#7ad8ff','#ff4aa6'],30,110,17,4),0,0);c.restore();
   const off=t>90.15;F10phone(c,t,{name:'Миша',av:'М',sub:off?'':'вызов…',th:off?'red':'grey',md:off?'off':'call',wave:.08,k:cl(u/.3),clock:'04:12'});}],
 [91.32,'КВАРТИРА · НОЧЬ',(c,t,u)=>{P11.bag(c,t);finP(c,0,'#ffa860','#1e2c44',.12,.8);}],
 [93.06,'КВАРТИРА · НОЧЬ',(c,t,u)=>F10duel(c,t,u)],
 [94.81,'КВАРТИРА · НОЧЬ',(c,t,u)=>{F10money(c,t,cl(u/1.93));const k=(t-F10wt(23,'помучайся'))/.35;F10big(c,'ПОМУЧАЙСЯ',900,{st:'red',k,s:150,depth:12,sh:Math.max(0,1-k)*.6});}],
 [96.74,'',(c,t,u)=>{c.fillStyle='#060709';c.fillRect(0,0,WW,HH);const off=t>97.55;F10phone(c,t,{name:'Вадим',av:'В',sub:off?'':'вызов…',th:off?'red':'blue',md:off?'off':'call',wave:.05,off:'АБОНЕНТ НЕДОСТУПЕН',k:cl(u/.3),clock:'08:14'});}],
 [98.15,'',(c,t,u)=>{P11.far(c,t,{k:cl((u-.25)/.6)});finP(c,0,'#ff9a50','#1a2650',.12,.85);F10DK(c,cl((t-99.6)/1.1)*.92);}],
 [100.89,'ДЕТСКАЯ БОЛЬНИЦА · НОЧЬ',(c,t,u)=>{F10hosp(c,t,u);F10DK(c,1-u/.45);}],
 [104.67,'ДЕТСКАЯ БОЛЬНИЦА · НОЧЬ',(c,t,u)=>F10hosp(c,t,u,{bag:1,bu:cl(u/2.06)})],
 [106.73,'МОСКВА · НОЧЬ',(c,t,u)=>F10street(c,t,{md:'rain',cz:lp(0,260,u/2.07)})],
 [108.80,'МОСКВА · НОЧЬ',(c,t,u)=>{F10street(c,t,{md:'rain',cz:260,E:[0,-160,260],T:[0,-150,1760],man:{who:'yulia',view:'back',walk:(t*.85)%1,x:-20,z:lp(560,820,u/2.25)}});
   const k=(t-F10wt(27,'помойк'))/.35;F10big(c,'НА ПОМОЙКЕ',760,{st:'red',k,s:140,depth:12,sh:Math.max(0,1-k)*.5});}],
 [111.05,'МОСКВА · НОЧЬ',(c,t,u)=>F10dump(c,t,cl(u/1.6))],
 [112.65,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{truck(c,.4+u*1.75);F10FL(c,.5-u*2,'#ffb070');}],
 [114.44,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{truck(c,3.53+Math.min(u,.25)*.4);F10DK(c,.55*cl(u/2.4));}],
 [117.67,'МУСОРОВОЗ · МОСКВА',(c,t,u)=>{truck(c,3.63);F10DK(c,.72);F10phone(c,t,{name:'Юля',av:'Ю',sub:'входящий вызов',th:'warm',md:'in',k:cl(u/.35),clock:'05:58',glow:1.4});}],
 [119.57,'МОСКВА · РАССВЕТ',(c,t,u)=>F10street(c,t,{md:'dawn',cz:0,man:{who:'max',view:'back',walk:(t*.9)%1,x:-10,z:lp(420,760,u/2.07)},truck:2400,fogA:.1})],
 [121.64,'МОСКВА · РАССВЕТ',(c,t,u)=>{const u2=2.07+u;F10soft(c,lp(0,10,cl(u/1.2)),lp(0,.4,cl(u/1.2)),b=>F10street(b,t,{md:'dawn',cz:0,man:{who:'max',view:'back',walk:(t*.9)%1,x:-10,z:lp(420,760,u2/2.07)},truck:2400,fogA:.1}));
   F10title(c,t,u,{name:cl(u/.4),nameA:cl((123.91-t)/.25),logo:cl((t-123.91)/.45)});F10DK(c,cl((t-F10T+.5)/.5));}],
];
// склейки со смазом (кроме шторок, вспышек и сцен-продолжений)
const F10NOSM=new Set([0,4.09,13.73,17.64,28.15,42.56,59.97,89.43,96.74,98.15,100.89,114.44,117.67,121.64]);
function F10smear(c,t){let best=null;for(let i=1;i<F10S.length;i++){const B=F10S[i][0];if(F10NOSM.has(B))continue;const d=t-B;if(d>=-.12&&d<.12){best=[d,i];break;}}
  if(!best)return;const [d,i]=best,dir=i%2?1:-1,k=d<0?(d+.12)/.12:1-d/.12,cv=BUF[0];reset(cv);cv.drawImage(c.canvas,0,0);reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);
  c.save();c.filter=`blur(${(20*k).toFixed(0)}px)`;c.drawImage(cv.canvas,(d<0?-1:1)*dir*k*280,0);c.restore();}

CLIP.init=async()=>{banner();signTex();txtPts();F10furTex();F10billTex();};
CLIP.draw=(c,t,i)=>{reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);let k=0;while(k+1<F10S.length&&t>=F10S[k+1][0])k++;const [a,lab,fn]=F10S[k];
  c.save();fn(c,t,t-a);c.restore();reset(c);F10smear(c,t);
  if(t<121.64&&lab)hud(c,lab,1);if(t<121.64)F10badges(c,F10bst(t),1);F10sub(c,t);grain(c,i||0,.045);};
