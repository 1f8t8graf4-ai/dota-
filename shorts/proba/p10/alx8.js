/* «Александр» v8 (03.12): поверх v7. Конь и всадник — новые (alx8h.js), общие правки по разбору Андрея и Gemini (505 пунктов + ТЗ про коня).
   Ролик: N=3771 NW=3 node render.mjs alx8 - out.mp4 ; кадры: node render.mjs alx8 - <папка> shots t1,… */
// ---- конь: в профиль — horse8, иначе прежний ----
const horse5_7=horse5;
horse5=function(c,x,y,k,yaw,P,o={}){if(Math.abs(Math.cos(yaw))<.9||o.v7)return horse5_7(c,x,y,k,yaw,P,o);
  const dark=!o.col||parseInt(o.col.slice(1,3),16)<0x30,gal=P.ears<-.3&&!(P.legs.LF&&P.legs.LF.fx)&&Math.abs(P.flex||0)>.001;
  return horse8(c,x,y,k,yaw,P,{t:o.t,speed:o.speed??(gal?8:0),blanket:o.blanket?'#b8242a':null,noShadow:o.noShadow,col:dark?H8.col:mixh(o.col,'#000000',.15),hair:dark?H8.hair:mixh(o.col,'#000000',.55),noTack:o.noTack});};
// ---- всадник: плащ за конём (по маске последнего коня), потом всадник ----
const riderF7=riderF;let R8T=null;
riderF=function(c,R,x,y,s,dir,t,o={}){if(!R||!R._h8)return riderF7(c,R,x,y,s,dir,t,o);
  const ro={t,lean:(o.lean??.2)*.9,wind:o.wind??.6,cos:o.cos||'alex',stab:o.stab,spear:o.spear?{dir:o.couch?[1,-.02]:[.55,-.83],l:2.6}:null,capeL:o.capeL};
  if(R._k>12){if(!R8T){R8T=document.createElement('canvas');R8T.width=W;R8T.height=H;}const g=R8T.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);g.setTransform(c.getTransform());
    riderCape8(g,R,ro);g.setTransform(1,0,0,1,0,0);const L=h8cv().last;if(L){g.globalCompositeOperation='destination-out';g.drawImage(L,0,0);g.globalCompositeOperation='source-over';}c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(R8T,0,0);c.restore();}
  rider8(c,R,ro);};
// ---- атака: в профиль, копьё наперевес (без «спиной к врагу» и телепорта плаща) ----
chargeFront=function(c,x,y,s,t,o={}){const ph=((o.ph??(t*1.9))%1+1)%1,k=262*s*.62;
  const r=horse5(c,x,y,k,0,hpGallop(ph*.42,{}),{t,col:'#121016',blanket:1,noShadow:1,speed:9});
  riderF(c,Object.assign({},r,{_x:x,_gy:y,_k:k,_yaw:0}),x,y,s,1,t,{lean:.42,spear:1,couch:1,wind:1.1});};
// ---- небо без «блинов», горизонт — цельный тёмный строй, а не штрих-код ----
const sky3_7=sky3;sky3=function(c,t,o){return sky3_7(c,t,Object.assign({},o,{clouds:0}));};
band3=function(c,t,o){const hy=o.hy,x0=o.x0??-40,x1=o.x1??W+40,h=(o.h??26)*1.1,dy=o.dy??0,col=(o.cols&&o.cols[0])||'#3a2440';c.save();
  const top=x=>hy+dy-h*(.55+.25*Math.sin(x*.013+1)+.12*Math.sin(x*.041+2)+.06*Math.sin(x*.11));
  c.fillStyle=LG(c,0,hy+dy-h*1.2,0,hy+dy+4,[[0,mixh(col,'#2a1830',.3)],[1,mixh(col,'#140a14',.5)]]);c.beginPath();c.moveTo(x0,hy+dy+4);for(let x=x0;x<=x1;x+=8)c.lineTo(x,top(x));c.lineTo(x1,hy+dy+4);c.closePath();c.fill();
  // редкие копья и знамёна, колышутся
  c.strokeStyle='rgba(30,18,30,.8)';c.lineWidth=1.6;const fl=o.flags||['#c03030','#3050c0','#e0b040','#7a3aa0'];
  for(let i=0;i<Math.min(o.nf??60,18);i++){const x=x0+H1(i*9.1+3)*(x1-x0),y=top(x),ph=Math.sin(t*3.2+i*1.7);c.beginPath();c.moveTo(x,y);c.lineTo(x,y-h*1.5);c.stroke();
    c.fillStyle=fl[i%fl.length];c.beginPath();c.moveTo(x,y-h*1.5);c.quadraticCurveTo(x+7,y-h*1.5+2+ph*2,x+14,y-h*1.42+ph*3);c.lineTo(x+13,y-h*1.15+ph*3);c.quadraticCurveTo(x+6,y-h*1.2+ph*2,x,y-h*1.1);c.closePath();c.fill();}
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,hy-h*2.4,0,hy+h,[[0,'rgba(255,190,150,0)'],[.6,`rgba(255,180,150,${(o.haze??.35)*.55})`],[1,'rgba(255,190,150,.05)']]);c.fillRect(x0,hy-h*2.4,x1-x0,h*3.4);c.restore();};
// ---- без пересвета: блум вдвое слабее (лица и шлемы не выжигаются) ----
const bloom3_7=bloom3;bloom3=function(c,a,o){return bloom3_7(c,(a||.3)*.45,o);};
// ---- субтитры: несказанные слова не висят серым мусором, сказанное впрыгивает ----
sub3=function(c,ws,o={}){if(!ws.length)return;c.save();reset(c);font(c,{f:'O',w:700,s:o.s||118,ls:0});const sp=c.measureText(' ').width*1.05;
  const m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,(o.max||940)/tot);
  c.translate(540,o.y||1460);c.scale(sc,sc);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.miterLimit=2;
  for(let i=0;i<ws.length;i++){const w=ws[i];if(w.on){const a=w.age||0,pop=1+.22*Math.exp(-a*11)*Math.cos(a*24),al=cl(a/.04,0,1);c.save();c.globalAlpha=al;c.translate(x+m[i]/2,0);c.scale(pop,pop);c.translate(-m[i]/2,-10*Math.exp(-a*16));
      c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=26;c.shadowOffsetY=8;c.strokeStyle='rgba(16,6,4,.96)';c.lineWidth=17;c.strokeText(w.t,0,4);c.shadowColor='rgba(0,0,0,0)';
      c.fillStyle=w.acc?LG(c,0,-50,0,55,[[0,'#ffd38a'],[.45,'#ff9a3a'],[1,'#ff6418']]):LG(c,0,-50,0,55,[[0,'#ffffff'],[.6,'#fff8f0'],[1,'#e8dccf']]);c.fillText(w.t,0,4);c.restore();}
    x+=m[i]+sp;}c.restore();};
// ---- 0:15.7 «садишься на коня»: без старого пешего человечка — всадник уже в седле, как у Династии, конь переступает, потом свечка ----
D4.rear=(c,t,lt,k)=>{D3rear6(c,t,lt,k);if(lt>1.3)tag3(c,'БУЦЕФАЛ · «БЫЧЬЯ ГОЛОВА»',540,420,{s:22,a:cl((lt-1.3)/.3)});};
// ---- пешие люди: man8 вместо man6 (силуэты в темноте — как были) ----
const man6_7=man6;man6=function(c,x,y,k,yaw,P,C,o={}){if(C.dark||o.v7)return man6_7(c,x,y,k,yaw,P,C,o);return man8(c,x,y,k,yaw,P,C,o);};
// ---- 1:40 смерть: свеча не на животе — на скамье у изголовья, рядом со шлемом ----
D4.death=(c,t,lt,k)=>{const tr=c.translate;c.translate=function(x,y){if(x===980&&y===1030)return tr.call(this,-4000,-4000);return tr.call(this,x,y);};
  try{D4death6(c,t,lt,k);}finally{c.translate=tr;}
  c.save();c.translate(600,1140);c.scale(1.18,1.18);c.translate(-540,-1250);
  fl(c,pS([[290,1230],[420,1196],[560,1190],[700,1206],[800,1196],[900,1214],[1000,1222],[1012,1366],[280,1376]],.6),'#a8202a',{d:0,h:0,v:0,i:.3,r:0,ib:20,id:10});
  c.strokeStyle='rgba(40,0,8,.35)';c.lineWidth=6;c.lineCap='round';for(const [a,b] of [[[460,1200],[520,1370]],[[640,1205],[700,1370]],[[820,1200],[860,1368]]]){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(a[0]+40,(a[1]+b[1])/2,b[0],b[1]);c.stroke();}
  fl(c,pR(800,1250,120,150,8),'#3a2216',{d:0,h:0,v:0,i:0.2,r:0});helm7(c,880,1250,.7);
  {const fl3=.8+.2*Math.sin(t*13)+.1*Math.sin(t*29);c.save();c.translate(822,1250);c.fillStyle='#c8a050';c.fillRect(-14,-8,28,8);c.fillStyle='#f4ecd8';c.fillRect(-9,-62,18,54);
   c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,-80,0,300*fl3,[[0,'rgba(255,200,120,.5)'],[1,'rgba(255,160,80,0)']]);c.fillRect(-400,-480,800,800);c.restore();c.fillStyle='#ffd070';c.beginPath();c.ellipse(0,-80,8,20*fl3,0,0,TAU);c.fill();c.restore();}
  c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,560,1000,0,420,[[0,'rgba(255,190,110,.22)'],[1,'rgba(255,160,80,0)']]);c.fillRect(0,500,W,1000);c.restore();};
// ---- 1:50 наследники: без вскинутой руки (читалось как зига) — рука на рукояти меча / на груди ----
D4.heirs=(c,t,lt,k)=>{const lay0=lay,pz=poseStand;lay=function(c2,fn,b,o){if(o&&o.k&&o.k.startsWith('HD'))o=Object.assign({},o,{ta:.42});return lay0(c2,fn,b,o);};
  let n=0;poseStand=function(x,y,s,o){const i=(n++)%3,P=pz(x,y,s,o);if(i===0){P.shR=.25;P.elR=-1.3;P._noflip=1;}else if(i===1){P.shR=.55;P.elR=-1.9;P.shL=.2;P.elL=-.4;P._noflip=1;}else{P.shL=.15;P.elL=.2;P.shR=.35;P.elR=.4;}return P;};
  try{D4heirs6(c,t,lt,k);}finally{lay=lay0;poseStand=pz;}
  if(lt<.6){const a=cl(1-lt/.6);c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(120,150,220,${.25*a})`;c.fillRect(0,0,W,H);c.restore();}};
// ---- Инд: слон за всадником, а не призраком поверх (рисуется перед конём) ----
D4.india=(c,t,lt,k)=>{const hf=horseF;let done=0;horseF=function(...a){if(!done){done=1;lay(a[0],g=>elephantW(g,760,1040,.24,t,t*.5,{low:1}),2.2,{k:'IEL',tint:'rgba(120,150,130,1)',ta:.55});}return hf.apply(this,a);};
  try{D4india6(c,t,lt,k);}finally{horseF=hf;}if(!done)lay(c,g=>elephantW(g,760,1040,.24,t,t*.5,{low:1}),2.2,{k:'IEL',tint:'rgba(120,150,130,1)',ta:.55});};
// ---- шлемы: бронза темнее, не «строительная каска» ----
const helmGeo5_7=helmGeo5;helmGeo5=function(P,s,o,helm){const hc=o.helmC||'#cf973e';return helmGeo5_7(P,s,Object.assign({},o,{helmC:mixh(hc,'#5a3010',.32)}),helm);};

// ---- 1:40 смерть: двое скорбящих у ложа — тёмные силуэты, головы опущены ----
const D4death_8=D4.death;
D4.death=(c,t,lt,k)=>{D4death_8(c,t,lt,k);for(const [x,s,f] of [[120,.95,0],[975,.9,1]]){const P=poseStand(x,1560,s,{neck:.55,lean:.08,shR:.2,elR:-1.6,shL:.1,elL:.3});P._noflip=1;
    const draw=()=>manC(c,P,s,'mac',t,{cape:f?'#5a2a4a':'#2b4aa8'});if(f)mir(c,x,draw);else draw();}};
// ---- 1:35 Инд: индийский слон виден (раньше прятался за пальмой) ----
const D4india_8=D4.india;D4.india=(c,t,lt,k)=>{D4india_8(c,t,lt,k);c.save();c.globalAlpha=.92;elephantW(c,250,1010,.2,t,t*.5,{low:1});c.restore();};
