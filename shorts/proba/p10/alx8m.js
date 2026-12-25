/* «Александр» v8 — пешие люди заново (man6 → man8): цельная форма вместо «трапеций» и «коробок».
   Скелет и позы — прежние (rig5, prj5), поэтому все сцены с людьми получают новую рисовку сразу.
   Конечности — сужающиеся капсулы в проекции (видно в любом ракурсе), туловище — объединение капсул позвоночника и плечевого пояса,
   хитон/панцирь по фигуре, юбка — короткие полосы, лицо — в профиль (head8) или анфас (headF8), кромка света по контуру. */
const M8C={};
function m8Col(C){if(M8C[C.skin+C.hair+(C.tun||'')+(C.cuir||C.lino||C.robe||'')])return M8C[C.skin+C.hair+(C.tun||'')+(C.cuir||C.lino||C.robe||'')];
  const body=C.body==='cuir'?C.cuir:C.body==='lino'?C.lino:C.body==='robe'?C.robe:C.body==='bare'?C.skin:(C.tun||'#e8dfcc');
  const q={skin:C.skin||'#d8a274',skinD:mixh(C.skin||'#d8a274','#5a2a18',.32),hair:C.hair||'#3a2416',hairD:mixh(C.hair||'#3a2416','#000000',.35),tun:C.tun||'#e8dfcc',body,trim:C.pterB||C.trim||'#c99a3c',
    pter:C.pter||C.kilt||C.tun||'#e8dfcc',grv:C.grv||null,san:C.san||'#5a3018',trous:C.trous||null,sleeve:C.sleeves||C.tun||'#b3232a',beard:C.beard||null,
    helm:C.helm?(C.helmC||'#c9963e'):null,helmT:C.helm||null,crest:C.crest||null,plume:C.wings||null,laurel:C.laurel||0,eye:C.eye||'#4a2c18',cape:C.cape||null,capeD:C.cape?mixh(C.cape,'#000000',.35):null};
  return M8C[C.skin+C.hair+(C.tun||'')+(C.cuir||C.lino||C.robe||'')]=q;}
let M8V=null;
function m8cv(){if(!M8V){M8V=document.createElement('canvas');M8V.width=W;M8V.height=H;}return M8V;}
function man8(c,x,y,k,yaw,P,C,o={}){const kid=o.kid||1,J=rig5(P,{kid,hs:o.hs}),pr=prj5(x,y,k,yaw),Q=m8Col(C),t=o.t||0;
  const S=p=>{const q=pr(p);return [q[0],q[1]];},Z=p=>pr(p)[2];
  // в отдельный холст — чтобы кромка света шла по всему контуру; мелочь — прямо
  const big=k>70,cv=big?m8cv():null,g=big?cv.getContext('2d'):c;
  if(big){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.clearRect(0,0,W,H);g.setTransform(c.getTransform());}
  g.save();g.lineCap='round';g.lineJoin='round';
  const caps=(pts,rs,col)=>{const p=new Path2D();chainP(p,pts.map(S),rs.map(r=>r*k*kid));g.fillStyle=col;fillP(g,p);return p._parts;};
  const fw=[Math.cos(yaw),-Math.sin(yaw)],prof=Math.abs(fw[0])>.55,sgn=fw[0]>=0?1:-1;
  const near=s=>Z(J['sh'+s])>=Z(J['sh'+(s==='L'?'R':'L')])-1e-6;const nS=near('R')?'R':'L',fS=nS==='R'?'L':'R';
  const legCol=Q.trous||Q.skin,armCol=C.body==='robe'?Q.sleeve:Q.skin;
  const leg=(s,dark)=>{const d=dark?.25:0,lc=mixh(legCol,'#000000',d);caps([J['hip'+s],v3lerp(J['hip'+s],J['knee'+s],.45),J['knee'+s]],[.088,.078,.058],lc);caps([J['knee'+s],v3lerp(J['knee'+s],J['ank'+s],.3),J['ank'+s]],[.056,.062,.036],lc);
    if(Q.grv&&!Q.trous)caps([v3lerp(J['knee'+s],J['ank'+s],.1),v3lerp(J['knee'+s],J['ank'+s],.88)],[.056,.04],mixh(Q.grv,'#000000',d));
    caps([J['heel'+s],J['ank'+s],J['toe'+s]],[.034,.038,.026],mixh(Q.san,'#000000',d));};
  const arm=(s,dark)=>{const d=dark?.28:0;caps([J['sh'+s],J['el'+s]],[.056,.044],mixh(armCol,'#000000',d));caps([J['el'+s],J['wr'+s]],[.043,.033],mixh(armCol,'#000000',d));
    if(C.body!=='robe'&&C.body!=='bare')caps([J['sh'+s],v3lerp(J['sh'+s],J['el'+s],.42)],[.066,.058],mixh(Q.tun,'#000000',d));
    const h=S(v3lerp(J['wr'+s],J['ht'+s],.45));g.fillStyle=mixh(Q.skin,'#000000',d);g.beginPath();g.arc(h[0],h[1],.04*k*kid,0,TAU);g.fill();};
  // оружие за спиной/в руке
  const spear=(o.weapon&&o.weapon.type==='spear')?o.weapon:(C.spear?{type:'spear',hand:'R',dir:[.06,-1,0],l:C.spear.l||2.6,back:.35}:null);
  const drawSpear=()=>{if(!spear)return;const hd=J['wr'+(spear.hand||'R')],d=v3unit(spear.dir||[.06,-1,0]),L=spear.l||2.6,a=v3add(hd,v3mul(d,-L*(spear.back??.3))),b=v3add(hd,v3mul(d,L*(1-(spear.back??.3))));
    const A=S(a),B=S(b);g.strokeStyle='#5a3a22';g.lineWidth=Math.max(1.2,.028*k);g.beginPath();g.moveTo(...A);g.lineTo(...B);g.stroke();
    const ux=B[0]-A[0],uy=B[1]-A[1],ul=Math.hypot(ux,uy)||1,nx=ux/ul,ny=uy/ul,s2=.07*k;g.fillStyle='#d8dce2';g.beginPath();g.moveTo(B[0]+nx*s2*2.2,B[1]+ny*s2*2.2);g.lineTo(B[0]-ny*s2*.5,B[1]+nx*s2*.5);g.lineTo(B[0]+ny*s2*.5,B[1]-nx*s2*.5);g.closePath();g.fill();};
  if(Q.cape&&k>18&&!o.noCape)cape6(g,J,pr,k,Q.cape,t,o.ph,o.capeL??.98,'back');
  if(spear&&Z(J['wr'+(spear.hand||'R')])<Z(J.pel))drawSpear();
  if(!o.noFarLeg)leg(fS,1);arm(fS,1);
  // туловище: позвоночник капсулами + плечевой пояс + бёдра
  const torsoCol=Q.body,tp=[];
  {const p=new Path2D();chainP(p,[S(J.pel),S(v3lerp(J.pel,J.chest,.6)),S(J.chest),S(J.neckB)],[.12*k*kid,.12*k*kid,.135*k*kid,.075*k*kid]);
   const qq=[S(J.shL),S(J.shR),S(J.hipR),S(J.hipL)];p.moveTo(...qq[0]);for(const z of qq.slice(1))p.lineTo(...z);p.closePath();chainP(p,[S(J.shL),S(J.shR)],[.075*k*kid,.075*k*kid]);
   g.fillStyle=torsoCol;fillP(g,p);tp.push(p);}
  // пояс и кайма
  {const a=S(v3lerp(J.pel,J.chest,.32)),w=.13*k*kid,dx=S(J.hipR)[0]-S(J.hipL)[0];g.strokeStyle=Q.trim;g.lineWidth=.035*k*kid;g.beginPath();g.moveTo(a[0]-Math.max(w,Math.abs(dx)*.7),a[1]);g.lineTo(a[0]+Math.max(w,Math.abs(dx)*.7),a[1]);g.stroke();}
  // юбка-птеруги или подол: полосы от пояса вниз
  leg(nS,0);
  if(C.body!=='robe'){const a=v3lerp(J.pel,J.chest,.3),A=S(a),pad=.075*k*kid,pts=[];
    for(const sd of [-1,1])pts.push([A[0]+sd*Math.max(.13*k*kid,Math.abs(S(J.hipR)[0]-S(J.hipL)[0])*.6),A[1]]);
    for(const s2 of ['L','R']){const hm=S(v3lerp(J['hip'+s2],J['knee'+s2],.52));pts.push([hm[0]-pad,hm[1]],[hm[0]+pad,hm[1]],[hm[0],hm[1]+.02*k]);}
    const hl=hull2(pts),sp=new Path2D();sp.moveTo(...hl[0]);for(const q of hl.slice(1))sp.lineTo(...q);sp.closePath();g.fillStyle=Q.pter;g.fill(sp);
    g.save();g.clip(sp);g.strokeStyle=rgba(mixh(Q.pter,'#000000',.4),.45);g.lineWidth=Math.max(.8,.012*k*kid);const n=prof?5:7,xs=hl.map(q=>q[0]),x0=Math.min(...xs),x1=Math.max(...xs),y1=Math.max(...hl.map(q=>q[1]));
    for(let i=1;i<n;i++){const x=lp(x0,x1,i/n);g.beginPath();g.moveTo(lp(A[0],x,.5),A[1]);g.lineTo(x,y1+2);g.stroke();}
    g.strokeStyle=Q.trim;g.lineWidth=Math.max(1,.03*k*kid);g.beginPath();const hb=hl.filter(q=>q[1]>A[1]+.05*k).sort((p,q)=>p[0]-q[0]);if(hb.length>1){g.moveTo(...hb[0]);for(const q of hb.slice(1))g.lineTo(...q);g.stroke();}g.restore();}
  else{const a=S(v3lerp(J.pel,J.chest,.2)),hb=S(v3lerp(J.kneeL,J.kneeR,.5)),w=.17*k*kid;g.fillStyle=Q.body;g.beginPath();g.moveTo(a[0]-w,a[1]);g.lineTo(a[0]+w,a[1]);g.lineTo(hb[0]+w*1.15,hb[1]+.05*k);g.lineTo(hb[0]-w*1.15,hb[1]+.05*k);g.closePath();g.fill();g.strokeStyle=Q.trim;g.lineWidth=.03*k;g.beginPath();g.moveTo(hb[0]-w*1.15,hb[1]+.05*k);g.lineTo(hb[0]+w*1.15,hb[1]+.05*k);g.stroke();}
  if(spear&&Z(J['wr'+(spear.hand||'R')])>=Z(J.pel))drawSpear();
  arm(nS,0);
  if(C.shield){const w=S(J['wr'+'L']),r=.32*k*kid;g.fillStyle=C.shield;g.beginPath();g.ellipse(w[0],w[1],prof?r*.35:r,r,0,0,TAU);g.fill();g.strokeStyle=mixh(C.shield,'#000000',.35);g.lineWidth=.03*k;g.stroke();}
  // шея и голова
  const nb=S(J.neckB),hc=S(J.head),hs=(J.hs||1.16)*kid;caps([J.neckB,v3lerp(J.neckB,J.head,.6)],[.05,.047],Q.skin);
  const U0=[hc[0]-nb[0],hc[1]-nb[1]],ul=Math.hypot(...U0)||1,U=[U0[0]/ul,U0[1]/ul];
  const KK=k*hs*.95,HM=p=>[p[0]*KK,p[1]*KK],Hc=[hc[0]/KK,hc[1]/KK];
  const HC={skin:Q.skin,skinD:Q.skinD,hair:Q.hair,hairD:Q.hairD,plume:Q.plume,helm:Q.helm,beard:Q.beard,laurel:Q.laurel,eye:Q.eye,crest:Q.crest,helmT:Q.helmT};
  if(prof){const F2=[U[1]*-1,U[0]];const Fd=(F2[0]*sgn>=0)?F2:[-F2[0],-F2[1]];head8(g,HM,Hc,U,Fd,KK,sgn,HC,t,o);}
  else if(Z(v3add(J.head,[Math.cos(0)*0+1,0,0].map((v,i)=>i===0?.1:0)))<Z(J.head)-1e-9&&false)0;
  else if(-Math.sin(yaw)<-.2)headB8(g,HM,Hc,U,KK,HC,t,o);else headF8(g,HM,Hc,U,KK,HC,t,o,fw[0]);
  if(Q.cape&&k>18&&!o.noCape)cape6(g,J,pr,k,Q.cape,t,o.ph,o.capeL??.98,'front');
  g.restore();
  if(big){c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(cv,0,0);const rw=Math.max(1.5,Math.min(4,k*.01));c.drawImage(rimOf(cv,Math.round(-LT.x*rw),Math.round(-LT.y*rw*.8),LT.col,.75),0,0);c.restore();}
  return {J,pr};}
// голова анфас: овал с челюстью, крупные глаза, брови, тень носа, рот, уши, волосы/шлем/борода
function headF8(c,M,Hc,U,k,C,t,o={},turn=0){const F=[-U[1],U[0]],tn=cl(turn*1.6,-.5,.5),P=(f,u)=>M([Hc[0]+F[0]*f+U[0]*u*-1*-1,Hc[1]+F[1]*f+U[1]*u*-1*-1]);
  const Q=(f,u)=>M([Hc[0]+F[0]*(f+tn*.03)+U[0]*u,Hc[1]+F[1]*(f+tn*.03)+U[1]*u]);
  const face=[[0,.12],[.07,.11],[.098,.06],[.1,.0],[.088,-.06],[.06,-.11],[.025,-.135],[0,-.14],[-.025,-.135],[-.06,-.11],[-.088,-.06],[-.1,0],[-.098,.06],[-.07,.11]].map(q=>Q(q[0],q[1]));
  for(const s of [-1,1]){const e=Q(s*.104,-.005);c.fillStyle=C.skinD;c.beginPath();c.ellipse(e[0],e[1],.02*k,.034*k,0,0,TAU);c.fill();}
  const fp=crPath(face,true);c.fillStyle=C.skin;c.fill(fp);c.save();c.clip(fp);
  const a=Q(-.12,0),b=Q(.12,0);c.fillStyle=LG(c,a[0],a[1],b[0],b[1],[[0,rgba(C.skinD,.45)],[.4,'rgba(0,0,0,0)'],[.6,'rgba(255,230,200,.1)'],[1,rgba(C.skinD,.35)]]);c.fillRect(-4*W,-4*H,9*W,9*H);
  const ch=Q(0,-.13);c.fillStyle=RG(c,ch[0],ch[1],0,.06*k,[[0,rgba(C.skinD,.4)],[1,rgba(C.skinD,0)]]);c.fillRect(-4*W,-4*H,9*W,9*H);c.restore();
  if(C.beard){const bd=crPath([Q(-.098,-.02),Q(-.07,-.1),Q(-.03,-.16),Q(0,-.175),Q(.03,-.16),Q(.07,-.1),Q(.098,-.02),Q(.06,-.06),Q(.03,-.075),Q(-.03,-.075),Q(-.06,-.06)],true);c.fillStyle=C.beard;c.fill(bd);}
  for(const s of [-1,1]){const e=Q(s*.042,.02),es=.018*k;c.fillStyle='#f6efe6';c.beginPath();c.ellipse(e[0],e[1],es*1.15,es*.7,0,0,TAU);c.fill();c.fillStyle=C.eye||'#4a2c18';c.beginPath();c.arc(e[0]+tn*es*.4,e[1],es*.55,0,TAU);c.fill();
    c.fillStyle='#120a06';c.beginPath();c.arc(e[0]+tn*es*.4,e[1],es*.27,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(e[0]+tn*es*.4+es*.2,e[1]-es*.18,Math.max(.7,es*.16),0,TAU);c.fill();
    c.strokeStyle='#2a160c';c.lineWidth=Math.max(1,es*.24);c.beginPath();c.ellipse(e[0],e[1],es*1.2,es*.78,0,Math.PI*1.1,Math.PI*1.9);c.stroke();
    const b0=Q(s*.02,.052),b1=Q(s*.072,.05+(o.worry?.012:0));c.strokeStyle=C.hairD;c.lineWidth=Math.max(1.2,.014*k);c.beginPath();c.moveTo(...b0);c.lineTo(...b1);c.stroke();}
  const n0=Q(tn*.01,.0),n1=Q(tn*.015,-.045);c.strokeStyle=rgba(C.skinD,.8);c.lineWidth=Math.max(1,.012*k);c.beginPath();c.moveTo(...n0);c.quadraticCurveTo(n1[0]+.012*k,n1[1],n1[0]-.01*k,n1[1]+.004*k);c.stroke();
  const m0=Q(-.03,-.085),m1=Q(.03,-.085),mm=Q(0,-.092-(o.talk?.01*Math.abs(Math.sin(t*9)):0));c.strokeStyle='#7a3a2a';c.lineWidth=Math.max(1,.01*k);c.beginPath();c.moveTo(...m0);c.quadraticCurveTo(...mm,...m1);c.stroke();
  if(C.helm){const hp=crPath([Q(-.115,.0),Q(-.11,.09),Q(-.05,.15),Q(.05,.15),Q(.11,.09),Q(.115,.0),Q(.1,.055),Q(0,.075),Q(-.1,.055)],true);c.fillStyle=C.helm;c.fill(hp);c.strokeStyle='rgba(255,240,200,.45)';c.lineWidth=.012*k;c.stroke(hp);
    if(C.crest){const cp=crPath([Q(-.02,.14),Q(0,.23),Q(.02,.14)],true);c.fillStyle=C.crest;c.fill(cp);}}
  else{const hp=crPath([Q(-.105,.0),Q(-.1,.085),Q(-.05,.135),Q(.05,.135),Q(.1,.085),Q(.105,.0),Q(.085,.06),Q(.03,.085),Q(-.03,.085),Q(-.085,.06)],true);c.fillStyle=C.hair;c.fill(hp);
    if(C.laurel){c.strokeStyle='#5f8a3a';c.lineWidth=.02*k;c.beginPath();const l0=Q(-.1,.07),l1=Q(0,.11),l2=Q(.1,.07);c.moveTo(...l0);c.quadraticCurveTo(...l1,...l2);c.stroke();}}
  if(C.plume&&!o.noPlume){for(const s of [-1,1]){const base=Q(s*.075,.11);c.fillStyle=C.plume;c.beginPath();c.moveTo(base[0],base[1]);c.quadraticCurveTo(base[0]+s*.035*k,base[1]-.08*k,base[0]+s*.07*k,base[1]-.13*k);c.quadraticCurveTo(base[0]+s*.012*k,base[1]-.07*k,base[0]-s*.008*k,base[1]);c.fill();}}}
// затылок (человек спиной к нам): волосы/шлем, уши, без лица
function headB8(c,M,Hc,U,k,C,t,o={}){const F=[-U[1],U[0]],Q=(f,u)=>M([Hc[0]+F[0]*f+U[0]*u,Hc[1]+F[1]*f+U[1]*u]);
  for(const s of [-1,1]){const e=Q(s*.104,-.005);c.fillStyle=C.skinD;c.beginPath();c.ellipse(e[0],e[1],.02*k,.034*k,0,0,TAU);c.fill();}
  const nk=crPath([Q(-.07,-.06),Q(.07,-.06),Q(.06,-.14),Q(-.06,-.14)],true);c.fillStyle=C.skinD;c.fill(nk);
  const hp=crPath([Q(0,.125),Q(.075,.11),Q(.103,.05),Q(.1,-.02),Q(.07,-.08),Q(0,-.1),Q(-.07,-.08),Q(-.1,-.02),Q(-.103,.05),Q(-.075,.11)],true);c.fillStyle=C.helm||C.hair;c.fill(hp);
  if(!C.helm){for(const [f,u] of [[-.06,.06],[.05,.07],[0,.0],[-.07,-.04],[.07,-.03],[0,-.07]]){const q=Q(f,u);c.strokeStyle=rgba(C.hairD,.6);c.lineWidth=Math.max(1,.008*k);c.beginPath();c.arc(q[0],q[1],.018*k,0,Math.PI*1.4);c.stroke();}}
  if(C.plume&&!o.noPlume){for(const s of [-1,1]){const base=Q(s*.075,.11);c.fillStyle=C.plume;c.beginPath();c.moveTo(base[0],base[1]);c.quadraticCurveTo(base[0]+s*.035*k,base[1]-.08*k,base[0]+s*.07*k,base[1]-.13*k);c.quadraticCurveTo(base[0]+s*.012*k,base[1]-.07*k,base[0]-s*.008*k,base[1]);c.fill();}}}
