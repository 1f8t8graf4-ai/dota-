"use strict";
/* «Александр» v5 — голова крупно (02.12, вторая попытка; Gemini/Андрей: «шлем до носа, глаз нет», «шея — пробка», «нос и рот — две чёрточки»,
   «со спины — лысая стёртая морда»). Голова — объём: сечения по высоте (ширина, щёки вперёд, затылок назад) и средняя линия лица
   (лоб → переносица → нос → губы → подбородок), поэтому в профиль виден нос, губы и подбородок, а в анфас — объём через свет.
   Порядок: кожа головы → волосы/шлем целиком → «маска лица» (то, что не закрыто волосами и шлемом) рисуется заново поверх →
   черты → поля шлема, гребень, перья. Глаза поэтому всегда видны под шлемом, а со спины — затылок с волосами.
   Пропорции классические: линия глаз посередине головы, между глазами — глаз, низ носа — посередине между бровью и подбородком,
   рот — на трети от носа до подбородка, уши — от брови до низа носа. Глаз — миндаль, верхнее веко закрывает верх радужки.
   face5(c,x,y,s,t,o): x,y — середина линии глаз, s — высота головы (px). bust5 — шея, плечи и одежда одним силуэтом + face5. */
// y, полуширина, щёки вперёд, затылок назад, средняя линия лица (насколько выступает лоб/нос/губы/подбородок)
const HD5=[[-.5,0,0,0,0],[-.48,.13,.11,.17,.12],[-.44,.24,.22,.3,.23],[-.36,.31,.3,.37,.31],[-.24,.335,.34,.41,.355],[-.12,.34,.36,.42,.38],[-.06,.338,.37,.42,.392],
  [-.02,.336,.372,.415,.372],[.04,.333,.38,.405,.405],[.1,.33,.385,.39,.44],[.16,.322,.39,.37,.47],[.2,.315,.39,.345,.5],[.24,.305,.385,.31,.442],[.28,.295,.38,.27,.425],
  [.32,.28,.372,.22,.432],[.35,.265,.365,.18,.41],[.38,.245,.355,.14,.42],[.42,.21,.345,.09,.38],[.46,.155,.335,.04,.385],[.49,.09,.315,.01,.335],[.5,.04,.29,0,.29]];
const FACE_CRACK=[[-.04,-.55,.2],[-.08,-.42,.3],[-.06,-.3,.35],[-.12,-.18,.37],[-.15,-.07,.38],[-.19,.02,.34],[-.17,.1,.36],[-.22,.2,.34],[-.19,.3,.33]];
// поворот головы → экран. yaw (+ — к нашему правому краю), pitch (+ — кивок вниз), tilt (наклон к плечу)
function hd5P(x,y,s,yaw,pitch,tilt){const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),ct=Math.cos(tilt),st=Math.sin(tilt);
  return (px,py,pz)=>{const X=px*cy+pz*sy,Z=-px*sy+pz*cy,Y=py*cp-Z*sp,Z2=py*sp+Z*cp,xr=X*ct-Y*st,yr=X*st+Y*ct;return [x+xr*s,y+yr*s,Z2];};}
// контур объёма по сечениям: на каждом уровне — крайние точки кольца (и средней линии лица)
function hd5Outline(P,levels,scaleF,keelK){const Ls=[],Rs=[];for(const [y,w,f,b,kl] of levels){let L=null,R=null;const sc=scaleF?scaleF(y):1;
    for(let i=0;i<40;i++){const a=i/40*TAU,xx=w*Math.cos(a)*sc,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*sc,p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}
    if(keelK&&kl){const p=P(0,y,kl*sc);if(p[0]<L[0])L=p;if(p[0]>R[0])R=p;}Ls.push(L);Rs.push(R);}
  return [...Rs,...Ls.reverse()];}
const hd5Lerp=(lv,y)=>{if(y<=lv[0][0])return lv[0];for(let i=1;i<lv.length;i++)if(y<=lv[i][0]){const a=lv[i-1],b=lv[i],u=cl((y-a[0])/(b[0]-a[0]||1),0,1);return a.map((v,k)=>lp(v,b[k],u));}return lv[lv.length-1];};
// поверхность лица в точке (x,y): глубина z на этой высоте (по эллипсу сечения + средняя линия)
function hd5Z(x,y){const [,w,f,,kl]=hd5Lerp(HD5,y),u=cl(Math.abs(x)/(w||1e-3),0,.999),ze=f*Math.sqrt(1-u*u),zk=kl*Math.max(0,1-Math.abs(x)/.1);return Math.max(ze,zk*.98);}

function face5(c,x,y,s,t,o={}){const yaw=o.yaw||0,pitch=o.pitch??-.1,tilt=o.tilt||0,P=hd5P(x,y,s,yaw,pitch,tilt),sy=Math.sin(yaw),cy=Math.cos(yaw);
  const marble=!!o.marble,pale=cl(o.pale||0,0,1),fear=o.fear||0,shock=o.shock||0,sad=o.sad||0,worry=cl((o.worry||0)+fear*.6+sad*.5,0,1.4),frost=o.frost||0;
  let sk=marble?(o.stone||'#d9d2c4'):(o.skin||'#d6a07a');if(pale)sk=mixh(sk,'#b9c4d4',pale*.55);if(frost)sk=mixh(sk,'#a9bcd6',frost*.4);
  const skD=mixh(sk,marble?'#5a5a66':'#4a2232',.42),skL=mixh(sk,'#ffffff',.2),hairC=marble?mixh(sk,'#77757a',.1):(o.hair||'#3a2416'),back=cy<-.28;
  const mouth=cl((o.mouth||0)+shock*.6+fear*.4,0,1),dropY=mouth*.07,LV=HD5.map(l=>l[0]>.33?[l[0]+dropY*(l[0]-.33)/.17,...l.slice(1)]:l);
  const head=pS(hd5Outline(P,LV,null,true),.9),FS={d:marble?.3:.38,h:.2,v:.16,i:.22,ib:s*.06,id:s*.03,r:marble?.22:.32,rb:s*.02,rd:s*.012};
  // уши: сбоку — поверх волос, в анфас — за головой
  const ear=(sd)=>{const e=P(sd*.336,.11,-.03),cen=P(sd*.36,.11,-.06),w2=Math.abs(cen[0]-e[0])+s*.035,h2=.14*s;
    fl(c,pS([[e[0],e[1]-h2],[e[0]+sd*w2*.9*Math.sign(cy||1),e[1]-h2*.75],[e[0]+sd*w2*1.15*Math.sign(cy||1),e[1]-h2*.1],[e[0]+sd*w2*.6*Math.sign(cy||1),e[1]+h2*.95],[e[0],e[1]+h2*.75]],.9),mixh(sk,'#b05a4a',.12),{d:.36,i:.25,ib:s*.02,id:s*.01,r:.18});
    if(s>110){c.strokeStyle=rgba(skD,.45);c.lineWidth=s*.008;c.beginPath();c.ellipse(e[0]+sd*w2*.45*Math.sign(cy||1),e[1],w2*.35,h2*.55,0,0,TAU);c.stroke();}};
  const earZ=sd=>P(sd*.34,.11,0)[2];
  for(const sd of [-1,1])if(earZ(sd)<.12&&earZ(sd)>-.3&&!(o.helm==='hood'||o.helm==='nemes'))ear(sd);
  fl(c,head,sk,FS);
  // волосы (или пусто) и шлем — объёмом поверх всей головы
  const cover=o.helm?'helm':(o.hairStyle==='bald'?null:'hair');
  if(cover==='hair'||(o.helm&&o.hairStyle!=='bald'))hairVol5(c,P,s,t,hairC,o,back);
  if(o.helm===1||o.helm==='boeo')helmVol5(c,P,s,t,o,'dome');
  if(o.helm==='phry'){const hc=o.helmC||'#c48a3a';shell5(c,P,s,a=>{const z=Math.sin(a);return z>0?lp(-.17,.3,Math.pow(Math.abs(Math.cos(a)),1.4)):lp(.3,.12,-z);},1.12,hc,{d:.38,h:.36,i:.2,ib:s*.04,id:s*.02,r:.34,s:[P(-.1,-.35,.3)[0],P(-.1,-.35,.3)[1],s*.1,s*.06,.45]},(y,a)=>y<-.4?[0,0,(-.4-y)*1.2]:[0,0,0]);
    if(o.crest){const q=[];for(let i=0;i<=10;i++){const u=i/10,ph=lp(.3,.95,u)*Math.PI;q.push(P(0,-.1-.68*Math.sin(ph),.62*Math.cos(ph)+(u<.4?(.4-u)*.3:0)));}c.strokeStyle=o.crest;c.lineWidth=s*.11;c.lineCap='round';c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();}}
  if(o.helm==='hood'){shell5(c,P,s,a=>.47,1.1,o.helmC||'#efe2c4',{d:.38,h:.18,i:.22,ib:s*.04,id:s*.02,r:.25});}
  if(o.helm==='nemes'){const sh=shell5(c,P,s,a=>{const z=Math.sin(a);return z>0?lp(-.24,.32,Math.pow(Math.abs(Math.cos(a)),2)):.34;},1.1,o.helmC||'#f0e6cc',{d:.36,h:.22,i:.2,ib:s*.04,id:s*.02,r:.25});
    if(sh&&s>40){c.save();c.clip(sh);c.strokeStyle=rgba(o.stripe||'#2a4a8a',.75);c.lineWidth=s*.03;for(let k=-14;k<14;k++){const a=P(-.6,-.6+k*.07,.4),b=P(.6,-.6+k*.07,.4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();}}
  if(o.beard&&!back)beard5(c,P,s,t,o,mouth,dropY);
  // маска лица: то, что не закрыто — рисуется заново
  if(!back){const mW=o.helm==='hood'?.8:1,topY=o.helm==='hood'?-.2:o.helm==='nemes'?-.23:o.helm?-.17:(o.hairline??-.26);const top=[];for(let i=0;i<=10;i++){const u=i/10,xx=lp(-.34,.34,u)*mW,yy=topY+(o.helm?.01:.07)*Math.pow(Math.abs(xx)/.34,1.6)+(o.helm?0:(o.fringe?.08*(1-Math.abs(xx)/.34):0));top.push(P(xx,yy,hd5Z(xx,yy)+.01));}
    const low=(o.beard?[[.335,.07],[.29,.18],[.19,.28],[.135,.355],[.07,.4],[0,.41],[-.07,.4],[-.135,.355],[-.19,.28],[-.29,.18],[-.335,.07]]:[[.338,.1],[.325,.22],[.29,.33],[.23,.42],[.14,.48],[0,.505],[-.14,.48],[-.23,.42],[-.29,.33],[-.325,.22],[-.338,.1]]).map(([xx0,yy])=>{const xx=xx0*mW;const y2=yy>.33?yy+dropY*(yy-.33)/.17:yy;return P(xx,y2,hd5Z(xx,y2)+.012);});
    const mask=pS([...top,...low],.6);c.save();c.clip(head);fl(c,mask,sk,FS);c.restore();
    c.save();c.clip(head);c.clip(mask);faceFeat5(c,P,s,t,o,{sk,skD,skL,marble,pale,fear,shock,sad,worry,frost,mouth,dropY,hairC,yaw,sy,cy});c.restore();
    if(o.beard){const mp=[[-.14,.34],[-.06,.3],[0,.312],[.06,.3],[.14,.34],[.08,.352],[0,.338],[-.08,.352]].map(([a,b])=>P(a,b,hd5Z(a,b)+.03));if(mp.filter(p=>p[2]>0).length>3)fl(c,pS(mp,.8),o.beard,{d:.3,ib:s*.01,id:s*.005});}}
  for(const sd of [-1,1])if(earZ(sd)>=.12&&!(o.hairStyle==='long')&&!(o.helm==='hood'||o.helm==='nemes'||o.helm==='phry'))ear(sd);
  if(o.helm===1||o.helm==='boeo')helmVol5(c,P,s,t,o,'brim');
  if(o.band){const q=[];for(let i=0;i<=40;i++){const a=i/40*TAU;q.push(P(Math.cos(a)*.37,-.24,Math.sin(a)*.4));}c.strokeStyle=o.band;c.lineWidth=s*.045;c.beginPath();let on=0;q.forEach(p=>{if(p[2]<-.05){on=0;return;}on?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);on=1;});c.stroke();}
  if(o.crown)crown5(c,P,s,yaw,o);
  if(o.laurel)laurel5(c,P,s,yaw,back);
  if(o.crack){c.save();c.clip(head);const q=FACE_CRACK.map(p=>P(p[0],p[1],p[2]));c.strokeStyle=rgba('#4a463e',.78);c.lineWidth=s*.008;c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();
    c.strokeStyle=rgba('#ffffff',.35);c.lineWidth=s*.004;c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0]+s*.005,p[1]):c.moveTo(p[0]+s*.005,p[1]));c.stroke();c.restore();}
  if(frost&&o.breath!==0&&!back){for(let i=0;i<3;i++){const ph=((t*.7+i/3)%1),m=P(0,.36,.55);c.fillStyle=rgba('#e6f0ff',.22*(1-ph)*frost);c.beginPath();c.arc(m[0]+sy*(ph*.2+.05)*s,m[1]-ph*.06*s,(.04+ph*.08)*s,0,TAU);c.fill();}}
  return {P,head};}

// черты лица: тени формы, нос, рот, глаза, брови, морщины, пот, слеза
function faceFeat5(c,P,s,t,o,v){const {sk,skD,skL,marble,fear,shock,sad,worry,frost,mouth,dropY,hairC,sy,cy}=v;
  const shd=(p,rx,ry,a,col=skD)=>{if(p[2]<-.05)return;const m=Math.max(rx,ry);c.save();c.translate(p[0],p[1]);c.scale(rx/m,ry/m);c.fillStyle=RG(c,0,0,0,m,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.fillRect(-m,-m,2*m,2*m);c.restore();};
  // свет сбоку: теневая половина лица мягко (не пополам), глазницы, под скулами, под носом, под губой
  const lx=LT.x||1;{const far=P(-Math.sign(lx)*.3,.1,.25);shd(far,.32*s,.45*s,marble?.22:.26);}
  for(const sd of [-1,1]){shd(P(sd*.165,.0,.33),.12*s,.08*s,marble?.5:.4);shd(P(sd*.24,.24,.28),.1*s,.065*s,.22);}
  shd(P(0,.27,.43),.055*s,.026*s,.42);shd(P(0,.42,.39),.075*s,.03*s,.28);
  if(!marble)for(const sd of [-1,1]){const ck=P(sd*.2,.16,.34);if(ck[2]>0){c.fillStyle=RG(c,ck[0],ck[1],0,.09*s,[[0,rgba('#e0605a',.15)],[1,rgba('#e0605a',0)]]);c.fillRect(ck[0]-.1*s,ck[1]-.1*s,.2*s,.2*s);}}
  if(frost){const ns=P(0,.2,.48);c.fillStyle=RG(c,ns[0],ns[1],0,.07*s,[[0,rgba('#e04a4a',.38*frost)],[1,rgba('#e04a4a',0)]]);c.fillRect(ns[0]-.08*s,ns[1]-.08*s,.16*s,.16*s);for(const sd of [-1,1])shd(P(sd*.2,.16,.34),.08*s,.06*s,.3*frost,'#e05050');}
  // нос: светлая спинка, тень сбоку и снизу, крылья, две ноздри
  const nR=P(0,-.02,.375),nM=P(0,.1,.44),nT=P(0,.2,.5),nB=P(0,.245,.44),aL=P(-.07,.225,.39),aR=P(.07,.225,.39),sdL=lx>0?-1:1;
  {const aS=sdL<0?aL:aR;c.fillStyle=rgba(skD,marble?.3:.34);c.beginPath();c.moveTo(nR[0],nR[1]);c.quadraticCurveTo(lp(nR[0],nT[0],.5)+sdL*.03*s,nM[1],nT[0],nT[1]);c.lineTo(aS[0],aS[1]);c.quadraticCurveTo(lp(aS[0],nR[0],.4)+sdL*.02*s,lp(aS[1],nR[1],.5),nR[0],nR[1]);c.fill();
    c.strokeStyle=rgba(skL,.55);c.lineWidth=s*.014;c.lineCap='round';c.beginPath();c.moveTo(lp(nR[0],nM[0],.4),lp(nR[1],nM[1],.4));c.quadraticCurveTo(nM[0],nM[1],lp(nM[0],nT[0],.8),lp(nM[1],nT[1],.8));c.stroke();
    for(const [a,sd] of [[aL,-1],[aR,1]]){if(a[2]<0)continue;c.strokeStyle=rgba(skD,.6);c.lineWidth=s*.009;c.beginPath();c.moveTo(a[0],a[1]-s*.03);c.quadraticCurveTo(a[0]+sd*s*.02*Math.max(.2,cy),a[1]-s*.005,lp(a[0],nB[0],.4),a[1]+s*.012);c.stroke();}
    c.fillStyle=rgba(marble?'#5a5a64':'#3a1410',.62);for(const a of [aL,aR]){const p=[lp(a[0],nB[0],.5),lp(a[1],nB[1],.6)+s*.004];if(a[2]<-.02)continue;c.beginPath();c.ellipse(p[0],p[1],s*.021*Math.max(.35,Math.abs(cy)),s*.009,0,0,TAU);c.fill();}
    c.fillStyle=rgba(skL,.32);c.beginPath();c.ellipse(nT[0],nT[1]-s*.012,s*.024,s*.016,0,0,TAU);c.fill();}
  // рот: губы (верхняя с «луком», нижняя полнее), открытый — полость, зубы, язык
  {const m0=P(-.105,.345,.37),m1=P(.105,.345,.37),uc=P(0,.325,.43),lc=P(0,.345+dropY*.35,.41),lb=P(0,.378+dropY,.41),cn=(sad*.025+fear*.01)-(o.smile||0)*.02;
    const sq=1-shock*.3-fear*.1,mL=[lp(uc[0],m0[0],sq),m0[1]+cn*s],mR=[lp(uc[0],m1[0],sq),m1[1]+cn*s],wsp=o.whisper?Math.max(0,.012+.014*Math.sin(t*16)*Math.sin(t*5.3))*s*o.whisper:0,op=mouth*s*.075+wsp;
    if(op>s*.005){fl(c,pS([mL,[lp(mL[0],uc[0],.5),uc[1]+s*.01],[uc[0],uc[1]+s*.012],[lp(uc[0],mR[0],.5),uc[1]+s*.01],mR,[lp(mR[0],lc[0],.5),lc[1]+op],[lc[0],lc[1]+op*1.08],[lp(mL[0],lc[0],.5),lc[1]+op]],.7),marble?'#8a8478':'#3a0e12',{flat:1});
      c.fillStyle=marble?'#cfc8bb':'#f1e8de';c.beginPath();c.ellipse(uc[0],uc[1]+s*.015,Math.abs(mR[0]-mL[0])*.3,Math.min(op*.22,s*.016),0,0,TAU);c.fill();
      if(op>s*.03&&!marble){c.fillStyle='#b5464a';c.beginPath();c.ellipse(lc[0],lc[1]+op*.86,Math.abs(mR[0]-mL[0])*.25,op*.24,0,0,TAU);c.fill();}}
    const lipC=marble?mixh(sk,'#8a8478',.22):mixh(sk,'#9a3a3a',.32);
    fl(c,pS([mL,[lp(mL[0],uc[0],.55),uc[1]-s*.003],[uc[0],uc[1]+s*.003],[lp(uc[0],mR[0],.45),uc[1]-s*.003],mR,[uc[0],uc[1]+s*.014]],.6),mixh(lipC,'#000000',.08),{d:.25,ib:s*.006,id:s*.003});
    fl(c,pS([mL,[lp(mL[0],lc[0],.5),lc[1]+op+s*.007],[lb[0],lb[1]+op*.95],[lp(lc[0],mR[0],.5),lc[1]+op+s*.007],mR,[lc[0],lc[1]+op]],.7),mixh(lipC,'#ffffff',.06),{d:.25,h:.22,ib:s*.006,id:s*.003});
    c.strokeStyle=rgba(marble?'#5a5a62':'#3a1010',.6);c.lineWidth=s*.006;c.beginPath();c.moveTo(mL[0],mL[1]);c.quadraticCurveTo(uc[0],uc[1]+s*.014+op*.2,mR[0],mR[1]);c.stroke();
    for(const p of [mL,mR]){c.fillStyle=rgba(skD,.35);c.beginPath();c.arc(p[0],p[1],s*.008,0,TAU);c.fill();}}
  // глаза
  const blink=o.blink!==undefined?o.blink:(()=>{const ph=(t+(o.ph||0)*1.37)%2.9;return ph<.15?Math.sin(ph/.15*Math.PI):0;})();
  const look=o.look||[0,0],lidUp=cl(.3-shock*.42-fear*.36+sad*.18+(o.stern||0)*.1+(o.sleepy||0)*.3,-.15,.7);
  for(const sd of [-1,1]){const ex=sd*.165,ey=.03,ez=.335,cen=P(ex,ey,ez);if(cen[2]<-.02)continue;
    const inn=P(ex-sd*.058,ey+.006,ez+.012),out=P(ex+sd*.068,ey-.002,ez-.03),top=P(ex+sd*.004,ey-.03-(fear+shock)*.02,ez+.012),bot=P(ex-sd*.006,ey+.019+(fear+shock)*.006,ez+.006);
    const wE=Math.hypot(out[0]-inn[0],out[1]-inn[1]),hE=(.05+(fear+shock)*.03)*s;if(wE<s*.01)continue;
    const eye=new Path2D();eye.moveTo(inn[0],inn[1]);eye.bezierCurveTo(lp(inn[0],top[0],.4),top[1]-hE*.12,lp(top[0],out[0],.55),top[1]-hE*.02,out[0],out[1]);
    eye.bezierCurveTo(lp(out[0],bot[0],.45),bot[1]+hE*.05,lp(bot[0],inn[0],.5),bot[1]+hE*.02,inn[0],inn[1]);eye.closePath();
    const lidY=lp(top[1],bot[1],cl(lidUp+blink*.9,0,1));
    if(blink<.92){c.save();c.fillStyle=marble?mixh(sk,'#ffffff',.04):(o.wet?'#f6f0ec':'#ece0d8');c.fill(eye);c.clip(eye);
      const ic=P(ex+look[0]*.032-sd*.004,ey+look[1]*.012+.005,ez+.02),ir=.035*s,pu=ir*(.42-fear*.12);
      if(marble){c.strokeStyle=rgba('#77715f',.7);c.lineWidth=s*.008;c.beginPath();c.arc(ic[0],ic[1],ir,0,TAU);c.stroke();c.fillStyle=rgba('#77715f',.32);c.beginPath();c.arc(ic[0],ic[1],ir*.38,0,TAU);c.fill();}
      else{const ec=o.eyeC||'#4a3220';c.fillStyle=RG(c,ic[0],ic[1],0,ir,[[0,mixh(ec,'#000000',.4)],[.7,ec],[1,mixh(ec,'#000000',.55)]]);c.beginPath();c.arc(ic[0],ic[1],ir,0,TAU);c.fill();c.fillStyle='#0a0504';c.beginPath();c.arc(ic[0],ic[1],pu,0,TAU);c.fill();}
      c.fillStyle=sk;c.fillRect(Math.min(inn[0],out[0])-s*.02,top[1]-s*.07,wE+s*.04,lidY-top[1]+s*.07);
      c.fillStyle=LG(c,0,lidY,0,lidY+hE*.5,[[0,rgba('#2a0e08',.45)],[1,rgba('#2a0e08',0)]]);c.fillRect(Math.min(inn[0],out[0])-s*.02,lidY,wE+s*.04,hE*.55);c.restore();}
    c.strokeStyle=rgba(marble?'#6a665c':'#24100a',.92);c.lineCap='round';c.lineWidth=s*.014;c.beginPath();
    if(blink>.92){c.moveTo(inn[0],inn[1]);c.quadraticCurveTo(lp(inn[0],out[0],.5),bot[1]-hE*.1,out[0],out[1]);}
    else{c.moveTo(inn[0],inn[1]);c.bezierCurveTo(lp(inn[0],top[0],.4),Math.max(top[1]-hE*.12,lidY-hE*.32),lp(top[0],out[0],.55),Math.max(top[1]-hE*.02,lidY-hE*.22),out[0]+sd*s*.006,out[1]-s*.004);}c.stroke();
    c.strokeStyle=rgba(skD,.5);c.lineWidth=s*.007;c.beginPath();c.moveTo(lp(inn[0],top[0],.3),top[1]-hE*.55);c.quadraticCurveTo(top[0],top[1]-hE*.95-(fear+shock)*hE*.2,lp(top[0],out[0],.7),top[1]-hE*.45);c.stroke();
    c.strokeStyle=rgba(o.wet?'#f4e8e4':skD,o.wet?.75:.4);c.lineWidth=s*.005;c.beginPath();c.moveTo(lp(inn[0],bot[0],.25),bot[1]+s*.006);c.quadraticCurveTo(bot[0],bot[1]+s*.014,lp(bot[0],out[0],.8),bot[1]+s*.004);c.stroke();
    const bIn=P(ex-sd*.075,-.04-worry*.035-shock*.045+(o.stern||0)*.014,ez+.04),bMid=P(ex+sd*.01,-.058-shock*.05-worry*.008,ez+.04),bOut=P(ex+sd*.095,-.045-shock*.03+worry*.012,ez);
    const bw=s*(.026+(o.browW||0));fl(c,pS([[bIn[0],bIn[1]+bw*.35],[bMid[0],bMid[1]-bw*.45],[bOut[0],bOut[1]-bw*.1],[bOut[0],bOut[1]+bw*.25],[bMid[0],bMid[1]+bw*.45],[bIn[0],bIn[1]+bw*.7]],.7),marble?mixh(sk,'#6a665c',.25):(o.brow||mixh(hairC,'#000000',.12)),{d:.2,flat:marble});
    if(frost){c.strokeStyle=rgba('#ffffff',.88*frost);c.lineWidth=s*.008;for(let i=0;i<8;i++){const u=i/7,p=[lp(bIn[0],bOut[0],u),lp(bIn[1],bOut[1],u)];c.beginPath();c.moveTo(p[0],p[1]-bw*.3);c.lineTo(p[0]+(H1(i+sd)-.5)*s*.02,p[1]-bw*.95);c.stroke();}
      for(let i=0;i<6;i++){const u=i/5,p=[lp(inn[0],out[0],u),lp(inn[1],out[1],u)-hE*.25];c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]+(H1(i*3+sd)-.5)*s*.012,p[1]+s*.012);c.stroke();}}}
  if(worry>.3&&!marble){c.strokeStyle=rgba(skD,.28*cl(worry,0,1));c.lineWidth=s*.006;for(const yy of [-.2,-.155]){const a=P(-.08,yy,.36),b=P(.08,yy,.36);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),a[1]-s*.012,b[0],b[1]);c.stroke();}}
  if(o.sweat){for(const [px,py,ph] of [[.2,-.2,0],[-.24,-.1,.5],[.27,.03,.25],[-.05,-.22,.75]]){const p=P(px,py+((t*.12+ph)%1)*.08,.34);if(p[2]<0)continue;c.fillStyle=rgba('#ffffff',.65*o.sweat);c.beginPath();c.ellipse(p[0],p[1],s*.009,s*.014,0,0,TAU);c.fill();c.fillStyle=rgba('#7a8aa0',.35*o.sweat);c.beginPath();c.ellipse(p[0]+s*.003,p[1]+s*.006,s*.007,s*.009,0,0,TAU);c.fill();}}
  if(o.tear){const sd=o.tearSide||1,a=P(sd*.13,.06,.35),u=cl(o.tear,0,1),b=P(sd*.15,.06+.3*u,.34);if(a[2]>0){c.strokeStyle=rgba('#dfeefa',.5);c.lineWidth=s*.012;c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5)+sd*s*.01,lp(a[1],b[1],.5),b[0],b[1]);c.stroke();
    c.strokeStyle=rgba('#ffffff',.7);c.lineWidth=s*.004;c.beginPath();c.moveTo(a[0]-s*.002,a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5)+sd*s*.008,lp(a[1],b[1],.5),b[0]-s*.002,b[1]);c.stroke();c.fillStyle=rgba('#ffffff',.75);c.beginPath();c.ellipse(b[0],b[1],s*.009,s*.012,0,0,TAU);c.fill();}}}

// волосы объёмом: оболочка над кожей там, где растут волосы (спереди до линии роста, по бокам до висков, сзади до затылка)
function hairVol5(c,P,s,t,col,o,back){const st=o.hairStyle||'short',nape=st==='long'?.42:st==='persian'?.32:.16,front=o.hairline??-.26;
  const cover=a=>{const z=Math.sin(a),xs=Math.abs(Math.cos(a));if(z>0)return lp(lp(front,.04,xs*xs),front+.05,0)*(1)+(o.fringe?.06*(1-xs):0);return lp(.05,nape,-z);};
  const levels=[];for(let y=-.53;y<=nape+.001;y+=.025)levels.push(y);
  const Ls=[],Rs=[];for(const y of levels){const yc=cl(y,-.5,.5),[,w0,f,b]=hd5Lerp(HD5,yc),w=y<-.5?0:w0;let L=null,R=null;const th=1.07+.04*Math.max(0,-y-.2)+(st==='curly'||st==='anastole'?.03:0);
    for(let i=0;i<48;i++){const a=i/48*TAU;if(y>cover(a))continue;const xx=w*Math.cos(a)*th,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*th,p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}
    if(L){Ls.push(L);Rs.push(R);}}
  const vol=pS([...Rs,...Ls.reverse()],.85);fl(c,vol,col,{d:.36,h:.22,v:.15,i:.2,ib:s*.04,id:s*.02,r:.28,rb:s*.016,rd:s*.01});
  // пряди: дуги по объёму + кудри у линии роста
  if(s>80){c.save();c.clip(vol);c.lineCap='round';for(let i=0;i<22;i++){const a0=H1(i*3.7)*TAU,y0=-.5+H1(i*5.3)*.55,[,w,f,b]=hd5Lerp(HD5,y0),p0=P(w*Math.cos(a0)*1.08,y0,(Math.sin(a0)>0?f:b)*Math.sin(a0)*1.08),p1=P(w*Math.cos(a0+.25)*1.1,y0+.08,(Math.sin(a0+.25)>0?f:b)*Math.sin(a0+.25)*1.1);
      if(p0[2]<-.1&&!back)continue;c.strokeStyle=rgba(mixh(col,i%3?'#000000':'#ffffff',i%3?.35:.22),.5);c.lineWidth=s*(.008+.006*H1(i));c.beginPath();c.moveTo(p0[0],p0[1]);c.quadraticCurveTo(lp(p0[0],p1[0],.5)+s*.025,lp(p0[1],p1[1],.5)-s*.015,p1[0],p1[1]);c.stroke();}c.restore();}
  if(!back&&s>60){const curl=st==='curly'||st==='anastole';for(let i=0;i<=12;i++){const u=i/12,xx=lp(-.33,.33,u),yy=front+.07*Math.pow(Math.abs(xx)/.34,1.6)+(o.fringe?.08*(1-Math.abs(xx)/.34):0)+(st==='anastole'&&Math.abs(xx)<.07?-.05:0),p=P(xx,yy,hd5Z(xx,yy)+.03);
      if(p[2]<.05)continue;const up2=st==='anastole'&&Math.abs(xx)<.07,dir=(xx<0?-1:1)*(.35+.4*H1(i*2.3)),L2=s*(curl?.06:.045)*(up2?1.3:1);c.save();c.translate(p[0],p[1]-s*.01);c.rotate(up2?Math.PI+dir*.4:dir*.6);
        fl(c,pS([[-L2*.32,-L2*.25],[L2*.32,-L2*.25],[L2*.12,L2*.55],[0,L2*.9],[-L2*.1,L2*.5]],.9),mixh(col,'#ffffff',(i%3)*.04),{d:.3,h:.2,ib:s*.01,id:s*.005});c.strokeStyle=rgba(mixh(col,'#000000',.38),.45);c.lineWidth=s*.005;c.beginPath();c.moveTo(0,-L2*.15);c.quadraticCurveTo(L2*.08,L2*.3,0,L2*.75);c.stroke();c.restore();}}}

// борода объёмом: от висков по щекам вокруг рта и вниз ниже подбородка
function beard5(c,P,s,t,o,mouth,dropY){const col=o.beard,st=o.beardStyle||'short',L=st==='long'?.3:st==='persian'?.26:.06;
  const grow=(a,y)=>{const z=Math.sin(a),xs=Math.cos(a);if(z<-.25)return false;if(y<lp(.06,.26,cl(z*1.3,0,1)))return false;if(z>.55&&y<.36&&Math.abs(xs)<.42)return false;return true;};
  const Ls=[],Rs=[];for(let y=.06;y<=.5+L;y+=.02){const yy=Math.min(y,.5),dy=y>.33?dropY*(Math.min(y,.5)-.33)/.17:0,[,w,f]=hd5Lerp(HD5,yy),ex=y>.5?(1-(y-.5)/(L||1)*.75):1;let Lp=null,Rp=null;
    for(let i=0;i<48;i++){const a=i/48*TAU;if(!grow(a,y))continue;const th=1.06+(y>.36?.06:0),xx=w*Math.cos(a)*th*ex,zz=Math.max(0,f*Math.sin(a))*th*ex+(y>.5?(y-.5)*.3:0),p=P(xx,y+dy,zz);if(!Lp||p[0]<Lp[0])Lp=p;if(!Rp||p[0]>Rp[0])Rp=p;}
    if(Lp){Ls.push(Lp);Rs.push(Rp);}}
  if(Ls.length<3)return;const bp=pS([...Rs,...Ls.reverse()],.8);
  // вырез вокруг рта (если видно лицо)
  c.save();
  fl(c,bp,col,{d:.36,h:.2,v:.15,i:.2,ib:s*.03,id:s*.015,r:.24,rb:s*.012,rd:s*.008});
  if(s>80){c.save();c.clip(bp);c.strokeStyle=rgba(mixh(col,'#000000',.4),.5);c.lineWidth=s*.007;c.lineCap='round';const rows=st==='persian'?7:4;for(let r=0;r<rows;r++)for(let i=0;i<9;i++){const u=(i+.5)/9,yy=.36+r*((L+.12)/rows),p=P(lp(-.28,.28,u)*(yy>.5?.7:1),yy+(yy>.33?dropY*(Math.min(yy,.5)-.33)/.17:0),hd5Z(lp(-.28,.28,u),Math.min(yy,.5))+.04);if(p[2]<-.02)continue;
      if(st==='persian'){c.beginPath();c.arc(p[0],p[1],s*.017,0,Math.PI*1.5);c.stroke();}else{c.beginPath();c.moveTo(p[0],p[1]-s*.02);c.quadraticCurveTo(p[0]+s*.012,p[1],p[0],p[1]+s*.022);c.stroke();}}c.restore();}
  c.restore();}
// оболочка поверх головы (капюшон, платок, фригийский шлем): rim(a) — до какой высоты покрывает при угле a; ext(y,a) — добавка объёма
function shell5(c,P,s,rim,th,col,F,ext,ymax){const Ls=[],Rs=[];for(let y=-.62;y<=(ymax??.5);y+=.022){const [,w,f,b]=hd5Lerp(HD5,cl(y,-.5,.5));let L=null,R=null;const wy=y<-.5?Math.sqrt(Math.max(0,1-((y+.5)/.13)**2)):1;
    for(let i=0;i<48;i++){const a=i/48*TAU;if(y>rim(a))continue;const e=ext?ext(y,a):[0,0,0],xx=w*Math.cos(a)*th*wy+e[0],zz=(Math.sin(a)>0?f:b)*Math.sin(a)*th*wy+e[2],p=P(xx,y+e[1],zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}if(L){Ls.push(L);Rs.push(R);}}
  if(Ls.length<2)return null;const sh=pS([...Rs,...Ls.reverse()],.85);fl(c,sh,col,F||{d:.38,h:.3,i:.2,ib:s*.04,id:s*.02,r:.3});return sh;}
// шлем Александра (беотийский): бронзовый купол выше бровей, широкие поля, высокий красный гребень, два белых пера
function helmVol5(c,P,s,t,o,part){const hc=o.helmC||'#cf973e',fr=o.frost||0,rim=a=>{const z=Math.sin(a);return z>0?lp(-.17,-.1,Math.abs(Math.cos(a))):lp(-.1,.02,-z);};
  const feather=sd=>{const sp=[[.41,-.36,-.04],[.47,-.6,-.1],[.49,-.86,-.2],[.45,-1.06,-.32]],w=[.02,.075,.07,.03],pts=sp.map(q=>P(sd*q[0],q[1],q[2]));
    const Lf=[],Rf=[];for(let i=0;i<pts.length;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,ww=w[i]*s;Lf.push([pts[i][0]+nx*ww,pts[i][1]+ny*ww]);Rf.push([pts[i][0]-nx*ww,pts[i][1]-ny*ww]);}
    const fp=pS([pts[0],...Lf.slice(1),[pts[3][0]+(pts[3][0]-pts[2][0])*.4,pts[3][1]+(pts[3][1]-pts[2][1])*.4],...Rf.slice(1).reverse()],.9);fl(c,fp,o.wings||'#f3eee6',{d:.22,h:.25,i:.15,ib:s*.02,id:s*.01,r:.25});
    if(s>90){c.save();c.clip(fp);c.strokeStyle=rgba('#a8988a',.4);c.lineWidth=s*.005;for(let i=1;i<10;i++){const u=i/10,k=Math.min(pts.length-2,Math.floor(u*3)),f=u*3-k,p=[lp(pts[k][0],pts[k+1][0],f),lp(pts[k][1],pts[k+1][1],f)];c.beginPath();c.moveTo(p[0]-s*.06,p[1]+s*.025);c.lineTo(p[0],p[1]);c.lineTo(p[0]+s*.06,p[1]+s*.025);c.stroke();}c.restore();}};
  const ring=(r,y0,dy)=>{const q=[];for(let i=0;i<40;i++){const a=i/40*TAU;q.push(P(Math.cos(a)*r,y0+(dy?dy(a):0),Math.sin(a)*r*1.06));}return q;};
  if(part==='dome'){
    // поля сзади и дальнее перо — под куполом
    for(const sd of [-1,1])if(P(sd*.4,-.4,0)[2]<-.02)feather(sd);
    const brim=ring(.5,-.1,a=>{const z=Math.sin(a);return z>0?lp(-.06,0,Math.abs(Math.cos(a))):lp(0,.1,-z);});fl(c,pS(brim,.9),mixh(hc,'#000000',.18),{d:.4,h:.3,ib:s*.02,id:s*.01,r:.3});
    const Ls=[],Rs=[];for(let y=-.62;y<=.03;y+=.025){const [,w,f,b]=hd5Lerp(HD5,Math.max(y,-.5));let L=null,R=null,wy=y<-.5?w*Math.sqrt(Math.max(0,1-((y+.5)/.12)**2)):w;
      for(let i=0;i<48;i++){const a=i/48*TAU;if(y>rim(a))continue;const th=1.13,xx=(y<-.5?wy:w)*Math.cos(a)*th,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*th*(y<-.5?wy/(w||1):1),p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}if(L){Ls.push(L);Rs.push(R);}}
    const dome=pS([...Rs,...Ls.reverse()],.85),hl=P(-.12,-.38,.3);fl(c,dome,hc,{d:.38,h:.38,v:.12,i:.2,ib:s*.04,id:s*.02,r:.36,rb:s*.02,rd:s*.012,s:[hl[0],hl[1],s*.13,s*.07,.5]});
    if(s>80){c.save();c.clip(dome);c.strokeStyle=rgba('#7a4a14',.35);c.lineWidth=s*.012;c.beginPath();ring(.38,-.2,a=>{const z=Math.sin(a);return z>0?0:.05*(-z);}).forEach((p,i)=>{if(p[2]<0)return;i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);});c.stroke();c.restore();}
    // гребень: по средней линии от лба к затылку
    // гребень: основание на куполе (по дуге средней линии), верх — грива конского волоса, сзади спадает
    const cbS=(xo)=>{const cb=[],ct=[];for(let i=0;i<=14;i++){const u=i/14,ph=lp(.22,.9,u)*Math.PI,r0=.6,hh=.17*Math.sin(Math.PI*Math.min(1,u*1.25))+.03;
      cb.push(P(xo*(1-u*.3),-.08-r0*Math.sin(ph),r0*Math.cos(ph)));ct.push(P(xo*.6,-.08-(r0+hh)*Math.sin(ph)+(u>.8?(u-.8)*.6:0),(r0+hh)*Math.cos(ph)));}return [cb,ct];};
    const [cbA,ctA]=cbS(-.045),[cbB,ctB]=cbS(.045),cb=cbA,ct=ctA;
    for(const [b2,t2] of [[cbA,ctA],[cbB,ctB]])fl(c,pS([...b2,...t2.slice().reverse()],.8),o.crest||'#c0262e',{d:.36,h:.22,i:.2,ib:s*.03,id:s*.015,r:.25});
    const top2=pS([...ctA,...ctB.slice().reverse()],.8);fl(c,top2,mixh(o.crest||'#c0262e','#ffffff',.05),{d:.3,h:.25});
    const crP=pS([...cbB,...ctB.slice().reverse()],.8);fl(c,crP,o.crest||'#c0262e',{d:.36,h:.22,i:.2,ib:s*.03,id:s*.015,r:.25});
    c.save();c.clip(crP);c.strokeStyle=rgba('#4a0a10',.4);c.lineWidth=s*.008;for(let i=0;i<=14;i++){c.beginPath();c.moveTo(cb[i][0],cb[i][1]);c.lineTo(ct[i][0]+(H1(i)-.5)*s*.02,ct[i][1]);c.stroke();}
    c.strokeStyle=rgba('#ff8a8a',.25);c.lineWidth=s*.006;for(let i=0;i<14;i+=2){c.beginPath();c.moveTo(lp(cb[i][0],ct[i][0],.2),lp(cb[i][1],ct[i][1],.2));c.lineTo(lp(cb[i+1][0],ct[i+1][0],.9),lp(cb[i+1][1],ct[i+1][1],.9));c.stroke();}c.restore();}
  if(part==='brim'){// передняя кромка полей поверх лба (выше бровей) и ближнее перо
    const outer=ring(.5,-.1,a=>{const z=Math.sin(a);return z>0?lp(-.06,0,Math.abs(Math.cos(a))):lp(0,.1,-z);}),inner=ring(.37,-.15,a=>{const z=Math.sin(a);return z>0?lp(-.02,.05,Math.abs(Math.cos(a))):.1;});
    const q=[];for(let i=0;i<40;i++)if(outer[i][2]>-.02)q.push(outer[i]);const q2=[];for(let i=39;i>=0;i--)if(inner[i][2]>-.02)q2.push(inner[i]);
    if(q.length>3)fl(c,pS([...q,...q2],.8),hc,{d:.36,h:.34,ib:s*.02,id:s*.01,r:.32});
    for(const sd of [-1,1])if(P(sd*.4,-.4,0)[2]>=-.02)feather(sd);
    if(fr){c.strokeStyle=rgba('#ffffff',.85*fr);c.lineWidth=s*.012;c.lineCap='round';for(let i=0;i<40;i++){const p=outer[i];if(p[2]<0)continue;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]+(H1(i*2.3)-.5)*s*.03,p[1]+s*(.015+.025*H1(i*5.1)));c.stroke();}
      c.fillStyle=rgba('#f4f8ff',.55*fr);for(let i=0;i<14;i++){const a=H1(i*1.7)*Math.PI,p=P(Math.cos(a)*.36,-.3-H1(i*2.9)*.25,Math.sin(a)*.3);c.beginPath();c.arc(p[0],p[1],s*(.012+.012*H1(i)),0,TAU);c.fill();}}}}
function crown5(c,P,s,yaw,o){const gc=o.crownC||'#e2b440',N=32,bot=[],top=[];for(let i=0;i<N;i++){const a=i/N*TAU;bot.push(P(Math.cos(a)*.35,-.28,Math.sin(a)*.35));top.push(P(Math.cos(a)*.38,-.82,Math.sin(a)*.38));}
  // видимый контур цилиндра: крайние точки + передние половины колец
  let li=0,ri=0;for(let i=0;i<N;i++){if(bot[i][0]<bot[li][0])li=i;if(bot[i][0]>bot[ri][0])ri=i;}
  const front=i=>bot[i][2]>=0,arc=(ring)=>{const q=[];for(let k=0;k<=N;k++){const i=(ri+k)%N;q.push(ring[i]);if(i===li)break;}return q;};
  const fb=arc(bot),ft=arc(top);const body=pS([...fb,...ft.slice().reverse()],.4);fl(c,body,gc,{d:.38,h:.38,i:.2,ib:s*.03,id:s*.015,r:.32});
  const tl=pS(top,.6);fl(c,tl,mixh(gc,'#5a3a10',.35),{d:.2});
  c.fillStyle=mixh(gc,'#000000',.15);for(let i=0;i<N;i+=2){const p=top[i];if(p[2]<-.05)continue;c.fillRect(p[0]-s*.03,p[1]-s*.075,s*.06,s*.075);}
  c.strokeStyle=rgba('#7a4a10',.55);c.lineWidth=s*.014;for(const yy of [-.36,-.72]){c.beginPath();let st2=0;for(let i=0;i<=N;i++){const a=i/N*TAU,p=P(Math.cos(a)*.36,yy,Math.sin(a)*.36);if(p[2]<0){st2=0;continue;}st2?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);st2=1;}c.stroke();}
  c.fillStyle='#c0262e';for(let i=0;i<N;i+=4){const a=i/N*TAU,p=P(Math.cos(a)*.37,-.54,Math.sin(a)*.37);if(p[2]<.02)continue;c.beginPath();c.arc(p[0],p[1],s*.022,0,TAU);c.fill();}}
function laurel5(c,P,s,yaw,back){for(let i=0;i<22;i++){const a=i/22*TAU,p=P(Math.cos(a)*.36,-.28-.04*Math.sin(a*2),Math.sin(a)*.36);if(p[2]<-.05)continue;c.save();c.translate(p[0],p[1]);c.rotate(a*.5+.6);fl(c,pE(0,0,s*.042,s*.017),'#c9a63a',{d:.3,h:.32});c.restore();}}

/* ---------- бюст: шея, трапеции, плечи и грудь одним объёмом (сечения, как у головы) — любой ракурс; одежда — тем же объёмом ниже ключиц ---------- */
// y, полуширина, грудь вперёд, спина назад, —, сдвиг центра назад (в долях высоты головы)
const BODY5=[[.26,.19,.17,.19,0,-.02],[.4,.2,.16,.2,0,-.04],[.52,.205,.15,.21,0,-.06],[.6,.26,.17,.23,0,-.08],[.68,.42,.22,.28,0,-.1],[.76,.64,.28,.32,0,-.12],
  [.84,.78,.36,.36,0,-.13],[.95,.76,.44,.4,0,-.13],[1.1,.72,.48,.42,0,-.12],[1.35,.68,.48,.42,0,-.1],[1.65,.64,.45,.4,0,-.1],[1.98,.62,.42,.38,0,-.1]];
function bodyOutline5(P,lv,y0,sc=1){const Ls=[],Rs=[];for(const [y,w,f,b,,z0] of lv){if(y<y0)continue;let L=null,R=null;for(let i=0;i<40;i++){const a=i/40*TAU,xx=w*Math.cos(a)*sc,zz=(Math.sin(a)>0?f:b)*Math.sin(a)*sc+z0,p=P(xx,y,zz);if(!L||p[0]<L[0])L=p;if(!R||p[0]>R[0])R=p;}Ls.push(L);Rs.push(R);}return [...Rs,...Ls.reverse()];}
function bust5(c,x,y,s,t,o={}){
  // цельный бюст: плоские цвета в один слой, один свет и одна кромка по силуэту (матовое 2D)
  if(!o.raw&&!window.FLAT5&&!o.shaded&&typeof formFlat==='function'){const q=Object.assign({},o,{raw:1});formFlat(c,[x-s*1.45,y-s*1.25,x+s*1.45,y+s*2.1],g=>bust5(g,x,y,s,t,q),Object.assign({d:.28,h:.08,v:.12,i:.24,r:.4,ib:s*.06,id:s*.03,rb:s*.02,rd:s*.015,ao:.22,aoBlur:Math.max(1,s*.02),aoOff:s*.01,fade:o.fade===false?null:[y+s*1.5,y+s*2.05]},o.light||{}));return;}
const br=Math.sin(t*1.9+(o.ph||0))*s*.006,yaw=o.yaw||0,by=o.bodyYaw??yaw*.45,PB=hd5P(x,y+br,s,by,o.bodyPitch??-.06,0),cbY=Math.cos(by);
  let sk=o.marble?(o.stone||'#d9d2c4'):(o.skin||'#d6a07a');if(o.pale)sk=mixh(sk,'#b9c4d4',o.pale*.55);if(o.frost)sk=mixh(sk,'#a9bcd6',o.frost*.4);
  // руки: дельта и плечо — отдельным объёмом; дальняя рука — за торсом, ближняя — перед
  const armZ=sd=>PB(sd*.82,1.3,-.06)[2],arm=(sd)=>{const pts=[[sd*.8,.92,-.08],[sd*.86,1.15,-.06],[sd*.88,1.5,-.04],[sd*.88,2.0,-.02]].map(q=>PB(...q)),rad=[.21,.215,.19,.175].map(r=>r*s*2);
    const ap=pL(pts.map(p=>[p[0],p[1]]),rad,.9);fl(c,ap,sk,{d:.38,h:.14,i:.22,ib:s*.05,id:s*.025,r:.3,rb:s*.016,rd:s*.01});
    if(!o.marble&&o.body!=='robe'&&o.body!=='toga'){const sl=pL(pts.slice(0,3).map(p=>[p[0],p[1]]),rad.slice(0,3).map(r=>r*1.08),.6);c.save();c.clip(sl);const cut=PB(sd*.88,1.45,-.04);fl(c,pR(cut[0]-s,cut[1]-s*1.5,s*2,s*1.5,0),o.body==='cuir'?(o.tun||'#7a2a3a'):(o.tun||'#b81e2a'),{d:.36,h:.18,ib:s*.03,id:s*.015});c.restore();}
    if(!o.marble&&(o.body==='robe'||o.body==='toga')){const sl=pL(pts.map(p=>[p[0],p[1]]),rad.map(r=>r*1.1),.6);fl(c,sl,o.body==='robe'?(o.sleeves||o.robe||'#6a2a6a'):(o.toga||'#efe8dc'),{d:.36,h:.2,ib:s*.04,id:s*.02,r:.25});}};
  for(const sd of [-1,1])if(armZ(sd)<-.02)arm(sd);
  const body=pS(bodyOutline5(PB,BODY5,0),.8);fl(c,body,sk,{d:.38,h:.14,v:.12,i:.22,ib:s*.05,id:s*.025,r:.3,rb:s*.016,rd:s*.01});
  // мышцы шеи и ключицы — тонко; тень под подбородком — по линии челюсти
  c.save();c.clip(body);if(!o.marble){c.strokeStyle=rgba('#4a2018',.16);c.lineWidth=s*.012;for(const sd of [-1,1]){const a=PB(sd*.14,.36,.12),b=PB(sd*.04,.7,.14);if(a[2]>-.05){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.3),lp(a[1],b[1],.6),b[0],b[1]);c.stroke();}
      const k1=PB(sd*.08,.74,.2),k2=PB(sd*.5,.8,.18);if(k1[2]>-.05){c.beginPath();c.moveTo(k1[0],k1[1]);c.quadraticCurveTo(lp(k1[0],k2[0],.5),k1[1]+s*.03,k2[0],k2[1]);c.stroke();}}}
  const PH=hd5P(x,y+br*.5,s,yaw,o.pitch??-.1,o.tilt||0),jaw=[[-.29,.33],[-.23,.42],[-.14,.48],[0,.505],[.14,.48],[.23,.42],[.29,.33]].map(([a,b])=>PH(a,b,hd5Z(a,b)));
  c.fillStyle=rgba(o.marble?'#4a4a52':'#3a1420',.4);c.beginPath();jaw.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=jaw.length-1;i>=0;i--)c.lineTo(jaw[i][0],jaw[i][1]+s*.11);c.closePath();c.filter=`blur(${Math.max(1,s*.025)}px)`;c.fill();c.filter='none';c.restore();
  // одежда: тот же объём ниже ключиц, чуть шире
  const bodyC=o.marble?sk:(o.body==='cuir'?(o.cuir||'#c9963e'):o.body==='robe'?(o.robe||'#6a2a6a'):o.body==='toga'?(o.toga||'#efe8dc'):(o.lino||'#efe6d4'));
  const cloth0=pS(bodyOutline5(PB,BODY5.map(l=>l[0]===.76?[.8,...l.slice(1)]:l),.76,1.015),.8),nl=PB(0,.74,.12),cut=new Path2D();cut.rect(-1e4,-1e4,3e4,3e4);cut.ellipse(nl[0],nl[1],s*.3*Math.max(.35,Math.abs(cbY)),s*.13,0,0,TAU);
  const cloth=new Path2D();cloth.addPath(cloth0);cloth.b=cloth0.b;c.save();c.clip(cut,'evenodd');fl(c,cloth,bodyC,{d:.36,h:.22,v:.2,i:.2,ib:s*.05,id:s*.025,r:.3,rb:s*.02,rd:s*.012});c.restore();
  c.save();c.clip(cut,'evenodd');c.clip(cloth);
  if(o.body==='lino'&&!o.marble){c.fillStyle=o.trim||'#b81e2a';for(const yy of [1.6]){const q=[];for(let i=0;i<=20;i++){const a=i/20*Math.PI,p=PB(-Math.cos(a)*.72,yy,Math.sin(a)*.48-.1);q.push(p);}c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=q.length-1;i>=0;i--)c.lineTo(q[i][0],q[i][1]+s*.04);c.fill();}}
  if(o.body==='cuir'&&!o.marble){c.strokeStyle=rgba('#5a3410',.4);c.lineWidth=s*.014;for(const sd of [-1,1]){const p=PB(sd*.24,1.15,.48);if(p[2]<0)continue;c.beginPath();c.ellipse(p[0],p[1],s*.21*Math.max(.3,Math.abs(cbY)),s*.12,0,.2,Math.PI-.2);c.stroke();}}
  if(o.scale&&!o.marble){for(let r=0;r<11;r++)for(let i=-12;i<=12;i++){const u=i/12*Math.PI/2+(r%2)*.06,p=PB(Math.sin(u)*1.05,.92+r*.09,Math.cos(u)*.5-.1);if(p[2]<0)continue;c.fillStyle=mixh(bodyC,'#000000',.1+.08*((i+r)%2));c.beginPath();c.arc(p[0],p[1],s*.055,0,Math.PI);c.fill();c.strokeStyle=rgba('#ffffff',.12);c.lineWidth=s*.006;c.beginPath();c.arc(p[0],p[1],s*.05,.2,Math.PI-.2);c.stroke();}}
  if(o.body==='robe'&&!o.marble){const a=PB(0,.82,.42),b=PB(0,1.98,.44);if(a[2]>0){c.strokeStyle=o.trim||'#d6a43a';c.lineWidth=s*.14*Math.max(.3,Math.abs(cbY));c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();for(let i=0;i<5;i++){c.fillStyle=rgba('#f6e2a0',.8);const p=PB(0,.95+i*.2,.46);c.beginPath();c.arc(p[0],p[1],s*.03,0,TAU);c.fill();}}}
  if(o.body==='toga'&&!o.marble){c.strokeStyle=rgba('#7a6a50',.26);c.lineWidth=s*.02;for(let i=0;i<5;i++){const a=PB(-.95+i*.1,.85,.2),b=PB(.5,1.95,.4);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),lp(a[1],b[1],.35),b[0],b[1]);c.stroke();}}
  if(o.marble){c.strokeStyle=rgba('#7a746a',.3);c.lineWidth=s*.016;for(let i=0;i<5;i++){const a=PB(-.95+i*.12,.86,.2),b=PB(.6,1.95,.4);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.5),lp(a[1],b[1],.3),b[0],b[1]);c.stroke();}}
  c.restore();
  for(const sd of [-1,1])if(armZ(sd)>=-.02)arm(sd);
  // плечевые клапаны льняного панциря лежат по плечу
  if(o.cloak&&!o.marble){for(const sd of [-1,1]){const a=PB(sd*.55,.8,-.2),b=PB(sd*1.08,.92,-.1),cc=PB(sd*1.12,1.98,-.2),d=PB(sd*.75,1.98,-.38),e=PB(sd*.6,1.2,-.4);if(PB(sd*1,1.2,0)[2]<-.2&&Math.abs(cbY)<.5)continue;fl(c,pS([a,b,cc,d,e],.8),o.cloak,{d:.4,h:.18,i:.22,ib:s*.04,id:s*.02,r:.25});}
    const pin=PB(.62,.84,.3);if(pin[2]>0)fl(c,pE(pin[0],pin[1],s*.065,s*.065),'#e3b040',{d:.3,h:.4,s:[pin[0]-s*.02,pin[1]-s*.02,s*.025,s*.025,.6]});}
  return face5(c,x,y+br*.5,s,t,o);}
