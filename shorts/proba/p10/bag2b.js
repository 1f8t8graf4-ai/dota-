"use strict";
/* «Сумка» v2 — спортивная сумка с деньгами (12.12), рисуется с нуля.
   Мягкий короб со скруглённым сечением, выпуклые торцы с кантом, молния по верху, карман сбоку, две ручки и стропы вокруг тела.
   Свет — плавный, по нормалям вершин: тёмный нейлон почти не рассеивает свет, его видно по блеску и контровому краю.
   duffel3(c, C, o) — C: камера CAM; o.pos — центр сумки [x,y,z] в метрах; o.yaw / o.tilt / o.roll — повороты (градусы):
     yaw — вокруг вертикали, tilt — длинная ось вверх/вниз, roll — крен вокруг длинной оси;
   o.L — свет [{d:[x,y,z] — направление НА источник, col:[r,g,b], I}], o.amb — свет окружения [r,g,b];
   o.open — молния раскрыта 0…1 (видны пачки с банковской лентой); o.grip — точка кулака в мире: ручки собраны в неё,
   иначе ручки лежат: o.flop — куда свешиваются (+1 / −1); o.wet — капли на ткани 0…1; o.sc — общий масштаб.
   Возвращает {cen, hull, grip} — экранные точки. */
const BG={L:.6,H:.3,D:.3,N:3.3,K:33,M:96};
const BGM={nylon:{kd:[.06,.062,.07],ks:.2,sp:9,rim:.55},web:{kd:[.03,.031,.035],ks:.07,sp:5,rim:.35},pipe:{kd:[.13,.13,.14],ks:.3,sp:16,rim:.5},
  bill:{kd:[.19,.27,.21],ks:.02,sp:4,rim:.1},billS:{kd:[.11,.16,.12],ks:.02,sp:4,rim:.1},band:{kd:[.5,.37,.14],ks:.04,sp:6,rim:.1}};
const bgS=x=>{const u=Math.abs(2*x/BG.L);return 1-.05*u*u-.15*Math.pow(Math.max(0,(u-.8)/.2),2.2);};
function bgPt(x,a,s){const ca=Math.cos(a),sa=Math.sin(a);   // a=0 — передний бок (+z), a=π/2 — верх
  return [x,BG.H/2*Math.sign(sa)*Math.pow(Math.abs(sa),2/BG.N)*s,BG.D/2*Math.sign(ca)*Math.pow(Math.abs(ca),2/BG.N)*s];}
function bgTopY(x,z){const s=bgS(x),zz=Math.min(.999,Math.abs(z)/(BG.D/2*s));return BG.H/2*s*Math.pow(1-Math.pow(zz,BG.N),1/BG.N);}
function bgFrontZ(x,y){const s=bgS(x),yy=Math.min(.999,Math.abs(y)/(BG.H/2*s));return BG.D/2*s*Math.pow(1-Math.pow(yy,BG.N),1/BG.N);}
function bgRot(p,o){let [x,y,z]=p;const r=(o.roll||0)*DG,t=(o.tilt||0)*DG,w=(o.yaw||0)*DG;
  let y1=y*Math.cos(r)-z*Math.sin(r),z1=y*Math.sin(r)+z*Math.cos(r);y=y1;z=z1;
  let x1=x*Math.cos(t)-y*Math.sin(t);y1=x*Math.sin(t)+y*Math.cos(t);x=x1;y=y1;
  x1=x*Math.cos(w)+z*Math.sin(w);z1=-x*Math.sin(w)+z*Math.cos(w);return [x1,y,z1];}
function bgInv(p,o){// мир → локальные (для точки кулака)
  let x=p[0]-o.pos[0],y=p[1]-o.pos[1],z=p[2]-o.pos[2];const sc=o.sc||1;x/=sc;y/=sc;z/=sc;const r=(o.roll||0)*DG,t=(o.tilt||0)*DG,w=(o.yaw||0)*DG;
  let x1=x*Math.cos(-w)+z*Math.sin(-w),z1=-x*Math.sin(-w)+z*Math.cos(-w);x=x1;z=z1;
  x1=x*Math.cos(-t)-y*Math.sin(-t);let y1=x*Math.sin(-t)+y*Math.cos(-t);x=x1;y=y1;
  y1=y*Math.cos(-r)-z*Math.sin(-r);z1=y*Math.sin(-r)+z*Math.cos(-r);return [x,y1,z1];}
function bgW(p,o){const sc=o.sc||1,q=bgRot([p[0]*sc,p[1]*sc,p[2]*sc],o);return [o.pos[0]+q[0],o.pos[1]+q[1],o.pos[2]+q[2]];}
const v3=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot3=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],crs3=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const nrm3=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return [a[0]/l,a[1]/l,a[2]/l];};
function bgLit(n,wp,C,o,m){// цвет точки поверхности: m — материал BGM
  const v=nrm3(v3(C.E,wp)),amb=o.amb||[.5,.55,.7],nv=Math.max(0,dot3(n,v));let r=m.kd[0]*amb[0],g=m.kd[1]*amb[1],b=m.kd[2]*amb[2];
  const fr=Math.pow(1-nv,2.5)*m.ks*.35;r+=amb[0]*fr*.35;g+=amb[1]*fr*.35;b+=amb[2]*fr*.35;
  for(const L of o.L||[]){const d=nrm3(L.d),nd=dot3(n,d),I=L.I||1;if(nd<=0)continue;r+=m.kd[0]*L.col[0]*I*nd*1.5;g+=m.kd[1]*L.col[1]*I*nd*1.5;b+=m.kd[2]*L.col[2]*I*nd*1.5;
    const h=nrm3([d[0]+v[0],d[1]+v[1],d[2]+v[2]]),s=Math.pow(Math.max(0,dot3(n,h)),m.sp)*m.ks*I;r+=L.col[0]*s;g+=L.col[1]*s;b+=L.col[2]*s;
    const rim=Math.pow(1-nv,3)*nd*I*m.rim*.5;r+=L.col[0]*rim;g+=L.col[1]*rim;b+=L.col[2]*rim;}
  return [r,g,b];}
let BGTEX=null;function bgTex(){if(BGTEX)return BGTEX;const cv=mk(128,128),x=cv.getContext('2d'),id=x.createImageData(128,128);for(let i=0;i<128*128;i++){const u=i%128,v=Math.floor(i/128),w=((u+v)%4<2?12:-12)+((u-v+512)%4<2?7:-7)+(hsh(i*.37)-.5)*16;
  id.data[i*4]=id.data[i*4+1]=id.data[i*4+2]=128+w;id.data[i*4+3]=255;}x.putImageData(id,0,0);BGTEX=cv;return cv;}
function polyP(c,S){c.beginPath();c.moveTo(S[0][0],S[0][1]);for(let i=1;i<S.length;i++)c.lineTo(S[i][0],S[i][1]);c.closePath();}
function quad(c,S,col,a){polyP(c,S);const st=css(col,a);c.fillStyle=st;c.fill();c.strokeStyle=st;c.lineWidth=1.2;c.stroke();}
function quadG(c,S,mA,mB,cA,cB){polyP(c,S);let st;if(Math.hypot(mB[0]-mA[0],mB[1]-mA[1])<.6)st=css(mix(cA,cB,.5));else{st=c.createLinearGradient(mA[0],mA[1],mB[0],mB[1]);st.addColorStop(0,css(cA));st.addColorStop(1,css(cB));}
  c.fillStyle=st;c.fill();c.strokeStyle=st;c.lineWidth=1.1;c.stroke();}
function strokeP(c,S,w,col){c.strokeStyle=col;c.lineWidth=w;c.beginPath();S.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();}
function chull(P){const p=P.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]),cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];
  for(const q of p){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q);}for(let i=p.length-1;i>=0;i--){const q=p[i];while(up.length>=2&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q);}
  up.pop();lo.pop();return lo.concat(up);}
function duffel3(c,C,o){const K=BG.K,M=BG.M,sc0=o.sc||1,xs=[];for(let i=0;i<K;i++){const u=i/(K-1);xs.push(BG.L/2*Math.sin(Math.PI*(u-.5)));}
  const prj=p=>{const q=tc(C,p);return q[2]>NEAR?sc(C,q):null;};
  const G=xs.map(x=>{const s=bgS(x),row=[];for(let j=0;j<M;j++)row.push(bgW(bgPt(x,j/M*TAU,s),o));return row;});
  const SG=G.map(r=>r.map(prj));if(SG.some(r=>r.some(p=>!p)))return null;
  const cen=bgW([0,0,0],o),out={cen:prj(cen)},dc=tc(C,cen)[2],k0=C.f/dc*sc0;
  // нормали граней и вершин (плавный свет)
  const FN=[];for(let i=0;i<K-1;i++){const row=[];for(let j=0;j<M;j++){const j2=(j+1)%M;row.push(nrm3(crs3(v3(G[i+1][j],G[i][j]),v3(G[i][j2],G[i][j]))));}FN.push(row);}
  const VN=G.map((r,i)=>r.map((_,j)=>{const jm=(j-1+M)%M;let s=[0,0,0];for(const ii of [i-1,i])if(ii>=0&&ii<K-1)for(const jj of [jm,j]){const f=FN[ii][jj];s=[s[0]+f[0],s[1]+f[1],s[2]+f[2]];}return nrm3(s);}));
  const VC=G.map((r,i)=>r.map((p,j)=>bgLit(VN[i][j],p,C,o,BGM.nylon)));
  // ручки
  const yT=bgTopY(0,0),hd=[],sep=(o.open||0)>.3;for(const sd of [-1,1]){const A=[-.115,bgTopY(-.115,sd*.062),sd*.062],B=[.115,bgTopY(.115,sd*.062),sd*.062];let ap;
    if(o.grip)ap=bgInv(o.grip,o);else{const f=o.flop||1;ap=(sep||sd===f)?[0,yT-.05,sd*(.062+.15)]:[0,yT+.05,sd*.062+f*.075];}
    const Q=[ap[0]*2-(A[0]+B[0])/2,ap[1]*2-(A[1]+B[1])/2,ap[2]*2-(A[2]+B[2])/2],pts=[];
    for(let k=0;k<=20;k++){const t=k/20,u=1-t;pts.push(bgW([u*u*A[0]+2*u*t*Q[0]+t*t*B[0],u*u*A[1]+2*u*t*Q[1]+t*t*B[1],u*u*A[2]+2*u*t*Q[2]+t*t*B[2]],o));}
    hd.push({pts,d:tc(C,pts[10])[2],sd,up:nrm3(v3(pts[10],cen))});}
  const drawHandle=h=>{const S=h.pts.map(prj);if(S.some(p=>!p))return;const w=Math.max(2,.028*C.f/tc(C,h.pts[10])[2]*sc0),nU=nrm3([h.up[0],h.up[1]+.6,h.up[2]]);
    const cB=mul(bgLit(nU,h.pts[10],C,o,BGM.web),.8),cD=mul(cB,.55),cP=mul(bgLit(nU,h.pts[10],C,o,BGM.nylon),.85);c.save();c.lineCap='round';c.lineJoin='round';
    strokeP(c,S,w,css(cD));strokeP(c,S.map(p=>[p[0],p[1]-w*.1]),w*.62,css(cB));strokeP(c,S.map(p=>[p[0],p[1]-w*.24]),w*.18,css(mix(cB,[1,1,1],.05),.7));
    const W2=S.slice(6,15);strokeP(c,W2,w*1.38,css(mul(cP,.6)));strokeP(c,W2.map(p=>[p[0],p[1]-w*.12]),w*1.0,css(cP));strokeP(c,W2.map(p=>[p[0],p[1]-w*.34]),w*.26,css(mix(cP,[1,1,1],.07),.65));
    c.restore();out.grip=S[10];};
  const behind=h=>!o.grip&&h.d>dc+.03*sc0;
  for(const h of hd)if(behind(h))drawHandle(h);
  // тело
  for(let i=0;i<K-1;i++)for(let j=0;j<M;j++){const j2=(j+1)%M,cw=[(G[i][j][0]+G[i+1][j2][0])/2,(G[i][j][1]+G[i+1][j2][1])/2,(G[i][j][2]+G[i+1][j2][2])/2];
    if(dot3(FN[i][j],v3(C.E,cw))<=0)continue;const S=[SG[i][j],SG[i+1][j],SG[i+1][j2],SG[i][j2]];
    quadG(c,S,[(S[0][0]+S[1][0])/2,(S[0][1]+S[1][1])/2],[(S[2][0]+S[3][0])/2,(S[2][1]+S[3][1])/2],mix(VC[i][j],VC[i+1][j],.5),mix(VC[i][j2],VC[i+1][j2],.5));}
  const all=[];for(const r of SG)for(const p of r)all.push(p);const hl=chull(all);out.hull=hl;
  // фактура ткани
  c.save();polyP(c,hl);c.clip();c.globalCompositeOperation='overlay';c.globalAlpha=.14;const ps=Math.max(.3,k0/1100);c.translate(out.cen[0],out.cen[1]);c.scale(ps,ps);c.rotate(.6);c.fillStyle=c.createPattern(bgTex(),'repeat');c.fillRect(-5000,-5000,10000,10000);c.restore();
  // стропы вокруг тела
  for(const xa of [-.115,.115]){const w=.0145,rA=[],rB=[],nA=[];for(let j=0;j<=M;j++){const a=j/M*TAU;rA.push(bgW(bgPt(xa-w,a,bgS(xa-w)*1.011),o));rB.push(bgW(bgPt(xa+w,a,bgS(xa+w)*1.011),o));}
    for(let j=0;j<M;j++){const w4=[rA[j],rB[j],rB[j+1],rA[j+1]],cw=[(w4[0][0]+w4[2][0])/2,(w4[0][1]+w4[2][1])/2,(w4[0][2]+w4[2][2])/2],n=nrm3(crs3(v3(w4[1],w4[0]),v3(w4[3],w4[0])));
      if(dot3(n,v3(C.E,cw))<=0)continue;const S=w4.map(prj);if(S.some(p=>!p))continue;quad(c,S,bgLit(n,cw,C,o,BGM.web));}
    if(k0>500){c.save();c.setLineDash([k0*.004,k0*.003]);for(const e of [-.011,.011]){const L2=[];let ok=true;for(let j=0;j<=M;j++){const a=j/M*TAU,p=bgW(bgPt(xa+e,a,bgS(xa+e)*1.014),o),n=bgRot([0,Math.sin(a),Math.cos(a)],o);
      if(dot3(n,v3(C.E,p))<=0){if(L2.length>1){strokeP(c,L2,Math.max(.7,k0*.0016),'rgba(150,155,165,.17)');}L2.length=0;continue;}const s=prj(p);if(s)L2.push(s);}if(L2.length>1)strokeP(c,L2,Math.max(.7,k0*.0016),'rgba(150,155,165,.17)');}c.setLineDash([]);c.restore();}}
  // карман на переднем боку (+z)
  const pocket=[];for(let k=0;k<=32;k++){const t=k/32;let x,y;if(t<.25){x=lerp(-.165,.165,t*4);y=.068;}else if(t<.5){x=.165;y=lerp(.068,-.085,(t-.25)*4);}else if(t<.75){x=lerp(.165,-.165,(t-.5)*4);y=-.085;}else{x=-.165;y=lerp(-.085,.068,(t-.75)*4);}
    pocket.push(bgW([x,y,bgFrontZ(x,y)*1.004],o));}
  const pn=nrm3(bgRot([0,0,1],o));if(dot3(pn,v3(C.E,pocket[0]))>0){const S=pocket.map(prj);if(!S.some(p=>!p)){c.save();
    polyP(c,S);c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=Math.max(1,k0*.005);c.stroke();c.translate(0,Math.max(1,k0*.003));polyP(c,S);c.strokeStyle=css(bgLit(pn,pocket[0],C,o,BGM.pipe),.45);c.lineWidth=Math.max(.7,k0*.0022);c.stroke();c.restore();
    const ZP=[];for(let k=0;k<=8;k++){const x=lerp(-.145,.145,k/8);ZP.push(prj(bgW([x,.048,bgFrontZ(x,.048)*1.006],o)));}if(!ZP.some(p=>!p)){c.save();c.lineCap='round';strokeP(c,ZP,Math.max(1.5,k0*.011),'rgba(4,5,7,.9)');
      c.setLineDash([k0*.0035,k0*.0035]);strokeP(c,ZP,Math.max(.7,k0*.0035),css(bgLit(pn,pocket[0],C,o,BGM.pipe),.55));c.setLineDash([]);
      const z0=prj(bgW([.118,.046,bgFrontZ(.118,.046)*1.02],o)),z1=prj(bgW([.124,.005,bgFrontZ(.124,.005)*1.03],o));if(z0&&z1){strokeP(c,[z0,z1],Math.max(2,k0*.012),'#2a2c31');strokeP(c,[z0,[lerp(z0[0],z1[0],.75),lerp(z0[1],z1[1],.75)]],Math.max(1,k0*.004),'rgba(230,234,242,.8)');}c.restore();}}}
  // торцы: купол из колец, с кантом
  for(const e of [0,K-1]){const sx=e?1:-1,x=xs[e],ec=bgW([x,0,0],o),ax=nrm3(v3(bgW([x+sx,0,0],o),ec)),dome=.045*sc0;if(dot3(ax,v3(C.E,bgW([x+sx*.04,0,0],o)))<=0)continue;
    const Qn=14,RG=[];for(let q=0;q<=Qn;q++){const rho=1-q/Qn,row=[];for(let j=0;j<M;j++){const g=G[e][j];row.push([ec[0]+(g[0]-ec[0])*rho+ax[0]*dome*(1-rho*rho),ec[1]+(g[1]-ec[1])*rho+ax[1]*dome*(1-rho*rho),ec[2]+(g[2]-ec[2])*rho+ax[2]*dome*(1-rho*rho)]);}RG.push(row);}
    const RS=RG.map(r=>r.map(prj));if(RS.some(r=>r.some(p=>!p)))continue;
    const RN=RG.map((r,q)=>r.map((p,j)=>{const qa=Math.max(0,q-1),qb=Math.min(Qn,q+1),ja=(j-1+M)%M,jb=(j+1)%M;let n=nrm3(crs3(v3(RG[qb][j],RG[qa][j]),v3(r[jb],r[ja])));if(dot3(n,ax)<0)n=n.map(v=>-v);
      if(q===0){const rn=VN[e][j];n=nrm3([n[0]+rn[0]*.8,n[1]+rn[1]*.8,n[2]+rn[2]*.8]);}if(q===Qn)n=ax;return n;}));
    const RC=RG.map((r,q)=>r.map((p,j)=>bgLit(RN[q][j],p,C,o,BGM.nylon)));
    for(let q=0;q<Qn;q++)for(let j=0;j<M;j++){const j2=(j+1)%M,S=[RS[q][j],RS[q+1][j],RS[q+1][j2],RS[q][j2]];
      quadG(c,S,[(S[0][0]+S[3][0])/2,(S[0][1]+S[3][1])/2],[(S[1][0]+S[2][0])/2,(S[1][1]+S[2][1])/2],mix(RC[q][j],RC[q][j2],.5),mix(RC[q+1][j],RC[q+1][j2],.5));}
    c.save();c.lineJoin='round';polyP(c,SG[e]);c.strokeStyle='rgba(0,0,0,.55)';c.lineWidth=Math.max(1.6,k0*.014);c.stroke();polyP(c,SG[e]);c.strokeStyle=css(bgLit(ax,ec,C,o,BGM.pipe),.85);c.lineWidth=Math.max(1,k0*.007);c.stroke();c.restore();}
  // молния по верху; раскрытая — с пачками
  const op=clamp(o.open||0),x0=-.205,x1=.165,wz=x=>op*.075*Math.pow(Math.sin(Math.PI*clamp((x-x0)/(x1-x0))),.8);
  if(op>.02){const eA=[],eB=[];for(let k=0;k<=28;k++){const x=lerp(x0,x1,k/28),w=wz(x);eA.push(bgW([x,bgTopY(x,w)+.004,w],o));eB.push(bgW([x,bgTopY(x,-w)+.004,-w],o));}
    const SA=eA.map(prj),SB=eB.map(prj);if(!SA.some(p=>!p)&&!SB.some(p=>!p)){const poly=SA.concat(SB.slice().reverse()),nT=nrm3(bgRot([0,1,0],o));c.save();polyP(c,poly);c.fillStyle='#040406';c.fill();c.clip();
      const br=[];for(let r=0;r<2;r++)for(let q=0;q<3;q++){const bx=-.165+q*.118+(r?.045:0)+(hsh(q*3+r)-.5)*.012,bz=(r?-1:1)*.035,by=bgTopY(bx,0)-.03-r*.005-hsh(q+r*7)*.006,ba=(hsh(q*5+r*2)-.5)*.12;br.push({bx,bz,by,ba});}
      br.sort((a,b)=>tc(C,bgW([b.bx,b.by,b.bz],o))[2]-tc(C,bgW([a.bx,a.by,a.bz],o))[2]);
      for(const b of br){const cr=(dx,dz,dy)=>{const ca=Math.cos(b.ba),sa=Math.sin(b.ba);return prj(bgW([b.bx+dx*ca-dz*sa,b.by+(dy||0),b.bz+dx*sa+dz*ca],o));},hw=.078,hz=.033,wp=bgW([b.bx,b.by,b.bz],o);
        const top=[cr(-hw,-hz),cr(hw,-hz),cr(hw,hz),cr(-hw,hz)];if(top.some(p=>!p))continue;quad(c,[cr(-hw,hz),cr(hw,hz),cr(hw,hz,-.02),cr(-hw,hz,-.02)],bgLit(pn,wp,C,o,BGM.billS));
        quad(c,top,bgLit(nT,wp,C,o,BGM.bill));c.save();polyP(c,top);c.clip();const ink=css(mul(bgLit(nT,wp,C,o,BGM.bill),.55),.55);c.strokeStyle=ink;c.lineWidth=Math.max(.8,k0*.0025);
        polyP(c,[cr(-hw*.88,-hz*.74),cr(hw*.88,-hz*.74),cr(hw*.88,hz*.74),cr(-hw*.88,hz*.74)]);c.stroke();const oc=cr(hw*.48,0);c.fillStyle=ink;c.beginPath();c.ellipse(oc[0],oc[1],Math.max(1.5,k0*.017),Math.max(1.5,k0*.012),0,0,TAU);c.fill();
        for(const s of [-1,1])for(const t of [-1,1]){const q=cr(s*hw*.74,t*hz*.5);c.fillRect(q[0]-k0*.004,q[1]-k0*.0025,k0*.008,k0*.005);}c.restore();
        const band=[cr(-.009,-hz-.0015,.002),cr(.009,-hz-.0015,.002),cr(.009,hz+.0015,.002),cr(-.009,hz+.0015,.002)];quad(c,band,bgLit(nT,wp,C,o,BGM.band));}
      // пара купюр торчит из раскрытия
      for(const [bx,ang] of [[-.07,.55],[.06,-.4]]){const base=bgW([bx,bgTopY(bx,0)-.01,0],o),pts=[[-.07,0],[.07,0],[.07,.05],[-.07,.05]].map(([dx,h])=>prj(bgW([bx+dx*Math.cos(ang),bgTopY(bx,0)-.01+h,dx*Math.sin(ang)+h*.4*Math.sign(ang)],o)));
        if(pts.some(p=>!p))continue;quad(c,pts,bgLit(nrm3(bgRot([0,.6,.8*Math.sign(ang)],o)),base,C,o,BGM.bill));c.strokeStyle='rgba(40,60,40,.4)';c.lineWidth=Math.max(.7,k0*.002);polyP(c,pts);c.stroke();}
      c.lineWidth=Math.max(3,k0*.028);c.strokeStyle='rgba(0,0,0,.65)';strokeP(c,SA,c.lineWidth,c.strokeStyle);strokeP(c,SB,c.lineWidth,c.strokeStyle);c.restore();
      for(const S of [SA,SB]){c.save();c.lineCap='round';strokeP(c,S,Math.max(2,k0*.013),'#07080a');c.setLineDash([k0*.0035,k0*.0035]);strokeP(c,S,Math.max(.8,k0*.0045),css(bgLit(nT,cen,C,o,BGM.pipe),.7));c.setLineDash([]);c.restore();}}}
  const segs=op>.02?[[-.245,x0],[x1,.245]]:[[-.245,.245]];for(const [a,b] of segs){const P2=[];for(let k=0;k<=12;k++){const x=lerp(a,b,k/12);P2.push(prj(bgW([x,bgTopY(x,0)+.004,0],o)));}if(P2.some(p=>!p))continue;
    c.save();c.lineCap='round';strokeP(c,P2,Math.max(2,k0*.019),'#050608');c.setLineDash([k0*.0035,k0*.004]);strokeP(c,P2,Math.max(.8,k0*.0055),css(bgLit(nrm3(bgRot([0,1,0],o)),cen,C,o,BGM.pipe),.6));c.setLineDash([]);c.restore();}
  const zx=op>.02?x1+.014:.205,zp=prj(bgW([zx,bgTopY(zx,0)+.01,0],o)),zq=prj(bgW([zx+.034,bgTopY(zx+.034,0)+.006,.014],o));
  if(zp&&zq){c.save();c.lineCap='round';strokeP(c,[zp,zq],Math.max(2,k0*.016),'#24262b');strokeP(c,[zp,[lerp(zp[0],zq[0],.7),lerp(zp[1],zq[1],.7)]],Math.max(1,k0*.006),'rgba(228,232,240,.85)');c.restore();}
  // капли воды — только блики
  if(o.wet){c.save();for(let i=0;i<34*o.wet;i++){const x=(hsh(i*3.1)-.5)*BG.L*.85,z=(hsh(i*7.7)-.5)*BG.D*.85,p=prj(bgW([x,bgTopY(x,z)+.003,z],o));if(!p)continue;const r=Math.max(.8,k0*(.002+hsh(i*1.9)*.003));
    c.fillStyle='rgba(215,225,245,.22)';c.beginPath();c.ellipse(p[0],p[1],r,r*.75,0,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(p[0]-r*.3,p[1]-r*.3,r*.35,0,TAU);c.fill();}c.restore();}
  for(const h of hd)if(!behind(h))drawHandle(h);
  return out;}
/* мягкая тень сумки на поверхности y=yS */
function duffelShadow(c,C,o,yS,a){const pts=[];for(let k=0;k<32;k++){const t=k/32*TAU,x=Math.cos(t)*BG.L*.55,z=Math.sin(t)*BG.D*.6,w=bgW([x,0,z],o);pts.push([w[0],yS,w[2]]);}
  const S=pts.map(p=>{const q=tc(C,p);return q[2]>NEAR?sc(C,q):null;});if(S.some(p=>!p))return;const k=C.f/tc(C,o.pos)[2];c.save();c.filter=`blur(${Math.max(2,k*.035)}px)`;c.fillStyle=`rgba(0,0,0,${a||.55})`;
  polyP(c,S);c.fill();c.restore();}
