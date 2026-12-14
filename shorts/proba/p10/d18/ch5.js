"use strict";
/* d18 · глава 5 «Все разом» (98,9–128 с): ночь с сумкой — кадры «Сумки» (bag2: заднее сиденье, Вадим кричит, сумку отдёргивают, машина уезжает, едешь ночью),
   утренний звонок Вадиму, мчишься к Юле под мигалками, Юля кричит в профиль. Остальное — кадры v16 через мост (табло, лучи, больница, Юля силуэтом, бак). */
window.D8=window.D8||{};
const B2SC=(typeof SC!=='undefined')?SC:null;
(()=>{const D=window.D8,K=D.k,SC=D.sc,U=D.u;D.after=D.after||{};
  /* кадр «Сумки» по своему времени: id → [сцена bag2, её время в начале кадра, скорость] */
  const B2={drive_night:['mirror',0,1],bag_seat:['seat',.5,1],vadim_yell:['yell',1.0,1],vadim_mirror:['grip',1.4,1.2],car_bag:['drive',0,1.4],drive_day:['mirror',1.6,1.8]};
  for(const id in B2)SC[id]=(c,lt,d,t)=>{const [nm,l0,sp]=B2[id];if(!B2SC||!B2SC[nm]){D.ph(c,lt,d,t,D.byId(id));return;}B2SC[nm](c,l0+lt*sp,9,t);};
  /* мчишься к Юле: мигалки впереди заливают стекло синим и красным */
  D.after.drive_day=(c,lt,d,t)=>{const ph=(t*3.2)%1,b=Math.pow(Math.max(0,Math.sin(ph*TAU)),3),r=Math.pow(Math.max(0,Math.sin(ph*TAU+Math.PI)),3);
    c.save();c.globalCompositeOperation='lighter';glow(c,300,760,700,[.15,.35,1],.55*b);glow(c,780,760,700,[1,.12,.12],.5*r);
    c.fillStyle=`rgba(40,80,255,${(.12*b).toFixed(3)})`;c.fillRect(0,0,W,H);c.fillStyle=`rgba(255,30,30,${(.1*r).toFixed(3)})`;c.fillRect(0,0,W,H);c.restore();
    c.save();c.globalAlpha=.5;for(let i=0;i<40;i++){const y=(hsh(i*3)*H+lt*2600*(.6+hsh(i)))%H,x=hsh(i*7)*W;c.strokeStyle='rgba(200,210,255,.35)';c.lineWidth=2;c.beginPath();c.moveTo(x,y);c.lineTo(x+(x-540)*.08,y+90);c.stroke();}c.restore();};
  /* 46 · утро: телефон на сиденье звонит «Вадим» — «не отвечает» */
  SC.call_vadim=(c,lt,d,t)=>{c.fillStyle=lg(c,0,0,W,H,[[0,'#5b6470'],[.5,'#3a3f47'],[1,'#1c1e22']]);c.fillRect(0,0,W,H);
    c.strokeStyle='rgba(0,0,0,.18)';c.lineWidth=3;for(let i=0;i<30;i++){c.beginPath();c.moveTo(0,i*70);c.lineTo(W,i*70+30);c.stroke();}for(let i=0;i<14;i++){c.beginPath();c.moveTo(i*80,0);c.lineTo(i*80-40,H);c.stroke();}
    c.fillStyle='rgba(210,220,235,.22)';c.beginPath();c.moveTo(0,0);c.lineTo(700,0);c.lineTo(200,H);c.lineTo(0,H);c.closePath();c.fill();
    const k=lt/d,sub=k<.55?'вызов…':'абонент не отвечает',scr=U.callScreen({name:'Вадим',sub,time:'7:12',bat:.18,bars:3});
    const z=1+.05*k,x=540,y=980,w=560*z,h=w*1660/820;c.save();c.translate(x,y);c.rotate(-.06);c.fillStyle='rgba(0,0,0,.45)';c.filter='blur(22px)';rr(c,-w/2+30,-h/2+40,w,h,70);c.fill();c.filter='none';
    c.drawImage(U.phone(scr),-w/2,-h/2,w,h);c.restore();glow(c,540,980,600,[.8,.85,1],.12);};
  /* 55 · Юля кричит в профиль под мигалками: «Твоё место на помойке» */
  SC.yulia_shout=(c,lt,d,t)=>{const ph=(t*3.2)%1,b=Math.pow(Math.max(0,Math.sin(ph*TAU)),2),r=Math.pow(Math.max(0,Math.sin(ph*TAU+Math.PI)),2);
    c.fillStyle=lg(c,0,0,0,H,[[0,'#0a0d18'],[1,'#05060a']]);c.fillRect(0,0,W,H);glow(c,880,520,760,[.2,.35,1],.65*b+.1);glow(c,200,600,700,[1,.15,.2],.55*r+.08);
    c.save();c.filter='blur(16px)';for(let i=0;i<6;i++){c.fillStyle=`rgba(${i%2?'255,60,60':'70,110,255'},.5)`;c.beginPath();c.arc(150+i*170,1180+hsh(i)*60,30+hsh(i*3)*30,0,TAU);c.fill();}
    for(let i=0;i<5;i++){c.fillStyle='rgba(15,18,26,.9)';rr(c,40+i*220,950+hsh(i)*80,120,520,50);c.fill();c.fillStyle='rgba(230,230,235,.5)';c.fillRect(20+i*220,820+hsh(i*5)*40,170,110);}c.restore();
    K.rain(c,t,{n:220,a:.8,col:'190,200,255'});const z=1+.06*E.ioS(lt/d),x=470,y=1000,s=300,sh=lt<.25?(1-lt/.25)*8:0;c.save();c.translate(540+Math.sin(lt*70)*sh,1100);c.scale(z,z);c.translate(-540,-1100);
    const rim=b>r?'rgba(120,160,255,.95)':'rgba(255,90,100,.95)';c.save();c.translate(-8,-4);K.hoodSil(c,x,y,s);c.fillStyle=rim;c.fill();c.restore();K.hoodSil(c,x,y,s);c.fillStyle=lg(c,x-s,0,x+s*1.4,0,[[0,'#0c0b10'],[1,'#050407']]);c.fill();
    const talk=Math.max(0,Math.sin(lt*10));if(talk>.1){c.fillStyle=`rgba(225,232,255,${(.16*talk).toFixed(3)})`;c.beginPath();c.ellipse(x-.95*s-lt*60,y+.44*s,70+lt*40,30+lt*12,-.1,0,TAU);c.fill();}c.restore();};
})();
