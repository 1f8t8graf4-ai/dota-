"use strict";
/* p17t — лист лиц: сверху старые (nightB), снизу нуар (ppl17). node render.mjs p17t A|AZ|BZ|CZ <папка> shots 0.5 */
CLIP.fonts=['900 40px Mont','700 40px Man'];CLIP.init=async()=>{};
const P17T=(()=>{const FC={sk:'#d6ab97',ss:'#8c6a68',sd:'#5c4548',rim:'#eef4ff'},FL={sk:'#d9b19c',ss:'#8f6d6b',sd:'#5e4749',rim:'#eef4ff'},FR={sk:'#dcb6a0',ss:'#93716d',sd:'#61494b',rim:'#eef4ff'};
  const boss={fn:'p',P:{F:FC,jk:{c:'#23272f',s:'#15181d',d:'#0c0e12'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#6a1f28',hair:c1hair('#a9adb3','#72767e','grey'),bald:1,age:.95,lines:1,furrow:1,wide:1.08,mouth:'flat',open:.42}};
  const gar={fn:'p',P:{F:FL,jk:{c:'#3a3f4a',s:'#23272f',d:'#15181d'},shirt:'#e6ebf1',shirtS:'#98a1af',tie:'#26324c',hair:c1hair('#2a2220','#160f0d','short'),glasses:1,mouth:'smirk',open:.46}};
  const hel={fn:'p',P:{F:FR,jk:{c:'#2b3446',s:'#191f2b',d:'#0f131a'},shirt:'#d4e0ee',shirtS:'#8696ad',tie:null,hair:c1hair('#5a4030','#3a2a20','part'),mouth:'flat',browUp:1,age:.35,open:.46}};
  const mi={fn:'m',P:{F:C2FM,open:.38,look:.1}},va={fn:'v',P:{F:C2FV,open:.5,look:-.1,dx:-.4}};
  const bossT={fn:'p',P:{...boss.P,talk:.8,dx:.8,look:.2,browUp:-1}},miT={fn:'m',P:{F:C2FM,open:.38,talk:.7,look:.3,dx:.8}},vaS={fn:'v',P:{F:C2FV,open:.5,smile:1,look:0,dx:.6,talk:.4}};
  return {A:[boss,gar,hel],B:[mi,va,bossT],C:[miT,vaS,{fn:'p',P:{...hel.P,talk:.6,look:.3}}]};})();
CLIP.draw=(c,t)=>{const st=(Q.get('style')||'A').toUpperCase(),zm=st.length>1,L=P17T[st[0]];reset(c);c.fillStyle='#262b33';c.fillRect(0,0,W,H);
  c.fillStyle='#1c2027';c.fillRect(0,960,W,960);
  L.forEach((o,j)=>[0,1].forEach(row=>{P16.on=row;P17.on=row;const s=zm?15:6.6,x=180+j*360,y=zm?(row?1440+180:480+180):(row?1420:460);c.save();if(zm){c.beginPath();c.rect(j*360,row*960,360,960);c.clip();}c.translate(x,y);c.scale(s,s);
    const S={ol:'#0c0f17',lw:2.3,flat:true,s},P={...o.P,ty:44};
    if(o.fn==='p')c2person(c,S,P);else if(o.fn==='m')c2misha(c,S,P);else c2vadim(c,S,P);c.restore();}));
  P16.on=0;P17.on=0;txt(c,'было',40,60,{font:'700 40px Man',fill:'#fff',align:'left'});txt(c,'нуар',40,1020,{font:'700 40px Man',fill:'#ffd23f',align:'left'});};
