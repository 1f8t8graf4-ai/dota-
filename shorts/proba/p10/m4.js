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
  suit:'#363c4e',suitSh:'#252a37',lapel:'#2c3142',shirt:'#e3e2de',shirtSh:'#b1b3ba',tie:'#6b1924',tieSh:'#4a0f19',
  shoe:'#141216',shoeHi:'#43434e',sock:'#0e0e11',stub:'rgba(34,34,48,.13)'};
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
function eyeF(c,ex,ey,w,look,blink,sx){// глаз: белок, радужка, толстое верхнее веко, складка
  const ic=[ex-sx*w*.48,ey+.18],oc=[ex+sx*w*.52,ey-.05];
  if(blink>.6){line(c,[ic,[ex,ey+.45],oc],.55);return;}
  const top=ey-1.2*(1-blink),bot=ey+.85*(1-blink);
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.quadraticCurveTo(ex,bot,ic[0],ic[1]);c.closePath();c.fillStyle='#ebe5dc';c.fill();
  c.save();c.clip();const ix=ex+look*w*.16;c.beginPath();c.arc(ix,ey+.05,.8,0,TAU);c.fillStyle=M.iris;c.fill();
  c.beginPath();c.arc(ix,ey+.05,.38,0,TAU);c.fillStyle='#0d0a0b';c.fill();c.beginPath();c.arc(ix-.28,ey-.3,.19,0,TAU);c.fillStyle='#fff';c.fill();
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineTo(oc[0],top-1);c.lineTo(ic[0],top-1);c.closePath();c.fillStyle='rgba(90,50,45,.22)';c.translate(0,.32);c.fill();c.restore();
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineTo(oc[0]+sx*.25,oc[1]+.05);c.lineWidth=.55;c.strokeStyle=LN;c.lineCap='round';c.stroke();
  line(c,[[ex-sx*w*.35,ey-1.55],[ex+sx*w*.1,ey-1.75],[ex+sx*w*.46,ey-1.35]],.26,M.nose);}
function brow(c,pts){pth(c,pts);c.fillStyle=M.hair;c.fill();}

function headFront(c,e,lw){
  const face=SH([[0,-11.6],[5.2,-11],[7.7,-7.6],[7.9,-3.4],[8.1,.6],[7.5,5.4],[5.6,8.8],[3.2,10.9],[0,11.9],[-3.2,10.9],[-5.6,8.8],[-7.5,5.4],[-8.1,.6],[-7.9,-3.4],[-7.7,-7.6],[-5.2,-11]]);
  for(const sx of [-1,1]){const ear=SH([[sx*7.6,-1.4],[sx*9.2,-1.6],[sx*9.5,1.4],[sx*8.8,4.4],[sx*7.6,4.4]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[sx*8.2,-.4],[sx*8.9,.4],[sx*8.5,2.6]],.3,M.nose);}
  cel(c,face,M.skin,M.skinSh,0,lw);
  shadeIn(c,face,[[2.6,-12.5],[4,-5.6],[4.3,-2],[5.8,1.6],[4.8,5],[3.4,8.6],[1.2,12.6],[13,12.6],[13,-12.5]]);
  shadeIn(c,face,[[-7.8,3.4],[-3.2,4.4],[-1.6,4.5],[1.6,4.5],[3.2,4.4],[7.8,3.4],[7.8,12.6],[-7.8,12.6]],M.stub);
  for(const sx of [-1,1])eyeF(c,sx*3.5,-.6,3.5,e.look||0,e.blink||0,sx);
  for(const sx of [-1,1])brow(c,[[sx*1.3,-3.25],[sx*1.4,-4.35],[sx*5.7,-4.65],[sx*5.8,-3.95]]);
  line(c,[[.55,-2.6],[1.25,2.3],[.35,2.95]],.36,M.nose);
  pth(c,[[-1.4,2.9],[1.6,2.65],[1.05,3.55],[-.8,3.55]]);c.fillStyle=M.skinSh;c.fill();
  line(c,[[-2.6,6.3],[-1,5.95],[0,6.05],[1,5.95],[2.6,6.35]],.45,M.mouth);
  line(c,[[-1.1,7.35],[1.1,7.3]],.55,M.skinSh);
  const hair=SH([[7.3,-5.4],[6.1,-7.6],[3.2,-8.6],[.4,-9],[-2.2,-8.6],[-4.8,-8],[-6.8,-6.6],[-7.5,-4.4],[-7.7,.6],[-8.4,.5],[-8.8,-3.6],[-9,-8.2],[-7.2,-12.2],[-3,-14.3],[2.5,-14.5],[6.8,-13],[9,-9],[8.7,-3.6],[8.3,.5],[7.6,.6]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);
  c.save();hair(c);c.clip();pth(c,[[-6.4,-11.4],[-2,-13.6],[2.6,-13.9],[-1.2,-12.3],[-5.2,-10.2]]);c.fillStyle=M.hairHi;c.fill();
  line(c,[[2.4,-13.4],[6.6,-10.6]],.3,M.hairHi);c.restore();
}
function head34(c,e,lw,lb){
  const face=SH([[.5,-11.6],[-5.5,-10.6],[-7.3,-6.6],[-7.6,-1],[-7,4.4],[-5,8],[-1.6,10.6],[2.6,11.8],[4.8,11],[6.2,8.6],[6.9,5.4],[7.4,1.8],[6.8,-.8],[7.6,-3.4],[7,-7.8],[4.6,-10.8]]);
  cel(c,face,M.skin,M.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[3,-12.5],[3.6,-3.6],[5.5,2.2],[3.8,3.2],[4.2,5.5],[3.6,8.4],[2.6,12.6],[13,12.6],[13,-12.5]]);
  else shadeIn(c,face,[[-13,-12.5],[-4.6,-12.5],[-5.4,-4],[-5.8,1],[-4.4,6.4],[-1,12.6],[-13,12.6]]);
  shadeIn(c,face,[[-7.6,3.2],[-1,4.4],[2.4,4.5],[4.6,4.2],[7.6,3.2],[7.6,12.6],[-7.6,12.6]],M.stub);
  eyeF(c,-1.2,-.7,3.4,(e.look||0)+.35,e.blink||0,-1);eyeF(c,4.7,-.7,2.1,(e.look||0)+.35,e.blink||0,1);
  brow(c,[[-4.6,-4.15],[-4.4,-4.9],[.2,-4.6],[.3,-3.6]]);brow(c,[[3.1,-3.6],[3.2,-4.5],[6.5,-4.5],[6.6,-3.8]]);
  line(c,[[2.7,-2.2],[5.7,2.3],[4.4,3.2],[3.2,3]],.36,M.nose);
  c.beginPath();c.ellipse(4.1,2.95,.5,.25,0,0,TAU);c.fillStyle=M.nose;c.fill();
  line(c,[[0,6.25],[2.4,6.02],[4.5,6.3]],.45,M.mouth);line(c,[[1.2,7.4],[3.4,7.3]],.55,M.skinSh);
  const ear=SH([[-5.4,-1.2],[-7.2,-1.7],[-7.8,1.4],[-7.2,4.4],[-5.8,4.2]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[-6.0,-.4],[-6.9,.6],[-6.5,2.8]],.3,M.nose);
  const hair=SH([[-5.4,-6.6],[-5.1,.2],[-6.3,.4],[-7.6,-1.8],[-8.2,-.6],[-8.9,2],[-9.7,-3.6],[-9.5,-8.6],[-7.4,-12.2],[-3,-14.4],[2.6,-14.2],[6.6,-12.4],[8.4,-8.8],[7.6,-6.6],[5.4,-8.4],[2.6,-9],[-.6,-8.8],[-3.4,-8.2]]);
  cel(c,hair,M.hair,'#120e0f',0,lw);
  c.save();hair(c);c.clip();pth(c,[[-7.2,-10.8],[-2.6,-13.6],[2.4,-13.8],[-2,-12.2],[-6.2,-9.4]]);c.fillStyle=M.hairHi;c.fill();c.restore();
}
function headProf(c,e,lw,lb){
  const face=PL([[.6,-11.8],[4.4,-10.4],[5.6,-7.2],[6.2,-4.4],[6.5,-3.4],[5.8,-1.9],[6.3,-.6],[8.8,2.6],[8.4,3.3],[6.6,3.6],[6.9,4.9],[6.3,5.9],[6.7,6.8],[5.8,8],[6.3,9.9],[5.4,11.4],[2.6,11.7],[-1.6,9.4],[-3.6,6.6],[-4.6,4.6],[-8.2,3.6],[-9.4,-1.4],[-8.6,-7.2],[-5.4,-10.8]]);
  cel(c,face,M.skin,M.skinSh,0,lw);
  if(lb)shadeIn(c,face,[[3.4,-12],[4.6,-7.2],[5,-4.4],[4.6,-2.2],[5,-.4],[6.6,2.4],[5.6,3.4],[5.2,6],[4.6,8],[4.8,10],[3.4,11.2],[1,11.4],[-1.6,9.2],[-2.6,9.6],[1,13],[14,13],[14,-12]]);
  else shadeIn(c,face,[[-13,-12],[-6.4,-11],[-7,-4],[-5.2,2],[-4.8,6.2],[-1,10.6],[-13,12]]);
  shadeIn(c,face,[[-3.6,5.2],[1.6,4.6],[6.2,4.2],[7.4,5],[7.4,12.6],[-3.6,12.6]],M.stub);
  // глаз в профиль — клин
  if((e.blink||0)>.6)line(c,[[3.4,-.9],[5.2,-.8]],.55);
  else{pth(c,[[3.5,-1],[5.3,-1.75],[5.4,-.4]]);c.fillStyle='#ebe5dc';c.fill();c.save();pth(c,[[3.5,-1],[5.3,-1.75],[5.4,-.4]]);c.clip();c.beginPath();c.arc(4.9,-1,.62,0,TAU);c.fillStyle=M.iris;c.fill();c.beginPath();c.arc(5.05,-1,.32,0,TAU);c.fillStyle='#0d0a0b';c.fill();c.restore();
    line(c,[[3.3,-1.1],[5.45,-1.9]],.55);line(c,[[3.6,-2.2],[5.2,-2.6]],.26,M.nose);}
  brow(c,[[2.6,-3.3],[6.1,-3.95],[6.2,-3.15],[2.8,-2.75]]);
  line(c,[[6.6,3.05],[7.5,2.55]],.32,M.nose);line(c,[[6.4,5.95],[4.9,6.1]],.45,M.mouth);
  const ear=SH([[-1.2,-1.4],[-3.4,-1.8],[-4,1.4],[-3.2,4.4],[-1.6,4.2],[-.9,1.2]]);cel(c,ear,M.skin,M.skinSh,0,lw);line(c,[[-1.8,-.6],[-3,.4],[-2.6,2.8]],.3,M.nose);
  const hair=SH([[4.2,-8.6],[2.6,-9.4],[.6,-9],[-1,-7.6],[-.8,-3],[-.2,.6],[-1.4,.9],[-2.6,-1.6],[-4.6,-.8],[-6.2,2],[-8.2,3.4],[-9.8,-1.4],[-9.6,-7.4],[-6.8,-12.4],[-2.2,-14.6],[3.2,-14],[5.8,-11.6],[5.7,-9.6]]);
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
function hand(c,w,d,side,s,lw,kind){// w — запястье (экран), d — куда пальцы, side — с какой стороны большой палец (±1), s — px на метр
  const L=.145*s,W=.07*s,a=Math.atan2(d[1],d[0]);c.save();c.translate(w[0],w[1]);c.rotate(a-Math.PI/2);c.scale(side||1,1);
  const curl=kind==='fist'?.55:.82;
  const palm=c2=>{c2.beginPath();c2.moveTo(-W*.48,-.01*s);c2.lineTo(-W*.52,L*.5);c2.quadraticCurveTo(-W*.5,L*curl,-W*.05,L*curl+W*.04);c2.quadraticCurveTo(W*.5,L*curl,W*.48,L*.56);c2.lineTo(W*.44,-.01*s);c2.closePath();};
  const thumb=c2=>{c2.beginPath();c2.moveTo(W*.36,L*.12);c2.quadraticCurveTo(W*.72,L*.3,W*.5,L*.58);c2.quadraticCurveTo(W*.28,L*.6,W*.22,L*.42);c2.closePath();};
  cel(c,palm,M.skin,M.skinSh,W*.22,lw);
  line(c,[[-W*.38,L*.6],[W*.1,L*.64]],lw*.9,M.skinSh);
  cel(c,thumb,M.skin,M.skinSh,W*.1,lw);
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
  const drawArm=(sd,clipSh)=>{const sp=P2(C,J['shoulder'+sd]),shp=armShape(sd),k=.03*s0;
    c.save();if(clipSh){c.beginPath();c.rect(-5000,-5000,10000,10000);c.arc(sp[0],sp[1],.1*s0,0,TAU,true);c.clip('evenodd');}
    cel(c,PL(shp),M.suit,M.suitSh,k,lw);c.restore();
    if(clipSh){c.save();c.beginPath();c.arc(sp[0],sp[1],.1*s0,0,TAU);c.clip();cel(c,PL(shp),M.suit,M.suitSh,k,0,true);c.restore();}
    // манжета и кисть
    const H=F['hand'+sd],dir=nr(vm(col(H.R,1),-1)),w0=J['wrist'+sd];
    const cf=ribbon([P2(C,va(w0,vm(dir,-.012))),P2(C,va(w0,vm(dir,.012)))],[.084*s0,.084*s0]);cel(c,PL(cf),M.shirt,M.shirtSh,.008*s0,lw);
    const w=P2(C,va(w0,vm(dir,.01))),tip=P2(C,va(w0,vm(dir,.1))),d2=[tip[0]-w[0],tip[1]-w[1]];
    const th=P2(C,va(va(w0,vm(dir,.04)),vm(col(H.R,2),.05))),side=((th[0]-w[0])*d2[1]-(th[1]-w[1])*d2[0])>0?-1:1;
    hand(c,w,d2,side,s0,lw,o.fist);};
  // нога: носок, туфля, брючина
  const drawLeg=(sd)=>{const kn=J['knee'+sd],an=J['ankle'+sd],hp=J['hip'+sd];
    const bend=Math.acos(Math.max(-1,Math.min(1,dt(nr(v(kn,hp)),nr(v(an,kn))))))/DEG;
    const hem=va(an,vm(nr(v(kn,an)),bend>55?.085:.012));
    if(bend>55){const sk=ribbon([P2(C,an),P2(C,hem)].map(p=>p),[.07*s0,.072*s0]);cel(c,PL(sk),M.sock,'#060607',0,lw);}
    const Ft=F['foot'+sd],T=F['toes'+sd],ah=MO.dims.ankleH,he=MO.dims.heel,tb=MO.dims.toe-MO.dims.ball;
    const sp=[];for(const x of [-.045,.045]){sp.push(ap(Ft,[x,-ah-.004,-he-.012]),ap(Ft,[x*.9,-.02,-he-.01]),ap(Ft,[x,.0,.04]),ap(Ft,[x*.9,.012,-.03]),ap(T,[x*1.02,-.016,0]),ap(T,[x*.85,-.014,tb+.012]),ap(T,[x*.6,.022,tb-.01]),ap(T,[x*.8,.03,.0]));}
    const shoe=hull(sp.map(p=>P2(C,p)));cel(c,PL(shoe),M.shoe,'#0b0a0c',.0,lw);
    const hi=[ap(T,[0,.03,.02]),ap(T,[0,.022,tb-.03])].map(p=>P2(C,p));line(c,hi,.012*s0,M.shoeHi);
    const pts=[hp,kn,hem].map(p=>P2(C,p));const ws=[.172,.134,.128].map(w=>w*s0);
    cel(c,PL(ribbon(pts,ws)),M.suit,M.suitSh,.03*s0,lw);
    // стрелка брюк
    const cz=[ap(F['thigh'+sd],[0,-.12,.06]),ap(F['shin'+sd],[0,-.1,.065]),ap(F['shin'+sd],[0,-MO.dims.shin+.04,.065])];
    if(facing>.2)line(c,cz.map(p=>P2(C,p)),lw*.7,M.suitSh);};
  // пиджак — одна выпуклая форма по сечениям
  const sY=MO.dims.shoulderY+.02,tor=[];
  for(const sd of ['L','R']){const k=sd==='L'?1:-1;for(const p of [[.232,sY,0],[.22,sY,.075],[.22,sY,-.075],[.2,sY+.028,.03],[.15,sY+.045,.06],[.15,sY+.045,-.06]])tor.push(ap(chest,[k*p[0],p[1],p[2]]));}
  tor.push(ap(chest,[.07,.30,.06]),ap(chest,[-.07,.30,.06]),ap(chest,[.06,.335,-.05]),ap(chest,[-.06,.335,-.05]));
  tor.push(...ell(chest,.12,.2,.13,.01),...ell(lum,0,.172,.12,.01),...ell(pel,-.165,.192,.135,.015));
  const torso=hull(tor.map(p=>P2(C,p)));
  // --- порядок: дальняя рука, ноги, шея, пиджак, детали, голова, ближняя рука
  if(farA)drawArm(farA,false);
  for(const sd of legs)drawLeg(sd);
  const nk=ribbon([P2(C,J.neck),P2(C,ap(F.head,[0,.03,.005]))],[.118*s0,.112*s0]);cel(c,PL(nk),M.skin,M.skinSh,.035*s0,lw);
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
  // голова
  const Hd=F.head,hc=prj(C,ap(Hd,[0,.088,.012])),hs=hc[3],fw=col(Hd.R,2),up=col(Hd.R,1);
  const yaw=Math.atan2(dt(fw,C.rt),-dt(fw,C.fw))/DEG,rot=Math.atan2(dt(up,C.rt),dt(up,C.up));
  const u=.3*hs/24,mir=yaw<0?-1:1,ay=Math.abs(yaw),lb=mir>0;// свет слева: лицо смотрит вправо — свет из-за спины
  c.save();c.translate(hc[0],hc[1]);c.rotate(rot);c.scale(mir*u,u);const hlw=lw/u,e={blink:o.blink||0,look:o.look||0};
  if(ay<24)headFront(c,e,hlw);else if(ay<64)head34(c,e,hlw,lb);else if(ay<128)headProf(c,e,hlw,lb);else headBack(c,e,hlw);
  c.restore();
  if(nearA)drawArm(nearA,true);else{drawArm('L',true);drawArm('R',true);}
}

// ---------- контровой свет: тонкий серп по краю силуэта ----------
const CH=mk(1080,1920),CHX=CH.getContext('2d'),RM=mk(1080,1920),RMX=RM.getContext('2d');
function figure(c,pose,C,o,rim,rw){reset(CHX);CHX.clearRect(0,0,1080,1920);maxDraw(CHX,pose,C,o);
  reset(RMX);RMX.clearRect(0,0,1080,1920);RMX.drawImage(CH,0,0);RMX.globalCompositeOperation='source-in';RMX.fillStyle=rim;RMX.fillRect(0,0,1080,1920);
  RMX.globalCompositeOperation='destination-out';RMX.drawImage(CH,-rw,rw*.35);RMX.globalCompositeOperation='source-over';
  c.drawImage(CH,0,0);c.save();c.globalAlpha=.9;c.drawImage(RM,0,0);c.restore();}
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
  txt(c,'МАКС v4 · скелет anidoodle, своя плоская «шкура»',540,64,{font:'800 36px Rub',fill:'#e9e4dc'});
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
  figure(c,pose,C,{blink:bl},RIM,5);
  c.save();c.translate(0,2*fy);c.scale(1,-1);c.globalAlpha=.16;c.drawImage(CH,0,0);c.restore();
  c.fillStyle=lg(c,0,fy,0,fy+500,[[0,'rgba(7,8,12,0)'],[1,'rgba(7,8,12,.9)']]);c.fillRect(0,fy,1080,500);
  // тень под ногами
  floorSh(c,prj(C,[x,0,0])[0],fy+6,210);
  // поверх ещё раз Макс (тень легла на отражение)
  c.drawImage(CH,0,0);c.save();c.globalAlpha=.9;c.drawImage(RM,0,0);c.restore();
  c.fillStyle=rg(c,540,960,500,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.55)']]);c.fillRect(0,0,1080,1920);
}
CLIP.draw=(c,t,i)=>{if(STY==='sheet')return sheet(c);walkFrame(c,i);};
