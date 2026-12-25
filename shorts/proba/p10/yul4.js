// Юля в nightB v4 (25.12; Андрей на v3: «она anyway кривая какая-то»). Поверх yul3.js.
// Почему v3 кривая: по умолчанию усмешка уголком (рот перекошен), волосы закрывали левую щёку сильнее правой,
// глаза круглые и вытаращенные (белок над радужкой), нос — тонкая черта посреди большого лица; язык «мультяшной
// девушки» рядом с реалистичными Мишей и Вадимом.
// v4 — тот же язык, что у мужчин nightB, только женские мерки: глаза-миндалины, веко прикрывает верх радужки,
// стрелка короткая; нос — грань тени и тень под кончиком, как у Миши, но уже и короче; тень на треть лица по скуле;
// клин под скулой; брови ниже и плотнее; губы полные и ровные; лицо симметричное, пряди у щёк одинаковые.
//   лист:   node render.mjs yul4 sheet <папка> shots 0      (v3 и v4 рядом, эмоции, поворот)
//   рядом:  node render.mjs yul4 vadim <папка> shots 0      (с Мишей и Вадимом)
const Y4T=Q.get('style');
const Y4HEAD=['M',0,.15,'C',.95,.15,1.8,-.1,2.6,-.7,'C',3.8,-1.6,4.9,-2.8,5.8,-4.3,'C',6.7,-5.8,7.25,-7.6,7.6,-9.6,'C',7.85,-11.2,7.9,-12.8,7.8,-14.5,
  'C',7.6,-19.7,4.5,-23.6,0,-23.6,'C',-4.5,-23.6,-7.6,-19.7,-7.8,-14.5,'C',-7.9,-12.8,-7.85,-11.2,-7.6,-9.6,'C',-7.25,-7.6,-6.7,-5.8,-5.8,-4.3,
  'C',-4.9,-2.8,-3.8,-1.6,-2.6,-.7,'C',-1.8,-.1,-.95,.15,0,.15,'Z'];

function y4Head(c,S,P){const F=Y3F,sk=F.sk,ss=F.ss,sd=F.sd,dx=P.dx||0,emo=P.emo||'',v=P.hair||'A';
  if(v==='B'){const ear=['M',7.5,-13.6,'C',9.4,-14.6,9.8,-11,9.2,-9.4,'C',8.7,-8.2,8.1,-8,7.6,-8.4,'Z'];gP(c,ear);gInk(c,S,ss,.8);
    gLine(c,S,['M',8.2,-12.6,'C',8.9,-12.4,9,-10.6,8.5,-10],.4,rgba(sd,.9));c.fillStyle='#e8d6a8';c.beginPath();c.arc(8.5,-7.7,.4,0,TAU);c.fill();}
  const head=Y4HEAD;gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    // тень на треть лица: висок → у внешнего угла глаза → по скуле → под скулой к подбородку (жёсткий край, как у мужчин)
    c.fillStyle=ss;gP(c,['M',12,-27,'L',3.6+dx*.6,-27,'C',4.4+dx*.6,-22.6,4.9+dx*.5,-18.6,5+dx*.5,-15.4,'L',5.6+dx*.5,-12.4,'L',4.6+dx*.5,-10.2,
      'L',5.3+dx*.4,-7.8,'L',4.3+dx*.4,-5,'L',2.8+dx*.3,-2.4,'L',1.4,.6,'L',12,.6,'Z']);c.fill();
    c.fillStyle=rgba(sd,.42);gP(c,['M',12,-27,'L',6.8,-27,'L',7.3,-18,'L',6.9,-11,'L',6.6,-6.4,'L',4.8,-2,'L',12,-2,'Z']);c.fill();
    // клин под скулой светлой стороны и мягко по челюсти
    c.fillStyle=rgba(ss,.26);gP(c,['M',-7.3,-9.6,'C',-6.2,-8.6,-5.3,-7.4,-4.8,-6,'C',-5.8,-6.6,-6.8,-7.2,-7.6,-7.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.2);gP(c,['M',-7.2,-7.2,'C',-6.2,-4.6,-4.4,-2.2,-2.2,-.5,'L',-2.8,.6,'C',-5.2,-1,-6.9,-3.8,-7.8,-6.6,'Z']);c.fill();
    // глазницы под бровями — как у мужчин, но светлее
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,k<0?.55:.4);gP(c,['M',k*1.3+dx,-13.9,'C',k*3+dx,-14.7,k*5.5+dx,-14.5,k*6.4+dx,-12.9,'C',k*5.2+dx,-12.2,k*3+dx,-12.1,k*1.4+dx,-12.6,'Z']);c.fill();});
    // свет на скуле
    c.fillStyle=rgba(F.hi,.28);gP(c,['M',-6.5,-11.2,'C',-5.3,-11.8,-3.7,-11.1,-3.1,-9.7,'C',-4.3,-9.3,-5.8,-9.5,-6.7,-10.1,'Z']);c.fill();
    // румянец — едва
    c.fillStyle=rgba(F.blush,.14);c.beginPath();c.ellipse(-4.6+dx*.3,-7.6,2.1,1.1,-.12,0,TAU);c.fill();
    // тень от чёлки
    c.fillStyle=rgba(sd,.45);gP(c,['M',-9,-24.4,'L',8,-24.4,'L',8,-22.2,'C',5.4,-21.8,2.6,-21.2,.6+dx*.6,-20.6,'C',-1.8,-19.8,-3.6,-18.6,-4.8,-16.6,'C',-6,-17.6,-7.2,-16.6,-8,-14.8,'L',-9,-14.8,'Z']);c.fill();
    // под носом, ямка над губой, под нижней губой
    c.fillStyle=rgba(sd,.28);gP(c,['M',-1.2+dx,-6.2,'C',-.4+dx,-5.6,1+dx,-5.6,1.6+dx,-6.1,'L',1.4+dx,-5.4,'C',.6+dx,-5.05,-.5+dx,-5.1,-1.2+dx,-5.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.5);gP(c,['M',-1.3+dx,-1.7,'C',-.3+dx,-1.15,.9+dx,-1.15,1.6+dx,-1.7,'C',1.1,-.9,-.5,-.85,-1.3+dx,-1.7,'Z']);c.fill();
  });
  gRim(c,S,head,F.rim,-.4,.35,0,.7);gP(c,head);gInk(c,S,null,.9);
  c.save();c.translate(dx,0);
  // брови: ниже, плотнее, с изломом; холодно — прямее; злость — к носу
  const by=-13.9,ar=emo==='cold'?.32:emo==='angry'?.05:.72,inD=emo==='angry'?.6:0;
  [-1,1].forEach(k=>{const up=emo==='smirk'&&k>0?-.4:0,ox=k*6.2*(k*dx>0?.93:1);
    gP(c,['M',k*1.5,by+.3+inD+up*.3,'C',k*2.9,by-ar*.7+inD*.6+up,k*4.3,by-ar+up,ox,by-.05+up,
      'C',k*4.5,by-ar*.65+.26+up,k*3,by-ar*.4+.45+inD*.6+up,k*1.5,by+.8+inD+up*.3,'Z']);c.fillStyle=F.brow;c.fill();});
  // глаза: миндалина, веко прикрывает верх радужки, мягкая стрелка
  const op=P.blink?.05:(P.open??(emo==='cold'?.56:emo==='angry'?.5:.74)),lk=P.look||0;
  [-1,1].forEach(k=>{const ex=k*3.5,ey=-11,w=2.02*(k*dx>0?.9:1),lo=.52;
    const eye=['M',ex-w,ey+.12,'C',ex-w*.45,ey-op,ex+w*.5,ey-op*1.04,ex+w,ey-.06,'C',ex+w*.45,ey+lo,ex-w*.45,ey+lo,ex-w,ey+.12,'Z'];
    c.fillStyle=rgba(sd,.18);gP(c,['M',ex-w*1.02,ey+lo*.7,'C',ex-w*.3,ey+lo*1.9,ex+w*.5,ey+lo*1.9,ex+w*1.05,ey+lo*.45,'C',ex+w*.4,ey+lo*1.25,ex-w*.3,ey+lo*1.25,ex-w*1.02,ey+lo*.7,'Z']);c.fill();
    if(!P.blink){gP(c,eye);c.fillStyle='#dcd5cf';c.fill();
      gIn(c,eye,()=>{c.fillStyle=F.iris;c.beginPath();c.arc(ex+lk,ey-.05,.9,0,TAU);c.fill();
        c.fillStyle=rgba('#8a5a40',.45);c.beginPath();c.arc(ex+lk,ey-.05,.86,.25,Math.PI-.25);c.arc(ex+lk,ey-.05,.55,Math.PI-.25,.25,true);c.fill();
        c.fillStyle='#0a0607';c.beginPath();c.arc(ex+lk,ey-.05,.38,0,TAU);c.fill();
        c.fillStyle=rgba(ss,.9);c.fillRect(ex-w-1,ey-2.6,2*w+2,2.6-op*.5);
        c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(ex+lk+.26,ey-.22,.15,0,TAU);c.fill();});}
    // верхнее веко — плотная линия, к внешнему углу толще и короткая стрелка
    const xi=ex-k*w,xo=ex+k*w,yi=k>0?ey+.12:ey-.06,yo=k>0?ey-.06:ey+.12;
    const top=t=>[lp(xi,xo,t),ey-op*1.02*(1-Math.pow(2*t-1,2))+(1-t)*(yi-ey)+t*(yo-ey)-.05];
    const pts=[];for(let i=0;i<=10;i++)pts.push(top(i/10));
    const th=t=>.12+.3*t*t;c.fillStyle=S.ol;c.beginPath();
    pts.forEach((p,i)=>{const t=i/10;i?c.lineTo(p[0],p[1]-th(t)):c.moveTo(p[0],p[1]-th(t));});
    c.lineTo(xo+k*.7,yo-.5);for(let i=10;i>=0;i--){const p=pts[i];c.lineTo(p[0],p[1]+.1);}c.closePath();c.fill();
    gLine(c,S,['M',ex-w*.8,ey-op-.62,'C',ex-w*.2,ey-op-1,ex+w*.4,ey-op-1,ex+w*.9,ey-op-.52],.42,rgba(sd,.85));
    if(!P.blink)gLine(c,S,['M',ex-w*.6,ey+lo*.95,'C',ex-w*.1,ey+lo*1.1,ex+w*.35,ey+lo*1.08,ex+w*.75,ey+lo*.78],.32,rgba(sd,.7));});
  // нос: грань тени со стороны тени (как у Миши, уже и короче), тень под кончиком, ноздри, блик
  c.fillStyle=rgba(ss,.5);gP(c,['M',.75,-9.4,'C',.95,-8.6,1.2,-7.9,1.55,-7.2,'C',1.4,-6.88,1.08,-6.72,.8,-6.78,'C',.74,-7.6,.7,-8.6,.62,-9.1,'Z']);c.fill();
  c.fillStyle=rgba(sd,.7);gP(c,['M',-.95,-6.25,'C',-.35,-5.82,.65,-5.82,1.15,-6.2,'C',.6,-5.62,-.35,-5.62,-.95,-6.25,'Z']);c.fill();
  gLine(c,S,['M',-1.1,-6.65,'C',-.8,-6.25,-.35,-6.15,.05,-6.28],.45,rgba(S.ol,.6));gLine(c,S,['M',.8,-6.28,'C',1.2,-6.1,1.55,-6.3,1.7,-6.7],.4,rgba(S.ol,.45));
  c.fillStyle='rgba(255,240,235,.22)';c.beginPath();c.ellipse(-.25,-7.35,.45,.3,0,0,TAU);c.fill();
  // губы: ровные, полнее; верхняя — «луком», нижняя с бликом и тенью сбоку
  const m=P.mouth||0,sm=emo==='smirk'?1:0,cy=-3.4,cd=emo==='cold'?.12:emo==='angry'?.18:0;
  if(m>.05){const h=.45+m*1.45;gP(c,['M',-2,cy,'C',-1,cy-.3,1,cy-.3,2,cy-.05,'C',1.1,cy+h,-1.1,cy+h,-2,cy,'Z']);c.fillStyle='#3a1a20';c.fill();
    c.fillStyle='#eee5de';gP(c,['M',-1.3,cy-.08,'C',-.4,cy-.25,.5,cy-.25,1.3,cy-.04,'L',1.2,cy+.28,'C',.4,cy+.14,-.5,cy+.14,-1.3,cy+.28,'Z']);c.fill();}
  const up=['M',-2.25,cy+cd,'C',-1.55,cy-.55,-.75,cy-1,-.1,cy-.68,'C',.4,cy-1,1.2,cy-.55,2.25,cy+cd-sm*.5,'C',1.1,cy-.02,-1.1,cy-.02,-2.25,cy+cd,'Z'];
  gP(c,up);c.fillStyle=F.lipS;c.fill();
  const ly=cy+(m>.05?.45+m*1.45:0);
  const lw=['M',-1.9,ly+cd*.4,'C',-1.1,ly+1.38,1.1,ly+1.38,1.9,ly+cd*.4-sm*.4,'C',.9,ly+.18,-.9,ly+.18,-1.9,ly+cd*.4,'Z'];gP(c,lw);c.fillStyle=F.lip;c.fill();
  c.fillStyle=rgba(F.lipS,.4);gP(c,['M',.4,ly+.22,'C',1,ly+.26,1.55,ly+.15,1.9,ly+cd*.4-sm*.4,'C',1.3,ly+1,.8,ly+1.25,.4,ly+1.3,'Z']);c.fill();
  c.fillStyle=rgba(F.lipH,.7);c.beginPath();c.ellipse(-.55,ly+.6,.6,.19,0,0,TAU);c.fill();
  gLine(c,S,['M',-2.25,cy+cd,'C',-1,cy-.08,1,cy-.08,2.25,cy+cd-sm*.5],.6,rgba(S.ol,.88));
  if(sm)gLine(c,S,['M',2.25,cy-.6,'C',2.5,cy-.35,2.6,cy,2.45,cy+.35],.32,rgba(sd,.8));
  c.restore();}

// волосы спереди: как v3, но пряди у щёк одинаковые с обеих сторон (лицо не «съезжает»)
function y4HairFront(c,S,F,v,dx){const o=dx*.6;
  const lock=(sh,col,rimA,hiLine)=>{gP(c,sh);c.fillStyle=col;c.fill();if(rimA)gRim(c,S,sh,'#a8734f',-.3,.2,0,rimA);
    if(hiLine)gLine(c,S,hiLine,.42,rgba(F.hairHi,.9));gP(c,sh);gInk(c,S,null,.8);};
  if(v==='C')return y3HairFront(c,S,F,v,dx);
  const side=['M',-3+o,-24.8,'C',-7.8+o,-24,-10,-19.8,-9.8,-14.6,'C',-9.6,-9,-10,-3,-11,2.6,'C',-11.6,6.4,-12.2,10,-11.8,13.8,'L',-10.6,11.6,'L',-10,14.6,
    'C',-9.4,10.4,-9.2,5,-8.9,0,'C',-8.6,-4.4,-8.3,-8.6,-8.1,-12.4,'C',-8,-15.6,-6.6,-18.8,-3+o,-21,'Z'];
  lock(side,F.hair,.55,['M',-8.9,-17,'C',-9.5,-12,-9.6,-5,-10.2,2]);
  lock(['M',-10.6,6,'C',-10.2,9.4,-9.4,13.2,-8.2,17,'C',-7.6,18.6,-7.6,19.8,-8,21,'C',-6.6,19.6,-6.2,17.6,-6.6,15.4,'C',-7.2,12,-8.2,9,-9.2,5.8,'Z'],F.hair,.45,['M',-9.6,8,'C',-8.8,11.4,-8,14.6,-7.4,18]);
  if(v==='A')lock(gMir(side).map((p,i)=>typeof p==='number'&&i%3===1?p+o*2:p),F.hair2,0,null);
  else lock(['M',3+o,-24.8,'C',7.8+o,-23.8,9.6,-20.4,9.2,-16.6,'C',9,-15.4,8.6,-14.6,8.2,-14.2,'C',7.7,-16.4,6.5,-18.8,3+o,-21,'Z'],F.hair2,0,null);
  lock(['M',3.6+o,-25,'C',.2+o,-25.4,-5+o,-24,-7.8,-19.8,'C',-8.4,-18.6,-8.6,-17.4,-8.4,-16.2,'C',-7.8,-17.2,-7,-17.9,-6,-18.4,'C',-4.2,-19.6,-1.6,-21,.8+o,-21.7,
    'C',2.2+o,-22.1,3.6+o,-22.3,4.8+o,-22.1,'C',5.2+o,-23.2,4.8+o,-24.4,3.6+o,-25,'Z'],F.hair,.5,['M',2.4+o,-24.4,'C',-.6+o,-24,-4.8+o,-22.2,-7.4,-18.6]);
  lock(['M',1.6+o,-23.4,'C',-.8+o,-22.6,-3.2,-21,-4.6,-18.4,'C',-4.9,-17.8,-5,-17.1,-4.8,-16.4,'C',-3.8,-18.2,-2.2,-19.6,-.2+o,-20.6,'C',.6+o,-21,1.4+o,-21.6,1.6+o,-23.4,'Z'],F.hair,.35,['M',.6+o,-22.6,'C',-1.6+o,-21.4,-3.2,-20,-4.2,-18.2]);
  lock(['M',3.8+o,-24.6,'C',4.8+o,-23.2,5.4+o,-21.4,5.6+o,-19.4,'C',4.6+o,-20.6,3.9+o,-21.8,3.4+o,-23.2,'Z'],F.hair2,0,null);
  c.save();gP(c,Y4HEAD);c.rect(-30,-40,60,70);c.clip('evenodd');c.lineCap='round';
  [[-7.6,-20.6,-5.4,-23.4,-2.6,-24.6,.5],[-6.2,-19.6,-4.6,-21.6,-2.8,-22.6,.4],[5,-24.4,7,-23.8,8.4,-21.6,.4]].forEach(([x0,y0,x1,y1,x2,y2,w])=>{
    c.strokeStyle=rgba(F.hairHi,.5);c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(x1,y1,x2,y2);c.stroke();});c.restore();}

function y4Bust(c,S,P){const F=Y3F,ty=P.ty||46,dx=P.dx||0,v=P.hair||'A';
  const hood=['M',-11.6,8.6,'C',-12.2,3.6,-8.6,.6,-4.8,1,'L',4.8,1,'C',8.6,.6,12.2,3.6,11.6,8.6,'Z'];
  gP(c,hood);c.fillStyle=F.coatS;c.fill();gP(c,hood);gInk(c,S,null,.8);
  y3HairBack(c,S,F,v);
  c.save();c.scale(.76,1);gTorsoN(c,S,{F,ty,rimDx:-1},{c:F.coat,s:F.coatS,d:F.coatD});c.restore();
  gLine(c,S,['M',-14.4,12,'C',-12.6,13.4,-11.4,15.6,-11,18.4],.42,rgba(F.coatD,.85));gLine(c,S,['M',13.6,12.6,'C',12,14,11.2,16,10.8,18.6],.42,rgba(F.coatD,.9));
  gLine(c,S,['M',.9,15.6,'L',1.2,ty+3],.7,rgba(F.coatD,.95));
  c.fillStyle='#b9b49a';gP(c,['M',.4,18.4,'L',1.8,18.4,'L',1.9,21.2,'L',.5,21.2,'Z']);c.fill();
  const top=['M',-4.6,3.4,'C',-2,5.4,2,5.4,4.6,3.4,'L',5.6,10.6,'L',3.6,15.6,'L',-3.6,15.6,'L',-5.6,10.6,'Z'];gP(c,top);gInk(c,S,F.top,.7);
  gIn(c,top,()=>{c.fillStyle=F.topS;gP(c,['M',.6,2,'L',8,2,'L',8,16,'L',.4,16,'Z']);c.fill();
    c.strokeStyle=rgba('#2e2e3a',.9);c.lineWidth=.3;[5.6,6.6,7.6].forEach(y=>{c.beginPath();c.moveTo(-4.2,y);c.quadraticCurveTo(0,y+1.2,4.2,y);c.stroke();});});
  const colL=['M',-4.8,3,'C',-6.8,3.2,-8.2,5,-8.6,7.6,'L',-6,15.8,'L',-3.6,15.6,'L',-5.6,10.6,'Z'];gP(c,colL);gInk(c,S,F.coat,.8);gP(c,gMir(colL));gInk(c,S,F.coatS,.8);
  const neck=['M',-3.5,-2.2,'C',-3.6,0,-3.7,1.6,-4,3.8,'C',-2,4.8,2,4.8,4,3.8,'C',3.7,1.6,3.6,0,3.5,-2.2,'Z'];gP(c,neck);c.fillStyle=F.sk;c.fill();
  gIn(c,neck,()=>{c.fillStyle=F.ss;gP(c,['M',-5,-3,'L',5,-3,'L',5,.8,'C',2,2,-2,2,-5,.8,'Z']);c.fill();c.fillStyle=rgba(F.ss,.9);gP(c,['M',.9,0,'L',5,0,'L',5,6,'L',1.3,6,'Z']);c.fill();});
  gP(c,neck);gInk(c,S,null,.75);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);y4Head(c,S,P);y4HairFront(c,S,F,v,dx);c.restore();}

function y4Draw(c,x,y,s,P){c.save();c.translate(x,y);c.scale(s,s);y4Bust(c,{...YS,s},P);c.restore();}

CLIP.draw=function(c,t){
  if(Y4T==='vadim'){c.drawImage(yBar(),-50,-50);const SM=13.5;
    c.save();c.translate(200,1030);c.scale(SM,SM);gvMishaN(c,{...YS,s:SM},{F:{sk:'#bd9d93',ss:'#735c69',sd:'#4b3d4b',rim:'#ffd2a8'},dx:1.1,tilt:.04,ty:52});c.restore();
    c.save();c.translate(880,1040);c.scale(SM,SM);gvVadimN(c,{...YS,s:SM},{F:{sk:'#c4a395',ss:'#785f6e',sd:'#4f404d',rim:'#ffd2a8'},dx:-1.4,tilt:-.05,ty:52});c.restore();
    y4Draw(c,540,1110,SM,{dx:0,look:.05,ty:46,hair:'A'});
    c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Миша · Юля v4 · Вадим — один свет',540,80);return;}
  c.drawImage(yBar(),-50,-50);
  c.save();c.beginPath();c.rect(0,120,540,1080);c.clip();y3Draw(c,270,760,15.5,{dx:.35,look:.08,ty:46,hair:'A'});c.restore();
  c.save();c.beginPath();c.rect(540,120,540,1080);c.clip();y4Draw(c,810,760,15.5,{dx:0,look:.05,ty:46,hair:'A'});c.restore();
  c.fillStyle='rgba(8,8,12,.6)';c.fillRect(538,120,4,1080);
  c.font='800 34px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('v3',270,170);c.fillText('v4',810,170);
  c.fillStyle='rgba(8,8,12,.8)';c.fillRect(0,1210,1080,710);
  const cell=(x,y,P,name)=>{c.save();c.beginPath();c.rect(x-170,y-215,340,330);c.clip();c.drawImage(yBar(),-50,-50);y4Draw(c,x,y,9.6,{ty:46,...P});c.restore();
    c.font='800 26px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText(name,x,y+150);};
  cell(185,1465,{hair:'A',dx:-.9,look:-.35},'поворот влево');cell(540,1465,{hair:'B',dx:0},'B · за ухо');cell(895,1465,{hair:'A',dx:.9,look:.35},'поворот вправо');
  cell(185,1800,{hair:'A',emo:'cold'},'холодно');cell(540,1800,{hair:'A',mouth:.6},'говорит');cell(895,1800,{hair:'A',emo:'angry',mouth:.35},'злится');
  c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Юля · nightB v4',540,80);
};
