"use strict";
/* «Духless» — люди v5 «простые лица» (09.12; Андрей: «делай пробу», по разбору роликов @predstav.watch, @kristinatraf и Династии:
   людей не прячут, а рисуют просто — лицо честно условное, мозг не включает микроскоп).
   Тело, ворот, галстук, руки — как в люди v4 (ppl4.js, тот же код); голова — заново: плоская кожа, одна мягкая тень по дальней стороне,
   румянец, крупные глаза с бликом, плотные брови, нос — одной линией, рот — линией или простой формой. Без морщин, носогубок, мешков и точек щетины.
   Включается QX='&ppl=s' — подменяет P4.person. */
(function(){
const P4=window.P4,P5={};window.P5=P5;
const pth=P4.pth,mx=P4.mx,headPath=P4.headPath;
const fp=(c,a,col)=>{pth(c,a);c.fillStyle=col;c.fill();};
const sp=(c,a,col,w)=>{pth(c,a);c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke();};
P5.person=(c,p)=>{const ty=p.ty,lw=(p.lwp||1.7)/p.px,ol=p.ol||'#2a2630',sk=p.sk,su=p.suit,sh=p.shirt,sw=p.sw||30,hw=p.hw||10,jw=p.jw||1,rim=p.rim||'rgba(214,232,246,.75)';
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
  // ---- голова: простая, как у Династии / @predstav.watch — плоская кожа, одна тень по дальней стороне, без морщин и носогубок ----
  const nod=p.nod||0,tilt=p.tilt||0,hr=p.hair||{},hd=p.hd??2.6;c.save();c.translate(0,-7+nod*.5+hd);c.rotate(tilt+nod*.03);c.translate(0,7);
  const skin=sk.b,shade=sk.s,dark=sk.d,soft=k=>{c.filter=`blur(${(k*p.px).toFixed(1)}px)`;};
  const HB=['M',-hw*.95,-25.6,'C',-hw*1.03,-29.5,-hw*.95,-34.2,-hw*.6,-37.2,'C',-hw*.3,-39.2,hw*.3,-39.2,hw*.6,-37.2,'C',hw*.95,-34.2,hw*1.03,-29.5,hw*.95,-25.6,'Z'];
  if(hr.kind==='back'){fp(c,HB,hr.s);}
  // уши: простой полукруг, внутри одна линия
  [-1,1].forEach(k=>{const e0=k*hw*.94,ear=['M',e0,-23.4,'C',e0+k*2.4,-24.4,e0+k*2.8,-20.8,e0+k*2.0,-18.2,'C',e0+k*1.5,-16.7,e0+k*.6,-16.2,e0,-16.8,'Z'];
    fp(c,ear,k>0?shade:skin);sp(c,ear,ol,lw*.9);sp(c,['M',e0+k*.9,-22.2,'Q',e0+k*1.9,-20.4,e0+k*1.0,-18.2],rgba(dark,.6),lw*.8);});
  headPath(c,hw,jw);c.fillStyle=skin;c.fill();
  c.save();headPath(c,hw,jw);c.clip();const nx=hx*1.15,mxx=hx*.9;
  // одна тень по дальней стороне: ровная форма, край мягкий
  soft(.35);fp(c,['M',4.6+hx,-38,'C',3.4+hx,-31,4.9+hx,-24,4.6+hx,-18.5,'C',4.4+hx,-13.5,3.0+hx,-10,.4+hx,-8.1,'L',14,-7,'L',14,-38,'Z'],rgba(shade,.9));
  // румянец и (у Миши) щетина — пятном, без точек
  soft(1.1);c.fillStyle='rgba(222,118,104,.2)';[-1,1].forEach(k=>{c.beginPath();c.ellipse(k*5.3+hx,-15.4,2.5,1.5,0,0,TAU);c.fill();});
  if(p.stub){c.fillStyle=`rgba(58,52,60,${.34*p.stub})`;pth(c,['M',-hw,-17.4,'C',-6.5,-15.2,-3.8,-14.2,0,-14.4,'C',3.8,-14.2,6.5,-15.2,hw,-17.4,'L',hw,-6,'L',-hw,-6,'Z']);c.fill();}
  c.filter='none';
  if(hr.kind==='bald'){c.fillStyle=rg(c,-3.4,-33.4,0,-3.4,-33.4,5.2,[[0,rgba(sk.l,.6)],[1,rgba(sk.l,0)]]);c.fillRect(-10,-40,20,14);}
  // нос: одна линия «уголком» с тени и ноздря
  sp(c,['M',nx+.5,-22.6,'Q',nx+1.4,-19.4,nx+1.9,-17.1,'Q',nx+1.2,-16.1,nx-.2,-16.3],rgba(dark,.75),lw*.85);
  c.fillStyle=rgba(dark,.55);c.beginPath();c.ellipse(nx-1.2,-16.0,.55,.28,.2,0,TAU);c.fill();
  // глаза: белок, крупная тёмная радужка с бликом, толстая линия века — без нижнего века, складок и мешков
  const eo=p.eo??1,lk=p.look||0,hv=p.heavy||0;
  [-1,1].forEach(k=>{const cx=k*3.95+hx*1.05,cy=-21.6,o=eo,top=o*(1-hv*.38),ew=2.6;
    const al=['M',cx-ew,cy+.1,'Q',cx-.3,cy-1.8*top,cx+ew,cy-.05,'Q',cx+.1,cy+1.15*o,cx-ew,cy+.1,'Z'];
    if(o>.08){fp(c,al,p.white||'#f1ece4');c.save();pth(c,al);c.clip();const ix=cx+lk*.9+.05;
      c.fillStyle=p.iris||'#3b2c24';c.beginPath();c.arc(ix,cy-.15,1.3,0,TAU);c.fill();c.fillStyle='#120d0b';c.beginPath();c.arc(ix,cy-.15,.6,0,TAU);c.fill();
      c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.arc(ix-.42,cy-.62,.3,0,TAU);c.fill();c.restore();}
    sp(c,['M',cx-ew-.2,cy+.15,'Q',cx-.3,cy-1.85*top-.05,cx+ew+.15,cy-.1],p.lash||'#1d1513',.75);
    if(o<=.08)sp(c,['M',cx-ew,cy+.25,'Q',cx,cy+.75,cx+ew,cy+.2],p.lash||'#1d1513',.6);});
  // брови: плотный клин, двигаются целиком
  const bc=p.brow||'#5d554e';[-1,1].forEach(k=>{const lift=(k<0?p.bl:p.br)||0,fr=p.frown||0,ix=k*1.5+hx*1.05,ox=k*6.6+hx*1.05,y0=-24.3-lift*.5+fr*.45,y1=-24.9-lift,mid=k*3.9+hx*1.05;
    fp(c,['M',ix,y0,'Q',mid,-25.9-lift+fr*.25,ox,y1,'L',ox-k*.2,y1+.62,'Q',mid,-24.7-lift+fr*.3,ix+k*.05,y0+1.2,'Z'],bc);});
  // рот: линия (сжат) или простая тёмная форма (говорит), губа — одним мазком
  const ph=p.ph||0,smk=p.smirk||0,lipD=sk.lipD||'#7a443c',lip=sk.lip||'#b06a5e';
  if(ph===0){sp(c,['M',mxx-3.0,-12.3,'Q',mxx,-11.85,mxx+3.0,-12.35-smk*.55],lipD,.55);c.fillStyle=rgba(lip,.45);c.beginPath();c.ellipse(mxx,-11.25,1.7,.42,0,0,TAU);c.fill();}
  else{const w=ph===3?2.0:2.7,h=ph===1?.75:ph===2?1.6:2.0,yc=-12.0+h*.2;c.fillStyle=p.inner||'#3b1d1d';c.beginPath();c.ellipse(mxx,yc,w,h/2+.12,0,0,TAU);c.fill();
    if(ph===2){c.save();c.beginPath();c.ellipse(mxx,yc,w,h/2+.12,0,0,TAU);c.clip();c.fillStyle='#ece6dc';c.fillRect(mxx-w,yc-h/2-.2,2*w,.7);c.restore();}
    c.fillStyle=rgba(lip,.5);c.beginPath();c.ellipse(mxx,yc+h/2+.45,1.8,.4,0,0,TAU);c.fill();}
  // контровой свет по дальнему краю лица
  c.save();c.beginPath();c.rect(4.6+hx,-40,12,34);c.clip();headPath(c,hw,jw);c.strokeStyle=rim;c.lineWidth=1.1;c.stroke();c.restore();
  c.restore();
  headPath(c,hw,jw);c.strokeStyle=ol;c.lineWidth=lw;c.stroke();
  if(p.chin2)sp(c,['M',-4.6*jw,-8.7,'Q',hx*.4,-7.0-.8*p.chin2,4.6*jw,-8.7],rgba(dark,.6),lw*.8);
  if(hr.kind==='back'){const H=['M',-hw*.93,-22.4,'C',-hw*1.06,-27.8,-hw*1.0,-34.2,-hw*.62,-37.6,'C',-hw*.32,-39.9,hw*.32,-39.9,hw*.62,-37.6,'C',hw*1.0,-34.2,hw*1.06,-27.8,hw*.93,-22.4,
      'L',hw*.86,-23.2,'C',hw*.86,-25.8,hw*.84,-27.6,hw*.78,-28.8,'C',hw*.66,-29.5,hw*.56,-30.4,hw*.5,-31.7,'C',hw*.34,-31.5,hw*.16,-32.0,0,-32.5,'C',-hw*.16,-32.0,-hw*.34,-31.5,-hw*.5,-31.7,'C',-hw*.56,-30.4,-hw*.66,-29.5,-hw*.78,-28.8,'C',-hw*.84,-27.6,-hw*.86,-25.8,-hw*.86,-23.2,'Z'];
    fp(c,H,hr.b);c.save();pth(c,H);c.clip();
    c.fillStyle=hr.s;c.beginPath();c.moveTo(hw*.22+hx,-41);c.bezierCurveTo(hw*.38+hx,-36,hw*.54+hx,-31,hw*.64+hx,-28);c.lineTo(hw*1.2,-20);c.lineTo(hw*1.2,-41);c.fill();
    c.fillStyle=rgba(hr.l,.8);c.beginPath();c.moveTo(-hw*.44,-32.0);c.bezierCurveTo(-hw*.52,-35.6,-hw*.3,-38.5,hw*.05,-39.4);c.bezierCurveTo(-hw*.18,-37.6,-hw*.22,-35.2,-hw*.12,-32.3);c.fill();
    c.restore();pth(c,H);c.strokeStyle=ol;c.lineWidth=lw;c.stroke();sp(c,['M',hw*.1,-39.4,'C',hw*.52,-38.8,hw*.9,-36,hw*1.0,-31],rim,lw*1.2);}
  if(hr.kind==='bald')sp(c,['M',hw*.12,-36.2,'C',hw*.5,-35.9,hw*.82,-34,hw*.93,-30],rim,lw*1.2);
  c.restore();};
if(Q.get('ppl')==='s')P4.person=P5.person;
})();
