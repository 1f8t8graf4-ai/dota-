"use strict";
/* duh10 — Макс, шеф, Юля, Лёша: нормальные кисти, пропорции и спокойные позы (04.12; Андрей на duh9: «с руками ничего не смущает?»,
   «возьми скелет, сделай 2 нормальные руки и нормальные пропорции тела плюс нормальное состояние в пассиве или взаимодействие с объектом
   на столе: руки на столе лежат, либо облокачивается»; «сделай сразу ещё Лёшу, мальчика, и Юлю; шефа не сильно менять — живот побольше»).
   Что поменялось против duh9:
   - кисть — одна плоская форма, пальцы вместе, без ногтей и «16 костей» (в 2D проекция каждой фаланги давала клешню и грабли);
     «висит» и «лежит на столе» — одна форма в двух положениях, переход плавный; обе руки одинаковые, кожа как у лица;
   - колени в стойке прямые (в duh9 мягкий IK сгибал их на 10–16° — «вечный полуприсед»);
   - корпус глубже не в 1,25, а в 1,08 раза (была «бочка»); взгляд при наклоне ниже наклона — шея не уходит вперёд «гусём»;
   - глаза моргают; голова, шея, костюм Макса — принятый duh8.
   Стили: '-' — у стола (Макс стоит → опирается → сидит; шеф сидит); 'rig' — то же со скелетом; 'line' — все четверо в ряд; 'hands' — лист кистей. */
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


// ---------------- персонажи ----------------
// единица — высота головы Макса (с волосами ≈ 1,03); Макс ≈ 7,57 ед. = 181 см (1 ед ≈ 23,9 см) → 7,35 головы
const CHS={
  max:{nm:'Макс',lk:1,ty:1,tx:1.08,ak:1,hs:.975,hk:1,head:'duh8',top:'suit',shoe:'dress',cuff:'shirt',
    legW:[[[0,.42],[.35,.405],[.72,.37]],.335,[[.3,.318],[.7,.302],[1,.29]]],
    armW:[[[0,.305],[.3,.295],[.72,.272]],.255,[[.35,.232],[.75,.208],[1,.19]]]},
  boss:{nm:'Шеф',lk:.985,ty:1,tx:1.18,ak:1,hs:.99,hk:1.06,nd:.1,nx:.02,head:'boss',top:'suit',shoe:'dress',cuff:'shirt',belly:1,
    legW:[[[0,.52],[.35,.49],[.72,.42]],.38,[[.3,.355],[.7,.335],[1,.315]]],
    armW:[[[0,.355],[.3,.345],[.72,.315]],.292,[[.35,.262],[.75,.236],[1,.216]]],
    col:{suit:['#2a2d35','#1b1d23'],lapel:['#31353f','#20232b'],tie:['#5a2027','#3a1419'],pants:['#282b33','#1a1c22']}},
  yulia:{nm:'Юля',lk:.93,ty:.93,tx:1,ak:.92,hs:.93,hk:.86,head:'yulia',top:'jacketW',shoe:'sneak',cuff:'band',
    legW:[[[0,.37],[.35,.33],[.72,.29]],.255,[[.3,.235],[.7,.215],[1,.205]]],
    armW:[[[0,.255],[.3,.245],[.72,.226]],.21,[[.35,.19],[.75,.172],[1,.165]]],
    col:{top:['#4b5441','#333a2c'],pants:['#3a4d68','#27354c'],skin:['#efcbaf','#d2a488'],hair:['#3b2a21','#21160f'],hairH:'#5c4434',
      sh:['#dcd8d0','#aaa59c'],sole:'#f3f1ec',lip:'#b06a5c',brow:'#3a2820',feat:'#33221c'}},
  lesha:{nm:'Лёша',lk:.64,ty:.72,tx:.84,ak:.66,hs:.80,hk:.64,nd:.1,nx:.06,head:'boy',top:'tee',shoe:'sneak',cuff:'band',
    legW:[[[0,.34],[.35,.32],[.72,.28]],.24,[[.3,.225],[.7,.21],[1,.195]]],
    armW:[[[0,.215],[.3,.205],[.72,.185]],.172,[[.35,.158],[.75,.143],[1,.133]]],
    col:{top:['#5e7f8c','#435e69'],stripe:'#d8dee0',pants:['#3d424c','#2a2e36'],skin:['#f1d0b6','#d6aa8f'],hair:['#7b5a3d','#573d27'],hairH:'#9a7652',
      sh:['#2f3a58','#1e263c'],sole:'#eceae4',lip:'#c07f6e',brow:'#6a4c33',feat:'#3a2a22'}}};
function mkRest(ch){const lk=ch.lk,ty=ch.ty,tx=ch.tx,hr=ch.hs/.975,hip=3.95*lk;
  Object.assign(ch,{LT:1.88*lk,LS:1.82*lk,AH:.25*lk,AU:1.40*ch.ak,AF:1.13*ch.ak,hip,
    R0:[0,hip],R1:[.15*tx,hip+.5*ty],R2:[.12*tx,hip+1.25*ty],R3:[.02*tx,hip+2.35*ty],RSH:[.06*tx,hip+1.99*ty]});
  ch.RH=V.add(ch.R3,[-.21*hr+(ch.nx||0),.19*hr-(ch.nd||0)]);ch.RA=V.add(ch.R3,[.08*hr+(ch.nx||0),.5*hr-(ch.nd||0)]);ch.top_y=ch.RH[1]+1.105*ch.hs;}
for(const k in CHS)mkRest(CHS[k]);
// цвета: у Макса — принятые duh8
function pal(ch){const C=D.C,c=ch.col||{};return{suit:c.suit||C.suit,lapel:c.lapel||C.lapel,tie:c.tie||C.tie,pants:c.pants||C.pants,shirt:C.shirt,
  skin:c.skin||C.skin,top:c.top,sh:c.sh||C.shoe,sole:c.sole||C.sole,seam:C.seam,stripe:c.stripe,hair:c.hair,hairH:c.hairH,lip:c.lip,brow:c.brow,feat:c.feat};}

// ---------------- кисть: ладонь + 4 пальца + большой палец, между пальцами — настоящие просветы ----------------
// (Андрей: «между пальцами пробелы, а у тебя прикреплены чёрточки», «что это за перчатка») — никаких линий-швов:
// каждый палец — своя сужающаяся форма с костяшкой у основания и круглым кончиком, к кончикам пальцы расходятся.
// локально: u — от запястья к кончикам, v — к большому пальцу, когда висит; вверх (тыльная сторона), когда лежит на столе.
// длина кисти .78 — 0,76 высоты головы. «Висит» и «лежит» — одни и те же части в двух положениях, переход плавный.
const HP={
  // висит: чуть повёрнута ладонью назад — видно тыльную сторону и согнутые пальцы, кончики загибаются вперёд к ладони, большой палец спереди
  hang:{palm:[[0,.105],[.14,.125],[.28,.118],[.355,.095],[.385,.07],[.395,.045],[.403,.018],[.406,-.012],[.398,-.04],[.388,-.066],[.372,-.092],[.24,-.12],[.10,-.112],[0,-.105]],
    th:{c:[[.06,.10],[.18,.15],[.29,.162],[.385,.15]],w:[.058,.035]},
    f:[{c:[[.34,.068],[.50,.072],[.615,.056],[.665,.022]],w:[.046,.033]},{c:[[.36,.014],[.535,.014],[.65,-.006],[.70,-.042]],w:[.047,.034]},
       {c:[[.355,-.04],[.52,-.043],[.625,-.064],[.67,-.098]],w:[.045,.033]},{c:[[.34,-.087],[.475,-.092],[.565,-.112],[.60,-.142]],w:[.04,.03]}]},
  // лежит на столе: куполом — костяшки вверх, кончики пальцев и основание ладони касаются стола
  flat:{palm:[[0,.12],[.14,.15],[.28,.165],[.355,.165],[.385,.15],[.40,.13],[.41,.105],[.412,.075],[.405,.045],[.395,.015],[.375,-.03],[.24,-.065],[.10,-.07],[0,-.065]],
    th:{c:[[.08,.03],[.18,.05],[.27,.055],[.33,.05]],w:[.03,.024]},
    f:[{c:[[.36,.135],[.52,.128],[.63,.09],[.68,.035]],w:[.042,.032]},{c:[[.38,.105],[.55,.098],[.665,.055],[.71,-.005]],w:[.043,.033]},
       {c:[[.37,.07],[.535,.06],[.645,.018],[.685,-.035]],w:[.041,.032]},{c:[[.355,.03],[.50,.018],[.595,-.02],[.63,-.052]],w:[.037,.029]}]}};
const HSIDE=[[0,-.065],[.10,-.07],[.24,-.065],[.37,-.04],[.36,-.018],[.24,-.04],[.10,-.044],[0,-.038]];
// палец: плавная линия через суставы (Катмулл-Ром), к кончику тоньше, у основания — костяшка, кончик круглый
function fingerPoly(c,w0,w1){const n=c.length,S=[];
  const P=i=>c[Math.max(0,Math.min(n-1,i))];
  for(let i=0;i<n-1;i++)for(let j=0;j<5;j++){const t=j/5,p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2),t2=t*t,t3=t2*t;
    S.push([.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3),
            .5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)]);}
  S.push(c[n-1]);const m=S.length,L=[],Rr=[];
  const dir=i=>V.nrm(V.sub(S[Math.min(m-1,i+1)],S[Math.max(0,i-1)]));
  for(let i=0;i<m;i++){const d=dir(i),nn=[-d[1],d[0]],w=mix(w0,w1,Math.pow(i/(m-1),.85));L.push(V.add(S[i],V.mul(nn,w)));Rr.push(V.sub(S[i],V.mul(nn,w)));}
  const dt=dir(m-1),a0=Math.atan2(dt[1],dt[0]),tip=[];for(let i=1;i<6;i++){const a=a0+Math.PI/2-Math.PI*i/6;tip.push([S[m-1][0]+Math.cos(a)*w1,S[m-1][1]+Math.sin(a)*w1]);}
  const db=dir(0),b0=Math.atan2(db[1],db[0]),base=[];for(let i=1;i<6;i++){const a=b0-Math.PI/2-Math.PI*i/6;base.push([S[0][0]+Math.cos(a)*w0,S[0][1]+Math.sin(a)*w0]);}
  const out=[...L,...tip,...Rr.slice().reverse(),...base];out.L=L;out.R=Rr;out.tip=tip;return out;}
function handGeo(h){const k=ss(0,1,h.k),A=HP.hang,B=HP.flat,lp=(a,b)=>a.map((p,i)=>[mix(p[0],b[i][0],k),mix(p[1],b[i][1],k)]);
  const f=h.lift||[0,0,0,0];   // кончики пальцев приподняты (указательный, средний, безымянный, мизинец)
  const fin=(a,b,li)=>{const c=lp(a.c,b.c);for(let j=1;j<c.length;j++)c[j][1]+=li*j/(c.length-1);return{c,w:[mix(a.w[0],b.w[0],k),mix(a.w[1],b.w[1],k)]};};
  const d=h.d,m=[d[1],-d[0]],s=h.s,W2=p=>[h.W[0]+(d[0]*p[0]+m[0]*p[1])*s,h.W[1]+(d[1]*p[0]+m[1]*p[1])*s];
  const F=A.f.map((a,i)=>fin(a,B.f[i],f[i])),T=fin(A.th,B.th,0);
  const fp=(q)=>{const P=fingerPoly(q.c,q.w[0],q.w[1]),o=P.map(W2);o.L=P.L.map(W2);o.R=P.R.map(W2);o.tip=P.tip.map(W2);return o;};
  return{palm:lp(A.palm,B.palm).map(W2),th:fp(T),f:F.map(fp),side:HSIDE.map(W2),W2,k};}
function drawHand(h,col,far){const g=handGeo(h),sk=far?[D.dark(col[0],.2),D.dark(col[1],.2)]:col,o=.012*h.s;
  // вся кисть — один силуэт и одна тень; пальцы различаются выемками силуэта и короткой тенью от среднего сустава к кончику
  const U=new Path2D();U.addPath(D.path(g.palm));U.addPath(D.path(g.th));for(const f of g.f)U.addPath(D.path(f));
  G2.fillStyle=sk[1];G2.fill(U);G2.save();G2.clip(U);G2.translate(-o*1.2*CAM.S,o*.75*CAM.S);G2.fillStyle=sk[0];G2.fill(U);G2.restore();
  G2.save();G2.clip(U);
  if(g.k>.05){G2.globalAlpha=Math.min(1,g.k*1.1)*.8;D.fill(g.side,sk[1]);G2.globalAlpha=1;}
  const ln=rgba(D.dark(sk[1],.18),.6),wl=.0085*h.s;
  for(let i=1;i<4;i++){const f=g.f[i],n=f.L.length,a0=Math.floor(n*.42);D.line([...f.L.slice(a0),...f.tip.slice(0,3)],wl,ln);}
  if(g.k<.5){const t=g.th,n=t.R.length;G2.globalAlpha=1-g.k*2;D.line(t.R.slice(Math.floor(n*.25)),wl,ln);G2.globalAlpha=1;}
  G2.restore();return U;}

// ---------------- скелет на позу ----------------
function ik2(A,T,l1,l2,sgn,soft=0){const d=V.sub(T,A);let L=V.len(d);const lm=l1+l2,ds=lm*(1-soft);
  if(soft>0&&L>ds){const r=lm-ds;L=ds+r*(1-Math.exp(-(L-ds)/r));}
  L=cl(L,Math.abs(l1-l2)+1e-3,lm-1e-4);const dn=V.nrm(d);
  const a=Math.acos(cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1));const E=V.add(A,V.mul(dn,L));
  let d1=V.rot(dn,a),J=V.add(A,V.mul(d1,l1)),d2=V.nrm(V.sub(E,J));
  if(Math.sign(V.cross(d1,d2))!==sgn){d1=V.rot(dn,-a);J=V.add(A,V.mul(d1,l1));d2=V.nrm(V.sub(E,J));}
  return{J,E,d1,d2};}
const FAR={dx:.05,gy:.08};   // дальняя сторона чуть выше и сзади — та же «камера сверху», что у пола
// P: hx, hy (если нет — по ногам, колени прямые), tl (наклон, °), hinge (0 — спина круглится, 1 — наклон от таза), look (°),
//    fn/ff — щиколотки [x, y], dn/df — опускание бедра (свободная нога), br — фаза дыхания, an/af — руки
function build(ch,P){const R={ch,P};
  const hx=P.hx,Lm=(ch.LT+ch.LS)*.9995;
  const reach=(f,o)=>f[1]-o+Math.sqrt(Math.max(0,Lm*Lm-(f[0]-hx-(o?FAR.dx:0))**2));
  let hy=P.hy!=null?P.hy:Math.min(reach(P.fn,0),reach(P.ff,FAR.gy));
  const br=Math.sin(P.br||0);hy+=.004*br;
  R.H=[hx,hy];
  const tl=(P.tl||0)*DG,hg=P.hinge||0;
  const th0=tl*mix(.32,.82,hg),th1=tl*mix(.66,.93,hg),th2=tl-.01*br;
  const J0=R.H,J1=V.add(J0,V.rot(V.sub(ch.R1,ch.R0),th0)),J2=V.add(J1,V.rot(V.sub(ch.R2,ch.R1),th1)),J3=V.add(J2,V.rot(V.sub(ch.R3,ch.R2),th2));
  const look=(P.look||0)*DG,th3=th2+.42*(look-th2),th4=look;
  const JA=V.add(J3,V.rot(V.sub(ch.RA,ch.R3),th3));
  R.Jr=[ch.R0,ch.R1,ch.R2,ch.R3];R.Jw=[J0,J1,J2,J3];R.th=[th0,th1,th2,th3];R.th4=th4;R.JA=JA;
  const leg=(f,far)=>{const Hp=[hx+(far?FAR.dx:0),hy+(far?FAR.gy:0)-(far?(P.df||0):(P.dn||0))];const ik=ik2(Hp,f,ch.LT,ch.LS,1,0);
    return{H:Hp,K:ik.J,A:f,d1:ik.d1,d2:ik.d2,gy:far?FAR.gy:0,g:0,tb:0,fr:far?(P.frf||0):(P.frn||0)};};
  R.LN=leg(P.fn,false);R.LF=leg(P.ff,true);
  const sh=far=>{let p=V.add(J2,V.rot(V.sub(ch.RSH,ch.R2),th2));p[1]+=.012*br;if(far)p=V.add(p,V.rot([.06,.03],th2));return p;};
  R.SN=sh(false);R.SF=sh(true);
  R.AN=arm(ch,R,R.SN,P.an,false);R.AF=arm(ch,R,R.SF,P.af,true);
  return R;}
// рука: a1 — плечо от вертикали вперёд (°), e — локоть (°); w — доля «по точке» T (запястье); k — кисть висит (0) / лежит (1)
function arm(ch,R,S,A,far){const lean=R.th[2];
  const a1=(A.a1||0)*DG+lean*.2,a2=a1+(A.e||10)*DG;
  const fk={d1:[-Math.sin(a1),-Math.cos(a1)],d2:[-Math.sin(a2),-Math.cos(a2)]};
  let d1=fk.d1,d2=fk.d2;
  if(A.w>0&&A.T){const ik=ik2(S,A.T,ch.AU,ch.AF,-1,.04);
    const ang=v=>Math.atan2(v[1],v[0]),la=(a,b)=>{let d=b-a;while(d>Math.PI)d-=TAU;while(d<-Math.PI)d+=TAU;return a+d*A.w;};
    const b1=la(ang(fk.d1),ang(ik.d1)),b2=la(ang(fk.d2),ang(ik.d2));d1=[Math.cos(b1),Math.sin(b1)];d2=[Math.cos(b2),Math.sin(b2)];}
  const El=V.add(S,V.mul(d1,ch.AU)),Wr=V.add(El,V.mul(d2,ch.AF));
  const k=A.k||0,ha=Math.atan2(d2[1],d2[0])+(A.dev||0)*DG,fa=(A.dir!=null?A.dir:180)*DG;
  let da=fa-ha;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;const hd=ha+da*ss(0,1,k);
  const hand={W:V.add(Wr,V.mul(d2,.02*ch.hk)),d:[Math.cos(hd),Math.sin(hd)],k,s:ch.hk,lift:A.lift};
  return{S,El,Wr,d1,d2,hand};}

// ---------------- рисование ----------------
let G2=null,CAM=null;
const pix=p=>[CAM.ox+p[0]*CAM.S,CAM.oy-p[1]*CAM.S];
function setCam(){D.pos(CAM.ox,CAM.oy,CAM.S);}
const DK=c=>[D.dark(c[0],.34),D.dark(c[1],.34)];
function rigid(rest,now,ang,fn){const a=pix(now),b=pix(rest);G2.save();G2.translate(a[0],a[1]);G2.rotate(-ang);G2.translate(-b[0],-b[1]);fn();G2.restore();}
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

// обувь: туфли (Макс, шеф) и кеды (Юля, Лёша); s — размер стопы
function drawShoe(L,far,ch,pl){const s=ch.lk,fr=(L.fr||0)*DG,fc=Math.cos(fr),fs=Math.sin(fr),T2=pts=>pts.map(([x,y,k])=>[L.A[0]+(x*fc-y*fs)*s,L.A[1]+(x*fs+y*fc)*s,k]);   // fr — стопа на носок (+) / пятка на полу, носок вверх (−)
  if(ch.shoe==='sneak'){const up=far?DK(pl.sh):pl.sh;
    D.cel(T2([[.23,-.16,1],[.25,-.02],[.21,.08],[.13,.12],[-.02,.13],[-.16,.09],[-.30,.03],[-.44,-.02],[-.55,-.06],[-.61,-.10],[-.62,-.15,1]]),up,.03,.02);
    D.fill(T2([[-.635,-.13,1],[-.625,-.205],[-.56,-.25,1],[.20,-.25,1],[.262,-.21],[.255,-.14,1]]),far?D.dark(pl.sole,.4):pl.sole);
    if(!far){D.line(T2([[-.6,-.18],[.22,-.18]]),.01,'rgba(0,0,0,.18)');D.line(T2([[-.05,.115],[-.2,.065],[-.32,.005]]),.012,D.dark(pl.sh[1],.3));}
    return;}
  const up=T2([[.235,-.2,1],[.245,-.03],[.2,.06],[.13,.1],[-.02,.115],[-.17,.07],[-.3,.01],[-.42,-.04],[-.53,-.09],[-.6,-.135],[-.63,-.175],[-.625,-.195,1],[-.4,-.212],[.0,-.205]]);
  D.cel(up,far?DK(pl.sh):pl.sh,.03,.02);const so=far?'#070605':pl.sole;
  D.fill(T2([[-.625,-.19,1],[-.615,-.232],[-.5,-.25,1],[-.36,-.25],[-.24,-.232],[-.1,-.215],[-.02,-.215,1],[-.02,-.19,1],[-.3,-.198],[-.5,-.205]]),so);
  D.fill(T2([[.0,-.2,1],[.245,-.2,1],[.24,-.25,1],[.03,-.25,1]]),so);
  if(!far){D.line(T2([[-.06,.1],[-.2,.03],[-.27,-.06],[-.3,-.15]]),.008,'#120e0b');D.line(T2([[-.34,-.03],[-.45,-.075],[-.55,-.118]]),.014,'rgba(110,92,78,.85)');}}
function drawLeg(L,far,ch,pl){const pc=far?DK(pl.pants):pl.pants,s=ch.lk;
  drawShoe(L,far,ch,pl);
  const hem=V.add(L.A,V.mul(L.d2,.02*s));const w=ch.legW;
  const lb=limb(L.H,L.K,hem,w[0],w[1],w[2],{cap:true,capK:1,bunch:.9});
  D.cel(lb.poly,pc,.045*s,0);
  folds(lb,far?'rgba(8,10,16,.55)':D.dark(pl.pants[1],.35),22,3,.9*s);
  if(!far){const c=V.add(L.K,V.mul(lb.n2,lb.cv*w[1]*.9));D.line([V.add(c,V.mul(lb.d2,.05*s)),V.add(c,V.mul(lb.d2,.45*s))],.008,'rgba(90,100,125,.35)');
    const h0=V.add(hem,V.mul(L.d2,-.12*s));D.line([V.add(h0,V.mul(lb.n2,w[2][2][1]*.9)),V.add(V.add(h0,V.mul(L.d2,.05*s)),V.mul(lb.n2,-w[2][2][1]*.7))],.01,D.dark(pl.pants[1],.3));
    if(ch.shoe==='sneak'&&ch.top==='jacketW'){D.line([V.add(V.add(L.K,V.mul(lb.n2,-w[1]*.55)),V.mul(lb.d2,.1)),V.add(V.add(hem,V.mul(lb.n2,-w[2][2][1]*.55)),V.mul(lb.d2,-.05))],.008,'rgba(200,170,110,.35)');}}}   // шов джинсов
// туловище: контур в «размерах Макса», натянут на кости позвоночника каждого героя
const TJ0=[[-.23,2.52,1],[-.42,2.38],[-.50,2.05],[-.49,1.6],[-.43,1.05],[-.44,.45],[-.47,-.18,1],[.40,-.22,1],[.43,.25],[.38,.85],[.42,1.4],[.45,1.95],[.41,2.36],[.25,2.665],[0,2.6]];
const COLLAR=[[-.16,2.585,1],[-.10,2.63,1],[.02,2.695],[.14,2.755],[.25,2.81,1],[.28,2.735,1],[.12,2.655],[-.02,2.6]];
const JCOL=[[-.02,2.62],[.16,2.665],[.29,2.72,1],[.34,2.45],[.18,2.5],[0,2.57]];
const SHIRT=[[-.21,2.575],[-.11,2.585],[-.13,2.47],[-.27,2.45]],TIE=[[-.27,2.46],[-.215,2.475],[-.235,2.34],[-.29,2.31]];
const LAPEL=[[-.23,2.52],[-.09,2.565],[-.17,2.31],[-.33,2.0],[-.445,1.76],[-.475,1.96],[-.43,2.26],[-.33,2.47]];
const POCK=[[-.40,.95],[-.08,.92]],SEAM=[[.29,1.45],[.28,1.1],[.30,.2]],FLAP=[[-.43,.97,1],[-.06,.94,1],[-.06,.83],[-.43,.85]];
const YJ=[[-.22,2.40,1],[-.30,2.36],[-.38,2.24],[-.47,2.02],[-.45,1.80],[-.36,1.62],[-.31,1.35],[-.33,1.05],[-.38,.62],[-.41,.25],[-.43,-.12,1],[.44,-.14,1],[.50,.28],[.44,.70],[.31,1.20],[.30,1.55],[.36,1.95],[.33,2.30],[.18,2.47],[.0,2.47,1]];
const BJ=[[-.14,2.56,1],[-.26,2.45],[-.40,2.18],[-.44,1.80],[-.45,1.30],[-.47,.85],[-.44,.35],[-.41,-.12,1],[.40,-.14,1],[.42,.35],[.38,.85],[.38,1.40],[.43,1.95],[.40,2.40],[.24,2.64],[0,2.66]];
function skinW(y){const wn=ss(6.3,6.52,y)*.6;let wp=1-ss(4.25,4.65,y),wt=ss(4.95,5.4,y),wl=Math.max(0,1-wp-wt);const s=wp+wl+wt;return[wp/s*(1-wn),wl/s*(1-wn),wt/s*(1-wn),wn];}
function bulge(ch,x,yn){if(!ch.belly)return x;const b=Math.exp(-(((yn-4.62)/.8)**2)),c=Math.exp(-(((yn-5.75)/.6)**2));return x-(.3*b+.06*c)*cl((-x-.05)/.25)+(x>.2?.05*b:0);}
function skinP(R,p,sx=true){const ch=R.ch,yn=p[1]+3.75,w=skinW(yn);const x0=bulge(ch,p[0],yn);
  const q=[x0*(sx?ch.tx:1),ch.hip+(yn-3.95)*ch.ty];let X=0,Y=0;
  for(let k=0;k<4;k++){if(!w[k])continue;const r=V.add(R.Jw[k],V.rot(V.sub(q,R.Jr[k]),R.th[k]));X+=w[k]*r[0];Y+=w[k]*r[1];}
  return p.length>2?[X,Y,p[2]]:[X,Y];}
const NECK=[[-.06,.08],[.06,.17],[.36,.36],[.42,.2],[.46,0],[.53,-.44,1],[.04,-.46,1],[-.01,-.2],[-.055,-.02]],JAWSH=[[-.02,.075],[.08,.14],[.19,.25],[.26,.28],[.21,.2],[.10,.09],[0,.04]];
function headPt(R,p){const ch=R.ch;return V.add(R.JA,V.rot(V.sub([ch.RH[0]+p[0]*ch.hs,ch.RH[1]+p[1]*ch.hs],ch.RA),R.th4));}
function neckPt(R,p,k){const ch=R.ch,x=.27+(p[0]-.27)*k,q=[ch.RH[0]+x*ch.hs,ch.RH[1]+p[1]*ch.hs],w=ss(-.2,.18,p[1]);
  const a=V.add(R.JA,V.rot(V.sub(q,ch.RA),R.th4)),b=V.add(R.Jw[3],V.rot(V.sub(q,ch.R3),R.th[3]));return[...V.lerp(b,a,w),p[2]];}
function drawTorso(R,pl){const ch=R.ch,sk=a=>a.map(p=>skinP(R,p)),sk0=a=>a.map(p=>skinP(R,p,false));
  const nk=ch.belly?1.1:{suit:1,jacketW:.95,tee:.95}[ch.top];
  const NP=NECK.map(p=>neckPt(R,p,nk));D.cel(NP,pl.skin,.04,0);jawShade(R,pl,NP);

  if(ch.top==='suit'){
    D.cel(sk0(COLLAR),pl.shirt,.012,.008);
    const T=sk(TJ0);D.cel(T,pl.suit,.05,.02);
    D.fill(sk(JCOL),pl.lapel[1]);D.cel(sk(SHIRT),pl.shirt,.015,.01);D.fill(sk(TIE),pl.tie[0]);D.cel(sk(LAPEL),pl.lapel,.02,.01);
    D.line(sk(SEAM),.009,'rgba(26,31,42,.32)');if(!ch.belly){D.cel(sk(FLAP),pl.suit,.012,.012);D.line(sk(POCK),.012,pl.seam);}
    if(ch.belly){const P=D.path(T);G2.save();G2.clip(P);   // пиджак тянет на животе: пуговица и складки от неё
      const b=skinP(R,[-.80,.78]);D.ell(b[0]+.05,b[1],.022,.022,'#15181f');
      for(const[a,c]of[[[-.78,.84],[-.52,1.02]],[[-.78,.74],[-.5,.62]],[[-.74,.92],[-.56,1.2]]])D.line([skinP(R,a),skinP(R,c)],.01,'rgba(10,12,16,.45)');G2.restore();}
    return;}
  if(ch.top==='jacketW'){const T=sk(YJ);
    D.cel(T,pl.top,.05,.02);
    D.line(sk([[-.40,.62],[-.12,.58]]),.012,'rgba(18,20,14,.6)');D.line(sk([[.25,2.05],[.2,1.2],[.27,-.08]]),.008,'rgba(18,20,14,.32)');
    D.line(sk([[-.42,.02],[.45,.0]]),.01,'rgba(18,20,14,.4)');return;}
  if(ch.top==='tee'){const T=sk(BJ);D.cel(T,pl.top,.05,.02);
    const P=D.path(T);G2.save();G2.clip(P);for(const y of[1.72,1.52])D.fill(sk([[-.6,y,1],[.6,y,1],[.6,y-.08,1],[-.6,y-.08,1]]),rgba(pl.stripe,.75));G2.restore();
    D.cel(sk0([[-.15,2.53,1],[-.12,2.63],[.08,2.67],[.24,2.65],[.29,2.605],[.315,2.535,1],[.255,2.545],[.08,2.58],[-.05,2.555]]),pl.top.map(c=>D.dark(c,.15)),.01,.01);
    D.line(sk([[-.42,.0],[.41,-.02]]),.012,'rgba(10,20,24,.35)');}}
// глаз закрывается: веко цветом кожи сверху вниз по белку, ресницы — краем века
function lid(al,lash,b,skin,feat,w=.02){if(b<=.02)return;const P=D.path(al);const ys=al.map(p=>p[1]),xs=al.map(p=>p[0]);
  const top=Math.max(...ys)+.012,bot=Math.min(...ys)-.006,yb=top-(top-bot)*b;
  G2.save();G2.clip(P);D.fill([[Math.min(...xs)-.03,top+.03,1],[Math.max(...xs)+.03,top+.03,1],[Math.max(...xs)+.03,yb,1],[Math.min(...xs)-.03,yb,1]],skin);G2.restore();
  D.line(lash.map(([x,y])=>[x,mix(y,yb+.004,b)]),w,feat);}
const AL8=[[-.27,.505,true],[-.245,.524],[-.19,.522],[-.175,.506,true],[-.21,.489],[-.25,.492]],LA8=[[-.275,.502],[-.245,.53],[-.185,.526],[-.17,.51]];
// ухо: завиток и раковина, мочка; s — размер, c — центр (в единицах головы)
function ear(sk,s,c){const T=pts=>pts.map(([x,y])=>[c[0]+(x-.13)*s,c[1]+(y-.47)*s]);
  D.cel(T([[.075,.41],[.08,.50],[.10,.575],[.15,.6],[.19,.555],[.198,.47],[.18,.405],[.15,.365],[.115,.35],[.088,.37]]),[sk[0],sk[1]],.008,.004);
  D.fill(T([[.103,.43],[.108,.52],[.135,.555],[.163,.525],[.168,.465],[.15,.42],[.125,.405]]),rgba(sk[1],.85));
  D.line(T([[.115,.555],[.15,.575],[.178,.54]]),.008,rgba(D.dark(sk[1],.15),.6));}
function headDuh(R,pl,blink){const ch=R.ch,C=D.C,keep=[C.hair,C.hairH,C.brow];
  if(ch.head==='boss'){C.hair=['#a7a6a4','#7c7b7a'];C.hairH='#cfcdc9';C.brow='#6f6c69';}
  rigid(ch.RA,R.JA,R.th4,()=>D.inLocal(ch.RH[0],ch.RH[1],ch.hs,()=>{D.headSide(false);lid(AL8,LA8,blink,C.skin[0],C.feat);
    G2.save();G2.clip(D.path(DUH8_S0));D.fill(DUH8_JC,C.skin[0]);D.fill(DUH8_JW,C.skin[0]);G2.restore();
    {const P=new Path2D();P.addPath(D.path([[-1,-1],[1,-1],[1,1.5],[-1,1.5]]));P.addPath(D.path(DUH8_S0));G2.save();G2.clip(P,'evenodd');
     D.fill([[.05,.1],[.1,.135],[.14,.18],[.18,.215],[.16,.11],[.1,.075],[.05,.08]],mixc(C.skin[0],C.skin[1],.62));G2.restore();}   // клин duh8 у угла челюсти — внутри головы убран, тень одна (jawShade)
    if(ch.head==='boss'){const DC=[[-.19,.055],[-.15,.05],[-.08,.062],[0,.075],[.015,-.02],[-.02,-.075],[-.1,-.055],[-.155,-.02],[-.19,.022]];
      D.fill(DC,mixc(C.skin[0],C.skin[1],.62));D.line([[-.18,.05],[-.12,.046],[-.06,.058]],.007,rgba(C.skinD,.3));   // второй подбородок — в тени под челюстью, одной плотной формой   // второй подбородок — плотной кожей, тень снизу внутри него
      D.line([[-.29,.40],[-.25,.31],[-.235,.24]],.012,rgba(C.skinD,.5));ear(C.skin,1.15,[.13,.47]);
      D.line([[.05,.9],[.25,.97]],.01,rgba('#8a8986',.7));D.line([[.3,.82],[.45,.7]],.01,rgba('#8a8986',.6));}}));   // носогубка, ухо, пряди
  [C.hair,C.hairH,C.brow]=keep;
}
// Юля: мягкий профиль, длинные прямые тёмные волосы с пробором посередине, прядь закрывает ухо
function headY(pl,blink){
  const S0=[[-.165,.065],[-.205,.085],[-.233,.115],[-.252,.15],[-.25,.175],[-.236,.193],[-.258,.208],[-.282,.222],[-.282,.238],[-.268,.246,true],[-.295,.254],[-.31,.268],[-.305,.282],[-.318,.29],[-.338,.312],[-.322,.34],[-.282,.43],[-.262,.50,true],[-.282,.585],[-.287,.72],[-.226,.86],[-.04,.95],[.2,.935],[.39,.83],[.455,.64],[.44,.45],[.38,.33],[.22,.265],[.13,.18],[.10,.14],[.065,.108],[0,.088],[-.08,.074],[-.14,.066]];
  D.cel(S0,pl.skin,.028,.012);
  D.fill([[-.284,.585],[-.22,.61],[-.158,.603],[-.152,.592],[-.22,.597],[-.278,.575]],pl.brow);
  const al=[[-.258,.502,true],[-.235,.521],[-.19,.519],[-.172,.505,true],[-.205,.49],[-.24,.492]];
  const P=D.fill(al,'#f2ece6');G2.save();G2.clip(P);D.ell(-.232,.505,.019,.028,'#3b2a20');G2.restore();
  const lash=[[-.262,.5],[-.235,.527],[-.18,.524],[-.158,.514]];D.line(lash,.022,pl.feat);D.line([[-.166,.515],[-.146,.527]],.011,pl.feat);
  lid(al,lash,blink,pl.skin[0],pl.feat,.022);
  D.fill([[-.268,.247],[-.295,.254],[-.31,.268],[-.296,.27],[-.27,.258],[-.25,.252]],pl.lip);D.fill([[-.268,.245],[-.282,.238],[-.282,.222],[-.262,.212],[-.248,.228],[-.25,.243]],rgba(pl.lip,.85));
  D.line([[-.268,.246],[-.245,.247],[-.228,.243]],.009,D.dark(pl.lip,.35));D.ell(-.302,.302,.017,.008,rgba(pl.skin[1],.9));
  const H=[[-.27,.79],[-.305,.90],[-.225,1.02],[-.03,1.09],[.22,1.07],[.43,.95],[.53,.75],[.56,.50],[.585,.20],[.605,-.12],[.62,-.38],[.655,-.62],[.675,-.82],[.63,-.98,true],[.57,-.88],[.52,-1.02,true],[.46,-.86],[.40,-.95,true],[.36,-.72],[.31,-.40],[.27,-.05],[.235,.28],[.2,.50],[.12,.62],[0,.66],[-.12,.72],[-.2,.76]];
  D.cel(H,pl.hair,.035,.02);
  ear(pl.skin,.95,[.13,.47]);
  D.line([[-.2,.93],[-.03,1.03],[.2,1.03]],.014,pl.hairH);D.line([[.4,.66],[.46,.1],[.53,-.5],[.56,-.8]],.011,rgba(pl.hair[1],.9));D.line([[.3,.40],[.33,-.1],[.39,-.7]],.009,rgba(pl.hairH,.5));}
// Лёша (≈ 8 лет): большой лоб, маленькое лицо, курносый, чёлка
function headB(pl,blink){
  const S0=[[-.15,.085],[-.19,.105],[-.214,.14],[-.222,.172],[-.212,.192],[-.232,.21],[-.236,.226],[-.224,.238,true],[-.25,.247],[-.262,.262],[-.258,.274],[-.27,.282],[-.302,.312],[-.29,.34],[-.258,.40],[-.246,.46,true],[-.272,.54],[-.30,.68],[-.272,.84],[-.13,.98],[.08,1.03],[.30,.98],[.47,.84],[.53,.64],[.50,.44],[.42,.31],[.22,.25],[.12,.17],[.08,.13],[.04,.11],[-.02,.095],[-.09,.085]];
  D.cel(S0,pl.skin,.028,.012);
  D.fill([[-.272,.548],[-.2,.565],[-.152,.56],[-.15,.55],[-.2,.552],[-.268,.538]],pl.brow);
  const al=[[-.252,.462,true],[-.228,.487],[-.175,.486],[-.157,.47,true],[-.19,.451],[-.232,.452]];
  const P=D.fill(al,'#f3eee8');G2.save();G2.clip(P);D.ell(-.224,.469,.024,.033,'#3e2b1f');G2.restore();
  const lash=[[-.252,.462],[-.228,.489],[-.175,.488],[-.158,.472]];D.line(lash,.012,pl.feat);lid(al,lash,blink,pl.skin[0],pl.feat,.012);
  D.line([[-.236,.238],[-.214,.24],[-.196,.236]],.011,D.dark(pl.lip,.25));D.line([[-.232,.222],[-.214,.226]],.007,rgba(pl.skin[1],.8));D.ell(-.268,.296,.015,.007,rgba(pl.skin[1],.9));
  ear(pl.skin,.92,[.12,.39]);
  const H=[[-.265,.70],[-.32,.82],[-.255,.97],[-.08,1.07],[.15,1.095],[.38,1.02],[.52,.86],[.565,.66],[.535,.44],[.48,.32],[.44,.23],[.41,.19,true],[.37,.21],[.31,.26],[.265,.34],[.24,.46],[.205,.56],[.17,.50],[.13,.52],[.09,.60],[0,.64],[-.10,.645],[-.19,.65],[-.25,.66]];
  D.cel(H,pl.hair,.035,.02);D.line([[-.18,.9],[0,1.0],[.2,1.0]],.014,pl.hairH);D.line([[-.2,.67],[-.08,.68],[.04,.66]],.008,rgba(pl.hair[1],.6));}
// тень под челюстью: одна плотная фигура-клин на шее (рисуется до головы — голова и волосы закрывают верх), обрезана по шее
const JSH=[[-.06,.12],[.1,.2],[.22,.33],[.42,.36],[.44,.2],[.3,.125],[.15,.06],[.03,.018],[-.05,.03]];
function jawShade(R,pl,NP){G2.save();G2.clip(D.path(NP));D.fill(JSH.map(p=>headPt(R,p)),mixc(pl.skin[0],pl.skin[1],.62));G2.restore();}
const DUH8_S0=[[-.185,.052],[-.218,.074],[-.234,.11],[-.252,.15],[-.238,.185],[-.266,.222],[-.258,.262],[-.33,.266],[-.368,.284],[-.378,.314],[-.358,.35],[-.31,.45],[-.285,.52],[-.31,.60],[-.30,.74],[-.24,.88],[-.04,.965],[.22,.95],[.42,.84],[.49,.64],[.47,.44],[.40,.32],[.22,.27],[.12,.17],[.1,.125],[.07,.098],[.0,.078],[-.08,.062],[-.15,.05]],
  DUH8_JC=[[-.02,.06],[.06,.08],[.1,.12],[.13,.2],[.22,.3],[.3,.3],[.2,.1],[.1,.04]],DUH8_JW=[[.02,.085],[.065,.14],[.095,.19],[.15,.25],[.24,.3],[.3,.3],[.2,.1],[.1,.06]];
function drawHead(R,pl,blink){const ch=R.ch;
  if(ch.head==='duh8'||ch.head==='boss')return headDuh(R,pl,blink);
  rigid(ch.RA,R.JA,R.th4,()=>D.inLocal(ch.RH[0],ch.RH[1],ch.hs,()=>{if(ch.head==='yulia')headY(pl,blink);else headB(pl,blink);}));}
function drawArm(R,A,far,pl){const ch=R.ch;const w=ch.armW;const scol=ch.top==='suit'?pl.suit:pl.top;
  const lb=limb(A.S,A.El,A.Wr,w[0],w[1],w[2],{cap:true,capK:.72,bunch:.96});
  drawHand(A.hand,pl.skin,far);
  if(!far){const P=D.path(lb.poly);const o=V.add(A.S,V.mul(lb.d1,.5*ch.ak)),q=[V.add(o,V.mul(lb.n1,4)),V.add(o,V.mul(lb.n1,-4))];   // тень руки на корпус — не у самого плеча
    const M=D.path([q[0],q[1],V.add(q[1],V.mul(lb.d1,8)),V.add(q[0],V.mul(lb.d1,8))].map(v=>[...v,1]));
    for(const[dx,a]of[[.03,.13],[.015,.24]]){G2.save();G2.clip(M);G2.translate(dx*CAM.S,.012*CAM.S);G2.fillStyle=`rgba(8,10,16,${a})`;G2.fill(P);G2.restore();}}
  D.cel(lb.poly,far?DK(scol):[mixc(scol[0],'#ffffff',.035),mixc(scol[1],scol[0],.45)],.022,.012);
  folds(lb,far?'rgba(6,8,14,.5)':D.dark(scol[1],.38),16,3,ch.ak);
  if(!far){G2.save();G2.strokeStyle='rgba(12,15,22,.5)';G2.lineWidth=.01*CAM.S;G2.lineJoin='round';G2.lineCap='round';
    const fr=lb.n1[0]<0?lb.A:lb.B;G2.stroke(D.path(fr.slice(Math.round(fr.length*.52)),true));G2.restore();}
  const d=A.d2,n=V.perp(d),w0=A.Wr,we=w[2][2][1];
  if(ch.cuff==='shirt'){const w1=V.add(A.Wr,V.mul(d,.07));
    D.fill([[...V.add(w0,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,we*.9)),1],[...V.add(w1,V.mul(n,-we*.9)),1],[...V.add(w0,V.mul(n,-we*.94)),1]],far?D.dark(pl.shirt[1],.3):pl.shirt[0]);
    if(!far)D.fill([[...V.add(w0,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,we*.9)),1],[...V.add(w1,V.mul(n,we*.37)),1],[...V.add(w0,V.mul(n,we*.37)),1]],pl.shirt[1]);}
  else{const a0=V.add(A.Wr,V.mul(d,-.07*ch.ak)),a1=V.add(A.Wr,V.mul(d,.025));const c=far?DK(scol):scol;
    D.fill([[...V.add(a0,V.mul(n,we*1.02)),1],[...V.add(a1,V.mul(n,we*1.04)),1],[...V.add(a1,V.mul(n,-we*1.04)),1],[...V.add(a0,V.mul(n,-we*1.02)),1]],D.dark(c[0],.12));
    D.line([V.add(a0,V.mul(n,we)),V.add(a0,V.mul(n,-we))],.008,'rgba(0,0,0,.35)');}}
function drawPerson(R,o={}){const ch=R.ch,pl=pal(ch);
  drawLeg(R.LF,true,ch,pl);drawArm(R,R.AF,true,pl);drawLeg(R.LN,false,ch,pl);
  if(o.afterLegs)o.afterLegs();
  drawTorso(R,pl);drawHead(R,pl,o.blink||0);
  if(o.beforeArm)o.beforeArm();
  drawArm(R,R.AN,false,pl);}
function shadowOf(R,a=1){const c=G2,S=CAM.S,ch=R.ch;
  const sh=(x,gy,rx,al)=>{const p=pix([x,gy]);c.save();c.fillStyle=`rgba(0,0,0,${al})`;c.beginPath();c.ellipse(p[0],p[1],rx*S,.07*S*ch.lk,0,0,TAU);c.fill();c.restore();};
  sh(R.H[0]-.1,0,.95*ch.lk,.2*a);for(const L of[R.LN,R.LF])sh(L.A[0]-.15*ch.lk,L.gy,.42*ch.lk,.3*a);}

// ---------------- мир: ночной офис, стол, кресло ----------------
const KZ=.35;
let CITY=null;
function mkCity(){CITY=mk(3200,1300);const c=CITY.getContext('2d');let r=17;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  const g=c.createLinearGradient(0,0,0,1300);g.addColorStop(0,'#0a1426');g.addColorStop(.7,'#1b2944');g.addColorStop(1,'#2a3554');c.fillStyle=g;c.fillRect(0,0,3200,1300);
  for(let L=0;L<3;L++){let x=-40;while(x<3240){const bw=60+rnd()*140,bh=(L===0?350:L===1?550:780)*(0.6+rnd()*.8);const col=['#0f1a2e','#0c1526','#09111f'][L];c.fillStyle=col;c.fillRect(x,1300-bh,bw,bh);
    for(let yy=1300-bh+14;yy<1290;yy+=18-L*2)for(let xx=x+6;xx<x+bw-6;xx+=11-L)if(rnd()<.28+L*.05){c.fillStyle=rnd()<.75?`rgba(255,210,150,${.35+L*.2})`:`rgba(170,205,255,${.3+L*.2})`;c.fillRect(xx,yy,4+L,6+L);}
    x+=bw+rnd()*20;}}
  const h=c.createLinearGradient(0,900,0,1300);h.addColorStop(0,'rgba(255,170,110,0)');h.addColorStop(1,'rgba(255,170,110,.12)');c.fillStyle=h;c.fillRect(0,900,3200,400);}

function world(o={}){const c=G2,S=CAM.S,px=x=>CAM.ox+x*S,py=y=>CAM.oy-y*S;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#141b28');g.addColorStop(.75,'#10151f');g.addColorStop(1,'#0c1018');c.fillStyle=g;c.fillRect(0,0,W,H);
  const wy0=py(8.6),wy1=py(2.35),base=py(.62);
  for(let k=-5;k<8;k++){const x0=px(k*3.3-1.35+(o.wx||0)),x1=px(k*3.3+1.35+(o.wx||0));if(x1<-50||x0>W+50)continue;
    c.save();c.beginPath();c.rect(x0,wy0,x1-x0,wy1-wy0);c.clip();const off=-(CAM.cx*S*.3)%1600;c.drawImage(CITY,off-800,wy1-1300*(S/190)*.9,3200*(S/190)*.9,1300*(S/190)*.9);
    const gl=c.createLinearGradient(x0,0,x1,0);gl.addColorStop(0,'rgba(170,200,255,.07)');gl.addColorStop(.5,'rgba(170,200,255,0)');gl.addColorStop(1,'rgba(170,200,255,.05)');c.fillStyle=gl;c.fillRect(x0,wy0,x1-x0,wy1-wy0);c.restore();
    c.fillStyle='#07090e';c.fillRect(x0-9,wy0,18,wy1-wy0);c.fillRect(x1-9,wy0,18,wy1-wy0);c.fillRect((x0+x1)/2-5,wy0,10,wy1-wy0);c.fillRect(x0-9,wy1-6,x1-x0+18,20);
    const fg=c.createLinearGradient(0,base,0,H);fg.addColorStop(0,'rgba(140,175,235,.10)');fg.addColorStop(1,'rgba(140,175,235,0)');c.fillStyle=fg;c.fillRect(x0+10,base,x1-x0-20,H-base);}
  c.fillStyle='#121722';c.fillRect(0,wy1+14,W,base-wy1-14);c.fillStyle='rgba(255,255,255,.04)';c.fillRect(0,wy1+14,W,3);
  const fl=c.createLinearGradient(0,base,0,H);fl.addColorStop(0,'#1a1e26');fl.addColorStop(1,'#0e1116');c.fillStyle=fl;c.fillRect(0,base,W,H-base);
  c.fillStyle='#0a0c11';c.fillRect(0,base-4,W,8);
  for(const z of[-1.2,-.7,-.2,.35,.95,1.7,2.6]){c.fillStyle='rgba(255,255,255,.025)';c.fillRect(0,CAM.oy+KZ*z*S,W,2);}
  const lx=o.lamp!=null?o.lamp:-4.2;   // тёплый свет торшера
  const wm=c.createRadialGradient(px(lx),py(4.5),20,px(lx),py(4.5),S*5);wm.addColorStop(0,'rgba(255,190,120,.16)');wm.addColorStop(1,'rgba(255,190,120,0)');c.fillStyle=wm;c.fillRect(0,0,W,H);
  if(o.lampDraw!==false){const x=px(lx);c.fillStyle='#0b0d12';c.fillRect(x-4,py(4.3),8,py(0)-py(4.3));c.fillRect(x-60,py(.05),120,10);
    c.fillStyle='#e9c597';c.beginPath();c.moveTo(x-70,py(4.3));c.lineTo(x+70,py(4.3));c.lineTo(x+45,py(5.1));c.lineTo(x-45,py(5.1));c.closePath();c.fill();}}
// стол: столешница видна чуть сверху (как пол), торец и боковая панель — ближе к нам, закрывают ноги под столом
const DESK={top:3.1,th:.15,kz:.25,zn:.9,zf:1.5};
const WOOD={top:['#5b4231','#3c2a1e'],face:'#2c1f16',panel:['#33251b','#251a13'],edge:'rgba(255,214,170,.22)'};
const dz=(z)=>DESK.top-DESK.kz*z;   // где на экране лежит точка столешницы с глубиной z (z > 0 — ближе к нам)
function deskBack(dk){const x0=dk.x0,x1=dk.x1,t=DESK.top,yn=dz(DESK.zn),yf=dz(-DESK.zf);
  for(const lx of[x0+.14,x1-.22]){D.fill([[lx,yf-.02,1],[lx+.09,yf-.02,1],[lx+.09,DESK.kz*DESK.zf*.9,1],[lx,DESK.kz*DESK.zf*.9,1]],'#1a130e');}   // дальние ножки
  D.cel([[x0,yf,1],[x1,yf,1],[x1,yn,1],[x0,yn,1]],WOOD.top,.0,.02);
  const g=G2.createLinearGradient(0,pix([0,yf])[1],0,pix([0,yn])[1]);g.addColorStop(0,'rgba(170,200,255,.07)');g.addColorStop(1,'rgba(255,200,150,.06)');
  G2.fillStyle=g;G2.fill(D.path([[x0,yf,1],[x1,yf,1],[x1,yn,1],[x0,yn,1]]));
  for(const it of dk.items||[])it();}
function deskFront(dk){const x0=dk.x0,x1=dk.x1,yn=dz(DESK.zn);
  if(dk.edge){const xa=x1-dk.edge,P=[[xa,DESK.top,1],[x1,DESK.top,1],[x1,yn,1],[xa,yn,1]];D.fill(P,WOOD.top[0]);}   // ближняя полоса столешницы у края — перед животом
  D.fill([[x0,yn,1],[x1,yn,1],[x1,yn-DESK.th,1],[x0,yn-DESK.th,1]],WOOD.face);
  D.line([[x0,yn],[x1,yn]],.012,WOOD.edge);
  const fy=-DESK.kz*DESK.zn*.9;
  D.cel([[x0+.1,yn-DESK.th,1],[x1-.1,yn-DESK.th,1],[x1-.1,fy,1],[x0+.1,fy,1]],WOOD.panel,.0,.03);   // боковая панель
  for(let i=1;i<4;i++){const x=mix(x0+.1,x1-.1,i/4);D.line([[x,yn-DESK.th-.05],[x+.01,fy+.05]],.006,'rgba(0,0,0,.18)');}
  D.line([[x0+.1,yn-DESK.th],[x1-.1,yn-DESK.th]],.01,'rgba(0,0,0,.4)');
  G2.save();G2.fillStyle='rgba(0,0,0,.35)';const p=pix([(x0+x1)/2,fy]);G2.beginPath();G2.ellipse(p[0],p[1],(x1-x0)*.55*CAM.S,.07*CAM.S,0,0,TAU);G2.fill();G2.restore();}
// лист на столе: в плоскости столешницы (x, глубина z), чуть повёрнут
function sheet(cx,cz,w,dd,rot,col='#e9e6df'){return()=>{const c=Math.cos(rot),s=Math.sin(rot),q=(u,v)=>{const x=cx+u*c-v*s,z=cz+u*s+v*c;return[x,dz(z)];};
  const P=[q(-w/2,-dd/2),q(w/2,-dd/2),q(w/2,dd/2),q(-w/2,dd/2)].map(p=>[...p,1]);D.fill(P,col);D.line([P[0],P[1]],.006,'rgba(0,0,0,.12)');
  for(let i=0;i<6;i++){const v=-dd/2+dd*(.18+i*.12),a=q(-w/2+.05,v),b=q(w/2-.05-(i%3)*.05,v);D.line([a,b],.006,'rgba(60,60,70,.28)');}};}
function cup(cx,cz){return()=>{const p=[cx,dz(cz)],r=.11,h=.26;
  D.cel([[p[0]-r,p[1],1],[p[0]+r,p[1],1],[p[0]+r*.92,p[1]+h,1],[p[0]-r*.92,p[1]+h,1]],['#e8e4dc','#b9b3a8'],.0,.0);
  D.ell(p[0],p[1]+h,r*.92,.025,'#3a2416');D.ell(p[0],p[1],r,.02,'#b9b3a8');
  D.line([[p[0]+r*.95,p[1]+h*.75],[p[0]+r*1.5,p[1]+h*.6],[p[0]+r*.95,p[1]+h*.3]],.022,'#d9d4ca');}}
// офисное кресло: подушка, спинка, газлифт, пятилучье с колёсиками
function chairO(cx,hi=false,tilt=0){const k=['#2c2d33','#17181c'],m='#4f525a',tb=pts=>pts.map(([x,y,f])=>{const dy=y-2.4,px=cx+.7;return[x+dy*Math.sin(tilt)+(x-px)*0,2.4+dy*Math.cos(tilt)+(x-px)*Math.sin(tilt)*.0,f];});
  D.fill([[cx-.95,.3,1],[cx+.95,.3,1],[cx+.95,.22,1],[cx-.95,.22,1]],m);
  for(const x of[cx-.85,cx+.85,cx-.15])D.ell(x,.11,.11,.11,'#0e0f12');
  D.fill([[cx-.06,.3,1],[cx+.06,.3,1],[cx+.06,1.88,1],[cx-.06,1.88,1]],'#6a6e77');
  D.fill([[cx+.45,1.95,1],[cx+.62,1.95,1],[cx+.85,2.45,1],[cx+.7,2.5,1]],m);
  const top=hi?5.55:4.6;
  D.cel(tb([[cx+.62,2.4],[cx+.98,2.45],[cx+1.08,3.35],[cx+1.08,top-.2],[cx+.98,top,1],[cx+.72,top,1],[cx+.62,top-.2],[cx+.58,3.35]]),k,.03,.0);
  D.line(tb([[cx+.66,3.15],[cx+.82,3.2],[cx+.98,3.15]]),.012,'rgba(255,255,255,.06)');
  D.cel([[cx-1.0,1.93],[cx-.98,2.13],[cx-.6,2.19],[cx+.6,2.19],[cx+.82,2.12],[cx+.82,1.93],[cx+.6,1.87],[cx-.8,1.87]],k,.03,.0);}

// ---------------- время ----------------
const blinkAt=(t,list)=>{let b=0;for(const t0 of list){const u=(t-t0)/.16;if(u>-1&&u<1.4)b=Math.max(b,u<0?1+u:1-u/1.4);}return cl(b);};
const bump=(x)=>x<=-1||x>=1?0:.5+.5*Math.cos(Math.PI*x);
function drum(t,t0,amp=.058,order=[3,2,1,0],gap=.085){const L=[0,0,0,0];order.forEach((f,j)=>{L[f]=Math.max(L[f],amp*bump((t-t0-j*gap)/.11));});return L;}
const maxL=(...a)=>a.reduce((r,x)=>r.map((v,i)=>Math.max(v,x[i])),[0,0,0,0]);
// рука на столе: локоть на столешнице, предплечье лежит, кисть ровно
function onDesk(ch,S,Ye,ang,far){const dy=S[1]-Ye,dx=Math.sqrt(Math.max(.01,ch.AU*ch.AU-dy*dy));const E=[S[0]-dx,Ye];
  const a=ang*DG;return V.add(E,V.mul([-Math.cos(a),-Math.sin(a)],ch.AF));}

// ---------------- сцена у стола ----------------
const SH=[0,5.8,9.4,12.4];
function shotA(t){const ch=CHS.max;const br=t*TAU/3.6;
  const hx=trk([[0,.15],[.6,.15],[1.25,.22],[1.9,.2],[2.25,.17],[3.0,.5],[5.8,.5]])(t);
  const df=trk([[0,0],[.6,0],[1.25,.06],[1.9,.05],[2.3,0]])(t);
  const tl=trk([[0,1],[2.2,1],[2.95,47],[3.25,49],[4.3,47],[5.0,50],[5.8,48]])(t);
  const look=trk([[0,0],[1.6,0],[2.1,12],[2.3,14],[2.95,66],[3.6,70],[4.2,64],[4.6,73],[5.0,76],[5.3,68],[5.8,70]])(t);
  const w=trk([[0,0],[2.25,0],[2.85,1]])(t),k=trk([[0,0],[2.4,0],[2.88,1]])(t);
  const xn=trk([[0,-1.62],[4.35,-1.62],[4.95,-1.3],[5.8,-1.3]])(t);
  const yN=dz(.3)+.07*ch.hk+.02,yF=dz(-.45)+.07*ch.hk+.02;
  const P={hx,tl,hinge:.6,look,br,fn:[.3,ch.AH],ff:[.02,ch.AH+FAR.gy],df,
    an:{a1:4+1.2*Math.sin(br),e:12,w,k,T:[xn,yN],dir:180},
    af:{a1:-3+1.2*Math.sin(br+.5),e:14,w,k,T:[-1.9,yF],dir:182}};
  const R=build(ch,P);
  const dk={x0:-4.3,x1:-1.05,items:[sheet(-2.6,.15,1.1,.8,.08,'#dedad2'),sheet(xn-.35,.25,.9,.7,-.06),cup(-3.6,-.3)]};
  const S=trk([[0,188],[2.2,188],[3.2,204],[5.8,214]])(t),oy=trk([[0,1700],[2.2,1700],[3.2,1660],[5.8,1650]])(t);
  CAM={S,ox:W/2-(-.95)*S+1.4*Math.sin(t*1.3),oy:oy+.8*Math.sin(t*1.9),cx:-.95};setCam();
  world({lamp:2.6});deskBack(dk);shadowOf(R);
  drawPerson(R,{blink:blinkAt(t,[1.6,3.9,5.5]),beforeArm:()=>deskFront(dk)});
  return R;}
function shotSit(t,who){const ch=CHS[who];const br=t*TAU/3.8;const boss=who==='boss';
  if(boss)return shotBoss(t);
  const hx=.92,hy=2.42;
  const tl=trk([[0,6],[1.8,8],[3.6,6]])(t),look=trk([[0,3],[1.2,6],[2.4,2],[3.6,4]])(t);
  const P0={hx,hy,tl,hinge:.35,look,br,fn:[hx-1.72,ch.AH],ff:[hx-1.95,ch.AH+FAR.gy]};
  const R0=build(ch,Object.assign({},P0,{an:{},af:{}}));
  const Rb=build(ch,Object.assign({},P0,{tl:6,br:0,an:{},af:{}}));
  const Ye=DESK.top+.17;
  const TN=onDesk(ch,R0.SN,Ye-.02,4),TF=onDesk(ch,R0.SF,Ye+.1,6);
  const eb=Rb.SN[0]-Math.sqrt(Math.max(.01,ch.AU*ch.AU-(Rb.SN[1]-Ye+.02)**2)),x1=eb+.3;   // край стола: локоть лежит на столешнице
  const lift=maxL(drum(t,1.2),drum(t,1.62),drum(t,2.6,.05));
  const P=Object.assign({},P0,{an:{w:1,k:1,T:TN,dir:182,lift},af:{w:1,k:1,T:TF,dir:184}});
  const R=build(ch,P);
  const dk={x0:x1-3.3,x1,edge:.75,items:[sheet(x1-2.25,.12,1.1,.8,-.05),sheet(x1-2.95,-.5,1.0,.8,.15,'#d8d4cc'),cup(x1-.5,-.6)]};
  const S=256,oy=1890,cx=.15;
  CAM={S,ox:W/2-cx*S+1.2*Math.sin(t*1.2),oy:oy+.7*Math.sin(t*1.7),cx};setCam();
  world({lamp:-6,lampDraw:false,wx:.8});chairO(hx+.05);deskBack(dk);
  drawPerson(R,{blink:blinkAt(t,[.8,2.9]),beforeArm:()=>deskFront(dk)});
  return R;}
// шеф: откинулся в кресле прямой спиной, руки лежат на бёдрах, смотрит на собеседника
function shotBoss(t){const ch=CHS.boss,br=t*TAU/4.2;
  const hx=1.45,hy=2.42,tl=trk([[0,-7],[1.5,-5.5],[3,-7]])(t),look=trk([[0,-6],[1.1,-9],[2.0,-3],[3,-5]])(t);
  const P0={hx,hy,tl,hinge:.95,look,br,fn:[hx-1.6,ch.AH],ff:[hx-1.85,ch.AH+FAR.gy]};
  const R0=build(ch,Object.assign({},P0,{tl:-6,br:0,an:{},af:{}}));
  // кисть лежит на бедре: точка на верху бедра ближе к колену, кисть пальцами к колену
  const onThigh=(L,f,w)=>{const d=V.nrm(V.sub(L.K,L.H));let n=[-d[1],d[0]];if(n[1]<0)n=V.mul(n,-1);
    const p=V.add(V.lerp(L.H,L.K,f),V.mul(n,w+.07*ch.hk));return{T:V.sub(p,V.mul(d,.02)),dir:Math.atan2(d[1],d[0])/DG-6};};
  const n=onThigh(R0.LN,.5,ch.legW[0][1][1]*.95),f=onThigh(R0.LF,.56,ch.legW[0][1][1]*.95);
  const lift=maxL(drum(t,1.3,.05,[3,2,1,0],.08),drum(t,1.75,.045,[3,2,1,0],.08));
  const P=Object.assign({},P0,{an:{w:1,k:1,T:n.T,dir:n.dir,lift},af:{w:1,k:1,T:V.add(f.T,[-.05,.04]),dir:f.dir}});
  const R=build(ch,P);
  const x1=-.35,dk={x0:x1-3.3,x1,edge:.75,items:[sheet(x1-1.4,.0,1.2,.85,.1,'#dedad2'),cup(x1-.5,-.55)]};
  const S=232,oy=1880,cx=.9;
  CAM={S,ox:W/2-cx*S+1.0*Math.sin(t*1.2),oy:oy+.6*Math.sin(t*1.6),cx};setCam();
  world({lamp:-6,lampDraw:false,wx:.4});chairO(hx+.02,true,.12);deskBack(dk);
  drawPerson(R,{blink:blinkAt(t,[2.2]),beforeArm:()=>deskFront(dk)});
  return R;}

// ---------------- скелет поверх ----------------
function drawRig(R){const c=G2;c.save();
  const ln=(a,b,col,w)=>{const p=pix(a),q=pix(b);c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();};
  const jt=(a,col,r)=>{const p=pix(a);c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,TAU);c.fill();c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=1.5;c.stroke();};
  const J=[...R.Jw,R.JA];for(let i=0;i<J.length-1;i++)ln(J[i],J[i+1],'#ffd23f',5);J.forEach(p=>jt(p,'#ffd23f',7));
  for(const[L,a]of[[R.LF,.55],[R.LN,1]]){c.globalAlpha=a;ln(L.H,L.K,'#5fd3ff',5);ln(L.K,L.A,'#5fd3ff',5);[L.H,L.K,L.A].forEach(p=>jt(p,'#5fd3ff',6));c.globalAlpha=1;}
  for(const[A,a]of[[R.AF,.55],[R.AN,1]]){c.globalAlpha=a;ln(R.Jw[2],A.S,'#ff8a5c',4);ln(A.S,A.El,'#ff8a5c',5);ln(A.El,A.Wr,'#ff8a5c',5);[A.S,A.El,A.Wr].forEach(p=>jt(p,'#ff8a5c',6));
    const g=handGeo(A.hand);ln(A.hand.W,g.W2([.43,0]),'#9cff8a',3);ln(g.W2([.43,0]),g.W2([.8,0]),'#9cff8a',3);jt(g.W2([.43,0]),'#9cff8a',4);c.globalAlpha=1;}
  c.restore();}

// ---------------- все четверо в ряд ----------------
function lineup(t){const c=G2;const S=146,oy=1640;CAM={S,ox:W/2+.15*S,oy,cx:0};setCam();
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#252a35');g.addColorStop(1,'#151820');c.fillStyle=g;c.fillRect(0,0,W,H);
  c.fillStyle='#10131a';c.fillRect(0,oy,W,H-oy);
  const hu=1.055*CHS.max.hs;   // голова Макса
  for(let i=1;i<=8;i++){const y=pix([0,i*hu])[1];c.fillStyle='rgba(255,255,255,.05)';c.fillRect(0,y,W,2);
    txt(c,String(i),34,y-14,{font:'600 22px Man',fill:'rgba(255,255,255,.35)'});}
  const L=[['max',-2.75,0],['boss',-.85,1.3],['yulia',1.05,2.4],['lesha',2.75,.7]];
  for(const[k,x,ph]of L){const ch=CHS[k],br=(t+ph)*TAU/3.4;
    const sw=Math.sin((t+ph)*TAU/4);
    const P={hx:x+.04*sw,tl:k==='boss'?-1:1.5,hinge:.5,look:1.5*Math.sin((t+ph)*TAU/5),br,fn:[x+.14*ch.lk,ch.AH],ff:[x-.12*ch.lk,ch.AH+FAR.gy],
      df:.03*Math.max(0,sw),dn:.03*Math.max(0,-sw),
      an:{a1:3+.9*Math.sin(br)+(k==='boss'?5:0),e:11},af:{a1:-4+.9*Math.sin(br+.6),e:13}};
    const R=build(ch,P);shadowOf(R,.8);drawPerson(R,{blink:blinkAt(t,[.7+ph*1.1,3.1+ph*.4])});
    const hh=(ch.top_y)/(1.055*ch.hs);
    txt(c,ch.nm,pix([x,0])[0],oy+70,{font:'700 40px Man',fill:'rgba(240,240,245,.92)'});
    txt(c,(Math.round(hh*10)/10).toString().replace('.',',')+' гол.',pix([x,0])[0],oy+118,{font:'600 28px Man',fill:'#ffd23f'});
    txt(c,Math.round(ch.top_y*23.9)+' см',pix([x,0])[0],oy+156,{font:'500 24px Man',fill:'rgba(240,240,245,.55)'});}
  txt(c,'Рост в головах Макса',540,92,{font:'700 40px Man',fill:'#ffd23f'});}

// ---------------- один герой крупно (проверка) ----------------
function closeup(t,who){const c=G2,ch=CHS[who]||CHS.lesha,S=1500/ch.top_y,oy=1720;CAM={S,ox:W/2+.1*S,oy,cx:0};setCam();
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#252a35');g.addColorStop(1,'#151820');c.fillStyle=g;c.fillRect(0,0,W,H);c.fillStyle='#10131a';c.fillRect(0,oy,W,H-oy);
  const br=t*TAU/3.4,sw=Math.sin(t*TAU/4);
  const P={hx:.04*sw,tl:1.5,hinge:.5,look:1.5*Math.sin(t*TAU/5),br,fn:[.14*ch.lk,ch.AH],ff:[-.12*ch.lk,ch.AH+FAR.gy],df:.03*Math.max(0,sw),dn:.03*Math.max(0,-sw),
    an:{a1:3+.9*Math.sin(br),e:11},af:{a1:-4+.9*Math.sin(br+.6),e:13}};
  const R=build(ch,P);shadowOf(R,.8);drawPerson(R,{blink:blinkAt(t,[1.2])});
  txt(c,ch.nm,540,oy+80,{font:'700 40px Man',fill:'rgba(240,240,245,.92)'});}

// ---------------- головы, шеи, плечи крупно — все четверо ----------------
function heads(t){const c=G2;c.fillStyle='#1f2430';c.fillRect(0,0,W,H);
  ['max','boss','yulia','lesha'].forEach((k,i)=>{const ch=CHS[k],S=Q.get('hs')?+Q.get('hs'):520,cx=270+(i%2)*540,cy=480+Math.floor(i/2)*960;
    c.save();c.beginPath();c.rect(cx-270,cy-480,540,960);c.clip();
    const P={hx:0,tl:1.5,hinge:.5,look:0,br:t*TAU/3.4,fn:[.14*ch.lk,ch.AH],ff:[-.12*ch.lk,ch.AH+FAR.gy],an:{a1:3,e:11},af:{a1:-4,e:13}};
    const R=build(ch,P);const hy=R.JA[1]-.35,hx=R.JA[0]-.18;CAM={S,ox:cx-hx*S,oy:cy+hy*S+40,cx:0};setCam();drawPerson(R,{});c.restore();
    txt(c,ch.nm,cx,cy+430,{font:'700 34px Man',fill:'rgba(240,240,245,.85)'});});}

// ---------------- 8 поз сбоку, светлый фон, одинаковый масштаб (по суставам манекена) ----------------
function tableLegs(x0,x1,one){for(const x of(one?[x0+.18]:[x0+.18,x1-.18]))D.fill([[x-.07,DESK.top-.15,1],[x+.07,DESK.top-.15,1],[x+.07,0,1],[x-.07,0,1]],WOOD.panel[1]);}
function tableTop(x0,x1){D.fill([[x0,DESK.top,1],[x1,DESK.top,1],[x1,DESK.top-.15,1],[x0,DESK.top-.15,1]],WOOD.top[0]);D.fill([[x0,DESK.top-.1,1],[x1,DESK.top-.1,1],[x1,DESK.top-.15,1],[x0,DESK.top-.15,1]],WOOD.face);
  D.line([[x0,DESK.top-.005],[x1,DESK.top-.005]],.012,WOOD.edge);}
function onThighP(ch,L,f,w){const d=V.nrm(V.sub(L.K,L.H));let n=[-d[1],d[0]];if(n[1]<0)n=V.mul(n,-1);
  const p=V.add(V.lerp(L.H,L.K,f),V.mul(n,w+.07*ch.hk));return{T:V.sub(p,V.mul(d,.02)),dir:Math.atan2(d[1],d[0])/DG-6};}
function poseP(i,ch){const AH=ch.AH,gy=FAR.gy,L=ch.AU+ch.AF;
  switch(i){
  case 0:return{P:{hx:0,tl:1.5,hinge:.5,look:0,fn:[.14,AH],ff:[-.12,AH+gy],an:{a1:3,e:11},af:{a1:-4,e:13}}};
  case 1:return{P:{hx:.05,tl:3,hinge:.5,look:2,fn:[-.98,.3],frn:-18,ff:[.92,.55+gy],frf:35,an:{a1:-22,e:16},af:{a1:24,e:30}}};
  case 2:return{P:{hx:0,tl:4,hinge:.5,look:2,fn:[.06,AH],ff:[.3,.95+gy],frf:38,an:{a1:-2,e:14},af:{a1:4,e:18}}};
  case 3:return{P:{hx:.42,hy:3.12,tl:38,hinge:.75,look:8,fn:[-.12,AH],ff:[-.36,AH+gy],an:{a1:58,e:18},af:{a1:52,e:24}},chair:.95,cx:-.75};
  case 4:return{P:{hx:.92,hy:2.42,tl:3,hinge:.35,look:2,fn:[.92-1.72,AH],ff:[.92-1.95,AH+gy]},chair:.97,thigh:1};
  case 5:return{P:{hx:.92,hy:2.42,tl:14,hinge:.45,look:6,fn:[.92-1.72,AH],ff:[.92-1.95,AH+gy]},chair:.97,desk:1,cx:-.55};
  case 6:return{P:{hx:.55,tl:36,hinge:.65,look:30,fn:[.55,AH],ff:[.28,AH+gy],an:{a1:3,e:11},af:{a1:-3,e:14}},lean:1,cx:-.35};
  case 7:return{P:{hx:.1,hy:2.02,tl:54,hinge:.5,look:36,fn:[-1.05,AH],ff:[1.92,.6+gy],frf:62,af:{}},pick:1,cx:-.1};}}
function poses(t){const c=G2,i=Math.floor(t)%8,ch=CHS.max;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#dcdde0');g.addColorStop(1,'#cfd0d4');c.fillStyle=g;c.fillRect(0,0,W,H);
  const S=188,oy=1690,q=poseP(i,ch),P=q.P;P.br=0;P.an=P.an||{};P.af=P.af||{};
  CAM={S,ox:W/2-(P.hx-.2+(q.cx||0))*S,oy,cx:0};setCam();
  c.fillStyle='#c3c4c8';c.fillRect(0,oy,W,H-oy);c.fillStyle='rgba(0,0,0,.12)';c.fillRect(0,oy-2,W,3);
  let before=null;
  if(q.thigh){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const n=onThighP(ch,R0.LN,.5,ch.legW[0][1][1]*.95),f=onThighP(ch,R0.LF,.56,ch.legW[0][1][1]*.95);
    P.an={w:1,k:1,T:n.T,dir:n.dir};P.af={w:1,k:1,T:V.add(f.T,[-.05,.04]),dir:f.dir};}
  if(q.desk){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const Ye=DESK.top+.17;
    const TN=onDesk(ch,R0.SN,Ye-.02,4),TF=onDesk(ch,R0.SF,Ye+.1,6);P.an={w:1,k:1,T:TN,dir:182};P.af={w:1,k:1,T:TF,dir:184};
    const eb=R0.SN[0]-Math.sqrt(Math.max(.01,ch.AU*ch.AU-(R0.SN[1]-Ye+.02)**2)),x1=eb+.3;q.tx=[x1-2.15,x1];}
  if(q.lean){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const S0=R0.SN,Y=DESK.top+.09,L=(ch.AU+ch.AF)*.985,dy=S0[1]-Y;
    const T=[S0[0]-Math.sqrt(Math.max(.01,L*L-dy*dy)),Y];P.an={w:1,k:1,T,dir:178,e:4};q.tx=[T[0]-1.7,T[0]+.45];}
  if(q.pick){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const T=[R0.LN.A[0]-.45,.3];P.an={w:1,k:0,T,dir:250,e:20};const K=R0.LN.K;P.af={w:1,k:1,T:[K[0]+.05,K[1]+.32],dir:192};q.bill=[T[0]-.12,.02];}
  if(q.chair)chairO(P.hx+q.chair-.92+.05);
  if(q.tx){tableLegs(q.tx[0],q.tx[1],q.desk);before=()=>tableTop(q.tx[0],q.tx[1]);}
  if(q.bill){const[x,y]=q.bill;D.fill([[x-.42,y,1],[x+.42,y,1],[x+.36,y+.06,1],[x-.46,y+.05,1]],'#7f9c6c');}
  const R=build(ch,P);shadowOf(R,.7);drawPerson(R,{beforeArm:before});
  txt(c,String(i+1),120,190,{font:'700 120px Man',fill:'#2b2f38'});
  return R;}

// ---------------- лист кистей ----------------
function handSheet(){const c=G2;c.fillStyle='#1b202b';c.fillRect(0,0,W,H);
  const items=[['висит',{k:0},'max'],['поворачивается',{k:.5},'max'],['лежит на столе',{k:1},'max'],['барабанит',{k:1,lift:[0,.03,.045,.022]},'max'],
    ['Юля · висит',{k:0},'yulia'],['Лёша · висит',{k:0},'lesha']];
  items.forEach(([nm,o,who],i)=>{const cx=270+(i%2)*540,cy=400+Math.floor(i/2)*580,S=400;CAM={ox:cx,oy:cy,S,cx:0};setCam();
    const ch=CHS[who],pl=pal(ch),k=o.k,ang=mix(-90,-180,ss(0,1,k))*DG,d=[Math.cos(ang),Math.sin(ang)];
    const W0=k>.9?[.4,0]:[-.4*d[0],-.4*d[1]+.05];
    if(k>.9)D.fill([[-.75,-.065*ch.hk,1],[.6,-.065*ch.hk,1],[.6,-.32,1],[-.75,-.32,1]],WOOD.top[0]);
    const fo=k>.9?V.nrm([.75,.66]):V.mul(d,-1),n=V.perp(fo),we=ch.armW[2][2][1];
    const w1=V.add(W0,V.mul(fo,ch.cuff==='shirt'?.05:-.03)),w2=V.add(W0,V.mul(fo,.36));
    drawHand({W:V.add(W0,V.mul(fo,-.02)),d,k,s:ch.hk,lift:o.lift},pl.skin,false);
    D.cel([[...V.add(w1,V.mul(n,we)),1],[...V.add(w2,V.mul(n,we*1.12)),1],[...V.add(w2,V.mul(n,-we*1.12)),1],[...V.add(w1,V.mul(n,-we)),1]],ch.top==='suit'?pl.suit:pl.top,.02,.01);
    if(ch.cuff==='shirt'){const w0=V.add(W0,V.mul(fo,-.02));D.fill([[...V.add(w0,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,-we*.94)),1],[...V.add(w0,V.mul(n,-we*.94)),1]],pl.shirt[0]);}
    txt(c,nm,cx,cy+235,{font:'600 30px Man',fill:'rgba(240,240,245,.85)'});});
  txt(c,'Кисть: один силуэт, пальцы согнуты',540,90,{font:'700 40px Man',fill:'#ffd23f'});}

// ---------------- кадр ----------------
CLIP.fonts=['700 120px Man','600 30px Man','700 40px Man','600 22px Man','600 28px Man','500 24px Man'];
CLIP.init=async()=>{await loadDuh();mkCity();};
window.D10={CHS,build,handGeo};
CLIP.draw=(c,t)=>{G2=c;D.setG(c);D.mode('cel');
  if(STY==='hands')return handSheet();
  if(STY==='line'){lineup(t);vig(c,.3);grain(c,Math.floor(t*30),.03);return;}
  if(STY==='cl'){closeup(t,Q.get('who'));vig(c,.3);return;}
  if(STY==='heads')return heads(t);
  if(STY==='poses')return poses(t);
  let R;if(t<SH[1])R=shotA(t);else if(t<SH[2])R=shotSit(t-SH[1],'max');else R=shotSit(t-SH[2],'boss');
  if(STY==='rig'){c.save();reset(c);c.fillStyle='rgba(8,10,16,.55)';c.fillRect(0,0,W,H);c.restore();drawRig(R);}
  vig(c,.42);grain(c,Math.floor(t*30),.035);};
})();
