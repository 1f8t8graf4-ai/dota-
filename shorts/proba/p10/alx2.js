"use strict";
/* Проба «Александр» v2 (02.12; Андрей на v1: «ты же сам видишь, что не похоже»). Что было не так против Династии:
   1) камера далеко — у них всё крупно и обрезано краем; 2) войско ковром — у них толпа в перспективе, ряды сходятся;
   3) фигуры залиты одним цветом — у них свет с одной стороны, тень с другой, кромка от заката;
   4) всё одинаково резко — у них дальние слои размыты; 5) субтитры крупнее и ниже.
   Грузит alx1 и заменяет кадры. Ролик: N=915 NW=3 node render.mjs alx2 - out.mp4 */

// ---------- слой: фигура рисуется отдельно, получает свет, тень, кромку и размытие ----------
const AXL=[];function axCv(i){if(!AXL[i]){const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;AXL[i]=cv.getContext('2d');}return AXL[i];}
let AXLI=0;
function axLit(c,fn,o={}){const g=axCv(AXLI++);g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.clearRect(0,0,1080,1920);
  g.setTransform(c.getTransform());fn(g);g.setTransform(1,0,0,1,0,0);
  const lx=o.lx??900,ly=o.ly??600;// откуда свет (солнце) в экранных координатах
  g.globalCompositeOperation='source-atop';
  // тень на стороне от солнца
  g.fillStyle=LG(g,lx,ly,lx<540?1080:0,ly+200,[[0,'rgba(0,0,0,0)'],[.45,'rgba(20,0,20,.08)'],[1,`rgba(30,5,30,${o.sh??.42})`]]);g.fillRect(0,0,1080,1920);
  // тёплый свет от солнца
  g.fillStyle=RG(g,lx,ly,0,o.lr??900,[[0,`rgba(255,200,130,${o.li??.35})`],[1,'rgba(255,170,110,0)']]);g.fillRect(0,0,1080,1920);
  // дымка вдали
  if(o.haze)g.fillStyle=`rgba(255,190,150,${o.haze})`,g.fillRect(0,0,1080,1920);
  g.globalCompositeOperation='source-over';
  c.save();c.setTransform(1,0,0,1,0,0);
  if(o.rim){c.save();c.filter=`blur(${o.rimb??3}px)`;c.globalCompositeOperation='screen';c.globalAlpha=o.rim;const dx=lx>540?4:-4;c.drawImage(g.canvas,dx,-3);c.restore();}
  if(o.blur)c.filter=`blur(${o.blur}px)`;c.drawImage(g.canvas,0,0);c.restore();AXLI--;}

// ---------- войско в перспективе: ряды сходятся к горизонту ----------
function axHost(c,t,o){const hy=o.hy,f=o.f||520,ch=o.ch||260,z0=o.z0||2.2,z1=o.z1||60,n=o.rows||26,col=o.col||'#efe6d8',head=o.head||'#e08a3a',W=o.W||1300,gap=o.gap||70,x0=o.cx||540;
  const draw=(g,zA,zB)=>{for(let r=n-1;r>=0;r--){const z=z0*Math.pow(z1/z0,r/(n-1));if(z<zA||z>zB)continue;const s=f/z/100,y=hy+ch*f/z/100*1.6,off=(r%2)*gap/2;
    for(let X=-W+off;X<=W;X+=gap){const x=x0+X*s,j=H2(X,r);if(x<-60||x>1140)continue;const xx=x+Math.sin(t*1.4+X*.05+r)*1.5*s,yy=y+(j-.5)*14*s;
      g.fillStyle='rgba(30,10,20,.25)';g.beginPath();g.ellipse(xx,yy,18*s,4*s,0,0,TAU);g.fill();
      g.fillStyle=o.leg||'#3a2228';g.fillRect(xx-10*s,yy-34*s,7*s,34*s);g.fillRect(xx+3*s,yy-34*s,7*s,34*s);
      g.fillStyle=col;g.beginPath();g.moveTo(xx-16*s,yy-34*s);g.lineTo(xx-12*s,yy-86*s);g.lineTo(xx+12*s,yy-86*s);g.lineTo(xx+16*s,yy-34*s);g.closePath();g.fill();
      if(o.trim){g.fillStyle=o.trim;g.fillRect(xx-16*s,yy-42*s,32*s,6*s);}
      if(o.shield&&j>.3){g.fillStyle=o.shield;g.beginPath();g.ellipse(xx-14*s,yy-58*s,13*s,17*s,0,0,TAU);g.fill();}
      g.fillStyle=head;g.beginPath();g.arc(xx,yy-98*s,13*s,0,TAU);g.fill();
      if(o.spear){g.fillStyle='rgba(35,22,28,.9)';g.fillRect(xx+13*s,yy-230*s,Math.max(1,3*s),170*s);g.fillStyle='#ecebf4';g.beginPath();g.moveTo(xx+14.5*s,yy-262*s);g.lineTo(xx+19*s,yy-230*s);g.lineTo(xx+10*s,yy-230*s);g.closePath();g.fill();}
      if(o.flags&&j>.982){const fy=yy-270*s;g.fillStyle='#2a1a1a';g.fillRect(xx,fy,Math.max(1.5,3*s),200*s);axFlag(g,xx+2,fy,80*s,t+X,o.flags,'#ffcf60');}}}};
  // три пояса глубины: дальний — размыт и в дымке, средний — чуть, ближний — резкий
  axLit(c,g=>draw(g,z1*.35,z1+1),{haze:.22,blur:2.2,sh:.2,li:.2});
  axLit(c,g=>draw(g,z0*3.2,z1*.35),{haze:.06,blur:.6,sh:.3});
  axLit(c,g=>draw(g,0,z0*3.2),{sh:.38,rim:.5});}

const AXS2={};
function axFg(c,fn,b){axBlur(c,fn,b);}

AXD.hero=(c,t,lt)=>{const z=lp(1.06,1.0,lt/1.6);c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);axSky(c,t,{hy:980,sx:820,sr:80});
  axLit(c,g=>axHost(g,t,{hy:980,rows:10,z0:20,z1:70,spear:1}),{});
  axLit(c,g=>axHeroBack(g,470,2120,2.65,t),{lx:900,ly:900,rim:.9,rimb:4,sh:.5,li:.4});
  axFg(c,g=>axSpears(g,[1010],-60,26),7);};
AXD.heroWide=(c,t,lt)=>{const z=lp(1.12,1.0,eo(ss(0,1.1,lt)));c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);axSky(c,t,{hy:880,sx:780});
  axHost(c,t,{hy:880,rows:22,z0:3,z1:70,spear:1,trim:'#c23a32',cx:600});
  axLit(c,g=>axHeroBack(g,640,1520,.95,t),{lx:900,ly:800,rim:.9});
  axFg(c,g=>{axSpears(g,[40,170,900,1050],-60,20);for(const [x,y,s] of [[90,2050,2.6],[960,2150,2.9],[520,2250,3.0]])axSoldB(g,x,y,s);},8);};
AXD.army=(c,t,lt)=>{const z=lp(1,1.07,lt/1.8);c.translate(540,900);c.scale(z,z);c.translate(-540,-900);axSky(c,t,{hy:640,sx:560});
  axHost(c,t,{hy:640,rows:34,z0:4,z1:110,ch:420,f:420,spear:1,trim:'#c23a32',flags:'#c23a32',gap:54,W:1800});
  axFg(c,g=>axSpears(g,[30,1050],-100,22),8);const k=ss(.1,1.5,lt),n=Math.round(40000*k*k*(3-2*k));axCount(c,n.toLocaleString('ru-RU').replace(/ /g,' '),'МАКЕДОНСКОЕ ВОЙСКО',420,ss(0,.15,lt));};
AXD.enemy=(c,t,lt)=>{const z=lp(1.02,1.1,lt/1.9);c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);axSky(c,t,{hy:760,sx:640});
  axHost(c,t,{hy:760,rows:14,z0:9,z1:80,ch:150,col:'#6b3fa3',head:'#ffcf60',leg:'#e8803a',trim:'#ffcf60',shield:'#e0a83a',spear:1,flags:'#6b3fa3',gap:64});
  for(const [x,y,s] of [[740,560,1.2],[470,640,1]]){c.fillStyle='#2a1a1a';c.fillRect(x,y,7,520);axFlag(c,x+3,y,140*s,t,'#6b3fa3','#ffcf60');}
  axLit(c,g=>{for(let i=0;i<6;i++){const x=-20+i*215,y=1440+(i%2)*120;axPersian(g,x,y,1.55+(i%2)*.25,t);}},{lx:640,ly:760,rim:.8,sh:.45});
  axLabel(c,'«БЕССМЕРТНЫЕ» · ГВАРДИЯ ЦАРЯ',600,470);axFg(c,g=>axSpears(g,[150,1000],-120,26),7);};
AXD.horde=(c,t,lt)=>{const z=lp(1.1,1.0,lt/1.2);c.translate(540,900);c.scale(z,z);c.translate(-540,-900);axSky(c,t,{hy:600,sx:520});
  axHost(c,t,{hy:600,rows:34,z0:1.4,z1:120,ch:140,col:'#6b3fa3',head:'#ffcf60',leg:'#e8803a',shield:'#e0a83a',spear:1,flags:'#6b3fa3',gap:56,W:1600});
  const k=ss(0,1,lt),n=Math.round(lp(180000,250000,k));axCount(c,'≈ '+n.toLocaleString('ru-RU').replace(/ /g,' '),'ПО АНТИЧНЫМ ИСТОЧНИКАМ',420,ss(0,.12,lt));};
AXD.chariot=(c,t,lt)=>{axSky(c,t,{hy:920,sx:780});axLit(c,g=>{g.globalAlpha=.9;axChariot(g,960-lt*30,1000,.3,t);},{haze:.25,blur:1.5});
  const x=lp(1500,470,eo(lt/1.2)),s=lp(2.1,2.35,lt/2);axLit(c,g=>axChariot(g,x,1500,s,t),{lx:780,ly:920,rim:.9,rimb:4,sh:.45});if(lt>.6)axLabel(c,'СЕРПЫ НА ОСЯХ',600,700);
  axFg(c,g=>{for(let i=0;i<5;i++){g.fillStyle='#1a0e14';g.beginPath();g.ellipse(80+i*240,1860,170,120,0,0,TAU);g.fill();}},10);};
AXD.elephant=(c,t,lt)=>{const sh=Math.sin(t*40)*ss(.3,.5,lt)*(1-ss(1.2,2,lt))*8;c.translate(sh,sh*.6);axSky(c,t,{hy:860,sx:760});
  axLit(c,g=>{axElephant(g,180,930,.28,t+2);axElephant(g,920,940,.3,t+1);},{haze:.25,blur:2});
  axLit(c,g=>axElephant(g,lp(700,560,lt/2.1),1460,1.55,t),{lx:760,ly:860,rim:.85,rimb:4,sh:.5});
  for(let i=0;i<18;i++){const ph=(t*1.6+H1(i))%1,x=100+H1(i*3)*880,y=1500+H1(i*5)*200-Math.sin(ph*Math.PI)*50*ss(.3,.6,lt);c.fillStyle='#3a2220';c.beginPath();c.arc(x,y,5+H1(i)*10,0,TAU);c.fill();}
  axFg(c,g=>{for(let i=0;i<5;i++){g.fillStyle='#1a0e14';g.beginPath();g.ellipse(60+i*250,1860,170,120,0,0,TAU);g.fill();}},10);};
const GEN2=[{x:250,y:1020,s:1.45,o:{cl:'#5a2a4a',beard:'#7c86a0',hc:'#e8913c',look:-.35,brow:.6,cape:'#d08a3a'}},{x:600,y:780,s:1.1,o:{cl:'#2f4fa8',beard:'#3a241c',hc:'#e08a38',look:-.6,scale:1}},{x:860,y:1080,s:1.5,o:{cl:'#2f4fa8',beard:'#2a1a14',hc:'#ec9a44',look:-.2,brow:.3,cape:'#efe6d8'}}];
AXD.gens=(c,t,lt,p)=>{c.fillStyle=LG(c,0,0,0,1920,[[0,'#151a40'],[.4,'#5a3466'],[.62,'#c0604e'],[.75,'#f0a060'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
  axFg(c,g=>{for(let i=0;i<8;i++){g.fillStyle='#24141c';g.fillRect(i*150+20,0,22,1920);g.fillStyle='#d9dbe8';g.beginPath();g.moveTo(i*150+31,60);g.lineTo(i*150+44,130);g.lineTo(i*150+18,130);g.closePath();g.fill();}g.fillStyle='#8a2a30';g.fillRect(720,180,160,1100);},9);
  const pale=p??ss(.5,1.3,lt),z=lp(1,1.05,lt/1.4);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  const [b,a,d]=[GEN2[1],GEN2[0],GEN2[2]];
  axLit(c,g=>axFace(g,b.x,b.y,b.s,Object.assign({pale,blink:Math.max(0,1-Math.abs(lt-1.1)/.07)},b.o)),{lx:1000,ly:400,rim:.6,blur:1.2});
  for(const q of [a,d])axLit(c,g=>axFace(g,q.x,q.y,q.s,Object.assign({pale,blink:Math.max(0,1-Math.abs(lt-.8)/.07)},q.o)),{lx:1000,ly:400,rim:.7,sh:.35});
  dyDust(c,t,18,'#ffd0a0',5,.7);};
AXD.rear=(c,t,lt)=>{c.fillStyle=LG(c,0,0,0,1920,[[0,'#121a48'],[.45,'#3a2a70'],[.68,'#c45a5a'],[.8,'#ffa860'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
  axRays(c,560,1180,'#ffd8a0',.2,t);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,560,1180,0,760,[[0,'rgba(255,230,180,.95)'],[1,'rgba(255,170,120,0)']]);c.fillRect(0,300,1080,1600);c.restore();
  c.fillStyle='#3a1a24';c.fillRect(0,1620,1080,300);const k=eo(ss(0,1.2,lt)),z=lp(.94,1.06,lt/3.3);c.translate(540,1600);c.scale(z,z);c.translate(-540,-1600);
  axLit(c,g=>axHorseRear(g,440,1680,lp(1.6,1.85,k),t),{lx:560,ly:1180,rim:1,rimb:5,sh:.3,li:.25});dyDust(c,t,26,'#ffd8a0',8,.8);};
AXD.ride=(c,t,lt)=>{axSky(c,t,{hy:860,sx:640});axHost(c,t,{hy:860,rows:16,z0:6,z1:70,spear:1,trim:'#c23a32'});
  axLit(c,g=>{g.save();g.translate(lp(120,960,lt/3),1330);axHorseRun(g,t*1.6,'#161019',1.35);g.translate(0,-300);g.scale(1.3,1.3);g.fillStyle='#b8282a';g.beginPath();g.moveTo(0,-60);g.lineTo(170,40+Math.sin(t*9)*14);g.lineTo(20,40);g.closePath();g.fill();g.fillStyle='#efe6d8';g.fillRect(-30,-120,60,120);g.fillStyle='#e8b04a';g.beginPath();g.arc(0,-150,34,0,TAU);g.fill();g.fillStyle='#fbf7ee';g.beginPath();g.moveTo(-20,-170);g.lineTo(-60,-240);g.lineTo(-4,-180);g.closePath();g.fill();g.fillStyle='#d42a2a';g.fillRect(-4,-230,8,50);g.restore();},{lx:640,ly:860,rim:.9});
  axFg(c,g=>{axSpears(g,[90,330,760,980],-200,24);for(const [x,y,s] of [[100,2050,2.8],[420,2150,3.1],[780,2080,2.9],[1060,2180,3.1]])axSoldB(g,x,y,s);},8);};
AXD.eyes=(c,t,lt)=>{c.fillStyle=LG(c,0,0,0,1920,[[0,'#151a40'],[.45,'#7a3a5a'],[.7,'#d2704a'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
  axFg(c,g=>{for(let i=0;i<7;i++){g.fillStyle='#24141c';g.fillRect(i*170+40,0,22,1920);}},9);const look=lt>2.1?lp(-.7,0,ss(2.1,2.5,lt)):-.7;
  const z=lp(1,1.05,lt/3);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);const bl=Math.max(0,1-Math.abs(lt-1.3)/.07);
  axLit(c,g=>{axFace(g,820,700,1.0,{cl:'#efe6d8',scale:1,beard:'#2a1a14',look,blink:bl});axFace(g,340,760,1.05,{cl:'#b8352d',look,blink:bl});},{lx:1000,ly:400,rim:.6,blur:1.4});
  axLit(c,g=>{axFace(g,120,1080,1.55,{cl:'#efe6d8',scale:1,beard:'#3a241c',fw:1.05,look,blink:bl});axFace(g,700,1120,1.5,{cl:'#efe6d8',scale:1,look,blink:bl});},{lx:1000,ly:400,rim:.7,sh:.35});
  dyDust(c,t,16,'#ffd0a0',9,.7);};
// субтитры как у них: мельче и выше
axSubs=function(c,t,S){let L=S.lines[0];for(const l of S.lines)if(t>=l[0].at-.02)L=l;dySub(c,L.map(w=>({t:w.t,on:t>=w.at,acc:w.acc})),{y:1130,s:82,max:900});};
