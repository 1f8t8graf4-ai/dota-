/* Пробные кадры, заход 2 (29.11). Андрей про акулу pro12: «приклеенная», «повёрнута странно», «хвост тупо прикреплён».
   Причина: голова была нарисована снизу, а тело — сбоку (две проекции в одном теле), хвост — отдельный тёмный треугольник
   на конце трубы, свет сцены её не касался.
   Теперь акула-молот — одна форма в 3D: тело сечениями вдоль изогнутого хребта, молот, плавники и хвост — поверхности,
   которые растут из тела; одна камера (дайвер снизу). Рисуется плоскими тонами, как люди nightB: три тона с жёсткой
   границей, тонкий общий контур (внутри — только там, где часть заходит на часть), контровой свет от поверхности,
   цвета взяты из воды вокруг, дымка по глубине, перед акулой проходят лучи и взвесь. Стая вдали — та же модель.
   pro12.js не трогаем: тони и паук берутся оттуда.
   Кадр: node render.mjs pro13 shark <папка> shots 1      Проверка формы: … pro13 dbg <папка> shots 1 */

/* ---------- векторы ---------- */
const V3={a:(p,q)=>[p[0]+q[0],p[1]+q[1],p[2]+q[2]],s:(p,q)=>[p[0]-q[0],p[1]-q[1],p[2]-q[2]],k:(p,k)=>[p[0]*k,p[1]*k,p[2]*k],
  d:(p,q)=>p[0]*q[0]+p[1]*q[1]+p[2]*q[2],x:(p,q)=>[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]],
  n:p=>{const l=Math.hypot(p[0],p[1],p[2])||1;return [p[0]/l,p[1]/l,p[2]/l];},
  rot:(v,ax,a)=>{const c=Math.cos(a),s=Math.sin(a),d=V3.d(ax,v),cr=V3.x(ax,v);
    return [v[0]*c+cr[0]*s+ax[0]*d*(1-c),v[1]*c+cr[1]*s+ax[1]*d*(1-c),v[2]*c+cr[2]*s+ax[2]*d*(1-c)];}};
const mix3=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k];
const hex3=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];

/* ---------- камера: из глаза E в точку T, фокус f в пикселях ---------- */
function cam13(E,T,f,cx=W/2,cy=H/2,up=[0,1,0]){const z=V3.n(V3.s(E,T)),x=V3.n(V3.x(up,z)),y=V3.x(z,x);
  return {E,f,cx,cy,x,y,z,P(p){const d0=p[0]-E[0],d1=p[1]-E[1],d2=p[2]-E[2],zc=-(d0*z[0]+d1*z[1]+d2*z[2]);
    return [cx+f*(d0*x[0]+d1*x[1]+d2*x[2])/zc,cy-f*(d0*y[0]+d1*y[1]+d2*y[2])/zc,zc];}};}

/* ---------- профиль по ключам [x, v1, v2…] — гладко (Катмулл — Ром) ---------- */
function prof13(K){return x=>{let i=0;while(i<K.length-2&&x>K[i+1][0])i++;const a=K[i],b=K[i+1];
  const u=Math.max(0,Math.min(1,(x-a[0])/(b[0]-a[0]))),u2=u*u,u3=u2*u,p0=K[Math.max(0,i-1)],p3=K[Math.min(K.length-1,i+2)],o=[];
  for(let j=1;j<a.length;j++){const v0=p0[j],v1=a[j],v2=b[j],v3=p3[j];o.push(.5*(2*v1+(-v0+v2)*u+(2*v0-5*v1+4*v2-v3)*u2+(-v0+3*v1-3*v2+v3)*u3));}
  return o;};}
// точки гладкой кривой через P — n штук равномерно по длине
function rs13(P,n){const S=samp(P,12),L=[0];for(let i=1;i<S.length;i++)L.push(L[i-1]+Math.hypot(S[i][0]-S[i-1][0],S[i][1]-S[i-1][1]));
  const T=L[L.length-1],o=[];let j=0;for(let i=0;i<n;i++){const s=T*i/(n-1);while(j<S.length-2&&L[j+1]<s)j++;
    const u=(s-L[j])/((L[j+1]-L[j])||1);o.push([S[j][0]+(S[j+1][0]-S[j][0])*u,S[j][1]+(S[j+1][1]-S[j][1])*u]);}return o;}

/* ---------- сетка: треугольники и нормали ---------- */
function gridT13(nu,nv,wrap){const T=[],vv=wrap?nv:nv-1;
  for(let i=0;i<nu-1;i++)for(let j=0;j<vv;j++){const a=i*nv+j,b=i*nv+(j+1)%nv,c=(i+1)*nv+j,d=(i+1)*nv+(j+1)%nv;T.push(a,c,b,b,c,d);}return T;}
function gridN13(V,nu,nv,wrap,fb){const N=new Array(V.length);
  for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const ia=Math.max(0,i-1),ib=Math.min(nu-1,i+1),ja=wrap?(j-1+nv)%nv:Math.max(0,j-1),jb=wrap?(j+1)%nv:Math.min(nv-1,j+1);
    const tu=V3.s(V[ib*nv+j],V[ia*nv+j]),tv=V3.s(V[i*nv+jb],V[i*nv+ja]),n=V3.x(tv,tu),l=Math.hypot(n[0],n[1],n[2]);
    N[i*nv+j]=l<1e-12?null:[n[0]/l,n[1]/l,n[2]/l];}
  // вырожденные точки (кончики): берём соседей по u
  for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const k=i*nv+j;if(N[k])continue;
    for(let d=1;d<nu&&!N[k];d++){const a=N[Math.max(0,i-d)*nv+j],b=N[Math.min(nu-1,i+d)*nv+j];if(a||b)N[k]=a&&b?V3.n(V3.a(a,b)):(a||b);}
    if(!N[k])N[k]=fb||[0,1,0];}
  return N;}

/* =====================================================================================
   РАСТЕР: треугольники → буфер глубины с запасом ×ss, плоские тона на пиксель,
   контур — где рядом пусто (силуэт) или часть заметно дальше (часть заходит на часть),
   дымка — смесь с тем, что уже нарисовано под акулой.
   ===================================================================================== */
function rast13(c,cam,meshes,o){
  const ss=o.ss||2;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  for(const m of meshes){const n=m.V.length;m._x=new Float32Array(n);m._y=new Float32Array(n);m._z=new Float32Array(n);
    for(let i=0;i<n;i++){const p=cam.P(m.V[i]);if(!(p[2]>.25)){m._z[i]=0;continue;}m._x[i]=p[0];m._y[i]=p[1];m._z[i]=1/p[2];
      if(p[0]<x0)x0=p[0];if(p[0]>x1)x1=p[0];if(p[1]<y0)y0=p[1];if(p[1]>y1)y1=p[1];}}
  const bx0=Math.max(0,Math.floor(x0)-5),by0=Math.max(0,Math.floor(y0)-5),bx1=Math.min(W,Math.ceil(x1)+5),by1=Math.min(H,Math.ceil(y1)+5);
  if(bx1-bx0<3||by1-by0<3)return null;
  const bw=bx1-bx0,bh=by1-by0,SW=bw*ss,SH=bh*ss,NP=SW*SH,ZB=new Float32Array(NP),CB=new Uint8ClampedArray(NP*3),E=cam.E;
  for(const m of meshes){const T=m.T,X=m._x,Y=m._y,Z=m._z,V=m.V,N=m.N,A=m.A,sh=o.shade;
    for(let t=0;t<T.length;t+=3){const i=T[t],j=T[t+1],k=T[t+2],zi=Z[i],zj=Z[j],zk=Z[k];if(!zi||!zj||!zk)continue;
      const ax=(X[i]-bx0)*ss,ay=(Y[i]-by0)*ss,bx=(X[j]-bx0)*ss,by=(Y[j]-by0)*ss,qx=(X[k]-bx0)*ss,qy=(Y[k]-by0)*ss;
      const ar=(bx-ax)*(qy-ay)-(qx-ax)*(by-ay);if(Math.abs(ar)<1e-7)continue;const ia=1/ar;
      const mnx=Math.max(0,Math.floor(Math.min(ax,bx,qx))),mxx=Math.min(SW-1,Math.ceil(Math.max(ax,bx,qx))),
            mny=Math.max(0,Math.floor(Math.min(ay,by,qy))),mxy=Math.min(SH-1,Math.ceil(Math.max(ay,by,qy)));
      const Vi=V[i],Vj=V[j],Vk=V[k],Ni=N[i],Nj=N[j],Nk=N[k],Ai=A[i],Aj=A[j],Ak=A[k];
      for(let py=mny;py<=mxy;py++){const cy=py+.5;
        for(let px=mnx;px<=mxx;px++){const cx=px+.5;
          const w0=((bx-cx)*(qy-cy)-(qx-cx)*(by-cy))*ia;if(w0<0)continue;
          const w1=((qx-cx)*(ay-cy)-(ax-cx)*(qy-cy))*ia;if(w1<0)continue;const w2=1-w0-w1;if(w2<0)continue;
          const iz=w0*zi+w1*zj+w2*zk,id=py*SW+px;if(iz<=ZB[id])continue;
          const r=1/iz,p0=w0*zi*r,p1=w1*zj*r,p2=w2*zk*r;
          const P=[Vi[0]*p0+Vj[0]*p1+Vk[0]*p2,Vi[1]*p0+Vj[1]*p1+Vk[1]*p2,Vi[2]*p0+Vj[2]*p1+Vk[2]*p2];
          let nx=Ni[0]*p0+Nj[0]*p1+Nk[0]*p2,ny=Ni[1]*p0+Nj[1]*p1+Nk[1]*p2,nz=Ni[2]*p0+Nj[2]*p1+Nk[2]*p2;const nl=Math.hypot(nx,ny,nz)||1;
          let vx=E[0]-P[0],vy=E[1]-P[1],vz=E[2]-P[2];const vl=Math.hypot(vx,vy,vz)||1;
          const col=sh(m,[nx/nl,ny/nl,nz/nl],P,[Ai[0]*p0+Aj[0]*p1+Ak[0]*p2,Ai[1]*p0+Aj[1]*p1+Ak[1]*p2,Ai[2]*p0+Aj[2]*p1+Ak[2]*p2],[vx/vl,vy/vl,vz/vl]);
          ZB[id]=iz;CB[id*3]=col[0];CB[id*3+1]=col[1];CB[id*3+2]=col[2];}}}}
  // контур
  const OUT=new Uint8Array(NP),RS=o.rs??3,RI=o.ri??2,oS=[],oI=[];
  for(let dy=-RS;dy<=RS;dy++)for(let dx=-RS;dx<=RS;dx++){const q=dx*dx+dy*dy;if(!q)continue;if(q<=RS*RS+.6)oS.push(dx,dy);if(q<=RI*RI+.6)oI.push(dx,dy);}
  if(RS>0)for(let py=0;py<SH;py++)for(let px=0;px<SW;px++){const id=py*SW+px,z=ZB[id];if(!z)continue;
    let e=0;for(let k=0;k<oS.length;k+=2){const ux=px+oS[k],uy=py+oS[k+1];if(ux<0||uy<0||ux>=SW||uy>=SH||!ZB[uy*SW+ux]){e=1;break;}}
    if(!e&&RI>0){const d=1/z,th=o.dth?o.dth(d):Math.max(.05,d*.012);
      for(let k=0;k<oI.length;k+=2){const ux=px+oI[k],uy=py+oI[k+1];if(ux<0||uy<0||ux>=SW||uy>=SH)continue;const zq=ZB[uy*SW+ux];if(zq&&1/zq-d>th){e=2;break;}}}
    OUT[id]=e;}
  // сжатие ×ss, дымка — к фону под акулой
  const bg=c.getImageData(bx0,by0,bw,bh).data,img=new ImageData(bw,bh),D=img.data,q2=ss*ss,oc=o.oc||[6,16,26],oi=o.oi||oc;
  for(let fy=0;fy<bh;fy++)for(let fx=0;fx<bw;fx++){let r=0,g=0,b=0,n=0;const bi=(fy*bw+fx)*4,br=bg[bi],bgg=bg[bi+1],bb=bg[bi+2];
    for(let sy=0;sy<ss;sy++)for(let sx=0;sx<ss;sx++){const id=(fy*ss+sy)*SW+fx*ss+sx,z=ZB[id];if(!z)continue;n++;
      const e=OUT[id],cr=e?(e===1?oc:oi)[0]:CB[id*3],cg=e?(e===1?oc:oi)[1]:CB[id*3+1],cb=e?(e===1?oc:oi)[2]:CB[id*3+2];
      const f=o.fog?o.fog(1/z,e):0;r+=cr+(br-cr)*f;g+=cg+(bgg-cg)*f;b+=cb+(bb-cb)*f;}
    if(n){D[bi]=r/n;D[bi+1]=g/n;D[bi+2]=b/n;D[bi+3]=255*n/q2;}}
  const cv=mk(bw,bh);cv.getContext('2d').putImageData(img,0,0);c.save();reset(c);c.drawImage(cv,bx0,by0);c.restore();
  return {bx0,by0,bw,bh};}

/* =====================================================================================
   АКУЛА-МОЛОТ (scalloped): местные координаты x 0…100 от молота к хвосту, y — вправо (её правый бок), z — к спине.
   Хребет изгибается волной (плывёт), всё — тело, молот, плавники, хвост — гнётся вместе с ним.
   ===================================================================================== */
// тело: x, полуширина, верх, низ, центр по высоте
const SHB=prof13([[2.2,.9,.8,.7,0],[4,2.6,1.9,1.6,0],[7,4.5,3.3,2.7,0],[10,5.6,4.4,3.5,0],[14,6.6,5.6,4.4,0],[19,7.4,6.7,5.2,0],[25,7.9,7.4,5.8,0],
  [31,8.0,7.6,5.9,.1],[38,7.6,7.2,5.6,.15],[46,6.7,6.3,5.0,.2],[54,5.4,5.1,4.1,.25],[61,4.1,4.0,3.3,.32],[66,3.0,3.1,2.7,.42],[70,2.2,2.6,2.2,.58],
  [73,1.7,2.4,1.9,.72],[76,1.2,2.2,1.6,.88],[78.5,.55,1.9,1.25,1.0],[80.5,.2,1.2,.8,1.1]]);
// молот: |y|, передняя кромка, задняя кромка, толщина, высота середины
const SHM=prof13([[0,1.2,10.8,3.5,.25],[1.6,.3,10.5,3.4,.25],[3.8,0,9.6,3.1,.18],[6.2,.12,8.6,2.6,.06],[8.5,.55,7.8,2.2,-.08],[10.8,1.15,7.35,1.95,-.22],
  [12.8,2.0,7.15,1.85,-.33],[14.0,3.0,6.85,1.95,-.4],[14.7,4.0,6.2,1.8,-.43],[15.05,4.8,5.45,1.25,-.44],[15.2,5.15,5.15,.08,-.44]]);
// плавники: передняя кромка и задняя кромка от корня к кончику (обе кончаются в кончике)
const SHF={
  d1:{LE:[[26.4,-1.2],[27.3,2],[28.7,5.6],[30.3,9],[32.2,12],[34.2,14.1],[35.7,14.8]],TE:[[39.6,-1.2],[38.7,1.3],[36.9,3.6],[35.7,6.4],[35.1,9.4],[35.2,12],[35.7,14.8]],dark:null},
  d2:{LE:[[61.6,-.8],[62.3,1.0],[63.1,2.2],[64.3,2.9]],TE:[[65.7,-.8],[65.5,.6],[64.9,1.8],[64.3,2.9]],dark:[64.3,2.9,1.3]},
  pc:{LE:[[18.5,-.6],[19.6,2.6],[21.4,6],[23.8,9.4],[26.6,12.4],[29.4,14.6],[31.6,15.6]],TE:[[26.9,-.6],[27.3,2],[27.7,4.8],[28.4,8],[29.4,11.2],[30.6,13.8],[31.6,15.6]],dark:[31.6,15.6,3.4],th:-.6,dip:.42,under:1},
  pv:{LE:[[50.3,-.5],[51.4,1.8],[52.9,3.6],[54.8,5],[56.4,5.6]],TE:[[55.1,-.5],[55.5,1.2],[55.9,2.8],[56.2,4.4],[56.4,5.6]],dark:null,th:-1.05,dip:.75,under:1},
  an:{LE:[[60.3,-.6],[61.2,1.4],[62.2,2.8],[63.6,3.6],[64.9,3.9]],TE:[[64.8,-.6],[65.0,1.0],[65.1,2.2],[65.0,3.2],[64.9,3.9]],dark:null},
  cu:{thk:1.7,LE:[[70.4,2.9],[74,4.6],[78,7],[82.5,10.1],[87,13.1],[91.5,15.8],[95.2,17.6],[97.6,18.4]],TE:[[70.9,.5],[75,1.15],[83.2,2.55],[85.6,5],[88.4,8.2],[90.4,10.4],[90.1,11.2],[92.3,13.2],[95.2,16.2],[97.6,18.4]],dark:null},
  cl:{thk:1.6,LE:[[70.9,.9],[75,1.55],[83.4,2.95],[84.8,-1.2],[85.8,-5.4],[86.4,-9.4]],TE:[[70.1,-1.4],[74,-2.8],[78,-4.8],[82,-7.4],[86.4,-9.4]],dark:[86.4,-9.4,2.8]}};
const SHPAL={dor:[[146,186,203],[84,122,145],[50,82,104]],ven:[[222,240,246],[168,201,216],[112,152,177]],deep:[92,134,162],dark:[[86,118,136],[54,82,100],[34,57,73]],
  eye:[[8,12,16],[6,10,14],[4,8,12]],rim:[230,252,255],caus:[215,248,255],mouth:[22,36,48]};

function hammer13(o){
  const f=V3.n(o.fwd),u=V3.n(V3.s(o.up||[0,1,0],V3.k(f,V3.d(o.up||[0,1,0],f)))),r=V3.x(f,u),sc=o.sc,t=o.t||0,sw=o.sw??1,ph=o.ph||0,C=o.C,lod=o.lod||1;
  const tn=o.turn||0,amp=x=>sw*(1.1+9.5*Math.pow(Math.max(0,x)/100,2.4)),yb=x=>amp(x)*Math.sin(TAU*x/108-TAU*.85*t+ph)+tn*10*Math.pow((x-30)/50,2);
  const toW=(x,y,z)=>{const s=yb(x),dd=yb(x+.5)-yb(x-.5),l=Math.hypot(1,dd),tx=1/l,ty=dd/l,X=x-y*ty,Y=s+y*tx,lx=(X-40)*sc,ly=Y*sc,lz=z*sc;
    return [C[0]-f[0]*lx+r[0]*ly+u[0]*lz,C[1]-f[1]*lx+r[1]*ly+u[1]*lz,C[2]-f[2]*lx+r[2]*ly+u[2]*lz];};
  const sec=(x,th,ins=1)=>{const p=SHB(x),cs=Math.cos(th),sn=Math.sin(th),e=2/(sn>=0?2.3:2.75);
    return [p[0]*ins*Math.sign(cs)*Math.pow(Math.abs(cs),e),p[3]+(sn>=0?p[1]:p[2])*ins*Math.sign(sn)*Math.pow(Math.abs(sn),e)];};
  const meshes=[];
  // тело
  {const nX=Math.round(96*lod),nT=Math.max(12,Math.round(40*lod)),V=[],A=[];
    for(let i=0;i<nX;i++){const X=2.2+(80.5-2.2)*i/(nX-1);
      for(let j=0;j<nT;j++){const th=-Math.PI+TAU*j/nT,p=sec(X,th);V.push(toW(X,p[0],p[1]));A.push([X,Math.cos(th),Math.sin(th)]);}}
    const T=gridT13(nX,nT,1),N=gridN13(V,nX,nT,1);
    // наружу? проверка по верхней точке середины
    {const k=Math.round(nX/2)*nT+Math.round(nT*.75),cen=toW(40,0,SHB(40)[3]);if(V3.d(N[k],V3.s(V[k],cen))<0)for(let k2=0;k2<N.length;k2++)N[k2]=V3.k(N[k2],-1);}
    // крышки спереди и сзади
    const cap=(i,x,dir)=>{const ci=V.length;V.push(toW(x,0,SHB(x)[3]));A.push([x,0,0]);N.push(V3.k(f,dir));
      for(let j=0;j<nT;j++){const a=i*nT+j,b=i*nT+(j+1)%nT;T.push(ci,a,b);}};
    cap(0,1.9,1);cap(nX-1,80.8,-1);
    meshes.push({mat:'body',V,N,A,T});}
  // молот
  {const nS=Math.round(64*lod),nP=Math.max(10,Math.round(26*lod)),V=[],A=[];
    for(let i=0;i<nS;i++){const s=-1+2*i/(nS-1),ay=15.2*Math.sin(Math.PI/2*Math.abs(s))*Math.sign(s),p=SHM(Math.abs(ay)),xf=p[0],xr=p[1],th=p[2],z0=p[3];
      for(let j=0;j<nP;j++){const ph2=TAU*j/nP,x=(xf+xr)/2-(xr-xf)/2*Math.cos(ph2),z=z0+th/2*Math.sin(ph2)*(Math.sin(ph2)>0?1.08:.92);
        V.push(toW(x,ay,z));A.push([x,ay,Math.sin(ph2)]);}}
    const T=gridT13(nS,nP,1),N=gridN13(V,nS,nP,1);
    {const k=Math.round(nS*.3)*nP+Math.round(nP/4);if(V3.d(N[k],u)<0)for(let k2=0;k2<N.length;k2++)N[k2]=V3.k(N[k2],-1);}
    meshes.push({mat:'ham',V,N,A,T});}
  // глаза на концах молота
  for(const sg of [1,-1]){const V=[],N=[],A=[],T=[],cen=[5.15,sg*14.95,-.45],R=.92,nu=8,nv=12;
    for(let i=0;i<=nu;i++){const a=Math.PI*i/nu;for(let j=0;j<nv;j++){const b=TAU*j/nv,d=[Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b),Math.cos(a)];
      const lp=[cen[0]+d[0]*R,cen[1]+d[1]*R,cen[2]+d[2]*R];V.push(toW(...lp));A.push([0,0,0]);N.push(V3.n(V3.s(V[V.length-1],toW(...cen))));}}
    for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*nv+j,b=i*nv+(j+1)%nv,c2=(i+1)*nv+j,d=(i+1)*nv+(j+1)%nv;T.push(a,c2,b,b,c2,d);}
    meshes.push({mat:'eye',V,N,A,T});}
  // плавники
  const fin=(F,map,mat,extra={})=>{const M=Math.max(6,Math.round(22*lod)),K=Math.max(3,Math.round(7*lod)),le=rs13(F.LE,M),te=rs13(F.TE,M),V=[],A=[],TH=[];
    for(let i=0;i<M;i++)for(let j=0;j<K;j++){const v=j/(K-1),w=i/(M-1),a=le[i][0]+(te[i][0]-le[i][0])*v,b=le[i][1]+(te[i][1]-le[i][1])*v;V.push(toW(...map(a,b,v,w)));A.push([a,b,0]);
      TH.push((F.thk??1.1)*sc*Math.pow(1-w,.6)*Math.pow(Math.sin(Math.PI*Math.min(1,v*1.25+.0001)),.55)*(1.15-.4*v));}
    const T0=gridT13(M,K,0),N0=gridN13(V,M,K,0);
    for(const sg of [1,-1]){const V2=V.map((p,k)=>V3.a(p,V3.k(N0[k],sg*TH[k]/2))),N2=gridN13(V2,M,K,0);
      meshes.push({mat,V:V2,N:N2,A:A.map(q=>q.slice()),T:T0.slice(),dark:F.dark,under:!!F.under,...extra});}};
  // спинные: в плоскости x–z по средней линии спины, корень утоплен в тело
  const dorsal=(F)=>fin(F,(a,b,v,w)=>{const p=SHB(a);return [a,.35*Math.sin(Math.PI*v)*Math.max(0,b)/15,p[3]+p[1]*.9+b];},'fin');
  dorsal(SHF.d1);dorsal(SHF.d2);
  // анальный: вниз по средней линии брюха
  fin(SHF.an,(a,b,v)=>{const p=SHB(a);return [a,.2*Math.sin(Math.PI*v)*Math.max(0,b)/4,p[3]-p[2]*.9-b];},'fin');
  // грудные и брюшные: корень на нижнем боку, плавник уходит вбок и вниз, к кончику загибается
  for(const sg of [1,-1])for(const F of [SHF.pc,SHF.pv]){const cd=Math.cos(F.dip),sd=Math.sin(F.dip);
    fin(F,(a,b,v,w)=>{const xa=Math.max(F.LE[0][0]+.5,Math.min(F.TE[0][0]-.5,a)),q=sec(xa,F.th,.9),bb=Math.max(0,b);
      return [a,sg*(q[0]+bb*cd),q[1]-bb*sd-.012*bb*bb-.25*Math.sin(Math.PI*v)*bb/15];},'fin');}
  // хвост: две лопасти в плоскости x–z, гнутся вместе с хребтом; лопасти чуть прогнуты потоком
  const caud=(F)=>fin(F,(a,b,v,w)=>[a,.5*Math.sin(Math.PI*v)*Math.max(0,a-72)/27,b],'fin');
  caud(SHF.cu);caud(SHF.cl);
  return {meshes,f,u,r,toW};}

// тон пикселя: три тона по свету сверху, контровой у края, блики каустики на освещённом
function shShade13(S){const L=S.L,U=S.up,PL=S.pal||SHPAL,tt=S.t||0,cs=S.cs??14;
  const caus=P=>{const x=P[0]*cs,y=P[1]*cs,z=P[2]*cs;
    const f=Math.sin(x*.83+y*.31+1.3*Math.sin(z*.67-y*.29+tt*.9))+Math.sin(z*.91-x*.37+y*.22+1.2*Math.sin(x*.55+y*.41-tt*.75));
    return Math.abs(f)<.16;};
  return (m,N,P,A,V)=>{let n=N,nv=n[0]*V[0]+n[1]*V[1]+n[2]*V[2];if(nv<0){n=[-n[0],-n[1],-n[2]];nv=-nv;}
    const d=n[0]*L[0]+n[1]*L[1]+n[2]*L[2];let band=d>.5?0:d>-.22?1:2;let set='dor';
    if(m.mat==='eye'){const h=V3.n(V3.a(L,V));return V3.d(n,h)>.93?[220,246,255]:PL.eye[band];}
    if(m.mat==='body'){if(A[2]<-.36+.07*Math.sin(A[0]*.55)+.04*Math.sin(A[0]*1.9))set='ven';
      if(A[2]<-.2){const q=A[1],xm=10.6+1.4*q*q;if(Math.abs(q)<.6&&Math.abs(A[0]-xm)<.19)return mix3(PL.ven[band],PL.mouth,.7);}
      if(Math.abs(A[1])>.3&&A[2]>-.85&&A[2]<.15){for(let g=0;g<5;g++){const xg=13.2+g*1.32+1.1*(A[2]+.3);if(Math.abs(A[0]-xg)<.17)return mix3(PL[set][band],PL.mouth,.55);}}}
    else if(m.mat==='ham'){if(A[2]<.05)set='ven';
      if(A[2]<0&&Math.abs(A[1])>9.8&&Math.abs(A[1])<13.8){const xf=SHM(Math.abs(A[1]))[0];if(A[0]-xf>.35&&A[0]-xf<.62)return mix3(PL.ven[band],PL.mouth,.5);}}
    else{const und=n[0]*U[0]+n[1]*U[1]+n[2]*U[2]<0;if(und&&m.under)set='ven';
      if(m.dark){const dx=A[0]-m.dark[0],dy=A[1]-m.dark[1];if(dx*dx+dy*dy<m.dark[2]*m.dark[2])set='dark';}}
    if(band===2&&d<-.74&&PL.deep&&set==='ven')return mix3(PL.deep,PL.rim,0);
    let col=PL[set][band];
    if(1-nv>.72&&d>.06)col=mix3(col,PL.rim,.85);
    else if(band<2&&d>.16&&caus(P))col=mix3(col,PL.caus,band===0?.45:.28);
    return col;};}

function drawShark13(c,cam,o){const S=hammer13(o);
  return rast13(c,cam,S.meshes,{ss:o.ss||2,shade:shShade13({L:o.L||V3.n([.2,1,.15]),up:S.u,t:o.t,pal:o.pal,cs:o.cs}),fog:o.fog,oc:o.oc,oi:o.oi,rs:o.rs,ri:o.ri,dth:o.dth});}

const PR13={dbg:null};
/* ---------- проверка формы: сбоку, сверху, снизу, снизу-сбоку ---------- */
PR13.dbg=(c,t)=>{c.fillStyle='#2a6f93';c.fillRect(0,0,W,H);
  const views=[[[0,0,9],[0,0,0],'сбоку',[0,1,0]],[[0,9,0],[0,0,0],'сверху',[0,0,-1]],[[0,-9,0],[0,0,0],'снизу',[0,0,-1]],[[3,-5,6],[0,0,0],'снизу-сбоку',[0,1,0]]];
  views.forEach(([E,T,name,up],k)=>{const cy=240+k*480,cam=cam13(E,T,1200,540,cy,up);c.save();c.beginPath();c.rect(0,cy-240,W,480);c.clip();
    drawShark13(c,cam,{C:[0,0,0],fwd:[-1,0,0],up:[0,1,0],sc:.032,t:0,sw:.0});c.restore();
    c.fillStyle='#fff';c.font='600 34px Man';c.fillText(name,30,cy-190);});};

CLIP.draw=(c,t)=>{const k=Q.get('style')||'shark';(PR13[k]||PR[k]||PR13.shark)(c,t);};

/* =====================================================================================
   СЦЕНА: вода, окно поверхности, риф, дайвер вдали — как в pro12; акулы — новые.
   Порядок: дальняя стая (та же модель в дымке) → риф → главная акула → лучи и взвесь ПЕРЕД ней → маска.
   ===================================================================================== */
const SH13CAM=()=>cam13([0,0,0],[0,.55,-1],1350);
function sh13Water(c){
  [['#3ea8c6',0],['#2b93b9',.08],['#1f7ea8',.17],['#176b96',.28],['#115a84',.4],['#0d4a72',.53],['#093c61',.66],['#072f50',.79],['#05223c',.9]].forEach(([col,k])=>{c.fillStyle=col;c.fillRect(0,k*H,W,H);});
  c.save();c.globalCompositeOperation='screen';
  [[620,.14],[460,.18],[300,.26],[170,.4]].forEach(([r,al])=>{c.fillStyle=`rgba(210,246,255,${al})`;c.beginPath();c.ellipse(470,-120,r*1.25,r,0,0,TAU);c.fill();});
  const r1=rng(11);for(let i=0;i<26;i++){const y=18+i*i*.62,a=.55*(1-i/26),amp=6+i*.6,ph=r1()*9;c.beginPath();
    for(let x=-20;x<=W+20;x+=18)c.lineTo(x,y+Math.sin(x*.012+ph)*amp+Math.sin(x*.031+ph*2)*amp*.4);stk(c,2.4-i*.06,'rgba(240,255,255,1)',a);}
  c.restore();}
// лучи от окна поверхности; part — какие рисовать (за акулой / перед ней)
function sh13Rays(c,part){c.save();c.globalCompositeOperation='screen';const r2=rng(5);
  for(let i=0;i<9;i++){const x0=200+r2()*560,sp=(r2()-.5)*.5,w0=14+r2()*36,len=1100+r2()*700,a=.1+r2()*.1;
    if(part==='front'&&!(i===2||i===6))continue;const al0=part==='front'?a*.75:a;
    [[0,.45,al0],[.45,1,al0*.5]].forEach(([k0,k1,al])=>{const xa=x0+sp*len*k0,xb=x0+sp*len*k1,wa=w0/2+w0*1.3*k0,wb=w0/2+w0*1.3*k1;c.fillStyle=`rgba(225,250,255,${al})`;c.beginPath();c.moveTo(xa-wa,len*k0);c.lineTo(xa+wa,len*k0);c.lineTo(xb+wb,len*k1);c.lineTo(xb-wb,len*k1);c.closePath();c.fill();});}
  c.restore();}
function sh13Reef(c){
  // другой дайвер вдали слева внизу — масштаб
  {c.save();c.globalAlpha=.55;c.translate(190,1250);c.rotate(-.25);c.fillStyle='#062844';
   c.beginPath();c.ellipse(0,0,46,15,0,0,TAU);c.fill();c.beginPath();c.ellipse(-50,-4,13,12,0,0,TAU);c.fill();
   c.beginPath();c.moveTo(40,-6);c.lineTo(96,-14);c.lineTo(132,-30);c.lineTo(138,-20);c.lineTo(100,-2);c.lineTo(44,8);c.fill();
   c.beginPath();c.moveTo(40,4);c.lineTo(98,12);c.lineTo(136,4);c.lineTo(138,14);c.lineTo(98,22);c.lineTo(40,12);c.fill();
   c.fillStyle='#083452';c.beginPath();c.roundRect(-30,-24,46,12,6);c.fill();c.restore();
   const rb=rng(31);for(let i=0;i<14;i++){const y=1230-i*34-rb()*20,x=150+Math.sin(i)*8+rb()*10,r=2+rb()*6;c.strokeStyle='rgba(200,240,255,.35)';c.lineWidth=1.2;c.beginPath();c.arc(x,y,r,0,TAU);c.stroke();}}
  c.fillStyle='#08304e';c.beginPath();c.moveTo(0,1460);c.bezierCurveTo(260,1400,420,1520,640,1450);c.bezierCurveTo(820,1390,950,1460,1080,1420);c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
  const rockC=['#0a2a40','#0d3a55','#14506d'];
  const rocks=[[[-40,1700],[90,1590],[230,1560],[330,1610],[390,1720],[360,1920],[-40,1920]],[[300,1760],[420,1660],[560,1640],[700,1690],[760,1800],[720,1920],[300,1920]],[[680,1720],[800,1620],[930,1600],[1060,1650],[1120,1760],[1120,1920],[680,1920]]];
  rocks.forEach((p,i)=>{shp(c,p,.7);c.fillStyle=rockC[0];c.fill();
    inside(c,()=>crv(c,p,true,.7),()=>{shp(c,p.map(q=>[q[0]+10,q[1]+34]),.7);c.fillStyle=LG(c,0,1560,0,1920,[[0,'#020c16'],[1,'#03111d']]);c.fill();
      c.fillStyle=rgba(rockC[2],.9);shp(c,p.map(q=>[q[0]-6,q[1]-4]).slice(0,4).concat([[p[3][0]-30,p[3][1]+40],[p[0][0]+20,p[0][1]+50]]),.7);c.fill();});
    shp(c,p,.7);stk(c,2,'#031019',.8);
    const rr=rng(40+i);inside(c,()=>crv(c,p,true,.7),()=>{for(let k=0;k<7;k++){const x=p[1][0]+rr()*(p[3][0]-p[1][0]),y=p[1][1]+30+rr()*120;c.beginPath();c.moveTo(x,y);c.lineTo(x+(rr()-.5)*40,y+16+rr()*30);c.lineTo(x+(rr()-.5)*50,y+40+rr()*40);stk(c,1.6,'rgba(2,10,18,.7)');}
      for(let k=0;k<26;k++){const x=p[1][0]-20+rr()*(p[3][0]-p[1][0]+40),y=p[2][1]+rr()*60,r=3+rr()*9;c.fillStyle=['#3d2a3f','#2f3d2a','#4a3b2a','#21404a'][k%4];c.globalAlpha=.85;c.beginPath();c.ellipse(x,y,r,r*.7,0,0,TAU);c.fill();c.globalAlpha=1;
        c.fillStyle='rgba(150,210,225,.22)';c.beginPath();c.ellipse(x-r*.3,y-r*.3,r*.35,r*.22,0,0,TAU);c.fill();}
      for(let k=0;k<5;k++){const x=p[1][0]+rr()*(p[3][0]-p[1][0]),y=p[2][1]+10+rr()*30;for(let j=0;j<14;j++){const a=-Math.PI+j/13*Math.PI;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*14,y+Math.sin(a)*14);stk(c,1.1,'#06121c',.9);}c.fillStyle='#06121c';c.beginPath();c.arc(x,y,5,0,TAU);c.fill();}});});
  const fan=(x,y,s,a,col)=>{const r=rng(Math.floor(x));const br=(x0,y0,ang,len,d)=>{if(d>5||len<6)return;const x1=x0+Math.cos(ang)*len,y1=y0+Math.sin(ang)*len;
    c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo((x0+x1)/2+(r()-.5)*len*.3,(y0+y1)/2,x1,y1);stk(c,Math.max(1,4.5-d*.8)*s,col,.9);
    br(x1,y1,ang-.32-r()*.2,len*.78,d+1);br(x1,y1,ang+.32+r()*.2,len*.78,d+1);};br(x,y,a,70*s,0);};
  fan(170,1600,1,-Math.PI/2-.1,'#5b2a4a');fan(880,1620,.9,-Math.PI/2+.12,'#2c5560');fan(520,1660,.7,-Math.PI/2,'#3d2e52');
  const rf=rng(3);for(let i=0;i<22;i++){const x=80+rf()*920,y=1380+rf()*220,s=6+rf()*5;c.fillStyle=rgba('#0d4b6d',.8);c.beginPath();c.ellipse(x,y,s,s*.42,0,0,TAU);c.fill();
    c.beginPath();c.moveTo(x+s*.9,y);c.lineTo(x+s*1.6,y-s*.5);c.lineTo(x+s*1.6,y+s*.5);c.closePath();c.fill();}}
function sh13Front(c,t){
  // взвесь; рядом с акулой — крупнее и размыто (ближе к маске)
  const rp=rng(21);for(let i=0;i<260;i++){const x0=rp()*W,y0=rp()*H,x=(x0+Math.sin(t*.6+i)*6+t*4)%W,y=(y0-t*(3+i%5)+H)%H,r=rp()<.9?.8+rp()*1.6:3+rp()*5;c.fillStyle=`rgba(210,240,255,${r>3?.12:.25+rp()*.35})`;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  softLayer(c,5,x=>{const r=rng(77);for(let i=0;i<18;i++){const px=120+r()*840,py=520+r()*700,rr=5+r()*11;x.fillStyle=`rgba(215,245,255,${.16+r()*.16})`;x.beginPath();x.arc(px,py,rr,0,TAU);x.fill();}},.5);
  const rb=rng(8);for(let i=0;i<46;i++){const u0=rb(),r=3+rb()*rb()*30,u=(u0+t*(.05+r*.004))%1,x=870+Math.sin(u*14)*40+rb()*90+Math.sin(t*3+i)*2,y=1880-u*1750;
    c.fillStyle=RG(c,x,y,r*.2,r,[[0,'rgba(200,240,255,.05)'],[.75,'rgba(200,240,255,.12)'],[.92,'rgba(235,252,255,.75)'],[1,'rgba(235,252,255,0)']]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(x-r*.35,y-r*.38,Math.max(.8,r*.16),0,TAU);c.fill();}}
function sh13Mask(c){c.save();
  for(let i=0;i<14;i++){c.beginPath();c.rect(-10,-10,W+20,H+20);c.roundRect(46+i*3,70+i*3,W-92-i*6,H-150-i*6,150-i*2);c.fillStyle=`rgba(2,6,10,${i===0?1:.07})`;c.fill('evenodd');}
  c.beginPath();c.rect(-10,-10,W+20,H+20);c.roundRect(46,70,W-92,H-150,150);c.fillStyle='#020509';c.fill('evenodd');
  c.fillStyle='#03080d';c.beginPath();c.moveTo(380,H);c.bezierCurveTo(400,1760,470,1716,540,1716);c.bezierCurveTo(610,1716,680,1760,700,H);c.fill();
  c.strokeStyle='rgba(120,170,200,.22)';c.lineWidth=3;c.beginPath();c.moveTo(392,H-20);c.bezierCurveTo(412,1770,476,1730,540,1730);c.bezierCurveTo(604,1730,668,1770,688,H-20);c.stroke();
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,90,140,420,520,[[0,'rgba(255,255,255,.16)'],[1,'rgba(255,255,255,0)']]);c.beginPath();c.moveTo(70,260);c.lineTo(260,90);c.lineTo(330,90);c.lineTo(80,380);c.closePath();c.fill();
  c.restore();}
// стая вдали: та же модель, мельче и в синеве
const SH13SCHOOL=[[-8,24,-26,.1,.6],[-2,27,-30,-.08,.2],[5,25,-27,.16,1.1],[10,21,-28,.05,1.9],[-12,19,-24,.02,2.6],[14,28,-34,.12,3.1],[1,20,-22,-.12,3.7],
  [-5,17,-20,.18,.9],[7,17.5,-21,.03,2.2],[-15,26,-33,.1,4.4],[16,20,-25,.2,1.4],[-1,31,-38,0,2.9],[-4,34,-20,.05,1.7],[6,30,-24,.12,2.4],[12,27,-19,-.05,.4]];
const SH13PALF={dor:[[40,98,130],[30,84,116],[22,70,100]],ven:[[52,112,142],[40,98,128],[30,84,114]],dark:[[22,62,88],[18,54,78],[14,46,68]],
  eye:[[8,20,30],[8,20,30],[8,20,30]],rim:[120,190,215],caus:[80,150,180],mouth:[20,50,70]};
function sh13School(c,cam,t){SH13SCHOOL.slice().sort((a,b)=>a[2]-b[2]).forEach(([x,y,z,yaw,ph])=>{
    drawShark13(c,cam,{C:V3.a([x,y,z],V3.k(V3.n([-1,.08+yaw*.3,yaw]),.5*t)),fwd:V3.n([-1,.08+yaw*.3,yaw]),up:V3.rot([0,1,0],V3.n([-1,0,yaw]),.25),sc:.026,t:t+ph,sw:.9,lod:.4,ss:2,rs:0,ri:0,pal:SH13PALF,
      fog:d=>Math.max(0,Math.min(.9,.42+(d-28)*.018))});});}
const SH13POSE={C:[-.02,2.05,-3.65],fwd:[-1,.2,.15],roll:.65,turn:.5,ph:.35,sc:.026};
PR13.shark=(c,t)=>{const cam=SH13CAM(),P=Object.assign({},SH13POSE,JSON.parse(Q.get('pose')||'{}'));
  sh13Water(c);sh13Rays(c,'back');sh13School(c,cam,t);sh13Reef(c);
  // главная: свет сверху — от окна поверхности
  let up=[0,1,0];const f=V3.n(P.fwd);if(P.roll)up=V3.rot(up,f,P.roll);
  const C=V3.a(P.C,V3.k(f,.3*(t-1)));
  drawShark13(c,cam,{C,fwd:f,up,sc:P.sc,t:(P.ph??1)+t-1,turn:P.turn||0,sw:1,ss:2,ri:+(Q.get('ri')??0),L:V3.n([-.12,1,.2]),fog:(d,e)=>Math.max(0,Math.min(.4,.06+(d-3.6)*.12))});
  sh13Rays(c,'front');sh13Front(c,t);
  finP(c,t,{warm:'#7fd6c9',cool:'#06263f',ga:.1,vig:.35,bloom:.18});sh13Mask(c);};
