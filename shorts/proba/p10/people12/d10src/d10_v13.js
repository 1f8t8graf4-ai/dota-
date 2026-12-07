// ---------------- v13: первые 40 с заново (06.12, Андрей на v12: «что это за позорище») ----------------
// v12 — пустая темнота с плавающими вещами. v13: места — из v11 (Андрей: «рисовка норм, нашли в кои-то веке»),
// люди — новые модели (Макс, шеф, Миша, Вадим, француз). Время и текст — те же, что у v12 (сценарий 10.2, VL).
// Код мест v11 подключается в stage.html (clip duh10 грузит full11a/b/c и их зависимости) и вызывается как есть.
window.G1NONAME=1;   // имя героя — только в конце ролика (Андрей: «MAX ANDREEV на карте — спойлер»)
const Y13={pov:1600,truck:1650,ear:1690,call:1700,items:1700,rewind:1660,meet:1720,notif:1720,tower:1650,zeros:1650,boss:1700,paradise:1680,sign:1720,
  tverskaya:1680,misha:1720,full:1680,hole:1640,vip:1720,transfer:1740,trio:1720,pay:1740,paint:1640,end:1640};
CHS.garrido=Object.assign({},CHS.vadim,{nm:'Гарридо',hs:.92,tieC:['#5b2a2f','#3b181c'],
  col:{suit:['#6a6155','#4c453c'],lapel:['#736a5e','#544c42'],pants:['#5e564b','#433d35'],shirt:['#efe9df','#cfc6b8'],skin:['#e2b48f','#c08f6c'],hair:['#4a4744','#2f2d2b'],brow:'#3a3836'}});
// ---- мусоровоз изнутри: мешки, стенка с рёбрами, щель света сверху, плита пресса ----
function bag2(c,x,y,w,h,col,ang,seed){const r=rng(seed);c.save();c.translate(x,y);c.rotate(ang);
  const P=[];for(let i=0;i<18;i++){const a=i/18*TAU,k=1+.09*Math.sin(a*3+seed)+.06*Math.sin(a*5+seed*2);P.push([Math.cos(a)*w/2*k,Math.sin(a)*h/2*k*(a>Math.PI?1.05:.92)]);}
  c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.ellipse(w*.06,h*.42,w*.5,h*.16,0,0,TAU);c.fill();
  c.fillStyle=col[0];c.beginPath();P.forEach((p,i)=>{const q=P[(i+1)%P.length],m=[(p[0]+q[0])/2,(p[1]+q[1])/2];i?c.quadraticCurveTo(p[0],p[1],m[0],m[1]):c.moveTo(m[0],m[1]);});c.closePath();c.fill();
  c.save();c.clip();c.fillStyle=col[1];c.beginPath();c.ellipse(w*.18,h*.22,w*.52,h*.44,.3,0,TAU);c.fill();   // тень по форме
  c.strokeStyle=col[1];c.lineWidth=Math.max(2,w*.018);for(let i=0;i<3;i++){const sx=(r()-.5)*w*.6;c.beginPath();c.moveTo(sx,-h*.45);c.quadraticCurveTo(sx+w*.08,-h*.1,sx-w*.04,h*.25);c.stroke();}   // складки
  c.fillStyle=col[2];c.beginPath();c.ellipse(-w*.2,-h*.2,w*.14,h*.07,-.5,0,TAU);c.fill();c.restore();   // блик
  c.fillStyle=col[0];c.beginPath();c.moveTo(-w*.06,-h*.46);c.lineTo(w*.06,-h*.46);c.lineTo(w*.1,-h*.62);c.lineTo(-w*.02,-h*.58);c.lineTo(-w*.11,-h*.64);c.closePath();c.fill();   // узел
  c.restore();}
const BAGC=[['#1c1f23','#111316','rgba(255,255,255,.10)'],['#22302a','#16201b','rgba(220,255,230,.10)'],['#2b323d','#1b2028','rgba(220,235,255,.12)'],['#b9bdc2','#8d9298','rgba(255,255,255,.35)'],['#3b2f24','#271f18','rgba(255,230,200,.12)']];
function pile(c,T,y0,y1,n,seed,s0,s1,light){const r=rng(seed);const L=[];for(let i=0;i<n;i++){const y=y0+(y1-y0)*(i/n)+r()*30,k=(y-y0)/(y1-y0),w=lerp(s0,s1,k)*(.8+r()*.4);
    L.push([r()*(W+200)-100,y,w,w*(.62+r()*.2),BAGC[Math.floor(r()*r()*BAGC.length)],(r()-.5)*.6,seed*7+i]);}
  L.sort((a,b)=>a[1]-b[1]);for(const b of L){c.save();if(light!=null){c.globalAlpha=1;}bag2(c,b[0],b[1],b[2],b[3],b[4],b[5],b[6]);c.restore();}}
function truckIn(c,T,o={}){const pr=o.press||0;c.save();reset(c);
  const P=pv(540,860);   // одна точка схода: стенки кузова уходят вглубь
  c.fillStyle=lg(c,0,0,0,H,[[0,'#262b31'],[.5,'#1d2126'],[1,'#121417']]);c.fillRect(0,0,W,H);
  const fw=[P(-500,-300,3.2),P(1580,-300,3.2),P(1580,1900,3.2),P(-500,1900,3.2)];   // дальняя стенка
  c.fillStyle='#2c3138';c.beginPath();fw.forEach((p,i)=>c[i?'lineTo':'moveTo'](p[0],p[1]));c.closePath();c.fill();
  for(let z=1;z<3.2;z+=.32){const a=P(-500,-300,z),b=P(-500,1900,z),a2=P(1580,-300,z),b2=P(1580,1900,z);   // рёбра по бокам — ритм вглубь
    c.strokeStyle=`rgba(10,12,15,${.9/z})`;c.lineWidth=34/z;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.moveTo(a2[0],a2[1]);c.lineTo(b2[0],b2[1]);c.stroke();
    c.strokeStyle=`rgba(255,200,140,${.10/z})`;c.lineWidth=6/z;c.beginPath();c.moveTo(a[0]+18/z,a[1]);c.lineTo(b[0]+18/z,b[1]);c.stroke();}
  for(let x=-500;x<=1580;x+=260){const a=P(x,-300,3.2),b=P(x,1900,3.2);c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=10;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
  // щель сверху: утренний свет полосой, лучи вниз, пыль
  const s0=P(-500,-300,1.6),s1=P(1580,-300,1.6);c.fillStyle='#ffe6bf';c.fillRect(0,s0[1]-6,W,16);
  c.globalCompositeOperation='screen';for(let i=0;i<5;i++){const x=120+i*210+Math.sin(T*.7+i)*20;const g=c.createLinearGradient(0,s0[1],0,H*.9);g.addColorStop(0,'rgba(255,214,160,.30)');g.addColorStop(1,'rgba(255,214,160,0)');c.fillStyle=g;
    c.beginPath();c.moveTo(x,s0[1]);c.lineTo(x+70,s0[1]);c.lineTo(x+250,H*.9);c.lineTo(x+60,H*.9);c.closePath();c.fill();}
  const bl=(T%1.15)<.55;const g2=c.createRadialGradient(W*.15,s0[1]+80,10,W*.15,s0[1]+80,700);g2.addColorStop(0,`rgba(255,140,40,${bl?.32:.08})`);g2.addColorStop(1,'rgba(255,140,40,0)');c.fillStyle=g2;c.fillRect(0,0,W,H);   // мигалка
  c.globalCompositeOperation='source-over';
  // плита пресса справа: матовая сталь, рёбра, жёлто-чёрная кромка, шток гидравлики
  const px=lerp(W*.9,W*.62,pr);c.fillStyle='#454a52';c.fillRect(px,-60,W,H+120);c.fillStyle='rgba(0,0,0,.35)';for(let y=40;y<H;y+=200)c.fillRect(px+60,y,W,22);
  c.fillStyle='rgba(255,255,255,.08)';c.fillRect(px+60,0,10,H);c.fillStyle='#2b2e33';c.fillRect(px+180,-60,90,H*.42);c.fillStyle='#9aa1aa';c.fillRect(px+205,-60,40,H*.42);
  c.save();c.beginPath();c.rect(px-8,-60,62,H+120);c.clip();c.fillStyle='#f0b232';c.fillRect(px-8,-60,62,H+120);c.fillStyle='#16171a';for(let y=-120;y<H+60;y+=96){c.beginPath();c.moveTo(px-8,y);c.lineTo(px+54,y+62);c.lineTo(px+54,y+110);c.lineTo(px-8,y+48);c.closePath();c.fill();}c.restore();
  c.fillStyle='rgba(0,0,0,.45)';c.fillRect(px-46,0,38,H);   // тень плиты на мусоре
  c.restore();return px;}
// Макс лежит на мешках: колено согнуто, рука на груди, голова на мешке
function lyingMax2(c,T,ax,ay,ang,S,o={}){const b=fbuf('ly2');const ch=CHS.max;
  drawTo(b,()=>{const P=pStand(ch,0,T,{look:o.look??-10,P:{an:{a1:34,e:80},af:{a1:-14,e:30},tl:3,ff:[.55,ch.AH+.6]}});const R=build(ch,P);
    CAM={S,ox:W/2,oy:H/2+R.Jw[2][1]*S,cx:0};setCam();drawPerson(R,{blink:o.blink||0});});
  c.save();reset(c);c.translate(ax,ay);c.rotate(ang);c.drawImage(b,-W/2,-H/2);c.restore();}
function vTruck13(u,T){const c=G2;const z=1+u*.03;c.save();reset(c);c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);c.translate(Math.sin(T*40)*2,0);
  truckIn(c,T,{press:.15+u*.12});c.restore();
  c.save();reset(c);c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);
  pile(c,T,1010,1300,26,3,120,240);lyingMax2(c,T,450,1215,Math.PI/2-.04,250);pile(c,T,1330,1560,12,8,260,380);c.restore();
  dust(c,T,80,'rgba(255,220,170,.8)',8,[0,0,W,1200]);blurDraw(c,x=>{pile(x,T,1720,1900,5,13,520,620);},16);}
function vPov13(u,T){const c=G2;vPov(u,T);
  blurDraw(c,x=>{pile(x,T,1450,1950,9,41,420,640);x.save();x.translate(-60,0);for(const [yy,sd] of [[900,3],[1200,7]]){bag2(x,-40,yy,420,300,BAGC[sd%5],.4,sd);bag2(x,W+40,yy+80,440,300,BAGC[(sd+2)%5],-.5,sd+1);}x.restore();},10);
  lids(c,u<.2?1:1-fe((u-.2)/1.1)*.92);}
// ---- крупно: телефон у уха, кисть тыльной стороной, пальцы обхватывают корпус ----
function earHand(g,q,s,ang,sk,cuff,sleeve){g.save();g.translate(q[0],q[1]);g.rotate(ang);const F=(x,y)=>[x*s,y*s];
  // телефон: верх у уха, низ к углу рта
  g.fillStyle='#8f969f';rr(g,-.085*s,-.25*s,.17*s,.47*s,.026*s);g.fill();g.fillStyle='#0b0c0e';rr(g,-.078*s,-.242*s,.156*s,.454*s,.022*s);g.fill();
  g.fillStyle='rgba(255,255,255,.10)';rr(g,-.07*s,-.23*s,.02*s,.43*s,.01*s);g.fill();
  const hk=lerpc(sk[0],sk[1],.38),hs=lerpc(sk[1],'#5a3a2c',.25);
  // тень от кисти на щеку и на телефон
  g.save();g.filter=`blur(${.03*s}px)`;g.fillStyle='rgba(40,20,10,.35)';g.beginPath();g.ellipse(...F(-.07,.08),.13*s,.2*s,.2,0,TAU);g.fill();g.restore();
  // тыльная сторона кисти: запястье снизу, костяшки поперёк, пальцы обхватывают корпус к лицу
  g.fillStyle=hk;g.beginPath();g.moveTo(...F(.0,.46));g.quadraticCurveTo(...F(.16,.44),...F(.17,.24));g.quadraticCurveTo(...F(.19,.06),...F(.13,-.08));
  g.lineTo(...F(.02,-.11));g.quadraticCurveTo(...F(-.04,.0),...F(-.03,.16));g.quadraticCurveTo(...F(-.04,.32),...F(.0,.46));g.closePath();g.fill();
  for(let k=0;k<4;k++){const y=-.09+k*.062,L=k==3?.11:.15;g.fillStyle=k%2?hk:lerpc(hk,sk[0],.35);g.beginPath();   // палец: от костяшки к краю корпуса, кончик загибается
    g.moveTo(...F(.07,y));g.lineTo(...F(.07-L,y+.004));g.quadraticCurveTo(...F(.07-L-.045,y+.03),...F(.07-L,y+.056));g.lineTo(...F(.07,y+.058));g.closePath();g.fill();
    g.fillStyle='rgba(60,30,20,.18)';g.fillRect(...F(.07-L,y+.052),L*s,.006*s);}
  g.fillStyle=hs;g.beginPath();g.moveTo(...F(.13,-.08));g.quadraticCurveTo(...F(.20,.08),...F(.17,.26));g.quadraticCurveTo(...F(.16,.42),...F(.08,.45));g.quadraticCurveTo(...F(.13,.25),...F(.10,-.06));g.closePath();g.fill();   // тень по форме у ребра
  g.fillStyle=cuff;g.beginPath();g.moveTo(...F(-.02,.42));g.lineTo(...F(.16,.40));g.lineTo(...F(.15,.50));g.lineTo(...F(-.04,.52));g.closePath();g.fill();
  g.fillStyle=sleeve[0];g.beginPath();g.moveTo(...F(-.05,.49));g.lineTo(...F(.17,.47));g.lineTo(...F(.02,1.3));g.lineTo(...F(-.34,1.24));g.closePath();g.fill();   // рукав вниз и вперёд, локоть за кадром
  g.fillStyle=sleeve[1];g.beginPath();g.moveTo(...F(.10,.48));g.lineTo(...F(.17,.47));g.lineTo(...F(.02,1.3));g.lineTo(...F(-.08,1.28));g.closePath();g.fill();
  g.restore();}
function lerpc(a,b,k){const h=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16));const A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('');}
function vEar13(u,T){const c=G2;blurDraw(c,x=>{x.save();x.setTransform(1,0,0,1,0,0);truckIn(x,T,{press:.3});pile(x,T,1100,1500,18,5,200,340);x.restore();},14);
  c.save();reset(c);c.fillStyle='rgba(6,8,12,.45)';c.fillRect(0,0,W,H);c.restore();
  const b=fbuf('ear');const ch=CHS.max;
  drawTo(b,()=>{const R=build(ch,pStand(ch,0,T,{look:-4}));const S=980,hy=R.JA[1]-.08,hx=R.JA[0]-.08;CAM={S,ox:W*.46-hx*S,oy:H*.42+hy*S,cx:hx};setCam();
    drawPerson(R,{blink:0});const e=gPt(R,[.30,.48]),q=pix(e);earHand(G2,[q[0]+.02*S,q[1]+.03*S],CAM.S,.36,D.C.skin,D.C.shirt[0],[D.C.suit[0],D.C.suit[1]]);});
  c.save();reset(c);const k=1+u*.03;c.translate(W/2,H/2);c.rotate(-.1+.008*Math.sin(T*30));c.scale(k,k);c.translate(-W/2,-H/2);c.drawImage(b,0,0);c.restore();
  c.save();reset(c);const g2=c.createRadialGradient(W*.42,H*.38,40,W*.42,H*.38,760);g2.addColorStop(0,'rgba(140,190,255,.16)');g2.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g2;c.fillRect(0,0,W,H);c.restore();
  blurDraw(c,x=>{pile(x,T,1780,1960,4,31,520,640);},18);}

// ---- сидит за столом (вид сбоку): руки на столешнице, стол — до середины кадра (xm — экранная граница его половины) ----
function seatR(ch,T,o={}){const hx=0,hy=2.42;const P0={hx,hy,tl:o.tl??6,hinge:.35,look:o.look??3,br:T*TAU/3.8+(o.ph||0),fn:[hx-1.72,ch.AH],ff:[hx-1.95,ch.AH+FAR.gy]};
  const R0=build(ch,Object.assign({},P0,{an:{},af:{}}));const Ye=DESK.top+.17;
  const TN=onDesk(ch,R0.SN,Ye-.02,4),TF=onDesk(ch,R0.SF,Ye+.1,6);
  const lift=o.drum?maxL(drum(T,1.2),drum(T,1.62)):0;
  return build(ch,Object.assign({},P0,{an:{w:1,k:1,T:TN,dir:182,lift},af:{w:1,k:1,T:TF,dir:184}}));}
function seatDraw(ch,T,S,sx,oy,xm,mir,o={}){const b=fbuf(mir?'seatL':'seatR');const fx=mir?2*xm-sx:sx;   // в буфере человек всегда смотрит влево, у зеркального — отражаем относительно xm
  drawTo(b,()=>{const R=seatR(ch,T,o);CAM={S,ox:fx,oy,cx:0};setCam();const xw=(xm-fx)/S;
    const dk={x0:Math.min(xw,-4),x1:R.SN[0]-Math.sqrt(Math.max(.01,ch.AU*ch.AU-(R.SN[1]-DESK.top-.15)**2))+.3,edge:.75,items:o.items||[]};dk.x0=xw;
    chairO(.05);deskBack(dk);drawPerson(R,{blink:o.blink||0,beforeArm:()=>deskFront(dk)});});
  const c=G2;c.save();reset(c);if(o.blur)c.filter=`blur(${o.blur}px)`;if(mir){c.translate(2*xm,0);c.scale(-1,1);}c.drawImage(b,0,0);c.restore();}
// ---- переговорная банка: утреннее Сити в окне (v11), стол вдоль кадра, шеф слева, француз справа — сидят и двигают к тебе бумаги ----
function vMeet13(u,T,notif,ul){ul=ul==null?u:ul;const c=G2;const z=1.04+u*.012;
  c.save();reset(c);c.translate(540,800);c.scale(z,z);c.translate(-540,-800);g1cityWin(c,T,{px:-14*u});c.restore();
  c.save();reset(c);c.fillStyle='rgba(30,22,16,.18)';c.fillRect(0,0,W,H);   // тёплый свет утра
  c.globalCompositeOperation='screen';for(let i=0;i<4;i++){const x=300+i*170;c.fillStyle='rgba(255,226,180,.07)';c.beginPath();c.moveTo(x,0);c.lineTo(x+70,0);c.lineTo(x-260+i*90,H);c.lineTo(x-420+i*90,H);c.closePath();c.fill();}c.restore();
  const S=176,oy=1640;
  seatDraw(CHS.boss,T,S,150,oy,540,true,{look:6,blink:blinkAt(u,[1.3])});      // шеф: слева, смотрит вправо
  seatDraw(CHS.garrido,T+.7,S,960,oy,540,false,{look:-2,ph:1,blink:blinkAt(u,[.6,2.6])});   // француз: справа, смотрит влево
  c.save();reset(c);c.fillStyle='#17110d';c.fillRect(0,oy-40,W,H);c.restore();   // пол
  // листы на столе ползут к тебе; ближний край стола и твои листы — размыты
  if(notif){const p=fo(ul/1.8);for(let k=0;k<3;k++){const e=cl(p*3-k);if(e<=0)continue;c.save();reset(c);c.translate(lerp(k?760:320,540,e),lerp(1060,1500,e)+k*30);c.rotate(-.05+k*.05);c.scale(.45+.55*e,.45+.55*e);
    c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-250,-150,500,320);c.fillStyle='#f3f0e8';c.fillRect(-260,-160,520,320);c.fillStyle='#bdb7ab';for(let i=0;i<7;i++)c.fillRect(-210,-110+i*36,i%3==2?260:420,12);
    txt(c,['ДОГОВОР','СМЕТА КЛУБА','ИНВЕСТИЦИИ'][k],0,-128,{font:'800 30px Man',fill:'#333'});c.restore();}}
  blurDraw(c,x=>{x.fillStyle='#24180f';x.fillRect(-40,H-330,W+80,400);x.fillStyle='#e9e5dc';x.save();x.translate(560,H-250);x.rotate(.05);x.fillRect(-300,-90,600,280);x.restore();x.fillStyle='#1d140d';x.fillRect(-40,H-110,W+80,140);},14);
  if(notif)for(const [k,nm,msg,ic] of [[0,'Шеф','Зайди ко мне. Договор готов.','#5e5ce6'],[1,'Миша','Брат, выручай. Срочно!','#ff9f0a'],[2,'Вадим','Есть тема. Вечером в VIP.','#34c759']]){const t0=.15+k*.4;if(ul<t0)continue;g1notif(c,170+k*190,cl((ul-t0)/.3),nm,msg,{ic});}
  dust(c,T,40,'rgba(255,240,210,.7)',17,[0,0,W,1100]);
  if(!notif)lids(c,u<.15?1:1-fe((u-.15)/.9));}

// ---- фон-подложка: размытая сцена v11 ----
function softBg(c,draw,px,dk){blurDraw(c,x=>{x.save();x.setTransform(1,0,0,1,0,0);draw(x);x.restore();},px);if(dk){c.save();reset(c);c.fillStyle=`rgba(5,6,9,${dk})`;c.fillRect(0,0,W,H);c.restore();}}
function vCall13(u,T){const c=G2;softBg(c,x=>{truckIn(x,T,{press:.35});pile(x,T,1050,1500,20,9,200,360);},12,.45);
  phone4s(c,540,880,560,-.05+.02*Math.sin(T*2),callUI('03 · Скорая','00:'+String(40+Math.floor(u)).padStart(2,'0'),T,true));
  c.save();reset(c);c.fillStyle=`rgba(0,0,0,${.1+.35*u/2})`;c.fillRect(0,0,W,H*.2+u*140);c.restore();}   // тень плиты наползает
function vItems13(u,T){const c=G2;softBg(c,x=>{truckIn(x,T,{press:.4});pile(x,T,1050,1500,20,15,200,360);},16,.5);
  const a=vT(4,'работы'),b=vT(4,'друга'),d=vT(4,'денег');
  g1pass(c,540,410,1.45,cl((T-a)/.35),T>a+.45);g1contact(c,540,870,1.25,cl((T-b)/.35));g1bankcard(c,540,1310,1.4,cl((T-d)/.35),T>d+.4);}
// перемотка: будущие сцены задом наперёд, срыв строк, «◀◀»
function vRewind13(u,T){const c=G2;const F=[x=>g1club(x,T,{neon:1}),x=>P11.tver(x,T,{E:[1200,-170,1400],T:[900,-800,9000]}),x=>{x.fillStyle='#3d6e33';x.fillRect(0,0,W,H);x.save();x.translate(540,960);x.scale(.55,.55);x.drawImage(g1villTex(false),-1400,-1400);x.restore();},
    x=>g1c1(x,'doc',9.4,.6),x=>g1cityWin(x,T,{})];
  const k=Math.min(F.length-1,Math.floor(u/.3)),b=fbuf('rw');const bx=b.getContext('2d');bx.save();F[k](bx);bx.restore();
  c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);const r=rng(Math.floor(T*30));
  for(let y=0;y<H;y+=48){const off=(r()<.18?(r()-.5)*160:(r()-.5)*10);c.drawImage(b,0,y,W,48,off,y,W,48);}
  c.globalCompositeOperation='screen';for(let i=0;i<3;i++){const y=(T*2600+i*640)%H;c.fillStyle='rgba(255,255,255,.18)';c.fillRect(0,y,W,30+r()*40);}c.globalCompositeOperation='source-over';
  c.fillStyle='rgba(0,0,0,.18)';for(let y=0;y<H;y+=6)c.fillRect(0,y,W,2);
  txt(c,'◀◀',120,220,{font:'800 80px Man',fill:'rgba(255,255,255,.9)',align:'left'});
  if(u>1.5){c.fillStyle=`rgba(255,250,240,${cl((u-1.5)/.45)})`;c.fillRect(0,0,W,H);}c.restore();}
// «29» и доход — плоско, поверх размытого окна Сити (v11)
function vTower13(u,T){const c=G2;softBg(c,x=>{const z=1.1+u*.05;x.translate(540,900);x.scale(z,z);x.translate(-540,-900);g1cityWin(x,T,{px:-10*u});},10,.25);
  g1num(c,'29',780,{k:cl(u/.3),s:330,cap:'ЛЕТ',cs:46});}
function vZeros13(u,T){const c=G2;softBg(c,x=>{x.translate(540,900);x.scale(1.16,1.16);x.translate(-540,-900);g1cityWin(x,T,{});},10,.3);
  const up=fe(cl(u/.3));g1num(c,'29',lerp(780,520,up),{k:1,s:lerp(330,210,up),cap:'ЛЕТ',cs:lerp(46,34,up)});
  const tz=vT(9,'нулей')-VL[9][0]-.25,ch=['€',' ','▮','0','0',' ','0','0','0'];c.save();reset(c);c.font='900 150px Mont';let w=0;const ws=ch.map(q=>c.measureText(q).width);w=ws.reduce((a,b)=>a+b,0);let x=540-w/2;
  ch.forEach((q,i)=>{const zi=[3,4,6,7,8].indexOf(i);const on=zi<0?cl(u/.3):cl((u-tz-zi*.12)/.15);if(on>0){c.globalAlpha=on;txt(c,q,x+ws[i]/2,960,{font:'900 150px Mont',fill:zi<0?'#ffffff':'#ffd23f'});}x+=ws[i];});
  c.globalAlpha=cl(u/.3);txt(c,'В ГОД',540,1060,{font:'800 36px Mont',fill:'rgba(255,255,255,.75)',ls:6});c.restore();}
// «Рай миллионеров»: генплан v11 под наклоном, облёт; центр без «яичницы» — парк с главным домом
function village13(x,T,o){const an=o.a,z=o.z,pit=o.pit,cy=o.cy;x.fillStyle='#3d6e33';x.fillRect(0,0,W,H);const tex=g1villTex(false);
  x.save();x.translate(540,cy);x.scale(1,pit);x.rotate(an);x.scale(z,z);x.drawImage(tex,-1400,-1400);
  x.save();x.beginPath();x.arc(0,0,345,0,TAU);x.clip();x.drawImage(tex,1980-330,1980-330,660,660,-330,-330,660,660);x.restore();   // центр: участок с виллами вместо озера
  x.strokeStyle='#2f5a28';x.lineWidth=34;x.beginPath();x.arc(0,0,345,0,TAU);x.stroke();x.strokeStyle='#4f8a3f';x.lineWidth=10;x.beginPath();x.arc(0,0,330,0,TAU);x.stroke();   // живая изгородь
  for(let i=0;i<14;i++){const R=i%2?658:622,dir=i%2?1:-1,a=i/14*TAU+dir*T*.12+(i%3)*.3,px=Math.cos(a)*R,py=Math.sin(a)*R;x.save();x.translate(px,py);x.rotate(a+(dir>0?Math.PI/2:-Math.PI/2));
    x.fillStyle=['#e8e4da','#1a1a1e','#b8202a','#2a4a7a'][i%4];RR(x,-11,-22,22,44,6);x.fill();x.fillStyle='rgba(20,30,40,.8)';x.fillRect(-9,-12,18,10);x.restore();}
  const L=o.lamps||0;if(L>0){x.globalCompositeOperation='screen';for(const v of G1V.V){if(H1(v.a*9)>L)continue;g1glow(x,Math.cos(v.a)*v.R,Math.sin(v.a)*v.R,v.sz*.7,'#ffb85c',.55);}x.globalCompositeOperation='source-over';}
  const M=x.getTransform();x.restore();return M;}
function vParadise13(u,T){const c=G2;const d=VL[12][0]-VL[11][0],k=u/d;
  const o={a:lerp(-.5,.15,fe(k)),z:lerp(.62,1.25,k*k),pit:lerp(.5,.72,k),cy:lerp(1100,1000,k),lamps:.2+k*.5};
  const b=fbuf('vil'),bx=b.getContext('2d');bx.save();const M=village13(bx,T,o);bx.restore();
  c.save();reset(c);c.drawImage(b,0,0);c.restore();
  const bb=fbuf('vilb'),bbx=bb.getContext('2d');bbx.filter='blur(14px)';bbx.drawImage(b,0,0);bbx.filter='none';bbx.globalCompositeOperation='destination-in';
  bbx.fillStyle=lg(bbx,0,0,0,H,[[0,'rgba(0,0,0,1)'],[.26,'rgba(0,0,0,0)'],[.74,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,1)']]);bbx.fillRect(0,0,W,H);bbx.globalCompositeOperation='source-over';
  c.save();reset(c);c.drawImage(bb,0,0);c.fillStyle='rgba(255,170,90,.14)';c.fillRect(0,0,W,H);
  // ценники на участках
  const vis=[];G1V.V.forEach((v,i)=>{const p=M.transformPoint(new DOMPoint(Math.cos(v.a)*v.R,Math.sin(v.a)*v.R));if(p.x>150&&p.x<930&&p.y>560&&p.y<1450)vis.push([p,i]);});
  const pick=[];for(const band of [[560,740],[740,920],[920,1100],[1100,1280],[1280,1450]]){const q=vis.filter(([p])=>p.y>=band[0]&&p.y<band[1]).sort((A,B)=>(A[1]*7%11)-(B[1]*7%11))[0];if(q)pick.push(q);}
  const PR=['€ 2,4 МЛН','€ 3,1 МЛН','€ 1,9 МЛН','€ 4,0 МЛН','€ 2,8 МЛН'];pick.forEach(([p],j)=>{const e=fo((u-.25-j*.2)/.25);if(e<=0)return;c.globalAlpha=e;
    c.fillStyle='rgba(16,18,22,.88)';rr(c,p.x-95,p.y-92,190,56,14);c.fill();c.beginPath();c.moveTo(p.x-12,p.y-37);c.lineTo(p.x+12,p.y-37);c.lineTo(p.x,p.y-18);c.fill();
    c.fillStyle='#ffd23f';c.beginPath();c.arc(p.x,p.y-10,7,0,TAU);c.fill();txt(c,PR[j],p.x,p.y-63,{font:'800 30px Man',fill:'#ffd23f'});c.globalAlpha=1;});
  for(let i=0;i<6;i++){const ph=(T*.09+i*.15)%1,bx2=lerp(-100,1180,ph),by=520+i*120+40*Math.sin(T+i),fl=Math.sin(T*9+i*2)*16;c.strokeStyle='rgba(30,30,30,.8)';c.lineWidth=5;c.lineCap='round';
    c.beginPath();c.moveTo(bx2-28,by+fl);c.quadraticCurveTo(bx2-12,by-8,bx2,by);c.quadraticCurveTo(bx2+12,by-8,bx2+28,by+fl);c.stroke();}
  c.restore();}
function vSign13(u,T){const c=G2;const d=VL[13][0]-VL[12][0];g1c1(c,'doc',8.6+u*1.8/d,cl(u/d));const gl=vT(12,'глядя')-VL[12][0];lids(c,fe((u-gl)/.35));}
function vTver13(u,T){const c=G2;const d=VL[14][0]-VL[13][0],k=fe(cl(u/d));P11.tver(c,T,{E:[lerp(1050,1330,k),lerp(-175,-165,k),lerp(0,2250,cl(u/d)**2)],T:[lerp(200,1700,k),lerp(-1500,-190,k),lerp(16000,3150,k)]});
  if(u>d-.3){c.save();reset(c);c.fillStyle=`rgba(255,198,230,${(u-d+.3)/.3*.8})`;c.fillRect(0,0,W,H);c.restore();}}
function vMisha13(u,T){const c=G2;c.save();reset(c);const z=1+u*.04;c.translate(540,900);c.scale(z,z);c.translate(-540,-900);g1club(c,T,{neon:0});c.restore();
  const ch=CHS.misha,ga=Math.sin(u*TAU/1.1);const R=build(ch,pStand(ch,0,T,{look:4,P:{an:{a1:-38-6*ga,e:62+10*ga},tl:3}}));camOn(R,lerp(320,345,u/1.3),.34,.54,R.Jw[2][1]+.3);
  mirrorPerson(R,{blink:blinkAt(u,[.7])},W*.34);
  blurDraw(c,x=>{x.strokeStyle='#0a0b0d';x.lineWidth=70;x.beginPath();x.moveTo(W-60,0);x.lineTo(W-60,H);x.stroke();x.fillStyle='rgba(220,226,235,.10)';x.fillRect(0,1560,W,400);},16);}
function crowd(c,T,y0,rows,seed,col){const r=rng(seed);for(let row=0;row<rows;row++){const y=y0+row*80,s=.5+row*.16;for(let i=0;i<16;i++){const x=((i*130+row*65)%(W+130))-65+(r()-.5)*30,hb=Math.abs(Math.sin(T*TAU*1.8+i*.7+row))*14*s;
    c.fillStyle=col(row);c.beginPath();c.arc(x,y-hb,30*s+6,0,TAU);c.fill();c.beginPath();c.moveTo(x-55*s-10,y-hb+30*s+20);c.quadraticCurveTo(x,y-hb+12,x+55*s+10,y-hb+30*s+20);c.lineTo(x+70*s+16,H);c.lineTo(x-70*s-16,H);c.closePath();c.fill();
    if((i+row)%4==0){c.strokeStyle=col(row);c.lineWidth=16*s+4;c.lineCap='round';c.beginPath();c.moveTo(x+30*s,y-hb+40*s);c.lineTo(x+45*s+Math.sin(T*8+i)*8,y-hb-70*s-20);c.stroke();}}}}
function vFull13(u,T){const c=G2;const on=u<1.0;c.save();reset(c);
  if(on){const bt=Math.sin(T*TAU*1.8);c.translate(0,bt*5);g1club(c,T,{neon:1});c.fillStyle='rgba(30,0,40,.35)';c.fillRect(0,0,W,H);
    c.globalCompositeOperation='screen';for(let i=0;i<6;i++){const x=120+i*170,a=.5+.5*Math.sin(T*7+i*1.3);c.fillStyle=`rgba(${i%2?'255,79,160':'90,170,255'},${.16*a})`;c.beginPath();c.moveTo(x-16,0);c.lineTo(x+16,0);c.lineTo(x+(i-2.5)*170+190,H*.85);c.lineTo(x+(i-2.5)*170-190,H*.85);c.closePath();c.fill();}
    c.globalCompositeOperation='source-over';crowd(c,T,1020,7,2,row=>`rgb(${16+row*3},${10+row*2},${26+row*3})`);}
  else{g1club(c,T,{neon:0});c.fillStyle='rgba(4,5,8,.55)';c.fillRect(0,0,W,H);const g=c.createRadialGradient(540,600,4,540,600,320);g.addColorStop(0,'rgba(255,214,150,.45)');g.addColorStop(1,'rgba(255,214,150,0)');c.fillStyle=g;c.fillRect(220,280,640,640);
    c.strokeStyle='#222';c.lineWidth=4;c.beginPath();c.moveTo(540,0);c.lineTo(540,590);c.stroke();c.fillStyle='#ffe6b8';c.beginPath();c.arc(540,606,16,0,TAU);c.fill();}
  c.restore();if(on)blurDraw(c,x=>crowd(x,T,1640,2,9,()=>'#040306'),16);
  if(Math.abs(u-1.0)<.07){c.save();reset(c);c.fillStyle='rgba(255,255,255,.85)';c.fillRect(0,0,W,H);c.restore();}}
function vHole13(u,T){const c=G2;const z=1+Math.pow(Math.max(0,u-1.08),2)*14;c.save();reset(c);g1club(c,T,{neon:0});c.fillStyle='rgba(4,5,8,.7)';c.fillRect(0,0,W,H);c.restore();
  c.save();reset(c);c.translate(540,900);c.scale(z,z);c.translate(-540,-900);const v=Math.round(600000*fo(u/.5)/1000)*1000;g1num(c,'−'+fmt(v)+' $',900,{k:cl(u/.25),s:124,col:'#ff3b3b',max:900});c.restore();
  if(u>1.25){c.save();reset(c);c.globalAlpha=cl((u-1.25)/.27);c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}}
function vVip13(u,T){const c=G2;c.save();reset(c);const z=1.03+u*.02;c.translate(540,900);c.scale(z,z);c.translate(-540,-900);g1vip(c,T);c.restore();
  const m=CHS.max,v=CHS.vadim;const Rm=build(m,pStand(m,1.62,T,{look:3})),Rv=build(v,pStand(v,0,T,{look:3,ph:1}));
  CAM={S:300,ox:W*.5-(.8)*300,oy:H*.53+Rm.Jw[2][1]*300,cx:.65};setCam();mirrorPerson(Rv,{blink:blinkAt(u,[.9])},pix([.0,0])[0]);drawPerson(Rm,{blink:blinkAt(u,[1.2])});
  c.save();reset(c);c.fillStyle='#14131a';c.fillRect(0,1500,W,420);c.fillStyle='rgba(255,120,200,.25)';c.fillRect(0,1500,W,4);for(const x of[400,690]){c.fillStyle='rgba(230,200,140,.9)';rr(c,x-28,1415,56,86,8);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.fillRect(x-18,1425,8,60);}c.restore();
  blurDraw(c,x=>{x.fillStyle='#0b0a10';x.beginPath();x.ellipse(120,1800,320,240,0,0,TAU);x.fill();},18);}
function vTransfer13(u,T){const c=G2;softBg(c,x=>g1vip(x,T),12,.6);
  phone4s(c,540,900,600,.03,(x,w,h)=>{x.fillStyle='#f2f3f5';x.fillRect(0,0,w,h);x.fillStyle='#1f3c74';x.fillRect(0,0,w,h*.13);txt(x,'МЕГАПОЛИС',w/2,h*.065,{font:`800 ${w*.07|0}px Man`,fill:'#fff',ls:3});
    [['Клуб MISHA · от тебя'],['Клуб MISHA · от Вадима']].forEach(([a],i)=>{const e=fo((u-.3-i*.45)/.3);if(e<=0)return;const y=h*.2+i*h*.24;x.save();x.globalAlpha=e;x.translate((1-e)*60,0);
      x.fillStyle='#fff';rr(x,w*.06,y,w*.88,h*.2,14);x.fill();txt(x,a,w*.1,y+h*.06,{font:`600 ${w*.045|0}px Man`,fill:'#555',align:'left'});txt(x,'−300 000 $',w*.1,y+h*.13,{font:`800 ${w*.08|0}px Man`,fill:'#d32f2f',align:'left'});
      x.fillStyle='#2e9d58';x.beginPath();x.arc(w*.86,y+h*.1,w*.04,0,TAU);x.fill();txt(x,'✓',w*.86,y+h*.103,{font:`800 ${w*.05|0}px Man`,fill:'#fff'});x.restore();});});}
function vTrio13(u,T){const c=G2;softBg(c,x=>{g1cityWin(x,T,{night:1});},10,.55);const d=VL[19][0]-VL[18][0];
  const L=[['boss',-2.45,.2],['misha',0,1.1],['vadim',2.4,2]];const S=150,pan=lerp(.25,-.25,u/d);CAM={S,ox:W/2-pan*S,oy:1650,cx:pan};setCam();
  c.save();reset(c);c.globalCompositeOperation='screen';for(const[,x0]of L){const p=pix([x0,0]);const g=c.createLinearGradient(p[0],0,p[0],1650);g.addColorStop(0,'rgba(255,236,200,.05)');g.addColorStop(1,'rgba(255,236,200,.28)');c.fillStyle=g;
    c.beginPath();c.moveTo(p[0]-40,0);c.lineTo(p[0]+40,0);c.lineTo(p[0]+190,1650);c.lineTo(p[0]-190,1650);c.closePath();c.fill();}c.restore();
  c.save();reset(c);c.fillStyle='#0d0e12';c.fillRect(0,1650,W,300);c.restore();
  for(const[k,x,ph]of L){const ch=CHS[k],R=build(ch,pStand(ch,x,T,{ph,look:2}));shadowOf(R,.6);drawPerson(R,{blink:blinkAt(u,[.4+ph*.5])});}}
function lockUI(t,k){return(c,w,h)=>{c.fillStyle=lg(c,0,0,0,h,[[0,'#1d2433'],[1,'#0a0c12']]);c.fillRect(0,0,w,h);txt(c,'03:47',w/2,h*.16,{font:`300 ${w*.2|0}px Man`,fill:'#fff'});
  txt(c,'суббота, 14 апреля',w/2,h*.26,{font:`600 ${w*.05|0}px Man`,fill:'rgba(255,255,255,.7)'});
  [['Клуб MISHA','−300 000 $'],['Ресторан','−31 800 ₽'],['VELVET','−46 500 ₽'],['Такси','−2 900 ₽'],['Бутик на Петровке','−212 000 ₽']].forEach(([a,b],i)=>{const e=fo((k-i*.14)/.2);if(e<=0)return;const y=h*.33+i*h*.12;c.save();c.globalAlpha=e;c.translate(0,(1-e)*30);
    c.fillStyle='rgba(255,255,255,.14)';rr(c,w*.05,y,w*.9,h*.105,12);c.fill();c.fillStyle='#c62828';rr(c,w*.09,y+h*.025,w*.1,w*.1,8);c.fill();txt(c,'М',w*.14,y+h*.052,{font:`800 ${w*.06|0}px Man`,fill:'#fff'});
    txt(c,a,w*.23,y+h*.038,{font:`700 ${w*.05|0}px Man`,fill:'#fff',align:'left'});txt(c,'Списание '+b,w*.23,y+h*.075,{font:`600 ${w*.042|0}px Man`,fill:'rgba(255,255,255,.75)',align:'left'});c.restore();});};}
function vPay13(u,T){const c=G2;if(u<.8)g1c1(c,'card',21.6+u*1.2/.8,cl(u/.8));else{g1c1(c,'card',22.8,1);softBg(c,x=>g1c1(x,'card',22.8,1),12,.55);phone4s(c,540,900,560,-.04,lockUI(T,(u-.8)/.6));}const gl=vT(20,'глядя')-VL[20][0];lids(c,fe((u-gl)/.3));}
function vPaint13(u,T){const c=G2;c.save();reset(c);c.fillStyle='#0b0b0d';c.fillRect(0,0,W,H);c.restore();F10splash(c,cl(u/.8),5);}
// ---- монтаж v13 ----
const V13S={pov:vPov13,truck:vTruck13,ear:vEar13,call:vCall13,items:vItems13,rewind:vRewind13,tower:vTower13,zeros:vZeros13,paradise:vParadise13,sign:vSign13,tverskaya:vTver13,misha:vMisha13,full:vFull13,hole:vHole13,vip:vVip13,transfer:vTransfer13,trio:vTrio13,pay:vPay13,paint:vPaint13,end:vPaint13,meet:(u,T)=>vMeet13(u,T,false),notif:(u,T)=>vMeet13(u+1.87,T,true,u)};
function vShot13(name,u,d,T){const f=(typeof V13S[name]==='function')?V13S[name]:null;if(f)return f(u,T,d);vShot(name,u,d,T);}
function v13(T){const c=G2;let i=0;while(i<VL.length-2&&T>=VL[i+1][0])i++;const [t0,name,,,tr]=VL[i],d=VL[i+1][0]-t0,u=T-t0;
  const tin=.22;let k=tr&&u<tin?u/tin:1;
  if(k<1&&tr!=='cut'&&tr!=='flash'){const b=fbuf('s13');drawTo(b,()=>vShot13(name,u,d,T));c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);const e=fo(k);
    if(tr==='zoom'){const z=1.35-.35*e;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.globalAlpha=.4+.6*e;c.drawImage(b,0,0);}
    else{const vx=tr==='whipv'?0:1,vy=tr==='whipv'?1:0,off=(1-e)*(vx?W:H)*.9;for(let g=3;g>=0;g--){c.globalAlpha=g?.18:1;c.drawImage(b,vx*(off+g*60*(1-e)),vy*(off+g*60*(1-e)));}}
    c.restore();}
  else vShot13(name,u,d,T);
  if(tr==='flash'&&u<.25){c.save();reset(c);c.fillStyle='rgba(255,255,255,'+(1-u/.25)+')';c.fillRect(0,0,W,H);c.restore();}
  vig(c,.42);grain(c,Math.floor(T*30),.035);if(name!=='sign')vHud(c,i);c.letterSpacing='0px';const y0=VL[i][5];VL[i][5]=Y13[name]||y0;const chk=VCH.find(q=>q[0].a-.05<=T&&T<q[q.length-1].b+.1&&q[0].shot===i);if(!chk||chk.some(w=>/[A-Za-zА-Яа-яЁё0-9]/.test(w.t)))vSubs(c,T,i);VL[i][5]=y0;}

// экспорт для ch15 (06.12): сцена v13 без HUD и субтитров
window.D13={shot:(c,name,u,d,T)=>{G2=c;D.setG(c);D.mode('cel');vShot13(name,u,d,T);},VL};
// для d16 (07.12): люди рига — кто угодно в любой позе на любом холсте (d16/ppl.js)
window.D10P={CHS,build,drawPerson,poseP,shadowOf,onThighP,FAR,DESK,pal,
  use:(c,cam)=>{G2=c;D.setG(c);D.mode('cel');CAM=cam;setCam();},D:()=>D,pix:p=>pix(p),headPt,V,mkRest};
