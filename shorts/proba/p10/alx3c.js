"use strict";
/* «Александр» v3 — переделка по разбору 02.12 («пластик и мыло, три стиля, жёлтые миньоны, надувной слон, глянцевая лошадка»).
   Один язык на всё: плоские цвета, мягкий тон без глянца, резкие края, тёмный силуэт против неба, грани у коня.
   Здесь: перс в рост векторно (высокий, капюшон-тиара, лицо с бородой), конь гранями (low-poly) на том же скелете,
   всадник с маленькой головой и наклоном вперёд, слон тяжелее: ноги-конусы с коленом, маленькая башня. */

/* ---------- плоская заливка с мягким тоном (без глянца и яркой кромки) ---------- */
function fl(c,p,col,o={}){shp(c,p,col,Object.assign({d:.32,h:.06,v:.18,i:.18,ib:10,id:5,r:.12,rd:2,rb:2.5},o));}

/* ---------- перс в рост: h — рост в пикселях, (x,y) — точка между ступнями ---------- */
const PRC={tun:['#6a3ab8','#5a34a8','#7a3a9a','#4a3aa0','#6e2e8e','#5e40b0'],leg:['#e07a2a','#7a40b0','#d86a26','#e8902e','#8a48b8','#d07428'],
  hood:['#e9c46a','#e2b85a','#f0cc72','#ddb050'],sk:['#c88a5c','#b97c50','#d29468']};
function persF(c,x,y,h,t,o={}){const v=o.v||0,u=h/100,tun=(o.pal||PRC).tun[v%6],leg=(o.pal||PRC).leg[(v+2)%6],hood=PRC.hood[v%4],sk=PRC.sk[v%3],sw=Math.sin(t*1.5+v)*.6;
  c.save();c.translate(x,y);c.scale(u,u);
  // копьё: древко за телом, рука держит
  const sa=(o.sa??0)+Math.sin(t*1.1+v*2)*.012,hx=10,hy=-60,top=[hx+Math.sin(sa)*92,hy-Math.cos(sa)*92],bot=[hx-Math.sin(sa)*58,hy+Math.cos(sa)*58];
  c.strokeStyle='#3a2216';c.lineWidth=2.2;c.lineCap='round';c.beginPath();c.moveTo(bot[0],bot[1]);c.lineTo(top[0],top[1]);c.stroke();
  c.fillStyle='#dfe6f2';c.beginPath();c.moveTo(top[0]+Math.sin(sa)*9,top[1]-Math.cos(sa)*9);c.lineTo(top[0]+2.2,top[1]);c.lineTo(top[0]-2.2,top[1]);c.closePath();c.fill();
  if(o.pen){const px=top[0]-Math.sin(sa)*4,py=top[1]+Math.cos(sa)*4,w=Math.sin(t*5+v)*1.5;c.fillStyle='#6a2aa8';c.beginPath();c.moveTo(px,py);c.lineTo(px-17,py+3+w);c.lineTo(px,py+9);c.closePath();c.fill();}
  // ноги в штанах, обувь
  fl(c,pR(-11,-47,9.5,45,3),leg,{});fl(c,pR(1.5,-47,9.5,45,3),mixh(leg,'#000000',.12),{});
  c.fillStyle='#2a1610';c.fillRect(-12,-3.5,11,3.5);c.fillRect(1,-3.5,11,3.5);
  // туника до колен, пояс, золотая полоса
  fl(c,pP([[-12,-80],[12,-80],[14,-44],[-14,-44]]),tun,{});
  c.fillStyle=hood;c.fillRect(-13,-60,26,3.2);c.fillRect(-3,-57,6,13);
  // руки
  fl(c,pL([[-11,-77],[-14,-64],[-13,-54]],[5.5,5,4.6],.6),tun,{});fl(c,pL([[11,-77],[13,-68],[hx,hy]],[5.5,5,4.6],.6),tun,{});
  c.fillStyle=sk;c.beginPath();c.arc(hx,hy,2.6,0,TAU);c.fill();c.beginPath();c.arc(-13,-53,2.4,0,TAU);c.fill();
  // щит — не у всех
  if(o.shield){fl(c,pE(-9,-58,11.5,11.5),'#d6a640',{});c.strokeStyle='rgba(90,50,14,.8)';c.lineWidth=1.6;c.beginPath();c.arc(-9,-58,9.5,0,TAU);c.stroke();c.fillStyle='#b8862e';c.beginPath();c.arc(-9,-58,2.6,0,TAU);c.fill();}
  // голова: лицо, борода, рот; капюшон-тиара спадает на шею
  fl(c,pS([[-7,-97],[-9,-91],[-10,-84],[-7,-80],[-3,-86],[-4,-93]],.8),mixh(hood,'#000000',.12),{});
  fl(c,pE(.5,-90,5.4,6.6),sk,{});
  c.fillStyle='#1c100a';c.beginPath();c.moveTo(-4.9,-89);c.quadraticCurveTo(-5.4,-82,.5,-81.5);c.quadraticCurveTo(6.4,-82,5.9,-89);c.quadraticCurveTo(.5,-86,-4.9,-89);c.fill();
  c.fillStyle='#4a160e';c.fillRect(-1.6,-87.5,3.2,1.4);c.fillStyle='#120a08';c.fillRect(-3,-92.2,1.4,1);c.fillRect(1.6,-92.2,1.4,1);
  fl(c,pS([[-6.5,-93],[-5,-98.5],[1,-100.5],[6.5,-98],[7,-93.5],[.5,-95]],.8),hood,{});
  c.restore();}

/* ---------- конь гранями: тот же скелет hRig, контур — многоугольники, тон — плоские грани ---------- */
function hNeckF(R){const [vx,vy]=R.nv,nx=vy,ny=-vx,nb=R.nb,pl=R.poll;
  return pP([[nb[0]+nx*19,nb[1]+ny*19],[nb[0]+vx*22+nx*16,nb[1]+vy*22+ny*16],[pl[0]+nx*8.5,pl[1]+ny*8.5],[pl[0]-nx*7,pl[1]-ny*7],[nb[0]+vx*18-nx*14,nb[1]+vy*18-ny*14],[nb[0]-nx*19,nb[1]-ny*19]]);}
function hHeadF(R){const H=R.H;return pP([[-3,-7.5],[6,-10.5],[30,-8.5],[42,-5],[45.5,1.5],[42,6.8],[33,7.2],[20,10.5],[9,14.5],[0,12.5],[-4,4]].map(p=>H(p[0],p[1])));}
function hManeF(R,t){const [vx,vy]=R.nv,nx=vy,ny=-vx,nb=R.nb,pl=R.poll,out=[];const n=6;
  for(let i=0;i<n;i++){const u0=i/n,u1=(i+1)/n,a=[lp(nb[0],pl[0],u0)+nx*(17-8*u0),lp(nb[1],pl[1],u0)+ny*(17-8*u0)],b=[lp(nb[0],pl[0],u1)+nx*(17-8*u1),lp(nb[1],pl[1],u1)+ny*(17-8*u1)];
    const sw=Math.sin(t*4+i*1.3)*2.2,tip=[lp(a[0],b[0],.2)+nx*(13+sw)-vx*9,lp(a[1],b[1],.2)+ny*(13+sw)-vy*9];out.push(pP([a,tip,b,[lp(a[0],b[0],.5)-nx*5,lp(a[1],b[1],.5)-ny*5]]));}
  return out;}
function hLegF(L,front){const [a,b,k,f,pa]=L,ws=front?[15,8,6,7,5]:[19,9,6,7,5],pts=[a,b,[lp(b[0],k[0],.5),lp(b[1],k[1],.5)],k,f];
  const n=pts.length,Lp=[],Rp=[];for(let i=0;i<n;i++){const p0=pts[Math.max(0,i-1)],p1=pts[Math.min(n-1,i+1)],[dx,dy]=nrm(p1[0]-p0[0],p1[1]-p0[1]),w=ws[i]/2;Lp.push([pts[i][0]-dy*w,pts[i][1]+dx*w]);Rp.push([pts[i][0]+dy*w,pts[i][1]-dx*w]);}
  const hv=[Math.sin(pa),Math.cos(pa)],pv=[hv[1],-hv[0]],hb=[f[0]+hv[0]*6.5,f[1]+hv[1]*6.5];
  const hoof=pP([[f[0]+pv[0]*3.2,f[1]+pv[1]*3.2],[hb[0]+pv[0]*4.4,hb[1]+pv[1]*4.4],[hb[0]-pv[0]*4.4,hb[1]-pv[1]*4.4],[f[0]-pv[0]*3.2,f[1]-pv[1]*3.2]]);
  return [pP([...Lp,...Rp.reverse()]),hoof];}
function horseF(c,P,x,y,s,dir,t,o={}){const R=hRig(P),col=o.col||'#16121a',far=mixh(col,'#000000',.35),fa=o.fa||'#ffffff',fk=o.fk??1;
  c.save();c.translate(x,y);c.scale(dir*s,s);
  for(const k of ['FR','HR']){const [lp1,hp]=hLegF(R[k],k[0]==='F');c.fillStyle=far;c.fill(lp1);c.fillStyle='#08060a';c.fill(hp);}
  c.fillStyle=col;c.fill(hTail(R,t,o.tph||0));
  const body=pP(R.body),neck=hNeckF(R),head=hHeadF(R);c.fill(body);c.fill(neck);c.fill(head);for(const e of hEars(R))c.fill(e);
  for(const k of ['HL','FL']){const [lp1,hp]=hLegF(R[k],k[0]==='F');c.fillStyle=col;c.fill(lp1);c.fillStyle='#08060a';c.fill(hp);}
  // грани: плоские плоскости светлее/темнее — как у них
  const F=(q,a,cc)=>{c.fillStyle=rgba(cc||fa,a*fk);c.fill(pP(q.map(R.T)));};
  F([[52,-4],[34,-30],[28,10],[47,12]],.1);F([[26,-43],[40,-41],[34,-30],[12,-10]],.07);F([[-34,-41],[-50,-30],[-54,-10],[-30,-12]],.09);
  F([[6,-36],[-14,-37],[-30,-12],[-10,6]],.04);F([[-16,17],[6,21],[30,19],[20,6]],.18,'#000000');
  const [vx,vy]=R.nv,nx=vy,ny=-vx,nb=R.nb,pl=R.poll;c.fillStyle=rgba(fa,.09*fk);c.fill(pP([[nb[0]-nx*19,nb[1]-ny*19],[nb[0]+vx*18-nx*14,nb[1]+vy*18-ny*14],[pl[0]-nx*7,pl[1]-ny*7],[lp(nb[0],pl[0],.5),lp(nb[1],pl[1],.5)]]));
  c.fillStyle=rgba(fa,.08*fk);c.fill(pP([[-3,-7.5],[6,-10.5],[30,-8.5],[20,2],[4,4]].map(p=>R.H(p[0],p[1]))));
  c.fillStyle=mixh(col,'#000000',.2);for(const m of hManeF(R,t))c.fill(m);
  // глаз — белый с чёрным зрачком, ноздря, уздечка
  const E=R.H(10.5,-3.8);c.fillStyle='#f4f0ea';c.beginPath();c.ellipse(E[0],E[1],3.4,2.4,R.ha,0,TAU);c.fill();c.fillStyle='#0a0808';c.beginPath();c.arc(E[0]+R.hx[0]*1.1,E[1]+R.hx[1]*1.1,1.6,0,TAU);c.fill();
  const N=R.H(41,0);c.fillStyle='rgba(90,80,90,.9)';c.beginPath();c.ellipse(N[0],N[1],2.3,1.3,R.ha,0,TAU);c.fill();
  if(o.bridle!==0){c.strokeStyle=o.br||'#d8262c';c.lineWidth=1.7;c.lineCap='round';const a=R.H(4,-10),b=R.H(4,13),m=R.H(35,-7),n=R.H(35,7),e1=R.H(4,1.5),e2=R.H(35,0);
    c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.moveTo(m[0],m[1]);c.lineTo(n[0],n[1]);c.moveTo(e1[0],e1[1]);c.lineTo(e2[0],e2[1]);c.stroke();}
  if(o.blanket){const a=R.T([-8,-38]),b=R.T([13,-40]),cc2=R.T([12,-16]),d=R.T([-9,-14]);c.fillStyle=o.blanket;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(cc2[0],cc2[1]);c.lineTo(d[0],d[1]);c.closePath();c.fill();
    c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=1.8;for(let i=0;i<5;i++){const u=.15+i*.17,p0=[lp(d[0],cc2[0],u),lp(d[1],cc2[1],u)],p1=[lp(a[0],b[0],u),lp(a[1],b[1],u)];c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(lp(p0[0],p1[0],.4),lp(p0[1],p1[1],.4));c.stroke();}}
  c.restore();
  return R;}

/* ---------- всадник: маленькая голова, наклон вперёд, плащ назад ---------- */
function riderF(c,R,x,y,s,dir,t,o={}){const sd=R.saddle,pt=R.pitch*.5,lean=o.lean??.28;c.save();c.translate(x,y);c.scale(dir*s,s);c.translate(sd[0],sd[1]);c.rotate(pt);
  const w=Math.sin(t*6+(o.ph||0)),wind=o.wind??1;
  // плащ — большой, назад и вниз за корпус коня
  fl(c,pP([[-2,-38],[6,-32],[2,-14],[-20-6*wind,8+w*3],[-50-16*wind,22+w*5],[-70-22*wind,12+w*7],[-52-14*wind,-12+w*4],[-20,-32]]),'#b81e2a',{d:.4,i:.25,ib:4,id:2,rd:1.2,rb:1.4});
  // бедро и голень вдоль бока
  fl(c,pL([[0,-2],[13,6],[11,25]],[9.5,7,5.5],.5),'#d6a06c',{ib:3,id:1.5,rd:1,rb:1});c.strokeStyle='rgba(80,40,20,.85)';c.lineWidth=1.1;c.beginPath();c.moveTo(7.5,20);c.lineTo(13,22);c.moveTo(7.5,23.5);c.lineTo(13,25);c.stroke();
  // юбка-птеруги
  fl(c,pP([[-8,-7],[9,-7],[12,5],[-10,5]]),'#c8282e',{ib:3,id:1.5,rd:1,rb:1});c.fillStyle='rgba(255,255,255,.9)';for(let i=0;i<4;i++)c.fillRect(-7+i*5,-5.5,1.8,9.5);
  if(o.sword!==0)swordA(c,-4,-3,2.5,.12,{L:150});
  // корпус с наклоном вперёд
  c.save();c.rotate(lean);
  fl(c,pR(-7,-36,15,31,6),'#f2ede4',{d:.35,ib:3,id:1.5,rd:1,rb:1});c.fillStyle='#e7b23e';c.beginPath();c.arc(1.5,-24,2.6,0,TAU);c.fill();c.strokeStyle='#e7b23e';c.lineWidth=1.5;c.beginPath();c.moveTo(-6,-13);c.lineTo(8,-19);c.stroke();
  // голова: профиль, светлые волосы, гребень и перья
  const hx=1,hy=-43;
  for(const [dx,a] of [[-6,-1.0],[-2,-1.25]]){c.save();c.translate(hx+dx,hy-6);c.rotate(a+w*.05*wind);fl(c,pE(0,-7.5,2.8,8.5),'#f6f2ee',{d:.3,ib:2,id:1,rd:.8,rb:.8});c.restore();}
  c.save();c.translate(hx-1,hy-7);c.rotate(-.25);c.strokeStyle='#d8262c';c.lineWidth=3;c.lineCap='round';c.beginPath();c.arc(0,0,7,-2.8,-.9);c.stroke();c.restore();
  fl(c,pP([[hx-5,hy-5],[hx+3,hy-7],[hx+6,hy-3],[hx+8.5,hy+1],[hx+6,hy+2],[hx+6.5,hy+4.5],[hx+3,hy+6.5],[hx-3,hy+5.5],[hx-5.5,hy+1]]),'#e2a878',{d:.35,ib:2,id:1,rd:.8,rb:.8});
  c.fillStyle='#e9bc44';c.beginPath();c.moveTo(hx-6,hy+2);c.lineTo(hx-6,hy-6);c.lineTo(hx+1,hy-8);c.lineTo(hx+6,hy-6);c.lineTo(hx+5,hy-4);c.lineTo(hx-1,hy-4);c.lineTo(hx-2,hy+3);c.closePath();c.fill();
  c.fillStyle='#24120c';c.fillRect(hx+2.6,hy-1.6,2.2,1);
  // руки к поводьям
  fl(c,pL([[3,-31],[12,-23],[22,-25]],[5.5,5,4.4],.6),'#d6a06c',{ib:2,id:1,rd:.8,rb:.8});
  c.restore();c.restore();
  const a=pt+lean,ca=Math.cos(a),sa=Math.sin(a),cp=Math.cos(pt),sp=Math.sin(pt);
  return [x+dir*s*(sd[0]+22*ca+25*sa),y+s*(sd[1]+22*sa-25*ca)];}

/* ---------- слон тяжелее: ноги-конусы с коленом и широкой стопой, длинный хобот, маленькая башня ---------- */
function elephantF(c,x,y,s,t,ph,o={}){const col=o.col||'#6a76a4',far=mixh(col,'#1a1a30',.32);
  const L=(i)=>{const p=((ph+[0,.25,.5,.75][i])%1+1)%1,lift=p<.3?Math.sin(p/.3*Math.PI):0,sw=p<.3?lp(-1,1,p/.3):lp(1,-1,(p-.3)/.7);return [sw*14,lift*16];};
  const bob=Math.sin(ph*TAU*2)*3,trunk=Math.sin(t*1.2)*.1,ear=Math.sin(t*2)*.05;
  const UP=110,leg=(lx,dx,dl,b)=>pS([[lx-52+dx*.2,-300],[lx+50+dx*.2,-300],[lx+47+dx*.5,-200],[lx+40+dx*.8,-120],[lx+36+dx,-50-dl-b],[lx+45+dx*1.1,-4-dl-b],[lx-43+dx*1.1,-4-dl-b],[lx-35+dx,-50-dl-b],[lx-40+dx*.8,-120],[lx-47+dx*.5,-200]],.6);
  gsh(c,x-10*s,y,360*s,52*s,.62);for(const lx of [-128,-62,96,158])gsh(c,x+lx*s,y,66*s,15*s,.55);
  c.save();c.translate(x,y);c.scale(s,s);
  for(const [i,lx] of [[1,-64],[3,96]]){const [dx,dl]=L(i);fl(c,leg(lx,dx,dl,0),far,{d:.3});}
  c.save();c.translate(0,bob-UP);
  c.strokeStyle=mixh(col,'#000000',.25);c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(226,-215);c.quadraticCurveTo(246+Math.sin(t*2)*8,-160,238+Math.sin(t*2)*12,-104);c.stroke();
  fl(c,pS([[-130,-308],[-30,-356],[80,-362],[170,-338],[232,-282],[250,-190],[232,-108],[170,-66],[40,-56],[-80,-66],[-152,-108],[-182,-200],[-170,-268]],1),col,{d:.34,v:.28,vk:.3,i:.22,ib:30,id:14});
  const HG=g2=>{g2.translate(-150,-232);g2.scale(1.2,1.2);g2.translate(150,232);};c.save();HG(c);
  fl(c,pS([[-150,-332],[-208,-350],[-268,-328],[-300,-268],[-304,-196],[-280,-148],[-232,-132],[-174,-146],[-142,-212]],1),col,{d:.3,v:.2,i:.2,ib:20,id:10});
  const tp=[[-282,-206],[-314+trunk*15,-128],[-322+trunk*35,-36],[-316+trunk*60,44],[-298+trunk*80,94],[-278+trunk*88,98]];fl(c,pL(tp,[74,58,47,38,30,26],.8),col,{d:.32,v:.15,i:.2,ib:14,id:7});
  for(let i=0;i<5;i++){const p=tp[1+Math.min(3,i)];c.strokeStyle='rgba(30,30,60,.25)';c.lineWidth=3;c.beginPath();c.arc(p[0]+4,p[1]+6+i*4,18-i*2,-2.6,-.6);c.stroke();}
  c.restore();c.restore();
  for(const [i,lx] of [[0,-130],[2,158]]){const [dx,dl]=L(i);fl(c,leg(lx,dx,dl,bob),col,{d:.3,v:.25,i:.2,ib:12,id:6});c.fillStyle='rgba(236,230,222,.92)';for(let k=0;k<3;k++){c.beginPath();c.ellipse(lx-24+k*24+dx*1.1,-12-dl-bob,9,6.5,0,0,TAU);c.fill();}}
  c.save();c.translate(0,bob-UP);
  c.save();HG(c);c.translate(-156,-256);c.scale(1+ear,1);fl(c,pS([[-30,-62],[36,-70],[80,-26],[82,64],[52,134],[4,144],[-28,94],[-36,10]],1),mixh(col,'#1a1a3a',.3),{d:.3,i:.25,ib:12,id:6});c.restore();
  c.save();HG(c);fl(c,pS([[-268,-124],[-312,-110],[-370,-116],[-404,-140],[-376,-128],[-316,-96],[-262,-100]],.8),'#f3ead6',{d:.3,i:.2,ib:5,id:3});
  c.fillStyle='#120c16';c.beginPath();c.ellipse(-238,-262,7,7.5,0,0,TAU);c.fill();c.strokeStyle='rgba(20,10,30,.4)';c.lineWidth=3;c.beginPath();c.arc(-238,-262,13,-2.6,-.6);c.stroke();
  fl(c,pP([[-276,-312],[-202,-328],[-196,-294],[-272,-280]]),'#e3b040',{d:.3,i:.2,ib:5,id:3});c.fillStyle='#c22a2a';c.beginPath();c.arc(-236,-303,9,0,TAU);c.fill();c.restore();
  // попона с узором
  fl(c,pR(-36,-366,206,158,8),'#b11f26',{d:.35,v:.3,i:.25,ib:14,id:7});c.strokeStyle='#e6b244';c.lineWidth=7;c.strokeRect(-25,-355,184,136);
  c.strokeStyle='rgba(230,178,68,.7)';c.lineWidth=3;c.strokeRect(-13,-343,160,112);c.fillStyle='#e6b244';for(let i=0;i<8;i++){const xx=-36+i*25.75;c.beginPath();c.moveTo(xx,-210);c.lineTo(xx+25.75,-210);c.lineTo(xx+12.9,-186);c.closePath();c.fill();}
  // маленькая башня с двумя воинами в рост
  const tw=118,tx0=-6;for(const [wx,tc] of [[tx0+30,'#2a6ab0'],[tx0+86,'#6a3aa8']]){const sp=Math.sin(t*1.2+wx)*.04;
    c.strokeStyle='#3a2216';c.lineWidth=3.2;c.beginPath();c.moveTo(wx+8,-382);c.lineTo(wx-34+sp*60,-520);c.stroke();c.fillStyle='#e8eef8';c.beginPath();c.moveTo(wx-34+sp*60,-520);c.lineTo(wx-31+sp*60,-506);c.lineTo(wx-39+sp*60,-509);c.closePath();c.fill();
    fl(c,pR(wx-11,-470,22,58,5),tc,{});fl(c,pE(wx,-482,9,10),'#c58a60',{});c.fillStyle='#1c120c';c.beginPath();c.ellipse(wx+1.5,-475,8.5,6,0,0,TAU);c.fill();
    fl(c,pS([[wx-10,-488],[wx-8,-500],[wx,-504],[wx+8,-500],[wx+10,-488]],.8),'#e8c04a',{});fl(c,pL([[wx+6,-462],[wx+14,-450],[wx+9,-440]],[6,5.5,5],.6),'#c58a60',{});}
  fl(c,pR(tx0,-436,tw,70,4),'#7a4a2a',{d:.3,i:.2,ib:8,id:4,fx:g=>{g.strokeStyle='rgba(40,20,10,.55)';g.lineWidth=3;for(let i=1;i<4;i++){g.beginPath();g.moveTo(tx0,-436+i*17.5);g.lineTo(tx0+tw,-436+i*17.5);g.stroke();}}});
  for(const xx of [tx0,tx0+tw-20])fl(c,pR(xx,-452,20,18,2),'#6a3e22',{});
  c.restore();c.restore();}
