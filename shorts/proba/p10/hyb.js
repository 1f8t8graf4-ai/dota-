// Гибрид, шаг 1 — лист «сколько аниме» (10.12; Андрей + Gemini: «никакой 3D-математики поворота головы,
// анфас — буквально g3.js, 3/4 и профиль — отдельные 2D-рисунки в том же стиле»).
// Анфас — doll() из g3.js как есть (без румянца и языка); уровни аниме — поля палитры hf/hl/wing/crease (в g3.js).
// 3/4 и профиль — свои плоские рисунки головы и тела в единицах куклы g3 (рост 100, ступни в 0), смотрят влево.
//   лист:  node render.mjs hyb sheet <папка> shots 0      (PRE: g3)
const HSTY=Q.get('style');
CLIP.init=async()=>{};
const HL_=[[1,'100 % · как g3'],[.7,'70 %'],[.4,'40 %']];
function lvP(P,A){const m=A>=1?0:A>=.7?1:2;return Object.assign({},P,{blush:0,
  eye:P.eye*[1,.78,.64][m],hf:[1,.92,.82][m],hl:[1,.55,0][m],wing:[1,.45,0][m],crease:m>0});}
const hlw=s=>Math.max(.24,2.7/s);
function blob(c,pts,fill,lw){smooth(c,pts);fs(c,fill,lw);}
// глаз g3 в нужной точке и со сжатием по ширине
function eyeAt(c,P,S,sx,cx,k,lw){c.save();c.translate(cx,0);c.scale(k,1);c.translate(-sx*2.85,0);eye(c,P,S,sx,lw/k*.6+lw*.4);c.restore();}
function browAt(c,P,S,sx,cx,k,mx){const ex=cx,by=-90.6,bi=(S.brow||0)*.75;c.save();c.translate(ex,0);c.scale(k,1);
  c.beginPath();c.moveTo(-sx*1.25,by+bi);c.quadraticCurveTo(sx*.4,by-.95+bi*.2,sx*2.0,by-.2);c.quadraticCurveTo(sx*.4,by-.3+bi*.2,-sx*1.25,by+(mx?.85:.6)+bi);c.closePath();c.fillStyle=P.hair;c.fill();c.restore();}

// ---------- 3/4 (смотрит влево) ----------
const F34=[[.6,-97.9],[4.6,-96.8],[6.8,-93.6],[7.1,-89.2],[6.5,-85.2],[5.0,-82.0],[2.4,-80.0],[-1.2,-79.2],[-3.3,-79.6],[-4.6,-81.1],[-5.5,-83.5],[-5.95,-86.4],[-6.0,-89.6],[-5.5,-93.2],[-3.6,-96.4]];
const F34M=[[.6,-97.9],[4.8,-96.8],[7.0,-93.6],[7.3,-89.2],[6.9,-85.0],[5.6,-81.8],[3.0,-79.7],[-1.0,-79.0],[-3.6,-79.4],[-5.0,-80.9],[-5.8,-83.5],[-6.15,-86.4],[-6.15,-89.6],[-5.6,-93.2],[-3.7,-96.5]];
function head34(c,P,S,lw){const mx=P.kind==='mx';
  if(!mx)blob(c,[[-4.5,-97.4],[0,-100.5],[5.6,-99.3],[8.7,-94.4],[9.7,-86],[10.1,-77],[10.7,-67],[10.5,-61.6],[6.8,-61.8],[4.6,-63.6],[3.4,-70],[2.6,-78],[1.0,-84],[-2,-92]],P.hair,lw);
  blob(c,mx?F34M:F34,P.skin,lw);
  // лёгкая тень на дальней щеке нет — плоско, как g3
  if(mx){c.beginPath();c.ellipse(4.7,-87.2,1.25,1.95,.08,0,TAU);fs(c,P.skin,lw*.9);c.beginPath();c.ellipse(4.55,-87.1,.55,1.1,.08,0,TAU);c.lineWidth=lw*.6;c.strokeStyle=P.nose;c.stroke();
    c.save();smooth(c,F34M);c.clip();c.beginPath();c.ellipse(-2.0,-80.0,3.4,1.7,0,0,TAU);c.fillStyle='rgba(70,60,66,.07)';c.fill();c.restore();}
  eyeAt(c,P,S,1,1.25,.95,lw);eyeAt(c,P,S,-1,-3.45,.66,lw);
  browAt(c,P,S,1,1.25,.95,mx);browAt(c,P,S,-1,-3.45,.62,mx);
  c.beginPath();c.moveTo(-3.1,-87.4);c.quadraticCurveTo(-4.5,-85.3,-4.1,-84.75);c.quadraticCurveTo(-3.8,-84.45,-3.3,-84.6);c.lineWidth=lw*.9;c.strokeStyle=P.nose;c.stroke();
  c.save();c.translate(-2.55,0);c.scale(.84,1);mouth(c,P,S,lw);c.restore();
  if(mx){blob(c,[[-6.4,-88.6],[-6.5,-92.4],[-5.1,-96.4],[-1.8,-99.2],[2.6,-99.8],[6.3,-98.2],[7.7,-94.6],[7.7,-89.6],[7.2,-85.4],[6.1,-86.2],[6.1,-90.2],[4.7,-92.5],[2.0,-93.6],[-.6,-94.5],[-3.2,-95.0],[-5.0,-93.4],[-5.8,-91]],P.hair,lw);
    hairLines(c,P,lw,[[[-4.4,-98.4],[4.6,-97.4]],[[-5.2,-96.0],[1.2,-96.4]],[[-.6,-99.8],[7.0,-94.8]]]);}
  else{// ближняя прядь (справа) и дальняя (слева), пробор смещён влево
    const near=[[-1.4,-99.9],[2.8,-99.4],[6.3,-96.8],[7.9,-91.6],[8.3,-85],[8.7,-77],[9.5,-70],[10.3,-63.6],[8.1,-63.2],[7.0,-68],[6.3,-76],[5.6,-83],[5.4,-88],[4.5,-92.8],[1.8,-96.2],[-1.2,-96.9]];
    const far=[[-1.4,-99.9],[-4.6,-98.5],[-6.6,-95.3],[-7.3,-90.4],[-7.3,-84],[-7.5,-76],[-7.0,-69.5],[-5.7,-70.2],[-5.7,-77],[-5.85,-84],[-5.8,-89.6],[-4.7,-93.6],[-2.8,-96.3],[-1.2,-96.9]];
    blob(c,far,P.hair,lw);blob(c,near,P.hair,lw);
    hairLines(c,P,lw,[[[2,-98.6],[7.6,-88]],[[4.4,-98],[8.8,-82]],[[7.6,-82],[9.6,-66]]],near);
    hairLines(c,P,lw,[[[-3.2,-98.6],[-6.8,-88]],[[-6.6,-86],[-6.6,-72]]],far);
    c.beginPath();c.moveTo(-1.4,-99.9);c.lineTo(-1.25,-96.9);c.lineWidth=lw*.8;c.strokeStyle='#0f0a0a';c.stroke();}
}
function hairLines(c,P,lw,L,clip){c.save();if(clip){smooth(c,clip);c.clip();}c.lineWidth=lw*.75;c.strokeStyle=P.hairHi;
  for(const [a,b] of L){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2+.8,(a[1]+b[1])/2-.6,b[0],b[1]);c.stroke();}c.restore();}

// ---------- профиль (смотрит влево) ----------
const FP=[[.2,-98],[4.8,-97],[7.2,-93.6],[7.6,-89],[7.0,-85],[5.2,-82.4],[3.0,-80.8],[.4,-79.9],[-3.4,-79.25],[-5.3,-79.5],[-6.1,-80.3],[-6.05,-81.2],[-6.45,-81.75],[-6.3,-82.45],[-6.6,-83.1],[-6.6,-83.9],[-7.05,-84.5],[-7.75,-85.15],[-7.2,-86.7],[-6.55,-88.5],[-6.65,-89.8],[-6.4,-91.5],[-5.6,-94.5],[-3.4,-96.9]];
function headProf(c,P,S,lw){const mx=P.kind==='mx';
  c.beginPath();c.moveTo(FP[0][0],FP[0][1]);for(let i=0;i<FP.length;i++){const p=FP[i],q=FP[(i+1)%FP.length];c.quadraticCurveTo(p[0],p[1],(p[0]+q[0])/2,(p[1]+q[1])/2);}c.closePath();fs(c,P.skin,lw);
  if(mx){c.save();c.clip();c.beginPath();c.ellipse(-3,-80.4,3.6,2.0,0,0,TAU);c.fillStyle='rgba(70,60,66,.08)';c.fill();c.restore();}
  eyeAt(c,P,S,1,-4.35,.5,lw);browAt(c,P,S,1,-4.4,.55,mx);
  c.beginPath();c.moveTo(-6.75,-84.55);c.quadraticCurveTo(-6.1,-84.3,-6.0,-84.9);c.lineWidth=lw*.8;c.strokeStyle=P.nose;c.stroke();
  // губы и линия рта в профиль
  c.beginPath();c.moveTo(-6.45,-82.45);c.quadraticCurveTo(-5.9,-82.2,-5.1,-82.45);c.lineWidth=lw*.8;c.strokeStyle='#6e2a2e';c.stroke();
  c.beginPath();c.moveTo(-6.55,-83.0);c.quadraticCurveTo(-6.2,-82.55,-5.9,-82.5);c.lineTo(-6.35,-82.45);c.closePath();c.fillStyle=P.lip;c.fill();
  if(mx){blob(c,[[-6.3,-94.6],[-5.2,-97.7],[-1.6,-100.3],[3.2,-100.5],[6.9,-97.9],[8.2,-93.4],[7.9,-88.6],[6.9,-84.8],[4.8,-84.1],[4.0,-86.4],[4.1,-89.8],[1.4,-90.4],[.6,-87.0],[-.2,-87.2],[-.4,-91.6],[-2.6,-93.6],[-5.2,-93.7]],P.hair,lw);
    hairLines(c,P,lw,[[[-4.8,-97.4],[5.6,-98]],[[-1,-99.6],[7.4,-93.6]],[[2,-93],[7.2,-88]]]);
    c.beginPath();c.ellipse(2.45,-87.3,1.3,2.0,.1,0,TAU);fs(c,P.skin,lw*.9);c.beginPath();c.ellipse(2.6,-87.2,.6,1.15,.1,0,TAU);c.lineWidth=lw*.6;c.strokeStyle=P.nose;c.stroke();}
  else{const H=[[-4.9,-97.1],[-1.6,-100.4],[3.2,-100.6],[7.6,-97.4],[9.3,-91],[9.6,-82],[9.9,-73],[10.6,-65],[10.3,-61.6],[6.0,-61.9],[3.4,-64],[2.4,-70],[1.5,-76],[.6,-81],[-.2,-86],[-.7,-90.4],[-2.6,-94.4]];
    blob(c,H,P.hair,lw);hairLines(c,P,lw,[[[-3,-98.8],[6.6,-95]],[[-.4,-99.6],[8.6,-86]],[[3,-90],[9.2,-70]],[[1.6,-84],[5.6,-64]]],H);}
}
function bodyProf(c,P,S,lw){const mx=P.kind==='mx';
  if(!mx)blob(c,[[-1,-77.6],[2.4,-79.1],[6.2,-78],[7.5,-74.8],[5.9,-72.3],[2.2,-72.9],[0,-74.2],[-2.4,-75.1],[-4.1,-74.4],[-4.2,-76],[-2.6,-77]],P.fur,lw);
  c.beginPath();c.moveTo(-2.7,-81.3);c.lineTo(1.6,-82.6);c.lineTo(2.5,-74);c.lineTo(-2.9,-74.6);c.closePath();fs(c,P.skin,lw);
  c.save();c.clip();c.beginPath();c.ellipse(-.5,-81,3.4,1.9,0,0,TAU);c.fillStyle=P.skinSh;c.fill();c.restore();
  if(mx){blob(c,[[-3.3,-76.4],[.8,-77],[4.3,-76],[6.1,-72.4],[5.9,-60],[5.5,-44],[-5.0,-44.2],[-5.8,-56],[-5.6,-66],[-4.7,-72.6]],P.suit,lw);
    path(c,[[-4.1,-74.6],[-3.4,-74.8],[-4.6,-62],[-5.15,-62.4]]);fs(c,P.tie,lw*.7);
    path(c,[[-4.6,-73.8],[-3.1,-75.6],[-2.6,-70],[-4.8,-61],[-5.6,-64]]);fs(c,P.suitSh,lw*.8);
    limb(c,[[1.2,-73],[1.0,-59.5],[-.2,-47]],[4.6,4.0],P.suit,lw);}
  else{blob(c,[[-3.1,-75.8],[.5,-76.4],[4.0,-75.4],[5.7,-72],[5.7,-60],[5.3,-44],[-4.6,-44],[-5.4,-55],[-5.2,-66],[-4.4,-72.4]],P.coat,lw);
    path(c,[[-3.0,-75.6],[-1.8,-75.8],[-2.8,-73],[-4.0,-73.2]]);fs(c,P.top,lw*.8);
    c.beginPath();c.moveTo(-4.5,-71.5);c.lineTo(-5.1,-50);c.lineWidth=lw*.6;c.strokeStyle='#a6a07a';c.stroke();
    blob(c,[[-1.6,-75.4],[.2,-76.2],[1.6,-75.2],[.6,-73.6],[-1.2,-73.6]],P.fur,lw*.8);
    limb(c,[[1.0,-73],[.9,-59.5],[-.1,-47]],[4.0,3.4],P.coat,lw);}
}

// ---------- бюст в клетке: вид front | 34 | prof ----------
function bust(c,x,chinY,s,P0,A,view,S){S=Object.assign({blink:0,mouth:0,brow:0,smile:0,tongue:0,look:0,sway:0,br:0,armL:[8,4],armR:[8,4]},S||{});const P=lvP(P0,A),lw=hlw(s);
  if(view==='front'){doll(c,x,chinY+79.1*s,s,P,S);return;}
  c.save();c.translate(x,chinY+79.1*s);
  if(view==='34'){c.save();c.translate(.7*s,0);c.scale(.82,1);doll(c,0,0,s,P,Object.assign({noHead:1,noLegs:1},S));c.restore();
    c.scale(s,s);c.lineJoin='round';c.lineCap='round';head34(c,P,S,lw);}
  else{c.scale(s,s);c.lineJoin='round';c.lineCap='round';bodyProf(c,P,S,lw);headProf(c,P,S,lw);}
  c.restore();
}
function cell(c,x,y,w,h,lab,draw,hi){
  c.save();rr(c,x,y,w,h,22);c.fillStyle=hi?'#e9dcc0':'#e7dcc6';c.fill();c.clip();draw();c.restore();
  rr(c,x,y,w,h,22);c.lineWidth=hi?5:3;c.strokeStyle=hi?'#b8572f':'#2a1c1b';c.stroke();
  const bw=Math.max(120,lab.length*17+30);rr(c,x+14,y+h-50,bw,38,19);c.fillStyle='#2a1c1b';c.fill();txt(c,lab,x+14+bw/2,y+h-31,{font:'800 22px Rub',fill:'#f3ead8'});
}
function hybSheet(c,AT){
  c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  for(let i=0;i<500;i++){c.fillStyle=`rgba(120,90,60,${.04*rnd(i)})`;c.fillRect(rnd(i+3)*1080,rnd(i+7)*1920,2,2);}
  txt(c,'Юля и Макс — g3.js как есть · сколько аниме',540,58,{font:'900 38px Rub',fill:'#2a1c1b'});
  txt(c,'без румянца и языка · 3/4 и профиль — отдельные рисунки',540,104,{font:'700 24px Rub',fill:'#6b5446'});
  const CW=330,CH=400,X=[30,375,720],S=9.2,CY=250;
  txt(c,'ЮЛЯ',60,150,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  HL_.forEach(([A,n],i)=>cell(c,X[i],170,CW,CH,n,()=>bust(c,X[i]+CW/2,170+CY,S,YU,A,'front',{smile:.3}),A===AT));
  txt(c,'МАКС',60,612,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  HL_.forEach(([A,n],i)=>cell(c,X[i],632,CW,CH,n,()=>bust(c,X[i]+CW/2,632+CY,S,MX,A,'front',{smile:.1}),A===AT));
  txt(c,`ПОВОРОТ · ${Math.round(AT*100)} %`,60,1074,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  const V=[['front','анфас',0],['34','3/4',8],['prof','профиль',12]];
  V.forEach(([v,n,dx],i)=>cell(c,X[i],1094,CW,CH,'Юля · '+n,()=>bust(c,X[i]+CW/2+dx,1094+CY,S,YU,AT,v,{smile:.3})));
  V.forEach(([v,n,dx],i)=>cell(c,X[i],1504,CW,CH,'Макс · '+n,()=>bust(c,X[i]+CW/2+dx,1504+CY,S,MX,AT,v,{smile:.1})));
}
CLIP.draw=(c,t)=>{const A=Q.get('a')?+Q.get('a'):.7;
  if(HSTY==='sheet')return hybSheet(c,A);
  c.fillStyle='#e7dcc6';c.fillRect(0,0,1080,1920);const v=Q.get('v')||'front',S=22;
  bust(c,300,760,S,YU,A,v,{smile:.3});bust(c,800,760,S,MX,A,v,{smile:.1});
};
