"use strict";
/* «Александр» v3 — главы 6–9 (02.12): Гавгамелы и Дарий, трубы, атака, клин в центр, стрелы, бегство Дария, падение Персии,
   поход (пустыня, жажда, снег Гиндукуша, Инд), маршрут без поражений, Вавилон, империя, руины, наследники, Цезарь у статуи, «Александр Великий». */

/* ---------- мраморная статуя: кудри с анастолой, пустые глаза, трещина, тога ---------- */
function statue3(c,x,y,s,t,o={}){const col=o.col||'#d3d7de',dk=mixh(col,'#262c44',.6),ln=rgba(mixh(col,'#141a2a',.72),.6),M={d:.42,h:.22,v:.28,i:.26,ib:20,id:8,r:.45,rd:4};
  c.save();c.translate(x,y);c.scale(s,s);if(o.rot)c.rotate(o.rot);
  // грудь и плечи, тога через левое плечо
  shp(c,pS([[-94,-8],[94,-8],[230,42],[316,128],[344,260],[354,780],[-354,780],[-344,260],[-316,128],[-230,42]],.85),col,Object.assign({},M,{fx:g=>{
    g.fillStyle=rgba(dk,.16);g.beginPath();g.moveTo(-340,150);g.bezierCurveTo(-120,190,70,330,230,780);g.lineTo(362,780);g.lineTo(362,250);g.bezierCurveTo(210,150,-60,96,-250,58);g.closePath();g.fill();
    g.strokeStyle=rgba(dk,.32);g.lineWidth=5;g.lineCap='round';for(let k=0;k<4;k++){g.beginPath();g.moveTo(-300+k*46,156+k*10);g.bezierCurveTo(-110+k*52,226+k*30,50+k*44,390+k*22,170+k*44,780);g.stroke();}
    g.lineWidth=4;g.beginPath();g.moveTo(-36,70);g.quadraticCurveTo(-118,58,-196,92);g.moveTo(36,70);g.quadraticCurveTo(118,58,196,92);g.stroke();}}));
  // шея
  shp(c,pR(-74,-130,148,168,42),col,Object.assign({},M,{fx:g=>{g.globalCompositeOperation='multiply';g.fillStyle=LG(g,0,-120,0,-40,[[0,mixc('#ffffff',dk,.75)],[1,'#ffffff']]);g.fillRect(-78,-130,156,100);g.globalCompositeOperation='source-over';}}));
  for(const sx of [-1,1])shp(c,pE(sx*104,-150,14,28),col,M);
  // лицо
  shp(c,pS([[-92,-262],[-104,-182],[-102,-102],[-88,-42],[-52,2],[0,16],[52,2],[88,-42],[102,-102],[104,-182],[92,-262]],1),col,Object.assign({},M,{fx:g=>{
    g.globalCompositeOperation='multiply';g.fillStyle=LG(g,0,-206,0,-140,[[0,'#ffffff'],[.45,mixc('#ffffff',dk,.32)],[1,'#ffffff']]);g.fillRect(-100,-206,200,66);
    g.fillStyle=RG(g,0,-30,0,70,[[0,mixc('#ffffff',dk,.16)],[1,'#ffffff']]);g.fillRect(-80,-100,160,120);g.globalCompositeOperation='source-over';}}));
  // пустые глаза-миндалины, веко складкой, брови-гребни
  for(const sx of [-1,1]){c.save();c.translate(sx*40,-160);const w=29,h=13,p=new Path2D();p.moveTo(-w,1);p.quadraticCurveTo(0,-h*1.6,w,1);p.quadraticCurveTo(0,h*1.25,-w,1);p.closePath();
    c.fillStyle=mixh(col,'#ffffff',.35);c.fill(p);c.strokeStyle=ln;c.lineWidth=3.2;c.stroke(p);c.strokeStyle=rgba(dk,.35);c.lineWidth=3;c.beginPath();c.moveTo(-w*.85,-9);c.quadraticCurveTo(0,-h*2.2,w*.95,-7);c.stroke();c.restore();}
  c.strokeStyle=rgba(dk,.42);c.lineWidth=4.5;c.lineCap='round';for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*12,-192);c.quadraticCurveTo(sx*44,-206,sx*82,-190);c.stroke();}
  // нос и рот
  c.fillStyle=rgba(dk,.3);c.beginPath();c.moveTo(-3,-176);c.lineTo(-15,-94);c.quadraticCurveTo(-4,-84,9,-88);c.lineTo(4,-176);c.closePath();c.fill();
  c.strokeStyle=ln;c.lineWidth=3;c.beginPath();c.moveTo(-15,-92);c.quadraticCurveTo(0,-82,15,-90);c.stroke();
  c.lineWidth=3.6;c.beginPath();c.moveTo(-25,-46);c.quadraticCurveTo(0,-41,25,-46);c.stroke();c.fillStyle=rgba(dk,.16);c.beginPath();c.ellipse(0,-31,17,6,0,0,TAU);c.fill();
  // кудри: шапка с поднятой прядью надо лбом
  shp(c,pS([[-112,-148],[-122,-252],[-100,-328],[-52,-374],[-6,-388],[32,-394],[66,-372],[104,-334],[124,-262],[112,-148],[100,-196],[88,-236],[54,-262],[26,-254],[6,-280],[-18,-258],[-56,-264],[-90,-232],[-102,-196]],.9),mixh(col,'#8e95a4',.14),Object.assign({},M,{fx:g=>{
    g.strokeStyle=rgba(dk,.48);g.lineWidth=4;g.lineCap='round';for(let r=0;r<4;r++)for(let i=0;i<10;i++){const a=-2.95+i*.215+(r%2)*.1,R=116-r*24;g.beginPath();g.arc(Math.cos(a)*R*.94,-252+Math.sin(a)*R*1.06,12,.25,Math.PI*1.35);g.stroke();}}}));
  if(o.crack!==0){c.strokeStyle=rgba(dk,.8);c.lineWidth=3;c.lineJoin='round';c.beginPath();c.moveTo(50,-386);c.lineTo(60,-334);c.lineTo(46,-302);c.lineTo(66,-252);c.lineTo(56,-206);c.lineTo(72,-164);c.stroke();}
  c.restore();}
function plaque3(c,x,y,s,a=1){if(a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);c.scale(s,s);fl(c,pR(-210,-42,420,84,6),'#1c2448',{d:.3});c.strokeStyle='rgba(160,180,230,.45)';c.lineWidth=3;c.strokeRect(-200,-32,400,64);
  font(c,{f:'P',w:700,s:46});c.textAlign='center';c.textBaseline='middle';c.fillStyle='#c8d4f0';c.fillText('ΑΛΕΞΑΝΔΡΟΣ',0,2);c.restore();}

/* ---------- Дарий крупно: кидарис на голове, борода, пурпур ---------- */
function dariusBust(c,x,y,s,t,o={}){bust3(c,x,y,s,t,Object.assign({hair:'#1a0e0a',beard:'blk',tun:'#5a2a8a',cloak:'#e3b040',skin:'#dfa070',eyeC:'#2a1810',worry:.2},o));
  c.save();c.translate(x,y+Math.sin(t*1.6+(o.ph||0))*1.5*s);c.scale(s,s);
  fl(c,pP([[-112,-150],[112,-150],[128,-400],[-128,-400]]),'#e8bc40',{d:.3,fx:g=>{g.fillStyle='rgba(255,250,220,.28)';g.fillRect(36,-400,24,250);}});
  c.fillStyle='#e8bc40';for(let i=0;i<8;i++){c.beginPath();c.moveTo(-128+i*32,-400);c.lineTo(-112+i*32,-450);c.lineTo(-96+i*32,-400);c.closePath();c.fill();}
  fl(c,pR(-122,-218,244,38,4),'#7a2aa0',{});c.fillStyle='#f4ecd8';for(let i=0;i<9;i++){c.beginPath();c.arc(-96+i*24,-199,7,0,TAU);c.fill();}
  if(o.sweat){c.fillStyle='rgba(180,220,255,.85)';c.beginPath();c.ellipse(70,-96+o.sweat*60,7,12,0,0,TAU);c.fill();}
  c.restore();}
function dariusBack(c,t,ph){const hy=1060;sky3(c,t,{hy,sx:300,sy:hy-40,sr:.9,stars:.4,pal:ph?'late':undefined});
  lay(c,g=>{g.fillStyle='rgba(60,30,60,.85)';g.fillRect(0,1040,W,300);for(let i=0;i<9;i++){const x=40+i*130,fy=210+H1(i)*110;g.strokeStyle='#2a1a14';g.lineWidth=8;g.beginPath();g.moveTo(x,1300);g.lineTo(x,fy);g.stroke();
    g.fillStyle=i%2?'#e0a830':'#7a2aa0';g.beginPath();g.moveTo(x,fy);g.lineTo(x+70+Math.sin(t*3+i)*6,fy+30);g.lineTo(x,fy+60);g.closePath();g.fill();}},5,{k:'DB'+(ph||0)});}

/* ---------- Гавгамелы снова: войско сверху и золотой заголовок ---------- */
D4.gaug=(c,t,lt,k)=>{if(lt<1.9){D3.army(c,t,lt+.6,k,{nc:1});const a=E.outB(cl((lt-.2)/.5));gold3(c,'ГАВГАМЕЛЫ',540,470,150,{k:a*.98,a:cl((lt-.2)/.2),glint:cl((lt-.4)/1)});return;}
  D3.plain(c,t,lt-1.9+.3,k);PST.flare=0;};
// «Напротив стоит сам персидский царь» — равнина, на «Дарий» — он сам
D4.darius=(c,t,lt,k)=>{if(lt<1.95){D3.plain(c,t,lt+2.2,k);return;}const l2=lt-1.95;setL(-.3,-.55,'#ffd8a8','#3a2040');dariusBack(c,t,0);
  const z=1+.05*E.outC(cl(l2/1.1));c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);dariusBust(c,540,930,1.38,t,{look:[0,0]});c.restore();
  tag3(c,'ДАРИЙ III · ЦАРЬ ЦАРЕЙ',540,226,{s:18,a:cl((l2-.2)/.3)});
  PST={bloom:.16,bok:[10,71,['#ffd4b8','#d8b0ff'],.6,{y0:200,y1:1500}],motes:20};};
D4.horns=(c,t,lt,k)=>{setL(.3,-.8,'#ffd090','#2a1432');const hy=1240;sky3(c,t,{hy,sx:620,sy:hy-80,sr:1,stars:.3});burst3(c,620,hy-80,14,1400,.12,t*.06,'#fff0c8',12);
  for(const [x,y,a,L,ph] of [[700,2000,-.365,1540,0],[300,1960,.164,1590,.4],[420,2060,.369,1280,.8]]){c.save();c.translate(x,y);c.rotate(a+Math.sin(t*1.3+ph)*.012);
    const bw=u=>11+100*Math.pow(u,2.4),tube=[],L0=L*.74;for(let i=0;i<=12;i++){const u=i/12;tube.push([bw(u),-L0-(L-L0)*u]);}
    fl(c,pP([[-12,0],[12,0],[11,-L0],...tube,...tube.slice().reverse().map(p=>[-p[0],p[1]]),[-11,-L0]]),'#e3b040',{d:.32,fx:g=>{g.fillStyle='rgba(255,250,220,.35)';g.fillRect(-5,-L,5,L);}});
    for(const yy of [-L0*.35,-L0*.7])fl(c,pR(-17,yy-9,34,18,4),'#c8902e',{});fl(c,pR(-16,-12,32,24,6),'#b07a22',{});
    fl(c,pE(0,-L,111,26),'#f0c858',{d:.2});c.fillStyle='rgba(60,32,8,.7)';c.beginPath();c.ellipse(0,-L+2,88,17,0,0,TAU);c.fill();
    const r=(lt*2.6+ph)%1;c.strokeStyle=`rgba(255,240,200,${.65*(1-r)})`;c.lineWidth=6;c.beginPath();c.ellipse(0,-L-40-r*130,110+r*170,28+r*52,0,0,TAU);c.stroke();c.restore();}
  // головы войска силуэтами внизу
  c.fillStyle='#140a10';for(let i=0;i<12;i++){const x=-30+i*104+H1(i)*30,y=1760+H1(i*3)*50,r=56+H1(i*5)*16;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.beginPath();c.ellipse(x,y+r*1.9,r*1.9,r*1.3,0,0,TAU);c.fill();}
  PST={sun:[620,hy-80],bloom:.2,rays:.4,flare:.3,bok:[12,73,['#fff0c8','#ffd4b8'],.7,{y0:200,y1:1400}],motes:40};};
// v4: атака на камеру — Александр впереди, гетайры клином за ним, всё летит прямо на нас
D4.charge=(c,t,lt,k)=>{const hy=900,sx=560,sy=hy-40;setL(.2,-.8,'#ffc890','#2c1236');const G=gcam({hy,f:1000,hc:1.8,z0:-lt*2});
  vista(c,t,{hy,sx,sy,bh:16,bhz:.25,beams:0,beamA:0,g:G,nTex:900,by0:280,by1:640,birds:4,seed:20});
  c.save();for(let i=0;i<34;i++){const a=(t*1.5+i/34)%1,px=540+(H1(i)-.5)*1300,py=1500-a*560,r=60+a*260;c.globalAlpha=(1-a)*.28;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(232,172,124,.85)'],[1,'rgba(232,172,124,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  const ap=E.inC(cl(lt/1.55));
  for(const [dx,dy,ss2,ph] of [[-330,-150,.42,.3],[330,-140,.4,.7],[-520,-250,.3,.55],[520,-240,.3,.15],[-170,-260,.32,.85],[170,-270,.31,.45]])lay(c,g=>chargeFront(g,540+dx*(1+ap*.4),1120+dy+ap*90,ss2*(1+ap*.5),t,{ph:(t*2.5+ph)%1,face:{helm:'#b8823a',plume:'#c8282a'}}),1.4,{k:'CF'+ph,tint:'rgba(255,170,130,1)',ta:.35});
  chargeFront(c,540,1240+ap*60,.78+ap*.42,t,{sa:.3});
  c.save();c.strokeStyle='rgba(255,230,200,.22)';c.lineWidth=4;for(let i=0;i<16;i++){const a=(t*2.2+H1(i))%1,ang=H1(i*3)*TAU,r0=140+a*900;c.beginPath();c.moveTo(540+Math.cos(ang)*r0,1000+Math.sin(ang)*r0*.8);c.lineTo(540+Math.cos(ang)*(r0+160),1000+Math.sin(ang)*(r0+160)*.8);c.stroke();}c.restore();
  PST={sun:[sx,sy],bloom:.16,rays:.4,flare:.25,bok:[10,75,['#ffd4b8','#ffb6c8'],.6,{y0:200,y1:1400}],motes:30};};
function cubesScene(c,t,lt,o){c.fillStyle=LG(c,0,0,0,H,[[0,'#0a0f22'],[.5,'#0f1832'],[1,'#05070f']]);c.fillRect(0,0,W,H);const E0=[0,-28,-26+lt*.5],cam=cam3(lookAt(E0,[0,0,16+lt*.5],1250));
  c.save();c.strokeStyle='rgba(120,150,220,.08)';c.lineWidth=1.5;for(let i=-12;i<=12;i++){const a=cam.P(i*3,1,-6),b=cam.P(i*3,1,70);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();
  const items=[];for(let i=-8;i<=8;i++){if(i===0)continue;const gap=o.part*(Math.sign(i)*(3+Math.abs(i)*.4));items.push([i*2.3+gap+(o.scat?(H1(i)-.5)*o.scat*30:0),0,36+(o.scat?o.scat*(8+H1(i*5)*20):0),.95,['#c0303a','#7a1a22','#9a2430'],0]);}
  const kz=36+(o.flee||0)*30;items.push([0,0,kz,1.05,['#ffe08a','#d08a20','#f0b040'],1]);
  const fw=o.adv||0;for(let r=0;r<5;r++)for(let i=0;i<=r;i++)items.push([(i-r/2)*2.9,0,14-r*3.1+fw,.78,r?['#f4e4c4','#b89a6e','#d8bf92']:['#ffe08a','#d08a20','#f0b040'],!r]);
  items.sort((a,b)=>b[2]-a[2]);for(const [X,Y,Z,s,cols,gl] of items)cube3(c,cam,X,Y,Z,s,cols,gl,E0);
  const kp=cam.P(0,-2.4,kz);c.save();c.fillStyle='#ffd25a';c.beginPath();for(let i=0;i<5;i++){const x0=kp[0]-40+i*20;c.lineTo(x0,kp[1]-(i%2?18:40));c.lineTo(x0+10,kp[1]-10);}c.lineTo(kp[0]+40,kp[1]);c.lineTo(kp[0]-40,kp[1]);c.closePath();c.fill();c.restore();
  tag3(c,o.lab||'ЦАРЬ',kp[0]+90,kp[1]-30,{s:16});return cam;}
D4.tactic=(c,t,lt,k)=>{cubesScene(c,t,lt,{adv:ss(0,2,lt)*16,part:ss(1,2,lt)});PST={bloom:.4,bok:[8,77,['#ffd88a','#9fb8ff'],.5,{y0:300,y1:1500}],motes:10};};
D4.arrows=(c,t,lt,k)=>{setL(.2,-.8,'#ffb080','#2a1020');const hy=1080;sky3(c,t,{hy,sx:540,sy:hy-30,sr:.9,pal:'late',stars:.2});c.fillStyle=LG(c,0,hy,0,H,[[0,'#c8603a'],[.4,'#6a2a1c'],[1,'#1a0a0c']]);c.fillRect(0,hy,W,H-hy);
  lay(c,g=>{for(let i=0;i<26;i++){const x=(H1(i*3.3)*W*1.2+t*(30+H1(i)*40))%(W*1.2)-W*.1,y=hy+40+H1(i*5.1)*300,s=.42+H1(i*2)*.34,P=poseStand(x,y,s,{lean:(H1(i)-.5)*.6,shR:-1.4+Math.sin(t*6+i)*.6,elR:.2,st:30});manC(g,P,s,'dark',t,{sword:'hand',swA:-.4+Math.sin(t*6+i)});}},1.2,{k:'ARW'});
  {const ap=lt/3.25,sh=Math.sin(t*41)*4;c.save();c.translate(sh,0);chargeFront(c,540,1320+ap*40,1.08+ap*.2,t,{sa:.38+Math.sin(t*3)*.04});c.restore();}
  c.save();c.strokeStyle='rgba(30,16,10,.9)';c.lineWidth=4;for(let i=0;i<22;i++){const u=((t*1.4+H1(i*7))%1),dir=i%2?1:-1,x0=dir>0?-200:1280,y0=300+H1(i*3)*900,x1=x0+dir*u*1600,y1=y0+u*u*300;c.beginPath();c.moveTo(x1-dir*70,y1-12);c.lineTo(x1,y1);c.stroke();c.fillStyle='#e8eef8';c.beginPath();c.moveTo(x1+dir*12,y1+2);c.lineTo(x1,y1-5);c.lineTo(x1,y1+6);c.closePath();c.fill();}c.restore();
  PST={bloom:.18,bok:[10,79,['#ffb080'],.6,{y0:200,y1:1400}],motes:40};};
D4.darius2=(c,t,lt,k)=>{setL(-.3,-.55,'#ffd8a8','#3a2040');dariusBack(c,t,1);
  const sh=Math.sin(t*37)*3*cl(lt*2),z2=1.08+.1*E.ioC(cl(lt/1.05));c.save();c.translate(sh,Math.sin(t*29)*1.5);c.translate(540,900);c.scale(z2,z2);c.translate(-540,-900);dariusBust(c,540,930,1.38,t,{fear:cl(.55+lt*.9),look:[Math.sin(t*9)*.55,-.15]});c.restore();
  PST={bloom:.16,bok:[10,81,['#ffd4b8','#d8b0ff'],.6,{y0:200,y1:1500}],motes:20};};
D4.flee=(c,t,lt,k)=>{const hy=1000,sx=600,sy=hy-30;setL(-.3,-.7,'#ffc08a','#2c1236');const G=gcam({hy,f:1000,hc:1.6,x0:-lt*8});
  vista(c,t,{hy,sx,sy,bh:18,bhz:.25,beams:0,beamA:0,g:G,nTex:900,by0:300,by1:700,birds:5,seed:24});
  const cx=lp(380,520,ss(.3,2,lt)),cy=1500,s=2.2;
  c.save();for(let i=0;i<20;i++){const a=(t*1.6+i/20)%1,px=cx-80-a*500,py=cy-60-a*70,r=40+a*140;c.globalAlpha=(1-a)*.28;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(230,170,120,.8)'],[1,'rgba(230,170,120,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  gsh(c,cx+300,cy,280,24,.5);const ph=(t*2.3)%1;horseF(c,hGal((ph+.25)%1),cx+390,cy-14-64*3.1,3.1,1,t,{col:'#4a2a18',bridle:0});horseF(c,hGal(ph),cx+300,cy-64*3.3,3.3,1,t,{col:'#6a3a22',bridle:0});
  c.save();c.translate(cx,cy);c.scale(s,s);c.strokeStyle='#3a2216';c.lineWidth=6;c.beginPath();c.moveTo(20,-150);c.lineTo(20,-420);c.stroke();flag3(c,20,-420,90,60,t,'#e0b040',{ph:1,pole:0});c.restore();
  chariot3(c,cx,cy,s,t,t*9,{dir:1});
  c.save();c.translate(cx,cy);c.scale(s,s);c.translate(10,-250);fl(c,pP([[-24,-12],[24,-12],[28,-66],[-28,-66]]),'#e8bc40',{});c.restore();
  PST={sun:[sx,sy],bloom:.16,rays:.35,flare:.2,bok:[10,83,['#ffd4b8','#ffb6c8'],.6,{y0:200,y1:1400}],motes:30};};
D4.scatter=(c,t,lt,k)=>{cubesScene(c,t,lt,{adv:16,part:1,scat:ss(0,1,lt),flee:ss(0,1,lt),lab:'ДАРИЙ БЕЖИТ'});PST={bloom:.4,bok:[8,85,['#ffd88a','#9fb8ff'],.5,{y0:300,y1:1500}],motes:10};};
// «Империя, стоявшая 200 лет, рушится» — колоннада Персеполя рядами уходит к солнцу и падает
D4.fall=(c,t,lt,k)=>{setL(0,-1,'#ffb070','#2a0e10');const hy=1180,sy=hy-110;sky3(c,t,{hy,sx:540,sy,sr:1.25,pal:'late',stars:.15});burst3(c,540,sy,16,1300,.14,t*.04,'#ffd8a0',10);
  c.fillStyle=LG(c,0,hy,0,H,[[0,'#7a2a16'],[.3,'#3a120c'],[1,'#120608']]);c.fillRect(0,hy,W,H-hy);
  const G=gcam({hy,f:820,hc:3.0,z0:lt*.35}),colC='#5e2c1a',capC='#6e3620',XS=[-7.8,-5.2,-2.6,2.6,5.2,7.8],HT=6.6;
  const fk=(X,zi)=>E.inC(cl((lt-1.6-(7-zi)*.05-(Math.abs(X)>4?.1:0))/.7)),top=(X,Z)=>{const [x,y,s]=G.P(X,Z);return [x,y-HT*s,s];};
  for(let zi=7;zi>=0;zi--){const Z=4.4+zi*3.4;
    // балки вдоль ряда (к следующему ряду) и поперёк
    if(zi<7)for(const X of XS){const f=fk(X,zi);if(f>.05)continue;const a=top(X,Z),b=top(X,Z+3.4);c.fillStyle=capC;c.beginPath();c.moveTo(a[0],a[1]-a[2]*.5);c.lineTo(b[0],b[1]-b[2]*.5);c.lineTo(b[0],b[1]-b[2]*.15);c.lineTo(a[0],a[1]-a[2]*.15);c.closePath();c.fill();}
    for(let j=0;j<XS.length-1;j++){const X0=XS[j],X1=XS[j+1],f=Math.max(fk(X0,zi),fk(X1,zi)),a=top(X0,Z),b=top(X1,Z);if(f>=1)continue;c.save();c.translate((a[0]+b[0])/2,(a[1]+b[1])/2+f*f*a[2]*7);c.rotate(f*.6*(j%2?1:-1));c.globalAlpha=1-f*.5;
      fl(c,pR(-(b[0]-a[0])/2-a[2]*.5,-a[2]*.55,(b[0]-a[0])+a[2],a[2]*.45,2),capC,{d:.3});c.restore();}
    for(const X of XS){const [x,y,s]=G.P(X,Z);if(x<-350||x>W+350)continue;const f=fk(X,zi),side=X<0?-1:1,h=HT*s,w=.46*s;
      c.save();c.translate(x,y+f*f*s*.4);c.rotate(side*f*1.5);
      fl(c,pR(-w/2,-h,w,h,w*.2),colC,{d:.35,fx:g=>{g.strokeStyle='rgba(20,6,4,.35)';g.lineWidth=Math.max(1,w*.06);for(const dx of [-.22,0,.22]){g.beginPath();g.moveTo(dx*w,-h);g.lineTo(dx*w,0);g.stroke();}}});
      fl(c,pP([[-w*1.25,-h],[w*1.25,-h],[w*1.75,-h-s*.32],[-w*1.75,-h-s*.32]]),capC,{d:.3});fl(c,pR(-w*.8,-s*.2,w*1.6,s*.2,2),capC,{d:.3});c.restore();}}
  if(lt>1.7){c.save();for(let i=0;i<26;i++){const a=((lt-1.7)*.55+i/26)%1,px=H1(i)*W,py=hy+120-a*360,r=60+a*220;c.globalAlpha=(1-a)*.26*cl((lt-1.7)/.3);c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(210,130,90,.8)'],[1,'rgba(210,130,90,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();}
  gold3(c,'200',540,430,190,{a:cl((lt-.5)/.2),k:E.outB(cl((lt-.5)/.4)),glint:cl((lt-.6)/1.2)});tag3(c,'ЛЕТ · ДЕРЖАВА АХЕМЕНИДОВ',540,560,{s:18,a:cl((lt-.65)/.2)});
  PST={sun:[540,sy],bloom:.22,rays:.5,flare:.25,bok:[12,87,['#ffb070'],.6,{y0:200,y1:1400}],motes:40};};

/* ---------- поход ---------- */
function dunes(c,t,hy,pal){c.fillStyle=LG(c,0,hy,0,H,pal[0]);c.fillRect(0,hy,W,H-hy);for(let i=0;i<7;i++){const y=hy+30+i*i*22,a=.18+i*.04;c.fillStyle=`rgba(${pal[1]},${a})`;c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=20)c.lineTo(x,y+Math.sin(x*.004+i*1.7)*18*(1+i*.3));c.lineTo(W,H);c.closePath();c.fill();}}
function hWalk(ph){const s=a=>Math.sin(TAU*(ph+a));return {pitch:.01*s(0),dy:-1*Math.abs(s(0)),na:-1.0+.04*s(.2),ha:.95,FL:[.25*s(0),.25*s(0)+.25*Math.max(0,s(.25)),.5],FR:[.25*s(.5),.25*s(.5)+.25*Math.max(0,s(.75)),.5],HL:[-.32+.22*s(.75),.1+.25*Math.max(0,s(0)),.5],HR:[-.32+.22*s(.25),.1+.25*Math.max(0,s(.5)),.5]};}
function column(c,t,G,n,o={}){for(let i=0;i<n;i++){const X=(o.x0??-6)+i*1.15,Z=o.z??8,[x,y,s]=G.P(X,Z),fs=s*1.72/380,P=poseWalk(t+i*.37,{s:fs,x0:x,v:0,floor:y,T:1});gsh(c,x,y,fs*50,fs*10,.35);
    manC(c,P,fs,o.cos||'mac',t,{spear:{a:-.06,l:330}});}}
function riderAt(c,t,G,X,Z,o={}){const [hx,hy2,hs]=G.P(X,Z),s=hs*2.3/105;gsh(c,hx,hy2,s*60,s*8,.4);const R=horseF(c,hWalk((t*.9)%1),hx,hy2-63*s,s,1,t,{blanket:'#c8282e'});riderF(c,R,hx,hy2-63*s,s,1,t,{wind:o.wind??.5,lean:.1});}
// солдат в тяжёлом плаще идёт против ветра (лицом влево): капюшон, плащ рвётся назад, снег на плечах, копьё на плече
function cloakWalker(c,x,y,h,t,o={}){const u=h/100,ph=t*1.05+(o.ph||0),sw=Math.sin(ph*TAU),wd=Math.sin(t*7+(o.ph||0)*3);c.save();c.translate(x,y);c.scale(-u,u);c.rotate(.2);
  const st=sw*13;fl(c,pL([[0,-46],[5+st,-22],[9+st,0]],[10,9,8],.4),'#16203a',{});fl(c,pL([[0,-46],[-3-st,-22],[-7-st,0]],[10,9,8],.4),'#0c1424',{});
  c.strokeStyle='#3a2a1c';c.lineWidth=2.6;c.lineCap='round';c.beginPath();c.moveTo(16,-58);c.lineTo(-30,-158);c.stroke();
  fl(c,pS([[6,-90],[-10,-90],[-30-7*wd,-60],[-40-9*wd,-24],[-20-5*wd,-14],[6,-16],[16,-48],[14,-78]],.6),'#1e2a44',{d:.35});
  c.strokeStyle='rgba(10,16,30,.5)';c.lineWidth=2;for(const k2 of [.3,.6]){c.beginPath();c.moveTo(lp(-8,8,k2),-86);c.lineTo(lp(-36,4,k2)-6*wd*k2,-20);c.stroke();}
  fl(c,pE(7,-99,9,10.5),'#141c30',{});fl(c,pS([[2,-109],[12,-106],[16,-96],[10,-90],[0,-94]],.6),'#0c1222',{});
  c.fillStyle='rgba(240,246,255,.9)';c.beginPath();c.ellipse(5,-108,8,3,-.2,0,TAU);c.ellipse(-2,-90,11,3.2,-.1,0,TAU);c.fill();
  c.restore();}
D4.march=(c,t,lt,k)=>{
  if(lt<2.15){const hy=1060,sx=640,sy=640;setL(-.2,-1,'#fff0c8','#4a1e10');sky3(c,t,{hy,sx,sy,sr:.6,pal:'warm',stars:0,clouds:4});fl(c,pE(sx,sy,110,110),'#fff4d0',{d:0,i:0,r:0});
    dunes(c,t,hy,[[[0,'#f0a058'],[.4,'#d07838'],[1,'#5a2410']],'255,200,140']);const G=gcam({hy,f:1000,hc:2.2,x0:lt*.9});
    column(c,t,G,9,{x0:-8,z:9});riderAt(c,t,G,3.5+lt*.9,9);
    tag3(c,'ПОХОД НА ВОСТОК · 18 000 КМ',540,560,{s:18,a:cl((lt-.3)/.3)});PST={sun:[sx,sy],bloom:.16,rays:.3,bok:[8,89,['#fff0c8'],.4,{y0:200,y1:1400}],motes:30};return;}
  if(lt<4.45){const l2=lt-2.15,hy=1000,sx=560,sy=600;setL(.1,-1,'#fff0c8','#4a1e10');sky3(c,t,{hy,sx,sy,sr:.6,pal:'warm',stars:0,clouds:3});fl(c,pE(sx,sy,130,130),'#fff4d0',{d:0,i:0,r:0});
    dunes(c,t,hy,[[[0,'#f0a058'],[.4,'#c86a30'],[1,'#4a1c0c']],'255,200,140']);const G=gcam({hy,f:1000,hc:2.2});
    {const [hx,hy2,hs]=G.P(2.9,7.2),s=hs*2.3/105;gsh(c,hx,hy2,s*60,s*8,.4);horseF(c,HPOSE.stand,hx,hy2-63*s,s,-1,t,{blanket:'#c8282e'});}
    // воины падают от жары — тёмные силуэты против солнца
    for(let i=0;i<5;i++){const X=[-3.9,-2.95,-2.0,-1.05,-.1][i],Z=[6.6,6.3,6.8,6.2,6.5][i],[x,y,s]=G.P(X,Z),fs=s*1.72/380,d=[.25,9,.75,1.25,9][i],fall=cl((l2-d)/.55);gsh(c,x,y,fs*55,fs*10,.4);
      const Wk=poseWalk(t+i*.37,{s:fs,x0:x,v:0,floor:y,T:1.3,lean:.12}),Kn={pel:[x+4*fs,y-(MB.thigh+10)*fs],lean:.36,neck:.85,shL:.22,elL:.15,shR:.08,elR:.1,ankL:[x-(MB.shin-4)*fs,y-8*fs],ankR:[x-(MB.shin-14)*fs,y-7*fs],ftL:-1.45,ftR:-1.45};
      manC(c,fall>0?lerpPose(Wk,Kn,E.ioC(fall)):Wk,fs,'dark',t,fall<.25?{spear:{a:-.08+fall*2,l:330}}:{});}
    const [ax,ay,as]=G.P(1.1,4.2),afs=as*1.75/380,cupA=lp(-.2,2.2,ss(.6,1.4,l2));gsh(c,ax,ay,afs*55,afs*10,.4);manC(c,poseStand(ax,ay,afs,{shR:-1.3,elR:.1}),afs,'alexH',t,{cup:cupA});
    if(cupA>1.2){const w=[ax+afs*80,ay-afs*250];c.fillStyle='rgba(200,230,255,.8)';for(let i=0;i<14;i++){const yy=w[1]+i*afs*18+((t*300)%(afs*18));c.beginPath();c.ellipse(w[0]+Math.sin(i)*3,yy,afs*4,afs*7,0,0,TAU);c.fill();}}
    c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,sy,0,900,[[0,'rgba(255,230,170,.25)'],[1,'rgba(255,200,120,0)']]);c.fillRect(0,0,W,H);c.restore();
    tag3(c,'ГЕДРОСИЯ · ВОДЫ НЕТ НИ У КОГО',540,560,{s:18,a:cl((l2-.2)/.3)});PST={sun:[sx,sy],bloom:.16,rays:.3,bok:[8,91,['#fff0c8'],.4,{y0:200,y1:1400}],motes:30};return;}
  const l3=lt-4.45;setL(.3,-.8,'#e8f2ff','#1a2a4a');
  if(l3<1.05){c.fillStyle=LG(c,0,0,0,H,[[0,'#1a2a5a'],[.5,'#5a7ab8'],[1,'#c8d8f0']]);c.fillRect(0,0,W,H);
      for(const [x0,w,h,col] of [[-100,700,700,'#8aa4d8'],[400,800,820,'#a8bee8'],[700,700,640,'#7a94c8']]){c.fillStyle=col;c.beginPath();c.moveTo(x0,1300);c.lineTo(x0+w*.5,1300-h);c.lineTo(x0+w,1300);c.closePath();c.fill();c.fillStyle='#f4f8ff';c.beginPath();c.moveTo(x0+w*.5,1300-h);c.lineTo(x0+w*.38,1300-h*.72);c.lineTo(x0+w*.46,1300-h*.76);c.lineTo(x0+w*.54,1300-h*.7);c.lineTo(x0+w*.62,1300-h*.74);c.closePath();c.fill();}
      // v4: колонна в тёмных плащах ползёт вверх по склону против ветра (без голых ног)
      const G=gcam({hy:1150,f:1000,hc:2.0,x0:-l3*.25});c.fillStyle=LG(c,0,900,0,H,[[0,'#dfe8fa'],[1,'#9aaed4']]);c.beginPath();c.moveTo(-20,H);c.lineTo(-20,1180);
      for(let i=0;i<=20;i++){const u=i/20,X=lp(5,-7,u),Z=lp(3.2,20,u),[x,y]=G.P(X,Z);c.lineTo(x+40,y-Math.sin(u*9)*6);}c.lineTo(W+40,700);c.lineTo(W+40,H);c.closePath();c.fill();
      const pts=[];for(let i=0;i<16;i++){const u=i/15,X=lp(4.2,-6.2,u)+(H1(i*3.7)-.5)*.3,Z=lp(3.6,19,u),[x,y,sc]=G.P(X,Z);pts.push([x,y,sc,i]);}
      for(let j=pts.length-1;j>=0;j--){const [x,y,sc,i]=pts[j];if(i===5){const s2=sc*2.3/105;horseF(c,hWalk((t*.8)%1),x,y-63*s2,s2,-1,t,{blanket:'#c8282e',col:'#2a2230'});continue;}
        cloakWalker(c,x,y,1.8*sc,t,{ph:i*.37});}
      c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,W,0,[[0,'rgba(230,240,255,.35)'],[1,'rgba(230,240,255,0)']]);c.fillRect(0,0,W,H);c.restore();
      c.save();c.strokeStyle='rgba(255,255,255,.55)';c.lineCap='round';for(let i=0;i<60;i++){const x=(H1(i*3.1)*W*1.3+t*(700+H1(i)*500))%(W*1.3)-W*.15,y=(H1(i*7.3)*H+t*(120+H1(i)*80))%H,L=20+H1(i*1.7)*50;c.lineWidth=1.5+H1(i)*3;c.beginPath();c.moveTo(x,y);c.lineTo(x-L,y-L*.12);c.stroke();}c.restore();
      tag3(c,'ГИНДУКУШ · ПЕРЕВАЛЫ 3 500 М',540,520,{s:18,a:cl((l3-.2)/.3)});}
  else{c.fillStyle=LG(c,0,0,0,H,[[0,'#1a2a5a'],[1,'#5a7ab8']]);c.fillRect(0,0,W,H);
      bust3(c,540,1020,1.5,t,{helm:'#9fb2cc',plume:'#e8eef8',skin:'#c3cfe3',tun:'#3a4a6a',cloak:'#c8d0e0',eyeC:'#2a3a5a',brow:'#f4f8ff',worry:.85,beard:'gry',look:[.15,0],eyeS:.92,pale:.8});
      c.save();c.fillStyle='rgba(255,255,255,.75)';for(let i=0;i<70;i++){const a=H1(i*3.1)*TAU,r=150+H1(i*5.7)*90;c.beginPath();c.arc(540+Math.cos(a)*r*1.05,1020-260+Math.sin(a)*r*.6,2+H1(i)*4,0,TAU);c.fill();}c.restore();
      const br=(l3*1.4)%1;c.save();c.globalAlpha=(1-br)*.5;c.fillStyle='#f4f8ff';c.beginPath();c.ellipse(560+br*120,1150+br*10,40+br*90,22+br*40,0,0,TAU);c.fill();c.restore();
      tag3(c,'ГИНДУКУШ · −20°',540,300,{s:18});}
  c.save();for(let i=0;i<120;i++){const x=(H1(i*3.1)*W+Math.sin(t+i)*30+t*40)%W,y=(H1(i*7.3)*H+t*(80+H1(i)*120))%H,r=1.5+H1(i*1.7)*4;c.globalAlpha=.7;c.fillStyle='#ffffff';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();
  PST={bloom:.14,bok:[12,93,['#ffffff','#c8d8ff'],.6,{y0:200,y1:1500}],motes:0,grade:['#8ab0ff',.05]};};
D4.india=(c,t,lt,k)=>{setL(.2,-.9,'#fff0b0','#0a2a1a');const hy=920;c.fillStyle=LG(c,0,0,0,hy,[[0,'#1a3a3a'],[.6,'#5a8a6a'],[1,'#e0c070']]);c.fillRect(0,0,W,hy);fl(c,pE(760,520,120,120),'#fff4c0',{d:0,i:0,r:0});
  c.fillStyle='#1e5a3a';c.beginPath();c.moveTo(0,hy);for(let x=0;x<=W;x+=30)c.lineTo(x,hy-120-Math.sin(x*.006)*60-H1(x)*20);c.lineTo(W,hy);c.closePath();c.fill();
  c.fillStyle=LG(c,0,hy,0,hy+140,[[0,'#3a8a9a'],[1,'#1a4a5a']]);c.fillRect(0,hy,W,140);c.fillStyle=LG(c,0,hy+140,0,H,[[0,'#2a6a3a'],[1,'#0a1c10']]);c.fillRect(0,hy+140,W,H-hy-140);
  c.strokeStyle='rgba(220,240,255,.25)';c.lineWidth=2;for(let i=0;i<8;i++){const y=hy+20+i*17,ph=(t*40+i*60)%200;c.beginPath();c.moveTo(-200+ph,y);c.lineTo(W,y);c.stroke();}
  for(const [x,h] of [[30,820],[190,660],[930,700],[1060,860],[700,460]])palm3(c,x,hy+420,h,t,'#0e2a18');
  const G=gcam({hy:hy+60,f:1000,hc:1.7});column(c,t,G,8,{x0:-7.6,z:10});riderAt(c,t,G,1.5+lt*.5,10,{wind:.6});
  c.save();c.strokeStyle='rgba(200,230,255,.35)';c.lineWidth=2;for(let i=0;i<160;i++){const x=(H1(i*3.3)*W*1.2+t*120)%(W*1.2)-W*.1,y=(H1(i*5.1)*H+t*1400)%H;c.beginPath();c.moveTo(x,y);c.lineTo(x-10,y+50);c.stroke();}c.restore();
  tag3(c,'ИНД · КРАЙ ОЙКУМЕНЫ',540,560,{s:18,a:cl((lt-.2)/.3)});PST={bloom:.14,bok:[8,95,['#c8ffd8'],.4,{y0:200,y1:1500}],motes:10,grade:['#4aa86a',.05]};};
const EMP=[[19.5,41.8],[26,42],[29,41],[33,42],[38,41],[42,41.5],[47,41],[52,40.5],[56,41.5],[60,42],[66,42.5],[70,41],[73,37],[76,34],[75.5,30],[72,27],[68.5,24],[64,25.5],[58,25.5],[54,26.5],[50,29.5],[48,30],[45,31],[40,29],[35,29.5],[34.5,28],[33.5,24],[30,24],[25,29.5],[25,31.7],[29,31],[32,31.2],[34.5,31.5],[35.5,35],[36,36.6],[31,36.8],[28,36.8],[26.5,38.5],[26.4,40.4],[23.9,40.6],[22.4,36.4],[21,38.3],[20,39.5]];
function empFill(g,a){g.save();g.globalAlpha=a;g.fillStyle='#d8401e';g.beginPath();EMP.forEach((p,i)=>{const [x,y]=mxy(p[0],p[1]);i?g.lineTo(x,y):g.moveTo(x,y);});g.closePath();g.fill();g.globalAlpha=Math.min(1,a*2.4);g.strokeStyle='#b02a14';g.lineWidth=5;g.setLineDash([14,10]);g.stroke();g.restore();}
D4.route=(c,t,lt,k)=>{c.fillStyle='#07080e';c.fillRect(0,0,W,H);const u=ss(0,1.7,lt),img=mapFrame(g=>{empFill(g,.36);routeDraw(g,ROUTE,u,'#d8281e',8);
    for(const [n,d] of [['granicus',.06],['issus',.18],['gaug',.36],['hydasp',.8]]){if(u<d)continue;const [x,y]=mxy(PLC[n][0],PLC[n][1]);g.save();g.translate(x,y);g.strokeStyle='#3a2414';g.lineWidth=5;g.beginPath();g.moveTo(-14,-14);g.lineTo(14,14);g.moveTo(14,-14);g.lineTo(-14,14);g.stroke();g.strokeStyle='#2a9a3a';g.lineWidth=6;g.beginPath();g.moveTo(10,-30);g.lineTo(18,-20);g.lineTo(34,-40);g.stroke();g.restore();}});
  mapTilt(c,img,{E:[lp(-160,320,lt/2.7),-840,-60],T:[lp(-90,320,lt/2.7),0,600],f:1200});
  gold3(c,'0',540,430,200,{a:cl((lt-1.95)/.15),k:E.outB(cl((lt-1.95)/.35)),glint:cl((lt-2.05)/1)});tag3(c,'ПОРАЖЕНИЙ ЗА 11 ЛЕТ ВОЙНЫ',540,570,{s:18,a:cl((lt-2.1)/.2)});
  PST={bloom:.16,bok:[8,97,['#ffe0b0'],.4,{y0:300,y1:1500}],motes:12};};
D4.death=(c,t,lt,k)=>{setL(-.6,-.5,'#9fc0ff','#04060e');c.fillStyle=LG(c,0,0,0,H,[[0,'#04060e'],[.5,'#0c1430'],[1,'#03040a']]);c.fillRect(0,0,W,H);
  c.save();c.beginPath();c.moveTo(640,1000);c.lineTo(640,560);c.arc(820,560,180,Math.PI,0);c.lineTo(1000,1000);c.closePath();c.fillStyle=LG(c,0,380,0,1000,[[0,'#2a50b8'],[1,'#12286a']]);c.fill();c.clip();
  fl(c,pE(850,560,60,60),'#f4f8ff',{d:0,i:0,r:0});
  // зиккурат Вавилона ступенями
  c.fillStyle='#0a1430';for(let i=0;i<5;i++){const w=300-i*56,h=60;c.fillRect(820-w/2,1000-(i+1)*h,w,h+2);}c.fillRect(650,960,360,40);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,820,700,0,600,[[0,'rgba(90,140,255,.3)'],[1,'rgba(60,100,220,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.translate(600,1140);c.scale(1.18,1.18);c.translate(-540,-1250);
  fl(c,pR(40,1340,1000,60,10),'#3a2216',{});fl(c,pR(60,1210,960,140,30),'#f2ece0',{d:.35});fl(c,pR(78,1206,220,100,46),'#f8f4ec',{d:.3});
  c.save();c.translate(200,1218);c.rotate(-Math.PI/2);head3(c,0,0,64,0,Object.assign({},COS.alexH,{tilt:0}));c.restore();
  fl(c,pS([[290,1230],[1000,1222],[1012,1366],[280,1376]],.4),'#a8202a',{d:.4,i:.25,ib:20,id:10});c.restore();
  const fl3=.8+.2*Math.sin(t*13)+.1*Math.sin(t*29);c.save();c.translate(980,1030);fl(c,pR(-10,0,20,170,4),'#c8a050',{});c.fillStyle='#f4ecd8';c.fillRect(-14,-60,28,60);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,-80,0,260*fl3,[[0,'rgba(255,200,120,.5)'],[1,'rgba(255,160,80,0)']]);c.fillRect(-300,-380,600,600);c.restore();c.fillStyle='#ffd070';c.beginPath();c.ellipse(0,-82,9,22*fl3,0,0,TAU);c.fill();c.restore();
  gold3(c,'32',300,440,200,{a:cl((lt-.6)/.2),k:E.outB(cl((lt-.6)/.4)),glint:cl((lt-.7)/1.2)});tag3(c,'ГОДА · ВАВИЛОН',300,580,{s:18,a:cl((lt-.75)/.2)});
  PST={bloom:.2,bok:[8,99,['#9fc0ff','#ffd070'],.5,{y0:200,y1:1500}],motes:10,grade:['#3a64c8',.05]};};
D4.empire=(c,t,lt,k)=>{c.fillStyle='#07080e';c.fillRect(0,0,W,H);const fill=ss(.2,2.4,lt),img=mapFrame(g=>{routeDraw(g,ROUTE,1,'rgba(200,40,30,.6)',5);
    g.save();const [cx,cy]=mxy(30,36);g.beginPath();g.arc(cx,cy,fill*2200,0,TAU);g.clip();empFill(g,.42);g.restore();});
  const z=lp(.62,.58,lt/5);mapFlat(c,img,46,34,z);if(lt>2.9){c.fillStyle=`rgba(4,4,10,${ss(2.9,3.5,lt)*.55})`;c.fillRect(0,0,W,H);}
  if(lt>2.95){const yr=Math.round(lp(323,-2026,E.ioC(cl((lt-3.0)/1.1)))),s=yr>0?yr+' ДО Н.Э.':(-yr)+' Н.Э.';const fin=lt>=4.15;gold3(c,fin?'2 300':s,540,500,fin?200:120,{a:cl((lt-2.95)/.15),k:fin?E.outB(cl((lt-4.15)/.35)):1,glint:cl((lt-3.0)/1.5)});if(fin)tag3(c,'ЛЕТ СПУСТЯ',540,640,{s:18,a:cl((lt-4.2)/.2)});}
  PST={bloom:.16,bok:[8,101,['#ffe0b0'],.4,{y0:300,y1:1500}],motes:12};};
D4.ruins=(c,t,lt,k)=>{setL(-.4,-.8,'#fff0d0','#4a2a18');const hy=1180,sx=760,sy=560;sky3(c,t,{hy,sx,sy,sr:.7,pal:'warm',stars:0,clouds:3});fl(c,pE(sx,sy,90,90),'#fff6dc',{d:0,i:0,r:0});
  dunes(c,t,hy,[[[0,'#e8b88a'],[.4,'#b8805a'],[1,'#3a2014']],'255,220,180']);
  for(const [x,h,a] of [[140,620,.04],[380,380,-.05],[860,700,.02],[1000,300,.1]]){c.save();c.translate(x,hy+40);c.rotate(a);fl(c,pR(-40,-h,80,h,6),'#e8d0a8',{d:.35,fx:g=>{g.strokeStyle='rgba(120,90,60,.25)';g.lineWidth=3;for(const dx of [-20,0,20]){g.beginPath();g.moveTo(dx,-h);g.lineTo(dx,0);g.stroke();}}});fl(c,pP([[-46,-h],[46,-h],[30,-h-30],[-10,-h-12]]),'#e8d0a8',{});c.restore();}
  statue3(c,590,1470,.72,t,{rot:-1.22,col:'#cbc2b2'});
  c.fillStyle=LG(c,0,1540,0,H,[[0,'#c89a6a'],[1,'#3a2014']]);c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=20)c.lineTo(x,1660+Math.sin(x*.006)*30+(x>300&&x<840?42*Math.sin((x-300)/540*Math.PI):0));c.lineTo(W,H);c.closePath();c.fill();
  c.save();for(let i=0;i<40;i++){const a=(t*.5+i/40)%1,px=(H1(i)*W+a*600)%W,py=1400+H1(i*3)*300-a*100,r=40+a*120;c.globalAlpha=(1-a)*.2;c.fillStyle=RG(c,px,py,0,r,[[0,'rgba(240,210,170,.8)'],[1,'rgba(240,210,170,0)']]);c.fillRect(px-r,py-r,2*r,2*r);}c.restore();
  PST={sun:[sx,sy],bloom:.16,rays:.3,bok:[10,103,['#fff0d0'],.5,{y0:200,y1:1400}],motes:40};};
// «Каждый полководец, император, завоеватель» — камера идёт вдоль них крупно, потом отъезд: статуя поднимается
const HEIRS=[['ПОЛКОВОДЕЦ','mac',{tun:'#8a2a2a',lino:0,cape:'#5a1a1a',helm:'crest',helmC:'#c8a050',plume:'#b81e2a',sword:'hip'}],
  ['ИМПЕРАТОР','caesar',{tun:'#efe8dc',cape:'#6a3aa8',helm:'laurel',hair:'#2a1a12'}],
  ['ЗАВОЕВАТЕЛЬ','greek',{tun:'#2a3a8a',cape:'#1a2458',hair:'#1a1210',helm:'crest',helmC:'#3a3a48',plume:'#141420',beard:null}]];
D4.heirs=(c,t,lt,k)=>{setL(.2,-1,'#c8d8ff','#04060e');c.fillStyle='#04050c';c.fillRect(0,0,W,H);
  const fx=560*E.ioC(cl((lt-.85)/.55))+560*E.ioC(cl((lt-1.85)/.55)),m=E.ioC(cl((lt-2.9)/.9)),S=lp(2.5,1.9,m),FY=lp(1600,1710,m),sxw=wx=>lp(540+(wx-fx)*2.5,[180,540,900][Math.round(wx/560)],m);
  const rise=E.outC(cl((lt-3.2)/1.1));
  if(rise>0){const ys=lp(2300,700,rise);statue3(c,540,ys,1.5,t,{});plaque3(c,540,ys+112*1.5,1.05,cl((rise-.5)/.4));}
  // v4: луч включается резко, фигура сразу плотная — тёмный силуэт с кромкой света (без «привидения»)
  for(let i=0;i<3;i++){const on=lt>=[.5,1.3,2.3][i];if(!on)continue;const x=sxw(i*560),fl3=cl(1-(lt-[.5,1.3,2.3][i])/.18);c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,x,0,x,FY,[[0,`rgba(170,200,255,${.34+.4*fl3})`],[1,`rgba(170,200,255,${.07+.2*fl3})`]]);c.beginPath();c.moveTo(x-32*S,0);c.lineTo(x+32*S,0);c.lineTo(x+140*S,FY);c.lineTo(x-140*S,FY);c.closePath();c.fill();
    c.fillStyle=RG(c,x,FY,0,170*S,[[0,`rgba(190,215,255,${.45+.4*fl3})`],[1,'rgba(190,215,255,0)']]);c.save();c.translate(x,FY);c.scale(1,.18);c.translate(-x,-FY);c.fillRect(x-170*S,FY-170*S,340*S,340*S);c.restore();c.restore();}
  HEIRS.forEach(([lab,cs,ex],i)=>{const t0=[.5,1.3,2.3][i];if(lt<t0)return;const a=cl((lt-t0)/.25),x=sxw(i*560);if(x<-400||x>W+400)return;
    const fn=g=>{gsh(g,x,FY,70*S,10*S,.5);const f2=()=>manC(g,poseStand(x,FY,S,{neck:rise>0?-.28:-.02,shR:.05}),S,cs,t,ex);if(m>.5&&i===2)mir(g,x,f2);else f2();};
    lay(c,fn,7,{k:'HR'+i,tint:'rgba(170,200,255,1)',ta:1,a:.55});lay(c,fn,0,{k:'HD'+i,tint:'rgba(8,10,22,1)',ta:.86});
    tag3(c,lab,x,lp(1395,FY+44,m),{s:Math.round(lp(21,16,m)),a});});
  PST={bloom:.2,bok:[8,105,['#c8d8ff'],.5,{y0:200,y1:1500}],motes:10,grade:['#3a64c8',.05]};};
// «Цезарь плакал у твоей статуи» — общий план, наезд на него, панель сравнения
D4.caesar=(c,t,lt,k)=>{setL(.3,-.8,'#c8d8ff','#04060e');c.fillStyle=LG(c,0,0,0,H,[[0,'#06081a'],[1,'#02030a']]);c.fillRect(0,0,W,H);
  for(let i=0;i<7;i++){const x=80+i*160;c.fillStyle='rgba(30,50,110,.35)';c.fillRect(x,0,40,H);}
  const m=E.ioC(cl((lt-1.35)/1.4));
  lay(c,g=>statue3(g,lp(640,860,m),lp(760,640,m),lp(1.35,1.55,m),t,{}),lp(0,5,m),{k:'CSS'});
  if(m>0){c.fillStyle=`rgba(2,4,14,${.35*m})`;c.fillRect(0,0,W,H);}
  const cx=lp(310,390,m),cy=lp(1470,1090,m),cs=lp(1.25,1.82,m);
  bust3(c,cx,cy,cs,t,{hair:'#2a1a12',tun:'#f0e8dc',cloak:'#c8641e',skin:'#d8a274',eyeC:'#3a2416',worry:.9,look:[lp(.6,.25,m),lp(-.6,-.2,m)],eyeS:.86});
  const ty=cy+(-6+((t*.8)%1)*90)*cs;c.fillStyle='rgba(170,215,255,.9)';c.beginPath();c.ellipse(cx+40*cs,ty,6*cs,11*cs,0,0,TAU);c.fill();
  if(lt>2.0){const a=cl((lt-2.0)/.4),aA=cl((lt-2.9)/.3),aC=cl((lt-4.1)/.3);c.save();c.globalAlpha=a;c.fillStyle='rgba(10,14,30,.9)';c.strokeStyle='rgba(120,150,220,.55)';c.lineWidth=2.5;c.beginPath();c.roundRect(48,186,984,400,12);c.fill();c.stroke();
    font(c,{f:'J',w:600,s:24,ls:4});c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='rgba(200,210,240,.7)';c.fillText('В 32 ГОДА',88,240);
    c.globalAlpha=a*aA;font(c,{f:'O',w:700,s:58});c.fillStyle='#ffb84a';c.fillText('АЛЕКСАНДР',88,318);c.fillStyle='#e8a030';c.fillRect(88,340,900*ss(2.9,3.8,lt),34);font(c,{f:'J',w:700,s:21,ls:2});c.fillStyle='#2a1406';if(lt>3.3)c.fillText('ПОКОРИЛ ВЕСЬ ИЗВЕСТНЫЙ МИР',104,365);
    c.globalAlpha=a*aC;font(c,{f:'O',w:700,s:58});c.fillStyle='#9fb8ff';c.fillText('ЦЕЗАРЬ',88,468);c.fillStyle='#5a7ac8';c.fillRect(88,490,30*ss(4.1,4.5,lt),34);font(c,{f:'J',w:700,s:21,ls:2});c.fillStyle='rgba(200,215,255,.92)';c.fillText('КВЕСТОР В ИСПАНИИ',134,515);c.restore();}
  PST={bloom:.18,bok:[8,107,['#c8d8ff'],.5,{y0:200,y1:1500}],motes:10,grade:['#3a64c8',.05]};};
// «Тебя звали Александр. А мир назвал тебя Великим»
D4.final=(c,t,lt,k)=>{setL(0,-1,'#ffe0a0','#04060e');c.fillStyle=LG(c,0,0,0,H,[[0,'#060610'],[1,'#020205']]);c.fillRect(0,0,W,H);
  const g=ss(2.9,3.9,lt);if(g>0){burst3(c,540,640,22,1500,.3*g,t*.05,'#ffd890',10);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,640,0,760,[[0,`rgba(255,200,110,${.42*g})`],[1,'rgba(255,170,80,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.save();c.strokeStyle=`rgba(255,210,120,${.55*g})`;c.lineWidth=3;c.beginPath();c.arc(540,600,440,0,TAU);c.stroke();c.fillStyle=`rgba(255,200,110,${.6*g})`;for(let i=0;i<12;i++){const a=i/12*TAU+t*.05;c.save();c.translate(540+Math.cos(a)*470,600+Math.sin(a)*470);c.rotate(a+Math.PI/2);c.beginPath();c.moveTo(0,-26);c.lineTo(14,6);c.lineTo(-14,6);c.closePath();c.fill();c.restore();}c.restore();}
  statue3(c,540,lp(830,790,k),1.32,t,{col:mixh('#d3d7de','#ecd29a',g*.85)});
  c.fillStyle=LG(c,0,1180,0,H,[[0,'rgba(2,2,5,0)'],[.25,'rgba(2,2,5,.75)'],[1,'rgba(2,2,5,.95)']]);c.fillRect(0,1180,W,H-1180);
  if(lt>1.76){const a=E.outB(cl((lt-1.76)/.5));gold3(c,'АЛЕКСАНДР',540,1440,132,{k:a,a:cl((lt-1.76)/.2),glint:cl((lt-1.9)/1)});}
  if(lt>3.82){const a=E.outB(cl((lt-3.82)/.5));gold3(c,'ВЕЛИКИЙ',540,1600,150,{k:a,a:cl((lt-3.82)/.2),glint:cl((lt-3.95)/1)});c.fillStyle='#e8b040';c.fillRect(540-300*a,1700,600*a,8);}
  if(lt>4.9){c.fillStyle=`rgba(0,0,0,${ss(4.9,5.1,lt)*.85})`;c.fillRect(0,0,W,H);}
  PST={bloom:.24,bok:[10,109,['#ffd890','#c8d8ff'],.5,{y0:200,y1:1500}],motes:20};};
