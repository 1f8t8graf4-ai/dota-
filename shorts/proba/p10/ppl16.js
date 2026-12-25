"use strict";
/* ppl16 — лица людей главы 01 заново, проще, «как у Династии» (06.12; Андрей: «почему челы такие уроды»; лица из Gemini — нет).
   Было (gHeadN, gv11.js): лицо пополам — жёсткая тень по переносице, одна голова-«яйцо» на всех, морщины линиями, глаза низко и мелко.
   Стало — по ролику dynastixxx («васян», 7708929064186285319):
   — кожа ровным цветом; тень — мягким полумесяцем по дальнему краю лица (форма минус она же, сдвинутая к свету, 4 слоя),
     поверх — узкое цветное свечение света сцены и тонкая кромка; на шее — та же тень и тень от челюсти;
   — черты по пропорциям взрослого: глаза на середине головы, нос и рот выше (подбородок больше), челюсть с углом;
   — верхнее веко — толстая тёмная линия, радужка с бликом, мешки под глазами мягким пятном; нос — короткий крючок со стороны тени;
     рот — короткая толстая черта, нижняя губа светлой линией;
   — у каждого свой череп и причёска с объёмом, бликом и прядями: шеф — грузный (щёки, второй подбородок), седые волосы назад
     с залысинами (не «лысый дед» — разбор v11); Гарридо — кудри, круглые очки, усы и бородка; помощница — каре с косой чёлкой;
     Миша — лысый, щетина; Вадим — светлый пробор с зачёсом вбок. Тень от волос на лбу.
   Живое не трогается: моргание (open), взгляд (look), поворот (dx), речь (talk → c2mouth), кивок, наклон — те же параметры, что у ch01v2.
   Подключается после ch01v2 (и ch01v3). P16.on=0 — старый вид (для сравнения). Лист «было/стало» — p16t.js. */

const P16={on:1,hands:0,old:{c2person,c2misha,c2vadim,gHand,gFist}}; // hands:1 — кисти-«варежки» (в сцене шефа жест ладонью читается хуже — пока старые)
// 06.12, вечер — Андрей: «лица… будто раньше лучше было» → по умолчанию старые (nightB, приняты 28.11); новые — QX='&p16=1'
P16.on=(typeof Q!=='undefined'&&Q.get('p16')==='1')?1:0;
// черепа: подбородок ≈ 0, макушка ≈ −26
const p16H={
  boss:['M',-4.4,.8,'L',4.4,.8,'C',7.8,.6,10.2,-1.4,11.1,-4.4,'C',11.7,-6.6,11.7,-9.6,11.4,-12.4,'C',11.2,-15,10.9,-17.6,10.2,-19.8,'C',9,-23.8,5,-26.1,0,-26.1,'C',-5,-26.1,-9,-23.8,-10.2,-19.8,'C',-10.9,-17.6,-11.2,-15,-11.4,-12.4,'C',-11.7,-9.6,-11.7,-6.6,-11.1,-4.4,'C',-10.2,-1.4,-7.8,.6,-4.4,.8,'Z'],
  man:['M',-3.6,.1,'L',3.6,.1,'C',5.7,-.1,7.4,-1.5,8.4,-3.5,'C',9,-4.8,9.3,-6.8,9.55,-9.2,'C',9.8,-11.4,9.9,-13.2,9.85,-15.2,'C',9.8,-17.4,9.5,-19.2,9,-20.6,'C',7.8,-24.2,4.5,-25.9,0,-25.9,'C',-4.5,-25.9,-7.8,-24.2,-9,-20.6,'C',-9.5,-19.2,-9.8,-17.4,-9.85,-15.2,'C',-9.9,-13.2,-9.8,-11.4,-9.55,-9.2,'C',-9.3,-6.8,-9,-4.8,-8.4,-3.5,'C',-7.4,-1.5,-5.7,-.1,-3.6,.1,'Z'],
  woman:['M',-2.2,0,'L',2.2,0,'C',4.4,-.4,6.5,-2.5,7.7,-5,'C',8.7,-7.2,9.2,-9.8,9.3,-12.4,'C',9.4,-15,9.2,-17.4,8.7,-19.5,'C',7.7,-23.3,4.4,-25.4,0,-25.4,'C',-4.4,-25.4,-7.7,-23.3,-8.7,-19.5,'C',-9.2,-17.4,-9.4,-15,-9.3,-12.4,'C',-9.2,-9.8,-8.7,-7.2,-7.7,-5,'C',-6.5,-2.5,-4.4,-.4,-2.2,0,'Z'],
  misha:['M',-3.9,.1,'L',3.9,.1,'C',6.1,-.1,7.8,-1.5,8.8,-3.6,'C',9.5,-5,9.9,-7,10.2,-9.6,'C',10.5,-12,10.6,-14.6,10.5,-17,'C',10.4,-19.2,10.1,-21,9.5,-22.6,'C',8.3,-25.8,4.9,-27.4,0,-27.4,'C',-4.9,-27.4,-8.3,-25.8,-9.5,-22.6,'C',-10.1,-21,-10.4,-19.2,-10.5,-17,'C',-10.6,-14.6,-10.5,-12,-10.2,-9.6,'C',-9.9,-7,-9.5,-5,-8.8,-3.6,'C',-7.8,-1.5,-6.1,-.1,-3.9,.1,'Z']};
// кто есть кто: ear — где ухо у края головы (0 — ушей не видно), nb — низ носа, my — рот, mw — полширины рта
const P16W={
  boss:{head:'boss',ear:11,eyeY:-12.1,eyeX:4.2,eyeW:1.85,browY:-15.2,brow:'#c6c8ce',browT:1.25,bags:.9,age:1,iris:'#4a5560',nb:-7.3,my:-4.7,mw:3,nose:1.12,fat:1,sh:1.12,lid:.35},
  garrido:{head:'man',ear:9.4,eyeY:-12.4,eyeX:3.9,eyeW:1.85,browY:-15.5,brow:'#2b211d',browT:1.05,bags:.45,age:.55,iris:'#3a2a22',nb:-7.4,my:-4.9,mw:2.6,beard:1,glasses:1,lid:.15},
  helper:{head:'woman',ear:0,eyeY:-12.5,eyeX:3.75,eyeW:1.95,browY:-15.6,brow:'#3a2a26',browT:.72,bags:.15,age:.1,iris:'#3b2c27',nb:-7.5,my:-4.6,mw:2.2,lash:1,lips:'#a9545c'},
  misha:{head:'misha',ear:10.1,eyeY:-12.6,eyeX:4.1,eyeW:1.8,browY:-15.6,brow:'#3a2c28',browT:1.15,bags:.65,age:.6,iris:'#5a7a92',nb:-7.6,my:-5,mw:2.8,stub:1,nose:1.05,lid:.5},
  vadim:{head:'man',ear:9.4,eyeY:-12.5,eyeX:3.9,eyeW:1.9,browY:-15.6,brow:'#8f7350',browT:.85,bags:.3,age:.25,iris:'#3d5262',nb:-7.5,my:-4.9,mw:2.6,lid:.3}};

// мягкая тень по форме: форма минус она же, сдвинутая к свету (влево); 4 слоя — мягкий край по контуру
function p16shade(c,shape,d,col,a=1){[[1.3,.16],[1,.2],[.74,.24],[.5,.28]].forEach(([f,al])=>{c.beginPath();gPath(c,shape);gPath(c,shape,-d*f,0);c.fillStyle=rgba(col,al*a);c.fill('evenodd');});}
// несколько фигур одним силуэтом: сначала толстый контур у всех, потом заливка у всех — внутренние швы закрыты
function p16union(c,S,fs,fill,w=.8){c.lineWidth=2*w*S.lw/S.s;c.strokeStyle=S.ol;c.lineJoin='round';c.lineCap='round';fs.forEach(f=>{c.beginPath();f();c.stroke();});c.fillStyle=fill;fs.forEach(f=>{c.beginPath();f();c.fill();});}
const p16clamp=(v,a,b)=>Math.max(a,Math.min(b,v));

/* ---------- волосы ---------- */
const P16HAIR={
  // шеф: седые, зачёсаны назад, залысины буквой М, у висков до ушей
  boss:{front:['M',0,-22.4,'C',2,-22.3,3.6,-22.9,5.2,-23.7,'C',6.8,-24.3,8.6,-22.6,9.6,-20.2,'C',10.3,-18.4,10.8,-16.4,11.2,-14.4,'C',11.7,-15.8,11.9,-18.2,11.6,-20.6,'C',11,-24.8,6.4,-27.3,0,-27.3,'C',-6.4,-27.3,-11,-24.8,-11.6,-20.6,'C',-11.9,-18.2,-11.7,-15.8,-11.2,-14.4,'C',-10.8,-16.4,-10.3,-18.4,-9.6,-20.2,'C',-8.6,-22.6,-6.8,-24.3,-5.2,-23.7,'C',-3.6,-22.9,-2,-22.3,0,-22.4,'Z'],cast:[0,.9]},
  // помощница: каре до подбородка, пробор справа, чёлка косо влево, пряди закрывают края щёк
  helper:{back:['M',0,-28.4,'C',6.6,-28.4,11.4,-24.6,11.4,-17.4,'C',11.4,-12.6,11.2,-7.4,10.9,-4.2,'C',10.8,-2.6,10,-1.6,8.6,-1.5,'C',7.6,-1.4,6.9,-2,6.6,-2.6,'L',-6.6,-2.6,'C',-6.9,-2,-7.6,-1.4,-8.6,-1.5,'C',-10,-1.6,-10.8,-2.6,-10.9,-4.2,'C',-11.2,-7.4,-11.4,-12.6,-11.4,-17.4,'C',-11.4,-24.6,-6.6,-28.4,0,-28.4,'Z'],
    front:['M',-8.7,-1.5,'C',-10,-1.6,-10.8,-2.6,-10.9,-4.2,'C',-11.2,-7.4,-11.4,-12.6,-11.4,-17.4,'C',-11.4,-24.6,-6.6,-28.4,0,-28.4,'C',6.6,-28.4,11.4,-24.6,11.4,-17.4,'C',11.4,-12.6,11.2,-7.4,10.9,-4.2,'C',10.8,-2.6,10,-1.6,8.7,-1.5,
      'C',8.2,-2.6,8.3,-5.4,8.4,-8.2,'C',8.5,-11.6,8.9,-14.6,9.2,-16.6,'C',8.6,-19.8,6.4,-22.6,2.8,-23.3,'C',1,-21.2,-3.2,-18.9,-6.6,-18.1,'C',-8,-17.8,-8.9,-17.2,-9.3,-16.4,'C',-8.9,-14.2,-8.5,-11.2,-8.4,-8.2,'C',-8.3,-5.4,-8.2,-2.6,-8.7,-1.5,'Z'],cast:[.3,.95]},
  // Вадим: светлый, пробор слева, зачёс вправо с объёмом
  vadim:{front:['M',-9.9,-14.6,'C',-10.6,-16.4,-11,-18.8,-10.8,-21,'C',-10.5,-24.4,-8.4,-27,-4.6,-28.1,'C',-4,-28.2,-3.5,-28,-3.2,-27.6,'C',-1.4,-29,3.6,-29.6,7,-28.6,'C',9.2,-27.8,10.7,-25.8,11.1,-23.2,'C',11.4,-20.8,11.1,-18.4,10.6,-16.4,'L',10.2,-14.1,'L',9.5,-15.8,'L',9.1,-15,'C',9,-16.8,8.8,-18.6,8.4,-20,'C',7.4,-21.2,6.2,-21.6,5,-21.3,'C',3.6,-20.6,2.2,-21.4,.6,-22.1,'C',-1.6,-21.9,-4.4,-21.3,-6.4,-20.2,'L',-7.2,-18.6,'L',-7.7,-19.6,'L',-8.6,-17.8,'L',-9,-18.8,'C',-9.4,-17.6,-9.7,-16.2,-9.9,-14.6,'Z'],cast:[.3,.9]},
  // Гарридо: кудри (шапка + завитки по краю)
  garrido:{front:['M',-10,-15,'C',-10.6,-21.6,-6.8,-27.2,0,-27.4,'C',6.8,-27.2,10.6,-21.6,10,-15,'C',9.4,-17.6,8.6,-19.2,7.4,-20.1,'C',4.6,-21.7,-4.6,-21.7,-7.4,-20.1,'C',-8.6,-19.2,-9.4,-17.6,-10,-15,'Z'],cast:[0,1.5]}};
// завитки Гарридо: сзади по краю головы и по линии волос спереди
const P16CURL=(()=>{const r=rng(17),back=[],front=[];
  for(let i=0;i<24;i++){const a=Math.PI*(1.0+i/23),R=10+r()*.7;back.push([Math.cos(a)*R,-14.2+Math.sin(a)*11.9,2.1+r()*.8]);}
  for(let i=0;i<11;i++){const u=i/10,x=-9.4+18.8*u,y=-16.2-5.1*Math.sin(Math.PI*u)+(r()-.5)*.5;front.push([x,y,1.45+r()*.35]);}
  for(let i=0;i<14;i++){const u=(i+.5)/14,x=-8+16*u+(r()-.5)*1.2,y=-25.6+Math.abs(x)*.28+r()*2.2;front.push([x,y,1.3+r()*.4]);}
  return {back,front};})();

function p16hairBack(c,S,who){
  if(who==='helper'){const hb=P16HAIR.helper.back;gP(c,hb);gInk(c,S,'#2a1d1d',.8);gIn(c,hb,()=>{c.fillStyle='#160f0f';c.fillRect(3.6,-30,10,32);});}
  if(who==='garrido'){const B=P16CURL.back;p16union(c,S,B.map(([x,y,R])=>()=>c.arc(x,y,R,0,TAU)),'#2a201c');
    B.forEach(([x,y,R])=>{if(x>4){c.fillStyle='rgba(10,6,5,.35)';c.beginPath();c.arc(x,y,R*.9,0,TAU);c.fill();}});}}
function p16hairFront(c,S,who,F){const Hd=P16HAIR[who];if(!Hd)return;
  if(who==='boss'){const hb=Hd.front;gP(c,hb);c.fillStyle='#b9bcc3';c.fill();
    gIn(c,hb,()=>{p16shade(c,hb,3,'#6c7079',1.1);
      // пряди назад: от линии волос к макушке, веером
      [[-4.4,-23.3],[-2.4,-22.6],[-.4,-22.4],[1.6,-22.5],[3.6,-23],[5.6,-23.9],[-6.6,-23.6]].forEach(([x,y])=>gLine(c,S,['M',x,y,'C',x*1.06,y-1.7,x*1.22,y-3,x*1.4,-27.2],.36,'rgba(112,116,125,.8)'));
      [[-9.6,-17.4],[9.6,-17.4]].forEach(([x,y])=>gLine(c,S,['M',x,y,'C',x*1.02,y-2,x*.94,y-4,x*.8,y-6.2],.34,'rgba(112,116,125,.7)'));
      c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.ellipse(-3.6,-25.6,3.8,.85,-.1,0,TAU);c.fill();});
    gP(c,hb);c.lineWidth=.75*S.lw/S.s;c.strokeStyle='#3c4048';c.lineJoin='round';c.stroke();
    [-3.6,-1.4,.8,3,-5.6,5.2].forEach((x,i)=>{const y=-22.4-Math.abs(x)*.12-(Math.abs(x)>5?.8:0);gLine(c,S,['M',x,y+.05,'L',x*1.04-.15*Math.sign(x||1),y-1.1],.42,'rgba(70,74,82,.75)');});}
  if(who==='helper'){const fr=Hd.front;
    // кончики чёлки — косые прядки по нижнему краю
    const wisp=(x,y)=>()=>{c.moveTo(x+.5,y-.55);c.lineTo(x-.55,y);c.lineTo(x-.62,y+1.05);c.closePath();};
    p16union(c,S,[()=>gPath(c,fr),wisp(.6,-21.2),wisp(-3.2,-19.3),wisp(-6.6,-18.2)],'#2c1f1f');
    gIn(c,fr,()=>{p16shade(c,fr,3.2,'#0f0909',1);
      c.lineCap='round';[['M',2.4,-27.8,'C',.6,-25,-3,-22.4,-7.4,-20.6],['M',4.6,-27.4,'C',3,-24.4,.4,-21.8,-2.6,-20.2],['M',6.2,-26.8,'C',8.8,-24.4,10.2,-20,10.2,-12],['M',-6.2,-26.2,'C',-9.4,-22.8,-10.4,-17,-10.1,-6]]
        .forEach(p=>gLine(c,S,p,.34,'rgba(120,88,86,.65)'));
      c.strokeStyle='rgba(255,226,226,.24)';c.lineWidth=.9*S.lw/S.s;c.beginPath();c.moveTo(-8.4,-23.2);c.bezierCurveTo(-6.2,-26.2,-2.6,-27.3,.8,-27);c.stroke();});
    gLine(c,S,['M',2.9,-28.3,'C',2.9,-26.6,2.85,-24.8,2.8,-23.3],.4,'rgba(10,6,6,.85)');}
  if(who==='vadim'){const hp=Hd.front;gP(c,hp);c.fillStyle='#bd9a5e';c.fill();
    gIn(c,hp,()=>{p16shade(c,hp,3,'#6e5530',1.15);
      c.fillStyle=LG(c,0,-23,0,-20,[[0,'rgba(90,68,36,0)'],[1,'rgba(90,68,36,.35)']]);c.fillRect(-12,-23,24,4);
      c.lineCap='round';[['M',-2.6,-27.5,'C',1.4,-28.4,6.2,-27.2,9,-24.2,.95,'rgba(236,212,160,.75)'],['M',-2.4,-26.2,'C',1.6,-26.8,6,-25.6,8.4,-22.6,.5,'rgba(236,212,160,.5)'],
        ['M',-2.2,-24.8,'C',1.8,-25,5.4,-24,7.6,-21.6,.34,'rgba(120,92,52,.7)'],['M',-1.8,-23.4,'C',1.6,-23.4,4,-22.8,5.6,-21.6,.34,'rgba(120,92,52,.6)'],['M',-5.6,-26.6,'C',-7.8,-25,-9.4,-22.2,-9.8,-18.4,.34,'rgba(120,92,52,.7)']]
        .forEach(q=>gLine(c,S,q.slice(0,9),q[9],q[10]));});
    gP(c,hp);c.lineWidth=.8*S.lw/S.s;c.strokeStyle='#3a2c18';c.lineJoin='round';c.stroke();
    gLine(c,S,['M',-3.5,-27.9,'C',-3.2,-26.4,-3,-24.6,-3,-22.4],.42,'rgba(80,58,28,.85)');}
  if(who==='garrido'){const Fr=P16CURL.front,cap=Hd.front;
    p16union(c,S,[()=>gPath(c,cap),...Fr.map(([x,y,R])=>()=>c.arc(x,y,R,0,TAU))],'#2c231f');
    c.save();c.beginPath();gPath(c,cap);Fr.forEach(([x,y,R])=>{c.moveTo(x+R,y);c.arc(x,y,R,0,TAU);});c.clip();
    c.fillStyle=LG(c,3,0,11,0,[[0,'rgba(8,5,4,0)'],[1,'rgba(8,5,4,.5)']]);c.fillRect(0,-31,13,18);c.restore();
    c.lineCap='round';c.lineWidth=.42*S.lw/S.s;c.strokeStyle='rgba(118,96,84,.75)';
    [...P16CURL.back.filter(([x,y])=>y<-22),...Fr].forEach(([x,y,R])=>{c.beginPath();c.arc(x,y,R*.6,Math.PI*1.08,Math.PI*1.62);c.stroke();});}}

/* ---------- лицо ---------- */
function p16head(c,S,P,who){const Wd=P16W[who],F=P.F,sk=F.sk,ss=F.ss,sd=F.sd,dx=P.dx||0,head=p16H[Wd.head],Hd=P16HAIR[who];
  p16hairBack(c,S,who);
  // уши: ближнее в свете, дальнее в тени
  if(Wd.ear){const e=Wd.ear,ear=['M',-e,-16,'C',-e-2.6,-17.2,-e-3,-12.2,-e-2,-10,'C',-e-1.4,-8.5,-e-.5,-8.2,-e+.2,-8.8,'Z'],ein=['M',-e-.8,-14.6,'C',-e-1.7,-14.4,-e-1.8,-12,-e-1.1,-11.2];
    gP(c,ear);gInk(c,S,sk,.75);gLine(c,S,ein,.45,rgba(ss,.9));gP(c,gMir(ear));gInk(c,S,ss,.75);gLine(c,S,gMir(ein),.45,rgba(sd,.9));}
  // шеф грузный: второй подбородок
  if(Wd.fat){const fold=['M',-4.9,.1,'C',-3.4,2.9,3.4,2.9,4.9,.1,'Z'];gP(c,fold);c.fillStyle=sk;c.fill();gIn(c,fold,()=>{c.fillStyle=rgba(ss,.5);c.fillRect(1.2,-1,5,5);c.fillStyle=rgba(sd,.25);c.fillRect(-6,1.3,12,2);});
    gLine(c,S,['M',-4.4,1.1,'C',-2.8,2.6,2.8,2.6,4.4,1.1],.6);}
  gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    // тень полумесяцем по дальнему краю; поворот головы к тени — тень уже
    p16shade(c,head,p16clamp(3-.45*dx,1.6,4.2)*(Wd.sh||1),ss,1.08);
    // цветное свечение света сцены по краю тени
    [[1,.1],[.55,.16]].forEach(([f,al])=>{c.beginPath();gPath(c,head);gPath(c,head,-1.5*f,0);c.fillStyle=rgba(F.rim,al);c.fill('evenodd');});
    // тень от волос на лбу
    if(Hd&&Hd.front){c.fillStyle=rgba(sd,.3);c.beginPath();gPath(c,Hd.front,Hd.cast[0],Hd.cast[1]);c.fill();}
    // глазницы — едва
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,k*dx>0?.16:.22);c.beginPath();c.ellipse(k*Wd.eyeX+dx,Wd.eyeY-.9,Wd.eyeW*1.5,1.6,0,0,TAU);c.fill();});
    // мешки под глазами — мягкое пятно
    if(Wd.bags>0)[-1,1].forEach(k=>{const ex=k*Wd.eyeX+dx,ey=Wd.eyeY;c.fillStyle=rgba('#7b6a86',.3*Wd.bags);c.beginPath();c.ellipse(ex,ey+1.5,Wd.eyeW*1.1,.95,0,0,TAU);c.fill();});
    // щетина: темнее к низу лица, точками
    if(Wd.stub){c.fillStyle=LG(c,0,Wd.nb-.4,0,Wd.my+1,[[0,rgba('#3a3440',0)],[1,rgba('#3a3440',.2)]]);c.fillRect(-12,Wd.nb-.4,24,12);
      const r=rng(3);c.fillStyle=rgba('#2a2530',.2);for(let i=0;i<160;i++){const x=-9.4+r()*18.8,y=Wd.nb+.2+r()*(-Wd.nb+1);if(r()<(y-Wd.nb)/(-Wd.nb)+.1)c.fillRect(x+dx*.6,y,.12,.12);}}
    // у Гарридо — синева бороды по челюсти
    if(Wd.beard){c.fillStyle=LG(c,0,Wd.my-1.4,0,1,[[0,rgba('#2e2630',0)],[1,rgba('#2e2630',.14)]]);c.fillRect(-12,Wd.my-1.4,24,8);}
    // лысина — блик
    if(who==='misha'){c.fillStyle='rgba(235,242,250,.16)';c.beginPath();c.ellipse(-2.6,-23.6,4.6,1.7,-.2,0,TAU);c.fill();}
    // румянец — только у помощницы
    if(who==='helper')[-1,1].forEach(k=>{c.fillStyle=rgba('#c46a6a',.085);c.beginPath();c.ellipse(k*5.4+dx,Wd.nb-.4,2.1,1.2,0,0,TAU);c.fill();});
  });
  gRim(c,S,head,F.rim,(P.rimDx??-1)*.42,.38,0,.7);
  gP(c,head);gInk(c,S,null,.85);
  p16hairFront(c,S,who,F);
  c.save();c.translate(dx,0);
  // брови — плотные плашки, внутренний конец ниже
  [-1,1].forEach(k=>{const up=k===P.browUp?-.7:0,ix=k*1.5,ox=k*(Wd.eyeX+2.9)*(k*dx>0?.92:1),y=Wd.browY,t=Wd.browT;
    gP(c,['M',ix,y+.55+up*.35,'C',k*3.4,y-.35+up,k*5.2,y-.45+up,ox,y+.05+up,'L',ox-k*.35,y+.05+up+t*.55,'C',k*5,y+.35+up+t*.9,k*3.2,y+.3+up+t,ix,y+.55+up*.35+t,'Z']);c.fillStyle=Wd.brow;c.fill();
    if(who==='boss'){c.fillStyle='rgba(110,112,120,.55)';gP(c,['M',ix,y+.55+up*.35+t*.55,'C',k*3.2,y+.3+up+t*.7,k*5,y+.35+up+t*.7,ox-k*.35,y+.05+up+t*.4,'L',ox-k*.35,y+.05+up+t*.55,'C',k*5,y+.35+up+t*.9,k*3.2,y+.3+up+t,ix,y+.55+up*.35+t,'Z']);c.fill();}});
  // глаза: белок, крупная радужка с бликом, верхнее веко толстой тёмной линией
  const op=c1cl((P.open??.46)/.46);
  [-1,1].forEach(k=>{const ex=k*Wd.eyeX,ey=Wd.eyeY,w=Wd.eyeW*(k*dx>0?.9:1),lk=(P.look||0)*1.2,top=ey-1.15*op*(1-.35*(Wd.lid||0)),low=ey+.75;
    if(op<.12){gLine(c,S,['M',ex-w,ey+.1,'C',ex-w*.4,ey+.5,ex+w*.4,ey+.5,ex+w,ey+.05],1.25);return;}
    const eye=['M',ex-w,ey+.05,'C',ex-w*.5,top,ex+w*.45,top-.05,ex+w,ey-.1,'C',ex+w*.5,low,ex-w*.5,low,ex-w,ey+.05,'Z'];
    gP(c,eye);c.fillStyle='#e6e3ea';c.fill();
    gIn(c,eye,()=>{c.fillStyle=Wd.iris;c.beginPath();c.arc(ex+lk,ey+.05,1.08,0,TAU);c.fill();c.fillStyle='#0b090b';c.beginPath();c.arc(ex+lk,ey+.05,.5,0,TAU);c.fill();
      c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(ex+lk-.34,ey-.34,.24,0,TAU);c.fill();
      c.fillStyle=rgba(ss,.55);c.fillRect(ex-w-1,top-1.5,2*w+2,1.9);});
    gLine(c,S,['M',ex-w-.25,ey+.12,'C',ex-w*.5,top-.05,ex+w*.45,top-.1,ex+w+.15,ey-.15,'L',ex+w+.55,ey-.4],Wd.lash?1.35:1.2);
    if(Wd.lash)gLine(c,S,['M',ex+w+.2,ey-.3,'L',ex+w+.9,ey-.95],.7);
    gLine(c,S,['M',ex-w*.6,ey+.82,'C',ex-w*.1,ey+1.05,ex+w*.4,ey+1,ex+w*.75,ey+.7],.32,rgba(sd,.55));
    if(Wd.bags>.4)gLine(c,S,['M',ex-w*.7,ey+1.55,'C',ex-w*.1,ey+1.95,ex+w*.5,ey+1.9,ex+w*.85,ey+1.45],.3,rgba(sd,.45));});
  // нос — короткий крючок со стороны тени и тень под ним
  const nb=Wd.nb,my=Wd.my,mw=Wd.mw;
  {const n=Wd.nose||1;gLine(c,S,['M',1.15,nb-3.3,'C',1.7,nb-2.2,2.25*n,nb-1.2,2.15*n,nb-.5,'C',2.05*n,nb,1.3,nb+.18,.45,nb],.72,rgba(sd,.92));
    gLine(c,S,['M',-1.95,nb-.5,'C',-1.65,nb-.08,-1.1,nb+.04,-.6,nb],.45,rgba(sd,.6));
    c.fillStyle=rgba(ss,.5);gP(c,['M',-1.4,nb+.1,'C',-.4,nb+.65,1,nb+.65,1.9,nb+.15,'C',1,nb+1,-.4,nb+1,-1.4,nb+.1,'Z']);c.fill();}
  // носогубка — только у старших, едва; у шефа — ещё брыли
  if(Wd.age>.5){gLine(c,S,['M',2.5,nb-.3,'C',3.4,nb+.7,3.8,my-.4,3.7,my+.6],.35,rgba(sd,.45*Wd.age));gLine(c,S,['M',-2.3,nb-.3,'C',-3.2,nb+.7,-3.6,my-.4,-3.5,my+.6],.35,rgba(sd,.3*Wd.age));}
  if(Wd.fat){gLine(c,S,['M',7.2,my+.2,'C',7.1,my+1.6,6.3,my+3.2,4.9,my+4.3],.38,rgba(sd,.4));gLine(c,S,['M',-7,my+.2,'C',-6.9,my+1.6,-6.1,my+3.2,-4.7,my+4.3],.38,rgba(sd,.25));}
  // рот — короткая толстая черта, нижняя губа светлой линией; речь — тот же рот ch01v2, только на своей высоте
  if(Wd.lips){c.fillStyle=Wd.lips;gP(c,['M',-2.1,my,'C',-1,my-.55,1,my-.55,2.1,my,'C',1,my+.75,-1,my+.75,-2.1,my,'Z']);c.fill();}
  if(P.mouth==='smirk'){gLine(c,S,['M',-mw,my+.05,'C',-mw*.45,my+.2,mw*.4,my+.05,mw,my-.45,'C',mw+.3,my-.6,mw+.5,my-.75,mw+.7,my-.9],1.05);gLine(c,S,['M',mw+.7,my-.9,'C',mw+1,my-.4,mw+1,my+.1,mw+.7,my+.5],.4,rgba(sd,.7));}
  else gLine(c,S,['M',-mw,my,'C',-mw*.45,my-.24,mw*.45,my-.24,mw,my+.02],1.05);
  if(!Wd.beard)gLine(c,S,['M',-1.2,my+1.05,'C',-.4,my+1.3,.5,my+1.3,1.3,my+1.05],.42,rgba(ss,.9));
  c.save();c.translate(0,my+3.45);c2mouth(c,S,P.talk||0,P.mouth==='smirk');c.restore();
  // Гарридо: усы и бородка, соединены у уголков рта
  if(Wd.beard){const bc='#3a2d27',mo=['M',-3.2,my-.3,'C',-2.5,my-1.55,-.9,my-1.75,0,my-1.35,'C',.9,my-1.75,2.5,my-1.55,3.2,my-.3,'C',2.5,my-.85,1.1,my-.95,0,my-.72,'C',-1.1,my-.95,-2.5,my-.85,-3.2,my-.3,'Z'],
      gt=['M',-2.5,my+1.3,'C',-1.2,my+1,1.2,my+1,2.5,my+1.3,'C',2.8,my+2.6,2.4,my+4.2,1.2,my+4.8,'C',.4,my+5.1,-.4,my+5.1,-1.2,my+4.8,'C',-2.4,my+4.2,-2.8,my+2.6,-2.5,my+1.3,'Z'];
    p16union(c,S,[()=>gPath(c,mo),()=>gPath(c,gt),()=>{c.moveTo(-3.05,my-.35);c.lineTo(-2.55,my+1.6);c.lineTo(-2.05,my+1.4);c.lineTo(-2.75,my-.4);c.closePath();},()=>{c.moveTo(3.05,my-.35);c.lineTo(2.55,my+1.6);c.lineTo(2.05,my+1.4);c.lineTo(2.75,my-.4);c.closePath();}],bc,.6);
    c.lineCap='round';c.lineWidth=.3*S.lw/S.s;c.strokeStyle='rgba(112,92,80,.6)';[[-1.3,my+1.9,-1,my+3.8],[0,my+1.9,0,my+4.4],[1.3,my+1.9,1,my+3.8],[-2,my-.9,-1.2,my-1.2],[2,my-.9,1.2,my-1.2]].forEach(([a,b,cc,d])=>{c.beginPath();c.moveTo(a,b);c.lineTo(cc,d);c.stroke();});}
  if(Wd.glasses){[-1,1].forEach(k=>{c.beginPath();c.ellipse(k*Wd.eyeX,Wd.eyeY+.1,2.5,2.15,0,0,TAU);c.lineWidth=.5;c.strokeStyle='#15171c';c.stroke();
      c.save();c.globalCompositeOperation='screen';c.fillStyle='rgba(200,225,255,.08)';c.fill();c.restore();});
    gLine(c,S,['M',-1.25,Wd.eyeY-.2,'C',-.4,Wd.eyeY-.7,.4,Wd.eyeY-.7,1.25,Wd.eyeY-.2],.5,'#15171c');
    gLine(c,S,['M',-6.4,Wd.eyeY-.2,'L',-9.6,Wd.eyeY-.8,'M',6.4,Wd.eyeY-.2,'L',9.6,Wd.eyeY-.8],.45,'#15171c');}
  c.restore();}

/* ---------- шея: кожа, мягкая тень по краю и тень от челюсти ---------- */
function p16neck(c,S,neck,F,who,nod,hx){gP(c,neck);c.fillStyle=F.sk;c.fill();
  gIn(c,neck,()=>{p16shade(c,neck,3.4,F.ss,1.15);c.fillStyle=rgba(F.sd,.55);c.beginPath();gPath(c,p16H[P16W[who].head],hx,(nod||0)*.9+1.9);c.fill();});
  gP(c,neck);gInk(c,S,null,.8);}

/* ---------- люди: те же тела, новая голова ---------- */
const p16who=P=>P.glasses?'garrido':P.bald?'boss':'helper';
c2person=function(c,S,P){if(!P16.on)return P16.old.c2person(c,S,P);const F=P.F,jk=P.jk,sh=P.shirt,shS=P.shirtS,who=p16who(P);
  c.save();c.scale((P.wide||1)*(who==='helper'?.92:1),1);gTorsoN(c,S,{...P,cx:0},jk);c.restore();
  if(jk.open!==false){const vee=['M',-7.4,4.6,'L',-1,26,'L',5.4,4.6,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.4,4,'L',8,4,'L',8,30,'L',-1,30,'Z']);c.fill();});
    if(P.tie){const tie=['M',-2.5,10.6,'L',.5,10.6,'L',1.2,25,'L',-1.1,28.2,'L',-3.4,25,'Z'],knot=['M',-3.2,7.2,'L',1.1,7.2,'L',.5,10.8,'L',-2.5,10.8,'Z'];gP(c,tie);gInk(c,S,P.tie,.7);gP(c,knot);gInk(c,S,P.tie,.7);}
    const lapL=['M',-7.4,4.8,'L',-12.2,14,'L',-9.4,15.6,'L',-11.8,20.4,'L',-1.6,28,'Z'],lapR=['M',5.4,4.8,'L',10.2,14,'L',7.2,15.6,'L',9.8,20.4,'L',-1.2,28,'Z'];gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
    const col=['M',-7,4,'L',-4.4,9.8,'L',-1.2,6.8,'L',-5.4,2.4,'Z'],colR=['M',5,4,'L',2.4,9.8,'L',-.6,6.8,'L',3.4,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);}
  const nw=who==='boss'?1.18:who==='helper'?.82:1,nod=P.nod||0;
  p16neck(c,S,['M',-6*nw,-2.8,'C',-6.2*nw,0,-6.4*nw,2.4,-6.6*nw,4.2,'C',-3.6*nw,5.6,2*nw,5.6,4.8*nw,4.2,'C',4.6*nw,2.4,4.4*nw,0,4.2*nw,-2.8,'Z'],F,who,nod,-.6);
  c.save();c.translate(-.6,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  p16head(c,S,{...P,open:(P.open??.46)*(1-.35*nod)},who);c.restore();};
c2misha=function(c,S,P){if(!P16.on)return P16.old.c2misha(c,S,P);const F=P.F,ty=P.ty,sh={c:'#aab4c3',s:'#5d687e',d:'#3b4256'},nod=P.nod||0;
  gTorsoN(c,S,P,sh);
  gLine(c,S,['M',.4,17,'L',.6,ty+3],.4,rgba(sh.d,.8));[24,31].forEach(y=>{if(y<ty){c.fillStyle='#8b95a6';c.beginPath();c.arc(1.6,y,.45,0,TAU);c.fill();}});
  p16neck(c,S,['M',-6.6,-2.4,'C',-7,1.4,-7.6,3.8,-8.2,6.2,'L',0,16.6,'L',8.2,6.2,'C',7.6,3.8,7,1.4,6.6,-2.4,'Z'],F,'misha',nod,0);
  const colL=['M',-7.8,4.4,'L',-2.6,15.4,'L',-.6,11.2,'L',-5.6,3,'Z'];gP(c,colL);gInk(c,S,'#b8c1cf',.8);gP(c,gMir(colL));gInk(c,S,sh.s,.8);
  c.save();c.translate(0,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  p16head(c,S,{...P,open:(P.open??.38)*(1-.35*nod)/.38*.46,look:P.look??.18,mouth:'smirk',rimDx:-1.1},'misha');c.restore();};
c2vadim=function(c,S,P){if(!P16.on)return P16.old.c2vadim(c,S,P);const F=P.F,ty=P.ty,jk={c:'#1c2232',s:'#10141e',d:'#0a0d14'},sh='#7d95b4',shS='#536685',nod=P.nod||0;
  gTorsoN(c,S,{...P,cx:-1.2},jk);
  const vee=['M',-7.6,4.8,'L',-1.6,30,'L',5.6,4.8,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.6,5,'L',8,5,'L',8,32,'L',-1.2,32,'Z']);c.fill();});
  const tie=['M',-2.7,10.6,'L',.5,10.6,'L',1.3,27,'L',-1.2,30.4,'L',-3.6,27,'Z'],knot=['M',-3.4,7.2,'L',1.2,7.2,'L',.5,10.8,'L',-2.7,10.8,'Z'];
  gP(c,tie);gInk(c,S,'#1d2235',.7);gIn(c,tie,()=>{c.strokeStyle='#2f3754';c.lineWidth=.38;for(let k=-6;k<16;k++){c.beginPath();c.moveTo(-6,8+k*1.7);c.lineTo(3,12+k*1.7);c.stroke();}});gP(c,knot);gInk(c,S,'#232940',.7);
  const lapL=['M',-7.6,4.8,'L',-12.6,14,'L',-9.6,15.6,'L',-12.2,20.4,'L',-1.9,30,'Z'],lapR=['M',5.6,4.8,'L',10.4,14,'L',7.4,15.6,'L',10,20.4,'L',-1.3,30,'Z'];
  gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
  const col=['M',-7.2,4,'L',-4.6,9.8,'L',-1.4,6.8,'L',-5.6,2.4,'Z'],colR=['M',5.2,4,'L',2.6,9.8,'L',-.8,6.8,'L',3.6,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);
  p16neck(c,S,['M',-6.2,-2.8,'C',-6.4,0,-6.6,2.4,-6.8,4.2,'C',-3.8,5.6,2.2,5.6,5,4.2,'C',4.8,2.4,4.6,0,4.4,-2.8,'Z'],F,'vadim',nod,-.8);
  c.save();c.translate(-.8,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  p16head(c,S,{...P,open:(P.open??.5)*(1-.35*nod)/.5*.46,look:P.look??-.42,mouth:P.smile?'smirk':'flat',browUp:1,rimDx:1.1},'vadim');c.restore();};

/* ---------- кисти проще: пальцы вместе одной формой, две тонкие линии, большой палец отдельно ---------- */
gHand=function(c,S,x,y,ang,L,Wd,col,sh,o={}){if(!P16.on||!P16.hands)return P16.old.gHand(c,S,x,y,ang,L,Wd,col,sh,o);
  c.save();c.translate(x,y);c.rotate(ang);if(o.flip)c.scale(1,-1);
  const pl=L*.5,fl=L*(.5-.16*(o.curl||0)),w=Wd/2,tip=pl+fl;
  const thumb=['M',pl*.15,w*.55,'C',pl*.5,w*1.3,pl*.9,w*1.42,pl*1.1,w*1.12,'C',pl*1.18,w*.92,pl*1.02,w*.74,pl*.8,w*.64,'C',pl*.55,w*.54,pl*.32,w*.36,pl*.18,w*.2,'Z'];
  const hand=['M',0,-w*.8,'C',pl*.5,-w*1.02,pl,-w*1.02,tip-w*.5,-w*.86,'C',tip+w*.1,-w*.62,tip+w*.2,w*.3,tip-w*.3,w*.78,'C',pl,w*.98,pl*.45,w*.96,0,w*.76,'Z'];
  if(o.cast){gP(c,hand);c.save();c.shadowColor='rgba(6,20,34,.45)';c.shadowBlur=14;c.shadowOffsetY=10;c.fillStyle=col;c.fill();c.restore();}
  gP(c,thumb);gInk(c,S,sh,.75);
  gP(c,hand);c.fillStyle=col;c.fill();gIn(c,hand,()=>{c.fillStyle=LG(c,0,w*.1,0,w*1.1,[[0,rgba(sh,0)],[1,rgba(sh,.85)]]);c.fillRect(-5,-w*2,L*2,w*4);});gP(c,hand);gInk(c,S,null,.75);
  [-.28,.2].forEach(v=>gLine(c,S,['M',pl*1.02,v*w,'C',pl+fl*.4,v*w-.05,pl+fl*.75,v*w,tip-w*.25,v*w+.1],.38,rgba(sh,.95)));
  c.restore();};
gFist=function(c,S,x,y,sz,col,sh,o={}){if(!P16.on||!P16.hands)return P16.old.gFist(c,S,x,y,sz,col,sh,o);c.save();c.translate(x,y);if(o.flip)c.scale(-1,1);const w=sz*.56,h=sz*.7;
  const body=['M',-w*.55,-h*.5,'C',-w*.15,-h*.66,w*.48,-h*.6,w*.64,-h*.36,'C',w*.74,-h*.1,w*.74,h*.24,w*.6,h*.44,'C',w*.4,h*.64,-w*.25,h*.64,-w*.54,h*.44,'C',-w*.74,h*.18,-w*.74,-h*.24,-w*.55,-h*.5,'Z'];
  gP(c,body);c.fillStyle=col;c.fill();gIn(c,body,()=>{c.fillStyle=LG(c,0,0,w*.8,0,[[0,rgba(sh,0)],[1,rgba(sh,.85)]]);c.fillRect(0,-h,w,h*2);});gP(c,body);gInk(c,S,null,.75);
  [-.12,.2].forEach(k=>gLine(c,S,['M',-w*.5,k*h,'Q',0,k*h+h*.05,w*.5,k*h-h*.02],.38,rgba(sh,.9)));
  const th=['M',-w*.62,-h*.28,'C',-w*.5,-h*.84,w*.12,-h*.9,w*.44,-h*.66,'C',w*.52,-h*.56,w*.42,-h*.44,w*.26,-h*.46,'C',-w*.05,-h*.5,-w*.3,-h*.42,-w*.62,-h*.28,'Z'];
  gP(c,th);gInk(c,S,col,.75);c.restore();};
