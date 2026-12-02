"use strict";
/* «Александр» v3 (02.12; Андрей: «макс эффорт… любые средства — повторить или превзойти»). Первые 30,5 с ролика Династии
   про Александра: тот же сюжет, тайминг и приёмы, рисовка и текст наши. Отличие от v1/v2 — верхний слой (alx3a.js):
   объём в каждой форме, свет солнца на краях, тени и пыль на земле, честный блюр по глубине, толпа с разбросом,
   лучи с перекрытием, зерно; персонажи и животные — alx3b.js.
   Кадр: node render.mjs alx3 - <папка> shots 0.8,…   Ролик: N=915 NW=3 node render.mjs alx3 - out.mp4 */

let PST={};
/* ---------- текст: кусками по 1–3 слова, «*» — ключевое ---------- */
const S3=[
 {t0:0,   t1:1.6, d:'hero',    s:'Представь, / ты ведёшь',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:1.6, t1:2.7, d:'spears',  s:'за собой / *войско.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:2.7, t1:4.5, d:'army',    s:'*Сорок тысяч / человек.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:4.5, t1:5.1, d:'plain',   s:'А перед тобой —',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:5.1, t1:7.0, d:'enemy',   s:'армия, / которой не видно / *конца.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:7.0, t1:8.2, d:'horde',   s:'*Сотни тысяч / воинов.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:8.2, t1:10.2,d:'chariot', s:'Колесницы / с *лезвиями / на колёсах.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:10.2,t1:12.3,d:'elephant',s:'*Слоны. / Земля *дрожит / от их шагов.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:12.3,t1:13.7,d:'gens',    s:'Твои генералы / *бледнеют',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:13.7,t1:14.3,d:'hand',    s:'и шепчут:',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:14.3,t1:15.7,d:'gens2',   s:'«Отступим. / Это *безумие».',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:15.7,t1:19.0,d:'rear',    s:'А ты молча / садишься на коня — / *Буцефала.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:19.0,t1:22.0,d:'pella',   s:'В *двенадцать лет / его не укротил / никто, / кроме тебя.',h:['ПЕЛЛА · МАКЕДОНИЯ','344 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:22.0,t1:25.0,d:'ride',    s:'Ты проезжаешь / вдоль строя — / и сорок тысяч / *замолкают.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:25.0,t1:28.0,d:'eyes',    s:'Они смотрят / не на врага. / Они смотрят / *на тебя.',h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:28.0,t1:30.5,d:'wedge',   s:'Потому что / ты всегда / идёшь *первым.',h:['ТАКТИКА · КЛИН ГЕТАЙРОВ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']},
 {t0:30.5,t1:33.0,d:'philip',  s:'Тебе / двадцать, / когда отца / убивают / у тебя / на *глазах.',h:['ЭГИ · УБИЙСТВО ФИЛИППА II','336 ДО Н.Э.','02 / 09 · НАСЛЕДНИК']},
 {t0:33.0,t1:36.5,d:'plots',   s:'Вокруг заговоры, / *предатели. / Все уверены: / ты не продержишься / и *года.',h:['ПЕЛЛА · ТРОН ПОД УГРОЗОЙ','336 ДО Н.Э.','02 / 09 · НАСЛЕДНИК']},
 {t0:36.5,t1:40.0,d:'greece',  s:'Через год / вся *Греция / стоит перед тобой / на *коленях.',h:['КОРИНФ · ГРЕЦИЯ','335 ДО Н.Э.','03 / 09 · ВОСТОК']},
 {t0:40.0,t1:43.0,d:'persia',  s:'Теперь ты идёшь / на самую / *могущественную / империю / на земле.',h:['ПЕРСЕПОЛЬ · ДЕРЖАВА АХЕМЕНИДОВ','334 ДО Н.Э.','03 / 09 · ВОСТОК']},
 {t0:43.0,t1:47.0,d:'spear',   s:'Сходя на берег, / ты бросаешь / *копьё / в землю Азии: / «Эту землю / мне дали *боги».',h:['ГЕЛЛЕСПОНТ · БЕРЕГ АЗИИ','334 ДО Н.Э.','04 / 09 · АЗИЯ']},
 {t0:47.0,t1:53.0,d:'knot',    s:'Тебе показывают / *Гордиев узел. / Тысячу лет / *никто / не мог его / развязать. / Ты не стал / распутывать —',h:['ГОРДИОН · ФРИГИЯ','333 ДО Н.Э.','04 / 09 · АЗИЯ']},
 {t0:53.0,t1:55.5,d:'cut',     s:'достал *меч / и разрубил / одним ударом.',h:['ГОРДИОН · ФРИГИЯ','333 ДО Н.Э.','04 / 09 · АЗИЯ']},
 {t0:55.5,t1:59.0,d:'rules',   s:'Если правила / мешают — / ты пишешь / свои *правила.',h:['ПРИНЦИП · НЕТ НЕРАЗРЕШИМОГО','333 ДО Н.Э.','04 / 09 · АЗИЯ']},
 {t0:59.0,t1:66.5,d:'egypt',   s:'*Египет / сдаётся / без боя. / Тебя / провозглашают / фараоном / и сыном *бога.',h:['МЕМФИС · ЕГИПЕТ','332 ДО Н.Э.','05 / 09 · ЕГИПЕТ']},
 {t0:66.5, t1:68.4, d:'gaug',    s:'А теперь / ты здесь, / при *Гавгамелах.',tm:[66.44,66.86,67.66],h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:68.4, t1:71.5, d:'darius',  s:'Напротив / стоит сам / персидский царь / *Дарий.',tm:[68.54,69.06,69.6,70.44],h:['ГАВГАМЕЛЫ · ЦЕНТР ПЕРСОВ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:71.5, t1:72.55,d:'horns',   s:'Звучат / *рога.',tm:[71.62,72.14],h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:72.55,t1:74.1, d:'charge',  s:'Ты бросаешься / в *атаку / и врезаешься',tm:[72.6,73.18,73.52],h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:74.1, t1:77.0, d:'tactic',  s:'в самое *сердце / вражеской армии. / Прямо туда, / где стоит *царь.',tm:[74.1,74.84,75.72,76.26],h:['ТАКТИКА · УДАР В ЦЕНТР','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:77.0, t1:80.25,d:'arrows',  s:'Стрелы / *свистят мимо. / Вокруг / кровь и *пыль. / А ты / не *сворачиваешь.',tm:[77.06,77.46,78.26,78.4,79.26,79.44],h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:80.25,t1:81.3, d:'darius2', s:'И Дарий / не *выдерживает.',tm:[80.3,80.72],h:['ГАВГАМЕЛЫ · ЦЕНТР ПЕРСОВ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:81.3, t1:83.7, d:'flee',    s:'Царь царей / *разворачивает / колесницу / и *бежит.',tm:[81.32,82.06,82.58,83.1],h:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:83.7, t1:85.3, d:'scatter', s:'За ним бежит / *вся его армия.',tm:[83.74,84.28],h:['ТАКТИКА · УДАР В ЦЕНТР','331 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:85.3, t1:88.2, d:'fall',    s:'Империя, / стоявшая / *200 лет, / рушится / за один день.',tm:[85.34,85.88,86.28,87.0,87.36],h:['ПЕРСЕПОЛЬ · КОНЕЦ АХЕМЕНИДОВ','330 ДО Н.Э.','06 / 09 · БИТВА']},
 {t0:88.2, t1:94.5, d:'march',   s:'А ты / идёшь *дальше. / Через *пустыню, / где люди / падали / от *жары. / Через *горы, / покрытые / вечным *снегом.',tm:[88.22,88.6,90.38,91.42,91.74,92.08,92.68,93.32,93.66],h:['ПОХОД · НА ВОСТОК','329 ДО Н.Э.','07 / 09 · ПОХОД']},
 {t0:94.5, t1:96.95,d:'india',   s:'До самого края / *известного мира. / До *Индии.',tm:[94.52,95.46,96.32],h:['РЕКА ИНД · ИНДИЯ','326 ДО Н.Э.','07 / 09 · ПОХОД']},
 {t0:96.95,t1:99.7, d:'route',   s:'Ты не проиграл / ни одной / *битвы. / Ни *одной.',tm:[96.96,97.8,98.3,98.94],h:['ВЕСЬ ПУТЬ · 334–325 ДО Н.Э.','11 ЛЕТ','07 / 09 · ПОХОД']},
 {t0:99.7, t1:102.0,d:'death',   s:'Тебе было / *32, / когда ты *умер.',tm:[99.76,100.32,101.04],h:['ВАВИЛОН · ДВОРЕЦ НАВУХОДОНОСОРА','323 ДО Н.Э.','08 / 09 · ВАВИЛОН']},
 {t0:102.0,t1:106.75,d:'empire', s:'Ты прожил / так *мало, / но успел / завоевать / почти *весь мир. / Прошло больше / *двух тысяч / лет.',tm:[102.02,102.42,103.18,103.66,104.08,105.06,105.74,106.28],h:['ИМПЕРИЯ · 5 200 000 КМ²','323 ДО Н.Э.','08 / 09 · ВАВИЛОН']},
 {t0:106.75,t1:108.6,d:'ruins',  s:'От твоей империи / осталась *пыль.',tm:[106.8,107.64],h:['ВАВИЛОН · СЕГОДНЯ','2026','08 / 09 · ВАВИЛОН']},
 {t0:108.6,t1:114.5,d:'heirs',   s:'Но каждый / *полководец, / каждый *император, / каждый *завоеватель / после тебя / мечтал об одном: / стать таким, / *как ты.',tm:[108.64,109.16,109.96,110.94,111.76,112.24,113.32,114.18],h:['НАСЛЕДИЕ · 2 300 ЛЕТ','ПОСЛЕ ТЕБЯ','09 / 09 · ПАМЯТЬ']},
 {t0:114.5,t1:120.6,d:'caesar',  s:'*Цезарь, / говорят, / плакал / у твоей *статуи. / Потому что / в его годы / ты уже / покорил *мир, / а он ещё / ничего / не *добился.',tm:[114.62,115.12,115.52,115.82,116.62,116.96,117.5,117.92,118.66,119.12,119.5],h:['ГАДЕС · ИСПАНИЯ','69 ДО Н.Э.','09 / 09 · ПАМЯТЬ']},
 {t0:120.6,t1:125.7,d:'final',   s:'Тебя звали / *Александр. / А мир / назвал тебя / *Великим.',tm:[121.5,122.36,123.22,123.7,124.42],ns:[1,4],sy:1180,h:['ПАМЯТЬ · 356–323 ДО Н.Э.','АЛЕКСАНДР III','09 / 09 · ПАМЯТЬ']}];
for(const S of S3){S.ch=S.s.split('/').map(x=>x.trim()).filter(Boolean).map(x=>x.split(/\s+/).map(w=>({t:w.replace('*','').toUpperCase(),acc:w.includes('*')})));
  if(S.tm){S.ch.forEach((cw,i)=>{const a=S.tm[i],b=Math.min(S.tm[i+1]??(S.t1-.15),a+cw.reduce((q,w)=>q+w.t.length,0)*.075+.12)-.04,tot=cw.reduce((q,w)=>q+w.t.length+2,0);let acc=0;for(const w of cw){w.on=a+(b-a)*acc/tot;acc+=w.t.length+2;}});}
  else{const all=S.ch.flat(),tot=all.reduce((a,w)=>a+w.t.length+2,0),a=S.t0+.08,b=S.t1-.2;let acc=0;for(const w of all){w.on=a+(b-a)*acc/tot;acc+=w.t.length+2;}}
  for(const cw of S.ch)cw.t0=cw[0].on;}
function subsAt(S,t){let ci=0;for(let i=0;i<S.ch.length;i++)if(t>=S.ch[i].t0-.03)ci=i;return S.ch[ci].map(w=>({t:w.t,acc:w.acc,on:t>=w.on,age:t-w.on}));}

/* ---------- HUD как у них ---------- */
const HUD3={war:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.'],flash:['ПЕЛЛА · МАКЕДОНИЯ','344 ДО Н.Э.'],tac:['ТАКТИКА · КЛИН ГЕТАЙРОВ','331 ДО Н.Э.']};
function hud3(c,t,h){const [left,right,chap]=h;c.save();reset(c);c.shadowColor='rgba(0,0,0,.85)';c.shadowBlur=10;
  const [l1,l2='']=left.split(' · ');c.fillStyle='#ff5a36';c.beginPath();c.arc(64,132,5,0,TAU);c.fill();
  font(c,{f:'J',w:600,s:19,ls:3});c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='rgba(230,232,240,.8)';c.fillText(l1,80,139);
  if(l2){const w1=c.measureText(l1).width;c.fillStyle='rgba(230,232,240,.45)';c.fillText(' · ',80+w1,139);c.fillStyle='#ffa040';c.fillText(l2,80+c.measureText(l1+' · ').width,139);}
  tx(c,right,W-66,146,{f:'J',w:600,s:41,ls:3,al:'right',c:'rgba(232,238,255,.95)'});
  const y=1810;font(c,{f:'J',w:600,s:17,ls:3});c.textAlign='left';c.fillStyle='rgba(230,232,240,.66)';c.fillText(chap,80,y);
  const fr=Math.floor(t*30)%30,sec=Math.floor(t)+20;c.textAlign='right';c.fillStyle='rgba(230,232,240,.42)';c.fillText(`00:${String(Math.floor(sec/60)).padStart(2,'0')}:${String(sec%60).padStart(2,'0')}`,W-80,y);
  c.shadowBlur=0;const ly=y+36;c.strokeStyle='rgba(255,255,255,.2)';c.lineWidth=2;c.beginPath();c.moveTo(80,ly);c.lineTo(W-80,ly);c.stroke();
  for(let i=0;i<=26;i++){const x=lp(80,W-80,i/26),tall=[3,7,11,14,19,23].includes(i);c.beginPath();c.moveTo(x,ly);c.lineTo(x,ly-(tall?12:6));c.stroke();}
  const px=lp(80,W-80,.012+t/1400);c.strokeStyle='#ff9a2e';c.lineWidth=3;c.beginPath();c.moveTo(80,ly);c.lineTo(px,ly);c.stroke();c.fillStyle='#ff9a2e';c.save();c.translate(px,ly);c.rotate(Math.PI/4);c.fillRect(-6,-6,12,12);c.restore();
  c.strokeStyle='rgba(255,255,255,.26)';c.lineWidth=2;const m=34,L=24;for(const [x,yy,dx,dy] of [[m,96,1,1],[W-m,96,-1,1],[m,1864,1,-1],[W-m,1864,-1,-1]]){c.beginPath();c.moveTo(x,yy+dy*L);c.lineTo(x,yy);c.lineTo(x+dx*L,yy);c.stroke();}
  c.restore();}

/* ---------- общий открытый пейзаж ---------- */
function vista(c,t,o){const hy=o.hy,sx=o.sx;sky3(c,t,{hy,sx,sy:o.sy,sr:o.sr??1,pal:o.pal,seed:o.seed||0,clouds:o.clouds,stars:o.stars});
  if(o.band!==0)band3(c,t,{hy,h:o.bh??22,haze:o.bhz??.35,nf:o.nf??60,dy:o.bdy??0});
  ground3(c,t,{hy,sx,g:o.g||gcam({hy}),beamList:o.beams,beams:o.beamA??1,nTex:o.nTex,pal:o.gpal});
  if(o.birds!==0)birds3(c,t,o.birds??6,o.bseed??3,{y0:o.by0??hy*.45,y1:o.by1??hy*.85,v:o.bv??30,s:o.bs??1});}

/* ---------- 1. герой со спины, крупно ---------- */
const D3={};
D3.hero=(c,t,lt,k)=>{const hy=1018,sx=1012,sy=hy-30;setL(1,-.2,'#ffc98a','#2c1236');const z=1+.06*eio(k);
  c.save();c.translate(560,1150);c.scale(z,z);c.translate(-560,-1150);
  vista(c,t,{hy,sx,sy,sr:1.1,bh:24,beams:[[-.62,.05,.22],[-.36,.035,.15],[-.08,.06,.12]],by0:430,by1:800});
  heroBack(c,392,1262+Math.sin(t*1.3)*2,1.0,t);
  c.restore();
  PST={sun:[sx,sy],bloom:.3,rays:.55,flare:.5,bok:[16,3,['#ffd4b8','#ffb6c8','#ffffff'],.9,{y0:200,y1:1500}],motes:46};};

/* ---------- 2. отъезд: копья на переднем плане, герой маленький, головы солдат в расфокусе ---------- */
D3.spears=(c,t,lt,k)=>{const hy=905,sx=1000,sy=hy-24;setL(1,-.2,'#ffc98a','#2c1236');const z=lp(2.6,1,eo(cl(lt/.32)))+.03*k;
  c.save();c.translate(612,1300);c.scale(z,z);c.translate(-612,-1300);
  vista(c,t,{hy,sx,sy,bh:20,beams:[[-.58,.045,.2],[-.3,.03,.14]],by0:380,by1:760});
  // герой маленький: тень к зрителю, ноги
  gshLong(c,612,1500,90,300,.45,-30);
  heroBack(c,612,1262,.24,t);
  // солдаты слева снизу — сильный расфокус
  // строй со спины: ряды уменьшаются к горизонту, вокруг героя проход
  for(const [y,s,dx,off,gap] of [[1300,.34,70,0,0],[1380,.44,90,30,0],[1470,.56,112,10,60],[1580,.7,140,50,130]])for(let x=-40+off;x<W+60;x+=dx){if(gap&&Math.abs(x-612)<gap)continue;solBack(c,x+(H1(x*.7+y)-.5)*24,y,s,t,{ph:x*.01});}
  lay(c,g=>{for(let x=-40;x<W+80;x+=180){if(Math.abs(x-612)<150)continue;solBack(g,x+(H1(x)-.5)*30,1730,.9,t,{ph:x*.03});}},2.5,{k:'SPN',tint:'rgba(60,26,24,1)',ta:.2});
  lay(c,g=>{for(const [x,y,s] of [[70,1960,1.25],[330,1990,1.3],[910,1970,1.25]])solBack(g,x,y,s,t,{ph:x*.04});},8,{k:'SPF',tint:'rgba(60,26,24,1)',ta:.4});
  c.restore();
  // копья переднего плана: чуть размыты
  lay(c,g=>{for(const [x,a,l,w] of [[92,-.035,1900,9],[205,.02,2100,10],[258,-.01,1700,8],[868,.03,1500,6]])spear3(g,x,2000,l,a,w,{});},2.2);
  PST={sun:[sx,sy],bloom:.3,rays:.5,flare:.45,bok:[14,5,['#ffd4b8','#ffb6c8','#ffffff'],.9,{y0:200,y1:1500}],motes:40};};

/* ---------- 3. войско сверху: тысячи копий, флаги, золотой счётчик ---------- */
const ARMY=[];(function(){for(let r=0;r<70;r++)for(let i=0;i<50;i++){const id=r*50+i;if(H1(id*3.7)<.025)continue;
  ARMY.push({X:(i-24.5)*1.02+(H1(id*1.3)-.5)*.5,Z:11.5+r*1.14+(H1(id*5.1)-.5)*.6,v:Math.floor(H1(id*7.7)*6),k:.93+H1(id*2.9)*.14,a:(H1(id*4.4)-.5)*.08,l:.9+H1(id*6.6)*.2,ph:H1(id*8.8)*TAU});}
  ARMY.sort((a,b)=>b.Z-a.Z);})();
let SHS=null;function shSpr(){if(SHS)return SHS;SHS=mkc(64,64);const g=SHS.getContext('2d');g.fillStyle=RG(g,32,32,0,32,[[0,'rgba(20,8,14,.55)'],[1,'rgba(20,8,14,0)']]);g.fillRect(0,0,64,64);return SHS;}
function drawArmy(c,G,t,zmin,zmax,o={}){const sp=[],tips=[];const S=shSpr(),body=o.only!=='spear',spr=o.only!=='body';
  for(const a of ARMY){if(a.Z<zmin||a.Z>=zmax)continue;const [x,y,s]=G.P(a.X,a.Z);if(x<-80||x>W+80||y<G.hy-2)continue;const hgt=1.8*s*a.k;
    const sw=Math.sin(t*1.6+a.ph)*.012;if(body){c.drawImage(S,x-hgt*.32,y-hgt*.02,hgt*.64,hgt*.5);c.drawImage(macSpr(a.v,hgt>120),x-hgt*.35,y-hgt*1.06,hgt*.7,hgt*1.15);}
    const ax=x+hgt*.2,ay=y-hgt*.62,L=(o.spl??4.2)*s*a.l,an=a.a+sw;sp.push(ax,ay,ax+Math.sin(an)*L,ay-Math.cos(an)*L,hgt);}
  if(!spr)return;c.save();c.lineCap='round';c.strokeStyle=o.spc||'#3a2418';for(let i=0;i<sp.length;i+=5){c.lineWidth=Math.max(1,sp[i+4]*.035);c.beginPath();c.moveTo(sp[i],sp[i+1]);c.lineTo(sp[i+2],sp[i+3]);c.stroke();}
  for(let i=0;i<sp.length;i+=5){const x=sp[i+2],y=sp[i+3],h=sp[i+4]*.11,w=Math.max(1,sp[i+4]*.03);c.fillStyle='rgba(255,246,230,.95)';c.beginPath();c.moveTo(x,y-h);c.lineTo(x+w,y);c.lineTo(x,y+w);c.lineTo(x-w,y);c.closePath();c.fill();}c.restore();}
D3.army=(c,t,lt,k,o={})=>{const hy=735,sx=760,sy=hy-14;setL(.1,-1,'#ffc98a','#2c1236');const z0=lt*1.4,G=gcam({hy,f:900+60*k,hc:14,z0});
  vista(c,t,{hy,sx,sy,sr:.9,bh:16,bhz:.45,nf:80,beams:[[-.3,.04,.12],[.2,.04,.1]],beamA:.7,g:G,by0:200,by1:600,birds:5});
  // дальние ряды: дымка и лёгкий блюр; средние — резко; ближние — расфокус
  lay(c,g=>drawArmy(g,G,t,40,200),1.2,{k:'AF',tint:'rgba(255,170,130,1)',ta:.22});
  lay(c,g=>drawArmy(g,G,t,17,40,{only:'body'}),0,{k:'AM',tint:'rgba(70,30,26,1)',ta:.34});drawArmy(c,G,t,17,40,{only:'spear'});
  // флаги с солнцем Вергины
  for(const [X,Z,ph] of [[-3,30,0],[2.5,26,1.7]]){const [x,y,s]=G.P(X,Z);flag3(c,x,y-5.6*s,1.5*s,1.1*s,t,'#c8282a',{star:'#f2c040',ph,pole:5.6*s});}
  lay(c,g=>drawArmy(g,G,t,0,17),4.5,{k:'AN',tint:'rgba(50,22,22,1)',ta:.4});
  // золотой счётчик
  if(!o.nc){const n=Math.round(lp(20063,40000,eo(cl((lt-.1)/1.45))));gold3(c,fmt(n),540,466,168,{glint:cl((lt-.2)/1.2),k:lp(.92,1,eo(cl(lt/.3))),a:cl(lt/.15)});
  tag3(c,'ВОИНОВ ЗА СПИНОЙ',540,592,{s:21,a:cl((lt-.2)/.2)});}
  PST={sun:[sx,sy],bloom:.32,rays:.5,flare:.35,bok:[10,9,['#ffd4b8','#ffb6c8'],.7,{y0:300,y1:1400}],motes:30};};

/* ---------- 4. пустая равнина, у горизонта — бесконечная армия ---------- */
D3.plain=(c,t,lt,k)=>{const hy=948,sx=-140,sy=hy-40;setL(-1,-.2,'#ffc08a','#2c1236');c.save();c.translate(0,-30*eio(k));
  vista(c,t,{hy,sx,sy,sr:1.2,bh:38,bhz:.3,nf:140,beams:0,beamA:0,by0:300,by1:800,birds:7,clouds:14,seed:4});
  c.restore();PST={sun:[60,sy],bloom:.28,rays:.25,flare:0,bok:[12,11,['#ffd4b8','#ffb6c8'],.8,{y0:200,y1:1500}],motes:30};};

/* ---------- 5. враг: «Бессмертные», лес копий, пурпурные флаги, толпа с разбросом ---------- */
const PERS=[];(function(){for(let r=0;r<40;r++)for(let i=0;i<30;i++){const id=r*30+i+9000;PERS.push({X:(i-14.5)*1.02+(H1(id*1.7)-.5)*1.1,Z:4.6+r*.95+(H1(id*3.9)-.5)*.9,v:Math.floor(H1(id*5.3)*6),k:.9+H1(id*2.1)*.2,a:(H1(id*6.1)-.5)*.1,ph:H1(id*7.3)*TAU});}PERS.sort((a,b)=>b.Z-a.Z);})();
function drawPers(c,G,t,zmin,zmax,hi){const S=shSpr();for(const a of PERS){if(a.Z<zmin||a.Z>=zmax)continue;const [x,y,s]=G.P(a.X,a.Z);if(x<-120||x>W+120)continue;const hgt=1.8*s*a.k,bob=Math.sin(t*2+a.ph)*hgt*.008;
    c.drawImage(S,x-hgt*.4,y-hgt*.05,hgt*.8,hgt*.32);spear3(c,x+hgt*.22,y-hgt*.3,hgt*1.5,a.a+Math.sin(t*1.4+a.ph)*.01,Math.max(1.2,hgt*.025),{});
    c.drawImage(perSpr(a.v,hi),x-hgt*.36,y-hgt*1.07+bob,hgt*.72,hgt*1.23);}}
const PERS2=[];(function(){let r=0,Z=4.2;while(Z<70){const n=Math.round(14+Z*1.6),gap=Math.max(.95,Z*.06);for(let i=0;i<n;i++){const id=r*97+i+5000;PERS2.push({X:(i-(n-1)/2)*gap*1.05+(H1(id*1.7)-.5)*gap*1.1,Z:Z+(H1(id*3.9)-.5)*gap*1.5,v:Math.floor(H1(id*5.3)*12),k:.86+H1(id*2.1)*.28,sa:(H1(id*6.1)-.5)*.22,sh:H1(id*7.7)<.42,pen:H1(id*8.3)<.14});}Z+=gap;r++;}PERS2.sort((a,b)=>b.Z-a.Z);})();
function drawPersF(c,G,t,zmin,zmax){for(const a of PERS2){if(a.Z<zmin||a.Z>=zmax)continue;const [x,y,s]=G.P(a.X,a.Z);if(x<-140||x>W+140)continue;const h=1.82*s*a.k;
    gsh(c,x+h*.05,y,h*.2,h*.03,.4);persF(c,x,y,h,t,{v:a.v,sa:a.sa,shield:a.sh,pen:a.pen});}}
// v4: без сетки — полки кучками, просветы, рост вразброс, золото с пурпуром, пыль между планами, крупный размытый первый ряд
const PRI={tun:['#e8b83a','#d89e2e','#f0c850','#c8842a','#7044a8','#e2ac3e'],leg:['#6a3ab8','#e07a2a','#5a34a8','#d86a26','#7a40b0','#4a3aa0']};
const PERS3=[];(function(){let r=0,Z=4.4;while(Z<82){const gap=Math.max(1.15,Z*.075),n=Math.round(6+Z*1.3),ro=(H1(r*13.1)-.5)*gap*1.4;
  for(let i=0;i<n;i++){const id=r*131+i+7000;if(H1(id*11.3)<(Z<15?.3:.1))continue;const bl=Math.floor(i/6),bo=(H1(bl*5.7+r*.3)-.5)*gap*.8;
    PERS3.push({X:(i-(n-1)/2)*gap*1.28+ro+bo+(H1(id*1.7)-.5)*gap*1.25,Z:Z+(H1(id*3.9)-.5)*gap*1.7,v:Math.floor(H1(id*5.3)*12),k:.8+H1(id*2.1)*.38,sa:(H1(id*6.1)-.5)*.3,sh:H1(id*7.7)<(Z<14?.62:.4),pen:H1(id*8.3)<.12});}
  Z+=gap*(.85+H1(r*2.9)*.5);r++;}PERS3.sort((a,b)=>b.Z-a.Z);})();
function drawPers3(c,G,t,zmin,zmax){for(const a of PERS3){if(a.Z<zmin||a.Z>=zmax)continue;const [x,y,s]=G.P(a.X,a.Z);if(x<-160||x>W+160)continue;const h=1.82*s*a.k;
    gsh(c,x+h*.06,y,h*.22,h*.035,.42);persF(c,x,y,h,t,{v:a.v,sa:a.sa,shield:a.sh,pen:a.pen,pal:PRI});}}
D3.enemy=(c,t,lt,k)=>{const hy=1010,sx=330,sy=hy-50;setL(-.5,-.6,'#ffc08a','#2c1236');const G=gcam({hy,f:1000,hc:2.3,z0:lt*.62,x0:lt*.25});
  vista(c,t,{hy,sx,sy,sr:1.05,bh:16,bhz:.3,nf:70,beams:0,beamA:0,g:G,by0:260,by1:640,birds:7,seed:2,nTex:300});
  // дальние ряды тонут в пыли
  lay(c,g=>drawPers3(g,G,t,24,82),1.4,{k:'EF',tint:'rgba(246,176,136,1)',ta:.55});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy-230,0,hy+220,[[0,'rgba(255,180,140,0)'],[.55,'rgba(255,190,150,.36)'],[1,'rgba(255,180,150,0)']]);c.fillRect(0,hy-230,W,450);c.restore();
  for(const [X,Z,w,ph,col] of [[-4.2,19,1.8,0,'#5a2a8a'],[3.6,15,2.1,2.1,'#d8a030'],[9.5,26,1.6,1.2,'#5a2a8a'],[-9,24,1.5,.4,'#c03a2a']]){const [x,y,s]=G.P(X,Z);flag3(c,x,y-5*s,w*s,w*.72*s,t,col,{star:'#f2c040',ph,pole:5*s});}
  lay(c,g=>drawPers3(g,G,t,13,24),.5,{k:'EM',tint:'rgba(246,176,136,1)',ta:.2});
  // пыль между планами
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<5;i++){const yy=hy+80+i*70+Math.sin(t*.4+i)*8,xx=(i*317+t*30*(i%2?1:-1))%1500-200;c.fillStyle=RG(c,xx,yy,0,420,[[0,'rgba(255,196,150,.16)'],[1,'rgba(255,196,150,0)']]);c.save();c.translate(xx,yy);c.scale(1,.28);c.translate(-xx,-yy);c.fillRect(xx-420,yy-420,840,840);c.restore();}c.restore();
  drawPers3(c,G,t,6.2,13);
  // первый ряд — крупно, размыто, против солнца; середина кадра открыта
  lay(c,g=>{for(const [X,Z,v,k2] of [[-2.15,3.0,1,1.04],[-1.3,4.1,4,.96],[2.05,3.3,7,1.08],[1.25,4.6,2,.94],[-.2,5.6,9,1]]){const [x,y,s]=G.P(X,Z);const h=1.82*s*k2;persF(g,x,y,h,t,{v,sa:.04*v-.2,shield:1,pal:PRI});}},4.5,{k:'EN',tint:'rgba(40,18,30,1)',ta:.3});
  lay(c,g=>{flag3(g,600,120,300,220,t,'#5a2a8a',{star:'#f2c040',ph:.6,pole:1800});flag3(g,150,470,190,140,t,'#c89a2a',{star:'#7a2a8a',ph:1.4,pole:1500});},1.2);
  tag3(c,'«БЕССМЕРТНЫЕ» · ГВАРДИЯ ЦАРЯ',540,470,{s:20,a:cl((lt-.25)/.25)});
  for(const [x,a,l,w] of [[150,-.015,1900,11],[505,.01,2000,12],[870,-.008,1950,11]])spear3(c,x,1990,l,a,w,{col:'#141012'});
  PST={sun:[sx,sy],bloom:.14,rays:.32,flare:.25,bok:[12,13,['#ffd4b8','#d8b0ff','#ffffff'],.7,{y0:200,y1:1500}],motes:40};};
/* ---------- 6. орда до горизонта, счётчик ≈250 000 ---------- */
let HORDE=null;function hordeTex(){if(HORDE)return HORDE;HORDE=mkc(1800,820);const g=HORDE.getContext('2d'),cols=['#4a2a6a','#3a3a8a','#6a2a4a','#2a4a7a','#7a3a2a','#5a2a7a','#8a6a2a','#3a2a5a'];
  for(let y=0;y<820;y+=1){const s=.25+Math.pow(y/820,1.6)*7.5;if(y%Math.max(1,Math.round(s*1.1)))continue;
    for(let x=0;x<1800;x+=s*1.3){const id=y*7919+Math.round(x),c2=cols[Math.floor(H1(id)*cols.length)],h=s*2.4*(.8+.4*H1(id*1.3));g.fillStyle=c2;g.fillRect(x+H1(id*2.1)*s,y-h,Math.max(1,s*.9),h);
      g.fillStyle=H1(id*3.3)<.5?'#e8c04a':'#c58a60';g.fillRect(x+H1(id*2.1)*s,y-h-s*.7,Math.max(1,s*.8),Math.max(1,s*.7));
      if(H1(id*5.5)<.12){g.strokeStyle='rgba(40,25,30,.9)';g.lineWidth=Math.max(.6,s*.2);g.beginPath();g.moveTo(x+s*.5,y-h);g.lineTo(x+s*.5,y-h-s*3.2);g.stroke();}
      if(H1(id*9.1)<.012){const fc=['#c03030','#3050c0','#e0b040','#7a3aa0','#e06030'][Math.floor(H1(id*4)*5)];g.fillStyle=fc;g.fillRect(x+s*.5,y-h-s*4.6,s*3,s*1.8);g.fillStyle='rgba(30,20,30,.9)';g.fillRect(x+s*.4,y-h-s*4.6,Math.max(.6,s*.25),s*4.6);}}}
  return HORDE;}
D3.horde=(c,t,lt,k)=>{const hy=905,sx=540,sy=hy-24;setL(0,-1,'#ffc08a','#2c1236');const z=1+.07*k,T=hordeTex(),cut=200;
  c.save();c.translate(540,hy);c.scale(z,z);c.translate(-540,-hy);
  vista(c,t,{hy,sx,sy,sr:1.15,band:0,beams:0,beamA:0,by0:250,by1:700,birds:6,seed:6,nTex:0});
  const ox=-360+Math.sin(t*.5)*6;c.drawImage(T,0,0,1800,cut,ox,hy-4,1800,cut);
  // боевые слоны тёмными силуэтами в толще войска
  lay(c,g=>{for(const [x,yy,s] of [[170,hy+cut+26,.3],[430,hy+cut+34,.36],[790,hy+cut+24,.29],[990,hy+cut+40,.38]])elephantW(g,x,yy,s*.86,t,t*.5+x,{low:1});},1.1,{k:'HE',tint:'rgba(34,16,34,1)',ta:.82});
  c.drawImage(T,0,cut,1800,820-cut,ox,hy-4+cut,1800,820-cut);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy-30,0,hy+240,[[0,'rgba(255,190,140,.42)'],[1,'rgba(255,160,120,0)']]);c.fillRect(0,hy-30,W,270);c.restore();
  c.fillStyle=LG(c,0,hy+300,0,hy+820,[[0,'rgba(20,8,14,0)'],[1,'rgba(20,8,14,.7)']]);c.fillRect(0,hy+300,W,520);
  c.restore();
  lay(c,g=>{for(const [x,w,col,ph] of [[120,260,'#5a2a8a',.2],[420,230,'#3a3a8a',1.1],[800,280,'#6a2a4a',2.2]])flag3(g,x,1480,w,w*.7,t,col,{ph,pole:800});for(const [x,a] of [[300,.02],[650,-.03],[960,.01]])spear3(g,x,1990,700,a,12,{});},9,{k:'HN'});
  const n=Math.round(lp(231200,249999,eo(cl((lt-.05)/1.0))));gold3(c,'≈'+fmt(n),540,452,156,{glint:cl((lt-.1)/1),a:cl(lt/.15)});
  tag3(c,'ВОИНОВ · АРМИЯ ДАРИЯ',540,574,{s:20,a:cl((lt-.15)/.2)});
  PST={sun:[sx,sy],bloom:.26,rays:.5,flare:.3,bok:[10,15,['#ffd4b8','#ffb6c8'],.7,{y0:300,y1:1400}],motes:30};};
/* ---------- 7. колесница с серпами: галоп, пыль, тень, вторая вдали ---------- */
D3.chariot=(c,t,lt,k)=>{const hy=990,sx=690,sy=hy-24;setL(.4,-.6,'#ffc08a','#2c1236');const run=lt*620;
  const G=gcam({hy,f:1000,hc:1.4,x0:-run/150});
  vista(c,t,{hy,sx,sy,bh:18,beams:[[-.15,.05,.12],[.3,.04,.08]],beamA:.6,g:G,nTex:900,by0:300,by1:700,birds:6,seed:8});
  lay(c,g=>{const x=1000-lt*40,y=1050;horseF(g,hGal((t*2.1)%1),x-62,y-64*1.0,1.0,-1,t,{col:'#5a3420',bridle:0});chariot3(g,x+30,y,.5,t,t*9,{dir:-1});},1.4,{k:'C2',tint:'rgba(255,170,130,1)',ta:.25});
  const cx=600,cy=1450,s=2.25;
  c.save();for(let i=0;i<28;i++){const age=(t*1.6+i/28)%1,px=cx+80+age*560+H1(i)*60,py=cy-60-age*90-H1(i*3)*50,r=50+age*170;c.globalAlpha=(1-age)*.3;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(230,170,120,.8)'],[1,'rgba(230,170,120,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  gsh(c,cx,cy+4,250,26,.5);gsh(c,cx-560,cy+2,300,26,.5);
  const ph=(t*2.2)%1;horseF(c,hGal((ph+.22)%1),cx-400,cy-14-64*3.6,3.6,-1,t,{col:'#4a2a18',bridle:0});
  horseF(c,hGal(ph),cx-310,cy-64*3.8,3.8,-1,t,{col:'#6a3a22',bridle:0});
  chariot3(c,cx,cy,s,t,-t*9,{dir:-1});
  const bx=cx-420,by=cy-190;tag3(c,'СЕРПЫ НА ОСЯХ',cx-160,cy-330,{s:19,a:cl((lt-.35)/.2),br:[bx,by,330,190]});
  lay(c,g=>{for(let i=0;i<7;i++){const x=((i*260-lt*1900)%1820+1820)%1820-300,y=1790+H1(i)*120,r=90+H1(i*3)*90;g.fillStyle='#160a0c';g.beginPath();g.ellipse(x,y,r*1.4,r,0,0,TAU);g.fill();}},10,{k:'CR'});
  PST={sun:[sx,sy],bloom:.24,rays:.45,flare:.3,bok:[12,17,['#ffd4b8','#ffb6c8','#ffffff'],.8,{y0:200,y1:1400}],motes:40};};
/* ---------- 8. слон: шаг, земля дрожит, камни подпрыгивают, пыль, вдали ещё слоны ---------- */
D3.elephant=(c,t,lt,k)=>{const hy=960,sx=330,sy=hy-20;setL(-.4,-.6,'#ffc08a','#2c1236');const ph=lt*.62,step=(()=>{let m=0;for(const o of [0,.25,.5,.75]){const p=((ph+o)%1+1)%1;if(p>.3&&p<.42)m=Math.max(m,1-(p-.3)/.12);}return m;})();
  const shk=step*6;c.save();c.translate(Math.sin(t*41)*shk,Math.cos(t*37)*shk);
  const G=gcam({hy,f:1000,hc:2.6});
  vista(c,t,{hy,sx,sy,pal:'late',sr:.85,bh:16,bhz:.25,beams:0,beamA:0,g:G,by0:240,by1:620,birds:5,seed:10});
  lay(c,g=>{elephantW(g,96,1210,.42,t,t*.6+.3,{low:1});elephantW(g,1000,1150,.3,t,t*.6+.7,{low:1});},1.2,{k:'E2',tint:'rgba(240,160,140,1)',ta:.38});
  pebbles3(c,t,G,70,3,{wx:16,z0:2.6,zr:24,jump:(i)=>step*(.3+H1(i)*.5)*.22});
  elephantW(c,600-lt*26,1420,.95,t,ph);
  c.save();for(const lx of [-142,172]){const x=600-lt*26+lx*.95,y=1416;for(let i=0;i<5;i++){const r=26+i*12+(1-step)*30;c.globalAlpha=step*.2;c.fillStyle=RG(c,x+(i-2)*22,y-8,0,r,[[0,'rgba(220,160,120,.9)'],[1,'rgba(220,160,120,0)']]);c.fillRect(x+(i-2)*22-r,y-8-r,2*r,2*r);}}c.restore();
  c.restore();
  PST={sun:[sx,sy],bloom:.12,rays:.3,flare:.2,bok:[14,19,['#c8b0ff','#ffb6c8','#ffffff'],.8,{y0:150,y1:1200,r1:100}],motes:24};};
/* ---------- 9 и 11. генералы: бледнеют, один закрывает глаза, шепчут ---------- */
function gensBg(c,t){c.fillStyle=LG(c,0,0,0,H,[[0,'#120f26'],[.35,'#2a1a3a'],[.5,'#5a2a3a'],[.56,'#c0603a'],[.62,'#5a2a2a'],[1,'#120a10']]);c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,700,1030,0,700,[[0,'rgba(255,170,90,.55)'],[1,'rgba(255,120,80,0)']]);c.fillRect(0,300,W,1400);c.restore();
  lay(c,g=>{for(let i=0;i<9;i++){const x=40+i*130+H1(i)*40;g.strokeStyle='#1a0e10';g.lineWidth=12;g.beginPath();g.moveTo(x,-50);g.lineTo(x+4,1300);g.stroke();spear3(g,x,520+H1(i*3)*160,520+H1(i*3)*160,0,12,{tip:'#9fb8ff'});}
    flag3(g,770,40,320,600,t,'#9a1c22',{ph:1,amp:.05,pole:0});},5,{k:'GB'});}
function gens(c,t,lt,k,o){setL(.55,-.5,'#ffc890','#2a1432');const z=1+.04*k;c.save();c.translate(560,900);c.scale(z,z);c.translate(-560,-900);gensBg(c,t);
  const pk=o.pale,ph=(i)=>i*1.7;
  lay(c,g=>bust3(g,580,712,1.12,t,{beard:'blk',tun:'#2b4aa8',cloak:'#c97c3c',scale:1,plume:'#2a4aa0',pale:pk,look:o.look1||[0,0],ph:ph(1),worry:.7}),.6,{k:'G1'});
  lay(c,g=>bust3(g,300,900,1.55,t,{beard:'gry',tun:'#5a2a4a',cloak:'#c97c3c',plume:'#4a2050',pale:pk,cl:o.cl||0,look:[.1,0],ph:ph(2),worry:.8}),6.5,{k:'G2'});
  lay(c,g=>bust3(g,905,935,1.4,t,{beard:'blk',tun:'#2b4aa8',cloak:'#efe4d2',cloakLeft:1,plume:'#c86a2a',pale:pk,talk:o.talk||0,look:o.look3||[-.2,0],ph:ph(3),worry:.75}),1.6,{k:'G3'});
  c.restore();PST={bloom:.26,rays:0,flare:0,bok:[12,21,['#ffb68a','#c8b0ff'],.7,{y0:200,y1:1500}],motes:18};}
D3.gens=(c,t,lt,k)=>gens(c,t,lt,k,{pale:.15+.6*ss(.15,1,k),look1:[Math.sin(t*1.3)*.3,0],look3:[-.25,0]});
D3.gens2=(c,t,lt,k)=>gens(c,t,lt,k,{pale:.82,cl:ss(.1,.3,k),talk:(Math.sin(t*16)*.5+.5)*.8*ss(0,.1,k),look1:[.4,.1],look3:[-.4,.1]});

/* ---------- 10. рука на мече ---------- */
D3.hand=(c,t,lt,k)=>{setL(.5,-.6,'#ffc890','#2a1432');const z=1.02+.05*k;c.save();c.translate(560,900);c.scale(z,z);c.translate(-560,-900);
  lay(c,g=>{g.fillStyle=LG(g,0,0,W,0,[[0,'#3a2216'],[.6,'#5a3420'],[.62,'#1c2a6a'],[1,'#0e1640']]);g.fillRect(-100,-100,W+200,H+200);g.fillStyle='rgba(255,160,90,.14)';g.fillRect(0,0,W,H);},14,{k:'HB'});
  handSword(c,610,820,1.7,t,{sq:ss(.15,.6,k)});c.restore();
  PST={bloom:.2,rays:0,flare:0,bok:[8,23,['#ffb68a'],.6,{y0:300,y1:1500}],motes:14};};
/* ---------- 12. садишься на Буцефала → дыбы против солнца с лучами ---------- */
D3.rear=(c,t,lt,k)=>{const cut=1.15;
  if(lt<cut){const hy=1060,sx=700,sy=hy-30;setL(.2,-.9,'#ffc08a','#2c1236');const G=gcam({hy});
    vista(c,t,{hy,sx,sy,sr:.85,bh:18,bhz:.25,beams:[[-.05,.05,.1]],beamA:.6,g:G,by0:300,by1:760,birds:5,seed:12});
    const P=hMix(HPOSE.stand,{FL:[.5+.4*Math.sin(t*7),-.4,-.2],na:-1.25,ha:.8},ss(.3,.6,lt/cut)),R0=hRig(P),s=4.4,x=540,gy=1420,y=gy-R0.ground*s;
    gshLong(c,x-20,gy,380,520,.5,40);
    const R=horseF(c,P,x,y,s,1,t,{blanket:'#c8282e'});riderF(c,R,x,y,s,1,t,{});
    PST={sun:[sx,sy],bloom:.14,rays:.4,flare:.3,bok:[12,25,['#ffd4b8','#ffb6c8','#ffffff'],.7,{y0:200,y1:1400}],motes:26};return;}
  const l2=lt-cut,hy=1230,sx=600,sy=1190;setL(.1,-.9,'#ffd09a','#2c1236');const G=gcam({hy,f:900,hc:1.2});const z=1+.035*l2;
  c.save();c.translate(540,1300);c.scale(z,z);c.translate(-540,-1300);
  vista(c,t,{hy,sx,sy,sr:.9,bh:14,bhz:.25,beams:0,beamA:0,g:G,by0:300,by1:900,birds:4,seed:14});
  burst3(c,sx,sy-120,11,1500,.13*cl(l2/.4),t*.05,'#ffd8b0',14);
  const kr=E.outB(cl(l2/.5),1.15),P=hMix(HPOSE.stand,HPOSE.rear,kr),pw=Math.sin(t*8)*.16*kr;P.FL=[P.FL[0]+pw,P.FL[1]-pw*1.4,P.FL[2]];P.FR=[P.FR[0]-pw,P.FR[1]+pw*1.1,P.FR[2]];
  const R0=hRig(P),s=5.4,x=560,gy=1560,y=gy-R0.ground*s;
  gsh(c,x-60,gy+2,420,36,.65);
  c.save();for(let i=0;i<16;i++){const a=(l2*1.1+i/16)%1,px=x-80+(H1(i)-.5)*360,py=gy-a*110,r=36+a*110;c.globalAlpha=(1-a)*.2*kr;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(230,170,130,.8)'],[1,'rgba(230,170,130,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  const R=horseF(c,P,x,y,s,1,t,{blanket:'#c8282e'});riderF(c,R,x,y,s,1,t,{wind:1.3,lean:.3});
  c.restore();
  PST={sun:[sx,sy],bloom:.14,rays:.7,flare:.3,bok:[14,27,['#ffd4b8','#c8b0ff','#ffffff'],.8,{y0:150,y1:1200,r1:100}],motes:30,raysR:190};};
/* ---------- 13. Пелла, 344 до н.э.: манеж, лучи по полу, мальчик и конь ---------- */
function pellaRoom(c,t){c.fillStyle=LG(c,0,0,0,H,[[0,'#6a4026'],[.2,'#d9a46c'],[.45,'#f4d7a8'],[.62,'#f0c98e'],[.63,'#c98e58'],[1,'#5a3420']]);c.fillRect(0,0,W,H);
  // колоннада: просветы между колоннами — яркий двор
  c.fillStyle='#f6dfb6';c.fillRect(80,560,980,560);
  for(let i=0;i<6;i++){const x=60+i*190;shp(c,pR(x,520,74,640,8),'#f2d9b0',{d:.45,h:.35,v:.25,i:.3,r:.6,rd:4,rb:4,lc:'#ffffff'});shp(c,pR(x-14,500,102,34,4),'#e8c898',{d:.4,h:.3,r:.5});shp(c,pR(x-14,1150,102,30,4),'#e2bf8a',{d:.4,h:.3,r:.4});}
  shp(c,pR(-40,430,W+80,90,0),'#e9c896',{d:.4,h:.3,v:.4,r:.4});
  // пол в перспективе
  c.fillStyle=LG(c,0,1180,0,H,[[0,'#e7b47a'],[.4,'#c8874e'],[1,'#4a2a18']]);c.fillRect(0,1180,W,H-1180);
  // лучи по полу и в воздухе
  c.save();c.globalCompositeOperation='screen';for(const [x0,w,a] of [[-160,220,.26],[180,150,.2],[430,120,.14]]){c.fillStyle=LG(c,x0,300,x0+700,1900,[[0,`rgba(255,236,190,${a})`],[1,'rgba(255,220,160,0)']]);c.beginPath();c.moveTo(x0,300);c.lineTo(x0+w,300);c.lineTo(x0+w+900,1900);c.lineTo(x0+700,1900);c.closePath();c.fill();}c.restore();}
D3.pella=(c,t,lt,k)=>{setL(-.8,-.5,'#ffe2b0','#3a2014');const rv=eo(cl(lt/.55));
  c.save();if(rv<1){c.beginPath();c.arc(540,980,rv*1350,0,TAU);c.clip();}
  const z=1.04-.04*k;c.save();c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);
  pellaRoom(c,t);
  // дикий конь на дыбах до «никто»; на «кроме тебя» опускается и тянется мордой к ладони
  const kb=ss(2.2,2.7,lt),wild=1-kb,P0=hMix(HPOSE.rear,HPOSE.buck,.5+.5*Math.sin(t*3.2)),P=hMix(P0,HPOSE.bow,kb*.92);P.na=lp(P.na,-1.45,wild*.6);P.ha=lp(P.ha,.7,wild*.6);
  const R0=hRig(P),s=5.0,x=760,gy=1520,y=gy-R0.ground*s;
  gsh(c,x-40,gy+2,340,32,.5,'#4a2410');
  c.save();for(let i=0;i<12;i++){const a=(lt*1.3+i/12)%1,px=x-60+(H1(i)-.5)*300,py=gy-a*80,r=26+a*80;c.globalAlpha=(1-a)*.22*wild;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(220,170,120,.9)'],[1,'rgba(220,170,120,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  horseF(c,P,x,y,s,-1,t,{col:'#141010',fa:'#ffcf9a',fk:1.05,bridle:0});
  const bx=lp(150,lp(250,300,kb),ss(0,2.1,lt));gsh(c,bx,1493,70,12,.4,'#4a2410');{const rch=Math.max(ss(1.0,1.5,lt)*.6,kb),wk=1-ss(1.6,2.1,lt),bs=.86,BP=wk>.05?poseWalk(t,{s:bs,x0:bx,v:0,floor:1490,T:.75}):poseStand(bx,1490,bs,{});BP.shR=lp(BP.shR,-1.75,rch);BP.elR=lp(BP.elR,-.15,rch);manC(c,BP,bs,'boy',t,{});}
  tag3(c,'АЛЕКСАНДР · 12 ЛЕТ',bx+50,1180,{s:19,a:cl((lt-.6)/.25)});
  c.restore();
  lay(c,g=>{g.fillStyle=LG(g,0,0,260,0,[[0,'#1c0f0a'],[1,'#4a2a18']]);g.fillRect(-60,-50,240,H+100);},14,{k:'PC'});
  c.restore();
  if(rv<1){c.save();c.strokeStyle='rgba(255,240,210,.85)';c.lineWidth=10;c.filter='blur(4px)';c.beginPath();c.arc(540,980,rv*1350,0,TAU);c.stroke();c.restore();}
  PST={bloom:.16,rays:.2,raysAt:[150,330],flare:0,bok:[14,29,['#fff0d0','#ffd8a0'],.7,{y0:200,y1:1600,r1:90}],motes:60,grade:['#ffb060',.1]};};
/* ---------- 14а. Буцефал галопом крупно: конь во весь кадр, строй вдали размыт ---------- */
// v4: вблизи — только конь силуэтом против заката, камера летит рядом; всадник срезан кадром (без лица и юбки)
function rideClose(c,t,lt){const hy=1300,sx=700,sy=hy-70;setL(-.1,-1,'#ffc08a','#2c1236');const G=gcam({hy,f:1000,hc:1.4,x0:lt*30});
  vista(c,t,{hy,sx,sy,sr:1.3,bh:12,beams:[[-.25,.06,.16]],g:G,by0:280,by1:900,birds:5,seed:18});
  lay(c,g=>{for(let i=0;i<46;i++){const x=((i*52-lt*1500)%2400+2400)%2400-200;solBack(g,x,hy+16,.19,t,{ph:i,spear:1});}},2.2,{k:'RC1',tint:'rgba(70,26,44,1)',ta:.55});
  const s=6.3,x=lp(420,560,lt/.85),gy=1520,P=hGal((t*2.7)%1);
  c.save();for(let i=0;i<30;i++){const a=(t*2.2+i/30)%1,px=x-380-a*900,py=gy-30-a*90,r=50+a*190;c.globalAlpha=(1-a)*.3;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(236,170,120,.85)'],[1,'rgba(236,170,120,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  const hr=g=>{const R=horseF(g,P,x,gy-64*s,s,1,t,{blanket:'#7a1018',col:'#0e0b10'});riderF(g,R,x,gy-64*s,s,1,t,{wind:2.2,lean:.34});};
  lay(c,hr,14,{k:'RCG',tint:'rgba(255,186,120,1)',ta:1,a:.55});lay(c,hr,0,{k:'RCH',tint:'rgba(12,8,12,1)',ta:.94});
  // контровой свет по спине коня
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,sy,0,900,[[0,'rgba(255,200,140,.22)'],[1,'rgba(255,200,140,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.strokeStyle='rgba(255,230,200,.2)';c.lineWidth=3;for(let i=0;i<18;i++){const y0=260+H1(i*3)*1500,x0=((H1(i)*W*1.5-lt*3200)%(W*1.5)+W*1.5)%(W*1.5)-200;c.beginPath();c.moveTo(x0,y0);c.lineTo(x0+320,y0);c.stroke();}c.restore();
  lay(c,g=>{for(let i=0;i<4;i++){const x0=((i*420-lt*2600)%1680+1680)%1680-300;g.strokeStyle='#1a0f0c';g.lineWidth=22;g.beginPath();g.moveTo(x0,-40);g.lineTo(x0+10,H+40);g.stroke();}},9,{k:'RC3'});
  PST={sun:[sx,sy],bloom:.24,rays:.5,flare:.35,bok:[14,31,['#ffd4b8','#ffb6c8','#ffffff'],.8,{y0:200,y1:1500}],motes:30};}
/* ---------- 14. проезд вдоль строя: передний план — спины и древки в расфокусе, всадник галопом ---------- */
D3.ride=(c,t,lt,k)=>{if(lt>=1.0&&lt<1.85){rideClose(c,t,lt-1.0);return;}const lw=lt<1.0?lt:lt-.85;k=lw/2.15;const hy=830,sx=480,sy=hy-28;setL(-.1,-1,'#ffc08a','#2c1236');const pan=lw*240,G=gcam({hy,f:1000,hc:2.4,x0:pan/90});
  vista(c,t,{hy,sx,sy,sr:1.2,bh:16,beams:[[-.25,.06,.16],[.15,.05,.12]],g:G,by0:240,by1:640,birds:6,seed:16});
  lay(c,g=>{for(let i=0;i<40;i++){const X=-18+i*1.1,[x,y,s]=G.P(X,42);if(x<-60||x>W+60)continue;const h=1.8*s;g.drawImage(macSpr(i%6),x-h*.35,y-h*1.06,h*.7,h*1.15);spear3(g,x+h*.2,y-h*.62,4*s,(H1(i)-.5)*.06,Math.max(1,h*.035),{});}},1.0,{k:'R1',tint:'rgba(255,170,130,1)',ta:.25});
  const ph=(t*2.3)%1,P=hGal(ph),s=1.7,x=lp(330,760,k),gy=hy+2400/14;gsh(c,x-6,gy+2,140,12,.5);
  const R=horseF(c,P,x,gy-64*s,s,1,t,{blanket:'#c8282e',col:'#121016'});riderF(c,R,x,gy-64*s,s,1,t,{wind:1.6,lean:.1});
  // средний план: воины по бокам, резко
  for(const [X,Z,v] of [[-3.4,8,1],[-2.6,9.2,3],[3.2,8.6,2],[2.4,9.8,5]]){const [x0,y0,s0]=G.P(X+pan/90,Z);const h=1.8*s0,ms=h/420;gsh(c,x0,y0,h*.3,h*.06,.45);const fn=()=>manC(c,poseStand(x0,y0,ms,{}),ms,'mac',t,{spear:{a:-.04,l:330}});if(X>0)mir(c,x0,fn);else fn();}
  lay(c,g=>{for(let i=0;i<6;i++){const x0=((i*300-lt*900)%1800+1800)%1800-360,y0=2050+H1(i)*100,s2=1.9+H1(i*3)*.4;manC(g,poseStand(x0,y0,s2,{}),s2,'mac',t,{spear:{a:-.04,l:330}});}},7,{k:'R2'});
  lay(c,g=>{for(let i=0;i<7;i++){const x0=((i*230-lt*700)%1610+1610)%1610-200;g.strokeStyle='#22140e';g.lineWidth=16;g.beginPath();g.moveTo(x0,-40);g.lineTo(x0+8,H+40);g.stroke();}},5,{k:'R3'});
  PST={sun:[sx,sy],bloom:.26,rays:.55,flare:.4,bok:[14,31,['#ffd4b8','#ffb6c8','#ffffff'],.9,{y0:200,y1:1500}],motes:36};};
/* ---------- 15. лица солдат: смотрят на тебя ---------- */
D3.eyes=(c,t,lt,k)=>{setL(.5,-.55,'#ffc890','#2a1432');const pan=lp(-30,40,eio(k));c.save();c.translate(-pan,0);gensBg(c,t);
  const lk=[lp(.6,0,ss(.45,.8,k)),lp(.1,0,ss(.45,.8,k))];
  lay(c,g=>bust3(g,930,690,1.18,t,{beard:'blk',lin:'#efe6d6',plume:'none',look:[-.3+lk[0]*.2,lk[1]],ph:4,worry:.15}),1.4,{k:'S1'});
  lay(c,g=>bust3(g,520,800,1.34,t,{young:1,tun:'#a82a2a',lin:'#efe6d6',plume:'#c8282a',look:lk,ph:5,worry:.1}),.3,{k:'S2'});
  lay(c,g=>bust3(g,150,1010,1.75,t,{beard:'blk',lin:'#e8dcc8',plume:'none',look:[.2+lk[0]*.2,lk[1]],ph:6,worry:.2}),7,{k:'S3'});
  c.restore();PST={bloom:.26,rays:0,flare:0,bok:[12,33,['#ffb68a','#c8b0ff'],.7,{y0:200,y1:1500}],motes:18};};

/* ---------- 16. тактика: клин гетайров кубиками в 3D ---------- */
function cube3(c,cam,X,Y,Z,s,cols,glow,E0){const v=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]].map(p=>cam.P(X+p[0]*s,Y+p[1]*s,Z+p[2]*s));
  const face=(ids,col,shade)=>{const q=ids.map(i=>v[i]);c.fillStyle=col;c.beginPath();c.moveTo(q[0][0],q[0][1]);for(let i=1;i<4;i++)c.lineTo(q[i][0],q[i][1]);c.closePath();c.fill();
    c.fillStyle=LG(c,q[0][0],q[0][1],q[2][0],q[2][1],[[0,'rgba(255,255,255,'+shade+')'],[1,'rgba(0,0,0,'+shade*.6+')']]);c.fill();};
  if(glow){const p=cam.P(X,Y,Z);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,p[0],p[1],0,p[3]*s*5,[[0,'rgba(255,200,90,.7)'],[1,'rgba(255,170,60,0)']]);c.fillRect(p[0]-p[3]*s*5,p[1]-p[3]*s*5,p[3]*s*10,p[3]*s*10);c.restore();}
  const e=E0||[0,-26,-30],vis=(cx,cy,cz,nx,ny,nz)=>(e[0]-cx)*nx+(e[1]-cy)*ny+(e[2]-cz)*nz>0;
  if(vis(X,Y-s,Z,0,-1,0))face([0,1,5,4],cols[0],.18);if(vis(X,Y,Z-s,0,0,-1))face([3,2,1,0],cols[1],.08);if(vis(X+s,Y,Z,1,0,0))face([1,2,6,5],cols[2],.1);if(vis(X-s,Y,Z,-1,0,0))face([3,0,4,7],cols[2],.1);return v;}
D3.wedge=(c,t,lt,k)=>{c.fillStyle=LG(c,0,0,0,H,[[0,'#0a0f22'],[.5,'#0f1832'],[1,'#05070f']]);c.fillRect(0,0,W,H);
  const E0=[0,-26,-30+lt*.6],cam=cam3(lookAt(E0,[0,0,12+lt*.6],1250));
  // сетка земли
  c.save();c.strokeStyle='rgba(120,150,220,.08)';c.lineWidth=1.5;for(let i=-12;i<=12;i++){const a=cam.P(i*3,1,-6),b=cam.P(i*3,1,70);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}for(let j=0;j<20;j++){const a=cam.P(-40,1,j*4),b=cam.P(40,1,j*4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();
  // строй врага — красная линия вдали, размыта
  lay(c,g=>{for(let i=-9;i<=9;i++)cube3(g,cam,i*2.4,0,52,1,['#c0303a','#7a1a22','#9a2430'],0,E0);},3.5,{k:'W1'});
  tag3(c,'ВРАГ',150,cam.P(-20,-2,52)[1]-10,{s:16,col:'#ff6a6a',bc:'rgba(255,90,90,.7)'});
  // клин: вершина — ты (золото), ряды шире назад
  const fw=lt*.8,list=[];for(let r=0;r<5;r++)for(let i=0;i<=r;i++){const X=(i-r/2)*2.9,Z=24-r*3.1+fw,del=r*.12+i*.03;list.push([X,Z,r===0,del]);}
  list.sort((a,b)=>b[1]-a[1]);
  for(const [X,Z,me,del] of list){const a=cl((lt-del)/.35),Y=-lp(9,0,E.outB(a));if(a<=0)continue;
    const p0=cam.P(X,1,Z),p1=cam.P(X,1,Z-26);c.save();c.globalAlpha=a*.55;c.strokeStyle=me?'rgba(255,200,90,.8)':'rgba(220,210,190,.45)';c.lineWidth=2.5;c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(p1[0],p1[1]);c.stroke();c.restore();
    c.save();c.globalAlpha=a;cube3(c,cam,X,Y,Z,.78,me?['#ffe08a','#d08a20','#f0b040']:['#f4e4c4','#b89a6e','#d8bf92'],me,E0);c.restore();}
  // «ТЫ» и стрелка
  const tp=cam.P(0,-1.6,24+fw),ap=cam.P(0,-1.6,34+fw);const ka=cl((lt-.5)/.3);c.save();c.globalAlpha=ka;c.strokeStyle='rgba(255,215,130,.9)';c.lineWidth=3;c.setLineDash([12,10]);c.beginPath();c.moveTo(tp[0],tp[1]-30);c.lineTo(ap[0],ap[1]);c.stroke();c.setLineDash([]);
  c.fillStyle='#ffd88a';c.beginPath();c.moveTo(ap[0],ap[1]-22);c.lineTo(ap[0]+16,ap[1]+4);c.lineTo(ap[0]-16,ap[1]+4);c.closePath();c.fill();c.restore();
  tag3(c,'ТЫ',tp[0]+100,tp[1]-40,{s:18,a:ka,br:[tp[0]-60,tp[1]-70,120,110]});
  // плиты переднего плана в расфокусе
  lay(c,g=>{for(const [X,Z] of [[-11,4],[11,3]])cube3(g,cam,X,-1,Z,2.6,['#e6d4b0','#9a8058','#c2a87e'],0,E0);},14,{k:'W2'});
  PST={bloom:.42,rays:0,flare:0,bok:[8,35,['#ffd88a','#9fb8ff'],.5,{y0:300,y1:1500}],motes:10,hud:'tac'};};

/* ---------- кадр ---------- */
Object.assign(D3,D4);
CLIP.fonts=['700 40px Osw','600 20px JBM','700 20px JBM'];
CLIP.init=async()=>{hordeTex();mapTex();for(let v=0;v<6;v++){macSpr(v);perSpr(v);}};
CLIP.draw=(c,t,i)=>{reset(c);let si=0;while(si<S3.length-1&&t>=S3[si+1].t0)si++;const S=S3[si],lt=t-S.t0,k=cl(lt/(S.t1-S.t0));PST={};
  c.save();D3[S.d](c,t,lt,k);c.restore();reset(c);
  const P=PST;if(P.bloom)bloom3(c,P.bloom*.85);if(P.sun&&P.rays)rays3(c,P.sun[0],P.sun[1],P.rays,{r:P.raysR??170});if(P.raysAt&&P.rays)rays3(c,P.raysAt[0],P.raysAt[1],P.rays,{r:260});
  if(P.sun&&P.flare)flare3(c,P.sun[0],P.sun[1],P.flare,t);
  if(P.bok)bokeh3(c,t,P.bok[0],P.bok[1],P.bok[2],P.bok[3],P.bok[4]);if(P.motes)motes3(c,t,P.motes,si*7+1,'#ffe2b0',.9);
  vig3(c);grade3(c,...(P.grade||['#ff9a5a',.06]));
  if(t<.5){c.fillStyle=`rgba(0,0,0,${1-eo(t/.5)})`;c.fillRect(0,0,W,H);}
  hud3(c,t,S.h||['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']);{let ci=0;for(let j=0;j<S.ch.length;j++)if(t>=S.ch[j].t0-.03)ci=j;if(!(S.ns&&S.ns.includes(ci)))sub3(c,subsAt(S,t),{s:120,y:S.sy||1232});}grain(c,i||0,.055);};
