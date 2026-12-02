"use strict";
/* «Духless» v10 — полный ролик (01.12, ночь), часть A: общее и сцены первой половины.
   Сценарий — dlx8/scen10.py (окно — scen10_tl.js). Люди — MAN (fig11.js): иконки, мелко, сильный контровой свет.
   Места из POV v7 (pv11.js), вещи из главы 01 v7 (kit7.js, ch01v7.js), сцены пробы pr10.js. Монтаж — full10.js. */

/* ---------- слова строк: время по слогам, ключевые — цветом ---------- */
const F10K=[['мусоровоз','пресс'],['помогите','давит','дышите','глубже'],['работ','друг','денег'],['наоборот'],['хотят'],
  ['двадцать','девять','пять','нулей','евро'],['шеф','подпись','кредит','пенси','рай','миллионер'],['не','глядя'],['миша','деньги','месяц','шестьсот','тысяч','долларов'],
  ['вадим','триста','тысяч'],['хотят','платишь','не','глядя'],['юле','ничего'],['девятнадцать','краской','слабый','жадный','высокомерный'],['клоун','детскую','больниц'],
  ['сто','долларов','нагибаешься','детей'],['смешной','зарабатывать'],['лёша','месяц'],['юля','больным'],['сам','инвалид','урод'],['калека','ты'],['обратно'],
  ['голов','полигон','химоружия','уволены'],['миша','клуба','нет','самолёт','четыре'],['вадим','триста','тысяч','помучайся'],['трубку'],['никогда'],
  ['лёше','реанимации','проснётся','сумка'],['юля','исчез','помойке'],['мусорном','баке','здесь'],['никто','ничего'],['юли','полиции','заберёшь','буду'],['макс','андреев','духless','второй']];
const F10VV='аеёиоуыэюяaeiouy';
const F10R=SCEN10.rows.map((r,ri)=>{const ws=r.t.replace(/—/g,' ').split(/\s+/).filter(w=>/[A-Za-zА-Яа-яЁё0-9]/.test(w));
  const wt=ws.map(w=>.55+[...w.toLowerCase()].filter(ch=>F10VV.includes(ch)).length+(/[.,:!?»]$/.test(w)?.9:0)),S=wt.reduce((a,b)=>a+b,0),K=F10K[ri]||[];let x=r.a;
  const w=ws.map((s,i)=>{const d=(r.b-r.a)*wt[i]/S,t=s.replace(/[.,:!?«»"()]/g,''),o={t,a:x,b:x+d*.85,acc:K.some(k=>t.toLowerCase().startsWith(k))};x+=d;return o;});
  const ch=[];let cur=[];ws.forEach((s,i)=>{cur.push(i);if(cur.length===3||/[.,:!?»]$/.test(s)||i===ws.length-1){ch.push(cur);cur=[];}});
  return {a:r.a,b:r.b,clip:r.clip,w,ch};});
// время слова в строке ri (по началу слова)
const F10wt=(ri,pre)=>{const w=F10R[ri].w.find(x=>x.t.toLowerCase().startsWith(pre));return w?w.a:F10R[ri].a;};
function F10quote(c,ws){c.save();font(c,{f:'P',w:700,s:88,it:true});const sp=c.measureText(' ').width,m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,940/tot);
  c.translate(540,1290);c.scale(sc,sc);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';
  for(let i=0;i<ws.length;i++){const w=ws[i];c.shadowColor=w.on?'rgba(255,40,30,.8)':'rgba(0,0,0,.9)';c.shadowBlur=w.on?34:18;c.fillStyle=w.on?'#ffffff':'rgba(220,200,200,.32)';c.fillText(w.t,x,0);x+=m[i]+sp;}c.restore();}
function F10sub(c,t){for(let ri=0;ri<F10R.length;ri++){const L=F10R[ri],nx=F10R[ri+1],end=Math.min(L.b+.35,nx?nx.a-.03:1e9);if(t<L.a-.05||t>end)continue;
  let ci=L.ch.findIndex(ch=>t<L.w[ch[ch.length-1]].b+.05);if(ci<0)ci=L.ch.length-1;const last=L.ch.length-1;
  const ws=L.ch[ci].map((j,k,arr)=>{let s=L.w[j].t.toUpperCase();if(L.clip){if(ci===0&&k===0)s='«'+s;if(ci===last&&k===arr.length-1)s+='»';}return {t:s,on:t>=L.w[j].a,acc:L.w[j].acc};});
  c.save();reset(c);c.globalAlpha=cl((end-t)/.15)*cl((t-L.a+.05)/.1);if(L.clip)F10quote(c,ws);else dySub(c,ws,{y:1290,s:96});c.restore();}}

/* ---------- значки сверху справа: работа (Шеф) · друг (Вадим) · деньги (Миша) [· Юля] ---------- */
function F10glyph(c,k,x,y,r,col,lw){c.save();c.translate(x,y);c.strokeStyle=col;c.fillStyle=col;c.lineWidth=lw;c.lineJoin='round';c.lineCap='round';
  if(k===0){RR(c,-r*.62,-r*.3,r*1.24,r*.84,r*.12);c.stroke();c.beginPath();c.moveTo(-r*.24,-r*.3);c.lineTo(-r*.24,-r*.5);c.lineTo(r*.24,-r*.5);c.lineTo(r*.24,-r*.3);c.stroke();c.beginPath();c.moveTo(-r*.62,r*.04);c.lineTo(r*.62,r*.04);c.stroke();}
  else if(k===1){c.beginPath();c.arc(0,-r*.3,r*.27,0,TAU);c.stroke();c.beginPath();c.moveTo(-r*.58,r*.58);c.quadraticCurveTo(-r*.52,r*.02,0,r*.02);c.quadraticCurveTo(r*.52,r*.02,r*.58,r*.58);c.stroke();}
  else if(k===2){font(c,{f:'O',w:700,s:r*1.35});c.textAlign='center';c.textBaseline='middle';c.fillText('$',0,r*.06);}
  else{c.beginPath();c.moveTo(0,r*.55);c.bezierCurveTo(-r*.9,-r*.05,-r*.45,-r*.75,0,-r*.25);c.bezierCurveTo(r*.45,-r*.75,r*.9,-r*.05,0,r*.55);c.fill();}
  c.restore();}
const F10BC={dim:'rgba(255,255,255,.32)',on:'#ffffff',gold:'#ffc857',red:'#ff3b30',dark:'rgba(255,255,255,.13)',warm:'#ffb36b'};
function F10badges(c,st,a=1){if(!st)return;c.save();reset(c);c.globalAlpha=a;
  for(let i=0;i<st.length;i++){const s=st[i];if(!s)continue;const x=880+58*i-(st.length>3?58:0),y=178,r=23,C=F10BC[s.m]||'#fff',k=s.k??1;
    if(s.m==='gold'||s.m==='red'||s.m==='warm')glowDot(c,x,y,r*2.6,C,.45*k);
    c.fillStyle='rgba(8,9,12,.6)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.strokeStyle=C;c.lineWidth=2;c.stroke();F10glyph(c,i,x,y,r*.9,C,2.4);
    if(s.x>0){c.strokeStyle='#ff3b30';c.lineWidth=4.5;c.beginPath();c.moveTo(x-r*.9,y+r*.9);c.lineTo(lp(x-r*.9,x+r*.9,s.x),lp(y+r*.9,y-r*.9,s.x));c.stroke();}}
  c.restore();}
// состояние значков по сюжету
function F10bst(t){const w=a=>cl((t-a)/.22);
  if(t<7.93)return null;
  if(t<13.6){const xs=[F10wt(2,'работ'),F10wt(2,'друг'),F10wt(2,'денег')];return [0,1,2].map(i=>({m:'on',x:w(xs[i])}));}
  if(t<15.7)return [{m:'dim'},{m:'dim'},{m:'dim'}];
  if(t<38.41){const L=[15.75,16.45,16.1];return [0,1,2].map(i=>({m:t>L[i]?'on':'dim'}));}
  if(t<76.64){const k=cl((t-38.41)/.4);return [0,1,2].map(()=>({m:'gold',k}));}
  if(t<114.44){const f=F10wt(21,'уволен'),m=89.6,v=99.3;return [{m:'red',x:w(f)},{m:t>v?'dark':'red'},{m:'red',x:w(m)}];}
  if(t<117.9)return [{m:'dark'},{m:'dark'},{m:'dark'}];
  return [{m:'dark'},{m:'dark'},{m:'dark'},{m:'warm',k:cl((t-117.9)/.4)}];}

/* ---------- крупные цифры и слова ---------- */
const F10GOLD={face:['#fff8e4','#ffd27a','#d89a30','#7a4a10'],side0:'#2a1a04',side1:'#6a4410',glow:'rgba(255,200,90,.45)'};
const F10RED={face:['#ffe0d6','#ff7a5a','#d0202a','#6a0808'],side0:'#2a0404',side1:'#7a1010',glow:'rgba(255,40,30,.55)'};
function F10big(c,s,y,o={}){const k=o.k??1;if(k<=0)return;c.save();reset(c);const sh=o.sh||0;if(sh)c.translate(sn(sh*9,3)*sh*14,sn(sh*9,4)*sh*14);c.globalAlpha=cl(k*3)*(o.a??1);
  const sc=lp(o.from??1.25,1,E.outB(cl(k),1.2));if(o.st!=='flat'){c.font=`900 ${o.s||200}px Mont`;c.letterSpacing='2px';const wd=c.measureText(s).width+(o.depth||14);if(wd>950)o={...o,s:(o.s||200)*950/wd};}
  else{font(c,{f:o.f||'O',w:o.w||600,s:o.s||120,ls:o.ls??10});const wd=c.measureText(s).width;if(wd>960)o={...o,s:(o.s||120)*960/wd};}
  if(o.st==='flat'){c.translate(o.x??540,y);c.scale(sc,sc);font(c,{f:o.f||'O',w:o.w||600,s:o.s||120,ls:o.ls??10});c.textAlign='center';c.textBaseline='middle';c.shadowColor=o.glow||'rgba(0,0,0,.7)';c.shadowBlur=o.gb??26;c.fillStyle=o.col||'#d8dde3';c.fillText(s,0,0);}
  else K7.bigNum(c,s,540,y,{s:o.s||200,depth:o.depth||14,...(o.st==='red'?F10RED:F10GOLD),gb:44,sc,shine:o.shine});
  if(o.cap){font(c,{f:'J',w:500,s:o.cs||30,ls:5});c.textAlign='center';c.textBaseline='middle';c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=10;c.fillStyle=o.cc||'rgba(255,235,210,.9)';c.globalAlpha=cl(k*3-.6)*(o.a??1);c.setTransform(1,0,0,1,0,0);c.fillText(o.cap,540,y+(o.cy||(o.s||200)*.72));}
  c.restore();}

/* ---------- телефон на весь кадр ---------- */
// o: name, sub, av (буква), th: red|blue|warm|grey, md: call|in|off, wave 0..1, clock, k (въезд), ang
const F10TH={red:['#3a0c10','#120406','#ff4d3d'],blue:['#14223a','#05080f','#7fb2ff'],warm:['#3a2412','#100804','#ffb35c'],grey:['#1c1f26','#07080b','#9aa3b5'],green:['#0f2a1c','#040c08','#43d17a']};
function F10phone(c,t,o){const th=F10TH[o.th||'grey'],k=o.k??1,ang=o.ang??-.045;if(k<=0)return;
  c.save();reset(c);c.translate(540,960+(o.dy||0)+(1-E.outC(k))*900);c.rotate(ang);c.scale(o.sc||1,o.sc||1);
  glowDot(c,0,0,1200,th[2],.18*(o.glow??1));
  c.fillStyle='#050506';RR(c,-505,-1015,1010,2030,135);c.fill();c.strokeStyle='rgba(255,255,255,.18)';c.lineWidth=4;c.stroke();
  RR(c,-480,-990,960,1980,112);c.save();c.clip();c.fillStyle=LG(c,0,-990,0,990,[[0,th[0]],[1,th[1]]]);c.fillRect(-480,-990,960,1980);
  // остров и статус
  c.fillStyle='#000';RR(c,-110,-950,220,62,31);c.fill();
  tx(c,o.clock||'03:47',-330,-900,{f:'M',w:700,s:40,c:'rgba(255,255,255,.9)'});c.fillStyle='rgba(255,255,255,.85)';RR(c,300,-924,66,30,8);c.fill();
  // аватар, имя, статус
  const pulse=o.md==='in'?1+.04*Math.sin(t*9):1;c.fillStyle=LG(c,0,-600,0,-300,[[0,'rgba(255,255,255,.28)'],[1,'rgba(255,255,255,.1)']]);c.beginPath();c.arc(0,-450,160*pulse,0,TAU);c.fill();
  tx(c,o.av||'?',0,-405,{f:'M',w:700,s:150,c:'rgba(255,255,255,.92)'});
  tx(c,o.name||'',0,-170,{f:'M',w:800,s:96,c:'#fff'});tx(c,o.sub||'',0,-80,{f:'M',w:600,s:46,c:o.subc||'rgba(235,238,245,.7)'});
  if(o.md==='call'){const wv=o.wave??0;for(let i=0;i<34;i++){const x=-400+i*24.5,a=(.12+.88*Math.abs(n1(t*14+i*.6)))*(.25+.75*wv)*(.5+.5*Math.sin(i*.37+1)),h=40+520*a;
      c.fillStyle=wv>.6?th[2]:'rgba(255,255,255,.75)';RR(c,x-8,150-h/2,16,h,8);c.fill();}
    tx(c,o.timer||'00:07',0,560,{f:'M',w:600,s:44,c:'rgba(255,255,255,.65)'});
    for(let i=0;i<3;i++){c.fillStyle='rgba(255,255,255,.12)';c.beginPath();c.arc(-260+i*260,700,78,0,TAU);c.fill();}
    c.fillStyle='#ff3b30';c.beginPath();c.arc(0,870,92,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=13;c.lineCap='round';c.beginPath();c.moveTo(-40,876);c.quadraticCurveTo(0,850,40,876);c.stroke();}
  if(o.md==='in'){for(const [x,col] of [[-250,'#ff3b30'],[250,'#34c759']]){const p=x>0?1+.12*Math.max(0,Math.sin(t*6)):1;if(x>0){c.strokeStyle=rgba('#34c759',.35*(1-((t*1.5)%1)));c.lineWidth=6;c.beginPath();c.arc(x,780,96+60*((t*1.5)%1),0,TAU);c.stroke();}
      c.fillStyle=col;c.beginPath();c.arc(x,780,96*p,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=13;c.lineCap='round';c.beginPath();if(x<0){c.moveTo(x-42,786);c.quadraticCurveTo(x,760,x+42,786);}else{c.moveTo(x-40,770);c.quadraticCurveTo(x,800,x+40,770);}c.stroke();}
    tx(c,'Отклонить',-250,940,{f:'M',w:600,s:34,c:'rgba(255,255,255,.7)'});tx(c,'Принять',250,940,{f:'M',w:600,s:34,c:'rgba(255,255,255,.7)'});}
  if(o.md==='off'){c.fillStyle='rgba(255,59,48,.14)';RR(c,-380,60,760,220,40);c.fill();tx(c,o.off||'АБОНЕНТ НЕ В СЕТИ',0,190,{f:'O',w:700,s:72,c:'#ff4d3d',glow:'rgba(255,40,30,.6)',gb:24,ls:3});
    tx(c,'вызов завершён',0,380,{f:'M',w:500,s:40,c:'rgba(255,255,255,.5)'});}
  // блик стекла
  c.fillStyle=LG(c,-480,-990,480,990,[[0,'rgba(255,255,255,0)'],[.42,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.07)'],[.6,'rgba(255,255,255,0)']]);c.fillRect(-480,-990,960,1980);
  if(o.dark)c.fillStyle=`rgba(0,0,0,${o.dark})`,c.fillRect(-480,-990,960,1980);
  c.restore();c.restore();}

/* ---------- кадр 3: три значка крупно, по слову перечёркиваются ---------- */
function F10icons(c,t){const lab=['РАБОТА','ДРУГ','ДЕНЬГИ'],xs=[F10wt(2,'работ'),F10wt(2,'друг'),F10wt(2,'денег')];
  for(let i=0;i<3;i++){const k=cl((t-7.93-i*.12)/.3);if(k<=0)continue;const x=230+310*i,y=830,r=128,hit=t-xs[i],sh=hit>0&&hit<.4?Math.exp(-hit*9):0,dead=cl(hit/.25);
    c.save();reset(c);c.translate(x+sn(t*40+i,2)*sh*16,y);c.scale(lp(.6,1,E.outB(k,1.6)),lp(.6,1,E.outB(k,1.6)));c.globalAlpha=cl(k*2);
    const col=dead>0?mixc('#ffffff','#ff4a3a',dead):'#ffffff';glowDot(c,0,0,r*2.2,dead>0?'#ff3020':'#ffd9a0',.28);
    c.fillStyle='rgba(10,10,14,.72)';c.beginPath();c.arc(0,0,r,0,TAU);c.fill();c.strokeStyle=col;c.lineWidth=5;c.stroke();F10glyph(c,i,0,0,r*.92,col,9);
    if(dead>0){c.strokeStyle='#ff3b30';c.lineWidth=16;c.lineCap='round';c.shadowColor='rgba(255,40,20,.9)';c.shadowBlur=24;c.beginPath();c.moveTo(-r*.95,r*.95);c.lineTo(lp(-r*.95,r*.95,dead),lp(r*.95,-r*.95,dead));c.stroke();}
    c.shadowBlur=0;tx(c,lab[i],0,r+70,{f:'J',w:600,s:34,c:dead>0?'#ff8a7a':'rgba(255,255,255,.85)',ls:4});c.restore();}}

/* ---------- всплеск алой краски поперёк кадра (шторка) ---------- */
function F10splash(c,k,seed=3){if(k<=0)return;c.save();reset(c);const r=rng(seed),col='#b80f1a';
  const blobs=[];for(let i=0;i<26;i++)blobs.push([lp(-200,1300,i/25)+(r()-.5)*160,lp(1300,500,i/25)+(r()-.5)*420,140+220*r(),r()*.25]);
  c.fillStyle=col;for(const [x,y,R,d] of blobs){const kk=cl((k-d)/(.55));if(kk<=0)continue;const rr=R*E.outC(kk)*(1+1.6*cl(k-.6));c.beginPath();for(let j=0;j<=14;j++){const a=j/14*TAU,q=rr*(.75+.35*H1(x+j*3.3));j?c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q):c.moveTo(x+Math.cos(a)*q,y+Math.sin(a)*q);}c.fill();}
  // брызги
  for(let i=0;i<80;i++){const a=-.9+r()*1.2,s=(300+900*r())*E.outC(cl(k*1.4-r()*.3)),x=lp(-200,1300,r())+Math.cos(a)*s*.3,y=900+Math.sin(a)*s,R=4+16*r();c.beginPath();c.arc(x,y,R*cl(k*3),0,TAU);c.fill();}
  // глянец
  c.globalCompositeOperation='source-atop';c.fillStyle=LG(c,0,0,1080,1920,[[0,'rgba(255,120,110,.35)'],[.5,'rgba(255,60,60,.05)'],[1,'rgba(0,0,0,.35)']]);c.fillRect(0,0,WW,HH);
  if(k>.75){c.globalCompositeOperation='source-over';c.fillStyle=rgba(col,cl((k-.75)/.25));c.fillRect(0,0,WW,HH);}
  c.restore();}

/* ---------- окно Сити утром: Макс со спины, мелко ---------- */
const F10LW={d:[.15,-1],rim:'#ffd8a6',ra:1,rw:7,back:true,ka:.2,sa:.9,tint:['#22324c',.35]};
function F10win(c,u){const g=BUF[2];reset(g);const push=E.ioS(cl((u+.4)/4.2));
  g.save();g.translate(470,1200);g.scale(1+.07*push,1+.07*push);g.translate(-470,-1200);city(g,u,push);
  g.fillStyle='#07080b';g.fillRect(0,0,WW,150);g.fillStyle=LG(g,0,150,0,190,[[0,'#0b0c10'],[1,'rgba(11,12,16,0)']]);g.fillRect(0,150,WW,40);
  for(const x of [190,820]){g.fillStyle='#0a0b0f';g.fillRect(x-14,150,28,1300);g.fillStyle='rgba(255,200,140,.35)';g.fillRect(x+10,150,3,1300);}
  g.fillStyle=LG(g,0,1440,0,HH,[[0,'#2a2224'],[.25,'#151215'],[1,'#07070a']]);g.fillRect(0,1440,WW,HH-1440);g.fillStyle='#050507';g.fillRect(0,1430,WW,14);
  g.save();g.globalCompositeOperation='screen';g.fillStyle=LG(g,0,1444,0,1900,[[0,'rgba(255,170,100,.42)'],[1,'rgba(255,170,100,0)']]);for(const [a,b] of [[0,176],[204,806],[834,WW]])g.fillRect(a,1444,b-a,460);glowDot(g,690,1520,520,'#ffb066',.35);g.restore();
  MAN.draw(g,470,1660,560,{who:'max',view:'back',L:F10LW,shadow:.55,refl:.2});
  g.save();g.globalCompositeOperation='screen';glowDot(g,690,1105,700,'#ffae60',.3);g.restore();dust(g,u*25,690,1105,Math.PI*.9,1.4,900,50,3,.55);
  g.restore();reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ffa860','#26385a',.16,.7);
  notif(c,600,'Шеф',(u-2.02)/.45);notif(c,730,'Миша',(u-2.37)/.45);notif(c,860,'Вадим',(u-2.72)/.45);}

/* ---------- кабинет шефа вечером: он в профиль у окна, против заката ---------- */
const F10LO={d:[.25,-1],rim:'#ffcf9a',ra:1,rw:7,back:true,ka:.12,sa:.92,tint:['#2a1a22',.35]};
function F10office(c,u){const g=BUF[2];reset(g);const push=E.ioS(cl(u/1.7));
  g.save();g.translate(450,1300);g.scale(1+.06*push,1+.06*push);g.translate(-450,-1300);city(g,u+6,.3*push);
  g.fillStyle='rgba(60,24,50,.22)';g.fillRect(0,0,WW,HH);
  const x0=70,x1=1010,y0=290,y1=1440;g.fillStyle='#0a0809';g.fillRect(0,0,WW,y0);g.fillRect(0,0,x0,HH);g.fillRect(x1,0,WW-x1,HH);
  for(const x of [380,700]){g.fillStyle='#0b0a0c';g.fillRect(x-11,y0,22,y1-y0);g.fillStyle='rgba(255,190,130,.32)';g.fillRect(x+8,y0,3,y1-y0);}
  g.fillStyle='#0b0a0c';g.fillRect(x0,y1-14,x1-x0,26);
  g.fillStyle=LG(g,0,y1,0,HH,[[0,'#2b1d16'],[.3,'#140e0b'],[1,'#060404']]);g.fillRect(0,y1+12,WW,HH-y1);
  g.save();g.globalCompositeOperation='screen';for(const [a,b] of [[x0,369],[391,689],[711,x1]]){g.fillStyle=LG(g,0,y1,0,HH,[[0,'rgba(255,165,100,.34)'],[1,'rgba(255,165,100,0)']]);g.beginPath();g.moveTo(a,y1+12);g.lineTo(b,y1+12);g.lineTo(b+(b-540)*.8,HH);g.lineTo(a+(a-540)*.8,HH);g.closePath();g.fill();}g.restore();
  // длинная тень к нам
  g.save();g.globalAlpha=.6;g.filter='blur(7px)';g.fillStyle='#000';g.beginPath();g.moveTo(395,1618);g.lineTo(470,1618);g.lineTo(600,HH);g.lineTo(250,HH);g.closePath();g.fill();g.restore();
  MAN.draw(g,432,1620,620,{who:'chief',view:'side',L:F10LO,shadow:.6,refl:.1});
  // стол и зелёная лампа на переднем плане справа
  g.fillStyle=LG(g,0,1560,0,HH,[[0,'#3a2216'],[.06,'#1a0f0a'],[1,'#080504']]);g.beginPath();g.moveTo(640,1590);g.lineTo(WW,1540);g.lineTo(WW,HH);g.lineTo(560,HH);g.closePath();g.fill();
  g.strokeStyle='rgba(255,180,110,.35)';g.lineWidth=3;g.beginPath();g.moveTo(640,1590);g.lineTo(WW,1540);g.stroke();
  pool(g,880,1600,260,60,'#ffcf80',.55);
  g.fillStyle='#b88a3a';g.fillRect(872,1470,12,110);g.fillStyle=LG(g,820,0,940,0,[[0,'#6a4a1a'],[.5,'#d8b060'],[1,'#5a3a12']]);RR(g,810,1572,140,22,8);g.fill();
  g.fillStyle=LG(g,760,1420,760,1490,[[0,'#2f8a52'],[1,'#0d3a20']]);g.beginPath();g.moveTo(770,1488);g.lineTo(800,1418);g.lineTo(960,1418);g.lineTo(990,1488);g.closePath();g.fill();
  g.fillStyle='rgba(180,255,200,.35)';g.fillRect(800,1424,160,6);g.save();g.globalCompositeOperation='screen';glowDot(g,880,1500,260,'#ffd28a',.6);glowDot(g,880,1430,160,'#7dffb0',.25);g.restore();
  g.restore();reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ff9a50','#2a2346',.18,.78);}

/* ---------- посёлок «Рай миллионеров»: пролёт на закате; o.x — рентген, под домами бочки ---------- */
const F10VIL=(()=>{const Hs=[],Ts=[],Bs=[],Cs=[],r=rng(31);
  for(const sd of [-1,1])for(let z=2300;z<13000;z+=780+300*r()){const w=380+150*r(),d=330+120*r(),h=200+70*r(),x=sd*(560+280*r());Hs.push({x,z,w,d,h,rf:120+40*r(),sd,s:r()});
    if(r()>.25)Ts.push({x:x+sd*(300+160*r()),z:z+320*r(),r:85+55*r()});}
  for(let i=0;i<70;i++)Ts.push({x:(r()<.5?-1:1)*(1400+3600*r()),z:1600+12000*r(),r:110+90*r()});
  for(let i=0;i<90;i++)Bs.push({x:(r()-.5)*3000,z:1800+9000*r(),s:r()});
  for(let i=0;i<5;i++)Cs.push({z:2500+2200*i+600*r(),v:(i%2?-1:1)*(500+300*r()),x:i%2?-60:60});
  return {Hs,Ts,Bs,Cs};})();
function F10barrel(c,cam,b,a){const p=cam.P(b.x,120,b.z);if(p[2]<=3)return;const s=p[3],w=95*s,h=135*s;c.save();c.globalAlpha=a;
  glowDot(c,p[0],p[1],170*s,'#9dff3a',.35);c.fillStyle=LG(c,p[0]-w/2,0,p[0]+w/2,0,[[0,'#6a5c08'],[.45,'#e8d22a'],[1,'#5a4e06']]);c.fillRect(p[0]-w/2,p[1]-h/2,w,h);
  c.fillStyle='#3a3204';c.fillRect(p[0]-w/2,p[1]-h*.18,w,h*.08);c.fillRect(p[0]-w/2,p[1]+h*.18,w,h*.08);c.fillStyle='#f4e65a';c.beginPath();c.ellipse(p[0],p[1]-h/2,w/2,w*.18,0,0,TAU);c.fill();
  c.fillStyle='#14120a';c.beginPath();c.arc(p[0],p[1],w*.2,0,TAU);c.fill();for(let i=0;i<3;i++){const aa=i/3*TAU-Math.PI/2;c.beginPath();c.moveTo(p[0],p[1]);c.arc(p[0],p[1],w*.32,aa-.45,aa+.45);c.closePath();c.fill();}
  c.fillStyle='#e8d22a';c.beginPath();c.arc(p[0],p[1],w*.07,0,TAU);c.fill();c.restore();}
function F10village(c,u,o={}){const xr=o.x||0,tt=o.t??u*4,ez=lp(o.z0??-300,o.z1??2600,u),ey=o.y??-660,E3=[o.ex??0,ey,ez],cam=C3(E3,[o.tx??0,-60,ez+(o.tz??3200)],o.f||1050,o.roll||0),camz=ez;
  const FOG=xr?h3('#0a1c1e'):h3('#c88a6c'),D=7500;
  c.fillStyle=LG(c,0,0,0,HH,[[0,'#1a2346'],[.28,'#3c3466'],[.42,'#b8606a'],[.47,'#ffb070'],[.53,'#6a4040'],[1,'#120c0c']]);c.fillRect(0,0,WW,HH);
  const hz=cam.P(0,0,90000)[1];
  glowDot(c,560,hz-10,1000,'#ffb066',.55);glowDot(c,560,hz-10,230,'#ffe6b8',.95);c.fillStyle='#fff3da';c.beginPath();c.arc(560,hz-16,36,0,TAU);c.fill();
  // птицы
  c.strokeStyle='rgba(30,20,30,.85)';c.lineCap='round';for(let i=0;i<7;i++){const bx=(150+i*140+tt*(22+4*i))%1250-80,by=hz-420-90*H1(i*3.1)+20*Math.sin(tt*.6+i),f=Math.sin(tt*8+i*1.7)*10,s=1-.1*i;
    c.lineWidth=4*s;c.beginPath();c.moveTo(bx-18*s,by-f*s);c.quadraticCurveTo(bx-8*s,by-4,bx,by);c.quadraticCurveTo(bx+8*s,by-4,bx+18*s,by-f*s);c.stroke();}
  // дальний лес
  c.fillStyle='#3a2a2c';c.beginPath();c.moveTo(0,hz+6);for(let x=0;x<=WW;x+=24)c.lineTo(x,hz-8-26*H1(x*.11)-10*H1(x*.53));c.lineTo(WW,hz+40);c.lineTo(0,hz+40);c.closePath();c.fill();
  // под землёй — бочки (рентген)
  if(xr>0)for(const b of F10VIL.Bs)F10barrel(c,cam,b,cl(xr*1.5-b.s*.5));
  // земля, дорога, озеро
  c.save();c.globalAlpha=1-.78*xr;
  corridor(c,cam,{z0:camz+30,z1:40000,n:130,xl:-9000,xr:9000,h:1,floor:z=>s3(surf(h3('#1d2618'),h3('#62703f'),.5,z,camz,FOG,D))});
  for(let z=Math.max(camz+30,0);z<16000;z+=380){const f=fogK(z-camz,D);fq(c,cam,[[-120,-1,z],[120,-1,z],[120,-1,z+400],[-120,-1,z+400]],s3(m3(h3('#2a2522'),FOG,f)));
    if(z%1520<380)fq(c,cam,[[-8,-2,z],[8,-2,z],[8,-2,z+200],[-8,-2,z+200]],rgba('#e8d8b8',.5*(1-f)));}
  {const q=fq(c,cam,[[1400,-1,4200],[5400,-1,4200],[5400,-1,9800],[1400,-1,9800]],'#6a4a5a');if(q){c.save();PP(c,q);c.clip();c.fillStyle=LG(c,0,q[2][1],0,q[0][1],[[0,'#e8a070'],[1,'#7a5a7a']]);c.fillRect(0,0,WW,HH);
    for(let i=0;i<40;i++){const gx=lp(q[0][0],q[1][0],H1(i*3.3)),gy=lp(q[2][1],q[0][1],H1(i*7.1)),fl=.5+.5*Math.sin(tt*5+i*2.1);c.fillStyle=`rgba(255,230,190,${.45*fl})`;c.fillRect(gx,gy,10+20*H1(i),2);}c.restore();}}
  c.restore();
  // фонари вдоль дороги
  for(let z=Math.ceil((camz+150)/520)*520;z<12000;z+=520)for(const sd of [-1,1]){const f=1-fogK(z-camz,D),p=cam.P(sd*175,0,z);if(p[2]<=3)continue;pool(c,p[0],p[1],120*p[3],30*p[3],'#ffc880',.35*f);}
  // дома и деревья по глубине
  const items=[];const hs=h=>()=>{const {x,z,w,d,h:hh,rf}=h,x0=x-w/2,x1=x+w/2,z1=z+d,zm=z+d/2,yr=-hh-rf,f=fogK(z-camz,D),M=k=>s3(m3(k,FOG,f*.85));
      c.save();c.globalAlpha=1-.6*xr;
      box3(c,cam,[x0,x1,0,-hh,z,z1],{front:M(h3('#3a2a2c')),left:M(h3(x0>0?'#6a4a3a':'#2e2224')),right:M(h3(x1<0?'#6a4a3a':'#2e2224')),back:M(h3('#2a1e20'))});
      const E0=cam.o;if(E0.x<x0)fq(c,cam,[[x0,-hh,z],[x0,yr,zm],[x0,-hh,z1],[x0,-hh,z1]],M(h3('#5a3e34')));if(E0.x>x1)fq(c,cam,[[x1,-hh,z],[x1,yr,zm],[x1,-hh,z1],[x1,-hh,z1]],M(h3('#5a3e34')));
      fq(c,cam,[[x0-20,yr,zm],[x1+20,yr,zm],[x1+20,-hh+10,z1+20],[x0-20,-hh+10,z1+20]],M(h3('#24181a')));
      const rq=fq(c,cam,[[x0-20,-hh+10,z-20],[x1+20,-hh+10,z-20],[x1+20,yr,zm],[x0-20,yr,zm]],M(h3('#3a2422')));
      if(rq){c.strokeStyle=rgba('#ffb070',.55*(1-f));c.lineWidth=Math.max(1,3*rq[2][3]);c.beginPath();c.moveTo(rq[3][0],rq[3][1]);c.lineTo(rq[2][0],rq[2][1]);c.stroke();}
      const fx=x0>0?x0-1:x1+1,on=k=>H1(x*.01+k*3.7+z*.001)>.25;
      for(let k=0;k<3;k++){const wz=z+60+k*(d-120)/2,col=on(k)?'#ffcf86':'#2a1f20';const q=fq(c,cam,[[fx,-60,wz],[fx,-60,wz+70],[fx,-150,wz+70],[fx,-150,wz]],M(h3(col)));if(q&&on(k))glowDot(c,(q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2,60*q[0][3],'#ffc070',.5*(1-f));}
      for(let k=0;k<2;k++){const wx=x0+w*(.25+k*.5);const q=fq(c,cam,[[wx-40,-60,z-1],[wx+40,-60,z-1],[wx+40,-150,z-1],[wx-40,-150,z-1]],M(h3(on(k+5)?'#ffcf86':'#2a1f20')));if(q&&on(k+5))glowDot(c,(q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2,70*q[0][3],'#ffc070',.45*(1-f));}
      c.restore();
      if(xr>0){const q=pj(cam,[[x0,0,z],[x1,0,z],[x1,-hh,z],[x0,-hh,z]]);if(q){c.save();c.strokeStyle=rgba('#7dfff0',.6*xr);c.lineWidth=1.5;PP(c,q);c.stroke();c.restore();}}};
  const ts=tr=>()=>{const p=cam.P(tr.x,-tr.r*1.5,tr.z),b=cam.P(tr.x,0,tr.z);if(p[2]<=3)return;const R=tr.r*p[3],f=fogK(tr.z-camz,D);c.save();c.globalAlpha=1-.6*xr;
      c.strokeStyle=s3(m3(h3('#1c1410'),FOG,f*.8));c.lineWidth=Math.max(1,R*.18);c.beginPath();c.moveTo(b[0],b[1]);c.lineTo(p[0],p[1]);c.stroke();
      c.fillStyle=s3(m3(h3('#1f2a18'),FOG,f*.8));c.beginPath();c.arc(p[0],p[1],R,0,TAU);c.fill();
      c.strokeStyle=rgba('#ffb070',.5*(1-f));c.lineWidth=Math.max(1,R*.12);c.beginPath();c.arc(p[0],p[1],R*.92,Math.PI*1.15,Math.PI*1.85);c.stroke();c.restore();};
  for(const h of F10VIL.Hs)if(h.z>camz+60&&h.z<camz+15000)items.push([h.z,hs(h)]);
  for(const tr of F10VIL.Ts)if(tr.z>camz+60&&tr.z<camz+15000)items.push([tr.z,ts(tr)]);
  // машины: фары и стоп-сигналы
  for(const car of F10VIL.Cs){const z=car.z+car.v*tt;if(z<camz+80||z>camz+14000)continue;items.push([z,()=>{const f=1-fogK(z-camz,D);box3(c,cam,[car.x-60,car.x+60,0,-70,z,z+220],{top:'#14141a',front:'#18181e',left:'#101014',right:'#101014',back:'#18181e'});
    for(const sx of [-40,40]){const lz=car.v<0?z:z+220,col=car.v<0?'#fff6e0':'#ff2a2a';glow3(c,cam,[car.x+sx,-45,lz],car.v<0?90:50,col,.9*f);}}]);}
  // ворота посёлка
  const gz=o.gate??1700;if(gz>0&&gz>camz+60)items.push([gz,()=>{for(const sx of [-280,280])box3(c,cam,[sx-28,sx+28,0,-470,gz-28,gz+28],{front:'#2a2020',left:'#3a2c28',right:'#3a2c28',top:'#4a3a32'});
    box3(c,cam,[-320,320,-470,-500,gz-24,gz+24],{front:'#1e1818',top:'#3a2c28'});texPlane(c,cam,K7.mqPlaque(),[-300,-610,gz-26],[600,0,0],[0,120,0],6,2);
    for(const sx of [-280,280])glow3(c,cam,[sx,-520,gz-30],70,'#ffd28a',.9);}]);
  items.sort((a,b)=>b[0]-a[0]);for(const it of items)it[1]();
  // лампы фонарей поверх
  for(let z=Math.ceil((camz+150)/520)*520;z<12000;z+=520)for(const sd of [-1,1]){const f=1-fogK(z-camz,D);ln3(c,cam,[sd*175,0,z],[sd*175,-230,z],rgba('#1a1414',f),6);glow3(c,cam,[sd*175,-235,z],80,'#ffd090',.8*f);}
  haze3(c,cam,camz+2600,-120,.12,'#ffc9a0',8,5,tt);
  if(xr>0){c.save();c.globalCompositeOperation='screen';c.fillStyle=rgba('#2affc8',.08*xr);c.fillRect(0,0,WW,HH);const sy=(tt*260)%HH;c.fillStyle=LG(c,0,sy-60,0,sy+60,[[0,'rgba(120,255,220,0)'],[.5,`rgba(140,255,230,${.35*xr})`],[1,'rgba(120,255,220,0)']]);c.fillRect(0,sy-60,WW,120);
    c.globalAlpha=.06*xr;c.fillStyle='#bfffee';for(let y=0;y<HH;y+=6)c.fillRect(0,y,WW,1.5);c.restore();}
  punch(c,1.08,1.08);lightBloom(c,.32);}

/* ---------- ночное окно над Сити: люди со спины на фоне города ---------- */
const F10LN={d:[0,-1],rim:'#a8c8ff',ra:.95,rw:6,back:true,ka:.1,sa:.92,tint:['#0e1630',.35]};
function F10nightWin(c,t,u,o={}){const g=BUF[2];reset(g);const push=E.ioS(cl(u/4));g.save();g.translate(520,1250);g.scale(1+.05*push,1+.05*push);g.translate(-520,-1250);
  P11.far(g,t,{k:0});g.fillStyle='rgba(4,6,14,.25)';g.fillRect(0,0,WW,HH);
  g.fillStyle='#04050a';g.fillRect(0,0,WW,130);for(const x of [130,540,950]){g.fillStyle='#05060b';g.fillRect(x-12,130,24,1460);g.fillStyle='rgba(150,190,255,.25)';g.fillRect(x+9,130,2,1460);}
  g.fillStyle=LG(g,0,1580,0,HH,[[0,'#151a26'],[.2,'#0a0c12'],[1,'#030305']]);g.fillRect(0,1580,WW,HH-1580);g.fillStyle='#030406';g.fillRect(0,1570,WW,14);
  g.save();g.globalCompositeOperation='screen';g.fillStyle=LG(g,0,1584,0,1920,[[0,'rgba(120,150,220,.25)'],[1,'rgba(120,150,220,0)']]);g.fillRect(0,1584,WW,340);g.restore();
  const P=o.who||[['max',400],['vadim',650]];for(const [w,x] of P)MAN.draw(g,x,1720,540,{who:w,view:'back',L:F10LN,shadow:.5,refl:.18});
  g.restore();reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ff9a50','#1a2650',.14,.8);}

/* ---------- улица: ночь / дождь с мигалками / серый рассвет; человек в кадре ---------- */
function F10street(c,t,o={}){const md=o.md||'night',cz=o.cz??0,E3=o.E||[0,-160,cz],cam=C3(E3,o.T||[0,-150,cz+1500],o.f||1100),camz=E3[2];
  const dawn=md==='dawn',FOG=h3(dawn?'#7a8494':md==='rain'?'#0b1224':'#140f1c'),D=dawn?2400:3000,LZ=[];for(let z=300;z<9000;z+=640)LZ.push(z);const lamp=z=>lampSum(z,LZ,160)*(dawn?.35:1);
  c.fillStyle=LG(c,0,0,0,HH,dawn?[[0,'#3a4458'],[.5,'#8d97a6'],[.62,'#c9b8a8'],[1,'#2a2c32']]:[[0,'#04060c'],[.5,'#0e1426'],[1,'#05060a']]);c.fillRect(0,0,WW,HH);
  const wall=(base,lit)=>z=>s3(surf(h3(base),h3(lit),.06+.35*lamp(z),z,camz,FOG,D));
  corridor(c,cam,{z0:camz+20,z1:9000,n:110,xl:-760,xr:760,h:2400,floor:z=>s3(surf(h3(dawn?'#3a3c42':'#07080c'),h3(dawn?'#7a7c84':'#3a3440'),.1+.5*lamp(z),z,camz,FOG,D)),wallL:wall(dawn?'#4a4c56':'#141018','#5a4a46'),wallR:wall(dawn?'#44464e':'#120f16','#4e4440'),end:s3(FOG)});
  // тротуары
  for(const sd of [-1,1]){const x0=sd*520;fq(c,cam,[[x0,-14,camz+20],[x0,-14,9000],[x0+sd*240,-14,9000],[x0+sd*240,-14,camz+20]],s3(m3(h3(dawn?'#55575e':'#100e14'),FOG,.3)));}
  // витрины и окна
  for(const sd of [-1,1])for(let z=200;z<8000;z+=420){const X=sd*759,f=1-fogK(z-camz,D);if(z<camz)continue;const on=H1(z*.01+sd)>.4;
    if(!dawn||on)fq(c,cam,[[X,-40,z],[X,-40,z+300],[X,-300,z+300],[X,-300,z]],s3(m3(h3(on?(H1(z+sd)>.5?'#ffcf96':'#ff9ec8'):'#1a1620'),FOG,(1-f)*.7+(dawn?.4:0)),dawn?.5:1));
    for(let wy=-480;wy>-2000;wy-=330)if(H1(z*.07+wy*.13+sd*3)>.55)fq(c,cam,[[X,wy,z+60],[X,wy,z+200],[X,wy-160,z+200],[X,wy-160,z+60]],s3(m3(h3(dawn?'#9aa0aa':'#ffc27a'),FOG,(1-f)*.8),dawn?.4:.9));
    if(on&&!dawn)refl3(c,cam,[X-sd*120,-170,z+150],200,H1(z+sd)>.5?'#ffcf96':'#ff9ec8',.25*f,4);}
  // фонари
  for(let i=LZ.length-1;i>=0;i--){const z=LZ[i];if(z<camz+40)continue;const f=1-fogK(z-camz,D);for(const sd of [-1,1]){const x=sd*600;ln3(c,cam,[x,0,z],[x,-620,z],rgba('#16141c',f),14);
    if(!dawn){glow3(c,cam,[x-sd*90,-640,z],380,'#ffb35c',.4*f);glow3(c,cam,[x-sd*90,-640,z],50,'#fff0d0',.95*f);refl3(c,cam,[x-sd*90,-640,z],220,'#ffb35c',.4*f,3.4);}else glow3(c,cam,[x-sd*90,-640,z],40,'#ffe9c0',.35*f);}}
  if(o.truck){const z=o.truck,blink=Math.sin(t*9)>0?1:.25;glow3(c,cam,[-120,-260,z],260,'#ff8a1e',.55*blink);glow3(c,cam,[-120,-260,z],50,'#ffd090',.9*blink);refl3(c,cam,[-120,-260,z],180,'#ff8a1e',.35*blink,3);}
  // человек
  if(o.man){const m=o.man,p=cam.P(m.x,0,m.z);if(p[2]>3){const L=m.L||(dawn?{d:[0,-1],rim:'#ffe1c0',ra:.7,rw:5,back:true,ka:.18,sa:.8,tint:['#3a4050',.3]}:{d:[0,-1],rim:'#ffc890',ra:.95,rw:6,back:true,ka:.12,sa:.9,tint:['#140f1c',.35]});
    MAN.draw(c,p[0],p[1],180*p[3],{who:m.who,view:m.view||'back',walk:m.walk,flip:m.flip,L,shadow:.5,refl:dawn?.15:.32});}}
  if(md==='rain'){const ph=(t*2.2)%1,blue=ph<.5,cA=blue?'#2a6cff':'#ff2a3a',ka=.55+.45*Math.sin(t*25);c.save();c.globalCompositeOperation='screen';
    glowDot(c,blue?160:920,980,900,cA,.45*ka);c.restore();refl3(c,cam,[blue?-500:500,-300,900],600,cA,.5*ka,3.5);rain(c,t,.7,{n:260});}
  if(o.fogA)haze3(c,cam,camz+1400,-200,o.fogA,dawn?'#d8dde4':'#a8b0d0',8,4,t);
  punch(c,1.08,1.05);lightBloom(c,dawn?.18:.34);}

/* ---------- бар «Квартал 44»: Юля и Макс друг напротив друга, розовый неон ---------- */
const F10LB={d:[0,-1],rim:'#ff7ac0',ra:1,rw:7,back:true,ka:.12,sa:.9,tint:['#2a0f22',.35]};
function F10bar(c,t,u){const g=BUF[2];reset(g);const push=E.ioS(cl(u/3.4));g.save();g.translate(540,1250);g.scale(1+.06*push,1+.06*push);g.translate(-540,-1250);
  g.fillStyle=LG(g,0,0,0,HH,[[0,'#12060f'],[.5,'#1e0a18'],[1,'#07030a']]);g.fillRect(0,0,WW,HH);
  g.drawImage(cache('f10barb',WW,HH,(x,w,h)=>{x.filter='blur(10px)';for(let r=0;r<4;r++)for(let i=0;i<14;i++){const bx=20+i*78+(r%2)*36,by=520+r*210;x.fillStyle=['#5a1a3a','#7a4a12','#3a5a2a','#2a3a6a','#8a2a4a'][(i+r*3)%5];RR(x,bx,by,34,150,10);x.fill();RR(x,bx+9,by-40,16,44,5);x.fill();x.fillStyle='rgba(255,210,230,.22)';x.fillRect(bx+6,by+12,5,120);}
    x.filter='none';x.globalCompositeOperation='screen';x.drawImage(bokeh('f10bk',w,1300,34,['#ff4fb0','#ffb060','#ffffff','#b07aff'],18,90,41,0),0,250);}),0,0);
  const fl=H1(Math.floor(t*12))>.93?.35:1;K7.neonText(g,'КВАРТАЛ 44',540,330,{font:'700 118px Osw',col:'#ff3d9a',lw:7,on:fl,ls:10});
  g.save();g.globalCompositeOperation='screen';glowDot(g,540,330,620,'#ff3d9a',.3*fl);g.restore();
  MAN.draw(g,320,1930,880,{who:'max',view:'side',L:F10LB,shadow:0});MAN.draw(g,770,1930,880,{who:'yulia',view:'side',flip:true,L:F10LB,shadow:0});
  // стойка спереди закрывает ноги
  g.fillStyle=LG(g,0,1470,0,HH,[[0,'#3a1028'],[.05,'#1a0812'],[1,'#060205']]);g.fillRect(0,1470,WW,HH-1470);g.fillStyle='rgba(255,120,190,.55)';g.fillRect(0,1468,WW,4);
  for(const x of [470,610]){g.fillStyle='rgba(255,220,235,.16)';RR(g,x-22,1380,44,90,8);g.fill();g.fillStyle='rgba(255,170,90,.55)';g.fillRect(x-20,1430,40,38);g.strokeStyle='rgba(255,230,240,.5)';g.lineWidth=2;RR(g,x-22,1380,44,90,8);g.stroke();}
  haze3(g,C3([0,-160,0],[0,-160,1000],1100),900,-250,.08,'#ff9ad0',8,6,t);
  g.restore();reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ff6aa8','#2a1240',.18,.8);}

/* ---------- белый мех крупно, по нему стекает алая краска ---------- */
let F10FUR=null;function F10furTex(){if(F10FUR)return F10FUR;const cv=mkc(WW,HH),x=cv.getContext('2d');x.fillStyle='#cfc9bf';x.fillRect(0,0,WW,HH);
  for(let i=0;i<6;i++){const y=200+i*320+60*H1(i);x.fillStyle=LG(x,0,y-160,0,y+160,[[0,'rgba(0,0,0,0)'],[.5,'rgba(60,50,40,.25)'],[1,'rgba(0,0,0,0)']]);x.fillRect(0,y-160,WW,320);}
  const r=rng(9);x.lineCap='round';for(let i=0;i<30000;i++){const px=r()*WW,py=r()*HH,a=Math.PI/2+(fbm(px/320,py/320,2)-.5)*2.4+(r()-.5)*.3,L=16+28*r(),v=205+48*r()-40*fbm(px/200,py/200,2);
    x.strokeStyle=`rgba(${v|0},${(v-5)|0},${(v-14)|0},${.3+.45*r()})`;x.lineWidth=1+1.5*r();x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+Math.cos(a)*L*.5+3,py+Math.sin(a)*L*.5,px+Math.cos(a)*L,py+Math.sin(a)*L);x.stroke();}
  x.fillStyle=LG(x,0,0,WW,HH,[[0,'rgba(255,255,255,.18)'],[.6,'rgba(0,0,0,0)'],[1,'rgba(20,14,10,.45)']]);x.fillRect(0,0,WW,HH);return F10FUR=cv;}
function F10fur(c,t,u){const z=1+.05*u;c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(F10furTex(),0,0);c.restore();
  const k=E.outC(cl(u/.35)),col='#b10d18';c.save();reset(c);c.fillStyle=col;
  for(let i=0;i<9;i++){const x=180+i*90+40*H1(i),y=260+80*H1(i*3),R=(120+90*H1(i*5))*k;c.beginPath();for(let j=0;j<=12;j++){const a=j/12*TAU,q=R*(.7+.4*H1(i*7+j));j?c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q*.8):c.moveTo(x+Math.cos(a)*q,y+Math.sin(a)*q*.8);}c.fill();}
  for(let i=0;i<16;i++){const x=150+i*52+20*H1(i*2),y0=330,sp=380+500*H1(i*9),len=Math.max(0,(u-.25-H1(i)*.4))*sp,w=12+14*H1(i*4);if(len<=0)continue;
    c.beginPath();c.moveTo(x-w/2,y0);c.bezierCurveTo(x-w/2+6*Math.sin(i),y0+len*.5,x-w*.35,y0+len*.8,x-w*.3,y0+len);c.arc(x,y0+len,w*.6,Math.PI,0,true);c.bezierCurveTo(x+w*.35,y0+len*.8,x+w/2,y0+len*.5,x+w/2,y0);c.closePath();c.fill();}
  c.globalCompositeOperation='source-atop';c.fillStyle=LG(c,0,200,0,1500,[[0,'rgba(255,110,100,.45)'],[.4,'rgba(255,40,40,.1)'],[1,'rgba(40,0,0,.4)']]);c.fillRect(0,0,WW,HH);c.restore();
  c.save();reset(c);c.globalCompositeOperation='screen';for(let i=0;i<16;i++){const x=150+i*52+20*H1(i*2),len=Math.max(0,(u-.25-H1(i)*.4))*(380+500*H1(i*9));if(len>30){c.fillStyle='rgba(255,200,190,.35)';c.beginPath();c.ellipse(x-3,330+len-4,3,5,0,0,TAU);c.fill();}}c.restore();
  vignette(c,.75);}
