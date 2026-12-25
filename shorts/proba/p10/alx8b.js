/* «Александр» v8.1 — бюсты крупным планом заново, как у Династии (генералы, Дарий, солдаты 0:26, наследники, Цезарь, статуя).
   bust8(c,x,y,s,t,o) — те же координаты и поля, что у bust5: центр головы (x,y), s — высота головы, o — костюм и чувство.
   Плоские цвета, без «пластика»: крупные миндальные глаза с белком, толстое верхнее веко, густые брови, нос — тенью, румянец;
   шлем облегает голову, макушка загнута вперёд (как у них), ряд точек по краю; у Дария — высокая золотая корона с зубцами;
   страх — брови домиком, зрачки меньше, капля пота, рот открыт; статуя — мрамор с тенью, глаза без зрачков, не выжжена. */
function b8pt(x,y,s,yaw,tilt){const ct=Math.cos(tilt),st=Math.sin(tilt);return (a,b,z=1)=>{const ax=a+yaw*.16*z;const X=ax*s,Y=b*s;return [x+X*ct-Y*st,y+X*st+Y*ct];};}
function b8path(c,P,pts,close=true){c.beginPath();pts.forEach((q,i)=>{const p=P(q[0],q[1],q[2]??1);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);});if(close)c.closePath();}
function b8curve(c,P,pts,close=true){const q=pts.map(p=>P(p[0],p[1],p[2]??1));c.beginPath();b8cr(c,q,close);if(close)c.closePath();}
function b8cr(c,q,close){const n=q.length,g=i=>q[close?((i%n)+n)%n:Math.max(0,Math.min(n-1,i))];c.moveTo(q[0][0],q[0][1]);
  for(let i=0;i<(close?n:n-1);i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}}
function bust8(c,x,y,s,t,o={}){c.save();
  const br=Math.sin(t*1.9+(o.ph||0))*s*.006,yaw=cl(o.yaw||0,-.6,.6),tilt=o.tilt||0,YE=Math.max(2.05,o.yEnd||0);y+=br;
  const M=!!o.marble,stone=o.stone||'#cfd3da';
  let sk=M?stone:(o.skin||'#d6a07a');if(!M&&o.pale)sk=mixh(sk,'#b8c2cf',o.pale*.5);if(!M&&o.frost)sk=mixh(sk,'#b0c2dc',o.frost*.3);
  const skD=M?mixh(stone,'#5a5e6a',.35):mixh(sk,'#6a2a20',.28),skL=M?mixh(stone,'#ffffff',.35):mixh(sk,'#fff0dc',.15);
  const fear=o.fear||0,worry=Math.max(0,o.worry||0),shock=Math.max(o.shock||0,fear*.6),stern=o.stern||0;
  const lx=(o.look||[0,0])[0],ly=(o.look||[0,0])[1];
  const PB=b8pt(x,y,s,yaw*.35,0),P=b8pt(x,y,s,yaw,tilt);
  const bodyC=M?stone:(o.body==='cuir'?(o.cuir||'#c9963e'):o.body==='robe'?(o.robe||'#5a2a7a'):o.body==='toga'?(o.toga||'#efe8dc'):(o.lino||o.tun||'#efe6d4'));
  const ln=Math.max(1,s*.012),ink=M?'#6a6e7a':'#2a1610';
  // ---- длинные волосы сзади (перс) ----
  const hair=M?mixh(stone,'#8a8e98',.25):(o.hair||'#2a1a12');
  if(o.hairStyle==='persian'&&!M){c.fillStyle=hair;b8curve(c,P,[[-.42,-.1],[-.48,.3],[-.5,.75],[-.32,.9],[.32,.9],[.5,.75],[.48,.3],[.42,-.1],[0,-.35]]);c.fill();}
  // ---- плащ за плечами ----
  if(o.cloak&&!M){c.fillStyle=mixh(o.cloak,'#000000',.22);b8path(c,PB,[[-1.3,1.0],[-1.0,.72],[1.0,.72],[1.3,1.0],[1.4,YE+.1],[-1.4,YE+.1]]);c.fill();}
  // ---- тело ----
  const body=[[-.22,.5],[-.3,.66],[-.75,.8],[-1.02,.98],[-1.16,1.3],[-1.22,YE+.1],[1.22,YE+.1],[1.16,1.3],[1.02,.98],[.75,.8],[.3,.66],[.22,.5]];
  c.fillStyle=bodyC;b8curve(c,PB,body,true);c.fill();
  c.save();b8curve(c,PB,body,true);c.clip();
  // свет по телу: тень на дальней от солнца стороне
  {const sd=(LT&&LT.x>0)?-1:1,a=PB(sd*1.3,1.4),b=PB(-sd*.2,1.0);c.fillStyle=LG(c,a[0],a[1],b[0],b[1],[[0,rgba(M?'#3a3e4a':'#1a0a14',.32)],[1,'rgba(0,0,0,0)']]);c.fillRect(-4*W,-4*H,9*W,9*H);}
  if(!M&&o.scale){for(let r=0;r<12;r++)for(let i=-12;i<=12;i++){const p=PB(i*.11+(r%2)*.055,.95+r*.1);c.fillStyle=mixh(bodyC,'#000000',.18);c.beginPath();c.arc(p[0],p[1],s*.05,0,Math.PI);c.fill();c.fillStyle=mixh(bodyC,'#ffffff',.08);c.beginPath();c.arc(p[0],p[1]-s*.01,s*.042,Math.PI*.15,Math.PI*.85);c.fill();}}
  if(!M&&o.body==='lino'){c.fillStyle=o.trim||o.tun||'#b81e2a';b8curve(c,PB,[[-1.25,1.55],[0,1.62],[1.25,1.55],[1.25,1.68],[0,1.75],[-1.25,1.68]]);c.fill();
    c.fillStyle=o.tun||'#b81e2a';b8curve(c,PB,[[-1.25,.95],[-.9,.8],[-.7,1.2],[-1.25,1.4]]);c.fill();b8curve(c,PB,[[1.25,.95],[.9,.8],[.7,1.2],[1.25,1.4]]);c.fill();}
  if(!M&&o.body==='robe'){c.fillStyle=o.trim||'#d6a43a';b8path(c,PB,[[-.1,.68],[.1,.68],[.13,YE+.1],[-.13,YE+.1]]);c.fill();
    c.fillStyle=mixh(o.trim||'#d6a43a','#000000',.25);for(let i=0;i<6;i++){const p=PB(0,.9+i*.3);c.beginPath();c.arc(p[0],p[1],s*.035,0,TAU);c.fill();}
    c.strokeStyle=mixh(bodyC,'#000000',.25);c.lineWidth=s*.02;for(const sd of [-1,1]){c.beginPath();const a=PB(sd*.45,.95),b=PB(sd*.75,YE);c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}}
  if(o.body==='toga'||M){c.strokeStyle=rgba(M?'#5a5e6a':'#8a7a60',.3);c.lineWidth=s*.022;for(let i=0;i<5;i++){c.beginPath();const a=PB(-.95+i*.11,.86),b=PB(.55,1.95),m=PB(-.1+i*.05,1.35);c.moveTo(a[0],a[1]);c.quadraticCurveTo(m[0],m[1],b[0],b[1]);c.stroke();}}
  if(o.cloak&&!M){const L=o.cloakLeft?1:-1;c.fillStyle=o.cloak;b8curve(c,PB,[[L*1.25,.95],[L*.85,.78],[L*.4,.75],[L*.25,.95],[L*.55,1.5],[L*1.25,1.9]]);c.fill();
    c.fillStyle='#d6a43a';const fb=PB(L*.42,.86);c.beginPath();c.arc(fb[0],fb[1],s*.05,0,TAU);c.fill();}
  // вырез
  if(!M){c.fillStyle=skD;b8curve(c,PB,[[-.24,.62],[0,.84],[.24,.62],[0,.66]]);c.fill();c.fillStyle=sk;b8curve(c,PB,[[-.22,.6],[0,.8],[.22,.6],[0,.62]]);c.fill();}
  c.restore();
  if(!M&&o.body==='robe'){c.strokeStyle='#d6a43a';c.lineWidth=s*.035;c.beginPath();const a=PB(-.26,.66),b=PB(0,.82),e=PB(.26,.66);c.moveTo(a[0],a[1]);c.quadraticCurveTo(b[0],b[1]+s*.04,e[0],e[1]);c.stroke();}
  // ---- шея ----
  c.fillStyle=sk;b8path(c,P,[[-.19,.25,.5],[.19,.25,.5],[.22,.66,.3],[-.22,.66,.3]]);c.fill();
  c.fillStyle=rgba(skD,.85);b8curve(c,P,[[-.2,.36,.5],[0,.52,.5],[.2,.36,.5],[.21,.5,.4],[0,.62,.4],[-.21,.5,.4]]);c.fill();
  // ---- уши ----
  for(const sd of [-1,1]){const vis=1-Math.max(0,sd*yaw)*1.3;if(vis<.2)continue;c.fillStyle=skD;const e=P(sd*.385,.04,.2);c.beginPath();c.ellipse(e[0],e[1],s*.055*vis,s*.09,0,0,TAU);c.fill();c.fillStyle=sk;c.beginPath();c.ellipse(e[0]+sd*s*.005,e[1],s*.035*vis,s*.065,0,0,TAU);c.fill();}
  // ---- лицо ----
  const face=[[0,-.5],[.28,-.46],[.39,-.25],[.4,.02],[.37,.22],[.29,.38],[.15,.48],[0,.51],[-.15,.48],[-.29,.38],[-.37,.22],[-.4,.02],[-.39,-.25],[-.28,-.46]];
  c.fillStyle=sk;b8curve(c,P,face);c.fill();
  c.save();b8curve(c,P,face);c.clip();
  {const sd=(LT&&LT.x>0)?-1:1;c.fillStyle=rgba(skD,M?.55:.38);b8curve(c,P,[[sd*.45,-.6],[sd*.2,-.5],[sd*.27,-.1],[sd*.25,.2],[sd*.12,.55],[sd*.5,.6]]);c.fill();}
  if(!M){c.fillStyle=rgba('#e0605a',.22);for(const sd of [-1,1]){const p=P(sd*.22,.17);c.beginPath();c.ellipse(p[0],p[1],s*.075,s*.05,0,0,TAU);c.fill();}}
  if(M){c.fillStyle=rgba(skL,.5);b8curve(c,P,[[-.15,-.42],[.12,-.44],[.08,-.2],[-.12,-.18]]);c.fill();}
  c.restore();
  // ---- борода ----
  const beard=M?null:o.beard;
  if(beard){const pers=o.beardStyle==='persian';c.fillStyle=beard;
    if(pers)b8curve(c,P,[[-.4,.02],[-.38,.32],[-.3,.62],[-.15,.86],[0,.92],[.15,.86],[.3,.62],[.38,.32],[.4,.02],[.32,.18],[.18,.3],[.09,.27],[0,.28],[-.09,.27],[-.18,.3],[-.32,.18]]);
    else b8curve(c,P,[[-.4,0],[-.37,.25],[-.28,.42],[-.13,.53],[0,.56],[.13,.53],[.28,.42],[.37,.25],[.4,0],[.33,.16],[.2,.27],[.1,.25],[0,.27],[-.1,.25],[-.2,.27],[-.33,.16]]);
    c.fill();c.strokeStyle=mixh(beard,'#000000',.4);c.lineWidth=ln;c.lineCap='round';
    for(let i=0;i<(pers?14:9);i++){const u=i/((pers?14:9)-1)-.5,a=P(u*.6,pers?.38:.33),b=P(u*.55,pers?.8:.48);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(a[0]+s*.02,(a[1]+b[1])/2,b[0],b[1]);c.stroke();}
    if(o.frost){c.fillStyle='rgba(240,246,255,.8)';for(let i=0;i<10;i++){const p=P((H1(i*3.3)-.5)*.6,.3+H1(i*5.1)*.2);c.beginPath();c.arc(p[0],p[1],s*.012,0,TAU);c.fill();}}}
  // ---- рот ----
  {const mo=Math.max(o.mouth||0,o.talk||0,fear*.25),g=o.gasp||0,m=P(lx*.03,.32,.8),w=s*(.11-.03*g),h=s*(.012+.07*mo+.05*g);
    if(beard){c.fillStyle=beard;c.beginPath();c.ellipse(m[0],m[1]-s*.035,w*1.35,s*.04,0,0,TAU);c.fill();}
    if(h>s*.02){c.fillStyle='#3a0e10';c.beginPath();c.ellipse(m[0],m[1]+h*.3,w,h,0,0,TAU);c.fill();c.fillStyle='#f4ece2';c.beginPath();c.ellipse(m[0],m[1]+h*.3-h*.55,w*.7,Math.max(1,h*.28),0,0,Math.PI);c.fill();}
    else{c.strokeStyle=M?'#7a7e88':'#6a2a22';c.lineWidth=s*.014;c.lineCap='round';const dn=(worry*.5+(o.sad?.6:0)-stern*.2)*s*.02;c.beginPath();c.moveTo(m[0]-w,m[1]+dn);c.quadraticCurveTo(m[0],m[1]-dn*.6,m[0]+w,m[1]+dn);c.stroke();
      if(!beard&&!M){c.fillStyle=rgba(skD,.6);c.beginPath();c.ellipse(m[0],m[1]+s*.04,w*.5,s*.012,0,0,TAU);c.fill();}}}
  // ---- нос ----
  {const n0=P(.0,-.05,.9),n1=P(.035,.17,1.2),sd=yaw>=0?1:-1;c.fillStyle=rgba(skD,.85);c.beginPath();c.moveTo(n0[0],n0[1]);c.quadraticCurveTo(n1[0]-sd*s*.06,n1[1]-s*.04,n1[0]-sd*s*.045,n1[1]);c.lineTo(n1[0]+sd*s*.04,n1[1]+s*.01);c.quadraticCurveTo(n1[0]-sd*s*.01,n1[1]-s*.07,n0[0]+sd*s*.01,n0[1]);c.fill();
    c.fillStyle=rgba(ink,.55);for(const q of [-1,1]){c.beginPath();c.ellipse(n1[0]+q*s*.03,n1[1]+s*.005,s*.014,s*.008,0,0,TAU);c.fill();}}
  // ---- глаза и брови ----
  const blink=cl(o.blink||0,0,1),wide=1+.32*fear+.15*shock,ew=s*.075,eh=s*.045*wide;
  for(const sd of [-1,1]){const far=Math.max(0,-sd*yaw),sq=1-far*.5,e=P(sd*.155,-.02,1),w=ew*sq,h=eh*(1-blink*.92);
    if(M){c.fillStyle=mixh(stone,'#ffffff',.2);c.beginPath();c.ellipse(e[0],e[1],w,Math.max(1,h),0,0,TAU);c.fill();c.strokeStyle='#6a6e7a';c.lineWidth=s*.012;c.beginPath();c.ellipse(e[0],e[1],w,Math.max(1,h),0,Math.PI*1.05,Math.PI*1.95);c.stroke();c.fillStyle=rgba('#6a6e7a',.35);c.beginPath();c.arc(e[0],e[1]+h*.1,w*.18,0,TAU);c.fill();}
    else{
      c.save();c.beginPath();c.moveTo(e[0]-w,e[1]);c.quadraticCurveTo(e[0]-w*.2,e[1]-h*1.7,e[0]+w,e[1]-h*.15);c.quadraticCurveTo(e[0]+w*.2,e[1]+h*1.25,e[0]-w,e[1]);c.closePath();
      c.fillStyle='#f6f0e6';c.fill();c.clip();
      if(h>1.5){const ir=s*.034*(1-.0*fear),px=e[0]+lx*w*.45,py=e[1]+ly*h*.4+h*.05;c.fillStyle=o.eyeC||'#4a2c18';c.beginPath();c.arc(px,py,ir,0,TAU);c.fill();
        c.fillStyle='#0c0604';c.beginPath();c.arc(px,py,ir*(.5-.18*fear),0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(px+ir*.35,py-ir*.35,ir*.28,0,TAU);c.fill();}
      c.restore();
      // верхнее веко — толстая тёмная линия; при моргании опускается
      c.strokeStyle=ink;c.lineWidth=s*.022;c.lineCap='round';c.beginPath();const ty=e[1]-h*1.7*(1-blink)+blink*h*.0;c.moveTo(e[0]-w*1.05,e[1]+s*.003);c.quadraticCurveTo(e[0]-w*.2,lp(e[1]-eh*1.7,e[1]+eh*.2,blink),e[0]+w*1.08,e[1]-h*.2);c.stroke();
      c.strokeStyle=rgba(skD,.9);c.lineWidth=s*.008;c.beginPath();c.moveTo(e[0]-w*.6,e[1]+h*.85+s*.012);c.quadraticCurveTo(e[0],e[1]+h*1.05+s*.014,e[0]+w*.7,e[1]+h*.7+s*.01);c.stroke();}
    // бровь: страх — внутренний край вверх, суровость — вниз
    const bin=-.13-.06*worry-.05*shock+.04*stern,bout=-.12+.02*worry-.02*shock,bi=P(sd*.07,bin-.0,1),bo=P(sd*.25,bout-.02,1),bm=P(sd*.16,(bin+bout)/2-.035,1);
    c.fillStyle=M?'#8a8e98':(o.frost?'#f0f4fa':mixh(hair,'#000000',.15));c.beginPath();c.moveTo(bi[0],bi[1]+s*.012);c.quadraticCurveTo(bm[0],bm[1]-s*.004,bo[0],bo[1]);c.quadraticCurveTo(bm[0],bm[1]+s*.04,bi[0],bi[1]+s*.04);c.closePath();c.fill();}
  // морщины тревоги, пот, слеза
  if(!M&&worry>.5){c.strokeStyle=rgba(skD,.7*(worry-.5)*2);c.lineWidth=s*.008;for(const dy of [-.27,-.31]){c.beginPath();const a=P(-.1,dy),b=P(.1,dy),m=P(0,dy-.015);c.moveTo(a[0],a[1]);c.quadraticCurveTo(m[0],m[1],b[0],b[1]);c.stroke();}}
  if(!M&&fear>.3){const ph=(t*.7+(o.ph||0))%1,p=P(.27,-.3+ph*.35);c.fillStyle='rgba(230,245,255,.9)';c.beginPath();c.moveTo(p[0],p[1]-s*.035);c.quadraticCurveTo(p[0]+s*.025,p[1]+s*.005,p[0],p[1]+s*.02);c.quadraticCurveTo(p[0]-s*.025,p[1]+s*.005,p[0],p[1]-s*.035);c.fill();}
  if(!M&&(o.tear||o.wet)){const sd=o.tearSide||-1,a=P(sd*.15,.03),tv=o.tear??.6;c.strokeStyle='rgba(200,230,255,.75)';c.lineWidth=s*.014;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(a[0]+sd*s*.01,a[1]+s*.28*tv);c.stroke();c.fillStyle='rgba(220,240,255,.9)';c.beginPath();c.arc(a[0]+sd*s*.01,a[1]+s*.28*tv,s*.02,0,TAU);c.fill();}
  // ---- волосы / шлем / корона ----
  if(o.crown){const g='#e3b23c',gD='#a8761c';c.fillStyle=hair;b8curve(c,P,[[-.42,-.05],[-.4,-.3],[-.25,-.45],[.25,-.45],[.4,-.3],[.42,-.05],[.33,-.18],[.0,-.22],[-.33,-.18]]);c.fill();
    const top=-1.12,pts=[[-.36,-.2],[-.4,top+.1]];for(let i=0;i<=8;i++){const u=-.4+i*.1;pts.push([u,i%2?top:top+.12]);}pts.push([.4,top+.1],[.36,-.2]);
    c.fillStyle=g;b8path(c,P,pts);c.fill();c.fillStyle=gD;b8path(c,P,[[(LT&&LT.x>0)?-.36:.2,-.2],[(LT&&LT.x>0)?-.4:.24,top+.12],[(LT&&LT.x>0)?-.24:.4,top+.12],[(LT&&LT.x>0)?-.22:.36,-.2]]);c.globalAlpha=.35;c.fill();c.globalAlpha=1;
    c.fillStyle='#5a1e5a';b8path(c,P,[[-.37,-.38],[.37,-.38],[.36,-.27],[-.36,-.27]]);c.fill();c.fillStyle='#f4ecd8';for(let i=0;i<7;i++){const p=P(-.3+i*.1,-.325);c.beginPath();c.arc(p[0],p[1],s*.02,0,TAU);c.fill();}}
  else if(o.helm&&!M){const hc=o.helmC||'#c08a3a',hD=mixh(hc,'#3a2008',.35),hL=mixh(hc,'#fff0c0',.25),cs=yaw<-.05?-1:1;
    const H=[[-.44,-.12],[-.45,-.32],[-.36,-.52],[-.18,-.64],[cs*.05,-.68],[cs*.2,-.76],[cs*.32,-.8],[cs*.36,-.72],[cs*.3,-.64],[cs*.4,-.5],[.45*1,-.32],[.44,-.12],[.3,-.2],[0,-.23],[-.3,-.2]];
    if(o.crest){c.fillStyle=o.crest;b8curve(c,P,[[-.06*cs,-.62],[cs*.12,-.8],[cs*.3,-.88],[cs*.4,-.82],[cs*.22,-.7],[cs*.06,-.6]]);c.fill();}
    c.fillStyle=hc;b8curve(c,P,H);c.fill();c.save();b8curve(c,P,H);c.clip();const sd=(LT&&LT.x>0)?-1:1;c.fillStyle=rgba(hD,.6);b8curve(c,P,[[sd*.5,-.9],[sd*.15,-.7],[sd*.25,-.3],[sd*.5,-.05]]);c.fill();
    c.fillStyle=rgba(hL,.55);b8curve(c,P,[[-sd*.28,-.5],[-sd*.12,-.6],[-sd*.05,-.5],[-sd*.2,-.42]]);c.fill();c.restore();
    c.strokeStyle=hD;c.lineWidth=s*.02;c.beginPath();const b0=P(-.43,-.14),b1=P(0,-.26),b2=P(.43,-.14);c.moveTo(b0[0],b0[1]);c.quadraticCurveTo(b1[0],b1[1],b2[0],b2[1]);c.stroke();
    c.fillStyle=hL;for(let i=0;i<7;i++){const u=-.33+i*.11,p=P(u,-.27+Math.abs(u)*.25);c.beginPath();c.arc(p[0],p[1],s*.016,0,TAU);c.fill();}
    if(o.frost){c.fillStyle='rgba(244,248,255,.9)';b8curve(c,P,[[-.36,-.5],[-.1,-.64],[.2,-.62],[.36,-.48],[.1,-.52]]);c.fill();}}
  else{const yng=o.hairStyle==='anastole';c.fillStyle=hair;
    if(o.hairStyle==='persian')b8curve(c,P,[[-.43,0],[-.42,-.3],[-.3,-.5],[0,-.56],[.3,-.5],[.42,-.3],[.43,0],[.36,-.2],[.2,-.32],[0,-.3],[-.2,-.32],[-.36,-.2]]);
    else if(yng){const pts=[[-.44,.0],[-.46,-.3]];for(let i=0;i<=10;i++){const a=Math.PI*(1-i/10),r=.48+.04*Math.sin(i*2.7);pts.push([Math.cos(a)*r,-.18-Math.sin(a)*r*.82]);}pts.push([.46,-.3],[.44,0],[.36,-.22],[.15,-.25],[.05,-.36],[-.08,-.27],[-.25,-.28],[-.38,-.2]);b8curve(c,P,pts);}
    else b8curve(c,P,[[-.42,-.02],[-.43,-.3],[-.3,-.5],[0,-.56],[.3,-.5],[.43,-.3],[.42,-.02],[.36,-.2],[.25,-.29],[0,-.3],[-.25,-.29],[-.36,-.2]]);
    c.fill();if(!M||yng){c.strokeStyle=rgba(mixh(hair,'#000000',.45),.55);c.lineWidth=ln*1.2;for(let i=0;i<9;i++){const p=P(-.32+i*.08,-.42+Math.abs(i-4)*.02);c.beginPath();c.arc(p[0],p[1],s*.035,Math.PI*.1,Math.PI*1.2);c.stroke();}}
    if(o.laurel){c.fillStyle=M?mixh(stone,'#6a7a5a',.3):'#5f8a3a';for(let i=0;i<12;i++){const u=-.42+i*.076,p=P(u,-.3-Math.cos(u*3.2)*.12);c.save();c.translate(p[0],p[1]);c.rotate(u*1.5+(i%2?.6:-.6));c.beginPath();c.ellipse(0,0,s*.045,s*.018,0,0,TAU);c.fill();c.restore();}}}
  if(M&&o.crack){c.strokeStyle='rgba(60,62,72,.75)';c.lineWidth=s*.01;c.beginPath();const a=P(.12,-.62),b=P(.06,-.35),d=P(.13,-.15),e=P(.08,.02);c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(d[0],d[1]);c.lineTo(e[0],e[1]);c.stroke();}
  c.restore();}
// ---- подмена: старые бюсты рисуются новой моделью ----
const bust5_7=bust5;
bust5=function(c,x,y,s,t,o={}){if(o.raw5)return bust5_7(c,x,y,s,t,o);const q=Object.assign({},o);
  if(q.helm&&q.helmC)q.helmC=mixh(q.helmC,'#ffd890',.1);if(q.mouth==null&&q.talk)q.mouth=q.talk;
  // генералы на «Отступим» не «засыпают»: глаза не закрываются дольше моргания, вместо этого шепчут; обычное моргание раз в ~3,5 с
  q.blink=Math.min(q.blink||0,.38);{const u=((t+(q.ph||0)*1.37)%3.5)/3.5;if(u>.96)q.blink=Math.max(q.blink,Math.sin((u-.96)/.04*Math.PI));}
  if((o.blink||0)>.5&&!q.marble){q.mouth=Math.max(q.mouth||0,.35+.3*Math.abs(Math.sin(t*11+(q.ph||0))));q.worry=Math.max(q.worry||0,1);}
  return bust8(c,x,y,s,t,q);};
