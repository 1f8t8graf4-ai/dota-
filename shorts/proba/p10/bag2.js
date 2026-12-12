"use strict";
/* «Духless» — «Сумка», начало 30 с, v2 (12.12; Андрей: «рисуй, но не бери старые ассеты»).
   Всё заново: один 3D-мир улицы (сталинка с подъездом и козырьком, мокрый асфальт, фонари, машины, дождь) и салон машины.
   Кадры — камеры в этом мире: место строится целиком, свет и тени общие, масштаб у всех предметов один.
   Лист ключевых кадров: node render.mjs bag2 - <папка> shots 2,5.6,9.2,12.8,16.4,20,23.4,28 */
CLIP.fonts=['900 40px Mont','800 40px Mont','italic 800 40px Mont','600 40px Mont','700 40px Mont'];
const DG=Math.PI/180;
/* ================= 3D ================= */
function CAM(E,yaw,pitch,f,o){o=o||{};return {E,yaw,pitch,f,cx:o.cx||540,cy:o.cy||960,cyw:Math.cos(yaw*DG),syw:Math.sin(yaw*DG),cp:Math.cos(pitch*DG),sp:Math.sin(pitch*DG)};}
function tc(C,p){const dx=p[0]-C.E[0],dy=p[1]-C.E[1],dz=p[2]-C.E[2],x1=dx*C.cyw-dz*C.syw,z1=dx*C.syw+dz*C.cyw;return [x1,dy*C.cp-z1*C.sp,dy*C.sp+z1*C.cp];}
function sc(C,q){return [C.cx+C.f*q[0]/q[2],C.cy-C.f*q[1]/q[2],q[2]];}
function P(C,p){return sc(C,tc(C,p));}
const NEAR=.06;
function clipN(Q){const o=[];for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length],ia=a[2]>=NEAR,ib=b[2]>=NEAR;if(ia)o.push(a);if(ia!==ib){const t=(NEAR-a[2])/(b[2]-a[2]);o.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,NEAR]);}}return o;}
function path3(c,C,pts){const Q=clipN(pts.map(p=>tc(C,p)));if(Q.length<3)return null;const S=Q.map(q=>sc(C,q));c.beginPath();c.moveTo(S[0][0],S[0][1]);for(let i=1;i<S.length;i++)c.lineTo(S[i][0],S[i][1]);c.closePath();return S;}
function fill3(c,C,pts,st){if(path3(c,C,pts)){c.fillStyle=st;c.fill();return true;}return false;}
function line3(c,C,a,b){let A=tc(C,a),B=tc(C,b);if(A[2]<NEAR&&B[2]<NEAR)return false;if(A[2]<NEAR){const t=(NEAR-A[2])/(B[2]-A[2]);A=[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,NEAR];}
  if(B[2]<NEAR){const t=(NEAR-B[2])/(A[2]-B[2]);B=[B[0]+(A[0]-B[0])*t,B[1]+(A[1]-B[1])*t,NEAR];}const a2=sc(C,A),b2=sc(C,B);c.beginPath();c.moveTo(a2[0],a2[1]);c.lineTo(b2[0],b2[1]);return [a2,b2];}
const kpx=(C,p)=>{const q=tc(C,p);return q[2]>NEAR?C.f/q[2]:0;};
const vis=(C,p,n)=>(C.E[0]-p[0])*n[0]+(C.E[1]-p[1])*n[1]+(C.E[2]-p[2])*n[2]>0;
/* ================= цвет ================= */
const FOG=[.16,.17,.25],FOGD=46;
const fogK=z=>1-Math.exp(-Math.max(0,z)/FOGD);
function fogc(rgb,z){const f=fogK(z);return [rgb[0]+(FOG[0]-rgb[0])*f,rgb[1]+(FOG[1]-rgb[1])*f,rgb[2]+(FOG[2]-rgb[2])*f];}
const css=(r,a)=>`rgba(${Math.round(clamp(r[0])*255)},${Math.round(clamp(r[1])*255)},${Math.round(clamp(r[2])*255)},${a===undefined?1:a})`;
const mul=(r,s)=>[r[0]*s,r[1]*s,r[2]*s],mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
const SOD=[1,.66,.34],LED=[.82,.88,1],WARM=[1,.78,.5];
function hsh(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}
/* световое пятно на плоскости: центр, оси u и v (единичные), радиус R — радиальный градиент в аффинной проекции */
function pool(c,C,cen,u,v,R,rgb,I,o){o=o||{};const a=tc(C,cen),b=tc(C,[cen[0]+u[0]*R,cen[1]+u[1]*R,cen[2]+u[2]*R]),d=tc(C,[cen[0]+v[0]*R,cen[1]+v[1]*R,cen[2]+v[2]*R]);
  if(a[2]<NEAR||b[2]<NEAR||d[2]<NEAR)return;const A=sc(C,a),B=sc(C,b),D=sc(C,d);c.save();c.globalCompositeOperation=o.op||'lighter';
  c.setTransform(B[0]-A[0],B[1]-A[1],D[0]-A[0],D[1]-A[1],A[0],A[1]);const g=c.createRadialGradient(0,0,0,0,0,1);
  g.addColorStop(0,css(rgb,I));g.addColorStop(.3,css(rgb,I*.55));g.addColorStop(.65,css(rgb,I*.16));g.addColorStop(1,css(rgb,0));c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore();}
function glow(c,x,y,r,rgb,a){c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,css(rgb,a));g.addColorStop(.18,css(rgb,a*.5));g.addColorStop(.5,css(rgb,a*.12));g.addColorStop(1,css(rgb,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore();}
/* ================= мир: улица ================= */
const FX=4,ENT=10,STEP=.15;
const LAMPS=[-12,13,38,63,88].map(z=>({p:[-1.25,8.4,z],base:[.5,STEP,z],col:SOD})).concat([2,27,52,77].map(z=>({p:[-6.0,7.2,z],base:[-7.6,STEP,z],col:LED,far:1})));
const ELAMP=[3.35,2.88,ENT];
const PARK=[{x:-1.22,z:-4.5,c:[.30,.06,.06]},{x:-1.22,z:17.2,c:[.55,.56,.6],hatch:1},{x:-6.35,z:4,c:[.10,.12,.16],yaw:180},{x:-6.35,z:11.5,c:[.75,.75,.78],yaw:180,hatch:1},{x:-6.35,z:24,c:[.15,.25,.35],yaw:180},{x:-6.35,z:33,c:[.4,.38,.3],yaw:180}];
/* окна: этажи и проёмы; у каждого своё «горит / не горит» и оттенок */
function winState(side,fl,b){const r=hsh(side*1000+fl*37+b*11);return r<.44?0:r<.88?1:2;}  // 0 тёмное, 1 тёплое, 2 холодное (телевизор)
function facadeWindows(c,C,side){// side 0 — наш дом (x=4, смотрит на −x), 1 — дом напротив (x=−10, смотрит на +x)
  const x=side?-10:FX,nx=side?1:-1,inset=.28,fl0=side?1.1:4.4;
  for(let b=-12;b<32;b++){const zc=b*3.6+1.8;if(zc<-40||zc>140)continue;
    for(let fl=side?0:0;fl<(side?6:6);fl++){const y0=(side?1.1:4.4)+fl*3.4,y1=y0+2.25,z0=zc-.72,z1=zc+.72;
      if(!side&&fl<0)continue;const q=tc(C,[x,y0+1,zc]);if(q[2]<NEAR)continue;const kk=C.f/q[2];if(kk*1.4<3)continue;
      const st=winState(side,fl,b),dz=q[2];
      // проём: откос (глубина) и стекло
      const xi=x-nx*inset;
      fill3(c,C,[[x,y0,z0],[x,y0,z1],[x,y1,z1],[x,y1,z0]],css(fogc([.035,.035,.045],dz)));
      let gl;if(st===0)gl=fogc([.05,.07,.11],dz);else if(st===1)gl=fogc([.95,.66,.34],dz*.35);else gl=fogc([.45,.58,.95],dz*.4);
      const S=path3(c,C,[[xi,y0+.05,z0+.06],[xi,y0+.05,z1-.06],[xi,y1-.04,z1-.06],[xi,y1-.04,z0+.06]]);if(!S)continue;
      if(st===0){c.fillStyle=css(gl);c.fill();c.save();c.clip();const top=P(C,[xi,y1,zc]),bot=P(C,[xi,y0,zc]);c.fillStyle=lg(c,0,top[1],0,bot[1],[[0,css(fogc([.13,.15,.24],dz),.9)],[1,css(fogc([.03,.04,.06],dz),.9)]]);c.fillRect(0,0,W,H);c.restore();}
      else{const top=P(C,[xi,y1,zc]),bot=P(C,[xi,y0,zc]);c.fillStyle=lg(c,0,top[1],0,bot[1],[[0,css(mul(gl,.75))],[.55,css(gl)],[1,css(mul(gl,.82))]]);c.fill();
        if(kk>12){// шторы и рама вблизи
          c.save();c.clip();const cl=st===1?[.55,.32,.16]:[.2,.25,.45];const sh=hsh(fl*7+b*3+side);
          fill3(c,C,[[xi,y0,z0],[xi,y0,z0+.32+sh*.2],[xi,y1,z0+.28+sh*.2],[xi,y1,z0]],css(fogc(cl,dz),.85));
          fill3(c,C,[[xi,y0,z1-.25-sh*.15],[xi,y0,z1],[xi,y1,z1],[xi,y1,z1-.22-sh*.15]],css(fogc(cl,dz),.85));c.restore();
          c.strokeStyle=css(fogc([.12,.1,.09],dz));c.lineWidth=Math.max(1,kk*.05);line3(c,C,[xi,y0,zc],[xi,y1,zc]);c.stroke();line3(c,C,[xi,y1-.6,z0],[xi,y1-.6,z1]);c.stroke();}}
      // подоконник и сандрик
      if(kk>5){c.fillStyle=css(fogc([.42,.38,.34],dz),.9);fill3(c,C,[[x,y0-.12,z0-.1],[x,y0-.12,z1+.1],[x+nx*.12,y0-.02,z1+.1],[x+nx*.12,y0-.02,z0-.1]],css(fogc([.30,.27,.25],dz)));
        fill3(c,C,[[x,y1+.12,z0-.15],[x,y1+.12,z1+.15],[x+nx*.1,y1+.3,z1+.15],[x+nx*.1,y1+.3,z0-.15]],css(fogc([.26,.24,.22],dz)));}}}}
function bigWall(c,C,side){// стена дома: полосы-проёмы с вертикальным градиентом и туманом по глубине
  const x=side?-10:FX,top=side?21:24.2;
  for(let b=-12;b<32;b++){const z0=b*3.6,z1=z0+3.6,zc=z0+1.8,q=tc(C,[x,6,zc]);if(q[2]<NEAR&&tc(C,[x,6,z0])[2]<NEAR&&tc(C,[x,6,z1])[2]<NEAR)continue;const dz=Math.max(q[2],.5);
    const S=path3(c,C,[[x,0,z0],[x,0,z1],[x,top,z1],[x,top,z0]]);if(!S)continue;const a=P(C,[x,top,zc]),bb=P(C,[x,0,zc]);
    const base=side?[.105,.1,.115]:[.17,.15,.14];c.fillStyle=lg(c,0,a[1],0,bb[1],[[0,css(fogc(mul(base,.5),dz))],[.7,css(fogc(base,dz))],[1,css(fogc(mul(base,1.25),dz))]]);c.fill();}
  // пилястры, карнизы, руст первого этажа
  const nx=side?1:-1;
  for(let b=-12;b<33;b++){const z=b*3.6;const q=tc(C,[x,5,z]);if(q[2]<NEAR)continue;const kk=C.f/q[2];if(kk<4)continue;c.lineWidth=Math.max(1,kk*.12);c.strokeStyle=css(fogc(side?[.13,.12,.13]:[.24,.21,.19],q[2]),.8);line3(c,C,[x+nx*.04,side?.1:4.1,z],[x+nx*.04,top,z]);c.stroke();}
  for(const y of side?[3.8,20.6]:[3.9,21.2,23.6]){c.lineWidth=1;const pts=[[x,y,-40],[x,y,140],[x+nx*.35,y+.25,140],[x+nx*.35,y+.25,-40]];fill3(c,C,pts,css(side?[.12,.11,.12]:[.25,.22,.2],.95));}
  if(!side){for(let y=.5;y<3.8;y+=.48){const q=tc(C,[x,y,ENT+3]);c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=Math.max(1,(q[2]>NEAR?C.f/q[2]:1)*.025);line3(c,C,[x-.01,y,-40],[x-.01,y,140]);c.stroke();}}}
function shopFront(c,C){// первый этаж дома напротив: аптека и «Продукты 24»
  const x=-9.98;const S=[{z0:16,z1:22,col:[.15,1,.55],t:'АПТЕКА'},{z0:31,z1:39,col:[1,.25,.22],t:'ПРОДУКТЫ 24'}];
  for(const s of S){const q=tc(C,[x,2,(s.z0+s.z1)/2]);if(q[2]<NEAR)continue;const dz=q[2];
    fill3(c,C,[[x,.3,s.z0],[x,.3,s.z1],[x,2.9,s.z1],[x,2.9,s.z0]],css(fogc([.62,.7,.62],dz*.5),.9));
    const a=P(C,[x,3.55,s.z0+.3]),b=P(C,[x,3.55,s.z1-.3]),d=P(C,[x,3.05,s.z0+.3]);
    c.save();c.setTransform((b[0]-a[0])/400,(b[1]-a[1])/400,(d[0]-a[0])/100,(d[1]-a[1])/100,a[0],a[1]);c.fillStyle='rgba(8,10,14,.9)';c.fillRect(0,0,400,100);
    c.font='800 64px Mont';c.textAlign='center';c.textBaseline='middle';c.shadowColor=css(s.col);c.shadowBlur=18;c.fillStyle=css(mix(s.col,[1,1,1],.35));c.fillText(s.t,200,52);c.restore();
    glow(c,(a[0]+b[0])/2,(a[1]+d[1])/2,Math.abs(b[0]-a[0])*.9+20,s.col,.18);}}
function ground(c,C,t){// тротуары, бордюры, дорога
  const nearSide=[[0,STEP,-40],[FX,STEP,-40],[FX,STEP,140],[0,STEP,140]],farSide=[[-10,STEP,-40],[-7,STEP,-40],[-7,STEP,140],[-10,STEP,140]],road=[[-7,0,-40],[0,0,-40],[0,0,140],[-7,0,140]];
  const zc=(z)=>{const q=tc(C,[-3,0,z]);return q;};
  const grd=(pts,col)=>{const S=path3(c,C,pts);if(!S)return;let ny=1e9,fy=-1e9;for(const s of S){ny=Math.min(ny,s[1]);fy=Math.max(fy,s[1]);}
    c.fillStyle=lg(c,0,ny,0,fy,[[0,css(fogc(col,60))],[.5,css(fogc(col,12))],[1,css(col)]]);c.fill();};
  grd(farSide,[.07,.07,.08]);grd(road,[.035,.037,.045]);grd(nearSide,[.08,.078,.08]);
  // бордюры
  fill3(c,C,[[0,0,-40],[0,0,140],[0,STEP,140],[0,STEP,-40]],css([.2,.2,.21]));fill3(c,C,[[-7,0,-40],[-7,0,140],[-7,STEP,140],[-7,STEP,-40]],css([.12,.12,.13]));
  // плитка тротуара вблизи
  c.strokeStyle='rgba(0,0,0,.45)';c.lineWidth=1.2;for(let z=-6;z<30;z+=.6){const q=tc(C,[2,STEP,z]);if(q[2]<NEAR||q[2]>16)continue;line3(c,C,[0,STEP,z],[FX,STEP,z]);c.stroke();}
  for(let x=.6;x<FX;x+=.6){line3(c,C,[x,STEP,Math.max(-6,C.E[2]-2)],[x,STEP,C.E[2]+16]);c.stroke();}
  // разметка
  c.fillStyle='rgba(200,200,190,.35)';for(let z=-40;z<140;z+=6){fill3(c,C,[[-3.55,.003,z],[-3.45,.003,z],[-3.45,.003,z+3],[-3.55,.003,z+3]],'rgba(205,205,195,.32)');}
  // лужи: темнее и ровнее
  for(const L of [[2.0,ENT-1.2,1.1,.7],[-.6,ENT+3,.9,1.8],[-.5,5,.7,2.4],[1.2,15,.8,.5],[-4,12,1.6,3]]){const y=L[0]>0?STEP+.002:.002,pts=[];for(let i=0;i<14;i++){const a=i/14*TAU,r=1+.18*Math.sin(a*3+L[1]);pts.push([L[0]+Math.cos(a)*L[2]*r,y,L[1]+Math.sin(a)*L[3]*r]);}
    fill3(c,C,pts,'rgba(10,12,20,.55)');}}
function lightsOnGround(c,C){// пятна света от фонарей и подъезда — на асфальт, тротуар и стены
  for(const L of LAMPS){const g=[L.p[0],.01,L.p[2]];pool(c,C,g,[1,0,0],[0,0,1],7.5,L.col,L.far?.16:.30);pool(c,C,[FX-.01,3.2,L.p[2]],[0,0,1],[0,1,0],7.5,L.col,L.far?0:.12);}
  pool(c,C,[2.6,STEP+.01,ENT],[1,0,0],[0,0,1],3.6,WARM,.42);
  c.save();if(path3(c,C,[[FX-.01,0,ENT-4],[FX-.01,0,ENT+4],[FX-.01,2.94,ENT+4],[FX-.01,2.94,ENT-4]])){c.clip();pool(c,C,[FX-.01,1.6,ENT],[0,0,1],[0,1,0],2.8,WARM,.5);}c.restore();
  // свет витрин и окон первого этажа на тротуар напротив
  pool(c,C,[-8.5,STEP+.01,19],[1,0,0],[0,0,1],3.2,[.15,1,.55],.12);pool(c,C,[-8.5,STEP+.01,35],[1,0,0],[0,0,1],3.6,[1,.85,.7],.12);}
function entrance(c,C){// подъезд: ниша, дверь со светом, ступени, козырёк, лампа, домофон, номер дома
  const z0=ENT-.9,z1=ENT+.9,xd=FX+.5;
  fill3(c,C,[[FX,0,z0],[xd,0,z0],[xd,2.75,z0],[FX,2.75,z0]],css([.09,.075,.07]));fill3(c,C,[[FX,0,z1],[xd,0,z1],[xd,2.75,z1],[FX,2.75,z1]],css([.11,.09,.08]));
  fill3(c,C,[[FX,2.75,z0],[FX,2.75,z1],[xd,2.75,z1],[xd,2.75,z0]],css([.07,.06,.06]));
  // дверь: две створки, стекло со светом лестницы
  for(const [a,b] of [[z0+.05,ENT-.02],[ENT+.02,z1-.05]]){fill3(c,C,[[xd,.32,a],[xd,.32,b],[xd,2.62,b],[xd,2.62,a]],css([.2,.12,.07]));
    const S=path3(c,C,[[xd-.01,1.35,a+.1],[xd-.01,1.35,b-.1],[xd-.01,2.45,b-.1],[xd-.01,2.45,a+.1]]);if(S){const t=P(C,[xd,2.45,a]),bt=P(C,[xd,1.35,a]);c.fillStyle=lg(c,0,t[1],0,bt[1],[[0,css([1,.82,.55])],[1,css([.78,.5,.26])]]);c.fill();
      c.strokeStyle='rgba(40,25,15,.8)';c.lineWidth=Math.max(1,kpx(C,[xd,2,a])*.025);for(const y of [1.72,2.1]){line3(c,C,[xd-.02,y,a+.1],[xd-.02,y,b-.1]);c.stroke();}}
    fill3(c,C,[[xd-.02,1.05,b-.14],[xd-.02,1.05,b-.1],[xd-.02,1.25,b-.1],[xd-.02,1.25,b-.14]],css([.75,.7,.62]));}
  // ступени
  fill3(c,C,[[3.2,STEP,z0-.3],[3.2,.3,z0-.3],[3.2,.3,z1+.3],[3.2,STEP,z1+.3]],css([.3,.29,.28]));fill3(c,C,[[3.2,.3,z0-.3],[FX,.3,z0-.3],[FX,.3,z1+.3],[3.2,.3,z1+.3]],css([.42,.4,.38]));
  fill3(c,C,[[3.6,.3,z0-.2],[3.6,.45,z0-.2],[3.6,.45,z1+.2],[3.6,.3,z1+.2]],css([.32,.31,.3]));fill3(c,C,[[3.6,.45,z0-.2],[xd,.45,z0-.2],[xd,.45,z1+.2],[3.6,.45,z1+.2]],css([.46,.44,.41]));
  pool(c,C,[3.5,.46,ENT],[1,0,0],[0,0,1],1.6,WARM,.45);
  // домофон и табличка с номером дома
  fill3(c,C,[[FX-.01,1.3,z1+.25],[FX-.01,1.3,z1+.45],[FX-.01,1.62,z1+.45],[FX-.01,1.62,z1+.25]],css([.18,.18,.2]));
  const ld=P(C,[FX-.02,1.56,z1+.35]);if(ld[2]>NEAR)glow(c,ld[0],ld[1],Math.max(4,kpx(C,[FX,1.5,z1])*.06),[1,.2,.2],.9);
  const a=P(C,[FX-.02,3.75,ENT+2.1]),b=P(C,[FX-.02,3.75,ENT+2.9]),d=P(C,[FX-.02,3.35,ENT+2.1]);
  const ux=b[0]-a[0],uy=b[1]-a[1],vx=d[0]-a[0],vy=d[1]-a[1],sn=Math.abs(ux*vy-uy*vx)/(Math.hypot(ux,uy)*Math.hypot(vx,vy)||1);
  if(a[2]>NEAR&&b[2]>NEAR&&d[2]>NEAR&&sn>.45){c.save();c.setTransform((b[0]-a[0])/200,(b[1]-a[1])/200,(d[0]-a[0])/100,(d[1]-a[1])/100,a[0],a[1]);c.fillStyle='#1d4f9a';c.fillRect(0,0,200,100);c.strokeStyle='#e9eef7';c.lineWidth=6;c.strokeRect(6,6,188,88);
    c.font='800 62px Mont';c.fillStyle='#f2f5fa';c.textAlign='center';c.textBaseline='middle';c.fillText('12',100,54);c.restore();}
  // козырёк: низ светится от лампы
  const y0=2.95,y1=3.17,xa=2.55,za=ENT-1.55,zb=ENT+1.55;
  if(C.E[1]<y0){const S=path3(c,C,[[xa,y0,za],[FX,y0,za],[FX,y0,zb],[xa,y0,zb]]);if(S){c.fillStyle=css([.24,.2,.17]);c.fill();c.save();c.clip();pool(c,C,[3.3,y0-.01,ENT],[1,0,0],[0,0,1],1.6,WARM,.8);c.restore();}}
  else fill3(c,C,[[xa,y1,za],[FX,y1,za],[FX,y1,zb],[xa,y1,zb]],css([.14,.14,.16]));
  fill3(c,C,[[xa,y0,za],[xa,y0,zb],[xa,y1,zb],[xa,y1,za]],css([.3,.28,.27]));
  if(vis(C,[xa,y0,za],[0,0,-1]))fill3(c,C,[[xa,y0,za],[FX,y0,za],[FX,y1,za],[xa,y1,za]],css([.2,.19,.19]));
  if(vis(C,[xa,y0,zb],[0,0,1]))fill3(c,C,[[xa,y0,zb],[FX,y0,zb],[FX,y1,zb],[xa,y1,zb]],css([.2,.19,.19]));
  c.strokeStyle='rgba(170,175,185,.55)';c.lineWidth=Math.max(1,kpx(C,[xa,y1,ENT])*.02);line3(c,C,[xa-.01,y1,za],[xa-.01,y1,zb]);c.stroke();
  // светильник
  const L=P(C,ELAMP);if(L[2]>NEAR){const k=C.f/L[2];c.fillStyle=css([1,.95,.85]);ell(c,L[0],L[1],k*.12,k*.05);c.fill();}}
function lamps(c,C,list){for(const L of list){const q=tc(C,L.base);if(q[2]<NEAR&&tc(C,L.p)[2]<NEAR)continue;const top=[L.base[0],L.p[1]+.2,L.base[2]];
    const k0=kpx(C,L.base)||kpx(C,top);c.strokeStyle=css(fogc([.09,.09,.1],q[2]));c.lineCap='round';c.lineWidth=Math.max(1.2,k0*.13);if(line3(c,C,L.base,top))c.stroke();
    c.lineWidth=Math.max(1,k0*.07);if(line3(c,C,top,[L.p[0],top[1],L.p[2]]))c.stroke();
    const h=P(C,L.p);if(h[2]>NEAR){const k=C.f/h[2];c.fillStyle=css(fogc([.12,.12,.13],h[2]));rr(c,h[0]-k*.32,h[1]-k*.12,k*.64,k*.16,k*.05);c.fill();
      c.fillStyle=css(mix(L.col,[1,1,1],.5));ell(c,h[0],h[1]+k*.05,k*.26,k*.05);c.fill();}}}
function cones(c,C){c.save();c.globalCompositeOperation='screen';for(const L of LAMPS.concat([{p:ELAMP,col:WARM,e:1}])){const h=P(C,L.p);if(h[2]<NEAR)continue;const R=L.e?1.4:3.8,gy=L.e?.3:0;
    const pts=[];for(let i=0;i<=16;i++){const a=i/16*Math.PI;pts.push(P(C,[L.p[0]+Math.cos(a)*R,gy,L.p[2]+Math.sin(a)*R*(i<8?1:1)]));}
    const l=P(C,[L.p[0],gy,L.p[2]-R]),r=P(C,[L.p[0],gy,L.p[2]+R]),fr=P(C,[L.p[0]-R,gy,L.p[2]]),bk=P(C,[L.p[0]+R,gy,L.p[2]]);
    const ps=[l,fr,r,bk].filter(p=>p[2]>NEAR);if(ps.length<2)continue;let mn=ps.reduce((a,b)=>a[0]<b[0]?a:b),mx=ps.reduce((a,b)=>a[0]>b[0]?a:b);
    const g=c.createLinearGradient(h[0],h[1],h[0],Math.max(mn[1],mx[1]));g.addColorStop(0,css(L.col,L.e?.22:.13));g.addColorStop(1,css(L.col,0));c.fillStyle=g;
    c.beginPath();c.moveTo(h[0]-2,h[1]);c.lineTo(h[0]+2,h[1]);c.lineTo(mx[0],mx[1]);c.lineTo(mn[0],mn[1]);c.closePath();c.fill();}c.restore();}
function glows(c,C){for(const L of LAMPS){const h=P(C,L.p);if(h[2]<NEAR)continue;const k=C.f/h[2];glow(c,h[0],h[1]+k*.06,k*1.1+6,L.col,.85);glow(c,h[0],h[1],k*3.2+20,L.col,.12);}
  const e=P(C,ELAMP);if(e[2]>NEAR){const k=C.f/e[2];glow(c,e[0],e[1],k*.6+5,WARM,.95);glow(c,e[0],e[1],k*2.6+20,WARM,.2);}}
/* отражения огней в мокром асфальте — отдельным слоем, размыты и только на земле */
const RL=mk(W,H),RX=RL.getContext('2d');
function reflections(c,C,extra){reset(RX);RX.clearRect(0,0,W,H);RX.globalCompositeOperation='lighter';
  const streak=(p,rgb,I,wid)=>{const a=P(C,[p[0],0,p[2]]),m=P(C,[p[0],-p[1],p[2]]);if(a[2]<NEAR||m[2]<NEAR)return;const k=C.f/a[2],w=Math.max(3,k*wid),len=Math.max(8,(m[1]-a[1])*1.25),cy=a[1]+len*.55;
    RX.save();RX.setTransform(w/2,0,0,len/2,m[0],cy);const g=RX.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,css(rgb,I));g.addColorStop(.45,css(rgb,I*.45));g.addColorStop(1,css(rgb,0));RX.fillStyle=g;RX.fillRect(-1,-1,2,2);RX.restore();
    RX.fillStyle=css(rgb,I*.6);for(let j=0;j<4;j++){const yy=a[1]+len*(.2+.18*j)+hsh(p[2]+j)*6,ww=w*(.9+hsh(j*3+p[0])*.8);RX.fillRect(m[0]-ww/2,yy,ww,Math.max(1,len*.012));}};
  for(const L of LAMPS)streak(L.p,L.col,L.far?.35:.55,.9);streak(ELAMP,WARM,.65,.7);
  for(let b=-6;b<20;b++){for(const side of [0,1]){const zc=b*3.6+1.8,st=winState(side,0,b);if(!st)continue;const x=side?-10:FX,y=side?2.2:5.5;streak([x,y,zc],st===1?[1,.7,.4]:[.5,.6,1],.18,1.1);}}
  streak([-9.98,3.3,19],[.15,1,.55],.35,2.4);streak([-9.98,3.3,35],[1,.3,.25],.3,3);
  for(const e of extra||[])streak(e.p,e.col,e.I,e.w);
  c.save();c.beginPath();for(const pts of [[[-10,STEP,-40],[FX,STEP,-40],[FX,STEP,140],[-10,STEP,140]]]){const S=pts.map(p=>P(C,p));}
  const gr=path3(c,C,[[-10,0,-40],[FX,0,-40],[FX,0,140],[-10,0,140]]);if(gr){c.clip();c.filter='blur(4px)';c.globalCompositeOperation='screen';c.drawImage(RL,0,0);}c.restore();}
function rainFX(c,C,t,o){o=o||{};const n=o.n||420,hot=[];for(const L of LAMPS.concat([{p:ELAMP,col:WARM}])){const h=P(C,L.p);if(h[2]>NEAR)hot.push([h[0],h[1]+C.f/h[2]*3,C.f/h[2]*5+60,L.col]);}
  c.save();c.lineCap='round';for(let i=0;i<n;i++){const r1=hsh(i*3.1+7),r2=hsh(i*7.7+3),r3=hsh(i*1.3+9),sp=2300*(.7+.6*r3),y=((r2*(H+300)+t*sp)%(H+300))-150,x=((r1*(W+200)+y*.12)%(W+200))-100;
    let a=.07+.06*r3,col=[.75,.8,.9];for(const h of hot){const d=Math.hypot(x-h[0],y-h[1]);if(d<h[2]){const f=1-d/h[2];a+=.4*f*f;col=mix(col,h[3],f);}}
    const L=(o.L||46)*(.6+r3*.8);c.strokeStyle=css(col,Math.min(.7,a));c.lineWidth=(o.w||1.6)*(.6+r3*.8);c.beginPath();c.moveTo(x,y);c.lineTo(x+L*.12,y+L);c.stroke();}c.restore();}
function splashes(c,C,t){c.save();for(let i=0;i<160;i++){const x=(hsh(i*2.7)*11)-7,z=C.E[2]+hsh(i*4.1)*14-2,ph=(t*1.7+hsh(i*9.3))%1,y=x>0?STEP:0;const p=P(C,[x,y,z]);if(p[2]<NEAR)continue;const k=C.f/p[2];
    c.strokeStyle=`rgba(200,210,230,${.35*(1-ph)})`;c.lineWidth=Math.max(.8,k*.008);c.beginPath();c.ellipse(p[0],p[1],k*.06*ph+1,k*.02*ph+.5,0,0,TAU);c.stroke();}c.restore();}
/* ================= машины (одна сетка для всех) ================= */
function carMesh(o){const L=o.hatch?2.1:2.35,Wd=.92,top=o.hatch?1.5:1.43,cz0=o.hatch?-1.75:-1.25,cz1=o.hatch?.85:1.0,rz0=o.hatch?-1.6:-.78,rz1=o.hatch?.35:.42;
  const v={};const F=[];const q=(pts,n,kind)=>F.push({pts,n,kind});
  // кузов
  q([[-Wd,.32,-L],[-Wd,.32,L],[-Wd,.98,L-.08],[-Wd,1.0,-L+.1]],[-1,0,0],'side');q([[Wd,.32,L],[Wd,.32,-L],[Wd,1.0,-L+.1],[Wd,.98,L-.08]],[1,0,0],'side');
  q([[-Wd,.32,L],[Wd,.32,L],[Wd,.86,L],[-Wd,.86,L]],[0,0,1],'front');q([[Wd,.32,-L],[-Wd,.32,-L],[-Wd,.95,-L],[Wd,.95,-L]],[0,0,-1],'rear');
  q([[-Wd,.98,L-.08],[Wd,.98,L-.08],[Wd*.9,.94,cz1],[-Wd*.9,.94,cz1]],[0,1,.15],'hood');q([[-Wd,.86,L],[Wd,.86,L],[Wd,.98,L-.08],[-Wd,.98,L-.08]],[0,.6,.8],'hood');
  q([[Wd,.95,-L],[-Wd,.95,-L],[-Wd,1.0,-L+.1],[Wd,1.0,-L+.1]],[0,.7,-.7],'trunk');q([[-Wd,1.0,-L+.1],[Wd,1.0,-L+.1],[Wd*.92,.97,cz0],[-Wd*.92,.97,cz0]],[0,1,-.05],'trunk');
  // салон
  const ww=.8,wt=.68;q([[-ww,.96,cz0],[-ww,.96,cz1],[-wt,top,rz1],[-wt,top,rz0]],[-1,.25,0],'glassS');q([[ww,.96,cz1],[ww,.96,cz0],[wt,top,rz0],[wt,top,rz1]],[1,.25,0],'glassS');
  q([[-ww,.96,cz1],[ww,.96,cz1],[wt,top,rz1],[-wt,top,rz1]],[0,.55,.85],'glassF');q([[ww,.96,cz0],[-ww,.96,cz0],[-wt,top,rz0],[wt,top,rz0]],[0,.55,-.85],'glassR');
  q([[-wt,top,rz0],[wt,top,rz0],[wt,top,rz1],[-wt,top,rz1]],[0,1,0],'roof');
  return {F,L,Wd,cz0,cz1,top};}
const MESH={sed:carMesh({}),hat:carMesh({hatch:1})};
function carTo(p,car){const a=(car.yaw||0)*DG,ca=Math.cos(a),sa=Math.sin(a);return [car.x+p[0]*ca+p[2]*sa,p[1],car.z-p[0]*sa+p[2]*ca];}
function carDraw(c,C,car){const M=car.hatch?MESH.hat:MESH.sed,a=(car.yaw||0)*DG,ca=Math.cos(a),sa=Math.sin(a),rot=n=>[n[0]*ca+n[2]*sa,n[1],-n[0]*sa+n[2]*ca];
  const cc=car.c||[.05,.05,.06],ctr=carTo([0,.6,0],car),dz=Math.max(.5,tc(C,ctr)[2]);
  // тень под машиной
  c.save();const sh=path3(c,C,[carTo([-1.05,.005,-M.L-.1],car),carTo([1.05,.005,-M.L-.1],car),carTo([1.05,.005,M.L+.1],car),carTo([-1.05,.005,M.L+.1],car)]);if(sh){c.fillStyle='rgba(0,0,0,.55)';c.filter='blur(6px)';c.fill();}c.restore();
  const faces=M.F.map(f=>{const pts=f.pts.map(p=>carTo(p,car)),n=rot(f.n),cen=pts.reduce((s,p)=>[s[0]+p[0]/pts.length,s[1]+p[1]/pts.length,s[2]+p[2]/pts.length],[0,0,0]);return {pts,n,kind:f.kind,cen,d:tc(C,cen)[2]};})
    .filter(f=>vis(C,f.cen,f.n)).sort((a,b)=>b.d-a.d);
  // колёса (за кузовом — сначала)
  const wheel=(wx,wz)=>{const ce=carTo([wx,.33,wz],car),pts=[];for(let i=0;i<20;i++){const t=i/20*TAU;pts.push(carTo([wx,.33+Math.sin(t)*.33,wz+Math.cos(t)*.33],car));}
    if(path3(c,C,pts)){c.fillStyle='#050506';c.fill();}const pi=[];for(let i=0;i<16;i++){const t=i/16*TAU+(car.spin||0);pi.push(carTo([wx+Math.sign(wx)*.02,.33+Math.sin(t)*.19,wz+Math.cos(t)*.19],car));}if(path3(c,C,pi)){c.fillStyle=css(fogc([.28,.29,.31],dz));c.fill();}};
  for(const [wx,wz] of [[-.86,1.42],[.86,1.42],[-.86,-1.42],[.86,-1.42]]){const n=rot([Math.sign(wx),0,0]);if(vis(C,carTo([wx,.33,wz],car),n))wheel(wx,wz);}
  for(const f of faces){const S=path3(c,C,f.pts);if(!S)continue;let col;
    const up=Math.max(0,f.n[1]),sky=mix([.09,.1,.15],[.3,.28,.3],up);
    if(f.kind.startsWith('glass')){col=fogc(mix([.02,.025,.035],[.18,.2,.28],up*.6),dz);}else col=fogc(mix(mul(cc,.55),mix(cc,sky,.35),.4+up*.5),dz);
    let ny=1e9,fy=-1e9;for(const s of S){ny=Math.min(ny,s[1]);fy=Math.max(fy,s[1]);}
    c.fillStyle=lg(c,0,ny,0,fy,[[0,css(mul(col,1.25))],[1,css(mul(col,.75))]]);c.fill();
    if(f.kind==='side'||f.kind==='hood'||f.kind==='trunk'){c.save();c.clip();c.strokeStyle=css(fogc([.6,.55,.5],dz),.22);c.lineWidth=Math.max(1,C.f/dz*.02);// линия-блик по боковине
      if(f.kind==='side'){const s=Math.sign(f.pts[0][0]-car.x||1);const yy=.78;const a1=f.pts[0],a2=f.pts[1];line3(c,C,[a1[0],yy,a1[2]],[a2[0],yy,a2[2]]);c.stroke();}c.restore();}
    if(f.kind.startsWith('glass')){c.save();c.clip();c.globalCompositeOperation='screen';c.fillStyle=lg(c,S[0][0],ny,S[0][0]+60,fy,[[0,'rgba(120,130,160,.18)'],[.5,'rgba(120,130,160,0)'],[1,'rgba(120,130,160,.08)']]);c.fill();c.restore();}
    c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=1;c.stroke();}
  // фонари
  const tl=[[-.72,.82,-M.L-.01],[.72,.82,-M.L-.01]],hl=[[-.66,.72,M.L+.01],[.66,.72,M.L+.01]];
  if(vis(C,carTo([0,.8,-M.L],car),rot([0,0,-1])))for(const p of tl){const s=P(C,carTo(p,car));if(s[2]<NEAR)continue;const k=C.f/s[2];c.fillStyle=car.brake?'#ff2a24':'#8a1010';rr(c,s[0]-k*.13,s[1]-k*.05,k*.26,k*.1,k*.03);c.fill();
    if(car.lit)glow(c,s[0],s[1],k*(car.brake?.9:.5)+8,[1,.12,.08],car.brake?.8:.45);}
  if(car.lit&&vis(C,carTo([0,.7,M.L],car),rot([0,0,1])))for(const p of hl){const s=P(C,carTo(p,car));if(s[2]<NEAR)continue;const k=C.f/s[2];glow(c,s[0],s[1],k*.7+8,[1,.95,.85],.9);}}
/* ================= люди ================= */
/* человек в рост: (x,y) — ступни на экране, k — пикселей на метр. o.v — 'front' | 'back' | 'side'; o.t — поворот (−1…1), o.dir — для профиля (+1 вправо);
   o.lh/o.rh — кисти [x,y] в метрах от ступней (экранные оси, y вверх); o.who — 'vadim' | 'max'; o.mo — рот, o.ang — злость, o.look — взгляд; o.rim — сторона контрового света */
const PPL={vadim:{hair:[.78,.62,.36],hairD:[.45,.33,.18],jk:[.11,.13,.19],sh:[.86,.86,.84],tie:[.42,.08,.1],skin:[.78,.58,.47],coat:0},
  max:{hair:[.09,.07,.06],hairD:[.03,.025,.02],jk:[.07,.07,.08],sh:[.8,.8,.8],tie:[.1,.1,.12],skin:[.74,.55,.45],coat:1}};
function ik(S,Hh,l1,l2,bend){const dx=Hh[0]-S[0],dy=Hh[1]-S[1];let d=Math.hypot(dx,dy);d=Math.min(d,l1+l2-.001);const a=Math.atan2(dy,dx),b=Math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));
  const e=a+bend*b;return [S[0]+Math.cos(e)*l1,S[1]+Math.sin(e)*l1];}
function limb(c,pts,w0,w1,col,rim,rimCol){// трубка через точки (экран), толщина от w0 к w1
  const L=[],R=[];for(let i=0;i<pts.length;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,w=(w0+(w1-w0)*i/(pts.length-1))/2;L.push([pts[i][0]+nx*w,pts[i][1]+ny*w]);R.push([pts[i][0]-nx*w,pts[i][1]-ny*w]);}
  const sh=()=>{c.beginPath();c.moveTo(L[0][0],L[0][1]);for(const p of L.slice(1))c.lineTo(p[0],p[1]);const e=pts[pts.length-1];c.arc(e[0],e[1],w1/2,Math.atan2(L[L.length-1][1]-e[1],L[L.length-1][0]-e[0]),Math.atan2(R[R.length-1][1]-e[1],R[R.length-1][0]-e[0]),false);
    for(const p of R.slice().reverse())c.lineTo(p[0],p[1]);const s=pts[0];c.arc(s[0],s[1],w0/2,Math.atan2(R[0][1]-s[1],R[0][0]-s[0]),Math.atan2(L[0][1]-s[1],L[0][0]-s[0]),false);c.closePath();};
  if(rim){c.save();sh();c.fillStyle=rimCol;c.fill();c.translate(rim[0],rim[1]);sh();c.fillStyle=col;c.fill();c.restore();}else{sh();c.fillStyle=col;c.fill();}}
function headDraw(c,x,y,hp,o){// голова: (x,y) — середина, hp — высота головы в пикселях
  const P0=PPL[o.who],t=o.t||0,back=o.v==='back',side=o.v==='side',dir=o.dir||1,L=o.light||1,amb=o.amb||.55,rimS=o.rim===undefined?1:o.rim;
  const skin=mul(P0.skin,amb*L),skinD=mul(P0.skin,amb*L*.62),hair=mul(P0.hair,amb*L),hairD=mul(P0.hairD,amb*L),rimC=o.rimCol||[1,.83,.6];
  c.save();c.translate(x,y);const s=hp;c.scale(s,s);
  // шея
  c.fillStyle=css(skinD);c.beginPath();c.moveTo(-.13+t*.05,.32);c.lineTo(.13+t*.05,.32);c.lineTo(.15+t*.05,.62);c.lineTo(-.15+t*.05,.62);c.closePath();c.fill();
  if(side){// профиль (смотрит по dir)
    c.scale(dir,1);const prof=()=>{c.beginPath();c.moveTo(-.28,-.36);c.bezierCurveTo(-.1,-.56,.24,-.54,.31,-.26);c.lineTo(.33,-.12);c.lineTo(.42,.02);c.lineTo(.36,.06);c.lineTo(.36,.15);c.lineTo(.33,.19);c.lineTo(.34,.24);
      c.bezierCurveTo(.33,.36,.24,.42,.12,.42);c.bezierCurveTo(-.02,.42,-.16,.34,-.26,.22);c.bezierCurveTo(-.4,.08,-.42,-.2,-.28,-.36);c.closePath();};
    prof();c.fillStyle=css(skin);c.fill();c.save();prof();c.clip();c.fillStyle=css(skinD,.6);c.beginPath();c.ellipse(-.22,.05,.22,.4,0,0,TAU);c.fill();
    c.fillStyle=css(mul(skinD,.8),.55);c.beginPath();c.ellipse(.22,-.08,.05,.03,0,0,TAU);c.fill();c.restore();
    // ухо, глаз, бровь, рот
    c.fillStyle=css(skinD);c.beginPath();c.ellipse(-.05,-.02,.06,.1,0,0,TAU);c.fill();
    c.fillStyle='rgba(30,20,18,.9)';c.beginPath();c.ellipse(.22,-.1,.035,.022,0,0,TAU);c.fill();
    c.fillStyle=css(hairD);c.save();c.translate(.21,-.19);c.rotate(o.ang?.25:.05);c.fillRect(-.07,-.012,.13,.03);c.restore();
    c.strokeStyle='rgba(60,25,25,.8)';c.lineWidth=.018;c.beginPath();c.moveTo(.3,.2+(o.mo||0)*.03);c.lineTo(.36,.19);c.stroke();
    // волосы
    c.fillStyle=css(hair);c.beginPath();c.moveTo(-.33,.0);c.bezierCurveTo(-.42,-.3,-.18,-.58,.1,-.52);c.bezierCurveTo(.26,-.48,.34,-.36,.32,-.26);c.bezierCurveTo(.14,-.36,0,-.3,-.08,-.2);c.bezierCurveTo(-.12,-.1,-.18,-.02,-.33,.0);c.closePath();c.fill();
    c.strokeStyle=css(rimC,o.rimA===undefined?.75:o.rimA);c.lineWidth=.03;c.beginPath();c.moveTo(-.36,-.05);c.bezierCurveTo(-.42,-.3,-.2,-.56,.08,-.52);c.stroke();
    c.restore();return;}
  if(back){c.fillStyle=css(skinD);c.beginPath();c.ellipse(-.34,0,.06,.11,0,0,TAU);c.fill();c.beginPath();c.ellipse(.34,0,.06,.11,0,0,TAU);c.fill();
    c.fillStyle=css(hair);c.beginPath();c.ellipse(t*.04,-.08,.35,.43,0,0,TAU);c.fill();c.fillStyle=css(hairD,.7);c.beginPath();c.ellipse(t*.04,.12,.3,.2,0,0,Math.PI);c.fill();
    c.strokeStyle=css(rimC,o.rimA===undefined?.8:o.rimA);c.lineWidth=.035;c.beginPath();c.ellipse(t*.04,-.08,.35,.43,0,rimS>0?-1.2:Math.PI+.2,rimS>0?.3:Math.PI+1.6);c.stroke();c.restore();return;}
  // анфас / три четверти
  const fx=t*.16;const face=()=>{c.beginPath();c.moveTo(fx*.3,-.5);c.bezierCurveTo(.28-fx*.2,-.5,.36-Math.max(0,t)*.1,-.3,.35-Math.max(0,t)*.1,-.05);c.bezierCurveTo(.34-Math.max(0,t)*.1,.15,.28,.3,.12+fx,.43);
    c.bezierCurveTo(.06+fx,.48,-.06+fx,.48,-.12+fx,.43);c.bezierCurveTo(-.28,.3,-.34+Math.max(0,-t)*.1,.15,-.35+Math.max(0,-t)*.1,-.05);c.bezierCurveTo(-.36+Math.max(0,-t)*.1,-.3,-.28-fx*.2,-.5,fx*.3,-.5);c.closePath();};
  for(const sd of [-1,1]){if(sd*t>.55)continue;c.fillStyle=css(skinD);c.beginPath();c.ellipse(sd*(.35-(sd*t>0?t*sd*.1:0)),-.02,.055,.1,0,0,TAU);c.fill();}
  face();c.fillStyle=css(skin);c.fill();c.save();face();c.clip();
  // объём: тень уходит от света по виску и скуле, не полосой по носу
  const ls=o.lightSide||-1;c.filter=`blur(${.04*s}px)`;c.fillStyle=css(skinD,.85);c.beginPath();c.ellipse(-ls*.42+fx*.3,.02,.24,.6,0,0,TAU);c.fill();
  c.fillStyle=css(mul(skinD,.8),.55);c.beginPath();c.ellipse(fx,-.16,.32,.06,0,0,TAU);c.fill();c.beginPath();c.ellipse(fx,.47,.3,.1,0,0,TAU);c.fill();c.filter='none';c.restore();
  // глаза
  const ey=-.1;for(const sd of [-1,1]){const cx=fx+sd*.15*(1-sd*t*.25),w=.075*(1-sd*t*.35);if(w<.03)continue;
    c.fillStyle=hp>60?'rgba(196,186,176,.85)':'rgba(40,28,24,.8)';c.beginPath();c.ellipse(cx,ey,w*.9,.024,0,0,TAU);c.fill();
    if(hp>60){const lk=o.look||[0,0];c.fillStyle='#2a2320';c.beginPath();c.ellipse(cx+lk[0]*.03,ey+lk[1]*.012,.03,.028,0,0,TAU);c.fill();}
    c.strokeStyle='rgba(35,22,20,.95)';c.lineWidth=.022;c.beginPath();c.ellipse(cx,ey,w,.03,0,Math.PI*1.05,Math.PI*1.95);c.stroke();
    // бровь: внутренний край опущен от злости
    const ag=o.ang||0;c.fillStyle=css(o.who==='vadim'?mul(hairD,1.2):hairD);c.beginPath();c.moveTo(cx+sd*w*1.15,ey-.085);c.quadraticCurveTo(cx,ey-.12+ag*.01,cx-sd*w*.9,ey-.085+ag*.045);c.lineTo(cx-sd*w*.9,ey-.06+ag*.045);c.quadraticCurveTo(cx,ey-.095,cx+sd*w*1.15,ey-.065);c.closePath();c.fill();}
  // нос и рот
  c.fillStyle=css(skinD,.8);c.beginPath();c.moveTo(fx+.01,-.06);c.quadraticCurveTo(fx+.06+t*.04,.07,fx+.05+t*.03,.12);c.lineTo(fx-.04+t*.03,.13);c.quadraticCurveTo(fx-.01,.1,fx+.01,-.06);c.closePath();c.fill();
  const mo=o.mo||0;c.save();c.translate(fx*1.05,.25);if(mo>.08){c.fillStyle='#2a0f10';c.beginPath();c.ellipse(0,.02,.075+mo*.02,.02+mo*.06,0,0,TAU);c.fill();c.fillStyle='rgba(235,228,218,.9)';c.fillRect(-.055,-.015,.11,.022);}
  else{c.strokeStyle='rgba(70,30,28,.9)';c.lineWidth=.022;c.beginPath();c.moveTo(-.07,.005);c.quadraticCurveTo(0,-.012+(o.ang||0)*.02,.07,.005);c.stroke();}c.restore();
  // волосы
  if(o.who==='vadim'){c.fillStyle=css(hair);c.beginPath();c.moveTo(-.37,-.08);c.bezierCurveTo(-.42,-.42,-.18,-.62,.06,-.6);c.bezierCurveTo(.3,-.58,.42,-.38,.37,-.1);c.bezierCurveTo(.33,-.3,.22,-.4,.08,-.42);
      c.bezierCurveTo(-.06,-.34,-.2,-.42,-.28,-.3);c.bezierCurveTo(-.32,-.22,-.35,-.15,-.37,-.08);c.closePath();c.fill();c.fillStyle=css(hairD,.7);c.beginPath();c.moveTo(.12,-.56);c.bezierCurveTo(.3,-.5,.4,-.34,.37,-.1);c.bezierCurveTo(.33,-.3,.24,-.4,.1,-.43);c.closePath();c.fill();}
  else{c.fillStyle=css(hair);c.beginPath();c.moveTo(-.36,-.1);c.bezierCurveTo(-.4,-.44,-.16,-.6,.04,-.58);c.bezierCurveTo(.26,-.56,.4,-.42,.36,-.1);c.bezierCurveTo(.3,-.34,.14,-.42,0,-.42);c.bezierCurveTo(-.16,-.42,-.3,-.32,-.36,-.1);c.closePath();c.fill();}
  // контровой свет по краю головы
  c.strokeStyle=css(rimC,o.rimA===undefined?.85:o.rimA);c.lineWidth=.035;c.beginPath();if(rimS>0)c.ellipse(0,-.1,.37,.5,0,-1.35,.25);else c.ellipse(0,-.1,.37,.5,0,Math.PI-.25,Math.PI+1.35);c.stroke();
  c.restore();}
function hand(c,x,y,k,o){// кисть средним планом: o.a — направление пальцев (рад), o.pt — указательный вытянут, o.grip — кулак
  const P0=PPL[o.who],sk=mul(P0.skin,o.amb||.6),skD=mul(P0.skin,(o.amb||.6)*.65);c.save();c.translate(x,y);c.rotate(o.a||0);const u=k*.1;
  c.fillStyle=css(sk);c.beginPath();c.ellipse(0,0,u*.55,u*.45,0,0,TAU);c.fill();
  if(o.pt){c.beginPath();rr(c,u*.2,-u*.18,u*1.05,u*.3,u*.15);c.fill();c.fillStyle=css(skD);for(let i=0;i<3;i++){rr(c,u*.15,-u*.02+i*u*.14,u*.42,u*.16,u*.08);c.fill();}c.fillStyle=css(sk);c.beginPath();c.ellipse(-u*.05,-u*.38,u*.32,u*.16,-.4,0,TAU);c.fill();}
  else{c.fillStyle=css(skD);for(let i=0;i<4;i++){rr(c,u*.25,-u*.32+i*u*.17,u*.42,u*.17,u*.08);c.fill();}c.fillStyle=css(sk);c.beginPath();c.ellipse(u*.05,-u*.38,u*.3,u*.15,-.2,0,TAU);c.fill();}
  c.restore();}
function person(c,x,y,k,o){const P0=PPL[o.who],v=o.v||'front',t=o.t||0,dir=o.dir||1,amb=o.amb||.55,rimS=o.rim===undefined?1:o.rim,rimC=o.rimCol||[1,.82,.58];
  const X=(lx)=>x+lx*k,Y=(ly)=>y-ly*k,jk=mul(P0.jk,amb),jkD=mul(P0.jk,amb*.6),tr=mul(P0.coat?[.06,.06,.07]:[.07,.08,.11],amb),rc=css(rimC,o.rimA===undefined?.8:o.rimA),rimOff=[-rimS*Math.max(1.5,k*.012),Math.max(1,k*.006)];
  const side=v==='side',back=v==='back',wf=side?.42:Math.sqrt(1-t*t*.55);
  // ноги
  const leg=(sx,ph)=>{const hip=[sx*.09*wf,.95],kn=[sx*.1*wf+(side?dir*.04:0)+(o.walk?Math.sin(o.walk+ph)*.1*(side?dir:0):0),.5],an=[sx*.11*wf+(o.walk?Math.sin(o.walk+ph)*.2*(side?dir:.05):0),.09];
    limb(c,[[X(hip[0]),Y(hip[1])],[X(kn[0]),Y(kn[1])],[X(an[0]),Y(an[1])]],k*.17,k*.11,css(tr),rimOff,rc);
    c.fillStyle='#070707';c.beginPath();if(side)c.ellipse(X(an[0]+dir*.07),Y(.04),k*.15,k*.05,0,0,TAU);else c.ellipse(X(an[0]),Y(.035),k*.07,k*.045,0,0,TAU);c.fill();};
  leg(-1,0);leg(1,Math.PI);
  // руки: плечо → локоть → кисть
  const shY=1.45,arm=(sx,hp,bend,front)=>{const S=[sx*.2*wf+(side?dir*-.02:0),shY],Hh=hp||[sx*.24*wf,.88];const E=ik(S,Hh,.3,.29,bend);
    limb(c,[[X(S[0]),Y(S[1])],[X(E[0]),Y(E[1])],[X(Hh[0]),Y(Hh[1])]],k*.13,k*.095,css(front?jk:jkD),rimOff,rc);
    c.fillStyle=css(mul(P0.sh,amb));c.beginPath();c.arc(X(Hh[0]),Y(Hh[1]),k*.045,0,TAU);c.fill();return [E,Hh];};
  const farArm=side?(o.farH||null):null;
  if(side)arm(-dir,o.farH,dir>0?1:-1,false);
  // туловище
  const tw=.22*wf,hemY=P0.coat?.5:.86,hw=(P0.coat?.25:.2)*wf;const body=()=>{c.beginPath();c.moveTo(X(-.07*wf),Y(1.55));c.quadraticCurveTo(X(-tw),Y(1.53),X(-tw-.02),Y(1.42));c.lineTo(X(-hw),Y(hemY));c.lineTo(X(hw),Y(hemY));c.lineTo(X(tw+.02),Y(1.42));c.quadraticCurveTo(X(tw),Y(1.53),X(.07*wf),Y(1.55));c.closePath();};
  c.save();body();c.fillStyle=rc;c.fill();c.translate(rimOff[0],rimOff[1]);body();c.fillStyle=lg(c,X(-tw),0,X(tw),0,[[0,css(mul(jk,rimS<0?1.3:.85))],[1,css(mul(jk,rimS>0?1.3:.85))]]);c.fill();c.restore();
  if(!back&&!side){// рубашка, галстук, лацканы
    const cx=X(t*.06);c.fillStyle=css(mul(P0.sh,amb*.95));c.beginPath();c.moveTo(cx-k*.07,Y(1.55));c.lineTo(cx+k*.07,Y(1.55));c.lineTo(cx+k*(P0.coat?.05:.06),Y(P0.coat?1.25:1.05));c.lineTo(cx-k*(P0.coat?.05:.06),Y(P0.coat?1.25:1.05));c.closePath();c.fill();
    c.fillStyle=css(mul(P0.tie,amb));c.beginPath();c.moveTo(cx-k*.018,Y(1.5));c.lineTo(cx+k*.022,Y(1.5));c.lineTo(cx+k*.03,Y(1.12));c.lineTo(cx+k*.004,Y(1.08));c.lineTo(cx-k*.022,Y(1.12));c.closePath();c.fill();
    c.fillStyle=css(jkD);for(const sd of [-1,1]){c.beginPath();c.moveTo(cx+sd*k*.07,Y(1.55));c.lineTo(cx+sd*k*.13,Y(1.43));c.lineTo(cx+sd*k*.06,Y(1.1));c.lineTo(cx+sd*k*.035,Y(1.24));c.closePath();c.fill();}}
  // голова
  const hx=side?dir*.02:t*.05,hy=1.69;headDraw(c,X(hx),Y(hy),k*.235,{who:o.who,v,t:back?t:t,dir,mo:o.mo,ang:o.ang,look:o.look,amb,rim:rimS,rimCol:rimC,lightSide:o.lightSide});
  // руки спереди
  const R=arm(side?dir:1,o.rh,o.rbend===undefined?1:o.rbend,true),Lh=side?null:arm(-1,o.lh,o.lbend===undefined?-1:o.lbend,true);
  if(o.rHand)hand(c,X(R[1][0]),Y(R[1][1]),k,Object.assign({who:o.who,amb},o.rHand));
  return {rh:R?[X(R[1][0]),Y(R[1][1])]:null,lh:Lh?[X(Lh[1][0]),Y(Lh[1][1])]:null};}
/* сумка (экран): (x,y) — середина, len — длина, dia — толщина, a — наклон, o.open — молния приоткрыта, видны пачки */
function bag(c,x,y,len,dia,a,o){o=o||{};c.save();c.translate(x,y);c.rotate(a||0);const L=len/2,R=dia/2;
  if(o.shadow!==false){c.save();c.filter=`blur(${dia*.12}px)`;c.fillStyle='rgba(0,0,0,.55)';c.beginPath();c.ellipse(0,R*.95,L*1.02,R*.28,0,0,TAU);c.fill();c.restore();}
  const body=()=>{c.beginPath();c.moveTo(-L+R*.55,-R);c.lineTo(L-R*.55,-R);c.bezierCurveTo(L+R*.15,-R,L+R*.15,R,L-R*.55,R);c.lineTo(-L+R*.55,R);c.bezierCurveTo(-L-R*.15,R,-L-R*.15,-R,-L+R*.55,-R);c.closePath();};
  body();c.fillStyle=lg(c,0,-R,0,R,[[0,'#2f333b'],[.35,'#1b1e24'],[1,'#07080a']]);c.fill();
  c.save();body();c.clip();c.strokeStyle='rgba(255,255,255,.035)';c.lineWidth=Math.max(1,dia*.012);for(let i=-12;i<13;i++){c.beginPath();c.moveTo(i*L/11,-R);c.quadraticCurveTo(i*L/11+R*.12,0,i*L/11,R);c.stroke();}
  c.fillStyle=lg(c,0,-R,0,-R*.2,[[0,css(o.rimCol||[1,.8,.55],.35)],[1,'rgba(0,0,0,0)']]);c.fillRect(-L*1.2,-R,L*2.4,R*.8);c.restore();
  for(const sd of [-1,1]){c.fillStyle='#0c0d10';c.beginPath();c.ellipse(sd*(L-R*.18),0,R*.32,R*.92,0,0,TAU);c.fill();c.strokeStyle='rgba(120,125,135,.35)';c.lineWidth=Math.max(1,dia*.015);c.stroke();}
  // молния; приоткрыта посередине — внутри пачки долларов
  const zy=-R*.86;if(o.open){c.fillStyle='#08090b';c.beginPath();c.ellipse(-L*.05,zy+R*.05,L*.28,R*.17,0,0,TAU);c.fill();c.save();c.beginPath();c.ellipse(-L*.05,zy+R*.05,L*.27,R*.15,0,0,TAU);c.clip();
    for(let i=0;i<6;i++){const bx=-L*.3+i*L*.105,by=zy+R*.02+(i%2)*R*.05;c.fillStyle=lg(c,bx,by-R*.1,bx,by+R*.1,[[0,'#9fb08f'],[1,'#56634d']]);c.fillRect(bx,by-R*.12,L*.095,R*.3);c.fillStyle='#e8e0c8';c.fillRect(bx+L*.03,by-R*.12,L*.025,R*.3);}c.restore();}
  c.strokeStyle='#3d424c';c.lineWidth=Math.max(2,dia*.05);c.beginPath();c.moveTo(-L*.7,zy);c.lineTo(L*.7,zy);c.stroke();c.strokeStyle='rgba(200,205,215,.45)';c.lineWidth=Math.max(1,dia*.015);c.setLineDash([dia*.02,dia*.025]);c.stroke();c.setLineDash([]);
  const zx=o.open?L*.26:L*.45;c.fillStyle=lg(c,zx-dia*.04,0,zx+dia*.04,0,[[0,'#7f848d'],[.5,'#e5e8ee'],[1,'#6e737c']]);rr(c,zx-dia*.035,zy-dia*.02,dia*.07,dia*.16,dia*.02);c.fill();
  if(o.handles!==false){c.strokeStyle='#0a0b0d';c.lineWidth=dia*.13;c.lineCap='round';for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*L*.36,-R*.9);c.bezierCurveTo(sd*L*.34,-R*2.1,-sd*L*.02,-R*2.15,-sd*L*.08,-R*.9);c.stroke();}}
  c.restore();}
/* ================= салон машины (в осях машины: x вправо, y вверх, z вперёд) ================= */
const CAR={x:-1.22,z:8.35,yaw:0};
function inC(p,car){return carTo(p,car||CAR);}
function cabin(c,C,car,o){o=o||{};const q=(pts,col)=>fill3(c,C,pts.map(p=>inC(p,car)),col);const D=[.035,.035,.04],D2=[.06,.058,.06];
  const parts=[];const add=(pts,col,n)=>{const w=pts.map(p=>inC(p,car));const cen=w.reduce((s,p)=>[s[0]+p[0]/w.length,s[1]+p[1]/w.length,s[2]+p[2]/w.length],[0,0,0]);parts.push({w,col,d:tc(C,cen)[2],n});};
  // крыша, стойки, двери, приборная панель
  add([[-.78,1.36,-1.45],[.78,1.36,-1.45],[.78,1.36,1.0],[-.78,1.36,1.0]],([.09,.09,.1]));
  for(const sx of [-1,1]){add([[sx*.79,.25,-1.3],[sx*.79,.25,1.0],[sx*.79,.96,1.0],[sx*.79,.96,-1.3]],D2);
    add([[sx*.79,.96,-.06],[sx*.79,.96,.06],[sx*.74,1.36,.06],[sx*.74,1.36,-.06]],D);      // стойка B
    add([[sx*.79,.96,.98],[sx*.79,.96,1.08],[sx*.72,1.36,.42],[sx*.72,1.36,.32]],D);       // стойка A
    add([[sx*.79,.96,-1.0],[sx*.79,.96,-1.32],[sx*.73,1.36,-1.32],[sx*.74,1.36,-1.0]],D);}  // стойка C
  add([[-.78,.72,.95],[.78,.72,.95],[.78,.98,1.02],[-.78,.98,1.02]],([.05,.05,.055]));add([[-.78,.98,1.02],[.78,.98,1.02],[.78,1.0,1.3],[-.78,1.0,1.3]],([.04,.04,.045]));
  add([[-.78,.25,.95],[.78,.25,.95],[.78,.72,.95],[-.78,.72,.95]],([.03,.03,.035]));
  add([[-.78,.98,-1.32],[.78,.98,-1.32],[.78,1.0,-1.6],[-.78,1.0,-1.6]],([.05,.05,.055]));    // полка у заднего стекла
  // сиденья
  const seat=(sx,z0,z1,top,wd,hz)=>{add([[sx-wd,.3,z0],[sx+wd,.3,z0],[sx+wd,.52,z0],[sx-wd,.52,z0]],([.05,.045,.045]));add([[sx-wd,.52,z0],[sx+wd,.52,z0],[sx+wd,.52,z1],[sx-wd,.52,z1]],([.075,.068,.066]));
    add([[sx-wd,.52,z0],[sx+wd,.52,z0],[sx+wd,top,z0-.2],[sx-wd,top,z0-.2]],([.065,.06,.058]));add([[sx-wd,.52,z0-.12],[sx+wd,.52,z0-.12],[sx+wd,top,z0-.32],[sx-wd,top,z0-.32]],([.04,.037,.036]));
    if(hz)add([[sx-.13,top+.03,z0-.24],[sx+.13,top+.03,z0-.24],[sx+.13,top+.22,z0-.26],[sx-.13,top+.22,z0-.26]],([.06,.055,.055]));};
  seat(-.38,.05,.55,1.12,.25,1);seat(.38,.05,.55,1.12,.25,1);
  add([[-.68,.3,-.95],[.68,.3,-.95],[.68,.5,-.95],[-.68,.5,-.95]],([.05,.045,.045]));add([[-.68,.5,-.95],[.68,.5,-.95],[.68,.5,-.42],[-.68,.5,-.42]],([.08,.072,.07]));
  add([[-.68,.5,-.97],[.68,.5,-.97],[.68,1.0,-1.15],[-.68,1.0,-1.15]],([.07,.064,.062]));
  for(const sx of [-.45,.45])add([[sx-.12,1.0,-1.14],[sx+.12,1.0,-1.14],[sx+.12,1.17,-1.18],[sx-.12,1.17,-1.18]],([.065,.06,.058]));
  add([[-.1,.25,.0],[.1,.25,.0],[.1,.55,.0],[-.1,.55,.0]],([.04,.04,.045]));add([[-.1,.55,0],[.1,.55,0],[.1,.62,.9],[-.1,.62,.9]],([.06,.06,.065]));
  parts.sort((a,b)=>b.d-a.d);for(const p of parts){const S=path3(c,C,p.w);if(!S)continue;let ny=1e9,fy=-1e9;for(const s of S){ny=Math.min(ny,s[1]);fy=Math.max(fy,s[1]);}const col=Array.isArray(p.col)?p.col:[.05,.05,.05];c.fillStyle=lg(c,0,ny,0,fy,[[0,css(mul(col,2.4))],[1,css(mul(col,1.15))]]);c.fill();c.strokeStyle='rgba(255,230,200,.06)';c.lineWidth=1.2;c.stroke();}
  return parts;}
/* ================= субтитры ================= */
const SUB=[
 [0.30,1.50,'В сумке на заднем сиденье —',[]],[1.50,2.60,'деньги, которые ждёт',['деньги,']],[2.60,4.10,'твой лучший друг.',['лучший','друг.']],
 [4.45,6.00,'Месяц назад ты сам',['сам']],[6.00,7.45,'позвал его в дело.',['в','дело.']],
 [7.75,9.00,'Теперь он ждёт',[]],[9.00,10.45,'у подъезда',['подъезда']],
 [10.75,12.20,'и кричит, что это ты',['кричит,']],[12.20,13.40,'его втянул,',['втянул,']],[13.40,15.05,'что вы с Мишей заодно.',['заодно.']],
 [15.35,17.95,'Ты молча встряхиваешь сумкой.',['молча']],
 [18.30,19.65,'И посреди его крика',[]],[19.65,21.45,'решаешь: не сейчас.',['не','сейчас.']],
 [21.75,23.10,'Уже отъезжая, бросаешь:',[]],[23.10,25.45,'«Получишь завтра. Помучайся».',['«Помучайся».'],1],
 [25.85,27.40,'Ты ещё не знаешь,',[]],[27.40,29.90,'что это ваш последний разговор.',['последний']]];
function subLines(c,ws,maxW){const sp=c.measureText(' ').width,wd=ws.map(w=>c.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);
  if(tot<=maxW)return [[0,ws.length]];let best=1,bd=1e9;for(let k=1;k<ws.length;k++){const a=wd.slice(0,k).reduce((x,y)=>x+y,0)+sp*(k-1),b=tot-a-sp,d=Math.max(a,b);if(d<bd){bd=d;best=k;}}return [[0,best],[best,ws.length]];}
function subs(c,t){const S=SUB.filter(s=>t>=s[0]-.03&&t<s[1]+.12).pop();if(!S)return;const lt=t-S[0],dur=S[1]-S[0],ws=S[2].split(' '),n=ws.length,sc0=1+.06*Math.exp(-lt*18),fs=70,lh=fs*1.12;
  c.save();c.font=(S[4]?'italic 800 ':'900 ')+fs+'px Mont';c.textBaseline='middle';const LN=subLines(c,ws,900),sp=c.measureText(' ').width;c.translate(540,1500);c.scale(sc0,sc0);
  LN.forEach(([a,b],li)=>{const part=ws.slice(a,b),w=part.reduce((x,y)=>x+c.measureText(y).width,0)+sp*(part.length-1);let x=-w/2;const y=(li-(LN.length-1)/2)*lh;
    part.forEach((wd,j)=>{const idx=a+j,on=lt>=dur*(idx/n)-.02,ww=c.measureText(wd).width;c.lineJoin='round';c.lineWidth=10;c.strokeStyle='rgba(0,0,0,.55)';c.strokeText(wd,x,y);
      c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=18;c.fillStyle=!on?'rgba(205,210,218,.55)':S[3].includes(wd)?'#ffd23f':'#ffffff';c.fillText(wd,x,y);c.shadowBlur=0;x+=ww+sp;});});c.restore();}
/* ================= кадры ================= */
const OFF=mk(W,H),OX=OFF.getContext('2d'),TMP=mk(W,H),TX=TMP.getContext('2d');
function street(c,C,t,o){o=o||{};// весь мир улицы с камеры C; o.objs — люди/машины [{d, draw}]
  const hz=C.cy+C.f*Math.tan(C.pitch*DG*-1)*-1;c.fillStyle=lg(c,0,hz-1500,0,hz+40,[[0,'#08101f'],[.55,'#141c33'],[.85,'#2c2a44'],[1,'#4a3a4c']]);c.fillRect(0,0,W,H);
  // город за домами: силуэты и огоньки
  c.save();c.globalAlpha=.9;for(let i=0;i<40;i++){const a=hsh(i*5.3),p=P(C,[-40+a*120,0,60+hsh(i*2.1)*160]);if(p[2]<NEAR)continue;const k=C.f/p[2],hh=(10+hsh(i*7.7)*45)*k,ww=(8+hsh(i*3.3)*14)*k;
    c.fillStyle=css(fogc([.06,.065,.09],p[2]*.6));c.fillRect(p[0]-ww/2,p[1]-hh,ww,hh);}c.restore();
  bigWall(c,C,1);facadeWindows(c,C,1);shopFront(c,C);ground(c,C,t);bigWall(c,C,0);facadeWindows(c,C,0);lightsOnGround(c,C);entrance(c,C);
  reflections(c,C,o.refl);
  const objs=[];for(const L of LAMPS){const q=tc(C,L.base);objs.push({d:q[2],f:()=>lamps(c,C,[L])});}
  for(const pc of PARK){if(o.skipPark&&o.skipPark(pc))continue;const pp=Object.assign({lit:0},pc);objs.push({d:tc(C,[pc.x,.6,pc.z])[2],f:()=>carDraw(c,C,pp)});}
  for(const ob of o.objs||[])objs.push(ob);objs.sort((a,b)=>b.d-a.d);for(const ob of objs)if(ob.d>-1)ob.f();
  cones(c,C);glows(c,C);if(o.rain!==false){splashes(c,C,t);rainFX(c,C,t,o.rainO);}}
function grade(c,i,o){o=o||{};vig(c,o.vig||.55,.32);grain(c,i,.06);}
const SC={};
// 1 · сумка на заднем сиденье, машина едет (полосы света бегут по салону)
SC.seat=(c,lt,d,t)=>{const car={x:-1.8,z:40+lt*9,yaw:0};const C=CAM(inC([.02,1.05,.28],car),180,-24,760);
  street(c,C,t,{rain:false});c.save();c.filter='blur(7px)';c.drawImage(c.canvas,0,0);c.restore();
  // капли на заднем стекле
  const win=path3(c,C,[[-.72,1.0,-1.45],[.72,1.0,-1.45],[.66,1.32,-1.05],[-.66,1.32,-1.05]].map(p=>inC(p,car)));
  if(win){c.save();c.clip();for(let i=0;i<70;i++){const x=hsh(i*3.3)*W,y=hsh(i*5.1)*H,r=3+hsh(i*7.9)*7;c.fillStyle='rgba(200,215,240,.22)';ell(c,x,y,r*.8,r);c.fill();c.fillStyle='rgba(255,255,255,.4)';ell(c,x-r*.3,y-r*.3,r*.25,r*.3);c.fill();}c.restore();}
  cabin(c,C,car);
  // сумка на заднем сиденье — за пассажиром
  const b0=P(C,inC([.33,.67,-.66],car)),kk=C.f/b0[2];bag(c,b0[0],b0[1],kk*.62,kk*.34,-.03,{open:1});
  // ремень безопасности, пряжка
  c.strokeStyle='rgba(20,20,22,.9)';c.lineWidth=kk*.05;const s1=P(C,inC([.7,1.15,-1.05],car)),s2=P(C,inC([.2,.52,-.6],car));c.beginPath();c.moveTo(s1[0],s1[1]);c.lineTo(s2[0],s2[1]);c.stroke();
  // свет фонарей проходит по салону
  const pos=lt*1150;c.save();c.globalCompositeOperation='screen';for(let j=-2;j<4;j++){const x=W+300-((pos%900)+900)%900-j*900;c.save();c.translate(x,0);c.transform(1,0,-.5,1,0,0);
    c.fillStyle=lg(c,-170,0,170,0,[[0,'rgba(255,190,120,0)'],[.5,'rgba(255,190,120,.16)'],[1,'rgba(255,190,120,0)']]);c.fillRect(-170,0,340,H);c.restore();}c.restore();};
// 2 · телефон на пассажирском сиденье: «Есть дело. Вложимся по триста?»
const PH=mk(560,1150),PHX=PH.getContext('2d');
function phoneScreen(u){const c=PHX,w=560,h=1150;reset(c);c.fillStyle='#f3f4f7';c.fillRect(0,0,w,h);c.fillStyle='#e4e6eb';c.fillRect(0,0,w,110);
  c.font='800 38px Mont';c.fillStyle='#1d2027';c.textAlign='center';c.textBaseline='middle';c.fillText('Вадим',w/2,64);c.fillStyle='#2f7bf5';c.font='700 30px Mont';c.textAlign='left';c.fillText('‹',24,64);
  const bub=(k,right,lines,bg,fg,y)=>{const a=E.outC(inv(k,k+.1,u));if(a<=0)return;c.save();c.globalAlpha=a;c.font='700 30px Mont';const bw=Math.max(...lines.map(l=>c.measureText(l).width))+56,bh=30+lines.length*40,x=right?w-bw-22:22;
    c.fillStyle=bg;rr(c,x,y+(1-a)*16,bw,bh,26);c.fill();c.fillStyle=fg;c.textAlign='left';lines.forEach((l,i)=>c.fillText(l,x+28,y+(1-a)*16+36+i*40));c.restore();};
  bub(.05,true,['Есть дело. Клуб Миши.','Вложимся по триста?'],'#2f7bf5','#fff',150);bub(.42,false,['Я в деле.'],'#e3e5ea','#1d2027',310);
  const a=E.outC(inv(.7,.82,u));if(a>0){c.save();c.globalAlpha=a;c.fillStyle='#fff';rr(c,22,420,w-44,190,24);c.fill();c.strokeStyle='#d5d8de';c.lineWidth=3;c.stroke();c.textAlign='center';
    c.font='700 24px Mont';c.fillStyle='#7c828e';c.fillText('ПЕРЕВОД · КЛУБ',w/2,470);c.font='900 64px Mont';c.fillStyle='#1d2027';c.fillText('300 000 $',w/2,540);c.font='700 24px Mont';c.fillStyle='#22a35a';c.fillText('✓ выполнен',w/2,590);c.restore();}}
SC.call=(c,lt,d,t)=>{const u=lt/d,car={x:-1.8,z:60+lt*9,yaw:0};const C=CAM(inC([.30,.92,.22],car),45,-74,2900);
  c.fillStyle='#050506';c.fillRect(0,0,W,H);cabin(c,C,car);
  // кожа сиденья: строчка и складки
  const seatTop=[[.13,.52,.05],[.63,.52,.05],[.63,.52,.55],[.13,.52,.55]].map(p=>inC(p,car));const S=path3(c,C,seatTop);
  if(S){c.save();c.clip();c.fillStyle=lg(c,0,0,W,H,[[0,'#1d1a19'],[1,'#0b0a0a']]);c.fillRect(0,0,W,H);c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=5;for(const z of [.18,.3,.42]){line3(c,C,inC([.13,.521,z],car),inC([.63,.521,z],car));c.stroke();}
    c.strokeStyle='rgba(255,235,210,.06)';c.lineWidth=2;for(const z of [.185,.305,.425]){line3(c,C,inC([.13,.521,z],car),inC([.63,.521,z],car));c.stroke();}c.restore();}
  // телефон лежит на сиденье
  phoneScreen(u);const pc=[.38,.53,.3],ang=-14*DG,hw=.036,hh=.075,cr=(dx,dz)=>inC([pc[0]+dx*Math.cos(ang)-dz*Math.sin(ang),pc[1],pc[2]+dx*Math.sin(ang)+dz*Math.cos(ang)],car);
  const sh=path3(c,C,[cr(-hw-.01,-hh-.01),cr(hw+.01,-hh-.01),cr(hw+.01,hh+.01),cr(-hw-.01,hh+.01)].map(p=>[p[0],p[1]-.006,p[2]]));if(sh){c.save();c.filter='blur(10px)';c.fillStyle='rgba(0,0,0,.7)';c.fill();c.restore();}
  if(path3(c,C,[cr(-hw,-hh),cr(hw,-hh),cr(hw,hh),cr(-hw,hh)])){c.fillStyle='#0c0d10';c.fill();}
  const A=P(C,cr(-hw*.86,hh*.78)),B=P(C,cr(hw*.86,hh*.78)),D=P(C,cr(-hw*.86,-hh*.72));c.save();c.setTransform((B[0]-A[0])/560,(B[1]-A[1])/560,(D[0]-A[0])/1150,(D[1]-A[1])/1150,A[0],A[1]);c.drawImage(PH,0,0);c.restore();
  const g=P(C,cr(0,0));glow(c,g[0],g[1],C.f*.12,[.75,.82,1],.12);
  c.save();c.globalCompositeOperation='screen';const pos=lt*1150;for(let j=-2;j<4;j++){const x=W+300-((pos%900)+900)%900-j*900;c.save();c.translate(x,0);c.transform(1,0,-.5,1,0,0);
    c.fillStyle=lg(c,-170,0,170,0,[[0,'rgba(255,190,120,0)'],[.5,'rgba(255,190,120,.13)'],[1,'rgba(255,190,120,0)']]);c.fillRect(-170,0,340,H);c.restore();}c.restore();};
// 3 · машина встала; в окне пассажира — подъезд, Вадим ходит под козырьком с телефоном
SC.wind=(c,lt,d,t)=>{const C=CAM(inC([.12,1.12,.42],CAR),76,0,820);
  const vz=ENT+Math.sin(lt*1.3)*.55,V=[2.35,0,vz],vp=P(C,V),vk=C.f/vp[2],turn=Math.cos(lt*1.3)>0?.45:-.45;
  street(c,C,t,{objs:[{d:tc(C,V)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:turn,ls:1,rimA:.6,amb:.62,rh:[.15,1.6],rb:-1,rhand:'ear',lh:[-.23,.9],mo:.15})}]});
  const win=[[.79,.96,.06],[.79,.96,.98],[.72,1.36,.38],[.74,1.36,.06]].map(p=>inC(p,CAR));const S=path3(c,C,win);
  if(S){c.save();c.clip();c.fillStyle='rgba(20,30,50,.10)';c.fillRect(0,0,W,H);for(let i=0;i<120;i++){const x=hsh(i*3.3)*W,y=hsh(i*5.1)*H,r=3+hsh(i*7.9)*8,mv=hsh(i*2.2)>.85?(lt*60*(1+hsh(i)))%300:0;
      c.fillStyle='rgba(190,205,235,.16)';ell(c,x,y+mv,r*.8,r);c.fill();c.fillStyle='rgba(255,240,220,.42)';ell(c,x-r*.3,y+mv-r*.35,r*.22,r*.28);c.fill();}c.restore();}
  cabin(c,C,CAR);
  const la=E.outC(inv(.5,.9,lt));if(la>0){c.save();c.globalAlpha=la;const x0=vp[0]+vk*.38,y0=vp[1]-vk*2.0;c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=2;c.beginPath();c.moveTo(vp[0]+vk*.14,vp[1]-vk*1.8);c.lineTo(x0,y0);c.lineTo(x0+250,y0);c.stroke();
    txt(c,'ВАДИМ',x0+4,y0-34,{font:'800 38px Mont',fill:'#fff',align:'left',ls:4});txt(c,'лучший друг',x0+6,y0+28,{font:'600 30px Mont',fill:'rgba(235,238,245,.85)',align:'left'});c.restore();}};
const MAXP=[1.0,0,9.35],VADP=[2.3,0,10.05];
function bagHang(c,hp,k,sh,o){// сумка висит в кулаке: ремни от кулака к сумке
  const bx=hp[0]+k*.02,by=hp[1]+k*.25+(sh||0)*k*.03;c.strokeStyle='#0a0b0d';c.lineWidth=k*.032;c.lineCap='round';
  for(const sd of [-1,1]){c.beginPath();c.moveTo(bx+sd*k*.11,by-k*.12);c.quadraticCurveTo(bx+sd*k*.06,hp[1]+k*.03,hp[0],hp[1]+k*.01);c.stroke();}
  bag(c,bx,by,k*.58,k*.31,(sh||0)*.12+(o&&o.a||0),{handles:false,rimCol:[1,.82,.58],shadow:false});}
SC.yell=(c,lt,d,t)=>{const z=1+.04*E.ioC(lt/d);const C=CAM([-.2,1.62,7.7],46.8,-4,1100*z);
  const vp=P(C,VADP),vk=C.f/vp[2],pt=E.outC(inv(1.2,1.6,lt)),jab=Math.sin(lt*9)*.5+.5,mo=Math.max(.15,Math.abs(Math.sin(lt*12.7)*.6+Math.sin(lt*7.1)*.4));
  street(c,C,t,{objs:[{d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.5,ls:1,rimA:.65,amb:.66,mo,ang:1,look:[-.7,.05],
      lh:[lerp(-.25,-.74-.04*jab,pt),lerp(.9,1.36,pt)],lb:-1,lhand:pt>.5?'point':'relax',rh:[.25,.92]})}]});
  reset(TX);TX.clearRect(0,0,W,H);const mp=P(C,MAXP),mk2=C.f/mp[2];const R=man2(TX,mp[0],mp[1],mk2,{who:'max',v:'b',t:.25,ls:1,rimA:.5,amb:.5,lh:[-.25,.88],rh:[.27,.9]});
  bagHang(TX,R.rh,mk2,0);c.save();c.filter='blur(4px)';c.drawImage(TMP,0,0);c.restore();};
SC.shake=(c,lt,d,t)=>{const C=CAM([1.62,1.3,6.05],4,-3,1240);const sh=[.3,.85,1.4].reduce((a,k)=>a+(lt>k?Math.exp(-(lt-k)*9)*Math.sin((lt-k)*40):0),0);
  const mp=P(C,MAXP),mk2=C.f/mp[2],vp=P(C,VADP),vk=C.f/vp[2],down=E.outC(inv(.35,.75,lt));const maxCar=Object.assign({},CAR,{c:[.04,.04,.05],lit:0});
  street(c,C,t,{objs:[{d:tc(C,[CAR.x,.6,CAR.z])[2],f:()=>carDraw(c,C,maxCar)},
    {d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'s',dir:-1,ls:1,rimA:.6,amb:.64,mo:down<.5?.35:0,ang:down<.5?1:.3,farH:[.05,.92],rh:[-.06,.9]})},
    {d:tc(C,MAXP)[2],f:()=>{const R=man2(c,mp[0],mp[1],mk2,{who:'max',v:'s',dir:1,ls:1,rimA:.55,amb:.62,farH:[.1,1.02],rh:[.36,1.3+sh*.03],rb:-1,rhand:'grip'});bagHang(c,R.rh,mk2,sh);}}]});};
SC.grip=(c,lt,d,t)=>{const C=CAM([.55,.95,8.55],38,8,1050);const sq=E.outC(inv(.6,1.1,lt)),pull=E.ioC(inv(1.6,3.2,lt));const vp=P(C,VADP),vk=C.f/vp[2];
  street(c,C,t,{objs:[{d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.35,ls:1,rimA:.6,amb:.66,mo:Math.abs(Math.sin(lt*12)),ang:1,lh:[-.4,1.25],lb:1,rh:[.25,.92]})}],rainO:{n:300}});
  c.save();c.filter='blur(9px)';c.drawImage(c.canvas,0,0);c.restore();
  const hx=560-pull*240,hy=880+pull*360;c.save();c.translate(hx,hy);
  c.strokeStyle='#0b0c0e';c.lineWidth=58;c.lineCap='round';c.beginPath();c.moveTo(-150,120);c.quadraticCurveTo(-190,250,-210,330);c.stroke();c.beginPath();c.moveTo(150,120);c.quadraticCurveTo(200,250,220,330);c.stroke();
  bag(c,0,560,820,420,.04,{handles:false,shadow:false});
  c.fillStyle=lg(c,-520,-300,-120,0,[[0,'#121316'],[1,'#1e2024']]);c.beginPath();c.moveTo(-560,-430);c.lineTo(-150,-170);c.lineTo(-130,40);c.lineTo(-560,120);c.closePath();c.fill();
  c.strokeStyle='rgba(255,200,140,.35)';c.lineWidth=5;c.beginPath();c.moveTo(-560,-430);c.lineTo(-150,-170);c.stroke();
  c.fillStyle='#d9d6d0';c.beginPath();c.moveTo(-175,-185);c.lineTo(-110,-150);c.lineTo(-95,30);c.lineTo(-160,40);c.closePath();c.fill();
  const sk=[.62,.45,.37],skD=[.42,.29,.24];c.fillStyle=lg(c,0,-160,0,60,[[0,css(sk)],[1,css(skD)]]);c.beginPath();c.moveTo(-110,-150);c.bezierCurveTo(-40,-200,70,-190,120,-140);c.lineTo(150,-30);c.bezierCurveTo(110,10,-40,20,-100,-10);c.closePath();c.fill();
  c.strokeStyle='#0b0c0e';c.lineWidth=42;c.lineCap='butt';c.beginPath();c.moveTo(-135,60);c.lineTo(185,60);c.stroke();
  for(let i=0;i<4;i++){const fx=-62+i*56,fw=50-i*3,top=-40+i*7-sq*8,fl=118-i*8;c.fillStyle=lg(c,fx,top,fx,top+fl,[[0,css(mul(sk,1.08))],[.55,css(sk)],[1,css(skD)]]);rr(c,fx-fw/2,top,fw,fl,fw*.46);c.fill();
    c.fillStyle=css(mul(skD,.75),.7);c.beginPath();c.ellipse(fx,top+fl-16,fw*.42,14,0,0,TAU);c.fill();
    c.fillStyle=css(mix(sk,[1,.9,.8],.35),.6);c.beginPath();c.ellipse(fx-4,top+12,fw*.3,9+sq*2,0,0,TAU);c.fill();
    c.strokeStyle=css(mul(skD,.7),.55);c.lineWidth=2.5;c.beginPath();c.moveTo(fx-fw*.35,top+fl*.52);c.quadraticCurveTo(fx,top+fl*.56,fx+fw*.35,top+fl*.52);c.stroke();}
  c.strokeStyle=css([1,.88,.75],.12+.25*sq);c.lineWidth=4;for(let i=0;i<3;i++){c.beginPath();c.moveTo(-50+i*56,-150);c.lineTo(-38+i*56,-70);c.stroke();}
  c.strokeStyle='rgba(255,205,150,.55)';c.lineWidth=4;c.beginPath();c.moveTo(-110,-150);c.bezierCurveTo(-40,-200,70,-190,120,-140);c.stroke();
  c.restore();rainFX(c,C,t,{n:80,L:120,w:3});};
SC.drive=(c,lt,d,t)=>{const C=CAM([.95,1.05,2.2],-6,-1,1050);const go=Math.max(0,lt-.3),dz=go*go*1.4,dx=-Math.min(.7,go*.35);
  const car=Object.assign({},CAR,{z:CAR.z+dz,x:CAR.x+dx,yaw:-Math.min(9,go*7),lit:1,brake:lt<.6,spin:dz/.33});const vp=P(C,VADP),vk=C.f/vp[2];
  street(c,C,t,{refl:[{p:carTo([-.72,.82,-2.4],car),col:[1,.15,.1],I:.55,w:.35},{p:carTo([.72,.82,-2.4],car),col:[1,.15,.1],I:.55,w:.35}],
    objs:[{d:tc(C,[car.x,.6,car.z])[2],f:()=>carDraw(c,C,car)},{d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.6,ls:1,rimA:.6,amb:.62})}]});};
const MIR=mk(W,H),MX=MIR.getContext('2d');
SC.mirror=(c,lt,d,t)=>{const car={x:-1.7,z:15+lt*3.2,yaw:0};const C=CAM(inC([-.38,1.16,-.05],car),16,-4,980);
  street(c,C,t,{});
  const C2=CAM(inC([0,1.25,.5],car),180,-2,1650);reset(MX);MX.clearRect(0,0,W,H);const vp=P(C2,VADP),vk=C2.f/vp[2];
  street(MX,C2,t,{objs:[{d:tc(C2,VADP)[2],f:()=>man2(MX,vp[0],vp[1],vk,{who:'vadim',v:'f',t:.1,ls:1,rimA:.6,amb:.7})}],rainO:{n:120}});
  cabin(c,C,car);
  const m=P(C,inC([0,1.24,.55],car)),mw=440,mh=160;c.save();c.translate(m[0],m[1]);c.rotate(-.03);c.fillStyle='#070708';rr(c,-mw/2-14,-mh/2-14,mw+28,mh+28,42);c.fill();rr(c,-mw/2,-mh/2,mw,mh,32);c.clip();
  c.save();c.scale(-1,1);c.drawImage(MIR,vp[0]-mw*.9,vp[1]-mh*1.6,mw*1.8,mh*2.4,-mw/2,-mh/2,mw,mh*1.33);c.restore();
  c.fillStyle=lg(c,-mw/2,-mh/2,mw/2,mh/2,[[0,'rgba(255,255,255,.12)'],[.4,'rgba(255,255,255,0)']]);c.fillRect(-mw/2,-mh/2,mw,mh);c.restore();
  c.fillStyle='#070708';c.fillRect(m[0]-10,m[1]-mh/2-160,20,150);
  const k2=inv(26.9-25.6,27.6-25.6,lt);if(k2>0){c.fillStyle=`rgba(0,0,0,${.3*k2})`;c.fillRect(0,0,W,H);}};
if(typeof SC2!=='undefined')Object.assign(SC,SC2);
const SH=[['seat',0,4.3],['call',4.3,7.6],['wind',7.6,10.6],['yell',10.6,15.2],['shake',15.2,18.2],['grip',18.2,21.6],['drive',21.6,25.6],['mirror',25.6,30.2]];
CLIP.init=async()=>{};
CLIP.draw=(c,t,i)=>{let k=SH.findIndex(s=>t>=s[1]&&t<s[2]);if(k<0)k=SH.length-1;const [nm,a,b]=SH[k],lt=t-a;
  reset(OX);OX.clearRect(0,0,W,H);SC[nm](OX,lt,b-a,t);c.drawImage(OFF,0,0);grade(c,i);subs(c,t);};
