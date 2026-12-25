function mkCity(){CITY=mk(3200,1300);const c=CITY.getContext('2d');let r=17;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  const g=c.createLinearGradient(0,0,0,1300);g.addColorStop(0,'#0a1426');g.addColorStop(.7,'#1b2944');g.addColorStop(1,'#2a3554');c.fillStyle=g;c.fillRect(0,0,3200,1300);
  for(let L=0;L<3;L++){let x=-40;while(x<3240){const bw=60+rnd()*140,bh=(L===0?350:L===1?550:780)*(0.6+rnd()*.8);const col=['#0f1a2e','#0c1526','#09111f'][L];c.fillStyle=col;c.fillRect(x,1300-bh,bw,bh);
    for(let yy=1300-bh+14;yy<1290;yy+=18-L*2)for(let xx=x+6;xx<x+bw-6;xx+=11-L)if(rnd()<.28+L*.05){c.fillStyle=rnd()<.75?`rgba(255,210,150,${.35+L*.2})`:`rgba(170,205,255,${.3+L*.2})`;c.fillRect(xx,yy,4+L,6+L);}
    x+=bw+rnd()*20;}}
  const h=c.createLinearGradient(0,900,0,1300);h.addColorStop(0,'rgba(255,170,110,0)');h.addColorStop(1,'rgba(255,170,110,.12)');c.fillStyle=h;c.fillRect(0,900,3200,400);}
