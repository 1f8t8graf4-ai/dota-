"use strict";
/* «Сумка» v2 — салон машины (12.12), рисуется с нуля.
   Мягкие объёмы: soft3 — скруглённый короб (суперэллипсоид) со светом по нормалям вершин, как у сумки;
   torus3 — тор (руль). Швы и строчки — линиями по поверхности (soft3Line).
   Сцены салона — в объекте SC2: seat (сумка на заднем сиденье), call (телефон в руке), wind (подъезд в окне), mirror (зеркало).
   Все точки — в осях машины (x вправо, y вверх, z вперёд), в мир — через inC(p, car). */
const C2M={leather:{kd:[.066,.064,.064],ks:.14,sp:12,rim:.45},leatherD:{kd:[.046,.045,.046],ks:.1,sp:9,rim:.35},fabric:{kd:[.2,.19,.18],ks:.02,sp:4,rim:.25},
  fabricD:{kd:[.11,.105,.1],ks:.02,sp:4,rim:.2},plastic:{kd:[.045,.045,.05],ks:.07,sp:9,rim:.3},soft:{kd:[.06,.058,.06],ks:.05,sp:6,rim:.3},
  chrome:{kd:[.12,.12,.13],ks:.9,sp:40,rim:.6},glossB:{kd:[.02,.02,.025],ks:.5,sp:30,rim:.4},wood:{kd:[.16,.08,.04],ks:.25,sp:18,rim:.3}};
function c2Ax(yaw,pitch){// оси коробки: U — ширина, V — высота, N — лицо (повёрнуты на yaw вокруг вертикали и pitch вокруг U)
  const y=yaw*DG,p=pitch*DG,U=[Math.cos(y),0,-Math.sin(y)],F=[Math.sin(y),0,Math.cos(y)],V=[F[0]*Math.sin(p)*-1+0,Math.cos(p),F[2]*-Math.sin(p)];
  const N=[F[0]*Math.cos(p),Math.sin(p),F[2]*Math.cos(p)];return {U,V,N};}
function c2AxV(V,Nh){V=nrm3(V);let N=v3(Nh,V.map(v=>v*dot3(Nh,V)));N=nrm3(N);const U=crs3(V,N);return {U,V,N};}
/* скруглённый короб: b = {c:[x,y,z] — центр (оси машины), a, h, d — полуразмеры по U, V, N; ax — оси c2Ax; p — скругление (2 — шар, 6 — почти коробка); m — материал} */
function soft3(c,C,car,b,o){const p=b.p||5,e=2/p,NU=b.nu||40,NV=b.nv||22,A=b.ax||c2Ax(0,0),f=v=>Math.sign(v)*Math.pow(Math.abs(v),e);
  const W3=l=>inC([b.c[0]+A.U[0]*l[0]+A.V[0]*l[1]+A.N[0]*l[2],b.c[1]+A.U[1]*l[0]+A.V[1]*l[1]+A.N[1]*l[2],b.c[2]+A.U[2]*l[0]+A.V[2]*l[1]+A.N[2]*l[2]],car);
  const Nw=n=>{const a=(car.yaw||0)*DG,ca=Math.cos(a),sa=Math.sin(a),w=[A.U[0]*n[0]+A.V[0]*n[1]+A.N[0]*n[2],A.U[1]*n[0]+A.V[1]*n[1]+A.N[1]*n[2],A.U[2]*n[0]+A.V[2]*n[1]+A.N[2]*n[2]];return nrm3([w[0]*ca+w[2]*sa,w[1],-w[0]*sa+w[2]*ca]);};
  const G=[],NN=[],S=[];for(let i=0;i<=NV;i++){const ph=-Math.PI/2+Math.PI*i/NV,cp=Math.cos(ph),sp=Math.sin(ph),row=[],nr=[],sr=[];
    for(let j=0;j<NU;j++){const th=-Math.PI+TAU*j/NU,ct=Math.cos(th),st=Math.sin(th);const l=[b.a*f(cp)*f(st),b.h*f(sp),b.d*f(cp)*f(ct)];
      const g=(v,s)=>Math.sign(v)*Math.pow(Math.abs(v/s),p-1)/s;const w=W3(l);row.push(w);nr.push(Nw(nrm3([g(l[0],b.a),g(l[1],b.h),g(l[2],b.d)])));const q=tc(C,w);sr.push(q[2]>NEAR?sc(C,q):null);}
    G.push(row);NN.push(nr);S.push(sr);}
  const lo=o||{},m=b.m||C2M.leather,col=G.map((r,i)=>r.map((w,j)=>bgLit(NN[i][j],w,C,lo,m)));
  for(let i=0;i<NV;i++)for(let j=0;j<NU;j++){const j2=(j+1)%NU,Q4=[S[i][j],S[i+1][j],S[i+1][j2],S[i][j2]];if(Q4.some(q=>!q))continue;
    const n=nrm3(crs3(v3(G[i+1][j],G[i][j]),v3(G[i][j2],G[i][j]))),cw=G[i][j];let fn=n;if(dot3(fn,NN[i][j])<0)fn=fn.map(v=>-v);if(dot3(fn,v3(C.E,cw))<=0)continue;
    const cA=mix(col[i][j],col[i][j2],.5),cB=mix(col[i+1][j],col[i+1][j2],.5),cL=mix(col[i][j],col[i+1][j],.5),cR=mix(col[i][j2],col[i+1][j2],.5);
    const dv=Math.abs(cA[0]-cB[0])+Math.abs(cA[1]-cB[1])+Math.abs(cA[2]-cB[2]),dh=Math.abs(cL[0]-cR[0])+Math.abs(cL[1]-cR[1])+Math.abs(cL[2]-cR[2]);
    if(dv>=dh)quadG(c,Q4,[(Q4[0][0]+Q4[3][0])/2,(Q4[0][1]+Q4[3][1])/2],[(Q4[1][0]+Q4[2][0])/2,(Q4[1][1]+Q4[2][1])/2],cA,cB);
    else quadG(c,Q4,[(Q4[0][0]+Q4[1][0])/2,(Q4[0][1]+Q4[1][1])/2],[(Q4[2][0]+Q4[3][0])/2,(Q4[2][1]+Q4[3][1])/2],cL,cR);}
  return {W3,Nw,b};}
/* линия по лицу короба (+N): точки [u, v] в долях полуразмеров (−1…1) */
function soft3Pts(B,uv,lift){const b=B.b,p=b.p||5;return uv.map(([u,v])=>{const t=Math.max(0,1-Math.pow(Math.abs(u),p)-Math.pow(Math.abs(v),p)),z=b.d*Math.pow(t,1/p)+(lift||.002);return B.W3([u*b.a,v*b.h,z]);});}
function soft3Seam(c,C,B,uv,o){const P3=soft3Pts(B,uv,.003),S=P3.map(w=>{const q=tc(C,w);return q[2]>NEAR?sc(C,q):null;});if(S.some(s=>!s))return;const k=C.f/tc(C,P3[Math.floor(P3.length/2)])[2];
  c.save();c.lineCap='round';strokeP(c,S,Math.max(1.2,k*.01),`rgba(0,0,0,${o&&o.a||.55})`);strokeP(c,S.map(s=>[s[0]+Math.max(.6,k*.004),s[1]+Math.max(.6,k*.004)]),Math.max(.7,k*.003),`rgba(255,235,215,${o&&o.hl||.08})`);
  if(!o||o.stitch!==false){c.setLineDash([k*.006,k*.005]);for(const sd of [-1,1])strokeP(c,S.map(s=>[s[0]+sd*k*.008,s[1]]),Math.max(.6,k*.0022),'rgba(180,170,160,.2)');c.setLineDash([]);}c.restore();}
/* тор: руль. cen — центр, ax — оси (N — ось руля), R — радиус обода, r — толщина */
function torus3(c,C,car,cen,ax,R,r,m,o,arc){const NU=64,NV=14,W3=l=>inC([cen[0]+ax.U[0]*l[0]+ax.V[0]*l[1]+ax.N[0]*l[2],cen[1]+ax.U[1]*l[0]+ax.V[1]*l[1]+ax.N[1]*l[2],cen[2]+ax.U[2]*l[0]+ax.V[2]*l[1]+ax.N[2]*l[2]],car);
  const a0=arc?arc[0]:0,a1=arc?arc[1]:TAU,G=[],NN=[],S=[];for(let i=0;i<=NU;i++){const u=a0+(a1-a0)*i/NU,row=[],nr=[],sr=[];for(let j=0;j<=NV;j++){const v=TAU*j/NV,cx=Math.cos(u),sy=Math.sin(u);
    const l=[(R+r*Math.cos(v))*cx,(R+r*Math.cos(v))*sy,r*Math.sin(v)],nl=[Math.cos(v)*cx,Math.cos(v)*sy,Math.sin(v)],w=W3(l),c0=W3([0,0,0]),wn=nrm3(v3(W3(nl.map(x=>x*.01)),c0));
    row.push(w);nr.push(wn);const q=tc(C,w);sr.push(q[2]>NEAR?sc(C,q):null);}G.push(row);NN.push(nr);S.push(sr);}
  const lo=o||{},col=G.map((r2,i)=>r2.map((w,j)=>bgLit(NN[i][j],w,C,lo,m)));const F=[];
  for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const Q4=[S[i][j],S[i+1][j],S[i+1][j+1],S[i][j+1]];if(Q4.some(q=>!q))continue;const cw=G[i][j],n=NN[i][j];if(dot3(n,v3(C.E,cw))<=0)continue;
    F.push({Q4,d:tc(C,cw)[2],cA:mix(col[i][j],col[i+1][j],.5),cB:mix(col[i][j+1],col[i+1][j+1],.5)});}
  F.sort((a,b)=>b.d-a.d);for(const q of F)quadG(c,q.Q4,[(q.Q4[0][0]+q.Q4[1][0])/2,(q.Q4[0][1]+q.Q4[1][1])/2],[(q.Q4[2][0]+q.Q4[3][0])/2,(q.Q4[2][1]+q.Q4[3][1])/2],q.cA,q.cB);}
function polyC(c,C,car,pts){const S=pts.map(p=>{const q=tc(C,inC(p,car));return q[2]>NEAR?sc(C,q):null;});return S.some(s=>!s)?null:S;}
function roundPoly(c,S,r){// многоугольник со скруглёнными углами (r — доля стороны)
  const n=S.length;c.beginPath();for(let i=0;i<n;i++){const a=S[(i-1+n)%n],b=S[i],d=S[(i+1)%n],p1=[b[0]+(a[0]-b[0])*r,b[1]+(a[1]-b[1])*r],p2=[b[0]+(d[0]-b[0])*r,b[1]+(d[1]-b[1])*r];
    if(i===0)c.moveTo(p1[0],p1[1]);else c.lineTo(p1[0],p1[1]);c.quadraticCurveTo(b[0],b[1],p2[0],p2[1]);}c.closePath();}
/* капли на стекле: внутри уже заданного клипа */
function glassDrops(c,t,n,seed,o){o=o||{};const sz=o.sz||1;for(let i=0;i<n;i++){const x=hsh(i*3.3+seed)*W,y0=hsh(i*5.1+seed)*H,r=(2.5+hsh(i*7.9+seed)*7)*sz,run=hsh(i*2.2+seed)>.82;
    const y=run?(y0+((t*(60+hsh(i)*90))%(H*.6))):y0;if(run){c.strokeStyle='rgba(200,215,240,.10)';c.lineWidth=r*.6;c.beginPath();c.moveTo(x,y-r*6);c.lineTo(x+hsh(i)*4,y);c.stroke();}
    c.fillStyle='rgba(10,14,24,.28)';c.beginPath();c.ellipse(x+r*.15,y+r*.2,r*.82,r,0,0,TAU);c.fill();c.fillStyle='rgba(190,205,235,.18)';c.beginPath();c.ellipse(x,y,r*.78,r*.95,0,0,TAU);c.fill();
    c.fillStyle='rgba(255,236,210,.55)';c.beginPath();c.ellipse(x-r*.28,y-r*.38,r*.2,r*.26,0,0,TAU);c.fill();c.fillStyle='rgba(255,200,140,.25)';c.beginPath();c.ellipse(x+r*.2,y+r*.45,r*.35,r*.18,0,0,TAU);c.fill();}}
/* ночной город за стеклом: размытые огни (боке) */
function bokehNight(c,t,o){o=o||{};const hz=o.hz||H*.55,g=lg(c,0,0,0,H,[[0,'#060a16'],[hz/H*.8,'#121a30'],[hz/H,'#2d2638'],[1,'#120f16']]);c.fillStyle=g;c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='lighter';const sp=o.speed||0,dir=o.dir||1;
  for(let i=0;i<(o.n||46);i++){const warm=hsh(i*4.4)<.6,col=warm?(hsh(i*6.1)<.5?[1,.62,.3]:[1,.8,.55]):(hsh(i*9.3)<.15?[1,.2,.15]:[.7,.8,1]);let x,y,r,al=1;
    if(o.recede){const ph=(hsh(i*1.7)+t*(.18+hsh(i*2.9)*.2))%1,ex=(hsh(i*3.1)-.5)*2.2,ey=(hsh(i*5.5)-.35)*.8,k=1/(.35+ph*2.4);x=W/2+ex*W*.5*k;y=hz+ey*H*.25*k;r=(10+hsh(i*8.8)*26)*k*(o.big||1);al=clamp(ph*4)*clamp((1-ph)*3);}
    else{x=hsh(i*3.1)*W;y=hz+(hsh(i*5.5)-.6)*H*.35;r=(18+hsh(i*8.8)*60)*(o.big||1);}
    const g2=c.createRadialGradient(x,y,0,x,y,r);g2.addColorStop(0,css(col,.32*al));g2.addColorStop(.62,css(col,.22*al));g2.addColorStop(.86,css(col,.12*al));g2.addColorStop(1,css(col,0));c.fillStyle=g2;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  c.restore();}
const SC2={};
/* ---------- 1 · сумка на заднем сиденье, машина едет ---------- */
function c2Seam(c,C,B,uv,w,o){const P3=soft3Pts(B,uv,.004),S=P3.map(p=>{const q=tc(C,p);return q[2]>NEAR?sc(C,q):null;});if(S.some(s=>!s))return;const k=C.f/tc(C,P3[Math.floor(P3.length/2)])[2];
  c.save();c.lineCap='round';strokeP(c,S,Math.max(1.5,k*(w||.012)),'rgba(0,0,0,.62)');strokeP(c,S.map(s=>[s[0]+Math.max(1,k*.005),s[1]-Math.max(.5,k*.002)]),Math.max(.8,k*.0035),`rgba(255,226,196,${o&&o.hl||.16})`);c.restore();}
SC2.seat=(c,lt,d,t)=>{const car={x:-1.8,z:40+lt*9,yaw:0},C=CAM(inC([0,1.25,.02],car),181,-31,740);
  // свет: фонарь проходит над машиной спереди назад, холодный город из окон, слабое тепло приборов
  const ph=(lt*.62+.15)%1,sw=Math.sin(ph*Math.PI),ldz=Math.cos(ph*Math.PI);const L=[{d:[.45,.8,ldz*.8],col:[1,.8,.6],I:.6+1.0*sw*sw},{d:[0,.35,-1],col:[.55,.66,.95],I:.6},{d:[-.3,.5,1],col:[1,.9,.78],I:.35}],amb=[.44,.47,.6];
  const lo={L,amb};c.fillStyle='#08090d';c.fillRect(0,0,W,H);
  const parts=[];const sb=(b,mm,tag)=>parts.push({b:Object.assign({m:mm},b),d:tc(C,inC(b.c,car))[2],tag});
  // крыша, стойки C, полка
  c.fillStyle=lg(c,0,0,0,H*.45,[[0,'#16161a'],[1,'#0c0c0f']]);c.fillRect(0,0,W,H*.5);
  sb({c:[0,1.46,-.45],a:.95,h:.05,d:1.15,p:7,ax:c2Ax(0,0),nu:36,nv:14},{kd:[.24,.23,.22],ks:.02,sp:4,rim:.2});
  for(const s of [-1,1]){sb({c:[s*.84,.62,-.7],a:.06,h:.36,d:.6,p:4,ax:c2Ax(0,0),nu:26,nv:18},C2M.soft);
    sb({c:[s*.77,.78,-.62],a:.05,h:.04,d:.3,p:4,ax:c2Ax(0,0),nu:24,nv:12},C2M.leather);}
  sb({c:[0,1.045,-1.36],a:.74,h:.03,d:.22,p:4,ax:c2Ax(0,0),nu:30,nv:10},C2M.fabricD);
  // спинка: три секции + боковые валики, подголовники; подушка: три секции
  const secs=[[-.45,.25],[0,.215],[.45,.25]];
  for(const [x,a] of secs){sb({c:[x,.8,-1.0],a,h:.27,d:.075,p:4.2,ax:c2Ax(0,16),nu:72,nv:36},C2M.leather,'b'+x);
    sb({c:[x,.455,-.69],a,h:.07,d:.255,p:4.2,ax:c2Ax(0,5),nu:72,nv:30},C2M.leather,'c'+x);}
  for(const s of [-1,1]){sb({c:[s*.665,.82,-.97],a:.06,h:.25,d:.1,p:3,ax:c2Ax(0,16),nu:40,nv:28},C2M.leather);sb({c:[s*.665,.48,-.68],a:.06,h:.08,d:.25,p:3,ax:c2Ax(0,5),nu:40,nv:24},C2M.leather);
    sb({c:[s*.45,1.155,-1.09],a:.125,h:.085,d:.06,p:4,ax:c2Ax(0,16),nu:48,nv:24},C2M.leather,'h');}
  // заднее стекло — до сидений (самое дальнее)
  const win=polyC(c,C,car,[[-.68,1.065,-1.52],[.68,1.065,-1.52],[.62,1.36,-1.12],[-.62,1.36,-1.12]]);
  if(win){c.save();roundPoly(c,win,.16);c.clip();bokehNight(c,lt,{hz:(win[0][1]+win[2][1])/2+30,n:46,big:.8,recede:1});
    const fx=540+Math.sin(lt*.7)*30,fy=(win[0][1]*.55+win[2][1]*.45)+Math.sin(lt*5.3)*2;for(const s of [-1,1]){glow(c,fx+s*64,fy,80,[.95,.97,1],.5);glow(c,fx+s*64,fy,26,[1,1,1],.9);}
    c.strokeStyle='rgba(150,80,40,.2)';c.lineWidth=2;for(let k=1;k<9;k++){const y=lerp(win[2][1],win[0][1],k/9);c.beginPath();c.moveTo(0,y);c.lineTo(W,y+4);c.stroke();}
    glassDrops(c,lt,90,1.3,{sz:1});c.restore();c.save();roundPoly(c,win,.16);c.strokeStyle='rgba(0,0,0,.8)';c.lineWidth=10;c.stroke();c.restore();}
  parts.sort((a,b)=>b.d-a.d);const B={};for(const pp of parts){const r=soft3(c,C,car,pp.b,lo);if(pp.tag)B[pp.tag]=r;
    // складки на сиденьях выносной секции
    if(pp.tag==='b-0.45'||pp.tag==='b0.45'){for(const u of [-.42,-.14,.14,.42])c2Seam(c,C,r,Array.from({length:12},(_,k)=>[u,lerp(-.78,.62,k/11)]),.009);c2Seam(c,C,r,Array.from({length:14},(_,k)=>[lerp(-.8,.8,k/13),.68]),.01,{hl:.12});}
    if(pp.tag==='c-0.45'||pp.tag==='c0.45'){for(const u of [-.42,-.14,.14,.42]){const pts=[];for(let k=0;k<10;k++)pts.push(r.W3([u*r.b.a,r.b.h+.002,lerp(-.85,.7,k/9)*r.b.d]));const S=pts.map(w=>{const q=tc(C,w);return q[2]>NEAR?sc(C,q):null;});
      if(!S.some(s=>!s)){const k=C.f/tc(C,pts[5])[2];c.save();strokeP(c,S,Math.max(1.5,k*.009),'rgba(0,0,0,.55)');strokeP(c,S.map(s=>[s[0]+1.5,s[1]]),Math.max(.8,k*.003),'rgba(255,226,196,.14)');c.restore();}}}}
  // ремни и замки
  for(const s of [-1,1]){const belt=[[s*.6,1.04,-1.17],[s*.625,.93,-1.09],[s*.645,.76,-1.0],[s*.67,.56,-.92]].map(p=>{const q=tc(C,inC(p,car));return q[2]>NEAR?sc(C,q):null;});
    if(!belt.some(s2=>!s2)){const k=C.f/tc(C,inC([s*.62,.8,-1],car))[2];c.save();c.lineCap='round';c.lineJoin='round';crPath(c,belt,false);c.strokeStyle='#121316';c.lineWidth=k*.045;c.stroke();crPath(c,belt.map(p=>[p[0]-k*.006,p[1]]),false);c.strokeStyle='rgba(140,145,155,.2)';c.lineWidth=k*.01;c.stroke();c.restore();}
    for(const bx of [s*.205]){const bk=polyC(c,C,car,[[bx-.028,.5,-.86],[bx+.028,.5,-.86],[bx+.024,.6,-.875],[bx-.024,.6,-.875]]);if(bk){c.fillStyle='#0b0b0d';roundPoly(c,bk,.3);c.fill();
      const rb=polyC(c,C,car,[[bx-.017,.58,-.872],[bx+.017,.58,-.872],[bx+.015,.6,-.876],[bx-.015,.6,-.876]]);if(rb){c.fillStyle='#c22a22';roundPoly(c,rb,.4);c.fill();}}}}
  // сумка: лежит, верх чуть завалился к нам, молния раскрыта
  duffelShadow(c,C,{pos:inC([.08,.53,-.72],car),yaw:-8},inC([0,.53,0],car)[1],.8);
  duffel3(c,C,{pos:inC([.07,.53+.15,-.72],car),yaw:-8,roll:16,open:1,L,amb,wet:0});
  // подлокотник между передними сиденьями — у нижнего края, размыт
  reset(TX);TX.clearRect(0,0,W,H);soft3(TX,C,car,{c:[0,.7,-.08],a:.11,h:.06,d:.22,p:4,ax:c2Ax(0,0),nu:24,nv:14,m:C2M.leatherD},lo);
  for(const s of [-1,1])soft3(TX,C,car,{c:[s*.4,.95,.04],a:.27,h:.38,d:.1,p:5,ax:c2Ax(0,18),nu:36,nv:20,m:C2M.leatherD},lo);
  c.save();c.filter='blur(10px)';c.drawImage(TMP,0,0);c.restore();
  // полосы фонарей по салону
  c.save();c.globalCompositeOperation='screen';const pos=lt*1150;for(let j=-2;j<4;j++){const x=W+300-((pos%900)+900)%900-j*900;c.save();c.translate(x,0);c.transform(1,0,-.5,1,0,0);
    c.fillStyle=lg(c,-170,0,170,0,[[0,'rgba(255,190,120,0)'],[.5,'rgba(255,190,120,.08)'],[1,'rgba(255,190,120,0)']]);c.fillRect(-170,0,340,H);c.restore();}c.restore();};

/* ---------- 3 · машина встала; в окне пассажира — подъезд, Вадим ходит под козырьком с телефоном ---------- */
const CARW={x:-1.22,z:9.1,yaw:0};
SC2.wind=(c,lt,d,t)=>{const CAR=CARW,z0=1+.035*E.ioC(lt/d),C=CAM(inC([-.27,1.15,.02],CAR),79,-2.5,1250*z0);
  const vz=ENT+Math.sin(lt*1.3)*.55,V=[2.35,0,vz],vp=P(C,V),vk=C.f/vp[2],turn=Math.cos(lt*1.3)>0?.45:-.45;
  street(c,C,t,{objs:[{d:tc(C,V)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:turn,ls:1,rimA:.6,amb:.62,rh:[.15,1.6],rb:-1,rhand:'ear',lh:[-.23,.9],mo:.15})}]});
  const L=[{d:[.9,.5,.2],col:[1,.8,.55],I:.8},{d:[-.4,.6,.5],col:[.55,.65,1],I:.4},{d:[-.7,.25,.65],col:[1,.85,.65],I:.3}],amb=[.48,.5,.62],lo={L,amb};
  const WIN=[[.79,.985,-.02],[.79,.985,.92],[.735,1.325,.58],[.74,1.335,-.02]],ws=polyC(c,C,CAR,WIN);
  if(ws){c.save();roundPoly(c,ws,.08);c.clip();c.save();c.filter='blur(1.2px)';c.drawImage(c.canvas,0,0);c.restore();c.fillStyle='rgba(30,40,62,.14)';c.fillRect(0,0,W,H);
    const lowY=Math.max(ws[0][1],ws[1][1]);c.fillStyle=lg(c,0,lowY-120,0,lowY,[[0,'rgba(170,185,210,0)'],[1,'rgba(170,185,210,.14)']]);c.fillRect(0,0,W,H);glassDrops(c,lt,110,7.7,{sz:1.5});c.restore();}
  // салон вокруг окна — отдельным слоем, слегка размыт (резкость на улице)
  reset(TX);TX.clearRect(0,0,W,H);const X2=TX;
  X2.save();X2.beginPath();X2.rect(0,0,W,H);if(ws){const n=ws.length,r=.08;for(let i=n-1;i>=0;i--){const a=ws[(i+1)%n],b=ws[i],dd=ws[(i-1+n)%n],p1=[b[0]+(a[0]-b[0])*r,b[1]+(a[1]-b[1])*r],p2=[b[0]+(dd[0]-b[0])*r,b[1]+(dd[1]-b[1])*r];if(i===n-1)X2.moveTo(p1[0],p1[1]);else X2.lineTo(p1[0],p1[1]);X2.quadraticCurveTo(b[0],b[1],p2[0],p2[1]);}X2.closePath();}
  X2.fillStyle=lg(X2,0,0,0,H,[[0,'#2a2927'],[.33,'#1d1c1b'],[.5,'#111113'],[1,'#09090b']]);X2.fill('evenodd');X2.restore();
  const parts=[],sb=(b,m)=>parts.push({b:Object.assign({m},b),d:tc(C,inC(b.c,CAR))[2]});
  sb({c:[.4,1.47,.3],a:.6,h:.06,d:.8,p:6,ax:c2Ax(0,0),nu:36,nv:14},{kd:[.3,.29,.28],ks:.02,sp:4,rim:.2});
  sb({c:[.72,1.405,.4],a:.02,h:.022,d:.13,p:3,ax:c2Ax(0,0),nu:24,nv:12},C2M.plastic);
  sb({c:[.755,1.16,.75],a:.055,h:.2,d:.06,p:3.5,ax:c2AxV([-.055,.34,-.34],[-1,0,.2]),nu:30,nv:24},C2M.fabric);
  sb({c:[.765,1.16,-.1],a:.06,h:.21,d:.09,p:4,ax:c2Ax(-90,0),nu:30,nv:24},C2M.fabric);
  sb({c:[.77,.955,.44],a:.03,h:.022,d:.52,p:4,ax:c2Ax(0,0),nu:24,nv:12},C2M.soft);
  sb({c:[.795,.7,.36],a:.04,h:.26,d:.62,p:4,ax:c2Ax(0,0),nu:24,nv:22},C2M.leatherD);
  sb({c:[.73,.74,.34],a:.06,h:.035,d:.3,p:4,ax:c2Ax(0,0),nu:30,nv:14},C2M.leather);
  sb({c:[.765,.865,.6],a:.012,h:.016,d:.065,p:3,ax:c2Ax(0,0),nu:20,nv:10},C2M.chrome);
  sb({c:[.38,.9,-.02],a:.26,h:.38,d:.09,p:5,ax:c2Ax(0,18),nu:40,nv:24},C2M.leatherD);sb({c:[.38,1.34,-.08],a:.135,h:.09,d:.065,p:4,ax:c2Ax(0,18),nu:30,nv:16},C2M.leatherD);
  parts.sort((a,b)=>b.d-a.d);for(const pp of parts)soft3(X2,C,CAR,pp.b,lo);
  const belt=[[.75,1.25,-.07],[.73,1.1,-.06],[.71,.95,-.05],[.67,.8,-.04]].map(p=>{const q=tc(C,inC(p,CAR));return q[2]>NEAR?sc(C,q):null;});if(!belt.some(s=>!s)){const k=C.f/tc(C,inC([.72,1.1,-.06],CAR))[2];crPath(X2,belt,false);X2.strokeStyle='#141518';X2.lineWidth=k*.045;X2.lineCap='round';X2.stroke();}
  if(ws){const top=Math.min(ws[2][1],ws[3][1]),bot=Math.max(ws[0][1],ws[1][1]);X2.save();X2.globalCompositeOperation='screen';X2.fillStyle=lg(X2,0,top-220,0,top,[[0,'rgba(255,190,120,0)'],[1,'rgba(255,190,120,.10)']]);X2.fillRect(0,top-220,W,220);
    X2.fillStyle=lg(X2,0,bot,0,bot+260,[[0,'rgba(150,170,220,.12)'],[1,'rgba(150,170,220,0)']]);X2.fillRect(0,bot,W,260);X2.restore();}
  c.save();c.filter='blur(3px)';c.drawImage(TMP,0,0);c.restore();
  // отражение салона в стекле: еле заметно
  if(ws){c.save();roundPoly(c,ws,.08);c.clip();c.globalAlpha=.06;c.filter='blur(6px)';c.save();c.translate(W,0);c.scale(-1,1);c.drawImage(TMP,0,0);c.restore();c.restore();}
  const la=E.outC(inv(.5,.9,lt));if(la>0){c.save();c.globalAlpha=la;const x0=vp[0]+vk*.38,y0=vp[1]-vk*2.05;c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=2;c.beginPath();c.moveTo(vp[0]+vk*.14,vp[1]-vk*1.85);c.lineTo(x0,y0);c.lineTo(x0+250,y0);c.stroke();
    txt(c,'ВАДИМ',x0+4,y0-34,{font:'800 38px Mont',fill:'#fff',align:'left',ls:4});txt(c,'лучший друг',x0+6,y0+28,{font:'600 30px Mont',fill:'rgba(235,238,245,.88)',align:'left'});c.restore();}};
/* ---------- 8 · уезжаешь: в зеркале заднего вида Вадим остаётся под фонарём и уменьшается ---------- */
const C2MIR=mk(W,H),C2MX=C2MIR.getContext('2d');
SC2.mirror=(c,lt,d,t)=>{const car={x:-3.3,z:25.5+lt*1.8+lt*lt*.3,yaw:0},C=CAM(inC([-.36,1.17,0],car),30,6,1700);
  const L=[{d:[.2,.8,.4],col:[1,.78,.55],I:.55},{d:[0,.3,1],col:[.6,.7,1],I:.45},{d:[0,-.6,.6],col:[.5,.75,1],I:.25}],amb=[.42,.45,.58],lo={L,amb};
  street(c,C,t,{rainO:{n:260}});c.save();c.filter='blur(2.5px)';c.drawImage(c.canvas,0,0);c.restore();
  const WS=[[-.72,.985,.98],[.72,.985,.98],[.64,1.36,.42],[-.64,1.36,.42]],ws=polyC(c,C,car,WS);
  if(ws){c.save();roundPoly(c,ws,.06);c.clip();c.fillStyle='rgba(25,35,55,.12)';c.fillRect(0,0,W,H);glassDrops(c,lt,150,3.9,{sz:1.25});
    // дворник: один взмах
    const wp=P(C,inC([.08,.99,.97],car)),wa=-.15-Math.PI*.82*Math.sin(Math.PI*clamp((lt-1.4)/1.1));c.save();c.translate(wp[0],wp[1]);c.rotate(Math.PI+wa);c.fillStyle='#050506';c.fillRect(0,-7,980,14);c.fillStyle='rgba(120,130,150,.25)';c.fillRect(0,-7,980,3);c.restore();c.restore();}
  // корпус салона вокруг стекла
  reset(TX);TX.clearRect(0,0,W,H);const X2=TX;X2.save();X2.beginPath();X2.rect(0,0,W,H);if(ws){const n=ws.length,r=.06;for(let i=n-1;i>=0;i--){const a=ws[(i+1)%n],b=ws[i],dd=ws[(i-1+n)%n],p1=[b[0]+(a[0]-b[0])*r,b[1]+(a[1]-b[1])*r],p2=[b[0]+(dd[0]-b[0])*r,b[1]+(dd[1]-b[1])*r];if(i===n-1)X2.moveTo(p1[0],p1[1]);else X2.lineTo(p1[0],p1[1]);X2.quadraticCurveTo(b[0],b[1],p2[0],p2[1]);}X2.closePath();}
  X2.fillStyle=lg(X2,0,0,0,H,[[0,'#2b2a28'],[.3,'#1c1b1a'],[.6,'#0f0f11'],[1,'#07070a']]);X2.fill('evenodd');X2.restore();
  const parts=[],sb=(b,m)=>parts.push({b:Object.assign({m},b),d:tc(C,inC(b.c,car))[2]});
  sb({c:[0,1.47,.0],a:.8,h:.07,d:.55,p:6,ax:c2Ax(0,0),nu:36,nv:14},{kd:[.3,.29,.28],ks:.02,sp:4,rim:.2});
  sb({c:[.37,1.375,.46],a:.17,h:.013,d:.085,p:4,ax:c2Ax(0,-10),nu:30,nv:10},C2M.fabric);
  sb({c:[.7,1.17,.7],a:.05,h:.33,d:.06,p:3.5,ax:c2AxV([-.08,.375,-.56],[-1,0,-.3]),nu:30,nv:24},C2M.fabric);
  sb({c:[0,.9,.9],a:.86,h:.1,d:.2,p:4,ax:c2Ax(0,-12),nu:60,nv:20},C2M.plastic);
  sb({c:[0,.74,.72],a:.14,h:.17,d:.14,p:4,ax:c2Ax(0,10),nu:30,nv:20},C2M.glossB);
  parts.sort((a,b)=>b.d-a.d);for(const pp of parts)soft3(X2,C,car,pp.b,lo);
  // экран навигации на консоли и решётки обдува
  const scr=polyC(X2,C,car,[[-.1,.84,.82],[.1,.84,.82],[.1,.72,.84],[-.1,.72,.84]]);if(scr){X2.save();roundPoly(X2,scr,.12);X2.fillStyle=lg(X2,0,scr[0][1],0,scr[2][1],[[0,'#0d2040'],[1,'#081428']]);X2.fill();X2.clip();
    X2.strokeStyle='rgba(80,160,255,.8)';X2.lineWidth=5;X2.beginPath();X2.moveTo(lerp(scr[3][0],scr[2][0],.3),scr[3][1]);X2.quadraticCurveTo((scr[0][0]+scr[1][0])/2,(scr[0][1]+scr[2][1])/2,lerp(scr[0][0],scr[1][0],.75),scr[0][1]);X2.stroke();X2.restore();
    const gc=[(scr[0][0]+scr[2][0])/2,(scr[0][1]+scr[2][1])/2];glow(X2,gc[0],gc[1],180,[.3,.55,1],.18);}
  for(const vx of [-.24,.24]){const vv=polyC(X2,C,car,[[vx-.07,.92,.8],[vx+.07,.92,.8],[vx+.07,.86,.81],[vx-.07,.86,.81]]);if(vv){X2.fillStyle='#050506';roundPoly(X2,vv,.25);X2.fill();X2.strokeStyle='rgba(120,125,135,.25)';X2.lineWidth=2;for(let k=1;k<4;k++){X2.beginPath();X2.moveTo(lerp(vv[0][0],vv[3][0],k/4),lerp(vv[0][1],vv[3][1],k/4));X2.lineTo(lerp(vv[1][0],vv[2][0],k/4),lerp(vv[1][1],vv[2][1],k/4));X2.stroke();}}}
  // руль: верх обода
  torus3(X2,C,car,[-.36,.86,.47],c2AxV([0,.9,.42],[0,-.42,-.9]),.19,.022,C2M.leather,lo);
  c.drawImage(TMP,0,0);
  // зеркало заднего вида: корпус, ножка, отражение
  const mc=[0,1.27,.6],nF=nrm3([-.36,-.1,-.6]),mA=c2AxV([0,1,0],nF);
  {const s0=[0,1.3,.6],s1=[0,1.41,.5],sd=nrm3(v3(s1,s0));soft3(c,C,car,{c:[0,1.355,.55],a:.016,h:.075,d:.013,p:3,ax:c2AxV(sd,nF),nu:20,nv:12,m:C2M.plastic},lo);soft3(c,C,car,{c:[0,1.405,.5],a:.05,h:.012,d:.035,p:4,ax:c2AxV([0,1,0],[0,0,-1]),nu:24,nv:10,m:C2M.plastic},lo);}
  soft3(c,C,car,{c:mc,a:.135,h:.042,d:.022,p:4,ax:mA,nu:40,nv:16,m:C2M.plastic},lo);
  const fc=(u,v)=>inC([mc[0]+mA.U[0]*u+mA.V[0]*v+mA.N[0]*.024,mc[1]+mA.U[1]*u+mA.V[1]*v+mA.N[1]*.024,mc[2]+mA.U[2]*u+mA.V[2]*v+mA.N[2]*.024],car);
  const ms=[fc(-.124,.032),fc(.124,.032),fc(.124,-.032),fc(-.124,-.032)].map(p=>P(C,p));
  const mE=inC([0,1.3,.4],car),brg=Math.atan2(VADP[0]-mE[0],VADP[2]-mE[2])/DG,C2=CAM(mE,brg+3,-1.5,1700,{cx:W/2,cy:H/2}),vp=P(C2,VADP),vk=C2.f/vp[2];reset(C2MX);C2MX.clearRect(0,0,W,H);
  street(C2MX,C2,t,{skipPark:pc=>pc.z===17.2,objs:[{d:tc(C2,VADP)[2],f:()=>man2(C2MX,vp[0],vp[1],vk,{who:'vadim',v:'f',t:.1,ls:1,rimA:.65,amb:.7})}],rainO:{n:120}});
  c.save();roundPoly(c,ms,.2);c.clip();const mw=Math.hypot(ms[1][0]-ms[0][0],ms[1][1]-ms[0][1]),mh=Math.hypot(ms[3][0]-ms[0][0],ms[3][1]-ms[0][1]),ang0=Math.atan2(ms[1][1]-ms[0][1],ms[1][0]-ms[0][0]),ang=Math.cos(ang0)<0?ang0+Math.PI:ang0;
  c.translate((ms[0][0]+ms[2][0])/2,(ms[0][1]+ms[2][1])/2);c.rotate(ang);c.scale(-1,1);const sw=mw*1.15,sh=mh*1.15;c.drawImage(C2MIR,W/2-sw*1.05,H/2-sh*1.2,sw*2.1,sh*2.1,-sw/2,-sh/2,sw,sh);
  c.scale(-1,1);c.fillStyle=lg(c,-mw/2,-mh/2,mw/2,mh/2,[[0,'rgba(255,255,255,.14)'],[.35,'rgba(255,255,255,0)'],[1,'rgba(255,255,255,.04)']]);c.fillRect(-mw,-mh,mw*2,mh*2);c.restore();
  c.save();roundPoly(c,ms,.2);c.strokeStyle='rgba(0,0,0,.85)';c.lineWidth=5;c.stroke();c.restore();
  const k2=inv(1.3,2.0,lt);if(k2>0){c.fillStyle=`rgba(0,0,0,${.25*k2})`;c.fillRect(0,0,W,H);}};
