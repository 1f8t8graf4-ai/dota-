"use strict";
/* «Александр» v5 — ткань на физике (02.12; Андрей: «плащ — текстура, которая двигается не как плащ, вещи по-другому двигаются»).
   Плащ, флаг, знамя — сетка точек в 3D (метры, y вниз, z — к зрителю), связи «как у ткани» (соседи, диагонали, через одну),
   тяжесть, воздух давит на каждую клетку по нормали (поэтому плащ полощется и тянется за всадником), тело и конь — капсулы,
   сквозь них ткань не проходит. Счёт идёт мелкими одинаковыми шагами от начала сцены, поэтому кадр одинаков, с какого места
   его ни считай (рендер в несколько потоков, кадры вразнобой).
   clothAt(key,t,spec) — состояние на время t; clothDraw(c,st,o) — нарисовать; clothSpecCape / clothSpecFlag — готовые ткани. */
const CLOTH_DT=1/180,CLOTH={};
const v3=(x,y,z)=>[x,y,z],v3a=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],v3s=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],v3k=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
const v3d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],v3x=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],v3n=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return [a[0]/l,a[1]/l,a[2]/l];};

/* ---------- ядро ---------- */
// spec: nx, ny, init(i,j)->[x,y,z] (форма в покое), pins(t)->[[индекс,[x,y,z]],…], wind(t,x,y,z)->[vx,vy,vz],
//       caps(t)->[{a,b,r}] (капсулы-препятствия), g (9.81), aero (сила воздуха), damp, iters, t0, pre (сек. «осесть» до t0)
function clothNew(spec){const nx=spec.nx,ny=spec.ny,N=nx*ny,P=new Float64Array(N*3),Q=new Float64Array(N*3);
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const p=spec.init(i,j),k=(j*nx+i)*3;P[k]=Q[k]=p[0];P[k+1]=Q[k+1]=p[1];P[k+2]=Q[k+2]=p[2];}
  const C=[],add=(a,b,w)=>{const ka=a*3,kb=b*3;C.push(a,b,Math.hypot(P[ka]-P[kb],P[ka+1]-P[kb+1],P[ka+2]-P[kb+2]),w);};
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const id=j*nx+i;
    if(i<nx-1)add(id,id+1,1);if(j<ny-1)add(id,id+nx,1);
    if(i<nx-1&&j<ny-1){add(id,id+nx+1,.7);add(id+1,id+nx,.7);}
    if(i<nx-2)add(id,id+2,spec.bend??.22);if(j<ny-2)add(id,id+2*nx,spec.bend??.22);}
  return {nx,ny,N,P,Q,C:new Float64Array(C),pin:new Uint8Array(N),n:-1,spec};}
function clothStep(S,t){const sp=S.spec,P=S.P,Q=S.Q,N=S.N,nx=S.nx,ny=S.ny,dt=CLOTH_DT,dt2=dt*dt,g=sp.g??9.81,damp=sp.damp??.012,aero=sp.aero??2.2;
  const pins=sp.pins(t),pin=S.pin;pin.fill(0);
  // сила воздуха — по клеткам, по нормали (а не просто «сдвиг»): поэтому ткань полощется
  const F=S.F||(S.F=new Float64Array(N*3));F.fill(0);
  for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const a=(j*nx+i)*3,b=a+3,d=a+nx*3,e=d+3;
    const ux=P[e]-P[a],uy=P[e+1]-P[a+1],uz=P[e+2]-P[a+2],wx=P[d]-P[b],wy=P[d+1]-P[b+1],wz=P[d+2]-P[b+2];
    let nxv=uy*wz-uz*wy,nyv=uz*wx-ux*wz,nzv=ux*wy-uy*wx;const ar=Math.hypot(nxv,nyv,nzv)*.5||1e-9;nxv/=ar*2;nyv/=ar*2;nzv/=ar*2;
    const cx=(P[a]+P[b]+P[d]+P[e])/4,cy=(P[a+1]+P[b+1]+P[d+1]+P[e+1])/4,cz=(P[a+2]+P[b+2]+P[d+2]+P[e+2])/4;
    const vx=(P[a]-Q[a]+P[b]-Q[b]+P[d]-Q[d]+P[e]-Q[e])/(4*dt),vy=(P[a+1]-Q[a+1]+P[b+1]-Q[b+1]+P[d+1]-Q[d+1]+P[e+1]-Q[e+1])/(4*dt),vz=(P[a+2]-Q[a+2]+P[b+2]-Q[b+2]+P[d+2]-Q[d+2]+P[e+2]-Q[e+2])/(4*dt);
    const w=sp.wind?sp.wind(t,cx,cy,cz):[0,0,0],rx=vx-w[0],ry=vy-w[1],rz=vz-w[2],vn=rx*nxv+ry*nyv+rz*nzv,f=-aero*Math.abs(vn)*vn*.25;
    for(const k of [a,b,d,e]){F[k]+=f*nxv;F[k+1]+=f*nyv;F[k+2]+=f*nzv;}}
  for(let k=0;k<N;k++){const o=k*3,x=P[o],y=P[o+1],z=P[o+2];
    const nxp=x+(x-Q[o])*(1-damp)+F[o]*dt2,nyp=y+(y-Q[o+1])*(1-damp)+(g+F[o+1])*dt2,nzp=z+(z-Q[o+2])*(1-damp)+F[o+2]*dt2;
    Q[o]=x;Q[o+1]=y;Q[o+2]=z;P[o]=nxp;P[o+1]=nyp;P[o+2]=nzp;}
  let pvx=0,pvy=0,pvz=0;for(const [id,p] of pins){const o=id*3;P[o]=p[0];P[o+1]=p[1];P[o+2]=p[2];pin[id]=1;pvx+=p[0];pvy+=p[1];pvz+=p[2];}if(pins.length)S.pv=[pvx/pins.length,pvy/pins.length,pvz/pins.length];
  const C=S.C,nc=C.length,caps=sp.caps?sp.caps(t):[],it=sp.iters??12;
  for(let r=0;r<it;r++){
    for(let q=0;q<nc;q+=4){const a=C[q],b=C[q+1],L=C[q+2],wgt=C[q+3],ka=a*3,kb=b*3;
      const dx=P[kb]-P[ka],dy=P[kb+1]-P[ka+1],dz=P[kb+2]-P[ka+2],d=Math.hypot(dx,dy,dz)||1e-9;let df=(d-L)/d*wgt;
      if(wgt<.5&&d<L)continue; // связь «через одну» не толкает — ткань мнётся в складки, а не держит форму палки
      const pa=pin[a],pb=pin[b];if(pa&&pb)continue;const ma=pa?0:pb?1:.5,mb=pb?0:pa?1:.5;
      P[ka]+=dx*df*ma;P[ka+1]+=dy*df*ma;P[ka+2]+=dz*df*ma;P[kb]-=dx*df*mb;P[kb+1]-=dy*df*mb;P[kb+2]-=dz*df*mb;}
    for(const cp of caps){const ab=v3s(cp.b,cp.a),l2=v3d(ab,ab)||1e-9;
      for(let k=0;k<N;k++){if(pin[k])continue;const o=k*3,px=P[o]-cp.a[0],py=P[o+1]-cp.a[1],pz=P[o+2]-cp.a[2];
        const u=cl((px*ab[0]+py*ab[1]+pz*ab[2])/l2,0,1),qx=px-ab[0]*u,qy=py-ab[1]*u,qz=pz-ab[2]*u,dd=Math.hypot(qx,qy,qz);
        if(dd<cp.r&&dd>1e-6){const m=(cp.r-dd)/dd;P[o]+=qx*m;P[o+1]+=qy*m;P[o+2]+=qz*m;Q[o]+=qx*m*.5;Q[o+1]+=qy*m*.5;Q[o+2]+=qz*m*.5;}}}
    for(const [id,p] of pins){const o=id*3;P[o]=p[0];P[o+1]=p[1];P[o+2]=p[2];}}
  if(sp.floor!==undefined)for(let k=0;k<N;k++){const o=k*3;if(P[o+1]>sp.floor){P[o+1]=sp.floor;Q[o]=P[o]-(P[o]-Q[o])*.5;Q[o+2]=P[o+2]-(P[o+2]-Q[o+2])*.5;}}}
// состояние ткани на время t: шагами по сетке времени от t0 (кэш на поток; назад во времени — пересчёт с начала)
function clothAt(key,t,spec){const t0=spec.t0||0,n=Math.max(0,Math.round((t-t0)/CLOTH_DT));let S=CLOTH[key];
  if(!S||S.n>n||S.sig!==spec.sig){S=clothNew(spec);S.sig=spec.sig;const pre=Math.round((spec.pre??1.6)/CLOTH_DT);
    for(let q=0;q<pre;q++)clothStep(S,t0);S.n=0;CLOTH[key]=S;}
  while(S.n<n){S.n++;clothStep(S,t0+S.n*CLOTH_DT);}
  return S;}

/* ---------- рисование ---------- */
// o: ox,oy — экранная точка мирового (0,0,0); s — пикселей на метр; yaw — поворот вокруг вертикали (рад);
//    col, back (изнанка), trim (кайма; null — без), light [x,y,z] (откуда свет), rim (цвет контрового света), rimK, amb
function clothProj(S,o){const P=S.P,N=S.N,cy=Math.cos(o.yaw||0),sy=Math.sin(o.yaw||0),cp=Math.cos(o.pitch||0),spt=Math.sin(o.pitch||0),R=new Float64Array(N*3),pv=o.pv||S.pv||[0,0,0],cx=o.cx||0;
  // поворот вокруг точки крепления (pv), а не вокруг нуля мира: ткань остаётся на плечах. yaw — вокруг вертикали, pitch — камера чуть сверху
  for(let k=0;k<N;k++){const a=k*3,x=P[a]-pv[0],y=P[a+1]-pv[1],z=P[a+2]-pv[2],xr=x*cy+z*sy,zr=-x*sy+z*cy,y2=y*cp+zr*spt,z2=zr*cp-y*spt;
    R[a]=o.ox+(pv[0]-cx+xr)*o.s;R[a+1]=o.oy+(pv[1]+y2)*o.s;R[a+2]=z2+pv[2];}
  return R;}
function clothNormals(S,R,sc){const nx=S.nx,ny=S.ny,Nv=new Float64Array(S.N*3);
  for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const a=(j*nx+i)*3,b=a+3,d=a+nx*3,e=d+3;
    // нормаль клетки в экранных координатах (x вправо, y вниз, z к зрителю)
    const ux=R[e]-R[a],uy=R[e+1]-R[a+1],uz=(R[e+2]-R[a+2])*sc,wx=R[d]-R[b],wy=R[d+1]-R[b+1],wz=(R[d+2]-R[b+2])*sc;
    const n=[uy*wz-uz*wy,uz*wx-ux*wz,ux*wy-uy*wx];for(const k of [a,b,d,e]){Nv[k]+=n[0];Nv[k+1]+=n[1];Nv[k+2]+=n[2];}}
  for(let k=0;k<S.N;k++){const a=k*3,l=Math.hypot(Nv[a],Nv[a+1],Nv[a+2])||1;Nv[a]/=l;Nv[a+1]/=l;Nv[a+2]/=l;}
  return Nv;}
function clothDraw(c,S,o){const R=clothProj(S,o),Nv=clothNormals(S,R,o.s),nx=S.nx,ny=S.ny,L=v3n(o.light||[-.35,-.7,.6]),amb=o.amb??.38,col=hexRGB(o.col||'#a3121f'),bk=hexRGB(o.back||mixh(o.col||'#a3121f','#000000',.35)),rim=o.rim?hexRGB(o.rim):null;
  const Qs=[];for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const a=(j*nx+i)*3,b=a+3,d=a+nx*3,e=d+3;Qs.push([(R[a+2]+R[b+2]+R[d+2]+R[e+2])/4,a,b,d,e,i,j]);}
  Qs.sort((p,q)=>p[0]-q[0]);if(o.pass){const zc=o.zcut??0;for(let q=Qs.length-1;q>=0;q--){const f=Qs[q][0]>=zc;if((o.pass==='front')!==f)Qs.splice(q,1);}}c.save();if(o.alpha!==undefined)c.globalAlpha=o.alpha;c.lineJoin='round';
  for(const [,a,b,d,e,i,j] of Qs){let n=[(Nv[a]+Nv[b]+Nv[d]+Nv[e])/4,(Nv[a+1]+Nv[b+1]+Nv[d+1]+Nv[e+1])/4,(Nv[a+2]+Nv[b+2]+Nv[d+2]+Nv[e+2])/4];
    // какую сторону видим: лицо или изнанку (по обходу на экране)
    const cr=(R[b]-R[a])*(R[d+1]-R[a+1])-(R[b+1]-R[a+1])*(R[d]-R[a]),front=(o.flip?-cr:cr)>=0,base=front?col:bk;if(!front)n=v3k(n,-1);if(n[2]<0)n=v3k(n,-1);
    const lam=Math.max(0,v3d(v3n(n),L)),k=amb+(1-amb)*lam,edge=1-Math.abs(n[2]);let r=base[0]*k,g=base[1]*k,bl=base[2]*k;
    if(rim&&edge>.35){const rk=(edge-.35)/.65*(o.rimK??.55)*Math.max(0,-n[0]*(o.rimSide??1)+.3);r+=(rim[0]-r)*rk;g+=(rim[1]-g)*rk;bl+=(rim[2]-bl)*rk;}
    const fs=`rgb(${r|0},${g|0},${bl|0})`;c.fillStyle=fs;c.strokeStyle=fs;c.lineWidth=.9;
    c.beginPath();c.moveTo(R[a],R[a+1]);c.lineTo(R[b],R[b+1]);c.lineTo(R[e],R[e+1]);c.lineTo(R[d],R[d+1]);c.closePath();c.fill();c.stroke();}
  if(o.trim){const tr=hexRGB(o.trim),wdt=(o.trimW||.022)*o.s;c.lineCap='round';
    const edgeLine=(ids)=>{for(let q=0;q<ids.length-1;q++){const a=ids[q]*3,b=ids[q+1]*3,n=Nv[a+2]+Nv[b+2],k=.55+.45*Math.min(1,Math.abs(n));c.strokeStyle=`rgb(${tr[0]*k|0},${tr[1]*k|0},${tr[2]*k|0})`;c.lineWidth=wdt;c.beginPath();c.moveTo(R[a],R[a+1]);c.lineTo(R[b],R[b+1]);c.stroke();}};
    const hem=[];for(let i=0;i<nx;i++)hem.push((ny-1)*nx+i);edgeLine(hem);
    if(o.trimSides){const l=[],r=[];for(let j=0;j<ny;j++){l.push(j*nx);r.push(j*nx+nx-1);}edgeLine(l);edgeLine(r);}}
  c.restore();return R;}
function hexRGB(h){if(h.startsWith('rgb'))return h.match(/[\d.]+/g).slice(0,3).map(Number);const x=h.replace('#','');return [parseInt(x.slice(0,2),16),parseInt(x.slice(2,4),16),parseInt(x.slice(4,6),16)];}

/* ---------- готовые ткани ---------- */
// Плащ на плечах. body(t) -> {sh:[x,y,z] середина плеч сзади, pel:[x,y,z], fwd: +1 смотрит вправо, half: полуширина плеч (м)}
// o: L (длина, м), W (ширина низа, м), nx, ny, wind(t,x,y,z), extra caps (конь), t0, key-сигнатура
function clothSpecCape(body,o={}){const nx=o.nx||9,ny=o.ny||14,L=o.L||1.05,Wb=o.W||.9,b0=body(o.t0||0);
  const pinRow=t=>{const B=body(t),hw=B.half||.2,f=B.fwd||1,res=[];for(let i=0;i<nx;i++){const u=i/(nx-1),a=Math.PI*(u-.5)*.95; // дуга вокруг шеи сзади
      res.push([i,[B.sh[0]-f*(.05+Math.cos(a)*.07),B.sh[1]+Math.abs(Math.sin(a))*.025,B.sh[2]+Math.sin(a)*hw]]);}return res;};
  return {nx,ny,t0:o.t0||0,pre:o.pre??1.8,sig:o.sig||'cape',bend:o.bend??.18,aero:o.aero??2.4,damp:o.damp??.014,iters:o.iters??12,floor:o.floor,
    init:(i,j)=>{const u=i/(nx-1),v=j/(ny-1),a=Math.PI*(u-.5)*.95,f=b0.fwd||1,hw=lp(b0.half||.2,Wb/2,v);return [b0.sh[0]-f*(.08+.06*v),b0.sh[1]+v*L,b0.sh[2]+Math.sin(a)*hw];},
    pins:pinRow,wind:o.wind,
    caps:t=>{const B=body(t),r=[{a:[B.sh[0],B.sh[1]+.04,B.sh[2]],b:[B.pel[0],B.pel[1]+.12,B.pel[2]],r:B.r||.17}];return o.caps?r.concat(o.caps(t)):r;}};}
// Флаг на древке: top, bottom — концы прибитой стороны [x,y,z]; W — длина полотна (м), H — высота; wind(t,…)
function clothSpecFlag(top,bot,o={}){const nx=o.nx||13,ny=o.ny||8,W=o.W||1.2,dir=o.dir||1;
  return {nx,ny,t0:o.t0||0,pre:o.pre??2.2,sig:o.sig||'flag',bend:o.bend??.25,aero:o.aero??2.0,damp:o.damp??.012,iters:o.iters??10,
    init:(i,j)=>{const v=j/(ny-1),u=i/(nx-1),p=[lp(top[0],bot[0],v),lp(top[1],bot[1],v),lp(top[2],bot[2],v)];return [p[0]+dir*u*W,p[1]+u*W*.02,p[2]];},
    pins:t=>{const T=typeof top==='function'?top(t):top,B=typeof bot==='function'?bot(t):bot,res=[];for(let j=0;j<ny;j++){const v=j/(ny-1);res.push([j*nx,[lp(T[0],B[0],v),lp(T[1],B[1],v),lp(T[2],B[2],v)]]);}return res;},
    wind:o.wind||((t,x,y,z)=>[dir*(o.v??6)*(1+.28*Math.sin(t*1.7+y*.9)+.16*Math.sin(t*3.3+x*1.3)),.4*Math.sin(t*2.1+x),.9*Math.sin(t*1.3+x*.7)])};}
// ветер с порывами — общий для сцены
function windGust(v,dir,o={}){return (t,x,y,z)=>{const g=1+(o.g??.3)*Math.sin(t*1.3+y*.7+x*.2)+(o.g2??.15)*Math.sin(t*3.1+x*1.1);return [dir[0]*v*g,dir[1]*v*g+(o.up??.0),dir[2]*v*g+.6*Math.sin(t*1.7+x*.5)];};}

/* ---------- цельная форма (02.12; Gemini: «конь собран из кусков — швы, шарниры, колпачки») ----------
   Все куски одной формы заливаются одним цветом в маску (одна картинка), и уже поверх слитого силуэта кладутся:
   цветные зоны (копыта, грива, звезда), мягкие полутона мышц, один общий свет, одна внутренняя тень и одна кромка света —
   строго по внешнему контуру. Перекрытия внутри силуэта (нога перед грудью, голова перед шеей) — только мягкой тенью, без линий.
   formMerge(c, polys, col, o): polys — выпуклые многоугольники в координатах холста; o — как у shp (d,h,v,i,r,ib,id,rb,rd)
   + regions:[{polys,col}], paint(g) — до света, post(g) — после кромки, occl:[{polys,excl,onto,a,blur,dx,dy}]. */
const FMC=[];
function fmCv(i,w,h){let cv=FMC[i];if(!cv)cv=FMC[i]=document.createElement('canvas');if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}const g=cv.getContext('2d');
  g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.shadowColor='rgba(0,0,0,0)';g.shadowBlur=0;g.shadowOffsetX=0;g.shadowOffsetY=0;g.clearRect(0,0,w,h);return [cv,g];}
function fillPolys(g,polys){g.beginPath();for(const q of polys){if(!q||q.length<3)continue;g.moveTo(q[0][0],q[0][1]);for(let i=1;i<q.length;i++)g.lineTo(q[i][0],q[i][1]);g.closePath();}g.fill();}
function polysBox(polys){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const q of polys){if(!q)continue;for(const p of q){if(p[0]<x0)x0=p[0];if(p[1]<y0)y0=p[1];if(p[0]>x1)x1=p[0];if(p[1]>y1)y1=p[1];}}return [x0,y0,x1,y1];}
// рамка слоя в пикселях холста под фигуру/форму
function fmBox(c,b,mU){const T=c.getTransform(),k=Math.sqrt(Math.abs(T.a*T.d-T.b*T.c))||1,tp=(x,y)=>[T.a*x+T.c*y+T.e,T.b*x+T.d*y+T.f],cs=[tp(b[0]-mU,b[1]-mU),tp(b[2]+mU,b[1]-mU),tp(b[2]+mU,b[3]+mU),tp(b[0]-mU,b[3]+mU)];
  const CW=c.canvas.width,CH=c.canvas.height;let X0=Math.floor(Math.min(...cs.map(p=>p[0]))),Y0=Math.floor(Math.min(...cs.map(p=>p[1]))),X1=Math.ceil(Math.max(...cs.map(p=>p[0]))),Y1=Math.ceil(Math.max(...cs.map(p=>p[1])));
  X0=Math.max(X0,-300);Y0=Math.max(Y0,-300);X1=Math.min(X1,CW+300);Y1=Math.min(Y1,CH+300);const fb=[tp(b[0],b[1]),tp(b[2],b[3])];
  return {T,k,X0,Y0,w:X1-X0,h:Y1-Y0,M:[T.a,T.b,T.c,T.d,T.e-X0,T.f-Y0],cx:(fb[0][0]+fb[1][0])/2-X0,cy:(fb[0][1]+fb[1][1])/2-Y0,R:Math.hypot(fb[1][0]-fb[0][0],fb[1][1]-fb[0][1])*.5+1};}
// один свет на всю форму: градиенты по маске, одна внутренняя тень и одна кромка по внешнему контуру
function fmLight(ga,A,X,o,ci){const {w,h,k,cx,cy,R}=X,BIG=w+h+200,ll=Math.hypot(LT.x,LT.y)||1,lx=LT.x/ll,ly=LT.y/ll,d=o.d??.42,hi=o.h??.26,v=o.v??.2,ib=o.ib??12,id=o.id??7,rb=o.rb??4,rd=o.rd??3.5;
  ga.setTransform(1,0,0,1,0,0);ga.globalCompositeOperation='source-over';
  const over=(paint,mode)=>{const [B,gb]=fmCv(ci,w,h);paint(gb);gb.globalCompositeOperation='destination-in';gb.drawImage(A,0,0);ga.save();ga.globalCompositeOperation=mode;ga.drawImage(B,0,0);ga.restore();};
  if(d>0)over(g=>{g.fillStyle=LG(g,cx+lx*R,cy+ly*R,cx-lx*R,cy-ly*R,[[0,'#ffffff'],[o.dk??.36,'#ffffff'],[1,mixc('#ffffff',o.sc||LT.sh,d)]]);g.fillRect(0,0,w,h);},'multiply');
  if(v>0)over(g=>{g.fillStyle=LG(g,cx,cy-R,cx,cy+R,[[0,'#ffffff'],[o.vk??.42,'#ffffff'],[1,mixc('#ffffff','#1c0e1a',v)]]);g.fillRect(0,0,w,h);},'multiply');
  if(hi>0)over(g=>{g.fillStyle=LG(g,cx+lx*R,cy+ly*R,cx+lx*R*.05,cy+ly*R*.05,[[0,rgba(o.lc||LT.col,hi)],[1,rgba(o.lc||LT.col,0)]]);g.fillRect(0,0,w,h);},'screen');
  const iA=o.i??.3,rA=o.r??.42;
  if(iA>0||rA>0){const [O,go]=fmCv(ci+1,w,h);go.fillStyle='#fff';go.fillRect(0,0,w,h);go.globalCompositeOperation='destination-out';go.drawImage(A,0,0);
    ga.save();ga.globalCompositeOperation='source-atop';
    if(iA>0){ga.shadowColor=rgba(o.ic||LT.sh,iA);ga.shadowBlur=ib*k;ga.shadowOffsetX=BIG+LT.x*id*k;ga.shadowOffsetY=LT.y*id*k;ga.drawImage(O,-BIG,0);}
    if(rA>0){ga.shadowColor=rgba(o.rc||LT.col,rA);ga.shadowBlur=rb*k;ga.shadowOffsetX=BIG-LT.x*rd*k;ga.shadowOffsetY=-LT.y*rd*k;ga.drawImage(O,-BIG,0);}
    ga.restore();}}
function formMerge(c,polys,col,o={}){const b=polysBox(polys);if(!(b[2]>b[0]&&b[3]>b[1]))return null;
  const ib=o.ib??12,id=o.id??7,rb=o.rb??4,rd=o.rd??3.5,X=fmBox(c,b,Math.max(ib+id,rb+rd)*2+8),{k,w,h,M}=X;if(w<2||h<2)return null;const BIG=w+h+200;
  const [A,ga]=fmCv(0,w,h);ga.setTransform(...M);ga.fillStyle=col;fillPolys(ga,polys);
  ga.globalCompositeOperation='source-atop';if(o.regions)for(const R of o.regions){if(!R.polys||!R.polys.length)continue;ga.save();if(R.blur)ga.filter=`blur(${R.blur*k}px)`;ga.globalAlpha=R.a??1;ga.fillStyle=R.col;fillPolys(ga,R.polys);ga.restore();}
  if(o.paint){ga.save();o.paint(ga,k);ga.restore();}
  fmLight(ga,A,X,o,1);
  if(o.occl)for(const Q of o.occl){if(!Q.polys||!Q.polys.length)continue;const [C,gc]=fmCv(2,w,h);gc.setTransform(...M);gc.fillStyle='#000';fillPolys(gc,Q.polys);gc.setTransform(1,0,0,1,0,0);
    const [D,gd]=fmCv(1,w,h);gd.shadowColor=rgba(Q.col||'#000000',Q.a??.4);gd.shadowBlur=(Q.blur??6)*k;gd.shadowOffsetX=BIG+(Q.dx||0)*k;gd.shadowOffsetY=(Q.dy||0)*k;gd.drawImage(C,-BIG,0);
    gd.shadowColor='rgba(0,0,0,0)';gd.shadowBlur=0;gd.shadowOffsetX=0;gd.shadowOffsetY=0;gd.globalCompositeOperation='destination-out';gd.setTransform(...M);gd.fillStyle='#000';fillPolys(gd,Q.excl||Q.polys);
    if(Q.onto){const [E,ge]=fmCv(3,w,h);ge.setTransform(...M);ge.fillStyle='#000';fillPolys(ge,Q.onto);gd.setTransform(1,0,0,1,0,0);gd.globalCompositeOperation='destination-in';gd.drawImage(E,0,0);}
    gd.setTransform(1,0,0,1,0,0);ga.save();ga.globalCompositeOperation='source-atop';ga.drawImage(D,0,0);ga.restore();}
  if(o.post){ga.save();ga.setTransform(...M);ga.globalCompositeOperation='source-atop';o.post(ga,k);ga.restore();}
  c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(A,X.X0,X.Y0);c.restore();
  return polysPath(polys);}
/* плоский режим для фигур (люди): shp/fl только заливают цветом, а под каждым куском — мягкая тень на то, что уже нарисовано
   позади (тень падает только на уже закрашенное). Свет, внутренняя тень и кромка — потом, один раз на весь силуэт (formFlat). */
var FLAT5=null;
function flatFill(c,p,col,o){const A=FLAT5;if(A.ao>0&&o.ao!==0){const [lx,ly]=ldir(c);c.save();c.globalCompositeOperation='source-atop';c.filter=`blur(${A.blur}px)`;c.fillStyle=rgba(A.aoc,A.ao);c.translate(-lx*A.off,-ly*A.off);c.fill(p);c.restore();}
  c.save();c.fillStyle=col;c.fill(p);c.restore();}
function formFlat(c,b,draw,o={}){const ib=o.ib??12,id=o.id??7,rb=o.rb??4,rd=o.rd??3.5,X=fmBox(c,b,Math.max(ib+id,rb+rd)*2+8),{w,h,M}=X;if(w<2||h<2)return;
  const [A,ga]=fmCv(4,w,h);ga.setTransform(...M);const prev=FLAT5;FLAT5={ao:o.ao??.22,blur:o.aoBlur??4,off:o.aoOff??2,aoc:o.aoc||'#1a0a12'};
  try{draw(ga);}finally{FLAT5=prev;}
  fmLight(ga,A,X,o,5);
  if(o.fade){ga.save();ga.setTransform(...M);ga.globalCompositeOperation='destination-out';const g=ga.createLinearGradient(0,o.fade[0],0,o.fade[1]);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,1)');ga.fillStyle=g;ga.fillRect(b[0]-1e4,o.fade[0],2e4,1e4);ga.restore();}
  c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(A,X.X0,X.Y0);c.restore();}
