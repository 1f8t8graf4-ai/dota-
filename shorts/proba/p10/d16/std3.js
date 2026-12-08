"use strict";
/* «Духless» v16 — тест A/B 08.12 (Андрей: «правки чела и переходы слева, а свои переходы и своего васяна справа»).
   Кусок 16,4–25,6 с (К9–К13) — один мир «стол шефа» днём: печатная анкета «Мегаполиса», ручка, договор в папке,
   календарь на тумбе у панорамного окна, за окном Москва и машины, буклет «Рая», «Рай» сверху днём.
   QX='&ab=g' — слева (Gemini): шеф по его 6 правилам, переходы: отъезд → панорама → нырок в «30» → лист наезжает → папка хлопает.
   QX='&ab=c' — справа (Claude): шеф nightB сидит как Макс, пальцы кодом; переходы: взлёт с анкеты → жест к окну →
   нырок в фото буклета → из «Рая» назад в план на договоре → веки. */
if(Q.get('ab')){
(function(){
const AB=Q.get('ab')==='g'?'g':'c',GEM=AB==='g';
const cl=x=>x<0?0:x>1?1:x,sm=x=>{x=cl(x);return x*x*(3-2*x);},sg=(t,a,b)=>cl((t-a)/(b-a)),ss=(t,a,b)=>sm(sg(t,a,b));
const TY=-76,F0=1480,NZ=.6;
const R3=(lx,lz,r)=>[lx*Math.cos(r)+lz*Math.sin(r),-lx*Math.sin(r)+lz*Math.cos(r)];   // поворот вокруг вертикали (как yaw камеры)

/* ---------- камера: камерные координаты, отсечение у носа ---------- */
function cam(o){const yw=o.yaw,pt=o.pitch,rl=o.roll||0,cy=Math.cos(yw),sy=Math.sin(yw),cp=Math.cos(pt),sp=Math.sin(pt),cr=Math.cos(rl),sr=Math.sin(rl),f=o.f||F0;
  const V=(x,y,z)=>{const X=x-o.x,Y=y-o.y,Z=z-o.z,x1=X*cy-Z*sy,z1=X*sy+Z*cy,y2=Y*cp-z1*sp,z2=Y*sp+z1*cp;return [x1*cr-y2*sr,x1*sr+y2*cr,z2];};
  const S=v=>[540+f*v[0]/v[2],960+f*v[1]/v[2],v[2],f/v[2]];
  const P=(x,y,z)=>{const v=V(x,y,z);return v[2]>.5?S(v):[540,960,-1,0];};
  return {V,S,P,f,o};}
const LK=(E,T,roll=0,f=F0)=>{const dx=T[0]-E[0],dy=T[1]-E[1],dz=T[2]-E[2];return {x:E[0],y:E[1],z:E[2],yaw:Math.atan2(dx,dz),pitch:Math.atan2(dy,Math.hypot(dx,dz)),roll,f};};
const TOP=(x,z,h,yaw,f=F0)=>({x,y:TY-h,z,yaw,pitch:Math.PI/2,roll:0,f});
// ключи камеры: [[t,{x,y,z,yaw,pitch,roll,f},стоп?],…] — сплайн Эрмита по каждому полю, у первого/последнего и «стоп» скорость 0
function ckeys(K,t){if(t<=K[0][0])return K[0][1];const n=K.length;if(t>=K[n-1][0])return K[n-1][1];let i=0;while(t>K[i+1][0])i++;
  const a=K[i],b=K[i+1],p=K[i-1],q=K[i+2],h=b[0]-a[0],s=(t-a[0])/h,s2=s*s,s3=s2*s,o={};
  for(const k in a[1]){const A=a[1][k],B=b[1][k];if(typeof A!=='number'){o[k]=A;continue;}
    const m0=(!p||a[2])?0:(B-p[1][k])/(b[0]-p[0])*h,m1=(!q||b[2])?0:(q[1][k]-A)/(q[0]-a[0])*h;
    o[k]=(2*s3-3*s2+1)*A+(s3-2*s2+s)*m0+(-2*s3+3*s2)*B+(s3-s2)*m1;}return o;}
// многоугольник мира → экран с отсечением плоскостью у камеры
function clipP(C,pts){const v=pts.map(p=>C.V(p[0],p[1],p[2])),out=[];
  for(let i=0;i<v.length;i++){const a=v[i],b=v[(i+1)%v.length],ai=a[2]>=NZ,bi=b[2]>=NZ;if(ai)out.push(a);
    if(ai!==bi){const k=(NZ-a[2])/(b[2]-a[2]);out.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,NZ]);}}
  return out.length>=3?out.map(C.S):null;}
const fillW=(c,C,pts,col)=>{const q=clipP(C,pts);if(!q)return null;PP(c,q);c.fillStyle=col;c.fill();return q;};
// текстура на плоскость: O + u·U + v·V, сетка nx×ny, клетки за камерой пропускаем
function texQ(c,C,img,O,U,V,nx,ny,sr){const sw=sr?sr[2]:img.width,sh=sr?sr[3]:img.height,ox=sr?sr[0]:0,oy=sr?sr[1]:0,G=[];
  for(let j=0;j<=ny;j++){const row=[];for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny,v3=C.V(O[0]+U[0]*u+V[0]*v,O[1]+U[1]*u+V[1]*v,O[2]+U[2]*u+V[2]*v);row.push(v3[2]>NZ?C.S(v3):null);}G.push(row);}
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const g0=G[j][i],g1=G[j][i+1],g2=G[j+1][i+1],g3=G[j+1][i];if(!g0||!g1||!g2||!g3)continue;
    const a0=[ox+i/nx*sw,oy+j/ny*sh],a1=[ox+(i+1)/nx*sw,oy+j/ny*sh],a2=[ox+(i+1)/nx*sw,oy+(j+1)/ny*sh],a3=[ox+i/nx*sw,oy+(j+1)/ny*sh];
    triTex(c,img,a0,a1,a2,g0,g1,g2);triTex(c,img,a0,a2,a3,g0,g2,g3);}return G;}
// плоский предмет на столе: центр (x,z), размер w×h см, поворот r; (lx,lz) — от центра, lz к «верху» листа
const flat=(x,z,w,h,r,y=TY)=>{const P=(lx,lz,dy=0)=>{const q=R3(lx,lz,r);return [x+q[0],y+dy,z+q[1]];};
  return {x,z,w,h,r,y,P,pg:(pu,pv,dy=0)=>P(pu-w/2,h/2-pv,dy),O:P(-w/2,h/2),U:(()=>{const q=R3(w,0,r);return [q[0],0,q[1]];})(),V:(()=>{const q=R3(0,-h,r);return [q[0],0,q[1]];})()};};
const S3={};window.S3=S3;

/* ---------- бумаги: печатные, современные, белые (не «советские») ---------- */
const NAVY='#16325c',INK='#1c2430',GREY='#7a8491',LINE='#d9dde2';
const logo=(x,X,Y,s)=>{x.save();x.translate(X,Y);x.scale(s,s);x.fillStyle=NAVY;x.beginPath();x.roundRect(0,0,46,46,8);x.fill();
  x.fillStyle='#fff';x.beginPath();x.moveTo(10,35);x.lineTo(10,12);x.lineTo(23,26);x.lineTo(36,12);x.lineTo(36,35);x.lineTo(30,35);x.lineTo(30,24);x.lineTo(23,32);x.lineTo(16,24);x.lineTo(16,35);x.closePath();x.fill();
  x.fillStyle='#c9a45c';x.fillRect(10,38,26,3);txt(x,'МЕГАПОЛИС',58,17,{font:'800 22px Man',fill:NAVY,align:'left',ls:2});txt(x,'Б А Н К',58,38,{font:'700 13px Man',fill:GREY,align:'left',ls:3});x.restore();};
const paper=(w,h)=>{const cv=mk(w,h),x=cv.getContext('2d');x.fillStyle='#f6f7f5';x.fillRect(0,0,w,h);
  const r=rng(w+h);for(let i=0;i<900;i++){x.fillStyle=`rgba(120,128,136,${.012+r()*.02})`;x.fillRect(r()*w,r()*h,1+r()*2,1);}return [cv,x];};
const smalls=(x,X,Y,W0,n,gap,r,col)=>{for(let i=0;i<n;i++){let xx=X;const yy=Y+i*gap;while(xx<X+W0-20){const ww=18+r()*58;if(xx+ww>X+W0)break;x.fillStyle=col||'#b9c0c8';x.fillRect(xx,yy,ww,5);xx+=ww+8+r()*6;}}};
// личное дело топ-менеджера: 21×29,7 см, 40 px/см; где стоят «29» и «€ 500 000» (px листа) — для ручки
const AN={w:21,h:29.7,px:40};
let ANK=null;S3.anketa=()=>{if(ANK)return ANK;const [cv,x]=paper(840,1188),r=rng(29);
  // водяной знак «М» и мелкая фактура дорогой бумаги
  x.save();x.globalAlpha=.05;x.translate(420,700);x.scale(7,7);x.fillStyle=NAVY;x.beginPath();x.moveTo(-13,12);x.lineTo(-13,-11);x.lineTo(0,3);x.lineTo(13,-11);x.lineTo(13,12);x.lineTo(7,12);x.lineTo(7,1);x.lineTo(0,9);x.lineTo(-7,1);x.lineTo(-7,12);x.closePath();x.fill();x.restore();
  logo(x,56,52,1.1);txt(x,'Департамент персонала',784,62,{font:'600 16px Man',fill:GREY,align:'right'});txt(x,'Конфиденциально · форма К-1',784,86,{font:'500 15px Man',fill:GREY,align:'right'});
  x.fillStyle=NAVY;x.fillRect(56,124,728,4);
  txt(x,'ЛИЧНОЕ ДЕЛО',56,180,{font:'800 36px Man',fill:INK,align:'left',ls:1});txt(x,'Карточка руководителя высшего звена',56,214,{font:'500 15px Man',fill:GREY,align:'left'});
  // номер и штрихкод в углу
  txt(x,'№ 0412-ВП',784,172,{font:'700 18px JBM',fill:INK,align:'right'});{let X=604;const rr=rng(412);while(X<784){const w=1+Math.floor(rr()*3);x.fillStyle=INK;x.fillRect(X,184,w,28);X+=w+1+Math.floor(rr()*3);}}
  const sec=(y,s)=>{txt(x,s.toUpperCase(),56,y,{font:'800 15px Man',fill:NAVY,align:'left',ls:2});x.fillStyle=LINE;x.fillRect(56,y+16,728,2);};
  const fld=(X,Y,W0,lab,val,big)=>{txt(x,lab,X,Y,{font:'600 14px Man',fill:GREY,align:'left',ls:.5});x.fillStyle='#eef1f4';x.beginPath();x.roundRect(X,Y+12,W0,big?64:50,6);x.fill();
    x.strokeStyle='#dde2e7';x.lineWidth=1.5;x.stroke();if(val)txt(x,val,X+16,Y+12+(big?32:25),{font:`700 ${big?38:24}px Man`,fill:INK,align:'left'});return [X+16,Y+12+(big?32:25)];};
  sec(268,'1. Личные данные');
  const a29=fld(56,312,190,'Возраст, лет','29',true);fld(270,312,240,'Гражданство','РФ');fld(534,312,250,'Город','Москва');
  fld(56,412,350,'Семейное положение','Не женат');fld(430,412,354,'Дети','Нет');
  sec(510,'2. Должность и доход');
  fld(56,554,350,'Место работы','Банк «Мегаполис»');fld(430,554,354,'Должность','Вице-президент');
  const aI=fld(56,642,420,'Годовой доход','€ 500 000',true);fld(500,642,284,'Стаж в банке','7 лет');
  sec(752,'3. Полномочия и допуск');
  [['Право первой подписи',1],['Кредитный комитет',1]].forEach(([s,on],i)=>{const X=56+i*364;x.strokeStyle=INK;x.lineWidth=2.5;x.strokeRect(X,794,26,26);
    if(on){x.beginPath();x.moveTo(X+5,807);x.lineTo(X+11,814);x.lineTo(X+22,799);x.lineWidth=4;x.strokeStyle=NAVY;x.stroke();}txt(x,s,X+40,807,{font:'600 19px Man',fill:INK,align:'left'});});
  fld(56,846,420,'Лимит одобрения','до € 50 000 000');fld(500,846,284,'Допуск','Категория «А»');
  fld(56,934,728,'Подразделение','Департамент корпоративного кредитования');
  smalls(x,56,1040,728,4,18,r);x.fillStyle=LINE;x.fillRect(56,1130,728,2);txt(x,'Подпись сотрудника',56,1150,{font:'600 13px Man',fill:GREY,align:'left'});txt(x,'стр. 1 из 2',784,1150,{font:'600 13px Man',fill:GREY,align:'right'});
  x.font='700 38px Man';const w29=x.measureText('29').width,wI=x.measureText('€ 500 000').width;
  AN.f29=[a29[0]+w29/2,a29[1]];AN.r29=[w29/2+30,42];AN.inc=[aI[0]-6,aI[1]+24,aI[0]+wI+8];
  ANK=cv;return cv;};

// договор: 21×29,7, 40 px/см; план участка (снимок «Рая») — справа вверху, 9:16
const CT={w:21,h:29.7,px:40,th:[512,300,216,384]};
let CON=null;S3.contract=()=>{if(CON)return CON;const [cv,x]=paper(840,1188),r=rng(41);
  logo(x,56,52,1);txt(x,'№ 0412-ПФ',784,64,{font:'700 18px Man',fill:INK,align:'right'});txt(x,'г. Москва',784,90,{font:'500 15px Man',fill:GREY,align:'right'});
  x.fillStyle=NAVY;x.fillRect(56,118,728,4);
  txt(x,'КРЕДИТНЫЙ ДОГОВОР',56,172,{font:'800 32px Man',fill:INK,align:'left',ls:1});txt(x,'проектное финансирование · кредитная линия',56,204,{font:'500 15px Man',fill:GREY,align:'left'});
  const row=(y,a,b)=>{txt(x,a,56,y,{font:'600 15px Man',fill:GREY,align:'left'});txt(x,b,56,y+28,{font:'700 21px Man',fill:INK,align:'left'});x.fillStyle=LINE;x.fillRect(56,y+46,420,1.5);};
  row(256,'Сумма кредита','€ 24 000 000');row(334,'Срок','до 2037 г.');row(412,'Заёмщик','ООО «Рай Девелопмент»');row(490,'Объект','КП «Рай миллионеров», 1-я очередь');
  const T=CT.th;x.fillStyle='#e6e9ec';x.fillRect(T[0]-6,T[1]-6,T[2]+12,T[3]+12);S3.contractThumb&&S3.contractThumb(x,T);
  txt(x,'Приложение 1 · генплан',T[0]+T[2]/2,T[1]+T[3]+24,{font:'600 13px Man',fill:GREY});
  txt(x,'1. ПРЕДМЕТ ДОГОВОРА',56,740,{font:'800 15px Man',fill:NAVY,align:'left',ls:1});smalls(x,56,764,728,6,17,r);
  txt(x,'2. ОБЕСПЕЧЕНИЕ И ОБЯЗАННОСТИ',56,880,{font:'800 15px Man',fill:NAVY,align:'left',ls:1});smalls(x,56,904,728,4,17,r);
  x.fillStyle=INK;x.fillRect(56,1074,300,2);x.fillRect(484,1074,300,2);
  txt(x,'Заёмщик (подпись)',56,1094,{font:'600 13px Man',fill:GREY,align:'left'});txt(x,'Банк · Вице-президент (подпись)',484,1094,{font:'600 13px Man',fill:GREY,align:'left'});
  // заёмщик уже подписал и поставил свою печать; графа банка пустая — её подписываешь ты
  x.strokeStyle='#2b2f7a';x.lineWidth=3;x.lineJoin='round';x.beginPath();[[72,1062],[88,1034],[96,1066],[112,1040],[126,1060],[160,1046],[214,1054]].forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();
  x.save();x.translate(282,1036);x.rotate(.14);x.globalAlpha=.5;x.strokeStyle='#6a3fa0';x.lineWidth=4;x.beginPath();x.arc(0,0,50,0,TAU);x.stroke();x.lineWidth=2;x.beginPath();x.arc(0,0,39,0,TAU);x.stroke();
  txt(x,'РАЙ',0,-6,{font:'800 15px Man',fill:'#6a3fa0',ls:2});txt(x,'ДЕВЕЛОПМЕНТ',0,12,{font:'700 9px Man',fill:'#6a3fa0',ls:1});x.restore();
  CON=cv;return cv;};
// подпись вице-президента банка (px листа): угловатая деловая роспись, потом черта — без отрыва, одним ходом
const SG=[[0,8],[12,-34],[22,6],[34,-30],[46,8],[56,-6],[64,4],[74,-12],[82,4],[94,-10],[104,4],[116,-30],[110,10],[126,-2],[142,-14],[152,2],[168,-12],[180,2],[198,-16],[208,0],[196,14],[150,18],[90,20],[30,21]].map(p=>[514+p[0],1056+p[1]]);
const SGL=[0];for(let i=1;i<SG.length;i++)SGL.push(SGL[i-1]+Math.hypot(SG[i][0]-SG[i-1][0],SG[i][1]-SG[i-1][1]));
const sgAt=s=>{const d=cl(s)*SGL[SGL.length-1];let i=1;while(i<SGL.length-1&&SGL[i]<d)i++;const m=(d-SGL[i-1])/((SGL[i]-SGL[i-1])||1);return [lp(SG[i-1][0],SG[i][0],m),lp(SG[i-1][1],SG[i][1],m),i];};

// буклет «Рая»: 18×38 см, фото 18×32 снизу (9:16, как экран) — снимок «Рая» в момент нырка
const BR={w:18,h:38,px:60};
let BRO=null;S3.brochure=()=>{if(BRO)return BRO;const cv=mk(1080,2280),x=cv.getContext('2d');x.fillStyle='#f3f1ec';x.fillRect(0,0,1080,2280);
  txt(x,'РАЙ МИЛЛИОНЕРОВ',540,140,{font:'800 88px Man',fill:'#1f3a2c',ls:6});txt(x,'коттеджный посёлок · 21 км от МКАД',540,244,{font:'600 38px Man',fill:'#5f6b63'});
  x.fillStyle='#c9a45c';x.fillRect(440,296,200,6);S3.brochureShot&&S3.brochureShot(x,[0,360,1080,1920]);BRO=cv;return cv;};

// календарь «Мегаполиса»: 34×26 см, 20 px/см; апрель без года, 30 — «пенсия»
const CAL={w:34,h:26,px:20};const CALD=d=>{const p=d+6;return [40+(p%7)*88+44,196+Math.floor(p/7)*52+26];};
let CALT=null;S3.calendar=()=>{if(CALT)return CALT;const cv=mk(680,520),x=cv.getContext('2d');x.fillStyle='#f7f8f6';x.fillRect(0,0,680,520);
  x.fillStyle=NAVY;x.fillRect(0,0,680,110);logo(x,30,32,1);x.fillStyle='#fff';x.font='800 22px Man';
  txt(x,'МЕГАПОЛИС',88,48,{font:'800 22px Man',fill:'#fff',align:'left',ls:2});txt(x,'Б А Н К',88,69,{font:'700 13px Man',fill:'#c9d3e2',align:'left',ls:3});
  txt(x,'АПРЕЛЬ',650,62,{font:'800 52px Man',fill:'#fff',align:'right',ls:2});
  ['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'].forEach((d,i)=>txt(x,d,40+i*88+44,156,{font:'800 18px Man',fill:i>4?'#c0392b':GREY,ls:1}));
  x.fillStyle=LINE;x.fillRect(40,178,616,2);
  for(let d=1;d<=30;d++){const [cx,cy]=CALD(d),wk=((d+6)%7)>4;txt(x,String(d),cx,cy,{font:'700 32px Man',fill:wk?'#c0392b':INK});
    if(d<16){x.strokeStyle='rgba(28,30,36,.7)';x.lineWidth=4;x.lineCap='round';x.beginPath();x.moveTo(cx-22,cy-18);x.lineTo(cx+22,cy+18);x.moveTo(cx+22,cy-18);x.lineTo(cx-22,cy+18);x.stroke();}}
  CALT=cv;return cv;};

// стол — орех, ровный дневной свет
let DSK=null;const deskT=()=>{if(DSK)return DSK;DSK=mk(1120,620);const x=DSK.getContext('2d'),r=rng(5);x.fillStyle='#5e412e';x.fillRect(0,0,1120,620);
  for(let i=0;i<260;i++){const y=r()*620,w=.6+r()*2.2;x.strokeStyle=`rgba(${r()<.5?'34,20,12':'140,100,70'},${.08+r()*.14})`;x.lineWidth=w;x.beginPath();x.moveTo(0,y);
    for(let X=0;X<=1120;X+=70)x.lineTo(X,y+Math.sin(X*.006+i)*6+(r()-.5)*2);x.stroke();}
  x.fillStyle=lg(x,0,0,0,620,[[0,'rgba(255,240,225,.10)'],[.5,'rgba(255,240,225,0)'],[1,'rgba(0,0,0,.08)']]);x.fillRect(0,0,1120,620);return DSK;};

/* ---------- «Рай миллионеров» днём сверху: каким посёлок будет по плану ---------- */
// карта 2520×2520 px (360 м, 7 px/м); стены видны с юга, тени — на юго-восток (солнце с северо-запада)
const TDIVE=22.25,THAND=23.95;
const RW=2520,LAKE={x:1500,y:1120,rx:390,ry:270},RING={x0:430,y0:400,x1:2090,y1:2070,r:280};
const lakeIn=(x,y,k=1)=>Math.hypot((x-LAKE.x)/(LAKE.rx*k),(y-LAKE.y)/(LAKE.ry*k))<1;
const lakeR=a=>1+.07*Math.sin(a*3+.5)+.05*Math.sin(a*5+2.1)+.03*Math.sin(a*9);
// кольцевая дорога: точка по доле длины (скруглённый прямоугольник, по часовой)
const ringPath=(()=>{const L=[],N=480,cx=1270,cy=1238;for(let i=0;i<N;i++){const a=i/N*TAU,rr=1+.07*Math.sin(2*a+.6)+.045*Math.sin(3*a+1.9);L.push([cx+Math.cos(a)*820*rr,cy+Math.sin(a)*805*rr]);}
  const D=[0];for(let i=1;i<=L.length;i++){const a=L[i-1],b=L[i%L.length];D.push(D[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]));}return {L,D,len:D[D.length-1]};})();
const RYB=(()=>{let b=null;ringPath.L.forEach(p=>{if(p[1]>1238&&(!b||Math.abs(p[0]-1260)<Math.abs(b[0]-1260)))b=p;});return b[1];})(),RBX=1260;
const ringAt=s=>{const R=ringPath,d=((s%1)+1)%1*R.len;let i=1;while(R.D[i]<d)i++;const a=R.L[i-1],b=R.L[i%R.L.length],m=(d-R.D[i-1])/(R.D[i]-R.D[i-1]);
  return [lp(a[0],b[0],m),lp(a[1],b[1],m),Math.atan2(b[1]-a[1],b[0]-a[0])];};
const ESTATE=[{x:1060,y:1080,a:-.08,type:5,w:190,d:150,hgt:30,big:1},{x:1520,y:1520,a:.04,type:1,w:200,d:130,hgt:34,big:1}];
const RCOL={walls:'#efece5',wallS:'#cfc9bd',roof:'#d8d5ce',glass:'#3e4b56',hip:'#5b6068',hip2:'#7a7f87',green:'#8ea66d',solar:'#26344a'};
function raiHouse(x,shp,h){const {cx,cy,a,type,w,d,hgt}=h,ca=Math.cos(a),sa=Math.sin(a),T=(lx,ly)=>[cx+lx*ca-ly*sa,cy+lx*sa+ly*ca];
  // контур в местных координатах (фасад к дороге — +y)
  let F;if(type===2)F=[[-w/2,-d/2],[w/2,-d/2],[w/2,d*.05],[-w*.05,d*.05],[-w*.05,d/2],[-w/2,d/2]];
  else if(type===5)F=[[-w/2,-d/2],[w/2,-d/2],[w/2,d/2],[w*.22,d/2],[w*.22,-d*.05],[-w*.22,-d*.05],[-w*.22,d/2],[-w/2,d/2]];
  else F=[[-w/2,-d/2],[w/2,-d/2],[w/2,d/2],[-w/2,d/2]];
  const P=F.map(p=>T(p[0],p[1])),dz=hgt*.34,sx=hgt*.62,sy=hgt*.44;
  // тень: контур + он же со сдвигом (одним путём, чтобы не темнело дважды)
  shp.moveTo(P[0][0],P[0][1]);P.forEach(p=>shp.lineTo(p[0],p[1]));shp.closePath();shp.moveTo(P[0][0]+sx,P[0][1]+sy);P.forEach(p=>shp.lineTo(p[0]+sx,p[1]+sy));shp.closePath();
  for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];shp.moveTo(p[0],p[1]);shp.lineTo(q[0],q[1]);shp.lineTo(q[0]+sx,q[1]+sy);shp.lineTo(p[0]+sx,p[1]+sy);shp.closePath();}
  return ()=>{// стены, что смотрят на юг
    for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length],nx=q[1]-p[1],ny=-(q[0]-p[0]);if(ny<=0)continue;const lit=nx<0;
      x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q[0],q[1]);x.lineTo(q[0],q[1]-dz);x.lineTo(p[0],p[1]-dz);x.closePath();x.fillStyle=lit?RCOL.walls:RCOL.wallS;x.fill();
      const L=Math.hypot(q[0]-p[0],q[1]-p[1]),n=Math.floor(L/26);if(type!==3)for(let k=0;k<n;k++){const m0=(k+.2)/n,m1=(k+.8)/n;x.beginPath();x.moveTo(lp(p[0],q[0],m0),lp(p[1],q[1],m0)-dz*.12);
        x.lineTo(lp(p[0],q[0],m1),lp(p[1],q[1],m1)-dz*.12);x.lineTo(lp(p[0],q[0],m1),lp(p[1],q[1],m1)-dz*.86);x.lineTo(lp(p[0],q[0],m0),lp(p[1],q[1],m0)-dz*.86);x.closePath();x.fillStyle=RCOL.glass;x.fill();}}
    const R=P.map(p=>[p[0],p[1]-dz]),path=()=>{x.beginPath();x.moveTo(R[0][0],R[0][1]);R.forEach(p=>x.lineTo(p[0],p[1]));x.closePath();};
    if(type===3){// вальмовая крыша: четыре ската разного тона
      const c=T(0,0),cz=[c[0],c[1]-dz],r1=T(-w*.22,0),r2=T(w*.22,0),R1=[r1[0],r1[1]-dz-hgt*.12],R2=[r2[0],r2[1]-dz-hgt*.12],[a0,b0,c0,d0]=R;
      [[a0,b0,R2,R1,'#7d838b'],[b0,c0,R2,null,'#5e636b'],[c0,d0,R1,R2,'#4f545b'],[d0,a0,R1,null,'#868b93']].forEach(([p,q,u,v,col])=>{x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q[0],q[1]);x.lineTo(u[0],u[1]);if(v)x.lineTo(v[0],v[1]);x.closePath();x.fillStyle=col;x.fill();});
      x.strokeStyle='rgba(30,32,36,.35)';x.lineWidth=1.5;x.beginPath();x.moveTo(R1[0],R1[1]);x.lineTo(R2[0],R2[1]);x.stroke();return;}
    path();x.fillStyle=RCOL.roof;x.fill();x.strokeStyle='#f6f4ef';x.lineWidth=3;x.stroke();
    x.save();path();x.clip();x.translate(...T(0,0));x.translate(0,-dz);x.rotate(a);
    if(type===1){x.fillStyle='rgba(120,150,170,.55)';x.fillRect(-w*.3,-d*.12,w*.6,d*.16);x.fillStyle='#b8946c';x.fillRect(w*.08,d*.12,w*.36,d*.28);for(let k=0;k<6;k++){x.fillStyle='rgba(80,55,35,.25)';x.fillRect(w*.08,d*.12+k*d*.05,w*.36,1.5);}}
    if(type===2){x.fillStyle=RCOL.green;x.fillRect(-w/2,-d/2,w*.45,d);const rr=rng(cx|0);for(let k=0;k<26;k++){x.fillStyle=`rgba(${rr()<.5?'70,100,50':'190,205,150'},.5)`;x.beginPath();x.arc(-w/2+rr()*w*.45,-d/2+rr()*d,2+rr()*4,0,TAU);x.fill();}}
    if(type===4){x.fillStyle=RCOL.solar;for(let j=0;j<3;j++)for(let i=0;i<5;i++){x.fillRect(-w*.42+i*w*.17,-d*.36+j*d*.25,w*.15,d*.2);}x.strokeStyle='rgba(160,190,230,.35)';x.lineWidth=1;for(let i=0;i<5;i++)x.strokeRect(-w*.42+i*w*.17,-d*.36,w*.15,d*.7);}
    if(type===5){x.fillStyle='#7fd0de';x.fillRect(-w*.17,d*.0,w*.34,d*.4);x.strokeStyle='#fff';x.lineWidth=4;x.strokeRect(-w*.17,d*.0,w*.34,d*.4);}
    x.restore();};}
let x;   // контекст запекания
let RAI=null;S3.rai=()=>{if(RAI)return RAI;RAI=mk(RW,RW);x=RAI.getContext('2d');const r=rng(2012);
  // лес вокруг и газон посёлка
  x.fillStyle='#4f6b45';x.fillRect(0,0,RW,RW);x.fillStyle='#a7b88a';x.beginPath();x.roundRect(150,140,RW-300,RW-190,90);x.fill();
  for(let i=0;i<900;i++){x.fillStyle=`rgba(${r()<.5?'120,140,95':'185,198,150'},${.05+r()*.08})`;x.beginPath();x.ellipse(150+r()*(RW-300),140+r()*(RW-190),30+r()*80,14+r()*40,r()*3,0,TAU);x.fill();}
  // озеро
  const lakeP=(k,dr=0)=>{x.beginPath();for(let i=0;i<=96;i++){const a=i/96*TAU,rr=lakeR(a)*k;x.lineTo(LAKE.x+Math.cos(a)*(LAKE.rx*rr+dr),LAKE.y+Math.sin(a)*(LAKE.ry*rr+dr));}x.closePath();};
  lakeP(1,18);x.fillStyle='#d8cdae';x.fill();lakeP(1,6);x.fillStyle='#bdb7a6';x.fill();lakeP(1);x.fillStyle=rg(x,LAKE.x+20,LAKE.y,10,LAKE.x,LAKE.y,LAKE.rx*1.02,[[0,'#24607e'],[.5,'#337c9a'],[.8,'#4f9fb3'],[.93,'#76c1c3'],[1,'#a2dcd0']]);x.fill();
  [[.35,'out'],[2.4,'out'],[4.3,'out']].forEach(([a])=>{const rr=lakeR(a),sx=LAKE.x+Math.cos(a)*LAKE.rx*rr,sy=LAKE.y+Math.sin(a)*LAKE.ry*rr,ex=LAKE.x+Math.cos(a)*LAKE.rx*rr*.8,ey=LAKE.y+Math.sin(a)*LAKE.ry*rr*.8,an=Math.atan2(ey-sy,ex-sx),L=Math.hypot(ex-sx,ey-sy);
    x.save();x.translate(sx,sy);x.rotate(an);x.fillStyle='rgba(16,40,50,.35)';x.fillRect(6,4,L,16);x.fillStyle='#a07d58';x.fillRect(0,-8,L,16);for(let k=0;k<L;k+=6){x.fillStyle='rgba(70,48,30,.35)';x.fillRect(k,-8,1.4,16);}x.fillRect(L-22,-20,22,40);x.fillStyle='#a07d58';x.fillRect(L-22,-20,22,40);x.restore();});
  // дороги: асфальт, бордюр, разметка
  const road=(pts,w)=>{x.lineJoin='round';x.lineCap='round';x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.strokeStyle='#d1d2cd';x.lineWidth=w+8;x.stroke();x.strokeStyle='#878c91';x.lineWidth=w;x.stroke();
    x.setLineDash([18,22]);x.strokeStyle='rgba(245,245,240,.7)';x.lineWidth=2.5;x.stroke();x.setLineDash([]);};
  road([...ringPath.L,ringPath.L[0]],44);road([[RBX-30,RW+20],[RBX-30,RYB+40]],34);road([[RBX+30,RW+20],[RBX+30,RYB+40]],34);
  x.fillStyle='#8aa56c';x.fillRect(RBX-12,RYB+60,24,RW-RYB);   // бульвар с газоном посередине
  // круговая развязка с фонтаном у въезда
  x.strokeStyle='#d1d2cd';x.lineWidth=52;x.beginPath();x.arc(RBX,RYB,78,0,TAU);x.stroke();x.strokeStyle='#878c91';x.lineWidth=44;x.stroke();
  x.fillStyle='#9fb67f';x.beginPath();x.arc(RBX,RYB,56,0,TAU);x.fill();x.fillStyle='#e9e6de';x.beginPath();x.arc(RBX,RYB,30,0,TAU);x.fill();x.fillStyle='#6fc0d2';x.beginPath();x.arc(RBX,RYB,24,0,TAU);x.fill();
  x.fillStyle='#ffffff';x.beginPath();x.arc(RBX,RYB,6,0,TAU);x.fill();
  // подъезды к усадьбам у воды
  ESTATE.forEach(E=>{let b=null;ringPath.L.forEach(p=>{const d=Math.hypot(p[0]-E.x,p[1]-E.y);if(!b||d<b[2])b=[p[0],p[1],d];});road([[b[0],b[1]],[lp(b[0],E.x,.55),lp(b[1],E.y,.55)+30],[E.x,E.y+120]],30);});
  // участки вдоль кольца: газон, живая изгородь, подъезд, бассейн, настил
  const plots=[],shp=new Path2D(),tops=[],trees=[],props=[];
  const tree=(tx,ty,rr,kind)=>{trees.push([tx,ty,rr,kind]);shp.moveTo(tx+rr*.85+rr,ty+rr*.6);shp.ellipse(tx+rr*.85,ty+rr*.6,rr*1.05,rr*.9,0,0,TAU);};
  for(let s=0;s<1;s+=1/26)for(const side of [1,-1]){const [px,py,ang]=ringAt(s),nx=Math.sin(ang)*side,ny=-Math.cos(ang)*side,pc=[px+nx*170,py+ny*170];
    if(side<0&&(lakeIn(pc[0],pc[1],1.42)||ESTATE.some(e=>Math.hypot(e.x-pc[0],e.y-pc[1])<300)))continue;if(Math.hypot(pc[0]-RBX,pc[1]-RYB)<250||(Math.abs(pc[0]-RBX)<120&&pc[1]>RYB))continue;
    if(pc[0]<190||pc[0]>RW-190||pc[1]<180||pc[1]>RW-150)continue;plots.push({x:pc[0],y:pc[1],a:Math.atan2(-nx,ny),i:plots.length});}
  plots.forEach(P=>{x.save();x.translate(P.x,P.y);x.rotate(P.a);const rr=rng(P.i*7+3);
    x.fillStyle=rr()<.5?'#a9bd88':'#9fb47f';x.fillRect(-108,-125,216,250);for(let k=0;k<9;k++){x.fillStyle='rgba(255,255,240,.05)';x.fillRect(-108+k*24,-125,12,250);}
    x.strokeStyle='#5f7f4c';x.lineWidth=9;x.strokeRect(-104,-121,208,242);
    x.fillStyle='#cbc6bb';x.fillRect(-18-rr()*40,60,40,70);   // подъезд к дороге (дорога у +y)
    const pw=56+rr()*30,ph=26+rr()*16,px2=-60+rr()*40,py2=-100;x.fillStyle='#b48f68';x.fillRect(px2-14,py2-10,pw+28,ph+44);
    x.fillStyle=lg(x,0,py2,0,py2+ph,[[0,'#8bd8e4'],[1,'#4fb0c6']]);x.fillRect(px2,py2,pw,ph);x.strokeStyle='#f4f4f0';x.lineWidth=4;x.strokeRect(px2,py2,pw,ph);
    props.push({x:P.x,y:P.y,a:P.a,lx:px2+pw+4,ly:py2+ph+8,u:rr()});x.restore();
    const ca=Math.cos(P.a),sa=Math.sin(P.a),T=(lx,ly)=>[P.x+lx*ca-ly*sa,P.y+lx*sa+ly*ca],ty=[1,2,3,4,5][P.i%5],hc=T(0,4);
    tops.push(raiHouse(x,shp,{cx:hc[0],cy:hc[1],a:P.a,type:ty,w:ty===5?150:ty===2?140:118+rr()*20,d:ty===5?110:82+rr()*14,hgt:22+rr()*10}));
    for(const [lx,ly] of [[-80,-100],[82,-96],[-84,40],[84,52]])if(rr()<.75){const t2=T(lx+rr()*10,ly+rr()*10);tree(t2[0],t2[1],13+rr()*15,rr()<.2?1:0);}
    if(rr()<.7){const cp=T(-2,92);props.push({car:1,x:cp[0],y:cp[1],a:P.a+Math.PI/2,col:['#f2f2f0','#1e2228','#9aa1a8','#21344f','#6b1f24'][P.i%5]});}});
  // большие усадьбы у воды
  ESTATE.forEach((E,i)=>{x.save();x.translate(E.x,E.y);x.rotate(E.a);x.fillStyle='#a3ba84';x.beginPath();x.roundRect(-190,-170,380,330,30);x.fill();x.strokeStyle='#5f7f4c';x.lineWidth=10;x.stroke();
    x.fillStyle='#b48f68';x.fillRect(-150,90,300,56);x.fillStyle=lg(x,0,98,0,140,[[0,'#8bd8e4'],[1,'#4fb0c6']]);x.fillRect(-120,98,170,40);x.strokeStyle='#f4f4f0';x.lineWidth=5;x.strokeRect(-120,98,170,40);
    props.push({x:E.x,y:E.y,a:E.a,lx:70,ly:110,u:.3+i*.4,n:3});x.restore();tops.push(raiHouse(x,shp,{cx:E.x,cy:E.y-30,a:E.a,type:E.type,w:E.w,d:E.d,hgt:E.hgt}));
    [[-170,-150],[170,-150],[-175,40],[175,30],[-90,-160],[90,-165]].forEach(([lx,ly],k)=>{const ca=Math.cos(E.a),sa=Math.sin(E.a);tree(E.x+lx*ca-ly*sa,E.y+lx*sa+ly*ca,20+((k*37)%14),k%3===0?1:0);});});
  // деревья вдоль улиц и у озера, лес снаружи
  for(let s=0;s<1;s+=1/90){const [px,py,ang]=ringAt(s);for(const side of [1,-1]){const nx=Math.sin(ang)*side,ny=-Math.cos(ang)*side,q=[px+nx*36,py+ny*36];if(!lakeIn(q[0],q[1],1.1)&&r()<.8)tree(q[0],q[1],11+r()*5,0);}}
  for(let i=0;i<70;i++){const a=r()*TAU,k=1.13+r()*.2;tree(LAKE.x+Math.cos(a)*LAKE.rx*lakeR(a)*k,LAKE.y+Math.sin(a)*LAKE.ry*lakeR(a)*k,12+r()*14,r()<.3?1:0);}
  for(let i=0;i<1500;i++){const tx=r()*RW,ty=r()*RW;if(tx>165&&tx<RW-165&&ty>155&&ty<RW-60)continue;tree(tx,ty,16+r()*18,r()<.5?1:0);}
  // въезд: будка, шлагбаум, табличка
  x.fillStyle='rgba(24,40,28,.3)';x.fillRect(RBX+66,2296,62,50);x.fillStyle='#ece8df';x.fillRect(RBX+60,2290,60,46);x.fillStyle='#c4bdb0';x.fillRect(RBX+60,2276,60,14);
  [-58,58].forEach(dx=>{x.fillStyle='rgba(24,40,28,.3)';x.fillRect(RBX+dx-6,2312,22,22);x.fillStyle='#e6e1d6';x.fillRect(RBX+dx-11,2306,22,22);x.fillStyle='#c9a45c';x.fillRect(RBX+dx-11,2306,22,4);});
  x.strokeStyle='#2a2e33';x.lineWidth=4;x.beginPath();x.moveTo(RBX-47,2316);x.lineTo(RBX+47,2316);x.stroke();
  x.fillStyle='#1f2b24';x.fillRect(RBX-205,2340,130,34);txt(x,'РАЙ МИЛЛИОНЕРОВ',RBX-140,2357,{font:'800 13px Man',fill:'#e8e2cf',ls:1});
  {x.save();x.translate(860,1500);x.rotate(.28);x.fillStyle='rgba(24,40,28,.28)';x.fillRect(-74,-40,160,92);x.fillStyle='#c46d4a';x.fillRect(-80,-46,160,92);x.fillStyle='#4f8f6b';x.fillRect(-60,-30,120,60);
    x.strokeStyle='#f4f2ec';x.lineWidth=2.4;x.strokeRect(-60,-30,120,60);x.beginPath();x.moveTo(0,-30);x.lineTo(0,30);x.moveTo(-60,-18);x.lineTo(60,-18);x.moveTo(-60,18);x.lineTo(60,18);x.moveTo(-30,-18);x.lineTo(-30,18);x.moveTo(30,-18);x.lineTo(30,18);x.stroke();x.restore();
    tops.push(raiHouse(x,shp,{cx:880,cy:1330,a:.28,type:1,w:110,d:70,hgt:16}));}
  // мостки и тени одним слоем
  x.fillStyle='#a07d58';x.fillRect(1170,1180,90,16);x.fillRect(1250,1172,26,32);
  x.fillStyle='rgba(24,40,28,.30)';x.fill(shp,'nonzero');
  tops.forEach(f=>f());
  // кроны: светлый бок к солнцу, тёмный — от него
  const TC=[['#4d6e3c','#6c8f4e','#90b06a'],['#5a7a3e','#7a9a52','#a3be74'],['#42633d','#5f8250','#86a670'],['#56723f','#768f4f','#9cb36f']];
  trees.forEach(([tx,ty,rr,kind],i)=>{const C=TC[i%4];if(kind){x.fillStyle='#3f5a3a';x.beginPath();for(let k=0;k<14;k++){const a=k/14*TAU,q=k%2?rr*.55:rr;x.lineTo(tx+Math.cos(a)*q,ty+Math.sin(a)*q);}x.closePath();x.fill();
      x.fillStyle='rgba(150,180,120,.35)';x.beginPath();x.arc(tx-rr*.25,ty-rr*.25,rr*.35,0,TAU);x.fill();return;}
    x.fillStyle=C[0];x.beginPath();x.arc(tx,ty,rr,0,TAU);x.fill();x.fillStyle=C[1];for(const [ox,oy,k] of [[-.2,-.22,.72],[.25,-.05,.5],[-.05,.25,.5]]){x.beginPath();x.arc(tx+ox*rr,ty+oy*rr,rr*k,0,TAU);x.fill();}
    x.fillStyle=C[2];x.beginPath();x.arc(tx-rr*.32,ty-rr*.34,rr*.36,0,TAU);x.fill();});
  // шезлонги и зонтики у бассейнов, машины во дворах
  props.forEach(p=>{x.save();x.translate(p.x,p.y);x.rotate(p.a);if(p.car){x.restore();raiCar(x,p.x,p.y,p.a,p.col,0);return;}
    const n=p.n||2;for(let k=0;k<n;k++){x.fillStyle='rgba(30,40,30,.25)';x.fillRect(p.lx+k*18+3,p.ly+3,12,28);x.fillStyle='#f7f6f2';x.fillRect(p.lx+k*18,p.ly,12,28);x.fillStyle='#d9d4c8';x.fillRect(p.lx+k*18,p.ly,12,8);}
    const ux=p.lx+n*18+18,uy=p.ly+10,ur=17;x.fillStyle='rgba(30,40,30,.25)';x.beginPath();x.arc(ux+9,uy+7,ur,0,TAU);x.fill();
    for(let k=0;k<8;k++){x.fillStyle=k%2?(p.u>.5?'#1f3550':'#efe9dc'):(p.u>.5?'#2c4a6c':'#fbf8f1');x.beginPath();x.moveTo(ux,uy);x.arc(ux,uy,ur,k/8*TAU,(k+1)/8*TAU);x.closePath();x.fill();}x.restore();});
  return RAI;};
function raiCar(c,X,Y,a,col,sh){c.save();c.translate(X,Y);c.rotate(a);c.fillStyle='rgba(20,30,22,.32)';c.beginPath();c.roundRect(-14,-5,32,15,5);c.fill();
  c.fillStyle=col;c.beginPath();c.roundRect(-16,-7,32,14,5);c.fill();c.fillStyle='rgba(30,36,44,.85)';c.fillRect(4,-5.5,6,11);c.fillRect(-12,-5,4,10);
  c.fillStyle='rgba(255,255,255,.22)';c.fillRect(-7,-5,10,10);c.restore();}
// камера дрона: центр, масштаб, поворот — одна на оба варианта
S3.raiV=t=>{const u=cl((t-TDIVE)/(THAND-TDIVE)),e=(u*u*u-2*u*u+u)*.6+(3*u*u-2*u*u*u)+Math.min(0,t-TDIVE)*.35;return {cx:lp(1265,1330,e)+6*Math.sin(t*.7),cy:lp(1300,1205,e),s:.47*Math.pow(2.3,e)+.006*(t-21.4),a:lp(0,-.13,e)};};
const VILLA=[{x:ESTATE[0].x,y:ESTATE[0].y-50,t0:22.62,v:2400000,l:'ВИЛЛА · 1,2 ГА'},{x:ESTATE[1].x,y:ESTATE[1].y-50,t0:23.06,v:3200000,l:'ВИЛЛА У ВОДЫ · 1,6 ГА'}];
S3.raiDraw=(c,t,o={})=>{const V=o.V||S3.raiV(t),img=S3.rai();c.save();c.fillStyle='#4f6b45';c.fillRect(0,0,W,H);c.translate(540,960);c.rotate(V.a);c.scale(V.s,V.s);c.translate(-V.cx,-V.cy);
  c.imageSmoothingQuality='high';c.drawImage(img,0,0);
  // блики на воде
  const r=rng(9);for(let i=0;i<70;i++){const a=r()*TAU,k=Math.sqrt(r())*.9,px=LAKE.x+Math.cos(a)*LAKE.rx*k,py=LAKE.y+Math.sin(a)*LAKE.ry*k,tw=Math.pow(Math.max(0,Math.sin(t*3.1+i*1.7)),6);
    if(tw>.05){c.fillStyle=`rgba(255,255,250,${.75*tw})`;c.fillRect(px-6,py-1,12,2);}}
  // лодка со следом
  {const a=t*.32+1.1,bx=LAKE.x+Math.cos(a)*LAKE.rx*.55,by=LAKE.y+Math.sin(a)*LAKE.ry*.55,h=a+Math.PI/2;
    for(let k=1;k<9;k++){const b=a-k*.035,wx=LAKE.x+Math.cos(b)*LAKE.rx*.55,wy=LAKE.y+Math.sin(b)*LAKE.ry*.55,sp=k*5;c.strokeStyle=`rgba(240,248,250,${.5-.05*k})`;c.lineWidth=2.5;
      c.beginPath();c.moveTo(wx-Math.cos(h+1.57)*sp,wy-Math.sin(h+1.57)*sp);c.lineTo(wx,wy);c.lineTo(wx+Math.cos(h+1.57)*sp,wy+Math.sin(h+1.57)*sp);c.stroke();}
    c.save();c.translate(bx,by);c.rotate(h);c.fillStyle='rgba(20,40,50,.3)';c.beginPath();c.ellipse(4,4,22,8,0,0,TAU);c.fill();c.fillStyle='#fbfbf8';c.beginPath();c.moveTo(24,0);c.quadraticCurveTo(10,-9,-18,-7);c.lineTo(-18,7);c.quadraticCurveTo(10,9,24,0);c.fill();
    c.fillStyle='#c9ced3';c.fillRect(-6,-4,10,8);c.restore();}
  // машины по кольцу и по бульвару
  for(let i=0;i<14;i++){const dir=i%2?1:-1,s=(i/14+dir*t*.018+.03*i)%1,[px,py,ang]=ringAt(s),nx=Math.sin(ang),ny=-Math.cos(ang),off=dir*10;raiCar(c,px+nx*off,py+ny*off,dir>0?ang:ang+Math.PI,['#f2f2f0','#1e2228','#9aa1a8','#21344f','#ffffff','#5a1d22'][i%6]);}
  for(let i=0;i<3;i++){const yy=RW-((t*90+i*420)%(RW-RYB+100));raiCar(c,RBX+30,yy,-Math.PI/2,['#1e2228','#f2f2f0','#9aa1a8'][i]);}
  // птицы и тени облаков
  for(let i=0;i<5;i++){const bx=900+i*60+t*120,by=1500-i*30-t*40+Math.sin(i)*20,fl=Math.sin(t*11+i);c.strokeStyle='rgba(20,30,25,.25)';c.lineWidth=3;c.beginPath();c.moveTo(bx+30-9,by+24-3*fl);c.lineTo(bx+30,by+24);c.lineTo(bx+30+9,by+24-3*fl);c.stroke();
    c.strokeStyle='#f4f4f0';c.beginPath();c.moveTo(bx-9,by-3*fl);c.lineTo(bx,by);c.lineTo(bx+9,by-3*fl);c.stroke();}
  c.globalCompositeOperation='multiply';{const cx=-300+(t-21.6)*640,cy=1500-(t-21.6)*180;c.fillStyle=rg(c,cx,cy,0,cx,cy,520,[[0,'rgba(110,122,134,.32)'],[.6,'rgba(160,170,180,.18)'],[1,'rgba(255,255,255,0)']]);c.fillRect(cx-520,cy-520,1040,1040);}
  for(let i=0;i<3;i++){const cx=600+i*800+t*60,cy=700+i*500;c.fillStyle=rg(c,cx,cy,0,cx,cy,420,[[0,'rgba(120,130,140,.22)'],[1,'rgba(255,255,255,0)']]);c.fillRect(cx-420,cy-420,840,840);}
  c.globalCompositeOperation='source-over';
  const M=c.getTransform();c.restore();
  // ценники над усадьбами — счётчик набегает
  if(!o.noTag)VILLA.forEach(v=>{const k=sg(t,v.t0,v.t0+.5),fade=1-ss(t,23.62,23.82);if(k<=0||fade<=0)return;const p=M.transformPoint(new DOMPoint(v.x,v.y)),n=Math.round(v.v*sm(k)/10000)*10000;
    const s='€ '+n.toLocaleString('ru-RU').replace(/\s/g,' '),left=p.x<540,bx=p.x+(left?60:-60),by=p.y-190,al=fade*cl(k*4);c.save();c.globalAlpha=al;
    c.strokeStyle='#d8b56a';c.lineWidth=2.5;c.beginPath();c.moveTo(p.x,p.y);c.lineTo(bx,by+44);c.stroke();c.fillStyle='#d8b56a';c.beginPath();c.arc(p.x,p.y,7,0,TAU);c.fill();c.strokeStyle='rgba(216,181,106,.5)';c.lineWidth=2;c.beginPath();c.arc(p.x,p.y,13+6*Math.sin(t*6),0,TAU);c.stroke();
    c.font='800 48px Man';const w=Math.max(c.measureText(s).width,c.measureText('€ 0 000 000').width)+52,x0=left?bx:bx-w;
    c.fillStyle='rgba(12,16,22,.68)';c.beginPath();c.roundRect(x0,by-46,w,96,14);c.fill();c.strokeStyle='rgba(216,181,106,.75)';c.lineWidth=1.6;c.stroke();
    c.fillStyle='rgba(255,255,255,.08)';c.beginPath();c.roundRect(x0+2,by-44,w-4,30,[12,12,0,0]);c.fill();
    txt(c,v.l,x0+26,by-22,{font:'700 18px Man',fill:'#d8b56a',align:'left',ls:2});txt(c,s,x0+26,by+20,{font:'800 48px Man',fill:'#f7f3ea',align:'left'});c.restore();});};
// снимок «Рая» в прямоугольник: фото в буклете (момент нырка) и план участка на договоре
const raiShot=(x,R,t)=>{const k=R[2]/1080,b=mk(Math.round(1080*k),Math.round(1920*k)),bc=b.getContext('2d');bc.setTransform(k,0,0,k,0,0);S3.raiDraw(bc,t,{noTag:1});x.drawImage(b,R[0],R[1],R[2],R[3]);};
const HI={};const hiShot=t=>{if(HI[t])return HI[t];const b=mk(1080,1920);S3.raiDraw(b.getContext('2d'),t,{noTag:1});return HI[t]=b;};

S3.brochureShot=(x,R)=>raiShot(x,R,TDIVE);S3.contractThumb=(x,R)=>raiShot(x,R,THAND);

/* ---------- Москва за окном днём: Сити слева, высотка справа, река, набережная с машинами ---------- */
const MW=3200,MH=1600,HZ=690;
const ROADY=u=>1188-u*.022+14*Math.sin(u*.0016),ROAD2=u=>1012-u*.012;
let MOS=null;const moscow=()=>{if(MOS)return MOS;MOS=mk(MW*2,MH*2);const x=MOS.getContext('2d'),r=rng(77);x.scale(2,2);
  // небо: чистый градиент, высокие перистые полосы вместо «ватных шариков»
  x.fillStyle=lg(x,0,0,0,HZ,[[0,'#84aed2'],[.6,'#b6d0e4'],[1,'#e1ebf0']]);x.fillRect(0,0,MW,HZ+20);
  for(let i=0;i<9;i++){const cx=r()*MW,cy=90+r()*380,w=260+r()*520,h=4+r()*9;x.save();x.translate(cx,cy);x.rotate(-.03+r()*.06);
    x.fillStyle=`rgba(255,255,255,${.28+r()*.25})`;x.beginPath();x.ellipse(0,0,w,h,0,0,TAU);x.fill();x.fillStyle='rgba(255,255,255,.22)';x.beginPath();x.ellipse(w*.2,-h*.6,w*.5,h*.45,0,0,TAU);x.fill();x.restore();}
  // дальний горизонт: светлые чёткие коробки (воздушная перспектива — цветом, не размытием)
  {let u=-10;while(u<MW){const w=26+r()*60,h=8+r()*36;x.fillStyle=r()<.5?'#c7d4dd':'#bccbd5';x.fillRect(u,HZ+42-h,w,h+4);if(r()<.15){x.fillStyle='#b3c3ce';x.fillRect(u+w*.5,HZ+42-h-14,1.4,14);}u+=w+1;}}
  // башня: светлая грань, тёмная грань, этажи, переплёт, отражение неба
  const tower=(cx,w,h,st)=>{const b=HZ+44,top=b-h,fw=w*.62,x0=cx-w/2,x1=x0+fw,x2=cx+w/2,br=st==='bronze';
    const L0=br?'#c5a77d':'#a9c3d7',L1=br?'#a88a62':'#8fabc2',D0=br?'#8a7051':'#6d89a3',topY=k=>st==='slant'?top+k*h*.08:top;
    x.fillStyle=lg(x,0,top,0,b,[[0,L0],[1,L1]]);x.beginPath();x.moveTo(x0,b);x.lineTo(x0,topY(0));x.lineTo(x1,topY(.62));x.lineTo(x1,b);x.fill();
    x.fillStyle=D0;x.beginPath();x.moveTo(x1,b);x.lineTo(x1,topY(.62));x.lineTo(x2,topY(1));x.lineTo(x2,b);x.fill();
    x.save();x.beginPath();x.moveTo(x0,b);x.lineTo(x0,topY(0));x.lineTo(x2,topY(1));x.lineTo(x2,b);x.closePath();x.clip();
    for(let y=top+5;y<b;y+=5.5){x.fillStyle='rgba(255,255,255,.13)';x.fillRect(x0,y,fw,.7);x.fillStyle='rgba(20,34,52,.16)';x.fillRect(x1,y,w-fw,.7);}
    for(let xx=x0+6;xx<x1;xx+=7){x.fillStyle='rgba(30,50,70,.09)';x.fillRect(xx,top,.6,h);}
    x.fillStyle='rgba(255,255,255,.22)';x.beginPath();x.moveTo(x0,top+h*.34);x.lineTo(x1,top+h*.12);x.lineTo(x1,top+h*.2);x.lineTo(x0,top+h*.44);x.fill();
    x.fillStyle='rgba(255,255,255,.35)';x.fillRect(x0,top,.9,h);x.restore();
    if(st==='spire'){x.fillStyle=D0;x.beginPath();x.moveTo(cx-3,top);x.lineTo(cx,top-110);x.lineTo(cx+3,top);x.fill();x.fillStyle='rgba(255,255,255,.5)';x.fillRect(cx-1,top-108,.8,100);}
    if(br){for(let k=1;k<4;k++){x.fillStyle=k%2?L1:D0;x.fillRect(x0+k*w*.08,top-k*16,w-k*w*.16,16);}}};
  // Москва-Сити: левее центра (за плечом шефа), спираль «Эволюции»
  for(let k=0;k<26;k++){const y=HZ+44-k*12.5,o=9*Math.sin(k*.42);x.fillStyle=k%2?'#9fb7c9':'#89a3b8';x.beginPath();x.moveTo(1040+o-30,y);x.lineTo(1040+o+30,y);x.lineTo(1040-o+30,y-12.5);x.lineTo(1040-o-30,y-12.5);x.fill();}
  [[1120,70,300,'flat'],[1196,84,415,'slant'],[1278,100,525,'spire'],[1372,90,455,'bronze'],[1458,80,382,'flat'],[1528,68,330,'slant'],[1590,58,262,'flat']].forEach(a=>tower(...a));
  // высотки-жилые в дымке по краям
  [[420,60,190],[520,50,150],[2260,58,180],[2650,66,210],[2980,54,160],[260,46,140]].forEach(([cx,w,h])=>{x.fillStyle='#bccad5';x.fillRect(cx-w/2,HZ+44-h,w*.62,h);x.fillStyle='#a6b6c3';x.fillRect(cx-w/2+w*.62,HZ+44-h,w*.38,h);
    for(let y=HZ+44-h+5;y<HZ+44;y+=6){x.fillStyle='rgba(90,110,130,.18)';x.fillRect(cx-w/2+3,y,w-6,1.6);}});
  // сталинская высотка справа: шпиль, звезда, окна
  {const cx=1900,b=HZ+40,st='#d6ccb9',sh='#ab9d88';const blk=(w,h,y)=>{x.fillStyle=st;x.fillRect(cx-w/2,y-h,w*.56,h);x.fillStyle=sh;x.fillRect(cx-w/2+w*.56,y-h,w*.44,h);
      for(let yy=y-h+7;yy<y-3;yy+=9)for(let xx=cx-w/2+5;xx<cx+w/2-5;xx+=8){x.fillStyle='rgba(70,60,50,.32)';x.fillRect(xx,yy,3.4,4.6);}x.fillStyle='rgba(255,255,255,.3)';x.fillRect(cx-w/2,y-h,w,1.2);};
    blk(300,90,b);x.fillStyle=sh;x.fillRect(cx-210,b-60,60,60);x.fillRect(cx+150,b-60,60,60);blk(150,110,b-90);blk(96,70,b-200);blk(56,50,b-270);
    x.fillStyle=sh;x.beginPath();x.moveTo(cx-20,b-320);x.lineTo(cx,b-430);x.lineTo(cx+20,b-320);x.fill();x.fillStyle=st;x.beginPath();x.moveTo(cx-20,b-320);x.lineTo(cx,b-430);x.lineTo(cx-4,b-320);x.fill();
    x.fillStyle='#e0b857';x.beginPath();for(let k=0;k<10;k++){const a=k/10*TAU-Math.PI/2,q=k%2?5:12;x.lineTo(cx+Math.cos(a)*q,b-438+Math.sin(a)*q);}x.fill();}
  // средний город рядами: дальше — светлее и холоднее, ближе — плотнее; у каждого дома светлая и тёмная грань, окна
  for(let row=0;row<7;row++){const y0=HZ+56+row*44,sc=1+row*.42,kk=row/6,c0=[200-kk*44,210-kk*44,218-kk*40].map(v=>v|0);let u=-30;
    while(u<MW){const w=(44+r()*76)*sc,h=(16+r()*42)*sc,fw=w*.7,yt=y0-h*.45;x.fillStyle=`rgb(${c0[0]+8},${c0[1]+8},${c0[2]+8})`;x.fillRect(u,yt,fw,h*.45+50*sc);
      x.fillStyle=`rgb(${c0[0]-22},${c0[1]-20},${c0[2]-14})`;x.fillRect(u+fw,yt,w-fw,h*.45+50*sc);x.fillStyle='rgba(255,255,255,.4)';x.fillRect(u,yt,w,1.4*sc);
      for(let yy=yt+5*sc;yy<y0+40*sc;yy+=7*sc)for(let xx=u+4*sc;xx<u+fw-5*sc;xx+=7*sc){x.fillStyle=r()<.12?'rgba(230,240,250,.55)':'rgba(70,84,98,.28)';x.fillRect(xx,yy,3.2*sc,3.6*sc);}
      u+=w+(3+r()*12)*sc;}}
  // парк, вторая дорога
  for(let i=0;i<60;i++){const tx=r()*MW,ty=972+r()*22,rr=14+r()*22;x.fillStyle='#6f8b5c';x.beginPath();x.arc(tx,ty,rr,0,TAU);x.fill();x.fillStyle='#8aa672';x.beginPath();x.arc(tx-rr*.25,ty-rr*.3,rr*.6,0,TAU);x.fill();}
  x.strokeStyle='#9a9fa4';x.lineWidth=16;x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,ROAD2(u));x.stroke();x.strokeStyle='rgba(255,255,255,.6)';x.lineWidth=1.2;x.setLineDash([10,12]);x.stroke();x.setLineDash([]);
  // река с набережной и мост
  x.fillStyle='#cfc8ba';x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,1036-u*.016);for(let u=MW;u>=0;u-=40)x.lineTo(u,1162-u*.022);x.fill();
  x.fillStyle=lg(x,0,1040,0,1150,[[0,'#7aa0b6'],[1,'#9fbccb']]);x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,1046-u*.016);for(let u=MW;u>=0;u-=40)x.lineTo(u,1150-u*.022);x.fill();
  for(let i=0;i<140;i++){const u=r()*MW,y=1050-u*.016+r()*(100-u*.006);x.fillStyle='rgba(255,255,255,.5)';x.fillRect(u,y,10+r()*26,1.6);}
  x.fillStyle='#c4bfb5';x.beginPath();x.moveTo(1640,1040);x.lineTo(1720,1036);x.lineTo(1760,1160);x.lineTo(1676,1166);x.fill();x.strokeStyle='#8f8a80';x.lineWidth=2.5;x.stroke();
  for(let k=0;k<6;k++){x.fillStyle='#a7a196';x.fillRect(1650+k*14,1040+k*21,6,5);}
  // ближняя набережная — дорога с разметкой и тротуаром
  x.fillStyle='#bdb7ab';x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,ROADY(u)-30);for(let u=MW;u>=0;u-=40)x.lineTo(u,ROADY(u)-24);x.fill();
  x.fillStyle='#82878c';x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,ROADY(u)-24);for(let u=MW;u>=0;u-=40)x.lineTo(u,ROADY(u)+24);x.fill();
  x.setLineDash([26,26]);x.strokeStyle='rgba(250,250,245,.85)';x.lineWidth=2.5;x.beginPath();for(let u=0;u<=MW;u+=40)x.lineTo(u,ROADY(u));x.stroke();x.setLineDash([]);
  // крыши внизу, деревья во дворах
  let u=-40;while(u<MW){const w=120+r()*200,h=200+r()*200,y0=ROADY(u)+40,tn=190+r()*22|0;x.fillStyle=`rgb(${tn},${tn+2},${tn+4})`;x.fillRect(u,y0,w,h+400);
    x.fillStyle=`rgb(${tn-36},${tn-34},${tn-30})`;x.fillRect(u,y0,w,8);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(u,y0,w,1.5);
    for(let k=0;k<3;k++){const ax=u+20+r()*(w-60),ay=y0+30+r()*100;x.fillStyle='#9ea4a9';x.fillRect(ax,ay,22,16);x.fillStyle='#7d8389';x.fillRect(ax+15,ay,7,16);}u+=w+20+r()*40;}
  for(let i=0;i<90;i++){const tx=r()*MW,ty=ROADY(0)+60+r()*400,rr=14+r()*22;x.fillStyle='#5e7a50';x.beginPath();x.arc(tx,ty,rr,0,TAU);x.fill();x.fillStyle='#7a9764';x.beginPath();x.arc(tx-rr*.28,ty-rr*.3,rr*.58,0,TAU);x.fill();}
  return MOS;};
// живые машины — рисуются прямо в кадр поверх панорамы (чётко при любом наезде)
const MPX=u=>-3600+u/MW*7200,MPY=v=>-110-HZ/MH*4300+v/MH*4300;
function mosCars(c,C,t){const car=(u,v,dir,col,sc,cop)=>{const p=C.P(MPX(u),MPY(v),ZP);if(p[2]<=0||p[0]<-60||p[0]>W+60)return;const k=7200/MW*p[3]*sc,w=22*k,h=9*k;
    c.save();c.translate(p[0],p[1]);if(dir<0)c.scale(-1,1);c.fillStyle='rgba(30,34,40,.32)';c.fillRect(-w/2+k*1.5,-h/2+k*1.6,w,h);c.fillStyle=col;c.beginPath();c.roundRect(-w/2,-h/2,w,h,2.6*k);c.fill();
    c.fillStyle='rgba(34,44,56,.78)';c.fillRect(w*.08,-h*.36,w*.2,h*.72);c.fillRect(-w*.34,-h*.32,w*.14,h*.64);c.fillStyle='rgba(255,255,255,.25)';c.fillRect(-w*.16,-h*.4,w*.2,h*.25);
    c.fillStyle='#fff6d8';c.fillRect(w/2-1.6*k,-h*.38,1.6*k,h*.22);c.fillRect(w/2-1.6*k,h*.16,1.6*k,h*.22);c.fillStyle='#d8303a';c.fillRect(-w/2,-h*.38,1.2*k,h*.2);c.fillRect(-w/2,h*.18,1.2*k,h*.2);
    if(cop){const on=Math.sin(t*26)>0;c.fillStyle=on?'#2f6bff':'#ff3040';c.fillRect(-2.5*k,-h/2-1.6*k,5*k,1.8*k);c.globalCompositeOperation='screen';c.fillStyle=rg(c,0,-h/2,0,0,-h/2,20*k,[[0,on?'rgba(70,130,255,.55)':'rgba(255,70,80,.55)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-20*k,-h/2-20*k,40*k,40*k);}
    c.restore();};
  for(let i=0;i<22;i++){const dir=i%2?1:-1,sp=dir*(130+(i*37)%60),u=((i*157+t*sp)%(MW+200)+MW+200)%(MW+200)-100;car(u,ROADY(u)+dir*-11,dir,['#f2f2f0','#1e2228','#a5abb1','#2a4060','#7a1f24','#e8e4da'][i%6],1.25);}
  for(let i=0;i<14;i++){const dir=i%2?1:-1,u=((i*233+t*dir*90)%(MW+200)+MW+200)%(MW+200)-100;car(u,ROAD2(u)+dir*-4,dir,['#f2f2f0','#1e2228','#a5abb1'][i%3],.62);}
  {const u=((t*230)%(MW+300)+MW+300)%(MW+300)-150;car(u,ROADY(u)-11,1,'#f4f5f6',1.3,1);}}

/* ---------- офис: панорамное окно, тумба у окна, календарь, буклет, стол, бумаги ---------- */
const ZW=330,ZP=2700;
const ANKP=flat(-10,40,AN.w,AN.h,-.06),FOLD0={x:30,z:130,r:.1},CALP={x:-262,z:302},BROP=flat(-214,294,BR.w,BR.h,-.42,-74.2);
S3.calP=()=>{const w=CAL.w,h=CAL.h,b=[CALP.x-w/2,-74,CALP.z-5],tp=[CALP.x-w/2,-74-h*.97,CALP.z+3];return {O:tp,U:[w,0,0],V:[0,b[1]-tp[1],b[2]-tp[2]]};};
// где лежит договор (папка двигается: шеф толкает её к тебе)
const foldAt=t=>{const k=ss(t,19.28,19.72);return {x:lp(FOLD0.x,26,k),z:lp(FOLD0.z,114,k),r:lp(FOLD0.r,.05,k)};};
const conAt=t=>{const f=foldAt(t);return flat(f.x,f.z,CT.w,CT.h,f.r,TY-.35);};
function room(c,C,t){// небо-город за стеклом
  c.fillStyle='#e7eef2';c.fillRect(0,0,W,H);
  texQ(c,C,moscow(),[-3600,-110-HZ/MH*4300,ZP],[7200,0,0],[0,4300,0],8,6);mosCars(c,C,t);
  // пол, потолок, стены
  fillW(c,C,[[-430,0,-200],[430,0,-200],[430,0,ZW],[-430,0,ZW]],'#c8cbcd');
  {const q=clipP(C,[[-430,0,ZW-60],[430,0,ZW-60],[430,0,ZW],[-430,0,ZW]]);if(q){PP(c,q);c.fillStyle='rgba(255,255,255,.22)';c.fill();}}
  fillW(c,C,[[-430,-292,-200],[430,-292,-200],[430,-292,ZW],[-430,-292,ZW]],'#eceeef');
  for(const z of [40,170,300])fillW(c,C,[[-300,-291.5,z],[300,-291.5,z],[300,-291.5,z+10],[-300,-291.5,z+10]],'#fbfcfd');
  fillW(c,C,[[-430,0,-200],[-430,0,ZW],[-430,-292,ZW],[-430,-292,-200]],'#dedbd6');fillW(c,C,[[430,0,-200],[430,0,ZW],[430,-292,ZW],[430,-292,-200]],'#d6d3ce');
  // переплёт окна
  for(const xx of [-424,-350,-210,-70,70,210,350,424])fillW(c,C,[[xx-4,0,ZW],[xx+4,0,ZW],[xx+4,-292,ZW],[xx-4,-292,ZW]],'#3a3f46');
  fillW(c,C,[[-430,-6,ZW],[430,-6,ZW],[430,0,ZW],[-430,0,ZW]],'#30353b');fillW(c,C,[[-430,-292,ZW],[430,-292,ZW],[430,-280,ZW],[-430,-280,ZW]],'#30353b');
  // тумба у окна: орех сверху, графит спереди
  const X0=-410,X1=-150,Z0=276,Z1=326,Y=-74;
  fillW(c,C,[[X0,Y,Z0],[X1,Y,Z0],[X1,0,Z0],[X0,0,Z0]],'#41464d');fillW(c,C,[[X1,Y,Z0],[X1,Y,Z1],[X1,0,Z1],[X1,0,Z0]],'#33373d');
  for(const xx of [-323,-237])fillW(c,C,[[xx-.6,Y+6,Z0-.2],[xx+.6,Y+6,Z0-.2],[xx+.6,-6,Z0-.2],[xx-.6,-6,Z0-.2]],'#2a2e33');
  const q=fillW(c,C,[[X0,Y,Z0],[X1,Y,Z0],[X1,Y,Z1],[X0,Y,Z1]],'#6c4b36');if(q){c.save();PP(c,q);c.clip();c.fillStyle='rgba(255,255,255,.08)';c.fill();c.restore();}
  // буклет «Рая» на тумбе и тень под ним
  {const B=BROP,sh=[B.P(-B.w/2+.6,B.h/2-.6,.1),B.P(B.w/2+.6,B.h/2-.6,.1),B.P(B.w/2+.6,-B.h/2-.6,.1),B.P(-B.w/2+.6,-B.h/2-.6,.1)];fillW(c,C,sh,'rgba(20,14,10,.28)');
    texQ(c,C,S3.brochure(),B.O,B.U,B.V,4,8);}
  // календарь-домик
  {const P=S3.calP(),bk=[P.O[0],P.O[1],P.O[2]];fillW(c,C,[[P.O[0]+1,-74.1,CALP.z-5],[P.O[0]+CAL.w+2,-74.1,CALP.z-5],[P.O[0]+CAL.w+2,-74.1,CALP.z+11],[P.O[0]+1,-74.1,CALP.z+11]],'rgba(20,14,10,.3)');
    fillW(c,C,[[bk[0],bk[1],bk[2]],[bk[0]+CAL.w,bk[1],bk[2]],[bk[0]+CAL.w,-74,CALP.z+11],[bk[0],-74,CALP.z+11]],'#20242a');
    texQ(c,C,S3.calendar(),P.O,P.U,P.V,6,5);calMarks(c,C,t);
    for(let i=0;i<9;i++){const p=C.P(P.O[0]+3+i*3.5,P.O[1]-.4,P.O[2]);if(p[2]>0){c.fillStyle='#9aa0a8';c.beginPath();c.arc(p[0],p[1],.55*p[3],0,TAU);c.fill();}}}}
// календарь: точка листа (px) → мир; крестики 16–19 и круг на 30 рисуются живьём
const calW=(px,py)=>{const P=S3.calP(),u=px/680,v=py/520;return [P.O[0]+P.U[0]*u+P.V[0]*v,P.O[1]+P.U[1]*u+P.V[1]*v,P.O[2]+P.U[2]*u+P.V[2]*v-.15];};
const CALK={t0:20.62,dx:.11,d:.1,c0:21.12,c1:21.5};
function calMarks(c,C,t){const pt=(px,py)=>C.P(...calW(px,py));const W0=C.P(...calW(340,260))[3]/20;if(W0<=0)return;
  c.lineCap='round';c.lineJoin='round';
  for(let d=16;d<=19;d++){const k=sg(t,CALK.t0+(d-16)*CALK.dx,CALK.t0+(d-16)*CALK.dx+CALK.d);if(k<=0)continue;const [cx,cy]=CALD(d),a=Math.min(1,k*2),b=Math.max(0,k*2-1);
    c.strokeStyle='rgba(28,30,36,.78)';c.lineWidth=4*W0;c.beginPath();let p=pt(cx-22,cy-18),q=pt(lp(cx-22,cx+22,a),lp(cy-18,cy+18,a));c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);
    if(b>0){p=pt(cx+22,cy-18);q=pt(lp(cx+22,cx-22,b),lp(cy-18,cy+18,b));c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);}c.stroke();}
  const k=sg(t,CALK.c0,CALK.c1);if(k>0){const [cx,cy]=CALD(30);c.strokeStyle='#d0242c';c.lineWidth=5*W0;c.beginPath();for(let i=0;i<=40*k;i++){const a=-2.2+i/40*TAU*1.08,p=pt(cx+33*Math.cos(a),cy+25*Math.sin(a));i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);}c.stroke();}
  const kp=ss(t,CALK.c1-.04,CALK.c1+.16);if(kp>0){const [cx,cy]=CALD(30),p=pt(cx+182,cy-2);c.save();c.globalAlpha=kp;c.translate(p[0],p[1]);c.scale(W0,W0);c.rotate(-.08);
    c.fillStyle='#d0242c';c.beginPath();c.roundRect(-110,-20,220,40,8);c.fill();txt(c,'ПЕНСИЯ!',0,1,{font:'800 28px Man',fill:'#fff',ls:3});c.restore();}}
// стол и всё, что на нём (без рук шефа)
function desk(c,C,t){const X0=-140,X1=140,Z0=-5,Z1=150;
  texQ(c,C,deskT(),[X0,TY,Z1],[X1-X0,0,0],[0,0,Z0-Z1],8,6);
  {const q=clipP(C,[[X0,TY,Z0],[X1,TY,Z0],[X1,TY+4,Z0],[X0,TY+4,Z0]]);if(q){PP(c,q);c.fillStyle='#3d2a1e';c.fill();}}
  // папка (кожа, открыта): договор на ней
  const f=foldAt(t),FD=flat(f.x,f.z,24,33,f.r,TY-.2);fillW(c,C,[FD.P(-12+1.2,16.5-1.2,0),FD.P(12+1.2,16.5-1.2,0),FD.P(12+1.2,-16.5-1.2,0),FD.P(-12+1.2,-16.5-1.2,0)].map(p=>[p[0]+1,TY-.05,p[2]-1.2]),'rgba(16,10,6,.35)');
  fillW(c,C,[FD.P(-12,16.5),FD.P(12,16.5),FD.P(12,-16.5),FD.P(-12,-16.5)],'#1d1f24');
  if(!GEM||t<25.0)fillW(c,C,[FD.P(-12,16.5),FD.P(12,16.5),FD.P(12,48.5),FD.P(-12,48.5)],'#22252b');   // открытая обложка (лежит дальше)
  const CN=conAt(t);texQ(c,C,S3.contract(),CN.O,CN.U,CN.V,6,8);
  // анкета и её тень
  const A=ANKP;fillW(c,C,[A.P(-A.w/2+.5,A.h/2-.6,.05),A.P(A.w/2+.5,A.h/2-.6,.05),A.P(A.w/2+.5,-A.h/2-.6,.05),A.P(-A.w/2+.5,-A.h/2-.6,.05)],'rgba(22,14,8,.32)');
  texQ(c,C,S3.anketa(),A.O,A.U,A.V,6,8);inkAnk(c,C,t);}

/* ---------- справа: шеф nightB сидит за столом, кисти — каждый палец кодом ---------- */
// fc — сгиб пальцев [мизинец, безымянный, средний, указательный] 0…1, li — подъём пальца (барабанит), th — большой палец к ладони
function hand3(c,S,x,y,ang,L,Wd,col,shc,o={}){c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  const w=Wd/2,pl=L*.44,fc=o.fc||[.3,.25,.2,.15],li=o.li||[0,0,0,0],th=o.th??.35,FY=[-.68,-.23,.22,.67].map(k=>k*w),FL=[.6,.74,.8,.72].map(k=>k*L*.62),FW=[.3,.34,.35,.33].map(k=>k*w*2);
  const fing=i=>{const cu=cl(fc[i]),lf=cl(li[i]),len=FL[i]*(1-.6*cu)*(1-.3*lf),x0=pl*.9,x1=x0+len,r=FW[i]/2*(1+.12*cu),yy=FY[i]*(1-.08*cu);
    return {p:['M',x0,yy-r,'L',x1-r,yy-r*.92,'C',x1+r*.3,yy-r*.9,x1+r*.3,yy+r*.9,x1-r,yy+r*.92,'L',x0,yy+r,'Z'],x0,x1,yy,r,cu,lf};};
  const palm=['M',0,-w*.72,'C',pl*.4,-w*.98,pl*.8,-w*1.02,pl*1.02,-w*.9,'C',pl*1.1,-w*.3,pl*1.1,w*.3,pl*1.02,w*.9,'C',pl*.8,w*1.02,pl*.4,w*.98,0,w*.72,'Z'];
  const tk=1-.55*th,thb=['M',pl*.1,w*.5,'C',pl*.3,w*(1.15*tk+.3),pl*.62,w*(1.42*tk+.15),pl*.86*tk+pl*.2,w*(1.3*tk+.1),'C',pl*(1.02*tk+.18),w*(1.14*tk+.1),pl*(.96*tk+.16),w*(.98*tk+.06),pl*.7,w*.8,'C',pl*.5,w*.62,pl*.3,w*.42,pl*.18,w*.3,'Z'];
  const F=[0,1,2,3].map(fing);
  if(o.cast!==0){c.save();c.translate(1.3,2.2);c.fillStyle='rgba(14,16,22,.28)';F.forEach(f=>{c.save();c.translate(f.lf*1.8,f.lf*2.6);gP(c,f.p);c.fill();c.restore();});gP(c,palm);c.fill();gP(c,thb);c.fill();c.restore();}
  F.forEach((f,i)=>{gP(c,f.p);gInk(c,S,f.lf>.2?'#ecc1ad':col,.75);gIn(c,f.p,()=>{c.fillStyle=shc;c.fillRect(f.x0,f.yy+f.r*.25,f.x1-f.x0+f.r,f.r*1.2);});
    if(f.cu>.3)gLine(c,S,['M',f.x0+(f.x1-f.x0)*.55,f.yy-f.r*.7,'Q',f.x0+(f.x1-f.x0)*.62,f.yy,f.x0+(f.x1-f.x0)*.55,f.yy+f.r*.7],.45,rgba(shc,.9));gP(c,f.p);gInk(c,S,null,.75);});
  gP(c,palm);gInk(c,S,col,.85);gIn(c,palm,()=>{c.fillStyle=shc;c.fillRect(0,w*.35,L,w);c.fillStyle='rgba(255,236,220,.18)';c.fillRect(pl*.55,-w,pl*.5,w*1.2);});gP(c,palm);gInk(c,S,null,.85);
  for(let i=0;i<4;i++){const f=F[i];c.fillStyle=rgba(shc,.45);c.beginPath();c.ellipse(pl*.92,f.yy,f.r*.55,f.r*.35,0,0,TAU);c.fill();}
  gP(c,thb);gInk(c,S,col,.85);gIn(c,thb,()=>{c.fillStyle=shc;c.fillRect(0,w*.9,L,w*2);});gP(c,thb);gInk(c,S,null,.85);c.restore();}
function arm3(c,S,F,ty,k,H,clr,R){const e=[k*R.ex,ty+.6],w=[H.x,H.y],s=H.s||1,dx=w[0]-e[0],dy=w[1]-e[1],len=Math.hypot(dx,dy)||1,ux=dx/len,uy=dy/len;
  const mid=[e[0]+dx*.5+uy*k*.8,e[1]+dy*.5-ux*k*.8],we=[w[0]-ux*.8*s,w[1]-uy*.8*s];
  gTube(c,S,[e,mid,we],[R.ws[0],R.ws[1],R.ws[2]*Math.sqrt(s)],clr.c,k<0?{shade:rgba(clr.s,.95),side:-1,k:.36,cap0:true,cast:1,rim:[F.rim,.7,.4,.6]}:{shade:clr.s,side:1,k:.5,cap0:true,cast:1,rim:[F.rim,-.7,.4,.7]});
  // манжета рубашки
  {const cx=we[0]-ux*.6,cy=we[1]-uy*.6;c.save();c.translate(cx,cy);c.rotate(Math.atan2(uy,ux));c.fillStyle='#e8edf1';c.beginPath();c.roundRect(-1.2,-R.ws[2]*.48,2.4,R.ws[2]*.96,.6);c.fill();c.lineWidth=.6*S.lw/S.s;c.strokeStyle=S.ol;c.stroke();c.restore();}
  hand3(c,S,w[0],w[1],H.ang??R.ang,R.L*s*(H.fl||1),R.Wd*s,F.sk,F.ss,{fc:H.fc,li:H.li,th:H.th,flip:k>0,cast:1});}
function chair(c,C,B){const q=clipP(C,[[-28,-150,196],[28,-150,196],[28,-80,196],[-28,-80,196]]);if(!q)return;const x0=q[0][0],y0=q[0][1],w=q[1][0]-x0,h=q[3][1]-y0,r=18*B[3];
  c.beginPath();c.roundRect(x0,y0,w,h,r);c.fillStyle='#4b362c';c.fill();c.save();c.clip();c.fillStyle='#3a2a22';c.fillRect(x0+w*.62,y0,w*.38,h);c.fillStyle='rgba(255,236,220,.10)';c.fillRect(x0+w*.08,y0+r*.6,w*.12,h);
  c.strokeStyle='rgba(30,20,15,.45)';c.lineWidth=1.5;for(const k of [.33,.66]){c.beginPath();c.moveTo(x0+w*k,y0+r);c.lineTo(x0+w*k,y0+h);c.stroke();}c.restore();c.beginPath();c.roundRect(x0,y0,w,h,r);c.strokeStyle='#33251e';c.lineWidth=2;c.stroke();}
const FBD={sk:'#e2b5a0',ss:'#bf8f7d',sd:'#94665a',rim:'#f2f5f8'},JKD={c:'#2b313c',s:'#1c2129',d:'#12151b'};
const TB=[[18.92,19.5],[19.64,20.12]];
function bossC(c,C,t){const lean=c2k(t,[[19.25,0],[19.5,1],[19.8,1],[20.0,.4]]),br=.18*Math.sin(t*2.3),B=C.P(0,-117+1.2*lean+br,172-9*lean);if(B[2]<30||B[0]<-900||B[0]>2000)return null;
  const ty=(C.P(0,TY,150)[1]-B[1])/B[3],S={ol:'#2b2f38',lw:2.0,flat:true,s:B[3]};
  // спинка кресла
  chair(c,C,B);
  const look=c2k(t,[[19.98,0],[20.18,-.7]]),PB={F:FBD,ty,jk:JKD,shirt:'#e6ebef',shirtS:'#aab4bd',tie:'#6a1f2a',hair:c1hair('#cbcdd2','#8f939a','grey'),bald:1,age:1,lines:1,furrow:1,wide:1.12,
    mouth:t>20.0?'smirk':'flat',open:.42*c1blink(t,.7),dx:look,look:look*.4,talk:c2talk(t,TB,4),nod:Math.min(1,.6*c2bump(t,[19.2,19.96])+.4*lean),tilt:.02*Math.sin(t*5.7)*c2on(t,TB),browUp:t>19.9&&t<20.3?-1:0};
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);c2person(c,S,PB);c.restore();return {B,ty,S};}
function bossCArms(c,C,t,o){if(!o)return;const {B,ty,S}=o,loc=q=>({x:(q[0]-B[0])/B[3],y:(q[1]-B[1])/B[3]}),RL=C2RL(ty),RR=C2RR(ty);
  // правая рука на экране: барабанит, толкает папку, тычет в подпись
  const f=foldAt(t),FD=flat(f.x,f.z,24,33,f.r,TY-.2),push=ss(t,19.16,19.3)*(1-ss(t,19.7,19.82)),pt=ss(t,19.74,19.88)*(1-ss(t,20.12,20.32));
  const rest={x:RR.w[0]+7,y:RR.w[1]-1.5,ang:RR.ang,fc:[.2,.2,.15,.1],li:[0,0,0,0],th:.4};
  const dr=c2on(t,[[18.4,19.18]]);if(dr){const ph=(t*13)%4;rest.li=[0,1,2,3].map(i=>Math.max(0,1-Math.abs(ph-i)*1.6));rest.fc=[.35,.3,.28,.25];}
  const P1=loc(C.P(...FD.P(-3,12,-1))),P2=loc(C.P(...conAt(t).pg(6,26.6,-1.2)));P1.ang=-1.9;P1.fc=[.15,.12,.1,.1];P1.th=.2;P2.ang=-2.05;P2.fc=[1,1,.95,0];P2.th=.95;P2.y-=1.4*Math.max(0,Math.sin((t-19.86)*20))*pt;
  const mix=(a,b,k)=>({x:lp(a.x,b.x,k),y:lp(a.y,b.y,k),ang:lp(a.ang,b.ang,k),fc:a.fc.map((v,i)=>lp(v,b.fc[i],k)),li:a.li?a.li.map((v,i)=>lp(v,(b.li||[0,0,0,0])[i],k)):[0,0,0,0],th:lp(a.th,b.th,k)});
  let HR=mix(rest,P1,push);HR=mix(HR,P2,pt);
  // левая на экране: лежит, потом показывает на окно (тянется влево вверх)
  const sw=GEM?0:ss(t,19.96,20.16),HLr={x:RL.w[0]-6,y:RL.w[1]-1,ang:RL.ang,fc:[.25,.22,.2,.18],th:.4},HLp={x:-44,y:ty-24,ang:-2.75,fc:[1,1,1,0],th:.9};
  const HL=mix(HLr,HLp,sw);HL.s=1+.08*sw;
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);arm3(c,S,FBD,ty,-1,HL,JKD,RL);arm3(c,S,FBD,ty,1,HR,JKD,RR);c.restore();}

/* ---------- шеф — один на обе версии (люди v4): форма Gemini, челюсть мягче, проработка уровня Миши, руки от плеча ---------- */
const BOSS={sk:{b:'#dfae98',s:'#c08b78',d:'#93604f',l:'#f6d7c8',lip:'#b9776b',lipD:'#874b42'},hair:{kind:'back',b:'#c4c8cd',s:'#959ba3',l:'#e6e9ec'},brow:'#7f776f',iris:'#57463b',
  suit:{b:'#2e3543',s:'#232934',d:'#191e27',l:'#3b4354'},shirt:{b:'#e5ebf0',s:'#c1cbd4'},tie:{b:'#6b2431',s:'#4f1924'},square:'#e9edf1',sw:31,hw:10.3,jw:1.07,nw:1.14,age:.75,chin2:.75,rim:'rgba(222,238,250,.8)',ol:'#2a2a33'};
const BSK={b:BOSS.sk.b,s:BOSS.sk.s,d:BOSS.sk.d,l:BOSS.sk.l};
const bLean=t=>c2k(t,[[19.12,0],[19.4,1],[19.8,1],[20.1,.35]]);
function bossN(c,C,t){const br=.16*Math.sin(t*2.2),lean=bLean(t),B=C.P(0,-117+1.0*lean+br,172-8*lean);if(B[2]<30||B[0]<-900||B[0]>2000)return null;
  const ty=(C.P(0,TY,150)[1]-B[1])/B[3];chair(c,C,B);
  const tk=c2talk(t,TB,7),ph=tk<.15?0:tk<.45?1:tk<.75?2:3,bl=[17.38,18.83,19.62,20.48,21.3].reduce((m,x)=>Math.max(m,1-Math.abs(t-x)/.07),0);
  const look=GEM?0:c2k(t,[[19.98,0],[20.18,-.6]]),hx=c2k(t,[[18.9,0],[19.3,.1],[19.9,0]])+.05*Math.sin(t*.9)+look*.6,bu=c2bump(t,[19.97],.18);
  const P=Object.assign({},BOSS,{ty,px:B[3],hx,nod:.9*c2bump(t,[19.2,19.96],.12),tilt:.02*Math.sin(t*4.4)*c2on(t,TB),eo:1-cl(bl),look:look*.7,ph,smirk:t>20.0?.9:0,br:bu*.75,bl:bu*.2,frown:t<19.85?.4:0,brt:br*.6});
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);P4.person(c,P);c.restore();return {B,ty,lean,br};}
// руки шефа: «домик» из пальцев → кладёт ладонь на папку и двигает к тебе → указывает на графу подписи; левая ложится на стол
// (у Claude левая на «подпись» показывает в окно — туда потом уходит камера)
function bossNArms(c,C,t,o){if(!o)return;const {lean,br}=o,bz=172-8*lean,by=-117+1.0*lean+br,L3=(a,b,k)=>[lp(a[0],b[0],k),lp(a[1],b[1],k),lp(a[2],b[2],k)];
  const f=foldAt(t),FD=flat(f.x,f.z,24,33,f.r,TY-.2),tap=.5*Math.sin(t*10)*c2on(t,[[18.3,19.1]]);
  const stR=[5.4,-95+tap,bz-31],stL=[-5.4,-95+tap,bz-31],onF=FD.P(-1.5,17.2,-1.4),restR=[15.5,-78.4,bz-37],restL=[-15.5,-78.4,bz-37];
  const push=ss(t,19.1,19.28)*(1-ss(t,19.72,19.86)),poi=ss(t,19.76,19.9),back=ss(t,20.4,20.75);
  const ptR=[12.5,-88.5-1.1*Math.max(0,Math.sin((t-19.92)*18))*c2on(t,[[19.9,20.3]]),bz-47];
  let WR=L3(stR,onF,push);if(poi>0)WR=L3(WR,ptR,poi);if(back>0)WR=L3(WR,restR,back);
  const lw=GEM?0:ss(t,19.96,20.16)*(1-ss(t,20.5,20.8));let WL=L3(stL,restL,ss(t,19.12,19.42));if(lw>0)WL=L3(WL,[-47,-107,bz-14],lw);
  const ap=C.P(0,-111.5+tap,bz-33);   // куда смотрят кончики пальцев в «домике»
  const common={suit:BOSS.suit,shirt:BOSS.shirt,sk:BSK,ol:BOSS.ol,ey:-77.2,rim:'rgba(222,238,250,.55)',hi:'rgba(120,134,160,.7)'};
  const pR=poi>.5?'point':push>.5?'rest':back>.5?'rest':'steeple',pL=lw>.5?'point':ss(t,19.12,19.42)>.5?'rest':'steeple';
  const sgP=C.P(...conAt(t).pg(16.5,26.4,-1)),aim=(W,p,k)=>{const w=C.P(...W);if(p==='steeple')return Math.atan2(ap[1]-w[1],ap[0]-w[0]);if(p==='point')return k>0?Math.atan2(sgP[1]-w[1],sgP[0]-w[0]):Math.PI+.1;return undefined;};
  const arm=(S,W,k,p)=>{const A=aim(W,p,k),o2=Object.assign({},common,{pole:[k*.7,1,.5],pose:p,th:p==='steeple'?-k:k});if(A!=null){o2.ha=0;o2.aim=A;}return P4.arm(c,C,S,W,o2);};
  // дальняя рука — первой (по глубине кисти)
  const R=[[25.5,by+6.5,bz-3],WR,1,pR],Lh=[[-25.5,by+6.5,bz-3],WL,-1,pL];(WR[2]>WL[2]?[R,Lh]:[Lh,R]).forEach(a=>arm(...a));}

/* ---------- ручка: дорогая, чёрный лак и золото; двигается только она ---------- */
function pen3(c,C,tip,tail,py,tg){const d=[tail[0]-tip[0],tail[1]-tip[1],tail[2]-tip[2]],L=Math.hypot(...d),u=d.map(v=>v/L),at=l=>[tip[0]+u[0]*l,tip[1]+u[1]*l,tip[2]+u[2]*l];
  const pr=p=>{const v=C.V(p[0],p[1],p[2]);return v[2]>NZ?C.S(v):null;};
  // тень: в точке касания сходится к острию, по корпусу мягко расходится; серо-синяя, прозрачная; чем выше ручка — тем слабее и мягче
  const hh=p=>Math.max(0,py-p[1]),shp=p=>{const h=hh(p);return [p[0]+h*.42,py-.02,p[2]-h*.5];},ht=hh(tip),s0=pr(shp(tip)),s1=pr(shp(tail));
  if(s0&&s1){const dx=s1[0]-s0[0],dy=s1[1]-s0[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,w0=(.08+ht*.05)*s0[3],w1=(.55+ht*.05)*s1[3];
    c.save();c.filter=`blur(${((.18+ht*.08)*s0[3]).toFixed(1)}px)`;c.fillStyle=`rgba(38,50,72,${(.16*(1-.7*cl(ht/9))).toFixed(3)})`;c.beginPath();c.moveTo(s0[0]+nx*w0,s0[1]+ny*w0);c.lineTo(s1[0]+nx*w1,s1[1]+ny*w1);
    c.lineTo(s1[0]-nx*w1,s1[1]-ny*w1);c.lineTo(s0[0]-nx*w0,s0[1]-ny*w0);c.closePath();c.fill();c.restore();}
  const seg=(l0,l1,w0,w1,col)=>{const a=pr(at(l0)),b=pr(at(l1));if(!a||!b)return null;const dx=b[0]-a[0],dy=b[1]-a[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,ra=w0*a[3]/2,rb=w1*b[3]/2;
    c.beginPath();c.moveTo(a[0]+nx*ra,a[1]+ny*ra);c.lineTo(b[0]+nx*rb,b[1]+ny*rb);c.lineTo(b[0]-nx*rb,b[1]-ny*rb);c.lineTo(a[0]-nx*ra,a[1]-ny*ra);c.closePath();c.fillStyle=col;c.fill();return [a,b,nx,ny,ra,rb];};
  seg(0,1.7,.05,.6,'#d6b46c');seg(.6,1.7,.2,.6,'rgba(120,90,40,.5)');seg(1.7,3.4,.66,.74,'#22252a');const B=seg(3.4,L,.86,.98,'#15171b');{const g=seg(10.4,10.8,1.0,1.0,'#d6b46c');if(g){const [a,b,nx,ny,ra]=g,k=.5+.45*Math.sin((tg||0)*2.6);c.strokeStyle='rgba(255,246,214,.85)';c.lineWidth=Math.max(1,ra*.22);c.beginPath();c.moveTo((a[0]+b[0])/2+nx*ra*(k*2-1)*.9,(a[1]+b[1])/2+ny*ra*(k*2-1)*.9);c.lineTo((a[0]+b[0])/2+nx*ra*(k*2-1)*.9+(b[0]-a[0])*.3,(a[1]+b[1])/2+ny*ra*(k*2-1)*.9+(b[1]-a[1])*.3);c.stroke();}}seg(11.2,L-.5,.22,.22,'#cfae68');
  if(B){const [a,b,nx,ny,ra,rb]=B;c.strokeStyle='rgba(150,160,175,.55)';c.lineWidth=Math.max(1,ra*.35);c.beginPath();c.moveTo(a[0]-nx*ra*.45,a[1]-ny*ra*.45);c.lineTo(b[0]-nx*rb*.45,b[1]-ny*rb*.45);c.stroke();
    c.fillStyle='#15171b';c.beginPath();c.arc(b[0],b[1],rb,0,TAU);c.fill();c.fillStyle='#d6b46c';c.beginPath();c.arc(b[0],b[1],rb*.35,0,TAU);c.fill();}}
const WV=[9.8,-9,1.2],RV=[12.6,0,-3];
// анкета: круг вокруг «29», черта под «€ 100 000»
const K9T={a0:16.42,a1:16.74,c1:17.16,u0:17.6,u1:18.0,v0:18.08,v1:18.3,r0:18.34,r1:18.66};
const E29=k=>{const a=-2.05+k*TAU*1.07,rx=AN.r29[0]+4,ry=AN.r29[1]+2,X=rx*Math.cos(a),Y=ry*Math.sin(a),rr=-.08;return [AN.f29[0]+X*Math.cos(rr)-Y*Math.sin(rr),AN.f29[1]+X*Math.sin(rr)+Y*Math.cos(rr)];};
const UL1=k=>[lp(AN.inc[0],AN.inc[2],k),AN.inc[1]+2*Math.sin(k*7)],UL2=k=>[lp(AN.inc[0]+34,AN.inc[2]-24,k),AN.inc[1]+15+1.6*Math.sin(k*5)];
function penK9(t){const T=K9T;if(t<T.a1){const k=ss(t,T.a0,T.a1),e=E29(0);return {p:[lp(1140,e[0],k),lp(260,e[1],k)],h:lp(7,0,k),r:0};}
  if(t<T.c1)return {p:E29(sg(t,T.a1,T.c1)),h:0,r:0};
  if(t<T.u0){const k=ss(t,T.c1,T.u0),a=E29(1),b=UL1(0);return {p:[lp(a[0],b[0],k),lp(a[1],b[1],k)],h:2.4*Math.sin(Math.PI*k),r:0};}
  if(t<T.u1)return {p:UL1(sg(t,T.u0,T.u1)),h:0,r:0};
  if(t<T.v0){const k=sg(t,T.u1,T.v0),a=UL1(1),b=UL2(0);return {p:[lp(a[0],b[0],k),lp(a[1],b[1],k)],h:1.1*Math.sin(Math.PI*k),r:0};}
  if(t<T.v1)return {p:UL2(sg(t,T.v0,T.v1)),h:0,r:0};
  const k=ss(t,T.r0,T.r1),a=UL2(1);return {p:[lp(a[0],600,k),lp(a[1],1010,k)],h:1.8*Math.sin(Math.PI*k),r:k};}
const inkLine=(c,C,pts,w)=>{let pv=null;c.beginPath();let any=0;for(const q of pts){const v=C.V(q[0],q[1],q[2]);if(v[2]<=NZ){pv=null;continue;}const s=C.S(v);if(pv)c.lineTo(s[0],s[1]);else c.moveTo(s[0],s[1]);pv=s;any=s[3];}
  if(any){c.lineWidth=w*any;c.stroke();}};
function inkAnk(c,C,t){const T=K9T,A=ANKP,W3=p=>A.pg(p[0]/AN.px,p[1]/AN.px,-.03);c.strokeStyle='#1d3a8f';c.lineCap='round';c.lineJoin='round';
  const kc=sg(t,T.a1,T.c1);if(kc>0){const P=[];for(let i=0;i<=60*kc;i++)P.push(W3(E29(i/60)));P.push(W3(E29(kc)));inkLine(c,C,P,.085);}
  const k1=sg(t,T.u0,T.u1);if(k1>0){const P=[];for(let i=0;i<=30*k1;i++)P.push(W3(UL1(i/30)));P.push(W3(UL1(k1)));inkLine(c,C,P,.09);}
  const k2=sg(t,T.v0,T.v1);if(k2>0){const P=[];for(let i=0;i<=24*k2;i++)P.push(W3(UL2(i/24)));P.push(W3(UL2(k2)));inkLine(c,C,P,.08);}}
// договор: роспись и черта одним ходом — ручка не отрывается и не прыгает
const K13T={s0:24.06,s1:24.22,s2:25.0,s3:25.18};
function penK13(t){const T=K13T;if(t<T.s1){const k=ss(t,T.s0,T.s1),e=sgAt(0);return {p:[lp(1150,e[0],k),lp(760,e[1],k)],h:lp(7,0,k)};}
  if(t<T.s2){const p=sgAt(sg(t,T.s1,T.s2));return {p:[p[0],p[1]],h:0};}const k=ss(t,T.s2,T.s3),e=sgAt(1);return {p:[lp(e[0],1150,k),lp(e[1],880,k)],h:lp(0,8,k)};}
function inkCon(c,C,t){const k=sg(t,K13T.s1,K13T.s2);if(k<=0)return;const CN=conAt(t),e=sgAt(k),P=[];for(let i=0;i<e[2];i++)P.push(CN.pg(SG[i][0]/CT.px,SG[i][1]/CT.px,-.03));P.push(CN.pg(e[0]/CT.px,e[1]/CT.px,-.03));
  c.strokeStyle='#1d3a8f';c.lineCap='round';c.lineJoin='round';inkLine(c,C,P,.09);}
function penDraw(c,C,t){if(t<23.9){const s=penK9(t),A=ANKP,tip=A.pg(s.p[0]/AN.px,s.p[1]/AN.px,-(s.h+.45*s.r)),v=WV.map((w,i)=>lp(w,RV[i],s.r));pen3(c,C,tip,[tip[0]+v[0],tip[1]+v[1],tip[2]+v[2]],TY,t);return;}
  if(t<K13T.s0-.02)return;const s=penK13(t),CN=conAt(t),tip=CN.pg(s.p[0]/CT.px,s.p[1]/CT.px,-s.h);pen3(c,C,tip,[tip[0]+WV[0],tip[1]+WV[1],tip[2]+WV[2]],CN.y,t);}

/* ---------- обложка папки захлопывается (слева, Gemini) ---------- */
function slam(c,C,t){const k=sg(t,25.04,25.34);if(k<=0){return;}const th=Math.PI*Math.pow(k,2.1),f=foldAt(t),FD=flat(f.x,f.z,24,33,f.r,TY-.25),CN=conAt(t);
  const dk=cl((th-Math.PI*.45)/(Math.PI*.55));if(dk>0)fillW(c,C,[CN.P(-10.5,14.85,-.05),CN.P(10.5,14.85,-.05),CN.P(10.5,-14.85,-.05),CN.P(-10.5,-14.85,-.05)],`rgba(8,6,4,${.7*dk})`);
  const pt=(lx,l)=>FD.P(lx,16.5+l*Math.cos(th),-l*Math.sin(th)-.4),Q=[pt(-12.3,0),pt(12.3,0),pt(12.3,33),pt(-12.3,33)],q=clipP(C,Q);if(!q)return;
  PP(c,q);c.fillStyle=th<Math.PI/2?'#2b2e34':'#191b20';c.fill();c.save();c.clip();const g0=C.P(...pt(0,0)),g1=C.P(...pt(0,33));if(g0[2]>0&&g1[2]>0){c.fillStyle=lg(c,g0[0],g0[1],g1[0],g1[1],[[0,'rgba(255,255,255,.07)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(255,255,255,.04)']]);c.fill();}c.restore();c.strokeStyle='#0d0e10';c.lineWidth=3;c.stroke();
  if(th>Math.PI*.6){const m=C.P(...pt(0,16.5));if(m[2]>0){c.save();c.globalAlpha=cl((th-Math.PI*.6)/(Math.PI*.3));c.translate(m[0],m[1]);c.scale(m[3]*.036,m[3]*.036);
      c.strokeStyle='#c9a45c';c.lineWidth=5;c.strokeRect(-200,-80,400,160);txt(c,'МЕГАПОЛИС',0,-8,{font:'800 44px Man',fill:'#c9a45c',ls:6});txt(c,'К Р Е Д И Т Н Ы Й   Д О Г О В О Р',0,38,{font:'700 15px Man',fill:'#a88a50'});c.restore();}}}

/* ---------- пути камеры: слева — Gemini, справа — мой ---------- */
const AK=(pu,pv)=>ANKP.pg(pu,pv),CK=(pu,pv)=>conAt(24.5).pg(pu,pv),TO=(P,h,yaw)=>({x:P[0],y:P[1]-h,z:P[2],yaw,pitch:Math.PI/2,roll:0,f:F0});
const K9=[[16.40,TO(AK(10.5,13.4),31.8,-.06)],[17.45,TO(AK(10.5,14.4),30.2,-.06)],[18.40,TO(AK(10.5,15.2),29.6,-.06)]];
const BPH=BROP.P(0,-3),HB=1480*18/1080;
const P30=()=>calW(...CALD(30)),NF=[0,-.3,-.954],mv=(P,d)=>[P[0]+NF[0]*d,P[1]+NF[1]*d,P[2]+NF[2]*d];
const KC=()=>[...K9,[18.78,LK([2,-101,32],[4,-97,150])],[19.08,LK([8,-91,22],[6,-104,172])],[20.17,LK([8,-90.5,31],[6,-104,172]),1],
  [20.42,LK([-120,-111,150],[-250,-93,300])],[20.66,LK([-205,-112,206],[-240,-86,304])],[21.70,LK([-212,-110,222],[-240,-86,304]),1],
  [21.98,{x:-195.8,y:-121.9,z:274.6,yaw:-.38,pitch:1.05,roll:0,f:F0}],[22.15,TO(BPH,HB*Math.exp(.35*.1),-.42)],[TDIVE,TO(BPH,HB,-.42)],[TDIVE+.3,TO(BPH,HB*Math.exp(-.35*.3),-.42)]];
const THP=()=>CK((CT.th[0]+CT.th[2]/2)/CT.px,(CT.th[1]+CT.th[3]/2)/CT.px),HT=1480*(CT.th[2]/CT.px)/1080;
const KC13=()=>[[THAND,TO(THP(),HT,.05),1],[24.34,TO(CK(10.5,20.6),30.5,.05)],[25.6,TO(CK(11.6,21.9),27.6,.05),1]];
const KG=()=>[...K9,[18.80,LK([-2,-108,6],[2,-96,120])],[19.10,LK([4,-98,-4],[4,-107,172])],[20.15,LK([4,-98,5],[4,-107,172]),1],
  [20.44,LK([-84,-124,40],[-240,-92,304])],[20.74,LK([-214,-104,214],[-254,-88,304])],[21.45,LK([-222,-101,230],[-256,-90,304]),1],
  [21.6,LK(mv(P30(),48),P30())],[21.72,LK(mv(P30(),24),P30())],[21.83,LK(mv(P30(),11),P30())],[21.95,LK(mv(P30(),4),P30())]];
const KG13=()=>[[24.02,TO(CK(10.5,14.85),31,.05),1],[24.32,TO(CK(10.5,20.6),30.5,.05)],[25.04,TO(CK(11.6,21.9),27.6,.05),1],[25.5,TO(CK(10.5,16),24,.05)]];
let KCC=null,KGC=null,KC13C=null,KG13C=null;
S3.cam=t=>{if(!KCC){KCC=KC();KGC=KG();KC13C=KC13();KG13C=KG13();}
  if(GEM){if(t>=24)return ckeys(KG13C,t);const o=ckeys(KGC,t);return o;}
  if(t>=THAND-.001)return ckeys(KC13C,t);return ckeys(KCC,t);};
// размытие движения: несколько подкадров на быстрых проходах
const BLUR=GEM?[[18.45,19.1,12,.75],[20.16,20.74,10,.75],[21.45,21.95,8,.4]]:[[18.45,19.08,12,.75],[20.18,20.68,12,.75],[21.74,22.1,8,.5]];
function world(c,t){const o=S3.cam(t),C=cam(o);room(c,C,t);const bo=bossN(c,C,t);desk(c,C,t);
  // крупно: фото буклета и план участка — чёткими снимками поверх
  if(!GEM&&t>21.8&&t<TDIVE){const B=BROP,O=B.P(-9,13,-.02),U=[B.U[0],0,B.U[2]],V=(()=>{const q=R3(0,-32,B.r);return [q[0],0,q[1]];})();texQ(c,C,hiShot(TDIVE),O,U,V,3,4);}
  if(!GEM&&t>=THAND&&t<24.5){const CN=conAt(t),T=CT.th,O=CN.pg(T[0]/CT.px,T[1]/CT.px,-.01),U=(()=>{const q=R3(T[2]/CT.px,0,CN.r);return [q[0],0,q[1]];})(),V=(()=>{const q=R3(0,-T[3]/CT.px,CN.r);return [q[0],0,q[1]];})();texQ(c,C,hiShot(THAND),O,U,V,3,4);}
  if(t>=23.9)inkCon(c,C,t);
  bossNArms(c,C,t,bo);penDraw(c,C,t);if(GEM)slam(c,C,t);return C;}
let BA=null,BB=null,RB=null,BL=null;
function worldBlur(c,t){const b=BLUR.find(([a,z])=>t>=a&&t<z);if(!b){world(c,t);return;}
  if(!BA){BA=mk(W,H);BB=mk(W,H);}const n=b[2],dt=b[3]/30,A=BA.getContext('2d');A.setTransform(1,0,0,1,0,0);A.globalAlpha=1;A.clearRect(0,0,W,H);
  for(let i=0;i<n;i++){const X=BB.getContext('2d');X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.clearRect(0,0,W,H);X.save();world(X,t+dt*(i/(n-1)-.5));X.restore();A.globalAlpha=1/(i+1);A.drawImage(BB,0,0);}
  c.drawImage(BA,0,0);}
// портал: красный круг вокруг «30» раскрывается в «Рай» (слева)
function portal(c,t){if(!GEM)return;const k=ss(t,21.5,21.68);if(k<=0||t>=21.95)return;const C=cam(S3.cam(t)),[cx,cy]=CALD(30),pts=[];
  for(let i=0;i<48;i++){const a=i/48*TAU;const p=C.P(...calW(cx+33*Math.cos(a),cy+25*Math.sin(a)));if(p[2]<=0)return;pts.push(p);}
  const g=ss(t,21.66,21.9),m=pts.reduce((s,p)=>[s[0]+p[0]/48,s[1]+p[1]/48],[0,0]),sc=1+16*g*g,cxs=lp(m[0],540,g),cys=lp(m[1],960,g);
  if(!RB)RB=mk(W,H);const R=RB.getContext('2d');R.setTransform(1,0,0,1,0,0);S3.raiDraw(R,t);
  const path=()=>{c.beginPath();pts.forEach((p,i)=>{const X=cxs+(p[0]-m[0])*sc,Y=cys+(p[1]-m[1])*sc;i?c.lineTo(X,Y):c.moveTo(X,Y);});c.closePath();};
  if(g>0){c.save();c.fillStyle=`rgba(6,8,12,${(.72*g).toFixed(3)})`;c.fillRect(0,0,W,H);c.restore();}
  c.save();path();c.clip();c.globalAlpha=k;c.drawImage(RB,0,0);c.restore();
  c.save();path();c.strokeStyle=`rgba(208,36,44,${(1-g).toFixed(3)})`;c.lineWidth=10*(1-g)+2;c.stroke();c.restore();}
// лист договора въезжает снизу поверх «Рая» (слева)
let SL=null;function slide(c,t){if(!SL)SL=mk(W,H);const X=SL.getContext('2d');X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);const C2=world(X,24.02);c.drawImage(SL,0,0);
  const k=ss(t,23.72,24.02),e=k*k*(3-2*k),CN=conAt(24.02),T=CT.th,q0=C2.P(...CN.pg(T[0]/CT.px,T[1]/CT.px)),q1=C2.P(...CN.pg((T[0]+T[2])/CT.px,(T[1]+T[3])/CT.px));
  const x0=lp(0,Math.min(q0[0],q1[0]),e),y0=lp(0,Math.min(q0[1],q1[1]),e),x1=lp(W,Math.max(q0[0],q1[0]),e),y1=lp(H,Math.max(q0[1],q1[1]),e);
  if(!RB)RB=mk(W,H);const R=RB.getContext('2d');R.setTransform(1,0,0,1,0,0);S3.raiDraw(R,t);
  c.save();c.fillStyle='rgba(8,10,12,.35)';c.fillRect(x0+18*(1-e)+4,y0+24*(1-e)+6,x1-x0,y1-y0);c.drawImage(RB,x0,y0,x1-x0,y1-y0);c.strokeStyle='#f6f7f5';c.lineWidth=2+10*e*(1-e);c.strokeRect(x0,y0,x1-x0,y1-y0);c.restore();}
// мягкие веки (Claude): изогнутая кромка с градиентом, сквозь закрытые веки — тёплый свет
function lids2(c,op){if(op>=1)return;const e=1-op,hc=H/2*e,bul=110*e;
  for(const up of [1,-1]){c.save();if(up<0){c.translate(0,H);c.scale(1,-1);}
    c.fillStyle='#07080c';c.beginPath();c.moveTo(-60,-60);c.lineTo(W+60,-60);c.lineTo(W+60,hc-50);c.quadraticCurveTo(W/2,hc+bul*2-50,-60,hc-50);c.closePath();c.fill();
    c.fillStyle=lg(c,0,hc+bul-90,0,hc+bul+110,[[0,'rgba(7,8,12,.95)'],[.5,'rgba(7,8,12,.5)'],[1,'rgba(7,8,12,0)']]);c.beginPath();c.moveTo(-60,hc-70);c.lineTo(W+60,hc-70);c.lineTo(W+60,hc+60);c.quadraticCurveTo(W/2,hc+bul*2+120,-60,hc+60);c.closePath();c.fill();c.restore();}
  if(e>.65){c.fillStyle=`rgba(64,16,14,${((e-.65)/.35*.4).toFixed(3)})`;c.fillRect(0,0,W,H);}}
S3.lids2=lids2;
S3.shot=(c,t)=>{c.fillStyle='#000';c.fillRect(0,0,W,H);
  if(GEM){if(t>=21.95&&t<23.72){S3.raiDraw(c,t);return;}if(t>=23.72&&t<24.02){slide(c,t);return;}}
  else if(t>=TDIVE&&t<THAND){S3.raiDraw(c,t);return;}
  const lk=!GEM?ss(t,25.16,25.6):0;if(lk>0){if(!BL)BL=mk(W,H);const X=BL.getContext('2d');X.setTransform(1,0,0,1,0,0);worldBlur(X,t);c.filter=`blur(${(10*lk).toFixed(1)}px)`;c.drawImage(BL,0,0);c.filter='none';}else worldBlur(c,t);portal(c,t);
  // свет офиса: чисто и светло, без желтизны — лёгкая прохлада от окна сверху
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,0,0,0,H,[[0,'rgba(210,228,245,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
  if(lk>0)lids2(c,1-lk);};

/* ---------- кадры К9–К13 = один мир; переходы внутри него ---------- */
for(const k of [9,10,11,12,13]){DV.sc[k]=(c,u,S,tp)=>S3.shot(c,tp);DV.post[k]={bloom:.12,vig:.22};delete DV.sy[k];if(k>9)DV.tr[k]=['hard'];}
DV.tr[14]=GEM?['cut']:['hard'];
if(!GEM){const sc14o=DV.sc[14];DV.sc[14]=(c,u,S,tp)=>{const k=ss(u,.0,.34);if(k>=1){sc14o(c,u,S,tp);return;}
  const x=DV.buf(6);x.save();sc14o(x,u,S,tp);x.restore();x.setTransform(1,0,0,1,0,0);const bl=18*(1-k);c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.filter='none';
  if(k<.6){c.save();c.globalCompositeOperation='screen';c.globalAlpha=.35*(1-k/.6);c.filter='blur(30px)';c.drawImage(x.canvas,0,0);c.filter='none';c.restore();}lids2(c,k);};}
/* ---------- К14 → К15: влёт прямо в розовую дверь VELVET (не в жёлтую витрину), розово-золотая вспышка, внутри — Миша ---------- */
const DOOR=[[26.30,800,1150],[26.40,700,1190],[26.45,569,1210],[26.50,517,1215],[26.55,452,1223],[26.60,395,1230]];
const doorAt=t=>{if(t<=DOOR[0][0])return DOOR[0].slice(1);for(let i=1;i<DOOR.length;i++)if(t<=DOOR[i][0]){const a=DOOR[i-1],b=DOOR[i],k=(t-a[0])/(b[0]-a[0]);return [lp(a[1],b[1],k),lp(a[2],b[2],k)];}return DOOR[DOOR.length-1].slice(1);};
{const inner=DV.sc[14];DV.sc[14]=(c,u,S,tp)=>{const k=sg(tp,26.32,26.6);if(k<=0||Q.get('notr15')){inner(c,u,S,tp);return;}const d=doorAt(tp),z=1+9*Math.pow(k,2.4),e=k*k;
  c.save();c.translate(lp(d[0],540,e),lp(d[1],960,e));c.scale(z,z);c.translate(-d[0],-d[1]);inner(c,u,S,tp);c.restore();
  const q=[lp(d[0],540,e),lp(d[1],960,e)],R=90+1400*Math.pow(k,1.6);c.save();c.globalCompositeOperation='screen';
  c.fillStyle=rg(c,q[0],q[1],0,q[0],q[1],R,[[0,`rgba(255,120,190,${(.25+.75*k).toFixed(3)})`],[.45,`rgba(255,170,120,${(.5*k).toFixed(3)})`],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();}
  DV.tr[15]=['hard'];}
/* ---------- К15 · Миша в VIP «VELVET»: тот же стандарт людей (свет 70/30, мягкая полутень, розовая кромка клуба), без лампы за головой и обрезанного соседа ---------- */
const MISHA={sk:{b:'#e2b29a',s:'#bd8771',d:'#8c5846',l:'#f5d5c3',lip:'#b47264',lipD:'#83473e'},hair:{kind:'bald'},brow:'#4e4038',iris:'#46362d',
  suit:{b:'#e6e4df',s:'#b8b4ad',d:'#9b978f',l:'#f3f2ee'},shirt:{b:'#2a2b33',s:'#1b1c22',l:'#353741'},open:1,chain:'#d6b46c',sw:29,hw:9.9,jw:1.02,nw:1.1,stub:1,heavy:.45,age:.35,rim:'rgba(255,120,190,.8)',ol:'#2a2630',hd:3.3};
const MSK={b:MISHA.sk.b,s:MISHA.sk.s,d:MISHA.sk.d,l:MISHA.sk.l};
function velvetBG(c,u){c.fillStyle=lg(c,0,0,0,H,[[0,'#120a17'],[.5,'#1c0c22'],[1,'#0b060e']]);c.fillRect(0,0,W,H);const par=u*30;
  c.save();c.globalCompositeOperation='screen';
  [[80,560,1000,520,'#ff3d9a'],[40,820,1060,850,'#ffb04a']].forEach(([x0,y0,x1,y1,col])=>{c.strokeStyle=rgba(col,.5);c.lineWidth=4;c.beginPath();c.moveTo(x0-par,y0);c.lineTo(x1-par,y1);c.stroke();c.filter='blur(16px)';c.strokeStyle=rgba(col,.4);c.lineWidth=26;c.stroke();c.filter='none';});
  const r=rng(15);for(let i=0;i<24;i++){const x=r()*1240-80-par*(.5+r()),y=200+r()*820,rr=22+r()*60,col=['#ff4fa3','#ffb45a','#9c6bff','#ff7a5c'][i%4];
    c.fillStyle=rg(c,x,y,0,x,y,rr,[[0,rgba(col,.3)],[.6,rgba(col,.15)],[1,'rgba(0,0,0,0)']]);c.fillRect(x-rr,y-rr,2*rr,2*rr);}c.restore();}
function boothBack(c,B,ty){// стёганая кожаная спинка дивана за Мишей
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);const P=['M',-52,ty+12,'L',-52,-30,'C',-52,-52,-40,-62,-20,-62,'L',20,-62,'C',40,-62,52,-52,52,-30,'L',52,ty+12,'Z'];
  P4.pth(c,P);c.fillStyle='#45162a';c.fill();c.save();P4.pth(c,P);c.clip();c.fillStyle='#34101f';c.fillRect(18,-70,40,ty+90);
  c.strokeStyle='rgba(20,4,12,.45)';c.lineWidth=.5;for(let i=-6;i<=6;i++){c.beginPath();c.moveTo(i*10-40,-62);c.lineTo(i*10+40,ty+12);c.stroke();c.beginPath();c.moveTo(i*10+40,-62);c.lineTo(i*10-40,ty+12);c.stroke();}
  for(let j=0;j<8;j++)for(let i=-5;i<=5;i++){const x=i*10+(j%2?5:0),y=-57+j*10;c.fillStyle='rgba(18,4,10,.6)';c.beginPath();c.arc(x,y,.9,0,TAU);c.fill();c.fillStyle='rgba(255,170,200,.18)';c.beginPath();c.arc(x-.3,y-.3,.5,0,TAU);c.fill();}
  c.restore();c.strokeStyle='rgba(255,110,180,.55)';c.lineWidth=.8;c.beginPath();c.moveTo(-48,-50);c.quadraticCurveTo(-40,-62,-20,-62);c.lineTo(20,-62);c.quadraticCurveTo(40,-62,48,-50);c.stroke();c.restore();}
function tumbler(c,p,s,held){if(p[2]<=0)return;const w=8*s,h=9*s,x=p[0],y=p[1];c.save();if(!held){c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(x+1.2*s,y+.3*s,w*.58,w*.16,0,0,TAU);c.fill();}
  c.fillStyle='rgba(200,150,80,.85)';c.beginPath();c.moveTo(x-w/2+.2*s,y-h*.42);c.lineTo(x+w/2-.2*s,y-h*.42);c.lineTo(x+w/2-.3*s,y-.6*s);c.quadraticCurveTo(x,y+.2*s,x-w/2+.3*s,y-.6*s);c.closePath();c.fill();
  c.fillStyle='rgba(240,230,215,.55)';c.fillRect(x-w*.32,y-h*.62,w*.3,w*.3);c.fillRect(x+w*.02,y-h*.55,w*.26,w*.26);
  c.strokeStyle='rgba(230,236,245,.7)';c.lineWidth=Math.max(1,.25*s);c.beginPath();c.moveTo(x-w/2,y-h);c.lineTo(x-w/2+.3*s,y-.5*s);c.quadraticCurveTo(x,y+.3*s,x+w/2-.3*s,y-.5*s);c.lineTo(x+w/2,y-h);c.stroke();
  c.beginPath();c.ellipse(x,y-h,w/2,w*.12,0,0,TAU);c.stroke();c.fillStyle='rgba(255,255,255,.5)';c.fillRect(x-w*.38,y-h*.9,w*.07,h*.75);c.fillStyle='rgba(255,120,190,.45)';c.fillRect(x+w*.3,y-h*.85,w*.06,h*.6);c.restore();}
function sc15M(c,u,S,tp){velvetBG(c,u);const C=cam(LK([6,-100,lp(38,48,sm(cl(u/.8)))],[2,-108,160])),br=.15*Math.sin(tp*2.4),lean=ss(tp,26.3,26.8);
  const B=C.P(0,-113+br+lean*.8,160-lean*5),ty=(C.P(0,-72,140)[1]-B[1])/B[3];boothBack(c,B,ty);
  const TB2=[[26.3,27.08]],tk=c2talk(tp,TB2,7),ph=tk<.15?0:tk<.45?1:tk<.75?2:3,bl=cl(1-Math.abs(tp-27.18)/.07);
  const P=Object.assign({},MISHA,{ty,px:B[3],hx:-.06+.04*Math.sin(tp*1.3),nod:.6*c2bump(tp,[26.75],.12),tilt:-.03+.02*Math.sin(tp*4)*c2on(tp,TB2),eo:1-cl(bl),look:-.15,ph,smirk:.7,bl:.5,br:.15,brt:br*.6});
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);P4.person(c,P);c.restore();
  // низкий глянцевый стол: чёрный лак, полоса розового неона в отражении
  const T=[[-90,-72,40],[90,-72,40],[90,-72,140],[-90,-72,140]],q=clipP(C,T);if(q){PP(c,q);c.fillStyle='#0d0c11';c.fill();c.save();PP(c,q);c.clip();
    c.fillStyle=lg(c,0,q[2][1],0,H,[[0,'rgba(255,90,170,.18)'],[.3,'rgba(255,90,170,0)'],[.7,'rgba(255,190,120,.06)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.strokeStyle='rgba(255,140,200,.6)';c.lineWidth=2;c.beginPath();c.moveTo(q[3][0],q[3][1]);c.lineTo(q[2][0],q[2][1]);c.stroke();}
  // руки: левая на столе у стакана, правая на «твои» указывает на тебя
  const bz=160-lean*5,by=-113+br+lean*.8,com={suit:MISHA.suit,shirt:{b:'#2a2b33',s:'#1b1c22'},sk:MSK,ol:MISHA.ol,ey:-73,rim:'rgba(255,120,190,.6)',hi:'rgba(255,255,255,.6)'};
  const WL=[-15,-93,bz-40],WR=[10,-99-1.6*Math.max(0,Math.sin((tp-26.62)*15))*c2on(tp,[[26.6,27.1]]),bz-46];
  const aL=P4.arm(c,C,[-24,by+6.5,bz-3],WL,Object.assign({},com,{pole:[-.6,1,.3],pose:'rest',th:-1,curl:.55}));
  if(aL){const {pe,pw}=aL,L=Math.hypot(pw[0]-pe[0],pw[1]-pe[1])||1,ux=(pw[0]-pe[0])/L,uy=(pw[1]-pe[1])/L,s2=pw[3];tumbler(c,[pw[0]+ux*9*s2+1.5*s2,pw[1]+uy*9*s2+5*s2,1],s2,1);}   // стакан виски в руке
  P4.arm(c,C,[24,by+6.5,bz-3],WR,Object.assign({},com,{pole:[.8,1,.4],pose:'point',th:1,aim:Math.PI*.6}));
  
  // вход из розово-золотой вспышки двери
  const f=1-ss(tp,26.6,26.76);if(f>0){c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(255,140,200,${(.85*f).toFixed(3)})`;c.fillRect(0,0,W,H);c.fillStyle=`rgba(255,190,120,${(.4*f).toFixed(3)})`;c.fillRect(0,0,W,H);c.restore();}}
DV.sc[15]=(c,u,S,tp)=>{const z=lp(1.08,1,ss(tp,26.6,26.95));c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);sc15M(c,u,S,tp);c.restore();};DV.post[15]={bloom:.3,vig:.5};delete DV.sy[15];
})();}
