"use strict";
/* лист Вадима в профиль: три позы крупно, свет против камеры */
CLIP.draw=(c,t,i)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#151821'],[1,'#0b0c11']]);c.fillRect(0,0,W,H);glow(c,760,300,700,[1,.75,.45],.35);glow(c,760,300,180,[1,.85,.6],.6);
  const p=Math.round(t);
  if(p===0){vadimProf(c,640,700,2600,{dir:1,mo:0,ang:.3});}
  if(p===1){vadimProf(c,640,700,2600,{dir:1,mo:1,ang:1,tilt:.08});}
  if(p===2){vadimProf(c,700,820,1250,{dir:1,mo:.8,ang:1,pt:1,jab:.5,tilt:.06});}
  if(p===3){vadimProf(c,420,820,1250,{dir:-1,mo:.6,ang:1,pt:1,jab:-.5});}
  txt(c,'поза '+p,60,80,{font:'800 40px Mont',align:'left'});};
