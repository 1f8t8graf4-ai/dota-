"use strict";
/* dl30c — люди «Духless» в стиле примера Андрея (TikTok «Vecna vs Slender Man», 04.12): простая мультяшка — большая голова,
   крупные белые глаза с точкой, густые брови, плоский цвет и одна мягкая тень, руки и ноги трубками, кисть-варежка.
   Похожесть — по фото героев: Макс (тёмные растрёпанные волосы, щетина, пиджак на белой рубашке без галстука),
   Шеф (седой, зачёс назад, морщины, костюм и бордовый галстук), Миша (лысый, щетина, белая рубашка нараспашку, крупный),
   Вадим (светлый зачёс набок, голубая рубашка, тёмный галстук, синий костюм).
   CC.head(c,who,x,y,s,o) — центр головы (x,y), s — высота головы; CC.full(c,who,x,y,h,t,o) — стопы в (x,y), рост h. */
const CC={};
CC.P={
  max:{sk:'#e8b896',hair:'#2e2019',hs:'messy',stub:.5,jk:'#23262e',sh:'#f1efe9',tie:null,pants:'#1c1e24',brow:'#2a1c15',eye:'#4a3426',w:1},
  boss:{sk:'#e2ae90',hair:'#b9bcc2',hs:'grey',stub:0,jk:'#2b2f38',sh:'#ecebe6',tie:'#7a1c26',pants:'#22252c',brow:'#9a9da4',eye:'#3a3a3a',w:1.06,old:1},
  misha:{sk:'#e0a585',hair:null,hs:'bald',stub:.6,jk:null,sh:'#f2f0ea',tie:null,pants:'#1a1a20',brow:'#3a2a20',eye:'#3a2a1e',w:1.14},
  col1:{sk:'#e6b08e',hair:'#4a3020',hs:'side',stub:0,jk:'#3a3f4a',sh:'#e6ebf1',tie:'#26324c',pants:'#2a2e36',brow:'#3a2618',eye:'#3a2a20',w:1.04},
  col2:{sk:'#dcaa8a',hair:'#3e3b3a',hs:'grey',stub:0,jk:'#23272f',sh:'#e9edf2',tie:'#6a1f28',pants:'#1c1e24',brow:'#2a2624',eye:'#2a2a2a',w:.98},
  col3:{sk:'#f0c8a8',hair:'#5a4030',hs:'messy',stub:.2,jk:'#2b3446',sh:'#d4e0ee',tie:null,pants:'#20283a',brow:'#3a2a20',eye:'#4a3a2a',w:.96},
  vadim:{sk:'#f0c2a2',hair:'#d9b56a',hs:'side',stub:0,jk:'#26324a',sh:'#a9c6e6',tie:'#1e2436',pants:'#1e2536',brow:'#b08a48',eye:'#4a6080',w:1}};
const cmix=(a,b,k)=>mixh(a,b,k);
function ccE(c,x,y,rx,ry,col){c.fillStyle=col;c.beginPath();c.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),0,0,TAU);c.fill();}
// голова: (x,y) центр, s — высота (от подбородка до макушки без волос ≈ s)
CC.head=function(c,who,x,y,s,o={}){const P=CC.P[who],sk=P.sk,skD=cmix(sk,'#6a3020',.3),u=s/2,op=o.open??1,lk=o.look||[0,0],talk=o.talk||0,yaw=o.yaw||0;
  c.save();c.translate(x,y);if(o.tilt)c.rotate(o.tilt);
  const W0=u*(P.hs==='bald'?.96:.9)*P.w;
  // уши
  for(const sd of [-1,1]){ccE(c,sd*W0*.98+yaw*u*.1,u*.08,u*.16,u*.22,cmix(sk,'#b06040',.12));ccE(c,sd*W0*.98+yaw*u*.1,u*.08,u*.08,u*.13,skD);}
  // череп: шире книзу, челюсть
  const face=new Path2D();face.moveTo(-W0*.86,-u*.55);face.bezierCurveTo(-W0*.95,-u*1.06,W0*.95,-u*1.06,W0*.86,-u*.55);
  face.bezierCurveTo(W0*1.04,-u*.05,W0*.98,u*.62,W0*.62,u*.9);face.bezierCurveTo(W0*.3,u*1.08,-W0*.3,u*1.08,-W0*.62,u*.9);face.bezierCurveTo(-W0*.98,u*.62,-W0*1.04,-u*.05,-W0*.86,-u*.55);
  c.fillStyle=sk;c.fill(face);
  c.save();c.clip(face);c.fillStyle=skD;c.globalAlpha=.55;c.beginPath();c.ellipse(W0*1.15,u*.1,W0*.55,u*1.4,0,0,TAU);c.fill();c.globalAlpha=1;
  if(P.stub){c.fillStyle=rgba('#4a3a36',.2*P.stub);c.beginPath();c.moveTo(-W0*.95,u*.3);c.quadraticCurveTo(-W0*.5,u*.46,-W0*.22,u*.48);c.quadraticCurveTo(0,u*.44,W0*.22,u*.48);c.quadraticCurveTo(W0*.5,u*.46,W0*.95,u*.3);c.lineTo(W0,u*1.2);c.lineTo(-W0,u*1.2);c.fill();}
  if(P.hs==='bald'){c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.ellipse(-W0*.3,-u*.72,W0*.35,u*.16,-.3,0,TAU);c.fill();}
  c.restore();
  // глаза: белок, зрачок, веко (open 0..1)
  const ey=-u*.02,ex=W0*.38,er=u*.2*(o.big||1);
  for(const sd of [-1,1]){const cx=sd*ex+yaw*u*.12;ccE(c,cx,ey,er*.82,er,'#ffffff');
    if(op>.02){c.save();c.beginPath();c.ellipse(cx,ey,er*.82,er,0,0,TAU);c.clip();ccE(c,cx+lk[0]*er*.4,ey+lk[1]*er*.4+er*.05,er*.38,er*.44,'#17110e');ccE(c,cx+lk[0]*er*.4-er*.12,ey+lk[1]*er*.4-er*.1,er*.1,er*.1,'#ffffff');
      // веко сверху
      c.fillStyle=cmix(sk,'#6a3020',.12);c.fillRect(cx-er,ey-er*1.05,er*2,er*2.1*(1-op));c.restore();}
    else{c.strokeStyle=cmix(sk,'#3a1a10',.6);c.lineWidth=u*.035;c.lineCap='round';c.beginPath();c.moveTo(cx-er*.75,ey+er*.15);c.quadraticCurveTo(cx,ey+er*.45,cx+er*.75,ey+er*.15);c.stroke();}
    if(op>.02&&op<1){c.strokeStyle=cmix(sk,'#3a1a10',.55);c.lineWidth=u*.03;c.beginPath();const ly=ey-er*1.05+er*2.1*(1-op);c.moveTo(cx-er*.8,ly);c.lineTo(cx+er*.8,ly);c.stroke();}}
  // мешки и морщины у шефа
  if(P.old){c.strokeStyle=rgba('#7a4a3a',.45);c.lineWidth=u*.02;for(const sd of [-1,1]){c.beginPath();c.moveTo(sd*ex-er*.6,ey+er*1.25);c.quadraticCurveTo(sd*ex,ey+er*1.45,sd*ex+er*.6,ey+er*1.25);c.stroke();}
    c.beginPath();c.moveTo(-W0*.45,-u*.5);c.lineTo(W0*.45,-u*.5);c.moveTo(-W0*.35,-u*.6);c.lineTo(W0*.35,-u*.6);c.stroke();}
  // брови: по настроению
  const m=o.mood||'neutral',bw=u*.085;c.fillStyle=P.brow;
  for(const sd of [-1,1]){const cx=sd*ex+yaw*u*.12,inr=m==='worry'?-u*.09:m==='angry'?u*.08:m==='smirk'&&sd>0?-u*.06:0;
    c.beginPath();c.moveTo(cx+sd*er*1.0,ey-er*1.35);c.quadraticCurveTo(cx,ey-er*1.62,cx-sd*er*.95,ey-er*1.32+inr);c.lineTo(cx-sd*er*.95,ey-er*1.32+inr+bw);c.quadraticCurveTo(cx,ey-er*1.62+bw*1.1,cx+sd*er*1.0,ey-er*1.35+bw);c.closePath();c.fill();}
  // нос
  c.fillStyle=skD;c.beginPath();c.moveTo(yaw*u*.15-u*.02,u*.1);c.quadraticCurveTo(yaw*u*.15+u*.12,u*.34,yaw*u*.15-u*.05,u*.38);c.quadraticCurveTo(yaw*u*.15-u*.12,u*.36,yaw*u*.15-u*.08,u*.32);c.fill();
  // рот
  const my=u*.6,mw=u*.24;c.fillStyle='#4a1c18';
  if(talk>.05){c.beginPath();c.ellipse(yaw*u*.1,my,mw*.7,u*.04+talk*u*.12,0,0,TAU);c.fill();c.fillStyle='#c25a5a';c.beginPath();c.ellipse(yaw*u*.1,my+talk*u*.06,mw*.45,talk*u*.05,0,0,TAU);c.fill();}
  else{c.strokeStyle='#4a1c18';c.lineWidth=u*.035;c.lineCap='round';c.beginPath();if(m==='smirk'){c.moveTo(-mw*.8,my+u*.02);c.quadraticCurveTo(0,my+u*.05,mw,my-u*.07);}else if(m==='worry'){c.moveTo(-mw*.7,my+u*.04);c.quadraticCurveTo(0,my-u*.03,mw*.7,my+u*.04);}else{c.moveTo(-mw*.7,my);c.quadraticCurveTo(0,my+u*.04,mw*.7,my);}c.stroke();}
  if(o.blood){c.fillStyle='#c0141c';c.fillRect(-u*.05,u*.38,u*.05,u*.2*o.blood);}
  // волосы
  if(P.hs==='messy'){c.fillStyle=P.hair;const H=new Path2D();H.moveTo(-W0*1.0,-u*.25);H.bezierCurveTo(-W0*1.12,-u*1.0,-W0*.4,-u*1.32,W0*.2,-u*1.24);H.bezierCurveTo(W0*.9,-u*1.2,W0*1.12,-u*.8,W0*1.0,-u*.25);
    H.lineTo(W0*.86,-u*.45);H.lineTo(W0*.7,-u*.5);H.lineTo(W0*.55,-u*.42);H.lineTo(W0*.35,-u*.56);H.lineTo(W0*.1,-u*.4);H.lineTo(-W0*.12,-u*.55);H.lineTo(-W0*.35,-u*.38);H.lineTo(-W0*.55,-u*.52);H.lineTo(-W0*.8,-u*.42);H.closePath();c.fill(H);
    c.fillStyle=cmix(P.hair,'#ffffff',.12);for(const [a,b] of [[-.6,-1.08],[-.1,-1.18],[.4,-1.1]]){c.beginPath();c.moveTo(W0*a,u*b);c.lineTo(W0*(a+.25),u*(b-.12));c.lineTo(W0*(a+.18),u*(b+.08));c.fill();}}
  else if(P.hs==='grey'){c.fillStyle=P.hair;c.beginPath();c.moveTo(-W0*.98,-u*.1);c.bezierCurveTo(-W0*1.08,-u*.95,-W0*.3,-u*1.2,W0*.1,-u*1.16);c.bezierCurveTo(W0*.8,-u*1.12,W0*1.1,-u*.8,W0*.98,-u*.1);c.lineTo(W0*.86,-u*.4);c.bezierCurveTo(W0*.6,-u*.82,-W0*.6,-u*.86,-W0*.86,-u*.4);c.closePath();c.fill();
    c.strokeStyle=cmix(P.hair,'#5a5e66',.4);c.lineWidth=u*.02;for(let i=0;i<5;i++){c.beginPath();c.moveTo(-W0*.6+i*W0*.3,-u*.85);c.quadraticCurveTo(-W0*.4+i*W0*.3,-u*1.05,W0*.0+i*W0*.25,-u*1.1);c.stroke();}}
  else if(P.hs==='side'){c.fillStyle=P.hair;c.beginPath();c.moveTo(-W0*.98,-u*.2);c.bezierCurveTo(-W0*1.1,-u*1.0,-W0*.3,-u*1.3,W0*.3,-u*1.22);c.bezierCurveTo(W0*.95,-u*1.12,W0*1.1,-u*.7,W0*.98,-u*.2);c.lineTo(W0*.9,-u*.48);
    c.bezierCurveTo(W0*.5,-u*.72,-W0*.1,-u*.66,-W0*.42,-u*.82);c.lineTo(-W0*.5,-u*.62);c.lineTo(-W0*.86,-u*.45);c.closePath();c.fill();c.fillStyle=cmix(P.hair,'#fff6d8',.35);c.beginPath();c.ellipse(W0*.1,-u*1.0,W0*.45,u*.08,-.2,0,TAU);c.fill();}
  c.restore();};
// человек целиком: стопы в (x,y), рост h; голова ≈ 0.25 роста (мультяшно); t — время; o.pose: stand|walk|reach|talk|point; o.flip — смотрит влево
CC.full=function(c,who,x,y,h,t,o={}){const P=CC.P[who],s=h*.25,u=s,b=P.w;c.save();c.translate(x,y);if(o.flip)c.scale(-1,1);
  const pose=o.pose||'stand',ph=(o.ph||0),wk=pose==='walk'?Math.sin(t*7.5+ph):0,br=Math.sin(t*2.2+ph)*u*.015;
  const hipY=-h*.42,shY=-h*.72+br,hw=u*.36*b,sw=u*.56*b;
  const jk=P.jk||P.sh,jkD=cmix(jk,'#000000',.32),pants=P.pants,pD=cmix(pants,'#000000',.35);
  const tube=(pts,w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.beginPath();pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();};
  const shoe=(fx,fy,a)=>{c.save();c.translate(fx,fy);c.rotate(a);ccE(c,u*.08,-u*.06,u*.22,u*.1,'#141114');c.restore();};
  // тень на полу
  c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.ellipse(0,0,u*.75*b,u*.12,0,0,TAU);c.fill();
  // ноги анфас: шаг — колено поднимается, стопа отрывается (идёт на камеру)
  const leg=(sd,lift,far)=>{const hx=sd*hw*.5,fy=-Math.max(0,lift)*h*.07,ky=hipY+h*.2-Math.max(0,lift)*h*.05,kx=hx+sd*u*.02;
    tube([[hx,hipY],[kx,ky],[hx+sd*u*.04,fy-u*.06]],u*.3*b,far?pD:pants);shoe(hx+sd*u*.04,fy,0);};
  leg(-1,wk,true);leg(1,-wk,false);
  // руки: a — от вертикали наружу, e — сгиб локтя (наружу +); o.arms=[[aL,eL],[aR,eR]] задаёт позу явно
  const AP={stand:[[.1,-.15],[.1,-.15]],walk:[[.12+wk*.12,-.2],[.12-wk*.12,-.2]],talk:[[.1,-.15],[.35+Math.sin(t*3+ph)*.12,-1.9]],reach:[[.5,-.2],[1.35,-.15]],
    point:[[.1,-.15],[1.5,0]],phone:[[.1,-.15],[.25,-2.5]],shrug:[[.7,-1.6],[.7,-1.6]],cross:[[.15,-2.3],[.15,-2.3]]}[pose]||[[.1,-.15],[.1,-.15]];
  const arm=(sd,far)=>{const [a,e]=(o.arms||AP)[sd<0?0:1],sx=sd*sw*.86,sy=shY+u*.12,L1=h*.16,L2=h*.15;
    const E=[sx+sd*Math.sin(a)*L1,sy+Math.cos(a)*L1],Hn=[E[0]+sd*Math.sin(a+e)*L2,E[1]+Math.cos(a+e)*L2];
    tube([[sx,sy],E,Hn],u*.27*b,far?jkD:jk);ccE(c,Hn[0],Hn[1]+u*.04,u*.13,u*.15,far?cmix(P.sk,'#000',.2):P.sk);
    if(pose==='phone'&&sd>0){c.save();c.translate(Hn[0],Hn[1]);c.rotate(.15);c.fillStyle='#101216';c.fillRect(-u*.09,-u*.32,u*.18,u*.34);c.fillStyle='#5ab0ff';c.fillRect(-u*.07,-u*.29,u*.14,u*.27);c.restore();}};
  arm(-1,true);
  // корпус: пиджак (или рубашка), V-ворот, галстук
  const body=new Path2D();body.moveTo(-sw,shY+u*.08);body.quadraticCurveTo(-sw*1.02,shY-u*.02,-sw*.7,shY-u*.05);body.lineTo(sw*.7,shY-u*.05);body.quadraticCurveTo(sw*1.02,shY-u*.02,sw,shY+u*.08);
  body.lineTo(hw*1.1,hipY+u*.05);body.lineTo(-hw*1.1,hipY+u*.05);body.closePath();c.fillStyle=jk;c.fill(body);
  c.save();c.clip(body);c.fillStyle=jkD;c.globalAlpha=.6;c.fillRect(sw*.25,shY-u,sw*2,h);c.globalAlpha=1;
  c.fillStyle=P.sh;c.beginPath();c.moveTo(-u*.22,shY-u*.06);c.lineTo(u*.22,shY-u*.06);c.lineTo(0,shY+u*(P.jk?.62:.3));c.closePath();c.fill();
  if(P.tie){c.fillStyle=P.tie;c.beginPath();c.moveTo(-u*.05,shY);c.lineTo(u*.05,shY);c.lineTo(u*.07,shY+u*.5);c.lineTo(0,shY+u*.6);c.lineTo(-u*.07,shY+u*.5);c.closePath();c.fill();}
  if(P.jk){c.strokeStyle=cmix(jk,'#000',.5);c.lineWidth=u*.03;c.beginPath();c.moveTo(-u*.22,shY-u*.05);c.lineTo(0,shY+u*.62);c.lineTo(u*.22,shY-u*.05);c.stroke();ccE(c,u*.04,shY+u*.8,u*.03,u*.03,cmix(jk,'#000',.5));}
  else{c.strokeStyle=cmix(P.sh,'#8a8a90',.5);c.lineWidth=u*.025;c.beginPath();c.moveTo(0,shY+u*.3);c.lineTo(0,hipY);c.stroke();}
  c.restore();
  // шея
  ccE(c,0,shY-u*.12,u*.17*b,u*.16,cmix(P.sk,'#6a3020',.18));
  if(o.flip)c.scale(-1,1);
  CC.head(c,who,0,shY-u*.56,s,{...o,look:o.look||[0,0]});
  if(o.flip)c.scale(-1,1);
  arm(1,false);
  c.restore();};
// бюст: голова в (x,y) высотой s, тело ниже края
CC.bust=function(c,who,x,y,s,t,o={}){const h=s/.25;CC.full(c,who,x,y+h*.86,h,t,o);};
