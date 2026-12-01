"use strict";
/* «Представь: ты — Наполеон, 1812» — проба под стиль Династии («Александр»): без обводки, мягкие градиенты, свет за героем,
   толпы повтором, большие золотые цифры, боке, тяжёлая виньетка, HUD и субтитры по словам.
   Кадр: node render.mjs nap1 <кадр|-> <папка> shots 0.5,1.2  (кадр — s_hill, s_army, …);  ролик: N=… node render.mjs nap1 - out.mp4
   Движок фигур — из dt1.js (по мотивам toon.js из Lemo-Opuscar, MIT, Copyright (c) 2026 SecondFirst Pty Ltd, trading as LemoLab;
   the above copyright notice and the MIT permission notice apply — см. шапку dt1.js). */
(function(){
const PI=Math.PI;
/* ================= движок ================= */
const T={g:null,M:[1,0,0,1,0,0],ST:[],boil:0,amp:.75,sid:0,lw:5,INK:'#1b1520'};
const push=()=>T.ST.push(T.M.slice()),pop=()=>{T.M=T.ST.pop();};
function tr(x,y){const M=T.M;T.M=[M[0],M[1],M[2],M[3],M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]];}
function rot(a){const M=T.M,c=Math.cos(a),s=Math.sin(a);T.M=[M[0]*c+M[2]*s,M[1]*c+M[3]*s,-M[0]*s+M[2]*c,-M[1]*s+M[3]*c,M[4],M[5]];}
function sc(sx,sy){if(sy===undefined)sy=sx;const M=T.M;T.M=[M[0]*sx,M[1]*sx,M[2]*sy,M[3]*sy,M[4],M[5]];}
const txp=(x,y)=>{const M=T.M;return[M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]];};
const zoom=()=>{const M=T.M;return Math.sqrt(Math.abs(M[0]*M[3]-M[1]*M[2]));};
function tframe(t,g){T.g=g;T.boil=Math.floor(t*10+1e-6)%3;T.sid=0;T.M=[1,0,0,1,0,0];T.ST.length=0;}
const fr=x=>x-Math.floor(x);
const hsh=n=>fr(Math.sin(n*12.9898+78.233)*43758.5453);
function vn(x){const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hsh(i),hsh(i+1),u);}
// точки фигур (локальные координаты)
function El(cx,cy,rx,ry,n,a0){n=n||Math.max(18,Math.min(96,Math.round((rx+ry)*zoom()*.3)));a0=a0||0;const p=[];for(let i=0;i<n;i++){const a=a0+i/n*TAU;p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry]);}return p;}
function A(cx,cy,rx,ry,a0,a1,n){n=n||20;const p=[];for(let i=0;i<=n;i++){const a=lerp(a0,a1,i/n);p.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry]);}return p;}
function S(c,closed,k){if(closed===undefined)closed=true;k=k||8;const n=c.length,out=[],P=i=>closed?c[(i+n)%n]:c[Math.max(0,Math.min(n-1,i))],m=closed?n:n-1;
  for(let i=0;i<m;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t;
    out.push([0,1].map(d=>.5*(2*p1[d]+(-p0[d]+p2[d])*t+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*t2+(-p0[d]+3*p1[d]-3*p2[d]+p3[d])*t3)));}}
  if(!closed)out.push(c[n-1]);return out;}
function Qd(a,c,b,n){n=n||14;const p=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t;p.push([u*u*a[0]+2*u*t*c[0]+t*t*b[0],u*u*a[1]+2*u*t*c[1]+t*t*b[1]]);}return p;}
const R=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
function RR(x,y,w,h,r){r=Math.min(r,w/2,h/2);const p=[],c=[[x+w-r,y+r,-PI/2],[x+w-r,y+h-r,0],[x+r,y+h-r,PI/2],[x+r,y+r,PI]];for(const [cx,cy,a] of c)for(let i=0;i<=6;i++){const b=a+i/6*PI/2;p.push([cx+Math.cos(b)*r,cy+Math.sin(b)*r]);}return p;}
const mv=(p,dx,dy)=>p.map(q=>[q[0]+dx,q[1]+dy]);
// трубка по ломаной оси (рукав, штанина): оси — точки, ширины — по точкам, края скруглены
function tube(axis,ws,caps){const c=S(axis,false,10),n=c.length,L=[],Rr=[];const wAt=i=>{const u=i/(n-1)*(ws.length-1),k=Math.min(ws.length-2,Math.floor(u));return lerp(ws[k],ws[k+1],u-k);};
  for(let i=0;i<n;i++){const a=c[Math.max(0,i-1)],b=c[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;const w=wAt(i)/2;L.push([c[i][0]-dy*w,c[i][1]+dx*w]);Rr.push([c[i][0]+dy*w,c[i][1]-dx*w]);}
  const out=[...L];const e=c[n-1],e0=c[n-2],ea=Math.atan2(e[1]-e0[1],e[0]-e0[0]);if(!caps||caps[1])out.push(...A(e[0],e[1],ws[ws.length-1]/2,ws[ws.length-1]/2,ea+PI/2,ea-PI/2,8).slice(1,-1));
  out.push(...Rr.reverse());const s=c[0],s1=c[1],sa=Math.atan2(s1[1]-s[1],s1[0]-s[0]);if(!caps||caps[0])out.push(...A(s[0],s[1],ws[0]/2,ws[0]/2,sa-PI/2,sa-PI*1.5,8).slice(1,-1));return out;}
// экран: перевод, передискретизация, «живая» линия
function scr(pts,closed){const s=pts.map(p=>txp(p[0],p[1])),out=[],step=6;let acc=0;const n=closed?s.length:s.length-1;out.push(s[0]);
  for(let i=0;i<n;i++){const a=s[i],b=s[(i+1)%s.length],d=Math.hypot(b[0]-a[0],b[1]-a[1]);let pos=step-acc;while(pos<d){const u=pos/d;out.push([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u]);pos+=step;}acc=d-(pos-step);}
  if(!closed)out.push(s[s.length-1]);return out;}
function boilP(s,closed,amp,seed){if(amp<=0||s.length<3)return s;const n=s.length,out=new Array(n);
  for(let i=0;i<n;i++){const ia=closed?s[(i-1+n)%n]:s[Math.max(0,i-1)],ib=closed?s[(i+1)%n]:s[Math.min(n-1,i+1)];let nx=-(ib[1]-ia[1]),ny=ib[0]-ia[0];const l=Math.hypot(nx,ny)||1;nx/=l;ny/=l;
    const x=i*6/40;let v=vn(x+seed)*2-1;if(closed){v=lerp(v,vn(x-n*6/40+seed)*2-1,i/n);}const d=(v*.85+(vn(x*2.3+seed*1.7+50)*2-1)*.3)*amp;out[i]=[s[i][0]+nx*d,s[i][1]+ny*d];}return out;}
function pth(s,closed){const P=new Path2D();P.moveTo(s[0][0],s[0][1]);for(let i=1;i<s.length;i++)P.lineTo(s[i][0],s[i][1]);if(closed)P.closePath();return P;}
// главная: залить → тень/свет внутри (clip) → обвести. fill — цвет или функция (градиент в экранных координатах)
function shp(pts,o){o=o||{};const closed=o.closed!==false,id=T.sid++;const seed=hsh(id*1.37+3)*90+T.boil*23.7;
  let s=scr(pts,closed);s=boilP(s,closed,(o.boil===undefined?1:o.boil)*T.amp,seed);const P=pth(s,closed),g=T.g;g.setTransform(1,0,0,1,0,0);
  if(o.alpha!==undefined)g.globalAlpha=o.alpha;
  if(o.fill&&closed){g.fillStyle=typeof o.fill==='function'?o.fill():o.fill;g.fill(P);}
  if(o.shade){g.save();g.clip(P);o.shade(P);g.restore();g.setTransform(1,0,0,1,0,0);}
  if(o.stroke!==false&&o.line!==null){g.lineWidth=(o.lw===undefined?T.lw:o.lw);g.lineJoin='round';g.lineCap='round';g.strokeStyle=o.line||T.INK;g.stroke(P);}
  if(o.alpha!==undefined)g.globalAlpha=1;return P;}
const fo=(pts,fill,o)=>shp(pts,Object.assign({},o||{},{fill,stroke:false}));
const st=(pts,lw,o)=>shp(pts,Object.assign({},o||{},{closed:false,lw:lw||T.lw}));
// градиенты в локальных координатах
function LGl(x0,y0,x1,y1,stops){const a=txp(x0,y0),b=txp(x1,y1);return lg(T.g,a[0],a[1],b[0],b[1],stops);}
function RGl(x,y,r,stops){const a=txp(x,y),z=zoom();return rg(T.g,a[0],a[1],0,a[0],a[1],r*z,stops);}
function sideSh(pts,base,shadow,dx,dy){fo(pts,shadow,{boil:.35});fo(mv(pts,dx,dy),base,{boil:.35});}
// плоская тень и контровой свет внутри фигуры: тень — та же фигура, сдвинутая к свету; свет — полоска по краю со стороны источника
function shadeIn(pts,col,dx,dy){fo(mv(pts,dx,dy),col,{boil:.4});}
function rimIn(pts,rim,base,dx,dy){fo(pts,rim,{boil:.3});fo(mv(pts,dx,dy),base,{boil:.3});}
const ink=(a)=>`rgba(27,21,32,${a})`;
// ровный тонкий контровой свет по всему краю (внутри фигуры)
function edge(P,col,w){const g=T.g;g.save();g.setTransform(1,0,0,1,0,0);g.lineWidth=w*2;g.lineJoin='round';g.strokeStyle=col;g.stroke(P);g.restore();}

/* ================= общее ================= */
function sfont(w,s,f){return `${w} ${s}px ${f}`;}
function glow(c,x,y,r,col,a){c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=a===undefined?1:a;c.fillStyle=rg(c,x,y,0,x,y,r,[[0,col],[.25,rgba(col,.45)],[.6,rgba(col,.12)],[1,rgba(col,0)]]);c.fillRect(x-r,y-r,2*r,2*r);c.restore();}
function rgba(hex,a){if(hex.startsWith('rgba'))return hex;const h=hex.replace('#','');const n=parseInt(h.length===3?h.split('').map(x=>x+x).join(''):h,16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`;}
function dust(c,t,n,col,seed,a,box){c.save();reset(c);c.globalCompositeOperation='screen';const [bx,by,bw,bh]=box||[0,0,W,H];
  for(let i=0;i<n;i++){const r0=hsh(seed+i*3.1),r1=hsh(seed+i*7.3),r2=hsh(seed+i*1.7);const x=bx+fr(r0+t*(.004+.01*r2)+Math.sin(t*.5+i)*.01)*bw,y=by+fr(r1-t*(.006+.012*r0))*bh,r=1.5+r2*r2*5;
    c.globalAlpha=a*(.4+.6*Math.abs(Math.sin(t*.8+i*1.3)));c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();}
// виньетка Династии: тяжёлая сверху и снизу
function dyVig(c,top,bot){c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,`rgba(4,4,8,${top})`],[.12,`rgba(4,4,8,${top*.35})`],[.28,'rgba(4,4,8,0)'],[.68,'rgba(4,4,8,0)'],[.86,`rgba(4,4,8,${bot*.55})`],[1,`rgba(4,4,8,${bot})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,0,W,0,[[0,'rgba(4,4,8,.45)'],[.14,'rgba(4,4,8,0)'],[.86,'rgba(4,4,8,0)'],[1,'rgba(4,4,8,.45)']]);c.fillRect(0,0,W,H);c.restore();}

/* ================= набор «под Династию»: без обводки, градиенты, свет, боке ================= */
T.amp=0;
const F=(pts,fill,o)=>fo(pts,fill,Object.assign({boil:0},o||{}));
const lgL=LGl,rgL=RGl;
function bokeh(c,t,n,col,seed,a,big){c.save();reset(c);c.globalCompositeOperation='screen';
  for(let i=0;i<n;i++){const r0=hsh(seed+i*3.1),r1=hsh(seed+i*7.3),r2=hsh(seed+i*1.7);const x=fr(r0+t*(.006+.012*r2))*W,y=fr(r1-t*(.008+.01*r0))*H,r=(big||1)*(6+r2*r2*40);
    const al=a*(.35+.65*Math.abs(Math.sin(t*.7+i*1.3)));c.fillStyle=rg(c,x,y,0,x,y,r,[[0,rgba(col,.55*al)],[.55,rgba(col,.22*al)],[1,rgba(col,0)]]);c.fillRect(x-r,y-r,2*r,2*r);}c.restore();}
function sky(stops,y0,y1){F(R(-2000,-3000,6000,6000),()=>lgL(0,y0,0,y1,stops));}
function sunAt(c,x,y,r,core,halo,a){const p=txp(x,y),z=zoom();glow(c,p[0],p[1],r*7*z,halo,.7*(a===undefined?1:a));glow(c,p[0],p[1],r*2.4*z,core,.9*(a===undefined?1:a));F(El(x,y,r,r,40),rgba(core,a===undefined?1:a));}
function rays(c,x,y,n,col,a,t){const p=txp(x,y);c.save();reset(c);c.globalCompositeOperation='screen';c.translate(p[0],p[1]);c.rotate(t*.02);
  for(let i=0;i<n;i++){const an=i/n*TAU,w=.05+.04*hsh(i);c.fillStyle=lg(c,0,0,Math.cos(an)*1400,Math.sin(an)*1400,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.beginPath();c.moveTo(0,0);c.arc(0,0,1600,an-w,an+w);c.closePath();c.fill();}c.restore();}
function haze(y0,y1,col,a){F(R(-2000,y0,6000,y1-y0),()=>lgL(0,y0,0,y1,[[0,rgba(col,0)],[.5,rgba(col,a)],[1,rgba(col,0)]]));}
function hill(pts,c0,c1,y0,y1){F(S(pts),()=>lgL(0,y0,0,y1,[[0,c0],[1,c1]]));}
// гора/холм по синусам — силуэт слоем
function ridge(yb,amp,seed,c0,c1,x0,x1){x0=x0===undefined?-800:x0;x1=x1===undefined?1900:x1;const p=[[x0,yb+900]];for(let x=x0;x<=x1;x+=40)p.push([x,yb-amp*(.5+.5*Math.sin(x*.004+seed)*.6+.4*Math.sin(x*.011+seed*2.3))]);p.push([x1,yb+900]);F(p,()=>lgL(0,yb-amp,0,yb+500,[[0,c0],[1,c1]]));}
function birds(c,t,n,y,col,seed){for(let i=0;i<n;i++){const x=fr(hsh(seed+i)+t*(.03+.02*hsh(i)))*1500-200,yy=y+hsh(seed+i*2)*160+Math.sin(t*2+i)*10,f=Math.sin(t*12+i*2),s=.6+hsh(i*5)*.6;
  push();tr(x,yy);sc(s);F([[-14,-6*f],[-4,-1],[0,2],[4,-1],[14,-6*f],[4,3],[0,5],[-4,3]],col);pop();}}
function bigNum(c,txt,cap,x,y,k,o){o=o||{};if(k<=0)return;const a=E.outB(clamp(k),1.6);c.save();reset(c);c.translate(x,y);c.scale(.7+.3*a,.7+.3*a);c.globalAlpha=Math.min(1,k*1.6);c.textAlign='center';c.textBaseline='middle';
  c.font=sfont(700,o.s||170,'Osw');c.shadowColor=o.glow||'rgba(255,170,40,.7)';c.shadowBlur=40;c.fillStyle=o.c0||'#ffcf5a';c.fillText(txt,0,0);c.shadowBlur=0;c.fillStyle=lg(c,0,-(o.s||170)*.45,0,(o.s||170)*.45,[[0,o.c0||'#fff0b0'],[.55,o.c1||'#ffc23a'],[1,o.c2||'#e0861a']]);c.fillText(txt,0,0);
  if(cap){c.font=sfont(600,24,'JBM');c.letterSpacing='4px';const w=c.measureText(cap).width+36;c.fillStyle='rgba(10,8,8,.7)';c.fillRect(-w/2,(o.s||170)*.5+6,w,40);c.fillStyle=o.cc||'#ffb04a';c.fillText(cap,0,(o.s||170)*.5+27);}c.restore();}

/* ================= люди: Наполеон ================= */
const NP={skin:'#f0c29c',skinL:'#ffdcbc',skinD:'#c98b66',skinS:'#a86a4c',hair:'#3a2618',coat:'#8e9196',coatL:'#b9bcc0',coatD:'#5b5e66',hat:'#16151a',hatL:'#3a3942',boot:'#121115',white:'#f2efe8'};
// треуголка «по-боевому», вид спереди/сзади: широкий полумесяц
function bicorne(back,lit){const P=S([[-236,-132],[-180,-176],[-110,-226],[-40,-256],[40,-256],[110,-226],[180,-176],[236,-132],[180,-138],[110,-150],[40,-158],[-40,-158],[-110,-150],[-180,-138]]);
  F(P,()=>lgL(0,-256,0,-130,[[0,NP.hatL],[.6,NP.hat],[1,'#0b0a0e']]),{shade:()=>{F(mv(P,0,8),'rgba(0,0,0,.25)');F(S([[-200,-150],[0,-170],[200,-150],[0,-162]]),'rgba(255,255,255,.06)');
    if(lit)F(S([[-236,-132],[-110,-226],[-40,-256],[-40,-246],[-110,-214],[-224,-134]]),rgba(lit,.55));}});
  if(!back){F(El(-70,-184,22,22,24),'#c8342e');F(El(-70,-184,15,15,20),'#f4f2ec');F(El(-70,-184,8,8,16),'#2a4fa8');F(R(-74,-226,8,48),'#d8b24a');}}
// лицо анфас. o: {look, blink, brow, mouth (0..1), rim, dark}
function napFace(o){o=o||{};const sk=o.dark?{L:'#c79a7c',m:'#a9785c',D:'#7c5440'}:{L:NP.skinL,m:NP.skin,D:NP.skinD};
  // шея и воротник шинели
  F(S([[-60,90],[60,90],[70,220],[-70,220]]),()=>lgL(0,90,0,220,[[0,sk.D],[1,'#6e4632']]));
  const CL=S([[-260,330],[-200,190],[-110,150],[-60,200],[0,250],[60,200],[110,150],[200,190],[260,330],[300,500],[-300,500]]);
  F(CL,()=>lgL(-300,0,300,0,[[0,NP.coatL],[.55,NP.coat],[1,NP.coatD]]),{shade:()=>{F(S([[-110,150],[-60,200],[0,250],[-40,320],[-130,260]]),'rgba(0,0,0,.18)');F(S([[0,250],[60,200],[110,150],[130,260],[40,320]]),'rgba(0,0,0,.3)');}});
  F(S([[-60,200],[0,250],[60,200],[40,330],[0,360],[-40,330]]),NP.white,{shade:()=>F(S([[0,250],[60,200],[40,330],[0,360]]),'rgba(120,120,140,.25)')});
  // уши
  for(const s of [-1,1])F(S([[s*98,-40],[s*122,-46],[s*128,-6],[s*116,30],[s*100,36]]),s<0?sk.m:sk.D);
  // голова
  const Hd=S([[0,-152],[64,-142],[98,-98],[106,-30],[98,40],[76,96],[40,128],[0,136],[-40,128],[-76,96],[-98,40],[-106,-30],[-98,-98],[-64,-142]]);
  F(Hd,()=>lgL(0,-150,0,136,[[0,sk.L],[.5,sk.m],[1,sk.D]]),{shade:()=>{
    F(R(20,-200,120,400),()=>lgL(20,0,110,0,[[0,rgba(NP.skinS,0)],[1,rgba(NP.skinS,.75)]])); // тень справа
    if(o.rim)F(S([[-108,-60],[-96,-110],[-70,-140],[-84,-100],[-96,-40],[-92,40],[-80,84],[-100,40]]),rgba(o.rim,.6));
    // нос: тень сбоку и кончик
    F(S([[4,-30],[16,-30],[22,30],[26,44],[10,40]]),rgba(NP.skinS,.45));F(El(4,40,20,12,20),rgba(sk.D,.6));F(El(-8,46,6,4,10),'rgba(70,30,20,.6)');F(El(16,46,6,4,10),'rgba(70,30,20,.6)');
    // скулы, подбородок
    F(El(-60,50,22,12,16),'rgba(220,120,100,.18)');F(El(60,50,22,12,16),'rgba(220,120,100,.18)');F(El(0,118,30,10,16),rgba(NP.skinS,.25));
    // рот
    const m=o.mouth||0;if(m>.05){F(S([[-26,80],[0,76],[26,80],[18,80+m*26],[0,84+m*30],[-18,80+m*26]]),'#4a1a1a');F(R(-20,78,40,6+m*4),'#f6f0e6');}
    else{F(S([[-26,80],[-10,76],[0,78],[10,76],[26,80],[0,84]]),'#9a4a40');F(S([[-20,84],[0,90],[20,84],[0,96]]),'rgba(190,100,80,.55)');}
  }});
  // глаза
  for(const s of [-1,1]){const ex=s*42,ey=-18,bl=o.blink||0,ry=13*(1-bl);
    if(bl>.85)F(S([[ex-28,ey],[ex,ey+6],[ex+28,ey],[ex,ey+2]]),'#3a2418');
    else{const EYE=S([[ex-30,ey+2],[ex-14,ey-ry],[ex+12,ey-ry-2],[ex+30,ey-2],[ex+14,ey+ry*.8],[ex-14,ey+ry*.75]]);
      F(EYE,'#fbf7f0',{shade:()=>{const lx=ex+(o.look||0)*6;F(El(lx,ey,14,14,24),()=>rgL(lx,ey-4,14,[[0,'#7a9ab6'],[1,'#34506c']]));F(El(lx,ey,6.5,6.5,16),'#0c0a0c');F(El(lx+5,ey-6,3.4,3.4,10),'#fff');
        F(R(ex-34,ey-ry-4,68,10),'rgba(150,90,70,.35)');}});
      F(S([[ex-32,ey+2],[ex-16,ey-ry-3],[ex+12,ey-ry-5],[ex+33,ey-3],[ex+12,ey-ry-1],[ex-14,ey-ry+1]]),'#2a1a14');} // верхнее веко
    const b=o.brow||0;F(S([[ex-34,-52-b*6+s*0],[ex-6,-62-b*8],[ex+30,-56-b*4],[ex+32,-48-b*4],[ex-6,-52-b*8],[ex-32,-44-b*6]].map(q=>[s<0?q[0]:2*ex-q[0],q[1]])),NP.hair);}
  // волосы: коротко, прядь на лбу
  F(S([[-100,-96],[-92,-130],[-60,-150],[0,-160],[60,-150],[94,-128],[102,-92],[80,-110],[40,-118],[10,-104],[-14,-118],[-40,-104],[-70,-112]]),()=>lgL(0,-160,0,-90,[[0,'#4a3220'],[1,'#2a1a10']]));
  F(S([[-14,-118],[6,-104],[0,-80],[-20,-70],[-12,-92]]),'#2e1d12');
  F(El(0,0,1,1,4),'rgba(0,0,0,0)');
  push();tr(0,10);bicorne(false,o.rim);pop();
}
// Наполеон со спины, руки за спиной. Ноги на y=0, рост ≈ 900. rim — цвет контрового света, L — с какой стороны свет (-1 слева, 1 справа)
function napBack(o){o=o||{};const rim=o.rim||'#ffcf8a',L=o.L===undefined?-1:o.L,cT='#7c7f86',cB='#43464d';
  F(S([[-170,-4],[170,-4],[260,46],[-260,46]]),'rgba(0,0,0,.4)');
  for(const s of [-1,1]){const B=S([[s*34-26,-300],[s*34+28,-300],[s*34+30,-40],[s*34+42,-6],[s*34+38,6],[s*34-32,6],[s*34-30,-40]]);
    F(B,()=>lgL(0,-300,0,0,[[0,'#2c2a30'],[1,NP.boot]]),{shade:()=>F(R(s*34+(L<0?-28:16),-300,12,300),rgba(rim,.55))});}
  const C=S([[-56,-744],[-104,-728],[-128,-696],[-130,-612],[-114,-530],[-122,-440],[-142,-330],[-162,-250],[-120,-238],[0,-232],[120,-238],[162,-250],[142,-330],[122,-440],[114,-530],[130,-612],[128,-696],[104,-728],[56,-744]]);
  F(C,()=>lgL(0,-744,0,-232,[[0,cT],[1,cB]]),{shade:()=>{F(mv(C,-L*16,0),'rgba(0,0,0,.0)');
    F(S([[L*40,-744],[L*140,-700],[L*170,-240],[L*120,-240],[L*104,-520],[L*90,-700]]),()=>lgL(L*90,0,L*168,0,[[0,rgba(rim,0)],[1,rgba(rim,.8)]])); // кромка света
    F(S([[-L*150,-700],[-L*120,-700],[-L*120,-240],[-L*168,-240]]),rgba(rim,.18));
    for(const x of [-80,-30,30,80])F(S([[x-3,-500],[x+5,-500],[x+14,-240],[x-6,-240]]),'rgba(0,0,0,.14)');F(S([[-4,-520],[4,-520],[8,-232],[-8,-232]]),'rgba(0,0,0,.22)');}});
  // руки: плечо — локоть — кисти сцеплены за спиной
  for(const s of [-1,1]){const A2=tube([[s*114,-700],[s*132,-580],[s*34,-506]],[62,56,50],[1,1]);
    F(A2,()=>lgL(0,-700,0,-500,[[0,cT],[1,cB]]),{shade:()=>{if(s===L)F(tube([[s*124,-700],[s*142,-580],[s*44,-506]],[20,18,14]),rgba(rim,.6));}});
    F(El(s*44,-508,26,24,20),'#9aa0a8');}
  F(El(-16,-504,28,22,20),()=>lgL(0,-526,0,-482,[[0,NP.skin],[1,NP.skinD]]));F(El(14,-500,26,21,20),()=>lgL(0,-521,0,-479,[[0,NP.skinL],[1,NP.skinD]]));
  // воротник-пелерина
  F(S([[-112,-726],[-70,-756],[0,-766],[70,-756],[112,-726],[100,-690],[0,-682],[-100,-690]]),()=>lgL(0,-766,0,-682,[[0,'#9a9da4'],[1,'#6a6d74']]),{shade:()=>F(R(L<0?-116:96,-770,20,90),rgba(rim,.7))});
  // шея, уши, затылок
  F(R(-30,-800,60,60),'#a06c50');for(const s of [-1,1])F(El(s*50,-836,10,17,14),s===L?rgba(rim,.95):'#b97a5c');
  const Hd=S([[0,-904],[42,-892],[54,-850],[48,-812],[26,-794],[0,-790],[-26,-794],[-48,-812],[-54,-850],[-42,-892]]);
  F(Hd,()=>lgL(0,-904,0,-790,[[0,'#4a3424'],[1,'#2a1c12']]),{shade:()=>F(R(L<0?-58:40,-910,18,130),rgba(rim,.5))});
  push();tr(0,-820);sc(.8);bicorne(true,rim);pop();
}

/* ================= солдаты ================= */
// маленький солдат анфас для толпы (быстро, прямо на холст). s — масштаб, col — мундир
function soldier(c,x,y,s,o){const p=txp(x,y),z=zoom()*s,k=o.k||0;c.save();reset(c);c.translate(p[0],p[1]);c.scale(z,z);
  c.fillStyle=o.leg||'#e8e4da';c.fillRect(-9,-36,7,36);c.fillRect(2,-36,7,36);
  c.fillStyle=o.coat||'#24408a';c.beginPath();c.moveTo(-13,-80);c.lineTo(13,-80);c.lineTo(15,-34);c.lineTo(-15,-34);c.closePath();c.fill();
  c.strokeStyle='rgba(240,236,226,.9)';c.lineWidth=3;c.beginPath();c.moveTo(-12,-78);c.lineTo(12,-40);c.moveTo(12,-78);c.lineTo(-12,-40);c.stroke();
  c.fillStyle=o.skin||'#e8b48e';c.beginPath();c.ellipse(0,-90,7.5,9,0,0,TAU);c.fill();
  c.fillStyle='#141218';c.fillRect(-9,-118,18,22);c.fillStyle='#c9a24a';c.fillRect(-4,-110,8,6);c.fillStyle='#d23a30';c.beginPath();c.arc(0,-120,4,0,TAU);c.fill();
  c.strokeStyle='#3a2a20';c.lineWidth=2.4;c.beginPath();c.moveTo(14,-40);c.lineTo(18,-150);c.stroke();c.strokeStyle='#d6dbe2';c.lineWidth=1.6;c.beginPath();c.moveTo(18,-150);c.lineTo(19,-176);c.stroke();
  if(o.rim){c.fillStyle=o.rim;c.globalAlpha=.55;c.fillRect(-15,-80,3,46);c.fillRect(-9,-118,3,22);}
  c.restore();}
// толпа в перспективе: ряды от горизонта к зрителю
function crowd(c,t,o){const {hz,yb,x0,x1,n,seed}=o;for(let r=0;r<n;r++){const u=r/(n-1),y=lerp(hz,yb,u*u),s=lerp(o.s0||.12,o.s1||1.1,u*u),dx=lerp(o.dx0||14,o.dx1||110,u*u);
    const xs=Math.floor((x1-x0)/dx);for(let i=0;i<=xs;i++){const x=x0+i*dx+(r%2)*dx*.5+(hsh(seed+r*31+i)-.5)*dx*.3,mb=Math.abs(Math.sin(t*6+i*.7+r))*3*s;
      if(o.skip&&o.skip(x,y))continue;soldier(c,x,y-mb,s,{rim:o.rim,coat:o.coat,leg:o.leg,skin:o.skin});}}}
// знамя с орлом
function eagleFlag(c,t,x,y,s,ph){push();tr(x,y);sc(s);F(R(-4,-420,8,420),'#4a3426');F(S([[-14,-420],[14,-420],[22,-446],[0,-470],[-22,-446]]),'#e0b84a');
  const wv=k=>Math.sin(t*4+ph+k*3)*12*k;const fl=[[4,-410],[150,-410+wv(1)],[150,-300+wv(1)],[4,-300]];
  F(S([[4,-410],[54,-410+wv(.33)],[54,-300+wv(.33)],[4,-300]],true,4),'#2a4fa8');F(S([[54,-410+wv(.33)],[104,-410+wv(.66)],[104,-300+wv(.66)],[54,-300+wv(.33)]],true,4),'#f1ede4');F(S([[104,-410+wv(.66)],[150,-410+wv(1)],[150,-300+wv(1)],[104,-300+wv(.66)]],true,4),'#c8342e');pop();}
// солдат крупно (лицо, кивер), для кадра «лица»
function soldierFace(o){const sk={L:'#f2c4a0',m:'#dca27c',D:'#b07656'};
  // мундир: тёмно-синий, красный воротник, белые лацканы с пуговицами, эполеты, белые перевязи
  const U=S([[-190,520],[-200,300],[-168,200],[-80,166],[0,176],[80,166],[168,200],[200,300],[190,520]]);
  F(U,()=>lgL(-200,0,200,0,[[0,'#3456a8'],[.6,'#243e86'],[1,'#172a60']]),{shade:()=>{
    F(S([[-70,190],[0,214],[70,190],[60,420],[0,440],[-60,420]]),'#f1ede4');for(const y of [240,290,340,390])for(const s of [-1,1])F(El(s*44,y,7,7,10),'#e3b54a');
    F(S([[-150,230],[150,440],[150,470],[-150,260]]),'rgba(240,236,226,.0)');}});
  for(const s of [-1,1])F(S([[s*120,184],[s*186,196],[s*206,236],[s*190,250],[s*120,226]]),'#c8342e');
  F(S([[-70,150],[70,150],[78,206],[0,222],[-78,206]]),'#c8342e',{shade:()=>F(R(-80,200,160,10),'rgba(0,0,0,.25)')});
  F(R(-44,96,88,64),()=>lgL(0,96,0,160,[[0,sk.D],[1,'#7a4c36']]));
  for(const s of [-1,1])F(S([[s*90,-30],[s*110,-36],[s*114,0],[s*104,30],[s*90,34]]),sk.D);
  const Hd=S([[0,-122],[58,-116],[90,-80],[98,-20],[90,40],[70,92],[38,118],[0,126],[-38,118],[-70,92],[-90,40],[-98,-20],[-90,-80],[-58,-116]]);
  F(Hd,()=>lgL(0,-122,0,126,[[0,sk.L],[.5,sk.m],[1,sk.D]]),{shade:()=>{F(R(16,-200,110,400),()=>lgL(16,0,100,0,[[0,'rgba(140,80,60,0)'],[1,'rgba(140,80,60,.7)']]));
    if(o.rim)F(S([[-100,-40],[-90,-86],[-76,-70],[-88,0],[-80,60],[-96,30]]),rgba(o.rim,.6));
    F(S([[2,-22],[13,-22],[19,30],[22,42],[8,38]]),'rgba(140,80,60,.45)');F(El(4,38,18,11,20),'rgba(170,100,80,.5)');
    F(S([[-52,66],[-28,54],[0,60],[28,54],[52,66],[34,76],[0,68],[-34,76]]),o.must||'#4a2e1c');F(S([[-20,86],[0,90],[20,86],[0,96]]),'#8a4038');}});
  for(const s of [-1,1]){const ex=s*38,ey=-10,ry=11*(1-(o.blink||0));const EYE=S([[ex-26,ey+2],[ex-11,ey-ry],[ex+11,ey-ry-2],[ex+26,ey-2],[ex+11,ey+ry*.8],[ex-11,ey+ry*.75]]);
    F(EYE,'#fbf7f0',{shade:()=>{const lx=ex+(o.look||0)*6;F(El(lx,ey,12,12,24),()=>rgL(lx,ey-4,12,[[0,o.iris||'#8a6a4a'],[1,'#3a2a1a']]));F(El(lx,ey,5.5,5.5,14),'#0c0a0c');F(El(lx+4,ey-5,2.8,2.8,10),'#fff');F(R(ex-30,ey-ry-4,60,8),'rgba(150,90,70,.35)');}});
    F(S([[ex-28,ey+2],[ex-13,ey-ry-3],[ex+11,ey-ry-5],[ex+29,ey-3],[ex+11,ey-ry-1],[ex-13,ey-ry+1]]),'#2a1a14');
    F(S([[ex-30,-40],[ex-4,-50],[ex+26,-44],[ex+28,-36],[ex-4,-40],[ex-28,-32]].map(q=>[s<0?q[0]:2*ex-q[0],q[1]])),o.must||'#3a2418');}
  // кивер: чуть шире кверху, козырёк, ромб-бляха, кокарда, помпон, чешуйчатый подбородный ремень
  for(const s of [-1,1])F(S([[s*92,-70],[s*102,-70],[s*96,60],[s*86,60]]),'#d8b24a');
  const SH=S([[-104,-104],[104,-104],[116,-262],[-116,-262]],true,2);F(SH,()=>lgL(-116,0,116,0,[[0,'#302f36'],[.4,'#1a191e'],[1,'#0b0a0e']]),{shade:()=>{F(R(-116,-262,232,16),'#0a090c');if(o.rim)F(R(-116,-262,14,170),rgba(o.rim,.45));}});
  F(S([[-112,-104],[112,-104],[120,-86],[0,-74],[-120,-86]]),'#0c0b0e');
  F(S([[0,-238],[34,-186],[0,-132],[-34,-186]]),()=>lgL(0,-238,0,-132,[[0,'#ffe08a'],[1,'#b8862a']]));F(S([[-12,-196],[0,-210],[12,-196],[0,-172]]),'#8a6020');
  F(El(0,-252,15,15,20),'#c8342e');F(El(0,-252,9,9,16),'#f1ede4');F(El(0,-252,4,4,12),'#2a4fa8');F(El(0,-286,18,14,16),'#c8342e');
}

/* ================= лошадь (сбоку), сани ================= */
function horse(o){o=o||{};const col=o.col||'#d9dadc',cd=o.cd||'#9fa3aa',ph=o.ph||0,g=o.gallop||0,dead=o.dead;
  if(dead){push();rot(-.06);F(S([[-220,-40],[-120,-110],[60,-120],[180,-90],[240,-40],[200,-6],[-200,-6]]),()=>lgL(0,-120,0,0,[[0,col],[1,cd]]));
    F(S([[180,-70],[300,-90],[360,-60],[340,-30],[260,-30],[200,-20]]),cd);F(S([[-220,-40],[-300,-30],[-320,-6],[-230,-10]]),o.mane||'#2a2228');for(const x of [-140,-60,40,120])F(tube([[x,-20],[x+70,-14],[x+120,-8]],[22,16,12]),cd);pop();return;}
  const leg=(x,y,a1,a2,front)=>{const kn=[x+Math.sin(a1)*90,y+Math.cos(a1)*90],ft=[kn[0]+Math.sin(a1+a2)*96,kn[1]+Math.cos(a1+a2)*96];
    F(tube([[x,y],kn,ft],[46,26,22],[1,1]),()=>lgL(0,y,0,y+190,[[0,col],[1,cd]]));F(El(ft[0]+4,ft[1]+4,14,9,12),'#2a2228');};
  const sw=(k,ofs)=>Math.sin(ph*TAU+ofs)*(g?.9:.35)*k;
  // дальние ноги темнее
  leg(-130,-200,sw(1,PI)-.1,Math.max(0,-sw(1,PI))*1.2,0);leg(120,-200,sw(1,0),Math.max(0,sw(1,0))*1.4,1);
  const B=S([[-200,-260],[-120,-310],[40,-318],[150,-300],[200,-250],[190,-190],[110,-170],[-120,-170],[-210,-200]]);
  F(B,()=>lgL(0,-320,0,-170,[[0,col],[1,cd]]),{shade:()=>{if(o.rim)F(S([[-200,-262],[-120,-316],[40,-324],[150,-306],[150,-296],[40,-306],[-120,-298]]),rgba(o.rim,.6));}});
  // шея и голова
  const N=S([[120,-300],[190,-390],[250,-470],[290,-500],[330,-470],[300,-420],[250,-330],[200,-230]]);F(N,()=>lgL(0,-500,0,-230,[[0,col],[1,cd]]));
  F(S([[280,-500],[360,-440],[380,-410],[350,-392],[300,-420],[270,-460]]),()=>lgL(0,-500,0,-390,[[0,col],[1,cd]]));F(El(300,-470,7,6,10),'#1a1418');
  F(S([[278,-504],[286,-540],[300,-506]]),cd);F(S([[120,-300],[180,-394],[244,-476],[262,-490],[238,-440],[176,-350],[136,-290]]),o.mane||'#5a5560');
  F(S([[-200,-250],[-250,-200+Math.sin(ph*TAU)*10],[-270,-110+Math.sin(ph*TAU+1)*14],[-236,-130],[-214,-200]]),o.mane||'#5a5560');
  leg(-120,-200,sw(1,0),Math.max(0,sw(1,0))*1.2,0);leg(140,-200,sw(1,PI),Math.max(0,sw(1,PI))*1.4,1);
}

/* ================= Москва ================= */
function kremlin(c,t,o){o=o||{};const night=o.night,fire=o.fire||0,lit=o.lit||'#ffcf8a';
  const wall=night?['#3a1a1c','#1e0d10']:['#b5523e','#6e2a28'],roofG=night?'#1e2a22':'#3f6a4a',gold=night?'#8a6a2a':'#f0c24a',white=night?'#5a5258':'#efe6d8';
  // дальний город
  for(let i=0;i<26;i++){const x=-300+i*70+hsh(i)*30,h=40+hsh(i*3)*90;F(R(x,o.y-h,64,h+10),night?'#160c10':'#9a6a6a');if(hsh(i*7)>.5){F(El(x+32,o.y-h-14,12,16,14),night?'#2a1a12':'#d9a54a');F(R(x+30,o.y-h-44,4,20),night?'#2a1a12':'#d9a54a');}}
  // колокольня Ивана Великого
  const bx=520,by=o.y-60;F(R(bx-40,by-420,80,420),()=>lgL(bx-40,0,bx+40,0,[[0,white],[1,night?'#3a3238':'#c9bfb0']]));F(R(bx-30,by-540,60,120),white);F(R(bx-22,by-620,44,80),white);F(El(bx,by-640,30,40,24),gold);F(R(bx-3,by-720,6,60),gold);
  for(const y of [by-380,by-300,by-220,by-500,by-590])F(R(bx-34,y,68,6),night?'#2a2228':'#c2b6a4');
  // соборы — купола
  for(const [x,y,s] of [[680,o.y-140,1],[760,o.y-170,1.2],[840,o.y-140,1],[380,o.y-150,.9]]){F(R(x-34*s,y,68*s,140),white);F(R(x-20*s,y-40*s,40*s,40*s),white);F(S([[x-26*s,y-40*s],[x,y-100*s],[x+26*s,y-40*s]]),gold);F(R(x-2,y-130*s,4,32*s),gold);}
  // стена с зубцами-«ласточкиными хвостами» и башнями
  const wy=o.y;F(R(-300,wy-120,1700,520),()=>lgL(0,wy-120,0,wy+400,[[0,wall[0]],[1,wall[1]]]));
  for(let x=-300;x<1400;x+=40){F([[x+4,wy-120],[x+4,wy-150],[x+14,wy-140],[x+24,wy-150],[x+24,wy-120]],wall[0]);}
  for(const [x,h] of [[60,260],[300,220],[980,300]]){F(R(x-50,wy-h,100,h+20),()=>lgL(x-50,0,x+50,0,[[0,wall[0]],[1,wall[1]]]));F(S([[x-60,wy-h],[x,wy-h-150],[x+60,wy-h]]),roofG);F(R(x-2,wy-h-190,4,40),gold);}
  // Спасская (с двуглавым орлом — звезды в 1812 не было)
  const sx=180,sh=420;F(R(sx-70,wy-sh,140,sh+30),()=>lgL(sx-70,0,sx+70,0,[[0,wall[0]],[1,wall[1]]]));F(R(sx-52,wy-sh-120,104,120),wall[0]);F(R(sx-34,wy-sh-200,68,80),wall[0]);
  F(El(sx,wy-sh-60,30,30,24),night?'#c9b48a':'#f4ecd8');F(S([[sx-40,wy-sh-200],[sx,wy-sh-340],[sx+40,wy-sh-200]]),roofG);F(R(sx-2,wy-sh-380,4,40),gold);F(S([[sx-16,wy-sh-392],[sx,wy-sh-376],[sx+16,wy-sh-392],[sx,wy-sh-404]]),gold);
  // Покровский собор (Василия Блаженного) — пёстрые луковицы
  const vb=[[1080,wy-240,1.1,'#c8342e'],[1150,wy-200,.9,'#2f7a4a'],[1010,wy-200,.9,'#2a5fa8'],[1220,wy-160,.8,'#e0b84a']];
  F(R(980,wy-180,280,200),night?'#2a1416':'#c86a52');for(const [x,y,s,cl] of vb){F(R(x-26*s,y,52*s,120),night?'#2a1416':'#d8826a');F(S([[x-36*s,y],[x-34*s,y-40*s],[x,y-90*s],[x+34*s,y-40*s],[x+36*s,y]]),night?'#20161a':cl,{shade:()=>{for(let k=-3;k<4;k++)F([[x+k*12*s,y],[x+k*12*s+14*s,y-90*s],[x+k*12*s+20*s,y-90*s],[x+k*12*s+6*s,y]],'rgba(255,255,255,.22)');}});F(R(x-2,y-120*s,4,30*s),gold);}
  if(!night)F(R(-300,wy-640,1700,700),()=>lgL(0,wy-640,0,wy,[[0,'rgba(255,190,120,0)'],[1,'rgba(255,190,120,.18)']]));
}
// пламя над крышами: языки разной высоты, качаются, слой тёмно-красный → оранжевый → жёлтый
function flames(c,t,x,y,w,h,k){if(k<=0)return;const n=Math.ceil(w/34);
  for(const [cl,sh,hk] of [['rgba(170,30,20,.85)',0,1.15],['rgba(255,110,30,.92)',6,.9],['rgba(255,214,110,.95)',12,.55]])
    for(let i=0;i<n;i++){const xx=x+i*34+hsh(i*3)*18,base=(.45+hsh(i*7)*.9)*h*k,hh=base*hk*(.8+.2*Math.sin(t*(7+hsh(i)*5)+i*2.1))*(.85+.3*vn(t*2+i)),sw=(vn(t*1.6+i*.7)-.5)*50*hk,wd=(18+hsh(i*11)*16)*(hk>1?1.2:hk);
      F(S([[xx-wd,y+sh],[xx-wd*.8+sw*.2,y-hh*.35],[xx-wd*.25+sw*.7,y-hh*.75],[xx+sw,y-hh],[xx+wd*.35+sw*.6,y-hh*.6],[xx+wd*.8+sw*.2,y-hh*.3],[xx+wd,y+sh]]),cl);}
  const p=txp(x+w/2,y-h*.4);glow(T.g,p[0],p[1],(w+h)*zoom()*.8,'#ff6a1a',.5*k);}
function smoke(c,t,x,y,s,a,seed){for(let i=0;i<7;i++){const u=fr(t*.08+i/7+hsh(seed+i)),yy=y-u*900*s,xx=x+Math.sin(u*4+i)*60*s+u*140*s,r=(60+u*220)*s;
  F(El(xx,yy,r,r*.8,28),rgba('#1a0e0e',a*(1-u)*.85));}}
function izba(x,y,s,o){push();tr(x,y);sc(s);F(R(-90,-110,180,110),()=>lgL(-90,0,90,0,[[0,'#8a5a36'],[1,'#5a3820']]),{shade:()=>{for(let k=-100;k<0;k+=18)F(R(-90,k,180,3),'rgba(0,0,0,.25)');}});
  F(S([[-110,-104],[0,-190],[110,-104]]),o.roof||'#6a4a30');F(R(-24,-80,48,40),o.win||'#2a1a12');pop();}

/* ================= HUD и субтитры (как у Династии) ================= */
function dyHud(c,t,left,right,ch,k,clock){c.save();reset(c);c.shadowColor='rgba(0,0,0,.85)';c.shadowBlur=10;
  const [l1,l2]=String(left).split(' · ');c.fillStyle='#ff5a36';c.beginPath();c.arc(66,128,5,0,TAU);c.fill();
  c.font=sfont(600,20,'JBM');c.letterSpacing='3px';c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='rgba(235,235,235,.82)';c.fillText(l1,82,135);
  if(l2){const w=c.measureText(l1+' · ').width;c.fillStyle='rgba(235,235,235,.5)';c.fillText(' · ',82+c.measureText(l1).width,135);c.fillStyle='#ffa040';c.fillText(l2,82+w,135);}
  c.textAlign='right';c.font=sfont(600,40,'JBM');c.fillStyle='rgba(245,245,245,.95)';c.fillText(right,W-66,140);
  const y=1760;c.font=sfont(600,17,'JBM');c.textAlign='left';c.fillStyle='rgba(235,235,235,.7)';c.fillText(ch,80,y);c.textAlign='right';c.fillStyle='rgba(235,235,235,.45)';c.fillText(clock,W-80,y);
  c.shadowBlur=0;c.strokeStyle='rgba(255,255,255,.22)';c.lineWidth=2;c.beginPath();c.moveTo(80,y+30);c.lineTo(W-80,y+30);c.stroke();
  for(let i=0;i<=24;i++){const x=lerp(80,W-80,i/24);c.beginPath();c.moveTo(x,y+30);c.lineTo(x,y+(i%4?24:20));c.stroke();}
  const px=lerp(80,W-80,clamp(k));c.strokeStyle='#ff9a2e';c.lineWidth=3;c.beginPath();c.moveTo(80,y+30);c.lineTo(px,y+30);c.stroke();c.fillStyle='#ff9a2e';c.save();c.translate(px,y+30);c.rotate(PI/4);c.fillRect(-6,-6,12,12);c.restore();
  c.strokeStyle='rgba(255,255,255,.28)';c.lineWidth=2;const m=36,L2=26;for(const [x,yy,dx,dy] of [[m,m+40,1,1],[W-m,m+40,-1,1],[m,H-m,1,-1],[W-m,H-m,-1,-1]]){c.beginPath();c.moveTo(x,yy+dy*L2);c.lineTo(x,yy);c.lineTo(x+dx*L2,yy);c.stroke();}
  c.restore();}
function dySub(c,ws,t){c.save();reset(c);c.font=sfont(700,96,'Osw');const sp=c.measureText(' ').width*.9;const m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc2=Math.min(1,940/tot);
  c.translate(540,1230);c.scale(sc2,sc2);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';
  for(let i=0;i<ws.length;i++){const w=ws[i],on=t>=w.a;c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=24;c.shadowOffsetY=4;
    if(!on){c.fillStyle='rgba(150,150,150,.4)';c.fillText(w.t,x,0);}
    else if(w.acc){c.fillStyle='#ff8a1e';c.shadowColor='rgba(255,60,0,.65)';c.shadowBlur=30;c.fillText(w.t,x,0);c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=6;c.fillStyle=lg(c,0,-40,0,40,[[0,'#ffd27a'],[1,'#ff7a12']]);c.fillText(w.t,x,0);}
    else{c.fillStyle='#ffffff';c.fillText(w.t,x,0);}x+=m[i]+sp;}c.restore();}
/* ================= кадры ================= */
const CAM=(c,z,cx,cy)=>{tr(540,960);sc(z);tr(-cx,-cy);};
const SUN='#ffd690',SUNC='#fff6dc';
// 1. Холм на рассвете: Наполеон со спины, внизу — войско до горизонта
function s_hill(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.35,1.0,u),lerp(470,540,u),lerp(1180,960,u));
  sky([[0,'#1a1d3a'],[.38,'#4a3560'],[.62,'#c0586a'],[.8,'#ff9a5a'],[1,'#ffe0a0']],-400,780);
  rays(c,660,760,14,'#ffd8a0',.07,t);sunAt(c,660,760,46,SUNC,'#ff9e50');
  ridge(780,40,1.3,'#7a4a66','#4a2e4a');haze(700,860,'#ffb080',.35);
  crowd(c,t,{hz:800,yb:1180,x0:-200,x1:1300,n:16,seed:3,s0:.08,s1:.38,dx0:10,dx1:40,rim:'#ffc98a',coat:'#2a3c78'});
  for(const [x,y,s] of [[150,1000,.5],[820,1040,.55],[980,960,.4],[330,930,.35]])eagleFlag(c,t,x,y,s,x);
  haze(1100,1300,'#5a2e48',.5);
  hill([[-300,1960],[-300,1460],[120,1420],[420,1400],[760,1440],[1300,1500],[1300,1960]],'#2a1a2a','#120a14',1400,1960);
  for(let i=0;i<40;i++){const x=-200+i*40,h=20+hsh(i)*30;F([[x,1440-((x-420)**2)*.00015],[x+6,1440-((x-420)**2)*.00015-h],[x+12,1440-((x-420)**2)*.00015]],'#1e121e');}
  push();tr(420,1430);sc(.95);napBack({rim:'#ffc27a',L:1});pop();
  birds(c,t,5,500,'rgba(40,20,40,.8)',7);
  pop();bokeh(c,t,22,'#ffc890',5,.8,1);}
// 2. Армия до горизонта + 600 000
function s_army(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.08,u),540,lerp(1000,930,u));
  sky([[0,'#20203e'],[.45,'#6a3a5e'],[.75,'#ff8a5a'],[1,'#ffd28a']],-300,720);sunAt(c,820,700,40,SUNC,'#ff9e50');rays(c,820,700,12,'#ffd8a0',.06,t);
  ridge(720,36,2.1,'#8a4e62','#5a3048');haze(650,800,'#ffb080',.4);
  crowd(c,t,{hz:720,yb:1900,x0:-260,x1:1340,n:22,seed:11,s0:.07,s1:1.25,dx0:9,dx1:120,rim:'#ffc98a',coat:'#2a3c78'});
  for(const [x,y,s] of [[160,860,.32],[520,820,.26],[880,880,.34],[300,1000,.5],[760,1060,.6]])eagleFlag(c,t,x,y,s,x*.01);
  pop();bigNum(c,'≈ 600 000','ВЕЛИКАЯ АРМИЯ',540,380,inv(.25,.75,t));bokeh(c,t,18,'#ffc890',9,.7,1);}
// 3. Лица солдат
function s_faces(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.07,u),540,960);
  sky([[0,'#2a1e3e'],[.5,'#7a3e5a'],[.8,'#ff8a50'],[1,'#ffc480']],0,1300);
  for(let i=0;i<14;i++){const x=40+i*80;F(R(x,180+hsh(i)*60,5,1300),'#3a2a2a');F([[x-6,180+hsh(i)*60],[x+2,120+hsh(i)*60],[x+11,180+hsh(i)*60]],'#d8dde4');}
  eagleFlag(c,t,900,900,1.0,1);
  const bl=k=>((t+k)%2.9)<.12?1:0,lk=Math.sin(t*.9)*.6;
  push();tr(560,690);sc(.62);soldierFace({rim:'#ffb070',blink:bl(.5),look:lk});pop();
  push();tr(250,1010);sc(.9);soldierFace({rim:'#ffb070',blink:bl(1.3),look:.5,must:'#2a1a10',iris:'#5a7a9a'});pop();
  push();tr(800,1080);sc(1.0);soldierFace({rim:'#ffb070',blink:bl(2.1),look:-.6,must:'#6a4a2a'});pop();
  pop();bokeh(c,t,16,'#ffc890',13,.7,1.3);}
// Москва на закате: Наполеон со спины на Поклонной горе
function s_kremlin(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.12,1.0,u),lerp(560,520,u),980);
  sky([[0,'#26223e'],[.45,'#6a3a5a'],[.75,'#ff8a50'],[1,'#ffd48a']],-200,980);sunAt(c,300,880,52,SUNC,'#ff9a48');rays(c,300,880,12,'#ffd8a0',.06,t);
  haze(820,1000,'#ffb080',.35);
  push();tr(0,0);kremlin(c,t,{y:1180});pop();
  F(R(-400,1180,1900,300),()=>lgL(0,1180,0,1480,[[0,'#6a2e2e'],[1,'#2a121a']]));
  hill([[-300,1960],[-300,1560],[300,1500],[700,1520],[1300,1600],[1300,1960]],'#241420','#0e080e',1500,1960);
  push();tr(760,1530);sc(.82);napBack({rim:'#ffc27a',L:-1});pop();
  birds(c,t,6,560,'rgba(40,20,40,.8)',3);
  pop();bokeh(c,t,18,'#ffc890',21,.7,1);}
// Ночь, Москва горит; Наполеон в окне Кремля
function s_fire(c,t,d){const u=E.ioS(t/d),k=E.outQ(inv(0,.9,t));push();CAM(c,lerp(1.0,1.1,u),540,960);
  sky([[0,'#0c0a16'],[.5,'#3a1418'],[.85,'#a8301a'],[1,'#ff7a2a']],0,1250);
  for(let i=0;i<5;i++)smoke(c,t,100+i*220,1050,.9+hsh(i)*.5,.8*k,i);
  kremlin(c,t,{y:1260,night:true});
  flames(c,t,-200,1150,1500,320,k);flames(c,t,-100,1080,700,220,k*.8);
  // искры
  for(let i=0;i<40;i++){const x=hsh(i*3)*1300-100,y=1100-fr(t*.25+hsh(i))*900;F(El(x,y,3,3,6),rgba('#ffd080',.8*(1-fr(t*.25+hsh(i)))));}
  // окно: тёмная арка, Наполеон силуэтом на фоне пожара
  F([[-300,-300],[1400,-300],[1400,2300],[-300,2300],[-300,-300],[160,300],[160,1640],[920,1640],[920,300],[540,140],[160,300]],'#0c0808',{});
  F(S([[160,300],[540,140],[920,300],[920,330],[540,170],[160,330]]),'#2a1410');
  F(R(150,1640,780,40),'#1a0e0c');F(R(530,300,20,1340),'rgba(20,10,8,.85)');F(R(160,900,760,18),'rgba(20,10,8,.85)');
  push();tr(400,1700);sc(1.05);napBack({rim:'#ff8a3a',L:1});pop();
  pop();bokeh(c,t,26,'#ffa050',31,.9,1.1);const p=[540,1100];glow(c,p[0],p[1],900,'#ff5a1a',.18);}
// Метель: солдаты бредут
function s_frozen(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.06,u),lerp(540,600,u),960);
  sky([[0,'#0e1426'],[.55,'#3a4a6a'],[1,'#8a9ab4']],0,1200);sunAt(c,760,820,30,'#e8eef8','#a8b8d8',.6);
  ridge(980,40,3.3,'#5a6a88','#3a4866');haze(900,1100,'#c8d4e8',.5);
  F(R(-400,1160,1900,900),()=>lgL(0,1160,0,1960,[[0,'#b8c6dc'],[1,'#6e7e9a']]));
  for(let i=0;i<9;i++){const x=-120+i*150+t*40*(1+hsh(i)*.2),y=1180+hsh(i*3)*40,s=.5+hsh(i)*.15,bob=Math.abs(Math.sin(t*3+i))*6;
    push();tr(x,y-bob);sc(s);// бредущий силуэт: шинель, одеяло на плечах, ружьё
    F(S([[-40,-260],[40,-260],[60,-80],[50,0],[-50,0],[-60,-80]]),'#1e2840');F(S([[-56,-250],[0,-290],[56,-250],[70,-150],[-70,-150]]),'#3a3040');
    F(El(0,-300,26,30,16),'#2a2430');F(tube([[30,-240],[90,-380]],[8,6],[1,1]),'#2a2020');
    F(S([[-20,0],[-34,40],[-10,40]]),'#141824');F(S([[20,0],[10,40],[34,40]]),'#141824');pop();}
  F(R(-400,1300,1900,700),()=>lgL(0,1300,0,1960,[[0,'rgba(220,230,245,0)'],[1,'rgba(220,230,245,.5)']]));
  pop();
  // снег косыми чертами
  c.save();reset(c);c.strokeStyle='rgba(240,245,255,.75)';c.lineCap='round';for(let i=0;i<220;i++){const x=fr(hsh(i)+t*.35)*1300-110,y=fr(hsh(i*7)+t*(.5+.4*hsh(i*3)))*1920,l=10+hsh(i*5)*30;c.lineWidth=1.5+hsh(i*9)*3;c.beginPath();c.moveTo(x,y);c.lineTo(x-l*.6,y-l);c.stroke();}c.restore();}
// Имя: лицо Наполеона крупно
function s_name(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.08,1.0,u),540,lerp(940,980,u));
  sky([[0,'#140e1c'],[.6,'#3a1e2a'],[1,'#7a3a2a']],0,1920);glow(c,300,700,700,'#ff9a50',.35);
  push();tr(540,1000);sc(1.55);napFace({rim:'#ffb070',blink:((t+.4)%3)<.12?1:0,look:Math.sin(t*.7)*.4,brow:.3});pop();
  pop();bokeh(c,t,18,'#ffc890',41,.8,1.2);
  const k=inv(.5,1.0,t);if(k>0){c.save();reset(c);c.globalAlpha=k;c.textAlign='center';c.textBaseline='middle';c.font=sfont(700,92,'Osw');c.letterSpacing='4px';c.shadowColor='rgba(255,160,40,.7)';c.shadowBlur=36;
    c.fillStyle=lg(c,0,280,0,380,[[0,'#fff0b0'],[.6,'#ffc23a'],[1,'#e0861a']]);c.fillText('НАПОЛЕОН',540,300);c.fillText('БОНАПАРТ',540,400);c.restore();}}
/* ================= ещё люди: сбоку и со спины (быстро) ================= */
function soldierSide(c,x,y,s,ph,o){o=o||{};const p=txp(x,y),z=zoom()*s;c.save();reset(c);c.translate(p[0],p[1]);c.scale(z,z);if(o.flip)c.scale(-1,1);
  const a=Math.sin(ph*TAU)*.42;c.lineCap='round';c.strokeStyle=o.leg||'#e8e4da';c.lineWidth=8;
  for(const s2 of [1,-1]){c.beginPath();c.moveTo(0,-40);c.lineTo(Math.sin(a*s2)*30,-4);c.stroke();}
  c.fillStyle='#141218';for(const s2 of [1,-1]){c.fillRect(Math.sin(a*s2)*30-4,-8,14,7);}
  c.fillStyle=o.coat||'#24408a';c.beginPath();c.moveTo(-12,-92);c.lineTo(12,-92);c.lineTo(15,-38);c.lineTo(-20,-30);c.lineTo(-14,-60);c.closePath();c.fill();
  c.fillStyle=o.pack||'#6a4a30';c.fillRect(-24,-88,12,30);c.fillStyle=o.skin||'#e8b48e';c.beginPath();c.ellipse(3,-102,7,8.5,0,0,TAU);c.fill();
  c.fillStyle='#141218';c.fillRect(-7,-130,16,22);c.fillRect(-2,-110,16,3);c.fillStyle='#d23a30';c.beginPath();c.arc(1,-133,3.5,0,TAU);c.fill();
  c.strokeStyle='#3a2a20';c.lineWidth=2.6;c.beginPath();c.moveTo(-6,-56);c.lineTo(10,-150);c.stroke();c.strokeStyle='#d6dbe2';c.lineWidth=1.6;c.beginPath();c.moveTo(10,-150);c.lineTo(14,-176);c.stroke();
  if(o.rim){c.globalAlpha=.6;c.fillStyle=o.rim;c.fillRect(10,-92,3,52);c.fillRect(8,-130,3,22);}c.restore();}
function soldierBack(c,x,y,s,ph,o){o=o||{};const p=txp(x,y),z=zoom()*s;c.save();reset(c);c.translate(p[0],p[1]);c.scale(z,z);const b=Math.abs(Math.sin(ph*TAU))*3;c.translate(0,-b);
  c.fillStyle=o.leg||'#d8d4ca';c.fillRect(-9,-36,7,36);c.fillRect(2,-36,7,36);c.fillStyle=o.coat||'#2f5a3a';c.beginPath();c.moveTo(-14,-82);c.lineTo(14,-82);c.lineTo(15,-34);c.lineTo(-15,-34);c.closePath();c.fill();
  c.fillStyle=o.pack||'#5a4030';c.fillRect(-10,-78,20,24);c.fillStyle='#1a1418';c.beginPath();c.ellipse(0,-92,7,8,0,0,TAU);c.fill();c.fillRect(-8,-116,16,20);
  c.strokeStyle='#3a2a20';c.lineWidth=2.4;c.beginPath();c.moveTo(10,-40);c.lineTo(16,-150);c.stroke();c.strokeStyle='#d6dbe2';c.lineWidth=1.6;c.beginPath();c.moveTo(16,-150);c.lineTo(17,-174);c.stroke();
  if(o.rim){c.globalAlpha=.55;c.fillStyle=o.rim;c.fillRect(-15,-82,3,48);}c.restore();}
function cannon(x,y,s,fire){push();tr(x,y);sc(s);F(El(-30,-10,38,38,24),'#3a2a20');F(El(-30,-10,22,22,16),'#5a4030');F(S([[-40,-40],[130,-70],[136,-52],[-30,-14]]),'#2a2a30');F(R(-70,-20,60,16),'#4a3426');
  if(fire>0){F(El(150,-66,60*fire,40*fire,20),rgba('#fff0b0',fire));const p=txp(150,-66);glow(T.g,p[0],p[1],260*zoom()*fire,'#ffb050',.8*fire);}pop();}
function cloud(x,y,r,col,a){for(let i=0;i<7;i++){const ang=i/7*TAU,rr=r*(.5+.4*hsh(i*3+x));F(El(x+Math.cos(ang)*r*.6,y+Math.sin(ang)*r*.25,rr,rr*.8,24),rgba(col,a));}}

// лошадь, упавшая в снег: лежит на брюхе, ноги подогнуты, шея и голова опущены на снег
function horseDown(o){const col=o.col,cd=o.cd,t=o.t||0,br=Math.sin(t*1.2)*3;
  F(tube([[-150,-30],[-200,-8],[-130,4]],[40,30,24],[1,1]),cd);F(tube([[90,-30],[40,-6],[110,6]],[40,30,24],[1,1]),cd); // подогнутые ноги
  const B=S([[-230,-60],[-160,-130-br],[20,-140-br],[150,-118],[200,-60],[180,-10],[-200,-8]]);F(B,()=>lgL(0,-140,0,0,[[0,col],[1,cd]]),{shade:()=>F(S([[-160,-134],[20,-144],[150,-122],[140,-110],[20,-128],[-150,-118]]),'rgba(220,230,250,.35)')});
  F(S([[160,-110],[240,-80],[300,-30],[330,-6],[300,0],[260,-20],[190,-40]]),()=>lgL(0,-110,0,0,[[0,col],[1,cd]])); // шея к снегу
  F(S([[290,-30],[380,-24],[402,-6],[372,4],[300,2]]),col);F(El(330,-18,5,4,8),'#0a0808');F(S([[296,-34],[300,-60],[312,-34]]),cd); // голова, глаз, ухо
  F(S([[160,-116],[200,-104],[260,-76],[300,-46],[250,-60],[190,-90]]),o.mane); // грива
  F(S([[-226,-70],[-280,-50],[-300,0],[-250,-6],[-232,-40]]),o.mane); // хвост
  F(S([[-260,-4],[-100,-20],[100,-16],[320,-4],[420,6],[-300,10]]),'#e6ecf4');} // снег наметает
/* ================= кадры 2 ================= */
// 4. Мост через Неман: колонны идут вправо
function s_bridge(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.75,1.9,u),lerp(380,520,u),1080);
  sky([[0,'#2a2a4e'],[.5,'#8a4a6a'],[.85,'#ff9a5a'],[1,'#ffd48a']],0,1000);sunAt(c,260,940,40,SUNC,'#ff9e50');
  ridge(1000,30,4.4,'#6a4a66','#4a3050');F(R(-400,1000,2000,520),()=>lgL(0,1000,0,1520,[[0,'#d08a6a'],[1,'#3a3050']]));
  for(let i=0;i<20;i++){const y=1010+i*24,w=200-i*8;F(R(260-w/2+Math.sin(t*1.5+i)*10,y,w,3),'rgba(255,240,210,.6)');}
  // понтоны и настил
  for(let x=-300;x<1600;x+=150){F(El(x,1250,64,18,16),'#3a2a24');F(El(x,1262,62,10,14),'rgba(0,0,0,.3)');}
  F(R(-400,1210,2000,26),'#5a3e2a',{shade:()=>F(R(-400,1210,2000,6),'rgba(255,200,140,.35)')});
  for(let i=0;i<30;i++){const x=-300+i*62-((t*60)%62);soldierSide(c,x,1212,.95,t*1.6+i*.13,{rim:'#ffc98a'});}
  eagleFlag(c,t,520+((t*60)%62)*0-0,1212,.42,1);
  F(R(-400,1236,2000,300),()=>lgL(0,1236,0,1536,[[0,'rgba(20,10,30,.15)'],[1,'rgba(20,10,30,.6)']]));
  pop();bokeh(c,t,16,'#ffc890',51,.7,1);}
// 5. Карта: путь от Немана к Москве
function s_map(c,t,d){const u=E.ioS(t/d),k=E.ioS(inv(.1,d-.4,t));push();CAM(c,lerp(1.0,1.12,u),lerp(520,640,u),960);
  F(R(-400,-400,2000,2800),'#1a120e');
  F(R(40,420,1000,1100),()=>lgL(0,420,0,1520,[[0,'#e8d2a6'],[1,'#c9a878']]),{shade:()=>{F(R(40,420,1000,1100),()=>rgL(540,960,700,[[0,'rgba(0,0,0,0)'],[1,'rgba(90,60,30,.35)']]));
    F(S([[40,420],[420,420],[380,520],[300,600],[200,640],[120,700],[40,720]]),'#7fa8c0');// Балтика
    st(S([[260,560],[240,700],[250,840],[220,980],[240,1120],[200,1300]],false),5,{line:'#5a8aa8'});// Неман
    st(S([[600,1500],[620,1300],[580,1150],[640,1040]],false),4,{line:'#5a8aa8'});// Днепр
    for(let i=0;i<40;i++){const x=80+hsh(i)*920,y=460+hsh(i*3)*1000;F(El(x,y,10,6,8),'rgba(90,110,70,.25)');}
    st(S([[330,440],[340,700],[300,960],[320,1250],[300,1500]],false),3,{line:'rgba(120,40,30,.6)'});
  }});
  const route=[[260,1050],[380,940],[520,900],[640,1060],[800,1010],[930,980]];
  // пунктир пути
  const q=route.map(p=>txp(p[0],p[1]));let L=0;const dd=[0];for(let i=1;i<q.length;i++){L+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);dd.push(L);}
  c.save();reset(c);c.strokeStyle='#c8342e';c.lineWidth=9*zoom();c.setLineDash([22*zoom(),14*zoom()]);c.lineCap='round';c.beginPath();c.moveTo(q[0][0],q[0][1]);const end=L*k;let hx=q[0][0],hy=q[0][1],ha=0;
  for(let i=1;i<q.length;i++){if(dd[i]<=end){c.lineTo(q[i][0],q[i][1]);hx=q[i][0];hy=q[i][1];ha=Math.atan2(q[i][1]-q[i-1][1],q[i][0]-q[i-1][0]);}else{const w=(end-dd[i-1])/(dd[i]-dd[i-1]);hx=lerp(q[i-1][0],q[i][0],w);hy=lerp(q[i-1][1],q[i][1],w);ha=Math.atan2(q[i][1]-q[i-1][1],q[i][0]-q[i-1][0]);c.lineTo(hx,hy);break;}}
  c.stroke();c.setLineDash([]);c.fillStyle='#c8342e';c.translate(hx,hy);c.rotate(ha);c.beginPath();c.moveTo(26*zoom(),0);c.lineTo(-10*zoom(),-16*zoom());c.lineTo(-10*zoom(),16*zoom());c.closePath();c.fill();c.restore();
  const names=[['КОВНО',260,1050],['ВИТЕБСК',520,900],['СМОЛЕНСК',640,1060],['БОРОДИНО',800,1010],['МОСКВА',930,980]];
  for(let i=0;i<names.length;i++){const [n,x,y]=names[i],idx=[0,2,3,4,5][i],on=end>=dd[idx]-1;const p=txp(x,y);c.save();reset(c);c.fillStyle=on?'#2a1a12':'rgba(42,26,18,.35)';c.beginPath();c.arc(p[0],p[1],9*zoom(),0,TAU);c.fill();
    c.font=sfont(700,26*zoom(),'JBM');c.letterSpacing='2px';c.textAlign='left';c.fillText(n,p[0]+16*zoom(),p[1]-14*zoom());c.restore();}
  const p2=txp(200,760);c.save();reset(c);c.fillStyle='rgba(42,26,18,.6)';c.font=sfont(700,22*zoom(),'JBM');c.letterSpacing='3px';c.fillText('НЕМАН',p2[0],p2[1]);c.font=sfont(800,48*zoom(),'Osw');c.letterSpacing='10px';c.fillStyle='rgba(120,40,30,.55)';const p3=txp(700,700);c.fillText('РОССИЯ',p3[0],p3[1]);c.restore();
  pop();bokeh(c,t,10,'#ffc890',61,.5,1);}
// 6. Лицо Наполеона: ищет бой
function s_napface(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.25,1.4,u),540,lerp(1010,980,u));
  sky([[0,'#1c1424'],[1,'#5a2e2a']],0,1920);glow(c,200,900,800,'#ff9a50',.35);
  push();tr(540,1060);sc(1.5);napFace({rim:'#ffb070',blink:0,look:-.3+Math.sin(t*1.2)*.3,brow:-.6});pop();
  pop();bokeh(c,t,14,'#ffc890',71,.7,1.2);}
// 7. Русские уходят: колонны спиной к нам, пыль
function s_retreat(c,t,d){const u=E.ioS(t/d);push();CAM(c,1.03,540,lerp(980,940,u));
  sky([[0,'#3a3a5a'],[.55,'#c08060'],[1,'#ffd8a0']],0,900);sunAt(c,540,880,56,'#fff8e8','#ffc070',.8);
  ridge(900,30,5.5,'#b08070','#8a6050');haze(800,1000,'#ffd8b0',.6);
  F(R(-400,900,2000,1100),()=>lgL(0,900,0,1920,[[0,'#c09070'],[1,'#5a4030']]));
  F(S([[440,900],[640,900],[1000,1920],[80,1920]]),'rgba(220,180,140,.35)');
  for(let r=0;r<14;r++){const v=r/13,y=lerp(905,1500,v*v)+((t*40*(1+v))%30)*v*0,s=lerp(.08,.9,v*v);for(let i=0;i<5;i++){const x=540+(i-2)*lerp(10,120,v*v)-t*0;soldierBack(c,x,y-(t*30*v*v)%1,s,t*1.5+i*.2+r*.3,{rim:'#ffd0a0'});}}
  for(let i=0;i<6;i++)cloud(200+i*140,1500+hsh(i)*200,120+hsh(i*3)*80,'#d8b890',.18);
  pop();bokeh(c,t,14,'#ffe0b0',81,.6,1);}
// 8. Пустые деревни, пыль, жара
function s_village(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.08,u),lerp(520,580,u),960);
  sky([[0,'#8a6a5a'],[.6,'#e8b080'],[1,'#fff0c8']],0,1000);sunAt(c,800,620,70,'#fffaf0','#ffd8a0',.9);
  haze(900,1100,'#fff0d0',.5);F(R(-400,1000,2000,1000),()=>lgL(0,1000,0,1920,[[0,'#c8a070'],[1,'#7a5a3a']]));
  for(const [x,y,s] of [[120,1060,.7],[360,1040,.6],[640,1070,.75],[900,1050,.65]]){izba(x,y,s,{roof:'#3a2a20',win:'#120a08'});smoke(c,t,x,y-120*s,.5,.5,x);}
  // колодец-журавль
  F(R(470,1100,10,260),'#4a3424');st([[475,1110],[330,1300]],6,{line:'#4a3424'});F(R(440,1340,70,40),'#5a4030');
  F(S([[480,1920],[600,1100],[660,1100],[900,1920]]),'rgba(230,200,150,.35)');
  for(let i=0;i<4;i++)cloud(300+i*200+t*40,1300+i*40,140,'#e8d0a0',.2);
  pop();bokeh(c,t,10,'#fff0d0',91,.5,1);}
// 9. Бородино: дым, пушки, рассвет
function s_boro(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.05,1.0,u),540,960);
  sky([[0,'#2a1a2a'],[.5,'#8a3a3a'],[.85,'#ff7a3a'],[1,'#ffc070']],0,1000);sunAt(c,700,960,50,'#fff0d0','#ff8a3a',.8);
  ridge(1000,60,6.1,'#5a2a30','#3a1a22');for(let i=0;i<10;i++)cloud(-100+i*140+Math.sin(t*.3+i)*20,900+hsh(i)*120,130+hsh(i*5)*90,'#d8c8c0',.28);
  F(R(-400,1000,2000,1000),()=>lgL(0,1000,0,1920,[[0,'#4a2a2a'],[1,'#1a0e12']]));
  crowd(c,t,{hz:1010,yb:1180,x0:-200,x1:1300,n:8,seed:17,s0:.07,s1:.22,dx0:12,dx1:40,rim:'#ff9a5a',coat:'#2a3c78'});
  for(const [x,y,s,ph] of [[160,1400,1.2,0],[520,1460,1.4,.4],[880,1380,1.1,.8]]){const f=Math.max(0,1-((t+ph)%1.3)/.25);cannon(x,y,s,f);cloud(x+150*s,y-80*s,90*s,'#e8dcd0',.35+f*.3);}
  pop();bokeh(c,t,20,'#ffb070',101,.8,1);}
// 10. Один день — десятки тысяч
function s_boro2(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.06,u),540,960);
  sky([[0,'#1a1018'],[.6,'#5a2a2a'],[1,'#a84a30']],0,1300);for(let i=0;i<12;i++)cloud(-200+i*130+t*20,1000+hsh(i)*300,150,'#9a8a88',.25);
  F(R(-400,1300,2000,700),()=>lgL(0,1300,0,1920,[[0,'#3a2022'],[1,'#120a0c']]));
  for(const [x,a] of [[200,.3],[480,-.2],[760,.15],[960,-.35]]){push();tr(x,1340);rot(a);F(R(-4,-300,8,300),'#2a1c14');F(R(4,-300,90,60),'#7a2a24');pop();}
  F(El(620,1420,90,90,24),'rgba(30,20,16,.0)');for(let i=0;i<8;i++){const x=hsh(i*5)*1100;birds(c,t,1,700+i*30,'rgba(20,10,10,.85)',i);}
  pop();bigNum(c,'1 ДЕНЬ','7 СЕНТЯБРЯ 1812',540,520,inv(.15,.6,t),{s:180});bokeh(c,t,12,'#ff9a60',111,.6,1);}
// 11. Дорога на Москву
function s_road(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.15,u),540,lerp(980,930,u));
  sky([[0,'#2a2244'],[.6,'#a85a5a'],[1,'#ffc080']],0,900);sunAt(c,540,850,44,SUNC,'#ff9e50');rays(c,540,850,12,'#ffd8a0',.07,t);
  for(let i=0;i<7;i++){const x=440+i*36;F(R(x,860-hsh(i)*30,24,40),'#7a4a5a');F(El(x+12,852-hsh(i)*30,10,14,10),'#e0b04a');}
  ridge(900,24,7.7,'#8a5060','#5a3448');F(R(-400,900,2000,1100),()=>lgL(0,900,0,1920,[[0,'#7a5040'],[1,'#2a1a1a']]));
  F(S([[520,900],[560,900],[1000,1920],[80,1920]]),()=>lgL(0,900,0,1920,[[0,'#e0a070'],[1,'#8a5a3a']]));
  for(let i=0;i<10;i++){const v=fr(i/10+t*.12),y=lerp(910,1920,v*v);F(R(540-2-v*3,y,4+v*6,8+v*20),'rgba(255,230,190,.35)');}
  pop();bokeh(c,t,14,'#ffc890',121,.6,1);}
// 13. Никто не выходит с ключами: Наполеон и свита ждут
function s_keys(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.05,u),lerp(560,520,u),980);
  sky([[0,'#26223e'],[.5,'#7a405a'],[1,'#ffc080']],-200,1000);sunAt(c,260,960,44,SUNC,'#ff9a48',.8);
  push();sc(1);kremlin(c,t,{y:1200});pop();F(R(-400,1200,2000,800),()=>lgL(0,1200,0,1960,[[0,'#4a2a2a'],[1,'#140a10']]));
  F(S([[420,1200],[520,1200],[760,1960],[120,1960]]),'rgba(200,150,110,.25)');
  for(const [x,s] of [[700,.55],[860,.6],[960,.56]]){push();tr(x,1620);sc(s);F(S([[-60,-600],[60,-600],[90,-200],[-90,-200]]),'#2a2430');F(El(0,-650,36,42,16),'#2a2430');F(S([[-90,-680],[0,-740],[90,-680],[0,-660]]),'#141218');F(R(-40,-200,30,200),'#141218');F(R(10,-200,30,200),'#141218');pop();}
  push();tr(560,1640);sc(.72);napBack({rim:'#ffc27a',L:-1});pop();
  pop();bokeh(c,t,12,'#ffc890',131,.6,1);}
// 14. Город пуст: улица, хлопают ставни, ветер
function s_empty(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.08,u),540,960);
  sky([[0,'#3a3248'],[1,'#c89a7a']],0,900);
  for(const s of [-1,1])for(let i=0;i<5;i++){const x=540+s*(180+i*140),y=1500-i*90,sc2=1-i*.15;push();tr(x,y);sc(sc2*s,sc2);
    F(R(-10,-560,260,560),()=>lgL(0,-560,0,0,[[0,'#c8b8a0'],[1,'#8a7a68']]));for(let w=0;w<3;w++){F(R(30+w*70,-480,44,64),'#2a2028');const op=Math.max(0,Math.sin(t*3+i+w))*.9;F(R(30+w*70-op*22,-480,22,64),'#6a4a3a');}
    F(S([[-30,-560],[120,-660],[270,-560]]),'#5a4a4a');pop();}
  F(R(-400,1500,2000,500),()=>lgL(0,1500,0,1960,[[0,'#8a7060'],[1,'#3a2a26']]));
  for(let i=0;i<14;i++){const x=fr(hsh(i)+t*.4)*1300-100,y=1520+hsh(i*3)*300+Math.sin(t*4+i)*10;F(El(x,y,8,4,8),'#a87a4a');}
  F(El(560,1640,26,14,12),'#5a4a40');
  pop();bokeh(c,t,8,'#ffe0c0',141,.4,1);}
// 16. Ждёшь ответа: свеча, письмо, перо
function s_letter(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.1,u),540,lerp(1000,1050,u));
  F(R(-400,-400,2000,2800),'#120c0a');const fl=1+.05*Math.sin(t*20)+.03*Math.sin(t*33);glow(c,420,820,700*fl,'#ffb050',.55);
  F(R(-400,1200,2000,900),()=>lgL(0,1200,0,1960,[[0,'#5a3420'],[1,'#2a160c']]));
  push();tr(580,1380);rot(-.08);F(R(-220,-150,440,300),'#efe2c8',{shade:()=>{for(let i=0;i<8;i++)F(R(-180,-110+i*28,300+hsh(i)*60,5),'rgba(60,40,30,.35)');F(R(-220,60,440,90),'rgba(0,0,0,.08)');}});F(El(140,100,30,30,20),'#a8282a');F(El(140,100,16,16,14),'#c8383a');pop();
  F(R(380,820,60,340),()=>lgL(380,0,440,0,[[0,'#fff0d8'],[1,'#d8c4a0']]));F(El(410,1160,90,20,20),'#8a6a3a');
  F(S([[410,760],[398,800],[410,820],[422,800]].map(q=>[q[0]+Math.sin(t*9)*3,q[1]])),'#fff4c0');F(El(410,800,7,16,12),'#ffb040');
  push();tr(780,1200);rot(-.6);F(S([[0,0],[16,-260],[40,-300],[30,-200],[10,0]]),'#e8e0d0');pop();F(El(800,1210,40,20,16),'#1a1214');
  pop();bokeh(c,t,10,'#ffc070',151,.6,1);}
// 17. 36 дней
function s_36(c,t,d){const u=E.ioS(t/d);push();CAM(c,1.0,540,960);F(R(-400,-400,2000,2800),'#140e0c');glow(c,540,960,800,'#ff9a50',.25);
  for(let i=0;i<9;i++){const v=fr(t*.9+i/9),x=200+hsh(i)*700,y=lerp(500,1700,v),a=hsh(i*3)*TAU+v*6;push();tr(x,y);rot(a);F(R(-60,-70,120,140),rgba('#efe2c8',1-v),{shade:()=>{F(R(-60,-70,120,34),rgba('#a8282a',1-v));}});pop();}
  pop();bigNum(c,'36','ДНЕЙ В МОСКВЕ',540,900,inv(.05,.5,t),{s:320});bokeh(c,t,10,'#ffc070',161,.6,1);}
// 18. Ответа нет: свеча гаснет
function s_noreply(c,t,d){const k=E.inQ(inv(.3,.9,t));push();CAM(c,1.12,500,980);F(R(-400,-400,2000,2800),'#0c0808');glow(c,410,820,700,'#ffb050',.55*(1-k));
  F(R(-400,1200,2000,900),()=>lgL(0,1200,0,1960,[[0,'#3a2216'],[1,'#1a0e08']]));F(R(380,1000,60,160),()=>lgL(380,0,440,0,[[0,'#e8dcc4'],[1,'#b8a480']]));
  if(k<1)F(El(410,960,7*(1-k),16*(1-k),12),'#ffb040');for(let i=0;i<5;i++){const v=fr(t*.6+i/5);F(El(410+Math.sin(v*6+i)*20,980-v*300,6+v*20,6+v*20,12),rgba('#8a8a90',.4*k*(1-v)));}
  push();tr(600,1380);rot(-.08);F(R(-220,-150,440,300),'#d8c8a8',{shade:()=>{for(let i=0;i<8;i++)F(R(-180,-110+i*28,300+hsh(i)*60,5),'rgba(60,40,30,.3)');}});pop();
  pop();}
// 19. Уходишь в зиму: колонны из сгоревшей Москвы
function s_leave(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,1.06,u),lerp(520,580,u),960);
  sky([[0,'#2a2a3a'],[.6,'#6a6a78'],[1,'#a8a8b0']],0,1000);
  for(let i=0;i<22;i++){const x=-220+i*76,h=50+hsh(i)*120,k=Math.floor(hsh(i*5)*4);
    if(k===0)F([[x,1000],[x,1000-h],[x+16,1000-h+10],[x+30,1000-h*.7],[x+48,1000-h*.85],[x+60,1000-h*.4],[x+66,1000]],'#1e1a20'); // обломок стены
    else if(k===1){F(R(x+20,1000-h*1.3,16,h*1.3),'#1e1a20');F(R(x,1000-h*.4,70,h*.4),'#1e1a20');} // печная труба
    else if(k===2){F(R(x,1000-h*.6,64,h*.6),'#1e1a20');F(A(x+32,1000-h*.6,28,40,PI,TAU,10).concat([[x+60,1000-h*.6]]),'rgba(30,26,32,.85)');F(R(x+30,1000-h*.6-60,4,22),'#1e1a20');} // остов купола
    else F([[x,1000],[x+10,1000-h*.5],[x+40,1000-h*.55],[x+52,1000-h*.3],[x+70,1000]],'#1e1a20');
    if(hsh(i*3)>.6)smoke(c,t,x+30,1000-h*.6,.35,.35,i);}
  F(R(-400,1000,2000,1000),()=>lgL(0,1000,0,1920,[[0,'#c8ccd4'],[1,'#7a7e8a']]));
  for(let i=0;i<26;i++){const x=-300+i*56+t*50;soldierSide(c,x,1120+((i*37)%5)*10,.6,t*1.1+i*.2,{coat:'#2a3456',leg:'#9a9aa6'});}
  for(let i=0;i<120;i++){const x=fr(hsh(i)+t*.05)*1200-60,y=fr(hsh(i*7)+t*(.08+.06*hsh(i)))*1920;F(El(x,y,2+hsh(i*3)*3,2+hsh(i*3)*3,6),'rgba(255,255,255,.8)');}
  pop();}
// 20. Лошади падают
function s_horse(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.05,1.12,u),560,1000);
  sky([[0,'#1a2236'],[.6,'#4a5a78'],[1,'#a8b4c8']],0,1100);ridge(1100,30,8.8,'#5a6a88','#3a4866');
  F(R(-400,1100,2000,900),()=>lgL(0,1100,0,1920,[[0,'#c8d2e2'],[1,'#7e8aa0']]));
  push();tr(560,1430);sc(1.25);horseDown({col:'#4a3a32',cd:'#241a16',mane:'#140e0c',t});pop();
  F(S([[200,1450],[400,1400],[700,1410],[900,1460],[860,1480],[240,1480]]),'#dde4ee');
  for(const [x,y] of [[300,1330],[820,1350]]){push();tr(x,y);sc(.8);F(S([[-30,0],[0,-24],[40,-20],[56,-6],[30,4]]),'#0e0c10');F(S([[40,-20],[62,-24],[50,-12]]),'#2a2418');pop();}
  for(let i=0;i<160;i++){const x=fr(hsh(i)+t*.25)*1300-110,y=fr(hsh(i*7)+t*(.35+.3*hsh(i*3)))*1920;F(El(x,y,2+hsh(i*3)*3.5,2+hsh(i*3)*3.5,6),'rgba(255,255,255,.85)');}
  pop();}
// 22. Обратно — меньше 40 000
function s_neman2(c,t,d){const u=E.ioS(t/d);push();CAM(c,1.02,lerp(560,500,u),960);
  sky([[0,'#141a2a'],[.6,'#4a5468'],[1,'#9aa4b4']],0,1000);ridge(1000,26,9.9,'#4a5468','#2e3648');
  F(R(-400,1000,2000,520),()=>lgL(0,1000,0,1520,[[0,'#d8e0ea'],[1,'#8a96aa']]));for(let i=0;i<12;i++)st([[hsh(i)*1100,1040+i*30],[hsh(i)*1100+120,1046+i*30]],3,{line:'rgba(80,100,130,.4)'});
  for(let x=-300;x<1600;x+=150)F(El(x,1250,64,18,16),'#2a2228');F(R(-400,1210,2000,26),'#3a2e28');
  for(let i=0;i<6;i++){const x=200+i*110+t*30;soldierSide(c,x,1212,.95,t*.9+i*.3,{coat:'#2a3456',leg:'#8a8a96',pack:'#3a2a22'});}
  pop();bigNum(c,'600 000','УШЛИ В РОССИЮ',540,380,inv(0,.3,t),{s:110,c0:'#d8d8d8',c1:'#9a9a9a',c2:'#6a6a6a',glow:'rgba(0,0,0,0)',cc:'#cfd6e0'});
  const kk=inv(.5,.8,t);if(kk>0){c.save();reset(c);c.strokeStyle='#e8392b';c.lineWidth=10;c.beginPath();c.moveTo(250,385);c.lineTo(250+580*kk,370);c.stroke();c.restore();}
  bigNum(c,'< 40 000','ВЕРНУЛИСЬ СТРОЕМ',540,640,inv(.9,1.3,t),{s:170,c0:'#ffd0a0',c1:'#ff6a3a',c2:'#c8281e',glow:'rgba(255,60,30,.7)'});}
// 23. Сани в ночи
function s_sleigh(c,t,d){push();CAM(c,1.0,540,960);
  sky([[0,'#060a18'],[.6,'#1a2648'],[1,'#3a4a70']],0,1100);sunAt(c,820,420,40,'#f4f6ff','#8aa0d8',.8);
  for(let i=0;i<40;i++)F(El(hsh(i)*1080,hsh(i*3)*800,1.5,1.5,6),'rgba(255,255,255,.7)');
  ridge(1080,30,11,'#2a3658','#1a2440');F(R(-400,1080,2000,900),()=>lgL(0,1080,0,1920,[[0,'#9aa8c8'],[1,'#3a4668']]));
  const x0=520+Math.sin(t*1.5)*10;
  for(const k of [0,1]){push();tr(x0+260+k*60,1330);sc(.8);horse({gallop:1,ph:t*2.2+k*.3,col:'#141824',cd:'#0a0c14',mane:'#0a0c14'});pop();}
  push();tr(x0,1330);F(S([[-180,-60],[120,-60],[160,-20],[140,10],[-200,10],[-220,-30]]),'#1a1418');F(S([[-200,20],[160,20],[200,0],[210,10],[170,34],[-210,34]]),'#3a3030');
  F(S([[-120,-60],[-90,-180],[-40,-200],[0,-170],[20,-60]]),'#22202a');F(El(-60,-210,26,28,16),'#22202a');F(S([[-130,-230],[-60,-262],[10,-230],[-60,-222]]),'#0e0c12');pop();
  const lp=txp(x0+160,1260);glow(c,lp[0],lp[1],260,'#ffc060',.8);F(El(x0+160,1260,10,14,10),'#ffe090');
  for(let i=0;i<30;i++){const v=fr(t*1.5+i/30);F(El(x0-220-v*500,1360-v*40+hsh(i)*40,6+v*16,4+v*10,10),rgba('#e8eef8',.6*(1-v)));}
  c.save();reset(c);c.strokeStyle='rgba(200,215,240,.35)';c.lineWidth=2;for(let i=0;i<20;i++){const y=900+hsh(i)*700,x=fr(hsh(i*3)-t*1.2)*1400-200;c.beginPath();c.moveTo(x,y);c.lineTo(x+180,y);c.stroke();}c.restore();
  pop();}
// 25. Финал: один на снежном холме
function s_end(c,t,d){const u=E.ioS(t/d);push();CAM(c,lerp(1.0,.86,u),540,lerp(1000,1040,u));
  sky([[0,'#141a2e'],[.55,'#4a4a6a'],[.85,'#d88a6a'],[1,'#ffc8a0']],-200,1000);sunAt(c,540,980,50,'#fff0e0','#ff9a6a',.8);rays(c,540,980,10,'#ffd8b0',.05,t);
  ridge(1000,30,12,'#6a6a88','#3a3a58');F(R(-600,1000,2400,1100),()=>lgL(0,1000,0,1960,[[0,'#c8ccdc'],[1,'#6e7488']]));
  F(S([[-600,1960],[-600,1520],[200,1470],[540,1460],[900,1480],[1700,1540],[1700,1960]]),()=>lgL(0,1460,0,1960,[[0,'#dfe4ee'],[1,'#8a92a8']]));
  push();tr(540,1478);sc(.55);napBack({rim:'#ffb890',L:1});pop();F(S([[540,1478],[420,1700],[470,1700]]),'rgba(60,70,100,.3)');
  for(let i=0;i<80;i++){const x=fr(hsh(i)+t*.03)*1400-160,y=fr(hsh(i*7)+t*(.05+.05*hsh(i)))*2000;F(El(x,y,2+hsh(i*3)*2,2+hsh(i*3)*2,6),'rgba(255,255,255,.7)');}
  pop();const f=inv(d-.7,d,t);if(f>0){c.save();reset(c);c.globalAlpha=f;c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}}
/* ================= монтаж: текст → кадры, HUD, субтитры ================= */
const SH=[
 ['s_hill','Представь: июнь тысяча восемьсот двенадцатого.',['Представь:'],'ИЮНЬ · НЕМАН','01 / 05 · НЕМАН'],
 ['s_army','За тобой — почти шестьсот тысяч человек.',['шестьсот','тысяч'],'ИЮНЬ · НЕМАН','01 / 05 · НЕМАН'],
 ['s_faces','Самая большая армия, которую видела Европа.',['большая'],'ИЮНЬ · НЕМАН','01 / 05 · НЕМАН'],
 ['s_bridge','Ты переходишь Неман —',['Неман'],'ИЮНЬ · НЕМАН','01 / 05 · НЕМАН'],
 ['s_map','и входишь в Россию.',['Россию.'],'ИЮНЬ · КОВНО','01 / 05 · НЕМАН'],
 ['s_napface','Ты ищешь бой.',['бой.'],'АВГУСТ · СМОЛЕНСКАЯ ДОРОГА','02 / 05 · БОРОДИНО'],
 ['s_retreat','А русские уходят.',['уходят.'],'АВГУСТ · СМОЛЕНСКАЯ ДОРОГА','02 / 05 · БОРОДИНО'],
 ['s_village','Неделя за неделей — пустые деревни, пыль, жара.',['пустые','жара.'],'АВГУСТ · СМОЛЕНСКАЯ ДОРОГА','02 / 05 · БОРОДИНО'],
 ['s_boro','И вот — Бородино.',['Бородино.'],'СЕНТЯБРЬ · БОРОДИНО','02 / 05 · БОРОДИНО'],
 ['s_boro2','За один день — десятки тысяч убитых и раненых.',['один','день','убитых'],'СЕНТЯБРЬ · БОРОДИНО','02 / 05 · БОРОДИНО'],
 ['s_road','Дорога на Москву открыта.',['Москву'],'СЕНТЯБРЬ · МОЖАЙСК','02 / 05 · БОРОДИНО'],
 ['s_kremlin','Ты въезжаешь в Москву победителем.',['победителем.'],'СЕНТЯБРЬ · МОСКВА','03 / 05 · МОСКВА'],
 ['s_keys','Но никто не выходит с ключами.',['ключами.'],'СЕНТЯБРЬ · ПОКЛОННАЯ ГОРА','03 / 05 · МОСКВА'],
 ['s_empty','Город пуст.',['пуст.'],'СЕНТЯБРЬ · МОСКВА','03 / 05 · МОСКВА'],
 ['s_fire','А ночью он вспыхивает.',['вспыхивает.'],'СЕНТЯБРЬ · МОСКВА','03 / 05 · МОСКВА'],
 ['s_letter','Ты ждёшь ответа от царя.',['царя.'],'СЕНТЯБРЬ · КРЕМЛЬ','03 / 05 · МОСКВА'],
 ['s_36','Тридцать шесть дней.',['Тридцать','шесть'],'ОКТЯБРЬ · КРЕМЛЬ','03 / 05 · МОСКВА'],
 ['s_noreply','Ответа нет.',['нет.'],'ОКТЯБРЬ · КРЕМЛЬ','03 / 05 · МОСКВА'],
 ['s_leave','И ты уходишь — прямо в зиму.',['зиму.'],'ОКТЯБРЬ · МОСКВА','04 / 05 · ЗИМА'],
 ['s_horse','Лошади падают.',['падают.'],'НОЯБРЬ · СМОЛЕНСКАЯ ДОРОГА','04 / 05 · ЗИМА'],
 ['s_frozen','Люди замерзают на ходу.',['замерзают'],'НОЯБРЬ · СМОЛЕНСКАЯ ДОРОГА','04 / 05 · ЗИМА'],
 ['s_neman2','Обратно Неман строем переходят меньше сорока тысяч.',['меньше','сорока','тысяч.'],'ДЕКАБРЬ · НЕМАН','04 / 05 · ЗИМА'],
 ['s_sleigh','А ты бросаешь армию и в санях мчишься в Париж.',['бросаешь','Париж.'],'ДЕКАБРЬ · СМОРГОНЬ','05 / 05 · ИМЯ'],
 ['s_name','Тебя зовут Наполеон Бонапарт.',['Наполеон','Бонапарт.'],'1812 · НАПОЛЕОН','05 / 05 · ИМЯ'],
 ['s_end','И этот поход — начало твоего конца.',['конца.'],'1812 · РОССИЯ','05 / 05 · ИМЯ'],
];
const SHF={s_hill,s_army,s_faces,s_bridge,s_map,s_napface,s_retreat,s_village,s_boro,s_boro2,s_road,s_kremlin,s_keys,s_empty,s_fire,s_letter,s_36,s_noreply,s_leave,s_horse,s_frozen,s_neman2,s_sleigh,s_name,s_end};
const syl=w=>Math.max(1,(w.toLowerCase().match(/[аеёиоуыэюя]/g)||[]).length);
let T0=0;const TL=[];for(const [k,tx,acc,hud,ch] of SH){const ws=tx.split(' ').filter(w=>w!=='—');let t=T0+.18;const words=[];
  for(const w of ws){const dd=.1+syl(w)*.118+(/[,.:]$/.test(w)?.2:0)+(/—/.test(tx)&&tx.indexOf(w+' —')>=0?.12:0);words.push({t:w.toUpperCase(),a:t,b:t+dd,acc:acc.includes(w)});t+=dd;}
  const d=Math.max(1.6,t-T0+.3);TL.push({k,t0:T0,d,words,hud,ch});T0+=d;}
const TOTAL=T0;
function chunks(words){const out=[];let cur=[];for(const w of words){cur.push(w);if(cur.length>=3||/[,.:]$/.test(w.t)){out.push(cur);cur=[];}}if(cur.length)out.push(cur);return out;}
CLIP.fonts=['700 96px Osw','700 170px Osw','600 24px JBM','600 20px JBM','600 40px JBM'];
CLIP.init=async()=>{};
CLIP.draw=(c,t,i)=>{tframe(t,c);const solo=Q.get('style');let s=TL[0];
  if(solo&&SHF[solo]){s=TL.find(x=>x.k===solo)||{k:solo,t0:0,d:2.5,words:[],hud:'',ch:''};t=s.t0+Math.min(t,s.d-.01);}else for(const x of TL)if(t>=x.t0)s=x;
  const lt=t-s.t0;reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);SHF[s.k](c,lt,s.d);reset(c);dyVig(c,.92,.95);
  // склейка: короткий «удар» светом
  if(lt<.1){c.save();reset(c);c.globalAlpha=(1-lt/.1)*.35;c.fillStyle='#fff';c.fillRect(0,0,W,H);c.restore();}
  dyHud(c,t,s.hud,'1812',s.ch,t/TOTAL,'00:00:'+String(Math.floor(t)).padStart(2,'0'));
  const ch=chunks(s.words).find(cw=>t>=cw[0].a-.06&&t<cw[cw.length-1].b+.3)||null;if(ch)dySub(c,ch,t);
  grain(c,i,.05);};

})();
