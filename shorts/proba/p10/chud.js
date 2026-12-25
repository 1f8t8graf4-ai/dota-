// Чудик по приколу (11.12; Андрей: «сделай какого-то чудика по приколу по примитивам и нормально через скелет JSON, 4 секунды каких-то действий»).
// Скелет — m4/motion.json (anidoodle: суставы в метрах, прогон seq — шаг → поворот → за купюрой → встаёт → садится), как у g3sk.
// Шкура — примитивы в духе роликов-примеров (TikTok-хорроры, «Алиби»): толстый тёмный контур, плоские цвета + одна тень,
//   огромная круглая голова, глаза-блюдца, нос-шарик, три волоска, руки и ноги — «колбаски» между суставами, кисти — кружки.
// Лицо поворачивается сдвигом черт по кругу головы (мультяшный приём; для чудика можно).
//   кадр:   node render.mjs chud - <папка> shots 1,2.4,3
//   ролик:  N=168 NW=4 node render.mjs chud - out.mp4
let CM=null;
CLIP.fonts=['900 60px Rub'];
CLIP.init=async()=>{CM=await (await fetch('m4/motion.json')).json();};
const cu=(v,a,b)=>v<a?a:v>b?b:v,cz=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,crp=(t,a,b)=>cu((t-a)/(b-a),0,1);
const CU=100/1.78,dt3=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function ccam(yaw,ox,oz){const a=yaw*DEG;return {rt:[Math.cos(a),0,-Math.sin(a)],fw:[-Math.sin(a),0,-Math.cos(a)],o:[ox||0,0,oz||0]};}
function cpj(C,p){const q=[p[0]-C.o[0],p[1],p[2]-C.o[2]];return [dt3(q,C.rt)*CU,-p[1]*CU,dt3(q,C.fw)];}
const cmid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2];
const ccol=(F,i)=>[F[i],F[3+i],F[6+i]];
function cface(C,F){const f=ccol(F,2);return Math.atan2(dt3(f,C.rt),-dt3(f,C.fw))/DEG;}

const INK='#1c1a2b',LW=.85;
const CH={skin:'#f2c39a',skinSh:'#d99a72',hood:'#f08a24',hoodSh:'#c8631a',pants:'#3f7d5a',pantsSh:'#2f5f44',shoe:'#e8e2d6',shoeSh:'#b9b1a2',
  nose:'#e65b4f',hair:'#2a2233',pupil:'#1c1a2b'};

// «колбаска» по точкам: тёмный проход шире, потом цвет — без швов на сгибах
function sausage(c,pts,r,col,sh){
  c.lineCap='round';c.lineJoin='round';
  c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);
  c.strokeStyle=INK;c.lineWidth=2*r+2*LW;c.stroke();
  c.strokeStyle=col;c.lineWidth=2*r;c.stroke();
  if(sh){c.save();c.globalAlpha=.55;c.strokeStyle=sh;c.lineWidth=r*.7;c.translate(r*.45,r*.1);c.stroke();c.restore();}
}
function blob(c,x,y,rx,ry,col,rot){c.beginPath();c.ellipse(x,y,rx,ry,rot||0,0,TAU);c.fillStyle=col;c.fill();c.lineWidth=LW;c.strokeStyle=INK;c.stroke();}

function shoe(c,he,to,an){
  const cx=(he[0]+to[0])/2,cy=Math.max(he[1],to[1])-1.4,dx=to[0]-he[0],L=Math.max(Math.abs(dx),3.2);
  blob(c,cx+(dx>=0?1:-1)*.8,cy,L*.75+1.6,2.6,CH.shoe);
  c.save();c.globalAlpha=.6;c.fillStyle=CH.shoeSh;c.beginPath();c.ellipse(cx+(dx>=0?1:-1)*.8,cy+1.4,L*.7+1.2,.9,0,0,TAU);c.fill();c.restore();
}

function hand(c,p,s){blob(c,p[0],p[1],2.7,2.7,CH.skin);c.save();c.globalAlpha=.5;c.fillStyle=CH.skinSh;c.beginPath();c.arc(p[0]+.8,p[1]+.8,1.4,0,TAU);c.fill();c.restore();}

// корпус — худи: трапеция от таза к плечам, не тоньше «глубины тела», когда он боком
function torso(c,hl,hr,sl,sr){
  const hm=[(hl[0]+hr[0])/2,(hl[1]+hr[1])/2],sm=[(sl[0]+sr[0])/2,(sl[1]+sr[1])/2];
  const ax=[sm[0]-hm[0],sm[1]-hm[1]],L=Math.hypot(ax[0],ax[1])||1,u=[ax[0]/L,ax[1]/L],n=[-u[1],u[0]];
  const wT=Math.max(Math.abs(sl[0]-sr[0])/2+4,10.5),wB=Math.max(Math.abs(hl[0]-hr[0])/2+5.4,11.5);
  const P=(a,b)=>[hm[0]+u[0]*a+n[0]*b,hm[1]+u[1]*a+n[1]*b];
  const bot=-3,top=L+2.2;
  c.beginPath();const a=P(bot,-wB),b=P(bot,wB),d=P(top,wT*.9),e=P(top,-wT*.9),k1=P(top+2.6,wT*.55),k2=P(top+2.6,-wT*.55);
  c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);
  const m1=P(L*.55,wB*1.08);c.quadraticCurveTo(m1[0],m1[1],d[0],d[1]);
  c.quadraticCurveTo(k1[0],k1[1],P(top+2.9,0)[0],P(top+2.9,0)[1]);c.quadraticCurveTo(k2[0],k2[1],e[0],e[1]);
  const m2=P(L*.55,-wB*1.08);c.quadraticCurveTo(m2[0],m2[1],a[0],a[1]);c.closePath();
  c.fillStyle=CH.hood;c.fill();
  c.save();c.clip();c.globalAlpha=.6;c.fillStyle=CH.hoodSh;const q=P(0,wB*.35);c.fillRect(q[0],q[1]-L-8,30,L+16);
  // карман-кенгуру и резинка
  c.globalAlpha=1;c.lineWidth=LW*.7;c.strokeStyle=INK;const r1=P(L*.12,-wB*.55),r2=P(L*.12,wB*.55),r3=P(L*.42,wB*.4),r4=P(L*.42,-wB*.4);
  c.beginPath();c.moveTo(r1[0],r1[1]);c.lineTo(r2[0],r2[1]);c.lineTo(r3[0],r3[1]);c.lineTo(r4[0],r4[1]);c.closePath();c.stroke();
  c.restore();
  c.lineWidth=LW;c.strokeStyle=INK;c.stroke();
  return {hm,sm,u,n,L,top:P(top+1.6,0)};
}

// голова: шар, черты сдвигаются по повороту; o: blink, eyes (размер), mouth (0 — линия, 1 — «О», 2 — улыбка), look
function chHead(c,x,y,R,yaw,o){
  const a=cu(yaw,-170,170)*DEG,back=Math.abs(yaw)>112,s=Math.sin(a),co=Math.cos(a);
  // уши
  const ear=(sd)=>{const ex=x+Math.sin(a+sd*1.6)*R*.98,vis=Math.cos(a+sd*1.6);if(vis<-.25)return;blob(c,ex,y+R*.1,R*.2,R*.27,CH.skin);};
  if(back){ear(1);ear(-1);}
  blob(c,x,y,R,R*1.02,CH.skin);
  c.save();c.beginPath();c.ellipse(x,y,R,R*1.02,0,0,TAU);c.clip();
  c.globalAlpha=.5;c.fillStyle=CH.skinSh;c.beginPath();c.ellipse(x+R*.55,y+R*.3,R*.7,R*.95,0,0,TAU);c.fill();c.globalAlpha=1;
  if(back){c.fillStyle=CH.hair;c.beginPath();c.arc(x,y-R*.1,R*.22,0,TAU);c.globalAlpha=.25;c.fill();c.globalAlpha=1;}
  c.restore();
  c.lineWidth=LW;c.strokeStyle=INK;c.beginPath();c.ellipse(x,y,R,R*1.02,0,0,TAU);c.stroke();
  if(!back){ear(1);ear(-1);}
  // три волоска — качаются
  const hb=o.hairWob||0;
  for(let i=-1;i<=1;i++){const bx=x+Math.sin(a+i*.32)*R*.42,by=y-R*.98+Math.abs(i)*R*.06;
    c.beginPath();c.moveTo(bx,by);c.quadraticCurveTo(bx+i*R*.15+hb*2,by-R*.35,bx+i*R*.3+hb*3.2,by-R*.42+Math.abs(i)*2);
    c.strokeStyle=INK;c.lineWidth=LW*1.1;c.stroke();}
  if(back)return;
  const fx=x+s*R*.62,eyeD=R*.34*Math.max(.35,co),ey=y-R*.12,er=R*(.27+(o.eyes||0)*.09);
  const eye=(sd)=>{const ex=fx+sd*eyeD,far=sd*s>0?1:0;if(far&&Math.abs(yaw)>62)return;
    const w=er*(far?Math.max(.55,co):1);
    blob(c,ex,ey,w,er*1.08,'#ffffff');
    if((o.blink||0)>.5){c.fillStyle=CH.skin;c.beginPath();c.ellipse(ex,ey,w+.3,er*1.1,0,0,TAU);c.fill();
      c.beginPath();c.moveTo(ex-w,ey);c.quadraticCurveTo(ex,ey+er*.5,ex+w,ey);c.lineWidth=LW;c.strokeStyle=INK;c.stroke();return;}
    const pr=er*(.36-(o.eyes||0)*.12),lk=(o.look||0)+s*.4;
    c.fillStyle=CH.pupil;c.beginPath();c.arc(ex+lk*w*.45,ey+er*.12+(o.lookY||0)*er*.4,pr,0,TAU);c.fill();
    c.fillStyle='#fff';c.beginPath();c.arc(ex+lk*w*.45-pr*.35,ey+er*.12-pr*.4+(o.lookY||0)*er*.4,pr*.33,0,TAU);c.fill();};
  eye(-1);eye(1);
  // брови: удивление — вверх
  const bu=(o.eyes||0)*R*.12;
  for(const sd of [-1,1]){const ex=fx+sd*eyeD;if(sd*s>0&&Math.abs(yaw)>62)continue;
    c.beginPath();c.moveTo(ex-er*.7,ey-er*1.35-bu);c.quadraticCurveTo(ex,ey-er*1.6-bu-(sd>0?.6:0),ex+er*.7,ey-er*1.3-bu);c.lineWidth=LW*1.2;c.strokeStyle=INK;c.stroke();}
  // нос-шарик (в профиль торчит за щеку)
  const nx=x+s*R*(.78+.25*Math.abs(s)),ny=y+R*.18;blob(c,nx,ny,R*.17,R*.15,CH.nose);
  c.fillStyle='rgba(255,255,255,.7)';c.beginPath();c.arc(nx-R*.05,ny-R*.05,R*.045,0,TAU);c.fill();
  // веснушки
  c.fillStyle='rgba(176,92,60,.55)';for(const [dx,dy] of [[-.34,.3],[-.27,.36],[-.4,.38],[.3,.31],[.38,.37],[.27,.38]]){const px=fx+dx*R*Math.max(.4,co);c.beginPath();c.arc(px,y+dy*R,R*.025,0,TAU);c.fill();}
  // рот
  const mx=fx+s*R*.12,my=y+R*.52,mw=R*.32*Math.max(.5,co);
  c.lineWidth=LW;c.strokeStyle=INK;
  if(o.mouth===1){blob(c,mx,my,R*.1,R*.14,'#5a1f2a');}
  else if(o.mouth===2){c.beginPath();c.moveTo(mx-mw,my-R*.04);c.quadraticCurveTo(mx,my+R*.32,mx+mw,my-R*.04);c.closePath();c.fillStyle='#5a1f2a';c.fill();c.stroke();
    c.save();c.clip();c.fillStyle='#fff';c.fillRect(mx-mw,my-R*.06,mw*2,R*.08);c.restore();}
  else{c.beginPath();c.moveTo(mx-mw*.7,my);c.quadraticCurveTo(mx,my+R*.06,mx+mw*.7,my-R*.02);c.stroke();}
}

function chDoll(c,C,J,F,o){
  const pr=n=>cpj(C,J[n]),parts=[],yawT=cface(C,F.chest),yawH=cface(C,F.head||F.neck);
  for(const s of ['L','R']){const hp=pr('hip'+s),kn=pr('knee'+s),an=pr('ankle'+s),he=pr('heel'+s),to=pr('toeTip'+s);
    parts.push({z:hp[2]+.05,f:()=>{sausage(c,[hp,kn,an],3.9,CH.pants,CH.pantsSh);shoe(c,he,to,an);}});}
  const hl=pr('hipL'),hr=pr('hipR'),sl=pr('shoulderL'),sr=pr('shoulderR'),tZ=cpj(C,cmid(J.shoulderL,J.shoulderR))[2];
  let T=null;
  parts.push({z:tZ,f:()=>{T=torso(c,hl,hr,sl,sr);}});
  for(const s of ['L','R']){const sj=pr('shoulder'+s),el=pr('elbow'+s),wr=pr('wrist'+s),z=sj[2];
    parts.push({z:z<tZ-.03?tZ-.06:(z>tZ+.03?tZ+.06:tZ-.02),f:()=>{
      // рука выходит из края худи, не из сустава
      const hm=cmid(hl,hr),q=[sj[0]+(sj[0]-hm[0])*.12,sj[1]+2];
      sausage(c,[q,el,wr],3.2,CH.hood,CH.hoodSh);
      blob(c,wr[0],wr[1],3.4,1.8,CH.hoodSh,Math.atan2(wr[1]-el[1],wr[0]-el[0])+Math.PI/2);
      const d=[wr[0]-el[0],wr[1]-el[1]],L=Math.hypot(d[0],d[1])||1,hp=[wr[0]+d[0]/L*2.6,wr[1]+d[1]/L*2.6];
      hand(c,hp,s);if(o.onHand&&o.onHand.s===s)o.onHand.f(hp);}});}
  const hd=pr('head'),cr=pr('crown'),nk=pr('neck'),R=14.5;
  const dx=cr[0]-hd[0],dy=cr[1]-hd[1],dl=Math.hypot(dx,dy)||1,hc=[hd[0]+dx/dl*R*.55,hd[1]+dy/dl*R*.55-2.5];
  parts.push({z:-1e9,f:()=>{sausage(c,[nk,[ (nk[0]+hc[0])/2,(nk[1]+hc[1])/2 ]],2.6,CH.skin);
    // капюшон за головой
    blob(c,(nk[0]*2+hc[0])/3-Math.sin(yawH*DEG)*3,nk[1]-1.5,9.5,4.2,CH.hoodSh);
    chHead(c,hc[0],hc[1],R,yawH,o);
    if(o.bang>0){const k=o.bang,x=hc[0]+R*.9,y=hc[1]-R*1.45-6*E.outB(k);c.save();c.translate(x,y);c.rotate(.15);c.scale(E.outB(cu(k*1.6,0,1)),E.outB(cu(k*1.6,0,1)));
      blob(c,0,0,5.2,6.4,'#ffd23f');c.fillStyle=INK;c.font='900 9px Rub';c.textAlign='center';c.textBaseline='middle';c.fillText('!',0,.5);c.restore();}}});
  parts.sort((a,b)=>b.z-a.z);for(const p of parts)p.f();
  return {yawT,yawH};
}

// ---------- фон: ночной двор как у примеров ----------
let CBG=null;
function chBg(){if(CBG)return CBG;const g=mk(1180,2000),c=g.getContext('2d'),R=rng(7);
  c.fillStyle=lg(c,0,0,0,1300,[[0,'#151a3d'],[1,'#2d3770']]);c.fillRect(0,0,1180,2000);
  blob.call(null,c,850,330,82,82,'#f3ecd0');c.fillStyle='rgba(243,236,208,.08)';c.beginPath();c.arc(850,330,170,0,TAU);c.fill();
  for(let i=0;i<90;i++){c.fillStyle='rgba(255,255,255,'+(.3+R()*.5)+')';c.beginPath();c.arc(R()*1180,R()*900,1+R()*2,0,TAU);c.fill();}
  // дома
  const hs=[[0,780,260],[240,700,240],[470,820,210],[690,740,250],[930,800,250]];
  for(const [x,y,w] of hs){c.fillStyle='#1b2049';c.fillRect(x,y,w,1300-y);c.lineWidth=6;c.strokeStyle='#11142f';c.strokeRect(x,y,w,1300-y);
    for(let yy=y+40;yy<1240;yy+=86)for(let xx=x+28;xx<x+w-40;xx+=62){const on=R()<.35;c.fillStyle=on?'#ffd27a':'#262d5e';c.fillRect(xx,yy,34,46);}}
  // земля
  c.fillStyle='#c9d3ea';c.fillRect(0,1300,1180,700);c.fillStyle='#b3bfdc';for(let i=0;i<14;i++){c.fillRect(0,1320+i*48,1180,6);}
  c.lineWidth=8;c.strokeStyle='#11142f';c.beginPath();c.moveTo(0,1300);c.lineTo(1180,1300);c.stroke();
  CBG=g;return g;}
function chSnow(c,t){const R=rng(3);for(let i=0;i<70;i++){const x=(R()*1080+Math.sin(t*1.3+i)*20)%1080,y=(R()*1920+t*(60+R()*80))%1920,r=2+R()*4;c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}}
function chBill(c,p,rot){c.save();c.translate(p[0],p[1]);c.rotate(rot||0);rr(c,-4.4,-2,8.8,4,.5);c.fillStyle='#8fcf7a';c.fill();c.lineWidth=LW*.8;c.strokeStyle=INK;c.stroke();
  c.fillStyle='#4f8f45';c.font='900 3.4px Rub';c.textAlign='center';c.textBaseline='middle';c.fillText('100',0,.2);c.restore();}
function chStool(c,C,ctr,lw){const W3=(dx,dy,dz)=>cpj(C,[ctr[0]+dx,dy,ctr[2]+dz]);
  for(const [dx,dz] of [[-.17,-.17],[.17,-.17],[-.17,.17],[.17,.17]]){const a=W3(dx,0,dz),b=W3(dx,.45,dz);sausage(c,[a,b],1.1,'#8a5a3c');}
  const s=W3(0,.46,0);blob(c,s[0],s[1],13,3.6,'#b77a4f');}

const CY=Q.get('yaw')!==null?+Q.get('yaw'):22;
function chBlink(t){for(const b of [.7,2.0,4.6])if(Math.abs(t-b)<.08)return 1;return 0;}
CLIP.draw=function(c,t){
  const Sq=CM.seq,n=Sq.frames.length,fi=Math.min(n-1,Math.max(0,Math.floor(t*30))),fr=Sq.frames[fi],mk=Sq.mark;
  const ya=CY+(-40-CY)*cz(crp(fi,mk.walkEnd-6,mk.grab)),pv=fr.J.pelvis,C=ccam(ya,pv[0]-.12,pv[2]);
  // камера чуть наезжает к концу
  const zoom=1+.16*cz(crp(fi,mk.turnEnd,mk.sitEnd));
  c.drawImage(chBg(),-50-(pv[0]-1)*40,-40);
  const s=10.6*zoom,X=540,Y=1640+120*(zoom-1);
  c.save();c.translate(X,Y);c.scale(s,s);
  const hm=cpj(C,fr.J.pelvis);c.fillStyle='rgba(17,20,47,.28)';c.beginPath();c.ellipse(hm[0],0,16,3.4,0,0,TAU);c.fill();
  const seat=cpj(C,Sq.seat);if(seat[2]>hm[2]||fi<mk.upEnd)chStool(c,C,Sq.seat);
  const hold=fi>=mk.grab;
  if(fi<mk.grab){const b=cpj(C,Sq.bill);chBill(c,[b[0],b[1]-.4],.25);}
  const see=crp(fi,mk.walkEnd-2,mk.turnEnd-6),happy=fi>=mk.upEnd-4;
  chDoll(c,C,fr.J,fr.F,{blink:chBlink(t)&&!(see>0&&fi<mk.grab)?1:0,
    eyes:fi>=mk.walkEnd-2&&fi<mk.upEnd?1:(happy?.4:0),mouth:fi>=mk.walkEnd&&fi<mk.grab?1:(happy?2:0),
    look:fi>=mk.walkEnd&&fi<mk.grab?.5:0,lookY:fi>=mk.walkEnd&&fi<mk.grab?.9:0,
    hairWob:Math.sin(t*14)*(fi<mk.walkEnd?1:.3)+(see>0&&see<1?2:0),
    bang:fi>=mk.walkEnd&&fi<mk.grab+6?crp(fi,mk.walkEnd,mk.walkEnd+10):0,
    onHand:hold?{s:'R',f:p=>chBill(c,[p[0],p[1]-1.5],-.5+Math.sin(t*9)*.15*(fi>mk.sitEnd-10?1:0))}:null});
  if(seat[2]<=hm[2]&&fi>=mk.upEnd)chStool(c,C,Sq.seat);
  c.restore();
  // искры радости
  if(fi>mk.upEnd){const k=crp(fi,mk.upEnd,mk.upEnd+20);for(let i=0;i<6;i++){const a=i/6*TAU+t,r=180+k*80;c.globalAlpha=1-k*.6;c.fillStyle='#ffd23f';c.save();c.translate(540+Math.cos(a)*r,820+Math.sin(a)*r*.6);c.rotate(a);c.fillRect(-10,-3,20,6);c.fillRect(-3,-10,6,20);c.restore();}c.globalAlpha=1;}
  chSnow(c,t);
  // подпись как в примерах: белые капсы с жёлтым словом
  const cap=fi<mk.walkEnd-4?['ИДЁШЬ ДОМОЙ,',''] :fi<mk.grab?['И ВИДИШЬ','СОТКУ'] :fi<mk.upEnd+8?['ПОДНИМАЕШЬ…',''] :['ДЕНЬ','УДАЛСЯ'];
  c.font='900 70px Rub';c.textAlign='center';c.textBaseline='alphabetic';c.lineJoin='round';
  const txtW=c.measureText(cap[0]+' '+cap[1]).width,x0=540-txtW/2;
  c.lineWidth=14;c.strokeStyle=INK;c.textAlign='left';
  c.strokeText(cap[0],x0,1800);c.fillStyle='#fff';c.fillText(cap[0],x0,1800);
  if(cap[1]){const w0=c.measureText(cap[0]+' ').width;c.strokeText(cap[1],x0+w0,1800);c.fillStyle='#ffd23f';c.fillText(cap[1],x0+w0,1800);}
};
