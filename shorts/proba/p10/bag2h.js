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
  if(u>.3)c.save(),c.font='600 20px Mont',c.fillStyle='#8a909b',c.textAlign='right',c.globalAlpha=E.outC(inv(.3,.38,u)),c.fillText('Прочитано',w-30,362),c.restore();
  bub(.4,false,['Я в деле.'],'#ffffff','#1b1e25',384);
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
  const sk=[.52,.39,.33],LIT=[.8,.88,1],kpx2=Math.hypot(Q[1][0]-Q[0][0],Q[1][1]-Q[0][1])/PHW;
  // основание ладони и большого пальца — за телефоном, ниже его края; рукав пальто с тонкой манжетой
  const PALM=[[.02,.01],[.019,-.012],[.024,-.03],[.032,-.044],[.06,-.046],[.074,-.032],[.079,-.012],[.073,.012],[.063,.03],[.04,.03]];
  c.save();skinFill(c,PALM,toS,mul(sk,.92),LIT,[.7,.5],kpx2*.006);
  c.save();crPath(c,PALM.map(p=>toS(p[0],p[1])),true);c.clip();const s0=toS(.03,.0),s1=toS(.03,-.014);c.fillStyle=lg(c,s0[0],s0[1],s1[0],s1[1],[[0,'rgba(20,10,8,.55)'],[1,'rgba(20,10,8,0)']]);c.fillRect(0,0,W,H);const b0=toS(.05,-.012),b1=toS(.05,-.046);c.fillStyle=lg(c,b0[0],b0[1],b1[0],b1[1],[[0,'rgba(6,6,10,0)'],[1,'rgba(6,6,10,.55)']]);c.fillRect(0,0,W,H);c.restore();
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
  for(const [fy,fw] of fingers)skinFill(c,[[.0016,fy-fw/2+.001],[.0016,fy+fw/2-.001],[-.0008,fy+fw/2-.0006],[-.003,fy+fw*.26],[-.0035,fy],[-.003,fy-fw*.26],[-.0008,fy-fw/2+.0006]],toS,mul(sk,.72),LIT,[.9,0],kpx2*.0035);
  // большой палец лежит вдоль правого края
  const th=[[.077,-.004],[.071,.012],[.0655,.026],[.061,.037],[.0575,.0435],[.0538,.0445],[.0522,.0405],[.0545,.03],[.0585,.016],[.0615,.002]];
  skinFill(c,th,toS,sk,[.9,.92,1],[.5,.7],kpx2*.006);
  c.fillStyle='rgba(196,190,200,.34)';shapeS(c,[[.0542,.0432],[.0566,.0428],[.0583,.0398],[.0571,.0362],[.0547,.0368],[.0532,.0402]],toS);c.fill();
  c.strokeStyle='rgba(255,236,220,.16)';c.lineWidth=2;crPath(c,[[.071,.012],[.0655,.026],[.061,.037]].map(p=>toS(p[0],p[1])),false);c.stroke();
  c.strokeStyle='rgba(60,30,24,.3)';c.lineWidth=2;crPath(c,[[.0595,.018],[.0628,.0205],[.0662,.019]].map(p=>toS(p[0],p[1])),false);c.stroke();};
