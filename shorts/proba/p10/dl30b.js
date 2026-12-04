"use strict";
/* dl30b — люди «Духless» на моделях «Александра» (bust8 — бюст Династии, man8 — человек целиком на скелете v8), в костюмах.
   Модели не переписаны: в их код вставлен режим «костюм» (o.body==='suit' у бюста, C.suit у man8) — пиджак, рубашка, галстук,
   брюки вместо птеруг; у бюста — причёска «лысый» (Миша). Похожесть — по фото героев (my-skills/assets/duhless/faces). */
const BP={
  max:{skin:'#e3ad80',hair:'#2e2019',hs:'anastole',jk:'#23262e',sh:'#f1efe9',tie:null,pants:'#1c1e24'},
  boss:{skin:'#dda482',hair:'#b9bcc2',hs:'short',jk:'#2b2f38',sh:'#ecebe6',tie:'#7a1c26',pants:'#22252c'},
  misha:{skin:'#d99f7c',hair:'#d99f7c',hs:'bald',jk:'#f2f0ea',sh:'#f2f0ea',tie:null,pants:'#1a1a20',nojk:1},
  vadim:{skin:'#f0c2a2',hair:'#d9b56a',hs:'short',jk:'#26324a',sh:'#a9c6e6',tie:'#1e2436',pants:'#1e2536'},
  col1:{skin:'#e6b08e',hair:'#4a3020',hs:'short',jk:'#3a3f4a',sh:'#e6ebf1',tie:'#26324c',pants:'#2a2e36'},
  col2:{skin:'#dcaa8a',hair:'#3e3b3a',hs:'short',jk:'#23272f',sh:'#e9edf2',tie:'#6a1f28',pants:'#1c1e24'},
  col3:{skin:'#f0c8a8',hair:'#5a4030',hs:'anastole',jk:'#2b3446',sh:'#d4e0ee',tie:null,pants:'#20283a'}};
// ---- бюст: режим «костюм» и «лысый» ----
{let s=bust8.toString();
 const A="if(!M&&o.body==='lino'){";
 s=s.replace(A,"if(!M&&o.body==='suit'){const sh=o.shirt||'#f1efe9',jk=bodyC,jD=mixh(jk,'#000000',.4);"+
   "if(!o.nojk){c.fillStyle=sh;b8path(c,PB,[[-.3,.6],[.3,.6],[.04,1.42],[-.04,1.42]]);c.fill();"+
   "if(o.tie){c.fillStyle=o.tie;b8path(c,PB,[[-.07,.66],[.07,.66],[.1,1.3],[0,1.42],[-.1,1.3]]);c.fill();c.fillStyle=mixh(o.tie,'#000000',.3);b8path(c,PB,[[-.08,.66],[.08,.66],[.06,.8],[-.06,.8]]);c.fill();}"+
   "c.fillStyle=mixh(jk,'#ffffff',.06);for(const sd of [-1,1]){b8path(c,PB,[[sd*.3,.6],[sd*.46,.74],[sd*.34,.98],[sd*.2,1.0],[sd*.06,1.5],[sd*.02,1.42]]);c.fill();}"+
   "c.strokeStyle=jD;c.lineWidth=s*.012;for(const sd of [-1,1]){b8path(c,PB,[[sd*.3,.6],[sd*.46,.74],[sd*.34,.98],[sd*.2,1.0],[sd*.04,1.48]],false);c.stroke();}"+
   "c.fillStyle=jD;for(const y of [1.62,1.92]){const p=PB(.05,y);c.beginPath();c.arc(p[0],p[1],s*.022,0,TAU);c.fill();}"+
   "c.strokeStyle=rgba('#000000',.25);c.lineWidth=s*.014;for(const sd of [-1,1]){b8path(c,PB,[[sd*.9,1.75],[sd*.55,1.72]],false);c.stroke();}}"+
   "else{c.fillStyle=mixh(o.skin||'#d6a07a','#6a2a20',.1);b8path(c,PB,[[-.24,.58],[.24,.58],[.08,1.05],[-.08,1.05]]);c.fill();c.strokeStyle=rgba('#8a8a90',.6);c.lineWidth=s*.012;"+
   "for(const sd of [-1,1]){b8path(c,PB,[[sd*.26,.58],[sd*.4,.72],[sd*.1,1.08]],false);c.stroke();}b8path(c,PB,[[0,1.08],[0,2.3]],false);c.stroke();}}"+A);
 s=s.replace("else{const yng=o.hairStyle==='anastole';","else if(o.hairStyle==='bald'){c.fillStyle='rgba(255,255,255,.16)';b8curve(c,P,[[-.28,-.42],[-.05,-.52],[.1,-.48],[-.12,-.38]]);c.fill();}else{const yng=o.hairStyle==='anastole';");
 bust8=(new Function('return '+s))();}
// щетина поверх бюста (у bust8 её нет): тень по челюсти
function b8stub(c,x,y,s,a){c.save();c.fillStyle=rgba('#3a2a26',a);c.beginPath();c.moveTo(x-s*.36,y+s*.12);c.quadraticCurveTo(x-s*.3,y+s*.5,x,y+s*.52);c.quadraticCurveTo(x+s*.3,y+s*.5,x+s*.36,y+s*.12);c.quadraticCurveTo(x+s*.2,y+s*.34,x,y+s*.34);c.quadraticCurveTo(x-s*.2,y+s*.34,x-s*.36,y+s*.12);c.fill();c.restore();}
// ---- man8: режим «костюм» ----
{let s=man8.toString();const ok=[];const R=(a,b)=>{ok.push(s.includes(a));s=s.replace(a,b);};
 R("armCol=C.body==='robe'?Q.sleeve:Q.skin","armCol=C.suit?C.suit.jk:C.body==='robe'?Q.sleeve:Q.skin");
 R("if(C.body!=='robe'&&C.body!=='bare')caps(","if(C.body!=='robe'&&C.body!=='bare'&&!C.suit)caps(");
 R("{const a=S(v3lerp(J.pel,J.chest,.32)),w=.13*k*kid","if(!C.suit){const a=S(v3lerp(J.pel,J.chest,.32)),w=.13*k*kid");
 R("if(C.body!=='robe'){const a=v3lerp(J.pel,J.chest,.3)","if(C.body!=='robe'&&!C.suit){const a=v3lerp(J.pel,J.chest,.3)");
 R("else{const a=S(v3lerp(J.pel,J.chest,.2)),hb=","else if(C.body==='robe'){const a=S(v3lerp(J.pel,J.chest,.2)),hb=");
 R("g.fillStyle=torsoCol;fillP(g,p);tp.push(p);}","g.fillStyle=torsoCol;fillP(g,p);tp.push(p);}if(C.suit)m8suit(g,J,S,k*kid,C.suit,fw);");
 if(ok.includes(false))console.error('dl30b: man8 — не нашёл место',ok);
 man8=(new Function('return '+s))();}
function m8suit(g,J,S,k,U,fw){const nb=S(J.neckB),ch=S(J.chest),pe=S(J.pel),hl=S(J.hipL),hr=S(J.hipR),sl=S(J.shL),sr=S(J.shR),front=Math.abs(fw[0])<.55;
  // полы пиджака ниже пояса
  if(!U.nojk){const dn=.13*k;g.fillStyle=U.jk;g.beginPath();g.moveTo(hl[0]-.07*k,hl[1]-.02*k);g.lineTo(hr[0]+.07*k,hr[1]-.02*k);g.lineTo(hr[0]+.075*k,hr[1]+dn);g.lineTo(hl[0]-.075*k,hl[1]+dn);g.closePath();g.fill();}
  if(!front)return;
  const L=(p,q,u)=>[lp(p[0],q[0],u),lp(p[1],q[1],u)],vb=L(ch,pe,.3),a=L(nb,sl,.32),b=L(nb,sr,.32);
  g.fillStyle=U.nojk?mixh(U.skin||'#d6a07a','#6a2a20',.1):U.sh;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...(U.nojk?L(nb,ch,.6):vb));g.closePath();g.fill();
  if(U.tie){const tw=.03*k;g.fillStyle=U.tie;g.beginPath();g.moveTo(nb[0]-tw,nb[1]);g.lineTo(nb[0]+tw,nb[1]);g.lineTo(vb[0]+tw*1.3,vb[1]-.03*k);g.lineTo(vb[0],vb[1]);g.lineTo(vb[0]-tw*1.3,vb[1]-.03*k);g.closePath();g.fill();}
  if(!U.nojk){g.strokeStyle=mixh(U.jk,'#000000',.45);g.lineWidth=Math.max(1,.012*k);g.beginPath();g.moveTo(...a);g.lineTo(...vb);g.lineTo(...b);g.stroke();
    g.fillStyle=mixh(U.jk,'#000000',.45);const bt=L(vb,pe,.4);g.beginPath();g.arc(bt[0],bt[1],.014*k,0,TAU);g.fill();}}
const M8COS={};function m8cos(w){if(M8COS[w])return M8COS[w];const p=BP[w];return M8COS[w]={skin:p.skin,hair:p.hs==='bald'?p.skin:p.hair,tun:p.jk,body:'tun',trous:p.pants,san:'#141114',
  suit:{jk:p.jk,sh:p.sh,tie:p.tie,nojk:p.nojk,skin:p.skin},eye:'#3a2618'};}
// позы целиком: стоит / тянется к тебе / говорит / с телефоном
function b8pose(pose,t,o){const P=p5stand({});const ph=o.ph||0;
  if(pose==='walk')return p5walk(t,{T:1,v:1.1});
  if(pose==='reach'){P.handR=[.28,-1.32,.5];P.elbR=[-.4,.3,.5];P.handL=[.2,-1.1,-.35];}
  else if(pose==='talk'){P.handR=[.3,-1.18+.04*Math.sin(t*3+ph),.25];P.elbR=[-.5,.4,.4];}
  else if(pose==='phone'){P.handR=[.12,-1.5,.12];P.elbR=[-.6,.5,.3];}
  else if(pose==='cross'){P.handR=[.18,-1.18,-.12];P.handL=[.18,-1.16,.12];P.elbR=[-.4,.3,.5];P.elbL=[-.4,.3,-.5];}
  else{P.swL=.04*Math.sin(t*1.7+ph);P.swR=-.04*Math.sin(t*1.7+ph);}
  return P;}
const STYB={
  bust:(c,w,x,y,s,t,o={})=>{const p=BP[w];bust8(c,x,y,s,t,{body:'suit',lino:p.jk,skin:p.skin,hair:p.hair,hairStyle:p.hs,shirt:p.sh,tie:p.tie,nojk:p.nojk,
      blink:o.open===0?1:0,mouth:o.talk||0,talk:o.talk||0,worry:o.mood==='worry'?1:0,stern:o.mood==='angry'?1:0,look:o.look||[0,0],tilt:o.tilt||0,yEnd:3.4,ph:x*.01});
    if(w==='max'||w==='misha')b8stub(c,x,y,s,.08);},
  face:(c,w,x,y,s,t,o={})=>{const p=BP[w];const op=o.open??1;bust8(c,x,y,s,t,{body:'suit',lino:p.jk,skin:p.skin,hair:p.hair,hairStyle:p.hs,shirt:p.sh,tie:p.tie,nojk:p.nojk,
      blink:1-op,worry:o.mood==='worry'?1:0,look:o.look||[0,0],tilt:o.tilt||0,yEnd:2.4});if(w==='max')b8stub(c,x,y,s,.08);},
  full:(c,w,x,y,h,t,o={})=>{const k=h/1.78,P=b8pose(o.pose||'stand',t,o);gsh(c,x,y,k*.4,k*.08,.35);
    man8(c,x,y,k,o.flip?-Math.PI/2+.35:-Math.PI/2-.35,P,m8cos(w),{t,ph:o.ph||0});}};
