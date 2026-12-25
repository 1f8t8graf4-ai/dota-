"use strict";
/* «Духless» v16 — «Рай миллионеров» днём (К12) и он же рентгеном (К47). Андрей: «рай не ночным, а нормальным — птички, бассейны,
   виллы; идея с ценниками норм, просто картинка не живая». 2.5D: земля плитками из одной текстуры, виллы коробками с крышами,
   деревья качаются, бассейны блестят, машина едет, птицы летят, ценники выскакивают; в конце — въездная арка. */
const RAI6={};
RAI6.X0=-30000;RAI6.X1=30000;RAI6.Z0=0;RAI6.Z1=60000;RAI6.PX=2400;
RAI6.w2t=(x,z)=>[(x-RAI6.X0)/(RAI6.X1-RAI6.X0)*RAI6.PX,(z-RAI6.Z0)/(RAI6.Z1-RAI6.Z0)*RAI6.PX];
RAI6.build=()=>{if(RAI6.tex)return;const N=RAI6.PX,cv=mk(N,N),g=cv.getContext('2d'),r=rng(12),T=RAI6.w2t,s=N/60000;
  g.fillStyle='#5b8c3c';g.fillRect(0,0,N,N);for(let i=0;i<N;i+=24){g.fillStyle=i%48?'rgba(120,170,70,.18)':'rgba(40,80,30,.12)';g.fillRect(i,0,12,N);}
  // озеро
  const [lx,lz]=T(15000,24000);g.fillStyle='#d9c99a';g.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,rr=1+.18*Math.sin(a*3)+.1*Math.cos(a*5);g.lineTo(lx+Math.cos(a)*9500*s*rr*1.05,lz+Math.sin(a)*7000*s*rr*1.05);}g.fill();
  g.fillStyle='#3d84b8';g.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,rr=1+.18*Math.sin(a*3)+.1*Math.cos(a*5);g.lineTo(lx+Math.cos(a)*9500*s*rr,lz+Math.sin(a)*7000*s*rr);}g.fill();
  g.fillStyle='rgba(140,200,235,.35)';g.beginPath();g.ellipse(lx-60,lz-40,180,80,.3,0,TAU);g.fill();
  // кольцевая дорога, бульвар, тупики
  const road=(pts,w)=>{g.strokeStyle='#a3a6ab';g.lineWidth=w*s;g.lineCap='round';g.lineJoin='round';g.beginPath();pts.forEach((p,i)=>{const q=T(p[0],p[1]);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();
    g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=40*s;g.setLineDash([300*s,300*s]);g.stroke();g.setLineDash([]);};
  RAI6.ring=[];for(let i=0;i<=96;i++){const a=i/96*TAU;RAI6.ring.push([-1500+15000*Math.cos(a),26000+13500*Math.sin(a)]);}road(RAI6.ring,950);
  road([[-1500,0],[-1500,12500]],1100);for(const a of [.3,1.2,2.2,3.6,4.7,5.6]){const p=[-1500+15000*Math.cos(a),26000+13500*Math.sin(a)],q=[-1500+21000*Math.cos(a),26000+19000*Math.sin(a)];road([p,q],700);}
  // участки, бассейны, дорожки
  RAI6.V=[];const kinds=['white','chalet','classic'];let id=0;
  for(const [rr,n,off] of [[19500,22,0],[9500,12,.13]]){for(let i=0;i<n;i++){const a=(i+.5)/n*TAU+off,x=-1500+rr*Math.cos(a),z=26000+rr*.9*Math.sin(a);if(z<5000&&Math.abs(x+1500)<4000)continue;if(Math.hypot(x-15000,(z-24000)*1.3)<11000)continue;
    const [px,pz]=T(x,z);g.fillStyle='#6fa34a';g.fillRect(px-90,pz-70,180,140);g.strokeStyle='#2f5a24';g.lineWidth=8;g.strokeRect(px-90,pz-70,180,140);
    const pw=46+20*r(),pd=26+10*r(),ox=(r()<.5?-1:1)*45;g.fillStyle='#e8f2f2';g.fillRect(px+ox-pw/2-5,pz+28-5,pw+10,pd+10);g.fillStyle='#2ec2c9';g.fillRect(px+ox-pw/2,pz+28,pw,pd);
    g.fillStyle='rgba(0,0,0,.2)';g.fillRect(px-40,pz-50,80,10);
    RAI6.V.push({x,z,k:kinds[id%3],h:600+150*r(),w:1500+300*r(),d:1100+200*r(),pool:[x+ox/s,z+(28+pd/2)/s,pw/s,pd/s],id:id++});}}
  RAI6.T=[];for(let i=0;i<260;i++){const x=RAI6.X0+r()*60000,z=r()*60000;if(Math.hypot(x-15000,(z-24000)*1.3)<10500)continue;if(RAI6.V.some(v=>Math.abs(v.x-x)<1600&&Math.abs(v.z-z)<1300))continue;const [px,pz]=T(x,z);g.fillStyle='rgba(20,40,15,.35)';g.beginPath();g.ellipse(px+8,pz+6,14,9,0,0,TAU);g.fill();RAI6.T.push([x,z,700+600*r(),r()]);}
  for(let z=600;z<12500;z+=1500)for(const x of [-2600,-400]){RAI6.T.push([x,z,900,r(),1]);}
  RAI6.tex=cv;};
RAI6.ground=(c,cam,E)=>{const S=2500,img=RAI6.tex,T=RAI6.w2t;for(let z=Math.floor((E[2]+1400)/S)*S+(E[2]+1400>0?0:0);z<RAI6.Z1;z+=S){if(z+S<E[2]+1400)continue;
  for(let x=RAI6.X0;x<RAI6.X1;x+=S){const z0=Math.max(z,E[2]+1400),P=[[x,0,z0],[x+S,0,z0],[x+S,0,z+S],[x,0,z+S]],q=pj(cam,P);if(!q)continue;
    if(Math.max(q[0][0],q[1][0],q[2][0],q[3][0])<-50||Math.min(q[0][0],q[1][0],q[2][0],q[3][0])>W+50||Math.min(q[0][1],q[2][1])>H+50)continue;
    const a=P.map(p=>T(p[0],p[2]));triTex(c,img,a[0],a[1],a[2],q[0],q[1],q[2]);triTex(c,img,a[0],a[2],a[3],q[0],q[2],q[3]);}}};
RAI6.villa=(c,cam,v,o={})=>{const {x,z,w,d,h}=v,col=v.k==='white'?'#f1f1ee':v.k==='chalet'?'#5a3b28':'#e2c77c',roof=v.k==='white'?'#d8d8d4':v.k==='chalet'?'#2a2622':'#b5552e';
  const a=[x-w/2,-h,z-d/2],b=[x+w/2,0,z+d/2];box16(c,cam,a,b,col,{t:roof,s:col,f:col,L:90000,ol:.25});
  // окна
  const fz=z-d/2-1;for(let i=0;i<4;i++){const wx=x-w/2+w*(.12+i*.22);const q=pj(cam,[[wx,-h*.82,fz],[wx+w*.14,-h*.82,fz],[wx+w*.14,-h*.12,fz],[wx,-h*.12,fz]]);if(q){PP(c,q);c.fillStyle=v.k==='white'?'#26323d':'rgba(40,60,80,.85)';c.fill();}}
  if(v.k!=='white'){const q=pj(cam,[[x-w/2-60,-h,z-d/2-60],[x+w/2+60,-h,z-d/2-60],[x,-h-(v.k==='chalet'?520:300),z],[x,-h-(v.k==='chalet'?520:300),z]]);if(q){PP(c,q);c.fillStyle=roof;c.fill();c.fillStyle='rgba(255,255,255,.12)';c.fill();}
    const q2=pj(cam,[[x-w/2-60,-h,z-d/2-60],[x-w/2-60,-h,z+d/2+60],[x,-h-(v.k==='chalet'?520:300),z]]);if(q2&&cam.o.x<x-w/2){PP(c,q2);c.fillStyle=roof;c.fill();c.fillStyle='rgba(0,0,0,.25)';c.fill();}}
  if(v.k==='classic'){for(let i=0;i<4;i++){const cx=x-w*.3+i*w*.2;ln3(c,cam,[cx,0,fz-120],[cx,-h*.95,fz-120],'#fbfbf6',40);}}};
RAI6.tree=(c,cam,tr,t)=>{const [x,z,h,ph,blv]=tr,p=cam.P(x,0,z);if(p[2]<200)return;const s=p[3],top=cam.P(x,-h,z),sw=Math.sin(t*1.6+ph*9)*14*s;
  c.strokeStyle='#4a3424';c.lineWidth=Math.max(1,60*s);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(top[0]+sw*.5,top[1]);c.stroke();
  const R=(blv?260:300+200*ph)*s;c.fillStyle=blv?'#3f7a33':ph>.5?'#2f6a2b':'#4b8a36';c.beginPath();c.arc(top[0]+sw,top[1],R,0,TAU);c.arc(top[0]+sw-R*.5,top[1]+R*.3,R*.75,0,TAU);c.arc(top[0]+sw+R*.55,top[1]+R*.25,R*.7,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,220,.16)';c.beginPath();c.arc(top[0]+sw-R*.3,top[1]-R*.35,R*.5,0,TAU);c.fill();};
RAI6.car=(c,cam,k)=>{const P=RAI6.ring,n=P.length-1,f=((k%1)+1)%1*n,i=Math.floor(f),a=P[i],b=P[i+1],m=f-i,x=lp(a[0],b[0],m),z=lp(a[1],b[1],m);
  box16(c,cam,[x-230,-170,z-100],[x+230,0,z+100],'#f4f5f6',{t:'#e9ebee',L:90000});const q=pj(cam,[[x-150,-170,z-101],[x+120,-170,z-101],[x+120,-110,z-101],[x-150,-110,z-101]]);if(q){PP(c,q);c.fillStyle='#1e2a36';c.fill();}};
RAI6.scene=(c,u,tp,o={})=>{RAI6.build();const k=c1cl(u/(o.d||2.2)),E=o.E?o.E(k):[lp(-3500,-1500,k),-5200,lp(-2000,8200,c1io(k))],T=[E[0]+1200,E[1]+4400,E[2]+6200],cam=C3(E,T,1250,.02*Math.sin(u*1.5));
  c.fillStyle=lg(c,0,0,0,H*.4,[[0,'#7fb6e8'],[1,'#dfeef6']]);c.fillRect(0,0,W,H);
  const hz=cam.P(E[0],0,RAI6.Z1)[1];c.fillStyle='#3b6b3a';c.beginPath();c.moveTo(0,hz+6);for(let x=0;x<=W;x+=30)c.lineTo(x,hz-14-10*Math.sin(x*.05)-8*Math.sin(x*.13));c.lineTo(W,hz+30);c.lineTo(0,hz+30);c.fill();
  RAI6.ground(c,cam,E);
  c.save();c.globalCompositeOperation='screen';for(const v of RAI6.V){const [px,pz,pw,pd]=v.pool;if(pz<E[2]+1500)continue;for(let j=0;j<3;j++){const zz=pz-pd/2+pd*((j/3+tp*.4+v.id*.13)%1),q=pj(cam,[[px-pw/2+20,0,zz],[px+pw/2-20,0,zz]]);if(!q)continue;c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=2;c.beginPath();c.moveTo(q[0][0],q[0][1]);c.lineTo(q[1][0],q[1][1]);c.stroke();}}c.restore();
  if(o.xray)o.xray(c,cam,E);
  const items=[];RAI6.V.forEach(v=>{if(v.z-v.d/2>E[2]+1500)items.push([v.z,()=>{if(o.ghost){c.save();c.globalAlpha=.35;RAI6.villa(c,cam,v);c.restore();}else RAI6.villa(c,cam,v);}]);});
  RAI6.T.forEach(tr=>{if(tr[1]>E[2]+1500)items.push([tr[1],()=>RAI6.tree(c,cam,tr,tp)]);});
  for(const ck of [.18+tp*.035,.62+tp*.035]){items.push([0,()=>RAI6.car(c,cam,ck)]);}
  items.sort((a,b)=>b[0]-a[0]).forEach(f=>f[1]());
  // дымка к горизонту
  c.fillStyle=lg(c,0,hz-20,0,hz+420,[[0,'rgba(225,238,246,.75)'],[1,'rgba(225,238,246,0)']]);c.fillRect(0,hz-20,W,440);
  // птицы
  if(o.birds!==0){const bk=c1cl((u-1.3)/1.1);if(bk>0&&bk<1)for(let i=0;i<6;i++){const bx=lp(-120,1200,bk)+i*42-(i%2)*30,by=480+i*26-120*bk+(i%3)*18,fl=Math.sin(tp*22+i)*12;c.strokeStyle='#1d2228';c.lineWidth=4;c.beginPath();c.moveTo(bx-22,by-fl);c.quadraticCurveTo(bx-10,by-6,bx,by);c.quadraticCurveTo(bx+10,by-6,bx+22,by-fl);c.stroke();}}
  // ценники
  if(o.tags!==0){const TG=[[.95,'€ 2 400 000'],[1.55,'€ 3 100 000'],[1.9,'€ 1 900 000']];TG.forEach(([ta,s],j)=>{if(u<ta)return;const v=RAI6.V.filter(v=>v.z>E[2]+6000).sort((a,b)=>Math.abs(a.x-E[0])-Math.abs(b.x-E[0]))[j];if(!v)return;
    const q=cam.P(v.x,-v.h-400,v.z);if(q[2]<200||q[1]<120||q[1]>1300)return;const kk=c1out(c1cl((u-ta)/.2)),y1=q[1]-120*kk;c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=3;c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(q[0],y1+30);c.stroke();
    c.save();c.translate(q[0],y1);c.scale(.7+.3*kk,.7+.3*kk);c.font='800 40px Man';const w=c.measureText(s).width+44;c.fillStyle='#fffdf8';c.beginPath();c.roundRect(-w/2,-32,w,64,14);c.fill();c.fillStyle='#c9a227';c.beginPath();c.arc(-w/2+18,0,7,0,TAU);c.fill();txt(c,s,8,2,{font:'800 40px Man',fill:'#1b1d21'});c.restore();});}
  // арка
  if(o.arch!==0){const az=12500,ql=pj(cam,[[-3300,0,az],[-3300,-1500,az]]),qr=pj(cam,[[300,0,az],[300,-1500,az]]);if(ql&&qr){const s=cam.P(-1500,-1500,az)[3];
    c.fillStyle='#f3efe6';for(const q of [ql,qr]){c.fillRect(q[1][0]-110*s,q[1][1],220*s,q[0][1]-q[1][1]);}const by=ql[1][1]-260*s;c.fillRect(ql[1][0]-160*s,by,qr[1][0]-ql[1][0]+320*s,300*s);
    txt(c,'РАЙ МИЛЛИОНЕРОВ',(ql[1][0]+qr[1][0])/2,by+150*s,{font:`900 ${Math.max(8,170*s)|0}px Mont`,fill:'#b8902a'});}}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,120,80,0,120,80,900,[[0,'rgba(255,246,220,.35)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();return {cam,E};};
// К12 · нырок из буклета в живой посёлок днём
DV.sc[12]=(c,u,S,tp)=>{if(u>=.35){RAI6.scene(c,u,tp);return;}const x=DV.buf(3);RAI6.scene(x,u,tp,{tags:0,birds:0});
  c.fillStyle=lg(c,0,0,0,H,[[0,'#3a2416'],[1,'#1e120a']]);c.fillRect(0,0,W,H);const k=c1io(u/.35),w=lp(620,1180,k),h=w*1.4,cy=lp(880,960,k);
  c.save();c.translate(540,cy);c.rotate(lp(-.06,0,k));c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-w/2+14,-h/2+20,w,h+110);c.fillStyle='#fbfaf5';c.fillRect(-w/2-24,-h/2-24,w+48,h+150);
  c.drawImage(x.canvas,-w/2,-h/2,w,h);txt(c,'РАЙ МИЛЛИОНЕРОВ',0,h/2+48,{font:`900 ${44*w/620|0}px Mont`,fill:'#1d2430'});txt(c,'коттеджный посёлок',0,h/2+96,{font:`600 ${28*w/620|0}px Man`,fill:'#6b7380'});c.restore();};
