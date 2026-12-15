"use strict";
/* zv1 · кадры 23–59 с: перо и посёлок (плашка D), Миша в ресторане, один стол на всё дальше —
   чертёж VOODOO, бархат из Италии и печать дизайнера, смета и «−600 000 $», доля, звонок Вадиму, «всего»,
   «= 600 000 $» → нырок в ноль → клуб в 3D → посёлок уходит обратно в землю. */
CLIP.fonts.push('700 40px Cav','600 40px Cav','700 40px Osw','500 40px Osw');
(()=>{const D=window.D8,K=window.ZK,sc=D.sc;
  const shake=(c,k,amp,seed)=>{if(k<=0)return;c.translate(Math.sin(seed*91.7)*amp*k,Math.cos(seed*57.3)*amp*k);};
  /* время слова в кадре: первое слово, которое начинается с pre */
  const WT=(id,pre)=>{const s=D.byId(id);const w=D.W.find(w=>w.a>=s.a-.05&&w.a<s.b&&w.w.toLowerCase().replace(/[«»"—]/g,'').startsWith(pre));return w?w.a:s.a;};
  const A=id=>D.byId(id).a;

  /* ================= 11–12 · перо и посёлок: плашка «Подпись D» ================= */
  sc.pen=(c,lt)=>{D.plate(c,'pen',1+.015*lt,.5,.55);};
  sc.estate=(c,lt)=>{D.plate(c,'estate',1+.01*lt,.5,.5);const j=Math.abs(lt-3.35);if(j<.16){c.fillStyle=`rgba(255,250,240,${((1-j/.16)*.9).toFixed(3)})`;c.fillRect(0,0,W,H);}};

  /* ================= 13 · Миша Вуду в ресторане ================= */
  /* стакан сбоку: (x,y) — середина дна, w — ширина, h — высота */
  function tumbler(c,x,y,w,h,lvl,t){c.save();c.translate(x,y);
    const g=new Path2D();g.moveTo(-w/2,-h);g.lineTo(-w*.46,0);g.quadraticCurveTo(0,w*.08,w*.46,0);g.lineTo(w/2,-h);g.closePath();
    c.fillStyle='rgba(0,0,0,.45)';ell(c,w*.08,w*.04,w*.62,w*.1);c.fill();
    c.save();c.clip(g);c.fillStyle='rgba(200,215,235,.08)';c.fillRect(-w,-h-10,w*2,h+40);
      const ly=-h*lvl;c.fillStyle=lg(c,0,ly,0,0,[[0,'rgba(235,150,60,.92)'],[1,'rgba(120,52,14,.95)']]);c.fillRect(-w,ly,w*2,-ly+30);
      for(const [cx,cy,s,a] of [[-.16,.55,.36,.3],[.15,.68,.32,-.4]]){c.save();c.translate(cx*w,-cy*h);c.rotate(a+Math.sin(t*.7)*.04);c.fillStyle='rgba(240,245,255,.35)';rr(c,-s*w/2,-s*w/2,s*w,s*w,s*w*.2);c.fill();c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=2;c.stroke();c.restore();}
      c.fillStyle='rgba(255,220,170,.55)';c.fillRect(-w,ly-2,w*2,4);
      c.fillStyle=lg(c,-w/2,0,w/2,0,[[0,'rgba(255,255,255,.0)'],[.12,'rgba(255,255,255,.35)'],[.2,'rgba(255,255,255,0)'],[.78,'rgba(255,255,255,0)'],[.86,'rgba(255,230,200,.22)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-w,-h-10,w*2,h+40);
      c.fillStyle='rgba(220,235,255,.18)';c.fillRect(-w,-h*.16,w*2,h*.16);c.restore();
    c.strokeStyle='rgba(230,240,255,.55)';c.lineWidth=2.5;c.stroke(g);c.strokeStyle='rgba(255,255,255,.7)';ell(c,0,-h,w/2,w*.07);c.stroke();c.restore();}
  /* Миша: лысый, очки, чёрная водолазка; свет лампы снизу слева, кромка от бра сзади */
  function misha(c,x,y,s,lean,head){c.save();c.translate(x,y);c.scale(s,s);c.translate(0,-lean*30);c.rotate(lean*.05);
    const blk='#0b0a0c';
    // плечи и корпус
    c.fillStyle=blk;c.beginPath();c.moveTo(-330,700);c.quadraticCurveTo(-330,330,-250,270);c.quadraticCurveTo(-130,210,0,205);c.quadraticCurveTo(130,210,250,270);c.quadraticCurveTo(330,330,330,700);c.fill();
    // ворот водолазки
    c.fillStyle='#121014';rr(c,-80,118,160,124,44);c.fill();
    // голова
    c.save();c.translate(head*14,0);c.rotate(head*.04);
    const hd=new Path2D();hd.ellipse(0,0,112,140,0,0,TAU);
    glow(c,60,-90,420,[1,.6,.34],.5);glow(c,60,-90,190,[1,.75,.5],.3);c.fillStyle='#1f1714';c.fill(hd);
    c.save();c.clip(hd);
      c.fillStyle=rg(c,-150,90,10,-150,90,260,[[0,'rgba(225,150,100,.42)'],[.55,'rgba(150,85,55,.14)'],[1,'rgba(90,50,40,0)']]);c.fillRect(-140,-160,280,320);   // лампа слева снизу — по щеке
      c.fillStyle=lg(c,70,0,125,0,[[0,'rgba(0,0,0,0)'],[1,'rgba(255,170,120,.3)']]);c.fillRect(-140,-160,280,320);                                                // кромка справа от бра
      c.fillStyle=rg(c,25,-115,4,25,-115,80,[[0,'rgba(255,215,180,.34)'],[1,'rgba(255,215,180,0)']]);c.fillRect(-140,-160,280,320);                               // блик на лысине
      c.fillStyle='rgba(0,0,0,.28)';c.fillRect(-140,120,280,40);                                                                                                    // тень под подбородком
    c.restore();
    c.strokeStyle='rgba(255,185,135,.5)';c.lineWidth=5;c.beginPath();c.ellipse(0,0,112,140,0,-2.4,.7);c.stroke();c.strokeStyle='rgba(255,225,190,.35)';c.lineWidth=2;c.beginPath();c.ellipse(0,0,110,138,0,-2,.2);c.stroke();
    // уши
    for(const k of [-1,1]){c.fillStyle='#1f1614';ell(c,k*112,8,18,32);c.fill();}
    // очки: тонкая оправа, прозрачные стёкла, блик лампы полоской
    c.strokeStyle='rgba(120,100,90,.55)';c.lineWidth=2.5;for(const k of [-1,1]){rr(c,k*54-40,-18,80,44,12);c.stroke();}c.beginPath();c.moveTo(-14,-4);c.lineTo(14,-4);c.stroke();
    for(const k of [-1,1]){c.save();rr(c,k*54-38,-16,76,40,10);c.clip();c.globalCompositeOperation='lighter';c.fillStyle='rgba(255,200,150,.10)';c.fillRect(k*54-40,-18,80,44);c.strokeStyle=`rgba(255,215,165,${k<0?.55:.3})`;c.lineWidth=7;c.beginPath();c.moveTo(k*54-30,24);c.lineTo(k*54+4,-18);c.stroke();c.lineWidth=3;c.beginPath();c.moveTo(k*54-8,26);c.lineTo(k*54+22,-14);c.stroke();c.restore();}
    c.restore();
    // кромка света по плечу
    c.strokeStyle='rgba(255,160,110,.28)';c.lineWidth=6;c.beginPath();c.moveTo(250,270);c.quadraticCurveTo(330,330,330,700);c.stroke();
    c.restore();}
  sc.dinner=(c,lt,d,t)=>{const tz=WT('dinner','тошнит')-A('dinner'),k=E.ioC(clamp((lt-tz+.15)/.55)),z=1.02+lt*.012;
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
    // стена: бордо, панели, бра
    c.fillStyle=lg(c,0,0,0,1300,[[0,'#16080b'],[.6,'#2a0f14'],[1,'#12070a']]);c.fillRect(-60,-60,W+120,1400);
    c.strokeStyle='rgba(255,200,150,.05)';c.lineWidth=3;for(let x=-60;x<W+60;x+=150){c.strokeRect(x+14,120,122,560);}
    for(const [bx,by] of [[110,330],[980,310]]){glow(c,bx,by,260,[1,.62,.34],.45);c.fillStyle='#c9a060';rr(c,bx-14,by-6,28,46,6);c.fill();c.fillStyle='rgba(255,230,190,.95)';ell(c,bx,by-14,22,28);c.fill();}
    c.save();c.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const x=hsh(i*4.1)*W,y=180+hsh(i*7.3)*620,r=16+hsh(i*2.7)*40;glow(c,x,y,r,[1,.7,.45],.08+hsh(i)*.08);}c.restore();
    // спинка дивана — стёганая кожа
    const bk=new Path2D();bk.roundRect(90,520,900,820,[300,300,0,0]);c.fillStyle=lg(c,0,520,0,1200,[[0,'#3a1015'],[1,'#1a0609']]);c.fill(bk);
    c.save();c.clip(bk);for(let r=0;r<7;r++)for(let q=0;q<9;q++){const bx=140+q*100+(r%2)*50,by=600+r*100;c.fillStyle='rgba(0,0,0,.45)';ell(c,bx,by,8,8);c.fill();c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=3;c.beginPath();c.moveTo(bx,by);c.lineTo(bx+50,by+50);c.moveTo(bx,by);c.lineTo(bx-50,by+50);c.stroke();}
      c.fillStyle=lg(c,0,520,0,800,[[0,'rgba(255,150,110,.18)'],[1,'rgba(0,0,0,0)']]);c.fillRect(90,520,900,300);c.restore();
    // Миша
    misha(c,560,800,1,k,.3*Math.sin(lt*.9)-k*.6);
    // стол: тёмный край, скатерть, лампа
    c.fillStyle=lg(c,0,1240,0,1920,[[0,'#2a1a14'],[.1,'#1a0f0b'],[1,'#080504']]);c.fillRect(-60,1240,W+120,800);
    c.fillStyle='rgba(255,210,160,.22)';c.fillRect(-60,1240,W+120,3);
    glow(c,250,1230,520,[1,.6,.3],.35);
    // лампа на столе: латунь, абажур
    c.fillStyle='#8c6a32';rr(c,232,1090,16,150,6);c.fill();c.fillStyle=lg(c,200,0,300,0,[[0,'#6e5426'],[.5,'#d8b46a'],[1,'#5a4220']]);ell(c,240,1238,54,12);c.fill();
    c.fillStyle=lg(c,0,1010,0,1100,[[0,'#f3d9a8'],[1,'#e2a860']]);c.beginPath();c.moveTo(180,1100);c.lineTo(205,1010);c.lineTo(275,1010);c.lineTo(300,1100);c.closePath();c.fill();glow(c,240,1095,180,[1,.75,.45],.6);
    // его стакан: на «тошнит» отодвигает к нам (рука — в тени)
    const gx=lerp(700,790,k),gy=lerp(1255,1420,k),gs=lerp(1,1.45,k);
    if(k>0&&k<1){c.save();c.globalAlpha=Math.sin(k*Math.PI)*.95;c.fillStyle='#060506';c.beginPath();c.moveTo(560+lerp(80,40,k),1000);c.quadraticCurveTo(gx-40,gy-200,gx+60*gs,gy-90*gs);c.lineTo(gx+110*gs,gy-40*gs);c.quadraticCurveTo(gx+20,gy-160,600,1080);c.fill();ell(c,gx+82*gs,gy-70*gs,46*gs,38*gs);c.fill();c.restore();}
    tumbler(c,gx,gy,110*gs,140*gs,.42,t);
    c.restore();
    // передний план: наш стакан, размыт
    reset(TX);TX.clearRect(0,0,W,H);tumbler(TX,170,1900,330,420,.35,t);c.save();c.filter='blur(14px)';c.drawImage(TMP,0,0);c.restore();};
  D.post.dinner={bloom:.35};

  /* ================= 14–22 · один стол: чертёж, смета, телефон, карандаш ================= */
  const WOOD=()=>K.sheet('wood',2600,3400,(x,w,h)=>{x.fillStyle=lg(x,0,0,w,h,[[0,'#2c1b12'],[.5,'#1c110b'],[1,'#120a06']]);x.fillRect(0,0,w,h);const r=rng(91);
    for(let i=0;i<340;i++){const y=r()*h;x.strokeStyle=`rgba(${r()<.5?'95,58,36':'12,6,3'},${.2+r()*.25})`;x.lineWidth=1+r()*3;x.beginPath();x.moveTo(-50,y);x.bezierCurveTo(w*.3,y+r()*50-25,w*.6,y+r()*70-35,w+50,y+r()*50-25);x.stroke();}
    for(let i=0;i<9;i++){const y=r()*h,xx=r()*w;x.strokeStyle='rgba(10,5,2,.3)';x.lineWidth=2;for(let k=0;k<5;k++){x.beginPath();x.ellipse(xx,y,30+k*18,8+k*5,0,0,TAU);x.stroke();}}});
  /* чертёж клуба VOODOO: 860×1180, масштаб 1 px = 1,7 см (бар Ø 5 м) */
  const BPW=860,BPH=1180;
  const BP=()=>K.sheet('bp',BPW,BPH,(x,w,h)=>{x.fillStyle=lg(x,0,0,w,h,[[0,'#174b86'],[1,'#0d3363']]);x.fillRect(0,0,w,h);const r=rng(12);for(let i=0;i<2200;i++){x.fillStyle=`rgba(255,255,255,${r()*.035})`;x.fillRect(r()*w,r()*h,2,2);}
    x.strokeStyle='rgba(255,255,255,.07)';x.lineWidth=1;for(let i=0;i<w;i+=20){x.beginPath();x.moveTo(i,0);x.lineTo(i,h);x.stroke();}for(let j=0;j<h;j+=20){x.beginPath();x.moveTo(0,j);x.lineTo(w,j);x.stroke();}
    const L='rgba(240,248,255,.92)';x.strokeStyle=L;x.fillStyle=L;x.lineCap='round';
    x.lineWidth=7;x.beginPath();x.moveTo(330,80);x.lineTo(60,80);x.lineTo(60,960);x.lineTo(800,960);x.lineTo(800,80);x.lineTo(530,80);x.stroke();          // стены, вход сверху
    x.lineWidth=3;x.beginPath();x.arc(430,470,150,0,TAU);x.stroke();x.beginPath();x.arc(430,470,95,0,TAU);x.stroke();                                          // бар кольцом
    x.setLineDash([8,8]);x.beginPath();x.arc(430,470,122,0,TAU);x.stroke();x.setLineDash([]);
    for(let i=0;i<16;i++){const a=i/16*TAU;x.beginPath();x.arc(430+Math.cos(a)*178,470+Math.sin(a)*178,11,0,TAU);x.stroke();}                                // стулья
    x.beginPath();x.arc(430,470,34,0,TAU);x.stroke();
    for(const [cx,cy] of [[170,240],[690,240],[170,740]]){x.fillStyle='rgba(240,248,255,.25)';x.fillRect(cx-22,cy-22,44,44);x.strokeRect(cx-22,cy-22,44,44);x.beginPath();x.moveTo(cx-22,cy-22);x.lineTo(cx+22,cy+22);x.moveTo(cx+22,cy-22);x.lineTo(cx-22,cy+22);x.stroke();}
    x.strokeRect(720,560,80,340);for(let y=575;y<900;y+=22){x.beginPath();x.moveTo(720,y);x.lineTo(800,y);x.stroke();}x.beginPath();x.moveTo(760,890);x.lineTo(760,585);x.lineTo(748,605);x.moveTo(760,585);x.lineTo(772,605);x.stroke();
    x.strokeRect(300,100,260,70);
    x.fillStyle=L;x.textAlign='center';x.font='600 26px Osw';x.fillText('БАР',430,480);x.fillText('DJ',430,145);x.save();x.translate(790,730);x.rotate(-Math.PI/2);x.fillText('ЛЕСТНИЦА',0,0);x.restore();x.fillText('ВХОД',430,64);
    x.lineWidth=1.5;x.beginPath();x.moveTo(60,1000);x.lineTo(800,1000);x.moveTo(60,990);x.lineTo(60,1010);x.moveTo(800,990);x.lineTo(800,1010);x.stroke();
    x.font='500 20px Osw';x.fillText('14 800',430,996);
    // штамп чертежа
    x.lineWidth=3;x.strokeRect(60,1020,740,130);x.beginPath();x.moveTo(600,1020);x.lineTo(600,1150);x.moveTo(60,1100);x.lineTo(600,1100);x.stroke();
    x.textAlign='left';x.font='700 66px Osw';x.fillText('VOODOO',82,1090);x.font='500 24px Osw';x.fillText('ночной клуб · план зала',380,1066);x.fillText('МОСКВА · 2012',82,1134);x.fillText('лист 1 / 4',470,1134);
    x.textAlign='center';x.font='500 18px Osw';x.fillText('ДИЗАЙН',700,1042);});
  const BPB=()=>K.sheet('bpb',BPW/2,BPH,(x,w,h)=>{x.fillStyle=lg(x,0,0,w,h,[[0,'#0f3a6c'],[1,'#0a2a50']]);x.fillRect(0,0,w,h);const r=rng(3);for(let i=0;i<900;i++){x.fillStyle=`rgba(255,255,255,${r()*.03})`;x.fillRect(r()*w,r()*h,2,2);}
    x.save();x.translate(w,0);x.scale(-1,1);x.globalAlpha=.08;x.drawImage(BP(),BPW/2,0,BPW/2,BPH,0,0,w,h);x.restore();});
  /* бархат из Италии */
  const VEL=()=>K.sheet('vel',300,240,(x,w,h)=>{const p=new Path2D();for(let i=0;i<=30;i++)p.lineTo(i*w/30,(i%2)*8);for(let i=0;i<=24;i++)p.lineTo(w-(i%2)*8,i*h/24);for(let i=30;i>=0;i--)p.lineTo(i*w/30,h-(i%2)*8);for(let i=24;i>=0;i--)p.lineTo((i%2)*8,i*h/24);p.closePath();
    x.save();x.clip(p);x.fillStyle=lg(x,0,0,w,h,[[0,'#5a0f1c'],[.45,'#8e1c2e'],[.55,'#a52638'],[1,'#3e0912']]);x.fillRect(0,0,w,h);
    for(let i=0;i<6;i++){x.fillStyle=`rgba(255,${120+i*10},${130+i*10},${.06})`;x.beginPath();x.ellipse(w*(.2+i*.13),h*.5,30,h,.4,0,TAU);x.fill();}
    const r=rng(8);for(let i=0;i<3000;i++){x.fillStyle=`rgba(0,0,0,${r()*.12})`;x.fillRect(r()*w,r()*h,1.5,1.5);}x.restore();});
  const TAG=()=>K.sheet('tag',220,110,(x,w,h)=>{K.paper(x,w,h,'#efe6d2');x.strokeStyle='rgba(60,40,20,.5)';x.lineWidth=2;x.strokeRect(8,8,w-16,h-16);
    x.fillStyle='#4a2c18';x.textAlign='center';x.font='700 30px Osw';x.fillText('ITALIA',w/2,50);x.font='500 20px Osw';x.fillText('velluto · Milano',w/2,82);});
  /* смета: 760×960 */
  const SMW=760,SMH=960;
  const ROWS=[['Аренда, полгода','180 000 $'],['Ремонт, свет, звук','420 000 $'],['Мебель · Италия','260 000 $'],['Дизайн · Япония','140 000 $']];
  const SM=()=>K.sheet('sm',SMW,SMH,(x,w,h)=>{K.paper(x,w,h,'#f6f3ea');
    K.pt(x,'СМЕТА',60,104,{font:'700 54px Osw',fill:'#141a26',ls:3});K.pt(x,'VOODOO · открытие через 30 дней',60,146,{font:'500 26px Man',fill:'#5b6577'});
    x.fillStyle='#141a26';x.fillRect(60,172,w-120,3);
    ROWS.forEach(([a,b],i)=>{const y=236+i*66;K.pt(x,a,60,y,{font:'500 30px Man',fill:'#30394a'});K.pt(x,b,w-60,y,{font:'700 30px Man',fill:'#141a26',align:'right'});x.fillStyle='rgba(30,40,60,.12)';x.fillRect(60,y+20,w-120,2);});
    K.pt(x,'Партнёр',60,532,{font:'600 30px Man',fill:'#30394a'});K.pt(x,'600 000 $',w-60,532,{font:'700 30px Man',fill:'#141a26',align:'right'});
    x.fillStyle='rgba(30,40,60,.4)';x.fillRect(60,566,w-120,2);
    K.pt(x,'Не хватает:',60,642,{font:'700 34px Man',fill:'#141a26'});});
  const CARD=()=>K.sheet('card',300,170,(x,w,h)=>{x.fillStyle='#16161a';x.fillRect(0,0,w,h);x.strokeStyle='rgba(212,175,90,.8)';x.lineWidth=2;x.strokeRect(10,10,w-20,h-20);
    x.fillStyle='#d9b25e';x.textAlign='center';x.font='700 40px Osw';x.fillText('VOODOO',w/2,76);x.font='500 20px Osw';x.fillText('партнёр · совладелец',w/2,112);x.fillStyle='rgba(217,178,94,.6)';x.fillRect(90,128,120,2);});
  /* поза листов на столе */
  const BPC=[0,-120],SMP0=[-10,230,-.035],SMP1=[20,330,.0];
  const smPose=t=>{const a=A('offer')+.07,inK=E.outC(clamp((t-a)/.45)),sh=E.ioC(clamp((t-A('share')-.1)/1.1));
    return [lerp(SMP0[0],SMP1[0],sh),lerp(SMP0[1],SMP1[1],sh)+(1-inK)*1700,lerp(SMP0[2],SMP1[2],sh)+(1-inK)*.25,inK];};
  /* красный карандаш: кончик в (x,y), тело уходит в сторону a */
  function pencil(c,x,y,a,lift){c.save();const sh=8+lift*60;c.save();c.translate(x+sh*.6,y+sh);c.rotate(a);c.globalAlpha=.35*(1-lift*.6);c.fillStyle='#000';rr(c,0,-14,440,28,10);c.fill();c.restore();
    c.translate(x,y);c.rotate(a);const s=1+lift*.12;c.scale(s,s);
    c.fillStyle='#2a2a2a';c.beginPath();c.moveTo(0,0);c.lineTo(16,-5);c.lineTo(16,5);c.closePath();c.fill();
    c.fillStyle=lg(c,0,-13,0,13,[[0,'#e8c99a'],[1,'#b78a58']]);c.beginPath();c.moveTo(14,-5);c.lineTo(56,-13);c.lineTo(56,13);c.lineTo(14,5);c.closePath();c.fill();
    c.fillStyle=lg(c,0,-13,0,13,[[0,'#7a0c10'],[.35,'#e2363a'],[.55,'#c4161c'],[1,'#5a080b']]);c.fillRect(56,-13,370,26);
    c.fillStyle='rgba(255,255,255,.25)';c.fillRect(56,-7,370,2);c.fillStyle='#c9a060';c.fillRect(420,-13,14,26);c.fillStyle='#d9a5a5';rr(c,432,-12,22,24,6);c.fill();c.restore();}
  /* рукописная строка в листе: пишет от k 0 до 1, возвращает кончик */
  const HW='700 62px Cav',HWs='600 46px Cav',INK='#c8202a',GRA='rgba(70,74,84,.85)';
  function hand(c,s,x,y,k,o){o=o||{};if(k<=0)return null;c.save();c.font=o.font||HW;const w=c.measureText(s).width,xx=o.align==='right'?x-w:x;
    c.beginPath();c.rect(xx-10,y-80,w*clamp(k)+10,120);c.clip();c.fillStyle=o.fill||INK;c.fillText(s,xx,y);c.restore();return k<1?[xx+w*k,y-14+Math.sin(k*40)*6]:null;}
  function stroke(c,pts,k,col,lw){if(k<=0)return null;const n=pts.length-1,m=clamp(k)*n,i=Math.floor(m),u=m-i;c.save();c.strokeStyle=col||INK;c.lineWidth=lw||6;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(pts[0][0],pts[0][1]);
    for(let j=1;j<=i;j++)c.lineTo(pts[j][0],pts[j][1]);let tip=pts[Math.min(i,n)];if(i<n){tip=[lerp(pts[i][0],pts[i+1][0],u),lerp(pts[i][1],pts[i+1][1],u)];c.lineTo(tip[0],tip[1]);}c.stroke();c.restore();return k<1?tip:null;}
  const circ=(cx,cy,rx,ry,a0,turn)=>{const p=[];for(let i=0;i<=40;i++){const a=a0+i/40*TAU*turn;p.push([cx+Math.cos(a)*rx*(1+.04*Math.sin(i)),cy+Math.sin(a)*ry]);}return p;};
  const kOf=(t,a,b)=>clamp((t-a)/(b-a));
  /* всё, что пишется в смете, по общему времени — так кадры склеиваются без прыжков */
  let ZERO=[0,0];
  function smInk(c,t){let tip=null;const T=(s)=>{if(s)tip=s;};c.save();c.textBaseline='alphabetic';
    // визитка партнёра — пристёгнута к строке, на «забрал» её уводят
    const tz=WT('offer','забрал'),pull=E.inC(kOf(t,tz-.15,tz+.35));
    if(pull<1){c.save();c.translate(lerp(560,-600,pull),lerp(470,-500,pull));c.rotate(lerp(-.08,-.5,pull));const cv=CARD();c.fillStyle='rgba(0,0,0,.4)';c.fillRect(-150+10,-85+14,300,170);c.drawImage(cv,-150,-85);c.fillStyle='#9aa3ad';c.fillRect(-120,-95,14,40);c.restore();}
    // строка партнёра зачёркнута
    T(stroke(c,[[56,520],[SMW-56,524]],kOf(t,tz+.3,tz+.55),INK,5));
    // «−600 000 $»
    const t6=WT('offer','шестьсот');T(hand(c,'−600 000 $',SMW-60,646,kOf(t,t6-.1,A('share')-.25),{align:'right'}));
    // «Половина у тебя есть»: делим строку
    const tv=A('vadcall');T(stroke(c,[[380,690],[384,840]],kOf(t,tv+.05,tv+.3),INK,5));
    T(hand(c,'300 000',90,768,kOf(t,tv+.3,tv+.8)));T(hand(c,'Макс ✓',96,834,kOf(t,tv+.85,tv+1.15),{font:HWs}));
    T(hand(c,'300 000',430,768,kOf(t,tv+1.2,tv+1.65)));
    const ta=A('answer'),tw3=WT('answer','триста');
    const q=t<ta+.2;if(t>tv+1.7){c.save();c.font=HWs;c.fillStyle=INK;c.globalAlpha=q?clamp((t-tv-1.7)/.15):1-clamp((t-ta-.15)/.2);c.fillText('?',470,834);c.restore();}
    T(hand(c,'Вадим ✓',436,834,kOf(t,tw3-.1,tw3+.45),{font:HWs}));
    // «Слышишь? „Всего“»: графит, мелко, над цифрой
    const tw=WT('word','всего');T(hand(c,'всего',470,712,kOf(t,tw-.1,tw+.4),{font:'600 40px Cav',fill:GRA}));
    // «А ты услышал только „триста“»: зачёркивает «всего», подводит черту, «= 600 000 $», обводит ноль
    const ts=A('sum');T(stroke(c,[[462,700],[590,698]],kOf(t,ts+.12,ts+.32),INK,6));
    T(stroke(c,[[90,860],[SMW-70,856]],kOf(t,ts+.38,ts+.62),INK,4));
    c.save();c.font=HW;const s6='= 600 000 $',w6=c.measureText(s6).width,x6=SMW-70-w6,wz=c.measureText('= 600 00').width,w0=c.measureText('0').width;c.restore();
    ZERO=[x6+wz+w0/2,920];T(hand(c,s6,x6,944,kOf(t,ts+.65,ts+1.25)));
    T(stroke(c,circ(ZERO[0],ZERO[1],w0*.95,40,-1.9,1.08),kOf(t,ts+1.3,ts+1.7),INK,6));
    c.restore();return tip;}
  /* куда лежит карандаш, когда не пишет; перелёт к строке и обратно — по соседним кадрам (кадры рендерятся в разных процессах, памяти нет) */
  const REST=[600,1060,-2.55];
  const tipAt=t=>{reset(TX);return smInk(TX,t);};
  function penAt(t,tip){if(tip)return [tip[0],tip[1],-2.25,0];let pv=null,nx=null;
    for(let k=1;k<=11&&!pv;k++){const q=tipAt(t-k/30);if(q)pv=[q,k/30];}
    for(let k=1;k<=11&&!nx;k++){const q=tipAt(t+k/30);if(q)nx=[q,k/30];}
    const fly=(q,dt)=>{const u=E.ioS(clamp(dt/.36));return [lerp(q[0],REST[0],u),lerp(q[1],REST[1],u),lerp(-2.25,REST[2],u),Math.sin(u*Math.PI)*.7];};
    if(pv&&(!nx||pv[1]<=nx[1]))return fly(pv[0],pv[1]);if(nx)return fly(nx[0],nx[1]);return [...REST,0];}
  /* где обведённый ноль (в координатах сметы) */
  const zeroAt=()=>{reset(TX);TX.font=HW;const s6='= 600 000 $',w6=TX.measureText(s6).width,x6=SMW-70-w6;return [x6+TX.measureText('= 600 00').width+TX.measureText('0').width/2,920];};
  /* телефон на столе */
  const PH0=[-440,700,.16];
  function phScr(t){const tv=A('vadcall'),t0=WT('vadcall','звонишь')-.25,tc=t0+.55;
    return (c,w,h)=>{if(t<t0){c.fillStyle='#000';c.fillRect(0,0,w,h);return;}
      const on=clamp((t-t0)/.15);c.globalAlpha=on;
      if(t<tc){c.fillStyle='#f3f4f7';c.fillRect(0,0,w,h);c.fillStyle='#111';c.font='800 30px Man';c.fillText('Контакты',22,64);
        ['Аня','Банк «Мегаполис»','Вадим','Миша Вуду','Шеф'].forEach((n,i)=>{const y=110+i*62;if(n==='Вадим'){const r=clamp((t-t0-.3)/.2);c.fillStyle=`rgba(40,120,255,${.18+.5*r})`;c.fillRect(0,y-38,w,58);}
          c.fillStyle='#c9ccd4';ell(c,40,y-10,20,20);c.fill();c.fillStyle='#111';c.font='600 26px Man';c.fillText(n,74,y);});return;}
      c.fillStyle=lg(c,0,0,0,h,[[0,'#2a3446'],[1,'#0d1118']]);c.fillRect(0,0,w,h);c.fillStyle='#8a96aa';ell(c,w/2,h*.28,58,58);c.fill();c.fillStyle='#fff';c.textAlign='center';c.font='800 50px Man';c.fillText('В',w/2,h*.28+18);
      c.font='800 40px Man';c.fillText('Вадим',w/2,h*.47);const ta=A('answer');c.font='500 24px Man';c.fillStyle='#b9c3d6';
      c.fillText(t<ta?'вызов…':'00:0'+Math.min(9,Math.floor(t-ta+1)),w/2,h*.53);
      if(t>=ta){c.strokeStyle='rgba(120,220,160,.9)';c.lineWidth=4;c.beginPath();for(let i=0;i<40;i++){const x=w*.15+i*w*.7/39,a=Math.sin(i*.9+t*14)*Math.sin(i*.3)*28*clamp(Math.sin(t*6)*.5+.6);c.lineTo(x,h*.64+a);}c.stroke();}
      c.fillStyle='#e5423b';ell(c,w/2,h*.86,40,40);c.fill();c.globalAlpha=1;};}
  /* весь стол: камера cam=[cx,cy,z,rot] в координатах стола */
  function table(c,t,cam,o){o=o||{};const [cx,cy,z,r]=cam;c.save();c.translate(540,960);c.scale(z,z);c.rotate(r||0);c.translate(-cx,-cy);
    c.drawImage(WOOD(),-1300,-1700);
    c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,-200,-500,0,-200,-500,1600,[[0,'rgba(255,190,120,.30)'],[.5,'rgba(255,160,90,.10)'],[1,'rgba(255,150,80,0)']]);c.fillRect(-1300,-1700,2600,3400);c.restore();
    // стакан виски и подставка
    c.fillStyle='rgba(20,12,8,.9)';ell(c,380,-820,120,120);c.fill();K.glassTop(c,380,-820,92,t,true);
    // чертёж: падает сложенным, раскрывается
    const tr0=A('reveal'),drop=E.inQ(kOf(t,tr0+.05,tr0+.32)),op=E.ioC(kOf(t,tr0+.55,tr0+1.2));
    {const by=lerp(-1600,BPC[1],drop),bs=lerp(1.35,1,drop);c.save();c.translate(BPC[0],by);c.rotate(-.02);c.scale(bs,bs);
      c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=50;c.shadowOffsetY=24+(1-drop)*80;c.fillStyle='#000';c.fillRect(-BPW/2,-BPH/2,BPW/2,BPH);if(op>.5)c.fillRect(0,-BPH/2,BPW/2,BPH);c.restore();
      c.drawImage(BP(),0,0,BPW/2,BPH,-BPW/2,-BPH/2,BPW/2,BPH);
      const sx=-Math.cos(Math.PI*op);c.save();c.scale(sx,1);if(sx>=0){c.drawImage(BP(),BPW/2,0,BPW/2,BPH,0,-BPH/2,BPW/2,BPH);}else{c.drawImage(BPB(),0,-BPH/2,BPW/2,BPH);}
        c.fillStyle=`rgba(0,0,0,${(.35*(1-Math.abs(sx))).toFixed(3)})`;c.fillRect(0,-BPH/2,BPW/2,BPH);c.restore();
      c.fillStyle='rgba(255,255,255,.06)';c.fillRect(-2,-BPH/2,4,BPH);c.fillStyle='rgba(0,0,0,.12)';c.fillRect(-BPW/2,-BPH/2+BPH/2-2,BPW,4);
      // «Здесь, в Москве»: штамп «МОСКВА» на чертеже подсвечивается
      const tm=WT('reveal','москве');if(t>tm-.05){const k=clamp((t-tm+.05)/.25);c.save();c.globalCompositeOperation='lighter';c.fillStyle=`rgba(255,210,63,${(.32*k).toFixed(3)})`;rr(c,-BPW/2+76,-BPH/2+1104,220,40,8);c.fill();c.restore();}
      c.restore();}
    // бархат: въезжает справа
    const tb=A('blueprint'),vk=E.outC(kOf(t,tb+.08,tb+.5));if(vk>0){c.save();c.translate(lerp(1300,300,vk),lerp(-300,-470,vk));c.rotate(lerp(.6,.18,vk));c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-140,-100,300,240);c.drawImage(VEL(),-150,-120);
      c.translate(80,110);c.rotate(-.3);c.strokeStyle='#d8cfb8';c.lineWidth=2;c.beginPath();c.moveTo(-40,-60);c.quadraticCurveTo(-10,-20,0,0);c.stroke();c.drawImage(TAG(),-20,-10,170,85);c.restore();}
    // печать дизайнера: опускается и бьёт в штамп чертежа
    const tj=WT('blueprint','японец'),hit=tj-.15,SP=[BPC[0]-BPW/2+700,BPC[1]-BPH/2+1086];
    if(t>hit){const a=clamp((t-hit)/.08);c.save();c.globalAlpha=.88*a;c.translate(SP[0],SP[1]);c.rotate(-.12);c.strokeStyle='#d0262c';c.fillStyle='#d0262c';c.lineWidth=6;c.beginPath();c.arc(0,0,62,0,TAU);c.stroke();c.lineWidth=3;c.beginPath();c.arc(0,0,52,0,TAU);c.stroke();
      c.lineWidth=8;c.lineCap='square';for(const [x0,y0,x1,y1] of [[-24,-30,-24,30],[24,-30,24,30],[-38,-14,38,-14],[-30,12,30,12],[-10,-36,10,-36]]){c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();}
      c.font='600 15px Osw';c.textAlign='center';c.fillText('TOKYO',0,48);c.restore();}
    {const k0=clamp((t-(hit-.4))/.4),k1=clamp((t-hit-.08)/.35);if(k0>0&&k1<1){const zz=k1>0?1+k1*.9:lerp(2.2,1,E.inQ(k0)),al=k1>0?1-k1:1;c.save();c.globalAlpha=al;c.translate(SP[0]+(1-k0)*80+k1*60,SP[1]-(1-k0)*120-k1*90);
      c.fillStyle='rgba(0,0,0,.35)';ell(c,30*zz,40*zz,72*zz,72*zz);c.fill();c.fillStyle=rg(c,-20*zz,-20*zz,4,0,0,74*zz,[[0,'#a7744a'],[.7,'#6a4224'],[1,'#3a2210']]);ell(c,0,0,70*zz,70*zz);c.fill();c.strokeStyle='rgba(255,220,170,.35)';c.lineWidth=3;ell(c,0,0,70*zz,70*zz);c.stroke();c.restore();}}
    // смета
    const sp=smPose(t);if(sp[3]>0){c.save();c.translate(sp[0],sp[1]);c.rotate(sp[2]);c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=46;c.shadowOffsetY=22;c.fillStyle='#000';c.fillRect(-SMW/2,-SMH/2,SMW,SMH);c.restore();
      c.drawImage(SM(),-SMW/2,-SMH/2);c.translate(-SMW/2,-SMH/2);const tip=smInk(c,t);
      // золотая ручка Миши катится к тебе
      const ts=A('share'),rk=E.outC(kOf(t,ts+.35,ts+1.25));if(rk>0){c.save();const px=lerp(1150,420,rk),py=lerp(-260,700,rk);K.pen(c,px,py,lerp(-.9,-2.6,rk),1);c.restore();}
      if(!o.noPen&&t>A('offer')+.4){const pp=penAt(t,tip);pencil(c,pp[0],pp[1],pp[2],pp[3]);}
      c.restore();}
    // телефон
    if(t>A('vadcall')-.2){const tv=A('vadcall'),l=E.outC(kOf(t,tv-.2,tv+.3)),lit=t>WT('vadcall','звонишь')-.25?1:0;K.phone(c,lerp(-800,PH0[0],l),PH0[1],PH0[2],230,phScr(t),lit);}
    c.restore();}

  /* камеры по кадрам */
  sc.reveal=(c,lt,d,t)=>{const tr0=A('reveal'),imp=t>tr0+.32?Math.exp(-(t-tr0-.32)*9):0;c.save();shake(c,imp,9,Math.floor(lt*30));
    table(c,t,[lerp(0,-20,lt/d),lerp(-60,-140,E.ioS(lt/d)),lerp(.84,.92,E.ioS(lt/d)),.0],{noPen:1});c.restore();};
  sc.blueprint=(c,lt,d,t)=>{const k=E.ioC(clamp((lt-.5)/1.2));table(c,t,[lerp(180,240,k),lerp(-380,300,k),1.28,-.02],{noPen:1});};
  sc.offer=(c,lt,d,t)=>{const k=E.ioS(lt/d);table(c,t,[lerp(0,60,k),lerp(160,430,k),lerp(.92,1.12,k),0]);};
  sc.share=(c,lt,d,t)=>{const k=E.ioS(lt/d);table(c,t,[lerp(60,140,k),lerp(430,520,k),lerp(1.12,.98,k),lerp(0,.03,k)]);};
  sc.vadcall=(c,lt,d,t)=>{const k=E.ioC(clamp((lt-1.6)/1));table(c,t,[lerp(120,-160,k),lerp(560,720,k),lerp(1.15,1.0,k),lerp(.03,0,k)]);};
  sc.recall=(c,lt,d,t)=>{const kn=[.35,1.1,1.85].reduce((m,f)=>Math.max(m,lt>=f?Math.exp(-(lt-f)*10):0),0);c.save();shake(c,kn,10,Math.floor(lt*30));D.plate(c,'recall',1.08-lt*.01,.55,.42);glassDrops(c,t,55,7.7,{sz:1.4});c.restore();};
  sc.answer=(c,lt,d,t)=>{const k=E.ioS(lt/d);table(c,t,[lerp(-150,60,k),lerp(700,800,k),lerp(1.02,1.18,k),0]);};
  sc.word=(c,lt,d,t)=>{const k=E.ioC(clamp(lt/1.1));table(c,t,[lerp(60,210,k),lerp(800,660,k),lerp(1.18,1.75,k),0]);};
  /* «= 600 000 $» и нырок в обведённый ноль */
  sc.sum=(c,lt,d,t)=>{const sp=smPose(t),ZR=zeroAt(),k=E.ioS(clamp(lt/1.4)),zx=sp[0]-SMW/2+ZR[0],zy=sp[1]-SMH/2+ZR[1];
    const dv=clamp((lt-(d-.55))/.55),zz=lerp(1.4,1.35,k)*Math.pow(9,E.inC(dv));
    const cx=lerp(lerp(150,zx-120,k),zx,E.inC(dv)),cy=lerp(lerp(700,zy-120,k),zy,E.inC(dv));table(c,t,[cx,cy,zz,0]);
    // ноль становится дырой в темноту клуба: дыра стоит на обведённом нуле
    if(dv>.2){const k2=clamp((dv-.2)/.8),hx=540+(zx-cx)*zz,hy=960+(zy-cy)*zz,rx=30*.95*zz,ry=40*zz;c.save();c.fillStyle=`rgba(5,3,8,${(.35+.65*E.inQ(k2)).toFixed(3)})`;c.beginPath();c.ellipse(hx,hy,rx*.92,ry*.92,0,0,TAU);c.fill();c.restore();
      glow(c,hx,hy,ry*1.3,[1,.2,.25],.3*k2);}};

  /* ================= 23 · ноль → клуб VOODOO в 3D ================= */
  /* мир клуба в метрах: пол y=0, вперёд +z; бар — кольцо R 2,6 / 1,8 в (0, 8) */
  const BC=[0,0,8],R0=2.6,R1=1.8,BHt=1.1,COLS=[[-4.4,11.9],[4.4,11.9],[-4.4,3.4]],BACK=14.6,SIDE=6.3;
  const bk=(rgb,a)=>css(rgb,a);
  function quad(c,C,p,col){fill3(c,C,p,col);}
  function club(c,lt,d,t){const k=E.ioC(clamp(lt/(d-.05))),k2=E.ioS(clamp((lt-.1)/(d-.15)));
    const Ey=lerp(8.3,1.62,Math.pow(k2,.85)),Ez=lerp(8,-2.2,k2),pitch=lerp(-89.5,-5,Math.pow(k,1.25)),C=CAM([lerp(0,-.6,k2),Ey,Ez],lerp(0,4,k2),pitch,1100);
    c.fillStyle='#050308';c.fillRect(0,0,W,H);
    // пол
    quad(c,C,[[-SIDE,0,-4],[SIDE,0,-4],[SIDE,0,BACK],[-SIDE,0,BACK]],'#0c0a10');
    pool(c,C,[0,0,8],[1,0,0],[0,0,1],5.2,[.75,.12,.3],.55);pool(c,C,[0,0,13.5],[1,0,0],[0,0,1],3.5,[.3,.2,.9],.4);
    // стены
    quad(c,C,[[-SIDE,0,BACK],[SIDE,0,BACK],[SIDE,6,BACK],[-SIDE,6,BACK]],'#140b14');
    quad(c,C,[[SIDE,0,-4],[SIDE,0,BACK],[SIDE,6,BACK],[SIDE,6,-4]],'#0e0a12');
    quad(c,C,[[-SIDE,0,-4],[-SIDE,0,BACK],[-SIDE,6,BACK],[-SIDE,6,-4]],'#0e0a12');
    // DJ-пульт у дальней стены
    quad(c,C,[[-2.2,0,13.4],[2.2,0,13.4],[2.2,1.2,13.4],[-2.2,1.2,13.4]],'#1b1020');
    {const a=P(C,[-2.2,1.2,13.4]),b=P(C,[2.2,1.2,13.4]);if(a[2]>NEAR&&b[2]>NEAR){c.strokeStyle='rgba(120,90,255,.9)';c.lineWidth=Math.max(2,1100*.05/a[2]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}}
    // неон VOODOO
    {const p=P(C,[0,3.4,BACK-.05]);if(p[2]>NEAR){const s=1100/p[2];c.save();c.translate(p[0],p[1]);c.font=`700 ${Math.round(s*1.2)}px Osw`;c.textAlign='center';c.textBaseline='middle';
      const fl=.85+.15*Math.sin(t*23)*Math.sin(t*7);glow(c,0,0,s*4,[1,.15,.35],.35*fl);c.shadowColor='rgba(255,40,90,1)';c.shadowBlur=s*.5;c.fillStyle=`rgba(255,120,160,${fl})`;c.fillText('VOODOO',0,0);c.shadowBlur=0;c.fillStyle='rgba(255,235,240,.9)';c.font=`700 ${Math.round(s*1.2)}px Osw`;c.globalAlpha=.6;c.fillText('VOODOO',0,0);c.restore();}}
    // лестница вдоль правой стены
    for(let i=0;i<14;i++){const z0=.7+i*.42,y0=i*.22,x0=SIDE-1.4;quad(c,C,[[x0,y0+.22,z0],[SIDE,y0+.22,z0],[SIDE,y0+.22,z0+.42],[x0,y0+.22,z0+.42]],i%2?'#24182a':'#2c1d33');quad(c,C,[[x0,y0,z0],[SIDE,y0,z0],[SIDE,y0+.22,z0],[x0,y0+.22,z0]],'#160e1a');}
    {const a=P(C,[SIDE-1.4,1.1,.7]),b=P(C,[SIDE-1.4,1.1+13*.22,.7+14*.42]);if(a[2]>NEAR&&b[2]>NEAR){c.strokeStyle='rgba(255,170,90,.8)';c.lineWidth=3;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}}
    // колонны и бар — по глубине
    const items=[];
    for(const [x,z] of COLS)items.push({z:Math.hypot(x-C.E[0],z-C.E[2]),f:()=>{const w=.35,top=6;for(const [n,p] of [[[0,0,-1],[[x-w,0,z-w],[x+w,0,z-w],[x+w,top,z-w],[x-w,top,z-w]]],[[1,0,0],[[x+w,0,z-w],[x+w,0,z+w],[x+w,top,z+w],[x+w,top,z-w]]],[[-1,0,0],[[x-w,0,z+w],[x-w,0,z-w],[x-w,top,z-w],[x-w,top,z+w]]],[[0,0,1],[[x+w,0,z+w],[x-w,0,z+w],[x-w,top,z+w],[x+w,top,z+w]]]])
        if(vis(C,p[0],n))quad(c,C,p,n[0]?'#1d1720':'#26202a');
      const b=P(C,[x,0,z]);if(b[2]>NEAR)glow(c,b[0],b[1],1100*1.2/b[2],[1,.55,.25],.45);
      quad(c,C,[[x-w,1.8,z-w-.01],[x+w,1.8,z-w-.01],[x+w,1.9,z-w-.01],[x-w,1.9,z-w-.01]],'#b88a3a');}});
    const N=40;for(let i=0;i<N;i++){const a0=i/N*TAU,a1=(i+1)/N*TAU,am=(a0+a1)/2,n=[Math.cos(am),0,Math.sin(am)],p=[[BC[0]+Math.cos(a0)*R0,0,BC[2]+Math.sin(a0)*R0],[BC[0]+Math.cos(a1)*R0,0,BC[2]+Math.sin(a1)*R0],[BC[0]+Math.cos(a1)*R0,BHt,BC[2]+Math.sin(a1)*R0],[BC[0]+Math.cos(a0)*R0,BHt,BC[2]+Math.sin(a0)*R0]];
      const pm=[BC[0]+n[0]*R0,0,BC[2]+n[2]*R0];if(vis(C,pm,n))items.push({z:Math.hypot(pm[0]-C.E[0],pm[2]-C.E[2]),f:()=>{const sh=.35+.25*Math.max(0,-n[0]);quad(c,C,p,css([.16*sh*2,.06*sh*2,.1*sh*2]));}});}
    items.sort((a,b)=>b.z-a.z);
    // сначала дальнее, бар целиком — потом ближнее (колонна у входа)
    for(const it of items)if(it.z>Math.hypot(BC[0]-C.E[0],BC[2]-C.E[2])-R0*.2)it.f();
    // стойка сверху: кольцо, светодиод по краю, бутылки в центре
    for(let i=0;i<N;i++){const a0=i/N*TAU,a1=(i+1)/N*TAU;quad(c,C,[[Math.cos(a0)*R0,BHt,8+Math.sin(a0)*R0],[Math.cos(a1)*R0,BHt,8+Math.sin(a1)*R0],[Math.cos(a1)*R1,BHt,8+Math.sin(a1)*R1],[Math.cos(a0)*R1,BHt,8+Math.sin(a0)*R1]],i%2?'#2a1a20':'#2e1c23');}
    {c.save();c.globalCompositeOperation='lighter';c.strokeStyle='rgba(255,50,60,.95)';c.lineWidth=Math.max(3,1100*.05/Math.max(1,C.E[1]-BHt));c.shadowColor='rgba(255,40,50,1)';c.shadowBlur=18;c.beginPath();
      for(let i=0;i<=60;i++){const a=i/60*TAU,p=P(C,[Math.cos(a)*R0,BHt,8+Math.sin(a)*R0]);if(p[2]>NEAR){i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);}}c.stroke();c.restore();}
    for(let i=0;i<12;i++){const a=i/12*TAU,x=Math.cos(a)*.7,z=8+Math.sin(a)*.7,col=[[1,.6,.2],[.4,.9,.5],[.5,.7,1]][i%3];
      const b0=P(C,[x,BHt,z]),b1=P(C,[x,BHt+.35,z]);if(b0[2]>NEAR&&b1[2]>NEAR){c.strokeStyle=css(col,.9);c.lineWidth=Math.max(2,1100*.08/b0[2]);c.lineCap='round';c.beginPath();c.moveTo(b0[0],b0[1]);c.lineTo(b1[0],b1[1]);c.stroke();glow(c,b1[0],b1[1],1100*.4/b1[2],col,.35);}}
    // люди проявляются у бара, когда камера опускается
    const pa=clamp((k-.55)/.35);if(pa>0){const ppl=[[-.9,5.6,.0],[1.2,5.4,.4],[-3.2,7.4,.2],[3.3,7.6,.7],[-2.6,10.6,.5],[2.4,10.9,.1],[0,11.6,.9]];
      ppl.sort((a,b)=>b[1]-a[1]);for(const [x,z,ph] of ppl){const p=P(C,[x,0,z]);if(p[2]<NEAR)continue;const s=1100/p[2],hh=1.75*s+Math.sin(t*6+ph*7)*s*.03;c.save();c.globalAlpha=pa;c.translate(p[0],p[1]);c.fillStyle='#07050a';
        c.beginPath();c.moveTo(-.25*s,0);c.lineTo(-.28*s,-hh*.62);c.quadraticCurveTo(-.27*s,-hh*.82,0,-hh*.84);c.quadraticCurveTo(.27*s,-hh*.82,.28*s,-hh*.62);c.lineTo(.25*s,0);c.fill();ell(c,0,-hh*.92,.12*s,.14*s);c.fill();
        c.strokeStyle='rgba(255,70,110,.45)';c.lineWidth=Math.max(1.5,s*.02);c.beginPath();c.moveTo(.28*s,-hh*.62);c.quadraticCurveTo(.27*s,-hh*.82,0,-hh*.84);c.stroke();c.restore();}}
    // ближняя колонна поверх
    for(const it of items)if(!(it.z>Math.hypot(BC[0]-C.E[0],BC[2]-C.E[2])-R0*.2))it.f();
    // лучи сверху
    c.save();c.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const a=t*.5+i*1.3,x=Math.sin(a)*3,z=9+Math.cos(a*.7)*3,top=P(C,[x*.3,6,z]),bot=P(C,[x,0,z]);if(top[2]>NEAR&&bot[2]>NEAR){const col=i%2?[1,.2,.45]:[.45,.3,1];c.fillStyle=lg(c,top[0],top[1],bot[0],bot[1],[[0,css(col,.0)],[.3,css(col,.12)],[1,css(col,.02)]]);c.beginPath();c.moveTo(top[0]-4,top[1]);c.lineTo(top[0]+4,top[1]);c.lineTo(bot[0]+1100*.6/bot[2],bot[1]);c.lineTo(bot[0]-1100*.6/bot[2],bot[1]);c.fill();}}c.restore();
    // вход из нуля: красное кольцо в начале
    const st=1-clamp(lt/.35);if(st>0){c.fillStyle=`rgba(5,3,8,${(st*.8).toFixed(3)})`;c.fillRect(0,0,W,H);}}
  sc.dream=(c,lt,d,t)=>{club(c,lt,d,t);};
  D.post.dream={bloom:.55};

  /* ================= 24 · земля: посёлок уходит обратно в план ================= */
  sc.land=(c,lt,d)=>{D.plate(c,'land',1.04-lt*.012,.5,.5);
    const g=clamp((lt-1.2)/1.3);if(g>0){c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(${Math.round(255-g*110)},${Math.round(255-g*80)},${Math.round(255-g*130)},1)`;c.fillRect(0,0,W,H);c.restore();}
    const e=clamp((lt-d+.1)/.85);if(e>0){c.fillStyle=`rgba(0,0,0,${E.inC(e).toFixed(3)})`;c.fillRect(0,0,W,H);}};
  /* субтитры в столе — ниже записей */
  for(const id of ['reveal','blueprint','offer','share','vadcall','answer','word','sum'])D.sy[id]=1560;
})();
