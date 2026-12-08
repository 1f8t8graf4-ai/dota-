
// ---------------- персонажи ----------------
// единица — высота головы Макса (с волосами ≈ 1,03); Макс ≈ 7,57 ед. = 181 см (1 ед ≈ 23,9 см) → 7,35 головы
const CHS={
  max:{nm:'Макс',lk:1,ty:1,tx:1.08,ak:1,hs:.92,hk:1,head:'duh8',gm:'max',top:'suit',shoe:'dress',cuff:'shirt',
    legW:[[[0,.42],[.35,.405],[.72,.37]],.335,[[.3,.318],[.7,.302],[1,.29]]],
    armW:[[[0,.305],[.3,.295],[.72,.272]],.255,[[.35,.232],[.75,.208],[1,.19]]]},
  boss:{nm:'Шеф',lk:.985,ty:1,tx:1.18,ak:1,hs:.99,hk:1.06,nd:.1,nx:.02,head:'boss',gm:'shef',eyeK:1.12,lipA:.6,tieC:['#5a2027','#3a1419'],tieT:1,top:'suit',shoe:'dress',cuff:'shirt',belly:1,
    legW:[[[0,.52],[.35,.49],[.72,.42]],.38,[[.3,.355],[.7,.335],[1,.315]]],
    armW:[[[0,.355],[.3,.345],[.72,.315]],.292,[[.35,.262],[.75,.236],[1,.216]]],
    col:{suit:['#2a2d35','#1b1d23'],lapel:['#31353f','#20232b'],tie:['#5a2027','#3a1419'],pants:['#282b33','#1a1c22'],skin:['#e8bd9c','#c99878'],hair:['#a3a29d','#7b7a74'],brow:'#86857f'}},
  misha:{nm:'Миша',lk:.98,ty:1,tx:1.12,ak:1,hs:.94,hk:1.02,head:'g',gm:'misha',eyeK:1.12,lipA:.7,tieC:0,shirtF:1,top:'shirt',shoe:'dress',cuff:'band',
    legW:[[[0,.44],[.35,.42],[.72,.38]],.345,[[.3,.325],[.7,.31],[1,.295]]],
    armW:[[[0,.31],[.3,.30],[.72,.278]],.26,[[.35,.236],[.75,.212],[1,.194]]],
    col:{top:['#f1f3f5','#c9cfd6'],shirt:['#f1f3f5','#c9cfd6'],pants:['#23262d','#16181d'],skin:['#efc3a2','#cf9c7c'],brow:'#9b7b62',lip:'#b9786a',sh:['#2a2420','#18130f']}},
  vadim:{nm:'Вадим',lk:.99,ty:1,tx:1.04,ak:1,hs:.9,hk:.98,head:'g',gm:'vadim',eyeK:1.24,lipA:.8,tieC:['#2b3450','#1b2136'],top:'suit',shoe:'dress',cuff:'shirt',
    legW:[[[0,.41],[.35,.395],[.72,.36]],.33,[[.3,.312],[.7,.296],[1,.284]]],
    armW:[[[0,.30],[.3,.29],[.72,.268]],.25,[[.35,.228],[.75,.205],[1,.188]]],
    col:{suit:['#3a3f47','#262a31'],lapel:['#424852','#2c3038'],pants:['#33373f','#22252b'],shirt:['#cfe0f0','#a7bdd3'],skin:['#f3cdb3','#d4a68a'],hair:['#a58c6c','#7d6850'],brow:'#8a7259'}},
  yulia:{nm:'Юля',lk:.93,ty:.93,tx:1,ak:.92,hs:.93,hk:.86,head:'yulia',gm:'yulia',eyeK:1.1,lipA:.85,tieC:0,top:'jacketW',shoe:'sneak',cuff:'band',
    legW:[[[0,.37],[.35,.33],[.72,.29]],.255,[[.3,.235],[.7,.215],[1,.205]]],
    armW:[[[0,.255],[.3,.245],[.72,.226]],.21,[[.35,.19],[.75,.172],[1,.165]]],
    // цвета — с портрета Gemini v4 (08.12): оливковая парка, серая кофта, кожа и тень кожи, пряди, губы, линии
    col:{top:['#73785c','#5f6450'],topD:'#555844',pants:['#3a4d68','#27354c'],skin:['#f1c4a6','#cf9478'],skinS:'#cd9277',hair:['#40302a','#33251e'],hairD:'#2e2018',hairH:'#5c4434',
      sh:['#dcd8d0','#aaa59c'],sole:'#f3f1ec',lip:'#dc9f8a',mouth:'#9a6656',ln:'#986c5a',brow:'#33241b',feat:'#2a1c16',shirt:['#b7b9b6','#909090']}},
  lesha:{nm:'Лёша',lk:.64,ty:.72,tx:.84,ak:.66,hs:.80,hk:.64,nd:.1,nx:.06,head:'boy',gm:'lesha',eyeK:1.3,lipA:0,maskC:['#afdfe9','#9cc2cd'],tieC:0,plaid:1,top:'shirt',shoe:'sneak',cuff:'band',
    legW:[[[0,.34],[.35,.32],[.72,.28]],.24,[[.3,.225],[.7,.21],[1,.195]]],
    armW:[[[0,.215],[.3,.205],[.72,.185]],.172,[[.35,.158],[.75,.143],[1,.133]]],
    // цвета — с портрета Gemini v4 (08.12): жёлто-коричневая клетка крупно, кожа ребёнка, бледная бровь, линии кожи
    col:{top:['#d9a03e','#b8842f'],shirt:['#d9a03e','#b8842f'],plaid:'#4f3220',plaidA:.45,plaidS:.2,plaidW:.5,plaidL:'none',stripe:'#d8dee0',pants:['#3d424c','#2a2e36'],skin:['#f5d0b3','#d49a80'],skinS:'#d89f86',hair:['#7b5a3d','#573d27'],hairH:'#9a7652',
      sh:['#2f3a58','#1e263c'],sole:'#eceae4',lip:'#e9ab95',mouth:'#ad6f5b',ln:'#ba7d64',brow:'#e1b99b',feat:'#3a2a22'}}};
function mkRest(ch){const lk=ch.lk,ty=ch.ty,tx=ch.tx,hr=ch.hs/.975,hip=3.95*lk;
  Object.assign(ch,{LT:1.88*lk,LS:1.82*lk,AH:.25*lk,AU:1.40*ch.ak,AF:1.13*ch.ak,hip,
    R0:[0,hip],R1:[.15*tx,hip+.5*ty],R2:[.12*tx,hip+1.25*ty],R3:[.02*tx,hip+2.35*ty],RSH:[.06*tx,hip+1.99*ty]});
  ch.RH=V.add(ch.R3,[-.21*hr+(ch.nx||0),.19*hr-(ch.nd||0)]);ch.RA=V.add(ch.R3,[.08*hr+(ch.nx||0),.5*hr-(ch.nd||0)]);ch.top_y=ch.RH[1]+1.105*ch.hs;}
for(const k in CHS)mkRest(CHS[k]);
// цвета: у Макса — принятые duh8
function pal(ch){const C=D.C,c=ch.col||{};return{suit:c.suit||C.suit,lapel:c.lapel||C.lapel,tie:c.tie||C.tie,pants:c.pants||C.pants,shirt:c.shirt||C.shirt,
  skin:c.skin||C.skin,top:c.top,sh:c.sh||C.shoe,sole:c.sole||C.sole,seam:C.seam,stripe:c.stripe,hair:c.hair,hairH:c.hairH,lip:c.lip,brow:c.brow,feat:c.feat,skinS:c.skinS,ln:c.ln,mouth:c.mouth,hairD:c.hairD,topD:c.topD,plaid:c.plaid,plaidS:c.plaidS,plaidL:c.plaidL,plaidA:c.plaidA};}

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
  const br=Math.sin(P.br||0);hy+=.004*br-(P.kf||0);   // kf — колени чуть согнуты (таз ниже)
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
