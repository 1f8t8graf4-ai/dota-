"use strict";
/* «Александр» v5 — боевой слон (02.12). Индийский: спина горбом, два купола на голове, уши поменьше, маленький глаз в складках,
   длинные бивни с бронзовыми наконечниками, бронзовый налобник с шипом, бордовая попона с золотом и кистями, деревянная башня
   с зубцами, щитами и копейщиками. Тот же подход, что у коня (alx5d): скелет в 3D (метры, y вниз, x вперёд, z — бок),
   корпус — объём по сечениям, ноги-колонны, всё через объединение выпуклых оболочек (shpU), поэтому любой ракурс.
   Ход тяжёлый: опора 72 %, корпус проседает на каждом шаге, хобот и уши живут с запаздыванием, пыль из-под ног.
   elephant5(c,x,y,k,yaw,P,o): x,y — земля под серединой корпуса, k — пикселей на метр (в холке 2,8 м), yaw как у man5/horse5. */
const EL5={fore:[.66,-1.3],hind:[-.8,-1.32],legZ:.42,fa:.57,fb:.55,ha:.58,hb:.55};
// корпус: x, верх, низ, полуширина (y от земли, вверх — минус)
const EBODY5=[[1.12,-2.32,-1.62,.3],[1.0,-2.62,-1.42,.56],[.72,-2.82,-1.26,.74],[.32,-2.9,-1.16,.82],[-.08,-2.88,-1.13,.84],[-.48,-2.8,-1.16,.82],
  [-.84,-2.62,-1.26,.73],[-1.08,-2.38,-1.4,.56],[-1.24,-2.08,-1.56,.36],[-1.3,-1.86,-1.66,.14]];
// башня: пол на подкладке (выше горба спины), длинная вдоль корпуса
const ETW5={pad:-2.97,X0:-.52,X1:.66,Z:.47,h:.96,mh:.17};

/* ---------- позы и ход (03.12, Gemini: «ноги зигзагом как у собаки», «хобот-палка», «башня стоит мёртво») ----------
   Ноги — прямые колонны: в опоре сустав на прямой линии плечо → щиколотка, сгиб только при переносе (fold). Хобот висит «буквой J»:
   середина чуть назад, нижняя треть — завиток вперёд; по нему бежит волна шага. Корпус переваливается (roll) и проседает после
   каждого удара ноги, башня качается следом с запаздыванием (troll). */
function epStand(o={}){return {root:[0,0,0],pitch:0,head:o.head??0,trunk:o.trunk??0,curl:o.curl??0,ears:o.ears??.82,tail:o.tail??0,roll:0,troll:0,tph:o.tph??0,tsw:o.tsw??.05,
  legs:{LF:{h:[.7,0],fold:0},RF:{h:[.64,0],fold:0},LH:{h:[-.84,0],fold:0},RH:{h:[-.78,0],fold:0}},strike:{}};}
function epWalk(t,o={}){const T=o.T||1.6,str=o.str??1.0,ph=((t/T)%1+1)%1,P=epStand(o);P.T=T;P.v=str/(.72*T);
  // латеральная последовательность: ЛЗ 0, ЛП .25, ПЗ .5, ПП .75; опора 72 %
  const leg=(off,base,lift,n)=>{const u=((ph-off)%1+1)%1,st=.72;P.strike[n]=u<st?u*T:-1;if(u<st){const k=u/st;return {h:[base+lp(str/2,-str/2,k),0],fold:0};}
    const k=(u-st)/(1-st),e=k*k*(3-2*k);return {h:[base+lp(-str/2,str/2,e),-lift*Math.sin(Math.PI*k)],fold:Math.sin(Math.PI*k)};};
  P.legs={LH:leg(0,-.82,.22,'LH'),LF:leg(.25,.68,.27,'LF'),RH:leg(.5,-.78,.22,'RH'),RF:leg(.75,.64,.27,'RF')};
  // тяжесть: проседает после каждого удара ноги, переваливается на опорную сторону, чуть подаётся вперёд-назад
  let dip=0;for(const n in P.strike){const a=P.strike[n];if(a>=0)dip+=.05*Math.exp(-a*6)*Math.sin(Math.min(Math.PI,a*8));}
  P.root=[.035*Math.sin(TAU*ph*2+.8),dip-.02*Math.cos(TAU*ph*2),0];P.roll=.035*Math.sin(TAU*ph);P.troll=.04*Math.sin(TAU*ph-.75);
  P.head=(o.head??0)+.07*Math.sin(TAU*ph*2-.6);P.trunk=(o.trunk??0)+.1*Math.sin(TAU*ph+.9);P.curl=(o.curl??0)+.12*Math.sin(TAU*ph*2+1.4);P.tph=ph;P.tsw=.2;
  P.ears=.76+.3*Math.max(0,Math.sin(TAU*(t/2.3)))**2;P.tail=.45*Math.sin(TAU*ph+.4);return P;}
function erig5(P){const R=P.root||[0,0,0],cen=[R[0],-1.95+R[1],R[2]],J={cen},rl=P.roll||0,cr=Math.cos(rl),sr=Math.sin(rl);
  J.at=(x,y,z)=>{let p=[cen[0]+x,y+(R[1]||0),cen[2]+(z||0)];if(rl){const dy=p[1]-cen[1],dz=p[2]-cen[2];p=[p[0],cen[1]+dy*cr-dz*sr,cen[2]+dy*sr+dz*cr];}return rot2(p,P.pitch||0,cen);};return J;}
function eleg5(J,P,n){const fore=n[1]==='F',sd=n[0]==='L'?-1:1,L=P.legs[n],top=J.at(fore?EL5.fore[0]:EL5.hind[0],fore?EL5.fore[1]:EL5.hind[1],sd*EL5.legZ);
  const foot=[L.h[0]+(P.root?P.root[0]:0)*.3,L.h[1],sd*EL5.legZ],ank=[foot[0]+(fore?-.02:0),foot[1]-.2,foot[2]],la=fore?EL5.fa:EL5.ha,lb=fore?EL5.fb:EL5.hb,fold=L.fold||0;
  // в опоре — прямая колонна; при переносе сустав (запястье спереди, колено сзади) уходит вперёд по IK
  const ik=ik2L(top,ank,la,lb,1),u=la/(la+lb),mid=[lp(lp(top[0],ank[0],u),ik[0],fold),lp(lp(top[1],ank[1],u),ik[1],fold),top[2]];
  return {top,mid,ank,foot,fore,sd,fold,strike:P.strike?P.strike[n]:-1};}

/* ---------- слон: цельная форма (как конь) ----------
   Корпус, голова, хобот, уши, ближние ноги, хвост — одна форма (formMerge); бивни, налобник, попона, ногти — цветные зоны по глубине;
   перекрытия (хобот, уши, ноги) — мягкой тенью; дальние ноги — своя форма темнее. Башня с воинами — отдельный предмет сверху. */
// o: col, cap (попона), trim, tower, men, plate, dust, t
function elephant5(c,x,y,k,yaw,P,o={}){const J=erig5(P),pr=prj5(x,y,k,yaw),col=o.col||'#5c534e',t=o.t||0,near=Math.cos(yaw)>=0?1:-1,side=Math.sin(yaw);
  const sc=v=>Math.max(.5,v*k),S=p=>{const q=pr(p);return [q[0],q[1]];},zOf=pts=>pts.reduce((a,p)=>a+pr(p)[2],0)/pts.length;
  const LF={d:.44,h:.2,v:.16,i:.26,r:.38,ib:sc(.09),id:sc(.045),rb:sc(.03),rd:sc(.02)};
  const ringOut=(cx,top,bot,hw)=>{const cy=(top+bot)/2,hh=(bot-top)/2,q=[];for(let i=0;i<26;i++){const a=i/26*TAU,sa=Math.sin(a),ca=Math.cos(a);q.push(J.at(cx,cy+hh*sa,hw*ca*(sa>0?1-.16*sa*sa:1-.1*sa*sa)));}return q;};
  const bodyRings=()=>{const R=[];for(let i=0;i<=40;i++){const [bx,tp,bt,hw]=tabCR(EBODY5,lp(1.12,-1.3,i/40));R.push(ringOut(bx,tp,bt,hw));}return R;};
  const surf=(bx,a,off=0)=>{const [,tp,bt,hw]=tabCR(EBODY5,bx),cy=(tp+bt)/2,hh=(bt-tp)/2+off,sa=Math.sin(a),ca=Math.cos(a);return J.at(bx,cy+hh*sa,(hw+off)*ca*(sa>0?1-.16*sa*sa:1-.1*sa*sa));};
  const legs={};for(const n of ['LF','RF','LH','RH'])legs[n]=eleg5(J,P,n);
  // ноги-колонны: толстая цепочка кругов почти без сужения + широкая плоская стопа; ногти — зона
  const legGeo=L=>{const P2=[],R2=[],add=(p,r)=>{P2.push(S(p));R2.push(sc(r));},up=[L.top[0],L.top[1]-.25,L.top[2]];add(up,.36);
    for(let i=1;i<=6;i++){const u=i/6;add([lp(up[0],L.mid[0],u),lp(up[1],L.mid[1],u),lp(up[2],L.mid[2],u)],lp(.36,.29,u));}
    for(let i=1;i<=4;i++){const u=i/4;add([lp(L.mid[0],L.ank[0],u),lp(L.mid[1],L.ank[1],u),lp(L.mid[2],L.ank[2],u)],lp(.29,.265,u));}
    const fp=[],ring=(p,r,rz)=>{for(let i=0;i<18;i++){const a=i/18*TAU;fp.push(S([p[0]+Math.cos(a)*r,p[1],p[2]+Math.sin(a)*rz]));}};ring([L.foot[0]+.02,L.foot[1]-.005,L.foot[2]],.315,.3);ring([L.ank[0]+.01,L.ank[1]+.04,L.ank[2]],.27,.26);
    const nails=[];for(let j=-1;j<=1;j++){const a=j*.55,c0=[L.foot[0]+.02+Math.cos(a)*.3,L.foot[1]-.03,L.foot[2]+Math.sin(a)*.29];if(pr(c0)[2]-pr(L.foot)[2]<-.03)continue;const q=S(c0);nails.push(circ5([q[0],q[1]-sc(.01)],sc(.045),10).filter(p=>p[1]>=q[1]-sc(.012)).concat([[q[0]+sc(.045),q[1]],[q[0]-sc(.045),q[1]]]));}
    return {polys:capsHulls(P2,R2).concat([hull2(fp)]),nails:nails.map(hull2),z:zOf([L.top,L.foot]),mid:L.mid,ank:L.ank,low:capsHulls(P2.slice(4),R2.slice(4)).concat([hull2(fp)])};};
  // голова, хобот, бивни, уши
  const HC=J.at(1.32+(P.head||0)*.06,-2.55+(P.head||0)*.1,0),hp=(dx,dy,dz)=>[HC[0]+dx,HC[1]+dy,HC[2]+dz];
  const headPolys=()=>{const C=[[hp(0,0,0),.6],[hp(.12,-.42,.17),.32],[hp(.12,-.42,-.17),.32],[hp(.3,-.05,0),.46],[hp(.18,.32,0),.4],[hp(.46,.18,0),.3]],P2=C.map(q=>S(q[0])),R2=C.map(q=>sc(q[1]));
    return [hull2(circ5(P2[0],R2[0],22).concat(circ5(P2[3],R2[3],20))),hull2(circ5(P2[0],R2[0],22).concat(circ5(P2[1],R2[1],16))),hull2(circ5(P2[0],R2[0],22).concat(circ5(P2[2],R2[2],16))),hull2(circ5(P2[3],R2[3],18).concat(circ5(P2[4],R2[4],16),circ5(P2[5],R2[5],14)))];};
  // хобот «буквой J»: от лица вниз-вперёд, середина отвесно, нижняя треть — завиток вперёд; по нему бежит волна шага
  const trunkPts=()=>{const P2=[],R2=[],n=18,L=2.0/n,cu=P.curl||0,ph=(P.tph||0)*TAU,A=P.tsw??.05;let p=hp(.6,.1,0);
    for(let i=0;i<=n;i++){const u=i/n;P2.push(p.slice());R2.push(i===n?.082:lp(.24,.072,Math.pow(u,.85)));
      const a=1.3+(P.trunk||0)*.3+.3*ss(0,.5,u)-(.88+cu*1.1+(o.curlUp??0))*Math.pow(ss(.46,1,u),1.35)+A*u*Math.sin(ph-u*3.2)+.035*u*Math.sin(t*1.3+u*3);
      p=[p[0]+Math.cos(a)*L,p[1]+Math.sin(a)*L,HC[2]+A*.7*u*u*Math.sin(ph+1.2-u*2)];}return [P2,R2];};
  // бивни: из губ вниз, наружу и вперёд с подъёмом кончика — в профиль средней длины, в анфас видны изгибом, а не огрызками
  const tuskGeo=sd=>{const b=hp(.46,.34,sd*.24),pts=[],R=[];for(let i=0;i<=10;i++){const u=i/10;pts.push(S([b[0]+.5*u+.22*u*u,b[1]+.6*u-.55*u*u,b[2]+sd*(.13*u+.13*u*u)]));R.push(sc(lp(.085,.026,u)));}
    const e=pts.length-1;return {polys:capsHulls(pts,R),tip:capsHulls([pts[e-2],pts[e]],[R[e-2]*1.12,sc(.012)]),z:pr(b)[2]};};
  // уши развёрнуты в стороны (в анфас — широкий силуэт), машут при шаге
  const earGeo=sd=>{const fl=P.ears??.82,root=hp(.02,-.32,sd*.42),O=[[0,-.04],[-.34,-.14],[-.63,.02],[-.7,.35],[-.57,.67],[-.33,.93],[-.19,1.02],[-.13,.77],[-.06,.5],[.04,.3]];
    const q=O.map(([dx,dy])=>S([root[0]+dx*Math.cos(fl),root[1]+dy,root[2]+sd*(-dx)*Math.sin(fl)]));return {polys:[hull2(q.slice(0,6).concat([q[9]])),hull2(q.slice(4,10))],q,z:pr(hp(-.25,.1,sd*(.42+.35*Math.sin(fl))))[2]};};
  // хвост: толстый у корня, сужается, кисть тёмных волос
  const tailGeo=()=>{const b=J.at(-1.28,-2.12,0),P2=[],R2=[];for(let i=0;i<=9;i++){const u=i/9,sw=(P.tail||0)*u*u;P2.push(S([b[0]-.1*u-.06*Math.sin(sw),b[1]+.92*u,b[2]+.11*Math.sin(sw)*u]));R2.push(sc(lp(.088,.042,u)));}
    const e=P2[P2.length-1],tuft=hull2(circ5([e[0],e[1]+sc(.04)],sc(.07),12).concat(circ5([e[0]+sc(.01),e[1]+sc(.28)],sc(.04),10),circ5([e[0]-sc(.035),e[1]+sc(.2)],sc(.06),10),circ5([e[0]+sc(.04),e[1]+sc(.18)],sc(.05),10)));
    return {polys:capsHulls(P2,R2).concat([tuft]),tuft,z:pr(b)[2]};};
  // попона: бок по поверхности корпуса
  const capGeo=sd=>{const xs=[];for(let i=0;i<=16;i++)xs.push(lp(.78,-.8,i/16));const mir=p=>[p[0],p[1],sd*Math.abs(p[2])];
    const T=xs.map(bx=>mir(surf(bx,-Math.PI/2+.08,.03))),B=xs.map(bx=>{const [,tp,bt]=tabCR(EBODY5,bx),cy=(tp+bt)/2,hh=(bt-tp)/2,a=Math.asin(cl((-1.62-cy)/hh,-1,1));return mir(surf(bx,a,.035));});
    return {poly:[...T.map(S),...B.slice().reverse().map(S)],TS:T.map(S),BS:B.map(S),z:zOf(B)};};
  // налобник: пластина на лбу (зона), шип
  const plateGeo=()=>{const a=S(hp(.36,-.52,0)),b=S(hp(.6,-.02,0)),cx=lp(a[0],b[0],.5),cy=lp(a[1],b[1],.5),w=sc(.26)*Math.max(.35,Math.abs(side)*.6+.4),h=Math.hypot(b[0]-a[0],b[1]-a[1])*.62,ang=Math.atan2(b[1]-a[1],b[0]-a[0])-Math.PI/2,ca=Math.cos(ang),sa=Math.sin(ang),T=(px,py)=>[cx+px*ca-py*sa,cy+px*sa+py*ca];
    return {poly:[T(-w,-h),T(w,-h),T(w*.85,h*.4),T(0,h),T(-w*.85,h*.4)],spike:[T(-sc(.04),-h*.1),T(sc(.04),-h*.1),T(0,-h*.1-sc(.16))],riv:[[-w*.7,-h*.7],[w*.7,-h*.7],[-w*.6,h*.2],[w*.6,h*.2]].map(([px,py])=>T(px,py))};};
  // башня (03.12, Андрей: «странно прикреплена повозка»; Gemini: «кубик LEGO на мячике», «воины по пояс над зубцами»):
  // стоит на подкладке, которая ложится по изгибу спины; длиннее вдоль корпуса; качается с запаздыванием (troll);
  // стены выше — воины видны от груди; ремни (подпруга и нагрудный) — в общей форме слона, ниже
  const T5=ETW5,TBY=T5.pad,trl=P.troll||0,tct=Math.cos(trl),tst=Math.sin(trl),cn=(bx,yy,zz)=>{const dy=yy-TBY;return J.at(bx,TBY+dy*tct-zz*tst,dy*tst+zz*tct);};
  const surfZ=(bx,zz,off)=>{const [,,,hw]=tabCR(EBODY5,bx),u=cl(Math.abs(zz)/(hw+off),0,.98),a=-Math.acos(u);let p=surf(bx,zz>=0?a:-Math.PI-a,off);return p;};
  const drawTower=()=>{if(!o.tower)return;const by=TBY,h=T5.h,X0=T5.X0,X1=T5.X1,Z=T5.Z,Zp=Z+.07,px0=X0-.08,px1=X1+.08;
    const walls=[{n:[1,0],pts:[[X1,-Z],[X1,Z]]},{n:[-1,0],pts:[[X0,Z],[X0,-Z]]},{n:[0,1],pts:[[X0,Z],[X1,Z]]},{n:[0,-1],pts:[[X1,-Z],[X0,-Z]]}];
    const facing=w=>w.n[0]*-side+w.n[1]*Math.cos(yaw),WL={d:.3,h:.16,v:.12,i:.22,r:.32,ib:sc(.04),id:sc(.02),rb:sc(.014),rd:sc(.01)};
    // подкладка: видимый бок и видимый торец — от пола башни до поверхности спины
    const padF=[],padB=[];const sn=Math.cos(yaw)>=0?1:-1;{const top=[],bot=[];for(let i=0;i<=10;i++){const bx=lp(px0,px1,i/10);top.push(S(cn(bx,by,sn*Zp)));bot.push(S(surfZ(bx,sn*Zp,.02)));}padB.push(bot.slice());padF.push([...top,...bot.reverse()]);}
    const xe=-side>=0?px1:px0;if(Math.abs(side)>.08){const top=[],bot=[];for(let i=0;i<=10;i++){const zz=lp(-Zp,Zp,i/10);top.push(S(cn(xe,by,zz)));bot.push(S(surfZ(xe,zz,.02)));}padB.push(bot.slice());padF.push([...top,...bot.reverse()]);}
    formMerge(c,padF,o.pad||'#2a2e48',{d:.34,h:.12,v:.14,i:.24,r:.3,ib:sc(.04),id:sc(.02),rb:sc(.014),rd:sc(.01),post:g=>{g.strokeStyle=o.trim||'#d8a640';g.lineWidth=sc(.035);g.lineCap='round';
      const ln=(p0,p1)=>{const A=S(p0),B=S(p1);g.beginPath();g.moveTo(A[0],A[1]);g.lineTo(B[0],B[1]);g.stroke();};ln(cn(px0,by+.05,sn*Zp),cn(px1,by+.05,sn*Zp));if(Math.abs(side)>.08)ln(cn(xe,by+.05,-Zp),cn(xe,by+.05,Zp));
      g.lineWidth=sc(.028);for(const bl of padB){g.beginPath();bl.forEach((q,i)=>{const q2=[q[0],q[1]-sc(.03)];i?g.lineTo(q2[0],q2[1]):g.moveTo(q2[0],q2[1]);});g.stroke();}g.fillStyle=rgba(o.trim||'#d8a640',.9);for(let i=1;i<6;i++){const q=S(cn(lp(px0,px1,i/6),by+.14,sn*Zp));g.beginPath();g.arc(q[0],q[1],sc(.03),0,TAU);g.fill();}}});
    const wall=w=>{const [a,b]=w.pts,f=facing(w),cc=mixh('#6e4626','#000000',f>0?0:.38),q=[S(cn(a[0],by,a[1])),S(cn(b[0],by,b[1])),S(cn(b[0],by-h,b[1])),S(cn(a[0],by-h,a[1]))];
      const L=Math.hypot(b[0]-a[0],b[1]-a[1]),nm=Math.max(2,Math.round(L/.24)),mer=[];for(let j=0;j<nm;j++){const u0=(j+.18)/nm,u1=(j+.82)/nm,m0=[lp(a[0],b[0],u0),lp(a[1],b[1],u0)],m1=[lp(a[0],b[0],u1),lp(a[1],b[1],u1)];mer.push([S(cn(m0[0],by-h+.01,m0[1])),S(cn(m1[0],by-h+.01,m1[1])),S(cn(m1[0],by-h-T5.mh,m1[1])),S(cn(m0[0],by-h-T5.mh,m0[1]))]);}
      formMerge(c,[q,...mer],cc,Object.assign({},WL,{post:g=>{g.strokeStyle=rgba('#000000',.28);g.lineWidth=sc(.01);for(let j=1;j<5;j++){const u=j/5,p=S(cn(a[0],by-h*u,a[1])),p2=S(cn(b[0],by-h*u,b[1]));g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(p2[0],p2[1]);g.stroke();}
        g.strokeStyle='#b88a3c';g.lineWidth=sc(.04);for(const hu of [.08,.9]){const p=S(cn(a[0],by-h*hu,a[1])),p2=S(cn(b[0],by-h*hu,b[1]));g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(p2[0],p2[1]);g.stroke();}}}));
      // щиты на каждой стене к нам: по боку три, на торце два
      if(f>.15){const ns=w.n[1]!==0?3:2,cosv=Math.max(.25,Math.abs(f));for(let j=0;j<ns;j++){const u=(j+.5)/ns,m=[lp(a[0],b[0],u),lp(a[1],b[1],u)],sp=S(cn(m[0]+w.n[0]*.03,by-h*.5,m[1]+w.n[1]*.03)),rx=sc(.19)*cosv,ry=sc(.19);
        fl(c,pE(sp[0],sp[1],rx,ry),'#9a6a2a',{d:.4,h:.3,i:.2,r:.4,ib:sc(.02),id:sc(.01),rb:sc(.01),rd:sc(.008)});c.fillStyle=rgba('#7a1622',.9);c.beginPath();c.ellipse(sp[0],sp[1],rx*.62,ry*.62,0,0,TAU);c.fill();c.fillStyle='#e0b25a';c.beginPath();c.ellipse(sp[0],sp[1],rx*.2,ry*.2,0,0,TAU);c.fill();}}};
    for(const w of walls)if(facing(w)<=0)wall(w);
    const n=o.men??2;for(let i=0;i<n;i++){const u=(i+.5)/n,mx=lp(X0+.36,X1-.3,u),mz=(i%2?-.15:.15),g=pr(cn(mx,by-.02,mz));man5(c,g[0],g[1],k*.95,yaw+(i%2?.2:-.15),p5stand({st:.06,handR:[.22,-1.25,.15],elbR:[-.3,.5,.6]}),i%2?COS5.mac:COS5.gen,{t,ph:i+3,noShadow:1,weapon:{type:'spear',hand:'R',dir:[.18+.06*i+trl*2,-1,0],l:2.6}});}
    for(const w of walls)if(facing(w)>0)wall(w);};
  // ремни башни: подпруга под животом и нагрудный вокруг груди; рисуются только части к нам (нормаль смотрит на камеру)
  const strapGeo=()=>{const out=[],W=sc(.13),Zp=T5.Z+.07,nd=n=>-n[0]*Math.sin(yaw)+n[2]*Math.cos(yaw);
    const runs=(pts,ns)=>{const R=[];let cur=[];for(let i=0;i<pts.length;i++){if(nd(ns[i])>.12)cur.push(pts[i]);else if(cur.length){R.push(cur);cur=[];}}if(cur.length)R.push(cur);return R.filter(r=>r.length>1);};
    const band=run=>{const Q=run.map(S),Lf=[],Rt=[];for(let i=0;i<Q.length;i++){const a=Q[Math.max(0,i-1)],b=Q[Math.min(Q.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l*W/2,ny=dx/l*W/2;Lf.push([Q[i][0]+nx,Q[i][1]+ny]);Rt.push([Q[i][0]-nx,Q[i][1]-ny]);}return [...Lf,...Rt.reverse()];};
    // подпруга: кольцо по поверхности от края подкладки через живот к другому краю
    {const gx=-.04,[,,,hw]=tabCR(EBODY5,gx),a0=-Math.acos(cl(Zp/(hw+.04),0,.98)),pts=[],ns=[];      for(let i=0;i<=30;i++){const a=lp(a0,Math.PI-a0,i/30);pts.push(surf(gx,a,.04));ns.push([0,Math.sin(a),Math.cos(a)]);}
      for(const r of runs(pts,ns))out.push({band:band(r),pts:r,buck:r[Math.floor(r.length*.4)]});}
    // нагрудный: от переднего края подкладки по плечу вниз-вперёд, поперёк груди, на другую сторону
    {const pts=[],ns=[],sideRun=sd=>{const q=[],m=[];for(let i=0;i<=8;i++){const u=i/8,bx=lp(T5.X1+.04,.98,u),[,,,hw]=tabCR(EBODY5,bx),a0=-Math.acos(cl(Zp/(hw+.04),0,.98)),a=lp(a0,.12,ss(0,1,u));const p=surf(bx,sd>0?a:Math.PI-a,.04);q.push(p);m.push([.25*u,Math.sin(a),sd*Math.cos(a)]);}return [q,m];};
      const [q1,m1]=sideRun(1),[q2,m2]=sideRun(-1),[,tpF,btF,hwF]=tabCR(EBODY5,1.0),yF=(tpF+btF)/2+(btF-tpF)/2*Math.sin(.12),zF=Math.abs(q1[q1.length-1][2]-J.cen[2]);
      const front=[],fn=[];for(let j=1;j<10;j++){const th=j/10*Math.PI;front.push(J.at(1.0+.13*Math.sin(th),yF,zF*Math.cos(th)));fn.push([Math.sin(th),0,Math.cos(th)]);}
      pts.push(...q1,...front,...q2.slice().reverse());ns.push(...m1,...fn,...m2.slice().reverse());
      for(const r of runs(pts,ns))out.push({band:band(r),pts:r,buck:r.length>4?r[Math.min(r.length-1,3)]:null});}
    return out;};
  // ---- сборка ----
  const towerFirst=o.tower&&pr(HC)[2]>pr(J.at(-.1,-2.9,0))[2]+.15;
  const G={};for(const n in legs)G[n]=legGeo(legs[n]);const farN=Object.keys(G).filter(n=>G[n].z<0),nearN=Object.keys(G).filter(n=>G[n].z>=0);
  if(!o.noShadow){const g=pr([J.cen[0],0,0]);gsh(c,g[0],y,sc(1.55),sc(.22),.5);}
  if(towerFirst)drawTower();
  const dkc=mixh(col,'#000000',.3);if(farN.length)formMerge(c,farN.flatMap(n=>G[n].polys),dkc,Object.assign({},LF,{r:.28,regions:[{polys:farN.flatMap(n=>G[n].nails),col:mixh('#d8ccb4','#000000',.35)}]}));
  const bodyP=ringHulls(pr,bodyRings()),headP=headPolys(),[TP,TR]=trunkPts(),trunkP=capsHulls(TP.map(S),TR.map(sc)),tusks=[-1,1].map(tuskGeo),ears=[-1,1].map(earGeo),TL=tailGeo();
  const caps=o.cap===false?[]:[-1,1].map(capGeo),PL=o.plate!==false?plateGeo():null;
  const zc=pr(J.cen)[2],zh=pr(HC)[2],ztr=zOf(TP),faceOn=-side>-.25,capC=o.cap||'#7a1622',earC=mixh(col,'#7a5a52',.2);
  const parts=[{polys:bodyP,col,z:zc},{polys:headP,col,z:zh},{polys:trunkP,col,z:ztr+.05},{polys:TL.polys,col:mixh(col,'#000000',.12),z:TL.z},{polys:[TL.tuft],col:'#1a1412',z:TL.z+.01}];
  for(const E of ears)parts.push({polys:E.polys,col:earC,z:E.z});
  for(const T of tusks){parts.push({polys:T.polys,col:'#e6dac0',z:T.z+.02});parts.push({polys:T.tip,col:'#b8863a',z:T.z+.021});}
  for(const C2 of caps)parts.push({polys:[C2.poly],col:capC,z:C2.z});
  const STR=o.tower?strapGeo():[],capZ=caps.length?Math.max(...caps.map(C2=>C2.z)):-9;for(const st of STR)parts.push({polys:[st.band],col:'#4e321c',z:Math.max(zOf(st.pts),capZ)+.012});
  for(const n of nearN){parts.push({polys:G[n].polys,col,z:G[n].z+.06});parts.push({polys:G[n].nails,col:'#d8ccb4',z:G[n].z+.061});}
  if(PL&&faceOn)parts.push({polys:[PL.poly,PL.spike],col:'#a8742e',z:zh+.08});
  const regions=parts.sort((a,b)=>a.z-b.z),all=bodyP.concat(headP,trunkP,TL.polys,ears.flatMap(E=>E.polys),tusks.flatMap(T=>T.polys.concat(T.tip)),nearN.flatMap(n=>G[n].polys));
  const occl=[{polys:trunkP,excl:trunkP,onto:headP.concat(bodyP),a:.42,blur:sc(.06)/k},...nearN.map(n=>({polys:G[n].low,excl:G[n].polys,onto:bodyP,a:.4,blur:sc(.06)/k})),
    ...ears.filter(E=>E.z>zh-.3).map(E=>({polys:E.polys,onto:bodyP.concat(headP),a:.35,blur:sc(.07)/k}))];
  if(zh>zc+.3)occl.push({polys:headP.concat(trunkP),onto:bodyP,a:.45,blur:sc(.08)/k});
  formMerge(c,all,col,Object.assign({},LF,{regions,occl,
    paint:g=>{// складки кожи: мягкие тёмные линии на ногах, на боку за передней ногой, на хоботе, у глаза
      if(k<40)return;g.save();g.filter=`blur(${sc(.012)}px)`;g.lineCap='round';g.strokeStyle=rgba('#000000',.26);g.lineWidth=sc(.025);
      const ln=pts=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();};
      for(const x0 of [.52,.36,-.56]){const pts=[];for(let i=0;i<=6;i++){const a=lp(-.25,.95,i/6);pts.push(S(surf(x0+.03*Math.sin(i),near>0?a:Math.PI-a,0)));}ln(pts);}
      g.lineWidth=sc(.012);g.strokeStyle=rgba('#000000',.2);for(let i=2;i<TP.length*.7;i+=2){const a=S(TP[i]),b=S(TP[i+1]),dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,w=sc(TR[i])*1.05;g.beginPath();g.moveTo(a[0]-dy/l*w,a[1]+dx/l*w);g.quadraticCurveTo(a[0]+dx/l*sc(.03),a[1]+dy/l*sc(.03),a[0]+dy/l*w,a[1]-dx/l*w);g.stroke();}
      g.restore();
      // мягкий объём головы: тёмный низ щеки, светлее купола
      const q=S(hp(.18,.3,near*.3));g.fillStyle=RG(g,q[0],q[1],0,sc(.42),[[0,rgba('#000000',.18)],[1,rgba('#000000',0)]]);g.fillRect(q[0]-sc(.45),q[1]-sc(.45),sc(.9),sc(.9));},
    post:g=>{// попона: золотая кайма, ромбы, кисти; налобник: заклёпки; ухо: прожилки
      // пряжки на ремнях башни
      for(const st of STR){if(!st.buck)continue;const i=st.pts.indexOf(st.buck),a=S(st.pts[Math.max(0,i-1)]),b=S(st.pts[Math.min(st.pts.length-1,i+1)]),q=S(st.buck),ang=Math.atan2(b[1]-a[1],b[0]-a[0]);
        g.save();g.translate(q[0],q[1]);g.rotate(ang);const bw=sc(.11),bh=sc(.18);g.fillStyle='#c9963e';g.fillRect(-bw/2,-bh/2,bw,bh);g.fillStyle='#3e2614';g.fillRect(-bw/2+sc(.024),-bh/2+sc(.03),bw-sc(.048),bh-sc(.06));
        g.fillStyle='#e8c474';g.fillRect(-sc(.008),-bh/2+sc(.025),sc(.016),bh-sc(.05));g.restore();}
      for(const C2 of caps){if(C2.z<zc-.2||Math.abs(Math.cos(yaw))<.35)continue;const BS=C2.BS,TS=C2.TS;g.save();g.beginPath();C2.poly.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.clip();g.strokeStyle=o.trim||'#d8a640';g.lineJoin='round';g.lineWidth=sc(.06);g.beginPath();BS.forEach((p,i)=>{const q2=[lp(p[0],TS[i][0],.07),lp(p[1],TS[i][1],.07)];i?g.lineTo(q2[0],q2[1]):g.moveTo(q2[0],q2[1]);});g.stroke();
        g.lineWidth=sc(.018);g.beginPath();BS.forEach((p,i)=>{const q2=[lp(p[0],TS[i][0],.17),lp(p[1],TS[i][1],.17)];i?g.lineTo(q2[0],q2[1]):g.moveTo(q2[0],q2[1]);});g.stroke();
        if(k>40)for(let i=2;i<BS.length-2;i+=3){const p=[lp(BS[i][0],TS[i][0],.42),lp(BS[i][1],TS[i][1],.42)],s2=sc(.11);g.fillStyle=rgba(o.trim||'#d8a640',.85);g.beginPath();g.moveTo(p[0],p[1]-s2);g.lineTo(p[0]+s2*.7,p[1]);g.lineTo(p[0],p[1]+s2);g.lineTo(p[0]-s2*.7,p[1]);g.closePath();g.fill();}g.restore();
        for(let i=1;i<BS.length-1;i++){const p=BS[i],sw=(P.roll||0)*2.2+.05*Math.sin(t*3+i*.7),l=sc(.2),ex=p[0]+Math.sin(sw)*l,ey=p[1]+Math.cos(sw)*l;g.strokeStyle='#b8862e';g.lineWidth=sc(.012);g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(ex,ey);g.stroke();
          g.fillStyle='#d8a640';g.beginPath();g.ellipse(ex,ey+sc(.04),sc(.03),sc(.06),sw,0,TAU);g.fill();}}
      if(PL&&faceOn){g.fillStyle=rgba('#ffe2a0',.7);for(const r of PL.riv){g.beginPath();g.arc(r[0],r[1],sc(.018),0,TAU);g.fill();}}
      if(k>50)for(const E of ears){if(E.z<zh-.25)continue;const q=E.q;g.strokeStyle=rgba('#000000',.2);g.lineWidth=sc(.012);g.lineCap='round';for(const [a,b] of [[1,7],[2,6],[3,5]]){g.beginPath();g.moveTo(q[9][0],q[9][1]);g.quadraticCurveTo(lp(q[a][0],q[b][0],.5),lp(q[a][1],q[b][1],.5),lp(q[a][0],q[9][0],.25),lp(q[a][1],q[9][1],.25));g.stroke();}}}}));
  // глаз в складках и рот — поверх, если голова к нам боком
  if(Math.abs(Math.cos(yaw))>.15&&zh>zc-.4){const m=S(hp(.42,.44,near*.18));c.fillStyle=rgba('#2a1a18',.85);c.beginPath();c.moveTo(m[0]-sc(.1)*near,m[1]-sc(.03));c.quadraticCurveTo(m[0],m[1]+sc(.06),m[0]+sc(.06)*near,m[1]-sc(.01));c.fill();
    const ey=S(hp(.36,-.1,near*.4)),ew=sc(.04),eh=sc(.022);c.save();c.translate(ey[0],ey[1]);c.strokeStyle=rgba('#000000',.28);c.lineWidth=sc(.01);for(let j=1;j<=3;j++){c.beginPath();c.ellipse(0,0,ew*(1.4+.5*j),eh*(1.5+.7*j),near>0?-.2:.2,Math.PI*1.1,Math.PI*1.9);c.stroke();}
    c.fillStyle='#160d0a';c.beginPath();c.ellipse(0,0,ew,eh,0,0,TAU);c.fill();c.fillStyle=rgba('#8a5a30',.6);c.beginPath();c.arc(ew*.15,0,eh*.6,0,TAU);c.fill();c.fillStyle=rgba('#ffffff',.35);c.beginPath();c.arc(ew*.35,-eh*.3,eh*.22,0,TAU);c.fill();
    c.strokeStyle=rgba('#000000',.9);c.lineWidth=sc(.012);c.beginPath();c.moveTo(-ew*1.2,eh*.2);c.quadraticCurveTo(0,-eh*1.8,ew*1.2,eh*.1);c.stroke();c.restore();}
  // пыль из-под ног
  if(o.dust)for(const n in legs){const L=legs[n];if(!(L.strike>=0&&L.strike<.7))continue;const a=L.strike/.7,q=S([L.foot[0],0,L.foot[2]]);c.save();for(let j=0;j<6;j++){const ang=Math.PI+j/5*Math.PI,r=sc(.12+.5*a),px=q[0]+Math.cos(ang)*r*(.8+.3*H1(j)),py=q[1]+Math.sin(ang)*r*.25-sc(.05+.25*a*H1(j+3));
    c.fillStyle=RG(c,px,py,0,sc(.14+.2*a),[[0,rgba('#c9a27a',.35*(1-a))],[1,rgba('#c9a27a',0)]]);c.fillRect(px-sc(.4),py-sc(.4),sc(.8),sc(.8));}c.restore();}
  if(!towerFirst)drawTower();
  return {J,pr,legs,back:J.at(-.1,-2.9,0),head:HC};}
