"use strict";
/* kit7 — вещи «Духless» на уровне v15 / DL_EN (01.12; Андрей: «все детали на предметах должны быть проработаны до мелочей»,
   «в v15 чувствуешь предмет, будто это 3D-модель, сделанная художником»). Всё 2D-код на canvas, как v15:
   один свет, тёмный фон, плавный объём градиентами, острый блик, фактура (шум, шлифовка, бумага), мягкая контактная тень,
   отражение в столе, дымка и боке. Рук нет нигде — вещи двигаются сами (договор DL_EN / v10 — так принято).
   Нужны dlx5a (cam3, texPlane, slab, beam, dust, bokeh, noiseTex, LG, RG, RR, PP, tx…) и lib.js. */
const K7={};
K7.B={};K7.buf=(k,w=W,h=H)=>{let c=K7.B[k];if(!c||c.width!==w||c.height!==h){c=mkc(w,h);K7.B[k]=c;}const x=c.getContext('2d');reset(x);x.clearRect(0,0,w,h);return x;};
K7.e=(t,a,d)=>eio(cl((t-a)/d));
// мягкая контактная тень (эллипс)
K7.contact=(c,x,y,rx,ry,a=.55)=>{c.save();c.translate(x,y);c.scale(1,ry/rx);c.fillStyle=RG(c,0,0,0,rx,[[0,`rgba(0,0,0,${a})`],[.55,`rgba(0,0,0,${a*.45})`],[1,'rgba(0,0,0,0)']]);c.fillRect(-rx,-rx,2*rx,2*rx);c.restore();};
// бумага: тон, волокна, пятна, тёплые края
K7.paper=(key,w,h,base='#f2ede2')=>cache('k7p'+key,w,h,(x)=>{x.fillStyle=base;x.fillRect(0,0,w,h);
  x.globalAlpha=.16;x.fillStyle=x.createPattern(noiseTex('pap',256,256,9,3),'repeat');x.fillRect(0,0,w,h);x.globalAlpha=1;
  const r=rng(w+h);for(let i=0;i<(w*h)/700;i++){x.fillStyle=`rgba(110,90,60,${.025+.03*r()})`;x.fillRect(r()*w,r()*h,1+r()*2.5,1);}
  x.fillStyle=RG(x,w/2,h/2,Math.min(w,h)*.35,Math.max(w,h)*.8,[[0,'rgba(0,0,0,0)'],[1,'rgba(120,90,40,.16)']]);x.fillRect(0,0,w,h);});
// пар над чашкой
K7.steam=(c,t,x,y,o={})=>{const S=smokeSprites(),n=o.n||12,life=o.life||3.2;c.save();c.globalCompositeOperation='screen';
  for(let i=0;i<n;i++){const age=((t/life+H1(i*1.37+(o.seed||1)))%1+1)%1,rise=(o.rise||220)*Math.pow(age,.85),sw=n1(i*3.7+t*.4)*(o.sway||22)*age;
    const r=lp(o.r0||14,o.r1||90,Math.pow(age,.8)),a=(o.a??.22)*Math.pow(Math.sin(Math.PI*Math.min(1,age*1.1)),1.3);if(a<.004)continue;
    c.globalAlpha=a;c.save();c.translate(x+sw,y-rise);c.rotate(H1(i)*TAU+t*.2);c.drawImage(S[i%4],-r,-r,2*r,2*r);c.restore();}c.restore();};
// рукописный текст (Caveat), с лёгкой неровностью
K7.hand=(c,s,x,y,o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);tx(c,s,0,0,{f:'C',w:o.w||700,s:o.s||60,c:o.c||'#c21d24',al:o.al||'left',a:o.a??1});c.restore();};
// маркер: незамкнутый овал вокруг (cx,cy), k — сколько нарисовано
K7.circleInk=(c,cx,cy,rx,ry,k,o={})=>{if(k<=0)return;c.save();c.strokeStyle=o.c||'rgba(200,20,30,.9)';c.lineWidth=o.lw||7;c.lineCap='round';c.lineJoin='round';c.beginPath();
  const n=40,a0=-2.2,turn=TAU*1.1;for(let i=0;i<=n*k;i++){const a=a0+turn*i/n,rr=1+.07*Math.sin(i*.9)+(i/n)*.08;const px=cx+Math.cos(a)*rx*rr,py=cy+Math.sin(a)*ry*rr;i?c.lineTo(px,py):c.moveTo(px,py);}c.stroke();c.restore();};

/* ======================= iPhone 4S (2012): стекло спереди, стальной обод, кнопка «Домой» ======================= */
// лицевая сторона как текстура (для slab); scr(cc,sx,sy,sw,sh) — экран. Пропорции 4S: 58,6 × 115,2 мм, экран 2:3
K7.PHW=400;K7.PHH=786;
K7.phoneFace=(key,scr,o={})=>{const w=K7.PHW,h=K7.PHH,x=K7.buf('pf'+key,w,h);
  x.fillStyle='#050608';x.fillRect(0,0,w,h);
  const sw=w*.845,sh=sw*1.5,sx=(w-sw)/2,sy=h*.152;
  x.save();x.beginPath();x.rect(sx,sy,sw,sh);x.clip();if(scr)scr(x,sx,sy,sw,sh);else{x.fillStyle='#020203';x.fillRect(sx,sy,sw,sh);}x.restore();
  x.strokeStyle='rgba(0,0,0,.9)';x.lineWidth=3;x.strokeRect(sx,sy,sw,sh);
  // динамик и камера
  x.fillStyle='#16181c';RR(x,w/2-40,h*.072,80,13,6.5);x.fill();x.strokeStyle='rgba(120,130,150,.35)';x.lineWidth=1.5;x.stroke();
  x.globalAlpha=.5;for(let i=0;i<14;i++){x.fillStyle='#2a2e36';x.fillRect(w/2-34+i*5,h*.072+4,2,5);}x.globalAlpha=1;
  x.fillStyle=RG(x,w/2-1,h*.043-1,0,7,[[0,'#3a4a7a'],[.5,'#10142a'],[1,'#050608']]);x.beginPath();x.arc(w/2,h*.043,7,0,TAU);x.fill();
  // кнопка «Домой»: вогнутая, квадратик внутри
  const hy=sy+sh+(h-sy-sh)/2,hr=w*.087;x.fillStyle=RG(x,w/2,hy+hr*.35,0,hr,[[0,'#24262b'],[.8,'#0d0e11'],[1,'#3a3d44']]);x.beginPath();x.arc(w/2,hy,hr,0,TAU);x.fill();
  x.strokeStyle='rgba(170,178,190,.45)';x.lineWidth=2;x.stroke();x.strokeStyle='rgba(210,214,222,.55)';x.lineWidth=2.4;RR(x,w/2-hr*.34,hy-hr*.34,hr*.68,hr*.68,hr*.15);x.stroke();
  // стекло: косой блик и лёгкие отпечатки
  x.globalCompositeOperation='screen';x.fillStyle=LG(x,0,0,w,h*.7,[[0,'rgba(255,255,255,0)'],[.38,'rgba(255,255,255,0)'],[.44,`rgba(255,255,255,${o.gl??.12})`],[.52,'rgba(255,255,255,.03)'],[1,'rgba(255,255,255,0)']]);x.fillRect(0,0,w,h);
  x.globalAlpha=.035;x.drawImage(noiseTex('fp',256,256,5,3),0,0,w,h);x.globalAlpha=1;x.globalCompositeOperation='source-over';
  return x.canvas;};
// телефон на поверхности y=Y в мире cam3: центр (x,z), поворот a, ширина w (единицы мира)
K7.phone3=(c,cam,o)=>{const w=o.w,d=w*1.966,h=w*.159,face=o.face;
  const sl={x:o.x,z:o.z,w,d,h,r:w*.16,a:o.a||0,top:face,side0:'#2c3138',side1:'#eef1f5',shOff:o.shOff||[w*.06,0,-w*.1],nx:5,ny:9,light:o.light||[-.55,.8]};
  const camY={P:(x,y,z)=>cam.P(x,(o.Y||0)+y,z),o:cam.o};
  slabShadow(c,camY,sl,o.sb||w*.09,o.sa??.62);const T=slab(c,camY,sl);
  // стальной обод: светлая кромка по контуру крышки
  c.save();c.strokeStyle='rgba(235,240,248,.55)';c.lineWidth=Math.max(1.5,w*.012*cam.P(o.x,o.Y||0,o.z)[3]);PP(c,T);c.stroke();c.restore();
  if(o.sheenK!=null)sheen(c,T,o.sheenK,o.sheenA??.22,1.15,.12);
  return T;};
// подсветка экрана на столе
K7.screenGlow=(c,x,y,r,col,a)=>{c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,y,0,r,[[0,rgba(col,a)],[.5,rgba(col,a*.35)],[1,rgba(col,0)]]);c.fillRect(x-r,y-r,2*r,2*r);c.restore();};
// экраны iOS 6
K7.status=(x,sx,sy,sw,col='#fff',clock='09:14',bat=.87)=>{const s=sw/640;x.fillStyle='rgba(0,0,0,.35)';x.fillRect(sx,sy,sw,40*s);
  tx(x,'Мегафон',sx+12*s,sy+29*s,{f:'M',w:700,s:22*s,c:col,al:'left'});tx(x,clock,sx+sw/2,sy+29*s,{f:'M',w:700,s:23*s,c:col});
  x.strokeStyle=col;x.lineWidth=2*s;x.strokeRect(sx+sw-62*s,sy+12*s,44*s,18*s);x.fillStyle=col;x.fillRect(sx+sw-60*s,sy+14*s,40*s*bat,14*s);x.fillRect(sx+sw-17*s,sy+17*s,3*s,8*s);};
K7.lockBg=(x,sx,sy,sw,sh,c1='#0b1a33',c2='#05080f')=>{x.fillStyle=LG(x,0,sy,0,sy+sh,[[0,c1],[1,c2]]);x.fillRect(sx,sy,sw,sh);
  x.globalAlpha=.25;for(let i=0;i<7;i++){x.fillStyle=RG(x,sx+sw*H1(i*3.1),sy+sh*(.3+.6*H1(i*5.3)),0,sw*.4,[[0,'rgba(90,140,255,.5)'],[1,'rgba(90,140,255,0)']]);x.fillRect(sx,sy,sw,sh);}x.globalAlpha=1;};
// уведомление на экране блокировки: значок, имя, текст, «сейчас»
K7.notif=(x,sx,y,sw,o)=>{const s=sw/640,h=118*s;x.fillStyle='rgba(18,22,30,.82)';RR(x,sx+14*s,y,sw-28*s,h,18*s);x.fill();x.strokeStyle='rgba(255,255,255,.12)';x.lineWidth=1.5*s;x.stroke();
  x.fillStyle=o.ic||'#2bb34a';RR(x,sx+30*s,y+22*s,64*s,64*s,14*s);x.fill();x.fillStyle=LG(x,0,y+22*s,0,y+86*s,[[0,'rgba(255,255,255,.35)'],[.5,'rgba(255,255,255,0)']]);RR(x,sx+30*s,y+22*s,64*s,64*s,14*s);x.fill();
  tx(x,o.g||'✉',sx+62*s,y+68*s,{f:'M',w:800,s:34*s,c:'#fff'});
  tx(x,o.a,sx+112*s,y+48*s,{f:'M',w:800,s:28*s,c:'#fff',al:'left'});tx(x,o.b,sx+112*s,y+88*s,{f:'M',w:500,s:25*s,c:'rgba(255,255,255,.82)',al:'left'});
  tx(x,o.t||'сейчас',sx+sw-34*s,y+48*s,{f:'M',w:600,s:20*s,c:'rgba(255,255,255,.55)',al:'right'});return h;};

/* ======================= хрустальный стакан с виски (вид сбоку, камера чуть выше стола) ======================= */
// o: x, yb — центр дна на столе, R — радиус у края, h — высота, lvl — уровень (0..1), t, ice, light (−1 — свет слева), tint
K7.tumbler=(c,o)=>{const R=o.R,h=o.h,x=o.x,yb=o.yb,ey=o.ey??.2,Rb=R*.93,hb=h*.17,top=yb-h,inB=yb-hb,lv=lp(inB,top+h*.06,o.lvl??.42),t=o.t||0,L=o.light??-1;
  const amb=o.tint||'#c26a1c',deep=o.deep||'#5a2608';
  const sil=()=>{c.beginPath();c.moveTo(x-R,top);c.lineTo(x-Rb,yb);c.ellipse(x,yb,Rb,Rb*ey,0,Math.PI,0,true);c.lineTo(x+R,top);c.ellipse(x,top,R,R*ey,0,0,Math.PI,true);c.closePath();};
  // каустика и тень на столе: свет проходит сквозь виски — янтарное пятно в сторону от света
  c.save();c.globalCompositeOperation='screen';c.translate(x-L*R*1.25,yb+R*ey*.6);c.scale(1,.32);c.fillStyle=RG(c,0,0,0,R*1.5,[[0,rgba('#ffb04a',.5)],[.4,rgba('#ff8a2a',.22)],[1,'rgba(255,120,40,0)']]);c.fillRect(-R*1.6,-R*1.6,R*3.2,R*3.2);c.restore();
  K7.contact(c,x-L*R*.25,yb+2,Rb*1.25,Rb*ey*1.4,.6);
  // задняя стенка: тёмное стекло, сквозь неё — фон чуть светлее
  c.save();sil();c.clip();c.fillStyle='rgba(20,22,30,.16)';c.fillRect(x-R-4,top-R,2*R+8,h+R*2);c.fillStyle=LG(c,x-R,0,x+R,0,L<0?[[0,'rgba(255,255,255,.10)'],[.35,'rgba(255,255,255,.02)'],[.75,'rgba(0,0,0,.10)'],[1,'rgba(0,0,0,.22)']]:[[0,'rgba(0,0,0,.22)'],[.25,'rgba(0,0,0,.10)'],[.65,'rgba(255,255,255,.02)'],[1,'rgba(255,255,255,.10)']]);c.fillRect(x-R-4,top-R,2*R+8,h+R*2);
  // жидкость
  c.save();c.beginPath();c.moveTo(x-R*.9,lv);c.lineTo(x-Rb*.9,inB);c.ellipse(x,inB,Rb*.9,Rb*.9*ey,0,Math.PI,0,true);c.lineTo(x+R*.9,lv);c.ellipse(x,lv,R*.9,R*.9*ey,0,0,Math.PI,true);c.closePath();c.clip();
  c.fillStyle=LG(c,0,lv,0,inB+R*ey,[[0,mixc(amb,'#ffd28a',.25)],[.55,amb],[1,deep]]);c.fillRect(x-R,lv-R*ey,2*R,inB-lv+2*R*ey);
  c.fillStyle=LG(c,x-R,0,x+R,0,[[0,'rgba(40,10,0,.55)'],[.22,'rgba(40,10,0,0)'],[.6,'rgba(255,200,120,.18)'],[.85,'rgba(40,10,0,.15)'],[1,'rgba(40,10,0,.6)']]);c.fillRect(x-R,lv-R,2*R,h+R);
  // свечение внутри (свет сзади-сбоку)
  c.globalCompositeOperation='screen';c.fillStyle=RG(c,x+L*R*.25,lp(lv,inB,.55),0,R*.9,[[0,'rgba(255,190,90,.55)'],[1,'rgba(255,150,60,0)']]);c.fillRect(x-R,lv-R,2*R,h+R);c.restore();
  // лёд: кубики с прозрачными гранями
  const ice=o.ice??3;for(let i=0;i<ice;i++){const s=R*(.46-.06*i),ix=x+(i===0?-.28:i===1?.3:.02)*R,iy=lv-s*.28+Math.sin(t*1.7+i)*s*.04+(i===2?-s*.35:0),a=.3*i-.25+Math.sin(t*.9+i)*.05;
    c.save();c.translate(ix,iy);c.rotate(a);c.fillStyle='rgba(255,236,205,.18)';RR(c,-s/2,-s/2,s,s,s*.22);c.fill();c.strokeStyle='rgba(255,250,240,.75)';c.lineWidth=Math.max(1,R*.018);c.stroke();
    c.fillStyle='rgba(255,255,255,.55)';RR(c,-s*.36,-s*.38,s*.18,s*.62,s*.08);c.fill();c.fillStyle='rgba(255,170,90,.25)';RR(c,-s/2,s*.06,s,s*.44,s*.2);c.fill();c.restore();}
  // поверхность виски: светлая линза с бликом
  c.fillStyle=rgba('#ffd9a0',.35);c.beginPath();c.ellipse(x,lv,R*.9,R*.9*ey,0,0,TAU);c.fill();c.strokeStyle='rgba(255,236,200,.7)';c.lineWidth=Math.max(1,R*.02);c.beginPath();c.ellipse(x,lv,R*.9,R*.9*ey,0,Math.PI*1.05,Math.PI*1.95);c.stroke();
  // толстое дно: преломление, светлая полоса, внутренний блик
  c.fillStyle=LG(c,0,inB-R*ey,0,yb+R*ey,[[0,'rgba(255,220,170,.10)'],[.4,'rgba(255,255,255,.22)'],[1,'rgba(120,130,150,.25)']]);c.beginPath();c.ellipse(x,inB,Rb*.9,Rb*.9*ey,0,0,TAU);c.lineTo(x+Rb,yb);c.ellipse(x,yb,Rb,Rb*ey,0,0,Math.PI);c.lineTo(x-Rb*.9,inB);c.fill();
  c.fillStyle='rgba(255,200,130,.35)';c.beginPath();c.ellipse(x+L*R*.15,yb-hb*.45,Rb*.55,Rb*ey*.55,0,0,TAU);c.fill();
  // грани хрусталя: вертикальные полосы свет/тень
  const nf=7;for(let i=0;i<nf;i++){const u0=-1+2*i/nf,u1=-1+2*(i+1)/nf,xs=v=>x+Math.sin(v*Math.PI/2)*R,mid=(u0+u1)/2,ls=cl(.5-.5*mid*(L<0?1:-1));
    c.fillStyle=i%2?`rgba(255,255,255,${.02+.07*ls})`:`rgba(8,10,18,${.03+.07*(1-ls)})`;c.fillRect(xs(u0),top+R*ey*.6,xs(u1)-xs(u0),h-R*ey*.6);
    if(ls>.45){c.fillStyle=`rgba(255,255,255,${.12+.25*ls})`;c.fillRect(xs(u0)-.6,top+R*ey,Math.max(1,R*.012),h*.86);}}
  c.restore();
  // блики: широкий мягкий со стороны света, узкий острый, рефлекс с другой стороны
  c.save();sil();c.clip();c.globalCompositeOperation='screen';
  const bx=x+L*R*.62;c.fillStyle=LG(c,bx-R*.16,0,bx+R*.16,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.55)'],[1,'rgba(255,255,255,0)']]);c.fillRect(bx-R*.2,top+R*ey,R*.4,h-R*ey*1.5);
  c.fillStyle='rgba(255,255,255,.85)';c.fillRect(x+L*R*.8-R*.02,top+R*ey*1.2,R*.04,h*.7);
  c.fillStyle=LG(c,x-L*R*.9,0,x-L*R*.7,0,[[0,'rgba(255,190,120,.0)'],[.5,'rgba(255,190,120,.4)'],[1,'rgba(255,190,120,0)']]);c.fillRect(x-L*R*.95,top+R*ey,R*.3,h);
  c.restore();
  // край: тонкое кольцо со светом
  c.strokeStyle='rgba(235,242,255,.65)';c.lineWidth=Math.max(1.2,R*.025);c.beginPath();c.ellipse(x,top,R,R*ey,0,0,TAU);c.stroke();
  c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=Math.max(1.5,R*.03);c.beginPath();c.ellipse(x,top,R,R*ey,0,Math.PI*(L<0?.9:1.6),Math.PI*(L<0?1.4:2.1));c.stroke();
  c.strokeStyle='rgba(200,215,235,.35)';c.lineWidth=Math.max(1,R*.015);c.beginPath();c.moveTo(x-R,top);c.lineTo(x-Rb,yb);c.moveTo(x+R,top);c.lineTo(x+Rb,yb);c.stroke();};
// отражение в стеклянном столе: копия вверх ногами, гаснет вниз
K7.reflect=(c,yb,fn,a=.22,len=260)=>{const L=K7.buf('refl');reset(L);L.translate(0,2*yb);L.scale(1,-1);fn(L);reset(L);L.globalCompositeOperation='destination-in';
  L.fillStyle=LG(L,0,yb,0,yb+len,[[0,'rgba(0,0,0,1)'],[1,'rgba(0,0,0,0)']]);L.fillRect(0,yb,W,len);L.clearRect(0,0,W,yb);
  c.save();c.globalAlpha=a;c.filter='blur(2px)';c.drawImage(L.canvas,0,0);c.restore();};

/* ======================= пробковая доска, полароид, кнопка, нить ======================= */
K7.cork=()=>cache('k7cork',540,960,(x,w,h)=>{x.fillStyle='#8a6038';x.fillRect(0,0,w,h);const im=x.getImageData(0,0,w,h),d=im.data,r=rng(77);
  for(let j=0;j<h;j++)for(let i=0;i<w;i++){const p=(j*w+i)*4,v=fbm(i/3.2,j/3.2,3),s=r()<.08?-.35:r()<.04?.25:0,k=.72+.5*v+s;d[p]*=k;d[p+1]*=k*.96;d[p+2]*=k*.9;}x.putImageData(im,0,0);
  x.fillStyle=RG(x,w/2,h*.45,w*.2,h*.75,[[0,'rgba(0,0,0,0)'],[1,'rgba(20,8,0,.45)']]);x.fillRect(0,0,w,h);});
K7.pin=(c,x,y,r,col='#d4242c')=>{K7.contact(c,x+r*.6,y+r*.9,r*1.4,r*.8,.5);c.fillStyle=RG(c,x-r*.35,y-r*.4,r*.1,r,[[0,'#ffb0b0'],[.35,col],[1,mixc(col,'#000000',.6)]]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(x-r*.35,y-r*.42,r*.28,r*.18,-.6,0,TAU);c.fill();};
K7.thread=(c,x0,y0,x1,y1,k=1,sag=60,col='#c81e28')=>{if(k<=0)return;const mx=(x0+x1)/2,my=Math.max(y0,y1)+sag,P=[];for(let i=0;i<=24;i++){const u=i/24*k,a=(1-u)*(1-u),b=2*u*(1-u),cc=u*u;P.push([a*x0+b*mx+cc*x1,a*y0+b*my+cc*y1]);}
  c.save();c.lineCap='round';c.strokeStyle='rgba(0,0,0,.45)';c.lineWidth=5;c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0]+5,p[1]+9):c.moveTo(p[0]+5,p[1]+9));c.stroke();
  c.strokeStyle=col;c.lineWidth=4;c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();c.strokeStyle='rgba(255,140,140,.5)';c.lineWidth=1.2;c.stroke();c.restore();};
// полароид: img — холст снимка (квадрат), cap — подпись ручкой
K7.polaroid=(c,x,y,w,ang,img,cap,o={})=>{const h=w*1.2,iw=w*.88,m=(w-iw)/2;c.save();c.translate(x,y);c.rotate(ang);
  c.save();c.filter=`blur(${w*.035}px)`;c.fillStyle='rgba(0,0,0,.55)';c.fillRect(-w/2+w*.03,-h/2+w*.05,w,h);c.restore();
  c.drawImage(K7.paper('pol',360,432,'#f4f1ea'),-w/2,-h/2,w,h);
  c.save();c.beginPath();c.rect(-w/2+m,-h/2+m,iw,iw);c.clip();if(img)c.drawImage(img,-w/2+m,-h/2+m,iw,iw);c.fillStyle='rgba(255,240,210,.06)';c.fillRect(-w/2+m,-h/2+m,iw,iw);
  c.fillStyle=LG(c,-w/2,-h/2,w/2,h/2,[[0,'rgba(255,255,255,0)'],[.45,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.14)'],[.56,'rgba(255,255,255,0)']]);c.fillRect(-w/2,-h/2,w,h);c.restore();
  c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=1.5;c.strokeRect(-w/2+m,-h/2+m,iw,iw);
  if(cap)K7.hand(c,cap,0,-h/2+m+iw+(h-iw-m)*.62,{s:w*.13,c:o.ink||'#1d2440',al:'center',r:-.02});
  c.restore();};

/* ======================= большие цифры: объёмные, золото/красный, блик ======================= */
K7.bigNum=(c,s,x,y,o={})=>{const fs=o.s||170,dep=o.depth||14,f=`900 ${fs}px Mont`,b=K7.buf('bign');b.font=f;b.textAlign='center';b.textBaseline='middle';b.letterSpacing=(o.ls??2)+'px';
  const X=W/2,Y=H/2;for(let i=dep;i>0;i--){b.fillStyle=mixc(o.side0||'#3a0a06',o.side1||'#8a1a10',1-i/dep);b.fillText(s,X+i*.35,Y+i);}
  b.fillStyle=LG(b,0,Y-fs*.5,0,Y+fs*.5,(o.face||['#fff3d6','#ffb24a','#d0402a','#7a1208']).map((col,i,a)=>[i/(a.length-1),col]));b.fillText(s,X,Y);
  b.globalCompositeOperation='source-atop';b.fillStyle=LG(b,0,Y-fs*.55,0,Y-fs*.05,[[0,'rgba(255,255,255,.55)'],[1,'rgba(255,255,255,0)']]);b.fillRect(0,Y-fs,W,fs);
  if(o.shine!=null){const bx=lp(-200,W+200,o.shine);b.fillStyle=LG(b,bx-140,0,bx+140,0,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,250,235,.75)'],[1,'rgba(255,255,255,0)']]);b.fillRect(0,Y-fs,W,2*fs);}
  c.save();if(o.glow){c.shadowColor=o.glow;c.shadowBlur=o.gb||40;}c.translate(x-X,y-Y);if(o.sc){c.translate(X,Y);c.scale(o.sc,o.sc);c.translate(-X,-Y);}c.drawImage(b.canvas,0,0);c.restore();};

/* ======================= сплит-флап (табло): цифра падает створкой ======================= */
K7.flap=(c,x,y,w,h,d0,d1,k,o={})=>{const r=w*.1,fs=h*.8,face=(d,half)=>{c.save();c.beginPath();c.rect(x,half?y+h/2:y,w,h/2);c.clip();
    RR(c,x,y,w,h,r);c.fillStyle=LG(c,0,y,0,y+h,[[0,'#232831'],[.5,'#14171d'],[.502,'#0b0d11'],[1,'#1b1f27']]);c.fill();
    tx(c,String(d),x+w/2,y+h/2+fs*.36,{f:'O',w:700,s:fs,c:o.col||'#f4efe2'});c.restore();};
  if(k<=0){face(d0,0);face(d0,1);}else if(k>=1){face(d1,0);face(d1,1);}else{face(d1,0);face(d0,1);}
  if(k>0&&k<1){const top=k<.5,a=top?k*2:(k-.5)*2,sy=top?1-a:a,d=top?d0:d1;c.save();c.translate(x,y+h/2);c.scale(1,Math.max(.001,sy));c.translate(-x,-(y+h/2));
    c.beginPath();c.rect(x,top?y:y+h/2,w,h/2);c.clip();RR(c,x,y,w,h,r);c.fillStyle=LG(c,0,y,0,y+h,[[0,'#2a303a'],[.5,'#191d24'],[.502,'#0d0f13'],[1,'#20252e']]);c.fill();
    tx(c,String(d),x+w/2,y+h/2+fs*.36,{f:'O',w:700,s:fs,c:o.col||'#f4efe2'});c.fillStyle=`rgba(0,0,0,${.45*(1-sy)})`;c.fillRect(x,y,w,h);c.restore();}
  else if(k<=0||k>=1){}
  c.fillStyle='rgba(0,0,0,.7)';c.fillRect(x,y+h/2-1.5,w,3);c.fillStyle='rgba(255,255,255,.06)';c.fillRect(x,y+h/2+1.5,w,1.5);
  c.strokeStyle='rgba(255,255,255,.1)';c.lineWidth=1.5;RR(c,x,y,w,h,r);c.stroke();};

/* ======================= неон: трубки, свечение, выключенное стекло ======================= */
// pth — функция, которая рисует путь (текст или линии) в c; on 0..1 — яркость
K7.neonText=(c,s,x,y,o)=>{const f=o.font,col=o.col,on=o.on??1;c.save();c.font=f;c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';c.lineCap='round';c.letterSpacing=(o.ls||0)+'px';
  // стекло трубок (видно и выключенным)
  c.strokeStyle='rgba(90,60,80,.75)';c.lineWidth=o.lw*1.15;c.strokeText(s,x,y);c.strokeStyle='rgba(200,170,190,.18)';c.lineWidth=o.lw*.35;c.strokeText(s,x-o.lw*.15,y-o.lw*.15);
  if(on>0){c.globalAlpha=on;c.shadowColor=col;c.shadowBlur=o.lw*6;c.strokeStyle=col;c.lineWidth=o.lw*1.3;c.globalAlpha=on*.55;c.strokeText(s,x,y);
    c.globalAlpha=on;c.shadowBlur=o.lw*2.2;c.lineWidth=o.lw*.85;c.strokeText(s,x,y);c.shadowBlur=0;c.strokeStyle=mixc(col,'#ffffff',.75);c.lineWidth=o.lw*.32;c.strokeText(s,x,y);}
  c.restore();};

/* ======================= настольный календарь банка (апрель 2012): обведено 30 — «пенсия», стикер «последний кредит» ======================= */
// 1 апреля 2012 — воскресенье; неделя с понедельника. Сегодня 13-е (дата договора).
K7.CAL={w:900,h:1150,x0:60,y0:372,cw:(900-120)/7,ch:118};
K7.calCell=(d)=>{const C=K7.CAL,i=d+5,col=i%7,row=Math.floor(i/7);return [C.x0+col*C.cw+C.cw/2,C.y0+row*C.ch+C.ch/2];};
K7.calBase=()=>cache('k7cal',900,1150,(x,w,h)=>{x.drawImage(K7.paper('cal',900,1150,'#f6f2e8'),0,0);const C=K7.CAL;
  // корешок: полоса и отверстия под пружину
  x.fillStyle='#e9e3d6';x.fillRect(0,0,w,70);for(let i=0;i<18;i++){const px=40+i*(w-80)/17;x.fillStyle='#2a2622';RR(x,px-9,24,18,26,7);x.fill();}
  // фирменная шапка банка
  x.fillStyle='#1f2a44';x.font='800 34px Man';x.letterSpacing='8px';x.fillText('МЕГАПОЛИС',60,124);x.letterSpacing='0px';x.fillStyle='#b3262d';x.fillRect(60,140,96,4);
  x.font='700 132px Osw';x.fillStyle='#1b1d22';x.fillText('АПРЕЛЬ',56,286);x.font='300 64px Osw';x.fillStyle='#b3262d';x.textAlign='right';x.fillText('2012',w-60,286);x.textAlign='left';
  const WD=['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'];x.font='700 26px Man';x.letterSpacing='3px';WD.forEach((d,i)=>{x.fillStyle=i>4?'#b3262d':'#5a5e66';x.textAlign='center';x.fillText(d,C.x0+i*C.cw+C.cw/2,C.y0-22);});x.letterSpacing='0px';
  x.strokeStyle='rgba(60,60,70,.18)';x.lineWidth=1.5;for(let r=0;r<=6;r++){x.beginPath();x.moveTo(C.x0,C.y0+r*C.ch);x.lineTo(w-C.x0,C.y0+r*C.ch);x.stroke();}
  for(let d=1;d<=30;d++){const [cx,cy]=K7.calCell(d),dow=(d+5)%7;x.font='600 52px Osw';x.textAlign='center';x.fillStyle=dow>4?'#b3262d':'#24262c';x.fillText(String(d),cx,cy+18);}
  // «сегодня» — 13-е (пятница): тонкая рамка
  const [tx0,ty0]=K7.calCell(13);x.strokeStyle='rgba(31,42,68,.55)';x.lineWidth=3;RR(x,tx0-44,ty0-46,88,92,10);x.stroke();
  x.font='500 20px Man';x.fillStyle='#8a8d94';x.textAlign='left';x.fillText('Банк «Мегаполис» · Москва · Русско-французский банк',60,h-34);});
// кадр страницы: k — круг, kh — подпись, kn — стикер (0..1)
K7.calPage=(k,kh,kn)=>{const b=K7.buf('calp',900,1150);b.drawImage(K7.calBase(),0,0);const [cx,cy]=K7.calCell(30);
  K7.circleInk(b,cx,cy-4,62,54,k,{lw:8});if(kh>0){b.save();b.beginPath();b.rect(cx+70,cy-90,330*kh,140);b.clip();K7.hand(b,'пенсия!',cx+78,cy+20,{s:78,r:-.08,c:'#c1121c'});b.restore();}
  if(kn>0){const e=spr(kn);b.save();b.translate(690,915);b.rotate(.06);b.scale(lp(1.35,1,e),lp(1.35,1,e));b.globalAlpha=cl(kn*4);
    b.save();b.filter='blur(10px)';b.fillStyle='rgba(0,0,0,.35)';b.fillRect(-150+10,-110+16,300,230);b.restore();
    b.fillStyle=LG(b,0,-110,0,120,[[0,'#ffe974'],[1,'#f5d33a']]);b.beginPath();b.moveTo(-150,-110);b.lineTo(150,-110);b.lineTo(150,96);b.quadraticCurveTo(120,110,95,120);b.lineTo(-150,120);b.closePath();b.fill();
    b.fillStyle='rgba(180,140,20,.18)';b.fillRect(-150,-110,300,26);
    K7.hand(b,'последний',-128,-22,{s:62,c:'#1c2b6a',r:-.05});K7.hand(b,'кредит!',-118,54,{s:70,c:'#1c2b6a',r:-.05});b.strokeStyle='#1c2b6a';b.lineWidth=4;b.lineCap='round';b.beginPath();b.moveTo(-116,76);b.quadraticCurveTo(-20,86,92,70);b.stroke();
    b.restore();}
  return b.canvas;};

/* ======================= макет посёлка «Рай миллионеров» (картон, белые виллы, пруд) ======================= */
K7.MQ={x0:-70,x1:70,z0:0,z1:100};
// виллы: [x, z, ширина, глубина, высота 1-го этажа, ширина 2-го, глубина 2-го, высота 2-го, сдвиг 2-го по x]
K7.MQH=[[-48,28,22,14,4.2,14,10,3.8,-3],[-20,30,18,12,4,12,9,3.6,2],[22,28,20,13,4.2,13,10,3.8,3],[50,30,18,12,4,12,9,3.6,-2],
  [-50,12,18,11,4,0,0,0,0],[-24,12,16,10,4,10,8,3.4,-2],[24,12,16,10,4,10,8,3.4,2],[50,12,18,11,4,0,0,0,0],
  [-44,74,20,13,4.2,13,9,3.8,2],[-18,72,16,11,4,10,8,3.4,-2],[18,76,16,11,4,0,0,0,0],[0,70,26,16,5,18,12,4.4,0]];
K7.mqBoard=()=>cache('k7mq2',1400,1000,(x,w,h)=>{const X=v=>(v+70)*10,Z=v=>(100-v)*10;
  const im=x.createImageData(w,h),d=im.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const p=(j*w+i)*4,v=fbm(i/6,j/6,4),v2=fbm(i/70+5,j/70+3,3);d[p]=118+30*v+14*v2;d[p+1]=132+30*v+16*v2;d[p+2]=96+20*v;d[p+3]=255;}x.putImageData(im,0,0);
  const road=(pts,wd)=>{x.lineCap='round';x.lineJoin='round';x.strokeStyle='#e9e5dc';x.lineWidth=wd+12;x.beginPath();pts.forEach(([a,b],i)=>i?x.lineTo(X(a),Z(b)):x.moveTo(X(a),Z(b)));x.stroke();x.strokeStyle='#b9b4aa';x.lineWidth=wd;x.stroke();};
  road([[0,-5],[0,105]],54);road([[-75,52],[75,52]],44);road([[-60,52],[-60,92],[60,92],[60,52]],34);
  // участки: светлые дорожки и низкая изгородь
  x.strokeStyle='rgba(70,90,60,.55)';x.lineWidth=6;for(const [a,b,c2,d2] of [[-66,4,-8,44],[8,4,66,44],[-66,60,-8,88],[8,60,66,88]])x.strokeRect(X(a),Z(d2),(c2-a)*10,(d2-b)*10);
  // бассейны у вилл
  for(const [hx,hz,hw,hd] of K7.MQH){if(hw<17||Math.abs(hx)<5)continue;const px=hx<0?hx-hw/2-10:hx+hw/2+2,pz=hz-3;x.fillStyle='#e9e5dc';x.fillRect(X(px)-6,Z(pz+7)-6,92,52);x.fillStyle=LG(x,0,Z(pz+7),0,Z(pz),[[0,'#5fc2d8'],[1,'#2a8aa6']]);x.fillRect(X(px),Z(pz+7),80,40);}
  // пруд
  x.fillStyle='#2a4a5c';x.beginPath();x.ellipse(X(38),Z(71),110,70,.2,0,TAU);x.fill();
  x.fillStyle=RG(x,w/2,h/2,h*.3,w*.75,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.22)']]);x.fillRect(0,0,w,h);});
K7.MQT=(()=>{const r=rng(31),a=[];for(let i=0;i<60;i++){const x=lp(-66,66,r()),z=lp(4,96,r());if(Math.abs(x)<9||Math.abs(z-52)<8||Math.abs(z-92)<5)continue;if(Math.hypot(x-38,z-71)<12)continue;if(K7.MQH.some(([hx,hz,hw,hd])=>Math.abs(x-hx)<hw/2+5&&Math.abs(z-hz)<hd/2+5))continue;a.push([x,z,1.6+r()*1.4]);}return a;})();
// параллелепипед: видимые грани, свет, окна-стекло с тёплым светом изнутри
K7.box=(c,P,E,Ld,Y,x0,x1,z0,z1,y0,y1,o={})=>{const F=[{p:[[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]],n:[0,0,-1]},{p:[[x1,y0,z1],[x0,y0,z1],[x0,y1,z1],[x1,y1,z1]],n:[0,0,1]},
    {p:[[x0,y0,z1],[x0,y0,z0],[x0,y1,z0],[x0,y1,z1]],n:[-1,0,0]},{p:[[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0]],n:[1,0,0]},{p:[[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],n:[0,-1,0],top:1}];
  for(const f of F){const cx=(f.p[0][0]+f.p[2][0])/2,cy=(f.p[0][1]+f.p[2][1])/2+Y,cz=(f.p[0][2]+f.p[2][2])/2;if(f.n[0]*(E[0]-cx)+f.n[1]*(E[1]-cy)+f.n[2]*(E[2]-cz)<=0)continue;
    const q=f.p.map(v=>P(v[0],v[1],v[2])),sh=cl(.45+.55*Math.max(0,f.n[0]*Ld[0]+f.n[1]*Ld[1]+f.n[2]*Ld[2]));
    c.fillStyle=f.top?mixc('#c9c5bc','#ffffff',sh):mixc('#8f8b82','#f7f4ed',sh);PP(c,q);c.fill();c.strokeStyle='rgba(40,40,44,.22)';c.lineWidth=1;c.stroke();
    if(!f.top&&o.glass){const A=f.p[0],B=f.p[1],L=Math.hypot(B[0]-A[0],B[2]-A[2]),hh=y1-y0,gl=(u0,u1,v0,v1)=>{const pt=(u,v)=>P(lp(A[0],B[0],u),y0+hh*v,lp(A[2],B[2],u));const g=[pt(u0,v0),pt(u1,v0),pt(u1,v1),pt(u0,v1)];
        c.fillStyle=LG(c,g[0][0],g[0][1],g[2][0],g[2][1],[[0,'#ffcf8a'],[.55,'#e89a4a'],[1,'#3a2a24']]);PP(c,g);c.fill();c.fillStyle='rgba(180,200,230,.18)';PP(c,[g[0],g[1],g[2]]);c.fill();c.strokeStyle='rgba(30,30,34,.5)';c.lineWidth=1;PP(c,g);c.stroke();};
      const n=Math.max(1,Math.round(L/6));for(let i=0;i<n;i++)gl((i+.12)/n,(i+.88)/n,.12,.8);}
    if(f.top){c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=1.4;PP(c,q);c.stroke();}}
  // темнота у земли
  };
K7.maquette=(c,cam,t,o={})=>{const Y=o.Y||0,E=[cam.o.x,cam.o.y,cam.o.z],Ld=(()=>{const v=[-.62,-.62,-.48],l=Math.hypot(...v);return v.map(q=>q/l);})(),D=Ld.map(q=>-q);
  const P=(x,y,z)=>cam.P(x,Y+y,z);
  {const a=P(-70,0,0),b=P(70,0,0),a2=P(-70,3,0),b2=P(70,3,0);c.fillStyle=LG(c,0,a[1],0,a2[1],[[0,'#f4f1ea'],[1,'#c9c4b8']]);PP(c,[a,b,b2,a2]);c.fill();}
  texPlane(c,cam,K7.mqBoard(),[-70,Y,100],[140,0,0],[0,0,-100],12,10);
  const sh=K7.buf('mqsh');sh.fillStyle='#000';const proj=(x,y,z)=>{const s=(0-y)/D[1];return P(x+D[0]*s,0,z+D[2]*s);};
  const hull=(pts)=>{const p=pts.map(q=>[q[0],q[1]]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]),cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),lo=[],up=[];
    for(const q of p){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q);}for(const q of p.slice().reverse()){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q);}return lo.slice(0,-1).concat(up.slice(0,-1));};
  const vols=h=>{const [hx,hz,hw,hd,h1,w2,d2,h2,dx2]=h,V=[[hx-hw/2,hx+hw/2,hz-hd/2,hz+hd/2,0,-h1]];if(w2)V.push([hx+dx2-w2/2,hx+dx2+w2/2,hz-d2/2+1,hz+d2/2+1,-h1,-h1-h2]);return V;};
  for(const h of K7.MQH)for(const v of vols(h)){const pts=[];for(const x of [v[0],v[1]])for(const z of [v[2],v[3]]){pts.push(P(x,0,z));pts.push(proj(x,v[5],z));}PP(sh,hull(pts));sh.fill();}
  for(const [x,z,r] of K7.MQT){const g=proj(x,-r*1.7,z),b=P(x,0,z);sh.beginPath();sh.ellipse(g[0],g[1],r*b[3]*1.1,r*b[3]*.6,0,0,TAU);sh.fill();}
  c.save();c.globalAlpha=.5;c.filter='blur(2.5px)';c.drawImage(sh.canvas,0,0);c.restore();
  {const pts=[];for(let i=0;i<40;i++){const a=i/40*TAU,ca=Math.cos(.2),sa=Math.sin(.2),u=Math.cos(a)*11,v=Math.sin(a)*7;pts.push(P(38+u*ca-v*sa,-.15,71+u*sa+v*ca));}
    c.save();PP(c,pts);c.clip();const p0=P(38,0,71);c.fillStyle=LG(c,0,p0[1]-50,0,p0[1]+50,[[0,'#7a9ab8'],[.5,'#2f4f6a'],[1,'#13242f']]);c.fillRect(p0[0]-300,p0[1]-200,600,400);
    c.globalCompositeOperation='screen';for(let i=0;i<4;i++){const q=P(33+i*3+1.5*Math.sin(t*1.2+i),-.16,69+i*1.3+Math.cos(t+i));c.fillStyle='rgba(255,245,220,.55)';c.beginPath();c.ellipse(q[0],q[1],q[3]*2.2,q[3]*.3,0,0,TAU);c.fill();}c.restore();
    c.strokeStyle='rgba(245,242,234,.8)';c.lineWidth=2;PP(c,pts);c.stroke();}
  const items=[];for(const h of K7.MQH)items.push({z:cam.P(h[0],Y,h[1])[2],f:()=>{for(const v of vols(h))K7.box(c,P,E,Ld,Y,v[0],v[1],v[2],v[3],v[4],v[5],{glass:1});}});
  for(const tr of K7.MQT)items.push({z:cam.P(tr[0],Y,tr[1])[2],f:()=>K7.mqTree(c,P,tr)});
  if(o.gate)items.push({z:cam.P(0,Y,o.gate)[2],f:()=>K7.mqGate(c,P,E,Ld,Y,o.gate)});
  items.sort((a,b)=>b.z-a.z).forEach(i=>i.f());};
K7.mqTree=(c,P,[x,z,r])=>{const b=P(x,0,z),tp=P(x,-r*1.7,z),R=r*b[3];c.strokeStyle='#6a5a46';c.lineWidth=Math.max(1,R*.22);c.beginPath();c.moveTo(b[0],b[1]);c.lineTo(tp[0],tp[1]+R*.5);c.stroke();
  c.fillStyle=RG(c,tp[0]-R*.35,tp[1]-R*.4,R*.1,R*1.1,[[0,'#c4d4a8'],[.45,'#7f956a'],[1,'#3e4c34']]);c.beginPath();c.arc(tp[0],tp[1],R,0,TAU);c.fill();};
// въездная арка посёлка: два столба, балка, вывеска
K7.mqGate=(c,P,E,Ld,Y,z)=>{const pw=2.4,hgt=11,half=12;for(const sx of [-1,1])K7.box(c,P,E,Ld,Y,sx*half-pw/2,sx*half+pw/2,z-pw/2,z+pw/2,0,-hgt,{});
  K7.box(c,P,E,Ld,Y,-half-1.6,half+1.6,z-1,z+1,-hgt+.2,-hgt-1.6,{});
  const pl=K7.mqPlaque(),G=K7.buf('gate',pl.width,pl.height);G.drawImage(pl,0,0);texPlane(c,{P},G.canvas,[-half-1.2,-hgt-1.7-5.2,z-1.1],[2*half+2.4,0,0],[0,5.2,0],6,2);};
// вывеска на въездной арке: чёрный металл, золотые буквы
K7.mqPlaque=()=>cache('k7plq2',1300,260,(x,w,h)=>{x.fillStyle=LG(x,0,0,0,h,[[0,'#1c1d22'],[1,'#07080a']]);x.fillRect(0,0,w,h);x.strokeStyle='rgba(255,230,170,.45)';x.lineWidth=6;x.strokeRect(10,10,w-20,h-20);
  const g=LG(x,0,50,0,200,[[0,'#fff1c4'],[.5,'#d8ac50'],[1,'#8a6420']]);x.fillStyle=g;x.font='800 132px Play';x.textAlign='center';x.textBaseline='middle';x.fillText('Рай миллионеров',w/2,h/2+6);
  x.fillStyle=LG(x,0,0,w,h,[[0,'rgba(255,255,255,.14)'],[.35,'rgba(255,255,255,0)']]);x.fillRect(0,0,w,h);});

/* ======================= денежный ящик кассы ======================= */
K7.tillTex=(o={})=>cache('k7till2',1200,1000,(x,w,h)=>{x.fillStyle='#1a1c21';x.fillRect(0,0,w,h);const im=x.getImageData(0,0,w,h),dd=im.data,rr=rng(5);for(let i=0;i<dd.length;i+=4){const k=1+(rr()-.5)*.16;dd[i]*=k;dd[i+1]*=k;dd[i+2]*=k;}x.putImageData(im,0,0);
  // купюры: 5 отсеков сзади (верх текстуры)
  const bw=(w-60)/5;for(let i=0;i<5;i++){const X0=30+i*bw+6,Y0=30,ww=bw-12,hh=420;x.fillStyle=LG(x,0,Y0,0,Y0+hh,[[0,'#07080a'],[.15,'#121418'],[1,'#1c1f24']]);x.fillRect(X0,Y0,ww,hh);
    x.fillStyle=LG(x,X0,0,X0+ww,0,[[0,'rgba(0,0,0,.6)'],[.1,'rgba(0,0,0,0)'],[.9,'rgba(0,0,0,0)'],[1,'rgba(255,255,255,.06)']]);x.fillRect(X0,Y0,ww,hh);}
  x.fillStyle='#2a2d33';x.fillRect(20,470,w-40,26);x.fillStyle='rgba(255,255,255,.12)';x.fillRect(20,470,w-40,4);
  // монеты: 8 чашек
  const cw=(w-60)/4;for(let r=0;r<2;r++)for(let i=0;i<4;i++){const X0=30+i*cw+8,Y0=520+r*230,ww=cw-16,hh=210;
    x.fillStyle=RG(x,X0+ww/2,Y0+hh*.62,10,ww*.75,[[0,'#24272d'],[.7,'#101216'],[1,'#07080a']]);RR(x,X0,Y0,ww,hh,46);x.fill();
    x.strokeStyle='rgba(255,255,255,.08)';x.lineWidth=3;RR(x,X0+3,Y0+3,ww-6,hh-6,44);x.stroke();}
  x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,0,w,18);});
K7.till=(c,cam,t,o)=>{const sl=o.slide??1,Z=lp(70,0,eo(sl)),P=(x,y,z)=>cam.P(x,y,z+Z),Wd=60,Dp=50,Hh=9;
  // корпус кассы сверху (столешница стойки) — тёмная плита, ящик выезжает из-под неё
  // дно и стенки
  const fl=[P(-Wd/2,0,Dp),P(Wd/2,0,Dp),P(Wd/2,0,0),P(-Wd/2,0,0)];
  texPlane(c,{P},K7.tillTex(),[-Wd/2,0,Dp],[Wd,0,0],[0,0,-Dp],8,8);
  // боковые стенки изнутри (тень) и передняя панель
  const sideL=[P(-Wd/2,0,Dp),P(-Wd/2,0,0),P(-Wd/2,-Hh,0),P(-Wd/2,-Hh,Dp)],sideR=[P(Wd/2,0,0),P(Wd/2,0,Dp),P(Wd/2,-Hh,Dp),P(Wd/2,-Hh,0)];
  c.fillStyle='#0d0e11';PP(c,sideL);c.fill();c.fillStyle='#22252b';PP(c,sideR);c.fill();
  // зажимы купюр: хромовые прутки с роликом
  for(let i=0;i<5;i++){const xc=-Wd/2+3+(i+.5)*(Wd-6)/5,a=P(xc,-1.6,Dp*.6),b=P(xc,-2.2,Dp*.97),wd=Math.max(2,1.0*a[3]);
    c.strokeStyle='#5b616b';c.lineWidth=wd*1.6;c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.strokeStyle='#e9edf3';c.lineWidth=wd*.5;c.beginPath();c.moveTo(a[0]-wd*.3,a[1]);c.lineTo(b[0]-wd*.3,b[1]);c.stroke();
    const rc=P(xc,-1.5,Dp*.59);c.fillStyle=LG(c,rc[0]-rc[3]*3,0,rc[0]+rc[3]*3,0,[[0,'#3a3f47'],[.4,'#f2f5f9'],[1,'#4a505a']]);RR(c,rc[0]-rc[3]*3.4,rc[1]-rc[3]*1.2,rc[3]*6.8,rc[3]*2.4,rc[3]*1.2);c.fill();}
  // остатки: одна мятая купюра и две монеты
  {const q=P(-Wd/2+3+.5*(Wd-6)/5+2,-.3,Dp*.78),s=q[3];c.save();c.translate(q[0],q[1]);c.rotate(.25);c.fillStyle='#b9c4a4';c.beginPath();c.moveTo(-5*s,-2*s);c.lineTo(4.5*s,-2.6*s);c.lineTo(5.2*s,1.8*s);c.lineTo(-4.4*s,2.6*s);c.closePath();c.fill();
    c.strokeStyle='rgba(60,80,50,.5)';c.lineWidth=s*.25;c.beginPath();c.moveTo(-3*s,-1*s);c.lineTo(2*s,1.5*s);c.moveTo(1*s,-2*s);c.lineTo(-1*s,2*s);c.stroke();tx(c,'1',3*s,1.2*s,{f:'M',w:800,s:2*s,c:'rgba(40,60,40,.7)'});c.restore();}
  for(const [cx,cz,col] of [[-Wd/2+3+(Wd-6)/8*1.5,Dp*.23,'#d8b85a'],[-Wd/2+3+(Wd-6)/8*1.7,Dp*.2,'#c9ccd2']]){const q=P(cx,-.4,cz),r=2.1*q[3];K7.contact(c,q[0]+r*.2,q[1]+r*.3,r*1.2,r*.55,.6);
    c.fillStyle=RG(c,q[0]-r*.3,q[1]-r*.25,r*.1,r,[[0,mixc(col,'#ffffff',.6)],[.6,col],[1,mixc(col,'#000000',.45)]]);c.beginPath();c.ellipse(q[0],q[1],r,r*.55,0,0,TAU);c.fill();c.strokeStyle=mixc(col,'#000000',.4);c.lineWidth=1;c.stroke();}
  // передняя панель ящика: замок, ручка-выемка, ярлык
  const fr=[P(-Wd/2,-Hh,0),P(Wd/2,-Hh,0),P(Wd/2,2,0),P(-Wd/2,2,0)];c.fillStyle=LG(c,0,fr[0][1],0,fr[3][1],[[0,'#3a3e46'],[.1,'#22252b'],[1,'#121418']]);PP(c,fr);c.fill();
  c.fillStyle='rgba(255,255,255,.18)';PP(c,[fr[0],fr[1],P(Wd/2,-Hh+.5,0),P(-Wd/2,-Hh+.5,0)]);c.fill();
  const kc=P(Wd*.3,-Hh*.4,0),kr=kc[3]*1.6;c.fillStyle=RG(c,kc[0]-kr*.3,kc[1]-kr*.3,0,kr,[[0,'#f0f2f6'],[.6,'#9aa0aa'],[1,'#3a3e46']]);c.beginPath();c.arc(kc[0],kc[1],kr,0,TAU);c.fill();c.fillStyle='#14161a';c.fillRect(kc[0]-kr*.15,kc[1]-kr*.55,kr*.3,kr*1.1);
  const lb=P(-Wd*.15,-Hh*.45,0);tx(c,'MISHA CLUB · КАССА 1',lb[0],lb[1]+lb[3]*.8,{f:'J',w:600,s:Math.max(10,lb[3]*2.1),c:'rgba(220,225,235,.55)'});
  return {fl,fr};};

/* ======================= платёжный терминал (вид 3/4) ======================= */
K7.terminal=(c,x,y,s,st)=>{c.save();c.translate(x,y);c.scale(s,s);
  // тень на стойке
  K7.contact(c,30,300,260,60,.7);
  // корпус: чуть сужается к верху (перспектива), пластик с бликом
  c.beginPath();c.moveTo(-170,-330);c.lineTo(170,-330);c.quadraticCurveTo(205,-330,205,-292);c.lineTo(222,262);c.quadraticCurveTo(222,300,184,300);c.lineTo(-184,300);c.quadraticCurveTo(-222,300,-222,262);c.lineTo(-205,-292);c.quadraticCurveTo(-205,-330,-170,-330);c.closePath();
  c.fillStyle=LG(c,-222,0,222,0,[[0,'#121317'],[.12,'#2e3138'],[.5,'#1f2127'],[.88,'#15161a'],[1,'#3a3d46']]);c.fill();c.strokeStyle='rgba(255,255,255,.14)';c.lineWidth=2.5;c.stroke();
  c.fillStyle=LG(c,0,-330,0,-200,[[0,'rgba(255,255,255,.12)'],[1,'rgba(255,255,255,0)']]);c.fill();
  // бесконтакт сверху
  c.strokeStyle='rgba(200,205,215,.55)';c.lineWidth=4;c.lineCap='round';for(let i=0;i<3;i++){c.beginPath();c.arc(0,-300,12+i*11,Math.PI*1.25,Math.PI*1.75);c.stroke();}
  // экран
  RR(c,-150,-268,300,214,14);c.fillStyle='#05070a';c.fill();
  c.save();RR(c,-140,-258,280,194,10);c.clip();
  if(st.ok>0){c.fillStyle=LG(c,0,-258,0,-64,[[0,'#0d3a22'],[1,'#062012']]);c.fillRect(-140,-258,280,194);tx(c,'ОПЛАЧЕНО',0,-176,{f:'T',w:900,s:40,c:'#6dffad',glow:'#3dff8a',gb:16});
    const k=cl(st.ok*1.6);c.strokeStyle='#6dffad';c.lineWidth=11;c.lineCap='round';c.lineJoin='round';c.beginPath();const pts=[[-38,-122],[-10,-96],[44,-146]];
    const L1=Math.hypot(28,26),L2=Math.hypot(54,50),d=k*(L1+L2);c.moveTo(pts[0][0],pts[0][1]);if(d<L1)c.lineTo(lp(pts[0][0],pts[1][0],d/L1),lp(pts[0][1],pts[1][1],d/L1));else{c.lineTo(pts[1][0],pts[1][1]);c.lineTo(lp(pts[1][0],pts[2][0],(d-L1)/L2),lp(pts[1][1],pts[2][1],(d-L1)/L2));}c.stroke();}
  else{c.fillStyle=LG(c,0,-258,0,-64,[[0,'#1b2433'],[1,'#0b1018']]);c.fillRect(-140,-258,280,194);tx(c,'СУММА',0,-212,{f:'M',w:700,s:20,c:'rgba(200,215,235,.7)'});
    tx(c,'48 500 ₽',0,-152,{f:'T',w:900,s:50,c:'#ffffff'});tx(c,'приложите карту',0,-98,{f:'M',w:600,s:22,c:'rgba(200,215,235,.75)'});}
  c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.moveTo(-140,-258);c.lineTo(40,-258);c.lineTo(-60,-64);c.lineTo(-140,-64);c.fill();c.restore();
  // клавиши
  for(let j=0;j<4;j++)for(let i=0;i<3;i++){const bx=-128+i*90+j*2.5*(i-1),by=-20+j*66;c.fillStyle=LG(c,0,by,0,by+50,[[0,'#3c3f48'],[1,'#22242a']]);RR(c,bx,by,76,50,11);c.fill();
    c.fillStyle='rgba(255,255,255,.16)';RR(c,bx+3,by+2,70,10,6);c.fill();tx(c,j<3?String(j*3+i+1):['*','0','#'][i],bx+38,by+36,{f:'M',w:700,s:26,c:'rgba(225,230,240,.85)'});}
  [['#c3272f','✕'],['#d9b23a','‹'],['#2f9e55','O']].forEach(([col,g],i)=>{const bx=-128+i*90,by=248-6;c.fillStyle=LG(c,0,by,0,by+40,[[0,mixc(col,'#ffffff',.25)],[1,col]]);RR(c,bx,by-14,76,40,10);c.fill();});
  c.restore();};
// карта: из DL_EN (cardTex), положение и наклон
K7.card=(c,x,y,w,ang,o={})=>{const tex=cardTex(),h=w*tex.height/tex.width;c.save();c.translate(x,y);c.rotate(ang);
  if(o.shadow!==false){c.save();c.filter=`blur(${w*.04}px)`;c.fillStyle='rgba(0,0,0,.55)';RR(c,-w/2+w*.05,-h/2+w*.07,w,h,w*.05);c.fill();c.restore();}
  c.drawImage(tex,-w/2,-h/2,w,h);c.save();RR(c,-w/2,-h/2,w,h,w*.05);c.clip();c.globalCompositeOperation='screen';const bx=lp(-w,w,o.sheen??.4);
  c.fillStyle=LG(c,bx-w*.25,-h/2,bx+w*.25,h/2,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.22)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-w/2,-h/2,w,h);c.restore();
  c.strokeStyle='rgba(255,255,255,.25)';c.lineWidth=2;RR(c,-w/2,-h/2,w,h,w*.05);c.stroke();c.restore();};

/* ======================= бетонная стена недостроенного клуба ======================= */
K7.concrete=()=>cache('k7conc',540,960,(x,w,h)=>{const im=x.createImageData(w,h),d=im.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const p=(j*w+i)*4,v=fbm(i/26,j/26,5),s=fbm(i/2.2,j/2.2,2)*.25;const k=34+40*v+30*s;d[p]=k*.95;d[p+1]=k*.92;d[p+2]=k;d[p+3]=255;}x.putImageData(im,0,0);
  x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=2;for(let yy=0;yy<h;yy+=240){x.beginPath();x.moveTo(0,yy);x.lineTo(w,yy);x.stroke();}for(let xx=0;xx<w;xx+=180){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,h);x.stroke();}
  x.fillStyle='rgba(0,0,0,.5)';for(let yy=60;yy<h;yy+=120)for(let xx=45;xx<w;xx+=90){x.beginPath();x.arc(xx,yy,3.2,0,TAU);x.fill();}});

/* ======================= документ на столе (для «все хотят») ======================= */
K7.doc=(key,title,o={})=>cache('k7doc'+key,600,850,(x,w,h)=>{x.drawImage(K7.paper('doc'+key,600,850,o.base||'#f4f0e6'),0,0);
  x.fillStyle='#1f2a44';x.font='800 26px Man';x.letterSpacing='6px';x.fillText('МЕГАПОЛИС',44,64);x.letterSpacing='0px';x.fillStyle='#b3262d';x.fillRect(44,78,512,2.5);
  x.fillStyle='#16181d';x.font='700 30px Man';x.fillText(title,44,140);x.font='500 17px Man';x.fillStyle='#5a5e66';x.fillText(o.sub||'Москва · 13 апреля 2012',44,172);
  const r=rng(key.length*7+3);for(let i=0;i<20;i++){const y=220+i*26,wd=(i%7===6?.4:.78+.2*r())*(w-88);x.fillStyle='rgba(45,48,56,.5)';for(let k=0;k<wd;k+=12+22*r()){x.fillRect(44+k,y-9,Math.min(wd-k,8+26*r()),9);}}
  x.fillStyle='#16181d';x.font='700 19px Man';x.fillText(o.sig||'Подпись:',44,h-80);x.strokeStyle='#3a3e46';x.lineWidth=1.4;x.beginPath();x.moveTo(150,h-82);x.lineTo(420,h-82);x.stroke();
  if(o.stamp){x.save();x.translate(w-150,h-150);x.rotate(-.18);x.strokeStyle='rgba(190,30,40,.8)';x.lineWidth=6;RR(x,-110,-40,220,80,8);x.stroke();x.fillStyle='rgba(190,30,40,.85)';x.font='800 40px Osw';x.textAlign='center';x.fillText(o.stamp,0,15);x.restore();}});
// флажок-закладка: цветной язычок с надписью
K7.tab=(key,txt,col)=>cache('k7tab'+key,420,110,(x,w,h)=>{x.fillStyle=col;RR(x,0,0,w,h,10);x.fill();x.fillStyle='rgba(255,255,255,.25)';x.fillRect(0,0,w,18);
  x.fillStyle='rgba(0,0,0,.78)';x.font='800 50px Man';x.letterSpacing='4px';x.textAlign='center';x.fillText(txt,w/2,72);});

// кожа сиденья: тёмная, перфорация, строчка
K7.leather=()=>cache('k7lea',640,840,(x,w,h)=>{const im=x.createImageData(w,h),d=im.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const p=(j*w+i)*4,v=fbm(i/5,j/5,3),g=fbm(i/80,j/80,2);const k=16+16*v+14*g;d[p]=k*1.02;d[p+1]=k;d[p+2]=k*1.08;d[p+3]=255;}x.putImageData(im,0,0);
  x.fillStyle='rgba(0,0,0,.55)';for(let j=40;j<h-40;j+=16)for(let i=80;i<w-80;i+=16){if((Math.floor(j/16)+Math.floor(i/16))%2)continue;x.beginPath();x.arc(i,j,2.2,0,TAU);x.fill();}
  x.strokeStyle='rgba(150,140,130,.35)';x.lineWidth=2;x.setLineDash([10,8]);for(const xx of [60,w-60]){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,h);x.stroke();}x.setLineDash([]);
  x.fillStyle=LG(x,0,0,w,0,[[0,'rgba(0,0,0,.5)'],[.12,'rgba(0,0,0,0)'],[.88,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.5)']]);x.fillRect(0,0,w,h);});
