"use strict";
/* dl32p — предметы для dl32: договор, отрывной календарь, телефон, касса с нормальной клавиатурой, табло, терминал, карта, купюры.
   Текстуры рисуются на canvas, предметы — объёмные (свет и тень сцены). */
const RU_TXT='Заёмщик обязуется возвратить полученную сумму кредита и уплатить проценты за пользование им в размере, сроки и на условиях настоящего договора. Кредит предоставляется на приобретение земельного участка и жилого дома в посёлке «Рай миллионеров». Обеспечением исполнения обязательств является залог приобретаемого имущества.';
function wrapTxt(g,s,x,y,w,lh,max=99){const ws=s.split(' ');let line='',n=0;for(const w0 of ws){const t=line?line+' '+w0:w0;if(g.measureText(t).width>w&&line){g.fillText(line,x,y);y+=lh;line=w0;if(++n>=max)return y;}else line=t;}if(line)g.fillText(line,x,y);return y+lh;}
// подпись: кривая в координатах листа (0..1)
function sigPt(k){const x=.56+k*.3,y=.885-.018*Math.sin(k*15)-.012*Math.sin(k*37+1)+(k<.12?(.12-k)*.25:0);return [x,y];}
function contractTex(title,sub){const T=ctex(900,1272,(g,w,h)=>{});T.draw=(sk)=>{const g=T.g,w=900,h=1272;g.fillStyle='#f4f1ea';g.fillRect(0,0,w,h);
  g.fillStyle='#1c1c22';g.font='800 40px Man';g.textAlign='center';g.font=title&&title.length>12?'800 40px Man':'900 64px Man';g.fillText(title||'ДОГОВОР КРЕДИТА № 0417',w/2,title&&title.length<=12?120:110);g.font='600 26px Man';g.fillStyle='#5a5a62';g.fillText(sub||'АКБ «МЕГАПОЛИС» · г. Москва',w/2,160);
  g.fillStyle='#b8202a';g.fillRect(90,182,w-180,3);g.textAlign='left';g.fillStyle='#2a2a30';g.font='500 24px Man';
  let y=240;for(let p=0;p<3;p++){y=wrapTxt(g,(p+1)+'. '+RU_TXT,90,y,w-180,36,p===1?5:6)+18;}
  g.font='700 27px Man';g.fillStyle='#1c1c22';g.fillText('Предмет: дом и участок, посёлок «Рай миллионеров»',90,y+10);g.fillText('Сумма кредита: 1 500 000 $ · срок 25 лет',90,y+52);
  g.strokeStyle='#2a2a30';g.lineWidth=2;g.beginPath();g.moveTo(.52*w,.9*h);g.lineTo(.9*w,.9*h);g.stroke();g.font='500 22px Man';g.fillStyle='#6a6a72';g.fillText('Подпись заёмщика',.52*w,.93*h);
  g.fillText('Банк ________  М.П.',90,.9*h);
  g.fillStyle='rgba(40,70,160,.55)';g.beginPath();g.arc(230,.875*h,62,0,TAU);g.lineWidth=5;g.strokeStyle='rgba(40,70,160,.55)';g.stroke();g.font='700 18px Man';g.textAlign='center';g.fillText('МЕГАПОЛИС',230,.875*h+6);
  if(sk>0){g.strokeStyle='#1a2a7a';g.lineWidth=5;g.lineCap='round';g.lineJoin='round';g.beginPath();const N=80;for(let i=0;i<=N*sk;i++){const [x,yy]=sigPt(i/N);i?g.lineTo(x*w,yy*h):g.moveTo(x*w,yy*h);}g.stroke();}
  T.needsUpdate=true;};T.draw(0);return T;}
// лист на столе + ручка (ручка — лежит или пишет кончиком по подписи)
function contract3(par,x,y,z,ry=0){const T=contractTex(),G=new T3.Group();G.position.set(x,y,z);G.rotation.y=ry;par.add(G);
  const sh=new T3.Mesh(new T3.PlaneGeometry(.21,.297),new T3.MeshStandardMaterial({map:T,roughness:.85}));sh.rotation.x=-Math.PI/2;sh.receiveShadow=true;sh.castShadow=true;G.add(sh);
  const pen=new T3.Group();const body=new T3.Mesh(new T3.CylinderGeometry(.0055,.0055,.14,12),M3('#101014',{roughness:.25,metalness:.4}));body.position.y=.07;body.castShadow=true;pen.add(body);
  const tip=new T3.Mesh(new T3.ConeGeometry(.0055,.016,12),M3('#c8a050',{metalness:.9,roughness:.25}));tip.rotation.x=Math.PI;tip.position.y=-.008;pen.add(tip);
  const clip=new T3.Mesh(new T3.BoxGeometry(.0025,.05,.004),M3('#c8a050',{metalness:.9,roughness:.25}));clip.position.set(0,.11,.006);pen.add(clip);G.add(pen);
  const C={G,T,sh,pen,set(sk,mode){T.draw(sk);if(mode==='lie'){pen.position.set(.135,.004,.02);pen.rotation.set(Math.PI/2,0,.3);}
      else{const [u,v]=sigPt(Math.max(0,Math.min(1,sk)));const px=(u-.5)*.21,pz=(v-.5)*.297,lift=(mode==='write'&&sk>0&&sk<1)?0:.012;pen.position.set(px,.0+lift,pz);pen.rotation.set(-.55,0,-.35);}}};C.set(0,'lie');return C;}
// отрывной календарь: блок + верхний лист перелистывается
function calPage(n){return ctex(360,440,(g,w,h)=>{g.fillStyle='#f6f3ec';g.fillRect(0,0,w,h);g.fillStyle='#c21f2a';g.fillRect(0,0,w,64);g.fillStyle='#fff';g.font='800 34px Man';g.textAlign='center';g.fillText(n.m||'АПРЕЛЬ',w/2,45);
  if(n.big){g.fillStyle='#c21f2a';g.font='900 74px Mont';g.fillText('ПЕНСИЯ',w/2,230);g.strokeStyle='#e8a51a';g.lineWidth=7;g.beginPath();g.arc(w/2,330,34,0,TAU);g.stroke();for(let i=0;i<10;i++){const a=i/10*TAU;g.beginPath();g.moveTo(w/2+Math.cos(a)*46,330+Math.sin(a)*46);g.lineTo(w/2+Math.cos(a)*62,330+Math.sin(a)*62);g.stroke();}
    g.strokeStyle='#c21f2a';g.lineWidth=5;g.beginPath();g.ellipse(w/2,212,160,70,-.05,0,TAU);g.stroke();g.fillStyle='#5a5a62';g.font='600 22px Man';g.fillText('наконец-то!',w/2,410);}
  else{g.fillStyle='#1c1c22';g.font='900 190px Mont';g.fillText(String(n.d),w/2,262);g.fillStyle='#5a5a62';g.font='700 30px Man';g.fillText(n.w,w/2,320);g.fillStyle='#9a9aa2';g.font='500 20px Man';
    ['восход 05:58 · заход 20:01','долгота дня 14:03','день '+(90+n.d)+' · осталось '+(275-n.d)].forEach((s,i)=>g.fillText(s,w/2,360+i*28));}});}
function calendar3(par,x,y,z,ry,days){const G=new T3.Group();G.position.set(x,y,z);G.rotation.y=ry;par.add(G);
  const base=new T3.Mesh(new T3.BoxGeometry(.13,.02,.11),M3('#3a2a20',{roughness:.5}));base.position.y=.01;base.castShadow=true;base.receiveShadow=true;G.add(base);
  const stand=new T3.Group();stand.position.set(0,.02,-.035);stand.rotation.x=-.32;G.add(stand);
  const blk=new T3.Mesh(new T3.BoxGeometry(.12,.145,.018),M3('#ebe7de'));blk.position.set(0,.0725,-.01);blk.castShadow=true;stand.add(blk);
  const W1=.115,H1=.14,mk=(tex)=>{const m=new T3.Mesh(new T3.PlaneGeometry(W1,H1).translate(0,-H1/2,0),new T3.MeshStandardMaterial({map:tex,roughness:.9,side:T3.DoubleSide}));m.castShadow=true;return m;};
  const pages=days.map(d=>calPage(d));const under=mk(pages[0]),top=new T3.Group();top.position.set(0,.145,.0005);stand.add(top);under.position.set(0,.145,0);stand.add(under);const flip=mk(pages[0]);flip.material.side=T3.FrontSide;top.add(flip);
  const back=new T3.Mesh(new T3.PlaneGeometry(W1,H1).translate(0,-H1/2,0),new T3.MeshStandardMaterial({color:'#e8e3d8',roughness:.95,side:T3.BackSide}));top.add(back);
  const ring=new T3.Mesh(new T3.TorusGeometry(.006,.0015,6,12),M3('#a0a0a8',{metalness:.9,roughness:.3}));[-.035,0,.035].forEach(xx=>{const r=ring.clone();r.position.set(xx,.147,0);r.rotation.y=Math.PI/2;stand.add(r);});
  // k — сколько листов перелистнуто (дробная часть — лист в полёте)
  return {G,set(k){const i=Math.min(days.length-1,Math.floor(k)),f=k-i;flip.material.map=pages[i];under.material.map=pages[Math.min(days.length-1,i+1)];flip.material.needsUpdate=true;under.material.needsUpdate=true;
    top.rotation.x=f>0&&i<days.length-1?-sm3(f)*Math.PI*.92:0;flip.visible=back.visible=!(i>=days.length-1&&f>0);}};}
// телефон без «чёлки»: экран — текстура
function phoneScreen(fn){const T=ctex(600,1240,()=>{});T.draw=(t)=>{fn(T.g,600,1240,t);T.needsUpdate=true;};return T;}
function phone3(par,x,y,z,o={}){const G=new T3.Group();G.position.set(x,y,z);if(o.ry)G.rotation.y=o.ry;par.add(G);
  const body=new T3.Mesh(new T3.RoundedBoxGeometry(.074,.0085,.152,4,.009),M3('#1e2026',{roughness:.3,metalness:.6}));body.castShadow=true;body.receiveShadow=true;G.add(body);
  const T=phoneScreen(o.draw||((g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);}));const scr=new T3.Mesh(new T3.PlaneGeometry(.068,.146),new T3.MeshBasicMaterial({map:T,color:'#b8b8b8'}));scr.rotation.x=-Math.PI/2;scr.position.y=.0044;G.add(scr);
  return {G,T,scr};}
// касса: корпус, табло, клавиатура как у настоящих (7 8 9 / 4 5 6 / 1 2 3 / 0 00 .), ящик выезжает
function keyTex(){return ctex(640,520,(g,w,h)=>{g.fillStyle='#1a1b20';g.fillRect(0,0,w,h);const K=[['7','8','9','ВОЗВ'],['4','5','6','×'],['1','2','3','ИТОГ'],['0','00','.','']];
  const kw=118,kh=96,x0=34,y0=44;for(let r=0;r<4;r++)for(let c=0;c<4;c++){const s=K[r][c];if(!s)continue;let x=x0+c*(kw+24),y=y0+r*(kh+20),hh=kh,col='#e9e6df',tc='#1a1b20';
    if(c===3){col=s==='ИТОГ'?'#2fae5a':s==='ВОЗВ'?'#d8a020':'#c8452e';tc='#fff';if(s==='ИТОГ')hh=kh*2+20;}
    g.fillStyle='rgba(0,0,0,.5)';rr(g,x+3,y+6,kw,hh,12);g.fill();g.fillStyle=col;rr(g,x,y,kw,hh,12);g.fill();g.fillStyle='rgba(255,255,255,.25)';rr(g,x+6,y+5,kw-12,14,7);g.fill();
    g.fillStyle=tc;g.font=(s.length>2?'800 28px Man':'800 46px Man');g.textAlign='center';g.textBaseline='middle';g.fillText(s,x+kw/2,y+hh/2+2);}});}
function register3(par,x,y,z,ry=0){const G=new T3.Group();G.position.set(x,y,z);G.rotation.y=ry;par.add(G);
  const dark=M3('#2b2d33',{roughness:.45,metalness:.2}),cream=M3('#d9d3c6',{roughness:.6});
  const drawerBox=new T3.Mesh(new T3.BoxGeometry(.44,.1,.42),dark);drawerBox.position.y=.05;drawerBox.castShadow=true;drawerBox.receiveShadow=true;G.add(drawerBox);
  const top=new T3.Mesh(new T3.BoxGeometry(.4,.09,.32),cream);top.position.set(0,.145,-.03);top.castShadow=true;G.add(top);
  const kp=new T3.Mesh(new T3.PlaneGeometry(.3,.24),new T3.MeshStandardMaterial({map:keyTex(),roughness:.5}));kp.rotation.x=-Math.PI/2+.32;kp.position.set(0,.198,.02);G.add(kp);
  const slope=new T3.Mesh(new T3.BoxGeometry(.4,.02,.27),cream);slope.rotation.x=.32;slope.position.set(0,.185,.03);slope.castShadow=true;G.add(slope);kp.position.set(0,.198,.035);
  const dsp=new T3.Mesh(new T3.BoxGeometry(.2,.07,.04),dark);dsp.position.set(.02,.26,-.13);dsp.rotation.x=-.25;dsp.castShadow=true;G.add(dsp);
  const LT=ctex(400,140,(g,w,h)=>{g.fillStyle='#08200f';g.fillRect(0,0,w,h);g.fillStyle='#5aff8a';g.font='700 92px JBM';g.textAlign='right';g.textBaseline='middle';g.shadowColor='#5aff8a';g.shadowBlur=14;g.fillText('0.00',w-24,h/2+4);});
  const lcd=new T3.Mesh(new T3.PlaneGeometry(.17,.055),new T3.MeshBasicMaterial({map:LT,toneMapped:false}));lcd.position.set(.02,.262,-.109);lcd.rotation.x=-.25;G.add(lcd);
  // ящик: передняя панель + лоток с перегородками (пустой)
  const D=new T3.Group();G.add(D);const fr=new T3.Mesh(new T3.BoxGeometry(.43,.085,.012),M3('#3a3c43',{roughness:.4,metalness:.3}));fr.position.set(0,.05,.216);fr.castShadow=true;D.add(fr);
  const hdl=new T3.Mesh(new T3.BoxGeometry(.12,.012,.012),M3('#a0a4ac',{metalness:.9,roughness:.25}));hdl.position.set(0,.05,.228);D.add(hdl);
  const tray=new T3.Mesh(new T3.BoxGeometry(.41,.012,.4),M3('#121316',{roughness:.7}));tray.position.set(0,.012,.01);tray.receiveShadow=true;D.add(tray);
  for(let i=0;i<5;i++){const d=new T3.Mesh(new T3.BoxGeometry(.006,.06,.24),M3('#1c1d22'));d.position.set(-.164+i*.082,.04,.08);d.castShadow=true;D.add(d);}
  for(let i=0;i<4;i++){const d=new T3.Mesh(new T3.CylinderGeometry(.03,.03,.03,16),M3('#1c1d22'));d.position.set(-.123+i*.082,.03,-.09);D.add(d);}
  return {G,D,set(k){D.position.z=sm3(k)*.3;}};}
// табло с перекидными флажками
function flapTex(){const T=ctex(1024,660,()=>{});const W0=1024,H0=660;
  const cell=(g,x,y,cw,ch,s,fs,half)=>{g.save();g.beginPath();if(half===1)g.rect(x,y,cw,ch/2);else if(half===2)g.rect(x,y+ch/2,cw,ch/2);else g.rect(x,y,cw,ch);g.clip();
    g.fillStyle='#202228';rr(g,x,y,cw,ch,10);g.fill();g.fillStyle='#f3f0e7';g.font=`800 ${fs}px Man`;g.textAlign='center';g.textBaseline='middle';g.fillText(s,x+cw/2,y+ch/2+fs*.05);g.restore();
    g.fillStyle='rgba(0,0,0,.7)';g.fillRect(x,y+ch/2-2,cw,4);};
  // флажок в полёте: верхняя половина старой цифры падает (сжимается к оси), потом нижняя половина новой раскрывается вниз
  const flap=(g,x,y,cw,ch,a,b,f,fs)=>{cell(g,x,y,cw,ch,f>0?b:a,fs,1);cell(g,x,y,cw,ch,f>=1?b:a,fs,2);if(f<=0||f>=1||a===b)return;
    const m=y+ch/2;g.save();if(f<.5){const k=Math.cos(f*Math.PI);g.translate(0,m);g.scale(1,k);g.translate(0,-m);cell(g,x,y,cw,ch,a,fs,1);g.fillStyle=`rgba(0,0,0,${f*.9})`;g.fillRect(x,y,cw,ch/2);}
    else{const k=-Math.cos(f*Math.PI);g.translate(0,m);g.scale(1,k);g.translate(0,-m);cell(g,x,y,cw,ch,b,fs,2);g.fillStyle=`rgba(0,0,0,${(1-f)*.9})`;g.fillRect(x,y+ch/2,cw,ch/2);}g.restore();};
  T.draw=(n,f)=>{const g=T.g;g.fillStyle='#0d0e11';g.fillRect(0,0,W0,H0);const top='ДО ОТКРЫТИЯ',cw=82,gp=8;let x=(W0-(top.length*(cw+gp)-gp))/2;
    for(const c of top){if(c!==' ')cell(g,x,40,cw,120,c,80,0);x+=cw+gp;}
    const a=String(n).padStart(2,'0'),b=String(n-1).padStart(2,'0'),dw=190,dh=300,y0=220,x0=110;
    for(let i=0;i<2;i++)flap(g,x0+i*(dw+18),y0,dw,dh,a[i],b[i],f,250);
    g.fillStyle='#f3f0e7';g.font='800 150px Man';g.textAlign='left';g.textBaseline='middle';g.fillText('ДНЕЙ',x0+2*(dw+18)+36,y0+dh/2+10);T.needsUpdate=true;};T.draw(31,0);return T;}
// терминал и карта
function termTex(){const T=ctex(420,520,()=>{});T.draw=(st)=>{const g=T.g,w=420,h=520;g.fillStyle=st==='ok'?'#0f2a18':'#0c1220';g.fillRect(0,0,w,h);g.textAlign='center';
  if(st==='ok'){g.fillStyle='#46e07a';g.beginPath();g.arc(w/2,190,80,0,TAU);g.fill();g.strokeStyle='#0f2a18';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(w/2-38,192);g.lineTo(w/2-8,222);g.lineTo(w/2+42,160);g.stroke();
    g.fillStyle='#fff';g.font='900 54px Mont';g.fillText('ОПЛАЧЕНО',w/2,340);g.fillStyle='#9ad8ae';g.font='600 30px Man';g.fillText('187 400 ₽',w/2,392);}
  else{g.fillStyle='#8a9ab8';g.font='600 30px Man';g.fillText('К ОПЛАТЕ',w/2,120);g.fillStyle='#fff';g.font='900 76px Mont';g.fillText('187 400',w/2,210);g.font='800 46px Man';g.fillText('₽',w/2,268);
    g.strokeStyle='#4a8aff';g.lineWidth=6;for(let i=0;i<3;i++){g.globalAlpha=.9-i*.25;g.beginPath();g.arc(w/2,420,24+i*22,-Math.PI*.8,-Math.PI*.2);g.stroke();}g.globalAlpha=1;g.fillStyle='#8a9ab8';g.font='600 24px Man';g.fillText('приложите карту',w/2,490);}T.needsUpdate=true;};T.draw('pay');return T;}
function terminal3(par,x,y,z,ry=0){const G=new T3.Group();G.position.set(x,y,z);G.rotation.y=ry;par.add(G);
  const body=new T3.Mesh(new T3.RoundedBoxGeometry(.085,.03,.18,4,.012),M3('#18191d',{roughness:.35,metalness:.3}));body.position.y=.015;body.castShadow=true;body.receiveShadow=true;G.add(body);
  const T=termTex();const scr=new T3.Mesh(new T3.PlaneGeometry(.068,.084),new T3.MeshBasicMaterial({map:T,toneMapped:false}));scr.rotation.x=-Math.PI/2;scr.position.set(0,.0305,-.035);G.add(scr);
  const KT=ctex(300,240,(g,w,h)=>{g.fillStyle='#18191d';g.fillRect(0,0,w,h);for(let r=0;r<4;r++)for(let c=0;c<3;c++){g.fillStyle=r===3&&c===2?'#2fae5a':r===3&&c===0?'#c8452e':'#2c2e35';rr(g,18+c*94,10+r*57,80,46,8);g.fill();g.fillStyle='#d8d8de';g.font='700 26px Man';g.textAlign='center';g.textBaseline='middle';g.fillText(['1','2','3','4','5','6','7','8','9','✕','0','✓'][r*3+c],58+c*94,33+r*57);}});
  const kp=new T3.Mesh(new T3.PlaneGeometry(.068,.054),new T3.MeshStandardMaterial({map:KT,roughness:.5}));kp.rotation.x=-Math.PI/2;kp.position.set(0,.0305,.05);G.add(kp);
  return {G,T};}
function card3(par){const T=ctex(512,324,(g,w,h)=>{const l=g.createLinearGradient(0,0,w,h);l.addColorStop(0,'#2a2b30');l.addColorStop(1,'#08080a');g.fillStyle=l;g.fillRect(0,0,w,h);
  g.fillStyle='#c9a24a';rr(g,52,110,74,56,10);g.fill();g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=2;g.strokeRect(70,120,38,36);g.fillStyle='rgba(255,255,255,.85)';g.font='800 30px Man';g.fillText('МЕГАПОЛИС',52,70);g.font='600 26px JBM';g.fillStyle='rgba(255,255,255,.6)';g.fillText('••••  ••••  ••••  0417',52,236);g.font='700 22px Man';g.fillText('BLACK',52,286);});
  const m=new T3.Mesh(new T3.RoundedBoxGeometry(.0856,.0016,.054,2,.003),[M3('#111'),M3('#111'),new T3.MeshStandardMaterial({map:T,roughness:.3,metalness:.5}),M3('#111'),M3('#111'),M3('#111')]);m.castShadow=true;par.add(m);return m;}
let BILLT=null;function billTex(){if(BILLT)return BILLT;BILLT=ctex(512,220,(g,w,h)=>{g.fillStyle='#c9d4b8';g.fillRect(0,0,w,h);g.strokeStyle='#4a6a4a';g.lineWidth=6;g.strokeRect(10,10,w-20,h-20);g.fillStyle='#4a6a4a';g.beginPath();g.ellipse(w/2,h/2,58,74,0,0,TAU);g.fill();
  g.fillStyle='#c9d4b8';g.beginPath();g.ellipse(w/2,h/2-10,30,36,0,0,TAU);g.fill();g.fillStyle='#3a5a3a';g.font='900 64px Mont';g.fillText('100',30,80);g.fillText('100',w-150,h-30);g.font='800 22px Man';g.fillText('THE UNITED STATES OF AMERICA',100,40);});return BILLT;}
function bill3(par){const m=new T3.Mesh(new T3.PlaneGeometry(.156,.066),new T3.MeshStandardMaterial({map:billTex(),side:T3.DoubleSide,roughness:.8}));m.castShadow=true;par.add(m);return m;}
