"use strict";
/* cart.js — мультяшный набор «как у Династии» (30.11; Андрей: «руки не реалистичные, но чтобы ты ими вертел как хочешь;
   лица похожи на рефы, но не 1 в 1»). Всё плоское: заливка, один тон тени, тонкая обводка.
   CART.hand(c,o)  — кисть-кукла: ладонь + 4 пальца по 2 сустава + большой; поворот, сгиб каждого пальца, вид с тыла/сбоку.
   CART.arm(c,o)   — рука от плеча: плечо и кисть заданы, локоть сгибается сам (2 кости), рукав с манжетой, в конце — кисть.
   CART.head(c,o)  — голова по шаблону + черты героя (CART.CH.misha …): поворот 3/4, свет половиной, моргание, рот по слогам, брови.
   Пресеты поз кисти — CART.POSE (open, fist, point, grip, tap, pinch, rest); любую можно смешать: CART.mix(a,b,k). */
const CART=(()=>{
  const OL='#17131c';
  const lp=(a,b,k)=>a+(b-a)*k;
  // ---------- кисть ----------
  // единицы — длина кисти от запястья до кончика среднего пальца ≈ 1; пальцы смотрят в −y
  const FIN=[ // [x основания, длина 1-го и 2-го сустава, радиус]
    [-.17,.20,.16,.058],[-.055,.22,.18,.06],[.06,.21,.165,.058],[.165,.16,.13,.052]];
  const POSE={
    relax:{curl:[.08,.12,.16,.22],spread:.3,th:.3,thc:.15},
    open:{curl:[0,0,0,0],spread:.6,th:.15,thc:0},
    rest:{curl:[.25,.3,.35,.4],spread:.25,th:.35,thc:.2},
    fist:{curl:[1,1,1,1],spread:0,th:.8,thc:.7},
    point:{curl:[0,1,1,1],spread:.15,th:.7,thc:.6},
    grip:{curl:[.62,.66,.7,.74],spread:.12,th:.25,thc:.35},
    tap:{curl:[.12,.55,.7,.8],spread:.15,th:.45,thc:.3},
    pinch:{curl:[.45,.9,1,1],spread:.05,th:.55,thc:.45},
    push:{curl:[.15,.2,.25,.3],spread:.2,th:.4,thc:.15}};
  const mix=(a,b,k)=>({curl:a.curl.map((v,i)=>lp(v,b.curl[i],k)),spread:lp(a.spread,b.spread,k),th:lp(a.th,b.th,k),thc:lp(a.thc,b.thc,k)});
  // капсула (отрезок с радиусом) как путь
  function cap(c,x1,y1,x2,y2,r1,r2){const a=Math.atan2(y2-y1,x2-x1),n=a+Math.PI/2;c.moveTo(x1+Math.cos(n)*r1,y1+Math.sin(n)*r1);
    c.arc(x2,y2,r2,n,n-Math.PI,true);c.arc(x1,y1,r1,n-Math.PI,n,true);c.closePath();}
  function handParts(o){const P=o.pose||POSE.rest,side=o.view==='side',fl=[];
    // ладонь
    const palm=[[-.17,.02],[.17,.02],[.24,-.24],[.24,-.5],[-.21,-.51],[-.25,-.22]];
    // пальцы
    FIN.forEach(([bx,l1,l2,r],i)=>{const c=P.curl[i],sp=(i-1.5)*.11*P.spread;let x=bx,y=-.46,a=-Math.PI/2+sp;
      let k1,k2;if(side){a+=c*1.15;k1=1;k2=1;}else{k1=1-.55*c;k2=1-.85*c;}
      const x1=x+Math.cos(a)*l1*k1,y1=y+Math.sin(a)*l1*k1,a2=side?a+c*1.35:a+.2*c,x2=x1+Math.cos(a2)*l2*k2,y2=y1+Math.sin(a2)*l2*k2;
      fl.push({b:[x,y],m:[x1,y1],e:[x2,y2],r,c});});
    // большой палец
    const ta=lp(-2.35,-1.55,P.th),tb=[-.24,-.14],tl1=.17,tl2=.15,tc=P.thc;
    const t1=[tb[0]+Math.cos(ta)*tl1,tb[1]+Math.sin(ta)*tl1],ta2=ta+lp(.2,1.1,tc),t2=[t1[0]+Math.cos(ta2)*tl2*(1-.3*tc),t1[1]+Math.sin(ta2)*tl2*(1-.3*tc)];
    return {palm,fl,th:{b:tb,m:t1,e:t2,r:.068}};}
  function handPath(c,H,grow,dx,dy){const g=grow||0;c.beginPath();
    {const P=H.palm.map(p=>[p[0]+dx,p[1]+dy]),n=P.length,m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],s0=m(P[n-1],P[0]);c.moveTo(s0[0],s0[1]);
      for(let i=0;i<n;i++){const q=P[i],nx=m(P[i],P[(i+1)%n]);c.quadraticCurveTo(q[0],q[1],nx[0],nx[1]);}c.closePath();}
    for(const f of [...H.fl,H.th]){cap(c,f.b[0]+dx,f.b[1]+dy,f.m[0]+dx,f.m[1]+dy,f.r+g,f.r*.96+g);cap(c,f.m[0]+dx,f.m[1]+dy,f.e[0]+dx,f.e[1]+dy,f.r*.96+g,f.r*.86+g);}}
  function hand(c,o){const s=o.s||100,H=handParts(o),lw=(o.lw||2.2)/s,sk=o.skin||'#e6b49a',sh=o.shade||'#c48c78';
    c.save();c.translate(o.x,o.y);c.rotate(o.ang||0);c.scale(s*(o.side||1),s);
    c.lineJoin='round';c.lineCap='round';
    // 1) обводка: всё чуть толще, тёмным
    if(o.cast){c.save();c.shadowColor='rgba(6,20,34,.5)';c.shadowBlur=o.cast*16;c.shadowOffsetY=o.cast*10;c.fillStyle=o.ol||OL;handPath(c,H,0,0,0);c.fill('nonzero');c.restore();}
    c.fillStyle=o.ol||OL;handPath(c,H,0,0,0);c.lineWidth=lw*2;c.strokeStyle=o.ol||OL;c.fill('nonzero');c.stroke();
    // 2) тень (сдвиг), 3) свет сверху
    c.fillStyle=sh;handPath(c,H,0,0,0);c.fill('nonzero');
    c.save();handPath(c,H,0,0,0);c.clip();c.fillStyle=sk;handPath(c,H,-.012,-.028*(o.lx??1),-.02);c.fill('nonzero');c.restore();
    // 4) линии пальцев: щели между пальцами и сгибы
    c.strokeStyle=o.ol||OL;c.lineWidth=lw*.9;
    H.fl.forEach((f,i)=>{if(i<3){const g=H.fl[i+1],mx=(f.b[0]+g.b[0])/2,my=-.46;c.beginPath();c.moveTo(mx,my+.05);c.lineTo((f.m[0]+g.m[0])/2,(f.m[1]+g.m[1])/2);c.stroke();}
      if(f.c>.35&&o.view!=='side'){c.beginPath();c.moveTo(f.m[0]-f.r*.7,f.m[1]);c.lineTo(f.m[0]+f.r*.7,f.m[1]);c.stroke();}});
    c.beginPath();c.moveTo(H.th.b[0]+.07,H.th.b[1]+.02);c.quadraticCurveTo(H.th.b[0]+.02,H.th.b[1]-.06,H.th.m[0]+.02,H.th.m[1]+.02);c.stroke();
    // ногти (с тыла, у выпрямленных пальцев)
    if(o.view!=='palm'){c.fillStyle='rgba(255,236,226,.55)';H.fl.forEach(f=>{if(f.c<.5){const a=Math.atan2(f.e[1]-f.m[1],f.e[0]-f.m[0]);c.save();c.translate(f.e[0]-Math.cos(a)*.04,f.e[1]-Math.sin(a)*.04);c.rotate(a);c.beginPath();c.ellipse(0,0,.03,f.r*.55,0,0,7);c.fill();c.restore();}});}
    c.restore();}
  // ---------- рука от плеча (2 кости) ----------
  function ik(S,T,a,b,bend){const dx=T[0]-S[0],dy=T[1]-S[1],d=Math.min(Math.hypot(dx,dy),a+b-1e-3),ang=Math.atan2(dy,dx),
    ca=(a*a+d*d-b*b)/(2*a*d),A=Math.acos(Math.max(-1,Math.min(1,ca)))*(bend||1);return [S[0]+Math.cos(ang+A)*a,S[1]+Math.sin(ang+A)*a];}
  function tube(c,pts,ws){const L=[],R=[];for(let i=0;i<pts.length;i++){const p=pts[i],q=pts[Math.min(i+1,pts.length-1)],r=pts[Math.max(i-1,0)],a=Math.atan2(q[1]-r[1],q[0]-r[0])+Math.PI/2;
      L.push([p[0]+Math.cos(a)*ws[i]/2,p[1]+Math.sin(a)*ws[i]/2]);R.push([p[0]-Math.cos(a)*ws[i]/2,p[1]-Math.sin(a)*ws[i]/2]);}
    c.beginPath();c.moveTo(L[0][0],L[0][1]);for(const p of L)c.lineTo(p[0],p[1]);for(let i=R.length-1;i>=0;i--)c.lineTo(R[i][0],R[i][1]);c.closePath();}
  function curve(A,B,C,n){const o=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t;o.push([u*u*A[0]+2*u*t*B[0]+t*t*C[0],u*u*A[1]+2*u*t*B[1]+t*t*C[1]]);}return o;}
  function arm(c,o){const S=o.S,T=o.T,a=o.a,b=o.b,El=ik(S,T,a,b,o.bend||1),cl=o.cloth||{c:'#d9dee6',s:'#a9b2c0'},w0=o.w0||a*.36,w1=o.w1||b*.27;
    const fa=Math.atan2(T[1]-El[1],T[0]-El[0]);
    // рукав: плечо→локоть→запястье, мягкий сгиб
    const mid=[El[0],El[1]],pts=[...curve(S,[lp(S[0],El[0],.6),lp(S[1],El[1],.6)],mid,6),...curve(mid,[lp(El[0],T[0],.3),lp(El[1],T[1],.3)],[T[0]-Math.cos(fa)*b*.04,T[1]-Math.sin(fa)*b*.04],6).slice(1)];
    const ws=pts.map((p,i)=>lp(w0,w1,i/(pts.length-1)));
    c.save();c.lineJoin='round';tube(c,pts,ws.map(w=>w+(o.lw||2.2)*2));c.fillStyle=o.ol||OL;c.fill();
    tube(c,pts,ws);c.fillStyle=cl.s;c.fill();c.save();tube(c,pts,ws);c.clip();c.translate(-w0*.12,-w0*.1);tube(c,pts,ws.map(w=>w*.8));c.fillStyle=cl.c;c.fill();c.restore();
    // складка у локтя
    c.strokeStyle=o.ol||OL;c.lineWidth=(o.lw||2.2)*.8;c.beginPath();c.moveTo(El[0]-Math.cos(fa)*b*.05,El[1]-Math.sin(fa)*b*.05);c.quadraticCurveTo(El[0]+Math.cos(fa)*b*.04+3,El[1]+Math.sin(fa)*b*.04-4,El[0]+Math.cos(fa)*b*.12,El[1]+Math.sin(fa)*b*.12);c.stroke();
    c.restore();
    // кисть: от запястья вдоль предплечья + поворот кисти
    hand(c,{...o.hand,x:T[0],y:T[1],ang:fa+Math.PI/2+(o.wrist||0),s:o.hs||b*.7,lw:o.lw,side:o.side||1});
    // манжета поверх запястья
    if(o.cuff!==false){c.save();c.translate(T[0]-Math.cos(fa)*b*.03,T[1]-Math.sin(fa)*b*.03);c.rotate(fa);const cw=w1*1.12,ch=b*.09;
      rr(c,-ch,-cw/2,ch*1.4,cw,ch*.4);c.fillStyle=o.ol||OL;c.fill();rr(c,-ch+1.8,-cw/2+1.8,ch*1.4-3.6,cw-3.6,ch*.35);c.fillStyle=cl.c;c.fill();c.restore();}
    return {El,T};}
  // ---------- голова ----------
  // единицы: ширина головы ≈ 2 (от −1 до 1), подбородок y≈1.15, макушка y≈−1.25; turn −1..1 (+ — смотрит вправо в кадре)
  const CH={
    misha:{skin:'#e3b39c',shade:'#b78573',w:1,jaw:.9,chin:1.08,top:-1.28,bald:true,brow:{w:.42,h:.12,ang:-.18,y:-.12,col:'#3a2a26'},
      eye:{y:.02,sep:.4,w:.2,h:.085,iris:'#5e7f9c'},nose:{len:.42,w:.16},mouth:{y:.62,w:.34,smirk:.5},stub:.35,ears:true,lines:true},
    vadim:{skin:'#efc4ab',shade:'#c99a86',w:1.02,jaw:.97,chin:1.06,top:-1.22,brow:{w:.36,h:.08,ang:.16,y:-.14,col:'#8b6a43'},
      eye:{y:.0,sep:.42,w:.21,h:.11,iris:'#6c8fae'},nose:{len:.32,w:.13},mouth:{y:.6,w:.28,smirk:0},stub:0,ears:true,
      hair:{col:'#c9a46a',sh:'#a27f4c',part:-.35}}};
  function headPath(c,F,t){const w=F.w,j=F.jaw,ch=F.chin,tp=F.top,dx=t*.08;c.beginPath();
    c.moveTo(dx,tp);c.bezierCurveTo(w*.62+dx,tp,w*1.02,-.75,w*1.0,-.15);c.bezierCurveTo(w*.98,.35,j*.82,.78,j*.45,1.0);
    c.bezierCurveTo(j*.25,ch+.06,-j*.25,ch+.06,-j*.45,1.0);c.bezierCurveTo(-j*.82,.78,-w*.98,.35,-w*1.0,-.15);c.bezierCurveTo(-w*1.02,-.75,-w*.62+dx,tp,dx,tp);c.closePath();}
  function head(c,o){const F=o.F,t=o.turn||0,s=o.s||100,lw=(o.lw||2.4)/s,bl=o.blink||0,mo=o.mouth||0,mw=o.mw??.8,br=o.brows||0;
    c.save();c.translate(o.x,o.y);c.scale(s,s);c.lineJoin='round';c.lineCap='round';
    const fx=t*.32; // центр лица смещается по повороту
    // уши
    if(F.ears){[-1,1].forEach(k=>{const vis=k*t<0?1:.6;const ex=k*(F.w*.98)-t*.1*k*0;c.save();c.translate(ex,.1);c.scale(vis,1);
      c.beginPath();c.ellipse(k*.06,0,.16,.24,k*.15,0,7);c.fillStyle=F.skin;c.fill();c.lineWidth=lw*2;c.strokeStyle=OL;c.stroke();c.restore();});}
    // голова: заливка, половина в тени (дальняя от света сторона)
    headPath(c,F,t);c.fillStyle=F.skin;c.fill();
    c.save();headPath(c,F,t);c.clip();const ls=o.light??-1; // свет слева (−1) или справа (+1)
    c.fillStyle=F.shade;c.beginPath();const nx=fx+.06*ls*-1;
    if(ls<0){c.moveTo(nx+.05,-2);c.lineTo(3,-2);c.lineTo(3,3);c.lineTo(nx-.05,3);c.bezierCurveTo(nx+.08,1.1,nx+.2,.6,nx+.16,.35);c.lineTo(nx+.02,.32);c.bezierCurveTo(nx+.12,-.2,nx-.02,-.9,nx+.05,-2);}
    else{c.moveTo(nx-.05,-2);c.lineTo(-3,-2);c.lineTo(-3,3);c.lineTo(nx+.05,3);c.bezierCurveTo(nx-.08,1.1,nx-.2,.6,nx-.16,.35);c.lineTo(nx-.02,.32);c.bezierCurveTo(nx-.12,-.2,nx+.02,-.9,nx-.05,-2);}
    c.fill();
    // щетина
    if(F.stub){c.fillStyle=`rgba(70,58,62,${F.stub*.45})`;c.beginPath();c.ellipse(fx,.82,F.jaw*.78,.42,0,0,7);c.fill();}
    // блик на лысине
    if(F.bald){c.fillStyle='rgba(255,246,238,.28)';c.beginPath();c.ellipse(-.28+fx*.5,-.85,.32,.14,-.4,0,7);c.fill();}
    c.restore();
    headPath(c,F,t);c.lineWidth=lw*2;c.strokeStyle=OL;c.stroke();
    // волосы
    if(F.hair){const hc=F.hair;c.save();c.beginPath();c.moveTo(-F.w*1.03,.02);c.bezierCurveTo(-F.w*1.15,-1.0,-.4,-1.55,.25+fx*.3,-1.38);
      c.bezierCurveTo(F.w*.95,-1.3,F.w*1.15,-.6,F.w*1.0,-.02);c.bezierCurveTo(F.w*.9,-.45,F.w*.55,-.66,.25+hc.part*.2+fx,-.7);
      c.bezierCurveTo(-.2+fx,-.55,-.65,-.75,-F.w*.86,-.3);c.closePath();c.fillStyle=hc.col;c.fill();c.lineWidth=lw*2;c.strokeStyle=OL;c.stroke();
      c.strokeStyle=hc.sh;c.lineWidth=lw*1.4;c.beginPath();c.moveTo(-.55,-1.05);c.quadraticCurveTo(.1+fx*.3,-1.3,.7,-.95);c.stroke();c.beginPath();c.moveTo(-.4,-.85);c.quadraticCurveTo(.2,-1.05,.75,-.6);c.stroke();c.restore();}
    // глаза
    const E=F.eye;[-1,1].forEach(k=>{const far=(k*t>0)?1-.35*Math.abs(t):1+.05*Math.abs(t),ex=fx+k*E.sep*(k*t>0?.82:1.05),ey=E.y,ew=E.w*far,eh=E.h*(1-bl);
      if(bl<.85){c.save();c.beginPath();c.ellipse(ex,ey,ew,Math.max(.01,eh),0,0,7);c.fillStyle='#f4efe8';c.fill();c.clip();
        c.fillStyle=E.iris;c.beginPath();c.arc(ex+t*.07+(o.look||0)*.08,ey+.01,ew*.48,0,7);c.fill();c.fillStyle='#120e12';c.beginPath();c.arc(ex+t*.07+(o.look||0)*.08,ey+.01,ew*.24,0,7);c.fill();c.restore();}
      // веко-линия
      c.strokeStyle=OL;c.lineWidth=lw*2.2;c.beginPath();c.ellipse(ex,ey+(bl>.85?.02:0),ew*1.05,Math.max(.012,eh)*1.05,0,Math.PI*1.05,Math.PI*1.95);c.stroke();
      // брови
      const B=F.brow,bx=ex+k*.02,by=B.y-(br*.08)+(k*t>0?.01:0);c.save();c.translate(bx,by);c.rotate(k*B.ang+(br*-.1*k));c.fillStyle=B.col;c.beginPath();c.ellipse(0,0,B.w*far*.6,B.h,0,0,7);c.fill();c.restore();});
    // нос: линия по направлению поворота
    const N=F.nose,nx2=fx+.06;c.strokeStyle=OL;c.lineWidth=lw*1.6;c.beginPath();c.moveTo(nx2-.02,.1);c.quadraticCurveTo(nx2+N.w+t*.08,.1+N.len*.75,nx2+.02,.1+N.len);c.lineTo(nx2-N.w*.6,.1+N.len-.02);c.stroke();
    // рот: щель, открывается по слогам
    const M=F.mouth,my=M.y,mx=fx+.02,w2=M.w*(mo>.02?mw:1);
    if(mo>.02){c.beginPath();c.ellipse(mx,my+mo*.08,w2*.6,mo*.17+.02,0,0,7);c.fillStyle='#3a1a20';c.fill();c.lineWidth=lw*1.6;c.strokeStyle=OL;c.stroke();
      if(mw>.6&&mo>.4){c.fillStyle='#f2ece4';c.beginPath();c.ellipse(mx,my+mo*.02-.02,w2*.42,.035,0,0,7);c.fill();}}
    else{c.strokeStyle=OL;c.lineWidth=lw*1.8;c.beginPath();c.moveTo(mx-M.w*.6,my+.02);c.quadraticCurveTo(mx,my+.05+(o.smile||0)*.08,mx+M.w*.6,my-.02-M.smirk*.08-(o.smile||0)*.08);c.stroke();}
    if(F.lines){c.strokeStyle='rgba(60,40,45,.55)';c.lineWidth=lw*1.1;c.beginPath();c.moveTo(fx-.25,-.42);c.quadraticCurveTo(fx,-.47,fx+.25,-.42);c.stroke();
      c.beginPath();c.moveTo(fx+.32,.42);c.quadraticCurveTo(fx+.42,.56,fx+.38,.7);c.stroke();}
    c.restore();}
  return {hand,arm,head,POSE,mix,CH,ik};})();
