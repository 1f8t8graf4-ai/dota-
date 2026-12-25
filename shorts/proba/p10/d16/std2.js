"use strict";
/* «Духless» v16 — тест-кусок, правка 2 (08.12; Андрей: «переделай ща и типов тоже»; разбор Gemini — что подтвердилось по кадрам).
   Люди — мои, nightB (как Миша в v14); кисть — один силуэт: ладонь и пальцы одной формой, пальцы видны только у кончиков
   (сомкнуты, лесенкой: средний длиннее, мизинец короче), большой палец короче и сужается, лежит под ладонью.
   Старый вариант теста — QX='&std2=0'. */
if(Q.get('std2')!=='0'){
(function(){
gHand=function(c,S,x,y,ang,L,Wd,col,sh,o={}){c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  L*=.86;Wd*=.9;const w=Wd/2,cu=Math.max(0,Math.min(1,o.curl||0)),pl=L*.44,fl=L*.56*(1-.38*cu);
  // пальцы: мизинец (−w) … указательный (+w, у большого)
  const F=[[-w*.80,-w*.40,.78],[-w*.40,w*.02,.95],[w*.02,w*.44,1],[w*.44,w*.86,.93]];
  const P=['M',0,-w*.70,'C',pl*.45,-w*.88,pl*.82,-w*.95,pl*.98,-w*.84];let kp=1;
  F.forEach(([y0,y1,kk],i)=>{const r=(y1-y0)/2,xe=pl+fl*kk,ym=(y0+y1)/2,t=r*(.18+.1*cu);
    if(i)P.push('L',pl+fl*(.58+.1*cu)*Math.min(kk,kp),y0);
    P.push('L',xe-r*1.05,y0+t*.4,'C',xe-r*.25,y0+t*.2,xe,ym-r*.55,xe,ym,'C',xe,ym+r*.55,xe-r*.25,y1-t*.2,xe-r*1.05,y1-t*.4);kp=kk;});
  P.push('L',pl*1.02,w*.9,'C',pl*.72,w*1.0,pl*.36,w*.94,0,w*.72,'Z');
  // большой палец — под ладонью, короче, сужается к кончику, сустав чуть отогнут
  const th=['M',pl*.12,w*.52,'C',pl*.34,w*1.12,pl*.58,w*1.42,pl*.84,w*1.4,'C',pl*.98,w*1.38,pl*1.02,w*1.22,pl*.92,w*1.12,'C',pl*.76,w*.98,pl*.52,w*.78,pl*.32,w*.44,'Z'];
  if(o.cast){c.save();c.shadowColor='rgba(6,14,24,.42)';c.shadowBlur=14;c.shadowOffsetY=10;c.fillStyle=col;gP(c,P);c.fill();gP(c,th);c.fill();c.restore();}
  gP(c,th);gInk(c,S,col,.9);gIn(c,th,()=>{c.fillStyle=sh;c.fillRect(0,w*.95,L,w);});gP(c,th);gInk(c,S,null,.85);
  gP(c,P);gInk(c,S,col);
  gIn(c,P,()=>{c.fillStyle=sh;c.beginPath();c.ellipse(pl*.95,w*1.12,L*.8,w*.5,0,0,TAU);c.fill();
    // костяшки: мягкие светлые бугорки, без обводки
    c.fillStyle='rgba(255,240,225,.14)';F.forEach(([y0,y1])=>{c.beginPath();c.ellipse(pl*.98,(y0+y1)/2,L*.045,(y1-y0)*.32,0,0,TAU);c.fill();});
    c.fillStyle=rgba(S.ol,.08);c.fillRect(pl+fl*.62,-w,L,w*2);});
  gP(c,P);gInk(c,S,null);
  gLine(c,S,['M',pl*.92,-w*.66,'Q',pl*1.02,0,pl*.92,w*.6],.3,rgba(S.ol,.3));
  c.restore();};
})();

/* ---------- К12 · «Рай миллионеров» на закате: сверху вниз, нырок к дороге, низко сквозь арку к главной вилле ---------- */
const sm2=x=>x*x*(3-2*x),cl2=x=>x<0?0:x>1?1:x,hs=(a)=>{const v=Math.sin(a*127.1+311.7)*43758.5453;return v-Math.floor(v);};
const R7={};
R7.prep=()=>{if(R7.ok)return;RAI6.build();R7.ok=1;
  R7.MV={x:-1500,z:17200,w:2900,d:1700,h:980,k:'classic',id:99,main:1};
  R7.V=RAI6.V.filter(v=>!(Math.abs(v.x-R7.MV.x)<3600&&Math.abs(v.z-R7.MV.z)<2600)&&!(Math.abs(v.x+1500)<3900&&v.z<13800));
  R7.T=RAI6.T.filter(t=>!t[4]&&!(Math.abs(t[0]-R7.MV.x)<3000&&Math.abs(t[1]-R7.MV.z)<2600)&&!(Math.abs(t[0]+1500)<3600&&t[1]<16500));
  R7.L=[];for(let z=900;z<12200;z+=1400)for(const x of [-2780,-220])R7.L.push([x,z]);
  R7.C=[];for(let z=200;z<12000;z+=1400)for(const x of [-3400,400])R7.C.push([x,z+(x<0?0:700)]);
  // вилла с ценником слева: ближайшая к точке у бульвара
  const k=R7.cam(1.32).cam;R7.tag1=R7.V.map(v=>[v,k.P(v.x,-v.h-420,v.z)]).filter(([v,q])=>v.x<-4600&&q[2]>2500&&q[0]>80&&q[0]<440&&q[1]>380&&q[1]<1050).sort((a,b)=>a[1][2]-b[1][2]).map(a=>a[0])[0]||null;};
R7.cam=(u)=>{const s=u/2.2,f=s*s*(1.6-.6*s),g=c1io(cl2(u/1.1)),g2=c1io(cl2((u-.22)/1.0));
  const E=[-1500+lp(900,0,g)+60*Math.sin(u*1.7),lp(-14500,-430,g)+22*Math.sin(u*5.3)*g,5000+9500*f];
  const T=[E[0]+lp(-1400,0,g2),E[1]+lp(9200,150,g2),E[2]+lp(3100,6000,g2)];return {E,T,cam:C3(E,T,1250,lp(.05,0,g)+.012*Math.sin(u*1.3))};};
R7.ground=(c,cam,E)=>{const S=2000,img=RAI6.tex,T=RAI6.w2t,pt=Math.atan2(cam.o.y<0?1:1,1),pitch=cam.o.pitch,ay=-E[1],hf=Math.atan(960/1250);
  let zmin=pitch+hf>Math.PI/2?E[2]-ay*Math.tan(pitch+hf-Math.PI/2)-600:E[2]+Math.max(120,ay/Math.tan(pitch+hf)-250);zmin=Math.max(RAI6.Z0,zmin);
  // плитки мельче у камеры: аффинная текстура на большой близкой плитке кривит дорогу
  for(let z=zmin,St;z<RAI6.Z1;z+=St){const dist=Math.hypot(z-E[2],ay);St=Math.max(260,Math.min(S,dist*.28));const xr=dist*1.6+3000,xa=Math.max(RAI6.X0,Math.floor((E[0]-xr)/St)*St),xb=Math.min(RAI6.X1,E[0]+xr);
    for(let x=xa;x<xb;x+=St){const z0=z,z1=Math.min(RAI6.Z1,z+St),P=[[x,0,z0],[x+St,0,z0],[x+St,0,z1],[x,0,z1]],q=pj(cam,P);if(!q)continue;
    if(Math.max(q[0][0],q[1][0],q[2][0],q[3][0])<-60||Math.min(q[0][0],q[1][0],q[2][0],q[3][0])>W+60||Math.min(q[0][1],q[1][1],q[2][1],q[3][1])>H+60||Math.max(q[0][1],q[1][1],q[2][1],q[3][1])<-60)continue;
    const a=P.map(p=>T(p[0],p[2]));triTex(c,img,a[0],a[1],a[2],q[0],q[1],q[2]);triTex(c,img,a[0],a[2],a[3],q[0],q[2],q[3]);}}};
// пятно света на земле (эллипс по проекции)
R7.pool=(c,cam,x,z,R,col)=>{const o=cam.P(x,0,z);if(o[2]<60)return;const a=cam.P(x+R,0,z),b=cam.P(x,0,z+R),rx=Math.abs(a[0]-o[0]),ry=Math.max(2,Math.abs(b[1]-o[1]));
  if(o[0]+rx<0||o[0]-rx>W||o[1]+ry*1.6<0||o[1]-ry*1.6>H)return;c.save();c.translate(o[0],o[1]);c.scale(1,ry/rx);c.fillStyle=rg(c,0,0,0,0,0,rx,[[0,col],[1,'rgba(0,0,0,0)']]);c.beginPath();c.arc(0,0,rx,0,TAU);c.fill();c.restore();};
R7.glow=(c,p,r,col)=>{if(p[2]<20)return;c.fillStyle=rg(c,p[0],p[1],0,p[0],p[1],r,[[0,col],[1,'rgba(0,0,0,0)']]);c.fillRect(p[0]-r,p[1]-r,2*r,2*r);};
R7.villa=(c,cam,v,u)=>{const {x,z,w,d,h}=v,wall=v.k==='white'?'#bdb9cc':v.k==='chalet'?'#4a3428':'#c6a774',roof=v.k==='white'?'#8f8ca3':v.k==='chalet'?'#211c1c':'#7a3a28';
  box16(c,cam,[x-w/2,-h,z-d/2],[x+w/2,0,z+d/2],wall,{t:roof,s:wall,f:wall,L:42000,ol:.3});
  const fz=z-d/2-1,on=.35+.55*c1cl((u-.15)/1.2);
  for(let i=0;i<4;i++){const wx=x-w/2+w*(.12+i*.22),q=pj(cam,[[wx,-h*.82,fz],[wx+w*.14,-h*.82,fz],[wx+w*.14,-h*.12,fz],[wx,-h*.12,fz]]);if(!q)continue;const lit=v.main||hs(v.id*7+i)<on;
    PP(c,q);c.fillStyle=lit?'#ffcf7e':'#1b2232';c.fill();if(lit){c.fillStyle='rgba(255,255,255,.25)';c.fill();}}
  if(v.k!=='white'){const rh=v.k==='chalet'?520:300,q=pj(cam,[[x-w/2-60,-h,z-d/2-60],[x+w/2+60,-h,z-d/2-60],[x,-h-rh,z],[x,-h-rh,z]]);if(q){PP(c,q);c.fillStyle=roof;c.fill();c.fillStyle='rgba(255,170,120,.12)';c.fill();}}
  if(v.k==='classic'){for(let i=0;i<(v.main?6:4);i++){const cx=x-w*.36+i*w*(v.main?.144:.2);ln3(c,cam,[cx,0,fz-130],[cx,-h*.95,fz-130],'#efe4c8',v.main?55:40);}}};
R7.villaLights=(c,cam,v,u)=>{const {x,z,w,d,h}=v,fz=z-d/2-1,on=.35+.55*c1cl((u-.15)/1.2);for(let i=0;i<4;i++){if(!(v.main||hs(v.id*7+i)<on))continue;const p=cam.P(x-w/2+w*(.19+i*.22),-h*.47,fz);R7.glow(c,p,Math.min(160,520*p[3]),'rgba(255,190,100,.35)');}};
R7.tree=(c,cam,tr,t)=>{const [x,z,h,ph]=tr,p=cam.P(x,0,z);if(p[2]<200)return;const s=p[3],top=cam.P(x,-h,z),sw=Math.sin(t*1.6+ph*9)*10*s;
  c.strokeStyle='#120d0c';c.lineWidth=Math.max(1,60*s);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(top[0]+sw*.5,top[1]);c.stroke();
  const R=(300+200*ph)*s;c.fillStyle=ph>.5?'#16232a':'#1b2c2c';c.beginPath();c.arc(top[0]+sw,top[1],R,0,TAU);c.arc(top[0]+sw-R*.5,top[1]+R*.3,R*.75,0,TAU);c.arc(top[0]+sw+R*.55,top[1]+R*.25,R*.7,0,TAU);c.fill();
  c.fillStyle='rgba(255,140,90,.22)';c.beginPath();c.arc(top[0]+sw-R*.35,top[1]-R*.3,R*.55,0,TAU);c.fill();};
R7.cypress=(c,cam,x,z,t)=>{const p=cam.P(x,0,z),q=cam.P(x,-2600,z);if(p[2]<60)return;const w=420*p[3],hgt=p[1]-q[1],sw=Math.sin(t*1.3+x)*6*p[3];
  c.fillStyle='#0d1518';c.beginPath();c.moveTo(p[0]-w*.35,p[1]);c.quadraticCurveTo(p[0]-w*.75,p[1]-hgt*.55,q[0]+sw,q[1]);c.quadraticCurveTo(p[0]+w*.75,p[1]-hgt*.55,p[0]+w*.35,p[1]);c.fill();
  c.fillStyle='rgba(255,130,80,.2)';c.beginPath();c.moveTo(p[0]-w*.3,p[1]-hgt*.05);c.quadraticCurveTo(p[0]-w*.68,p[1]-hgt*.55,q[0]+sw,q[1]);c.quadraticCurveTo(p[0]-w*.3,p[1]-hgt*.5,p[0]-w*.12,p[1]-hgt*.05);c.fill();};
R7.lamp=(c,cam,x,z)=>{const p=cam.P(x,0,z),q=cam.P(x,-1150,z);if(p[2]<60)return;c.strokeStyle='#0b0e13';c.lineWidth=Math.max(1,46*p[3]);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();
  c.fillStyle='#ffe2a8';c.beginPath();c.arc(q[0],q[1],Math.max(1.2,60*q[3]),0,TAU);c.fill();};
R7.car=(c,cam,x,z,dir,body)=>{const p=cam.P(x,0,z);if(p[2]<80)return;box16(c,cam,[x-230,-160,z-110],[x+230,0,z+110],body,{t:'#2a3140',L:42000});
  const zf=dir>0?z+111:z-111;box16(c,cam,[x-170,-260,z-60],[x+170,-160,z+60],'#141922',{t:'#1f2633',L:42000});return zf;};
R7.carLights=(c,cam,x,z,dir)=>{const back=dir>0?z-112:z+112,front=dir>0?z+112:z-112,E=cam.o;
  // фары: к камере светят, если машина едет на нас
  if((front-E.z)*dir<0||dir<0){for(const dx of [-150,150]){const p=cam.P(x+dx,-90,front);if(p[2]>40)R7.glow(c,p,Math.min(110,900*p[3]),'rgba(235,240,255,.7)');}}
  R7.pool(c,cam,x,front+dir*1100,800,'rgba(240,235,210,.2)');
  for(const dx of [-170,170]){const p=cam.P(x+dx,-110,back);if(p[2]>40)R7.glow(c,p,Math.min(160,700*p[3]),'rgba(255,40,40,.85)');}};
R7.arch=(c,cam)=>{const az=12500,E=cam.o;if(E.z>az+200)return;
  box16(c,cam,[-3450,-1750,az-170],[-3150,0,az+170],'#cbbd9e',{L:42000,ol:.3});box16(c,cam,[150,-1750,az-170],[450,0,az+170],'#cbbd9e',{L:42000,ol:.3});
  box16(c,cam,[-3650,-2150,az-200],[650,-1750,az+200],'#d6c8a6',{L:42000,ol:.3});
  const m=cam.P(-1500,-1950,az-201);if(m[2]>40){const fs=Math.max(6,175*m[3]);c.save();c.font=`900 ${fs|0}px Mont`;c.textAlign='center';c.textBaseline='middle';c.shadowColor='#ffb547';c.shadowBlur=Math.min(40,fs*.35);c.fillStyle='#ffd27a';c.fillText('РАЙ МИЛЛИОНЕРОВ',m[0],m[1]);c.restore();}
  for(const x of [-3300,300]){const p=cam.P(x,-500,az-180);if(p[2]>40)R7.glow(c,p,Math.min(420,2400*p[3]),'rgba(255,190,110,.4)');}};
R7.fountain=(c,cam,x,z,t)=>{const o=cam.P(x,0,z);if(o[2]<200)return;const a=cam.P(x+700,0,z),b=cam.P(x,0,z+700),rx=Math.abs(a[0]-o[0]),ry=Math.max(2,Math.abs(b[1]-o[1]));
  c.fillStyle='#2b3550';c.beginPath();c.ellipse(o[0],o[1],rx*1.05,ry*1.05,0,0,TAU);c.fill();c.fillStyle='rgba(80,200,255,.55)';c.beginPath();c.ellipse(o[0],o[1],rx*.92,ry*.92,0,0,TAU);c.fill();
  c.save();c.globalCompositeOperation='lighter';for(let i=0;i<40;i++){const ph=(i/40+t*.9)%1,ang=i*2.399,r0=180*ph,hh=-900*(4*ph*(1-ph))-150;const p=cam.P(x+Math.cos(ang)*r0,hh,z+Math.sin(ang)*r0);if(p[2]<40)continue;c.fillStyle=`rgba(200,235,255,${.5*(1-ph)})`;c.beginPath();c.arc(p[0],p[1],Math.min(5,Math.max(1,24*p[3])),0,TAU);c.fill();}c.restore();};
R7.tag=(c,cam,v,ta,u,val)=>{if(u<ta)return;const q=cam.P(v.x,-v.h-(v.main?700:420),v.z);if(q[2]<200||q[1]<140||q[1]>1380||q[0]<60||q[0]>W-60)return;
  const kk=c1out(c1cl((u-ta)/.22)),cn=c1cl((u-ta)/.25),n=Math.round(val*cn/1000)*1000,s='€ '+n.toLocaleString('ru-RU').replace(/ /g,' '),dx=(q[0]<540?1:-1)*110*kk,y1=q[1]-150*kk;
  c.strokeStyle='rgba(255,236,200,.9)';c.lineWidth=3;c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(q[0]+dx,y1+34);c.stroke();c.fillStyle='#fff2d6';c.beginPath();c.arc(q[0],q[1],5,0,TAU);c.fill();
  c.save();c.translate(q[0]+dx,y1);c.scale(.75+.25*kk,.75+.25*kk);c.font='800 40px Man';const w=Math.max(c.measureText('€ 0 000 000').width,c.measureText(s).width)+48;
  c.fillStyle=rg(c,0,0,0,0,0,w*.8,[[0,'rgba(255,190,90,.35)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-w,-w*.6,2*w,1.2*w);
  c.fillStyle='rgba(14,16,24,.92)';c.beginPath();c.roundRect(-w/2,-34,w,68,14);c.fill();c.strokeStyle='#d8b260';c.lineWidth=2.5;c.stroke();txt(c,s,0,2,{font:'800 40px Man',fill:'#ffe2a3'});c.restore();};
R7.scene=(c,u,tp)=>{R7.prep();const {E,cam}=R7.cam(u),hz=cam.P(E[0],0,RAI6.Z1+60000)[1];
  // небо: глубокий синий → лиловый → оранжевый у горизонта, солнце уже село слева
  c.fillStyle=lg(c,0,hz-1700,0,hz,[[0,'#0b1230'],[.5,'#2c2c5e'],[.82,'#9a4a62'],[1,'#ffa25e']]);c.fillRect(0,0,W,H);
  if(hz>0){c.save();c.globalCompositeOperation='screen';R7.glow(c,[180,hz,1e5],720,'rgba(255,150,80,.55)');c.restore();
    c.fillStyle='rgba(255,170,150,.35)';for(const [cx,cy,cw] of [[260,-260,520],[760,-380,380],[520,-520,600]]){c.beginPath();c.ellipse(cx,hz+cy,cw,16,0,0,TAU);c.fill();}
    c.fillStyle='#141a2a';c.beginPath();c.moveTo(0,hz+8);for(let x=0;x<=W;x+=24)c.lineTo(x,hz-16-12*Math.sin(x*.045)-9*Math.sin(x*.13+1));c.lineTo(W,hz+40);c.lineTo(0,hz+40);c.fill();}
  R7.ground(c,cam,E);
  c.save();c.globalCompositeOperation='multiply';const gy=Math.max(0,hz);c.fillStyle=lg(c,0,gy,0,H,[[0,'#8a6f8e'],[.35,'#535a86'],[1,'#3a4470']]);c.fillRect(0,gy,W,H-gy);c.restore();
  // свет на земле: фонари, бассейны
  c.save();c.globalCompositeOperation='screen';for(const [x,z] of R7.L)R7.pool(c,cam,x,z,520,'rgba(255,180,100,.42)');
  for(const v of R7.V.concat([R7.MV])){const pool=v.main?[v.x,v.z-1300,1700,520]:v.pool;const [px,pz,pw,pd]=pool,q=pj(cam,[[px-pw/2,0,pz-pd/2],[px+pw/2,0,pz-pd/2],[px+pw/2,0,pz+pd/2],[px-pw/2,0,pz+pd/2]]);if(!q)continue;
    PP(c,q);c.fillStyle='rgba(40,200,255,.5)';c.fill();for(let j=0;j<3;j++){const zz=pz-pd/2+pd*((j/3+tp*.45+v.id*.13)%1),r=pj(cam,[[px-pw/2+30,0,zz],[px+pw/2-30,0,zz]]);if(!r)continue;c.strokeStyle='rgba(220,250,255,.6)';c.lineWidth=2;c.beginPath();c.moveTo(r[0][0],r[0][1]);c.lineTo(r[1][0],r[1][1]);c.stroke();}}
  c.restore();
  // машины: одна уезжает к арке (красные огни), одна навстречу (фары)
  const car1=[-1150,Math.min(15300,11400+4300*(u-1))],car2=[-1850,16500-6200*u];
  const items=[];R7.V.forEach(v=>items.push([v.z,()=>R7.villa(c,cam,v,u)]));items.push([R7.MV.z,()=>{R7.villa(c,cam,R7.MV,u);}]);
  R7.T.forEach(tr=>items.push([tr[1],()=>R7.tree(c,cam,tr,tp)]));R7.L.forEach(([x,z])=>items.push([z,()=>R7.lamp(c,cam,x,z)]));const ca=cl2((4200+E[1])/2600);if(ca>0)R7.C.forEach(([x,z])=>items.push([z,()=>{c.save();c.globalAlpha=ca;R7.cypress(c,cam,x,z,tp);c.restore();}]));
  items.push([car1[1],()=>R7.car(c,cam,car1[0],car1[1],1,'#262b36')]);items.push([car2[1],()=>R7.car(c,cam,car2[0],car2[1],-1,'#3a2a26')]);
  items.push([12500,()=>R7.arch(c,cam)]);items.push([15000,()=>R7.fountain(c,cam,-1500,15000,tp)]);
  items.filter(f=>f[0]>E[2]-9000).sort((a,b)=>b[0]-a[0]).forEach(f=>f[1]());
  c.save();c.globalCompositeOperation='screen';R7.V.forEach(v=>R7.villaLights(c,cam,v,u));R7.villaLights(c,cam,R7.MV,u);
  for(const [x,z] of R7.L){const q=cam.P(x,-1150,z);R7.glow(c,q,Math.min(260,1100*q[3]),'rgba(255,200,120,.55)');}
  R7.carLights(c,cam,car1[0],car1[1],1);R7.carLights(c,cam,car2[0],car2[1],-1);c.restore();
  // дымка у горизонта
  if(hz>0){c.fillStyle=lg(c,0,hz-30,0,hz+380,[[0,'rgba(190,120,140,.5)'],[1,'rgba(60,60,110,0)']]);c.fillRect(0,hz-30,W,410);}
  // птицы на фоне неба
  if(hz>300){const bk=c1cl((u-1.0)/1.1);if(bk>0&&bk<1)for(let i=0;i<5;i++){const bx=lp(1150,-80,bk)-i*46+(i%2)*26,by=hz-260-i*22+90*bk,fl=Math.sin(tp*20+i)*10;c.strokeStyle='#0c0e16';c.lineWidth=4;c.beginPath();c.moveTo(bx-20,by-fl);c.quadraticCurveTo(bx-9,by-5,bx,by);c.quadraticCurveTo(bx+9,by-5,bx+20,by-fl);c.stroke();}}
  if(R7.tag1)R7.tag(c,cam,R7.tag1,1.12,u,2400000);R7.tag(c,cam,R7.MV,1.72,u,3100000);
  return {cam,E};};
if(Q.get('std2')!=='0'&&!Q.get('std0')){DV.sc[12]=(c,u,S,tp)=>R7.scene(c,u,tp);DV.post[12]={bloom:.42,vig:.62};}

/* ---------- К14 · ночная Тверская: с тротуара, улица уходит влево, мокрый асфальт, свет вблизи размыт; поворот на вход клуба ---------- */
const BOK=[[60,1560,230,'#ffb35c',.6],[1030,1760,260,'#ff5fa8',.9],[1060,1180,150,'#ffd7a0',1.1],[20,920,190,'#ff7a3a',.7]];
const bokeh14=(c,u,b)=>{c.save();c.globalCompositeOperation='screen';BOK.forEach(([x,y,r,col,par],i)=>{const xx=x-260*par*b+30*Math.sin(u*2+i),yy=y+18*Math.sin(u*1.7+i*2),a=.16+.05*Math.sin(u*3+i);
  c.fillStyle=rg(c,xx,yy,0,xx,yy,r,[[0,rgba(col,a)],[.45,rgba(col,a*.75)],[1,'rgba(0,0,0,0)']]);c.beginPath();c.arc(xx,yy,r,0,TAU);c.fill();});c.restore();};
const sc14=(c,u,S,tp)=>{const p0=pers3;pers3=()=>{};
  try{const a=sm2(cl2(u/1)),b=c1io(cl2((u-.38)/.62)),E=[lp(1380,180,b),lp(-150,-168,b),lp(-1100,1550,a)],DT=[1700,-660,2760],yB=Math.atan2(DT[0]-E[0],DT[2]-E[2]),pB=Math.atan2(DT[1]-E[1],Math.hypot(DT[0]-E[0],DT[2]-E[2])),
      yaw=lp(-.36,yB,b),pit=lp(-.045,pB,b),R=5000,T=[E[0]+Math.sin(yaw)*Math.cos(pit)*R,E[1]+Math.sin(pit)*R,E[2]+Math.cos(yaw)*Math.cos(pit)*R];
    P11.tver(c,tp,{E,T,f:lp(1000,1060,b),roll:lp(-.04,.01,b)});
    // туман низом: огни расплываются
    c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,820,0,1360,[[0,'rgba(0,0,0,0)'],[.5,'rgba(255,120,160,.10)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,820,W,540);c.restore();
    bokeh14(c,u,b);}
  finally{pers3=p0;}};
/* ---------- К10 · шеф (nightB), камера чуть наезжает, по столу и стене проходит свет фар из окна ---------- */
const sc10n=(c,u,S,tp)=>{const x=DV.buf(5);DV.ch1(x,'boss',5.4+u);const z=1+.04*sm2(cl2(u/1.2));c.save();c.translate(540,880);c.scale(z,z);c.translate(-540,-880);c.drawImage(x.canvas,0,0);c.restore();
  const k=cl2((u-.1)/1.0),sx=lp(-500,1500,k);c.save();c.globalCompositeOperation='screen';c.translate(sx,0);c.rotate(-.35);
  c.fillStyle=lg(c,-180,0,180,0,[[0,'rgba(0,0,0,0)'],[.5,'rgba(255,214,160,.13)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-180,-200,360,2600);c.restore();};
/* ---------- К15 · Миша в VIP (nightB), камера чуть наезжает ---------- */
const sc15n=(c,u,S,tp)=>{const x=DV.buf(5);DV.ch1(x,'misha',12.2+u);const z=1+.035*sm2(cl2(u/.8));c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);c.drawImage(x.canvas,0,0);c.restore();};
if(Q.get('std2')!=='0'&&!Q.get('std0')){DV.sc[14]=sc14;DV.post[14]={bloom:.35,vig:.62};DV.tr[15]=['dive',[560,1180]];
  if(Q.get('k10')!=='front'&&Q.get('k10')!=='prof'){DV.sc[10]=sc10n;DV.post[10]={bloom:.25,vig:.6};delete DV.sy[10];}
  DV.sc[15]=sc15n;delete DV.post[15];delete DV.sy[15];}
}
