"use strict";
/* «Духless» v10 (28.11): люди заново — как у «Династии», условно, но по-взрослому.
   Голова в повороте (turn), свет сцены с одной стороны, контровой с другой, тени под бровями, носом и губой.
   Без кукольного: глаза небольшие, ресниц и румянца нет, белки приглушены светом сцены.
   Начало координат — центр головы, полуширина головы 60. Масштаб и поворот задаёт вызывающий. */
const PPL={};

PPL.hx=h=>{const n=parseInt(h.slice(1),16);return [n>>16&255,n>>8&255,n&255];};
PPL.mix=(a,b,k)=>{const A=PPL.hx(a),B=PPL.hx(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('');};
PPL.rgba=(h,a)=>{const A=PPL.hx(h);return `rgba(${A[0]},${A[1]},${A[2]},${a})`;};
PPL.lg=(c,x0,y0,x1,y1,st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);for(const s of st)g.addColorStop(s[0],s[1]);return g;};
PPL.rg=(c,x,y,r0,r1,st)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);for(const s of st)g.addColorStop(s[0],s[1]);return g;};

/* типажи: кожа, волосы, форма */
PPL.T={
  max:  {skin:'#d8a184',hair:'side',hairC:'#1b1411',W:64,jaw:1.02,chin:20,stub:.35,brow:'#1b1411',bw:6.5,eye:.95},
  misha:{skin:'#dba083',hair:'bald',hairC:'#6a4a36',W:70,jaw:1.08,chin:26,stub:.18,brow:'#7a5640',bw:5.5,eye:.9,round:1},
  vadim:{skin:'#e3b195',hair:'swept',hairC:'#b08a5c',W:72,jaw:1.14,chin:30,stub:.05,brow:'#8a6a48',bw:5,eye:.92,round:1.2,cheek:1},
  boss: {skin:'#d39c80',hair:'grey',hairC:'#c9c4bc',W:68,jaw:1.1,chin:28,stub:.12,brow:'#8c857c',bw:6.5,eye:.85,age:1},
  m1:   {skin:'#cf9a7e',hair:'short',hairC:'#2a201b',W:65,jaw:1.05,chin:22,stub:.25,brow:'#2a201b',bw:6,eye:.9},
  m2:   {skin:'#e0ad92',hair:'side',hairC:'#5a4030',W:63,jaw:1,chin:20,stub:.1,brow:'#4a3426',bw:5.5,eye:.92},
  m3:   {skin:'#c89276',hair:'short',hairC:'#16110e',W:67,jaw:1.06,chin:24,stub:.4,brow:'#16110e',bw:6.5,eye:.88},
  guard:{skin:'#c8927a',hair:'short',hairC:'#1a1512',W:76,jaw:1.22,chin:30,stub:.45,brow:'#1a1512',bw:7.5,eye:.82,glasses:2,round:1.15},
  m5:   {skin:'#dba487',hair:'swept',hairC:'#2a1d16',W:64,jaw:1.02,chin:20,stub:.2,brow:'#2a1d16',bw:6,eye:.92},
  w3:   {skin:'#e8bca4',hair:'long',hairC:'#c9a26a',W:57,jaw:.88,chin:15,stub:0,brow:'#8a6a48',bw:3.8,eye:1.02,fem:1},
  w4:   {skin:'#d9a68e',hair:'long',hairC:'#1d1410',W:57,jaw:.9,chin:16,stub:0,brow:'#1d1410',bw:4,eye:1,fem:1},
  m4:   {skin:'#d6a088',hair:'short',hairC:'#4a4642',W:66,jaw:1.06,chin:24,stub:.15,brow:'#3a3430',bw:6,eye:.88,glasses:1},
  w1:   {skin:'#e6b8a0',hair:'bun',hairC:'#3a271d',W:58,jaw:.9,chin:16,stub:0,brow:'#3a271d',bw:4,eye:1,fem:1},
  w2:   {skin:'#dcae94',hair:'bob',hairC:'#6b4a2e',W:58,jaw:.9,chin:16,stub:0,brow:'#5a3d26',bw:4,eye:1,fem:1},
};

/* контур головы в повороте t (−.6….6): t>0 — лицо смотрит вправо от зрителя */
PPL.headPath=(F,t)=>{const a=Math.abs(t),s=t>=0?1:-1,W=F.W,j=F.jaw,cx=t*W*.62;
  const wF=W*(1-.13*a),wB=W*(1+.07*a),wR=s>0?wF:wB,wL=s>0?wB:wF,top=-100,ch=F.chin;
  const p=new Path2D();p.moveTo(0,top);
  p.bezierCurveTo(wR*.72,top,wR,top+30,wR,-28);
  p.bezierCurveTo(wR*1.01,8,wR*.96*j,36,wR*.8*j,58);
  p.bezierCurveTo(wR*.6*j,82,cx+ch,96,cx,98);
  p.bezierCurveTo(cx-ch,96,-wL*.6*j,82,-wL*.8*j,58);
  p.bezierCurveTo(-wL*.96*j,36,-wL*1.01,8,-wL,-28);
  p.bezierCurveTo(-wL,top+30,-wL*.72,top,0,top);p.closePath();return {p,wR,wL,cx,s,a};};

/* волосы поверх головы (часть — за головой: back=true) */
PPL.hair=(c,F,H,t,back,lit)=>{const {wR,wL,s}=H,st=F.hair,col=F.hairC,top=-100;if(st==='bald'){if(back)return;
    // лысина: блик от света и редкие волосы над ушами
    c.save();c.clip(H.p);c.fillStyle=PPL.rg(c,-lit*18,-80,2,60,[[0,'rgba(255,248,236,.42)'],[1,'rgba(255,248,236,0)']]);c.fillRect(-90,-140,180,120);c.restore();
    c.fillStyle=PPL.rgba(col,.55);for(const sd of [-1,1]){const w=sd>0?wR:wL;c.beginPath();c.moveTo(sd*w*.98,-40);c.quadraticCurveTo(sd*w*1.04,-8,sd*w*.94,14);c.lineTo(sd*w*.86,10);c.quadraticCurveTo(sd*w*.92,-14,sd*w*.9,-38);c.closePath();c.fill();}return;}
  const p=new Path2D();
  if(st==='side'||st==='short'||st==='swept'||st==='grey'){
    if(back){if(st==='short')return;p.moveTo(-wL*1.04,-20);p.bezierCurveTo(-wL*1.12,-96,-wL*.5,top-14,0,top-12);p.bezierCurveTo(wR*.5,top-14,wR*1.12,-96,wR*1.04,-20);p.lineTo(wR*.9,-30);p.lineTo(-wL*.9,-30);p.closePath();}
    else{const pt=st==='swept'?-.2:st==='grey'?.35:.3,top2=top,px=(s>0?-1:1)*0+pt*W0(F);
      p.moveTo(-wL*1.02,-6);p.bezierCurveTo(-wL*1.1,-70,-wL*.66,top-16,-4,top-14);p.bezierCurveTo(wR*.66,top-16,wR*1.1,-70,wR*1.02,-6);
      p.lineTo(wR*.96,-8);p.bezierCurveTo(wR*.95,-38,wR*.8,-60,wR*.5,-66);
      if(st==='swept'){p.bezierCurveTo(wR*.1,-60,-wL*.2,-74,-wL*.55,-62);}
      else{p.bezierCurveTo(px+16,-72,px+6,-78,px,-70);p.bezierCurveTo(px-14,-58,-wL*.4,-62,-wL*.66,-60);}
      p.bezierCurveTo(-wL*.86,-50,-wL*.94,-30,-wL*.96,-8);p.closePath();}}
  else if(st==='long'){if(back){p.moveTo(-wL*1.16,170);p.bezierCurveTo(-wL*1.3,-100,-wL*.5,top-18,0,top-16);p.bezierCurveTo(wR*.5,top-18,wR*1.3,-100,wR*1.16,170);p.closePath();}
    else{p.moveTo(-wL*1.06,40);p.bezierCurveTo(-wL*1.14,-80,-wL*.6,top-18,0,top-16);p.bezierCurveTo(wR*.6,top-18,wR*1.14,-80,wR*1.06,40);p.lineTo(wR*.9,36);p.bezierCurveTo(wR*.92,-40,wR*.5,-74,s*12,-76);p.bezierCurveTo(-wL*.4,-62,-wL*.86,-40,-wL*.9,36);p.closePath();}}
  else if(st==='bun'||st==='bob'){if(back){p.moveTo(-wL*1.1,st==='bob'?40:-10);p.bezierCurveTo(-wL*1.2,-100,-wL*.5,top-16,0,top-14);p.bezierCurveTo(wR*.5,top-16,wR*1.2,-100,wR*1.1,st==='bob'?40:-10);p.closePath();
      if(st==='bun'){p.moveTo(-s*20+28,top-6);p.arc(-s*10,top-14,26,0,Math.PI*2);}}
    else{p.moveTo(-wL*1.04,st==='bob'?36:-4);p.bezierCurveTo(-wL*1.12,-76,-wL*.6,top-16,0,top-14);p.bezierCurveTo(wR*.6,top-16,wR*1.12,-76,wR*1.04,st==='bob'?36:-4);
      p.lineTo(wR*.92,st==='bob'?30:-10);p.bezierCurveTo(wR*.9,-46,wR*.5,-70,-s*6,-74);p.bezierCurveTo(-wL*.5,-70,-wL*.9,-46,-wL*.92,st==='bob'?30:-10);p.closePath();}}
  c.save();c.fillStyle=PPL.lg(c,lit*W0(F),top,-lit*W0(F),0,[[0,PPL.mix(col,'#ffffff',.18)],[.6,col],[1,PPL.mix(col,'#000000',.35)]]);c.fill(p);
  // пряди
  if(!back){c.clip(p);c.strokeStyle=PPL.rgba(PPL.mix(col,'#ffffff',.3),.14);c.lineWidth=1.6;for(let i=0;i<4;i++){const x=-30+i*20;c.beginPath();c.moveTo(x,top-6);c.quadraticCurveTo(x+16,-84,x+26,-66);c.stroke();}}
  c.restore();};
function W0(F){return F.W;}

PPL.neck=(c,F,cx,sk,dark)=>{c.fillStyle=PPL.lg(c,0,70,0,150,[[0,PPL.mix(dark,'#000000',.3)],[.45,dark],[1,PPL.mix(sk,'#2a1412',.35)]]);c.beginPath();c.moveTo(cx*.5-30*(F.round||1),62);c.lineTo(cx*.5+30*(F.round||1),62);c.bezierCurveTo(cx*.45+33*(F.round||1),100,cx*.4+40*(F.round||1),118,cx*.4+52*(F.round||1),140);c.lineTo(cx*.4-52*(F.round||1),140);c.bezierCurveTo(cx*.4-40*(F.round||1),118,cx*.45-33*(F.round||1),100,cx*.5-30*(F.round||1),62);c.closePath();c.fill();};
/* голова целиком. o: {t (поворот), lit (−1 свет слева, 1 справа), key (цвет света), rim (контровой цвет), ra, look [dx,dy], mood, amb (тень 0…1)} */
PPL.head=(c,F,o={})=>{const t=o.t||0,lit=o.lit??-1,key=o.key||'#fff1dc',amb=o.amb??.35,H=PPL.headPath(F,t),{cx,s,a,wR,wL}=H;
  const sk=F.skin,dark=PPL.mix(sk,'#2a1412',.5+amb*.25),light=PPL.mix(sk,key,.22);
  // волосы сзади
  PPL.hair(c,F,H,t,true,lit);
  if(o.neck!==false)PPL.neck(c,F,cx,sk,dark);
  // ухо со стороны затылка
  const ex=-s*(s>0?wL:wR)*.97,ew=a<.15?1:1.15;for(const sd of (a<.15?[-1,1]:[-s])){const x=sd===-s?ex:sd*(sd>0?wR:wL)*.97;
    c.fillStyle=PPL.mix(sk,'#3a1a16',.18+(sd===lit?0:.18));c.beginPath();c.ellipse(x,4,9*ew,19,sd*.12,0,Math.PI*2);c.fill();
    c.fillStyle=PPL.rgba('#5a2a22',.35);c.beginPath();c.ellipse(x+sd*1.5,5,4.5,11,0,0,Math.PI*2);c.fill();}
  // кожа: основа, свет с одной стороны, тень с другой
  c.save();c.clip(H.p);c.fillStyle=sk;c.fillRect(-100,-140,200,260);
  c.fillStyle=PPL.lg(c,lit*70,0,-lit*70,0,[[0,PPL.rgba(light,.55)],[.45,PPL.rgba(sk,0)],[.78,PPL.rgba(dark,.45)],[1,PPL.rgba(dark,.8)]]);c.fillRect(-100,-140,200,260);
  // сверху под волосами — чуть темнее, снизу к подбородку — тень
  c.fillStyle=PPL.lg(c,0,-112,0,110,[[0,PPL.rgba(dark,.25)],[.3,PPL.rgba(dark,0)],[.82,PPL.rgba(dark,0)],[1,PPL.rgba(dark,.35)]]);c.fillRect(-100,-140,200,260);
  // скула в тени
  const shx=cx-lit*34;c.fillStyle=PPL.rg(c,shx,34,4,42,[[0,PPL.rgba(dark,.32)],[1,PPL.rgba(dark,0)]]);c.fillRect(-100,-140,200,260);
  const lx=cx+lit*F.W*.42;c.fillStyle=PPL.rg(c,lx,8,2,F.W*.34,[[0,PPL.rgba(light,.32)],[1,PPL.rgba(light,0)]]);c.fillRect(-120,-140,240,260);
  const jx=-lit*(lit<0?wR:wL)*.78;c.fillStyle=PPL.rg(c,jx,62,4,F.W*.5,[[0,PPL.rgba(dark,.38)],[1,PPL.rgba(dark,0)]]);c.fillRect(-120,-140,240,260);
  // щетина
  if(F.stub){c.save();c.filter=`blur(${Math.max(1,(o.blurS||1)*2.5)}px)`;c.fillStyle=PPL.rgba(PPL.mix(F.hairC||'#1a1410','#3a2a22',.3),F.stub*.36);c.beginPath();c.moveTo(-wL*.9,40);c.bezierCurveTo(-wL*.7,96,cx-10,108,cx,106);c.bezierCurveTo(cx+10,108,wR*.7,96,wR*.9,40);
    c.bezierCurveTo(wR*.5,70,cx+20,66,cx,64);c.bezierCurveTo(cx-20,66,-wL*.5,70,-wL*.9,40);c.closePath();c.fill();
    c.globalAlpha=.6;c.beginPath();c.ellipse(cx,50,20,4.5,0,0,Math.PI*2);c.fill();c.restore();}
  // глазницы
  const eY=-4,eS=F.W*.44,eNear=cx-s*eS*(1+.08*a),eFar=cx+s*eS*(1-.4*a),ewN=F.W*.2*F.eye,ewF=F.W*.2*F.eye*(1-.45*a);
  for(const [x,w] of [[eNear,ewN],[eFar,ewF]]){c.fillStyle=PPL.rg(c,x,eY-4,2,w*2.1,[[0,PPL.rgba(dark,.34)],[1,PPL.rgba(dark,0)]]);c.fillRect(x-40,eY-40,80,70);}
  // нос: тень спинки и кончика со стороны тени
  const nx=cx+s*7*a,nTip=[nx+s*5*a+t*6,34];
  c.fillStyle=PPL.lg(c,nx-lit*8,0,nx+lit*4,0,[[0,PPL.rgba(dark,.5)],[1,PPL.rgba(dark,0)]]);c.beginPath();c.moveTo(nx-lit*2,-4);c.quadraticCurveTo(nx-lit*7,18,nTip[0]-lit*8,30);c.lineTo(nTip[0]+lit*2,32);c.quadraticCurveTo(nx+lit*1,14,nx+lit*2,-4);c.closePath();c.fill();
  c.fillStyle=PPL.rgba(dark,.55);c.beginPath();c.ellipse(nTip[0],nTip[1]+5,11-3*a,4.2,0,0,Math.PI*2);c.fill();
  c.fillStyle=PPL.rgba('#3a1814',.55);c.beginPath();c.ellipse(nTip[0]+s*(7-2*a),nTip[1]+5,2.6,1.8,0,0,Math.PI*2);c.fill();if(a<.35){c.beginPath();c.ellipse(nTip[0]-s*7,nTip[1]+5,2.6,1.8,0,0,Math.PI*2);c.fill();}
  c.fillStyle=PPL.rgba(light,.45);c.beginPath();c.ellipse(nTip[0]+lit*3,nTip[1]-2,3.2,2.2,0,0,Math.PI*2);c.fill();
  // рот: линия и тень нижней губы
  const mY=54+(F.fem?-2:0),mw=F.W*.26*(1-.25*a),mood=o.mood||'flat',lc=mood==='smirk'?-5:mood==='smile'?-4:mood==='sad'?3:0;
  c.fillStyle=PPL.rgba(F.fem?'#a8524a':'#7a3a30',F.fem?.55:.35);c.beginPath();c.ellipse(cx+s*2*a,mY+5,mw*.62,3.6,0,0,Math.PI*2);c.fill();
  c.strokeStyle=PPL.mix(sk,'#2a0e0c',.72);c.lineWidth=2.6;c.lineCap='round';c.beginPath();c.moveTo(cx-mw,mY+(mood==='smirk'?1:lc*.4));c.quadraticCurveTo(cx,mY+1.5,cx+mw*(1-.15*a),mY+lc);c.stroke();
  c.fillStyle=PPL.rgba(dark,.28);c.beginPath();c.ellipse(cx,mY+12,10,3.2,0,0,Math.PI*2);c.fill();
  // складки у взрослых
  if(F.age){c.strokeStyle=PPL.rgba(dark,.35);c.lineWidth=1.6;c.beginPath();c.moveTo(cx-mw-6,34);c.quadraticCurveTo(cx-mw-10,48,cx-mw-4,62);c.moveTo(cx+mw+6,34);c.quadraticCurveTo(cx+mw+10,48,cx+mw+4,62);c.stroke();
    c.beginPath();c.moveTo(cx-34,-44);c.lineTo(cx-12,-46);c.moveTo(cx+12,-46);c.lineTo(cx+34,-44);c.stroke();}
  c.restore();
  // глаза
  const lk=o.look||[0,0];
  for(const [x,w,far] of [[eNear,ewN,0],[eFar,ewF,1]]){const h=w*.42,ix=x+lk[0]*w*.35,iy=eY+lk[1]*2;
    c.save();c.beginPath();c.moveTo(x-w,eY);c.bezierCurveTo(x-w*.5,eY-h*1.3,x+w*.45,eY-h*1.35,x+w,eY-1);c.bezierCurveTo(x+w*.4,eY+h*.9,x-w*.5,eY+h*.85,x-w,eY);c.closePath();
    c.fillStyle=PPL.mix('#e9e0d6',PPL.mix(sk,'#000000',.25),.25+amb*.35);c.fill();c.clip();
    c.fillStyle=o.iris||'#3a2a1e';c.beginPath();c.arc(ix,iy,h*1.12,0,Math.PI*2);c.fill();c.fillStyle='#0c0806';c.beginPath();c.arc(ix,iy,h*.55,0,Math.PI*2);c.fill();
    c.fillStyle=PPL.rgba(dark,.45);c.fillRect(x-w,eY-h*1.4,w*2,h*.9);c.restore();
    c.fillStyle='rgba(255,252,246,.85)';c.beginPath();c.arc(ix+lit*h*.35,iy-h*.38,Math.max(1.2,h*.22),0,Math.PI*2);c.fill();
    c.strokeStyle=PPL.mix(sk,'#1a0a08',.8);c.lineWidth=2.4;c.lineCap='round';c.beginPath();c.moveTo(x-w*1.02,eY+.5);c.bezierCurveTo(x-w*.5,eY-h*1.32,x+w*.45,eY-h*1.38,x+w*1.04,eY-1.5);c.stroke();
    c.strokeStyle=PPL.rgba(dark,.5);c.lineWidth=1.4;c.beginPath();c.moveTo(x-w*.8,eY-h*1.9);c.quadraticCurveTo(x,eY-h*2.6,x+w*.85,eY-h*1.8);c.stroke();}
  // брови
  const bY=eY-20,bm=mood==='stern'?4:mood==='smirk'?-2:0;c.strokeStyle=F.brow;c.lineCap='round';
  for(const [x,w,sd] of [[eNear,ewN,-s],[eFar,ewF,s]]){const inner=x-sd*w*.2,outer=x+sd*w*1.1;c.lineWidth=F.bw;c.beginPath();c.moveTo(inner-sd*w*.4,bY+bm+1);c.quadraticCurveTo(x,bY-4,outer,bY+2+(mood==='smirk'&&sd===s?-5:0));c.stroke();}
  // очки: тонкая тёмная оправа, блик на стекле
  if(F.glasses===2){c.save();for(const [x,w] of [[eNear,ewN],[eFar,ewF]]){c.fillStyle='#07070a';c.beginPath();c.roundRect(x-w*1.4,eY-w*.85,w*2.8,w*1.6,[w*.3,w*.3,w*.8,w*.8]);c.fill();c.fillStyle='rgba(255,70,170,.35)';c.beginPath();c.moveTo(x-w*.9,eY-w*.7);c.lineTo(x-w*.2,eY-w*.7);c.lineTo(x-w*1.1,eY+w*.6);c.lineTo(x-w*1.3,eY+w*.2);c.closePath();c.fill();}
    c.strokeStyle='#07070a';c.lineWidth=4;c.beginPath();c.moveTo(Math.min(eNear,eFar)+Math.min(ewN,ewF)*1.3,eY-4);c.lineTo(Math.max(eNear,eFar)-Math.min(ewN,ewF)*1.3,eY-4);c.stroke();c.restore();}
  else if(F.glasses){c.save();c.strokeStyle='#1c1a1a';c.lineWidth=3;for(const [x,w] of [[eNear,ewN],[eFar,ewF]]){c.beginPath();c.roundRect(x-w*1.32,eY-w*.78,w*2.64,w*1.5,w*.42);c.stroke();
      c.fillStyle='rgba(220,235,255,.10)';c.fill();c.save();c.clip();c.fillStyle='rgba(255,255,255,.22)';c.beginPath();c.moveTo(x-w*.6,eY-w*.9);c.lineTo(x-w*.1,eY-w*.9);c.lineTo(x-w*.9,eY+w*.8);c.lineTo(x-w*1.4,eY+w*.8);c.closePath();c.fill();c.restore();}
    const xa=Math.min(eNear,eFar),xb=Math.max(eNear,eFar),wa=xa===eNear?ewN:ewF,wb=xb===eNear?ewN:ewF;c.beginPath();c.moveTo(xa+wa*1.32,eY-2);c.quadraticCurveTo((xa+xb)/2,eY-8,xb-wb*1.32,eY-2);c.stroke();c.restore();}
  // волосы спереди
  PPL.hair(c,F,H,t,false,lit);
  // контровой свет по краю головы
  if(o.rim){const rs=o.rs??-lit;c.save();c.clip(H.p);c.globalCompositeOperation='screen';c.fillStyle=PPL.lg(c,rs*(rs>0?wR:wL),0,rs*((rs>0?wR:wL)-16),0,[[0,PPL.rgba(o.rim,o.ra??.8)],[1,PPL.rgba(o.rim,0)]]);c.fillRect(-110,-150,220,280);c.restore();}
  return H;};

/* плечи и торс: костюм / рубашка / свитер. o.cloth: {k:'suit'|'shirt'|'sweater', c1, c2, tie}
   v10: плечи покатые, руки вдоль тела отдельными рукавами (o.arms: 'both' | 'L' | 'R' | 'none' — какие опущены), талия уже, o.len — длина торса */
PPL.body=(c,F,o={})=>{const sh=o.sh||1,lit=o.lit??-1,C=o.cloth||{k:'suit'},col=C.c1||'#23262d',W=F.W*(F.fem?2:2.3)*sh*(F.round?1.1:1),amb=o.amb??.35,Ln=o.len||430,arms=o.arms||'both';
  const sideOn=sd=>arms==='both'||(arms==='L'&&sd<0)||(arms==='R'&&sd>0);
  // торс (между рукавами): от шеи по покатым плечам, подмышки, к талии
  const T=new Path2D();T.moveTo(-40,112);T.bezierCurveTo(-70,118,-W*.7,126,-W*.86,146);T.bezierCurveTo(-W*.9,170,-W*.8,200,-W*.76,232);T.bezierCurveTo(-W*.72,300,-W*.66,Ln-60,-W*.66,Ln);
  T.lineTo(W*.66,Ln);T.bezierCurveTo(W*.66,Ln-60,W*.72,300,W*.76,232);T.bezierCurveTo(W*.8,200,W*.9,170,W*.86,146);T.bezierCurveTo(W*.7,126,70,118,40,112);T.closePath();
  const shadeG=(x0,x1)=>PPL.lg(c,x0,0,x1,0,[[0,PPL.rgba(PPL.mix(col,'#ffffff',.28),.55)],[.5,PPL.rgba(col,0)],[1,PPL.rgba('#000000',.42+amb*.2)]]);
  c.save();c.fillStyle=col;c.fill(T);c.save();c.clip(T);c.fillStyle=shadeG(lit*W,-lit*W);c.fillRect(-W*1.3,100,W*2.6,Ln);
  if(C.k==='suit'||C.k==='shirt'){c.fillStyle=C.c2||'#e9e6df';c.beginPath();c.moveTo(-38,112);c.lineTo(-20,104);c.lineTo(0,150);c.lineTo(20,104);c.lineTo(38,112);c.lineTo(0,C.k==='suit'?236:C.chain?205:Ln);c.closePath();c.fill();
    c.fillStyle=PPL.rgba('#000000',.18);c.beginPath();c.moveTo(-20,104);c.lineTo(0,150);c.lineTo(20,104);c.lineTo(0,118);c.closePath();c.fill();
    if(C.tie){c.fillStyle=C.tie;c.beginPath();c.moveTo(-9,140);c.lineTo(9,140);c.lineTo(14,300);c.lineTo(0,318);c.lineTo(-14,300);c.closePath();c.fill();c.fillStyle=PPL.mix(C.tie,'#000000',.3);c.beginPath();c.moveTo(-10,128);c.lineTo(10,128);c.lineTo(8,144);c.lineTo(-8,144);c.closePath();c.fill();
      c.fillStyle=PPL.rgba('#ffffff',.12);c.beginPath();c.moveTo(-4,150);c.lineTo(2,150);c.lineTo(4,290);c.lineTo(-1,296);c.closePath();c.fill();}
    if(C.k==='suit'){c.fillStyle=PPL.mix(col,'#000000',.22);for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*38,112);c.lineTo(sd*64,128);c.lineTo(sd*50,196);c.lineTo(sd*6,300);c.lineTo(sd*2,236);c.closePath();c.fill();}
      c.strokeStyle=PPL.rgba(PPL.mix(col,'#ffffff',.45),.22);c.lineWidth=2;for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*64,128);c.lineTo(sd*50,196);c.lineTo(sd*6,300);c.stroke();}
      // пуговица и складка у пуговицы
      c.fillStyle=PPL.mix(col,'#000000',.45);c.beginPath();c.arc(4,Ln-80,5,0,Math.PI*2);c.fill();c.strokeStyle=PPL.rgba('#000000',.25);c.lineWidth=2;c.beginPath();c.moveTo(4,Ln-80);c.quadraticCurveTo(-W*.3,Ln-110,-W*.5,Ln-60);c.stroke();}}
  if(C.chain){c.strokeStyle='#e6c25a';c.lineWidth=3.5;c.beginPath();c.moveTo(-30,114);c.quadraticCurveTo(0,176,30,114);c.stroke();c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=1.2;c.beginPath();c.moveTo(-20,130);c.quadraticCurveTo(-6,160,4,162);c.stroke();}
  if(C.k==='sweater'){c.fillStyle=PPL.mix(col,'#000000',.22);c.beginPath();c.ellipse(0,114,46,16,0,0,Math.PI*2);c.fill();
    c.strokeStyle=PPL.rgba('#000000',.18);c.lineWidth=2;for(let i=0;i<4;i++){c.beginPath();c.moveTo(-W*.5+i*W*.3,200);c.quadraticCurveTo(-W*.4+i*W*.3,300,-W*.45+i*W*.3,Ln);c.stroke();}}
  c.fillStyle=PPL.rg(c,0,120,10,90,[[0,'rgba(0,0,0,.32)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-140,96,280,140);
  if(o.rim){const rs=o.rs??-lit;c.globalCompositeOperation='screen';c.fillStyle=PPL.lg(c,rs*W*.86,0,rs*(W*.86-24),0,[[0,PPL.rgba(o.rim,(o.ra??.7)*.8)],[1,PPL.rgba(o.rim,0)]]);c.fillRect(-W*1.3,100,W*2.6,Ln);}
  c.restore();
  // рукава вдоль тела: от плеча вниз, у локтя чуть наружу
  for(const sd of [-1,1]){if(!sideOn(sd))continue;const A=new Path2D();A.moveTo(sd*W*.74,132);A.bezierCurveTo(sd*W*.92,128,sd*W*1.04,150,sd*W*1.05,190);A.bezierCurveTo(sd*W*1.08,260,sd*W*1.06,Ln-80,sd*W*1.02,Ln);
    A.lineTo(sd*W*.7,Ln);A.bezierCurveTo(sd*W*.72,Ln-90,sd*W*.74,280,sd*W*.76,232);A.bezierCurveTo(sd*W*.8,200,sd*W*.78,160,sd*W*.74,132);A.closePath();
    const light=sd===lit;c.fillStyle=light?PPL.mix(col,'#ffffff',.08):PPL.mix(col,'#000000',.18);c.fill(A);
    c.save();c.clip(A);c.fillStyle=PPL.lg(c,sd*W*.7,0,sd*W*1.06,0,[[0,'rgba(0,0,0,.28)'],[.5,'rgba(0,0,0,0)'],[1,light?PPL.rgba(PPL.mix(col,'#ffffff',.4),.3):'rgba(0,0,0,.3)']]);c.fillRect(-W*1.3,100,W*2.6,Ln);
    c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=2;c.beginPath();c.moveTo(sd*W*.84,Ln*.6);c.quadraticCurveTo(sd*W*.95,Ln*.62,sd*W*1.02,Ln*.58);c.stroke();
    if(o.rim&&(o.rs??-lit)===sd){c.globalCompositeOperation='screen';c.fillStyle=PPL.lg(c,sd*W*1.06,0,sd*W*.9,0,[[0,PPL.rgba(o.rim,o.ra??.7)],[1,PPL.rgba(o.rim,0)]]);c.fillRect(-W*1.3,100,W*2.6,Ln);}c.restore();}
  c.restore();return W;};

/* рука: плечо → локоть → кисть (в координатах вызывающего), с тенью и светом */
PPL.arm=(c,P,o={})=>{const col=o.col||'#23262d',w0=o.w0||46,w1=o.w1||34,lit=o.lit??-1;const [A,B,Cp]=P;
  const seg=(a,b,wa,wb)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;c.beginPath();c.moveTo(a[0]+nx*wa/2,a[1]+ny*wa/2);c.lineTo(b[0]+nx*wb/2,b[1]+ny*wb/2);c.lineTo(b[0]-nx*wb/2,b[1]-ny*wb/2);c.lineTo(a[0]-nx*wa/2,a[1]-ny*wa/2);c.closePath();
    c.fillStyle=PPL.lg(c,a[0]+nx*wa/2*lit,a[1]+ny*wa/2*lit,a[0]-nx*wa/2*lit,a[1]-ny*wa/2*lit,[[0,PPL.mix(col,'#ffffff',.22)],[.5,col],[1,PPL.mix(col,'#000000',.4)]]);c.fill();
    c.beginPath();c.arc(b[0],b[1],wb/2,0,Math.PI*2);c.fillStyle=col;c.fill();};
  seg(A,B,w0,(w0+w1)/2);seg(B,Cp,(w0+w1)/2,w1);
  if(o.cuff){c.fillStyle=o.cuff;const dx=Cp[0]-B[0],dy=Cp[1]-B[1],L=Math.hypot(dx,dy)||1;c.save();c.translate(Cp[0]-dx/L*4,Cp[1]-dy/L*4);c.rotate(Math.atan2(dy,dx));c.fillRect(-4,-w1*.45,8,w1*.9);c.restore();}};

/* кисть: x,y — запястье; ang — куда смотрят пальцы; pose: 'flat' (ладонь вниз на столе) | 'hold' (держит предмет) | 'point' */
PPL.hand=(c,x,y,s,ang,o={})=>{const sk=o.skin||'#d8a184',lit=o.lit??-1,dark=PPL.mix(sk,'#2a1412',.45);c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);
  const p=new Path2D();p.moveTo(0,-15);p.bezierCurveTo(18,-18,40,-17,52,-13);p.bezierCurveTo(60,-10,62,-2,58,2);p.bezierCurveTo(62,6,62,12,56,14);p.bezierCurveTo(46,17,22,18,0,15);p.closePath();
  c.fillStyle=PPL.lg(c,0,-18*lit,0,18*lit,[[0,PPL.mix(sk,'#fff4e6',.2)],[.6,sk],[1,dark]]);c.fill(p);
  c.strokeStyle=PPL.rgba(dark,.6);c.lineWidth=1.4;for(const yy of [-6,0,6]){c.beginPath();c.moveTo(38,yy);c.lineTo(56,yy*.9);c.stroke();}
  // большой палец
  c.fillStyle=PPL.mix(sk,'#2a1412',.15);c.beginPath();c.moveTo(6,-14);c.bezierCurveTo(16,-26,30,-30,38,-26);c.bezierCurveTo(42,-24,40,-19,34,-19);c.bezierCurveTo(24,-18,16,-12,10,-8);c.closePath();c.fill();
  c.restore();};

/* человек по пояс за столом: голова + торс + руки. o: x,y — центр головы на экране, s — масштаб; arms — [[плечо, локоть, кисть, угол кисти], …] в единицах человека */
PPL.bust=(c,type,o={})=>{const F=typeof type==='string'?PPL.T[type]:type;c.save();c.translate(o.x,o.y);c.scale(o.s,o.s);if(o.tilt)c.rotate(o.tilt);
  const L=o.lit??-1;{const sk=F.skin,dk=PPL.mix(sk,'#2a1412',.5+(o.amb??.35)*.25);c.save();if(o.ht)c.translate(o.ht[0]*.6,o.ht[1]*.3);PPL.neck(c,F,(o.t||0)*F.W*.62,sk,dk);c.restore();}PPL.body(c,F,{cloth:o.cloth,lit:L,rim:o.rim,rs:o.rs,ra:o.ra,amb:o.amb,sh:o.sh,arms:o.down,len:o.len});
  if(o.arms)for(const A of o.arms){PPL.arm(c,[A[0],A[1],A[2]],{col:(o.cloth&&o.cloth.c1)||'#23262d',lit:L,cuff:(o.cloth&&o.cloth.c2)||'#e9e6df'});if(A[3]!==undefined)PPL.hand(c,A[2][0],A[2][1],A[4]||1.25,A[3],{skin:F.skin,lit:L});}
  c.save();if(o.ht)c.translate(o.ht[0],o.ht[1]);if(o.hr)c.rotate(o.hr);PPL.head(c,F,{...o,neck:false});c.restore();
  c.restore();};


/* ================= руки в 3D (v10): кисть в мире, проекция камерой ================= */
// вектор: сложение, масштаб, нормализация, векторное произведение
PPL.v=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k];
PPL.n=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return [a[0]/l,a[1]/l,a[2]/l];};
PPL.x=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
// капсула в локальных координатах кисти (u вдоль пальцев, v к большому пальцу): база (u,v), угол a от u, длина L, ширина w → контур
PPL.cap=(u,v,a,L,w,n=7)=>{const ca=Math.cos(a),sa=Math.sin(a),r=w/2,P=[];
  for(let i=0;i<=n;i++){const q=Math.PI/2+i/n*Math.PI;P.push([u+Math.cos(q)*r*ca-Math.sin(q)*r*sa*0,v+Math.sin(q)*r]);}
  // проще: прямоугольник со скруглёнными концами в системе пальца, потом поворот
  const Q=[];for(let i=0;i<=n;i++){const q=-Math.PI/2+i/n*Math.PI;Q.push([L-r+Math.cos(q)*r,Math.sin(q)*r]);}
  for(let i=0;i<=n;i++){const q=Math.PI/2+i/n*Math.PI;Q.push([r*.6+Math.cos(q)*r*.6,Math.sin(q)*r]);}
  return Q.map(([x,y])=>[u+x*ca-y*sa,v+x*sa+y*ca]);};
/* кисть. o: {O — запястье (мир), eu — куда пальцы, ew — тыльная сторона (наружу), side: 1 правая / −1 левая,
   pose: 'flat' (лежит), 'point' (указывает), sk — кожа, L — свет на экране [x,y], k — размер (1 = 18,5 см), only:'thumb'} */
PPL.hand3=(c,cam,o)=>{const eu=PPL.n(o.eu),ew0=PPL.n(o.ew),ev0=PPL.n(PPL.x(eu,ew0)),ew=PPL.n(PPL.x(ev0,eu)),ev=PPL.v([0,0,0],ev0,-(o.side||1)),k=o.k||1,sk=o.sk||'#d8a184',pose=o.pose||'flat';
  const W=(u,v,w)=>{const p=PPL.v(PPL.v(PPL.v(o.O,eu,u*k),ev,v*k),ew,w*k);return cam.P(p[0],p[1],p[2]);};
  const ht=(u,top)=>top?(u<10?2.5-u*.05:pose==='flat'?1.9-(u-10)*.14:2.2):0;
  // части кисти: ладонь, пальцы, большой палец
  const palm=[[0,-3.1],[4.5,-4.1],[9.4,-3.9],[10.2,-2],[10.6,0],[10.3,2.1],[9.6,4.1],[4,3.9],[0,3]];
  let F=[];
  if(pose==='flat')F=[[9.2,3,.06,7,1.85],[10,1,.02,7.8,1.85],[9.8,-1,-.03,7.2,1.75],[9,-2.9,-.09,5.6,1.5]];
  else F=[[9.3,3,.03,7.2,1.8],[9.9,1,0,2.6,2.0],[9.7,-1,0,2.4,1.9],[9,-2.9,0,2.1,1.7]];
  const thumb=pose==='flat'?[2.6,3.4,.78,6.2,2.1]:[3,3.6,.28,5.6,2.0];
  const parts=[palm,...F.map(f=>PPL.cap(...f)),PPL.cap(...thumb)];
  const path=(top,only)=>{const p=new Path2D();const L=only==='thumb'?[parts[parts.length-1]]:parts;
    for(const poly of L){poly.forEach(([u,v],i)=>{const q=W(u,v,ht(u,top));i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]);});p.closePath();}return p;};
  const bb=[1e9,1e9,-1e9,-1e9];for(const poly of parts)for(const [u,v] of poly){const q=W(u,v,0);bb[0]=Math.min(bb[0],q[0]);bb[1]=Math.min(bb[1],q[1]);bb[2]=Math.max(bb[2],q[0]);bb[3]=Math.max(bb[3],q[1]);}
  const L=o.L||[-.5,-.8],dark=PPL.mix(sk,'#2a1412',.5);
  c.save();
  if(o.shadow!==false){c.save();c.filter=`blur(${Math.max(2,(bb[2]-bb[0])*.06)}px)`;c.fillStyle='rgba(20,10,4,.38)';c.translate(-L[0]*(bb[2]-bb[0])*.06,-L[1]*(bb[3]-bb[1])*.08);c.fill(path(false,o.only));c.restore();}
  if(!o.only){c.fillStyle=dark;c.fill(path(false));}
  const P=path(true,o.only);
  c.fillStyle=PPL.lg(c,bb[0]+(bb[2]-bb[0])*(.5+L[0]*.6),bb[1]+(bb[3]-bb[1])*(.5+L[1]*.6),bb[0]+(bb[2]-bb[0])*(.5-L[0]*.6),bb[1]+(bb[3]-bb[1])*(.5-L[1]*.6),
    [[0,PPL.mix(sk,'#fff2e4',.22)],[.55,sk],[1,PPL.mix(sk,'#3a1c14',.38)]]);c.fill(P);
  if(!o.only){c.save();c.clip(P);
    // тень у запястья (рукав), костяшки, промежутки между пальцами
    const w0=W(0,0,2.6),w1=W(4,0,2.4);c.fillStyle=PPL.lg(c,w0[0],w0[1],w1[0],w1[1],[[0,PPL.rgba(dark,.55)],[1,PPL.rgba(dark,0)]]);c.fillRect(bb[0]-20,bb[1]-20,bb[2]-bb[0]+40,bb[3]-bb[1]+40);
    for(const f of F){const q=W(f[0]+.3,f[1],ht(f[0],true)+.2);c.fillStyle=PPL.rgba(PPL.mix(sk,'#fff2e4',.4),.35);c.beginPath();c.ellipse(q[0],q[1],Math.max(1,.75*q[3]*k),Math.max(.8,.5*q[3]*k),0,0,Math.PI*2);c.fill();}
    c.strokeStyle=PPL.rgba(dark,.55);c.lineWidth=Math.max(.8,.18*W(9,0,2)[3]*k);
    if(pose==='flat')for(const v of [2,0,-1.95]){const a=W(9.9,v,1.9),b=W(15.6,v+(v>0?.4:v<0?-.25:0),1);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
    else{for(const v of [0,-1.95]){const a=W(10,v,2.1),b=W(12,v,2);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}const a=W(10.2,2,2.1),b=W(16,2.1,2.1);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
    c.restore();}
  c.restore();return {bb,W};};
/* рука 3D: плечо S → локоть E → запястье Wr (мир). Ширина в см, рукав пиджака, манжета */
PPL.arm3=(c,cam,S,E,Wr,o={})=>{const s=cam.P(...S),e=cam.P(...E),w=cam.P(...Wr);if(s[2]<=3||e[2]<=3||w[2]<=3)return;
  PPL.arm(c,[s,e,w],{col:o.col||'#23262d',w0:(o.ws||12.5)*s[3],w1:(o.ww||8.5)*w[3],lit:o.lit??-1});
  if(o.cuff!==false){const d=PPL.n([Wr[0]-E[0],Wr[1]-E[1],Wr[2]-E[2]]),a=cam.P(...PPL.v(Wr,d,-1.6)),b=w,ang=Math.atan2(b[1]-a[1],b[0]-a[0]),r=(o.ww||8.5)*.55*w[3];
    c.save();c.translate((a[0]+b[0])/2,(a[1]+b[1])/2);c.rotate(ang);c.fillStyle=o.cuff||'#e9e6df';c.beginPath();c.roundRect(-Math.hypot(b[0]-a[0],b[1]-a[1])/2,-r,Math.hypot(b[0]-a[0],b[1]-a[1]),r*2,r*.3);c.fill();c.restore();}};

/* рукав в 3D одним контуром: плечо S → локоть E → запястье Wr, ширины в см (ws, we, ww); свет — сторона lit (−1 слева / 1 справа на экране) */
PPL.sleeve3=(c,cam,S,E,Wr,o={})=>{const N=20,wS=o.ws||12,wE=o.we||10.4,wW=o.ww||8.4,col=o.col||'#23262d',lit=o.lit??-1;
  const C=[2*E[0]-(S[0]+Wr[0])/2,2*E[1]-(S[1]+Wr[1])/2,2*E[2]-(S[2]+Wr[2])/2],M=[];
  for(let i=0;i<=N;i++){const t=i/N,a=(1-t)*(1-t),b=2*t*(1-t),d=t*t,p=[a*S[0]+b*C[0]+d*Wr[0],a*S[1]+b*C[1]+d*Wr[1],a*S[2]+b*C[2]+d*Wr[2]],q=cam.P(p[0],p[1],p[2]);if(q[2]<=3)return;
    const w=t<.5?wS+(wE-wS)*t*2:wE+(wW-wE)*(t-.5)*2;M.push([q[0],q[1],w*q[3]/2]);}
  const Lt=[],Rt=[];for(let i=0;i<=N;i++){const a=M[Math.max(0,i-1)],b=M[Math.min(N,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l;Lt.push([M[i][0]+nx*M[i][2],M[i][1]+ny*M[i][2],nx,ny]);Rt.push([M[i][0]-nx*M[i][2],M[i][1]-ny*M[i][2]]);}
  const P=new Path2D();P.moveTo(Lt[0][0],Lt[0][1]);for(const p of Lt)P.lineTo(p[0],p[1]);for(let i=N;i>=0;i--)P.lineTo(Rt[i][0],Rt[i][1]);P.closePath();
  // какая сторона светлая: нормаль L смотрит в сторону света?
  const mid=Math.floor(N/2),nl=Lt[mid],lightL=(nl[2]*lit)>0;
  c.save();c.fillStyle=col;c.fill(P);c.clip(P);
  for(let i=0;i<N;i++){const q=[Lt[i],Lt[i+1],Rt[i+1],Rt[i]];const g=c.createLinearGradient(Lt[i][0],Lt[i][1],Rt[i][0],Rt[i][1]);
    const hi=PPL.rgba(PPL.mix(col,'#ffffff',.3),.5),lo='rgba(0,0,0,.42)';g.addColorStop(0,lightL?hi:lo);g.addColorStop(.45,PPL.rgba(col,0));g.addColorStop(1,lightL?lo:hi);
    c.fillStyle=g;c.beginPath();c.moveTo(q[0][0],q[0][1]);for(const p of q)c.lineTo(p[0],p[1]);c.closePath();c.fill();}
  // складки у локтя
  c.strokeStyle='rgba(0,0,0,.3)';c.lineWidth=Math.max(1,M[mid][2]*.08);for(const k of [-2,0,2]){const i=mid+k,a=M[i],w=a[2];c.beginPath();c.moveTo(Rt[i][0],Rt[i][1]);c.quadraticCurveTo(a[0]+(Lt[i][0]-a[0])*.2+w*.15,a[1]+(Lt[i][1]-a[1])*.2+w*.1,a[0]+(Lt[i][0]-a[0])*.55,a[1]+(Lt[i][1]-a[1])*.55);c.stroke();}
  c.restore();
  // манжета рубашки у запястья
  if(o.cuff!==false){const i=N,a=M[N-1],b=M[N],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,r=M[N][2]*.86,len=Math.max(2,1.5*cam.P(Wr[0],Wr[1],Wr[2])[3]);
    c.save();c.translate(b[0],b[1]);c.rotate(Math.atan2(dy,dx));c.fillStyle=o.cuff||'#e9e6df';c.beginPath();c.roundRect(-len*.3,-r,len,r*2,r*.25);c.fill();c.fillStyle='rgba(0,0,0,.18)';c.fillRect(-len*.3,r*.2,len,r*.8);c.restore();}
  return M;};
/* большой палец поверх предмета: база B (мир), направление dir (мир), длина L и ширина w (см); у края — ноготь */
PPL.thumb3=(c,cam,B,dir,o={})=>{const L=o.L||5.2,w=o.w||2.2,d=PPL.n(dir),T=PPL.v(B,d,L),b=cam.P(B[0],B[1],B[2]),t=cam.P(T[0],T[1],T[2]);if(b[2]<=3||t[2]<=3)return;
  const sk=o.sk||'#d8a184',ang=Math.atan2(t[1]-b[1],t[0]-b[0]),len=Math.hypot(t[0]-b[0],t[1]-b[1]),r0=w*b[3]/2,r1=w*.42*t[3];
  c.save();c.translate(b[0],b[1]);c.rotate(ang);
  c.save();c.filter=`blur(${Math.max(1.5,r0*.35)}px)`;c.fillStyle='rgba(0,0,0,.3)';c.beginPath();c.ellipse(len*.5+r0*.15,r0*.35,len*.55,r0*.9,0,0,Math.PI*2);c.fill();c.restore();
  const p=new Path2D();p.moveTo(-r0*.2,-r0);p.bezierCurveTo(len*.4,-r0*1.05,len-r1*1.4,-r1*1.15,len,-r1*.2);p.bezierCurveTo(len+r1*.5,r1*.4,len-r1*.6,r1*1.1,len-r1*1.6,r1*1.05);p.bezierCurveTo(len*.45,r0*.95,len*.2,r0,-r0*.2,r0);p.closePath();
  c.fillStyle=PPL.lg(c,0,-r0,0,r0,[[0,PPL.mix(sk,'#fff2e4',.25)],[.6,sk],[1,PPL.mix(sk,'#3a1c14',.35)]]);c.fill(p);
  c.fillStyle=PPL.rgba('#fff4ec',.55);c.beginPath();c.ellipse(len-r1*1.1,-r1*.15,r1*1.05,r1*.72,0,0,Math.PI*2);c.fill();
  c.strokeStyle=PPL.rgba(PPL.mix(sk,'#3a1c14',.5),.55);c.lineWidth=Math.max(.8,r0*.12);c.beginPath();c.moveTo(len*.42,-r0*.7);c.quadraticCurveTo(len*.46,0,len*.42,r0*.7);c.stroke();
  c.restore();};

/* кисть 2D: указывает (pose 'point') или кулак с предметом ('fist'); x,y — запястье на экране, s — px на см, ang — куда пальцы */
PPL.hand2=(c,x,y,s,ang,o={})=>{const sk=o.sk||'#d8a184',pose=o.pose||'point',flip=o.flip?-1:1,dark=PPL.mix(sk,'#3a1c14',.42),lite=PPL.mix(sk,'#fff2e4',.25);
  c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s*flip);
  c.save();c.filter=`blur(${Math.max(1.5,s*.8)}px)`;c.fillStyle='rgba(0,0,0,.25)';c.beginPath();c.ellipse(8,3.2,9,4,0,0,Math.PI*2);c.fill();c.restore();
  const G=c.createLinearGradient(0,-4.5,0,4.5);G.addColorStop(0,lite);G.addColorStop(.55,sk);G.addColorStop(1,dark);
  // ладонь
  const B=new Path2D();B.moveTo(-.5,-3.6);B.bezierCurveTo(3,-4.4,7,-4.4,9,-3.4);B.bezierCurveTo(10.4,-2,10.6,2.2,9.6,3.6);B.bezierCurveTo(7,4.6,3,4.4,-.5,3.6);B.closePath();
  c.fillStyle=G;c.fill(B);
  // согнутые пальцы: три валика спереди-снизу
  for(let i=0;i<3;i++){const yy=-.6+i*1.55;c.fillStyle=G;c.beginPath();c.roundRect(7.2,yy,4.1-i*.2,1.75,.85);c.fill();c.strokeStyle=PPL.rgba(dark,.55);c.lineWidth=.12;c.stroke();}
  if(pose==='point'){// указательный палец
    const P=new Path2D();P.moveTo(8.2,-3.4);P.bezierCurveTo(11,-3.5,14.5,-3.1,16.6,-2.7);P.bezierCurveTo(17.4,-2.5,17.4,-1.3,16.6,-1.2);P.bezierCurveTo(14.5,-1.1,11,-1.3,8.4,-1.4);P.closePath();c.fillStyle=G;c.fill(P);
    c.fillStyle=PPL.rgba('#fff4ec',.5);c.beginPath();c.ellipse(16,-2.2,.75,.5,0,0,Math.PI*2);c.fill();
    c.strokeStyle=PPL.rgba(dark,.5);c.lineWidth=.14;c.beginPath();c.moveTo(12.5,-3.2);c.quadraticCurveTo(12.7,-2.3,12.5,-1.3);c.stroke();}
  else{c.fillStyle=G;c.beginPath();c.roundRect(7.4,-3.3,4,1.9,.9);c.fill();c.strokeStyle=PPL.rgba(dark,.55);c.lineWidth=.12;c.stroke();}
  // большой палец сверху
  const T=new Path2D();T.moveTo(3,-3.8);T.bezierCurveTo(5.5,-5,8,-4.2,9.6,-3.1);T.bezierCurveTo(10.3,-2.6,9.8,-1.9,9.1,-2.1);T.bezierCurveTo(7.4,-2.5,5.4,-2.4,3.4,-2.2);T.closePath();
  c.fillStyle=lite;c.fill(T);c.strokeStyle=PPL.rgba(dark,.45);c.lineWidth=.14;c.stroke(T);
  // костяшки — тени между пальцами
  c.strokeStyle=PPL.rgba(dark,.35);c.lineWidth=.16;c.beginPath();c.moveTo(4,-1);c.quadraticCurveTo(6,-.4,7.2,.2);c.moveTo(4,1.2);c.quadraticCurveTo(6,1.6,7.2,1.8);c.stroke();
  c.restore();};

/* человек в полный рост: ноги (брюки / платье), потом PPL.bust. o.legs: 'trousers' | 'dress'; o.lc — цвет брюк / платья; o.floor — где пол (ед.) */
PPL.full=(c,type,o={})=>{const F=typeof type==='string'?PPL.T[type]:type,W=F.W*(F.fem?2:2.3)*(F.round?1.1:1)*(o.sh||1),fl=o.floor||1400,lc=o.lc||'#15161b',L=o.lit??-1;
  c.save();c.translate(o.x,o.y);c.scale(o.s,o.s);if(o.tilt)c.rotate(o.tilt);
  const leg=(sd,w0,w1,y0,y1,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(sd*6,y0);c.lineTo(sd*(6+w0),y0);c.lineTo(sd*(4+w0*.62+w1*.4),y1);c.lineTo(sd*(4+w0*.62-w1*.6),y1);c.closePath();c.fill();};
  if(o.legs==='dress'){// ноги в колготках и туфли, потом платье
    for(const sd of [-1,1]){leg(sd,W*.26,W*.12,820,fl-26,PPL.mix(F.skin,'#1a1012',.45));c.fillStyle='#0b0a0d';c.beginPath();c.ellipse(sd*(W*.2),fl-14,W*.12,16,0,0,Math.PI*2);c.fill();}
    c.fillStyle=lc;c.beginPath();c.moveTo(-W*.66,420);c.bezierCurveTo(-W*.7,600,-W*.86,760,-W*.9,880);c.lineTo(W*.9,880);c.bezierCurveTo(W*.86,760,W*.7,600,W*.66,420);c.closePath();c.fill();
    c.fillStyle=PPL.lg(c,L*W,0,-L*W,0,[[0,PPL.rgba('#ffffff',.14)],[.5,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.4)']]);c.fill();}
  else{for(const sd of [-1,1]){leg(sd,W*.6,W*.36,420,fl-20,lc);c.fillStyle=PPL.lg(c,sd*W*.5,0,-sd*W*.1,0,[[0,sd===L?'rgba(255,255,255,.1)':'rgba(0,0,0,.35)'],[1,'rgba(0,0,0,0)']]);c.fill();
      c.fillStyle='#08080a';c.beginPath();c.ellipse(sd*(W*.36),fl-12,W*.22,20,0,0,Math.PI*2);c.fill();c.fillStyle='rgba(255,255,255,.12)';c.beginPath();c.ellipse(sd*(W*.36)-6,fl-22,W*.08,5,0,0,Math.PI*2);c.fill();}
    c.fillStyle='rgba(0,0,0,.35)';c.fillRect(-3,430,6,fl-470);}
  // тень у ног
  c.restore();
  PPL.bust(c,F,{...o,len:o.len||(o.legs==='dress'?440:470)});};
