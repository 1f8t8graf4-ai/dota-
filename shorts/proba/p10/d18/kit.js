"use strict";
/* d18 · общий набор для мест: камера «смотрит на точку», туман своего цвета, грани со светом, лучи, пыль, капли, мешки, слои с размытием.
   Проекция — из bag2.js (CAM, tc, sc, P, path3, fill3, line3, pool, glow, hsh, css, mix, mul): один движок на весь ролик. */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k={},RD=180/Math.PI;D.sc=D.sc||{};D.post=D.post||{};D.sy=D.sy||{};D.nosub=D.nosub||{};D.tr=D.tr||{};
  K.look=(E,T,f,o)=>{const dx=T[0]-E[0],dy=T[1]-E[1],dz=T[2]-E[2];return CAM(E,Math.atan2(dx,dz)*RD,Math.atan2(dy,Math.hypot(dx,dz))*RD,f,o);};
  K.fog=(rgb,z,F)=>{if(!F)return rgb;const k=1-Math.exp(-Math.max(0,z)/F.d);return [rgb[0]+(F.c[0]-rgb[0])*k,rgb[1]+(F.c[1]-rgb[1])*k,rgb[2]+(F.c[2]-rgb[2])*k];};
  K.sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]];K.add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];K.sc=(a,s)=>[a[0]*s,a[1]*s,a[2]*s];
  K.cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];K.dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  K.norm=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return [a[0]/l,a[1]/l,a[2]/l];};
  K.lerp3=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
  /* грань: базовый цвет × (окружение + направленный свет), туман по глубине центра */
  K.face=(c,C,pts,base,o)=>{o=o||{};const n=K.norm(K.cross(K.sub(pts[1],pts[0]),K.sub(pts[2],pts[0])));let L=[o.amb||.25,o.amb||.25,o.amb||.25];
    for(const l of o.L||[]){const d=Math.max(0,-K.dot(n,K.norm(l.d)))*(l.i||1);L=[L[0]+d*l.c[0],L[1]+d*l.c[1],L[2]+d*l.c[2]];}
    let cx=0,cy=0,cz=0;for(const p of pts){cx+=p[0];cy+=p[1];cz+=p[2];}const q=tc(C,[cx/pts.length,cy/pts.length,cz/pts.length]);
    const col=K.fog([base[0]*L[0],base[1]*L[1],base[2]*L[2]],q[2],o.F);return fill3(c,C,pts,css(col,o.a));};
  /* луч света: из точки a в точку b, ширина w0 у источника и w1 на конце (метры), мягкие края */
  K.beam=(c,C,a,b,w0,w1,rgb,al,o)=>{o=o||{};const A=P(C,a),B=P(C,b);if(A[2]<.06||B[2]<.06)return;const ka=C.f/A[2],kb=C.f/B[2];
    const dx=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,ha=w0*ka/2,hb=w1*kb/2;
    c.save();c.globalCompositeOperation=o.op||'screen';c.filter=`blur(${o.blur===undefined?Math.max(2,hb*.35):o.blur}px)`;
    c.beginPath();c.moveTo(A[0]+nx*ha,A[1]+ny*ha);c.lineTo(B[0]+nx*hb,B[1]+ny*hb);c.lineTo(B[0]-nx*hb,B[1]-ny*hb);c.lineTo(A[0]-nx*ha,A[1]-ny*ha);c.closePath();
    c.fillStyle=lg(c,A[0],A[1],B[0],B[1],[[0,css(rgb,al)],[.35,css(rgb,al*.55)],[1,css(rgb,0)]]);c.fill();c.restore();};
  /* пыль: точки в коробке [x0,y0,z0]-[x1,y1,z1], свет — функция light(p)→0..1 */
  K.dust=(c,C,t,box,n,seed,light,rgb,o)=>{o=o||{};c.save();c.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const h=k=>hsh(seed*97+i*13.1+k);
      const p=[box[0][0]+(box[1][0]-box[0][0])*((h(1)+.03*Math.sin(t*.7+i)+t*.004*(h(5)-.5))%1+1)%1,box[0][1]+(box[1][1]-box[0][1])*(((h(2)-t*.02*(.5+h(6)))%1+1)%1),box[0][2]+(box[1][2]-box[0][2])*h(3)];
      const L=light(p);if(L<.02)continue;const s=P(C,p);if(s[2]<.08)continue;const r=Math.max(.7,(o.r||.004)*C.f/s[2]);
      const tw=.6+.4*Math.sin(t*(2+h(4)*3)+i);c.fillStyle=css(rgb||[1,.97,.9],Math.min(1,L*tw*(o.a||.8)));c.beginPath();c.arc(s[0],s[1],r,0,TAU);c.fill();}c.restore();};
  /* мешок для мусора: экранная точка (x,y), радиус r. Свет — контровой сверху-сзади: светлая кромка по верхнему краю (заливка кромкой,
     сверху — то же тело, сдвинутое вниз), блики плёнки — мягкие пятна, без «росчерков». o.li — сила света, o.lc — его цвет */
  K.bagSub=(c,x,y,r,seed,sx,sy,dy)=>bagPath(c,x,y,r,seed,sx,sy,dy,1);
  function bagPath(c,x,y,r,seed,sx,sy,dy,keep){const n=16,pts=[];for(let i=0;i<n;i++){const a=i/n*TAU,h=hsh(seed*31+i*7.3),rr=r*(.86+.2*h)*(1+.1*Math.sin(a*2+seed)+(Math.sin(a)<0?.06:0));
      pts.push([x+Math.cos(a)*rr*sx,y+dy+Math.sin(a)*rr*sy]);}
    if(!keep)c.beginPath();c.moveTo((pts[0][0]+pts[n-1][0])/2,(pts[0][1]+pts[n-1][1])/2);for(let i=0;i<n;i++){const p=pts[i],q=pts[(i+1)%n];c.quadraticCurveTo(p[0],p[1],(p[0]+q[0])/2,(p[1]+q[1])/2);}c.closePath();}
  K.bag=(c,x,y,r,seed,o)=>{o=o||{};const sx=o.sx||1.18,sy=o.sy||.78,base=o.col||[.035,.038,.045],li=o.li??.5,lc=o.lc||[.75,.85,1];
    c.save();bagPath(c,x,y,r,seed,sx,sy,0);
    c.fillStyle=lg(c,0,y-r*sy,0,y+r*sy,[[0,css(mix(base,lc,.1*li))],[.55,css(base)],[1,css(mul(base,.45))]]);c.fill();c.clip();
    // блики плёнки: изогнутые полосы там, где поверхность смотрит на свет (сверху)
    c.lineCap='round';for(let k=0;k<4;k++){const h=j=>hsh(seed*7+k*3.1+j),x0=x+(h(1)-.5)*r*1.4,y0=y-r*sy*(.25+.5*h(2)),len=r*(.25+.45*h(3)),ang=-.9+h(5)*1.8,bow=(h(6)-.5)*r*.35;
      const x1=x0+Math.cos(ang)*len,y1=y0+Math.sin(ang)*len*.5,w=r*(.03+.05*h(7));c.filter=`blur(${Math.max(.6,w*.45).toFixed(1)}px)`;
      c.strokeStyle=css(lc,clamp((.18+.42*h(4))*li));c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo((x0+x1)/2+bow*.3,(y0+y1)/2-bow,x1,y1);c.stroke();}
    c.filter='none';
    // складки: тёмные мягкие полосы
    for(let k=0;k<2;k++){const h=j=>hsh(seed*3.3+k*5.7+j);c.strokeStyle=css(mul(base,.3),.55);c.lineWidth=r*(.05+.05*h(1));c.filter=`blur(${Math.max(1,r*.05).toFixed(1)}px)`;
      c.beginPath();c.moveTo(x-r*.7+h(2)*r*.6,y-r*sy*.6);c.quadraticCurveTo(x+r*(h(3)-.5)*.6,y,x+r*(h(4)-.3)*.7,y+r*sy*.8);c.stroke();}
    c.filter='none';c.restore();
    // кромка света только сверху
    c.save();bagPath(c,x,y,r,seed,sx,sy,0);c.strokeStyle=lg(c,0,y-r*sy,0,y,[[0,css(lc,clamp(.85*li))],[.5,css(lc,clamp(.25*li))],[1,css(lc,0)]]);c.lineWidth=Math.max(1,r*.045);c.stroke();c.restore();};
  /* слои с размытием (глубина резкости) */
  const LY={};K.layer=(k)=>{if(!LY[k])LY[k]=mk(W,H);const x=LY[k].getContext('2d');reset(x);x.clearRect(0,0,W,H);return x;};
  K.blurTo=(c,x,px)=>{c.save();if(px>.3)c.filter=`blur(${px.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.restore();};
  /* дождь на экране: косые штрихи в 3 слоя */
  K.rain=(c,t,o)=>{o=o||{};const n=o.n||300,ang=o.ang??.18,sp=o.sp||2400;c.save();c.lineCap='round';
    for(let i=0;i<n;i++){const z=hsh(i*3.7),len=(40+z*90)*(o.len||1),x=((hsh(i*1.3)*1300-100+t*sp*ang)%1300+1300)%1300-100,y=((hsh(i*2.9)*2200+t*sp*(.6+z*.6))%2200)-140;
      c.strokeStyle=`rgba(${o.col||'200,210,230'},${(.05+.18*z)*(o.a||1)})`;c.lineWidth=.8+z*1.6;c.beginPath();c.moveTo(x,y);c.lineTo(x-len*ang,y-len);c.stroke();}c.restore();};
  /* тряска камеры: сумма затухающих толчков в моменты ks */
  K.shake=(lt,ks,amp,fr)=>ks.reduce((a,k)=>a+(lt>k?Math.exp(-(lt-k)*(fr||7))*Math.sin((lt-k)*46):0),0)*(amp||1);
})();
/* коробки: грани наружу, задние отбрасываются; K.boxFaces отдаёт грани для общей сортировки по глубине.
   b={c:[x,y,z] центр, s:[sx,sy,sz] размер, col, o:{}}; tr(p) — перенос в мир (поворот/сдвиг/зеркало) */
(()=>{const K=window.D8.k;
  K.boxFaces=(C,b,tr,mir)=>{const [cx,cy,cz]=b.c,[sx,sy,sz]=b.s.map(v=>v/2),T=tr||(p=>p),EE=mir?[C.E[0],-C.E[1],C.E[2]]:C.E;
    const v=(i,j,k)=>T([cx+i*sx,cy+j*sy,cz+k*sz]);
    const F=[[[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],[[1,-1,-1],[-1,-1,-1],[-1,1,-1],[1,1,-1]],[[1,-1,1],[1,-1,-1],[1,1,-1],[1,1,1]],[[-1,-1,-1],[-1,-1,1],[-1,1,1],[-1,1,-1]],[[-1,1,1],[1,1,1],[1,1,-1],[-1,1,-1]],[[-1,-1,-1],[1,-1,-1],[1,-1,1],[-1,-1,1]]];
    const out=[];for(const f of F){const pts=f.map(q=>v(q[0],q[1],q[2]));const n=K.cross(K.sub(pts[1],pts[0]),K.sub(pts[2],pts[0]));
      const cen=pts.reduce((a,p)=>K.add(a,p),[0,0,0]).map(x=>x/4);if(K.dot(n,K.sub(EE,cen))<=0)continue;const mp=mir?pts.map(p=>[p[0],-p[1],p[2]]):pts;const q=tc(C,mir?[cen[0],-cen[1],cen[2]]:cen);out.push({pts:mp,n:K.norm(n),d:q[2],b});}
    return out;};
})();
/* вытянутый профиль: prof — точки [z,y] по часовой (вид сбоку с +x), вытяжка по x от x0 до x1; отдаёт грани с нормалями (как boxFaces) */
(()=>{const K=window.D8.k;
  K.extrudeFaces=(C,prof,x0,x1,col,tr,mir,tag)=>{const T=tr||(p=>p),EE=mir?[C.E[0],-C.E[1],C.E[2]]:C.E,out=[];
    const push=(pts)=>{const n=K.cross(K.sub(pts[1],pts[0]),K.sub(pts[2],pts[0])),cen=pts.reduce((a,p)=>K.add(a,p),[0,0,0]).map(v=>v/pts.length);
      if(K.dot(n,K.sub(EE,cen))<=0)return;const mp=mir?pts.map(p=>[p[0],-p[1],p[2]]):pts;out.push({pts:mp,n:K.norm(n),d:tc(C,mir?[cen[0],-cen[1],cen[2]]:cen)[2],b:{col,tag}});};
    const L=prof.map(([z,y])=>T([x0,y,z])),R=prof.map(([z,y])=>T([x1,y,z]));
    push(L.slice().reverse());push(R.slice());
    for(let i=0;i<prof.length;i++){const j=(i+1)%prof.length;push([L[i],R[i],R[j],L[j]]);}
    return out;};
})();
