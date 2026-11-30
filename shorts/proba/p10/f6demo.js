"use strict";
/* Лист лиц v6 рядом с кадрами фильма: P10A=<папка с фото> node render.mjs f6demo - <папка> shots 0 */
CLIP.fonts=['700 30px Man'];
const FD={};
CLIP.init=async()=>{for(const [k,f] of [['shef','shef-kabinet.png'],['garrido','garrido.png'],['misha','misha-i-max-vip.png'],['vadim','vadim-parking.png'],['max','max-chernyj-pidzhak.png']])FD[k]=await loadImg('/a/'+f);};
CLIP.draw=(c,t)=>{c.fillStyle='#0b0d12';c.fillRect(0,0,W,H);
  const S0={ol:'#0c0f17',lw:2.4,flat:true},PW=540,PHh=640;
  const day={sk:'#d8ad99',ss:'#8e6c6a',sd:'#5e4749',rim:'#eef4ff'},warm={sk:'#dca68c',ss:'#8c5c50',sd:'#5c3a34',rim:'#ffd2a6'},vip={sk:'#c4a39c',ss:'#7a5f6e',sd:'#4e3f4e',rim:'#e6dcff'},olive={sk:'#c9a387',ss:'#836350',sd:'#56403a',rim:'#eef4ff'};
  const L=[['shef','Шеф',warm,{jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#5a1a22',wide:1.12}],
    ['garrido','Гарридо',olive,{jk:{c:'#3c4047',s:'#24272d',d:'#16181c'},shirt:'#e9ecf0',shirtS:'#9aa2ad',tie:'#1e2433',wide:1}],
    ['assist','Помощница',day,{jk:{c:'#2a2d36',s:'#181a20',d:'#0f1014'},blouse:'#efe9e2',blouseS:'#b9b0a6',wide:.86}],
    ['misha','Миша',vip,{jk:{c:'#aab4c3',s:'#5d687e',d:'#3b4256'},shirt:'#aab4c3',shirtS:'#5d687e',noLapel:1,wide:1.1}],
    ['vadim','Вадим',vip,{jk:{c:'#1c2232',s:'#10141e',d:'#0a0d14'},shirt:'#8ea6c6',shirtS:'#5d7394',tie:'#1d2235',wide:1}],
    ['max','Макс',day,{jk:{c:'#16181d',s:'#0c0d10',d:'#060708'},shirt:'#eceef2',shirtS:'#9ba3af',wide:1.04}]];
  L.forEach(([ch,name,F,o],i)=>{const x=(i%2)*PW,y=Math.floor(i/2)*PHh;c.save();c.beginPath();c.rect(x,y,PW,PHh);c.clip();
    c.fillStyle=i%2?'#1d2230':'#262019';c.fillRect(x,y,PW,PHh);
    const s=11.5;c.save();c.translate(x+290,y+390);c.scale(s,s);F6.person(c,{...S0,s},{ch,F,ty:30,...o,look:ch==='vadim'?-.3:0});c.restore();
    if(FD[ch]){const im=FD[ch],iw=im.width,ih=im.height,k=Math.min(200/iw,170/ih);c.save();c.fillStyle='#000';c.fillRect(x+PW-iw*k-14,y+PHh-ih*k-14,iw*k+8,ih*k+8);c.drawImage(im,x+PW-iw*k-10,y+PHh-ih*k-10,iw*k,ih*k);c.restore();}
    c.restore();txt(c,name,x+18,y+30,{font:'700 28px Man',align:'left',fill:'#fff',shadow:'rgba(0,0,0,.7)',sb:6});});};
