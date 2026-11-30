"use strict";
/* hand6.js — руки «Духless» v6 (30.11; Андрей: «руки можешь лучше сделать», скрин кисти на стакане из v5 — «перчатка»).
   Что поменялось против cart.js:
   - пропорции: ладонь почти квадратная, пальцы сужаются к кончику, средний длиннее, мизинец короче и тоньше,
     большой палец толще и растёт низко сбоку (бугор у основания);
   - пальцы прижаты друг к другу (варежка с тонкими щелями), без полосок-«сарделек»;
   - кожа и обводка — по свету сцены (PAL), обводка тонкая и тонированная, тень одним пятном со стороны от света,
     контровой ободок с теневой стороны;
   - хваты «сэндвичем»: у каждой части кисти слой 'b' (за предметом) или 'f' (перед ним) — draw(...,{layer:'b'}),
     потом предмет, потом draw(...,{layer:'f'}). Готовые хваты: стакан анфас (glassF), стакан от первого лица (glassPOV),
     ручка (pen), карта (card), телефон в левой (phone), кисть сверху (top: лежит, двигает, расслаблена);
   - arm(): рукав пиджака → манжета рубашки по оси предплечья поверх запястья → кисть; рукав прячется за край стола.
   Единицы кисти: длина от запястья до кончика среднего пальца = 1; запястье в (0,0), пальцы к −y; правая рука,
   видим тыл (большой палец слева). Левая — side:-1. */
const H6=(()=>{
  const lp=(a,b,k)=>a+(b-a)*k,cl=x=>Math.max(0,Math.min(1,x));
  // ---------- кожа по свету сцены: sk — свет, ss — тень, rim — контровой, ol — обводка, nl — ноготь, kn — блик костяшек
  const PAL={
    day:  {sk:'#dcb29b',ss:'#a97f70',rim:'#f3f6ff',ol:'#3b2b2c',nl:'#ecc9bd',kn:'#ead0c2'},   // переговорная, день
    warm: {sk:'#e4ab8a',ss:'#a2654f',rim:'#ffd6a2',ol:'#3c2318',nl:'#f2c4ac',kn:'#f4c8ab'},   // кабинет шефа, лампа
    paper:{sk:'#dfae93',ss:'#a07261',rim:'#fff0d8',ol:'#382620',nl:'#efc8b6',kn:'#efcdb9'},   // стол с договором
    vip:  {sk:'#c8a2a2',ss:'#866779',rim:'#efe2ff',ol:'#2b2131',nl:'#dcbcc0',kn:'#dcbfc6'},   // вип, холодно-розовый
    cold: {sk:'#bea3a0',ss:'#7c6676',rim:'#d7e8ff',ol:'#221f2b',nl:'#d6c0c2',kn:'#d2bec4'},   // ночь, синий
    club: {sk:'#c99c9a',ss:'#87586f',rim:'#ffc2e6',ol:'#2a1a26',nl:'#e0b6bf',kn:'#dcb3bd'},   // бар, неон
    amber:{sk:'#d9a07e',ss:'#985d48',rim:'#ffcf8a',ol:'#38200f',nl:'#ebbfa3',kn:'#ecc29f'}};  // стакан виски крупно
  // ---------- пальцы
  // сверху (тыл): сгиб фаланги укорачивает её (cos), направление ang — от −y, + вправо
  function ftop(b,ang,len,w,bend,prop){const P=prop||[.47,.30,.23],p=[[b[0],b[1]]];let cum=0,x=b[0],y=b[1];
    for(let i=0;i<3;i++){cum+=bend[i]||0;const L=len*P[i]*Math.cos(Math.min(1.45,cum));x+=Math.sin(ang)*L;y-=Math.cos(ang)*L;p.push([x,y]);}
    return {p,w:w.slice(),nail:cl((Math.cos(Math.min(1.45,cum))-.2)/.6)};}
  // по точкам (хваты рисую руками)
  const fpts=(p,w,o={})=>Object.assign({p,w},o);
  // ---------- кисть сверху: лежит/двигает/расслаблена/кулак
  const KN=[[-.13,-.535],[-.035,-.57],[.063,-.556],[.155,-.512]],FA=[-.07,-.012,.06,.14],FL=[.38,.425,.395,.31],
    FW=[[.118,.11,.102,.094],[.122,.114,.106,.098],[.114,.106,.099,.092],[.1,.094,.088,.082]];
  const PALM=[[-.16,.02],[-.205,-.14],[-.205,-.4],[-.185,-.535],[-.09,-.592],[0,-.6],[.1,-.582],[.193,-.522],[.226,-.34],[.216,-.14],[.162,.02]];
  // перепонка между большим и указательным: треугольник от основания большого к его суставу и к костяшке указательного
  const web=(th,k)=>{const a=th.p[0],b=th.p[1],m=[lp(a[0],b[0],1.05),lp(a[1],b[1],1.05)],kk=k??.42,q=[lp(m[0],KN[0][0],kk),lp(m[1],KN[0][1],kk)];return [[a[0]+.05,a[1]+.02],[m[0]+.02,m[1]],q,[KN[0][0]+.02,KN[0][1]+.04],[-.12,-.3]];};
  function top(o={}){const cu=o.curl||[0,0,0,0],sp=o.spread??.25;
    const fing=KN.map((b,i)=>ftop(b,FA[i]*(.35+sp*1.7),FL[i],FW[i],[cu[i]*.45,cu[i]*1.0,cu[i]*.75]));
    const ta=lp(-.66,-.26,o.th??.5),tc=o.thc||0;
    const th=ftop([-.1,-.06],ta,.52,[.19,.152,.132,.116],[0,tc*.5,tc*.7],[.44,.32,.24]);
    return {palm:PALM,ex:[web(th,o.web)],fing,th,kn:1};}
  // ---------- стакан анфас (держит правой, смотрим на него): пальцы обхватывают переднюю стенку стопкой — видно их тыл и ногти,
  // большой палец — за стеклом. Начало — центр стакана по высоте; R — полуширина стакана в единицах кисти (≈ .21), рука слева
  function glassF(o={}){const R=o.R||.23;
    const ys=[-.152,-.05,.05,.14],w=[[.118,.112,.106,.1],[.122,.116,.11,.102],[.114,.108,.102,.096],[.1,.095,.09,.084]],
      xs=[[-R-.02,-R*.48,-R*.02,R*.42],[-R-.025,-R*.47,R*.03,R*.5],[-R-.02,-R*.5,-R*.04,R*.38],[-R-.012,-R*.52,-R*.14,R*.16]];
    const fing=ys.map((y,i)=>fpts(xs[i].map((x,j)=>[x,y+(j?.012*Math.pow((x+R)/(2*R),2):-.004)]),w[i],{L:'f',nail:.7}));
    const palm=[[-R-.075,-.215],[-R-.005,-.21],[-R+.015,.195],[-R-.05,.27],[-R-.19,.4],[-R-.35,.37],[-R-.31,.13],[-R-.17,-.13]];
    const th=fpts([[-R-.13,-.15],[-R-.01,-.245],[-R+.13,-.275],[-R+.25,-.262]],[.18,.145,.128,.112],{L:'b',nail:0});
    return {palm,palmL:'f',fing,th,kn:0,sep:1};}
  // ---------- ручка, от первого лица (правая, пальцы к −y): указательный едет по ручке справа, большой давит слева,
  // средний под ней, безымянный и мизинец поджаты. Ладонь, перепонка и поджатые — за ручкой (она лежит на перепонке),
  // указательный и большой — перед ней. T — кончик ручки (на бумаге), Q — верх ручки (над тылом кисти)
  function pen(o={}){
    const index=fpts([[-.135,-.53],[-.19,-.7],[-.226,-.8],[-.25,-.878]],[.116,.108,.1,.092],{L:'f',nail:.85});
    const mid=fpts([[-.04,-.565],[-.075,-.725],[-.13,-.79],[-.17,-.79]],[.12,.112,.104,.096],{L:'b',nail:0});
    const ring=ftop([.06,-.552],.06,.395,[.112,.104,.097,.09],[.75,1.3,.9]);ring.L='b';
    const pinky=ftop([.15,-.51],.16,.31,[.098,.092,.086,.08],[.85,1.3,.9]);pinky.L='b';
    const th=fpts([[-.215,-.31],[-.255,-.4],[-.3,-.56],[-.287,-.69]],[.17,.148,.128,.112],{L:'f',nail:.75,ndir:-1});
    const thb=fpts([[-.1,-.07],[-.2,-.28],[-.24,-.38]],[.19,.17,.15],{L:'b',nail:0});
    return {palm:PALM,palmL:'b',ex:[{p:[[-.06,-.05],[-.21,-.16],[-.27,-.36],[-.2,-.47],[-.13,-.53],[-.1,-.3]],L:'b'}],fing:[index,mid,ring,pinky,thb],th,kn:1,sep:0,T:[-.3,-1.0],Q:[0,-.04]};}
  // ---------- карта, от первого лица (правая, пальцы к −y): кулак; карта лежит на боку согнутого указательного,
  // сверху её прижимает подушечка большого. C — центр карты, Ca — поворот её длинной стороны (в кисти)
  function card(o={}){
    const index=fpts([[-.135,-.53],[-.205,-.645],[-.195,-.735],[-.145,-.758]],[.118,.112,.106,.1],{L:'b',nail:0});
    const mid=ftop([-.035,-.57],-.02,.425,[.122,.114,.106,.098],[.8,1.35,.9]);
    const ring=ftop([.063,-.556],.06,.395,[.114,.106,.099,.092],[.85,1.35,.9]);
    const pinky=ftop([.155,-.512],.16,.31,[.1,.094,.088,.082],[.9,1.35,.9]);
    const th=fpts([[-.2,-.28],[-.255,-.38],[-.305,-.52],[-.28,-.655]],[.17,.15,.13,.115],{L:'f',nail:.85,ndir:-1});
    const thb=fpts([[-.1,-.07],[-.2,-.28],[-.24,-.37]],[.19,.17,.15],{L:'f',nail:0});
    return {palm:PALM,palmL:'f',ex:[{p:[[-.06,-.05],[-.21,-.16],[-.26,-.35],[-.2,-.46],[-.13,-.53],[-.1,-.3]],L:'f'}],fing:[index,mid,ring,pinky,thb],th,kn:1,sep:0,C:[-.33,-.82],Ca:-2.09};}
  // ---------- путь всех частей слоя (с общим сдвигом)
  const inL=(part,L,def)=>{const pl=part&&part.L||def||'f';return !L||L===pl;};
  function capsule(c,x1,y1,x2,y2,r1,r2){const a=Math.atan2(y2-y1,x2-x1),n=a+Math.PI/2;c.moveTo(x1+Math.cos(n)*r1,y1+Math.sin(n)*r1);
    c.arc(x2,y2,r2,n,n-Math.PI,true);c.arc(x1,y1,r1,n-Math.PI,n,true);c.closePath();}
  function chain(c,f,dx,dy,g){const p=f.p,w=f.w;for(let i=0;i<p.length-1;i++)capsule(c,p[i][0]+dx,p[i][1]+dy,p[i+1][0]+dx,p[i+1][1]+dy,w[i]/2+g,w[i+1]/2+g);}
  // все части одного обхода (против часовой на экране, как у капсул), иначе перекрытия ладони и пальцев «вычитаются» при nonzero
  const ccw=P=>{let a=0;for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];a+=p[0]*q[1]-q[0]*p[1];}return a>0?P.slice().reverse():P;};
  function smooth(c,P0,dx,dy){const P=ccw(P0),n=P.length,m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],s0=m(P[n-1],P[0]);c.moveTo(s0[0]+dx,s0[1]+dy);
    for(let i=0;i<n;i++){const q=P[i],nx=m(P[i],P[(i+1)%n]);c.quadraticCurveTo(q[0]+dx,q[1]+dy,nx[0]+dx,nx[1]+dy);}c.closePath();}
  function path(c,Hd,L,dx=0,dy=0,g=0){c.beginPath();
    if(Hd.palm&&inL({L:Hd.palmL},L))smooth(c,Hd.palm,dx,dy);
    if(Hd.ex)for(const e of Hd.ex){const P=e.p||e,EL=e.L||Hd.palmL;if(inL({L:EL},L))smooth(c,P,dx,dy);}
    for(const f of Hd.fing)if(inL(f,L))chain(c,f,dx,dy,g);
    if(Hd.th&&inL(Hd.th,L))chain(c,Hd.th,dx,dy,g);}
  const hasL=(Hd,L)=>(Hd.palm&&inL({L:Hd.palmL},L))||(Hd.ex&&Hd.ex.some(e=>inL({L:e.L||Hd.palmL},L)))||Hd.fing.some(f=>inL(f,L))||(Hd.th&&inL(Hd.th,L));
  // ---------- отрисовка кисти. o: x,y (запястье), ang (поворот всей кисти), s (длина кисти, px), side (1 — правая, −1 — левая),
  // pal (кожа), light — откуда свет на экране [x,y], layer 'b'|'f'|без — всё, lw — обводка px, cast — тень на стол {dx,dy,a,b}
  function draw(c,Hd,o){if(!hasL(Hd,o.layer))return;const s=o.s||100,sd=o.side||1,pal=o.pal||PAL.day,lw=(o.lw||2.1)/s,ang=o.ang||0;
    const ld=o.light||[-.62,-.78],ca=Math.cos(-ang),sa=Math.sin(-ang);let kx=(ld[0]*ca-ld[1]*sa)*sd,ky=ld[0]*sa+ld[1]*ca;const kn=Math.hypot(kx,ky)||1;kx/=kn;ky/=kn;
    const SW=o.sw??.05,RW=o.rw??.013,L=o.layer;
    c.save();c.translate(o.x,o.y);c.rotate(ang);c.scale(s*sd,s);c.lineJoin='round';c.lineCap='round';
    if(o.cast&&L!=='f'){const C=o.cast;c.save();c.fillStyle=`rgba(4,6,12,${C.a??.32})`;path(c,Hd,null,C.dx??.05,C.dy??.06,.012);c.filter=`blur(${Math.max(1,(C.b??.03)*s)}px)`;c.fill();c.restore();}
    // обводка: всё тёмным чуть шире, внутренняя половина потом закрашивается
    path(c,Hd,L);c.fillStyle=pal.ol;c.fill();c.lineWidth=lw*2;c.strokeStyle=pal.ol;c.stroke();
    c.save();path(c,Hd,L);c.clip();
    c.fillStyle=pal.rim;path(c,Hd,L);c.fill();
    c.fillStyle=pal.ss;path(c,Hd,L,kx*RW,ky*RW);c.fill();
    c.fillStyle=pal.sk;path(c,Hd,L,kx*(RW+SW),ky*(RW+SW));c.fill();
    // мягкий объём: к запястью и к теневому краю чуть темнее
    if(o.soft!==false){c.globalAlpha=.16;c.fillStyle=pal.ss;c.beginPath();c.ellipse(-kx*.25,-ky*.25+.12,.32,.38,0,0,7);c.fill();c.globalAlpha=1;}
    c.restore();
    // щели между пальцами
    const lc=pal.ol;c.strokeStyle=lc;c.lineWidth=lw*.95;c.globalAlpha=.62;
    const F=Hd.fing.filter(f=>inL(f,L));
    if(Hd.sep!=='none'&&Hd.sep!==0)for(let i=0;i<Hd.fing.length-1;i++){const a=Hd.fing[i],b=Hd.fing[i+1];if(!inL(a,L)||!inL(b,L))continue;
      const n=Math.min(a.p.length,b.p.length);c.beginPath();
      for(let j=0;j<n;j++){const pa=a.p[j],pb=b.p[j],wa=a.w[j]/2,wb=b.w[j]/2,d=Math.hypot(pb[0]-pa[0],pb[1]-pa[1])||1,k=wa/(wa+wb);
        const mx=lp(pa[0],pb[0],k),my=lp(pa[1],pb[1],k);if(j===0)c.moveTo(lp(mx,(pa[0]+pb[0])/2,.5),my+(Hd.sep==='h'?0:.0));else c.lineTo(mx,my);
        if(j===n-1){const ta=Math.atan2(pa[1]-a.p[j-1][1],pa[0]-a.p[j-1][0]);c.lineTo(mx-Math.cos(ta)*Math.min(wa,wb)*.6,my-Math.sin(ta)*Math.min(wa,wb)*.6);}}
      c.stroke();}
    c.globalAlpha=1;
    // сгибы у согнутых суставов (короткая дуга на тыльной стороне)
    for(const f of F){if(f.p.length<4)continue;for(let j=1;j<3;j++){const a0=f.p[j-1],a1=f.p[j],a2=f.p[j+1],t1=Math.atan2(a1[1]-a0[1],a1[0]-a0[0]),t2=Math.atan2(a2[1]-a1[1],a2[0]-a1[0]);let d=Math.abs(t2-t1);if(d>Math.PI)d=TAU-d;
      if(d>.55){const n=(t1+t2)/2+Math.PI/2,r=f.w[j]*.32;c.beginPath();c.moveTo(a1[0]+Math.cos(n)*r,a1[1]+Math.sin(n)*r);c.lineTo(a1[0]-Math.cos(n)*r,a1[1]-Math.sin(n)*r);c.globalAlpha=.4;c.stroke();c.globalAlpha=1;}}}
    // костяшки: блик над основанием пальцев (тыл)
    if(Hd.kn){c.fillStyle=pal.kn;for(const f of F){if(f.p.length<4)continue;const b=f.p[0],q=f.p[1],a=Math.atan2(q[1]-b[1],q[0]-b[0]);c.save();c.translate(b[0]+Math.cos(a)*.03+kx*.012,b[1]+Math.sin(a)*.03+ky*.012);c.rotate(a);
      c.globalAlpha=.55;c.beginPath();c.ellipse(0,0,.022,f.w[0]*.26,0,0,7);c.fill();c.restore();}c.globalAlpha=1;}
    // ногти
    const nails=[...F];if(Hd.th&&inL(Hd.th,L))nails.push(Hd.th);
    for(const f of nails){if(!(f.nail>.05))continue;const n=f.p.length,e=f.p[n-1],q=f.p[n-2],a=Math.atan2(e[1]-q[1],e[0]-q[0]),wd=f.w[n-1],ln=Math.min(Math.hypot(e[0]-q[0],e[1]-q[1])*.62,wd*1.15),sh=(f.ndir||0)*wd*.12;
      c.save();c.translate(e[0]-Math.cos(a)*ln*.5,e[1]-Math.sin(a)*ln*.5);c.rotate(a);c.translate(0,sh);c.globalAlpha=f.nail;
      c.beginPath();c.moveTo(-ln*.5,-wd*.26);c.lineTo(ln*.32,-wd*.28);c.quadraticCurveTo(ln*.58,0,ln*.32,wd*.28);c.lineTo(-ln*.5,wd*.26);c.closePath();c.fillStyle=pal.nl;c.fill();
      c.lineWidth=lw*.7;c.strokeStyle=pal.ol;c.globalAlpha=f.nail*.5;c.stroke();c.restore();}
    c.globalAlpha=1;c.restore();}
  // ---------- трубка (рукав, манжета): тот же свет — тень от света, контровой, тонкая обводка
  function tube(c,pts,ws,col,o={}){const n=pts.length,Lp=[],Rp=[];
    for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,nx=-dy/d,ny=dx/d,w=ws[i]/2;Lp.push([pts[i][0]+nx*w,pts[i][1]+ny*w]);Rp.push([pts[i][0]-nx*w,pts[i][1]-ny*w]);}
    const sh=()=>{c.beginPath();c.moveTo(Lp[0][0],Lp[0][1]);for(let i=1;i<n;i++)c.lineTo(Lp[i][0],Lp[i][1]);
      if(o.capEnd){const e=pts[n-1],a=pts[n-2],dd=Math.hypot(e[0]-a[0],e[1]-a[1])||1;c.quadraticCurveTo(e[0]+(e[0]-a[0])/dd*ws[n-1]*.35,e[1]+(e[1]-a[1])/dd*ws[n-1]*.35,Rp[n-1][0],Rp[n-1][1]);}else c.lineTo(Rp[n-1][0],Rp[n-1][1]);
      for(let i=n-2;i>=0;i--)c.lineTo(Rp[i][0],Rp[i][1]);c.closePath();};
    const ld=o.light||[-.62,-.78],lw=o.lw||2.1;
    sh();c.lineJoin='round';c.fillStyle=o.ol||'#141018';c.fill();c.lineWidth=lw*2;c.strokeStyle=o.ol||'#141018';c.stroke();
    c.save();sh();c.clip();const SW=o.sw??ws[0]*.3,RW=o.rw??2.2;
    c.fillStyle=o.rim||col;c.fillRect(-4000,-4000,8000,8000);
    c.save();c.translate(ld[0]*RW,ld[1]*RW);c.fillStyle=o.sh||col;sh();c.fill();c.restore();
    c.save();c.translate(ld[0]*(RW+SW),ld[1]*(RW+SW));c.fillStyle=col;sh();c.fill();c.restore();
    if(o.fold){c.strokeStyle=o.ol||'#141018';c.globalAlpha=.35;c.lineWidth=lw*.8;for(const [k,len] of o.fold){const i=Math.floor(k*(n-1)),p=pts[i],q=pts[Math.min(n-1,i+1)],a=Math.atan2(q[1]-p[1],q[0]-p[0])+Math.PI/2,w=ws[i]*len/2;
      c.beginPath();c.moveTo(p[0]+Math.cos(a)*w,p[1]+Math.sin(a)*w);c.quadraticCurveTo(p[0]+Math.cos(a-Math.PI/2)*w*.25,p[1]+Math.sin(a-Math.PI/2)*w*.25,p[0]-Math.cos(a)*w*.3,p[1]-Math.sin(a)*w*.3);c.stroke();}c.globalAlpha=1;}
    c.restore();return {L:Lp,R:Rp};}
  // ---------- рука от локтя: рукав (pts от локтя к запястью, ширины ws), манжета по оси предплечья, кисть.
  // o.hand — кисть (Hd), o.hs — её длина px, o.wrist — доворот кисти от оси предплечья, o.obj — предмет между слоями,
  // o.clip — функция обрезки (край стола), o.cloth {c,sh,rim}, o.cuff {c,sh} | false
  function arm(c,o){const pts=o.pts,n=pts.length,e=pts[n-1],q=pts[n-2],fa=Math.atan2(e[1]-q[1],e[0]-q[0]),pal=o.pal||PAL.day,ld=o.light;
    const hx=e[0]+Math.cos(fa)*o.hs*.05,hy=e[1]+Math.sin(fa)*o.hs*.05,hang=fa+Math.PI/2+(o.wrist||0),HO={s:o.hs,side:o.side||1,pal,light:ld,lw:o.lw,cast:o.cast,sw:o.hsw};
    c.save();if(o.clip){o.clip(c);c.clip();}
    if(o.hand){draw(c,o.hand,{...HO,x:hx,y:hy,ang:hang,layer:'b'});if(o.obj)o.obj(c);draw(c,o.hand,{...HO,x:hx,y:hy,ang:hang,layer:'f'});}
    const ws=o.ws,cuW=ws[n-1]*1.02,cl2=o.cloth||{c:'#22262f',sh:'#13161c',rim:'#cfdcf0'};
    if(o.cuff!==false){const cu=o.cuff||{c:'#e8ebf0',sh:'#9aa3b1'},a=fa,c0=[e[0]-Math.cos(a)*o.hs*.12,e[1]-Math.sin(a)*o.hs*.12],c1=[e[0]+Math.cos(a)*o.hs*.035,e[1]+Math.sin(a)*o.hs*.035];
      tube(c,[c0,c1],[cuW*.98,cuW*.94],cu.c,{sh:cu.sh,rim:cl2.rim,light:ld,lw:o.lw,sw:cuW*.28,ol:pal.ol});}
    const sp=pts.slice();sp[n-1]=[e[0]-Math.cos(fa)*o.hs*.1,e[1]-Math.sin(fa)*o.hs*.1];
    tube(c,sp,ws.map((w,i)=>i===n-1?w*1.08:w),cl2.c,{sh:cl2.sh,rim:cl2.rim,light:ld,lw:o.lw,fold:o.fold,ol:o.ol});
    c.restore();return {hx,hy,hang};}
  // точка кисти → экран (те же x,y,ang,s,side, что у draw)
  const pt=(o,p)=>{const a=o.ang||0,sd=o.side||1,x=p[0]*sd*o.s,y=p[1]*o.s;return [o.x+x*Math.cos(a)-y*Math.sin(a),o.y+x*Math.sin(a)+y*Math.cos(a)];};
  return {PAL,top,glassF,pen,card,draw,tube,arm,ftop,fpts,pt};})();
