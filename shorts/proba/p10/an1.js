// Проба «герои анфас» (10.12; Андрей: «сделай пробу героев анфас как эти подруги»; «рот взять у 3 гота»):
// плоский вектор как у @hoothug01 — вытянутое взрослое лицо, тонкие дуги бровей, миндалевидные глаза с тяжёлым веком
// и взглядом (из сравнения с Династией), блестящие губы (форма рта — из g3.js), одна мягкая тень, шея с ключицами,
// длинные пряди; сзади — свет конусом и боке, ближний план размыт.
//   лист:  node render.mjs an1 sheet <папка> shots 0
//   ролик: N=240 NW=4 node render.mjs an1 - out.mp4   (8 с: Юля говорит → Макс отвечает)
const STY=Q.get('style');
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const cl=(v,a,b)=>v<a?a:v>b?b:v,ez=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,ramp=(t,a,b)=>cl((t-a)/(b-a),0,1);
let c=null;
function rnd(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function sm(c,pts,close){// сглаженная кривая через точки (Катмулл–Ром)
  const n=pts.length;c.beginPath();c.moveTo(pts[0][0],pts[0][1]);
  const L=close?n:n-1;
  for(let i=0;i<L;i++){const p0=pts[(i-1+n)%n],p1=pts[i],p2=pts[(i+1)%n],p3=pts[(i+2)%n];
    const a0=close||i>0?p0:p1,a3=close||i+2<n?p3:p2;
    c.bezierCurveTo(p1[0]+(p2[0]-a0[0])/6,p1[1]+(p2[1]-a0[1])/6,p2[0]-(a3[0]-p1[0])/6,p2[1]-(a3[1]-p1[1])/6,p2[0],p2[1]);}
  if(close)c.closePath();}
const mir=pts=>pts.map(([x,y])=>[-x,y]);

// ---------- герои ----------
const YU={f:1,skin:'#efc9ae',skinSh:'#d9a68b',skinLn:'#b57f68',hair:'#2a1d1a',hair2:'#3f2c27',hairHi:'#5b433b',brow:'#2a1d1a',
  iris:'#5a3a26',lip:'#c25a62',lipD:'#8a3240',lipHi:'rgba(255,235,235,.75)',blush:.13,
  coat:'#6a6f45',coatSh:'#535735',fur:'#e8d9b8',furSh:'#c8b08a',top:'#22212a',bg:['#2a2140','#120f1d'],cone:'rgba(255,214,170,',neck:14};
const MX={f:0,skin:'#ecc4a8',skinSh:'#d29f86',skinLn:'#a8735e',hair:'#2b2220',hair2:'#3a2e2a',hairHi:'#5a4a44',brow:'#2b2220',
  iris:'#4c6a86',lip:'#b77068',lipD:'#7d3b3c',lipHi:'rgba(255,235,230,.35)',blush:0,
  suit:'#2f3644',suitSh:'#242a36',suitHi:'#465063',shirt:'#eeece6',shirtSh:'#cfcbc2',tie:'#7a1f2b',tieSh:'#5a1520',bg:['#14213a','#090d18'],cone:'rgba(170,200,255,',neck:18};

// лицо в единицах: линия глаз y=0, подбородок y≈62, ширина у скул ±34
function faceShape(P){
  const f=P.f;
  return f?[[0,-58],[20,-56],[32,-46],[36,-28],[36,-8],[34,12],[29,32],[20,49],[9,60],[0,63],[-9,60],[-20,49],[-29,32],[-34,12],[-36,-8],[-36,-30],[-32,-50],[-20,-61]]
          :[[0,-64],[22,-61],[34,-50],[38,-28],[38,-6],[37,14],[34,32],[26,47],[14,57],[0,61],[-14,57],[-26,47],[-34,32],[-37,14],[-38,-6],[-38,-28],[-34,-50],[-22,-61]];
}

function person(c,P,S,x,y,s){// x,y — центр лица (линия глаз), s — пикселей на единицу
  S=Object.assign({blink:0,mouth:0,brow:0,smile:0,look:0,lookY:0,tilt:0,br:0,sway:0},S||{});
  c.save();c.translate(x,y);c.scale(s,s);
  const lw=1.15;c.lineJoin='round';c.lineCap='round';
  const br=S.br*1.2;
  // ---- волосы сзади (Юля: длинные до груди) ----
  c.save();c.rotate(S.tilt*.6);
  if(P.f){const sw=S.sway;
    sm(c,[[0,-70],[28,-66],[42,-48],[45,-15],[46,30],[52,90],[58,150],[52,170],[30,174],[14,150],[-14,150],[-30,174],[-52,170],[-58+sw,150],[-52,90],[-46,30],[-45,-15],[-42,-48],[-28,-66]],true);
    c.fillStyle=P.hair;c.fill();}
  c.restore();
  // ---- тело ----
  c.save();c.translate(0,(P.f?-16:-26)+br*.3);
  if(P.f)bodyYu(c,P,S,lw);else bodyMx(c,P,S,lw);
  c.restore();
  // ---- шея ----
  const nw=P.neck;
  c.beginPath();c.moveTo(-nw,30);c.lineTo(-nw-1,82+br);c.quadraticCurveTo(0,90+br,nw+1,82+br);c.lineTo(nw,30);c.closePath();c.fillStyle=P.skin;c.fill();
  // тень от головы на шее
  c.save();c.clip();c.beginPath();c.moveTo(-nw-3,40);c.quadraticCurveTo(0,82,nw+3,40);c.lineTo(nw+3,30);c.lineTo(-nw-3,30);c.closePath();c.fillStyle=P.skinSh;c.fill();c.restore();
  c.lineWidth=lw*.8;c.strokeStyle=P.skinLn;
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*nw,54);c.lineTo(sx*(nw+1),80+br);c.stroke();}
  if(P.f){// ключицы
    c.beginPath();c.moveTo(-4,89+br);c.quadraticCurveTo(0,92+br,4,89+br);c.stroke();}
  // ---- голова ----
  c.save();c.rotate(S.tilt);
  const F=faceShape(P);
  if(!P.f){// уши
    for(const sx of [-1,1]){sm(c,[[sx*36,-12],[sx*44,-15],[sx*46,-2],[sx*42,14],[sx*35,16]],true);c.fillStyle=P.skin;c.fill();c.lineWidth=lw*.8;c.strokeStyle=P.skinLn;c.stroke();
      c.beginPath();c.moveTo(sx*41,-8);c.quadraticCurveTo(sx*44,0,sx*40,8);c.lineWidth=lw*.6;c.stroke();}}
  sm(c,F,true);c.fillStyle=P.skin;c.fill();c.lineWidth=lw*.9;c.strokeStyle=P.skinLn;c.stroke();
  // одна мягкая тень: правая сторона лица и под скулой
  c.save();sm(c,F,true);c.clip();
  c.beginPath();c.moveTo(22,-60);c.quadraticCurveTo(30,-20,27,12);c.quadraticCurveTo(22,40,4,62);c.lineTo(40,64);c.lineTo(40,-64);c.closePath();c.fillStyle=P.skinSh;c.globalAlpha=.55;c.fill();c.globalAlpha=1;
  if(!P.f){// щетина
    c.beginPath();c.moveTo(-30,24);c.quadraticCurveTo(-24,48,0,60);c.quadraticCurveTo(24,48,30,24);c.quadraticCurveTo(20,40,10,36);c.quadraticCurveTo(0,30,-10,36);c.quadraticCurveTo(-20,40,-30,24);c.closePath();
    c.fillStyle='rgba(60,48,52,.08)';c.fill();
    c.beginPath();c.moveTo(-11,27);c.quadraticCurveTo(0,23,11,27);c.lineTo(9,30);c.quadraticCurveTo(0,27,-9,30);c.closePath();c.fill();}
  c.restore();
  // румянец (у Юли еле-еле)
  if(P.blush){c.fillStyle=`rgba(225,120,120,${P.blush})`;for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*21,16,7,4,0,0,TAU);c.fill();}}
  // глаза и брови
  for(const sx of [-1,1])eye(c,P,S,sx,lw);
  for(const sx of [-1,1])brow(c,P,S,sx);
  // нос: светлая спинка, тень сбоку, крылья
  c.beginPath();c.moveTo(-1,-6);c.quadraticCurveTo(-3.6,8,-5.5,18);c.lineWidth=lw*.8;c.strokeStyle=P.skinLn;c.globalAlpha=.7;c.stroke();c.globalAlpha=1;
  c.beginPath();c.moveTo(1.5,-4);c.quadraticCurveTo(4,10,6.5,19);c.quadraticCurveTo(3,24,0,23.5);c.quadraticCurveTo(3,18,1.5,-4);c.closePath();c.fillStyle=P.skinSh;c.globalAlpha=.6;c.fill();c.globalAlpha=1;
  c.beginPath();c.moveTo(-6.5,20);c.quadraticCurveTo(-4.5,24.5,-1.5,23);c.moveTo(6.5,20);c.quadraticCurveTo(4.5,24.5,1.5,23);c.lineWidth=lw*.8;c.strokeStyle=P.skinLn;c.stroke();
  c.beginPath();c.moveTo(-1.2,-4);c.lineTo(-1.6,16);c.lineWidth=lw*1.2;c.strokeStyle='rgba(255,240,228,.55)';c.stroke();
  // рот (форма — g3.js, масштаб ×8)
  mouth(c,P,S,lw);
  // волосы спереди
  if(P.f)hairYu(c,P,S,lw);else hairMx(c,P,lw);
  c.restore();
  c.restore();
}

function eye(c,P,S,sx,lw){
  const f=P.f,ex=sx*16,ey=0,w=f?12.5:10.5,op=1-cl(S.blink,0,1);
  const ic=[ex-sx*w*.85,ey+1.2],oc=[ex+sx*w,ey-1.4];
  const lid=f?7:5.6,low=f?4.2:3.6;
  const top=ey-lid*op,bot=ey+low*op;
  if(op<.15){c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,ey+2.2,oc[0],oc[1]);c.lineWidth=lw*1.8;c.strokeStyle='#1e1412';c.stroke();return;}
  // белок
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex+sx*.5,top-1.2,oc[0],oc[1]);c.quadraticCurveTo(ex,bot+1.4,ic[0],ic[1]);c.closePath();c.fillStyle='#f6f0ea';c.fill();
  c.save();c.clip();
  const ix=ex+S.look*4.6,iy=ey+.7+S.lookY*1.8,ir=f?5.4:4.7;
  c.beginPath();c.arc(ix,iy,ir,0,TAU);c.fillStyle=P.iris;c.fill();
  c.beginPath();c.arc(ix,iy+1,ir*.9,Math.PI*1.05,Math.PI*1.95,true);c.fillStyle='rgba(255,255,255,.12)';c.fill();
  c.beginPath();c.arc(ix,iy,ir*.46,0,TAU);c.fillStyle='#110a08';c.fill();
  c.beginPath();c.arc(ix-ir*.38,iy-ir*.4,ir*.22,0,TAU);c.fillStyle='rgba(255,255,255,.9)';c.fill();
  // тяжёлое веко — тень сверху на белок и радужку
  c.beginPath();c.moveTo(ic[0]-2,top-6);c.lineTo(oc[0]+2,top-6);c.lineTo(oc[0]+2,oc[1]);c.quadraticCurveTo(ex+sx*.5,top+1.6,ic[0],ic[1]);c.closePath();c.fillStyle='rgba(90,50,40,.28)';c.fill();
  c.restore();
  // верхняя линия века — толстая, у Юли со стрелкой
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex+sx*.5,top-1.2,oc[0],oc[1]);c.lineWidth=lw*(f?2.6:2.0);c.strokeStyle='#1e1412';c.stroke();
  if(f){c.beginPath();c.moveTo(oc[0]-sx*2.5,oc[1]-.6);c.quadraticCurveTo(oc[0]+sx*2.5,oc[1]-1.2,oc[0]+sx*4.6,oc[1]-3.4);c.quadraticCurveTo(oc[0]+sx*1.8,oc[1]+.6,oc[0]-sx*1,oc[1]+.9);c.closePath();c.fillStyle='#1e1412';c.fill();}
  // складка века
  c.beginPath();c.moveTo(ex-sx*w*.55,top-3.2);c.quadraticCurveTo(ex+sx*1,top-5,ex+sx*w*.95,oc[1]-2.6);c.lineWidth=lw*.7;c.strokeStyle=P.skinLn;c.stroke();
  // нижнее веко тонко
  c.beginPath();c.moveTo(ex-sx*w*.3,bot+1.1);c.quadraticCurveTo(ex+sx*w*.5,bot+1.2,oc[0]-sx*.8,oc[1]+.6);c.lineWidth=lw*.6;c.strokeStyle='#7c4c40';c.stroke();
}

function brow(c,P,S,sx){
  const f=P.f,b=S.brow;// b>0 — нахмурены (внутренние концы ниже), b<0 — подняты
  const y0=f?-15:-13;
  const ix=sx*5,iy=y0+(f?2:1)+b*2.4,px=sx*(f?19:18),py=y0-(f?6:3)-b*.4+(b<0?b*2:0),ox=sx*(f?28:29),oy=y0+(f?-1:0);
  const th=f?2.4:3.8;
  c.beginPath();c.moveTo(ix,iy);c.quadraticCurveTo(px,py-th,ox,oy);c.quadraticCurveTo(px,py+th*.2,ix,iy+th);c.closePath();c.fillStyle=P.brow;c.fill();
}

function mouth(c,P,S,lw){
  const my=36,o=S.mouth,smi=S.smile,k=P.f?8:7.4;
  c.save();c.translate(0,my);c.scale(k,k);const L=lw/k;
  if(o<.15){
    c.beginPath();c.moveTo(-1.25,-.1*smi);c.quadraticCurveTo(-.6,-.55,0,-.32);c.quadraticCurveTo(.6,-.55,1.25,-.1*smi);
    c.quadraticCurveTo(.2,.62+.4*smi,-1.25,-.1*smi);c.closePath();c.fillStyle=P.lip;c.fill();
    // нижняя губа полнее
    c.beginPath();c.moveTo(-1.05,0);c.quadraticCurveTo(0,(P.f?1.05:.6)+.3*smi,1.05,0);c.quadraticCurveTo(0,.12,-1.05,0);c.closePath();c.fillStyle=P.lip;c.fill();
    c.beginPath();c.moveTo(-1.35,-.15*smi);c.quadraticCurveTo(0,.16+.45*smi,1.35,-.15*smi);c.lineWidth=L*1.1;c.strokeStyle=P.lipD;c.stroke();
    if(P.f){c.beginPath();c.ellipse(-.25,.42,.32,.09,-.1,0,TAU);c.fillStyle=P.lipHi;c.fill();}
    c.restore();return;}
  const w=1.3+.15*o,h=.45+.62*o;
  c.beginPath();c.moveTo(-w,-.1);c.quadraticCurveTo(0,-.55-.2*smi,w,-.1);c.quadraticCurveTo(w*.8,h,0,h);c.quadraticCurveTo(-w*.8,h,-w,-.1);c.closePath();
  c.fillStyle='#4e1820';c.fill();
  c.save();c.clip();c.fillStyle='#f6f0e6';c.fillRect(-w,-.8,2*w,.72+.12*o);
  c.beginPath();c.ellipse(.1,h+.1,w*.65,.7+.3*o,0,0,TAU);c.fillStyle='#d9707e';c.fill();c.restore();
  // губы вокруг открытого рта
  c.beginPath();c.moveTo(-w-.1,-.1);c.quadraticCurveTo(0,-.75-.2*smi,w+.1,-.1);c.quadraticCurveTo(0,-.5,-w-.1,-.1);c.closePath();c.fillStyle=P.lip;c.fill();
  c.beginPath();c.moveTo(-w*.8,h-.05);c.quadraticCurveTo(0,h+.55,w*.8,h-.05);c.quadraticCurveTo(0,h+.15,-w*.8,h-.05);c.closePath();c.fill();
  if(P.f){c.beginPath();c.ellipse(-.2,h+.28,.28,.07,0,0,TAU);c.fillStyle=P.lipHi;c.fill();}
  c.restore();
}

function hairYu(c,P,S,lw){
  const sw=S.sway;
  for(const sx of [-1,1]){const t=sx>0?sw*.5:sw;
    // внутренний край закрывает виски и край лица, внешний — до груди
    const pts=[[sx*.5,-60],[sx*12,-56],[sx*24,-44],[sx*31,-26],[sx*33,-4],[sx*33,22],[sx*36,48],[sx*40,80],[sx*44+t,120],[sx*46+t,160],[sx*58+t,156],[sx*58+t,118],[sx*54,70],[sx*50,24],[sx*49,-14],[sx*46,-44],[sx*36,-64],[sx*18,-74],[sx*.5,-76]];
    sm(c,pts,true);c.fillStyle=P.hair2;c.fill();
    c.save();sm(c,pts,true);c.clip();
    for(let i=0;i<7;i++){const x0=sx*(4+i*6);c.beginPath();c.moveTo(x0,-76);c.quadraticCurveTo(sx*(30+i*3),-36,sx*(36+i*2.6)+t*.6,70+i*14);
      c.lineWidth=2.4;c.strokeStyle=i%2?P.hairHi:P.hair;c.globalAlpha=.7;c.stroke();}
    c.restore();c.globalAlpha=1;
  }
  c.beginPath();c.moveTo(0,-76);c.lineTo(.4,-60);c.lineWidth=lw*1.1;c.strokeStyle='#120b0a';c.stroke();
}
function hairMx(c,P,lw){
  const pts=[[-38,-18],[-40,-40],[-34,-60],[-18,-74],[4,-78],[24,-74],[38,-60],[41,-40],[39,-18],[36,-34],[30,-46],[16,-52],[2,-50],[-10,-54],[-24,-52],[-34,-38]];
  sm(c,pts,true);c.fillStyle=P.hair;c.fill();
  c.save();sm(c,pts,true);c.clip();c.lineWidth=2;
  for(let i=0;i<6;i++){c.beginPath();c.moveTo(-30+i*10,-50);c.quadraticCurveTo(-20+i*10,-74,4+i*7,-76);c.strokeStyle=i%2?P.hairHi:P.hair2;c.globalAlpha=.7;c.stroke();}
  c.restore();c.globalAlpha=1;
  // виски
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*36,-34);c.lineTo(sx*37.5,-14);c.lineTo(sx*35,-12);c.closePath();c.fillStyle=P.hair;c.fill();}
}

function bodyYu(c,P,S,lw){
  // мех капюшона за шеей — пушистый полукруг
  c.beginPath();c.moveTo(-64,104);
  for(let i=0;i<=12;i++){const a=Math.PI*(1+i/12),x=Math.cos(a)*62,y=88+Math.sin(a)*22;c.quadraticCurveTo(x*1.08,y-6-Math.sin(i*2.3)*3,x,y);}
  c.lineTo(64,112);c.lineTo(-64,112);c.closePath();c.fillStyle=P.furSh;c.fill();
  // парка: плечи и рукава
  sm(c,[[-30,98],[-70,112],[-96,140],[-108,200],[-110,320],[110,320],[108,200],[96,140],[70,112],[30,98],[0,108]],true);c.fillStyle=P.coat;c.fill();
  // складки и тень
  c.save();sm(c,[[-30,98],[-70,112],[-96,140],[-108,200],[-110,320],[110,320],[108,200],[96,140],[70,112],[30,98],[0,108]],true);c.clip();
  c.fillStyle=P.coatSh;c.beginPath();c.moveTo(40,100);c.quadraticCurveTo(70,170,64,330);c.lineTo(120,330);c.lineTo(120,100);c.closePath();c.fill();
  c.lineWidth=1.4;c.strokeStyle=P.coatSh;for(const [a,b,d] of [[-80,150,40],[-60,180,50],[78,160,40]]){c.beginPath();c.moveTo(a,b);c.quadraticCurveTo(a+6,b+d*.6,a+2,b+d*1.4);c.stroke();}
  c.restore();
  // тёмный верх в вырезе парки
  sm(c,[[-26,100],[-30,320],[30,320],[26,100],[0,114]],true);c.fillStyle=P.top;c.fill();
  // мех по краю ворота — пушистая полоса с зубчатым краем
  for(const sx of [-1,1]){
    c.beginPath();c.moveTo(sx*22,92);
    for(let i=0;i<=14;i++){const y=92+i*15,x=sx*(28+Math.sin(i*1.7)*2);c.quadraticCurveTo(sx*(40+Math.sin(i*2.9)*3),y+7,x+sx*2,y+15);}
    for(let i=14;i>=0;i--){const y=92+i*15;c.quadraticCurveTo(sx*(16+Math.sin(i*2.1)*2),y+7,sx*(20+Math.sin(i)*1.5),y);}
    c.closePath();c.fillStyle=P.fur;c.fill();
    c.save();c.clip();c.lineWidth=1.6;c.strokeStyle=P.furSh;
    for(let i=0;i<18;i++){const y=96+i*12;c.beginPath();c.moveTo(sx*24,y);c.quadraticCurveTo(sx*30,y+4,sx*36,y+1+Math.sin(i)*2);c.stroke();}
    c.restore();}
  // вырез топа
  c.beginPath();c.moveTo(-14,106);c.quadraticCurveTo(0,126,14,106);c.lineTo(14,100);c.lineTo(-14,100);c.closePath();c.fillStyle=P.skin;c.fill();
}
function bodyMx(c,P,S,lw){
  sm(c,[[-26,96],[-78,110],[-104,140],[-114,200],[-116,320],[116,320],[114,200],[104,140],[78,110],[26,96],[0,104]],true);c.fillStyle=P.suit;c.fill();
  c.save();sm(c,[[-26,96],[-78,110],[-104,140],[-114,200],[-116,320],[116,320],[114,200],[104,140],[78,110],[26,96],[0,104]],true);c.clip();
  c.fillStyle=P.suitSh;c.beginPath();c.moveTo(44,100);c.quadraticCurveTo(76,170,70,330);c.lineTo(130,330);c.lineTo(130,100);c.closePath();c.fill();
  // контровая кромка
  c.beginPath();c.moveTo(-104,140);c.quadraticCurveTo(-90,118,-60,108);c.lineWidth=2.4;c.strokeStyle=P.suitHi;c.stroke();
  c.restore();
  // рубашка в вырезе
  sm(c,[[-24,96],[-36,200],[0,230],[36,200],[24,96],[0,104]],true);c.fillStyle=P.shirt;c.fill();
  // воротник
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*18,90);c.lineTo(sx*28,118);c.lineTo(sx*6,112);c.closePath();c.fillStyle=P.shirt;c.fill();c.lineWidth=1;c.strokeStyle=P.shirtSh;c.stroke();}
  // галстук ослаблен
  c.beginPath();c.moveTo(-6,112);c.lineTo(6,112);c.lineTo(8,124);c.lineTo(-7,125);c.closePath();c.fillStyle=P.tie;c.fill();
  c.beginPath();c.moveTo(-7,125);c.lineTo(8,124);c.lineTo(14,210);c.lineTo(2,226);c.lineTo(-10,210);c.closePath();c.fillStyle=P.tie;c.fill();
  c.beginPath();c.moveTo(3,125);c.lineTo(8,124);c.lineTo(14,210);c.lineTo(6,218);c.closePath();c.fillStyle=P.tieSh;c.fill();
  // лацканы
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*24,98);c.lineTo(sx*40,200);c.lineTo(sx*30,250);c.lineTo(sx*52,186);c.lineTo(sx*40,140);c.lineTo(sx*48,124);c.lineTo(sx*30,106);c.closePath();c.fillStyle=sx>0?P.suitSh:P.suit;c.fill();c.lineWidth=1.2;c.strokeStyle='#1d222c';c.stroke();}
}

// ---------- фон: свет конусом, боке ----------
function bg(c,P,t,cx){
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,P.bg[0]);g.addColorStop(1,P.bg[1]);c.fillStyle=g;c.fillRect(0,0,W,H);
  for(let i=0;i<18;i++){const x=rnd(i*3.1)*W+Math.sin(t*.3+i)*20,y=rnd(i*7.7)*H*.8,r=20+rnd(i*1.3)*60;
    const gg=c.createRadialGradient(x,y,0,x,y,r);gg.addColorStop(0,P.cone+(.09+rnd(i)*.08)+')');gg.addColorStop(1,P.cone+'0)');c.fillStyle=gg;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  // конус света сверху
  c.save();c.beginPath();c.moveTo(cx-40,0);c.lineTo(cx+40,0);c.lineTo(cx+420,H);c.lineTo(cx-420,H);c.closePath();
  const cg=c.createLinearGradient(0,0,0,H);cg.addColorStop(0,P.cone+'.32)');cg.addColorStop(.7,P.cone+'.08)');cg.addColorStop(1,P.cone+'0)');c.fillStyle=cg;c.fill();c.restore();
  c.beginPath();c.arc(cx,40,26,0,TAU);c.fillStyle=P.cone+'.9)';c.fill();
}
function vig(c,a){const g=c.createRadialGradient(W/2,H*.45,W*.35,W/2,H*.5,H*.8);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${a})`);c.fillStyle=g;c.fillRect(0,0,W,H);}

// ---------- субтитры (как у «подруг»: белым, ключевое цветом, обводка) ----------
function sub(c,words,t,y){
  const vis=words.filter(w=>t>=w[0]);if(!vis.length)return;
  const ln=vis.slice(-3);c.save();c.font='900 74px Rub';c.textAlign='left';c.textBaseline='middle';
  const txt=ln.map(w=>w[1].toUpperCase());const ws=txt.map(s=>c.measureText(s+' ').width);const tot=ws.reduce((a,b)=>a+b,0);
  let x=W/2-tot/2;
  ln.forEach((w,i)=>{c.lineWidth=12;c.strokeStyle='rgba(0,0,0,.85)';c.strokeText(txt[i],x,y);c.fillStyle=w[2]?'#ff5c8a':'#fff';c.fillText(txt[i],x,y);x+=ws[i];});
  c.restore();
}
function talk(t,a,b,sp){if(t<a||t>b)return 0;const v=Math.abs(Math.sin(t*sp))*.6+Math.abs(Math.sin(t*sp*1.7+1))*.6;return cl(v,0,1.6)>.55?(v>1?2:1):0;}
function blinkAt(t,ts){let b=0;for(const x of ts){const d=Math.abs(t-x);if(d<.09)b=Math.max(b,1-d/.09);}return b;}

// ---------- лист ----------
function sheet(){
  c.fillStyle='#0e0e14';c.fillRect(0,0,W,H);
  const cells=[[YU,{look:-.3,mouth:0,brow:.2},'Юля · молчит'],[YU,{mouth:1.6,brow:.9,look:0},'Юля · «Слабый!»'],[MX,{look:.35,brow:.1},'Макс · молчит'],[MX,{mouth:1,brow:-.6,lookY:-.4},'Макс · «Я всего добился сам»']];
  cells.forEach(([P,S,lab],i)=>{const cw=W/2,ch=H/2,ox=(i%2)*cw,oy=Math.floor(i/2)*ch;
    c.save();c.beginPath();c.rect(ox,oy,cw,ch);c.clip();c.translate(ox,oy);c.scale(.5,.5);bg(c,P,0,W/2);person(c,P,S,W/2,780,7.2);vig(c,.5);c.restore();
    c.save();c.font='800 30px Unb';c.fillStyle='#fff';c.fillText(lab,ox+22,oy+ch-26);c.restore();});
}

// ---------- ролик 8 с ----------
const WY=[[.45,'Слабый.',1],[1.35,'Жадный.',1],[2.25,'Высокомерный.',1]];
const WM=[[4.6,'Я',0],[4.8,'всего',0],[5.1,'добился',1],[5.6,'сам.',0]];
function scene(t){
  if(t<3.9){// Юля: медленный наезд, ближний план размыт (плечо Макса)
    const k=ez(ramp(t,0,3.9)),s=lerp(6.6,7.6,k),y=lerp(800,760,k);
    bg(c,YU,t,W/2+Math.sin(t*.5)*30);
    const S={br:Math.sin(t*2.2),sway:Math.sin(t*1.6)*2,blink:blinkAt(t,[.2,3.1]),look:-.15,brow:.9,
      mouth:Math.max(talk(t,.45,1.15,14),talk(t,1.35,2.0,14),talk(t,2.25,3.2,13)),tilt:Math.sin(t*.9)*.02+(t>2.25&&t<2.6?.03:0)};
    person(c,YU,S,W/2,y,s);
    // размытое плечо Макса спереди
    c.save();c.filter='blur(18px)';c.fillStyle='rgba(30,36,48,.92)';c.beginPath();c.ellipse(-60,H+120,420,520,.2,0,TAU);c.fill();c.restore();
    vig(c,.55);sub(c,WY,t,1460);
  }else{
    const u=t-3.9,k=ez(ramp(u,0,4.1)),s=lerp(7.6,6.9,k);
    bg(c,MX,u,W/2-20);
    const S={br:Math.sin(u*2),blink:blinkAt(u,[.15,2.6]),look:.25-ramp(u,.2,.6)*.5,lookY:0,brow:u<.6?.5:-.3,
      mouth:talk(u,.65,2.1,12),tilt:-Math.sin(u*.8)*.02};
    person(c,MX,S,W/2,790,s);
    c.save();c.filter='blur(18px)';c.fillStyle='rgba(60,70,40,.9)';c.beginPath();c.ellipse(W+60,H+120,420,520,-.2,0,TAU);c.fill();c.restore();
    vig(c,.55);sub(c,WM,t,1460);
    // склейка: вспышка
    const f=1-ramp(u,0,.18);if(f>0){c.fillStyle=`rgba(255,255,255,${f*.8})`;c.fillRect(0,0,W,H);}
  }
}
CLIP.draw=function(cc,t){
  c=cc;
  if(STY==='sheet')return sheet();
  scene(t);
};
