"use strict";
/* «Духless» — пробы в 3D, как акула (29.11; Андрей: «делай випку и договор», «попробуй сделать так»).
   Места и предметы — 3D-модели: свой растр (тона по свету, один общий контур, тени от предметов, дымка по глубине).
   Люди — nightB (gv11.js) плоско, стоят в комнате по глубине; руки — по точкам в 3D (плечо → локоть на столе → кисть),
   одним куском с плечом; кисти крупнее, без «сарделек»; лица разные, тень на лице по форме, а не по линейке.
   Старые файлы не трогаем: gv11.js, ch01*.js, pro13.js только читаются.
   Кадр:  node render.mjs dl3d vip|doc <папка> shots 1,3
   Видео: N=180 node render.mjs dl3d vip|doc out.mp4 */
CLIP.fonts=['900 84px Mont','700 30px Man','800 40px Man','600 24px Man','700 40px Play'];
const D3={};
CLIP.draw=(c,t)=>{const k=Q.get('style')||'vip';(D3[k]||D3.vip)(c,t);};
CLIP.init=async()=>{d3vipBuild();if(typeof d3docBuild==='function')await d3docBuild();};
const d3cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),d3lp=(a,b,k)=>a+(b-a)*k,d3io=x=>{x=d3cl(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;},
  d3ss=x=>{x=d3cl(x);return x*x*(3-2*x);},d3out=x=>1-Math.pow(1-d3cl(x),3);
const d3hex=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
const d3mix=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k];
const d3n=(t,k)=>Math.sin(t*1.7+k*1.9)*.5+Math.sin(t*3.1+k*4.3)*.3+Math.sin(t*5.9+k*2.6)*.2;

/* =====================================================================================
   СЕТКИ
   ===================================================================================== */
// сетка nu×nv: f(i,j)→[x,y,z], g(i,j)→атрибуты; wrap — замкнуть по j; нормали — по соседям (pro13)
function d3grid(nu,nv,f,g,wrap,flip){const V=[],A=[];for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){V.push(f(i,j));A.push(g?g(i,j):[0,0,0]);}
  const T=gridT13(nu,nv,wrap),N=gridN13(V,nu,nv,wrap);if(flip)for(let k=0;k<N.length;k++)N[k]=[-N[k][0],-N[k][1],-N[k][2]];
  return {V,N,A,T};}
// тело вращения: профиль [[r,y],…] снизу вверх; sq — «квадратность» сечения (2 — круг, 5 — скруглённый квадрат)
function d3lathe(prof,seg,o={}){const nu=prof.length;
  return d3grid(nu,seg,(i,j)=>{const a=j/seg*TAU,r=prof[i][0],y=prof[i][1];let k=1;
    if(o.sq){const n=typeof o.sq==='function'?o.sq(i,y):o.sq;k=1/Math.pow(Math.pow(Math.abs(Math.cos(a)),n)+Math.pow(Math.abs(Math.sin(a)),n),1/n);}
    return [r*k*Math.sin(a),y,r*k*Math.cos(a)];},(i,j)=>[j/seg,i/(nu-1),prof[i][1]],true);}
const d3Ry=a=>[[Math.cos(a),0,Math.sin(a)],[0,1,0],[-Math.sin(a),0,Math.cos(a)]];
const d3Rx=a=>[[1,0,0],[0,Math.cos(a),-Math.sin(a)],[0,Math.sin(a),Math.cos(a)]];
const d3Rz=a=>[[Math.cos(a),-Math.sin(a),0],[Math.sin(a),Math.cos(a),0],[0,0,1]];
const d3mm=(A,B)=>A.map(r=>[0,1,2].map(j=>r[0]*B[0][j]+r[1]*B[1][j]+r[2]*B[2][j]));
const d3ap=(R,v)=>[R[0][0]*v[0]+R[0][1]*v[1]+R[0][2]*v[2],R[1][0]*v[0]+R[1][1]*v[1]+R[1][2]*v[2],R[2][0]*v[0]+R[2][1]*v[1]+R[2][2]*v[2]];
// поворот R и сдвиг t (копия сетки)
function d3xf(m,R,t){return {...m,V:m.V.map(v=>{const p=d3ap(R,v);return [p[0]+t[0],p[1]+t[1],p[2]+t[2]];}),N:m.N.map(n=>d3ap(R,n))};}
// плита «скруглённый прямоугольник» (w по x, d по z, радиус r, высота h): верх с UV и бок; низ не нужен
function d3slab(w,d,r,h,o={}){const n=o.n||7,P=[];const hw=w/2-r,hd=d/2-r;
  [[hw,hd,0],[-hw,hd,Math.PI/2],[-hw,-hd,Math.PI],[hw,-hd,Math.PI*1.5]].forEach(([cx,cz,a0])=>{for(let k=0;k<=n;k++){const a=a0+k/n*Math.PI/2;P.push([cx+r*Math.cos(a),cz+r*Math.sin(a),Math.cos(a),Math.sin(a)]);}});
  const top={V:[[0,h,0]],N:[[0,1,0]],A:[[.5,.5,h]],T:[]};P.forEach(p=>{top.V.push([p[0],h,p[1]]);top.N.push([0,1,0]);top.A.push([.5+p[0]/w,.5-p[1]/d,h]);});
  for(let i=1;i<=P.length;i++)top.T.push(0,i,i%P.length+1);
  const ch=o.ch??Math.min(h*.25,r*.4),side={V:[],N:[],A:[],T:[]},rows=[[0,0,0],[h-ch,0,0],[h,-ch,1]];// фаска сверху
  rows.forEach(([y,inset,up],ri)=>P.forEach(p=>{side.V.push([p[0]+p[2]*inset,y,p[1]+p[3]*inset]);const nn=V3.n([p[2],up*.9,p[3]]);side.N.push(nn);side.A.push([0,ri/2,y]);}));
  const np=P.length;for(let ri=0;ri<rows.length-1;ri++)for(let i=0;i<np;i++){const a=ri*np+i,b=ri*np+(i+1)%np,c=(ri+1)*np+i,e=(ri+1)*np+(i+1)%np;side.T.push(a,c,b,b,c,e);}
  return {top,side};}
// тор: кольцо в плоскости xy, лицом к −z; rf(φ) — толщина трубы
function d3torus(R,rf,nu,nv){return d3grid(nu+1,nv,(i,j)=>{const ph=i/nu*TAU,ps=j/nv*TAU,r=rf(ph);return [(R+r*Math.cos(ps))*Math.cos(ph),(R+r*Math.cos(ps))*Math.sin(ph),-r*Math.sin(ps)];},(i,j)=>[i/nu,j/nv,0],true);}
const d3mesh=(g,mat,o={})=>Object.assign(g,{mat},o);

/* =====================================================================================
   МАТЕРИАЛ И СВЕТ: три тона (свет / тень / глубокая тень) с жёсткой границей, контровой свет, блик полосой.
   L: k — направление на ключевой свет, kw; b — точка лампы, bw; amb; ksm/bsm — карты теней
   ===================================================================================== */
function d3M(o){return {c:d3hex(o.c),s:d3hex(o.s),d:d3hex(o.d||o.s),t1:o.t1??.3,t0:o.t0??-.1,rim:o.rim?d3hex(o.rim):null,rimT:o.rimT??.74,rimB:o.rimB??-.05,
  sp:o.sp?d3hex(o.sp):null,spT:o.spT??.97,spK:o.spK?d3hex(o.spK):null,spKT:o.spKT??.985,em:o.em?d3hex(o.em):null,a:o.a??1,fr:o.fr??1,proc:o.proc||null,
  shd:o.shd!==false,kw:o.kw,bw:o.bw,fog:o.fog??1,ss:o.ss?d3hex(o.ss):null,ssP:o.ssP,ssA:o.ssA??.5};}
function d3shade(m,Q,L){const M=m.mat;let c0=M.c,c1=M.s,c2=M.d;
  if(M.proc){const r=M.proc(Q,m,L);if(r===true)return;if(r){c0=r[0];c1=r[1];c2=r[2];}}
  if(M.em){Q.r=M.em[0];Q.g=M.em[1];Q.b=M.em[2];Q.al=1;return;}
  const nx=Q.nx,ny=Q.ny,nz=Q.nz,vx=Q.vx,vy=Q.vy,vz=Q.vz,K=L.k;
  let dk=nx*K[0]+ny*K[1]+nz*K[2];if(L.ksm&&dk>0&&M.shd)dk*=d3smq(L.ksm,Q.px,Q.py,Q.pz);
  let bx=L.b[0]-Q.px,by=L.b[1]-Q.py,bz=L.b[2]-Q.pz;const bl=Math.hypot(bx,by,bz)||1;bx/=bl;by/=bl;bz/=bl;
  let db=nx*bx+ny*by+nz*bz;if(L.bsm&&db>0&&M.shd)db*=d3smq(L.bsm,Q.px,Q.py,Q.pz);
  const lit=Math.max(dk*(M.kw??L.kw),db*(M.bw??L.bw))+(L.amb||0);
  let r,g,b;if(lit>M.t1){r=c0[0];g=c0[1];b=c0[2];}else if(lit>M.t0){r=c1[0];g=c1[1];b=c1[2];}else{r=c2[0];g=c2[1];b=c2[2];}
  const vn=nx*vx+ny*vy+nz*vz;let al=M.a;
  if(M.rim&&db>M.rimB){const f=1-Math.abs(vn);if(f>M.rimT){r=M.rim[0];g=M.rim[1];b=M.rim[2];}}
  if(M.sp||M.spK){const rx=2*vn*nx-vx,ry=2*vn*ny-vy,rz=2*vn*nz-vz;
    if(M.sp&&rx*bx+ry*by+rz*bz>M.spT){r=M.sp[0];g=M.sp[1];b=M.sp[2];al=1;}
    else if(M.spK&&rx*K[0]+ry*K[1]+rz*K[2]>M.spKT){r=M.spK[0];g=M.spK[1];b=M.spK[2];al=1;}}
  if(M.ss){const rx=2*vn*nx-vx,ry=2*vn*ny-vy,rz=2*vn*nz-vz,s=rx*bx+ry*by+rz*bz;if(s>.9){const k=Math.pow((s-.9)/.1,M.ssP||6)*M.ssA;r+=(M.ss[0]-r)*k;g+=(M.ss[1]-g)*k;b+=(M.ss[2]-b)*k;}}
  if(al<1){const f=Math.pow(1-Math.abs(vn),2.2);al=Math.min(1,al+(1-al)*f*M.fr);}
  Q.r=r;Q.g=g;Q.b=b;Q.al=al;}

/* ---------- тени: ортогональная карта глубины вдоль направления света ---------- */
function d3smap(meshes,dir,C,size,res){const d=V3.n(dir),up=Math.abs(d[1])>.9?[1,0,0]:[0,1,0],ex=V3.n(V3.x(up,d)),ey=V3.x(d,ex);
  const Z=new Float32Array(res*res).fill(1e9);
  for(const m of meshes){if(m.noShadow)continue;const n=m.V.length,U=new Float32Array(n),VV=new Float32Array(n),DD=new Float32Array(n);
    for(let i=0;i<n;i++){const p=m.V[i],q0=p[0]-C[0],q1=p[1]-C[1],q2=p[2]-C[2];U[i]=((q0*ex[0]+q1*ex[1]+q2*ex[2])/size+.5)*res;VV[i]=((q0*ey[0]+q1*ey[1]+q2*ey[2])/size+.5)*res;DD[i]=q0*d[0]+q1*d[1]+q2*d[2];}
    const T=m.T;for(let t=0;t<T.length;t+=3){const i=T[t],j=T[t+1],k=T[t+2],ax=U[i],ay=VV[i],bx=U[j],by=VV[j],cx=U[k],cy=VV[k];
      const ar=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay);if(Math.abs(ar)<1e-9)continue;const ia=1/ar;
      const x0=Math.max(0,Math.floor(Math.min(ax,bx,cx))),x1=Math.min(res-1,Math.ceil(Math.max(ax,bx,cx))),y0=Math.max(0,Math.floor(Math.min(ay,by,cy))),y1=Math.min(res-1,Math.ceil(Math.max(ay,by,cy)));
      for(let py=y0;py<=y1;py++)for(let px=x0;px<=x1;px++){const qx=px+.5,qy=py+.5,w0=((bx-qx)*(cy-qy)-(cx-qx)*(by-qy))*ia;if(w0<0)continue;const w1=((cx-qx)*(ay-qy)-(ax-qx)*(cy-qy))*ia;if(w1<0)continue;const w2=1-w0-w1;if(w2<0)continue;
        const z=w0*DD[i]+w1*DD[j]+w2*DD[k],id=py*res+px;if(z<Z[id])Z[id]=z;}}}
  return {Z,res,size,C,ex,ey,d,bias:size/res*1.6};}
// освещённость точки 0…1 (4 соседа)
function d3smq(S,x,y,z){const q0=x-S.C[0],q1=y-S.C[1],q2=z-S.C[2],u=((q0*S.ex[0]+q1*S.ex[1]+q2*S.ex[2])/S.size+.5)*S.res-.5,v=((q0*S.ey[0]+q1*S.ey[1]+q2*S.ey[2])/S.size+.5)*S.res-.5,dd=(q0*S.d[0]+q1*S.d[1]+q2*S.d[2])-S.bias;
  const iu=Math.floor(u),iv=Math.floor(v),fu=u-iu,fv=v-iv,R=S.res;if(iu<0||iv<0||iu>=R-1||iv>=R-1)return 1;
  const s=(a,b)=>dd<=S.Z[b*R+a]?1:0;return (s(iu,iv)*(1-fu)+s(iu+1,iv)*fu)*(1-fv)+(s(iu,iv+1)*(1-fu)+s(iu+1,iv+1)*fu)*fv;}

/* =====================================================================================
   РАСТР: буфер ×ss, глубина, номер предмета; прозрачное стекло — вторым проходом;
   контур — по краю предмета (где дальше другой предмет или пусто) и по сгибам (oi), толщина rs подпикселей;
   дымка по глубине; кадр кладётся поверх уже нарисованного (покрытие — альфа).
   ===================================================================================== */
let D3B=null;
function d3buf(ss){const SW=W*ss,SH=H*ss,NP=SW*SH;if(D3B&&D3B.NP===NP)return D3B;
  D3B={ss,SW,SH,NP,ZB:new Float32Array(NP),CB:new Uint8ClampedArray(NP*3),IB:new Uint16Array(NP),OUT:new Uint8Array(NP),
    TZ:new Float32Array(NP),TI:new Uint16Array(NP),TC:new Uint8ClampedArray(NP*3),TA:new Float32Array(NP),img:new ImageData(W,H),cv:mk(W,H)};return D3B;}
const D3Q={nx:0,ny:0,nz:0,px:0,py:0,pz:0,a0:0,a1:0,a2:0,vx:0,vy:0,vz:0,d:0,r:0,g:0,b:0,al:1,sx:0,sy:0};
function d3rast(c,cam,meshes,o){const B=d3buf(o.ss||2),ss=B.ss,SW=B.SW,SH=B.SH,ZB=B.ZB,CB=B.CB,IB=B.IB,TZ=B.TZ,TI=B.TI,TC=B.TC,TA=B.TA,E=cam.E,Q=D3Q,L=o.L;
  ZB.fill(0);IB.fill(0);TI.fill(0);TZ.fill(0);TA.fill(0);
  const nM=meshes.length+2,MOL=new Uint8Array(nM),MOI=new Uint8Array(nM),MOC=new Array(nM),MF=new Float32Array(nM);
  meshes.forEach((m,k)=>{m._id=k+1;MOL[k+1]=m.ol===false?0:1;MOI[k+1]=m.oi?1:0;MOC[k+1]=m.oc||null;MF[k+1]=m.mat.fog;});
  const order=meshes.filter(m=>m.mat.a>=1).concat(meshes.filter(m=>m.mat.a<1));
  const cx=cam.cx,cy=cam.cy,f=cam.f,cxv=cam.x,cyv=cam.y,czv=cam.z;
  for(const m of order){const n=m.V.length,X=m._x||(m._x=new Float32Array(n)),Y=m._y||(m._y=new Float32Array(n)),Z=m._z||(m._z=new Float32Array(n));
    for(let i=0;i<n;i++){const p=m.V[i],d0=p[0]-E[0],d1=p[1]-E[1],d2=p[2]-E[2],zc=-(d0*czv[0]+d1*czv[1]+d2*czv[2]);
      if(!(zc>(o.near||4))){Z[i]=0;continue;}X[i]=(cx+f*(d0*cxv[0]+d1*cxv[1]+d2*cxv[2])/zc)*ss;Y[i]=(cy-f*(d0*cyv[0]+d1*cyv[1]+d2*cyv[2])/zc)*ss;Z[i]=1/zc;}
    const T=m.T,V=m.V,N=m.N,A=m.A,id=m._id,sh=m.mat.sh||d3shade,trans=m.mat.a<1;
    for(let t=0;t<T.length;t+=3){const i=T[t],j=T[t+1],k=T[t+2],zi=Z[i],zj=Z[j],zk=Z[k];if(!zi||!zj||!zk)continue;
      const ax=X[i],ay=Y[i],bx=X[j],by=Y[j],qx=X[k],qy=Y[k];const ar=(bx-ax)*(qy-ay)-(qx-ax)*(by-ay);if(Math.abs(ar)<1e-8)continue;const ia=1/ar;
      const mnx=Math.max(0,Math.floor(Math.min(ax,bx,qx))),mxx=Math.min(SW-1,Math.ceil(Math.max(ax,bx,qx))),mny=Math.max(0,Math.floor(Math.min(ay,by,qy))),mxy=Math.min(SH-1,Math.ceil(Math.max(ay,by,qy)));
      if(mnx>mxx||mny>mxy)continue;
      const Vi=V[i],Vj=V[j],Vk=V[k],Ni=N[i],Nj=N[j],Nk=N[k],Ai=A[i],Aj=A[j],Ak=A[k];
      for(let py=mny;py<=mxy;py++){const pcy=py+.5,row=py*SW;
        for(let px=mnx;px<=mxx;px++){const pcx=px+.5;
          const w0=((bx-pcx)*(qy-pcy)-(qx-pcx)*(by-pcy))*ia;if(w0<0)continue;const w1=((qx-pcx)*(ay-pcy)-(ax-pcx)*(qy-pcy))*ia;if(w1<0)continue;const w2=1-w0-w1;if(w2<0)continue;
          const iz=w0*zi+w1*zj+w2*zk,pid=row+px;if(iz<=ZB[pid])continue;if(trans&&TI[pid]===id)continue;
          const r=1/iz,p0=w0*zi*r,p1=w1*zj*r,p2=w2*zk*r;
          const Px=Vi[0]*p0+Vj[0]*p1+Vk[0]*p2,Py=Vi[1]*p0+Vj[1]*p1+Vk[1]*p2,Pz=Vi[2]*p0+Vj[2]*p1+Vk[2]*p2;
          let nx=Ni[0]*p0+Nj[0]*p1+Nk[0]*p2,ny=Ni[1]*p0+Nj[1]*p1+Nk[1]*p2,nz=Ni[2]*p0+Nj[2]*p1+Nk[2]*p2;const nl=Math.hypot(nx,ny,nz)||1;nx/=nl;ny/=nl;nz/=nl;
          let vx=E[0]-Px,vy=E[1]-Py,vz=E[2]-Pz;const vl=Math.hypot(vx,vy,vz)||1;vx/=vl;vy/=vl;vz/=vl;
          if(nx*vx+ny*vy+nz*vz<0){if(trans)continue;if(m.two){nx=-nx;ny=-ny;nz=-nz;}}
          Q.nx=nx;Q.ny=ny;Q.nz=nz;Q.px=Px;Q.py=Py;Q.pz=Pz;Q.vx=vx;Q.vy=vy;Q.vz=vz;Q.d=r;Q.sx=pcx/ss;Q.sy=pcy/ss;
          Q.a0=Ai[0]*p0+Aj[0]*p1+Ak[0]*p2;Q.a1=Ai[1]*p0+Aj[1]*p1+Ak[1]*p2;Q.a2=Ai[2]*p0+Aj[2]*p1+Ak[2]*p2;
          sh(m,Q,L);
          if(!trans){ZB[pid]=iz;IB[pid]=id;const q=pid*3;CB[q]=Q.r;CB[q+1]=Q.g;CB[q+2]=Q.b;}
          else{const a=Q.al,q=pid*3;TI[pid]=id;
            if(ZB[pid]){CB[q]=CB[q]*(1-a)+Q.r*a;CB[q+1]=CB[q+1]*(1-a)+Q.g*a;CB[q+2]=CB[q+2]*(1-a)+Q.b*a;}
            else{const a0=TA[pid],an=a0+a*(1-a0);if(an>0){const k0=a0*(1-a)/an,k1=a/an;TC[q]=TC[q]*k0+Q.r*k1;TC[q+1]=TC[q+1]*k0+Q.g*k1;TC[q+2]=TC[q+2]*k0+Q.b*k1;}TA[pid]=an;}
            if(iz>TZ[pid])TZ[pid]=iz;}}}}}
  // контур: затравки на границах, потом заливка внутрь ближнего предмета на rs подпикселей
  const OUT=B.OUT;OUT.fill(0);const seeds=[],tseeds=[],dmin=o.dmin??2,dk=o.dk??.04;
  const edge=(p,q)=>{const zp=ZB[p],zq=ZB[q];
    if(zp||zq){if(!zp){if(MOL[IB[q]])seeds.push(q);}else if(!zq){if(MOL[IB[p]])seeds.push(p);}
      else{const ip=IB[p],iq=IB[q],dp=1/zp,dq=1/zq;
        if(ip!==iq){if(Math.abs(dp-dq)>(o.eps??.08)){const nr=dp<dq?p:q;if(MOL[IB[nr]])seeds.push(nr);}}
        else if(MOI[ip]&&Math.abs(dp-dq)>Math.max(dmin,Math.min(dp,dq)*dk))seeds.push(dp<dq?p:q);}}
    const tp=TI[p],tq=TI[q];if(tp!==tq){if(tp&&MOL[tp])tseeds.push(p);if(tq&&MOL[tq])tseeds.push(q);}};
  for(let py=0;py<SH;py++){const row=py*SW;for(let px=0;px<SW;px++){const p=row+px;if(px<SW-1)edge(p,p+1);if(py<SH-1)edge(p,p+SW);}}
  const RS=o.rs??3,off=[];for(let dy=-RS;dy<=RS;dy++)for(let dx=-RS;dx<=RS;dx++)if(dx*dx+dy*dy<=RS*RS+.5)off.push(dx,dy);
  for(const s of seeds){const id=IB[s],sx=s%SW,sy=(s-sx)/SW;for(let k=0;k<off.length;k+=2){const x=sx+off[k],y=sy+off[k+1];if(x<0||y<0||x>=SW||y>=SH)continue;const p=y*SW+x;if(IB[p]===id&&ZB[p])OUT[p]=1;}}
  const RT=Math.max(1,RS-1);for(const s of tseeds){const id=TI[s],sx=s%SW,sy=(s-sx)/SW;for(let dy=-RT;dy<=RT;dy++)for(let dx=-RT;dx<=RT;dx++){const x=sx+dx,y=sy+dy;if(x<0||y<0||x>=SW||y>=SH)continue;const p=y*SW+x;if(TI[p]===id&&!OUT[p])OUT[p]=2;}}
  // сжатие ×ss, дымка, контур
  const img=B.img,D=img.data,OC=o.oc||[12,15,23],FG=o.fogc||[20,26,36],f0=o.fd0??0,fk=o.fk??0,q2=ss*ss,TOC=o.toc||[200,220,236];
  for(let fy=0;fy<H;fy++)for(let fx=0;fx<W;fx++){let r=0,g=0,b=0,cov=0;
    for(let sy=0;sy<ss;sy++){const row=(fy*ss+sy)*SW+fx*ss;for(let sx=0;sx<ss;sx++){const p=row+sx,z=ZB[p];let cr,cg,cb,w,d;
      if(z){w=1;d=1/z;const e=OUT[p],q=p*3;if(e===1){const oc=MOC[IB[p]]||OC;cr=oc[0];cg=oc[1];cb=oc[2];}else{cr=CB[q];cg=CB[q+1];cb=CB[q+2];if(e===2){cr=cr*.45+TOC[0]*.55;cg=cg*.45+TOC[1]*.55;cb=cb*.45+TOC[2]*.55;}}
        const ff=fk?(1-Math.exp(-Math.max(0,d-f0)*fk))*MF[IB[p]]:0;cr+=(FG[0]-cr)*ff;cg+=(FG[1]-cg)*ff;cb+=(FG[2]-cb)*ff;}
      else if(TA[p]>0){const q=p*3;w=TA[p];d=1/TZ[p];if(OUT[p]===2){w=Math.max(w,.7);cr=TOC[0];cg=TOC[1];cb=TOC[2];}else{cr=TC[q];cg=TC[q+1];cb=TC[q+2];}
        const ff=fk?(1-Math.exp(-Math.max(0,d-f0)*fk)):0;cr+=(FG[0]-cr)*ff;cg+=(FG[1]-cg)*ff;cb+=(FG[2]-cb)*ff;}
      else continue;
      r+=cr*w;g+=cg*w;b+=cb*w;cov+=w;}}
    const i=(fy*W+fx)*4;if(cov>0){D[i]=r/cov;D[i+1]=g/cov;D[i+2]=b/cov;D[i+3]=255*Math.min(1,cov/q2);}else D[i+3]=0;}
  B.cv.getContext('2d').putImageData(img,0,0);c.save();reset(c);c.drawImage(B.cv,0,0);c.restore();}

// камера: из глаза E в точку T, фокус f; в отличие от cam13, +x мира — вправо на экране, когда смотрим в сторону +z
function d3cam(E,T,f,cx=W/2,cy=H/2,up=[0,1,0]){const z=V3.n(V3.s(E,T)),x=V3.n(V3.x(z,up)),y=V3.x(x,z);
  return {E,f,cx,cy,x,y,z,P(p){const d0=p[0]-E[0],d1=p[1]-E[1],d2=p[2]-E[2],zc=-(d0*z[0]+d1*z[1]+d2*z[2]);
    return [cx+f*(d0*x[0]+d1*x[1]+d2*x[2])/zc,cy-f*(d0*y[0]+d1*y[1]+d2*y[2])/zc,zc];}};}
// точка экрана → точка в мире на глубине zc (по оси камеры)
function d3unproj(cam,sx,sy,zc){const a=(sx-cam.cx)/cam.f*zc,b=-(sy-cam.cy)/cam.f*zc;
  return [cam.E[0]-cam.z[0]*zc+cam.x[0]*a+cam.y[0]*b,cam.E[1]-cam.z[1]*zc+cam.x[1]*a+cam.y[1]*b,cam.E[2]-cam.z[2]*zc+cam.x[2]*a+cam.y[2]*b];}

/* =====================================================================================
   ВИП: серебристая стёганая «капсула», лампа-иллюминатор, белый дутый диван, круглый стол матового стекла.
   Мир в см, y — вверх. Стол — центр (0,20), верх на 72; Миша слева, Вадим справа; камера — глаза Макса за столом.
   ===================================================================================== */
const VIP={},VC=[0,18],VR=124,VL=[0,158,135],VT={c:[0,20],y:72,r:55};
// стена: ромбы-подушки на цилиндре, пуговицы в углах
function d3quilt(){const th0=-1.38,th1=1.38,y1=250,dw=33,dh=38,bul=5.2,nu=Math.round(VR*(th1-th0)/(dw/9)),nv=Math.round(y1/(dh/9));
  return d3grid(nu,nv,(i,j)=>{const th=th0+(th1-th0)*i/(nu-1),y=y1*j/(nv-1),s=VR*th,a=s/dw+y/dh,b=s/dw-y/dh,fa=a-Math.floor(a),fb=b-Math.floor(b),
    h=Math.sin(Math.PI*fa)*Math.sin(Math.PI*fb),r=VR-bul*h*(1.6-.6*h);return [VC[0]+r*Math.sin(th),y,VC[1]+r*Math.cos(th)];},
    (i,j)=>[VR*(th0+(th1-th0)*i/(nu-1)),y1*j/(nv-1),0],false);}
const QSEAM=d3hex('#10161e'),QBTN=d3hex('#0b1016'),QBTH=d3hex('#7d95ad');
// тона подушки: [свет, середина, тень, блик] — вдали от лампы и у лампы
const QT0=['#46566a','#35424f','#222b36','#6a8095'].map(d3hex),QT1=['#8aa0b6','#627890','#3e4e60','#c3d6e8'].map(d3hex);
function d3quiltProc(Q){const s=Q.a0,y=Q.a1,a=s/33+y/38,b=s/33-y/38,fa=a-Math.floor(a),fb=b-Math.floor(b),ea=Math.min(fa,1-fa),eb=Math.min(fb,1-fb);
  if(ea+eb<.06){const k=ea+eb<.022?QBTH:QBTN;return [k,k,k];}
  if(Math.min(ea,eb)<.013)return [QSEAM,QSEAM,QSEAM];
  const dd=Math.hypot(Q.px-VL[0],(Q.py-VL[1])*.9,Q.pz-VL[2]),g=Math.min(1,Math.exp(-Math.pow(dd/62,2))*.9+Math.exp(-Math.pow(dd/135,2))*.32);
  const sp=Math.sin(Math.PI*fa),cp=Math.cos(Math.PI*fa),sq=Math.sin(Math.PI*fb),cq=Math.cos(Math.PI*fb),Lt=sp*cq-.35*cp*sq;
  let k=Lt>.42?0:Lt<-.3?2:1;if(k<2&&Math.min(ea,eb)<.05)k++;
  if(Math.hypot(fa-.6,fb-.3)<.075)k=3;
  const col=d3mix(QT0[k],QT1[k],g);return [col,col,col];}
// диван: профиль сиденья и спинки по кругу «капсулы», каналы на спинке
function d3sofa(){const pr=rs13([[60,4],[60.5,38],[64,45.5],[80,46.5],[99,47.5],[103.5,53],[105,74],[106,97],[109.5,108],[116,112.5],[122,107]],46),th0=-1.3,th1=1.3,nu=150;
  return d3grid(nu,pr.length,(i,j)=>{const th=th0+(th1-th0)*i/(nu-1),s=VR*th;let [r,y]=pr[j];
    if(y>50&&y<104&&r>102){const f=s/27,fr=f-Math.floor(f);r+=2.4*(1-Math.pow(Math.sin(Math.PI*fr),.55));}
    if(y>44&&r<100&&r>62){const f=s/58,fr=f-Math.floor(f);y-=1.6*(1-Math.pow(Math.sin(Math.PI*fr),.4));}
    return [VC[0]+r*Math.sin(th),y,VC[1]+r*Math.cos(th)];},(i,j)=>[VR*(th0+(th1-th0)*i/(nu-1)),pr[j][1],pr[j][0]],false);}
const SOSEAM=d3hex('#3b4859');
function d3sofaProc(Q){const s=Q.a0,y=Q.a1,r=Q.a2;
  if(y>52&&y<103&&r>102.5){const f=s/27,e=Math.min(f-Math.floor(f),1-f+Math.floor(f));if(e<.035)return [SOSEAM,SOSEAM,SOSEAM];}
  if(y>44&&r<100&&r>63){const f=s/58,e=Math.min(f-Math.floor(f),1-f+Math.floor(f));if(e<.018)return [SOSEAM,SOSEAM,SOSEAM];}
  return null;}
// лампа: дутое кольцо из 14 подушек и светящийся круг
const LRS=d3hex('#141a22');
function d3lamp(){const ring0=d3torus(16.2,ph=>4.4*(.74+.26*Math.pow(Math.abs(Math.sin(ph*7)),.4)),168,20),ring={...ring0,V:ring0.V.map(v=>[v[0],v[1],v[2]*.5])},disc=d3grid(10,64,(i,j)=>{const r=12.2*i/9,a=j/64*TAU;return [r*Math.cos(a),r*Math.sin(a),.6];},(i,j)=>[i/9,0,0],true);
  ring.N=gridN13(ring.V,169,20,true);
  disc.N=disc.N.map(()=>[0,0,-1]);
  return [d3mesh(d3xf(ring,d3Ry(0),VL),d3M({c:'#8ea4bb',s:'#5a6d82',d:'#3c4a5c',t1:.3,t0:-.2,rim:'#c9dbee',rimT:.86,rimB:-.6,
      proc:Q=>{const f=Q.a0*14,e=Math.min(f-Math.floor(f),1-f+Math.floor(f));return e<.045?[LRS,LRS,LRS]:null;}}),{oi:false}),
    d3mesh(d3xf(disc,d3Ry(0),VL),d3M({c:'#ffffff',s:'#ffffff',fog:0,proc:Q=>{const k=Q.a0,c=d3mix([255,255,255],[204,226,255],Math.pow(k,2.2));return [c,c,c,c];}}),{ol:false,noShadow:true})];}
// стол: матовое стекло, стальной обод, хромовая ножка
function d3table(){const top=d3lathe([[0,70.3],[53.4,70.3],[54.7,70.8],[55,71.4],[54.7,71.9],[53.6,72],[0,72]],160),
    rim=d3xf(d3torus(55.1,()=>1.15,240,12),d3Rx(Math.PI/2),[0,71.2,0]),leg=d3lathe([[0,0],[26,0],[26.4,1.2],[23,2.4],[4.4,3.4],[3.6,10],[3.6,66],[10.5,68.4],[11,70.2],[0,70.2]],64);
  const tm=d3M({c:'#435d6d',s:'#2e4352',d:'#1c2b38',t1:.22,t0:-.16,ss:'#9fbad0',ssP:5,ssA:.55}),
    st=d3M({c:'#c6d5e2',s:'#8b9fb2',d:'#4f6274',t1:.25,t0:-.2,sp:'#ffffff',spT:.95,rim:'#eaf4ff',rimT:.7});
  const T=VT.c;return [d3mesh(d3xf(top,d3Ry(0),[T[0],0,T[1]]),tm,{oid:'table'}),d3mesh(d3xf(rim,d3Ry(0),[T[0],0,T[1]]),st),d3mesh(d3xf(leg,d3Ry(0),[T[0],0,T[1]]),st,{noShadow:true})];}
// айфон 4S: чёрное стекло, стальная рамка, кнопка «домой»
const PHG=[d3hex('#11151b'),d3hex('#0b0e13'),d3hex('#06080b')],PHB=d3hex('#2d333b'),PHI=d3hex('#07090c'),PHS=d3hex('#262c34');
function d3phone(x,z,ang){const s=d3slab(5.86,11.52,.86,.93,{n:8,ch:.18}),R=d3Ry(ang),tr=[x,VT.y+.02,z];
  return [d3mesh(d3xf(s.top,R,tr),d3M({c:'#11151b',s:'#0b0e13',d:'#06080b',t1:.2,t0:-.3,sp:'#f2f8ff',spT:.985,spK:'#5d6c7c',spKT:.94,
      proc:Q=>{const u=(Q.a0-.5)*5.86,v=(Q.a1-.5)*11.52,hb=Math.hypot(u,v-4.93);if(hb<.56)return hb>.47?[PHB,PHB,PHB]:[PHI,PHI,PHI];
        if(Math.abs(u)<.55&&Math.abs(v+4.95)<.075)return [PHS,PHS,PHS];if(Math.hypot(u+.9,v+4.95)<.12)return [PHS,PHS,PHS];return null;}}),{oid:'phone'}),
    d3mesh(d3xf(s.side,R,tr),d3M({c:'#d3dde6',s:'#8f9ca8',d:'#4c5762',t1:.2,t0:-.2,sp:'#ffffff',spT:.93,rim:'#f4f9ff',rimT:.75}),{oid:'phone'})];}
// бутылка виски: квадратное тело, круглое горло, чёрная пробка, тёмная этикетка
const BLB=[d3hex('#2a2722'),d3hex('#1b1916'),d3hex('#0f0e0c')],BLC=d3hex('#d6c7a2'),BCAP=[d3hex('#2b2b30'),d3hex('#19191d'),d3hex('#0d0d10')];
function d3bottle(x,z,ang){const pr=[[0,0],[4.1,0],[4.4,.35],[4.5,1.4],[4.5,15.6],[4.3,17.3],[3.5,18.7],[2.3,19.7],[1.65,20.6],[1.6,25.6],[1.78,26.1],[1.78,29.5],[1.5,29.9],[0,29.9]];
  const g=d3lathe(pr,72,{sq:(i,y)=>y<15?5.5:y<19?d3lp(5.5,2,(y-15)/4):2});
  return d3mesh(d3xf(g,d3Ry(ang),[x,VT.y,z]),d3M({c:'#b57635',s:'#7a461b',d:'#40220b',t1:.24,t0:-.18,rim:'#ffd79a',rimT:.62,rimB:-.4,sp:'#fff4e2',spT:.982,a:.94,fr:.6,
    proc:Q=>{const y=Q.a2,a=Q.a0*TAU,dA=Math.atan2(Math.sin(a-Math.PI),Math.cos(a-Math.PI));
      if(y>26.05)return BCAP;
      if(y>5.4&&y<14.2&&Math.abs(dA)<.98){if(y<5.75||y>13.85||Math.abs(dA)>.9)return [BLC,BLC,BLC];
        if(y>9.2&&y<10.7&&Math.abs(dA)<.62){const k=Math.floor((dA+.62)*26);return k%3?[BLC,BLC,BLC]:BLB;}
        if(y>7.2&&y<7.7&&Math.abs(dA)<.4)return [BLC,BLC,BLC];return BLB;}
      return null;}}),{oid:'bottle'});}
// стакан: стекло, виски, лёд
function d3tumbler(x,y,z,ang,lvl=4.3,ice=2){const T=[x,y,z],R=d3Ry(ang),out=[];
  out.push(d3mesh(d3xf(d3lathe([[0,1.25],[3.98,1.25],[4.08,lvl],[0,lvl]],48),R,T),
    d3M({c:'#d18f45',s:'#94561f',d:'#55300f',t1:.22,t0:-.2,sp:'#fff0d0',spT:.975,rim:'#ffd59a',rimT:.7,rimB:-.5}),{oid:'whisky'+x}));
  for(let k=0;k<ice;k++){const cube=d3lathe([[0,0],[1.05,0],[1.25,.18],[1.25,2.2],[1.05,2.4],[0,2.4]],24,{sq:6.5}),
    Rk=d3mm(d3Ry(ang+k*1.1+.3),d3Rz(.35-k*.5)),pk=[x+(k?1.25:-1.0),y+lvl-1.45+k*.35,z+(k?-.7:.6)];
    out.push(d3mesh(d3xf(cube,Rk,pk),d3M({c:'#e9f3fa',s:'#b9d0e1',d:'#8ba8bf',t1:.2,t0:-.25,sp:'#ffffff',spT:.95,a:.82,fr:.8,rim:'#ffffff',rimT:.8}),{oid:'ice'+x+k}));}
  out.push(d3mesh(d3xf(d3lathe([[0,0],[3.85,0],[4.12,.3],[4.3,1.2],[4.46,9.15],[4.3,9.32]],56),R,T),
    d3M({c:'#dcebf6',s:'#a8c1d4',d:'#7590a6',t1:.2,t0:-.3,a:.1,fr:1,sp:'#ffffff',spT:.965,rim:'#ffffff',rimT:.9,rimB:-1,shd:false}),{oid:'glass'+x,noShadow:true}));
  return out;}
function d3vipBuild(){
  VIP.room=[d3mesh(d3quilt(),d3M({c:'#4b5d71',s:'#34424f',d:'#242f3b',t1:.3,t0:-.06,proc:d3quiltProc,fog:1}),{oid:'wall'}),
    d3mesh(d3sofa(),d3M({c:'#a9b8c8',s:'#6f8196',d:'#455468',t1:.28,t0:-.12,rim:'#e0ebf7',rimT:.82,rimB:0,sp:'#dce8f4',spT:.99,proc:d3sofaProc}),{oid:'sofa',oi:true}),
    ...d3lamp()];
  VIP.table=[...d3table(),...d3phone(-23,44,-.52),d3bottle(5,57,.25),...d3tumbler(-8,VT.y,50,.4,4.4,2),...d3tumbler(26,VT.y,-2,1.2,3.2,1)];
  VIP.sm=d3smap(VIP.table,V3.s([0,VT.y,20],VL),[0,VT.y,24],150,1024);
}

/* ---------- люди nightB в 3D-комнате ---------- */
// тень на лице светлее, чем в gv11 (на холодном свету она читалась «чёрной вмятиной»)
const D3FM={sk:'#c2a399',ss:'#8f7781',sd:'#5b4a58',rim:'#dcecff',stub:'#3a3a48'},D3FV={sk:'#caa99b',ss:'#947b83',sd:'#5e4c59',rim:'#dcecff'};
// Миша: голова шире в челюсти, череп круглее (лысый)
const D3MISHA_HEAD=['M',-2.9,.2,'L',2.9,.2,'C',4.9,.1,6.9,-1.6,7.7,-3.4,'C',8.7,-5.6,9.3,-7.6,9.5,-9.7,'C',9.8,-12.9,9.8,-15.2,9.5,-17.3,'C',8.9,-22.9,5.1,-25.6,.1,-25.6,'C',-4.9,-25.6,-8.8,-22.9,-9.4,-17.3,'C',-9.7,-15.2,-9.7,-12.9,-9.4,-9.7,'C',-9.2,-7.6,-8.5,-5.6,-7.5,-3.4,'C',-6.7,-1.6,-4.7,.1,-2.9,.2,'Z'];
function d3talk(t,segs,seed){for(const [a,b] of segs){if(t<a||t>b)continue;const lt=t-a,x=lt*(6+(seed%3)*.45),n=Math.floor(x),f=x-n;
  if(H1(n*3.31+seed*5.7)>.87)return 0;return d3cl(lt/.07)*d3cl((b-t)/.09)*(.35+.65*H1(n*13.1+seed*7.7))*Math.pow(Math.sin(Math.PI*f),.7);}return 0;}
function d3mouth(c,S,o,sm){if(o<=.04)return;const h=.22+1.3*o,w=2.25+.2*o,y=-3.45;c.save();if(sm)c.rotate(-.05);
  const m=['M',-w,y,'C',-w*.5,y-.3,w*.5,y-.32,w+.05,y+.04,'C',w*.72,y+h*.72,w*.32,y+h,0,y+h,'C',-w*.35,y+h,-w*.76,y+h*.7,-w,y,'Z'];
  gP(c,m);c.fillStyle='#2a1317';c.fill();
  gIn(c,m,()=>{c.fillStyle='#e6dfd4';c.fillRect(-w,y-.4,2*w,.36+.32*o);c.fillStyle='#93474f';c.beginPath();c.ellipse(.2,y+h*1.02,w*.55,h*.38,0,0,TAU);c.fill();});
  gP(c,m);gInk(c,S,null,.75);
  c.fillStyle=rgba('#8e5c60',.75);gP(c,['M',-w*.7,y+h+.05,'C',-w*.3,y+h+.45,w*.4,y+h+.45,w*.75,y+h+.05,'C',w*.4,y+h+.25,-w*.3,y+h+.25,-w*.7,y+h+.05,'Z']);c.fill();c.restore();}
// голова nightB, тень — по форме: на лбу граница правее (лоб круглый), заходит в глазницу, идёт по боку носа, под скулой шире, по челюсти к подбородку;
// под глазом на теневой стороне — светлый треугольник; самая тёмная полоса — только мягко у края
function d3Head(c,S,P){const F=P.F,sk=F.sk,ss=F.ss,sd=F.sd,rim=F.rim,d=P.dx||0;
  if(P.art&&typeof FACE2D!=='undefined'&&FACE2D.draw(c,S,P.art,P))return; // лицо-рисунок (face2d.js)
  const ear=['M',8.5,-15,'C',10.9,-16.2,11.4,-11.6,10.6,-9.4,'C',10,-7.8,9.2,-7.5,8.5,-8,'Z'],earIn=['M',9.3,-13.4,'C',10.2,-13.3,10.3,-10.8,9.6,-10.1];
  gP(c,ear);gInk(c,S,ss,.8);gLine(c,S,earIn,.45,rgba(sd,.9));gP(c,gMir(ear));gInk(c,S,sk,.8);gLine(c,S,gMir(earIn),.45,rgba(ss,.9));
  const head=P.head;gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    if(P.soft){// мягкая граница: идёт по боку носа (спинка носа на свету), край тени размыт — без «линейки» по центру носа
      const nw2=P.noseW||1;c.save();c.filter=`blur(${Math.max(1,(S.s||10)*.42)}px)`;c.fillStyle=ss;
      gP(c,['M',14,-31,'L',6.4+d*.3,-31,'C',6.0+d*.35,-27,5.0+d*.45,-21.6,3.9+d*.6,-17.8,'C',3.1+d*.75,-15.6,2.3+d,-14.2,2.2*nw2+d,-12.4,
        'C',2.4*nw2+d,-10.6,2.9*nw2+d,-8.9,3.3*nw2+d,-7.3,'C',3.5*nw2+d,-6.4,4.4+d*.8,-5.6,5.6+d*.6,-4.4,
        'C',6.1+d*.5,-2.9,4.9+d*.4,-1.1,3.0+d*.3,.3,'L',2.6,2.6,'L',14,2.6,'Z']);c.fill();c.restore();}
    else{c.fillStyle=ss;gP(c,['M',14,-31,'L',5.8+d*.3,-31,'C',5.4+d*.35,-27,4.4+d*.45,-21.4,3.1+d*.65,-17.6,'C',2.3+d*.8,-15.6,1.5+d,-14.3,1.35+d,-12.7,
      'C',1.25+d,-11.1,1.5+d,-9.3,2.3+d,-7.4,'C',2.7+d,-6.7,2.3+d,-6.1,1.6+d,-5.95,'C',3.0+d*.9,-5.6,4.7+d*.7,-5.3,5.5+d*.6,-4.1,
      'C',6.0+d*.5,-2.7,4.7+d*.4,-1.0,2.6+d*.3,.3,'L',2.2,2.6,'L',14,2.6,'Z']);c.fill();}
    const bl=k=>{if(P.soft)c.filter=`blur(${Math.max(1,(S.s||10)*k)}px)`;},nb=()=>{c.filter='none';};
    bl(.35);c.fillStyle=rgba(sk,P.soft?.75:.9);gP(c,['M',2.3+d,-10.7,'C',3.3+d,-10.55,4.7+d*.9,-10.3,5.5+d*.8,-9.9,'C',4.8+d*.8,-8.8,3.7+d*.9,-7.9,2.7+d,-7.7,'C',2.5+d,-8.7,2.3+d,-9.7,2.3+d,-10.7,'Z']);c.fill();nb();
    c.fillStyle=LG(c,5.6,0,10,0,[[0,rgba(sd,0)],[1,rgba(sd,.5)]]);c.fillRect(5.6,-31,8,34);
    c.fillStyle=rgba(ss,.32);gP(c,['M',-9,-20,'C',-8,-17.6,-7.6,-15.6,-7.8,-13.4,'L',-9,-13.4,'Z']);c.fill();
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,k<0?.55:.35);gP(c,['M',k*1.3+d,-14.6,'C',k*3+d,-15.4,k*5.6+d,-15.2,k*6.6+d,-13.6,'C',k*5.4+d,-12.2,k*3+d,-12,k*1.4+d,-12.6,'Z']);c.fill();});
    if(!P.soft){c.fillStyle=rgba(ss,.42);gP(c,['M',-7.6+d*.3,-9.6,'C',-6.2+d*.4,-8.4,-5+d*.4,-6.6,-4.6+d*.5,-4.6,'C',-5.8+d*.3,-5.6,-7+d*.2,-6.8,-8.4,-7.6,'Z']);c.fill();}
    else{c.fillStyle=RG(c,-7.2+d*.3,-7.4,0,3.2,[[0,rgba(ss,.18)],[1,rgba(ss,0)]]);c.fillRect(-11,-11,8,8);}
    c.fillStyle=rgba(sd,.45);gP(c,['M',-1.4+d,-6.4,'C',-.4+d,-5.6,1.2+d,-5.6,2+d,-6.2,'L',1.8+d,-5.4,'C',.8+d,-5,-.6+d,-5.1,-1.4+d,-5.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.55);gP(c,['M',-1.6+d,-2.2,'C',-.4+d,-1.6,1.2+d,-1.6,2+d,-2.2,'C',1.4+d,-1.2,-.6+d,-1.1,-1.6+d,-2.2,'Z']);c.fill();
    if(P.stub){bl(.5);c.fillStyle=rgba(F.stub||'#3a3a48',P.soft?.16:.22);gP(c,['M',-8.4,-7.6,'C',-6.6,-5.4,-4.3,-6.4,-2.6,-6.2,'C',-1,-5.4,1,-5.4,2.6,-6.2,'C',4.3,-6.4,6.6,-5.4,8.4,-7.6,'L',8.4,1,'L',-8.4,1,'Z']);c.fill();nb();}
    if(P.bald){c.fillStyle=rgba('#e8eff6',.22);gP(c,['M',-4.2,-24,'C',.4,-25.4,4.8,-24.2,7.2,-21.2,'C',4.8,-22.6,.8,-23.2,-4.2,-24,'Z']);c.fill();}});
  gRim(c,S,head,rim,(P.rimDx??-1)*.42,.38,0,.75);if(P.rim2)gRim(c,S,head,P.rim2,(P.rim2dx??1)*.3,.3,0,.35);
  gP(c,head);gInk(c,S,null,1);
  if(P.hair)P.hair(c,S);
  c.save();c.translate(d,0);
  const bw=P.bw||.8,by=P.by??-14.8;
  [-1,1].forEach(k=>{const lift=(k===P.browUp?-.5:0)-(P.browsUp||0),ix=k*1.6,ox=k*6.2*(k*d>0?.92:1);
    gP(c,['M',ix,by+.5+lift*.4,'L',ox,by-.1+lift,'L',ox-k*.25,by-.1+lift+bw*.75,'L',ix,by+.5+bw+lift*.4,'Z']);c.fillStyle=P.brow||'#3b2d2a';c.fill();});
  if(P.furrow)gLine(c,S,['M',-.5,-15.4,'L',-.35,-13.9,'M',.5,-15.4,'L',.35,-13.9],.45,rgba(sd,.9));
  [-1,1].forEach(k=>{const ex=k*3.55,ey=P.ey??-11.4,w=1.5*(k*d>0?.88:1),op=P.open,lo=P.low??.42,lk=P.look||0,ir=P.irisR||.7;
    const eye=['M',ex-w,ey+.08,'C',ex-w*.45,ey-op,ex+w*.5,ey-op*1.02,ex+w,ey-.05,'C',ex+w*.45,ey+lo,ex-w*.45,ey+lo,ex-w,ey+.08,'Z'];
    c.fillStyle=rgba(sd,.42);gP(c,['M',ex-w*1.05,ey+lo*.7,'C',ex-w*.3,ey+lo*2.3,ex+w*.5,ey+lo*2.3,ex+w*1.1,ey+lo*.5,'C',ex+w*.4,ey+lo*1.4,ex-w*.3,ey+lo*1.4,ex-w*1.05,ey+lo*.7,'Z']);c.fill();
    if(op>.06){gP(c,eye);c.fillStyle='#ddd8d3';c.fill();
      gIn(c,eye,()=>{c.fillStyle=P.iris||'#3a2c28';c.beginPath();c.arc(ex+lk,ey+.04,ir,0,TAU);c.fill();if(P.iris2){c.fillStyle=P.iris2;c.beginPath();c.arc(ex+lk,ey+.04,ir*.62,0,TAU);c.fill();}
        c.fillStyle='#0a0809';c.beginPath();c.arc(ex+lk,ey+.04,ir*.4,0,TAU);c.fill();
        c.fillStyle=rgba(ss,.85);c.fillRect(ex-w-1,ey-2.6,2*w+2,2.6-op*.45);c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(ex+lk+.26,ey-.14,.12,0,TAU);c.fill();});}
    gLine(c,S,['M',ex-w-.15,ey+.12,'C',ex-w*.45,ey-op-.08,ex+w*.5,ey-op*1.02-.08,ex+w+.15,ey-.02],.95);
    gLine(c,S,['M',ex-w*.8,ey-op-.55,'C',ex-w*.2,ey-op-.95,ex+w*.4,ey-op-.95,ex+w*.9,ey-op-.45],.45,rgba(sd,.9));
    gLine(c,S,['M',ex-w*.7,ey+lo*.85,'C',ex-w*.2,ey+lo*1.05,ex+w*.3,ey+lo*1.05,ex+w*.75,ey+lo*.75],.35,rgba(sd,.75));});
  // нос: широкий у Миши, маленький у Вадима
  const nw=P.noseW||1;
  if(P.soft)c.filter=`blur(${Math.max(1,(S.s||10)*.3)}px)`;c.fillStyle=rgba(F.ss,P.soft?.6:.9);gP(c,['M',.5,-13.6,'C',1,-11.4,1.6*nw,-9.2,2.4*nw,-7.3,'C',2.2*nw,-6.6,1.6*nw,-6.2,1*nw,-6.3,'C',.9,-7.4,.6,-9.4,.3,-11.2,'Z']);c.fill();c.filter='none';
  c.fillStyle=rgba(F.sd,.85);gP(c,['M',-1.4*nw,-6.1,'C',-.6,-5.5,.8,-5.5,1.6*nw,-6,'C',.8,-5.2,-.6,-5.2,-1.4*nw,-6.1,'Z']);c.fill();
  c.fillStyle=rgba('#ffffff',.16);c.beginPath();c.ellipse(-.4,-7.3,.55*nw,.4,0,0,TAU);c.fill();
  gLine(c,S,['M',.8,-13.6,'C',1.3,-11.4,1.8*nw,-9.4,2.1*nw,-7.6],.5,rgba(sd,.7));
  gLine(c,S,['M',-1.7*nw,-6.6,'C',-1.2*nw,-6,-.5,-5.9,.1,-6.1],.6,rgba(S.ol,.75));gLine(c,S,['M',1.2*nw,-6.1,'C',1.8*nw,-5.9,2.3*nw,-6.2,2.5*nw,-6.8],.55,rgba(S.ol,.6));
  {const na=P.age??.75;gLine(c,S,['M',-2.2*nw,-6.6,'C',-3.2*nw,-5.4,-3.6,-4.2,-3.4,-3.1],.45,rgba(sd,na));gLine(c,S,['M',2.8*nw,-6.6,'C',3.8*nw,-5.4,4.1,-4,3.9,-2.8],.45,rgba(sd,na));}
  if(!(P.talk>.04)){c.fillStyle=rgba(F.ss,.5);gP(c,['M',-2,-3.6,'C',-1,-4.3,1,-4.3,2.2,-3.8,'L',2.4,-3.5,'C',1,-3.3,-1,-3.3,-2.2,-3.4,'Z']);c.fill();
    if(P.mouth==='smirk'){gLine(c,S,['M',-2.3,-3.5,'C',-1,-3.3,.8,-3.4,2.3,-3.9,'C',2.6,-4.05,2.9,-4.2,3.1,-4.4],.85);
      c.fillStyle=rgba('#8e5c60',.72);gP(c,['M',-1.8,-3.32,'C',-.6,-2.5,1,-2.6,2.2,-3.6,'C',1,-3.05,-.6,-3.05,-1.8,-3.32,'Z']);c.fill();gLine(c,S,['M',3.1,-4.4,'C',3.4,-3.8,3.4,-3.2,3.1,-2.8],.4,rgba(sd,.75));}
    else{gLine(c,S,['M',-2.3,-3.4,'C',-1,-3.6,1,-3.6,2.4,-3.3],.85);c.fillStyle=rgba('#8e5c60',.68);gP(c,['M',-1.7,-3.3,'C',-.6,-2.6,1,-2.6,1.9,-3.25,'C',.8,-3.1,-.6,-3.1,-1.7,-3.3,'Z']);c.fill();}}
  else d3mouth(c,S,P.talk,P.mouth==='smirk');
  if(P.lines)gLine(c,S,['M',-4,-19.2,'C',-1.4,-19.7,1.6,-19.7,4.2,-19.1,'M',-3.4,-20.6,'C',-1,-21,1.2,-21,3.6,-20.5],.4,rgba(sd,.5));
  c.restore();}
// Миша: белая рубашка с открытым воротом (воротник — две лопасти и стойка за шеей, планка с пуговицами)
function d3Misha(c,S,P){const F=P.F,ty=P.ty,sh={c:'#b5bfcd',s:'#6b778b',d:'#454d60'};
  gTorsoN(c,S,P,sh);
  c.fillStyle=rgba(sh.d,.5);[[-1,.55],[1,.8]].forEach(([k,a])=>{c.globalAlpha=a;gP(c,['M',k*12,18,'C',k*10.5,24,k*9.8,32,k*10.6,40,'C',k*11.6,32,k*12.6,25,k*12,18,'Z']);c.fill();});c.globalAlpha=1;
  gLine(c,S,['M',.5,15,'L',.7,ty+3],.45,rgba(sh.d,.85));[22,30,38,46].forEach(y=>{if(y<ty){c.fillStyle='#8892a3';c.beginPath();c.arc(1.7,y,.48,0,TAU);c.fill();}});
  const band=['M',-7.8,3.2,'C',-7,.1,-4.1,-1.2,0,-1.2,'C',4.1,-1.2,7,.1,7.8,3.2,'L',6.7,3.9,'C',5.7,1.7,3.4,.7,0,.7,'C',-3.4,.7,-5.7,1.7,-6.7,3.9,'Z'];gP(c,band);gInk(c,S,sh.s,.7);
  const neck=['M',-6,-2.4,'C',-6.3,1.4,-6.8,4,-7.3,6.4,'L',0,14.8,'L',7.3,6.4,'C',6.8,4,6.3,1.4,6,-2.4,'Z'];
  gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-8,3.6,'C',-4,5.6,-1.5,6,0,6,'L',0,18,'L',-8,18,'Z']);c.fill();c.fillStyle=rgba(F.sd,.7);gP(c,['M',-8,-3,'L',8,-3,'L',8,3,'C',3,5,-3,5,-8,3,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  const flap=['M',-7.4,3.1,'C',-8.4,6,-10.4,9.6,-12.6,12.6,'L',-6.6,11.4,'C',-4.8,12.6,-2.6,14,-.9,15.6,'C',-2.7,10.9,-5,6.8,-7.4,3.1,'Z'];
  gP(c,flap);gInk(c,S,'#c3ccd8',.8);gP(c,gMir(flap));gInk(c,S,sh.s,.8);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  d3Head(c,S,{F,soft:P.soft,head:P.head||D3MISHA_HEAD,dx:P.dx,art:P.art,artScale:P.artScale,flip:P.flip,artRim:P.artRim,open:P.open,low:.4,look:P.look,ey:-11.3,by:-14.7,bw:.95,brow:'#3a2c28',browsUp:P.browsUp,furrow:1,mouth:'smirk',stub:1,bald:1,lines:1,rimDx:-1.1,
    iris:'#4f86bd',iris2:'#7db0dc',irisR:.84,noseW:1.18,age:.85,talk:P.talk});
  c.restore();}
// Вадим: пиджак, голубая рубашка, галстук; светлый зачёс; лицо круглое, моложе, нос маленький, глаза карие
function d3Vadim(c,S,P){const F=P.F,ty=P.ty,jk={c:'#1e2434',s:'#121722',d:'#0b0e16'},sh='#7d95b4',shS='#536685';
  gTorsoN(c,S,{...P,cx:-1.2},jk);
  const vee=['M',-7.6,4.8,'L',-1.6,30,'L',5.6,4.8,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.6,5,'L',8,5,'L',8,32,'L',-1.2,32,'Z']);c.fill();});
  const tie=['M',-2.7,10.6,'L',.5,10.6,'L',1.3,27,'L',-1.2,30.4,'L',-3.6,27,'Z'],knot=['M',-3.4,7.2,'L',1.2,7.2,'L',.5,10.8,'L',-2.7,10.8,'Z'];
  gP(c,tie);gInk(c,S,'#1d2235',.7);gIn(c,tie,()=>{c.strokeStyle='#2f3754';c.lineWidth=.38;for(let k=-6;k<16;k++){c.beginPath();c.moveTo(-6,8+k*1.7);c.lineTo(3,12+k*1.7);c.stroke();}});gP(c,knot);gInk(c,S,'#232940',.7);
  const lapL=['M',-7.6,4.8,'L',-12.6,14,'L',-9.6,15.6,'L',-12.2,20.4,'L',-1.9,30,'Z'],lapR=['M',5.6,4.8,'L',10.4,14,'L',7.4,15.6,'L',10,20.4,'L',-1.3,30,'Z'];
  gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
  gLine(c,S,['M',-1.4,30.2,'L',-1.0,ty+3],.5,rgba('#05070b',.9));[36,46].forEach(y=>{if(y<ty){c.fillStyle='#0b0e16';c.beginPath();c.arc(-2.6,y,.6,0,TAU);c.fill();}});
  const col=['M',-7.2,4,'L',-4.6,9.8,'L',-1.4,6.8,'L',-5.6,2.4,'Z'],colR=['M',5.2,4,'L',2.6,9.8,'L',-.8,6.8,'L',3.6,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);
  const neck=['M',-6.2,-2.8,'C',-6.4,0,-6.6,2.4,-6.8,4.2,'C',-3.8,5.6,2.2,5.6,5,4.2,'C',4.8,2.4,4.6,0,4.4,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gP(c,neck);gInk(c,S,null,.8);
  c.save();c.translate(-.8,2);c.rotate(P.tilt||0);c.translate(0,-2);
  let hair=(cc,SS)=>{const hp=['M',-9.1,-12.6,'C',-9.6,-16,-9.4,-20.6,-7.2,-23.4,'C',-5.2,-26.2,-1.8,-27.5,2,-27.3,'C',5.8,-27.1,8.8,-25.2,9.4,-21.6,'C',9.8,-18.8,9.4,-15.4,8.9,-12.6,'C',8.5,-14.8,8.1,-16.6,7.3,-17.8,'C',6.3,-19,5.1,-19.2,4.3,-18.8,'C',3.1,-20,1.1,-20.6,-.9,-20.4,'C',-2.9,-20.2,-4.5,-19.6,-5.5,-18.6,'C',-6.7,-17.8,-7.7,-16.2,-8.2,-13.8,'Z'];
    gP(cc,hp);cc.fillStyle='#8a7254';cc.fill();
    gIn(cc,hp,()=>{cc.fillStyle='#5a4936';gP(cc,['M',2,-30,'L',12,-30,'L',12,-10,'L',8,-12,'C',8.6,-18,7.2,-23.4,2.6,-26,'Z']);cc.fill();
      cc.fillStyle='rgba(90,73,54,.8)';gP(cc,['M',-10,-15.6,'C',-8.4,-17,-7.2,-18.4,-6.6,-19.8,'L',-10,-21.4,'Z']);cc.fill();
      cc.strokeStyle='#b49a74';cc.lineCap='round';cc.lineWidth=.6;gP(cc,['M',-5.6,-21.8,'C',-2.6,-25,2.6,-25.8,6.2,-23.8]);cc.stroke();cc.lineWidth=.4;gP(cc,['M',-3.2,-20.4,'C',-.4,-22.8,3,-23.2,5.8,-21.8]);cc.stroke();
      cc.strokeStyle='rgba(40,32,24,.55)';cc.lineWidth=.3;gP(cc,['M',-6.4,-20,'C',-4.8,-23.8,-1,-25.8,2.6,-26]);cc.stroke();gP(cc,['M',0,-20.4,'C',2,-22.4,4.8,-23,7.4,-21.8]);cc.stroke();});
    gRim(cc,SS,hp,F.rim,.35,.45,0,.6);gP(cc,hp);gInk(cc,SS,null,1);};
  const hair0=hair;if(P.chin2)hair=(cc,SS)=>{hair0(cc,SS);gLine(cc,SS,['M',-4.4,1.3,'C',-2.2,2.5,2.2,2.5,4.4,1.3],.5,rgba(F.sd,.55));};
  d3Head(c,S,{F,soft:P.soft,head:P.head||VADIM_HEAD,dx:P.dx,art:P.art,artScale:P.artScale,flip:P.flip,artRim:P.artRim,neckX:[-5.6,5.4],open:P.open,low:.42,look:P.look,ey:-11.6,by:-15.1,bw:.55,brow:'#6a5640',browUp:1,mouth:'flat',hair,rimDx:1.1,rim2:F.rim,rim2dx:-.9,
    iris:'#4a3624',iris2:'#6d5236',irisR:.7,noseW:.82,age:.25,talk:P.talk});
  c.restore();}
// рука по точкам в мире J (плечо, локоть, запястье), полутолщины R (см): рукав одним куском с плечом —
// контур только снаружи и по предплечью, со стороны тела — мягкая тень вместо линии
function d3Arm(c,cam,J,R,col,shd,o={}){const P=J.map(p=>cam.P(p));if(P.some(p=>!(p[2]>1)))return null;
  // сглаженная средняя линия
  const K=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],q=P[i+1],e=P[Math.min(P.length-1,i+2)];
    for(let s=0;s<6;s++){const u=s/6,u2=u*u,u3=u2*u,f=(k)=>.5*(2*b[k]+(-a[k]+q[k])*u+(2*a[k]-5*b[k]+4*q[k]-e[k])*u2+(-a[k]+3*b[k]-3*q[k]+e[k])*u3);
      K.push([f(0),f(1),d3lp(2*R[i]*cam.f/b[2],2*R[i+1]*cam.f/q[2],u),i+u]);}}
  const L=P[P.length-1];K.push([L[0],L[1],2*R[R.length-1]*cam.f/L[2],P.length-1]);
  const Lp=[],Rp=[];for(let i=0;i<K.length;i++){const a=K[Math.max(0,i-1)],b=K[Math.min(K.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,w=K[i][2]/2;
    Lp.push([K[i][0]+nx*w,K[i][1]+ny*w]);Rp.push([K[i][0]-nx*w,K[i][1]-ny*w]);}
  const outer=o.side>0?Lp:Rp,inner=o.side>0?Rp:Lp,ie=K.findIndex(k=>k[3]>=(o.elb??1)-.2),i0=Math.max(0,K.findIndex(k=>k[3]>=(o.s0||0)));
  const path=pts=>{c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);};
  // тень от руки на теле — до локтя
  if(o.bodyShadow!==false){c.save();c.beginPath();path(inner.slice(i0,ie+1));c.lineWidth=K[0][2]*.32;c.strokeStyle=rgba('#05070c',.32);c.lineCap='round';c.stroke();c.restore();}
  c.beginPath();path(Lp);for(let i=Rp.length-1;i>=0;i--)c.lineTo(Rp[i][0],Rp[i][1]);c.closePath();
  if(o.cast){c.save();c.shadowColor='rgba(4,10,18,.55)';c.shadowBlur=22;c.shadowOffsetY=16;c.fillStyle=col;c.fill();c.restore();}
  c.fillStyle=col;c.fill();
  // тень на рукаве — полосой со стороны, противоположной свету; складка на локте
  c.save();c.clip();c.beginPath();const sd=o.lit>0?Rp:Lp,mid=K.map((k,i)=>[d3lp(k[0],sd[i][0],.28),d3lp(k[1],sd[i][1],.28)]);
  path(sd);for(let i=mid.length-1;i>=0;i--)c.lineTo(mid[i][0],mid[i][1]);c.closePath();c.globalAlpha=o.shA??1;c.fillStyle=shd;c.fill();c.globalAlpha=1;
  if(o.rim){c.beginPath();const lt=o.lit>0?Lp:Rp,m2=K.map((k,i)=>[d3lp(lt[i][0],k[0],.14),d3lp(lt[i][1],k[1],.14)]);path(lt);for(let i=m2.length-1;i>=0;i--)c.lineTo(m2[i][0],m2[i][1]);c.closePath();c.fillStyle=rgba(o.rim,.55);c.fill();}
  const ek=K[Math.min(K.length-1,ie+1)];if(ek){c.strokeStyle=rgba('#05070c',.5);c.lineWidth=1.6;for(let s=-1;s<=1;s+=2){c.beginPath();c.moveTo(ek[0]+s*ek[2]*.08,ek[1]-ek[2]*.32);c.quadraticCurveTo(ek[0]+s*ek[2]*.22,ek[1],ek[0]+s*ek[2]*.06,ek[1]+ek[2]*.3);c.stroke();}}
  c.restore();
  c.lineWidth=o.lw||2.3;c.strokeStyle=o.ol||'#0c0f17';c.lineJoin='round';c.lineCap='round';
  c.beginPath();path(outer.slice(i0));c.stroke();c.beginPath();path(inner.slice(Math.max(i0,ie)));c.stroke();
  const ln=K.length-1,a=K[ln-2],b=K[ln];return {x:b[0],y:b[1],ang:Math.atan2(b[1]-a[1],b[0]-a[0]),s:cam.f/L[2]};}
// кисть ладонью вниз, пальцы вдоль +x: кисть и пальцы — одним силуэтом, пальцы разделены короткими линиями у кончиков
function d3Hand(c,S,L,Wd,col,sh,o={}){const w=Wd/2,pl=L*.47,fl=L*.53,fe=pl+fl*(1-.22*(o.curl||0)),ts=o.th||1;
  const thumb=['M',pl*.05,ts*w*.55,'C',pl*.4,ts*w*1.22,pl*.82,ts*w*1.4,pl*1.06,ts*w*1.2,'C',pl*1.18,ts*w*1.04,pl*1.08,ts*w*.8,pl*.86,ts*w*.7,'C',pl*.6,ts*w*.6,pl*.32,ts*w*.42,pl*.12,ts*w*.2,'Z'];
  const hand=['M',0,-w*.8,'C',pl*.45,-w*.98,pl*.9,-w*1.04,pl*1.04,-w*.97,'C',pl*1.4,-w*.94,fe*.94,-w*.88,fe*.985,-w*.56,'C',fe*1.03,-w*.2,fe*1.03,w*.24,fe*.975,w*.6,'C',fe*.93,w*.9,pl*1.35,w*.98,pl*1.03,w*.96,'C',pl*.82,w*1.0,pl*.4,w*.96,0,w*.78,'Z'];
  if(o.cast){gP(c,hand);c.save();c.shadowColor='rgba(4,10,18,.5)';c.shadowBlur=14*S.s;c.shadowOffsetY=10*S.s;c.fillStyle=col;c.fill();c.restore();}
  gP(c,thumb);gInk(c,S,sh,.85);
  gP(c,hand);c.fillStyle=col;c.fill();
  gIn(c,hand,()=>{c.fillStyle=sh;gP(c,['M',-2,w*(o.lit>0?.36:-.36),'L',L*1.2,w*(o.lit>0?.3:-.3),'L',L*1.2,w*(o.lit>0?2:-2),'L',-2,w*(o.lit>0?2:-2),'Z']);c.fill();
    c.fillStyle=rgba(sh,.55);gP(c,['M',pl*.98,-w,'C',pl*1.06,-w*.3,pl*1.06,w*.3,pl*.98,w,'L',pl*1.16,w,'C',pl*1.2,w*.3,pl*1.2,-w*.3,pl*1.16,-w,'Z']);c.fill();});
  gP(c,hand);gInk(c,S,null,1);
  [-w*.46,0,w*.46].forEach((y,i)=>gLine(c,S,['M',fe*.995-(i===1?.1:.4),y,'Q',fe-fl*.24,y+(i-1)*.12,fe-fl*.5,y+(i-1)*.22],.7,rgba(S.ol,.9)));
  [-w*.5,-w*.05,w*.4].forEach(y=>gLine(c,S,['M',pl*1.02,y,'q',.5,.25,1.05,.05],.4,rgba(S.ol,.45)));}
// кулак вокруг стакана (вид спереди): четыре пальца поперёк стекла, тыльная сторона слева, большой палец сверху
function d3Fist(c,S,gw,col,sh,o={}){const w=gw*.54,h=gw*.34;
  const back=['M',-w*1.05,-h*.95,'C',-w*.75,-h*1.2,-w*.2,-h*1.15,-w*.05,-h*.9,'L',-w*.02,h*.95,'C',-w*.3,h*1.18,-w*.85,h*1.1,-w*1.15,h*.8,'C',-w*1.3,h*.3,-w*1.25,-h*.5,-w*1.05,-h*.95,'Z'];
  gP(c,back);gInk(c,S,sh,1);
  for(let k=0;k<4;k++){const y0=-h*.92+k*h*.46,y1=y0+h*.48,xr=w*(.96-.05*Math.abs(k-1.5));
    const f=['M',-w*.2,y0,'C',w*.2,y0-h*.04,xr*.8,y0-h*.02,xr,y0+h*.1,'C',xr*1.12,y0+(y1-y0)*.5,xr*1.05,y1-h*.06,xr*.88,y1,'C',xr*.5,y1+h*.02,0,y1+h*.01,-w*.2,y1,'Z'];
    gP(c,f);gInk(c,S,col,.9);gIn(c,f,()=>{c.fillStyle=rgba(sh,.75);c.fillRect(-w,y1-h*.14,w*3,h*.2);c.fillStyle=rgba(sh,.5);c.fillRect(xr*.72,y0,w,h);});gP(c,f);gInk(c,S,null,.9);}
  const th=['M',-w*.95,-h*.72,'C',-w*.6,-h*1.32,w*.15,-h*1.36,w*.55,-h*1.05,'C',w*.68,-h*.92,w*.6,-h*.74,w*.4,-h*.76,'C',w*.0,-h*.82,-w*.45,-h*.62,-w*.95,-h*.72,'Z'];
  gP(c,th);gInk(c,S,col,1);gIn(c,th,()=>{c.fillStyle=rgba(sh,.6);c.fillRect(-w,-h*.86,w*2,h*.3);});gP(c,th);gInk(c,S,null,1);}

/* ---------- субтитры (как в главе 01) и строка места ---------- */
function d3subs(c,t,LN,y0=1400){for(const ln of LN){if(t<ln.a-.02||t>ln.b+.25)continue;const syl=w=>Math.max(1,(w.match(/[АЕЁИОУЫЭЮЯаеёиоуыэюя]/g)||[]).length)+.6,tot=ln.w.reduce((x,w)=>x+syl(w),0);
    let acc=0;const ws=ln.w.map((w,i)=>{const a=ln.a+(ln.b-ln.a)*acc/tot;acc+=syl(w);return {w,a,k:ln.k[i]};});
    const g=ln.g.find(([i0,i1])=>t<ws[i1-1].a+(ln.b-ln.a)*syl(ln.w[i1-1])/tot+.05)||ln.g[ln.g.length-1],G=ws.slice(g[0],g[1]),lt=t-G[0].a,sc=1+.06*Math.exp(-Math.max(0,lt)*20);
    c.save();c.font='900 84px Mont';const sp=22,wd=G.map(o=>c.measureText(o.w).width),tw=wd.reduce((x,v)=>x+v,0)+sp*(G.length-1);c.translate(540,y0);c.scale(sc,sc);let x=-tw/2;
    G.forEach((o,i)=>{const on=t>=o.a-.02;txt(c,o.w,x+wd[i]/2,0,{font:'900 84px Mont',fill:on?(o.k?'#ffd23f':'#ffffff'):'rgba(205,210,218,.7)',sw:14,stroke:'rgba(6,8,12,.95)'});x+=wd[i]+sp;});c.restore();}}
function d3hud(c,loc){c.save();c.fillStyle=LG(c,0,0,0,200,[[0,'rgba(4,6,10,.5)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,200);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();txt(c,loc,82,93,{font:'700 30px Man',fill:'rgba(255,255,255,.9)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});c.restore();}
// пыль в свете лампы: летит медленно, вспыхивает в луче
function d3dust(c,cx,cy,R,t,n,seed){c.save();c.globalCompositeOperation='screen';const r=rng(seed);
  for(let i=0;i<n;i++){const a=r()*TAU,d=Math.sqrt(r())*R,sp=.2+r()*.5,ph=r()*10,x=cx+Math.cos(a)*d+Math.sin(t*sp+ph)*14,y=cy+Math.sin(a)*d*1.3-((t*18*sp+ph*40)%(R*.6)),k=1-Math.min(1,Math.hypot(x-cx,y-cy)/R),
    s=.8+r()*2.2,al=k*(.25+.55*Math.pow(.5+.5*Math.sin(t*2.1*sp+ph*3),3));if(al<.02)continue;c.fillStyle=`rgba(210,230,255,${al})`;c.beginPath();c.arc(x,y,s,0,TAU);c.fill();}c.restore();}

/* ---------- кадр «вип»: камера медленно въезжает к Мише, Миша говорит, Вадим слушает со стаканом ---------- */
const D3VDUR=6,D3VSUB=[{a:.45,b:2.7,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,2],[2,3],[3,5]]},{a:2.95,b:5.4,w:['ДО','ОТКРЫТИЯ','ЕГО','КЛУБА','МЕСЯЦ'],k:[0,0,0,0,1],g:[[0,2],[2,4],[4,5]]}];
function d3vipFrame(t,o={}){const u=d3io(t/D3VDUR),hn=k=>d3n(t*.8,k),cu=o.cam??u;
  const E=[d3lp(2,-9,cu)+hn(1)*.5,d3lp(129,124,cu)+hn(2)*.35,d3lp(-50,-16,cu)],T=[d3lp(0,-12,cu)+hn(3)*.3,d3lp(110,108,cu),110];
  return d3cam(E,T,d3lp(1580,1640,cu));}
D3.vip=(c,t)=>{const cam=d3vipFrame(t),S={ol:'#0c0f17',lw:2.3,flat:true};
  c.fillStyle='#0d1119';c.fillRect(0,0,W,H);
  const L={k:V3.n([-.5,.75,-.45]),kw:.8,b:VL,bw:1.05,amb:0,bsm:null};
  d3rast(c,cam,VIP.room,{L,ss:2,fogc:[22,29,40],fd0:140,fk:.0024,rs:3});
  const lp=cam.P(VL),ls=cam.f/lp[2];
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,lp[0],lp[1],0,ls*100,[[0,'rgba(160,200,255,.4)'],[.4,'rgba(110,150,215,.13)'],[1,'rgba(110,150,215,0)']]);c.fillRect(0,0,W,H);c.restore();
  // люди: торс и голова — низ закроет стол
  const MC=[-27,107+Math.sin(t*1.9)*.25,86],VA=[31,111+Math.sin(t*1.7+1)*.2,92],mp=cam.P(MC),vp=cam.P(VA),ms=cam.f/mp[2],vs=cam.f/vp[2];
  const tyOf=(p,s,x)=>{let b=-1e9;for(const xx of [x-26,x-12,x,x+12,x+26]){const dx=Math.max(-VT.r+.1,Math.min(VT.r-.1,xx-VT.c[0])),zz=VT.c[1]+Math.sqrt(VT.r*VT.r-dx*dx),q=cam.P([VT.c[0]+dx,VT.y,zz]);b=Math.max(b,(q[1]-p[1])/s);}return b+18;};
  const mt=d3talk(t,[[.3,1.5],[1.8,3.2],[3.5,5.3]],3),bM=((t+.4)%3.4)<.13,bV=((t+1.7)%3.9)<.13,vl=t>3.1&&t<4.7?d3ss((t-3.1)/.35)*d3ss((4.7-t)/.35):0;
  const PM={F:D3FM,dx:.9+.5*Math.sin(t*1.1),tilt:.04+.025*Math.sin(t*2.2)+.03*mt,ty:tyOf(mp,ms,MC[0]),open:bM?.05:.46,look:.12,talk:mt,browsUp:mt*.35};
  const PV={F:D3FV,dx:d3lp(-1.4,-.5,vl),tilt:-.07+.01*Math.sin(t*1.3),ty:tyOf(vp,vs,VA[0]),open:bV?.05:.5,look:d3lp(-.42,.05,vl),talk:0};
  const draw=(p,s,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(s,s);fn(c,{...S,s},P);c.restore();};
  // рука Вадима на спинке дивана — за ним
  d3Arm(c,cam,[[VA[0]+17,97,VA[2]+3],[VA[0]+33,104.5,VA[2]+12],[VA[0]+46,110,VA[2]+16]],[6.2,5.4,4.2],'#1e2434','#121722',{side:-1,lit:1,elb:1,bodyShadow:false,rim:'#dcecff'});
  {const h=cam.P([VA[0]+46,110,VA[2]+16]),q=cam.P([VA[0]+56,111.5,VA[2]+18]);c.save();c.translate(h[0],h[1]);c.rotate(Math.atan2(q[1]-h[1],q[0]-h[0]));const s=cam.f/h[2];c.scale(s,s);d3Hand(c,{...S,s},17,8.4,D3FV.sk,D3FV.ss,{th:-1,lit:-1,curl:.6});c.restore();}
  draw(vp,vs,d3Vadim,PV);draw(mp,ms,d3Misha,PM);
  // стол и предметы, стакан Вадима — в руке
  const G=[VA[0]-9+Math.sin(t*.9)*.3,86+Math.sin(t*1.3)*.25,VA[2]-20];
  d3rast(c,cam,[...VIP.table,...d3tumbler(G[0],G[1],G[2],.6,6.4,1)],{L:{...L,bsm:VIP.sm},ss:2,fogc:[22,29,40],fd0:140,fk:.0024,rs:3});
  // тени людей на столе (свет лампы сзади)
  [[MC,ms],[VA,vs]].forEach(([C,s])=>{const dx=C[0]-VT.c[0],zz=VT.c[1]+Math.sqrt(Math.max(0,VT.r*VT.r-dx*dx))-14,q=cam.P([C[0],VT.y,zz]);c.save();c.globalCompositeOperation='multiply';c.translate(q[0],q[1]);c.scale(1,.42);
    c.fillStyle=RG(c,0,0,0,36*s,[[0,'rgba(8,12,22,.78)'],[1,'rgba(8,12,22,0)']]);c.fillRect(-40*s,-40*s,80*s,80*s);c.restore();});
  // руки поверх стола: Миша — ладонь у телефона, Вадим — стакан
  const am=d3Arm(c,cam,[[MC[0]+15.5,100,MC[2]+2],[MC[0]+18.2,93,MC[2]+2],[MC[0]+21.5,77.5,MC[2]-16],[MC[0]+9+Math.sin(t*1.7)*.4,75.8,MC[2]-31]],[3,5.8,5.8,3.9],'#b5bfcd','#6b778b',{side:-1,lit:1,s0:1,elb:2,cast:1,shA:.8});
  if(am){c.save();c.translate(am.x,am.y);c.rotate(am.ang);c.scale(am.s,am.s);d3Hand(c,{...S,s:am.s},17.5,8.6,D3FM.sk,D3FM.ss,{th:1,lit:1,cast:1,curl:.15});c.restore();}
  const gm=cam.P([G[0],G[1]+3.7,G[2]]),gs=cam.f/gm[2];
  d3Arm(c,cam,[[VA[0]-15.5,102,VA[2]+2],[VA[0]-18.2,95,VA[2]+3],[VA[0]-22,77.5,VA[2]-19],[G[0]-5.4,G[1]+3.6,G[2]+.5]],[3,5.8,5.8,4],'#1e2434','#121722',{side:1,lit:1,s0:1,elb:2,cast:1,shA:.45});
  c.save();c.translate(gm[0],gm[1]);c.scale(gs,gs);d3Fist(c,{...S,s:gs},8.9,D3FV.sk,D3FV.ss);c.restore();
  // воздух: пыль в свете, свечение лампы, плёнка
  d3dust(c,lp[0],lp[1]+ls*30,ls*120,t,70,11);
  glowDot(c,lp[0],lp[1],ls*42,'#cfe4ff',.6);
  c.save();c.fillStyle=LG(c,0,0,0,H*.5,[[0,'rgba(6,8,14,.42)'],[1,'rgba(6,8,14,0)']]);c.fillRect(0,0,W,H*.5);c.restore();
  fin10(c,t,{warm:'#9fb8d8',cool:'#14203a',ga:.12,vig:.6,bloom:.18});
  d3hud(c,'23:40 · КЛУБ, ВИП');if(Q.get('subs')!=='0')d3subs(c,t,D3VSUB,1500);};

/* =====================================================================================
   ДОГОВОР: стол тёмного дерева в кабинете шефа, кожаная подложка и папка, стопка листов, сверху — кредитный договор
   «Мегаполиса» (текст настоящий, читается крупно); ручка ставит подпись сама (рука за кадром), потом печать с ударом.
   На заднем плане — флажок на стойке (как в фильме, без триколора — флажок банка) и телефон. Свет — окно слева сзади.
   ===================================================================================== */
const DOC={},D3PW=2480,D3PH=3508,DPC=[0,30],DPY=76.5,DPA=-.06;   // лист: центр (x,z), высота, поворот
// подпись Макса — точки на листе (пиксели текстуры)
const D3SIG=[[430,3122],[452,3060],[478,3002],[500,3080],[520,3128],[548,3040],[574,2986],[598,3072],[620,3118],[652,3060],[690,3036],[724,3076],[760,3034],
  [792,2958],[812,3030],[840,3110],[872,3052],[910,3032],[948,3066],[990,3042],[1040,3020],[1110,3044],[1190,3008]];
const D3STAMP=[1030,3190];
function d3wrap(x,s,maxW){const ws=s.split(' '),L=[];let cur='';for(const w of ws){const t=cur?cur+' '+w:w;if(x.measureText(t).width>maxW&&cur){L.push(cur);cur=w;}else cur=t;}if(cur)L.push(cur);return L;}
function d3para(x,s,x0,y,w,lh,font,col,o={}){x.font=font;x.fillStyle=col;const L=d3wrap(x,s,w-(o.ind||0));
  L.forEach((ln,i)=>{const last=i===L.length-1,xs=x0+(i===0?(o.ind||0):0),wd=w-(i===0?(o.ind||0):0);
    if(o.just!==false&&!last){const ws=ln.split(' '),tw=ws.reduce((a,v)=>a+x.measureText(v).width,0),gap=(wd-tw)/Math.max(1,ws.length-1);let xx=xs;ws.forEach(v=>{x.fillText(v,xx,y);xx+=x.measureText(v).width+gap;});}
    else x.fillText(ln,xs,y);y+=lh;});return y;}
function d3docTex(){const cv=mk(D3PW,D3PH),x=cv.getContext('2d');x.fillStyle='#f5f2eb';x.fillRect(0,0,D3PW,D3PH);
  const r=rng(77);for(let i=0;i<9000;i++){x.fillStyle=`rgba(120,110,90,${r()*.05})`;x.fillRect(r()*D3PW,r()*D3PH,1+r()*3,1+r()*3);}
  x.textBaseline='alphabetic';const ink='#1f2633',L=220,R=D3PW-220,Wd=R-L;
  // шапка банка: знак «М» и название
  x.fillStyle='#1d2f5e';x.fillRect(L,180,150,150);x.fillStyle='#f5f2eb';x.font='800 118px Man';x.textAlign='center';x.fillText('М',L+75,300);
  x.textAlign='left';x.fillStyle='#1d2f5e';x.font='800 84px Man';x.letterSpacing='10px';x.fillText('БАНК «МЕГАПОЛИС»',L+190,262);x.letterSpacing='3px';
  x.font='600 40px Man';x.fillStyle='#4a5160';x.fillText('открытое акционерное общество · Москва',L+192,318);x.letterSpacing='0px';
  x.fillStyle='#b9312a';x.fillRect(L,380,Wd,7);
  x.textAlign='center';x.fillStyle=ink;x.font='800 76px Man';x.fillText('КРЕДИТНЫЙ ДОГОВОР № 4471/12',D3PW/2,540);
  x.font='600 44px Man';x.textAlign='left';x.fillText('г. Москва',L,640);x.textAlign='right';x.fillText('«14» апреля 2012 г.',R,640);x.textAlign='left';
  let y=760;const body='500 44px Man',bh='800 46px Man',lh=64;
  y=d3para(x,'Открытое акционерное общество «Банк Мегаполис», именуемое в дальнейшем «Банк», в лице кредитного инспектора Андреева Максима Евгеньевича, действующего на основании доверенности, с одной стороны, и Заёмщик, указанный в разделе 4 настоящего договора, с другой стороны, заключили настоящий договор о нижеследующем.',L,y,Wd,lh,body,ink,{ind:80})+40;
  x.font=bh;x.fillStyle=ink;x.fillText('1. ПРЕДМЕТ ДОГОВОРА',L,y);y+=78;
  y=d3para(x,'1.1. Банк предоставляет Заёмщику кредит на строительство коттеджного посёлка «Рай миллионеров» (далее — «Объект»), а Заёмщик обязуется возвратить кредит и уплатить проценты в порядке и в сроки, установленные настоящим договором.',L,y,Wd,lh,body,ink,{ind:80})+14;
  y=d3para(x,'1.2. Земельный участок под Объект передаётся Банку в залог до полного исполнения обязательств Заёмщика.',L,y,Wd,lh,body,ink,{ind:80})+40;
  x.font=bh;x.fillStyle=ink;x.fillText('2. СУММА, СРОК И ПРОЦЕНТЫ',L,y);y+=78;
  y=d3para(x,'2.1. Сумма кредита, процентная ставка и график погашения указаны в Приложении № 1, которое является неотъемлемой частью настоящего договора.',L,y,Wd,lh,body,ink,{ind:80})+14;
  y=d3para(x,'2.2. Кредит выдаётся частями по мере строительства Объекта на основании заявок Заёмщика.',L,y,Wd,lh,body,ink,{ind:80})+40;
  x.font=bh;x.fillStyle=ink;x.fillText('3. ОБЕСПЕЧЕНИЕ',L,y);y+=78;
  y=d3para(x,'3.1. Исполнение обязательств Заёмщика обеспечивается залогом земельного участка и поручительством учредителей Заёмщика.',L,y,Wd,lh,body,ink,{ind:80})+50;
  x.font=bh;x.fillStyle=ink;x.fillText('4. ПОДПИСИ СТОРОН',L,y);
  const yb=2860;x.font='800 44px Man';x.fillText('БАНК',L,yb);x.fillText('ЗАЁМЩИК',1340,yb);x.font='600 40px Man';x.fillStyle='#3a4150';x.fillText('Кредитный инспектор',L,yb+62);x.fillText('Генеральный директор',1340,yb+62);
  x.fillStyle=ink;x.fillRect(L,3130,620,5);x.fillRect(1340,3130,620,5);x.font='600 40px Man';x.fillStyle='#3a4150';x.fillText('/ М. Е. Андреев /',L+640,3130);x.fillText('М. П.',L,3230);x.fillText('М. П.',1340,3230);
  // подпись заёмщика — уже стоит
  x.strokeStyle='#22357a';x.lineWidth=9;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(1370,3110);x.bezierCurveTo(1430,2990,1470,3150,1530,3060);x.bezierCurveTo(1580,2990,1650,3130,1740,3040);x.bezierCurveTo(1790,2995,1840,3080,1900,3050);x.stroke();
  x.font='500 36px Man';x.fillStyle='#6b7080';x.textAlign='right';x.fillText('стр. 1 из 4',R,3400);x.textAlign='left';
  return cv;}
// пустые листы под договором — строки серым
function d3blankTex(){const cv=mk(620,877),x=cv.getContext('2d');x.fillStyle='#efebe2';x.fillRect(0,0,620,877);x.fillStyle='#b8b3a8';for(let i=0;i<34;i++){const y=90+i*22;if(i%9===8)continue;x.fillRect(55,y,i%9===7?300:510,5);}return cv;}
function d3flagTex(){const cv=mk(300,200),x=cv.getContext('2d');x.fillStyle='#eef0f2';x.fillRect(0,0,300,200);x.fillStyle='#1d2f5e';x.fillRect(110,48,80,80);
  x.fillStyle='#eef0f2';x.font='800 64px Man';x.textAlign='center';x.fillText('М',150,112);x.fillStyle='#1d2f5e';x.font='800 22px Man';x.fillText('МЕГАПОЛИС',150,160);return cv;}
function d3img(cv){const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height);return {w:cv.width,h:cv.height,d:d.data};}
function d3tex(T,u,v){const x=Math.max(0,Math.min(T.w-1.001,u*T.w-.5)),y=Math.max(0,Math.min(T.h-1.001,v*T.h-.5)),ix=x|0,iy=y|0,fx=x-ix,fy=y-iy,w=T.w,d=T.d,
  i00=(iy*w+ix)*4,i10=i00+4,i01=i00+w*4,i11=i01+4,a=(1-fx)*(1-fy),b=fx*(1-fy),c=(1-fx)*fy,e=fx*fy;
  return [d[i00]*a+d[i10]*b+d[i01]*c+d[i11]*e,d[i00+1]*a+d[i10+1]*b+d[i01+1]*c+d[i11+1]*e,d[i00+2]*a+d[i10+2]*b+d[i01+2]*c+d[i11+2]*e];}
// лист бумаги: (u,v) → точка; v=0 — верх листа (дальний от камеры край)
function d3sheetMesh(cx,cz,y,ang,w,h,nu,nv,bend){const ca=Math.cos(ang),sa=Math.sin(ang);
  return d3grid(nu,nv,(i,j)=>{const u=i/(nu-1),v=j/(nv-1),lx=(u-.5)*w,lz=(.5-v)*h,dy=bend?bend(u,v):0;return [cx+lx*ca-lz*sa,y+dy,cz+lx*sa+lz*ca];},(i,j)=>[i/(nu-1),j/(nv-1),0],false,true);}
// материал с картинкой: тона — картинка × свет
function d3texMat(getT,o={}){const sh=d3hex(o.shade||'#7d8aa0'),dk=d3hex(o.deep||'#4c556a');
  return d3M({c:'#ffffff',s:'#ffffff',t1:o.t1??.18,t0:o.t0??-.2,shd:true,ss:o.ss,ssP:o.ssP,ssA:o.ssA,proc:(Q)=>{const T=getT();const col=d3tex(T,Q.a0,Q.a1);
    return [col,[col[0]*sh[0]/255,col[1]*sh[1]/255,col[2]*sh[2]/255],[col[0]*dk[0]/255,col[1]*dk[1]/255,col[2]*dk[2]/255]];}});}
// ось +y сетки → направление d
function d3basisY(d){d=V3.n(d);const a=Math.abs(d[1])<.95?[0,1,0]:[1,0,0],ex=V3.n(V3.x(a,d)),ez=V3.x(ex,d);return [[ex[0],d[0],ez[0]],[ex[1],d[1],ez[1]],[ex[2],d[2],ez[2]]];}
// перьевая ручка: кончик в начале координат, корпус вдоль +y
function d3penMeshes(){const nib=d3lathe([[0,0],[.06,.08],[.24,.8],[.4,1.6],[.46,2.25]],24),sec=d3lathe([[.46,2.25],[.5,2.6],[.56,4.3],[.6,4.35]],28),ring=d3lathe([[.6,4.35],[.66,4.45],[.66,4.95],[.6,5.05]],28),
    body=d3lathe([[.6,5.05],[.64,5.3],[.68,9],[.66,12.4],[.58,13.6],[.4,14.3],[0,14.55]],32);
  nib.V=nib.V.map(v=>[v[0],v[1],v[2]*.42]);nib.N=gridN13(nib.V,5,24,true);
  return {nib,sec,ring,body};}
const D3PEN=d3penMeshes();
function d3pen(tip,dir,roll){const R=d3mm(d3basisY(dir),d3Ry(roll||0)),g=d3M({c:'#e8c779',s:'#a9833c',d:'#6b4f1e',t1:.2,t0:-.2,sp:'#fff6dc',spT:.95,rim:'#fff2c8',rimT:.8}),
    bk=d3M({c:'#2a2c33',s:'#15161b',d:'#0b0b0f',t1:.25,t0:-.2,sp:'#e9eef6',spT:.965,rim:'#9aa6b8',rimT:.78,rimB:-1});
  return [d3mesh(d3xf(D3PEN.nib,R,tip),g,{oid:'pen'}),d3mesh(d3xf(D3PEN.sec,R,tip),bk,{oid:'pen'}),d3mesh(d3xf(D3PEN.ring,R,tip),g,{oid:'pen'}),d3mesh(d3xf(D3PEN.body,R,tip),bk,{oid:'pen'})];}
// печать: резина, деревянная колодка, ручка-шар
// печать: квадратная колодка на резине, шея и ручка-грибок — сверху читается как печать
const D3STB=d3slab(6.8,6.8,1.1,1.5,{n:5,ch:.35}),D3STR=d3slab(6.3,6.3,.9,.5,{n:5,ch:.1}),D3STK=d3lathe([[1.05,1.9],[.88,2.4],[.84,3.6],[1.5,4.1],[1.95,4.9],[1.9,5.7],[1.3,6.3],[.6,6.5],[0,6.52]],36);
function d3stamp(pos,tilt){const R=d3Rz(tilt||0),wd=d3M({c:'#8a5a32',s:'#5c3a1d',d:'#36210f',t1:.22,t0:-.2,sp:'#ffe4c2',spT:.975,rim:'#e7c49a',rimT:.8}),rb=d3M({c:'#3a2622',s:'#24170f',d:'#150d08',t1:.22,t0:-.2}),
  up=(m,dy)=>d3xf(d3xf(m,d3Ry(.35),[0,dy,0]),R,pos);
  return [d3mesh(up(D3STR.top,0),rb,{oid:'stamp'}),d3mesh(up(D3STR.side,0),rb,{oid:'stamp'}),d3mesh(up(D3STB.top,.45),wd,{oid:'stamp'}),d3mesh(up(D3STB.side,.45),wd,{oid:'stamp'}),d3mesh(up(D3STK,0),wd,{oid:'stamp'})];}
const WOODA=['#4a2f1f','#3a2416','#24160d'].map(d3hex),WOODB=['#3c2618','#2d1c11','#1c1109'].map(d3hex);
function d3docBuild(){DOC.base=d3docTex();DOC.cv=mk(D3PW,D3PH);DOC.T=d3img(DOC.base);DOC.blank=d3img(d3blankTex());DOC.flag=d3img(d3flagTex());DOC.sig=-1;DOC.stk=-1;
  const desk=d3grid(31,31,(i,j)=>[-150+300*i/30,75,-60+260*j/30],(i,j)=>[0,0,0],false,true);desk.N=desk.N.map(()=>[0,1,0]);
  const wood=d3M({c:'#4a2f1f',s:'#3a2416',d:'#24160d',t1:.2,t0:-.15,ss:'#8e7a6c',ssP:3,ssA:.45,proc:Q=>{const g=Math.sin(Q.px*.09+3.2*Math.sin(Q.pz*.031+Q.px*.004)+1.7*Math.sin(Q.px*.017+Q.pz*.006));return g>.55?WOODB:WOODA;}});
  const pad=d3slab(66,48,1.4,.5,{n:5,ch:.15}),padM=d3M({c:'#2c2522',s:'#1d1816',d:'#120f0e',t1:.2,t0:-.15,ss:'#5d5653',ssP:4,ssA:.35});
  const fold=d3slab(25,33.5,.9,.9,{n:5,ch:.2}),foldM=d3M({c:'#3a2a22',s:'#271c16',d:'#17100c',t1:.2,t0:-.15,rim:'#8c7464',rimT:.86});
  const Rp=d3Ry(.03),Rf=d3Ry(-.05);
  DOC.stat=[d3mesh(desk,wood,{oid:'desk',two:true}),d3mesh(d3xf(pad.top,Rp,[2,75,34]),padM,{oid:'pad'}),d3mesh(d3xf(pad.side,Rp,[2,75,34]),padM,{oid:'pad'}),
    d3mesh(d3xf(fold.top,Rf,[1.5,75.5,30.5]),foldM,{oid:'fold'}),d3mesh(d3xf(fold.side,Rf,[1.5,75.5,30.5]),foldM,{oid:'fold'}),
    d3mesh(d3sheetMesh(1.2,30.8,76.43,DPA+.07,21,29.7,2,2),d3texMat(()=>DOC.blank),{oid:'sh1'}),d3mesh(d3sheetMesh(.4,30.3,76.47,DPA-.035,21,29.7,2,2),d3texMat(()=>DOC.blank),{oid:'sh2'})];
  // флажок банка на хромированной стойке (как на кадре из фильма)
  const chrome=d3M({c:'#d7e0e8',s:'#8d9aa6',d:'#4d5864',t1:.2,t0:-.2,sp:'#ffffff',spT:.94,rim:'#f2f7fc',rimT:.7}),FX=-24,FZ=64;
  DOC.stat.push(d3mesh(d3xf(d3lathe([[0,0],[4.2,0],[4.3,.6],[3.6,1.3],[.5,1.6],[0,1.6]],32),d3Ry(0),[FX,75,FZ]),chrome,{oid:'flagbase'}),
    d3mesh(d3xf(d3lathe([[.3,1.5],[.3,29],[.46,29.3],[.46,30],[0,30.3]],16),d3Ry(0),[FX,75,FZ]),chrome,{oid:'pole'}));
  // телефон на столе
  const tb=d3slab(23,19,2,4.5,{n:6,ch:1.6}),hs=d3slab(23.5,5.2,2.3,3.2,{n:6,ch:1.1}),gray=d3M({c:'#3a3f47',s:'#262a31',d:'#16181d',t1:.22,t0:-.15,rim:'#8c96a4',rimT:.82,sp:'#c8d2de',spT:.985});
  const Rt=d3Ry(-.35);DOC.stat.push(d3mesh(d3xf(tb.top,Rt,[33,75,74]),gray,{oid:'tel'}),d3mesh(d3xf(tb.side,Rt,[33,75,74]),gray,{oid:'tel'}),
    d3mesh(d3xf(hs.top,Rt,[32,79.5,81]),gray,{oid:'tel2'}),d3mesh(d3xf(hs.side,Rt,[32,79.5,81]),gray,{oid:'tel2'}));
  DOC.FX=FX;DOC.FZ=FZ;}
// договор: текстура с подписью до доли k и печатью (s — сила удара 0…1)
function d3docUpd(k,stk){k=Math.round(k*200)/200;if(k===DOC.sig&&stk===DOC.stk)return;DOC.sig=k;DOC.stk=stk;const x=DOC.cv.getContext('2d');x.drawImage(DOC.base,0,0);
  if(k>0){const n=k*(D3SIG.length-1),ni=Math.floor(n),fr=n-ni;x.strokeStyle='#162a72';x.lineWidth=11;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(...D3SIG[0]);
    for(let i=1;i<=Math.min(ni,D3SIG.length-1);i++){const a=D3SIG[i-1],b=D3SIG[i];x.quadraticCurveTo((a[0]+b[0])/2+10,(a[1]+b[1])/2-16,b[0],b[1]);}
    if(ni<D3SIG.length-1&&fr>0){const a=D3SIG[ni],b=D3SIG[ni+1];x.lineTo(a[0]+(b[0]-a[0])*fr,a[1]+(b[1]-a[1])*fr);}x.stroke();}
  if(stk>0){x.save();x.translate(...D3STAMP);x.rotate(-.16);x.globalAlpha=.86*stk;const col='#5a2a86';x.strokeStyle=col;x.lineWidth=16;x.beginPath();x.arc(0,0,250,0,TAU);x.stroke();x.lineWidth=7;x.beginPath();x.arc(0,0,196,0,TAU);x.stroke();
    x.fillStyle=col;x.font='800 46px Man';x.textAlign='center';const s='БАНК «МЕГАПОЛИС» · МОСКВА · ';for(let i=0;i<s.length;i++){x.save();x.rotate(-Math.PI/2+i/s.length*TAU);x.translate(0,-212);x.fillText(s[i],0,0);x.restore();}
    x.font='800 64px Man';x.fillText('ДЛЯ',0,-6);x.fillText('ДОКУМЕНТОВ',0,64);x.globalCompositeOperation='destination-out';const r=rng(5);for(let i=0;i<1400;i++){x.fillStyle=`rgba(0,0,0,${r()*.5})`;x.fillRect(-260+r()*520,-260+r()*520,2+r()*6,2+r()*6);}x.restore();}
  DOC.T=d3img(DOC.cv);}
// точка листа (пиксели текстуры) → мир
function d3pagePt(px,py,lift=0){const u=px/D3PW,v=py/D3PH,ca=Math.cos(DPA),sa=Math.sin(DPA),lx=(u-.5)*21,lz=(.5-v)*29.7;return [DPC[0]+lx*ca-lz*sa,DPY+.02+lift,DPC[1]+lx*sa+lz*ca];}
function d3sigAt(k){const n=d3cl(k)*(D3SIG.length-1),ni=Math.min(D3SIG.length-2,Math.floor(n)),fr=n-ni,a=D3SIG[ni],b=D3SIG[ni+1];return [a[0]+(b[0]-a[0])*fr,a[1]+(b[1]-a[1])*fr];}

/* ---------- кадр «договор»: ручка лежит → поднимается → подпись → печать с ударом; камера наклоняется к подписи ---------- */
const D3DDUR=6.2,D3DSUB=[{a:1.95,b:3.5,w:['ТЫ','ПОДПИСЫВАЕШЬ','НЕ','ГЛЯДЯ'],k:[0,1,0,1],g:[[0,2],[2,4]]}];
function d3key(K,t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],u=d3io((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>Array.isArray(v)?v.map((q,k)=>d3lp(q,b[j+1][k],u)):d3lp(v,b[j+1],u));}
D3.doc=(c,t)=>{const hn=k=>d3n(t*.7,k);
  const CK=[[0,[-3,111,-8],[-1,76,34],1500],[1.25,[-3,116,-11],[-1.5,76,33],1520],[3.0,[-7,103,-1],[-3.5,75.5,21],1640],[6.2,[-6,100,1],[-2.5,75.5,20],1700]];
  let [E,Tg,f]=d3key(CK,t);const sh=t>4.55&&t<4.9?Math.exp(-(t-4.55)*14)*Math.sin((t-4.55)*70)*.55:0;
  E=[E[0]+hn(1)*.35,E[1]+hn(2)*.25+sh,E[2]];const cam=d3cam(E,Tg,f);
  // подпись и печать
  const sk=d3cl((t-1.95)/1.5),st=t<4.55?0:1;d3docUpd(sk,st);
  // ручка: лежит → подъём → пишет → уходит вправо вверх
  const rest=[d3pagePt(1560,1980,.62),V3.n([.9,.035,.42])],wdir=V3.n([.78,.58,.22]);let tip,dir;
  if(t<1.2){[tip,dir]=rest;}
  else if(t<1.95){const u=d3io((t-1.2)/.75),s0=d3pagePt(...D3SIG[0],0),lift=Math.sin(u*Math.PI)*5;tip=[d3lp(rest[0][0],s0[0],u),d3lp(rest[0][1],s0[1],u)+lift,d3lp(rest[0][2],s0[2],u)];dir=V3.n(mix3(rest[1],wdir,u));}
  else if(t<3.45){const q=d3sigAt(sk),p=d3pagePt(q[0],q[1],0);tip=p;dir=V3.n([wdir[0]+Math.sin(t*9)*.03,wdir[1],wdir[2]+Math.cos(t*7)*.03]);}
  else{const u=d3io((t-3.45)/.7),q=d3pagePt(...D3SIG[D3SIG.length-1],0);tip=[q[0]+u*22,q[1]+u*12,q[2]+u*4];dir=wdir;}
  const pen=d3pen(tip,dir,.3);
  // печать: сверху → удар → вверх
  const sp=d3pagePt(...D3STAMP,0);let sy=200;if(t>3.95&&t<4.55){const u=(t-3.95)/.6;sy=d3lp(60,.04,u*u);}else if(t>=4.55&&t<4.9)sy=.04;else if(t>=4.9&&t<5.6){const u=d3io((t-4.9)/.7);sy=d3lp(.04,70,u);}
  const stamp=sy<150?d3stamp([sp[0],sp[1]+sy,sp[2]],t<4.55?.05*(1-(t-3.95)/.6):0):[];
  // флажок: ткань чуть колышется
  const FX=DOC.FX,FZ=DOC.FZ,flag=d3grid(12,8,(i,j)=>{const u=i/11,v=j/7,w=Math.sin(u*3.2-t*2.4)*u*.9;return [FX+.35+u*15,75+29.4-v*10-u*u*.5,FZ+w];},(i,j)=>[i/11,j/7,0],false);
  const fm=d3mesh(flag,d3texMat(()=>DOC.flag,{shade:'#9aa6b6',deep:'#6b7686'}),{oid:'flag',two:true});
  const page=d3mesh(d3sheetMesh(DPC[0],DPC[1],DPY,DPA,21,29.7,40,56,(u,v)=>.08*Math.sin(u*Math.PI)+.25*Math.pow(Math.max(0,u-.82)/.18,2)*Math.max(0,v-.75)/.25),d3texMat(()=>DOC.T),{oid:'page'});
  const all=[...DOC.stat,fm,page,...pen,...stamp];
  const L={k:V3.n([-.62,.64,.45]),kw:1,b:[-420,330,320],bw:0,amb:0};
  L.ksm=d3smap(all.filter(m=>m.mat!==DOC.stat[0].mat),[.62,-.64,-.45],[2,76,36],96,2600);
  c.fillStyle='#120c08';c.fillRect(0,0,W,H);
  d3rast(c,cam,all,{L,ss:2,fogc:[24,20,18],fd0:70,fk:.006,rs:3,dmin:.6,dk:.02});
  // свет окна слева — тёплая пыль и мягкое пятно
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,W,H*.7,[[0,'rgba(170,195,230,.16)'],[.6,'rgba(170,195,230,0)']]);c.fillRect(0,0,W,H);c.restore();
  fin10(c,t,{warm:'#ffcc99',cool:'#1b2a44',ga:.1,vig:.55,bloom:.16});
  d3hud(c,'19:06 · КАБИНЕТ ШЕФА');if(Q.get('subs')!=='0')d3subs(c,t,D3DSUB,1560);};
