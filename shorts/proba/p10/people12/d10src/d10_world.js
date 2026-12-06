function world(t,R){const c=G2,S=CAM.S,px=x=>CAM.ox+x*S,py=y=>CAM.oy-y*S;
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#141b28');g.addColorStop(.75,'#10151f');g.addColorStop(1,'#0c1018');c.fillStyle=g;c.fillRect(0,0,W,H);
  const wy0=py(8.6),wy1=py(2.35),base=py(.62);
  // окна во всю стену: город за стеклом едет медленнее (дальний план)
  for(let k=-4;k<8;k++){const x0=px(k*3.3-1.35),x1=px(k*3.3+1.35);if(x1<-50||x0>W+50)continue;
    c.save();c.beginPath();c.rect(x0,wy0,x1-x0,wy1-wy0);c.clip();const off=-(CAM.cx*S*.3)%1600;c.drawImage(CITY,off-800,wy1-1300*(S/190)*.9,3200*(S/190)*.9,1300*(S/190)*.9);
    const gl=c.createLinearGradient(x0,0,x1,0);gl.addColorStop(0,'rgba(170,200,255,.07)');gl.addColorStop(.5,'rgba(170,200,255,0)');gl.addColorStop(1,'rgba(170,200,255,.05)');c.fillStyle=gl;c.fillRect(x0,wy0,x1-x0,wy1-wy0);c.restore();
    c.fillStyle='#07090e';c.fillRect(x0-9,wy0,18,wy1-wy0);c.fillRect(x1-9,wy0,18,wy1-wy0);c.fillRect((x0+x1)/2-5,wy0,10,wy1-wy0);c.fillRect(x0-9,wy1-6,x1-x0+18,20);
    // отсвет окна на полу
    const fg=c.createLinearGradient(0,base,0,H);fg.addColorStop(0,'rgba(140,175,235,.10)');fg.addColorStop(1,'rgba(140,175,235,0)');c.fillStyle=fg;c.fillRect(x0+10,base,x1-x0-20,H-base);}
  // стена под окнами и плинтус
  c.fillStyle='#121722';c.fillRect(0,wy1+14,W,base-wy1-14);c.fillStyle='rgba(255,255,255,.04)';c.fillRect(0,wy1+14,W,3);
  // пол
  const fl=c.createLinearGradient(0,base,0,H);fl.addColorStop(0,'#1a1e26');fl.addColorStop(1,'#0e1116');c.fillStyle=fl;c.fillRect(0,base,W,H-base);
  c.fillStyle='#0a0c11';c.fillRect(0,base-4,W,8);
  for(const z of[-1.2,-.7,-.2,.35,.95,1.7,2.6]){c.fillStyle='rgba(255,255,255,.025)';c.fillRect(0,CAM.oy+KZ*z*S,W,2);}
  // тёплый свет лампы слева
  const wm=c.createRadialGradient(px(-4.2),py(4.5),20,px(-4.2),py(4.5),S*5);wm.addColorStop(0,'rgba(255,190,120,.16)');wm.addColorStop(1,'rgba(255,190,120,0)');c.fillStyle=wm;c.fillRect(0,0,W,H);
  // торшер
  {const lx=px(-4.2);c.fillStyle='#0b0d12';c.fillRect(lx-4,py(4.3),8,py(0)-py(4.3));c.fillRect(lx-60,py(.05),120,10);
    c.fillStyle='#e9c597';c.beginPath();c.moveTo(lx-70,py(4.3));c.lineTo(lx+70,py(4.3));c.lineTo(lx+45,py(5.1));c.lineTo(lx-45,py(5.1));c.closePath();c.fill();}
}
