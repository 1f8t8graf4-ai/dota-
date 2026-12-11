// Люди «из примитивов» для «Духless» (11.12; Андрей: «а если из примитивов» → «делай пробу»).
// Лицо — как в «Алиби»/«Ла Йороне»: овал одного тона, одна тень-пятно, тёплый край света, глаза-миндали, рот линией;
// без чёрного контура. Узнаются по вещам: Юля — прямые чёрные волосы, оливковая парка с мехом, красная краска;
// Макс — тёмный костюм, ослабленный галстук, короткая стрижка. Мир — как nightB: темно, контровой свет, боке.
//   лист:   node render.mjs pri sheet <папка> shots 0
//   ролик:  N=180 NW=4 node render.mjs pri - out.mp4   (Юля «Слабый. Жадный. Высокомерный.» → Макс)
const PST=Q.get('style');
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const pc=(v,a,b)=>v<a?a:v>b?b:v,pio=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,prp=(t,a,b)=>pc((t-a)/(b-a),0,1),plp=(a,b,k)=>a+(b-a)*k;

const YU={fem:1,sk:'#d9a98f',ss:'#a8746a',sd:'#7a5058',rim:'#ffc9a0',lip:'#b2626a',lipD:'#6e2f3a',brow:'#2a1d20',iris:'#3a2621',
  hair:'#1c1518',hair2:'#120d10',hairHi:'#43333a',coat:'#5d5f3c',coatS:'#3e4028',coatD:'#2a2b1c',fur:'#9b8a6c',furS:'#6b5e48',furHi:'#c7b590',top:'#191920',paint:'#d0222a'};
const MX={fem:0,sk:'#d6a487',ss:'#a2715e',sd:'#704b47',rim:'#ffc9a0',lip:'#a66a5e',lipD:'#5e3430',brow:'#2a201c',iris:'#3b2a22',stub:'#4a3a34',
  hair:'#231a17',hair2:'#140f0d',hairHi:'#4a3a33',jk:'#202536',jkS:'#151927',shirt:'#e6e1d8',shirtS:'#a9a49c',tie:'#6b1f2a',tieS:'#45131b'};

function pE(c,x,y,rx,ry,col,a){c.beginPath();c.ellipse(x,y,rx,ry,a||0,0,TAU);c.fillStyle=col;c.fill();}
function pF(c,pts,col){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++){const p=pts[i];
  if(p.length===6)c.bezierCurveTo(p[0],p[1],p[2],p[3],p[4],p[5]);else if(p.length===4)c.quadraticCurveTo(p[0],p[1],p[2],p[3]);else c.lineTo(p[0],p[1]);}
  c.closePath();if(col){c.fillStyle=col;c.fill();}}
function pL(c,pts,col,w){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++){const p=pts[i];
  if(p.length===6)c.bezierCurveTo(p[0],p[1],p[2],p[3],p[4],p[5]);else if(p.length===4)c.quadraticCurveTo(p[0],p[1],p[2],p[3]);else c.lineTo(p[0],p[1]);}
  c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke();}

// форма головы: начало — центр лица; R — полуширина по скулам
function headPath(c,R,P,ox){ox=ox||0;const f=P.fem,jw=f?.66:.8,jy=f?.6:.72,cw=f?.22:.34,ch=f?1.24:1.28,top=-.22;
  c.beginPath();c.moveTo(-R+ox,top*R);c.ellipse(ox,top*R,R,R*(f?1.06:1.08),0,Math.PI,TAU);
  c.bezierCurveTo(R+ox,R*.2,(jw+.2)*R+ox,(jy-.25)*R,jw*R+ox,jy*R);
  c.bezierCurveTo((jw-.18)*R+ox,(jy+.3)*R,cw*R+ox,ch*R,ox,ch*R);
  c.bezierCurveTo(-cw*R+ox,ch*R,-(jw-.18)*R+ox,(jy+.3)*R,-jw*R+ox,jy*R);
  c.bezierCurveTo(-(jw+.2)*R+ox,(jy-.25)*R,-R+ox,R*.2,-R+ox,top*R);c.closePath();}

// эмоции: br (брови: + поднять внутренние края / - нахмурить), bh (высота бровей), lid (0..1 опущено верхнее веко),
// sm (-1..1 улыбка), sk (ухмылка одной стороной), talk (0..1), shout, look, blink, cry
const EMO={
  neutral:{},
  cold:{lid:.42,br:-.15,bh:.06,sm:-.1},
  angry:{lid:.2,br:-.9,bh:.08,shout:.8,sm:-.2},
  smirk:{lid:.3,br:.1,bh:0,sk:.9,browUp:1},
  tired:{lid:.55,br:.55,bh:-.02,sm:-.25},
  talk:{lid:.15,br:.2,talk:.7},
  grin:{lid:.25,sm:.9,br:.15},
  shock:{lid:-.25,br:.8,bh:-.12,talk:.9,oh:1},
};
function emo(name,extra){return Object.assign({},EMO[name]||{},extra||{});}

function pFace(c,P,R,E){E=E||{};const f=P.fem;
  // уши (у Юли под волосами)
  if(!f){pE(c,-R*.98,R*.02,R*.17,R*.27,P.sk);pE(c,R*.98,R*.02,R*.17,R*.27,P.ss);pE(c,-R*.98,R*.03,R*.07,R*.14,P.ss);}
  // край света слева: тёплый серп
  headPath(c,R,P);c.fillStyle=P.rim;c.fill();
  c.save();headPath(c,R,P);c.clip();
  headPath(c,R,P,R*.07);c.fillStyle=P.sk;c.fill();
  // одна тень справа — мягкий край
  c.fillStyle=P.ss;pF(c,[[R*.5,-R*1.4],[R*.72,-R*.6,R*.5,-R*.05,R*.58,R*.45],[R*.62,R*.85,R*.38,R*1.1,R*.22,R*1.4],[R*1.3,R*1.4],[R*1.3,-R*1.4]]);
  c.globalAlpha=.4;pE(c,R*1.05,R*.1,R*.3,R*1.2,P.sd);c.globalAlpha=1;
  // тень от волос сверху
  c.globalAlpha=f?.55:.4;pE(c,0,-R*(f?1.0:.95),R*1.1,R*.34,P.sd);c.globalAlpha=1;
  // щетина
  if(P.stub){c.globalAlpha=.13;pF(c,[[-R,R*.45],[-R*.4,R*.82,0,R*.78],[R*.4,R*.82,R,R*.45],[R,R*1.4],[-R,R*1.4]],P.stub);c.globalAlpha=1;}
  // румянец — едва
  if(f){c.globalAlpha=.06;pE(c,-R*.5,R*.36,R*.2,R*.1,'#d35f5f');c.globalAlpha=1;}
  c.restore();
  const lk=(E.look||0)*R*.06,ey=-R*.02,ex=R*.36,ew=f?R*.2:R*.18,eh=f?R*.1:R*.085;
  // брови
  const bh=(E.bh||0)*R,br=E.br||0;
  for(const k of [-1,1]){const bx=k*(ex+R*.02),up=(E.browUp&&k>0)?-R*.08:0,yIn=ey-R*.3+bh-br*R*.07+up,yOut=ey-R*.3+bh+br*R*.04+up,arch=f?R*.06:R*.025;
    if(f){pF(c,[[bx-k*R*.17,yIn+R*.02],[bx,yIn-arch-R*.02,bx+k*R*.2,yOut-R*.02],[bx+k*R*.24,yOut+R*.005],[bx,yIn-arch+R*.025,bx-k*R*.17,yIn+R*.045]],P.brow);}
    else{pF(c,[[bx-k*R*.2,yIn-R*.025],[bx+k*R*.22,yOut-R*.03],[bx+k*R*.22,yOut+R*.04],[bx-k*R*.2,yIn+R*.05]],P.brow);}}
  // глаза: миндаль, верхнее веко — тень цвета кожи, тонкая тёмная линия века
  const lid=E.blink?1:pc(E.lid||0,-.4,1),cry=E.cry;
  for(const k of [-1,1]){const x=k*ex;
    c.save();c.beginPath();c.moveTo(x-ew,ey);c.quadraticCurveTo(x,ey-eh*2.1,x+ew,ey-eh*.1);c.quadraticCurveTo(x,ey+eh*1.4,x-ew,ey);c.closePath();
    c.fillStyle='#e9e0d7';c.fill();c.clip();
    pE(c,x+lk,ey+eh*.1,eh*1.05,eh*1.05,P.iris);pE(c,x+lk,ey+eh*.1,eh*.5,eh*.5,'#0d0a0a');
    // верхнее веко опускается
    c.fillStyle=k>0?P.ss:P.sk;c.fillRect(x-ew-2,ey-eh*2.4,ew*2+4,eh*(1.0+lid*1.6));
    c.restore();
    const yl=ey-eh*(1.4-lid*1.6);
    pL(c,[[x-ew-R*.01,ey+R*.005],[x,yl-eh*.25,x+ew+R*.01,ey-eh*.1]],P.hair2,f?R*.05:R*.035);
    if(f)pL(c,[[x+k*ew,ey-eh*(k>0?.1:0)],[x+k*(ew+R*.06),ey-eh*.8]],P.hair2,R*.035);
    if(cry)pL(c,[[x,ey+eh*1.2],[x+k*R*.02,ey+R*.5]],'rgba(170,210,235,.7)',R*.04);}
  // нос — короткая тень и кончик
  c.fillStyle=P.ss;pF(c,[[R*.04,ey+R*.08],[R*.12,ey+R*.36],[R*.02,ey+R*.44],[-R*.08,ey+R*.42],[R*.02,ey+R*.37]]);
  c.globalAlpha=.6;pE(c,-R*.05,ey+R*.43,R*.035,R*.02,P.sd);pE(c,R*.07,ey+R*.43,R*.035,R*.02,P.sd);c.globalAlpha=1;
  // рот
  const my=R*.66,mw=f?R*.21:R*.24,sm=E.sm||0,sk=E.sk||0,op=Math.max(E.talk||0,E.shout||0);
  if(op>.04){const oh=E.oh?R*.12*op:R*.17*op*(E.shout?1.4:1),ow=E.oh?mw*.55:mw*(E.shout?1.15:.95);
    c.save();pE(c,0,my+oh*.4,ow,oh,P.lipD);c.beginPath();c.ellipse(0,my+oh*.4,ow,oh,0,0,TAU);c.clip();
    if(E.shout)c.fillStyle='#e8e1d8',c.fillRect(-ow,my+oh*.4-oh,ow*2,oh*.45);else pE(c,0,my+oh*.4-oh*.95,ow*.8,oh*.4,'#e8e1d8');c.restore();
    if(f){c.globalAlpha=.85;pE(c,0,my+oh*.4+oh*1.02,ow*.7,R*.045,P.lip);c.globalAlpha=1;}}
  else if(f){const ly=my,a=sm*R*.05,b=sk*R*.07;
    pF(c,[[-mw,ly-a],[-mw*.5,ly-R*.07,-R*.03,ly-R*.04],[0,ly-R*.055],[R*.03,ly-R*.04],[mw*.5,ly-R*.07,mw,ly-a-b],[mw*.5,ly+R*.02,-mw*.5,ly+R*.02]],P.lip);
    pF(c,[[-mw*.86,ly-a*.8],[-mw*.4,ly+R*.12,mw*.4,ly+R*.12],[mw*.86,ly-a*.8-b],[mw*.4,ly+R*.03,-mw*.4,ly+R*.03]],P.lip);
    c.globalAlpha=.3;pE(c,-R*.05,ly+R*.06,R*.06,R*.018,'#fff1e8');c.globalAlpha=1;
    pL(c,[[-mw,ly-a],[0,ly+R*.025+sm*R*.03,mw,ly-a-b]],P.lipD,R*.022);}
  else{const a=sm*R*.06,b=sk*R*.08;pL(c,[[-mw,my-a],[0,my+R*.03+sm*R*.04,mw,my-a-b]],P.lipD,R*.045);
    c.globalAlpha=.5;pE(c,0,my+R*.11,R*.11,R*.025,P.ss);c.globalAlpha=1;}
}

// Юля
function yuBack(c,P,R){ // мех капюшона и волосы за спиной
  // мех: кочки по кругу за шеей
  const fr=[];for(let i=0;i<=22;i++){const a=Math.PI*(.98+1.04*i/22),r=R*(1.55+.09*Math.sin(i*2.7));fr.push([Math.cos(a)*r*1.1,R*1.45+Math.sin(a)*r*.62]);}
  c.fillStyle=P.furS;c.beginPath();c.moveTo(-R*1.75,R*2.4);for(const p of fr)c.lineTo(p[0],p[1]);c.lineTo(R*1.75,R*2.4);c.closePath();c.fill();
  for(let i=0;i<fr.length;i++){const p=fr[i];pE(c,p[0],p[1],R*.17,R*.13,i<11?P.fur:P.furS,(i/22-.5)*1.5);}
  // волосы сзади: от макушки до груди
  pF(c,[[-R*1.06,-R*.3],[-R*1.18,-R*1.55,R*1.18,-R*1.55,R*1.06,-R*.3],[R*1.15,R*.9,R*1.3,R*1.9,R*1.24,R*2.75],[R*.5,R*2.9],[-R*.5,R*2.9],[-R*1.3,R*2.75],[-R*1.3,R*1.9,-R*1.15,R*.9,-R*1.06,-R*.3]],P.hair2);
}
function yuBody(c,P,R){const sw=R*2.75;
  // парка
  pF(c,[[-sw,R*7],[-sw*1.02,R*2.2,-sw*.7,R*1.6,-R*1.0,R*1.5],[R*1.0,R*1.5],[sw*.7,R*1.6,sw*1.02,R*2.2,sw,R*7]],P.coat);
  pF(c,[[sw*.2,R*7],[sw*.28,R*2.2],[sw*.7,R*1.6,sw*1.02,R*2.2,sw,R*7]],P.coatS);
  pL(c,[[-sw*.6,R*2.6],[-sw*.55,R*3.4,-sw*.62,R*7]],P.coatS,R*.06);
  // тёмный верх и шея
  pF(c,[[-R*.62,R*1.45],[R*.62,R*1.45],[R*.4,R*7],[-R*.4,R*7]],P.top);
  pF(c,[[-R*.31,R*.8],[R*.31,R*.8],[R*.36,R*1.5],[0,R*1.66],[-R*.36,R*1.5]],P.sk);
  c.globalAlpha=.7;pF(c,[[-R*.3,R*.8],[R*.3,R*.8],[R*.32,R*1.15],[-R*.32,R*1.05]],P.ss);pF(c,[[R*.06,R*.9],[R*.32,R*.9],[R*.34,R*1.62],[R*.06,R*1.72]],P.ss);c.globalAlpha=1;
  // молния и края парки
  pF(c,[[-R*1.0,R*1.5],[-R*.55,R*1.5],[-R*.32,R*7],[-R*.75,R*7]],P.coatD);pF(c,[[R*1.0,R*1.5],[R*.55,R*1.5],[R*.32,R*7],[R*.75,R*7]],P.coatD);
  // мех спереди по краю капюшона
  for(let i=0;i<15;i++){const k=i/14;for(const s of [-1,1]){const x=s*plp(R*1.05,R*.8,k)+s*((i%2)?R*.08:-R*.04),y=plp(R*1.4,R*2.7,k);pE(c,x,y,R*.15,R*.11,s<0?((i%3)?P.fur:P.furHi):P.furS,s*.6+i);}}
  for(let i=0;i<5;i++)pE(c,-R*1.0+i*R*.03,R*1.45+i*R*.24,R*.08,R*.05,P.furHi);
}
function yuFrontHair(c,P,R){ // пробор чуть влево; шапка закрывает макушку, «шторки» по щекам до плеч
  const L=[[-R*.06,-R*1.42],[-R*.75,-R*1.42,-R*1.18,-R*1.0,-R*1.14,-R*.3],[-R*1.24,R*.6,-R*1.3,R*1.6,-R*1.38,R*2.55],[-R*1.06,R*2.6],
    [-R*.98,R*1.5,-R*.96,R*.6,-R*.97,-R*.1],[-R*.97,-R*.55,-R*.7,-R*.82,-R*.06,-R*.86]];
  const Rr=[[-R*.06,-R*1.42],[R*.65,-R*1.44,R*1.16,-R*1.05,R*1.14,-R*.3],[R*1.24,R*.6,R*1.3,R*1.6,R*1.38,R*2.55],[R*1.06,R*2.6],
    [R*.98,R*1.5,R*.96,R*.6,R*.97,-R*.1],[R*.97,-R*.6,R*.6,-R*.84,-R*.06,-R*.86]];
  pF(c,L,P.hair);pF(c,Rr,P.hair2);
  pL(c,[[-R*.35,-R*1.3],[-R*.92,-R*1.1,-R*1.08,-R*.3]],P.hairHi,R*.07);
  pL(c,[[-R*1.15,R*.3],[-R*1.2,R*1.2,-R*1.28,R*2.1]],P.hairHi,R*.05);
  pL(c,[[-R*1.12,-R*.75],[-R*1.2,-R*.2,-R*1.17,R*.5]],P.rim,R*.025);
}
function yulia(c,R,E,o){o=o||{};const P=YU;
  yuBack(c,P,R);yuBody(c,P,R);
  c.save();c.translate(0,-R*.1);pFace(c,P,R,E);c.restore();
  c.save();c.translate(0,-R*.1);yuFrontHair(c,P,R);c.restore();
  if(o.paint){c.globalAlpha=.95;for(const [x,y,r] of [[-R*1.6,R*3.2,.22],[-R*1.3,R*3.5,.12],[-R*1.9,R*3.6,.09],[R*1.7,R*3.0,.1],[R*1.4,R*3.9,.07]])pE(c,x,y,R*r,R*r*.8,P.paint);c.globalAlpha=1;}
}

// Макс
function mxBody(c,P,R){const sw=R*2.95;
  pF(c,[[-sw,R*7],[-sw*1.02,R*2.1,-sw*.62,R*1.5,-R*.6,R*1.25],[R*.6,R*1.25],[sw*.62,R*1.5,sw*1.02,R*2.1,sw,R*7]],P.jk);
  pF(c,[[sw*.18,R*7],[sw*.26,R*2.0],[sw*.62,R*1.5,sw*1.02,R*2.1,sw,R*7]],P.jkS);
  pF(c,[[-R*.62,R*1.25],[R*.62,R*1.25],[R*.18,R*3.2],[-R*.18,R*3.2]],P.shirt);
  pF(c,[[R*.05,R*1.3],[R*.62,R*1.25],[R*.18,R*3.2],[R*.05,R*3.2]],P.shirtS);
  // ослабленный галстук: узел ниже ворота
  pF(c,[[-R*.18,R*1.55],[R*.16,R*1.52],[R*.12,R*1.82],[-R*.12,R*1.84]],P.tie);
  pF(c,[[-R*.12,R*1.84],[R*.12,R*1.82],[R*.24,R*3.0],[R*.02,R*3.25],[-R*.18,R*3.0]],P.tie);pF(c,[[R*.03,R*1.84],[R*.12,R*1.82],[R*.24,R*3.0],[R*.02,R*3.25]],P.tieS);
  // лацканы
  pF(c,[[-R*.62,R*1.25],[-R*.2,R*3.2],[-R*1.05,R*2.05]],P.jkS);pF(c,[[R*.62,R*1.25],[R*.2,R*3.2],[R*1.05,R*2.05]],'#0d1019');
  // шея и расстёгнутый ворот
  pF(c,[[-R*.42,R*.75],[R*.42,R*.75],[R*.46,R*1.42],[0,R*1.6],[-R*.46,R*1.42]],P.sk);
  c.globalAlpha=.75;pF(c,[[-R*.42,R*.75],[R*.42,R*.75],[R*.44,R*1.1],[-R*.44,R*.98]],P.ss);pF(c,[[R*.08,R*.85],[R*.44,R*.85],[R*.46,R*1.42],[R*.08,R*1.56]],P.ss);c.globalAlpha=1;
  pF(c,[[-R*.48,R*1.0],[-R*.05,R*1.6],[-R*.62,R*1.55]],P.shirt);pF(c,[[R*.48,R*1.0],[R*.05,R*1.6],[R*.62,R*1.55]],P.shirtS);
  pL(c,[[-R*1.4,R*1.4],[-R*2.6,R*1.75,-R*2.9,R*2.6]],'rgba(255,201,160,.35)',R*.04);
}
function mxHair(c,P,R){ // короткая, пробор слева, объём сверху
  pF(c,[[-R*.98,-R*.15],[-R*1.12,-R*1.25,-R*.4,-R*1.5,R*.15,-R*1.42],[R*.8,-R*1.38,R*1.1,-R*1.0,R*1.0,-R*.15],[R*.9,-R*.55],[R*.7,-R*.92,R*.2,-R*.88],[-R*.3,-R*1.02,-R*.6,-R*.72],[-R*.85,-R*.55]],P.hair);
  pF(c,[[R*.2,-R*1.44],[R*.8,-R*1.38,R*1.1,-R*1.0,R*1.0,-R*.15],[R*.9,-R*.55],[R*.7,-R*.92,R*.25,-R*.9]],P.hair2);
  pL(c,[[-R*.4,-R*1.3],[-R*.1,-R*1.42,R*.3,-R*1.38]],P.hairHi,R*.07);
  pL(c,[[-R*.98,-R*.4],[-R*1.05,-R*.9,-R*.8,-R*1.2]],P.rim,R*.03);
}
function max(c,R,E){const P=MX;mxBody(c,P,R);c.save();c.translate(0,-R*.15);pFace(c,P,R,E);mxHair(c,P,R);c.restore();}
// Макс со спины (передний план через плечо)
function maxBack(c,R){const P=MX;
  pF(c,[[-R*3,R*7],[-R*3,R*2.0,-R*1.9,R*1.4,-R*.5,R*1.3],[R*.5,R*1.3],[R*1.9,R*1.4,R*3,R*2.0,R*3,R*7]],P.jkS);
  pF(c,[[-R*.4,R*.6],[R*.4,R*.6],[R*.46,R*1.4],[-R*.46,R*1.4]],P.ss);
  pE(c,0,-R*.2,R*.98,R*1.2,P.hair2);pE(c,-R*.98,0,R*.16,R*.26,P.ss);
  pL(c,[[-R*.92,-R*.7],[-R*1.02,-R*.1,-R*.9,R*.5]],P.rim,R*.05);pL(c,[[-R*2.9,R*2.3],[-R*2.3,R*1.5,-R*.6,R*1.35]],'rgba(255,201,160,.5)',R*.05);
}

// фон: ночной бар, размытые бутылки, неон, боке
let PBG=null;
function pBar(){if(PBG)return PBG;const g=mk(1400,2200),c=g.getContext('2d');
  c.fillStyle='#14141d';c.fillRect(0,0,1400,2200);
  for(let s=0;s<4;s++){const y=500+s*300;c.fillStyle='#22202a';c.fillRect(0,y,1400,26);
    const R=rng(30+s);for(let i=0;i<14;i++){const x=R()*1400,h=120+R()*90,w=36+R()*24,col=['#3a2a1e','#1f3a2c','#3a1f2a','#2a2f40'][i%4];
      c.fillStyle=col;c.fillRect(x,y-h,w,h);c.fillStyle='rgba(255,200,140,.35)';c.fillRect(x+6,y-h+10,6,h-20);}}
  c.fillStyle='#ff3d8a';c.font='900 150px Rub';c.textAlign='center';c.globalAlpha=.9;c.fillText('VELVET',1050,380);c.globalAlpha=1;
  c.fillStyle=rg(c,1050,330,40,1050,330,600,[[0,'rgba(255,60,140,.45)'],[1,'rgba(255,60,140,0)']]);c.fillRect(0,0,1400,1200);
  c.fillStyle=rg(c,200,900,40,200,900,700,[[0,'rgba(255,170,90,.35)'],[1,'rgba(255,170,90,0)']]);c.fillRect(0,0,1400,2200);
  c.filter='blur(16px)';c.drawImage(g,0,0);c.filter='none';
  c.fillStyle=lg(c,0,0,0,2200,[[0,'rgba(8,8,14,0)'],[.6,'rgba(8,8,14,.25)'],[1,'rgba(8,8,14,.85)']]);c.fillRect(0,0,1400,2200);
  PBG=g;return g;}
function pBokeh(c,t){const R=rng(7);for(let i=0;i<16;i++){const x=R()*1080,y=150+R()*1100,r=16+R()*44,pink=R()<.35;
  c.fillStyle=pink?`rgba(255,90,160,${.05+.05*Math.sin(t*1.3+i)})`:`rgba(255,${190+R()*50|0},140,${.05+.06*Math.sin(t*1.4+i)})`;c.beginPath();c.arc(x+Math.sin(t*.3+i)*8,y,r,0,TAU);c.fill();}}
function pVig(c){c.fillStyle=rg(c,540,900,280,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.62)']]);c.fillRect(0,0,1080,1920);}
function pCool(c,x,y,R){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x+R*2.6,y,10,x+R*2.6,y,R*2.4,[[0,'rgba(90,150,255,.22)'],[1,'rgba(90,150,255,0)']]);c.fillRect(x,y-R*3,R*5,R*6);c.restore();}
function pSub(c,a,b,y){y=y||1500;c.font='900 82px Rub';c.textAlign='center';c.lineJoin='round';c.lineWidth=12;c.strokeStyle='rgba(8,8,12,.85)';
  c.strokeText(a,540,y);c.fillStyle='#fff';c.fillText(a,540,y);if(b){c.strokeText(b,540,y+92);c.fillStyle='#ffb447';c.fillText(b,540,y+92);}}
function pLab(c,x,y,s,col){c.font='800 30px Unb';c.textAlign='center';c.fillStyle=col||'rgba(255,255,255,.8)';c.fillText(s,x,y);}

function sheet(c){
  c.fillStyle='#0f0f15';c.fillRect(0,0,1080,1920);
  c.font='900 54px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('ПРИМИТИВЫ · «ДУХLESS»',540,80);
  const cell=(x,y,w,h,fn)=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.drawImage(pBar(),-200+x*.2,-400+y*.1,1400,2200);fn();c.restore();};
  const ye=[['cold','холодно'],['angry','кричит'],['smirk','усмешка']],me=[['tired','устал'],['talk','говорит'],['grin','нагло']];
  ye.forEach(([e,l],i)=>{const x=20+i*350;cell(x,120,330,520,()=>{c.save();c.translate(x+165,370);yulia(c,92,emo(e),{paint:e==='angry'});c.restore();});pLab(c,x+165,675,'Юля · '+l);});
  me.forEach(([e,l],i)=>{const x=20+i*350;cell(x,710,330,520,()=>{c.save();c.translate(x+165,960);max(c,88,emo(e));c.restore();});pLab(c,x+165,1265,'Макс · '+l);});
  // вместе, средний план в баре
  cell(20,1300,1040,580,()=>{c.save();c.translate(330,1600);yulia(c,96,emo('talk',{look:.5}));c.restore();
    c.save();c.translate(780,1620);max(c,92,emo('cold',{look:-.6,lid:.3}));c.restore();
    c.fillStyle='#1d2a33';c.fillRect(20,1800,1040,80);c.fillStyle='rgba(200,225,245,.3)';c.fillRect(20,1800,1040,6);});
  pLab(c,540,1910,'вместе · средний план, бар');
}

function vid(c,t){
  c.fillStyle='#111';c.fillRect(0,0,1080,1920);
  const sh=t<3.8?0:1,u=sh?prp(t,3.8,6):prp(t,0,3.8),z=1+.06*pio(u);
  c.drawImage(pBar(),-160-u*40,-120,1400,2200);pBokeh(c,t);
  c.save();c.translate(540,1000);c.scale(z,z);
  if(sh===0){
    // Юля крупно, Макс — размытый передний план со спины
    const w=[[.25,1.0,'СЛАБЫЙ.','cold'],[1.3,2.1,'ЖАДНЫЙ.','angry'],[2.4,3.5,'ВЫСОКОМЕРНЫЙ.','smirk']];
    let cur=w[0];for(const x of w)if(t>=x[0])cur=x;
    const sp=w.find(x=>t>x[0]&&t<x[1]),tk=sp?.45+.45*Math.abs(Math.sin((t-sp[0])*14)):0;
    const E=emo(cur[3],{blink:Math.abs(t-1.18)<.07,look:-.15});if(cur[3]==='angry'){E.shout=sp?.4+.5*tk:.2;}else E.talk=tk*.7;
    c.save();c.translate(-90,-170);yulia(c,200,E,{paint:t>1.3});c.restore();
    pCool(c,-90,-170,200);
    c.restore();
    const L=mk(1080,1920),lx=L.getContext('2d');lx.translate(990+u*30,1250);maxBack(lx,190);
    c.save();c.filter='blur(10px)';c.drawImage(L,0,0);c.filter='none';c.restore();
    pVig(c);pSub(c,cur[2],'',1640);
  }else{
    const E=emo(t<4.9?'tired':'talk',{blink:Math.abs(t-4.4)<.07,look:.2});if(t>4.9&&t<5.8)E.talk=.4+.4*Math.abs(Math.sin((t-4.9)*13));else E.talk=0;
    c.save();c.translate(60,-150);max(c,190,E);c.restore();pCool(c,60,-150,190);
    c.restore();
    // Юля — размытый край слева
    const L=mk(1080,1920),lx=L.getContext('2d');lx.translate(80-u*20,1150);yuBack(lx,YU,180);lx.translate(0,-18);pE(lx,0,0,180,230,YU.hair2);
    c.save();c.filter='blur(10px)';c.drawImage(L,0,0);c.filter='none';c.restore();
    pVig(c);pSub(c,t<4.9?'А ТЫ ПРОСТО':'ПРОДОЛЖАЕШЬ',t<4.9?'МОЛЧИШЬ':'ПИТЬ',1640);
  }
  c.font='700 26px Unb';c.textAlign='left';c.fillStyle='#ff5a4f';c.beginPath();c.arc(40,58,7,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.85)';c.fillText('01:12 · БАР «VELVET»',58,67);
}

CLIP.draw=function(c,t){if(PST==='sheet')sheet(c);else vid(c,t);};
