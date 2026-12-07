
// ---------------- мир: ночной офис, стол, кресло ----------------
const KZ=.35;
let CITY=null;
__CITY__
function world(o={}){const c=G2,S=CAM.S,px=x=>CAM.ox+x*S,py=y=>CAM.oy-y*S;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#141b28');g.addColorStop(.75,'#10151f');g.addColorStop(1,'#0c1018');c.fillStyle=g;c.fillRect(0,0,W,H);
  const wy0=py(8.6),wy1=py(2.35),base=py(.62);
  for(let k=-5;k<8;k++){const x0=px(k*3.3-1.35+(o.wx||0)),x1=px(k*3.3+1.35+(o.wx||0));if(x1<-50||x0>W+50)continue;
    c.save();c.beginPath();c.rect(x0,wy0,x1-x0,wy1-wy0);c.clip();const off=-(CAM.cx*S*.3)%1600;c.drawImage(CITY,off-800,wy1-1300*(S/190)*.9,3200*(S/190)*.9,1300*(S/190)*.9);
    const gl=c.createLinearGradient(x0,0,x1,0);gl.addColorStop(0,'rgba(170,200,255,.07)');gl.addColorStop(.5,'rgba(170,200,255,0)');gl.addColorStop(1,'rgba(170,200,255,.05)');c.fillStyle=gl;c.fillRect(x0,wy0,x1-x0,wy1-wy0);c.restore();
    c.fillStyle='#07090e';c.fillRect(x0-9,wy0,18,wy1-wy0);c.fillRect(x1-9,wy0,18,wy1-wy0);c.fillRect((x0+x1)/2-5,wy0,10,wy1-wy0);c.fillRect(x0-9,wy1-6,x1-x0+18,20);
    const fg=c.createLinearGradient(0,base,0,H);fg.addColorStop(0,'rgba(140,175,235,.10)');fg.addColorStop(1,'rgba(140,175,235,0)');c.fillStyle=fg;c.fillRect(x0+10,base,x1-x0-20,H-base);}
  c.fillStyle='#121722';c.fillRect(0,wy1+14,W,base-wy1-14);c.fillStyle='rgba(255,255,255,.04)';c.fillRect(0,wy1+14,W,3);
  const fl=c.createLinearGradient(0,base,0,H);fl.addColorStop(0,'#1a1e26');fl.addColorStop(1,'#0e1116');c.fillStyle=fl;c.fillRect(0,base,W,H-base);
  c.fillStyle='#0a0c11';c.fillRect(0,base-4,W,8);
  for(const z of[-1.2,-.7,-.2,.35,.95,1.7,2.6]){c.fillStyle='rgba(255,255,255,.025)';c.fillRect(0,CAM.oy+KZ*z*S,W,2);}
  const lx=o.lamp!=null?o.lamp:-4.2;   // тёплый свет торшера
  const wm=c.createRadialGradient(px(lx),py(4.5),20,px(lx),py(4.5),S*5);wm.addColorStop(0,'rgba(255,190,120,.16)');wm.addColorStop(1,'rgba(255,190,120,0)');c.fillStyle=wm;c.fillRect(0,0,W,H);
  if(o.lampDraw!==false){const x=px(lx);c.fillStyle='#0b0d12';c.fillRect(x-4,py(4.3),8,py(0)-py(4.3));c.fillRect(x-60,py(.05),120,10);
    c.fillStyle='#e9c597';c.beginPath();c.moveTo(x-70,py(4.3));c.lineTo(x+70,py(4.3));c.lineTo(x+45,py(5.1));c.lineTo(x-45,py(5.1));c.closePath();c.fill();}}
// стол: столешница видна чуть сверху (как пол), торец и боковая панель — ближе к нам, закрывают ноги под столом
const DESK={top:3.1,th:.15,kz:.25,zn:.9,zf:1.5};
const WOOD={top:['#5b4231','#3c2a1e'],face:'#2c1f16',panel:['#33251b','#251a13'],edge:'rgba(255,214,170,.22)'};
const dz=(z)=>DESK.top-DESK.kz*z;   // где на экране лежит точка столешницы с глубиной z (z > 0 — ближе к нам)
function deskBack(dk){const x0=dk.x0,x1=dk.x1,t=DESK.top,yn=dz(DESK.zn),yf=dz(-DESK.zf);
  for(const lx of[x0+.14,x1-.22]){D.fill([[lx,yf-.02,1],[lx+.09,yf-.02,1],[lx+.09,DESK.kz*DESK.zf*.9,1],[lx,DESK.kz*DESK.zf*.9,1]],'#1a130e');}   // дальние ножки
  D.cel([[x0,yf,1],[x1,yf,1],[x1,yn,1],[x0,yn,1]],WOOD.top,.0,.02);
  const g=G2.createLinearGradient(0,pix([0,yf])[1],0,pix([0,yn])[1]);g.addColorStop(0,'rgba(170,200,255,.07)');g.addColorStop(1,'rgba(255,200,150,.06)');
  G2.fillStyle=g;G2.fill(D.path([[x0,yf,1],[x1,yf,1],[x1,yn,1],[x0,yn,1]]));
  for(const it of dk.items||[])it();}
function deskFront(dk){const x0=dk.x0,x1=dk.x1,yn=dz(DESK.zn);
  if(dk.edge){const xa=x1-dk.edge,P=[[xa,DESK.top,1],[x1,DESK.top,1],[x1,yn,1],[xa,yn,1]];D.fill(P,WOOD.top[0]);}   // ближняя полоса столешницы у края — перед животом
  D.fill([[x0,yn,1],[x1,yn,1],[x1,yn-DESK.th,1],[x0,yn-DESK.th,1]],WOOD.face);
  D.line([[x0,yn],[x1,yn]],.012,WOOD.edge);
  const fy=-DESK.kz*DESK.zn*.9;
  D.cel([[x0+.1,yn-DESK.th,1],[x1-.1,yn-DESK.th,1],[x1-.1,fy,1],[x0+.1,fy,1]],WOOD.panel,.0,.03);   // боковая панель
  for(let i=1;i<4;i++){const x=mix(x0+.1,x1-.1,i/4);D.line([[x,yn-DESK.th-.05],[x+.01,fy+.05]],.006,'rgba(0,0,0,.18)');}
  D.line([[x0+.1,yn-DESK.th],[x1-.1,yn-DESK.th]],.01,'rgba(0,0,0,.4)');
  G2.save();G2.fillStyle='rgba(0,0,0,.35)';const p=pix([(x0+x1)/2,fy]);G2.beginPath();G2.ellipse(p[0],p[1],(x1-x0)*.55*CAM.S,.07*CAM.S,0,0,TAU);G2.fill();G2.restore();}
// лист на столе: в плоскости столешницы (x, глубина z), чуть повёрнут
function sheet(cx,cz,w,dd,rot,col='#e9e6df'){return()=>{const c=Math.cos(rot),s=Math.sin(rot),q=(u,v)=>{const x=cx+u*c-v*s,z=cz+u*s+v*c;return[x,dz(z)];};
  const P=[q(-w/2,-dd/2),q(w/2,-dd/2),q(w/2,dd/2),q(-w/2,dd/2)].map(p=>[...p,1]);D.fill(P,col);D.line([P[0],P[1]],.006,'rgba(0,0,0,.12)');
  for(let i=0;i<6;i++){const v=-dd/2+dd*(.18+i*.12),a=q(-w/2+.05,v),b=q(w/2-.05-(i%3)*.05,v);D.line([a,b],.006,'rgba(60,60,70,.28)');}};}
function cup(cx,cz){return()=>{const p=[cx,dz(cz)],r=.11,h=.26;
  D.cel([[p[0]-r,p[1],1],[p[0]+r,p[1],1],[p[0]+r*.92,p[1]+h,1],[p[0]-r*.92,p[1]+h,1]],['#e8e4dc','#b9b3a8'],.0,.0);
  D.ell(p[0],p[1]+h,r*.92,.025,'#3a2416');D.ell(p[0],p[1],r,.02,'#b9b3a8');
  D.line([[p[0]+r*.95,p[1]+h*.75],[p[0]+r*1.5,p[1]+h*.6],[p[0]+r*.95,p[1]+h*.3]],.022,'#d9d4ca');}}
// офисное кресло: подушка, спинка, газлифт, пятилучье с колёсиками
function chairO(cx,hi=false,tilt=0){const k=['#2c2d33','#17181c'],m='#4f525a',tb=pts=>pts.map(([x,y,f])=>{const dy=y-2.4,px=cx+.7;return[x+dy*Math.sin(tilt)+(x-px)*0,2.4+dy*Math.cos(tilt)+(x-px)*Math.sin(tilt)*.0,f];});
  D.fill([[cx-.95,.3,1],[cx+.95,.3,1],[cx+.95,.22,1],[cx-.95,.22,1]],m);
  for(const x of[cx-.85,cx+.85,cx-.15])D.ell(x,.11,.11,.11,'#0e0f12');
  D.fill([[cx-.06,.3,1],[cx+.06,.3,1],[cx+.06,1.88,1],[cx-.06,1.88,1]],'#6a6e77');
  D.fill([[cx+.45,1.95,1],[cx+.62,1.95,1],[cx+.85,2.45,1],[cx+.7,2.5,1]],m);
  const top=hi?5.55:4.6;
  D.cel(tb([[cx+.62,2.4],[cx+.98,2.45],[cx+1.08,3.35],[cx+1.08,top-.2],[cx+.98,top,1],[cx+.72,top,1],[cx+.62,top-.2],[cx+.58,3.35]]),k,.03,.0);
  D.line(tb([[cx+.66,3.15],[cx+.82,3.2],[cx+.98,3.15]]),.012,'rgba(255,255,255,.06)');
  D.cel([[cx-1.0,1.93],[cx-.98,2.13],[cx-.6,2.19],[cx+.6,2.19],[cx+.82,2.12],[cx+.82,1.93],[cx+.6,1.87],[cx-.8,1.87]],k,.03,.0);}

// ---------------- время ----------------
const blinkAt=(t,list)=>{let b=0;for(const t0 of list){const u=(t-t0)/.16;if(u>-1&&u<1.4)b=Math.max(b,u<0?1+u:1-u/1.4);}return cl(b);};
const bump=(x)=>x<=-1||x>=1?0:.5+.5*Math.cos(Math.PI*x);
function drum(t,t0,amp=.058,order=[3,2,1,0],gap=.085){const L=[0,0,0,0];order.forEach((f,j)=>{L[f]=Math.max(L[f],amp*bump((t-t0-j*gap)/.11));});return L;}
const maxL=(...a)=>a.reduce((r,x)=>r.map((v,i)=>Math.max(v,x[i])),[0,0,0,0]);
// рука на столе: локоть на столешнице, предплечье лежит, кисть ровно
function onDesk(ch,S,Ye,ang,far){const dy=S[1]-Ye,dx=Math.sqrt(Math.max(.01,ch.AU*ch.AU-dy*dy));const E=[S[0]-dx,Ye];
  const a=ang*DG;return V.add(E,V.mul([-Math.cos(a),-Math.sin(a)],ch.AF));}

// ---------------- сцена у стола ----------------
const SH=[0,5.8,9.4,12.4];
function shotA(t){const ch=CHS.max;const br=t*TAU/3.6;
  const hx=trk([[0,.15],[.6,.15],[1.25,.22],[1.9,.2],[2.25,.17],[3.0,.5],[5.8,.5]])(t);
  const df=trk([[0,0],[.6,0],[1.25,.06],[1.9,.05],[2.3,0]])(t);
  const tl=trk([[0,1],[2.2,1],[2.95,47],[3.25,49],[4.3,47],[5.0,50],[5.8,48]])(t);
  const look=trk([[0,0],[1.6,0],[2.1,12],[2.3,14],[2.95,66],[3.6,70],[4.2,64],[4.6,73],[5.0,76],[5.3,68],[5.8,70]])(t);
  const w=trk([[0,0],[2.25,0],[2.85,1]])(t),k=trk([[0,0],[2.4,0],[2.88,1]])(t);
  const xn=trk([[0,-1.62],[4.35,-1.62],[4.95,-1.3],[5.8,-1.3]])(t);
  const yN=dz(.3)+.07*ch.hk+.02,yF=dz(-.45)+.07*ch.hk+.02;
  const kf=trk([[0,0],[2.2,0],[3.0,.14],[5.8,.14]])(t);
  const P={hx,tl,hinge:.42,look,br,kf,fn:[.3,ch.AH],ff:[.02,ch.AH+FAR.gy],df,
    an:{a1:4+1.2*Math.sin(br),e:12,w,k,T:[xn,yN],dir:180},
    af:{a1:-3+1.2*Math.sin(br+.5),e:14,w,k,T:[-1.9,yF],dir:182}};
  const R=build(ch,P);
  const dk={x0:-4.3,x1:-1.05,items:[sheet(-2.6,.15,1.1,.8,.08,'#dedad2'),sheet(xn-.35,.25,.9,.7,-.06),cup(-3.6,-.3)]};
  const S=trk([[0,188],[2.2,188],[3.2,204],[5.8,214]])(t),oy=trk([[0,1700],[2.2,1700],[3.2,1660],[5.8,1650]])(t);
  CAM={S,ox:W/2-(-.95)*S+1.4*Math.sin(t*1.3),oy:oy+.8*Math.sin(t*1.9),cx:-.95};setCam();
  world({lamp:2.6});deskBack(dk);shadowOf(R);
  drawPerson(R,{blink:blinkAt(t,[1.6,3.9,5.5]),beforeArm:()=>deskFront(dk)});
  return R;}
function shotSit(t,who){const ch=CHS[who];const br=t*TAU/3.8;const boss=who==='boss';
  if(boss)return shotBoss(t);
  const hx=.92,hy=2.42;
  const tl=trk([[0,6],[1.8,8],[3.6,6]])(t),look=trk([[0,3],[1.2,6],[2.4,2],[3.6,4]])(t);
  const P0={hx,hy,tl,hinge:.35,look,br,fn:[hx-1.72,ch.AH],ff:[hx-1.95,ch.AH+FAR.gy]};
  const R0=build(ch,Object.assign({},P0,{an:{},af:{}}));
  const Rb=build(ch,Object.assign({},P0,{tl:6,br:0,an:{},af:{}}));
  const Ye=DESK.top+.17;
  const TN=onDesk(ch,R0.SN,Ye-.02,4),TF=onDesk(ch,R0.SF,Ye+.1,6);
  const eb=Rb.SN[0]-Math.sqrt(Math.max(.01,ch.AU*ch.AU-(Rb.SN[1]-Ye+.02)**2)),x1=eb+.3;   // край стола: локоть лежит на столешнице
  const lift=maxL(drum(t,1.2),drum(t,1.62),drum(t,2.6,.05));
  const P=Object.assign({},P0,{an:{w:1,k:1,T:TN,dir:182,lift},af:{w:1,k:1,T:TF,dir:184}});
  const R=build(ch,P);
  const dk={x0:x1-3.3,x1,edge:.75,items:[sheet(x1-2.25,.12,1.1,.8,-.05),sheet(x1-2.95,-.5,1.0,.8,.15,'#d8d4cc'),cup(x1-.5,-.6)]};
  const S=256,oy=1890,cx=.15;
  CAM={S,ox:W/2-cx*S+1.2*Math.sin(t*1.2),oy:oy+.7*Math.sin(t*1.7),cx};setCam();
  world({lamp:-6,lampDraw:false,wx:.8});chairO(hx+.05);deskBack(dk);
  drawPerson(R,{blink:blinkAt(t,[.8,2.9]),beforeArm:()=>deskFront(dk)});
  return R;}
// шеф: откинулся в кресле прямой спиной, руки лежат на бёдрах, смотрит на собеседника
function shotBoss(t){const ch=CHS.boss,br=t*TAU/4.2;
  const hx=1.45,hy=2.42,tl=trk([[0,-7],[1.5,-5.5],[3,-7]])(t),look=trk([[0,-6],[1.1,-9],[2.0,-3],[3,-5]])(t);
  const P0={hx,hy,tl,hinge:.95,look,br,fn:[hx-1.6,ch.AH],ff:[hx-1.85,ch.AH+FAR.gy]};
  const R0=build(ch,Object.assign({},P0,{tl:-6,br:0,an:{},af:{}}));
  // кисть лежит на бедре: точка на верху бедра ближе к колену, кисть пальцами к колену
  const onThigh=(L,f,w)=>{const d=V.nrm(V.sub(L.K,L.H));let n=[-d[1],d[0]];if(n[1]<0)n=V.mul(n,-1);
    const p=V.add(V.lerp(L.H,L.K,f),V.mul(n,w+.07*ch.hk));return{T:V.sub(p,V.mul(d,.02)),dir:Math.atan2(d[1],d[0])/DG-6};};
  const n=onThigh(R0.LN,.5,ch.legW[0][1][1]*.95),f=onThigh(R0.LF,.56,ch.legW[0][1][1]*.95);
  const lift=maxL(drum(t,1.3,.05,[3,2,1,0],.08),drum(t,1.75,.045,[3,2,1,0],.08));
  const P=Object.assign({},P0,{an:{w:1,k:1,T:n.T,dir:n.dir,lift},af:{w:1,k:1,T:V.add(f.T,[-.05,.04]),dir:f.dir}});
  const R=build(ch,P);
  const x1=-.35,dk={x0:x1-3.3,x1,edge:.75,items:[sheet(x1-1.4,.0,1.2,.85,.1,'#dedad2'),cup(x1-.5,-.55)]};
  const S=232,oy=1880,cx=.9;
  CAM={S,ox:W/2-cx*S+1.0*Math.sin(t*1.2),oy:oy+.6*Math.sin(t*1.6),cx};setCam();
  world({lamp:-6,lampDraw:false,wx:.4});chairO(hx+.02,true,.12);deskBack(dk);
  drawPerson(R,{blink:blinkAt(t,[2.2]),beforeArm:()=>deskFront(dk)});
  return R;}

// ---------------- скелет поверх ----------------
function drawRig(R){const c=G2;c.save();
  const ln=(a,b,col,w)=>{const p=pix(a),q=pix(b);c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();};
  const jt=(a,col,r)=>{const p=pix(a);c.fillStyle=col;c.beginPath();c.arc(p[0],p[1],r,0,TAU);c.fill();c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=1.5;c.stroke();};
  const J=[...R.Jw,R.JA];for(let i=0;i<J.length-1;i++)ln(J[i],J[i+1],'#ffd23f',5);J.forEach(p=>jt(p,'#ffd23f',7));
  for(const[L,a]of[[R.LF,.55],[R.LN,1]]){c.globalAlpha=a;ln(L.H,L.K,'#5fd3ff',5);ln(L.K,L.A,'#5fd3ff',5);[L.H,L.K,L.A].forEach(p=>jt(p,'#5fd3ff',6));c.globalAlpha=1;}
  for(const[A,a]of[[R.AF,.55],[R.AN,1]]){c.globalAlpha=a;ln(R.Jw[2],A.S,'#ff8a5c',4);ln(A.S,A.El,'#ff8a5c',5);ln(A.El,A.Wr,'#ff8a5c',5);[A.S,A.El,A.Wr].forEach(p=>jt(p,'#ff8a5c',6));
    const g=handGeo(A.hand);ln(A.hand.W,g.W2([.43,0]),'#9cff8a',3);ln(g.W2([.43,0]),g.W2([.8,0]),'#9cff8a',3);jt(g.W2([.43,0]),'#9cff8a',4);c.globalAlpha=1;}
  c.restore();}

// ---------------- все четверо в ряд ----------------
function lineup(t){const c=G2;const S=118,oy=1600;CAM={S,ox:W/2+.15*S,oy,cx:0};setCam();
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#252a35');g.addColorStop(1,'#151820');c.fillStyle=g;c.fillRect(0,0,W,H);
  c.fillStyle='#10131a';c.fillRect(0,oy,W,H-oy);
  const hu=1.055*CHS.max.hs;   // голова Макса
  for(let i=1;i<=8;i++){const y=pix([0,i*hu])[1];c.fillStyle='rgba(255,255,255,.05)';c.fillRect(0,y,W,2);
    txt(c,String(i),34,y-14,{font:'600 22px Man',fill:'rgba(255,255,255,.35)'});}
  const L=[['max',-3.75,0],['boss',-2.2,1.3],['misha',-.62,.4],['vadim',.92,1.9],['yulia',2.42,2.4],['lesha',3.75,.7]];
  for(const[k,x,ph]of L){const ch=CHS[k],br=(t+ph)*TAU/3.4;
    const sw=Math.sin((t+ph)*TAU/4);
    const P={hx:x+.04*sw,tl:k==='boss'?-1:1.5,hinge:.5,look:1.5*Math.sin((t+ph)*TAU/5),br,fn:[x+.14*ch.lk,ch.AH],ff:[x-.12*ch.lk,ch.AH+FAR.gy],
      df:.03*Math.max(0,sw),dn:.03*Math.max(0,-sw),
      an:{a1:3+.9*Math.sin(br)+(k==='boss'?5:0),e:11},af:{a1:-4+.9*Math.sin(br+.6),e:13}};
    const R=build(ch,P);shadowOf(R,.8);drawPerson(R,{blink:blinkAt(t,[.7+ph*1.1,3.1+ph*.4])});
    const hh=(ch.top_y)/(1.055*ch.hs);
    txt(c,ch.nm,pix([x,0])[0],oy+70,{font:'700 34px Man',fill:'rgba(240,240,245,.92)'});
    txt(c,(Math.round(hh*10)/10).toString().replace('.',',')+' гол.',pix([x,0])[0],oy+118,{font:'600 28px Man',fill:'#ffd23f'});
    txt(c,Math.round(ch.top_y*23.9)+' см',pix([x,0])[0],oy+156,{font:'500 24px Man',fill:'rgba(240,240,245,.55)'});}
  txt(c,'Рост в головах Макса',540,92,{font:'700 40px Man',fill:'#ffd23f'});}

// ---------------- один герой крупно (проверка) ----------------
function closeup(t,who){const c=G2,ch=CHS[who]||CHS.lesha,S=1500/ch.top_y,oy=1720;CAM={S,ox:W/2+.1*S,oy,cx:0};setCam();
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#252a35');g.addColorStop(1,'#151820');c.fillStyle=g;c.fillRect(0,0,W,H);c.fillStyle='#10131a';c.fillRect(0,oy,W,H-oy);
  const br=t*TAU/3.4,sw=Math.sin(t*TAU/4);
  const P={hx:.04*sw,tl:1.5,hinge:.5,look:1.5*Math.sin(t*TAU/5),br,fn:[.14*ch.lk,ch.AH],ff:[-.12*ch.lk,ch.AH+FAR.gy],df:.03*Math.max(0,sw),dn:.03*Math.max(0,-sw),
    an:{a1:3+.9*Math.sin(br),e:11},af:{a1:-4+.9*Math.sin(br+.6),e:13}};
  const R=build(ch,P);shadowOf(R,.8);drawPerson(R,{blink:blinkAt(t,[1.2])});
  txt(c,ch.nm,540,oy+80,{font:'700 40px Man',fill:'rgba(240,240,245,.92)'});}

// ---------------- головы, шеи, плечи крупно — все четверо ----------------
function heads(t){const c=G2;c.fillStyle='#1f2430';c.fillRect(0,0,W,H);
  const WHO=Q.get('who')?Q.get('who').split(','):['max','boss','misha','vadim'],RW=Math.max(2,Math.ceil(WHO.length/2)),CH=1920/RW,SK=CH/960;
  WHO.forEach((k,i)=>{const ch=CHS[k],S=(Q.get('hs')?+Q.get('hs'):520)*SK,cx=270+(i%2)*540,cy=CH/2+Math.floor(i/2)*CH;
    c.save();c.beginPath();c.rect(cx-270,cy-CH/2,540,CH);c.clip();
    const P={hx:0,tl:1.5,hinge:.5,look:0,br:t*TAU/3.4,fn:[.14*ch.lk,ch.AH],ff:[-.12*ch.lk,ch.AH+FAR.gy],an:{a1:3,e:11},af:{a1:-4,e:13}};
    const R=build(ch,P);const hy=R.JA[1]-.35,hx=R.JA[0]-.18;CAM={S,ox:cx-hx*S,oy:cy+hy*S+40*SK,cx:0};setCam();drawPerson(R,{});c.restore();
    txt(c,ch.nm,cx,cy+CH/2-50*SK,{font:`700 ${Math.round(34*Math.max(.75,SK))}px Man`,fill:'rgba(240,240,245,.85)'});});}

// ---------------- 8 поз сбоку, светлый фон, одинаковый масштаб (по суставам манекена) ----------------
function tableLegs(x0,x1,one){for(const x of(one?[x0+.18]:[x0+.18,x1-.18]))D.fill([[x-.07,DESK.top-.15,1],[x+.07,DESK.top-.15,1],[x+.07,0,1],[x-.07,0,1]],WOOD.panel[1]);}
function tableTop(x0,x1){D.fill([[x0,DESK.top,1],[x1,DESK.top,1],[x1,DESK.top-.15,1],[x0,DESK.top-.15,1]],WOOD.top[0]);D.fill([[x0,DESK.top-.1,1],[x1,DESK.top-.1,1],[x1,DESK.top-.15,1],[x0,DESK.top-.15,1]],WOOD.face);
  D.line([[x0,DESK.top-.005],[x1,DESK.top-.005]],.012,WOOD.edge);}
function onThighP(ch,L,f,w){const d=V.nrm(V.sub(L.K,L.H));let n=[-d[1],d[0]];if(n[1]<0)n=V.mul(n,-1);
  const p=V.add(V.lerp(L.H,L.K,f),V.mul(n,w+.07*ch.hk));return{T:V.sub(p,V.mul(d,.02)),dir:Math.atan2(d[1],d[0])/DG-6};}
function poseP(i,ch){const AH=ch.AH,gy=FAR.gy,L=ch.AU+ch.AF;
  switch(i){
  case 0:return{P:{hx:0,tl:1.5,hinge:.5,look:0,fn:[.14,AH],ff:[-.12,AH+gy],an:{a1:-1,e:9},af:{a1:-5,e:12}}};
  case 1:return{P:{hx:.05,tl:3,hinge:.5,look:2,fn:[-.98,.3],frn:-18,ff:[.92,.55+gy],frf:35,an:{a1:-22,e:16},af:{a1:24,e:30}}};
  case 2:return{P:{hx:0,tl:4,hinge:.5,look:2,fn:[.06,AH],ff:[.38,.62+gy],frf:30,an:{a1:-2,e:14},af:{a1:4,e:18}}};
  case 3:return{P:{hx:.42,hy:3.12,tl:38,hinge:.75,look:8,fn:[-.12,AH],ff:[-.36,AH+gy],an:{},af:{}},chair:.95,cx:-.5,knees:1};
  case 4:return{P:{hx:.92,hy:2.42,tl:3,hinge:.35,look:2,fn:[.92-1.72,AH],ff:[.92-1.95,AH+gy]},chair:.97,thigh:1};
  case 5:return{P:{hx:.92,hy:2.42,tl:14,hinge:.45,look:6,fn:[.92-1.72,AH],ff:[.92-1.95,AH+gy]},chair:.97,desk:1,cx:-.55};
  case 6:return{P:{hx:.55,tl:36,hinge:.65,look:30,fn:[.55,AH],ff:[.28,AH+gy],an:{a1:3,e:11},af:{a1:-3,e:14}},lean:1,cx:-.35};
  case 7:return{P:{hx:.1,hy:2.02,tl:54,hinge:.5,look:36,fn:[-1.05,AH],ff:[1.92,.6+gy],frf:62,af:{}},pick:1,cx:-.1};}}
function poses(t){const c=G2,i=Math.floor(t)%8,ch=CHS.max;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#dcdde0');g.addColorStop(1,'#cfd0d4');c.fillStyle=g;c.fillRect(0,0,W,H);
  const S=188,oy=1690,q=poseP(i,ch),P=q.P;P.br=0;P.an=P.an||{};P.af=P.af||{};
  CAM={S,ox:W/2-(P.hx-.2+(q.cx||0))*S,oy,cx:0};setCam();
  c.fillStyle='#c3c4c8';c.fillRect(0,oy,W,H-oy);c.fillStyle='rgba(0,0,0,.12)';c.fillRect(0,oy-2,W,3);
  let before=null;
  if(q.thigh){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const n=onThighP(ch,R0.LN,.5,ch.legW[0][1][1]*.95),f=onThighP(ch,R0.LF,.56,ch.legW[0][1][1]*.95);
    P.an={w:1,k:1,T:n.T,dir:n.dir};P.af={w:1,k:1,T:V.add(f.T,[-.05,.04]),dir:f.dir};}
  if(q.desk){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const Ye=DESK.top+.17;
    const TN=onDesk(ch,R0.SN,Ye-.02,4),TF=onDesk(ch,R0.SF,Ye+.1,6);P.an={w:1,k:1,T:TN,dir:182};P.af={w:1,k:1,T:TF,dir:184};
    const eb=R0.SN[0]-Math.sqrt(Math.max(.01,ch.AU*ch.AU-(R0.SN[1]-Ye+.02)**2)),x1=eb+.3;q.tx=[x1-2.15,x1];}
  if(q.lean){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const S0=R0.SN,Y=DESK.top+.09,L=(ch.AU+ch.AF)*.985,dy=S0[1]-Y;
    const T=[S0[0]-Math.sqrt(Math.max(.01,L*L-dy*dy)),Y];P.an={w:1,k:1,T,dir:178,e:4};
    const S1=R0.SF,dy1=S1[1]-(Y+.1),T1=[S1[0]-Math.sqrt(Math.max(.01,(L*.97)**2-dy1*dy1)),Y+.1];P.af={w:1,k:1,T:T1,dir:182,e:6};   // вторая рука тоже на столе
    q.tx=[Math.min(T[0],T1[0])-1.6,Math.max(T[0],T1[0])+.45];}
  if(q.knees){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const n=onThighP(ch,R0.LN,.88,ch.legW[0][1][1]*.95),f=onThighP(ch,R0.LF,.88,ch.legW[0][1][1]*.95);
    P.an={w:1,k:1,T:n.T,dir:n.dir};P.af={w:1,k:1,T:V.add(f.T,[-.04,.03]),dir:f.dir};}   // садится: руки на коленях
  if(q.pick){const R0=build(ch,Object.assign({},P,{an:{},af:{}}));const T=[R0.LN.A[0]-.95,.2];P.an={w:1,k:0,T,dir:250,e:18};P.af={w:1,k:1,T:[R0.LN.A[0]-.35,.24],dir:185,e:14};q.bill=[T[0]-.1,.02];}
  if(q.chair)chairO(P.hx+q.chair-.92+.05);
  if(q.tx){tableLegs(q.tx[0],q.tx[1],q.desk);before=()=>tableTop(q.tx[0],q.tx[1]);}
  if(q.bill){const[x,y]=q.bill;D.fill([[x-.42,y,1],[x+.42,y,1],[x+.36,y+.06,1],[x-.46,y+.05,1]],'#7f9c6c');}
  const R=build(ch,P);shadowOf(R,.7);drawPerson(R,{beforeArm:before});
  txt(c,String(i+1),120,190,{font:'700 120px Man',fill:'#2b2f38'});
  return R;}

// ---------------- лист кистей ----------------
function handSheet(){const c=G2;c.fillStyle='#1b202b';c.fillRect(0,0,W,H);
  const items=[['висит',{k:0},'max'],['поворачивается',{k:.5},'max'],['лежит на столе',{k:1},'max'],['барабанит',{k:1,lift:[0,.03,.045,.022]},'max'],
    ['Юля · висит',{k:0},'yulia'],['Лёша · висит',{k:0},'lesha']];
  items.forEach(([nm,o,who],i)=>{const cx=270+(i%2)*540,cy=400+Math.floor(i/2)*580,S=400;CAM={ox:cx,oy:cy,S,cx:0};setCam();
    const ch=CHS[who],pl=pal(ch),k=o.k,ang=mix(-90,-180,ss(0,1,k))*DG,d=[Math.cos(ang),Math.sin(ang)];
    const W0=k>.9?[.4,0]:[-.4*d[0],-.4*d[1]+.05];
    if(k>.9)D.fill([[-.75,-.065*ch.hk,1],[.6,-.065*ch.hk,1],[.6,-.32,1],[-.75,-.32,1]],WOOD.top[0]);
    const fo=k>.9?V.nrm([.75,.66]):V.mul(d,-1),n=V.perp(fo),we=ch.armW[2][2][1];
    const w1=V.add(W0,V.mul(fo,ch.cuff==='shirt'?.05:-.03)),w2=V.add(W0,V.mul(fo,.36));
    drawHand({W:V.add(W0,V.mul(fo,-.02)),d,k,s:ch.hk,lift:o.lift},pl.skin,false);
    D.cel([[...V.add(w1,V.mul(n,we)),1],[...V.add(w2,V.mul(n,we*1.12)),1],[...V.add(w2,V.mul(n,-we*1.12)),1],[...V.add(w1,V.mul(n,-we)),1]],ch.top==='suit'?pl.suit:pl.top,.02,.01);
    if(ch.cuff==='shirt'){const w0=V.add(W0,V.mul(fo,-.02));D.fill([[...V.add(w0,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,we*.94)),1],[...V.add(w1,V.mul(n,-we*.94)),1],[...V.add(w0,V.mul(n,-we*.94)),1]],pl.shirt[0]);}
    txt(c,nm,cx,cy+235,{font:'600 30px Man',fill:'rgba(240,240,245,.85)'});});
  txt(c,'Кисть: один силуэт, пальцы согнуты',540,90,{font:'700 40px Man',fill:'#ffd23f'});}

__FILM__
__V12__
// ---------------- кадр ----------------
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','700 40px Osw','700 40px Play','italic 700 40px Play','700 120px Man','600 30px Man','700 40px Man','600 22px Man','600 28px Man','500 24px Man','800 64px Man','700 96px Cav','700 54px JBM'];
CLIP.init=async()=>{await loadDuh();mkCity();};
window.D10={CHS,build,handGeo};
CLIP.draw=(c,t)=>{G2=c;D.setG(c);D.mode('cel');
  if(STY==='film')return film(t);
  if(STY==='v12')return v12(t);
  if(STY==='v13')return v13(t);
  if(STY==='hands')return handSheet();
  if(STY==='line'){lineup(t);vig(c,.3);grain(c,Math.floor(t*30),.03);return;}
  if(STY==='cl'){closeup(t,Q.get('who'));vig(c,.3);return;}
  if(STY==='heads')return heads(t);
  if(STY==='poses')return poses(t);
  let R;if(t<SH[1])R=shotA(t);else if(t<SH[2])R=shotSit(t-SH[1],'max');else R=shotSit(t-SH[2],'boss');
  if(STY==='rig'){c.save();reset(c);c.fillStyle='rgba(8,10,16,.55)';c.fillRect(0,0,W,H);c.restore();drawRig(R);}
  vig(c,.42);grain(c,Math.floor(t*30),.035);};
})();
