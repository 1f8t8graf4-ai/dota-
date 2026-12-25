/* «Александр» v8.2 — блок 2 из 505 (0:00–0:07): Александр со спины заново, счётчики ровные, без лишних копий и счётчика не в той сцене. */
// ---- Александр со спины крупно: широкие плечи, плащ со складками на ветру, шлем с красным гребнем, меч у бедра, поножи ----
function heroBack8(c,x,gy,k,t,o={}){const u=k*.215,sy=gy-1.45*k,w=Math.sin(t*1.6),w2=Math.sin(t*2.3+1),sd=(LT&&LT.x>0)?1:-1;
  c.save();c.translate(x,sy);c.scale(u,u);c.lineJoin='round';c.lineCap='round';
  const skin='#d9a070',skD='#a8683e',red='#a8161e',redD='#6a0a12',redL='#c8303a',brz='#b88a3a',brzD='#7a5420',brzL='#e8c070';
  const sh=(col,f)=>{c.fillStyle=col;c.beginPath();f();c.fill();};
  // ноги и поножи
  for(const s of [-1,1]){const lx=s*.42;sh(s===sd?skin:skD,()=>{c.moveTo(lx-.22,3.4);c.lineTo(lx+.22,3.4);c.lineTo(lx+.2,5.3);c.lineTo(lx-.2,5.3);});
    sh(s===sd?brz:brzD,()=>{c.moveTo(lx-.22,5.15);c.quadraticCurveTo(lx,5.05,lx+.22,5.15);c.lineTo(lx+.17,7.6);c.lineTo(lx-.17,7.6);c.closePath();});
    c.strokeStyle=brzL;c.lineWidth=.03;c.beginPath();c.moveTo(lx+s*.12,5.25);c.lineTo(lx+s*.09,7.4);c.stroke();}
  // руки по бокам (за краем плаща): плечо, наруч, кулак
  for(const s of [-1,1]){const a=[s*1.12,.35],e=[s*1.3,1.72+.02*w],h=[s*1.24,2.95];c.strokeStyle=s===sd?skin:skD;c.lineWidth=.42;c.beginPath();c.moveTo(...a);c.quadraticCurveTo(e[0]+s*.04,e[1],h[0],h[1]);c.stroke();
    c.strokeStyle=s===sd?brz:brzD;c.lineWidth=.46;c.beginPath();c.moveTo(lp(e[0],h[0],.35),lp(e[1],h[1],.35));c.lineTo(lp(e[0],h[0],.8),lp(e[1],h[1],.8));c.stroke();
    sh(s===sd?skin:skD,()=>{c.ellipse(h[0],h[1]+.15,.2,.24,0,0,TAU);});}
  // меч в ножнах у левого бедра: рукоять с навершием видна у края плаща, ножны ниже
  {c.save();c.translate(-1.0,2.2);c.rotate(.42);sh('#3a2014',()=>{c.rect(-.1,.3,.2,2.1);});sh(brz,()=>{c.rect(-.12,2.3,.24,.22);});sh(brz,()=>{c.rect(-.32,0,.64,.1);});sh('#4a2a18',()=>{c.rect(-.06,-.45,.12,.45);});sh(brzL,()=>{c.arc(0,-.5,.11,0,TAU);});c.restore();}
  // плащ: от плеч до колен, складки, край колышется
  const hem=i=>4.55+.12*Math.sin(t*2.4+i*1.3)+.05*w2;
  const cape=()=>{c.moveTo(-.25,-.22);c.quadraticCurveTo(-.95,-.25,-1.28,.08);c.quadraticCurveTo(-1.42,.4,-1.32,1.0);c.lineTo(-1.5-.06*w,4.4);
    for(let i=0;i<=8;i++){const xx=lp(-1.5-.06*w,1.5+.05*w,i/8);c.lineTo(xx,hem(i)+(i%2?.08:0));}c.lineTo(1.32,1.0);c.quadraticCurveTo(1.42,.4,1.28,.08);c.quadraticCurveTo(.95,-.25,.25,-.22);c.closePath();};
  sh(red,cape);c.save();c.beginPath();cape();c.clip();
  c.fillStyle=LG(c,sd*1.6,0,-sd*1.6,0,[[0,'rgba(255,190,140,.22)'],[.45,'rgba(0,0,0,0)'],[1,'rgba(40,0,10,.38)']]);c.fillRect(-2,-1,4,6);
  for(const [x0,x1,a] of [[-.7,-.95,.5],[-.15,-.25,.42],[.4,.55,.5],[.95,1.15,.38]]){c.fillStyle=rgba('#4a0610',a);c.beginPath();c.moveTo(x0,.6);c.quadraticCurveTo(lp(x0,x1,.5)+.06*w,2.6,x1,4.8);c.lineTo(x1+.16,4.8);c.quadraticCurveTo(lp(x0,x1,.5)+.14+.06*w,2.6,x0+.08,.6);c.closePath();c.fill();}
  for(const [x0,x1] of [[-.45,-.55],[.15,.2],[.7,.85]]){c.strokeStyle=rgba(redL,.6);c.lineWidth=.05;c.beginPath();c.moveTo(x0,.7);c.quadraticCurveTo(lp(x0,x1,.5)+.05*w,2.6,x1,4.7);c.stroke();}
  c.restore();
  // плечи под плащом читаются: фибула и край ткани у шеи
  sh(redD,()=>{c.moveTo(-.55,-.12);c.quadraticCurveTo(0,.12,.55,-.12);c.lineTo(.4,-.24);c.quadraticCurveTo(0,-.08,-.4,-.24);c.closePath();});
  for(const s of [-1,1])sh(brzL,()=>{c.arc(s*.62,-.08,.09,0,TAU);});
  // шея и кудри на затылке
  sh(skD,()=>{c.moveTo(-.26,-.15);c.lineTo(.26,-.15);c.lineTo(.24,-.6);c.lineTo(-.24,-.6);});
  sh('#c9922e',()=>{c.moveTo(-.42,-.62);c.quadraticCurveTo(-.4,-.42,-.22,-.4);c.quadraticCurveTo(0,-.33,.22,-.4);c.quadraticCurveTo(.4,-.42,.42,-.62);c.closePath();});
  c.strokeStyle='#8a5a18';c.lineWidth=.03;for(let i=0;i<6;i++){c.beginPath();c.arc(-.3+i*.12,-.47,.06,0,Math.PI*1.3);c.stroke();}
  // шлем со спины: чаша, назатыльник, гребень, два белых пера
  const hc=[0,-1.12];sh(brzD,()=>{c.moveTo(-.55,-.62);c.quadraticCurveTo(-.62,-.5,-.48,-.5);c.lineTo(.48,-.5);c.quadraticCurveTo(.62,-.5,.55,-.62);c.lineTo(.5,-.8);c.lineTo(-.5,-.8);c.closePath();});
  sh(brz,()=>{c.ellipse(hc[0],hc[1],.56,.6,0,Math.PI*.98,Math.PI*2.02);c.lineTo(.54,-.7);c.lineTo(-.54,-.7);c.closePath();});
  c.save();c.beginPath();c.ellipse(hc[0],hc[1],.56,.6,0,0,TAU);c.clip();c.fillStyle=rgba(brzD,.55);c.fillRect(-sd*.6-(sd>0?0:0),-1.8,sd*.32-(sd>0?0:0)>0?.3:-.3,1.2);c.fillStyle=rgba(brzL,.5);c.beginPath();c.ellipse(sd*.22,-1.38,.12,.2,-.3*sd,0,TAU);c.fill();c.restore();
  c.strokeStyle=brzL;c.lineWidth=.04;c.beginPath();c.moveTo(-.54,-.74);c.quadraticCurveTo(0,-.68,.54,-.74);c.stroke();
  // гребень: держатель и красная щётка, чуть качается
  sh(brzD,()=>{c.rect(-.05,-1.78,.1,.12);});
  {const sw=.05*w;sh(red,()=>{c.moveTo(-.09,-1.66);c.quadraticCurveTo(-.2+sw,-2.05,0+sw,-2.12);c.quadraticCurveTo(.2+sw,-2.05,.09,-1.66);c.closePath();});
    c.strokeStyle=redD;c.lineWidth=.025;for(let i=-2;i<=2;i++){c.beginPath();c.moveTo(i*.03,-1.68);c.lineTo(i*.06+sw,-2.06);c.stroke();}}
  for(const s of [-1,1]){const b=[s*.48,-1.35];c.fillStyle='#f4efe6';c.beginPath();c.moveTo(b[0],b[1]);c.quadraticCurveTo(b[0]+s*.14,b[1]-.38,b[0]+s*.08+.03*w,b[1]-.72);c.quadraticCurveTo(b[0]+s*.0,b[1]-.36,b[0]-s*.05,b[1]);c.closePath();c.fill();}
  c.restore();
  // кромка света по правому краю силуэта
}
heroBack7=function(c,x,gy,k,t){heroBack8(c,x+40,gy,k,t);};
heroBack=function(c,x,y,s,t,o={}){const k=(s>.5?1250:900)*s,gy=y-(s>.5?300:110)*s+1.714*k;heroBack8(c,x,gy,k,t,o);};
// ---- счётчики: дотягиваются до ровного числа ----
const D3army_8=D3.army;
D3.army=(c,t,lt,k,o={})=>{D3army_8(c,t,lt,k,Object.assign({},o,{nc:1}));if(o.nc)return;const e=eo(cl((lt-.1)/1.2)),n=e>.985?40000:Math.round(lp(20063,40000,e));
  gold3(c,fmt(n),540,466,168,{glint:cl((lt-.2)/1.2),k:lp(.92,1,eo(cl(lt/.3))),a:cl(lt/.15)});tag3(c,'ВОИНОВ ЗА СПИНОЙ',540,592,{s:26,a:cl((lt-.2)/.2),col:'#ffd27a'});};
// Бессмертные: счётчик врага — только на общем плане следующей сцены, здесь одна подпись
D3.enemy=(c,t,lt,k)=>{D4enemy7(c,t,lt,k);};
// «Сотни тысяч»: без двух случайных копий спереди, счётчик до 250 000
{const src=D3.horde.toString(),a=src.indexOf("lay(c,g=>{for(const [x,a] of [[200,.02],[870,-.03]])");if(a>0){const b=src.indexOf(";",src.indexOf("{k:'HN7'}",a))+1;
  D3.horde=(new Function('return '+src.slice(0,a)+src.slice(b).replace("Math.round(lp(231200,249999,eo(cl((lt-.05)/1.0))))","(eo(cl((lt-.05)/1.0))>.985?250000:Math.round(lp(231200,250000,eo(cl((lt-.05)/1.0)))))")))();}}
// ---- 0:13 рука на мече: кулак с костяшками, большой палец поверх рукояти, рукоять в обмотке, бронзовая гарда, ножны; рука дрожит ----
D3.hand=(c,t,lt,k)=>{setL(.5,-.6,'#ffc890','#2a1432');const tr=2.2+3.2*k,jx=Math.sin(t*47)*tr+Math.sin(t*29)*tr*.5,jy=Math.cos(t*41)*tr*.6;
  c.fillStyle=LG(c,0,0,0,H,[[0,'#2a1424'],[.5,'#4a2030'],[1,'#120810']]);c.fillRect(0,0,W,H);
  // за рукой: тело генерала — чешуя панциря и край плаща, не в фокусе
  lay(c,g=>{g.fillStyle='#2b4aa8';g.fillRect(0,0,W,H);for(let r=0;r<26;r++)for(let i=-1;i<16;i++){const x=i*80+(r%2)*40,y=r*70;g.fillStyle='#1e3680';g.beginPath();g.arc(x,y,40,0,Math.PI);g.fill();g.fillStyle='#3a5cc0';g.beginPath();g.arc(x,y-6,34,Math.PI*.15,Math.PI*.85);g.fill();}
    g.fillStyle='#c97c3c';g.beginPath();g.moveTo(-50,0);g.lineTo(380,0);g.quadraticCurveTo(300,900,120,H+50);g.lineTo(-50,H+50);g.closePath();g.fill();},12,{k:'HND8',tint:'rgba(40,20,40,1)',ta:.35});
  c.save();c.translate(540+jx,980+jy);c.rotate(-.42);
  const gold='#d8a43a',goldD='#8a5e1a',goldL='#f4d27a',skin='#d9a070',skD='#a8683e',skL='#f0c090';
  // ножны и клинок вниз
  c.fillStyle='#2a1610';c.beginPath();c.moveTo(-46,170);c.lineTo(46,170);c.lineTo(34,1500);c.lineTo(-34,1500);c.closePath();c.fill();
  c.fillStyle='rgba(255,220,180,.12)';c.fillRect(-20,180,14,1300);for(const y of [170,520,980])c.fillStyle=gold,c.fillRect(-50,y,100,36);
  // гарда: изогнутая бронзовая планка
  c.fillStyle=goldD;c.beginPath();c.moveTo(-150,110);c.quadraticCurveTo(0,150,150,110);c.lineTo(160,150);c.quadraticCurveTo(0,190,-160,150);c.closePath();c.fill();
  c.fillStyle=gold;c.beginPath();c.moveTo(-150,100);c.quadraticCurveTo(0,140,150,100);c.lineTo(156,130);c.quadraticCurveTo(0,170,-156,130);c.closePath();c.fill();
  // рукоять в обмотке, навершие
  c.fillStyle='#4a2a18';c.fillRect(-34,-260,68,370);c.strokeStyle='#2a160c';c.lineWidth=7;for(let y=-250;y<100;y+=26){c.beginPath();c.moveTo(-34,y);c.lineTo(34,y+14);c.stroke();}
  c.fillStyle=goldD;c.beginPath();c.ellipse(0,-280,62,40,0,0,TAU);c.fill();c.fillStyle=gold;c.beginPath();c.ellipse(0,-286,56,34,0,0,TAU);c.fill();c.fillStyle='#b81e2a';c.beginPath();c.arc(0,-286,18,0,TAU);c.fill();c.fillStyle=goldL;c.beginPath();c.ellipse(-20,-296,14,7,0,0,TAU);c.fill();
  // предплечье сверху справа с кожаным наручем
  c.fillStyle=skD;c.beginPath();c.moveTo(60,-200);c.lineTo(820,-900);c.lineTo(980,-640);c.lineTo(150,40);c.closePath();c.fill();
  c.fillStyle=skin;c.beginPath();c.moveTo(70,-190);c.lineTo(800,-880);c.lineTo(900,-720);c.lineTo(140,0);c.closePath();c.fill();
  c.fillStyle='#5a3418';c.beginPath();c.moveTo(250,-360);c.lineTo(560,-640);c.lineTo(700,-440);c.lineTo(380,-150);c.closePath();c.fill();
  c.strokeStyle='#3a2010';c.lineWidth=8;for(let i=0;i<4;i++){const u=i/3;c.beginPath();c.moveTo(lp(270,520,u),lp(-345,-610,u));c.lineTo(lp(400,660,u),lp(-165,-420,u));c.stroke();}
  c.strokeStyle=goldL;c.lineWidth=6;c.beginPath();c.moveTo(250,-360);c.lineTo(380,-150);c.stroke();c.beginPath();c.moveTo(560,-640);c.lineTo(700,-440);c.stroke();
  // кулак: тыльная сторона, четыре пальца валиками, костяшки, большой палец поверх
  c.fillStyle=skD;c.beginPath();c.moveTo(-90,-230);c.quadraticCurveTo(-120,-60,-80,80);c.lineTo(170,60);c.quadraticCurveTo(230,-80,200,-230);c.quadraticCurveTo(60,-270,-90,-230);c.closePath();c.fill();
  c.fillStyle=skin;c.beginPath();c.moveTo(-80,-220);c.quadraticCurveTo(-105,-60,-70,70);c.lineTo(160,50);c.quadraticCurveTo(210,-80,190,-220);c.quadraticCurveTo(60,-255,-80,-220);c.closePath();c.fill();
  for(let i=0;i<4;i++){const y=-185+i*62,s2=(i===3?.82:1);c.fillStyle=skD;c.beginPath();c.ellipse(-60,y+6,58*s2,32,0,Math.PI*.5,Math.PI*1.5);c.fill();c.fillStyle=skin;c.beginPath();c.ellipse(-54,y,54*s2,28,0,Math.PI*.5,Math.PI*1.5);c.fill();
    c.fillStyle=skL;c.beginPath();c.ellipse(-30,y-10,22,9,0,0,TAU);c.fill();c.strokeStyle=rgba(skD,.8);c.lineWidth=5;c.beginPath();c.moveTo(-100*s2,y+26);c.quadraticCurveTo(-40,y+34,30,y+24);c.stroke();}
  c.fillStyle=skD;c.beginPath();c.moveTo(40,-250);c.quadraticCurveTo(-60,-300,-110,-250);c.quadraticCurveTo(-120,-215,-80,-205);c.quadraticCurveTo(-10,-225,60,-200);c.closePath();c.fill();
  c.fillStyle=skin;c.beginPath();c.moveTo(40,-262);c.quadraticCurveTo(-60,-310,-105,-262);c.quadraticCurveTo(-112,-228,-78,-218);c.quadraticCurveTo(-10,-238,60,-212);c.closePath();c.fill();
  c.fillStyle='#e9c0a0';c.beginPath();c.ellipse(-90,-246,16,12,0,0,TAU);c.fill();
  // вены и напряжение
  c.strokeStyle=rgba(skD,.6);c.lineWidth=5;c.beginPath();c.moveTo(150,-120);c.quadraticCurveTo(300,-260,420,-300);c.stroke();
  c.restore();
  PST={bloom:.12,motes:16,grade:['#ff9a5a',.05]};};
// ---- 0:20 Пелла: плашка «12 лет» над головой мальчика, а не поперёк бедра ----
{const src=D3.pella.toString();if(src.includes("tag3(c,'АЛЕКСАНДР · 12 ЛЕТ',bx+50,1180"))D3.pella=(new Function('return '+src.replace("tag3(c,'АЛЕКСАНДР · 12 ЛЕТ',bx+50,1180","tag3(c,'АЛЕКСАНДР · 12 ЛЕТ',bx+40,1000")))();}
// ---- 0:50 Гордиев узел: не симметричный крендель, а настоящий клубок — 18 витков разной длины в глубину ----
KNOT.length=0;(function(){for(let i=0;i<18;i++){const cx=(H1(i*5.3)-.5)*150,cy=(H1(i*9.1)-.5)*120,r=70+H1(i*2.7)*130,a0=H1(i*13.7)*TAU,sw=(2.2+H1(i*4.4)*2.6)*(i%2?1:-1),q=[];
  for(let j=0;j<=9;j++){const a=a0+sw*j/9,rr=r*(.75+.35*Math.sin(j*1.7+i));q.push([cx+Math.cos(a)*rr*1.25,cy+Math.sin(a)*rr*.85]);}KNOT.push(q);}})();
// ---- 0:36 карта Греции: без налезающих подписей (Афины и Фивы — точки без надписи) ----
PLC.athens[2]='';PLC.thebes[2]='';
// ---- 1:56 карточка «В 32 года»: плотная, читается сразу, крупнее ----
const D4caesar_8=D4.caesar;
D4.caesar=(c,t,lt,k)=>{D4caesar_8(c,t,lt,k);if(lt<=2.0)return;const a=cl((lt-2.0)/.25),aA=cl((lt-2.4)/.2),aC=cl((lt-3.4)/.2);c.save();reset(c);c.globalAlpha=a;
  c.fillStyle='rgba(8,10,24,.97)';c.strokeStyle='rgba(232,176,64,.8)';c.lineWidth=3;c.beginPath();c.roundRect(44,180,992,420,14);c.fill();c.stroke();
  font(c,{f:'J',w:700,s:30,ls:4});c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='#e8c070';c.fillText('В 32 ГОДА',88,246);
  c.globalAlpha=a*aA;font(c,{f:'O',w:700,s:76});c.fillStyle='#ffc050';c.fillText('АЛЕКСАНДР',88,340);c.fillStyle='#e8a030';c.fillRect(88,362,900*ss(2.4,3.2,lt),40);font(c,{f:'J',w:700,s:26,ls:2});c.fillStyle='#2a1406';if(lt>2.8)c.fillText('ПОКОРИЛ ВЕСЬ ИЗВЕСТНЫЙ МИР',104,391);
  c.globalAlpha=a*aC;font(c,{f:'O',w:700,s:76});c.fillStyle='#b8ccff';c.fillText('ЦЕЗАРЬ',88,500);c.fillStyle='#5a7ac8';c.fillRect(88,522,40*ss(3.4,3.8,lt),40);font(c,{f:'J',w:700,s:26,ls:2});c.fillStyle='#dfe8ff';c.fillText('КВЕСТОР В ИСПАНИИ',144,551);c.restore();};
// ---- финал: мрамор не выжжен — низ бюста в тени, черты читаются ----
const D4final_8=D4.final;
D4.final=(c,t,lt,k)=>{D4final_8(c,t,lt,k);c.save();c.fillStyle=LG(c,0,1050,0,1750,[[0,'rgba(10,10,20,0)'],[.5,'rgba(10,10,24,.45)'],[1,'rgba(6,6,14,.8)']]);c.fillRect(0,1050,W,700);c.restore();};
// ---- 0:46 коридор храма: Александр силуэтом идёт к колеснице с узлом ----
const D4knot_8=D4.knot;
D4.knot=(c,t,lt,k)=>{D4knot_8(c,t,lt,k);if(lt>=2.2)return;const G=gcam({hy:820,f:800,hc:4,z0:lt*1.2}),Z=3.2+lt*1.7,[x,y,s]=G.P(.15,Z),a=cl(lt/.25)*cl((2.2-lt)/.2);
  c.save();c.globalAlpha=a;sil6(c,'#120804',g=>heroBack8(g,x,y-Math.abs(Math.sin(lt*5.2))*s*.03,s,t));c.restore();};
// ---- 0:45 берег Азии: шатры лагеря у кромки ----
const D4spear_8=D4.spear;
D4.spear=(c,t,lt,k)=>{D4spear_8(c,t,lt,k);if(lt<2.0)return;const a=cl((lt-2.0)/.3);c.save();c.globalAlpha=a;
  for(const [x,w,h,col] of [[640,90,62,'#e8d2a8'],[730,70,50,'#d8bc8c'],[820,96,66,'#ead6ae'],[930,74,52,'#d4b486'],[1010,60,42,'#e0c89c']]){const y=948;
    c.fillStyle=col;c.beginPath();c.moveTo(x-w/2,y);c.lineTo(x,y-h);c.lineTo(x+w/2,y);c.closePath();c.fill();c.fillStyle='rgba(90,50,24,.35)';c.beginPath();c.moveTo(x,y-h);c.lineTo(x+w/2,y);c.lineTo(x+w*.12,y);c.closePath();c.fill();
    c.fillStyle='#3a2214';c.beginPath();c.moveTo(x-w*.1,y);c.lineTo(x,y-h*.45);c.lineTo(x+w*.1,y);c.closePath();c.fill();c.strokeStyle='#5a3a22';c.lineWidth=2;c.beginPath();c.moveTo(x,y-h);c.lineTo(x,y-h-16);c.stroke();
    c.fillStyle='#b81e2a';c.beginPath();c.moveTo(x,y-h-16);c.lineTo(x+14+Math.sin(t*5+x)*2,y-h-12);c.lineTo(x,y-h-8);c.fill();}
  c.restore();};
// ---- 1:21 бегство Дария: колесница несётся — пыль из-под колёс и копыт, полосы скорости ----
const D4flee_8=D4.flee;
D4.flee=(c,t,lt,k)=>{D4flee_8(c,t,lt,k);c.save();for(let i=0;i<22;i++){const ph=(t*1.6+i/22)%1,x=420-ph*520+(H1(i*3.3)-.5)*80,y=1260-ph*120+(H1(i*7.7)-.5)*60,r=50+ph*170;
    c.globalAlpha=(1-ph)*.42;c.fillStyle=RG(c,x,y,0,r,[[0,'rgba(220,170,120,.9)'],[1,'rgba(200,150,110,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
  c.globalAlpha=.35;c.strokeStyle='rgba(255,230,190,.8)';c.lineWidth=3;for(let i=0;i<14;i++){const y=700+H1(i*5.1)*700,x=((H1(i*2.3)*W*1.4-t*1800)%(W*1.4)+W*1.4)%(W*1.4)-W*.2;c.beginPath();c.moveTo(x,y);c.lineTo(x+140+H1(i)*120,y);c.stroke();}c.restore();};
