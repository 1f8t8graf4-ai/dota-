"use strict";
/* alx3 — лист проверки персонажей: node render.mjs alx3t <hero|gen|horse|gal|ele|char|hand> <папка> shots 1 */
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{reset(c);const k=Q.get('style');const hy=Q.get('style')==='men'?600:1020;setL(1,-.25,'#ffcf8a','#2c1236');
  sky3(c,t,{hy,sx:900});ground3(c,t,{hy,sx:900,g:gcam({hy})});
  if(k==='hero')heroBack(c,390,1340,1,t);
  if(k==='gen'){setL(.6,-.6,'#ffc890','#2a1432');bust3(c,300,900,1,t,{beard:'gry',tun:'#5a2a4a',cloak:'#c97c3c',plume:'#4a2050'});bust3(c,780,860,.9,t,{beard:'blk',tun:'#2b4aa8',cloak:'#efe4d2',plume:'#2a4aa0',cloakLeft:1,pale:.7,cl:.9});}
  if(k==='horse'){const ps=['stand','rear','buck','bow'];ps.forEach((p,i)=>{const P=HPOSE[p],R=hRig(P),s=3.2,x=170+(i%2)*520,y=760+Math.floor(i/2)*620;horse3(c,P,x,y-(R.ground-65)*s,s,1,t,{blanket:'#c8282e'});});}
  if(k==='gal'){for(let i=0;i<8;i++){const P=hGal(i/8),s=2.2,x=150+(i%2)*520,y=520+Math.floor(i/2)*360;horse3(c,P,x,y,s,1,t,{});}}
  if(k==='ele')elephant3(c,560,1500,1.6,t,t*.6);
  if(k==='elew'){setL(-.4,-.6,'#ffc08a','#2c1236');elephantW(c,620,1560,1.45,t,t*.6);}
  if(k==='char'){const P=hGal(t*1.6%1);horse3(c,P,760,1290,2.6,1,t,{col:'#6a3a24'});horse3(c,hGal((t*1.6+.25)%1),840,1270,2.6,1,t,{col:'#4a2818'});chariot3(c,330,1500,1.4,t,t*8);}
  if(k==='faces'){setL(.4,-.6,'#ffd8a8','#2a1432');c.fillStyle='#1a1424';c.fillRect(0,0,W,H);const sc=.55;
    bust3(c,200,330,sc,t,{hair:'#e3b04a',tun:'#20263c',cloak:'#32406e',skin:'#e6b08a',eyeC:'#3a64c8',worry:.3,look:[-.3,-.1],ph:2});
    dariusBust(c,540,420,sc,t,{look:[0,0]});dariusBust(c,880,420,sc,t,{fear:1,look:[.3,-.15]});
    bust3(c,200,1000,sc,t,{beard:'blk',tun:'#2b4aa8',cloak:'#c97c3c',scale:1,plume:'#2a4aa0',worry:.7});
    bust3(c,540,1000,sc,t,{hair:'#2a1a12',tun:'#f0e8dc',cloak:'#c8641e',skin:'#d8a274',eyeC:'#3a2416',worry:.9,look:[.4,-.4]});
    bust3(c,880,1000,sc,t,{helm:'#9fb2cc',plume:'#e8eef8',skin:'#c3cfe3',tun:'#3a4a6a',cloak:'#c8d0e0',eyeC:'#2a3a5a',brow:'#f4f8ff',worry:.85,beard:'gry',look:[.15,0],pale:.8});
    bust3(c,540,1620,sc*1.3,t,{young:1,tun:'#a82a2a',lin:'#efe6d6',plume:'#c8282a',look:[0,0],ph:5,worry:.1});}
  if(k==='hand')handSword(c,620,860,1,t,{});
  if(k==='men'){const L=[['alex',poseStand(150,1000,1.0)],['philip',poseStand(420,1000,1.0)],['mac',poseStand(690,1000,1.0,{shR:.2})],['boy',poseStand(940,1000,.78,{shR:-2.4,elR:.2})],
     ['caesar',poseStand(150,1650,1.0,{neck:.35,shR:-.9,elR:-1.6})],['egy',poseKneel(470,1650,1.0,.7)],['greek',poseKneel(700,1650,1.0,.2)],['dark',poseStand(940,1650,1.0,{shR:-1.6,elR:.1,st:40,lean:.3})]];
    for(const [cs,P] of L)manC(c,P,1.0*(cs==='boy'?.78:1),cs,t,cs==='mac'?{spear:{a:-.05,l:330}}:cs==='dark'?{sword:'hand',swA:-.2}:{});
    const W=poseWalk(t,{s:1,x0:540,v:0,floor:1240,T:.9});manC(c,W,1,'alexH',t,{});}
  if(k==='rider'){const P=HPOSE.rear,R=hRig(P),s=5,x=520,y=1300-(R.ground-65)*s;const RR=horse3(c,P,x,y,s,1,t,{blanket:'#c8282e'});rider3(c,RR,x,y,s,1,t,{});}
  if(!Q.get('raw')){bloom3(c);rays3(c,900,hy-10,.5);}vig3(c);grain(c,0,.05);};
