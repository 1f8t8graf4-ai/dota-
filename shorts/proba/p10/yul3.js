// Юля в nightB v3 (25.12; Андрей на v2: «юлю улучшить можно как?»). Поверх yul2.js — голова и волосы заново.
// Что лучше, чем в v2:
//  • волосы — не две плоские шторы и «шлем»: объём на макушке, чёлка из трёх прядей с острыми концами, пряди
//    разной длины, одна прядь лежит спереди на плече, тень под чёлкой, выбившиеся волоски;
//  • лицо лепится, как у Миши и Вадима, только мягче: глазницы, блик на скуле, спинка носа, ямка над губой,
//    тень под нижней губой — пустой плоский овал выглядел детским;
//  • глаза менее мультяшные: ресницы — линия века, густеет к внешнему углу и уходит в «стрелку», радужка чуть меньше,
//    тени на веке; по умолчанию — лёгкая усмешка (характер: смотрит на Макса свысока);
//  • парка — молния с бегунком, капюшон сзади за шеей, складки на плечах.
//   лист:   node render.mjs yul3 sheet <папка> shots 0      (v2 и v3 рядом, 3 причёски, 3 эмоции)
//   рядом:  node render.mjs yul3 vadim <папка> shots 0      (с Мишей и Вадимом)
const Y3T=Q.get('style');
const Y3F={...Y2F,hair:'#2b1e20',hair2:'#191113',hairHi:'#7a5852',sheen:'#5c423e',shadowEye:'#9a6a74',hi:'#e9c8bc'};

function y3HairBack(c,S,F,v){
  const hb=v==='C'?['M',-9,-15.4,'C',-10.4,-23.8,-5.4,-27.8,0,-27.8,'C',5.4,-27.8,10.4,-23.8,9,-15.4,'C',9.1,-11,8.9,-8,8.7,-6,'L',-8.7,-6,'C',-8.9,-8,-9.1,-11,-9,-15.4,'Z']
   :['M',-9.6,-15.6,'C',-11.2,-24.4,-5.8,-28.2,0,-28.2,'C',5.8,-28.2,11.2,-24.4,9.6,-15.6,'C',10.2,-9.4,11.2,-3.4,11.9,2.6,'C',12.5,7.6,13.1,11.4,12.6,14.4,
     'L',11.6,12.6,'L',11.2,16.2,'L',9.8,13.8,'L',8.6,16.6,'L',-8.6,16.6,'L',-9.8,13.8,'L',-11.2,16.2,'L',-11.6,12.6,'L',-12.6,14.4,
     'C',-13.1,11.4,-12.5,7.6,-11.9,2.6,'C',-11.2,-3.4,-10.2,-9.4,-9.6,-15.6,'Z'];
  gP(c,hb);c.fillStyle=F.hair2;c.fill();
  gIn(c,hb,()=>{c.fillStyle=F.hair;gP(c,['M',-15,-31,'L',2,-31,'C',-3,-20,-5,-6,-4,20,'L',-15,20,'Z']);c.fill();
    c.strokeStyle=rgba(F.hairHi,.45);c.lineWidth=.3;[[-10.4,-6,-11.4,12],[-9.2,-4,-9.8,14],[9.6,-6,10.6,12]].forEach(([x0,y0,x1,y1])=>{c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo((x0+x1)/2-.6,(y0+y1)/2,x1,y1);c.stroke();});});
  gRim(c,S,hb,'#a8734f',-.32,.22,0,.4);gP(c,hb);gInk(c,S,null,.9);
  if(v==='C'){const tail=['M',6.4,-8,'C',10.6,-6,12.8,-1,12.6,5,'C',12.4,10,10.8,13.6,9.2,15.4,'C',9.8,11,9.6,6,8.2,1.6,'C',7.4,-1.2,6.4,-4,6.4,-8,'Z'];
    gP(c,tail);c.fillStyle=F.hair;c.fill();gRim(c,S,tail,'#a8734f',-.3,.2,0,.45);gP(c,tail);gInk(c,S,null,.85);
    gLine(c,S,['M',8.6,-5,'C',10.6,-1,10.8,5,9.8,11],.35,rgba(F.hairHi,.8));}}

function y3HairFront(c,S,F,v,dx){const o=dx*.6;
  const lock=(sh,col,rimA,hiLine)=>{gP(c,sh);c.fillStyle=col;c.fill();if(rimA)gRim(c,S,sh,'#a8734f',-.3,.2,0,rimA);
    if(hiLine)gLine(c,S,hiLine,.42,rgba(F.hairHi,.9));gP(c,sh);gInk(c,S,null,.8);};
  if(v==='A'||v==='B'){
    // левая сторона: внешняя прядь до плеча и внутренняя — по краю щеки, короче; ещё одна ложится спереди на плечо
    lock(['M',-3+o,-24.8,'C',-7.8+o,-24,-10,-19.8,-9.8,-14.6,'C',-9.6,-9,-10,-3,-11,2.6,'C',-11.6,6.4,-12.2,10,-11.8,13.8,'L',-10.6,11.6,'L',-10,14.6,
      'C',-9.4,10.4,-9.4,5,-9.2,0,'C',-9,-4.4,-8.9,-8.6,-8.9,-12.4,'C',-8.9,-15.6,-7,-18.8,-3+o,-21,'Z'],F.hair,.55,['M',-8.6,-17,'C',-9.4,-12,-9.6,-5,-10.2,2]);
    lock(['M',-7.6,-17.6,'C',-8.2,-13,-8,-8,-7.6,-3.6,'C',-7.4,-1,-7.6,1.6,-8.2,4.4,'C',-7.2,3.6,-6.6,2.4,-6.4,1,'C',-6.6,-3,-6.9,-7.4,-7,-11.6,'C',-7,-14,-7.2,-15.8,-7.6,-17.6,'Z'],F.hair,.35,null);
    lock(['M',-10.6,6,'C',-10.2,9.4,-9.4,13.2,-8.2,17,'C',-7.6,18.6,-7.6,19.8,-8,21,'C',-6.6,19.6,-6.2,17.6,-6.6,15.4,'C',-7.2,12,-8.2,9,-9.2,5.8,'Z'],F.hair,.45,['M',-9.6,8,'C',-8.8,11.4,-8,14.6,-7.4,18]);
    if(v==='A'){lock(['M',3+o,-24.8,'C',7.8+o,-24,10,-19.8,9.8,-14.6,'C',9.6,-9,10,-3,11,2.6,'C',11.6,6.4,12.2,10,11.8,13.8,'L',10.6,11.6,'L',10,14.6,
      'C',9.4,10.4,9.4,5,9.2,0,'C',9,-4.4,8.9,-8.6,8.9,-12.4,'C',8.9,-15.6,7,-18.8,3+o,-21,'Z'],F.hair2,0,null);
      lock(['M',7.6,-16.6,'C',8.2,-12,8,-7,7.5,-3.2,'C',7.3,-1,7.5,1.2,8,3.6,'C',7,2.8,6.5,1.6,6.4,.4,'C',6.6,-3.2,6.9,-7.6,7,-11.4,'C',7,-13.6,7.2,-15.2,7.6,-16.6,'Z'],F.hair2,0,null);}
    else lock(['M',3+o,-24.8,'C',7.8+o,-23.8,9.6,-20.4,9.2,-16.6,'C',9,-15.4,8.6,-14.6,8.2,-14.2,'C',7.7,-16.4,6.5,-18.8,3+o,-21,'Z'],F.hair2,0,null);
    // чёлка: три пряди от пробора справа, концы острые, между ними видно лоб
    lock(['M',3.6+o,-25,'C',.2+o,-25.4,-5+o,-24,-7.8,-19.8,'C',-8.6,-18.4,-8.9,-16.8,-8.6,-15.2,'C',-8,-16.6,-7.1,-17.6,-6,-18.2,'C',-4.2,-19.4,-1.6,-20.8,.8+o,-21.6,
      'C',2.2+o,-22,3.6+o,-22.2,4.8+o,-22,'C',5.2+o,-23.2,4.8+o,-24.4,3.6+o,-25,'Z'],F.hair,.5,['M',2.4+o,-24.4,'C',-.6+o,-24,-4.8+o,-22.2,-7.4,-18.6]);
    lock(['M',1.6+o,-23.4,'C',-.8+o,-22.6,-3.2,-21,-4.6,-18.4,'C',-4.9,-17.8,-5,-17.1,-4.8,-16.4,'C',-3.8,-18.2,-2.2,-19.6,-.2+o,-20.6,'C',.6+o,-21,1.4+o,-21.6,1.6+o,-23.4,'Z'],F.hair,.35,['M',.6+o,-22.6,'C',-1.6+o,-21.4,-3.2,-20,-4.2,-18.2]);
    lock(['M',3.8+o,-24.6,'C',4.8+o,-23.2,5.4+o,-21.4,5.6+o,-19.4,'C',4.6+o,-20.6,3.9+o,-21.8,3.4+o,-23.2,'Z'],F.hair2,0,null);
    // выбившиеся волоски
    gLine(c,S,['M',-8.8,-19.4,'C',-10.4,-18,-10.8,-16,-10.6,-14.2],.22,rgba(F.hairHi,.8));
    gLine(c,S,['M',5.4+o,-24.8,'C',7.2+o,-25.4,8.8,-24.6,9.6,-23.2],.22,rgba(F.hairHi,.6));}
  else{const top=['M',0+o,-24.8,'C',-5.6+o,-24.6,-9,-21,-9,-15.8,'C',-9,-13.8,-8.7,-12.2,-8.4,-10.8,'C',-8,-13.6,-7.4,-16.6,-5.8,-18.8,'C',-4,-20.8,-1.8,-21.8,0+o,-22.1,'Z'];
    lock(top,F.hair,.5,['M',-1.2+o,-24.2,'C',-4.6,-23.4,-7,-21,-7.8,-17.4]);
    lock(gMir(top).map((p,i)=>typeof p==='number'&&i%3===1?p+o*2:p),F.hair2,0,null);
    const fl=['M',-8,-15.8,'C',-9,-11,-8.8,-6,-7.8,-2.4,'C',-7.4,-4.6,-7.4,-8.6,-7.4,-12.4,'Z'];lock(fl,F.hair,.4,null);lock(gMir(fl),F.hair2,0,null);
    gLine(c,S,['M',0+o,-24.8,'L',0+o,-22.4],.4,rgba(F.hair2,.9));}
  // блики на волосах — короткими тонкими прядками по ходу волос (полоса через всю макушку читалась ободком)
  c.save();gP(c,Y2HEAD);c.rect(-30,-40,60,70);c.clip('evenodd');c.lineCap='round';
  [[-7.6,-20.6,-5.4,-23.4,-2.6,-24.6,.5],[-6.2,-19.6,-4.6,-21.6,-2.8,-22.6,.4],[5,-24.4,7,-23.8,8.4,-21.6,.4],[6.2,-22.8,7.6,-21.8,8.6,-19.4,.32]].forEach(([x0,y0,x1,y1,x2,y2,w])=>{
    c.strokeStyle=rgba(F.hairHi,.55);c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(x1,y1,x2,y2);c.stroke();});
  c.restore();}

// голова: как y2Head, но лепка, глаза и рот заново
function y3Head(c,S,P){const F=Y3F,sk=F.sk,ss=F.ss,sd=F.sd,dx=P.dx||0,emo=P.emo??'soft',v=P.hair||'A';
  if(v==='B'){const ear=['M',7.5,-13.6,'C',9.4,-14.6,9.8,-11,9.2,-9.4,'C',8.7,-8.2,8.1,-8,7.6,-8.4,'Z'];gP(c,ear);gInk(c,S,ss,.8);
    gLine(c,S,['M',8.2,-12.6,'C',8.9,-12.4,9,-10.6,8.5,-10],.4,rgba(sd,.9));
    c.fillStyle='#e8d6a8';c.beginPath();c.arc(8.5,-7.7,.4,0,TAU);c.fill();c.strokeStyle=S.ol;c.lineWidth=.32;c.stroke();}
  const head=Y2HEAD;gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    // свет на скуле и лбу светлой стороны — объём
    c.fillStyle=rgba(F.hi,.3);gP(c,['M',-6.6,-11.4,'C',-5.4,-12,-3.6,-11.2,-3,-9.6,'C',-4.2,-9.2,-5.8,-9.4,-6.8,-10.2,'Z']);c.fill();
    c.fillStyle=rgba(F.hi,.16);c.beginPath();c.ellipse(-2.4+dx*.4,-18.6,3,1.4,-.15,0,TAU);c.fill();
    // тень серпом по правому краю
    c.fillStyle=ss;gP(c,['M',12,-27,'L',4.6+dx*.5,-27,'C',5.6+dx*.5,-23,6.2+dx*.4,-19,6.3+dx*.4,-15.6,'C',6.4+dx*.4,-13.4,5.9+dx*.4,-11.6,5.3+dx*.4,-10.2,
      'C',6.1+dx*.4,-8.8,6.2+dx*.3,-7,5.6+dx*.3,-5.4,'C',4.9,-3.6,3.5,-1.6,1.6,.6,'L',12,.6,'Z']);c.fill();
    c.fillStyle=rgba(sd,.4);gP(c,['M',12,-27,'L',7,-27,'C',7.6,-20,7.7,-14,7.2,-9.6,'C',6.7,-6.6,5.9,-4.4,4.3,-2,'L',12,-2,'Z']);c.fill();
    // под скулой светлой стороны и вдоль челюсти — мягко
    c.fillStyle=rgba(ss,.3);gP(c,['M',-7.4,-9.4,'C',-6.4,-8.2,-5.4,-7.2,-4.8,-6,'C',-5.8,-6.6,-6.8,-7.2,-7.7,-7.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.22);gP(c,['M',-7.2,-7,'C',-6.2,-4.4,-4.4,-2,-2,-.4,'L',-2.6,.6,'C',-5,-1,-6.8,-3.6,-7.8,-6.4,'Z']);c.fill();
    // глазницы: под бровью и у переносицы
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,k<0?.42:.3);gP(c,['M',k*1.2+dx,-13.4,'C',k*3+dx,-14.6,k*5.6+dx,-14.5,k*6.5+dx,-12.6,'C',k*5.2+dx,-12.6,k*3+dx,-12.4,k*1.3+dx,-11.6,'Z']);c.fill();
      c.fillStyle=rgba(F.shadowEye,k<0?.35:.25);gP(c,['M',k*1.6+dx,-12.4,'C',k*3+dx,-13.6,k*5+dx,-13.6,k*6.1+dx,-12.2,'C',k*4.8+dx,-12.6,k*3+dx,-12.6,k*1.6+dx,-12.4,'Z']);c.fill();});
    // румянец
    c.fillStyle=rgba(F.blush,.22);c.beginPath();c.ellipse(-4.7+dx*.3,-7.5,2.2,1.15,-.12,0,TAU);c.fill();
    c.fillStyle=rgba(F.blush,.08);c.beginPath();c.ellipse(4.7+dx*.3,-7.5,1.8,1,.1,0,TAU);c.fill();
    // тень от чёлки
    c.fillStyle=rgba(sd,.45);gP(c,['M',-9,-24.4,'L',8,-24.4,'L',8,-22.2,'C',5.4,-21.8,2.6,-21.2,.6+dx*.6,-20.6,'C',-1.8,-19.8,-3.6,-18.6,-4.8,-16.6,'C',-6,-17.6,-7.2,-16.6,-8,-14.8,'L',-9,-14.8,'Z']);c.fill();
    // ямка над губой и под нижней губой
    c.fillStyle=rgba(ss,.28);gP(c,['M',-.5+dx,-5.6,'C',-.3+dx,-5,-.25+dx,-4.6,-.35+dx,-4.2,'L',.45+dx,-4.2,'C',.35+dx,-4.6,.4+dx,-5,.6+dx,-5.6,'Z']);c.fill();
    c.fillStyle=rgba(ss,.42);gP(c,['M',-1.2+dx,-1.5,'C',-.3+dx,-1,.9+dx,-1,1.5+dx,-1.5,'C',1,-.8,-.5,-.7,-1.2+dx,-1.5,'Z']);c.fill();
  });
  gRim(c,S,head,F.rim,-.4,.35,0,.7);gP(c,head);gInk(c,S,null,.85);
  c.save();c.translate(dx,0);
  const by=-14.1,ar=emo==='cold'?.35:emo==='angry'?.1:.85,inD=emo==='angry'?.7:0;
  [-1,1].forEach(k=>{const up=emo==='smirk'&&k>0?-.45:0;
    gP(c,['M',k*1.5,by+.25+inD+up*.3,'C',k*3,by-ar*.75+inD*.6+up,k*4.4,by-ar+up,k*6.3,by-.1+up,
      'C',k*4.6,by-ar*.7+.26+up,k*3.1,by-ar*.45+.4+inD*.6+up,k*1.5,by+.68+inD+up*.3,'Z']);c.fillStyle=F.brow;c.fill();});
  const op=P.blink?.05:(P.open??(emo==='cold'?.78:emo==='angry'?.68:1.02)),lk=P.look||0;
  [-1,1].forEach(k=>{const ex=k*3.6,ey=-11,w=2.2*(k*dx>0?.9:1),lo=.64;
    const eye=['M',ex-w,ey+.15,'C',ex-w*.5,ey-op*1.05,ex+w*.5,ey-op*1.1,ex+w,ey-.1,'C',ex+w*.45,ey+lo,ex-w*.5,ey+lo*1.02,ex-w,ey+.15,'Z'];
    if(!P.blink){gP(c,eye);c.fillStyle='#ded5cf';c.fill();
      gIn(c,eye,()=>{c.fillStyle=F.iris;c.beginPath();c.arc(ex+lk,ey+.05,.98,0,TAU);c.fill();
        c.fillStyle=rgba('#8a5a40',.55);c.beginPath();c.arc(ex+lk,ey+.05,.98,.2,Math.PI-.2);c.arc(ex+lk,ey+.05,.62,Math.PI-.2,.2,true);c.fill();
        c.strokeStyle=rgba('#1a0e0c',.85);c.lineWidth=.2;c.beginPath();c.arc(ex+lk,ey+.05,.98,0,TAU);c.stroke();
        c.fillStyle='#0a0607';c.beginPath();c.arc(ex+lk,ey+.05,.42,0,TAU);c.fill();
        c.fillStyle=rgba(ss,.75);c.fillRect(ex-w-1,ey-3,2*w+2,3-op*.62);
        c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(ex+lk+.3,ey-.26,.19,0,TAU);c.fill();});}
    // верхнее веко: линия густеет к внешнему углу и уходит в стрелку (ресницы — этой линией, не штрихами)
    const xi=ex-k*w,xo=ex+k*w,yi=k>0?ey+.15:ey-.1,yo=k>0?ey-.1:ey+.15;
    const top=t=>[lp(xi,xo,t),ey-op*1.08*(1-Math.pow(2*t-1,2))-.08+(1-t)*(yi-ey)+t*(yo-ey)];
    const pts=[];for(let i=0;i<=10;i++)pts.push(top(i/10));
    const th=t=>.1+.38*t*t;c.fillStyle=S.ol;c.beginPath();
    pts.forEach((p,i)=>{const t=i/10;i?c.lineTo(p[0],p[1]-th(t)):c.moveTo(p[0],p[1]-th(t));});
    const wx=xo+k*1.05,wy=yo-.7;c.lineTo(wx,wy);
    for(let i=10;i>=0;i--){const p=pts[i];c.lineTo(p[0],p[1]+.12);}c.closePath();c.fill();
    gLine(c,S,['M',ex-w*.82,ey-op-.74,'C',ex-w*.2,ey-op-1.14,ex+w*.4,ey-op-1.14,ex+w*.9,ey-op-.64],.36,rgba(sd,.7));
    if(!P.blink){gLine(c,S,['M',ex-w*.5,ey+lo*.98,'C',ex,ey+lo*1.14,ex+w*.5,ey+lo*1.04,ex+w*.92,ey+lo*.52],.3,rgba(sd,.6));
      gLine(c,S,['M',xo-k*w*.42,ey+lo*.95,'C',xo-k*w*.2,ey+lo*.85,xo,ey+lo*.6,xo+k*.2,ey+.1],.42,rgba(S.ol,.55));}});
  // нос: спинка светом, тень сбоку короче, ноздри
  gLine(c,S,['M',-.25,-12,'C',-.3,-10.4,-.35,-9,-.3,-7.8],.35,rgba(F.hi,.7));
  c.fillStyle=rgba(ss,.4);gP(c,['M',.7,-9.4,'C',.95,-8.4,1.2,-7.7,1.45,-7.1,'C',1.25,-6.85,1,-6.78,.78,-6.82,'C',.75,-7.6,.72,-8.6,.6,-9.2,'Z']);c.fill();
  c.fillStyle=rgba(sd,.7);gP(c,['M',-1,-6.35,'C',-.35,-5.95,.65,-5.95,1.2,-6.3,'C',.6,-5.75,-.4,-5.75,-1,-6.35,'Z']);c.fill();
  gLine(c,S,['M',-1.15,-6.75,'C',-.85,-6.35,-.45,-6.25,-.1,-6.4],.45,rgba(S.ol,.6));gLine(c,S,['M',.55,-6.4,'C',.9,-6.25,1.25,-6.4,1.35,-6.8],.4,rgba(S.ol,.45));
  c.fillStyle='rgba(255,240,235,.35)';c.beginPath();c.ellipse(-.2,-7.4,.45,.3,0,0,TAU);c.fill();
  // губы; «soft» — лёгкая усмешка уголком
  const m=P.mouth||0,sm=emo==='smirk'?1:emo==='soft'?.45:0,cy=-3.45,cd=emo==='cold'?.15:emo==='angry'?.2:-.12;
  if(m>.05){const h=.45+m*1.45;gP(c,['M',-1.95,cy,'C',-1,cy-.3,1,cy-.3,1.95,cy-.05,'C',1.1,cy+h,-1.1,cy+h,-1.95,cy,'Z']);c.fillStyle='#3a1a20';c.fill();
    c.fillStyle='#eee5de';gP(c,['M',-1.3,cy-.08,'C',-.4,cy-.25,.5,cy-.25,1.3,cy-.04,'L',1.2,cy+.28,'C',.4,cy+.14,-.5,cy+.14,-1.3,cy+.28,'Z']);c.fill();}
  const up=['M',-2.2,cy+cd,'C',-1.55,cy-.6,-.75,cy-1.05,-.12,cy-.72,'C',.35,cy-1.05,1.2,cy-.6,2.2,cy+cd-sm*.55,'C',1.1,cy-.02,-1.1,cy-.02,-2.2,cy+cd,'Z'];
  gP(c,up);c.fillStyle=F.lipS;c.fill();
  const ly=cy+(m>.05?.45+m*1.45:0);
  const lw=['M',-1.85,ly+cd*.4,'C',-1.1,ly+1.42,1.1,ly+1.48,1.9,ly+cd*.4-sm*.4,'C',.9,ly+.18,-.9,ly+.18,-1.85,ly+cd*.4,'Z'];gP(c,lw);c.fillStyle=F.lip;c.fill();
  c.fillStyle=rgba(F.lipS,.35);gP(c,['M',.2,ly+.25,'C',.9,ly+.3,1.5,ly+.2,1.85,ly+cd*.4-sm*.4,'C',1.2,ly+1.1,.6,ly+1.3,.2,ly+1.35,'Z']);c.fill();
  c.fillStyle=rgba(F.lipH,.75);c.beginPath();c.ellipse(-.5,ly+.62,.6,.2,-.05,0,TAU);c.fill();
  gLine(c,S,['M',-2.2,cy+cd,'C',-1,cy-.1,1,cy-.1,2.2,cy+cd-sm*.55],.55,rgba(S.ol,.85));
  if(sm)gLine(c,S,['M',2.2,cy-.55*sm-.1,'C',2.45,cy-.35*sm,2.55,cy,2.4,cy+.3],.3,rgba(sd,.75*sm));
  c.restore();}

function y3Bust(c,S,P){const F=Y3F,ty=P.ty||46,dx=P.dx||0,v=P.hair||'A';
  // капюшон сзади за шеей (без меха)
  const hood=['M',-11.6,8.6,'C',-12.2,3.6,-8.6,.6,-4.8,1,'L',4.8,1,'C',8.6,.6,12.2,3.6,11.6,8.6,'Z'];
  gP(c,hood);c.fillStyle=F.coatS;c.fill();gIn(c,hood,()=>{c.fillStyle=F.coatD;gP(c,['M',.5,-2,'L',14,-2,'L',14,10,'L',.5,10,'Z']);c.fill();});gP(c,hood);gInk(c,S,null,.8);
  y3HairBack(c,S,F,v);
  c.save();c.scale(.76,1);gTorsoN(c,S,{F,ty,rimDx:-1},{c:F.coat,s:F.coatS,d:F.coatD});c.restore();
  // складки на плечах, молния с бегунком, карман
  gLine(c,S,['M',-14.4,12,'C',-12.6,13.4,-11.4,15.6,-11,18.4],.42,rgba(F.coatD,.85));gLine(c,S,['M',13.6,12.6,'C',12,14,11.2,16,10.8,18.6],.42,rgba(F.coatD,.9));
  gLine(c,S,['M',-9.5,22,'C',-8.8,28,-9.2,34,-10.2,ty],.4,rgba(F.coatD,.7));
  gLine(c,S,['M',.9,15.6,'L',1.2,ty+3],.7,rgba(F.coatD,.95));gLine(c,S,['M',.4,15.6,'L',.7,ty+3],.3,rgba('#8a8c66',.6));
  c.fillStyle='#b9b49a';gP(c,['M',.4,18.4,'L',1.8,18.4,'L',1.9,21.2,'L',.5,21.2,'Z']);c.fill();c.strokeStyle=S.ol;c.lineWidth=.3*S.lw/S.s;c.stroke();
  gLine(c,S,['M',-12.4,32,'L',-5.6,31.4],.45,rgba(F.coatD,.85));
  const top=['M',-4.6,3.4,'C',-2,5.4,2,5.4,4.6,3.4,'L',5.6,10.6,'L',3.6,15.6,'L',-3.6,15.6,'L',-5.6,10.6,'Z'];gP(c,top);gInk(c,S,F.top,.7);
  gIn(c,top,()=>{c.fillStyle=F.topS;gP(c,['M',.6,2,'L',8,2,'L',8,16,'L',.4,16,'Z']);c.fill();
    c.strokeStyle=rgba('#2e2e3a',.9);c.lineWidth=.3;[5.6,6.6,7.6].forEach(y=>{c.beginPath();c.moveTo(-4.2,y);c.quadraticCurveTo(0,y+1.2,4.2,y);c.stroke();});});
  const colL=['M',-4.8,3,'C',-6.8,3.2,-8.2,5,-8.6,7.6,'L',-6,15.8,'L',-3.6,15.6,'L',-5.6,10.6,'Z'];
  gP(c,colL);gInk(c,S,F.coat,.8);gP(c,gMir(colL));gInk(c,S,F.coatS,.8);
  const neck=['M',-3.4,-2.2,'C',-3.5,0,-3.6,1.6,-3.9,3.8,'C',-2,4.8,2,4.8,3.9,3.8,'C',3.6,1.6,3.5,0,3.4,-2.2,'Z'];gP(c,neck);c.fillStyle=F.sk;c.fill();
  gIn(c,neck,()=>{c.fillStyle=F.ss;gP(c,['M',-5,-3,'L',5,-3,'L',5,.6,'C',2,1.8,-2,1.8,-5,.6,'Z']);c.fill();c.fillStyle=rgba(F.ss,.9);gP(c,['M',1.2,0,'L',5,0,'L',5,6,'L',1.6,6,'Z']);c.fill();});
  gP(c,neck);gInk(c,S,null,.75);
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  y3Head(c,S,P);y3HairFront(c,S,F,v,dx);c.restore();}

function y3Draw(c,x,y,s,P){c.save();c.translate(x,y);c.scale(s,s);y3Bust(c,{...YS,s},P);c.restore();}

CLIP.draw=function(c,t){
  if(Y3T==='vadim'){c.drawImage(yBar(),-50,-50);const SM=13.5;
    c.save();c.translate(200,1030);c.scale(SM,SM);gvMishaN(c,{...YS,s:SM},{F:{sk:'#bd9d93',ss:'#735c69',sd:'#4b3d4b',rim:'#ffd2a8'},dx:1.1,tilt:.04,ty:52});c.restore();
    c.save();c.translate(880,1040);c.scale(SM,SM);gvVadimN(c,{...YS,s:SM},{F:{sk:'#c4a395',ss:'#785f6e',sd:'#4f404d',rim:'#ffd2a8'},dx:-1.4,tilt:-.05,ty:52});c.restore();
    y3Draw(c,540,1110,SM,{dx:.3,look:.1,ty:46,hair:'A'});
    c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Миша · Юля v3 · Вадим — один свет',540,80);return;}
  c.drawImage(yBar(),-50,-50);
  // сверху v2 и v3 рядом
  c.save();c.beginPath();c.rect(0,120,540,1080);c.clip();y2Draw(c,270,760,15.5,{dx:.35,emo:'',look:.08,ty:46,hair:'A'});c.restore();
  c.save();c.beginPath();c.rect(540,120,540,1080);c.clip();y3Draw(c,810,760,15.5,{dx:.35,look:.08,ty:46,hair:'A'});c.restore();
  c.fillStyle='rgba(8,8,12,.6)';c.fillRect(538,120,4,1080);
  c.font='800 34px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('v2',270,170);c.fillText('v3',810,170);
  c.fillStyle='rgba(8,8,12,.8)';c.fillRect(0,1210,1080,710);
  const cell=(x,y,P,name)=>{c.save();c.beginPath();c.rect(x-170,y-215,340,330);c.clip();c.drawImage(yBar(),-50,-50);y3Draw(c,x,y,9.6,{ty:46,...P});c.restore();
    c.font='800 26px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText(name,x,y+150);};
  cell(185,1465,{hair:'A',dx:-.5,look:-.2},'A · прямые, чёлка');cell(540,1465,{hair:'B',dx:.6,look:.25},'B · за ухо');cell(895,1465,{hair:'C',dx:0},'C · хвост');
  cell(185,1800,{hair:'A',emo:'cold',dx:.4},'холодно');cell(540,1800,{hair:'A',mouth:.65,dx:.2,emo:''},'говорит');cell(895,1800,{hair:'A',emo:'angry',mouth:.35,dx:-.3},'злится');
  c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Юля · nightB v3',540,80);
};
