"use strict";
/* «Александр» v3 — главы 2–5 (02.12; Андрей: «сделай фулл 2-минутный ролик»). Тот же сюжет и приёмы, что у Династии, рисовка и текст наши.
   Наборы: дворец ночью, зал-шахматка, карта-пергамент (плоско и в 3D), храм с коленопреклонёнными, Персеполь с Дарием на троне,
   море и корабль, Гордиев узел, скрижаль «ПРАВИЛА», Египет. Сцены — D4.<имя>, подключаются в alx3.js. */

/* ================= карта-пергамент ================= */
let MAPT=null;const MLON=[12,80],MLAT=[22,46.5],MW=2000,MH=1000;
const mxy=(lon,lat)=>[(lon-MLON[0])/(MLON[1]-MLON[0])*MW,(MLAT[1]-lat)/(MLAT[1]-MLAT[0])*MH];
const SEAS=[
 [[12,40.5],[16,40.3],[19.3,40],[20.2,39.2],[21,38.3],[21.6,37.2],[22.4,36.4],[22.9,36.6],[23.2,37.3],[24,37.9],[23.9,38.6],[22.9,39.4],[22.7,40.4],[23.9,40.6],[25.4,40.9],[26.4,40.4],[26.6,39.6],[26.8,38.6],[27.3,37.6],[28,36.8],[29.6,36.3],[31,36.8],[32.6,36.1],[34.6,36.8],[36.1,36.8],[35.8,35.4],[35.5,34],[35,33],[34.5,31.6],[33.4,31.1],[32,31.2],[31,31.6],[30,31.3],[28,31],[25,31.7],[20.5,32.6],[15,32.2],[12,33.2]],
 [[28,41.2],[29.2,41.2],[31,41.1],[33,42],[35,42],[36.5,41.3],[38.5,40.9],[41.5,41.5],[41.8,42.6],[40,43.5],[38,44.5],[36.5,45.2],[33.5,44.5],[32,45.6],[30.5,46.1],[29.6,45],[28.6,44],[28,43]],
 [[47,44],[48.8,46.1],[51,46.2],[53,44.4],[52.6,42.2],[54,40.2],[53.8,38],[51,36.8],[49.5,37.5],[48.8,38.6],[49.3,40.5],[48,42.2]],
 [[48,30],[49.5,29.6],[50.6,28.6],[51.6,27.6],[54,26.6],[56.1,27.1],[56.5,26],[55.2,24.6],[53,24.2],[51.6,24.6],[51,26],[50,26.3],[49,27.6],[48,29.2]],
 [[32.5,29.9],[33.2,28.1],[34.3,27.2],[35.5,25.2],[36.6,23],[37.4,22],[38.8,22],[38.2,23.8],[37,25.6],[35.3,27.8],[34.7,29.4],[34.2,28.4],[33.6,28.2]],
 [[56.5,26],[57.6,25.5],[59,25.4],[61.6,25.2],[64,25.3],[66.6,25.4],[67.4,24.5],[68.6,23.5],[70.2,22.6],[72,22],[56,22],[56.3,24]]];
const ISL=[[[23.5,35.3],[24.5,35.6],[26.3,35.3],[25,35],[23.6,35.1]],[[32.3,34.9],[33.2,35.6],[34.6,35.6],[33.8,35.1],[32.8,34.6]],[[23.4,38.8],[24.6,38.6],[24.2,38.2]],[[26,39.3],[26.6,39.4],[26.4,38.9]]];
const PLC={pella:[22.5,40.8,'ПЕЛЛА'],athens:[23.7,38,'АФИНЫ'],thebes:[23.3,38.3,'ФИВЫ'],corinth:[22.9,37.9,'КОРИНФ'],sparta:[22.4,37.1,'СПАРТА'],aegae:[22.3,40.5,''],
  granicus:[27.3,40.2,'ГРАНИК'],gordion:[32,39.6,'ГОРДИОН'],issus:[36.2,36.8,'ИСС'],tyre:[35.2,33.3,'ТИР'],memphis:[31.2,29.9,'МЕМФИС'],alex:[29.9,31.2,'АЛЕКСАНДРИЯ'],
  gaug:[43.3,36.4,'ГАВГАМЕЛЫ'],babylon:[44.4,32.5,'ВАВИЛОН'],susa:[48.3,32.2,'СУЗЫ'],persep:[52.9,29.9,'ПЕРСЕПОЛЬ'],ecbat:[48.5,34.8,'ЭКБАТАНЫ'],
  bactra:[66.9,36.8,'БАКТРЫ'],samark:[67,39.7,'МАРАКАНДА'],hindu:[69.5,35.6,'ГИНДУКУШ'],taxila:[72.8,33.7,'ТАКСИЛА'],hydasp:[73.7,32.9,'ГИДАСП'],gedros:[62,26.5,'ГЕДРОСИЯ']};
const ROUTE=['pella','granicus','gordion','issus','tyre','memphis','alex','memphis','gaug','babylon','susa','persep','ecbat','bactra','samark','bactra','hindu','taxila','hydasp','gedros','persep','babylon'];
function mapTex(){if(MAPT)return MAPT;MAPT=mkc(MW,MH);const g=MAPT.getContext('2d');
  g.fillStyle=LG(g,0,0,MW,MH,[[0,'#ebcd9a'],[.5,'#e2bd84'],[1,'#d4a96c']]);g.fillRect(0,0,MW,MH);
  for(let i=0;i<9000;i++){const x=H1(i*1.31)*MW,y=H1(i*2.77)*MH,a=.05+.08*H1(i*3.9);g.fillStyle=H1(i*5.1)<.5?`rgba(120,80,40,${a})`:`rgba(255,240,210,${a})`;g.fillRect(x,y,1+H1(i)*2,1+H1(i*7)*2);}
  g.fillStyle=RG(g,MW/2,MH/2,MH*.3,MW*.7,[[0,'rgba(90,50,20,0)'],[1,'rgba(90,50,20,.35)']]);g.fillRect(0,0,MW,MH);
  // сетка
  g.strokeStyle='rgba(110,70,30,.12)';g.lineWidth=1.5;for(let lo=15;lo<80;lo+=5){const [x]=mxy(lo,30);g.beginPath();g.moveTo(x,0);g.lineTo(x,MH);g.stroke();}for(let la=25;la<46;la+=5){const [,y]=mxy(30,la);g.beginPath();g.moveTo(0,y);g.lineTo(MW,y);g.stroke();}
  const path=(q)=>{g.beginPath();q.forEach((p,i)=>{const [x,y]=mxy(p[0],p[1]);i?g.lineTo(x,y):g.moveTo(x,y);});g.closePath();};
  for(const q of SEAS){path(q);g.save();g.clip();g.fillStyle='#3e8fd0';g.fillRect(0,0,MW,MH);g.restore();
    path(q);g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=10;g.stroke();path(q);g.strokeStyle='#6a4220';g.lineWidth=2.6;g.stroke();}
  for(const q of ISL){path(q);g.fillStyle='#e0b97e';g.fill();g.strokeStyle='#6a4220';g.lineWidth=2;g.stroke();}
  // реки
  g.strokeStyle='#4a92d0';g.lineCap='round';for(const [w,q] of [[4,[[31.2,30.2],[31,28],[31.4,26],[32.6,24],[32.9,22]]],[3,[[38.5,39.5],[40.5,37],[42.5,35],[44.4,32.5],[46.5,31],[48,30.1]]],[3,[[42.5,38],[43,36.5],[44,34.5],[45.8,32.5],[47.5,30.5]]],[4,[[74.5,35.8],[72.8,33.7],[71.5,31],[70,28],[68.5,25],[68,23.8]]]]){g.lineWidth=w;g.beginPath();q.forEach((p,i)=>{const [x,y]=mxy(p[0],p[1]);i?g.lineTo(x,y):g.moveTo(x,y);});g.stroke();}
  // горы значками
  g.strokeStyle='rgba(110,66,30,.45)';g.lineWidth=2.5;for(const [lo,la,n] of [[34,38.5,6],[44,37.8,8],[50,33,7],[57,35,6],[66,35.5,9],[70,35.8,8],[42,40.5,6]])for(let i=0;i<n;i++){const [x,y]=mxy(lo+(H1(i*3+lo)-.5)*5,la+(H1(i*5+la)-.5)*2.4);g.beginPath();g.moveTo(x-11,y+6);g.lineTo(x,y-8);g.lineTo(x+11,y+6);g.stroke();}
  // подписи
  g.textAlign='center';g.textBaseline='middle';
  for(const [txt,lo,la,sz] of [['МАКЕДОНИЯ',22.6,41.6,24],['ГРЕЦИЯ',21.8,38.9,22],['ФРАКИЯ',26,41.9,20],['МАЛАЯ АЗИЯ',32.5,38.6,28],['ЕГИПЕТ',29.5,26.8,30],['АРАВИЯ',44,26,30],['ВАВИЛОНИЯ',44.5,34,22],['ПЕРСИЯ',55,31.5,34],['БАКТРИЯ',66.5,38.4,24],['ИНДИЯ',75,28,32],['СКИФИЯ',45,45,24],['МОРЕ',19,35,22]]){const [x,y]=mxy(lo,la);g.font=`600 ${sz}px Play`;g.letterSpacing='6px';g.fillStyle='rgba(90,56,26,.62)';g.fillText(txt,x,y);}
  g.letterSpacing='0px';for(const k in PLC){const [lo,la,nm]=PLC[k];if(!nm)continue;const [x,y]=mxy(lo,la);g.fillStyle='#5a3418';g.beginPath();g.arc(x,y,5,0,TAU);g.fill();g.font='600 15px JBM';g.fillStyle='rgba(70,40,18,.85)';g.fillText(nm,x,y+17);}
  // роза ветров
  const [rx,ry]=mxy(76,24.5);g.save();g.translate(rx,ry);g.strokeStyle='rgba(70,40,18,.6)';g.lineWidth=2;g.beginPath();g.arc(0,0,46,0,TAU);g.stroke();for(let i=0;i<8;i++){const a=i/8*TAU-Math.PI/2,l=i%2?30:62;g.fillStyle=i%2?'rgba(70,40,18,.5)':'rgba(70,40,18,.8)';g.beginPath();g.moveTo(Math.cos(a)*l,Math.sin(a)*l);g.lineTo(Math.cos(a+.25)*9,Math.sin(a+.25)*9);g.lineTo(Math.cos(a-.25)*9,Math.sin(a-.25)*9);g.closePath();g.fill();}g.font='700 20px Play';g.fillStyle='rgba(70,40,18,.85)';g.fillText('N',0,-78);g.restore();
  return MAPT;}
// карта с надстройками за кадр: fn(g) рисует маршрут/флаги на копии
function mapFrame(fn){const g=pcv('MAPF',MW,MH);g.drawImage(mapTex(),0,0);if(fn)fn(g);return g.canvas;}
// маршрут по точкам до доли k: пунктир, красный
function routeDraw(g,keys,k,col='#c8281e',w=6){const pts=keys.map(n=>mxy(PLC[n][0],PLC[n][1]));let L=0;const seg=[];for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);L+=d;}
  let rem=L*k;g.save();g.strokeStyle=col;g.lineWidth=w;g.setLineDash([16,11]);g.lineCap='round';g.beginPath();g.moveTo(pts[0][0],pts[0][1]);let last=pts[0];
  for(let i=1;i<pts.length&&rem>0;i++){const d=seg[i-1],u=Math.min(1,rem/d);last=[lp(pts[i-1][0],pts[i][0],u),lp(pts[i-1][1],pts[i][1],u)];g.lineTo(last[0],last[1]);rem-=d;}g.stroke();g.restore();return last;}
// флажок-булавка на карте (в координатах карты)
function pinFlag(g,x,y,col,s=1,t=0){g.save();g.strokeStyle='#3a2414';g.lineWidth=3*s;g.beginPath();g.moveTo(x,y);g.lineTo(x,y-58*s);g.stroke();const w=Math.sin(t*5+x)*3*s;g.fillStyle=col;g.beginPath();g.moveTo(x,y-58*s);g.lineTo(x+40*s,y-50*s+w);g.lineTo(x,y-38*s);g.closePath();g.fill();g.fillStyle='rgba(255,220,120,.9)';g.beginPath();g.arc(x+13*s,y-48*s,4*s,0,TAU);g.fill();g.fillStyle='rgba(30,16,8,.5)';g.beginPath();g.ellipse(x,y,7*s,3*s,0,0,TAU);g.fill();g.restore();}
// показать карту: плоско (центр lon/lat, масштаб) или в 3D (наклон)
function mapFlat(c,img,lon,lat,z){const [mx,my]=mxy(lon,lat);c.save();c.translate(540,960);c.scale(z,z);c.translate(-mx,-my);c.drawImage(img,0,0);c.restore();}
function mapTilt(c,img,o){const cam=cam3(lookAt(o.E,o.T,o.f||1300));c.save();texPlane(c,cam,img,[-MW/2,0,MH],[MW,0,0],[0,0,-MH],10,8);c.restore();return (lon,lat,h=0)=>{const [mx,my]=mxy(lon,lat);return cam.P(-MW/2+mx,-h,MH-my);};}

/* ================= дворец ночью: арки, колонны, светящийся проём ================= */
function palace(c,t,o={}){c.fillStyle=LG(c,0,0,0,H,[[0,'#060a1c'],[.5,'#0c1638'],[1,'#050814']]);c.fillRect(0,0,W,H);
  const fy=o.fy??1080;c.fillStyle=LG(c,0,fy,0,H,[[0,'#16244e'],[1,'#04060e']]);c.fillRect(0,fy,W,H-fy);
  for(const [x,w,glow] of (o.arches||[[540,300,1]])){const top=fy-620;c.save();c.beginPath();c.moveTo(x-w/2,fy);c.lineTo(x-w/2,top+w/2);c.arc(x,top+w/2,w/2,Math.PI,0);c.lineTo(x+w/2,fy);c.closePath();
    c.fillStyle=glow?LG(c,x,top,x,fy,[[0,'#3a6ad8'],[.6,'#2a4ec0'],[1,'#1a3080']]):'#0a1230';c.fill();c.restore();
    if(glow){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,fy-200,0,w*1.6,[[0,'rgba(90,140,255,.35)'],[1,'rgba(60,100,220,0)']]);c.fillRect(x-w*1.6,fy-700,w*3.2,900);
      c.fillStyle=LG(c,x,fy,x,fy+260,[[0,'rgba(90,140,255,.35)'],[1,'rgba(90,140,255,0)']]);c.beginPath();c.moveTo(x-w/2,fy);c.lineTo(x+w/2,fy);c.lineTo(x+w*.9,fy+260);c.lineTo(x-w*.9,fy+260);c.closePath();c.fill();c.restore();}}
  for(const x of (o.cols||[80,1000])){fl(c,pR(x-46,fy-900,92,900,4),'#101c44',{d:.3});fl(c,pR(x-60,fy-940,120,46,4),'#16245a',{});fl(c,pR(x-56,fy-40,112,40,4),'#14224e',{});
    c.fillStyle='rgba(90,140,255,.18)';c.fillRect(x+30,fy-900,8,900);}}

/* ================= храм с колоннами и коленопреклонёнными ================= */
function temple(c,t,o){const bx=o.x??540,by=o.y??1000,s=o.s??1;c.save();c.translate(bx,by);c.scale(s,s);
  fl(c,pP([[-420,-560],[420,-560],[0,-760]]),'#f2e4c8',{d:.3});fl(c,pP([[-360,-580],[360,-580],[0,-730]]),'#e6d2ae',{d:.25});
  fl(c,pR(-440,-570,880,40,4),'#eadbbd',{});fl(c,pR(-440,-90,880,40,4),'#e2cfac',{});fl(c,pR(-470,-50,940,50,4),'#d8c39c',{});
  for(let i=0;i<8;i++){const x=-385+i*110;fl(c,pR(x-28,-530,56,440,6),'#f4e8d2',{d:.35,fx:g=>{g.strokeStyle='rgba(120,90,60,.18)';g.lineWidth=3;for(const dx of [-12,0,12]){g.beginPath();g.moveTo(x+dx,-528);g.lineTo(x+dx,-92);g.stroke();}}});
    if(i<7){const fx=x+55;flag3(c,fx-30,-500,60,300,t*.3,'#b8202a',{amp:.03,ph:i,pole:0});}}
  c.restore();}

/* ================= верёвочный узел ================= */
function rope3(c,q,w,o={}){c.save();c.lineCap='round';c.lineJoin='round';const pth=()=>{c.beginPath();c.moveTo(q[0][0],q[0][1]);for(let i=1;i<q.length-2;i+=3)c.bezierCurveTo(q[i][0],q[i][1],q[i+1][0],q[i+1][1],q[i+2][0],q[i+2][1]);};
  pth();c.strokeStyle='rgba(30,14,6,.55)';c.lineWidth=w*1.12;c.stroke();pth();c.strokeStyle=o.col||'#c49a58';c.lineWidth=w;c.stroke();
  c.save();c.translate(-w*.12,-w*.16);pth();c.strokeStyle='rgba(255,236,190,.35)';c.lineWidth=w*.32;c.stroke();c.restore();
  pth();c.setLineDash([w*.16,w*.22]);c.strokeStyle='rgba(90,56,24,.55)';c.lineWidth=w*.86;c.stroke();c.restore();}
const KNOT=[];(function(){for(let i=0;i<9;i++){const a=i/9*TAU,r=60+H1(i*3.1)*90,q=[[Math.cos(a)*r*1.6,Math.sin(a)*r*1.1]];for(let j=0;j<6;j++){const b=a+(j+1)*.9+H1(i*7+j)*.6,rr=40+H1(i*11+j*3)*150;q.push([Math.cos(b)*rr*1.5,Math.sin(b)*rr*1.05]);}q.push([Math.cos(a+5.8)*r*1.4,Math.sin(a+5.8)*r]);KNOT.push(q);}})();
function knot3(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);c.rotate((o.rot||0)+Math.sin(t*.3)*.04);
  rope3(c,[[-700,40],[-450,10],[-300,30],[-150,20]],70,{col:'#a8803e'});rope3(c,[[150,-10],[300,0],[450,-30],[700,-10]],70,{col:'#a8803e'});
  const sp=o.split||0;for(let i=0;i<KNOT.length;i++){const side=i%2?1:-1;c.save();if(sp)c.translate(side*sp*260,sp*sp*120+side*sp*40),c.rotate(side*sp*.5);rope3(c,KNOT[i],54,{col:i%3?'#c49a58':'#b88a48'});c.restore();}
  c.restore();}

/* ================= корабль ================= */
function ship3(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);const rk=Math.sin(t*1.3)*.02;c.rotate(rk);
  c.strokeStyle='#3a2416';c.lineWidth=12;c.beginPath();c.moveTo(-40,0);c.lineTo(-40,-560);c.stroke();
  fl(c,pS([[-300,-520],[220,-520],[230,-150],[-290,-150]],.4),'#efe2c4',{d:.35,fx:g=>{g.fillStyle='rgba(184,32,42,.85)';g.beginPath();g.arc(-35,-330,62,0,TAU);g.fill();}});
  fl(c,pS([[-560,-60],[380,-70],[520,-150],[560,-210],[470,-120],[400,40],[-480,50]],.5),'#5a3420',{d:.4,i:.3,ib:14,id:7});
  c.fillStyle='#e8d6b0';for(let i=0;i<11;i++){c.beginPath();c.arc(-430+i*72,-26,16,0,TAU);c.fill();}c.fillStyle='#c8202a';for(let i=0;i<11;i++){c.beginPath();c.arc(-430+i*72,-26,7,0,TAU);c.fill();}
  fl(c,pE(330,-40,26,15),'#f4ecdc',{});c.fillStyle='#120a08';c.beginPath();c.arc(338,-40,9,0,TAU);c.fill();
  c.strokeStyle='rgba(60,36,20,.7)';c.lineWidth=5;for(let i=0;i<9;i++){c.beginPath();c.moveTo(-380+i*85,10);c.lineTo(-420+i*85+Math.sin(t*3+i)*12,110);c.stroke();}
  c.restore();}
function sea3(c,t,hy,sx){c.fillStyle=LG(c,0,hy,0,H,[[0,'#f2a060'],[.06,'#5a6aa8'],[.3,'#2a3a78'],[1,'#0c1230']]);c.fillRect(0,hy,W,H-hy);
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<40;i++){const y=hy+8+Math.pow(i/40,1.8)*900,w=40+i*14,x=sx+(H1(i*3.3)-.5)*(60+i*16)+Math.sin(t*1.2+i)*10;c.fillStyle=`rgba(255,200,140,${.5-i*.011})`;c.fillRect(x-w/2,y,w,2+i*.25);}c.restore();
  c.strokeStyle='rgba(160,180,255,.18)';c.lineWidth=2;for(let i=0;i<70;i++){const y=hy+20+Math.pow(H1(i*2.1),1.6)*900,x=H1(i*5.7)*W+Math.sin(t+i)*12,w=20+H1(i)*60*(y-hy)/400;c.beginPath();c.moveTo(x-w,y);c.quadraticCurveTo(x,y-4,x+w,y);c.stroke();}}

/* ================= скрижаль ================= */
function tablet3(c,x,y,s,crack,shatter,t){c.save();c.translate(x,y);c.scale(s,s);
  if(shatter<=0){fl(c,pR(-250,-330,500,660,22),'#9aa2b0',{d:.35,i:.3,ib:20,id:8,fx:g=>{g.fillStyle='rgba(255,255,255,.06)';for(let i=0;i<300;i++)g.fillRect(-250+H1(i)*500,-330+H1(i*3)*660,3,3);}});
    c.strokeStyle='rgba(50,56,70,.6)';c.lineWidth=6;c.strokeRect(-226,-306,452,612);
    font(c,{f:'O',w:700,s:76});c.textAlign='center';c.textBaseline='middle';c.fillStyle='#3a404e';c.fillText('ПРАВИЛА',0,-238);c.fillStyle='rgba(255,255,255,.25)';c.fillText('ПРАВИЛА',-2,-241);
    font(c,{f:'P',w:700,s:30});c.textAlign='left';for(let i=0;i<7;i++){const yy=-150+i*62;c.fillStyle='#3a404e';c.fillText(['I','II','III','IV','V','VI','VII'][i],-196,yy);c.fillRect(-120,yy-3,100+H1(i)*40,7);c.fillRect(10+H1(i*3)*20,yy-3,90+H1(i*5)*80,7);}
    if(crack>0){c.strokeStyle='rgba(20,22,30,.9)';c.lineWidth=4;for(let i=0;i<9;i++){const a=i/9*TAU+.3,L=crack*(200+H1(i*7)*230);c.beginPath();c.moveTo(20,20);let px=20,py=20;for(let j=1;j<=5;j++){const u=j/5*L;px=20+Math.cos(a+Math.sin(j*2.3+i)*.25)*u;py=20+Math.sin(a+Math.sin(j*2.3+i)*.25)*u;c.lineTo(px,py);}c.stroke();}}}
  else{for(let i=0;i<18;i++){const a=i/18*TAU,r=60+H1(i*3)*180,cx=Math.cos(a)*r*.8,cy=Math.sin(a)*r,vx=Math.cos(a)*(400+H1(i)*500),vy=Math.sin(a)*(300+H1(i*2)*400)+shatter*500;c.save();c.translate(cx+vx*shatter,cy+vy*shatter);c.rotate(shatter*(H1(i*5)-.5)*6);c.globalAlpha=1-shatter*.6;
    fl(c,pP([[-60,-50],[50+H1(i)*30,-60],[70,40],[-40,70]]),'#9aa2b0',{d:.35});c.restore();}}
  c.restore();}

/* ================= Египет: пирамиды, пальмы, аллея ================= */
function palm3(c,x,y,h,t,col='#1c120c'){c.save();c.strokeStyle=col;c.lineWidth=h*.045;c.lineCap='round';c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+h*.12,y-h*.5,x+h*.05,y-h);c.stroke();const tx=x+h*.05,ty=y-h;
  c.fillStyle=col;for(let i=0;i<8;i++){const a=-Math.PI/2+(i-3.5)*.42+Math.sin(t*1.2+i)*.04,L=h*.42;c.beginPath();c.moveTo(tx,ty);c.quadraticCurveTo(tx+Math.cos(a)*L*.6,ty+Math.sin(a)*L*.6-h*.08,tx+Math.cos(a)*L,ty+Math.sin(a)*L+h*.12);c.quadraticCurveTo(tx+Math.cos(a)*L*.55,ty+Math.sin(a)*L*.55,tx,ty);c.fill();}c.restore();}
function pyramid3(c,x,y,w,h){fl(c,pP([[x-w/2,y],[x,y-h],[x+w*.08,y]]),'#e0a050',{d:.2});fl(c,pP([[x+w*.08,y],[x,y-h],[x+w/2,y]]),'#b8783a',{d:.25});}

/* ================= сцены ================= */
// v4: убийца в выпаде с кинжалом, Филипп выгибается от удара, колени подламываются, тело оседает (без «доски»)
function lerpPose(A,B,u){const R={};for(const k in A){const a=A[k],b=B[k];R[k]=Array.isArray(a)?[lp(a[0],b[0],u),lp(a[1],b[1],u)]:(typeof a==='number'?lp(a,b,u):a);}return R;}
D4.philip=(c,t,lt,k)=>{setL(.6,-.6,'#9fc0ff','#060a1c');const hit=1.15,fy=1010,ps=1.22,as=1.28,px=lp(180,410,ss(0,hit+.1,lt));
  const imp=ss(hit-.04,hit+.02,lt)*(1-ss(hit+.02,hit+.5,lt)),z=1.02+.03*k+.05*ss(hit-.1,hit+.3,lt);
  c.save();c.translate(540+Math.sin(t*61)*9*imp,800+Math.cos(t*53)*6*imp);c.scale(z,z);c.translate(-540,-800);
  palace(c,t,{fy:1000,arches:[[330,340,1],[820,240,0]],cols:[70,600,1040]});
  // Филипп
  const W0=poseWalk(Math.min(lt,hit),{s:ps,x0:180,v:200,floor:fy,T:.95}),pxh=W0.pel[0];
  const P1=Object.assign({},W0,{pel:[pxh+8,W0.pel[1]-7],lean:-.16,neck:-.6,shL:-1.15,elL:-.55,shR:-.95,elR:-.75}),
        P2={pel:[pxh+34,fy-(MB.thigh+18)*ps],lean:.62,neck:.5,shL:.3,elL:.35,shR:.55,elR:.3,ankL:W0.ankL,ankR:W0.ankR,ftL:-.4,ftR:0},
        P3={pel:[pxh+30,fy-(MB.thigh*.86)*ps],lean:1.08,neck:.75,shL:.95,elL:.2,shR:-.25,elR:.45,ankL:[pxh-62*ps,fy-8*ps],ankR:[pxh-40*ps,fy-7*ps],ftL:-1.45,ftR:-1.45};
  const P=lt<hit?poseWalk(lt,{s:ps,x0:180,v:200,floor:fy,T:.95}):lt<hit+.22?lerpPose(W0,P1,E.outC(cl((lt-hit)/.22))):lt<hit+.72?lerpPose(P1,P2,E.ioC(cl((lt-hit-.22)/.5))):lerpPose(P2,P3,E.ioC(cl((lt-hit-.72)/.5)));
  if(lt>hit+.6){const bk=cl((lt-hit-.6)/.9);c.fillStyle=`rgba(150,10,20,${.85*bk})`;c.beginPath();c.ellipse(pxh+40,fy-2,40+90*bk,6+9*bk,0,0,TAU);c.fill();}
  manC(c,P,ps,'philip',t,{capeL:lp(150,62,ss(hit+.2,hit+.8,lt))});
  // убийца: бег, выпад, кинжал назад
  const tipX=pxh-14*ps,ax1=tipX-305,R0=poseWalk(Math.min(lt,.9),{s:as,x0:-300,v:390,floor:fy,T:.48,lean:.3,lift:40,arm:.65}),
        L1={pel:[ax1,fy-150*as],lean:.55,neck:-.22,shL:-.75,elL:.65,shR:1.52,elR:.02,ankL:[ax1-112*as,fy-8*as],ankR:[ax1+82*as,fy-8*as],ftL:-.3,ftR:0},
        L2={pel:[ax1-10,fy-160*as],lean:.3,neck:-.05,shL:-.4,elL:.5,shR:.85,elR:-.75,ankL:[ax1-112*as,fy-8*as],ankR:[ax1+82*as,fy-8*as],ftL:-.3,ftR:0};
  const A=lt<.9?poseWalk(lt,{s:as,x0:-300,v:390,floor:fy,T:.48,lean:.3,lift:40,arm:.65}):lt<hit?lerpPose(R0,L1,E.outC(cl((lt-.9)/(hit-.9)))):lerpPose(L1,L2,E.ioC(cl((lt-hit-.3)/.6)));
  const swA=lt<.9?-.9:lt<hit?lp(-.5,0,cl((lt-.9)/(hit-.9))):lp(0,-.9,cl((lt-hit-.3)/.6));
  manC(c,A,as,'dark',t,{sword:'hand',swA});
  if(imp>0){c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(255,60,50,${.35*imp})`;c.fillRect(0,0,W,H);c.restore();}
  c.restore();
  bust3(c,710,1380,1.5,t,{hair:'#e3b04a',tun:'#20263c',cloak:'#32406e',skin:'#e6b08a',eyeC:'#3a64c8',worry:lp(.15,.95,ss(hit,hit+.35,lt)),look:[-.45,-.15],ph:2,eyeS:.9,cl:lt>hit+.05&&lt<hit+.13?.9:0});
  gold3(c,'20',200,330,160,{a:cl((lt-.05)/.2),glint:cl(lt/1.2)});tag3(c,'ЛЕТ · НАСЛЕДНИК',205,438,{s:18,a:cl((lt-.15)/.2)});
  PST={bloom:.16,bok:[10,41,['#9fc0ff','#ffffff'],.5,{y0:200,y1:1500}],motes:12,grade:['#3a64c8',.05]};};
D4.plots=(c,t,lt,k)=>{setL(.2,-1,'#8fb0ff','#05070f');c.fillStyle='#03050c';c.fillRect(0,0,W,H);const G=gcam({hy:560,f:900,hc:6.5,z0:-lt*.5});
  for(let j=0;j<26;j++)for(let i=-12;i<12;i++){const X0=i*1.6,X1=X0+1.6,Z0=3+j*1.6,Z1=Z0+1.6,a=G.P(X0,Z0),b=G.P(X1,Z0),cc=G.P(X1,Z1),d=G.P(X0,Z1),f=cl(1-(Z0-3)/40);c.fillStyle=(i+j)%2?`rgba(24,38,80,${f})`:`rgba(10,16,40,${f})`;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(cc[0],cc[1]);c.lineTo(d[0],d[1]);c.closePath();c.fill();}
  const C=[0,10],[cx,cy,cs]=G.P(C[0],C[1]);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,cx,cy,0,420,[[0,'rgba(140,170,255,.32)'],[1,'rgba(100,130,255,0)']]);c.fillRect(cx-500,cy-600,1000,900);c.restore();
  const ring=ss(2.1,2.5,lt);if(ring>0){c.save();c.strokeStyle=`rgba(220,40,40,${.9*ring})`;c.lineWidth=6;c.shadowColor='rgba(255,40,40,.8)';c.shadowBlur=16;c.beginPath();for(let i=0;i<=64;i++){const a=i/64*TAU,[x,y]=G.P(C[0]+Math.cos(a)*3.6*ring,C[1]+Math.sin(a)*3.6*ring);i?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();c.restore();}
  const sh=[];for(let i=0;i<7;i++){const a=i/7*TAU+lt*.35,r=lp(6.5,3.9,ss(2.2,3.2,lt)),X=C[0]+Math.cos(a)*r,Z=C[1]+Math.sin(a)*r;sh.push([Z,X,a]);}sh.push([C[1],C[0],-1]);sh.sort((a,b)=>b[0]-a[0]);
  for(const [Z,X,a] of sh){const [x,y,s]=G.P(X,Z),fs=s*1.75/380;if(a<0){gsh(c,x,y,46,10,.5);manC(c,poseStand(x,y,fs),fs,'alexH',t,{});continue;}const P=poseStand(x,y,fs,{lean:.15,shR:-1.2,elR:-.3,st:20});const face=Math.cos(a)>0;
    if(face)mir(c,x,()=>manC(c,P,fs,'dark',t,{sword:'hand',swA:-.5}));else manC(c,P,fs,'dark',t,{sword:'hand',swA:-.5});}
  if(lt>1.05&&lt<1.8){const u=(lt-1.05)/.75;lay(c,g=>{g.save();g.translate(lp(1300,-200,u),lp(400,1500,u));g.rotate(2.4);swordA(g,0,0,0,3.2,{blade:260});g.restore();},u<.15||u>.85?6:1.2);}
  tag3(c,'ЗАГОВОРЫ',250,640,{s:16,col:'#ff6a6a',bc:'rgba(255,90,90,.6)',a:cl((lt-.2)/.3)*cl((2-lt)/.3)});
  tag3(c,'ПРОГНОЗ: НЕ ПРОТЯНЕТ И ГОДА',540,520,{s:19,col:'#ff5a5a',bc:'rgba(255,80,80,.7)',a:cl((lt-2.1)/.3)});
  PST={bloom:.2,bok:[8,43,['#8fb0ff'],.4,{y0:300,y1:1500}],motes:10,grade:['#3a64c8',.05]};};
D4.greece=(c,t,lt,k)=>{setL(.4,-.8,'#ffe0b0','#2a1610');c.fillStyle='#07080e';c.fillRect(0,0,W,H);
  if(lt<1.9){const img=mapFrame(g=>{const sp=[['athens',.45],['thebes',.62],['corinth',.8],['sparta',.98],['granicus',9]];
      const tint=ss(.4,1.4,lt);if(tint>0){g.save();g.globalAlpha=tint*.38;g.fillStyle='#c8281e';g.beginPath();for(const [lo,la] of [[19.5,41.8],[24.5,41.9],[26.2,41],[23.9,40.4],[23.6,38.3],[22.8,36.4],[21.4,37],[20.3,39.2]]){const [x,y]=mxy(lo,la);g.lineTo(x,y);}g.closePath();g.fill();g.restore();}
      const [px,py]=mxy(22.5,40.8);pinFlag(g,px,py,'#f2c040',1.3,t);for(const [n,d] of sp){const kk=E.outB(cl((lt-d)/.3));if(kk<=0)continue;const [x,y]=mxy(PLC[n][0],PLC[n][1]);pinFlag(g,x,y,'#c8281e',1.15*kk,t);}});
    mapFlat(c,img,23.2,39.1,2.6+.25*lt);tag3(c,'ГРЕЦИЯ · ЧЕРЕЗ 1 ГОД',540,1520,{s:18,a:cl((lt-.3)/.3)});
    PST={bloom:.12,bok:[8,45,['#ffe0b0'],.4,{y0:300,y1:1500}],motes:20};return;}
  // v4: ровные ряды гоплитов со спины уходят к храму; волна — от храма к нам, каждый ряд опускается на колени
  const l2=lt-1.9;setL(.3,-.8,'#ffc890','#2a1432');const hy=820,G=gcam({hy,f:1000,hc:3.1,z0:-l2*.35});
  sky3(c,t,{hy,sx:540,sy:hy-60,sr:.9,pal:'dusk',stars:.4});c.fillStyle=LG(c,0,hy,0,H,[[0,'#8a5a44'],[.3,'#5a3428'],[1,'#160a0c']]);c.fillRect(0,hy,W,H-hy);
  const TZ=15.6,[tx,ty,tsc]=G.P(0,TZ),ts=11*tsc/940;
  // ступени к храму
  for(let i=0;i<5;i++){const z0=TZ-1.25+i*.25,[,y0,s0]=G.P(0,z0),w=(6.4-i*.18)*s0;fl(c,pR(540-w,y0-.25*s0,w*2,.25*s0+2,2),i%2?'#d8c39c':'#cdb68e',{d:.2});}
  temple(c,t,{x:540,y:ty-1.25*tsc*.25,s:ts});
  {const az=TZ-.2,[ax,ay,as2]=G.P(0,az),ms=1.8*as2/420;manC(c,poseStand(540,ay-1.25*tsc*.25-50*ts,ms,{shR:-.9-.25*Math.sin(t*2),elR:-.5}),ms,'alex',t,{});}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy,0,hy+420,[[0,'rgba(255,190,150,.35)'],[1,'rgba(255,190,150,0)']]);c.fillRect(0,hy,W,420);c.restore();
  const CL=['#a8262a','#982028','#b8342a','#8a2a3a','#7a3a2a','#a83a24'];
  const row=(r,g)=>{const Z=3.3+r*1.12,t0=.12+(10-r)*.075,kn=E.outC(cl((l2-t0)/.32));
    for(let j=0;j<9;j++)for(const sd of [-1,1]){const X=sd*(1.25+j*1.32),[x,y,sc]=G.P(X,Z);if(x<-200||x>W+200)continue;const id=r*31+j*2+(sd>0);kneelBack(g,x,y,1.8*sc,kn,{cl:CL[id%6],ph:id,t});}};
  for(let r=10;r>=2;r--)row(r,c);
  lay(c,g=>{row(1,g);row(0,g);},5,{k:'GRN'});
  tag3(c,'КОРИНФСКИЙ СОЮЗ · ГЕГЕМОН ЭЛЛАДЫ',540,560,{s:18,a:cl((l2-.2)/.3)});
  PST={bloom:.16,sun:[540,hy-60],rays:.25,bok:[10,47,['#ffd4b8','#ffb6c8'],.6,{y0:200,y1:1500}],motes:24};};
// гоплит со спины: kn 0 — стоит, 1 — на коленях; щит у левого бока, копьё справа
function kneelBack(c,x,y,h,kn,o={}){const u=h/100,cl0=o.cl||'#a8282a',br='#c8913a',bw=Math.sin((o.t||0)*1.7+(o.ph||0))*.6;c.save();c.translate(x,y);c.scale(u,u);
  const H0=lp(100,60,kn),shY=-H0*.8,bow=kn*7;
  c.fillStyle='rgba(20,8,10,.35)';c.beginPath();c.ellipse(0,0,26,4.5,0,0,TAU);c.fill();
  if(kn<.5){fl(c,pR(-12,-40,9,38,3),'#b07a3a',{});fl(c,pR(3,-40,9,38,3),'#a06a30',{});}
  else{fl(c,pE(-9,-3,7.5,4),'#3a2214',{});fl(c,pE(9,-3,7.5,4),'#3a2214',{});}
  // копьё
  c.strokeStyle='#3a2216';c.lineWidth=2.2;c.lineCap='round';c.beginPath();if(kn<.5){c.moveTo(22,2);c.lineTo(22,-150);}else{c.moveTo(26,-2);c.lineTo(lp(22,70,kn),lp(-150,-64,kn));}c.stroke();
  // плащ
  const hem=lp(-34,-1,kn),sp=lp(0,8,kn);fl(c,pP([[-16,shY],[16,shY],[21+sp,hem],[-21-sp,hem]]),cl0,{d:.35});
  c.strokeStyle='rgba(40,8,10,.35)';c.lineWidth=1.6;for(const dx of [-8,0,8]){c.beginPath();c.moveTo(dx*.7,shY+4);c.lineTo(dx*1.25,hem-2);c.stroke();}
  // шея и шлем со спины, гребень
  const hy=shY-9+bow+bw;fl(c,pR(-4.5,hy+4,9,8,3),'#b07a4a',{});
  fl(c,pE(0,hy,10.5,12),br,{d:.35,s:[-4,-5,3,3,.5]});c.fillStyle='rgba(60,30,8,.45)';c.fillRect(-10.5,hy+5,21,3);
  fl(c,pR(-2.6,hy-24,5.2,16,2),'#2a1810',{});fl(c,pS([[-3,hy-24],[3,hy-24],[5,hy-20],[3,hy-12],[-3,hy-12],[-5,hy-20]],.6),o.crest||'#b02028',{});
  // щит у левого бока
  const sx=-25,sy=lp(-50,-20,kn);fl(c,pE(sx,sy,15,19),br,{d:.32,s:[sx-4,sy-6,3,4,.5]});c.strokeStyle='rgba(90,50,14,.8)';c.lineWidth=2;c.beginPath();c.ellipse(sx,sy,12,15.5,0,0,TAU);c.stroke();
  c.fillStyle='rgba(120,20,20,.85)';c.beginPath();c.moveTo(sx-5,sy+6);c.lineTo(sx,sy-6);c.lineTo(sx+5,sy+6);c.lineWidth=2.2;c.strokeStyle='rgba(120,20,20,.9)';c.stroke();
  c.restore();}
function dariusThrone(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);
  fl(c,pR(-150,-560,300,560,20),'#c8902e',{d:.35,fx:g=>{g.fillStyle='rgba(120,70,10,.4)';g.fillRect(-120,-520,240,12);}});fl(c,pR(-200,-260,400,260,16),'#d8a038',{d:.3});
  fl(c,pR(-90,-230,180,230,30),'#5a2a8a',{d:.4});fl(c,pR(-76,-440,152,230,30),'#6a34a0',{d:.35});c.fillStyle='#e3b040';c.fillRect(-76,-330,152,12);c.fillRect(-8,-440,16,230);
  fl(c,pL([[70,-420],[120,-330],[150,-300]],[34,30,26],.6),'#6a34a0',{});fl(c,pE(152,-298,16,16),'#c58a60',{});c.strokeStyle='#e3b040';c.lineWidth=8;c.beginPath();c.moveTo(150,-300);c.lineTo(200,-470);c.stroke();fl(c,pE(200,-480,16,16),'#e3b040',{});
  fl(c,pL([[-70,-420],[-110,-330],[-100,-260]],[34,30,26],.6),'#5a2a8a',{});fl(c,pE(0,-500,50,58),'#c58a60',{});c.fillStyle='#1a0e0a';c.beginPath();c.moveTo(-48,-500);c.quadraticCurveTo(-46,-428,0,-416);c.quadraticCurveTo(46,-428,48,-500);c.quadraticCurveTo(0,-470,-48,-500);c.fill();
  c.fillStyle='#120a08';c.fillRect(-26,-512,14,5);c.fillRect(12,-512,14,5);fl(c,pP([[-52,-544],[52,-544],[60,-680],[-60,-680]]),'#e8bc40',{d:.3});c.fillStyle='#e8bc40';for(let i=0;i<6;i++){c.beginPath();c.moveTo(-60+i*20,-680);c.lineTo(-50+i*20,-708);c.lineTo(-40+i*20,-680);c.fill();}
  c.fillStyle='#7a2aa0';c.fillRect(-56,-580,112,12);c.fillStyle='#f4ecd8';for(let i=0;i<7;i++){c.beginPath();c.arc(-45+i*15,-574,3.5,0,TAU);c.fill();}
  c.restore();}
D4.persia=(c,t,lt,k)=>{c.fillStyle='#07080e';c.fillRect(0,0,W,H);
  const pm=lt=>{const u=ss(.1,1.3,lt),img=mapFrame(g=>{const e=routeDraw(g,['pella','gordion','babylon','persep'],u,'#d8281e',9);g.fillStyle='#d8281e';g.beginPath();g.arc(e[0],e[1],12,0,TAU);g.fill();
      const [px,py]=mxy(22.5,40.8);pinFlag(g,px,py,'#f2c040',1.4,t);const [qx,qy]=mxy(52.9,29.9);pinFlag(g,qx,qy,'#7a2aa0',1.4,t);
      for(let i=0;i<4;i++){const [sx2,sy2]=mxy(24+i*1.1+u*2,38.5-i*.6);g.fillStyle='#f0e4c8';g.beginPath();g.moveTo(sx2,sy2-30);g.lineTo(sx2+18,sy2);g.lineTo(sx2-14,sy2);g.closePath();g.fill();g.fillStyle='#4a2a18';g.fillRect(sx2-18,sy2,36,8);}});
    mapTilt(c,img,{E:[lp(-300,200,lt/1.45),-900,-260],T:[lp(-200,300,lt/1.45),0,520],f:1250});};
  if(lt<1.45){pm(lt);PST={bloom:.14,bok:[8,49,['#ffe0b0'],.4,{y0:300,y1:1500}],motes:16};return;}
  const l2=lt-1.45,wipe=ss(0,.35,l2);if(wipe<1)pm(1.45);setL(0,-1,'#ffd890','#2a1432');
  c.save();c.beginPath();c.rect(540-wipe*560,0,wipe*1120,H);c.clip();
  c.fillStyle=LG(c,0,0,0,H,[[0,'#1a0e2a'],[.5,'#3a1e4a'],[1,'#0e0814']]);c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,780,0,620,[[0,'rgba(255,200,90,.55)'],[1,'rgba(255,160,60,0)']]);c.fillRect(0,0,W,H);c.restore();
  for(const x of [140,300,780,940]){fl(c,pR(x-34,380,68,980,6),'#c8902e',{d:.4});fl(c,pR(x-52,350,104,42,6),'#e0a840',{});}
  c.save();c.translate(540,380);for(let i=0;i<14;i++){const a=Math.PI+i/13*Math.PI;c.strokeStyle='rgba(230,180,60,.9)';c.lineWidth=8;c.beginPath();c.moveTo(Math.cos(a)*40,Math.sin(a)*20);c.lineTo(Math.cos(a)*(150+i%2*30),Math.sin(a)*(60+i%2*12));c.stroke();}fl(c,pE(0,0,46,46),'#f0c040',{});c.restore();
  dariusThrone(c,540,1330,1.0,t);
  for(let i=0;i<10;i++){const left=i<5,j=i%5,x=left?lp(-60,360,(j+(l2*.4)%1)/5):lp(1140,720,(j+(l2*.4)%1)/5),P=poseWalk(l2+i*.3,{s:.5,x0:x,v:0,floor:1640,T:1}),f=()=>manC(c,P,.5,'greek',t,{tun:['#3a5ab0','#e0b040','#7a2a8a','#2a8a6a','#c8402a'][i%5],hair:'#141010',beard:'#141010'});if(left)f();else mir(c,x,f);}
  c.restore();if(wipe<1){c.fillStyle='rgba(255,220,150,.9)';c.fillRect(540-wipe*560-3,0,6,H);c.fillRect(540+wipe*560-3,0,6,H);}
  tag3(c,'ЦАРЬ ЦАРЕЙ · ДАНЬ 20 САТРАПИЙ',540,620,{s:18,a:cl((l2-.3)/.3)});
  PST={bloom:.2,bok:[12,51,['#ffd890','#ffb6c8'],.7,{y0:200,y1:1500}],motes:30};};
D4.spear=(c,t,lt,k)=>{setL(.6,-.6,'#ffc890','#2a1432');
  if(lt<2.0){const hy=1060,sx=780,pan=ss(.9,2,lt)*700;c.save();c.translate(-pan,0);sky3(c,t,{hy,sx:sx+pan*.3,sy:hy-30,sr:1,stars:.3});sea3(c,t,hy,sx+pan*.3);
      ship3(c,330,1500,1.0,t);const th=ss(.35,.9,lt),P=poseStand(560,1360,.62,{shR:lp(-2.6,-1.3,ss(.8,.95,lt)),elR:lp(.4,0,ss(.8,.95,lt)),lean:lp(-.15,.12,th)});manC(c,P,.62,'alex',t,{});
      if(lt<.88){const w=[560+40,1360-330];c.strokeStyle='#3a2216';c.lineWidth=5;c.beginPath();c.moveTo(w[0]-120,w[1]+30);c.lineTo(w[0]+160,w[1]-50);c.stroke();}
      else{const u=(lt-.88)/1.12,x=600+u*1400,y=1030-Math.sin(u*Math.PI)*260+u*120,an=-.25+u*.7;c.save();c.strokeStyle='rgba(255,220,170,.35)';c.lineWidth=4;c.beginPath();c.moveTo(x-200,y+40);c.lineTo(x,y);c.stroke();c.translate(x,y);c.rotate(an);c.strokeStyle='#3a2216';c.lineWidth=6;c.beginPath();c.moveTo(-160,0);c.lineTo(80,0);c.stroke();c.fillStyle='#e2e8f2';c.beginPath();c.moveTo(110,0);c.lineTo(80,-8);c.lineTo(80,8);c.closePath();c.fill();c.restore();}
      c.restore();PST={sun:[sx,hy-30],bloom:.16,rays:.35,flare:.25,bok:[10,53,['#ffd4b8','#ffb6c8'],.6,{y0:200,y1:1400}],motes:20};return;}
  const l2=lt-2.0,hy=900,sx=420;sky3(c,t,{hy,sx,sy:hy-20,sr:.9,stars:.3});c.fillStyle=LG(c,0,hy,0,hy+160,[[0,'#f0a060'],[1,'#3a4a90']]);c.fillRect(0,hy,W,160);
  c.fillStyle='#2a3470';for(const [x,w,h] of [[200,420,70],[600,520,90],[980,380,60]]){c.beginPath();c.ellipse(x,hy+4,w/2,h,0,Math.PI,TAU);c.fill();}
  c.fillStyle=LG(c,0,hy+150,0,H,[[0,'#e8b47a'],[.5,'#b87848'],[1,'#3a1e14']]);c.fillRect(0,hy+150,W,H-hy-150);
  const land=ss(0,.18,l2);c.save();c.translate(620,1420);c.rotate(-.42);c.strokeStyle='#3a2216';c.lineWidth=8;c.beginPath();c.moveTo(0,0);c.lineTo(0,-lp(60,360,land));c.stroke();c.fillStyle='#e2e8f2';c.beginPath();c.moveTo(0,-lp(60,360,land)-30);c.lineTo(-9,-lp(60,360,land));c.lineTo(9,-lp(60,360,land));c.closePath();c.fill();c.restore();
  gsh(c,640,1424,90,14,.45);if(l2<.8){c.save();for(let i=0;i<10;i++){const a=l2/.8,r=20+a*90;c.globalAlpha=(1-a)*.4;c.fillStyle=RG(c,620+(i-5)*14,1410,0,r,[[0,'rgba(230,180,130,.9)'],[1,'rgba(230,180,130,0)']]);c.fillRect(620+(i-5)*14-r,1410-r,2*r,2*r);}c.restore();}
  const P=l2<1.4?poseWalk(l2,{s:.78,x0:120,v:220,floor:1500,T:.95}):poseStand(428,1500,.78,{shR:-.3,elR:-.2});gsh(c,P.pel[0],1500,60,12,.4);manC(c,P,.78,'alex',t,{});
  tag3(c,'АЗИЯ · «ЗАВОЁВАНА КОПЬЁМ»',620,1060,{s:18,a:cl((l2-.5)/.3)});
  PST={sun:[sx,hy-20],bloom:.14,rays:.3,flare:.25,bok:[10,55,['#ffd4b8','#ffb6c8'],.6,{y0:200,y1:1400}],motes:20};};
// v4: узел не висит в воздухе — он стягивает дышло колесницы с ярмом (по легенде — повозка Гордия в храме Зевса)
function wood3(c,x0,y0,x1,y1,w,col){const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0);c.save();c.translate(x0,y0);c.rotate(a);
  fl(c,pR(0,-w/2,L,w,w*.16),col,{d:.42,h:.3,v:.3,i:.3});c.strokeStyle='rgba(40,20,8,.32)';c.lineWidth=Math.max(1,w*.035);
  for(let i=0;i<6;i++){const yy=-w*.36+i*w*.145;c.beginPath();c.moveTo(w*.1,yy);for(let xx=w*.1;xx<=L-w*.1;xx+=L/14)c.lineTo(xx,yy+Math.sin(xx*.011+i*1.7)*w*.05);c.stroke();}
  c.fillStyle='rgba(255,230,180,.13)';c.fillRect(w*.1,-w*.5,L-w*.2,w*.13);c.fillStyle='rgba(20,8,2,.25)';c.fillRect(w*.1,w*.34,L-w*.2,w*.16);c.restore();}
function yokeKnot(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);c.rotate((o.rot||0)+Math.sin(t*.3)*.02);const sp=o.split||0;
  wood3(c,-1500,38,90,0,124,'#6a4422');
  c.save();if(sp){c.translate(sp*90,sp*sp*1100);c.rotate(sp*.7);}wood3(c,-70,-700,70,700,112,'#7a5028');
  for(const yy of [-330,-270,270,330])rope3(c,[[-70,yy-14],[-20,yy-26],[30,yy-4],[78,yy+10]],36,{col:'#b88a48'});c.restore();
  for(const xx of [-420,-360,-300])rope3(c,[[xx-10,-40],[xx-24,-6],[xx+4,30],[xx+14,72]],36,{col:'#b88a48'});
  for(let i=0;i<KNOT.length;i++){const side=i%2?1:-1;c.save();if(sp)c.translate(side*sp*300,sp*sp*160+side*sp*40),c.rotate(side*sp*.55);c.scale(.8,.8);rope3(c,KNOT[i],56,{col:i%3?'#c49a58':'#b88a48'});c.restore();}
  c.restore();}
function cartSide(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);
  wood3(c,120,-128,640,-140,26,'#6a4422');wood3(c,618,-300,650,40,24,'#7a5028');knot3(c,634,-138,.13,t,{});
  fl(c,pR(-260,-240,400,96,8),'#5a3a1e',{d:.4});fl(c,pR(-270,-150,420,22,4),'#4a2c16',{});for(let i=0;i<5;i++)fl(c,pR(-250+i*80,-236,10,88,3),'#3a2210',{});
  c.save();c.translate(-60,-118);c.rotate(t*.0);c.strokeStyle='#3a2414';c.lineWidth=16;c.beginPath();c.arc(0,0,112,0,TAU);c.stroke();c.lineWidth=7;for(let i=0;i<8;i++){const a=i*Math.PI/4;c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(a)*108,Math.sin(a)*108);c.stroke();}fl(c,pE(0,0,18,18),'#2a1608',{});c.restore();
  c.restore();}
D4.knot=(c,t,lt,k)=>{setL(.3,-.8,'#ffb060','#1a0a06');
  if(lt<2.2){c.fillStyle='#070402';c.fillRect(0,0,W,H);const G=gcam({hy:820,f:800,hc:4,z0:lt*1.2});
      c.fillStyle=LG(c,0,820,0,H,[[0,'#1a0e08'],[1,'#3a2414']]);c.fillRect(0,820,W,H-820);
      for(let i=14;i>=1;i--){for(const X of [-5,5]){const [x,y,s]=G.P(X,i*3);const h=9*s,w=1.1*s;fl(c,pR(x-w/2,y-h,w,h,2),'#4a2c16',{d:.4});const fx=X<0?x+w*.6:x-w*.6;if(i%3===0){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,fx,y-h*.42,0,s*2.2,[[0,'rgba(255,170,70,.6)'],[1,'rgba(255,120,40,0)']]);c.fillRect(fx-s*2.2,y-h*.42-s*2.2,s*4.4,s*4.4);c.restore();c.fillStyle='#ffb040';c.beginPath();c.ellipse(fx,y-h*.42,s*.18,s*.3,0,0,TAU);c.fill();}}}
      const [cx,cy,cs]=G.P(0,9);
      c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,cx,0,cx,cy,[[0,'rgba(255,190,110,0)'],[1,'rgba(255,190,110,.22)']]);c.beginPath();c.moveTo(cx-cs*1.2,0);c.lineTo(cx+cs*1.2,0);c.lineTo(cx+cs*3.4,cy);c.lineTo(cx-cs*2.6,cy);c.closePath();c.fill();c.restore();
      fl(c,pR(cx-cs*2.4,cy-cs*.25,cs*5.6,cs*.25,cs*.05),'#3a2414',{});cartSide(c,cx-cs*.8,cy-cs*.25,cs*.0042,t);
      c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,cx,cy-cs*2,0,cs*6,[[0,'rgba(255,160,70,.32)'],[1,'rgba(255,120,40,0)']]);c.fillRect(0,0,W,H);c.restore();
      tag3(c,'ГОРДИЕВ УЗЕЛ',cx+cs*1.9,cy-cs*2.2,{s:18,a:cl((lt-.9)/.3)});
      PST={bloom:.2,bok:[10,57,['#ffb060'],.6,{y0:200,y1:1500}],motes:30,grade:['#ff8a40',.06]};return;}
  if(lt<4.6){const l2=lt-2.2;c.fillStyle=LG(c,0,0,0,H,[[0,'#120804'],[.5,'#2a1608'],[1,'#0a0402']]);c.fillRect(0,0,W,H);
      c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,960,0,800,[[0,'rgba(255,150,60,.3)'],[1,'rgba(255,120,40,0)']]);c.fillRect(0,0,W,H);c.restore();
      yokeKnot(c,560,960,.92+.06*l2,t,{rot:-.12+l2*.02});gold3(c,'1000',540,440,180,{a:cl(l2/.2),glint:cl(l2/1.5)});tag3(c,'ЛЕТ НИКТО НЕ РАЗВЯЗАЛ',540,560,{s:18,a:cl((l2-.15)/.2)});
      PST={bloom:.2,bok:[12,59,['#ffb060'],.6,{y0:200,y1:1500}],motes:26,grade:['#ff8a40',.06]};return;}
  const l3=lt-4.6;c.fillStyle='#0c0603';c.fillRect(0,0,W,H);lay(c,g=>yokeKnot(g,600,620,.8,t,{rot:-.1}),8,{k:'KB'});
  bust3(c,560,1440,1.5,t,{hair:'#e3b04a',tun:'#f0ebe2',cloak:'#b81e2a',skin:'#e6b08a',eyeC:'#3a64c8',worry:-.1,look:[.25,-.45],ph:3});
  PST={bloom:.18,bok:[12,61,['#ffb060'],.6,{y0:200,y1:1500}],motes:20,grade:['#ff8a40',.05]};};
D4.cut=(c,t,lt,k)=>{setL(.3,-.8,'#ffb060','#1a0a06');c.fillStyle=LG(c,0,0,0,H,[[0,'#120804'],[.5,'#2a1608'],[1,'#0a0402']]);c.fillRect(0,0,W,H);
  const sw=ss(.25,.55,lt),sp=E.outC(cl((lt-.55)/1.2)),sh=cl(1-Math.abs(lt-.6)/.25);c.save();c.translate(Math.sin(t*70)*10*sh,Math.cos(t*61)*7*sh);yokeKnot(c,560,960,1.0,t,{split:sp,rot:-.1});c.restore();
  if(lt<.75){c.save();c.translate(540,940);c.rotate(lp(-2.4,.5,sw));swordA(c,-120,0,0,3,{blade:300});c.restore();}
  const fl2=cl(1-Math.abs(lt-.55)/.12);if(fl2>0){c.fillStyle=`rgba(255,240,210,${fl2*.7})`;c.fillRect(0,0,W,H);}
  if(lt>.5){c.save();c.strokeStyle=`rgba(255,250,235,${cl(1-(lt-.5)/.5)})`;c.lineWidth=10;c.beginPath();c.moveTo(140,1320);c.lineTo(940,600);c.stroke();c.restore();}
  if(lt>.55){c.save();for(let i=0;i<26;i++){const u=cl((lt-.55)*1.6),a=H1(i*3.3)*TAU,r=u*(200+H1(i)*500);c.globalAlpha=(1-u)*.8;c.fillStyle='#d8b070';c.beginPath();c.ellipse(560+Math.cos(a)*r,960+Math.sin(a)*r+u*u*300,6,2.4,a,0,TAU);c.fill();}c.restore();}
  PST={bloom:.24,bok:[12,63,['#ffb060'],.6,{y0:200,y1:1500}],motes:40,grade:['#ff8a40',.06]};};
D4.rules=(c,t,lt,k)=>{setL(.3,-.8,'#c8d8ff','#05070f');c.fillStyle=LG(c,0,0,0,H,[[0,'#060a1a'],[.5,'#0e1838'],[1,'#04060e']]);c.fillRect(0,0,W,H);
  const cr=ss(1.0,1.6,lt),shat=E.outC(cl((lt-2.0)/1.2));tablet3(c,540,960,1.15+.03*lt,cr,shat,t);
  if(lt>2.2){const a=E.outB(cl((lt-2.2)/.4));gold3(c,'ПРАВИЛА',540,960,170,{k:a,a:cl((lt-2.2)/.2),glint:cl((lt-2.4)/.8)});c.fillStyle='#e8b040';c.fillRect(540-260*a,1080,520*a,10);}
  tag3(c,'ПРИНЦИП · НЕТ НЕРАЗРЕШИМОГО',540,470,{s:18,a:cl((lt-.2)/.3)});
  PST={bloom:.22,bok:[10,65,['#9fb8ff','#ffd890'],.6,{y0:200,y1:1500}],motes:18};};
D4.egypt=(c,t,lt,k)=>{setL(-.2,-1,'#ffd090','#2a1432');const hy=980,sx=540,sy=900;
  sky3(c,t,{hy,sx,sy,sr:1.1,pal:'warm',stars:0,clouds:6});burst3(c,sx,sy-60,18,1700,.16,t*.04,'#fff0c0',12);
  pyramid3(c,540,hy+6,820,560);pyramid3(c,150,hy+6,380,250);pyramid3(c,960,hy+6,330,210);
  c.fillStyle=LG(c,0,hy,0,H,[[0,'#e8b070'],[.35,'#b8743e'],[1,'#3a1c10']]);c.fillRect(0,hy,W,H-hy);
  fl(c,pR(450,hy-170,180,176,4),'#d09048',{});c.fillStyle='#2a140a';c.fillRect(505,hy-120,70,126);
  for(const [x,h] of [[60,420],[200,330],[880,360],[1020,450],[330,260],[760,280]])palm3(c,x,hy+30,h,t,'#24140a');
  const G=gcam({hy,f:1000,hc:2.2,z0:lt*.4});
  for(let r=16;r>=2;r--){for(const side of [-1,1]){const Z=2.4+r*1.6,X=side*(1.6+r*.02),[x,y,s]=G.P(X,Z),fs=s*1.7/380;if(fs<.05)continue;const P=poseKneel(x,y,fs,.8+Math.sin(t*2+r)*.05);if(side>0)mir(c,x,()=>manC(c,P,fs,'egy',t,{}));else manC(c,P,fs,'egy',t,{});}}
  const az=lp(5.2,10,ss(0,5,lt)),[ax,ay,as]=G.P(0,az),afs=as*1.75/380;const P=poseWalk(lt,{s:afs,x0:ax,v:0,floor:ay,T:1});c.save();c.translate(ax*2,0);c.scale(-1,1);c.restore();
  gsh(c,ax,ay,afs*60,afs*12,.4);manC(c,P,afs,'alexH',t,{});
  if(lt>4.2){const a=E.outB(cl((lt-4.2)/.4)),R=250*a,cx=ax,cy=ay-afs*240;c.save();c.beginPath();c.arc(cx,cy,R,0,TAU);c.clip();c.fillStyle='rgba(255,230,170,.25)';c.fillRect(cx-R,cy-R,2*R,2*R);
    c.translate(cx,cy);c.scale(2.2,2.2);c.translate(-cx,-cy);manC(c,P,afs,'alexH',t,{});const hp=[cx,cy-afs*60];c.restore();
    c.save();c.strokeStyle='rgba(255,236,190,.95)';c.lineWidth=6;c.beginPath();c.arc(cx,cy,R,0,TAU);c.stroke();c.restore();
    tag3(c,'ФАРАОН · СЫН АМОНА',cx,cy-R-40,{s:18,a:a});}
  PST={sun:[sx,sy],bloom:.18,rays:.4,flare:.25,bok:[10,67,['#fff0c0','#ffd090'],.6,{y0:200,y1:1400}],motes:30};};
