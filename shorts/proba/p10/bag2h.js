"use strict";
/* «Сумка» v2 — телефон в руке и твоя рука с сумкой (12.12), с нуля.
   SC2.call — «Месяц назад ты сам позвал его в дело»: телефон 2012 года (кнопка «Домой», без «чёлки») в правой руке, переписка с Вадимом и перевод;
   за телефоном — размытый салон (лобовое стекло с огнями, приборы, руль). */
const PH2=mk(640,1136),PH2X=PH2.getContext('2d');
function ph2Screen(u){const c=PH2X,w=640,h=1136;reset(c);c.fillStyle='#e9ecf1';c.fillRect(0,0,w,h);
  // строка состояния и шапка в духе iOS 6
  c.fillStyle='#0d0f14';c.fillRect(0,0,w,40);c.font='700 26px Mont';c.fillStyle='#fff';c.textBaseline='middle';c.textAlign='left';c.fillText('МТС',18,21);c.textAlign='center';c.fillText('23:14',w/2,21);
  c.textAlign='right';c.fillText('62%',w-60,21);c.fillStyle='#fff';c.fillRect(w-52,12,34,18);c.fillStyle='#0d0f14';c.fillRect(w-50,14,18,14);
  c.fillStyle=lg(c,0,40,0,128,[[0,'#f7f8fa'],[1,'#d9dde4']]);c.fillRect(0,40,w,88);c.fillStyle='#b3b9c3';c.fillRect(0,127,w,2);
  c.font='800 34px Mont';c.fillStyle='#1b1e25';c.textAlign='center';c.fillText('Вадим',w/2,84);
  c.fillStyle='#2b7cf0';c.font='700 28px Mont';c.textAlign='left';c.fillText('‹ Назад',18,84);
  c.font='600 22px Mont';c.fillStyle='#8a909b';c.textAlign='center';c.fillText('15 ноября, 23:14',w/2,172);
  const bub=(k,right,lines,bg,fg,y)=>{const a=E.outC(inv(k,k+.09,u));if(a<=0)return;c.save();c.globalAlpha=a;c.font='700 33px Mont';const bw=Math.max(...lines.map(l=>c.measureText(l).width))+60,bh=34+lines.length*44,x=right?w-bw-22:22,yy=y+(1-a)*18;
    c.fillStyle=right?lg(c,0,yy,0,yy+bh,[[0,'#4c97ff'],[1,'#1f6fe6']]):bg;rr(c,x,yy,bw,bh,30);c.fill();c.beginPath();if(right){c.moveTo(x+bw-12,yy+bh-26);c.quadraticCurveTo(x+bw+6,yy+bh,x+bw+14,yy+bh+2);c.quadraticCurveTo(x+bw-6,yy+bh+4,x+bw-28,yy+bh-6);}
    else{c.moveTo(x+12,yy+bh-26);c.quadraticCurveTo(x-6,yy+bh,x-14,yy+bh+2);c.quadraticCurveTo(x+6,yy+bh+4,x+28,yy+bh-6);}c.fill();
    c.fillStyle=fg;c.textAlign='left';lines.forEach((l,i)=>c.fillText(l,x+30,yy+40+i*44));c.restore();return a;};
  bub(.02,true,['Есть дело. Клуб Миши.','Вложимся по триста?'],'#fff','#fff',210);
  if(u>.3)c.save(),c.font='600 20px Mont',c.fillStyle='#8a909b',c.textAlign='right',c.globalAlpha=E.outC(inv(.3,.38,u)),c.fillText('Прочитано',w-30,338),c.restore();
  bub(.4,false,['Я в деле.'],'#ffffff','#1b1e25',372);
  const a=E.outC(inv(.62,.74,u));if(a>0){c.save();c.globalAlpha=a;const y=500+(1-a)*20;c.fillStyle='#fff';rr(c,22,y,w-44,230,26);c.fill();c.strokeStyle='#d3d7de';c.lineWidth=3;c.stroke();
    c.textAlign='center';c.font='700 22px Mont';c.fillStyle='#7c828e';c.fillText('ПЕРЕВОД · КЛУБ МИШИ',w/2,y+48);c.font='900 76px Mont';c.fillStyle='#1b1e25';c.fillText('300 000 $',w/2,y+122);
    c.font='700 24px Mont';c.fillStyle='#1f9d55';c.fillText('✓ выполнен',w/2,y+186);c.restore();}
  // поле ввода
  c.fillStyle=lg(c,0,h-96,0,h,[[0,'#dadee5'],[1,'#c9ced7']]);c.fillRect(0,h-96,w,96);c.fillStyle='#fff';rr(c,96,h-76,w-230,56,28);c.fill();c.strokeStyle='#b8bec8';c.lineWidth=2;c.stroke();
  c.fillStyle='#8a909b';c.font='600 24px Mont';c.textAlign='left';c.fillText('Сообщение',122,h-47);c.fillStyle='#5f6672';c.font='800 24px Mont';c.textAlign='center';c.fillText('Отпр.',w-66,h-47);
  c.fillStyle='#8a909b';c.beginPath();c.arc(48,h-48,22,0,TAU);c.fill();c.fillStyle='#fff';c.font='800 26px Mont';c.fillText('+',48,h-46);}
/* телефон в руке: экранные углы через простую перспективу; рука — по точкам в плоскости телефона (метры, начало — нижний левый угол экрана телефона) */
const PHW=.0586,PHH=.1233;
function phoneQuad(cen,yaw,pitch,roll,f,cx,cy){// углы корпуса [tl,tr,br,bl] и функция локальная точка → экран
  const cy0=Math.cos(yaw*DG),sy0=Math.sin(yaw*DG),cp=Math.cos(pitch*DG),sp=Math.sin(pitch*DG),cr=Math.cos(roll*DG),sr=Math.sin(roll*DG);
  const toS=(u,v,w2)=>{let x=u-PHW/2,y=v-PHH/2,z=w2||0;let x1=x*cr-y*sr,y1=x*sr+y*cr;x=x1;y=y1;let y2=y*cp-z*sp,z2=y*sp+z*cp;y=y2;z=z2;let x3=x*cy0+z*sy0,z3=-x*sy0+z*cy0;x=x3;z=z3;
    const Z=cen[2]+z;return [cx+f*(cen[0]+x)/Z,cy-f*(cen[1]+y)/Z,Z];};
  return {toS,Q:[toS(0,PHH),toS(PHW,PHH),toS(PHW,0),toS(0,0)]};}
function skinG(c,x0,y0,x1,y1,sk,lit){const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,css(mix(sk,lit||[1,.9,.8],.25)));g.addColorStop(.55,css(sk));g.addColorStop(1,css(mul(sk,.62)));return g;}
function innerShade(c,path,dx,dy,blur,col){c.save();path();c.clip();c.beginPath();c.rect(-W,-H,W*3,H*3);c.save();c.translate(dx,dy);path();c.restore();c.shadowColor=col;c.shadowBlur=blur;c.shadowOffsetX=0;c.shadowOffsetY=0;c.fillStyle=col;c.fill('evenodd');c.restore();}
function skinFill(c,P,toS,sk,lit,shadeDir,k){const S=P.map(p=>toS(p[0],p[1]));const path=()=>crPath(c,S,true);path();c.fillStyle=css(sk);c.fill();
  let cx=0,cy=0;for(const q of S){cx+=q[0];cy+=q[1];}cx/=S.length;cy/=S.length;const r=Math.max(...S.map(q=>Math.hypot(q[0]-cx,q[1]-cy)));
  c.save();path();c.clip();const g=c.createRadialGradient(cx-shadeDir[0]*r*.45,cy-shadeDir[1]*r*.45,0,cx,cy,r*1.3);g.addColorStop(0,css(mix(sk,lit,.32),.9));g.addColorStop(1,css(sk,0));c.fillStyle=g;c.fillRect(cx-r*2,cy-r*2,r*4,r*4);c.restore();
  innerShade(c,path,-shadeDir[0]*k,-shadeDir[1]*k,k*1.6,'rgba(60,28,20,.38)');return S;}
function shapeS(c,P,toS){const S=P.map(p=>toS(p[0],p[1]));crPath(c,S,true);return S;}
SC2.call=(c,lt,d,t)=>{const u=lt/d;
  // фон: размытый салон — лобовое стекло с огнями, приборы, руль
  c.fillStyle='#07080b';c.fillRect(0,0,W,H);c.save();c.beginPath();c.moveTo(-60,0);c.lineTo(W+60,0);c.lineTo(W+60,980);c.quadraticCurveTo(540,1080,-60,980);c.closePath();c.clip();bokehNight(c,lt,{hz:700,n:40,big:1.4,recede:1});c.restore();
  c.save();c.filter='blur(22px)';c.fillStyle='#120f0e';c.beginPath();c.moveTo(-100,1000);c.quadraticCurveTo(540,1060,W+100,1000);c.lineTo(W+100,H);c.lineTo(-100,H);c.closePath();c.fill();
  for(const [x,y,r,col] of [[230,1180,90,[1,.62,.32]],[420,1190,80,[1,.62,.32]],[760,1240,140,[.3,.55,1]]]){glow(c,x,y,r*1.6,col,.35);}
  c.strokeStyle='#050506';c.lineWidth=70;c.beginPath();c.arc(260,1720,520,Math.PI*1.18,Math.PI*1.72);c.stroke();c.restore();
  // свет фонаря бежит по салону
  const sw=(lt*.75)%1;c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,W*(1.3-sw*1.9)-300,0,W*(1.3-sw*1.9)+300,H,[[0,'rgba(255,180,110,0)'],[.5,'rgba(255,180,110,.10)'],[1,'rgba(255,180,110,0)']]);c.fillRect(0,0,W,H);c.restore();
  // телефон: чуть наклонён, медленно подносится
  const lift=E.outC(clamp(lt/.9)),PQ=phoneQuad([.003-.003*lift,.016+.008*lift,.34-.02*lift],-8+2*lt,-13+3*lift,-6+1.4*lt,2750,540,780),toS=PQ.toS,Q=PQ.Q;
  const sk=[.72,.55,.46],LIT=[1,.9,.8],kpx2=Math.hypot(Q[1][0]-Q[0][0],Q[1][1]-Q[0][1])/PHW;
  // основание ладони и большого пальца — за телефоном, ниже его края; рукав пальто с тонкой манжетой
  const PALM=[[.02,.01],[.019,-.012],[.024,-.03],[.032,-.044],[.06,-.046],[.074,-.032],[.079,-.012],[.073,.012],[.063,.03],[.04,.03]];
  c.save();skinFill(c,PALM,toS,mul(sk,.92),LIT,[.7,.5],kpx2*.006);
  c.save();crPath(c,PALM.map(p=>toS(p[0],p[1])),true);c.clip();const s0=toS(.03,.0),s1=toS(.03,-.014);c.fillStyle=lg(c,s0[0],s0[1],s1[0],s1[1],[[0,'rgba(20,10,8,.55)'],[1,'rgba(20,10,8,0)']]);c.fillRect(0,0,W,H);c.restore();
  const slv=[[.022,-.046],[.088,-.034],[.13,-.11],[.17,-.27],[.0,-.29],[.006,-.12]];c.fillStyle=lg(c,0,toS(0,-.05)[1],0,H,[[0,'#1e1f23'],[1,'#09090b']]);shapeS(c,slv,toS);c.fill();
  {const a0=toS(.0235,-.0468),am=toS(.05,-.0505),a1=toS(.083,-.0362);c.lineCap='butt';c.strokeStyle='#6f6d69';c.lineWidth=kpx2*.0026;c.beginPath();c.moveTo(a0[0],a0[1]);c.quadraticCurveTo(am[0],am[1],a1[0],a1[1]);c.stroke();c.strokeStyle='rgba(214,208,198,.55)';c.lineWidth=Math.max(1,kpx2*.0007);c.beginPath();c.moveTo(a0[0],a0[1]-kpx2*.0009);c.quadraticCurveTo(am[0],am[1]-kpx2*.0009,a1[0],a1[1]-kpx2*.0009);c.stroke();}
  c.strokeStyle='rgba(255,210,160,.2)';c.lineWidth=3;crPath(c,[[.088,-.034],[.13,-.11],[.17,-.27]].map(p=>toS(p[0],p[1])),false);c.stroke();c.restore();
  const fingers=[[.0765,.0162],[.0603,.0165],[.0441,.016]];
  // корпус: боковые грани (алюминий), стекло, рамка
  const side=[Q[3],Q[2],toS(PHW,0,-.0076),toS(0,0,-.0076)];c.fillStyle=lg(c,side[0][0],side[0][1],side[1][0],side[1][1],[[0,'#3a3d44'],[.5,'#9aa0aa'],[1,'#30333a']]);polyP(c,side);c.fill();
  const lside=[Q[0],Q[3],toS(0,0,-.0076),toS(0,PHH,-.0076)];c.fillStyle=lg(c,lside[0][0],lside[0][1],lside[1][0],lside[1][1],[[0,'#55595f'],[1,'#26282d']]);polyP(c,lside);c.fill();
  c.save();roundPoly(c,Q,.085);c.fillStyle='#0b0c0f';c.fill();c.strokeStyle='#8c919b';c.lineWidth=3;c.stroke();c.restore();
  // экран (с бортами под стеклом)
  ph2Screen(u);const A=toS(.0045,PHH-.0187),B=toS(PHW-.0045,PHH-.0187),D=toS(.0045,.0167);c.save();roundPoly(c,Q,.085);c.clip();
  c.setTransform((B[0]-A[0])/640,(B[1]-A[1])/640,(D[0]-A[0])/1136,(D[1]-A[1])/1136,A[0],A[1]);c.drawImage(PH2,0,0);c.setTransform(1,0,0,1,0,0);
  // динамик, камера, кнопка «Домой»
  const sp1=toS(PHW/2-.006,PHH-.0095),sp2=toS(PHW/2+.006,PHH-.0095);c.strokeStyle='#26282e';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(sp1[0],sp1[1]);c.lineTo(sp2[0],sp2[1]);c.stroke();
  const cam=toS(PHW/2,PHH-.0055);c.fillStyle='#1a1c22';c.beginPath();c.arc(cam[0],cam[1],5,0,TAU);c.fill();
  const hb=toS(PHW/2,.0083),hk=Math.hypot(B[0]-A[0],B[1]-A[1])/PHW;c.fillStyle='#16171b';c.beginPath();c.arc(hb[0],hb[1],hk*.0055,0,TAU);c.fill();c.strokeStyle='#33363d';c.lineWidth=3;c.stroke();
  c.strokeStyle='rgba(160,165,175,.5)';c.lineWidth=2;rr(c,hb[0]-hk*.0021,hb[1]-hk*.0021,hk*.0042,hk*.0042,hk*.001);c.stroke();
  // блик: свет фонаря скользит по стеклу
  const gx=lerp(-.06,.12,(lt*.4)%1);c.globalCompositeOperation='screen';const G1=toS(gx,PHH),G2=toS(gx+.05,0);const gg=c.createLinearGradient(G1[0],G1[1],G2[0],G2[1]);gg.addColorStop(0,'rgba(255,255,255,0)');gg.addColorStop(.48,'rgba(255,245,230,.14)');gg.addColorStop(.52,'rgba(255,245,230,.14)');gg.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=gg;c.fillRect(0,0,W,H);c.restore();
  // свет экрана на руке и вокруг
  const sc0=toS(PHW/2,PHH/2);glow(c,sc0[0],sc0[1],760,[.75,.82,1],.08);
  // кончики пальцев на левом крае: еле выходят за корпус, вплотную друг к другу
  for(const [fy,fw] of fingers)skinFill(c,[[.0016,fy-fw/2+.001],[.0016,fy+fw/2-.001],[-.0012,fy+fw/2-.0004],[-.0042,fy+fw*.28],[-.0048,fy],[-.0042,fy-fw*.28],[-.0012,fy-fw/2+.0004]],toS,mul(sk,.9),LIT,[.9,0],kpx2*.0035);
  // большой палец лежит вдоль правого края
  const th=[[.077,-.004],[.071,.012],[.0655,.026],[.061,.037],[.0575,.0435],[.0538,.0445],[.0522,.0405],[.0545,.03],[.0585,.016],[.0615,.002]];
  skinFill(c,th,toS,sk,[.9,.92,1],[.5,.7],kpx2*.006);
  c.fillStyle='rgba(225,192,178,.42)';shapeS(c,[[.0542,.0432],[.0566,.0428],[.0583,.0398],[.0571,.0362],[.0547,.0368],[.0532,.0402]],toS);c.fill();
  c.strokeStyle='rgba(255,236,220,.16)';c.lineWidth=2;crPath(c,[[.071,.012],[.0655,.026],[.061,.037]].map(p=>toS(p[0],p[1])),false);c.stroke();
  c.strokeStyle='rgba(60,30,24,.3)';c.lineWidth=2;crPath(c,[[.0595,.018],[.0628,.0205],[.0662,.019]].map(p=>toS(p[0],p[1])),false);c.stroke();};
/* ---------- твоя рука: кисть тыльной стороной к тебе, сжимает ручки сумки (вид от первого лица) ----------
   fistPOV(c, W2, a, k, o): W2 — запястье на экране, a — направление от запястья к костяшкам (рад, экран), k — пикселей на метр у кисти, o.sq — сжатие 0…1 */
function fistPOV(c,W2,a,k,o){o=o||{};const sq=clamp(o.sq||0),sk=o.sk||[.7,.53,.44],LIT=[1,.88,.72],ca=Math.cos(a),sa=Math.sin(a);
  const P2=(u,v)=>[W2[0]+(v*ca-u*sa)*k,W2[1]+(v*sa+u*ca)*k],toS=(u,v)=>P2(u,v),kk=k;
  // большой палец слева — под пальцами, огибает ручку
  skinFill(c,[[-.026,.006],[-.044,.02],[-.052,.042],[-.05,.066],[-.04,.084],[-.026,.088],[-.022,.07],[-.03,.05],[-.026,.03]],toS,mul(sk,.92),LIT,[.6,-.4],kk*.006);
  // тыльная сторона кисти
  const BACK=[[-.03,-.004],[.028,-.006],[.042,.03],[.046,.07],[.036,.086],[.012,.091],[-.012,.09],[-.032,.082],[-.036,.04]];skinFill(c,BACK,toS,sk,LIT,[.5,-.3],kk*.008);
  // костяшки: светлеют при сжатии
  for(const [u,i] of [[-.024,0],[-.007,1],[.01,2],[.027,3]]){const p=toS(u,.086);c.fillStyle=css(mix(sk,[1,.93,.86],.2+.35*sq),.55);c.beginPath();c.ellipse(p[0],p[1],kk*.0085,kk*.006,a,0,TAU);c.fill();}
  // пальцы загнуты от костяшек вниз и к тебе — видны их спинки
  for(const [u,w,l] of [[-.024,.0185,.02],[-.006,.019,.022],[.012,.018,.02],[.029,.0165,.017]]){skinFill(c,[[u-w/2,.088],[u+w/2,.088],[u+w/2*.95,.088+l*(1-.12*sq)],[u,.092+l*(1-.12*sq)],[u-w/2*.95,.088+l*(1-.12*sq)]],toS,mul(sk,.86),LIT,[.3,-.8],kk*.005);}
  return {toS};}
function sleevePOV(c,pts,ws,cuff){// рукав пальто: трубка через экранные точки, ws — ширины; у кисти — манжета рубашки
  const [L,R]=offs(pts,ws);c.save();crPath(c,L.concat(R.slice().reverse()),true);const g=c.createLinearGradient(pts[0][0],pts[0][1],pts[pts.length-1][0],pts[pts.length-1][1]);g.addColorStop(0,'#1d1e23');g.addColorStop(1,'#0b0b0e');c.fillStyle=g;c.fill();
  c.strokeStyle='rgba(255,205,150,.28)';c.lineWidth=3;crPath(c,L,false);c.stroke();c.strokeStyle='rgba(0,0,0,.5)';c.lineWidth=2;for(let i=1;i<pts.length-1;i++){const a=L[i],b=R[i];c.beginPath();c.moveTo(lerp(a[0],b[0],.15),lerp(a[1],b[1],.15));c.quadraticCurveTo((a[0]+b[0])/2+8,(a[1]+b[1])/2+10,lerp(a[0],b[0],.7),lerp(a[1],b[1],.7));c.stroke();}c.restore();
  if(cuff){c.save();c.strokeStyle='#cfccc6';c.lineCap='round';c.lineWidth=ws[0]*.16;c.beginPath();c.moveTo(lerp(L[0][0],R[0][0],.08),lerp(L[0][1],R[0][1],.08));c.lineTo(lerp(L[0][0],R[0][0],.85),lerp(L[0][1],R[0][1],.85));c.stroke();c.restore();}}
/* ---------- 5 · «Ты молча встряхиваешь сумкой»: от первого лица, сумка в твоей руке, Вадим за ней размыт ---------- */
function bagPOV(c,lt,t,o){const E0=[MAXP[0],1.68,MAXP[2]],yaw=61.7+(o.yaw||0),C=CAM(E0,yaw,o.pitch,o.f);const f=[Math.sin(yaw*DG),Math.cos(yaw*DG)],r=[Math.cos(yaw*DG),-Math.sin(yaw*DG)];
  // Вадим и улица — фон, размыты
  const vp=P(C,VADP),vk=C.f/vp[2];street(c,C,t,{objs:[{d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.05,ls:1,rimA:.6,amb:.66,mo:o.vmo,ang:1,lh:o.vlh||[-.24,.9],rh:[.25,.92]})}],rainO:{n:200}});
  c.save();c.filter=`blur(${o.blur}px)`;c.drawImage(c.canvas,0,0);c.restore();
  // кулак и сумка в 3D
  const sh=o.sh||0,F=[E0[0]+f[0]*o.fd+r[0]*o.fr,1.68-o.fdn+sh*.05,E0[2]+f[1]*o.fd+r[1]*o.fr],L=[{d:[.5,.8,.4],col:[1,.82,.6],I:.9},{d:[-.6,.4,-.5],col:[.55,.66,1],I:.45},{d:[f[0],.3,f[1]],col:[1,.78,.5],I:.5}],amb=[.46,.5,.64];
  const bo={pos:[F[0],F[1]-.31+sh*.012,F[2]],yaw:yaw+180+sh*6,roll:sh*9,tilt:sh*4,grip:F,L,amb,wet:.4};duffel3(c,C,bo);
  // рукав и кисть
  const k=C.f/tc(C,F)[2],Fs=P(C,F),W2=P(C,[F[0]-f[0]*.07+r[0]*.02,F[1]+.035,F[2]-f[1]*.07+r[1]*.02]),Ew=P(C,[E0[0]+r[0]*.24+f[0]*.12,1.68-.62,E0[2]+r[1]*.24+f[1]*.12]);
  const a=-Math.PI/2-.32,mid=[lerp(W2[0],Ew[0],.5)+40,lerp(W2[1],Ew[1],.5)];sleevePOV(c,[W2,mid,Ew],[k*.085,k*.14,k*.24],true);
  fistPOV(c,W2,a,k*1.05,{sq:o.sq});}
SC2.shake=(c,lt,d,t)=>{const sh=[.25,.8,1.35].reduce((a,k)=>a+(lt>k?Math.exp(-(lt-k)*7)*Math.sin((lt-k)*34):0),0),down=E.outC(inv(.3,.7,lt));
  const lift=E.outC(inv(.0,.35,lt));bagPOV(c,lt,t,{pitch:-17,yaw:7,f:760,fd:.55,fr:.17,fdn:.27-.08*lift,sh,blur:4.5,vmo:down<.5?.6*Math.abs(Math.sin(lt*12)):0,sq:.3});};
SC2.grip=(c,lt,d,t)=>{const sq=E.outC(inv(.5,1.1,lt)),pull=E.ioC(inv(1.6,3.0,lt));
  bagPOV(c,lt,t,{pitch:-24-pull*10,yaw:-1,f:2000,fd:.47-pull*.1,fr:.06,fdn:.22+pull*.2,sh:0,blur:12,vmo:Math.abs(Math.sin(lt*11))*.7,vlh:[-.4,1.25],sq});};
