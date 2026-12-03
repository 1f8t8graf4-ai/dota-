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
  if(R._k>12){if(!R8T){R8T=document.createElement('canvas');R8T.width=W;R8T.height=H;}const g=R8T.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);
    riderCape8(g,R,ro);const L=h8cv().last;if(L){g.globalCompositeOperation='destination-out';g.drawImage(L,0,0);g.globalCompositeOperation='source-over';}c.drawImage(R8T,0,0);}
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
