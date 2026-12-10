// Гибрид (09.12; Андрей: «хочу максимально скелет — суставы, руки, ноги; делай что считаешь нужным»):
// скелет anidoodle + кисти duh8 + лицо и волосы из g3.js. Шаг 1 — лист «сколько аниме» и повороты головы.
// Голова — не картинка анфас, а объём: стопка сечений (ширина, глубина спереди и сзади, нос, губы, подбородок),
// поворачивается на любой угол, контур считается сам; черты (глаза, брови, рот, уши) сидят на поверхности.
// Аниме-уровень A: 1 — как g3, .7, .4 — глаза меньше, без бликов и стрелки, лицо длиннее, нос заметнее.
//   лист:  node render.mjs hyb sheet <папка> shots 0
const STY=Q.get('style');
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const LN='#2a1c1b';
const cl=(v,a,b)=>v<a?a:v>b?b:v,ss=(a,b,x)=>{const k=cl((x-a)/(b-a),0,1);return k*k*(3-2*k);};
function rnd(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}

const HY={kind:'yu',skin:'#f3cfb6',skinSh:'#e3b49b',nose:'#b9735f',hair:'#221818',hairHi:'#4a3632',lip:'#c46470',iris:'#5b3420',
  coat:'#6b7046',coatSh:'#575b37',fur:'#e6d6b4',furSh:'#c7b08a',top:'#1e1d24',eye:1.2,lash:1};
const HM={kind:'mx',skin:'#efcab0',skinSh:'#dcae95',nose:'#ad6c58',hair:'#2a2220',hairHi:'#54443e',lip:'#b9726f',iris:'#4f6f8c',
  suit:'#3f4656',suitSh:'#333a48',shirt:'#f3f1ec',tie:'#7a1f2b',eye:.95,lash:0};

// ---------- объём головы: v 0 — макушка, 1 — подбородок; [v, ширина, глубина спереди, глубина сзади] ----------
const HT=-97.7,HL=18.6;
const HG=[[0,.5,.5,.5],[.05,3.0,3.3,3.9],[.14,5.0,5.2,6.2],[.28,6.35,6.1,7.3],[.45,6.75,6.4,7.3],[.58,6.72,6.5,6.7],
  [.7,6.35,6.5,5.4],[.8,5.45,6.35,3.9],[.87,4.45,6.15,2.9],[.93,3.15,5.9,2.1],[.97,1.9,5.5,1.6],[1,.7,5.0,1.1]];
function hg(v){if(v<=0)return HG[0].slice(1);if(v>=1)return HG[HG.length-1].slice(1);
  for(let i=1;i<HG.length;i++)if(v<=HG[i][0]){const a=HG[i-1],b=HG[i],k=(v-a[0])/(b[0]-a[0]),e=k*k*(3-2*k)*.35+k*.65;return [lerp(a[1],b[1],e),lerp(a[2],b[2],e),lerp(a[3],b[3],e)];}}
const gs=(x,m,s)=>Math.exp(-((x-m)*(x-m))/(2*s*s));
// нос, бровь, губы, подбородок — выпуклости спереди по центру
function bump(v,a,H){const ga=gs(a,0,.2),gn=gs(a,0,.13),nk=H.nose||(1+.35*(1-H.A));
  let n=0;if(v>.46&&v<.76){n=v<.69?lerp(.15,1.3,(v-.46)/.23):lerp(1.3,0,(v-.69)/.07);n=Math.max(0,n)*nk;}
  return gn*n+ga*(.22*gs(v,.39,.04)+.32*gs(v,.805,.022)+.24*gs(v,.855,.02)-.12*gs(v,.89,.015)+.3*gs(v,.945,.03));}
function hd(H,v,a){let [w,df,db]=hg(v);
  if(H.P.kind==='mx'){w*=1.05;w+=.55*ss(.62,.95,v)*(1-ss(.95,1.02,v));}
  const c=Math.cos(a),x=w*Math.sin(a),z=c>=0?df*Math.pow(c,.72)+bump(v,a,H):db*c;return [x,z];}
// низ лица длиннее на меньшем аниме
function yv(H,v){const k=1+.13*(1-H.A);return HT+(v<.45?v:.45+(v-.45)*k)*HL;}
function rot(H,x,y,z){const C=Math.cos(H.yaw),S=Math.sin(H.yaw);let X=x*C-z*S,Z=x*S+z*C;
  if(H.pitch){const yc=-80,cp=Math.cos(H.pitch),sp=Math.sin(H.pitch),Y=yc+(y-yc)*cp-Z*sp;Z=(y-yc)*sp+Z*cp;y=Y;}return [X,y,Z];}
function sp(H,v,a,off){const [x,z]=hd(H,v,a);const r=Math.hypot(x,z)||1,o=off||0;return rot(H,x+x/r*o,yv(H,v),z+z/r*o);}
const ax=(H,v,x0)=>{const w=hg(v)[0]*(H.P.kind==='mx'?1.05:1);return Math.asin(cl(x0/w,-.999,.999));};
const nv=(H,a)=>Math.cos(a-H.yaw);// смотрит ли место поверхности на нас
function sil(H,fn,vs,as){// контур по сечениям: слева сверху вниз, справа снизу вверх
  const L=[],R=[];for(const v of vs){let mn=[1e9],mx=[-1e9];for(const a of as){const p=fn(v,a);if(!p)continue;if(p[0]<mn[0])mn=p;if(p[0]>mx[0])mx=p;}if(mn[0]<1e8){L.push([mn[0],mn[1]]);R.push([mx[0],mx[1]]);}}
  return L.concat(R.reverse());}
function cr(pts,close){const p=new Path2D(),n=pts.length;if(n<2)return p;const P=i=>close===false?pts[cl(i,0,n-1)]:pts[(i+n)%n];
  p.moveTo(pts[0][0],pts[0][1]);const m=close===false?n-1:n;
  for(let i=0;i<m;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);p.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  if(close!==false)p.closePath();return p;}
function path(c,pts){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);c.closePath();}
const range=(a,b,n)=>{const r=[];for(let i=0;i<=n;i++)r.push(a+(b-a)*i/n);return r;};
const AS=range(-Math.PI,Math.PI,96);

// линия роста волос: v(a) — ниже неё кожа
function vh(H,a){const d=Math.abs(a)/DEG;
  if(H.P.kind==='mx')return d<30?lerp(.13,.15,d/30):d<62?lerp(.15,.22,(d-30)/32):d<82?lerp(.22,.37,(d-62)/20):d<97?lerp(.37,.56,(d-82)/15):d<112?lerp(.56,.62,(d-97)/15):d<150?lerp(.62,.7,(d-112)/38):lerp(.7,.74,(d-150)/30);
  const lf=.16+.03*(1-H.A);// у Юли лоб чуть ниже на меньшем аниме
  return d<28?lerp(lf,lf+.04,d/28):d<52?lerp(lf+.04,lf+.15,(d-28)/24):d<70?lerp(lf+.15,.5,(d-52)/18):d<86?lerp(.5,.66,(d-70)/16):1.3;}
// толщина шапки волос
function hoff(H,v,a){const top=H.P.kind==='mx'?1.05:1.15,e=vh(H,a);return lerp(top,.35,cl(v/.62,0,1))*ss(e+.03,e-.06,v);}

// ---------- голова целиком ----------
function headDraw(c,H,lw){
  const P=H.P,mx=P.kind==='mx',VS=range(0,1,44);
  const head=cr(sil(H,(v,a)=>sp(H,v,a),VS,AS));
  const hair=cr(sil(H,(v,a)=>sp(H,v,a,hoff(H,v,a)),range(0,.76,34),AS));
  // зона кожи: ниже линии волос (по видимой стороне)
  const a0=H.yaw-Math.PI/2*1.02,a1=H.yaw+Math.PI/2*1.02,hl=[];for(const a of range(a0,a1,60)){const v=Math.min(vh(H,a),1.05);hl.push(sp(H,v,a,.05));}
  const below=new Path2D(),h0=hl[0],h1=hl[hl.length-1],dx=h0[0]<h1[0]?-1:1;
  below.moveTo(h0[0]+dx*40,h0[1]+40);below.lineTo(h0[0]+dx*40,h0[1]);for(const p of hl)below.lineTo(p[0],p[1]);below.lineTo(h1[0]-dx*40,h1[1]);below.lineTo(h1[0]-dx*40,h1[1]+40);below.closePath();
  // уши (Макс): дальнее — до лица
  const ears=mx?[-1,1].map(s=>({s,a:s*95*DEG})):[];
  const earDraw=E=>{const p=sp(H,.53,E.a,-.2),n=Math.cos(E.a-H.yaw),rx=.75+1.25*cl(n,0,1),y2=yv(H,.62);
    c.save();c.translate(p[0],(p[1]+y2)/2-.6);c.beginPath();c.ellipse(0,0,rx,1.95,0,0,TAU);c.fillStyle=P.skin;c.fill();c.lineWidth=lw;c.strokeStyle=LN;c.stroke();
    if(n>.3){c.beginPath();c.ellipse(-E.s*rx*.12,.1,rx*.45,1.1,0,0,TAU);c.lineWidth=lw*.6;c.strokeStyle=P.nose;c.stroke();}c.restore();};
  // 1. волосы сзади (шапка + у Юли — длинные до плеч)
  c.fillStyle=P.hair;c.fill(hair);c.lineWidth=lw;c.strokeStyle=LN;c.stroke(hair);
  for(const E of ears)if(Math.cos(E.a-H.yaw)>-.25&&Math.cos(E.a-H.yaw)<=.3)earDraw(E);
  if(!mx)strandYu(c,H,lw,false);
  // 2. кожа
  c.save();c.clip(below);c.fillStyle=P.skin;c.fill(head);
  // тень под чёлкой/линией волос
  c.save();c.clip(head);c.lineWidth=1.4;c.strokeStyle='rgba(150,90,80,.18)';const hp=new Path2D();hl.forEach((p,i)=>i?hp.lineTo(p[0],p[1]+.55):hp.moveTo(p[0],p[1]+.55));c.stroke(hp);
  c.restore();
  c.lineWidth=lw;c.strokeStyle=LN;c.stroke(head);c.restore();
  // 3. черты — только внутри головы
  c.save();c.clip(head);
  eyes(c,H,lw);brows(c,H,lw);nose(c,H,lw);mouth(c,H,lw);
  c.restore();
  for(const E of ears)if(Math.cos(E.a-H.yaw)>.3)earDraw(E);
  // 4. волосы спереди: край линии роста, пряди
  hairFront(c,H,hair,hl,lw);
  if(!mx)strandYu(c,H,lw,true);
}

function hairFront(c,H,hair,hl,lw){const P=H.P;
  // обводка линии роста по видимой части
  const p=new Path2D();let on=false;for(let i=0;i<hl.length;i++){const a=H.yaw-Math.PI/2*1.02+i/(hl.length-1)*Math.PI*1.02;if(vh(H,a)>1.02){on=false;continue;}const q=hl[i];if(on)p.lineTo(q[0],q[1]);else p.moveTo(q[0],q[1]);on=true;}
  c.lineWidth=lw*.9;c.strokeStyle=LN;c.stroke(p);
  // пряди — светлые линии по меридианам
  c.save();c.clip(hair);c.lineWidth=lw*.6;c.strokeStyle=P.hairHi;c.globalAlpha=.8;
  for(const d of [-50,-22,12,40,72,104]){const a=d*DEG;if(Math.cos(a-H.yaw)<.05)continue;const ve=Math.min(vh(H,a),.7)-.03,pts=[];
    for(const v of range(.03,ve,8))pts.push(sp(H,v,a+(v-.3)*.18*Math.sign(d||1),hoff(H,v,a)*.6));c.stroke(cr(pts,false));}
  c.restore();
  if(P.kind==='yu'&&Math.cos(H.yaw)>.2){// пробор
    const pts=range(0,vh(H,0)-.01,5).map(v=>sp(H,v,0,hoff(H,v,0)));c.lineWidth=lw*.8;c.strokeStyle='#0f0a0a';c.stroke(cr(pts,false));}
}
// длинные волосы Юли сзади: «труба» вокруг шеи до плеч, спереди открыта
function tubeR(y){const k=cl((y+88)/(88-61),0,1),e=Math.sqrt(k);return [lerp(7.1,10.3,e),lerp(7.0,5.4,e)];}
function backHairYu(c,H,lw){const P=H.P;
  const fn=(y,a)=>{if(Math.cos(a)>.55)return null;const [w,d]=tubeR(y),sw=H.sway||0;return rot(H,w*Math.sin(a)+sw*ss(-80,-61,y),y,d*Math.cos(a)-1.2);};
  const ys=range(-88,-61.5,16),pts=sil(H,fn,ys,AS);
  // нижний край — чуть неровный
  const sh=cr(pts);c.fillStyle=P.hair;c.fill(sh);c.lineWidth=lw;c.strokeStyle=LN;c.stroke(sh);
  c.save();c.clip(sh);c.lineWidth=lw*.7;c.strokeStyle=P.hairHi;for(const d of [-130,-100,-75,75,100,130]){const a=d*DEG;const q=range(-86,-63,6).map(y=>fn(y,a)).filter(Boolean);if(q.length>2)c.stroke(cr(q,false));}c.restore();
}
// пряди, обрамляющие лицо: дальняя — за лицом, ближняя — поверх
function strandYu(c,H,lw,front){const P=H.P,sw=H.sway||0;
  // пряди висят прямо вниз от виска: точки на голове в локальных координатах, дальше — по отвесу
  const loc=(v,a,o)=>{const [x,z]=hd(H,v,a),r=Math.hypot(x,z)||1;return [x+x/r*o,yv(H,v),z+z/r*o];};
  for(const s of [-1,1]){const am=s*74*DEG,vis=Math.cos(am-H.yaw);
    const onTop=Math.abs(H.yaw)<.15?true:vis>.2;if(onTop!==front)continue;if(vis<-.45)continue;
    const hang=(v,a,o,spread)=>{const p0=loc(v,s*a*DEG,o),out=[];for(const y of range(p0[1],-62.5,9)){const k=(y-p0[1])/(-62.5-p0[1]);out.push(rot(H,p0[0]+s*spread*k+sw*k,y,p0[2]-.6*k));}return out;};
    const top=[];for(const a of range(40,96,7))top.push(loc(Math.min(vh(H,s*a*DEG),.95)-.06,s*a*DEG,1.0));
    const inn=hang(.44,57,.9,1.9),out=hang(.34,100,1.05,3.8).reverse();
    const pts=top.slice(0,4).map(p=>rot(H,...p)).concat(inn,out);
    const sh=cr(pts);c.fillStyle=P.hair;c.fill(sh);c.lineWidth=lw;c.strokeStyle=LN;c.stroke(sh);
    c.save();c.clip(sh);c.lineWidth=lw*.7;c.strokeStyle=P.hairHi;c.stroke(cr(hang(.39,72,.95,2),false));c.stroke(cr(hang(.37,86,1,2.3),false));c.restore();}
}

// ---------- глаза ----------
function eyes(c,H,lw){const P=H.P,A=H.A;
  for(const s of [-1,1]){const ex=s*2.85,ve=(-87.55-HT)/HL-.05*(1-A),a=ax(H,ve,ex),n=nv(H,a);if(n<.12)continue;
    const p=sp(H,ve,a,.05),pl=sp(H,ve,a-.12),pr=sp(H,ve,a+.12);
    const w0=hg(ve)[0]*(Math.sin(a+.12)-Math.sin(a-.12)),sx=cl((pr[0]-pl[0])/w0,.38,1.05);
    c.save();c.translate(p[0],p[1]);c.scale(sx,1);eyeShape(c,H,s,lw/sx*.5+lw*.5);c.restore();}
}
function eyeShape(c,H,s,lw){const P=H.P,A=H.A,S=H.S||{};
  const k=P.eye*(.74+.26*A),hf=.66+.34*A,op=1-cl(S.blink||0,0,1);
  const oc=[s*1.7*k,-.2],ic=[-s*1.45*k,.25],top=-1.75*k*hf*op,bot=1.15*k*hf*op;
  if(op<.15){c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,.8,oc[0],oc[1]);c.lineWidth=lw*1.5;c.strokeStyle=LN;c.stroke();return;}
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,top,oc[0],oc[1]);c.quadraticCurveTo(0,bot,ic[0],ic[1]);c.closePath();c.fillStyle='#fbf7f1';c.fill();
  c.save();c.clip();
  const ir=1.05*k*(.8+.2*A),ix=(S.look||0)*.5,iy=.05;
  c.beginPath();c.arc(ix,iy,ir,0,TAU);c.fillStyle=P.iris;c.fill();c.lineWidth=lw*.6;c.strokeStyle='#2c170f';c.stroke();
  c.beginPath();c.arc(ix,iy+.15,ir*.6,0,TAU);c.fillStyle='rgba(0,0,0,.18)';c.fill();
  c.beginPath();c.arc(ix,iy,ir*.45,0,TAU);c.fillStyle='#120a08';c.fill();
  // блики: 100 % — два, 70 % — один маленький, 40 % — нет
  if(A>.55){c.beginPath();c.arc(ix-.33*ir,iy-.35*ir,.26*ir*(A>.85?1:.65),0,TAU);c.fillStyle=`rgba(255,255,255,${A>.85?1:.75})`;c.fill();}
  if(A>.85){c.beginPath();c.arc(ix+.29*ir,iy+.38*ir,.11*ir,0,TAU);c.fillStyle='#fff';c.fill();}
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,top,oc[0],oc[1]);c.lineTo(oc[0],top-1);c.lineTo(ic[0],top-1);c.closePath();c.fillStyle='rgba(120,70,60,.2)';c.translate(0,.35);c.fill();
  c.restore();
  // верхнее веко: у Юли толще; стрелка — только на 100 %, ресницы чуть — на 70 %
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,top,oc[0],oc[1]);c.lineWidth=lw*(P.lash?lerp(1.4,2.1,A):lerp(1.2,1.5,A));c.strokeStyle=LN;c.stroke();
  if(P.lash&&A>.55){const g=A>.85?1:.55;c.beginPath();c.moveTo(oc[0]-s*.5,oc[1]-.35);c.quadraticCurveTo(oc[0]+s*.5*g,oc[1]-.3*g,oc[0]+s*.95*g,oc[1]-.95*g);c.quadraticCurveTo(oc[0]+s*.35*g,oc[1]+.1,oc[0]-s*.2,oc[1]+.15);c.closePath();c.fillStyle=LN;c.fill();}
  // складка века на меньшем аниме — взрослее
  if(A<.85){c.beginPath();c.moveTo(ic[0]*.7,top-.55);c.quadraticCurveTo(0,top-1.05,oc[0]*.85,top-.25);c.lineWidth=lw*.5;c.strokeStyle='rgba(120,70,60,.55)';c.stroke();}
  c.beginPath();c.moveTo(0,bot-.05);c.quadraticCurveTo(s*1.2*k,bot-.15,oc[0]-s*.1,oc[1]+.1);c.lineWidth=lw*.55;c.strokeStyle='#7a4a3f';c.stroke();
}
function brows(c,H,lw){const P=H.P,A=H.A,S=H.S||{},vb=(-90.6-HT)/HL-.05*(1-A)-.01,bi=(S.brow||0)*.035;
  for(const s of [-1,1]){const pts=[[1.5,0],[2.9,-.05],[4.8,.01]].map(([x,dv])=>{const a=ax(H,vb,s*x);return {a,p:sp(H,vb+dv+(x<2?bi:0),a,.1)};});
    if(nv(H,pts[1].a)<.05)continue;const th=(P.kind==='mx'?.55:.42)*(.75+.25*A)*1.0;
    const [i,m,o]=pts.map(q=>q.p);c.beginPath();c.moveTo(i[0],i[1]+th*.4);c.quadraticCurveTo(m[0],m[1]-th,o[0],o[1]-.1);c.quadraticCurveTo(m[0],m[1]+th*.1,i[0],i[1]+th*1.1);c.closePath();c.fillStyle=P.hair;c.fill();}
}
function nose(c,H,lw){const P=H.P,A=H.A,nk=1+.4*(1-A);
  const tip=sp(H,.71,0,0),wing=sp(H,.715,ax(H,.715,1.0*nk)),wingL=sp(H,.715,ax(H,.715,-1.0*nk)),base=sp(H,.745,0,0);
  const side=Math.abs(H.yaw)>.25;
  c.lineWidth=lw*.9;c.strokeStyle=P.nose;c.beginPath();
  if(!side){c.moveTo(tip[0]+.15,tip[1]-1.0*nk);c.quadraticCurveTo(tip[0]+.7*nk,tip[1]+.2,tip[0]+.35,tip[1]+.6);c.quadraticCurveTo(tip[0],tip[1]+.75,tip[0]-.4*nk,tip[1]+.55);}
  else{const w=H.yaw>0?wing:wingL;c.moveTo(base[0],base[1]);c.quadraticCurveTo((base[0]+w[0])/2,base[1]+.2,w[0],w[1]);}
  c.stroke();
  // тень спинки носа на меньшем аниме
  if(A<.85&&!side){const t=sp(H,.55,ax(H,.55,.55)),b=sp(H,.69,ax(H,.69,.6));c.beginPath();c.moveTo(t[0],t[1]);c.quadraticCurveTo(b[0]+.25,(t[1]+b[1])/2,b[0],b[1]);c.lineWidth=lw*1.6*(1-A);c.strokeStyle='rgba(185,115,95,.35)';c.stroke();}
}
function mouth(c,H,lw){const P=H.P,A=H.A,S=H.S||{},o=S.mouth||0,mw=1.3*(.9+.1*A)*(P.kind==='mx'?1.08:1);
  const vm=.81,cL=sp(H,vm,ax(H,vm,-mw)),cR=sp(H,vm,ax(H,vm,mw)),tc=sp(H,vm-.012,0,.1),bc=sp(H,vm+.03+.06*o,0,0);
  const L=nv(H,ax(H,vm,-mw))>.1?cL:tc,R=nv(H,ax(H,vm,mw))>.1?cR:tc;
  if(o<.15){c.beginPath();c.moveTo(L[0],L[1]);c.quadraticCurveTo(tc[0],tc[1]-.25,R[0],R[1]);c.quadraticCurveTo(bc[0],bc[1]+.45,L[0],L[1]);c.closePath();
    c.fillStyle=P.lip;c.globalAlpha=lerp(.55,1,A);c.fill();c.globalAlpha=1;
    c.beginPath();c.moveTo(L[0],L[1]);c.quadraticCurveTo(tc[0],tc[1]+.35,R[0],R[1]);c.lineWidth=lw*.8;c.strokeStyle='#6e2a2e';c.stroke();return;}
  c.beginPath();c.moveTo(L[0],L[1]);c.quadraticCurveTo(tc[0],tc[1]-.3,R[0],R[1]);c.quadraticCurveTo(bc[0],bc[1]+.6,L[0],L[1]);c.closePath();c.fillStyle='#5a1b22';c.fill();c.lineWidth=lw*.9;c.strokeStyle=LN;c.stroke();
}

// ---------- бюст: шея, плечи, одежда — сечения как у головы ----------
function bustDraw(c,H,lw){const P=H.P,mx=P.kind==='mx',B={P,yaw:H.yaw*.85,A:H.A};
  const TR=[[-75.2,9.0,4.2],[-73.4,11.0,5.0],[-70,11.6,5.4],[-64,11.5,5.6],[-58,11.4,5.6],[-50,11.2,5.6]];
  const tr=y=>{for(let i=1;i<TR.length;i++)if(y<=TR[i][0]){const a=TR[i-1],b=TR[i],k=(y-a[0])/(b[0]-a[0]);return [lerp(a[1],b[1],k),lerp(a[2],b[2],k)];}return TR[TR.length-1].slice(1);};
  const fn=(y,a)=>{const [w,d]=tr(y),cc=Math.cos(a);return rot(B,w*Math.sin(a),y,cc>=0?d*Math.pow(cc,.8):d*cc);};
  const body=cr(sil(B,fn,range(-75.2,-50,14),AS));
  // шея
  const nX=rot(B,0,-80,-.8)[0];
  if(!mx){furRing(c,B,lw,false);}
  rr(c,nX-2.15,-82.5,4.3,9,1);c.fillStyle=P.skin;c.fill();c.lineWidth=lw;c.strokeStyle=LN;c.stroke();
  c.save();rr(c,nX-2.15,-82.5,4.3,9,1);c.clip();c.beginPath();c.ellipse(nX,-81,3.2,2.2,0,0,TAU);c.fillStyle=P.skinSh;c.fill();c.restore();
  c.fillStyle=mx?P.suit:P.coat;c.fill(body);c.lineWidth=lw;c.strokeStyle=LN;c.stroke(body);
  const fp=(x,y,o)=>{const [w,d]=tr(y),a=Math.asin(cl(x/w,-.99,.99));return fn(y,a).map((v,i)=>i===0?v:v);};
  c.save();c.clip(body);
  if(mx){
    const V=[fp(-2.4,-75.5),fp(2.4,-75.5),fp(2.0,-60),fp(0,-58.5),fp(-2.0,-60)];path(c,V);c.fillStyle=P.shirt;c.fill();c.lineWidth=lw*.8;c.strokeStyle=LN;c.stroke();
    path(c,[fp(-.75,-74),fp(.75,-74),fp(1.05,-61),fp(0,-59.6),fp(-1.05,-61)]);c.fillStyle=P.tie;c.fill();c.stroke();
    path(c,[fp(-.9,-75.6),fp(.9,-75.6),fp(.7,-73.8),fp(-.7,-73.8)]);c.fill();c.stroke();
    for(const s of [-1,1]){path(c,[fp(s*2.4,-75.4),fp(s*4.6,-75),fp(s*4.2,-70.5),fp(s*5.4,-69.4),fp(s*2.1,-60),fp(s*2.2,-66)]);c.fillStyle=P.suitSh;c.fill();c.lineWidth=lw*.8;c.stroke();}
  }else{
    path(c,[fp(-2.6,-75.4),fp(2.6,-75.4),fp(3.4,-55),fp(-3.4,-55)]);c.fillStyle=P.top;c.fill();c.lineWidth=lw*.8;c.strokeStyle=LN;c.stroke();
    for(const s of [-1,1]){const a=fp(s*2.85,-73.5),b=fp(s*3.7,-52);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineWidth=lw*.6;c.strokeStyle='#a6a07a';c.stroke();}
    // тень по краю (свет слева)
    const g=fp(9.5,-62);c.beginPath();c.ellipse(g[0]+2.5,-60,3,16,0,0,TAU);c.fillStyle=P.coatSh;c.fill();
  }
  c.restore();
  if(!mx)furRing(c,B,lw,true);
}
// меховой ворот капюшона: кольцо вокруг шеи, задняя половина — за шеей
function furRing(c,B,lw,front){const P=B.P,pts=[];
  for(const a of range(-Math.PI,Math.PI,72)){const r=1+.035*Math.sin(a*11),x=10.1*r*Math.sin(a),z=5.4*r*Math.cos(a)-.6,p=rot(B,x,-75.4-.9*Math.cos(a),z);pts.push(p);}
  const seg=[];let cur=[];for(const p of pts){if((p[2]>0)===front)cur.push(p);else if(cur.length){seg.push(cur);cur=[];}}if(cur.length)seg.push(cur);
  for(const s of seg){if(s.length<2)continue;const pp=cr(s,false);c.lineCap='round';c.lineJoin='round';
    c.lineWidth=4.2+lw*2;c.strokeStyle=LN;c.stroke(pp);c.lineWidth=4.2;c.strokeStyle=P.fur;c.stroke(pp);
    c.lineWidth=lw*.7;c.strokeStyle=P.furSh;for(let i=1;i<s.length-1;i+=2){const q=s[i];c.beginPath();c.moveTo(q[0]-.5,q[1]+.6);c.lineTo(q[0]+.3,q[1]-.8);c.stroke();}}
}

// ---------- лист ----------
function bust(c,x,y,s,P,o){// (x,y) — подбородок на экране
  const H={P,A:o.A,yaw:o.yaw||0,pitch:0,S:o.S||{},sway:0};
  c.save();c.translate(x,y);c.scale(s,s);c.translate(0,79.1);c.lineJoin='round';c.lineCap='round';
  const lw=Math.max(.2,2.6/s);
  if(P.kind==='yu')backHairYu(c,H,lw);bustDraw(c,H,lw);headDraw(c,H,lw);
  c.restore();
}
function cell(c,x,y,w,h,lab,draw,hi){
  c.save();rr(c,x,y,w,h,22);c.fillStyle=hi?'#e9dcc0':'#e7dcc6';c.fill();c.clip();draw();c.restore();
  rr(c,x,y,w,h,22);c.lineWidth=hi?5:3;c.strokeStyle=hi?'#b8572f':'#2a1c1b';c.stroke();
  rr(c,x+14,y+h-50,Math.max(120,lab.length*17+30),38,19);c.fillStyle='#2a1c1b';c.fill();txt(c,lab,x+14+Math.max(120,lab.length*17+30)/2,y+h-31,{font:'800 22px Rub',fill:'#f3ead8'});
}
function sheet(c,AT){
  c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  for(let i=0;i<500;i++){c.fillStyle=`rgba(120,90,60,${.04*rnd(i)})`;c.fillRect(rnd(i+3)*1080,rnd(i+7)*1920,2,2);}
  txt(c,'Юля и Макс из g3 · сколько аниме',540,58,{font:'900 40px Rub',fill:'#2a1c1b'});
  txt(c,'без румянца и языка · голова объёмная — крутится на любой угол',540,104,{font:'700 24px Rub',fill:'#6b5446'});
  const CW=330,CH=400,X=[30,375,720],S=8.6;
  const lv=[[1,'100 % · как g3'],[.7,'70 %'],[.4,'40 %']];
  txt(c,'ЮЛЯ',60,150,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  lv.forEach(([A,n],i)=>cell(c,X[i],170,CW,CH,n,()=>bust(c,X[i]+CW/2,170+218,S,HY,{A,S:{look:0}}),A===AT));
  txt(c,'МАКС',60,612,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  lv.forEach(([A,n],i)=>cell(c,X[i],632,CW,CH,n,()=>bust(c,X[i]+CW/2,632+218,S,HM,{A,S:{look:0}}),A===AT));
  txt(c,`ПОВОРОТ · ${Math.round(AT*100)} %`,60,1074,{font:'900 30px Rub',fill:'#2a1c1b',align:'left'});
  const turns=[[0,'анфас'],[-38*DEG,'3/4'],[-84*DEG,'профиль']];
  turns.forEach(([yaw,n],i)=>cell(c,X[i],1094,CW,CH,'Юля · '+n,()=>bust(c,X[i]+CW/2+(i?18:0),1094+218,S,HY,{A:AT,yaw})));
  turns.forEach(([yaw,n],i)=>cell(c,X[i],1504,CW,CH,'Макс · '+n,()=>bust(c,X[i]+CW/2+(i?18:0),1504+218,S,HM,{A:AT,yaw})));
}
CLIP.draw=(c,t)=>{
  const A=Q.get('a')?+Q.get('a'):.7;
  if(STY==='sheet')return sheet(c,A);
  c.fillStyle='#e7dcc6';c.fillRect(0,0,1080,1920);
  const yaw=(+Q.get('yaw')||0)*DEG;bust(c,300,1000,24,HY,{A,yaw});bust(c,800,1000,24,HM,{A,yaw});
};
