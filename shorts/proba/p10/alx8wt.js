/* лист походки v8.1: node render.mjs alx8wt - <папка> shots 0.5 — 8 фаз шага, крупно; второй ряд — бег */
CLIP.init=async()=>{};
CLIP.draw=(c,t,i)=>{c.fillStyle='#2a2440';c.fillRect(0,0,W,H);setL(-.6,-.5,'#ffd2a0','#2c1236');
  for(let j=0;j<8;j++){const x=80+(j%4)*270,y=640+Math.floor(j/4)*620;c.fillStyle='#4a3a50';c.fillRect(x-130,y,260,6);
    const P=g8walk(j/8,{vm:1.1});man8(c,x,y,300,0,P,COS6.mac||COS5.mac,{t});}
  for(let j=0;j<4;j++){const x=110+j*270,y=1860;c.fillStyle='#4a3a50';c.fillRect(x-130,y,260,6);const P=g8walk(j/4,{vm:3,run:1});man8(c,x,y,300,0,P,COS6.mac||COS5.mac,{t});}};
