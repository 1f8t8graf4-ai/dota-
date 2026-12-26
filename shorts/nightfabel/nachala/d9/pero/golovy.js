// Четыре разных человека пером nightB (Андрей 25.12: «типы похожи друг на друга»). Язык тот же, что у лиц главы 01: плоская заливка,
// жёсткая тень с одной стороны, тонкая линия. Своё у каждого: череп, челюсть, уши, глаза, брови, нос, рот, волосы, шея, плечи.
// Единица — 0,92 см: подбородок в (0,0), макушка около −26.
const MX=(a,b,k)=>a+(b-a)*k, C01=x=>Math.max(0,Math.min(1,x));
const MER={ // мерки
  // грузный, широкий, щёки ниже челюсти
  shef:{top:-25.2,wt:9.7,wc:10.4,wj:10.1,yj:-4.9,ch:5.0,cy:.7,yc:-10.6,ear:1.12,ed:1.06,ew:1.02,eo:.86,ey:-11.7,nw:1.24,nl:1.0,mw:1.12,my:0,bw:1.0,bi:.35,bo:-.1,bl:1.05,wedge:.22,age:.95,neck:8.6,nh:0},
  // длинный, узкий, скулы и впалые щёки
  parizh:{top:-27.2,wt:7.9,wc:8.2,wj:5.9,yj:-4.4,ch:2.3,cy:1.6,yc:-11.6,ear:.96,ed:.92,ew:.94,eo:.92,ey:-12.4,nw:.84,nl:1.18,mw:.86,my:.5,bw:.5,bi:.15,bo:-.75,bl:1.0,wedge:.8,age:.7,neck:5.2,nh:-1.2,tri:1},
  // лысый, широкая челюсть, уши торчат
  misha:{top:-24.6,wt:8.9,wc:9.2,wj:9.0,yj:-5.4,ch:4.7,cy:.2,yc:-10.8,ear:1.22,ed:1.02,ew:1.0,eo:.95,ey:-11.4,nw:1.16,nl:.96,mw:1.16,my:-.1,bw:1.12,bi:.1,bo:-.35,bl:1.08,wedge:.3,age:.55,neck:8.4,nh:.2},
  // молодой, мягкое лицо, глаза больше
  vadim:{top:-24.8,wt:8.3,wc:8.5,wj:6.9,yj:-4.9,ch:3.0,cy:.1,yc:-10.4,ear:.94,ed:1.0,ew:1.18,eo:1.42,ey:-10.9,nw:.86,nl:.84,mw:.84,my:.25,bw:.5,bi:-.75,bo:.25,bl:.92,wedge:0,age:.12,neck:5.7,nh:0},
};
function dSkull(G,dx){const {top,wt,wc,wj,yj,ch,cy,yc}=G,s=dx*.22,R=k=>k>0?1+Math.min(0,-dx*.012):1;
  return ['M',-ch+s,cy,'L',ch+s,cy,'C',ch+(wj-ch)*.62+s,cy,wj*.97+s*.6,yj+(cy-yj)*.42,wj+s*.4,yj,'C',wj+(wc-wj)*.5,yj-2.2,wc,yc+2.8,wc,yc,
    'C',wc+.1,yc-3,wt+.25,yc-4.6,wt,yc-6.4,'C',wt-.6,top+2.7,wt*.56,top,0,top,'C',-wt*.56,top,-wt+.6,top+2.7,-wt,yc-6.4,'C',-wt-.25,yc-4.6,-wc-.1,yc-3,-wc,yc,
    'C',-wc,yc+2.8,-wj-(wc-wj)*.5,yj-2.2,-wj+s*.4,yj,'C',-wj*.97+s*.6,yj+(cy-yj)*.42,-ch-(wj-ch)*.62+s,cy,-ch+s,cy,'Z'];}
function dEar(c,S,F,G,k,fill){const e=G.ear,x=G.wc-.5,y=G.ey-.2,m=(X,Y)=>[k*(x+X*e),y+Y*e];
  const P=[[0,-3.1],[2.5,-4.6],[3.4,-.4],[2.4,1.8],[1.9,3.4],[.7,3.6],[0,3]].map(p=>m(p[0],p[1])).flat();
  gP(c,['M',P[0],P[1],'C',P[2],P[3],P[4],P[5],P[6],P[7],'C',P[8],P[9],P[10],P[11],P[12],P[13],'Z']);gInk(c,S,fill,.8);
  const a=m(.9,-2.2),b=m(2.2,-2),d=m(2.1,.6),q=m(1.1,1.5);gLine(c,S,['M',a[0],a[1],'C',b[0],b[1],d[0],d[1],q[0],q[1]],.45,rgba(F.sd,.9));}
// рот: line — спокойный, smile, sad, smirk; talk открывает
function dMouth(c,S,F,G,P){const w=2.35*G.mw,y=-3.45+G.my,o=P.talk||0,m=P.mouth||'line';
  const up=m==='smile'?.95:m==='smirk'?.35:m==='sad'?-.55:m==='sick'?-.4:0,uR=m==='smirk'?1.05:up;
  if(o>.05||P.teeth){const h=(P.teeth?1.15:.2)+1.45*o*G.mw,W=w*(P.teeth?1.18:.95)+.15*o;
    const q=['M',-W,y-up*.7,'C',-W*.5,y-.25,W*.5,y-.27,W,y-uR*.7,'C',W*.78,y+h*.75,W*.34,y+h,0,y+h,'C',-W*.36,y+h,-W*.78,y+h*.72,-W,y-up*.7,'Z'];
    gP(c,q);c.fillStyle='#2a1317';c.fill();
    gIn(c,q,()=>{c.fillStyle='#e9e2d8';c.fillRect(-W,y-.9,2*W,.55+(P.teeth?.62:.36*o)+.25);
      if(P.teeth){c.strokeStyle='rgba(120,100,100,.45)';c.lineWidth=.13;for(let i=-3;i<=3;i++){c.beginPath();c.moveTo(i*W/3.6,y-.8);c.lineTo(i*W/3.6,y+.5);c.stroke();}}
      c.fillStyle='#93474f';c.beginPath();c.ellipse(.2,y+h*1.05,W*.55,h*.36,0,0,TAU);c.fill();});
    gP(c,q);gInk(c,S,null,.75);
    c.fillStyle=rgba('#8e5c60',.7);gP(c,['M',-W*.62,y+h+.02,'C',-W*.3,y+h+.5,W*.36,y+h+.5,W*.66,y+h+.02,'C',W*.36,y+h+.24,-W*.3,y+h+.24,-W*.62,y+h+.02,'Z']);c.fill();
    if(up>.3){gLine(c,S,['M',-W-.35,y-up*.7-.5,'C',-W-.05,y-up*.6,-W-.1,y+.1,-W-.4,y+.6],.45,rgba(F.sd,.85));gLine(c,S,['M',W+.35,y-uR*.7-.5,'C',W+.05,y-uR*.6,W+.1,y+.1,W+.4,y+.6],.45,rgba(F.sd,.85));}
    return;}
  c.fillStyle=rgba(F.ss,.5);gP(c,['M',-w*.86,y-.15,'C',-w*.4,y-.85,w*.45,y-.85,w*.94,y-.35,'L',w,y-.05,'C',w*.4,y+.12,-w*.4,y+.12,-w*.94,y+.02,'Z']);c.fill();
  gLine(c,S,['M',-w,y-up*.55,'C',-w*.45,y+up*.25,w*.45,y+up*.2,w*1.02,y-uR*.6],.85);
  c.fillStyle=rgba('#8e5c60',.7);gP(c,['M',-w*.72,y+.12,'C',-w*.25,y+.82+up*.12,w*.42,y+.82+up*.12,w*.8,y+.12,'C',w*.35,y+.34,-w*.25,y+.34,-w*.72,y+.12,'Z']);c.fill();
  if(uR>.5)gLine(c,S,['M',w*1.02,y-uR*.6,'C',w*1.2,y-uR*.2,w*1.2,y+.3,w*1.05,y+.75],.4,rgba(F.sd,.8));}
function dHead(c,S,P){const F=P.F,G=P.G,sk=F.sk,ss=F.ss,sd=F.sd,dx=P.dx||0,kx=G.wc/9.1,X=v=>v*kx;
  dEar(c,S,F,G,1,ss);dEar(c,S,F,G,-1,sk);
  const head=dSkull(G,dx),by0=G.cy;gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    c.fillStyle=ss;gP(c,['M',13,-30,'L',X(1.2)+dx*.6,-30,'L',1.6+dx,-17.4,'L',.9+dx,G.ey-1.8,'L',1.9*G.nw+dx,-8.4,'L',X(3.9)+dx,-6.4,'L',X(4.4)+dx*.5,-3.2,'L',X(2.2),by0+1,'L',13,by0+1,'Z']);c.fill();
    if(G.tri){c.fillStyle=sk;gP(c,['M',2.6+dx,G.ey+1.6,'L',5.6+dx,G.ey+1.9,'L',4.2+dx,G.ey+4.9,'Z']);c.globalAlpha=.8;c.fill();c.globalAlpha=1;}
    c.fillStyle=sd;gP(c,['M',13,-30,'L',X(6.6),-30,'L',X(7.2),-18,'L',X(6.6),-11,'L',X(7.2),-5,'L',X(5.4),by0+1,'L',13,by0+1,'Z']);c.globalAlpha=.55;c.fill();c.globalAlpha=1;
    c.fillStyle=rgba(ss,.4);gP(c,['M',-G.wt-.4,-20.4,'C',-G.wt+.8,-18,-G.wt+1.1,-15.8,-G.wt+.9,-13.6,'L',-G.wt-1,-13.6,'Z']);c.fill();
    const ey=G.ey,ed=G.ed;
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,(k<0?.68:.45)*(G.age<.3?.62:1));gP(c,['M',k*1.3*ed+dx,ey-3.2,'C',k*3*ed+dx,ey-4,k*5.6*ed+dx,ey-3.8,k*6.6*ed+dx,ey-2.2,'C',k*5.4*ed+dx,ey-.8,k*3*ed+dx,ey-.6,k*1.4*ed+dx,ey-1.2,'Z']);c.fill();});
    if(G.wedge){c.fillStyle=rgba(ss,.62*G.wedge/.6*(G.wedge>.5?.8:1));gP(c,['M',X(-7.8)+dx*.3,-9.8,'C',X(-6.2)+dx*.4,-8.5,X(-5)+dx*.4,-6.6,X(-4.5)+dx*.5,-4.2,'C',X(-5.8)+dx*.3,-5.4,X(-7)+dx*.2,-6.7,X(-8.6),-7.6,'Z']);c.fill();}
    c.fillStyle=rgba(ss,.62);gP(c,['M',-1.6+dx,-2+G.my,'C',-.4+dx,-1.4+G.my,1.2+dx,-1.4+G.my,2+dx,-2+G.my,'C',1.4+dx,-1+G.my,-.6+dx,-.9+G.my,-1.6+dx,-2+G.my,'Z']);c.fill();
    if(P.inside)P.inside(c,S,head);
  });
  gRim(c,S,head,F.rim,(P.rimDx??-1.1)*.42,.38,0,.72);if(P.rim2)gRim(c,S,head,P.rim2,(P.rim2dx??1)*.32,.3,0,.45);
  gP(c,head);gInk(c,S,null,1);
  if(P.hair)P.hair(c,S,dx);
  c.save();c.translate(dx,0);
  if(P.under)P.under(c,S);
  // брови
  const bi=G.bi+(P.bi||0),bo=G.bo+(P.bo||0),by=G.ey-3.3+(P.by||0);
  [-1,1].forEach(k=>{const l=k===P.browUp?-.7:0,ix=k*1.5*G.ed,ox=k*6.3*G.ed*G.bl*(k*dx>0?.93:1),mx=(ix+ox)/2+k*.5;
    gP(c,['M',ix,by+bi+l*.4,'Q',mx,by+(bi+bo)/2-.45+l,ox,by+bo+l,'Q',mx,by+(bi+bo)/2-.25+l+G.bw*.95,ix,by+bi+G.bw+l*.4,'Z']);c.fillStyle=P.brow||'#3b2d2a';c.fill();});
  if((P.furrow||0)>.05)gLine(c,S,['M',-.5,by-.6,'L',-.35,by+1,'M',.5,by-.6,'L',.35,by+1],.45,rgba(sd,.9*P.furrow));
  // глаза
  const op=(P.open??.42)*G.eo;
  [-1,1].forEach(k=>{const ex=k*3.55*G.ed,ey=G.ey,w=1.5*G.ew*(k*dx>0?.88:1),lo=.42*Math.min(1.25,G.eo),lk=P.look||0,lv=P.lookY||0;
    const eye=['M',ex-w,ey+.08,'C',ex-w*.45,ey-op,ex+w*.5,ey-op*1.02,ex+w,ey-.05,'C',ex+w*.45,ey+lo,ex-w*.45,ey+lo,ex-w,ey+.08,'Z'];
    c.fillStyle=rgba(sd,.22+.3*G.age);gP(c,['M',ex-w*1.05,ey+lo*.7,'C',ex-w*.3,ey+lo*2.3,ex+w*.5,ey+lo*2.3,ex+w*1.1,ey+lo*.5,'C',ex+w*.4,ey+lo*1.4,ex-w*.3,ey+lo*1.4,ex-w*1.05,ey+lo*.7,'Z']);c.fill();
    if(op>.07){gP(c,eye);c.fillStyle='#ddd8d2';c.fill();
      gIn(c,eye,()=>{const r=.66*Math.sqrt(G.ew)*(G.eo>1.2?1.18:1);c.fillStyle=P.iris||'#3a2c28';c.beginPath();c.arc(ex+lk,ey+.02+lv,r,0,TAU);c.fill();c.fillStyle='#0a0809';c.beginPath();c.arc(ex+lk,ey+.02+lv,r*.47,0,TAU);c.fill();
        c.fillStyle=rgba(ss,.9);c.fillRect(ex-w-1,ey-2.6,2*w+2,2.6-op*.52);c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(ex+lk+.24,ey-.16+lv,.13,0,TAU);c.fill();});}
    gLine(c,S,['M',ex-w-.15,ey+.12,'C',ex-w*.45,ey-op-.08,ex+w*.5,ey-op*1.02-.08,ex+w+.15,ey-.02],.95);
    if(G.age>.3){gLine(c,S,['M',ex-w*.8,ey-op-.55,'C',ex-w*.2,ey-op-.95,ex+w*.4,ey-op-.95,ex+w*.9,ey-op-.45],.45,rgba(sd,.9));
      gLine(c,S,['M',ex-w*.7,ey+lo*.85+.1,'C',ex-w*.2,ey+lo*1.1+.2,ex+w*.3,ey+lo*1.1+.2,ex+w*.75,ey+lo*.75+.1],.35,rgba(sd,.8));}
    else{gLine(c,S,['M',ex-w*.7,ey-op-.5,'C',ex-w*.2,ey-op-.8,ex+w*.4,ey-op-.8,ex+w*.8,ey-op-.42],.4,rgba(sd,.6));}});
  // нос: длина nl, ширина nw
  c.save();c.translate(0,G.ey-2.2);c.scale(G.nw,G.nl);c.translate(0,13.6);
  c.fillStyle=rgba(ss,.95);gP(c,['M',.5,-13.6,'C',1,-11.4,1.6,-9.2,2.4,-7.3,'C',2.2,-6.6,1.6,-6.2,1,-6.3,'C',.9,-7.4,.6,-9.4,.3,-11.2,'Z']);c.fill();
  c.fillStyle=rgba(sd,.9);gP(c,['M',-1.4,-6.1,'C',-.6,-5.5,.8,-5.5,1.6,-6,'C',.8,-5.2,-.6,-5.2,-1.4,-6.1,'Z']);c.fill();
  c.fillStyle=rgba('#ffffff',.18);c.beginPath();c.ellipse(-.4,-7.3,.55,.4,0,0,TAU);c.fill();
  gLine(c,S,G.tri?['M',.7,-13.6,'C',1.7,-12.4,1.7,-11,1.5,-10,'C',1.6,-9,2,-8.2,2.2,-7.6]:['M',.8,-13.6,'C',1.3,-11.4,1.8,-9.4,2.1,-7.6],.5,rgba(sd,.75));
  gLine(c,S,['M',-1.6,-6.6,'C',-1.1,-6,-.5,-5.9,.1,-6.1],.6,rgba(S.ol,.75));gLine(c,S,['M',1.2,-6.1,'C',1.8,-5.9,2.3,-6.2,2.5,-6.8],.55,rgba(S.ol,.6));c.restore();
  const na=G.age;if(na>.2){gLine(c,S,['M',X(-2.3),-6.6,'C',X(-3.4),-5.4,X(-3.9),-4,X(-3.6),-2.7],.5,rgba(sd,na));gLine(c,S,['M',X(2.9),-6.6,'C',X(4),-5.4,X(4.3),-3.8,X(4),-2.4],.5,rgba(sd,na));}
  if(P.over)P.over(c,S);
  dMouth(c,S,F,G,P);
  if(P.lines){const t=G.top+5.6;gLine(c,S,['M',-4,t,'C',-1.4,t-.5,1.6,t-.5,4.2,t+.1,'M',-3.4,t-1.4,'C',-1,t-1.8,1.2,t-1.8,3.6,t-1.3],.4,rgba(sd,.5));}
  if(P.front)P.front(c,S);
  c.restore();return head;}

// ---------- шея, торс, одежда
function dNeck(c,S,F,G,o={}){const n=G.neck,b=o.b||4.4,y1=o.y||4.4;
  const p=['M',-n,-3.4,'C',-n-.1,0,-n-.5,2.2,-n-.9,y1,'C',-n*.5,y1+b*.45,n*.4,y1+b*.45,n+.2,y1,'C',n-.1,2.2,n-.4,0,n-.6,-3.4,'Z'];
  gP(c,p);c.fillStyle=F.ss;c.fill();gIn(c,p,()=>{c.fillStyle=F.sk;gP(c,['M',-n-3,-5,'L',-1.2,-5,'L',-1.6,12,'L',-n-3,12,'Z']);c.fill();
    c.fillStyle=rgba(F.sd,.62);gP(c,['M',-n-3,-5,'L',n+3,-5,'L',n+3,G.cy+1.6,'C',n*.4,G.cy+3.4,-n*.4,G.cy+3.2,-n-3,G.cy+1.2,'Z']);c.fill();});gP(c,p);gInk(c,S,null,.8);return p;}
// пиджак; W — ширина плеч (доля), o: lap — лацканы, tie, vee — глубина выреза, sq — платок, btn — где пуговица
function dNogi(c,S,P,w){const jk=P.jk,t=P.ty,y=P.nogi; // брюки: две штанины со стрелкой, тень между ними и под полой
  const L=['M',-15.6*w,t-6,'C',-16*w,t+14,-14.6*w,y-14,-13.4*w,y,'L',-1.4*w,y,'C',-1.6*w,y-16,-.6*w,t+18,0,t+9,'L',0,t-6,'Z'],R=['M',15.6*w,t-6,'C',16*w,t+14,14.6*w,y-14,13.4*w,y,'L',1.8*w,y,'C',1.8*w,y-16,.8*w,t+18,0,t+9,'L',0,t-6,'Z'];
  gP(c,R);gInk(c,S,jk.s,.9);gP(c,L);c.fillStyle=jk.c;c.fill();gIn(c,L,()=>{c.fillStyle=jk.s;gP(c,['M',-4.4*w,t-8,'C',-6*w,t+16,-5*w,y-12,-4.6*w,y+2,'L',2,y+2,'L',2,t-8,'Z']);c.fill();});gP(c,L);gInk(c,S,null,.9);
  gLine(c,S,['M',-8.6*w,t+8,'C',-9*w,t+20,-8.2*w,y-10,-7.8*w,y],.55,rgba(jk.d,.8));gLine(c,S,['M',7.6*w,t+8,'C',8*w,t+20,7.4*w,y-10,7.2*w,y],.55,rgba(jk.d,.8));
  c.fillStyle=rgba(jk.d,.65);gP(c,['M',-17*w,t-6,'L',17*w,t-6,'L',16.4*w,t+7,'C',8*w,t+9.5,-8*w,t+9.5,-16.4*w,t+6,'Z']);c.fill();}
function dSuit(c,S,P,o){const F=P.F,jk=P.jk,ty=P.ty,w=P.wide||1,v=o.vee||28;
  if(P.nogi)dNogi(c,S,P,w);
  c.save();c.scale(w,1);gTorsoN(c,S,{...P,cx:0},jk);c.restore();
  const n=P.G.neck+1.3,sh=P.shirt,shS=P.shirtS;
  const vee=['M',-n,3.6,'C',-n+1.6,12,-3.4,v-6,-.4,v,'C',2.4,v-6,n-2.4,12,n-.6,3.6,'Z'];gP(c,vee);gInk(c,S,sh,.8);
  gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.2,2,'L',12,2,'L',12,v+4,'L',-.6,v+4,'Z']);c.fill();if(o.shirtArt)o.shirtArt(c,S);});
  if(o.tie)o.tie(c,S,v);
  const L=['M',-n,3.8,'C',-n-1.8,8,-n-3.6,11.4,-n-4.6,14.6,'L',-n-2,15.8,'L',-n-3.4,20.2,'C',-7.4,24.6,-3.6,v-1.4,-.7,v+1.8,'C',-2.6,v-7,-n+1.2,12,-n,3.8,'Z'];
  const R=['M',n-.6,3.8,'C',n+1.4,8,n+3.2,11.4,n+4.2,14.6,'L',n+1.6,15.8,'L',n+3,20.2,'C',7.4,24.6,3.4,v-1.4,-.3,v+1.8,'C',2,v-7,n-1.8,12,n-.6,3.8,'Z'];
  gP(c,L);gInk(c,S,jk.l||jk.c,.8);gP(c,R);gInk(c,S,jk.s,.8);
  gLine(c,S,['M',-.6,v+1.8,'C',-.9,v+10,-1,ty-6,-1,ty+3],.7,rgba(jk.d,.95));
  [v+6,v+14].forEach(y=>{if(y<ty){c.fillStyle=jk.d;c.beginPath();c.arc(.9,y,.72,0,TAU);c.fill();c.fillStyle=rgba('#ffffff',.18);c.beginPath();c.arc(.7,y-.2,.24,0,TAU);c.fill();}});
  if(o.sq){const x=-n-5.6,y=19.6;gP(c,['M',x-3.6,y+.6,'L',x-2.8,y-2.6,'L',x-1.2,y-.9,'L',x+.2,y-3,'L',x+1.6,y-.8,'L',x+3.2,y-2.2,'L',x+3.6,y,'Z']);gInk(c,S,o.sq,.7);gLine(c,S,['M',x-4,y+.8,'L',x+4,y+.1],.8);}
  if(P.noarm&&ty>54){ // ниже пуговицы: карманы, полы расходятся, складки живота
    const pk=(k)=>{const q=['M',k*6.6*w,46.6,'L',k*15.4*w,45.2,'L',k*15.7*w,48.2,'L',k*6.8*w,49.6,'Z'];gP(c,q);gInk(c,S,k<0?jk.c:jk.s,.7);gLine(c,S,['M',k*6.4*w,46.2,'L',k*15.6*w,44.7],.55,rgba(jk.d,.9));};pk(-1);pk(1);
    gLine(c,S,['M',-2.2,v+7,'C',-6,v+6.6,-9,v+8,-12.4*w,v+11.4,'M',-2,v+8.6,'C',-4.6,v+9.6,-6.6,v+11.4,-8.4,v+14,'M',3,v+7.2,'C',6,v+7,8.6,v+8,11.6*w,v+11],.5,rgba(jk.d,.75));
    if(P.nogi){c.fillStyle=jk.d;gP(c,['M',-1,ty-15,'C',-1.6,ty-8,-3.4,ty-2,-5.4,ty+3.4,'L',4.2,ty+3.4,'C',2.4,ty-2,-.4,ty-8,-1,ty-15,'Z']);c.fill();gLine(c,S,['M',-w*17.6,ty+2.8,'C',-w*12,ty+3.8,-9,ty+3.8,-5.4,ty+3.2,'M',4.2,ty+3.2,'C',8,ty+3.8,w*12,ty+3.8,w*17.6,ty+2.8],.9);}
  }
  // складки: от лацкана к боку и на животе
  gLine(c,S,['M',-w*15.4,30,'C',-w*11,32,-8,33.4,-4.4,33.8,'M',w*14.6,29,'C',w*11,31.6,8,33,4.8,33.6],.55,rgba(jk.d,.8));}
function dCollar(c,S,P,o={}){const n=P.G.neck+1.1,a=o.open||0;
  gP(c,['M',-n-.4,2.8,'L',-n+1.4-a,9.8+a*.6,'L',-1.2-a*1.5,6.6+a*1.6,'L',-n+1.6,3.4,'Z']);gInk(c,S,P.shirt,.7);
  gP(c,['M',n-.2,2.8,'L',n-2-(-a),9.8+a*.6,'L',.9+a*1.5,6.6+a*1.6,'L',n-2.2,3.4,'Z']);gInk(c,S,P.shirtS,.7);}
const dTie=(col,st,sh,loose=0)=>(c,S,v)=>{const y=loose*3.2,k=1+loose*.05,knot=['M',-2.5,6.6+y,'L',2.1,6.6+y,'L',1.4,10.4+y,'L',-1.8,10.4+y,'Z'],t=['M',-1.8,10.2+y,'L',1.4,10.2+y,'L',2.8*k,v-3,'L',-.2,v+1.6,'L',-3.1*k,v-3,'Z'];
  gP(c,t);gInk(c,S,col,.7);gIn(c,t,()=>{if(st){c.strokeStyle=st;c.lineWidth=.42;for(let i=-4;i<18;i++){c.beginPath();c.moveTo(-6,8+i*2);c.lineTo(5,13+i*2);c.stroke();}}c.fillStyle=rgba(sh,.6);c.fillRect(.2,0,8,60);});gP(c,t);gInk(c,S,null,.7);
  gP(c,knot);gInk(c,S,col,.7);gIn(c,knot,()=>{c.fillStyle=rgba(sh,.6);c.fillRect(.2,0,8,30);});};
function dOn(c,P,f){const nod=P.nod||0;c.save();c.translate(P.hx||0,2+nod*.9+(P.hy||0));c.rotate(P.tilt||0);c.translate(0,-2);f();c.restore();}

// ---------- шеф: грузный, проседь, роговые очки с золотыми петлями, сливовый галстук, белый платок
const hairShef=(c,S,dx)=>{const h=['M',-10.4,-9.4,'C',-11.2,-13,-11.2,-18,-10,-21.6,'C',-8.6,-25.6,-4.6,-27.6,0,-27.6,'C',4.6,-27.6,8.6,-25.6,10,-21.6,'C',11.2,-18,11.2,-13,10.4,-9.4,'L',9.5,-9.6,'C',9.7,-12.6,9.5,-15,8.7,-17.2,'C',8.1,-19.2,7.3,-20.6,6.2,-21.9,'C',5.2,-21.6,4.4,-20.9,3.2,-20.6,'C',1.2,-20.2,-1.4,-20.2,-3.4,-20.7,'C',-4.6,-21,-5.4,-21.7,-6.4,-22,'C',-7.4,-20.6,-8.2,-19,-8.8,-17,'C',-9.5,-14.8,-9.7,-12.6,-9.5,-9.6,'Z'];
  gP(c,h);c.fillStyle='#5d5e68';c.fill();gIn(c,h,()=>{c.fillStyle='#33343d';gP(c,['M',1.6,-30,'L',13,-30,'L',13,-8,'L',8.6,-9,'C',9,-15,7.4,-20,4.6,-23,'Z']);c.fill();
    c.fillStyle='#a4a6b0';gP(c,['M',-11.6,-9,'L',-11.6,-15.6,'L',-9.6,-14.6,'L',-9.3,-9,'Z']);c.fill();c.fillStyle='#6f7079';gP(c,['M',11.6,-9,'L',11.6,-15,'L',9.8,-14,'L',9.4,-9,'Z']);c.fill();
    c.strokeStyle='#8f919c';c.lineWidth=.42;c.lineCap='round';[[-8.6,-20.6,-5.6,-25.4,-.6,-26.4],[-7.4,-21.6,-4,-25,1.4,-25.3],[-5.4,-22,-2.6,-23.8,2.4,-23.9]].forEach(q=>{c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);c.stroke();});});
  gRim(c,S,h,'#cfd8ff',.4,.4,0,.35);gP(c,h);gInk(c,S,null,.9);};
const ochki=(c,S)=>{const y=-13.6;[-1,1].forEach(k=>{const x=k*3.95;c.beginPath();c.roundRect(x-3.1,y,6.2,4.1,1.3);c.fillStyle='rgba(190,214,255,.10)';c.fill();c.lineWidth=.62;c.strokeStyle='#15120f';c.stroke();
    gP(c,['M',x-1.9,y+3.4,'L',x-.2,y+.7,'L',x+.7,y+.7,'L',x-1,y+3.4,'Z']);c.fillStyle='rgba(255,255,255,.13)';c.fill();
    c.beginPath();c.moveTo(x+k*3.1,y+1.1);c.lineTo(k*10,y+1.5);c.lineWidth=.62;c.strokeStyle='#15120f';c.stroke();c.fillStyle='#e0a94a';c.fillRect(x+k*3.1-.3,y+.7,.62,.95);});
  c.beginPath();c.moveTo(-.9,y+1.5);c.quadraticCurveTo(0,y+.8,.9,y+1.5);c.lineWidth=.62;c.strokeStyle='#15120f';c.stroke();};
LYUDI.shef=(c,S0,P)=>{const S=D9S(S0),G=MER.shef;P={F:{sk:'#d9a48d',ss:'#8c5c56',sd:'#5a3a3a',rim:'#ffd2a6'},jk:{c:'#343b56',l:'#3b4362',s:'#1b2033',d:'#0d101c'},shirt:'#ece8df',shirtS:'#a29d9a',wide:1.17,waist:19.6,brow:'#3d3a40',lines:1,...P,G};
  dSuit(c,S,P,{vee:29,tie:dTie('#6d2f4c','#94557a','#2c1022'),sq:'#e8e6ea'});dNeck(c,S,P.F,G);
  // второй подбородок; P.sheya1 — без него, одна чистая шея
  if(!P.sheya1){c.save();c.translate((P.hx||0)*.6,(P.nod||0)*.5);const j=['M',-7.4,-2.4,'C',-7.2,2,-3.6,4,.2,4,'C',4,4,7.4,2,7.4,-2.4,'Z'];gP(c,j);gInk(c,S,P.F.sk,.7);gIn(c,j,()=>{c.fillStyle=P.F.ss;c.fillRect(-.6,-4,12,12);c.fillStyle=rgba(P.F.sd,.45);gP(c,['M',-9,-3,'L',9,-3,'L',9,1.2,'C',4,2.6,-4,2.6,-9,1,'Z']);c.fill();});gP(c,j);gInk(c,S,null,.7);c.restore();}
  dCollar(c,S,P);dOn(c,P,()=>dHead(c,S,{...P,hair:hairShef,front:P.bare?null:ochki,inside:(c,S)=>{ // брыли
    c.fillStyle=rgba(P.F.ss,.34);gP(c,['M',-9.8,-5.6,'C',-8.4,-3.4,-6.6,-1.8,-4.6,-.6,'L',-5.4,1,'L',-11,1,'Z']);c.fill();gLine(c,S,['M',-6.2,-3.4,'C',-5.6,-2,-5.2,-1.2,-4.4,-.5],.45,rgba(P.F.sd,.7));}}));};
// ---------- босс из Парижа: длинное лицо, серебро назад, усы ниткой, шёлковый платок вместо галстука
const hairPar=(c,S,dx)=>{const h=['M',-8.6,-12,'C',-9.4,-15.6,-9.4,-20.6,-8.2,-24,'C',-6.8,-28,-3.4,-30.6,.6,-30.6,'C',4.8,-30.4,7.8,-27.8,8.6,-24,'C',9.4,-20.4,9.2,-15.6,8.6,-12,'L',7.7,-12.4,'C',7.9,-15.4,7.6,-18,6.8,-20.2,'C',5.4,-22.6,3,-23.6,.6,-22,'C',-1.8,-23.8,-4.8,-22.8,-6.4,-20.4,'C',-7.6,-18,-7.9,-15.4,-7.7,-12.4,'Z'];
  gP(c,h);c.fillStyle='#c6cad6';c.fill();gIn(c,h,()=>{c.fillStyle='#7d8396';gP(c,['M',2,-32,'L',12,-32,'L',12,-11,'L',7.4,-12,'C',7.8,-18,6,-22,2.6,-23.6,'Z']);c.fill();
    c.strokeStyle='#8e94a8';c.lineWidth=.4;c.lineCap='round';for(let i=0;i<7;i++){const x=-6.6+i*1.7;c.beginPath();c.moveTo(x,-20.6-Math.min(i,3)*.9);c.quadraticCurveTo(x-.8,-26,x+1.6+i*.2,-30);c.stroke();}
    c.strokeStyle='#eef1f8';c.lineWidth=.5;[[-6.8,-22.4,-5.6,-27.4,-1.4,-29.2],[-4.4,-23.4,-3.2,-27.4,.4,-28.8]].forEach(q=>{c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);c.stroke();});});
  gRim(c,S,h,'#ffffff',.36,.36,0,.4);gP(c,h);gInk(c,S,null,.9);};
LYUDI.parizh=(c,S0,P)=>{const S=D9S(S0),G=MER.parizh;P={F:{sk:'#e0bca6',ss:'#8d6a68',sd:'#5b4247',rim:'#ffd2a6'},jk:{c:'#7a2a3e',l:'#8a3448',s:'#431526',d:'#240a14'},shirt:'#efece6',shirtS:'#a8a3a4',wide:.95,waist:15.6,brow:'#6f7280',iris:'#54708c',...P,G};
  dSuit(c,S,P,{vee:27,sq:'#d8c48c',shirtArt:(c,S)=>{}});dNeck(c,S,P.F,G,{y:3.6});dCollar(c,S,P,{open:1.2});
  // шёлковый платок
  const k=['M',-4.6,4.6,'C',-2.4,6.6,2.4,6.6,4.4,4.6,'C',5,9,4,13.4,1.6,17.4,'C',.6,18.6,-1,18.6,-2,17.2,'C',-4.2,13,-5.2,9,-4.6,4.6,'Z'];gP(c,k);gInk(c,S,'#2f4b7c',.7);gIn(c,k,()=>{c.fillStyle=rgba('#14243f',.7);c.fillRect(.4,0,8,30);c.fillStyle='#c9b27a';for(let i=0;i<14;i++)for(let j=0;j<4;j++){c.beginPath();c.arc(-4+j*2.6+(i%2)*1.3,5+i*1.3,.24,0,TAU);c.fill();}});gLine(c,S,['M',-1.6,7,'C',-2.2,10,-1.6,13.4,-.4,16.6,'M',1.6,7,'C',2.2,10,1.6,13,.6,16],.45,rgba('#0d1830',.9));gP(c,k);gInk(c,S,null,.7);
  dOn(c,P,()=>dHead(c,S,{...P,hair:hairPar,over:(c,S)=>{ // усы и морщинки у глаз
    c.fillStyle='#8b8f9c';gP(c,['M',0,-4.95,'C',-1,-5.5,-2.4,-5.2,-3.4,-4.1,'C',-2.4,-4.4,-1.2,-4.3,0,-4.1,'C',1.2,-4.3,2.6,-4.4,3.6,-4.1,'C',2.6,-5.2,1,-5.5,0,-4.95,'Z']);c.fill();gLine(c,S,['M',0,-4.95,'C',-1,-5.5,-2.4,-5.2,-3.4,-4.1,'M',0,-4.95,'C',1,-5.5,2.6,-5.2,3.6,-4.1],.35,rgba('#3a3c46',.9));
    [-1,1].forEach(k=>gLine(c,S,['M',k*5.5,-12.6,'L',k*6.8,-13.3,'M',k*5.5,-12,'L',k*6.9,-12,'M',k*5.4,-11.4,'L',k*6.6,-10.8],.35,rgba(P.F.sd,.6)));}}));};
// ---------- Миша Вуду: лысый, борода, уши, цепь с «В», белый пиджак, тёмная рубашка нараспашку; тёмные очки на лбу (P.shades: 0 — на лбу, 1 — на носу)
const boroda=(F)=>(c,S,head)=>{const b='#3b2b29',d='#211617';const o=['M',-11,-10.6,'C',-8.4,-10.4,-8.2,-7.4,-7,-6,'C',-5.6,-4.7,-4.2,-5.5,-3.2,-5.7,'C',-1.6,-6,-.8,-5.5,0,-5.2,'C',.8,-5.5,1.8,-6,3.4,-5.7,'C',4.4,-5.5,5.8,-4.7,7.2,-6,'C',8.4,-7.4,8.4,-10.4,11,-10.6,'L',11,2,'L',-11,2,'Z'];
  gP(c,o);c.fillStyle=b;c.fill();gIn(c,o,()=>{c.fillStyle=d;gP(c,['M',1,-12,'L',12,-12,'L',12,3,'L',1.6,3,'Z']);c.fill();c.strokeStyle='rgba(120,92,84,.5)';c.lineWidth=.28;for(let i=0;i<26;i++){const x=-8.6+i*.7,y=-4.6-Math.abs(x)*.22+((i*7)%5)*.9;c.beginPath();c.moveTo(x,y);c.lineTo(x+.16*(x<0?-1:1),y+.95);c.stroke();}});
  gLine(c,S,o.slice(0,-7),.45,rgba('#120b0c',.8));
  // просвет под губой и губы
  c.fillStyle=F.sk;gP(c,['M',-3.1,-4.3,'C',-1.2,-4.9,1.2,-4.9,3.2,-4.3,'C',2.8,-2.4,1.2,-1.9,0,-1.9,'C',-1.2,-1.9,-2.8,-2.4,-3.1,-4.3,'Z']);c.globalAlpha=.55;c.fill();c.globalAlpha=1;};
const shades=(k)=>(c,S)=>{const y=MX(-21.6,-13.2,k),s=MX(1.04,1.0,k),r=MX(-.02,.05,k);c.save();c.translate(0,y);c.rotate(r);c.scale(s,s);
  [-1,1].forEach(q=>{const x=q*4,L=['M',x-3.5,-.4,'C',x-3.4,-1.4,x+3.4,-1.4,x+3.5,-.4,'C',x+3.6,2.4,x+1.8,4.1,x,4.1,'C',x-1.8,4.1,x-3.6,2.4,x-3.5,-.4,'Z'];gP(c,L);c.fillStyle='#17131f';c.fill();
    gIn(c,L,()=>{c.fillStyle='rgba(150,110,210,.42)';gP(c,['M',x-4,-2,'L',x+1,-2,'L',x-2.4,5,'L',x-5,5,'Z']);c.fill();c.fillStyle='rgba(255,255,255,.55)';gP(c,['M',x-2.6,-.7,'L',x-1.2,-.7,'L',x-2.6,1.6,'L',x-3.2,1.2,'Z']);c.fill();});
    gP(c,L);c.lineWidth=.5;c.strokeStyle='#e0a83e';c.stroke();c.beginPath();c.moveTo(x+q*3.5,-.4);c.lineTo(q*9.4,MX(1.6,.2,k));c.lineWidth=.5;c.stroke();});
  c.beginPath();c.moveTo(-.6,.1);c.quadraticCurveTo(0,-.5,.6,.1);c.lineWidth=.55;c.strokeStyle='#e0a83e';c.stroke();c.restore();};
LYUDI.misha=(c,S0,P)=>{const S=D9S(S0),G=MER.misha;P={F:{sk:'#cf9c80',ss:'#835550',sd:'#533639',rim:'#ffb0e0'},jk:{c:'#d5dae8',l:'#e4e8f2',s:'#7f88a8',d:'#4b5274'},shirt:'#3a2c56',shirtS:'#1f1734',wide:1.1,waist:18,brow:'#2b1e1c',...P,G};const F=P.F;
  // грудь в вырезе рубашки
  dSuit(c,S,P,{vee:31,shirtArt:(c,S)=>{const g=['M',-7.4,2,'L',-.4,21,'L',6.8,2,'Z'];gP(c,g);gInk(c,S,F.sk,.7);gIn(c,g,()=>{c.fillStyle=F.ss;c.fillRect(-.2,0,14,30);c.strokeStyle=rgba('#3b2b29',.35);c.lineWidth=.22;for(let i=0;i<16;i++){const x=-2.4+((i*37)%50)/10,y=11+((i*53)%60)/10;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+.4,y+.3,x+.3,y+.9);c.stroke();}});}});
  dNeck(c,S,F,G);dCollar(c,S,P,{open:2.2});
  // цепь и медальон
  c.save();c.strokeStyle='#7a4d1c';c.lineWidth=.95;c.beginPath();c.moveTo(-7.4,6.4);c.quadraticCurveTo(-.2,22.6,6.8,6.4);c.stroke();c.setLineDash&&0;c.strokeStyle='#efb748';c.lineWidth=.6;c.stroke();
  const mz=P.sw||0;c.translate(-.2+mz,16.4);c.fillStyle='#e6ab3e';c.beginPath();c.arc(0,0,2.3,0,TAU);c.fill();gInk(c,S,null,.7);c.fillStyle='rgba(120,70,20,.55)';c.beginPath();c.arc(0,0,2.3,-1.2,1.9);c.fill();c.beginPath();c.arc(0,0,1.7,0,TAU);c.lineWidth=.25;c.strokeStyle='#8a5a1e';c.stroke();
  c.lineWidth=.55;c.strokeStyle='#4a2c0e';gP(c,['M',-.7,-1.1,'L',-.7,1.1,'M',-.7,-1.1,'C',.9,-1.3,.9,-.05,-.6,-.05,'C',1.2,-.1,1.2,1.2,-.7,1.1]);c.stroke();c.restore();
  const k=P.shades||0;
  dOn(c,P,()=>dHead(c,S,{...P,inside:(c,S,h)=>{c.fillStyle='rgba(255,238,224,.22)';gP(c,['M',-4.6,-22.6,'C',-.8,-24.2,3.6,-23.4,6,-20.6,'C',3.6,-21.8,.4,-22.2,-4.6,-22.6,'Z']);c.fill();c.save();c.translate((P.dx||0)*.6,0);boroda(F)(c,S,h);c.restore();},front:k<0?null:shades(k)}));};
// его очки отдельно: лежат на стойке, когда он нырнул
LYUDI.mochki=(c,S0,P)=>{const S=D9S(S0);c.save();c.translate(0,13.2);shades(1)(c,S);c.restore();};
// ---------- Вадим: молодой, чёлка набок, тревожные брови, синий костюм, красный галстук, пропуск на ленте
const hairVad=(c,S,dx)=>{const h=['M',-8.7,-10.6,'C',-9.8,-14.6,-9.8,-19.8,-8,-23,'C',-6,-26.8,-2.2,-28.4,1.8,-28,'C',6,-27.6,9.2,-25,9.6,-20.8,'C',9.9,-17,9.4,-13.6,8.6,-10.4,'C',8.3,-13,7.9,-15,7,-16.6,'C',6.4,-17.8,5.6,-18.6,5,-19,'C',4.4,-17.2,1.2,-15.4,-3,-15.2,'C',-5.4,-15.1,-7,-15.6,-7.6,-16.6,'C',-7.9,-14.6,-8.3,-12.6,-8.7,-10.6,'Z'];
  gP(c,h);c.fillStyle='#c79a5a';c.fill();gIn(c,h,()=>{c.fillStyle='#7d5a36';gP(c,['M',3.4,-30,'L',13,-30,'L',13,-9,'L',8,-11,'C',8.4,-16,7,-19,5,-20.2,'C',6.2,-23,5.6,-26,3.4,-30,'Z']);c.fill();
    c.fillStyle='rgba(112,78,44,.75)';gP(c,['M',5.2,-19.4,'C',3.4,-17,-.6,-15.8,-4,-15.8,'C',-6,-15.8,-7.4,-16.4,-8,-17.4,'L',-8,-14,'L',6,-14,'Z']);c.fill();
    c.strokeStyle='#ecc98a';c.lineWidth=.55;c.lineCap='round';[[3.6,-22.6,-2.4,-19,-7.6,-19.4],[4,-24.6,-2,-21.8,-8,-22],[3.4,-26.2,-1.6,-24.6,-6.4,-24.6]].forEach(q=>{c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);c.stroke();});
    c.strokeStyle='rgba(90,62,34,.7)';c.lineWidth=.4;[[4.4,-21.4,-.6,-17.6,-6.6,-17.6],[4.4,-25.6,6.6,-22,7.2,-17.4],[5.6,-26,8.2,-22.6,8.6,-17]].forEach(q=>{c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);c.stroke();});});
  gRim(c,S,h,'#fff2cc',.36,.4,0,.4);gP(c,h);gInk(c,S,null,.9);};
LYUDI.vadim=(c,S0,P)=>{const S=D9S(S0),G=MER.vadim;P={F:{sk:'#e2b49b',ss:'#93656a',sd:'#5e4249',rim:'#dcecff'},jk:{c:'#34539a',l:'#3d5fae',s:'#1c2f60',d:'#101c3d'},shirt:'#c4d8f0',shirtS:'#7f95b8',wide:.93,waist:15.4,brow:'#8a6236',iris:'#3f6ea6',...P,G};
  dSuit(c,S,P,{vee:28,tie:dTie('#c23038',null,'#5c1420',P.loose??.35)});dNeck(c,S,P.F,G);dCollar(c,S,P,{open:.5});
  if(P.tag!==0){ // лента и пропуск
    c.strokeStyle='#15307c';c.lineWidth=1.15;c.beginPath();c.moveTo(-6.2,5.2);c.quadraticCurveTo(-6.8,20,-8.6,29);c.moveTo(6,5.2);c.quadraticCurveTo(2,22,-7.2,29);c.stroke();c.strokeStyle='#3c6cf0';c.lineWidth=.75;c.stroke();
    c.save();c.translate(-8,29+(P.ty<36?0:0));c.rotate(.06);c.beginPath();c.roundRect(-3.6,0,7.2,9.6,.6);gInk(c,S,'#eef2fb',.7);c.fillStyle='#2450c0';c.fillRect(-3.6,.6,7.2,1.7);c.fillStyle='#a8bcec';c.fillRect(-2.6,3,2.6,3.4);c.fillStyle='#33407c';c.beginPath();c.arc(-1.3,4.2,.7,0,TAU);c.fill();c.fillRect(-2.3,5.2,2,1.2);c.fillStyle='#6c7ab0';[3.4,4.6,5.8].forEach(y=>c.fillRect(.6,y,2.4,.5));c.fillStyle='#d03a44';c.fillRect(-2.6,7.4,5.4,.9);c.restore();}
  dOn(c,P,()=>dHead(c,S,{...P,hair:hairVad,inside:(c)=>{c.fillStyle=rgba('#d8736a',.2);c.beginPath();c.ellipse(-4.8+(P.dx||0)*.4,-7.2,2.2,1.2,-.1,0,TAU);c.fill();}}));};
