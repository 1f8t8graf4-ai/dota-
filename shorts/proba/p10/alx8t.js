/* лист проверки коня и всадника v8: node render.mjs alx8t - <папка> shots 0.5 */
CLIP.init=async()=>{};
function bg8(c,x0,y0,w,h,hy){c.save();c.beginPath();c.rect(x0,y0,w,h);c.clip();c.fillStyle=LG(c,0,y0,0,y0+h,[[0,'#3a2a6a'],[.45,'#e0705a'],[.62,'#ffc27a'],[.63,'#c9805a'],[1,'#4a2430']]);c.fillRect(x0,y0,w,h);
  const sx=x0+w*.6,sy=y0+h*.6;c.fillStyle=RG(c,sx,sy,0,w*.5,[[0,'rgba(255,240,200,.9)'],[.15,'rgba(255,200,140,.4)'],[1,'rgba(255,180,120,0)']]);c.fillRect(x0,y0,w,h);c.restore();}
CLIP.draw=(c,t,i)=>{c.fillStyle='#111';c.fillRect(0,0,W,H);setL(-.6,-.5,'#ffd2a0','#2c1236');
  const cells=[{p:hpStand({neck:.05}),k:650,cx:150-1.27*650,cy:150+1.95*650-1.4*650,hd:1,rider:0},{p:hpStand({}),k:230,cx:740,cy:610,rider:1},
    {p:hpGallop(.1,{}),k:200,cx:200,cy:1230,rider:1,spd:8,lean:.25,wind:1},{p:hpGallop(.27,{}),k:200,cx:740,cy:1230,rider:1,spd:8,lean:.25,wind:1},
    {p:hpRear(1,{}),k:190,cx:270,cy:1860,rider:1,lean:.35,wind:.4,stab:.85},{p:hpWalk(.4,{}),k:200,cx:740,cy:1840,rider:1,lean:.08,wind:.3}];
  cells.forEach((q,j)=>{const x0=(j%2)*540,y0=Math.floor(j/2)*640;bg8(c,x0,y0,540,640);c.save();c.beginPath();c.rect(x0,y0,540,640);c.clip();
    if(q.hd){const R=horse8(c,q.cx,q.cy+1.4*q.k,q.k,0,q.p,{t,noShadow:1});}
    else{let R;const o={t,lean:q.lean||.1,wind:q.wind??.4,stab:q.stab};R=horse8(c,q.cx,q.cy-10,q.k,0,q.p,{t,speed:q.spd||0,blanket:'#b8242a',under:(g,Rp)=>{if(q.rider)riderCape8(g,Rp,o);}});
      if(q.rider)rider8(c,R,o);}
    c.restore();});};
let R0=null;
