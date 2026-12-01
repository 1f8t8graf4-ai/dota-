"use strict";
/* Люди v10 (01.12, «Духless», проба под Династию). Один уровень на всего человека: мягкий объём без обводки,
   свет из сцены — ключевой (градиент + тень серпом с дальней стороны) и контровой (светлая кромка).
   FIG.back(c,x,y,h,o) — во весь рост со спины: x,y — точка между стоп на полу, h — рост в пикселях.
       o.walk — фаза шага 0..1 (нет — стоит), o.breath — дыхание 0..1, o.bag — сумка через плечо, o.drop — сумка соскальзывает 0..1.
   FIG.side(c,x,y,s,o) — по пояс в профиль лицом вправо: x,y — центр черепа, s — масштаб (1 = голова ~230 px).
       o.arm 0..1 — предплечье с ладонью вверх выходит вперёд, o.flick — «давай» (пальцы к себе), o.talk 0..1, o.brow 0..1, o.blink 0..1.
   Свет LT={L:[x,y] к ключевому свету, R:[x,y] к контровому, rc:цвет кромки, ra, ka, sa, fill:[цвет, доля]}. */
const FIG=(()=>{
  const hx=h=>{const n=parseInt(h.slice(1),16);return [n>>16,n>>8&255,n&255];};
  const hexm=(a,b,k)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('');};
  const ra=(h,a)=>{const [r,g,b]=hx(h);return `rgba(${r},${g},${b},${a})`;};
  // гладкий замкнутый контур через точки (Катмулл–Ром)
  function cr(pts,closed=true){const P=new Path2D(),n=pts.length,g=i=>closed?pts[(i%n+n)%n]:pts[Math.max(0,Math.min(n-1,i))];
    P.moveTo(pts[0][0],pts[0][1]);for(let i=0;i<(closed?n:n-1);i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);
      P.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
    if(closed)P.closePath();return P;}
  const bb=pts=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const p of pts){a=Math.min(a,p[0]);b=Math.min(b,p[1]);c=Math.max(c,p[0]);d=Math.max(d,p[1]);}return [a,b,c,d];};
  const sc=m=>{const t=new DOMMatrix();return t;};
  // одна часть тела: заливка, свет градиентом, тень серпом, контровая кромка. k — пикселей на единицу (для размытий)
  function part(c,pts,M,LT,k,o={}){const P=cr(pts),[x0,y0,x1,y1]=bb(pts),cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.max(x1-x0,y1-y0)/2+1,L=LT.L;
    c.save();c.fillStyle=M.b;c.fill(P);c.clip(P);
    const g=c.createLinearGradient(cx+L[0]*R,cy+L[1]*R,cx-L[0]*R,cy-L[1]*R);
    g.addColorStop(0,ra(M.h,(LT.ka??.55)*(o.ka??1)));g.addColorStop(.48,ra(M.b,0));g.addColorStop(1,ra(M.s,(LT.sa??.7)*(o.sa??1)));
    c.fillStyle=g;c.fillRect(x0-2,y0-2,x1-x0+4,y1-y0+4);
    const d=(o.d??.32)*R,C=new Path2D();C.addPath(P);C.addPath(P,new DOMMatrix().translate(L[0]*d,L[1]*d));
    c.filter=`blur(${Math.max(1,(o.sb??.12)*R*k).toFixed(1)}px)`;c.fillStyle=ra(M.s,(LT.sa??.7)*(o.sa??1));c.fill(C,'evenodd');c.filter='none';
    if(LT.fill){c.fillStyle=ra(LT.fill[0],LT.fill[1]);c.globalCompositeOperation='soft-light';c.fill(P);c.globalCompositeOperation='source-over';}
    if(LT.R&&o.rim!==false){const w=(o.rw??LT.rw??5)/1,Rp=new Path2D();Rp.addPath(P);Rp.addPath(P,new DOMMatrix().translate(-LT.R[0]*w,-LT.R[1]*w));
      c.filter=`blur(${Math.max(.6,1.1*k).toFixed(1)}px)`;c.globalAlpha=(LT.ra??.85)*(o.ra??1);c.fillStyle=LT.rc;c.fill(Rp,'evenodd');c.filter='none';c.globalAlpha=1;}
    c.restore();return P;}
  // мягкая полоска-складка (шов, тень под воротником) внутри уже нарисованной части
  function crease(c,pts,col,a,w,k,blur=1.4){c.save();c.lineCap='round';c.lineJoin='round';c.strokeStyle=ra(col,a);c.lineWidth=w;c.filter=`blur(${(blur*k).toFixed(1)}px)`;c.stroke(cr(pts,false));c.restore();}
  const rot=(p,o,a)=>{const s=Math.sin(a),q=Math.cos(a),x=p[0]-o[0],y=p[1]-o[1];return [o[0]+x*q-y*s,o[1]+x*s+y*q];};
  const add=(p,dx,dy)=>[p[0]+dx,p[1]+dy];

  const CAST={
    max:{suit:{b:'#2a2f3a',s:'#11141b',h:'#56607a'},shirt:{b:'#e6e2da',s:'#9aa0aa',h:'#ffffff'},skin:{b:'#c4927a',s:'#7a4f45',h:'#f0c4a8'},
         hair:{b:'#2b211c',s:'#120d0b',h:'#5d4a3e'},shoe:{b:'#16171a',s:'#060607',h:'#4a4e57'},bag:{b:'#18191d',s:'#07080a',h:'#4b4f5a'}},
    misha:{shirt:{b:'#e9e6df',s:'#8f96a3',h:'#ffffff'},skin:{b:'#cf9b80',s:'#80503f',h:'#f6caa9'},lip:'#9c5a52',eye:'#1c1412',brow:'#3a2a22',
           suit:{b:'#2b2a2e',s:'#121114',h:'#5a5860'}}
  };

  /* ================= СО СПИНЫ, ВО ВЕСЬ РОСТ ================= */
  // единицы: рост 1000, пол y=0, ось x вправо (как видит камера)
  function back(c,X,Y,h,o={}){const C=CAST[o.who||'max'],LT=o.LT,k=h/1000;
    const ph=o.walk,wk=ph!==undefined,TA=Math.PI*2,br=Math.sin((o.breath||0)*TA);
    const bob=wk?-6*Math.cos(ph*TA*2):-2*br,sway=wk?7*Math.sin(ph*TA):0,tilt=wk?.025*Math.sin(ph*TA):0;
    c.save();c.translate(X,Y);c.scale(k,k);
    // тень на полу
    c.save();c.filter=`blur(${(10*k).toFixed(1)}px)`;c.fillStyle=`rgba(0,0,0,${o.shadowA??.45})`;c.beginPath();c.ellipse(0,4,135,24,0,0,TA);c.fill();c.restore();
    // ноги: стопа в переносе поднимает пятку и показывает подошву
    const leg=(sd)=>{const u=wk?((ph+(sd<0?0:.5))%1):0,sw=wk&&u>.5?Math.sin((u-.5)*2*Math.PI):0,lift=sw*42,inX=sw*10;
      const hipX=sd*48+sway,ankX=sd*36+sway*.3-sd*inX,ankY=-46-lift;
      const pts=[[hipX-sd*44,-470+bob],[hipX+sd*36,-470+bob],[sd*80+sway*.6,-300+bob*.6],[ankX+sd*26,ankY-10],[ankX+sd*24,ankY+4],[ankX-sd*22,ankY+4],[ankX-sd*24,ankY-12],[sd*14+sway*.5,-300+bob*.6],[sd*6+sway,-430+bob]];
      part(c,pts,C.suit,LT,k,{d:.22,ka:.8});
      crease(c,[[sd*30+sway,-420+bob],[sd*40+sway*.6,-300],[ankX+sd*4,ankY-30]],C.suit.s,.35,7,k,2.4);
      // ботинок со спины: пятка, при подъёме видна подошва
      const sy=-lift*.9,tiltS=sw*.5;
      c.save();c.translate(ankX,sy);c.rotate(sd*tiltS*.12);
      part(c,[[-28,-46],[28,-46],[31,-14],[27,0],[0,4],[-27,0],[-31,-14]],C.shoe,LT,k,{d:.25});
      if(sw>.05){c.fillStyle=`rgba(120,110,100,${.5*sw})`;c.beginPath();c.ellipse(0,-2,27,6+10*sw,0,0,Math.PI);c.fill();}
      c.restore();};
    // дальняя по шагу нога рисуется первой
    if(!wk||Math.sin(ph*TA)>0){leg(1);leg(-1);}else{leg(-1);leg(1);}
    c.save();c.translate(0,bob);c.rotate(tilt);
    // пиджак: плечи, спина, полы, шлица
    const J=[[-30,-846],[-70,-832],[-112,-806],[-122,-770],[-116,-690],[-104,-600],[-98,-540],[-106,-470],[-104,-438],[0,-430],[104,-438],[106,-470],[98,-540],[104,-600],[116,-690],[122,-770],[112,-806],[70,-832],[30,-846]];
    part(c,J,C.suit,LT,k,{d:.16,ka:.7});
    crease(c,[[0,-842],[0,-700],[0,-520]],C.suit.s,.45,5,k,1.6);
    crease(c,[[0,-520],[2,-438]],'#05060a',.7,6,k,.8);
    crease(c,[[-92,-760],[-58,-700],[-60,-600]],C.suit.s,.3,10,k,4);crease(c,[[92,-760],[58,-700],[60,-600]],C.suit.s,.3,10,k,4);
    // сумка через плечо: ремень наискосок, сумка у правого бедра
    if(o.bag){const dr=o.drop||0,bs=wk?Math.sin(ph*TA*2)*6:0;
      if(dr<.35){c.save();c.globalAlpha=1-dr/.35;crease(c,[[-78,-820],[-10,-700],[70,-560],[112,-500]],C.bag.s,.95,20,k,.5);crease(c,[[-78,-820],[-10,-700],[70,-560],[112,-500]],C.bag.h,.25,4,k,1);c.restore();}
      const bx=lp(124,150,dr)+bs,by=lp(-470,-50,E.inQ(dr));
      c.save();c.translate(bx,by);c.rotate(lp(.08,0,dr));
      part(c,[[-46,-58],[40,-62],[66,-40],[70,30],[50,58],[-40,60],[-66,36],[-64,-36]],C.bag,LT,k,{d:.24});
      crease(c,[[-40,-40],[0,-46],[46,-42]],C.bag.h,.25,4,k,1.2);c.restore();}
    // руки: качаются в противофазе ногам
    const arm=(sd)=>{const s=wk?Math.sin(ph*TA)*sd:0,sh=[sd*112,-806],el=[sd*130,-612+s*6],wr=[sd*(124+s*4),-472+s*14];
      const pts=[[sh[0]-sd*44,sh[1]+6],[sh[0]+sd*8,sh[1]-2],[sh[0]+sd*20,sh[1]+40],[el[0]+sd*22,el[1]],[wr[0]+sd*20,wr[1]],[wr[0]-sd*20,wr[1]+2],[el[0]-sd*24,el[1]+6],[sh[0]-sd*30,sh[1]+90]];
      part(c,pts,C.suit,LT,k,{d:.25,ka:.85});
      crease(c,[[el[0]-sd*14,el[1]-20],[el[0]-sd*4,el[1]+20]],C.suit.s,.4,5,k,1.6);
      part(c,[[wr[0]-sd*19,wr[1]-4],[wr[0]+sd*19,wr[1]-6],[wr[0]+sd*18,wr[1]+6],[wr[0]-sd*18,wr[1]+8]],C.shirt,LT,k,{d:.2,rim:false});
      part(c,[[wr[0]-sd*17,wr[1]+6],[wr[0]+sd*17,wr[1]+4],[wr[0]+sd*20,wr[1]+50],[wr[0]+sd*12,wr[1]+86],[wr[0]-sd*2,wr[1]+94],[wr[0]-sd*16,wr[1]+76],[wr[0]-sd*21,wr[1]+40]],C.skin,LT,k,{d:.28});
      crease(c,[[wr[0]-sd*6,wr[1]+56],[wr[0]-sd*3,wr[1]+84]],C.skin.s,.35,3,k,1);};
    arm(-1);arm(1);
    // шея, воротник рубашки, воротник пиджака
    part(c,[[-26,-892],[26,-892],[30,-842],[-30,-842]],C.skin,LT,k,{d:.3});
    part(c,[[-34,-858],[34,-858],[38,-838],[-38,-838]],C.shirt,LT,k,{d:.25});
    part(c,[[-40,-846],[40,-846],[46,-826],[-46,-826]],C.suit,LT,k,{d:.2,ka:1});
    // голова: затылок, уши, волосы
    const hb=(wk?2*Math.cos(ph*TA*2):0)+(o.bow||0)*15;c.save();c.translate(0,hb);
    for(const sd of [-1,1])part(c,[[sd*44,-936],[sd*56,-940],[sd*60,-918],[sd*54,-896],[sd*44,-902]],C.skin,LT,k,{d:.3});
    part(c,[[0,-1000],[42,-990],[54,-950],[50,-904],[30,-884],[0,-880],[-30,-884],[-50,-904],[-54,-950],[-42,-990]],C.hair,LT,k,{d:.22,ka:.9});
    crease(c,[[-34,-896],[0,-888],[34,-896]],C.skin.b,.35,5,k,1.5);
    c.restore();c.restore();c.restore();}

  /* ================= В ПРОФИЛЬ, ПО ПОЯС ================= */
  // единицы: макушка y=0, подбородок y=220 (голова H=220), лицом вправо; плечо ~300, локоть ~630 (на поясе)
  function side(c,X,Y,s,o={}){const C=CAST[o.who||'misha'],LT=o.LT,k=s;
    const TA=Math.PI*2,talk=o.talk||0,brow=o.brow||0,blink=o.blink||0,arm=o.arm||0,fl=o.flick||0,nod=o.nod||0,tk=talk*8;
    c.save();c.translate(X,Y);c.scale(s,s);
    // туловище в профиль: грудь вперёд, спина назад, уходит за низ кадра
    const T=[[-58,222],[-92,250],[-126,296],[-150,370],[-160,520],[-156,700],[-148,900],[96,900],[100,700],[96,540],[90,420],[78,330],[46,284]];
    part(c,T,C.shirt,LT,k,{d:.16,ka:.75});
    crease(c,[[-110,330],[-130,460],[-136,640]],C.shirt.s,.22,22,k,7);
    crease(c,[[60,420],[70,520],[64,640]],C.shirt.s,.18,18,k,7);
    // плечо и рука
    const a=E.ioC(arm),sh=[-58,326],el=[lp(-50,-26,a),lp(650,628,a)],wr=[lp(-36,232,a),lp(900,598,a)];
    if(arm<=0){part(c,[[-112,300],[-6,300],[8,420],[-4,650],[-20,900],[-110,900],[-118,650],[-128,420]],C.shirt,LT,k,{d:.2,ka:.8});
      crease(c,[[-60,560],[-50,700]],C.shirt.s,.3,8,k,3);}
    // шея наклонена вперёд, голова над грудью
    c.save();c.translate(0,0);c.rotate(nod*.05);
    part(c,[[-60,178],[46,214],[44,252],[36,296],[-60,288],[-74,236]],C.skin,LT,k,{d:.3});
    crease(c,[[46,236],[48,250],[44,262]],C.skin.s,.35,4,k,1.4);
    // воротник: стойка вокруг шеи, уголок вперёд-вниз
    part(c,[[-84,262],[-30,276],[42,286],[54,280],[74,336],[42,314],[-12,302],[-86,290]],C.shirt,LT,k,{d:.25});
    crease(c,[[44,288],[60,326]],C.shirt.s,.45,4,k,1);
    // голова (лысая): череп и лицо одной формой
    const Hd=[[-10,0],[44,8],[74,34],[90,64],[96,92],[91,101],[101,121],[117,148],[111,156],[100,158],[103,170],[106,174],[99,180+tk*.4],[103,187+tk],[95,197+tk],[100,210+tk*.8],[88,222+tk*.6],[54,226+tk*.4],[16,200],[-6,176],[-62,186],[-90,140],[-98,84],[-80,32],[-48,6]];
    part(c,Hd,C.skin,LT,k,{d:.18,ka:.8,sb:.07});
    // рот
    if(talk>.05){c.save();c.fillStyle='#2a1312';c.beginPath();c.moveTo(106,179);c.quadraticCurveTo(96,180+tk*.5,90,178);c.quadraticCurveTo(97,184+tk,104,185+tk*.9);c.closePath();c.fill();
      c.fillStyle='rgba(240,236,228,.92)';c.beginPath();c.moveTo(104,179.5);c.lineTo(95,180);c.lineTo(95.5,182);c.lineTo(104,181.5);c.closePath();c.fill();c.restore();}
    else crease(c,[[105,179],[96,179],[90,177]],'#4a2420',.75,2.6,k,.4);
    crease(c,[[103,172],[106,175]],C.lip,.5,3,k,.6);
    // ноздря, носогубная складка, скула, подбородок
    crease(c,[[104,151],[109,154],[103,157]],'#4a2722',.7,2.6,k,.5);
    crease(c,[[96,150],[88,166],[88,180]],C.skin.s,.32,4,k,1.6);
    crease(c,[[40,120],[66,138],[76,156]],C.skin.s,.16,16,k,6);
    // глаз — клин чуть позади переносицы
    const ey=106,bl=blink;c.save();
    c.fillStyle='rgba(250,246,240,.92)';c.beginPath();c.moveTo(72,ey);c.quadraticCurveTo(80,ey-6+bl*5,88,ey-1);c.quadraticCurveTo(80,ey+4,72,ey);c.fill();
    if(bl<.8){c.fillStyle=C.eye;c.beginPath();c.ellipse(84,ey-.5,3.8,4.4*(1-bl),0,0,TA);c.fill();c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(85.5,ey-2,1.1,0,TA);c.fill();}
    c.strokeStyle='#3a2520';c.lineWidth=2.8;c.lineCap='round';c.beginPath();c.moveTo(71,ey);c.quadraticCurveTo(80,ey-7+bl*6,89,ey-1.5);c.stroke();
    c.strokeStyle=ra(C.skin.s,.5);c.lineWidth=2.2;c.beginPath();c.moveTo(73,ey-9+bl*4);c.quadraticCurveTo(81,ey-12+bl*4,89,ey-7+bl*2);c.stroke();c.restore();
    crease(c,[[64,86-brow*6],[80,82-brow*9],[95,88-brow*6]],C.brow,.85,6.5,k,.8);
    // ухо — между линией бровей и низом носа
    part(c,[[-2,94],[6,106],[8,132],[2,154],[-12,160],[-24,148],[-28,116],[-18,96]],C.skin,LT,k,{d:.3});
    crease(c,[[-6,108],[-2,128],[-8,146]],C.skin.s,.55,4,k,1);
    // блик на лысине
    c.save();c.globalCompositeOperation='screen';const hg=c.createRadialGradient(34,30,4,34,30,80);hg.addColorStop(0,ra(LT.hot||'#ffe7cc',.32));hg.addColorStop(1,ra(LT.hot||'#ffe7cc',0));c.fillStyle=hg;c.beginPath();c.ellipse(34,32,72,32,-.25,0,TA);c.fill();c.restore();
    c.restore();
    // рука с ладонью вверх: плечо → локоть на поясе → предплечье вперёд
    if(arm>0){const ux=wr[0]-el[0],uy=wr[1]-el[1],ul=Math.hypot(ux,uy)||1,nx=-uy/ul,ny=ux/ul;
      part(c,[[-112,300],[-4,300],[10,420],[el[0]+30,el[1]-26],[el[0]+28,el[1]+28],[el[0]-36,el[1]+30],[-118,600],[-128,420]],C.shirt,LT,k,{d:.2,ka:.8});
      part(c,[[el[0]-30,el[1]-30],[el[0]+20,el[1]-36],[wr[0]-nx*27,wr[1]-ny*27],[wr[0]+nx*29,wr[1]+ny*29],[el[0]+10,el[1]+34],[el[0]-34,el[1]+26]],C.shirt,LT,k,{d:.18,ka:.85});
      crease(c,[[el[0]+6,el[1]-20],[el[0]+40,el[1]+6]],C.shirt.s,.4,7,k,2.2);
      const ang=Math.atan2(uy,ux);c.save();c.translate(wr[0],wr[1]);c.rotate(ang);c.scale(1.45,1.45);
      part(c,[[-4,-20],[10,-21],[10,20],[-4,21]],C.shirt,LT,k*1.45,{d:.2,rim:false});
      const fa=-fl*.6,K=[62,-4],F=p=>p[0]>56?rot(p,K,fa):p;
      part(c,[[8,-17],[30,-19],[54,-15],[80,-13],[100,-8],[109,-2],[107,7],[92,12],[60,16],[30,18],[8,17]].map(F),C.skin,LT,k*1.45,{d:.24});
      part(c,[[22,-17],[36,-36],[48,-46],[56,-43],[48,-30],[40,-17]],C.skin,LT,k*1.45,{d:.3});
      crease(c,[[60,-10],[84,-8]].map(F),C.skin.s,.4,2.6,k*1.45,.7);crease(c,[[28,-4],[54,-3]],C.skin.s,.25,3.4,k*1.45,1.1);
      c.restore();}
    c.restore();}

  return {back,side,part,crease,cr,CAST};
})();
