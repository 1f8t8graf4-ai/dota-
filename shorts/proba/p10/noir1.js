// «Духless» — проба стиля Editorial Lineless Noir (10.12; Андрей: «пробуй»).
// Без обводки, 3 тона по плоскостям головы, холодный свет телефона спереди, тёплый контровой край, зерно сверху.
// Сюжет 7,5 с: Макс ночью в машине смотрит в телефон → экран: пишет Юле «прости…», стирает, отправляет «Ок» → экран гаснет, лицо уходит в тень.
//   N=225 NW=4 node render.mjs noir1 - out.mp4        кадры: node render.mjs noir1 - <папка> shots 1,4,7
CLIP.fonts=['700 40px Man','800 40px Man','600 40px Man'];
CLIP.init=async()=>{nMkGrain();};
const K=(v,a,b)=>v<a?a:v>b?b:v,L=(a,b,k)=>a+(b-a)*k,SS=(a,b,x)=>{const t=K((x-a)/(b-a),0,1);return t*t*(3-2*t);};
const mix=(a,b,k)=>`rgb(${a.map((v,i)=>Math.round(L(v,b[i],k))).join(',')})`;
function rn(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function sp(pts){const p=new Path2D(),n=pts.length,P=i=>pts[(i+n)%n];p.moveTo(pts[0][0],pts[0][1]);
  for(let i=0;i<n;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);p.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  p.closePath();return p;}
function rrect(c,x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r);}
const T=(c,s,x,y,sz,col,w=700,a='left')=>{c.font=`${w} ${sz}px Man`;c.fillStyle=col;c.textAlign=a;c.textBaseline='alphabetic';c.fillText(s,x,y);};

// ---------- зерно ----------
const NGR=[];function nMkGrain(){for(let k=0;k<6;k++){const g=document.createElement('canvas');g.width=540;g.height=960;const x=g.getContext('2d'),d=x.createImageData(540,960);
  for(let i=0;i<d.data.length;i+=4){const v=128+(rn(i*.37+k*999)-.5)*190;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255;}x.putImageData(d,0,0);NGR.push(g);}}

// ---------- голова 3/4 влево (Лумис: линия волос −.55, брови −.13, низ носа .3, подбородок .74; глаза −.08) ----------
const SKIN=[[-.4,-.56],[-.46,-.34],[-.5,-.15],[-.455,-.06],[-.56,.17],[-.595,.235],[-.535,.29],[-.505,.32],[-.52,.39],[-.495,.445],[-.505,.5],[-.445,.565],[-.46,.655],[-.37,.745],[-.12,.775],[.28,.53],[.4,.2],[.44,-.22],[.34,-.6],[0,-.68]];
const LIT=[[-.8,-.7],[-.22,-.6],[-.15,-.3],[-.11,-.05],[-.1,.1],[-.17,.36],[-.27,.58],[-.24,.85],[-.8,.9]];
const MIDB=[[-.8,-.7],[-.05,-.62],[.0,-.3],[.04,.05],[.0,.32],[-.1,.56],[-.08,.86],[-.8,.9]];
const HAIR=[[-.43,-.55],[-.5,-.74],[-.42,-.93],[-.18,-1.04],[.12,-1.05],[.38,-.92],[.5,-.66],[.5,-.34],[.43,-.12],[.32,-.04],[.31,-.26],[.24,-.5],[.0,-.6],[-.22,-.6]];
const NECK=[[-.25,.66],[-.28,1.05],[.32,1.05],[.27,.42]];
const EAR=[[.27,-.08],[.39,-.13],[.46,-.01],[.44,.17],[.37,.3],[.29,.29]];
const toPx=(pts,s)=>pts.map(([x,y])=>[x*s,y*s]);

function face(c,t,S,lit,sweep){
  const DEEP=[16,18,26],LITC=[158,152,160],LITD=[70,70,82];
  const lc=mix(LITD,LITC,lit),mc=mix([26,28,38],[66,66,80],lit),dc=mix(DEEP,[22,24,32],lit);
  const skin=sp(toPx(SKIN,S)),rim=a=>`rgba(238,158,78,${a})`;
  // шея: тёмная, тень от подбородка, контровой край — только сзади
  const nk=sp(toPx(NECK,S));c.fillStyle=mix([12,13,19],[26,27,36],lit);c.fill(nk);
  c.save();c.clip(nk);c.fillStyle='rgba(0,0,0,.55)';c.fill(sp(toPx([[-.4,.6],[.35,.4],[.3,.95],[-.35,1.0]],S)));
  c.strokeStyle=rim(.55+.35*sweep);c.lineWidth=S*.03;c.beginPath();c.filter=`blur(${S*.012}px)`;c.moveTo(.28*S,.44*S);c.lineTo(.33*S,1.05*S);c.stroke();c.restore();
  // кожа: тень → полутон → свет; граница — по скуле (плоскости головы)
  c.fillStyle=dc;c.fill(skin);
  c.save();c.clip(skin);
  c.save();c.filter=`blur(${S*.02}px)`;c.fillStyle=mc;c.fill(sp(toPx(MIDB,S)));c.restore();
  c.save();c.filter=`blur(${S*.012}px)`;c.fillStyle=lc;c.fill(sp(toPx(LIT,S)));c.restore();
  const sh=(pts,col,b)=>{c.save();if(b)c.filter=`blur(${S*b}px)`;c.fillStyle=col;c.fill(sp(toPx(pts,S)));c.restore();};
  sh([[-.42,-.14],[-.12,-.16],[-.11,-.02],[-.3,.0],[-.42,-.03]],mc,.015);           // глазницы под бровью
  sh([[-.44,-.05],[-.56,.18],[-.48,.27],[-.38,.24]],mc,.008);                        // ближняя сторона носа
  sh([[-.39,.255],[-.24,.28],[-.33,.34]],dc,.01);                                    // тень носа на щеку
  sh([[-.5,.515],[-.33,.5],[-.42,.575]],mc,.01);                                     // под нижней губой
  sh([[-.44,.68],[-.2,.66],[-.12,.78],[-.38,.78]],mc,.015);                          // низ подбородка
  // губы — чуть теплее кожи
  sh([[-.52,.395],[-.43,.385],[-.33,.425],[-.43,.445],[-.5,.45]],mix([36,26,32],[112,86,94],lit));
  sh([[-.5,.455],[-.4,.45],[-.33,.44],[-.4,.49],[-.5,.505]],mix([42,30,36],[128,100,108],lit));
  c.strokeStyle=mix([10,8,12],[44,32,38],lit);c.lineWidth=S*.01;c.lineCap='round';c.beginPath();c.moveTo(-.5*S,.452*S);c.quadraticCurveTo(-.42*S,.462*S,-.33*S,.438*S);c.stroke();
  // контровой край — узко, только по затылочной стороне
  c.save();c.clip(sp(toPx([[.18,-.8],[.7,-.8],[.7,.9],[.05,.9],[.2,.5]],S)));
  c.filter=`blur(${S*.01}px)`;c.strokeStyle=rim(.75+.25*sweep);c.lineWidth=S*.04;c.stroke(skin);c.restore();
  c.restore();
  // ухо
  const ear=sp(toPx(EAR,S));c.fillStyle=mix(DEEP,[28,30,40],lit);c.fill(ear);
  c.save();c.clip(ear);c.fillStyle='#0a0b10';c.fill(sp(toPx([[.32,.0],[.39,-.02],[.4,.15],[.34,.22]],S)));
  c.strokeStyle=rim(.75+.25*sweep);c.lineWidth=S*.03;c.beginPath();c.moveTo(.4*S,-.12*S);c.quadraticCurveTo(.48*S,.05*S,.38*S,.3*S);c.stroke();c.restore();
  // глаза: смотрят вниз, тяжёлое верхнее веко, белок в тени, один блик от экрана
  const bl=blink(t),eye=(cx,cy,w,h,near)=>{const o=1-bl;
    const al=sp(toPx([[cx-w,cy],[cx-w*.3,cy-h*.55],[cx+w*.4,cy-h*.5],[cx+w,cy+h*.05],[cx+w*.2,cy+h*.45],[cx-w*.5,cy+h*.35]],S));
    c.save();c.clip(al);c.fillStyle=mix([20,22,30],[92,94,106],lit);c.fill(al);
    c.fillStyle='#140f0d';c.beginPath();c.arc((cx-w*.15)*S,(cy+h*.4)*S,h*.66*S,0,7);c.fill();
    if(lit>.2&&o>.3){c.fillStyle=`rgba(225,236,255,${.9*lit})`;c.fillRect((cx-w*.34)*S,(cy+h*.16)*S,w*.15*S,h*.13*S);}
    const lid=K(.55+.45*bl,0,1);c.fillStyle=mix(DEEP,[62,62,76],lit);c.fillRect((cx-w*1.2)*S,(cy-h)*S,w*2.4*S,h*(lid*1.45)*S);c.restore();
    c.strokeStyle='#07070a';c.lineWidth=(near?.024:.016)*S;c.lineCap='round';c.beginPath();
    c.moveTo((cx-w*1.02)*S,(cy-h*.62+h*lid*.45)*S);c.quadraticCurveTo(cx*S,(cy-h*.8+h*lid*.9)*S,(cx+w*1.02)*S,(cy-h*.3+h*lid*.5)*S);c.stroke();};
  eye(-.255,-.075,.095,.06,1);eye(-.468,-.08,.026,.045,0);
  // брови: короткие, плотные, чуть домиком
  sh([[-.38,-.165],[-.3,-.205],[-.15,-.19],[-.1,-.155],[-.17,-.16],[-.3,-.17]],'#0b0c10');
  sh([[-.505,-.15],[-.46,-.175],[-.43,-.155],[-.47,-.14]],'#0b0c10');
  // волосы: тёмная масса, чуть света спереди, тёплый край только сверху-сзади
  const hp=sp(toPx(HAIR,S));c.fillStyle='#0a0b10';c.fill(hp);
  c.save();c.clip(hp);c.save();c.filter=`blur(${S*.02}px)`;c.fillStyle=mix([16,18,26],[46,50,64],lit);c.fill(sp(toPx([[-.55,-.6],[-.3,-.63],[-.1,-.7],[-.25,-.86],[-.5,-.8]],S)));c.restore();
  c.clip(sp(toPx([[-.1,-1.2],[.7,-1.2],[.7,-.1],[.35,-.1],[.25,-.7]],S)));c.filter=`blur(${S*.01}px)`;c.strokeStyle=rim(.75+.25*sweep);c.lineWidth=S*.045;c.stroke(hp);c.restore();
  c.save();c.clip(hp);c.strokeStyle='rgba(0,0,0,.6)';c.lineWidth=S*.01;for(let i=0;i<5;i++){c.beginPath();c.moveTo((-.38+i*.15)*S,-.62*S);c.quadraticCurveTo((-.3+i*.16)*S,-.9*S,(-.02+i*.12)*S,-1.03*S);c.stroke();}c.restore();
}
function blink(t){const B=[1.1,3.0,6.15];let b=0;for(const s of B){const d=t-s;if(d>0&&d<.2)b=Math.max(b,d<.08?d/.08:1-(d-.08)/.12);}// медленное моргание на «Ок»
  const d=t-5.95;if(d>0&&d<.6)b=Math.max(b,d<.2?d/.2:d<.4?1:1-(d-.4)/.2);return K(b,0,1);}

// ---------- фон: салон, окно с дождём и огнями ----------
function bg(c,t,lit){c.fillStyle='#05060a';c.fillRect(0,0,1080,1920);
  const win=new Path2D();win.moveTo(560,140);win.lineTo(1080,90);win.lineTo(1080,1180);win.lineTo(640,1240);win.quadraticCurveTo(520,700,560,140);
  c.save();c.clip(win);c.fillStyle='#0b1220';c.fillRect(0,0,1080,1920);
  c.save();c.filter='blur(26px)';const B=[[700,300,90,'#f2a24a'],[930,250,70,'#53c6d6'],[820,520,110,'#e05a4e'],[1010,640,80,'#f2c46a'],[690,820,95,'#4e7ee0'],[940,950,120,'#f29a42'],[760,1080,70,'#58d0c0']];
  B.forEach(([x,y,r,col],i)=>{c.globalAlpha=.55+.25*Math.sin(t*1.3+i);c.fillStyle=col;c.beginPath();c.arc(x+Math.sin(t*.4+i)*8,y,r,0,7);c.fill();});c.restore();
  c.globalAlpha=1;for(let i=0;i<70;i++){const x=560+rn(i)*520,y0=rn(i+7)*1200,sp=rn(i+3)<.25?220:0,y=(y0+t*sp)%1250,r=2+rn(i+11)*7;
    c.fillStyle='rgba(180,200,230,.18)';c.beginPath();c.ellipse(x,y,r*.8,r,0,0,7);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.arc(x-r*.25,y-r*.3,r*.25,0,7);c.fill();
    if(sp){c.strokeStyle='rgba(180,200,230,.12)';c.lineWidth=r*.6;c.beginPath();c.moveTo(x,y-80);c.lineTo(x,y);c.stroke();}}
  c.restore();
  c.strokeStyle='#020204';c.lineWidth=46;c.stroke(win);
  c.fillStyle='#08090d';c.beginPath();c.roundRect(640,880,480,1100,140);c.fill();}

function body(c,t,lit,sweep){const br=Math.sin(t*2.5)*5;
  c.save();c.translate(0,br);const rim=a=>`rgba(238,158,78,${a})`;
  const jk=new Path2D();jk.moveTo(470,1010);jk.quadraticCurveTo(260,1050,150,1140);jk.quadraticCurveTo(70,1220,40,1920);jk.lineTo(1080,1920);jk.lineTo(1080,1260);jk.quadraticCurveTo(1010,1120,700,1000);jk.closePath();
  c.fillStyle='#0b0c11';c.fill(jk);
  c.save();c.clip(jk);{const g=c.createRadialGradient(300,1330,40,300,1330,520);g.addColorStop(0,`rgba(70,78,98,${.9*lit})`);g.addColorStop(1,'rgba(70,78,98,0)');c.fillStyle=g;c.fillRect(0,900,1080,1020);}
  c.filter='blur(4px)';c.strokeStyle=rim(.55+.35*sweep);c.lineWidth=14;c.beginPath();c.moveTo(700,1000);c.quadraticCurveTo(1010,1120,1080,1260);c.stroke();c.restore();
  // рубашка, галстук
  c.fillStyle=mix([36,40,50],[168,178,192],lit);c.beginPath();c.moveTo(482,1000);c.lineTo(660,990);c.lineTo(610,1260);c.lineTo(540,1250);c.closePath();c.fill();
  c.fillStyle=mix([20,22,30],[80,86,100],lit);c.beginPath();c.moveTo(580,995);c.lineTo(660,990);c.lineTo(610,1260);c.closePath();c.fill();
  c.fillStyle=mix([28,8,12],[92,24,32],lit);c.beginPath();c.moveTo(548,1035);c.lineTo(592,1033);c.lineTo(612,1300);c.lineTo(574,1340);c.lineTo(538,1300);c.closePath();c.fill();
  c.fillStyle=mix([38,10,16],[124,32,42],lit);c.beginPath();c.moveTo(544,1012);c.lineTo(598,1010);c.lineTo(588,1050);c.lineTo(552,1052);c.closePath();c.fill();
  // лацканы
  c.fillStyle=mix([10,11,15],[30,32,40],lit);c.beginPath();c.moveTo(482,1000);c.lineTo(430,1090);c.lineTo(476,1120);c.lineTo(536,1400);c.lineTo(516,1060);c.closePath();c.fill();
  c.beginPath();c.moveTo(660,990);c.lineTo(730,1090);c.lineTo(686,1120);c.lineTo(626,1400);c.lineTo(640,1060);c.closePath();c.fill();
  c.restore();}

function collar(c,t,lit){const br=Math.sin(t*2.5)*5;c.save();c.translate(0,br);
  c.fillStyle=mix([40,44,54],[176,184,198],lit);c.beginPath();c.moveTo(512,940);c.lineTo(486,1004);c.lineTo(572,1046);c.lineTo(560,990);c.closePath();c.fill();
  c.fillStyle=mix([22,24,32],[86,92,106],lit);c.beginPath();c.moveTo(660,930);c.lineTo(684,996);c.lineTo(600,1044);c.lineTo(612,986);c.closePath();c.fill();
  c.fillStyle=mix([38,10,16],[124,32,42],lit);c.beginPath();c.moveTo(560,1000);c.lineTo(606,998);c.lineTo(598,1040);c.lineTo(566,1042);c.closePath();c.fill();c.restore();}
// кисть с телефоном — силуэт, светлый край большого пальца
function phoneHand(c,t,lit){const x=300,y=1500,br=Math.sin(t*2.5)*5;c.save();c.translate(x,y+br);c.rotate(-.16);
  c.fillStyle='#0d0e13';c.beginPath();c.roundRect(-90,-160,180,330,26);c.fill();
  c.strokeStyle=`rgba(170,200,255,${.5*lit})`;c.lineWidth=4;c.beginPath();c.roundRect(-90,-160,180,330,26);c.stroke();c.fillStyle='#16171d';c.beginPath();c.roundRect(-74,-146,84,90,20);c.fill();c.fillStyle='#050507';[[-50,-122],[-14,-122],[-50,-82]].forEach(([a,b])=>{c.beginPath();c.arc(a,b,13,0,7);c.fill();});
  // пальцы и ладонь — одна форма
  const hd=new Path2D();hd.moveTo(-110,40);hd.quadraticCurveTo(-130,-40,-96,-70);hd.quadraticCurveTo(-70,-90,-80,-20);hd.lineTo(-80,120);hd.quadraticCurveTo(0,230,110,150);hd.lineTo(104,10);hd.quadraticCurveTo(130,-10,128,40);hd.quadraticCurveTo(140,160,40,260);hd.quadraticCurveTo(-120,250,-110,40);
  c.fillStyle=mix([16,16,22],[52,50,60],lit);c.fill(hd);
  c.save();c.clip(hd);c.strokeStyle=mix([40,40,50],[170,166,176],lit);c.lineWidth=10;c.beginPath();c.moveTo(-120,40);c.quadraticCurveTo(-130,-40,-96,-70);c.stroke();c.restore();
  c.fillStyle='rgba(0,0,0,.5)';[[-80,60],[-80,100]].forEach(([a,b])=>{c.fillRect(a,b,30,4);});
  c.restore();
  // свет экрана на лицо — снизу-спереди
  c.save();c.globalCompositeOperation='screen';const g=c.createRadialGradient(330,1340,30,330,1340,620);g.addColorStop(0,`rgba(150,185,255,${.32*lit})`);g.addColorStop(1,'rgba(150,185,255,0)');c.fillStyle=g;c.fillRect(0,600,1080,1320);c.restore();}

// ---------- экран телефона (вставка) ----------
const MSG=[['ты где?','00:41'],['ты же обещал','01:12'],['Макс?','02:31']];
function typed(t){const A='Прости, я сегодня не смогу';// печатает → думает → стирает → «Ок» → отправил
  if(t<1.55)return [A.slice(0,Math.floor(K((t-.3)*21,0,A.length))),0];
  if(t<1.8)return [A,0];
  if(t<2.45)return [A.slice(0,A.length-Math.floor(K((t-1.8)*40,0,A.length))),0];
  if(t<2.62)return ['Ок'.slice(0,Math.floor(K((t-2.45)*12,0,2))),0];return ['',t-2.62];}
function phoneScreen(c,lt){// lt — время внутри вставки
  c.fillStyle='#04050a';c.fillRect(0,0,1080,1920);
  c.save();c.translate(540,1000);c.rotate(-.05);const s=1+lt*.025;c.scale(s,s);
  const W=760,H=1560;c.fillStyle='#0a0b0f';rrect(c,-W/2-22,-H/2-22,W+44,H+44,96);c.fill();
  c.save();rrect(c,-W/2,-H/2,W,H,78);c.clip();c.fillStyle='#0e1621';c.fillRect(-W/2,-H/2,W,H);
  const x0=-W/2,y0=-H/2;
  T(c,'02:47',x0+70,y0+70,30,'#e8eef6',800);
  c.fillStyle='#17212b';c.fillRect(x0,y0+100,W,130);c.fillStyle='#5a6b7d';c.beginPath();c.arc(x0+95,y0+165,40,0,7);c.fill();T(c,'Ю',x0+95,y0+178,36,'#fff',800,'center');
  T(c,'Юля',x0+160,y0+158,36,'#fff',800);T(c,'была недавно',x0+160,y0+198,24,'#7c8b9a',600);
  let y=y0+330;MSG.forEach(([m,tm])=>{c.font='600 34px Man';const w=c.measureText(m).width+150;c.fillStyle='#182533';rrect(c,x0+40,y,w,86,28);c.fill();T(c,m,x0+72,y+56,34,'#e8eef6',600);T(c,tm,x0+40+w-24,y+70,20,'#6f8296',600,'right');y+=112;});
  const [tx,sent]=typed(lt);
  if(sent>0){const k=SS(0,.25,sent);c.save();c.globalAlpha=k;c.translate(0,(1-k)*40);c.fillStyle='#2b5278';rrect(c,W/2-290,y+30,250,86,28);c.fill();T(c,'Ок',W/2-260,y+86,34,'#fff',600);
    T(c,sent>.2?'02:47 ✓✓':'02:47 ✓',W/2-60,y+100,20,sent>.2?'#7fc6ff':'#a8c3dc',600,'right');c.restore();}
  // поле ввода
  c.fillStyle='#17212b';c.fillRect(x0,H/2-170,W,170);c.fillStyle='#0e1621';rrect(c,x0+30,H/2-140,W-170,90,45);c.fill();
  if(tx){c.save();rrect(c,x0+30,H/2-140,W-170,90,45);c.clip();c.font='600 32px Man';const tw=c.measureText(tx).width,sh=Math.max(0,tw-(W-260));T(c,tx,x0+65-sh,H/2-82,32,'#e8eef6',600);
    if(Math.floor(lt*2.5)%2===0)c.fillStyle='#5aa9e6',c.fillRect(x0+68-sh+tw,H/2-115,3,42);c.restore();}
  else{T(c,'Сообщение',x0+65,H/2-82,32,'#53657a',600);}
  c.fillStyle=tx?'#5aa9e6':'#2a3a4c';c.beginPath();c.arc(W/2-70,H/2-95,42,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.moveTo(W/2-88,H/2-112);c.lineTo(W/2-46,H/2-95);c.lineTo(W/2-88,H/2-78);c.closePath();c.fill();
  c.restore();
  // отражение дождя и огней на стекле
  c.save();c.globalCompositeOperation='screen';c.filter='blur(30px)';c.globalAlpha=.16;[[-200,-500,'#f2a24a'],[220,-200,'#53c6d6'],[-100,400,'#e05a4e']].forEach(([x,y,col])=>{c.fillStyle=col;c.beginPath();c.arc(x,y,180,0,7);c.fill();});c.restore();
  c.restore();
  // большой палец снизу
  c.fillStyle='#14141a';c.beginPath();c.ellipse(960,1940,150,230,-.5,0,7);c.fill();c.strokeStyle='rgba(150,185,255,.35)';c.lineWidth=8;c.beginPath();c.ellipse(960,1940,150,230,-.5,3.6,4.6);c.stroke();}

// ---------- кадр ----------
const A1=2.8,A2=5.8;// вставка с телефоном 2.8–5.8 с
CLIP.draw=(c,t)=>{
  if(t>=A1&&t<A2){phoneScreen(c,t-A1);}
  else{const lit=t<A2?1:1-SS(6.5,6.9,t),sw=Math.max(SS(1.0,1.5,t)*(1-SS(1.6,2.3,t)),SS(6.95,7.25,t)*(1-SS(7.3,7.5,t)));
    const back=t>=A2,z=back?1.06+.02*(t-A2):1+.02*t;c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
    bg(c,t,lit);body(c,t,lit,sw);
    c.save();c.translate(585,735+Math.sin(t*2.5)*4);c.rotate(-.06+Math.sin(t*.7)*.012);face(c,t,265,lit,sw);c.restore();collar(c,t,lit);
    phoneHand(c,t,lit);
    // фары проезжающей машины — тёплая полоса
    if(sw>0){c.save();c.globalCompositeOperation='screen';const x=1300-((back?t-6.9:t-1.0)/1.3)*1900,g=c.createLinearGradient(x-260,0,x+260,0);
      g.addColorStop(0,'rgba(255,170,80,0)');g.addColorStop(.5,`rgba(255,170,80,${.35*sw})`);g.addColorStop(1,'rgba(255,170,80,0)');c.fillStyle=g;c.fillRect(0,0,1080,1920);c.restore();}
    c.restore();}
  // грейд: виньетка, зерно, протокол ночи
  const v=c.createRadialGradient(540,900,500,540,960,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.6)');c.fillStyle=v;c.fillRect(0,0,1080,1920);
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.22;const g=NGR[Math.floor(t*30)%NGR.length];c.drawImage(g,0,0,1080,1920);c.restore();
  if(t<A1||t>=A2){c.font='700 26px Man';c.fillStyle='rgba(232,226,214,.75)';c.textAlign='left';c.fillText('02:47 // ТВЕРСКАЯ // ПРОПУЩЕННЫХ: 3',60,130);}
};
