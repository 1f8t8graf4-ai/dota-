// Макс v4 (09.12; ТЗ Gemini через Андрея, «го»): скелет anidoodle — суставы, равновесие, шаг, стул —
// выгружен в m4/motion.json (people12/anidoodle-max/src/m4dump.ts); поверх — своя плоская взрослая шкура:
// ≈6 голов, лицо из плоских форм с одной жёсткой тенью 70/30, 4 готовые головы (анфас · 3/4 · профиль ·
// затылок) — движок только выбирает и наклоняет, пиджак одной формой, брюки до туфель, манжета, кисть-блок;
// тёмная сцена, контровой свет.
//   лист:  node render.mjs m4 sheet <папка> shots 0
//   шаг:   N=90 node render.mjs m4 - out.mp4
const STY=Q.get('style');
let MO=null;
CLIP.fonts=['800 40px Rub','600 30px Rub'];
CLIP.init=async()=>{MO=await (await fetch('m4/motion.json')).json();};

// ---------- векторы, кадры скелета, камера ----------
const v=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],va=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],vm=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
const dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nr=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return [a[0]/l,a[1]/l,a[2]/l];};
const FR=f=>({R:f.slice(0,9),p:f.slice(9,12)}),col=(R,i)=>[R[i],R[3+i],R[6+i]];
const ap=(F,l)=>[F.p[0]+F.R[0]*l[0]+F.R[1]*l[1]+F.R[2]*l[2],F.p[1]+F.R[3]*l[0]+F.R[4]*l[1]+F.R[5]*l[2],F.p[2]+F.R[6]*l[0]+F.R[7]*l[1]+F.R[8]*l[2]];
function cam(eye,tgt,f,cx,cy){const fw=nr(v(tgt,eye)),rt=nr(cr(fw,[0,1,0])),up=cr(rt,fw);return {eye,fw,rt,up,f,cx,cy};}
function prj(C,p){const d=v(p,C.eye),Z=dt(d,C.fw);return [C.cx+C.f*dt(d,C.rt)/Z,C.cy-C.f*dt(d,C.up)/Z,Z,C.f/Z];}
const P2=(C,p)=>{const q=prj(C,p);return [q[0],q[1]];};
function hull(pts){const P=pts.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const X=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);
  const lo=[],up=[];for(const p of P){while(lo.length>1&&X(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}
  for(let i=P.length-1;i>=0;i--){const p=P[i];while(up.length>1&&X(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}
  return lo.slice(0,-1).concat(up.slice(0,-1));}
function ribbon(pts,ws){const L=[],R=[],n2=a=>{const l=Math.hypot(a[0],a[1])||1;return [a[0]/l,a[1]/l];},pp=(a,b)=>n2([-(b[1]-a[1]),b[0]-a[0]]);
  for(let i=0;i<pts.length;i++){let n;if(i===0)n=pp(pts[0],pts[1]);else if(i===pts.length-1)n=pp(pts[i-1],pts[i]);
    else{const a=pp(pts[i-1],pts[i]),b=pp(pts[i],pts[i+1]);n=n2([a[0]+b[0],a[1]+b[1]]);const cs=Math.max(.55,a[0]*n[0]+a[1]*n[1]);n=[n[0]/cs,n[1]/cs];}
    L.push([pts[i][0]+n[0]*ws[i]/2,pts[i][1]+n[1]*ws[i]/2]);R.push([pts[i][0]-n[0]*ws[i]/2,pts[i][1]-n[1]*ws[i]/2]);}
  return L.concat(R.reverse());}
function ell(F,y,rx,rz,z0,n){const o=[];for(let i=0;i<(n||14);i++){const a=i/(n||14)*TAU;o.push(ap(F,[Math.cos(a)*rx,y,z0+Math.sin(a)*rz]));}return o;}

// ---------- палитра (ночь), свет ----------
const LN='#1a1315';
function rnd(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}
const M={skin:'#e7bfa4',skinSh:'#bd8c75',nose:'#9c624f',mouth:'#6a3832',hair:'#1c1617',hairHi:'#3b3133',iris:'#5b7387',
  suit:'#363c4e',suitSh:'#252a37',sleeve:'#3d4458',sleeveSh:'#2a2f3d',lapel:'#2c3142',shirt:'#e3e2de',shirtSh:'#b1b3ba',tie:'#6b1924',tieSh:'#4a0f19',
  shoe:'#141216',shoeHi:'#43434e',sock:'#0e0e11',stub:'rgba(34,34,48,.07)'};
let LX=-.88,LY=-.42;// куда сдвинут свет на экране (ключ слева сверху) — тень ложится справа снизу
let RIM='#8cc0ff';
function pth(c,pts){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);c.closePath();}
// заливка с одной жёсткой тенью: вся форма — цветом тени, освещённая часть — сдвинутая к свету копия
function cel(c,path,base,shade,k,lw,noLine){
  if(lw&&!noLine){c.save();path(c);c.lineWidth=2*lw;c.strokeStyle=LN;c.lineJoin='round';c.stroke();c.restore();}
  c.save();path(c);c.fillStyle=shade;c.fill();c.clip();c.translate(LX*k,LY*k);path(c);c.fillStyle=base;c.fill();c.restore();}

// ---------- голова: 4 готовых ракурса, в единицах (голова 24 высотой, центр 0, подбородок +12) ----------
function smoothC(c,pts){const n=pts.length,P=i=>pts[(i+n)%n];c.beginPath();c.moveTo(P(0)[0],P(0)[1]);
  for(let i=0;i<n;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}c.closePath();}
const SH=(pts)=>c=>smoothC(c,pts),PL=(pts)=>c=>pth(c,pts);
function shadeIn(c,face,poly,col){c.save();face(c);c.clip();pth(c,poly);c.fillStyle=col||M.skinSh;c.fill();c.restore();}
function line(c,pts,w,colr){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);c.lineWidth=w;c.strokeStyle=colr||LN;c.lineCap='round';c.lineJoin='round';c.stroke();}
function eyeF(c,ex,ey,w,look,blink,sx,lid,sq){lid=lid||0;sq=sq||0;// глаз: белок, радужка, толстое верхнее веко, складка
  const ic=[ex-sx*w*.48,ey+.18],oc=[ex+sx*w*.52,ey-.05];
  if(blink>.6){line(c,[ic,[ex,ey+.45],oc],.55);return;}
  const top=ey-1.58*(1-blink)*(1-.38*lid),bot=ey+1.05*(1-blink)*(1-.42*sq);
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.quadraticCurveTo(ex,bot,ic[0],ic[1]);c.closePath();c.fillStyle='#ebe5dc';c.fill();
  c.save();c.clip();const ix=ex+look*w*.16;c.beginPath();c.arc(ix,ey+.05,.8,0,TAU);c.fillStyle=M.iris;c.fill();
  c.beginPath();c.arc(ix,ey+.05,.38,0,TAU);c.fillStyle='#0d0a0b';c.fill();
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineTo(oc[0],top-1);c.lineTo(ic[0],top-1);c.closePath();c.fillStyle='rgba(90,50,45,.1)';c.translate(0,.22);c.fill();c.restore();
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineTo(oc[0]+sx*.25,oc[1]+.05);c.lineWidth=.55;c.strokeStyle=LN;c.lineCap='round';c.stroke();
  line(c,[[ex-sx*w*.35,ey-1.55],[ex+sx*w*.1,ey-1.75],[ex+sx*w*.46,ey-1.35]],.26,M.nose);}
function brow(c,pts){pth(c,pts);c.fillStyle=M.hair;c.fill();}
// брови по эмоции: inner/outer — сдвиг вниз (+) или вверх (−) у переносицы и у виска
function browE(c,pts,e,innerFirst){const bi=e.bIn||0,bo=e.bOut||0,o=innerFirst?[bi,bi,bo,bo]:[bo,bo,bi,bi];brow(c,pts.map((p,i)=>[p[0],p[1]+o[i]]));}
// рот: m — 'n' нейтрально, 'tired', 'cold', 'anger', речь 'a' (открыт), 'o', 'e'
function mouthE(c,x0,cx,x1,y,m){const L=M.mouth;
  if(m==='a'||m==='o'||m==='e'){const op=m==='a'?2.5:m==='o'?2.1:1.0,hw0=m==='o'?(cx-x0)*.5:(cx-x0)*(m==='e'?1.02:.82),hw1=m==='o'?(x1-cx)*.5:(x1-cx)*(m==='e'?1.02:.82);
    const sh=c2=>{c2.beginPath();c2.moveTo(cx-hw0,y+.05);c2.quadraticCurveTo(cx,y-.35-(m==='o'?.15:0),cx+hw1,y+.05);c2.quadraticCurveTo(cx,y+op*1.15,cx-hw0,y+.05);c2.closePath();};
    sh(c);c.fillStyle='#3a1a1b';c.fill();c.save();sh(c);c.clip();c.fillStyle='#e6dfd4';c.fillRect(cx-hw0,y-.6,hw0+hw1,.62+(m==='a'?.15:0));c.restore();sh(c);c.lineWidth=.42;c.strokeStyle=L;c.stroke();return;}
  const sp={n:[.04,-.1,0],tired:[.42,-.05,0],cold:[.08,0,-.04],anger:[.75,-.06,0]}[m||'n'];
  if(m==='cold')line(c,[[x0+.25,y+.1],[cx,y+.06],[x1-.2,y-.02]],.42,L);
  else line(c,[[x0,y+sp[0]],[cx-(cx-x0)*.45,y+sp[1]],[cx,y],[cx+(x1-cx)*.45,y+sp[1]],[x1,y+sp[0]+.05]],.45,L);
  if(m==='anger'){line(c,[[cx-(cx-x0)*.5,y+1.25],[cx+(x1-cx)*.5,y+1.2]],.5,M.skinSh);}}

function headFront(c,e,lw){
  const face=SH([[0,-11.6],[5.2,-11],[7.7,-7.6],[7.9,-3.4],[8.1,.6],[7.5,5.4],[5.6,8.8],[3.2,10.9],[0,11.9],[-3.2,10.9],[-5.6,8.8],[-7.5,5.4],[-8.1,.6],[-7.9,-3.4],[-7.7,-7.6],[-5.2,-11]]);
  for(const sx of [-1,1]){const ear=SH([[sx*7.6,-1.4],[sx*9.2,-1.6],[sx*9.5,1.4],[sx*8.8,4.4],[sx*7.6,4.4]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[sx*8.2,-.4],[sx*8.9,.4],[sx*8.5,2.6]],.3,M.nose);}
  cel(c,face,M.skin,M.skinSh,0,lw);
  shadeIn(c,face,[[2.6,-12.5],[4,-5.6],[4.3,-2],[5.8,1.6],[4.8,5],[3.4,8.6],[1.2,12.6],[13,12.6],[13,-12.5]]);
  shadeIn(c,face,[[-7.8,3.4],[-3.2,4.4],[-1.6,4.5],[1.6,4.5],[3.2,4.4],[7.8,3.4],[7.8,12.6],[-7.8,12.6]],M.stub);
  for(const sx of [-1,1])eyeF(c,sx*3.5,-.6,3.5,e.look||0,e.blink||0,sx,e.lid,e.sq);
  for(const sx of [-1,1])browE(c,[[sx*1.3,-3.6],[sx*1.4,-4.45],[sx*5.7,-4.8],[sx*5.8,-4.2]],e,true);
  if((e.bIn||0)>.4)for(const sx of [-1,1])line(c,[[sx*.55,-3.3],[sx*.8,-2.2]],.28,M.skinSh);
  line(c,[[.55,-2.6],[1.25,2.3],[.35,2.95]],.36,M.nose);
  pth(c,[[-1.4,2.9],[1.6,2.65],[1.05,3.55],[-.8,3.55]]);c.fillStyle=M.skinSh;c.fill();
  mouthE(c,-2.6,0,2.6,6.1,e.m);
  if(!'aoe'.includes(e.m||'x'))line(c,[[-1.1,7.35],[1.1,7.3]],.55,M.skinSh);
  const hair=SH([[7.3,-4.8],[6.1,-6.8],[3.2,-7.7],[.4,-8],[-2.2,-7.8],[-4.8,-7.2],[-6.8,-6],[-7.5,-4.4],[-7.7,.6],[-8.4,.5],[-8.8,-3.6],[-9,-8.2],[-7.2,-12.2],[-3,-14.3],[2.5,-14.5],[6.8,-13],[9,-9],[8.7,-3.6],[8.3,.5],[7.6,.6]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);
  c.save();hair(c);c.clip();pth(c,[[-6.4,-11.4],[-2,-13.6],[2.6,-13.9],[-1.2,-12.3],[-5.2,-10.2]]);c.fillStyle=M.hairHi;c.fill();
  line(c,[[2.4,-13.4],[6.6,-10.6]],.3,M.hairHi);c.restore();
}
function head34(c,e,lw,lb){
  const face=SH([[.5,-11.6],[-5.5,-10.6],[-7.3,-6.6],[-7.5,-1],[-6.8,4],[-4.6,7.6],[-1.4,10.2],[2.2,11.3],[4.2,10.7],[5.6,8.6],[6.5,5.6],[7.2,2],[6.8,-.8],[7.5,-3.4],[7,-7.8],[4.6,-10.8]]);
  cel(c,face,M.skin,M.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[3,-12.5],[3.6,-3.6],[5.5,2.2],[3.8,3.2],[4.2,5.5],[3.6,8.4],[2.6,12.6],[13,12.6],[13,-12.5]]);
  else shadeIn(c,face,[[-13,-12.5],[-4.6,-12.5],[-5.4,-4],[-5.8,1],[-4.4,6.4],[-1,12.6],[-13,12.6]]);
  shadeIn(c,face,[[-7.6,3.2],[-1,4.4],[2.4,4.5],[4.6,4.2],[7.6,3.2],[7.6,12.6],[-7.6,12.6]],M.stub);
  eyeF(c,-1.2,-.7,3.4,(e.look||0)+.35,e.blink||0,-1,e.lid,e.sq);eyeF(c,4.7,-.7,2.1,(e.look||0)+.35,e.blink||0,1,e.lid,e.sq);
  browE(c,[[-4.6,-4.4],[-4.4,-5.0],[.2,-4.75],[.3,-4.0]],e,false);browE(c,[[3.1,-4.0],[3.2,-4.7],[6.5,-4.6],[6.6,-4.05]],e,true);
  if((e.bIn||0)>.4)line(c,[[1.4,-3.4],[1.6,-2.3]],.28,M.skinSh);
  line(c,[[2.7,-2.2],[5.7,2.3],[4.4,3.2],[3.2,3]],.36,M.nose);
  c.beginPath();c.ellipse(4.1,2.95,.5,.25,0,0,TAU);c.fillStyle=M.nose;c.fill();
  mouthE(c,0,2.4,4.5,6.12,e.m);if(!'aoe'.includes(e.m||'x'))line(c,[[1.2,7.4],[3.4,7.3]],.55,M.skinSh);
  const ear=SH([[-5.4,-1.2],[-7.2,-1.7],[-7.8,1.4],[-7.2,4.4],[-5.8,4.2]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[-6.0,-.4],[-6.9,.6],[-6.5,2.8]],.3,M.nose);
  const hair=SH([[-5.4,-5.8],[-5.1,.2],[-6.3,.4],[-7.6,-1.8],[-8.2,-.6],[-8.9,2],[-9.7,-3.6],[-9.5,-8.6],[-7.4,-12.2],[-3,-14.2],[2.6,-14],[6.6,-12.2],[8.4,-8.4],[7.6,-5.6],[6.4,-6.9],[4.8,-7.2],[2.4,-7.9],[-.6,-7.6],[-3.4,-7.1]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);
  c.save();hair(c);c.clip();pth(c,[[-7.2,-10.8],[-2.6,-13.6],[2.4,-13.8],[-2,-12.2],[-6.2,-9.4]]);c.fillStyle=M.hairHi;c.fill();c.restore();
}
function headProf(c,e,lw,lb){
  const face=SH([[.6,-11.8],[3.6,-10.8],[5.2,-8.4],[6.0,-5.6],[6.4,-3.4],[5.8,-1.9],[6.3,-.6],[8.6,2.5],[8.2,3.3],[6.6,3.6],[6.9,4.9],[6.3,5.9],[6.6,6.8],[5.8,8],[6.1,9.6],[4.9,11.1],[2.4,11.3],[-1.4,9.3],[-3.6,6.6],[-4.4,5.6],[-6.6,5.6],[-8.6,3.4],[-9.2,-1.4],[-8.5,-7.2],[-5.4,-10.8]]);
  cel(c,face,M.skin,M.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[3.4,-12],[4.6,-7.2],[5,-4.4],[4.6,-2.2],[5,-.4],[6.6,2.4],[5.6,3.4],[5.2,6],[4.6,8],[4.8,10],[3.4,11.2],[1,11.4],[-1.6,9.2],[-2.6,9.6],[1,13],[14,13],[14,-12]]);
  else shadeIn(c,face,[[-13,-12],[-6.4,-11],[-7,-4],[-5.2,2],[-4.8,6.2],[-1,10.6],[-13,12]]);
  shadeIn(c,face,[[-3.6,5.2],[1.6,4.6],[6.2,4.2],[7.4,5],[7.4,12.6],[-3.6,12.6]],M.stub);
  // глаз в профиль — клин
  if((e.blink||0)>.6)line(c,[[3.2,-.9],[5.4,-.7]],.55);
  else{const ey=[[3.1,-.9],[4.6,-2.35],[5.55,-1.9],[5.65,-.15],[4.5,.1]],eyP=c2=>smoothC(c2,ey);eyP(c);c.fillStyle='#ebe5dc';c.fill();c.save();eyP(c);c.clip();c.beginPath();c.arc(5.0,-1.05,.82,0,TAU);c.fillStyle=M.iris;c.fill();c.beginPath();c.arc(5.2,-1.05,.4,0,TAU);c.fillStyle='#0d0a0b';c.fill();c.restore();
    line(c,[[3.1,-.95],[4.5,-2.4],[5.6,-1.95]],.55);line(c,[[3.5,-2.75],[5.2,-3.0]],.24,M.nose);}
  brow(c,[[2.6,-3.6],[6.1,-4.2],[6.2,-3.55],[2.8,-3.1]]);
  line(c,[[6.6,3.05],[7.5,2.55]],.32,M.nose);if('aoe'.includes(e.m||'x')){pth(c,[[6.5,5.8],[4.9,6.05],[6.2,6.9]]);c.fillStyle='#3a1a1b';c.fill();}else line(c,[[6.4,5.95],[4.9,e.m==='anger'?6.35:6.1]],.45,M.mouth);
  const ear=SH([[-1.2,-1.4],[-3.4,-1.8],[-4,1.4],[-3.2,4.4],[-1.6,4.2],[-.9,1.2]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[-1.8,-.6],[-3,.4],[-2.6,2.8]],.3,M.nose);
  const hair=SH([[4.6,-7.4],[2.8,-8.2],[.8,-8.1],[-1,-7],[-.8,-3],[-.2,.6],[-1.4,.9],[-2.6,-1.6],[-4.6,-.8],[-5.0,2.2],[-5.4,4.6],[-6.6,5.9],[-8.4,4.8],[-9.6,1.2],[-9.8,-1.4],[-9.6,-7.4],[-6.8,-12.4],[-2.2,-14.6],[3.2,-14],[5.6,-11.6],[5.9,-8.8]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);
  c.save();hair(c);c.clip();pth(c,[[-6.6,-11.6],[-2.2,-13.8],[3,-13.4],[-1.6,-12.2],[-5.8,-9.8]]);c.fillStyle=M.hairHi;c.fill();c.restore();
}
function headBack(c,e,lw){
  for(const sx of [-1,1]){const ear=SH([[sx*7.4,-1.4],[sx*9.2,-1.6],[sx*9.4,1.4],[sx*8.6,4.4],[sx*7.4,4.2]]);cel(c,ear,M.skin,M.skinSh,0,lw);}
  const face=SH([[0,-11.6],[5.2,-11],[7.9,-7],[8.2,0],[7,6],[3,9.6],[0,10.2],[-3,9.6],[-7,6],[-8.2,0],[-7.9,-7],[-5.2,-11]]);cel(c,face,M.skin,M.skinSh,0,lw);
  const hair=SH([[-8.6,-4],[-8.9,-9],[-6.8,-12.8],[-2.4,-14.4],[2.4,-14.4],[6.8,-12.8],[8.9,-9],[8.6,-4],[8,1.6],[6,4.6],[3,5.8],[0,6.1],[-3,5.8],[-6,4.6],[-8,1.6]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);c.save();hair(c);c.clip();pth(c,[[-6,-11.8],[-1,-14],[3,-13.6],[-2,-12],[-5.6,-9.6]]);c.fillStyle=M.hairHi;c.fill();
  pth(c,[[2.6,-14],[9.5,-9],[9.5,6],[4,6]]);c.fillStyle='#120e0f';c.fill();c.restore();
}

// ---------- кисть-блок ----------
function hand(c,w,d,side,s,lw,kind,dk){const sk=dk?'#9a7462':M.skin,ss=dk?'#7a5849':M.skinSh;// w — запястье (экран), d — куда пальцы, side — с какой стороны большой палец (±1), s — px на метр
  // v4.4: ладонь + четыре пальца (видны раздельно у кончиков) + отдельный большой палец, одной формой без швов
  const L=.17*s,W=.074*s,a=Math.atan2(d[1],d[0]);c.save();c.translate(w[0],w[1]);c.rotate(a-Math.PI/2);c.scale(side||1,1);
  const fist=kind==='fist',fx=[-.36,-.12,.12,.35],fl=fist?[.6,.64,.63,.58]:[.9,.98,.95,.84],fw=W*.27;
  const sh=c2=>{c2.beginPath();c2.moveTo(-W*.4,0);c2.lineTo(W*.42,0);c2.quadraticCurveTo(W*.56,L*.25,W*.5,L*.46);c2.lineTo(-W*.5,L*.48);c2.quadraticCurveTo(-W*.52,L*.22,-W*.4,0);c2.closePath();
    fx.forEach((x,i)=>{const cx=x*W*1.1,y0=L*.36,h=L*fl[i]-y0;c2.moveTo(cx+fw/2,y0);c2.roundRect(cx-fw/2,y0,fw,h,fw/2);});
    const tx=W*(fist?.4:.5),ty=L*(fist?.32:.34),tr=fist?.5:.42,ra=L*(fist?.15:.2),rb=W*.14;c2.moveTo(tx+Math.cos(tr+Math.PI/2)*ra,ty+Math.sin(tr+Math.PI/2)*ra);c2.ellipse(tx,ty,rb,ra,tr,0,Math.PI*2);};
  cel(c,sh,sk,ss,W*.16,lw);
  // щели между пальцами — только у кончиков, ногтей нет
  for(let i=0;i<3;i++){const x=(fx[i]+fx[i+1])/2*W*1.1;line(c,[[x,L*(fist?.5:.66)],[x,L*Math.min(fl[i],fl[i+1])-fw*.15]],lw*.75,ss);}
  if(fist)line(c,[[-W*.5,L*.5],[W*.46,L*.48]],lw*.7,ss);
  c.restore();}

// ---------- Макс целиком ----------
function maxDraw(c,pose,C,o){o=o||{};const J=pose.J,F={};for(const k in pose.F)F[k]=FR(pose.F[k]);
  const s0=prj(C,J.chest)[3],lw=Math.max(1.4,s0*.0042);
  const chest=F.chest,lum=F.lumbar,pel=F.pelvis;
  const toCam=nr(v(C.eye,J.chest)),facing=dt(col(chest.R,2),toCam);
  // какая рука / нога ближе
  const zS={L:prj(C,J.shoulderL)[2],R:prj(C,J.shoulderR)[2]},zH={L:prj(C,J.hipL)[2],R:prj(C,J.hipR)[2]};
  const nearA=Math.abs(zS.L-zS.R)<.04?null:(zS.L<zS.R?'L':'R'),farA=nearA?(nearA==='L'?'R':'L'):null;
  const legs=['L','R'].sort((a,b)=>zH[b]-zH[a]);
  // рука
  const armShape=(sd)=>{const pts=[J['shoulder'+sd],J['elbow'+sd],J['wrist'+sd]].map(p=>prj(C,p));
    const ws=[.128,.112,.098].map((w,i)=>w*pts[i][3]);return ribbon(pts.map(p=>[p[0],p[1]]),ws);};
  const drawArm=(sd,clipSh,dk)=>{const cb=dk?'#262b38':clipSh?M.sleeve:M.suit,cs=dk?'#1b1f29':clipSh?M.sleeveSh:M.suitSh;const sp=P2(C,J['shoulder'+sd]),shp=armShape(sd),k=.03*s0;
    // v4.3: ближний рукав отбрасывает тень на пиджак — рука не сливается с корпусом
    if(clipSh&&typeof torso!=='undefined'){c.save();pth(c,torso);c.clip();c.translate(.88*.022*s0,.42*.022*s0);pth(c,shp);c.fillStyle='rgba(10,12,20,.42)';c.fill();c.restore();}
    c.save();if(clipSh){c.beginPath();c.rect(-5000,-5000,10000,10000);c.arc(sp[0],sp[1],.1*s0,0,TAU,true);c.clip('evenodd');}
    cel(c,PL(shp),cb,cs,k,lw);c.restore();
    if(clipSh){c.save();c.beginPath();c.arc(sp[0],sp[1],.1*s0,0,TAU);c.clip();cel(c,PL(shp),cb,cs,k,0,true);c.restore();}
    // манжета и кисть
    const H=F['hand'+sd],dir=nr(vm(col(H.R,1),-1)),w0=J['wrist'+sd];
    const cf=ribbon([P2(C,va(w0,vm(dir,-.006))),P2(C,va(w0,vm(dir,.026)))],[.08*s0,.082*s0]);cel(c,PL(cf),dk?'#8e9098':M.shirt,dk?'#6f727b':M.shirtSh,.008*s0,lw);
    const w=P2(C,va(w0,vm(dir,.024))),tip=P2(C,va(w0,vm(dir,.12))),d2=[tip[0]-w[0],tip[1]-w[1]];
    const th=P2(C,va(va(w0,vm(dir,.04)),vm(col(H.R,2),.05))),side=((th[0]-w[0])*d2[1]-(th[1]-w[1])*d2[0])>0?-1:1;
    if(o.bill&&sd==='R')o.bill(c,H,s0,lw);hand(c,w,d2,side,s0,lw,o.fist,dk);};
  // нога: носок, туфля, брючина
  const drawLeg=(sd,dk)=>{const lb=dk?'#2f3444':M.suit,ls=dk?'#21252f':M.suitSh;const kn=J['knee'+sd],an=J['ankle'+sd],hp=J['hip'+sd];
    const bend=Math.acos(Math.max(-1,Math.min(1,dt(nr(v(kn,hp)),nr(v(an,kn))))))/DEG;
    const hem=va(an,vm(nr(v(kn,an)),bend>55?.035:.012));
    if(bend>55){const sk=ribbon([P2(C,an),P2(C,hem)].map(p=>p),[.058*s0,.06*s0]);cel(c,PL(sk),M.sock,'#060607',0,lw);}
    const Ft=F['foot'+sd],T=F['toes'+sd],ah=MO.dims.ankleH,he=MO.dims.heel,tb=MO.dims.toe-MO.dims.ball;
    // туфля из двух частей — пятка с подъёмом и носок: на перекате носок лежит на полу, ботинок гнётся в подъёме (v4.2)
    const bz=MO.dims.ball,by=-ah*.85,sa=[],sb=[];for(const x of [-.045,.045]){sa.push(ap(Ft,[x,-ah-.002,-he+.006]),ap(Ft,[x*.9,-.035,-he+.004]),ap(Ft,[x,-.022,.035]),ap(Ft,[x*.9,-.012,-.02]),ap(Ft,[x*1.02,by-.013,bz-.01]),ap(Ft,[x*.8,by+.016,bz-.03]));
      sb.push(ap(T,[x*1.02,-.013,-.02]),ap(T,[x*.7,-.012,tb-.025]),ap(T,[x*.5,.0,tb-.035]),ap(T,[x*.8,.014,-.02]));}
    const hA=hull(sa.map(p=>P2(C,p))),hB=hull(sb.map(p=>P2(C,p)));
    cel(c,cc=>{cc.beginPath();for(const H of [hA,hB]){cc.moveTo(H[0][0],H[0][1]);for(let q=1;q<H.length;q++)cc.lineTo(H[q][0],H[q][1]);cc.closePath();}},M.shoe,'#0b0a0c',.0,lw);
    const hi=[ap(T,[0,.012,.0]),ap(T,[0,.006,tb-.05])].map(p=>P2(C,p));line(c,hi,.012*s0,M.shoeHi);
    const pts=[hp,kn,hem].map(p=>P2(C,p));const ws=[.172,.134,.128].map(w=>w*s0);
    cel(c,PL(ribbon(pts,ws)),lb,ls,.03*s0,lw);
    // стрелка брюк
    const cz=[ap(F['thigh'+sd],[0,-.12,.06]),ap(F['shin'+sd],[0,-.1,.065]),ap(F['shin'+sd],[0,-MO.dims.shin+.04,.065])];
    if(facing>.2)line(c,cz.map(p=>P2(C,p)),lw*.7,M.suitSh);};
  // пиджак — одна выпуклая форма по сечениям
  const sY=MO.dims.shoulderY+.02,tor=[];
  for(const sd of ['L','R']){const k=sd==='L'?1:-1;for(const p of [[.232,sY,0],[.22,sY,.075],[.22,sY,-.075],[.2,sY+.028,.03],[.15,sY+.045,.06],[.15,sY+.045,-.06]])tor.push(ap(chest,[k*p[0],p[1],p[2]]));}
  tor.push(ap(chest,[.07,.30,.06]),ap(chest,[-.07,.30,.06]),ap(chest,[.06,.345,-.05]),ap(chest,[-.06,.345,-.05]),ap(chest,[0,.362,-.058]));
  tor.push(...ell(chest,.2,.2,.148,.0),...ell(chest,.12,.2,.142,.022),...ell(chest,.03,.19,.128,.012),...ell(lum,0,.172,.118,.012),...ell(pel,-.165,.192,.135,.015));
  const torso=hull(tor.map(p=>P2(C,p)));
  // --- порядок: дальняя рука, ноги, шея, пиджак, детали, голова, ближняя рука
  if(farA)drawArm(farA,false,!o.noDark);
  legs.forEach((sd,i)=>drawLeg(sd,i===0&&Math.abs(zH.L-zH.R)>.05&&!o.noDark));
  if(facing>-.35){const cr=hull([...ell(F.neck,-.022,.058,.054,-.004,18),...ell(F.neck,.012,.054,.05,.0,18)].map(p=>P2(C,p)));cel(c,PL(cr),M.shirtSh,'#8e9098',0,lw);}
  const nk=hull([...ell(F.neck,0,.054,.05,-.004,16),...ell(F.neck,.05,.048,.046,.0,16),...ell(F.head,.018,.051,.048,-.012,16)].map(p=>P2(C,p)));cel(c,PL(nk),M.skin,M.skinSh,.035*s0,lw);
  // тень от подбородка на шее
  c.save();pth(c,nk);c.clip();const ch=P2(C,ap(F.head,[0,-.035,.03]));c.beginPath();c.ellipse(ch[0],ch[1],.07*s0,.035*s0,0,0,TAU);c.fillStyle=M.skinSh;c.fill();c.restore();
  cel(c,PL(torso),M.suit,M.suitSh,.045*s0,lw);
  c.save();pth(c,torso);c.clip();
  if(facing>.12){const A=p=>P2(C,ap(chest,p)),B=p=>P2(C,ap(lum,p)),Pv=p=>P2(C,ap(pel,p));
    pth(c,[A([-.072,.30,.06]),A([.072,.30,.06]),A([0,.01,.136])]);c.fillStyle=M.shirt;c.fill();
    c.save();pth(c,[A([-.072,.30,.06]),A([.072,.30,.06]),A([0,.01,.136])]);c.clip();pth(c,[A([.02,.32,.07]),A([.09,.3,.06]),A([0,0,.14])]);c.fillStyle=M.shirtSh;c.fill();c.restore();
    for(const sx of [-1,1]){pth(c,[A([sx*.074,.302,.058]),A([sx*.012,.29,.08]),A([sx*.045,.24,.09])]);c.fillStyle=M.shirt;c.fill();c.lineWidth=lw*.7;c.strokeStyle=LN;c.stroke();}
    pth(c,[A([-.018,.268,.09]),A([.018,.268,.09]),A([.03,.04,.132]),A([0,.012,.137]),A([-.03,.04,.132])]);c.fillStyle=M.tie;c.fill();
    pth(c,[A([-.022,.295,.08]),A([.022,.295,.08]),A([.016,.262,.092]),A([-.016,.262,.092])]);c.fillStyle=M.tieSh;c.fill();
    for(const sx of [-1,1]){const lp=[A([sx*.072,.30,.06]),A([sx*.13,.205,.1]),A([sx*.11,.18,.112]),A([sx*.136,.166,.11]),A([sx*.02,0,.136]),A([0,.012,.137])];
      pth(c,lp);c.fillStyle=M.lapel;c.fill();c.lineWidth=lw*.8;c.strokeStyle=LN;c.stroke();
      pth(c,[Pv([sx*.06,-.035,.128]),Pv([sx*.165,-.04,.122]),Pv([sx*.163,-.065,.122]),Pv([sx*.062,-.06,.128])]);c.fillStyle=M.suitSh;c.fill();}
    line(c,[A([0,.012,.137]),B([0,.02,.13]),Pv([.01,-.165,.15])],lw*.8);
    for(const p of [[.012,.07,.128],[.012,-.03,.126]]){const q=B(p);c.beginPath();c.arc(q[0],q[1],.009*s0,0,TAU);c.fillStyle='#14161d';c.fill();}
  }else if(facing<-.12){line(c,[P2(C,ap(chest,[0,.3,-.1])),P2(C,ap(pel,[0,-.165,-.13]))],lw*.7,M.suitSh);}
  else{// профиль: край лацкана и карман
    const A=p=>P2(C,ap(chest,p)),Pv=p=>P2(C,ap(pel,p)),sx=dt(col(chest.R,0),C.fw)>0?1:-1;
    line(c,[A([sx*.05,.31,.07]),A([sx*.11,.2,.11]),A([sx*.04,.01,.135])],lw*.8);
    pth(c,[Pv([sx*.1,-.035,.128]),Pv([sx*.18,-.04,.06]),Pv([sx*.18,-.065,.06]),Pv([sx*.1,-.06,.128])]);c.fillStyle=M.suitSh;c.fill();}
  c.restore();
  // v4.4: воротник рубашки обнимает шею — между подбородком и вырезом больше нет синей перемычки пиджака
  if(facing>-.35){// передняя половина воротника — полоса поверх шеи (задняя нарисована до шеи)
    const nC=nr(v(C.eye,ap(F.neck,[0,0,0]))),NA=36,fr=[];for(let k=0;k<NA;k++){const a=k/NA*TAU,nw=[F.neck.R[0]*Math.cos(a)+F.neck.R[2]*Math.sin(a),F.neck.R[3]*Math.cos(a)+F.neck.R[5]*Math.sin(a),F.neck.R[6]*Math.cos(a)+F.neck.R[8]*Math.sin(a)];fr.push(dt(nw,nC)>-.05);}
    let st=fr.findIndex((f,k)=>f&&!fr[(k+NA-1)%NA]);if(st<0)st=0;const idx=[];for(let k=0;k<NA;k++){const j=(st+k)%NA;if(!fr[j])break;idx.push(j);}
    const rp=(y,rx,rz,a)=>P2(C,ap(F.neck,[Math.cos(a)*rx,y,Math.sin(a)*rz])),band=[...idx.map(j=>rp(-.022,.058,.054,j/NA*TAU)),...idx.slice().reverse().map(j=>rp(.012,.054,.05,j/NA*TAU))];
    if(band.length>4)cel(c,PL(band),M.shirt,M.shirtSh,.008*s0,lw);}
  // голова
  const Hd=F.head,hc=prj(C,ap(Hd,[0,.088,.012])),hs=hc[3],sd=col(Hd.R,0),up=col(Hd.R,1);
  // ракурс — по оси «ухо-ухо» (она не сбивается, когда голова кивает), наклон — по оси «шея-макушка»
  const yaw=Math.atan2(dt(sd,C.fw),dt(sd,C.rt))/DEG,rot=Math.atan2(dt(up,C.rt),dt(up,C.up)),fs=Math.max(.82,Math.min(1,Math.hypot(dt(up,C.rt),dt(up,C.up))));
  const u=.3*hs/24,mir=yaw<0?-1:1,ay=Math.abs(yaw),lb=mir>0;// свет слева: лицо смотрит вправо — свет из-за спины
  c.save();c.translate(hc[0],hc[1]);c.rotate(rot);c.scale(mir*u,u*fs);const hlw=lw/u,e=Object.assign({blink:o.blink||0,look:o.look||0},o.emo||{});
  let vw=ay<24?0:ay<64?1:ay<128?2:3;if(vw===1&&Math.abs(rot)>22*DEG)vw=2;// сильно нагнулся в 3/4 — читается профилем
  if(vw===0)headFront(c,e,hlw);else if(vw===1)head34(c,e,hlw,lb);else if(vw===2)headProf(c,e,hlw,lb);else headBack(c,e,hlw);
  c.restore();
  if(nearA)drawArm(nearA,true);else{drawArm('L',true);drawArm('R',true);}
}

// ---------- контровой свет: тонкий серп по краю силуэта ----------
const CH=mk(1080,1920),CHX=CH.getContext('2d'),RM=mk(1080,1920),RMX=RM.getContext('2d');
function figure(c,pose,C,o,rim,rw){reset(CHX);CHX.clearRect(0,0,1080,1920);((o&&o.draw)||maxDraw)(CHX,pose,C,o||{});
  reset(RMX);RMX.clearRect(0,0,1080,1920);RMX.drawImage(CH,0,0);RMX.globalCompositeOperation='source-in';RMX.fillStyle=rim;RMX.fillRect(0,0,1080,1920);
  RMX.globalCompositeOperation='destination-out';RMX.drawImage(CH,-rw*.55,rw*.2);
  // свет только сверху: голова, плечи, спина; к коленям гаснет, туфли и дальняя нога — без обводки
  const J=pose.J,yH=prj(C,J.head)[1],yP=prj(C,J.pelvis)[1],yK=(prj(C,J.kneeL)[1]+prj(C,J.kneeR)[1])/2,yA=Math.max(prj(C,J.ankleL)[1],prj(C,J.ankleR)[1]);
  const st=[[yH-200,1],[yP,.8],[yK,.14],[yA-10,0]],y0=st[0][0],y1=st[3][0];
  RMX.globalCompositeOperation='destination-in';RMX.fillStyle=lg(RMX,0,y0,0,y1,st.map(([y,a])=>[Math.max(0,Math.min(1,(y-y0)/(y1-y0))),`rgba(0,0,0,${a})`]));RMX.fillRect(0,0,1080,1920);
  RMX.globalCompositeOperation='source-over';
  c.drawImage(CH,0,0);c.save();c.globalAlpha=.5;c.drawImage(RM,0,0);c.restore();}
function camFig(cx,floorY,figPx,yawCam,eyeH){const d=9,a=(yawCam||0)*DEG,eh=eyeH||1.0,C=cam([Math.sin(a)*d,eh,Math.cos(a)*d],[0,.92,0],figPx*d/1.78,cx,960);
  const y0=prj(C,[0,0,0])[1];C.cy+=floorY-y0;return C;}

// ---------- лист ----------
function spot(c,x,y,r,colr){c.fillStyle=rg(c,x,y,0,x,y,r,[[0,colr],[1,'rgba(0,0,0,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
function floorSh(c,x,y,w){c.save();c.translate(x,y);c.scale(1,.16);c.fillStyle=rg(c,0,0,0,0,0,w,[[0,'rgba(0,0,0,.55)'],[1,'rgba(0,0,0,0)']]);c.beginPath();c.arc(0,0,w,0,TAU);c.fill();c.restore();}
function chair(c,C){const Q=p=>P2(C,p),dk='#2a2024',lt='#3c3036';
  const leg=(x,z)=>{line(c,[Q([x,.47,z]),Q([x,0,z])],.035*prj(C,[0,.4,0])[3],LN);line(c,[Q([x,.47,z]),Q([x,0,z])],.022*prj(C,[0,.4,0])[3],dk);};
  leg(-.2,-.19);leg(.18,-.19);leg(-.2,.19);leg(.18,.19);
  const back=[Q([-.25,.5,-.2]),Q([-.25,1.0,-.19]),Q([-.21,1.02,.19]),Q([-.21,.5,.2])];cel(c,PL(hull(back)),lt,dk,4,2);
  const seat=hull([[-.24,.5,-.21],[.2,.5,-.21],[.2,.5,.21],[-.24,.5,.21],[-.24,.45,-.21],[.2,.45,-.21],[.2,.45,.21],[-.24,.45,.21]].map(Q));cel(c,PL(seat),lt,dk,4,2);}
function sheet(c){
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#0d111c'],[.55,'#121726'],[1,'#0a0c13']]);c.fillRect(0,0,1080,1920);
  txt(c,'МАКС v4.3 · скелет anidoodle, своя плоская «шкура»',540,64,{font:'800 36px Rub',fill:'#e9e4dc'});
  txt(c,'≈6 голов · одна жёсткая тень · 4 готовые головы · пиджак одной формой · контровой свет',540,108,{font:'600 22px Rub',fill:'#8f96a8'});
  const row=[['front',0,'АНФАС',190],['q34',0,'3/4',540],['side',0,'ПРОФИЛЬ',890]];
  for(const [k,yc,lab,x] of row){spot(c,x,540,320,'rgba(120,150,210,.16)');floorSh(c,x,880,150);
    const C=camFig(x,880,680,yc);figure(c,MO.poses[k],C,{},RIM,4);txt(c,lab,x,918,{font:'800 24px Rub',fill:'#aab2c6'});}
  // сидит
  spot(c,300,1320,300,'rgba(235,170,110,.14)');floorSh(c,300,1560,160);
  {const C=camFig(300,1560,640,0);chair(c,C);RIM='#ffbe86';figure(c,MO.poses.sit,C,{},RIM,4);RIM='#8cc0ff';}
  txt(c,'СИДИТ (тёплый контровой — бар)',300,1598,{font:'800 22px Rub',fill:'#aab2c6'});
  // стоит, вес на одной ноге
  spot(c,790,1300,290,'rgba(120,150,210,.14)');floorSh(c,790,1560,140);
  {const C=camFig(790,1560,600,0);figure(c,MO.poses.contra,C,{},RIM,4);}
  txt(c,'ВЕС НА ОДНОЙ НОГЕ',790,1598,{font:'800 22px Rub',fill:'#aab2c6'});
  // головы крупно
  const hv=[[0,'анфас'],[1,'3/4'],[2,'профиль'],[3,'затылок']];
  hv.forEach(([i,n])=>{const x=150+i*260,y=1752;c.save();rr(c,x-115,y-105,230,200,18);c.fillStyle='#161b29';c.fill();c.clip();
    c.translate(x,y+4);c.scale(6.4,6.4);const e={};[headFront,(cc,e2,l)=>head34(cc,e2,l,true),(cc,e2,l)=>headProf(cc,e2,l,true),headBack][i](c,e,.32);c.restore();
    txt(c,n,x,y+118,{font:'600 20px Rub',fill:'#8f96a8'});});
}

// ---------- шаг 3 с: ночная улица, камера едет за ним ----------
function street(c,C){
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#0b0f1a'],[.5,'#111727'],[.62,'#0c0f18'],[1,'#07080d']]);c.fillRect(0,0,1080,1920);
  const Q=p=>prj(C,p);
  // дома вдали: этажи, витрины первого этажа, неон
  const x0=C.eye[0],ZB=-12;
  for(let k=Math.floor((x0-16)/4.4);k<=Math.floor((x0+16)/4.4);k++){const bx=k*4.4,a=Q([bx,0,ZB]),b=Q([bx+4.3,11,ZB]);
    c.fillStyle=k%2?'#151a29':'#11151f';c.fillRect(a[0],b[1],b[0]-a[0],a[1]-b[1]);
    const sv=Q([bx+.3,.4,ZB]),sv2=Q([bx+4.0,2.3,ZB]);c.fillStyle=k%3===1?'#3a2a22':'#2a2a3a';c.fillRect(sv[0],sv2[1],sv2[0]-sv[0],sv[1]-sv2[1]);
    c.fillStyle=lg(c,0,sv2[1],0,sv[1],[[0,k%3===1?'rgba(255,190,120,.55)':'rgba(150,180,230,.35)'],[1,'rgba(0,0,0,0)']]);c.fillRect(sv[0],sv2[1],sv2[0]-sv[0],sv[1]-sv2[1]);
    for(let r=0;r<4;r++)for(let w=0;w<4;w++){const lit=rnd(k*13+r*5+w)>.55,p0=Q([bx+.45+w*1.0,3.4+r*1.8,ZB]),p1=Q([bx+.95+w*1.0,4.4+r*1.8,ZB]);
      c.fillStyle=lit?(rnd(k+r+w*7)>.5?'#d9a85c':'#8fb0d8'):'#1a2030';c.globalAlpha=lit?.7:1;c.fillRect(p0[0],p1[1],p1[0]-p0[0],p0[1]-p1[1]);c.globalAlpha=1;}
    if(k%4===2){const nm=Q([bx+2.15,2.9,ZB]);spot(c,nm[0],nm[1],nm[3]*2.6,'rgba(236,72,140,.30)');txt(c,'VELVET',nm[0],nm[1],{font:`800 ${Math.round(nm[3]*.62)}px Rub`,fill:'#ff7fc0',ls:4,shadow:'rgba(255,80,170,.95)',sb:18});}}
  // туман
  const hz=Q([x0,0,-9])[1];c.fillStyle=lg(c,0,hz-300,0,hz+60,[[0,'rgba(60,80,130,0)'],[1,'rgba(60,80,130,.32)']]);c.fillRect(0,hz-300,1080,360);
  // мокрый асфальт
  const fy=Q([x0,0,0])[1];c.fillStyle=lg(c,0,hz,0,1920,[[0,'#10131d'],[1,'#07080c']]);c.fillRect(0,hz,1080,1920-hz);
  c.strokeStyle='rgba(120,140,190,.12)';c.lineWidth=2;for(let k=Math.floor(x0-8);k<x0+8;k++){const a=Q([k,0,-9]),b=Q([k,0,4]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
  for(const z of [-6,-3,-1,1,3]){const a=Q([x0-20,0,z]),b=Q([x0+20,0,z]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
  // фонари
  for(let k=Math.floor((x0-12)/5.5);k<=Math.floor((x0+12)/5.5);k++){const lx=k*5.5+1.2,z=-5,a=Q([lx,0,z]),b=Q([lx,3.3,z]),s=a[3];
    spot(c,b[0],b[1]+.1*s,1.6*s,'rgba(255,205,140,.28)');c.fillStyle='#07080c';c.fillRect(a[0]-.05*s,b[1],.1*s,a[1]-b[1]);
    c.fillStyle='#ffd99c';c.fillRect(b[0]-.18*s,b[1]-.08*s,.36*s,.1*s);
    // отражение в луже
    c.fillStyle=lg(c,0,a[1],0,a[1]+1.4*s,[[0,'rgba(255,205,140,.16)'],[1,'rgba(255,205,140,0)']]);c.fillRect(a[0]-.06*s,a[1],.12*s,1.4*s);}
  return fy;
}
const BG=mk(1080,1920),BGX=BG.getContext('2d');
function walkFrame(c,i){
  const pose=MO.walk[Math.min(MO.walk.length-1,i)],x=pose.J.pelvis[0];
  const C=cam([x,1.0,8.2],[x,.9,0],1050*8.2/1.78,540,1000);
  reset(BGX);const fy=street(BGX,C);c.save();c.filter='blur(4px)';c.drawImage(BG,0,0);c.restore();
  // отражение Макса в мокром асфальте
  reset(CHX);CHX.clearRect(0,0,1080,1920);
  const t=i/30,bl=(t>1.25&&t<1.38)?1:0;
  figure(c,pose,C,{blink:bl},RIM,4);
  c.save();c.translate(0,2*fy);c.scale(1,-1);c.globalAlpha=.16;c.drawImage(CH,0,0);c.restore();
  c.fillStyle=lg(c,0,fy,0,fy+500,[[0,'rgba(7,8,12,0)'],[1,'rgba(7,8,12,.9)']]);c.fillRect(0,fy,1080,500);
  // тень под ногами
  floorSh(c,prj(C,[x,0,0])[0],fy+6,210);
  // поверх ещё раз Макс (тень легла на отражение)
  c.drawImage(CH,0,0);c.save();c.globalAlpha=.72;c.drawImage(RM,0,0);c.restore();
  c.fillStyle=rg(c,540,960,500,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.55)']]);c.fillRect(0,0,1080,1920);
}
// ---------- Юля v4: тот же скелет (рост 1,65), своя шкура — оливковая парка с мехом, тёмный верх, джинсы, кеды ----------
const Y={skin:'#ecc7b0',skinSh:'#c39581',nose:'#a26a5c',lip:'#a9655f',lipLn:'#6e3a36',hair:'#1b1517',hairSh:'#0f0b0c',hairHi:'#3a2f31',iris:'#4b3a30',
  parka:'#5b6240',parkaSh:'#41472d',parkaDk:'#2f3322',fur:'#8b7860',furSh:'#64553f',top:'#1c1b21',jean:'#3e5675',jeanSh:'#2b3d55',seam:'#7f91aa',shoe:'#2a2b31',sole:'#d9d5cc'};
function withSkin(fn){const k=['skin','skinSh','nose','iris'],sv=k.map(x=>M[x]);M.skin=Y.skin;M.skinSh=Y.skinSh;M.nose=Y.nose;M.iris=Y.iris;try{fn();}finally{k.forEach((x,i)=>M[x]=sv[i]);}}
// брови Юли тоньше, дугой; точки: [x,y,ближе к переносице?]
function browY(c,pts,e){const bi=e.bIn||0,bo=e.bOut||0;pth(c,pts.map(p=>[p[0],p[1]+(p[2]?bi:bo)]));c.fillStyle=Y.hair;c.fill();}
function lipsY(c,x0,cx,x1,y,m){
  if(m==='a'||m==='o'||m==='e'){const op=m==='a'?2.3:m==='o'?2.0:1.0,a=m==='o'?.55:m==='e'?1:.8,h0=(cx-x0)*a,h1=(x1-cx)*a;
    const sh=c2=>{c2.beginPath();c2.moveTo(cx-h0,y);c2.quadraticCurveTo(cx,y-.4,cx+h1,y);c2.quadraticCurveTo(cx,y+op*1.15,cx-h0,y);c2.closePath();};
    c.beginPath();c.moveTo(cx-h0-.3,y);c.quadraticCurveTo(cx,y-.95,cx+h1+.3,y);c.quadraticCurveTo(cx,y+op*1.15+.75,cx-h0-.3,y);c.closePath();c.fillStyle=Y.lip;c.fill();
    sh(c);c.fillStyle='#3a1a1b';c.fill();c.save();sh(c);c.clip();c.fillStyle='#e6dfd4';c.fillRect(cx-h0,y-.6,h0+h1,.6);c.restore();return;}
  const up=m==='smirk'?-.55:0,dn=m==='cold'?.05:.15;
  c.beginPath();c.moveTo(x0,y+dn);c.quadraticCurveTo(cx,y+1.35,x1,y+dn+up);c.quadraticCurveTo(cx,y+.2,x0,y+dn);c.closePath();c.fillStyle=Y.lip;c.fill();
  c.beginPath();c.moveTo(x0+.2,y);c.quadraticCurveTo(cx-(cx-x0)*.5,y-.62,cx,y-.3);c.quadraticCurveTo(cx+(x1-cx)*.5,y-.62,x1-.2,y+up*.6);c.lineTo(x1-.2,y+.12+up*.6);c.quadraticCurveTo(cx,y+.12,x0+.2,y+.12);c.closePath();c.fillStyle='#93524d';c.fill();
  line(c,[[x0,y+dn],[cx-(cx-x0)*.4,y+.1],[cx,y+.16],[cx+(x1-cx)*.4,y+.1+up*.5],[x1,y+dn+up]],.4,Y.lipLn);
  if(m==='smirk')line(c,[[x1+.1,y+up-.1],[x1+.55,y+up-.45]],.3,Y.skinSh);}
function hairFill(c,path,lw){cel(c,path,Y.hair,Y.hairSh,0,lw);}
function yHeadFront(c,e,lw,part){
  if(part==='back'){hairFill(c,SH([[-9.2,-6],[-10.1,4],[-10.6,13],[-11,20],[-9,22],[-4,21.2],[4,21.2],[9,22],[11,20],[10.6,13],[10.1,4],[9.2,-6]]),lw);return;}
  const face=SH([[0,-11.6],[4.8,-11],[7.1,-7.6],[7.3,-3.4],[7.4,.6],[6.6,5.2],[4.6,8.6],[2.4,10.6],[0,11.4],[-2.4,10.6],[-4.6,8.6],[-6.6,5.2],[-7.4,.6],[-7.3,-3.4],[-7.1,-7.6],[-4.8,-11]]);
  cel(c,face,Y.skin,Y.skinSh,0,lw);
  shadeIn(c,face,[[2.8,-12.5],[3.8,-5.6],[4.1,-2],[5.4,1.6],[4.4,5],[3.0,8.6],[1.0,12.6],[13,12.6],[13,-12.5]],Y.skinSh);
  for(const sx of [-1,1]){eyeF(c,sx*3.3,-.4,3.3,e.look||0,e.blink||0,sx,e.lid,e.sq);line(c,[[sx*(3.3+1.55),-.55],[sx*(3.3+2.15),-1.05]],.42);}
  for(const sx of [-1,1])browY(c,[[sx*1.4,-3.0,1],[sx*1.6,-3.7,1],[sx*4,-4.35,0],[sx*5.7,-3.8,0],[sx*5.5,-3.5,0],[sx*3.9,-3.95,0],[sx*1.6,-3.3,1]],e);
  line(c,[[.45,-2.2],[.95,1.9],[.25,2.45]],.3,Y.nose);pth(c,[[-1.0,2.5],[1.2,2.35],[.8,3.0],[-.6,3.0]]);c.fillStyle=Y.skinSh;c.fill();
  lipsY(c,-2.3,0,2.3,5.85,e.m);
  hairFill(c,SH([[-.5,-10.6],[-3.2,-10],[-5.6,-8.2],[-6.8,-5],[-7.0,-1],[-7.1,4],[-7.5,9.6],[-8.2,13.6],[-9.7,13],[-9.5,6],[-9.1,0],[-8.7,-6],[-7.7,-10.4],[-4.8,-13.6],[0,-14.6],[4.8,-13.6],[7.7,-10.4],[8.7,-6],[9.1,0],[9.5,6],[9.7,13],[8.2,13.6],[7.5,9.6],[7.1,4],[7.0,-1],[6.8,-5],[5.6,-8.2],[3.2,-10],[.7,-10.6],[.1,-11.6]]),lw);
  c.save();pth(c,[[-6.2,-11.8],[-2,-13.8],[2.2,-13.8],[-1.6,-12.6],[-5.4,-10.4]]);c.fillStyle=Y.hairHi;c.fill();c.restore();
  line(c,[[-8.2,-2],[-8.5,6],[-8.9,11.5]],.28,Y.hairHi);line(c,[[8.3,-3],[8.6,5],[8.9,11]],.28,'#0a0708');}
function yHead34(c,e,lw,lb,part){
  if(part==='back'){hairFill(c,SH([[-8.6,-6],[-9.8,4],[-10.4,13],[-10.6,20],[-8,22],[-2,21],[4,20.4],[7,18],[6.6,10],[7.6,2],[7.6,-6]]),lw);return;}
  const face=SH([[.5,-11.6],[-5.1,-10.6],[-6.8,-6.6],[-7.1,-1],[-6.5,4.2],[-4.6,7.8],[-1.4,10.3],[2.2,11.3],[4.2,10.5],[5.6,8.3],[6.3,5.2],[6.8,1.8],[6.3,-.6],[7.0,-3.4],[6.5,-7.8],[4.3,-10.8]]);
  cel(c,face,Y.skin,Y.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[2.8,-12.5],[3.4,-3.6],[5.1,2.2],[3.6,3.2],[4.0,5.5],[3.4,8.4],[2.4,12.6],[13,12.6],[13,-12.5]],Y.skinSh);
  else shadeIn(c,face,[[-13,-12.5],[-4.3,-12.5],[-5.1,-4],[-5.5,1],[-4.2,6.4],[-1,12.6],[-13,12.6]],Y.skinSh);
  eyeF(c,-1.1,-.4,3.2,(e.look||0)+.35,e.blink||0,-1,e.lid,e.sq);eyeF(c,4.4,-.4,2.0,(e.look||0)+.35,e.blink||0,1,e.lid,e.sq);line(c,[[-2.75,-.5],[-3.35,-.95]],.4);
  browY(c,[[-4.3,-3.6,0],[-4.0,-4.3,0],[-1.6,-4.5,0],[.3,-3.85,1],[.2,-3.5,1],[-1.6,-4.0,0],[-3.9,-3.8,0]],e);browY(c,[[3.0,-3.4,1],[3.2,-4.05,1],[5.1,-4.25,0],[6.1,-3.65,0],[5.9,-3.4,0],[4.9,-3.85,0],[3.2,-3.7,1]],e);
  line(c,[[2.6,-2],[5.0,1.9],[4.1,2.6],[3.1,2.5]],.3,Y.nose);
  lipsY(c,.4,2.3,4.3,5.85,e.m);
  hairFill(c,SH([[-6.2,-4],[-6.1,2],[-6.6,8],[-7.4,13.6],[-9.2,13],[-9.6,4],[-9.4,-8.6],[-7.2,-12.4],[-2.8,-14.6],[2.6,-14.2],[6.4,-12.4],[7.9,-9],[7.4,-6.4],[5.4,-8.6],[2.4,-9.6],[-.8,-9.6],[-3.6,-8.4],[-5.6,-6.6]]),lw);
  c.save();pth(c,[[-7,-10.8],[-2.6,-13.8],[2.4,-13.8],[-2,-12.3],[-6,-9.4]]);c.fillStyle=Y.hairHi;c.fill();c.restore();
  line(c,[[-7.9,-3],[-8.2,5],[-8.6,11.6]],.28,Y.hairHi);}
function yHeadProf(c,e,lw,lb,part){
  if(part==='back')return;
  const face=PL([[.6,-11.6],[4.2,-10.2],[5.4,-7.2],[5.9,-4.4],[6.1,-3.4],[5.6,-2.0],[6.0,-.6],[7.8,2.2],[7.4,2.8],[6.2,3.1],[6.7,4.3],[6.3,5.2],[6.8,6.0],[5.9,7.3],[6.0,9.1],[4.9,10.7],[2.4,11.0],[-1.4,9.2],[-3.4,6.6],[-4.2,5.4],[-6.4,5.4],[-8.6,3.4],[-9.2,-1.4],[-8.4,-7.2],[-5.2,-10.8]]);
  cel(c,face,Y.skin,Y.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[3.2,-12],[4.4,-7.2],[4.8,-4.4],[4.4,-2.2],[4.8,-.4],[6.3,2.4],[5.4,3.4],[5.0,6],[4.4,8],[4.6,10],[3.2,11],[1,11.2],[-1.6,9.2],[-2.6,9.6],[1,13],[14,13],[14,-12]],Y.skinSh);
  else shadeIn(c,face,[[-13,-12],[-6.2,-11],[-6.8,-4],[-5.0,2],[-4.6,6.2],[-1,10.6],[-13,12]],Y.skinSh);
  if((e.blink||0)>.6)line(c,[[3.3,-.6],[5.0,-.5]],.5);
  else{const t=-1.75*(1-.38*(e.lid||0)),b=-.25+.0*(e.sq||0);pth(c,[[3.4,-.8],[5.1,t],[5.2,b]]);c.fillStyle='#ebe5dc';c.fill();c.save();pth(c,[[3.4,-.8],[5.1,t],[5.2,b]]);c.clip();c.beginPath();c.arc(4.75,-.8,.6,0,TAU);c.fillStyle=Y.iris;c.fill();c.beginPath();c.arc(4.9,-.8,.3,0,TAU);c.fillStyle='#0d0a0b';c.fill();c.restore();
    line(c,[[3.2,-.9],[5.25,t-.15],[5.75,t-.55]],.5);}
  pth(c,[[2.4,-3.05+(e.bOut||0)],[5.8,-3.75+(e.bIn||0)],[5.9,-3.3+(e.bIn||0)],[2.6,-2.7+(e.bOut||0)]]);c.fillStyle=Y.hair;c.fill();
  line(c,[[6.5,2.85],[7.3,2.45]],.3,Y.nose);
  if('aoe'.includes(e.m||'x')){pth(c,[[6.6,5.2],[5.0,5.5],[6.3,6.6]]);c.fillStyle='#3a1a1b';c.fill();}
  else{pth(c,[[6.3,5.15],[6.9,5.5],[6.5,6.1],[5.3,5.75]]);c.fillStyle=Y.lip;c.fill();line(c,[[6.6,5.55],[5.1,e.m==='smirk'?5.25:5.65]],.4,Y.lipLn);}
  hairFill(c,SH([[4.4,-8.8],[2.6,-9.8],[.4,-9.4],[-1.4,-7.6],[-1.6,-3],[-2.0,1],[-2.6,4.6],[-3.6,8.6],[-5.0,13],[-6.6,19],[-8.4,23.2],[-11.2,22.4],[-11.8,14],[-11.2,4],[-10.6,-3],[-9.8,-8.6],[-6.8,-12.8],[-2,-14.6],[3,-14.2],[5.8,-11.8],[5.9,-9.6]]),lw);
  c.save();pth(c,[[-6.4,-11.6],[-2,-13.8],[3,-13.4],[-1.6,-12.2],[-5.6,-9.8]]);c.fillStyle=Y.hairHi;c.fill();c.restore();
  line(c,[[-4.2,-2],[-5.6,8],[-7.6,18]],.28,Y.hairHi);line(c,[[-8.6,-4],[-9.4,8],[-10,18]],.28,'#0a0708');}
function yHeadBack(c,e,lw,part){
  if(part==='back')return;
  const face=SH([[0,-11.6],[4.8,-11],[7.3,-7],[7.6,0],[6.4,6],[2.8,9.4],[0,10],[-2.8,9.4],[-6.4,6],[-7.6,0],[-7.3,-7],[-4.8,-11]]);cel(c,face,Y.skin,Y.skinSh,0,lw);
  const hair=SH([[-8.8,-6],[-9.2,-10],[-6.8,-13.4],[-2.4,-14.8],[2.4,-14.8],[6.8,-13.4],[9.2,-10],[8.8,-6],[9.2,2],[9.4,9],[8.8,15],[7.6,19.6],[5.4,20.6],[3.2,19.8],[1,21],[-1.4,20.2],[-3.6,21],[-5.8,20],[-7.8,19.2],[-8.9,14.6],[-9.4,9],[-9.2,2]]);
  hairFill(c,hair,lw);c.save();hair(c);c.clip();pth(c,[[-5.6,-12],[-1,-14.2],[3,-13.8],[-2,-12.4],[-5.2,-9.8]]);c.fillStyle=Y.hairHi;c.fill();
  pth(c,[[3,-14],[11,-9],[11,24],[4,24]]);c.fillStyle=Y.hairSh;c.fill();c.restore();
  for(const x of [-6,-2.5,1.5,5.5])line(c,[[x*.8,-4],[x,8],[x*.95,18]],.28,x<2?Y.hairHi:'#0a0708');}
function yuDraw(c,pose,C,o){withSkin(()=>yuDraw0(c,pose,C,o));}
function yuDraw0(c,pose,C,o){const J=pose.J,F={};for(const k in pose.F)F[k]=FR(pose.F[k]);
  const s0=prj(C,J.chest)[3],lw=Math.max(1.3,s0*.0040),chest=F.chest,lum=F.lumbar,pel=F.pelvis;
  const toCam=nr(v(C.eye,J.chest)),facing=dt(col(chest.R,2),toCam);
  const zS={L:prj(C,J.shoulderL)[2],R:prj(C,J.shoulderR)[2]},zH={L:prj(C,J.hipL)[2],R:prj(C,J.hipR)[2]};
  const nearA=Math.abs(zS.L-zS.R)<.04?null:(zS.L<zS.R?'L':'R'),farA=nearA?(nearA==='L'?'R':'L'):null,legs=['L','R'].sort((a,b)=>zH[b]-zH[a]);
  // голова: ракурс по оси «ухо-ухо»
  const Hd=F.head,hc=prj(C,ap(Hd,[0,.082,.011])),hs=hc[3],sd=col(Hd.R,0),up=col(Hd.R,1);
  const yaw=Math.atan2(dt(sd,C.fw),dt(sd,C.rt))/DEG,rot=Math.atan2(dt(up,C.rt),dt(up,C.up)),u=.28*hs/24,mir=yaw<0?-1:1,ay=Math.abs(yaw),lb=mir>0;
  let vw=ay<24?0:ay<64?1:ay<128?2:3;if(vw===1&&Math.abs(rot)>22*DEG)vw=2;
  const hlw=lw/u,e=Object.assign({blink:o.blink||0,look:o.look||0},o.emo||{});
  const head=(part)=>{c.save();c.translate(hc[0],hc[1]);c.rotate(rot);c.scale(mir*u,u);
    if(vw===0)yHeadFront(c,e,hlw,part);else if(vw===1)yHead34(c,e,hlw,lb,part);else if(vw===2)yHeadProf(c,e,hlw,lb,part);else yHeadBack(c,e,hlw,part);c.restore();};
  // рукав парки, манжета, кисть
  const drawArm=(sd,clipSh,dk)=>{const pts=[J['shoulder'+sd],J['elbow'+sd],J['wrist'+sd]].map(p=>prj(C,p)),ws=[.15,.135,.122].map((w,i)=>w*pts[i][3]);
    const shp=ribbon(pts.map(p=>[p[0],p[1]]),ws),sp=P2(C,J['shoulder'+sd]),cb=dk?'#454b30':Y.parka,cs=dk?'#33381f':Y.parkaSh,k=.03*s0;
    c.save();if(clipSh){c.beginPath();c.rect(-5000,-5000,10000,10000);c.arc(sp[0],sp[1],.1*s0,0,TAU,true);c.clip('evenodd');}cel(c,PL(shp),cb,cs,k,lw);c.restore();
    if(clipSh){c.save();c.beginPath();c.arc(sp[0],sp[1],.1*s0,0,TAU);c.clip();cel(c,PL(shp),cb,cs,k,0,true);c.restore();}
    const H=F['hand'+sd],dir=nr(vm(col(H.R,1),-1)),w0=J['wrist'+sd];
    const cf=ribbon([P2(C,va(w0,vm(dir,-.03))),P2(C,va(w0,vm(dir,.005)))],[.1*s0,.096*s0]);cel(c,PL(cf),dk?'#26291b':Y.parkaDk,'#1d2014',.006*s0,lw);
    const w=P2(C,va(w0,vm(dir,.0))),tip=P2(C,va(w0,vm(dir,.09))),d2=[tip[0]-w[0],tip[1]-w[1]];
    const th=P2(C,va(va(w0,vm(dir,.04)),vm(col(H.R,2),.05))),side=((th[0]-w[0])*d2[1]-(th[1]-w[1])*d2[0])>0?-1:1;
    hand(c,w,d2,side,s0*.86,lw,null,dk);};
  // нога: джинсы и кеды
  const drawLeg=(sd,dk)=>{const kn=J['knee'+sd],an=J['ankle'+sd],hp=J['hip'+sd],Ft=F['foot'+sd],T=F['toes'+sd],ah=pose.ah||.079,he=.053,tb=.054;
    const up=[],lo=[];for(const x of [-.043,.043]){up.push(ap(Ft,[x,-ah+.012,-he-.014]),ap(Ft,[x*.85,-.008,-he-.006]),ap(Ft,[x*.8,.01,.03]),ap(T,[x*.9,.024,-.01]),ap(T,[x,-.004,tb+.012]),ap(T,[x*.7,.018,tb]));
      lo.push(ap(Ft,[x*1.04,-ah-.004,-he-.018]),ap(Ft,[x*1.04,-ah+.016,-he-.018]),ap(T,[x*1.04,-.022,tb+.018]),ap(T,[x*1.04,-.002,tb+.02]),ap(T,[x*1.02,-.024,-.02]));}
    cel(c,PL(hull(lo.map(p=>P2(C,p)))),Y.sole,'#aaa59b',0,lw);cel(c,PL(hull(up.map(p=>P2(C,p)))),dk?'#202126':Y.shoe,'#161619',0,lw);
    line(c,[ap(T,[0,.022,.0]),ap(T,[0,.016,tb-.02])].map(p=>P2(C,p)),.008*s0,'#4a4c55');
    const hem=va(an,vm(nr(v(kn,an)),.03)),pts=[hp,kn,hem].map(p=>P2(C,p)),ws=[.16,.118,.108].map(w=>w*s0);
    cel(c,PL(ribbon(pts,ws)),dk?'#33486a':Y.jean,dk?'#243450':Y.jeanSh,.028*s0,lw);
    if(facing>-.2){const q=[ap(F['thigh'+sd],[0,-.12,.07]),ap(F['shin'+sd],[0,-.1,.055]),ap(F['shin'+sd],[0,-.36,.05])];line(c,q.map(p=>P2(C,p)),lw*.55,Y.seam);}};
  // парка — одна форма до середины бедра
  const tor=[];
  for(const sd of ['L','R']){const k=sd==='L'?1:-1;for(const p of [[.205,.27,0],[.195,.27,.07],[.195,.27,-.075],[.17,.3,.03],[.12,.32,.05],[.12,.32,-.06]])tor.push(ap(chest,[k*p[0],p[1],p[2]]));}
  for(const k of [-1,1])tor.push(ap(chest,[k*.082,.355,.035]),ap(chest,[k*.09,.365,-.03]));tor.push(ap(chest,[0,.375,-.075]));
  tor.push(...ell(chest,.18,.2,.15,.0),...ell(chest,.06,.205,.15,.01),...ell(lum,0,.19,.14,.01),...ell(pel,-.12,.212,.15,.012),...ell(pel,-.33,.232,.168,.014));
  const torso=hull(tor.map(p=>P2(C,p)));
  // мех капюшона: полоса вокруг шеи сзади
  const furPath=()=>{const out=[],inn=[];for(let i=0;i<=30;i++){const a=(-215+i*250/30)*DEG,bk=Math.max(0,-Math.sin(a)),ro=.16+.035*bk+(i%2?.011:-.002),ri=.095;
      out.push(P2(C,ap(chest,[Math.cos(a)*ro,.3+.03*bk+(i%2?.008:0),-.02+Math.sin(a)*ro*.95])));inn.unshift(P2(C,ap(chest,[Math.cos(a)*ri,.395+.025*bk,-.01+Math.sin(a)*ri*.9])));}
    return out.concat(inn);};
  const hood=hull([[.12,.34,-.1],[-.12,.34,-.1],[.145,.24,-.17],[-.145,.24,-.17],[.1,.12,-.185],[-.1,.12,-.185],[0,.08,-.19]].map(p=>P2(C,ap(chest,p))));
  const nk=hull([...ell(F.neck,0,.052,.048,-.004,16),...ell(F.neck,.05,.046,.044,0,16),...ell(F.head,.016,.044,.042,-.01,16)].map(p=>P2(C,p)));
  const hairBehind=vw<=1;
  if(hairBehind)head('back');
  if(farA)drawArm(farA,false,!o.noDark);
  legs.forEach((sd,i)=>drawLeg(sd,i===0&&Math.abs(zH.L-zH.R)>.05&&!o.noDark));
  const fur=furPath(),furCel=()=>{cel(c,SH(fur),Y.fur,Y.furSh,.018*s0,lw);c.save();smoothC(c,fur);c.clip();for(let i=0;i<fur.length/2;i+=2){const p=fur[i];line(c,[[p[0],p[1]],[p[0]+.006*s0,p[1]+.022*s0]],lw*.7,'#a8957a');}c.restore();};
  const neckDraw=()=>{cel(c,PL(nk),Y.skin,Y.skinSh,.03*s0,lw);c.save();pth(c,nk);c.clip();const ch=P2(C,ap(F.head,[0,-.03,.028]));c.beginPath();c.ellipse(ch[0],ch[1],.065*s0,.032*s0,0,0,TAU);c.fillStyle=Y.skinSh;c.fill();c.restore();};
  neckDraw();
  cel(c,PL(torso),Y.parka,Y.parkaSh,.045*s0,lw);
  c.save();pth(c,torso);c.clip();
  const A=p=>P2(C,ap(chest,p)),B=p=>P2(C,ap(lum,p)),Pv=p=>P2(C,ap(pel,p));
  if(facing>.12){// открытая парка: тёмный верх, края молнии, карманы
    const strip=[A([-.065,.3,.1]),A([.065,.3,.1]),A([.07,.15,.15]),B([.07,0,.145]),Pv([.075,-.33,.18]),Pv([-.075,-.33,.18]),B([-.07,0,.145]),A([-.07,.15,.15])];
    pth(c,strip);c.fillStyle=Y.top;c.fill();
    for(const sx of [-1,1]){line(c,[A([sx*.07,.3,.1]),A([sx*.075,.15,.15]),B([sx*.075,0,.145]),Pv([sx*.08,-.33,.18])],lw*.9);
      pth(c,[Pv([sx*.1,-.06,.17]),Pv([sx*.2,-.06,.15]),Pv([sx*.2,-.1,.15]),Pv([sx*.1,-.1,.17])]);c.fillStyle=Y.parkaSh;c.fill();c.lineWidth=lw*.6;c.strokeStyle=LN;c.stroke();}
    line(c,[Pv([-.2,-.29,.17]),Pv([-.09,-.3,.18])],lw*.6,Y.parkaDk);line(c,[Pv([.09,-.3,.18]),Pv([.2,-.29,.17])],lw*.6,Y.parkaDk);
  }else if(facing<-.12){line(c,[A([0,.26,-.16]),Pv([0,-.33,-.17])],lw*.6,Y.parkaSh);line(c,[Pv([-.2,-.29,-.16]),Pv([.2,-.29,-.16])],lw*.6,Y.parkaDk);}
  else{const sx=dt(col(chest.R,0),C.fw)>0?1:-1;line(c,[A([sx*.07,.3,.12]),B([sx*.08,0,.15]),Pv([sx*.08,-.33,.18])],lw*.8);
    pth(c,[Pv([sx*.12,-.06,.16]),Pv([sx*.21,-.06,.08]),Pv([sx*.21,-.1,.08]),Pv([sx*.12,-.1,.16])]);c.fillStyle=Y.parkaSh;c.fill();}
  if(facing<.35){c.save();pth(c,torso);c.clip();cel(c,PL(hood),Y.parka,Y.parkaSh,.02*s0,lw);line(c,[hood[0],hood[Math.floor(hood.length/2)]],lw*.5,Y.parkaDk);c.restore();}
  c.restore();
  furCel();
  head('front');
  if(nearA)drawArm(nearA,true);else{drawArm('L',true);drawArm('R',true);}
}
const YU=o=>Object.assign({draw:yuDraw},o||{});
// ---------- лист эмоций: по грудь, анфас и 3/4 ----------
const EMO={tired:{lid:.55,bIn:-.12,bOut:.28,m:'tired'},cold:{lid:.3,sq:.45,bIn:.22,m:'cold',look:-.08},anger:{sq:.32,bIn:.8,bOut:-.22,m:'anger'},
  sa:{lid:.15,bIn:-.08,m:'a'},so:{lid:.15,m:'o'},se:{lid:.15,bOut:.05,m:'e'}};
function bust(c,x,y,w,h,key,emo,rim,o){c.save();rr(c,x,y,w,h,22);c.fillStyle='#141a28';c.fill();c.clip();
  spot(c,x+w*.62,y+h*.32,h*.8,'rgba(120,150,210,.12)');
  const pose=typeof key==='string'?MO.poses[key]:key,hd=pose.J.head,d=4,f=h*.5/.3*d,C=cam([hd[0],hd[1]+.02,d],[hd[0],hd[1]-.03,0],f,x+w/2,y+h*.58);
  figure(c,pose,C,Object.assign({emo},o||{}),rim||RIM,3);c.restore();}
// ---------- лист Юли ----------
const EMOY={cold:{lid:.32,sq:.3,bIn:.14,m:'cold'},smirk:{lid:.22,sq:.5,bIn:.08,bOut:-.18,m:'smirk',look:.15},talk:{lid:.1,bIn:-.12,m:'a'}};
function yuSheet(c){
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#0d111c'],[.55,'#121726'],[1,'#0a0c13']]);c.fillRect(0,0,1080,1920);
  txt(c,'ЮЛЯ v4 · тот же скелет, рост 1,65 м',540,58,{font:'800 36px Rub',fill:'#e9e4dc'});
  txt(c,'≈6 голов · парка одной формой с мехом · тёмный верх · джинсы · кеды · без румянца и бликов',540,100,{font:'600 21px Rub',fill:'#8f96a8'});
  const YP=MO.yuli.poses,row=[['front','АНФАС',135],['q34','3/4',405],['side','ПРОФИЛЬ',675],['back','СПИНА (уход в К24)',945]];
  for(const [k,lab,x] of row){spot(c,x,470,280,'rgba(120,150,210,.15)');floorSh(c,x,800,120);
    const C=camFig(x,800,640,0);figure(c,YP[k],C,YU({}),RIM,4);txt(c,lab,x,836,{font:'800 22px Rub',fill:'#aab2c6'});}
  [['cold','СПОКОЙНЫЙ ХОЛОД','front'],['smirk','УХМЫЛКА, ПРИЩУР','q34'],['talk','РЕЧЬ','q34']].forEach(([k,n,pk],j)=>{
    bust(c,40+j*340,880,320,300,YP[pk],EMOY[k],RIM,{draw:yuDraw});txt(c,n,200+j*340,1210,{font:'800 21px Rub',fill:'#aab2c6'});});
  // вместе с Максом: рост и единый стиль
  const y0=1250,h=640;c.save();rr(c,40,y0,1000,h,24);c.fillStyle=lg(c,0,y0,0,y0+h,[[0,'#0b0e17'],[.72,'#121828'],[1,'#07080c']]);c.fill();c.clip();
  spot(c,540,y0+180,520,'rgba(255,190,130,.10)');spot(c,330,y0+260,300,'rgba(120,150,210,.10)');spot(c,750,y0+260,300,'rgba(120,150,210,.10)');
  const fy=y0+h-46;floorSh(c,360,fy,120);floorSh(c,720,fy,130);
  {const C=camFig(360,fy,540,0);figure(c,YP.q34,C,YU({emo:EMOY.cold}),'#ffbe86',4);}
  {const C=camFig(720,fy,540,0);figure(c,MO.poses.q34m,C,{emo:{lid:.4,bOut:.15,m:'tired'}},'#ffbe86',4);}
  // линейка роста
  const yy=m=>fy-m*540/1.78;c.strokeStyle='rgba(170,178,198,.35)';c.lineWidth=2;c.setLineDash([8,8]);
  for(const [m,t] of [[1.78,'1,78 м'],[1.65,'1,65 м']]){c.beginPath();c.moveTo(70,yy(m));c.lineTo(1010,yy(m));c.stroke();txt(c,t,980,yy(m)-14,{font:'600 18px Rub',fill:'rgba(170,178,198,.7)',align:'right'});}
  c.setLineDash([]);c.restore();
  txt(c,'ВМЕСТЕ С МАКСОМ · тёмный свет, тёплый контровой',540,1906,{font:'800 21px Rub',fill:'#aab2c6'});
}
function emoSheet(c){
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#0d111c'],[.55,'#121726'],[1,'#0a0c13']]);c.fillRect(0,0,1080,1920);
  txt(c,'МАКС v4.3 · эмоции',540,62,{font:'800 36px Rub',fill:'#e9e4dc'});
  txt(c,'те же 4 готовые головы — меняются веко, прищур, брови, рот; без бликов в глазах',540,104,{font:'600 21px Rub',fill:'#8f96a8'});
  const rows=[['tired','УСТАЛЫЙ НЕЙТРАЛ'],['cold','ХОЛОД'],['anger','ЗЛОСТЬ']];
  rows.forEach(([k,n],r)=>{const y=134+r*392;
    bust(c,40,y,490,360,'front',EMO[k]);bust(c,550,y,490,360,'q34',EMO[k]);
    txt(c,n,540,y+378,{font:'800 22px Rub',fill:'#aab2c6'});});
  const y2=1376;txt(c,'РЕЧЬ · 3 фазы рта',540,y2-12,{font:'800 22px Rub',fill:'#aab2c6'});
  ['sa','so','se'].forEach((k,j)=>{bust(c,40+j*340,y2,320,236,'front',EMO[k]);bust(c,40+j*340,y2+246,320,236,'q34',EMO[k]);});
  for(const [lx,ln] of [[200,'«а»'],[540,'«о»'],[880,'«э / и»']])txt(c,ln,lx,y2+512,{font:'600 22px Rub',fill:'#8f96a8'});
}
// ---------- прогон 5 с: шаг в профиль → поворот в 3/4 → наклон за купюрой → садится ----------
function chair3(c,C,ctr,yaw){const f=[Math.sin(yaw*DEG),0,Math.cos(yaw*DEG)],l=[Math.cos(yaw*DEG),0,-Math.sin(yaw*DEG)];
  const W=(a,b,h)=>P2(C,[ctr[0]+f[0]*a+l[0]*b,h,ctr[2]+f[2]*a+l[2]*b]),s=prj(C,[ctr[0],.4,ctr[2]])[3],dk='#2a2024',lt='#3c3036';
  const legs=[[-.2,-.2],[-.2,.2],[.2,-.2],[.2,.2]].sort((p,q)=>prj(C,[ctr[0]+f[0]*q[0]+l[0]*q[1],0,ctr[2]+f[2]*q[0]+l[2]*q[1]])[2]-prj(C,[ctr[0]+f[0]*p[0]+l[0]*p[1],0,ctr[2]+f[2]*p[0]+l[2]*p[1]])[2]);
  for(const [a,b] of legs){line(c,[W(a,b,.47),W(a,b,0)],.035*s,LN);line(c,[W(a,b,.47),W(a,b,0)],.022*s,dk);}
  const back=hull([W(-.22,-.21,.5),W(-.22,.21,.5),W(-.24,-.2,1.0),W(-.24,.2,1.0),W(-.2,-.21,.5),W(-.2,.21,.5),W(-.22,-.2,1.0),W(-.22,.2,1.0)]);cel(c,PL(back),lt,dk,4,2);
  const seat=hull([W(-.22,-.22,.5),W(.22,-.22,.5),W(.22,.22,.5),W(-.22,.22,.5),W(-.22,-.22,.45),W(.22,-.22,.45),W(.22,.22,.45),W(-.22,.22,.45)]);cel(c,PL(seat),lt,dk,4,2);}
function billPts(C,ctr,a){const u=[Math.cos(a),0,Math.sin(a)],w=[-Math.sin(a),0,Math.cos(a)],q=(x,z)=>P2(C,[ctr[0]+u[0]*x+w[0]*z,.004,ctr[2]+u[2]*x+w[2]*z]);return [q(-.078,-.033),q(.078,-.033),q(.078,.033),q(-.078,.033)];}
function billDraw(c,pts,lw){pth(c,pts);c.fillStyle='#9fae8f';c.fill();c.lineWidth=lw;c.strokeStyle=LN;c.stroke();
  const ce=[(pts[0][0]+pts[2][0])/2,(pts[0][1]+pts[2][1])/2];c.save();pth(c,pts);c.clip();c.fillStyle='#7d8d6e';c.beginPath();c.ellipse(ce[0],ce[1],Math.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1])*.16,Math.hypot(pts[3][0]-pts[0][0],pts[3][1]-pts[0][1])*.34,Math.atan2(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0]),0,TAU);c.fill();c.restore();}
const SQL=['ШАГ В ПРОФИЛЬ','ПОВОРОТ В 3/4','НАКЛОН ЗА КУПЮРОЙ','САДИТСЯ'];
function seqFrame(c,i){
  const Sq=MO.seq,fr=Sq.frames,n=fr.length,k=Math.min(n-1,i),pose=fr[k],mk=Sq.mark;
  // камера: едет за тазом, к концу шага останавливается между ним и стулом
  const px=pose.J.pelvis[0],cx=k2=>Math.min(fr[Math.max(0,Math.min(n-1,k2))].J.pelvis[0],(Sq.bill[0]+Sq.seat[0])/2);let SQCX=0;for(let d=-12;d<=0;d++)SQCX+=cx(k+d)/13;
  const C=cam([SQCX,1.05,7.4],[SQCX,.86,0],950*7.4/1.78,540,960);const y0=prj(C,[SQCX,0,0])[1];C.cy+=1470-y0;
  // тёмная сцена: пол, пятно света, туман
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#0c101a'],[.62,'#121725'],[.765,'#0b0e16'],[1,'#06070b']]);c.fillRect(0,0,1080,1920);
  const hz=prj(C,[SQCX,0,-8])[1];c.fillStyle=lg(c,0,hz-260,0,hz+40,[[0,'rgba(70,90,140,0)'],[1,'rgba(70,90,140,.18)']]);c.fillRect(0,hz-260,1080,300);
  c.strokeStyle='rgba(120,140,190,.08)';c.lineWidth=2;for(let z of [-4,-2,-1,0,1,2.2]){const a=prj(C,[SQCX-12,0,z]),b=prj(C,[SQCX+12,0,z]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
  {const sp=prj(C,[px,0,0]);spot(c,sp[0],sp[1]-560,720,'rgba(120,150,210,.10)');}
  // стул и купюра
  chair3(c,C,Sq.seat,Sq.yaw);
  const lw0=Math.max(1.4,prj(C,pose.J.chest)[3]*.0042),onFloor=k<mk.grab;
  {const pv=prj(C,[pose.J.pelvis[0],0,pose.J.pelvis[2]]);floorSh(c,pv[0],pv[1]+4,230);}
  if(onFloor)billDraw(c,billPts(C,Sq.bill,.5),lw0*.8);
  const o={blink:(k>40&&k<44)||(k>130&&k<134)?1:0,look:k>=mk.turnEnd&&k<mk.upEnd+6?-.2:0,
    bill:onFloor?null:(cc,H,s0,lw)=>{const q=(x,y,z)=>P2(C,ap(H,[x,y,z]));billDraw(cc,[q(-.03,-.06,.012),q(.045,-.07,.03),q(.05,-.075,-.11),q(-.03,-.065,-.12)],lw*.8);}};
  figure(c,pose,C,o,RIM,4);
  c.fillStyle=rg(c,540,960,520,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.5)']]);c.fillRect(0,0,1080,1920);
  const ph=k<mk.walkEnd?0:k<mk.turnEnd?1:k<mk.upEnd+6?2:3;
  txt(c,'МАКС v4.3 · тест движения',540,1700,{font:'800 30px Rub',fill:'rgba(233,228,220,.55)'});
  txt(c,SQL[ph],540,1750,{font:'600 24px Rub',fill:'rgba(170,178,198,.7)'});
}
CLIP.draw=(c,t,i)=>{if(STY==='sheet')return sheet(c);if(STY==='emo')return emoSheet(c);if(STY==='yu')return yuSheet(c);if(STY==='seq')return seqFrame(c,i);walkFrame(c,i);};
