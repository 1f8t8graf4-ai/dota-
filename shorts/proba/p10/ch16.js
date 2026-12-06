"use strict";
/* «Духless» v15 — первые 40 с по сценарию 10.2 (07.12; Андрей: «го на 1–3», «руки ток делай, не надо обрубки»).
   Поверх v14 (ch15.js) — только то, что Андрей и Gemini разобрали:
     руки — на суставах (rig16.js);
     0–8 с — от первого лица: веки, пресс ползёт на тебя, экран айфона «03 · Скорая»;
     переговорная — стол по диагонали, люди на разной глубине, контровой свет из окон Сити, передний план в расфокусе;
     кабинет — темно, на столе светится ночной план «Рая» и подсвечивает шефа снизу;
     VIP — стена темнее и в размытии, Вадим сидит за столом, бутылки и бокалы спереди;
     клуб — бетонный зал вглубь, колонны в дымке, луч сверху; бар — стойка вглубь, боке;
     баги v14 — карточка главы не на лице, бирки «Рая» не наезжают, «пять нулей» без «битого» кирпича, один айфон 4S, минус у перевода Вадима;
     клей картинки — виньетка, свечение, пыль, два цвета на сцену; плашки с уголками-видоискателями.
   Кадры: node render.mjs ch16 v13 <папка> shots t1,…   Ролик: N=1194 NW=4 node render.mjs ch16 v13 out.mp4 */

/* =====================================================================
   ПЕРЕГОВОРНАЯ: ты у угла стола; Гарридо близко слева, шеф дальше, молодой у окна — по диагонали
   ===================================================================== */
const MT={E0:[-2,-146,-66],E1:[2,-145,-50],T0:[8,-96,200],T1:[10,-96,200],f:1500,
  G0:[-21,84],A:.918,ZW:340,   // дальний край стола: точка перед Гарридо и угол к оси x (стол уходит вглубь вправо)
  seats:[{w:'gar',s:0,o:22,y:-112},{w:'boss',s:48,o:24,y:-113},{w:'helper',s:158,o:22,y:-111.5}]};
const C16={};   // что запомнить для плашек: лица на экране
const v3=(a,b,s=1)=>[a[0]+b[0]*s,a[1]+b[1]*s,a[2]+b[2]*s];
C2A.meet=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},k=c1io(u),TY=-74;
  const E=[lp(MT.E0[0],MT.E1[0],k),MT.E0[1]+.5*Math.sin(t*.8),lp(MT.E0[2],MT.E1[2],k)],cam=C3(E,[lp(MT.T0[0],MT.T1[0],k),MT.T0[1],lp(MT.T0[2],MT.T1[2],k)],MT.f,0);
  const D=[Math.cos(MT.A),0,Math.sin(MT.A)],N=[Math.sin(MT.A),0,-Math.cos(MT.A)],G0=[MT.G0[0],TY,MT.G0[1]];   // D — вдоль края, N — от края к тебе
  // комната: тёмная, свет — только из окна за людьми
  c.fillStyle='#232931';c.fillRect(-W,-H,3*W,3*H);
  const WZ=MT.ZW,win=pj(cam,[[-460,-330,WZ],[520,-330,WZ],[520,-4,WZ],[-460,-4,WZ]]),far=cam.P(0,-121,100000),hy=far[1];
  if(win){c.save();PP(c,win);c.clip();c.translate(far[0]-540,0);c1city(c,hy+40,true,5);c.restore();
    c.save();PP(c,win);c.clip();c.globalCompositeOperation='screen';const sp=cam.P(260,-300,WZ);
    c.fillStyle=RG(c,sp[0],sp[1],0,1100,[[0,'rgba(255,250,236,.9)'],[.3,'rgba(236,244,255,.5)'],[1,'rgba(200,220,240,.16)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
    for(let x=-460;x<=520;x+=98){const q=pj(cam,[[x-3,-330,WZ],[x+3,-330,WZ],[x+3,-4,WZ],[x-3,-4,WZ]]);if(q){PP(c,q);c.fillStyle='#1b2026';c.fill();}}
    [[-330,-318],[-150,-144],[-12,-4]].forEach(([y0,y1])=>{const q=pj(cam,[[-460,y0,WZ],[520,y0,WZ],[520,y1,WZ],[-460,y1,WZ]]);if(q){PP(c,q);c.fillStyle='#1b2026';c.fill();}});}
  {const q=pj(cam,[[-460,-330,-40],[520,-330,-40],[520,-330,WZ],[-460,-330,WZ]]);if(q){PP(c,q);c.fillStyle='#191d23';c.fill();}
    for(const x of [-160,10,180]){const q2=pj(cam,[[x-5,-329,20],[x+5,-329,20],[x+5,-329,WZ-20],[x-5,-329,WZ-20]]);if(q2){PP(c,q2);c.fillStyle='rgba(225,236,248,.5)';c.fill();}}}
  C16.meetBg&&C16.meetBg(c,t,cam,win);
  const tC=[[1.4,2.45],[2.75,3.55]],tR=[[2.45,3.3],[3.75,4.6]],tL=[[3.45,4.45]];
  const FG={sk:'#c99f8c',ss:'#7f6060',sd:'#523e42',rim:'#f4f8ff'},FB={sk:'#c79d8b',ss:'#7d5e5d',sd:'#523d40',rim:'#f4f8ff'},FH={sk:'#cfa591',ss:'#846462',sd:'#563f43',rim:'#f4f8ff'};
  const lean=c2k(t,[[1.1,0],[2.1,1],[4.1,1],[4.7,.55]]);
  const P={gar:{F:FG,jk:{c:'#2f343e',s:'#1d2128',d:'#121519'},shirt:'#dfe5ec',shirtS:'#93a0b1',tie:'#26324c',hair:c1hair('#2a2220','#160f0d','short'),glasses:1,mouth:'smirk',
      dx:c2k(t,[[0,1.2],[3,1.2],[3.4,.3]]),look:c2k(t,[[0,.3],[3,.3],[3.4,.06]]),talk:c2talk(t,tL,2),nod:.6*c2bump(t,[1.9,4.05]),tilt:.02*Math.sin(t*6.1+1)*c2on(t,tL),open:.46*c1blink(t,1.7)},
    boss:{F:FB,jk:{c:'#20242c',s:'#14171c',d:'#0b0d10'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#6a1f28',hair:c1hair('#a9adb3','#72767e','grey'),bald:1,age:.95,lines:1,furrow:1,wide:1.08,mouth:'flat',
      dx:c2k(t,[[0,.2],[1.3,0],[3.7,0],[4.2,-.5]]),look:c2k(t,[[0,.04],[1.3,0],[3.7,0],[4.2,-.12]]),talk:c2talk(t,tC,1),nod:.7*c2bump(t,[1.95,3.15]),tilt:.022*Math.sin(t*7.3)*c2on(t,tC),open:.42*c1blink(t,.4)},
    helper:{F:FH,jk:{c:'#29324a',s:'#181e2b',d:'#0f131a'},shirt:'#d4e0ee',shirtS:'#8696ad',tie:null,hair:c1hair('#5a4030','#3a2a20','part'),mouth:'flat',browUp:1,age:.35,
      dx:c2k(t,[[0,-1.4],[1.25,-1.4],[1.6,-1.6],[2.3,-.5]]),look:c2k(t,[[0,-.3],[1.25,-.3],[2.3,-.12]]),talk:c2talk(t,tR,3),nod:.6*c2bump(t,[2.55,3.9]),tilt:.02*Math.sin(t*6.7+2)*c2on(t,tR),open:.46*c1blink(t,2.6)}};
  const seats=MT.seats.map(st=>{const e=v3(G0,D,st.s),p3=v3(e,N,-st.o),y=st.y+(st.w==='boss'?1.1*lean:0),p=cam.P(p3[0],y,p3[2]);
    const ty=(cam.P(e[0],TY,e[2])[1]-p[1])/p[3];return {...st,e,p3,p,y,ty,Q:{...P[st.w],ty}};}).sort((a,b)=>b.p[2]-a.p[2]);
  const draw=(p,fn,Q)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},Q);c.restore();};
  const body=s=>{c1chair(c,cam,s.p3[0],s.p3[2],'#14171c');draw(s.p,c2person,s.Q);};
  seats.forEach(s=>{body(s);const f=cam.P(s.p3[0],s.y-12,s.p3[2]),M=c.getTransform();C16['face_'+s.w]=[M.transformPoint(new DOMPoint(f[0],f[1])),26*s.p[3]*Math.hypot(M.a,M.b)];});
  // стол: тёмный орех, отражение окна у дальнего края
  const cn=(a,b)=>v3(v3(G0,D,a),N,b),top=pj(cam,[cn(-120,0),cn(300,0),cn(300,140),cn(-120,140)]);
  if(top){PP(c,top);c.fillStyle='#24180f';c.fill();
    c.save();PP(c,top);c.clip();c.globalCompositeOperation='screen';
      const fe=cam.P(...cn(80,0));c.fillStyle=LG(c,0,fe[1]-20,0,fe[1]+640,[[0,'rgba(215,228,240,.5)'],[.3,'rgba(170,190,210,.15)'],[1,'rgba(120,140,160,0)']]);c.fillRect(-W,-H,3*W,3*H);
      for(const s of [-60,30,120,210]){const a=pj(cam,[cn(s,0),cn(s+22,0),cn(s+70,140),cn(s+44,140)]);if(a){PP(c,a);c.fillStyle='rgba(230,240,250,.06)';c.fill();}}
      c.restore();
    const ed=pj(cam,[cn(-120,0),cn(300,0)]);if(ed){c.beginPath();c.moveTo(ed[0][0],ed[0][1]);c.lineTo(ed[1][0],ed[1][1]);c.strokeStyle='rgba(235,242,250,.55)';c.lineWidth=2.5;c.stroke();}}
  // листы: каждый толкает свой к тебе
  // «перед собой» — к тебе (люди смотрят в камеру): Fw — от человека к камере по столу, Rw — вправо на картинке
  const fw=s=>{const dx=E[0]-s.p3[0],dz=E[2]-s.p3[2],l=Math.hypot(dx,dz)||1;return [dx/l,0,dz/l];},rw=f=>[-f[2],0,f[0]];
  const sheets=seats.map(s=>{const i=['gar','boss','helper'].indexOf(s.w),t0=1.5+.35*i,ks=c1io(c1cl((t-t0)/2.4)),F=fw(s),R=rw(F),st=v3(v3(s.p3,F,30),R,s.w==='helper'?-6:5),en=[lp(-10,26,i/2),TY,lp(34,52,i/2)];
    const sp=[lp(st[0],en[0],ks),TY,lp(st[2],en[2],ks)],a=lp(Math.atan2(F[0],F[2])*-1+(i-1)*.12,(i-1)*.16,ks),hold=c1cl(1-(ks-.3)/.22);return {s,sp,a,hold,F,R};});
  sheets.forEach(o=>c1sheet(c,cam,o.sp[0],o.sp[2],TY-.2,21,29.7,o.a));
  // руки: от плеча; одна держит свой лист, пока не отпустит, другая лежит на столе
  // руки дальнего — под телом ближнего: после рук каждого ближние перерисовываются над столом
  const above=fn=>{c.save();c.beginPath();c.rect(-W,-H,3*W,3*H);if(top){c.moveTo(top[0][0],top[0][1]);for(let i=top.length-1;i>0;i--)c.lineTo(top[i][0],top[i][1]);c.closePath();}c.clip('evenodd');fn();c.restore();};
  seats.forEach((s,si)=>{const o=sheets.find(q=>q.s===s),p=s.p,Q=s.Q,cl={c:Q.jk.c,s:Q.jk.s,cuff:Q.shirt},SS={...S,s:p[3]};
    const A=[s.p3[0],s.y,s.p3[2]],F=o.F,R=o.R,rest=[v3(v3(s.p3,R,-10),F,26),v3(v3(s.p3,R,10),F,25)].map(q=>[q[0],TY-1.2,q[2]]),push=s.w==='helper'?-1:1;
    const gp=[o.sp[0]-F[0]*11,TY-1.2,o.sp[2]-F[2]*11],pr=rest[push<0?0:1],gw=[lp(pr[0],gp[0],o.hold),TY-1.2,lp(pr[2],gp[2],o.hold)];
    c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);
    for(const kk of [-1,1]){const w=kk===push?gw:rest[kk<0?0:1];r16arm(c,SS,Q.F,kk,r16jointsW(cam,A,p,kk,w,{ylim:TY-4}),cl,{curl:kk===push?.08:.25});}
    c.restore();
    if(si<seats.length-1)above(()=>seats.slice(si+1).forEach(body));});
  C16.meetFg&&C16.meetFg(c,t,cam);
  const op=c1out(c1cl((t-.9)/.6))*(1-c2k(t,[[1.52,0],[1.62,1],[1.7,1],[1.92,0]]));if(op<1)c3lids(c,op);};


/* ---------- переговорная: контровой свет из окна, лучи, пыль, блик, передний план в расфокусе ---------- */
C16.meetFg=(c,t,cam)=>{const e=c1out(c1cl((t-.9)/.6));if(e<=0)return;
  // холодная тень в комнате, окно горит: затемняем низ, свет сверху
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=LG(c,0,600,0,H,[[0,'rgba(255,255,255,1)'],[.45,'rgba(190,205,225,1)'],[1,'rgba(120,140,170,1)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  c3rays(c,t,{x:900,y:-300,ang:.38,spread:.5,n:8,xs:460,w0:110,w1:240,len:2700,col:'#eef6ff',a:.15*e,seed:7});
  c3dust(c,t,{n:120,a:.7*e,y0:160,h:1300,seed:12,s0:1.4,s1:3.4,col:'#f4f8ff'});
  c3flare(c,940+30*Math.sin(t*.6),260,1.1,'#dcecff',(.45+.2*Math.sin(t*2.1))*e);
  c3bokeh(c,t,{n:8,r0:36,r1:90,cols:['#ffffff','#d6e8ff'],a:.07*e,y0:60,h:760,seed:21});
  // передний план: стакан воды справа и край стопки бумаг слева — не в фокусе
  c3fg(c,g=>{c3glass(g,lp(1010,960,c1io(c1cl(t/4.8))),2140,1.55,'rgba(170,205,235,.35)');
    g.save();g.translate(lp(-60,-20,c1io(c1cl(t/4.8))),1990);g.rotate(-.18);g.fillStyle='rgba(10,12,16,.55)';g.fillRect(-60,-30,560,180);g.fillStyle='#eef0ec';for(let i=0;i<5;i++)g.fillRect(-80,-40-i*16,560,14);g.restore();},.9*e);};

/* =====================================================================
   КАБИНЕТ ШЕФА: ночь, темно; на столе светится план «Рая» (тот же, куда ныряет камера) — свет снизу на лицо;
   шеф двигает к тебе договор, на «последний кредит» поднимает руку
   ===================================================================== */
const BT={TY:-76,PL:{x0:-58,x1:58,z0:66,z1:138}};
function bossCam16(t){const k=c1io(c1cl((t-4.8)/2.6));return C3([lp(-5,2,k),-146+.4*Math.sin(t*.7),lp(-44,-26,k)],[lp(-2,1,k),-99,200],1760,0);}
let RAIPLAN=null;
function raiPlanTex(){if(RAIPLAN)return RAIPLAN;const R=raiBuild(),cv=mk(1600,1000),x=cv.getContext('2d');
  x.drawImage(R.cv,R.LC[0]-1000,R.LC[1]-540,2000,1250,0,0,1600,1000);
  // огни домов — как в пролёте
  x.globalCompositeOperation='lighter';const sx=1600/2000,sy=1000/1250;
  for(const p of R.plots){const X=(p.x-(R.LC[0]-1000))*sx,Y=(p.y-(R.LC[1]-540))*sy;if(X<-20||X>1620||Y<-20||Y>1020)continue;x.fillStyle=RG(x,X,Y,0,26,[[0,'rgba(255,200,120,.55)'],[1,'rgba(255,200,120,0)']]);x.fillRect(X-26,Y-26,52,52);}
  x.globalCompositeOperation='source-over';x.strokeStyle='rgba(255,214,150,.7)';x.lineWidth=6;x.strokeRect(10,10,1580,980);
  RAIPLAN=cv;return cv;}
function bossPlanPt(t){const cam=bossCam16(t),P=BT.PL,q=cam.P(-6,BT.TY-1.5,P.z0+16),u=c1cl((t-4.8)/3.8),M=c2M('boss',t,u).transformPoint(new DOMPoint(q[0],q[1]));return [M.x,M.y];}
C2A.boss=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},TY=BT.TY,cam=bossCam16(t);
  // тёмный кабинет: панели, окно с ночным городом позади
  c.fillStyle='#120c09';c.fillRect(-W,-H,3*W,3*H);
  const ZW=330,wq=pj(cam,[[-130,-290,ZW],[130,-290,ZW],[130,-96,ZW],[-130,-96,ZW]]),far=cam.P(0,-150,100000);
  for(let x=-330;x<330;x+=55){const q=pj(cam,[[x,-330,ZW+1],[x+55,-330,ZW+1],[x+55,0,ZW+1],[x,0,ZW+1]]);if(q){PP(c,q);c.fillStyle=(Math.round(x/55)%2)?'#1a120d':'#160f0b';c.fill();}}
  if(wq){c.save();PP(c,wq);c.clip();c.translate(far[0]-540,0);c1city(c,far[1]+60,false,11);c.fillStyle='rgba(6,8,16,.42)';c.fillRect(-W,-H,3*W,3*H);c.restore();
    PP(c,wq);c.strokeStyle='#0a0705';c.lineWidth=10;c.stroke();const m=pj(cam,[[0,-290,ZW],[0,-96,ZW]]);c.beginPath();c.moveTo(m[0][0],m[0][1]);c.lineTo(m[1][0],m[1][1]);c.lineWidth=7;c.stroke();}
  C16.bossBg&&C16.bossBg(c,t,cam,wq);
  // кожаное кресло
  {const q=pj(cam,[[-30,-168,196],[30,-168,196],[33,-84,196],[-33,-84,196]]);if(q){c.beginPath();c.moveTo(q[0][0],q[0][1]+46);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+46,q[0][1]);c.lineTo(q[1][0]-46,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+46);c.lineTo(q[2][0],q[2][1]);c.lineTo(q[3][0],q[3][1]);c.closePath();
    c.fillStyle='#1c120d';c.fill();c.strokeStyle='#0a0705';c.lineWidth=2.4;c.stroke();c.save();c.clip();c.fillStyle='rgba(255,190,120,.05)';c.fillRect(q[0][0],q[0][1],(q[1][0]-q[0][0])*.25,H);c.restore();}}
  // шеф
  const tB=[[5.05,5.95],[6.15,6.85],[7.0,7.2]],lean=c2k(t,[[5.0,0],[5.7,1],[7.2,1]]),ld=c2k(t,[[5.35,0],[5.6,1],[6.1,1],[6.35,0]]);
  const A=[0,-113+1.1*lean,176-6*lean],B=cam.P(...A),tyB=(cam.P(0,TY,150)[1]-B[1])/B[3];
  const FB={sk:'#d4a690',ss:'#865c54',sd:'#583b38',rim:'#ffd49a'};
  const dB=c2k(t,[[4.8,.2],[5.2,0],[6.6,0],[6.9,-.3],[7.2,-.1]]);
  const PB={F:FB,ty:tyB,jk:{c:'#1d2129',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#6a1a22',hair:c1hair('#c9c9cc','#8d8f95','grey'),bald:1,age:1,lines:1,furrow:1,wide:1.12,
    mouth:t>6.9?'smirk':'flat',open:.4*c1blink(t,1.1),dx:dB,look:dB*.25+.05*ld,talk:c2talk(t,tB,4),nod:Math.min(1,.55*c2bump(t,[5.5,6.32])+.55*ld),tilt:.018*Math.sin(t*6.4)*c2on(t,tB),browUp:t>6.6?-1:0};
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);c2person(c,{...S,s:B[3]},PB);c.restore();
  {const f=cam.P(A[0],A[1]-12,A[2]),M=c.getTransform();C16.face_boss2=[M.transformPoint(new DOMPoint(f[0],f[1])),26*B[3]*Math.hypot(M.a,M.b)];}
  // стол: тёмное дерево
  const D0=[-118,TY,46],D1=[118,TY,46],D2=[118,TY,152],D3=[-118,TY,152],top=pj(cam,[D3,D2,D1,D0]);
  if(top){PP(c,top);c.fillStyle='#22150d';c.fill();c.save();PP(c,top);c.clip();
    for(let i=0;i<14;i++){const z=50+i*7.5,q=pj(cam,[[-118,TY,z],[118,TY,z],[118,TY,z+3],[-118,TY,z+3]]);if(q){PP(c,q);c.fillStyle='rgba(0,0,0,.08)';c.fill();}}c.restore();
    const fr=pj(cam,[D0,D1,[118,TY+6,46],[-118,TY+6,46]]);if(fr){PP(c,fr);c.fillStyle='#160d08';c.fill();}
    const e=pj(cam,[D3,D2]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='rgba(255,200,140,.25)';c.lineWidth=2;c.stroke();}
  // план «Рая»: тёмный генплан под стеклом — светится, свет падает на шефа снизу
  const P=BT.PL,glow=.85+.15*Math.sin(t*2.2);
  {const sh=pj(cam,[[P.x0-2,TY-.4,P.z1+4],[P.x1+6,TY-.4,P.z1+4],[P.x1+6,TY-.4,P.z0-4],[P.x0-2,TY-.4,P.z0-4]]);if(sh){PP(c,sh);c.fillStyle='rgba(0,0,0,.6)';c.fill();}}
  texPlane(c,cam,raiPlanTex(),[P.x0,TY-1.5,P.z1],[P.x1-P.x0,0,0],[0,0,P.z0-P.z1],10,8);
  const pc=cam.P(0,TY-1.5,(P.z0+P.z1)/2),pq=pj(cam,[[P.x0,TY-1.5,P.z1],[P.x1,TY-1.5,P.z1],[P.x1,TY-1.5,P.z0],[P.x0,TY-1.5,P.z0]]);
  if(pq){c.save();PP(c,pq);c.clip();c.globalCompositeOperation='screen';c.fillStyle=RG(c,pc[0],pc[1],0,520,[[0,`rgba(255,200,120,${.18*glow})`],[1,'rgba(255,200,120,0)']]);c.fillRect(-W,-H,3*W,3*H);
    // блик стекла по плану
    const gx=lp(-200,1300,c1cl((t-4.8)/2.4));c.translate(gx,pc[1]);c.rotate(.6);c.fillStyle=LG(c,-90,0,90,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.16)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-90,-900,180,1800);c.restore();
    PP(c,pq);c.strokeStyle='rgba(255,214,150,.55)';c.lineWidth=2;c.stroke();}
  // свет от плана: тёплый снизу вверх — на руки, грудь и подбородок шефа
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,pc[0],pc[1]+40,0,900,[[0,`rgba(255,180,96,${.34*glow})`],[.45,`rgba(255,160,80,${.12*glow})`],[1,'rgba(255,150,70,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  // договор с ручкой: шеф двигает его к тебе
  const dk=c2k(t,[[5.45,0],[6.25,1]]),dx=lp(46,30,dk),dz=lp(128,74,dk),da=lp(.28,.05,dk);
  c1sheet(c,cam,dx,dz,TY-1.8,21,29.7,da,'#f1ede4');
  {const ca=Math.cos(da),sa=Math.sin(da),pt=(uu,vv,yy)=>cam.P(dx+uu*ca-vv*sa,TY-2-(yy||0),dz+uu*sa+vv*ca),a=pt(-2,-6,.6),b=pt(6,8,.9);
    c.lineCap='round';c.strokeStyle='#16181e';c.lineWidth=1.8*a[3];c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.strokeStyle='#c9b27a';c.lineWidth=1.9*a[3];c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(lp(a[0],b[0],.12),lp(a[1],b[1],.12));c.stroke();}
  // руки: правая (на картинке слева) говорит — поднимается на «последний кредит»; левая двигает договор
  {const p=B,SS={...S,s:p[3]},cl={c:PB.jk.c,s:PB.jk.s,cuff:PB.shirt},F={...FB,rim:'#ffcf8f'};
    const rest=[[-16,TY-1.2,132],[16,TY-1.2,130]],up=c2k(t,[[6.05,0],[6.3,1],[6.95,1],[7.2,.6]]),gest=[lp(-14,-12+1.6*Math.sin(t*9),up),lp(TY-1.2,TY-30+1.2*Math.sin(t*12),up),lp(130,138,up)];
    const ca=Math.cos(da),sa=Math.sin(da),hold=c1cl(1-(dk-.75)/.25)*c2k(t,[[5.2,0],[5.45,1]]),grip=[dx-9*sa,TY-2.2,dz+9*ca+6],wr=[lp(rest[1][0],grip[0],hold),TY-1.6,lp(rest[1][2],grip[2],hold)];
    c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);
    r16arm(c,SS,F,-1,r16jointsW(cam,A,p,-1,gest,{ylim:TY-4}),cl,{curl:.1,ang:up>.5?-1.75:undefined});
    r16arm(c,SS,F,1,r16jointsW(cam,A,p,1,wr,{ylim:TY-4}),cl,{curl:hold>.5?.06:.3});
    c.restore();}
  C16.bossFg&&C16.bossFg(c,t,cam,pc);};
C16.bossFg=(c,t,cam,pc)=>{c.save();c.globalCompositeOperation='screen';c3dust(c,t,{x0:pc[0]-440,w:880,y0:pc[1]-820,h:860,n:34,col:'#ffce96',a:.5,seed:23});c.restore();};

/* ---------- монтаж v15 поверх ch15: время кадра для расчётов, нырок в план «Рая» — в его центр ---------- */
{const D0=CLIP.draw;CLIP.draw=(c,t)=>{C16.T=t;D0(c,t);};}
T15[10]=['dive',{get 0(){return bossPlanPt(4.8+(C16.T-18.98))[0];},get 1(){return bossPlanPt(4.8+(C16.T-18.98))[1];}}];
SUBY15.boss=330;

/* =====================================================================
   VIP: стена-капсула уходит в размытие и темнее (до неё полтора метра), стол — тёмный лак овалом:
   закрывает обоих ниже груди (Вадим больше не «висит»), спереди — размытые бутылка и бокал
   ===================================================================== */
let BL16=null;
function blur16(c,draw,f){const cv=c.canvas;if(!BL16||BL16.width!==cv.width||BL16.height!==cv.height)BL16=mk(cv.width,cv.height);
  const g=BL16.getContext('2d');reset(g);g.clearRect(0,0,cv.width,cv.height);g.setTransform(c.getTransform());draw(g);
  c.save();c.setTransform(1,0,0,1,0,0);c.filter=f;c.drawImage(BL16,0,0);c.filter='none';c.restore();}
// capsuleN из gv11, разрезанная на стену со светильником и спинку дивана — у них разная резкость
function capsule16(c,cam,LP,part){
  if(part==='wall'){c.fillStyle='#232c38';c.fillRect(-60,-60,WW+120,HH+120);
    const dw=132,dh=150;
    for(let j=-1;j<HH/(dh/2)+1;j++)for(let i=-1;i<WW/dw+1;i++){const cx=i*dw+(j%2?dw/2:0),cy=j*dh/2,L=cx-dw/2,R=cx+dw/2,T=cy-dh/2,B=cy+dh/2;
      const cu=['M',cx,T,'C',cx+dw*.18,T+dh*.2,R-dw*.08,cy-dh*.06,R,cy,'C',R-dw*.08,cy+dh*.06,cx+dw*.18,B-dh*.2,cx,B,'C',cx-dw*.18,B-dh*.2,L+dw*.08,cy+dh*.06,L,cy,'C',L+dw*.08,cy-dh*.06,cx-dw*.18,T+dh*.2,cx,T,'Z'];
      gP(c,cu);c.fillStyle='#35424f';c.fill();
      gIn(c,cu,()=>{c.fillStyle='#46566a';c.beginPath();c.ellipse(cx-dw*.1,cy-dh*.1,dw*.34,dh*.3,0,0,TAU);c.fill();
        c.fillStyle='#222b36';gP(c,['M',R,cy,'C',R-dw*.2,cy+dh*.26,cx+dw*.16,B-dh*.06,cx,B,'L',R,B,'Z']);c.fill();});
      gP(c,cu);c.strokeStyle='#10161e';c.lineWidth=2.6;c.stroke();}
    c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,LP[0],LP[1],0,560,[[0,'rgba(170,205,255,.5)'],[.5,'rgba(110,150,210,.16)'],[1,'rgba(110,150,210,0)']]);c.fillRect(-60,-60,WW+120,HH+120);c.restore();
    c.fillStyle=LG(c,0,0,0,HH*.55,[[0,'rgba(6,8,14,.55)'],[1,'rgba(6,8,14,0)']]);c.fillRect(-60,-60,WW+120,HH+120);
    const R=92;for(let i=0;i<14;i++){const a0=i/14*TAU,a1=(i+1)/14*TAU,seg=()=>{c.beginPath();c.arc(LP[0],LP[1],R*1.62,a0+.02,a1-.02);c.arc(LP[0],LP[1],R*1.08,a1-.02,a0+.02,true);c.closePath();};
      seg();c.fillStyle='#5a6d82';c.fill();seg();c.strokeStyle='#141a22';c.lineWidth=2.5;c.stroke();}
    c.fillStyle=RG(c,LP[0],LP[1],0,R,[[0,'#ffffff'],[.8,'#f2f8ff'],[1,'#cfe3ff']]);c.beginPath();c.arc(LP[0],LP[1],R,0,TAU);c.fill();
    glowDot(c,LP[0],LP[1],R*4,'#cfe4ff',.55);return;}
  const y0=cam.P(0,-106,214)[1],y1=cam.P(0,-62,200)[1],bw=170;
  for(let i=-1;i<WW/bw+1;i++){const x=i*bw-30,cu=['M',x+8,y0+10,'C',x+bw*.5,y0-6,x+bw*.5,y0-6,x+bw-8,y0+10,'L',x+bw-6,y1+40,'L',x+6,y1+40,'Z'];
    gP(c,cu);c.fillStyle='#3e4b5b';c.fill();gIn(c,cu,()=>{c.fillStyle='#5d7084';gP(c,['M',x,y0,'L',x+bw,y0,'L',x+bw,y0+18,'C',x+bw*.6,y0+28,x+bw*.3,y0+40,x,y0+60,'Z']);c.fill();c.fillStyle='#28323e';c.fillRect(x+bw*.78,y0,bw*.3,y1-y0+60);});
    gP(c,cu);c.strokeStyle='#121820';c.lineWidth=3;c.stroke();}}
c2night=function(c,t,o){const S={ol:'#0c0f17',lw:2.3,flat:true},TY=-66;
  const cam=C3(o.E,o.T,1520,o.roll||0);
  if(!C2CAM0)C2CAM0=C3([0,-122,0],[0,-95,200],1520,0);
  const ml=o.mi.lean||0,vl=o.va.lean||0;
  const MI=cam.P(-24.5,-101+1.2*ml,124-7*ml),VA=cam.P(26.5,-103+vl,136-6*vl),LPp=cam.P(2,-130,252),L0p=C2CAM0.P(2,-130,252),L0=[L0p[0],L0p[1]],sc=LPp[3]/L0p[3];
  const tyOf=p=>{const f=cam.P(0,TY,116);return(f[1]-p[1])/p[3];};
  c.fillStyle='#0b0f15';c.fillRect(-W,-H,3*W,3*H);
  c.save();c.translate(LPp[0],LPp[1]);c.scale(sc,sc);c.translate(-L0[0],-L0[1]);
  blur16(c,g=>capsule16(g,C2CAM0,L0,'wall'),'blur(10px) brightness(.52) saturate(.8)');
  blur16(c,g=>capsule16(g,C2CAM0,L0,'booth'),'blur(2.6px) brightness(.6)');
  c.restore();
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0;
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,-120,1050,0,980,[[0,`rgba(255,60,170,${.12+.14*bp})`],[.6,`rgba(255,60,170,${.04+.05*bp})`],[1,'rgba(255,60,170,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  C2H.vipBg&&C2H.vipBg(c,t,cam,LPp);
  [MI,VA].forEach(p=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,p[0],p[1]+26*p[3],0,38*p[3],[[0,'rgba(10,14,24,.75)'],[1,'rgba(10,14,24,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();});
  const draw=(p,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},P);c.restore();};
  const PV={F:C2FV,ty:tyOf(VA),dx:-1.4,tilt:-.07,below:46,...o.va},PM={F:C2FM,ty:tyOf(MI),dx:1.1,tilt:.05,below:46,...o.mi};
  draw(VA,c2vadim,PV);draw(MI,c2misha,PM);
  {const M=c.getTransform(),sk=Math.hypot(M.a,M.b);C16.face_misha=[M.transformPoint(new DOMPoint(MI[0]+(PM.dx||0)*MI[3],MI[1]-13*MI[3])),25*MI[3]*sk];C16.face_vadim=[M.transformPoint(new DOMPoint(VA[0]+(PV.dx||0)*VA[3],VA[1]-13*VA[3])),25*VA[3]*sk];}
  // стол: тёмный лак, овал — шире обоих
  const TC=[0,TY,70],RX=76,RZ=46,rim=[];for(let i=0;i<=120;i++){const a=i/120*TAU;rim.push(cam.P(TC[0]+Math.cos(a)*RX,TY,TC[2]+Math.sin(a)*RZ));}
  const fz=cam.P(0,TY,TC[2]+RZ),nz=cam.P(0,TY,TC[2]-RZ);
  // толщина столешницы — тёмная кромка снизу
  {const ed=[];for(let i=0;i<=60;i++){const a=Math.PI+i/60*Math.PI;ed.push(cam.P(TC[0]+Math.cos(a)*RX,TY+5,TC[2]+Math.sin(a)*RZ));}
    const top=[];for(let i=60;i>=0;i--){const a=Math.PI+i/60*Math.PI;top.push(cam.P(TC[0]+Math.cos(a)*RX,TY,TC[2]+Math.sin(a)*RZ));}PP(c,[...ed,...top]);c.fillStyle='#07090c';c.fill();}
  PP(c,rim);c.fillStyle=LG(c,0,fz[1],0,nz[1],[[0,'#1d2630'],[.35,'#131a22'],[1,'#080b10']]);c.fill();
  c.save();PP(c,rim);c.clip();
  {const rl=cam.P(2,TY,104);c.save();c.globalCompositeOperation='screen';c.translate(rl[0],rl[1]);c.scale(1.9*sc,.32*sc);c.fillStyle=RG(c,0,0,0,150,[[0,'rgba(220,238,255,.55)'],[.3,'rgba(200,225,255,.16)'],[1,'rgba(200,225,255,0)']]);c.fillRect(-160,-160,320,320);c.restore();}
  // в лаке отражаются огни клуба
  {const r=rng(77);c.save();c.globalCompositeOperation='screen';for(let i=0;i<9;i++){const q=cam.P(-60+r()*120,TY,40+r()*70),col=['255,70,170','110,150,255','255,255,255'][i%3],rr2=(10+r()*16)*q[3]/sc*sc;
      c.fillStyle=RG(c,q[0],q[1],0,rr2,[[0,`rgba(${col},${.22+.12*bp})`],[1,`rgba(${col},0)`]]);c.fillRect(q[0]-rr2,q[1]-rr2,2*rr2,2*rr2);}c.restore();}
  c.restore();
  c.strokeStyle='#5f7182';c.lineWidth=3.5;PP(c,rim);c.stroke();c.strokeStyle='rgba(226,238,248,.7)';c.lineWidth=1.6;c.beginPath();rim.slice(66,100).forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();
  // телефон под рукой Миши; экран вспыхивает уведомлением
  {const P0=[-9,TY-.4,96],a=.35,ca=Math.cos(a),sa=Math.sin(a),pt=(uu,vv)=>cam.P(P0[0]+uu*ca-vv*sa,P0[1],P0[2]+uu*sa+vv*ca),q=[pt(-3.1,-5.9),pt(3.1,-5.9),pt(3.1,5.9),pt(-3.1,5.9)];
    c.save();c.shadowColor='rgba(4,10,18,.6)';c.shadowBlur=14;c.shadowOffsetY=8;PP(c,q);c.fillStyle='#0b0d12';c.fill();c.restore();
    PP(c,q);c.strokeStyle='#9aa0a8';c.lineWidth=2;c.stroke();c.save();PP(c,q);c.clip();c.fillStyle=LG(c,q[0][0],q[0][1],q[2][0],q[2][1],[[0,'rgba(140,170,210,.22)'],[.5,'rgba(140,170,210,0)']]);c.fillRect(-W,-H,3*W,3*H);
    const nt=o.ping?c1cl(1-(t-o.ping)/1.2):0;if(nt>0){c.fillStyle=`rgba(190,220,255,${.55*nt})`;c.fillRect(-W,-H,3*W,3*H);}c.restore();}
  c2vadimGlass(c,S,PV,VA);
  {const p=MI,ty=PM.ty,R0={ex:21.8,w:[-8.2,ty+10.9],ang:.12,L:15.4,Wd:7.8,curl:.2,ws:[10.4,9,7.4],ty},R1={ex:21.8,w:[7.8,ty+9.4],ang:Math.PI-.16,L:15,Wd:7.6,curl:.35,ws:[10.4,9,7.4],ty},cl={c:'#aab4c3',s:'#5d687e'};
    c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);const SS={...S,s:p[3]};
    c2arm(c,SS,C2FM,ty,-1,o.mi.hl?o.mi.hl(R0):null,cl,R0);c2arm(c,SS,C2FM,ty,1,o.mi.hr?o.mi.hr(R1):null,cl,R1);c.restore();}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,LPp[0],LPp[1],0,900*sc,[[0,'rgba(120,160,220,.12)'],[1,'rgba(120,160,220,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  C2H.vipFg&&C2H.vipFg(c,t,cam,LPp,MI,VA);
  // второй предмет переднего плана — бокал с другой стороны от бутылки
  c3fg(c,g=>c3glass(g,t<15?930:150,2120,1.55,'rgba(176,122,52,.55)'),.85);};


// iPhone 4S — копия phone4s из duh10 (там всё внутри замыкания): стальная рамка, стекло, кнопка «домой», динамик
function phone4s16(c,cx,cy,w,ang,screen){const h=w*1.9;c.save();c.translate(cx,cy);c.rotate(ang);
  c.fillStyle=LG(c,-w/2,0,w/2,0,[[0,'#7d838b'],[.5,'#b9bfc6'],[1,'#80868e']]);rr(c,-w/2-6,-h/2-6,w+12,h+12,w*.16);c.fill();c.fillStyle='#0a0b0d';rr(c,-w/2,-h/2,w,h,w*.14);c.fill();
  const sw=w*.86,sh=w*1.3,sx=-sw/2,sy=-sh/2-w*.02;c.fillStyle='#000';c.fillRect(sx,sy,sw,sh);c.save();c.beginPath();c.rect(sx,sy,sw,sh);c.clip();c.translate(sx,sy);screen&&screen(c,sw,sh);c.restore();
  c.strokeStyle='#2a2c31';c.lineWidth=w*.012;c.beginPath();c.arc(0,h/2-w*.17,w*.075,0,TAU);c.stroke();c.strokeStyle='rgba(120,124,132,.5)';c.lineWidth=w*.006;rr(c,-w*.028,h/2-w*.198,w*.056,w*.056,w*.012);c.stroke();
  c.fillStyle='#1c1e22';rr(c,-w*.09,-h/2+w*.13,w*.18,w*.025,4);c.fill();c.fillStyle='#101114';c.beginPath();c.arc(-w*.17,-h/2+w*.142,w*.018,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.05)';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w*.2,-h/2);c.lineTo(-w/2,h*.15);c.closePath();c.fill();c.restore();}
/* ---------- столешница випа сверху: чёрный лак, отражения огней ---------- */
function vipTop16(c,t){c.fillStyle=LG(c,0,0,W,H,[[0,'#161d26'],[.5,'#0e131a'],[1,'#07090d']]);c.fillRect(-W,-H,3*W,3*H);
  c.save();c.globalCompositeOperation='screen';c.translate(760,560);c.scale(1,.62);c.fillStyle=RG(c,0,0,0,520,[[0,'rgba(210,230,255,.26)'],[.35,'rgba(180,210,255,.08)'],[1,'rgba(180,210,255,0)']]);c.fillRect(-560,-560,1120,1120);c.restore();
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0;c3bokeh(c,t,{n:12,r0:30,r1:110,cols:['#ff4fb0','#5f8fff','#ffffff'],a:.08+.05*bp,seed:91,dx:40,dy:30});
  c.fillStyle='rgba(255,255,255,.035)';c.beginPath();c.moveTo(-100,1500);c.lineTo(1180,700);c.lineTo(1180,820);c.lineTo(-100,1620);c.fill();}
// экран банка — как в 2012: строка состояния, синяя «глянцевая» шапка, серый фон в полоску, ячейки
const bank4s=(k1,k2)=>(x,w,h)=>{const sb=h*.042,nh=h*.085;x.fillStyle='#c4cbd3';x.fillRect(0,0,w,h);x.fillStyle='#cdd4dc';for(let xx=0;xx<w;xx+=7)x.fillRect(xx,0,3.5,h);
  x.fillStyle='#000';x.fillRect(0,0,w,sb);for(let i=0;i<5;i++){x.fillStyle='#fff';x.fillRect(w*.04+i*w*.018,sb*(.75-.1*i),w*.011,sb*(.15+.1*i));}
  txt(x,'3G',w*.16,sb*.55,{font:`700 ${w*.034|0}px Man`,fill:'#fff'});txt(x,'01:12',w/2,sb*.55,{font:`700 ${w*.038|0}px Man`,fill:'#fff'});
  x.strokeStyle='#fff';x.lineWidth=1.4;x.strokeRect(w*.85,sb*.3,w*.085,sb*.42);x.fillStyle='#fff';x.fillRect(w*.855,sb*.36,w*.04,sb*.3);x.fillRect(w*.936,sb*.42,w*.008,sb*.18);
  x.fillStyle=LG(x,0,sb,0,sb+nh,[[0,'#8a9bbc'],[.49,'#647aa0'],[.5,'#556b93'],[1,'#3f5480']]);x.fillRect(0,sb,w,nh);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(0,sb,w,1.5);x.fillStyle='#2b3a5c';x.fillRect(0,sb+nh-1.5,w,1.5);
  txt(x,'Мегаполис',w/2,sb+nh*.52,{font:`800 ${w*.058|0}px Man`,fill:'#fff'});
  txt(x,'ПЕРЕВОДЫ · КЛУБ МИШИ',w*.07,sb+nh+h*.045,{font:`800 ${w*.036|0}px Man`,fill:'#4c566a',align:'left',ls:1});
  [['Ты',k1],['Вадим',k2]].forEach(([who,k],i)=>{if(k<=0)return;const y=sb+nh+h*.085+i*h*.25;x.save();x.globalAlpha=k;x.translate((1-k)*40,0);
    x.fillStyle='#fff';rr(x,w*.05,y,w*.9,h*.22,w*.035);x.fill();x.strokeStyle='#a2abb7';x.lineWidth=1.4;x.stroke();
    txt(x,who+' → Клуб Миши',w*.1,y+h*.06,{font:`600 ${w*.058|0}px Man`,fill:'#4a5262',align:'left'});
    txt(x,'−300 000 $',w*.1,y+h*.15,{font:`800 ${w*.11|0}px Man`,fill:'#c62828',align:'left'});
    x.fillStyle='#2e9d58';x.beginPath();x.arc(w*.85,y+h*.11,w*.055,0,TAU);x.fill();x.strokeStyle='#fff';x.lineWidth=w*.013;x.lineCap='round';x.beginPath();x.moveTo(w*.826,y+h*.11);x.lineTo(w*.845,y+h*.122);x.lineTo(w*.877,y+h*.096);x.stroke();x.restore();});};
C2A.transfer=(c,t,u)=>{vipTop16(c,t);c1tumbler(c,230,430,118);
  const k1=c1out(c1cl((t-19.6)/.5)),k2=c1out(c1cl((t-20.5)/.5)),bz=c2buzz(t,[19.6,20.5],9);
  c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=40;c.shadowOffsetX=16;c.shadowOffsetY=22;c.fillStyle='rgba(0,0,0,.5)';c.save();c.translate(600+bz,920);c.rotate(-.06);rr(c,-286,-538,572,1076,90);c.fill();c.restore();c.restore();
  phone4s16(c,600+bz,920,560,-.06+bz*.0015,bank4s(k1,k2));
  [19.6,20.5].forEach(x=>{const d=t-x;if(d<0||d>.6)return;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,600,920,0,620,[[0,`rgba(160,220,255,${.18*(1-d/.6)})`],[1,'rgba(160,220,255,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();});};

/* ---------- Тверская, 03:47: ночная улица в размытии, на экране — экран блокировки 2012 года, списания одно за другим ---------- */
function night16(c,t){c.fillStyle=LG(c,0,0,0,H,[[0,'#05070d'],[.55,'#0a0d16'],[1,'#05060a']]);c.fillRect(-W,-H,3*W,3*H);
  const r=rng(303);c.save();c.globalCompositeOperation='screen';
  for(let i=0;i<46;i++){const kind=r(),x=-80+r()*1240+Math.sin(t*.4+i)*6,y=kind<.5?120+r()*640:780+r()*520,R=30+r()*90,col=kind<.45?'255,184,92':kind<.7?'255,64,58':kind<.85?'240,246,255':'90,220,150';
    const a=(.10+r()*.14)*(.75+.25*Math.sin(t*1.6+i*2.1));c.fillStyle=RG(c,x,y,0,R,[[0,`rgba(${col},${a})`],[.72,`rgba(${col},${a*.75})`],[1,`rgba(${col},0)`]]);c.fillRect(x-R,y-R,2*R,2*R);}
  // мокрый асфальт: огни тянутся вниз полосами
  for(let i=0;i<16;i++){const x=r()*1080,col=r()<.6?'255,184,92':'255,64,58',a=.05+r()*.06;c.fillStyle=LG(c,0,1300,0,1920,[[0,`rgba(${col},${a})`],[1,`rgba(${col},0)`]]);c.fillRect(x-18,1300,36,620);}
  c.restore();}
const lock4s=t=>(x,w,h)=>{x.fillStyle=LG(x,0,0,0,h,[[0,'#13203a'],[.6,'#0a1222'],[1,'#04060c']]);x.fillRect(0,0,w,h);
  const sb=h*.04;x.fillStyle='rgba(0,0,0,.85)';x.fillRect(0,0,w,sb);for(let i=0;i<5;i++){x.fillStyle='#fff';x.fillRect(w*.04+i*w*.018,sb*(.75-.1*i),w*.011,sb*(.15+.1*i));}
  x.strokeStyle='#fff';x.lineWidth=1.4;x.strokeRect(w*.85,sb*.3,w*.085,sb*.42);x.fillStyle='#e53935';x.fillRect(w*.855,sb*.36,w*.014,sb*.3);
  x.fillStyle='rgba(0,0,0,.5)';x.fillRect(0,sb,w,h*.19);x.fillStyle='rgba(255,255,255,.14)';x.fillRect(0,sb+h*.19-1.5,w,1.5);
  txt(x,'03:47',w/2,sb+h*.085,{font:`300 ${w*.21|0}px Man`,fill:'#fff'});txt(x,'суббота, 14 апреля',w/2,sb+h*.16,{font:`600 ${w*.046|0}px Man`,fill:'rgba(255,255,255,.85)'});
  const n=c1cl((t-24.05)/1.4)*C1PAY.length,top=Math.ceil(n);
  for(let i=0;i<top;i++){const k=c1out(c1cl(n-i)),row=top-1-i;if(row>4)continue;const y=sb+h*.215+row*h*.112-h*.03*(1-k);
    x.save();x.globalAlpha=k*(1-row*.1);x.fillStyle='rgba(0,0,0,.6)';x.fillRect(0,y,w,h*.105);x.fillStyle='rgba(255,255,255,.1)';x.fillRect(0,y,w,1);
    x.fillStyle='#c62828';rr(x,w*.04,y+h*.018,w*.12,w*.12,w*.026);x.fill();txt(x,'М',w*.1,y+h*.018+w*.06,{font:`900 ${w*.064|0}px Mont`,fill:'#fff'});
    txt(x,'Мегаполис',w*.21,y+h*.035,{font:`700 ${w*.046|0}px Man`,fill:'#fff',align:'left'});
    txt(x,C1PAY[i][0]+' · '+C1PAY[i][1],w*.21,y+h*.072,{font:`600 ${w*.042|0}px Man`,fill:'rgba(255,255,255,.82)',align:'left'});x.restore();}
  x.fillStyle='rgba(0,0,0,.65)';x.fillRect(0,h*.86,w,h*.14);x.fillStyle='rgba(255,255,255,.08)';rr(x,w*.06,h*.885,w*.88,h*.085,h*.02);x.fill();
  x.fillStyle=LG(x,0,h*.893,0,h*.962,[[0,'#f4f6f8'],[1,'#b9c0c8']]);rr(x,w*.075,h*.893,w*.17,h*.069,h*.014);x.fill();
  x.fillStyle='#7d8590';x.beginPath();x.moveTo(w*.13,h*.912);x.lineTo(w*.19,h*.9275);x.lineTo(w*.13,h*.943);x.closePath();x.fill();x.fillRect(w*.105,h*.922,w*.03,h*.011);
  const sh=(t*1.4)%2;txt(x,'разблокируйте',w*.6,h*.928,{font:`600 ${w*.048|0}px Man`,fill:`rgba(255,255,255,${.45+.25*Math.max(0,1-Math.abs(sh-1)*2)})`});};
C2A.pay=(c,t,u)=>{const ts=[];for(let i=0;i<8;i++)ts.push(24.05+i*1.4/8);const bz=c2buzz(t,ts,5);night16(c,t);
  c.save();c.translate(540+bz,930);c.rotate(.04);c.fillStyle='rgba(0,0,0,.55)';c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=50;c.shadowOffsetY=24;rr(c,-286,-538,572,1076,90);c.fill();c.restore();
  phone4s16(c,540+bz,930,560,.04+bz*.0015,lock4s(t));
  ts.forEach(x=>{const d=t-x;if(d<0||d>.4)return;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,930,0,560,[[0,`rgba(255,80,80,${.12*(1-d/.4)})`],[1,'rgba(255,80,80,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();});};
SUBY15.transfer=1660;SUBY15.pay=1660;

/* =====================================================================
   КЛУБ MISHA · СТРОЙКА — глубокий бетонный зал: два ряда колонн уходят в дымку, один луч сверху;
   в луче — недостроенная стойка и касса; «а в кассе дыра» — ящик выезжает пустой; потом наезд в ящик и «−600 000 $»
   ===================================================================== */
const h2r16=h=>{const n=parseInt(h.slice(1),16);return [n>>16,n>>8&255,n&255];};
const fog16=(h,d,L=2600,fc=[30,36,48])=>{const k=1-Math.exp(-d/L),a=h2r16(h);return `rgb(${a.map((v,i)=>Math.round(v+(fc[i]-v)*k)).join(',')})`;};
function box16(c,cam,a,b,col,o={}){const [x0,y0,z0]=a,[x1,y1,z1]=b,E=cam.o,d=cam.P((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)[2],L=o.L||2600;
  const F=[];if(E.y<y0)F.push([[x0,y0,z1],[x1,y0,z1],[x1,y0,z0],[x0,y0,z0],o.t||col,.0]);
  if(E.x>x1)F.push([[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0],o.s||col,.34]);
  if(E.x<x0)F.push([[x0,y0,z1],[x0,y0,z0],[x0,y1,z0],[x0,y1,z1],o.s||col,.34]);
  if(E.z<z0)F.push([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],o.f||col,.12]);
  for(const f of F){const q=pj(cam,f.slice(0,4));if(!q)continue;PP(c,q);c.fillStyle=fog16(f[4],d,L);c.fill();if(f[5]){c.fillStyle=`rgba(0,0,0,${f[5]})`;c.fill();}
    if(o.ol){c.strokeStyle=`rgba(8,10,14,${o.ol})`;c.lineWidth=1.4;c.stroke();}}
  return d;}
const HL16={L:[0,-540,900],R:150};
function hallCam16(t){const u=t-28.26,a=c1io(c1cl(u/.5)),k=c1io(c1cl((u-.42)/.34)),d=c1cl((t-29.6)/1.5);
  const E=[lp(-40,-18,k),lp(-166,-192,k)+1.2*Math.sin(t*1.3)*(1-k),lp(lp(140,250,a),640,k)+26*d],T=[lp(0,0,k),lp(-124,-152,k),lp(1700,910,k)];
  return C3(E,T,lp(1150,1380,k)+40*d,.006*Math.sin(t*.8)*(1-k));}
function hall16(c,t,cam,o={}){const L=HL16.L,drw=o.drawer??0,bp=.5+.5*Math.sin(t*2.3);
  c.fillStyle='#10141b';c.fillRect(-W,-H,3*W,3*H);
  // задняя стена, неон MISHA не горит
  {const q=pj(cam,[[-640,-560,3300],[640,-560,3300],[640,0,3300],[-640,0,3300]]);if(q){PP(c,q);c.fillStyle=fog16('#2a2f38',3300);c.fill();}
    const m=cam.P(0,-330,3290);c.save();c.translate(m[0],m[1]);c.scale(m[3],m[3]);font(c,{f:'T',w:900,s:150});c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';
    const fl=o.neon||0;c.lineWidth=12;c.strokeStyle=`rgba(${110+140*fl},${40+30*fl},${80+80*fl},${.55+.45*fl})`;if(fl>0){c.shadowColor='#ff3caa';c.shadowBlur=60*fl;}c.strokeText('MISHA',0,0);c.restore();}
  // боковые стены и потолок с рёбрами
  for(const s of [-1,1]){const q=pj(cam,[[s*640,-560,-400],[s*640,-560,3300],[s*640,0,3300],[s*640,0,-400]]);if(q){PP(c,q);c.fillStyle=LG(c,q[0][0],0,q[1][0],0,[[0,'#22272f'],[1,fog16('#22272f',3000)]]);c.fill();}}
  {const q=pj(cam,[[-640,-560,-400],[640,-560,-400],[640,-560,3300],[-640,-560,3300]]);if(q){PP(c,q);c.fillStyle='#12151a';c.fill();}
    for(let z=0;z<3300;z+=300){const r=pj(cam,[[-640,-560,z],[640,-560,z],[640,-520,z],[-640,-520,z]]);if(r){PP(c,r);c.fillStyle=fog16('#1b1f26',cam.P(0,-540,z)[2]);c.fill();}}}
  // пол
  {const q=pj(cam,[[-640,0,-400],[640,0,-400],[640,0,3300],[-640,0,3300]]);if(q){const n=cam.P(0,0,200),f=cam.P(0,0,3300);PP(c,q);c.fillStyle=LG(c,0,f[1],0,n[1],[[0,fog16('#23272e',3300)],[1,'#191c21']]);c.fill();}
    // плиты пола
    c.strokeStyle='rgba(0,0,0,.18)';c.lineWidth=1.2;for(let z=0;z<3300;z+=150){const r=pj(cam,[[-640,0,z],[640,0,z]]);if(r){c.beginPath();c.moveTo(r[0][0],r[0][1]);c.lineTo(r[1][0],r[1][1]);c.stroke();}}}
  // плёнка между дальними колоннами
  for(const [x,z] of [[-340,2100],[340,1650]]){const q=pj(cam,[[x,-520,z],[x,-520,z+450],[x,-30,z+450],[x,-30,z]]);if(q){c.save();PP(c,q);c.fillStyle='rgba(170,190,215,.07)';c.fill();c.strokeStyle='rgba(200,215,235,.12)';c.lineWidth=1;
    for(let i=1;i<6;i++){const a=cam.P(x,-520,z+i*75),b=cam.P(x,-30,z+i*75+Math.sin(t*1.4+i)*8);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2+6*Math.sin(t+i),(a[1]+b[1])/2,b[0],b[1]);c.stroke();}c.restore();}}
  // колонны: дальние → луч → ближние
  const cols=[];for(let z=300;z<=3000;z+=450)for(const x of [-340,340])cols.push([x,z]);cols.sort((a,b)=>b[1]-a[1]);
  const colD=p=>box16(c,cam,[p[0]-32,-560,p[1]-32],[p[0]+32,0,p[1]+32],'#41464f',{s:'#353a42',f:'#454a53',ol:.35});
  cols.filter(p=>p[1]>L[2]).forEach(colD);
  // луч сверху: конус света, пятно на полу, пыль
  {const top=cam.P(L[0],L[1],L[2]),fl=[];for(let i=0;i<=48;i++){const a=i/48*TAU;fl.push(cam.P(L[0]+Math.cos(a)*HL16.R,0,L[2]+Math.sin(a)*HL16.R));}
    const xs=fl.map(p=>p[0]),l=Math.min(...xs),r=Math.max(...xs),fy=fl.reduce((s,p)=>s+p[1],0)/fl.length,fa=Math.min(1,Math.max(.1,520/(r-l)));
    c.save();c.globalCompositeOperation='screen';c.globalAlpha=fa;
    c.beginPath();c.moveTo(top[0]-10*top[3],top[1]);c.lineTo(top[0]+10*top[3],top[1]);c.lineTo(r,fy);c.lineTo(l,fy);c.closePath();
    c.fillStyle=LG(c,0,top[1],0,fy,[[0,`rgba(255,226,170,${.42+.06*bp})`],[.6,'rgba(255,214,150,.16)'],[1,'rgba(255,214,150,.08)']]);c.fill();
    PP(c,fl);c.fillStyle=RG(c,(l+r)/2,fy,0,(r-l)*.7,[[0,'rgba(255,224,170,.55)'],[.6,'rgba(255,214,150,.18)'],[1,'rgba(255,214,150,0)']]);c.fill();
    c.fillStyle=RG(c,(l+r)/2,fy-(fy-top[1])*.3,0,(r-l)*2.6,[[0,'rgba(255,200,140,.2)'],[.5,'rgba(255,190,130,.07)'],[1,'rgba(255,200,140,0)']]);c.fillRect(-W,-H,3*W,3*H);
    glowDot(c,top[0],top[1],60*top[3]+20,'#ffe2b0',.9);c.globalAlpha=1;
    {const tp=cam.P(0,-108,910);c.fillStyle=RG(c,tp[0],tp[1],0,95*tp[3],[[0,'rgba(255,222,165,.34)'],[.55,'rgba(255,214,150,.1)'],[1,'rgba(255,214,150,0)']]);c.fillRect(tp[0]-95*tp[3],tp[1]-95*tp[3],190*tp[3],190*tp[3]);}
    const rd=rng(41);for(let i=0;i<70;i++){const h=rd(),a=rd()*TAU,rr2=Math.sqrt(rd())*HL16.R*(1-h)*.95,y=L[1]*(1-h)+Math.sin(t*.7+i)*6,x=L[0]+Math.cos(a+t*.05)*rr2,z=L[2]+Math.sin(a+t*.05)*rr2;
      const p=cam.P(x,y,z),al=(.25+.5*rd())*(.5+.5*Math.sin(t*2+i));c.fillStyle=`rgba(255,236,200,${al})`;c.beginPath();c.arc(p[0],p[1],Math.max(.8,1.6*p[3]),0,TAU);c.fill();}
    c.restore();}
  // недостроенная стойка и касса в луче
  box16(c,cam,[-130,-104,880],[130,0,960],'#6b5640',{t:'#8a7354',s:'#5a4835',f:'#735d45',ol:.5});
  {const q=pj(cam,[[-136,-108,872],[136,-108,872],[136,-108,968],[-136,-108,968]]);if(q){PP(c,q);c.fillStyle='#9a8262';c.fill();c.strokeStyle='rgba(20,14,8,.6)';c.lineWidth=1.5;c.stroke();}}
  till16(c,cam,t,drw);
  cols.filter(p=>p[1]<=L[2]).forEach(colD);
  // табличка «до открытия 30 дней» на ближней правой колонне
  {const p=cam.P(304,-150,750);if(p[2]>20){c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);c.rotate(.05);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(-40,-24,84,54);
    c.fillStyle='#c79a5d';c.fillRect(-44,-28,84,54);c.fillStyle='rgba(0,0,0,.1)';for(let i=0;i<5;i++)c.fillRect(-44,-28+i*11,84,.8);
    txt(c,'ДО ОТКРЫТИЯ',-2,-16,{font:'800 8.5px Man',fill:'#3b2614'});txt(c,'30',-2,2,{font:'900 20px Mont',fill:'#b3261e'});txt(c,'ДНЕЙ',-2,17,{font:'800 8px Man',fill:'#3b2614'});c.restore();}}
  // дымка и виньетка
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,0,H,[[0,'rgba(60,72,92,.08)'],[.5,'rgba(60,72,92,.12)'],[1,'rgba(60,72,92,.03)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  {const tp=cam.P(0,-120,910);c.fillStyle=RG(c,tp[0],tp[1],0,1250,[[0,'rgba(4,5,8,0)'],[.45,'rgba(4,5,8,.12)'],[1,'rgba(4,5,8,.72)']]);c.fillRect(-W,-H,3*W,3*H);}}
// касса: корпус, клавиши на скосе, табло «0,00» сзади, ящик выезжает к нам; пустой
function till16(c,cam,t,drw){const x0=-30,x1=30,yb=-108,z0=890,z1=932,dz=-34*drw;
  // ящик (под корпусом, выезжает)
  box16(c,cam,[x0+2,yb-9,z0+dz],[x1-2,yb,z0+38+dz],'#2b2e34',{t:'#121418',f:'#33363d',s:'#25282d',ol:.6});
  if(drw>.05){const q=pj(cam,[[x0+4,yb-9,z0+dz+2],[x1-4,yb-9,z0+dz+2],[x1-4,yb-9,z0+Math.min(36,-dz)+dz],[x0+4,yb-9,z0+Math.min(36,-dz)+dz]]);
    if(q){PP(c,q);c.fillStyle='#0c0d10';c.fill();const zb=z0+Math.min(36,-dz)+dz,zf=z0+dz+2;c.strokeStyle='#2a2d33';c.lineWidth=Math.max(1.5,.6*q[0][3]);
      for(let i=1;i<5;i++){const xx=x0+4+i*10.4,a=cam.P(xx,yb-9,zf+12),b=cam.P(xx,yb-9,zb);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
      {const a=cam.P(x0+4,yb-9,zf+12),b=cam.P(x1-4,yb-9,zf+12);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
      for(let i=0;i<5;i++){const m=cam.P(x0+9.2+i*10.4,yb-9.4,zb-3);c.strokeStyle='#9aa1aa';c.lineWidth=Math.max(1.2,.5*m[3]);c.beginPath();c.moveTo(m[0]-3.2*m[3],m[1]);c.quadraticCurveTo(m[0],m[1]-3*m[3],m[0]+3.2*m[3],m[1]);c.stroke();}
      for(let i=0;i<5;i++){const m=cam.P(x0+9.2+i*10.4,yb-9.2,zf+6);c.fillStyle='#16181c';c.beginPath();c.ellipse(m[0],m[1],4*m[3],1.5*m[3],0,0,TAU);c.fill();}}}
  // корпус
  box16(c,cam,[x0,yb-30,z0],[x1,yb-9,z1],'#3b3f47',{t:'#51565f',f:'#43474f',s:'#30333a',ol:.6});
  // клавиши на верхней грани
  for(let r=0;r<3;r++)for(let k=0;k<5;k++){const xx=x0+7+k*10.5,zz=z0+8+r*8.5,p=cam.P(xx,yb-30.4,zz);c.fillStyle=k===4?'#c9b27a':'#1c1e22';c.beginPath();c.ellipse(p[0],p[1],3.4*p[3],1.6*p[3],0,0,TAU);c.fill();}
  // табло
  box16(c,cam,[-12,yb-44,z1-8],[12,yb-30,z1],'#2a2d33',{t:'#3a3e46',f:'#2f3238',s:'#24272c',ol:.6});
  {const q=pj(cam,[[-10,yb-42,z1-8.2],[10,yb-42,z1-8.2],[10,yb-33,z1-8.2],[-10,yb-33,z1-8.2]]);if(q){PP(c,q);c.fillStyle='#0b2a1c';c.fill();const m=cam.P(0,yb-37.5,z1-8.3);txt(c,'0,00',m[0],m[1],{font:`700 ${Math.max(6,7*m[3])|0}px Mont`,fill:'#59e39a'});}}}
// сцены: «а в кассе дыра» и «в шестьсот тысяч долларов»
const X16={full:(c,u,t)=>{const cam=hallCam16(t),drw=c1out(c1cl((u-.6)/.2));hall16(c,t,cam,{drawer:drw});
    if(u>.6&&u<.9){const p=cam.P(0,-110,880),e=(u-.6)/.3;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,p[0],p[1],0,300,[[0,`rgba(255,226,170,${.22*(1-e)})`],[1,'rgba(255,226,170,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();}
    if(u>.6&&u<.75){c.save();c.translate(10*Math.sin(u*170)*(1-(u-.6)/.15),0);c.restore();}},
  hole:(c,u,t)=>{const cam=hallCam16(t);hall16(c,t,cam,{drawer:1,neon:u>.18&&u<.3?.6*Math.abs(Math.sin(u*90)):0});c.fillStyle=`rgba(4,5,8,${lp(.1,.55,c1cl(u/.6))})`;c.fillRect(-W,-H,3*W,3*H);
    const v=Math.round(600000*c1out(c1cl((u-.1)/.55))/1000)*1000;g1num(c,'−'+v.toLocaleString('ru-RU').replace(/\s/g,' ')+' $',900,{k:c1cl((u-.05)/.22),s:124,col:'#ff3b3b',max:900});}};
{const s0=s15;s15=function(c,i,t,pre){const S=S15[i];if(X16[S[3]]&&(S[3]==='full'||S[3]==='hole')){c.save();X16[S[3]](c,t-S[0],t);c.restore();c.setTransform(1,0,0,1,0,0);return null;}return s0(c,i,t,pre);};}
// фон нырка в «0»: тот же зал, камера — как в конце «дыры»
g1club=function(c,t,o){hall16(c,t,hallCam16(31.12),{drawer:1});};

/* =====================================================================
   БАР VELVET — стойка уходит вглубь, за ней полки с бутылками в подсветке (в размытии), неон VELVET, лампы над стойкой;
   спереди резкий терминал, карта касается — «ОПЛАЧЕНО»
   ===================================================================== */
let VELTX=null;
function velvetTex(){if(VELTX)return VELTX;const cv=mk(900,260),x=cv.getContext('2d');x.textAlign='center';x.textBaseline='middle';x.font='italic 900 170px Mont';
  x.shadowColor='#ff3caa';x.shadowBlur=60;x.strokeStyle='rgba(255,90,190,1)';x.lineWidth=16;x.lineJoin='round';x.strokeText('VELVET',450,130);x.shadowBlur=20;x.strokeStyle='#ffd0ec';x.lineWidth=5;x.strokeText('VELVET',450,130);VELTX=cv;return cv;}
function barCam16(t){const k=c1io(c1cl((t-21.6)/1.3));return C3([lp(-52,-44,k),-136+.6*Math.sin(t*1.1),lp(-26,-14,k)],[lp(64,56,k),-124,260],1180,0);}
function bottle16(c,p,h,w,col,lit){const s=p[3],H2=h*s,W2=w*s,x=p[0],y=p[1];c.beginPath();c.moveTo(x-W2/2,y);c.lineTo(x-W2/2,y-H2*.6);c.quadraticCurveTo(x-W2/2,y-H2*.74,x-W2*.17,y-H2*.8);c.lineTo(x-W2*.17,y-H2);c.lineTo(x+W2*.17,y-H2);c.lineTo(x+W2*.17,y-H2*.8);c.quadraticCurveTo(x+W2/2,y-H2*.74,x+W2/2,y-H2*.6);c.lineTo(x+W2/2,y);c.closePath();
  c.fillStyle=LG(c,0,y,0,y-H2,[[0,lit],[.45,col],[1,'#0b0a0d']]);c.fill();c.fillStyle='rgba(255,255,255,.28)';c.fillRect(x-W2*.36,y-H2*.58,Math.max(1,W2*.12),H2*.5);}
function bar16(c,t,cam){c.fillStyle='#0c0810';c.fillRect(-W,-H,3*W,3*H);const bp=t>=0?Math.exp(-(t%C2BT)*6):0;
  // дальний план — в размытие
  blur16(c,g=>{
    // задняя стена-зеркало
    const q=pj(cam,[[150,-380,-60],[150,-380,1500],[150,-100,1500],[150,-100,-60]]);if(q){PP(g,q);g.fillStyle=LG(g,q[0][0],0,q[1][0],0,[[0,'#1a1220'],[1,'#0e0a12']]);g.fill();}
    // неон VELVET над полками
    texPlane(g,cam,velvetTex(),[149,-350,740],[0,0,-420],[0,70,0],8,4);
    {const m=cam.P(149,-315,530);g.save();g.globalCompositeOperation='screen';g.fillStyle=RG(g,m[0],m[1],0,460*m[3],[[0,`rgba(255,60,170,${.22+.1*bp})`],[1,'rgba(255,60,170,0)']]);g.fillRect(m[0]-460*m[3],m[1]-460*m[3],920*m[3],920*m[3]);g.restore();}
    // полки: снизу вверх, подсветка под каждой, бутылки
    const r=rng(212),cols=['#5a3410','#1f4a2e','#3a1626','#6b5a2a','#284050','#4a2812'];
    for(const sy of [-122,-160,-198,-236,-274]){const sh=pj(cam,[[118,sy,-60],[118,sy,1500],[150,sy,1500],[150,sy,-60]]);if(sh){PP(g,sh);g.fillStyle='#2a1c18';g.fill();}
      const led=pj(cam,[[119,sy+1.5,-60],[119,sy+1.5,1500]]);if(led){g.save();g.globalCompositeOperation='screen';g.strokeStyle='rgba(255,190,110,.75)';g.lineWidth=3;g.beginPath();g.moveTo(led[0][0],led[0][1]);g.lineTo(led[1][0],led[1][1]);g.stroke();g.restore();}
      const bs=[];for(let z=-40;z<1480;z+=11+r()*9)bs.push([128+r()*12,z,26+r()*12,7+r()*2.6,cols[(r()*cols.length)|0]]);
      bs.sort((a,b)=>b[1]-a[1]).forEach(b=>{const p=cam.P(b[0],sy,b[1]);if(p[2]<20)return;bottle16(g,p,b[2],b[3],b[4],'#ffb867');});}
    // лампы над стойкой
    for(const z of [140,380,620,860,1100,1340]){const a=cam.P(6,-420,z),b=cam.P(6,-236,z);g.strokeStyle='rgba(20,14,18,.9)';g.lineWidth=Math.max(1,.8*b[3]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
      g.fillStyle='#2c2026';g.beginPath();g.ellipse(b[0],b[1],9*b[3],5*b[3],0,0,TAU);g.fill();glowDot(g,b[0],b[1]+4*b[3],70*b[3]+10,'#ffc98a',.9);}
  },'blur(2.8px)');
  // стойка: верх (тёмное дерево с отражениями), передняя стенка, латунная подножка
  {const zn=cam.o.z+6;const top=pj(cam,[[-26,-108,zn],[34,-108,zn],[34,-108,1500],[-26,-108,1500]]);if(top){PP(c,top);const n=cam.P(0,-108,40),f=cam.P(0,-108,1400);c.fillStyle=LG(c,0,n[1],0,f[1],[[0,'#3a2116'],[1,'#140b08']]);c.fill();
      // лак стойки отражает полки
      {const e1=cam.P(34,-108,300),e2=cam.P(34,-108,900),M=c.getTransform(),yd=M.transformPoint(new DOMPoint(540,(e1[1]+e2[1])/2)).y;
        c.save();PP(c,top);c.clip();c.setTransform(1,0,0,1,0,0);c.translate(0,2*yd);c.scale(1,-.9);c.globalAlpha=.3;c.filter='blur(7px)';c.drawImage(BL16,0,0);c.filter='none';c.restore();}
      c.save();PP(c,top);c.clip();c.strokeStyle='rgba(0,0,0,.18)';c.lineWidth=1.2;for(let x=-22;x<34;x+=7){const a=cam.P(x,-108,zn),b=cam.P(x,-108,1500);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();
      c.save();PP(c,top);c.clip();c.globalCompositeOperation='screen';for(const z of [140,380,620,860,1100]){const m=cam.P(4,-108,z);c.fillStyle=RG(c,m[0],m[1],0,90*m[3],[[0,'rgba(255,190,120,.35)'],[1,'rgba(255,190,120,0)']]);c.fillRect(m[0]-90*m[3],m[1]-90*m[3],180*m[3],180*m[3]);}
      const m=cam.P(30,-108,500);c.fillStyle=RG(c,m[0],m[1],0,300*m[3],[[0,`rgba(255,60,170,${.16+.08*bp})`],[1,'rgba(255,60,170,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
      const e=pj(cam,[[-26,-108,zn],[-26,-108,1500]]);c.strokeStyle='rgba(255,200,150,.45)';c.lineWidth=2;c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.stroke();}
    const fr=pj(cam,[[-26,-108,zn],[-26,-108,1500],[-26,0,1500],[-26,0,zn]]);if(fr){PP(c,fr);c.fillStyle='#160d0b';c.fill();c.save();PP(c,fr);c.clip();c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=2;for(let z=0;z<1500;z+=60){const a=cam.P(-26,-104,z),b=cam.P(-26,-4,z);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();}
    const rl=pj(cam,[[-36,-22,zn],[-36,-22,1500]]);if(rl){c.strokeStyle='#b8924e';c.lineWidth=5;c.beginPath();c.moveTo(rl[0][0],rl[0][1]);c.lineTo(rl[1][0],rl[1][1]);c.stroke();}}
  c3bokeh(c,t,{n:10,r0:40,r1:120,cols:['#ff4fb0','#ffb867','#ffffff'],a:.07+.04*bp,seed:93,dx:80,dy:40,vx:-10});}
C2A.card=(c,t,u)=>{const cam=barCam16(t);bar16(c,t,cam);
  // терминал на стойке у самой камеры
  const tp=cam.P(-8,-108,34),k=tp[3]*9/300,paid=t>=21.98;
  c.save();c.translate(tp[0],tp[1]);c.scale(k,k);c.translate(0,-260);c.rotate(-.04);
  c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.ellipse(10,262,190,34,0,0,TAU);c.fill();
  c.beginPath();c.roundRect(-150,-300,300,560,36);c.fillStyle=LG(c,-150,0,150,0,[[0,'#262a32'],[.5,'#1b1e25'],[1,'#121419']]);c.fill();c.strokeStyle='#0a0b0e';c.lineWidth=4;c.stroke();
  c.strokeStyle='rgba(255,140,200,.35)';c.lineWidth=4;c.beginPath();c.moveTo(146,-260);c.lineTo(146,220);c.stroke();
  c.beginPath();c.roundRect(-115,-262,230,160,16);c.fillStyle=paid?'#0f3a22':'#0b2a3a';c.fill();
  if(paid){txt(c,'ОПЛАЧЕНО',0,-206,{font:'800 30px Man',fill:'#3ddc84'});c.strokeStyle='#3ddc84';c.lineWidth=8;c.lineCap='round';c.beginPath();c.moveTo(-22,-150);c.lineTo(-6,-134);c.lineTo(24,-166);c.stroke();}
  else txt(c,'ПРИЛОЖИТЕ КАРТУ',0,-182,{font:'800 22px Man',fill:'#9fd6ff'});
  for(let i=0;i<12;i++){c.beginPath();c.roundRect(-108+(i%3)*76,-70+Math.floor(i/3)*62,62,48,10);c.fillStyle='#2b2f38';c.fill();c.strokeStyle='#0d0e12';c.lineWidth=2;c.stroke();}c.restore();
  const sx=tp[0],sy=tp[1]-260*k-180*k;
  if(paid){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,sy,0,420,[[0,`rgba(61,220,132,${.25*c1cl(1-(t-21.98)/.9)+.08})`],[1,'rgba(61,220,132,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();}
  // карта: прилетела, коснулась, ушла
  const ka=c1out(c1cl((t-21.6)/.25)),kb=c1io(c1cl((t-21.98)/.4)),x=lp(lp(1300,sx+30,ka),sx+330,kb),y=lp(lp(1700,sy-10,ka),sy-420,kb),a=-.5+.42*ka+.22*kb,ck=k*1.25;
  c.save();c.translate(x,y);c.rotate(a);c.scale(ck,ck);c.fillStyle='rgba(0,0,0,.45)';c.beginPath();c.roundRect(-200+24,-125+28,400,250,22);c.fill();
  c.beginPath();c.roundRect(-200,-125,400,250,22);c.fillStyle=LG(c,-200,-125,200,125,[[0,'#1d1d23'],[1,'#060608']]);c.fill();c.strokeStyle='#3a3b42';c.lineWidth=3;c.stroke();
  c.beginPath();c.roundRect(-150,-46,66,50,8);c.fillStyle='#c9b27a';c.fill();
  c.strokeStyle='#8a8d96';c.lineWidth=3;for(let i=0;i<3;i++){c.beginPath();c.arc(150,-60,10+i*9,-.7,.7);c.stroke();}
  txt(c,'BLACK',120,82,{font:'800 30px Man',fill:'#8a8d96',ls:4});c.restore();};

/* =====================================================================
   НАЧАЛО ОТ ПЕРВОГО ЛИЦА: ни тела, ни лица Макса. Лежишь в мусоре, на тебя ползёт плита пресса;
   «ты кричишь в трубку» — экран айфона на весь кадр, набираешь «03»; «дышите глубже» — идёт вызов
   ===================================================================== */
const BAG16=['#1d2a22','#22252b','#2b2a22','#1a1f2a','#2a2228'];
function bags16(g,t,seed,o={}){const r=rng(seed);const pts=[];
  for(let i=0;i<9;i++)pts.push([-60+i*150+r()*60,1800+r()*160,230+r()*120]);
  for(let i=0;i<5;i++){pts.push([-90+r()*120,700+i*240+r()*80,200+r()*110]);pts.push([W+90-r()*120,760+i*230+r()*80,200+r()*110]);}
  for(const [x,y,s] of pts){const k=(r()*5)|0,a=r()*TAU,dy=(o.sh||0)*Math.sin(t*30+x);g.save();g.translate(x,y+dy);g.rotate(a*.2);
    g.fillStyle=BAG16[k];g.beginPath();g.ellipse(0,0,s*.55,s*.42,0,0,TAU);g.fill();g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(s*.12,s*.12,s*.45,s*.3,0,0,TAU);g.fill();
    g.fillStyle='rgba(220,235,255,.22)';g.beginPath();g.ellipse(-s*.2,-s*.18,s*.18,s*.06,-.6,0,TAU);g.fill();
    g.fillStyle=BAG16[(k+1)%5];g.beginPath();g.moveTo(-s*.06,-s*.4);g.lineTo(s*.06,-s*.4);g.lineTo(s*.12,-s*.58);g.lineTo(-s*.12,-s*.58);g.closePath();g.fill();g.restore();}}
// плита пресса: y1 — нижняя кромка на экране, zz — насколько она уже близко
function press16(c,t,y1,zz,sh){c.save();c.translate(sh*Math.sin(t*38),sh*.6*Math.cos(t*31));c.translate(540,-260);c.scale(zz,zz);c.translate(-540,260);
  const e=(x)=>y1+30-(x+200)/(W+400)*80;
  c.fillStyle=LG(c,0,-300,0,y1,[[0,'#2b2f36'],[1,'#575c65']]);c.beginPath();c.moveTo(-200,-500);c.lineTo(W+200,-500);c.lineTo(W+200,e(W+200));c.lineTo(-200,e(-200));c.closePath();c.fill();
  // рёбра поперёк, болты, потёки
  for(let k=0;k<7;k++){const y=-300+k*((y1+60)/7);c.fillStyle='rgba(0,0,0,.42)';c.fillRect(-200,y,W+400,26);c.fillStyle='rgba(255,255,255,.07)';c.fillRect(-200,y+26,W+400,5);
    for(let x=-120;x<W+200;x+=180){c.fillStyle='#24272d';c.beginPath();c.arc(x+(k%2)*90,y+13,7,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.arc(x+(k%2)*90-2,y+11,2.4,0,TAU);c.fill();}}
  c.fillStyle='rgba(90,60,30,.22)';for(let i=0;i<8;i++){const x=60+i*140;c.fillRect(x,e(x)-200,6,190);}
  // кромка: жёлто-чёрные полосы
  c.save();c.beginPath();c.moveTo(-200,e(-200)-56);c.lineTo(W+200,e(W+200)-56);c.lineTo(W+200,e(W+200));c.lineTo(-200,e(-200));c.closePath();c.clip();
  c.fillStyle='#16171a';c.fillRect(-200,-600,W+400,H+600);c.fillStyle='#f2b13a';for(let x=-300;x<W+300;x+=74){c.beginPath();c.moveTo(x,y1+80);c.lineTo(x+37,y1+80);c.lineTo(x+137,y1-180);c.lineTo(x+100,y1-180);c.closePath();c.fill();}c.restore();
  c.fillStyle='#0c0d0f';c.beginPath();c.moveTo(-200,e(-200));c.lineTo(W+200,e(W+200));c.lineTo(W+200,e(W+200)+10);c.lineTo(-200,e(-200)+10);c.closePath();c.fill();
  c.restore();
  // щель света под кромкой и пыль, что сыплется с неё
  const yy=y1*zz-260*(zz-1)+10;c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,yy,0,yy+180,[[0,'rgba(255,210,150,.75)'],[1,'rgba(255,210,150,0)']]);c.fillRect(-W,yy,3*W,200);c.restore();
  c.save();c.globalCompositeOperation='screen';const r=rng(7);for(let i=0;i<90;i++){const x=r()*W,sp=120+r()*260,ph=r()*2,y=yy+((t*sp+ph*400)%900),s=1+r()*2.6,a=(.35+.5*r())*c1cl(1-(y-yy)/900);
    c.fillStyle=`rgba(255,222,176,${a})`;c.fillRect(x+Math.sin(t*3+i)*8,y,s,s*2.2);}c.restore();}
function truckBg16(c,t,y1,zz,sh){c.fillStyle='#06070a';c.fillRect(-W,-H,3*W,3*H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,1200,0,900,[[0,'rgba(255,190,120,.12)'],[1,'rgba(255,190,120,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  press16(c,t,y1,zz,sh);c3fg(c,g=>bags16(g,t,13,{sh:sh*.3}),1);}
// iOS 5: набор номера и вызов
function dial16(k){return(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);const sb=h*.04;txt(x,'01:12',w/2,sb*.55,{font:`700 ${w*.038|0}px Man`,fill:'#fff'});
  for(let i=0;i<5;i++){x.fillStyle=i<2?'#fff':'rgba(255,255,255,.3)';x.fillRect(w*.04+i*w*.018,sb*(.75-.1*i),w*.011,sb*(.15+.1*i));}
  x.strokeStyle='#fff';x.lineWidth=1.4;x.strokeRect(w*.85,sb*.3,w*.085,sb*.42);x.fillStyle='#e53935';x.fillRect(w*.855,sb*.36,w*.012,sb*.3);
  x.fillStyle=LG(x,0,sb,0,sb+h*.17,[[0,'#3c3f45'],[1,'#17181b']]);x.fillRect(0,sb,w,h*.17);
  const num=k<.25?'':k<.5?'0':'03';txt(x,num,w/2,sb+h*.09,{font:`300 ${w*.16|0}px Man`,fill:'#fff'});
  const K=[['1',''],['2','ABC'],['3','DEF'],['4','GHI'],['5','JKL'],['6','MNO'],['7','PQRS'],['8','TUV'],['9','WXYZ'],['*',''],['0','+'],['#','']],kw=w/3,kh=h*.135,y0=sb+h*.18;
  K.forEach(([d,l],i)=>{const cx=(i%3)*kw,cy=y0+Math.floor(i/3)*kh,hit=(d==='0'&&k>.25&&k<.42)||(d==='3'&&k>.5&&k<.67);
    x.fillStyle=hit?LG(x,0,cy,0,cy+kh,[[0,'#5d8de0'],[1,'#2a5bb8']]):LG(x,0,cy,0,cy+kh,[[0,'#4a4d54'],[.5,'#2e3036'],[1,'#1d1e22']]);x.fillRect(cx+1,cy+1,kw-2,kh-2);
    txt(x,d,cx+kw/2,cy+kh*.42,{font:`600 ${w*.11|0}px Man`,fill:'#fff'});if(l)txt(x,l,cx+kw/2,cy+kh*.78,{font:`700 ${w*.034|0}px Man`,fill:'rgba(255,255,255,.6)',ls:2});});
  const by=y0+4*kh+h*.01;x.fillStyle=LG(x,0,by,0,h,[[0,'#1d1e22'],[1,'#000']]);x.fillRect(0,by,w,h-by);
  const gk=k>.75;x.fillStyle=gk?'#3ccf55':LG(x,0,by,0,by+h*.1,[[0,'#56c96b'],[1,'#2a9a3e']]);rr(x,w*.06,by+h*.015,w*.88,h*.09,h*.02);x.fill();txt(x,'Вызов',w/2,by+h*.06,{font:`700 ${w*.07|0}px Man`,fill:'#fff'});};}
function call16(t0,t,conn){return(x,w,h)=>{x.fillStyle=LG(x,0,0,0,h,[[0,'#2b2f38'],[1,'#07080b']]);x.fillRect(0,0,w,h);const sb=h*.04;
  x.fillStyle='rgba(0,0,0,.65)';x.fillRect(0,sb,w,h*.16);txt(x,'03 · Скорая',w/2,sb+h*.06,{font:`700 ${w*.085|0}px Man`,fill:'#fff'});
  const s=Math.max(0,Math.floor(t-t0));txt(x,conn?'00:'+String(s).padStart(2,'0'):'вызов…',w/2,sb+h*.12,{font:`600 ${w*.05|0}px Man`,fill:'rgba(255,255,255,.7)'});
  if(conn){x.save();x.globalCompositeOperation='screen';for(let i=0;i<24;i++){const a=Math.abs(Math.sin(t*11+i*1.7))*(.3+.7*Math.abs(Math.sin(t*3+i*.4))),bw=w*.022;x.fillStyle='#6fd1ff';x.fillRect(w*.13+i*bw*1.6,h*.32-a*h*.05,bw,a*h*.1);}x.restore();}
  const px=w*.08,py=h*.42,pw=w*.84,ph=h*.3;x.fillStyle='rgba(255,255,255,.1)';rr(x,px,py,pw,ph,w*.04);x.fill();x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=1.4;x.stroke();
  const L=['выкл. звук','клавиши','динамик','добавить','FaceTime','контакты'];for(let i=0;i<6;i++){const cx=px+(i%3+.5)*pw/3,cy=py+(Math.floor(i/2)>-1?(i<3?.33:.8):0)*ph;
    x.strokeStyle='rgba(255,255,255,.75)';x.lineWidth=w*.008;x.beginPath();x.arc(cx,cy-ph*.08,w*.04,0,TAU);x.stroke();txt(x,L[i],cx,cy+ph*.12,{font:`600 ${w*.034|0}px Man`,fill:'rgba(255,255,255,.85)'});}
  x.strokeStyle='rgba(255,255,255,.14)';x.beginPath();x.moveTo(px,py+ph/2);x.lineTo(px+pw,py+ph/2);x.moveTo(px+pw/3,py);x.lineTo(px+pw/3,py+ph);x.moveTo(px+2*pw/3,py);x.lineTo(px+2*pw/3,py+ph);x.stroke();
  x.fillStyle=LG(x,0,h*.82,0,h*.92,[[0,'#ef5350'],[1,'#b71c1c']]);rr(x,w*.08,h*.82,w*.84,h*.1,h*.02);x.fill();txt(x,'Завершить',w/2,h*.87,{font:`700 ${w*.07|0}px Man`,fill:'#fff'});};}
Object.assign(X16,{
  truck:(c,u,t)=>{const k=c1cl(u/2.13),y1=lp(820,1180,Math.pow(k,1.6)),zz=lp(1.04,1.22,k),sh=lp(2.5,9,k);truckBg16(c,t,y1,zz,sh);
    // лучи света из щелей кузова
    c.save();c.globalCompositeOperation='screen';for(let i=0;i<3;i++){const x=180+i*360;c.fillStyle=LG(c,x,0,x+200,1400,[[0,'rgba(255,214,160,.18)'],[1,'rgba(255,214,160,0)']]);c.beginPath();c.moveTo(x,0);c.lineTo(x+30,0);c.lineTo(x+330,1500);c.lineTo(x+150,1500);c.closePath();c.fill();}c.restore();
    if(u<.12){c.fillStyle=`rgba(255,240,220,${.4*(1-u/.12)})`;c.fillRect(-W,-H,3*W,3*H);}},
  ear:(c,u,t)=>{const k=c1cl(u/1.83);blur16(c,g=>truckBg16(g,t,lp(1180,1260,k),1.24,10),'blur(9px) brightness(.5)');
    const sh=4+3*Math.sin(t*9);phone4s16(c,540+sh*Math.sin(t*41),880+sh*Math.cos(t*37),700,-.03+.012*Math.sin(t*23),u<.95?dial16(u/.95):call16(4.09+.95,t,false));},
  call:(c,u,t)=>{blur16(c,g=>truckBg16(g,t,1260,1.24,8),'blur(9px) brightness(.5)');const sh=3;
    phone4s16(c,540+sh*Math.sin(t*41),880+sh*Math.cos(t*37),700,-.03+.01*Math.sin(t*19),call16(5.92,t,true));}});
SUBY15.ear=1660;SUBY15.call=1660;SUBY15.truck=1500;
{const s1=s15;s15=function(c,i,t,pre){const S=S15[i];if(S[3]==='truck'||S[3]==='ear'||S[3]==='call'){c.save();X16[S[3]](c,t-S[0],t);c.restore();c.setTransform(1,0,0,1,0,0);return null;}return s1(c,i,t,pre);};}

/* =====================================================================
   БАГИ v14: плашка главы — в угол, а не на лица; бирки «Рая» не налезают; «€ ▮00 000» — первая цифра крутится барабаном
   ===================================================================== */
// плашка главы: слева сверху под HUD, уголки видоискателя, жёлтая черта
c1card=function(c,t){if(t>1.5)return;const a=t<1.15?1:1-(t-1.15)/.35,k=c1out(c1cl(t/.32)),x=56,y=132,w=440,h=124;c.save();c.globalAlpha=a;
  c.fillStyle='rgba(6,8,12,.66)';c.fillRect(x,y,w*k,h);c.fillStyle='#ffd23f';c.fillRect(x,y,6,h*k);
  c.save();c.beginPath();c.rect(x,y,w*k,h);c.clip();txt(c,'ГЛАВА 01',x+30,y+36,{font:'800 26px Man',fill:'#ffd23f',align:'left',ls:6});txt(c,'ВСЕ ХОТЯТ',x+30,y+86,{font:'900 54px Mont',fill:'#ffffff',align:'left',ls:3});c.restore();
  c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=3;const L=20,X1=x+w*k+10,Y0=y-10,Y1=y+h+10,X0=x-10;
  c.beginPath();c.moveTo(X0,Y0+L);c.lineTo(X0,Y0);c.lineTo(X0+L,Y0);c.moveTo(X1-L,Y0);c.lineTo(X1,Y0);c.lineTo(X1,Y0+L);c.moveTo(X1,Y1-L);c.lineTo(X1,Y1);c.lineTo(X1-L,Y1);c.moveTo(X0+L,Y1);c.lineTo(X0,Y1);c.lineTo(X0,Y1-L);c.stroke();c.restore();};
// бирки цен: участки берём далеко друг от друга, чтобы бирки не налезали
{const src=raiDraw.toString(),body=src.slice(src.indexOf('{')+1,src.lastIndexOf('}'));
  const old=".sort((a,b)=>a.d-b.d).slice(0,9).filter((_,j)=>j%2===0).map(o=>o.p);";
  const nw=".sort((a,b)=>a.d-b.d).map(o=>o.p).reduce((A,p)=>{if(A.length<5&&A.every(o=>Math.hypot(o.x-p.x,o.y-p.y)>RAI16D))A.push(p);return A;},[]);";
  if(body.includes(old)){raiDraw=new Function('c','u','T',body.replace(old,nw));}else console.warn('raiDraw: бирки не поправлены');}
var RAI16D=380;
// «доход — пять нулей в евро»: 29 лет сверху, ниже «€ ?00 000» — первая цифра крутится, нули загораются по одному
X16.zeros=(c,u,t)=>{blur16(c,g=>{g.save();g.translate(540,900);g.scale(1.16,1.16);g.translate(-540,-900);g1cityWin(g,t,{});g.restore();},'blur(10px)');
  c.fillStyle='rgba(5,6,9,.34)';c.fillRect(-W,-H,3*W,3*H);
  const up=c1io(c1cl(u/.3));g1num(c,'29',lp(780,520,up),{k:1,s:lp(330,210,up),cap:'ЛЕТ',cs:lp(46,34,up)});
  const ch=['€',' ','#','0','0',' ','0','0','0'],tz=.5;c.save();c.font='900 150px Mont';const ws=ch.map(q=>c.measureText(q==='#'?'0':q).width),w=ws.reduce((a,b)=>a+b,0);let x=540-w/2;
  const fi=c1cl(u/.3);ch.forEach((q,i)=>{const zi=[3,4,6,7,8].indexOf(i);
    if(q==='#'){c.save();c.globalAlpha=fi;const cx=x+ws[i]/2,top=960-84,hh=168,x0=x-14,cw=ws[i]+28;
      c.fillStyle=LG(c,0,top,0,top+hh,[[0,'#07090d'],[.5,'#171c25'],[1,'#07090d']]);rr(c,x0,top,cw,hh,14);c.fill();c.save();rr(c,x0,top,cw,hh,14);c.clip();
      const ph=t/.26,base=Math.floor(ph),fr=c1io(c1cl((ph-base-.5)/.5));for(let d=0;d<=1;d++){const n=((base+d)%9+9)%9+1,yy=962+(d-fr)*170;
        c.globalAlpha=fi;txt(c,String(n),cx,yy,{font:'900 128px Mont',fill:'#ffffff'});}
      c.globalAlpha=fi;c.fillStyle=LG(c,0,top,0,top+hh,[[0,'rgba(7,9,13,.95)'],[.3,'rgba(7,9,13,0)'],[.7,'rgba(7,9,13,0)'],[1,'rgba(7,9,13,.95)']]);c.fillRect(x0,top,cw,hh);c.restore();
      c.strokeStyle='rgba(255,255,255,.3)';c.lineWidth=2;rr(c,x0,top,cw,hh,14);c.stroke();c.restore();}
    else{const on=zi<0?fi:c1cl((u-tz-zi*.12)/.15);if(on>0){c.globalAlpha=on;txt(c,q,x+ws[i]/2,960,{font:'900 150px Mont',fill:zi<0?'#ffffff':'#ffd23f'});
      if(zi>=0){c.save();c.globalCompositeOperation='screen';c.globalAlpha=on*(1-c1cl((u-tz-zi*.12-.15)/.4));glowDot(c,x+ws[i]/2,960,120,'#ffd23f',.5);c.restore();}}}
    x+=ws[i];});
  c.globalAlpha=fi;txt(c,'В ГОД',540,1080,{font:'800 36px Mont',fill:'rgba(255,255,255,.75)',ls:6});c.restore();};
{const s2=s15;s15=function(c,i,t,pre){const S=S15[i];if(S[3]==='zeros'){c.save();X16.zeros(c,t-S[0],t);c.restore();c.setTransform(1,0,0,1,0,0);return null;}return s2(c,i,t,pre);};}

/* =====================================================================
   «КЛЕЙ»: свечение источников света на всём ролике + документальные плашки с уголками видоискателя на лицах
   ===================================================================== */
let BLM16=null;
function bloom16(c,a){if(!BLM16)BLM16=mk(270,480);const g=BLM16.getContext('2d');reset(g);g.clearRect(0,0,270,480);g.filter='brightness(.62) contrast(3.2) blur(5px)';g.drawImage(c.canvas,0,0,270,480);g.filter='none';
  c.save();reset(c);c.globalCompositeOperation='screen';c.globalAlpha=a;c.imageSmoothingQuality='high';c.drawImage(BLM16,0,0,W,H);c.restore();}
const PL16=[[19.1,20.5,'boss2','ШЕФ','БАНК «МЕГАПОЛИС»'],[27.0,28.1,'misha','МИША','ДРУГ · КЛУБ MISHA'],[31.45,32.85,'vadim','ВАДИМ','ЛУЧШИЙ ДРУГ']];
function plate16(c,t){for(const [t0,t1,f,nm,sub] of PL16){if(t<t0||t>t1)continue;const F=C16['face_'+f];if(!F)continue;const u=t-t0,d=t1-t0,a=u<.12?u/.12:u>d-.25?(d-u)/.25:1,k=c1out(c1cl(u/.22));
    const p=F[0],r=F[1]*.62*lp(1.4,1,k),L=r*.4;c.save();reset(c);c.globalAlpha=a;c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=4;c.lineCap='square';
    c.beginPath();for(const [sx,sy] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const X=p.x+sx*r,Y=p.y+sy*r*1.3;c.moveTo(X,Y-sy*L);c.lineTo(X,Y);c.lineTo(X-sx*L,Y);}c.stroke();
    const n=Math.min(1,u/.35);c.font='900 44px Mont';const w1=c.measureText(nm).width;c.font='800 22px Man';const w2=c.measureText(sub).width+sub.length*3,bw=Math.max(w1,w2)+44;
    const side=(W-(p.x+r+26)-bw)>(p.x-r-26-bw)?1:-1,bx=side>0?p.x+r+26:p.x-r-26,by=Math.max(150,p.y-r*1.3);
    const X0=Math.max(24,Math.min(W-24-bw*k,side>0?bx:bx-bw*k));c.fillStyle='rgba(6,8,12,.7)';c.fillRect(X0,by,bw*k,96);c.fillStyle='#ffd23f';c.fillRect(side>0?X0:X0+bw*k-5,by,5,96*k);
    c.save();c.beginPath();c.rect(X0,by,bw*k,96);c.clip();const tx=side>0?X0+22:X0+bw*k-22,al=side>0?'left':'right';
    txt(c,nm,tx,by+36,{font:'900 44px Mont',fill:'#ffffff',align:al});txt(c,sub.slice(0,Math.ceil(sub.length*n)),tx,by+74,{font:'800 22px Man',fill:'#ffd23f',align:al,ls:3});c.restore();
    c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=2;c.beginPath();c.moveTo(side>0?p.x+r:p.x-r,p.y-r*.2);c.lineTo(side>0?X0:X0+bw*k,by+48);c.stroke();c.restore();}}
{const D1=CLIP.draw;CLIP.draw=(c,t)=>{D1(c,t);const i=i15(t),S=S15[i],nx=S15[i+1],TA=T15[i],TB=nx&&T15[i+1];
  const inTr=(TB&&t>nx[0]-TW15[TB[0]][0])||(TA&&t<S[0]+TW15[TA[0]][1]);
  if(S[3]!=='paint')bloom16(c,S[2]==='v'?.3:.38);
  if(!inTr)plate16(c,t);};}
