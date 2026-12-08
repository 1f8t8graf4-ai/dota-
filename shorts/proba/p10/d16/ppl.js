"use strict";
/* «Духless» v16 — люди на риге Макса (duh10: Макс, шеф, Миша, Вадим, Юля, Лёша; клоун — тот же Макс в гриме).
   Андрей + Gemini (07.12): «туалетных иконок» и «спичек» больше нет — все фигуры в рост только из готового скелета,
   меняются одежда, рост и заливка под силуэт; контровой свет мягкой кромкой.
   PP16.fig(c, кто, P, o) — герой в позе P (единицы рига, как в duh10) стоит бедром в точке o.x, землёй на o.y (пиксели сцены),
   ростом o.h (px). o.flip — смотрит вправо (по умолчанию — влево); o.sil — цвет силуэта; o.rim — цвет контрового света,
   o.rimW — ширина, o.rimU — откуда свет [x,y]; o.dark — притемнить (0..1); o.tint — [цвет, доля]; o.blur — размыть (px);
   o.alpha; o.blink; o.shadow — тень на полу; o.t — время (моргание, кудри клоуна).
   PP16.stand(кто, t, o) — стойка с дыханием; PP16.walk(кто, фаза, o) — шаг на месте без скольжения стоп
   (по сцене героя двигает сама сцена: за полный шаг-цикл он проходит 2·PP16.stride(кто) единиц).
   Проверка: QX='&pt=1' node render.mjs d16 - <папка> shots 1 — лист всех героев и поз. */
const PP16={};
{
const Z=()=>window.D10P;
const BF=[];const bf=i=>{if(!BF[i])BF[i]=mk(W,H);const x=BF[i].getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.clearRect(0,0,W,H);return x;};
PP16.ch=k=>{const Q=Z();if(typeof k!=='string')return k;if(k==='clown'){if(!PP16._cl)PP16._cl=Object.assign({},Q.CHS.max,{nm:'Клоун',clown:1,hk:.86});return PP16._cl;}return Q.CHS[k];};
PP16.stand=(k,t,o={})=>{const ch=PP16.ch(k),br=t*TAU/3.6+(o.ph||0),x=o.hx||0;
  return Object.assign({hx:x,tl:o.tl!=null?o.tl:1.5,hinge:.5,look:o.look||0,br,fn:[x+.14*ch.lk,ch.AH],ff:[x-.12*ch.lk,ch.AH+Z().FAR.gy],
    an:Object.assign({a1:3+.9*Math.sin(br),e:11},o.an||{}),af:Object.assign({a1:-4+.9*Math.sin(br+.6),e:13},o.af||{})},o.P||{});};
PP16.stride=k=>1.75*PP16.ch(k).lk;
PP16.walk=(k,ph,o={})=>{const ch=PP16.ch(k),s=(o.s||1)*PP16.stride(k),A=o.arm!=null?o.arm:20,gy=Z().FAR.gy;
  const foot=q=>{q=((q%1)+1)%1;if(q<.5){const u=q/.5;return{x:-s/2+u*s,y:ch.AH,fr:u<.15?-14*(1-u/.15):u>.8?30*((u-.8)/.2):0};}
    const u=(q-.5)/.5,e=u*u*(3-2*u);return{x:s/2-e*s,y:ch.AH+.3*ch.lk*Math.sin(Math.PI*u),fr:30*(1-Math.min(1,u*3))-14*Math.max(0,(u-.75)/.25)};};
  const n=foot(ph),f=foot(ph+.5),sw=Math.cos(TAU*ph);
  return Object.assign({hx:0,tl:o.tl!=null?o.tl:4,hinge:.5,look:o.look||0,br:ph*TAU,fn:[n.x,n.y],frn:n.fr,ff:[f.x,f.y+gy],frf:f.fr,
    an:{a1:-A*sw,e:16+8*Math.max(0,-sw)},af:{a1:A*sw,e:16+8*Math.max(0,sw)}},o.P||{});};
// клоун: тот же Макс — тёмный костюм, красная «бабочка» и ботинки, белый грим и перчатки, лысая шапочка, рыжие кудри по бокам, красный нос
const CLOWN={suit:['#262935','#171920'],lapel:['#2e3240','#1d2029'],tie:['#d4232c','#931219'],pants:['#23262f','#15171d'],skin:['#f5f1ec','#d7cfc8'],
  hair:['#e36a1f','#a8450f'],hairH:'#f6a052',shoe:['#d3232b','#8f1217'],sole:'#2a1612',brow:'#a8450f'};
function clownOn(){const C=Z().D().C,old={};for(const k in CLOWN)if(k in C){old[k]=C[k];C[k]=CLOWN[k];}return()=>{for(const k in old)C[k]=old[k];};}
function clownFace(g,Q,R,t){const P=a=>a.map(p=>Q.pix(Q.headPt(R,p)));const fill=(a,col)=>{const q=P(a);g.beginPath();g.moveTo(q[0][0],q[0][1]);for(const p of q.slice(1))g.lineTo(p[0],p[1]);g.closePath();g.fillStyle=col;g.fill();};
  const dot=(p,r,col)=>{const q=Q.pix(Q.headPt(R,p)),q1=Q.pix(Q.headPt(R,[p[0]+r,p[1]]));const rr=Math.hypot(q1[0]-q[0],q1[1]-q[1]);g.beginPath();g.arc(q[0],q[1],rr,0,TAU);g.fillStyle=col;g.fill();return[q,rr];};
  // кудри по бокам и сзади
  for(const[x,y,r]of[[.36,.66,.15],[.5,.55,.16],[.56,.36,.15],[.5,.18,.13],[.3,.5,.12],[.44,.82,.12]]){dot([x+.012*Math.sin(t*5+x*9),y],r,CLOWN.hair[1]);dot([x-.02,y+.02],r*.78,CLOWN.hair[0]);}
  // лысая шапочка
  fill([[-.3,.76],[-.32,.9],[-.24,1.04],[-.04,1.13],[.2,1.12],[.4,1.0],[.5,.84],[.4,.78],[.2,.84],[0,.85],[-.18,.8]],'#efe9e2');
  fill([[-.2,1.05],[-.02,1.115],[.18,1.11],[.06,1.08],[-.1,1.05]],'rgba(255,255,255,.55)');
  // красный нос и рот
  const[nq,nr]=dot([-.36,.31],.075,'#d3232b');g.beginPath();g.arc(nq[0]-nr*.3,nq[1]-nr*.35,nr*.32,0,TAU);g.fillStyle='rgba(255,220,220,.75)';g.fill();
  fill([[-.31,.215],[-.24,.2],[-.2,.225],[-.24,.23],[-.3,.235]],'#c8202a');}
PP16.fig=(c,k,P,o={})=>{const Q=Z(),ch=PP16.ch(k),S=o.h/ch.top_y,bx=o.bx??W/2,dx=o.x-bx,cam={S,ox:bx-P.hx*S,oy:o.y,cx:0};   // o.bx — где таз в буфере (рука вперёд не обрезается)
  const g=bf(0);Q.use(g,cam);const R=Q.build(ch,P);const rest=ch.clown?clownOn():null;
  try{if(o.shadow)Q.shadowOf(R,o.shadow);Q.drawPerson(R,{blink:o.blink||0});if(ch.clown)clownFace(g,Q,R,o.t||0);if(o.prop)o.prop(g,R,Q);}finally{if(rest)rest();}
  const fx=p=>{const X=p[0]+dx;return o.flip?[2*o.x-X,p[1]]:[X,p[1]];};R.scr={hn:fx(Q.pix(R.AN.hand.W)),hf:fx(Q.pix(R.AF.hand.W)),dn:R.AN.hand.d,df:R.AF.hand.d,head:fx(Q.pix(R.JA)),S,
    nose:fx(Q.pix(Q.headPt(R,[-.36,.31]))),eye:fx(Q.pix(Q.headPt(R,[-.22,.5]))),top:fx(Q.pix(Q.headPt(R,[0,1.1])))};
  if(o.tint||o.dark){g.globalCompositeOperation='source-atop';if(o.tint){g.globalAlpha=o.tint[1];g.fillStyle=o.tint[0];g.fillRect(0,0,W,H);}
    if(o.dark){g.globalAlpha=o.dark;g.fillStyle=o.darkCol||'#06070b';g.fillRect(0,0,W,H);}g.globalAlpha=1;g.globalCompositeOperation='source-over';}
  if(o.sil){g.globalCompositeOperation='source-in';g.fillStyle=o.sil;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';}
  let rim=null;
  if(o.rim){const u=o.rimU||[0,-1],ux=o.flip?-u[0]:u[0],L=Math.hypot(ux,u[1])||1,w=o.rimW||Math.max(2,o.h*.008),r=bf(1);
    r.drawImage(BF[0],0,0);r.globalCompositeOperation='destination-out';r.drawImage(BF[0],-ux/L*w,-u[1]/L*w);
    r.globalCompositeOperation='source-in';r.fillStyle=o.rim;r.fillRect(0,0,W,H);rim=BF[1];}
  c.save();if(o.alpha!=null)c.globalAlpha=o.alpha;if(o.flip){c.translate(2*o.x,0);c.scale(-1,1);}
  if(o.blur)c.filter=`blur(${o.blur}px)`;c.drawImage(BF[0],dx,0);c.filter='none';
  if(rim){c.globalCompositeOperation='lighter';c.filter=`blur(${Math.max(1,(o.rimW||4)*.35)}px)`;c.drawImage(rim,dx,0);c.filter='none';c.globalAlpha=(o.alpha!=null?o.alpha:1)*.55;c.drawImage(rim,dx,0);}
  c.restore();return R;};
// голова и плечи крупно (профиль): тот же герой, камера ближе — o.h — рост всей фигуры (обрезается кадром)
PP16.bust=(c,k,t,o)=>PP16.fig(c,k,PP16.stand(k,t,{look:o.look||0,an:o.an,af:o.af,P:o.P}),o);
// лист проверки
PP16.test=()=>{DV.sc[1]=(c,u)=>{c.fillStyle='#1b1f27';c.fillRect(0,0,W,H);
  const row=(y,list)=>list.forEach(([k,P,o],i)=>PP16.fig(c,k,P,Object.assign({x:120+i*210,y,h:420,shadow:.6,t:u},o)));
  row(560,[['max',PP16.stand('max',u)],['boss',PP16.stand('boss',u),{sil:'#0c0d12',rim:'#ffd9a8',rimU:[0,-1],rimW:5}],['misha',PP16.stand('misha',u),{sil:'#0c0d12',rim:'#ff7a8a',rimU:[-1,-1],rimW:5}],
    ['vadim',PP16.stand('vadim',u),{sil:'#0c0d12',rim:'#9fd0ff',rimU:[1,-1],rimW:5}],['yulia',PP16.stand('yulia',u),{flip:1}]]);
  row(1060,[0,.125,.25,.375,.5].map(ph=>['max',PP16.walk('max',ph),{}]));
  const pk=Z().poseP(7,Z().CHS.max);const P7=Object.assign({},pk.P,{an:{a1:60,e:20},af:{a1:30,e:20},br:0});
  row(1560,[['clown',PP16.walk('clown',u%1),{}],['clown',P7,{}],['lesha',PP16.stand('lesha',u),{}],['lesha',PP16.walk('lesha',u%1),{sil:'#0b0c10',rim:'#cfe3ff',rimU:[1,-.4],rimW:4}],['yulia',PP16.walk('yulia',u%1),{flip:1,sil:'#0c0d12',rim:'#7fa6ff',rimU:[-1,-.3],rimW:4}]]);};DV.tr[2]=['hard'];};
}
