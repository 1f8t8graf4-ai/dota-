/* Пробные кадры «на профпригодность» (29.11, Андрей: «нарисуй Тони Сопрано (важнее окружение), акулу-молот глазами дайвера,
   чёрную вдову, которая спускается по паутине на листок»).
   Рисовка — как принятые люди nightB (gv11.js): плоские тона, жёсткие края теней, тонкий тёмный контур, контровой свет.
   Кадр: node render.mjs pro12 tony|shark|spider <папка> shots 1 */
const PR={},IK='#0a0e16';
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{const k=Q.get('style')||'shark';(PR[k]||PR.shark)(c,t);};

/* ---------- общие помощники ---------- */
// путь из команд ['M',x,y,'L',x,y,'C',…,'Q',…,'Z']
function pa(c,a,ox=0,oy=0){for(let i=0;i<a.length;){const k=a[i++];
  if(k==='M')c.moveTo(a[i++]+ox,a[i++]+oy);else if(k==='L')c.lineTo(a[i++]+ox,a[i++]+oy);
  else if(k==='Q'){const x1=a[i++]+ox,y1=a[i++]+oy,x2=a[i++]+ox,y2=a[i++]+oy;c.quadraticCurveTo(x1,y1,x2,y2);}
  else if(k==='C'){const x1=a[i++]+ox,y1=a[i++]+oy,x2=a[i++]+ox,y2=a[i++]+oy,x3=a[i++]+ox,y3=a[i++]+oy;c.bezierCurveTo(x1,y1,x2,y2,x3,y3);}
  else if(k==='Z')c.closePath();}}
function stk(c,w,col=IK,a=1){c.save();c.globalAlpha*=a;c.lineWidth=w;c.strokeStyle=col;c.lineJoin='round';c.lineCap='round';c.stroke();c.restore();}
// гладкая кривая через точки (Катмулл — Ром)
function crv(c,P,closed=true,t=1){const n=P.length;if(n<2)return;const g=i=>closed?P[(i%n+n)%n]:P[Math.max(0,Math.min(n-1,i))];
  c.moveTo(P[0][0],P[0][1]);const m=closed?n:n-1;
  for(let i=0;i<m;i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);
    c.bezierCurveTo(p1[0]+(p2[0]-p0[0])*t/6,p1[1]+(p2[1]-p0[1])*t/6,p2[0]-(p3[0]-p1[0])*t/6,p2[1]-(p3[1]-p1[1])*t/6,p2[0],p2[1]);}
  if(closed)c.closePath();}
function shp(c,P,t=1){c.beginPath();crv(c,P,true,t);}
// точки гладкой кривой (для трубок)
function samp(P,k=8){const n=P.length,out=[];const g=i=>P[Math.max(0,Math.min(n-1,i))];
  for(let i=0;i<n-1;i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);
    for(let j=0;j<k;j++){const u=j/k,u2=u*u,u3=u2*u;
      out.push([.5*((2*p1[0])+(-p0[0]+p2[0])*u+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*u2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*u3),
                .5*((2*p1[1])+(-p0[1]+p2[1])*u+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*u2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*u3)]);}}
  out.push(P[n-1]);return out;}
// трубка переменной толщины вдоль точек; возвращает [левая кромка, правая кромка]
function tub(c,P,w0,w1,k=6){const S=samp(P,k),n=S.length,Lp=[],Rp=[];
  for(let i=0;i<n;i++){const a=S[Math.max(0,i-1)],b=S[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;
    const w=(w0+(w1-w0)*i/(n-1))/2;Lp.push([S[i][0]-dy*w,S[i][1]+dx*w]);Rp.push([S[i][0]+dy*w,S[i][1]-dx*w]);}
  c.beginPath();c.moveTo(Lp[0][0],Lp[0][1]);for(let i=1;i<n;i++)c.lineTo(Lp[i][0],Lp[i][1]);
  const e=S[n-1],ew=w1/2,ang=Math.atan2(Rp[n-1][1]-e[1],Rp[n-1][0]-e[0]);c.arc(e[0],e[1],ew,ang+Math.PI,ang,true);
  for(let i=n-1;i>=0;i--)c.lineTo(Rp[i][0],Rp[i][1]);
  const s=S[0],sw=w0/2,a0=Math.atan2(Lp[0][1]-s[1],Lp[0][0]-s[0]);c.arc(s[0],s[1],sw,a0-Math.PI,a0,true);c.closePath();return [Lp,Rp,S];}
function lineP(c,P){c.beginPath();c.moveTo(P[0][0],P[0][1]);for(let i=1;i<P.length;i++)c.lineTo(P[i][0],P[i][1]);}
function inside(c,pathFn,fn){c.save();c.beginPath();pathFn();c.clip();fn();c.restore();}
function mixh(a,b,k){return mixc(a,b,k);}
// мягкая подложка: рисуем в маленький холст и растягиваем с размытием
function softLayer(c,px,fn,sc=.25){const w=Math.round(W*sc),h=Math.round(H*sc),cv=mk(w,h),x=cv.getContext('2d');x.scale(sc,sc);fn(x);
  c.save();c.filter=`blur(${px}px)`;c.drawImage(cv,0,0,W,H);c.restore();}
function finP(c,t,o={}){if(o.grade!==false)grade(c,o.warm||'#ff9a3c',o.cool||'#1b3b6b',o.ga??.12);vignette(c,o.vig??.45);
  if(o.bloom)lightBloom(c,o.bloom);grain(c,Math.floor(t*30),o.gr??.03);}

/* =====================================================================================
   АКУЛА-МОЛОТ глазами дайвера: смотрим снизу-справа, над нами окно поверхности, лучи,
   вдали стая молотов, внизу риф, по краям — маска, справа поднимаются пузыри.
   ===================================================================================== */
// акула в своих координатах: x 0…100 от «молота» к хвосту, y — вбок (+ ближний бок), h — к спине
function hammer(c,o){const s=o.s,ang=o.ang,cs=Math.cos(ang),sn=Math.sin(ang),k=o.k??.62,dk=o.dk??.82;
  const X=(x,y)=>[o.x+cs*x*s-sn*y*s*k,o.y+sn*x*s+cs*y*s*k];
  const D=(x,y,h)=>{const p=X(x,y);return [p[0]+sn*h*s*dk,p[1]-cs*h*s*dk];};   // спина — к дальнему краю (вверх-влево)
  const R=[[1.4,0],[.1,3.8],[.8,7.8],[.5,11.8],[1.2,16.2],[2.5,20.4],[4,23.1],[5.7,23.3],[7.1,21.2],[8.4,16.6],[9.7,12.2],[11.6,9.1],[16,8.7],[22,9],[30,9.3],[38,8.7],[46,7.5],[54,6.1],[62,4.7],[68,3.5],[72.5,2.9]];
  const body=[...R.map(p=>X(p[0],p[1])),...R.slice().reverse().slice(1,-1).map(p=>X(p[0],-p[1]))];
  const fill=(pts,col)=>{shp(c,pts);c.fillStyle=col;c.fill();};
  const flat=o.flat;
  const C=o.col||{belly:'#8aa3b4',side:'#566b78',side2:'#3b4c58',back:'#34495a',dark:'#1a2d3d',rim:'#cdeeff',tip:'#1d2a34'};
  // хвост: верхняя лопасть длинная — к спине; нижняя короткая
  const tail=[D(70,-1.5,2.2),D(80,-1.5,9),D(92,-1.5,19),D(100,-1.5,24.5),D(99.5,-1.5,22.4),D(93,-1.5,13),D(88,-1.5,7.5),D(86.5,-1.5,4.5),D(88.5,-1.5,-3.5),D(90,-1.5,-9.6),D(87.6,-1.5,-9.4),D(82,-1.5,-4.2),D(76,-1.5,-1.6),D(71,-1.5,-.8)];
  const dors=[D(26.5,-5.5,0),D(29,-5.5,9),D(31.6,-5.5,19),D(33,-5.5,22.6),D(34.4,-5.5,21.8),D(35.6,-5.5,15),D(38.4,-5.5,6.6),D(42,-5.5,1.8),D(43,-5.5,-.6)];
  const dors2=[D(63,-3.6,0),D(65,-3.6,4.2),D(67.6,-3.6,4.6),D(68.6,-3.6,.6)];
  const pecR=[X(21.5,8.4),X(26.5,12.8),X(32,18.8),X(34.4,21.2),X(35.4,20.6),X(34.4,15.6),X(32.4,10.8),X(29,9.2)];
  const pecL=[X(21.5,-8.4),X(26.5,-12.6),X(31.4,-17.6),X(33.6,-19.6),X(34.6,-19),X(33.8,-14.6),X(32,-10.6),X(29,-9.2)];
  const pelR=[X(51.5,6.2),X(55.6,9.6),X(58,10.2),X(58.6,9.4),X(57.6,6.2)],pelL=[X(51.5,-6.2),X(55.6,-9.4),X(58,-10),X(58.6,-9.2),X(57.6,-6.2)];
  const anal=[X(61,-.6),X(63.4,-1.4),X(66.6,-.4),X(66.4,.6),X(63.4,1.4),X(61,.6)];
  if(flat){[tail,dors,dors2,pecL,pecR,pelL,pelR].forEach(p=>fill(p,flat));fill(body,flat);return;}
  const lw=o.lw??2.2;
  // дальние плавники и хвост — за телом
  [[dors2,C.back],[dors,C.back],[pecL,C.side],[pelL,C.side],[tail,C.back]].forEach(([p,col])=>{fill(p,col);
    inside(c,()=>crv(c,p),()=>{c.fillStyle=C.dark;const b=p.map(q=>[q[0]+sn*14*s/7,q[1]-cs*14*s/7]);shp(c,b);c.globalAlpha=.55;c.fill();c.globalAlpha=1;});
    shp(c,p);stk(c,lw,IK);});
  // каустика на спинном плавнике
  inside(c,()=>crv(c,dors),()=>{const rr=rng(13);c.save();c.globalCompositeOperation='screen';for(let i=0;i<18;i++){const a=D(27+rr()*13,-5.5,2+rr()*17);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(a[0]+8+rr()*8,a[1]-6,a[0]+16+rr()*10,a[1]+2);stk(c,1.4+rr(),'rgba(200,245,255,1)',.35+rr()*.3);}c.restore();});
  // свет поверхности по кромке спинного плавника и хвоста
  [dors,tail].forEach(p=>{inside(c,()=>crv(c,p),()=>{shp(c,p.map(q=>[q[0]-sn*1.1*s,q[1]+cs*1.1*s]));c.fillStyle=C.rim;c.globalAlpha=.85;
    c.save();shp(c,p);c.restore();c.beginPath();crv(c,p);crv(c,p.map(q=>[q[0]-sn*1.1*s,q[1]+cs*1.1*s]));c.fill('evenodd');c.globalAlpha=1;});});
  // тело: светлое брюхо, ближний бок темнее (жёсткая волнистая граница), дальний край — спина с контровым
  fill(body,C.belly);
  inside(c,()=>crv(c,body),()=>{
    const band=[];for(let x=11;x<=74;x+=3)band.push(X(x,2.6+Math.sin(x*.55)*.6-(x>50?(x-50)*.09:0)));
    const bandOut=[];for(let x=74;x>=11;x-=3)bandOut.push(X(x,13));
    c.beginPath();crv(c,[...band,...bandOut],true,.6);c.fillStyle=C.side;c.fill();
    const b2=[];for(let x=12;x<=74;x+=3)b2.push(X(x,6.4+Math.sin(x*.4+1)*.35-(x>50?(x-50)*.15:0)));const b2o=[];for(let x=74;x>=12;x-=3)b2o.push(X(x,13));
    c.beginPath();crv(c,[...b2,...b2o],true,.6);c.fillStyle=C.side2;c.fill();
    // блики каустики на ближнем боку
    {const rr=rng(4);c.save();c.globalCompositeOperation='screen';for(let i=0;i<16;i++){const x=14+rr()*56,y=5+rr()*2.4;const a=X(x,y),b=X(x+2.2+rr()*2,y+.6),d=X(x+4+rr()*2,y-.2);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(b[0],b[1]-4,d[0],d[1]);stk(c,1.6+rr()*1.4,'rgba(190,235,255,1)',.25+rr()*.3);}c.restore();}
    const far=[];for(let x=9;x<=74;x+=3)far.push(X(x,-6.6-Math.sin(x*.5)*.35+(x>55?(x-55)*.12:0)));
    const farOut=[];for(let x=74;x>=9;x-=3)farOut.push(X(x,-13));
    c.beginPath();crv(c,[...far,...farOut],true,.6);c.fillStyle=C.back;c.fill();
    {const rr=rng(9);c.save();c.globalCompositeOperation='screen';for(let i=0;i<22;i++){const x=10+rr()*62,y=-7.4-rr()*1.6;const a=X(x,y),b=X(x+1.6+rr()*2,y),d=X(x+3.4+rr()*2,y-.3);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(b[0],b[1]+5,d[0],d[1]);stk(c,1.4+rr()*1.2,'rgba(200,245,255,1)',.3+rr()*.35);}c.restore();}
    // молот снизу: передняя кромка темнее
    c.beginPath();crv(c,[X(1.6,0),X(.4,4),X(1,8),X(.7,12),X(1.4,16),X(2.8,20.6),X(4.2,23),X(3.4,22),X(3.4,18),X(2.6,12),X(2.6,6),X(2.8,0),X(2.6,-6),X(2.6,-12),X(3.4,-18),X(3.4,-22),X(4.2,-23),X(2.8,-20.6),X(1.4,-16),X(.7,-12),X(1,-8),X(.4,-4)],true,.5);
    c.fillStyle=rgba(C.side,.7);c.fill();
    // тень от ближнего грудного плавника на теле
    c.beginPath();crv(c,[X(23,5),X(28,7.4),X(33,9.6),X(36,9.6),X(34,6.6),X(29,4.6)],true,.7);c.fillStyle=rgba(C.dark,.55);c.fill();
    // отражённый свет снизу по брюху — мягко
    c.fillStyle=LG(c,...X(30,10),...X(30,-4),[[0,'rgba(140,200,230,.0)'],[1,'rgba(220,245,255,.22)']]);c.fillRect(0,0,W,H);
  });
  // ближние плавники поверх тела
  [[pecR,C.belly],[pelR,C.belly],[anal,C.side]].forEach(([p,col])=>{fill(p,col);
    inside(c,()=>crv(c,p),()=>{c.fillStyle=C.tip;const q=p.map((v,i)=>i===0?v:v);c.beginPath();
      if(p===pecR){crv(c,[X(30.2,16.2),X(34.4,21.2),X(35.4,20.6),X(34.6,16.6),X(33.4,14.2)],true,.7);c.globalAlpha=.85;c.fill();c.globalAlpha=1;}
      c.fillStyle=rgba(C.side,.6);c.beginPath();crv(c,[X(21.5,8.4),X(24,10.6),X(27,11),X(28,9.4)],true);c.fill();});
    shp(c,p);stk(c,lw,IK);});
  // контровой по дальнему краю тела
  inside(c,()=>crv(c,body),()=>{const e=[];for(let x=6;x<=74;x+=2)e.push(X(x,-(x<11?20:8.9-(x>46?(x-46)*.22:0))));
    c.beginPath();crv(c,e,false);stk(c,2.4*s/7,C.rim,.75);});
  shp(c,body);stk(c,lw,IK);
  // жаберные щели (ближний бок), пасть, ноздри, глаза
  for(let i=0;i<5;i++){const x=13.4+i*1.55;c.beginPath();crv(c,[X(x,3.6),X(x+.5,5.6),X(x+.3,7.7)],false);stk(c,1.6,rgba(IK,.8));}
  c.beginPath();crv(c,[X(9.6,-4.6),X(10.8,-2),X(11.1,0),X(10.8,2),X(9.6,4.6)],false);stk(c,2.2,rgba(IK,.85));
  [[1,1],[-1,.8]].forEach(([sg,sz])=>{const e=X(4.6,sg*23.1);c.fillStyle='#0d1218';c.beginPath();c.arc(e[0],e[1],5.2*sz*s/7,0,TAU);c.fill();
    c.fillStyle='rgba(220,240,255,.85)';c.beginPath();c.arc(e[0]-1.6*sz,e[1]-1.8*sz,1.5*sz*s/7,0,TAU);c.fill();
    c.beginPath();crv(c,[X(1.6,sg*14.5),X(1.3,sg*17.5),X(1.9,sg*19.8)],false);stk(c,1.4,rgba(IK,.7));});
  return {X,D};}

PR.shark=(c,t)=>{
  // вода: сверху светлее
  [['#3ea8c6',0],['#2b93b9',.08],['#1f7ea8',.17],['#176b96',.28],['#115a84',.4],['#0d4a72',.53],['#093c61',.66],['#072f50',.79],['#05223c',.9]].forEach(([col,k])=>{c.fillStyle=col;c.fillRect(0,k*H,W,H);});
  // окно поверхности и рябь
  c.save();c.globalCompositeOperation='screen';
  [[620,.14],[460,.18],[300,.26],[170,.4]].forEach(([r,al])=>{c.fillStyle=`rgba(210,246,255,${al})`;c.beginPath();c.ellipse(470,-120,r*1.25,r,0,0,TAU);c.fill();});
  const r1=rng(11);for(let i=0;i<26;i++){const y=18+i*i*.62,a=.55*(1-i/26),amp=6+i*.6,ph=r1()*9;c.beginPath();
    for(let x=-20;x<=W+20;x+=18)c.lineTo(x,y+Math.sin(x*.012+ph)*amp+Math.sin(x*.031+ph*2)*amp*.4);stk(c,2.4-i*.06,'rgba(240,255,255,1)',a);}
  // лучи
  const r2=rng(5);for(let i=0;i<9;i++){const x0=200+r2()*560,sp=(r2()-.5)*.5,w0=14+r2()*36,len=1100+r2()*700,x1=x0+sp*len,a=.1+r2()*.1;
    [[0,.45,a],[.45,1,a*.5]].forEach(([k0,k1,al])=>{const xa=x0+sp*len*k0,xb=x0+sp*len*k1,wa=w0/2+w0*1.3*k0,wb=w0/2+w0*1.3*k1;c.fillStyle=`rgba(225,250,255,${al})`;c.beginPath();c.moveTo(xa-wa,len*k0);c.lineTo(xa+wa,len*k0);c.lineTo(xb+wb,len*k1);c.lineTo(xb-wb,len*k1);c.closePath();c.fill();});}
  c.restore();
  // вдали — стая молотов, растворяется в синеве
  // самые дальние — размыты
  c.save();[[120,300,.8,-.1,.18],[260,260,.7,-.14,.16],[420,230,.6,-.06,.14],[700,250,.7,-.12,.16],[860,210,.6,-.2,.13],[980,330,.8,-.1,.17],[560,300,.65,-.16,.15]].forEach(([x,y,s,a,al])=>{c.save();c.globalAlpha=al;hammer(c,{x,y,s,ang:a+Math.PI,k:.36,dk:.9,flat:'#0b3f63'});c.restore();});c.restore();
  const far=[[180,520,1.7,-.12,.42],[330,430,1.4,-.2,.32],[640,360,1.2,-.05,.3],[820,470,1.5,-.16,.36],[930,300,1.0,-.1,.24],[520,610,2.0,-.18,.5],[90,350,1.0,-.08,.24],[760,640,2.3,-.22,.55]];
  far.forEach(([x,y,s,a,al])=>{c.save();c.globalAlpha=al;hammer(c,{x,y,s,ang:a+Math.PI,k:.36,dk:.9,flat:'#0b3f63'});c.restore();});
  // другой дайвер вдали слева внизу — масштаб
  {c.save();c.globalAlpha=.55;c.translate(190,1250);c.rotate(-.25);c.fillStyle='#062844';
   c.beginPath();c.ellipse(0,0,46,15,0,0,TAU);c.fill();c.beginPath();c.ellipse(-50,-4,13,12,0,0,TAU);c.fill();
   c.beginPath();c.moveTo(40,-6);c.lineTo(96,-14);c.lineTo(132,-30);c.lineTo(138,-20);c.lineTo(100,-2);c.lineTo(44,8);c.fill();
   c.beginPath();c.moveTo(40,4);c.lineTo(98,12);c.lineTo(136,4);c.lineTo(138,14);c.lineTo(98,22);c.lineTo(40,12);c.fill();
   c.fillStyle='#083452';c.beginPath();c.roundRect(-30,-24,46,12,6);c.fill();c.restore();
   const rb=rng(31);for(let i=0;i<14;i++){const y=1230-i*34-rb()*20,x=150+Math.sin(i)*8+rb()*10,r=2+rb()*6;c.strokeStyle='rgba(200,240,255,.35)';c.lineWidth=1.2;c.beginPath();c.arc(x,y,r,0,TAU);c.stroke();}}
  // риф внизу
  c.fillStyle='#08304e';c.beginPath();c.moveTo(0,1460);c.bezierCurveTo(260,1400,420,1520,640,1450);c.bezierCurveTo(820,1390,950,1460,1080,1420);c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
  const rockC=['#0a2a40','#0d3a55','#14506d'];
  const rocks=[[[-40,1700],[90,1590],[230,1560],[330,1610],[390,1720],[360,1920],[-40,1920]],[[300,1760],[420,1660],[560,1640],[700,1690],[760,1800],[720,1920],[300,1920]],[[680,1720],[800,1620],[930,1600],[1060,1650],[1120,1760],[1120,1920],[680,1920]]];
  rocks.forEach((p,i)=>{shp(c,p,.7);c.fillStyle=rockC[0];c.fill();
    inside(c,()=>crv(c,p,true,.7),()=>{shp(c,p.map(q=>[q[0]+10,q[1]+34]),.7);c.fillStyle=LG(c,0,1560,0,1920,[[0,'#020c16'],[1,'#03111d']]);c.fill();
      c.fillStyle=rgba(rockC[2],.9);shp(c,p.map(q=>[q[0]-6,q[1]-4]).slice(0,4).concat([[p[3][0]-30,p[3][1]+40],[p[0][0]+20,p[0][1]+50]]),.7);c.fill();});
    shp(c,p,.7);stk(c,2,'#031019',.8);
    // трещины, губки, кораллы на камне
    const rr=rng(40+i);inside(c,()=>crv(c,p,true,.7),()=>{for(let k=0;k<7;k++){const x=p[1][0]+rr()*(p[3][0]-p[1][0]),y=p[1][1]+30+rr()*120;c.beginPath();c.moveTo(x,y);c.lineTo(x+(rr()-.5)*40,y+16+rr()*30);c.lineTo(x+(rr()-.5)*50,y+40+rr()*40);stk(c,1.6,'rgba(2,10,18,.7)');}
      for(let k=0;k<26;k++){const x=p[1][0]-20+rr()*(p[3][0]-p[1][0]+40),y=p[2][1]+rr()*60,r=3+rr()*9;c.fillStyle=['#3d2a3f','#2f3d2a','#4a3b2a','#21404a'][k%4];c.globalAlpha=.85;c.beginPath();c.ellipse(x,y,r,r*.7,0,0,TAU);c.fill();c.globalAlpha=1;
        c.fillStyle='rgba(150,210,225,.22)';c.beginPath();c.ellipse(x-r*.3,y-r*.3,r*.35,r*.22,0,0,TAU);c.fill();}
      for(let k=0;k<5;k++){const x=p[1][0]+rr()*(p[3][0]-p[1][0]),y=p[2][1]+10+rr()*30;for(let j=0;j<14;j++){const a=-Math.PI+j/13*Math.PI;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*14,y+Math.sin(a)*14);stk(c,1.1,'#06121c',.9);}c.fillStyle='#06121c';c.beginPath();c.arc(x,y,5,0,TAU);c.fill();}});});
  // горгонарии — веером
  const fan=(x,y,s,a,col)=>{const r=rng(Math.floor(x));const br=(x0,y0,ang,len,d)=>{if(d>5||len<6)return;const x1=x0+Math.cos(ang)*len,y1=y0+Math.sin(ang)*len;
    c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo((x0+x1)/2+(r()-.5)*len*.3,(y0+y1)/2,x1,y1);stk(c,Math.max(1,4.5-d*.8)*s,col,.9);
    br(x1,y1,ang-.32-r()*.2,len*.78,d+1);br(x1,y1,ang+.32+r()*.2,len*.78,d+1);};br(x,y,a,70*s,0);};
  fan(170,1600,1,-Math.PI/2-.1,'#5b2a4a');fan(880,1620,.9,-Math.PI/2+.12,'#2c5560');fan(520,1660,.7,-Math.PI/2,'#3d2e52');
  // мелкая рыба у рифа
  const rf=rng(3);for(let i=0;i<22;i++){const x=80+rf()*920,y=1380+rf()*220,s=6+rf()*5;c.fillStyle=rgba('#0d4b6d',.8);c.beginPath();c.ellipse(x,y,s,s*.42,0,0,TAU);c.fill();
    c.beginPath();c.moveTo(x+s*.9,y);c.lineTo(x+s*1.6,y-s*.5);c.lineTo(x+s*1.6,y+s*.5);c.closePath();c.fill();}
  // главная акула
  hammer(c,{x:236,y:960,s:8.1,ang:-.43});
  // взвесь
  const rp=rng(21);for(let i=0;i<260;i++){const x=rp()*W,y=rp()*H,r=rp()<.9?.8+rp()*1.6:3+rp()*5;c.fillStyle=`rgba(210,240,255,${r>3?.12:.25+rp()*.35})`;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}
  // пузыри справа (выдох)
  const rb=rng(8);for(let i=0;i<46;i++){const u=rb(),x=870+Math.sin(u*14)*40+rb()*90,y=1880-u*1750,r=3+rb()*rb()*30;
    c.fillStyle=RG(c,x,y,r*.2,r,[[0,'rgba(200,240,255,.05)'],[.75,'rgba(200,240,255,.12)'],[.92,'rgba(235,252,255,.75)'],[1,'rgba(235,252,255,0)']]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(x-r*.35,y-r*.38,Math.max(.8,r*.16),0,TAU);c.fill();}
  finP(c,t,{warm:'#7fd6c9',cool:'#06263f',ga:.1,vig:.35,bloom:.18});
  // маска: тёмная рамка с мягким внутренним краем, нос-карман снизу, блик на стекле
  c.save();const inn=()=>{c.roundRect(46,70,W-92,H-150,150);};
  for(let i=0;i<14;i++){c.beginPath();c.rect(-10,-10,W+20,H+20);c.roundRect(46+i*3,70+i*3,W-92-i*6,H-150-i*6,150-i*2);c.fillStyle=`rgba(2,6,10,${i===0?1:.07})`;c.fill('evenodd');}
  c.beginPath();c.rect(-10,-10,W+20,H+20);c.roundRect(46,70,W-92,H-150,150);c.fillStyle='#020509';c.fill('evenodd');
  c.fillStyle='#03080d';c.beginPath();c.moveTo(380,H);c.bezierCurveTo(400,1760,470,1716,540,1716);c.bezierCurveTo(610,1716,680,1760,700,H);c.fill();
  c.strokeStyle='rgba(120,170,200,.22)';c.lineWidth=3;c.beginPath();c.moveTo(392,H-20);c.bezierCurveTo(412,1770,476,1730,540,1730);c.bezierCurveTo(604,1730,668,1770,688,H-20);c.stroke();
  c.globalCompositeOperation='screen';c.fillStyle=LG(c,90,140,420,520,[[0,'rgba(255,255,255,.16)'],[1,'rgba(255,255,255,0)']]);c.beginPath();c.moveTo(70,260);c.lineTo(260,90);c.lineTo(330,90);c.lineTo(80,380);c.closePath();c.fill();
  c.restore();
};

/* =====================================================================================
   ЧЁРНАЯ ВДОВА спускается на нити к листу: макро, закатный свет сзади слева, сад размыт.
   ===================================================================================== */
PR.spider=(c,t)=>{
  // фон — той же рукой, что паук: тёмный сад, за ним закатное солнце плоскими кругами, листва массами по краям, боке — плоские диски
  c.fillStyle='#1a2010';c.fillRect(0,0,W,H);
  [[760,'#2a2c14'],[600,'#4a3c18'],[460,'#7a5a22'],[330,'#a8762c'],[210,'#d39a40']].forEach(([r,col])=>{c.fillStyle=col;c.beginPath();c.arc(230,560,r,0,TAU);c.fill();});
  const leafM=(x,y,rx,ry,a,col)=>{c.save();c.translate(x,y);c.rotate(a);c.beginPath();c.moveTo(-rx,0);c.quadraticCurveTo(0,-ry,rx,0);c.quadraticCurveTo(0,ry,-rx,0);c.fillStyle=col;c.fill();c.restore();};
  {const r=rng(4);const mass=(cx,cy,R,n,cols)=>{for(let i=0;i<n;i++){const a=r()*TAU,d=Math.sqrt(r())*R,x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d*.8,k=r();leafM(x,y,46+k*70,18+k*26,r()*3,cols[Math.floor(r()*cols.length)]);}};
    mass(1000,420,300,46,['#141b0c','#1d2711','#24311a']);mass(80,1150,320,50,['#141b0c','#1d2711','#24311a']);mass(980,1500,340,54,['#16200e','#223018','#2b3c1c']);mass(500,1880,380,46,['#101608','#182210']);
    mass(120,240,200,22,['#2a3416','#36421c']);}
  {const r=rng(9);for(let i=0;i<14;i++){const x=r()*W,y=r()*H*.7,rr=18+r()*46;c.fillStyle=`rgba(255,${200+r()*30|0},120,${.1+r()*.1})`;c.beginPath();c.arc(x,y,rr,0,TAU);c.fill();c.strokeStyle='rgba(255,225,170,.2)';c.lineWidth=2;c.stroke();}}
  // дальние нити паутины — тонко и плоско
  [[620,0,1080,420],[760,0,1080,210],[700,40,1080,520]].forEach(([a,b,cx,d])=>{c.beginPath();c.moveTo(a,b);c.lineTo(cx,d);stk(c,1.2,'rgba(255,230,190,.28)');});
  // ветка сверху
  const twig=[[-30,150],[180,128],[380,150],[560,168],[760,146],[960,120],[1110,104]];
  const [tl,tr]=tub(c,twig,34,20,6);c.fillStyle='#3a2a1e';c.fill();
  inside(c,()=>{tub(c,twig,34,20,6);},()=>{c.fillStyle='#1d150f';c.beginPath();crv(c,[[-30,166],[380,166],[760,160],[1110,116],[1110,200],[-30,200]],true,.5);c.fill();
    c.fillStyle='#6b4a2c';c.beginPath();crv(c,[[-30,136],[380,140],[760,134],[1110,100],[1110,90],[-30,120]],true,.5);c.fill();
    const rr=rng(2);for(let i=0;i<40;i++){const x=rr()*1100,y=110+rr()*60;c.beginPath();c.moveTo(x,y);c.lineTo(x+8+rr()*16,y+(rr()-.5)*4);stk(c,1.2,'rgba(20,12,8,.6)');}});
  tub(c,twig,34,20,6);stk(c,2.2,IK);
  // листик на ветке справа, не в фокусе
  shp(c,[[820,140],[900,70],[1010,40],[1070,60],[990,120]],.8);c.fillStyle='#3f5a1f';c.fill();inside(c,()=>crv(c,[[820,140],[900,70],[1010,40],[1070,60],[990,120]],true,.8),()=>{c.fillStyle='#5f7f2a';c.beginPath();crv(c,[[820,140],[900,70],[1010,40],[1000,70],[900,110]],true,.8);c.fill();});shp(c,[[820,140],[900,70],[1010,40],[1070,60],[990,120]],.8);stk(c,1.8,IK);
  // нить: от ветки к паутинным бородавкам
  const T0=[562,172],T1=[560,664];
  c.beginPath();c.moveTo(...T0);c.lineTo(...T1);stk(c,6,'rgba(255,210,150,.18)');
  c.beginPath();c.moveTo(...T0);c.lineTo(...T1);stk(c,2,'#fff4dc');
  [[561,330,3.2],[561,455,2.4],[560,560,2.8]].forEach(([x,y,r])=>{c.fillStyle='#fff6e0';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle='rgba(255,230,180,.25)';c.beginPath();c.arc(x,y,r*2.4,0,TAU);c.fill();});
  // ЛИСТ под пауком: виден под острым углом, верх освещён, дальняя половина темнее
  const leaf=[[972,1556],[880,1492],[760,1450],[620,1418],[470,1400],[330,1396],[210,1406],[120,1424],[170,1452],[290,1490],[430,1532],[580,1570],[730,1598],[860,1600]];
  // тень листа на дальнем фоне — нет; черешок
  c.beginPath();crv(c,[[972,1556],[1010,1600],[1040,1680],[1060,1800],[1076,1930]],false);stk(c,13,'#3d5a1e');stk(c,2,IK);
  shp(c,leaf,.9);c.fillStyle='#6f9a2a';c.fill();
  inside(c,()=>crv(c,leaf,true,.9),()=>{
    // дальняя половина (за срединной жилкой) темнее
    const mid=[[972,1556],[820,1508],[640,1470],[460,1448],[300,1432],[150,1424]];
    c.beginPath();crv(c,[...mid,[150,1380],[972,1380]],true,.6);c.fillStyle='#4a6d1c';c.fill();
    // закатный свет по ближней кромке
    c.beginPath();crv(c,[[972,1556],[860,1600],[730,1598],[580,1570],[430,1532],[290,1490],[170,1452],[290,1474],[430,1512],[580,1550],[730,1578],[860,1582]],true,.6);c.fillStyle='rgba(214,232,120,.55)';c.fill();
    // жилки
    c.beginPath();crv(c,mid,false,.8);stk(c,4,'#c7d88a',.75);
    for(let i=1;i<mid.length-1;i++){const p=mid[i];c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[0]-40,p[1]+40,p[0]-110,p[1]+64);stk(c,2,'#b6cc74',.6);
      c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[0]-34,p[1]-20,p[0]-96,p[1]-34);stk(c,1.6,'#2f4512',.55);}
    // тени от ног паука на листе — сходятся к кончикам лапок
    [[396,1418,-.3],[742,1424,.25],[238,1430,-.5],[905,1470,.4]].forEach(([x,y,a])=>{c.save();c.translate(x,y);c.rotate(a);c.fillStyle='rgba(20,30,8,.42)';c.beginPath();c.ellipse(-26,10,40,5,0,0,TAU);c.fill();c.restore();});
  });
  shp(c,leaf,.9);stk(c,2.4,IK);
  // зубчики по ближнему краю
  for(let i=2;i<12;i++){const p=leaf[i+0],q=leaf[i+1]||leaf[0];}
  // капля росы на листе
  {const x=640,y=1500,r=30;c.fillStyle='rgba(30,50,10,.35)';c.beginPath();c.ellipse(x+12,y+26,r*1.05,r*.32,0,0,TAU);c.fill();
    c.fillStyle=RG(c,x+6,y+6,2,r,[[0,'rgba(220,240,160,.65)'],[.7,'rgba(110,150,40,.55)'],[1,'rgba(40,60,15,.7)']]);c.beginPath();c.ellipse(x,y,r,r*.86,0,0,TAU);c.fill();
    c.fillStyle='rgba(255,226,160,.8)';c.beginPath();c.ellipse(x+8,y+10,r*.42,r*.2,.2,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.ellipse(x-11,y-12,r*.22,r*.14,-.5,0,TAU);c.fill();
    c.beginPath();c.ellipse(x,y,r,r*.86,0,0,TAU);stk(c,1.6,'rgba(30,45,10,.8)');}
  // ПАУК — вниз головой, к нам брюшком: на брюшке красные «песочные часы»
  const legs=[ // [точки сустав за суставом], толщина у тела → у кончика
    [[532,1032],[420,1132],[405,1150],[378,1272],[392,1392],[398,1420]],
    [[588,1032],[704,1122],[722,1142],[760,1258],[744,1372],[740,1406]],
    [[516,1014],[360,1062],[342,1074],[270,1156],[244,1300],[238,1330]],
    [[604,1014],[764,1052],[784,1064],[866,1136],[900,1300],[905,1336]],
    [[512,992],[414,926],[398,920],[334,962],[300,1034],[292,1060]],
    [[608,992],[706,922],[722,916],[790,952],[830,1018],[838,1044]],
    [[520,972],[420,880],[410,858],[428,720],[520,612],[552,592]],
    [[600,972],[700,880],[710,858],[692,720],[600,612],[568,592]]];
  const legW=[[15,13,12,10,7.5,5],[15,13,12,10,7.5,5],[14,12,11,9,7,5],[14,12,11,9,7,5],[12,11,10,8,6.5,4.6],[12,11,10,8,6.5,4.6],[15,13,12,10,7,5],[15,13,12,10,7,5]];
  const drawLeg=(L,Wd)=>{for(let j=0;j<L.length-1;j++){const a=L[j],b=L[j+1],w0=Wd[j],w1=Wd[j+1];
      const m=[(a[0]+b[0])/2+(b[1]-a[1])*.04,(a[1]+b[1])/2-(b[0]-a[0])*.04];
      tub(c,[a,m,b],w0,w1,4);c.fillStyle='#0b0b0e';c.fill();
      // контровой тёплый по левому краю, холодный блик по правому
      inside(c,()=>{tub(c,[a,m,b],w0,w1,4);},()=>{tub(c,[[a[0]-w0*.45,a[1]-w0*.15],[m[0]-w0*.42,m[1]-w0*.14],[b[0]-w1*.45,b[1]-w1*.15]],w0*.4,w1*.4,4);c.fillStyle='rgba(255,150,60,.75)';c.fill();
        tub(c,[[a[0]+w0*.18,a[1]-w0*.3],[b[0]+w1*.18,b[1]-w1*.3]],w0*.16,w1*.16,2);c.fillStyle='rgba(200,215,235,.35)';c.fill();});
      tub(c,[a,m,b],w0,w1,4);stk(c,1.6,'#000000');
      // волоски
      const r=rng(j*31+Math.floor(a[0]));for(let h=0;h<7;h++){const u=r(),x=a[0]+(b[0]-a[0])*u,y=a[1]+(b[1]-a[1])*u,ang=Math.atan2(b[1]-a[1],b[0]-a[0])+(r()<.5?-1:1)*.9;
        c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(ang)*(4+r()*5),y+Math.sin(ang)*(4+r()*5));stk(c,.9,'rgba(255,170,90,.5)');}
      // сустав
      c.fillStyle='#16161b';c.beginPath();c.arc(b[0],b[1],w1*.62,0,TAU);c.fill();c.fillStyle='rgba(255,160,80,.6)';c.beginPath();c.arc(b[0]-w1*.25,b[1]-w1*.2,w1*.2,0,TAU);c.fill();}};
  // задние ноги и ноги за брюшком — первыми
  [6,7,4,5].forEach(i=>drawLeg(legs[i],legW[i]));
  // брюшко
  const AB=[560,800],ar=118,ab=136;
  c.save();c.translate(AB[0],AB[1]);c.rotate(-.04);
  const abd=()=>{c.ellipse(0,0,ar,ab,0,0,TAU);};
  c.beginPath();abd();c.fillStyle='#0a0a0d';c.fill();
  inside(c,abd,()=>{
    // отражение неба — широкая дуга сверху слева
    c.fillStyle=LG(c,-ar,-ab,ar*.4,ab*.2,[[0,'rgba(160,170,190,.55)'],[.55,'rgba(70,74,88,.35)'],[1,'rgba(20,20,24,0)']]);c.beginPath();c.ellipse(-ar*.18,-ab*.22,ar*.82,ab*.72,-.3,0,TAU);c.fill();
    c.fillStyle='#0a0a0d';c.beginPath();c.ellipse(ar*.12,ab*.1,ar*.82,ab*.8,-.3,0,TAU);c.fill();
    // тёплый контровой слева, холодный справа
    c.beginPath();c.ellipse(0,0,ar,ab,0,0,TAU);c.ellipse(9,4,ar,ab,0,0,TAU);c.fillStyle='rgba(255,140,50,.9)';c.fill('evenodd');
    c.beginPath();c.ellipse(0,0,ar,ab,0,0,TAU);c.ellipse(-5,-3,ar,ab,0,0,TAU);c.fillStyle='rgba(170,190,220,.45)';c.fill('evenodd');
    // «песочные часы»
    const hg=['M',-34,-62,'C',-12,-60,12,-60,34,-62,'C',22,-40,10,-18,6,-4,'C',10,10,22,34,36,60,'C',12,64,-12,64,-36,60,'C',-22,34,-10,10,-6,-4,'C',-10,-18,-22,-40,-34,-62,'Z'];
    c.beginPath();pa(c,hg,0,10);c.fillStyle='#d8261b';c.fill();
    inside(c,()=>pa(c,hg,0,10),()=>{c.fillStyle='#8f140e';c.beginPath();c.rect(4,-70,60,150);c.fill();c.fillStyle='#ff6a4a';c.beginPath();c.ellipse(-16,-34,10,18,.2,0,TAU);c.fill();});
    c.beginPath();pa(c,hg,0,10);stk(c,1.6,'#3a0906');
    // острый блик
    c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.ellipse(-52,-74,15,8,-.7,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(-30,-98,6,3.5,-.7,0,TAU);c.fill();});
  c.beginPath();abd();stk(c,2.2,'#000');
  // паутинные бородавки сверху
  c.fillStyle='#16161a';c.beginPath();c.ellipse(0,-ab+6,13,10,0,0,TAU);c.fill();stk(c,1.4,'#000');
  c.restore();
  // стебелёк и головогрудь
  c.fillStyle='#0b0b0e';c.beginPath();c.ellipse(560,938,16,14,0,0,TAU);c.fill();
  const CT=[560,1000];c.beginPath();c.ellipse(CT[0],CT[1],64,74,0,0,TAU);c.fillStyle='#0c0c10';c.fill();
  inside(c,()=>c.ellipse(CT[0],CT[1],64,74,0,0,TAU),()=>{c.beginPath();c.ellipse(CT[0],CT[1],64,74,0,0,TAU);c.ellipse(CT[0]+7,CT[1]+3,64,74,0,0,TAU);c.fillStyle='rgba(255,140,50,.85)';c.fill('evenodd');
    // стернум — сердечком, чуть светлее
    c.fillStyle='#1b1b22';c.beginPath();c.moveTo(560,958);c.bezierCurveTo(600,960,606,1010,560,1046);c.bezierCurveTo(514,1010,520,960,560,958);c.fill();
    c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(536,962,9,4.5,-.6,0,TAU);c.fill();});
  c.beginPath();c.ellipse(CT[0],CT[1],64,74,0,0,TAU);stk(c,2,'#000');
  // передние ноги поверх
  [2,3,0,1].forEach(i=>drawLeg(legs[i],legW[i]));
  // хелицеры и педипальпы
  [[-1],[1]].forEach(([k])=>{tub(c,[[560+k*16,1062],[560+k*20,1084],[560+k*14,1100]],12,7,3);c.fillStyle='#101014';c.fill();stk(c,1.4,'#000');
    tub(c,[[560+k*36,1050],[560+k*56,1082],[560+k*50,1112],[560+k*40,1126]],10,7,3);c.fillStyle='#0d0d11';c.fill();stk(c,1.4,'#000');
    c.fillStyle='rgba(255,150,60,.7)';c.beginPath();c.arc(560+k*52-2,1090,2.5,0,TAU);c.fill();});
  finP(c,t,{warm:'#ffb35c',cool:'#203a20',ga:.12,vig:.42,bloom:.2});
};

/* =====================================================================================
   ТОНИ СОПРАНО: утро, задний двор в Нью-Джерси, бассейн с утками. Тони в халате кормит уток.
   Окружение важнее: дом, патио, шезлонги, газета на столе, деревья, отражения в воде.
   ===================================================================================== */
PR.tonypool=(c,t)=>{
  const cam=C3([-40,-135,-190],[40,-95,900],1180);
  const P=(x,y,z)=>cam.P(x,y,z);
  const SUN=[-.62,-.48,.62];             // солнце слева спереди, низкое
  // небо
  c.fillStyle=LG(c,0,0,0,900,[[0,'#7fa9c9'],[.55,'#b9cfdc'],[1,'#f2dcc0']]);c.fillRect(0,0,W,H);
  // дальние деревья (за домом) — массивами крон, освещены слева
  const crown=(x,y,r,seed,cols,a=1)=>{const rr=rng(seed),pts=[];for(let i=0;i<14;i++){const an=i/14*TAU,k=.72+rr()*.38;pts.push([x+Math.cos(an)*r*k,y+Math.sin(an)*r*k*.82]);}
    c.save();c.globalAlpha=a;shp(c,pts,.9);c.fillStyle=cols[1];c.fill();
    inside(c,()=>crv(c,pts,true,.9),()=>{const lp=[];for(let i=0;i<10;i++){const an=Math.PI*.55+i/10*Math.PI*.95,k=.6+rr()*.45;lp.push([x-r*.18+Math.cos(an)*r*k,y-r*.12+Math.sin(an)*r*k*.8]);}
      shp(c,lp,.9);c.fillStyle=cols[0];c.fill();
      for(let i=0;i<9;i++){const px=x+(rr()-.5)*r*1.4,py=y+(rr()-.3)*r*1.1;c.fillStyle=cols[2];c.beginPath();c.ellipse(px,py,r*(.12+rr()*.14),r*(.08+rr()*.1),rr()*3,0,TAU);c.fill();}});
    c.restore();};
  const TC=['#5f7d3a','#2f4a26','#223a1f'];
  [[60,420,240,1],[290,360,230,2],[540,330,250,3],[800,370,240,4],[1030,430,230,5],[-60,560,220,6],[1120,600,210,7]].forEach(([x,y,r,s])=>crown(x,y,r,s,['#86a2b3','#6f8ea3','#62829a'],.55));
  [[120,560,190,11],[420,500,200,12],[700,520,210,13],[960,560,180,14]].forEach(([x,y,r,s])=>crown(x,y,r,s,TC,1));
  // ДОМ: фасад на z=1700, x -620…640, высота 640; крыша
  const HZ=1700;
  const q=(pts,col)=>{fq(c,cam,pts,col);};
  const ql=(pts,col,w=2)=>{const p=pj(cam,pts);if(!p)return;PP(c,p);c.fillStyle=col;c.fill();stk(c,w,IK,.9);};
  // крыша
  ql([[-680,-640,HZ+10],[700,-640,HZ+10],[560,-860,HZ+260],[-540,-860,HZ+260]],'#4b4f5a',2.2);
  {const p=pj(cam,[[-680,-640,HZ+10],[700,-640,HZ+10],[560,-860,HZ+260],[-540,-860,HZ+260]]);if(p)inside(c,()=>PP(c,p),()=>{for(let i=0;i<9;i++){const k=i/9;const a=P(-680+k*0,-640-k*220,HZ+10+k*250),b=P(700,-640-k*220,HZ+10+k*250);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,1.2,'#2f323a',.6);}});}
  // фасад
  ql([[-640,0,HZ],[640,0,HZ],[640,-650,HZ],[-640,-650,HZ]],'#d8c4a4',2.2);
  {const p=pj(cam,[[-640,0,HZ],[640,0,HZ],[640,-650,HZ],[-640,-650,HZ]]);if(p)inside(c,()=>PP(c,p),()=>{
    for(let y=-20;y>-650;y-=22){const a=P(-640,y,HZ),b=P(640,y,HZ);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,1,'#b8a281',.7);}
    // тень от свеса крыши — жёсткая
    q([[-640,-560,HZ],[640,-560,HZ],[640,-650,HZ],[-640,-650,HZ]],'rgba(80,60,50,.45)');
    // каменный цоколь
    q([[-640,0,HZ],[640,0,HZ],[640,-110,HZ],[-640,-110,HZ]],'#b49a7a');});}
  // окна второго этажа и раздвижная дверь
  const win=(x0,x1,y0,y1,refl)=>{const pts=[[x0,y0,HZ-1],[x1,y0,HZ-1],[x1,y1,HZ-1],[x0,y1,HZ-1]];const p=pj(cam,pts);if(!p)return;
    PP(c,p);c.fillStyle='#f4efe6';c.fill();stk(c,1.6,IK,.8);
    const f=6;const ip=pj(cam,[[x0+f,y0-f,HZ-2],[x1-f,y0-f,HZ-2],[x1-f,y1+f,HZ-2],[x0+f,y1+f,HZ-2]]);PP(c,ip);c.fillStyle=LG(c,ip[0][0],ip[2][1],ip[1][0],ip[0][1],[[0,'#9dc0d6'],[.5,'#5b7f98'],[1,'#2f4a5e']]);c.fill();
    inside(c,()=>PP(c,ip),()=>{c.fillStyle='rgba(255,255,255,.35)';const a=P(x0+f,y1+f,HZ-2),b=P(x0+(x1-x0)*.45,y1+f,HZ-2),d=P(x0+f,y0-f,HZ-2);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(d[0]+(b[0]-a[0])*.2,d[1]);c.lineTo(d[0],d[1]);c.fill();});
    const m1=P((x0+x1)/2,y0-f,HZ-2),m2=P((x0+x1)/2,y1+f,HZ-2);c.beginPath();c.moveTo(m1[0],m1[1]);c.lineTo(m2[0],m2[1]);stk(c,3,'#f4efe6');};
  [-520,-300,-80,140,360].forEach(x=>win(x,x+150,-560+150,-560+30-0,0));
  [-520,-300].forEach(x=>win(x,x+150,-150,-380));win(250,560,-110,-400);
  // широкая стеклянная дверь в центре
  win(-120,190,-8,-330);
  // ПАТИО: плитка травертин, тени длинные вправо
  const DECK=[[-1100,0,-100],[1100,0,-100],[1100,0,HZ],[-1100,0,HZ]];
  q(DECK,'#d9c9ae');
  {const p=pj(cam,DECK);inside(c,()=>PP(c,p),()=>{for(let x=-1100;x<=1100;x+=60){const a=P(x,0,-100),b=P(x,0,HZ);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,1.1,'#b9a888',.6);}
    for(let z=-100;z<=HZ;z+=60){const a=P(-1100,0,z),b=P(1100,0,z);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,1.1,'#b9a888',.6);}
    // тень дома на патио
    q([[-640,0,HZ],[640,0,HZ],[760,0,HZ-260],[-520,0,HZ-260]],'rgba(70,55,40,.28)');});}
  // газон по краям
  q([[-1500,1,-100],[-1100,1,-100],[-1100,1,HZ],[-1500,1,HZ]],'#5d7f2f');q([[1100,1,-100],[1500,1,-100],[1500,1,HZ],[1100,1,HZ]],'#5d7f2f');
  // мебель: два шезлонга слева, стол с зонтом и газетой справа у дома
  const box=(x0,x1,y0,y1,z0,z1,top,side,front)=>{q([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],top);q([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]],front);
    q([[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0]],side);};
  const lounger=(x,z)=>{// рама и подушка
    ql([[x,-34,z],[x+70,-34,z],[x+70,-34,z+150],[x,-34,z+150]],'#f1ece2',1.6);
    ql([[x,-34,z+150],[x+70,-34,z+150],[x+70,-96,z+200],[x,-96,z+200]],'#e8e1d2',1.6);
    // тень от шезлонга — вправо-назад
    q([[x+70,-1,z],[x+130,-1,z+60],[x+130,-1,z+260],[x+70,-1,z+200]],'rgba(70,55,40,.3)');
    [[x+4,z+6],[x+66,z+6],[x+4,z+146],[x+66,z+146]].forEach(([lx,lz])=>{ql([[lx,0,lz],[lx+3,0,lz],[lx+3,-34,lz],[lx,-34,lz]],'#c9c2b4',1);});};
  lounger(-820,620);lounger(-700,860);
  // стол
  {const tx=560,tz=1380;ql([[tx-6,0,tz],[tx+6,0,tz],[tx+6,-72,tz],[tx-6,-72,tz]],'#3a3a40',1);
    const top=[];for(let i=0;i<20;i++){const a=i/20*TAU;top.push(P(tx+Math.cos(a)*70,-74,tz+Math.sin(a)*70));}PP(c,top);c.fillStyle='#e9e4da';c.fill();stk(c,1.8,IK);
    // газета «The Star-Ledger» — сложена
    const np=pj(cam,[[tx-40,-75,tz-30],[tx+20,-75,tz-44],[tx+30,-75,tz+4],[tx-30,-75,tz+18]]);PP(c,np);c.fillStyle='#f2efe6';c.fill();stk(c,1.2,IK);
    inside(c,()=>PP(c,np),()=>{for(let i=0;i<6;i++){c.fillStyle='rgba(40,40,40,.5)';const a=P(tx-30+i*3,-75.5,tz-24+i*7),b=P(tx+14+i*3,-75.5,tz-36+i*7);c.fillRect(a[0],a[1],b[0]-a[0],2);}});
    // зонт сложен
    ql([[tx-3,-74,tz],[tx+3,-74,tz],[tx+3,-300,tz],[tx-3,-300,tz]],'#5a5f66',1);
    const u1=P(tx,-300,tz),u2=P(tx,-150,tz);c.beginPath();c.moveTo(u1[0],u1[1]);c.quadraticCurveTo(u1[0]-16,(u1[1]+u2[1])/2,u2[0]-4,u2[1]);c.lineTo(u2[0]+4,u2[1]);c.quadraticCurveTo(u1[0]+16,(u1[1]+u2[1])/2,u1[0],u1[1]);c.fillStyle='#2d4a5e';c.fill();stk(c,1.6,IK);
    // стулья
    [[tx-130,tz+20],[tx+90,tz+90]].forEach(([x,z])=>{box(x,x+50,-44,-46,z,z+50,'#f0ebe1','#cfc8ba','#ddd6c8');ql([[x,-46,z+50],[x+50,-46,z+50],[x+50,-104,z+54],[x,-104,z+54]],'#f0ebe1',1.4);});}
  // гриль у дома
  box(-420,-330,-90,-92,1540,1600,'#2b2e34','#1c1e22','#33363d');
  // кусты у фасада
  [[-560,1640],[-300,1650],[80,1660],[420,1650]].forEach(([x,z],i)=>{const p=P(x,-40,z);crown(p[0],p[1],34*p[3]*1.6,40+i,['#6f8f3a','#365a28','#2a4a20'],1);});
  // БАССЕЙН: внутренний прямоугольник x -300…280, z 140…1180, вода y=+14
  const PX0=-300,PX1=280,PZ0=140,PZ1=1180,WY=14;
  // бортик (копинг)
  const cop=24;q([[PX0-cop,-2,PZ0-cop],[PX1+cop,-2,PZ0-cop],[PX1+cop,-2,PZ1+cop],[PX0-cop,-2,PZ1+cop]],'#efe6d4');
  // внутренние стенки (видны дальняя и левая, правая — немного)
  q([[PX0,-2,PZ1],[PX1,-2,PZ1],[PX1,WY,PZ1],[PX0,WY,PZ1]],'#1f6f9a');
  q([[PX0,-2,PZ0],[PX0,-2,PZ1],[PX0,WY,PZ1],[PX0,WY,PZ0]],'#2a83ad');
  // полоса мозаики у воды
  q([[PX0,-2,PZ1],[PX1,-2,PZ1],[PX1,6,PZ1],[PX0,6,PZ1]],'#1b3f7a');q([[PX0,-2,PZ0],[PX0,-2,PZ1],[PX0,6,PZ1],[PX0,6,PZ0]],'#22508f');
  // вода
  const WAT=[[PX0,WY,PZ0],[PX1,WY,PZ0],[PX1,WY,PZ1],[PX0,WY,PZ1]];const wp=pj(cam,WAT);
  PP(c,wp);c.fillStyle=LG(c,0,wp[2][1],0,wp[0][1],[[0,'#4fb6d6'],[.35,'#2aa0c9'],[1,'#13719f']]);c.fill();
  inside(c,()=>PP(c,wp),()=>{
    // отражения дома и деревьев (перевёрнуто, с рябью) — дальняя часть
    const y0=wp[2][1];c.save();c.globalAlpha=.32;c.translate(0,2*y0);c.scale(1,-1);c.beginPath();c.rect(0,y0-260,W,260);c.clip();
    c.fillStyle='#d8c4a4';const fa=pj(cam,[[-640,0,HZ],[640,0,HZ],[640,-650,HZ],[-640,-650,HZ]]);PP(c,fa);c.fill();c.restore();
    // каустика на дне — сеть светлых линий (ближе — крупнее)
    const rc=rng(17);c.save();c.globalCompositeOperation='screen';
    for(let z=PZ0;z<PZ1;z+=34){for(let x=PX0;x<PX1;x+=34){const a=P(x+rc()*20,WY+40,z+rc()*20),b=P(x+30+rc()*20,WY+40,z+rc()*24),d=P(x+10+rc()*20,WY+40,z+30+rc()*20);
      c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2,(a[1]+b[1])/2-4*a[3],b[0],b[1]);c.quadraticCurveTo((b[0]+d[0])/2+3*a[3],(b[1]+d[1])/2,d[0],d[1]);stk(c,Math.max(1,2.2*a[3]),'rgba(190,245,255,.42)');}}
    c.restore();
    // блики солнца на ряби
    const rs=rng(23);for(let i=0;i<140;i++){const z=PZ0+rs()*(PZ1-PZ0),x=PX0+rs()*(PX1-PX0),p=P(x,WY,z);c.fillStyle=`rgba(255,250,235,${.35+rs()*.5})`;c.beginPath();c.ellipse(p[0],p[1],(3+rs()*7)*p[3],1.1*p[3],0,0,TAU);c.fill();}
    // тень бортика на воде слева (солнце слева)
    q([[PX0,WY,PZ0],[PX0+50,WY,PZ0],[PX0+50,WY,PZ1],[PX0,WY,PZ1]],'rgba(10,50,80,.28)');
  });
  // контур бортика
  {const p=pj(cam,[[PX0-cop,-2,PZ0-cop],[PX1+cop,-2,PZ0-cop],[PX1+cop,-2,PZ1+cop],[PX0-cop,-2,PZ1+cop]]);PP(c,p);stk(c,2,IK,.85);
   const ip=pj(cam,[[PX0,-2,PZ0],[PX1,-2,PZ0],[PX1,-2,PZ1],[PX0,-2,PZ1]]);PP(c,ip);stk(c,1.6,IK,.8);}
  // лестница в бассейн — хром, дальний левый угол
  [[PX0+60,PZ1-10],[PX0+130,PZ1-10]].forEach(([x,z])=>{const a=P(x,-2,z+30),b=P(x,-70,z+30),d=P(x,-82,z+4),e=P(x,WY+40,z-6);
    c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.quadraticCurveTo(d[0],d[1]-6,d[0],d[1]);c.lineTo(e[0],e[1]);stk(c,5.5*a[3],'#2b3036');stk(c,2.2*a[3],'#e8eef2');});
  // УТКИ: утка и семь утят — плывут к Тони, клин ряби за каждой
  const duck=(x,z,s,head,body,lead)=>{const p=P(x,WY,z),k=p[3]*s;
    c.save();c.translate(p[0],p[1]);
    // рябь клином
    for(let i=1;i<4;i++){c.beginPath();c.moveTo(-6*k,0);c.lineTo((-22-i*16)*k,(i*5)*k);stk(c,1.6,'rgba(230,250,255,.55)');c.beginPath();c.moveTo(-6*k,1*k);c.lineTo((-22-i*16)*k,(-i*3)*k);stk(c,1.2,'rgba(230,250,255,.35)');}
    // отражение
    c.fillStyle='rgba(20,60,80,.3)';c.beginPath();c.ellipse(0,4*k,16*k,4*k,0,0,TAU);c.fill();
    // тело
    c.beginPath();c.moveTo(-15*k,0);c.bezierCurveTo(-16*k,-9*k,-4*k,-12*k,8*k,-9*k);c.bezierCurveTo(14*k,-7*k,16*k,-2*k,14*k,1*k);c.lineTo(-15*k,1*k);c.closePath();c.fillStyle=body[0];c.fill();
    c.fillStyle=body[1];c.beginPath();c.moveTo(-15*k,0);c.bezierCurveTo(-12*k,-5*k,0,-5*k,10*k,-3*k);c.lineTo(14*k,1*k);c.lineTo(-15*k,1*k);c.fill();
    c.beginPath();c.moveTo(-15*k,0);c.bezierCurveTo(-16*k,-9*k,-4*k,-12*k,8*k,-9*k);c.bezierCurveTo(14*k,-7*k,16*k,-2*k,14*k,1*k);c.lineTo(-15*k,1*k);stk(c,1.3,IK);
    // голова
    c.beginPath();c.arc(10*k,-15*k,4.4*k,0,TAU);c.fillStyle=head;c.fill();stk(c,1.2,IK);
    c.beginPath();c.moveTo(13*k,-15.5*k);c.lineTo(19*k,-14*k);c.lineTo(13.6*k,-13*k);c.fillStyle='#d8a23a';c.fill();
    c.fillStyle='#111';c.beginPath();c.arc(11.4*k,-16*k,.9*k,0,TAU);c.fill();
    c.restore();};
  duck(30,360,1.9,'#2f6b3a',['#8a8478','#5a544c']);           // селезень (зелёная голова)
  duck(-60,520,1.75,'#7a5a3a',['#8c6d4c','#5c452e']);         // утка
  [[-150,600],[-120,650],[-196,660],[-160,710],[-226,720],[-190,770],[-120,760]].forEach(([x,z])=>duck(x,z,.9,'#6b5a2c',['#8f7a3e','#5e4f27']));
  // ТОНИ: стоит на правом бортике, лицом к уткам (влево), белый халат нараспашку, майка, тёмные шорты, шлёпанцы
  {const fx=330,fz=560,base=P(fx,-2,fz),u=base[3];const X0=base[0],Y0=base[1];
    // тень на бортике и патио — вправо-назад
    c.fillStyle='rgba(60,45,30,.38)';c.beginPath();const sh1=P(fx+30,-1,fz+20),sh2=P(fx+150,-1,fz+220);c.moveTo(X0-24*u,Y0);c.lineTo(X0+28*u,Y0);c.lineTo(sh2[0]+30*u,sh2[1]);c.lineTo(sh2[0]-10*u,sh2[1]-6*u);c.fill();
    c.save();c.translate(X0,Y0);c.scale(u,u);c.lineJoin='round';
    const S={lw:2.2/u};
    const fillP=(a,col,w=1)=>{c.beginPath();pa(c,a);c.fillStyle=col;c.fill();if(w)stk(c,S.lw*w,IK);};
    const clipP=(a,fn)=>{c.save();c.beginPath();pa(c,a);c.clip();fn();c.restore();};
    const SK='#c99a7e',SKs='#8a5e4e',SKd='#5e3d36',ROB='#f1ede4',ROBs='#b9c0cc',ROBd='#8b93a3',TANK='#f6f4ee',SHO='#232a3a';
    // ноги (босые, крепкие), шлёпанцы
    fillP(['M',-14,0,'L',-6,0,'C',-5,-20,-4,-44,-6,-70,'L',-20,-70,'C',-20,-44,-17,-20,-14,0,'Z'],SK);
    fillP(['M',6,0,'L',15,0,'C',16,-22,17,-46,16,-70,'L',1,-70,'C',2,-46,4,-22,6,0,'Z'],SKs);
    clipP(['M',-14,0,'L',-6,0,'C',-5,-20,-4,-44,-6,-70,'L',-20,-70,'C',-20,-44,-17,-20,-14,0,'Z'],()=>{c.fillStyle=SKs;c.fillRect(-11,-80,12,90);});
    fillP(['M',-24,2,'C',-24,-3,-4,-4,-2,0,'C',-2,3,-22,4,-24,2,'Z'],'#1b1b1e');fillP(['M',0,2,'C',0,-3,19,-4,20,0,'C',20,3,2,4,0,2,'Z'],'#1b1b1e');
    // шорты
    fillP(['M',-24,-66,'L',18,-66,'L',20,-92,'L',-25,-92,'Z'],SHO);
    // майка-алкоголичка на животе
    const tank=['M',-28,-90,'C',-34,-110,-34,-132,-26,-150,'L',20,-150,'C',27,-132,26,-110,21,-90,'Z'];fillP(tank,TANK);
    clipP(tank,()=>{c.fillStyle='#c9ccd2';c.beginPath();c.moveTo(4,-150);c.bezierCurveTo(16,-130,18,-108,12,-90);c.lineTo(30,-90);c.lineTo(30,-150);c.fill();
      c.fillStyle='#e4e6ea';c.beginPath();c.ellipse(-14,-120,8,14,.2,0,TAU);c.fill();});
    // халат: левая (к нам) пола и рукав, правая пола за спиной
    const robeB=['M',22,-150,'C',36,-140,38,-110,36,-62,'L',22,-58,'C',24,-90,22,-120,16,-146,'Z'];fillP(robeB,ROBd);
    const robe=['M',-26,-172,'C',-40,-160,-46,-130,-46,-100,'C',-46,-84,-44,-66,-42,-52,'L',-22,-56,'C',-26,-80,-30,-110,-26,-150,'Z'];fillP(robe,ROB);
    clipP(robe,()=>{c.fillStyle=ROBs;c.beginPath();c.moveTo(-34,-160);c.bezierCurveTo(-30,-120,-30,-90,-26,-56);c.lineTo(-20,-56);c.lineTo(-20,-160);c.fill();
      for(let i=0;i<5;i++){c.beginPath();c.moveTo(-42+i*3,-140+i*8);c.quadraticCurveTo(-40+i*3,-110+i*6,-42+i*2,-66+i*2);stk(c,.9,ROBs,.8);}});
    // пояс халата свисает
    fillP(['M',-30,-96,'L',-26,-96,'L',-24,-60,'L',-28,-58,'Z'],ROBs,.8);
    // рука ближняя: тянется вперёд-вниз, крошит хлеб уткам
    const armA=[[-28,-160],[-46,-132],[-62,-112]];
    tub(c,armA,24,20,5);c.fillStyle=ROB;c.fill();stk(c,S.lw,IK);
    tub(c,[[-60,-114],[-76,-100],[-88,-92]],15,12,4);c.fillStyle=SK;c.fill();stk(c,S.lw,IK);
    c.fillStyle=SK;c.beginPath();c.ellipse(-92,-90,8,6,.4,0,TAU);c.fill();stk(c,S.lw,IK);
    // крошки
    const rc=rng(5);for(let i=0;i<9;i++){c.fillStyle='#e8d6ae';c.beginPath();c.arc(-96-rc()*30,-80+rc()*70,1.6+rc()*1.4,0,TAU);c.fill();}
    // дальняя рука с ломтём хлеба
    tub(c,[[16,-150],[26,-126],[22,-104]],18,15,4);c.fillStyle=ROBd;c.fill();stk(c,S.lw,IK);
    tub(c,[[20,-106],[10,-96],[0,-94]],12,11,3);c.fillStyle=SKs;c.fill();stk(c,S.lw,IK);
    fillP(['M',-8,-104,'L',8,-106,'L',10,-90,'L',-6,-88,'Z'],'#e9d3a4',.8);
    // шея и голова (профиль влево): лысеющая, тёмные короткие волосы по бокам и сзади
    fillP(['M',-12,-170,'C',-14,-178,-12,-186,-10,-190,'L',8,-190,'C',10,-182,12,-176,12,-168,'Z'],SKs);
    const head=['M',-18,-196,'C',-22,-202,-22,-212,-20,-218,'C',-22,-222,-23,-225,-22,-229,'C',-20,-238,-14,-246,-4,-248,'C',8,-250,18,-242,20,-230,'C',21,-220,18,-208,12,-196,'C',6,-190,-2,-188,-8,-189,'C',-12,-190,-16,-192,-18,-196,'Z'];
    fillP(head,SK);
    clipP(head,()=>{c.fillStyle=SKs;c.beginPath();c.moveTo(-2,-250);c.bezierCurveTo(4,-236,6,-220,2,-188);c.lineTo(30,-188);c.lineTo(30,-250);c.fill();
      c.fillStyle='#1d1715';c.beginPath();c.moveTo(4,-236);c.bezierCurveTo(12,-238,20,-232,21,-222);c.bezierCurveTo(20,-212,16,-204,12,-198);c.bezierCurveTo(10,-210,6,-222,4,-236);c.fill();
      c.fillStyle=SKd;c.beginPath();c.ellipse(-12,-222,6,3,0,0,TAU);c.fill();
      c.fillStyle='rgba(255,235,215,.35)';c.beginPath();c.ellipse(-8,-242,7,3,-.3,0,TAU);c.fill();});
    fillP(head,null);
    // ухо, бровь, глаз, нос, рот
    fillP(['M',3,-226,'C',8,-228,10,-220,8,-214,'C',6,-212,4,-214,3,-216,'Z'],SKs,.8);
    c.beginPath();c.moveTo(-21,-226);c.lineTo(-12,-228);stk(c,2.2,'#2a1c18');
    c.beginPath();c.moveTo(-19,-222);c.lineTo(-14,-222.5);stk(c,1.4,IK);
    c.beginPath();c.moveTo(-22,-218);c.lineTo(-26,-210);c.lineTo(-21,-208);stk(c,1.6,IK);
    c.beginPath();c.moveTo(-21,-202);c.lineTo(-14,-202.6);stk(c,1.4,IK);
    // контровой — тёплый по переднему краю
    c.save();c.globalAlpha=.8;c.beginPath();pa(c,head);c.clip();c.beginPath();pa(c,head);pa(c,head,1.6,.4);c.fillStyle='#ffd7a8';c.fill('evenodd');c.restore();
    c.restore();}
  // передний план: край бортика у камеры и угол шезлонга — глубина
  finP(c,t,{warm:'#ffb36b',cool:'#2b4a6b',ga:.12,vig:.38,bloom:.16});
};


// проекция многоугольника с обрезкой по ближней плоскости камеры (чтобы пол у ног не пропадал)
function pjc(cam,pts,near=8){const o=cam.o,cy=Math.cos(o.yaw||0),sy=Math.sin(o.yaw||0),cp=Math.cos(o.pitch||0),sp=Math.sin(o.pitch||0),cr=Math.cos(o.roll||0),sr=Math.sin(o.roll||0),f=o.f||1500;
  const cs=pts.map(([x,y,z])=>{const X=x-o.x,Y=y-o.y,Z=z-o.z,x1=X*cy-Z*sy,z1=X*sy+Z*cy,y2=Y*cp-z1*sp,z2=Y*sp+z1*cp;return [x1*cr-y2*sr,x1*sr+y2*cr,z2];});
  const out=[];for(let i=0;i<cs.length;i++){const a=cs[i],b=cs[(i+1)%cs.length],ina=a[2]>=near,inb=b[2]>=near;
    if(ina)out.push(a);if(ina!==inb){const k=(near-a[2])/(b[2]-a[2]);out.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,near]);}}
  if(out.length<3)return null;return out.map(([x,y,z])=>[W/2+f*x/z,H/2+f*y/z,z,f/z]);}
/* =====================================================================================
   ТОНИ СОПРАНО у Satriale's ночью: мясная лавка, Тони за столиком на тротуаре.
   Улица и человек — одной рукой, как принятый вип-кадр nightB: плоские тона, жёсткие тени, тонкий контур.
   Свет: холодный фонарь слева (ключ), тёплая витрина сзади (контровой). Глубина — цветом, без размытия.
   ===================================================================================== */
const TONY_HEAD=['M',-3.4,.5,'L',3.4,.5,'C',5.8,.3,7.8,-1.6,8.8,-3.9,'C',9.8,-6.2,10.2,-8.6,10.3,-11,'C',10.5,-13.8,10.3,-16,9.9,-18,'C',9.1,-23.4,5.2,-26,.2,-26,'C',-4.8,-26,-8.9,-23.4,-9.7,-18,'C',-10.1,-16,-10.3,-13.8,-10.1,-11,'C',-10,-8.6,-9.6,-6.2,-8.6,-3.9,'C',-7.6,-1.6,-5.8,.3,-3.4,.5,'Z'];
function tonyHair(c,S){[1,-1].forEach(k=>{const hp=['M',k*9.9,-18.4,'C',k*10.3,-15.6,k*10.5,-13.2,k*10.4,-10.8,'L',k*9.1,-11,'C',k*9.3,-13.4,k*9.2,-15.4,k*8.8,-17.2,'C',k*8.2,-19.4,k*7.2,-20.8,k*5.8,-21.9,'C',k*7.8,-21.6,k*9.3,-20.4,k*9.9,-18.4,'Z'];
  gP(c,hp);c.fillStyle=k<0?'#3a2e28':'#1c1614';c.fill();gP(c,hp);gInk(c,S,null,.6);});}
function tonyN(c,S,P){const F=P.F,ty=P.ty,jk={c:'#2c2724',s:'#171413',d:'#0b0909'},sh='#d6cfc1',shS='#867e72';
  c.save();c.scale(1.16,1);gTorsoN(c,S,{...P,cx:.4},jk);c.restore();
  // кожа куртки: блики от фонаря (холодные) и витрины (тёплые)
  gLine(c,S,['M',-24,18,'C',-22,26,-21.6,34,-22,ty-2],.9,'rgba(150,175,215,.55)');gLine(c,S,['M',-18,12,'C',-15,16,-13.6,22,-13.4,30],.6,'rgba(150,175,215,.4)');
  gLine(c,S,['M',25.6,16,'C',26.6,24,26.8,32,26.6,ty-2],.9,'rgba(255,200,130,.55)');
  // рубашка с открытым воротом
  const vee=['M',-7.6,4.4,'L',-.6,21,'L',6.6,4.4,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',.2,3,'L',9,3,'L',9,24,'L',0,24,'Z']);c.fill();
    c.fillStyle=rgba(F.ss,.9);gP(c,['M',-4.6,4,'L',3.6,4,'L',-.4,12.6,'Z']);c.fill();});
  const colL=['M',-7.6,4,'L',-13.2,11.8,'L',-6.8,14.4,'L',-3.4,9.4,'Z'],colR=['M',6.6,4,'L',12.2,11.8,'L',5.8,14.4,'L',2.4,9.4,'Z'];gP(c,colL);gInk(c,S,sh,.8);gP(c,colR);gInk(c,S,shS,.8);
  gLine(c,S,['M',-13.2,11.8,'C',-11.8,22,-10.8,30,-10.4,ty+2],.75);gLine(c,S,['M',12.2,11.8,'C',10.8,22,9.8,30,9.4,ty+2],.75);
  // толстая шея
  const neck=['M',-7.4,-3,'C',-7.6,0,-7.8,2.6,-8,4.4,'C',-4.4,6.2,2.6,6.2,7,4.4,'C',6.8,2.6,6.6,0,6.4,-3,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();
  gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-9,-4,'L',-1.2,-4,'L',-1.8,8,'L',-9,8,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  c.save();c.translate(-.4,2);c.rotate(P.tilt||0);c.scale(1.1,1.1);c.translate(0,-2);
  gHeadN(c,S,{F,head:TONY_HEAD,dx:P.dx,open:.34,low:.5,look:P.look??-.12,ey:-11.8,by:-15.3,bw:1.05,brow:'#241a17',furrow:1,mouth:'flat',hair:tonyHair,stub:1,bald:1,lines:1,age:1,rimDx:-1.1,rim2:'#b6ccff',rim2dx:1.1,iris:'#3a2a22'});
  gLine(c,S,['M',-5,1.6,'C',-2.2,3.3,2.2,3.3,5,1.6],.5,rgba(F.sd,.85));
  c.restore();}
function tonyArmsN(c,S,P){const F=P.F,ty=P.ty,jk='#2c2724',jkS='#171413';
  gTube(c,S,[[-24.4,ty+.6],[-17.6,ty+6.6],[-9.6,ty+10.8]],[11.6,10.2,8.4],jk,{shade:rgba(jkS,.95),side:-1,k:.36,cap0:true,cast:1,rim:['#a9c2ec',.7,.4,.65]});
  gHand(c,S,-10.2,ty+10.8,.1,16.4,8.6,F.sk,F.ss,{curl:.25,cast:1});
  gTube(c,S,[[24.4,ty+.6],[17.6,ty+6.2],[9.4,ty+9.6]],[11.6,10.2,8.4],jk,{shade:jkS,side:1,k:.5,cap0:true,cast:1,rim:[F.rim,-.7,.4,.75]});
  gHand(c,S,9,ty+9.4,Math.PI-.18,16,8.4,F.sk,F.ss,{curl:.4,flip:true,cast:1});}

PR.tony=(c,t)=>{
  const qn=(k,d)=>{const v=Q.get(k);return v==null?d:+v;};
  const fa=qn('fa',28)*DEG,UA=[-Math.cos(fa),Math.sin(fa)],NA=[-Math.sin(fa),-Math.cos(fa)],R0=[380,360];
  const F=(u,v,d=0)=>[R0[0]+UA[0]*u+NA[0]*d,-v,R0[1]+UA[1]*u+NA[1]*d];
  const cam=C3(F(qn('eu',-60),qn('ev',158),qn('ed',560)),F(qn('tu',560),qn('tv',150),qn('td',0)),qn('f',1080));
  const P3=(p)=>cam.P(p[0],p[1],p[2]),FP=(u,v,d=0)=>P3(F(u,v,d));
  const Q4=(u0,u1,v0,v1,d=0)=>pjc(cam,[F(u0,v0,d),F(u1,v0,d),F(u1,v1,d),F(u0,v1,d)]);
  const fillQ=(q,col,w=0,lc=IK)=>{if(!q)return;PP(c,q);c.fillStyle=col;c.fill();if(w)stk(c,w,lc);};
  const ln=(a,b,w,col,al=1)=>{const p=P3(a),q=P3(b);c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);stk(c,w,col,al);};
  const WARM='#ffbf6a',COLD='#b8ceff';
  const LU=qn('lu',980);
  // надпись на фасаде: буквы слева направо (u убывает), каждая — по своему наклону
  const ftxt=(str,uL,v,d,size,sp,font,fill,stroke,lw=2,arc=0)=>{let uu=uL;c.save();c.font=font.replace('#',100);const adv=[...str].map(ch=>c.measureText(ch).width/100*size*1.04);c.restore();
    for(let i=0;i<str.length;i++){const u=uu;uu-=adv[i]+(sp>0?0:0);vv=v+(arc?Math.sin(i/(str.length-1)*Math.PI)*arc:0),p=FP(u,vv,d),q=FP(u-20,vv,d);
    c.save();c.translate(p[0],p[1]);c.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]));c.font=font.replace('#',Math.round(size*p[3]));c.lineJoin='round';
    if(stroke){c.strokeStyle=stroke;c.lineWidth=lw;c.strokeText(str[i],0,0);}c.fillStyle=fill;c.fillText(str[i],0,0);c.restore();}};
  // ---------- небо: ступенями, к горизонту теплее (засветка города)
  [['#080d19',0],['#0b1222',.18],['#0f172a',.3],['#141c31',.38],['#1c2236',.45],['#2a2533',.52]].forEach(([col,k],i,a)=>{c.fillStyle=col;c.fillRect(0,k*H,W,H);});
  // ---------- даль: Пуласки-Скайвей и трубы заводов — без контура, тёмным по засветке
  const VP=P3([cam.o.x+UA[0]*1e5,-150,cam.o.z+UA[1]*1e5]);
  {const hy=VP[1]-30;c.fillStyle='#0e1322';c.fillRect(0,hy+40,W,40);
    c.fillStyle='#0a0f1c';c.beginPath();c.moveTo(-40,hy+20);for(let x=-40;x<=W*.62;x+=60)c.lineTo(x,hy+8+Math.sin(x*.02)*3);c.lineTo(W*.62,hy+60);c.lineTo(-40,hy+60);c.fill();
    c.strokeStyle='#0a0f1c';c.lineWidth=2;for(let x=-40;x<=W*.6;x+=26){c.beginPath();c.moveTo(x,hy+8);c.lineTo(x+13,hy-22);c.lineTo(x+26,hy+8);c.stroke();}
    c.beginPath();c.moveTo(-40,hy-22);c.lineTo(W*.6,hy-22);c.stroke();
    for(let x=-30;x<=W*.6;x+=52){c.fillStyle='rgba(255,200,120,.8)';c.fillRect(x,hy+4,3,3);}
    [[90,hy-150,16],[150,hy-110,12],[260,hy-180,14]].forEach(([x,y,w])=>{c.fillStyle='#0a0f1c';c.fillRect(x,y,w,hy+30-y);c.fillStyle='#ff3b30';c.fillRect(x+w/2-2,y-4,4,4);});}
  // ---------- улица и дальняя сторона
  const STW=1100,FAR=330+STW;
  fillQ(pjc(cam,[F(-400,-12,330),F(4200,-12,330),F(4200,-12,FAR),F(-400,-12,FAR)]),'#11141b');
  // дальняя сторона улицы: низкие дома, редкие тёплые окна
  {const r=rng(7);for(let u=-200;u<4200;u+=520){const h=420+r()*360;fillQ(Q4(u,u+500,0,h,FAR+330),'#141a27',1.2,'#090c14');
    for(let k=0;k<5;k++){const wu=u+40+k*90,wv=200+r()*(h-280);if(r()<.35)fillQ(Q4(wu,wu+50,wv,wv+70,FAR+329),r()<.5?'#e8a85a':'#8fa6c8');}}}
  fillQ(pjc(cam,[F(760,-12,-900),F(1400,-12,-900),F(1400,-12,330),F(760,-12,330)]),'#15181f');
  // ---------- наша сторона: соседние лавки (влево к перспективе)
  fillQ(Q4(-600,760,0,900),'#2a1d1c');fillQ(Q4(1400,4200,0,760),'#211819');
  {const r=rng(3);for(let u=1400;u<4200;u+=560){const shut=Q4(u+40,u+500,0,290,1);fillQ(shut,'#23262d',1.4);
      if(shut){c.save();PP(c,shut);c.clip();for(let v=10;v<290;v+=12){ln(F(u+40,v,2),F(u+500,v,2),1,'#14161b',.9);}c.restore();}
      fillQ(Q4(u+40,u+500,310,380,1),'#1b1f2a',1.2);
      for(let k=0;k<2;k++){const wu=u+90+k*220;fillQ(Q4(wu,wu+120,480,640,1),r()<.3?'#d89a52':'#11151e',1.2);}}}
  // кирпич нашей лавки: швы, тёплые пятна от ламп над вывеской
  const brick=Q4(-600,760,0,900);
  if(brick){c.save();PP(c,brick);c.clip();
    for(let v=8;v<900;v+=16)ln(F(-600,v,.5),F(760,v,.5),1,'#1c1312',.8);
    for(let v=8,row=0;v<900;v+=16,row++)for(let u=-600+(row%2)*20;u<760;u+=40)ln(F(u,v,.5),F(u,v+16,.5),.8,'#1c1312',.6);
    // лампы-«гусиные шеи» светят на вывеску и кирпич над ней
    [100,280,460,640].forEach(u=>{const a=FP(u-70,300),b=FP(u+70,300),d=FP(u+40,470),e=FP(u-40,470);c.fillStyle='rgba(255,170,90,.18)';c.beginPath();c.moveTo(e[0],e[1]);c.lineTo(d[0],d[1]);c.lineTo(b[0],b[1]);c.lineTo(a[0],a[1]);c.fill();});
    c.restore();}
  // второй этаж: окна, одно тёплое с занавеской; пожарная лестница
  [[140,0],[350,1],[560,0]].forEach(([u,lit])=>{const q=Q4(u,u+100,520,660,1);fillQ(q,lit?'#e9a659':'#0f131c',1.6);
    if(q&&lit){c.save();PP(c,q);c.clip();for(let v=528;v<660;v+=10)fillQ(Q4(u,u+100,v,v+4,1.2),'rgba(120,60,20,.45)');c.restore();}
    if(q){ln(F(u+50,520,1.2),F(u+50,660,1.2),2.4,'#2a1e1a');}
    fillQ(Q4(u-8,u+108,512,520,6),'#3a2a26',1.2);});
  {const L=[[90,700],[700,700]];ln(F(90,480,90),F(700,480,90),3,'#0c0b0d');ln(F(90,520,90),F(700,520,90),2,'#0c0b0d');
    for(let u=90;u<=700;u+=30)ln(F(u,480,90),F(u,520,90),1.4,'#0c0b0d');ln(F(90,480,0),F(90,480,90),2.4,'#0c0b0d');ln(F(700,480,0),F(700,480,90),2.4,'#0c0b0d');}
  // ---------- ВИТРИНА: внутри тёплый свет, колбасы, прилавок, полки
  const win=Q4(100,500,60,290,.5);
  if(win){fillQ(win,'#d99a56');c.save();PP(c,win);c.clip();
    // задняя стена магазина и полки с банками
    fillQ(pjc(cam,[F(100,0,-460),F(520,0,-460),F(520,300,-460),F(100,300,-460)]),'#a86a36');
    for(let v=150;v<290;v+=36){fillQ(pjc(cam,[F(110,v,-458),F(510,v,-458),F(510,v+4,-458),F(110,v+4,-458)]),'#7a4a24');
      const r=rng(v);for(let u=118;u<500;u+=16){const col=['#8a3226','#b89a50','#3a5236','#b9b0a0'][Math.floor(r()*4)];fillQ(pjc(cam,[F(u,v+4,-456),F(u+11,v+4,-456),F(u+11,v+24,-456),F(u,v+24,-456)]),col);}}
    // прилавок-витрина с мясом
    fillQ(pjc(cam,[F(110,0,-150),F(500,0,-150),F(500,110,-150),F(110,110,-150)]),'#8a5a32',1.2,'#3a2414');
    fillQ(pjc(cam,[F(110,110,-150),F(500,110,-150),F(500,110,-230),F(110,110,-230)]),'#f6d9a4',1.2,'#3a2414');
    // холодильная витрина: внутри белый холодный свет, на лотках мясо
    fillQ(pjc(cam,[F(118,60,-152),F(492,60,-152),F(492,104,-152),F(118,104,-152)]),'#e9eff1',1,'#3a2414');
    {const r=rng(5);for(let u=126;u<486;u+=24){const col=['#a8382c','#d9a090','#8f2a22','#e8cfa8'][Math.floor(r()*4)];fillQ(pjc(cam,[F(u,64,-152.5),F(u+19,64,-152.5),F(u+19,84,-152.5),F(u,84,-152.5)]),col,1,'#4a2a20');}}
    fillQ(pjc(cam,[F(118,96,-152.6),F(492,96,-152.6),F(492,104,-152.6),F(118,104,-152.6)]),'rgba(160,190,210,.6)');
    // подвешенные окорока, провolone и колбасы — тёмные, разной формы
    const r2=rng(9);for(let u=120;u<500;u+=27){const kind=r2(),v0=286,a=FP(u,v0,-70),k=a[3];
      c.strokeStyle='#3a1a10';c.lineWidth=1.2;c.beginPath();c.moveTo(a[0],a[1]-12*k);c.lineTo(a[0],a[1]);c.stroke();
      if(kind<.25){c.fillStyle='#7a3424';c.beginPath();c.moveTo(a[0],a[1]);c.bezierCurveTo(a[0]+16*k,a[1]+10*k,a[0]+18*k,a[1]+56*k,a[0],a[1]+64*k);c.bezierCurveTo(a[0]-18*k,a[1]+56*k,a[0]-16*k,a[1]+10*k,a[0],a[1]);c.fill();stk(c,1.2,'#2a0e08');
        c.fillStyle='#c98a6a';c.beginPath();c.ellipse(a[0],a[1]+52*k,9*k,7*k,0,0,TAU);c.fill();}
      else if(kind<.45){c.fillStyle='#d9b45a';c.beginPath();c.moveTo(a[0],a[1]);c.bezierCurveTo(a[0]+8*k,a[1]+8*k,a[0]+20*k,a[1]+34*k,a[0],a[1]+52*k);c.bezierCurveTo(a[0]-20*k,a[1]+34*k,a[0]-8*k,a[1]+8*k,a[0],a[1]);c.fill();stk(c,1.2,'#5a3a10');
        c.strokeStyle='#6a4a18';c.lineWidth=1;for(let j=1;j<4;j++){c.beginPath();c.moveTo(a[0]-14*k,a[1]+j*12*k);c.lineTo(a[0]+14*k,a[1]+j*12*k);c.stroke();}}
      else{const len=(42+r2()*40)*k,w=(7+r2()*5)*k;c.fillStyle='#6a2218';c.beginPath();c.roundRect(a[0]-w/2,a[1],w,len,w/2);c.fill();stk(c,1.2,'#2a0c08');
        c.fillStyle='rgba(255,220,180,.25)';c.fillRect(a[0]-w*.3,a[1]+3,w*.16,len*.8);}}
    // стекло: холодные отражения улицы — плоские косые полосы
    c.fillStyle='rgba(150,180,230,.18)';[[120,40],[260,24],[400,50]].forEach(([u,w])=>{const a=FP(u,60,.6),b=FP(u+w,60,.6),d=FP(u+w+60,290,.6),e=FP(u+60,290,.6);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(d[0],d[1]);c.lineTo(e[0],e[1]);c.fill();});
    c.restore();PP(c,win);stk(c,2.4,IK);}
  // надпись на стекле: дуга золотом
  ftxt("SATRIALE'S",470,232,.4,30,32,'700 #px Georgia,serif','#ffe2a0','#5a3410',2,16);
  // цоколь под витриной
  fillQ(Q4(100,500,0,60,.5),'#3e2a24',1.6);
  // дверь: стекло, неон OPEN
  {const d=Q4(520,620,0,240,.5);fillQ(d,'#c98a4a',1.6);if(d){c.save();PP(c,d);c.clip();fillQ(pjc(cam,[F(520,0,-200),F(620,0,-200),F(620,240,-200),F(520,240,-200)]),'#b0703a');c.restore();}
    fillQ(Q4(528,612,8,232,.8),null);ln(F(570,0,.6),F(570,240,.6),3,'#3a2a20');
    ftxt('OPEN',606,176,.9,22,15,'700 #px Arial','#ff4a3a','#ffd0c0',1.2);}
  // ВЫВЕСКА
  {const s=Q4(80,700,310,420,2);fillQ(s,'#1c3a2a',2.2);
    if(s){c.save();PP(c,s);c.clip();[100,280,460,640].forEach(u=>{fillQ(Q4(u-60,u+60,330,420,2.2),'rgba(255,190,110,.22)');});c.restore();}
    ftxt("SATRIALE'S",600,345,2.6,58,44,'900 #px Georgia,serif','#f1e6cf','#0c1a12',3);
    ftxt('PORK STORE',520,322,2.6,22,22,'700 #px Arial','#e0574a',null);
    // свинья-эмблема
    const g=FP(645,365,2.8),k=g[3];c.save();c.translate(g[0],g[1]);
    c.fillStyle='#f0a6a0';c.beginPath();c.ellipse(0,0,34*k,30*k,0,0,TAU);c.fill();stk(c,2,IK);
    [-1,1].forEach(sg=>{c.beginPath();c.moveTo(sg*20*k,-22*k);c.lineTo(sg*34*k,-40*k);c.lineTo(sg*30*k,-14*k);c.closePath();c.fillStyle='#e08a86';c.fill();stk(c,1.6,IK);});
    c.fillStyle='#e07a78';c.beginPath();c.ellipse(0,8*k,14*k,10*k,0,0,TAU);c.fill();stk(c,1.6,IK);c.fillStyle=IK;[-5,5].forEach(x=>{c.beginPath();c.ellipse(x*k,8*k,2.4*k,3.4*k,0,0,TAU);c.fill();});
    [-12,12].forEach(x=>{c.beginPath();c.arc(x*k,-8*k,3*k,0,TAU);c.fill();});c.restore();
    // лампы
    [100,280,460,640].forEach(u=>{const a=FP(u,450,0),b=FP(u,452,46),d=FP(u,436,52);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(b[0],b[1]-8,d[0],d[1]);stk(c,3,'#101013');
      c.fillStyle='#2a2b30';c.beginPath();c.ellipse(d[0],d[1],10*d[3],6*d[3],0,0,TAU);c.fill();stk(c,1.4,IK);c.fillStyle='#fff3d6';c.beginPath();c.ellipse(d[0],d[1]+4*d[3],7*d[3],2.4*d[3],0,0,TAU);c.fill();});}
  // ---------- ТРОТУАР: плиты, мокрый блеск, свет витрины и фонаря
fillQ(pjc(cam,[F(1400,0,0),F(4200,0,0),F(4200,0,330),F(1400,0,330)]),'#202329');
  const walk=pjc(cam,[F(-600,0,0),F(760,0,0),F(760,0,330),F(-600,0,330)]);fillQ(walk,'#24272e');
  if(walk){c.save();PP(c,walk);c.clip();
    for(let u=-600;u<760;u+=140)ln(F(u,0,0),F(u,0,330),1,'#16181d',.6);for(let d=0;d<=330;d+=110)ln(F(-600,0,d),F(760,0,d),1,'#16181d',.6);
    // тёплое пятно от витрины — ступенями
    fillQ(pjc(cam,[F(80,0,0),F(640,0,0),F(760,0,260),F(-40,0,260)]),'rgba(255,170,90,.16)');
    fillQ(pjc(cam,[F(110,0,0),F(510,0,0),F(560,0,140),F(60,0,140)]),'rgba(255,180,100,.18)');
    // отражения на мокром: витрина и вывеска «стекают» к нам — плоские полосы
    [[130,26,'rgba(255,180,100,.2)'],[250,20,'rgba(255,190,110,.18)'],[370,30,'rgba(255,180,100,.2)'],[560,18,'rgba(255,90,70,.22)']].forEach(([u,w,col])=>{fillQ(pjc(cam,[F(u,0,4),F(u+w,0,4),F(u+w+6,0,320),F(u-4,0,320)]),col);});
    for(let i=0;i<9;i++){const u=130+i*52;fillQ(pjc(cam,[F(u,0,120+(i%3)*30),F(u+30,0,120+(i%3)*30),F(u+34,0,300),F(u-4,0,300)]),'rgba(241,230,207,.13)');}
    // тени от рам витрины на тротуаре
    [100,300,500].forEach(u=>fillQ(pjc(cam,[F(u-4,0,0),F(u+6,0,0),F(u+30,0,250),F(u+14,0,250)]),'rgba(10,8,12,.35)'));
    // тень стола и Тони — от витрины к нам
    {const TDd2=qn('ttd',150),TU2=qn('ttu',330);fillQ(pjc(cam,[F(TU2+40,0,TDd2-10),F(TU2-40,0,TDd2-10),F(TU2-70,0,TDd2+230),F(TU2+90,0,TDd2+230)]),'rgba(8,7,10,.45)');
      const tc=F(TU2,0,TDd2+150);const sh=[];for(let i=0;i<=32;i++){const a=i/32*TAU;sh.push(P3([tc[0]+Math.cos(a)*40,0,tc[2]+Math.sin(a)*46]));}PP(c,sh);c.fillStyle='rgba(8,7,10,.4)';c.fill();}
    c.restore();}
  // мокрая мостовая у камеры: отражения витрины, вывески, неона — плоскими рваными полосами
  {const st=pjc(cam,[F(-600,-12,333),F(4200,-12,333),F(4200,-12,700),F(-600,-12,700)]);if(st){c.save();PP(c,st);c.clip();
    const strip=(u0,u1,col,seed)=>{const r=rng(seed);for(let d=340;d<700;d+=14){const j=(r()-.5)*14,w=(u1-u0)*(.7+r()*.3);fillQ(pjc(cam,[F(u0+j,-12,d),F(u0+j+w,-12,d),F(u0+j+w,-12,d+9),F(u0+j,-12,d+9)]),col);}};
    [[150,'rgba(255,170,90,.2)'],[250,'rgba(255,190,110,.18)'],[350,'rgba(255,170,90,.2)'],[450,'rgba(255,180,100,.16)'],[575,'rgba(255,74,58,.26)'],[300,'rgba(60,130,90,.16)']].forEach(([u,col],i)=>{const r=rng(i+1);for(let d=338;d<398;d+=5){const j=(r()-.5)*10,w=6+r()*10;fillQ(pjc(cam,[F(u+j,-12,d),F(u+j+w,-12,d),F(u+j+w,-12,d+3),F(u+j,-12,d+3)]),col);}});
    c.restore();}}
  // бордюр
  fillQ(pjc(cam,[F(-600,0,330),F(760,0,330),F(760,-12,333),F(-600,-12,333)]),'#3a3d44',1.2);fillQ(pjc(cam,[F(760,0,0),F(760,0,330),F(760,-12,333),F(760,-12,0)]),'#2e3138',1);
  // ФОНАРЬ у бордюра — холодный ключ
  const LDp=300;
  {ln(F(LU,0,LDp),F(LU,560,LDp),7,'#121318');ln(F(LU,560,LDp),F(LU-10,600,LDp-120),5,'#121318');
    const hd=FP(LU-10,598,LDp-150);c.fillStyle='#1d1f25';c.beginPath();c.ellipse(hd[0],hd[1],34*hd[3],12*hd[3],-.1,0,TAU);c.fill();stk(c,1.6,IK);
    c.fillStyle='#eef4ff';c.beginPath();c.ellipse(hd[0],hd[1]+6*hd[3],24*hd[3],5*hd[3],-.1,0,TAU);c.fill();
    // конус света — плоский, два уровня
    const g1=FP(LU-210,0,LDp-360),g2=FP(LU+220,0,LDp-380),g3=FP(LU+170,0,LDp+60),g4=FP(LU-160,0,LDp+60);
    c.fillStyle='rgba(184,206,255,.07)';c.beginPath();c.moveTo(hd[0]-20*hd[3],hd[1]+6*hd[3]);c.lineTo(hd[0]+20*hd[3],hd[1]+6*hd[3]);c.lineTo(g3[0],g3[1]);c.lineTo(g2[0],g2[1]);c.lineTo(g1[0],g1[1]);c.lineTo(g4[0],g4[1]);c.closePath();c.fill();
    fillQ(pjc(cam,[F(LU-240,0,LDp-330),F(LU+240,0,LDp-350),F(LU+180,0,LDp+20),F(LU-170,0,LDp+20)]),'rgba(184,206,255,.12)');}
  // газетный автомат Star-Ledger и гидрант
  {const b=[F(860,0,280),F(910,0,282)];fillQ(Q4(840,900,0,96,270),'#1f4f8a',1.6);fillQ(Q4(840,900,96,104,272),'#163a66',1.2);
    ftxt('The Star-Ledger',894,82,268.5,8.5,3.3,'700 #px Georgia,serif','#f2efe6',null);
    fillQ(Q4(846,894,20,64,268.5),'#d9dcd8',1);}
  {const h=FP(-80,0,290),h2=FP(-80,70,290);const k=h[3];c.fillStyle='#8a1f1a';c.beginPath();c.roundRect(h[0]-12*k,h2[1],24*k,h[1]-h2[1],6*k);c.fill();stk(c,1.6,IK);
    c.fillStyle='#b8322a';c.fillRect(h[0]-12*k,h2[1]+8*k,8*k,h[1]-h2[1]-14*k);c.fillStyle='#6a1712';c.beginPath();c.ellipse(h[0],h2[1],13*k,5*k,0,0,TAU);c.fill();stk(c,1.4,IK);}
  // ---------- СТОЛИК, СТУЛЬЯ, ТОНИ
  const TU=qn('ttu',330),TDd=qn('ttd',150),TBL=F(TU,72,TDd+70),TR=34;
  const tableTop=[];for(let i=0;i<=48;i++){const a=i/48*TAU;tableTop.push(P3([TBL[0]+Math.cos(a)*TR,TBL[1],TBL[2]+Math.sin(a)*TR]));}
  // пустой стул слева от Тони
  const chair=(u,d,face)=>{const s0=F(u,45,d),k=P3(s0)[3];
    [[-16,-16],[16,-16],[-16,16],[16,16]].forEach(([dx,dz])=>{const a=P3([s0[0]+dx,0,s0[2]+dz]),b=P3([s0[0]+dx,s0[1],s0[2]+dz]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,4.2*k,IK);stk(c,2.4*k,'#9aa3ad');});
    const bk=[F(u-20,45,d+face*20),F(u+20,45,d+face*20),F(u+18,96,d+face*24),F(u-18,96,d+face*24)].map(P3);
    c.beginPath();bk.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle='#7d8792';c.fill();stk(c,1.6,IK);
    c.save();c.beginPath();bk.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.clip();for(let j=1;j<5;j++){const a=P3(F(u-20+j*8,45,d+face*20)),b=P3(F(u-18+j*7.2,96,d+face*24));c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,2.2*k,'#3b424b');}c.restore();
    const seat=[];for(let i=0;i<=24;i++){const a=i/24*TAU;seat.push(P3([s0[0]+Math.cos(a)*22,s0[1],s0[2]+Math.sin(a)*22]));}
    PP(c,seat);c.fillStyle='#8f99a4';c.fill();c.save();PP(c,seat);c.clip();const sl=P3([s0[0]-22,s0[1],s0[2]-22]);c.fillStyle='rgba(200,215,240,.35)';c.fillRect(sl[0],sl[1]-40*k,30*k,80*k);c.restore();PP(c,seat);stk(c,1.6,IK);};
  chair(TU+120,TDd+40,-1);
  // стул Тони — за ним
  chair(TU,TDd,-1);
  // Тони
  const TP=FP(TU,112,TDd),Sx={ol:'#0c0f17',lw:2.2,flat:true,s:TP[3]};
  const tyF=()=>{const f=P3([TBL[0]-NA[0]*TR*.55,TBL[1],TBL[2]-NA[1]*TR*.55]);return (f[1]-TP[1])/TP[3];};
  const FT={sk:'#c9a393',ss:'#6c5560',sd:'#44353f',rim:'#ffce90',stub:'#2a2630'};
  const PT={F:FT,dx:qn('tdx',-1),tilt:-.03,ty:tyF(),look:qn('look',-.15)};
  c.save();c.translate(TP[0],TP[1]);c.scale(TP[3],TP[3]);tonyN(c,{...Sx},PT);c.restore();
  // стол поверх тела
  PP(c,tableTop);c.fillStyle='#d9dde2';c.fill();
  c.save();PP(c,tableTop);c.clip();
  fillQ(pjc(cam,[[TBL[0]-TR,TBL[1],TBL[2]-TR],[TBL[0],TBL[1],TBL[2]-TR],[TBL[0]+TR,TBL[1],TBL[2]+TR],[TBL[0]-TR,TBL[1],TBL[2]+TR]]),'rgba(120,135,160,.35)');
  c.restore();PP(c,tableTop);stk(c,2,IK);
  {const a=P3([TBL[0],TBL[1],TBL[2]]),b=P3([TBL[0],0,TBL[2]]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);stk(c,6*a[3],'#bfc4ca');stk(c,1.2,IK);}
  // руки на столе
  c.save();c.translate(TP[0],TP[1]);c.scale(TP[3],TP[3]);tonyArmsN(c,{...Sx},PT);c.restore();
  // на столе: эспрессо, сигара в пепельнице, газета
  {const cp=P3([TBL[0]+14,TBL[1],TBL[2]-12]),k=cp[3];c.fillStyle='#f2f1ec';c.beginPath();c.ellipse(cp[0],cp[1],11*k,3.6*k,0,0,TAU);c.fill();stk(c,1.2,IK);
    c.fillStyle='#f6f5f0';c.beginPath();c.moveTo(cp[0]-5*k,cp[1]-1*k);c.lineTo(cp[0]-4*k,cp[1]-8*k);c.lineTo(cp[0]+4*k,cp[1]-8*k);c.lineTo(cp[0]+5*k,cp[1]-1*k);c.closePath();c.fill();stk(c,1.2,IK);
    c.fillStyle='#3a2416';c.beginPath();c.ellipse(cp[0],cp[1]-8*k,4*k,1.3*k,0,0,TAU);c.fill();}
  {const ap=P3([TBL[0]-14,TBL[1],TBL[2]-4]),k=ap[3];c.fillStyle='#8a9aa8';c.beginPath();c.ellipse(ap[0],ap[1],9*k,3*k,0,0,TAU);c.fill();stk(c,1.2,IK);
    c.save();c.translate(ap[0],ap[1]-1.5*k);c.rotate(-.12);c.fillStyle='#6a3e22';c.beginPath();c.roundRect(-2*k,-1.6*k,16*k,3.2*k,1.4*k);c.fill();stk(c,1,IK);c.fillStyle='#b8b2a8';c.fillRect(-3*k,-1.5*k,2.4*k,3*k);c.fillStyle='#ff7a3a';c.fillRect(-3.4*k,-.6*k,1*k,1.2*k);c.restore();}
  {const np=pjc(cam,[[TBL[0]-6,TBL[1]-.3,TBL[2]+2],[TBL[0]+22,TBL[1]-.3,TBL[2]-4],[TBL[0]+28,TBL[1]-.3,TBL[2]+18],[TBL[0],TBL[1]-.3,TBL[2]+24]]);fillQ(np,'#ece8dc',1.2);}
  finP(c,t,{warm:'#ffb36b',cool:'#1b3156',ga:.1,vig:.4,bloom:.14});
};
