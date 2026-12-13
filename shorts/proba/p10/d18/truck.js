"use strict";
/* d18 · мусоровоз снаружи и улица на рассвете (кадры 2 «в кузове мусоровоза», 84–85 «на рассвете мусоровоз … вываливает»).
   Улица в метрах: дорога x −7…0 вдоль z, наш тротуар x 0…4 (камера тут), дальний тротуар и сталинка — x −10.
   Свет: небо рассвета (сверху синее, у горизонта розово-рыжее), фонари ещё горят, мокрый асфальт отражает небо, фонари и фары. */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k,SC=D.sc;
  const SKY=[[0,[.025,.04,.09]],[.55,[.07,.09,.18]],[.86,[.30,.22,.34]],[1,[.78,.48,.46]]],FS={c:[.09,.09,.15],d:60},SODL=[1,.68,.36],ORG=[1,.5,.1];
  const LMP=[-14,6,26,46,66].map(z=>({p:[-.9,7.6,z]})).concat([-4,16,36,56].map(z=>({p:[-6.4,7.0,z],far:1})));
  const skyCol=k=>{for(let i=1;i<SKY.length;i++)if(k<=SKY[i][0]){const [a,ca]=SKY[i-1],[b,cb]=SKY[i];return mix(ca,cb,(k-a)/(b-a));}return SKY[SKY.length-1][1];};
  /* фасад сталинки напротив: окна с переплётом, немногие горят тёплым, остальные отражают рассветное небо */
  function facade(c,C,t,o,XX){const X=XX??-10.2,Z0=-60,Z1=120,HH=24;K.face(c,C,X>0?[[X,0,Z0],[X,HH,Z0],[X,HH,Z1],[X,0,Z1]]:[[X,0,Z1],[X,HH,Z1],[X,HH,Z0],[X,0,Z0]],[.16,.14,.15],{amb:.55,L:[{d:[1,-.2,.3],c:[.7,.6,.7],i:.3}],F:FS});
    for(let z=Z0+2;z<Z1;z+=3.4)for(let fl=0;fl<7;fl++){const y0=1.2+fl*3.1,q=tc(C,[X,y0+1,z]);if(q[2]<.5||q[2]>120)continue;const on=hsh(z*3.1+fl*17)<.24,pk=hsh(z*7.7+fl*3);
      const col=on?mix([1,.74,.4],[1,.88,.66],pk):mix(skyCol(.5+.4*pk),[.03,.035,.05],.7);fill3(c,C,[[X+.01,y0,z],[X+.01,y0+1.9,z],[X+.01,y0+1.9,z+1.5],[X+.01,y0,z+1.5]],css(K.fog(col,q[2],FS)));
      if(q[2]<40){line3(c,C,[X+.02,y0+1.3,z],[X+.02,y0+1.3,z+1.5]);c.strokeStyle='rgba(30,25,25,.7)';c.lineWidth=Math.max(1,C.f/q[2]*.06);c.stroke();line3(c,C,[X+.02,y0,z+.75],[X+.02,y0+1.9,z+.75]);c.stroke();}
      if(on&&q[2]<60){const s=P(C,[X+.02,y0+.9,z+.75]);glow(c,s[0],s[1],C.f/q[2]*1.4,[1,.75,.4],.25);}}
    // карниз и цоколь
    for(const y of [3.4,21.6]){fill3(c,C,[[X+.3,y,Z1],[X+.3,y+.35,Z1],[X+.3,y+.35,Z0],[X+.3,y,Z0]],css(K.fog([.36,.33,.32],30,FS)));}}
  function lampPost(c,C,L,t){const b=[L.p[0]+(L.far?-1.2:1.4),0,L.p[2]],top=[b[0],L.p[1]+.4,b[2]],q=tc(C,b);if(q[2]<.3)return;const k=C.f/q[2];
    const A=P(C,b),T=P(C,top),Hd=P(C,L.p);c.strokeStyle=css(K.fog([.07,.075,.09],q[2],FS));c.lineCap='round';c.lineWidth=Math.max(1.5,k*.16);c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(T[0],T[1]);c.lineTo(Hd[0],Hd[1]);c.stroke();
    c.fillStyle=css([1,.9,.7]);c.beginPath();c.ellipse(Hd[0],Hd[1]+k*.08,Math.max(2,k*.35),Math.max(1,k*.09),0,0,TAU);c.fill();glow(c,Hd[0],Hd[1]+k*.1,k*2.6+10,SODL,.55);glow(c,Hd[0],Hd[1]+k*.1,k*.8+4,[1,.95,.8],.7);}
  /* ---------- мусоровоз: коробки в своих координатах (x поперёк, y вверх, z вперёд) ---------- */
  const OR=[.86,.43,.11],WH=[.74,.74,.70],DK=[.07,.07,.08];
  // профили сбоку [z,y] (по часовой при взгляде с +x): кузов со скатом, бункер сзади, кабина с наклонным стеклом
  const PB=[[2.35,1.0],[2.35,3.2],[1.95,3.45],[-3.55,3.45],[-3.9,3.25],[-3.9,1.0]],PH=[[-3.9,.95],[-3.9,3.25],[-4.35,3.05],[-4.85,1.85],[-4.7,.95]],
    PC=[[4.6,.95],[4.55,2.05],[4.35,2.85],[3.45,3.1],[2.55,3.08],[2.55,.95]];
  const TRK=[{c:[0,.72,0],s:[2.1,.42,9.0],col:DK},{c:[0,.78,4.62],s:[2.5,.42,.2],col:[.16,.16,.17]},{c:[0,3.16,3.65],s:[.3,.16,.3],col:ORG,bcn:1},
    {c:[1.38,2.45,4.25],s:[.08,.45,.18],col:DK},{c:[-1.38,2.45,4.25],s:[.08,.45,.18],col:DK}];
  const trkFaces=(C,tr,mir)=>TRK.flatMap(b=>K.boxFaces(C,b,tr,mir)).concat(K.extrudeFaces(C,PB,-1.25,1.25,WH,tr,mir,'body'),K.extrudeFaces(C,PH,-1.25,1.25,OR,tr,mir,'hop'),K.extrudeFaces(C,PC,-1.22,1.22,OR,tr,mir,'cab'));
  D.truck=(c,C,pos,t,o)=>{o=o||{};const yw=(o.yaw||0)*Math.PI/180,cy_=Math.cos(yw),sy_=Math.sin(yw),tr=p=>[pos[0]+p[0]*cy_+p[2]*sy_,p[1]+(o.lift?o.lift(p):0),pos[2]-p[0]*sy_+p[2]*cy_],ph=(t*1.6)%1,bI=Math.pow(Math.max(0,Math.sin(ph*TAU)),4);
    const Ls=[{d:[.5,-.8,.3],c:[.45,.5,.75],i:.5},{d:[-.2,-.6,-1],c:[1,.62,.35],i:.45}];
    // отражение в мокром асфальте: та же машина вверх ногами, темнее и размыто
    if(o.refl!==false){const RL=K.layer('trkR');for(const f of trkFaces(C,tr,1).sort((a,b)=>b.d-a.d))fill3(RL,C,f.pts,css(mul(f.b.col,.35)));
      RL.globalCompositeOperation='destination-in';const gy=P(C,[pos[0],0,pos[2]])[1];RL.fillStyle=lg(RL,0,gy,0,gy+500,[[0,'rgba(0,0,0,.75)'],[1,'rgba(0,0,0,0)']]);RL.fillRect(0,0,W,H);K.blurTo(c,RL,6);}
    const faces=trkFaces(C,tr).sort((a,b)=>b.d-a.d);
    for(const f of faces){const b=f.b;if(b.bcn){K.face(c,C,f.pts,mix(b.col,[1,.85,.5],bI),{amb:.6+bI,L:Ls,F:FS});continue;}
      if(b.tag==='cab'&&f.n[2]>.5&&f.n[1]>.2){K.face(c,C,f.pts,mix([.08,.1,.14],[.55,.5,.6],.35),{amb:.9,F:FS});continue;}   // лобовое стекло
      K.face(c,C,f.pts,b.col,{amb:.26,L:Ls,F:FS});
      if(b.tag==='cab'&&f.n[2]>.9){fill3(c,C,[[-.75,1.05,4.605],[.75,1.05,4.605],[.75,1.6,4.58],[-.75,1.6,4.58]].map(tr),'rgba(10,10,12,.85)');}
      // грязь снизу и полоса на кузове
      if(Math.abs(f.n[0])>.9){const S=path3(c,C,f.pts);if(S){c.save();c.clip();const ys=S.map(s=>s[1]),y0=Math.min(...ys),y1=Math.max(...ys);c.fillStyle=lg(c,0,y0,0,y1,[[0,'rgba(0,0,0,0)'],[.6,'rgba(20,14,8,.12)'],[1,'rgba(20,14,8,.55)']]);c.fillRect(0,y0,W,y1-y0);c.restore();
        if(b.tag==='body'){const sx=f.n[0]>0?1.251:-1.251;fill3(c,C,[[sx,1.25,2.4],[sx,1.25,-3.8],[sx,1.55,-3.8],[sx,1.55,2.4]].map(tr),css(K.fog(OR,tc(C,tr([sx,1.4,0]))[2],FS)));
          for(let z=-3.6;z<2.4;z+=.9){line3(c,C,tr([sx,1.0,z]),tr([sx,3.35,z]));c.strokeStyle='rgba(0,0,0,.18)';c.lineWidth=1.5;c.stroke();}}
        if(b.tag==='cab'){const sx=f.n[0]>0?1.226:-1.226;fill3(c,C,[[sx,2.15,2.95],[sx,2.85,3.05],[sx,2.85,4.25],[sx,2.15,4.3]].map(tr),lg(c,0,0,0,H,[[0,css(skyCol(.75))],[1,'#1b1f2a']]));}}}
}
    // колёса
    for(const z of [3.45,-2.0,-3.2])for(const sx of [-1,1]){const cen=tr([sx*1.26,.52,z]),q=tc(C,cen);if(q[2]<.3)continue;if(!vis(C,cen,[sx*cy_,0,-sx*sy_]))continue;const s=sc(C,q),k=C.f/q[2],rot=t*12;
      c.fillStyle=css(K.fog([.05,.05,.06],q[2],FS));c.beginPath();c.ellipse(s[0],s[1],k*.52*Math.abs(Math.cos(Math.atan2(C.E[2]-cen[2],C.E[0]-cen[0])))+k*.1,k*.53,0,0,TAU);c.fill();
      c.fillStyle=css(K.fog([.32,.32,.34],q[2],FS));c.beginPath();c.ellipse(s[0],s[1],k*.25*Math.abs(Math.cos(Math.atan2(C.E[2]-cen[2],C.E[0]-cen[0])))+k*.05,k*.26,0,0,TAU);c.fill();
      c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=Math.max(1,k*.03);for(let i=0;i<5;i++){const a=rot+i*TAU/5;c.beginPath();c.moveTo(s[0],s[1]);c.lineTo(s[0]+Math.cos(a)*k*.08,s[1]+Math.sin(a)*k*.2);c.stroke();}
      // брызги из-под колеса
      if(o.spray!==false){c.save();c.globalCompositeOperation='screen';for(let i=0;i<14;i++){const h=hsh(i*3.3+z),a=Math.PI*(1.05+.45*h),r=k*(.4+.9*((t*3+h)%1));
        c.fillStyle=`rgba(200,205,220,${(.25*(1-((t*3+h)%1))).toFixed(3)})`;c.beginPath();c.arc(s[0]-Math.cos(a)*r*.9,s[1]+k*.45-Math.abs(Math.sin(a))*r*.4,Math.max(1,k*.03),0,TAU);c.fill();}c.restore();}}
    // фары, габариты, мигалка
    for(const sx of [-.85,.85]){const h=P(C,tr([sx,.95,4.62]));if(h[2]>.3){const k=C.f/h[2];glow(c,h[0],h[1],k*1.5+8,[1,.92,.75],.8);glow(c,h[0],h[1],k*.4+3,[1,1,1],.9);}
      const r=P(C,tr([sx*1.1,1.2,-4.75]));if(r[2]>.3){const k=C.f/r[2];glow(c,r[0],r[1],k*.9+6,[1,.12,.08],.75);}}
    const b=P(C,tr([0,3.18,3.72]));if(b[2]>.3){const k=C.f/b[2];glow(c,b[0],b[1],k*(1.2+2.4*bI)+6,ORG,.25+.7*bI);if(bI>.1)pool(c,C,tr([0,.01,3.7]),[1,0,0],[0,0,1],5,ORG,.18*bI);}};
  /* ---------- улица целиком ---------- */
  D.dawnStreet=(c,C,t,o)=>{o=o||{};const hz=C.cy-C.f*Math.tan(C.pitch*Math.PI/180);
    c.fillStyle=lg(c,0,hz-1400,0,hz+20,SKY.map(([k,col])=>[k,css(col)]));c.fillRect(0,0,W,H);
    // город за сталинкой: силуэты
    for(let i=0;i<30;i++){const p=P(C,[-26-hsh(i*3)*40,0,-40+hsh(i*5)*190]);if(p[2]<1)continue;const k=C.f/p[2],hh=(14+hsh(i*7.7)*40)*k,ww=(8+hsh(i*3.3)*14)*k;
      c.fillStyle=css(mix(skyCol(.6),[.1,.1,.16],.55));c.fillRect(p[0]-ww/2,p[1]-hh,ww,hh);}
    facade(c,C,t,o);if(o.near)facade(c,C,t,o,5.2);
    // дорога, тротуары, бордюры
    const road=[[-7,0,-60],[0,0,-60],[0,0,140],[-7,0,140]],nearS=[[0,.15,-60],[5.4,.15,-60],[5.4,.15,140],[0,.15,140]],farS=[[-10.2,.15,-60],[-7,.15,-60],[-7,.15,140],[-10.2,.15,140]];
    const grd=(pts,col)=>{const S=path3(c,C,pts);if(!S)return;const ys=S.map(s=>s[1]);c.fillStyle=lg(c,0,Math.min(...ys),0,Math.max(...ys),[[0,css(K.fog(col,80,FS))],[1,css(col)]]);c.fill();};
    grd(farS,[.07,.065,.075]);grd(road,[.022,.025,.032]);
    // мокрый асфальт: отражение неба полосой и фонарей
    const RF=K.layer('strR');RF.fillStyle=lg(RF,0,hz,0,hz+700,[[0,css(skyCol(.92),.35)],[.35,css(skyCol(.7),.12)],[1,'rgba(0,0,0,0)']]);RF.fillRect(0,hz,W,800);
    for(const L of LMP){const m=P(C,[L.p[0],-L.p[1]*.95,L.p[2]]);if(m[2]<.5)continue;const k=C.f/m[2];RF.save();RF.translate(m[0],m[1]);RF.scale(1,3.2);RF.fillStyle=rg(RF,0,0,0,0,0,k*1.2+6,[[0,css(SODL,.55)],[1,css(SODL,0)]]);RF.fillRect(-k*2-8,-k*2-8,k*4+16,k*4+16);RF.restore();}
    c.save();if(path3(c,C,road)){c.clip();c.globalCompositeOperation='screen';c.filter='blur(3px)';c.drawImage(RF.canvas,0,0);}c.restore();
    for(let z=-60;z<140;z+=6)fill3(c,C,[[-3.55,.003,z],[-3.45,.003,z],[-3.45,.003,z+3],[-3.55,.003,z+3]],'rgba(210,205,200,.28)');
    grd(nearS,[.06,.058,.065]);fill3(c,C,[[0,0,-60],[0,0,140],[0,.15,140],[0,.15,-60]],css([.12,.115,.125]));
    for(const L of LMP)pool(c,C,[L.p[0],.01,L.p[2]],[1,0,0],[0,0,1],6.5,SODL,L.far?.16:.3);
    const objs=[];for(const L of LMP)objs.push({d:tc(C,L.p)[2],f:()=>lampPost(c,C,L,t)});
    for(const pc of o.park||[]){objs.push({d:tc(C,[pc.x,.6,pc.z])[2],f:()=>carDraw(c,C,Object.assign({lit:0},pc))});}for(const ob of o.objs||[])objs.push(ob);objs.sort((a,b)=>b.d-a.d);for(const ob of objs)if(ob.d>-1)ob.f();
    if(o.rain!==false)K.rain(c,t,{n:140,a:.6,col:'210,215,235'});};
  /* ---------- кадры ---------- */
  const PARK2=[{x:-6.3,z:8,c:[.10,.12,.16],yaw:180},{x:-6.3,z:19,c:[.55,.56,.6],yaw:180,hatch:1},{x:-6.3,z:33,c:[.3,.06,.06],yaw:180},{x:-.9,z:6,c:[.2,.22,.24]},{x:-.9,z:42,c:[.6,.6,.62],hatch:1}];
  SC.truck_out=(c,lt,d,t)=>{const k=lt/d,zt=23-9*k,C=K.look([4.3,12.5,-2+1.4*k],[-2.4,0,lerp(zt,12,.35)],1080);
    D.dawnStreet(c,C,t,{near:1,park:PARK2,objs:[{d:tc(C,[-2.4,1.5,zt])[2],f:()=>{const L=K.layer('trkMB');for(let j=0;j<3;j++){L.globalAlpha=j?.45:1;D.truck(L,C,[-2.4,0,zt+j*.09],t,{refl:j===0,spray:j===0,yaw:180});}L.globalAlpha=1;c.drawImage(L.canvas,0,0);}}]});};
})();
