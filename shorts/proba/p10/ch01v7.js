"use strict";
/* «Духless», глава 01 v7 (01.12; Андрей на v6: «супер уёбищно, проблема во всём», «все детали на предметах должны быть проработаны
   до мелочей», «руки опять», «v15 — там чувствуешь предмет, будто это 3D-модель от художника», «людей всё равно рисовать придётся —
   показать Мишу и Вадима»).
   - Вещи — уровень v15 / DL_EN (kit7.js): один свет, темнота, фактура, блик, мягкая тень, дымка, боке, глубина резкости.
   - Рук нет нигде: договор подписывает ручка сама (договор v10 — принят), карта сама касается терминала, стаканы сами съезжаются.
   - Люди — принятые nightB (ch01 / ch01v2) по грудь, крупно, без рук; на них тот же свет, дымка и боке, что на вещах.
   - Кадр на каждую фразу (17 кадров на 26 с), у сцены свой цвет. Договор — «Кредитный инспектор: М. Андреев».
   - Текст, время слов, субтитры, HUD, плашка главы — как в ch01.js. t = 0 — удар «Кашалота» после карусели.
   N=777 node render.mjs ch01v7 vip out.mp4 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','700 40px Cav','700 40px Osw','300 40px Osw','600 40px JBM','700 40px Play'];
const C7={};
const C7SH=[[0,2.14,'wake','09:14 · МОСКВА-СИТИ'],[2.14,3.33,'meet','09:14 · МОСКВА-СИТИ'],[3.33,4.8,'want','09:15 · МОСКВА-СИТИ'],
  [4.8,5.9,'boss','19:05 · КАБИНЕТ ШЕФА'],[5.9,7.34,'pension','19:05 · КАБИНЕТ ШЕФА'],[7.34,8.6,'paradise','19:06 · КАБИНЕТ ШЕФА'],[8.6,10.4,'sign','19:06 · КАБИНЕТ ШЕФА'],
  [10.4,12.06,'misha','23:40 · КЛУБ МИШИ, ВИП'],[12.06,14,'opening','23:41 · КЛУБ МИШИ'],[14,15.25,'till','23:52 · КЛУБ МИШИ'],[15.25,16.8,'hole','23:52 · КЛУБ МИШИ'],
  [16.8,18.13,'vadim','23:58 · КЛУБ МИШИ, ВИП'],[18.13,19.4,'same','23:58 · КЛУБ МИШИ, ВИП'],[19.4,21.6,'invest','00:04 · КЛУБ МИШИ, ВИП'],
  [21.6,22.94,'all','00:30 · МОСКВА'],[22.94,24.48,'pay','01:20 · БАР VELVET'],[24.48,25.9,'blind','03:47 · ТВЕРСКАЯ']];
const C7TR={2.14:'cut',3.33:'whipv',4.8:'whip',5.9:'cut',7.34:'cut',8.6:'whipv',10.4:'blink',12.06:'whip',14:'whipv',15.25:'flash',16.8:'whip',18.13:'cut',19.4:'whipv',21.6:'flash',22.94:'whip',24.48:'cut'};
// цвет по сценам (fin10): соседние спорят — холодный день, тёплая лампа, фиолетовый вип, розовый неон, красная касса, янтарь, синий экран
const C7FIN={wake:{warm:'#ffe2c0',cool:'#5a7898',ga:.12,vig:.5,bloom:.18},meet:{warm:'#ffe6c8',cool:'#56789c',ga:.14,vig:.45,bloom:.2},want:{warm:'#fff0d8',cool:'#4a6a8e',ga:.12,vig:.55,bloom:.16},
  boss:{warm:'#ff9a52',cool:'#2a2a4a',ga:.16,vig:.6,bloom:.2},pension:{warm:'#ffb46a',cool:'#3a2a30',ga:.14,vig:.62,bloom:.18},paradise:{warm:'#ffd89a',cool:'#2a3a5a',ga:.12,vig:.55,bloom:.18},
  sign:{warm:'#ffc58a',cool:'#3a4a6a',ga:.16,vig:.55,bloom:.18},misha:{warm:'#c7b8ff',cool:'#2a3a7a',ga:.15,vig:.55,bloom:.22},opening:{warm:'#ff4fae',cool:'#2a1240',ga:.16,vig:.6,bloom:.26},
  till:{warm:'#ff5a3a',cool:'#1a2030',ga:.15,vig:.65,bloom:.2},hole:{warm:'#ff3a2a',cool:'#1a1018',ga:.16,vig:.6,bloom:.24},vadim:{warm:'#ffb35a',cool:'#2a3a6a',ga:.16,vig:.55,bloom:.2},
  same:{warm:'#ffb050',cool:'#3a2440',ga:.16,vig:.55,bloom:.26},invest:{warm:'#9fd0ff',cool:'#14305a',ga:.14,vig:.58,bloom:.2},all:{warm:'#ffb878',cool:'#3a2a24',ga:.14,vig:.55,bloom:.16},
  pay:{warm:'#ff5ab4',cool:'#2a1040',ga:.16,vig:.55,bloom:.24},blind:{warm:'#7fb6ff',cool:'#0e1a34',ga:.15,vig:.62,bloom:.2}};
const C7HH={wake:.4,meet:.7,want:.45,boss:.6,pension:.4,paradise:.25,sign:.35,misha:.8,opening:.45,till:.55,hole:.5,vadim:.8,same:.35,invest:.4,all:.3,pay:.55,blind:.5};
const C7Z={wake:.0,meet:.06,want:.07,boss:.06,pension:.07,paradise:.0,sign:.0,misha:.06,opening:.08,till:.0,hole:.04,vadim:.06,same:.05,invest:.05,all:.06,pay:.06,blind:.06};
const C7SHK=[[6.36,9],[16.3,20],[18.74,9],[24.06,10]];
const S7={ol:'#0c0f17',lw:2.3,flat:true};

/* ---------- люди по грудь (принятые головы nightB), без рук ---------- */
const FD7={day:{sk:'#d8ad99',ss:'#8e6c6a',sd:'#5e4749',rim:'#f2f6ff'},dayW:{sk:'#ddb39d',ss:'#93716d',sd:'#61494b',rim:'#f2f6ff'},warm:{sk:'#dca68c',ss:'#8c5c50',sd:'#5c3a34',rim:'#ffd2a6'},
  vipM:{sk:'#bd9d93',ss:'#735c69',sd:'#4b3d4b',rim:'#dcecff'},vipV:{sk:'#cfa892',ss:'#7a5e60',sd:'#4f3f46',rim:'#ffd9a8'}};
function bust7(c,x,y,s,fn,P){c.save();c.translate(x,y);c.scale(s,s);fn(c,{...S7,s},{ty:44,...P});c.restore();}
// Вадим: как c2vadim, но светлее волосы (актёр — блондин)
function vadim7(c,S,P){const F=P.F,ty=P.ty,jk={c:'#1c2232',s:'#10141e',d:'#0a0d14'},sh='#86a0c0',shS='#5a6e8e';
  gTorsoN(c,S,{...P,cx:-1.2},jk);
  const vee=['M',-7.6,4.8,'L',-1.6,30,'L',5.6,4.8,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.6,5,'L',8,5,'L',8,32,'L',-1.2,32,'Z']);c.fill();});
  const tie=['M',-2.7,10.6,'L',.5,10.6,'L',1.3,27,'L',-1.2,30.4,'L',-3.6,27,'Z'],knot=['M',-3.4,7.2,'L',1.2,7.2,'L',.5,10.8,'L',-2.7,10.8,'Z'];
  gP(c,tie);gInk(c,S,'#1d2235',.7);gIn(c,tie,()=>{c.strokeStyle='#2f3754';c.lineWidth=.38;for(let k=-6;k<16;k++){c.beginPath();c.moveTo(-6,8+k*1.7);c.lineTo(3,12+k*1.7);c.stroke();}});gP(c,knot);gInk(c,S,'#232940',.7);
  const lapL=['M',-7.6,4.8,'L',-12.6,14,'L',-9.6,15.6,'L',-12.2,20.4,'L',-1.9,30,'Z'],lapR=['M',5.6,4.8,'L',10.4,14,'L',7.4,15.6,'L',10,20.4,'L',-1.3,30,'Z'];gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
  const col=['M',-7.2,4,'L',-4.6,9.8,'L',-1.4,6.8,'L',-5.6,2.4,'Z'],colR=['M',5.2,4,'L',2.6,9.8,'L',-.8,6.8,'L',3.6,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);
  const neck=['M',-6.2,-2.8,'C',-6.4,0,-6.6,2.4,-6.8,4.2,'C',-3.8,5.6,2.2,5.6,5,4.2,'C',4.8,2.4,4.6,0,4.4,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gP(c,neck);gInk(c,S,null,.8);
  const nod=P.nod||0;c.save();c.translate(-.8,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  const hair=(cc,SS)=>{const hp=['M',-9.1,-12.6,'C',-9.6,-16,-9.4,-20.6,-7.2,-23.4,'C',-5.2,-26.2,-1.8,-27.5,2,-27.3,'C',5.8,-27.1,8.8,-25.2,9.4,-21.6,'C',9.8,-18.8,9.4,-15.4,8.9,-12.6,'C',8.5,-14.8,8.1,-16.6,7.3,-17.8,'C',6.3,-19,5.1,-19.2,4.3,-18.8,'C',3.1,-20,1.1,-20.6,-.9,-20.4,'C',-2.9,-20.2,-4.5,-19.6,-5.5,-18.6,'C',-6.7,-17.8,-7.7,-16.2,-8.2,-13.8,'Z'];
    gP(cc,hp);cc.fillStyle='#c4a16a';cc.fill();
    gIn(cc,hp,()=>{cc.fillStyle='#8a6c42';gP(cc,['M',2,-30,'L',12,-30,'L',12,-10,'L',8,-12,'C',8.6,-18,7.2,-23.4,2.6,-26,'Z']);cc.fill();
      cc.fillStyle='rgba(138,108,66,.8)';gP(cc,['M',-10,-15.6,'C',-8.4,-17,-7.2,-18.4,-6.6,-19.8,'L',-10,-21.4,'Z']);cc.fill();
      cc.strokeStyle='#ead2a0';cc.lineCap='round';cc.lineWidth=.6;gP(cc,['M',-5.6,-21.8,'C',-2.6,-25,2.6,-25.8,6.2,-23.8]);cc.stroke();cc.lineWidth=.4;gP(cc,['M',-3.2,-20.4,'C',-.4,-22.8,3,-23.2,5.8,-21.8]);cc.stroke();
      cc.strokeStyle='rgba(90,70,40,.6)';cc.lineWidth=.3;gP(cc,['M',-6.4,-20,'C',-4.8,-23.8,-1,-25.8,2.6,-26]);cc.stroke();gP(cc,['M',0,-20.4,'C',2,-22.4,4.8,-23,7.4,-21.8]);cc.stroke();});
    gRim(cc,SS,hp,F.rim,.35,.45,0,.6);gP(cc,hp);gInk(cc,SS,null,1);};
  gHeadN(c,S,{F,head:VADIM_HEAD,dx:P.dx,open:(P.open??.5)*(1-.35*nod),low:.42,look:P.look??-.2,ey:-11.6,by:-14.9,bw:.62,brow:'#7a6440',browUp:1,mouth:P.smile?'smirk':'flat',hair,rimDx:1.1,rim2:F.rim,rim2dx:-.9,iris:'#33424f',age:.32});
  c.save();c.translate(P.dx||0,0);c2mouth(c,S,P.talk||0,P.smile);c.restore();c.restore();}
// шеф: тяжелее, седые густые волосы назад (как в фильме)
const P7BOSS=(t,o={})=>({F:FD7.warm,jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#6a1a22',hair:c1hair('#a7a9ae','#6c6f76','part'),age:1,lines:1,furrow:1,wide:1.18,mouth:'flat',...o});
// переговорная: трое (как в принятой v2/v3)
const P7L=(o={})=>({F:FD7.day,jk:{c:'#3a3f4a',s:'#23272f',d:'#15181d'},shirt:'#e6ebf1',shirtS:'#98a1af',tie:'#26324c',hair:c1hair('#2a2220','#160f0d','short'),glasses:1,mouth:'smirk',...o});
const P7C=(o={})=>({F:FD7.day,jk:{c:'#23272f',s:'#15181d',d:'#0c0e12'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#6a1f28',hair:c1hair('#3e3b3a','#242220','short'),age:.85,lines:1,furrow:1,wide:1.06,mouth:'flat',...o});
const P7R=(o={})=>({F:FD7.dayW,jk:{c:'#2b3446',s:'#191f2b',d:'#0f131a'},shirt:'#d4e0ee',shirtS:'#8696ad',tie:null,hair:c1hair('#5a4030','#3a2a20','part'),mouth:'flat',browUp:1,age:.35,...o});

/* ---------- общее: слой фона с размытием (глубина), боке, лучи ---------- */
const c7e=(t,a,d)=>eio(cl((t-a)/d));
function c7soft(c,px,fn){const b=K7.buf('soft');fn(b);c.save();c.filter=`blur(${px}px)`;c.drawImage(b.canvas,0,0);c.restore();}
function c7lids(c,op,blur=0){if(op>=1)return;const hcl=H/2*(1-op);c.save();if(blur)c.filter=`blur(${blur}px)`;c.fillStyle='#030407';
  c.beginPath();c.moveTo(-80,-80);c.lineTo(W+80,-80);c.lineTo(W+80,hcl);c.quadraticCurveTo(W/2,hcl+120*(1-op)+30,-80,hcl);c.fill();
  c.beginPath();c.moveTo(-80,H+80);c.lineTo(W+80,H+80);c.lineTo(W+80,H-hcl);c.quadraticCurveTo(W/2,H-hcl-120*(1-op)-30,-80,H-hcl);c.fill();c.restore();}

/* ===================== 1–2. ПЕРЕГОВОРНАЯ: утро, Москва-Сити, трое смотрят на тебя ===================== */
function c7meetScene(c,t,o={}){
  // окно во всю стену: город (размыт — глубина), солнце слева
  c7soft(c,o.bg??5,x=>{c1city(x,1060,true,5);x.save();x.globalCompositeOperation='screen';x.fillStyle=RG(x,140,320,0,900,[[0,'rgba(255,244,222,.75)'],[.35,'rgba(255,236,206,.25)'],[1,'rgba(255,230,200,0)']]);x.fillRect(0,0,W,H);x.restore();});
  // рамы окна
  c.fillStyle='rgba(40,46,56,.92)';for(const x of [-10,350,710,1070])c.fillRect(x-14,0,28,1200);c.fillRect(0,92,W,22);c.fillStyle='rgba(255,255,255,.12)';for(const x of [-10,350,710,1070])c.fillRect(x-14,0,4,1200);
  // блики на стекле
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,W,500,[[0,'rgba(255,255,255,0)'],[.42,'rgba(255,255,255,0)'],[.47,'rgba(255,255,255,.10)'],[.52,'rgba(255,255,255,0)']]);c.fillRect(0,0,W,1200);c.restore();
  // люди: дальний центр, ближние по бокам; все смотрят на тебя и говорят наперебой
  const tl=[[2.3,3.0],[3.4,4.2]],tc=[[2.2,2.9],[3.0,3.8]],tr=[[2.5,3.3]];
  bust7(c,540,980,11.2,c2person,P7C({open:.42*c1blink(t,.4),dx:.15,look:.04,talk:c2talk(t,tc,1),nod:.5*c2bump(t,[2.6,3.4])}));
  bust7(c,175,1040,13.6,c2person,P7L({open:.46*c1blink(t,1.7),dx:.7,look:.2,talk:c2talk(t,tl,2),nod:.5*c2bump(t,[2.8,3.9]),tilt:.02*Math.sin(t*6)}));
  bust7(c,915,1050,13.8,c2person,P7R({open:.46*c1blink(t,2.6),dx:-.8,look:-.22,talk:c2talk(t,tr,3),nod:.5*c2bump(t,[2.4,3.2]),tilt:.02*Math.sin(t*5+1)}));
  // стол: тёмный орех, отражение окна, край ближе к камере
  const TY=1350;c.save();c.beginPath();c.moveTo(-40,TY);c.lineTo(W+40,TY);c.lineTo(W+300,H+40);c.lineTo(-300,H+40);c.closePath();c.clip();
  c.drawImage(walnut10(),0,0,700,2200,-200,TY,W+400,1400);c.fillStyle=LG(c,0,TY,0,H,[[0,'rgba(230,236,245,.32)'],[.18,'rgba(230,236,245,.08)'],[1,'rgba(0,0,0,.5)']]);c.fillRect(0,TY,W,H-TY);
  c.globalCompositeOperation='screen';for(const x of [180,540,900]){c.fillStyle=LG(c,x-60,0,x+60,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,248,236,.18)'],[1,'rgba(255,255,255,0)']]);c.fillRect(x-60,TY,120,260);}c.restore();
  c.fillStyle='rgba(255,255,255,.22)';c.fillRect(0,TY,W,2.5);
  // солнечные лучи и пыль
  beam(c,120,-160,-.42,.42,1900,'#fff2dc',.6);beam(c,420,-200,-.36,.26,1800,'#fff2dc',.32);dust(c,t,120,-160,-.42,.42,1900,150,7,.9);
  // ближний план: стакан воды слева, не в фокусе
  c7soft(c,14,x=>{x.save();x.translate(-30,1390);x.fillStyle='rgba(200,220,240,.35)';RR(x,0,0,190,420,18);x.fill();x.strokeStyle='rgba(255,255,255,.7)';x.lineWidth=8;x.stroke();x.fillStyle='rgba(160,200,235,.35)';x.fillRect(10,130,170,280);x.restore();});
}
C7.wake=(c,t,u)=>{const op=c2k(t,[[0,0],[1.02,0],[1.18,.38],[1.3,.05],[1.42,.05],[1.86,1],[2.2,1]]),foc=c2k(t,[[1.0,30],[1.5,22],[2.0,2],[2.2,0]]);
  const b=K7.buf('wk');c7meetScene(b,t+.05,{bg:7});c.save();if(foc>.4)c.filter=`blur(${foc.toFixed(1)}px) brightness(${(1+.25*(foc/30)).toFixed(2)})`;c.drawImage(b.canvas,0,0);c.restore();
  c7lids(c,op,18);};
C7.meet=(c,t,u)=>{c7meetScene(c,t,{bg:5});};

/* ===================== 3. «уже чего-то от тебя хотят» — стол: три бумаги ползут к тебе, телефон звонит ===================== */
C7.want=(c,t,u)=>{const cam=cam3({...lookAt([lp(-6,6,u),-300,lp(-30,-10,u)],[0,0,175],1250,lp(-.03,.02,u)),cx:540,cy:900});
  c.fillStyle='#1c120c';c.fillRect(0,0,W,H);texPlane(c,cam,walnut10(),[-300,0,700],[600,0,0],[0,0,-820],8,12);c.fillStyle=LG(c,0,0,0,640,[[0,'rgba(10,6,3,1)'],[1,'rgba(10,6,3,0)']]);c.fillRect(0,0,W,640);
  // утреннее солнце полосами жалюзи
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<7;i++){const a=cam.P(-260,0,120+i*46),b=cam.P(260,0,90+i*46),a2=cam.P(-260,0,142+i*46),b2=cam.P(260,0,112+i*46);
    c.fillStyle=`rgba(255,244,226,${.075})`;PP(c,[a,b,b2,a2]);c.fill();}c.restore();
  // кофе со стимом
  {const p=cam.P(-124,0,262);c.save();c.translate(p[0],p[1]);const s=p[3]*.9;K7.contact(c,10*s,8*s,62*s,40*s,.55);c.fillStyle=LG(c,-54*s,0,54*s,0,[[0,'#f4f2ee'],[.6,'#e2ded6'],[1,'#b9b4ab']]);c.beginPath();c.ellipse(0,0,56*s,40*s,0,0,TAU);c.fill();
    c.fillStyle=LG(c,-36*s,0,36*s,0,[[0,'#fbfaf7'],[.55,'#ebe7df'],[1,'#c4beb4']]);c.beginPath();c.ellipse(0,-6*s,38*s,28*s,0,0,TAU);c.fill();c.fillStyle=RG(c,-6*s,-10*s,0,30*s,[[0,'#8a5a32'],[.6,'#5a3418'],[1,'#3a200c']]);c.beginPath();c.ellipse(0,-8*s,32*s,22*s,0,0,TAU);c.fill();
    c.fillStyle='rgba(255,240,220,.5)';c.beginPath();c.ellipse(-10*s,-14*s,10*s,4*s,-.3,0,TAU);c.fill();c.restore();K7.steam(c,t,p[0],p[1]-20,{n:10,rise:260,r1:90,a:.16,seed:3});}
  // три бумаги: каждая доезжает к тебе со своей стороны (толкают из-за края — рук не видно)
  const k=i=>eo(cl((t-3.38-i*.16)/.85));
  const D=[{key:'a',title:'КРЕДИТНЫЙ ДОГОВОР',tab:['ПОДПИСЬ','#ffd84a'],x0:-330,z0:330,x1:-92,z1:150,a0:.5,a1:.16,stamp:null},{key:'b',title:'ОТЧЁТ ЗА КВАРТАЛ',tab:['СРОЧНО','#ff5a4a'],x0:340,z0:350,x1:96,z1:160,a0:-.55,a1:-.2,stamp:'СРОЧНО'},
    {key:'c',title:'СЛУЖЕБНАЯ ЗАПИСКА',tab:['СОГЛАСОВАТЬ','#7cc4ff'],x0:10,z0:470,x1:6,z1:236,a0:.08,a1:-.02,stamp:null}];
  for(let i=D.length-1;i>=0;i--){const d=D[i],e=k(i),cx=lp(d.x0,d.x1,e),cz=lp(d.z0,d.z1,e),a=lp(d.a0,d.a1,e),w=110,h=155,ca=Math.cos(a),sa=Math.sin(a);
    const O=[cx-w/2*ca+h/2*sa,-.2,cz-w/2*sa-h/2*ca+h],U=[w*ca,0,w*sa],V=[-h*sa,0,-h*ca];
    // мягкая тень
    {const q=[[O[0],O[2]],[O[0]+U[0],O[2]+U[2]],[O[0]+U[0]+V[0],O[2]+U[2]+V[2]],[O[0]+V[0],O[2]+V[2]]].map(([x,z])=>cam.P(x+6,0,z-7));c.save();c.filter='blur(10px)';c.fillStyle='rgba(15,6,0,.55)';PP(c,q);c.fill();c.restore();}
    texPlane(c,cam,K7.doc(d.key,d.title,{stamp:d.stamp,sig:i===0?'Кредитный инспектор:':'Подпись:'}),O,U,V,4,5);
    // язычок-закладка торчит справа
    const T0=[O[0]+U[0]*.98+V[0]*.16,-.25,O[2]+U[2]*.98+V[2]*.16];texPlane(c,cam,K7.tab(d.key,d.tab[0],d.tab[1]),T0,[ca*34,0,sa*34],[-sa*9,0,-ca*9],2,1);}
  // телефон: экран вспыхивает, вибрирует
  const buzz=Math.max(0,Math.sin((t-3.6)*14))*(t>3.6&&t<4.6?1:0),face=K7.phoneFace('want',(x,sx,sy,sw,sh)=>{K7.lockBg(x,sx,sy,sw,sh,'#122a4a','#060a14');K7.status(x,sx,sy,sw,'#fff','09:15');
    tx(x,'09:15',sx+sw/2,sy+sh*.2,{f:'M',w:200,s:sw*.25,c:'#fff'});const n=t<3.75?1:t<4.15?2:3;
    const L=[{a:'Шеф',b:'Зайди ко мне. Срочно.',ic:'#2bb34a'},{a:'Миша',b:'Брат, надо поговорить',ic:'#2bb34a'},{a:'Вадим',b:'Ну что, ты в деле?',ic:'#2bb34a'}];
    for(let i=0;i<n;i++)K7.notif(x,sx,sy+sh*(.34+i*.155),sw,L[i]);});
  const pp=cam.P(112,0,306);K7.screenGlow(c,pp[0],pp[1],300,'#6a9cff',.28+.2*buzz);
  K7.phone3(c,cam,{x:112+3*buzz*Math.sin(t*90),z:306,w:62,a:-.32,face,sheenK:.35});
  dof(c,{px:16,top:.85,m0:.25,m1:.78,bot:.65});};

/* ===================== 4. «Шеф хочет твою подпись» — кабинет вечером, зелёная лампа ===================== */
C7.boss=(c,t,u)=>{
  c7soft(c,6,x=>{c1city(x,1000,false,11);x.save();x.globalCompositeOperation='screen';x.drawImage(bokeh('bossb',W,1100,40,['#ffb35a','#ff8a4a','#ffd9a0'],16,70,3,3),0,0);x.restore();});
  c.fillStyle='rgba(20,12,8,.9)';for(const x of [0,540,1080])c.fillRect(x-22,0,44,1300);c.fillRect(0,0,W,40);
  // кожаное кресло за спиной
  c.save();c.translate(540,760);c.fillStyle=LG(c,-330,0,330,0,[[0,'#140c08'],[.4,'#2a1a10'],[.6,'#331f13'],[1,'#120a06']]);RR(c,-330,-420,660,980,160);c.fill();
  c.fillStyle='rgba(0,0,0,.35)';for(let j=0;j<4;j++)for(let i=-2;i<=2;i++){c.beginPath();c.arc(i*120+(j%2)*60,-300+j*120,9,0,TAU);c.fill();}
  c.strokeStyle='rgba(255,190,140,.12)';c.lineWidth=6;RR(c,-330,-420,660,980,160);c.stroke();c.restore();
  const tB=[[4.95,5.6]],nod=.5*c2bump(t,[5.35]);
  bust7(c,540,900,13.5,c2person,P7BOSS(t,{open:.4*c1blink(t,1.1),dx:-.2,look:-.03,talk:c2talk(t,tB,4),nod,tilt:.015*Math.sin(t*5)}));
  // стол
  const TY=1300;c.save();c.beginPath();c.rect(0,TY,W,H-TY);c.clip();c.drawImage(walnut10(),0,0,700,2200,-100,TY,W+200,1600);c.fillStyle=LG(c,0,TY,0,H,[[0,'rgba(255,190,130,.2)'],[1,'rgba(0,0,0,.6)']]);c.fillRect(0,TY,W,H-TY);c.restore();
  c.fillStyle='rgba(255,210,170,.25)';c.fillRect(0,TY,W,2.5);
  // лампа банкира: латунь, зелёное стекло, тёплый свет
  {const lx=150,ly=1120;c.fillStyle=LG(c,lx-8,0,lx+8,0,[[0,'#6b5222'],[.5,'#e6c46a'],[1,'#6b5222']]);c.fillRect(lx-7,ly,14,TY-ly+4);c.fillStyle=LG(c,0,TY-8,0,TY+18,[[0,'#d8b45a'],[1,'#5a4418']]);c.beginPath();c.ellipse(lx,TY+6,70,18,0,0,TAU);c.fill();
    c.save();c.translate(lx,ly);c.fillStyle=LG(c,-150,0,150,0,[[0,'#0d3a24'],[.4,'#2f8a56'],[.55,'#5fd08a'],[1,'#0b2a1a']]);c.beginPath();c.moveTo(-150,40);c.quadraticCurveTo(-140,-50,0,-60);c.quadraticCurveTo(140,-50,150,40);c.closePath();c.fill();
    c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(-50,-30,40,10,-.2,0,TAU);c.fill();c.fillStyle='rgba(255,236,190,.95)';c.beginPath();c.ellipse(0,42,146,14,0,0,TAU);c.fill();c.restore();
    beam(c,lx,ly+40,0,1.1,700,'#ffd9a0',.55);pool(c,lx+60,TY+70,420,90,'#ffcf8a',.5);glowDot(c,lx,ly+44,260,'#ffd9a0',.35);}
  // флажок на столе (как в фильме) и тёплый свет на лице шефа
  {const fx=930,fy=TY-4;c.strokeStyle='#c9b27a';c.lineWidth=4;c.beginPath();c.moveTo(fx,fy);c.lineTo(fx,fy-150);c.stroke();const wv=Math.sin(t*2)*3;['#f4f4f4','#2a59b8','#d52b1e'].forEach((col,i)=>{c.fillStyle=col;c.beginPath();c.moveTo(fx,fy-150+i*20);c.quadraticCurveTo(fx+45,fy-150+i*20+wv,fx+90,fy-150+i*20);c.lineTo(fx+90,fy-130+i*20);c.quadraticCurveTo(fx+45,fy-130+i*20+wv,fx,fy-130+i*20);c.fill();});
    c.fillStyle='#2a1d12';c.beginPath();c.ellipse(fx,fy,22,7,0,0,TAU);c.fill();}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,300,800,0,700,[[0,'rgba(255,180,110,.22)'],[1,'rgba(255,180,110,0)']]);c.fillRect(0,0,W,H);c.restore();
  dust(c,t,150,1160,0,1.1,700,70,11,.6);
  // договор с ручкой у края стола — не в фокусе
  c7soft(c,10,x=>{x.save();x.translate(660,1560);x.rotate(-.1);x.fillStyle='#f2ede2';x.fillRect(-200,-90,400,560);x.fillStyle='#16181d';x.fillRect(-160,-40,240,10);for(let i=0;i<8;i++)x.fillRect(-160,0+i*28,300,5);x.restore();
    x.save();x.translate(880,1600);x.rotate(-.7);x.fillStyle='#14161a';RR(x,-12,-200,24,400,12);x.fill();x.fillStyle='#d8b45a';x.fillRect(-12,-120,24,14);x.restore();});};

/* ===================== 5. «последний кредит перед пенсией» — календарь банка: 30-е обведено, стикер ===================== */
C7.pension=(c,t,u)=>{c.fillStyle='#120a06';c.fillRect(0,0,W,H);
  c7soft(c,10,x=>{x.fillStyle=LG(x,0,0,0,H,[[0,'#1a1220'],[.6,'#2a1a14'],[1,'#120a06']]);x.fillRect(0,0,W,H);x.drawImage(bokeh('penb',W,900,34,['#ffb35a','#ff9a5a','#ffe0a8','#6a8cff'],18,80,9,0),0,0);});
  const cam=cam3({...lookAt([lp(-30,-8,u),-118,lp(-140,-118,u)],[0,-62,140],1500,lp(-.04,-.02,u)),cx:540,cy:860});
  // стол
  texPlane(c,cam,walnut10(),[-400,0,600],[800,0,0],[0,0,-700],8,10);
  // подставка календаря (наклон назад 18°): стенка-треугольник сзади
  const H0=160,ang=.32,Wc=124,base=110,top=[0,-H0*Math.cos(ang),base+H0*Math.sin(ang)];
  {const q=[cam.P(-Wc/2,0,base+70),cam.P(Wc/2,0,base+70),cam.P(Wc/2,top[1]+4,top[2]+6),cam.P(-Wc/2,top[1]+4,top[2]+6)];c.fillStyle='#1d1612';PP(c,q);c.fill();}
  // тень календаря на столе
  {const q=[cam.P(-Wc/2+8,0,base-4),cam.P(Wc/2+8,0,base-4),cam.P(Wc/2+40,0,base+90),cam.P(-Wc/2+40,0,base+90)];c.save();c.filter='blur(16px)';c.fillStyle='rgba(10,4,0,.55)';PP(c,q);c.fill();c.restore();}
  const kc=c7e(t,6.72,.36),kh=c7e(t,6.95,.26),kn=cl((t-5.98)/.3);
  const O=[-Wc/2,top[1],top[2]],U=[Wc,0,0],V=[0,-top[1],base-top[2]];texPlane(c,cam,K7.calPage(kc,kh,kn),O,U,V,6,8);
  // пружина: металлические кольца по верхнему краю
  for(let i=0;i<18;i++){const x=-Wc/2+5+i*(Wc-10)/17,a=cam.P(x,top[1]-1.5,top[2]+1),b=cam.P(x,top[1]+3,top[2]-1.2),r=a[3]*2.2;c.strokeStyle=LG(c,a[0]-r,0,a[0]+r,0,[[0,'#5a5e66'],[.45,'#f2f4f8'],[1,'#4a4e56']]);c.lineWidth=Math.max(2,a[3]*.9);c.beginPath();c.ellipse((a[0]+b[0])/2,(a[1]+b[1])/2,r,Math.abs(b[1]-a[1])*.75+r*.3,0,Math.PI*.95,Math.PI*2.05);c.stroke();}
  // свет лампы слева сверху, пыль
  beam(c,-60,-180,-.52,.8,2300,'#ffd59a',.62);pool(c,500,880,700,560,'#ffcf8a',.26);dust(c,t,-60,-180,-.52,.8,2300,120,21,.7);
  // красный маркер лежит рядом
  {const m=cam.P(60,0,base-30),s=m[3];c.save();c.translate(m[0],m[1]);c.rotate(-.35);K7.contact(c,6*s,6*s,34*s,6*s,.6);c.fillStyle=LG(c,0,-5*s,0,5*s,[[0,'#ff6a5a'],[.5,'#c4161c'],[1,'#6a0a0e']]);RR(c,-30*s,-4.5*s,52*s,9*s,4*s);c.fill();
    c.fillStyle=LG(c,0,-5*s,0,5*s,[[0,'#f2f2f2'],[1,'#9a9a9a']]);RR(c,20*s,-4*s,12*s,8*s,2*s);c.fill();c.restore();}
  dof(c,{px:12,top:.6,m0:.3,m1:.75,bot:.6});};

/* ===================== 6. «посёлок «Рай миллионеров»» — макет под софитом, камера плывёт над ним ===================== */
C7.paradise=(c,t,u)=>{c.fillStyle='#0b0a0d';c.fillRect(0,0,W,H);
  c7soft(c,8,x=>{x.fillStyle=LG(x,0,0,0,H,[[0,'#16121a'],[.5,'#1a1410'],[1,'#0a0806']]);x.fillRect(0,0,W,H);x.drawImage(bokeh('parb',W,700,30,['#ffb35a','#ffd9a0','#7a9cff'],18,70,13,0),0,0);});
  const cam=cam3({...lookAt([lp(-16,10,u),lp(-30,-26,u),lp(-46,-38,u)],[lp(-4,4,u),-7,lp(30,36,u)],1300,lp(.04,-.02,u)),cx:540,cy:860});
  // стол под макетом
  texPlane(c,cam,walnut10(),[-200,3,240],[400,0,0],[0,0,-330],8,10);
  K7.maquette(c,cam,t,{Y:0,gate:6});
  // софит: тёплое пятно на макете, края в тени
  {const m=cam.P(0,0,50);c.save();reset(c);c.globalCompositeOperation='multiply';c.fillStyle=RG(c,m[0],m[1],140,900,[[0,'rgb(255,250,240)'],[.6,'rgb(170,150,130)'],[1,'rgb(40,34,30)']]);c.fillRect(0,0,W,H);c.restore();}
  beam(c,180,-200,-.28,.7,2000,'#ffe2b0',.45);dust(c,t,180,-200,-.28,.7,2000,90,31,.6);
  dof(c,{px:16,top:.95,m0:.32,m1:.7,bot:.85});};

/* ===================== 7. «Ты подписываешь не глядя» — договор v10 (принят): ручка ставит подпись сама; на «не глядя» глаза закрываются ===================== */
C7.sign=(c,t,u)=>{const sig=cl((t-8.75)/1.35);c1nofin(()=>V10.doc(c,t,{sig,E:[lp(6,2,u),lp(-113,-108,u),lp(30,38,u)],T:[1,-74,58]}));
  // «не глядя»: веки опускаются, ручка дописывает
  const op=c2k(t,[[9.74,1],[10.0,.55],[10.12,.62],[10.4,0]]);c7lids(c,op,16);};

/* ===================== 8. «Друг Миша хочет твои деньги» — вип: серебристая капсула, круглая лампа ===================== */
function c7vipBg(c,t,LP,o={}){c7soft(c,o.bl??4,x=>{const fake={P:(X,Y,Z)=>[0,Y===-106?1220:1420,0,1]};capsuleN(x,fake,LP);
    x.save();x.globalCompositeOperation='screen';x.drawImage(bokeh('vipb',W,H,26,['#b9a4ff','#ff5ab0','#cfe4ff'],20,80,17,0),0,0);x.restore();});
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,-120,1100,0,980,[[0,`rgba(255,60,170,${.12+.12*bp})`],[1,'rgba(255,60,170,0)']]);c.fillRect(0,0,W,H);c.restore();}
C7.misha=(c,t,u)=>{const LP=[700,420];c7vipBg(c,t,LP);
  const tM=[[10.62,11.3],[11.45,11.95]];
  bust7(c,500,940,14,c2misha,{ty:72,F:FD7.vipM,dx:c2k(t,[[10.4,.9],[10.7,.2]]),look:.12,talk:c2talk(t,tM,5),nod:.55*c2bump(t,[11.1,11.8]),tilt:.05+.025*Math.sin(t*8)*c2on(t,tM),open:.38*c1blink(t,.7)});
  beam(c,LP[0],LP[1],.3,.5,1600,'#cfe0ff',.32);beam(c,980,-100,.55,.22,1800,'#c08aff',.22);dust(c,t,LP[0],LP[1],.3,.5,1600,90,41,.7);
  c7soft(c,16,x=>{x.save();x.translate(840,1560);x.fillStyle='rgba(255,190,110,.55)';RR(x,0,0,220,300,20);x.fill();x.strokeStyle='rgba(255,240,220,.8)';x.lineWidth=10;x.stroke();x.restore();});
  const op=c2k(t,[[10.4,0],[10.66,1]]);c7lids(c,op,16);};

/* ===================== 9. «до открытия его клуба месяц» — неон зажигается на голом бетоне, табло 31 → 30 ===================== */
C7.opening=(c,t,u)=>{c.fillStyle='#0a080b';c.fillRect(0,0,W,H);c.drawImage(K7.concrete(),0,0,W,1500);
  c.fillStyle=LG(c,0,0,0,1500,[[0,'rgba(10,6,12,.6)'],[.5,'rgba(10,6,12,.2)'],[1,'rgba(10,6,12,.85)']]);c.fillRect(0,0,W,1500);
  // включение: трубки вспыхивают по очереди и дрожат
  const on=(i)=>{const t0=12.26+i*.09;if(t<t0)return 0;const d=t-t0;if(d<.22)return H1(Math.floor(t*40)+i*7)>.45?1:.15;return .92+.08*Math.sin(t*37+i)*Math.sin(t*13);};
  const nm=on(0),cb=on(3),glowA=Math.max(nm,cb);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,560,0,900,[[0,`rgba(255,60,170,${.38*nm})`],[.5,`rgba(255,60,170,${.1*nm})`],[1,'rgba(255,60,170,0)']]);c.fillRect(0,0,W,1500);c.restore();
  // крепёж и провода
  c.strokeStyle='rgba(20,16,20,.9)';c.lineWidth=5;c.beginPath();c.moveTo(860,180);c.bezierCurveTo(900,260,880,330,820,360);c.stroke();c.fillStyle='#1a171c';RR(c,820,120,90,70,8);c.fill();c.strokeStyle='rgba(255,255,255,.1)';c.lineWidth=2;c.stroke();
  K7.neonText(c,'Misha',540,500,{font:'700 300px Cav',col:'#ff3fa8',lw:15,on:nm});
  K7.neonText(c,'CLUB',560,720,{font:'300 120px Osw',col:'#7fdcff',lw:7,on:cb,ls:46});
  // полиэтилен слева: подсвечен неоном
  c.save();c.globalAlpha=.55;for(let i=0;i<9;i++){const x=-40+i*26+8*Math.sin(t*.8+i);c.fillStyle=i%2?`rgba(255,180,220,${.05+.12*glowA})`:`rgba(255,255,255,${.03+.05*glowA})`;c.fillRect(x,-20,26,1560);}c.restore();
  // табло: «ДО ОТКРЫТИЯ · 30 ДНЕЙ»
  const fx=270,fy=900,fw=150,fh=210,k=cl((t-13.25)/.32);
  c.save();c.fillStyle='#08090c';RR(c,fx-40,fy-90,620,380,22);c.fill();c.strokeStyle='rgba(255,255,255,.08)';c.lineWidth=3;c.stroke();c.restore();
  tx(c,'ДО ОТКРЫТИЯ',fx+270,fy-36,{f:'J',w:600,s:30,c:'rgba(240,230,210,.85)',ls:10});
  K7.flap(c,fx,fy,fw,fh,3,3,0);K7.flap(c,fx+fw+14,fy,fw,fh,1,0,k);tx(c,'ДНЕЙ',fx+fw*2+44+90,fy+fh*.66,{f:'O',w:700,s:72,c:'#f4efe2',al:'left'});
  // мокрый пол: отражение неона
  c.fillStyle=LG(c,0,1500,0,H,[[0,'#120c12'],[1,'#050306']]);c.fillRect(0,1500,W,H-1500);
  c.save();c.globalAlpha=.32*glowA;c.filter='blur(10px)';c.translate(0,3000);c.scale(1,-1);K7.neonText(c,'Misha',540,500,{font:'700 300px Cav',col:'#ff3fa8',lw:15,on:nm});c.restore();
  c.fillStyle='rgba(255,255,255,.06)';c.fillRect(0,1500,W,3);
  // рабочий прожектор справа
  beam(c,1180,-120,.42,.32,2000,'#e8eeff',.38);dust(c,t,1180,-120,.42,.32,2000,110,51,.8);};

/* ===================== 10. «а в кассе» — ящик выезжает к тебе: пусто ===================== */
C7.till=(c,t,u)=>{c.fillStyle='#07080b';c.fillRect(0,0,W,H);const sw=Math.sin((t-14)*2.2);
  const cam=cam3({...lookAt([lp(-4,4,u),-80,-44],[0,-2,30],1500,lp(-.02,.02,u)),cx:540,cy:900});
  // стойка: тёмная столешница сверху, ящик выезжает из-под неё
  const sl=eo(cl((t-14.02)/.38));K7.till(c,cam,t,{slide:sl});
  {const q=[cam.P(-120,-14,72),cam.P(120,-14,72),cam.P(120,-14,300),cam.P(-120,-14,300)];c.fillStyle=LG(c,0,q[2][1],0,q[0][1],[[0,'#050608'],[1,'#17191e']]);PP(c,q);c.fill();
    const e=[cam.P(-120,-14,72),cam.P(120,-14,72),cam.P(120,-4,72),cam.P(-120,-4,72)];c.fillStyle=LG(c,0,e[0][1],0,e[2][1],[[0,'#2a2d34'],[1,'#0d0e11']]);PP(c,e);c.fill();c.fillStyle='rgba(255,255,255,.18)';c.fillRect(0,e[0][1]-1,W,2);}
  // качается лампа: свет пятном ходит по ящику
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540+sw*190,900,0,700,[[0,'rgba(255,214,176,.5)'],[.5,'rgba(255,170,120,.14)'],[1,'rgba(255,150,100,0)']]);c.fillRect(0,0,W,H);c.restore();
  beam(c,540+sw*190,-260,-sw*.1,.55,1500,'#ffd2a8',.4);dust(c,t,540+sw*190,-260,-sw*.1,.55,1500,90,61,.6);
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,540,900,260,1250,[[0,'rgb(255,250,245)'],[1,'rgb(80,30,26)']]);c.fillRect(0,0,W,H);c.restore();
  dof(c,{px:12,top:.7,m0:.28,m1:.8,bot:.5});};

/* ===================== 11. «дыра в шестьсот тысяч долларов» — счётчик и пустые ячейки гаснут красным ===================== */
C7.hole=(c,t,u)=>{c.fillStyle='#0a0405';c.fillRect(0,0,W,H);
  const k=eo(cl((t-15.3)/1.0)),val=Math.round(lp(1000,600000,k)/1000)*1000;
  // стена ячеек (60 пачек по 10 000 $): от центра гаснут
  const cols=6,rows=10,cw=150,ch=96,x0=540-cols*cw/2,y0=300;for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const n=j*cols+i,d=Math.hypot(i-2.5,(j-4.5)*.7)/6,gone=k>d*.95;
    const x=x0+i*cw,y=y0+j*ch;c.fillStyle='#120708';c.fillRect(x+6,y+6,cw-12,ch-12);c.fillStyle=LG(c,0,y+6,0,y+ch-6,[[0,'rgba(0,0,0,.7)'],[.25,'rgba(0,0,0,0)']]);c.fillRect(x+6,y+6,cw-12,ch-12);
    if(!gone){c.fillStyle=LG(c,x,0,x+cw,0,[[0,'#4a6a44'],[.5,'#7da070'],[1,'#3e5a3a']]);c.fillRect(x+16,y+30,cw-32,ch-44);c.fillStyle='#c9c09a';c.fillRect(x+cw/2-14,y+30,28,ch-44);}
    else{const g=cl((k-d*.95)*6);c.fillStyle=`rgba(255,40,30,${.16*g})`;c.fillRect(x+6,y+6,cw-12,ch-12);}
    c.strokeStyle='rgba(255,90,70,.12)';c.lineWidth=2;c.strokeRect(x+6,y+6,cw-12,ch-12);}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,760,0,900,[[0,`rgba(255,40,30,${.18+.3*k})`],[1,'rgba(255,40,30,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.fillStyle='rgba(8,2,3,.55)';c.fillRect(0,520,W,420);
  const pop=1+.12*Math.exp(-Math.max(0,t-16.3)*9)*(t>16.3?1:0);
  K7.bigNum(c,'−'+fmt(val)+' $',540,700,{s:150,depth:14,glow:'rgba(255,50,30,.55)',gb:50,sc:pop,shine:cl((t-16.3)/.5)});
  tx(c,'В КАССЕ КЛУБА',540,840,{f:'J',w:600,s:32,c:'rgba(255,205,195,.85)',ls:12});};

/* ===================== 12. «Лучший друг Вадим» — вип, янтарный свет, смотрит на тебя и улыбается ===================== */
C7.vadim=(c,t,u)=>{const LP=[360,430];c7vipBg(c,t,LP,{bl:5});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,900,700,0,900,[[0,'rgba(255,170,80,.25)'],[1,'rgba(255,170,80,0)']]);c.fillRect(0,0,W,H);c.restore();
  const tV=[[17.4,17.95]];
  bust7(c,570,950,14,vadim7,{ty:72,F:FD7.vipV,dx:c2k(t,[[16.8,-1.2],[17.15,-.15]]),look:c2k(t,[[16.8,-.38],[17.15,-.05]]),talk:c2talk(t,tV,6),smile:t>17.85?1:0,nod:.55*c2bump(t,[17.6,18.0]),tilt:-.06+.02*Math.sin(t*7)*c2on(t,tV),open:.5*c1blink(t,1.3)});
  beam(c,LP[0],LP[1],-.25,.5,1600,'#ffe2b8',.3);dust(c,t,LP[0],LP[1],-.25,.5,1600,80,71,.7);
  c7soft(c,16,x=>K7.tumbler(x,{x:180,yb:1840,R:150,h:330,lvl:.45,t}));};

/* ===================== 13. «хочет того же, что и ты» — два одинаковых стакана съезжаются и чокаются ===================== */
C7.same=(c,t,u)=>{c.fillStyle='#0c070c';c.fillRect(0,0,W,H);
  c7soft(c,6,x=>{x.fillStyle=LG(x,0,0,0,1100,[[0,'#1a0d18'],[1,'#120a10']]);x.fillRect(0,0,W,1100);x.drawImage(bokeh('sameb',W,1100,34,['#ff4fa8','#ffb35a','#9a7bff','#ffffff'],24,110,23,0),0,0);});
  const YB=1240;c.fillStyle=LG(c,0,1060,0,H,[[0,'#24182a'],[.2,'#140c16'],[1,'#050306']]);c.fillRect(0,1060,W,H-1060);
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.25;c.filter='blur(8px)';c.translate(0,2140);c.scale(1,-1);c.drawImage(bokeh('sameb',W,1100,34,['#ff4fa8','#ffb35a','#9a7bff','#ffffff'],24,110,23,0),0,0);c.restore();
  const k=eio(cl((t-18.2)/.5)),hit=18.72,x1=lp(110,375,k),x2=lp(970,705,k),bump=t>hit?Math.exp(-(t-hit)*14)*Math.sin((t-hit)*60)*6:0;
  const g=(cc)=>{K7.tumbler(cc,{x:x1-bump,yb:YB,R:150,h:330,lvl:.44,t,light:-1});K7.tumbler(cc,{x:x2+bump,yb:YB,R:150,h:330,lvl:.44,t:t+.7,light:1});};
  K7.reflect(c,YB,g,.2,300);g(c);
  if(t>hit){const d=t-hit;glowDot(c,540,YB-300,320,'#fff0d0',1.1*Math.exp(-d*5));for(let i=0;i<14;i++){const a=-Math.PI/2+(H1(i)-.5)*1.8,sp=300+300*H1(i*3),px=540+Math.cos(a)*sp*d,py=YB-310+Math.sin(a)*sp*d+600*d*d;
      c.fillStyle=`rgba(255,${190+40*H1(i*5)|0},120,${Math.max(0,.9-d*1.4)})`;c.beginPath();c.arc(px,py,4+3*H1(i*7),0,TAU);c.fill();}}
  beam(c,540,-200,0,.5,1500,'#ffd9b0',.3);};

/* ===================== 14. «и вы вкладываете по триста тысяч» — телефон: два перевода, «2 × 300 000 $» ===================== */
C7.invest=(c,t,u)=>{c.fillStyle='#070a10';c.fillRect(0,0,W,H);const cam=cam3({...lookAt([lp(-5,5,u),-150,lp(-8,6,u)],[0,0,98],1300,lp(.03,-.02,u)),cx:540,cy:930});
  texPlane(c,cam,clubTableTex(),[-500,0,700],[1000,0,0],[0,0,-900],6,6);
  // стаканы на фоне, не в фокусе
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.6;c.drawImage(bokeh('invb',W,700,18,['#ffb35a','#ff4fa8','#9fc8ff'],30,110,37,10),0,0);c.restore();
  const r1=cl((t-19.88)/.25),r2=cl((t-20.5)/.25);
  const face=K7.phoneFace('inv',(x,sx,sy,sw,sh)=>{const s=sw/640;x.fillStyle='#d7dde6';x.fillRect(sx,sy,sw,sh);x.fillStyle='#000';x.fillRect(sx,sy,sw,40*s);K7.status(x,sx,sy,sw,'#fff','00:04',.62);
    x.fillStyle=LG(x,0,sy+40*s,0,sy+128*s,[[0,'#3a5a8a'],[1,'#1f3a66']]);x.fillRect(sx,sy+40*s,sw,88*s);tx(x,'Мегаполис · Переводы',sx+sw/2,sy+96*s,{f:'M',w:800,s:30*s,c:'#fff'});
    tx(x,'Сегодня',sx+34*s,sy+190*s,{f:'M',w:700,s:24*s,c:'#5a6576',al:'left'});
    const row=(y,who,k)=>{if(k<=0)return;x.save();x.globalAlpha=cl(k*2);x.translate(0,(1-eo(k))*40*s);x.fillStyle='#fff';RR(x,sx+20*s,y,sw-40*s,150*s,16*s);x.fill();x.strokeStyle='rgba(0,0,0,.12)';x.lineWidth=2*s;x.stroke();
      x.fillStyle='#c0392b';x.beginPath();x.arc(sx+76*s,y+75*s,34*s,0,TAU);x.fill();tx(x,'M',sx+76*s,y+87*s,{f:'T',w:900,s:32*s,c:'#fff'});
      tx(x,who,sx+128*s,y+60*s,{f:'M',w:600,s:24*s,c:'#5a6576',al:'left'});tx(x,'Клуб Миши',sx+128*s,y+104*s,{f:'M',w:800,s:32*s,c:'#1b2230',al:'left'});
      tx(x,'−300 000 $',sx+sw-44*s,y+70*s,{f:'M',w:800,s:32*s,c:'#1b2230',al:'right'});x.fillStyle='#2bb34a';x.beginPath();x.arc(sx+sw-80*s,y+112*s,15*s,0,TAU);x.fill();
      x.strokeStyle='#fff';x.lineWidth=4*s;x.beginPath();x.moveTo(sx+sw-88*s,y+112*s);x.lineTo(sx+sw-82*s,y+118*s);x.lineTo(sx+sw-72*s,y+106*s);x.stroke();tx(x,'Выполнено',sx+sw-104*s,y+120*s,{f:'M',w:600,s:20*s,c:'#2b8a44',al:'right'});x.restore();};
    row(sy+214*s,'Ты →',r1);row(sy+384*s,'Вадим →',r2);});
  const pp=cam.P(0,0,96);K7.screenGlow(c,pp[0],pp[1],440,'#bcd6ff',.28+.12*(r1+r2));
  const bz=(a)=>t>a&&t<a+.3?Math.sin((t-a)*80)*2.5:0;K7.phone3(c,cam,{x:bz(19.88)+bz(20.5),z:96,w:70,a:.08,face,sheenK:.25+u*.3});
  dof(c,{px:14,top:.9,m0:.32,m1:.85,bot:.4});
  const kn=cl((t-20.9)/.35);if(kn>0){c.save();c.globalAlpha=cl(kn*3);K7.bigNum(c,'2 × 300 000 $',540,330,{s:118,depth:10,face:['#fff8e4','#ffd27a','#d89a30','#7a4a10'],side0:'#2a1a04',side1:'#6a4410',glow:'rgba(255,200,90,.45)',sc:lp(1.15,1,eo(kn))});c.restore();}};

/* ===================== 15. «Все чего-то хотят» — доска: шеф, Миша, Вадим, нити тянутся к тебе ===================== */
const C7PT={};
function c7portrait(k){if(C7PT[k])return C7PT[k];const cv=mkc(360,360),x=cv.getContext('2d');
  const bg={boss:['#3a2416','#120a06'],misha:['#2a3550','#0e1220'],vadim:['#3a2a20','#120c0a']}[k];x.fillStyle=LG(x,0,0,0,360,[[0,bg[0]],[1,bg[1]]]);x.fillRect(0,0,360,360);
  if(k==='boss')bust7(x,180,250,8.6,c2person,P7BOSS(0,{open:.4,talk:0}));if(k==='misha')bust7(x,180,250,8.8,c2misha,{F:FD7.vipM,dx:.2,look:.12,open:.38,talk:0,tilt:.05});
  if(k==='vadim')bust7(x,180,250,8.8,vadim7,{F:FD7.vipV,dx:-.1,look:-.05,open:.5,smile:1,talk:0});
  x.fillStyle=RG(x,180,170,40,260,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.45)']]);x.fillRect(0,0,360,360);C7PT[k]=cv;return cv;}
C7.all=(c,t,u)=>{c.drawImage(K7.cork(),0,0,W,H);c.fillStyle=RG(c,540,860,200,1300,[[0,'rgba(0,0,0,0)'],[1,'rgba(10,4,0,.7)']]);c.fillRect(0,0,W,H);
  const P=[[230,560,-.07,'boss','ШЕФ — подпись'],[805,520,.06,'misha','МИША — деньги'],[540,1010,-.03,'vadim','ВАДИМ — то же']];
  const kin=i=>eo(cl((t-21.62-i*.1)/.3));
  // карточка «ТЫ» внизу
  const yx=540,yy=1520;
  P.forEach(([x,y,a,k,cap],i)=>{const e=kin(i);K7.polaroid(c,x,y-(1-e)*60,300,a*(1-.3*(1-e)),c7portrait(k),cap);});
  {c.save();c.translate(yx,yy);c.rotate(.04);c.save();c.filter='blur(10px)';c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-150,-80,310,175);c.restore();c.drawImage(K7.paper('you',300,170,'#efe8d4'),-155,-90,310,175);
    c.fillStyle='rgba(200,40,40,.7)';c.fillRect(-155,-58,310,2.5);for(let i=0;i<3;i++){c.fillStyle='rgba(80,120,170,.3)';c.fillRect(-155,-20+i*32,310,1.5);}K7.hand(c,'ТЫ',0,40,{s:96,c:'#b3141c',al:'center'});c.restore();}
  const kt=i=>eo(cl((t-21.95-i*.12)/.35));
  P.forEach(([x,y],i)=>{K7.thread(c,x,y-190,yx+(i-1)*40,yy-80,kt(i),i===2?40:120);});
  P.forEach(([x,y])=>K7.pin(c,x,y-190,15));K7.pin(c,yx-40,yy-80,13);K7.pin(c,yx,yy-80,13);K7.pin(c,yx+40,yy-80,13);
  beam(c,540,-260,0,.9,1800,'#ffe0b0',.35);dust(c,t,540,-260,0,.9,1800,80,81,.5);};

/* ===================== 16. «и ты за всё платишь» — чёрная карта сама касается терминала: «ОПЛАЧЕНО» ===================== */
C7.pay=(c,t,u)=>{c.fillStyle='#0c0710';c.fillRect(0,0,W,H);
  c7soft(c,7,x=>{x.fillStyle=LG(x,0,0,0,H,[[0,'#1d1020'],[.55,'#2a1418'],[1,'#120a0c']]);x.fillRect(0,0,W,H);
    for(let r=0;r<4;r++)for(let i=0;i<9;i++){const bx=40+i*120+(r%2)*40,by=120+r*230;x.fillStyle=['#3a1a2a','#2a3a20','#3a2a12','#1a2a3a'][(i+r)%4];RR(x,bx,by,46,170,10);x.fill();x.fillStyle='rgba(255,200,220,.18)';x.fillRect(bx+8,by+10,6,150);}
    x.save();x.globalCompositeOperation='screen';x.drawImage(bokeh('payb',W,1100,30,['#ff4fb0','#ffb060','#ffffff'],18,80,29,0),0,0);x.restore();
    K7.neonText(x,'VELVET',540,170,{font:'700 120px Osw',col:'#ff2e8f',lw:7,on:1,ls:18});});
  // стойка
  c.fillStyle=LG(c,0,1220,0,H,[[0,'#2a1a1e'],[.04,'#120a0c'],[1,'#050304']]);c.fillRect(0,1220,W,H-1220);c.fillStyle='rgba(255,180,200,.25)';c.fillRect(0,1220,W,3);
  const ok=t>=24.05?cl((t-24.05)/.4):0;K7.terminal(c,500,930,1.18+.04*u,{ok});
  if(ok>0)glowDot(c,500,730,420,'#7dffb0',.7*Math.exp(-(t-24.05)*2.5));
  // карта: въезжает сверху справа, касается экрана, отскакивает
  const ka=eo(cl((t-23.1)/.85)),tap=Math.exp(-Math.max(0,t-24.02)*10)*(t>24.02?1:0),back=cl((t-24.08)/.26);
  const cx=lp(1250,640,ka)+lp(0,330,eo(back)),cy=lp(-80,560,ka)-lp(0,330,eo(back))+16*tap,ang=lp(-.7,-.32,ka)-.25*eo(back);
  if(t>24.02){const d=t-24.02;c.save();c.strokeStyle=`rgba(180,255,210,${Math.max(0,.8-d*1.6)})`;c.lineWidth=5;for(let i=0;i<3;i++){c.beginPath();c.arc(500,640,60+i*44+d*260,Math.PI*1.1,Math.PI*1.9);c.stroke();}c.restore();}
  K7.card(c,cx,cy,520,ang,{sheen:lp(.1,.9,ka)});
  beam(c,300,-200,.25,.3,1600,'#ff4fa8',.25);beam(c,820,-200,-.25,.3,1600,'#7f5bff',.22);};

/* ===================== 17. «не глядя» — 03:47, списания сыплются; глаза закрываются ===================== */
C7.blind=(c,t,u)=>{c.fillStyle='#05070c';c.fillRect(0,0,W,H);const cam=cam3({...lookAt([lp(4,-4,u),-158,lp(-10,4,u)],[0,0,84],1300,lp(-.03,.02,u)),cx:540,cy:930});
  // сиденье машины: кожа, огни Тверской бегут бликами
  texPlane(c,cam,K7.leather(),[-160,0,330],[320,0,0],[0,0,-420],6,8);
  for(let i=0;i<5;i++){const y=(i*420+((t-24.48)*900))%2400-300;c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,y-160,0,y+160,[[0,'rgba(255,180,90,0)'],[.5,`rgba(255,${150+40*(i%2)},90,.12)`],[1,'rgba(255,180,90,0)']]);c.fillRect(0,y-160,W,320);c.restore();}
  const N=[['VELVET','−84 000 ₽'],['Бутик на Петровке','−212 000 ₽'],['Такси','−2 900 ₽'],['Клуб Миши','−300 000 $'],['Ресторан','−31 800 ₽'],['VELVET','−46 500 ₽']];
  const n=Math.min(N.length,Math.floor((t-24.5)/.13)+1);
  const face=K7.phoneFace('bl',(x,sx,sy,sw,sh)=>{K7.lockBg(x,sx,sy,sw,sh,'#14203a','#05070d');K7.status(x,sx,sy,sw,'#fff','03:47',.09);tx(x,'03:47',sx+sw/2,sy+sh*.17,{f:'M',w:200,s:sw*.24,c:'#fff'});
    tx(x,'суббота, 14 апреля',sx+sw/2,sy+sh*.225,{f:'M',w:600,s:sw*.045,c:'rgba(255,255,255,.75)'});
    for(let i=0;i<n;i++){const j=n-1-i,y=sy+sh*(.27+j*.118);K7.notif(x,sx,y,sw,{a:N[i][0],b:'Списание '+N[i][1],ic:'#c0392b',g:'М'});}});
  const pp=cam.P(0,0,80);K7.screenGlow(c,pp[0],pp[1],420,'#7aa8ff',.32);
  K7.phone3(c,cam,{x:0,z:80,w:74,a:-.06,face,sheenK:.3+u*.4});
  dof(c,{px:12,top:.9,m0:.3,m1:.85,bot:.6});
  const op=c2k(t,[[25.25,1],[25.5,.45],[25.6,.5],[25.88,0]]);c7lids(c,op,16);};

/* ---------- монтаж: кадр → переход → цвет → HUD, плашка главы, субтитры ---------- */
function c7shake(t){let x=0,y=0;for(const [te,a] of C7SHK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*10);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te);}return [x,y];}
let C7O=null;function c7buf(i){if(!C7O)C7O=[mkc(W,H),mkc(W,H)];const x=C7O[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function c7shot(c,i,t){const [a,b,name]=C7SH[i],u=cl((t-a)/(b-a)),h=c2hh(t,C7HH[name]??.5),sk=c7shake(t),bp=t>=0?Math.exp(-(t%C2BT)*14):0,z=(1+(C7Z[name]||0)*eio(u))*(1+.004*bp);
  const A=c7buf(i%2);c1nofin(()=>C7[name](A,t,u));
  c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);c.translate(540+h[0]+sk[0],960+h[1]+sk[1]);c.rotate((h[2]||0)*.5);c.scale(z,z);c.translate(-540,-960);c.drawImage(A.canvas,0,0);c.restore();}
let C7M=null;function c7mid(){if(!C7M)C7M=[mkc(W,H),mkc(W,H)];return C7M;}
function c7whip(c,i0,t,tc,vert){const d=.13,p=cl((t-(tc-d))/(2*d)),D=vert?H:W,s=D*eio(p),v=D*(eio(cl(p+.02))-eio(cl(p-.02)))/.04/(2*d);
  const [MA,MB]=c7mid(),A=MA.getContext('2d'),B=MB.getContext('2d');c7shot(A,i0,t);c7shot(B,i0+1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(300,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(MA,0,o);c.drawImage(MB,0,o+H);}else{c.drawImage(MA,o,0);c.drawImage(MB,o+W,0);}}c.globalAlpha=1;}
CLIP.draw=(c,t)=>{let i=0;while(i+1<C7SH.length&&t>=C7SH[i+1][0])i++;const [a,b,name,loc]=C7SH[i],nx=C7SH[i+1],tn=nx?nx[0]:1e9,Tn=C7TR[tn],Tc=C7TR[a];
  const wh=T=>T==='whip'||T==='whipv';
  if(wh(Tn)&&t>tn-.13)c7whip(c,i,t,tn,Tn==='whipv');else if(wh(Tc)&&t<a+.13)c7whip(c,i-1,t,a,Tc==='whipv');
  else if(Tc==='cut'&&t<a+.16){const [MA]=c7mid(),A=MA.getContext('2d');c7shot(A,i,t);const z=1+.06*Math.pow(1-(t-a)/.16,2);c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(MA,0,0);c.restore();}
  else c7shot(c,i,t);
  if(Tc==='flash'&&t<a+.2){c.fillStyle=`rgba(255,250,244,${.75*Math.pow(1-(t-a)/.2,2)})`;c.fillRect(0,0,W,H);}
  fin10(c,t,{...C7FIN[name],gr:.03});
  c1hud(c,t,loc);c1card(c,t);c1subs(c,t);
  if(t<.12){c.fillStyle=`rgba(255,255,255,${.75*(1-t/.12)})`;c.fillRect(0,0,W,H);}};
CLIP.init=async()=>{};
