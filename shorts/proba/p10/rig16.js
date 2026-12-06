"use strict";
/* «Духless» v15 — руки на суставах (07.12; Андрей: «руки ток делай, не надо там обрубки»; Gemini: «рука-блок торчит из галстука при мёртвых плечах»).
   Было: корпус gTorsoN рисовал руки частью силуэта, а предплечье — трубкой от локтя на краю стола; поднять кисть = обрубок вверх.
   Стало:
     корпус без рук (бока по груди, плечо — край пиджака);
     рука — плечо → локоть → запястье; локоть считается в 3D (две кости, «полюс» — куда смотрит локоть: вниз и чуть наружу),
     рисуется ортогонально: рукав одной трубкой с изгибом в локте, манжета рубашки, кисть с пальцами (gHand) или кулак (gFist);
     кисть выше стола — плечо чуть поднимается.
   Координаты — человека (≈ см): подбородок 0, плечи на y ≈ 10, стол — ty.
   Подменяет gTorsoN, c2arm, c2vadimGlass, пока R16.on. R16.dbg — кости поверх. */
const R16={on:1,L1:29,L2:26,dbg:(typeof Q!=='undefined'&&Q.get('dbg')==='1')?1:0,hand:1.12};

/* ---------- корпус без рук ---------- */
{const T0=gTorsoN;
gTorsoN=function(c,S,P,cloth){if(!R16.on||P.noRig)return T0(c,S,P,cloth);
  const ty=P.ty,F=P.F,lean=P.cx||0,yb=ty+(P.below??22);
  const body=['M',-6.4+lean,4.6,'C',-11.4,6,-17.2,7,-20.4,9.8,'C',-22.4,11.6,-22.2,15.4,-20,18.8,'C',-18.5,21.4,-18,24.6,-18,28.2,
    'C',-18,ty-6,-18.2,ty,-18.4,yb,'L',18.4,yb,'C',18.2,ty,18,ty-6,18,28.2,'C',18,24.6,18.5,21.4,20,18.8,'C',22.2,15.4,22.4,11.6,20.4,9.8,'C',17.2,7,11.4,6,6.4+lean,4.6,'Z'];
  gP(c,body);c.fillStyle=cloth.c;c.fill();
  gIn(c,body,()=>{c.fillStyle=cloth.s;gP(c,['M',4+lean,4,'L',30,8,'L',30,yb+6,'L',11.4,yb+6,'C',11.2,ty-8,10.8,24,9.6,17,'C',8,11.4,6.4,7.6,4+lean,4,'Z']);c.fill();
    c.fillStyle=LG(c,0,ty-9,0,ty+4,[[0,rgba(cloth.d,0)],[1,rgba(cloth.d,.7)]]);c.fillRect(-30,ty-9,60,yb-ty+16);});
  gRim(c,S,body,F.rim,(P.rimDx??-1)*.45,.45,0,.55);if(P.rim2)gRim(c,S,body,P.rim2,(P.rim2dx??1)*.35,.35,0,.3);
  gP(c,body);gInk(c,S,null,1);return body;};}

/* ---------- две кости: локоть по полюсу ---------- */
function r16ik(S3,W3,L1,L2,pole){const dv=[W3[0]-S3[0],W3[1]-S3[1],W3[2]-S3[2]],d=Math.hypot(dv[0],dv[1],dv[2])||1,u=dv.map(v=>v/d);
  const dm=Math.min(L1+L2-.05,Math.max(Math.abs(L1-L2)+.05,d)),a=(L1*L1-L2*L2+dm*dm)/(2*dm),h=Math.sqrt(Math.max(0,L1*L1-a*a));
  const pd=pole[0]*u[0]+pole[1]*u[1]+pole[2]*u[2];let v=[pole[0]-pd*u[0],pole[1]-pd*u[1],pole[2]-pd*u[2]];const vl=Math.hypot(v[0],v[1],v[2])||1;v=v.map(x=>x/vl);
  return [S3[0]+u[0]*a+v[0]*h,S3[1]+u[1]*a+v[1]*h,S3[2]+u[2]*a+v[2]*h];}
// плечо, локоть, запястье в координатах человека; w — где запястье на картинке; z — насколько кисть перед корпусом
function r16joints(k,ty,w,o={}){const raise=c1cl((ty+2-w[1])/14),S3=[k*(o.sx??19.6),(o.sy??14)-1.8*raise,-3];
  let z=o.z??(w[1]>=ty?14+(w[1]-ty)*1.1:12+(ty-w[1])*.45);
  const L1=o.L1||R16.L1,L2=o.L2||R16.L2,dxy=Math.hypot(w[0]-S3[0],w[1]-S3[1]),reach=L1+L2-.4;
  if(Math.hypot(dxy,z-S3[2])>reach&&dxy<reach)z=S3[2]+Math.sqrt(reach*reach-dxy*dxy);
  const W3=[w[0],w[1],z],E3=r16ik(S3,W3,L1,L2,o.pole||[k*.22,1,.1]);
  return {S:[S3[0],S3[1]],E:[E3[0],E3[1]],W:[w[0],w[1]],S3,E3,W3};}
// локоть в мире сцены (см, y вниз): круг возможных локтей, берём ближний к «полюсу», но не ниже ylim (локоть не проваливается в стол)
function r16solve(S3,W3,L1,L2,pole,ylim){const dv=[W3[0]-S3[0],W3[1]-S3[1],W3[2]-S3[2]],d=Math.hypot(dv[0],dv[1],dv[2])||1,u=dv.map(v=>v/d);
  if(d>=L1+L2-.1)return S3.map((v,i)=>v+u[i]*L1*d/(L1+L2));
  const dm=Math.max(Math.abs(L1-L2)+.05,d),a=(L1*L1-L2*L2+dm*dm)/(2*dm),h=Math.sqrt(Math.max(0,L1*L1-a*a)),Cc=S3.map((v,i)=>v+u[i]*a);
  const pd=pole[0]*u[0]+pole[1]*u[1]+pole[2]*u[2];let v1=[pole[0]-pd*u[0],pole[1]-pd*u[1],pole[2]-pd*u[2]];let vl=Math.hypot(v1[0],v1[1],v1[2]);
  if(vl<1e-4){v1=Math.abs(u[1])<.9?[u[2],0,-u[0]]:[1,0,0];vl=Math.hypot(v1[0],v1[1],v1[2]);}v1=v1.map(x=>x/vl);
  const v2=[u[1]*v1[2]-u[2]*v1[1],u[2]*v1[0]-u[0]*v1[2],u[0]*v1[1]-u[1]*v1[0]];let best=null,bs=-1e9;
  for(let i=0;i<96;i++){const f=i/96*TAU,cf=Math.cos(f),sf=Math.sin(f),E=[0,1,2].map(j=>Cc[j]+h*(cf*v1[j]+sf*v2[j])),sc=cf-(ylim!=null&&E[1]>ylim?(E[1]-ylim)*2:0);if(sc>bs){bs=sc;best=E;}}
  return best;}
// рука в мире: A — подбородок человека (мир), p — его cam.P (якорь картинки), W — запястье (мир); вернёт суставы в координатах человека и масштабы по глубине
function r16jointsW(cam,A,p,k,W,o={}){const yw=cam.o.yaw||0,Rx=[Math.cos(yw),0,-Math.sin(yw)],Fw=[Math.sin(yw),0,Math.cos(yw)],raise=c1cl(((o.ylim??1e9)-W[1])/14);
  const sx=o.sx??19.6,S3=[A[0]+Rx[0]*k*sx,A[1]+(o.sy??14)-1.8*raise,A[2]+Rx[2]*k*sx];
  const pole=o.pole||[Rx[0]*k*.3+Fw[0]*.25,1,Rx[2]*k*.3+Fw[2]*.25],E3=r16solve(S3,W,o.L1||R16.L1,o.L2||R16.L2,pole,o.ylim);
  const L=q=>{const P=cam.P(q[0],q[1],q[2]);return [[(P[0]-p[0])/p[3],(P[1]-p[1])/p[3]],P[3]/p[3]];};
  const [Sl,ks]=L(S3),[El,ke]=L(E3),[Wl,kw]=L(W);return {S:Sl,E:El,W:Wl,k:[ks,ke,kw],S3,E3,W3:W};}
// рукав: плечо → локоть → у манжеты; манжета; кисть (H.fist — кулак, H.none — без кисти)
function r16arm(c,S,F,k,J,cl,o={}){const s=o.s||1,E=J.E,Wp=J.W,Sp=J.S,fd=[Wp[0]-E[0],Wp[1]-E[1]],fl=Math.hypot(fd[0],fd[1])||1,fu=[fd[0]/fl,fd[1]/fl];
  const kw0=(J.k||[1,1,1])[2],se=[Wp[0]-fu[0]*2.3*s*kw0,Wp[1]-fu[1]*2.3*s*kw0],cu0=[Wp[0]-fu[0]*2.9*s*kw0,Wp[1]-fu[1]*2.9*s*kw0];
  const L=(a,b,q)=>[lp(a[0],b[0],q),lp(a[1],b[1],q)];
  const kk=J.k||[1,1,1],kS=kk[0],kE=kk[1],kW=kk[2],pts=[Sp,L(Sp,E,.58),E,L(E,se,.42),se],ws=[11.4*kS,10.5*lp(kS,kE,.6),9.7*kE,9*lp(kE,kW,.5),8.4*kW];
  gTube(c,S,pts,ws,cl.c,k<0?{shade:rgba(cl.s,.95),side:-1,k:.36,cap0:true,cast:o.cast??1,rim:[F.rim,.7,.4,.6]}:{shade:cl.s,side:1,k:.5,cap0:true,cast:o.cast??1,rim:[F.rim,-.7,.4,.7]});
  gTube(c,S,[cu0,[Wp[0]-fu[0]*.4,Wp[1]-fu[1]*.4]],[7.6*kW,7.3*kW],cl.cuff||'#e8ecf1',{cap:false,w:.8});
  if(o.noHand)return;
  const fa=Math.atan2(fu[1],fu[0]),ang=o.ang??(fa+(k<0?-.32:.32)),hs=R16.hand*(o.hs||1)*kW;
  if(o.fist)gFist(c,S,Wp[0]+fu[0]*2.4,Wp[1]+fu[1]*2.4,7.4*hs,F.sk,F.ss,{flip:k>0});
  else gHand(c,S,Wp[0],Wp[1],ang,(o.L||15)*hs*(o.fl||1),(o.Wd||7.6)*hs,F.sk,F.ss,k<0?{curl:o.curl??.2,cast:1}:{curl:o.curl??.3,flip:true,cast:1});
  if(R16.dbg){c.save();c.lineWidth=1.2/S.s;c.strokeStyle='#00ff88';c.beginPath();c.moveTo(Sp[0],Sp[1]);c.lineTo(E[0],E[1]);c.lineTo(Wp[0],Wp[1]);c.stroke();
    c.fillStyle='#ff2266';[Sp,E,Wp].forEach(p=>{c.beginPath();c.arc(p[0],p[1],1.4,0,TAU);c.fill();});c.restore();}}

/* ---------- подмена c2arm: та же цель кисти (H из c2mix), но рука от плеча ---------- */
{const A0=c2arm;
c2arm=function(c,S,F,ty,k,H,cl,R){if(!R16.on)return A0(c,S,F,ty,k,H,cl,R);
  const w=H?[H.x,H.y]:R.w,J=r16joints(k,ty,w,{z:H&&H.z});
  r16arm(c,S,F,k,J,cl,{s:H&&H.s||1,ang:H&&H.ang!==undefined&&H.y<ty?H.ang:undefined,curl:H&&H.curl!==undefined?H.curl:R.curl,fl:H&&H.fl||1,L:R.L,Wd:R.Wd});};}

/* ---------- Вадим: рука со стаканом от плеча; вторая рука лежит на столе ---------- */
{const G0=c2vadimGlass;
c2vadimGlass=function(c,S,P,VA){if(!R16.on)return G0(c,S,P,VA);
  const F=P.F,ty=P.ty,L=P.lift||0,lx=3.5*L,ly=-15*L,gs=1+.28*L,vs=VA[3];
  const cl={c:'#1c2232',s:'#10141e',cuff:'#7d95b4'};
  c.save();c.translate(VA[0],VA[1]);c.scale(vs,vs);const SS={...S,s:vs};
  // правая на экране — спокойно на столе
  r16arm(c,SS,F,1,r16joints(1,ty,[9.6,ty+9.2]),cl,{curl:.35});
  const J=r16joints(-1,ty,[-8.6+lx,ty+8.4+ly],{z:16+(1-L)*6});r16arm(c,SS,F,-1,J,cl,{noHand:true});c.restore();
  // стакан и кулак — как было, кисть на конце руки
  const gx=VA[0]+(-1.8+lx)*vs,gyb=VA[1]+(ty+12.4+ly)*vs,q=vs*gs,r=3.8*q,h=8.6*q,top=gyb-h,g=[gx,gyb];
  c.save();c.globalAlpha=1-L;c.shadowColor='rgba(4,10,18,.55)';c.shadowBlur=12;c.shadowOffsetY=8;c.fillStyle='rgba(30,40,50,.4)';c.beginPath();c.ellipse(gx,VA[1]+(ty+12.4)*vs,r,r*.3,0,0,TAU);c.fill();c.restore();
  const tl=-.12*L,lv=top+h*.48;c.save();c.translate(g[0],g[1]);c.rotate(tl*.5);c.translate(-g[0],-g[1]);
  c.fillStyle='#7a4a1c';c.beginPath();c.moveTo(g[0]-r*.94,lv);c.lineTo(g[0]-r*.94,g[1]);c.ellipse(g[0],g[1],r*.94,r*.28,0,Math.PI,0,true);c.lineTo(g[0]+r*.94,lv);c.closePath();c.fill();
  c.fillStyle='#b07a34';c.beginPath();c.ellipse(g[0],lv,r*.94,r*.28,-tl,0,TAU);c.fill();
  c.fillStyle='rgba(225,240,255,.75)';[[-.4,-.5],[.35,-.2]].forEach(([uu,vv])=>{c.beginPath();c.moveTo(g[0]+uu*r-r*.3,lv+vv*r*.3);c.lineTo(g[0]+uu*r,lv+vv*r*.3-r*.32);c.lineTo(g[0]+uu*r+r*.32,lv+vv*r*.3);c.lineTo(g[0]+uu*r,lv+vv*r*.3+r*.22);c.closePath();c.fill();});
  c.strokeStyle='rgba(210,230,245,.8)';c.lineWidth=1.6;c.beginPath();c.moveTo(g[0]-r,top);c.lineTo(g[0]-r,g[1]);c.ellipse(g[0],g[1],r,r*.3,0,Math.PI,0,true);c.lineTo(g[0]+r,top);c.stroke();c.beginPath();c.ellipse(g[0],top,r,r*.3,0,0,TAU);c.stroke();
  c.fillStyle='rgba(235,245,255,.35)';c.fillRect(g[0]-r*.7,top+h*.1,r*.18,h*.8);c.restore();
  c.save();c.translate(VA[0],VA[1]);c.scale(vs,vs);c.translate(-5.4+lx,ty+8.2+ly);c.scale(gs,gs);gFist(c,{...S,s:vs*gs},0,0,7.6*R16.hand,F.sk,F.ss);c.restore();
  // точка нырка «в виски» (ch14 берёт её отсюда)
  if(typeof G14!=='undefined'){const M=c.getTransform(),qq=M.transformPoint(new DOMPoint(gx,lv));G14.glass=[qq.x,qq.y,r*Math.hypot(M.a,M.b)];}};}
