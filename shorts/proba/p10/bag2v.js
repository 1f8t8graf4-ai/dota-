"use strict";
/* «Сумка» v2 — Вадим средним планом в профиль (12.12), рисуется заново в духе принятого nightB:
   плоские цвета, тонкий тёмный контур, тень на лице жёсткой плоскостью (холодная, сиреневая), простые глаза и брови;
   сзади тёплая лампа подъезда — тонкая светлая кромка по затылку, шее и плечу.
   vadimProf(c, ox, oy, s, o): (ox, oy) — ярёмная ямка на экране, s — пикселей на метр, o.dir: +1 смотрит вправо, −1 влево;
   o.mo — рот 0…1 (крик), o.ang — злость 0…1, o.pt — рука указывает 0…1, o.jab — тычок −1…1, o.blink 0…1, o.tilt — голова вперёд-вниз (рад) */
const VZ={skin:[.86,.7,.61],skinS:[.56,.45,.52],hair:[.8,.64,.38],hairS:[.52,.4,.25],suit:[.15,.17,.25],suitS:[.09,.1,.15],shirt:[.68,.75,.86],shirtS:[.45,.5,.64],tie:[.12,.14,.27],ink:'#17161d',rim:[1,.8,.55]};
function vRot(p,c0,a){const s=Math.sin(a),c=Math.cos(a),x=p[0]-c0[0],y=p[1]-c0[1];return [c0[0]+x*c-y*s,c0[1]+x*s+y*c];}
function vadimProf(c,ox,oy,s,o){o=o||{};const dir=o.dir||1,mo=clamp(o.mo||0),ang=o.ang||0,tilt=o.tilt||0,lean=o.lean||0,lw=Math.max(1.4,s*.0024);
  const T=p=>{const q=vRot(p,[0,-.8],-lean);return [ox+q[0]*s*dir,oy-q[1]*s];},TP=a=>a.map(T),path=(a,cl)=>crPath(c,TP(a),cl!==false);
  const hp=[-.01,.09],J=[-.014,.142],ja=-mo*.25,HD=p=>{const q=vRot(p,hp,-tilt);return [q[0],q[1]+(p[1]>.055?.014:p[1]>0?.014*p[1]/.055:0)];},HJ=p=>HD(vRot(p,J,ja));
  const flat=(a,col,cl)=>{path(a,cl);c.fillStyle=css(col);c.fill();};
  const ink=(a,cl,w)=>{path(a,cl);c.strokeStyle=VZ.ink;c.lineWidth=w||lw;c.lineJoin='round';c.lineCap='round';c.stroke();};
  const clipTo=(a,f)=>{c.save();path(a);c.clip();f();c.restore();};
  const rimLine=(a,w,al)=>{c.save();path(a,false);c.strokeStyle=css(VZ.rim,al||.9);c.lineWidth=(w||.0035)*s;c.lineCap='round';c.stroke();c.restore();};
  // ---------- туловище ----------
  const TOR=[[.045,0],[.072,-.025],[.112,-.1],[.125,-.2],[.118,-.34],[.112,-1.2],[-.1,-1.2],[-.11,-.42],[-.126,-.22],[-.13,-.1],[-.122,-.042],[-.096,-.018],[-.064,.008]];
  flat(TOR,VZ.suit);clipTo(TOR,()=>{flat([[-.2,.1],[-.02,.1],[-.03,-.2],[.0,-.8],[-.2,-.8]],VZ.suitS);
    flat([[.05,-.012],[.095,-.1],[.112,-.22],[.122,-.22],[.12,-.1],[.078,-.025]],VZ.suitS);});
  ink(TOR);ink([[.052,-.016],[.092,-.105],[.104,-.24],[.1,-.36]],false,lw*.8);
  rimLine([[-.098,-.035],[-.12,-.1],[-.125,-.22],[-.11,-.42]],.003,.55);
  // рубашка и галстук на груди
  const SH=[[.04,.004],[.068,-.02],[.088,-.09],[.08,-.1],[.058,-.032],[.034,-.008]];flat(SH,VZ.shirt);ink(SH);
  const TIE=[[.06,-.026],[.075,-.036],[.092,-.12],[.098,-.2],[.088,-.212],[.076,-.12],[.056,-.04]];flat(TIE,VZ.tie);clipTo(TIE,()=>{c.strokeStyle='rgba(120,135,190,.55)';c.lineWidth=s*.004;for(let k=0;k<8;k++){const y=-.04-k*.024;path([[.04,y],[.12,y-.03]],false);c.stroke();}});ink(TIE);
  // ---------- шея ----------
  const NECK=[[-.064,.0],[-.068,.06],[-.06,.1],[.035,.075],[.05,.04],[.046,-.004]].map(HD);flat(NECK,VZ.skinS);clipTo(NECK,()=>flat([[.02,.07],[.06,.06],[.06,-.01],[.03,-.01]].map(HD),VZ.skin));ink(NECK);
  rimLine([[-.068,.06],[-.064,.0]].map(HD),.0035,.8);
  // воротник рубашки и ворот пиджака
  const COL=[[.048,.0],[.054,.032],[.01,.044],[-.058,.032],[-.066,.0],[-.01,-.01]];flat(COL,VZ.shirt);clipTo(COL,()=>flat([[-.1,.06],[-.005,.06],[-.005,-.03],[-.1,-.03]],VZ.shirtS));ink(COL);
  const KN=[[.043,.004],[.058,.012],[.062,-.012],[.052,-.03],[.042,-.016]];flat(KN,VZ.tie);ink(KN);
  const LAP=[[-.064,-.002],[-.068,.016],[-.054,.022],[-.046,.0]];flat(LAP,VZ.suitS);ink(LAP);
  // ---------- голова ----------
  const UP=[[-.068,.06],[-.08,.11],[-.098,.17],[-.096,.235],[-.072,.284],[-.026,.304],[.03,.3],[.072,.276],[.092,.244],[.099,.215],[.095,.204],[.104,.181],[.115,.161],[.126,.147],[.121,.139],[.107,.136],[.101,.132],[.104,.122],[.101,.1145]];
  const JAW=[[.1,.1105],[.102,.102],[.094,.093],[.096,.083],[.088,.07],[.07,.062],[.035,.068]];
  const HEAD=UP.map(HD).concat(JAW.map(HJ));
  flat(HEAD,VZ.skin);
  // тень на лице жёсткой плоскостью: висок → скула → угол челюсти, всё сзади — в тени
  clipTo(HEAD,()=>{flat([[.04,.25],[.052,.205],[.058,.168],[.046,.135],[.055,.1],[.072,.07],[.06,.04],[-.2,.0],[-.2,.35],[.03,.35]].map(p=>p[1]<.115?HJ(p):HD(p)),VZ.skinS);
    flat([[.064,.21],[.096,.208],[.094,.186],[.07,.186]].map(HD),mix(VZ.skin,VZ.skinS,.55));
    flat([[.108,.138],[.122,.14],[.114,.131],[.103,.131]].map(HD),mix(VZ.skin,VZ.skinS,.6));
    flat([[.094,.099],[.101,.098],[.098,.09],[.09,.093]].map(HJ),mix(VZ.skin,VZ.skinS,.6));});
  if(mo>.05){const ul=HD([.101,.1145]),ll=HJ([.1,.1105]),mc=HD([.084,.113]),mcl=HJ([.084,.11]);const M=[ul,HD([.088,.1125]),mc,HJ([.07,.1]),mcl,HJ([.088,.105]),ll];flat(M,[.12,.04,.05]);if(mo>.4)flat([HJ([.074,.103]),HJ([.09,.104]),HJ([.088,.1]),HJ([.074,.099])],[.55,.22,.25]);
    const tth=[HD([.099,.114]),HD([.089,.1125]),HD([.0895,.107]),HD([.099,.1085])];flat(tth,[.92,.9,.86]);if(mo>.4){const lt2=[HJ([.097,.1095]),HJ([.089,.109]),HJ([.0895,.1135]),HJ([.097,.114])];flat(lt2,[.84,.82,.78]);}}
  ink(HEAD.slice(0,HEAD.length-1),false);ink([[.07,.062],[.02,.075],[-.012,.1],[-.02,.13]].map(HJ),false,lw*.7);
  rimLine([[-.08,.11],[-.098,.17],[-.096,.235],[-.072,.284]].map(HD),.004,.95);
  // губы, рот
  if(mo<=.05){ink([[.101,.1145],[.092,.1135],[.084,.113]].map(HD),false,lw*.9);}
  else ink([[.084,.113],[.084,.11]].map((p,i)=>i?HJ(p):HD(p)),false,lw*.8);
  c.fillStyle=css(mix(VZ.skin,[.7,.35,.38],.35));path([[.104,.122],[.101,.1145],[.088,.1135],[.09,.12]].map(HD));c.fill();path([[.1,.1105],[.102,.102],[.094,.1],[.087,.107]].map(HJ));c.fill();
  // ноздря и складка у носа
  ink([[.108,.141],[.112,.1385]].map(HD),false,lw*.9);ink([[.104,.144],[.097,.132],[.089,.121]].map(HD),false,lw*.6);
  // глаз и бровь
  const bl=clamp(o.blink||0);if(bl<.6){const EYE=[[.072,.196],[.08,.199],[.09,.195],[.088,.19],[.08,.188],[.073,.19]].map(HD);flat(EYE,[.9,.88,.86]);clipTo(EYE,()=>{const ir=T(HD([.0855,.193]));c.fillStyle='#3a3530';c.beginPath();c.ellipse(ir[0],ir[1],s*.0045,s*.0052,0,0,TAU);c.fill();});}
  ink([[.07,.196],[.08,.2],[.091,.195]].map(HD),false,lw*1.25);ink([[.073,.189],[.081,.187],[.088,.19]].map(HD),false,lw*.6);
  const BR=[[.063,.212+ang*.002],[.08,.219],[.1,.212-ang*.011],[.099,.205-ang*.011],[.08,.211],[.065,.207+ang*.002]].map(HD);flat(BR,VZ.hairS);
  // ухо в тени
  const EAR=[[-.012,.188],[-.032,.196],[-.046,.183],[-.048,.155],[-.036,.13],[-.02,.128],[-.014,.15]].map(HD);flat(EAR,VZ.skinS);ink(EAR);ink([[-.02,.178],[-.034,.183],[-.038,.162],[-.03,.145]].map(HD),false,lw*.7);
  rimLine([[-.034,.196],[-.046,.183],[-.048,.155],[-.036,.13]].map(HD),.003,.8);
  // волосы: светлые, пробор, зачёс назад с объёмом
  const HR=[[.076,.27],[.064,.297],[.032,.322],[-.02,.326],[-.068,.307],[-.099,.27],[-.108,.22],[-.102,.172],[-.086,.132],[-.066,.128],[-.058,.16],[-.046,.198],[-.016,.194],[-.008,.168],[.003,.17],[.014,.206],[.042,.24],[.062,.262]].map(HD);
  flat(HR,VZ.hair);clipTo(HR,()=>{flat([[-.2,.21],[-.07,.215],[-.035,.2],[-.01,.17],[.02,.0],[-.2,.0]].map(HD),VZ.hairS);c.strokeStyle=css(mul(VZ.hairS,.8),.6);c.lineWidth=lw*.7;
    for(let k=0;k<5;k++){const y=.25+k*.014;path([[.06-k*.006,y+.012],[.0,y+.03],[-.06,y+.012],[-.096,y-.03]].map(HD),false);c.stroke();}});ink(HR);
  rimLine([[-.02,.326],[-.068,.307],[-.099,.27],[-.108,.22],[-.102,.172]].map(HD),.0045,1);
  // ---------- рука: от плеча, указательный палец ----------
  const pt=clamp(o.pt||0),jab=(o.jab||0)*.022,Sh=[-.006,-.078],Wd=[lerp(.06,.25,pt)+jab,lerp(-.6,-.12,pt)+jab*.4],L1=.29,L2=.26,d=Math.min(Math.hypot(Wd[0]-Sh[0],Wd[1]-Sh[1]),L1+L2-.003);
  const a0=Math.atan2(Wd[1]-Sh[1],Wd[0]-Sh[0]),b0=Math.acos(clamp((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1)),El=[Sh[0]+Math.cos(a0-b0)*L1,Sh[1]+Math.sin(a0-b0)*L1],Wr=[Sh[0]+Math.cos(a0)*d,Sh[1]+Math.sin(a0)*d];
  const S0=[Sh[0]-.035,Sh[1]+.05],[AL,AR]=offs([S0,Sh,El,Wr],[.1,.128,.112,.088]);const ARM=AL.concat([[Wr[0]+(Wr[0]-El[0])*.02,Wr[1]+(Wr[1]-El[1])*.02]]).concat(AR.slice().reverse());
  flat(ARM,VZ.suit);clipTo(ARM,()=>{const sh2=AR.map(p=>p).concat(AR.slice().reverse().map(p=>[p[0]+(El[0]-p[0])*.0+0,(p[1]+(El[1]-p[1])*.45)]));flat(sh2,VZ.suitS);});ink(ARM);
  ink([[El[0]-.03,El[1]+.02],[El[0],El[1]-.01],[El[0]+.03,El[1]+.005]],false,lw*.7);rimLine(AL.slice(0,2),.003,.6);
  // манжета и кисть
  const fa=Math.atan2(Wr[1]-El[1],Wr[0]-El[0]),R=(lx,ly)=>[Wr[0]+lx*Math.cos(fa)-ly*Math.sin(fa),Wr[1]+lx*Math.sin(fa)+ly*Math.cos(fa)];
  const CUF=[R(-.008,.042),R(.012,.042),R(.012,-.04),R(-.008,-.04)];flat(CUF,VZ.shirt);ink(CUF);
  const FIST=[R(.01,.036),R(.05,.042),R(.074,.034),R(.082,.012),R(.078,-.016),R(.06,-.032),R(.03,-.034),R(.01,-.028)];
  const IDX=[R(.062,.036),R(.135,.036),R(.142,.028),R(.135,.019),R(.07,.016)];const THB=[R(.022,.04),R(.06,.052),R(.072,.046),R(.066,.036),R(.03,.03)];
  flat(IDX,VZ.skin);ink(IDX);flat(FIST,VZ.skin);clipTo(FIST,()=>flat([R(.0,-.0),R(.1,-.0),R(.1,-.05),R(.0,-.05)],VZ.skinS));ink(FIST);
  ink([R(.05,.018),R(.072,.012)],false,lw*.6);ink([R(.045,.0),R(.07,-.006)],false,lw*.6);ink([R(.04,-.016),R(.064,-.02)],false,lw*.6);
  flat(THB,mix(VZ.skin,VZ.skinS,.2));ink(THB);
  return {head:T(HD([.03,.2])),hand:T(R(.14,.028))};}

/* ---------- 4 · Вадим кричит: профиль средним планом, за спиной светится дверь подъезда ---------- */
/* SC2.yell v3 (12.12, разбор Андрея и Gemini: профиль крупно — «страшный») — средний план через твоё правое плечо:
   Вадим во весь рост у подъезда, злость — позой и жестом, свет общий с улицей (контровой от лампы подъезда), лицо небольшое. */
const YLC=mk(W,H),YLX=YLC.getContext('2d');
SC2.yell=(c,lt,d,t)=>{const u=lt/d,dv=[.881,.474],lf=[-.474,.881],back=.95-.08*E.ioC(u),side=.78;
  const E0=[MAXP[0]-dv[0]*back-lf[0]*side,1.66,MAXP[2]-dv[1]*back-lf[1]*side],C=CAM(E0,41+1.2*E.ioC(u),-3,1300);
  street(c,C,t,{rain:false});c.save();c.filter='blur(3px)';c.drawImage(c.canvas,0,0);c.restore();
  const lp=P(C,ELAMP);glow(c,lp[0],lp[1],700,[1,.72,.42],.22);
  // Вадим: тянется к тебе, тычет пальцем, рот открывается в такт крику
  const vp=P(C,VADP),vk=C.f/vp[2],ph=lt*6.2,jab=Math.max(0,Math.sin(ph))*.07,mo=clamp(.25+.75*Math.abs(Math.sin(lt*5.3)*.75+Math.sin(lt*3.1)*.25),0,1);
  man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.3,ls:1,rimA:.85,amb:.72,mo,ang:1,look:[-.6,0],
    lh:[-.68-jab,1.36+jab*.2],lb:1,lhand:'point',rh:[.3,1.0+.06*Math.sin(ph+1.3)],rb:1,rhand:'relax',fl:-.03,fr:.04});
  // капли дождя в свете лампы — перед ним
  c.save();c.globalCompositeOperation='screen';for(let i=0;i<140;i++){const x=hsh(i*3.7)*W,sp=1500+hsh(i*2.3)*700,y=((hsh(i*5.9)*H+lt*sp)%(H+200))-100,l=60+hsh(i*7.1)*90,a=.06+.32*Math.max(0,1-Math.hypot(x-lp[0],y-lp[1])/900);
    c.strokeStyle=`rgba(255,222,185,${a})`;c.lineWidth=1.6;c.beginPath();c.moveTo(x,y);c.lineTo(x-l*.08,y+l);c.stroke();}c.restore();
  // твоё плечо и затылок — спиной, в размытии на переднем плане
  YLX.setTransform(1,0,0,1,0,0);YLX.clearRect(0,0,W,H);const mp=P(C,[MAXP[0],0,MAXP[2]]),mk2=C.f/mp[2];
  man2(YLX,mp[0],mp[1],mk2,{who:'max',v:'b',t:.25,ls:1,rimA:.7,amb:.3});YLX.globalCompositeOperation='source-atop';YLX.fillStyle='rgba(9,9,12,.88)';YLX.fillRect(0,0,W,H);YLX.globalCompositeOperation='source-over';
  c.save();c.filter='blur(16px)';c.drawImage(YLC,0,0);c.restore();};
/* SC2.shake v3 — «Ты молча встряхиваешь сумкой»: та же камера через твоё плечо, рука-силуэт поднимает сумку с деньгами,
   Вадим замолкает. SC2.grip v3 — «и посреди его крика решаешь: не сейчас»: сумка крупно на уровне пояса, Вадим кричит
   в размытии, сумку отдёргивают вверх из кадра. Кисть крупно не показываем (разбор Gemini). */
const DV3=[.881,.474],RV3=[.474,-.881],BL3=[{d:[.5,.8,.4],col:[1,.82,.6],I:.9},{d:[-.6,.4,-.5],col:[.55,.66,1],I:.45},{d:[.88,.3,.47],col:[1,.78,.5],I:.5}],BA3=[.46,.5,.64];
function yCam(u,yo,fo){const back=.95-.08*E.ioC(u),side=.78,E0=[MAXP[0]-DV3[0]*back+.474*side,1.66,MAXP[2]-DV3[1]*back-.881*side];return CAM(E0,41+(yo||0),-3,fo||1300);}
function shakeOf(lt,ks){return ks.reduce((a,k)=>a+(lt>k?Math.exp(-(lt-k)*6)*Math.sin((lt-k)*30):0),0);}
SC2.shake=(c,lt,d,t)=>{const u=lt/d,C=yCam(1,1.2+.8*E.ioC(u),1300+120*E.ioC(u));street(c,C,t,{rain:false});c.save();c.filter='blur(3px)';c.drawImage(c.canvas,0,0);c.restore();
  const lp=P(C,ELAMP);glow(c,lp[0],lp[1],700,[1,.72,.42],.22);
  const lift=E.outC(inv(.0,.5,lt)),sh=shakeOf(lt,[.75,1.35,1.95]),quiet=E.ioC(inv(.7,1.2,lt));
  const vp=P(C,VADP),vk=C.f/vp[2],mo=(1-quiet)*clamp(.3+.7*Math.abs(Math.sin(lt*5.3)),0,1);
  man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.3,ls:1,rimA:.85,amb:.72,mo,ang:1-quiet*.6,look:[-.7,.5*quiet],lh:[-.3+.1*quiet,1.0-.05*quiet],lb:-1,rh:[.3,1.0],rb:1});
  const H3=[MAXP[0]+DV3[0]*.5+RV3[0]*.12,1.1+.42*lift+sh*.035,MAXP[2]+DV3[1]*.44+RV3[1]*.16];
  duffel3(c,C,{pos:[H3[0],H3[1]-.31+sh*.01,H3[2]],yaw:C.yaw+180+sh*7,roll:sh*10,tilt:sh*4,grip:H3,L:BL3,amb:BA3,wet:.4,open:1});
  for(let i=0;i<150;i++){const x=hsh(i*3.7)*W,sp=1500+hsh(i*2.3)*700,y=((hsh(i*5.9)*H+lt*sp)%(H+200))-100,l=60+hsh(i*7.1)*90,a=.05+.3*Math.max(0,1-Math.hypot(x-lp[0],y-lp[1])/900);
    c.strokeStyle=`rgba(255,222,185,${a})`;c.lineWidth=1.6;c.beginPath();c.moveTo(x,y);c.lineTo(x-l*.08,y+l);c.stroke();}
  const fp=P(C,[MAXP[0],0,MAXP[2]]),mk2=C.f/fp[2],Hs=P(C,H3),kh=C.f/tc(C,H3)[2];
  YLX.setTransform(1,0,0,1,0,0);YLX.clearRect(0,0,W,H);man2(YLX,fp[0],fp[1],mk2,{who:'max',v:'b',t:.25,ls:1,rimA:.7,amb:.3,behind:[1],rh:[.12,1.15],lh:[-.24,.9]});
  {const S0=[fp[0]+mk2*.98*.19*1.11,fp[1]-mk2*1.43],Em=[lerp(S0[0],Hs[0],.55)+mk2*.05,lerp(S0[1],Hs[1],.55)+mk2*.07],pts=[S0,Em,[Hs[0]-kh*.02,Hs[1]-kh*.01]];
   const [Lf,Rt]=offs(pts,[mk2*.12,mk2*.1,kh*.095]);YLX.fillStyle='#0b0b0e';crPath(YLX,Lf.concat(Rt.slice().reverse()),true);YLX.fill();
   YLX.save();YLX.translate(Hs[0],Hs[1]-kh*.015);YLX.rotate(.35);rr(YLX,-kh*.055,-kh*.05,kh*.11,kh*.085,kh*.032);YLX.fill();for(let j=0;j<4;j++){rr(YLX,-kh*.05+j*kh*.026,kh*.022,kh*.024,kh*.03,kh*.011);YLX.fill();}YLX.restore();}
  YLX.globalCompositeOperation='source-atop';YLX.fillStyle='rgba(9,9,12,.9)';YLX.fillRect(0,0,W,H);YLX.globalCompositeOperation='source-over';
  c.save();c.filter='blur(7px)';c.drawImage(YLC,0,0);c.restore();};
SC2.grip=(c,lt,d,t)=>{const G6=[MAXP[0]+DV3[0]*.44+RV3[0]*.16,1.36,MAXP[2]+DV3[1]*.44+RV3[1]*.16],E6=[G6[0]-DV3[0]*.8+RV3[0]*.06,1.0,G6[2]-DV3[1]*.8+RV3[1]*.06];
  const yw=Math.atan2(VADP[0]-E6[0],VADP[2]-E6[2])/DG+3,u=lt/d,C=CAM(E6,yw+1.5*E.ioC(u),7,1250+90*E.ioC(u));
  const vp=P(C,VADP),vk=C.f/vp[2],ph=lt*6.2,mo=clamp(.3+.7*Math.abs(Math.sin(lt*5.6)*.75+Math.sin(lt*3.3)*.25),0,1);
  street(c,C,t,{rain:false,objs:[{d:tc(C,VADP)[2],f:()=>man2(c,vp[0],vp[1],vk,{who:'vadim',v:'f',t:-.15,ls:1,rimA:.85,amb:.72,mo,ang:1,look:[-.2,.6],lh:[-.66,1.33+.05*Math.sin(ph)],lb:1,lhand:'point',rh:[.3,1.0],rb:1})}]});
  c.save();c.filter='blur(7px)';c.drawImage(c.canvas,0,0);c.restore();const lp=P(C,ELAMP);glow(c,lp[0],lp[1],600,[1,.72,.42],.2);
  const pull=E.inC(inv(1.85,2.75,lt)),sw=Math.sin(lt*2.1)*.6*(1-pull);
  const G=[G6[0]-DV3[0]*.42*pull,G6[1]+.62*pull,G6[2]-DV3[1]*.42*pull];
  duffel3(c,C,{pos:[G[0],G[1]-.31,G[2]],yaw:C.yaw+180+sw*3,roll:sw*3+pull*14,tilt:-pull*10,grip:G,L:BL3,amb:BA3,wet:.5,open:1});
  {// твоя рука — тёмный силуэт в перчатке, рукав уходит за левый верхний край; свет лампы — только по краю
   const g=P(C,G),k=C.f/tc(C,G)[2],X2=YLX;X2.setTransform(1,0,0,1,0,0);X2.clearRect(0,0,W,H);const sl=[[g[0]-k*.62,g[1]-k*.78],[g[0]-k*.24,g[1]-k*.3],[g[0]-k*.03,g[1]-k*.06]];
   const [Lf,Rt]=offs(sl,[k*.15,k*.12,k*.1]);X2.fillStyle='#0b0b0e';crPath(X2,Lf.concat(Rt.slice().reverse()),true);X2.fill();
   X2.save();X2.translate(g[0],g[1]-k*.015);X2.rotate(.5);X2.fillStyle='#0d0d10';rr(X2,-k*.055,-k*.05,k*.11,k*.085,k*.032);X2.fill();
   X2.fillStyle='#121217';for(let j=0;j<4;j++){rr(X2,-k*.05+j*k*.026,k*.022,k*.024,k*.03,k*.011);X2.fill();}X2.restore();
   X2.globalCompositeOperation='source-atop';const gr=X2.createLinearGradient(g[0]+k*.2,g[1]-k*.25,g[0]-k*.05,g[1]);gr.addColorStop(0,'rgba(255,200,140,.35)');gr.addColorStop(.25,'rgba(255,200,140,0)');X2.fillStyle=gr;X2.fillRect(0,0,W,H);X2.globalCompositeOperation='source-over';
   c.save();c.filter='blur(2px)';c.drawImage(YLC,0,0);c.restore();}
  for(let i=0;i<120;i++){const x=hsh(i*3.1)*W,sp=1700+hsh(i*2.9)*700,y=((hsh(i*6.1)*H+lt*sp)%(H+200))-100,l=70+hsh(i*7.3)*100,a=.05+.28*Math.max(0,1-Math.hypot(x-lp[0],y-lp[1])/900);
    c.strokeStyle=`rgba(255,222,185,${a})`;c.lineWidth=1.8;c.beginPath();c.moveTo(x,y);c.lineTo(x-l*.08,y+l);c.stroke();}};
