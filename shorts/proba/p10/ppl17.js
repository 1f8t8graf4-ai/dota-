"use strict";
/* ppl17 — лица «нуар кодом» (06.12, ночь; Андрей: «нуар кодом — это че? сделай покажи»; гибрид с портретами из нейросети — «забудь»).
   Свет один — сверху слева. Тени — резкие тёмные пятна по плоскостям лица, без градиентов и без морщин линиями:
   правая сторона по линии скулы, глазницы под бровями, тень носа вправо-вниз, под нижней губой, от челюсти на шею;
   по краю тени — тонкая цветная кромка света сцены. Голова угловатая: плоский подбородок, угол челюсти, скула.
   Глаза узкие, миндалём, без кругляшей; брови — низкие угловатые плашки. Кожа приглушённая, холодная.
   Волосы — два тона и резкий блик. Кисти — одним угловатым блоком + большой палец, резкая тень, 1–2 штриха.
   Подключается после ppl16. Включается QX='&p17=1' (по умолчанию — старые лица). Лист «было / нуар» — p17t.js. */

const P17={on:(typeof Q!=='undefined'&&Q.get('p17')==='1')?1:0};
if(P17.on)P16.on=1;
const p17hex=h=>{h=h.replace('#','');if(h.length===3)h=h.split('').map(x=>x+x).join('');return[0,2,4].map(i=>parseInt(h.slice(i,i+2),16));};
const p17mix=(a,b,k)=>{const A=p17hex(a),B=p17hex(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('');};
// палитра нуара из палитры сцены: кожа приглушённая и холоднее, тень — почти чёрная с оттенком сцены
const p17pal=F=>({sk:p17mix(F.sk,'#a4a8b4',.2),mid:p17mix(F.ss,'#2c2634',.3),sh:p17mix(F.sd,'#15121c',.5),rim:F.rim});

// черепа угловатые: подбородок плоский, угол челюсти, скула
const p17H={
  boss:['M',-4,.8,'L',4,.8,'L',7.6,-.8,'L',10.6,-4.2,'L',11.4,-8.2,'L',11.5,-12,'C',11.5,-15,11.1,-17.8,10.3,-19.9,'C',9,-23.8,5,-26.1,0,-26.1,'C',-5,-26.1,-9,-23.8,-10.3,-19.9,'C',-11.1,-17.8,-11.5,-15,-11.5,-12,'L',-11.4,-8.2,'L',-10.6,-4.2,'L',-7.6,-.8,'Z'],
  man:['M',-2.9,.2,'L',2.9,.2,'L',5.7,-1.4,'L',8.2,-4.6,'L',9.1,-8,'L',9.6,-11,'C',9.9,-13.6,9.8,-16,9.5,-17.8,'C',8.9,-22.4,5.4,-25.9,0,-25.9,'C',-5.4,-25.9,-8.9,-22.4,-9.5,-17.8,'C',-9.8,-16,-9.9,-13.6,-9.6,-11,'L',-9.1,-8,'L',-8.2,-4.6,'L',-5.7,-1.4,'Z'],
  woman:['M',-1.9,.1,'L',1.9,.1,'L',5.1,-1.9,'L',7.6,-5.3,'L',8.8,-9,'L',9.2,-12.4,'C',9.4,-15.2,9.2,-17.4,8.7,-19.5,'C',7.7,-23.3,4.4,-25.4,0,-25.4,'C',-4.4,-25.4,-7.7,-23.3,-8.7,-19.5,'C',-9.2,-17.4,-9.4,-15.2,-9.2,-12.4,'L',-8.8,-9,'L',-7.6,-5.3,'L',-5.1,-1.9,'Z'],
  misha:['M',-3.3,.2,'L',3.3,.2,'L',6.4,-1.4,'L',8.9,-4.5,'L',9.9,-8.4,'L',10.4,-11.6,'C',10.7,-14.6,10.6,-17.6,10.2,-19.8,'C',9.4,-24.6,5.4,-27.4,0,-27.4,'C',-5.4,-27.4,-9.4,-24.6,-10.2,-19.8,'C',-10.6,-17.6,-10.7,-14.6,-10.4,-11.6,'L',-9.9,-8.4,'L',-8.9,-4.5,'L',-6.4,-1.4,'Z']};
// полуширина на скулах, ухо, худоба (впалые щёки), брови
const P17W={boss:{hw:11.4,ear:11.1,gaunt:.2,brow:'#b9bcc4'},garrido:{hw:9.6,ear:9.3,gaunt:.8,brow:'#1d1614'},helper:{hw:9.2,ear:0,gaunt:.3,brow:'#2a1d1b',fem:1},
  misha:{hw:10.4,ear:10.1,gaunt:1,brow:'#2a201d'},vadim:{hw:9.6,ear:9.3,gaunt:.7,brow:'#7d6342'}};

// волосы: основной тон, резкая тень (форма минус она же, сдвинутая к свету) и резкий блик сверху слева
function p17hair(c,S,shape,base,shadow,hi,d=2.8,w=.85){gP(c,shape);c.fillStyle=base;c.fill();
  gIn(c,shape,()=>{c.beginPath();gPath(c,shape);gPath(c,shape,-d,0);c.fillStyle=shadow;c.fill('evenodd');
    c.beginPath();gPath(c,shape);gPath(c,shape,.9,1.1);c.fillStyle=hi;c.fill('evenodd');});
  gP(c,shape);gInk(c,S,null,w);}
function p17hairBack(c,S,who){const Hd=P16HAIR[who];
  if(who==='helper'){const hb=Hd.back;gP(c,hb);gInk(c,S,'#1c1414',.85);gIn(c,hb,()=>{c.fillStyle='#0b0708';c.fillRect(2.6,-30,12,32);});}
  if(who==='garrido'){const B=P16CURL.back;p16union(c,S,B.map(([x,y,R])=>()=>c.arc(x,y,R,0,TAU)),'#251c19',.85);
    B.forEach(([x,y,R])=>{c.save();c.beginPath();c.arc(x,y,R,0,TAU);c.clip();c.beginPath();c.arc(x,y,R,0,TAU);c.arc(x-.7,y-.6,R,0,TAU);c.fillStyle='rgba(6,4,4,.75)';c.fill('evenodd');c.restore();});}}
function p17hairFront(c,S,who){const Hd=P16HAIR[who];if(!Hd)return;
  if(who==='boss'){p17hair(c,S,Hd.front,'#a3a7af','#50535c','rgba(238,241,247,.8)',3.2,.8);
    [[-3.6,-22.6],[-.8,-22.5],[2,-22.6],[4.8,-23.4]].forEach(([x,y])=>gLine(c,S,['M',x,y-.4,'L',x*1.2,-26.6],.45,'rgba(60,63,70,.85)'));}
  if(who==='helper'){const fr=Hd.front,wisp=(x,y)=>()=>{c.moveTo(x+.5,y-.55);c.lineTo(x-.55,y);c.lineTo(x-.62,y+1.05);c.closePath();};
    p16union(c,S,[()=>gPath(c,fr),wisp(.6,-21.2),wisp(-3.2,-19.3),wisp(-6.6,-18.2)],'#251b1b',.85);
    gIn(c,fr,()=>{c.beginPath();gPath(c,fr);gPath(c,fr,-3.4,0);c.fillStyle='#0d0909';c.fill('evenodd');
      c.beginPath();gPath(c,fr);gPath(c,fr,.8,1);c.fillStyle='rgba(190,160,170,.55)';c.fill('evenodd');});
    gLine(c,S,['M',2.9,-28.3,'L',2.8,-23.3],.45,'rgba(5,3,3,.9)');}
  if(who==='vadim'){p17hair(c,S,Hd.front,'#b48f55','#5e4728','rgba(250,230,175,.85)',3,.85);
    gLine(c,S,['M',-3.5,-27.9,'L',-3,-22.4],.45,'rgba(70,50,24,.9)');
    [['M',-1.6,-25.4,'L',3,-25.6,'L',7.4,-22.6],['M',-1.2,-23.6,'L',2.6,-23.6,'L',5.6,-21.6]].forEach(p=>gLine(c,S,p,.4,'rgba(94,71,40,.8)'));}
  if(who==='garrido'){const Fr=P16CURL.front,cap=P16HAIR.garrido.front;
    p16union(c,S,[()=>gPath(c,cap),...Fr.map(([x,y,R])=>()=>c.arc(x,y,R,0,TAU))],'#241c18',.85);
    gIn(c,cap,()=>{c.fillStyle='rgba(8,5,4,.6)';c.fillRect(3.2,-31,12,18);});
    Fr.forEach(([x,y,R],i)=>{c.save();c.beginPath();c.arc(x,y,R,0,TAU);c.clip();c.beginPath();c.arc(x,y,R,0,TAU);c.arc(x-.55,y-.5,R,0,TAU);c.fillStyle='rgba(6,4,4,.5)';c.fill('evenodd');c.restore();
      if(i%2===0&&x<4){c.beginPath();c.arc(x,y,R*.58,Math.PI*1.12,Math.PI*1.55);c.lineWidth=.4*S.lw/S.s;c.strokeStyle='rgba(120,98,86,.7)';c.lineCap='round';c.stroke();}});}}

/* ---------- лицо ---------- */
function p17head(c,S,P,who){const W6=P16W[who],W7=P17W[who],N=p17pal(P.F),dx=P.dx||0,head=p17H[W6.head],Hd=P16HAIR[who];
  const ex=W6.eyeX,ey=W6.eyeY,nb=W6.nb,my=W6.my,mw=W6.mw,hw=W7.hw,X=dx*.8,g=W7.gaunt;
  p17hairBack(c,S,who);
  // уши: левое в свете, правое в тени
  if(W7.ear){const e=W7.ear,ear=['M',-e,-16,'L',-e-2.3,-17,'L',-e-2.9,-14.6,'L',-e-2.5,-11.2,'L',-e-1.6,-9.2,'L',-e+.2,-8.8,'Z'];
    gP(c,ear);gInk(c,S,N.sk,.8);gLine(c,S,['M',-e-.9,-14.8,'L',-e-1.7,-13.4,'L',-e-1.2,-11.4],.42,N.sh);gP(c,gMir(ear));gInk(c,S,N.sh,.8);}
  if(W6.fat){const fold=['M',-4.6,.2,'L',-3,2.5,'L',3,2.5,'L',4.6,.2,'Z'];gP(c,fold);c.fillStyle=N.sk;c.fill();gIn(c,fold,()=>{c.fillStyle=N.sh;c.fillRect(1.2+X,-1,6,5);});gLine(c,S,['M',-4,1.2,'L',-2.7,2.5,'L',2.7,2.5,'L',4,1.2],.65);}
  gP(c,head);c.fillStyle=N.sk;c.fill();
  gIn(c,head,()=>{
    // правая сторона в тени по плоскостям: лоб — над бровью внутрь — край глазницы — скула — под скулой внутрь — угол рта — подбородок
    const term=['M',3.6+X,-32,'L',4.4+X,-21.5,'L',5.1+X,ey-3.7,'L',ex+1.2+X,ey-2.3,'L',ex+2.7+X,ey+.1,'L',ex+3.1+X,ey+2.3,'L',ex+.6+(1-g)*2+X,nb+.3,'L',2.7+X,my+.5,'L',1.8+X,my+3,'L',1.3+X,4,'L',16,4,'L',16,-32,'Z'];
    gP(c,term);c.fillStyle=N.sh;c.fill();
    // глазницы под бровями
    [-1,1].forEach(k=>{const x=k*ex+dx;gP(c,['M',x-k*(ex-1.3),ey-2.3,'L',x+k*2.4,ey-2.5,'L',x+k*2,ey-.7,'L',x+k*.2,ey-1.25,'L',x-k*(ex-1.5),ey-1,'Z']);c.fillStyle=k<0?rgba(N.sh,.6):N.sh;c.fill();});
    // тень носа вправо-вниз и под ним
    gP(c,['M',.7+dx,ey-1.7,'L',1.25+dx,nb-2.7,'L',2.25+dx,nb-.75,'L',1.65+dx,nb+.25,'L',-.9+dx,nb+.38,'L',-1.75+dx,nb-.2,'L',-.6+dx,nb-.32,'L',.3+dx,nb-1.7,'Z']);c.fillStyle=N.sh;c.fill();
    // под нижней губой
    gP(c,['M',-1.5+dx,my+.95,'L',1.8+dx,my+.95,'L',1.2+dx,my+1.8,'L',-.8+dx,my+1.72,'Z']);c.fillStyle=N.sh;c.fill();
    // впалая щека на светлой стороне
    if(g>.4){gP(c,['M',-(hw-.15),ey+2.3,'L',-(ex+1.9)+dx,nb-.5,'L',-(hw-.45),nb+.35,'Z']);c.fillStyle=rgba(N.sh,.32*g);c.fill();}
    // тень от волос на лбу — резкая
    if(Hd&&Hd.front){c.fillStyle=rgba(N.sh,.7);c.beginPath();gPath(c,Hd.front,Hd.cast[0],Hd.cast[1]+.2);c.fill();}
    // щетина Миши — ровным пятном с рваным верхом
    if(W6.stub){gP(c,['M',-hw-1,ey+3.4,'L',-hw+1.2,ey+3.8,'L',-hw+1.6,nb+1.4,'L',-ex+dx,my+.2,'L',-2.6+dx,my-.9,'L',-1.2+dx,my-1.35,'L',dx,my-1.1,'L',1.2+dx,my-1.35,'L',2.6+dx,my-.9,'L',ex+dx,my+.2,'L',hw-1.6,nb+1.4,'L',hw-1.2,ey+3.8,'L',hw+1,ey+3.4,'L',hw+1,4,'L',-hw-1,4,'Z']);c.fillStyle=rgba('#2e3040',.24);c.fill();}
    if(who==='misha'){gP(c,['M',-6.4,-23.4,'L',-2.4,-25.6,'L',.4,-25.4,'L',-3.8,-23.2,'Z']);c.fillStyle='rgba(240,246,255,.5)';c.fill();}
  });
  gRim(c,S,head,N.rim,-.55,.3,0,.9);
  gP(c,head);gInk(c,S,null,.9);
  p17hairFront(c,S,who);
  c.save();c.translate(dx,0);
  // брови — низкие угловатые плашки
  [-1,1].forEach(k=>{const up=k===P.browUp?-.65:0,y=W6.browY+.55+up;
    if(W7.fem)gP(c,['M',k*1.3,y+.75,'L',k*(ex+1.2),y-.35,'L',k*(ex+3),y+.4,'L',k*(ex+1.2),y+.35,'L',k*1.45,y+1.35,'Z']);
    else gP(c,['M',k*1.2,y+.95,'L',k*(ex+2.9),y-.25,'L',k*(ex+3.15),y+.65,'L',k*1.4,y+2,'Z']);
    c.fillStyle=W7.brow;c.fill();});
  // глаза — узкий миндаль, тёмная радужка, толстое верхнее веко
  const op=c1cl((P.open??.46)/.46);
  [-1,1].forEach(k=>{const x0=k*ex,w=W6.eyeW*1.05*(k*dx>0?.88:1),h=.66*op*(1-.3*(W6.lid||0)),lo=.4,lk=(P.look||0)*1.1;
    if(op<.12){gLine(c,S,['M',x0-w,ey+.1,'L',x0,ey+.35,'L',x0+w,ey+.05],1.3);return;}
    const eye=['M',x0-w,ey+.1,'L',x0-w*.3,ey-h,'L',x0+w*.55,ey-h*.92,'L',x0+w,ey-.05,'L',x0+w*.4,ey+lo,'L',x0-w*.4,ey+lo*.9,'Z'];
    gP(c,eye);c.fillStyle=k<0?'#d6d3db':'#8a8592';c.fill();
    gIn(c,eye,()=>{c.fillStyle='#17141c';c.beginPath();c.arc(x0+lk,ey+.12,.8,0,TAU);c.fill();if(k<0){c.fillStyle='rgba(255,255,255,.9)';c.fillRect(x0+lk-.42,ey-.3,.26,.26);}});
    gLine(c,S,['M',x0-w-.35,ey+.15,'L',x0-w*.3,ey-h-.05,'L',x0+w*.55,ey-h*.97,'L',x0+w+.4,ey-.3],W6.lash?1.45:1.35);});
  // нос: левая ноздря штрихом (остальное делает тень)
  gLine(c,S,['M',-1.95,nb-.6,'L',-1.4,nb-.05],.45,N.sh);
  // рот — жёсткая черта, уголки чуть вниз; у шефа — брыли
  if(W6.lips){c.fillStyle=p17mix(W6.lips,'#5a3040',.25);gP(c,['M',-2,my,'L',-.7,my-.5,'L',.9,my-.5,'L',2.1,my,'L',.9,my+.7,'L',-.9,my+.7,'Z']);c.fill();}
  if(P.mouth==='smirk')gLine(c,S,['M',-mw,my+.15,'L',mw*.3,my,'L',mw+.5,my-.85],1.1);
  else gLine(c,S,['M',-mw,my+.2,'L',-mw*.3,my-.05,'L',mw*.4,my-.05,'L',mw,my+.25],1.1);
  if(W6.fat){gLine(c,S,['M',-(hw-.8),my-.2,'L',-(hw-1.6),my+2.6,'L',-(hw-3),my+3.8],.5,rgba(N.sh,.7));gLine(c,S,['M',hw-.8,my-.2,'L',hw-1.6,my+2.6,'L',hw-3,my+3.8],.5,N.sh);}
  c.save();c.translate(0,my+3.45);c2mouth(c,S,P.talk||0,P.mouth==='smirk');c.restore();
  // Гарридо: усы и бородка — угловато
  if(W6.beard){const mo=['M',-3.2,my-.25,'L',-1.6,my-1.65,'L',0,my-1.3,'L',1.6,my-1.65,'L',3.2,my-.25,'L',1.2,my-.85,'L',0,my-.6,'L',-1.2,my-.85,'Z'],
      gt=['M',-2.2,my+1.3,'L',2.2,my+1.3,'L',1.9,my+3.2,'L',.5,my+4.9,'L',-.5,my+4.9,'L',-1.9,my+3.2,'Z'];
    p16union(c,S,[()=>gPath(c,mo),()=>gPath(c,gt),()=>{c.moveTo(-3.05,my-.35);c.lineTo(-2.5,my+1.6);c.lineTo(-2.05,my+1.4);c.lineTo(-2.75,my-.4);c.closePath();},()=>{c.moveTo(3.05,my-.35);c.lineTo(2.5,my+1.6);c.lineTo(2.05,my+1.4);c.lineTo(2.75,my-.4);c.closePath();}],'#2b211d',.65);
    gIn(c,gt,()=>{c.fillStyle='rgba(6,4,4,.55)';c.fillRect(.5,my,4,7);});}
  // очки: толстая оправа, блик на стёклах
  if(W6.glasses){[-1,1].forEach(k=>{c.save();c.beginPath();c.ellipse(k*ex,ey+.1,2.5,2.15,0,0,TAU);c.clip();c.fillStyle='rgba(205,225,255,.14)';c.fillRect(k*ex-3,ey-3,6,6);
      c.fillStyle='rgba(235,244,255,.55)';c.beginPath();c.moveTo(k*ex-1.9,ey+1.6);c.lineTo(k*ex+.6,ey-2.2);c.lineTo(k*ex+1.4,ey-2.2);c.lineTo(k*ex-1.1,ey+1.6);c.closePath();c.fill();c.restore();
      c.beginPath();c.ellipse(k*ex,ey+.1,2.5,2.15,0,0,TAU);c.lineWidth=.75;c.strokeStyle='#101216';c.stroke();});
    gLine(c,S,['M',-1.25,ey-.2,'L',0,ey-.75,'L',1.25,ey-.2],.6,'#101216');gLine(c,S,['M',-6.4,ey-.2,'L',-9.4,ey-.8,'M',6.4,ey-.2,'L',9.4,ey-.8],.55,'#101216');}
  c.restore();}

// шея: кожа, резкая тень справа и от челюсти
function p17neck(c,S,neck,F,who,nod,hx){const N=p17pal(F);gP(c,neck);c.fillStyle=N.sk;c.fill();
  gIn(c,neck,()=>{c.beginPath();gPath(c,neck);gPath(c,neck,-4,0);c.fillStyle=N.sh;c.fill('evenodd');
    c.fillStyle=N.sh;c.beginPath();gPath(c,p17H[P16W[who].head],hx,(nod||0)*.9+2.5);c.fill();});
  gP(c,neck);gInk(c,S,null,.85);}

/* ---------- кисти: угловатый блок + большой палец, резкая тень, штрихи ---------- */
const p17old={head:p16head,neck:p16neck,gHand,gFist};
p16head=function(c,S,P,who){return P17.on?p17head(c,S,P,who):p17old.head(c,S,P,who);};
p16neck=function(c,S,neck,F,who,nod,hx){return P17.on?p17neck(c,S,neck,F,who,nod,hx):p17old.neck(c,S,neck,F,who,nod,hx);};
gHand=function(c,S,x,y,ang,L,Wd,col,sh,o={}){if(!P17.on)return p17old.gHand(c,S,x,y,ang,L,Wd,col,sh,o);
  const sk=p17mix(col,'#a4a8b4',.2),sd=p17mix(sh,'#15121c',.45);
  c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  const pl=L*.48,fl=L*(.52-.16*(o.curl||0)),w=Wd/2,tip=pl+fl;
  const th=['M',pl*.1,w*.55,'L',pl*.55,w*1.32,'L',pl*1.02,w*1.26,'L',pl*1.06,w*.95,'L',pl*.62,w*.6,'Z'];
  const blk=['M',0,-w*.8,'L',pl*.9,-w*1.02,'L',tip-w*.5,-w*.94,'L',tip,-w*.48,'L',tip+w*.05,w*.22,'L',tip-w*.4,w*.8,'L',pl*.9,w*.92,'L',0,w*.78,'Z'];
  if(o.cast){gP(c,blk);c.save();c.shadowColor='rgba(6,20,34,.45)';c.shadowBlur=14;c.shadowOffsetY=10;c.fillStyle=sk;c.fill();c.restore();}
  gP(c,th);gInk(c,S,sd,.8);
  gP(c,blk);c.fillStyle=sk;c.fill();gIn(c,blk,()=>{c.fillStyle=sd;gP(c,['M',-1,w*.18,'L',tip+2,w*.02,'L',tip+2,w*2,'L',-1,w*2,'Z']);c.fill();});gP(c,blk);gInk(c,S,null,.85);
  [-.36,.05].forEach(v=>gLine(c,S,['M',tip-fl*.5,v*w,'L',tip-w*.2,v*w+.08],.42,'rgba(12,10,16,.85)'));
  gLine(c,S,['M',pl*.92,-w*.72,'L',pl*.98,-w*.3],.4,rgba(sd,.9));
  c.restore();};
gFist=function(c,S,x,y,sz,col,sh,o={}){if(!P17.on)return p17old.gFist(c,S,x,y,sz,col,sh,o);
  const sk=p17mix(col,'#a4a8b4',.2),sd=p17mix(sh,'#15121c',.45);c.save();c.translate(x,y);if(o.flip)c.scale(-1,1);const w=sz*.56,h=sz*.7;
  const body=['M',-w*.6,-h*.5,'L',w*.5,-h*.6,'L',w*.72,-h*.3,'L',w*.72,h*.3,'L',w*.5,h*.6,'L',-w*.4,h*.62,'L',-w*.72,h*.3,'L',-w*.72,-h*.2,'Z'];
  gP(c,body);c.fillStyle=sk;c.fill();gIn(c,body,()=>{c.fillStyle=sd;c.fillRect(w*.15,-h,w,h*2);});gP(c,body);gInk(c,S,null,.85);
  [-.15,.18].forEach(k=>gLine(c,S,['M',-w*.5,k*h,'L',w*.5,k*h-h*.04],.42,'rgba(12,10,16,.85)'));
  const th=['M',-w*.66,-h*.26,'L',-w*.4,-h*.86,'L',w*.35,-h*.82,'L',w*.42,-h*.6,'L',-w*.25,-h*.48,'Z'];
  gP(c,th);gInk(c,S,sk,.8);c.restore();};
