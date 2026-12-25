"use strict";
/* «Духless» v11 — часть B: места и сцены 0:00–0:42 (мусоровоз, звонок, Сити, шеф, «Рай», Миша, Вадим, Юля). */

G1P.rich={sk:'#f1cdb2',ss:'#d5a68a',sd:'#b8866e',hair:'long',hc:'#e8cf95',hs:'#c4a565',brow:'#a88a5a',fem:1,fur:1,eye:'#3f6a8a',lips:'#b8404a'};
G1P.clown2={sk:'#d9a07c',ss:'#b47a5e',sd:'#93604a',hair:'clown',hc:'#3fb34f',hs:'#2a7a35',brow:'#2a211d',clown:1,eye:'#3d2e24'};

/* ---------- общие помощники ---------- */
function g1soft(c,px,dk,fn){const b=BUF[1];reset(b);b.fillStyle='#000';b.fillRect(0,0,WW,HH);fn(b);reset(c);c.save();c.filter=`blur(${px}px) brightness(${1-dk})`;c.drawImage(b.canvas,0,0);c.restore();}
const g1dk=(c,a)=>{if(a<=0)return;c.save();reset(c);c.fillStyle=`rgba(0,0,0,${cl(a)})`;c.fillRect(0,0,WW,HH);c.restore();};
const g1fl=(c,a,col='#ffffff')=>{if(a<=0)return;c.save();reset(c);c.globalCompositeOperation='screen';c.fillStyle=rgba(col,cl(a));c.fillRect(0,0,WW,HH);c.restore();};
function g1push(c,cx,cy,z,fn){c.save();c.translate(cx,cy);c.scale(z,z);c.translate(-cx,-cy);fn();c.restore();}
const g1talk=(t,a,b,sp=11)=>t<a||t>b?0:Math.max(0,.15+.85*Math.abs(Math.sin(t*sp)*Math.sin(t*sp*.53+1)));
const g1blink=(t,a)=>{const d=t-a;return d<0||d>.2?0:Math.sin(d/.2*Math.PI);};
function g1grad(c,st,x0=0,y0=0,x1=0,y1=HH){c.fillStyle=LG(c,x0,y0,x1,y1,st);c.fillRect(-WW,-HH,3*WW,3*HH);}
function g1beam(c,x,y,a,w0,w1,len,col,al){c.save();c.globalCompositeOperation='screen';c.translate(x,y);c.rotate(a);c.fillStyle=LG(c,0,0,0,len,[[0,rgba(col,al)],[1,rgba(col,0)]]);
  c.beginPath();c.moveTo(-w0/2,0);c.lineTo(w0/2,0);c.lineTo(w1/2,len);c.lineTo(-w1/2,len);c.closePath();c.fill();c.restore();}
function g1glow(c,x,y,r,col,a){glowDot(c,x,y,r,col,a);}
// плоский силуэт города: башни, окна, шпили; ст. — 'city' (Сити), 'old' (сталинки)
function g1sky(key,w,h,o){return cache('g1sk'+key,w,h,(x)=>{const r=rng(o.seed||7),base=h;x.fillStyle=o.col;
  let X=-20;while(X<w){const tw=o.wmin+r()*(o.wmax-o.wmin),th=o.hmin+r()*(o.hmax-o.hmin),y=base-th;x.fillStyle=o.col;
    if(o.kind==='city'&&r()<.35){x.beginPath();x.moveTo(X,base);x.lineTo(X,y+40);x.quadraticCurveTo(X+tw/2,y-30,X+tw,y+40);x.lineTo(X+tw,base);x.closePath();x.fill();}
    else{x.fillRect(X,y,tw,th);if(o.kind==='old'&&r()<.5){x.beginPath();x.moveTo(X+tw*.3,y);x.lineTo(X+tw/2,y-th*.35);x.lineTo(X+tw*.7,y);x.fill();x.fillRect(X+tw/2-2,y-th*.5,4,th*.2);}
      if(o.kind==='city'&&r()<.3)x.fillRect(X+tw/2-3,y-60,6,60);}
    if(o.win){for(let wy=y+18;wy<base-10;wy+=o.ws||22)for(let wx=X+8;wx<X+tw-10;wx+=o.ws?o.ws*.7:16)if(r()<(o.lit||.3)){x.fillStyle=r()<.2?o.win2||o.win:o.win;x.fillRect(wx,wy,o.ws?o.ws*.35:7,o.ws?o.ws*.45:9);}}
    if(o.edge){x.fillStyle=o.edge;x.fillRect(X+tw-6,y,6,th);}
    X+=tw+(o.gap||4);}});}
// уведомление iOS (тёмное)
function g1notif(c,y,k,title,msg,o={}){if(k<=0)return;const e=E.outB(cl(k)),w=940;c.save();reset(c);c.translate(540,y-(1-e)*160);c.globalAlpha=cl(k*3);
  c.fillStyle='rgba(0,0,0,.35)';RR(c,-w/2+6,10,w,170,40);c.fill();c.fillStyle=o.red?'rgba(70,16,18,.94)':'rgba(34,36,40,.94)';RR(c,-w/2,0,w,170,40);c.fill();
  c.fillStyle=o.ic||'#34c759';RR(c,-w/2+34,36,96,96,24);c.fill();c.fillStyle='#fff';c.beginPath();c.ellipse(-w/2+82,80,30,24,0,0,TAU);c.fill();c.beginPath();c.moveTo(-w/2+64,96);c.lineTo(-w/2+56,112);c.lineTo(-w/2+78,100);c.fill();
  txt(c,title,-w/2+158,66,{font:'800 40px Man',fill:'#ffffff',align:'left'});txt(c,o.when||'сейчас',w/2-36,64,{font:'600 30px Man',fill:'rgba(235,235,245,.55)',align:'right'});
  txt(c,msg,-w/2+158,122,{font:'600 38px Man',fill:'rgba(235,235,245,.85)',align:'left'});c.restore();}
// ch01 v3: предметы как в главе 01 (договор, касса, переводы, карта, списания) — со своим временем главы
function g1c1(c,name,tch,u){c.save();if(C2CAM[name]){const M=c2M(name,tch,u);c.transform(M.a,M.b,M.c,M.d,M.e,M.f);}
  c.fillStyle=C2BG[name]||'#0b0e13';c.fillRect(-W,-H,3*W,3*H);c1nofin(()=>C2A[name](c,tch,u));c.restore();reset(c);
  const F=C1FIN[C1FK[name]];if(F){grade(c,F.warm,F.cool,F.ga);lightBloom(c,F.bloom);}}

/* ---------- 1. мусоровоз сверху: Макс лежит в мусоре, сверху едет пресс ---------- */
function g1bagT(){return cache('g1bags',1400,1900,(x)=>{const r=rng(11),cols=[['#2c3a33','#1b241f'],['#2a3346','#1a2030'],['#3a3a3e','#232326'],['#4a3d26','#30281a'],['#5b5b54','#3c3c37']];
  x.fillStyle='#2a2318';x.fillRect(0,0,1400,1900);
  for(let i=0;i<70;i++){const cx=r()*1400,cy=r()*1900,rw=90+r()*120,rh=70+r()*100,[a,b]=cols[Math.floor(r()*cols.length)],an=r()*TAU;x.save();x.translate(cx,cy);x.rotate(an);
    x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.ellipse(14,18,rw,rh,0,0,TAU);x.fill();x.fillStyle=a;x.beginPath();x.ellipse(0,0,rw,rh,0,0,TAU);x.fill();
    x.fillStyle=b;x.beginPath();x.ellipse(rw*.25,rh*.2,rw*.7,rh*.7,0,0,TAU);x.fill();x.strokeStyle='rgba(255,255,255,.12)';x.lineWidth=4;for(let k=0;k<3;k++){x.beginPath();x.moveTo(-rw*.6+k*30,-rh*.5);x.quadraticCurveTo(-rw*.2+k*30,0,-rw*.5+k*30,rh*.6);x.stroke();}
    x.fillStyle='rgba(255,236,200,.18)';x.beginPath();x.ellipse(-rw*.35,-rh*.4,rw*.3,rh*.16,-.4,0,TAU);x.fill();
    x.fillStyle=b;x.beginPath();x.moveTo(-14,-rh);x.lineTo(14,-rh);x.lineTo(22,-rh-38);x.lineTo(0,-rh-20);x.lineTo(-22,-rh-38);x.closePath();x.fill();x.restore();}
  for(let i=0;i<22;i++){x.save();x.translate(r()*1400,r()*1900);x.rotate(r()*TAU);const k=r();
    if(k<.35){x.fillStyle='#b88a4e';x.fillRect(-70,-50,140,100);x.fillStyle='#8f6634';x.fillRect(-70,-6,140,12);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(-70,40,140,10);}
    else if(k<.6){x.fillStyle='#e8e4da';x.fillRect(-80,-56,160,112);x.fillStyle='rgba(30,30,30,.55)';for(let l=0;l<7;l++)x.fillRect(-66,-44+l*14,l===0?120:100+r()*30,6);}
    else if(k<.8){x.fillStyle='#2e7d4a';RR(x,-22,-70,44,140,16);x.fill();x.fillStyle='rgba(255,255,255,.35)';x.fillRect(-14,-60,6,110);x.fillStyle='#d8d0b0';x.fillRect(-12,-86,24,18);}
    else{x.fillStyle='#d23a30';RR(x,-40,-40,80,80,10);x.fill();x.fillStyle='#fff';x.font='900 30px Mont';x.textAlign='center';x.fillText('ЗАО',0,10);}
    x.restore();}});}
function g1truck(c,t,o={}){const pull=o.pull??1,pr=o.press??0,z=lp(3.3,1,E.ioC(pull)),fx=540,fy=1060;
  g1push(c,fx,lp(fy,960,E.ioC(pull)),z,()=>{c.drawImage(g1bagT(),-160,-20);
    // Макс лежит на спине, руки вдоль тела
    c.save();c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.ellipse(560,1520,190,560,0,0,TAU);c.fill();c.restore();
    g1full(c,'max',540,1880,1000,{view:'front',shadow:false,blink:o.blink??0,mouth:{open:o.scream||0},rim:'#ffb070'});
    // стенки бункера в перспективе
    const wall=(pts,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(...pts[0]);for(const p of pts.slice(1))c.lineTo(...p);c.closePath();c.fill();};
    wall([[-200,-200],[120,180],[120,1760],[-200,2140]],'#3d4a4e');wall([[1280,-200],[960,180],[960,1760],[1280,2140]],'#2c373a');
    wall([[-200,2140],[120,1760],[960,1760],[1280,2140]],'#222b2d');
    c.fillStyle='rgba(0,0,0,.35)';for(let i=0;i<8;i++){const y=180+i*200,k2=(y-180)/1580;c.fillRect(-200,lp(-200,2140,k2),320,14);c.fillRect(960,lp(-200,2140,k2),320,14);}
    c.fillStyle='#ffd23f';for(const sx of [120,946])c.fillRect(sx,180,14,1580);
    // свет сквозь щели — тёплые лучи
    for(let i=0;i<5;i++)g1beam(c,220+i*170+20*Math.sin(t*.7+i),-60,.12-.06*i,26,150,1500,'#ffb35c',.22);
    // пресс сверху
    const py=lp(-260,820,pr);c.fillStyle='rgba(0,0,0,.55)';c.fillRect(120,180,840,py-140);
    c.fillStyle='#59656a';c.fillRect(100,-400,880,py+400);c.fillStyle='#46525a';c.fillRect(100,py-120,880,120);
    c.save();c.beginPath();c.rect(100,py-60,880,60);c.clip();for(let x=60;x<1000;x+=80){c.fillStyle='#ffd23f';c.beginPath();c.moveTo(x,py);c.lineTo(x+40,py);c.lineTo(x+100,py-60);c.lineTo(x+60,py-60);c.closePath();c.fill();}c.fillStyle='#111';for(let x=100;x<1000;x+=80){c.beginPath();c.moveTo(x,py);c.lineTo(x+40,py);c.lineTo(x+100,py-60);c.lineTo(x+60,py-60);c.closePath();c.fill();}c.restore();
    for(const x of [260,820]){c.fillStyle='#c9cfd2';c.fillRect(x-22,-400,44,py+260);c.fillStyle='rgba(255,255,255,.5)';c.fillRect(x-14,-400,8,py+260);}
    c.fillStyle='rgba(255,90,40,.9)';c.beginPath();c.arc(540,py-200,24,0,TAU);c.fill();g1glow(c,540,py-200,170,'#ff5a2a',.5+.5*Math.sin(t*8));
    c.fillStyle=LG(c,0,py,0,py+260,[[0,'rgba(0,0,0,.6)'],[1,'rgba(0,0,0,0)']]);c.fillRect(120,py,840,260);});
  dyDust(c,t,30,'#ffcf8a',4,.7);}

/* ---------- 3. «Ни работы, ни лучшего друга, ни денег»: три вещи ---------- */
function g1pass(c,x,y,s,k,off){if(k<=0)return;c.save();c.translate(x,y+(1-E.outB(k))*500);c.rotate(-.06);c.scale(s,s);c.globalAlpha=cl(k*3);
  c.fillStyle='rgba(0,0,0,.45)';RR(c,-200,-118,420,262,26);c.fill();c.fillStyle='#f3f1ec';RR(c,-210,-130,420,260,26);c.fill();
  c.fillStyle='#14305c';c.fillRect(-210,-130,420,58);RR(c,-210,-130,420,58,[26,26,0,0]);c.fill();txt(c,'МЕГАПОЛИС',-188,-92,{font:'900 30px Mont',fill:'#fff',align:'left',ls:3});txt(c,'БАНК',188,-92,{font:'700 22px Man',fill:'#9db4dc',align:'right'});
  c.fillStyle='#c9ced6';RR(c,-186,-50,120,150,10);c.fill();c.fillStyle='#e2ae8c';c.beginPath();c.arc(-126,0,34,0,TAU);c.fill();c.fillStyle='#2a211d';c.beginPath();c.arc(-126,-14,36,Math.PI,TAU);c.fill();c.fillStyle='#2b303b';c.beginPath();c.arc(-126,92,54,Math.PI,TAU);c.fill();
  txt(c,window.G1NONAME?'':'АНДРЕЕВ М.',-46,-20,{font:'800 32px Man',fill:'#14305c',align:'left'});txt(c,'Отдел продаж',-46,18,{font:'600 24px Man',fill:'#5c6470',align:'left'});txt(c,'ID 04417',-46,54,{font:'600 24px JBM',fill:'#5c6470',align:'left'});
  c.fillStyle='#d5b25a';RR(c,120,30,60,46,8);c.fill();c.strokeStyle='#a48437';c.lineWidth=2;c.strokeRect(132,40,36,26);
  if(off){c.fillStyle='rgba(210,24,30,.92)';c.save();c.rotate(-.12);RR(c,-185,-28,370,72,12);c.fill();txt(c,'ДОСТУП ЗАКРЫТ',0,20,{font:'900 38px Mont',fill:'#fff'});c.restore();}
  c.restore();}
function g1contact(c,x,y,s,k){if(k<=0)return;c.save();c.translate(x,y+(1-E.outB(k))*500);c.rotate(.05);c.scale(s,s);c.globalAlpha=cl(k*3);
  c.fillStyle='rgba(0,0,0,.45)';RR(c,-190,-158,400,330,40);c.fill();c.fillStyle='#1c1c1e';RR(c,-200,-170,400,330,40);c.fill();
  c.fillStyle='#8e8e93';c.beginPath();c.arc(0,-70,64,0,TAU);c.fill();txt(c,'В',0,-46,{font:'600 70px Man',fill:'#fff'});
  txt(c,'Вадим',0,40,{font:'700 44px Man',fill:'#fff'});txt(c,'лучший друг',0,82,{font:'600 28px Man',fill:'rgba(235,235,245,.6)'});
  c.fillStyle='rgba(255,59,48,.18)';RR(c,-150,104,300,46,23);c.fill();txt(c,'больше не звонит',0,136,{font:'700 26px Man',fill:'#ff6b60'});c.restore();}
function g1bankcard(c,x,y,s,k,dec){if(k<=0)return;c.save();c.translate(x,y+(1-E.outB(k))*500);c.rotate(-.04);c.scale(s,s);c.globalAlpha=cl(k*3);
  c.fillStyle='rgba(0,0,0,.45)';RR(c,-206,-118,428,268,26);c.fill();c.fillStyle=LG(c,-214,-130,214,130,[[0,'#2d2f36'],[1,'#0f1013']]);RR(c,-214,-130,428,268,26);c.fill();
  c.fillStyle='rgba(255,255,255,.06)';c.beginPath();c.arc(150,-150,240,0,TAU);c.fill();
  c.fillStyle='#d5b25a';RR(c,-170,-56,70,52,8);c.fill();c.strokeStyle='#a48437';c.lineWidth=2;c.strokeRect(-158,-46,46,32);c.beginPath();c.moveTo(-135,-46);c.lineTo(-135,-14);c.stroke();
  txt(c,'4417  ••••  ••••  0912',-170,60,{font:'600 32px JBM',fill:'#e6e6e6',align:'left'});txt(c,window.G1NONAME?'':'MAX ANDREEV',-170,104,{font:'700 22px Man',fill:'#9a9aa0',align:'left',ls:2});
  c.fillStyle='#eb001b';c.beginPath();c.arc(130,86,30,0,TAU);c.fill();c.fillStyle='#f79e1b';c.beginPath();c.arc(162,86,30,0,TAU);c.fill();
  if(dec){c.fillStyle='rgba(210,24,30,.92)';c.save();c.rotate(.1);RR(c,-170,-34,340,72,12);c.fill();txt(c,'ОТКЛОНЕНО',0,16,{font:'900 44px Mont',fill:'#fff'});c.restore();}
  c.restore();}

/* ---------- 5. Сити утром: Макс у окна, уведомления ---------- */
function g1cityWin(c,t,o={}){const night=o.night;
  g1grad(c,night?[[0,'#060b1a'],[.55,'#101a36'],[1,'#1c2240']]:[[0,'#7fa4cf'],[.45,'#f2c9a6'],[.72,'#ffb27a'],[1,'#e0875a']]);
  if(!night){g1glow(c,760,1130,520,'#fff0c8',.9);}
  const far=g1sky('cwf'+(night?'n':'d'),1400,700,{col:night?'#1a2546':'#b7c4d8',wmin:50,wmax:110,hmin:120,hmax:380,seed:3,kind:'old',win:night?'#ffcf7a':null,lit:.18});
  c.drawImage(far,-160+(o.px||0)*.3,560);
  const mid=g1sky('cwm'+(night?'n':'d'),1500,1100,{col:night?'#0c1430':'#5d7396',wmin:110,wmax:200,hmin:420,hmax:1000,seed:9,kind:'city',win:night?'#ffd98a':'#ffe1b8',win2:night?'#9fd0ff':'#ffffff',lit:night?.35:.25,ws:30,edge:night?'#1c2a52':'#8ca0bf',gap:30});
  c.drawImage(mid,-210+(o.px||0)*.6,300);
  if(night)for(let i=0;i<6;i++)g1glow(c,100+i*180,1300+40*Math.sin(i),60,'#ff3d6a',.25);
  // рама окна
  c.fillStyle=night?'#05070c':'#1a1d24';for(const x of [-10,350,720,1080]){c.fillRect(x-14,0,28,HH);}c.fillRect(0,1340,WW,30);
  c.fillStyle=night?'#070a12':'#2a2622';c.fillRect(0,1370,WW,HH);c.fillStyle=night?'rgba(120,140,220,.12)':'rgba(255,200,150,.18)';c.fillRect(0,1370,WW,8);
  // отражение окна на полу
  c.save();c.globalAlpha=.18;c.translate(0,2740);c.scale(1,-1);c.beginPath();c.rect(0,1370,WW,550);c.clip();c.drawImage(mid,-210,300);c.restore();}
// людные слова-цифры — плоский белый со жёлтым, без «золота»
/* ---------- 9. «Рай миллионеров» — круглый посёлок сверху ---------- */
const G1V=(()=>{const r=rng(77),V=[];const pal=[['#c4553b','#9a3f2b'],['#4f5d6b','#3a4550'],['#e9e4da','#c9c2b4'],['#3f6b4d','#2f523a'],['#b7783f','#8f5c2e'],['#6b4a7a','#523a5e']];
  for(const [n,R,sz] of [[9,430,120],[15,860,150],[21,1150,135]])for(let i=0;i<n;i++){const a=i/n*TAU+(R===860?.2:0)+r()*.05;V.push({a,R:R+(r()-.5)*40,sz:sz*(.85+r()*.35),p:pal[Math.floor(r()*pal.length)],shape:Math.floor(r()*3),pool:r()<.7,rot:r()*.4-.2});}
  const T=[];for(let i=0;i<520;i++){const a=r()*TAU,R=200+r()*1150;T.push({a,R,s:18+r()*30,c:r()<.3?'#2f6b3a':r()<.6?'#3d8044':'#4f9a50'});}
  return {V,T};})();
function g1villTex(xr){return cache('g1vil'+(xr?'x':''),2800,2800,(x)=>{const C=1400;x.translate(C,C);
  if(xr){x.fillStyle='#04121e';x.fillRect(-C,-C,2*C,2*C);}else{x.fillStyle=RG(x,0,0,200,1500,[[0,'#7ab25e'],[.7,'#5f9a49'],[1,'#3d6e33']]);x.fillRect(-C,-C,2*C,2*C);
    x.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<40;i++){x.beginPath();x.arc(-C+H1(i)*2*C,-C+H1(i+9)*2*C,80+H1(i+3)*200,0,TAU);x.fill();}}
  const L=(cx,cy,rx,ry,seed)=>{x.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,k=1+.12*Math.sin(a*3+seed)+.07*Math.sin(a*5+seed*2);x.lineTo(cx+Math.cos(a)*rx*k,cy+Math.sin(a)*ry*k);}x.closePath();};
  // озёра
  for(const [cx,cy,rx,ry,s] of [[0,0,260,210,1],[-1000,-760,170,120,4],[980,820,200,140,7],[1040,-900,120,90,2]]){
    if(xr){x.strokeStyle='rgba(120,220,255,.5)';x.lineWidth=4;L(cx,cy,rx,ry,s);x.stroke();continue;}
    x.fillStyle='#d8c58c';L(cx,cy,rx+26,ry+26,s);x.fill();x.fillStyle='#2f86b8';L(cx,cy,rx,ry,s);x.fill();x.fillStyle='#4aa6d6';L(cx-10,cy-12,rx*.8,ry*.75,s);x.fill();}
  if(!xr){x.fillStyle='#e9e4da';x.beginPath();x.arc(0,0,46,0,TAU);x.fill();x.fillStyle='#c4553b';x.beginPath();x.arc(0,0,30,0,TAU);x.fill();x.strokeStyle='#e9e4da';x.lineWidth=8;x.beginPath();x.moveTo(-46,0);x.lineTo(-170,0);x.stroke();}
  // кольцевые дороги и аллеи к домам
  for(const R of [640,1010]){x.strokeStyle=xr?'rgba(120,220,255,.35)':'#5c5f63';x.lineWidth=xr?6:70;x.beginPath();x.arc(0,0,R,0,TAU);x.stroke();
    if(!xr){x.strokeStyle='#f2efe6';x.lineWidth=5;x.setLineDash([30,30]);x.beginPath();x.arc(0,0,R,0,TAU);x.stroke();x.setLineDash([]);
      x.strokeStyle='#cfd2c8';x.lineWidth=10;for(const s of [-1,1]){x.beginPath();x.arc(0,0,R+s*40,0,TAU);x.stroke();}}}
  for(let i=0;i<6;i++){const a=i/6*TAU+.5;x.strokeStyle=xr?'rgba(120,220,255,.3)':'#5c5f63';x.lineWidth=xr?5:46;x.beginPath();x.moveTo(Math.cos(a)*300,Math.sin(a)*300);x.lineTo(Math.cos(a)*1300,Math.sin(a)*1300);x.stroke();}
  x.strokeStyle=xr?'rgba(120,220,255,.35)':'#5c5f63';x.lineWidth=xr?6:80;x.beginPath();x.moveTo(0,1010);x.lineTo(0,1400);x.stroke();
  // деревья
  if(!xr)for(const tr of G1V.T){const px=Math.cos(tr.a)*tr.R,py=Math.sin(tr.a)*tr.R;let bad=false;for(const R of [640,1010])if(Math.abs(tr.R-R)<70)bad=true;if(Math.hypot(px,py)<330)bad=true;if(bad)continue;
    x.fillStyle='rgba(0,0,0,.25)';x.beginPath();x.arc(px+tr.s*.5,py+tr.s*.6,tr.s,0,TAU);x.fill();x.fillStyle=tr.c;x.beginPath();x.arc(px,py,tr.s,0,TAU);x.fill();x.fillStyle='rgba(255,255,220,.18)';x.beginPath();x.arc(px-tr.s*.3,py-tr.s*.3,tr.s*.5,0,TAU);x.fill();}
  // виллы
  for(const v of G1V.V){const px=Math.cos(v.a)*v.R,py=Math.sin(v.a)*v.R,s=v.sz;x.save();x.translate(px,py);x.rotate(v.a+Math.PI/2+v.rot);
    const P=[[-s*.6,-s*.4,s*1.2,s*.8],[-s*.6,-s*.4,s*.7,s*.8,s*.1,-s*.1,s*.5,s*.5],[-s*.5,-s*.5,s,s]][v.shape];
    if(xr){x.strokeStyle='rgba(160,230,255,.5)';x.lineWidth=4;x.strokeRect(P[0],P[1],P[2],P[3]);x.restore();continue;}
    if(v.pool){x.fillStyle='#e8e2d4';x.fillRect(s*.1,s*.5,s*.55,s*.38);x.fillStyle='#3fb8e0';x.fillRect(s*.16,s*.55,s*.43,s*.28);x.fillStyle='rgba(255,255,255,.4)';x.fillRect(s*.2,s*.58,s*.16,s*.04);}
    x.fillStyle='rgba(0,0,0,.3)';x.fillRect(P[0]+12,P[1]+14,P[2],P[3]);if(P[4]!=null)x.fillRect(P[4]+12,P[5]+14,P[6],P[7]);
    x.fillStyle=v.p[0];x.fillRect(P[0],P[1],P[2],P[3]);if(P[4]!=null)x.fillRect(P[4],P[5],P[6],P[7]);
    x.fillStyle=v.p[1];x.beginPath();x.moveTo(P[0],P[1]+P[3]/2);x.lineTo(P[0]+P[2],P[1]+P[3]/2);x.lineTo(P[0]+P[2],P[1]+P[3]);x.lineTo(P[0],P[1]+P[3]);x.closePath();x.fill();
    x.strokeStyle='rgba(255,255,255,.25)';x.lineWidth=3;x.beginPath();x.moveTo(P[0],P[1]+P[3]/2);x.lineTo(P[0]+P[2],P[1]+P[3]/2);x.stroke();
    x.fillStyle='#d6d1c5';x.fillRect(-s*.1,-s*.4-s*.45,s*.2,s*.45);x.restore();}
  // бочки под землёй (рентген)
  if(xr){for(let i=0;i<260;i++){const a=H1(i*3.7)*TAU,R=200+H1(i*1.3)*1150,px=Math.cos(a)*R,py=Math.sin(a)*R;x.save();x.translate(px,py);x.rotate(H1(i)*TAU);
      x.fillStyle='rgba(255,196,40,.85)';RR(x,-22,-30,44,60,8);x.fill();x.fillStyle='rgba(120,70,0,.9)';x.fillRect(-22,-12,44,6);x.fillRect(-22,8,44,6);x.restore();}
    for(let i=0;i<14;i++){const a=i/14*TAU,R=780;x.save();x.translate(Math.cos(a)*R,Math.sin(a)*R);x.fillStyle='#ffd23f';x.beginPath();x.moveTo(0,-40);x.lineTo(36,26);x.lineTo(-36,26);x.closePath();x.fill();x.fillStyle='#111';x.font='900 40px Mont';x.textAlign='center';x.fillText('!',0,20);x.restore();}}
  // забор, арка
  x.strokeStyle=xr?'rgba(120,220,255,.5)':'#e9e4da';x.lineWidth=xr?5:16;x.beginPath();x.arc(0,0,1300,0,TAU);x.stroke();
  x.save();x.translate(0,1300);x.fillStyle=xr?'rgba(120,220,255,.5)':'#f3efe4';x.fillRect(-170,-40,340,80);x.fillStyle=xr?'#04121e':'#b88a3a';x.fillRect(-150,-24,300,48);
  x.fillStyle=xr?'#9fe6ff':'#fff7e0';x.font='900 30px Mont';x.textAlign='center';x.fillText('РАЙ МИЛЛИОНЕРОВ',0,11);x.restore();});}
function g1village(c,t,o={}){const xr=!!o.xr,z=o.z||1,an=o.a||0;c.fillStyle=xr?'#04121e':'#3d6e33';c.fillRect(0,0,WW,HH);
  c.save();c.translate(540,o.cy||960);c.rotate(an);c.scale(z,z);c.drawImage(g1villTex(xr),-1400,-1400);
  if(!xr){// машины по кольцу
    for(let i=0;i<14;i++){const R=i%2?640+18:640-18,dir=i%2?1:-1,a=i/14*TAU+dir*t*.12+(i%3)*.3,px=Math.cos(a)*R,py=Math.sin(a)*R;c.save();c.translate(px,py);c.rotate(a+(dir>0?Math.PI/2:-Math.PI/2));
      c.fillStyle=['#e8e4da','#1a1a1e','#b8202a','#2a4a7a'][i%4];RR(c,-11,-22,22,44,6);c.fill();c.fillStyle='rgba(20,30,40,.8)';c.fillRect(-9,-12,18,10);
      const L=o.lamps||0;if(L>.2){c.save();c.globalCompositeOperation='screen';c.fillStyle=rgba('#fff2c0',.6*L);c.beginPath();c.moveTo(-8,-22);c.lineTo(-24,-90);c.lineTo(24,-90);c.lineTo(8,-22);c.fill();c.restore();}c.restore();}
    // блики на озере
    for(let i=0;i<10;i++){const px=-160+H1(i)*320+20*Math.sin(t*1.3+i),py=-120+H1(i+4)*240;c.fillStyle=`rgba(255,255,255,${.25+.25*Math.sin(t*3+i)})`;c.fillRect(px,py,28,4);}
    // фонари и окна загораются
    const L=o.lamps||0;if(L>0){c.save();c.globalCompositeOperation='screen';for(let i=0;i<60;i++){if(H1(i*5.1)>L*1.2)continue;const a=i/60*TAU,R=i%2?680:600;g1glow(c,Math.cos(a)*R,Math.sin(a)*R,40,'#ffcf7a',.8);}
      for(const v of G1V.V){if(H1(v.a*9)>L)continue;g1glow(c,Math.cos(v.a)*v.R,Math.sin(v.a)*v.R,v.sz*.7,'#ffb85c',.55);}c.restore();}}
  c.restore();
  if(!xr){// птицы над кадром
    for(let i=0;i<7;i++){const ph=(t*.09+i*.13)%1,bx=lp(-100,1180,ph),by=500+i*90+40*Math.sin(t+i),fl=Math.sin(t*9+i*2)*18;c.strokeStyle='rgba(30,30,30,.85)';c.lineWidth=6;c.lineCap='round';
      c.beginPath();c.moveTo(bx-30,by+fl);c.quadraticCurveTo(bx-12,by-8,bx,by);c.quadraticCurveTo(bx+12,by-8,bx+30,by+fl);c.stroke();}
    c.fillStyle='rgba(255,170,90,.18)';c.fillRect(0,0,WW,HH);}
  else{c.save();c.globalCompositeOperation='screen';const sy=(t*420)%(HH+400)-200;c.fillStyle=LG(c,0,sy-160,0,sy+160,[[0,'rgba(80,200,255,0)'],[.5,'rgba(80,200,255,.35)'],[1,'rgba(80,200,255,0)']]);c.fillRect(0,sy-160,WW,320);c.restore();}}

/* ---------- 11. Миша в недостроенном клубе ---------- */
function g1club(c,t,o={}){const on=o.neon||0;g1grad(c,[[0,'#151b24'],[.6,'#1d2430'],[1,'#0d1016']]);
  // бетонная стена, плиты
  c.fillStyle='#262d38';for(let y=120;y<1500;y+=230)for(let x=(y/230%2)*120-60;x<WW;x+=240){c.fillStyle=H1(x*.1+y)<.5?'#262d38':'#232a34';c.fillRect(x+4,y+4,232,222);c.fillStyle='rgba(0,0,0,.25)';for(const [hx,hy] of [[30,30],[200,30],[30,190],[200,190]]){c.beginPath();c.arc(x+hx,y+hy,6,0,TAU);c.fill();}}
  // неоновые контуры будущего клуба (бар, сцена)
  const nc=on>0?`rgba(255,60,170,${.25+.75*on})`:'rgba(120,60,90,.5)';c.save();c.lineWidth=10;c.strokeStyle=nc;c.lineCap='round';if(on>0){c.shadowColor='#ff3caa';c.shadowBlur=40*on;}
  c.beginPath();c.moveTo(60,1180);c.lineTo(420,1180);c.lineTo(420,1240);c.stroke();c.beginPath();c.moveTo(700,1100);c.lineTo(1020,1100);c.moveTo(700,1100);c.lineTo(660,1300);c.stroke();
  font(c,{f:'T',w:900,s:120});c.textAlign='center';c.lineWidth=6;c.strokeText('MISHA',540,380);c.restore();
  // строительные леса
  c.strokeStyle='#8c939c';c.lineWidth=12;for(const x of [40,200,880,1040]){c.beginPath();c.moveTo(x,200);c.lineTo(x,1500);c.stroke();}for(let y=300;y<1500;y+=280){c.beginPath();c.moveTo(40,y);c.lineTo(200,y);c.moveTo(880,y);c.lineTo(1040,y);c.stroke();}
  c.strokeStyle='#6c737c';c.lineWidth=8;for(let y=300;y<1240;y+=280){c.beginPath();c.moveTo(40,y);c.lineTo(200,y+280);c.moveTo(1040,y);c.lineTo(880,y+280);c.stroke();}
  // переноски
  for(const [x,y,a] of [[300,140,.15],[780,170,-.12]]){c.strokeStyle='#222';c.lineWidth=4;c.beginPath();c.moveTo(x,-10);c.lineTo(x,y);c.stroke();c.fillStyle='#ffcf6a';c.beginPath();c.arc(x,y+20,22,0,TAU);c.fill();
    g1beam(c,x,y+30,a,40,520,1200,'#ffcf8a',.2);g1glow(c,x,y+20,140,'#ffcf6a',.7);}
  // табличка 30 дней
  c.save();c.translate(780,760);c.rotate(.04);c.fillStyle='rgba(0,0,0,.4)';c.fillRect(-160,-96,330,206);c.fillStyle='#c79a5d';c.fillRect(-170,-106,330,206);c.fillStyle='rgba(0,0,0,.12)';for(let i=0;i<6;i++)c.fillRect(-170,-106+i*36,330,3);
  txt(c,'ДО ОТКРЫТИЯ',-5,-46,{font:'900 34px Mont',fill:'#1b1b1b'});txt(c,'30',-5,40,{font:'900 92px Mont',fill:'#c8242c'});txt(c,'ДНЕЙ',-5,82,{font:'900 30px Mont',fill:'#1b1b1b'});c.restore();
  c.fillStyle='#14181f';c.fillRect(0,1500,WW,HH);c.fillStyle='rgba(255,200,120,.06)';c.fillRect(0,1500,WW,6);
  dyDust(c,t,40,'#ffd9a0',2,.8);}

/* ---------- 12. Вадим и Макс у стекла над ночным Сити ---------- */
function g1vip(c,t){g1cityWin(c,t,{night:1,px:-30*Math.sin(t*.2)});c.fillStyle='rgba(10,8,30,.35)';c.fillRect(0,0,WW,HH);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,WW,0,[[0,'rgba(255,60,170,.35)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(80,160,255,.3)']]);c.fillRect(0,0,WW,HH);c.restore();}

/* ---------- 14. Юля на вечерней улице ---------- */
function g1eve(c,t){g1grad(c,[[0,'#1a2030'],[.5,'#2c2a3a'],[1,'#1a1418']]);
  const b=g1sky('eve',1300,900,{col:'#232838',wmin:160,wmax:260,hmin:500,hmax:880,seed:21,kind:'old',win:'#ffcf8a',lit:.4,ws:46,gap:10});c.drawImage(b,-110,250);
  c.save();c.globalCompositeOperation='screen';c.drawImage(bokeh('g1eve',WW,HH,26,['#ffb35c','#ff6a4a','#ffe0a0'],30,110,8,4),0,0);c.restore();
  c.fillStyle='rgba(255,140,90,.12)';c.fillRect(0,0,WW,HH);}
