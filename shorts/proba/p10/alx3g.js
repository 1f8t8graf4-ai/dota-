"use strict";
/* «Александр» v3 — боевой слон заново (02.12): тёмная морщинистая кожа, бронзовый налобник с шипом, злой глаз под тяжёлой бровью,
   бивни с железными наконечниками, чешуйчатая попона, башня со щитами и копьями (без нарисованных «человечков»). Смотрит влево. */
COS.persD={skin:'#c58a60',tun:'#5a2a8a',hair:'#1c120c',beard:'#1c120c',helm:'crest',helmC:'#e8c04a',plume:'#e8c04a',beltC:'#e8c04a',tunL:30};
function elephantW(c,x,y,s,t,ph,o={}){const col=o.col||'#59534c',far=mixh(col,'#140f12',.4),dk=mixh(col,'#0c080a',.55),br='#a8782a',brL='#deb052',red='#86181e';
  const L=i=>{const p=((ph+[0,.25,.5,.75][i])%1+1)%1,lift=p<.3?Math.sin(p/.3*Math.PI):0,sw=p<.3?lp(-1,1,p/.3):lp(1,-1,(p-.3)/.7);return [sw*16,lift*18];};
  const bob=Math.sin(ph*TAU*2)*3,tr=Math.sin(t*1.3),ear=Math.sin(t*2)*.06,low=!!o.low;
  const leg=(lx,dx,dl,b)=>pS([[lx-58+dx*.15,-300],[lx+56+dx*.15,-300],[lx+54+dx*.45,-205],[lx+46+dx*.75,-120],[lx+46+dx,-46-dl-b],[lx+56+dx*1.1,-6-dl-b],[lx-52+dx*1.1,-6-dl-b],[lx-44+dx,-46-dl-b],[lx-48+dx*.75,-120],[lx-54+dx*.45,-205]],.55);
  gsh(c,x,y,390*s,56*s,.62);for(const lx of [-140,-70,110,172])gsh(c,x+lx*s,y,72*s,16*s,.5);
  c.save();c.translate(x,y);c.scale(s,s);
  for(const [i,lx] of [[1,-72],[3,112]]){const [dx,dl]=L(i);fl(c,leg(lx,dx,dl,0),far,{d:.3});}
  // ближние ноги: складки, бронзовые браслеты, ногти
  for(const [i,lx] of [[0,-142],[2,172]]){const [dx,dl]=L(i);fl(c,leg(lx,dx,dl,bob),col,{d:.32,v:.25,i:.2,ib:12,id:6,fx:g=>{g.strokeStyle=rgba(dk,.32);g.lineWidth=3.5;for(let k=0;k<5;k++){const yy=-262+k*38;g.beginPath();g.moveTo(lx-42+dx*.6,yy);g.quadraticCurveTo(lx+dx*.6,yy+9,lx+42+dx*.6,yy);g.stroke();}}});
    fl(c,pR(lx-50+dx*1.05,-78-dl-bob,104,24,8),br,{d:.3});c.fillStyle='rgba(255,230,170,.5)';c.fillRect(lx-46+dx*1.05,-74-dl-bob,96,4);
    c.fillStyle='rgba(232,224,210,.92)';for(let k=0;k<3;k++){c.beginPath();c.ellipse(lx-26+k*26+dx*1.1,-13-dl-bob,10,7,0,0,TAU);c.fill();}}
  c.save();c.translate(0,bob-110);
  // хвост
  const tw=Math.sin(t*2);c.strokeStyle=dk;c.lineWidth=8;c.lineCap='round';c.beginPath();c.moveTo(250,-232);c.quadraticCurveTo(274+tw*8,-170,264+tw*12,-112);c.stroke();fl(c,pE(264+tw*12,-102,9,17),dk,{});
  // тело
  fl(c,pS([[-150,-318],[-60,-372],[60,-382],[170,-362],[240,-312],[266,-232],[252,-160],[190,-116],[60,-102],[-70,-110],[-150,-146],[-188,-232]],1),col,{d:.36,v:.3,vk:.3,i:.24,ib:30,id:14,fx:g=>{
    g.strokeStyle=rgba(dk,.3);g.lineWidth=4;g.lineCap='round';for(let i=0;i<6;i++){const xx=186+i*11;g.beginPath();g.moveTo(xx,-300+i*8);g.quadraticCurveTo(xx+14,-220,xx+4,-140);g.stroke();}
    for(let i=0;i<5;i++){g.beginPath();g.moveTo(-90+i*60,-120);g.quadraticCurveTo(-70+i*60,-110,-50+i*60,-118);g.stroke();}}});
  // попона: пурпурно-красная, бронзовая чешуя, золотая кайма и бахрома
  fl(c,pS([[-128,-340],[-40,-378],[80,-388],[182,-368],[228,-320],[234,-204],[216,-152],[-118,-152],[-150,-212],[-150,-292]],.9),red,{d:.38,v:.3,i:.25,ib:14,id:7,fx:g=>{
    if(low)return;for(let r=0;r<6;r++)for(let i=0;i<15;i++){const xx=-124+i*25+(r%2)*12.5,yy=-336+r*29;g.fillStyle=r%2?rgba(br,.9):rgba(brL,.9);g.beginPath();g.arc(xx,yy,11.5,0,Math.PI);g.fill();g.strokeStyle='rgba(60,30,10,.6)';g.lineWidth=2;g.beginPath();g.arc(xx,yy,11.5,0,Math.PI);g.stroke();}}});
  c.fillStyle=brL;c.fillRect(-150,-164,386,14);for(let i=0;i<16;i++){const xx=-142+i*23.6,sw=Math.sin(t*3+i)*3;c.beginPath();c.moveTo(xx,-151);c.lineTo(xx+6+sw,-122);c.lineTo(xx+12,-151);c.closePath();c.fill();}
  // башня: дощатый короб, бронзовая окантовка, щиты по борту, копья и знамя
  if(!o.noTower){const tx=-46,tw2=196,ty=-472,th=86;
    for(const [sx2,a] of [[-14,-.32],[34,-.18],[86,.06],[128,.22]]){c.strokeStyle='#3a2216';c.lineWidth=5;c.beginPath();c.moveTo(tx+sx2+20,ty+20);c.lineTo(tx+sx2+20+Math.sin(a)*190,ty+20-Math.cos(a)*190);c.stroke();
      const ex=tx+sx2+20+Math.sin(a)*190,ey=ty+20-Math.cos(a)*190;c.fillStyle='#dfe6f0';c.beginPath();c.moveTo(ex+Math.sin(a)*26,ey-Math.cos(a)*26);c.lineTo(ex-7*Math.cos(a),ey-7*Math.sin(a));c.lineTo(ex+7*Math.cos(a),ey+7*Math.sin(a));c.closePath();c.fill();}
    c.strokeStyle='#3a2216';c.lineWidth=6;c.beginPath();c.moveTo(tx+tw2-10,ty+th);c.lineTo(tx+tw2-10,ty-230);c.stroke();flag3(c,tx+tw2-10,ty-230,96,64,t,'#9a1c22',{ph:2,pole:0,star:'#e8c04a'});
    fl(c,pR(tx,ty,tw2,th,5),'#6a4024',{d:.32,i:.2,ib:8,id:4,fx:g=>{g.strokeStyle='rgba(30,14,6,.55)';g.lineWidth=3;for(let i=1;i<4;i++){g.beginPath();g.moveTo(tx,ty+i*th/4);g.lineTo(tx+tw2,ty+i*th/4);g.stroke();}}});
    c.fillStyle=brL;c.fillRect(tx-4,ty-6,tw2+8,10);c.fillRect(tx-4,ty+th-6,tw2+8,10);
    for(const [sx2,sc] of [[26,'#9a1c22'],[98,'#2a3a7a'],[170,'#9a1c22']]){fl(c,pE(tx+sx2,ty+th*.52,30,30),brL,{d:.35});fl(c,pE(tx+sx2,ty+th*.52,20,20),sc,{d:.3});c.fillStyle=brL;c.beginPath();c.arc(tx+sx2,ty+th*.52,6,0,TAU);c.fill();}}
  // броня на шее — бронзовые пояса
  for(let i=0;i<3;i++)fl(c,pS([[-146-i*16,-334+i*5],[-124-i*16,-340+i*5],[-132-i*16,-168],[-156-i*16,-174]],.6),i%2?br:brL,{d:.3});
  c.restore();
  // голова
  c.save();c.translate(0,bob-110);
  fl(c,pS([[-128,-332],[-168,-392],[-232,-408],[-292,-384],[-326,-322],[-336,-250],[-320,-190],[-290,-160],[-246,-150],[-192,-168],[-148,-214]],1),col,{d:.32,v:.22,i:.22,ib:20,id:10,fx:g=>{
    g.strokeStyle=rgba(dk,.32);g.lineWidth=3.5;g.lineCap='round';for(let k=0;k<4;k++){g.beginPath();g.moveTo(-226+k*7,-262+k*10);g.lineTo(-200+k*7,-258+k*12);g.stroke();}}});
  // рот приоткрыт
  fl(c,pP([[-300,-172],[-262,-154],[-244,-140],[-280,-144]]),'#2a1014',{d:0,i:0,r:0});c.fillStyle='#8a3a40';c.beginPath();c.moveTo(-282,-146);c.quadraticCurveTo(-262,-138,-246,-142);c.lineTo(-262,-150);c.closePath();c.fill();
  // хобот: висит и закручивается кончиком вперёд, морщины поперёк
  const sw=tr*10,tp=[[-302,-204],[-334,-140],[-348,-70],[-352,-12],[-362+sw*.3,38],[-390+sw*.7,60],[-418+sw,50],[-426+sw,22]];fl(c,pL(tp,[78,64,54,46,40,34,30,26],.8),col,{d:.32,v:.15,i:.2,ib:14,id:7});
  for(let i=0;i<9;i++){const u=1+i*.6,j=Math.min(tp.length-2,Math.floor(u)),f=u-j,px=lp(tp[j][0],tp[j+1][0],f),py=lp(tp[j][1],tp[j+1][1],f);c.strokeStyle=rgba(dk,.32);c.lineWidth=3;c.beginPath();c.arc(px+6,py,20-i*1.2,-2.7,-.5);c.stroke();}
  // бивни с железными наконечниками
  fl(c,pL([[-296,-178],[-336,-142],[-384,-130],[-426,-146],[-452,-180]],[28,24,19,14,10],.75),'#efe6d0',{d:.3,i:.2,ib:5,id:3});fl(c,pR(-400,-146,14,26,3),br,{d:.3});
  fl(c,pP([[-442,-170],[-470,-214],[-458,-176],[-452,-160]]),'#b8c2d0',{d:.25});fl(c,pP([[-438,-174],[-456,-190],[-452,-164]]),br,{d:.3});
  c.save();c.translate(-150,-232);c.scale(1+ear,1);c.translate(150,232);fl(c,pS([[-202,-334],[-140,-350],[-96,-304],[-90,-222],[-112,-158],[-156,-146],[-196,-188],[-210,-262]],1),mixh(col,'#1a1a2a',.22),{d:.3,i:.25,ib:12,id:6,fx:g=>{g.strokeStyle=rgba(dk,.3);g.lineWidth=3;for(let k=0;k<3;k++){g.beginPath();g.moveTo(-190+k*14,-310+k*10);g.quadraticCurveTo(-140+k*10,-250,-170+k*6,-180+k*6);g.stroke();}}});c.restore();
  // глаз: маленький, янтарный, под тяжёлой нависшей бровью — злой
  c.save();c.translate(-262,-288);c.strokeStyle=rgba(dk,.5);c.lineWidth=3;for(const k of [0,1,2]){c.beginPath();c.arc(8,4,22+k*7,-.6,1.2);c.stroke();}
  c.fillStyle='#e8dcc0';c.beginPath();c.ellipse(0,0,13,8,-.15,0,TAU);c.fill();c.fillStyle='#b8341a';c.beginPath();c.arc(-3,1,7.5,0,TAU);c.fill();c.fillStyle='#e0961c';c.beginPath();c.arc(-3,1,5.6,0,TAU);c.fill();c.fillStyle='#120806';c.beginPath();c.arc(-3,1,3.2,0,TAU);c.fill();
  c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(-5,-1,1.6,0,TAU);c.fill();c.fillStyle=dk;c.beginPath();c.moveTo(26,-20);c.quadraticCurveTo(4,-18,-26,-2);c.lineTo(-24,6);c.quadraticCurveTo(2,-8,24,-8);c.closePath();c.fill();
  c.fillStyle=col;c.beginPath();c.moveTo(-24,0);c.quadraticCurveTo(0,-8,24,-12);c.lineTo(24,-26);c.lineTo(-26,-14);c.closePath();c.fill();c.restore();
  // бронзовый налобник по лбу и вниз по хоботу, заклёпки, шип, красный плюмаж
  if(!low){c.save();c.translate(-238,-404);c.rotate(-.35+Math.sin(t*2.2)*.05);fl(c,pE(0,-40,16,50),'#b81e2a',{d:.3});fl(c,pE(14,-34,12,40),'#d8262c',{d:.3});c.restore();}
  fl(c,pS([[-176,-394],[-232,-412],[-294,-388],[-328,-330],[-340,-262],[-328,-204],[-306,-204],[-306,-252],[-292,-320],[-262,-354],[-204,-370]],.7),br,{d:.32,h:.3,i:.25,ib:8,id:4,fx:g=>{g.strokeStyle='rgba(60,32,8,.55)';g.lineWidth=3;g.beginPath();g.moveTo(-196,-384);g.quadraticCurveTo(-286,-376,-318,-262);g.stroke();}});
  c.fillStyle=brL;for(const [rx,ry] of [[-210,-392],[-250,-398],[-286,-378],[-312,-338],[-324,-290],[-326,-244],[-318,-214]]){c.beginPath();c.arc(rx,ry,4.5,0,TAU);c.fill();}
  fl(c,pP([[-318,-350],[-378,-382],[-324,-326]]),'#c8d0dc',{d:.25});fl(c,pP([[-318,-350],[-338,-362],[-324,-326]]),br,{d:.3});
  c.restore();c.restore();}

/* ---------- македонский пехотинец со спины: белый линоторакс, бронзовый шлем с гребнем, поножи, сарисса ---------- */
// x,y — земля между ступнями; s — масштаб (рост ≈ 420·s)
function solBack(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);const sk=o.skin||'#c8905e',ph=o.ph||0,sw=Math.sin(t*1.6+ph)*2;
  // ноги с поножами
  for(const sx of [-1,1]){fl(c,pL([[sx*20,-196],[sx*24,-104],[sx*22,-12]],[34,28,24],.6),sk,{d:.36});fl(c,pL([[sx*24,-112],[sx*22,-14]],[30,26],.6),'#c8902e',{d:.32});fl(c,pR(sx*22-16,-16,32,16,6),'#5a3420',{d:.3});}
  // юбка-птеруги
  fl(c,pP([[-58,-246],[58,-246],[66,-186],[-66,-186]]),'#efe6d4',{d:.32,fx:g=>{g.fillStyle='rgba(120,80,60,.35)';for(let i=0;i<7;i++)g.fillRect(-58+i*18,-224,3,38);}});
  // руки
  fl(c,pL([[-62,-392],[-74,-318],[-70,-252]],[30,26,22],.6),sk,{d:.38});
  fl(c,pL([[62,-392],[80,-330],[66,-282]],[30,26,22],.6),sk,{d:.34});
  // корпус: линоторакс, наплечники, пояс
  fl(c,pP([[-64,-404],[64,-404],[58,-246],[-58,-246]]),'#f2ece0',{d:.34,fx:g=>{g.strokeStyle='rgba(120,90,60,.3)';g.lineWidth=3;g.beginPath();g.moveTo(0,-400);g.lineTo(0,-250);g.stroke();}});
  for(const sx of [-1,1])fl(c,pP([[sx*8,-410],[sx*66,-404],[sx*72,-366],[sx*20,-372]]),'#e6dcc8',{d:.3});
  fl(c,pR(-60,-264,120,16,4),o.belt||'#b8402a',{d:.3});
  // шея, голова со спины, шлем с гребнем
  fl(c,pR(-20,-436,40,34,10),sk,{d:.4});
  fl(c,pE(0,-462,36,40),'#2a1a12',{d:.32});
  fl(c,pS([[-40,-452],[-42,-486],[-22,-508],[22,-508],[42,-486],[40,-452],[30,-444],[-30,-444]],.8),o.helm||'#d6893c',{d:.3});
  c.save();c.translate(0,-512);c.rotate(sw*.01);fl(c,pR(-9,-30,18,52,8),o.crest||'#b81e2a',{d:.3});c.restore();
  c.restore();
  // сарисса в правой руке, вертикально
  if(o.spear!==0){const hx=x+66*s,hy=y-282*s;c.save();c.strokeStyle='#3a2216';c.lineWidth=Math.max(1.2,6*s);c.lineCap='round';c.beginPath();c.moveTo(hx,hy+60*s);c.lineTo(hx+sw*s,hy-780*s);c.stroke();
    c.fillStyle='#dfe6f0';c.beginPath();c.moveTo(hx+sw*s,hy-830*s);c.lineTo(hx+sw*s-7*s,hy-776*s);c.lineTo(hx+sw*s+7*s,hy-776*s);c.closePath();c.fill();c.restore();}}
