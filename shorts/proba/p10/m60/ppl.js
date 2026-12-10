"use strict";
/* «Духless» — минута (10.12): люди крупно в анфас — тем же nightB (gv11.js: gHeadN, gTorsoN), что шеф, Миша и Вадим главы 01
   (Андрей 28.11: «да, ахуенно»; 08.12: «типов оставляем твоих»). Юля (19, активистка: тёмные прямые волосы, без шапки, оливковая парка
   с мехом капюшона), Лёша (лысый после химии, бледный, жёлтая рубашка в клетку, маска под подбородком), Макс-клоун — только в зеркале.
   Координаты головы — как у gHeadN: подбородок y 0, макушка −25, лицо ±9; P.dx — поворот, P.look — взгляд, P.talk — открытый рот. */
window.M6P={};
{
const YU_HEAD=['M',-2.1,.2,'L',2.1,.2,'C',3.8,0,5.5,-1.9,6.5,-4.1,'C',7.5,-6.3,8.1,-8.5,8.3,-10.7,'C',8.5,-13.4,8.5,-15.6,8.3,-17.5,'C',7.8,-22.2,4.3,-24.5,0,-24.5,'C',-4.3,-24.5,-7.8,-22.2,-8.3,-17.5,'C',-8.5,-15.6,-8.5,-13.4,-8.3,-10.7,'C',-8.1,-8.5,-7.5,-6.3,-6.5,-4.1,'C',-5.5,-1.9,-3.8,0,-2.1,.2,'Z'];
const LE_HEAD=['M',-2.5,.2,'L',2.5,.2,'C',4.4,0,6.1,-1.6,7.1,-3.8,'C',8.1,-6.1,8.6,-8.6,8.8,-11.2,'C',9,-14,8.9,-16.8,8.6,-19,'C',7.9,-23.6,4.4,-25.9,0,-25.9,'C',-4.4,-25.9,-7.9,-23.6,-8.6,-19,'C',-8.9,-16.8,-9,-14,-8.8,-11.2,'C',-8.6,-8.6,-8.1,-6.1,-7.1,-3.8,'C',-6.1,-1.6,-4.4,0,-2.5,.2,'Z'];
const MX_HEAD=['M',-2.7,.1,'L',2.7,.1,'C',4.7,0,6.6,-1.9,7.6,-4,'C',8.4,-6,8.8,-8.2,8.9,-10.6,'C',9.1,-13.4,9,-15.8,8.7,-17.8,'C',8.1,-22.4,4.6,-24.8,0,-24.8,'C',-4.6,-24.8,-8.1,-22.4,-8.7,-17.8,'C',-9,-15.8,-9.1,-13.4,-8.9,-10.6,'C',-8.8,-8.2,-8.4,-6,-7.6,-4,'C',-6.6,-1.9,-4.7,0,-2.7,.1,'Z'];
const MP=window.M6P;
MP.FY={sk:'#d6b0a3',ss:'#bf9890',sd:'#987378',rim:'#e6efff'};
MP.FL={sk:'#e0c7be',ss:'#c9b0ad',sd:'#a48d93',rim:'#eef5ff'};
MP.FM={sk:'#ece7e2',ss:'#a4a0ad',sd:'#6e6c7c',rim:'#e8f0ff'};
const hair={c:'#1a1214',s:'#0d090a',h:'#4a3a42'};
// --- волосы Юли: масса сзади, шапка с пробором, пряди по плечам
const HB=['M',-11.2,-10,'C',-11.6,-2,-12.6,8,-13.6,23,'L',13.6,23,'C',12.6,8,11.6,-2,11.2,-10,'C',10.6,-20,6,-26.8,0,-26.8,'C',-6,-26.8,-10.6,-20,-11.2,-10,'Z'];
const HT=['M',0,-19.6,'C',-2.6,-19.3,-5.6,-18.2,-7.5,-15.5,'C',-8.5,-13.8,-8.9,-11.8,-9,-9.4,'L',-10.1,-8.8,'C',-10.4,-14,-10.2,-19.6,-8.3,-22.8,'C',-6.4,-25.8,-3.4,-26.6,0,-26.5,'C',3.4,-26.6,6.4,-25.8,8.3,-22.8,'C',10.2,-19.6,10.4,-14,10.1,-8.8,'L',9,-9.4,'C',8.9,-11.8,8.5,-13.8,7.5,-15.5,'C',5.6,-18.2,2.6,-19.3,0,-19.6,'Z'];
const HL=['M',-7.3,-16.4,'C',-8.5,-12.8,-8.9,-8.8,-8.7,-4.8,'C',-8.5,-.8,-8.7,3.8,-9.7,9,'C',-10.3,13.4,-10.7,18.4,-10.5,23,'L',-14,22.6,'C',-14.4,17.4,-14,11.8,-13,6.6,'C',-12.3,1.8,-11.7,-3.6,-11.3,-8.6,'C',-10.9,-13.4,-9.7,-17,-7.3,-16.4,'Z'];
function yuHairBack(c,S){gP(c,HB);gInk(c,S,hair.c,.8);gIn(c,HB,()=>{c.fillStyle=rgba('#000000',.35);gP(c,['M',-4,-30,'L',4,-30,'L',6,30,'L',-6,30,'Z']);c.fill();});}
function yuHairTop(c,S,P){const dx=(P.dx||0)*.35;c.save();c.translate(dx,0);gP(c,HT);gInk(c,S,hair.c,.8);
  gIn(c,HT,()=>{c.fillStyle=hair.s;gP(c,['M',1,-27,'L',12,-27,'L',12,-8,'L',8.6,-8,'C',8.8,-13,8,-17,5,-19.4,'C',3.4,-20.2,1.8,-20,1,-19.8,'Z']);c.fill();
    for(let k=0;k<7;k++){const x=-7+k*1.9;gLine(c,S,['M',x*.4,-25.6,'C',x*.8,-23,x,-19,x*1.08,-13],.35,rgba(hair.h,.55));}});
  gRim(c,S,HT,P.F.rim,-.4,.3,0,.3);gLine(c,S,['M',0,-26.4,'L',0,-19.7],.5,rgba('#000000',.6));c.restore();}
function yuHairFront(c,S,P){const dx=(P.dx||0)*.3;c.save();c.translate(dx,0);
  for(const sh of [HL,gMir(HL)]){gP(c,sh);gInk(c,S,hair.c,.35);gIn(c,sh,()=>{for(let k=0;k<4;k++){const o=k*.9;gLine(c,S,['M',-8.6-o*.3,-10,'C',-9-o*.3,0,-10.2-o*.4,10,-11.4-o*.4,22],.35,rgba(hair.h,.45));
      gLine(c,S,['M',8.6+o*.3,-10,'C',9+o*.3,0,10.2+o*.4,10,11.4+o*.4,22],.35,rgba(hair.h,.45));}});}
  c.restore();}
// мех капюшона за шеей
function fur(c,S,cx,cy,rx,ry,a0,a1,o={}){const n=o.n||54,base=o.c||'#c9bca6',sh=o.s||'#857663',dk=o.d||'#544a3e',r=o.r||2.1;
  c.save();for(let j=0;j<3;j++){for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n,jit=m6hh(i*7.1+j*3.3),x=cx+Math.cos(a)*(rx-j*1.3+jit*.8),y=cy+Math.sin(a)*(ry-j*1.1+jit*.6);
      c.fillStyle=j===0?dk:j===1?sh:base;c.beginPath();c.arc(x,y,r*(1-j*.18)*(.8+.4*jit),0,TAU);c.fill();}}
  c.strokeStyle=rgba('#f2eadc',.55);c.lineWidth=.35;for(let i=0;i<n*1.4;i++){const a=a0+(a1-a0)*m6hh(i*3.7+1),x=cx+Math.cos(a)*(rx-2.4),y=cy+Math.sin(a)*(ry-2.2);
    c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*1.6,y+Math.sin(a)*1.6-.4);c.stroke();}c.restore();}
const m6hh=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
// губы поверх головы (в системе черт: со сдвигом dx)
function lipsF(c,P,col){const d=P.dx||0;c.save();c.translate(d,0);
  c.fillStyle=col[0];gP(c,['M',-2.3,-3.45,'C',-1.4,-3.95,-.7,-4.2,0,-3.88,'C',.7,-4.2,1.4,-3.95,2.35,-3.45,'C',1.2,-3.22,-1.2,-3.22,-2.3,-3.45,'Z']);c.fill();
  c.fillStyle=col[1];gP(c,['M',-2,-3.32,'C',-1.2,-2.3,1.2,-2.3,2.05,-3.32,'C',1,-3.08,-1,-3.08,-2,-3.32,'Z']);c.fill();
  c.fillStyle='rgba(255,226,226,.28)';c.beginPath();c.ellipse(-.3,-2.78,.7,.16,0,0,TAU);c.fill();c.restore();}
function lashes(c,S,P){const d=P.dx||0,ey=P.ey??-11.4;c.save();c.translate(d,0);
  [-1,1].forEach(k=>{const ex=k*3.55,w=1.5*(k*d>0?.88:1),op=(P.open??.4);
    gLine(c,S,['M',ex-w-.15,ey+.12,'C',ex-w*.45,ey-op-.08,ex+w*.5,ey-op*1.02-.08,ex+w+.15,ey-.02],1.7,'#140d11');
    gLine(c,S,['M',ex+k*(w+.05),ey-(k>0?.02:-.12),'L',ex+k*(w+.75),ey-.62],1.2,'#140d11');});c.restore();}
// глаза поверх gHeadN: крупнее, белок, радужка с бликом (как в анфас у Династии); веки и ресницы
function eyes2(c,S,P,o){const d=P.dx||0,ey=o.ey??-11.3,F=P.F,lk=P.look||0;c.save();c.translate(d,0);
  [-1,1].forEach(k=>{const ex=k*3.6,w=o.w*(k*d>0?.9:1),h=o.h*(P.blink??1),lo=o.lo??.55;
    c.fillStyle=k<0?F.sk:F.ss;c.beginPath();c.ellipse(ex,ey-.25,w+.55,1.9,0,0,TAU);c.fill();
    const eye=['M',ex-w,ey+.1,'C',ex-w*.5,ey-h,ex+w*.45,ey-h*1.05,ex+w,ey-.05,'C',ex+w*.5,ey+lo,ex-w*.5,ey+lo,ex-w,ey+.1,'Z'];
    gP(c,eye);c.fillStyle='#ece6e2';c.fill();
    gIn(c,eye,()=>{const ix=ex+lk*w*.45,iy=ey-.1;c.fillStyle=rg(c,ix,iy,.1,ix,iy,o.ir,[[0,o.ic[1]],[1,o.ic[0]]]);c.beginPath();c.arc(ix,iy,o.ir,0,TAU);c.fill();
      c.fillStyle='#0b0809';c.beginPath();c.arc(ix,iy,o.ir*.45,0,TAU);c.fill();c.fillStyle=rgba(F.sd,.55);c.fillRect(ex-w-1,ey-h-2,2*w+2,1.25);
      c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(ix+o.ir*.38,iy-o.ir*.38,o.ir*.26,0,TAU);c.fill();c.beginPath();c.arc(ix-o.ir*.3,iy+o.ir*.32,o.ir*.1,0,TAU);c.fill();});
    gLine(c,S,['M',ex-w-.1,ey+.12,'C',ex-w*.5,ey-h-.06,ex+w*.45,ey-h*1.05-.06,ex+w+.12,ey-.04],o.lid,'#130c10');
    if(o.lash)gLine(c,S,['M',ex+k*(w-.05),ey-(k>0?.05:-.08),'L',ex+k*(w+.6),ey-.62],1.1,'#130c10');
    gLine(c,S,['M',ex-w*.55,ey-h-.62,'C',ex-w*.1,ey-h-.95,ex+w*.4,ey-h-.9,ex+w*.8,ey-h-.45],.4,rgba(F.sd,.6));
    gLine(c,S,['M',ex-w*.6,ey+lo*.9,'C',ex-w*.1,ey+lo*1.15,ex+w*.35,ey+lo*1.12,ex+w*.75,ey+lo*.8],.3,rgba(F.sd,.55));});
  if(o.brow){const by=o.by??-14.6,up=P.browUp||0;[-1,1].forEach(k=>{const l=k===up?-.55:0;c.fillStyle=o.brow;
    gP(c,['M',k*1.7,by+.45,'C',k*3.2,by-.35+l,k*5,by-.55+l,k*6.3,by+.15+l*.6,'C',k*5,by-.05+l,k*3.2,by+.15+l,k*1.7,by+.95,'Z']);c.fill();});}
  c.restore();}
// улыбка ребёнка: уголки вверх
function smile(c,S,P,a){const d=P.dx||0;c.save();c.translate(d,0);
  gLine(c,S,['M',-2.5,-3.7+.2*a,'C',-1.2,-3.1-.25*a,1.2,-3.1-.25*a,2.6,-3.7+.2*a],.9);
  c.fillStyle='rgba(150,90,96,.55)';gP(c,['M',-1.6,-3.12,'C',-.6,-2.5,.8,-2.5,1.7,-3.12,'C',.8,-2.85,-.6,-2.85,-1.6,-3.12,'Z']);c.fill();
  [-1,1].forEach(k=>{gLine(c,S,['M',k*2.5,-3.7+.2*a,'C',k*2.8,-3.9,k*3,-4.2,k*3.1,-4.5],.4,rgba(P.F.sd,.6*a));});c.restore();}
// уши побольше (дети, Макс)
function ears(c,S,F,x0,big){[-1,1].forEach(k=>{const e=['M',k*x0,-16.4,'C',k*(x0+2.9*big),-18,k*(x0+3.4*big),-12,k*(x0+2.7*big),-9.6,'C',k*(x0+2),-7.6,k*(x0+.8),-7.4,k*(x0-.2),-8,'Z'];
  gP(c,e);gInk(c,S,k<0?F.sk:F.ss,.8);gLine(c,S,['M',k*(x0+.9),-14.6,'C',k*(x0+2.3*big),-14.8,k*(x0+2.4*big),-11.4,k*(x0+1.5),-10.2],.45,rgba(F.sd,.9));});}
// --- Юля по грудь (тело в единицах головы; ty — где кончается кадр)
MP.yulia=(c,S,P)=>{const F=MP.FY,ty=P.ty||44;
  fur(c,S,0,4.8,17.5,8.2,Math.PI*.98,Math.PI*2.02,{n:64,r:2.3});
  yuHairBack(c,S);
  const cloth={c:'#4c5434',s:'#2f351f',d:'#1c2014'};c.save();c.scale(.92,1);gTorsoN(c,S,{...P,ty,F},cloth);c.restore();
  gIn(c,['M',-30,4,'L',30,4,'L',30,ty+6,'L',-30,ty+6,'Z'],()=>{gLine(c,S,['M',.6,11,'L',.9,ty+4],.6,rgba('#0c0e08',.8));for(let y=13;y<ty;y+=2.2)gLine(c,S,['M',-.3,y,'L',1.8,y],.35,rgba('#9ca08a',.5));});
  // стойка воротника и чёрная водолазка
  const tn=['M',-6.6,4.4,'C',-3.6,6.6,3.6,6.6,6.6,4.4,'L',7.4,10,'C',3.6,12.2,-3.6,12.2,-7.4,10,'Z'];gP(c,tn);gInk(c,S,'#1c1d24',.8);
  const col=['M',-9.8,3.6,'C',-8.6,7.4,-7.8,10.6,-6.8,13,'L',-3.6,11.2,'C',-5.2,8.8,-6.2,6.2,-6.8,3.2,'Z'];gP(c,col);gInk(c,S,cloth.c,.8);gP(c,gMir(col));gInk(c,S,cloth.s,.8);
  const neck=['M',-4.7,-2.6,'C',-5,1.2,-5.3,3.6,-5.8,5.6,'C',-2.6,7.2,2.6,7.2,5.8,5.6,'C',5.3,3.6,5,1.2,4.7,-2.6,'Z'];
  gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-6,2.6,'C',-3,4.4,-1.4,4.8,0,4.8,'L',0,9,'L',-6,9,'Z']);c.fill();c.fillStyle=rgba(F.sd,.75);gP(c,['M',-7,-3,'L',7,-3,'L',7,2.4,'C',3,4.2,-3,4.2,-7,2.4,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:YU_HEAD,dx:P.dx,open:.3,low:.2,look:P.look??0,ey:-11.3,by:-14.7,bw:.5,brow:'rgba(0,0,0,0)',age:0,mouth:P.mouth||'flat',browUp:P.browUp,iris:'#3a2824',rimDx:-1,
    hair:(cc,SS)=>yuHairTop(cc,SS,{...P,F})});
  lipsF(c,P,['#9a5560','#b26a72']);eyes2(c,S,{...P,F},{ey:-11.3,w:1.95,h:1.12*((P.open??.48)/.48),lo:.58,ir:.86,ic:['#2a1b18','#6b4a3a'],lid:1.7,lash:1,brow:'#2a1c1d',by:-14.7});
  if(P.talk>.04){c.save();c.translate(P.dx||0,0);c2mouth(c,S,P.talk,P.mouth==='smirk');c.restore();}
  yuHairFront(c,S,{...P,F});c.restore();};
// --- Лёша по грудь: узкие плечи, жёлтая клетка, маска под подбородком
MP.lesha=(c,S,P)=>{const F=MP.FL,ty=P.ty||44,cloth={c:'#d6b03e',s:'#9a7b25',d:'#6a5418'};
  c.save();c.scale(.74,1);const body=gTorsoN(c,S,{...P,ty,F},cloth);
  gIn(c,body,()=>{c.globalAlpha=.55;for(let x=-30;x<30;x+=4.2){gLine(c,S,['M',x,4,'L',x,ty+6],1.1,'#8e6d1f');gLine(c,S,['M',x+1.6,4,'L',x+1.6,ty+6],.35,'#b23a2c');}
    for(let y=6;y<ty+6;y+=4.2){gLine(c,S,['M',-30,y,'L',30,y],1.1,'#8e6d1f');gLine(c,S,['M',-30,y+1.6,'L',30,y+1.6],.35,'#b23a2c');}c.globalAlpha=1;});
  c.restore();
  const neck=['M',-3.6,-2.4,'C',-3.8,1.4,-4.1,3.8,-4.6,6,'C',-2,7.2,2,7.2,4.6,6,'C',4.1,3.8,3.8,1.4,3.6,-2.4,'Z'];
  gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-5,2.4,'C',-2.4,4.2,-1,4.6,0,4.6,'L',0,9,'L',-5,9,'Z']);c.fill();c.fillStyle=rgba(F.sd,.7);gP(c,['M',-6,-3,'L',6,-3,'L',6,2.2,'C',2.6,4,-2.6,4,-6,2.2,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  const cl=['M',-6.8,5.2,'L',-1.2,9.6,'L',-.2,7,'L',-4.6,4.2,'Z'];gP(c,cl);gInk(c,S,'#e2c35a',.8);gP(c,gMir(cl));gInk(c,S,'#b08c2c',.8);
  // маска под подбородком: голубая, со складками и резинками к ушам
  const mk_=['M',-5.4,.6,'C',-2.6,2.2,2.6,2.2,5.4,.6,'L',5.8,4.6,'C',2.6,6.6,-2.6,6.6,-5.8,4.6,'Z'];
  gLine(c,S,['M',-5.6,1.4,'C',-7.6,-1.6,-8.6,-6,-8.4,-10],.45,'#dfe9ef');gLine(c,S,['M',5.6,1.4,'C',7.6,-1.6,8.6,-6,8.4,-10],.45,'#b9c6ce');
  ears(c,S,F,8.1,1.05);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:LE_HEAD,dx:P.dx,open:.3,low:.2,look:P.look??0,ey:-11.2,by:-14.8,bw:.4,brow:'rgba(0,0,0,0)',age:0,mouth:'none',bald:1,iris:'#4a3a34',rimDx:-1});
  eyes2(c,S,{...P,F},{ey:-11.2,w:1.9,h:1.15*((P.open??.5)/.5),lo:.6,ir:.9,ic:['#33241f','#7a5a44'],lid:1.2,lash:0,brow:'rgba(160,128,120,.35)',by:-14.6});
  // синяки под глазами
  c.save();c.translate(P.dx||0,0);[-1,1].forEach(k=>{c.fillStyle='rgba(120,86,120,.16)';c.beginPath();c.ellipse(k*3.6,-9.6,2.1,.7,0,0,TAU);c.fill();});c.restore();
  if(P.talk>.04){c.save();c.translate(P.dx||0,0);c2mouth(c,S,P.talk*.85,0);c.restore();}else smile(c,S,{...P,F},P.smile??.7);
  c.restore();
  gP(c,mk_);gInk(c,S,'#a9c9dc',.8);gIn(c,mk_,()=>{[2.2,3.6].forEach(y=>gLine(c,S,['M',-6,y,'C',-2.6,y+1.4,2.6,y+1.4,6,y],.4,rgba('#6f8fa3',.9)));c.fillStyle='rgba(255,255,255,.2)';gP(c,['M',-5,1,'L',-1,2,'L',-1,6,'L',-5,5,'Z']);c.fill();});};
// --- Макс-клоун: белый грим, красный нос-шар, рыжий парик, тёмный костюм с красной бабочкой
MP.maxClown=(c,S,P)=>{const F=MP.FM,ty=P.ty||40,cloth={c:'#1d2230',s:'#12151e',d:'#0a0c12'};
  gTorsoN(c,S,{...P,ty,F},cloth);
  const shirt=['M',-6.4,4.6,'L',-1,24,'L',5.4,4.6,'Z'];gP(c,shirt);gInk(c,S,'#e6e9ee',.8);
  const bow=['M',-5.6,6.4,'L',-.6,8.6,'L',-5.6,10.8,'Z'],bk=['M',-1,7.8,'L',1,7.8,'L',1,9.4,'L',-1,9.4,'Z'];gP(c,bow);gInk(c,S,'#c81f2c',.8);gP(c,gMir(bow));gInk(c,S,'#9c1522',.8);gP(c,bk);gInk(c,S,'#7d0f18',.6);
  const neck=['M',-5.6,-2.4,'C',-6,1.4,-6.4,3.6,-6.9,5.6,'C',-3,7.4,3,7.4,6.9,5.6,'C',6.4,3.6,6,1.4,5.6,-2.4,'Z'];
  gP(c,neck);c.fillStyle='#b08f84';c.fill();gIn(c,neck,()=>{c.fillStyle=rgba('#5a4552',.75);gP(c,['M',-7,-3,'L',7,-3,'L',7,2.6,'C',3,4.4,-3,4.4,-7,2.6,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  // парик: рыжие кудри шарами вокруг головы
  const wig=(front)=>{for(let i=0;i<26;i++){const a=Math.PI*(1.02+.96*i/25),r=front?10.6:11.6,x=Math.cos(a)*r*1.05,y=-14+Math.sin(a)*r*1.02;if(front&&Math.abs(x)<5.6&&y<-18)continue;
      const rr=(front?2.3:3)*(.85+.3*m6hh(i*5.3));c.fillStyle=front?'#e2772c':'#a94c17';c.beginPath();c.arc(x,y,rr,0,TAU);c.fill();
      if(front){c.fillStyle='rgba(255,196,120,.5)';c.beginPath();c.arc(x-.6,y-.7,rr*.45,0,TAU);c.fill();}}};
  wig(false);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:MX_HEAD,dx:P.dx,open:P.open??.3,low:.42,look:P.look??0,ey:-11.4,by:-14.6,bw:.8,brow:'#2e2426',age:.5,mouth:'flat',rimDx:-1,iris:'#2c3a44'});
  c.save();c.translate(P.dx||0,0);
  // грим смазан: из-под белого видна кожа (полосы)
  c.fillStyle='rgba(196,152,138,.55)';gP(c,['M',4.4,-9.4,'C',5.8,-8,6.6,-6,6.4,-3.6,'C',5.6,-5,4.8,-6.6,3.8,-7.6,'Z']);c.fill();gP(c,['M',-6.8,-6,'C',-6,-4.6,-5.6,-3,-5.8,-1.2,'C',-6.6,-2.6,-7.2,-4,-7.4,-5.4,'Z']);c.fill();
  // нарисованный рот: красные уголки вверх, смазаны
  c.strokeStyle='rgba(196,34,46,.75)';c.lineWidth=.9;c.lineCap='round';c.beginPath();c.moveTo(-3.6,-4.2);c.quadraticCurveTo(-4.6,-4.9,-5,-5.9);c.moveTo(3.6,-4.2);c.quadraticCurveTo(4.6,-4.9,5,-5.9);c.stroke();
  // нос-шар с тенью и бликом
  c.fillStyle='rgba(90,40,50,.35)';c.beginPath();c.ellipse(.9,-5.4,2.2,1,0,0,TAU);c.fill();
  c.fillStyle=rg(c,-.1,-7.8,.2,.4,-7,2.1,[[0,'#ff6a5a'],[.55,'#d21e2c'],[1,'#7e0c16']]);c.beginPath();c.arc(.4,-7,2,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.7)';c.beginPath();c.ellipse(-.3,-7.9,.55,.35,-.5,0,TAU);c.fill();c.restore();
  wig(true);c.restore();};
}
