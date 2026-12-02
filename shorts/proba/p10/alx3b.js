"use strict";
/* «Александр» v3 — персонажи и животные (02.12). Те же простые формы, что у Династии, но каждая — с объёмом от света сцены:
   герой со спины крупно (без ног), генералы и солдаты крупным планом, спрайты войск (с разбросом), конь на скелете
   с гладким силуэтом (стоит, дыбы, галоп, поклон), всадник, мальчик, слон с башней и двумя воинами, колесница с серпами,
   рука на мече, флаги. Всё рисуется на месте, свет — из setL() сцены. */

/* ================= герой со спины, крупно ================= */
// x,y — основание шеи; s — масштаб (голова ≈ 190 при s=1); t — время (ветер)
function heroBack(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);const w=Math.sin(t*1.7),w2=Math.sin(t*2.3+1);
  const skin=o.skin||'#d99a6a',cape=o.cape||'#b81f2b';
  // руки по бокам плаща
  shp(c,pR(-262,-18,104,980,52),skin,{d:.55,h:.32,v:.55,vk:.25,i:.35,r:.55,rd:4});
  shp(c,pR(164,-22,104,980,52),skin,{d:.45,h:.38,v:.55,vk:.25,i:.3,r:.7,rd:5});
  // белая туника на плечах
  shp(c,pE(-150,-14,86,40,-.12),'#efe8df',{d:.4,h:.3,i:.25,r:.6});shp(c,pE(152,-16,86,40,.12),'#efe8df',{d:.35,h:.35,i:.2,r:.7});
  // плащ: трапеция, низ уходит в темноту
  const cp=pS([[-160,-8],[-60,-14],[60,-14],[165,-10],[205,140],[228,520],[236,980],[0,1000],[-232,980],[-222,520],[-196,140]],.9);
  shp(c,cp,cape,{d:.55,h:.42,v:.62,vk:.2,i:.35,ib:20,id:10,r:.75,rd:5,rb:6,fx:g=>{
    for(const [fx0,fx1,a] of [[-92,-104,.55],[-6,-4,.55],[84,96,.5]]){fold(g,[[fx0+w*2,40],[(fx0+fx1)/2+w*4,500],[fx1+w*5,990]],10,'#4c070e',a,2);fold(g,[[fx0+12+w*2,50],[(fx0+fx1)/2+14+w*4,500],[fx1+14+w*5,990]],5,'#ff8a70',.12,2);}
    // косая полоса света от солнца
    g.globalCompositeOperation='screen';g.fillStyle=LG(g,240,-40,-200,700,[[0,'rgba(255,190,140,0)'],[.35,'rgba(255,190,140,.22)'],[.5,'rgba(255,200,150,.05)'],[1,'rgba(255,190,140,0)']]);g.fillRect(-260,-40,520,1050);g.globalCompositeOperation='source-over';}});
  // шея
  shp(c,pE(0,-10,58,34),skin,{d:.5,h:.3,i:.3,r:.4});
  // гребень и перья — за головой
  c.save();c.translate(6,-218);c.rotate(.03+w*.025);shp(c,pE(0,-138,38,130),'#d8252d',{d:.5,h:.4,i:.3,r:.8,rd:5,s:[14,-170,10,40,.35]});c.restore();
  c.save();c.translate(-62,-200);c.rotate(-.72+w2*.04);shp(c,pE(0,-104,38,124),'#f4f0ec',{d:.42,h:.25,i:.25,r:.95,rd:5,rb:6,sc:'#6a5a8a'});c.restore();
  c.save();c.translate(68,-200);c.rotate(.74-w2*.04);shp(c,pE(0,-104,38,124),'#f6f2ee',{d:.35,h:.35,i:.2,r:1,rd:6,rb:7,sc:'#6a5a8a'});c.restore();
  // голова (золотой шлем / волосы со спины)
  const hd=pS([[0,-252],[70,-232],[104,-160],[100,-80],[70,-24],[0,-6],[-70,-24],[-100,-80],[-104,-160],[-70,-232]],1);
  shp(c,hd,'#f0c24a',{d:.5,h:.45,v:.35,i:.3,r:.85,rd:5,rb:5,s:[46,-196,34,58,.4,.4],fx:g=>{for(let i=0;i<6;i++){const xx=-70+i*28;fold(g,[[xx,-230+Math.abs(xx)*.3],[xx*1.08,-140],[xx*1.02,-40]],5,'#a06a10',.22,1.5);}}});
  c.restore();}

/* ================= крупный план: генерал / солдат ================= */
// x,y — центр лица; s — масштаб (лицо ≈ 200 при s=1). o: pale 0..1, cl (веки) 0..1, talk 0..1, look [dx,dy], beard 'blk'|'gry'|null,
// tun — туника, cloak — накидка, scale — чешуя на накидке, plume — цвет плюмажа, young — без бороды
const A3SK='#c98a62',A3PL='#9ba3b6';
function bust3(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);if(o.rot)c.rotate(o.rot);
  const fr=o.fear||0,pk=Math.min(1,(o.pale||0)+fr*.22),sk=mixh(o.skin||A3SK,A3PL,pk),skd=mixh(mixh(o.skin||A3SK,'#5a2a20',.35),'#5a6278',pk),br=Math.sin(t*1.6+(o.ph||0))*1.5;
  c.translate(0,br);
  // тело: плечи высоко и широко, шея короткая (v4: не «кегля»)
  const tun=o.tun||'#2b4aa8',clk=o.cloak||'#c97c3c';
  shp(c,pS([[-100,198],[100,198],[272,262],[358,404],[374,1000],[-374,1000],[-358,404],[-272,262]],.9),tun,{d:.45,h:.3,v:.4,i:.35,ib:22,r:.5,rd:5});
  const cl=pS([[-30,212],[64,230],[206,258],[324,366],[364,560],[354,1000],[130,1000],[60,700],[20,420]],.9);
  shp(c,o.cloakLeft?flipP(cl):cl,clk,{d:.45,h:.32,v:.4,i:.35,ib:20,r:.55,rd:5,fx:o.scale?g=>scales(g,o.cloakLeft?-1:1,clk):null});
  if(o.lin)shp(c,pS([[-128,258],[128,258],[220,338],[240,1000],[-240,1000],[-220,338]],.9),o.lin,{d:.4,h:.3,v:.35,i:.3,r:.45,fx:g=>scales(g,0,o.lin)});
  shp(c,pE(o.cloakLeft?-62:62,256,16,16),'#e8b040',{d:.4,h:.5,i:.3,r:.6,s:[-4,-5,5,5,.8]});c.fillStyle='rgba(60,30,10,.6)';c.beginPath();c.arc(o.cloakLeft?-62:62,256,7,0,TAU);c.fill();
  // шея: толстая и короткая, тень под подбородком
  shp(c,pR(-84,96,168,140,44),sk,{d:.5,h:.25,v:.25,i:.3,r:.35,fx:g=>{g.globalCompositeOperation='multiply';g.fillStyle=LG(g,0,104,0,178,[[0,mixc('#ffffff',skd,.95)],[1,'#ffffff']]);g.fillRect(-90,98,180,84);
    g.fillStyle=LG(g,-84,0,84,0,[[0,mixc('#ffffff',skd,.5)],[.3,'#ffffff'],[.7,'#ffffff'],[1,mixc('#ffffff',skd,.5)]]);g.fillRect(-90,98,180,140);g.globalCompositeOperation='source-over';}});
  // уши
  for(const sx of [-1,1])shp(c,pE(sx*110,-4,16,27),sk,{d:.45,h:.2,i:.3,r:.3});
  // лицо: скулы и челюсть шире (v4)
  const face=pS([[-98,-126],[-110,-46],[-108,28],[-98,84],[-72,126],[-34,148],[0,152],[34,148],[72,126],[98,84],[108,28],[110,-46],[98,-126]],1);
  shp(c,face,sk,{d:.42,h:.3,v:.18,i:.32,ib:18,id:8,r:.45,rd:4,fx:g=>{
    g.globalCompositeOperation='multiply';g.fillStyle=LG(g,0,-100,0,-40,[[0,mixc('#ffffff',skd,o.hair?.3:1)],[1,'#ffffff']]);g.fillRect(-116,-130,232,92);g.globalCompositeOperation='source-over';
    g.fillStyle=RG(g,-66,36,0,36,[[0,`rgba(226,110,104,${.4*(1-pk)})`],[1,'rgba(226,110,104,0)']]);g.fillRect(-106,0,80,72);
    g.fillStyle=RG(g,66,36,0,36,[[0,`rgba(226,110,104,${.4*(1-pk)})`],[1,'rgba(226,110,104,0)']]);g.fillRect(26,0,80,72);}});
  // морщины на лбу от страха
  if(fr>.3){c.save();c.strokeStyle=`rgba(90,40,30,${.3*fr})`;c.lineWidth=3;c.lineCap='round';for(const yy of [-96,-82]){c.beginPath();c.moveTo(-40,yy+4);c.quadraticCurveTo(0,yy-6,40,yy+4);c.stroke();}c.restore();}
  // нос: тёмная сторона + кончик
  const nx=(o.look?o.look[0]:0)*3;
  c.save();c.fillStyle=`rgba(90,40,30,${.28+.1*pk})`;c.beginPath();c.moveTo(-6+nx,-30);c.quadraticCurveTo(-17+nx,20,-22+nx,44);c.quadraticCurveTo(-6+nx,53,0+nx,51);c.lineTo(4+nx,-30);c.closePath();c.fill();
  c.fillStyle=`rgba(255,220,190,${.22*(1-pk)})`;c.beginPath();c.ellipse(8+nx,41,8,5,0,0,TAU);c.fill();c.fillStyle='rgba(60,25,20,.55)';c.beginPath();c.ellipse(-10+nx,51,6.5,3,0,0,TAU);c.ellipse(12+nx,51,6.5,3,0,0,TAU);c.fill();c.restore();
  // глаза
  for(const sx of [-1,1])eye3(c,sx*48,-12,sx,o,t,sk);
  // брови (тревога — внутренние концы вверх; страх — выше и сведены)
  const wr=(o.worry??.6)+fr*.7,up=fr*12;c.save();c.fillStyle=o.brow||'#2a1812';for(const sx of [-1,1]){const y0=-52-wr*14-up,y2=-48+wr*7-up*.2,cy=(y0+y2)/2-9+wr*9;c.beginPath();c.moveTo(sx*(14-fr*4),y0);c.quadraticCurveTo(sx*48,cy,sx*88,y2);c.quadraticCurveTo(sx*50,cy+11,sx*(14-fr*4),y0+11);c.closePath();c.fill();}c.restore();
  // рот
  const tk=o.talk||0,my=92;c.save();
  if(fr>.2){// напряжённый открытый рот, видны зубы
    const mw=26+10*fr,mh=7+11*fr;c.fillStyle='#2a0c08';c.beginPath();c.moveTo(-mw,my+2);c.quadraticCurveTo(0,my-mh*.55,mw,my+2);c.quadraticCurveTo(mw*.7,my+mh,0,my+mh*1.05);c.quadraticCurveTo(-mw*.7,my+mh,-mw,my+2);c.closePath();c.fill();
    c.save();c.clip();c.fillStyle='#efe4d4';c.fillRect(-mw,my-mh*.6,mw*2,mh*.62);c.fillStyle='rgba(120,90,80,.35)';for(let i=-2;i<=2;i++)c.fillRect(i*mw*.36-1,my-mh*.6,2,mh*.62);c.restore();
    if(!o.beard){c.strokeStyle=mixc('#b8665a',A3PL,pk);c.lineWidth=4;c.beginPath();c.moveTo(-mw*.8,my+mh*.92);c.quadraticCurveTo(0,my+mh*1.25,mw*.8,my+mh*.92);c.stroke();}}
  else{if(!o.beard){c.fillStyle=mixc('#b8665a',A3PL,pk);c.beginPath();c.ellipse(0,my+4,22,6,0,0,TAU);c.fill();}
    c.fillStyle='#3a1610';c.beginPath();c.ellipse(0,my,20,2.6+tk*8,0,0,TAU);c.fill();}
  c.restore();
  // борода
  if(o.beard){const bc=o.beard==='gry'?mixc('#8a90a2','#b0b6c4',pk):mixc('#2a1a14','#3a3440',pk*.5);
    const bd=pS([[-110,0],[-106,64],[-92,124],[-56,176],[0,194],[56,176],[92,124],[106,64],[110,0],[86,28],[54,62],[24,68],[0,64],[-24,68],[-54,62],[-86,28]],.95);
    shp(c,bd,bc,{d:.42,h:.25,v:.25,i:.35,ib:16,r:.35,rc:'#ffd0a0',fx:g=>{for(let i=0;i<15;i++){const xx=-88+i*12.5;fold(g,[[xx,40+Math.abs(xx)*.2],[xx*.9,120],[xx*.6,170]],3,o.beard==='gry'?'#5a6070':'#100806',.25,1);}}});
    if(fr>.2){const mw=26+10*fr,mh=7+11*fr;c.fillStyle='#2a0c08';c.beginPath();c.moveTo(-mw,my+4);c.quadraticCurveTo(0,my-mh*.5,mw,my+4);c.quadraticCurveTo(mw*.7,my+mh+2,0,my+mh*1.05+2);c.quadraticCurveTo(-mw*.7,my+mh+2,-mw,my+4);c.closePath();c.fill();
      c.save();c.clip();c.fillStyle='#efe4d4';c.fillRect(-mw,my-mh*.55,mw*2,mh*.6);c.restore();}
    else{c.fillStyle='#2a0e0a';c.beginPath();c.ellipse(0,my+6,19,3+tk*9,0,0,TAU);c.fill();}}
  // капли пота
  if(fr>.2){const sp=(t*.9)%1;c.fillStyle="rgba(200,230,255,.9)";for(const [dx,dy,ph] of [[98,-100,0],[-96,-70,.45]]){const u=(sp+ph)%1;c.beginPath();c.ellipse(dx,dy+u*70,6,10,0,0,TAU);c.fill();}}
  // шлем или волосы
  if(o.hair)hair3(c,o);else helm3(c,o,t);
  c.restore();}
function hair3(c,o){const hc=o.hair,dk=mixh(hc,'#000000',.28),lt2=mixh(hc,'#ffffff',.22);
  // шапка: ниже и шире, край волной разной высоты (не «шарики»), пряди на лоб, завитки внутри штрихом (v4)
  const E0=[[-120,-22],[-131,-96],[-114,-160],[-64,-198],[0,-210],[64,-196],[112,-158],[131,-92],[120,-22]],bump=[9,13,8,15,10,14,7,12];
  const pth=new Path2D();pth.moveTo(E0[0][0],E0[0][1]);for(let i=1;i<E0.length;i++){const [x0,y0]=E0[i-1],[x1,y1]=E0[i],mx=(x0+x1)/2,my=(y0+y1)/2,nx=mx*.12,ny=(my+90)*.12,bb=bump[(i-1)%8];const L=Math.hypot(nx,ny)||1;pth.quadraticCurveTo(mx+nx/L*bb,my+ny/L*bb,x1,y1);}
  for(const [x,y] of [[104,-58],[92,-94],[60,-110],[24,-98],[-12,-112],[-50,-100],[-86,-104],[-106,-60]])pth.lineTo(x,y);pth.closePath();pth.b=[-140,-224,140,-10];
  shp(c,pth,hc,{d:.45,h:.3,i:.3,r:.4,rd:4});
  for(const [x0,y0,w,h,a] of [[-64,-104,20,28,.35],[-24,-108,18,26,-.05],[22,-100,18,28,-.35],[62,-104,18,24,-.6]]){c.save();c.translate(x0,y0);c.rotate(a);fl(c,pS([[-w*.6,-h*.6],[w*.6,-h*.6],[w*.3,h*.3],[0,h*.75],[-w*.3,h*.3]],.8),hc,{d:.3});c.restore();}
  c.save();c.strokeStyle=rgba(dk,.42);c.lineWidth=5;c.lineCap='round';for(const [x0,y0,r,a0] of [[-92,-120,16,.2],[-58,-162,18,.6],[-14,-178,17,1.1],[34,-170,18,1.6],[78,-138,16,2.2],[98,-96,14,2.7],[-102,-80,14,-.4],[-40,-136,14,.9],[16,-140,15,1.4],[60,-118,14,2]]){c.beginPath();c.arc(x0,y0,r,a0,a0+2.6);c.stroke();}
  c.strokeStyle=rgba(lt2,.35);c.lineWidth=6;c.beginPath();c.arc(-30,-148,62,-2.4,-1.6);c.stroke();c.restore();}
function flipP(p){const q=new Path2D();q.addPath(p,new DOMMatrix([-1,0,0,1,0,0]));const b=p.b;q.b=[-b[2],b[1],-b[0],b[3]];return q;}
function scales(g,side,col){g.save();for(let r=0;r<14;r++)for(let i=-12;i<12;i++){const x=i*34+(r%2)*17,y=330+r*30;
    g.strokeStyle='rgba(60,30,20,.28)';g.lineWidth=3;g.beginPath();g.arc(x,y,15,0,Math.PI);g.stroke();g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=2;g.beginPath();g.arc(x,y-3,13,0.2,Math.PI-.2);g.stroke();}g.restore();}
function eye3(c,ex,ey,sx,o,t,sk){const blink=Math.max(o.cl||0,(()=>{const b=(t*.9+(o.ph||0)*.37)%3.1;return b<.12?Math.sin(b/.12*Math.PI):0;})());
  const fr=o.fear||0,lk=o.look||[0,0],w=42,h=23*(1+fr*.32);c.save();c.translate(ex,ey);if(o.eyeS)c.scale(o.eyeS,o.eyeS);
  const wp=new Path2D();wp.moveTo(-w*sx*.95,2);wp.bezierCurveTo(-w*sx*.5,-h*1.15,w*sx*.5,-h*1.1,w*sx,-2);wp.bezierCurveTo(w*sx*.5,h*.85,-w*sx*.5,h*.8,-w*sx*.95,2);wp.closePath();
  // мягкая тень глазницы вместо обводки (v4: без «очков»)
  c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,0,-6,6,58,[[0,'rgba(150,96,80,.30)'],[1,'rgba(150,96,80,0)']]);c.fillRect(-62,-50,124,76);c.restore();
  c.save();c.clip(wp);c.fillStyle=o.blank?mixh(o.skin||'#d8dce4','#ffffff',.2):mixh('#efe6dc',sk,.16);c.fillRect(-50,-36,100,72);
  if(o.blank){c.fillStyle='rgba(60,70,100,.16)';c.fillRect(-50,-36,100,14);c.restore();c.strokeStyle='rgba(80,90,110,.3)';c.lineWidth=2;c.beginPath();c.moveTo(-w*sx*.95,2);c.bezierCurveTo(-w*sx*.5,-h*1.15,w*sx*.5,-h*1.1,w*sx,-2);c.stroke();c.restore();return;}
  c.fillStyle='rgba(110,70,60,.22)';c.fillRect(-50,-36,100,12);
  const ic=o.eyeC||'#3a2416',ir=19*(1-fr*.32),ix=lk[0]*11,iy=lk[1]*7+(fr?0:3);c.fillStyle=RG(c,ix,iy,0,ir,[[0,mixh(ic,'#ffffff',.25)],[.65,ic],[1,mixh(ic,'#000000',.5)]]);c.beginPath();c.arc(ix,iy,ir,0,TAU);c.fill();c.fillStyle='#0c0604';c.beginPath();c.arc(ix,iy,9*(1-fr*.4),0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(ix-6,iy-6,5,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.45)';c.beginPath();c.arc(ix+6,iy+6,2.2,0,TAU);c.fill();
  if(blink>0){c.fillStyle=sk;c.fillRect(-52,-38,104,(h*2.3+6)*blink);}
  c.restore();
  // верхнее веко — плотная линия, складка века над ней; нижнего контура нет
  const ly=-h*1.12+(h*2)*blink*.95;c.strokeStyle='#160a06';c.lineCap='round';c.lineJoin='round';c.lineWidth=6;c.beginPath();c.moveTo(-w*sx*.95,2+blink*4);c.bezierCurveTo(-w*sx*.5,ly,w*sx*.5,ly,w*sx*1.02,-1+blink*6);c.lineTo(w*sx*1.12,-6+blink*6);c.stroke();
  if(blink<.6){c.lineWidth=2.4;c.strokeStyle='rgba(90,44,30,.32)';c.beginPath();c.moveTo(-w*sx*.7,-h*1.25-4-fr*6);c.quadraticCurveTo(0,-h*1.62-6-fr*8,w*sx*.82,-h*1.12-4-fr*4);c.stroke();
    c.lineWidth=2;c.strokeStyle='rgba(90,44,30,.18)';c.beginPath();c.moveTo(-w*sx*.45,h*.72);c.quadraticCurveTo(0,h*.92,w*sx*.55,h*.6);c.stroke();}
  c.restore();}
function helm3(c,o,t){const hc=o.helm||'#dc8a3e',pl=o.plume||'#5a2a6a',w=Math.sin(t*2+(o.ph||0));c.save();c.translate(0,26);c.scale(1.06,1);
  // плюмаж за гребнем
  if(pl!=='none'){c.save();c.translate(18,-292);c.rotate(-.2+w*.04);shp(c,pS([[-18,10],[-30,-40],[-10,-86],[30,-104],[52,-80],[30,-60],[14,-20],[14,12]],1),pl,{d:.45,h:.35,i:.3,r:.7,rd:4});c.restore();}
  // нащёчники-ленты
  for(const sx of [-1,1])shp(c,pS([[sx*106,-98],[sx*128,-96],[sx*164,-14],[sx*146,-6]],.6),mixc(hc,'#7a3a12',.12),{d:.4,h:.3,i:.25,r:.5});
  // купол с гребнем
  const dome=pS([[-132,-96],[-136,-150],[-112,-208],[-64,-246],[-6,-262],[30,-300],[70,-312],[92,-290],[72,-268],[86,-236],[118,-200],[136,-150],[132,-96]],.95);
  shp(c,dome,hc,{d:.5,h:.42,v:.2,i:.3,ib:18,r:.7,rd:5,fx:g=>{g.strokeStyle='rgba(255,250,230,.55)';g.lineWidth=6;g.lineCap='round';g.filter='blur(1.5px)';g.beginPath();g.arc(-6,-120,118,-2.5,-1.75);g.stroke();g.filter='none';}});
  // обод с заклёпками
  const rim=pS([[-134,-124],[0,-132],[134,-124],[136,-94],[0,-100],[-136,-94]],.6);
  shp(c,rim,mixc(hc,'#8a4214',.18),{d:.45,h:.3,i:.3,r:.5});
  c.fillStyle='rgba(255,226,170,.9)';for(let i=0;i<11;i++){const xx=-115+i*23;c.beginPath();c.arc(xx,-112-Math.cos(xx/140)*2,4.2,0,TAU);c.fill();}
  // тень обода на лоб — уже в лице; блик на ободе
  c.fillStyle='rgba(255,240,210,.18)';c.fillRect(-130,-128,260,5);c.restore();}

/* ================= спрайты войск (кэш), с разбросом по оттенку ================= */
// македонец со спины / сверху-сзади. v — вариант (0..5). Высота ≈ 200 пикс.
function macSpr(v,hi){const q=hi?2:1;return cache('mac'+v+(hi?'h':''),140*q,230*q,(g)=>withL(0,-1,()=>{g.scale(q,q);g.translate(70,212);const tun=['#efe6d6','#e8ddca','#f3ebde','#e4d6c0','#ece2cf','#f1e6d0'][v%6],hel=['#d98a3c','#e09448','#cc7e34','#e39a50','#d4843a','#c97a36'][v%6],cr=['#c0302c','#f0e8e0','#b02a2a','#c0302c','#2a2a30','#c0302c'][v%6];
  shp(g,pR(-22,-50,16,52,6),'#6a3a28',{d:.5,h:.2,r:.4});shp(g,pR(6,-50,16,52,6),'#6a3a28',{d:.5,h:.2,r:.4});
  shp(g,pS([[-30,-150],[30,-150],[42,-60],[38,-40],[-38,-40],[-42,-60]],.8),tun,{d:.55,h:.35,v:.35,i:.3,r:.8,rd:3});
  g.fillStyle='#b8302a';for(let i=0;i<7;i++){g.fillRect(-36+i*10.5,-52,7,14);}
  shp(g,pR(-50,-148,18,70,9),'#d49a6a',{d:.5,h:.3,r:.6});shp(g,pR(32,-148,18,70,9),'#d49a6a',{d:.5,h:.3,r:.6});
  shp(g,pE(0,-176,30,32),hel,{d:.55,h:.45,i:.3,r:.9,rd:3,s:[8,-190,8,10,.5]});
  shp(g,pE(0,-206,8,22),cr,{d:.4,h:.3,r:.8});}));}
// перс спереди: тиара, борода, туника, штаны, круглый щит
function perSpr(v,hi){const q=hi?2:1;return cache('per'+v+(hi?'h':''),140*q,240*q,(g)=>withL(0,-1,()=>{g.scale(q,q);g.translate(70,222);const tun=['#5a2a8a','#3a3a9a','#7a2a6a','#4a2a7a','#8a3a3a','#2a4a8a'][v%6],tr=['#e09a3a','#d8b040','#c87a2a','#e0a848','#d08a30','#e8b850'][v%6],hd=['#e8c04a','#d8a840','#f0d060','#e0b448','#caa040','#f2cc5a'][v%6];
  shp(g,pR(-24,-62,18,64,7),tr,{d:.5,h:.2,r:.5});shp(g,pR(6,-62,18,64,7),tr,{d:.5,h:.2,r:.5});
  shp(g,pS([[-30,-158],[30,-158],[44,-60],[-44,-60]],.8),tun,{d:.5,h:.3,v:.3,i:.3,r:.7,rd:3});
  g.fillStyle='#e8b040';g.fillRect(-36,-104,72,8);
  shp(g,pE(0,-180,24,26),'#c58a60',{d:.45,h:.25,r:.5});g.fillStyle='#1e120c';g.beginPath();g.ellipse(0,-166,22,16,0,0,TAU);g.fill();
  shp(g,pS([[-25,-190],[-20,-208],[0,-215],[20,-208],[25,-190]],.8),hd,{d:.45,h:.4,r:.8,rd:3});
  if(v%3===0){shp(g,pE(-26,-96,24,24),v%2?'#e2b440':'#b0782e',{d:.45,h:.45,i:.3,r:.8,rd:3,s:[-18,-104,7,7,.5]});g.strokeStyle='rgba(90,50,10,.55)';g.lineWidth=2.5;g.beginPath();g.arc(-26,-96,18,0,TAU);g.stroke();}}));}
// древко с наконечником
function spear3(c,x,y,len,ang,w,o={}){const tx=x+Math.sin(ang)*len,ty=y-Math.cos(ang)*len;c.save();c.strokeStyle=o.col||'#3a2418';c.lineWidth=w;c.lineCap='round';c.beginPath();c.moveTo(x,y);c.lineTo(tx,ty);c.stroke();
  const tl=w*7,px=Math.cos(ang)*w*1.6,py=Math.sin(ang)*w*1.6,ux=Math.sin(ang),uy=-Math.cos(ang);
  c.fillStyle=o.tip||LG(c,tx-px,ty-py,tx+px,ty+py,[[0,'#8a94a8'],[.5,'#f2f6ff'],[1,'#b8c2d4']]);c.beginPath();c.moveTo(tx+ux*tl,ty+uy*tl);c.lineTo(tx+px,ty+py);c.lineTo(tx-ux*w,ty-uy*w);c.lineTo(tx-px,ty-py);c.closePath();c.fill();c.restore();}
// флаг на шесте: волна полосами, звезда/солнце
function flag3(c,x,y,w,h,t,col,o={}){c.save();const n=16,ph=o.ph||0,amp=o.amp??.16;
  c.strokeStyle='#2a1a14';c.lineWidth=Math.max(2,w*.035);c.beginPath();c.moveTo(x,y+(o.pole??h*3));c.lineTo(x,y-h*.05);c.stroke();c.fillStyle='#e8b040';c.beginPath();c.arc(x,y-h*.06,Math.max(2,w*.04),0,TAU);c.fill();
  for(let i=0;i<n;i++){const u0=i/n,u1=(i+1)/n,f=u=>Math.sin(u*4.2-t*5+ph)*h*amp*u,sh0=Math.cos(u0*4.2-t*5+ph);
    const x0=x+u0*w,x1=x+u1*w+1,y0=y+f(u0),y1=y+f(u1);c.fillStyle=mixc(col,sh0>0?'#ffffff':'#000000',Math.abs(sh0)*(sh0>0?.12:.32));
    c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.lineTo(x1,y1+h);c.lineTo(x0,y0+h);c.closePath();c.fill();}
  if(o.star){const u=.45,sx=x+u*w,sy=y+Math.sin(u*4.2-t*5+ph)*h*amp*u+h*.5,r=h*.28;c.fillStyle=o.star;c.beginPath();for(let i=0;i<16;i++){const a=i/16*TAU-Math.PI/2,rr=i%2?r*.32:r;c.lineTo(sx+Math.cos(a)*rr*.85,sy+Math.sin(a)*rr);}c.closePath();c.fill();
    c.fillStyle=mixc(o.star,'#ffffff',.3);c.beginPath();c.arc(sx,sy,r*.18,0,TAU);c.fill();}
  c.restore();}

/* ================= конь на скелете ================= */
// координаты коня: длина корпуса ≈ 105, центр бочки — 0, смотрит вправо (+x), y вниз; земля стоящего — y≈65.
// поза P: pitch (поворот корпуса вокруг piv), na — угол шеи, ha — угол головы (радианы от +x), FL/FR/HL/HR — [бедро/предплечье, пясть, бабка] (0 — вниз, + вперёд),
// tail — фаза хвоста, mane — фаза гривы, dy — подъём.
const HB=[[52,-4],[47,12],[30,19],[6,21],[-16,17],[-25,12],[-40,17],[-51,4],[-54,-10],[-50,-30],[-34,-41],[-14,-37],[6,-36],[26,-43],[40,-41],[50,-24]];
function hRig(P){const piv=P.piv||[-30,10],ca=Math.cos(P.pitch||0),sa=Math.sin(P.pitch||0),dy=P.dy||0;
  const T=(p)=>[piv[0]+(p[0]-piv[0])*ca-(p[1]-piv[1])*sa,piv[1]+(p[0]-piv[0])*sa+(p[1]-piv[1])*ca+dy];
  const body=HB.map(T),R={T,body};
  // ноги: точки сустав за суставом
  const leg=(att,L,an)=>{const a=T(att),b=sgp(a,an[0],L[0]),k=sgp(b,an[1],L[1]),f=sgp(k,an[2],L[2]);return [a,b,k,f,an[2]];};
  R.FL=leg([32,9],[26,17,7],P.FL);R.FR=leg([30,9],[26,17,7],P.FR);R.HL=leg([-28,7],[27,21,7],P.HL);R.HR=leg([-30,7],[27,21,7],P.HR);
  // шея и голова
  const nb=T([40,-26]),na=(P.na??-1)+(P.pitch||0)*.0,vx=Math.cos(na),vy=Math.sin(na),nl=P.nl||48,poll=[nb[0]+vx*nl,nb[1]+vy*nl];
  R.nb=nb;R.poll=poll;R.nv=[vx,vy];R.ha=P.ha??.95;
  const hx=Math.cos(R.ha),hy=Math.sin(R.ha),hs=P.hs||1.12;R.hx=[hx,hy];R.hn=[-hy,hx];// вдоль головы и к челюсти
  R.H=(u,v)=>[poll[0]+(hx*u-hy*v)*hs,poll[1]+(hy*u+hx*v)*hs];
  R.tail=T([-50,-30]);R.saddle=T([6,-37]);R.withers=T([26,-43]);R.pitch=P.pitch||0;
  R.ground=Math.max(...['FL','FR','HL','HR'].map(k=>R[k][3][1]+6));return R;}
function hLeg(L,front){const [a,b,k,f,pa]=L,mid=(p,q,u)=>[p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u];
  const pts=front?[a,mid(a,b,.45),b,mid(b,k,.5),k,f]:[a,mid(a,b,.4),b,mid(b,k,.5),k,f],ws=front?[16,12.5,8.5,6.2,7.8,5.6]:[20,13.5,9,6.2,7.8,5.6];
  const p=pL(pts,ws,.6),hv=[Math.sin(pa),Math.cos(pa)],pv=[hv[1],-hv[0]],hb=[f[0]+hv[0]*6.5,f[1]+hv[1]*6.5],hp=new Path2D();
  hp.moveTo(f[0]+pv[0]*3.4,f[1]+pv[1]*3.4);hp.lineTo(hb[0]+pv[0]*4.6+hv[0]*.5,hb[1]+pv[1]*4.6);hp.lineTo(hb[0]-pv[0]*4.6,hb[1]-pv[1]*4.6);hp.lineTo(f[0]-pv[0]*3.4,f[1]-pv[1]*3.4);hp.closePath();
  return [p,hp];}
function hNeck(R){const [vx,vy]=R.nv,nx=vy,ny=-vx,nb=R.nb,pl=R.poll,arc=5,q=[[nb[0]-nx*2,nb[1]-ny*2],[nb[0]+vx*16+nx*arc,nb[1]+vy*16+ny*arc],[nb[0]+vx*33+nx*arc*1.1,nb[1]+vy*33+ny*arc*1.1],[pl[0],pl[1]]];
  return pL(q,[38,27,21,18],.4);}
function hHead(R){const H=R.H;return pS([[-3,-7],[4,-10],[16,-9.8],[30,-8],[39,-6.5],[44,-3],[44.6,3.6],[39,7.2],[30,7.6],[19,10.5],[10,14.5],[2,13],[-3,6]].map(p=>H(p[0],p[1])),1);}
function hEars(R){const [hx,hy]=R.hx,f=[hy,-hx],d=nrm(-hx*.8+f[0]*.4,-hy*.8+f[1]*.4);const ear=(o,l)=>{const b=R.H(1+o,-8.5),tip=[b[0]+d[0]*l,b[1]+d[1]*l],q=[R.H(-2+o,-6.5),tip,R.H(5+o,-9.5)];return pS(q,.35);};return [ear(0,13),ear(3.5,11.5)];}
function hTail(R,t,ph){const r=R.tail,a0=2.45+(R.pitch||0)*.6+Math.sin(t*2.2+ph)*.12,q=[r];let ang=a0,p=r;
  for(let i=0;i<5;i++){ang-=(i?(.15+Math.sin(t*3+i*.8+ph)*.08):0);const l=[0,13,14,13,12][i]||12;if(i){p=[p[0]+Math.cos(ang)*l,p[1]+Math.sin(ang)*l];q.push(p);}}
  return pL(q,[8,14,17,15,9],.7);}
function hMane(R,t){const [vx,vy]=R.nv,nx=vy,ny=-vx,nb=R.nb,pl=R.poll,q=[];const n=9;
  for(let i=0;i<=n;i++){const u=i/n,bx=lp(nb[0]+nx*14,pl[0]+nx*7,u)+(nx*5)*Math.sin(u*Math.PI),by=lp(nb[1]+ny*14,pl[1]+ny*7,u)+(ny*5)*Math.sin(u*Math.PI);q.push([bx,by]);
    if(i<n){const um=(i+.5)/n,sw=Math.sin(t*4+i)*2,mx=lp(nb[0],pl[0],um)+nx*(22+sw)-vx*7,my=lp(nb[1],pl[1],um)+ny*(22+sw)-vy*7;q.push([mx,my]);}}
  for(let i=n;i>=0;i--){const u=i/n;q.push([lp(nb[0],pl[0],u),lp(nb[1],pl[1],u)]);}
  return pP(q);}
// нарисовать коня: x,y — точка (0,0) коня на экране, s — пикселей на единицу, dir — 1 вправо, -1 влево
function horse3(c,P,x,y,s,dir,t,o={}){const R=hRig(P),col=o.col||'#17141c',far=o.far||mixc(col,'#000000',.35);
  const bbx=[x-105*s,y-(o.top??170)*s,x+105*s,y+(o.bot??85)*s];
  uni(c,g=>{g.translate(x,y);g.scale(dir*s,s);
    for(const k of ['FR','HR']){const [lp1,hp]=hLeg(R[k],k[0]==='F');g.fillStyle=far;g.fill(lp1);g.fillStyle='#0c0a0e';g.fill(hp);}
    g.fillStyle=col;g.fill(hTail(R,t,o.tph||0));
    g.fill(pS(R.body,1));g.fill(hNeck(R));g.fill(hHead(R));for(const e of hEars(R))g.fill(e);
    for(const k of ['HL','FL']){const [lp1,hp]=hLeg(R[k],k[0]==='F');g.fillStyle=col;g.fill(lp1);g.fillStyle='#0c0a0e';g.fill(hp);}
    g.fillStyle=mixc(col,'#000000',.15);g.fill(hMane(R,t));
    // грани как у них: чуть светлее плоскости груди, плеча, крупа
    g.globalCompositeOperation='source-atop';const fc=o.facet||'#ffffff';
    for(const [q,a] of [[[[52,-4],[30,-30],[26,8]],.07],[[[26,-43],[12,-8],[30,-30]],.05],[[[-34,-41],[-52,-10],[-22,-6]],.06],[[[-14,-37],[6,-36],[-6,0]],.03]]){g.fillStyle=rgba(fc,a);g.fill(pP(q.map(R.T)));}
    g.globalCompositeOperation='source-over';},{bb:bbx,d:o.d??.45,v:o.v??.25,i:o.i??.45,r:o.r??1,rd:o.rd??Math.max(3,s*1.6),halo:o.halo??.6,blur:o.blur,a:o.a,rc:o.rc,hl:o.hl});
  // глаз, ноздря, уздечка
  c.save();c.translate(x,y);c.scale(dir*s,s);
  const E=R.H(10,-3.5);c.fillStyle='#f4f0ea';c.beginPath();c.ellipse(E[0],E[1],3.2,2.2,R.ha,0,TAU);c.fill();c.fillStyle='#0a0808';c.beginPath();c.arc(E[0]+R.hx[0]*.8,E[1]+R.hx[1]*.8,1.5,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(E[0]+R.hx[0]*.3-.4,E[1]-.6,.6,0,TAU);c.fill();
  const N=R.H(40,-.5);c.fillStyle='rgba(70,60,70,.9)';c.beginPath();c.ellipse(N[0],N[1],2.2,1.3,R.ha,0,TAU);c.fill();
  if(o.bridle!==0){c.strokeStyle=o.br||'#d8262c';c.lineWidth=1.6;c.lineCap='round';const a=R.H(4,-9),b=R.H(4,12),m=R.H(34,-6),n=R.H(34,6.2);
    c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.moveTo(m[0],m[1]);c.lineTo(n[0],n[1]);const e1=R.H(4,1.5),e2=R.H(34,0);c.moveTo(e1[0],e1[1]);c.lineTo(e2[0],e2[1]);c.stroke();
    if(o.reins){const p=R.H(38,5.5);c.lineWidth=1.3;c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(lp(p[0],o.reins[0],.5),Math.max(p[1],o.reins[1])+6,o.reins[0],o.reins[1]);c.stroke();}}
  if(o.blanket){const a=R.T([-18,-37]),b=R.T([8,-37]),cc2=R.T([10,-8]),d=R.T([-20,-6]);c.fillStyle=o.blanket;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(cc2[0],cc2[1]);c.lineTo(d[0],d[1]);c.closePath();c.fill();
    c.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<5;i++){const u=.15+i*.17,p0=[lp(d[0],cc2[0],u),lp(d[1],cc2[1],u)],p1=[lp(a[0],b[0],u),lp(a[1],b[1],u)];c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(lp(p0[0],p1[0],.35),lp(p0[1],p1[1],.35));c.lineWidth=1.8;c.strokeStyle='rgba(255,255,255,.85)';c.stroke();}}
  c.restore();return R;}
// позы
const HPOSE={
  stand:{pitch:0,na:-1.02,ha:.98,FL:[.02,0,.55],FR:[-.05,-.03,.5],HL:[-.36,.06,.5],HR:[-.28,.12,.55]},
  rear:{pitch:-.86,na:-1.5,ha:.62,FL:[2.05,.35,-.35],FR:[1.62,-.05,-.6],HL:[.48,-.22,.5],HR:[.36,-.32,.45]},
  buck:{pitch:-.62,na:-1.25,ha:.5,FL:[1.7,.5,-.2],FR:[1.25,.05,-.5],HL:[.42,-.18,.5],HR:[.3,-.28,.45]},
  bow:{pitch:.04,na:-.12,ha:1.42,nl:50,FL:[.12,.08,.6],FR:[-.06,-.04,.5],HL:[-.36,.06,.5],HR:[-.3,.12,.55]}};
function hMix(a,b,k){const o={};for(const key in a){const va=a[key],vb=b[key]??va;o[key]=Array.isArray(va)?va.map((v,i)=>lp(v,vb[i],k)):typeof va==='number'?lp(va,vb,k):va;}return o;}
// галоп: циклы ног по ключам, фазы ног со сдвигом
const GF=[[.55,.5,.7],[.25,.22,.75],[-.1,-.08,.45],[-.45,-.4,-.05],[-.55,-1.3,-1.6],[-.1,-1.75,-2.1],[.6,-.7,-1.1],[.95,.4,.1]];
const GH=[[.35,.55,.8],[.1,.3,.7],[-.25,.05,.55],[-.6,-.35,.1],[-.85,-.6,-.6],[-.55,.15,-.4],[-.05,.85,.1],[.3,.8,.5]];
function cyc(K,ph){const n=K.length,u=((ph%1)+1)%1*n,i=Math.floor(u),f=u-i,a=K[(i+n-1)%n],b=K[i],c2=K[(i+1)%n],d=K[(i+2)%n];
  return b.map((_,j)=>.5*((2*b[j])+(-a[j]+c2[j])*f+(2*a[j]-5*b[j]+4*c2[j]-d[j])*f*f+(-a[j]+3*b[j]-3*c2[j]+d[j])*f*f*f));}
function hGal(ph){return {pitch:.07*Math.sin(TAU*(ph-.15)),dy:-3.5*Math.max(0,Math.sin(TAU*(ph+.1))),na:-.82+.1*Math.sin(TAU*(ph+.25)),ha:.72+.1*Math.sin(TAU*(ph+.3)),
  HR:cyc(GH,ph),HL:cyc(GH,ph+.08),FR:cyc(GF,ph+.32),FL:cyc(GF,ph+.4)};}

/* ================= всадник (Александр) на коне, сбоку, смотрит вправо ================= */
function rider3(c,R,x,y,s,dir,t,o={}){const sd=R.saddle,pt=R.pitch*.55,rs=o.rs??1.28;c.save();c.translate(x,y);c.scale(dir*s,s);c.translate(sd[0],sd[1]);c.rotate(pt+(o.lean||0));c.scale(rs,rs);
  const w=Math.sin(t*6+(o.ph||0)),wind=o.wind??1;
  // плащ назад
  const cp=pS([[-2,-36],[6,-30],[-6,-4],[-30-12*wind,12+w*3],[-58-20*wind,10+w*5],[-62-26*wind,-4+w*6],[-36-14*wind,-22+w*3],[-14,-34]],.9);
  shp(c,cp,'#b51e2a',{d:.5,h:.4,i:.3,r:.8,rd:2.2,rb:2.4,ib:5,id:3});
  // бедро и голень вдоль бока
  shp(c,pL([[0,-2],[12,6],[10,26]],[11,8,6.5],.6),'#d8a06a',{d:.45,h:.35,i:.3,ib:4,id:2,r:.6,rd:1.5,rb:1.6});
  c.strokeStyle='rgba(90,50,20,.8)';c.lineWidth=1.2;c.beginPath();c.moveTo(7,22);c.lineTo(13,24);c.moveTo(7,26);c.lineTo(13,27);c.stroke();
  // юбка-птеруги: красно-белые полосы
  const sk=pP([[-8,-8],[10,-8],[14,6],[-10,6]]);shp(c,sk,'#c8282e',{d:.3,h:.3,r:.5,rd:1.2,rb:1.2,ib:3,id:1.5});c.fillStyle='rgba(255,255,255,.88)';for(let i=0;i<4;i++){c.fillRect(-7+i*5.4,-6,2.2,11);}
  // туника
  shp(c,pR(-8,-38,18,32,7),'#f1ece2',{d:.4,h:.35,i:.3,ib:4,id:2,r:.8,rd:1.5,rb:1.6});
  c.fillStyle='#e7b23e';c.beginPath();c.arc(2,-26,3.2,0,TAU);c.fill();c.strokeStyle='#e7b23e';c.lineWidth=1.6;c.beginPath();c.moveTo(-7,-14);c.lineTo(9,-20);c.stroke();
  // руки вперёд к поводьям
  shp(c,pL([[3,-32],[12,-22],[24,-24]],[7,6,5.5],.7),'#d8a06a',{d:.45,h:.35,i:.3,ib:4,id:2,r:.7,rd:1.5,rb:1.6});
  // голова в профиль: лицо, волосы-шлем, гребень, перья
  const hx=2,hy=-46;
  for(const [dx,a] of [[-10,-.9],[-4,-1.15]]){c.save();c.translate(hx+dx,hy-8);c.rotate(a+w*.05*wind);shp(c,pE(0,-9,3.6,11),'#f6f2ee',{d:.35,h:.3,r:.9,rd:1.2,rb:1.2,ib:3,id:1.5,sc:'#6a5a8a'});c.restore();}
  c.save();c.translate(hx-2,hy-9);c.rotate(-.25);c.strokeStyle='#d8262c';c.lineWidth=3.6;c.lineCap='round';c.beginPath();c.arc(0,0,9,-2.8,-.9);c.stroke();c.restore();
  shp(c,pS([[hx-7,hy-6],[hx+5,hy-9],[hx+9,hy-4],[hx+10,hy+2],[hx+8,hy+7],[hx+3,hy+9],[hx-4,hy+7],[hx-8,hy+1]],1),'#e6ac78',{d:.4,h:.35,i:.3,ib:3,id:1.5,r:.7,rd:1.2,rb:1.2});
  c.fillStyle='#e9bc44';c.beginPath();c.moveTo(hx-8,hy+2);c.quadraticCurveTo(hx-9,hy-9,hx+2,hy-10);c.quadraticCurveTo(hx+9,hy-9,hx+8,hy-5);c.quadraticCurveTo(hx+1,hy-6,hx-3,hy-2);c.quadraticCurveTo(hx-4,hy+3,hx-8,hy+4);c.closePath();c.fill();
  c.fillStyle='#2a1610';c.fillRect(hx+4,hy-2,2.6,1.1);c.strokeStyle='rgba(60,30,20,.7)';c.lineWidth=.9;c.beginPath();c.moveTo(hx+10,hy+1);c.lineTo(hx+12,hy+3.2);c.lineTo(hx+10,hy+3.6);c.stroke();
  c.restore();
  // где руки — для поводьев
  const hc=Math.cos(pt+(o.lean||0)),hs=Math.sin(pt+(o.lean||0));return [x+dir*s*(sd[0]+rs*(24*hc+24*hs)),y+s*(sd[1]+rs*(24*hs-24*hc))];}

/* ================= мальчик (12 лет) — в манеже ================= */
function boy3(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale((o.dir||1)*s,s);const r=o.reach||0,st=Math.sin(t*5)*(o.walk||0);
  shp(c,pL([[-4,-40],[-6-st*4,-18],[-5-st*6,0]],[8,7,6.5],.6),'#d9a070',{d:.45,h:.3,r:.6,rd:1.4,rb:1.4,ib:3,id:1.5});
  shp(c,pL([[4,-40],[6+st*4,-18],[6+st*6,0]],[8,7,6.5],.6),'#d9a070',{d:.45,h:.3,r:.6,rd:1.4,rb:1.4,ib:3,id:1.5});
  shp(c,pS([[-9,-74],[9,-74],[13,-38],[-13,-38]],.7),'#f1ebe0',{d:.4,h:.35,r:.8,rd:1.4,rb:1.4,ib:4,id:2});c.fillStyle='#d8a040';c.fillRect(-12,-52,24,2.4);
  const ra=lp(.3,-1.85,r);shp(c,pL([[7,-70],[7+Math.sin(ra+Math.PI)*-12,-70+Math.cos(ra+Math.PI)*-12],[7+Math.sin(ra+Math.PI)*-24,-70+Math.cos(ra+Math.PI)*-24]],[6,5.2,4.6],.7),'#d9a070',{d:.4,h:.35,r:.7,rd:1.4,rb:1.4,ib:3,id:1.5});
  shp(c,pL([[-7,-70],[-11,-56],[-10,-44]],[6,5.2,4.6],.7),'#d9a070',{d:.4,h:.3,r:.5,rd:1.4,rb:1.4,ib:3,id:1.5});
  shp(c,pE(0,-86,9,10.5),'#e1a874',{d:.4,h:.35,r:.6,rd:1.3,rb:1.3,ib:3,id:1.5});
  c.fillStyle='#ecc04c';c.beginPath();c.ellipse(-1,-91,9.6,7.4,0,Math.PI,TAU);c.fill();c.beginPath();c.ellipse(-4,-88,6,6,0,Math.PI*.8,Math.PI*1.6);c.fill();
  c.fillStyle='#2a1610';c.fillRect(4,-87,2.2,1.2);
  c.restore();}

/* ================= слон с башней и двумя воинами (смотрит влево) ================= */
// x,y — земля под центром; s — масштаб (корпус ≈ 420 при s=1); ph — фаза шага
function elephant3(c,x,y,s,t,ph,o={}){const col=o.col||'#6573a3',far=mixc(col,'#1a1a30',.32);
  const L=(i)=>{const p=((ph+[0,.25,.5,.75][i])%1+1)%1,lift=p<.3?Math.sin(p/.3*Math.PI):0,sw=p<.3?lp(-1,1,p/.3):lp(1,-1,(p-.3)/.7);return [sw*16,lift*18];};
  const bob=Math.sin(ph*TAU*2)*3,trunk=Math.sin(t*1.4)*.12,ear=Math.sin(t*2.1)*.06;
  const bb=[x-360*s,y-560*s,x+300*s,y+30*s];
  gsh(c,x-10*s,y-2*s,330*s,46*s,.55);for(const lx of [-128,-70,92,150])gsh(c,x+lx*s,y-2*s,60*s,14*s,.5);
  uni(c,g=>{g.translate(x,y);g.scale(s,s);
    // дальние ноги
    for(const [i,lx] of [[1,-70],[3,92]]){const [dx,dl]=L(i);g.fillStyle=far;g.fill(pS([[lx-40+dx,-150],[lx+38+dx,-150],[lx+36+dx*1.2,-20-dl],[lx+30+dx*1.3,-4-dl],[lx-32+dx*1.3,-4-dl],[lx-38+dx*1.2,-20-dl]],.7));}
    g.translate(0,bob);
    // хвост
    g.strokeStyle=mixc(col,'#000000',.2);g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(222,-210);g.quadraticCurveTo(245+Math.sin(t*2)*8,-150,236+Math.sin(t*2)*12,-96);g.stroke();
    // корпус
    g.fillStyle=col;g.fill(pS([[-120,-300],[-30,-345],[70,-350],[160,-326],[220,-270],[238,-180],[220,-100],[160,-62],[40,-52],[-80,-62],[-150,-104],[-180,-196],[-165,-262]],1));
    // голова и хобот
    g.fill(pS([[-150,-320],[-205,-338],[-262,-318],[-292,-262],[-296,-196],[-272,-150],[-226,-136],[-170,-150],[-140,-210]],1));
    const tp=[[-276,-210],[-304+trunk*20,-140],[-306+trunk*55,-72],[-292+trunk*80,-26],[-268+trunk*95,-6]];g.fill(pL(tp,[72,54,42,33,27],.8));
    // ближние ноги
    for(const [i,lx] of [[0,-128],[2,150]]){const [dx,dl]=L(i);g.fillStyle=col;g.fill(pS([[lx-42+dx,-160],[lx+40+dx,-160],[lx+38+dx*1.2,-22-dl-bob],[lx+33+dx*1.3,-4-dl-bob],[lx-35+dx*1.3,-4-dl-bob],[lx-40+dx*1.2,-22-dl-bob]],.7));}
    // ухо (темнее)
    g.save();g.translate(-150,-250);g.scale(1+ear,1);g.fillStyle=mixc(col,'#1a1a3a',.28);g.fill(pS([[-28,-58],[34,-66],[74,-24],[76,62],[48,128],[2,138],[-26,90],[-34,10]],1));g.restore();},
    {bb,d:.45,v:.3,i:.5,r:.85,rd:Math.max(3,s*7),halo:.5,blur:o.blur,a:o.a});
  // детали поверх: бивень, глаз, налобник, ногти, попона, башня с воинами
  c.save();c.translate(x,y+bob*s);c.scale(s,s);
  shp(c,pS([[-262,-118],[-300,-104],[-352,-108],[-380,-128],[-356,-118],[-306,-90],[-258,-96]],.8),'#f3ead6',{d:.35,h:.4,i:.25,ib:6,id:3,r:.8,rd:3,rb:3});
  c.fillStyle='#120c16';c.beginPath();c.ellipse(-232,-252,7,7.5,0,0,TAU);c.fill();c.strokeStyle='rgba(20,10,30,.4)';c.lineWidth=3;c.beginPath();c.arc(-232,-252,13,-2.6,-.6);c.stroke();
  shp(c,pS([[-270,-300],[-196,-316],[-190,-282],[-266,-268]],.7),'#e3b040',{d:.4,h:.45,i:.25,r:.7,rd:3,rb:3,ib:6,id:3});c.fillStyle='#c22a2a';c.beginPath();c.arc(-230,-292,9,0,TAU);c.fill();c.fillStyle='rgba(255,210,200,.7)';c.beginPath();c.arc(-233,-295,3,0,TAU);c.fill();
  for(const [i,lx] of [[0,-128],[2,150]]){const [dx,dl]=L(i);c.fillStyle='rgba(235,228,220,.9)';for(let k=0;k<3;k++){c.beginPath();c.ellipse(lx-20+k*20+dx*1.3,-12-dl-bob,8,6,0,0,TAU);c.fill();}}
  // попона
  shp(c,pR(-62,-360,236,186,10),'#b11f26',{d:.45,h:.35,v:.35,i:.35,ib:14,id:7,r:.6,rd:3,rb:3});
  c.strokeStyle='#e6b244';c.lineWidth=8;c.strokeRect(-50,-348,212,162);
  c.fillStyle='#e6b244';for(let i=0;i<9;i++){const xx=-58+i*26;c.beginPath();c.moveTo(xx,-174);c.lineTo(xx+26,-174);c.lineTo(xx+13,-146);c.closePath();c.fill();}
  // башня
  shp(c,pR(-30,-474,188,122,6),'#7a4a2a',{d:.45,h:.3,v:.25,i:.35,ib:12,id:6,r:.5,rd:3,rb:3,fx:g=>{g.strokeStyle='rgba(40,20,10,.55)';g.lineWidth=4;for(let i=1;i<5;i++){g.beginPath();g.moveTo(-30,-474+i*25);g.lineTo(158,-474+i*25);g.stroke();}}});
  for(let i=0;i<5;i++)shp(c,pR(-30+i*40,-498,28,28,3),'#6a3e22',{d:.4,h:.3,r:.5,rd:2,rb:2,ib:4,id:2,i:.3});
  // два воина в башне
  for(const [wx,tc] of [[22,'#2a6ab0'],[98,'#6a3aa8']]){const sp=Math.sin(t*1.2+wx)*.04;spear3(c,wx+20,-430,200,-.3+sp,6,{});
    shp(c,pR(wx-20,-552,40,84,12),tc,{d:.4,h:.3,r:.7,rd:2,rb:2,ib:4,id:2});shp(c,pE(wx,-574,19,20),'#c58a60',{d:.4,h:.3,r:.6,rd:2,rb:2,ib:3,id:1.5});
    c.fillStyle='#1c120c';c.beginPath();c.ellipse(wx+3,-561,17,12,0,0,TAU);c.fill();shp(c,pS([[wx-20,-580],[wx-15,-602],[wx,-610],[wx+15,-602],[wx+20,-580]],.8),'#e8c04a',{d:.4,h:.4,r:.8,rd:2,rb:2,ib:3,id:1.5});
    shp(c,pL([[wx+10,-540],[wx+26,-520],[wx+28,-506]],[11,10,9],.6),'#c58a60',{d:.4,h:.3,r:.5,rd:2,rb:2,ib:3,id:1.5});}
  c.restore();}

/* ================= колесница с серпами: колесо, кузов, возничий (лошади — horse3 отдельно) ================= */
function chariot3(c,x,y,s,t,spin,o={}){c.save();c.translate(x,y);c.scale((o.dir||1)*s,s);
  // возничий — человек в рост: пурпур, золотой шлем, борода, руки вперёд к поводьям
  manC(c,poseStand(12,-46,.62,{shR:-1.2,elR:.4,shL:-.95,elL:.55,lean:.16,neck:.06}),.62,'persD',t,{});
  // кузов
  shp(c,pS([[-70,-150],[70,-150],[86,-120],[80,-40],[-74,-40],[-86,-110]],.7),'#a8282a',{d:.45,h:.35,v:.3,i:.35,ib:12,id:6,r:.6,rd:3,rb:3});
  c.strokeStyle='#e6b244';c.lineWidth=6;c.beginPath();c.moveTo(-72,-140);c.lineTo(76,-140);c.stroke();
  // дышло к лошадям
  c.strokeStyle='#4a2a18';c.lineWidth=9;c.beginPath();c.moveTo(70,-70);c.quadraticCurveTo(200,-90,330,-150);c.stroke();
  // колесо: обод, спицы (размыты вращением), ступица, серп
  const R=72;c.save();c.translate(0,-R+4);
  c.strokeStyle='#4a2414';c.lineWidth=12;c.beginPath();c.arc(0,0,R-6,0,TAU);c.stroke();c.strokeStyle='#a8562a';c.lineWidth=5;c.beginPath();c.arc(0,0,R-6,-2.4,-.6);c.stroke();
  for(let k=0;k<5;k++){c.globalAlpha=k?.22:.85;c.strokeStyle='#5a2e18';c.lineWidth=6;c.beginPath();for(let i=0;i<8;i++){const a=spin-k*.06+i/8*TAU;c.moveTo(0,0);c.lineTo(Math.cos(a)*(R-12),Math.sin(a)*(R-12));}c.stroke();}c.globalAlpha=1;
  shp(c,pE(0,0,16,16),'#d8a040',{d:.4,h:.45,r:.6,rd:2,rb:2,ib:4,id:2});
  // серп на оси: изогнутое лезвие
  const bl=pS([[8,6],[60,18],[120,44],[176,96],[146,62],[96,30],[44,14]],.6);shp(c,bl,'#e6ebf4',{d:.35,h:.5,i:.2,ib:4,id:2,r:.9,rd:2,rb:2,rc:'#ffffff'});
  const gl=(Math.sin(t*3)+1)/2;c.fillStyle=`rgba(255,255,255,${.5*gl})`;c.beginPath();c.ellipse(120,44,16,4,.5,0,TAU);c.fill();
  c.restore();c.restore();}

/* ================= рука на мече (вставка) ================= */
function handSword(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);const sq=o.sq||0,al=-.55,ux=Math.cos(al),uy=Math.sin(al),vx=-uy,vy=ux,sk=o.skin||'#c8865c';
  const P=(u,v)=>[u*ux+v*vx,u*uy+v*vy];
  // предплечье и запястье: уходят вверх-вправо из тыльной стороны кисти
  const B=P(30,-70),A=[.27,-.96];shp(c,pL([B,[B[0]+A[0]*260,B[1]+A[1]*260],[B[0]+A[0]*560,B[1]+A[1]*560],[B[0]+A[0]*900,B[1]+A[1]*900]],[176,196,214,226],.2),sk,{d:.5,h:.42,v:.15,i:.4,ib:26,id:12,r:.55,rd:5,rb:5,fx:g=>{g.strokeStyle='rgba(255,250,240,.6)';g.lineWidth=14;g.lineCap='round';g.filter='blur(5px)';g.beginPath();g.moveTo(B[0]+A[0]*150+30,B[1]+A[1]*150);g.lineTo(B[0]+A[0]*700+40,B[1]+A[1]*700);g.stroke();g.filter='none';}});
  // меч поперёк кулака
  c.save();c.rotate(al);
  // тот же меч, что у Александра на поясе в каждом кадре (swordA), только крупно
  swordA(c,-135,0,Math.PI,4.4,{L:150});
  // ладонь сзади рукояти
  shp(c,pS([[-96,-26],[-60,-104],[60,-118],[150,-92],[176,-30],[150,10],[-80,10]],.9),sk,{d:.45,h:.35,i:.35,ib:14,id:7,r:.5,rd:3,rb:3});
  // четыре пальца поперёк рукояти, ногти на кончиках
  for(let i=0;i<4;i++){const u=-70+i*50,fl=126-Math.abs(i-1.5)*10+sq*4;shp(c,pR(u-24,-30,48,fl,24),mixc(sk,'#000000',i%2?.06:0),{d:.42,h:.35,v:.3,i:.4,ib:10,id:5,r:.55,rd:3,rb:3});
    c.fillStyle='rgba(255,232,214,.65)';c.beginPath();c.ellipse(u,fl-44,13,9,0,0,TAU);c.fill();c.strokeStyle='rgba(90,40,20,.35)';c.lineWidth=3;c.beginPath();c.moveTo(u-18,44);c.quadraticCurveTo(u,50,u+18,44);c.stroke();}
  // большой палец поверх рукояти
  shp(c,pL([[118,-60],[150,-16],[176,24]],[56,48,40],.8),mixc(sk,'#ffffff',.05),{d:.45,h:.4,i:.35,ib:10,id:5,r:.55,rd:3,rb:3});
  c.fillStyle='rgba(255,232,214,.6)';c.beginPath();c.ellipse(178,30,13,10,.9,0,TAU);c.fill();
  c.restore();c.restore();}
