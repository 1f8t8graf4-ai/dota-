// «Духless» — проба 28.11: люди в стиле «гаврика» (плоская заливка, контур, тень одним пятном), но в пропорциях и свете сцены.
// Вип клуба как в фильме: серебристые стёганые стены, круглая лампа, белый диван, стеклянный стол. Миша (лысый, белая рубашка) и Вадим (светлый зачёс, голубая рубашка, галстук).
// Кадр: node render.mjs gv11 vipA|vipB|figA|figB <папка> shots 1   (A — ближе к гаврику: толще контур, плоско; B — тоньше контур, мягче свет)
const GV11={};
CLIP.draw=(c,t)=>{const k=Q.get('style')||'vipB',f=GV11[k.slice(0,-1)];if(f)f(c,t,{flat:k.endsWith('A')});};

// ---------- путь из команд: ['M',x,y,'C',…,'Q',…,'L',…,'Z']
function gPath(c,a,ox=0,oy=0){for(let i=0;i<a.length;){const k=a[i++];
  if(k==='M'){c.moveTo(a[i]+ox,a[i+1]+oy);i+=2;}else if(k==='L'){c.lineTo(a[i]+ox,a[i+1]+oy);i+=2;}
  else if(k==='Q'){c.quadraticCurveTo(a[i]+ox,a[i+1]+oy,a[i+2]+ox,a[i+3]+oy);i+=4;}
  else if(k==='C'){c.bezierCurveTo(a[i]+ox,a[i+1]+oy,a[i+2]+ox,a[i+3]+oy,a[i+4]+ox,a[i+5]+oy);i+=6;}
  else if(k==='Z')c.closePath();}}
function gP(c,a){c.beginPath();gPath(c,a);}
const gMir=a=>a.map((v,i,arr)=>{let j=i,k=0;while(j>=0&&typeof arr[j]!=='string'){j--;k++;}return(typeof v==='number'&&k%2===1)?-v:v;});
// заливка + контур (толщина контура — в пикселях экрана)
function gInk(c,S,fill,w=1){if(fill){c.fillStyle=fill;c.fill();}if(w>0){c.lineWidth=w*S.lw/S.s;c.strokeStyle=S.ol;c.lineJoin='round';c.lineCap='round';c.stroke();}}
function gLine(c,S,a,w=1,col){gP(c,a);c.lineWidth=w*S.lw/S.s;c.strokeStyle=col||S.ol;c.lineJoin='round';c.lineCap='round';c.stroke();}
function gIn(c,shape,fn){c.save();gP(c,shape);c.clip();fn();c.restore();}
// светлый край: полоса = форма минус та же форма, сдвинутая от света (ширина = сдвиг)
function gRim(c,S,shape,col,dx,dy,wid,a=1){gIn(c,shape,()=>{c.beginPath();gPath(c,shape);gPath(c,shape,dx,dy);c.globalAlpha=a;c.fillStyle=col;c.fill('evenodd');});}
// мягкий свет поверх (вариант B)
function gSoft(c,S,shape,x0,y0,x1,y1,stops){if(S.flat)return;gIn(c,shape,()=>{c.fillStyle=LG(c,x0,y0,x1,y1,stops);c.fillRect(-300,-300,600,600);});}

// ---------- рука/рукав: гладкая трубка по точкам, ширины по точкам; тень — полоса со стороны side (+1 левая кромка по ходу, -1 правая)
function gTube(c,S,pts,ws,col,o={}){const n=pts.length,Lp=[],Rp=[];
  for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,nx=-dy/d,ny=dx/d,w=ws[i]/2;
    Lp.push([pts[i][0]+nx*w,pts[i][1]+ny*w]);Rp.push([pts[i][0]-nx*w,pts[i][1]-ny*w]);}
  const sh=['M',Lp[0][0],Lp[0][1]];
  for(let i=1;i<n-1;i++)sh.push('Q',Lp[i][0],Lp[i][1],(Lp[i][0]+Lp[i+1][0])/2,(Lp[i][1]+Lp[i+1][1])/2);
  sh.push('L',Lp[n-1][0],Lp[n-1][1]);
  const e=pts[n-1],a=pts[n-2],ddx=e[0]-a[0],ddy=e[1]-a[1],dd=Math.hypot(ddx,ddy)||1,r=ws[n-1]/2;
  if(o.cap!==false)sh.push('Q',e[0]+ddx/dd*r*1.25,e[1]+ddy/dd*r*1.25,Rp[n-1][0],Rp[n-1][1]);else sh.push('L',Rp[n-1][0],Rp[n-1][1]);
  for(let i=n-2;i>0;i--)sh.push('Q',Rp[i][0],Rp[i][1],(Rp[i][0]+Rp[i-1][0])/2,(Rp[i][1]+Rp[i-1][1])/2);
  if(o.cap0){const b0=pts[1],a0=pts[0],ex0=a0[0]-b0[0],ey0=a0[1]-b0[1],d0=Math.hypot(ex0,ey0)||1,r0=ws[0]/2;sh.push('L',Rp[0][0],Rp[0][1],'Q',a0[0]+ex0/d0*r0*1.3,a0[1]+ey0/d0*r0*1.3,Lp[0][0],Lp[0][1],'Z');}
  else sh.push('L',Rp[0][0],Rp[0][1],'Z');
  gP(c,sh);if(col){if(o.cast){c.save();c.shadowColor='rgba(6,20,34,.55)';c.shadowBlur=18;c.shadowOffsetY=14;c.fillStyle=col;c.fill();c.restore();}c.fillStyle=col;c.fill();}
  if(o.shade){const E=o.side>0?Lp:Rp,k=o.k??.42,inner=pts.map((p,i)=>[lp(p[0],E[i][0],1-2*k),lp(p[1],E[i][1],1-2*k)]);
    gIn(c,sh,()=>{c.fillStyle=o.shade;c.beginPath();c.moveTo(E[0][0]+(E[0][0]-inner[0][0])*3,E[0][1]+(E[0][1]-inner[0][1])*3);E.forEach(q=>c.lineTo(q[0],q[1]));
      const m=E.length-1;c.lineTo(E[m][0]+(E[m][0]-inner[m][0])*3,E[m][1]+(E[m][1]-inner[m][1])*3);for(let i=m;i>=0;i--)c.lineTo(inner[i][0],inner[i][1]);c.closePath();c.fill();});}
  if(o.rim)gRim(c,S,sh,o.rim[0],o.rim[1],o.rim[2],0,o.rim[3]??.9);
  gP(c,sh);gInk(c,S,null,o.w??1);return sh;}

// ---------- кисть сверху (тыльная сторона), пальцы вдоль +x; L — длина, Wd — ширина
function gHand(c,S,x,y,ang,L,Wd,col,sh,o={}){c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  const pl=L*.46,fl=L*(.54-.18*(o.curl||0)),w=Wd/2;
  const thumb=['M',pl*.1,w*.5,'C',pl*.45,w*1.25,pl*.85,w*1.45,pl*1.08,w*1.18,'C',pl*1.2,w*1.02,pl*1.1,w*.78,pl*.86,w*.66,'C',pl*.6,w*.56,pl*.35,w*.36,pl*.2,w*.18,'Z'];
  gP(c,thumb);gInk(c,S,sh);
  const fingers=[[-w*.78,-w*.36,.9],[-w*.34,w*.06,1],[w*.08,w*.46,.96],[w*.5,w*.86,.8]];
  fingers.forEach(([y0,y1,k])=>{const f=['M',pl*.92,y0+.15,'L',pl+fl*k*.92,y0+.12,'C',pl+fl*k*1.04,y0+.1,pl+fl*k*1.08,(y0+y1)/2,pl+fl*k*1.06,(y0+y1)/2,'C',pl+fl*k*1.08,(y0+y1)/2,pl+fl*k*1.04,y1-.1,pl+fl*k*.92,y1-.12,'L',pl*.92,y1-.15,'Z'];
    gP(c,f);gInk(c,S,col,.8);});
  const back=['M',0,-w*.78,'C',pl*.4,-w*.96,pl*.86,-w*1.02,pl*1.02,-w*.86,'L',pl*1.06,w*.88,'C',pl*.8,w*1.02,pl*.35,w*.94,0,w*.74,'Z'];
  if(o.cast){gP(c,back);c.save();c.shadowColor='rgba(6,20,34,.5)';c.shadowBlur=16;c.shadowOffsetY=12;c.fillStyle=col;c.fill();c.restore();}
  gP(c,back);gInk(c,S,col);gIn(c,back,()=>{c.fillStyle=sh;c.fillRect(-5,w*.3,L*2,w*2);});gP(c,back);gInk(c,S,null);
  gLine(c,S,['M',pl*.88,-w*.62,'Q',pl*.98,0,pl*.88,w*.62],.4,rgba(S.ol,.45));
  c.restore();}
// кулак вокруг ножки бокала (вид спереди): костяшки сверху вниз, большой палец обхватывает сверху
function gFist(c,S,x,y,sz,col,sh,o={}){c.save();c.translate(x,y);if(o.flip)c.scale(-1,1);const w=sz*.56,h=sz*.7;
  const body=['M',-w*.55,-h*.48,'C',-w*.2,-h*.62,w*.45,-h*.6,w*.62,-h*.4,'L',w*.66,h*.38,'C',w*.5,h*.6,-w*.2,h*.62,-w*.52,h*.46,'C',-w*.7,h*.2,-w*.72,-h*.2,-w*.55,-h*.48,'Z'];
  gP(c,body);gInk(c,S,col);gIn(c,body,()=>{c.fillStyle=sh;c.fillRect(w*.15,-h,w,h*2);});gP(c,body);gInk(c,S,null);
  for(let k=1;k<4;k++){const yy=-h*.48+k*h*.94/4;gLine(c,S,['M',-w*.55,yy,'Q',w*.05,yy+h*.06,w*.6,yy-h*.02],.55,rgba(S.ol,.8));}
  const th=['M',-w*.62,-h*.3,'C',-w*.5,-h*.82,w*.1,-h*.9,w*.42,-h*.66,'C',w*.5,-h*.56,w*.4,-h*.44,w*.25,-h*.46,'C',-w*.05,-h*.5,-w*.3,-h*.42,-w*.62,-h*.3,'Z'];
  gP(c,th);gInk(c,S,col,.9);c.restore();}

// ---------- глаз в стиле «гаврика»: тяжёлое верхнее веко толстой линией, зрачок под ним, мешок снизу
function gEye(c,S,ex,y,o){const w=o.w||1.7,op=['M',ex-w,y+.1,'C',ex-w*.5,y-o.open,ex+w*.55,y-o.open*1.05,ex+w,y,'C',ex+w*.5,y+o.low,ex-w*.5,y+o.low,ex-w,y+.1,'Z'];
  gP(c,op);c.fillStyle='#f1ece6';c.fill();
  gIn(c,op,()=>{c.fillStyle=o.iris||'#3a2a24';c.beginPath();c.arc(ex+(o.look||0),y+.05,.8,0,TAU);c.fill();c.fillStyle='#100c10';c.beginPath();c.arc(ex+(o.look||0),y+.05,.38,0,TAU);c.fill();
    c.fillStyle='#fff';c.beginPath();c.arc(ex+(o.look||0)+.28,y-.2,.17,0,TAU);c.fill();
    if(o.lid){c.fillStyle=o.lidC;c.fillRect(ex-w-1,y-3,2*w+2,3-o.lid);}});
  gLine(c,S,['M',ex-w-.2,y+.15,'C',ex-w*.5,y-o.open-.15,ex+w*.55,y-o.open*1.05-.15,ex+w+.15,y-.05],1.35);
  gLine(c,S,['M',ex-w*.75,y+o.low*.75,'C',ex-w*.25,y+o.low*1.05,ex+w*.3,y+o.low*1.05,ex+w*.8,y+o.low*.7],.42,rgba(S.ol,.7));
  if(o.bag){c.fillStyle=o.bag;gP(c,['M',ex-w*.9,y+o.low*.9,'C',ex-w*.3,y+o.low*2.2,ex+w*.5,y+o.low*2.2,ex+w*.95,y+o.low*.8,'C',ex+w*.4,y+o.low*1.45,ex-w*.3,y+o.low*1.45,ex-w*.9,y+o.low*.9,'Z']);c.fill();}}

// ---------- Миша: лысый, широкий, смеётся. Начало координат — низ подбородка, см, y вниз.
function gvMishaBody(c,S,P){const L=P.L,sk=L.sk,ss=L.skS,rim=L.rim,shirt='#e4e8ee',shirtS='#9aa4b8',ol=S.ol,dx=(P.tr||0)*3.2,ty=P.ty;
  const body=['M',-6.6,4.6,'C',-11.4,6.2,-17.8,7.2,-21.8,9.8,'C',-25,12,-25.8,16.4,-26,22,'C',-26.2,ty-8,-26.4,ty-2,-25.8,ty+3,'L',25.8,ty+3,'C',26.4,ty-2,26.2,ty-8,26,22,'C',25.8,16.4,25,12,21.8,9.8,'C',17.8,7.2,11.4,6.2,6.6,4.6,'Z'];
  gP(c,body);gInk(c,S,shirt);
  gIn(c,body,()=>{c.fillStyle=shirtS;gP(c,['M',6.2,4.4,'L',30,8,'L',30,ty+6,'L',19,ty+6,'C',19.6,ty-6,18.4,26,15.4,18,'C',13,12,10,8,6.2,4.4,'Z']);c.fill();
    c.fillStyle=rgba(shirtS,.7);gP(c,['M',-30,12,'C',-25,16,-23.4,22,-23.2,ty+6,'L',-30,ty+6,'Z']);c.fill();
    c.fillStyle=rgba(shirtS,.55);gP(c,['M',-18.4,19,'C',-17.6,26,-17.2,ty-6,-17.6,ty+6,'L',-14.4,ty+6,'C',-14.6,ty-8,-15.4,26,-18.4,19,'Z']);c.fill();});
  gSoft(c,S,body,0,0,0,ty,[[0,'rgba(255,255,255,0)'],[1,'rgba(30,40,70,.3)']]);
  gRim(c,S,body,rim,-1,.6,0,.85);
  // где рука отделяется от тела, складки
  [-1,1].forEach(k=>{gLine(c,S,['M',k*18.6,18.4,'C',k*18,26,k*17.8,ty-6,k*18.4,ty+2],.75);gLine(c,S,['M',k*22.4,ty-7,'Q',k*24,ty-5.4,k*25.6,ty-6.2],.42,rgba(ol,.45));});
  gLine(c,S,['M',-4,34,'Q',-1,40,-3,ty],.45,rgba(ol,.35));
  gLine(c,S,['M',.4,17,'L',.6,ty+3],.45,rgba(ol,.4));[24,32,40].forEach(y=>{if(y<ty){c.fillStyle='#cfd6df';c.beginPath();c.arc(1.7,y,.5,0,TAU);c.fill();}});
  gP(c,body);gInk(c,S,null);
  const neck=['M',-6,-2.6,'C',-6.4,1.4,-7,3.8,-7.6,6.2,'L',0,17.4,'L',7.6,6.2,'C',7,3.8,6.4,1.4,6,-2.6,'Z'];
  gP(c,neck);gInk(c,S,sk,.8);gIn(c,neck,()=>{c.fillStyle=ss;gP(c,['M',-8,-3,'L',8,-3,'L',8,3.4,'C',3,5.8,-3,5.8,-8,3.4,'Z']);c.fill();gP(c,['M',2.6,5.6,'L',8,5.6,'L',8,20,'L',1,20,'Z']);c.fill();});
  gP(c,neck);gInk(c,S,null,.8);
  const colL=['M',-7.8,4.4,'L',-2.6,15.8,'L',-.6,11.4,'L',-5.6,3,'Z'];gP(c,colL);gInk(c,S,'#f7f8fa');gP(c,gMir(colL));gInk(c,S,shirtS);
  // голова
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  const ear=['M',8.3,-14.6,'C',11,-16,11.6,-11.2,10.6,-9,'C',9.9,-7.3,9,-7.1,8.3,-7.7,'Z'],earIn=['M',9.1,-13,'C',10.2,-13,10.2,-10.4,9.4,-9.8];
  gP(c,ear);gInk(c,S,ss);gLine(c,S,earIn,.45,rgba(ol,.55));
  gP(c,gMir(ear));gInk(c,S,sk);gLine(c,S,gMir(earIn),.45,rgba(ol,.55));
  const head=['M',0,0,'C',1.9,.1,3.3,-.2,3.8,-.7,'C',5.4,-1.7,6.8,-2.9,7.3,-4.2,'C',8.2,-6.6,8.7,-8.8,8.8,-10.8,'C',9,-13.6,9.1,-15.8,8.9,-17.8,
    'C',8.4,-22.6,4.8,-24.9,.3,-24.8,'C',-4.3,-24.9,-8.2,-22.6,-8.6,-17.8,'C',-8.8,-15.8,-8.7,-13.6,-8.5,-10.8,'C',-8.4,-8.8,-7.8,-6.6,-6.9,-4.2,'C',-6.4,-2.9,-5.1,-1.7,-3.6,-.7,'C',-3.1,-.2,-1.7,.1,0,0,'Z'];
  gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{c.fillStyle=ss;gP(c,['M',10,-26,'L',3.4+dx*.4,-26,'L',4.5+dx*.5,-19,'L',5.6+dx*.4,-13.4,'L',5.2+dx*.3,-8,'L',3.8,-3.4,'L',1.6,.6,'L',10,.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.55);gP(c,['M',-1.4+dx,-12.6,'L',.2+dx,-13.2,'L',-.3+dx,-7.2,'L',-1.8+dx,-6.8,'Z']);c.fill();
    c.fillStyle=rgba('#fff8f0',S.flat?.8:.6);gP(c,['M',-2,-23.6,'C',2.4,-24,5.6,-22.4,7,-19.6,'C',5,-21,2.1,-22.2,-2,-23.6,'Z']);c.fill();});
  gSoft(c,S,head,-6,-22,6,-2,[[0,'rgba(255,240,225,.16)'],[.6,'rgba(255,240,225,0)'],[1,'rgba(60,40,60,.16)']]);
  gRim(c,S,head,rim,-1.1,.6,0,.95);
  gP(c,head);gInk(c,S,null);
  c.save();c.translate(dx,0);
  const brow=['M',-6.4,-14.2,'C',-5,-15.4,-3.2,-15.8,-1.6,-15.3,'L',-1.8,-14.2,'C',-3.3,-14.6,-4.9,-14.4,-6.2,-13.4,'Z'];
  gP(c,brow);gInk(c,S,'#7d5a46',.55);gP(c,gMir(brow));gInk(c,S,'#7d5a46',.55);
  // глаза: смех — веки дугой, щёки подпирают
  [-3.7,3.7].forEach(ex=>{gEye(c,S,ex,-11.3,{open:.62,low:.5,look:.25,w:1.7,lid:.2,lidC:rgba(ss,.9),bag:rgba('#7e5a86',.6)});
    const so=ex>0?1:-1;gLine(c,S,['M',ex+so*2.15,-11.5,'L',ex+so*2.95,-11.9,'M',ex+so*2.15,-10.9,'L',ex+so*3,-10.7],.42,rgba(ol,.5));});
  gLine(c,S,['M',-2.3,-6.9,'C',-2.6,-5.5,-1.3,-5.2,-.5,-5.8],.8);gLine(c,S,['M',.6,-5.8,'C',1.4,-5.2,2.7,-5.5,2.3,-6.9],.8);
  gLine(c,S,['M',-.5,-13.2,'C',-.8,-11,-1.4,-9,-1.7,-7.4],.5,rgba(ol,.4));
  gLine(c,S,['M',-2.7,-6.2,'C',-4.2,-4.9,-4.8,-3.5,-4.6,-2.3],.6,rgba(ol,.6));gLine(c,S,['M',2.8,-6.2,'C',4.3,-4.9,4.9,-3.5,4.7,-2.2],.6,rgba(ol,.6));
  const mouth=['M',-3.4,-3.8,'C',-1.8,-4.3,1.9,-4.3,3.5,-3.8,'C',2.9,-1.6,1.4,-.9,0,-.9,'C',-1.4,-.9,-2.9,-1.6,-3.4,-3.8,'Z'];
  gP(c,mouth);c.fillStyle='#3a1a1f';c.fill();gIn(c,mouth,()=>{c.fillStyle='#f0eae0';c.fillRect(-4,-4.5,8,1.5);c.fillStyle='#b65a60';c.beginPath();c.ellipse(.1,-1.3,1.8,.7,0,0,TAU);c.fill();});
  gP(c,mouth);gInk(c,S,null,.9);gLine(c,S,['M',-1.7,.05,'C',-.6,.42,.8,.42,1.8,.05],.42,rgba(ss,1));
  c.restore();c.restore();}
// руки Миши: локти на столе, предплечья к центру, кисти одна на другой. ty — линия дальнего края стола (в координатах Миши)
function gvMishaArms(c,S,P){const L=P.L,ty=P.ty,sh='#e4e8ee',shS='#9aa4b8';
  gTube(c,S,[[-22.4,ty+.6],[-15.8,ty+6.6],[-7.6,ty+11.2]],[10.6,9.2,7.6],sh,{shade:rgba(shS,.85),side:-1,k:.32,cap0:true,cast:1});
  gHand(c,S,-8.4,ty+11.1,.1,15.5,8,L.sk,L.skS,{curl:.15,cast:1});
  gTube(c,S,[[22.4,ty+.6],[15.6,ty+6],[7.4,ty+9.8]],[10.6,9.2,7.6],sh,{shade:shS,side:1,k:.42,cap0:true,cast:1});
  gHand(c,S,7.9,ty+9.6,Math.PI-.16,15,7.8,L.sk,L.skS,{curl:.3,flip:true});}

// ---------- Вадим: светлый зачёс назад, круглое лицо, ухмылка; голубая рубашка, тёмный галстук, тёмный пиджак
function gvVadimBody(c,S,P){const L=P.L,sk=L.sk,ss=L.skS,rim=L.rim,rim2=L.rim2||rim,jk='#222a3c',jkS='#131824',sh='#a9c5e8',shS='#7c95ba',ol=S.ol,hair='#b99462',hairS='#8b6a43',hairH='#e6c994',dx=(P.tr||0)*3,ty=P.ty;
  const body=['M',-6.4,4.8,'C',-11.2,6.4,-17.4,7.4,-21.2,10,'C',-24.4,12.2,-25.2,16.6,-25.4,22.2,'C',-25.6,ty-8,-25.8,ty-2,-25.2,ty+3,'L',25.2,ty+3,'C',25.8,ty-2,25.6,ty-8,25.4,22.2,'C',25.2,16.6,24.4,12.2,21.2,10,'C',17.4,7.4,11.2,6.4,6.4,4.8,'Z'];
  gP(c,body);gInk(c,S,jk);gIn(c,body,()=>{c.fillStyle=jkS;gP(c,['M',5,4,'L',30,8,'L',30,ty+6,'L',18.6,ty+6,'C',19,ty-6,18,26,14.8,18,'C',12.4,12,9.4,8,5,4,'Z']);c.fill();});
  gRim(c,S,body,rim,1,.6,0,.7);gRim(c,S,body,rim2,-1.1,.5,0,.85);gP(c,body);gInk(c,S,null);
  [-1,1].forEach(k=>gLine(c,S,['M',k*18,18.6,'C',k*17.4,26,k*17.2,ty-6,k*17.8,ty+2],.75));
  const vee=['M',-6.6,5,'L',-.2,31,'L',6.6,5,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',1,5,'L',8,5,'L',8,32,'L',.2,32,'Z']);c.fill();});
  const tie=['M',-1.5,10.6,'L',1.7,10.6,'L',2.6,27.4,'L',.1,31,'L',-2.4,27.4,'Z'],knot=['M',-2.2,7.2,'L',2.4,7.2,'L',1.7,10.8,'L',-1.5,10.8,'Z'];
  gP(c,tie);gInk(c,S,'#2c3149',.8);gIn(c,tie,()=>{c.strokeStyle='#545b7a';c.lineWidth=.42;for(let k=-6;k<16;k++){c.beginPath();c.moveTo(-4,8+k*1.7);c.lineTo(4,12+k*1.7);c.stroke();}});
  gP(c,knot);gInk(c,S,'#31374f',.8);
  const lap=['M',-6.6,5,'L',-11.6,14.2,'L',-8.6,15.8,'L',-11.2,20.6,'L',-.6,30.6,'Z'];gP(c,lap);gInk(c,S,jk,.85);gP(c,gMir(lap));gInk(c,S,jkS,.85);
  const col=['M',-6.2,4,'L',-3.6,9.8,'L',-.4,6.8,'L',-4.6,2.4,'Z'];gP(c,col);gInk(c,S,sh,.8);gP(c,gMir(col));gInk(c,S,shS,.8);
  const neck=['M',-5.4,-2.8,'C',-5.6,0,-5.8,2.4,-6,4.2,'C',-3,5.6,3,5.6,6,4.2,'C',5.8,2.4,5.6,0,5.4,-2.8,'Z'];gP(c,neck);gInk(c,S,ss,.8);
  // голова
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  const ear=['M',8.1,-14.2,'C',10.6,-15.4,11.1,-11.2,10.3,-9.2,'C',9.7,-7.7,8.9,-7.5,8.2,-8,'Z'];gP(c,ear);gInk(c,S,ss);gP(c,gMir(ear));gInk(c,S,sk);
  const head=['M',0,0,'C',2.6,0,4.2,-.6,5.1,-1.5,'C',6.7,-2.9,8,-4.6,8.5,-6.8,'C',9,-8.8,8.9,-11,8.8,-12.8,'C',8.8,-15.4,8.6,-17.4,8.2,-18.8,
    'C',7.4,-22.6,4.3,-24.2,0,-24.2,'C',-4.3,-24.2,-7.4,-22.6,-8.2,-18.8,'C',-8.6,-17.4,-8.8,-15.4,-8.8,-12.8,'C',-8.9,-11,-9,-8.8,-8.5,-6.8,'C',-8,-4.6,-6.7,-2.9,-5.1,-1.5,'C',-4.2,-.6,-2.6,0,0,0,'Z'];
  gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{c.fillStyle=ss;gP(c,['M',10,-26,'L',3.7+dx*.4,-26,'L',4.7+dx*.4,-18,'L',5.5+dx*.3,-12,'L',5,-6.5,'L',3.1,-2,'L',.8,.6,'L',10,.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.6);gP(c,['M',-1.3+dx,-12,'L',.1+dx,-12.6,'L',-.3+dx,-7,'L',-1.6+dx,-6.7,'Z']);c.fill();
    c.fillStyle=rgba(ss,.45);gP(c,['M',-6.4,-2.8,'C',-3,-1.2,3,-1.2,6.4,-2.8,'L',6.4,1,'L',-6.4,1,'Z']);c.fill();});
  gSoft(c,S,head,-6,-20,6,-2,[[0,'rgba(255,240,225,.14)'],[.6,'rgba(255,240,225,0)'],[1,'rgba(60,40,60,.14)']]);
  gRim(c,S,head,rim,1.1,.5,0,.9);gRim(c,S,head,rim2,-.9,.4,0,.85);
  gP(c,head);gInk(c,S,null);
  // волосы: зачёс назад, объём спереди, залысины, пробор слева
  const hairP=['M',-8.9,-12.4,'C',-9.4,-15.8,-9.2,-20.4,-7,-23.2,'C',-5,-26,-1.6,-27.4,2.2,-27.2,'C',6,-27,9,-25,9.6,-21.4,'C',10,-18.6,9.6,-15.2,9,-12.4,
    'C',8.6,-14.6,8.2,-16.4,7.4,-17.6,'C',6.4,-18.8,5.2,-19,4.4,-18.6,'C',3.2,-19.8,1.2,-20.4,-.8,-20.2,'C',-2.8,-20,-4.4,-19.4,-5.4,-18.4,'C',-6.6,-17.6,-7.6,-16,-8.1,-13.6,'Z'];
  gP(c,hairP);c.fillStyle=hair;c.fill();
  gIn(c,hairP,()=>{c.fillStyle=hairS;gP(c,['M',4,-30,'L',12,-30,'L',12,-10,'L',8,-12,'C',8.6,-18,7.6,-23,4,-26,'Z']);c.fill();
    c.fillStyle=rgba(hairS,.8);gP(c,['M',-10,-16,'C',-8.4,-17.2,-7.2,-18.4,-6.6,-19.6,'L',-10,-21,'Z']);c.fill();
    c.strokeStyle=hairH;c.lineCap='round';c.lineWidth=.85;gP(c,['M',-5.8,-21.6,'C',-2.8,-25,2.8,-25.8,6.6,-23.6]);c.stroke();c.lineWidth=.55;gP(c,['M',-3.4,-20.2,'C',-.4,-22.8,3.2,-23,6,-21.4]);c.stroke();
    c.strokeStyle=rgba(ol,.4);c.lineWidth=.32;gP(c,['M',-6.6,-19.8,'C',-5,-23.6,-1.2,-25.6,2.4,-25.8]);c.stroke();gP(c,['M',-.2,-20.2,'C',1.8,-22.2,4.6,-22.8,7.2,-21.6]);c.stroke();});
  gRim(c,S,hairP,rim,1,.7,0,.9);gP(c,hairP);gInk(c,S,null);
  c.save();c.translate(dx,0);
  const browL=['M',-6.2,-14.6,'C',-4.9,-15.4,-3.3,-15.6,-1.8,-15.2,'L',-1.9,-14.4,'C',-3.3,-14.8,-4.8,-14.6,-6,-14,'Z'],browR=['M',1.8,-15.6,'C',3.3,-16.4,4.9,-16.2,6.2,-15.3,'L',6,-14.6,'C',4.8,-15.3,3.3,-15.5,1.9,-14.9,'Z'];
  gP(c,browL);gInk(c,S,'#a07c4c',.5);gP(c,browR);gInk(c,S,'#a07c4c',.5);
  [-3.6,3.6].forEach(ex=>gEye(c,S,ex,-11.7,{open:.7,low:.72,look:-.12,w:1.7,iris:'#3c5064',lid:.42,lidC:rgba(ss,.95),bag:rgba('#7e5a86',.62)}));
  gLine(c,S,['M',-1.9,-6.9,'C',-2.2,-5.6,-1.1,-5.4,-.5,-5.9],.75);gLine(c,S,['M',.6,-5.9,'C',1.2,-5.4,2.2,-5.6,1.9,-6.9],.75);
  gLine(c,S,['M',-2.6,-3.3,'C',-1.1,-3,.9,-3.2,2.6,-4.1],.9);gLine(c,S,['M',2.6,-4.1,'C',2.9,-4.3,3.1,-4.2,3.2,-3.9],.5);
  gLine(c,S,['M',-1.6,-2.3,'C',-.5,-1.9,.7,-2,1.5,-2.4],.42,rgba(ss,1));
  gLine(c,S,['M',-3.4,1,'C',-1.6,2.1,1.6,2.1,3.4,1],.42,rgba(ss,.9));
  c.restore();c.restore();}
// правая рука Вадима с бокалом у груди (бокал рисуется снаружи — между рукой и кулаком)
function gvVadimArm(c,S,P){const L=P.L,ty=P.ty,jk='#222a3c',jkS='#131824',cuff='#a9c5e8';
  gTube(c,S,[[21.6,ty+.6],[15.8,ty+5.4],[9.6,ty+8.6]],[10.2,9,7.6],jk,{shade:jkS,side:1,k:.4,cap0:true,cast:1,rim:[L.rim2||L.rim,-.8,.4,.8]});
  gTube(c,S,[[10.6,ty+8.4],[8.4,ty+9.1]],[7,6.8],cuff,{cap:false});
  gHand(c,S,8.6,ty+9.1,Math.PI-.05,14.5,7.6,L.sk,L.skS,{curl:.45,flip:true,cast:1});
  gTube(c,S,[[-21.6,ty+1],[-17.6,ty-3.6],[-12.4,ty-8.4]],[10.2,9,7.8],jk,{shade:jkS,side:1,k:.38,cap0:true,rim:[L.rim,.8,.5,.8]});
  gTube(c,S,[[-13.2,ty-7.4],[-11.6,ty-9.4]],[7.2,7],cuff,{cap:false});}

// ---------- стена: серебристая стёжка как в фильме (подушки, швы кругами, пуговицы)
function quiltTex(w,h,R){return cache('quilt11_'+w+'_'+h+'_'+R,w,h,(x,W2,H2)=>{
  x.fillStyle=LG(x,0,0,0,H2,[[0,'#8994a2'],[.5,'#b3bdca'],[1,'#7a8492']]);x.fillRect(0,0,W2,H2);const st=R*1.36;
  for(let j=-1;j<H2/st+2;j++)for(let i=-1;i<W2/st+2;i++){const cx=i*st+(j%2?st/2:0),cy=j*st*.86;
    const g=x.createRadialGradient(cx-R*.2,cy-R*.24,R*.04,cx,cy,R*.8);g.addColorStop(0,'rgba(255,255,255,.85)');g.addColorStop(.4,'rgba(232,240,248,.28)');g.addColorStop(1,'rgba(70,80,96,0)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,R*.82,0,TAU);x.fill();}
  for(let j=-1;j<H2/st+2;j++)for(let i=-1;i<W2/st+2;i++){const cx=i*st+(j%2?st/2:0)+st/2,cy=j*st*.86+st*.43;
    x.strokeStyle='rgba(34,40,54,.6)';x.lineWidth=R*.055;x.beginPath();x.arc(cx,cy,R*.72,0,TAU);x.stroke();
    x.strokeStyle='rgba(255,255,255,.5)';x.lineWidth=R*.024;x.beginPath();x.arc(cx+R*.03,cy+R*.035,R*.72,0,TAU);x.stroke();
    x.fillStyle='rgba(24,30,40,.75)';x.beginPath();x.arc(cx,cy,R*.05,0,TAU);x.fill();}
  x.globalAlpha=.08;x.drawImage(noiseTex('pap',256,256,6,3),0,0,W2,H2);x.globalAlpha=1;});}

GV11.vip=(c,t,o={})=>{const flat=!!o.flat,S={ol:'#16121c',lw:flat?6.4:3.4,flat},ac='#ff3ea0',ac2='#46d2ff';
  const E=[0,-122,0],cam=C3(E,[0,-91,200],1330,0),TY=-66;
  const LT={sk:'#dcb6a2',skS:'#97707a',rim:'#eef8ff'},LV={sk:'#e2bca6',skS:'#9c7680',rim:'#eef8ff',rim2:'#ff8acb'};
  const MI=cam.P(-24.5,-101,124),VA=cam.P(26.5,-103,136),LPp=cam.P(2,-128,250),LP=[LPp[0],LPp[1]];
  const tyOf=p=>{const f=cam.P(0,TY,114);return(f[1]-p[1])/p[3];};
  // --- задний план (размыт): стена, лампа, диван
  blurred(c,flat?4:5,g=>{
    const wq=quiltTex(1400,1000,78);g.drawImage(wq,-160,-80,1400,1000);
    g.save();g.globalCompositeOperation='multiply';g.fillStyle=LG(g,0,0,WW,0,[[0,'#2a1e44'],[.42,'#6e7496'],[.6,'#76809e'],[1,'#1e2e50']]);g.fillRect(0,0,WW,HH);g.restore();
    g.save();g.globalCompositeOperation='screen';g.fillStyle=RG(g,-80,560,0,620,[[0,rgba(ac,.5)],[1,rgba(ac,0)]]);g.fillRect(0,0,WW,HH);g.fillStyle=RG(g,WW+90,600,0,640,[[0,rgba(ac2,.42)],[1,rgba(ac2,0)]]);g.fillRect(0,0,WW,HH);g.restore();
    g.fillStyle=LG(g,0,0,0,HH*.5,[[0,'rgba(8,8,16,.6)'],[1,'rgba(8,8,16,0)']]);g.fillRect(0,0,WW,HH);
    const R=96;g.fillStyle=RG(g,LP[0],LP[1],R*1.2,R*2.2,[[0,'rgba(30,34,46,.55)'],[1,'rgba(30,34,46,0)']]);g.fillRect(0,0,WW,HH);
    const rg=g.createRadialGradient(LP[0]-R*.3,LP[1]-R*.4,R*.4,LP[0],LP[1],R*1.6);rg.addColorStop(0,'#eef2f8');rg.addColorStop(.6,'#aeb8c6');rg.addColorStop(1,'#5a6372');g.fillStyle=rg;g.beginPath();g.arc(LP[0],LP[1],R*1.55,0,TAU);g.fill();
    g.strokeStyle='rgba(30,34,46,.55)';g.lineWidth=4;g.beginPath();g.arc(LP[0],LP[1],R*1.55,0,TAU);g.stroke();g.beginPath();g.arc(LP[0],LP[1],R*1.06,0,TAU);g.stroke();
    g.fillStyle=RG(g,LP[0],LP[1],0,R,[[0,'#ffffff'],[.75,'#fff4e2'],[1,'#ffdcae']]);g.beginPath();g.arc(LP[0],LP[1],R,0,TAU);g.fill();
    // белый кожаный диван
    const y0=cam.P(0,-104,215)[1],y1=cam.P(0,-50,200)[1];g.fillStyle=LG(g,0,y0,0,y1,[[0,'#c9d0da'],[.35,'#a6afbd'],[1,'#5e6778']]);RR(g,-60,y0,WW+120,y1-y0+400,48);g.fill();
    for(let x=-30;x<WW+60;x+=84){g.fillStyle=LG(g,x,0,x+84,0,[[0,'rgba(60,68,86,.35)'],[.18,'rgba(255,255,255,.18)'],[.85,'rgba(60,68,86,0)'],[1,'rgba(60,68,86,.3)']]);g.fillRect(x,y0+10,84,y1-y0);}
    g.fillStyle='rgba(255,255,255,.6)';g.fillRect(-60,y0+5,WW+120,4);
  });
  glowDot(c,LP[0],LP[1],380,'#ffeedd',.42);
  // --- люди (тела), Вадим дальше — первым
  const draw=(p,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},P);c.restore();};
  const PV={L:LV,tr:-.12,tilt:-.05,ty:tyOf(VA)},PM={L:LT,tr:.14,tilt:.06,ty:tyOf(MI)};
  [[VA,1],[MI,1]].forEach(([p])=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,p[0],p[1]+28*p[3],0,36*p[3],[[0,'rgba(40,46,70,.55)'],[1,'rgba(40,46,70,0)']]);c.fillRect(0,0,WW,HH);c.restore();});
  draw(VA,gvVadimBody,PV);draw(MI,gvMishaBody,PM);
  // --- стеклянный стол (матовое голубое стекло, как в фильме)
  const TC=[0,TY,70],TR=44,rim=[];for(let i=0;i<=72;i++){const a=i/72*TAU;rim.push(cam.P(TC[0]+Math.cos(a)*TR,TY,TC[2]+Math.sin(a)*TR));}
  c.save();PP(c,rim);c.clip();
  c.fillStyle='rgba(96,168,190,.86)';c.fillRect(0,0,WW,HH);c.fillStyle=LG(c,0,rim[54][1],0,HH,[[0,'rgba(20,40,60,0)'],[1,'rgba(10,24,40,.5)']]);c.fillRect(0,0,WW,HH);
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,rim[54][1],0,rim[18][1],[[0,'rgba(255,255,255,.22)'],[.5,'rgba(160,220,240,.06)'],[1,'rgba(255,255,255,.2)']]);c.fillRect(0,0,WW,HH);
  c.fillStyle=RG(c,LP[0],rim[54][1]+40,0,320,[[0,'rgba(255,250,240,.35)'],[1,'rgba(255,250,240,0)']]);c.fillRect(0,0,WW,HH);
  {const rl=cam.P(2,TY,96);c.fillStyle=RG(c,rl[0],rl[1],0,170,[[0,'rgba(255,250,240,.55)'],[.3,'rgba(255,250,240,.18)'],[1,'rgba(255,250,240,0)']]);c.save();c.translate(rl[0],rl[1]);c.scale(1.6,.42);c.translate(-rl[0],-rl[1]);c.fillRect(0,0,WW,HH);c.restore();}
  c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.moveTo(0,rim[54][1]+120);c.lineTo(WW*.55,rim[54][1]+60);c.lineTo(WW*.7,rim[54][1]+110);c.lineTo(0,rim[54][1]+260);c.closePath();c.fill();
  c.globalCompositeOperation='source-over';c.restore();
  c.strokeStyle='rgba(230,248,252,.9)';c.lineWidth=3;PP(c,rim);c.stroke();
  {const e2=[];for(let i=0;i<=36;i++){const a=i/36*Math.PI;e2.push(cam.P(TC[0]+Math.cos(a)*TR,TY+1.8,TC[2]-Math.sin(a)*TR));}c.strokeStyle='rgba(110,175,195,.85)';c.lineWidth=7;c.beginPath();e2.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();}
  // --- руки на стекле; бокал в руке Вадима
  draw(VA,gvVadimArm,PV);
  {const s=VA[3],ty=PV.ty,fx=VA[0]-9.6*s,fy=VA[1]+(ty-3)*s;flute(c,fx,fy,24*s,.62,t,{foam:.35});draw(VA,(cc,SS)=>gFist(cc,SS,-10.6,ty-9.4,7.4,LV.sk,LV.skS),PV);}
  draw(MI,gvMishaArms,PM);
  // --- на столе: ведёрко с бутылкой, бокал, салфетка «600 000 $»
  {const bx=31,bz=70,b=cam.P(bx,TY,bz),q=b[3],r=8.6*q,hb=19*q,tp=b[1]-hb;
    const metal=()=>LG(c,b[0]-r,0,b[0]+r,0,[[0,'#2a2d33'],[.12,'#cfd5dd'],[.2,'#ffffff'],[.3,'#7a818b'],[.52,'#c4cad2'],[.62,'#f4f7fa'],[.78,'#4c525b'],[1,'#202328']]);
    const bucket=()=>{c.beginPath();c.moveTo(b[0]-r,tp);c.lineTo(b[0]-r*.82,b[1]);c.ellipse(b[0],b[1],r*.82,r*.24,0,Math.PI,0,true);c.lineTo(b[0]+r,tp);c.closePath();};
    c.fillStyle='rgba(20,40,50,.3)';c.beginPath();c.ellipse(b[0],b[1],r*1.15,r*.3,0,0,TAU);c.fill();
    // задняя кромка, лёд, бутылка, передняя стенка
    c.fillStyle='#eef2f6';c.beginPath();c.ellipse(b[0],tp,r,r*.27,0,0,TAU);c.fill();c.strokeStyle='#7e8590';c.lineWidth=1.6;c.stroke();
    for(let i=0;i<8;i++){const ix=b[0]+(H1(i*2.1)-.5)*r*1.4,iy=tp-.6*q+(H1(i*4.7)-.5)*r*.28,ir=(1.4+H1(i*3.3))*q;c.fillStyle='rgba(225,245,255,.92)';c.beginPath();c.moveTo(ix-ir,iy);c.lineTo(ix-ir*.2,iy-ir*.8);c.lineTo(ix+ir,iy-ir*.3);c.lineTo(ix+ir*.5,iy+ir*.5);c.closePath();c.fill();c.strokeStyle='rgba(120,170,200,.6)';c.lineWidth=.8;c.stroke();}
    bottle(c,b[0]-1*q,tp-13*q,-Math.PI/2+.06,30*q/744);
    c.save();c.beginPath();c.rect(0,tp,WW,HH);c.clip();bucket();c.fillStyle=metal();c.fill();
    c.globalCompositeOperation='screen';c.fillStyle=LG(c,b[0]-r,0,b[0]+r,0,[[0,rgba(ac,.35)],[.4,'rgba(0,0,0,0)'],[1,rgba(ac2,.35)]]);c.fillRect(b[0]-r,tp,2*r,hb+5);c.globalCompositeOperation='source-over';
    for(let i=0;i<16;i++){c.fillStyle='rgba(235,245,255,.7)';c.beginPath();c.arc(b[0]+(H1(i*7.7)-.5)*r*1.6,tp+(.15+H1(i*1.9)*.8)*hb,(.3+.4*H1(i*3.1))*q,0,TAU);c.fill();}
    c.restore();c.strokeStyle='#8a919c';c.lineWidth=1.6;c.beginPath();c.ellipse(b[0],tp,r,r*.27,0,0,Math.PI);c.stroke();}
  blurred(c,5,g=>{const fb=cam.P(-30,TY,40);flute(g,fb[0],fb[1],23*fb[3],.55,t,{foam:.5});});
  {const NC=[2,TY-.3,58],NA=-.16,na=Math.cos(NA),nb=Math.sin(NA),NW=15;texPlane(c,cam,napkinTex10(),[NC[0]-NW/2*na-NW/2*nb,NC[1],NC[2]-NW/2*nb+NW/2*na],[NW*na,0,NW*nb],[NW*nb,0,-NW*na],5,5);}
  // --- свет и плёнка
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.32;c.drawImage(bokeh('gv11',WW,HH,36,[ac,ac2,'#ffffff'],16,64,5,3),0,0);c.restore();
  fin10(c,t,{warm:'#ff8ac0',cool:'#23345e',ga:.1,vig:.58,bloom:.22});
};
// только люди на сером — для сравнения стилей
GV11.fig=(c,t,o={})=>{const S={ol:'#16121c',lw:o.flat?6.4:3.4,flat:!!o.flat};c.fillStyle='#5c6470';c.fillRect(0,0,WW,HH);
  const LT={sk:'#ecc6a8',skS:'#ad7f78',rim:'#eef8ff'},LV={sk:'#f0c9ae',skS:'#b38a80',rim:'#eef8ff',rim2:'#ff8acb'};
  const d=(x,y,s,fn,P)=>{c.save();c.translate(x,y);c.scale(s,s);fn(c,{...S,s},P);c.restore();};
  d(300,640,12,gvMishaBody,{L:LT,tr:.14,tilt:.06,ty:38});d(300,640,12,gvMishaArms,{L:LT,ty:38});
  d(800,660,11,gvVadimBody,{L:LV,tr:-.12,tilt:-.05,ty:36});d(800,660,11,gvVadimArm,{L:LV,ty:36});d(800,660,11,(cc,SS)=>gFist(cc,SS,-10.6,26.6,7.4,LV.sk,LV.skS),{});};
