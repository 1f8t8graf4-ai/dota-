"use strict";
/* Люди v11 (01.12, «Духless», ролик под Династию). Как в «Александре»: простые иконки, мелко в кадре, сильный свет.
   Голова — круг (в профиль — бугорок носа и точка глаза), руки и ноги — толстые капсулы без локтей, манжет и пальцев,
   без ушей и губ. Объём даёт свет сцены: тёмная заливка, мягкий градиент к свету и светлая кромка (контровой).
   MAN.draw(c,x,y,h,o): x,y — точка между стоп на полу, h — рост в px.
     o.who: max|vadim|misha|chief|yulia|lyosha|clown; o.view: back|side (side — лицом вправо, o.flip — влево)
     o.walk — фаза шага 0..1; o.gest — 'palm' (рука вперёд ладонью вверх), 'call' (рука к уху), o.ga — сила жеста 0..1;
     o.bow 0..1; o.bend 0..1 — наклон вперёд от бедра (в профиль); o.bag 1 (сумка через плечо), o.drop 0..1; o.L — {d:[x,y] к свету, rim:цвет, ra, rw (px), back:true — кромка по всему краю, ka, tint:[цвет,доля]}
     o.refl — доля отражения на полу, o.shadow — тень. */
const MAN=(()=>{
  const P={
    max:  {cl:'#1f232b',cl2:'#1f232b',lg:'#1b1e25',sk:'#c39178',hr:'#231a16',hair:'short',sh:'#0e0f12'},
    vadim:{cl:'#3b4352',cl2:'#3b4352',lg:'#2f3644',sk:'#d1a089',hr:'#d6be86',hair:'comb',sh:'#121317'},
    misha:{cl:'#e7e4dd',cl2:'#e7e4dd',lg:'#1d1e23',sk:'#cf9b80',hr:null,hair:'bald',sh:'#0e0f12'},
    chief:{cl:'#1c1e24',cl2:'#1c1e24',lg:'#18191e',sk:'#c99a82',hr:'#b9b8b4',hair:'short',sh:'#0e0f12'},
    yulia:{cl:'#3c4a3a',cl2:'#3c4a3a',lg:'#28324a',sk:'#d8a990',hr:'#26190f',hair:'long',sh:'#1a1514',k:.93},
    lyosha:{cl:'#8db2c6',cl2:'#8db2c6',lg:'#7fa2b6',sk:'#e2b7a2',hr:null,hair:'bald',sh:'#5a6c78',child:1,k:.62},
    clown:{cl:'#e3bb2a',cl2:'#d8352a',lg:'#d8352a',sk:'#f2eee8',hr:'#d8352a',hair:'wig',sh:'#c8261c',dots:1}};
  const buf={};const B=(k,w,h)=>{let c=buf[k];if(!c||c.width<w||c.height<h){c=document.createElement('canvas');c.width=Math.max(w,c?c.width:0);c.height=Math.max(h,c?c.height:0);buf[k]=c;}
    const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.clearRect(0,0,c.width,c.height);return x;};
  const TA=Math.PI*2;
  function cap(g,pts,w,col){g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)g.lineTo(pts[i][0],pts[i][1]);g.stroke();}
  function dot(g,x,y,r,col){g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,TA);g.fill();}
  function rr(g,x0,y0,x1,y1,r,col){g.fillStyle=col;g.beginPath();g.roundRect(x0,y0,x1-x0,y1-y0,r);g.fill();}
  // фигура в единицах (рост 1000, пол y=0). m — маска: всё белым
  function paint(g,o,m){const p=P[o.who||'max'],W=v=>m?'#fff':v,TAU=TA,ph=o.walk,wk=ph!==undefined,ch=p.child;
    const hr=ch?90:74,hy=ch?-905:-928,sh=ch?-780:-850,hip=ch?-440:-470;
    const sw=wk?Math.sin(ph*TAU):0,bob=wk?-10*Math.abs(Math.cos(ph*TAU)):0,bow=(o.bow||0);
    g.save();g.translate(0,bob);
    if(o.view==='side'){
      // ноги: бедро → колено → щиколотка, шаг — маятником
      const leg=(s,col)=>{const a=wk?s*sw*.42:0,kn=wk?Math.max(0,-s*Math.cos(ph*TAU))*.5:0,hx=0,hy2=hip+20,L1=ch?220:230,L2=ch?220:236;
        const kx=hx+Math.sin(a)*L1,ky=hy2+Math.cos(a)*L1,ax=kx+Math.sin(a-kn)*L2,ay=ky+Math.cos(a-kn)*L2;
        cap(g,[[hx,hy2],[kx,ky],[ax,Math.min(ay,-30)]],ch?70:86,W(col));rr(g,ax-34,Math.min(ay,-30)-12,ax+70,Math.min(ay,-30)+30,18,W(p.sh));};
      leg(-1,m?'#fff':shade(p.lg,-.25));leg(1,p.lg);
      // наклон вперёд от бедра (o.bend 0..1): корпус, голова и руки поворачиваются, руки висят к полу
      const bd=(o.bend||0)*1.15;if(bd){g.save();g.translate(0,hip+20);g.rotate(bd);g.translate(0,-(hip+20));}
      // дальняя рука
      const arm=(near)=>{const s=near?1:-1,a=wk?-s*sw*.5:0;let pts;
        if(near&&o.gest==='palm'){const k=o.ga??1;pts=[[6,sh+40],[lp(10+Math.sin(a)*120,-6,k),lp(sh+40+Math.cos(a)*170,sh+250,k)],[lp(18+Math.sin(a)*330,190,k),lp(sh+40+Math.cos(a)*350,sh+232-40*(o.fl||0),k)]];}
        else if(near&&o.gest==='call'){const k=o.ga??1;pts=[[6,sh+40],[lp(10,40,k),lp(sh+220,sh+150,k)],[lp(14,52,k),lp(sh+380,hy+20,k)]];}
        else{const b=a+bd,L2=near&&bd?380:340;pts=[[6,sh+40],[10+Math.sin(b)*170,sh+40+Math.cos(b)*170],[18+Math.sin(b*1.05)*L2,sh+40+Math.cos(b*1.05)*L2]];}
        cap(g,pts,ch?58:70,W(near?p.cl2:shade(p.cl2,-.3)));const e=pts[pts.length-1];dot(g,e[0],e[1],ch?27:33,W(near?p.sk:shade(p.sk,-.3)));};
      arm(false);
      // туловище
      g.fillStyle=W(p.cl);g.beginPath();g.moveTo(-82,sh+16);g.quadraticCurveTo(-88,sh-22,-30,sh-26);g.lineTo(40,sh-24);g.quadraticCurveTo(96,sh-6,92,sh+70);g.quadraticCurveTo(86,sh+200,76,hip+30);g.quadraticCurveTo(0,hip+58,-74,hip+30);g.quadraticCurveTo(-92,sh+200,-82,sh+16);g.closePath();g.fill();
      if(p.dots&&!m)for(let i=0;i<7;i++)dot(g,-40+80*((i*37)%100)/100,sh+30+i*55,9,'#d8352a');
      if(o.bag){const bs=wk?Math.sin(ph*TAU*2)*6:0,dr=o.drop||0;if(dr<.4)cap(g,[[-10,sh-6],[30,hip-40]],12,W('#0b0c0e'));rr(g,-70+bs,lp(hip-70,-80,dr*dr),20+bs,lp(hip+10,0,dr*dr),18,W('#121317'));}
      // шея и голова: круг, бугорок носа, точка глаза
      g.save();g.translate(0,bow*14);g.rotate(bow*.18);
      rr(g,-22,hy+hr-16,28,sh,10,W(p.sk));
      dot(g,8,hy,hr,W(p.sk));g.fillStyle=W(p.sk);g.beginPath();g.moveTo(8+hr*.92,hy-10);g.quadraticCurveTo(8+hr*1.16,hy+6,8+hr*.9,hy+16);g.fill();
      hairSide(g,p,hy,hr,W);
      if(!m){dot(g,8+hr*.55,hy-hr*.08,ch?7:6,'#120c0a');}
      g.restore();
      arm(true);if(bd)g.restore();
    }else{ // со спины
      const leg=(s)=>{const u=wk?((ph+(s<0?0:.5))%1):0,lf=wk&&u>.5?Math.sin((u-.5)*2*Math.PI):0,ax=s*(ch?34:42)-s*lf*8,ay=-36-lf*40;
        cap(g,[[s*(ch?38:48),hip+16],[ax,ay]],ch?70:82,W(p.lg));rr(g,ax-30,ay-14,ax+30,ay+26,14,W(p.sh));if(lf>.08&&!m){g.fillStyle=`rgba(150,140,130,${.45*lf})`;g.fillRect(ax-26,ay+10,52,8);}};
      if(!wk||sw>0){leg(1);leg(-1);}else{leg(-1);leg(1);}
      g.fillStyle=W(p.cl);g.beginPath();g.moveTo(-40,sh-10);g.quadraticCurveTo(-128,sh-8,-134,sh+56);g.lineTo(-108,hip+40);g.quadraticCurveTo(0,hip+66,108,hip+40);g.lineTo(134,sh+56);g.quadraticCurveTo(128,sh-8,40,sh-10);g.closePath();g.fill();
      if(p.dots&&!m)for(let i=0;i<9;i++)dot(g,-80+160*((i*29)%100)/100,sh+40+(i%5)*70,10,'#d8352a');
      if(o.bag){const bs=wk?Math.sin(ph*TAU*2)*6:0,dr=o.drop||0;if(dr<.4){cap(g,[[-80,sh+4],[96,hip-30]],14,W('#0b0c0e'));}rr(g,94+bs,lp(hip-90,-96,dr*dr),206+bs,lp(hip+6,0,dr*dr),20,W('#121317'));}
      for(const s of [-1,1]){const a=wk?s*sw*.06:0,e=[s*(ch?112:138)+Math.sin(a)*40,(ch?hip-20:hip-6)-(wk?s*sw*14:0)];cap(g,[[s*(ch?92:114),sh+44],e],ch?58:68,W(p.cl2));dot(g,e[0],e[1]+8,ch?27:32,W(p.sk));}
      g.save();g.translate(0,bow*16);
      rr(g,-28,hy+hr-16,28,sh,10,W(p.sk));dot(g,0,hy,hr,W(p.sk));hairBack(g,p,hy,hr,W);
      g.restore();}
    g.restore();}
  function hairSide(g,p,hy,hr,W){if(!p.hr)return;g.fillStyle=W(p.hr);g.beginPath();
    if(p.hair==='long'){g.arc(8,hy,hr*1.06,Math.PI*.92,Math.PI*2.06);g.lineTo(8+hr*.4,hy-hr*.6);g.quadraticCurveTo(-20,hy-hr*.3,-hr*.7,hy+hr*1.9);g.lineTo(-hr*1.25,hy+hr*1.7);g.quadraticCurveTo(-hr*1.25,hy+hr*.4,8-hr*1.05,hy);}
    else if(p.hair==='wig'){for(let i=0;i<7;i++){const a=Math.PI*(.75+i*.18);g.moveTo(8+Math.cos(a)*hr*1.25,hy+Math.sin(a)*hr*1.1);g.arc(8+Math.cos(a)*hr*1.05,hy+Math.sin(a)*hr*.95,hr*.42,0,TA);}}
    else{g.arc(8,hy,hr*1.04,Math.PI*.95,Math.PI*1.98);g.quadraticCurveTo(8+hr*.3,hy-hr*.55,8-hr*.15,hy-hr*.45);g.quadraticCurveTo(8-hr*.6,hy-hr*.2,8-hr*.9,hy+hr*.45);}
    g.closePath();g.fill();}
  function hairBack(g,p,hy,hr,W){if(!p.hr)return;g.fillStyle=W(p.hr);g.beginPath();
    if(p.hair==='long'){g.arc(0,hy,hr*1.08,Math.PI,TA);g.lineTo(hr*1.1,hy+hr*2.1);g.quadraticCurveTo(0,hy+hr*2.4,-hr*1.1,hy+hr*2.1);}
    else if(p.hair==='wig'){for(let i=0;i<8;i++){const a=Math.PI*(.85+i*.19);g.moveTo(Math.cos(a)*hr*1.2,hy+Math.sin(a)*hr*1.05);g.arc(Math.cos(a)*hr,hy+Math.sin(a)*hr*.9,hr*.45,0,TA);}}
    else{g.arc(0,hy,hr*1.04,Math.PI*.9,Math.PI*2.1);g.quadraticCurveTo(0,hy+hr*1.05,-hr*1.0,hy+hr*.4);}
    g.closePath();g.fill();}
  function shade(h,k){const n=parseInt(h.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const f=v=>Math.round(k>0?v+(255-v)*k:v*(1+k));return `rgb(${f(r)},${f(g)},${f(b)})`;}
  function draw(c,x,y,h,o={}){const p=P[o.who||'max'],L=o.L||{d:[0,-1],rim:'#ffffff',ra:.8,rw:3,ka:.3},hh=h*(p.k||1),k=hh/1000;
    const bw=Math.ceil(hh*1.1)+60,bh=Math.ceil(hh*1.25)+60,ox=bw/2,oy=bh-30,fl=(o.flip?-1:1);
    const A=B('A',bw,bh),M=B('M',bw,bh),R=B('R',bw,bh);
    for(const [g,m] of [[A,0],[M,1]]){g.save();g.translate(ox,oy);g.scale(k*fl,k);paint(g,o,m);g.restore();}
    // мягкий градиент к свету и общий оттенок сцены
    A.globalCompositeOperation='source-atop';const d=L.d,cx=ox,cy=oy-hh*.5,Rr=hh*.6;
    const gr=A.createLinearGradient(cx+d[0]*Rr,cy+d[1]*Rr,cx-d[0]*Rr,cy-d[1]*Rr);gr.addColorStop(0,`rgba(255,255,255,${L.ka??.25})`);gr.addColorStop(.5,'rgba(255,255,255,0)');gr.addColorStop(1,`rgba(0,0,0,${L.sa??.45})`);
    A.fillStyle=gr;A.fillRect(0,0,bw,bh);if(L.tint){A.fillStyle=L.tint[0];A.globalAlpha=L.tint[1];A.fillRect(0,0,bw,bh);A.globalAlpha=1;}
    // кромка: маска минус маска, сдвинутая от света
    const rw=Math.max(1.5,(L.rw??3)*Math.max(.6,hh/600)),dirs=L.back?[[0,-1],[-1,-.2],[1,-.2]]:[d];
    R.drawImage(M.canvas,0,0);R.globalCompositeOperation='source-in';R.fillStyle=L.rim;R.fillRect(0,0,bw,bh);R.globalCompositeOperation='destination-out';
    const Mi=B('Mi',bw,bh);Mi.drawImage(M.canvas,0,0);for(const dd of dirs){Mi.globalCompositeOperation='source-in';Mi.drawImage(M.canvas,-dd[0]*rw,-dd[1]*rw);}
    R.drawImage(Mi.canvas,0,0);
    c.save();if(o.shadow!==0){c.save();c.globalAlpha=o.shadow??.5;c.filter=`blur(${Math.max(2,hh*.012).toFixed(1)}px)`;c.fillStyle='#000';c.beginPath();c.ellipse(x,y+2,hh*.17,hh*.025,0,0,TA);c.fill();c.restore();}
    if(o.refl){c.save();c.globalAlpha=o.refl;c.filter=`blur(${Math.max(1.5,hh*.006).toFixed(1)}px)`;c.translate(x,y);c.scale(1,-1);c.drawImage(A.canvas,0,0,bw,bh,-ox,-oy,bw,bh);c.restore();}
    if(o.blur)c.filter=`blur(${o.blur.toFixed(1)}px)`;
    c.drawImage(A.canvas,0,0,bw,bh,x-ox,y-oy,bw,bh);c.globalAlpha=L.ra??.85;c.filter=`blur(${Math.max(.6,rw*.35).toFixed(1)}px)`;c.drawImage(R.canvas,0,0,bw,bh,x-ox,y-oy,bw,bh);c.restore();}
  return {draw,P};
})();
