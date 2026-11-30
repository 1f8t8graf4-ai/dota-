"use strict";
/* Лист проб рук v6: node render.mjs h6demo - <папка> shots 0 */
CLIP.fonts=['700 30px Man','800 30px Man'];
CLIP.init=async()=>{};
const D6=(()=>{
  const PW=540,PH=480;
  function panel(c,i,bg,label,fn){const x=(i%2)*PW,y=Math.floor(i/2)*PH;c.save();c.beginPath();c.rect(x,y,PW,PH);c.clip();c.translate(x,y);
    c.fillStyle=bg;c.fillRect(0,0,PW,PH);fn(c);c.restore();txt(c,label,x+16,y+26,{font:'700 24px Man',align:'left',fill:'rgba(255,255,255,.85)',shadow:'rgba(0,0,0,.7)',sb:6});}
  // рукав от запястья W в сторону dir (рад), длина len, w — ширина у запястья
  function sleeve(c,W,dir,len,w,cloth,cuff,pal,ld){const E=[W[0]+Math.cos(dir)*len,W[1]+Math.sin(dir)*len];
    H6.tube(c,[[W[0]-Math.cos(dir)*w*.05,W[1]-Math.sin(dir)*w*.05],[W[0]+Math.cos(dir)*w*.5,W[1]+Math.sin(dir)*w*.5]],[w*.9,w*.94],cuff.c,{sh:cuff.sh,rim:cloth.rim,light:ld,ol:pal.ol});
    H6.tube(c,[[W[0]+Math.cos(dir)*w*.42,W[1]+Math.sin(dir)*w*.42],E],[w*1.08,w*1.26],cloth.c,{sh:cloth.sh,rim:cloth.rim,light:ld,ol:pal.ol,fold:[[.3,.7]]});}
  const JK={c:'#262b35',sh:'#15181e',rim:'#c9d6ea'},JKV={c:'#1d2334',sh:'#10141e',rim:'#e6d6ff'},CF={c:'#e9ecf1',sh:'#a2abb8'},CFB={c:'#a9c2e2',sh:'#7088aa'};
  function vadimGlass(g,gx,gy,s,side,pal,ld,cloth,cuff){const R=.23*s,h=.52*s,Hd=H6.glassF({R:.23}),o={x:gx,y:gy,s,side,pal,light:ld};
    H6.draw(g,Hd,{...o,layer:'b'});P6.glass(g,gx,gy+h/2,R,h,{cast:true});H6.draw(g,Hd,{...o,layer:'f'});
    const W=H6.pt(o,[-.23-.25,.37]);sleeve(g,W,side>0?2.3:Math.PI-2.3,300,.3*s,cloth,cuff,pal,ld);}
  function draw(c){c.fillStyle='#111';c.fillRect(0,0,W,H);
    panel(c,0,'#3a2a20','лежат на листе (человек напротив)',g=>{g.fillStyle='#4a3324';g.fillRect(0,170,PW,PH);P6.sheet(g,270,330,190,250,.04);
      const pal=H6.PAL.day,ld=[-.62,-.78];
      H6.arm(g,{pts:[[120,40],[150,140],[178,250]],ws:[86,80,70],hs:150,hand:H6.top({spread:.2,curl:[.05,.05,.08,.12]}),side:1,pal,light:ld,cloth:JK,cuff:CF,cast:{dx:.05,dy:.07,a:.35}});
      H6.arm(g,{pts:[[420,40],[392,140],[364,250]],ws:[86,80,70],hs:150,hand:H6.top({spread:.2,curl:[.05,.05,.08,.12]}),side:-1,pal,light:ld,cloth:JK,cuff:CF,cast:{dx:.05,dy:.07,a:.35}});});
    panel(c,1,'#2b2420','расслаблена · двигает · кулак',g=>{g.fillStyle='#3d2e24';g.fillRect(0,150,PW,PH);const pal=H6.PAL.warm,ld=[-.62,-.78];
      H6.draw(g,H6.top({spread:.12,curl:[.35,.42,.48,.56],th:.3,thc:.3}),{x:115,y:400,s:150,ang:0,pal,light:ld,cast:{dx:.05,dy:.06}});
      H6.draw(g,H6.top({spread:.4,curl:[0,0,0,.05],th:.75}),{x:280,y:420,s:150,ang:.2,pal,light:ld,cast:{dx:.05,dy:.06}});
      H6.draw(g,H6.top({spread:0,curl:[1.1,1.15,1.2,1.25],th:.1,thc:.8,web:.2}),{x:440,y:400,s:150,ang:-.1,pal,light:ld,cast:{dx:.05,dy:.06}});});
    panel(c,2,'#262a3c','Вадим держит стакан: пальцы спереди',g=>{g.fillStyle='#1c2030';g.fillRect(0,340,PW,PH);vadimGlass(g,300,250,220,1,H6.PAL.vip,[-.5,-.86],JKV,CFB);});
    panel(c,3,'#2a1c12','чокаются (сбоку): Вадим слева, ты справа',g=>{g.fillStyle='#3a2414';g.fillRect(0,380,PW,PH);const pal=H6.PAL.amber,ld=[-.2,-.98];
      vadimGlass(g,205,240,190,1,pal,ld,JKV,CFB);vadimGlass(g,335,232,190,-1,pal,ld,JK,CF);
      g.save();g.globalCompositeOperation='screen';g.fillStyle=rg(g,270,180,0,270,180,60,[[0,'rgba(255,240,200,.9)'],[1,'rgba(255,240,200,0)']]);g.fillRect(200,110,140,140);g.restore();});
    panel(c,4,'#3a2716','подпись от первого лица',g=>{g.fillStyle='#4a301c';g.fillRect(0,0,PW,PH);P6.sheet(g,250,220,400,520,.05,{lines:12});
      const pal=H6.PAL.paper,ld=[-.62,-.78],o={x:330,y:420,s:280,ang:-.5,pal,light:ld},Hd=H6.pen();
      H6.draw(g,Hd,{...o,layer:'b',cast:{dx:.07,dy:.08}});P6.pen(g,H6.pt(o,Hd.T),H6.pt(o,Hd.Q),.05*o.s);H6.draw(g,Hd,{...o,layer:'f',cast:{dx:.07,dy:.08}});
      sleeve(g,H6.pt(o,[.02,.02]),Math.PI/2-.5,260,.33*o.s,JK,CF,pal,ld);});
    panel(c,5,'#1e1222','карта от первого лица',g=>{const pal=H6.PAL.club,ld=[-.5,-.86],o={x:330,y:430,s:270,ang:-.45,pal,light:ld},Hd=H6.card();
      g.fillStyle='#2a2030';rr(g,40,60,200,170,18);g.fill();g.fillStyle='#0d1a12';rr(g,70,80,140,90,8);g.fill();txt(g,'ОПЛАЧЕНО',140,125,{font:'800 22px Man',fill:'#5dff9e'});
      H6.draw(g,Hd,{...o,layer:'b'});const C=H6.pt(o,Hd.C);P6.card(g,C[0],C[1],.45*o.s,.285*o.s,Hd.Ca+o.ang);H6.draw(g,Hd,{...o,layer:'f'});
      sleeve(g,H6.pt(o,[.02,.02]),Math.PI/2-.45,260,.33*o.s,JK,CF,pal,ld);});
    panel(c,6,'#151b26','левая и правая, холодный свет',g=>{g.fillStyle='#1d2433';g.fillRect(0,200,PW,PH);const pal=H6.PAL.cold,ld=[.6,-.8];
      H6.draw(g,H6.top({spread:.25,curl:[.15,.2,.25,.3]}),{x:150,y:440,s:170,ang:-.15,side:-1,pal,light:ld,cast:{dx:-.05,dy:.06}});
      H6.draw(g,H6.top({spread:.25,curl:[.15,.2,.25,.3]}),{x:390,y:440,s:170,ang:.15,side:1,pal,light:ld,cast:{dx:-.05,dy:.06}});});
    panel(c,7,'#232a3a','Миша двигает телефон по столу',g=>{g.fillStyle='#2c3446';g.fillRect(0,0,PW,PH);const pal=H6.PAL.vip,ld=[-.5,-.86];
      P6.iphone(g,300,330,110,.25,(cc,sx,sy,sw,sh)=>{cc.fillStyle='#10202e';cc.fillRect(sx,sy,sw,sh);},{cast:true});
      H6.arm(g,{pts:[[330,-20],[318,90],[300,190]],ws:[90,84,74],hs:160,hand:H6.top({spread:.15,curl:[.1,.1,.14,.2],th:.4}),side:1,pal,light:ld,cloth:{c:'#d9dee6',sh:'#9aa4b4',rim:'#f2ecff'},cuff:false,cast:{dx:.05,dy:.07}});});}
  return {draw};})();
CLIP.draw=(c,t)=>D6.draw(c,t);
