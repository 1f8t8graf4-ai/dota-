/* «Александр» v8 (03.12) — конь и всадник заново: цельные плоские силуэты в подаче Династии, а не «полуреализм».
   Андрей: «конь должен быть НЕ квадратный», «типы должны быть НЕ УРОДЫ»; ТЗ Gemini: ганаш и округлая морда, глаз с бликом,
   шея без ступеньки, яркая уздечка, пышный хвост, на дыбах передние ноги подогнуты; всадник — посадка, без «подгузника»,
   плащ большим треугольником за спиной, лицо читается, кромка света тонкая, без пересвета.
   Скелет — тот же, что у horse5 (hrig5/hleg5, позы hpStand/hpWalk/hpGallop/hpRear), поэтому все сцены получают нового коня сразу.
   Рисуется в профиль (вправо или влево); остальные ракурсы — старый horse5.
   Всё — в единицах коня (холка 1.58 ≈ 1.5 м), экран: x + p.x·k·sgn, gy + p.y·k. */
const H8={col:'#1c1a21',far:'#111015',hair:'#0b0a0d',sheen:'#4a4453',hoof:'#2c282c',rein:'#9c1b20',strap:'#c42a2f',gold:'#e2b04a'};
let H8C=null;
function h8cv(){if(!H8C){const mk=()=>{const e=document.createElement('canvas');e.width=W;e.height=H;return e;};H8C={a:mk(),b:mk()};}return H8C;}
// гладкая замкнутая/открытая кривая через точки (Катмулл–Ром → Безье)
function crTo(g,P,closed){const n=P.length;if(n<2)return;const at=i=>closed?P[(i+n)%n]:P[Math.max(0,Math.min(n-1,i))];
  if(!closed)g.lineTo(P[0][0],P[0][1]);const m=closed?n:n-1;
  for(let i=0;i<m;i++){const p0=at(i-1),p1=at(i),p2=at(i+1),p3=at(i+2);g.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}}
function crPath(P,closed=true){const g=new Path2D();g.moveTo(P[0][0],P[0][1]);crTo(g,P,closed);if(closed)g.closePath();return g;}
// конус-капсула между двумя кругами
function capsP(g,a,ra,b,rb){// круг a, круг b и четырёхугольник по касательным — отдельными подпутями одного направления
  const circ=(p,r)=>{g.moveTo(p[0]+r,p[1]);g.arc(p[0],p[1],r,0,TAU,false);g.closePath();};circ(a,ra);circ(b,rb);
  const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1e-6;if(d<=Math.abs(ra-rb))return;
  const ux=dx/d,uy=dy/d,s=(ra-rb)/d,cs=Math.sqrt(Math.max(0,1-s*s)),nx=-uy,ny=ux,t1=[ux*s+nx*cs,uy*s+ny*cs],t2=[ux*s-nx*cs,uy*s-ny*cs];
  const q=[[a[0]+t1[0]*ra,a[1]+t1[1]*ra],[b[0]+t1[0]*rb,b[1]+t1[1]*rb],[b[0]+t2[0]*rb,b[1]+t2[1]*rb],[a[0]+t2[0]*ra,a[1]+t2[1]*ra]];
  const cw=((q[1][0]-q[0][0])*(q[2][1]-q[0][1])-(q[1][1]-q[0][1])*(q[2][0]-q[0][0]))>0;const o=cw?q:q.slice().reverse();g.moveTo(...o[0]);for(const z of o.slice(1))g.lineTo(...z);g.closePath();}
function chainP(g,pts,rs){for(let i=0;i<pts.length-1;i++){const q=new Path2D();capsP(q,pts[i],rs[i],pts[i+1],rs[i+1]);(g._parts||(g._parts=[])).push(q);}}
// заливка составного пути: каждая капсула отдельно (иначе встречные дуги вырезают дырки)
function fillP(ctx,g){ctx.fill(g);if(g._parts){for(const q of g._parts)ctx.fill(q);}}
const lp2=(a,b,u)=>[lp(a[0],b[0],u),lp(a[1],b[1],u)];
// кромка света: пиксели силуэта, у которых сосед в сторону света — пусто
function rimOf(src,dx,dy,col,a=1){const {b}=h8cv(),g=b.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.clearRect(0,0,W,H);
  g.drawImage(src,0,0);g.globalCompositeOperation='destination-out';g.drawImage(src,-dx,-dy);g.globalCompositeOperation='source-in';g.fillStyle=rgba(col,a);g.fillRect(-4*W,-4*H,9*W,9*H);g.globalCompositeOperation='source-over';return b;}

function horse8(c,x,gy,k,yaw,P,o={}){
  const J=hrig5(P),sgn=Math.cos(yaw)>=0?1:-1,t=o.t||0,spd=cl((o.speed||0)/10,0,1),col=o.col||H8.col,hair=o.hair||H8.hair;
  const M=p=>[x+p[0]*k*sgn,gy+p[1]*k],pr=p=>[x+p[0]*k*sgn,gy+p[1]*k,(p[2]||0)*sgn];
  const legs={};for(const n of ['LF','RF','LH','RH'])legs[n]=hleg5(J,P,n);
  for(const n of ['LF','RF']){const L5=legs[n],Lp=P.legs[n];if(!Lp||!Lp.fx)continue;const f=cl(Lp.fold||0,0,1),sd=n==='LF'?1:-1,kk=Math.sin(t*5.5+(sd>0?0:1.4))*.12*f;
    const mid=[L5.top[0]+Math.cos(-.1+kk)*.37,L5.top[1]+Math.sin(-.1+kk)*.37],fet=[mid[0]-.06+kk*.2,mid[1]+.3],hoof=[fet[0]+.04,fet[1]+.13];
    L5.mid=lp2(L5.mid,mid,f).concat([L5.mid[2]]);L5.fet=lp2(L5.fet,fet,f).concat([L5.fet[2]]);L5.hoof=lp2(L5.hoof,hoof,f).concat([L5.hoof[2]]);}
  const isNear=n=>(n[0]==='L'?-1:1)*sgn>0;
  // голова и шея
  const nk=P.neck||0,hd=P.head||0,pit=P.pitch||0,ha=-1.02+hd+pit*.6,dir=[Math.cos(ha),-Math.sin(ha)],nrm=[-dir[1],dir[0]],hl=.72;
  const pl=J.at(1.27+hd*.04-nk*.18,-1.95-nk*.42,0);
  const Hh=(u,d)=>[pl[0]+dir[0]*u*hl+nrm[0]*d,pl[1]+dir[1]*u*hl+nrm[1]*d];
  const mo=(P.mouth||0);
  const headPts=[[.08,.15],[.17,.205],[.28,.215],[.39,.18],[.52,.125],[.68,.105],[.81,.097],[.885,.115+mo*.03],[.95,.1+mo*.05],[.985,.07+mo*.03],[1.005,.036],[1.012,-.008],[.988,-.055],[.9,-.082],[.7,-.094],[.46,-.104],[.29,-.112],[.15,-.106],[.04,-.075],[-.02,-.045]].map(q=>Hh(q[0],q[1]));
  const W0=J.at(.46,-1.585,0),PT=Hh(-.02,-.045),TL=Hh(.08,.15),F0=J.at(.93,-1.13,0);
  const crestC1=J.at(.76,-1.76-nk*.12,0),crestC2=[PT[0]-dir[0]*.2*hl-nrm[0]*.06,PT[1]-dir[1]*.2*hl-nrm[1]*.06];
  const thrC1=J.at(1.03,-1.33-nk*.1,0),thrC2=[TL[0]+nrm[0]*.1-dir[0]*.05,TL[1]+nrm[1]*.1-dir[1]*.05];
  const bz=(a,b,c3,d,u)=>{const v=1-u;return [v*v*v*a[0]+3*v*v*u*b[0]+3*v*u*u*c3[0]+u*u*u*d[0],v*v*v*a[1]+3*v*v*u*b[1]+3*v*u*u*c3[1]+u*u*u*d[1]];};
  const crest=u=>bz(W0,crestC1,crestC2,PT,u);
  // корпус одной линией: холка → спина → круп → ягодица → (бедро) → живот → грудь → горло → морда → лоб → гребень → холка
  const top=[[.3,-1.538],[.1,-1.495],[-.1,-1.483],[-.3,-1.5],[-.46,-1.534],[-.62,-1.545],[-.76,-1.5],[-.86,-1.425],[-.935,-1.32],[-.955,-1.19],[-.92,-1.06]].map(q=>J.at(q[0],q[1],0));
  const bot=[[-.62,-1.0],[-.42,-.94],[-.2,-.88],[.05,-.85],[.3,-.84],[.5,-.85],[.66,-.9],[.82,-.97],[.92,-1.05]].map(q=>J.at(q[0],q[1],0));
  const L=[];const push=p=>L.push(M(p));
  push(W0);top.forEach(push);bot.forEach(push);push(F0);
  {const E=Hh(.22,.212),C2=Hh(.02,.26);for(let i=1;i<=9;i++)push(bz(F0,thrC1,C2,E,i/9));}
  headPts.slice(3).forEach(push);
  for(let i=1;i<=9;i++)push(crest(1-i/10));
  // ноги: плечо/бедро — массы, дальше сужение, суставы утолщением, копыто
  const legPath=(L5,g)=>{const f=L5.fore,T0=L5.top,Mi=L5.mid,Fe=L5.fet,Ho=L5.hoof,up=f?J.at(.6,-1.3,0):J.at(-.66,-1.26,0);
    const hoofTop=[Ho[0]-.01,Ho[1]-.07];
    if(f)chainP(g,[M(up),M(T0),M(lp2(T0,Mi,.55)),M(Mi),M(lp2(Mi,Fe,.5)),M(Fe),M(hoofTop)],[.19*k,.115*k,.074*k,.054*k,.038*k,.046*k,.036*k]);
    else{chainP(g,[M(up),M(J.at(-.5,-1.06,0)),M(T0),M(lp2(T0,Mi,.5)),M(Mi),M(lp2(Mi,Fe,.5)),M(Fe),M(hoofTop)],[.25*k,.2*k,.14*k,.085*k,.056*k,.038*k,.046*k,.036*k]);
      const hb=M([Mi[0]-.055,Mi[1]-.025]);g.moveTo(hb[0]+.034*k,hb[1]);g.arc(hb[0],hb[1],.034*k,0,TAU);}};
  const hoofPath=(L5)=>{const Ho=L5.hoof,a=Math.atan2(L5.hoof[1]-L5.fet[1],L5.hoof[0]-L5.fet[0])-Math.PI/2,ca=Math.cos(a),sa=Math.sin(a),q=(dx,dy)=>M([Ho[0]+dx*ca-dy*sa,Ho[1]+dx*sa+dy*ca]);
    const g=new Path2D(),p=[q(-.045,-.075),q(.04,-.075),q(.068,0),q(-.05,0)];g.moveTo(...p[0]);for(const z of p.slice(1))g.lineTo(...z);g.closePath();return g;};
  // хвост: от репицы, пышный, висит по силе тяжести, на скаку струится назад
  const tailPts=(f)=>{const R0=J.at(-.885,-1.42,0),sw=Math.sin(t*(2.2+5*spd)+f*1.3)*(.03+.05*spd),out=[R0];
    for(let i=1;i<=8;i++){const u=i/8,bx=R0[0]-.1*u-spd*.95*u+sw*u*u+f*.07*u-(1-spd)*.05*Math.sin(Math.PI*u),by=R0[1]+(1-spd*.8)*1.1*u*(1-.15*u)+spd*(.12*u*u+.05*Math.sin(t*12+u*5+f)*u)-spd*.1*u;out.push([bx,by]);}return out;};
  const tailP=(g,f,w)=>{const pts=tailPts(f).map(M),rs=pts.map((_,i)=>{const u=i/(pts.length-1);return k*w*(lp(.06,.15,ss(0,.3,u))*lp(1,.3,ss(.6,1,u)));});chainP(g,pts,rs);};
  // грива по гребню, чёлка
  const maneP=(g)=>{const pts=[],rs=[];for(let i=0;i<=12;i++){const u=lp(.06,.98,i/12),p=crest(u),q=crest(Math.min(1,u+.02)),tx=q[0]-p[0],ty=q[1]-p[1],l=Math.hypot(tx,ty)||1,nx=ty/l,ny=-tx/l;
      const w=lp(.055,.04,u)*(1+.25*Math.sin(i*1.9+t*(2+8*spd))),fl=spd*.06*u;pts.push(M([p[0]+nx*w*.6-fl,p[1]+ny*w*.6+fl*.3]));rs.push(w*k*.75);}chainP(g,pts,rs);
    const a=Hh(-.02,-.07),b=Hh(.12,-.1+.006*Math.sin(t*3));capsP(g,M(a),.04*k,M(b),.016*k);};
  const earP=(g,far)=>{const ea=(P.ears||0),tilt=.25-ea*.55+(far?.12:0),b=Hh(.02,-.06),bx=b[0]-(far?.02:0),tip=[bx-Math.sin(tilt)*.2,b[1]-Math.cos(tilt)*.2],w=.045;
    const m=lp2([bx,b[1]],tip,.45),px=Math.cos(tilt)*w,py=-Math.sin(tilt)*w;const p=[M([bx-px,b[1]-py]),M([m[0]-px*1.15,m[1]-py*1.15]),M(tip),M([m[0]+px*1.05,m[1]+py*1.05]),M([bx+px,b[1]+py])];
    g.moveTo(...p[0]);crTo(g,p.slice(1),false);g.closePath();};
  const {a:A}=h8cv(),g=A.getContext('2d');
  const prep=()=>{g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.clearRect(0,0,W,H);g.setTransform(c.getTransform());};
  const px=X=>{c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(X,0,0);c.restore();};
  const ld=[LT.x*sgn>0?1:-1,LT.y<0?-1:1],rw=Math.max(1.5,Math.min(5,k*.012)),dx=Math.round(-LT.x*rw),dy=Math.round(-LT.y*rw*.8);
  if(!o.noShadow){const g0=M([J.cen[0],0]);gsh(c,g0[0],gy+2,k*1.05,k*.12,.45);}
  // 1. дальние ноги, дальнее ухо — темнее, за корпусом
  prep();{const gp=new Path2D();for(const n in legs)if(!isNear(n))legPath(legs[n],gp);earP(gp,1);g.fillStyle=H8.far;fillP(g,gp);for(const n in legs)if(!isNear(n)){g.fillStyle='#1d1a1d';g.fill(hoofPath(legs[n]));}}
  px(A);px(rimOf(A,dx,dy,LT.col,.55));
  if(o.under)o.under(c,{J,pr,_k:k,_sgn:sgn,_x:x,_gy:gy,withers:J.at(.42,-1.58,0),bit:[...Hh(.95,.08),0]});// плащ всадника и прочее — за корпусом
  // 2. корпус + ближние ноги + хвост + грива — одна форма
  prep();{const body=crPath(L,true);g.fillStyle=col;g.fill(body);const gp=new Path2D();for(const n in legs)if(isNear(n))legPath(legs[n],gp);fillP(g,gp);
    const gt=new Path2D();for(const f of [-1,0,1])tailP(gt,f,f?.75:1);g.fillStyle=hair;fillP(g,gt);const gm=new Path2D();maneP(gm);g.fillStyle=hair;fillP(g,gm);
    g.fillStyle=col;const ge=new Path2D();earP(ge,0);g.fill(ge);
    // объём, как аэрограф: низ темнее, плечо/бедро/скула — мягкий отсвет
    g.globalCompositeOperation='source-atop';
    const wt=M(J.at(0,-1.55,0)),bl=M(J.at(0,-.8,0));g.fillStyle=LG(g,0,wt[1],0,bl[1]+k*.1,[[0,'rgba(0,0,0,0)'],[.6,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.35)']]);g.fillRect(-4*W,-4*H,9*W,9*H);
    for(const [p,r,a] of [[J.at(.5,-1.32,0),.32,.55],[J.at(-.6,-1.36,0),.36,.5],[Hh(.3,.08),.16,.45],[J.at(.85,-1.55,0),.22,.3]]){const q=M(p);g.fillStyle=RG(g,q[0],q[1],0,r*k,[[0,rgba(H8.sheen,a)],[1,rgba(H8.sheen,0)]]);g.fillRect(q[0]-r*k,q[1]-r*k,2*r*k,2*r*k);}
    for(const n in legs)if(isNear(n)){g.fillStyle=H8.hoof;g.fill(hoofPath(legs[n]));}
    g.globalCompositeOperation='source-over';}
  px(A);{const C2=h8cv();if(!C2.last){C2.last=document.createElement('canvas');C2.last.width=W;C2.last.height=H;}const lg=C2.last.getContext('2d');lg.clearRect(0,0,W,H);lg.drawImage(A,0,0);}
  px(rimOf(A,dx,dy,LT.col,.95));
  // 3. детали морды: глаз, ноздря, рот, уздечка
  const wild=cl((P.ears||0)*-1,0,1);
  if(k>14){c.save();c.lineCap='round';c.lineJoin='round';
    const E=Hh(.27,-.03),er=.034*k,ang=Math.atan2(dir[1],dir[0]*sgn);
    c.translate(...M(E).map((v,i)=>i===0?v:v));// уже в экране
    c.restore();
    const Es=M(E);c.save();c.translate(Es[0],Es[1]);c.rotate(ang*0+(sgn>0?Math.atan2(dir[1],dir[0]):Math.atan2(dir[1],-dir[0])));
    // веко-ободок, белок у заднего угла (дикий взгляд), тёмный глаз, блик
    c.fillStyle='#3b3540';c.beginPath();c.ellipse(0,0,er*1.45,er*1.0,0,0,TAU);c.fill();
    if(wild>.05){c.fillStyle=rgba('#efe6da',.9*wild);c.beginPath();c.ellipse(-sgn*er*.35,0,er*.95,er*.62,0,0,TAU);c.fill();}
    c.fillStyle='#120d0c';c.beginPath();c.ellipse(sgn*er*.1,0,er*1.0,er*.7,0,0,TAU);c.fill();
    c.fillStyle='#5a3418';c.beginPath();c.ellipse(sgn*er*.18,er*.08,er*.55,er*.45,0,0,TAU);c.fill();
    c.fillStyle='#120d0c';c.beginPath();c.ellipse(sgn*er*.22,er*.05,er*.3,er*.32,0,0,TAU);c.fill();
    c.fillStyle='#ffffff';c.beginPath();c.arc(sgn*er*.45,-er*.25,Math.max(1.2,er*.24),0,TAU);c.fill();
    c.strokeStyle='#08070a';c.lineWidth=Math.max(1,er*.22);c.beginPath();c.ellipse(sgn*er*.1,-er*.05,er*1.05,er*.8,0,Math.PI*1.08,Math.PI*1.92);c.stroke();
    c.restore();
    // ноздря и рот
    const N=M(Hh(.9,-.005));c.fillStyle='#050406';c.save();c.translate(N[0],N[1]);c.rotate(Math.atan2(dir[1],dir[0]*sgn));c.beginPath();c.ellipse(0,0,.03*k,.017*k,0,0,TAU);c.fill();c.restore();
    const m0=M(Hh(.84,.09)),m1=M(Hh(.97,.075));c.strokeStyle='#060507';c.lineWidth=Math.max(1,k*.008);c.beginPath();c.moveTo(...m0);c.lineTo(...m1);c.stroke();
    // уздечка: нащёчный ремень, налобный, капсюль, кольцо удил — красная кожа с золотом
    if(!o.noTack){const sw=Math.max(1.4,k*.018);c.strokeStyle=H8.strap;c.lineWidth=sw;
      const cr=[M(Hh(.06,-.055)),M(Hh(.2,.08)),M(Hh(.62,.07)),M(Hh(.95,.08))];c.beginPath();c.moveTo(...cr[0]);c.quadraticCurveTo(...cr[1],...M(Hh(.42,.07)));c.lineTo(...cr[3]);c.stroke();
      const nb0=M(Hh(.6,-.1)),nb1=M(Hh(.62,.105));c.beginPath();c.moveTo(...nb0);c.lineTo(...nb1);c.stroke();
      const bb0=M(Hh(.11,-.108)),bb1=M(Hh(.14,.0));c.beginPath();c.moveTo(...bb0);c.lineTo(...bb1);c.stroke();
      const tl0=M(Hh(.05,-.03)),tl1=M(Hh(.13,.19));c.lineWidth=sw*.8;c.beginPath();c.moveTo(...tl0);c.lineTo(...tl1);c.stroke();
      const bit=M(Hh(.95,.08));c.strokeStyle=H8.gold;c.lineWidth=Math.max(1.2,sw*.7);c.beginPath();c.arc(bit[0],bit[1],Math.max(2,k*.022),0,TAU);c.stroke();
      for(const u of [.6,.13]){const q=M(Hh(u,u>.5?-.1:-.108));c.fillStyle=H8.gold;c.beginPath();c.arc(q[0],q[1],Math.max(1.5,k*.014),0,TAU);c.fill();}}}
  // чепрак — маленький, на спине, с золотой каймой
  if(o.blanket){const q=[J.at(.27,-1.565),J.at(.02,-1.53),J.at(-.24,-1.51),J.at(-.24,-1.34),J.at(-.02,-1.31),J.at(.26,-1.33)].map(M),bp=crPath(q,true);
    c.fillStyle=o.blanket;c.fill(bp);c.strokeStyle=H8.gold;c.lineWidth=Math.max(1.5,k*.02);c.stroke(bp);}
  return {J,pr,legs,_h8:1,_x:x,_gy:gy,_k:k,_yaw:yaw,_sgn:sgn,saddle:J.at(.05,-1.58,0),withers:J.at(.42,-1.58,0),bit:[...Hh(.95,.08),0],head:Hh,hdir:dir,P};}

/* ---------- всадник ---------- */
const R8C={alex:{tun:'#ece4d2',trim:'#c99a3c',sleeve:'#b3232a',skin:'#dca47a',skinD:'#b9805a',hair:'#e0b04e',hairD:'#b88430',greave:'#cfa043',sandal:'#6b4528',cape:'#b11f27',capeD:'#7e1219',plume:'#f7f2e8'},
  comp:{tun:'#d8cdb6',trim:'#9a7a3a',sleeve:'#2b4aa8',skin:'#c9946a',skinD:'#a77450',hair:'#4a2e1c',hairD:'#2e1c10',greave:'#a8823c',sandal:'#5a3a22',cape:'#7a2a3a',capeD:'#521a26',plume:null,helm:'#b8923e'},
  pers:{tun:'#6a2a5a',trim:'#d6a640',sleeve:'#e0b04e',skin:'#b98058',skinD:'#94603e',hair:'#1c120c',hairD:'#0e0806',greave:'#3a2a50',sandal:'#3a2418',cape:'#3a2a6a',capeD:'#241a44',plume:null,beard:1}};
function riderJ8(R,o){const J=R.J,a=J.ang(.05),S=J.at(.07,-1.6,0),st=o.stab??.7,lean=o.lean??.2;
  const hu=[Math.sin(a)*-1,-Math.cos(a)],wu=[0,-1],u0=[lp(hu[0],wu[0],st),lp(hu[1],wu[1],st)],ul=Math.hypot(...u0);let U=[u0[0]/ul,u0[1]/ul];
  const rot=(v,b)=>[v[0]*Math.cos(b)-v[1]*Math.sin(b),v[0]*Math.sin(b)+v[1]*Math.cos(b)];U=rot(U,lean);const Fw=[-U[1],U[0]];
  const hf=[Math.cos(a),-Math.sin(a)],th=rot(hf,1.0+(o.kick||0)),sh=rot(hf,1.72-(o.kick||0)*.6);
  const Hp=[S[0],S[1]],Kn=[Hp[0]+th[0]*.44,Hp[1]+th[1]*.44],An=[Kn[0]+sh[0]*.42,Kn[1]+sh[1]*.42],Toe=[An[0]+hf[0]*.16+.02,An[1]+hf[1]*.16+.04];
  const Sh=[Hp[0]+U[0]*.5,Hp[1]+U[1]*.5],Nb=[Sh[0]+U[0]*.05,Sh[1]+U[1]*.05],Hc=[Nb[0]+U[0]*.14+Fw[0]*.03,Nb[1]+U[1]*.14+Fw[1]*.03];
  const hand=o.handT||(R.withers?[R.withers[0]+.06,R.withers[1]-.3]:[Sh[0]+.3,Sh[1]+.2]);
  const ik=(a0,t,l1,l2,pole)=>{let dx=t[0]-a0[0],dy=t[1]-a0[1],d=Math.hypot(dx,dy);const mx=(l1+l2)*.995;if(d>mx){dx*=mx/d;dy*=mx/d;d=mx;}const th2=Math.atan2(dy,dx),al=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)),an=th2+al*pole;return [[a0[0]+Math.cos(an)*l1,a0[1]+Math.sin(an)*l1],[a0[0]+dx,a0[1]+dy]];};
  const shJ=[Sh[0]-Fw[0]*.01,Sh[1]-Fw[1]*.01];const [El,Hd]=ik(shJ,hand,.29,.27,1);const hand2=o.hand2||[hand[0]-.03,hand[1]+.02];const [El2,Hd2]=ik([shJ[0]+.02,shJ[1]],hand2,.29,.27,1);
  return {a,U,Fw,Hp,Kn,An,Toe,Sh,Nb,Hc,El,Hd,El2,Hd2,shJ};}
// плащ — за конём и всадником: большой треугольник от плеч, по ветру
function riderCape8(c,R,o={}){const C=R8C[o.cos||'alex'];if(!C.cape||o.noCape)return;const Q=riderJ8(R,o),M=p=>R.pr(p),t=o.t||0,w=cl(o.wind??.6,0,1.6),len=o.capeL??1.05;
  const back=[-Q.Fw[0],-Q.Fw[1]],up=Q.U,A=[Q.Sh[0]+back[0]*.07+up[0]*.03,Q.Sh[1]+back[1]*.07+up[1]*.03],B=[Q.Sh[0]+Q.Fw[0]*.04,Q.Sh[1]+Q.Fw[1]*.04];
  const wv=(u,ph)=>Math.sin(t*(5+3*w)-u*4+ph)*.05*u*(.4+w);
  const T1=[A[0]+back[0]*len*(.35+.6*Math.min(1,w))+up[0]*.05,A[1]+back[1]*len*(.35+.6*Math.min(1,w))+lp(.8,.12,Math.min(1,w))*len*.85+wv(1,0)];
  const T2=[Q.Hp[0]+back[0]*len*(.25+.4*Math.min(1,w)),Q.Hp[1]+len*lp(.45,.12,Math.min(1,w))+wv(1,1.5)];
  const m1=[lp(A[0],T1[0],.5)+up[0]*.04,lp(A[1],T1[1],.5)-.03+wv(.5,0)],m2=[lp(T1[0],T2[0],.5)+back[0]*.05,lp(T1[1],T2[1],.5)+wv(.7,.8)],m3=[lp(B[0],T2[0],.5)+back[0]*.02,lp(B[1],T2[1],.5)+wv(.5,2)];
  const pts=[A,m1,T1,m2,T2,m3,B].map(M),pa=crPath(pts,true);c.save();c.fillStyle=C.cape;c.fill(pa);c.clip(pa);
  const s0=M(Q.Sh),s1=M(T2);c.fillStyle=LG(c,s0[0],s0[1],s1[0],s1[1],[[0,rgba(C.capeD,.0)],[.6,rgba(C.capeD,.35)],[1,rgba(C.capeD,.7)]]);c.fillRect(-4*W,-4*H,9*W,9*H);
  c.strokeStyle=rgba(C.capeD,.6);c.lineWidth=Math.max(1,R._k*.01);for(let i=1;i<3;i++){const f=i/3,p0=M(lp2(A,B,f)),p1=M(lp2(T1,T2,f));c.beginPath();c.moveTo(...p0);c.quadraticCurveTo(...M(lp2(lp2(A,B,f),lp2(T1,T2,f),.5).map((v,j)=>v+(j?wv(.5,i):0))),...p1);c.stroke();}
  c.restore();}
function rider8(c,R,o={}){const C=R8C[o.cos||'alex'],Q=riderJ8(R,o),k=R._k,M=p=>R.pr(p),sgn=R._sgn,t=o.t||0;c.save();c.lineCap='round';c.lineJoin='round';
  const caps=(pts,rs,col)=>{const g=new Path2D();chainP(g,pts.map(M),rs.map(r=>r*k));c.fillStyle=col;fillP(c,g);return g._parts[0];};
  const poly=(pts,col,cl2)=>{const g=crPath(pts.map(M),cl2!==false);c.fillStyle=col;c.fill(g);return g;};
  const U=Q.U,F=Q.Fw,add=(p,f,u)=>[p[0]+F[0]*f+U[0]*u,p[1]+F[1]*f+U[1]*u];
  // поводья — от кистей к удилам
  if(R.bit&&!o.noReins){c.strokeStyle=H8.rein;c.lineWidth=Math.max(1.2,k*.012);for(const h of [Q.Hd2,Q.Hd]){const a0=M(h),b0=M(R.bit),mid=[(a0[0]+b0[0])/2,Math.max(a0[1],b0[1])+k*.04];c.beginPath();c.moveTo(...a0);c.quadraticCurveTo(...mid,...b0);c.stroke();}}
  // дальняя рука — темнее, за корпусом
  caps([Q.shJ,Q.El2,Q.Hd2],[.05,.038,.034],mixh(C.skin,'#000000',.35));
  // корпус: хитон по фигуре — спина, плечо, грудь, талия
  const torso=[add(Q.Hp,-.11,.02),add(Q.Hp,-.12,.2),add(Q.Sh,-.12,-.06),add(Q.Sh,-.07,.03),add(Q.Sh,.03,.05),add(Q.Sh,.12,-.02),add(Q.Sh,.13,-.14),add(Q.Hp,.12,.28),add(Q.Hp,.1,.14),add(Q.Hp,.13,.02)];
  const tg=poly(torso,C.tun);c.save();c.clip(tg);const s0=M(add(Q.Sh,.1,0)),s1=M(add(Q.Hp,-.15,0));c.fillStyle=LG(c,s0[0],s0[1],s1[0],s1[1],[[0,'rgba(255,255,255,0)'],[1,'rgba(90,60,40,.28)']]);c.fillRect(-4*W,-4*H,9*W,9*H);
  // пояс, кайма, плечевой щиток
  const b0=M(add(Q.Hp,-.13,.17)),b1=M(add(Q.Hp,.15,.2));c.strokeStyle=C.trim;c.lineWidth=.04*k;c.beginPath();c.moveTo(...b0);c.lineTo(...b1);c.stroke();
  c.restore();
  const ep=poly([add(Q.Sh,-.1,.02),add(Q.Sh,0,.06),add(Q.Sh,.09,.01),add(Q.Sh,.05,-.1),add(Q.Sh,-.08,-.08)],C.tun);c.strokeStyle=C.trim;c.lineWidth=Math.max(1,.012*k);c.stroke(ep);
  // ближняя нога: бедро вдоль бока, колено согнуто, поножа, сандалия
  caps([Q.Hp,Q.Kn],[.09,.062],C.skin);caps([Q.Kn,Q.An],[.058,.04],C.skin);
  const gp=caps([lp2(Q.Kn,Q.An,.12),lp2(Q.Kn,Q.An,.9)],[.06,.043],C.greave);c.save();c.clip(gp);const g0=M(Q.Kn),g1=M(Q.An);c.strokeStyle='rgba(255,236,190,.55)';c.lineWidth=.012*k;c.beginPath();c.moveTo(g0[0]+sgn*.02*k,g0[1]+.04*k);c.lineTo(g1[0]+sgn*.015*k,g1[1]-.04*k);c.stroke();c.restore();
  caps([Q.An,Q.Toe],[.04,.03],C.sandal);
  // юбка-птеруги: короткие полосы поверх бедра, не мешок
  for(let i=0;i<4;i++){const f=i/3,s=lp2(add(Q.Hp,-.09,.08),add(Q.Hp,.11,.12),f),e=lp2(s,Q.Kn,.33),g=new Path2D();capsP(g,M(s),.04*k,M(e),.034*k);c.fillStyle=i%2?C.tun:mixh(C.tun,C.trim,.35);fillP(c,g);}
  // ближняя рука: рукав, предплечье, кулак
  caps([Q.shJ,Q.El,Q.Hd],[.055,.042,.036],C.skin);caps([Q.shJ,lp2(Q.shJ,Q.El,.45)],[.065,.056],C.sleeve);
  const hd=M(Q.Hd);c.fillStyle=C.skin;c.beginPath();c.arc(hd[0],hd[1],.04*k,0,TAU);c.fill();
  if(o.spear){const sp=o.spear,d=sp.dir||[.9,-.25],l=sp.l||2.4,a0=[Q.Hd[0]-d[0]*l*.3,Q.Hd[1]-d[1]*l*.3],a1=[Q.Hd[0]+d[0]*l*.7,Q.Hd[1]+d[1]*l*.7];c.strokeStyle='#5a3a22';c.lineWidth=Math.max(1.5,.025*k);c.beginPath();c.moveTo(...M(a0));c.lineTo(...M(a1));c.stroke();
    const tp=M(a1),nd=[d[0]*sgn,d[1]],nl=Math.hypot(...nd);const ux=nd[0]/nl,uy=nd[1]/nl;c.fillStyle='#d8dce2';c.beginPath();c.moveTo(tp[0]+ux*.16*k,tp[1]+uy*.16*k);c.lineTo(tp[0]-uy*.035*k,tp[1]+ux*.035*k);c.lineTo(tp[0]+uy*.035*k,tp[1]-ux*.035*k);c.closePath();c.fill();}
  // шея и голова в профиль
  caps([Q.Nb,add(Q.Hc,-.01,-.06)],[.05,.048],C.skin);
  head8(c,M,Q.Hc,U,F,k,sgn,C,t,o);
  // кромка света по всаднику
  c.restore();return Q;}
// голова в профиль: челюсть, скулы, прямой нос, губы, крупный открытый глаз, брови, ухо, кудри, перья
function head8(c,M,Hc,U,F,k,sgn,C,t,o={}){const r=1,P=(f,u)=>M([Hc[0]+F[0]*f+U[0]*u,Hc[1]+F[1]*f+U[1]*u]);
  const face=[[-.1,.02],[-.095,.075],[-.04,.112],[.03,.115],[.08,.088],[.1,.05],[.104,.025],[.11,.0],[.148,-.038],[.142,-.05],[.12,-.052],[.124,-.066],[.116,-.076],[.121,-.088],[.113,-.1],[.108,-.118],[.085,-.132],[.04,-.13],[-.01,-.11],[-.045,-.07],[-.07,-.04],[-.09,-.01]].map(q=>P(q[0]*r,q[1]*r));
  const fp=crPath(face,true);c.fillStyle=C.skin;c.fill(fp);c.save();c.clip(fp);
  // аэрограф: светлее спереди, тень под скулой и сзади
  const fr=P(.1,.02),bk=P(-.08,-.04);c.fillStyle=LG(c,fr[0],fr[1],bk[0],bk[1],[[0,'rgba(255,230,200,.18)'],[.55,'rgba(0,0,0,0)'],[1,rgba(C.skinD,.6)]]);c.fillRect(-4*W,-4*H,9*W,9*H);
  const ch=P(.03,-.06);c.fillStyle=RG(c,ch[0],ch[1],0,.06*k,[[0,rgba(C.skinD,.45)],[1,rgba(C.skinD,0)]]);c.fillRect(-4*W,-4*H,9*W,9*H);
  const ns=P(.13,-.05);c.fillStyle=RG(c,ns[0],ns[1],0,.025*k,[[0,rgba(C.skinD,.6)],[1,rgba(C.skinD,0)]]);c.fillRect(-4*W,-4*H,9*W,9*H);c.restore();
  if(C.beard){const bd=crPath([P(-.06,-.02),P(.0,-.06),P(.1,-.07),P(.12,-.1),P(.09,-.16),P(.02,-.15),P(-.05,-.08)].map(q=>q),true);c.fillStyle=C.hair;c.fill(bd);}
  // глаз — крупный, открытый, читается
  const E=P(.07,.022),es=.022*k;c.save();c.translate(E[0],E[1]);c.fillStyle='#f6efe6';c.beginPath();c.ellipse(sgn*es*.15,0,es*1.0,es*.62,0,0,TAU);c.fill();
  c.fillStyle='#4a2c18';c.beginPath();c.arc(sgn*es*.45,es*.05,es*.5,0,TAU);c.fill();c.fillStyle='#120a06';c.beginPath();c.arc(sgn*es*.5,es*.05,es*.26,0,TAU);c.fill();
  c.fillStyle='#fff';c.beginPath();c.arc(sgn*es*.62,-es*.12,Math.max(.8,es*.16),0,TAU);c.fill();
  c.strokeStyle='#2a160c';c.lineWidth=Math.max(1,es*.22);c.beginPath();c.ellipse(sgn*es*.15,es*.05,es*1.05,es*.72,0,Math.PI*1.1,Math.PI*1.95);c.stroke();c.restore();
  const b0=P(.035,.05),b1=P(.1,.047);c.strokeStyle=C.hairD;c.lineWidth=Math.max(1.2,.014*k);c.lineCap='round';c.beginPath();c.moveTo(...b0);c.lineTo(...b1);c.stroke();
  const m0=P(.09,-.075),m1=P(.117,-.077);c.strokeStyle=rgba('#7a3a2a',.85);c.lineWidth=Math.max(1,.008*k);c.beginPath();c.moveTo(...m0);c.lineTo(...m1);c.stroke();
  // ухо
  const ea=P(-.025,-.005);c.fillStyle=C.skinD;c.beginPath();c.ellipse(ea[0],ea[1],.022*k,.034*k,0,0,TAU);c.fill();c.fillStyle=C.skin;c.beginPath();c.ellipse(ea[0]+sgn*.004*k,ea[1],.014*k,.024*k,0,0,TAU);c.fill();
  // волосы: шапка кудрей сзади и сверху, край — завитками
  if(C.helm){const hp=crPath([P(-.11,.0),P(-.1,.09),P(-.02,.14),P(.07,.13),P(.115,.075),P(.1,.06),P(.02,.08),P(-.06,.05),P(-.08,-.03)],true);c.fillStyle=C.helm;c.fill(hp);c.strokeStyle='rgba(255,240,200,.5)';c.lineWidth=.01*k;c.stroke(hp);}
  else{const hairP=[P(.085,.085),P(.06,.11),P(.0,.128),P(-.07,.11),P(-.115,.05),P(-.12,-.02),P(-.095,-.06),P(-.07,-.03),P(-.06,.02),P(-.03,.045),P(.03,.07),P(.07,.07)];
    const hp=crPath(hairP,true);c.fillStyle=C.hair;c.fill(hp);
    for(const [f,u] of [[.07,.1],[.03,.122],[-.02,.125],[-.07,.105],[-.105,.06],[-.115,.01],[-.1,-.04],[-.06,.05]]){const q=P(f,u);c.fillStyle=C.hair;c.beginPath();c.arc(q[0],q[1],.03*k,0,TAU);c.fill();c.strokeStyle=rgba(C.hairD,.7);c.lineWidth=Math.max(1,.007*k);c.beginPath();c.arc(q[0],q[1],.016*k,0,Math.PI*1.3);c.stroke();}
    const sb=crPath([P(-.03,.05),P(.0,.06),P(-.005,-.02),P(-.03,-.03)],true);c.fillStyle=C.hair;c.fill(sb);}
  if(C.plume&&!o.noPlume){for(const [d,ph] of [[0,0],[1,1.3]]){const base=P(-.04+d*.02,.12),ang=-1.05-d*.25+.06*Math.sin(t*4+ph),L2=.22*k,tip=[base[0]-sgn*Math.cos(ang)*L2*-1*-1,base[1]+Math.sin(ang)*L2];
      const tx=base[0]-sgn*L2*.55,ty=base[1]-L2*.85;c.fillStyle=d?rgba(C.plume,.85):C.plume;c.beginPath();c.moveTo(base[0],base[1]);c.quadraticCurveTo(base[0]+sgn*L2*.12,base[1]-L2*.6,tx,ty-L2*.05*d);c.quadraticCurveTo(base[0]-sgn*L2*.28,base[1]-L2*.35,base[0]-sgn*.02*k,base[1]+.005*k);c.fill();}}}
