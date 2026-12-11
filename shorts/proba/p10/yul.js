// Юля в nightB (11.12; Андрей: «nightB лучше… сделай тест Юлю в nightB»).
// Та же система, что у Миши и Вадима (gv11.js): плоские тона, жёсткая тень справа, холодный/тёплый контровой, тонкий контур;
// голова — копия gHeadN с женскими параметрами (уже челюсть, без клиньев на скулах и носогубок, нос — тонкая грань,
// глаза крупнее с толстым верхним веком и «стрелкой», брови тонкие дугой, губы полнее с бликом), волосы — тёмные прямые
// ниже плеч, парка оливковая с мехом капюшона. Ракурсы — только анфас и лёгкий поворот (dx), без профиля.
//   лист:   node render.mjs yul sheet <папка> shots 0
//   ролик:  N=180 NW=4 node render.mjs yul - out.mp4   (бар; «Слабый. Жадный. Высокомерный.»)
const YST=Q.get('style');
CLIP.init=async()=>{};CLIP.fonts=['900 60px Rub','800 60px Rub'];
const ycl=(v,a,b)=>v<a?a:v>b?b:v,yio=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,yrp=(t,a,b)=>ycl((t-a)/(b-a),0,1);
const YF={sk:'#caa294',ss:'#7c5f6b',sd:'#4f3e4c',rim:'#ffd2a8',lip:'#a65f63',lipS:'#7a3f48',hair:'#1f1719',hair2:'#2f2326',hairHi:'#5a4444',
  coat:'#5a5c3e',coatS:'#3c3d28',coatD:'#25261a',fur:'#8b7c63',furS:'#5e523f',top:'#1d1d24'};
const YHEAD=['M',-2.1,.1,'L',2.1,.1,'C',3.9,-.1,5.6,-1.6,6.7,-3.6,'C',7.7,-5.6,8.2,-7.8,8.4,-10.2,'C',8.6,-13,8.5,-15.4,8.2,-17.4,'C',7.6,-22,4.3,-24.4,0,-24.4,'C',-4.3,-24.4,-7.6,-22,-8.2,-17.4,'C',-8.5,-15.4,-8.6,-13,-8.4,-10.2,'C',-8.2,-7.8,-7.7,-5.6,-6.7,-3.6,'C',-5.6,-1.6,-3.9,-.1,-2.1,.1,'Z'];

// волосы за головой (до плеч) и спереди (пробор, пряди закрывают виски)
function yHairBack(c,S,F,dx){const hb=['M',-9.6,-16,'C',-11,-22.8,-6.4,-27.2,0,-27.2,'C',6.4,-27.2,11,-22.8,9.6,-16,'C',10.4,-8,11.6,2,12.6,11,'C',13,15,11,17.4,8,17.2,'L',-8,17.2,'C',-11,17.4,-13,15,-12.6,11,'C',-11.6,2,-10.4,-8,-9.6,-16,'Z'];
  gP(c,hb);c.fillStyle=F.hair;c.fill();gIn(c,hb,()=>{c.fillStyle=F.hair2;gP(c,['M',2,-30,'L',16,-30,'L',16,20,'L',7,20,'C',9,6,8.6,-8,5,-18,'Z']);c.fill();});
  gRim(c,S,hb,F.rim,-.5,.3,0,.7);gP(c,hb);gInk(c,S,null,.9);}
function yHairFront(c,S,F,dx){const o=dx*.5;
  const L=['M',.4+o,-26,'C',-5.2,-26,-9.6,-22.4,-9.4,-15.4,'C',-9.4,-9,-9.8,-2,-11.6,4.4,'C',-10.8,4.6,-10,4.2,-9.4,3.6,'C',-8.8,-.6,-8.5,-5.8,-8.4,-10.4,'C',-8.2,-14.2,-6.8,-17.6,-3.4,-19.8,'C',-1.8,-20.8,-.3,-21.3,.4+o,-21.7,'Z'];
  const R=['M',.4+o,-26,'C',6,-26,9.8,-22.4,9.6,-15.4,'C',9.6,-9,10,-2,11.8,4.4,'C',11,4.6,10.2,4.2,9.6,3.6,'C',9,-.6,8.7,-5.8,8.5,-10.4,'C',8.3,-14.2,7,-17.6,3.8,-19.8,'C',2.4,-20.8,1.2,-21.3,.4+o,-21.7,'Z'];
  gP(c,L);c.fillStyle=F.hair;c.fill();gRim(c,S,L,F.rim,-.45,.2,0,.75);gP(c,L);gInk(c,S,null,.9);
  gP(c,R);c.fillStyle=F.hair2;c.fill();gP(c,R);gInk(c,S,null,.9);
  gLine(c,S,['M',-1.4+o,-24.6,'C',-4.8,-23.6,-7,-20.6,-7.8,-16.2],.5,rgba(F.hairHi,.9));gLine(c,S,['M',-3.2+o,-22.8,'C',-5.6,-21,-6.8,-18.4,-7.2,-15.2],.35,rgba(F.hairHi,.7));
  gLine(c,S,['M',-9.2,-12,'C',-9.3,-6,-9.8,-1,-10.8,3],.35,rgba(F.hairHi,.6));}

// голова: логика gHeadN, женские черты. P: dx, open, look, emo ('', 'cold', 'smirk'), mouth (0..1 — открыт), blink
function yHead(c,S,P){const F=YF,sk=F.sk,ss=F.ss,sd=F.sd,dx=P.dx||0,head=YHEAD,emo=P.emo||'';
  const ear=['M',8.1,-14.6,'C',10.2,-15.6,10.6,-11.6,9.9,-9.8,'C',9.4,-8.4,8.7,-8.2,8.1,-8.6,'Z'];gP(c,ear);gInk(c,S,ss,.8);gP(c,gMir(ear));gInk(c,S,sk,.8);
  gP(c,head);c.fillStyle=sk;c.fill();
  gIn(c,head,()=>{
    c.fillStyle=ss;gP(c,['M',12,-28,'L',1.3+dx*.6,-28,'L',1.5+dx,-17,'L',.9+dx,-13.4,'L',1.6+dx,-9,'L',3.2+dx,-6.6,'L',3.4+dx*.5,-3.6,'L',1.8,1,'L',12,1,'Z']);c.fill();
    c.fillStyle=sd;gP(c,['M',12,-28,'L',6.8,-28,'L',7.2,-18,'L',6.8,-11,'L',6.9,-5,'L',5,1,'L',12,1,'Z']);c.globalAlpha=.45;c.fill();c.globalAlpha=1;
    // глазницы — мягче, чем у мужчин
    [-1,1].forEach(k=>{c.fillStyle=rgba(ss,k<0?.45:.3);gP(c,['M',k*1.4+dx,-14.2,'C',k*3+dx,-15,k*5.6+dx,-14.8,k*6.6+dx,-13.2,'C',k*5.4+dx,-12.2,k*3+dx,-12,k*1.5+dx,-12.4,'Z']);c.fill();});
    // румянец светлой стороны — едва-едва, и тень под нижней губой
    c.fillStyle=rgba('#c9837c',.08);c.beginPath();c.ellipse(-4.8+dx*.3,-7.2,2.4,1.3,0,0,TAU);c.fill();
    c.fillStyle=rgba(ss,.55);gP(c,['M',-1.6+dx,-1.9,'C',-.4+dx,-1.3,1.2+dx,-1.3,2+dx,-1.9,'C',1.4+dx,-.9,-.6+dx,-.8,-1.6+dx,-1.9,'Z']);c.fill();
    // тень от волос на лбу и висках
    c.fillStyle=rgba(sd,.5);gP(c,['M',-9,-25,'L',9,-25,'L',8,-21.2,'C',5,-22.6,2,-22.6,0,-22,'C',-2.4,-22.6,-5.4,-22.4,-8.2,-20.6,'Z']);c.fill();
  });
  gRim(c,S,head,F.rim,-.42,.38,0,.75);
  gP(c,head);gInk(c,S,null,.9);
  c.save();c.translate(dx,0);
  // брови: тонкие дугой; холод — ниже и прямее
  const by=emo==='cold'?-14.5:-15,arch=emo==='cold'?.25:.7;
  [-1,1].forEach(k=>{const up=emo==='smirk'&&k>0?-.5:0;
    gP(c,['M',k*1.6,by+.4+up*.3,'C',k*3.2,by-arch+up,k*5,by-arch*.9+up,k*6.3,by+.2+up,'C',k*5,by-arch*.35+up,k*3.2,by-arch*.4+up,k*1.6,by+.85+up*.3,'Z']);c.fillStyle='#2a1f22';c.fill();});
  // глаза: крупнее, толстое верхнее веко и «стрелка», ресницы штрихом
  const op=(P.blink?.06:(P.open??(emo==='cold'?.5:.72))),bl=P.blink;
  [-1,1].forEach(k=>{const ex=k*3.6,ey=-11.3,w=1.75*(k*dx>0?.9:1),lo=.5,lk=P.look||0;
    const eye=['M',ex-w,ey+.1,'C',ex-w*.45,ey-op,ex+w*.5,ey-op*1.02,ex+w,ey-.05,'C',ex+w*.45,ey+lo,ex-w*.45,ey+lo,ex-w,ey+.1,'Z'];
    if(!bl){gP(c,eye);c.fillStyle='#ddd6d0';c.fill();
      gIn(c,eye,()=>{c.fillStyle='#3a2a26';c.beginPath();c.arc(ex+lk,ey+.05,.78,0,TAU);c.fill();c.fillStyle='#0a0809';c.beginPath();c.arc(ex+lk,ey+.05,.36,0,TAU);c.fill();
        c.fillStyle=rgba(ss,.85);c.fillRect(ex-w-1,ey-2.6,2*w+2,2.6-op*.6);c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(ex+lk+.26,ey-.16,.14,0,TAU);c.fill();});}
    // верхнее веко — толстая линия со «стрелкой» наружу
    const ox=k>0?ex+w:ex-w;
    gLine(c,S,['M',ex-w-.1,ey+.12,'C',ex-w*.45,ey-op-.1,ex+w*.5,ey-op*1.02-.1,ex+w+.1,ey-.02],1.35);
    gLine(c,S,['M',ox,ey+(k>0?-.02:.12),'L',ox+k*.75,ey-.55],1.05);
    // складка века
    gLine(c,S,['M',ex-w*.8,ey-op-.6,'C',ex-w*.2,ey-op-1,ex+w*.4,ey-op-1,ex+w*.9,ey-op-.5],.4,rgba(sd,.8));
    if(!bl)gLine(c,S,['M',ex-w*.6,ey+lo*.95,'C',ex-w*.1,ey+lo*1.12,ex+w*.3,ey+lo*1.1,ex+w*.7,ey+lo*.8],.3,rgba(sd,.6));});
  // нос: только тонкая грань и тень под кончиком
  c.fillStyle=rgba(F.ss,.8);gP(c,['M',.5,-12.6,'C',.9,-10.6,1.4,-8.8,1.9,-7.4,'C',1.7,-6.9,1.3,-6.7,.9,-6.8,'C',.8,-8,.6,-9.8,.35,-11.2,'Z']);c.fill();
  c.fillStyle=rgba(F.sd,.75);gP(c,['M',-1.1,-6.4,'C',-.4,-5.95,.7,-5.95,1.3,-6.35,'C',.6,-5.7,-.4,-5.7,-1.1,-6.4,'Z']);c.fill();
  gLine(c,S,['M',-1.2,-6.9,'C',-.8,-6.4,-.3,-6.3,.1,-6.45],.5,rgba(S.ol,.6));
  // губы: верхняя «луком», нижняя полнее с бликом; рот открывается по P.mouth
  const m=P.mouth||0,sm=emo==='smirk'?1:0,cy=-3.55;
  if(m>.05){const h=.5+m*1.5;gP(c,['M',-2.1,cy,'C',-1,cy-.35,1,cy-.35,2.1,cy-.05,'C',1.2,cy+h,-1.2,cy+h,-2.1,cy,'Z']);c.fillStyle='#3a1b20';c.fill();
    c.fillStyle='#e6ddd6';gP(c,['M',-1.4,cy-.1,'C',-.4,cy-.3,.6,cy-.3,1.4,cy-.05,'L',1.3,cy+.3,'C',.4,cy+.15,-.5,cy+.15,-1.4,cy+.3,'Z']);c.fill();}
  const up=['M',-2.3,cy+.05,'C',-1.6,cy-.55,-.8,cy-1.05,-.15,cy-.7,'C',.3,cy-1.05,1.2,cy-.6,2.3,cy-.15-sm*.5,'C',1.2,cy-.05,-1.1,cy-.05,-2.3,cy+.05,'Z'];
  gP(c,up);c.fillStyle=F.lipS;c.fill();
  const lowY=cy+(m>.05?.5+m*1.5:0);
  const lw=['M',-2,lowY,'C',-1.2,lowY+1.35,1.2,lowY+1.4,2.1,lowY-.05-sm*.4,'C',1,lowY+.2,-1,lowY+.2,-2,lowY,'Z'];gP(c,lw);c.fillStyle=F.lip;c.fill();
  c.fillStyle='rgba(255,235,230,.5)';c.beginPath();c.ellipse(-.5,lowY+.55,.6,.18,0,0,TAU);c.fill();
  gLine(c,S,['M',-2.3,cy+.05,'C',-1,cy-.12,1,cy-.12,2.3,cy-.15-sm*.5],.6,rgba(S.ol,.85));
  if(sm)gLine(c,S,['M',2.3,cy-.65,'C',2.6,cy-.4,2.7,cy,2.5,cy+.4],.35,rgba(sd,.8));
  c.restore();}

// по пояс: парка с мехом, тёмный верх, шея
function yBust(c,S,P){const F=YF,ty=P.ty||46,dx=P.dx||0;
  c.save();c.translate(0,0);yHairBack(c,S,F,dx);c.restore();
  c.save();c.scale(.84,1);gTorsoN(c,S,{F,ty,rimDx:-1},{c:F.coat,s:F.coatS,d:F.coatD});c.restore();
  // молния и складки парки
  gLine(c,S,['M',1,18,'L',1.4,ty+3],.5,rgba(F.coatD,.9));gLine(c,S,['M',-12,24,'C',-11,30,-11.4,36,-12.6,ty],.4,rgba(F.coatD,.7));
  // тёмный верх в вырезе
  gP(c,['M',-5,4.6,'C',-2,7.6,2,7.6,5,4.6,'L',4,11,'L',-4,11,'Z']);gInk(c,S,F.top,.7);
  const neck=['M',-4.7,-2.6,'C',-4.8,0,-5,2.4,-5.2,4.6,'C',-2.6,6,2.6,6,5.2,4.6,'C',5,2.4,4.8,0,4.7,-2.6,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();
  gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-6,1,'C',-3,2.6,-1,3,0,3,'L',0,8,'L',-6,8,'Z']);c.fill();c.fillStyle=rgba(F.sd,.7);gP(c,['M',-6,-3,'L',6,-3,'L',6,1.6,'C',2,3,-2,3,-6,1.6,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  // мех капюшона: кольцо вокруг шеи, край гребешками
  const fur=[],N=22;for(let i=0;i<=N;i++){const a=Math.PI+i/N*Math.PI*1.0,x=Math.cos(a)*13.4,y=8.4+Math.sin(a)*-6.2;fur.push(i?'L':'M',x+(i%2?Math.cos(a)*.9:0),y+(i%2?-Math.sin(a)*.6:0));}
  for(let i=N;i>=0;i--){const a=Math.PI+i/N*Math.PI,x=Math.cos(a)*6.6,y=5.6+Math.sin(a)*-2.6;fur.push('L',x,y);}fur.push('Z');
  // нижний край меха — спереди, ниже шеи
  const furF=['M',-13.4,8.4,'C',-12,13.2,-8,14.4,-5,12.4,'C',-3,11.2,-1.4,10.8,0,10.8,'C',1.4,10.8,3,11.2,5,12.4,'C',8,14.4,12,13.2,13.4,8.4,'C',10,10.4,7,10.2,5,8.4,'C',2.6,7.2,-2.6,7.2,-5,8.4,'C',-7,10.2,-10,10.4,-13.4,8.4,'Z'];
  for(const sh of [fur,furF]){gP(c,sh);c.fillStyle=F.fur;c.fill();gIn(c,sh,()=>{c.fillStyle=F.furS;gP(c,['M',.5,-2,'L',16,-2,'L',16,16,'L',.5,16,'Z']);c.fill();
    c.strokeStyle=rgba('#c9b998',.5);c.lineWidth=.3;for(let i=0;i<34;i++){const u=i/33,x=-12.6+u*25.2,y=8+Math.sin(u*Math.PI)*-3.6+(i%3)*.6;c.beginPath();c.moveTo(x,y);c.lineTo(x+(x<0?-.6:.6),y+1.2);c.stroke();}});
    gRim(c,S,sh,F.rim,-.4,.3,0,.6);gP(c,sh);gInk(c,S,null,.8);}
  c.save();c.translate(0,2);c.rotate(P.tilt||0);c.translate(0,-2);
  yHead(c,S,P);yHairFront(c,S,YF,dx);c.restore();}

// ---------- фон: бар — полки с бутылками в расфокусе, тёплый свет, розовый неон ----------
let YBG=null;
function yBar(){if(YBG)return YBG;const g=mk(1180,2020),c=g.getContext('2d'),R=rng(5);
  c.fillStyle='#17121a';c.fillRect(0,0,1180,2020);
  for(let s=0;s<4;s++){const y=330+s*300;c.fillStyle='#2a1d1f';c.fillRect(0,y,1180,16);c.fillStyle='rgba(255,190,120,.25)';c.fillRect(0,y-6,1180,6);
    for(let i=0;i<18;i++){const x=20+i*64+R()*16,h=120+R()*90,w=30+R()*14,cols=['#5b2f1d','#2f4a2c','#6b5a2a','#33283f','#7a3a24'];c.fillStyle=cols[(R()*5)|0];c.fillRect(x,y-h,w,h);c.fillRect(x+w*.33,y-h-40,w*.34,44);
      c.fillStyle='rgba(255,220,170,.5)';c.fillRect(x+4,y-h+8,5,h-20);}}
  c.fillStyle='rgba(255,60,150,.55)';c.font='900 120px Rub';c.textAlign='center';c.fillText('VELVET',820,200);
  c.filter='blur(16px)';c.drawImage(g,0,0);c.filter='none';
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,250,420,0,520,[[0,'rgba(255,170,90,.55)'],[1,'rgba(255,170,90,0)']]);c.fillRect(0,0,1180,2020);
  c.fillStyle=RG(c,880,240,0,420,[[0,'rgba(255,60,150,.35)'],[1,'rgba(255,60,150,0)']]);c.fillRect(0,0,1180,2020);c.restore();
  c.fillStyle=LG(c,0,1100,0,2020,[[0,'rgba(10,8,12,0)'],[1,'rgba(10,8,12,.8)']]);c.fillRect(0,0,1180,2020);
  YBG=g;return g;}
function ySub(c,a,b){c.font='900 78px Rub';c.textAlign='center';c.lineJoin='round';c.lineWidth=12;c.strokeStyle='rgba(8,8,12,.85)';
  const y=1520;c.strokeText(a,540,y);c.fillStyle='#fff';c.fillText(a,540,y);if(b){c.strokeText(b,540,y+92);c.fillStyle='#ff4fa0';c.fillText(b,540,y+92);}}

const YS={ol:'#0c0f17',lw:2.3,flat:true};
function yDraw(c,x,y,s,P){c.save();c.translate(x,y);c.scale(s,s);yBust(c,{...YS,s},P);c.restore();}
function yWords(t){const W=[[.35,1.15,'СЛАБЫЙ.'],[1.45,2.25,'ЖАДНЫЙ.'],[2.55,3.6,'ВЫСОКОМЕРНЫЙ.']];for(const w of W)if(t>=w[0]&&t<w[1]+.5)return w;return null;}
function yMouth(t){const W=[[.35,.95],[1.45,2.05],[2.55,3.4]];for(const [a,b] of W)if(t>a&&t<b)return .35+.35*Math.abs(Math.sin((t-a)*17));return 0;}

CLIP.draw=function(c,t){
  if(YST==='sheet'){
    c.drawImage(yBar(),-50,-50);
    // крупно — анфас в свете бара
    yDraw(c,540,980,24,{dx:.4,emo:'',open:.7,look:.1,ty:46});
    c.fillStyle='rgba(8,8,12,.75)';c.fillRect(0,1470,1080,450);
    const row=[['холодно','cold',-.6,0,.4],['говорит','',.6,.6,0],['усмешка','smirk',-.3,0,.3]];
    row.forEach(([n,emo,dx,m,lk],i)=>{const x=190+i*350;c.save();c.beginPath();c.rect(x-165,1490,330,330);c.clip();c.drawImage(yBar(),-50,-50);
      yDraw(c,x,1720,10.5,{dx,emo,mouth:m,look:lk,ty:46});c.restore();
      c.font='800 30px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText(n,x,1870);});
    c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Юля · nightB',540,80);
    return;}
  if(YST==='vadim'){// рядом с Вадимом — одна система
    c.drawImage(yBar(),-50,-50);
    c.save();c.translate(730,1040);c.scale(15.5,15.5);const S={...YS,s:15.5};gvVadimN(c,S,{F:{sk:'#c4a395',ss:'#785f6e',sd:'#4f404d',rim:'#ffd2a8'},dx:-1.4,tilt:-.05,ty:50});c.restore();
    yDraw(c,330,1060,16.5,{dx:1,emo:'cold',look:.5,ty:50});
    c.font='900 40px Rub';c.textAlign='center';c.fillStyle='#fff';c.fillText('Юля и Вадим · один свет',540,80);return;}
  // ролик 6 с: бар, Юля говорит «Слабый. Жадный. Высокомерный.», камера чуть наезжает
  const k=yio(yrp(t,0,6)),z=1+.08*k,sh=Math.sin(t*.7)*6;
  c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  c.drawImage(yBar(),-50+sh,-50);
  const bl=[1.1,3.9,5.2].some(b=>Math.abs(t-b)<.07);
  const emo=t>4.2?'smirk':(t>.3?'cold':''),tilt=Math.sin(t*1.3)*.02+(t>2.5&&t<3.6?.03:0);
  yDraw(c,540,1000+Math.sin(t*1.6)*2,24,{dx:.4+Math.sin(t*.8)*.3,emo,mouth:yMouth(t),blink:bl,look:t>4.2?-.3:.15,tilt,ty:46});
  c.restore();
  // передний план: край бокала в расфокусе
  c.save();c.filter='blur(18px)';c.fillStyle='rgba(220,235,255,.18)';c.fillRect(880,1180,260,800);c.fillStyle='rgba(255,200,140,.35)';c.fillRect(900,1500,220,300);c.filter='none';c.restore();
  c.fillStyle=RG(c,540,900,350,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.55)']]);c.fillRect(0,0,1080,1920);
  const w=yWords(t);if(w)ySub(c,w[2],'');
};
