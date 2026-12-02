"use strict";
/* «Александр» v5 — боевой слон (02.12). Индийский: спина горбом, два купола на голове, уши поменьше, маленький глаз в складках,
   длинные бивни с бронзовыми наконечниками, бронзовый налобник с шипом, бордовая попона с золотом и кистями, деревянная башня
   с зубцами, щитами и копейщиками. Тот же подход, что у коня (alx5d): скелет в 3D (метры, y вниз, x вперёд, z — бок),
   корпус — объём по сечениям, ноги-колонны, всё через объединение выпуклых оболочек (shpU), поэтому любой ракурс.
   Ход тяжёлый: опора 72 %, корпус проседает на каждом шаге, хобот и уши живут с запаздыванием, пыль из-под ног.
   elephant5(c,x,y,k,yaw,P,o): x,y — земля под серединой корпуса, k — пикселей на метр (в холке 2,8 м), yaw как у man5/horse5. */
const EL5={fore:[.66,-1.3],hind:[-.8,-1.32],legZ:.42,fa:.66,fb:.62,ha:.66,hb:.64};
// корпус: x, верх, низ, полуширина (y от земли, вверх — минус)
const EBODY5=[[1.12,-2.32,-1.62,.3],[1.0,-2.62,-1.42,.56],[.72,-2.82,-1.26,.74],[.32,-2.9,-1.16,.82],[-.08,-2.88,-1.13,.84],[-.48,-2.8,-1.16,.82],
  [-.84,-2.62,-1.26,.73],[-1.08,-2.38,-1.4,.56],[-1.24,-2.08,-1.56,.36],[-1.3,-1.86,-1.66,.14]];

/* ---------- позы и ход ---------- */
function epStand(o={}){return {root:[0,0,0],pitch:0,head:o.head??0,trunk:o.trunk??0,curl:o.curl??0,ears:o.ears??.15,tail:0,
  legs:{LF:{h:[.7,0],fold:0},RF:{h:[.64,0],fold:0},LH:{h:[-.84,0],fold:0},RH:{h:[-.78,0],fold:0}},strike:{}};}
function epWalk(t,o={}){const T=o.T||1.75,v=o.v??1.1,ph=((t/T)%1+1)%1,str=v*T*.36,P=epStand(o);P.T=T;
  // латеральная последовательность: ЛЗ 0, ЛП .25, ПЗ .5, ПП .75; опора 72 %
  const leg=(off,base,lift,n)=>{const u=((ph-off)%1+1)%1,st=.72;P.strike[n]=u<st?u*T:-1;if(u<st){const k=u/st;return {h:[base+lp(str/2,-str/2,k),0],fold:0};}
    const k=(u-st)/(1-st),e=k*k*(3-2*k);return {h:[base+lp(-str/2,str/2,e),-lift*Math.sin(Math.PI*k)],fold:Math.sin(Math.PI*k)};};
  P.legs={LH:leg(0,-.82,.16,'LH'),LF:leg(.25,.68,.2,'LF'),RH:leg(.5,-.78,.16,'RH'),RF:leg(.75,.64,.2,'RF')};
  // тяжесть: проседает после каждого удара ноги, слегка качается вбок
  let dip=0;for(const n in P.strike){const a=P.strike[n];if(a>=0)dip+=.035*Math.exp(-a*7)*Math.sin(Math.min(Math.PI,a*9));}
  P.root=[0,dip-.015*Math.cos(TAU*ph*2),0];P.roll=.025*Math.sin(TAU*ph);
  P.head=(o.head??0)+.04*Math.sin(TAU*ph*2-.6);P.trunk=(o.trunk??0)+.16*Math.sin(TAU*ph+.9);P.curl=(o.curl??0)+.12*Math.sin(TAU*ph*2+1.4);
  P.ears=.2+.35*Math.max(0,Math.sin(TAU*(t/2.3)))**2;P.tail=.35*Math.sin(TAU*ph+.4);return P;}
function erig5(P){const R=P.root||[0,0,0],cen=[R[0],-1.95+R[1],R[2]],J={cen};J.at=(x,y,z)=>rot2([cen[0]+x,y+(R[1]||0),cen[2]+(z||0)],P.pitch||0,cen);return J;}
function eleg5(J,P,n){const fore=n[1]==='F',sd=n[0]==='L'?-1:1,L=P.legs[n],top=J.at(fore?EL5.fore[0]:EL5.hind[0],fore?EL5.fore[1]:EL5.hind[1],sd*EL5.legZ);
  const foot=[L.h[0]+(P.root?P.root[0]:0)*.3,L.h[1],sd*EL5.legZ],ank=[foot[0]+(fore?-.02:.0),foot[1]-.2,foot[2]];
  const mid=ik2L(top,ank,fore?EL5.fa:EL5.ha,fore?EL5.fb:EL5.hb,fore?1:1.0001);return {top,mid,ank,foot,fore,sd,fold:L.fold||0,strike:P.strike?P.strike[n]:-1};}

/* ---------- слон ---------- */
// o: col, rim, cap (попона), trim, tower (башня с воинами), men (сколько), plate (налобник), dust, t
function elephant5(c,x,y,k,yaw,P,o={}){const J=erig5(P),pr=prj5(x,y,k,yaw),col=o.col||'#5c534e',dkc=mixh(col,'#000000',.32),t=o.t||0,near=Math.cos(yaw)>=0?1:-1,side=Math.sin(yaw);
  const sc=v=>Math.max(.5,v*k),F={d:.44,h:.2,v:.16,i:.24,r:.36},F2=r=>Object.assign({ib:sc(.05*r),id:sc(.025*r),rb:sc(.02*r),rd:sc(.015*r)},F),S=p=>{const q=pr(p);return [q[0],q[1]];};
  const zOf=pts=>pts.reduce((a,p)=>a+pr(p)[2],0)/pts.length,dk=(cc,z)=>z<-.05?mixh(cc,'#000000',.28):cc;
  const ringOut=(cx,top,bot,hw)=>{const cy=(top+bot)/2,hh=(bot-top)/2,q=[];for(let i=0;i<26;i++){const a=i/26*TAU,sa=Math.sin(a),ca=Math.cos(a);q.push(J.at(cx,cy+hh*sa,hw*ca*(sa>0?1-.16*sa*sa:1-.1*sa*sa)));}return q;};
  const bodyRings=()=>{const R=[];for(let i=0;i<=40;i++){const [bx,tp,bt,hw]=tabCR(EBODY5,lp(1.12,-1.3,i/40));R.push(ringOut(bx,tp,bt,hw));}return R;};
  const surf=(bx,a,off=0)=>{const [,tp,bt,hw]=tabCR(EBODY5,bx),cy=(tp+bt)/2,hh=(bt-tp)/2+off,sa=Math.sin(a),ca=Math.cos(a);return J.at(bx,cy+hh*sa,(hw+off)*ca*(sa>0?1-.16*sa*sa:1-.1*sa*sa));};
  const legs={};for(const n of ['LF','RF','LH','RH'])legs[n]=eleg5(J,P,n);
  // ноги: колонны со складками, стопа — широкая подушка с ногтями
  const drawLeg=n=>{const L=legs[n],z=zOf([L.top,L.foot]),cc=dk(col,z),P2=[],R2=[],add=(p,r)=>{P2.push(S(p));R2.push(sc(r));};
    const up=[L.top[0],L.top[1]-.2,L.top[2]];add(up,.3);for(let i=1;i<=5;i++){const u=i/5;add([lp(up[0],L.mid[0],u),lp(up[1],L.mid[1],u),L.top[2]],lp(.3,.22,u));}
    for(let i=1;i<=4;i++){const u=i/4;add([lp(L.mid[0],L.ank[0],u),lp(L.mid[1],L.ank[1],u),L.top[2]],lp(.22,.2,u));}
    const fp=[];const ring=(p,r,rz)=>{for(let i=0;i<16;i++){const a=i/16*TAU;fp.push(S([p[0]+Math.cos(a)*r,p[1],p[2]+Math.sin(a)*rz]));}};ring([L.foot[0]+.02,L.foot[1],L.foot[2]],.25,.24);ring([L.ank[0]+.01,L.ank[1]+.04,L.ank[2]],.22,.21);
    shpU(c,capsHulls(P2,R2).concat([hull2(fp)]),cc,F2(1.2));
    // складки: на запястье/колене и над стопой
    if(k>40){c.save();c.lineCap='round';for(const [u0,a] of [[.15,.3],[.0,.35],[-.12,.28]]){const m=L.mid,q=S([m[0]+.0,m[1]+u0,m[2]]),w=sc(.2);c.strokeStyle=rgba('#000000',a);c.lineWidth=sc(.012);c.beginPath();c.moveTo(q[0]-w,q[1]+sc(.02));c.quadraticCurveTo(q[0],q[1]-sc(.03),q[0]+w,q[1]+sc(.02));c.stroke();}
      const an=S(L.ank);c.strokeStyle=rgba('#000000',.3);c.beginPath();c.moveTo(an[0]-sc(.2),an[1]-sc(.05));c.quadraticCurveTo(an[0],an[1]-sc(.09),an[0]+sc(.2),an[1]-sc(.05));c.stroke();c.restore();}
    // ногти: три светлых полумесяца спереди
    if(Math.abs(side)<.95||true){const fx=Math.cos(yaw)>=0?1:-1;for(let j=-1;j<=1;j++){const a=j*.55,p=S([L.foot[0]+.02+Math.cos(a)*.24,L.foot[1]-.035,L.foot[2]+Math.sin(a)*.23]);const d=pr([L.foot[0]+.02+Math.cos(a)*.24,0,L.foot[2]+Math.sin(a)*.23])[2]-pr(L.foot)[2];if(d<-.05)continue;
      c.fillStyle=rgba('#d8ccb4',.85);c.beginPath();c.ellipse(p[0],p[1],sc(.045),sc(.035),0,Math.PI,TAU);c.fill();}}
    // пыль из-под ноги в момент удара
    if(o.dust&&L.strike>=0&&L.strike<.7){const a=L.strike/.7,q=S([L.foot[0],0,L.foot[2]]);c.save();for(let j=0;j<6;j++){const ang=Math.PI+j/5*Math.PI,r=sc(.12+.5*a),px=q[0]+Math.cos(ang)*r*(.8+.3*H1(j)),py=q[1]+Math.sin(ang)*r*.25-sc(.05+.25*a*H1(j+3));
      c.fillStyle=RG(c,px,py,0,sc(.14+.2*a),[[0,rgba('#c9a27a',.35*(1-a))],[1,rgba('#c9a27a',0)]]);c.fillRect(px-sc(.4),py-sc(.4),sc(.8),sc(.8));}c.restore();}};
  // голова
  const HC=J.at(1.32+(P.head||0)*.06,-2.55+(P.head||0)*.1,0),hp=(dx,dy,dz)=>[HC[0]+dx,HC[1]+dy,HC[2]+dz];
  const headPolys=()=>{const C=[[hp(0,0,0),.6],[hp(.12,-.42,.17),.32],[hp(.12,-.42,-.17),.32],[hp(.3,-.05,0),.46],[hp(.18,.32,.0),.4],[hp(.46,.18,0),.3]];
    // голова — объединение шаров (их проекции — круги), соседние — оболочками
    const out=[];const P2=C.map(q=>S(q[0])),R2=C.map(q=>sc(q[1]));out.push(hull2(circ5(P2[0],R2[0],20).concat(circ5(P2[3],R2[3],20))));out.push(hull2(circ5(P2[0],R2[0],20).concat(circ5(P2[1],R2[1],16))));
    out.push(hull2(circ5(P2[0],R2[0],20).concat(circ5(P2[2],R2[2],16))));out.push(hull2(circ5(P2[3],R2[3],18).concat(circ5(P2[4],R2[4],16),circ5(P2[5],R2[5],14))));return out;};
  // хобот: от основания вниз, качается и закручивается на конце
  const trunkPts=()=>{const P2=[],R2=[],n=16;let p=hp(.62,.08,0),a=1.25+(P.trunk||0)*.35;for(let i=0;i<=n;i++){const u=i/n;P2.push(p.slice());R2.push(lp(.22,.065,Math.pow(u,.9)));
      const da=(u>.65?(P.curl||0)*1.6+.5*(u-.65)*(o.curlUp??0):0)+.05*Math.sin(t*1.7+u*4)*u;a+=da*.12+.02*u;const st=.14;p=[p[0]+Math.cos(a)*st*.35+.012,p[1]+Math.sin(a)*st,p[2]];}return [P2,R2];};
  const tusk=sd=>{const b=hp(.5,.36,sd*.2),pts=[],R=[];for(let i=0;i<=10;i++){const u=i/10;pts.push(S([b[0]+.95*u+.25*u*u,b[1]+.22*u-.42*u*u*u,b[2]+sd*.08*u]));R.push(sc(lp(.075,.022,u)));}return {pts,R,z:pr(b)[2]};};
  const ear=sd=>{const fl=P.ears??.15,root=hp(.02,-.3,sd*.42),O=[[0,-.04],[-.32,-.12],[-.58,.02],[-.64,.32],[-.52,.62],[-.3,.86],[-.18,.95],[-.12,.72],[-.06,.48],[.04,.3]];
    return O.map(([dx,dy])=>S([root[0]+dx*Math.cos(fl),root[1]+dy,root[2]+sd*(-dx)*Math.sin(fl)]));};
  const drawEar=sd=>{const q=ear(sd),z=pr(hp(-.2,0,sd*.5))[2],cc=dk(mixh(col,'#6a4a42',.18),z);shpU(c,[q.slice(0,6).concat([q[9]]),q.slice(4,10)],cc,Object.assign(F2(.9),{d:.5}));
    if(k>50){c.save();c.strokeStyle=rgba('#000000',.25);c.lineWidth=sc(.012);c.lineCap='round';for(const [a,b] of [[1,7],[2,6],[3,5]]){c.beginPath();c.moveTo(q[9][0],q[9][1]);c.quadraticCurveTo(lp(q[a][0],q[b][0],.5),lp(q[a][1],q[b][1],.5),lp(q[a][0],q[9][0],.25),lp(q[a][1],q[9][1],.25));c.stroke();}c.restore();}};
  const drawHead=()=>{// дальние бивень и ухо — за головой
    const tz=[-1,1].map(sd=>({sd,T:tusk(sd)})).sort((a,b)=>a.T.z-b.T.z);
    const ez=[-1,1].map(sd=>({sd,z:pr(hp(-.2,0,sd*.5))[2]})).sort((a,b)=>a.z-b.z);
    drawEar(ez[0].sd);
    const [TP,TR]=trunkPts(),trz=zOf(TP);
    const tuskDraw=T=>{shpU(c,capsHulls(T.pts,T.R),'#e8dcc2',{d:.4,h:.3,v:.1,i:.15,r:.4,ib:sc(.02),id:sc(.01),rb:sc(.01),rd:sc(.008)});const e=T.pts.length-1,a=T.pts[e-2],b=T.pts[e];
      shpU(c,capsHulls([a,b],[T.R[e-2]*1.15,sc(.012)]),'#b8863a',{d:.35,h:.4,i:.12,r:.5,ib:sc(.01),id:sc(.006),rb:sc(.008),rd:sc(.006)});};
    if(tz[0].T.z<trz-.05)tuskDraw(tz[0].T);
    const H=shpU(c,headPolys(),col,F2(1.6));
    // хобот поверх головы, складки поперёк
    const trunk=shpU(c,capsHulls(TP.map(S),TR.map(sc)),col,F2(1.1));
    if(k>40){c.save();c.clip(trunk);c.strokeStyle=rgba('#000000',.28);c.lineWidth=sc(.01);c.lineCap='round';for(let i=2;i<TP.length-1;i+=1){const a=S(TP[i]),b=S(TP[i+1]),dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,w=sc(TR[i])*1.1;
      c.beginPath();c.moveTo(a[0]-dy/l*w,a[1]+dx/l*w);c.quadraticCurveTo(a[0]+dx/l*sc(.03),a[1]+dy/l*sc(.03),a[0]+dy/l*w,a[1]-dx/l*w);c.stroke();}c.restore();}
    if(tz[0].T.z>=trz-.05)tuskDraw(tz[0].T);
    // рот, глаз в складках
    if(Math.abs(Math.cos(yaw))>.15){const m=S(hp(.42,.44,near*.18));c.fillStyle=rgba('#2a1a18',.85);c.beginPath();c.moveTo(m[0]-sc(.1)*near,m[1]-sc(.03));c.quadraticCurveTo(m[0],m[1]+sc(.06),m[0]+sc(.06)*near,m[1]-sc(.01));c.fill();
      const ey=S(hp(.36,-.1,near*.4)),ew=sc(.04),eh=sc(.022);c.save();c.translate(ey[0],ey[1]);
      c.strokeStyle=rgba('#000000',.3);c.lineWidth=sc(.01);for(let j=1;j<=3;j++){c.beginPath();c.ellipse(0,0,ew*(1.4+.5*j),eh*(1.5+.7*j),near>0?-.2:.2,Math.PI*1.1,Math.PI*1.9);c.stroke();}
      c.fillStyle='#160d0a';c.beginPath();c.ellipse(0,0,ew,eh,0,0,TAU);c.fill();c.fillStyle=rgba('#8a5a30',.6);c.beginPath();c.arc(ew*.15,0,eh*.6,0,TAU);c.fill();c.fillStyle=rgba('#ffffff',.35);c.beginPath();c.arc(ew*.35,-eh*.3,eh*.22,0,TAU);c.fill();
      c.strokeStyle=rgba('#000000',.9);c.lineWidth=sc(.012);c.beginPath();c.moveTo(-ew*1.2,eh*.2);c.quadraticCurveTo(0,-eh*1.8,ew*1.2,eh*.1);c.stroke();c.restore();}
    // налобник: бронзовая пластина с шипом на лбу
    if(o.plate!==false){const a=S(hp(.36,-.52,0)),b=S(hp(.6,-.02,0)),cx=lp(a[0],b[0],.5),cy=lp(a[1],b[1],.5),w=sc(.26)*Math.max(.35,Math.abs(Math.sin(yaw))*.6+.4),h=Math.hypot(b[0]-a[0],b[1]-a[1])*.62,ang=Math.atan2(b[1]-a[1],b[0]-a[0])-Math.PI/2;
      c.save();c.translate(cx,cy);c.rotate(ang);const pl=pS([[-w,-h],[w,-h],[w*.85,h*.4],[0,h],[-w*.85,h*.4]],.6);fl(c,pl,'#a8742e',{d:.35,h:.45,i:.2,r:.5,ib:sc(.02),id:sc(.01),rb:sc(.012),rd:sc(.008)});
      c.fillStyle=rgba('#ffe2a0',.7);for(const [px,py] of [[-w*.7,-h*.7],[w*.7,-h*.7],[-w*.6,h*.2],[w*.6,h*.2]]){c.beginPath();c.arc(px,py,sc(.018),0,TAU);c.fill();}
      fl(c,pP([[-sc(.04),-h*.1],[sc(.04),-h*.1],[0,-h*.1-sc(.16)]]),'#c99848',{d:.3,h:.5,r:.5});c.restore();}
    drawEar(ez[1].sd);
    if(tz[1].T.z>=trz-.05||true)tuskDraw(tz[1].T);
    return H;};
  // попона: на боку по поверхности корпуса, золотая кайма и кисти, кисти качаются с запаздыванием
  const drawCap=sd=>{if(o.cap===false)return;const xs=[];for(let i=0;i<=16;i++)xs.push(lp(.78,-.8,i/16));const top=xs.map(bx=>surf(bx,-Math.PI/2+.08,.03)),botY=-1.62,bot=xs.map(bx=>{const [,tp,bt]=tabCR(EBODY5,bx),cy=(tp+bt)/2,hh=(bt-tp)/2,a=Math.asin(cl((botY-cy)/hh,-1,1));return surf(bx,sd>0?a:Math.PI-a,.035);});
    const mir=p=>[p[0],p[1],sd*Math.abs(p[2])];const T=top.map(mir),B=bot.map(mir),z=zOf(B);const cc=o.cap||'#7a1622',q=[...T.map(S),...B.slice().reverse().map(S)];
    shpU(c,[q],dk(cc,z),Object.assign(F2(1),{d:.4,h:.2}));
    // узор: ромбы и кайма
    const BS=B.map(S),TS=T.map(S);c.save();c.strokeStyle=o.trim||'#d8a640';c.lineWidth=sc(.06);c.lineJoin='round';c.beginPath();BS.forEach((p,i)=>{const q2=[lp(p[0],TS[i][0],.07),lp(p[1],TS[i][1],.07)];i?c.lineTo(q2[0],q2[1]):c.moveTo(q2[0],q2[1]);});c.stroke();
    c.lineWidth=sc(.018);c.beginPath();BS.forEach((p,i)=>{const q2=[lp(p[0],TS[i][0],.17),lp(p[1],TS[i][1],.17)];i?c.lineTo(q2[0],q2[1]):c.moveTo(q2[0],q2[1]);});c.stroke();
    if(k>40)for(let i=2;i<BS.length-2;i+=3){const p=[lp(BS[i][0],TS[i][0],.42),lp(BS[i][1],TS[i][1],.42)],s2=sc(.11);c.fillStyle=rgba(o.trim||'#d8a640',.85);c.beginPath();c.moveTo(p[0],p[1]-s2);c.lineTo(p[0]+s2*.7,p[1]);c.lineTo(p[0],p[1]+s2);c.lineTo(p[0]-s2*.7,p[1]);c.closePath();c.fill();}
    // кисти
    for(let i=1;i<BS.length-1;i++){const p=BS[i],sw=(P.roll||0)*2.2+.05*Math.sin(t*3+i*.7),l=sc(.2),ex=p[0]+Math.sin(sw)*l,ey=p[1]+Math.cos(sw)*l;c.strokeStyle='#b8862e';c.lineWidth=sc(.012);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(ex,ey);c.stroke();
      c.fillStyle='#d8a640';c.beginPath();c.ellipse(ex,ey+sc(.04),sc(.03),sc(.06),sw,0,TAU);c.fill();}c.restore();};
  // башня: стены с зубцами, щиты, копья, воины между дальней и ближней стенами
  const drawTower=(phase)=>{if(!o.tower)return;const by=-2.9+.04,h=.82,X0=-.62,X1=.42,Z=.64,cn=(bx,yy,zz)=>J.at(bx,yy,zz);
    const walls=[{n:[1,0],pts:[[X1,-Z],[X1,Z]]},{n:[-1,0],pts:[[X0,Z],[X0,-Z]]},{n:[0,1],pts:[[X0,Z],[X1,Z]]},{n:[0,-1],pts:[[X1,-Z],[X0,-Z]]}];
    const vis=w=>(w.n[0]*-side+w.n[1]*Math.cos(yaw))>0;
    const wall=w=>{const [a,b]=w.pts,A=cn(a[0],by,a[1]),B=cn(b[0],by,b[1]),At=cn(a[0],by-h,a[1]),Bt=cn(b[0],by-h,b[1]);const q=[S(A),S(B),S(Bt),S(At)];const facing=(w.n[0]*-side+w.n[1]*Math.cos(yaw));
      const cc=mixh('#6e4626','#000000',facing>0?0:.35);shpU(c,[q],cc,{d:.3,h:.18,i:.2,r:.35,ib:sc(.03),id:sc(.015),rb:sc(.012),rd:sc(.01)});
      // доски и бронзовая полоса, зубцы
      c.save();c.strokeStyle=rgba('#000000',.3);c.lineWidth=sc(.01);for(let j=1;j<4;j++){const u=j/4,p=S(cn(a[0],by-h*u,a[1])),p2=S(cn(b[0],by-h*u,b[1]));c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p2[0],p2[1]);c.stroke();}
      c.strokeStyle='#b88a3c';c.lineWidth=sc(.04);const p=S(cn(a[0],by-h*.88,a[1])),p2=S(cn(b[0],by-h*.88,b[1]));c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p2[0],p2[1]);c.stroke();c.restore();
      const L=Math.hypot(b[0]-a[0],b[1]-a[1]),nm=Math.max(2,Math.round(L/.24));for(let j=0;j<nm;j++){const u0=(j+.18)/nm,u1=(j+.82)/nm,m0=[lp(a[0],b[0],u0),lp(a[1],b[1],u0)],m1=[lp(a[0],b[0],u1),lp(a[1],b[1],u1)];
        const mq=[S(cn(m0[0],by-h,m0[1])),S(cn(m1[0],by-h,m1[1])),S(cn(m1[0],by-h-.16,m1[1])),S(cn(m0[0],by-h-.16,m0[1]))];shpU(c,[mq],cc,{d:.25,h:.2,i:.1,r:.35,ib:sc(.01),id:sc(.006),rb:sc(.008),rd:sc(.006)});}
      // щиты на наружной стороне видимых длинных стен
      if(facing>.15&&w.n[1]!==0){const ns=3;for(let j=0;j<ns;j++){const u=(j+.5)/ns,m=[lp(a[0],b[0],u),lp(a[1],b[1],u)],sp=S(cn(m[0],by-h*.45,m[1]+w.n[1]*.03)),rx=sc(.2)*Math.max(.25,Math.abs(Math.cos(yaw))),ry=sc(.2);
        fl(c,pE(sp[0],sp[1],rx,ry),'#9a6a2a',{d:.4,h:.45,i:.2,r:.5,ib:sc(.02),id:sc(.01),rb:sc(.01),rd:sc(.008)});c.fillStyle=rgba('#7a1622',.9);c.beginPath();c.ellipse(sp[0],sp[1],rx*.62,ry*.62,0,0,TAU);c.fill();
        c.fillStyle='#e0b25a';c.beginPath();c.ellipse(sp[0],sp[1],rx*.2,ry*.2,0,0,TAU);c.fill();}}};
    if(phase==='back'){for(const w of walls)if(!vis(w))wall(w);}
    else if(phase==='men'){const n=o.men??2;for(let i=0;i<n;i++){const u=(i+.5)/n,mx=lp(X0+.2,X1-.15,u),mz=(i%2?-.18:.18),g=pr(cn(mx,by,mz)),km=k*.95;
        const MP=p5stand({st:.06,handR:[.22,-1.25,.15],elbR:[-.3,.5,.6]});man5(c,g[0],g[1],km,yaw+(i%2?.2:-.15),MP,i%2?COS5.mac:COS5.gen,{t,ph:i+3,weapon:{type:'spear',hand:'R',dir:[.18+.06*i,-1,0],l:2.6}});}}
    else{for(const w of walls)if(vis(w))wall(w);}};
  const drawTail=()=>{const b=J.at(-1.28,-2.12,0),P2=[],R2=[];for(let i=0;i<=8;i++){const u=i/8,sw=(P.tail||0)*u*u;P2.push(S([b[0]-.08*u-.05*Math.sin(sw),b[1]+1.0*u,b[2]+.18*Math.sin(sw)*u]));R2.push(sc(lp(.06,.025,u)));}
    shpU(c,capsHulls(P2,R2),dkc,F2(.6));const e=P2[P2.length-1];shpU(c,[circ5([e[0],e[1]+sc(.06)],sc(.06),10).concat(circ5([e[0],e[1]+sc(.2)],sc(.03),8))].map(hull2),'#1a1412',F2(.4));};
  // порядок по глубине: дальние ноги и ухо, корпус, попона, башня, голова, ближние ноги
  if(!o.noShadow){const g=pr([J.cen[0],0,0]);gsh(c,g[0],y,sc(1.55),sc(.22),.5);}
  const headFront=side*near<-.1,order=['LF','RF','LH','RH'].map(n=>[n,zOf([legs[n].top,legs[n].foot])]).sort((a,b)=>a[1]-b[1]);
  const farLegs=order.filter(q=>q[1]<0),nearLegs=order.filter(q=>q[1]>=0);
  if(!headFront)drawHead();
  drawTail();for(const [n] of farLegs)drawLeg(n);
  const capZ=[-1,1].map(sd=>({sd,z:pr(surf(0,0,0).map((v,i)=>i===2?sd*Math.abs(v):v))[2]})).sort((a,b)=>a.z-b.z);
  drawCap(capZ[0].sd);for(const [n] of nearLegs)drawLeg(n);
  const B=shpU(c,ringHulls(pr,bodyRings()),col,F2(2.4));
  // складки кожи на корпусе: за передней ногой и на боку
  if(k>40){c.save();c.clip(B);for(const [x0,a] of [[.5,.25],[.35,.15],[-.55,.2]]){const pts=[];for(let i=0;i<=6;i++)pts.push(S(surf(x0+.03*Math.sin(i),lp(-.2,.9,i/6)*near>0?lp(-.2,.9,i/6):Math.PI-lp(-.2,.9,i/6),.0)));fold(c,pts,sc(.014),'#000000',a,sc(.004));}c.restore();}
  drawCap(capZ[1].sd);drawTower('back');drawTower('men');drawTower('front');
  if(headFront)drawHead();
  return {J,pr,legs,back:J.at(-.1,-2.9,0),head:HC};}
