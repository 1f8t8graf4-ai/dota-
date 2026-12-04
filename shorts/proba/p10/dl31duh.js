"use strict";
/* dl31duh — Макс другого Claude (people12/anime-cel/src/duh8.js) внутри stage БЕЗ правок: голова, шея, костюм — как приняты (v8.7–v9.0).
   Наружу — его функции; у других героев меняются только цвета (костюм, рубашка, галстук, волосы, кожа).
   DUH31.ready — промис. */
const DUH31={f:null,C0:null};
DUH31.ready=(async()=>{const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  let b=src.slice(src.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));
  b=b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'');
  b='let G;'+b+';return {standFront,walker,sitSide,headFront,headSide,office,halfBody,walkState,room,bg,C,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m},HS};';
  DUH31.f=new Function('W','H',b)(W,H);DUH31.C0=JSON.parse(JSON.stringify(DUH31.f.C));})();
// герои: только цвета (и шире у шефа). Макс — без изменений.
const P31={
  max:{},
  boss:{w:1.16,hair:['#c6c9cf','#9a9da4'],hairH:'#e2e4e8',brow:'#8e9198',skin:['#e3b598','#c4917a'],skinD:'#ad7f69',ear:'#d6a68b',lip:'#93604f',
    suit:['#24282f','#16191f'],lapel:['#2b3038','#1b1e24'],seam:'#111317',pants:['#22262d','#15181d'],tie:['#8a1c26','#5a1018']},
  misha:{hair:['#d9a888','#bb8b6d'],hairH:'#eac3a7',brow:'#4a3022',skin:['#e2ac8c','#c28e70'],skinD:'#ad7a5e',ear:'#d49d7f',
    suit:['#efece6','#c9c4ba'],lapel:['#f6f4ef','#d2cdc3'],seam:'#b0aa9e',shirt:['#efece6','#c9c4ba'],tie:['#efece6','#d8d3c9'],pants:['#1c1d22','#111216']},
  vadim:{hair:['#d9b56e','#ad8746'],hairH:'#f0d498',brow:'#a07f46',skin:['#f2c8aa','#d4a286'],skinD:'#bf8d72',ear:'#e6b394',
    suit:['#24314a','#172036'],lapel:['#2c3b58','#1a2440'],seam:'#121a2c',shirt:['#b6cfea','#88a4c6'],tie:['#1c2235','#0f131f'],pants:['#202a40','#151c2e']},
  col1:{hair:['#4a3020','#2e1d12'],suit:['#3a3f4a','#25282f'],lapel:['#41475a','#2a2e38'],tie:['#26324c','#161e30']},
  col2:{hair:['#5c5856','#3c3836'],skin:['#dfb193','#c0907a'],suit:['#23272f','#15181d'],lapel:['#2a2f38','#1a1d23'],tie:['#6a1f28','#401218']},
  col3:{hair:['#6a4a34','#462f20'],skin:['#efc4a6','#d29f84'],suit:['#2b3446','#191f2b'],lapel:['#323d52','#1d2432'],shirt:['#d6e2f0','#a6b4c6'],tie:['#7a5a2a','#4e3818']}};
var per31;per31=function(c,w,x,y,h,t=0,o={}){const D=DUH31.f;D.setG(c);D.mode('cel');const C=D.C;Object.assign(C,JSON.parse(JSON.stringify(DUH31.C0)));const p=P31[w]||{};for(const k in p)if(k!=='w')C[k]=p[k];
  const S=h/7.5,br=1+.006*Math.sin(t*2.1+x*.013);c.save();c.translate(x,y);c.scale((p.w||1)*(o.flip?-1:1),br);c.translate(-x,-y);D.pos(x,y,S);
  if(o.side)D.sitSide();else D.standFront();c.restore();};
// Миша — лысый: отдельная копия модели, где шапка волос заменена гладким черепом (у Макса голова не тронута)
DUH31.readyB=DUH31.ready.then(async()=>{const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  let b=src.slice(src.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));b=b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'');
  const i0=b.indexOf('    // волосы — шапка на всём черепе'),i1=b.indexOf('  function sideNeck(');if(i0<0||i1<0)console.error('dl31duh: не нашёл волосы');
  const BALD=`    const SK=[[.355,.53,true],[.40,.66],[.418,.82],[.38,.97],[.22,1.06],[0,1.08],[-.22,1.06],[-.38,.97],[-.418,.82],[-.40,.66],[-.355,.53,true],[-.34,.62],[-.2,.66],[0,.67],[.2,.66],[.34,.62]];
    RIMOK = { x0: .3, y1: 1.2 }; cel(SK, C.skin, .04, .02); RIMOK = false;
    fill([[-.2,.98],[-.06,1.045],[.05,1.04],[-.13,.95]], 'rgba(255,255,255,.22)');
  }
`;b=b.slice(0,i0)+BALD+b.slice(i1);
  b='let G;'+b+';return {standFront,headFront,C,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m}};';
  DUH31.fb=new Function('W','H',b)(W,H);DUH31.fb.C0=JSON.parse(JSON.stringify(DUH31.fb.C));});
P31.misha.bald=1;P31.misha.hair=['#e2ac8c','#c28e70'];
per31=function(c,w,x,y,h,t=0,o={}){const p=P31[w]||{},D=p.bald&&DUH31.fb?DUH31.fb:DUH31.f,C0=D===DUH31.f?DUH31.C0:D.C0;D.setG(c);D.mode('cel');const C=D.C;Object.assign(C,JSON.parse(JSON.stringify(C0)));
  for(const k in p)if(k!=='w'&&k!=='bald')C[k]=p[k];
  const S=h/7.5,br=1+.006*Math.sin(t*2.1+x*.013);c.save();c.translate(x,y);c.scale((p.w||1)*(o.flip?-1:1),br);c.translate(-x,-y);D.pos(x,y,S);
  if(o.side&&D.sitSide)D.sitSide();else D.standFront();c.restore();};
