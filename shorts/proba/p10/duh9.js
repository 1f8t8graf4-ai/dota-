"use strict";
/* duh9 — Макс «как в игре» (04.12; Андрей: «прокачай того Макса максимально: подбирает купюру, садится, нормальная походка,
   руки сгибаются, пальцы, пропорции; руки у нас как палки; моделька со скелетом максимально подробным, будто AAA-игра»).
   Голова, шея, цвета костюма — принятый Макс duh8 (people12/anime-cel/src/duh8.js) без правок, грузится как в dl31duh.
   Всё остальное — заново:
   - скелет: таз → поясница → грудь → шея → голова, ключицы, плечо → локоть → запястье, бедро → колено → щиколотка → подушечка;
     кисть в 3D: пясть + 4 пальца по 3 фаланги + большой палец (3 сустава) — 16 костей на кисть, 51 кость на всё тело;
   - ноги и руки по точкам (IK), шаги по плану: стопа стоит на полу и не скользит, пятка → перекат → носок;
   - рукав и брючина — по настоящим размерам пиджака и брюк (в duh8 были на 25–30 % тоньше — «палки»),
     сустав — дуга снаружи и складка внутри, складки ткани по сгибу;
   - кадр: ночной офис, Макс идёт, видит купюру, садится на корточки, берёт её пальцами, смотрит, кладёт во внутренний карман,
     делает два шага назад и садится на стул.
   Стили: '-' — ролик; 'rig' — тот же ролик со скелетом поверх. t ≥ 11 — лист кистей. */
(()=>{
const STY=Q.get('style')||'-';
let D=null;
async function loadDuh(){
  const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  let b=src.slice(src.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));
  b=b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'');
  b='let G;'+b+';return {path,cel,fill,line,ell,inLocal,headSide,sideNeck,chair,walker,C,dark,hx,HS,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m}};';
  D=new Function('W','H',b)(W,H);
}
// ---------------- математика ----------------
const DG=Math.PI/180,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);};
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],mul:(a,k)=>[a[0]*k,a[1]*k],len:a=>Math.hypot(a[0],a[1]),
  nrm:a=>{const l=Math.hypot(a[0],a[1])||1;return[a[0]/l,a[1]/l];},rot:(a,t)=>{const c=Math.cos(t),s=Math.sin(t);return[a[0]*c-a[1]*s,a[0]*s+a[1]*c];},
  perp:a=>[-a[1],a[0]],cross:(a,b)=>a[0]*b[1]-a[1]*b[0],dot:(a,b)=>a[0]*b[0]+a[1]*b[1],lerp:(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k]};
const V3={add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],mul:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],
  dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],
  nrm:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l];},lerp:(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k],
  rot:(v,k,t)=>{const c=Math.cos(t),s=Math.sin(t),d=V3.dot(k,v),x=V3.cross(k,v);return[v[0]*c+x[0]*s+k[0]*d*(1-c),v[1]*c+x[1]*s+k[1]*d*(1-c),v[2]*c+x[2]*s+k[2]*d*(1-c)];}};
// кривая по ключам: монотонный кубический сплайн — скорость непрерывна, без «стоп-кадров» на каждом ключе
function trk(keys){const n=keys.length,T=keys.map(k=>k[0]),Y=keys.map(k=>k[1]),d=[],m=new Array(n).fill(0);
  for(let i=0;i<n-1;i++)d.push((Y[i+1]-Y[i])/Math.max(1e-6,T[i+1]-T[i]));
  for(let i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)m[i]=0;else{m[i]=(d[i-1]+d[i])/2;const lim=3*Math.min(Math.abs(d[i-1]),Math.abs(d[i]));if(Math.abs(m[i])>lim)m[i]=lim*Math.sign(m[i]);}}
  return t=>{if(t<=T[0])return Y[0];if(t>=T[n-1])return Y[n-1];let i=0;while(t>T[i+1])i++;const h=T[i+1]-T[i],u=(t-T[i])/h,u2=u*u,u3=u2*u;
    return(2*u3-3*u2+1)*Y[i]+(u3-2*u2+u)*h*m[i]+(-2*u3+3*u2)*Y[i+1]+(u3-u2)*h*m[i+1];};}
const softmin=(k,...v)=>{const m=Math.min(...v);let s=0;for(const x of v)s+=Math.exp(-(x-m)/k);return m-k*Math.log(s);};
function hexRGB(c){const m=/^#([0-9a-f]{6})$/i.exec(c);if(m){const n=parseInt(m[1],16);return[n>>16,n>>8&255,n&255];}const r=/rgba?\(([^)]+)\)/.exec(c);return r?r[1].split(',').slice(0,3).map(Number):[128,128,128];}
const mixc=(a,b,k)=>{const A=hexRGB(a),B=hexRGB(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')';};
const rgba=(c,a)=>'rgba('+hexRGB(c).join(',')+','+a+')';

// ---------------- пропорции (единица — высота головы; рост ≈ 7,6) ----------------
const LT=1.88,LS=1.82,AH=.25,AU=1.40,AF=1.13;   // бедро, голень, щиколотка над подошвой, плечо, предплечье
const HEELP=[.24,-.25],BALLX=-.38,BALLP=[-.38,-.25];
// покой (стоит прямо): тазобедренный сустав, поясница, грудь, основание шеи, подбородок (якорь головы duh8), «атлант» (ось кивка)
const R0=[0,3.95],R1=[.15,4.45],R2=[.12,5.2],R3=[.02,6.3],RH=[-.19,6.49],RA=[.10,6.80],RSH=[-.02,6.13];

// ---------------- план шагов (мир: x — вправо; Макс смотрит влево, вперёд = −x) ----------------
// у каждой постановки: x — где стоит щиколотка, когда стопа плоская; ts — касание; tl — отрыв; ty — как пришла: walk / small / back / slide
const FEET={
  n:{gy:0,hip:0,pl:[{x:9.0,ts:-2,tl:.62},{x:4.0,ts:1.10,tl:1.80},{x:.95,ts:2.22,tl:7.50},{x:2.05,ts:7.92,tl:9.15,ty:'back'},{x:1.25,ts:9.75,tl:99,ty:'slide'}]},
  f:{gy:.08,hip:.05,pl:[{x:11.5,ts:-2,tl:.12},{x:6.5,ts:.55,tl:1.22},{x:1.8,ts:1.68,tl:2.30},{x:1.3,ts:2.62,tl:7.02,ty:'small'},{x:2.3,ts:7.45,tl:9.2,ty:'back'},{x:1.48,ts:9.8,tl:99,ty:'slide'}]}};
// пятки отрываются в глубоком приседе (на подушечках)
const HLIFT={n:trk([[3.1,0],[3.6,22],[4.15,22],[4.6,0]]),f:trk([[3.1,0],[3.6,26],[4.15,26],[4.6,0]])};
function footT(x,y,g,tb){if(x<BALLX){const dx=x-BALLX,dy=y+.25;x=BALLX+dx*Math.cos(tb)-dy*Math.sin(tb);y=-.25+dx*Math.sin(tb)+dy*Math.cos(tb);}const c=Math.cos(g),s=Math.sin(g);return[x*c-y*s,x*s+y*c];}
function stance(F,k,t){const P=F.pl,p=P[k],nx=P[k+1],st=p.ty||'walk',u=t-p.ts,gy=F.gy;let g=0,tb=0,piv=null;
  if(st==='walk'&&u<.12){g=mix(-15,0,ss(0,.12,u))*DG;piv=HEELP;}
  else if(st==='small'&&u<.1){g=mix(-6,0,ss(0,.1,u))*DG;piv=HEELP;}
  else if(st==='back'&&u<.16){g=mix(11,0,ss(0,.16,u))*DG;tb=-g;piv=BALLP;}
  if(nx){const nt=nx.ty||'walk',ho=nt==='walk'?.25:nt==='slide'?0:.13,gm=nt==='walk'?40:9;
    if(ho>0&&t>p.tl-ho){const kk=cl((t-(p.tl-ho))/ho);g=gm*Math.pow(kk,1.6)*DG;tb=-g;piv=BALLP;}}
  const hl=(HLIFT[F===FEET.n?'n':'f'](t))*DG;if(hl>.001&&!piv){g=hl;tb=-hl;piv=BALLP;}
  if(!piv)return{an:[p.x,gy+AH],g:0,tb:0,gnd:true};
  const q=footT(piv[0],piv[1],g,tb);return{an:[p.x+piv[0]-q[0],gy-q[1]],g,tb,gnd:true};}
function swing(F,k,t){const P=F.pl,q=P[k-1],p=P[k],ty=p.ty||'walk',u=cl((t-q.tl)/(p.ts-q.tl));
  const a=stance(F,k-1,q.tl-1e-4),b=stance(F,k,p.ts+1e-4);
  if(ty==='slide'){const e=ss(0,1,u);return{an:[mix(a.an[0],b.an[0],e),F.gy+AH],g:0,tb:0,gnd:true};}
  const e=u*u*(3-2*u),lift=ty==='walk'?.3:ty==='small'?.12:.14;
  const an=[mix(a.an[0],b.an[0],e),mix(a.an[1],b.an[1],u)+lift*Math.pow(Math.sin(Math.PI*u),1.1)];
  let g,tb=mix(a.tb,0,ss(0,.3,u));
  if(ty==='walk')g=u<.35?mix(a.g,8*DG,ss(0,.35,u)):mix(8*DG,b.g,ss(.35,1,u));
  else if(ty==='back')g=u<.5?mix(a.g,14*DG,ss(0,.5,u)):mix(14*DG,b.g,ss(.5,1,u));
  else g=mix(a.g,b.g,u);
  return{an,g,tb,gnd:false};}
function foot(F,t){const P=F.pl;let k=P.length-1;for(let i=0;i<P.length;i++)if(t<P[i].tl){k=i;break;}
  return t>=P[k].ts?stance(F,k,t):swing(F,k,t);}

// ---------------- ключи тела ----------------
const PX=trk([[0,10.1],[.55,7.6],[1.1,5.1],[1.68,2.75],[2.2,1.45],[2.62,1.16],[3.0,1.12],[3.35,1.28],[3.85,1.62],[4.08,1.62],[4.9,1.15],[7.0,1.15],[7.45,1.62],[7.92,2.12],[8.15,2.22],[8.95,2.96],[10.6,2.96]]);
const PYK=trk([[0,3.94],[3.0,3.94],[3.45,2.8],[3.85,1.78],[4.08,1.78],[4.5,2.9],[4.95,3.94],[8.12,3.94],[8.45,3.35],[8.85,2.42],[8.98,2.28],[9.1,2.34],[9.3,2.31],[10.6,2.31]]);
const TL=trk([[0,3],[2.2,3],[2.75,2],[3.0,3],[3.45,30],[3.85,50],[4.08,50],[4.5,30],[4.95,4],[5.6,6],[6.2,8],[6.9,3],[7.95,4],[8.15,6],[8.55,30],[8.9,16],[9.15,-7],[9.4,-4],[10.6,-4]]);
const LOOK=trk([[0,0],[1.9,0],[2.35,16],[2.9,22],[3.4,34],[3.9,40],[4.3,32],[4.95,30],[5.5,26],[5.9,36],[6.3,38],[6.75,6],[7.2,2],[7.7,6],[8.1,10],[8.7,6],[9.15,-4],[9.6,2],[10.6,0]]);
const WENV=trk([[0,1],[1.75,1],[2.4,.35],[2.8,0]]);       // размах рук при ходьбе
const BENV=trk([[7.0,0],[7.2,.35],[7.9,.35],[8.05,0]]);    // при шагах назад
// руки по точкам: вес (0 — свободный мах, 1 — рука идёт к цели) и цель — точка между большим и указательным пальцем
const WN=trk([[0,0],[3.2,0],[3.5,1],[6.5,1],[6.95,0],[7.75,0],[8.25,1],[10.6,1]]);
const NTX=trk([[3.2,.0],[3.5,-.3],[3.78,-.86],[3.88,-.80],[4.06,-.80],[4.5,.72],[4.92,.18],[5.25,.1],[5.55,.22],[5.8,.5],[6.6,.6],[7.1,.86],[7.75,2.05],[8.2,2.6],[8.5,2.44],[8.8,2.36],[9.05,1.68],[9.35,1.55],[10.6,1.55]]);
const NTY=trk([[3.2,2.6],[3.5,1.3],[3.78,.16],[3.88,.04],[4.06,.12],[4.5,2.3],[4.92,5.05],[5.25,5.3],[5.55,5.2],[5.8,4.9],[6.6,4.3],[7.1,4.0],[7.75,3.35],[8.2,2.72],[8.5,2.02],[8.8,2.04],[9.05,2.66],[9.35,2.6],[10.6,2.6]]);
const WF=trk([[0,0],[3.3,0],[3.55,1],[4.15,1],[4.65,0],[8.6,0],[9.0,1],[10.6,1]]);
// поворот кисти (пронация +), сгиб запястья (к ладони +), отведение к большому пальцу (+)
const NTW=trk([[0,12],[3.25,12],[3.6,78],[4.06,78],[4.6,40],[4.95,-28],[5.3,-40],[5.55,-30],[5.82,4],[6.3,4],[6.6,14],[7.2,14],[8.15,14],[8.4,72],[8.8,72],[9.1,86],[10.6,86]]);
const NWF=trk([[0,10],[3.3,10],[3.65,-18],[4.06,-22],[4.6,10],[4.95,18],[5.3,26],[5.6,14],[5.82,4],[6.3,2],[6.6,8],[7.2,10],[8.2,10],[8.45,-28],[8.8,-24],[9.1,8],[10.6,10]]);
const NDV=trk([[0,0],[3.3,0],[3.7,10],[4.1,10],[4.6,0],[5.6,0],[5.82,-24],[6.35,-24],[6.7,-6],[7.2,0],[10.6,0]]);
const FTW=trk([[0,12],[3.3,12],[3.6,70],[4.1,70],[4.7,12],[8.6,12],[9.0,86],[10.6,86]]);
const FWF=trk([[0,10],[3.3,10],[3.6,-10],[4.1,-10],[4.5,10],[8.95,10],[9.2,10],[10.6,10]]);
// позы пальцев по ключам
const POSE={
  relax:{f:[[10,22,10,5],[14,28,12,0],[18,32,14,-5],[22,36,16,-11]],t:{opp:.2,cm:6,mp:10,ip:10}},
  open:{f:[[4,8,4,10],[4,8,4,2],[6,10,5,-7],[8,12,6,-16]],t:{opp:.1,cm:0,mp:4,ip:4}},
  pinch:{f:[[40,52,18,4],[46,62,24,0],[62,76,32,-5],[72,82,34,-10]],t:{opp:.85,cm:20,mp:16,ip:18}},
  flat:{f:[[3,6,3,3],[3,6,3,0],[4,7,3,-3],[4,8,4,-6]],t:{opp:.05,cm:0,mp:2,ip:2}},
  rest:{f:[[10,24,10,4],[12,26,10,0],[14,28,12,-4],[16,30,12,-8]],t:{opp:.2,cm:6,mp:10,ip:10}},
  grip:{f:[[46,62,24,3],[50,64,26,0],[54,66,28,-4],[58,68,30,-8]],t:{opp:.55,cm:18,mp:20,ip:20}},
  knee:{f:[[14,30,14,4],[18,34,16,0],[22,36,18,-5],[26,38,20,-10]],t:{opp:.3,cm:10,mp:12,ip:12}}};
const PN=[[0,'relax'],[3.45,'relax'],[3.68,'open'],[3.84,'open'],[3.98,'pinch'],[6.06,'pinch'],[6.2,'flat'],[6.45,'flat'],[6.95,'relax'],[8.1,'relax'],[8.32,'open'],[8.46,'grip'],[8.8,'grip'],[9.12,'rest'],[10.6,'rest']];
const PF=[[0,'relax'],[3.35,'relax'],[3.6,'knee'],[4.15,'knee'],[4.5,'relax'],[8.95,'relax'],[9.2,'rest'],[10.6,'rest']];
function poseAt(K,t){let i=0;while(i<K.length-1&&t>K[i+1][0])i++;if(i>=K.length-1)return POSE[K[K.length-1][1]];
  const a=POSE[K[i][1]],b=POSE[K[i+1][1]],k=ss(K[i][0],K[i+1][0],t);
  return{f:a.f.map((r,j)=>r.map((v,q)=>mix(v,b.f[j][q],k))),t:{opp:mix(a.t.opp,b.t.opp,k),cm:mix(a.t.cm,b.t.cm,k),mp:mix(a.t.mp,b.t.mp,k),ip:mix(a.t.ip,b.t.ip,k)}};}
// купюра: на полу → в пальцах → во внутреннем кармане
const BILL={x:-1.05,z:0,yaw:24*DG,grab:3.88,gone:6.14};
const INS=trk([[5.92,0],[6.1,1],[6.26,1],[6.44,0]]);   // насколько пальцы в кармане
const POCKET=[5.86,6.52];
// в карман цель — запястье (кисть смотрит пальцами вниз); вес: 0 — цель «щипок», 1 — цель «запястье»
const ANC=trk([[5.58,0],[5.8,1],[6.6,1],[6.9,0]]);
const SPR=trk([[5.45,0],[5.8,.95],[6.38,.95],[6.75,0]]);   // разворот локтя наружу, рад
const WTX=trk([[5.6,.78],[5.8,.82],[5.98,.88],[6.12,.9],[6.26,.9],[6.42,.9],[6.7,.95]]),WTY=trk([[5.6,5.45],[5.8,5.35],[5.98,5.22],[6.12,4.95],[6.26,4.95],[6.42,5.12],[6.7,4.6]]);

// ---------------- скелет на момент t ----------------
function ik2(A,T,l1,l2,sgn,soft=.06){const d=V.sub(T,A);let L=V.len(d);const lm=l1+l2,ds=lm*(1-soft);
  if(soft>0&&L>ds){const r=lm-ds;L=ds+r*(1-Math.exp(-(L-ds)/r));}
  L=cl(L,Math.abs(l1-l2)+1e-3,lm-1e-4);const dn=V.nrm(d);
  const a=Math.acos(cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1));const E=V.add(A,V.mul(dn,L));
  let d1=V.rot(dn,a),J=V.add(A,V.mul(d1,l1)),d2=V.nrm(V.sub(E,J));
  if(Math.sign(V.cross(d1,d2))!==sgn){d1=V.rot(dn,-a);J=V.add(A,V.mul(d1,l1));d2=V.nrm(V.sub(E,J));}
  return{J,E,d1,d2};}
function rig(t){
  const R={t};
  const fN=foot(FEET.n,t),fF=foot(FEET.f,t);
  const hx=PX(t);
  const reach=(f,F)=>f.an[1]-F.gy+Math.sqrt(Math.max(0,(3.69)**2-(f.an[0]-hx-F.hip)**2));
  let hy=softmin(.045,PYK(t),reach(fN,FEET.n),reach(fF,FEET.f));
  hy+=.008*Math.sin(t*TAU/3.4);                                      // дыхание
  R.H=[hx,hy];
  // позвоночник: таз, поясница, грудь (наклон делится — спина круглится)
  const tl=TL(t)*DG,wv=WENV(t)*1.1*DG*Math.sin(t*TAU*2/1.1+.4);
  const th0=.32*tl+wv,th1=.66*tl,th2=tl;
  const J0=R.H,J1=V.add(J0,V.rot(V.sub(R1,R0),th0)),J2=V.add(J1,V.rot(V.sub(R2,R1),th1)),J3=V.add(J2,V.rot(V.sub(R3,R2),th2));
  const look=LOOK(t)*DG,th3=th2+.42*(look-th2),th4=look;
  const JA=V.add(J3,V.rot(V.sub(RA,R3),th3));
  R.Jr=[R0,R1,R2,R3];R.Jw=[J0,J1,J2,J3];R.th=[th0,th1,th2,th3];R.th4=th4;R.JA=JA;
  // ноги
  const leg=(f,F)=>{const Hp=[hx+F.hip,hy+F.gy];const ik=ik2(Hp,f.an,LT,LS,1,.012);return{H:Hp,K:ik.J,A:f.an,g:f.g,tb:f.tb,gy:F.gy,d1:ik.d1,d2:ik.d2};};
  R.LN=leg(fN,FEET.n);R.LF=leg(fF,FEET.f);
  // плечи (ключица чуть вперёд и вниз, когда тянется)
  const sh=(side)=>{let p=V.add(J2,V.rot(V.sub(RSH,R2),th2));p[1]+=.01*Math.sin(t*TAU/3.4);if(side<0)p=V.add(p,V.rot([.06,.02],th2));return p;};
  R.SN=sh(1);R.SF=sh(-1);
  // руки
  R.AN=arm(R,t,1);R.AF=arm(R,t,-1);
  return R;}
// свободная рука: мах при ходьбе, предплечье запаздывает (follow-through), кисть болтается ещё позже
function swingA(t,side){const ph=TAU*(t-1.10)/1.1,env=WENV(t),be=BENV(t);
  const s=-Math.cos(ph)*side*env*17+Math.sin(TAU*(t-7.0)/.9)*side*be*6;return 3+s;}
function fkArm(R,t,side){const S=side>0?R.SN:R.SF,A=swingA(t,side),Al=swingA(t-.07,side),E=14+.55*Math.max(0,Al-3)+(Al-A)*.6;
  const lean=R.th[2];const a1=(A*DG)+lean*.25,a2=a1+E*DG;
  const d1=[-Math.sin(a1),-Math.cos(a1)],d2=[-Math.sin(a2),-Math.cos(a2)];const El=V.add(S,V.mul(d1,AU)),Wr=V.add(El,V.mul(d2,AF));return{S,El,Wr,d1,d2};}
function arm(R,t,side){
  const fk=fkArm(R,t,side);
  const w=side>0?WN(t):WF(t);
  const P=side>0?poseAt(PN,t):poseAt(PF,t);
  const tw=side>0?NTW(t):FTW(t),wf=side>0?NWF(t):FWF(t),dv=side>0?NDV(t):0;
  const sp=side>0?SPR(t):0,au=AU*Math.cos(sp),af=AF*Math.cos(sp),ez=sp*.85;
  const lag=swingA(t-.12,side)-swingA(t,side);                    // кисть отстаёт от маха
  const wfl=wf+(1-w)*cl(lag*.5,-8,8);
  let res=fk;
  if(w>0){
    let target;
    if(side>0)target=[NTX(t),NTY(t)];
    else{const L=R.LF;if(t<6)target=V.add(L.K,V.rot([-.05,.36],0));else{const q=V.lerp(L.H,L.K,.62);target=V.add(q,[-.05,.42]);}}
    // запястье = цель − смещение кисти; кисть зависит от предплечья — пара итераций
    let fore=fk.d2,Wr;const an=side>0?ANC(t):0,wt=side>0?[WTX(t),WTY(t)]:null;
    for(let it=0;it<4;it++){const h=handFrame([0,0],fore,side,P,tw,wfl,dv,0,ez);Wr=V.sub(target,[h.pinch[0],h.pinch[1]]);if(an>0)Wr=V.lerp(Wr,wt,an);
      const ik=ik2(fk.S,V.sub(Wr,V.mul(fore,.05)),au,af,-1);fore=ik.d2;}
    const ik=ik2(fk.S,V.sub(Wr,V.mul(fore,.05)),au,af,-1);
    const ikr={S:fk.S,El:ik.J,Wr:ik.E,d1:ik.d1,d2:ik.d2};
    if(w>=1)res=ikr;else{                                          // плавный переход: блендим углы
      const ang=v=>Math.atan2(v[1],v[0]);const lerpA=(a,b)=>{let d=b-a;while(d>Math.PI)d-=TAU;while(d<-Math.PI)d+=TAU;return a+d*w;};
      const a1=lerpA(ang(fk.d1),ang(ikr.d1)),a2=lerpA(ang(fk.d2),ang(ikr.d2));const d1=[Math.cos(a1),Math.sin(a1)],d2=[Math.cos(a2),Math.sin(a2)];
      const El=V.add(fk.S,V.mul(d1,mix(AU,au,w)));res={S:fk.S,El,Wr:V.add(El,V.mul(d2,mix(AF,af,w))),d1,d2};}
  }
  const hand=handFrame(V.add(res.Wr,V.mul(res.d2,.05)),res.d2,side,P,tw,wfl,dv,0,ez*w);
  return Object.assign({},res,{hand,side});}

// ---------------- кисть: 3D-скелет ----------------
// локально: X — вдоль кисти, Y — тыльная сторона, Z — сторона большого пальца
const FING=[{b:[.40,.012,.115],L:[.175,.105,.08],r:[.05,.046,.04]},{b:[.42,.016,.038],L:[.195,.12,.085],r:[.052,.048,.041]},
  {b:[.40,.012,-.038],L:[.18,.112,.08],r:[.049,.045,.039]},{b:[.365,.004,-.108],L:[.14,.088,.072],r:[.043,.04,.035]}];
const THB={b:[.1,-.035,.085],L:[.16,.12,.095],r:[.062,.054,.047],d0:[.82,-.28,.5],d1:[.62,-.72,.32]};
const PALM=[[0,.042,.118],[0,-.042,.118],[0,.042,-.112],[0,-.042,-.112],[.40,.05,.15],[.40,-.05,.15],[.425,.055,.04],[.425,-.05,.04],[.40,.05,-.05],[.40,-.045,-.05],[.365,.045,-.135],[.365,-.04,-.135],[.17,-.07,.135],[.2,-.06,-.125],[.1,-.065,.13]];
function fingFK(f,a){let dir=[Math.cos(a[3]*DG),0,Math.sin(a[3]*DG)],up=[0,1,0],p=f.b;const J=[p],U=[];
  for(let i=0;i<3;i++){const k=V3.nrm(V3.cross(dir,V3.mul(up,-1)));const tt=a[i]*DG;dir=V3.rot(dir,k,tt);up=V3.rot(up,k,tt);p=V3.add(p,V3.mul(dir,f.L[i]));J.push(p);U.push(up);}
  return{J,U};}
function thumbFK(a){let dir=V3.nrm(V3.lerp(THB.d0,THB.d1,a.opp));const pc=[.27,-.03,-.01],tp=V3.sub(pc,THB.b);
  let up=V3.nrm(V3.mul(V3.sub(tp,V3.mul(dir,V3.dot(tp,dir))),-1));let p=THB.b;const J=[p],U=[];
  for(let i=0;i<3;i++){const ang=[a.cm,a.mp,a.ip][i]*DG,k=V3.nrm(V3.cross(dir,V3.mul(up,-1)));dir=V3.rot(dir,k,ang);up=V3.rot(up,k,ang);p=V3.add(p,V3.mul(dir,THB.L[i]));J.push(p);U.push(up);}
  return{J,U};}
const KZ=.35;   // камера чуть сверху: то, что ближе к нам, ниже
function handFrame(W2,fore,side,P,tw,wf,dv,zoff,ez=0){
  let e1=V3.nrm([fore[0]*Math.cos(ez),fore[1]*Math.cos(ez),-side*Math.sin(ez)]),e2=[0,0,side];e2=V3.nrm(V3.sub(e2,V3.mul(e1,V3.dot(e2,e1))));e2=V3.rot(e2,e1,tw*DG*side);
  let e3=side>0?V3.cross(e1,e2):V3.cross(e2,e1);
  {const k=V3.nrm(V3.cross(e1,V3.mul(e2,-1)));e1=V3.rot(e1,k,wf*DG);e2=V3.rot(e2,k,wf*DG);}
  {const k=V3.nrm(V3.cross(e1,e3));e1=V3.rot(e1,k,dv*DG);e3=V3.rot(e3,k,dv*DG);}
  const Wp=[W2[0],W2[1],zoff];
  const L2W=q=>[Wp[0]+e1[0]*q[0]+e2[0]*q[1]+e3[0]*q[2],Wp[1]+e1[1]*q[0]+e2[1]*q[1]+e3[1]*q[2],Wp[2]+e1[2]*q[0]+e2[2]*q[1]+e3[2]*q[2]];
  const D2W=q=>[e1[0]*q[0]+e2[0]*q[1]+e3[0]*q[2],e1[1]*q[0]+e2[1]*q[1]+e3[1]*q[2],e1[2]*q[0]+e2[2]*q[1]+e3[2]*q[2]];
  const fingers=FING.map((f,i)=>{const r=fingFK(f,P.f[i]);return{J:r.J.map(L2W),U:r.U.map(D2W),r:f.r};});
  const tr=thumbFK(P.t),thumb={J:tr.J.map(L2W),U:tr.U.map(D2W),r:THB.r};
  const tip=fingers[0].J[3],tt=thumb.J[3];
  const pinch=[(tip[0]+tt[0])/2-Wp[0]*0,(tip[1]+tt[1])/2,(tip[2]+tt[2])/2];
  return{e1,e2,e3,W:Wp,L2W,fingers,thumb,palm:PALM.map(L2W),pinch:[pinch[0]-0,pinch[1]],pinch3:pinch};}

// ---------------- рисование ----------------
let G2=null,CAM=null;
const pix=p=>[CAM.ox+p[0]*CAM.S,CAM.oy-p[1]*CAM.S];
function setCam(){D.pos(CAM.ox,CAM.oy,CAM.S);}
const DK=c=>[D.dark(c[0],.36),D.dark(c[1],.36)];
function rigid(rest,now,ang,fn){const a=pix(now),b=pix(rest);G2.save();G2.translate(a[0],a[1]);G2.rotate(-ang);G2.translate(-b[0],-b[1]);fn();G2.restore();}
// конечность: два звена и сустав — снаружи дуга, внутри складка; ширины — по настоящим размерам ткани
function limb(P0,P1,P2,w1,wj,w2,o={}){
  const a=V.sub(P1,P0),b=V.sub(P2,P1),L1=V.len(a)||1e-6,L2=V.len(b)||1e-6,d1=V.nrm(a),d2=V.nrm(b),n1=V.perp(d1),n2=V.perp(d2);
  const bend=Math.atan2(V.cross(d1,d2),V.dot(d1,d2)),cv=bend>0?-1:1;
  const half=Math.abs(bend)/2,trim=wj*Math.tan(Math.min(half,1.2))*1.05;
  const side=s=>{const pts=[];
    for(const[f,w]of w1){if(s!==cv&&f*L1>L1-trim)continue;pts.push(V.add(V.add(P0,V.mul(d1,f*L1)),V.mul(n1,s*w)));}
    if(s===cv){const a0=Math.atan2(n1[1]*s,n1[0]*s),a1=Math.atan2(n2[1]*s,n2[0]*s);let da=a1-a0;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;
      const N=Math.max(2,Math.ceil(Math.abs(da)/.3));for(let i=0;i<=N;i++){const tt=a0+da*i/N;pts.push([P1[0]+Math.cos(tt)*wj,P1[1]+Math.sin(tt)*wj]);}}
    else{const k=Math.min(1.55,1/Math.max(.35,Math.cos(half)));const dir=V.nrm(V.add(n1,n2));pts.push(V.add(P1,V.mul(dir,s*wj*k*(o.bunch||.94))));}
    for(const[f,w]of w2){if(s!==cv&&f*L2<trim)continue;pts.push(V.add(V.add(P1,V.mul(d2,f*L2)),V.mul(n2,s*w)));}
    return pts;};
  const A=side(1),B=side(-1);
  const end=[...A.slice(-1)[0],1],end2=[...B.slice(-1)[0],1];A[A.length-1]=end;B[B.length-1]=end2;
  let cap=[];
  if(o.cap){const r=w1[0][1],a0=Math.atan2(-n1[1],-n1[0]);for(let i=1;i<8;i++){const tt=a0-Math.PI*i/8;cap.push([P0[0]+Math.cos(tt)*r*(o.capK||1),P0[1]+Math.sin(tt)*r*(o.capK||1)]);}}
  const poly=[...A,...B.slice().reverse(),...cap];
  return{poly,A,B,bend,cv,P1,n1,n2,d1,d2,wj,L1,L2};}
// складки ткани на сгибе: тонкие серповидные тени изнутри сгиба к середине
function folds(L,col,k0=18,n=3,len=1){const k=cl((Math.abs(L.bend)/DG-k0)/75);if(k<=0)return;
  const s=-L.cv,dir=V.nrm(V.add(L.n1,L.n2)),da=V.nrm(V.add(L.d1,L.d2));
  for(let i=0;i<n;i++){const o=(i-(n-1)/2);
    const S0=V.add(L.P1,V.add(V.mul(dir,s*L.wj*.92),V.mul(da,o*.085)));
    const E0=V.add(L.P1,V.add(V.mul(dir,s*L.wj*(.92-1.05*k*len)),V.mul(da,o*.13+.03)));
    const C0=V.add(V.lerp(S0,E0,.5),V.mul(da,.05*o+.02));
    const pts=[],pt2=[];for(let j=0;j<=8;j++){const u=j/8,m=1-u;const p=[m*m*S0[0]+2*m*u*C0[0]+u*u*E0[0],m*m*S0[1]+2*m*u*C0[1]+u*u*E0[1]];
      const nn=V.perp(V.nrm(V.sub(E0,S0))),w=.016*k*Math.sin(Math.PI*Math.min(1,u*1.15));pts.push(V.add(p,V.mul(nn,w)));pt2.push(V.add(p,V.mul(nn,-w*.3)));}
    D.fill([...pts,...pt2.reverse()],col);}}
function drawShoe(L,far){const C=D.C,T2=pts=>pts.map(([x,y,k])=>{const q=footT(x,y,L.g,L.tb);return[L.A[0]+q[0],L.A[1]+q[1],k];});
  const up=T2([[.235,-.2,1],[.245,-.03],[.2,.06],[.13,.1],[-.02,.115],[-.17,.07],[-.3,.01],[-.42,-.04],[-.53,-.09],[-.6,-.135],[-.63,-.175],[-.625,-.195,1],[-.4,-.212],[.0,-.205]]);
  D.cel(up,far?DK(C.shoe):C.shoe,.03,.02);const so=far?'#070605':C.sole;
  D.fill(T2([[-.625,-.19,1],[-.615,-.232],[-.5,-.25,1],[-.36,-.25],[-.24,-.232],[-.1,-.215],[-.02,-.215,1],[-.02,-.19,1],[-.3,-.198],[-.5,-.205]]),so);
  D.fill(T2([[.0,-.2,1],[.245,-.2,1],[.24,-.25,1],[.03,-.25,1]]),so);
  if(!far){D.line(T2([[-.61,-.192],[-.4,-.205],[-.02,-.197]]),.008,'rgba(120,100,85,.55)');D.line(T2([[.0,-.2],[.0,-.25]]),.006,'rgba(60,50,42,.9)');
    D.line(T2([[-.06,.1],[-.2,.03],[-.27,-.06],[-.3,-.15]]),.008,'#120e0b');D.line(T2([[-.34,-.03],[-.45,-.075],[-.55,-.118]]),.014,'rgba(110,92,78,.85)');}}
function drawLeg(L,far){const C=D.C,pc=far?DK(C.pants):C.pants;
  drawShoe(L,far);
  const hem=V.add(L.A,V.add(V.mul(L.d2,.02),[0,0]));
  const lb=limb(L.H,L.K,hem,[[0,.42],[.35,.405],[.72,.37]],.335,[[.3,.318],[.7,.302],[1,.29]],{cap:true,capK:1,bunch:.9});
  D.cel(lb.poly,pc,.045,0);
  folds(lb,far?'rgba(8,10,16,.55)':D.dark(C.pants[1],.35),22,3,.9);
  if(!far){const K=L.K,n=lb.n2;const c=V.add(K,V.mul(n,lb.cv*.3));D.line([V.add(c,V.mul(lb.d2,.05)),V.add(c,V.mul(lb.d2,.45))],.008,'rgba(70,80,100,.35)');   // блик на колене по стрелке
    const h0=V.add(hem,V.mul(L.d2,-.12));D.line([V.add(h0,V.mul(lb.n2,.26)),V.add(V.add(h0,V.mul(L.d2,.05)),V.mul(lb.n2,-.2))],.01,D.dark(C.pants[1],.3));}}   // залом над туфлей
// туловище: контур пиджака duh8 (профиль), «натянутый» на кости позвоночника — спина круглится, грудь не ломается
const XS=1.25,Y0=3.75,tx=(x,y,k)=>[x*XS,y+Y0,k],tc=(x,y,k)=>[x,y+Y0,k];
const TJ=[[-.22,2.59,1],[-.42,2.38],[-.52,2.05],[-.5,1.6],[-.43,1.05],[-.44,.45],[-.47,-.18,1],[.40,-.22,1],[.43,.25],[.38,.85],[.44,1.4],[.48,1.95],[.42,2.3],[.22,2.57],[0,2.63]].map(([x,y,k])=>tx(x,y,k));
const COLLAR=[tc(-.15,2.57,1),tc(-.12,2.635,1),tc(.02,2.665),tc(.14,2.69),tc(.25,2.715,1),tc(.27,2.66,1),tc(.12,2.625),tc(-.02,2.595)];
const JCOL=[tx(-.02,2.615),tx(.16,2.635),tx(.28,2.65,1),tx(.33,2.43),tx(.18,2.5),tx(0,2.57)];
const SHIRT=[tx(-.25,2.63),tx(-.12,2.61),tx(-.14,2.47),tx(-.31,2.44)],TIE=[tx(-.31,2.45),tx(-.25,2.47),tx(-.27,2.33),tx(-.33,2.3)];
const LAPEL=[tx(-.22,2.59),tx(-.08,2.6),tx(-.17,2.31),tx(-.33,2.0),tx(-.445,1.76),tx(-.48,1.96),tx(-.43,2.26),tx(-.33,2.47)];
const POCK=[tx(-.40,.95),tx(-.08,.92)],SEAM=[tx(.29,1.45),tx(.28,1.1),tx(.30,.2)];
const POCKA=[tx(-.43,.96),tx(-.06,.93),tx(-.05,.62),tx(-.42,.64)];   // сам карман (куда уходят пальцы)
const FLAP=[tx(-.43,.97,1),tx(-.06,.94,1),tx(-.06,.83),tx(-.43,.85)];
const PANEL=[tx(-.47,-.18),tx(-.44,.45),tx(-.43,1.05),tx(-.5,1.6),tx(-.52,2.05),tx(-.42,2.38),tx(-.22,2.59),tx(.05,2.55),tx(-.02,1.6),tx(.0,.4),tx(.05,-.2)];
function skinW(y){const wn=ss(6.3,6.52,y)*.6;let wp=1-ss(4.25,4.65,y),wt=ss(4.95,5.4,y),wl=Math.max(0,1-wp-wt);const s=wp+wl+wt;return[wp/s*(1-wn),wl/s*(1-wn),wt/s*(1-wn),wn];}
function skinP(R,p,ins=0){const w=skinW(p[1]);let x=p[0],y=p[1];if(ins>0&&x<-.1&&y>4.9&&y<6.1)x-=.07*ins*Math.sin(Math.PI*(y-4.9)/1.2);
  let X=0,Y=0;for(let k=0;k<4;k++){if(!w[k])continue;const q=V.add(R.Jw[k],V.rot([x-R.Jr[k][0],y-R.Jr[k][1]],R.th[k]));X+=w[k]*q[0];Y+=w[k]*q[1];}
  return p.length>2?[X,Y,p[2]]:[X,Y];}
function hemSwing(R,pts){const t=R.t,sw=WENV(t)*.035*Math.sin(TAU*(t-1.1)/1.1*2+1.2);return pts.map(p=>p[1]<3.75?[p[0]+sw*ss(3.75,3.5,p[1]),p[1],p[2]]:p);}
function torsoPolys(R,ins){const sk=a=>a.map(p=>skinP(R,p,ins));return{T:sk(hemSwing(R,TJ)),collar:sk(COLLAR),jcol:sk(JCOL),shirt:sk(SHIRT),tie:sk(TIE),lapel:sk(LAPEL),pock:sk(POCK),pocka:sk(POCKA),flap:sk(FLAP.map(([x,y,k])=>[x-(ins>0&&y<4.68?.04*ins:0),y,k])),seam:sk(SEAM),panel:sk(PANEL)};}
const NECK=[[.07,.15],[.14,.24],[.36,.36],[.40,.2],[.424,.0],[.48,-.44,1],[.14,-.46,1],[.09,-.15],[.055,.03]],JAWSH=[[.068,.15],[.12,.2],[.19,.262],[.24,.27],[.2,.215],[.13,.14],[.064,.1]];
function neckPt(R,p){const q=[RH[0]+p[0]*D.HS,RH[1]+p[1]*D.HS],w=ss(-.2,.18,p[1]);
  const a=V.add(R.JA,V.rot(V.sub(q,RA),R.th4)),b=V.add(R.Jw[3],V.rot(V.sub(q,R3),R.th[3]));return[...V.lerp(b,a,w),p[2]];}
function drawTorso(R,P){const C=D.C;
  const headPt=p=>V.add(R.JA,V.rot(V.sub([RH[0]+p[0]*D.HS,RH[1]+p[1]*D.HS],RA),R.th4));
  D.cel(NECK.map(p=>neckPt(R,p)),C.skin,.04,0);D.fill(JAWSH.map(headPt),C.skin[1]);
  D.cel(P.collar,C.shirt,.012,.008);
  D.cel(P.T,C.suit,.05,.02);
  D.fill(P.jcol,C.lapel[1]);D.cel(P.shirt,C.shirt,.015,.01);D.fill(P.tie,C.tie[0]);D.cel(P.lapel,C.lapel,.02,.01);
  D.line(P.seam,.009,'rgba(26,31,42,.32)');P.drawFlap=()=>{D.cel(P.flap,C.suit,.012,.012);D.line(P.pock,.012,C.seam);};P.drawFlap();}
function drawHead(R){rigid(RA,R.JA,R.th4,()=>D.inLocal(RH[0],RH[1],D.HS,()=>D.headSide(false)));
  // задний край челюсти к уху — кожей шеи (тень остаётся только клином под подбородком)
  const hp=p=>V.add(R.JA,V.rot(V.sub([RH[0]+p[0]*D.HS,RH[1]+p[1]*D.HS],RA),R.th4));
  const P=[[.17,.19],[.24,.235],[.32,.265],[.41,.29],[.43,.36],[.33,.335],[.24,.3],[.18,.25]].map(hp);G2.save();G2.globalAlpha=.92;D.fill(P,D.C.skin[0]);G2.restore();}
// кисть: фаланги капсулами, сортировка по глубине, тень от ближнего пальца на дальние — без единой линии
function capsule(A,B,ra,rb){const d=V.nrm(V.sub(B,A)),a0=Math.atan2(d[1],d[0]);const pts=[];
  for(let i=0;i<=6;i++){const tt=a0+Math.PI/2+Math.PI*i/6;pts.push([A[0]+Math.cos(tt)*ra,A[1]+Math.sin(tt)*ra]);}
  for(let i=0;i<=6;i++){const tt=a0-Math.PI/2+Math.PI*i/6;pts.push([B[0]+Math.cos(tt)*rb,B[1]+Math.sin(tt)*rb]);}
  return pts;}
function hull(P){const p=P.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];
  for(const q of p){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q);}
  for(const q of p.slice().reverse()){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q);}
  return lo.slice(0,-1).concat(up.slice(0,-1));}
const HSK=['#d8ad90','#b0826a'],HSF=['#ad9387','#8d766d'];
function handPrims(h,bill){const zr=h.W[2],pr=q=>[q[0],q[1]-KZ*(q[2]-zr)];const out=[];
  const pc=h.L2W([.2,0,0]);out.push({id:'p',z:pc[2]-.012,pts:hull(h.palm.map(pr))});
  const addF=(F,id)=>{const caps=[];for(let s=0;s<3;s++)caps.push(capsule(pr(F.J[s]),pr(F.J[s+1]),F.r[s],F.r[Math.min(2,s+1)]*.92));
    const z=(F.J[0][2]*.4+F.J[1][2]*.3+F.J[2][2]*.2+F.J[3][2]*.1)+(id==='t'?.004:0);
    out.push({id,z,caps,nail:{A:pr(F.J[2]),B:pr(F.J[3]),u:F.U[2],r:F.r[2]}});};
  h.fingers.forEach((F,i)=>addF(F,'f'+i));addF(h.thumb,'t');
  if(bill)out.push({id:'b',z:h.pinch3[2]-.01,bill});
  return out;}
function drawHand(h,far,bill,clipOut){const sk=far?HSF:HSK;const prims=handPrims(h,bill);
  const zid={};for(const q of prims){(zid[q.id]=zid[q.id]||[]).push(q.z);}
  const zmean=id=>zid[id].reduce((a,b)=>a+b,0)/zid[id].length,ztop=Math.max(...Object.keys(zid).map(zmean));
  prims.sort((a,b)=>a.z-b.z);
  const drawn={};const G=G2;
  G.save();if(clipOut){const P=D.path(clipOut);const R=new Path2D();R.rect(-W,-H,3*W,3*H);R.addPath(P);G.clip(R,'evenodd');}
  for(const q of prims){
    if(q.id==='b'){drawBill(q.bill);continue;}
    const k=cl((ztop-zmean(q.id))/.17)*.55;const col=[mixc(sk[0],sk[1],k),mixc(sk[1],'#5a3e33',k*.35)];
    let P;if(q.caps){P=new Path2D();for(const cp of q.caps)P.addPath(D.path(cp));}else P=D.path(q.pts);
    // тень от этого пальца на уже нарисованные другие части кисти
    const others=Object.keys(drawn).filter(id=>id!==q.id);
    if(others.length){G.save();const U=new Path2D();for(const id of others)U.addPath(drawn[id]);G.clip(U);G.translate(.02*CAM.S,.016*CAM.S);G.fillStyle=rgba(sk[1],.62);G.fill(P);G.restore();}
    D.cel(P,col,.012,.006);
    (drawn[q.id]=drawn[q.id]||new Path2D()).addPath(P);
    if(q.nail&&!far){const vis=cl((q.nail.u[2]*1-.15)/.45);if(vis>0){const d=V.nrm(V.sub(q.nail.B,q.nail.A)),c=V.add(q.nail.B,V.mul(d,-.03)),a=Math.atan2(d[1],d[0]);const p=pix(c);
      G.save();G.globalAlpha=vis*.85;G.fillStyle='#efd2c2';G.beginPath();G.ellipse(p[0],p[1],.028*CAM.S,.022*CAM.S*Math.max(.35,vis),-a,0,TAU);G.fill();G.restore();}}
  }
  G.restore();}
// купюра 5000 ₽: четыре угла в 3D, рисуется проекцией
function billCorners(t,R){const W2=(a,b)=>[a,b];
  const fl=[[-.33,-.14],[.33,-.14],[.33,.14],[-.33,.14]].map(([u,v])=>{const c=Math.cos(BILL.yaw),s=Math.sin(BILL.yaw);return[BILL.x+u*c-v*s,.012,BILL.z+u*s+v*c];});
  if(t<BILL.grab)return{c:fl,floor:true};
  const h=R.AN.hand,p=h.pinch3;
  const hc=[[-.33,0],[.33,0],[.33,.28],[-.33,.28]].map(([u,v])=>V3.add(V3.add(p,V3.mul(h.e3,u)),V3.add(V3.mul(h.e1,v),V3.mul(h.e2,.02))));
  const k=ss(BILL.grab,BILL.grab+.22,t);
  // в момент захвата: углы перетекают с пола в пальцы (относительно точки щипка)
  const rel=fl.map(q=>V3.sub(q,[fl[1][0]*.5+fl[2][0]*.5,fl[1][1],fl[1][2]*.5+fl[2][2]*.5]));
  const c=hc.map((q,i)=>k>=1?q:V3.lerp(V3.add(p,rel[i]),q,k));
  return{c,floor:false};}
function drawBill(B){const zr=B.zr||0,pr=q=>[q[0],q[1]-KZ*(q[2]-zr)];const c=B.c.map(pr);const G=G2;
  const P=D.path(c.map(q=>[q[0],q[1],1]));G.save();G.fillStyle='#d9733b';G.fill(P);G.clip(P);
  const m=[(c[0][0]+c[2][0])/2,(c[0][1]+c[2][1])/2];
  G.fillStyle='rgba(255,226,190,.35)';G.fill(D.path([V.lerp(c[0],c[1],.08),V.lerp(c[0],c[1],.42),V.lerp(c[3],c[2],.42),V.lerp(c[3],c[2],.08)].map(q=>[q[0],q[1],1])));
  G.fillStyle='rgba(120,40,15,.45)';G.fill(D.path([V.lerp(V.lerp(c[0],c[1],.55),V.lerp(c[3],c[2],.55),.25),V.lerp(V.lerp(c[0],c[1],.9),V.lerp(c[3],c[2],.9),.25),V.lerp(V.lerp(c[0],c[1],.9),V.lerp(c[3],c[2],.9),.75),V.lerp(V.lerp(c[0],c[1],.55),V.lerp(c[3],c[2],.55),.75)].map(q=>[q[0],q[1],1])));
  G.strokeStyle='rgba(110,40,15,.7)';G.lineWidth=.012*CAM.S;G.stroke(P);G.restore();}
function drawArm(R,A,far,pocketClip,ins){const C=D.C;
  const lb=limb(A.S,A.El,A.Wr,[[0,.32],[.3,.31],[.72,.286]],.268,[[.35,.243],[.75,.218],[1,.2]],{cap:true,capK:.9,bunch:.96});
  const bill=(!far&&R.t>=BILL.grab-.001&&R.t<BILL.gone)?Object.assign(billCorners(R.t,R),{zr:A.hand.W[2]}):null;
  // 1) кисть (и купюра в пальцах)
  drawHand(A.hand,far,bill,pocketClip);
  // 2) рукав
  if(!far){const P=D.path(lb.poly);const o=V.add(A.S,V.mul(lb.d1,.5)),q=[V.add(o,V.mul(lb.n1,4)),V.add(o,V.mul(lb.n1,-4))];   // тень руки на пиджак — не у самого плеча
    const M=D.path([q[0],q[1],V.add(q[1],V.mul(lb.d1,8)),V.add(q[0],V.mul(lb.d1,8))].map(v=>[...v,1]));
    for(const[dx,a]of[[.03,.13],[.015,.24]]){G2.save();G2.clip(M);G2.translate(dx*CAM.S,.012*CAM.S);G2.fillStyle=`rgba(8,10,16,${a})`;G2.fill(P);G2.restore();}}
  D.cel(lb.poly,far?DK(C.suit):[mixc(C.suit[0],'#ffffff',.035),mixc(C.suit[1],C.suit[0],.45)],.022,.012);
  folds(lb,far?'rgba(6,8,14,.5)':D.dark(C.suit[1],.38),16,3,1);
  if(!far){G2.save();G2.strokeStyle='rgba(12,15,22,.85)';G2.lineWidth=.014*CAM.S;G2.lineJoin='round';G2.lineCap='round';
    const fr=lb.n1[0]<0?lb.A:lb.B,bk=fr===lb.A?lb.B:lb.A;G2.stroke(D.path(fr.slice(1),true));
    const k=Math.max(1,Math.floor(bk.length*.55));G2.globalAlpha=.6;G2.stroke(D.path(bk.slice(k),true));G2.restore();}
  if(!far){const P=D.path(lb.poly);G2.save();G2.clip(P);   // шов локтя и тень под проймой
    const o=V.add(A.S,V.mul(lb.d1,.62));D.line([V.add(o,V.mul(lb.n1,.28)),V.add(V.add(o,V.mul(lb.d1,.12)),V.mul(lb.n1,.1))],.01,'rgba(16,19,27,.45)');G2.restore();}
  // 3) манжета рубашки — последней, целиком
  const d=A.d2,n=V.perp(d),w0=A.Wr,w1=V.add(A.Wr,V.mul(d,.07));
  D.fill([[...V.add(w0,V.mul(n,.178)),1],[...V.add(w1,V.mul(n,.17)),1],[...V.add(w1,V.mul(n,-.17)),1],[...V.add(w0,V.mul(n,-.178)),1]],far?D.dark(C.shirt[1],.3):C.shirt[0]);
  if(!far)D.fill([[...V.add(w0,V.mul(n,.178)),1],[...V.add(w1,V.mul(n,.17)),1],[...V.add(w1,V.mul(n,.07)),1],[...V.add(w0,V.mul(n,.07)),1]],C.shirt[1]);}
// ---------------- мир ----------------
let CITY=null;
function mkCity(){CITY=mk(3200,1300);const c=CITY.getContext('2d');let r=17;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  const g=c.createLinearGradient(0,0,0,1300);g.addColorStop(0,'#0a1426');g.addColorStop(.7,'#1b2944');g.addColorStop(1,'#2a3554');c.fillStyle=g;c.fillRect(0,0,3200,1300);
  for(let L=0;L<3;L++){let x=-40;while(x<3240){const bw=60+rnd()*140,bh=(L===0?350:L===1?550:780)*(0.6+rnd()*.8);const col=['#0f1a2e','#0c1526','#09111f'][L];c.fillStyle=col;c.fillRect(x,1300-bh,bw,bh);
    for(let yy=1300-bh+14;yy<1290;yy+=18-L*2)for(let xx=x+6;xx<x+bw-6;xx+=11-L)if(rnd()<.28+L*.05){c.fillStyle=rnd()<.75?`rgba(255,210,150,${.35+L*.2})`:`rgba(170,205,255,${.3+L*.2})`;c.fillRect(xx,yy,4+L,6+L);}
    x+=bw+rnd()*20;}}
  const h=c.createLinearGradient(0,900,0,1300);h.addColorStop(0,'rgba(255,170,110,0)');h.addColorStop(1,'rgba(255,170,110,.12)');c.fillStyle=h;c.fillRect(0,900,3200,400);}
function world(t,R){const c=G2,S=CAM.S,px=x=>CAM.ox+x*S,py=y=>CAM.oy-y*S;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#141b28');g.addColorStop(.75,'#10151f');g.addColorStop(1,'#0c1018');c.fillStyle=g;c.fillRect(0,0,W,H);
  const wy0=py(8.6),wy1=py(2.35),base=py(.62);
  // окна во всю стену: город за стеклом едет медленнее (дальний план)
  for(let k=-4;k<8;k++){const x0=px(k*3.3-1.35),x1=px(k*3.3+1.35);if(x1<-50||x0>W+50)continue;
    c.save();c.beginPath();c.rect(x0,wy0,x1-x0,wy1-wy0);c.clip();const off=-(CAM.cx*S*.3)%1600;c.drawImage(CITY,off-800,wy1-1300*(S/190)*.9,3200*(S/190)*.9,1300*(S/190)*.9);
    const gl=c.createLinearGradient(x0,0,x1,0);gl.addColorStop(0,'rgba(170,200,255,.07)');gl.addColorStop(.5,'rgba(170,200,255,0)');gl.addColorStop(1,'rgba(170,200,255,.05)');c.fillStyle=gl;c.fillRect(x0,wy0,x1-x0,wy1-wy0);c.restore();
    c.fillStyle='#07090e';c.fillRect(x0-9,wy0,18,wy1-wy0);c.fillRect(x1-9,wy0,18,wy1-wy0);c.fillRect((x0+x1)/2-5,wy0,10,wy1-wy0);c.fillRect(x0-9,wy1-6,x1-x0+18,20);
    // отсвет окна на полу
    const fg=c.createLinearGradient(0,base,0,H);fg.addColorStop(0,'rgba(140,175,235,.10)');fg.addColorStop(1,'rgba(140,175,235,0)');c.fillStyle=fg;c.fillRect(x0+10,base,x1-x0-20,H-base);}
  // стена под окнами и плинтус
  c.fillStyle='#121722';c.fillRect(0,wy1+14,W,base-wy1-14);c.fillStyle='rgba(255,255,255,.04)';c.fillRect(0,wy1+14,W,3);
  // пол
  const fl=c.createLinearGradient(0,base,0,H);fl.addColorStop(0,'#1a1e26');fl.addColorStop(1,'#0e1116');c.fillStyle=fl;c.fillRect(0,base,W,H-base);
  c.fillStyle='#0a0c11';c.fillRect(0,base-4,W,8);
  for(const z of[-1.2,-.7,-.2,.35,.95,1.7,2.6]){c.fillStyle='rgba(255,255,255,.025)';c.fillRect(0,CAM.oy+KZ*z*S,W,2);}
  // тёплый свет лампы слева
  const wm=c.createRadialGradient(px(-4.2),py(4.5),20,px(-4.2),py(4.5),S*5);wm.addColorStop(0,'rgba(255,190,120,.16)');wm.addColorStop(1,'rgba(255,190,120,0)');c.fillStyle=wm;c.fillRect(0,0,W,H);
  // торшер
  {const lx=px(-4.2);c.fillStyle='#0b0d12';c.fillRect(lx-4,py(4.3),8,py(0)-py(4.3));c.fillRect(lx-60,py(.05),120,10);
    c.fillStyle='#e9c597';c.beginPath();c.moveTo(lx-70,py(4.3));c.lineTo(lx+70,py(4.3));c.lineTo(lx+45,py(5.1));c.lineTo(lx-45,py(5.1));c.closePath();c.fill();}
}
function shadows(R){const c=G2,S=CAM.S;
  const sh=(x,gy,rx,a)=>{const p=pix([x,gy]);c.save();c.fillStyle=`rgba(0,0,0,${a})`;c.beginPath();c.ellipse(p[0],p[1],rx*S,.075*S,0,0,TAU);c.fill();c.restore();};
  sh(R.H[0],0,.95,.22);
  for(const L of[R.LN,R.LF]){const h=L.A[1]-L.gy-AH;sh(L.A[0]-.15,L.gy,.42-h*.25,Math.max(.06,.32-h*.5));}}
function drawChair(t){const cx=2.99;D.pos(CAM.ox+cx*CAM.S,CAM.oy-.04*CAM.S,CAM.S);D.chair(true);D.pos(CAM.ox+cx*CAM.S,CAM.oy,CAM.S);
  const p=pix([cx,0]);G2.save();G2.fillStyle='rgba(0,0,0,.3)';G2.beginPath();G2.ellipse(p[0],p[1],.75*CAM.S,.07*CAM.S,0,0,TAU);G2.fill();G2.restore();D.chair(false);setCam();}
// ---------------- скелет поверх (стиль rig) ----------------
function drawRig(R){const c=G2,S=CAM.S;c.save();
  const ln=(a,b,col,w)=>{const p=pix(a),q=pix(b);c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();};
  const jt=(a,col,r)=>{const p=pix(a);c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,TAU);c.fill();c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=1.5;c.stroke();};
  const sp='#ffd23f',lg='#5fd3ff',ar='#ff8a5c',hd='#9cff8a';
  const J=[...R.Jw,R.JA];for(let i=0;i<J.length-1;i++)ln(J[i],J[i+1],sp,5);J.forEach(p=>jt(p,sp,7));
  const top=V.add(R.JA,V.rot([-.05,.55],R.th4));ln(R.JA,top,sp,4);jt(top,sp,5);
  for(const[L,a]of[[R.LF,.55],[R.LN,1]]){c.globalAlpha=a;ln(L.H,L.K,lg,5);ln(L.K,L.A,lg,5);const ball=V.add(L.A,footT(BALLX,-.25,L.g,0)),heel=V.add(L.A,footT(.24,-.25,L.g,0)),toe=V.add(L.A,footT(-.62,-.22,L.g,L.tb));
    ln(L.A,ball,lg,4);ln(ball,toe,lg,3);ln(L.A,heel,lg,3);[L.H,L.K,L.A,ball].forEach(p=>jt(p,lg,6));c.globalAlpha=1;}
  for(const[A,a]of[[R.AF,.55],[R.AN,1]]){c.globalAlpha=a;ln(R.Jw[2],A.S,ar,4);ln(A.S,A.El,ar,5);ln(A.El,A.Wr,ar,5);[A.S,A.El,A.Wr].forEach(p=>jt(p,ar,6));
    const h=A.hand,pr=q=>[q[0],q[1]-KZ*(q[2]-h.W[2])];
    for(const F of[...h.fingers,h.thumb]){const P=F.J.map(pr);ln(pr(h.W),P[0],hd,2);for(let i=0;i<3;i++)ln(P[i],P[i+1],hd,2.5);P.forEach(p=>jt(p,hd,3));}
    c.globalAlpha=1;}
  c.restore();}
// ---------------- лист кистей ----------------
function handSheet(t){const c=G2;c.fillStyle='#1b202b';c.fillRect(0,0,W,H);
  const list=[['relax','свободно'],['open','раскрыта'],['pinch','щипок (купюра)'],['grip','хват (край стула)'],['rest','на бедре'],['flat','ладонь (в карман)']];
  list.forEach(([k,nm],i)=>{const cx=270+(i%2)*540,cy=360+Math.floor(i/2)*590;CAM={ox:cx,oy:cy,S:430,cx:0};setCam();
    const tw=[12,40,78,72,86,0][i],wf=[10,0,-20,-28,8,-6][i];const fore=V.nrm([-.25,-1]);
    const h=handFrame([-.02,.42],fore,1,POSE[k],tw,wf,0,0);drawHand(h,false,null,null);
    const n=V.perp(fore),w0=[-.08+.25*.0,.45],w1=V.add(w0,V.mul(fore,-.0));
    {const w0=V.add([-.02,.42],V.mul(fore,-.07)),w1=V.add([-.02,.42],V.mul(fore,.0));D.fill([[...V.add(w0,V.mul(n,.178)),1],[...V.add(w1,V.mul(n,.17)),1],[...V.add(w1,V.mul(n,-.17)),1],[...V.add(w0,V.mul(n,-.178)),1]],D.C.shirt[0]);}
    c.font='600 30px Man';c.fillStyle='rgba(240,240,245,.85)';c.textAlign='center';c.fillText(nm,cx,cy+232);});
  c.font='700 40px Man';c.textAlign='center';c.fillStyle='#ffd23f';c.fillText('Кисть: 16 костей, 15 суставов пальцев',540,90);}
// ---------------- кадр ----------------
CLIP.fonts=['600 30px Man','700 40px Man'];
CLIP.init=async()=>{await loadDuh();mkCity();};
window.D9={rig};
CLIP.draw=(c,t)=>{G2=c;D.setG(c);D.mode('cel');
  if(t>=11)return handSheet(t);
  if(STY==='cmp'){c.fillStyle='#2b2f37';c.fillRect(0,0,W,H);const S0=150;
    D.pos(300,1750,S0);D.walker(t);
    const R=rig(t);CAM={S:S0,ox:800-R.H[0]*S0,oy:1750,cx:R.H[0]};setCam();shadows(R);
    drawLeg(R.LF,true);drawArm(R,R.AF,true,null,0);drawLeg(R.LN,false);const TP=torsoPolys(R,0);drawTorso(R,TP);drawHead(R);drawArm(R,R.AN,false,null,0);
    txt(c,'было · v9.0',270,150,{font:'700 44px Man',fill:'rgba(240,240,245,.9)'});txt(c,'стало · v10',800,150,{font:'700 44px Man',fill:'#ffd23f'});
    txt(c,'рукав и брюки по настоящим размерам · кисть 3D',540,1860,{font:'600 28px Man',fill:'rgba(240,240,245,.7)'});return;}
  const R=rig(t);
  // камера: следит за тазом с запаздыванием и сглаживанием, наезд на приседе, посадка — шире
  let cx=0;for(let k=0;k<9;k++)cx+=PX(t-.42+k*.065);cx/=9;
  const S=trk([[0,168],[2.3,168],[3.2,200],[4.3,200],[5.0,184],[7.0,184],[7.8,174],[9.2,184],[10.6,188]])(t);
  const fy=trk([[0,1700],[2.3,1700],[3.2,1800],[4.3,1800],[5.0,1720],[7.0,1720],[7.8,1700],[9.2,1660],[10.6,1650]])(t);
  const lead=trk([[0,-.45],[2.2,-.55],[3.0,-.75],[4.4,-.6],[5.0,-.35],[7.0,-.35],[8.0,-.6],[9.2,-1.0],[10.6,-1.05]])(t);
  cx+=lead;const hh=1.6*Math.sin(t*1.3)+1.1*Math.sin(t*2.7+1);
  CAM={S,ox:W/2-cx*S+hh,oy:fy+.8*Math.sin(t*1.9),cx};setCam();
  world(t,R);drawChair(t);
  if(t<BILL.grab){const B=billCorners(t,R);const c3=B.c.map(q=>[q[0],q[1],q[2]]);const p0=pix([BILL.x,0]);
    G2.save();G2.fillStyle='rgba(0,0,0,.35)';G2.beginPath();G2.ellipse(p0[0],p0[1]-KZ*BILL.z*S+4,.36*S,.07*S,BILL.yaw*.0,0,TAU);G2.fill();G2.restore();drawBill({c:c3,zr:0});}
  shadows(R);
  const ins=INS(t),inPocket=t>POCKET[0]&&t<POCKET[1];
  const TP=torsoPolys(R,ins);
  drawLeg(R.LF,true);drawArm(R,R.AF,true,null,0);drawLeg(R.LN,false);
  drawTorso(R,TP);drawHead(R);
  drawArm(R,R.AN,false,inPocket?TP.pocka:null,ins);
  if(inPocket)TP.drawFlap();
  if(STY==='rig'){c.save();reset(c);c.fillStyle='rgba(8,10,16,.55)';c.fillRect(0,0,W,H);c.restore();drawRig(R);
    txt(c,'СКЕЛЕТ · 51 КОСТЬ',540,120,{font:'800 44px Man',fill:'#ffd23f'});txt(c,'позвоночник 5 · руки 6 · кисти 32 · ноги 8',540,175,{font:'600 30px Man',fill:'rgba(240,240,245,.85)'});}
  vig(c,.42);grain(c,Math.floor(t*30),.035);};
})();
