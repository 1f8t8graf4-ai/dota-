"use strict";
/* «Александр» v3 — люди в рост на скелете (02.12; Андрей: «убери всех васянов пейнтских»). Кости — как в принятой пробе 20.11
   (shorts/ep/vpr/30-rig.js, «10/10»): таз → корпус → шея → голова, плечо → локоть → кисть, бедро → колено → стопа (обратная кинематика,
   стопа стоит на полу). Поверх костей — одежда и лицо в одном языке с генералами: плоский цвет, мягкий тон, резкий край.
   Один меч Александра на весь ролик — swordA(): тёмные ножны с золотыми кольцами, золотая гарда, навершие с красным камнем. */
const D4={};
const MB={torso:108,neck:12,head:35,uarm:62,farm:56,thigh:92,shin:90,foot:26};
const dirA=(a,L)=>[Math.sin(a)*L,Math.cos(a)*L],add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
function ikL(hip,ank,a,b){let dx=ank[0]-hip[0],dy=ank[1]-hip[1],d=Math.hypot(dx,dy);const dm=(a+b)*.999;if(d>dm){dx*=dm/d;dy*=dm/d;d=dm;ank=[hip[0]+dx,hip[1]+dy];}
  const th=Math.atan2(dx,dy),al=Math.acos(cl((a*a+d*d-b*b)/(2*a*d),-1,1));return [add(hip,dirA(th+al,a)),ank];}

/* ---------- меч Александра: один и тот же везде ---------- */
// x,y — середина гарды, ang — направление клинка/ножен (рад, 0 — вправо), L — длина ножен, k — масштаб, sheathed — в ножнах
function swordA(c,x,y,ang,k,o={}){c.save();c.translate(x,y);c.rotate(ang);c.scale(k,k);
  if(o.blade){fl(c,pP([[6,-7],[o.blade,-2.5],[o.blade+18,0],[o.blade,2.5],[6,7]]),'#dfe6f0',{d:.25,r:.3,rc:'#ffffff'});c.fillStyle='rgba(255,255,255,.55)';c.fillRect(10,-1.2,o.blade-8,1.4);}
  else{fl(c,pR(4,-8,o.L||150,16,8),'#2a1a14',{d:.3});c.fillStyle='#e3b040';for(const xx of [.25,.62])c.fillRect(4+(o.L||150)*xx,-8.5,7,17);fl(c,pE(4+(o.L||150),0,7,7.5),'#e3b040',{d:.3});}
  fl(c,pR(-4,-17,8,34,3),'#e3b040',{d:.3,s:[-2,-10,1.5,8,.45]});
  fl(c,pR(-74,-5.5,70,11,5),'#3a2216',{d:.3});c.strokeStyle='rgba(18,8,4,.55)';c.lineWidth=1.6;for(let i=0;i<8;i++){c.beginPath();c.moveTo(-70+i*8.4,-5.5);c.lineTo(-66+i*8.4,5.5);c.stroke();}
  fl(c,pE(-80,0,8.5,8.5),'#e3b040',{d:.3,s:[-83,-3,2.4,2.4,.6]});fl(c,pE(-80,0,4.2,4.2),'#c0202a',{d:.2,s:[-81.5,-1.5,1.4,1.4,.8]});
  c.restore();}

/* ---------- человек в рост ---------- */
// P — поза {pel,lean,neck,shL,elL,shR,elR,ankL,ankR,ftL,ftR}; s — масштаб (рост ≈ 420·s); o — костюм:
// skin, tun (туника), tunL (длина), arm ('skin'|цвет рукава), lino (белый линоторакс с птеругами), cape, hair, beard, helm ('crest'|'alex'|'phryg'|null),
// plume, kilt (египтянин), dark (силуэт), spear, sword ('hip'|'hand'), shield, kid (ребёнок: голова крупнее), face ('side'|'front')
function man3(c,P,s,o={}){const sk=o.dark?'#120c12':(o.skin||'#d4a070'),skf=o.dark?'#0a060a':mixh(sk,'#000000',.3),tun=o.dark?'#120c12':(o.lino?'#efe6d6':(o.tun||'#efe8dc'));
  const hs=o.kid?1.12:1,top=add(P.pel,dirA(Math.PI-P.lean,MB.torso*s)),sh=add(P.pel,dirA(Math.PI-P.lean,(MB.torso-8)*s)),hd=add(top,dirA(Math.PI-P.lean-P.neck,(MB.neck*.6+MB.head*hs*1.05)*s));
  const leg=side=>{const ank=side?P.ankR:P.ankL,[kn,an]=ikL(P.pel,ank,MB.thigh*s,MB.shin*s),fa=side?P.ftR:P.ftL;return {kn,an,ft:add(an,[Math.cos(fa)*MB.foot*s,-Math.sin(fa)*MB.foot*s])};};
  const arm=(a,e)=>{const el=add(sh,dirA(a,MB.uarm*s));return {el,wr:add(el,dirA(a+e,MB.farm*s))};};
  const lL=leg(0),lR=leg(1),aL=arm(P.shL,P.elL),aR=arm(P.shR,P.elR),F={d:.26,i:.14,ib:7*s,id:3*s,r:.08};
  const boots=o.boots,legD=(l,far)=>{const col=far?skf:sk;fl(c,pL([P.pel,l.kn,l.an],[21*s,19*s,16*s],.3),col,F);
    if(boots){fl(c,pL([[lp(l.kn[0],l.an[0],.25),lp(l.kn[1],l.an[1],.25)],l.an],[19.5*s,17*s],.3),far?mixh(boots,'#000000',.3):boots,F);}
    fl(c,pL([l.an,l.ft],[15*s,12*s],.5),far?mixh(skf,'#000000',.25):(boots||mixh(sk,'#4a2818',.3)),F);
    if(!o.dark&&!boots){c.strokeStyle=far?'rgba(30,14,8,.55)':'rgba(60,30,14,.8)';c.lineWidth=2.6*s;c.beginPath();for(const u of [.8,.92]){const p=[lp(l.kn[0],l.an[0],u),lp(l.kn[1],l.an[1],u)];c.moveTo(p[0]-8.5*s,p[1]);c.lineTo(p[0]+8.5*s,p[1]+2*s);}c.stroke();}};
  const armD=(a,far)=>{const sl=o.arm&&o.arm!=='skin',col=far?(sl?mixh(o.arm,'#000000',.3):skf):(sl?o.arm:sk);fl(c,pL([sh,a.el,a.wr],[18*s,17*s,15.5*s],.9),col,F);if(sl)fl(c,pE(a.wr[0],a.wr[1],8*s,8.5*s),far?skf:sk,F);};
  legD(lL,1);armD(aL,1);
  if(o.cape){const w=Math.sin((o.t||0)*3+(o.ph||0)),cl2=(o.capeL||150)*s,p0=add(sh,[-4*s,-6*s]);
    fl(c,pS([p0,add(p0,[-22*s,40*s]),add(P.pel,[-(30+8*w)*s,cl2*.45]),add(P.pel,[-(26+14*w)*s,cl2]),add(P.pel,[(2+6*w)*s,cl2*.96]),add(P.pel,[10*s,20*s]),add(sh,[12*s,-2*s])],.6),o.cape,{d:.35,i:.18,ib:8*s,id:4*s});}
  legD(lR,0);
  // туника прямоугольником до колена, пояс
  const a=Math.atan2(top[0]-P.pel[0],-(top[1]-P.pel[1])),L=Math.hypot(top[0]-P.pel[0],top[1]-P.pel[1]),tw=(o.kid?50:58)*s,hem=(o.tunL??52)*s;
  c.save();c.translate(P.pel[0],P.pel[1]);c.rotate(a);
  if(o.kilt){fl(c,pR(-tw/2+3*s,-L-4*s,tw-6*s,L,12*s),sk,F);fl(c,pP([[-tw/2-2*s,-6*s],[tw/2+2*s,-6*s],[tw/2+6*s,hem*.75],[-tw/2-6*s,hem*.75]]),'#f2ece0',F);c.fillStyle='#e3b040';c.fillRect(-tw/2-2*s,-9*s,tw+4*s,5*s);}
  else{fl(c,pR(-tw/2,-L-4*s,tw,L+hem,9*s),tun,F);
    if(o.lino){c.fillStyle='rgba(176,36,36,.95)';for(let i=0;i<5;i++)c.fillRect(-tw/2+i*tw/5+1.2*s,hem*.15,tw/5-2.4*s,hem*.85);c.fillStyle='#d8b060';c.fillRect(-tw/2,-2*s,tw,5*s);}
    else if(o.belt!==0){c.fillStyle=o.dark?'#120c12':(o.beltC||'#9aa0aa');c.fillRect(-tw/2,-L*.18,tw,4.5*s);}
    if(!o.dark){c.fillStyle='rgba(0,0,0,.07)';c.fillRect(-tw/2,-L*.18+4.5*s,tw*.18,L*.18+hem-4.5*s);c.fillStyle='rgba(255,255,255,.08)';c.fillRect(tw*.25,-L,tw*.12,L+hem);}}
  c.restore();
  if(o.sword==='hip'){const hp=add(P.pel,dirA(Math.PI-P.lean,22*s));swordA(c,hp[0]+12*s,hp[1],Math.PI*.8,s*.6,{L:150});}
  armD(aR,0);
  if(o.spear){const w=aR.wr,an=o.spear.a??-.06,ln=(o.spear.l||330)*s;c.strokeStyle='#3a2216';c.lineWidth=4.2*s;c.lineCap='round';c.beginPath();c.moveTo(w[0]-Math.sin(an)*ln*.36,w[1]+Math.cos(an)*ln*.36);c.lineTo(w[0]+Math.sin(an)*ln*.64,w[1]-Math.cos(an)*ln*.64);c.stroke();
    const tp=[w[0]+Math.sin(an)*ln*.64,w[1]-Math.cos(an)*ln*.64];c.fillStyle='#e2e8f2';c.beginPath();c.moveTo(tp[0]+Math.sin(an)*20*s,tp[1]-Math.cos(an)*20*s);c.lineTo(tp[0]+Math.cos(an)*5*s,tp[1]+Math.sin(an)*5*s);c.lineTo(tp[0]-Math.cos(an)*5*s,tp[1]-Math.sin(an)*5*s);c.closePath();c.fill();}
  if(o.sword==='hand'){const w=aR.wr;swordA(c,w[0],w[1],(o.swA??-.6),s*.62,{blade:120});}
  if(o.cup){const w=aR.wr;c.save();c.translate(w[0],w[1]);c.rotate(o.cup);fl(c,pP([[-9*s,-14*s],[9*s,-14*s],[7*s,9*s],[-7*s,9*s]]),'#c8a050',{});c.restore();}
  if(o.shield){const sp=add(sh,dirA(Math.PI*.55,30*s));fl(c,pE(sp[0]-10*s,sp[1]+24*s,32*s,32*s),o.shield,{d:.3});c.strokeStyle='rgba(80,40,10,.7)';c.lineWidth=3*s;c.beginPath();c.arc(sp[0]-10*s,sp[1]+24*s,26*s,0,TAU);c.stroke();}
  head3(c,hd[0],hd[1],MB.head*hs*s,P.lean+P.neck+(o.tilt||0),o);}
function head3(c,x,y,r,tilt,o){c.save();c.translate(x,y);c.rotate(tilt);const sk=o.dark?'#120c12':(o.skin||'#d4a070'),hair=o.dark?'#120c12':(o.hair||'#3a2416');
  if(o.helm==='crest'||o.helm==='alex'){c.save();c.translate(-r*.1,-r*1.05);c.strokeStyle=o.dark?'#120c12':(o.plume||'#c8282a');c.lineWidth=r*.36;c.lineCap='round';c.beginPath();c.arc(-r*.1,r*.25,r*.75,-2.9,-.5);c.stroke();c.restore();}
  if(o.helm==='alex'&&!o.dark){for(const [dx,a] of [[-.55,-1.05],[-.2,-1.3]]){c.save();c.translate(r*dx,-r*.75);c.rotate(a);fl(c,pE(0,-r*.55,r*.2,r*.62),'#f6f2ee',{d:.25});c.restore();}}
  // голова: затылок, лоб, нос, губы, подбородок
  fl(c,pS([[-r*.85,-r*.15],[-r*.6,-r*.82],[r*.2,-r*1.0],[r*.72,-r*.62],[r*.84,-r*.18],[r*1.02,r*.1],[r*.82,r*.22],[r*.84,r*.44],[r*.66,r*.62],[r*.6,r*.86],[r*.2,r*.98],[-r*.3,r*.78],[-r*.7,r*.42]],.8),sk,{d:.32,i:.18,ib:r*.3,id:r*.15,r:.1});
  if(!o.dark){c.fillStyle='#1c100a';c.beginPath();c.ellipse(r*.44,-r*.18,r*.13,r*.06,0,0,TAU);c.fill();c.strokeStyle='rgba(30,16,8,.85)';c.lineWidth=r*.09;c.lineCap='round';c.beginPath();c.moveTo(r*.26,-r*.4);c.lineTo(r*.62,-r*.36);c.stroke();
    c.strokeStyle='rgba(90,40,30,.6)';c.lineWidth=r*.05;c.beginPath();c.moveTo(r*.62,r*.5);c.lineTo(r*.8,r*.48);c.stroke();
    fl(c,pE(-r*.12,-r*.02,r*.16,r*.24),mixh(sk,'#5a3020',.18),{});if(o.cry){c.fillStyle='rgba(170,215,255,.9)';c.beginPath();c.ellipse(r*.44,r*.05,r*.05,r*.12,0,0,TAU);c.fill();}}
  // волосы / борода
  if(o.helm==='alex'||o.helm==='crest'){fl(c,pS([[-r*.95,r*.1],[-r*.9,-r*.6],[-r*.3,-r*1.08],[r*.5,-r*.98],[r*.82,-r*.52],[r*.55,-r*.5],[r*.1,-r*.62],[-r*.35,-r*.4],[-r*.5,r*.2]],.8),o.dark?'#120c12':(o.helmC||'#d89a3e'),{d:.35});}
  else if(o.helm==='laurel'){fl(c,pS([[-r*.95,r*.25],[-r*.9,-r*.6],[-r*.2,-r*1.06],[r*.5,-r*.96],[r*.72,-r*.6],[r*.2,-r*.68],[-r*.4,-r*.45],[-r*.55,r*.3]],.8),hair,{d:.3});c.fillStyle='#d8b040';for(let i=0;i<6;i++){const a=-2.6+i*.32;c.beginPath();c.ellipse(Math.cos(a)*r*.9,Math.sin(a)*r*.86,r*.16,r*.07,a+1.4,0,TAU);c.fill();}}
  else if(o.helm!=='bald'){fl(c,pS([[-r*.95,r*.25],[-r*.92,-r*.6],[-r*.2,-r*1.08],[r*.55,-r*.94],[r*.78,-r*.58],[r*.25,-r*.68],[-r*.35,-r*.45],[-r*.5,r*.35]],.8),hair,{d:.3});}
  if(o.beard&&!o.dark)fl(c,pS([[-r*.38,r*.1],[r*.1,r*.42],[r*.62,r*.3],[r*.86,r*.4],[r*.7,r*.78],[r*.3,r*1.06],[-r*.2,r*.86]],.8),o.beard,{d:.3});
  c.restore();}
// позы
function poseStand(x,y,s,o={}){const pel=[x,y-(MB.thigh+MB.shin)*s*(o.cr??.995)-8*s];return {pel,lean:o.lean??.0,neck:o.neck??-.02,shL:o.shL??-.04,elL:o.elL??.04,shR:o.shR??.05,elR:o.elR??.06,ankL:[x-(o.st??5)*s,y-8*s],ankR:[x+(o.st??5)*s,y-8*s],ftL:0,ftR:0};}
function poseKneel(x,y,s,bow=0){const pel=[x,y-(MB.thigh+12)*s+bow*18*s];return {pel,lean:.06+bow*1.0,neck:.05+bow*.35,shL:.15+bow*1.25,elL:.1,shR:.25+bow*1.25,elR:.1,ankL:[x-(MB.shin-4)*s,y-8*s],ankR:[x-(MB.shin-14)*s,y-7*s],ftL:-1.45,ftR:-1.45};}
function poseWalk(t,o){const s=o.s,T=o.T||.9,v=o.v,x=o.x0+v*t,legH=(MB.thigh+MB.shin)*s,FY=o.floor-10*s;
  const foot=ph0=>{const ph=(t/T+ph0)%1,n=Math.floor(t/T+ph0),mid=k=>o.x0+v*((k-ph0)*T+T/4);if(ph<.5)return [[mid(n),FY],0,ph];const u=(ph-.5)/.5,e=u*u*(3-2*u);return [[lp(mid(n),mid(n+1),e),FY-(o.lift||26)*s*Math.sin(Math.PI*u)],-.3*Math.sin(Math.PI*u),ph];};
  const [aL,fL,pL]=foot(0),[aR,fR,pR]=foot(.5),w=TAU*(t/T),bob=(o.bob??4)*s*Math.cos(2*w),pel=[x,o.floor-legH*(o.crouch??.975)-bob],am=o.arm??.32,sw=ph=>am*Math.sin(TAU*(ph-.25));
  return {pel,lean:o.lean??.03,neck:-.03,shL:sw(pL),elL:.12+.15*Math.max(0,sw(pL)/am),shR:sw(pR),elR:.12+.15*Math.max(0,sw(pR)/am),ankL:aL,ankR:aR,ftL:fL,ftR:fR};}
const mir=(c,ax,fn)=>{c.save();c.translate(ax*2,0);c.scale(-1,1);fn();c.restore();};
// костюмы
const COS={alex:{skin:'#e0ac7a',tun:'#f2ede4',cape:'#b81e2a',hair:'#e9bc44',helm:'alex',sword:'hip',beltC:'#e3b040'},
  alexH:{skin:'#e0ac7a',tun:'#f2ede4',cape:'#b81e2a',hair:'#e9bc44',helm:null,sword:'hip',beltC:'#e3b040'},
  boy:{skin:'#e0ac7a',tun:'#f2ede4',hair:'#e9bc44',kid:1,tunL:40},
  philip:{skin:'#d0986a',tun:'#f0e9de',cape:'#a8202a',hair:'#3a2416',beard:'#3a2416',beltC:'#d8a840'},
  mac:{skin:'#cf9a6a',lino:1,helm:'crest',helmC:'#d6893c',plume:'#c8282a',hair:'#3a2416',tunL:28},
  greek:{skin:'#cf9a6a',hair:'#3a2416',beard:'#3a2416'},egy:{skin:'#b97b4c',kilt:1,hair:'#141010'},
  caesar:{skin:'#d4a070',tun:'#b8282e',cape:'#8a1a22',hair:'#2a1a12',helm:'laurel',beltC:'#d8b040'},
  dark:{dark:1,cape:'#120c12',helm:null}};
function manC(c,P,s,cos,t,extra){man3(c,P,s,Object.assign({},COS[cos]||{},{t},extra||{}));}
