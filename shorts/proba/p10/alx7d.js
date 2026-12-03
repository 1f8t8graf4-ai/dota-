"use strict";
/* «Александр» v5 — конь (02.12; Андрей: «полигональный, глаза выпученные, намордник»; Gemini: «один плавный вороной конь, сухая морда,
   мощная шея, маленький тёмный глаз, тонкие ноги с выраженными суставами, тёплый контур от заката»).
   Тот же подход, что у людей: скелет в 3D (метры, y вниз, x — вперёд, z — правый бок), тело — объём по сечениям (корпус, шея,
   голова, ноги), поэтому один и тот же конь в профиль, в анфас и в три четверти. Аллюры — по ногам: шаг (четыре такта, кивок),
   галоп (спина сжимается и растягивается, фаза полёта), дыбы, спокойная стойка. Грива и хвост — ткань на физике (alx5a).
   horse5(c,x,y,k,yaw,P,o): x,y — точка на земле под серединой корпуса, k — пикселей на метр (холка 1,5 м), yaw как у man5. */
const HR5={elbow:[.55,-.84],stifle:[-.42,-1.0],fa:.39,fc:.3,fp:.14,ha:.5,hc:.36,hp:.14,legZ:.16,hoof:.075};
// корпус по длине: x (вперёд от середины), верх, низ, полуширина (y от земли, вверх — минус)
const HBODY5=[[.9,-1.17,-1.05,.1],[.88,-1.3,-.99,.19],[.82,-1.46,-.92,.25],[.66,-1.55,-.83,.285],[.5,-1.58,-.79,.28],[.3,-1.53,-.77,.3],[.1,-1.49,-.79,.31],
  [-.1,-1.48,-.82,.31],[-.3,-1.5,-.87,.3],[-.46,-1.53,-.93,.29],[-.6,-1.53,-1.0,.27],[-.72,-1.49,-1.06,.24],[-.82,-1.42,-1.1,.2],[-.89,-1.32,-1.12,.14],[-.93,-1.24,-1.14,.06]];
// плавная выборка из таблицы по первой колонке (убывает): Катмулл–Ром по строкам
function tabCR(T,x){let i=0;while(i<T.length-2&&x<T[i+1][0])i++;const a=T[Math.max(0,i-1)],b=T[i],c2=T[i+1],d=T[Math.min(T.length-1,i+2)],u=cl((x-b[0])/((c2[0]-b[0])||1e-9),0,1),u2=u*u,u3=u2*u,r=[x];
  for(let j=1;j<b.length;j++)r.push(.5*((2*b[j])+(-a[j]+c2[j])*u+(2*a[j]-5*b[j]+4*c2[j]-d[j])*u2+(-a[j]+3*b[j]-3*c2[j]+d[j])*u3));return r;}
const rot2=(p,a,o)=>{const c=Math.cos(a),s=Math.sin(a),x=p[0]-o[0],y=p[1]-o[1];return [o[0]+x*c+y*s,o[1]-x*s+y*c,p[2]];};
/* объём для формы из многих кусков (объединение выпуклых многоугольников): заливка и свет как у shp, а внутренняя тень
   и кромка света — по общему контуру (маска наружной области картинкой), без швов между кусками */
let SHPU_M=null;
function polysPath(polys){const P=new Path2D();let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const q of polys){if(!q||q.length<3)continue;P.moveTo(q[0][0],q[0][1]);
    for(let i=1;i<q.length;i++)P.lineTo(q[i][0],q[i][1]);P.closePath();for(const p of q){if(p[0]<x0)x0=p[0];if(p[1]<y0)y0=p[1];if(p[0]>x1)x1=p[0];if(p[1]>y1)y1=p[1];}}P.b=[x0,y0,x1,y1];return P;}
function shpU(c,P,col,o={}){if(Array.isArray(P))P=polysPath(P);shp(c,P,col,Object.assign({},o,{i:0,r:0}));const iA=o.i??.3,rA=o.r??.42;if(!(iA>0||rA>0)||o.flat)return P;
  const b=P.b,[,,k]=ldir(c),ib=o.ib??12,id=o.id??7,rb=o.rb??4,rd=o.rd??3.5,m=Math.max(ib+id,rb+rd)*2+4,ux=b[0]-m,uy=b[1]-m,uw=b[2]-b[0]+2*m,uh=b[3]-b[1]+2*m;
  if(!(uw>0&&uh>0)||uw*k>4000||uh*k>4000)return P;
  if(!SHPU_M)SHPU_M=document.createElement('canvas');const M=SHPU_M;M.width=Math.ceil(uw*k)+2;M.height=Math.ceil(uh*k)+2;const g=M.getContext('2d');
  g.setTransform(k,0,0,k,-ux*k,-uy*k);g.fillStyle='#fff';g.fillRect(ux,uy,uw,uh);g.globalCompositeOperation='destination-out';g.fill(P);g.globalCompositeOperation='source-over';
  c.save();c.clip(P);
  if(iA>0){c.shadowColor=rgba(o.ic||LT.sh,iA);c.shadowBlur=ib*k;c.shadowOffsetX=LT.x*id*k;c.shadowOffsetY=LT.y*id*k;c.drawImage(M,ux,uy,M.width/k,M.height/k);}
  if(rA>0){const rc=o.rc||LT.col;c.shadowColor=rgba(rc,rA);c.shadowBlur=rb*k;c.shadowOffsetX=-LT.x*rd*k;c.shadowOffsetY=-LT.y*rd*k;c.drawImage(M,ux,uy,M.width/k,M.height/k);}
  c.restore();return P;}
// кольца сечений → выпуклые оболочки соседних пар (их объединение — верный силуэт трубы с любой стороны)
function ringHulls(pr,rings){const Q=rings.map(rg=>rg.map(p=>{const q=pr(p);return [q[0],q[1]];})),out=[];for(let i=0;i<Q.length-1;i++)out.push(hull2(Q[i].concat(Q[i+1],Q[Math.min(Q.length-1,i+2)])));return out;}
// плавная кривая через точки (Катмулл–Ром), n — шагов на отрезок
function crS(P,n=6){if(P.length<3)return P;const out=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c2=P[i+1],d=P[Math.min(P.length-1,i+2)];for(let j=0;j<n;j++){const u=j/n,u2=u*u,u3=u2*u;
    out.push([0,1].map(q=>.5*(2*b[q]+(-a[q]+c2[q])*u+(2*a[q]-5*b[q]+4*c2[q]-d[q])*u2+(-a[q]+3*b[q]-3*c2[q]+d[q])*u3)));}}out.push(P[P.length-1]);return out;}
// цепочка кружков (нога, хвост) → выпуклые оболочки соседних пар
function circ5(p,r,n=14){const q=[];for(let i=0;i<n;i++){const a=i/n*TAU;q.push([p[0]+Math.cos(a)*r,p[1]+Math.sin(a)*r]);}return q;}
function capsHulls(P,R){const out=[];for(let i=0;i<P.length-1;i++)out.push(hull2(circ5(P[i],R[i]).concat(circ5(P[i+1],R[i+1]))));return out;}

/* ---------- позы и аллюры ---------- */
// P: root (сдвиг корпуса), pitch (+ — перёд вверх), flex (+ — спина горбом), neck (+ — шея выше), head (+ — нос вперёд), ears, legs {LF,RF,LH,RH}:{h:[x,y], fold}
function hpStand(o={}){return {root:[0,0,0],pitch:0,flex:0,neck:o.neck??0,head:o.head??0,ears:o.ears??0,mouth:0,
  legs:{LF:{h:[.6,0],fold:0},RF:{h:[.55,0],fold:0},LH:{h:[-.75,0],fold:0},RH:{h:[-.7,0],fold:0}}};}
function hpWalk(t,o={}){const T=o.T||1.15,v=o.v??1.6,ph=(t/T)%1,str=v*T/2,P=hpStand(o);
  // латеральный шаг: ЛЗ 0, ЛП .25, ПЗ .5, ПП .75; опора 62 %
  const leg=(off,base,lift)=>{const u=((ph-off)%1+1)%1,stance=.62;if(u<stance){const k=u/stance;return {h:[base+lp(str/2,-str/2,k),0],fold:0};}
    const k=(u-stance)/(1-stance),e=k*k*(3-2*k);return {h:[base+lp(-str/2,str/2,e),-lift*Math.sin(Math.PI*k)],fold:Math.sin(Math.PI*k)};};
  P.legs={LH:leg(0,-.73,.14),LF:leg(.25,.58,.18),RH:leg(.5,-.7,.14),RF:leg(.75,.55,.18)};
  P.root=[0,-.012*Math.cos(TAU*ph*2),0];P.neck=(o.neck??0)+.05*Math.cos(TAU*ph*2);P.head=(o.head??0)+.04*Math.cos(TAU*ph*2+.6);return P;}
function hpGallop(t,o={}){o=Object.assign({head:.06},o);const T=o.T||.42,ph=(t/T)%1,P=hpStand(o),reach=o.reach??.55;
  // переходный галоп: ЛЗ .0, ПЗ .1, ЛП .32, ПП .42; опора 24 %; полёт около .55–.9
  const leg=(off,base,fore)=>{const u=((ph-off)%1+1)%1,st=.24;if(u<st){const k=u/st;return {h:[base+lp(reach*.6,-reach*.6,k),0],fold:0};}
    const k=(u-st)/(1-st),e=k*k*(3-2*k),lift=fore?.42:.3;return {h:[base+lp(-reach*.6,reach*.75,e)+(fore?.1*Math.sin(Math.PI*k):-.05*Math.sin(Math.PI*k)),-lift*Math.sin(Math.PI*Math.min(1,k*1.15))],fold:Math.sin(Math.PI*Math.min(1,k*1.1))*(fore?1:.8)};};
  P.legs={LH:leg(0,-.66,0),RH:leg(.1,-.62,0),LF:leg(.32,.6,1),RF:leg(.42,.57,1)};
  const sp=Math.sin(TAU*(ph-.15));P.flex=.09*sp;P.pitch=.06*Math.sin(TAU*(ph-.35));P.root=[0,-.06-.07*Math.max(0,Math.sin(TAU*(ph-.55))),0];
  P.neck=(o.neck??-.05)+.12*Math.sin(TAU*(ph-.25));P.head=(o.head??.15)+.08*Math.sin(TAU*(ph-.1));P.ears=-.4;return P;}
function hpRear(u,o={}){const e=ss(0,1,u),P=hpStand(o);P.pitch=lp(0,.92,e);P.flex=lp(0,-.08,e);P.root=[lp(0,-.28,e),lp(0,-.12,e),0];
  P.legs.LH={h:[lp(-.75,-.46,e),0],fold:0};P.legs.RH={h:[lp(-.7,-.34,e),0],fold:0};
  P.legs.LF={h:[lp(.5,.62,e),lp(0,-.98,e)],fold:lp(0,1,e),fx:1};P.legs.RF={h:[lp(.46,.72,e),lp(0,-.82,e)],fold:lp(0,.9,e),fx:1};
  P.neck=lp(0,.25,e);P.head=lp(0,-.35,e);P.ears=lp(0,-.8,e);P.mouth=e*.4;return P;}

/* ---------- скелет коня: поза → точки (локально) ---------- */
function hrig5(P){const R=P.root||[0,0,0],J={};const cen=[R[0],-1.15+R[1],R[2]],pf=(P.pitch||0)+(P.flex||0)/2,pb=(P.pitch||0)-(P.flex||0)/2;
  J.cen=cen;J.pf=pf;J.pb=pb;J.ang=x=>lp(pb,pf,ss(-.55,.55,x));J.at=(x,y,z)=>{const p=[cen[0]+x,y+(R[1]||0),cen[2]+(z||0)];return rot2(p,J.ang(x),cen);};
  J.elbow=s=>J.at(HR5.elbow[0],HR5.elbow[1],s*HR5.legZ);J.stifle=s=>J.at(HR5.stifle[0],HR5.stifle[1],s*HR5.legZ);
  return J;}
// нога: от локтя/колена-сустава до копыта; IK в плоскости ноги
function hleg5(J,P,name){const fore=name[1]==='F',sd=name[0]==='L'?-1:1,L=P.legs[name],top=fore?J.elbow(sd):J.stifle(sd),fold=L.fold||0;
  const hoof=[L.h[0]+(P.root?P.root[0]:0)*.3,L.h[1],sd*HR5.legZ],pl=fore?HR5.fp:HR5.hp,pa=.62-(fore?(L.fx?2.4:1.9):1.6)*fold;
  const fet=[hoof[0]-Math.sin(pa)*pl,hoof[1]-Math.cos(pa)*pl-.02,hoof[2]],mid=ik2L(top,fet,fore?HR5.fa:HR5.ha,fore?HR5.fc:HR5.hc,fore?1:-1);
  return {top,mid,fet,hoof,fore,sd,fold};}
function ik2L(a,t,l1,l2,poleX){let dx=t[0]-a[0],dy=t[1]-a[1],d=Math.hypot(dx,dy);const mx=(l1+l2)*.998;if(d>mx){dx*=mx/d;dy*=mx/d;d=mx;}
  const th=Math.atan2(dy,dx),al=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)),an=th+al*(poleX>0?-1:1);return [a[0]+Math.cos(an)*l1,a[1]+Math.sin(an)*l1,a[2]];}

/* ---------- конь: цельная форма ----------
   Корпус, шея, голова, уши, бёдра, плечи, ближние ноги, хвост и грива — одна форма (formMerge): одна заливка, один свет,
   одна кромка по внешнему контуру; копыта, грива, хвост, звезда на лбу — цветные зоны внутри; перекрытия — мягкой тенью.
   Дальние ноги — своя цельная форма, темнее, за корпусом. Буцефал — вороной со звездой на лбу. */
// o: col (масть), mid (тёплый полутон мышц), hair, star, rim, blanket, noTack, reins, eyeShut, speed, t
function horse5(c,x,y,k,yaw,P,o={}){const J=hrig5(P),pr=prj5(x,y,k,yaw),col=o.col||'#2a2023',mid=o.mid||'#5a3a2a',hair=o.hair||'#141012',hoofC=o.hoof||'#3a3029',t=o.t||0;
  const sc=v=>Math.max(.5,v*k),S=p=>{const q=pr(p);return [q[0],q[1]];},zOf=pts=>pts.reduce((a,p)=>a+pr(p)[2],0)/pts.length,near=Math.cos(yaw)>=0?1:-1,spd=cl((o.speed||0)/10,0,1);
  const LF={d:.42,h:.24,v:.16,i:.26,r:.42,ib:sc(.07),id:sc(.035),rb:sc(.02),rd:sc(.014)};
  // корпус: сечение — яйцо (снизу у́же, сверху спина плоская)
  const ringOut=(cx,top,bot,hw)=>{const cy=(top+bot)/2,hh=(bot-top)/2,q=[];for(let i=0;i<24;i++){const a=i/24*TAU,sa=Math.sin(a),ca=Math.cos(a);q.push(J.at(cx,cy+hh*sa,hw*ca*(sa>0?1-.2*sa*sa:1-.05*sa*sa)));}return q;};
  const bodyRings=()=>{const R=[];for(let i=0;i<=46;i++){const [bx,tp,bt,hw]=tabCR(HBODY5,lp(.92,-.91,i/46));R.push(ringOut(bx,tp,bt,hw));}return R;};
  // голова крупнее: ось, затылок, сечения
  const ha=-1.02+(P.head||0)+(P.pitch||0)*.6,dir=[Math.cos(ha),-Math.sin(ha)],hl=.65,pl=J.at(1.28+(P.head||0)*.04-(P.neck||0)*.18,-1.95-(P.neck||0)*.42,0);
  const H=(u,dd,zz)=>[pl[0]+dir[0]*u*hl-dir[1]*dd,pl[1]+dir[1]*u*hl+dir[0]*dd,zz];
  const HS=[[0,.075,.1,.085],[.1,.09,.152,.102],[.2,.088,.158,.106],[.31,.081,.135,.097],[.44,.073,.11,.087],[.6,.067,.094,.079],[.78,.064,.09,.075],[.9,.063,.088,.072],[.97,.056,.08,.064],[1.02,.038,.058,.046],[1.05,.012,.022,.016]];// v7: морда к носу скругляется, без «бруска»
  const hsAt=u=>{let a=HS[0],b=HS[1];for(let i=1;i<HS.length;i++)if(u<=HS[i][0]){a=HS[i-1];b=HS[i];break;}const f=ss(0,1,(u-a[0])/((b[0]-a[0])||1));return [lp(a[1],b[1],f),lp(a[2],b[2],f),lp(a[3],b[3],f)];};
  const headRings=()=>{const R=[];for(let i=0;i<=32;i++){const u=i/32*1.05,[dT,dB,w]=hsAt(u),rg=[];for(let j=0;j<20;j++){const an=j/20*TAU,sa=Math.sin(an),d=sa<0?dT*sa:dB*sa;rg.push(H(u,d,w*Math.cos(an)*(sa<0?1-.2*sa*sa:1)));}R.push(rg);}return R;};
  // шея — между гребнем (холка → затылок, дугой) и горлом (грудь → ганаши)
  const bz3=(a,b,c3,d,u)=>{const v=1-u;return [v*v*v*a[0]+3*v*v*u*b[0]+3*v*u*u*c3[0]+u*u*u*d[0],v*v*v*a[1]+3*v*v*u*b[1]+3*v*u*u*c3[1]+u*u*u*d[1]];};
  const nk=P.neck||0,W0=J.at(.36,-1.58,0),W1=J.at(.66,-1.72-nk*.1,0),T3=H(.02,-.07,0),W2=[lp(W1[0],T3[0],.55)-.03,lp(W1[1],T3[1],.55)-.1];
  const C0=J.at(.95,-1.12,0),C1=J.at(1.07,-1.38-nk*.1,0),B3=H(.24,.135,0),C2=[lp(C1[0],B3[0],.5)-.01,lp(C1[1],B3[1],.5)+.02];
  const crest=u=>bz3(W0,W1,W2,T3,u),throat=u=>bz3(C0,C1,C2,B3,u);
  const neckRings=()=>{const R=[];for(let i=0;i<=20;i++){const u=i/20,T=crest(u),B=throat(u),m=[(T[0]+B[0])/2,(T[1]+B[1])/2],hl2=Math.hypot(B[0]-T[0],B[1]-T[1])/2,ex=(B[0]-T[0])/(2*hl2||1),ey=(B[1]-T[1])/(2*hl2||1),w=lp(.25,.1,Math.pow(u,.8)),rg=[];
      for(let j=0;j<20;j++){const a=j/20*TAU,sa=Math.sin(a),ca=Math.cos(a),ww=w*ca*(sa<0?1-.25*sa*sa:1);rg.push([m[0]+ex*hl2*sa,m[1]+ey*hl2*sa,ww]);}R.push(rg);}return R;};
  // ноги: цепочки кругов, без отдельных шарниров — суставы только утолщением в общей форме
  const legs={};for(const n of ['LF','RF','LH','RH'])legs[n]=hleg5(J,P,n);
  const legGeo=L=>{const P2=[],R2=[],add=(p,r)=>{P2.push(S(p));R2.push(sc(r));},fore=L.fore,up=[L.top[0],L.top[1]-.08,L.top[2]];
    const run=(a,b,n,r0,r1,bul)=>{for(let i=1;i<=n;i++){const u=i/n;add([lp(a[0],b[0],u)+(bul?bul(u):0),lp(a[1],b[1],u),lp(a[2],b[2],u)],lp(r0,r1,u));}};
    add(up,fore?.12:.14);
    if(fore){run(up,L.mid,7,.12,.056,u=>.03*Math.sin(Math.PI*Math.min(1,u*1.2)));run(L.mid,L.fet,5,.047,.042);run(L.fet,L.hoof,3,.05,.042);}
    else{run(up,L.mid,7,.14,.06,u=>-.04*Math.sin(Math.PI*Math.min(1,u*1.1)));run(L.mid,L.fet,5,.05,.042);run(L.fet,L.hoof,3,.05,.042);}
    const out=capsHulls(P2,R2);
    if(!fore){const a=L.mid,bk=[a[0]-.065,a[1]-.035,a[2]];out.push(hull2(circ5(S(a),sc(.055)).concat(circ5(S(bk),sc(.03)))));}
    out.push(circ5(S(L.fet),sc(.05)));
    const hc=[L.hoof[0]+.012,L.hoof[1]-HR5.hoof,L.hoof[2]],hb=[L.hoof[0]+.022,L.hoof[1],L.hoof[2]],ring=(p,r,rz)=>{const q=[];for(let i=0;i<12;i++){const a=i/12*TAU;q.push(S([p[0]+Math.cos(a)*r,p[1],p[2]+Math.sin(a)*rz]));}return q;};
    const hoof=hull2(ring(hc,.048,.045).concat(ring(hb,.064,.058)));
    // нижняя часть ноги (от середины предплечья/голени) — отбрасывает мягкую тень, если лежит поверх груди или живота
    const cut=Math.round(P2.length*.32),low=capsHulls(P2.slice(cut),R2.slice(cut)).concat([hoof]);
    return {polys:out.concat([hoof]),hoof,low,z:zOf([L.top,L.mid,L.hoof])};};
  // бёдра и плечи — объёмы в общей форме, ноги вырастают из них
  const masses=()=>{const out=[];for(const sd of [-1,1]){const h=legs[sd<0?'LH':'RH'],f=legs[sd<0?'LF':'RF'];
      const g=[lp(h.top[0],h.mid[0],.62)-.02,lp(h.top[1],h.mid[1],.62),sd*.15],g1=[lp(h.top[0],h.mid[0],.25)-.1,lp(h.top[1],h.mid[1],.25)-.05,sd*.17],fa=[lp(f.top[0],f.mid[0],.24),lp(f.top[1],f.mid[1],.24),sd*.17];
      out.push(...capsHulls([S(J.at(-.58,-1.32,sd*.15)),S(J.at(-.78,-1.2,sd*.16)),S(g1),S(g)],[sc(.22),sc(.17),sc(.13),sc(.078)]));
      out.push(...capsHulls([S(J.at(-.5,-1.2,sd*.16)),S(J.at(h.top[0]-J.cen[0]+.02,h.top[1]+.04,sd*.17)),S([lp(h.top[0],h.mid[0],.5),lp(h.top[1],h.mid[1],.5),sd*.15])],[sc(.19),sc(.12),sc(.085)]));
      out.push(...capsHulls([S(J.at(.66,-1.32,sd*.15)),S(J.at(f.top[0]-J.cen[0]+.03,f.top[1]-.05,sd*.17)),S(fa)],[sc(.18),sc(.125),sc(.1)]));}return out;};
  // хвост: репица из крупа, пряди веером; на скаку струится назад
  const tailGeo=()=>{const sw=Math.sin(t*(2.6+6*spd))*(.035+.05*spd)+(P.flex||0)*.5,locks=[],strands=[],dk=u=>J.at(-.85-.11*u-.1*spd*u,-1.39+.26*u*(1-.6*spd),0);
    for(let j=0;j<9;j++){const f=(j-4)/4,ph=t*3.1+j*.9,pts=[],rad=[];for(let i=0;i<=10;i++){const u=i/10,d0=dk(Math.min(1,.15+u*.4)),fl2=spd*(.55*u+.12*Math.sin(t*14+j+u*6)*u),bx=d0[0]-J.cen[0]-.08*u-fl2+sw*u*u+.1*f*(1-.6*spd)*Math.sin(Math.PI*Math.min(1,u*.9))+.025*Math.sin(ph+u*3)*u,
        by=lp(-1.36,-.6+.06*Math.abs(f),u)+.04*Math.sin(u*2)-spd*.62*u*(1-.25*u)+spd*(.05*Math.sin(t*11+j*1.7+u*5)+.07*f)*u;pts.push(S(J.at(bx,by,f*.08*u)));rad.push(sc(lp(.052,.016+.012*spd,Math.pow(u,1.4))*(1-.25*Math.abs(f))));}
      locks.push(...capsHulls(pts,rad));if(j%2===1)strands.push(pts);}
    const dock=[],dr=[];for(let i=0;i<=5;i++){const u=i/5;dock.push(S(dk(u*.55)));dr.push(sc(lp(.05,.042,u)));}return {polys:locks.concat(capsHulls(dock,dr)),strands};};
  // грива по гребню, чёлка, уши
  const maneGeo=()=>{const top=[],bot=[];for(let i=0;i<=14;i++){const u=lp(.04,.98,i/14),T=crest(u),B=throat(u),l=Math.hypot(B[0]-T[0],B[1]-T[1])||1,e=[(B[0]-T[0])/l,(B[1]-T[1])/l],
      th=lp(.08,.055,u)*ss(0,.18,u-.02)*(1+.25*Math.sin(i*2.3+t*(2+10*spd)))*(1+.5*spd),lift=ss(0,.18,u-.02);top.push(S([T[0]-e[0]*.028*lift,T[1]-e[1]*.028*lift,0]));bot.push(S([T[0]+e[0]*th,T[1]+e[1]*th,near*.07]));}
    return {poly:[...top,...bot.slice().reverse()],top,bot};};
  const earGeo=()=>[-1,1].map(sd=>{const eb=H(-.01,-.07,sd*.058),ea=(P.ears||0),tip=[eb[0]+.03*dir[0]-.05*ea,eb[1]-.18+.06*Math.abs(ea),eb[2]+sd*.02],b=S(eb),tp=S(tip),w2=sc(.036);
    return [[b[0]-w2,b[1]],[lp(b[0],tp[0],.45)-w2*.95,lp(b[1],tp[1],.45)],[tp[0],tp[1]],[lp(b[0],tp[0],.45)+w2*.95,lp(b[1],tp[1],.45)],[b[0]+w2,b[1]]];});
  const forelock=()=>{const a=S(H(-.02,-.08,0)),b=S(H(.21,-.09,near*.02)),w=sc(.042);return [[a[0]-w,a[1]],[a[0]+w,a[1]],[b[0]+w*.3,b[1]],[b[0]-w*.4,b[1]]];};
  // звезда на лбу (Буцефал): ромб на передней поверхности головы — в профиль не видна, в три четверти и анфас — видна
  const starPoly=()=>{const pt=(u,zz)=>{const [dT]=hsAt(u);return S(H(u,-dT*Math.sqrt(Math.max(0,1-(zz/.085)**2))-.003,zz));};return [pt(.15,0),pt(.25,.04),pt(.36,0),pt(.25,-.04)];};
  // ---- сборка ----
  const G={};for(const n in legs)G[n]=legGeo(legs[n]);
  const farN=Object.keys(G).filter(n=>G[n].z<0),nearN=Object.keys(G).filter(n=>G[n].z>=0);
  if(!o.noShadow){const g=pr([J.cen[0],0,0]);gsh(c,g[0],y,sc(.95),sc(.12),.42);}
  const TG=o.noTail?{polys:[],strands:[]}:tailGeo(),tailBack=pr(J.at(-.9,-1.2,0))[2]<pr(J.cen)[2]-.15;
  if(farN.length||(tailBack&&TG.polys.length)){const fp=farN.flatMap(n=>G[n].polys).concat(tailBack?TG.polys:[]);formMerge(c,fp,mixh(col,'#000000',.32),Object.assign({},LF,{r:.3,
    regions:[{polys:tailBack?TG.polys:[],col:mixh(hair,'#000000',.2)},{polys:farN.map(n=>G[n].polys).flat(),col:mixh(col,'#000000',.32)},{polys:farN.map(n=>G[n].hoof),col:mixh(hoofC,'#000000',.3)}]}));}
  const bodyP=ringHulls(pr,bodyRings()),neckP=ringHulls(pr,neckRings()),headP=ringHulls(pr,headRings()),earsP=earGeo(),massP=masses(),MG=maneGeo(),FL=forelock(),tailN=tailBack?[]:TG.polys;
  const legP=nearN.flatMap(n=>G[n].polys),hoofs=nearN.map(n=>G[n].hoof),trunk=bodyP.concat(neckP,massP);
  const zc=pr(J.cen)[2],zn=pr([...crest(.5),near*.05])[2],zh=pr(H(.45,0,0))[2],face=-dir[1]*Math.sin(yaw)+.0;
  const front=Math.abs(Math.cos(yaw))<.75;// голова видна поверх шеи/груди
  const occl=nearN.map(n=>({polys:G[n].low,excl:G[n].polys,onto:trunk.concat(headP),a:.45,blur:sc(.035)/k*1}));
  if(zh>zn-.02)occl.push({polys:headP.concat(earsP),onto:trunk,a:front?.5:.35,blur:sc(front?.05:.03)/k});
  const parts=[{polys:bodyP.concat(massP),col,z:zc},{polys:neckP,col,z:zn},{polys:[MG.poly],col:hair,z:zn+.02},{polys:headP.concat(earsP),col,z:zh},{polys:[FL],col:hair,z:zh+(face>-.05?.02:-.02)}];
  if(tailN.length)parts.push({polys:tailN,col:hair,z:pr(J.at(-.95,-1.1,0))[2]+.01});
  for(const n of nearN){parts.push({polys:G[n].polys,col,z:G[n].z+.05});parts.push({polys:[G[n].hoof],col:hoofC,z:G[n].z+.051});}
  if(o.star!==false&&face>.12)parts.push({polys:[starPoly()],col:o.star||'#ece4d8',z:zh+.03});
  const regions=parts.sort((a,b)=>a.z-b.z);
  const all=trunk.concat(headP,earsP,legP,tailN,[MG.poly,FL]);
  const P1=formMerge(c,all,col,Object.assign({},LF,{regions,occl,
    paint:(g)=>{// мягкие полутона: плечо, бедро, шея, щека, морда; ямка у ноздри
      const blob=(p,r,cc,a)=>{const q=S(p);g.fillStyle=RG(g,q[0],q[1],0,sc(r),[[0,rgba(cc,a)],[1,rgba(cc,0)]]);g.fillRect(q[0]-sc(r),q[1]-sc(r),sc(2*r),sc(2*r));};
      blob(J.at(.56,-1.24,near*.3),.42,mid,.3);blob(J.at(-.58,-1.26,near*.3),.46,mid,.3);blob(J.at(.02,-1.06,near*.3),.36,mid,.2);
      const nm=crest(.45),nt=throat(.45);blob([lp(nm[0],nt[0],.45),lp(nm[1],nt[1],.45),near*.16],.26,mid,.26);
      blob(H(.19,.07,near*.1),.12,mid,.35);blob(H(.93,.0,near*.06),.11,'#6a5a52',.55);blob(H(.93,.0,-near*.06),.09,'#6a5a52',.4);
      // мышечные ложбинки — мягкими тенями, без линий
      g.save();g.filter=`blur(${sc(.02)}px)`;g.lineCap='round';g.strokeStyle=rgba('#000000',.2);g.lineWidth=sc(.03);
      const ln=pts=>{const q=crS(pts.map(S),8);g.beginPath();q.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke();};
      ln([J.at(.6,-1.48,near*.28),J.at(.66,-1.26,near*.28),J.at(.53,-1.0,near*.28)]);ln([J.at(-.5,-1.46,near*.28),J.at(-.68,-1.28,near*.27),J.at(-.7,-1.06,near*.25)]);
      ln([H(.04,.03,near*.1),H(.2,-.02,near*.105),H(.36,.02,near*.09),H(.32,.12,near*.08)]);g.restore();},
    post:(g)=>{// волоски хвоста и пряди гривы — едва заметно
      if(k<60)return;g.lineCap='round';g.strokeStyle=rgba('#ffffff',.07);g.lineWidth=sc(.005);for(const st of (tailBack?[]:TG.strands)){g.beginPath();g.moveTo(st[2][0],st[2][1]);for(let i=3;i<st.length;i++)g.lineTo(st[i][0],st[i][1]);g.stroke();}
      g.strokeStyle=rgba('#000000',.35);g.lineWidth=sc(.006);for(let i=1;i<14;i+=2){const a=MG.top[14-i]||MG.top[0],b=MG.bot[i];g.beginPath();g.moveTo(lp(a[0],b[0],.2),lp(a[1],b[1],.2));g.lineTo(lp(a[0],b[0],.85),lp(a[1],b[1],.85));g.stroke();}}}));
  // глаза, ноздри, рот — на каждой видимой стороне головы (в анфас — оба)
  const headHid=zh<zc-.25;for(const sd of [-1,1]){const vis=sd*Math.cos(yaw);if(vis<-.32||headHid)continue;const fz=cl(vis+.45,.35,1);
    const ns=S(H(.95,-.005,sd*.055));c.fillStyle='#0a0606';c.beginPath();c.ellipse(ns[0],ns[1],sc(.022)*fz,sc(.013),Math.atan2(dir[1],dir[0])+.6*sd*near,0,TAU);c.fill();
    if(vis>.2){const mo=S(H(.93,.045+(P.mouth||0)*.03,sd*.05)),mo2=S(H(.78,.064,sd*.07));c.strokeStyle=rgba('#0a0606',.7);c.lineWidth=sc(.008);c.beginPath();c.moveTo(mo[0],mo[1]);c.lineTo(mo2[0],mo2[1]);c.stroke();}
    // глаз (03.12, Gemini: «сливается с вороной мордой»): миндаль чуть крупнее, тёплая радужка, тёплый блик, тонкий тёплый ободок века;
    // длинная ось — почти горизонтально (передний угол чуть ниже), а не вдоль всей головы
    const ey=S(H(.2,-.035,sd*.108)),ew=sc(.041)*fz,eh=sc(.021),ang=vis>.2?Math.atan2(dir[1]*.25,dir[0]):0;c.save();c.translate(ey[0],ey[1]);c.rotate(ang);
    c.fillStyle=rgba('#000000',.16);c.beginPath();c.ellipse(-ew*.1,-eh*.45,ew*1.45,eh*1.55,0,0,TAU);c.fill();
    const alm=new Path2D();alm.moveTo(-ew,eh*.05);alm.quadraticCurveTo(-ew*.1,-eh*1.35,ew,-eh*.05);alm.quadraticCurveTo(ew*.05,eh*1.05,-ew,eh*.05);
    if(!o.eyeShut){c.fillStyle='#140b08';c.fill(alm);c.save();c.clip(alm);c.fillStyle='#4f2f1a';c.beginPath();c.ellipse(ew*.08,-eh*.05,ew*.6,eh*.9,0,0,TAU);c.fill();
      c.fillStyle='#120806';c.beginPath();c.ellipse(ew*.1,-eh*.02,ew*.34,eh*.34,0,0,TAU);c.fill();c.restore();
      c.fillStyle=rgba('#ffd9a0',.72);c.beginPath();c.ellipse(ew*.4,-eh*.36,ew*.11,eh*.15,-.3,0,TAU);c.fill();
      c.strokeStyle=rgba('#9a6a46',.42);c.lineWidth=sc(.005);c.stroke(alm);}
    c.strokeStyle=rgba('#000000',.85);c.lineWidth=sc(.009);c.lineCap='round';c.beginPath();c.moveTo(-ew*1.12,eh*.12);c.quadraticCurveTo(-ew*.1,-eh*1.5,ew*1.15,-eh*.02);c.stroke();
    c.strokeStyle=rgba('#b07a52',.16);c.lineWidth=sc(.006);c.beginPath();c.moveTo(-ew*.6,-eh*1.35);c.quadraticCurveTo(0,-eh*2.0,ew*.8,-eh*1.1);c.stroke();c.restore();}
  // уздечка: тонкие ремни, бронзовое кольцо
  if(!o.noTack&&k>40&&!headHid){c.strokeStyle='#2a1810';c.lineWidth=sc(.016);c.lineCap='round';const ln=(a,b)=>{const p=S(a),q=S(b);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();};
    for(const sd of [-1,1]){if(sd*Math.cos(yaw)<-.3)continue;ln(H(.03,-.085,sd*.095),H(.03,.14,sd*.105));ln(H(.72,-.068,sd*.08),H(.72,.085,sd*.08));ln(H(.03,.14,sd*.105),H(.87,.07,sd*.074));}
    ln(H(.13,-.083,near*.105),H(.13,-.083,-near*.1));ln(H(.72,-.068,.08),H(.72,-.068,-.08));
    const ring=S(H(.89,.06,near*.075));fl(c,pE(ring[0],ring[1],sc(.022),sc(.022)),'#c99540',{d:.3,h:.4});
    if(o.reins){const r=S(o.reins);c.strokeStyle='#2a1810';c.lineWidth=sc(.014);c.beginPath();c.moveTo(ring[0],ring[1]);c.quadraticCurveTo(lp(ring[0],r[0],.5),Math.max(ring[1],r[1])+sc(.08),r[0],r[1]);c.stroke();}}
  if(o.blanket){const q=[J.at(.42,-1.56,near*.3),J.at(-.2,-1.5,near*.32),J.at(-.24,-1.02,near*.33),J.at(.36,-1.0,near*.32)].map(pr),bp=pS(q,.5);fl(c,bp,o.blanket,{d:.36,h:.2,ib:sc(.03),id:sc(.015)});c.strokeStyle=o.blanketTrim||'#d8b04a';c.lineWidth=sc(.025);c.stroke(bp);}
  return {J,pr,legs,path:P1,saddle:J.at(.05,-1.55,0),withers:J.at(.42,-1.58,0),bit:H(.9,.07,0)};}
