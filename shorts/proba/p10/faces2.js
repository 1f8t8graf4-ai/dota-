// Лица Юли и Макса — 12 по-настоящему разных стилей (10.12; Андрей на faces.js: «лица везде одинаковые»).
// У каждого стиля своё строение: форма головы, где и какие глаза, нос, рот, шея, плечи, волосы — и своя подача.
//   node render.mjs faces2 yu <папка> shots 0      (mx — Макс)
const WHO=Q.get('style')==='mx'?'mx':'yu';
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const K=(v,a,b)=>v<a?a:v>b?b:v,L=(a,b,k)=>a+(b-a)*k;
function rn(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function sp(pts,close){const p=new Path2D(),n=pts.length,P=i=>close===false?pts[K(i,0,n-1)]:pts[(i+n)%n];
  p.moveTo(pts[0][0],pts[0][1]);const m=close===false?n-1:n;
  for(let i=0;i<m;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);p.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  if(close!==false)p.closePath();return p;}
function pl(pts){const p=new Path2D();p.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)p.lineTo(pts[i][0],pts[i][1]);p.closePath();return p;}
const sym=(top,half,bot)=>[top,...half,bot,...half.slice().reverse().map(([x,y])=>[-x,y])];
const MX=()=>WHO==='mx';

// ---------- формы: голова, волосы, тело (единица — полуширина головы) ----------
function faceHalf(o){const w=o.hw||1,h=o.hh||1,j=o.jaw||0,ch=o.chin||0;
  return [[.62*w,-.97*h],[.93*w,-.6*h],[(o.cheek||.97)*w,-.12*h],[.92*w,.24*h],[L(.72,.86,j)*w,L(.55,.62,j)*h],[L(.44,.5,j)*w*(1-.45*ch),L(.82,.86,j)*h],[L(.2,.34,j)*w*(1-.7*ch),.96*h]];}
function facePts(o){const h=o.hh||1;return sym([0,-1.04*h],faceHalf(o),[0,(o.chinY||1)*h]);}
function hairY(o,kind){const w=o.hw||1,h=o.hh||1,v=o.hv||1;// Юля: длинные прямые, пробор по центру
  const hl=[[.62*w,-1.36*h*v],[1.03*w,-1.02*h],[1.12*w,-.42*h],[1.12*w,.35*h],[1.2*w,1.3],[1.34*w,2.3],[1.4*w,3.0],[1.16*w,2.55],[1.0*w,1.75],[.93*w,.95],[.9*w,.2],[.88*w,-.45*h],[.62*w,-.92*h],[.24*w,-1.1*h]];
  if(kind==='clumps'){// пряди клиньями: внешний край зубцами
    const o2=[];hl.forEach((p,i)=>{o2.push(p);if(i>=2&&i<=5){const q=hl[i+1];o2.push([(p[0]+q[0])/2+.22*w,(p[1]+q[1])/2-.05]);}});return sym([0,-1.46*h*v],o2,[0,-1.08*h]);}
  return sym([0,-1.46*h*v],hl,[0,-1.08*h]);}
function hairYBack(o){const w=o.hw||1,h=o.hh||1;return sym([0,-1.46*h],[[.6*w,-1.38*h],[1.02*w,-1.06*h],[1.12*w,-.5*h],[1.18*w,.4],[1.3*w,1.4],[1.46*w,2.4],[1.52*w,2.95],[1.2*w,2.82],[.9*w,2.95]],[0,2.95]);}
function hairM(o,kind){const w=o.hw||1,h=o.hh||1,v=o.hv||1;
  if(kind==='quiff')return [[-1.0*w,-.1*h],[-1.08*w,-.62*h],[-.96*w,-1.1*h],[-.6*w,-1.48*h*v],[.05*w,-1.62*h*v],[.7*w,-1.5*h*v],[1.06*w,-1.12*h],[1.08*w,-.6*h],[1.02*w,-.1*h],[.96*w,-.45*h],[.8*w,-.78*h],[.4*w,-.92*h],[-.05*w,-.98*h],[-.45*w,-.95*h],[-.8*w,-.76*h],[-.95*w,-.42*h]];
  if(kind==='slick')return [[-1.0*w,-.15*h],[-1.04*w,-.62*h],[-.9*w,-1.05*h],[-.5*w,-1.3*h],[.1*w,-1.36*h],[.65*w,-1.25*h],[1.0*w,-.98*h],[1.06*w,-.55*h],[1.0*w,-.15*h],[.94*w,-.5*h],[.75*w,-.8*h],[.3*w,-.98*h],[-.3*w,-1.0*h],[-.75*w,-.85*h],[-.95*w,-.5*h]];
  if(kind==='messy'){const r=[];for(let i=0;i<=16;i++){const a=Math.PI*(1.08-1.16*i/16),R=(1.12+(i%2?.18:0))*w;r.push([Math.cos(a)*R,-.35*h-Math.sin(a)*1.12*h*v]);}return r.concat([[.95*w,-.4*h],[.6*w,-.8*h],[.2*w,-.7*h],[-.2*w,-.85*h],[-.6*w,-.72*h],[-.95*w,-.45*h]]);}
  return [[-1.0*w,-.1*h],[-1.05*w,-.6*h],[-.92*w,-1.02*h],[-.55*w,-1.33*h*v],[0,-1.43*h*v],[.55*w,-1.36*h*v],[.96*w,-1.06*h],[1.06*w,-.6*h],[1.01*w,-.1*h],[.95*w,-.42*h],[.82*w,-.72*h],[.5*w,-.8*h],[.12*w,-.86*h],[-.25*w,-.92*h],[-.55*w,-.84*h],[-.82*w,-.7*h],[-.95*w,-.42*h]];}
function body(o){const nl=o.nl||1,nw=o.nw||(MX()?.42:.36),sw=o.sw||(MX()?2.45:2.3),y0=(o.hh||1)*.6,y1=y0+.95*nl;
  const B={neck:sp([[-nw*.9,y0],[nw*.9,y0],[nw,y1-.2],[nw*1.15,y1+.2],[-nw*1.15,y1+.2],[-nw,y1-.2]]),y1,
    body:sp([[-nw,y1],[-sw*.66,y1+.28],[-sw*.92,y1+.8],[-sw,y1+1.85],[-sw*1.02,y1+3.4],[sw*1.02,y1+3.4],[sw,y1+1.85],[sw*.92,y1+.8],[sw*.66,y1+.28],[nw,y1]])};
  if(MX()){B.shirt=pl([[-nw*1.2,y1-.06],[nw*1.2,y1-.06],[nw*.9,y1+1.5],[0,y1+1.8],[-nw*.9,y1+1.5]]);
    B.tie=pl([[-.13,y1+.16],[.13,y1+.16],[.21,y1+1.58],[0,y1+1.84],[-.21,y1+1.58]]);B.knot=pl([[-.17,y1-.03],[.17,y1-.03],[.13,y1+.2],[-.13,y1+.2]]);
    B.lapels=[-1,1].map(s=>pl([[s*nw*1.2,y1-.05],[s*(nw+.5),y1+.2],[s*(nw+.36),y1+.72],[s*(nw+.6),y1+.92],[s*.42,y1+1.9],[s*nw*1.0,y1+1.2]]));}
  else{B.top=pl([[-nw*1.2,y1+.05],[nw*1.2,y1+.05],[.2,y1+1.0],[0,y1+1.18],[-.2,y1+1.0]]);
    const fr=[];for(let i=0;i<=30;i++){const a=Math.PI*(1-i/30),b=1+.06*Math.sin(i*2.1);fr.push([Math.cos(a)*(nw+1.1)*b,y1+.2-Math.sin(a)*.38*b]);}
    const fi=[];for(let i=30;i>=0;i--){const a=Math.PI*(1-i/30);fi.push([Math.cos(a)*(nw+.6),y1+.33-Math.sin(a)*.12]);}
    B.fur=sp(fr.concat([[nw+1.26,y1+.4],[nw+.9,y1+.55]],fi,[[-(nw+.9),y1+.55],[-(nw+1.26),y1+.4]]));
    B.flaps=[-1,1].map(s=>pl([[s*nw*1.2,y1+.05],[s*(nw+.45),y1+.27],[s*(nw+.1),y1+.9],[s*.22,y1+.8]]));}
  return B;}

// ---------- палитры ----------
const C0={yu:{skin:'#f4d2bd',sh:'#dfa891',hair:'#211a1c',hi:'#4b3a3a',iris:'#5a3424',lip:'#c46a74',cloth:'#6b7046',clothSh:'#545833',fur:'#e9dbbd',top:'#1f1e25'},
          mx:{skin:'#efcbb1',sh:'#d5a68b',hair:'#28201e',hi:'#55453f',iris:'#4b6a86',lip:'#b0716c',cloth:'#3c4353',clothSh:'#2e3442',shirt:'#f2f0ea',tie:'#7a1f2b'}};
function pal(over){return Object.assign({},C0[WHO],over&&over[WHO]||{});}

// ---------- общий рисовальщик (каждый стиль подаёт свои формы и черты) ----------
function drawFig(c,o,P,R){// R: {line,lw,fill(k), face(c), postHair(c)}
  const lw=R.lw,LC=R.line;
  const F=(p,col,noLine)=>{if(col){c.fillStyle=col;c.fill(p);}if(LC&&!noLine){c.lineWidth=lw;c.strokeStyle=LC;c.stroke(p);}};
  const B=body(o),fp=facePts(o),face=o.poly?pl(fp):sp(fp);
  if(!MX())F(sp(hairYBack(o)),P.hair);
  F(B.body,P.cloth);if(R.clothShade)R.clothShade(B.body);
  if(MX()){F(B.shirt,P.shirt);F(B.tie,P.tie);F(B.knot,P.tie);for(const l of B.lapels)F(l,P.clothSh);}
  else{F(B.top,P.top);for(const l of B.flaps)F(l,P.clothSh);F(B.fur,P.fur);}
  F(B.neck,P.skin);if(R.neckShade)R.neckShade(B.neck);
  if(MX()&&o.ears!==false)for(const s of[-1,1]){const e=new Path2D();e.ellipse(s*(o.hw||1)*.99,.06,.17,.27,0,0,TAU);F(e,P.skin);}
  F(face,P.skin);
  c.save();c.clip(face);R.face(c,face,fp);c.restore();
  const hp=MX()?(o.poly?pl:sp)(hairM(o,o.hairM)):(o.poly?pl:sp)(hairY(o,o.hairY));
  F(hp,P.hair);if(R.hair)R.hair(c,hp);
  if(!MX()&&R.part!==false){c.beginPath();c.moveTo(0,-1.44*(o.hh||1)*(o.hv||1));c.lineTo(0,-1.09*(o.hh||1));c.lineWidth=lw||.02;c.strokeStyle=R.partC||'#0d0909';c.stroke();}
  return {face,hp,B};}
const shadeIn=(c,p,dx,dy,col,a)=>{c.save();c.clip(p);const q=new Path2D();q.rect(-6,-6,12,14);q.addPath(p,new DOMMatrix([1,0,0,1,dx,dy]));c.globalAlpha=a==null?1:a;c.fillStyle=col;c.fill(q,'evenodd');c.restore();};
function eyeAlmond(c,x,y,s,w,h,o){// o: iris, irisK, white, lid, lidW, hl, lash, crease, low
  const ic=[x-s*w*.85,y+h*.18],oc=[x+s*w,y-h*.1],shp=()=>{c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(x,y-h*1.25,oc[0],oc[1]);c.quadraticCurveTo(x,y+h*.95,ic[0],ic[1]);c.closePath();};
  shp();c.fillStyle=o.white||'#fbf7f1';c.fill();c.save();shp();c.clip();const ir=h*(o.irisK||.82),cx=x+s*.01*(o.look||0),cy=y+h*.05;
  if(o.grad){const g=c.createLinearGradient(0,cy-ir,0,cy+ir);g.addColorStop(0,o.grad[0]);g.addColorStop(1,o.grad[1]);c.fillStyle=g;}else c.fillStyle=o.iris;
  c.beginPath();c.arc(cx,cy,ir,0,TAU);c.fill();c.beginPath();c.arc(cx,cy,ir*(o.pupil||.46),0,TAU);c.fillStyle='#120a08';c.fill();
  if(o.red){c.beginPath();c.arc(cx+ir*.25,cy+ir*.35,ir*.32,0,TAU);c.fillStyle='rgba(230,60,70,.8)';c.fill();}
  if(o.hl){c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.arc(cx-ir*.38,cy-ir*.32,ir*o.hl,0,TAU);c.fill();if(o.hl>.25){c.beginPath();c.arc(cx+ir*.36,cy+ir*.42,ir*.12,0,TAU);c.fill();}}
  if(o.stripe){c.fillStyle='rgba(255,255,255,.85)';c.fillRect(cx-ir*.9,cy-ir*.15,ir*1.8,ir*.18);}
  c.fillStyle='rgba(110,60,50,.2)';c.fillRect(x-1,y-h*2,2,h*1.15);c.restore();
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(x,y-h*1.25,oc[0],oc[1]);c.lineWidth=o.lidW;c.strokeStyle=o.lid||'#1a1214';c.stroke();
  if(o.lash){c.beginPath();c.moveTo(oc[0]-s*.04,oc[1]);c.quadraticCurveTo(oc[0]+s*.07*o.lash,oc[1]-.01,oc[0]+s*.13*o.lash,oc[1]-.09*o.lash);c.stroke();}
  if(o.crease){c.beginPath();c.moveTo(ic[0]+s*w*.3,y-h*1.25);c.quadraticCurveTo(x,y-h*1.8,oc[0]-s*w*.1,y-h*.95);c.lineWidth=o.lidW*.35;c.strokeStyle=o.crease;c.stroke();}
  if(o.low){c.beginPath();c.moveTo(x,y+h*.82);c.quadraticCurveTo(x+s*w*.6,y+h*.75,oc[0],oc[1]+.01);c.lineWidth=o.lidW*.3;c.strokeStyle=o.low;c.stroke();}}
function brow(c,x,y,s,len,th,col,arch){c.beginPath();c.moveTo(x-s*len*.45,y+th*.4);c.quadraticCurveTo(x,y-th-arch,x+s*len*.55,y+.02);c.quadraticCurveTo(x,y+th*.3-arch,x-s*len*.45,y+th*1.4);c.closePath();c.fillStyle=col;c.fill();}

// ---------- 12 стилей ----------
const ST=[];
// 1. «3 гота» — буквально: большая голова, широкие скулы, острый подбородок, глаза огромные и низко, тонкая длинная шея, узкие плечи
ST.push({n:'«3 гота» — один в один',bg:'goth',post:'goth',draw(c){const mx=MX(),o={hw:1.08,hh:.9,cheek:1.02,chin:1,chinY:1.02,nl:1.35,nw:mx?.26:.22,sw:mx?1.5:1.35,hairY:'straight',hairM:'messy',hv:1.05};
  const P=pal({yu:{skin:'#f7e6dd',sh:'#e9c7bb',hair:'#1c1a26',hi:'#6a6676',lip:'#d86d7d',cloth:'#b8323e',clothSh:'#8e2430',top:'#b8323e',fur:'#b8323e'},mx:{skin:'#f4e0d4',hair:'#17151c',hi:'#5a5664',cloth:'#b8323e',clothSh:'#8e2430',shirt:'#3a3a40',tie:'#d6d2c8'}});
  drawFig(c,o,P,{line:'#5c4038',lw:.022,face(c){for(const s of[-1,1]){eyeAlmond(c,s*.44,.22,s,.3,.23,{iris:'#7a4a2a',irisK:.88,lidW:.05,lash:mx?0:1.5,hl:.3,red:1,low:'rgba(120,70,60,.8)'});brow(c,s*.44,-.12,s,.42,.03,'#3a2a2a',.03);}
    c.fillStyle='#c98b7a';for(const x of[-.04,.04]){c.beginPath();c.arc(x,.55,.016,0,TAU);c.fill();}
    c.fillStyle='rgba(240,140,150,.2)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*.55,.5,.18,.08,0,0,TAU);c.fill();}
    c.beginPath();c.moveTo(-.12,.73);c.quadraticCurveTo(0,.7,.12,.73);c.quadraticCurveTo(0,.8,-.12,.73);c.fillStyle=P.lip;c.fill();},
   hair(c,hp){c.save();c.clip(hp);c.lineWidth=.02;c.strokeStyle=P.hi;for(let i=-10;i<=10;i++){c.beginPath();c.moveTo(i*.11,-1.5);c.quadraticCurveTo(i*.14,0,i*.16,3);c.stroke();}c.restore();}});}});
// 2. Аниме 80-х: длинное узкое лицо, угловатая челюсть, глаза-щели с крупной радужкой и полосой блика, нос линией, объём волос клиньями, широкие плечи, тени фиолетовым
ST.push({n:'Аниме 80-х, city pop',bg:'neon',draw(c){const mx=MX(),o={hw:.84,hh:1.14,jaw:.9,chin:.5,poly:false,nl:.9,nw:mx?.4:.32,sw:mx?2.6:2.3,hairY:'clumps',hairM:'quiff',hv:1.12};
  const P=pal({yu:{hair:'#2a1838',hi:'#c06ad8',cloth:'#4a5a8a',clothSh:'#33406a',fur:'#e8d8f0',top:'#e0407a',sh:'#c88aa8'},mx:{hair:'#1a1424',hi:'#a070d0',cloth:'#5a4a7a',clothSh:'#3e3058',sh:'#c08aa8'}});
  drawFig(c,o,P,{line:'#2a1830',lw:.024,clothShade(p){shadeIn(c,p,-.5,0,'rgba(40,20,70,.55)');},neckShade(p){shadeIn(c,p,0,.4,'#b07a9a');},
   face(c,f){shadeIn(c,f,-.32,0,'rgba(150,80,150,.45)');for(const s of[-1,1]){eyeAlmond(c,s*.36,-.08,s,.27,mx?.09:.12,{iris:mx?'#4a6ab0':'#7a3a9a',irisK:1.05,lidW:.04,hl:.18,stripe:1,lash:mx?0:.8,low:'rgba(80,40,80,.6)'});brow(c,s*.36,-.32,s,.42,mx?.04:.025,P.hair,mx?-.02:.02);}
    c.beginPath();c.moveTo(.02,-.02);c.lineTo(.1,.36);c.lineTo(0,.4);c.lineWidth=.022;c.strokeStyle='#a05a7a';c.stroke();
    c.beginPath();c.moveTo(-.16,.66);c.lineTo(.16,.66);c.lineWidth=.025;c.strokeStyle='#8a2a4a';c.stroke();if(!mx){c.beginPath();c.moveTo(-.1,.7);c.quadraticCurveTo(0,.76,.1,.7);c.strokeStyle='#d04a7a';c.stroke();}},
   hair(c,hp){c.save();c.clip(hp);c.fillStyle=P.hi;c.globalAlpha=.6;c.beginPath();c.moveTo(-.9,-1.0);c.lineTo(-.2,-1.35);c.lineTo(-.5,-.95);c.lineTo(.3,-1.3);c.lineTo(.1,-1.0);c.lineTo(.8,-1.1);c.lineTo(.7,-1.0);c.closePath();c.fill();c.restore();}});}});
// 3. Манхва/вебтун: длинное V-лицо, крупные стеклянные глаза с градиентом, крошечный нос, глянец волос полосой, мягкие тени
ST.push({n:'Манхва, вебтун',bg:'pastel',draw(c){const mx=MX(),o={hw:.9,hh:1.12,chin:1,jaw:.2,nl:1.15,nw:mx?.34:.27,sw:mx?2.2:1.9,hairY:'straight',hairM:'slick'};
  const P=pal({yu:{skin:'#fbe3d6',sh:'#f0bfb0',hair:'#2b2230',lip:'#e88090'},mx:{skin:'#f7dccd',sh:'#e8b8a4',hair:'#221c26'}});
  drawFig(c,o,P,{line:'#7a5a5a',lw:.016,neckShade(p){shadeIn(c,p,0,.35,P.sh);},clothShade(p){shadeIn(c,p,-.4,0,P.clothSh,.8);},
   face(c,f){const g=c.createRadialGradient(-.3,-.3,.1,0,0,1.3);g.addColorStop(0,'rgba(255,255,255,.25)');g.addColorStop(1,'rgba(220,140,130,.25)');c.fillStyle=g;c.fillRect(-2,-2,4,4);
    for(const s of[-1,1]){eyeAlmond(c,s*.37,.02,s,.29,mx?.15:.2,{grad:mx?['#1a2a4a','#6a9ad0']:['#2a1418','#c0705a'],irisK:.9,pupil:.38,lidW:.045,hl:.32,lash:mx?0:1.1,low:'rgba(150,90,90,.6)'});brow(c,s*.37,-.26,s,.4,mx?.035:.02,'#3a2e36',.02);}
    c.beginPath();c.moveTo(.03,.38);c.lineTo(-.02,.41);c.lineWidth=.02;c.strokeStyle='#c08070';c.stroke();
    const lg=c.createLinearGradient(0,.6,0,.74);lg.addColorStop(0,P.lip);lg.addColorStop(1,'rgba(255,200,200,.6)');c.beginPath();c.moveTo(-.13,.65);c.quadraticCurveTo(0,.62,.13,.65);c.quadraticCurveTo(0,.74,-.13,.65);c.fillStyle=lg;c.fill();
    c.fillStyle='rgba(250,140,150,.18)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*.5,.32,.2,.09,0,0,TAU);c.fill();}},
   hair(c,hp){c.save();c.clip(hp);c.lineWidth=.07;c.strokeStyle='rgba(255,255,255,.3)';c.beginPath();c.arc(0,-.3,.98,-2.6,-.5);c.stroke();c.lineWidth=.015;c.strokeStyle='rgba(255,255,255,.2)';for(let i=-6;i<=6;i++){c.beginPath();c.moveTo(i*.15,-1.4);c.quadraticCurveTo(i*.18,-.2,i*.2,2.8);c.stroke();}c.restore();}});}});
// 4. Живопись гуашью: реальные пропорции (глаза в середине головы, маленькие), плоскости тени, без контура, мазки
ST.push({n:'Гуашь, почти реализм',bg:'paint',post:'brush',draw(c){const mx=MX(),o={hw:.9,hh:1.2,jaw:.55,chin:.25,cheek:.95,nl:.95,nw:mx?.44:.36,sw:mx?2.5:2.2};
  const P=pal({yu:{skin:'#e8bfa4',sh:'#c08a72',hair:'#241c1c',cloth:'#5e6440',clothSh:'#454a2c'},mx:{skin:'#e2b597',sh:'#b4806a',hair:'#2a201c',cloth:'#353b48'}});
  drawFig(c,o,P,{line:null,lw:0,clothShade(p){shadeIn(c,p,-.6,0,'rgba(20,20,30,.4)');},neckShade(p){shadeIn(c,p,0,.45,P.sh);},
   face(c,f){shadeIn(c,f,-.35,.05,P.sh,.85);// плоскости: лоб светлее, под скулой, под носом, под губой
    c.fillStyle='rgba(255,236,220,.35)';c.beginPath();c.ellipse(-.15,-.55,.55,.3,0,0,TAU);c.fill();
    c.fillStyle='rgba(150,90,70,.35)';c.beginPath();c.moveTo(.5,.1);c.quadraticCurveTo(.75,.3,.55,.55);c.quadraticCurveTo(.6,.3,.5,.1);c.fill();
    for(const s of[-1,1]){c.fillStyle='rgba(140,90,75,.35)';c.beginPath();c.ellipse(s*.38,-.1,.2,.09,0,0,TAU);c.fill();
      eyeAlmond(c,s*.38,-.08,s,.19,.075,{iris:P.iris,irisK:.95,lidW:.03,lid:'#3a2420',hl:.15,crease:'rgba(110,60,50,.7)',low:'rgba(130,80,70,.5)',white:'#efe3d8'});brow(c,s*.38,-.3,s,.4,mx?.05:.03,mx?'#2a1e1a':'#3a2a26',.02);}
    c.fillStyle='rgba(150,90,70,.5)';c.beginPath();c.moveTo(.06,-.05);c.quadraticCurveTo(.16,.25,.13,.4);c.lineTo(.04,.42);c.closePath();c.fill();
    c.fillStyle='rgba(110,60,50,.6)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*.07,.43,.045,.025,0,0,TAU);c.fill();}
    c.fillStyle=P.lip;c.beginPath();c.moveTo(-.2,.6);c.quadraticCurveTo(0,.56,.2,.6);c.quadraticCurveTo(0,.7,-.2,.6);c.fill();c.fillStyle='rgba(90,40,40,.6)';c.fillRect(-.18,.598,.36,.012);
    c.fillStyle='rgba(150,90,70,.3)';c.beginPath();c.ellipse(0,.78,.16,.05,0,0,TAU);c.fill();
    if(mx){c.fillStyle='rgba(70,60,70,.12)';c.beginPath();c.ellipse(0,.72,.6,.32,0,0,TAU);c.fill();}},
   hair(c,hp){c.save();c.clip(hp);for(let i=0;i<60;i++){c.strokeStyle=`rgba(${80+rn(i)*60|0},${60+rn(i+1)*40|0},${55+rn(i+2)*40|0},.25)`;c.lineWidth=.03+rn(i+3)*.04;c.beginPath();const x=(rn(i+4)-.5)*2.6;c.moveTo(x,-1.5);c.quadraticCurveTo(x*1.1,0,x*1.2,3);c.stroke();}c.restore();}});}});
// 5. Нуар (Миньола): угловатые многоугольники, полголовы в чёрном, глаза-щели, тяжёлые брови, красный акцент
ST.push({n:'Нуар, рубленая тень',bg:'noir',draw(c){const mx=MX(),o={hw:.98,hh:1.06,jaw:1,chin:.1,poly:true,nl:.75,nw:mx?.48:.38,sw:mx?2.6:2.3};
  const P=pal({yu:{skin:'#e9dcc6',hair:'#0d0c10',cloth:'#2a2a30',clothSh:'#0d0c10',fur:'#e9dcc6',top:'#b3262e',lip:'#b3262e'},mx:{skin:'#e9dcc6',hair:'#0d0c10',cloth:'#2a2a30',clothSh:'#0d0c10',shirt:'#e9dcc6',tie:'#b3262e'}});
  drawFig(c,o,P,{line:'#0d0c10',lw:.035,clothShade(p){shadeIn(c,p,-.7,0,'#0d0c10');},neckShade(p){shadeIn(c,p,-.2,.5,'#0d0c10');},
   face(c){c.fillStyle='#0d0c10';c.beginPath();c.moveTo(.08,-1.2);c.lineTo(1.2,-1.2);c.lineTo(1.2,1.2);c.lineTo(.25,1.2);c.lineTo(.08,.72);c.lineTo(.2,.5);c.lineTo(.04,.4);c.lineTo(.14,.0);c.closePath();c.fill();
    c.beginPath();c.moveTo(-.65,-.2);c.lineTo(-.15,-.16);c.lineTo(-.2,-.08);c.lineTo(-.6,-.1);c.closePath();c.fill();
    c.fillStyle='#e9dcc6';c.beginPath();c.moveTo(-.55,-.04);c.lineTo(-.2,-.06);c.lineTo(-.28,.0);c.lineTo(-.5,.01);c.closePath();c.fill();c.fillStyle='#0d0c10';c.fillRect(-.42,-.05,.07,.05);
    c.fillStyle='#e9dcc6';c.beginPath();c.moveTo(.55,-.04);c.lineTo(.22,-.06);c.lineTo(.3,.0);c.lineTo(.5,.01);c.closePath();c.fill();
    c.fillStyle='#0d0c10';c.beginPath();c.moveTo(-.2,.6);c.lineTo(.15,.6);c.lineTo(.1,.64);c.lineTo(-.18,.64);c.closePath();c.fill();
    if(!mx){c.fillStyle='#b3262e';c.beginPath();c.moveTo(-.2,.6);c.lineTo(.08,.6);c.lineTo(.02,.68);c.lineTo(-.16,.66);c.closePath();c.fill();}}});}});
// 6. Резиновый шланг 30-х: круглая голова, глаза-пироги, маленький нос-фасолина, широкая улыбка, чёрно-белое
ST.push({n:'Мульт 30-х, глаза-пироги',bg:'hose',post:'film',draw(c){const mx=MX(),o={hw:1.12,hh:.98,jaw:0,chin:0,cheek:1.05,nl:.7,nw:mx?.3:.26,sw:mx?2.0:1.8,hairM:'quiff',hv:.95};
  const P=pal({yu:{skin:'#f2ead8',hair:'#151515',cloth:'#151515',clothSh:'#151515',fur:'#f2ead8',top:'#f2ead8',lip:'#151515'},mx:{skin:'#f2ead8',hair:'#151515',cloth:'#151515',clothSh:'#151515',shirt:'#f2ead8',tie:'#151515'}});
  drawFig(c,o,P,{line:'#151515',lw:.04,face(c){for(const s of[-1,1]){c.fillStyle='#fff';c.beginPath();c.ellipse(s*.2,-.1,.17,.3,0,0,TAU);c.fill();c.lineWidth=.035;c.strokeStyle='#151515';c.stroke();
      c.fillStyle='#151515';c.beginPath();c.moveTo(s*.2,0);c.ellipse(s*.2,0,.1,.17,0,-Math.PI*.4,Math.PI*1.6);c.closePath();c.fill();
      if(!mx){c.lineWidth=.03;for(const k of[-.6,0,.6]){c.beginPath();c.moveTo(s*.2+k*.12,-.38);c.lineTo(s*(.2+k*.18)+s*.03,-.5);c.stroke();}}}
    c.fillStyle='#151515';c.beginPath();c.ellipse(0,.24,.11,.07,0,0,TAU);c.fill();
    c.beginPath();c.moveTo(-.4,.42);c.quadraticCurveTo(0,.85,.4,.42);c.quadraticCurveTo(0,.62,-.4,.42);c.fill();c.fillStyle='#e05a6a';c.beginPath();c.ellipse(0,.62,.12,.06,0,0,TAU);c.fill();}});}});
// 7. Пиксель-арт — рисунок флэт, потом в пиксели
ST.push({n:'Пиксель-арт',bg:'pixel',post:'pixel',draw(c){const mx=MX(),o={hw:1.0,hh:1.0,jaw:.3,chin:.3,nl:.8,nw:mx?.42:.34,hairM:'side'};
  const P=pal({});drawFig(c,o,P,{line:'#1a1418',lw:.05,face(c,f){shadeIn(c,f,-.25,0,P.sh);for(const s of[-1,1]){c.fillStyle='#fff';c.fillRect(s*.38-.13,-.1,.26,.16);c.fillStyle=P.iris;c.fillRect(s*.38-.05,-.1,.12,.16);c.fillStyle='#1a1418';c.fillRect(s*.38-.16,-.16,.32,.06);c.fillRect(s*.38-.15,-.34,.3,.06);}
    c.fillStyle=P.sh;c.fillRect(-.02,.15,.1,.25);c.fillStyle=P.lip;c.fillRect(-.16,.58,.32,.07);}});}});
// 8. Низкополигональный: грани по свету
ST.push({n:'Low-poly, грани',bg:'poly',post:'poly',draw(c){const mx=MX(),o={hw:.92,hh:1.12,jaw:.7,chin:.4,poly:true,nl:.9,nw:mx?.44:.34,hairM:'slick'};
  const P=pal({});drawFig(c,o,P,{line:null,lw:0,clothShade(p){shadeIn(c,p,-.5,0,P.clothSh);},neckShade(p){shadeIn(c,p,0,.4,P.sh);},
   face(c,f){shadeIn(c,f,-.4,0,P.sh);c.fillStyle='rgba(255,240,230,.3)';c.beginPath();c.moveTo(-.6,-.9);c.lineTo(.2,-1);c.lineTo(-.1,-.3);c.closePath();c.fill();
    for(const s of[-1,1]){c.fillStyle='#2a1e1e';c.beginPath();c.moveTo(s*.2,-.06);c.lineTo(s*.56,-.12);c.lineTo(s*.5,-.02);c.lineTo(s*.26,.0);c.closePath();c.fill();c.fillStyle=P.iris;c.beginPath();c.moveTo(s*.34,-.08);c.lineTo(s*.44,-.09);c.lineTo(s*.42,-.01);c.lineTo(s*.35,-.01);c.closePath();c.fill();
      c.fillStyle=P.hair;c.beginPath();c.moveTo(s*.16,-.28);c.lineTo(s*.62,-.36);c.lineTo(s*.6,-.3);c.lineTo(s*.18,-.22);c.closePath();c.fill();}
    c.fillStyle=P.sh;c.beginPath();c.moveTo(0,-.05);c.lineTo(.14,.38);c.lineTo(-.04,.42);c.closePath();c.fill();
    c.fillStyle=P.lip;c.beginPath();c.moveTo(-.2,.62);c.lineTo(0,.58);c.lineTo(.2,.62);c.lineTo(0,.7);c.closePath();c.fill();}});}});
// 9. Одна линия: контур без заливки, одна непрерывная тонкая линия, одно цветовое пятно
ST.push({n:'Одна линия + пятно',bg:'oneline',draw(c){const mx=MX(),o={hw:.9,hh:1.12,jaw:.4,chin:.4,nl:1.0,nw:mx?.4:.32,hairM:'quiff'};
  c.fillStyle=mx?'#c9433a':'#e7a4a0';c.beginPath();c.ellipse(.35,.3,.95,1.2,.3,0,TAU);c.globalAlpha=.55;c.fill();c.globalAlpha=1;
  const bgc='rgba(247,244,236,.82)',P={skin:bgc,sh:bgc,hair:bgc,cloth:bgc,clothSh:bgc,fur:bgc,top:bgc,shirt:bgc,tie:mx?'#c9433a':bgc,iris:'#222',lip:'#c9433a'};
  drawFig(c,o,P,{line:'#1c1c1c',lw:.018,part:false,face(c){c.lineWidth=.018;c.strokeStyle='#1c1c1c';for(const s of[-1,1]){c.beginPath();c.moveTo(s*.2,-.06);c.quadraticCurveTo(s*.38,-.16,s*.58,-.08);c.stroke();c.beginPath();c.arc(s*.39,-.04,.05,0,TAU);c.fillStyle='#1c1c1c';c.fill();c.beginPath();c.moveTo(s*.18,-.3);c.quadraticCurveTo(s*.4,-.4,s*.64,-.3);c.stroke();}
    c.beginPath();c.moveTo(-.18,-.3);c.quadraticCurveTo(0,-.2,.04,.1);c.quadraticCurveTo(.14,.36,.06,.42);c.quadraticCurveTo(0,.44,-.06,.4);c.stroke();
    c.beginPath();c.moveTo(-.2,.62);c.quadraticCurveTo(0,.58,.2,.62);c.quadraticCurveTo(0,.7,-.2,.62);c.fillStyle='#c9433a';c.fill();}});}});
// 10. Укиё-э: вытянутое белое лицо, глаза тонкими косыми линиями высоко, нос крючком, маленькие алые губы, волосы с линиями гребня
ST.push({n:'Укиё-э, гравюра',bg:'ukiyo',post:'wood',draw(c){const mx=MX(),o={hw:.8,hh:1.22,jaw:.2,chin:.5,cheek:.9,nl:.9,nw:mx?.38:.3,sw:mx?2.4:2.1,hairM:'slick'};
  const P=pal({yu:{skin:'#f6efe2',hair:'#141414',cloth:'#2d4a6e',clothSh:'#1d3350',fur:'#c9a46a',top:'#b23a2a',lip:'#c0282a'},mx:{skin:'#efe0c8',hair:'#141414',cloth:'#2d4a6e',clothSh:'#1d3350',shirt:'#f6efe2',tie:'#b23a2a'}});
  drawFig(c,o,P,{line:'#2a1e18',lw:.014,clothShade(p){c.save();c.clip(p);c.strokeStyle='rgba(255,255,255,.25)';c.lineWidth=.03;for(let i=-10;i<10;i++){c.beginPath();c.arc(i*.4,3,.3,Math.PI,0);c.stroke();}c.restore();},
   face(c){for(const s of[-1,1]){c.lineWidth=.02;c.strokeStyle='#141414';c.beginPath();c.moveTo(s*.15,-.12);c.quadraticCurveTo(s*.32,-.2,s*.5,-.22);c.stroke();c.beginPath();c.moveTo(s*.22,-.13);c.quadraticCurveTo(s*.34,-.16,s*.44,-.18);c.lineWidth=.035;c.stroke();
      c.lineWidth=.016;c.beginPath();c.moveTo(s*.15,-.45);c.quadraticCurveTo(s*.32,-.52,s*.48,-.46);c.stroke();}
    c.lineWidth=.016;c.beginPath();c.moveTo(-.02,-.1);c.quadraticCurveTo(.0,.3,-.08,.38);c.quadraticCurveTo(-.02,.42,.04,.4);c.stroke();
    c.fillStyle=P.lip;c.beginPath();c.ellipse(0,.62,.07,.035,0,0,TAU);c.fill();},
   hair(c,hp){c.save();c.clip(hp);c.strokeStyle='rgba(200,200,200,.25)';c.lineWidth=.008;for(let i=-40;i<=40;i++){c.beginPath();c.moveTo(i*.035,-1.6);c.quadraticCurveTo(i*.045,0,i*.05,3);c.stroke();}c.restore();}});}});
// 11. Аппликация из бумаги: рваные края, тени под слоями, глаза-кружки
ST.push({n:'Аппликация из бумаги',bg:'paper',post:'paper',draw(c){const mx=MX(),o={hw:1.0,hh:1.05,jaw:.4,chin:.3,poly:false,nl:.85,hairM:'messy'};
  const P=pal({yu:{cloth:'#7a8a4a',fur:'#f0e4c8',top:'#2a2a34',lip:'#d0505a'},mx:{cloth:'#46506a',tie:'#c83a3a'}});
  c.shadowColor='rgba(60,40,20,.35)';c.shadowOffsetX=4;c.shadowOffsetY=5;c.shadowBlur=2;
  drawFig(c,o,P,{line:null,lw:0,face(c,f){c.shadowColor='transparent';c.fillStyle=P.sh;c.beginPath();c.ellipse(-.6,.3,.25,.12,0,0,TAU);c.ellipse(.6,.3,.25,.12,0,0,TAU);c.globalAlpha=.6;c.fill();c.globalAlpha=1;
    for(const s of[-1,1]){c.fillStyle='#fff';c.beginPath();c.arc(s*.38,-.05,.16,0,TAU);c.fill();c.fillStyle='#2a1e1e';c.beginPath();c.arc(s*.38+s*.02,-.03,.08,0,TAU);c.fill();c.fillStyle=P.hair;c.fillRect(s*.38-.18,-.34,.36,.07);}
    c.fillStyle=P.sh;c.beginPath();c.moveTo(0,.05);c.lineTo(.14,.4);c.lineTo(-.1,.4);c.closePath();c.fill();
    c.fillStyle=P.lip;c.beginPath();c.ellipse(0,.64,.2,.07,0,0,TAU);c.fill();}});
  c.shadowColor='transparent';}});
// 12. Взрослый мультсериал: глаза — два больших белых круга, длинный нос, неправильный прикус, плоские яркие цвета
ST.push({n:'Мультсериал для взрослых',bg:'sitcom',draw(c){const mx=MX(),o={hw:.92,hh:1.18,jaw:.5,chin:.0,chinY:1.08,nl:.8,nw:mx?.3:.26,sw:mx?2.0:1.8,hairM:'side'};
  const P=pal({yu:{skin:'#ffd7a8',hair:'#2a1a2a',cloth:'#8a9a3a',fur:'#fff0c8',top:'#3a2a4a'},mx:{skin:'#ffd7a8',hair:'#3a2a1a',cloth:'#3a4a7a',tie:'#d03030'}});
  drawFig(c,o,P,{line:'#151515',lw:.04,face(c){c.fillStyle='rgba(200,140,90,.35)';c.beginPath();c.ellipse(0,.78,.55,.3,0,0,TAU);c.fill();
    for(const s of[-1,1]){c.fillStyle='#fff';c.beginPath();c.arc(s*.2,-.15,.24,0,TAU);c.fill();c.lineWidth=.035;c.strokeStyle='#151515';c.stroke();c.fillStyle='#151515';c.beginPath();c.arc(s*.2+.04,-.12,.05,0,TAU);c.fill();
      if(!mx){c.beginPath();c.moveTo(s*.05,-.36);c.lineTo(s*.0,-.46);c.moveTo(s*.2,-.4);c.lineTo(s*.2,-.5);c.moveTo(s*.36,-.35);c.lineTo(s*.42,-.44);c.stroke();}}
    c.fillStyle=P.skin;c.beginPath();c.moveTo(-.06,-.02);c.quadraticCurveTo(.05,.4,-.14,.46);c.quadraticCurveTo(-.28,.5,-.22,.36);c.lineTo(-.06,.2);c.closePath();c.fill();c.lineWidth=.035;c.strokeStyle='#151515';c.stroke();
    c.beginPath();c.moveTo(-.3,.66);c.quadraticCurveTo(0,.76,.28,.62);c.stroke();c.fillStyle='#fff';c.fillRect(-.12,.64,.1,.07);c.strokeRect(-.12,.64,.1,.07);}});}});

// ---------- фоны и обработка ----------
function bgCell(c,k,x,y,w,h){
  const solid={neon:null,pastel:'#f6e6ea',paint:'#cfc3ae',noir:'#e7dcc6',hose:'#e6dfcc',pixel:'#7aa0c8',poly:'#9bb0b8',oneline:'#f7f4ec',ukiyo:'#ecdcb8',paper:'#e8d5b5',sitcom:'#8fd0e8'};
  if(k==='goth'){c.fillStyle=lg(c,0,y,0,y+h,[[0,'#2a2436'],[.6,'#4a3a40'],[1,'#2a2028']]);c.fillRect(x,y,w,h);
    for(let i=0;i<9;i++){const bx=x+rn(i+(MX()?50:0))*w,by=y+rn(i+20)*h*.7,r=30+rn(i+40)*55;c.fillStyle=rg(c,bx,by,0,bx,by,r,[[0,'rgba(255,214,150,.45)'],[1,'rgba(255,214,150,0)']]);c.fillRect(bx-r,by-r,2*r,2*r);}
    c.fillStyle='rgba(120,200,140,.22)';c.fillRect(x+w*.08,y+h*.12,w*.22,h*.18);c.fillStyle='rgba(200,80,80,.22)';c.fillRect(x+w*.7,y+h*.1,w*.2,h*.16);return;}
  if(k==='neon'){c.fillStyle=lg(c,0,y,0,y+h,[[0,'#ff5fa8'],[.55,'#7a3ad8'],[1,'#1a1048']]);c.fillRect(x,y,w,h);c.strokeStyle='rgba(255,255,255,.25)';c.lineWidth=2;for(let i=0;i<6;i++){c.beginPath();c.moveTo(x,y+h*.6+i*22);c.lineTo(x+w,y+h*.6+i*22);c.stroke();}return;}
  c.fillStyle=solid[k]||'#e8dfcc';c.fillRect(x,y,w,h);
  if(k==='noir'){c.fillStyle='#b3262e';c.beginPath();c.arc(x+w*.7,y+h*.28,w*.3,0,TAU);c.fill();}
  if(k==='paint'){for(let i=0;i<40;i++){c.fillStyle=`rgba(${150+rn(i)*60|0},${140+rn(i+1)*50|0},${120+rn(i+2)*40|0},.25)`;c.fillRect(x+rn(i+3)*w,y+rn(i+4)*h,30+rn(i+5)*60,10+rn(i+6)*20);}}
  if(k==='ukiyo'){c.fillStyle='#d6b98a';c.beginPath();c.arc(x+w*.8,y+h*.18,w*.12,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.7)';c.fillRect(x+w*.08,y+h*.06,w*.08,h*.3);c.strokeStyle='#2a1e18';c.lineWidth=1.5;c.strokeRect(x+w*.08,y+h*.06,w*.08,h*.3);}
  if(k==='sitcom'){c.fillStyle='#f0c860';c.fillRect(x,y+h*.75,w,h*.25);}
  if(k==='pixel'){c.fillStyle='#5a80a8';for(let i=0;i<8;i++)c.fillRect(x+rn(i)*w,y+rn(i+9)*h*.5,24,8);}
}
function postCell(c,k,x,y,w,h){if(!k)return;
  if(k==='pixel'){const s=7,tw=Math.ceil(w/s),th=Math.ceil(h/s),t=mk(tw,th),tx=t.getContext('2d');tx.imageSmoothingEnabled=true;tx.drawImage(c.canvas,x,y,w,h,0,0,tw,th);
    const d=tx.getImageData(0,0,tw,th);for(let i=0;i<d.data.length;i+=4)for(let q=0;q<3;q++)d.data[i+q]=Math.round(d.data[i+q]/48)*48;tx.putImageData(d,0,0);
    c.save();c.imageSmoothingEnabled=false;c.drawImage(t,0,0,tw,th,x,y,tw*s,th*s);c.restore();return;}
  if(k==='poly'){const src=c.getImageData(x,y,w,h),sd=src.data,g=18,cols=Math.ceil(w/g)+1,rows=Math.ceil(h/g)+1,pts=[];
    for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)pts.push([x+i*g+(i&&i<cols-1?(rn(i*7+j*13)-.5)*g*.7:0),y+j*g+(j&&j<rows-1?(rn(i*11+j*3)-.5)*g*.7:0)]);
    const P=(i,j)=>pts[j*cols+i];c.save();c.beginPath();c.rect(x,y,w,h);c.clip();
    for(let j=0;j<rows-1;j++)for(let i=0;i<cols-1;i++){for(const tri of [[P(i,j),P(i+1,j),P(i,j+1)],[P(i+1,j),P(i+1,j+1),P(i,j+1)]]){const cx=K(Math.round((tri[0][0]+tri[1][0]+tri[2][0])/3-x),0,w-1),cy=K(Math.round((tri[0][1]+tri[1][1]+tri[2][1])/3-y),0,h-1),o=(cy*w+cx)*4,sh=(i+j)%2?1.05:.95;
      c.fillStyle=`rgb(${K(sd[o]*sh,0,255)|0},${K(sd[o+1]*sh,0,255)|0},${K(sd[o+2]*sh,0,255)|0})`;c.beginPath();c.moveTo(...tri[0]);c.lineTo(...tri[1]);c.lineTo(...tri[2]);c.closePath();c.fill();c.strokeStyle=c.fillStyle;c.lineWidth=.6;c.stroke();}}c.restore();return;}
  const img=c.getImageData(x,y,w,h),d=img.data;
  if(k==='goth'){const src=new Uint8ClampedArray(d);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const o=(j*w+i)*4,dx=i/w-.5,dy=j/h-.5,r2=dx*dx+dy*dy,s=Math.round(r2*14);
      d[o]=src[(j*w+K(i+s,0,w-1))*4];d[o+2]=src[(j*w+K(i-s,0,w-1))*4+2];const v=1-r2*1.6,n=(rn(i*1.3+j*7.7)-.5)*26,t=(Math.sin((i+j*.6)*.9)+1)*.05;
      for(let q=0;q<3;q++)d[o+q]=(d[o+q]*(1-t))*v+n;d[o]=Math.min(255,d[o]*1.04+6);}}
  else for(let j=0;j<h;j++)for(let i=0;i<w;i++){const o=(j*w+i)*4,n=rn(i*.7+j*13.1);
    if(k==='film'){const v=.55+.45*(1-((i/w-.5)**2+(j/h-.5)**2)*2);for(let q=0;q<3;q++)d[o+q]=d[o+q]*v+(n-.5)*40;d[o]+=10;d[o+2]-=12;}
    if(k==='brush'||k==='paper'||k==='wood'){const a=k==='wood'?(Math.sin(j*.35+Math.sin(i*.02)*4)+1)*7:0;for(let q=0;q<3;q++)d[o+q]+=(n-.5)*(k==='brush'?30:18)-a;}}
  c.putImageData(img,x,y);
  if(k==='goth'){c.save();c.globalCompositeOperation='screen';c.filter='blur(10px)';c.globalAlpha=.35;c.drawImage(c.canvas,x,y,w,h,x,y,w,h);c.restore();}
}
function fcell2(c,x,y,w,h,S){c.save();rr(c,x,y,w,h,20);c.clip();bgCell(c,S.bg,x,y,w,h);
  c.save();c.translate(x+w/2,y+h*.4);const u=S.bg==='goth'?68:60;c.scale(u,u);c.lineJoin='round';c.lineCap='round';S.draw(c);c.restore();
  if(S.bg==='goth')txt(c,MX()?'МАКС':'ЮЛЯ',x+w/2,y+h*.09,{font:'900 40px Rub',fill:'#ff7aa8'});
  postCell(c,S.post,x,y,w,h);c.restore();
  rr(c,x,y,w,h,20);c.lineWidth=3;c.strokeStyle='#2a1c1b';c.stroke();
  const bw=Math.min(w-20,S.n.length*13.5+30);rr(c,x+10,y+h-46,bw,34,17);c.fillStyle='rgba(30,22,20,.9)';c.fill();txt(c,S.n,x+10+bw/2,y+h-29,{font:'800 18px Rub',fill:'#f3ead8'});}
CLIP.draw=(c,t)=>{c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  txt(c,(MX()?'МАКС':'ЮЛЯ')+' · 12 разных стилей',540,52,{font:'900 40px Rub',fill:'#2a1c1b'});
  txt(c,'у каждого своё строение лица и своя подача · 1 — как «3 гота»',540,98,{font:'700 22px Rub',fill:'#6b5446'});
  const W=338,H=436,X=[16,371,726];ST.forEach((S,i)=>fcell2(c,X[i%3],130+Math.floor(i/3)*(H+12),W,H,S));};
