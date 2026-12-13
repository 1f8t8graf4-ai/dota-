"use strict";
/* d18 · глава 1 «Мусоровоз» (0–13,9 с): кузов изнутри, плита пресса, звонок 112, три вещи в мусоре, перемотка.
   Мир кузова в метрах: x −1,15…1,15, пол y=0, крыша 2,15, перед кузова z=0 (за спиной), плита пресса едет из глубины (z) на тебя.
   Свет — щель над плитой: рассвет снаружи бьёт внутрь лучами; мигалка мусоровоза снаружи — оранжевые всполохи по крыше. */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k,SC=D.sc;
  const BX=1.15,ROOF=2.15,ZB=5.6,STEEL=[.16,.18,.21],DAWN=[.78,.86,1],PINK=[1,.72,.7],ORG=[1,.52,.12],FI={c:[.06,.07,.09],d:7.5};
  /* мешки: раскладка один раз; высота кучи растёт к плите */
  const BAGS=[];{const r=rng(77);for(let z=.35;z<ZB;z+=.27)for(let x=-1.02;x<=1.03;x+=.31){const j=r(),k=r();BAGS.push({x:x+(j-.5)*.16,z:z+(k-.5)*.12,r:.2+r()*.17,s:Math.floor(r()*1000),lift:r(),col:r()<.12?[.16,.15,.13]:r()<.2?[.05,.07,.1]:[.045,.05,.058],box:r()<.07});}}
  const mound=(x,z,zp)=>.38+.18*Math.sin(x*2.3+z*1.7)+.62*sstep(clamp((z-(zp-2.1))/2.1))+.12*Math.cos(z*3.1);
  /* светит ли точка: близость к лучам из щели над плитой */
  function lit(p,o){const zp=o.zp,g=o.gap;if(g<=0)return 0;const dz=zp-p[2];if(dz<-.1)return 0;const yb=ROOF-.25-dz*.55;const d=Math.abs(p[1]-yb);return g*clamp(1-d/(.45+dz*.18))*Math.exp(-dz*.28)*(.55+.45*Math.cos(p[0]*3.1+1.3));}
  D.truckIn=(c,C,t,o)=>{o=Object.assign({zp:4.4,gap:1,beacon:1,legs:0,dust:1},o);const zp=o.zp,g=o.gap;
    c.fillStyle='#050608';c.fillRect(0,0,W,H);
    const sh=[{d:[0,-.55,-1],c:DAWN,i:.55*g}];
    // крыша и рёбра
    K.face(c,C,[[-BX,ROOF,0],[BX,ROOF,0],[BX,ROOF,zp+.1],[-BX,ROOF,zp+.1]],STEEL,{amb:.18,L:sh,F:FI});
    for(let z=.3;z<zp;z+=1.1){fill3(c,C,[[-BX,ROOF-.07,z],[BX,ROOF-.07,z],[BX,ROOF,z+.06],[-BX,ROOF,z+.06]],css(K.fog(mul(STEEL,.55+.9*Math.exp(-(zp-z)*.9)*g),tc(C,[0,ROOF,z])[2],FI)));}
    // стены и вертикальные рёбра
    for(const sx of [-1,1]){const x=sx*BX;K.face(c,C,sx<0?[[x,0,0],[x,ROOF,0],[x,ROOF,zp+.1],[x,0,zp+.1]]:[[x,0,zp+.1],[x,ROOF,zp+.1],[x,ROOF,0],[x,0,0]],STEEL,{amb:.22,L:sh,F:FI});
      for(let z=.25;z<zp;z+=.55){const q=tc(C,[x,1,z]);if(q[2]<.08)continue;const hl=.35+1.4*Math.exp(-(zp-z)*.75)*g;
        fill3(c,C,[[x-sx*.06,.05,z],[x-sx*.06,ROOF-.05,z],[x-sx*.06,ROOF-.05,z+.07],[x-sx*.06,.05,z+.07]],css(K.fog(mul(STEEL,hl),q[2],FI)));
        line3(c,C,[x-sx*.06,.05,z+.07],[x-sx*.06,ROOF-.05,z+.07]);c.strokeStyle=css(K.fog(mul(DAWN,.25*hl),q[2],FI),.8);c.lineWidth=Math.max(1,C.f/q[2]*.012);c.stroke();}
      // потёки воды и ржавчина
      for(let i=0;i<7;i++){const z=.6+i*.66+hsh(i*3+sx)*.3;if(z>zp)continue;const y0=ROOF-.05,y1=.6+hsh(i*5+sx)*.8;const a=P(C,[x-sx*.02,y0,z]),b=P(C,[x-sx*.02,y1,z+.04]);if(a[2]<.08||b[2]<.08)continue;
        c.strokeStyle=i%3?'rgba(0,0,0,.28)':'rgba(90,50,30,.25)';c.lineWidth=Math.max(1,C.f/a[2]*.03);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
      pool(c,C,[x-sx*.01,1.55,zp-.6],[0,0,1],[0,1,0],1.6,DAWN,.32*g);}
    // пол
    K.face(c,C,[[-BX,0,0],[-BX,0,zp+.1],[BX,0,zp+.1],[BX,0,0]],[.07,.075,.08],{amb:.3,F:FI});
    // щель над плитой: снаружи — рассвет
    if(g>0){const y0=ROOF-.4*g;const S=path3(c,C,[[-BX,y0,zp+.12],[BX,y0,zp+.12],[BX,ROOF,zp+.12],[-BX,ROOF,zp+.12]]);
      if(S){let ys=S.map(s=>s[1]);c.fillStyle=lg(c,0,Math.min(...ys),0,Math.max(...ys),[[0,css(mix(DAWN,[1,1,1],.4))],[.6,css(PINK)],[1,css(mix(PINK,ORG,.3))]]);c.fill();}
      const gc=P(C,[0,ROOF-.2*g,zp+.12]);if(gc[2]>.08){const k=C.f/gc[2];glow(c,gc[0],gc[1],k*1.9,mix(DAWN,PINK,.35),.55*g);glow(c,gc[0],gc[1],k*.7,[1,1,1],.35*g);}}
    // плита пресса: сталь, сварка, жёлто-чёрная кромка, штоки
    const PT=ROOF-.4*Math.max(g,.0001),py=t=>t;const pc=[[-BX+.02,0,zp],[BX-.02,0,zp],[BX-.02,PT,zp-.18],[-BX+.02,PT,zp-.18]];
    const pq=tc(C,[0,1,zp]);
    if(pq[2]>.08){K.face(c,C,pc.slice().reverse(),[.22,.24,.27],{amb:.32,L:[{d:[0,-.3,1],c:[.6,.65,.75],i:.5}],F:FI});
      const S=path3(c,C,pc);if(S){c.save();c.clip();const ys=S.map(s=>s[1]),y0=Math.min(...ys),y1=Math.max(...ys);c.fillStyle=lg(c,0,y0,0,y1,[[0,'rgba(0,0,0,0)'],[.35,'rgba(0,0,0,.18)'],[1,'rgba(0,0,0,.55)']]);c.fillRect(0,y0,W,y1-y0);
        // швы и заклёпки
        c.strokeStyle='rgba(0,0,0,.45)';c.lineWidth=Math.max(1,C.f/pq[2]*.012);for(const fx of [-.4,.4]){line3(c,C,[fx,.05,zp-.002],[fx,PT-.05,zp-.18]);c.stroke();}
        for(const fy of [.55,1.1]){const k=fy/PT;line3(c,C,[-BX,fy,zp-.18*k],[BX,fy,zp-.18*k]);c.stroke();}
        c.fillStyle='rgba(120,60,30,.18)';for(let i=0;i<9;i++){const p=P(C,[(hsh(i*7)-.5)*2,.2+hsh(i*3)*1.2,zp-.05]);if(p[2]>.08){c.beginPath();c.ellipse(p[0],p[1],C.f/p[2]*(.05+hsh(i)*.1),C.f/p[2]*.05,0,0,TAU);c.fill();}}
        c.restore();}
      // кромка: полосы
      const e0=PT-.2,ez=k=>zp-.18*k;const st=12;for(let i=0;i<st;i++){const x0=-BX+.02+(2*BX-.04)*i/st,x1=-BX+.02+(2*BX-.04)*(i+1)/st;
        fill3(c,C,[[x0,e0,ez(e0/PT)],[x1,e0,ez(e0/PT)],[x1+.06,PT,ez(1)],[x0+.06,PT,ez(1)]],css(K.fog(i%2?[.07,.07,.07]:[.85,.68,.08],pq[2],FI)));}
      line3(c,C,[-BX,PT,zp-.18],[BX,PT,zp-.18]);c.strokeStyle=css(mix(DAWN,[1,1,1],.5),.8*g);c.lineWidth=Math.max(1.5,C.f/pq[2]*.02);c.stroke();
      // штоки гидравлики
      for(const sx of [-1,1]){const a=[sx*.78,PT+.02,zp-.2],b=[sx*.62,ROOF-.02,zp+1.8];const A=P(C,a),B=P(C,b);if(A[2]<.08||B[2]<.08)continue;
        c.lineCap='round';c.strokeStyle=css(K.fog([.32,.34,.38],A[2],FI));c.lineWidth=C.f/A[2]*.12;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();
        c.strokeStyle=css(mix(DAWN,[1,1,1],.6),.75*g);c.lineWidth=C.f/A[2]*.025;c.beginPath();c.moveTo(A[0]-C.f/A[2]*.03,A[1]);c.lineTo(B[0]-C.f/B[2]*.03,B[1]);c.stroke();}}
    // мусор рядами по глубине: силуэт ряда с кромкой контрового света сверху, внутри — мешки мягкими объёмами и бликами
    const NL=K.layer('nearbags');let nearN=0;const LC=mix(DAWN,PINK,.3);
    for(let z=zp-.14;z>C.E[2]-.1;z-=.24){const q0=tc(C,[0,1,z]);if(q0[2]<.1)continue;const near=q0[2]<.95,cc=near?(nearN++,NL):c;
      const push=clamp((z-(zp-.75))/.75),rim=clamp((.02+1.2*Math.exp(-(zp-z)*1.0))*g+(o.rimAdd||0),0,1.2);
      const it=[];for(let x=-1.3;x<=1.3;x+=.27){const sd=Math.floor(hsh(z*13.7+x*7.1)*1000),r=.19+hsh(sd*.71)*.15;
        const p=[x+(hsh(sd*.37)-.5)*.12,mound(x,z,zp)+r*.3+push*.18+(hsh(sd*.13)-.5)*.1,z],q=tc(C,p);if(q[2]<.1)continue;const s2=sc(C,q);it.push({x:s2[0],y:s2[1],r:r*C.f/q[2],sd,box:hsh(sd*.91)<.06&&z>C.E[2]+1.2});}
      if(!it.length)continue;const sx=1.22+push*.22,sy=.8-push*.12,body=K.fog([.032,.036,.042],q0[2],FI),dy=clamp(it[0].r*.035,1.2,5);
      cc.beginPath();for(const b of it)K.bagSub(cc,b.x,b.y,b.r,b.sd,sx,sy,0);cc.fillStyle=css(mix(body,LC,.75*rim));cc.fill();
      it.sort((a,b)=>a.y-b.y);
      for(const b of it){if(b.box){cc.save();cc.translate(b.x,b.y+dy);cc.rotate((hsh(b.sd)-.5)*.5);cc.fillStyle=css(K.fog([.2,.15,.1],q0[2],FI));cc.fillRect(-b.r,-b.r*.55,b.r*2,b.r*1.1);
          cc.fillStyle=css(LC,.35*rim);cc.fillRect(-b.r,-b.r*.55,b.r*2,Math.max(1,b.r*.06));cc.restore();continue;}
        K.bagSub(cc,b.x,b.y,b.r,b.sd,sx,sy,dy);cc.beginPath();K.bagSub(cc,b.x,b.y,b.r,b.sd,sx,sy,dy);
        cc.fillStyle=rg(cc,b.x,b.y-b.r*.35,b.r*.05,b.x,b.y,b.r*1.25,[[0,css(mix(body,LC,.14*rim))],[.55,css(body)],[1,css(mul(body,.35))]]);cc.fill();
        if(rim>.12){for(let k=0;k<2;k++){const h=j=>hsh(b.sd*5.1+k*2.3+j),hx=b.x+(h(1)-.5)*b.r*1.2,hy=b.y-b.r*(.3+.25*h(2))+dy,hr=b.r*(.16+.14*h(3));
          cc.save();cc.translate(hx,hy);cc.rotate((h(4)-.5)*1.2);cc.scale(1,.35+.2*h(5));cc.fillStyle=rg(cc,0,0,0,0,0,hr,[[0,css(LC,clamp(rim*(.22+.25*h(6))))],[1,css(LC,0)]]);cc.fillRect(-hr,-hr,hr*2,hr*2);cc.restore();}}}}
    if(nearN)K.blurTo(c,NL,7);
    // лучи из щели
    if(g>.02){for(let i=0;i<5;i++){const x=-.9+i*.45+.08*Math.sin(t*.6+i),a=[x,ROOF-.15*g,zp+.05],b=[x*1.15+.1*(i-2),.35,zp-2.6-i*.25];
        K.beam(c,C,a,b,.16*g,1.0,mix(DAWN,PINK,i%2?.15:.4),.55*g*(.7+.3*Math.sin(t*1.3+i*2)),{op:'lighter'});}}
    // мигалка снаружи: оранжевые всполохи через щель
    if(o.beacon&&g>.02){const ph=(t*1.35)%1,I=Math.pow(Math.max(0,Math.sin(ph*TAU)),3)*o.beacon*g;if(I>.01){const sx=Math.cos(ph*TAU)*.9;
        pool(c,C,[sx,ROOF-.01,zp-.7],[1,0,0],[0,0,1],1.5,ORG,.42*I);pool(c,C,[BX-.01,1.7,zp-.5],[0,0,1],[0,1,0],1.2,ORG,.25*I*(sx>0?1:.3));pool(c,C,[-BX+.01,1.7,zp-.5],[0,0,1],[0,1,0],1.2,ORG,.25*I*(sx<0?1:.3));}}
    // пыль в лучах и капли
    if(o.dust)K.dust(c,C,t,[[-1.1,.2,.4],[1.1,2.1,zp]],260,3,p=>lit(p,o)*1.6,mix(DAWN,[1,1,1],.5),{r:.0035,a:.9});
    c.save();for(let i=0;i<9;i++){const x=-.9+hsh(i*4.4)*1.8,z=.8+hsh(i*2.2)*(zp-1.2),ph=(t*.9+hsh(i*9.9))%1,y=ROOF-.05-ph*ph*ROOF*1.1;if(y<.3)continue;
      const a=P(C,[x,y,z]),b=P(C,[x,y+.12,z]);if(a[2]<.1)continue;const L=lit([x,y,z],o);c.strokeStyle=css(mix(DAWN,[1,1,1],.5),.25+.6*L);c.lineWidth=Math.max(1,C.f/a[2]*.008);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}c.restore();
    if(o.dark)c.fillStyle=`rgba(0,0,0,${o.dark})`,c.fillRect(0,0,W,H);};
  /* ноги в костюме и туфли — передний план от первого лица (лежишь) */
  D.legs=(c,t,o)=>{o=o||{};const L=K.layer('legs');const sw=Math.sin(t*1.7)*4;
    for(const s of [-1,1]){const bx=540+s*150+sw,top=1500,toe=[540+s*235+sw*1.4,1130];
      L.fillStyle=lg(L,bx,H,toe[0],toe[1],[[0,'#06080c'],[.7,'#10151f'],[1,'#1a2232']]);L.beginPath();L.moveTo(bx-s*170,H+20);L.quadraticCurveTo(bx-s*120,top,toe[0]-s*60,toe[1]+90);L.lineTo(toe[0]+s*70,toe[1]+110);L.quadraticCurveTo(bx+s*120,top+80,bx+s*210,H+20);L.closePath();L.fill();
      // туфля: чёрная кожа, блик рассвета
      L.save();L.translate(toe[0],toe[1]+20);L.rotate(s*-.28);L.fillStyle=lg(L,0,-120,0,80,[[0,'#2a2d33'],[.4,'#0b0c0e'],[1,'#030304']]);L.beginPath();L.ellipse(0,-30,78,120,0,0,TAU);L.fill();
      L.fillStyle='rgba(200,215,255,.35)';L.beginPath();L.ellipse(-s*18,-95,22,40,s*.2,0,TAU);L.fill();L.strokeStyle='rgba(0,0,0,.6)';L.lineWidth=5;L.beginPath();L.moveTo(-45,40);L.quadraticCurveTo(0,58,45,40);L.stroke();L.restore();}
    K.blurTo(c,L,o.blur??5);};
  /* ---------- кадры ---------- */
  const sway=(t,a)=>({roll:Math.sin(t*1.9)*1.1*(a||1),bob:Math.sin(t*3.3)*.012*(a||1)});
  function rollDraw(c,deg,f){c.save();c.translate(540,960);c.rotate(deg*Math.PI/180);c.translate(-540,-960);f();c.restore();}
  SC.eyes_truck=(c,lt,d,t)=>{const s=sway(t),C=K.look([.16,1.12+s.bob,.65],[-.05,1.45,4],640);rollDraw(c,s.roll,()=>D.truckIn(c,C,t,{zp:3.6,gap:1}));};
  SC.press=(c,lt,d,t)=>{const k=E.ioS(lt/d),jerk=lt>1?E.outC((lt-1)/.18):0,zp=4.35-.32*k-.12*jerk,s=sway(t,.6),sh=K.shake(lt,[1.02],.018);
    const C=K.look([-.38,1.0+s.bob+sh,1.95+.25*k],[.1,1.38,zp],820);rollDraw(c,s.roll+sh*60,()=>D.truckIn(c,C,t,{zp,gap:.9}));};
  SC.press_close=(c,lt,d,t)=>{const hit=.72,zp=2.95-.16*E.ioS(lt/d)-.16*(lt>hit?E.outC((lt-hit)/.15):0),sh=K.shake(lt,[hit],.03),s=sway(t,.5);
    const C=K.look([.05,1.18+sh,1.25],[0,1.55,zp],720);rollDraw(c,s.roll+sh*80,()=>{D.truckIn(c,C,t,{zp,gap:.72});
      // свет телефона снизу на ближние мешки
      c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,760,1900,20,760,1900,760,[[0,'rgba(150,180,255,.42)'],[1,'rgba(150,180,255,0)']]);c.fillRect(0,1000,W,920);c.restore();
      if(lt>hit){const k=clamp((lt-hit)/.5);K.dust(c,C,t*3,[[-1,1.1,zp-1.2],[1,1.9,zp]],180,11,()=>1-k,[.9,.9,.95],{r:.006,a:.9});}});};
  SC.press_slow=(c,lt,d,t)=>{const zp=2.72-.22*E.ioS(lt/d),s=sway(t,.4),C=K.look([-.3,1.16+s.bob,1.25],[.05,1.5,zp],740);
    rollDraw(c,s.roll,()=>D.truckIn(c,C,t,{zp,gap:.62-.12*lt/d}));};
  SC.eyes_truck2=(c,lt,d,t)=>{const s=sway(t),C=K.look([.16,1.12+s.bob,.75],[-.05,1.42,5],700);rollDraw(c,s.roll,()=>D.truckIn(c,C,t,{zp:3.4,gap:.65}));};
  SC.press2=(c,lt,d,t)=>{const zp=2.9-.25*E.ioS(lt/d),s=sway(t,.6),C=K.look([-.3,1.0+s.bob,1.4],[.1,1.38,zp],800);rollDraw(c,s.roll,()=>D.truckIn(c,C,t,{zp,gap:.6}));};
})();
/* ---------- телефон на весь кадр, три вещи в мусоре, перемотка ---------- */
(()=>{const D=window.D8,K=D.k,SC=D.sc,U=D.u;
  const bgTruck=(c,t,o)=>{const L=K.layer('bgph');const C=K.look(o.E||[.05,1.05,1.6],o.T||[0,1.35,3.3],o.f||760);D.truckIn(L,C,t,Object.assign({zp:3.4,gap:.8},o.w));K.blurTo(c,L,o.blur||11);
    c.fillStyle=`rgba(0,0,0,${o.dim??.35})`;c.fillRect(0,0,W,H);};
  function lidsOpen(c,lt,dur){if(lt>=dur)return;const k=1-E.outC(clamp(lt/dur)),h=H*.5*k+60*k;c.save();c.fillStyle='#000';
    c.beginPath();c.moveTo(-50,-10);c.lineTo(W+50,-10);c.lineTo(W+50,h*.55);c.quadraticCurveTo(540,h*1.25,-50,h*.55);c.closePath();c.fill();
    c.beginPath();c.moveTo(-50,H+10);c.lineTo(W+50,H+10);c.lineTo(W+50,H-h*.55);c.quadraticCurveTo(540,H-h*1.25,-50,H-h*.55);c.closePath();c.fill();c.restore();}
  D.lidsOpen=lidsOpen;
  // телефон в кадре: экран scr, высота hh, наклон, тряска, блик стекла
  function phoneIn(c,scr,t,o){o=o||{};const ph=U.phone(scr),hh=o.h||1540,s=hh/ph.height,w=ph.width*s,jx=Math.sin(t*23)*2.5+(o.jx||0),jy=Math.sin(t*19)*2.5+(o.jy||0);
    c.save();c.fillStyle=rg(c,540,900,50,540,900,900,[[0,'rgba(150,180,255,.22)'],[1,'rgba(150,180,255,0)']]);c.globalCompositeOperation='screen';c.fillRect(0,0,W,H);c.restore();
    c.save();c.translate(540+jx,(o.cy||940)+jy);c.rotate((o.rot??-3.5)*Math.PI/180);c.scale(o.z||1,o.z||1);
    c.fillStyle='rgba(0,0,0,.6)';c.filter='blur(30px)';rr(c,-w/2+20,-hh/2+40,w,hh,90);c.fill();c.filter='none';c.drawImage(ph,-w/2,-hh/2,w,hh);
    // блик рассвета по стеклу
    const bx=-w/2+((t*.35)%1)*w*1.6-w*.3;c.save();rr(c,-w/2+28*s,-hh/2+28*s,w-56*s,hh-56*s,90*s);c.clip();c.globalCompositeOperation='screen';c.fillStyle=lg(c,bx-120,0,bx+120,0,[[0,'rgba(255,230,225,0)'],[.5,'rgba(255,230,225,.13)'],[1,'rgba(255,230,225,0)']]);c.fillRect(-w,-hh,w*2,hh*2);c.restore();
    // кромка света сверху (щель)
    c.strokeStyle='rgba(220,230,255,.45)';c.lineWidth=3;c.beginPath();c.moveTo(-w/2+120*s,-hh/2+2);c.lineTo(w/2-120*s,-hh/2+2);c.stroke();c.restore();}
  SC.phone_dial=(c,lt,d,t)=>{bgTruck(c,t,{});const T=[.06,.3,.54],N=['1','11','112'];let num='',press=null;
    T.forEach((tt,i)=>{if(lt>=tt)num=N[i];if(lt>=tt&&lt<tt+.15)press=N[i].slice(-1);});
    phoneIn(c,U.dialScreen({num,press,crack:5,bat:.04}),t,{z:1+.04*E.ioS(lt/d)});};
  SC.phone_call=(c,lt,d,t)=>{bgTruck(c,t,{w:{zp:2.8,gap:.7}});const sec=3+Math.floor(lt);
    phoneIn(c,U.callScreen({name:'112',sub:'00:0'+sec,crack:5,bat:.03,spk:1,glow:'rgba(120,150,255,.18)'}),t,{z:1+.07*E.ioS(lt/d),rot:-2.5+Math.sin(t*1.3)*.6});};
  SC.junk_phone=(c,lt,d,t)=>{bgTruck(c,t,{w:{zp:2.6,gap:.55},dim:.5});const off=clamp((lt-(d-.25))/.2);
    phoneIn(c,U.callScreen({name:'Вадим',sub:'Абонент недоступен',crack:5,bat:.02,btns:false,glow:'rgba(255,60,60,.12)'}),t,{z:1.03-.03*lt/d,rot:4,cy:960});
    if(off>0){c.fillStyle=`rgba(0,0,0,${off*.85})`;c.fillRect(0,0,W,H);}};
  /* вещь в мусоре крупно: фон — кузов сверху вниз, размыт; вещь — картинка с наклоном; по ней ползёт луч из щели */
  function junk(c,lt,d,t,img,o){const C=K.look([.0,1.02,1.0],[.08,.45,2.0],820),L=K.layer('bgj');D.truckIn(L,C,t,{zp:3.2,gap:o.gap??.85});K.blurTo(c,L,14);
    c.fillStyle='rgba(0,0,0,.25)';c.fillRect(0,0,W,H);const cx=540+(o.dx||0),cy=(o.cy||900)+Math.sin(t*2.1)*3,w=o.w||820,h=w*img.height/img.width,a=(o.rot||-9)*Math.PI/180,sk=o.sk||.12,zz=1+.05*lt/d;
    c.save();c.translate(cx,cy);c.scale(zz,zz);c.rotate(a);c.transform(1,0,sk,.82,0,0);c.fillStyle='rgba(0,0,0,.65)';c.filter='blur(22px)';c.fillRect(-w/2+30,-h/2+40,w,h);c.filter='none';
    c.drawImage(img,-w/2,-h/2,w,h);
    // луч ползёт по вещи
    const bx=lerp(-w*.9,w*.9,(lt/d)*(o.bs||1)+(o.b0||0));c.globalCompositeOperation='screen';c.fillStyle=lg(c,bx-w*.35,0,bx+w*.35,0,[[0,'rgba(255,235,225,0)'],[.5,'rgba(255,235,225,.32)'],[1,'rgba(255,235,225,0)']]);c.fillRect(-w/2,-h/2,w,h);
    c.globalCompositeOperation='source-over';c.fillStyle=lg(c,0,-h/2,0,h/2,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.35)']]);c.fillRect(-w/2,-h/2,w,h);c.restore();
    K.dust(c,K.look([0,0,0],[0,0,1],900),t,[[-.4,-.6,.8],[.4,.6,1.6]],120,9,()=>.8,[1,.95,.9],{r:.0025,a:.6});}
  SC.junk_pass=(c,lt,d,t)=>junk(c,lt,d,t,U.pass(),{w:840,rot:-8,cy:880});
  SC.junk_card=(c,lt,d,t)=>{junk(c,lt,d,t,U.card(),{w:700,rot:12,dx:-40,cy:820,sk:-.1,gap:.6});
    const rc=U.receipt();c.save();c.translate(700,1180);c.rotate(-.28);c.transform(1,0,.15,.85,0,0);c.fillStyle='rgba(0,0,0,.5)';c.filter='blur(16px)';c.fillRect(-160,-270,340,600);c.filter='none';c.drawImage(rc,-150,-285,300,543);c.restore();
    // на «денег» плита закрывает щель: тьма сверху вниз
    const k=E.inQ(clamp((lt-.12)/.45));if(k>0){c.fillStyle=lg(c,0,-200+k*2400-900,0,-200+k*2400,[[0,'rgba(0,0,0,.97)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.fillStyle=`rgba(0,0,0,${(k*.97).toFixed(3)})`;c.fillRect(0,0,W,-200+k*2400-900);}};
  /* перемотка: ролик едет назад всё быстрее, полосы плёнки, «◀◀» */
  SC.rewind=(c,lt,d,t,S)=>{const k=clamp(lt/d),ts=Math.max(.05,S.a-.02-(S.a-.4)*Math.pow(k,1.25)),i=D.idx(ts),src=D.S[i];const x=D.buf(3);
    if(src&&src.id!=='rewind'){(D.sc[src.id]||D.ph)(x,ts-src.a,src.b-src.a,ts,src);}
    c.drawImage(x.canvas,0,0);c.save();c.globalAlpha=.35;c.drawImage(x.canvas,-14,0);c.globalAlpha=.25;c.drawImage(x.canvas,16,6);c.restore();
    for(let j=0;j<7;j++){const y=((hsh(j*3.1+Math.floor(t*30)*.13)*H)|0),hh=6+hsh(j*7)*40;c.drawImage(x.canvas,0,y,W,hh,(hsh(j*5+t)-.5)*60,y,W,hh);
      c.fillStyle=`rgba(255,255,255,${(.05+.1*hsh(j*9+t)).toFixed(3)})`;c.fillRect(0,y,W,2);}
    c.fillStyle='rgba(255,255,255,.08)';c.fillRect(0,((t*2400)%H),W,40);
    txt(c,'◀◀',120,150,{font:'900 64px Mont',fill:'#fff',align:'left',a:.9,shadow:'rgba(0,0,0,.6)'});
    const tt=ts;txt(c,'0:'+String(Math.floor(tt)).padStart(2,'0'),300,150,{font:'700 44px JBM',fill:'rgba(255,255,255,.85)',align:'left'});
    if(k>.82){c.fillStyle=`rgba(255,245,235,${E.inQ((k-.82)/.18).toFixed(3)})`;c.fillRect(0,0,W,H);}};
  // первый кадр ролика: веки открываются
  const e0=SC.eyes_truck;SC.eyes_truck=(c,lt,d,t,S)=>{const x=D.buf(4);e0(x,lt,d,t,S);const bl=10*(1-E.outC(clamp(lt/.7)));if(bl>.3){c.filter=`blur(${bl.toFixed(1)}px)`;}c.drawImage(x.canvas,0,0);c.filter='none';lidsOpen(c,lt,.6);};
})();
