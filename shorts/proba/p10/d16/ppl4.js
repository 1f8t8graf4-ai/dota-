"use strict";
/* «Духless» — люди v4 (08.12, разбор A/B Андрея и Gemini): один стандарт на шефа, Мишу и всех дальше.
   Форма — как у шефа Gemini (тяжёлая голова, широкие плечи), челюсть чуть скруглена;
   проработка — уровня Миши: спинка и крылья носа, тени под скулами и бровями, складка века, радужка с бликом, губы, носогубки;
   свет 70/30 — ключевой слева спереди, полутень справа по форме лица (не рубка пополам), холодная кромка контрового;
   руки — от плеча в 3D: плечо → локоть → манжета пиджака → манжета рубашки → кисть (большой палец отдельно, пальцы одним силуэтом).
   Координаты человека — см, начало — середина воротника, y вниз; голова: подбородок −8,4, макушка −36,4. */
(function(){
const P4={};window.P4=P4;
const cl=x=>x<0?0:x>1?1:x;
// путь из массива ['M',x,y,'L',x,y,'Q',…,'C',…,'Z']; keep — дописать в текущий путь
const pth=(c,a,keep)=>{if(!keep)c.beginPath();let i=0;while(i<a.length){const k=a[i++];
  if(k==='M'){c.moveTo(a[i],a[i+1]);i+=2;}else if(k==='L'){c.lineTo(a[i],a[i+1]);i+=2;}else if(k==='Q'){c.quadraticCurveTo(a[i],a[i+1],a[i+2],a[i+3]);i+=4;}
  else if(k==='C'){c.bezierCurveTo(a[i],a[i+1],a[i+2],a[i+3],a[i+4],a[i+5]);i+=6;}else if(k==='Z')c.closePath();}};
const mx=a=>{let x=true;return a.map(v=>{if(typeof v==='string'){x=true;return v;}const r=x?-v:v;x=!x;return r;});};
const fp=(c,a,col)=>{pth(c,a);c.fillStyle=col;c.fill();};
const sp=(c,a,col,w)=>{pth(c,a);c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke();};
P4.pth=pth;P4.mx=mx;
// голова: правая половина кривыми от подбородка к макушке, левая — зеркально обратным ходом
function headPath(c,hw,jw){const s=hw/10,S=[[3*jw,-8.4,5*jw,-8.9,6.7*jw,-9.9],[8.2*jw,-10.8,9.3*s,-12.6,9.75*s,-14.9],[10.2*s,-17.4,10.25*s,-20,10.05*s,-22.6],[9.8*s,-26.6,9.3*s,-30.1,7.7*s,-32.9],[6*s,-35.5,3.2*s,-36.4,0,-36.4]];
  const E=[[0,-8.4],...S.map(q=>[q[4],q[5]])];c.beginPath();c.moveTo(0,-8.4);S.forEach(q=>c.bezierCurveTo(q[0],q[1],q[2],q[3],q[4],q[5]));
  for(let i=S.length-1;i>=0;i--){const q=S[i],st=E[i];c.bezierCurveTo(-q[2],q[3],-q[0],q[1],-st[0],st[1]);}c.closePath();}
P4.headPath=headPath;

/* ---------- человек по пояс: корпус, ворот, голова; руки — P4.arm ---------- */
P4.person=(c,p)=>{const ty=p.ty,lw=(p.lwp||1.7)/p.px,ol=p.ol||'#2a2630',sk=p.sk,su=p.suit,sh=p.shirt,sw=p.sw||30,hw=p.hw||10,jw=p.jw||1,rim=p.rim||'rgba(214,232,246,.75)';
  const hx=p.hx||0,brt=p.brt||0;
  // корпус: плечи трапецией, без рук
  const bo=['M',-6.5,-1.2,'L',-sw*.68,2.4+brt,'C',-sw*.87,3.6+brt,-sw*.98,6.6+brt,-sw,11.5,'C',-sw*1.01,16,-sw*.97,24,-sw*.92,ty+8,'L',sw*.92,ty+8,'C',sw*.97,24,sw*1.01,16,sw,11.5,'C',sw*.98,6.6+brt,sw*.87,3.6+brt,sw*.68,2.4+brt,'L',6.5,-1.2,'Z'];
  fp(c,bo,su.b);c.save();pth(c,bo);c.clip();
  c.fillStyle=su.s;c.beginPath();c.moveTo(6,-2);c.lineTo(sw+3,0);c.lineTo(sw+3,ty+9);c.lineTo(sw*.42,ty+9);c.bezierCurveTo(sw*.36,22,sw*.3,8,6,-2);c.fill();
  c.strokeStyle=su.d;c.lineWidth=lw*.9;[-1,1].forEach(k=>{c.beginPath();c.moveTo(k*sw*.8,14);c.quadraticCurveTo(k*sw*.66,20,k*sw*.72,27);c.stroke();});c.restore();
  pth(c,bo);c.strokeStyle=ol;c.lineWidth=lw;c.stroke();
  [-1,1].forEach(k=>sp(c,['M',k*sw*.64,2.9+brt,'C',k*sw*.84,3.9+brt,k*sw*.95,6.8+brt,k*sw*.97,11],rim,lw*1.1));
  // шея: толстая, тень от головы
  const nw=p.nw||1,nk=['M',-6.4*nw,-.6,'C',-6.6*nw,-4.5,-6.3*nw,-8.5,-6.0*nw,-11,'L',6.0*nw,-11,'C',6.3*nw,-8.5,6.6*nw,-4.5,6.4*nw,-.6,'Z'];
  fp(c,nk,sk.b);c.save();pth(c,nk);c.clip();c.fillStyle=sk.s;c.fillRect(1.8*nw+hx*.5,-12,9,13);c.globalAlpha=.6;c.fillStyle=sk.d;c.beginPath();c.ellipse(hx*.6,-10.6,7.6,2.7,0,0,TAU);c.fill();c.globalAlpha=1;c.restore();
  sp(c,['M',-6.4*nw,-.6,'C',-6.6*nw,-4.5,-6.3*nw,-8.5,-6.0*nw,-11,'M',6.4*nw,-.6,'C',6.6*nw,-4.5,6.3*nw,-8.5,6.0*nw,-11],ol,lw);
  if(!p.open){
    const V=['M',-6.4,-1,'L',0,18.6,'L',6.4,-1,'Z'];fp(c,V,sh.b);c.save();pth(c,V);c.clip();c.fillStyle=sh.s;c.fillRect(.3,-2,8,22);c.restore();
    const tb=p.tie||{b:'#6a1f2a',s:'#4d1620'},bl=['M',-1.6,3.4,'L',1.6,3.4,'L',2.5,15.8,'L',0,18.9,'L',-2.5,15.8,'Z'];
    fp(c,bl,tb.b);c.save();pth(c,bl);c.clip();c.fillStyle=tb.s;c.fillRect(.25,3,3,17);c.strokeStyle=rgba(tb.s,.85);c.lineWidth=.3;for(let y=1;y<24;y+=1.6){c.beginPath();c.moveTo(-3,y);c.lineTo(3,y-2.3);c.stroke();}c.restore();sp(c,bl,ol,lw*.8);
    const kn=['M',-2.3,.2,'L',2.3,.2,'L',1.6,3.6,'L',-1.6,3.6,'Z'];fp(c,kn,tb.b);c.fillStyle=tb.s;c.beginPath();c.moveTo(.3,.2);c.lineTo(2.3,.2);c.lineTo(1.6,3.6);c.lineTo(.2,3.6);c.fill();sp(c,kn,ol,lw*.8);
    c.fillStyle=rgba(tb.s,.95);c.beginPath();c.ellipse(-.25,4.7,.45,.9,0,0,TAU);c.fill();
    const cp=['M',-6.7,-1.6,'L',-4.1,5.0,'L',-1.2,1.0,'L',-4.6,-3.0,'Z'];fp(c,cp,sh.b);sp(c,cp,ol,lw*.8);const cq=mx(cp);fp(c,cq,sh.s);sp(c,cq,ol,lw*.8);
  }else{
    fp(c,['M',-6.2,-1,'L',0,13.5,'L',6.2,-1,'Z'],sh.b);
    const sV=['M',-4.0,-1.2,'L',0,8.4,'L',4.0,-1.2,'Z'];fp(c,sV,sk.b);c.save();pth(c,sV);c.clip();c.fillStyle=sk.s;c.fillRect(.7+hx*.3,-2,6,12);c.restore();
    if(p.chain){c.strokeStyle=p.chain;c.lineWidth=.42;c.beginPath();c.moveTo(-3.8,-.5);c.quadraticCurveTo(0,6.2,3.8,-.5);c.stroke();}
    const w1=['M',-6.8,-1.8,'L',-3.4,6.6,'L',-.9,2.0,'L',-3.6,-3.2,'Z'];fp(c,w1,sh.l||sh.b);sp(c,w1,ol,lw*.8);const w2=mx(w1);fp(c,w2,sh.s);sp(c,w2,ol,lw*.8);}
  const la=['M',-6.6,-.8,'L',-12.4,9.6,'L',-9.4,10.9,'L',-11.9,17.2,'L',-1.4,19.8,'Z'];fp(c,la,su.l);sp(c,la,ol,lw*.9);const lb=mx(la);fp(c,lb,su.d);sp(c,lb,ol,lw*.9);
  sp(c,['M',-6.3,0,'L',-11.7,9.6],'rgba(255,255,255,.2)',lw);
  if(p.square)fp(c,['M',-20.2,12.4,'L',-15.8,12.1,'L',-17.6,9.6,'Z'],p.square);
  if(!p.open){c.fillStyle=su.d;[23.4,29.6].forEach(y=>{c.beginPath();c.arc(.4,y,.55,0,TAU);c.fill();});}
  // ---- голова ----
  const nod=p.nod||0,tilt=p.tilt||0,hr=p.hair||{},hd=p.hd??2.6;c.save();c.translate(0,-7+nod*.5+hd);c.rotate(tilt+nod*.03);c.translate(0,7);
  if(hr.kind==='back')fp(c,['M',-hw*.95,-25.6,'C',-hw*1.03,-29.5,-hw*.95,-34.2,-hw*.6,-37.2,'C',-hw*.3,-39.2,hw*.3,-39.2,hw*.6,-37.2,'C',hw*.95,-34.2,hw*1.03,-29.5,hw*.95,-25.6,'Z'],hr.s);
  [-1,1].forEach(k=>{const e0=k*hw*.94,ear=['M',e0,-23.6,'C',e0+k*2.3,-24.6,e0+k*2.7,-21.2,e0+k*2.0,-18.4,'C',e0+k*1.6,-16.6,e0+k*.6,-16.0,e0,-16.6,'Z'];
    fp(c,ear,k>0?sk.s:sk.b);sp(c,ear,ol,lw*.9);c.strokeStyle=rgba(sk.d,.8);c.lineWidth=lw*.75;c.beginPath();c.moveTo(e0+k*.8,-22.4);c.quadraticCurveTo(e0+k*1.9,-20.6,e0+k*1.0,-18.0);c.stroke();
    c.fillStyle=rgba(sk.d,.35);c.beginPath();c.ellipse(e0+k*.9,-19.8,.5,1.1,0,0,TAU);c.fill();});
  headPath(c,hw,jw);c.fillStyle=sk.b;c.fill();
  c.save();headPath(c,hw,jw);c.clip();const nx=hx*1.15,mxx=hx*.9;
  c.filter=`blur(${(.9*p.px).toFixed(1)}px)`;c.fillStyle='rgba(214,110,96,.08)';c.beginPath();c.ellipse(-5.4+hx,-16,3.0,2.2,0,0,TAU);c.fill();c.filter='none';
  // полутень 70/30 по форме: висок → глазница → под скулой → челюсть; край мягкий снаружи, чёткий внутри
  const SH=['M',3.4+hx,-37,'C',2.2+hx,-33,2.9+hx,-28.6,3.7+hx,-26.0,'C',4.5+hx,-23.6,3.3+hx,-21.4,4.0+hx,-19.0,'C',4.6+hx,-16.4,6.0+hx,-15.2,5.6+hx,-12.8,'C',5.2+hx,-10.6,3.2+hx,-9.0,.6+hx,-8.1,'L',14,-7,'L',14,-38,'Z'];
  c.filter=`blur(${(.5*p.px).toFixed(1)}px)`;fp(c,SH,rgba(sk.s,.85));
  // мягкие тени: под скулой, под бровями, у переносицы, под носом и губой
  c.fillStyle=rgba(sk.s,.5);c.beginPath();c.ellipse(-6.7+hx,-14.6,1.3,2.5,.3,0,TAU);c.fill();
  [-1,1].forEach(k=>{c.fillStyle=rgba(sk.s,k>0?.8:.55);c.beginPath();c.ellipse(k*3.9+hx*1.05,-23.3,3.2,1.05,0,0,TAU);c.fill();c.fillStyle=rgba(sk.s,.45);c.beginPath();c.arc(k*1.7+hx,-21.7,.85,0,TAU);c.fill();});
  c.fillStyle=rgba(sk.s,.85);c.beginPath();c.ellipse(nx+1.0,-14.7,1.9,.5,0,0,TAU);c.fill();c.beginPath();c.ellipse(mxx+.3,-10.6,2.3,.55,0,0,TAU);c.fill();
  if(p.chin2){[-1,1].forEach(k=>{c.fillStyle=rgba(sk.s,k>0?.7:.42);c.beginPath();c.ellipse(k*6.6*jw+hx*.5,-10.6,2.6,1.3,k*-.55,0,TAU);c.fill();});}
  c.filter='none';c.save();c.translate(.5,0);fp(c,SH,sk.s);c.restore();
  if(p.stub){c.save();pth(c,['M',-11,-17.8,'C',-7,-15.6,-4.4,-14.6,-2.6,-14.3,'C',-1,-14.9,1,-14.9,2.6,-14.3,'C',4.4,-14.6,7,-15.6,11,-17.8,'L',11,-6,'L',-11,-6,'Z']);c.clip();
    c.fillStyle=`rgba(40,38,44,${.15*p.stub})`;c.fillRect(-12,-19,24,14);const r=rng(77);c.fillStyle=`rgba(34,32,38,${.32*p.stub})`;for(let i=0;i<280;i++)c.fillRect(-10.6+r()*21.2,-17.6+r()*9.5,.15,.15);c.restore();}
  if(p.age){c.strokeStyle=rgba(sk.d,.2*p.age);c.lineWidth=.22;[[-29.4,4.2],[-31.0,3.3]].forEach(([y,w])=>{c.beginPath();c.moveTo(-w+hx,y);c.quadraticCurveTo(hx,y-.5,w+hx,y);c.stroke();});}
  if(hr.kind==='bald'){c.fillStyle=rg(c,-3.2,-33.2,0,-3.2,-33.2,5.5,[[0,rgba(sk.l,.55)],[1,rgba(sk.l,0)]]);c.fillRect(-10,-40,20,14);}
  // нос: тень спинки, светлая спинка, блик на кончике, крылья, ноздри
  fp(c,['M',nx+.55,-24.4,'C',nx+1.0,-21.6,nx+1.5,-19.2,nx+2.05,-17.2,'C',nx+1.5,-16.6,nx+1.0,-16.4,nx+.6,-16.4,'C',nx+.9,-18.8,nx+.5,-21.6,nx+.1,-24.4,'Z'],sk.s);
  sp(c,['M',nx-.35,-23.6,'Q',nx-.55,-20.6,nx-.45,-18.6],rgba(sk.l,.55),.3);c.fillStyle=rgba(sk.l,.8);c.beginPath();c.ellipse(nx-.4,-17.5,.75,.52,0,0,TAU);c.fill();
  [-1,1].forEach(k=>sp(c,['M',nx+k*1.55,-17.4,'Q',nx+k*2.55,-16.2,nx+k*1.65,-15.2],rgba(sk.d,.75),lw*.8));
  c.fillStyle=sk.d;[-1,1].forEach(k=>{c.beginPath();c.ellipse(nx+k*1.1,-15.55,.6,.3,k*.25,0,TAU);c.fill();});
  // глаза: белок миндалём, радужка с бликом, ресничная линия, складка века, лёгкое нижнее веко
  const eo=p.eo??1,lk=p.look||0,hv=p.heavy||0;
  [-1,1].forEach(k=>{const cx=k*3.95+hx*1.05,cy=-21.8,o=eo,top=o*(1-hv*.42),ew=2.55;
    const al=['M',cx-ew,cy+.05,'Q',cx-.4,cy-1.55*top,cx+ew,cy-.1,'Q',cx+.2,cy+1.0*o,cx-ew,cy+.05,'Z'];
    if(o>.08){fp(c,al,p.white||'#ebe5dc');c.save();pth(c,al);c.clip();const ix=cx+lk*.9+.1;
      c.fillStyle=p.iris||'#4a3a30';c.beginPath();c.arc(ix,cy-.12,1.05,0,TAU);c.fill();c.fillStyle='#16110f';c.beginPath();c.arc(ix,cy-.12,.47,0,TAU);c.fill();
      c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(ix-.33,cy-.52,.23,0,TAU);c.fill();c.fillStyle=rgba(sk.s,.5);c.fillRect(cx-3,cy-2.4,6,1.25);c.restore();}
    sp(c,['M',cx-ew-.15,cy+.1,'Q',cx-.35,cy-1.62*top-.05,cx+ew+.1,cy-.12],p.lash||'#2a1f1c',.5);
    sp(c,['M',cx-ew*.85,cy-.95-.25*(1-o)+hv*.35,'Q',cx-.2,cy-2.3-.35*o+hv*.45,cx+ew*.95,cy-1.05+hv*.3],rgba(sk.d,.55),.28);
    if(o>.15)sp(c,['M',cx-ew*.7,cy+.75,'Q',cx,cy+1.22,cx+ew*.75,cy+.6],rgba(sk.d,.3),.22);
    if(p.age)sp(c,['M',cx-ew*.55,cy+1.75,'Q',cx+.2,cy+2.3,cx+ew*.8,cy+1.5],rgba(sk.d,.17*p.age),.24);});
  // брови: клин от переносицы, кончик тоньше, пара волосков
  const bc=p.brow||'#6f675f';[-1,1].forEach(k=>{const lift=(k<0?p.bl:p.br)||0,fr=p.frown||0,ix=k*1.45+hx*1.05,ox=k*6.7+hx*1.05,y0=-24.2-lift*.5+fr*.35,y1=-25.0-lift,mx2=k*3.8+hx*1.05;
    fp(c,['M',ix,y0,'Q',mx2,-25.75-lift+fr*.2,ox,y1,'L',ox-k*.15,y1+.48,'Q',mx2,-24.85-lift+fr*.25,ix+k*.1,y0+1.05,'Z'],bc);
    c.strokeStyle=rgba(bc,.9);c.lineWidth=.15;for(let i=0;i<5;i++){const u=.15+i*.17,x=lp(ix,ox,u),y=lp(y0,y1,u)+.25;c.beginPath();c.moveTo(x,y+.4);c.lineTo(x+k*.55,y-.35);c.stroke();}});
  if(p.frown)sp(c,['M',-.7+hx,-24.0,'L',-.5+hx,-22.9,'M',.7+hx,-24.0,'L',.5+hx,-22.9],rgba(sk.d,.5*p.frown),.24);
  // носогубки и рот (фазы: 0 — сжат, 1 — приоткрыт, 2 — зубы, 3 — «о»)
  const ph=p.ph||0,smk=p.smirk||0,lip=sk.lip||'#b06a5e',lipD=sk.lipD||'#7a443c';
  if(p.age)[-1,1].forEach(k=>sp(c,['M',nx+k*2.3,-16.2,'Q',nx+k*3.9,-14.4,mxx+k*3.9,-11.6+(k>0?-smk*.3:0)],rgba(sk.d,(k>0?.42:.28)*p.age),.3));
  if(ph===0){fp(c,['M',mxx-3.3,-12.35,'C',mxx-2,-12.95,mxx-.7,-13.15,mxx,-12.8,'C',mxx+.7,-13.15,mxx+2,-12.95,mxx+3.3,-12.35-smk*.35,'C',mxx+1.6,-12.4,mxx-1.6,-12.45,mxx-3.3,-12.35,'Z'],lipD);
    fp(c,['M',mxx-2.7,-12.2,'Q',mxx,-10.75,mxx+2.7,-12.2-smk*.3,'Q',mxx,-12.0,mxx-2.7,-12.2,'Z'],lip);c.fillStyle=rgba(sk.l,.5);c.beginPath();c.ellipse(mxx-.4,-11.55,.9,.22,0,0,TAU);c.fill();
    sp(c,['M',mxx-3.4,-12.32,'Q',mxx,-12.15,mxx+3.4,-12.35-smk*.4],lipD,.34);}
  else{const w=ph===3?2.3:3.0,h=ph===1?.8:ph===2?1.7:2.1,yc=-12.1+h*.2;
    fp(c,['M',mxx-3.3,-12.45,'C',mxx-2,-13.1,mxx-.7,-13.3,mxx,-12.95,'C',mxx+.7,-13.3,mxx+2,-13.1,mxx+3.3,-12.45-smk*.3,'Z'],lipD);
    c.fillStyle=p.inner||'#3b1d1d';c.beginPath();c.ellipse(mxx,yc,w,h/2+.12,0,0,TAU);c.fill();
    if(ph===2){c.save();c.beginPath();c.ellipse(mxx,yc,w,h/2+.12,0,0,TAU);c.clip();c.fillStyle='#e8e1d6';c.fillRect(mxx-w,yc-h/2-.2,2*w,.72);c.restore();}
    fp(c,['M',mxx-2.6,yc+h/2,'Q',mxx,yc+h/2+1.35,mxx+2.6,yc+h/2,'Q',mxx,yc+h/2+.25,mxx-2.6,yc+h/2,'Z'],lip);}
  // контровой свет по дальнему краю лица
  c.save();c.beginPath();c.rect(4.6+hx,-40,12,34);c.clip();headPath(c,hw,jw);c.strokeStyle=rim;c.lineWidth=1.1;c.stroke();c.restore();
  c.restore();
  headPath(c,hw,jw);c.strokeStyle=ol;c.lineWidth=lw;c.stroke();
  if(p.chin2){const k=p.chin2;fp(c,['M',-5.6*jw,-9.3,'Q',hx*.4,-6.3-1.0*k,5.6*jw,-9.3,'Q',hx*.4,-8.0,-5.6*jw,-9.3,'Z'],sk.b);sp(c,['M',-5.0*jw,-8.6,'Q',hx*.4,-6.3-1.0*k,5.0*jw,-8.6],rgba(sk.d,.55),lw*.8);}
  if(hr.kind==='back'){const H=['M',-hw*.93,-22.4,'C',-hw*1.06,-27.8,-hw*1.0,-34.2,-hw*.62,-37.6,'C',-hw*.32,-39.9,hw*.32,-39.9,hw*.62,-37.6,'C',hw*1.0,-34.2,hw*1.06,-27.8,hw*.93,-22.4,
      'L',hw*.86,-23.2,'C',hw*.86,-25.8,hw*.84,-27.6,hw*.78,-28.8,'C',hw*.66,-29.5,hw*.56,-30.4,hw*.5,-31.7,'C',hw*.34,-31.5,hw*.16,-32.0,0,-32.5,'C',-hw*.16,-32.0,-hw*.34,-31.5,-hw*.5,-31.7,'C',-hw*.56,-30.4,-hw*.66,-29.5,-hw*.78,-28.8,'C',-hw*.84,-27.6,-hw*.86,-25.8,-hw*.86,-23.2,'Z'];
    fp(c,H,hr.b);c.save();pth(c,H);c.clip();
    c.fillStyle=hr.s;c.beginPath();c.moveTo(hw*.2+hx,-41);c.bezierCurveTo(hw*.36+hx,-36,hw*.52+hx,-31,hw*.62+hx,-28);c.lineTo(hw*1.2,-20);c.lineTo(hw*1.2,-41);c.fill();   // тень справа
    c.fillStyle=rgba(hr.s,.85);c.fillRect(-hw*1.2,-28.4,hw*.42,8);c.fillRect(hw*.78,-28.4,hw*.42,8);   // виски короче и темнее
    c.fillStyle=rgba(hr.l,.75);c.beginPath();c.moveTo(-hw*.42,-32.0);c.bezierCurveTo(-hw*.5,-35.6,-hw*.3,-38.4,hw*.05,-39.4);c.bezierCurveTo(-hw*.16,-37.6,-hw*.2,-35.2,-hw*.12,-32.3);c.fill();   // блик
    for(let i=0;i<7;i++){const x0=-hw*.42+i*hw*.14,y0=-31.9-Math.max(0,.6-Math.abs(x0/hw))*1.0,col=i%2?hr.s:hr.l;c.strokeStyle=rgba(col,.7);c.lineWidth=.34;c.beginPath();c.moveTo(x0,y0);c.bezierCurveTo(x0*1.05,y0-2.6,x0*1.25,y0-5.4,x0*1.55,-39.6);c.stroke();}
    c.restore();pth(c,H);c.strokeStyle=ol;c.lineWidth=lw;c.stroke();sp(c,['M',hw*.1,-39.4,'C',hw*.52,-38.8,hw*.9,-36,hw*1.0,-31],rim,lw*1.2);}
  if(hr.kind==='bald')sp(c,['M',hw*.12,-36.2,'C',hw*.5,-35.9,hw*.82,-34,hw*.93,-30],rim,lw*1.2);
  c.restore();};

/* ---------- кисть: x — от запястья к кончикам (см), th — сторона большого пальца (±1) ---------- */
// pose: rest (на столе), flat, steeple (ребром, пальцы вверх), point (указательный), rub («деньги»: большой трёт пальцы)
P4.hand=(c,x,y,ang,s,pose,o={})=>{const sk=o.sk,ol=o.ol||'#2a2630',lw=(o.lwp||1.5)/s,th=o.th||1,cu=o.curl??(pose==='rest'?.3:pose==='point'?.85:pose==='rub'?.55:.05),ys=o.ys||(pose==='steeple'?.62:1);
  c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s*ys);
  const F=pose==='point'?[[2.95,2.0,7.4,0],[.95,2.3,7.8,cu],[-1.05,2.2,7.3,cu],[-2.85,1.9,5.8,cu]]:[[2.95,2.0,7.0,cu],[.95,2.05,7.8,cu],[-1.05,1.95,7.3,cu],[-2.85,1.7,5.8,cu]];
  const sepT=pose==='point'||pose==='rub',ta=pose==='steeple'?.95:pose==='rest'?.55:.62;
  const thumb=()=>{c.save();c.translate(sepT?3.0:2.0,th*(sepT?2.5:2.3));c.rotate(th*(sepT?(pose==='rub'?.36+.08*Math.sin(o.ph||0):.16):ta));c.roundRect(0,-1.17,sepT?6.0:6.4,2.35,1.17);c.restore();};
  const build=wt=>{pth(c,['M',0,-2.8,'C',3,-3.2,6.4,-3.8,9.4,-4.0,'L',9.4,4.0,'C',6.4,3.8,3,3.2,0,2.8,'Z']);F.forEach(([yc,w,len,k])=>{const L=len*(1-.62*k);c.roundRect(8.4,yc*th-w/2,L+.6,w,[0,w/2,w/2,0]);});if(wt)thumb();};
  build(!sepT);c.strokeStyle=ol;c.lineWidth=lw*2;c.lineJoin='round';c.stroke();c.fillStyle=sk.b;c.fill();
  const sd=(-Math.sin(ang)*(ys<0?-1:1))>0?1:-1;
  c.save();build(!sepT);c.clip();c.fillStyle=sk.s;c.fillRect(-1,sd>0?.7:-7,22,6.3);
  F.forEach(([yc,w,len,k])=>{if(yc*th*sd>0)return;c.fillStyle=rgba(sk.l||'#ffffff',.32);c.beginPath();c.ellipse(9.0,yc*th,.75,w*.32,0,0,TAU);c.fill();});
  for(let i=0;i<3;i++){const a=F[i],b=F[i+1],La=a[2]*(1-.62*a[3]),Lb=b[2]*(1-.62*b[3]),tip=8.4+Math.min(La,Lb)+.4,yy=(a[0]+b[0])/2*th;c.strokeStyle=rgba(sk.d,.5);c.lineWidth=.17;c.beginPath();c.moveTo(tip-.9,yy);c.lineTo(tip,yy);c.stroke();}
  c.restore();
  if(sepT){c.beginPath();thumb();c.strokeStyle=ol;c.lineWidth=lw*2;c.stroke();c.fillStyle=sk.b;c.fill();c.save();c.beginPath();thumb();c.clip();c.fillStyle=sk.s;c.fillRect(-2,sd>0?th*2.5+.3:th*2.5-6,14,5.7);c.restore();}
  c.restore();};

/* ---------- рука от плеча: плечо → локоть (IK) → манжета пиджака → манжета рубашки → кисть ---------- */
// A, Wr — плечо и запястье в мире (см); o: {pole, L1, L2, ey (локоть не ниже стола), suit, shirt, sk, ol, pose, th, curl, ph, ha (поворот кисти), lwp}
P4.arm=(c,C,A,Wr,o)=>{const L1=o.L1||31,L2=o.L2||27,d=[Wr[0]-A[0],Wr[1]-A[1],Wr[2]-A[2]],D=Math.hypot(...d)||1,dd=Math.min(D,L1+L2-.4),u=d.map(v=>v/D);
  const a=(L1*L1-L2*L2+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,L1*L1-a*a)),pl=o.pole||[0,1,0],pd=pl[0]*u[0]+pl[1]*u[1]+pl[2]*u[2];
  let pp=[pl[0]-pd*u[0],pl[1]-pd*u[1],pl[2]-pd*u[2]];const pn=Math.hypot(...pp)||1;pp=pp.map(v=>v/pn);
  const E=[A[0]+u[0]*a+pp[0]*h,A[1]+u[1]*a+pp[1]*h,A[2]+u[2]*a+pp[2]*h];if(o.ey!=null&&E[1]>o.ey)E[1]=o.ey;
  const W2=[A[0]+u[0]*dd,A[1]+u[1]*dd,A[2]+u[2]*dd],pa=C.P(...A),pe=C.P(...E),pw=C.P(...W2);if(pa[2]<=0||pe[2]<=0||pw[2]<=0)return null;
  const ol=o.ol||'#2a2630',lw=(o.lwp||1.7),su=o.suit,sh=o.shirt;
  const seg=(p0,p1,w0,w1)=>{const dx=p1[0]-p0[0],dy=p1[1]-p0[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;return {p0,p1,nx,ny,ux:dx/L,uy:dy/L,r0:w0*p0[3]/2,r1:w1*p1[3]/2};};
  const up=seg(pa,pe,o.wu||12.6,11.4),fo=seg(pe,pw,11.2,9.2);
  // весь рукав одним силуэтом: плечо, локоть — круги, сегменты — четырёхугольники (одна ориентация, чтобы склеились)
  const quad=S=>{c.moveTo(S.p0[0]+S.nx*S.r0,S.p0[1]+S.ny*S.r0);c.lineTo(S.p1[0]+S.nx*S.r1,S.p1[1]+S.ny*S.r1);c.lineTo(S.p1[0]-S.nx*S.r1,S.p1[1]-S.ny*S.r1);c.lineTo(S.p0[0]-S.nx*S.r0,S.p0[1]-S.ny*S.r0);c.closePath();};
  const circ=(p,r)=>{c.moveTo(p[0]+r,p[1]);c.arc(p[0],p[1],r,0,TAU,true);c.closePath();};
  const shape=()=>{c.beginPath();quad(up);quad(fo);circ(pe,(up.r1+fo.r0)/2);if(o.sh)circ(pa,up.r0*.96);};
  if(o.ao!==0){c.save();c.filter=`blur(${Math.max(2,pe[3]*2.2).toFixed(1)}px)`;c.translate(pe[3]*1.6,pe[3]*1.2);shape();c.fillStyle='rgba(8,10,16,.45)';c.fill();c.restore();}
  shape();c.strokeStyle=ol;c.lineWidth=lw*2;c.lineJoin='round';c.stroke();c.fillStyle=o.sleeve||su.l;c.fill();
  c.save();shape();c.clip();
  [up,fo].forEach(S=>{const sg=S.nx>0?1:-1;c.fillStyle=su.s;c.beginPath();c.moveTo(S.p0[0]+sg*S.nx*S.r0*1.7,S.p0[1]+sg*S.ny*S.r0*1.7);c.lineTo(S.p1[0]+sg*S.nx*S.r1*1.7,S.p1[1]+sg*S.ny*S.r1*1.7);
    c.lineTo(S.p1[0]+sg*S.nx*S.r1*.15,S.p1[1]+sg*S.ny*S.r1*.15);c.lineTo(S.p0[0]+sg*S.nx*S.r0*.15,S.p0[1]+sg*S.ny*S.r0*.15);c.fill();
    c.strokeStyle=o.hi||rgba(su.l,.55);c.lineWidth=lw*1.3;c.beginPath();c.moveTo(S.p0[0]-sg*S.nx*S.r0*.74,S.p0[1]-sg*S.ny*S.r0*.74);c.lineTo(S.p1[0]-sg*S.nx*S.r1*.74,S.p1[1]-sg*S.ny*S.r1*.74);c.stroke();});
  if(o.rim){c.strokeStyle=o.rim;c.lineWidth=lw*1.4;c.beginPath();c.moveTo(pa[0]+up.r0*.86,pa[1]-up.r0*.4);c.lineTo(pe[0]+up.r1*.86,pe[1]-up.r1*.2);c.stroke();}
  c.restore();
  // складка на сгибе локтя
  const bend=up.ux*fo.ux+up.uy*fo.uy;if(bend<.85){const sg=(up.ux*fo.uy-up.uy*fo.ux)>0?1:-1;c.strokeStyle=su.d;c.lineWidth=lw;c.beginPath();
    c.moveTo(pe[0]-sg*fo.nx*fo.r0*.7,pe[1]-sg*fo.ny*fo.r0*.7);c.quadraticCurveTo(pe[0]+fo.ux*fo.r0*.5,pe[1]+fo.uy*fo.r0*.5,pe[0]-sg*fo.nx*fo.r0*.05+fo.ux*fo.r0,pe[1]-sg*fo.ny*fo.r0*.05+fo.uy*fo.r0);c.stroke();}
  // манжета пиджака (тёмная кромка) и рубашки (белая полоска), запонка
  const s=pw[3],ux=fo.ux,uy=fo.uy,nx=fo.nx,ny=fo.ny,cf=(x0,x1,w,col,sc)=>{c.beginPath();c.moveTo(pw[0]+ux*x0*s+nx*w*s,pw[1]+uy*x0*s+ny*w*s);c.lineTo(pw[0]+ux*x1*s+nx*w*s,pw[1]+uy*x1*s+ny*w*s);
    c.lineTo(pw[0]+ux*x1*s-nx*w*s,pw[1]+uy*x1*s-ny*w*s);c.lineTo(pw[0]+ux*x0*s-nx*w*s,pw[1]+uy*x0*s-ny*w*s);c.closePath();c.fillStyle=col;c.fill();if(sc){c.strokeStyle=ol;c.lineWidth=lw*.9;c.stroke();}};
  cf(-.9,-.05,4.55,su.d,0);cf(0,1.3,4.15,sh.b,1);{const sg=nx>0?1:-1;c.fillStyle=sh.s;c.beginPath();c.moveTo(pw[0]+sg*nx*.4*s,pw[1]+sg*ny*.4*s);c.lineTo(pw[0]+ux*1.3*s+sg*nx*.4*s,pw[1]+uy*1.3*s+sg*ny*.4*s);
    c.lineTo(pw[0]+ux*1.3*s+sg*nx*4.1*s,pw[1]+uy*1.3*s+sg*ny*4.1*s);c.lineTo(pw[0]+sg*nx*4.1*s,pw[1]+sg*ny*4.1*s);c.fill();}
  c.fillStyle='#d6b46c';c.beginPath();c.arc(pw[0]+ux*.65*s,pw[1]+uy*.65*s,.36*s,0,TAU);c.fill();
  P4.hand(c,pw[0]+ux*1.25*s,pw[1]+uy*1.25*s,(o.aim!=null?o.aim:Math.atan2(uy,ux)+(o.ha||0)),s,o.pose||'rest',{sk:o.sk,ol,th:o.th||1,curl:o.curl,ph:o.ph,ys:o.ys,lwp:o.lwp});
  return {E,W:W2,pe,pw};};
})();
