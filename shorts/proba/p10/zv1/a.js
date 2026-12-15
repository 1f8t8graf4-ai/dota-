"use strict";
/* zv1 · кадры 0–23 с: окно, сумка, бег, Москва ночью, вспышка, доход, два кабинета, кресло, папка. */
(()=>{const D=window.D8,K=window.ZK,sc=D.sc;
  const shake=(c,k,amp,seed)=>{if(k<=0)return;c.translate(Math.sin(seed*91.7)*amp*k,Math.cos(seed*57.3)*amp*k);};
  /* ладонь, прижатая к стеклу, изнутри: силуэт против уличного света, тёплая кромка, туман от дыхания вокруг */
  function palm(c,x,y,s,p,a){c.save();c.globalAlpha=a;c.translate(x,y);c.rotate(-.12);c.scale(s,s);
    c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,0,10,40,0,10,260,[[0,'rgba(210,220,235,.16)'],[1,'rgba(210,220,235,0)']]);c.fillRect(-280,-300,560,560);c.restore();
    const sh=new Path2D();sh.ellipse(0,40,92,104,0,0,TAU);
    const F=[[-62,-40,-.18,128],[-22,-62,-.05,148],[20,-60,.06,140],[58,-36,.2,112]];
    for(const [fx,fy,fa,fl] of F){const m=new DOMMatrix().translate(fx,fy).rotate(fa*57.3);const q=new Path2D();q.roundRect(-19,-fl,38,fl+20,19);sh.addPath(q,m);}
    {const m=new DOMMatrix().translate(-86,70).rotate(-52);const q=new Path2D();q.roundRect(-20,-96,40,110,20);sh.addPath(q,m);}
    c.fillStyle='rgba(16,11,12,.96)';c.fill(sh);
    c.save();c.clip(sh);c.fillStyle=rg(c,0,30,10,0,30,150,[[0,`rgba(190,120,95,${.08+.1*p})`],[1,'rgba(190,120,95,0)']]);c.fillRect(-200,-260,400,460);
      c.fillStyle='rgba(255,180,120,.0)';c.restore();
    c.lineWidth=7;c.strokeStyle='rgba(255,165,100,.28)';c.stroke(sh);c.restore();}
  /* 1 · окно: Вадим у стекла (плашка), ладонь бьёт в стекло изнутри видно */
  sc.window=(c,lt,d,t)=>{const hit=clamp((lt-.06)/.12),imp=Math.exp(-Math.max(0,lt-.18)*9)*(lt>.18?1:0);
    c.save();shake(c,imp,14,Math.floor(lt*30));D.plate(c,'window',1.06+lt*.03,.55,.42);
    // наше стекло: капли
    glassDrops(c,t,55,7.7,{sz:1.4});
    // удар Вадима по стеклу: стекло вздрагивает бликом, капли сбегают
    if(imp>0){c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,0,0,W,H,[[0,`rgba(200,215,235,${(.12*imp).toFixed(3)})`],[.5,'rgba(200,215,235,0)'],[1,`rgba(200,215,235,${(.08*imp).toFixed(3)})`]]);c.fillRect(0,0,W,H);c.restore();}
    if(lt>.18){c.save();c.globalAlpha=.55;for(let i=0;i<14;i++){const x=hsh(i*7.7)*W,y0=hsh(i*3.1)*H*.8,v=(lt-.18)*(220+hsh(i*5)*380);c.strokeStyle='rgba(220,230,245,.35)';c.lineWidth=2+hsh(i)*2;c.beginPath();c.moveTo(x,y0);c.lineTo(x+Math.sin(i)*6,y0+v);c.stroke();c.fillStyle='rgba(230,240,255,.6)';ell(c,x+Math.sin(i)*6,y0+v,3,4);c.fill();}c.restore();}
    c.restore();};
  /* 2 · деньги на заднем сиденье — салон из «Сумки» (машина стоит, по салону ползёт свет) */
  sc.money=(c,lt,d,t)=>{c.save();const z=1.04+lt*.025;c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);SC2.seat(c,.6+lt*.22,9,t);c.restore();};
  /* 3 · бег за машиной и улица — плашка A2 */
  sc.run=(c,lt,d,t)=>{D.plate(c,'run',1.03,.5,.6);};
  /* 4 · Москва ночью: с высоты, река, Кремль, Сити вдали; передний план — крыша с антеннами */
  /* ночное небо над городом: засветка у горизонта, облака снизу подсвечены, редкие звёзды */
  function nightSky(c,t,Yh,s){c.fillStyle=lg(c,0,0,0,Yh+40,[[0,'#03050c'],[.45,'#0c1230'],[.78,'#2a2148'],[.93,'#6a3a4a'],[1,'#a65a3e']]);c.fillRect(0,0,W,Yh+60);
    for(let i=0;i<60;i++){const x=hsh(i*3.1)*W,y=hsh(i*5.9)*Yh*.45,a=.25+.5*hsh(i*1.7)*(.6+.4*Math.sin(t*2+i));c.fillStyle=`rgba(220,230,255,${a})`;c.fillRect(x,y,2,2);}
    for(let i=0;i<9;i++){const cx=((hsh(i*7.3)*1.6-.3)*W+t*(6+hsh(i)*8))%(W*1.4)-W*.2,cy=Yh*(.32+hsh(i*4.1)*.42),rw=220+hsh(i*2.9)*380,rh=40+hsh(i*6.3)*60;
      c.save();c.translate(cx,cy);c.scale(1,rh/rw);const g=c.createRadialGradient(0,rw*.35,0,0,0,rw);g.addColorStop(0,`rgba(${Math.round(150+cy/Yh*80)},${Math.round(80+cy/Yh*30)},90,${.18+cy/Yh*.22})`);g.addColorStop(1,'rgba(40,30,60,0)');c.fillStyle=g;c.fillRect(-rw,-rw,2*rw,2*rw);c.restore();}}
  /* 4 · Москва ночью: с высоты, река, Кремль, высотка; передний план — крыша с антеннами */
  sc.town=(c,lt,d,t)=>{const P=K.moskva(0),F=K.far(0),s=.88+lt*.015,Yh=1240,ox=640+lt*32,by=Yh-K.HZ*s;
    nightSky(c,t,Yh,s);
    const sf=s*.8,fx=ox*.8+300;c.globalAlpha=.9;c.drawImage(F,-fx*sf,Yh-K.HZ*sf-6,K.PW*sf,K.PH*sf);c.globalAlpha=1;
    c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,0,Yh-300,0,Yh+10,[[0,'rgba(255,150,90,0)'],[1,'rgba(255,140,80,.28)']]);c.fillRect(0,Yh-300,W,310);c.restore();
    c.drawImage(P,0,0,K.PW,K.HZ+22,-ox*s,by,K.PW*s,(K.HZ+22)*s);
    // река: город отражается, рябь
    const ry=Yh+22*s;c.fillStyle=lg(c,0,ry,0,H,[[0,'#0b1020'],[1,'#030408']]);c.fillRect(0,ry,W,H-ry);
    c.save();c.beginPath();c.rect(0,ry,W,H-ry);c.clip();c.globalAlpha=.42;c.filter='blur(3px)';
    for(let y=0;y<H-ry;y+=6){const sh=Math.sin(y*.09+t*2.2)*(3+y*.02);c.drawImage(P,0,K.HZ-(y+6)/s,K.PW,6/s,-ox*s+sh,ry+y,K.PW*s,6);}
    c.restore();c.fillStyle=lg(c,0,ry,0,H,[[0,'rgba(3,4,8,0)'],[1,'rgba(3,4,8,.85)']]);c.fillRect(0,ry,W,H-ry);
    // машины на набережной
    c.save();c.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const ph=(hsh(i*3.7)+t*.07*(1+hsh(i)))%1,x=(i%2?ph:1-ph)*W*1.4-200,y=Yh+(i%2?4:10)*s;c.fillStyle=i%2?'rgba(255,90,60,.85)':'rgba(255,240,210,.95)';c.fillRect(x,y,7,3);}c.restore();
    // передний план: край крыши, антенны — размыто
    reset(TX);TX.clearRect(0,0,W,H);TX.fillStyle='#020306';TX.beginPath();TX.moveTo(0,H);TX.lineTo(0,1700);TX.lineTo(360,1670);TX.lineTo(520,1750);TX.lineTo(W,1740);TX.lineTo(W,H);TX.fill();
    TX.strokeStyle='#020306';TX.lineWidth=7;for(const [x,h] of [[150,380],[230,250],[930,300]]){TX.beginPath();TX.moveTo(x,1710);TX.lineTo(x,1710-h);TX.stroke();for(let k=1;k<4;k++){TX.beginPath();TX.moveTo(x-40+k*6,1710-h*k/4);TX.lineTo(x+40-k*6,1710-h*k/4);TX.stroke();}}
    c.save();c.filter='blur(7px)';c.drawImage(TMP,0,0);c.restore();};
  D.post.town={bloom:.32};
  /* 5 · вечеринка от первого лица: фотограф поднимает камеру, вспышки */
  const FL=[.62,1.55,2.22];
  function photographer(c,x,y,s,lit){c.save();c.translate(x,y);c.scale(s,s);
    const body='#0c0a10';c.fillStyle=body;
    c.beginPath();c.moveTo(-170,420);c.quadraticCurveTo(-180,120,-120,70);c.quadraticCurveTo(0,30,120,70);c.quadraticCurveTo(180,120,170,420);c.fill();   // плечи и корпус
    ell(c,0,-40,70,84);c.fill();                                                                                                                       // голова
    // руки к камере
    c.lineCap='round';c.strokeStyle=body;c.lineWidth=58;c.beginPath();c.moveTo(-130,110);c.quadraticCurveTo(-170,40,-95,-20);c.stroke();c.beginPath();c.moveTo(130,110);c.quadraticCurveTo(170,40,95,-25);c.stroke();
    // камера
    c.fillStyle='#121318';rr(c,-110,-100,220,130,22);c.fill();c.fillStyle='#08090c';rr(c,-48,-150,96,56,10);c.fill();
    c.fillStyle=rg(c,0,-35,4,0,-35,62,[[0,'#3a4660'],[.55,'#0b0d14'],[.8,'#1d2130'],[1,'#050608']]);ell(c,0,-35,62,62);c.fill();c.strokeStyle='rgba(200,210,230,.35)';c.lineWidth=3;ell(c,0,-35,62,62);c.stroke();
    c.fillStyle='rgba(255,255,255,.55)';ell(c,-20,-55,12,8);c.fill();
    // кромка света справа
    c.globalCompositeOperation='lighter';c.strokeStyle='rgba(255,140,110,.35)';c.lineWidth=5;c.beginPath();c.moveTo(120,70);c.quadraticCurveTo(180,120,170,420);c.stroke();ell(c,0,-40,70,84);c.strokeStyle='rgba(255,140,110,.18)';c.stroke();
    if(lit>0){const g=c.createRadialGradient(0,-125,0,0,-125,600);g.addColorStop(0,`rgba(255,255,255,${lit})`);g.addColorStop(.12,`rgba(255,250,240,${lit*.6})`);g.addColorStop(1,'rgba(255,250,240,0)');c.fillStyle=g;c.fillRect(-700,-800,1400,1400);}
    c.restore();}
  sc.party=(c,lt,d,t)=>{const fl=FL.reduce((m,f)=>Math.max(m,lt>=f?Math.exp(-(lt-f)*10):0),0),last=clamp((lt-2.25)/.22);
    c.fillStyle=lg(c,0,0,0,H,[[0,'#1a0c18'],[.5,'#2a1222'],[1,'#0b0609']]);c.fillRect(0,0,W,H);
    // боке клуба
    c.save();c.globalCompositeOperation='lighter';for(let i=0;i<70;i++){const x=hsh(i*2.1)*W*1.2-60+Math.sin(t*.4+i)*12,y=hsh(i*3.3)*H*.75,r=20+hsh(i*5.7)*90,col=hsh(i*7.1)<.5?[1,.55,.3]:hsh(i*9.1)<.5?[.9,.3,.6]:[1,.85,.6],a=.10+hsh(i*1.9)*.14;
      const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,css(col,a));g.addColorStop(.7,css(col,a*.7));g.addColorStop(1,css(col,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);}c.restore();
    // толпа силуэтами (дальняя), фотограф, ближняя
    for(let i=0;i<9;i++){const x=hsh(i*4.4)*W,y=1080+hsh(i*6.1)*120+Math.sin(t*3+i)*6,s=.55+hsh(i*8.3)*.3;c.fillStyle=`rgba(8,5,9,${.85})`;ell(c,x,y-90*s,48*s,58*s);c.fill();c.beginPath();c.moveTo(x-120*s,y+300*s);c.quadraticCurveTo(x-120*s,y,x,y-20*s);c.quadraticCurveTo(x+120*s,y,x+120*s,y+300*s);c.fill();}
    const up=E.outC(clamp(lt/.55));photographer(c,560,lerp(1250,980,up),1.25,fl);
    for(let i=0;i<4;i++){const x=[80,330,820,1010][i],y=1560+Math.sin(t*2.5+i)*8;c.fillStyle='#050306';ell(c,x,y-170,110,130);c.fill();c.beginPath();c.moveTo(x-260,H);c.quadraticCurveTo(x-240,y-40,x,y-60);c.quadraticCurveTo(x+240,y-40,x+260,H);c.fill();}
    if(fl>0){c.save();c.globalCompositeOperation='lighter';c.fillStyle=`rgba(255,250,240,${fl*.55})`;c.fillRect(0,0,W,H);c.restore();}
    if(last>0){c.fillStyle=`rgba(255,253,248,${E.inC(last)})`;c.fillRect(0,0,W,H);}};
  D.post.party={bloom:.4};
  /* 6 · доход: справка на стекле стола, сумма набегает, золотое перо подчёркивает */
  const ST=()=>K.sheet('income',900,1180,(x,w,h)=>{K.paper(x,w,h,'#f7f4ec');
    x.fillStyle='#1d3557';x.fillRect(70,70,64,64);x.fillStyle='#f7f4ec';x.font='900 44px Mont';x.textAlign='center';x.fillText('М',102,118);
    K.pt(x,'БАНК «МЕГАПОЛИС»',156,104,{font:'800 34px Mont',fill:'#1d3557',ls:2});K.pt(x,'кредитный департамент',156,136,{font:'500 24px Man',fill:'#5b6577'});
    x.fillStyle='#1d3557';x.fillRect(70,170,w-140,3);
    K.pt(x,'СПРАВКА О ДОХОДАХ',70,240,{font:'800 36px Mont',ls:1.5});K.pt(x,'за 2011 год',70,282,{font:'500 26px Man',fill:'#5b6577'});
    const rows=[['Должность','руководитель департамента'],['Оклад','12 мес.'],['Годовой бонус','по итогам года'],['Опционы','—']];
    rows.forEach(([a,b],i)=>{const y=370+i*78;K.pt(x,a,70,y,{font:'500 28px Man',fill:'#5b6577'});K.pt(x,b,w-70,y,{font:'600 28px Man',align:'right'});x.fillStyle='rgba(30,40,60,.12)';x.fillRect(70,y+24,w-140,2);});
    K.pt(x,'Итого за год',70,740,{font:'800 34px Mont'});x.fillStyle='rgba(30,40,60,.35)';x.fillRect(70,770,w-140,2);
    K.lines(x,70,860,w-140,5,40,'rgba(40,46,60,.18)');});
  sc.income=(c,lt,d,t)=>{const k=clamp(lt/d);
    c.fillStyle=lg(c,0,0,0,H,[[0,'#0d1220'],[1,'#05070c']]);c.fillRect(0,0,W,H);
    // отражение города в стекле стола
    c.save();c.globalCompositeOperation='lighter';for(let i=0;i<40;i++){const x=hsh(i*5.3)*W,y=200+hsh(i*7.7)*520,r=30+hsh(i*2.2)*70,col=hsh(i)<.7?[1,.7,.4]:[.6,.75,1];const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,css(col,.14));g.addColorStop(1,css(col,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);}c.restore();
    const cv=ST(),cx=540+lt*14,cy=1050-lt*24,ww=900+lt*40,a=-.05+lt*.01;
    K.lay(c,cv,cx,cy,ww,a,1,1.2);
    // сумма и подчёркивание — в координатах листа
    const kk=ww/cv.width;c.save();c.translate(cx,cy);c.rotate(a);c.scale(kk,kk);c.translate(-cv.width/2,-cv.height/2);
    const v=Math.round(500000*E.outC(clamp((lt-.15)/.55))/1000)*1000;txt(c,fmt(v)+' €',cv.width-70,725,{font:'900 64px Mont',fill:'#14213a',align:'right'});
    const ul=clamp((lt-.8)/.45),x0=cv.width-70-420,x1=cv.width-70;
    if(ul>0){c.strokeStyle='#b8862b';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(x0,752);for(let i=0;i<=20*ul;i++){const u=i/20;c.lineTo(x0+(x1-x0)*u,752+Math.sin(u*9)*2);}c.stroke();
      if(ul<1)K.pen(c,x0+(x1-x0)*ul,752,-.55,1);}
    c.restore();
    if(lt<.35){c.fillStyle=`rgba(255,253,248,${1-E.outC(lt/.35)})`;c.fillRect(0,0,W,H);}};
  /* 7–9 · два кабинета: из твоего — Кремль и река, из кабинета шефа — Сити; кресло шефа */
  function office(c,lt,ox,s,o){const P=K.moskva(1),Yh=o.Yh||1150,by=Yh-K.HZ*s;
    K.sky(c,1,0,Yh);c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,o.sun||800,Yh-60,10,o.sun||800,Yh-60,700,[[0,'rgba(255,200,140,.5)'],[1,'rgba(255,170,110,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.drawImage(P,-ox*s,by,K.PW*s,K.PH*s);c.fillStyle='#191826';c.fillRect(0,by+K.PH*s-2,W,H);
    // рамы окна: стойки с параллаксом и поперечина
    const mx=o.mx||0;c.fillStyle='#14161d';for(let i=-2;i<6;i++){const x=((i*380-mx)%(380*6)+380*6)%(380*6)-380;c.fillRect(x-14,0,28,H);c.fillStyle='rgba(255,210,170,.18)';c.fillRect(x+12,0,3,H);c.fillStyle='#14161d';}
    c.fillRect(0,o.tr||300,W,22);c.fillRect(0,1460,W,30);
    // пол/подоконник
    c.fillStyle=lg(c,0,1490,0,H,[[0,'#2a2124'],[1,'#120d0f']]);c.fillRect(0,1490,W,H);
    c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,0,1490,0,1700,[[0,'rgba(255,170,110,.18)'],[1,'rgba(255,170,110,0)']]);c.fillRect(0,1490,W,210);c.restore();}
  sc.office=(c,lt,d,t)=>{const ox=180+lt*170;office(c,lt,ox,.78,{mx:lt*300,sun:300});
    // твой стол: монитор и край стола — размыто, передний план
    reset(TX);TX.clearRect(0,0,W,H);TX.fillStyle='#07080c';rr(TX,-120,1210,640,420,22);TX.fill();TX.fillStyle='#1d2a44';rr(TX,-100,1230,600,380,12);TX.fill();
    TX.fillStyle=lg(TX,0,1640,0,H,[[0,'#1a1412'],[1,'#0a0807']]);TX.fillRect(0,1640,W,H);TX.fillStyle='rgba(255,200,150,.25)';TX.fillRect(0,1640,W,4);
    c.save();c.filter='blur(9px)';c.drawImage(TMP,-lt*60,0);c.restore();
    c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,200-lt*60,1420,20,200-lt*60,1420,520,[[0,'rgba(120,160,255,.22)'],[1,'rgba(120,160,255,0)']]);c.fillRect(0,0,W,H);c.restore();};
  function chair(c,x,y,s,turn,a){c.save();c.globalAlpha=a??1;c.translate(x,y);c.scale(s*(1-.35*Math.abs(turn)),s);
    c.fillStyle='rgba(0,0,0,.55)';ell(c,0,520,330,46);c.fill();
    c.strokeStyle='#1a1b20';c.lineWidth=26;c.beginPath();c.moveTo(0,330);c.lineTo(0,500);c.stroke();for(const k of [-1,-.35,.35,1]){c.beginPath();c.moveTo(0,490);c.lineTo(k*260,520);c.stroke();}
    const back=new Path2D();back.roundRect(-230,-560,460,640,[150,150,40,40]);c.fillStyle=lg(c,-230,0,230,0,[[0,'#2b1712'],[.5,'#4a281c'],[1,'#1c0e0b']]);c.fill(back);
    c.save();c.clip(back);for(let r=0;r<6;r++)for(let q=0;q<5;q++){const bx=-180+q*90+(r%2)*45,by=-470+r*95;c.fillStyle='rgba(0,0,0,.45)';ell(c,bx,by,9,9);c.fill();c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=3;c.beginPath();c.moveTo(bx,by);c.lineTo(bx+45,by+47);c.moveTo(bx,by);c.lineTo(bx-45,by+47);c.stroke();}
      c.fillStyle=lg(c,0,-560,0,80,[[0,'rgba(255,200,150,.22)'],[.3,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.5)']]);c.fillRect(-240,-570,480,660);c.restore();
    c.strokeStyle='rgba(255,190,130,.55)';c.lineWidth=5;c.stroke(back);
    c.fillStyle=lg(c,0,40,0,200,[[0,'#3a1f16'],[1,'#170b08']]);rr(c,-250,60,500,170,50);c.fill();
    for(const k of [-1,1]){c.fillStyle=lg(c,0,-60,0,260,[[0,'#3c2018'],[1,'#140906']]);rr(c,k*230-60,-40,120,300,46);c.fill();c.strokeStyle='rgba(255,190,130,.35)';c.lineWidth=4;c.stroke();}
    c.restore();}
  function partition(c,k){// матовая перегородка проезжает справа налево (шторка)
    if(k<=0||k>=1)return;const x=lerp(W+80,-1400,k);c.save();c.fillStyle=lg(c,x,0,x+1200,0,[[0,'rgba(200,205,215,.0)'],[.08,'rgba(205,210,220,.92)'],[.5,'rgba(225,228,235,.97)'],[.92,'rgba(205,210,220,.92)'],[1,'rgba(200,205,215,0)']]);c.fillRect(x,0,1200,H);
    c.fillStyle='#14161d';c.fillRect(x+40,0,26,H);c.fillRect(x+1140,0,26,H);c.restore();}
  sc.chair=(c,lt,d,t)=>{const ox=2210+lt*95;office(c,lt,ox,.74,{mx:900+lt*240,sun:820,Yh:1170});
    // стол шефа и кресло против окна
    c.fillStyle=lg(c,0,1380,0,1560,[[0,'#2c1a12'],[1,'#110a07']]);c.beginPath();c.moveTo(-60,1560);c.lineTo(160,1380);c.lineTo(980,1380);c.lineTo(1150,1560);c.fill();
    c.fillStyle='rgba(255,200,150,.3)';c.fillRect(160,1378,820,4);
    chair(c,600,1000,.92,.25*Math.sin(lt*1.2),1);
    partition(c,clamp(lt/.6));};
  sc.seat=(c,lt,d,t)=>{const z=1+.09*E.ioS(lt/d);c.save();c.translate(600,1050);c.scale(z,z);c.translate(-600,-1050);
    office(c,lt,2320+lt*30,.74,{mx:1140+lt*40,sun:820,Yh:1170});
    // отражение Макса в стекле — тень мужчины в полный рост, полупрозрачная, рядом с креслом
    const ra=.22*E.ioS(clamp((lt-.5)/.8));if(ra>0){c.save();c.globalAlpha=ra;c.fillStyle='#0a0c14';const mxx=880,myy=520;ell(c,mxx,myy,38,46);c.fill();c.beginPath();c.moveTo(mxx-95,myy+60);c.quadraticCurveTo(mxx,myy+40,mxx+95,myy+60);c.lineTo(mxx+80,myy+520);c.lineTo(mxx+40,myy+960);c.lineTo(mxx-40,myy+960);c.lineTo(mxx-80,myy+520);c.fill();c.restore();}
    c.fillStyle=lg(c,0,1380,0,1560,[[0,'#2c1a12'],[1,'#110a07']]);c.beginPath();c.moveTo(-60,1560);c.lineTo(160,1380);c.lineTo(980,1380);c.lineTo(1150,1560);c.fill();c.fillStyle='rgba(255,200,150,.3)';c.fillRect(160,1378,820,4);
    const turn=.6*(1-E.ioS(clamp((lt-.2)/1.4)));chair(c,600,1000,.92,turn,1);c.restore();};
  /* 10 · папка шефа падает на стол, раскрывается — белый лист → «Подпись» */
  const FD=()=>K.sheet('folder',760,1000,(x,w,h)=>{x.fillStyle=lg(x,0,0,w,h,[[0,'#1f4a36'],[1,'#123024']]);x.fillRect(0,0,w,h);const r=rng(5);for(let i=0;i<1600;i++){x.fillStyle=`rgba(0,0,0,${r()*.08})`;x.fillRect(r()*w,r()*h,2,2);}
    x.strokeStyle='rgba(212,175,90,.85)';x.lineWidth=4;x.strokeRect(46,46,w-92,h-92);x.lineWidth=1.5;x.strokeRect(58,58,w-116,h-116);
    x.fillStyle='#d9b25e';x.font='800 64px Mont';x.textAlign='center';x.fillText('РАЙ',w/2,400);x.font='800 50px Mont';x.fillText('МИЛЛИОНЕРОВ',w/2,470);
    x.font='500 26px Man';x.fillStyle='rgba(217,178,94,.85)';x.fillText('кредитное дело',w/2,560);x.fillText('банк «Мегаполис»',w/2,h-110);});
  sc.folder=(c,lt,d,t)=>{const fall=clamp(lt/.26),imp=lt>.26?Math.exp(-(lt-.26)*8):0;
    c.save();shake(c,imp,10,Math.floor(lt*30));K.table(c,0,0,1,[540,900,900]);
    // кресло шефа — тёмный край сверху
    c.fillStyle='#0b0706';rr(c,180,-200,720,330,60);c.fill();
    const cv=FD(),y=lerp(-700,980,E.inQ(fall)),ww=lerp(1060,740,E.inQ(fall)),sq=1-.06*imp;
    if(lt<.26){c.save();c.globalAlpha=.35;K.lay(c,cv,540,y-90,ww,.06,1,0);c.restore();}
    const op=E.ioC(clamp((lt-1.25)/.6));                           // обложка открывается к нам
    if(op<=0)K.lay(c,cv,540,y,ww,.06,sq,1.4);
    else{const cx=540,cy=y;c.save();c.translate(cx,cy);c.rotate(.06);const k=ww/cv.width;
      c.fillStyle='#f3efe4';c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=40;c.fillRect(-cv.width*k/2,-cv.height*k/2,cv.width*k,cv.height*k);c.shadowBlur=0;
      K.lines(c,-cv.width*k/2+60,-cv.height*k/2+140,cv.width*k-120,14,44,'rgba(40,46,60,.25)');
      const sx=Math.cos(op*Math.PI);c.save();c.translate(-cv.width*k/2,0);c.scale(sx,1);c.translate(cv.width*k/2,0);c.scale(k,k);
      if(sx>0)c.drawImage(cv,-cv.width/2,-cv.height/2);else{c.fillStyle='#14382a';c.fillRect(-cv.width/2,-cv.height/2,cv.width,cv.height);}c.restore();c.restore();
      // наезд в белый лист в конце
      const wz=clamp((lt-1.65)/.32);if(wz>0){c.fillStyle=`rgba(246,242,232,${E.inQ(wz)})`;c.fillRect(0,0,W,H);}}
    // пыль от удара
    if(imp>0){c.save();c.globalCompositeOperation='lighter';for(let i=0;i<40;i++){const a=hsh(i)*TAU,r=(lt-.26)*(300+hsh(i*3)*500),x=540+Math.cos(a)*r*1.3,yy=1250+Math.sin(a)*r*.4-hsh(i*7)*(lt-.26)*200;c.fillStyle=`rgba(255,220,180,${.25*imp})`;ell(c,x,yy,3+hsh(i*5)*4,3+hsh(i*5)*4);c.fill();}c.restore();}
    c.restore();};
})();
