// «Духless» — вокзал с Юлей (09.12; Андрей: «сделай 3 сцены на поезде с Юлей»; ТЗ Gemini через Андрея):
// одна и та же сцена у поезда в трёх подходах к людям, один свет и один перрон — сравнить лоб в лоб.
//   v1 — в рост на скелете (Макс v4.4 сидит на скамейке, Юля v4 стоит у вагона, говорит, жест рукой);
//   v2 — «как 3 гота» (vok3g.js, 09.12 заново): Юля крупно в лоб от глаз Макса, плоско с текстурой, фон в боке → диорама;
//        прежний v2 (маленькая кукла на перроне) — стиль v2old;
//   v3 — сидят рядом на скамейке, по грудь: ноги закрыты передним планом, всё — в лица, руки, дыхание.
// Позы — m4/vok.json (people12/anidoodle-max/src/vokdump.ts), рисовка людей — m4.js. Перрон — тут же, в 3D.
//   ролик:  N=150 NW=4 node render.mjs vok v1|v2|v3 out.mp4      кадры: node render.mjs vok v2 <папка> shots 1,2.5
const VSTY=Q.get('style')||'v1';let VK=null;
{const i0=CLIP.init;CLIP.init=async()=>{await i0();VK=await (await fetch('m4/vok.json')).json();};}

// ---------- 3D: отсечение по ближней плоскости и многоугольник ----------
function camZ(C,p){return dt(v(p,C.eye),C.fw);}
function clip3(C,pts,zn){zn=zn||.25;const o=[];for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length],za=camZ(C,a),zb=camZ(C,b);
  if(za>=zn)o.push(a);if((za>=zn)!==(zb>=zn)){const t=(zn-za)/(zb-za);o.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]);}}return o;}
function poly3(c,C,pts,fill){const q=clip3(C,pts);if(q.length<3)return null;const s=q.map(p=>P2(C,p));pth(c,s);if(fill){c.fillStyle=fill;c.fill();}return s;}

// ---------- перрон ночью: вагон с тёплыми окнами, холодные фонари, снег, пар ----------
const TZ=-2.7,TX0=-26,TX1=20,WIN=2.55;// плоскость борта вагона, окна через 2,55 м
function platform(c,C,t,o){o=o||{};
  // небо и дальний город
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#05070d'],[.42,'#0c1220'],[.6,'#121a2a'],[1,'#07090e']]);c.fillRect(0,0,1080,1920);
  const hz=P2(C,[-40,1.6,-40])[1];c.save();c.globalCompositeOperation='lighter';
  for(let k=0;k<60;k++){const x=rnd(k*3.1)*1080,y=hz-10-rnd(k*7.3)*60,r=2+rnd(k*1.7)*5;spot(c,x,y,r*4,`rgba(${rnd(k)>.5?'255,190,120':'140,170,230'},${.12+.1*rnd(k*9)})`);}c.restore();
  // навес: тёмная плоскость сверху с полосой ламп
  poly3(c,C,[[TX0,4.3,TZ-.6],[TX1,4.3,TZ-.6],[TX1,4.1,6],[TX0,4.1,6]],'#0a0d14');
  for(let x=TX0;x<TX1;x+=3.2){const s=poly3(c,C,[[x,4.08,-1],[x+1.6,4.08,-1],[x+1.6,4.08,-.82],[x,4.08,-.82]],'rgba(200,220,255,.55)');}
  // рельсы и низ за краем платформы
  poly3(c,C,[[TX0,-.05,TZ+.3],[TX1,-.05,TZ+.3],[TX1,-1.3,TZ+.3],[TX0,-1.3,TZ+.3]],'#05060a');
  // вагон: борт, крыша, полоса, окна, двери, межвагонные стыки
  const top=3.55,bot=.12;poly3(c,C,[[TX0,bot,TZ],[TX1,bot,TZ],[TX1,top,TZ],[TX0,top,TZ]],'#1d2633');
  poly3(c,C,[[TX0,top,TZ],[TX1,top,TZ],[TX1,top+.35,TZ-.5],[TX0,top+.35,TZ-.5]],'#141b25');
  poly3(c,C,[[TX0,.78,TZ+.01],[TX1,.78,TZ+.01],[TX1,.92,TZ+.01],[TX0,.92,TZ+.01]],'#7a2a2e');
  poly3(c,C,[[TX0,.95,TZ+.01],[TX1,.95,TZ+.01],[TX1,.99,TZ+.01],[TX0,.99,TZ+.01]],'#c9b68a');
  for(let x=TX0+.6,k=0;x<TX1;x+=WIN,k++){const door=k%5===2,x1=x+(door?1.0:1.62),y0=door?.2:1.22,y1=door?2.45:2.18;
    poly3(c,C,[[x-.06,y0-.06,TZ+.005],[x1+.06,y0-.06,TZ+.005],[x1+.06,y1+.06,TZ+.005],[x-.06,y1+.06,TZ+.005]],'#0c1018');
    const s=poly3(c,C,[[x,y0,TZ+.01],[x1,y0,TZ+.01],[x1,y1,TZ+.01],[x,y1,TZ+.01]]);if(!s)continue;
    const fl=.85+.15*Math.sin(t*1.3+k*2.1);c.fillStyle=lg(c,0,P2(C,[x,y1,TZ])[1],0,P2(C,[x,y0,TZ])[1],[[0,`rgba(255,214,150,${.95*fl})`],[1,`rgba(214,138,70,${.9*fl})`]]);c.fill();
    if(!door){// силуэты пассажиров и спинки кресел внутри
      c.save();pth(c,s);c.clip();for(let j=0;j<3;j++){const px=x+.25+j*.5;if(rnd(k*5+j)<.45)continue;const hp=P2(C,[px,1.72,TZ-.4]),hs=prj(C,[px,1.72,TZ-.4])[3];
        c.fillStyle='rgba(70,40,30,.55)';c.beginPath();c.ellipse(hp[0],hp[1],.1*hs,.12*hs,0,0,TAU);c.fill();c.fillRect(hp[0]-.2*hs,hp[1]+.1*hs,.4*hs,.5*hs);}
      c.restore();line(c,[P2(C,[x+.81,y0,TZ+.012]),P2(C,[x+.81,y1,TZ+.012])],2.2,'#1a1410');}
    // свет из окна ложится на перрон — тёплая дорожка (горит мягко)
    c.save();c.globalCompositeOperation='lighter';const fs=poly3(c,C,[[x-.1,0,TZ+.3],[x1+.1,0,TZ+.3],[x1+.9,0,TZ+2.6],[x-.7,0,TZ+2.6]]);
    if(fs){const a=P2(C,[(x+x1)/2,0,TZ+.3]),b=P2(C,[(x+x1)/2,0,TZ+2.6]);c.fillStyle=lg(c,a[0],a[1],b[0],b[1],[[0,'rgba(255,170,90,.16)'],[1,'rgba(255,170,90,0)']]);c.fill();}c.restore();}
  for(let x=TX0+12.4;x<TX1;x+=12.75)poly3(c,C,[[x,bot,TZ+.02],[x+.25,bot,TZ+.02],[x+.25,top,TZ+.02],[x,top,TZ+.02]],'#080a0f');
  // перрон: плита, жёлтая полоса у края, мокрые отражения окон
  const pf=poly3(c,C,[[TX0,0,TZ+.3],[TX1,0,TZ+.3],[TX1,0,8],[TX0,0,8]]);
  if(pf){const a=P2(C,[0,0,TZ+.3]),b=P2(C,[0,0,4]);c.fillStyle=lg(c,0,a[1],0,b[1],[[0,'#1b1f27'],[1,'#252a33']]);c.fill();}
  poly3(c,C,[[TX0,.005,TZ+.42],[TX1,.005,TZ+.42],[TX1,.005,TZ+.6],[TX0,.005,TZ+.6]],'#a88a2c');
  poly3(c,C,[[TX0,.006,TZ+.3],[TX1,.006,TZ+.3],[TX1,.006,TZ+.36],[TX0,.006,TZ+.36]],'#c9ccd2');
  c.save();c.globalCompositeOperation='lighter';
  for(let x=TX0+.6,k=0;x<TX1;x+=WIN,k++){const x1=x+1.62;const s=poly3(c,C,[[x,0,TZ+.65],[x1,0,TZ+.65],[x1,0,TZ+1.5],[x,0,TZ+1.5]]);if(!s)continue;
    const a=P2(C,[x,0,TZ+.65]),b=P2(C,[x,0,TZ+1.5]);c.fillStyle=lg(c,0,a[1],0,b[1],[[0,'rgba(255,190,120,.13)'],[1,'rgba(255,190,120,0)']]);c.fill();}
  c.restore();
  // фонари: столб, холодный свет, пятно на полу
  for(const lx of (o.lamps||[-6.5,1.6,9.5])){const lz=-1.55;if(camZ(C,[lx,3.6,lz])<.8||camZ(C,[lx,0,lz+.9])<.8)continue;poly3(c,C,[[lx-.05,0,lz],[lx+.05,0,lz],[lx+.05,3.6,lz],[lx-.05,3.6,lz]],'#11151d');
    const h=P2(C,[lx,3.6,lz]),hs=prj(C,[lx,3.6,lz])[3];c.fillStyle='#d9e6ff';c.beginPath();c.ellipse(h[0],h[1],.16*hs,.05*hs,0,0,TAU);c.fill();
    c.save();c.globalCompositeOperation='lighter';spot(c,h[0],h[1],1.1*hs,'rgba(150,185,255,.33)');spot(c,h[0],h[1],.35*hs,'rgba(220,235,255,.6)');
    const fp=P2(C,[lx,0,lz+.6]),fs=prj(C,[lx,0,lz+.6])[3];c.translate(fp[0],fp[1]);c.scale(1,.28);spot(c,0,0,1.5*fs,'rgba(130,165,235,.22)');c.restore();
    // конус света в снегу
    c.save();c.globalCompositeOperation='lighter';const g0=P2(C,[lx,3.5,lz]),g1=P2(C,[lx-1.1,0,lz+.9]),g2=P2(C,[lx+1.1,0,lz+.9]);
    pth(c,[g0,g1,g2]);c.fillStyle=lg(c,0,g0[1],0,g1[1],[[0,'rgba(160,190,255,.10)'],[1,'rgba(160,190,255,0)']]);c.fill();c.restore();}
}
// пар из-под вагона — медленные мягкие клубы
function steam(c,C,t){c.save();c.globalCompositeOperation='lighter';
  for(let k=0;k<14;k++){const ph=(t*.09+rnd(k*3.3))%1,x=TX0+6+rnd(k*1.9)*24,p=[x+ph*.6,.15+ph*1.4,TZ+.45+ph*.5],q=prj(C,p);if(q[2]<.3)continue;
    const r=(.35+ph*.9)*q[3],a=.07*Math.sin(Math.PI*ph);spot(c,q[0],q[1],r,`rgba(200,205,220,${a})`);}c.restore();}
// снег: близкие хлопья крупнее и размытее
function snow(c,C,t,o){o=o||{};c.save();
  for(let k=0;k<(o.n||260);k++){const sp=.32+rnd(k*1.3)*.25,y=4.6-((t*sp+rnd(k*2.7)*4.6)%4.6),x=(o.x0||-6)+rnd(k*5.1)*(o.w||12)+.12*Math.sin(t*.9+k),z=(o.z0||-2.2)+rnd(k*7.7)*(o.d||6.5);
    const q=prj(C,[x,y,z]);if(q[2]<.35||q[0]<-40||q[0]>1120||q[1]<-40||q[1]>1960)continue;const r=Math.max(1.2,.011*q[3]),a=Math.min(.85,.25+1.6/q[2]);
    if(r>5){c.fillStyle=rg(c,q[0],q[1],0,q[0],q[1],r,[[0,`rgba(235,240,255,${a*.5})`],[1,'rgba(235,240,255,0)']]);c.fillRect(q[0]-r,q[1]-r,2*r,2*r);}
    else{c.globalAlpha=a;c.fillStyle='#e9eefb';c.beginPath();c.arc(q[0],q[1],r,0,TAU);c.fill();c.globalAlpha=1;}}c.restore();}
function grade(c){c.fillStyle=rg(c,540,900,420,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.6)']]);c.fillRect(0,0,1080,1920);
  c.fillStyle=lg(c,0,0,0,1920,[[0,'rgba(4,6,12,.55)'],[.14,'rgba(4,6,12,0)'],[.86,'rgba(4,6,12,0)'],[1,'rgba(4,6,12,.6)']]);c.fillRect(0,0,1080,1920);}
function label(c,a,b){txt(c,a,540,96,{font:'800 34px Rub',fill:'#e9e4dc'});txt(c,b,540,140,{font:'600 23px Rub',fill:'#9aa3b8'});}

// ---------- скамейка: сиденье из реек, спинка, чугунные ножки ----------
function bench3(c,C,ctr,ang,len,o){o=o||{};const u=[Math.cos(ang),0,-Math.sin(ang)],f=[Math.sin(ang),0,Math.cos(ang)],h=VK.seatH;
  const W=(a,b,y)=>[ctr[0]+u[0]*a+f[0]*b,y,ctr[2]+u[2]*a+f[2]*b],L=len/2,s=prj(C,[ctr[0],h,ctr[2]])[3],lw=Math.max(1.2,s*.004);
  const box=(pts,fill)=>{const q=hull(pts.map(p=>P2(C,p)));cel(c,PL(q),fill,'#1c1512',.0,lw);};
  if(!o.seatOnly){for(const a of [-L+.12,L-.12]){box([W(a-.03,-.2,0),W(a+.03,-.2,0),W(a-.03,.2,0),W(a+.03,.2,0),W(a-.03,-.2,h-.03),W(a+.03,-.2,h-.03),W(a-.03,.22,h-.03),W(a+.03,.22,h-.03)],'#15171c');
      box([W(a-.03,-.24,h),W(a+.03,-.24,h),W(a-.03,-.3,h+.42),W(a+.03,-.3,h+.42),W(a-.03,-.21,h),W(a+.03,-.21,h)],'#15171c');}
    for(const y of [h+.16,h+.29,h+.4])box([W(-L,-.27-.05*(y-h),y),W(L,-.27-.05*(y-h),y),W(-L,-.27-.05*(y-h),y+.085),W(L,-.27-.05*(y-h),y+.085),W(-L,-.24-.05*(y-h),y),W(L,-.24-.05*(y-h),y+.085)],'#5a4636');}
  for(const b of [-.18,-.06,.06,.18])box([W(-L,b-.05,h-.03),W(L,b-.05,h-.03),W(-L,b+.05,h-.03),W(L,b+.05,h-.03),W(-L,b-.05,h),W(L,b-.05,h),W(-L,b+.05,h),W(L,b+.05,h)],'#6a523f');
  // снег на сиденье по краям
  const sn=P2(C,W(-L+.05,.0,h+.005)),sn2=P2(C,W(L-.08,.05,h+.005));c.fillStyle='rgba(225,232,245,.6)';c.beginPath();c.ellipse(sn[0],sn[1],.07*s,.015*s,0,0,TAU);c.fill();c.beginPath();c.ellipse(sn2[0],sn2[1],.06*s,.013*s,0,0,TAU);c.fill();}

// ---------- речь и моргание ----------
const MO_=['a','e','o','e','a','n','o','a','e','n'];
function mouthAt(t,a,b){if(t<a||t>b)return null;const k=Math.floor((t-a)*8.5);return MO_[k%MO_.length];}
function blinkAt(t,seed){for(const b of [0.4,1.9,3.3,4.4].map(x=>x+seed*.37)){const d=t-b;if(d>=0&&d<.16)return d<.08?d/.08:1-(d-.08)/.08;}return 0;}

// ---------- Вариант 1: в рост ----------
function v1(c,i){const t=i/30,V=VK.v1,u=Math.min(1,i/149),ez=u*u*(3-2*u);
  const C=cam([1.35-.25*ez,1.3,3.9-.4*ez],[-.05,.9,-.1],1180,540,1060);
  platform(c,C,t);steam(c,C,t);
  const Mp=V.max[i],Yp=V.yu[i],hip=Mp.J.pelvis;
  floorSh(c,...P2(C,[V.bench[0],0,V.bench[2]+.05]),190);floorSh(c,...P2(C,[-.5,0,.2]),120);
  bench3(c,C,[V.bench[0]+.25,0,V.bench[2]-.02],0,1.7);
  const me=mouthAt(t,3.25,4.55),ye=mouthAt(t,.7,2.85);
  figure(c,Mp,C,{emo:{lid:.12,m:me||'n'},blink:blinkAt(t,1),look:-.2},RIM,3);
  figure(c,Yp,C,YU({emo:{lid:.08,sq:.1,m:ye||'cold'},blink:blinkAt(t,0),look:.15}),'#ffc690',3);
  snow(c,C,t);grade(c);label(c,'ВАРИАНТ 1 · в рост на скелете','Макс v4.4 + Юля v4');}

// ---------- Вариант 2: от глаз Макса, Юля — плоская кукла без аниме ----------
// кукла в экранных координатах: x — середина, fy — пол, H — рост в пикселях; s — состояние
function doll2(c,x,fy,H,s){const h=H/7.1,lw=Math.max(1.6,H*.0022),K='#1a1416';
  const SK='#e8c2a6',SKs='#c4957d',PK='#5d6440',PKs='#41472e',PKd='#323823',FUR='#8f7c63',FURs='#6a5a45',HAIR='#1d1719',HAIRs='#120d0f',JEAN='#3f5674',JEANs='#2b3c53',TOP='#1d1c22';
  const br=1+.006*Math.sin(s.t*2*Math.PI/3.4),sw=Math.sin(s.t*1.3)*.012*H;
  c.save();c.translate(x,fy);
  const sh=(pts,base,shade,k)=>cel(c,SH(pts),base,shade,k||0,lw);
  // ноги: джинсы и кеды
  for(const [sx,dk] of [[1,0],[-1,1]]){const lx=sx*h*.34;
    sh([[lx-h*.36,-h*3.4],[lx+h*.36,-h*3.4],[lx+h*.27,-h*1.9],[lx+h*.22,-h*.2],[lx-h*.22,-h*.2],[lx-h*.29,-h*1.9]],dk?JEANs:JEAN,JEANs,dk?0:h*.08);
    sh([[lx-h*.28,-h*.28],[lx+h*.3,-h*.28],[lx+h*.6,-h*.06],[lx+h*.6,0],[lx-h*.3,0]],'#26272d','#17181c',0);
    c.fillStyle='#ddd8cf';c.fillRect(lx-h*.3,-h*.07,h*.9,h*.07);}
  c.translate(sw*.3,0);c.scale(1,br);
  // дальняя рука (под паркой)
  const arm=(sh0,el,wr,dk)=>{const pts=[sh0,el,wr];const rb=ribbon(pts,[h*.42,h*.36,h*.32]);cel(c,PL(rb),dk?PKs:PK,PKd,h*.08,lw);
    const d=[wr[0]-el[0],wr[1]-el[1]],dl=Math.hypot(...d);hand(c,[wr[0]+d[0]/dl*h*.04,wr[1]+d[1]/dl*h*.04],d,1,H/1.65,lw,'',dk);};
  arm([-h*.82,-h*5.65],[-h*1.0,-h*4.6],[-h*.92,-h*3.75],1);
  // парка — одна форма, мех у ворота
  const P=[[-h*.78,-h*5.95],[h*.78,-h*5.95],[h*1.08,-h*5.6],[h*1.05,-h*4.4],[h*1.08,-h*2.55],[-h*1.08,-h*2.55],[-h*1.05,-h*4.4],[-h*1.08,-h*5.6]];
  cel(c,PL(P),PK,PKs,h*.14,lw);
  c.save();pth(c,P);c.clip();line(c,[[h*.05,-h*5.7],[h*.08,-h*2.95]],lw,PKd);
  for(const sx of [-1,1]){pth(c,[[sx*h*.25,-h*3.75],[sx*h*.95,-h*3.8],[sx*h*.95,-h*3.68],[sx*h*.25,-h*3.63]]);c.fillStyle=PKd;c.fill();}
  pth(c,[[-h*.22,-h*5.8],[h*.22,-h*5.8],[h*.06,-h*5.0],[-h*.06,-h*5.0]]);c.fillStyle=TOP;c.fill();c.restore();
  // шея и голова (наклон)
  c.save();c.translate(0,-h*5.82);c.rotate(s.tilt||0);
  sh([[-h*.2,h*.1],[h*.2,h*.1],[h*.18,-h*.42],[-h*.18,-h*.42]],SK,SKs,h*.05);
  // волосы сзади — до лопаток
  const hs=Math.sin(s.t*1.1)*h*.03;sh([[-h*.62,-h*1.45],[h*.62,-h*1.45],[h*.68,-h*.4],[h*.62+hs,h*.45],[h*.3,h*.55],[-h*.3,h*.55],[-h*.62+hs,h*.45],[-h*.68,-h*.4]],HAIR,HAIRs,0);
  // мех капюшона вокруг шеи
  const fur=[];for(let k=0;k<=14;k++){const a=Math.PI*(.05+.9*k/14),r=h*(.78+(k%2?.06:0));fur.push([Math.cos(a)*r*1.1,h*.12+Math.sin(a)*h*.2-h*.05]);}
  for(let k=14;k>=0;k--){const a=Math.PI*(.05+.9*k/14);fur.push([Math.cos(a)*h*.38,h*.02+Math.sin(a)*h*.08]);}sh(fur,FUR,FURs,h*.04);
  // лицо: овал к подбородку, взрослое
  const F=[[0,-h*1.42],[h*.42,-h*1.32],[h*.55,-h*.98],[h*.55,-h*.6],[h*.46,-h*.28],[h*.28,-h*.06],[0,h*.02],[-h*.28,-h*.06],[-h*.46,-h*.28],[-h*.55,-h*.6],[-h*.55,-h*.98],[-h*.42,-h*1.32]];
  sh(F,SK,SKs,0);
  c.save();cel(c,SH(F),SK,SK,0,0,true);SH(F)(c);c.clip();pth(c,[[h*.22,-h*1.5],[h*.6,-h*1.5],[h*.6,h*.1],[h*.12,h*.1],[h*.26,-h*.5]]);c.fillStyle='rgba(150,95,80,.28)';c.fill();c.restore();
  // глаза: миндаль средней величины, веко линией, без бликов
  const bl=s.blink||0,ey=-h*.78,lk=(s.look||0)*h*.05;
  for(const sx of [-1,1]){const ex=sx*h*.22,w=h*.15,op=h*.065*(1-bl);
    if(bl>.6){line(c,[[ex-w,ey+h*.01],[ex+w,ey+h*.01]],lw*1.1,K);continue;}
    c.beginPath();c.moveTo(ex-w,ey);c.quadraticCurveTo(ex,ey-op*1.6,ex+w,ey);c.quadraticCurveTo(ex,ey+op,ex-w,ey);c.closePath();c.fillStyle='#ece6de';c.fill();
    c.save();c.clip();c.beginPath();c.arc(ex+lk,ey-op*.1,h*.058,0,TAU);c.fillStyle='#4e3b30';c.fill();c.beginPath();c.arc(ex+lk,ey-op*.1,h*.026,0,TAU);c.fillStyle='#120d0c';c.fill();c.restore();
    c.beginPath();c.moveTo(ex-w*1.05,ey+h*.005);c.quadraticCurveTo(ex,ey-op*1.7,ex+w*1.05,ey-h*.01);c.lineWidth=lw*1.15;c.strokeStyle=K;c.stroke();
    // брови — ровные, взрослые
    pth(c,[[ex-sx*w*1.05,ey-h*.2],[ex+sx*w*1.1,ey-h*.25-(s.brow||0)*h*.04],[ex+sx*w*1.1,ey-h*.21-(s.brow||0)*h*.04],[ex-sx*w*1.05,ey-h*.165]]);c.fillStyle=HAIR;c.fill();}
  // нос — тень, губы — приглушённые
  line(c,[[h*.03,-h*.7],[h*.07,-h*.48],[-h*.02,-h*.44]],lw*.9,'#a46e5a');
  const m=s.m||'n',my=-h*.25;
  if(m==='n'){line(c,[[-h*.13,my],[0,my+h*.008],[h*.13,my-h*.004]],lw*1.1,'#7d4a42');}
  else{const op=m==='a'?h*.09:m==='o'?h*.08:h*.04,hw=m==='o'?h*.07:h*.12;c.beginPath();c.moveTo(-hw,my);c.quadraticCurveTo(0,my-h*.025,hw,my);c.quadraticCurveTo(0,my+op,-hw,my);c.closePath();c.fillStyle='#4a2422';c.fill();c.lineWidth=lw*.9;c.strokeStyle='#7d4a42';c.stroke();}
  // волосы спереди: пробор, прямые пряди вдоль лица
  sh([[-h*.04,-h*1.5],[h*.5,-h*1.42],[h*.66,-h*1.0],[h*.62,-h*.2],[h*.5,h*.3],[h*.48,-h*.6],[h*.4,-h*1.15],[h*.05,-h*1.28]],HAIR,HAIRs,0);
  sh([[-h*.04,-h*1.5],[-h*.5,-h*1.42],[-h*.66,-h*1.0],[-h*.64,-h*.2],[-h*.52,h*.36],[-h*.5,-h*.6],[-h*.42,-h*1.12],[-h*.12,-h*1.3]],HAIR,HAIRs,0);
  c.restore();
  // ближняя рука: жест ладонью
  const g=s.gest||0,sh0=[h*.82,-h*5.6],el=[h*(1.02-.1*g),-h*(4.6+.25*g)],wr=[h*(.9-.45*g),-h*(3.75+1.15*g)];
  const rb=ribbon([sh0,el,wr],[h*.42,h*.36,h*.32]);cel(c,PL(rb),PK,PKs,h*.1,lw);
  const d=[wr[0]-el[0]+g*h*.1,wr[1]-el[1]-g*h*.5],dl=Math.hypot(...d);hand(c,[wr[0]+d[0]/dl*h*.04,wr[1]+d[1]/dl*h*.04],d,-1,H/1.65,lw,'');
  c.restore();}
function v2(c,i){const t=i/30,hx=.03*Math.sin(t*.9),hy=.015*Math.sin(t*1.7+1);
  const C=cam([.95+hx,1.7+hy,2.5],[-.25,1.2,-.3],1250,540,930);
  platform(c,C,t,{lamps:[-6.5,1.2,9.5]});steam(c,C,t);
  // Юля у вагона: ноги на полу в точке [-.35,0,-.35]
  const foot=prj(C,[-.3,0,.25]),head=prj(C,[-.3,1.65,.25]),H=foot[1]-head[1];
  floorSh(c,foot[0],foot[1]+4,H*.17);
  const g=(t>1.3&&t<3.2)?Math.sin(Math.PI*Math.min(1,(t-1.3)/1.9))**.6:0;
  doll2(c,foot[0],foot[1],H,{t,blink:blinkAt(t,.5),m:mouthAt(t,.5,3.0)||'n',tilt:.05*Math.sin(t*.8)-.04*g,look:.15,gest:g,brow:t>3.4?.5:0});
  // контровой тёплый от окон по краю — мягкое свечение за ней
  c.save();c.globalCompositeOperation='lighter';spot(c,foot[0]-H*.05,foot[1]-H*.62,H*.42,'rgba(255,180,110,.07)');c.restore();
  snow(c,C,t,{x0:-4,w:8,z0:-2,d:4.2,n:300});
  // передний план: край его сумки внизу слева — в расфокусе
  c.save();c.filter='blur(7px)';c.fillStyle='#17120f';c.beginPath();c.moveTo(-40,1930);c.lineTo(-40,1640);c.quadraticCurveTo(160,1600,420,1650);c.lineTo(470,1930);c.closePath();c.fill();
  c.strokeStyle='#3a2a20';c.lineWidth=26;c.beginPath();c.moveTo(380,1930);c.quadraticCurveTo(330,1700,250,1560);c.stroke();c.fillStyle='#8a7a5c';c.fillRect(120,1680,70,24);c.restore();
  grade(c);label(c,'ВАРИАНТ 2 · от глаз Макса','Юля — плоская кукла-вырезка, взрослая, без аниме');}

// ---------- Вариант 3: по грудь на скамейке ----------
function v3(c,i){const t=i/30,u=Math.min(1,i/149),ez=u*u*(3-2*u),V=VK.v3;
  const C=cam([.12-.08*ez,1.2,2.05-.15*ez],[.05,1.02,-.05],1650,540,1000);
  platform(c,C,t,{lamps:[-5,2.4,10]});steam(c,C,t);
  const ang=Math.atan2(-(V.benchM[2]-V.benchY[2]),V.benchM[0]-V.benchY[0]),mid=[(V.benchY[0]+V.benchM[0])/2,0,(V.benchY[2]+V.benchM[2])/2];
  bench3(c,C,[mid[0]-.04*Math.sin(ang),0,mid[2]-.04*Math.cos(ang)],ang,1.9);
  const order=[['m',V.max[i]],['y',V.yu[i]]].sort((a,b)=>camZ(C,b[1].J.pelvis)-camZ(C,a[1].J.pelvis));
  for(const [w,p] of order){if(w==='m')figure(c,p,C,{emo:{lid:.12,m:mouthAt(t,2.7,4.7)||'n'},blink:blinkAt(t,1.3),look:-.25},RIM,3);
    else figure(c,p,C,YU({emo:{lid:.08,sq:.1,m:mouthAt(t,.35,2.3)||'cold'},blink:blinkAt(t,.2),look:.2}),'#ffc690',3);}
  snow(c,C,t,{x0:-3,w:6,z0:-2.2,d:4,n:240});
  // передний план: рюкзак Юли на скамейке у камеры и угол скамейки — в расфокусе, закрывают колени
  c.save();c.filter='blur(9px)';c.fillStyle='#2a2e22';c.beginPath();c.moveTo(-60,1930);c.lineTo(-60,1380);c.quadraticCurveTo(160,1300,360,1400);c.quadraticCurveTo(470,1600,440,1930);c.closePath();c.fill();
  c.fillStyle='#3a3f2e';c.fillRect(60,1480,200,40);c.fillStyle='#1b1d16';c.fillRect(620,1690,520,260);c.fillStyle='#4f3d30';c.fillRect(600,1650,560,46);c.restore();
  grade(c);label(c,'ВАРИАНТ 3 · по грудь, сидят на скамейке','ноги закрыты передним планом — всё в лица, руки, дыхание');}

CLIP.draw=(c,t,i)=>{reset(c);if(VSTY==='v2')return v2g(c,i);if(VSTY==='v2old')return v2(c,i);if(VSTY==='v3')return v3(c,i);v1(c,i);};
