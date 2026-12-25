// Лица Юли и Макса в 12 стилях (10.12; Андрей: «опять уроды — сделай их норм и ещё лиц 10 из разных скиллов,
// разных стилей, и 1 литералли как в 3 готе»). Один рисунок лица (геометрия), у каждого стиля своя
// подача: линия, заливка, тени, глаза, фактура (приёмы из claude-drawing, huashu, Lemo — переписаны на canvas).
//   лист Юли:  node render.mjs faces yu <папка> shots 0      лист Макса: … faces mx …
const FSTY=Q.get('style')||'yu';
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const FL=(v,a,b)=>v<a?a:v>b?b:v;
function frn(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function fcr(pts,close){const p=new Path2D(),n=pts.length,P=i=>close===false?pts[FL(i,0,n-1)]:pts[(i+n)%n];
  p.moveTo(pts[0][0],pts[0][1]);const m=close===false?n-1:n;
  for(let i=0;i<m;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);p.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  if(close!==false)p.closePath();return p;}
const mir=pts=>pts.concat(pts.slice().reverse().map(([x,y])=>[-x,y]));// правая половина → вся фигура

// ---------- геометрия: единица — полуширина лица ----------
// g — тип лица по стилю: {eye: размер глаза, ey: открытость, chin: острота подбородка, real: 0..1}
function geo(who,g){const mx=who==='mx',chin=g.chin||0,G={mx};
  // лицо: правая половина сверху вниз
  const fh=mx?[[0,-1.08],[.6,-.98],[.93,-.6],[.99,-.12],[.95,.3],[.84,.58],[.58-.1*chin,.84],[.3-.08*chin,.97],[0,1.0]]
             :[[0,-1.06],[.6,-.97],[.92,-.6],[.96,-.15],[.9,.24],[.72,.56],[.44-.12*chin,.82],[.2-.08*chin,.95],[0,.98]];
  const R=fh.slice(1,-1);G.face=fcr([fh[0],...R,fh[fh.length-1],...R.slice().reverse().map(([x,y])=>[-x,y])]);
  G.facePts=fh;
  G.neck=fcr([[-.36,.55],[.36,.55],[mx?.42:.34,1.25],[mx?.5:.42,1.75],[-(mx?.5:.42),1.75],[-(mx?.42:.34),1.25]]);
  // глаза
  const es=g.eye||1,eo=g.ey||1;G.eyes=[-1,1].map(s=>({s,x:s*(mx?.41:.39),y:mx?-.02:.0,w:(mx?.25:.27)*es,h:(mx?.12:.16)*es*eo}));
  G.brows=[-1,1].map(s=>mx?[[s*.14,-.3],[s*.4,-.36],[s*.66,-.3]]:[[s*.15,-.28],[s*.42,-.36],[s*.66,-.3]]);
  G.nose={tip:[0,mx?.4:.36],top:[0,mx?.02:.06],w:mx?.13:.1};
  G.mouth={y:mx?.64:.6,w:mx?.24:.2};
  G.ears=mx?[-1,1].map(s=>({s,x:s*.99,y:.06})):[];
  if(mx){
    G.hairBack=null;
    G.hair=fcr([[-1.0,-.1],[-1.05,-.6],[-.92,-1.02],[-.55,-1.33],[0,-1.43],[.55,-1.36],[.96,-1.06],[1.06,-.6],[1.01,-.1],[.95,-.42],[.82,-.72],[.5,-.8],[.12,-.86],[-.25,-.92],[-.55,-.84],[-.82,-.7],[-.95,-.42]]);
    G.hairLines=[[[-.7,-1.12],[.2,-1.32],[.85,-.95]],[[-.85,-.85],[-.2,-1.12],[.5,-1.1]],[[.25,-.88],[.7,-1.05],[.98,-.72]]];
    G.body=fcr([[-.45,1.55],[-1.6,1.85],[-2.25,2.35],[-2.45,3.4],[-2.5,4.8],[2.5,4.8],[2.45,3.4],[2.25,2.35],[1.6,1.85],[.45,1.55]]);
    G.shirt=fcr([[-.5,1.5],[.5,1.5],[.38,3.0],[0,3.3],[-.38,3.0]]);
    G.tie=fcr([[-.14,1.68],[.14,1.68],[.22,3.1],[0,3.35],[-.22,3.1]]);
    G.knot=fcr([[-.17,1.5],[.17,1.5],[.13,1.72],[-.13,1.72]]);
    G.lapels=[-1,1].map(s=>fcr([[s*.5,1.5],[s*.98,1.72],[s*.86,2.25],[s*1.08,2.45],[s*.4,3.4],[s*.42,2.7]]));
    G.collar=[-1,1].map(s=>fcr([[s*.08,1.5],[s*.52,1.38],[s*.56,1.72],[s*.22,1.82]]));
  }else{
    G.hairBack=fcr([[-1.12,-.5],[-1.02,-1.06],[-.6,-1.38],[0,-1.46],[.6,-1.38],[1.02,-1.06],[1.12,-.5],[1.18,.4],[1.3,1.4],[1.46,2.4],[1.52,2.95],[1.2,2.82],[.9,2.95],[-.9,2.95],[-1.2,2.82],[-1.52,2.95],[-1.46,2.4],[-1.3,1.4],[-1.18,.4]]);
    const half=[[.62,-1.37],[1.02,-1.02],[1.12,-.42],[1.12,.35],[1.2,1.3],[1.34,2.3],[1.4,3.05],[1.16,2.55],[1.0,1.75],[.93,.95],[.9,.2],[.88,-.45],[.62,-.92],[.24,-1.1]];
    G.hair=fcr([[0,-1.46],...half,[0,-1.08],...half.slice().reverse().map(([x,y])=>[-x,y])]);
    G.hairLines=[[[.12,-1.42],[.72,-1.06],[1.0,-.3],[1.03,.8]],[[.38,-1.33],[.96,-.75],[1.08,.4],[1.22,1.9]],[[-.12,-1.42],[-.72,-1.06],[-1.0,-.3],[-1.03,.8]],[[-.38,-1.33],[-.96,-.75],[-1.08,.4],[-1.22,1.9]],[[1.05,1.0],[1.2,2.0],[1.33,2.8]],[[-1.05,1.0],[-1.2,2.0],[-1.33,2.8]]];
    G.part=[[0,-1.44],[0,-1.09]];
    G.body=fcr([[-.42,1.55],[-1.55,1.82],[-2.2,2.3],[-2.4,3.4],[-2.45,4.8],[2.45,4.8],[2.4,3.4],[2.2,2.3],[1.55,1.82],[.42,1.55]]);
    G.top=fcr([[-.44,1.6],[.44,1.6],[.2,2.55],[0,2.72],[-.2,2.55]]);
    const fr=[];for(let i=0;i<=30;i++){const a=Math.PI*(1.0-1.0*i/30),b=1+.06*Math.sin(i*2.1);fr.push([Math.cos(a)*1.45*b,1.75-Math.sin(a)*.38*b]);}
    const fi=[];for(let i=30;i>=0;i--){const a=Math.PI*(1.0-1.0*i/30);fi.push([Math.cos(a)*.95,1.88-Math.sin(a)*.12]);}
    G.fur=fcr(fr.concat([[1.62,1.95],[1.25,2.1]],fi,[[-1.25,2.1],[-1.62,1.95]]));
    G.collarY=[-1,1].map(s=>fcr([[s*.44,1.6],[s*.86,1.82],[s*.52,2.45],[s*.22,2.35]]));
  }
  return G;}

// ---------- текстуры ----------
let TX={};
function tex(k){if(TX[k])return TX[k];const c=mk(256,256),x=c.getContext('2d');
  if(k==='paper'){x.fillStyle='#808080';x.fillRect(0,0,256,256);for(let i=0;i<9000;i++){const v=100+frn(i)*110|0;x.fillStyle=`rgb(${v},${v},${v})`;x.fillRect(frn(i+1)*256,frn(i+2)*256,1.5,1.5);}}
  if(k==='pencil'){x.clearRect(0,0,256,256);x.strokeStyle='rgba(0,0,0,.16)';x.lineWidth=1;for(let i=0;i<700;i++){const px=frn(i*3)*300-20,py=frn(i*5)*300-20,l=10+frn(i)*26;x.beginPath();x.moveTo(px,py);x.lineTo(px+l*.8,py-l*.6);x.stroke();}}
  if(k==='dots'){x.clearRect(0,0,256,256);x.fillStyle='rgba(0,0,0,1)';for(let yy=0;yy<256;yy+=8)for(let xx=0;xx<256;xx+=8){x.beginPath();x.arc(xx+((yy/8)%2?4:0),yy,2.2,0,TAU);x.fill();}}
  if(k==='hatch'){x.clearRect(0,0,256,256);x.strokeStyle='rgba(30,30,30,.55)';x.lineWidth=1.1;for(let i=-256;i<512;i+=5){x.beginPath();x.moveTo(i+frn(i)*2,0);x.lineTo(i-180,256);x.stroke();}}
  return TX[k]=c;}

// ---------- палитры ----------
const PAL={yu:{skin:'#f4d2bd',sh:'#dfa891',hair:'#211a1c',hairHi:'#4b3a3a',iris:'#5a3424',lip:'#c46a74',cloth:'#6b7046',clothSh:'#545833',fur:'#e9dbbd',furSh:'#c2ab84',top:'#1f1e25',bg:'#e8dfcc'},
  mx:{skin:'#efcbb1',sh:'#d5a68b',hair:'#28201e',hairHi:'#55453f',iris:'#4b6a86',lip:'#b0716c',cloth:'#3c4353',clothSh:'#2e3442',shirt:'#f2f0ea',tie:'#7a1f2b',bg:'#e4ddd0'}};

// ---------- сборка портрета ----------
// S — стиль: {g, line, lw, fill(k)->цвет, shade, eyeMode, post, bg, tex}
function portrait(c,who,S0,cx,cy,u){const S=Object.assign({},S0,{_mx:who==='mx'});const G=geo(who,S.g||{}),P=Object.assign({},PAL[who],S.pal&&S.pal[who]||{});
  const lw=(S.lw||2.2)/u,LC=S.line||'#2a1c1b',fillC=(k)=>S.mono?S.mono(k,P):P[k];
  c.save();c.translate(cx,cy);c.scale(u,u);c.lineJoin='round';c.lineCap='round';
  const F=(p,k,line)=>{c.fillStyle=typeof k==='string'&&k[0]==='#'?k:fillC(k);c.fill(p);if(line!==false&&S.line!==null){c.lineWidth=lw;c.strokeStyle=LC;c.stroke(p);}};
  const shadeIn=(p,dx,dy,col,a)=>{if(!S.shade)return;c.save();c.clip(p);const q=new Path2D();q.rect(-5,-5,10,12);q.addPath(p,new DOMMatrix([1,0,0,1,dx,dy]));c.globalAlpha=a||1;c.fillStyle=col;c.fill(q,'evenodd');c.restore();};
  if(G.hairBack)F(G.hairBack,'hair');
  // тело
  F(G.body,'cloth');
  if(G.mx){shadeIn(G.body,-.35,0,fillC('clothSh'),.9);F(G.shirt,'shirt');F(G.tie,'tie');F(G.knot,'tie');for(const l of G.lapels)F(l,'clothSh');for(const l of G.collar)F(l,'shirt');}
  else{shadeIn(G.body,-.35,0,fillC('clothSh'),.9);F(G.top,'top');for(const l of G.collarY)F(l,'clothSh');F(G.fur,'fur');}
  F(G.neck,'skin');shadeIn(G.neck,0,.32,fillC('sh'),.95);
  // уши
  for(const e of G.ears){const p=new Path2D();p.ellipse(e.x,e.y,.17,.27,0,0,TAU);F(p,'skin');}
  // лицо
  F(G.face,'skin');
  if(S.shade){shadeIn(G.face,-S.shade,0,fillC('sh'),S.shadeA||.85);}
  if(S.blush){c.fillStyle=S.blush;for(const s of[-1,1]){c.beginPath();c.ellipse(s*.48,.3,.17,.08,0,0,TAU);c.fill();}}
  if(G.mx&&S.stubble!==false){c.save();c.clip(G.face);c.beginPath();c.ellipse(0,.8,.42,.2,0,0,TAU);c.fillStyle='rgba(60,50,60,.06)';c.fill();c.restore();}
  // глаза, брови, нос, рот
  c.save();c.clip(G.face);
  for(const E of G.eyes)eyeF(c,E,P,S,lw,LC);
  for(const b of G.brows){const [a,m,o]=b,th=(G.mx?.07:.045)*(S.browK||1);c.beginPath();c.moveTo(a[0],a[1]+th*.5);c.quadraticCurveTo(m[0],m[1]-th,o[0],o[1]);c.quadraticCurveTo(m[0],m[1]+th*.4,a[0],a[1]+th*1.4);c.closePath();c.fillStyle=S.browC||P.hair;c.fill();}
  noseF(c,G,P,S,lw);mouthF(c,G,P,S,lw);
  c.restore();
  if(G.mx)for(const e of G.ears)if(S.line!==null){c.beginPath();c.arc(e.x-e.s*.02,e.y+.02,.09,-1,1.4);c.lineWidth=lw*.7;c.strokeStyle=fillC('sh');c.stroke();}
  // волосы спереди
  F(G.hair,'hair');
  if(S.hairLines!==false){c.save();c.clip(G.hair);c.lineWidth=lw*(S.hairLw||.85);c.strokeStyle=S.hairHiC||P.hairHi;for(const l of G.hairLines)c.stroke(fcr(l,false));c.restore();}
  if(G.part){c.beginPath();c.moveTo(...G.part[0]);c.lineTo(...G.part[1]);c.lineWidth=lw;c.strokeStyle='#0d0909';c.stroke();}
  if(S.hairShine){c.save();c.clip(G.hair);c.lineWidth=.07;c.strokeStyle=S.hairShine;c.beginPath();c.arc(0,-.2,1.05,-2.5,-.65);c.stroke();c.restore();}
  c.restore();
  return G;}
function eyeF(c,E,P,S,lw,LC){const m=S.eyeMode||'g3',s=E.s,w=E.w,h=E.h;c.save();c.translate(E.x,E.y);
  if(m==='dot'){c.beginPath();c.ellipse(0,0,.06,.075,0,0,TAU);c.fillStyle=LC;c.fill();c.beginPath();c.moveTo(-w*.8,-.12);c.quadraticCurveTo(0,-.19,w*.8,-.1);c.lineWidth=lw*.8;c.strokeStyle=LC;c.stroke();c.restore();return;}
  if(m==='line'){c.beginPath();c.moveTo(-w,0);c.quadraticCurveTo(0,-h*1.1,w,-.02);c.lineWidth=lw*1.2;c.strokeStyle=LC;c.stroke();c.beginPath();c.arc(s*.02,.0,h*.55,Math.PI*1.05,Math.PI*1.95);c.stroke();c.restore();return;}
  const ic=[-s*w*.85,h*.18],oc=[s*w,-h*.1];
  const shape=()=>{c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,-h*1.25,oc[0],oc[1]);c.quadraticCurveTo(0,h*.95,ic[0],ic[1]);c.closePath();};
  shape();c.fillStyle=S.white||'#fbf7f1';c.fill();
  c.save();shape();c.clip();const ir=h*(S.irisK||.82);
  c.beginPath();c.arc(s*.01,h*.05,ir,0,TAU);c.fillStyle=S.irisC||P.iris;c.fill();
  if(m==='anime'||m==='goth'){const g=c.createLinearGradient(0,-ir,0,ir);g.addColorStop(0,'rgba(0,0,0,.45)');g.addColorStop(1,'rgba(255,255,255,.15)');c.fillStyle=g;c.fill();}
  c.beginPath();c.arc(s*.01,h*.05,ir*.48,0,TAU);c.fillStyle='#120a08';c.fill();
  if(m==='goth'){c.beginPath();c.arc(s*.01+ir*.25,h*.05+ir*.35,ir*.3,0,TAU);c.fillStyle='rgba(230,60,70,.75)';c.fill();}
  if(S.hl!==0){c.beginPath();c.arc(-ir*.38,-ir*.3+h*.05,ir*(m==='anime'||m==='goth'?.32:.2),0,TAU);c.fillStyle='rgba(255,255,255,.92)';c.fill();
    if(m==='anime'||m==='goth'){c.beginPath();c.arc(ir*.35,ir*.4,ir*.12,0,TAU);c.fill();}}
  c.beginPath();c.rect(-1,-h*2,2,h*1.25);c.fillStyle='rgba(120,70,60,.18)';c.fill();
  c.restore();
  // веко
  const lidW=lw*(S.lidK||1.8);c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(0,-h*1.25,oc[0],oc[1]);c.lineWidth=lidW;c.strokeStyle=LC;c.stroke();
  if(S.lash&&!S._mx){const L=S.lash;c.beginPath();c.moveTo(oc[0]-s*.04,oc[1]-.01);c.quadraticCurveTo(oc[0]+s*.06*L,oc[1]-.02,oc[0]+s*.12*L,oc[1]-.08*L);c.lineWidth=lidW*.9;c.stroke();
    if(m==='goth')for(const k of [.6,.85]){const px=ic[0]+(oc[0]-ic[0])*k;c.beginPath();c.moveTo(px,-h*1.0+Math.abs(k-.5)*h*.4);c.lineTo(px+s*.06,-h*1.32);c.lineWidth=lw*.9;c.stroke();}}
  if(S.crease){c.beginPath();c.moveTo(ic[0]*.6,-h*1.25);c.quadraticCurveTo(0,-h*1.75,oc[0]*.9,-h*.95);c.lineWidth=lw*.6;c.strokeStyle=S.creaseC||'rgba(120,70,60,.55)';c.stroke();}
  c.beginPath();c.moveTo(0,h*.82);c.quadraticCurveTo(s*w*.6,h*.75,oc[0],oc[1]+.01);c.lineWidth=lw*.5;c.strokeStyle=S.lowC||'rgba(122,74,63,.8)';c.stroke();
  c.restore();}
function noseF(c,G,P,S,lw){const n=G.nose,m=S.noseMode||'g3';c.lineWidth=lw*.9;c.strokeStyle=S.noseC||(G.mx?'#a8685a':'#b9735f');
  if(m==='dot'){c.beginPath();c.arc(-.03,n.tip[1],.022,0,TAU);c.arc(.05,n.tip[1],.022,0,TAU);c.fillStyle=c.strokeStyle;c.fill();return;}
  if(m==='shadow'){c.beginPath();c.moveTo(.04,n.top[1]+.05);c.quadraticCurveTo(.14,n.tip[1]-.08,.1,n.tip[1]);c.quadraticCurveTo(0,n.tip[1]+.06,-.08,n.tip[1]-.01);c.lineWidth=lw*.9;c.stroke();
    c.beginPath();c.moveTo(.03,n.top[1]+.1);c.quadraticCurveTo(.12,n.tip[1]-.1,.11,n.tip[1]-.02);c.lineWidth=.05;c.strokeStyle='rgba(180,110,90,.28)';c.stroke();return;}
  c.beginPath();c.moveTo(.02,n.tip[1]-.16);c.quadraticCurveTo(.09,n.tip[1]-.02,.05,n.tip[1]+.01);c.quadraticCurveTo(0,n.tip[1]+.03,-.05,n.tip[1]);c.stroke();}
function mouthF(c,G,P,S,lw){const M=G.mouth,w=M.w,y=M.y,m=S.mouthMode||'g3';
  if(m==='open'){c.beginPath();c.moveTo(-w*.8,y);c.quadraticCurveTo(0,y-.05,w*.8,y);c.quadraticCurveTo(w*.5,y+.17,0,y+.18);c.quadraticCurveTo(-w*.5,y+.17,-w*.8,y);c.closePath();c.fillStyle='#5a1b22';c.fill();
    c.save();c.clip();c.beginPath();c.ellipse(0,y+.17,w*.5,.08,0,0,TAU);c.fillStyle='#e9788a';c.fill();c.restore();return;}
  if(m==='line'){c.beginPath();c.moveTo(-w,y);c.quadraticCurveTo(0,y+.03,w,y);c.lineWidth=lw*.8;c.strokeStyle=S.line||'#2a1c1b';c.stroke();return;}
  c.beginPath();c.moveTo(-w,y);c.quadraticCurveTo(-w*.35,y-.06,0,y-.025);c.quadraticCurveTo(w*.35,y-.06,w,y);c.quadraticCurveTo(0,y+.11,-w,y);c.closePath();c.fillStyle=S.lipC||P.lip;c.globalAlpha=S.lipA||1;c.fill();c.globalAlpha=1;
  c.beginPath();c.moveTo(-w*1.05,y);c.quadraticCurveTo(0,y+.035,w*1.05,y);c.lineWidth=lw*.8;c.strokeStyle=S.lipLine||'#6e2a2e';c.stroke();}

// ---------- стили ----------
const desat=(h,k,tint)=>{const n=parseInt(h.slice(1),16),r=n>>16,g=n>>8&255,b=n&255,l=.3*r+.59*g+.11*b,t=tint||[l,l,l];return `rgb(${Math.round(r+(t[0]*(l/255)-r)*k)},${Math.round(g+(t[1]*(l/255)-g)*k)},${Math.round(b+(t[2]*(l/255)-b)*k)})`;};
const STY=[
 {n:'«3 гота» — один в один',goth:1,g:{eye:1.45,ey:1.15,chin:1},eyeMode:'goth',lash:1.4,lidK:2.6,irisK:.86,noseMode:'dot',mouthMode:'g3',line:'#5c4038',lw:1.4,shade:0,blush:'rgba(240,140,150,.22)',
   pal:{yu:{skin:'#f6e2d8',hair:'#1d1a24',hairHi:'#6a6676',lip:'#d86d7d',cloth:'#b8323e',clothSh:'#8e2430',top:'#b8323e',fur:'#b8323e'},mx:{skin:'#f3ddd0',hair:'#17151c',hairHi:'#5a5664',cloth:'#b8323e',clothSh:'#8e2430',shirt:'#3a3a40',tie:'#d6d2c8'}}},
 {n:'g3 · красиво',g:{eye:1.2,ey:1,chin:.6},eyeMode:'g3',lash:1,lidK:2,noseMode:'g3',shade:.12,shadeA:.5,crease:0},
 {n:'Аниме TV, тени-заливки',g:{eye:1.35,ey:1.1,chin:1},eyeMode:'anime',lash:1.2,lidK:2.4,shade:.22,shadeA:1,noseMode:'g3',hairShine:'rgba(255,255,255,.22)',lw:2.4},
 {n:'Корейский цветной карандаш',pencil:1,g:{eye:1.15,ey:1,chin:.7},eyeMode:'g3',lash:.8,lidK:1.6,line:'#8a6a5a',lw:1.6,shade:.15,shadeA:.55,blush:'rgba(236,140,140,.25)',noseMode:'shadow'},
 {n:'Ligne claire, взрослый комикс',g:{eye:.8,ey:.85,chin:.3},eyeMode:'g3',hl:0,lash:.4,lidK:1.5,crease:1,creaseC:'#2a1c1b',line:'#111',lw:2.6,shade:0,noseMode:'shadow',irisK:.7},
 {n:'Нуар-комикс, жёсткая тень',noir:1,g:{eye:.75,ey:.75,chin:.4},eyeMode:'g3',hl:0,lidK:2.2,crease:1,creaseC:'#111',line:'#0b0b0b',lw:2.6,shade:.42,shadeA:1,noseMode:'shadow',irisK:.68,
   mono:(k,P)=>k==='sh'||k==='clothSh'?'#0d0c10':k==='lip'?'#b3262e':k==='tie'?'#b3262e':k==='hair'?'#0d0c10':desat(P[k]||'#888888',1,[236,228,214])},
 {n:'Флэт-вектор, без контура',flat:1,line:null,g:{eye:.85,ey:.8,chin:.5},eyeMode:'dot',noseMode:'shadow',mouthMode:'line',shade:.3,shadeA:.55,hairLines:false,browK:1.2},
 {n:'Карандашный набросок',sketch:1,g:{eye:.9,ey:.9,chin:.4},eyeMode:'g3',hl:0,crease:1,lidK:1.3,line:'#3a3a3a',lw:1.4,shade:.25,shadeA:.35,noseMode:'shadow',irisK:.72,
   mono:(k,P)=>k==='iris'?'#4a4a4a':k==='hair'?'#3d3d3d':desat(P[k]||'#888888',1,[248,246,240])},
 {n:'Линогравюра',lino:1,g:{eye:.85,ey:.85,chin:.4},eyeMode:'g3',hl:0,crease:1,creaseC:'#111',line:'#111',lw:2.8,shade:.35,shadeA:1,noseMode:'shadow',irisK:.7,white:'#f2ece0',
   mono:(k,P)=>({skin:'#f2ece0',sh:'#141212',hair:'#141212',cloth:'#141212',clothSh:'#141212',shirt:'#f2ece0',tie:'#c1272d',lip:'#141212',iris:'#141212',fur:'#f2ece0',top:'#c1272d'})[k]||'#141212'},
 {n:'Поп-арт, точки Бен-Дэй',pop:1,g:{eye:1.0,ey:1,chin:.6},eyeMode:'g3',hl:1,lash:1,lidK:2.4,line:'#111',lw:3,shade:.25,shadeA:1,noseMode:'g3',
   pal:{yu:{skin:'#ffd9b8',sh:'#f2a26f',hair:'#1b2a6b',hairHi:'#4a6ad0',lip:'#e4262c',cloth:'#ffcc00',clothSh:'#e4a000',top:'#e4262c',fur:'#ffffff'},mx:{skin:'#ffd9b8',sh:'#f2a26f',hair:'#111111',hairHi:'#3a5cc0',cloth:'#1b4fd0',clothSh:'#123a9e',tie:'#e4262c',shirt:'#ffffff'}}},
 {n:'Акварель',water:1,line:'#6a5348',lw:1.2,g:{eye:1.0,ey:.95,chin:.5},eyeMode:'g3',lash:.6,lidK:1.4,shade:.2,shadeA:.45,noseMode:'shadow',blush:'rgba(230,120,120,.18)'},
 {n:'Ризограф, две краски',riso:1,line:'#1c3fa0',lw:1.8,g:{eye:.95,ey:.95,chin:.5},eyeMode:'g3',hl:0,lidK:1.6,shade:.3,shadeA:1,noseMode:'shadow',irisK:.75,white:'#f5efe4',lowC:'#1c3fa0',lipLine:'#1c3fa0',
   mono:(k,P)=>({skin:'#f7c6c3',sh:'#e86a8a',hair:'#1c3fa0',hairHi:'#e86a8a',cloth:'#1c3fa0',clothSh:'#5a2a7a',shirt:'#f5efe4',tie:'#e86a8a',lip:'#e86a8a',iris:'#1c3fa0',fur:'#f7c6c3',top:'#e86a8a'})[k]||'#1c3fa0'},
];

// ---------- фоны и обработка по стилю (внутри клетки) ----------
function cellBg(c,S,x,y,w,h,who){
  if(S.goth){// размытая комната: тёплые огни, тёмные края
    c.fillStyle=lg(c,0,y,0,y+h,[[0,'#2a2436'],[.6,'#4a3a40'],[1,'#2a2028']]);c.fillRect(x,y,w,h);
    for(let i=0;i<9;i++){const bx=x+frn(i+(who==='mx'?50:0))*w,by=y+frn(i+20)*h*.7,r=30+frn(i+40)*55;c.fillStyle=rg(c,bx,by,0,bx,by,r,[[0,'rgba(255,214,150,.45)'],[1,'rgba(255,214,150,0)']]);c.fillRect(bx-r,by-r,2*r,2*r);}
    c.fillStyle='rgba(120,200,140,.25)';c.fillRect(x+w*.08,y+h*.12,w*.22,h*.18);c.fillStyle='rgba(200,80,80,.25)';c.fillRect(x+w*.7,y+h*.1,w*.2,h*.16);return;}
  const bg={noir:'#1b1b22',lino:'#f2ece0',pop:'#4fc3e8',flat:'#e9d7c3',sketch:'#f7f5ef',riso:'#f5efe4',water:'#f6f1e6',pencil:'#fbf7ef'};
  let col=PAL[who].bg;for(const k in bg)if(S[k])col=bg[k];c.fillStyle=col;c.fillRect(x,y,w,h);
  if(S.pop){c.save();c.globalAlpha=.25;c.fillStyle=c.createPattern(tex('dots'),'repeat');c.fillRect(x,y,w,h);c.restore();}
  if(S.noir){c.fillStyle='rgba(180,40,45,.85)';c.beginPath();c.arc(x+w*.72,y+h*.3,w*.32,0,TAU);c.fill();}
  if(S.flat){c.fillStyle='#d7bea4';c.beginPath();c.arc(x+w*.5,y+h*.42,w*.42,0,TAU);c.fill();}
  if(S.riso){c.fillStyle='rgba(232,106,138,.35)';c.fillRect(x+w*.1,y+h*.08,w*.8,h*.55);}
  if(S.water){for(let i=0;i<5;i++){const bx=x+frn(i+9)*w,by=y+frn(i+3)*h*.6,r=50+frn(i)*60;c.fillStyle=rg(c,bx,by,0,bx,by,r,[[0,'rgba(140,170,200,.25)'],[1,'rgba(140,170,200,0)']]);c.fillRect(bx-r,by-r,2*r,2*r);}}
}
function cellPost(c,S,x,y,w,h){
  const img=c.getImageData(x,y,w,h),d=img.data,W=w,H=h;
  if(S.goth){// фактура «карандаш по бумаге», свечение, виньетка, сдвиг каналов, зерно
    const src=new Uint8ClampedArray(d);
    for(let j=0;j<H;j++)for(let i=0;i<W;i++){const o=(j*W+i)*4,dx=(i/W-.5),dy=(j/H-.5),r2=dx*dx+dy*dy,sh=Math.round(r2*14);
      const io=(j*W+FL(i+sh,0,W-1))*4,io2=(j*W+FL(i-sh,0,W-1))*4;d[o]=src[io];d[o+2]=src[io2+2];
      const v=1-r2*1.6,n=(frn(i*1.3+j*7.7)-.5)*26;for(let k=0;k<3;k++)d[o+k]=d[o+k]*v+n;
      d[o]=Math.min(255,d[o]*1.04+6);d[o+2]=d[o+2]*.96;}
  }else if(S.pencil||S.sketch||S.water||S.riso||S.lino){
    for(let j=0;j<H;j++)for(let i=0;i<W;i++){const o=(j*W+i)*4,n=frn(i*.7+j*13.1);
      if(S.pencil){const t=(Math.sin((i+j*.6)*.9)+1)*.5;const k=.9+.1*t;for(let q=0;q<3;q++)d[o+q]=255-(255-d[o+q])*k*(.85+.25*n);}
      if(S.sketch){const t=((i+j)%5<2)?1:.82;for(let q=0;q<3;q++)d[o+q]=255-(255-d[o+q])*t*(.8+.3*n);}
      if(S.water){for(let q=0;q<3;q++)d[o+q]=255-(255-d[o+q])*(.78+.28*n);}
      if(S.riso){const sx=FL(i+3,0,W-1),o2=(j*W+sx)*4;d[o]=d[o]*.5+d[o2]*.5;for(let q=0;q<3;q++)d[o+q]+= (n-.5)*30;}
      if(S.lino){for(let q=0;q<3;q++)d[o+q]+= (n-.5)*22;}}
  }
  c.putImageData(img,x,y);
  if(S.goth){c.save();c.globalCompositeOperation='screen';c.filter='blur(10px)';c.globalAlpha=.35;c.drawImage(c.canvas,x,y,w,h,x,y,w,h);c.restore();}
  if(S.water){c.save();c.globalCompositeOperation='multiply';c.filter='blur(3px)';c.globalAlpha=.25;c.drawImage(c.canvas,x,y,w,h,x+3,y+2,w,h);c.restore();}
}
function fcell(c,x,y,w,h,S,who){c.save();rr(c,x,y,w,h,20);c.clip();cellBg(c,S,x,y,w,h,who);
  const u=S.goth?66:58;portrait(c,who,S,x+w/2,y+h*.42,u);
  if(S.goth){// текст как в ролике
    txt(c,who==='yu'?'ЮЛЯ':'МАКС',x+w/2,y+h*.1,{font:'900 40px Rub',fill:'#ff7aa8'});}
  cellPost(c,S,x,y,w,h);c.restore();
  rr(c,x,y,w,h,20);c.lineWidth=3;c.strokeStyle='#2a1c1b';c.stroke();
  const lab=S.n,bw=Math.min(w-20,lab.length*14+30);rr(c,x+10,y+h-46,bw,34,17);c.fillStyle='rgba(30,22,20,.9)';c.fill();txt(c,lab,x+10+bw/2,y+h-29,{font:'800 18px Rub',fill:'#f3ead8'});}
function facesSheet(c,who){c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  txt(c,(who==='yu'?'ЮЛЯ':'МАКС')+' · 12 стилей',540,52,{font:'900 40px Rub',fill:'#2a1c1b'});
  txt(c,'один рисунок лица — разная подача · 1 — как «3 гота»',540,98,{font:'700 22px Rub',fill:'#6b5446'});
  const W=338,H=436,X=[16,371,726];STY.forEach((S,i)=>fcell(c,X[i%3],130+Math.floor(i/3)*(H+12),W,H,S,who));}
CLIP.draw=(c,t)=>facesSheet(c,FSTY==='mx'?'mx':'yu');
