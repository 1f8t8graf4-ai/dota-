"use strict";
/* face6.js — лица «Духless» v6 (30.11; Андрей: «лица берём те, что сейчас (nightB), но чуть больше похожести на актёров», фото — my-skills/assets/duhless/faces).
   Тот же свет и рисовка, что у принятого nightB (gv11.js → gHeadN): плоские тона, жёсткая тень по форме, тонкий контур, холодный контровой.
   Новое: у каждого героя свои черты, а не общий шаблон — форма головы, глаза (разрез, посадка, веки), брови, нос, рот, возраст,
   волосы, очки, борода. Шеф — седой, зачёс назад, круглое полное лицо (не лысый); Гарридо — кудри с сединой, очки, бородка;
   помощница — блондинка ~25; Миша — лысый, широкая челюсть, улыбка, голубые глаза; Вадим — светлый зачёс, круглое лицо, брови домиком.
   Координаты головы — как в gv11: (0,0) — низ подбородка, единица ≈ 1 см, y вниз. Нужен gv11.js (gP, gIn, gInk, gLine, gRim, gTorsoN). */
const F6=(()=>{
  const lp=(a,b,k)=>a+(b-a)*k,sc=(A,kx,ky,ox=0,oy=0)=>A.map((v,i,a)=>{let j=i,k=0;while(j>=0&&typeof a[j]!=='string'){j--;k++;}return typeof v!=='number'?v:(k%2===1?v*kx+ox:v*ky+oy);});
  // ---------- формы голов (подбородок внизу в 0)
  const BASE=['M',-3,.4,'L',3,.4,'C',5.2,.2,7.2,-1.6,8.2,-3.8,'C',9.2,-6,9.6,-8.4,9.7,-10.8,'C',9.9,-13.6,9.7,-15.8,9.3,-17.8,'C',8.6,-23,4.9,-25.4,.2,-25.4,'C',-4.6,-25.4,-8.4,-23,-9.1,-17.8,'C',-9.5,-15.8,-9.7,-13.6,-9.5,-10.8,'C',-9.4,-8.4,-9,-6,-8,-3.8,'C',-7,-1.6,-5.2,.2,-3,.4,'Z'];
  const HEADS={
    // шеф: круглое полное лицо, тяжёлые щёки, широкий низ
    shef:['M',-3.6,.6,'L',3.6,.6,'C',6.4,.4,8.6,-1.4,9.7,-4,'C',10.6,-6.4,10.7,-8.8,10.6,-11,'C',10.5,-13.8,10.2,-16,9.7,-18,'C',8.8,-23,5,-25.6,.2,-25.6,'C',-4.7,-25.6,-8.7,-23,-9.5,-18,'C',-10,-16,-10.4,-13.8,-10.5,-11,'C',-10.6,-8.8,-10.5,-6.4,-9.6,-4,'C',-8.5,-1.4,-6.3,.4,-3.6,.6,'Z'],
    // Гарридо: вытянутый овал, острее подбородок
    garrido:sc(BASE,.94,1.05),
    // помощница: меньше и уже, подбородок мягкий и острый
    assist:['M',-2.2,.3,'L',2.2,.3,'C',4.2,.1,6.2,-1.8,7.3,-4.2,'C',8.2,-6.4,8.6,-8.8,8.7,-11.2,'C',8.9,-14,8.8,-16.2,8.4,-18.2,'C',7.6,-22.8,4.4,-25,.1,-25,'C',-4.2,-25,-7.5,-22.8,-8.3,-18.2,'C',-8.7,-16.2,-8.8,-14,-8.6,-11.2,'C',-8.5,-8.8,-8.1,-6.4,-7.2,-4.2,'C',-6.1,-1.8,-4.2,.1,-2.2,.3,'Z'],
    // Миша: широкая квадратная челюсть
    misha:['M',-3.4,.2,'L',3.4,.2,'C',5.8,.1,7.8,-1.4,8.8,-3.6,'C',9.7,-5.8,9.9,-8,9.9,-10.4,'C',10,-13.4,9.8,-15.8,9.3,-17.8,'C',8.6,-23,4.9,-25.4,.2,-25.4,'C',-4.6,-25.4,-8.4,-23,-9.1,-17.8,'C',-9.6,-15.8,-9.8,-13.4,-9.7,-10.4,'C',-9.7,-8,-9.5,-5.8,-8.6,-3.6,'C',-7.6,-1.4,-5.8,.1,-3.4,.2,'Z'],
    // Вадим: круглое лицо, мягкие щёки
    vadim:['M',-3.1,.3,'L',3.1,.3,'C',5.5,.2,7.6,-1.6,8.7,-4,'C',9.6,-6.2,9.9,-8.6,9.9,-11,'C',10,-13.8,9.8,-16,9.3,-18,'C',8.5,-22.6,4.8,-25,.1,-25,'C',-4.6,-25,-8.3,-22.6,-9.1,-18,'C',-9.6,-16,-9.8,-13.8,-9.7,-11,'C',-9.7,-8.6,-9.4,-6.2,-8.5,-4,'C',-7.4,-1.6,-5.3,.2,-3.1,.3,'Z'],
    max:sc(BASE,1,1)};
  // ---------- голова
  function head(c,S,P){const F=P.F,sk=F.sk,ss=F.ss,sd=F.sd,rim=F.rim,dx=P.dx||0,E=Object.assign({sep:3.6,w:1.66,y:-11.4,open:.5,low:.44,iris:'#3a2c28',bag:.5,ir:1.12},P.eye),
      B=Object.assign({y:-14.8,w:.8,len:6.2,col:'#3b2d2a',arch:0,lift:[0,0]},P.brow),N=Object.assign({L:1,W:1},P.nose),M=Object.assign({w:1,y:-3.4,type:'flat',talk:0},P.mouth),hp=P.head;
    // уши
    if(!P.noEars){const er=P.earR||1,ear=['M',8.5,-15,'C',10.9*er,-16.2,11.4*er,-11.6,10.6*er,-9.4,'C',10,-7.8,9.2,-7.5,8.5,-8,'Z'],earIn=['M',9.3,-13.4,'C',10.2,-13.3,10.3,-10.8,9.6,-10.1],wx=P.earX||0;
      c.save();c.translate(wx,0);gP(c,ear);gInk(c,S,ss,.8);gLine(c,S,earIn,.45,rgba(sd,.9));c.restore();c.save();c.translate(-wx,0);gP(c,gMir(ear));gInk(c,S,sk,.8);gLine(c,S,gMir(earIn),.45,rgba(ss,.9));c.restore();}
    if(P.hairBack)P.hairBack(c,S,P);
    gP(c,hp);c.fillStyle=sk;c.fill();
    gIn(c,hp,()=>{
      // тень по форме: лоб почти весь на свету, тень обнимает переносицу и бок носа, уходит под скулу и по челюсти (не «по линейке»)
      const sp=k=>['M',14,-30,'L',4.8+dx*.5-k,-30,'C',5.6+dx*.5-k,-25,5.2+dx*.5-k,-20,3.9+dx*.6-k,-17.2,'C',2.8+dx-k,-15.6,1.6+dx-k*.6,-14.6,1.3+dx-k*.4,-12.8,
        'C',1.2+dx-k*.4,-11,1.6+dx-k*.4,-9.6,2.2+dx-k*.4,-8,'C',2.9+dx-k*.4,-7.2,4.2+dx*.6-k,-7.2,4.9+dx*.6-k,-6.2,'C',5.4+dx*.5-k,-4.8,4.8+dx*.4-k,-2.6,3.4+dx*.3-k,-.8,'L',2+dx*.2-k,1.2,'L',14,1.2,'Z'];
      c.fillStyle=rgba(ss,.5);gP(c,sp(.9));c.fill();c.fillStyle=ss;gP(c,sp(0));c.fill();
      c.fillStyle=sd;gP(c,['M',14,-30,'L',7.2,-30,'C',8.2,-22,8,-16,7.4,-11,'C',7.2,-7,7.8,-4,6,1,'L',14,1,'Z']);c.globalAlpha=.45;c.fill();c.globalAlpha=1;
      c.fillStyle=rgba(ss,.45);gP(c,['M',-9.6,-20,'C',-8.4,-17.6,-8,-15.6,-8.2,-13.4,'L',-9.6,-13.4,'Z']);c.fill();
      [-1,1].forEach(k=>{c.fillStyle=rgba(ss,(k<0?.75:.5)*(P.socket??1));const ex=k*E.sep;gP(c,['M',k*1.3+dx,B.y+.2,'C',ex*.85+dx,B.y-.6,ex*1.58+dx,B.y-.4,ex*1.86+dx,B.y+1.2,'C',ex*1.52+dx,B.y+2.6,ex*.85+dx,B.y+2.8,k*1.4+dx,B.y+2.2,'Z']);c.fill();});
      c.fillStyle=rgba(ss,.28*(P.cheek??1));gP(c,['M',-8+dx*.3,-9.2,'C',-6.8+dx*.4,-8.2,-5.8+dx*.4,-6.8,-5.4+dx*.5,-5.2,'C',-6.4+dx*.3,-6,-7.4+dx*.2,-7,-8.6,-7.6,'Z']);c.fill();
      c.fillStyle=rgba(ss,.7);gP(c,['M',-1.6+dx,-2.2,'C',-.4+dx,-1.6,1.2+dx,-1.6,2+dx,-2.2,'C',1.4+dx,-1.2,-.6+dx,-1.1,-1.6+dx,-2.2,'Z']);c.fill();
      if(P.stub){c.fillStyle=rgba(P.stubC||'#3a3a48',.28*P.stub);gP(c,['M',-8.4,-7.5,'C',-6.4,-5.4,-4.2,-6.4,-2.6,-6.2,'C',-1,-5.4,1,-5.4,2.6,-6.2,'C',4.2,-6.4,6.4,-5.4,8.4,-7.5,'L',9,1,'L',-9,1,'Z']);c.fill();}
      if(P.bald){c.fillStyle=rgba('#eef3fa',.2);gP(c,['M',-4.2,-23.6,'C',.6,-25,4.8,-23.8,7,-20.8,'C',4.6,-22.2,1,-22.8,-4.2,-23.6,'Z']);c.fill();}
      if(P.jowl){c.fillStyle=rgba(ss,.5*P.jowl);gP(c,['M',-6.4,-1.2,'C',-3,1.6,3,1.6,6.4,-1.2,'C',3.4,.4,-3.4,.4,-6.4,-1.2,'Z']);c.fill();}
      if(P.beard)P.beard(c,S,P);
    });
    gRim(c,S,hp,rim,(P.rimDx??-1)*.42,.38,0,.75);if(P.rim2)gRim(c,S,hp,P.rim2,(P.rim2dx??1)*.3,.3,0,.35);
    gP(c,hp);gInk(c,S,null,1);
    if(P.jowl)gLine(c,S,['M',-5.6,.8,'C',-2.6,2.4,2.6,2.4,5.6,.8],.45,rgba(sd,.7*P.jowl));
    if(P.hair)P.hair(c,S,P);
    c.save();c.translate(dx,0);
    // брови
    [-1,1].forEach(k=>{const lift=(k<0?B.lift[0]:B.lift[1])||0,ix=k*1.6,ox=k*B.len*(k*dx>0?.92:1),ar=B.arch;
      gP(c,['M',ix,B.y+.5-lift*.4,'Q',k*(B.len*.55),B.y-.5-ar-lift,ox,B.y-.1-lift*.7+ar*.4,'L',ox-k*.25,B.y-.1-lift*.7+B.w*.75+ar*.4,'Q',k*(B.len*.55),B.y-.5-ar-lift+B.w,ix,B.y+.5+B.w-lift*.4,'Z']);c.fillStyle=B.col;c.fill();});
    if(P.furrow)gLine(c,S,['M',-.5,B.y-.6,'L',-.35,B.y+.9,'M',.5,B.y-.6,'L',.35,B.y+.9],.45,rgba(sd,.9));
    // глаза
    [-1,1].forEach(k=>{const ex=k*E.sep,ey=E.y,w=E.w*(k*dx>0?.88:1),op=E.open,lo=E.low,lk=P.look||0;
      const eye=['M',ex-w,ey+.08,'C',ex-w*.45,ey-op,ex+w*.5,ey-op*1.02,ex+w,ey-.05,'C',ex+w*.45,ey+lo,ex-w*.45,ey+lo,ex-w,ey+.08,'Z'];
      c.fillStyle=rgba(sd,.5*E.bag);gP(c,['M',ex-w*1.05,ey+lo*.7,'C',ex-w*.3,ey+lo*2.3,ex+w*.5,ey+lo*2.3,ex+w*1.1,ey+lo*.5,'C',ex+w*.4,ey+lo*1.4,ex-w*.3,ey+lo*1.4,ex-w*1.05,ey+lo*.7,'Z']);c.fill();
      gP(c,eye);c.fillStyle='#d9d4cf';c.fill();
      gIn(c,eye,()=>{c.fillStyle=E.iris;c.beginPath();c.arc(ex+lk,ey+.02,.66*(E.ir||1),0,TAU);c.fill();c.fillStyle='#0a0809';c.beginPath();c.arc(ex+lk,ey+.02,.3*(E.ir||1),0,TAU);c.fill();
        c.fillStyle=rgba(ss,.9);c.fillRect(ex-w-1,ey-2.6,2*w+2,2.6-op*.45);c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.arc(ex+lk+.24,ey-.14,.11,0,TAU);c.fill();});
      gLine(c,S,['M',ex-w-.15,ey+.12,'C',ex-w*.45,ey-op-.08,ex+w*.5,ey-op*1.02-.08,ex+w+.15,ey-.02],.95+(E.lash||0)*.6);
      if(E.lash){gLine(c,S,[ 'M',ex+k*w*.9,ey-op*.35,'L',ex+k*(w+.55),ey-op*.75],.7);}
      if(E.lid!==false)gLine(c,S,['M',ex-w*.8,ey-op-.55,'C',ex-w*.2,ey-op-.95,ex+w*.4,ey-op-.95,ex+w*.9,ey-op-.45],.45,rgba(sd,.9));
      gLine(c,S,['M',ex-w*.7,ey+lo*.85,'C',ex-w*.2,ey+lo*1.05,ex+w*.3,ey+lo*1.05,ex+w*.75,ey+lo*.75],.35,rgba(sd,.8));
      if(P.crow){gLine(c,S,['M',ex+k*(w+.35),ey-.1,'L',ex+k*(w+1.1),ey-.5,'M',ex+k*(w+.35),ey+.3,'L',ex+k*(w+1.05),ey+.55],.38,rgba(sd,.8*P.crow));}});
    // нос
    const nL=N.L,nW=N.W,ny=k=>-13.6+(7.3*k)*nL;
    c.fillStyle=rgba(F.ss,.95);gP(c,['M',.5,ny(0),'C',1*nW,ny(.3),1.6*nW,ny(.6),2.4*nW,ny(.86),'C',2.2*nW,ny(.95),1.6*nW,ny(1.01),1*nW,ny(.99),'C',.9,ny(.85),.6,ny(.58),.3,ny(.33),'Z']);c.fill();
    c.fillStyle=rgba(F.sd,.9);gP(c,['M',-1.4*nW,ny(1.02),'C',-.6*nW,ny(1.1),.8*nW,ny(1.1),1.6*nW,ny(1.03),'C',.8*nW,ny(1.13),-.6*nW,ny(1.13),-1.4*nW,ny(1.02),'Z']);c.fill();
    c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.ellipse(-.4,ny(.86),.55*nW,.4,0,0,TAU);c.fill();
    gLine(c,S,['M',.8,ny(0),'C',1.3*nW,ny(.3),1.8*nW,ny(.58),2.1*nW,ny(.82)],.5,rgba(sd,.75));
    gLine(c,S,['M',-1.6*nW,ny(.96),'C',-1.1*nW,ny(1.04),-.5*nW,ny(1.05),.1,ny(1.03)],.6,rgba(S.ol,.75));gLine(c,S,['M',1.2*nW,ny(1.03),'C',1.8*nW,ny(1.05),2.3*nW,ny(1.01),2.5*nW,ny(.93)],.55,rgba(S.ol,.6));
    {const na=P.age??.6,sm=M.type==='grin'?1:0;gLine(c,S,['M',-2.2*nW,ny(.96),'C',-3.2-sm*.8,-5.4,-3.6-sm*.9,-4.2,-3.4-sm*.6,-3.1+sm*.4],.45+sm*.15,rgba(sd,na));gLine(c,S,['M',2.8*nW,ny(.96),'C',3.8+sm*.8,-5.4,4.1+sm*.9,-4,3.9+sm*.6,-2.8+sm*.4],.45+sm*.15,rgba(sd,na));}
    // рот
    const mw=M.w,my=M.y,t=M.talk||0;
    if(M.type==='grin'){const o=.9+t*.6;
      gP(c,['M',-2.9*mw,my-.5,'C',-1.4*mw,my-.1,1.4*mw,my-.1,3.1*mw,my-.7,'C',2.4*mw,my+o,-2.2*mw,my+o,-2.9*mw,my-.5,'Z']);c.fillStyle='#3a1a1f';c.fill();
      gIn(c,['M',-2.9*mw,my-.5,'C',-1.4*mw,my-.1,1.4*mw,my-.1,3.1*mw,my-.7,'C',2.4*mw,my+o,-2.2*mw,my+o,-2.9*mw,my-.5,'Z'],()=>{c.fillStyle='#ece6de';gP(c,['M',-3,my-.9,'L',3.2,my-1.1,'L',3,my+.25,'C',1,my+.55,-1,my+.55,-3,my+.15,'Z']);c.fill();
        c.strokeStyle=rgba('#9a9088',.8);c.lineWidth=.12;for(let i=-2;i<=2;i++){c.beginPath();c.moveTo(i*1.05*mw,my-.4);c.lineTo(i*1.05*mw,my+.4);c.stroke();}});
      gLine(c,S,['M',-2.9*mw,my-.5,'C',-1.4*mw,my-.1,1.4*mw,my-.1,3.1*mw,my-.7],.85);gLine(c,S,['M',-2.4*mw,my+o*.7,'C',-1,my+o+.15,1,my+o+.15,2.6*mw,my+o*.65],.5,rgba(S.ol,.6));
      gLine(c,S,['M',-3.2*mw,my-.7,'C',-3.5*mw,my-.3,-3.4*mw,my+.2,-3.1*mw,my+.5],.4,rgba(sd,.8));gLine(c,S,['M',3.4*mw,my-.9,'C',3.7*mw,my-.4,3.6*mw,my+.1,3.3*mw,my+.4],.4,rgba(sd,.8));}
    else{
      if(M.lips){gP(c,['M',-2.3*mw,my-.05,'C',-1.2*mw,my-.75,-.3,my-.55,0,my-.4,'C',.3,my-.55,1.2*mw,my-.75,2.3*mw,my-.05,'C',1.4*mw,my+.15,-1.4*mw,my+.15,-2.3*mw,my-.05,'Z']);c.fillStyle=M.lips;c.fill();
        gP(c,['M',-2.1*mw,my+.05,'C',-1*mw,my+1.1,1*mw,my+1.1,2.1*mw,my+.05,'C',1*mw,my+.3,-1*mw,my+.3,-2.1*mw,my+.05,'Z']);c.fillStyle=rgba(M.lips,.95);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(.2,my+.55,.7,.18,0,0,TAU);c.fill();}
      else{c.fillStyle=rgba(F.ss,.55);gP(c,['M',-2*mw,my-.2,'C',-1*mw,my-.9,1*mw,my-.9,2.2*mw,my-.4,'L',2.4*mw,my-.1,'C',1*mw,my+.1,-1*mw,my+.1,-2.2*mw,my,'Z']);c.fill();}
      if(t>.04){const h=.22+1.3*t,ww=2.0*mw+.2*t;gP(c,['M',-ww,my,'C',-ww*.5,my-.25,ww*.5,my-.25,ww,my-.05,'C',ww*.55,my+h,-ww*.55,my+h,-ww,my,'Z']);c.fillStyle='#2e1418';c.fill();gInk(c,S,null,.7);
        if(t>.35){c.fillStyle='#e8e2da';gP(c,['M',-ww*.7,my-.05,'L',ww*.7,my-.1,'L',ww*.6,my+.3,'L',-ww*.6,my+.3,'Z']);c.fill();}}
      else if(M.type==='smirk'){gLine(c,S,['M',-2.3*mw,my-.1,'C',-1*mw,my+.1,.8*mw,my,2.3*mw,my-.5,'C',2.6*mw,my-.65,2.9*mw,my-.8,3.1*mw,my-1],.85);gLine(c,S,['M',3.1*mw,my-1,'C',3.4*mw,my-.4,3.4*mw,my+.2,3.1*mw,my+.6],.4,rgba(sd,.8));}
      else if(M.type==='down'){gLine(c,S,['M',-2.4*mw,my+.25,'C',-1.2*mw,my-.25,1.2*mw,my-.25,2.5*mw,my+.3],.85);gLine(c,S,['M',-2.6*mw,my+.3,'L',-2.9*mw,my+1],.4,rgba(sd,.7));gLine(c,S,['M',2.7*mw,my+.35,'L',3,my+1.05],.4,rgba(sd,.7));}
      else gLine(c,S,['M',-2.3*mw,my,'C',-1*mw,my-.2,1*mw,my-.2,2.4*mw,my+.1],.85);
      if(!M.lips){c.fillStyle=rgba('#8e5c60',.7);gP(c,['M',-1.7*mw,my+.1,'C',-.6*mw,my+.8,1*mw,my+.8,1.9*mw,my+.15,'C',.8*mw,my+.3,-.6*mw,my+.3,-1.7*mw,my+.1,'Z']);c.fill();}}
    if(P.mustache)P.mustache(c,S,P,M);
    if(P.lines){gLine(c,S,['M',-4,-19.2,'C',-1.4,-19.7,1.6,-19.7,4.2,-19.1,'M',-3.4,-20.6,'C',-1,-21,1.2,-21,3.6,-20.5],.4,rgba(sd,.55*P.lines));}
    if(P.glasses)P.glasses(c,S,P,E);
    c.restore();}
  // ---------- волосы, борода, очки
  const ink=(c,S,col,w)=>gInk(c,S,col,w??1);
  function strands(c,S,list,col,w){c.save();c.strokeStyle=col;c.lineCap='round';c.lineWidth=(w||.35);for(const a of list){gP(c,a);c.stroke();}c.restore();}
  const HAIR={
    // шеф: седой зачёс назад, залысины, коротко на висках
    shef:(c,S,P)=>{const F=P.F,hp=['M',-10.2,-12.4,'C',-10.7,-17,-10.4,-21.6,-7.8,-24.4,'C',-5.4,-27,-1.6,-27.6,1.8,-27.4,'C',5.8,-27.2,9,-25.4,10.2,-21.8,'C',10.9,-19.2,10.7,-15.6,10.2,-12.4,'C',9.6,-14.6,9.3,-16.6,8.7,-18.2,'C',7.8,-19.6,6.6,-20.2,5.4,-20.4,'C',3.6,-21.6,1.6,-22.1,-.4,-22,'C',-2.2,-22,-3.8,-21.4,-5.2,-20.6,'C',-6.8,-20.2,-8.2,-19.4,-9,-17.8,'C',-9.5,-16.2,-9.6,-14.4,-10.2,-12.4,'Z'];
      gP(c,hp);c.fillStyle='#b4b8bf';c.fill();
      gIn(c,hp,()=>{c.fillStyle='#7d828c';gP(c,['M',1.5,-30,'L',13,-30,'L',13,-8,'L',8.6,-11,'C',9,-18,7.4,-23.4,2.2,-26.4,'Z']);c.fill();c.fillStyle=rgba('#7d828c',.6);gP(c,['M',-12,-14,'C',-10,-16,-9.4,-18,-9,-20,'L',-12,-22,'Z']);c.fill();});
      strands(c,S,[['M',-5,-21,'C',-4.4,-23.8,-2.2,-25.8,.8,-26.6],['M',-1.6,-22,'C',-.8,-24.4,1.2,-26,4,-26.4],['M',2.4,-21.6,'C',3.4,-23.6,5.4,-24.8,7.6,-24.6],['M',-8,-18.6,'C',-8,-21.4,-6.6,-23.8,-4.4,-25.2]],'#e4e7ec',.32);
      gRim(c,S,hp,F.rim,-.35,.45,0,.65);gP(c,hp);ink(c,S,null,1);},
    // Гарридо: кудри с сединой, объём сверху и на висках
    garrido:(c,S,P)=>{const F=P.F,pts=[];const N=15;for(let i=0;i<=N;i++){const a=Math.PI*(1.04+i*.92/N);pts.push([Math.cos(a)*10.9,-15.2+Math.sin(a)*12.2]);}
      const hp=['M',-10.4,-11.6];for(let i=0;i<pts.length;i++){const p=pts[i],q=pts[Math.min(pts.length-1,i+1)],mx=(p[0]+q[0])/2,my=(p[1]+q[1])/2,n=Math.atan2(my+15.4,mx);hp.push('Q',p[0]+Math.cos(n)*1.3,p[1]+Math.sin(n)*1.3,mx,my);}
      hp.push('L',10.4,-11.6,'C',9.8,-14.2,9.4,-16.4,8.4,-17.8,'Q',7.2,-18.4,6.6,-19.6,'Q',5.2,-19.4,4.4,-20.4,'Q',3,-19.8,1.8,-20.6,'Q',.4,-19.8,-1,-20.5,'Q',-2.4,-19.6,-3.6,-20.3,'Q',-5,-19.4,-6.2,-19.8,'Q',-7.4,-18.8,-8.4,-17.9,'C',-9.4,-16.4,-9.8,-14.2,-10.4,-11.6,'Z');
      gP(c,hp);c.fillStyle='#4f4945';c.fill();
      gIn(c,hp,()=>{c.fillStyle='#2e2a28';gP(c,['M',1.5,-32,'L',14,-32,'L',14,-8,'L',9,-11,'C',9.6,-19,7.6,-25,2.2,-28.4,'Z']);c.fill();
        const r=rng(91);c.strokeStyle='#9a9590';c.lineCap='round';for(let i=0;i<42;i++){const x=-10+r()*20,y=-27.2+r()*9.6,s=.55+r()*.5;c.lineWidth=.28;c.beginPath();c.arc(x,y,s,Math.PI*(.9+r()*.3),Math.PI*(1.9+r()*.3));c.stroke();}
        c.strokeStyle='#26221f';for(let i=0;i<28;i++){const x=-10+r()*20,y=-26.8+r()*8.8,s=.6+r()*.5;c.lineWidth=.3;c.beginPath();c.arc(x,y,s,Math.PI*.1,Math.PI*1.1);c.stroke();}});
      gRim(c,S,hp,F.rim,-.35,.45,0,.6);gP(c,hp);ink(c,S,null,1);},
    // Вадим: светлый зачёс вверх-назад, пробор слева, объём надо лбом
    vadim:(c,S,P)=>{const F=P.F,hp=['M',-9.3,-12.4,'C',-9.8,-16,-9.6,-20.8,-7.4,-23.8,'C',-5.2,-26.8,-1.6,-28.6,2.4,-28.4,'C',6.4,-28.2,9.4,-26,9.8,-22,'C',10.1,-19,9.6,-15.4,9.1,-12.4,'C',8.7,-14.8,8.3,-16.8,7.4,-18,'C',6.4,-19.2,5,-19.6,4,-19.4,'C',2.6,-20.6,.4,-21.2,-1.6,-20.8,'C',-3.4,-20.6,-4.8,-19.8,-5.8,-18.8,'C',-7,-17.8,-7.9,-16.2,-8.4,-13.8,'Z'];
      gP(c,hp);c.fillStyle='#c4a064';c.fill();
      gIn(c,hp,()=>{c.fillStyle='#8f6e3c';gP(c,['M',2,-31,'L',12,-31,'L',12,-10,'L',8,-12,'C',8.6,-18,7.2,-24.4,2.6,-27.2,'Z']);c.fill();c.fillStyle=rgba('#8f6e3c',.8);gP(c,['M',-10.4,-15.6,'C',-8.6,-17,-7.4,-18.4,-6.8,-19.8,'L',-10.4,-21.6,'Z']);c.fill();});
      strands(c,S,[['M',-5.6,-21.8,'C',-2.6,-25.6,2.6,-26.8,6.6,-24.4],['M',-3.2,-20.6,'C',-.2,-23.4,3.2,-24,6.2,-22.4],['M',-6.2,-20,'C',-4.6,-24.4,-1,-26.8,2.8,-27.2]],'#e6cd8f',.42);
      strands(c,S,[['M',-.6,-20.8,'C',1.4,-22.8,4.4,-23.6,7.4,-22.4]],'#7a5d33',.3);
      gRim(c,S,hp,F.rim,.35,.45,0,.6);gP(c,hp);ink(c,S,null,1);},
    // помощница: передние пряди — пробор слева, чёлка уходит вправо, пряди закрывают уши
    assist:(c,S,P)=>{const F=P.F,front=['M',-3.4,-25.9,'C',-7.6,-25.7,-10,-22.4,-10.3,-18,'C',-10.5,-13.6,-10,-8.6,-9.6,-3.4,'L',-8.3,-4.6,'C',-8.5,-9.2,-8.6,-13.4,-8.3,-16.8,'C',-7.9,-19.6,-6.3,-21.4,-3.7,-22,
        'C',-.6,-21.3,3.8,-20.3,7.3,-18,'C',8.5,-15.6,8.9,-12,9.1,-8,'L',10.3,-7,'C',10.5,-11.8,10.2,-16.6,9.5,-19.8,'C',8.5,-24,4.6,-26.3,-3.4,-25.9,'Z'];
      gP(c,front);c.fillStyle='#ddb977';c.fill();
      gIn(c,front,()=>{c.fillStyle='#a8843f';gP(c,['M',2,-30,'L',12,-30,'L',12,-6,'L',7.8,-9,'C',8.6,-15,7.2,-20.4,2.6,-24,'Z']);c.fill();c.fillStyle=rgba('#a8843f',.7);gP(c,['M',-3.6,-25.4,'C',-1,-23.4,2.6,-22.2,6,-20.6,'L',6.4,-19.6,'C',3,-20.8,-.4,-21.8,-3.7,-22,'Z']);c.fill();});
      strands(c,S,[['M',-3.2,-25.2,'C',-.4,-24,3.6,-22.8,7,-19.8],['M',-3.8,-24.4,'C',-6.6,-22.8,-8.4,-19.6,-9.1,-15],['M',-9.6,-14,'C',-9.6,-10,-9.4,-7,-9.1,-4.4]],'#f4e2ad',.38);
      gRim(c,S,front,F.rim,-.3,.4,0,.6);gP(c,front);ink(c,S,null,1);},
    assistBack:(c,S,P)=>{const F=P.F,back=['M',-9.9,-18.6,'C',-10.9,-24,-6.4,-27.7,.2,-27.7,'C',6.8,-27.7,11,-24,10.5,-18.4,'C',10.9,-12,11.4,-5,11.9,2.2,'L',10.6,4.2,'L',9.2,2.8,'L',7.8,4.6,'L',6.6,2.6,'C',4,1.4,2,1,.2,1,'C',-1.8,1,-3.8,1.4,-6.4,2.6,'L',-7.6,4.6,'L',-9,2.8,'L',-10.4,4.2,'L',-11.7,2.2,'C',-11.2,-5,-10.5,-12,-9.9,-18.6,'Z'];
      gP(c,back);c.fillStyle='#bd9752';c.fill();gIn(c,back,()=>{c.fillStyle='#8c6c30';gP(c,['M',1,-30,'L',14,-30,'L',14,8,'L',4,8,'Z']);c.fill();});
      strands(c,S,[['M',-10.4,-14,'C',-10.6,-7,-10.8,-2,-10.8,2],['M',10.6,-14,'C',10.8,-7,11.1,-2,11.2,2]],'#e2c584',.34);
      gRim(c,S,back,F.rim,-.35,.4,0,.55);gP(c,back);ink(c,S,null,1);},
    // Макс: тёмные растрёпанные, чёлка набок
    max:(c,S,P)=>{const F=P.F,hp=['M',-9.4,-12.6,'C',-10,-17,-9.8,-21.8,-7,-24.6,'C',-4.6,-27.2,-.8,-28,2.6,-27.6,'C',6.4,-27.2,9.4,-25,9.9,-21,'C',10.2,-18,9.8,-15.2,9.3,-12.6,'C',8.8,-15.2,8.2,-17.4,7,-18.6,'L',6.2,-17.6,'L',5.6,-19.4,'C',4.2,-20.2,2.2,-20.4,.4,-20,'L',-.6,-18.6,'L',-1.2,-20.2,'C',-3.2,-19.8,-5,-19,-6.4,-17.6,'L',-7,-18.6,'C',-7.8,-17,-8.4,-15.2,-9.4,-12.6,'Z'];
      gP(c,hp);c.fillStyle='#2b2220';c.fill();gIn(c,hp,()=>{c.fillStyle='#17110f';gP(c,['M',2,-31,'L',12,-31,'L',12,-8,'L',8,-11,'C',8.6,-18,7,-23,2.6,-26,'Z']);c.fill();});
      strands(c,S,[['M',-4,-24.6,'C',-1,-26.4,3,-26.6,6.4,-24.6],['M',-6,-22,'C',-4,-24.2,-1,-25,1.6,-24.8]],'#5a4a44',.35);gRim(c,S,hp,F.rim,-.35,.45,0,.6);gP(c,hp);ink(c,S,null,1);}};
  // бородка Гарридо: вокруг рта и подбородок (с сединой); рисуется внутри головы
  function goatee(c,S,P){const b=['M',-3.2,-4.4,'C',-3.6,-2.4,-3.4,-.6,-2.4,.4,'C',-1,1,1,1,2.4,.4,'C',3.4,-.6,3.6,-2.4,3.2,-4.4,'C',2.4,-3.2,1.4,-2.7,0,-2.7,'C',-1.4,-2.7,-2.4,-3.2,-3.2,-4.4,'Z'];
    gP(c,b);c.fillStyle='#3b3633';c.fill();gIn(c,b,()=>{const r=rng(7);c.strokeStyle='#8c8782';c.lineWidth=.22;for(let i=0;i<22;i++){const x=-3+r()*6,y=-4+r()*4.4;c.beginPath();c.moveTo(x,y);c.lineTo(x+(r()-.5)*.4,y+.7);c.stroke();}});}
  function mustacheG(c,S,P,M){const my=M.y,m=['M',-2.9,my-.15,'C',-2.2,my-1.5,-.6,my-1.6,0,my-1.15,'C',.6,my-1.6,2.2,my-1.5,2.9,my-.15,'C',2,my-.55,1,my-.75,0,my-.6,'C',-1,my-.75,-2,my-.55,-2.9,my-.15,'Z'];
    gP(c,m);c.fillStyle='#3b3633';c.fill();gIn(c,m,()=>{c.strokeStyle='#8c8782';c.lineWidth=.2;for(let i=-5;i<=5;i++){c.beginPath();c.moveTo(i*.5,my-1.3);c.lineTo(i*.55,my-.5);c.stroke();}});}
  function glassesRect(c,S,P,E){const y=E.y-.15;c.save();c.lineWidth=.5;c.strokeStyle='#15171c';[-1,1].forEach(k=>{c.beginPath();c.roundRect(k*E.sep-2.5,y-1.55,5,3,.7);c.fillStyle='rgba(200,225,255,.08)';c.fill();c.stroke();
      c.strokeStyle='rgba(255,255,255,.45)';c.lineWidth=.22;c.beginPath();c.moveTo(k*E.sep-1.7,y-1);c.lineTo(k*E.sep-.6,y+.6);c.stroke();c.strokeStyle='#15171c';c.lineWidth=.5;});
    c.beginPath();c.moveTo(-E.sep+2.5,y-.3);c.quadraticCurveTo(0,y-.9,E.sep-2.5,y-.3);c.stroke();c.beginPath();c.moveTo(-E.sep-2.5,y-.6);c.lineTo(-9.2,y-1.1);c.moveTo(E.sep+2.5,y-.6);c.lineTo(9.2,y-1.1);c.stroke();c.restore();}
  // ---------- герои: кожа по свету сцены приходит снаружи (F), здесь — черты
  const CH={
    shef:{head:HEADS.shef,hair:HAIR.shef,eye:{sep:3.75,w:1.58,open:.36,low:.36,iris:'#4a3f3a',bag:.95},brow:{y:-14.9,w:.95,len:6.4,col:'#b9bcc2',arch:.35},nose:{L:1.06,W:1.22},mouth:{w:1.08,type:'down'},age:1,lines:1,furrow:1,jowl:1,cheek:1.2,earR:1.04,crow:.6},
    garrido:{head:HEADS.garrido,hair:HAIR.garrido,beard:goatee,mustache:mustacheG,glasses:glassesRect,eye:{sep:3.5,w:1.6,open:.44,low:.4,iris:'#3a2a1e',bag:.7},brow:{y:-15.2,w:.95,len:6,col:'#2b2624',arch:.2},nose:{L:1.12,W:1.02},mouth:{w:.95,type:'flat'},age:.75,furrow:1},
    assist:{head:HEADS.assist,hair:HAIR.assist,hairBack:HAIR.assistBack,eye:{sep:3.35,w:1.78,open:.7,low:.42,iris:'#5a7d90',bag:.15,lash:1,lid:false,ir:1.15},brow:{y:-15.1,w:.45,len:5.9,col:'#9a7846',arch:.8},nose:{L:.84,W:.8},mouth:{w:.88,type:'flat',lips:'#bf6f76'},age:0,cheek:.3,socket:.5,noEars:true},
    misha:{head:HEADS.misha,bald:1,eye:{sep:3.65,w:1.62,open:.34,low:.28,iris:'#5f86ad',bag:.6},brow:{y:-14.7,w:.7,len:6.2,col:'#6a574c',arch:.25,lift:[.3,.5]},nose:{L:1,W:1.15},mouth:{w:1.08,type:'grin'},stub:.8,age:.9,crow:1,lines:.6},
    vadim:{head:HEADS.vadim,hair:HAIR.vadim,eye:{sep:3.65,w:1.66,open:.54,low:.42,iris:'#5e7c98',bag:.45},brow:{y:-14.9,w:.6,len:6,col:'#a2865a',arch:.5,lift:[.8,.8]},nose:{L:.9,W:.95},mouth:{w:.9,type:'flat'},age:.3,cheek:.7},
    max:{head:HEADS.max,hair:HAIR.max,eye:{sep:3.6,w:1.64,open:.44,low:.4,iris:'#4a3a2e',bag:.8},brow:{y:-14.6,w:1,len:6.3,col:'#241b19',arch:.05},nose:{L:1.02,W:1},mouth:{w:1,type:'flat'},stub:1,stubC:'#2a2428',age:.55,furrow:1}};
  // ---------- человек по грудь: торс (пиджак/рубашка/галстук или блузка), шея, голова героя. Начало — подбородок, как в gv11.
  // P: ch (имя героя), F (кожа), ty (где край стола, в единицах человека), jk {c,s,d} пиджак, shirt/shirtS, tie, blouse, open (глаза), talk, look, dx, tilt, nod, wide
  function person(c,S,P){const C=CH[P.ch],F=P.F,jk=P.jk,sh=P.shirt,shS=P.shirtS;
    if(C.hairBack&&!P.noHairBack){c.save();c.translate(-.6,2+(P.neckUp??1.4)+(P.nod||0)*.9);c.rotate(P.tilt||0);c.translate(0,-2);C.hairBack(c,S,{F});c.restore();}
    c.save();c.scale(P.wide||1,1);gTorsoN(c,S,{...P,cx:0},jk);c.restore();
    if(P.blouse){const vee=['M',-6.2,4.4,'C',-4.6,9,-2,13.2,-.6,15.6,'C',.8,13.2,3.4,9,5,4.4,'Z'];gP(c,vee);c.fillStyle=F.sk;c.fill();gIn(c,vee,()=>{c.fillStyle=F.ss;gP(c,['M',-.6,4,'L',8,4,'L',8,18,'L',-.6,18,'Z']);c.fill();});gP(c,vee);gInk(c,S,null,.8);
      const cl=['M',-6.6,4,'C',-5,9.4,-2.4,13.6,-.6,16.2,'L',-2.4,17.6,'C',-5,14,-7.6,9.8,-8.6,5.2,'Z'];gP(c,cl);gInk(c,S,P.blouse,.7);gP(c,gMir(cl));gInk(c,S,P.blouseS||P.blouse,.7);}
    else if(jk.open!==false){const vee=['M',-7.4,4.6,'L',-1,26,'L',5.4,4.6,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.4,4,'L',8,4,'L',8,30,'L',-1,30,'Z']);c.fill();});
      if(P.tie){const tie=['M',-2.5,10.6,'L',.5,10.6,'L',1.2,25,'L',-1.1,28.2,'L',-3.4,25,'Z'],knot=['M',-3.2,7.2,'L',1.1,7.2,'L',.5,10.8,'L',-2.5,10.8,'Z'];gP(c,tie);gInk(c,S,P.tie,.7);gIn(c,tie,()=>{c.fillStyle=rgba('#000',.25);gP(c,['M',-.6,8,'L',4,8,'L',4,30,'L',-.2,30,'Z']);c.fill();});gP(c,knot);gInk(c,S,P.tie,.7);}
      const lapL=['M',-7.4,4.8,'L',-12.2,14,'L',-9.4,15.6,'L',-11.8,20.4,'L',-1.6,28,'Z'],lapR=['M',5.4,4.8,'L',10.2,14,'L',7.2,15.6,'L',9.8,20.4,'L',-1.2,28,'Z'];if(!P.noLapel){gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);}
      const col=['M',-7,4,'L',-4.4,9.8,'L',-1.2,6.8,'L',-5.4,2.4,'Z'],colR=['M',5,4,'L',2.4,9.8,'L',-.6,6.8,'L',3.4,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);}
    const nw=P.ch==='assist'?.82:1,neck=['M',-6*nw,-2.8,'C',-6.2*nw,0,-6.4*nw,2.4,-6.6*nw,4.2,'C',-3.6,5.6,2,5.6,4.8*nw,4.2,'C',4.6*nw,2.4,4.4*nw,0,4.2*nw,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-8,-4,'L',-1.2,-4,'L',-1.6,8,'L',-8,8,'Z']);c.fill();c.fillStyle=rgba(F.sd,.6);gP(c,['M',-8,-3,'L',8,-3,'L',8,1.6,'C',3,3.4,-3,3.4,-8,1.6,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
    const nod=P.nod||0;c.save();c.translate(-.6,2+(P.neckUp??1.4)+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
    const E=Object.assign({},C.eye,P.eye||{});E.open=(P.open??1)*E.open*(1-.35*nod);
    head(c,S,{...C,F,dx:P.dx||0,look:P.look||0,eye:E,brow:Object.assign({},C.brow,P.brow||{}),mouth:Object.assign({},C.mouth,{talk:P.talk||0},P.mouth||{}),rimDx:P.rimDx??-1.1,rim2:F.rim,rim2dx:1});
    c.restore();}
  return {head,HEADS,HAIR,CH,person};})();
