"use strict";
/* «Александр» v6 (03.12; Андрей: «делай фулл видос, потом 1 раз скажу, что не так») — полный ролик на рисовке v5.
   Сцены, камеры, тайминг, HUD и субтитры — из v4 (alx3*.js). Все люди, бюсты, кони и слоны — новые модели v5
   (матовое 2D, цельная форма, один свет). Здесь только переходники: старые функции персонажей переопределены и
   рисуют новыми моделями с теми же координатами, поэтому сцены v4 не переписаны.
     man3/manC → man5   (2D-поза → 3D-поза, те же пропорции: нога 182·s px = 0,875 м)
     bust3/dariusBust/statue3 → bust5 (живое лицо / мрамор)
     heroBack/solBack/macSpr/perSpr/persF/kneelBack/cloakWalker → man5 (со спины, спереди, картинками для толпы)
     horseF/riderF → horse5 + всадник man5;  elephantW → elephant5 */

/* ---------- костюмы v6 по старым ключам ---------- */
const COS6={
  alex:Object.assign({},COS5.alex,{cape:'#b81e2a'}),
  alexH:Object.assign({},COS5.alex,{helm:null,hairStyle:'anastole',cape:'#b81e2a'}),
  boy:{skin:'#e3ad80',hair:'#e2b04c',hairStyle:'anastole',tun:'#f2ede4',body:'cuir',cuir:'#f2ede4',pter:'#f2ede4',pterB:'#d8b060',san:'#6a3a1e',eye:'#3b5fa8'},
  philip:{skin:'#d0986a',hair:'#3a2416',beard:'#3a2416',tun:'#efe6d6',body:'cuir',cuir:'#e6d8c0',pter:'#efe6d6',pterB:'#d8a840',san:'#5a3018',cape:'#a8202a'},
  mac:Object.assign({},COS5.mac),
  greek:{skin:'#cf9a6a',hair:'#3a2416',beard:'#3a2416',tun:'#efe8dc',body:'cuir',cuir:'#efe8dc',pter:'#efe8dc',pterB:'#a8875a',san:'#5a3018'},
  egy:Object.assign({},COS5.egy),
  pers:Object.assign({},COS5.pers),persD:Object.assign({},COS5.pers,{helm:'tiara'}),
  caesar:{skin:'#d4a070',hair:'#2a1a12',hairStyle:'short',tun:'#b8282e',body:'cuir',cuir:'#e6d8c0',pter:'#b8282e',pterB:'#d8b040',san:'#5a3018',laurel:1,cape:'#8a1a22'},
  dark:Object.assign({},COS5.gen,{helm:null})};
const K53=182/.875;

/* ---------- 2D-поза man3 → поза man5 ---------- */
function p3to5(P3,s){const k=K53*s,fl=Math.max(P3.ankL[1],P3.ankR[1])+8*s,x0=P3.pel[0],L=p=>[(p[0]-x0)/k,(p[1]-fl)/k];
  const hip=L(P3.pel),lean=P3.lean||0,P={pel:[0,hip[1]-.055,0],lean,side:0,twist:0,hTilt:0,hYaw:0,hPitch:(P3.neck||0)*.8};
  const aL=L(P3.ankL),aR=L(P3.ankR);P.footL=[aL[0],aL[1],-.1];P.footR=[aR[0],aR[1],.1];P.toeL=P3.ftL||0;P.toeR=P3.ftR||0;
  const sh3=add(P3.pel,dirA(Math.PI-lean,(MB.torso-8)*s)),up=[Math.sin(lean),-Math.cos(lean),0];
  for(const sd of ['L','R']){const a=P3['sh'+sd],e=P3['el'+sd],el3=add(sh3,dirA(a,MB.uarm*s)),wr3=add(el3,dirA(a+e,MB.farm*s)),z=sd==='L'?-1:1;
    const sh5=v3add(v3add(P.pel,v3mul(up,HB5.shY-HB5.pel)),[-.01,0,z*HB5.shW]),dw=[(wr3[0]-sh3[0])/k,(wr3[1]-sh3[1])/k],de=[(el3[0]-sh3[0])/k,(el3[1]-sh3[1])/k];
    P['hand'+sd]=v3add(sh5,[dw[0],dw[1],z*.05]);P['elb'+sd]=[de[0]-dw[0]/2-.05,de[1]-dw[1]/2,z*.14];}
  return {P,x:x0,y:fl,k};}

/* ---------- плащ: поверхность-полуцилиндр за спиной, силуэт — оболочка точек ---------- */
function cape6(c,J,pr,k,col,t,ph,len,pass){const up=v3unit(v3sub(J.neckB,J.pel)),bk=v3unit([-up[1]*0-1,0,0]),w=Math.sin(t*2.6+(ph||0)),w2=Math.sin(t*4.1+(ph||0)*1.7);
  const pts=[],top=v3add(J.neckB,[-.02,.035,0]),sp=Math.max(.16,v3len(v3sub(J.shL,J.shR))*.5);
  for(let j=0;j<=6;j++){const v=j/6,y=lp(0,len,v),r=lp(sp*.92,sp+.07,v),cx=lp(-.03,-.1-.06*w,v*v);
    for(let i=0;i<=8;i++){const th=Math.PI/2+i/8*Math.PI,p=v3add(top,[cx+Math.cos(th)*r*.55+(v>.9?.02*w2*Math.sin(i):0),y,Math.sin(th)*r]);pts.push(pr(p));}}
  const q=pts.map(p=>[p[0],p[1]]),h=hull2(q),dep=pts.reduce((a,p)=>a+p[2],0)/pts.length;
  if((pass==='front')!==(dep>pr(J.pel)[2]+.02))return;
  const path=pS(h,.7);fl(c,path,col,{d:0,h:0,v:0,i:.25,r:0,ib:Math.max(1,.04*k),id:Math.max(.6,.02*k)});
  if(k>60){c.save();c.clip(path);c.strokeStyle=rgba(mixh(col,'#000000',.45),.35);c.lineWidth=Math.max(.8,.012*k);c.lineCap='round';
    for(let i=1;i<4;i++){const a=pr(v3add(top,[-.04,.08,(i-2)*sp*.5])),b=pr(v3add(top,[-.1-.06*w,len*.95,(i-2)*sp*.75]));c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(lp(a[0],b[0],.6),lp(a[1],b[1],.4),b[0],b[1]);c.stroke();}c.restore();}}

/* ---------- силуэт: фигура в отдельный слой и заливка одним цветом ---------- */
let SIL6=null;function sil6(c,col,fn){const w=c.canvas.width,h=c.canvas.height;if(!SIL6)SIL6=document.createElement('canvas');if(SIL6.width!==w||SIL6.height!==h){SIL6.width=w;SIL6.height=h;}
  const g=SIL6.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);g.setTransform(c.getTransform());fn(g);
  g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';
  c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(SIL6,0,0);c.restore();}

/* ---------- человек ---------- */
function man6(c,x,y,k,yaw,P,C,o={}){const kid=o.kid||1,hs=o.hs,J=rig5(P,{kid,hs}),pr=prj5(x,y,k,yaw),cape=C.cape&&!C.dark&&k>18,len=o.capeL??.98;
  const draw=g=>{if(cape)cape6(g,J,pr,k,C.cape,o.t||0,o.ph,len,'back');const r=man5(g,x,y,k,yaw,P,C,Object.assign({noShadow:1},o));if(cape)cape6(g,J,pr,k,C.cape,o.t||0,o.ph,len,'front');
    if(o.cup!=null){const w=pr(v3lerp(J.wrR,J.htR,.7));g.save();g.translate(w[0],w[1]);g.rotate(o.cup);const u=k/208;fl(g,pP([[-9*u,-14*u],[9*u,-14*u],[7*u,9*u],[-7*u,9*u]]),'#d0a648',{d:0,h:0,v:0,i:.2,r:0});g.fillStyle='#8a6a2a';g.fillRect(-9*u,-14*u,18*u,3*u);g.restore();}return r;};
  if(C.dark){sil6(c,C.darkC||'#120c14',draw);return {J,pr};}
  return draw(c)||{J,pr};}

function man3(c,P3,s,o={}){const {P,x,y,k}=p3to5(P3,s);let key=o.cos||'mac';
  const C=Object.assign({},o.dark?COS6.dark:(COS6[o._cos]||COS6.mac));if(o.dark)C.dark=1;
  if(o.tun&&!o.dark){C.tun=o.tun;if(C.body==='cuir'){C.cuir=o.tun;C.pter=o.tun;}if(C.body==='robe')C.robe=o.tun;}
  if(o.cape!==undefined)C.cape=o.cape||null;if(o.hair)C.hair=o.hair;if(o.beard!==undefined)C.beard=o.beard||null;if(o.sword==='hip')C.sword='hip';
  if(o.helm==='crest'){C.helm='boeo';C.helmC=o.helmC||C.helmC||'#b8843a';C.crest=o.plume||'#b81e2a';C.wings=null;}else if(o.helm==='laurel'){C.helm=null;C.laurel=1;C.hairStyle='short';}
  if(o.lino===0&&C.body==='lino'){C.body='cuir';C.cuir=C.tun;}
  let W=null;if(o.spear){const an=o.spear.a??-.06;W={type:'spear',hand:'R',dir:[Math.sin(an),-Math.cos(an),0],l:(o.spear.l||330)/K53*1.45,back:.36};}
  if(o.sword==='hand'){const a=o.swA??-.6;W={type:'sword',hand:'R',dir:[Math.cos(a),Math.sin(a),0]};}
  if(o.cup!=null)P.handR=[80/208,-250/208+.03,.08];// чаша там, откуда старая сцена льёт воду
  const ex={t:o.t||0,ph:o.ph||0,weapon:W,cup:o.cup,hs:o.kid?1.3:undefined,capeL:o.capeL?lp(.5,1.02,cl(o.capeL/150,0,1)):undefined};
  return man6(c,x,y,k,0,P,C,ex);}
function manC(c,P,s,cos,t,extra){const e=extra||{},C=COS6[cos]||COS6.mac;if(cos==='dark')return man3(c,P,s,Object.assign({dark:1,t},e));
  return man3(c,P,s,Object.assign({_cos:cos,t,kid:cos==='boy'},e));}

/* ---------- бюсты: живые лица v5 ---------- */
const BEARD6={blk:'#24140c',gry:'#8e8c90'};
function bust3(c,x,y,s,t,o={}){const S=300*s,hy=y-6*s,lk=o.look||[0,0],young=o.young||(o.hair&&!o.beard);
  const q={skin:o.skin||'#d6a07a',pale:o.pale||0,fear:o.fear||0,worry:Math.max(0,o.worry||0)*.8,look:[lk[0]*.9,lk[1]*.7],yaw:lk[0]*.3,pitch:-.08+lk[1]*.12,ph:o.ph||0,
    blink:o.cl||0,mouth:Math.max(0,o.talk||0)*.45,eyeC:o.eyeC||'#3a2416',beard:o.beard?BEARD6[o.beard]||o.beard:null,beardStyle:'short',
    hair:o.hair||(o.beard==='gry'?'#6e6a6c':'#2a1a12'),hairStyle:young?'anastole':'short',yEnd:3.4,fade:false,frost:o.frost||0,stern:o.worry<.2?.25:0};
  if(!o.hair){q.helm=1;q.helmC=mixh(o.helm||'#c8873a','#5a3410',.18);q.crest=(o.plume&&o.plume!=='none')?o.plume:null;q.wings=null;}
  if(o.cloak==='#c8641e'){Object.assign(q,{laurel:1,body:'toga',toga:'#efe8dc',sad:1,wet:1,tear:cl((t-115.4)/1.4,0,1),tearSide:-1,hairStyle:'short',fringe:1,cloak:null,worry:0,stern:0});}
  if(o.lin){q.body='lino';q.lino=o.lin;q.tun=o.tun||'#b81e2a';}else{q.body='cuir';q.cuir=o.tun||'#2b4aa8';q.tun=o.tun||'#2b4aa8';}
  if(o.cloak)q.cloak=o.cloak;if(o.scale)q.scale=1;if(o.brow)q.frost=Math.max(q.frost,.6);
  if(o.rot){c.save();c.translate(x,y);c.rotate(o.rot);bust5(c,0,-6*s,S,t,q);c.restore();return;}
  bust5(c,x,hy,S,t,q);}
function dariusBust(c,x,y,s,t,o={}){const S=300*s,lk=o.look||[0,0];
  bust5(c,x,y-6*s,S,t,{skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',hairStyle:'persian',crown:1,body:'robe',robe:'#5a2a7a',trim:'#d6a43a',
    eyeC:'#3a2416',stern:o.fear?0:.35,fear:o.fear||0,pale:(o.fear||0)*.5,look:[lk[0]*.9,lk[1]*.7],yaw:lk[0]*.25,tilt:o.fear?Math.sin(t*37)*.01:0,ph:2,yEnd:3.4,fade:false});}
function statue3(c,x,y,s,t,o={}){const col=o.col||'#d3d7de';c.save();c.translate(x,y);if(o.rot)c.rotate(o.rot);
  bust5(c,0,-186*s,400*s,t,{marble:1,stone:col,hair:col,hairStyle:'anastole',body:'toga',crack:o.crack!==0?1:0,yEnd:2.45,fade:false,ph:5});c.restore();}

/* ---------- картинки для толп: фигура рисуется один раз, дальше копируется ---------- */
const SPR6=new Map();
function spr6(key,w,h,fn){let cv=SPR6.get(key);if(!cv){cv=document.createElement('canvas');cv.width=Math.max(2,Math.ceil(w));cv.height=Math.max(2,Math.ceil(h));fn(cv.getContext('2d'),cv.width,cv.height);SPR6.set(key,cv);}return cv;}
const bk6=h=>Math.round(Math.pow(1.22,Math.ceil(Math.log(Math.max(10,h))/Math.log(1.22))));
const lk6=()=>LT.x>0?'r':'l';
// фигура высотой h px (земля — низ), поворот yaw, поза P, костюм C; рисуется в кэш с запасом по бокам
function manSpr(c,key,x,y,h,yaw,P,C,o={}){const hb=bk6(h),k=hb/1.95,W2=(o.wide||1.3)*k,H2=2.3*k,gx=W2/2,gy=2.12*k;
  const cv=spr6(key+'|'+hb+lk6(),W2,H2,g=>man6(g,gx,gy,k,yaw,P,C,Object.assign({t:0},o)));const sc=h/hb;
  c.drawImage(cv,x-gx*sc,y-gy*sc,cv.width*sc,cv.height*sc);}

/* ---------- Александр со спины (начало ролика) ---------- */
function heroBack(c,x,y,s,t,o={}){const k=(s>.5?1250:900)*s,gy=y-(s>.5?300:110)*s+1.714*k,x2=s>.5?x+40*s:x,P=p5stand({});P.lean=.01*Math.sin(t*1.3);P.hYaw=.12*Math.sin(t*.5);P.armL=.04;P.armR=-.02;
  man6(c,x2,gy,k,Math.PI/2-.12,P,COS6.alex,{t,ph:1,capeL:.95});}
/* ---------- солдаты со спины ---------- */
const MACT=['#efe6d6','#e8ddca','#f3ebde','#e4d6c0','#ece2cf','#f1e6d0'],MACH=['#b8843a','#c08c44','#ae7a32','#c4924a','#b47e36','#a87232'],MACC=['#b8282a','#efe6dc','#a82626','#b8282a','#2a2a30','#b8282a'];
function macC(v){return Object.assign({},COS5.mac,{lino:MACT[v%6],pter:MACT[v%6],helmC:MACH[v%6],crest:MACC[v%6]});}
function solBack(c,x,y,s,t,o={}){const v=Math.abs(Math.round((o.ph||0)*7))%6,P=p5stand({});P.armL=.05;P.armR=-.03;
  if(o.spear){P.handR=[.06,-1.1,.24];}
  manSpr(c,'sb'+v+(o.spear?'s':''),x,y,460*s,Math.PI/2+(v%3-1)*.14,P,macC(v),o.spear?{weapon:{type:'spear',hand:'R',dir:[.02,-1,0],l:2.4,back:.3},wide:1.6}:{});}
/* ---------- армия спереди (картинки старого кэша macSpr/perSpr заменены) ---------- */
function macSpr(v,hi){const q=hi?2:1;return cache('m6mac'+v+(hi?'h':'')+lk6(),140*q,230*q,g=>{const k=104*q,P=p5stand({});P.handL=[.12,-1.12,-.3];
  man6(g,70*q,212*q,k,-Math.PI/2+(v%3-1)*.12,P,macC(v),{t:0,ph:v});});}
function persC(v,pal){const p=pal||PRC,rb=p.tun[v%6];return Object.assign({},COS5.pers,{robe:rb,sleeves:mixh(rb,'#000000',.14),trous:p.leg[(v+2)%6],trim:'#e2b040',helmC:PRC.hood?PRC.hood[v%4]:'#efe2c4'});}
function perSpr(v,hi){const q=hi?2:1;return cache('m6per'+v+(hi?'h':'')+lk6(),140*q,240*q,g=>{const k=106*q,P=p5stand({});P.handL=[.1,-1.12,-.22];
  man6(g,70*q,222*q,k,-Math.PI/2,P,persC(v,PRC),{t:0,ph:v});});}
// «Бессмертные»: копьё отдельно (у каждого свой наклон), фигура из кэша, щит поверх
function persF(c,x,y,h,t,o={}){const v=o.v||0,u=h/100,pal=o.pal||PRC,sa=(o.sa??0)+Math.sin(t*1.1+v*2)*.012,hx=x+10*u,hy=y-60*u;
  c.save();c.lineCap='round';c.strokeStyle='#3a2416';c.lineWidth=Math.max(1,2.6*u);c.beginPath();c.moveTo(hx-Math.sin(sa)*58*u,hy+Math.cos(sa)*58*u);c.lineTo(hx+Math.sin(sa)*92*u,hy-Math.cos(sa)*92*u);c.stroke();
  const tx=hx+Math.sin(sa)*92*u,ty=hy-Math.cos(sa)*92*u;c.fillStyle='#e8dcc0';c.beginPath();c.moveTo(tx+Math.sin(sa)*9*u,ty-Math.cos(sa)*9*u);c.lineTo(tx+2.4*u,ty);c.lineTo(tx-2.4*u,ty);c.closePath();c.fill();c.restore();
  const P=p5stand({});P.handL=[.1,-1.14,-.2];manSpr(c,'pf'+(v%6)+(pal===PRC?'c':'i'),x,y,h,-Math.PI/2+((v%5)-2)*.06,P,persC(v,pal),{});
  if(o.shield&&h>14){const sx=x-15*u,sy=y-52*u,r=19*u;c.save();c.translate(sx,sy);c.scale(.78,1);fl(c,pE(0,0,r,r),v%2?'#c8a04a':'#a8783a',{d:0,h:0,v:0,i:.25,r:0,ib:Math.max(1,r*.18),id:Math.max(.6,r*.08)});
    c.strokeStyle=rgba('#5a3410',.55);c.lineWidth=Math.max(.6,r*.1);c.beginPath();c.arc(0,0,r*.78,0,TAU);c.stroke();c.restore();}}
/* ---------- гоплиты со спины, преклоняют колени волной ---------- */
function kneelBack(c,x,y,h,kn,o={}){const kb=Math.round(cl(kn,0,1)*6)/6,id=(o.ph||0)%6,C=Object.assign(macC(id),{cape:o.cl||'#a8282a',helm:'boeo',crest:MACC[id],wings:null,helmC:MACH[id]});
  const P=p5kneel(kb,{bow:kb*.25});manSpr(c,'kb'+id+'|'+kb.toFixed(2),x,y,h,Math.PI/2,P,C,{capeL:.72});}
/* ---------- колонна в плащах в горах ---------- */
const CLW={skin:'#b8865e',hair:'#2a1a12',tun:'#2a3450',body:'cuir',cuir:'#3a3a48',pter:'#2a3450',pterB:'#1a2030',helm:'phry',helmC:'#5a5a68',san:'#2a1a12',cape:'#1e2a44'};
function cloakWalker(c,x,y,h,t,o={}){const ph=((t*1.05+(o.ph||0))%1+1)%1,pb=Math.floor(ph*8)/8,P=p5walk(pb,{T:1,v:.9});P.lean=.32;P.hPitch=.35;P.handR=[.3,-1.25,.2];
  manSpr(c,'cw'+pb.toFixed(3),x,y,h,Math.PI,P,CLW,{weapon:{type:'spear',hand:'R',dir:[.45,-1,0],l:1.7,back:.4},capeL:.9,wide:1.6});}

/* ---------- кони v5: старые позы → horse5, всадник — man5 ---------- */
const hGal0=hGal,hWalk0=hWalk;
hGal=ph=>Object.assign(hGal0(ph),{_g:ph});hWalk=ph=>Object.assign(hWalk0(ph),{_w:ph});
function hp6(P){if(P._g!==undefined)return hpGallop(P._g*.42,{});if(P._w!==undefined)return hpWalk(P._w*1.15,{});
  const pit=P.pitch||0;if(pit<-.12)return hpRear(cl(-pit/.86,0,1),{});const Q=hpStand({});Q.neck=cl(((P.na??-1.02)+1.02)*-.55,-.6,.7);Q.head=cl(((P.ha??.98)-.98)*.6,-.4,.6);
  if(P.FL&&P.FL[0]>.3){Q.legs.LF={h:[.62,-cl((P.FL[0]-.3)*.6,0,.4)],fold:cl((P.FL[0]-.3)*1.4,0,1)};}return Q;}
function horseF(c,P,x,y,s,dir,t,o={}){const g0=hRig(P).ground,k=s*67,gy=y+g0*s,yaw=dir>0?0:Math.PI,col=o.col||'#16121a',dark=parseInt(col.slice(1,3),16)<0x30,P5=hp6(P);
  const r=horse5(c,x,gy,k,yaw,P5,{t,col,mid:dark?'#3a2a2a':mixh(col,'#e8b888',.22),hair:dark?'#0c0a0c':mixh(col,'#000000',.55),star:dark,blanket:o.blanket,noShadow:1});
  return Object.assign({},r||{},{_x:x,_gy:gy,_k:k,_yaw:yaw,ground:g0,_pit:(P5.pitch||0)});}
function riderF(c,R,x,y,s,dir,t,o={}){if(!R||!R.saddle)return;const S=R.saddle,P=p5stand({}),pit=R._pit||0,ca=Math.cos(-pit*.35),sa=Math.sin(-pit*.35),rot=(dx,dy)=>[dx*ca-dy*sa,dx*sa+dy*ca];
  const so=[-.05,-.17],pel=[S[0]+so[0],S[1]+so[1],0],at=(dx,dy,z)=>{const q=rot(dx,dy);return [pel[0]+q[0],pel[1]+q[1],z];};
  P.pel=pel;P.lean=(o.lean??.2)*.8+pit*.42;P.side=0;P.twist=0;P.footL=at(.17,.76,-.32);P.footR=at(.17,.76,.32);P.toeL=-.3+pit;P.toeR=-.3+pit;
  P.handL=[pel[0]+.4,pel[1]-.33,-.11];P.handR=o.spear?[pel[0]+.14,pel[1]-.7,.2]:[pel[0]+.4,pel[1]-.33,.11];P.hPitch=-.04-pit*.3;
  man6(c,R._x,R._gy,R._k,R._yaw,P,COS6[o.cos||'alex'],{t,ph:o.ph||0,capeL:.78,noFarLeg:1,weapon:o.spear?{type:'spear',hand:'R',dir:[.35,-1,0],l:2.6,back:.3}:null});}
function riderAt(c,t,G,X,Z,o={}){const [hx,hy2,hs]=G.P(X,Z),s=hs*2.3/105;gsh(c,hx,hy2,s*60,s*8,.4);const R=horseF(c,hWalk((t*.9)%1),hx,hy2-63*s,s,1,t,{blanket:'#c8282e'});riderF(c,R,hx,hy2-63*s,s,1,t,{wind:o.wind??.5,lean:.1});}
/* ---------- атака на зрителя: конь в три четверти, Александр с копьём ---------- */
function chargeFront(c,x,y,s,t,o={}){const ph=((o.ph??(t*2.5))%1+1)%1,k=262*s,yaw=-Math.PI/2+.5;
  const r=horse5(c,x,y,k,yaw,hpGallop(ph*.42,{}),{t,col:'#121016',mid:'#3a2a2a',hair:'#0c0a0c',star:1,blanket:'#b81e2a',noShadow:1});
  riderF(c,Object.assign({},r,{_x:x,_gy:y,_k:k,_yaw:yaw}),x,y,s,1,t,{lean:.3,spear:1});}
/* ---------- слон v5 ---------- */
function elephantW(c,x,y,s,t,ph,o={}){elephant5(c,x,y,s*235,Math.PI,epWalk((((ph%1)+1)%1)*1.6,{}),{t,noShadow:1,tower:1,men:s>.3?2:0});}
/* ---------- голова лежащего Александра (смерть) ---------- */
function head3(c,x,y,r,tilt,o){face5(c,x,y,r*2.15,0,{skin:'#d8a882',pale:.45,hair:o.hair||'#e2b04c',hairStyle:'anastole',blink:1,sleepy:1,eyeC:'#3b5fa8',tilt:tilt||0});}
/* ---------- «и шепчут»: вместо руки на мече — генерал крупно ---------- */
D3.hand=(c,t,lt,k)=>{c.save();const z=1.55+.06*k;c.translate(905,900);c.scale(z,z);c.translate(-905,-900);D3.gens2(c,t,lt,k);c.restore();};
/* ---------- Дарий на троне (глава «Персия»): трон плоско, царь — man5 сидя, лицом к нам ---------- */
const DARC={skin:'#c99064',hair:'#24140c',beard:'#24140c',beardStyle:'persian',hairStyle:'persian',crown:1,body:'robe',robe:'#5a2a7a',trim:'#d6a43a',sleeves:'#6a34a0',trous:'#3a1a4a',san:'#3a2014',eye:'#3a2416'};
function dariusThrone(c,x,y,s,t){const M={d:0,h:0,v:0,i:.22,r:0,ib:14,id:7};c.save();c.translate(x,y);c.scale(s,s);
  fl(c,pR(-150,-560,300,560,20),'#c8902e',M);c.fillStyle='rgba(120,70,10,.35)';c.fillRect(-120,-520,240,12);fl(c,pR(-200,-260,400,260,16),'#d8a038',M);
  fl(c,pR(-240,-60,480,60,10),'#b07a26',M);c.restore();
  const k=380*s,P=p5stand({});P.pel=[.02,-.74,0];P.lean=.02;P.side=0;P.twist=0;P.footL=[.5,-.27,-.14];P.footR=[.5,-.27,.14];P.toeL=0;P.toeR=0;
  P.handR=[.3,-.98,.3];P.handL=[.36,-.86,-.3];P.stern=.35;P.hTilt=0;
  const r=man6(c,x,y,k,-Math.PI/2,P,DARC,{t,ph:2});if(!r||!r.J)return;const w=r.J.wrR,a=r.pr(v3add(w,[.02,.25,0])),b=r.pr(v3add(w,[-.02,-.85,0]));
  c.save();c.lineCap='round';c.strokeStyle='#e3b040';c.lineWidth=Math.max(1.5,.03*k);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.fillStyle='#e8bc40';c.beginPath();c.arc(b[0],b[1],.045*k,0,TAU);c.fill();c.restore();}
