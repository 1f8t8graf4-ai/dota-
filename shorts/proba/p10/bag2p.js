"use strict";
/* «Сумка» v2 — люди заново (12.12): силуэт одежды плавными кривыми, свет по форме, тонкий контровой край только со стороны света.
   man2(c, x, y, k, o) — (x,y) ступни на экране, k — пикселей на метр.
   o.who: 'vadim' | 'max'; o.v: 'f' (анфас/три четверти, o.t −0.7…0.7 — поворот к правому краю экрана) | 'b' (спиной) | 's' (профиль, o.dir +1 — смотрит вправо)
   o.lh, o.rh — кисти [x,y] в метрах от ступней (экранные оси, y вверх), o.lb/o.rb — куда гнётся локоть (±1), o.lhand/o.rhand — вид кисти ('relax' | 'point' | 'grip' | 'ear')
   o.fl/o.fr — сдвиг ступней по x, o.walk — фаза шага (профиль), o.ls — сторона света (−1 слева / +1 справа), o.amb — общий свет, o.rimA — сила контрового края, o.mo/o.ang/o.look — лицо */
const PEO={vadim:{jk:[.16,.18,.25],tr:[.12,.13,.17],sh:[.68,.75,.86],tie:[.13,.15,.29],skin:[.84,.66,.56],coat:0},
  max:{jk:[.1,.1,.11],tr:[.07,.07,.08],sh:[.84,.84,.84],tie:[.12,.12,.14],skin:[.76,.57,.47],coat:1}};
function crPath(c,P,closed){// плавная кривая через точки (Catmull–Rom → Безье)
  const n=P.length,g=i=>closed?P[(i+n)%n]:P[Math.max(0,Math.min(n-1,i))];c.beginPath();c.moveTo(P[0][0],P[0][1]);
  for(let i=0;i<(closed?n:n-1);i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  if(closed)c.closePath();}
/* заливка формы: основной цвет, свет со стороны ls и тень с другой, тонкий край света */
function formFill(c,draw,base,bx0,bx1,o){draw();c.fillStyle=css(base);c.fill();c.save();draw();c.clip();const L=o.ls<0;
  const g=c.createLinearGradient(L?bx0:bx1,0,L?bx1:bx0,0);g.addColorStop(0,css(mix(base,o.lit||[1,.85,.65],.35),.9));g.addColorStop(.35,css(base,0));g.addColorStop(.65,css([0,0,0],0));g.addColorStop(1,css([0,0,0],.38));
  c.fillStyle=g;c.fillRect(Math.min(bx0,bx1)-60,-4000,Math.abs(bx1-bx0)+120,8000);if(o.top){const gt=c.createLinearGradient(0,o.top[0],0,o.top[1]);gt.addColorStop(0,css([1,.9,.75],.08));gt.addColorStop(1,css([0,0,0],.18));c.fillStyle=gt;c.fillRect(-4000,-4000,8000,8000);}c.restore();
  if(o.rimA>0){c.save();draw();const g2=c.createLinearGradient(L?bx0:bx1,0,(bx0+bx1)/2,0);g2.addColorStop(0,css(o.rimC||[1,.84,.62],o.rimA));g2.addColorStop(.3,css(o.rimC||[1,.84,.62],0));c.strokeStyle=g2;c.lineWidth=o.rw||2;c.stroke();c.restore();}}
function ik2(S,Hh,l1,l2,bend){const dx=Hh[0]-S[0],dy=Hh[1]-S[1];let d=Math.hypot(dx,dy);d=Math.min(Math.max(d,.05),l1+l2-.002);const a=Math.atan2(dy,dx),b=Math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));const e=a+bend*b;return [S[0]+Math.cos(e)*l1,S[1]+Math.sin(e)*l1];}
function offs(pts,ws){// края трубки: для каждой точки — слева/справа на ws/2
  const L=[],R=[];for(let i=0;i<pts.length;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l;L.push([pts[i][0]+nx*ws[i]/2,pts[i][1]+ny*ws[i]/2]);R.push([pts[i][0]-nx*ws[i]/2,pts[i][1]-ny*ws[i]/2]);}return [L,R];}
function hand2(c,W2,F,k,type,sk,o){// кисть: W2 — запястье (экран), F — направление пальцев (рад), type
  const skD=mul(sk,.66),u=k;c.save();c.translate(W2[0],W2[1]);c.rotate(F);const mirror=o&&o.mirror?-1:1;c.scale(1,mirror);
  const palm=()=>{c.beginPath();c.moveTo(0,-.038*u);c.quadraticCurveTo(.05*u,-.047*u,.095*u,-.04*u);c.lineTo(.1*u,.036*u);c.quadraticCurveTo(.05*u,.046*u,0,.036*u);c.closePath();};
  if(type==='point'){palm();c.fillStyle=css(sk);c.fill();c.fillStyle=css(skD);for(let i=0;i<3;i++){rr(c,.075*u,-.012*u+i*.017*u,.045*u,.017*u,.008*u);c.fill();}
    c.fillStyle=css(sk);rr(c,.085*u,-.036*u,.1*u,.022*u,.011*u);c.fill();c.fillStyle=css(mul(sk,.85));c.beginPath();c.ellipse(.05*u,-.045*u,.035*u,.014*u,-.35,0,TAU);c.fill();}
  else if(type==='grip'){c.fillStyle=css(sk);rr(c,0,-.042*u,.1*u,.084*u,.03*u);c.fill();c.fillStyle=css(skD);for(let i=0;i<4;i++){rr(c,.07*u,-.04*u+i*.021*u,.045*u,.019*u,.009*u);c.fill();}
    c.fillStyle=css(mul(sk,.88));c.beginPath();c.ellipse(.055*u,-.044*u,.03*u,.013*u,-.2,0,TAU);c.fill();}
  else{// расслаблена: пальцы вместе, чуть согнуты; большой палец впереди
    palm();c.fillStyle=css(sk);c.fill();c.beginPath();c.moveTo(.09*u,-.036*u);c.quadraticCurveTo(.17*u,-.03*u,.18*u,0);c.quadraticCurveTo(.17*u,.03*u,.095*u,.034*u);c.closePath();c.fillStyle=css(mul(sk,.92));c.fill();
    c.strokeStyle=css(skD,.6);c.lineWidth=Math.max(.6,.004*u);for(const yy of [-.012,.008]){c.beginPath();c.moveTo(.1*u,yy*u);c.lineTo(.165*u,yy*u*.7);c.stroke();}
    c.fillStyle=css(mul(sk,.86));c.beginPath();c.ellipse(.06*u,-.042*u,.04*u,.015*u,-.5,0,TAU);c.fill();}
  c.restore();}
function man2(c,x,y,k,o){const P0=PEO[o.who],v=o.v||'f',t=clamp(o.t||0,-.75,.75),dir=o.dir||1,amb=o.amb||.6,ls=o.ls||-1,rimA=o.rimA===undefined?.5:o.rimA,rimC=o.rimC||[1,.84,.62];
  const jk=mul(P0.jk,amb),tr=mul(P0.tr,amb),sk=mul(P0.skin,amb),rw=Math.max(1.2,k*.006);
  const side=v==='s',back=v==='b';const wl=1+.45*t,wr=1-.45*t,cs=side?1:1-.08*Math.abs(t);
  const X=xm=>x+k*cs*(side?xm*dir:(xm<0?xm*(back?wr:wl):xm*(back?wl:wr))),Y=ym=>y-k*ym,S=(xm,ym)=>[X(xm),Y(ym)];
  const F={ls,rimA,rimC,rw,lit:[1,.86,.66]};const out={};
  // ---------- ноги ----------
  const coat=P0.coat,legs=()=>{
    if(side){for(const [lg,ph] of [[-1,0],[1,Math.PI]]){const w=o.walk===undefined?0:Math.sin(o.walk+ph),fx=(o.walk===undefined?(lg<0?-.06:.08):w*.22),kx=fx*.45+(o.walk===undefined?0:Math.max(0,w)*.05);
        const pts=[[-.08,1.0],[-.095,.82],[-.075+kx,.52],[-.075+fx*.85,.3],[-.06+fx,.08],[.05+fx,.08],[.06+fx*.9,.3],[.07+kx,.53],[.1,.82],[.09,1.0]].map(p=>S(p[0],p[1]));
        const col=lg<0?mul(tr,.72):tr;formFill(c,()=>crPath(c,pts,true),col,X(-.1),X(.1),Object.assign({},F,{rimA:lg<0?0:rimA}));
        c.fillStyle='#060606';crPath(c,[S(-.07+fx,.09),S(.09+fx,.09),S(.2+fx,.035),S(.19+fx,0),S(-.07+fx,0)],true);c.fill();
        c.fillStyle='rgba(255,255,255,.12)';c.beginPath();c.ellipse(X(.15+fx),Y(.045),k*.035,k*.01,0,0,TAU);c.fill();}return;}
    for(const s of [-1,1]){const fo=(s<0?o.fl:o.fr)||0;const pts=[[s*.17,1.0],[s*.185,.9],[s*.16,.7],[s*.128+fo*.5,.5],[s*.118+fo*.8,.32],[s*.11+fo,.08],[s*.045+fo,.08],[s*.042+fo*.8,.3],[s*.04+fo*.5,.5],[s*.02,.8],[0,.86],[0,1.0]].map(p=>S(p[0],p[1]));
      formFill(c,()=>crPath(c,pts,true),tr,X(s*.19),X(0),F);
      c.strokeStyle=css(mul(tr,1.6),.25);c.lineWidth=Math.max(1,k*.004);c.beginPath();c.moveTo(X(s*.1),Y(.95));c.lineTo(X(s*.085+fo*.9),Y(.12));c.stroke();
      const sx=s*.078+fo+t*.03;c.fillStyle='#060606';crPath(c,[S(sx-.058,.085),S(sx+.058,.085),S(sx+.065+t*.04,.02),S(sx+.05+t*.04,0),S(sx-.05,0),S(sx-.062,.02)],true);c.fill();
      c.fillStyle='rgba(255,255,255,.1)';c.beginPath();c.ellipse(X(sx+t*.02),Y(.05),k*.03,k*.008,0,0,TAU);c.fill();}};
  // ---------- туловище ----------
  const hem=coat?.47:.84,body=()=>{if(side){const b=coat?[[-.055,1.58],[-.12,1.47],[-.115,1.2],[-.1,1.02],[-.13,.8],[-.14,hem],[.15,hem],[.14,.8],[.12,1.05],[.14,1.3],[.09,1.5],[.045,1.58]]:[[-.055,1.58],[-.12,1.47],[-.11,1.2],[-.09,1.04],[-.12,.92],[-.125,hem],[.125,hem],[.12,.92],[.115,1.06],[.135,1.3],[.085,1.5],[.045,1.58]];return b.map(p=>S(p[0],p[1]));}
    const A=coat?[[-.065,1.57],[-.17,1.535],[-.232,1.465],[-.205,1.3],[-.19,1.05],[-.212,.75],[-.222,hem],[0,hem-.01],[.222,hem],[.212,.75],[.19,1.05],[.205,1.3],[.232,1.465],[.17,1.535],[.065,1.57]]:[[-.065,1.57],[-.17,1.535],[-.232,1.465],[-.205,1.3],[-.17,1.1],[-.185,hem],[0,hem-.015],[.185,hem],[.17,1.1],[.205,1.3],[.232,1.465],[.17,1.535],[.065,1.57]];return A.map(p=>S(p[0],p[1]));};
  // ---------- руки ----------
  const SHY=1.45,armPts=(s,Hh,bend)=>{const Sx=side?.0:s*.19,Sh=[Sx,SHY],E=ik2(Sh,Hh,.3,.285,bend);return [Sh,E,Hh];},
    drawArm=(s,Hh,bend,htype,far)=>{const [Sh,E,Wr]=armPts(s,Hh,bend);const pts=[S(Sh[0],Sh[1]),S(E[0],E[1]),S(Wr[0],Wr[1])];const ws=[k*.122,k*.1,k*.088];const [L,R]=offs(pts,ws);
      const col=far?mul(jk,.62):jk;const shp=()=>{crPath(c,L.concat([pts[2]].concat(R.slice().reverse())),true);};formFill(c,shp,col,Math.min(...L.map(p=>p[0]),...R.map(p=>p[0])),Math.max(...L.map(p=>p[0]),...R.map(p=>p[0])),Object.assign({},F,{rimA:far?0:rimA}));
      // складка на локте, манжета рубашки
      c.strokeStyle=css(mul(col,.55),.7);c.lineWidth=Math.max(1,k*.006);c.beginPath();const e=pts[1];c.arc(e[0],e[1],k*.035,0,Math.PI*.8);c.stroke();
      const dx=pts[2][0]-pts[1][0],dy=pts[2][1]-pts[1][1],a=Math.atan2(dy,dx),cuff=[pts[2][0]+Math.cos(a)*k*.006,pts[2][1]+Math.sin(a)*k*.006];
      c.save();c.translate(cuff[0],cuff[1]);c.rotate(a);c.fillStyle=css(mul(P0.sh,amb*.95));c.fillRect(-k*.004,-k*.045,k*.016,k*.09);c.restore();
      const hp=[pts[2][0]+Math.cos(a)*k*.014,pts[2][1]+Math.sin(a)*k*.014];hand2(c,hp,htype==='ear'?a+Math.PI*.95:a,k,htype||'relax',mul(sk,far?.8:1),{mirror:(s>0)!==(htype==='point')&&false});
      if(htype==='ear'){c.save();c.translate(hp[0],hp[1]);c.rotate(a+Math.PI*.95);c.fillStyle='#0a0b0f';rr(c,k*.035,-k*.06,k*.075,k*.13,k*.012);c.fill();c.fillStyle='rgba(150,180,235,.5)';c.fillRect(k*.036,-k*.058,k*.006,k*.124);c.restore();}
      return hp;};
  // порядок: дальняя рука, ноги, туловище, голова, ближние руки
  if(side)drawArm(-dir,o.farH||[-.04,.9],o.farB===undefined?dir:o.farB,'relax',true);
  if(back&&o.behind)for(const s of o.behind)drawArm(s,s<0?o.lh:o.rh,s<0?(o.lb||-1):(o.rb||1),'relax',true);
  legs();
  const bpts=body();formFill(c,()=>crPath(c,bpts,true),jk,Math.min(...bpts.map(p=>p[0])),Math.max(...bpts.map(p=>p[0])),Object.assign({},F,{top:[Y(1.55),Y(hem)]}));
  if(!side&&!back){// рубашка, галстук, лацканы, пуговица
    const cx=t*.07,V=[S(cx-.065,1.565),S(cx+.065,1.565),S(cx+.03,coat?1.3:1.13),S(cx-.03,coat?1.3:1.13)];c.fillStyle=css(mul(P0.sh,amb*.92));crPath(c,V,true);c.fill();
    c.fillStyle=css(mul(P0.tie,amb));c.beginPath();c.moveTo(X(cx-.017),Y(1.5));c.lineTo(X(cx+.02),Y(1.5));c.lineTo(X(cx+.032),Y(coat?1.32:1.16));c.lineTo(X(cx+.005),Y(coat?1.29:1.12));c.lineTo(X(cx-.022),Y(coat?1.32:1.16));c.closePath();c.fill();
    c.fillStyle=css(mul(P0.tie,amb*.7));c.beginPath();c.moveTo(X(cx-.024),Y(1.555));c.lineTo(X(cx+.026),Y(1.555));c.lineTo(X(cx+.018),Y(1.5));c.lineTo(X(cx-.016),Y(1.5));c.closePath();c.fill();
    for(const s of [-1,1]){const lp=[S(cx+s*.065,1.565),S(cx+s*.12,1.52),S(cx+s*.1,1.42),S(cx+s*.075,1.38),S(cx+s*.032,coat?1.3:1.12),S(cx+s*.05,1.32)];c.fillStyle=css(mul(jk,.72));crPath(c,lp,true);c.fill();
      c.strokeStyle=css(mul(jk,1.5),.35);c.lineWidth=Math.max(1,k*.004);c.beginPath();c.moveTo(lp[1][0],lp[1][1]);c.lineTo(lp[4][0],lp[4][1]);c.stroke();}
    c.fillStyle=css(mul(jk,.5));c.beginPath();c.arc(X(cx+.002),Y(coat?1.22:1.05),Math.max(1.2,k*.009),0,TAU);c.fill();
    c.strokeStyle=css(mul(jk,.55),.8);c.lineWidth=Math.max(1,k*.005);for(const s of [-1,1]){c.beginPath();c.moveTo(X(s*.1),Y(coat?.95:.96));c.lineTo(X(s*.16),Y(coat?.97:.97));c.stroke();}}
  if(back){// воротник, шлица
    c.fillStyle=css(mul(jk,.75));crPath(c,[S(-.075,1.6),S(.075,1.6),S(.12,1.53),S(.0,1.5),S(-.12,1.53)],true);c.fill();
    c.strokeStyle=css(mul(jk,.5),.9);c.lineWidth=Math.max(1,k*.005);c.beginPath();c.moveTo(X(0),Y(hem));c.lineTo(X(0),Y(hem+.3));c.stroke();}
  if(side){c.fillStyle=css(mul(jk,.72));crPath(c,[S(.03,1.58),S(.09,1.52),S(.06,1.38),S(.03,1.5)],true);c.fill();}
  // шея и голова
  const hx=side?.025:t*.05;c.fillStyle=css(mul(sk,.7));crPath(c,[S(hx-.055,1.53),S(hx+.055,1.53),S(hx+.05,1.63),S(hx-.05,1.63)],true);c.fill();
  headDraw(c,X(hx),Y(1.712),k*.25,{who:o.who,v:side?'side':back?'back':'front',t,dir,mo:o.mo,ang:o.ang,look:o.look,amb,rim:ls>0?1:-1,rimCol:rimC,lightSide:ls,rimA:rimA});
  // ближние руки
  if(side)out.rh=drawArm(dir,o.rh||[.06,.9],o.rb===undefined?-dir:o.rb,o.rhand,false);
  else{if(!(back&&o.behind&&o.behind.includes(-1)))out.lh=drawArm(-1,o.lh||[-.24,.9],o.lb===undefined?-1:o.lb,o.lhand,false);
    if(!(back&&o.behind&&o.behind.includes(1)))out.rh=drawArm(1,o.rh||[.24,.9],o.rb===undefined?1:o.rb,o.rhand,false);}
  return out;}
