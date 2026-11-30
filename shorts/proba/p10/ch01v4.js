"use strict";
/* «Духless», глава 01 v4 (30.11; Андрей: «мы далеко отошли от ch01 v3 — попробуй ещё раз»).
   Всё как v3 (темп, камера, переходы, лучи, HUD, субтитры), но вип — новая серебристая комната с картинки Gemini:
   Миша и Вадим оживлены по кадрам (tools/rig/ch4_plates.py → P10A/vip4/fNNNN.jpg, номер = кадр главы).
   Рисуем вместо c2night (его зовут только кадры «misha» и «vadim»), камера кадра остаётся.
   N=777 P10A=<папка с vip4/> node render.mjs ch01v4 vip out.mp4 */
const C4P={};
window.PRE=async i=>{const t=i/30;if(!((t>=9.9&&t<=14.5)||(t>=16.3&&t<=19.9)))return;
  if(C4P[i])return;const im=new Image();im.src=`/a/vip4/f${String(i).padStart(4,'0')}.jpg`;await im.decode().catch(()=>{});C4P[i]=im;
  for(const k of Object.keys(C4P))if(Math.abs(+k-i)>6)delete C4P[k];};
c2night=function(c,t,o){const i=Math.round(t*30),im=C4P[i];if(!im||!im.naturalWidth){c.fillStyle='#c9d3dc';c.fillRect(-W,-H,3*W,3*H);return;}
  c.drawImage(im,0,0,W,H);};
