// ---------------- v12: первые 40 с по сценарию 10.2 (стиль v12) ----------------
// правило кадра: размытый передний план · в фокусе герой/вещь · глубина из повторов · воздух; камера всегда едет
const VL=[
  [0.00,'pov','МУСОРОВОЗ · МОСКВА','Ты открываешь глаза в кузове мусоровоза —',null,1600],
  [1.96,'truck','МУСОРОВОЗ · МОСКВА','и на тебя ползёт *пресс.*','cut',1600],
  [4.09,'ear','МУСОРОВОЗ · МОСКВА','Ты кричишь в трубку: «Помогите! *Давит!*»','cut',1640],
  [5.92,'call','МУСОРОВОЗ · МОСКВА','а тебе: «Дышите *глубже*».','cut',1640],
  [7.93,'items','МУСОРОВОЗ · МОСКВА','Ни *работы,* ни лучшего *друга,* ни *денег.*','cut',1640],
  [10.49,'rewind','','А ведь ещё *недавно…*','cut',1640],
  [12.50,'meet','БАНК «МЕГАПОЛИС» · 09:14','Ты открываешь глаза — а все вокруг','flash',1660],
  [14.37,'notif','БАНК «МЕГАПОЛИС» · 09:15','уже чего-то от тебя *хотят.*','cut',1660],
  [16.42,'tower','МОСКВА-СИТИ','Тебе *двадцать* *девять,*','whip',1640],
  [17.61,'zeros','МОСКВА-СИТИ','доход — пять *нулей* в евро.','cut',1640],
  [18.98,'boss','КАБИНЕТ ШЕФА · 19:05','*Шеф* хочет твою подпись: последний кредит перед *пенсией,*','whip',1660],
  [21.40,'paradise','ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»','посёлок «*Рай* *миллионеров*».','zoom',1660],
  [23.82,'sign','КАБИНЕТ ШЕФА · 19:06','Ты подписываешь не *глядя.*','cut',1680],
  [25.58,'tverskaya','ТВЕРСКАЯ · 23:40','Друг *Миша* хочет твои деньги:','whip',1640],
  [26.92,'misha','КЛУБ MISHA · СТРОЙКА','до открытия клуба *месяц,*','cut',1640],
  [28.26,'full','КЛУБ MISHA · СТРОЙКА','а в кассе *дыра*','cut',1640],
  [29.60,'hole','КЛУБ MISHA · СТРОЙКА','в шестьсот тысяч *долларов.*','cut',1640],
  [31.12,'vip','КЛУБ MISHA · VIP','Лучший друг *Вадим* хочет того же, что и ты, —','flash',300],
  [33.39,'transfer','КЛУБ MISHA · VIP','и вы вкладываете по *триста* тысяч.','whipv',1700],
  [35.84,'trio','МОСКВА · НОЧЬ','Все чего-то *хотят,*','flash',300],
  [37.18,'pay','БАР VELVET · 01:20','и ты за всё платишь не *глядя.*','whip',300],
  [38.70,'paint','','','cut',0],
  [39.80,'end','','','cut',0]];
const VW=[];{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюяaeiouy]/gi)||[]).length);
  for(let i=0;i<VL.length-1;i++){const [t0,,,ph]=VL[i],t1=VL[i+1][0];if(!ph)continue;const ws=ph.split(' ').map(w=>({t:w.replace(/\*/g,''),acc:/\*/.test(w),s:syl(w)}));
    const a=t0+.08,b=t1-.12,S=ws.reduce((q,w)=>q+w.s+.6,0);let x=a;for(const w of ws){const d=(b-a)*(w.s+.6)/S;VW.push({...w,a:x,b:x+d,shot:i});x+=d;}}}
const VCH=[];{let cur=[];for(let i=0;i<VW.length;i++){const w=VW[i];cur.push(w);const nx=VW[i+1];if(!nx||nx.shot!==w.shot||cur.length>=3||/[,:—]$/.test(w.t)){VCH.push(cur);cur=[];}}}
const vT=(i,pre)=>{const w=VW.find(w=>w.shot===i&&w.t.toLowerCase().replace(/[«»,.…—]/g,'').startsWith(pre));return w?w.a:VL[i][0];};
// ---- общие приёмы ----
function blurDraw(c,draw,px){const b=fbuf('bl');const x=b.getContext('2d');draw(x);c.save();reset(c);c.filter=`blur(${px}px)`;c.drawImage(b,0,0);c.restore();}
function dust(c,t,n,col,seed=1,area=[0,0,W,H]){c.save();reset(c);const r=rng(seed);for(let i=0;i<n;i++){const x0=r()*area[2]+area[0],y0=r()*area[3]+area[1],sp=10+r()*30,ph=r()*TAU;
  const x=x0+Math.sin(t*.7+ph)*14,y=(y0+t*sp)%area[3]+area[1],s=1+r()*2.6;c.globalAlpha=.25+.5*r();c.fillStyle=col;c.beginPath();c.arc(x,y,s,0,TAU);c.fill();}c.restore();}
function lids(c,k){if(k<=0)return;c.save();reset(c);const h=H*.52*k;c.fillStyle='#000';
  c.beginPath();c.moveTo(0,0);c.lineTo(W,0);c.lineTo(W,h);c.quadraticCurveTo(W/2,h+140*k,0,h);c.closePath();c.fill();
  c.beginPath();c.moveTo(0,H);c.lineTo(W,H);c.lineTo(W,H-h);c.quadraticCurveTo(W/2,H-h-140*k,0,H-h);c.closePath();c.fill();c.restore();}
function bags(c,t,y0,seed,dark){const r=rng(seed);for(let i=0;i<16;i++){const x=r()*W*1.2-W*.1,y=y0+r()*260,w=180+r()*240,h=120+r()*120,a=(r()-.5)*.5;
  c.save();c.translate(x,y);c.rotate(a);c.fillStyle=dark?'#0b0c0f':['#17191e','#1c1f25','#14161a'][i%3];c.beginPath();c.moveTo(-w/2,0);c.lineTo(-w*.3,-h*.8);c.lineTo(w*.05,-h);c.lineTo(w*.4,-h*.7);c.lineTo(w/2,-h*.1);c.lineTo(w*.2,h*.25);c.lineTo(-w*.35,h*.2);c.closePath();c.fill();
  if(!dark){c.strokeStyle='rgba(255,170,90,.18)';c.lineWidth=3;c.beginPath();c.moveTo(-w*.3,-h*.8);c.lineTo(w*.05,-h);c.lineTo(w*.4,-h*.7);c.stroke();
    c.strokeStyle='rgba(0,0,0,.5)';c.lineWidth=4;c.beginPath();c.moveTo(-w*.1,-h*.6);c.lineTo(w*.05,h*.1);c.stroke();}c.restore();}}
// iPhone 4S: чёрная лицевая сторона, стальной ободок, кнопка «Домой»
function phone4s(c,cx,cy,w,ang,screen){const h=w*1.9;c.save();c.translate(cx,cy);c.rotate(ang);
  c.fillStyle='#9aa0a8';rr(c,-w/2-6,-h/2-6,w+12,h+12,w*.16);c.fill();c.fillStyle='#0a0b0d';rr(c,-w/2,-h/2,w,h,w*.14);c.fill();
  const sw=w*.86,sh=w*1.3,sx=-sw/2,sy=-sh/2-w*.02;c.fillStyle='#000';c.fillRect(sx,sy,sw,sh);c.save();c.beginPath();c.rect(sx,sy,sw,sh);c.clip();c.translate(sx,sy);screen&&screen(c,sw,sh);c.restore();
  c.strokeStyle='#2a2c31';c.lineWidth=w*.012;c.beginPath();c.arc(0,h/2-w*.17,w*.075,0,TAU);c.stroke();c.fillStyle='#1c1e22';rr(c,-w*.09,-h/2+w*.13,w*.18,w*.025,4);c.fill();
  c.fillStyle='rgba(255,255,255,.05)';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w*.2,-h/2);c.lineTo(-w/2,h*.15);c.closePath();c.fill();c.restore();}
function callUI(name,sub,t,red){return(c,w,h)=>{c.fillStyle=lg(c,0,0,0,h,[[0,'#2b2f38'],[1,'#0d0f13']]);c.fillRect(0,0,w,h);
  txt(c,name,w/2,h*.16,{font:`700 ${w*.11|0}px Man`,fill:'#fff'});txt(c,sub,w/2,h*.25,{font:`600 ${w*.055|0}px Man`,fill:'rgba(255,255,255,.65)'});
  for(let i=0;i<26;i++){const a=Math.abs(Math.sin(t*11+i*1.7))*(.3+.7*Math.abs(Math.sin(t*3+i*.4)))*(red?1:.45);c.fillStyle=red?'#ff4a4a':'#7fd3ff';const bw=w*.026;c.fillRect(w*.12+i*bw*1.45,h*.48-a*h*.14,bw,a*h*.28);}
  c.fillStyle='#c62828';rr(c,w*.12,h*.8,w*.76,h*.11,h*.03);c.fill();txt(c,'Завершить',w/2,h*.855,{font:`700 ${w*.06|0}px Man`,fill:'#fff'});};}
// утреннее Сити: башни силуэтами слоями, окна рядами
function cityMorning(c,t,horizon,par){c.save();reset(c);c.fillStyle=lg(c,0,0,0,horizon,[[0,'#9fb7cc'],[.6,'#e9d2b4'],[1,'#f3c99a']]);c.fillRect(0,0,W,H);
  const sun=c.createRadialGradient(W*.62,horizon-60,10,W*.62,horizon-60,520);sun.addColorStop(0,'rgba(255,236,200,.95)');sun.addColorStop(1,'rgba(255,236,200,0)');c.fillStyle=sun;c.fillRect(0,0,W,H);
  const r=rng(7);for(const[L,col,hk]of[[0,'rgba(120,138,160,.55)',.5],[1,'rgba(70,86,108,.8)',.75],[2,'#2b3442',1]]){const off=(par||0)*(L+1)*20;
    for(let i=0;i<9;i++){const x=i*150-60+off+r()*40,w=70+r()*90,h=(260+r()*620)*hk;c.fillStyle=col;c.fillRect(x,horizon-h,w,h+400);
      if(L===2){c.fillStyle='rgba(255,226,170,.22)';for(let y=horizon-h+20;y<horizon;y+=26)for(let xx=x+8;xx<x+w-8;xx+=16)if(r()<.5)c.fillRect(xx,y,8,12);}
      if(L===2&&i%3===1){c.fillStyle=col;c.beginPath();c.moveTo(x,horizon-h);c.lineTo(x+w/2,horizon-h-90);c.lineTo(x+w,horizon-h);c.fill();}}}
  c.restore();}
// перспектива: точка схода
const pv=(vx,vy)=>(x,y,z)=>[vx+(x-vx)/z,vy+(y-vy)/z];
// ---- кадры ----
function vPov(u,T){const c=G2;c.save();reset(c);c.fillStyle='#07080a';c.fillRect(0,0,W,H);
  const sh=Math.sin(T*38)*3*(u>1?1:u);c.translate(sh,Math.cos(T*31)*2);
  // плита пресса сверху: матовая сталь, рёбра поперёк, ползёт вниз
  const y1=520+u*90;c.fillStyle=lg(c,0,0,0,y1,[[0,'#3a3e45'],[1,'#585d66']]);c.beginPath();c.moveTo(-60,-60);c.lineTo(W+60,-60);c.lineTo(W+60,y1-40);c.lineTo(-60,y1+30);c.closePath();c.fill();
  for(let k=0;k<6;k++){const y=60+k*((y1-60)/6);c.fillStyle='rgba(0,0,0,.45)';c.fillRect(-60,y,W+120,22);c.fillStyle='rgba(255,255,255,.07)';c.fillRect(-60,y+22,W+120,5);}
  c.fillStyle='#f2b13a';for(let x=-60;x<W+60;x+=70){c.beginPath();c.moveTo(x,y1-38+(x+60)/(W+120)*-70+0);c.lineTo(x+35,y1-38-(x+95)/(W+120)*70);c.lineTo(x+60,y1-8-(x+120)/(W+120)*70);c.lineTo(x+25,y1-8-(x+85)/(W+120)*70);c.closePath();c.fill();}
  // щель света
  const g=c.createLinearGradient(0,y1+10,0,y1+120);g.addColorStop(0,'rgba(255,214,160,.9)');g.addColorStop(1,'rgba(255,214,160,0)');c.fillStyle=g;c.fillRect(-60,y1,W+120,140);
  c.restore();dust(c,T,70,'rgba(255,220,170,.8)',3,[0,y1-40,W,600]);
  blurDraw(c,x=>{bags(x,T,H*.86,11,true);},14);
  lids(c,u<.2?1:1-fe((u-.2)/1.1)*.92);
  if(u<1.6){c.save();reset(c);c.globalAlpha=.6*(1-u/1.6);c.filter='blur(18px)';c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}}
// человек в отдельном холсте, повёрнутый (лежит)
function lyingMax(c,T,ax,ay,ang,S,o={}){const b=fbuf('ly');const ch=CHS.max;
  drawTo(b,()=>{const R=build(ch,pStand(ch,0,T,{look:-8,P:{an:{a1:6,e:14},af:{a1:-6,e:16},tl:2}}));CAM={S,ox:W/2,oy:H/2+R.Jw[2][1]*S,cx:0};setCam();drawPerson(R,{blink:o.blink||0});});
  c.save();reset(c);c.translate(ax,ay);c.rotate(ang);c.drawImage(b,-W/2,-H/2);c.restore();}
function vTruck(u,T){const c=G2;c.save();reset(c);const sh=Math.sin(T*40)*2;c.translate(sh,0);
  c.fillStyle=lg(c,0,0,0,H,[[0,'#16181c'],[1,'#0b0c0e']]);c.fillRect(-10,0,W+20,H);
  const P=pv(600,820);for(let z=1;z<9;z+=.7){const a=P(-200,200,z),b=P(1400,1700,z);c.strokeStyle=`rgba(80,86,96,${.7/z})`;c.lineWidth=18/z;c.strokeRect(a[0],a[1],b[0]-a[0],b[1]-a[1]);}   // рёбра кузова уходят вглубь
  const fl=(T%1.1)<.5;c.fillStyle=fl?'rgba(255,140,40,.16)':'rgba(255,140,40,.05)';c.fillRect(0,0,W,H);
  const px=W*.98-u*120;c.fillStyle='#3a3e45';c.fillRect(px,-40,420,H+80);c.fillStyle='rgba(0,0,0,.4)';for(let y=60;y<H;y+=180)c.fillRect(px,y,420,20);   // плита пресса справа
  c.fillStyle='#f2b13a';for(let y=-40;y<H;y+=90){c.beginPath();c.moveTo(px,y);c.lineTo(px+40,y+45);c.lineTo(px+40,y+90);c.lineTo(px,y+45);c.closePath();c.fill();}
  c.restore();bags(c,T,1250,21,false);lyingMax(c,T,500,1180,Math.PI/2-.06,215);bags(c,T,1500,5,false);
  dust(c,T,50,'rgba(255,190,120,.7)',8);blurDraw(c,x=>{x.fillStyle='#050506';x.fillRect(-30,0,120,H);x.fillRect(0,H-90,W,90);},16);}
function vEar(u,T){const c=G2;c.save();reset(c);c.fillStyle='#0b0c0f';c.fillRect(0,0,W,H);c.restore();
  const b=fbuf('ear');const ch=CHS.max;
  drawTo(b,()=>{const R=build(ch,pStand(ch,0,T,{look:-2}));const S=1050,hy=R.JA[1]-.05,hx=R.JA[0]-.12;CAM={S,ox:W*.5-hx*S,oy:H*.44+hy*S,cx:hx};setCam();
    drawPerson(R,{blink:0});
    // телефон у уха, кисть держит, локоть — за кадром
    const e=gPt(R,[.28,.45]),q=pix(e),s=CAM.S;const g=G2;
    g.save();g.translate(q[0],q[1]);g.rotate(.32);g.fillStyle='#9aa0a8';rr(g,-.075*s,-.2*s,.15*s,.4*s,.02*s);g.fill();g.fillStyle='#0a0b0d';rr(g,-.07*s,-.195*s,.14*s,.39*s,.018*s);g.fill();
    g.fillStyle='rgba(120,190,255,.35)';g.fillRect(-.066*s,-.15*s,.012*s,.3*s);
    const sk=D.C.skin;for(let k=0;k<4;k++){g.fillStyle=k%2?sk[1]:sk[0];rr(g,.045*s,(-.07+k*.055)*s,.06*s,.045*s,.02*s);g.fill();}   // пальцы за телефоном, кончики видны
    g.fillStyle=sk[0];rr(g,-.09*s,.06*s,.05*s,.11*s,.024*s);g.fill();                                                                // большой палец
    g.fillStyle=sk[1];g.beginPath();g.moveTo(-.04*s,.16*s);g.lineTo(.12*s,.14*s);g.lineTo(.26*s,.9*s);g.lineTo(.02*s,.95*s);g.closePath();g.fill();   // запястье уходит за кадр
    g.fillStyle=D.C.shirt[0];g.beginPath();g.moveTo(-.01*s,.4*s);g.lineTo(.17*s,.37*s);g.lineTo(.3*s,1.0*s);g.lineTo(.04*s,1.05*s);g.closePath();g.fill();
    g.fillStyle='#2c3448';g.beginPath();g.moveTo(-.02*s,.48*s);g.lineTo(.21*s,.44*s);g.lineTo(.4*s,1.1*s);g.lineTo(.05*s,1.15*s);g.closePath();g.fill();g.restore();});
  c.save();reset(c);c.translate(W/2,H/2);c.rotate(-.12+.01*Math.sin(T*30));c.translate(-W/2,-H/2);c.drawImage(b,0,0);c.restore();
  c.save();reset(c);const g2=c.createRadialGradient(W*.5,H*.42,40,W*.5,H*.42,700);g2.addColorStop(0,'rgba(120,180,255,.18)');g2.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g2;c.fillRect(0,0,W,H);c.restore();
  blurDraw(c,x=>{bags(x,T,H*1.02,31,true);x.fillStyle='rgba(0,0,0,.9)';x.fillRect(0,0,W,140);},18);}
function vCall(u,T){const c=G2;c.save();reset(c);c.fillStyle='#08090b';c.fillRect(0,0,W,H);c.restore();blurDraw(c,x=>bags(x,T,H*.9,4,true),10);
  phone4s(c,540,880,560,-.05+.02*Math.sin(T*2),callUI('03 · Скорая','00:'+String(40+Math.floor(u)).padStart(2,'0'),T,true));
  c.save();reset(c);c.fillStyle=`rgba(0,0,0,${.15+.35*u/2})`;c.fillRect(0,0,W,H*.2+u*120);c.restore();}
function vItems(u,T){const c=G2;c.save();reset(c);c.fillStyle='#0d0e11';c.fillRect(0,0,W,H);const pan=-u*140;c.translate(pan,0);bags(c,T,1500,41,false);
  const show=k=>T>=vT(4,['работы','друга','денег'][k]);
  if(show(0)){c.save();c.translate(260,820);c.rotate(-.2);c.fillStyle='#f1f1ef';rr(c,-170,-110,340,220,18);c.fill();c.fillStyle='#173b7a';rr(c,-170,-110,340,60,18);c.fill();c.fillRect(-170,-80,340,30);
    txt(c,'МЕГАПОЛИС',0,-78,{font:'800 34px Man',fill:'#fff',ls:4});c.fillStyle='#c9cdd4';c.fillRect(-140,-20,90,110);c.fillStyle='#9aa1ab';for(let i=0;i<3;i++)c.fillRect(-30,-10+i*34,170,14);
    c.strokeStyle='rgba(30,30,30,.7)';c.lineWidth=3;c.beginPath();c.moveTo(-60,-110);c.lineTo(-10,-20);c.lineTo(-40,40);c.lineTo(10,110);c.stroke();c.restore();}
  if(show(1)){c.save();c.translate(640,700);c.rotate(.15);c.fillStyle='#ece8df';c.fillRect(-150,-170,300,330);c.fillStyle='#3b4250';c.fillRect(-130,-150,260,240);
    c.fillStyle='#d9b38f';for(const x of[-50,50]){c.beginPath();c.arc(x,-60,34,0,TAU);c.fill();c.fillStyle='#2b2f39';c.fillRect(x-45,-25,90,110);c.fillStyle='#d9b38f';}
    c.fillStyle='#0d0e11';c.beginPath();c.moveTo(-10,-170);c.lineTo(20,-60);c.lineTo(-5,40);c.lineTo(25,160);c.lineTo(160,160);c.lineTo(160,-170);c.closePath();c.fill();c.restore();}   // фото с другом — оторвано
  if(show(2)){c.save();c.translate(980,980);c.rotate(-.1);c.fillStyle='#3a2a1f';rr(c,-170,-110,340,220,20);c.fill();c.fillStyle='#2b1e16';rr(c,-170,-110,340,90,20);c.fill();
    c.fillStyle='#1a120d';rr(c,-120,-60,240,24,6);c.fill();txt(c,'0 ₽',0,40,{font:'800 54px Man',fill:'rgba(255,255,255,.35)'});c.restore();}
  c.restore();dust(c,T,40,'rgba(255,200,140,.5)',13);blurDraw(c,x=>bags(x,T,H*1.03,51,true),16);}
function vRewind(u,T){const c=G2;const fr=['reanim','platform','clown','neon','sign','city'];const k=Math.min(fr.length-1,Math.floor(u/0.2));const which=u<1.35?fr[k]:'white';
  c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);
  if(which==='reanim'){c.fillStyle='#0f1a1a';c.fillRect(0,0,W,H);c.fillStyle='#d8e6e3';c.fillRect(300,600,480,900);c.fillStyle='#b01818';c.fillRect(330,430,420,120);txt(c,'РЕАНИМАЦИЯ',540,492,{font:'800 52px Man',fill:'#fff'});}
  if(which==='platform'){c.fillStyle='#0b0d14';c.fillRect(0,0,W,H);const P=pv(540,900);for(let z=1;z<10;z+=.6){const p=P(80,1500,z),q=P(1000,1500,z);c.fillStyle=`rgba(255,200,120,${.5/z})`;c.fillRect(p[0],P(0,500,z)[1],30/z,q[1]-P(0,500,z)[1]);}}
  if(which==='clown'){c.fillStyle='#cfe3dc';c.fillRect(0,0,W,H);c.fillStyle='#c4271f';rr(c,200,1150,520,190,90);c.fill();c.fillStyle='#7fb069';c.save();c.translate(700,1350);c.rotate(-.2);c.fillRect(-150,-60,300,120);c.restore();}
  if(which==='neon'){c.fillStyle='#0a0a0e';c.fillRect(0,0,W,H);txt(c,'MISHA',540,900,{font:'800 200px Man',fill:'rgba(0,0,0,0)',sw:12,stroke:'#ff4fa0',shadow:'#ff4fa0',sb:40});}
  if(which==='sign'){c.fillStyle='#ece8df';c.fillRect(0,0,W,H);c.strokeStyle='#1d2b6b';c.lineWidth=10;c.beginPath();for(let i=0;i<40;i++){const s=i/40;c[i?'lineTo':'moveTo'](200+s*680,960-60*Math.sin(s*14));}c.stroke();}
  if(which==='city'){cityMorning(c,T,1100,0);}
  if(which==='white'){c.fillStyle='#fff';c.fillRect(0,0,W,H);}
  c.restore();
  if(which!=='white'){c.save();reset(c);c.globalCompositeOperation='screen';const r=rng(Math.floor(T*30));for(let i=0;i<9;i++){const y=r()*H,h=4+r()*40;c.fillStyle=`rgba(255,255,255,${.06+r()*.18})`;c.fillRect(0,y,W,h);}
    c.globalCompositeOperation='source-over';c.fillStyle='rgba(0,0,0,.25)';for(let y=0;y<H;y+=6)c.fillRect(0,y,W,2);
    txt(c,'◀◀',140,180,{font:'800 70px Man',fill:'rgba(255,255,255,.85)'});c.restore();}}
// переговорная от первого лица: ты во главе стола, шеф и француз — по бокам в профиль
function vMeet(u,T,notif,ul){ul=ul==null?u:ul;const c=G2;cityMorning(c,T,1020,u*.4);c.save();reset(c);
  for(let i=-1;i<9;i++){const x=i*170+(u*12)%170;c.fillStyle='#14171c';c.fillRect(x,0,26,H);}c.fillStyle='#14171c';c.fillRect(0,1000,W,40);   // рамы окон — ритм вертикалей
  c.fillStyle='rgba(255,236,200,.08)';for(let i=0;i<4;i++){c.beginPath();c.moveTo(380+i*120,0);c.lineTo(440+i*120,0);c.lineTo(160+i*260,H);c.lineTo(40+i*260,H);c.closePath();c.fill();}   // лучи
  c.fillStyle='#24201c';c.fillRect(0,1040,W,H-1040);c.restore();
  // шеф слева (отражён, смотрит вправо) и француз справа — сидят у стола
  const sb=CHS.boss,fr=CHS.vadim;const S=260;
  const Rb=build(sb,{hx:0,hy:2.42,tl:-3,hinge:.9,look:4,br:T*TAU/4,fn:[-1.6,sb.AH],ff:[-1.85,sb.AH+FAR.gy],an:{a1:-40,e:70},af:{a1:-30,e:60}});
  CAM={S:260,ox:W*.17,oy:930+Rb.JA[1]*260,cx:0};setCam();mirrorPerson(Rb,{blink:blinkAt(u,[1.2])},W*.2);
  const Rf=build(fr,{hx:0,hy:2.42,tl:2,hinge:.9,look:2,br:T*TAU/4+1,fn:[-1.6,fr.AH],ff:[-1.85,fr.AH+FAR.gy],an:{a1:-40,e:70},af:{a1:-30,e:60}});
  CAM={S:200,ox:W*.8,oy:930+Rf.JA[1]*200,cx:0};setCam();const b=fbuf('fr');drawTo(b,()=>{drawPerson(Rf,{});});c.save();reset(c);c.filter='blur(3px) brightness(.85)';c.drawImage(b,0,0);c.restore();
  // стол в перспективу к окну
  {c.save();reset(c);const P=pv(540,1040);const a=P(-200,2300,1),b=P(1280,2300,1),cc=P(1280,2300,3.4),d=P(-200,2300,3.4);c.fillStyle=lg(c,0,d[1],0,H,[[0,'#2a1d15'],[1,'#3b2a1e']]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(cc[0],cc[1]);c.lineTo(d[0],d[1]);c.closePath();c.fill();
   c.fillStyle='rgba(255,230,190,.12)';c.beginPath();c.moveTo(P(500,1920,1)[0],a[1]);c.lineTo(P(560,1920,1)[0],a[1]);c.lineTo(P(560,1920,3.2)[0],d[1]);c.lineTo(P(500,1920,3.2)[0],d[1]);c.closePath();c.fill();c.restore();}
  // край стола спереди и листы — размыты; бумаги едут к тебе
  blurDraw(c,x=>{x.fillStyle='#1b130e';x.fillRect(-40,H-260,W+80,300);x.fillStyle='#e9e5dc';x.save();x.translate(540,H-190);x.rotate(.06);x.fillRect(-260,-120,520,300);x.restore();},12);
  const n=notif?3:0;for(let k=0;k<n;k++){const t0=.15+k*.4;if(ul<t0)continue;const e=fo((ul-t0)/.25),y=300+k*150;c.save();reset(c);c.globalAlpha=e;c.translate(0,(1-e)*-40);
    c.fillStyle='rgba(28,30,36,.82)';rr(c,170,y,740,120,26);c.fill();c.fillStyle=['#6d7a8e','#d65a3a','#3a7bd5'][k];c.beginPath();c.arc(240,y+60,36,0,TAU);c.fill();
    txt(c,['Ш','М','В'][k],240,y+62,{font:'800 36px Man',fill:'#fff'});txt(c,['Шеф','Миша','Вадим'][k],300,y+42,{font:'700 34px Man',fill:'#fff',align:'left'});
    txt(c,['Зайди ко мне. Договор готов.','Брат, выручай, срочно!','Есть тема. Вечером в VIP.'][k],300,y+86,{font:'500 28px Man',fill:'rgba(255,255,255,.75)',align:'left'});c.restore();}
  if(notif){const p=fo(ul/1.8);for(let k=0;k<3;k++){const e=cl(p*3-k);if(e<=0)continue;c.save();reset(c);c.translate(540,H-120-e*380+k*40);c.rotate(-.05+k*.05);c.scale(.8+.2*e,.8+.2*e);c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-250,-150,500,320);c.fillStyle='#f3f0e8';c.fillRect(-260,-160,520,320);
    c.fillStyle='#bdb7ab';for(let i=0;i<7;i++)c.fillRect(-210,-110+i*36,i%3==2?260:420,12);txt(c,['ДОГОВОР','СМЕТА КЛУБА','ИНВЕСТИЦИИ'][k],0,-135,{font:'800 26px Man',fill:'#333'});c.restore();}}
  dust(c,T,45,'rgba(255,240,210,.7)',17,[0,0,W,1100]);}
function vTower(u,T){const c=G2;const k=fo(u/1.1);c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#b7c9d8'],[1,'#f0cfa6']]);c.fillRect(0,0,W,H);
  const z=lerp(5,1,k);c.translate(540,820);c.scale(z,z);c.translate(-540,-820);
  c.fillStyle='#29323f';c.fillRect(300,-400,480,2600);const r=rng(5);for(let y=-380;y<2200;y+=46)for(let x=316;x<770;x+=38){const lit=(x===468&&y===814);c.fillStyle=lit?'#ffdca0':r()<.3?'rgba(255,220,160,.35)':'rgba(140,170,200,.25)';c.fillRect(x,y,28,34);}
  c.fillStyle='rgba(41,50,63,.9)';c.fillRect(100,300,170,2000);c.fillRect(820,120,200,2200);c.restore();
  if(u<.5){c.save();reset(c);c.globalAlpha=1-u/.5;c.fillStyle='#ffdca0';c.fillRect(0,0,W,H);c.restore();}
  txt(c,'29',540,560,{font:'800 260px Man',fill:'#ffffff',a:fo((u-.25)/.3),shadow:'rgba(0,0,0,.35)',sb:20});txt(c,'ЛЕТ',540,720,{font:'700 54px Man',fill:'#ffd23f',ls:12,a:fo((u-.35)/.3)});}
function vZeros(u,T){const c=G2;c.save();reset(c);c.fillStyle='#11161e';c.fillRect(0,0,W,H);c.restore();blurDraw(c,x=>{cityMorning(x,T,1300,0);},10);
  c.save();reset(c);c.fillStyle='rgba(10,12,18,.55)';c.fillRect(0,0,W,H);c.restore();
  const n=Math.min(5,Math.floor(u/.17));let s='€ ';const dg='▯00000'.split('');txt(c,'€',150,900,{font:'800 150px Man',fill:'#fff'});
  for(let i=0;i<6;i++){const on=i===0?.25:(i<=n?1:.18);txt(c,i===0?'·':'0',290+i*130,900,{font:'800 170px Man',fill:i===0?'#ffd23f':'#fff',a:on});}
  txt(c,'В ГОД',540,1080,{font:'700 54px Man',fill:'#ffd23f',ls:12,a:fo((u-.8)/.3)});}
function vBoss(u,T){const c=G2;shotBoss(u+.3);const sw=vT(10,'пенсией')-VL[10][0];const k=fe((u-sw+.25)/.5);   // фокус с шефа на календарь
  if(k>0){c.save();reset(c);c.globalAlpha=k*.85;c.filter='blur(6px)';c.drawImage(c.canvas,0,0);c.restore();}
  const draw=x=>{x.save();x.translate(250,1460);x.rotate(-.08);x.fillStyle='rgba(0,0,0,.4)';x.fillRect(-170,-210,360,420);x.fillStyle='#f3efe6';x.fillRect(-180,-220,360,420);x.fillStyle='#c8342c';x.fillRect(-180,-220,360,110);
    txt(x,'АПРЕЛЬ',0,-165,{font:'800 44px Man',fill:'#fff',ls:4});txt(x,'30',0,0,{font:'800 150px Man',fill:'#222'});x.strokeStyle='#d0261d';x.lineWidth=8;x.beginPath();x.ellipse(0,0,110,85,-.15,0,TAU);x.stroke();
    txt(x,'ПЕНСИЯ!',10,140,{font:'700 64px Cav',fill:'#d0261d'});x.restore();};
  if(k<1)blurDraw(c,draw,14*(1-k));else{c.save();reset(c);draw(c);c.restore();}}
// «Рай» — генплан, наклонённый в перспективу, облёт камерой, края размыты (tilt-shift)
function vParadise(u,T){const c=G2;const b=fbuf('map');const x=b.getContext('2d');x.setTransform(1,0,0,1,0,0);
  const yaw=lerp(-.45,.12,fe(u/2.4)),pitch=lerp(1.0,.62,fe(u/2.4)),h0=lerp(1700,700,fe(u/2.4)),cz=lerp(-1400,300,fe(u/2.4)),F=900;
  const cs=Math.cos(yaw),sn=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
  const pr=(X,Z)=>{const dx=X*cs-(Z-cz)*sn,dz=X*sn+(Z-cz)*cs,dy=-h0;const yc=dy*cp+dz*sp,zc=-dy*sp+dz*cp;return zc<30?null:[W/2+F*dx/zc,H*.42-F*yc/zc,zc];};
  const poly=(pts,fill,stroke,lw)=>{const q=pts.map(p=>pr(p[0],p[1]));if(q.some(v=>!v))return;x.beginPath();q.forEach((v,i)=>x[i?'lineTo':'moveTo'](v[0],v[1]));x.closePath();if(fill){x.fillStyle=fill;x.fill();}if(stroke){x.strokeStyle=stroke;x.lineWidth=lw;x.stroke();}};
  const line=(pts,col,lw)=>{x.beginPath();let st=false;for(const p of pts){const v=pr(p[0],p[1]);if(!v){st=false;continue;}x[st?'lineTo':'moveTo'](v[0],v[1]);st=true;}x.strokeStyle=col;x.lineWidth=lw;x.stroke();};
  x.fillStyle=lg(x,0,0,0,H,[[0,'#2c2621'],[.3,'#4a3a2c'],[1,'#151617']]);x.fillRect(0,0,W,H);
  poly([[-3000,-2000],[3000,-2000],[3000,5000],[-3000,5000]],'#1b1d20');
  // река вдоль края (без «яичницы» в центре)
  const riv=[];for(let z=-2000;z<=5000;z+=100)riv.push([-1000+200*Math.sin(z/700),z]);poly([...riv,...riv.slice().reverse().map(p=>[p[0]-420,p[1]])],'#1e3440');line(riv,'rgba(255,214,140,.55)',2);
  for(let z=-1800;z<4800;z+=130)for(let k=0;k<3;k++){const v=pr(-1450+200*Math.sin(z/700)+k*70,z+k*40);if(v){x.fillStyle='#22301f';x.beginPath();x.arc(v[0],v[1],Math.max(1.5,900/v[2]*18),0,TAU);x.fill();}}   // полоса леса
  // дороги-кольца и улицы
  const roads=[],lots=[];const AX=k=>z=>-700+k*470+120*Math.sin(z/900+k);   // три аллеи вдоль реки, поперечные улицы, участки между ними
  for(let k=0;k<6;k++){const p=[];for(let z=-600;z<=4200;z+=80)p.push([AX(k)(z),z]);roads.push(p);}
  for(let z=-400;z<=4000;z+=420)roads.push([[AX(0)(z),z],[AX(5)(z),z+60]]);
  for(let k=0;k<5;k++)for(let z=-380;z<3980;z+=210)for(let s2=0;s2<2;s2++){const x0=AX(k)(z)+30+s2*210,w=180,d=170;lots.push([x0,z+20,w,d]);}
  const r=rng(9);lots.forEach(([x0,z0,w,d],a)=>{poly([[x0,z0],[x0+w,z0],[x0+w,z0+d],[x0,z0+d]],'#23262a','rgba(214,180,110,.3)',1);
    poly([[x0+30,z0+30],[x0+w*.55,z0+30],[x0+w*.55,z0+d-40],[x0+30,z0+d-40]],'#3a3c40');if(r()<.55)poly([[x0+w*.62,z0+40],[x0+w*.85,z0+40],[x0+w*.85,z0+d*.55],[x0+w*.62,z0+d*.55]],'#3f8aa0');
    const lit=T>VL[11][0]+.3+a*.006;if(lit&&r()<.6){const v=pr(x0+w*.3,z0+d*.5);if(v){x.fillStyle='rgba(255,210,140,.75)';x.beginPath();x.arc(v[0],v[1],Math.max(1.5,900/v[2]*8),0,TAU);x.fill();}}});
  for(const p of roads)line(p,'rgba(232,196,120,.85)',2.2);
  // ценники участков загораются
  [[AX(0)(900)+150,900],[AX(1)(1700)+150,1700],[AX(2)(600)+150,600]].forEach((p,i)=>{if(u<.9+i*.35)return;const v=pr(p[0],p[1]);if(!v)return;const e=fo((u-.9-i*.35)/.3);x.save();x.globalAlpha=e;
    x.fillStyle='rgba(15,16,18,.85)';rr(x,v[0]-90,v[1]-90,180,56,10);x.fill();x.strokeStyle='#e8c478';x.lineWidth=2;x.stroke();txt(x,['€ 2,4 МЛН','€ 3,1 МЛН','€ 1,9 МЛН'][i],v[0],v[1]-61,{font:'800 26px Man',fill:'#e8c478'});
    x.beginPath();x.moveTo(v[0],v[1]-34);x.lineTo(v[0],v[1]);x.stroke();x.restore();});
  // tilt-shift: размытые верх и низ
  c.save();reset(c);c.filter='blur(9px)';c.drawImage(b,0,0);c.restore();const sh=fbuf('map2');const y=sh.getContext('2d');y.drawImage(b,0,0);y.globalCompositeOperation='destination-in';
  const m=y.createLinearGradient(0,0,0,H);m.addColorStop(0,'rgba(0,0,0,0)');m.addColorStop(.32,'rgba(0,0,0,1)');m.addColorStop(.62,'rgba(0,0,0,1)');m.addColorStop(.9,'rgba(0,0,0,0)');y.fillStyle=m;y.fillRect(0,0,W,H);y.globalCompositeOperation='source-over';
  c.save();reset(c);c.drawImage(sh,0,0);const ss=c.createLinearGradient(0,0,0,H*.4);ss.addColorStop(0,'rgba(255,170,90,.35)');ss.addColorStop(1,'rgba(255,170,90,0)');c.fillStyle=ss;c.fillRect(0,0,W,H*.4);c.restore();
  const e=fo((u-1.4)/.4);if(e>0){c.save();reset(c);c.globalAlpha=e;c.fillStyle='rgba(12,13,15,.7)';rr(c,150,250,780,240,18);c.fill();c.strokeStyle='#e8c478';c.lineWidth=2;c.strokeRect(166,266,748,208);
    txt(c,'ПОСЁЛОК',540,320,{font:'700 40px Man',fill:'#e8d6ac',ls:14});txt(c,'РАЙ МИЛЛИОНЕРОВ',540,410,{font:'800 74px Man',fill:'#e8c478'});c.restore();}}
function vSign(u,T){const c=G2;pSign(u/1.6);const gl=vT(12,'глядя')-VL[12][0];lids(c,fe((u-gl)/.35));}
function vTverskaya(u,T){const c=G2;c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#070a14'],[1,'#151a26']]);c.fillRect(0,0,W,H);
  const P=pv(560,820),s=u*1.6;for(let i=0;i<14;i++){const z=1+((i*.55-s)%7.7+7.7)%7.7;const L=P(-300,-200,z),R=P(1400,-200,z),Lb=P(-300,1600,z),Rb=P(1400,1600,z);
    c.fillStyle=`rgba(30,34,48,${Math.min(1,1.6/z)})`;c.fillRect(L[0]-260/z,L[1],260/z,Lb[1]-L[1]);c.fillRect(R[0],R[1],260/z,Rb[1]-R[1]);
    c.fillStyle=`rgba(255,214,150,${.5/z})`;for(let k=0;k<6;k++){c.fillRect(L[0]-230/z,L[1]+k*260/z+40/z,40/z,90/z);c.fillRect(L[0]-150/z,L[1]+k*260/z+40/z,40/z,90/z);c.fillRect(R[0]+40/z,R[1]+k*260/z+40/z,40/z,90/z);c.fillRect(R[0]+120/z,R[1]+k*260/z+40/z,40/z,90/z);}
    const lp=P(130,1600,z),lt=P(130,500,z);c.fillStyle='#05060a';c.fillRect(lp[0]-6/z,lt[1],12/z,lp[1]-lt[1]);const g=c.createRadialGradient(lt[0],lt[1],1,lt[0],lt[1],180/z);g.addColorStop(0,'rgba(255,220,160,.8)');g.addColorStop(1,'rgba(255,220,160,0)');c.fillStyle=g;c.fillRect(lt[0]-180/z,lt[1]-180/z,360/z,360/z);}
  const road=P(-300,1600,1),rr2=P(1400,1600,1);c.fillStyle='#0d0f15';c.beginPath();c.moveTo(560,820);c.lineTo(rr2[0],H);c.lineTo(road[0],H);c.closePath();c.fill();
  for(let i=0;i<8;i++){const z=1+((i*.9-s*1.4)%7.2+7.2)%7.2,p=P(700,1450,z);c.fillStyle=`rgba(255,80,60,${.8/z})`;c.beginPath();c.arc(p[0],p[1],14/z,0,TAU);c.fill();c.beginPath();c.arc(p[0]+60/z,p[1],14/z,0,TAU);c.fill();}
  const club=P(1150,700,lerp(5,1.6,fe(u/1.3)));txt(c,'MISHA',club[0],club[1],{font:`800 ${60/lerp(5,1.6,fe(u/1.3))*3|0}px Man`,fill:'#ff4fa0',shadow:'#ff4fa0',sb:30});c.restore();
  dust(c,T,90,'rgba(230,236,255,.75)',23);blurDraw(c,x=>{const k=((T*1.6)%1);x.fillStyle='#030305';x.fillRect(W*(1.1-k*1.4),0,70,H);},14);}
function vMisha(u,T){const c=G2;bgClub(T);const ch=CHS.misha,ga=Math.sin(u*TAU/1.1);
  {c.save();reset(c);const P=pv(540,700);for(let z=1.4;z<6;z+=.9){const a=P(120,-100,z),b=P(120,1500,z);c.fillStyle=`rgba(40,42,48,${1.2/z})`;c.fillRect(a[0]-70/z,a[1],140/z,b[1]-a[1]);const a2=P(960,-100,z),b2=P(960,1500,z);c.fillRect(a2[0]-70/z,a2[1],140/z,b2[1]-a2[1]);}c.restore();}
  const R=build(ch,pStand(ch,0,T,{look:4,P:{an:{a1:-38-6*ga,e:62+10*ga},tl:3}}));camOn(R,lerp(330,360,u/1.3),.58,.5,R.Jw[2][1]+.3);drawPerson(R,{blink:blinkAt(u,[.7])});
  dust(c,T,40,'rgba(255,220,170,.6)',29);blurDraw(c,x=>{x.strokeStyle='#08090b';x.lineWidth=60;x.beginPath();x.moveTo(70,0);x.lineTo(70,H);x.moveTo(0,1500);x.lineTo(320,1500);x.stroke();x.fillStyle='rgba(220,226,235,.12)';x.fillRect(820,0,260,H);},16);}
function vFull(u,T){const c=G2;const on=u<1.0;c.save();reset(c);
  if(on){c.fillStyle='#0b0710';c.fillRect(0,0,W,H);const bt=Math.sin(T*TAU*1.8);
    for(let i=0;i<5;i++){const x=150+i*200,a=.5+.5*Math.sin(T*6+i);const g=c.createLinearGradient(x,0,x+(i-2)*120,H);c.fillStyle=`rgba(${i%2?'255,79,160':'90,170,255'},${.12*a})`;c.beginPath();c.moveTo(x-20,0);c.lineTo(x+20,0);c.lineTo(x+(i-2)*160+200,H*.8);c.lineTo(x+(i-2)*160-200,H*.8);c.closePath();c.fill();}
    txt(c,'MISHA',540,420,{font:'800 190px Man',fill:'rgba(0,0,0,0)',sw:10,stroke:'#ff4fa0',ls:14,shadow:'#ff4fa0',sb:40});
    const r=rng(2);for(let row=0;row<7;row++){const y=900+row*70,s=.4+row*.12;for(let i=0;i<26;i++){const x=(i*90+row*45)%(W+90)-45,hb=Math.sin(T*TAU*1.8+i+row)*8*s;c.fillStyle=`rgba(${20+row*4},${14+row*3},${30+row*4},1)`;
      c.beginPath();c.arc(x,y-hb,26*s+10,0,TAU);c.fill();c.fillRect(x-30*s-12,y-hb+10,60*s+24,120);}}   // «ковёр» голов вдаль
    c.translate(0,bt*4);}
  else{c.fillStyle='#121316';c.fillRect(0,0,W,H);const P=pv(540,760);for(let z=1.2;z<6;z+=.8){const a=P(150,-100,z),b=P(150,1600,z);c.fillStyle=`rgba(46,48,54,${1.1/z})`;c.fillRect(a[0]-80/z,a[1],160/z,b[1]-a[1]);const a2=P(930,-100,z),b2=P(930,1600,z);c.fillRect(a2[0]-80/z,a2[1],160/z,b2[1]-a2[1]);}
    txt(c,'MISHA',540,420,{font:'800 190px Man',fill:'rgba(0,0,0,0)',sw:10,stroke:'#2a2026',ls:14});const g=c.createRadialGradient(540,620,4,540,620,300);g.addColorStop(0,'rgba(255,214,150,.45)');g.addColorStop(1,'rgba(255,214,150,0)');c.fillStyle=g;c.fillRect(240,320,600,600);c.fillStyle='#ffe6b8';c.beginPath();c.arc(540,620,12,0,TAU);c.fill();}
  c.restore();if(on){blurDraw(c,x=>{for(let i=0;i<6;i++){const xx=i*210-60+Math.sin(T*4+i)*14;x.fillStyle='#030204';x.beginPath();x.arc(xx,1560,110,0,TAU);x.fill();x.fillRect(xx-150,1640,300,400);}},18);}
  if(Math.abs(u-1.0)<.08){c.save();reset(c);c.fillStyle='rgba(255,255,255,.85)';c.fillRect(0,0,W,H);c.restore();}}
function vHole(u,T){const c=G2;const z=1+Math.pow(Math.max(0,u-.75),2)*9;c.save();reset(c);c.fillStyle='#120708';c.fillRect(0,0,W,H);c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
  const v=Math.round(600000*fo(u/.5)/1000)*1000;txt(c,'−'+fmt(v)+' $',540,900,{font:'800 150px Man',fill:'#ff3b3b',shadow:'rgba(255,40,40,.6)',sb:40});c.restore();
  if(u>1.25){c.save();reset(c);c.globalAlpha=(u-1.25)/.27;c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}}
function vVip(u,T){shot('same',u,2.27,T);}
function vTransfer(u,T){const c=G2;c.save();reset(c);c.fillStyle='#0b0c10';c.fillRect(0,0,W,H);c.restore();blurDraw(c,x=>bgVip.call(null,T),0);c.save();reset(c);c.fillStyle='rgba(8,9,12,.72)';c.fillRect(0,0,W,H);c.restore();
  phone4s(c,540,900,600,.03,(x,w,h)=>{x.fillStyle='#f2f3f5';x.fillRect(0,0,w,h);x.fillStyle='#1f3c74';x.fillRect(0,0,w,h*.13);txt(x,'МЕГАПОЛИС',w/2,h*.065,{font:`800 ${w*.07|0}px Man`,fill:'#fff',ls:3});
    [['Клуб MISHA · от тебя'],['Клуб MISHA · от Вадима']].forEach(([a],i)=>{const e=fo((u-.3-i*.45)/.3);if(e<=0)return;const y=h*.2+i*h*.24;x.save();x.globalAlpha=e;x.translate((1-e)*60,0);
      x.fillStyle='#fff';rr(x,w*.06,y,w*.88,h*.2,14);x.fill();txt(x,a,w*.1,y+h*.06,{font:`600 ${w*.045|0}px Man`,fill:'#555',align:'left'});txt(x,'−300 000 $',w*.1,y+h*.13,{font:`800 ${w*.08|0}px Man`,fill:'#d32f2f',align:'left'});
      x.fillStyle='#2e9d58';x.beginPath();x.arc(w*.86,y+h*.1,w*.04,0,TAU);x.fill();txt(x,'✓',w*.86,y+h*.103,{font:`800 ${w*.05|0}px Man`,fill:'#fff'});x.restore();});});}
function vTrio(u,T){shot('all',u,1.34,T);}
function vPay(u,T){const c=G2;pPay(u/1.52);const gl=vT(20,'глядя')-VL[20][0];c.save();reset(c);for(let i=0;i<5;i++){const e=fo((u-.75-i*.12)/.2);if(e<=0)continue;c.globalAlpha=e;txt(c,['−14 800 ₽','−62 000 ₽','−9 300 ₽','−120 000 ₽','−31 500 ₽'][i],860,700+i*70,{font:'700 40px JBM',fill:'#ff6b6b',align:'right'});}c.restore();lids(c,fe((u-gl)/.3));}
function vPaint(u,T){const c=G2;c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);const k=fo(u/.35);c.fillStyle='#c4141c';c.beginPath();const r=rng(4);for(let a=0;a<=40;a++){const t=a/40*TAU,rr2=(380+r()*260)*k;c[a?'lineTo':'moveTo'](540+Math.cos(t)*rr2*1.3,900+Math.sin(t)*rr2);}c.closePath();c.fill();
  for(let i=0;i<14;i++){const x=200+r()*700,len=(200+r()*600)*fo((u-.2)/.8);c.fillRect(x,900,18+r()*20,len);}c.restore();}
function vShot(name,u,d,T){({pov:vPov,truck:vTruck,ear:vEar,call:vCall,items:vItems,rewind:vRewind,meet:(u,T)=>vMeet(u,T,false),notif:(u,T)=>vMeet(u+1.87,T,true,u),tower:vTower,zeros:vZeros,boss:vBoss,paradise:vParadise,sign:vSign,
  tverskaya:vTverskaya,misha:vMisha,full:vFull,hole:vHole,vip:vVip,transfer:vTransfer,trio:vTrio,pay:vPay,paint:vPaint,end:vPaint})[name](u,T);}
function vHud(c,i){const s=VL[i][2];if(!s)return;c.save();reset(c);c.font='700 26px Man';const w=c.measureText(s).width+70;c.fillStyle='rgba(0,0,0,.42)';rr(c,40,96,w,52,26);c.fill();
  c.fillStyle='#ff4b4b';c.beginPath();c.arc(66,122,7,0,TAU);c.fill();txt(c,s,84,123,{font:'700 26px Man',fill:'rgba(255,255,255,.88)',align:'left',ls:1});c.restore();}
function vSubs(c,t,i){const ch=VCH.find(q=>q[0].a-.05<=t&&t<q[q.length-1].b+.1&&q[0].shot===i);if(!ch)return;const y=VL[i][5];c.save();reset(c);c.font='800 60px Man';
  const sp=16,ws=ch.map(w=>c.measureText(w.t).width),tot=ws.reduce((a,b)=>a+b,0)+sp*(ch.length-1);
  c.fillStyle='rgba(0,0,0,.42)';rr(c,540-tot/2-30,y-52,tot+60,104,24);c.fill();let x=540-tot/2;   // подложка — чтобы читалось на любом фоне
  ch.forEach((w,k)=>{const said=t>=w.a,col=w.acc?(said?'#ffd23f':'#c9b98a'):(said?'#ffffff':'#c4c4cc');const pop=said?1+.07*Math.max(0,1-(t-w.a)/.12):1;
    c.save();c.translate(x+ws[k]/2,y);c.scale(pop,pop);txt(c,w.t,0,0,{font:'800 60px Man',fill:col,sw:8,stroke:'rgba(0,0,0,.6)'});c.restore();x+=ws[k]+sp;});c.restore();}
function v12(T){const c=G2;let i=0;while(i<VL.length-2&&T>=VL[i+1][0])i++;const [t0,name,,,tr]=VL[i],d=VL[i+1][0]-t0,u=T-t0;
  const tin=.22;let k=tr&&u<tin?u/tin:1;
  if(k<1&&tr!=='cut'&&tr!=='flash'){const b=fbuf('s');drawTo(b,()=>vShot(name,u,d,T));c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);const e=fo(k);
    if(tr==='zoom'){const z=1.35-.35*e;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.globalAlpha=.4+.6*e;c.drawImage(b,0,0);}
    else{const vx=tr==='whipv'?0:1,vy=tr==='whipv'?1:0,off=(1-e)*(vx?W:H)*.9;for(let g=3;g>=0;g--){c.globalAlpha=g?.18:1;c.drawImage(b,vx*(off+g*60*(1-e)),vy*(off+g*60*(1-e)));}}
    c.restore();}
  else vShot(name,u,d,T);
  if(tr==='flash'&&u<.25){c.save();reset(c);c.fillStyle='rgba(255,255,255,'+(1-u/.25)+')';c.fillRect(0,0,W,H);c.restore();}
  vig(c,.45);grain(c,Math.floor(T*30),.04);vHud(c,i);vSubs(c,T,i);}
