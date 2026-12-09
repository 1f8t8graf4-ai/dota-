// «Духless» — вокзал, вариант 2 заново «как 3 гота» (09.12; Андрей: «ты вообще не понял — посмотри, как 3 гот сделан»).
// Что у @manevrit21 на самом деле (разбор кадров ролика):
//   — крупный план в лоб: голова и плечи на весь кадр, герой смотрит прямо в камеру;
//   — плоская вырезка без тёмной обводки: заливка + тонкая кромка тоном темнее, поверх — зерно «карандаш по бумаге»,
//     волосы — пряди штрихами двух тонов;
//   — фон — объёмное место, сильно размытое (боке), тёплое свечение, тяжёлая виньетка, зерно, расслоение цвета;
//   — общий план — «диорама»: плоская декорация в лоб, маленькие куклы целиком; переходы — рывок камеры со смазом.
// Без аниме: глаза взрослого размера без бликов и ресниц-лучей, без румянца и языка.
//   0–3,1 с — от глаз Макса: Юля крупно говорит с тобой; 3,1–3,45 — рывок; 3,45–5 — диорама: оба на скамейке у вагона.
const G3={};
function g3mk(w,h){const k=document.createElement('canvas');k.width=w;k.height=h;return k;}
function g3init(){if(G3.tex)return;
  // зерно «карандаш по бумаге»: мелкий шум + короткие косые штрихи + крупные пятна
  const k=g3mk(512,512),x=k.getContext('2d'),d=x.createImageData(512,512),a=d.data;
  for(let j=0;j<512;j++)for(let i=0;i<512;i++){const o=(j*512+i)*4;const n=rnd(i*.913+j*7.31)*2-1,b=Math.sin(i*.021+Math.sin(j*.017)*2)*Math.cos(j*.019)*.5;
    const v=236+n*14+b*10;a[o]=a[o+1]=a[o+2]=v;a[o+3]=255;}
  x.putImageData(d,0,0);x.globalAlpha=.09;x.strokeStyle='#5a5048';x.lineCap='round';
  for(let s=0;s<2600;s++){const px=rnd(s*3.7)*512,py=rnd(s*5.9)*512,l=4+rnd(s*1.3)*10;x.lineWidth=.6+rnd(s*2.1)*1.1;x.beginPath();x.moveTo(px,py);x.lineTo(px+l*.55,py-l);x.stroke();}
  G3.tex=k;G3.fg=g3mk(1080,1920);G3.m=g3mk(1080,1920);G3.bg=g3mk(1080,1920);G3.A=g3mk(1080,1920);G3.B=g3mk(1080,1920);G3.sm=g3mk(270,480);}

// замкнутая гладкая кривая через точки (Катмулл–Ром)
function g3path(c,P){const n=P.length,Q=i=>P[(i+n)%n];c.beginPath();c.moveTo(Q(0)[0],Q(0)[1]);
  for(let i=0;i<n;i++){const p0=Q(i-1),p1=Q(i),p2=Q(i+1),p3=Q(i+2);
    c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}c.closePath();}
// форма: заливка + кромка тоном темнее (вместо тёмной обводки)
function g3F(c,P,fill,edge,lw){g3path(c,P);c.fillStyle=fill;c.fill();if(edge){c.lineWidth=lw;c.strokeStyle=edge;c.lineJoin='round';c.stroke();}}
function g3L(c,P,w,col,a){c.save();c.globalAlpha=a==null?1:a;c.beginPath();c.moveTo(P[0][0],P[0][1]);
  if(P.length===3)c.quadraticCurveTo(P[1][0],P[1][1],P[2][0],P[2][1]);else for(let i=1;i<P.length;i++)c.lineTo(P[i][0],P[i][1]);
  c.lineWidth=w;c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';c.stroke();c.restore();}
const g3sym=P=>P.concat(P.slice().reverse().map(p=>[-p[0],p[1]]));// правая половина → симметричная форма

const G3Y={skin:'#edcdb7',skinE:'#cfa28b',skinS:'#d6ab94',hair:'#1d181b',hairH:'#3e3339',hairL:'#5a4a50',iris:'#5b3b2a',lip:'#b9736d',lipD:'#5a2b2a',brow:'#2a2124',
  coat:'#687046',coatE:'#4f5634',coatS:'#59603b',fur:'#a68a64',furE:'#7c6548',furS:'#8f7756',top:'#1f1d23',jean:'#3d5270',jeanS:'#30415a',shoe:'#e9e4dc',sole:'#b6ad9f'};
const G3M={skin:'#ecccb5',skinE:'#cfa58e',skinS:'#d9b39c',hair:'#241d1c',hairH:'#3f3432',hairL:'#55473f',iris:'#4b5f73',lip:'#ad6e68',lipD:'#4d2a28',brow:'#2a2221',
  coat:'#2c313c',coatE:'#1d2129',coatS:'#252a33',shirt:'#ece8e1',shirtE:'#c9c3b8',tie:'#6b1f29',pants:'#262a32',pantsS:'#1d2027',shoe:'#18171a',sole:'#2c2a2e',stub:'rgba(70,52,46,.10)'};

// ---------- голова в лоб, единица = высота головы, начало — подбородок ----------
// s: {blink, m (n|a|e|o), look:[x,y], brow (беспокойство), turn (поворот −1..1 — сдвиг черт), sad}
function g3head(c,P,s,male,lw){const tn=(s.turn||0)*.07,lk=s.look||[0,0],bl=s.blink||0;
  // шея с тенью от подбородка
  g3F(c,[[-.13,-.1],[.13,-.1],[.15,.28],[-.15,.28]],P.skinS,P.skinE,lw);
  // уши (у Макса видны)
  if(male)for(const sx of [-1,1]){g3F(c,[[sx*.35,-.52],[sx*.43,-.55],[sx*.44,-.38],[sx*.37,-.26]],P.skin,P.skinE,lw);g3L(c,[[sx*.39,-.47],[sx*.41,-.4],[sx*.38,-.33]],lw,P.skinE);}
  // лицо: взрослый овал, у Макса челюсть шире
  const F=male?g3sym([[0,-1],[.3,-.96],[.37,-.74],[.38,-.5],[.36,-.3],[.3,-.14],[.17,-.02],[0,.01]]):g3sym([[0,-1],[.3,-.95],[.36,-.74],[.36,-.5],[.33,-.3],[.25,-.13],[.13,-.02],[0,.01]]);
  g3F(c,F,P.skin,P.skinE,lw);
  c.save();g3path(c,F);c.clip();
  // мягкая тень на дальней стороне щеки и под волосами
  c.fillStyle=P.skinS;c.globalAlpha=.55;c.beginPath();c.ellipse(.42-tn*2,-.45,.12,.5,0,0,TAU);c.fill();c.globalAlpha=1;
  if(!male){c.fillStyle=P.skinS;c.globalAlpha=.7;for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*.36,-.62,.07,.42,sx*.08,0,TAU);c.fill();}c.beginPath();c.ellipse(0,-1.0,.32,.1,0,0,TAU);c.fill();c.globalAlpha=1;}
  c.fillStyle='rgba(214,132,112,.13)';for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*.2+tn,-.32,.09,.05,0,0,TAU);c.fill();}
  if(male&&P.stub){c.fillStyle=P.stub;c.beginPath();c.moveTo(-.34,-.3);c.quadraticCurveTo(0,-.06,.34,-.3);c.lineTo(.18,-.02);c.quadraticCurveTo(0,.06,-.18,-.02);c.closePath();c.fill();}
  c.restore();
  // глаза: миндаль взрослого размера, тонкое верхнее веко, складка, без бликов
  for(const sx of [-1,1]){const ex=sx*.175+tn,ey=-.48,w=.078,op=.048*(1-bl);
    if(bl>.6){g3L(c,[[ex-w,ey+.004],[ex,ey+.018],[ex+w,ey+.004]],lw*2.2,'#2c2021');continue;}
    c.beginPath();c.moveTo(ex-w,ey+.004);c.bezierCurveTo(ex-w*.5,ey-op*1.35,ex+w*.45,ey-op*1.4,ex+w,ey-.004);c.bezierCurveTo(ex+w*.4,ey+op*.95,ex-w*.45,ey+op*.95,ex-w,ey+.004);c.closePath();
    c.fillStyle='#f1ebe4';c.fill();c.save();c.clip();
    const ix=ex+lk[0]*.03,iy=ey-.006+lk[1]*.012;c.fillStyle=P.iris;c.beginPath();c.arc(ix,iy,.037,0,TAU);c.fill();
    c.fillStyle='#16100f';c.beginPath();c.arc(ix,iy,.016,0,TAU);c.fill();
    c.fillStyle='rgba(60,40,40,.22)';c.fillRect(ex-w,ey-op*1.5,2*w,op*.55);c.restore();
    g3L(c,[[ex-w*1.04,ey+.004],[ex-w*.1,ey-op*1.45-.004],[ex+w*1.04,ey-.006]],lw*2.1,'#2c2021');
    g3L(c,[[ex-w*.85,ey-op*1.15-.03],[ex,ey-op*1.4-.045],[ex+w*.8,ey-op*1.15-.034]],lw*.9,P.skinE,.8);
    g3L(c,[[ex-w*.7,ey+op*.9+.008],[ex,ey+op*1.05+.01],[ex+w*.75,ey+op*.8+.006]],lw*.9,P.skinE,.6);
    // брови: тонкие (у Макса гуще), беспокойство поднимает внутренний край
    const bi=(s.brow||0)*.03,bw=male?.016:.01,by=-.63;
    c.beginPath();c.moveTo(ex-sx*w*1.1,by-bi+.01);c.quadraticCurveTo(ex,by-.04-bi*.5,ex+sx*w*1.25,by-.004);c.lineTo(ex+sx*w*1.2,by+bw*.6);c.quadraticCurveTo(ex,by-.03+bw-bi*.5,ex-sx*w*1.1,by-bi+.01+bw*1.6);c.closePath();
    c.fillStyle=P.brow;c.fill();}
  // нос — короткая линия тенью и крыло
  g3L(c,[[.025+tn,-.42],[.045+tn,-.33],[.03+tn,-.27]],lw*1.1,P.skinE);
  g3L(c,[[-.04+tn,-.255],[0+tn,-.243],[.045+tn,-.258]],lw*1.2,P.skinE);
  // рот
  const m=s.m||'n',mx=tn*.8,my=-.155,sad=(s.sad||0)*.012;
  if(m==='n'){c.fillStyle=P.lip;c.globalAlpha=.55;c.beginPath();c.moveTo(mx-.075,my);c.quadraticCurveTo(mx,my+.035,mx+.075,my);c.quadraticCurveTo(mx,my+.012,mx-.075,my);c.fill();c.globalAlpha=1;
    g3L(c,[[mx-.08,my+sad],[mx,my-.006],[mx+.08,my+sad]],lw*1.4,P.lipD);}
  else{const op=m==='a'?.07:m==='o'?.065:.035,hw=m==='o'?.05:.075;
    c.beginPath();c.moveTo(mx-hw,my);c.quadraticCurveTo(mx,my-.018,mx+hw,my);c.quadraticCurveTo(mx,my+op*1.4,mx-hw,my);c.closePath();c.fillStyle=P.lipD;c.fill();
    c.save();c.clip();c.fillStyle='#ece6de';c.fillRect(mx-hw,my-.02,hw*2,.022);c.restore();
    c.fillStyle=P.lip;c.globalAlpha=.6;c.beginPath();c.moveTo(mx-hw*.8,my+op*1.05);c.quadraticCurveTo(mx,my+op*1.4+.022,mx+hw*.8,my+op*1.05);c.quadraticCurveTo(mx,my+op*1.3,mx-hw*.8,my+op*1.05);c.fill();c.globalAlpha=1;}
}
// волосы Юли: длинные прямые, пробор по центру. back=true — масса за спиной, иначе пряди спереди у лица
function g3hairY(c,P,s,back,lw){const sw=s.sway||0,tn=(s.turn||0)*.05;
  if(back){const B=g3sym([[0,-1.13],[.2,-1.12],[.38,-1.04],[.52,-.82],[.55,-.4],[.56,.3],[.6+sw*.03,1.2],[.32,1.3]]);g3F(c,B,P.hair,null);
    return;}
  for(const sx of [-1,1]){const S=[[sx*.01+tn,-1.1],[sx*.2,-1.1],[sx*.36,-1.03],[sx*.46,-.86],[sx*.47,-.5],[sx*.49,.2],[sx*(.56+sw*.03),1.05],[sx*.42,1.12],[sx*.38,.35],[sx*.35,-.3],[sx*.31,-.6],[sx*.15,-.86],[sx*.05+tn,-.97]];
    g3F(c,S,P.hair,P.hairH,lw);
    c.save();g3path(c,S);c.clip();// пряди штрихами двух тонов
    for(let k=0;k<16;k++){const u=k/15,x0=sx*(.03+u*.25)+tn,x1=sx*(.34+u*.16),x2=sx*(.36+u*.2+sw*.03),col=k%3===0?P.hairL:P.hairH;
      c.beginPath();c.moveTo(x0,-1.08+u*.06);c.bezierCurveTo(sx*(.3+u*.18),-1.0,x1,-.6,x1+sx*.005,-.1);c.quadraticCurveTo(x2,.6,x2+sx*.03,1.15);
      c.lineWidth=lw*(1.2+rnd(k*3.1)*2);c.strokeStyle=col;c.globalAlpha=.55;c.stroke();}
    c.restore();}
  g3L(c,[[tn-.005,-1.09],[tn+.004,-.99]],lw*1.6,'#0e0b0d');}
// волосы Макса: короткие, пробор сбоку, объём сверху
function g3hairM(c,P,lw){const S=[[-.39,-.6],[-.41,-.86],[-.3,-1.07],[-.05,-1.15],[.22,-1.12],[.38,-.98],[.41,-.72],[.38,-.6],[.34,-.8],[.2,-.9],[-.08,-.88],[-.26,-.83],[-.33,-.7]];
  g3F(c,S,P.hair,P.hairH,lw);c.save();g3path(c,S);c.clip();
  for(let k=0;k<12;k++){const u=k/11;c.beginPath();c.moveTo(-.12+u*.1,-1.13);c.quadraticCurveTo(-.3+u*.75,-1.05,-.36+u*.74,-.78);c.lineWidth=lw*(1+rnd(k*2.3)*1.6);c.strokeStyle=k%3?P.hairH:P.hairL;c.globalAlpha=.6;c.stroke();}
  c.restore();}

// ---------- тело в лоб: парка Юли / пальто Макса. До пояса (bust) или сидя целиком ----------
function g3bodyY(c,P,s,lw,sit){const br=(s.br||0)*.02,g=s.gest||0;
  if(sit)g3legs(c,P,lw,false);
  // парка: одна форма, подол до бёдер
  const C=g3sym([[0,.3],[.3,.32+br],[.66,.48+br],[.8,.75],[.84,1.6],[.86,2.55],[.8,2.75],[0,2.78]]);g3F(c,C,P.coat,P.coatE,lw);
  c.save();g3path(c,C);c.clip();c.fillStyle=P.coatS;
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*.62,.75);c.quadraticCurveTo(sx*.7,1.7,sx*.66,2.75);c.lineTo(sx*.9,2.75);c.lineTo(sx*.9,.6);c.fill();}// рукава — тенью
  g3L(c,[[.02,.6],[.03,2.75]],lw*1.6,P.coatE);// молния
  for(const sx of [-1,1])g3L(c,[[sx*.18,1.85],[sx*.5,1.83]],lw*2.6,P.coatE);// карманы
  c.restore();
  // тёмный верх в вырезе
  g3F(c,[[-.16,.3],[.16,.3],[.06,.66],[-.06,.66]],P.top,null);
  // мех капюшона вокруг шеи
  const fur=[];for(let k=0;k<=24;k++){const a=Math.PI*(.9+1.2*k/24),r=.64+(k%2?.06:0);fur.push([Math.cos(a)*r*1.05,.44+Math.sin(a)*.5]);}
  for(let k=24;k>=0;k--){const a=Math.PI*(.9+1.2*k/24);fur.push([Math.cos(a)*.27,.32+Math.sin(a)*.2]);}
  g3F(c,fur,P.fur,P.furE,lw);c.save();g3path(c,fur);c.clip();for(let k=0;k<60;k++){const a=Math.PI*(.9+1.2*k/59),r=.36+rnd(k*2.1)*.3,x=Math.cos(a)*r*1.05,y=.46+Math.sin(a)*(r*.62);g3L(c,[[x,y],[x*1.08,y-.06]],lw*1.5,k%2?P.furE:'#d3bd98',.55);}c.restore();
  // руки: у бюста — жест ладонью к груди, сидя — кисти на коленях
  if(sit){for(const sx of [-1,1])g3hand(c,P,[sx*.42,2.62],0,lw);}
  else if(g>0&&s.hand){const hx=.3-.08*g,hy=1.55-.45*g;c.save();c.globalAlpha=Math.min(1,g*3);
    g3F(c,[[.84,.9],[.9,1.6],[hx+.12,hy+.2],[hx-.02,hy+.06],[.7,1.2]],P.coatS,P.coatE,lw);g3hand(c,P,[hx,hy],-.6,lw);c.restore();}}
function g3bodyM(c,P,s,lw,sit){const br=(s.br||0)*.02;
  if(sit)g3legs(c,P,lw,true);
  const C=g3sym([[0,.3],[.32,.3+br],[.78,.46+br],[.92,.75],[.95,1.6],[.96,2.6],[.9,2.8],[0,2.82]]);g3F(c,C,P.coat,P.coatE,lw);
  // рубашка и галстук в вырезе пальто
  g3F(c,[[-.2,.28],[.2,.28],[.24,.5],[0,1.25],[-.24,.5]],P.shirt,P.shirtE,lw);
  g3F(c,[[-.045,.36],[.045,.36],[.06,.46],[.08,1.05],[0,1.15],[-.08,1.05],[-.06,.46]],P.tie,null);
  c.save();g3path(c,C);c.clip();c.fillStyle=P.coatS;
  for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*.7,.8);c.quadraticCurveTo(sx*.78,1.7,sx*.74,2.8);c.lineTo(sx*1,2.8);c.lineTo(sx*1,.6);c.fill();}
  c.restore();
  // лацканы пальто
  for(const sx of [-1,1])g3F(c,[[sx*.2,.27],[sx*.42,.38],[sx*.36,.7],[sx*.1,1.3],[sx*.24,.55]],P.coatS,P.coatE,lw);
  g3L(c,[[.02,1.3],[.02,2.8]],lw*1.4,P.coatE);
  if(sit)for(const sx of [-1,1])g3hand(c,P,[sx*.45,2.64],0,lw);}
// ноги сидя в лоб: бёдра к камере (укорочены), голени вниз, обувь
function g3legs(c,P,lw,male){const W=male?.24:.21;
  for(const sx of [-1,1]){const x=sx*(male?.3:.26);
    g3F(c,[[x-W,2.55],[x+W,2.55],[x+W*1.02,2.98],[x-W*1.02,2.98]],male?P.pants:P.jean,male?P.pantsS:P.jeanS,lw);// бедро к нам
    g3F(c,[[x-W*.82,2.92],[x+W*.82,2.92],[x+W*.7,4.05],[x-W*.7,4.05]],male?P.pantsS:P.jeanS,male?P.pantsS:P.jeanS,lw);// голень
    g3F(c,[[x-W*.85,4.0],[x+W*.85,4.0],[x+W*.95,4.22],[x-W*.95,4.22]],P.shoe,male?P.sole:P.sole,lw);}}
// кисть: ладонь и пальцы одной формой + отдельный большой палец (мелко — читается)
function g3hand(c,P,[x,y],rot,lw){c.save();c.translate(x,y);c.rotate(rot);
  g3F(c,[[-.09,-.05],[.09,-.05],[.1,.08],[.07,.17],[-.07,.17],[-.1,.08]],P.skin,P.skinE,lw);
  for(const fx of [-.04,0,.04])g3L(c,[[fx,.11],[fx,.165]],lw*.8,P.skinE);
  g3F(c,[[.08,.0],[.14,.04],[.15,.1],[.1,.1]],P.skin,P.skinE,lw);c.restore();}

// ---------- фигура в слой с текстурой бумаги ----------
// who: 'y'|'m'; sit — сидя целиком, иначе бюст. x,cy — подбородок в пикселях, h — высота головы в пикселях
function g3fig(who,x,cy,h,s,sit){const c=G3.fg.getContext('2d'),P=who==='y'?G3Y:G3M,lw=1.6/h,male=who==='m';
  c.save();c.translate(x,cy);c.rotate(s.tilt||0);c.scale(h,h);
  if(!male)g3hairY(c,P,s,true,lw);
  c.save();c.translate(0,(s.br||0)*.01);male?g3bodyM(c,P,s,lw,sit):g3bodyY(c,P,s,lw,sit);c.restore();
  c.save();c.translate((s.turn||0)*.02,(s.nod||0)*.04);c.rotate(s.htilt||0);
  g3head(c,P,s,male,lw);
  if(male)g3hairM(c,P,lw);else g3hairY(c,P,s,false,lw);
  c.restore();c.restore();}
function g3layer(c,glow){// зерно бумаги по уже нарисованным фигурам + тёплый контровой ореол, потом в кадр
  const f=G3.fg,fc=f.getContext('2d'),m=G3.m,mc=m.getContext('2d');
  mc.setTransform(1,0,0,1,0,0);mc.globalCompositeOperation='source-over';mc.clearRect(0,0,1080,1920);
  mc.fillStyle=mc.createPattern(G3.tex,'repeat');mc.fillRect(0,0,1080,1920);
  mc.globalCompositeOperation='destination-in';mc.drawImage(f,0,0);
  fc.save();fc.setTransform(1,0,0,1,0,0);fc.globalCompositeOperation='multiply';fc.drawImage(m,0,0);
  // свет: тёплый слева (окна вагона), холодный сверху справа (фонарь)
  fc.globalCompositeOperation='source-atop';fc.fillStyle=lg(fc,0,0,1080,0,[[0,'rgba(255,170,90,.16)'],[.5,'rgba(255,170,90,0)'],[1,'rgba(120,150,220,.1)']]);fc.fillRect(0,0,1080,1920);fc.restore();
  c.save();if(glow){c.shadowColor=glow;c.shadowBlur=28;}c.drawImage(f,0,0);c.restore();
  fc.setTransform(1,0,0,1,0,0);fc.clearRect(0,0,1080,1920);}

// ---------- пост: свечение, тепло, виньетка, зерно и расслоение цвета (как у 3 гота) ----------
function g3postRow(c,i){// сдвиг каналов читаем из копии строки
  const sm=G3.sm,sc=sm.getContext('2d');sc.filter='blur(5px)';sc.clearRect(0,0,270,480);sc.drawImage(c.canvas,0,0,270,480);sc.filter='none';
  c.save();c.globalCompositeOperation='screen';c.globalAlpha=.45;c.drawImage(sm,0,0,1080,1920);
  c.globalCompositeOperation='soft-light';c.globalAlpha=1;c.fillStyle='rgba(255,196,120,.38)';c.fillRect(0,0,1080,1920);
  c.globalCompositeOperation='source-over';c.fillStyle=rg(c,540,960,320,540,960,1180,[[0,'rgba(0,0,0,0)'],[.68,'rgba(0,0,0,.3)'],[1,'rgba(0,0,0,.9)']]);c.fillRect(0,0,1080,1920);c.restore();
  const id=c.getImageData(0,0,1080,1920),d=id.data,W=1080,row=new Uint8ClampedArray(W*4),seed=(i%97)*13.7;
  for(let y=0;y<1920;y++){const r0=y*W*4;row.set(d.subarray(r0,r0+W*4));
    for(let x=0;x<W;x++){const o=r0+x*4,e=(x-540)/540,sh=2+((e*e*6)|0),g=(rnd(x*.37+y*1.91+seed)-.5)*20;
      d[o]=row[Math.min(W-1,x+sh)*4]+g;d[o+1]=row[x*4+1]+g;d[o+2]=row[Math.max(0,x-sh)*4+2]+g;}}
  c.putImageData(id,0,0);}

// ---------- кадр А: от глаз Макса, Юля крупно ----------
function g3A(c,t){const bc=G3.bg.getContext('2d');reset(bc);
  const C=cam([.55+.02*Math.sin(t*.7),1.18,2.6],[-.2,1.5,-1.6],1050,540,900);platform(bc,C,t,{lamps:[-4.5,2.2,8]});steam(bc,C,t);
  c.save();c.filter='blur(16px)';c.drawImage(G3.bg,-40,-60,1160,2040);c.restore();
  // боке от окон и фонарей поверх размытия
  c.save();c.globalCompositeOperation='lighter';
  for(let k=0;k<22;k++){const x=rnd(k*2.3)*1080,y=560+rnd(k*4.1)*620,r=36+rnd(k*6.7)*60,warm=rnd(k*9.1)<.72,a=.05+.07*rnd(k*3.9)*(.8+.2*Math.sin(t*1.3+k));
    c.fillStyle=rg(c,x,y,r*.75,x,y,r,[[0,`rgba(${warm?'255,190,120':'160,190,255'},${a})`],[1,'rgba(0,0,0,0)']]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();
  // Юля: говорит с тобой
  const u=Math.min(1,t/3.1),z=1+.07*u*u*(3-2*u),sx=6*Math.sin(t*1.7)+3*Math.sin(t*4.1),sy=4*Math.sin(t*2.3+1);
  const h=500*z,cx=540+sx,cy=1210+sy-60*(z-1)*4;
  const g=t>1.2&&t<2.6?Math.sin(Math.PI*Math.min(1,(t-1.2)/1.4))**.5:0;
  const lookDown=t<.35?1-t/.35:(t>2.55&&t<2.95?Math.sin(Math.PI*(t-2.55)/.4):0);
  g3fig('y',cx,cy,h,{blink:blinkAt(t,.5),m:mouthAt(t,.45,2.45)||'n',look:[.1-.4*lookDown,lookDown*.8],brow:t>.9&&t<2.2?1:.3,
    htilt:.045*Math.sin(t*.9)-.03*g,nod:t>1.5&&t<1.8?Math.sin(Math.PI*(t-1.5)/.3):0,sway:Math.sin(t*1.1),br:Math.sin(t*2*Math.PI/3.2),gest:g,sad:t>2.5?1:0,turn:-.15*lookDown});
  g3layer(c,'rgba(255,160,80,.3)');
  snow(c,cam([0,1.4,2.6],[0,1.4,-2],1000,540,900),t,{x0:-2.2,w:4.4,z0:-1.6,d:3.8,n:140});
  // передний план: край сумки Макса, сильно размыт
  c.save();c.filter='blur(14px)';c.fillStyle='#120e0c';c.beginPath();c.moveTo(-60,1960);c.lineTo(-60,1700);c.quadraticCurveTo(170,1640,430,1720);c.lineTo(470,1960);c.closePath();c.fill();
  c.strokeStyle='#3d2c21';c.lineWidth=34;c.beginPath();c.moveTo(400,1960);c.quadraticCurveTo(350,1780,270,1640);c.stroke();c.restore();}

// плоская декорация вокзала в лоб (общий план) — в G3.bg
function g3station(t){const bc=G3.bg.getContext('2d');reset(bc);
  bc.fillStyle='#0a0d14';bc.fillRect(0,0,1080,1920);// навес
  for(let x=-40;x<1120;x+=180){bc.fillStyle='rgba(205,220,255,.6)';bc.fillRect(x,430,110,10);}
  bc.fillStyle='#1d2633';bc.fillRect(0,560,1080,700);bc.fillStyle='#141b25';bc.fillRect(0,540,1080,30);// борт вагона
  bc.fillStyle='#7a2a2e';bc.fillRect(0,1010,1080,22);bc.fillStyle='#c9b68a';bc.fillRect(0,1036,1080,7);
  for(let k=0;k<4;k++){const x=40+k*270,fl=.88+.12*Math.sin(t*1.3+k*2);// окна
    bc.fillStyle='#0c1018';bc.fillRect(x-8,672,212,232);bc.fillStyle=lg(bc,0,680,0,896,[[0,`rgba(255,216,150,${fl})`],[1,`rgba(212,136,70,${fl})`]]);bc.fillRect(x,680,196,216);
    bc.fillStyle='rgba(70,40,30,.55)';if(k!==2){bc.beginPath();bc.ellipse(x+60,800,22,26,0,0,TAU);bc.fill();bc.fillRect(x+30,822,60,80);}
    if(k===1||k===3){bc.beginPath();bc.ellipse(x+150,790,20,24,0,0,TAU);bc.fill();bc.fillRect(x+122,810,56,90);}
    bc.fillStyle='#1a1410';bc.fillRect(x+96,680,4,216);}
  txt(bc,'07',985,1110,{font:'800 54px Rub',fill:'#c9b68a'});
  bc.fillStyle='#05060a';bc.fillRect(0,1255,1080,70);// низ вагона и колёса
  bc.fillStyle=lg(bc,0,1320,0,1920,[[0,'#232832'],[1,'#151920']]);bc.fillRect(0,1320,1080,600);// перрон
  bc.fillStyle='#c9ccd2';bc.fillRect(0,1320,1080,8);bc.fillStyle='#a88a2c';bc.fillRect(0,1345,1080,16);
  bc.save();bc.globalCompositeOperation='lighter';for(let k=0;k<4;k++){const x=40+k*270;bc.fillStyle=lg(bc,0,1365,0,1700,[[0,'rgba(255,180,110,.14)'],[1,'rgba(255,180,110,0)']]);bc.fillRect(x,1365,196,335);}bc.restore();
  // фонарь слева
  bc.fillStyle='#11151d';bc.fillRect(128,420,14,960);bc.fillStyle='#d9e6ff';bc.fillRect(96,410,78,16);
  bc.save();bc.globalCompositeOperation='lighter';spot(bc,135,420,260,'rgba(150,185,255,.3)');bc.translate(135,1380);bc.scale(1,.25);spot(bc,0,0,320,'rgba(130,165,235,.22)');bc.restore();
}
// ---------- кадр Б: диорама — плоская декорация вокзала в лоб, оба сидят на скамейке ----------
function g3B(c,t){const u=Math.min(1,Math.max(0,(t-3.1)/1.9)),z=1.06-.05*u;
  c.save();c.translate(540,1150);c.scale(z,z);c.translate(-540,-1150);
  g3station(t);
  c.save();c.filter='blur(3px)';c.drawImage(G3.bg,0,0);c.restore();
  // скамейка: спинка из реек за людьми
  const h=132,seatY=1540;
  for(const y of [seatY-1.08*h,seatY-.7*h,seatY-.32*h]){c.fillStyle='#5f4a3a';c.fillRect(190,y,700,36);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(190,y+30,700,6);}
  c.fillStyle='#15171c';c.fillRect(210,seatY-1.1*h,20,2.82*h);c.fillRect(850,seatY-1.1*h,20,2.82*h);
  c.fillStyle='#6a523f';c.fillRect(176,seatY+.42*h,728,30);c.fillStyle='rgba(0,0,0,.3)';c.fillRect(176,seatY+.42*h+28,728,7);
  // оба сидят: Макс слева смотрит на Юлю, Юля говорит ему
  const mx=380,yx=720,cyM=seatY-2.5*h,cyY=seatY-2.5*h+8;
  const mt=t-3.1;
  g3fig('m',mx,cyM,h,{blink:blinkAt(t,1.4),m:mt>1.5&&mt<1.85?mouthAt(mt,1.5,1.85):'n',look:[.85,0],turn:.4,br:Math.sin(t*2*Math.PI/3.4),nod:mt>1.15&&mt<1.45?Math.sin(Math.PI*(mt-1.15)/.3):0},true);
  g3fig('y',yx,cyY,h,{blink:blinkAt(t,.2),m:mouthAt(mt,.15,1.2)||'n',look:[-.85,0],turn:-.35,htilt:-.04,br:Math.sin(t*2*Math.PI/3.1+1),sway:Math.sin(t*1.1),brow:.8},true);
  g3layer(c,'rgba(255,160,80,.25)');
  // сиденье поверх бёдер, тень на полу
  c.save();c.translate(540,seatY+1.72*h+12);c.scale(1,.12);spot(c,0,0,420,'rgba(0,0,0,.45)');c.restore();
  // пар и снег
  c.save();c.globalCompositeOperation='lighter';for(let k=0;k<10;k++){const ph=(t*.12+rnd(k*3.3))%1,x=rnd(k*1.9)*1080+ph*40,y=1290-ph*260;spot(c,x,y,60+ph*130,`rgba(200,205,220,${.08*Math.sin(Math.PI*ph)})`);}c.restore();
  for(let k=0;k<170;k++){const sp=40+rnd(k*1.3)*50,y=(t*sp+rnd(k*2.7)*1920)%1920,x=(rnd(k*5.1)*1080+14*Math.sin(t*.9+k))%1080,r=1.5+rnd(k*7.7)*3.5;
    c.globalAlpha=.35+.4*rnd(k*3.3);c.fillStyle='#eaf0ff';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.globalAlpha=1;
  c.restore();}

// ---------- сборка: А → рывок со смазом → Б ----------
function v2g(c,i){g3init();const t=i/30,T0=3.1,T1=3.45;
  if(t<T0)g3A(c,t);
  else if(t>=T1)g3B(c,t);
  else{const k=(t-T0)/(T1-T0),e=k*k*(3-2*k),a=G3.A.getContext('2d'),b=G3.B.getContext('2d');
    reset(a);reset(b);g3A(a,t);g3B(b,t);
    c.fillStyle='#000';c.fillRect(0,0,1080,1920);
    const sp=Math.sin(Math.PI*k)*90;
    for(let j=0;j<7;j++){const o=(j-3)/3*sp;c.globalAlpha=1/7;c.drawImage(G3.A,-e*1180+o,0);c.drawImage(G3.B,(1-e)*1180+o,0);}c.globalAlpha=1;}
  g3postRow(c,i);
  label(c,'ВАРИАНТ 2 · как «3 гота», от глаз Макса','крупно в лоб, плоско с текстурой, фон в боке · потом диорама');}
