"use strict";
/* «Духless» — минута (10.12; Андрей: «сделай ролик длиной в минуту по нашему сюжету, интересно, что получится»;
   «в «Александре» люди детально показываются только в анфас, когда в лицо; до этого упрощённо»).
   Голос 10.5 с героями, звуки и трек — готовый микс, срез 0–67,6 с (m60/mix60.py); время слов — m60/vo60.js.
   Кадры: v14 (ch15: мусоровоз, звонок, Миша, стройка, Вадим, переводы, карта, списания), правка теста 08.12 (std2: шеф nightB ночью,
   красный календарь, «Рай» на закате), тест A/B v2 (std3, ?ab=c: «Личное дело», договор с генпланом), v16 (силуэты, отделение, клоун,
   рисунок «Лёша», коридор) + новое (m60/*.js): Юля и Лёша в анфас — тем же nightB, что шеф и Миша; ресторан с краской; вход в отделение;
   туалет с зеркалом; финал.
   Камера — по замерам Династии (ref/cam.py): всегда едет, наезд 6–12 %/с, удар на склейке; люди: лицо в анфас — крупно и детально,
   остальные — мелко, силуэтом, сбоку.
   Кадры: QX='&ab=c' node render.mjs m60 - <папка> shots t1,…
   Ролик: QX='&ab=c' N=2082 NW=4 node render.mjs m60 - out.mp4, звук — python3 m60/mix60.py <микс 10.5> <звук.wav>, склейка ffmpeg. */
CLIP.fonts=['900 40px Mont','800 40px Mont','italic 800 40px Mont','700 40px Man','800 40px Man','700 40px Play'];
const M6V=window.VO60,M6T=M6V.dur;
const m6c=(x,a=0,b=1)=>x<a?a:x>b?b:x,m6l=(a,b,k)=>a+(b-a)*k,m6io=k=>{k=m6c(k);return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;},m6o=k=>1-Math.pow(1-m6c(k),3);
const m6h=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
/* ---------- кадры: [начало, конец, источник, камера z0→z1, фокус, переход в кадр] ----------
   источник: ['c15', № кадра v14, его время от, до] · ['dv', № кадра v16, u от, до] · ['dv2', …] — версия правки 08.12 (std2) ·
   ['fn', имя новой сцены, опции]. Камера: z — масштаб, fo — точка, которую держим (по умолчанию центр). */
const M6S=[
  {a:13.94,b:17.39,s:['dv',8,0,2],z:[1,1.13],open:1},                       // «Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят»
  {a:17.39,b:27.9,s:['pl'],z:[1,1],cam:0},                                   // тест A/B v2 08.12 целиком: К9–К15 одним миром (QX ab=g — Gemini, ab=c — Claude)
  {a:27.9,b:29.2,s:['fn','club'],z:[1,1.12],tr:['whipv',1]},                 // зал + табло «30 дней» на «месяц»
  {a:29.2,b:31.35,s:['c15',15,29.6,31.12],z:[1,1.12]},
  {a:31.35,b:33.29,s:['c15',16,31.12,33.39],z:[1.22,1.34],fo:[580,700],tr:['whip',1]},
  {a:33.29,b:35.13,s:['c15',17,33.39,35.84],z:[1,1.12]},
  {a:35.13,b:36.41,s:['dv',22,0,1.1],z:[1,1.1],tr:['flash','#fff2d6']},
  {a:36.41,b:37.3,s:['c15',18,35.84,37.18],z:[1,1.08]},
  {a:37.3,b:38.19,s:['c15',19,37.18,38.6],z:[1,1.08]},
  {a:38.19,b:40.37,s:['fn','yu',{bg:'street',look:'away'}],z:[1,1.1],tr:['whip',1]},
  {a:40.37,b:41.39,s:['fn','yu',{bg:'street',num:1}],z:[1.18,1.28],fo:[540,820]},
  {a:41.39,b:43.31,s:['fn','resto'],z:[1,1.1],tr:['whip',-1]},
  {a:43.31,b:45.33,s:['fn','yu',{bg:'bar',turn:1,s:16,cy:1250}],z:[1,1.1]},
  {a:45.33,b:46.45,s:['fn','yu',{bg:'bar',talk:1,s:24,cy:1110}],z:[1,1.08]},
  {a:46.45,b:47.6,s:['fn','yu',{bg:'bar',talk:1,s:33,cy:1210}],z:[1,1.07]},
  {a:47.6,b:48.84,s:['fn','yu',{bg:'bar',talk:1,arrog:1,s:21,cy:1080}],z:[1,1.1]},
  {a:48.84,b:50.18,s:['fn','walk'],z:[1,1.12],tr:['whip',1]},
  {a:50.18,b:51.27,s:['dv',30,0,1.5],z:[1,1.12]},
  {a:51.27,b:52.6,s:['dv',31,0,1],z:[1,1.1],tr:['dive']},
  {a:52.6,b:53.71,s:['dv',32,0,1.8],z:[1,1.12]},
  {a:53.71,b:56.32,s:['dv',33,0,1.3],z:[1,1.12]},
  {a:56.32,b:58.29,s:['dv',34,0,1.2],z:[1.04,1.14],kick:56.92},
  {a:58.29,b:60.46,s:['fn','wc'],z:[1,1.12],tr:['whip',-1]},
  {a:60.46,b:62.2,s:['fn','le',{}],z:[1,1.08]},
  {a:62.2,b:63.3,s:['fn','wc',{react:1}],z:[1.75,1.88],fo:[465,740]},          // ответный план: Макс в зеркале слушает
  {a:63.3,b:64.91,s:['fn','le',{close:1}],z:[1.14,1.24],fo:[540,860]},
  {a:64.91,b:65.96,s:['dv',38,0,1.2],z:[1,1.1],tr:['flash','#ffffff']},
  {a:65.96,b:67.6,s:['dv',39,0,1.9],z:[1,1.1]},
  {a:67.6,b:69.4,s:['fn','end'],z:[1,1]}];
const m6idx=t=>{let i=0;while(i+1<M6S.length&&t>=M6S[i+1].a)i++;return i;};
/* ---------- рисуем источник ---------- */
const M6F=window.M6F;   // новые сцены (m60/sc.js): M6F[имя](c, lt — секунды от начала кадра, dur, t — время ролика, o)
function m6src(c,i,t){const S=M6S[i],s=S.s,k=m6c((t-S.a)/(S.b-S.a));
  if(s[0]==='c15'){const tt=m6l(s[2],s[3],k),nt=s[1]===14||s[1]===15;if(nt)FX16.noTill=1;try{m6s15(c,s[1],tt);}finally{if(nt)FX16.noTill=0;}return;}   // стройка без кассы (fix2)
  if(s[0]==='dv'||s[0]==='dv2'){const j=DV.byK(s[1]),P=DV.shots[j],u=m6l(s[2],s[3],k),f=(s[0]==='dv2'?window.SC2:DV.sc)[s[1]];
    f(c,u,P,P.a+u);return;}
  if(s[0]==='pl'){m6plan(c,m6tp(t));return;}
  if(s[0]==='fn'){const f=M6F[s[1]];if(f)f(c,t-S.a,S.b-S.a,t,s[2]||{});else{c.fillStyle='#14161c';c.fillRect(0,0,W,H);txt(c,s[1],540,900,{font:'900 120px Mont',fill:'#ffd23f'});}}}
/* ---------- тест A/B v2 (08.12): кадры К9–К15 во времени плана d16 — со своими переходами и камерой, как в тесте ---------- */
const M6PK=[[17.39,16.4],[20.22,19.0],[21.57,20.2],[23.1,21.8],[24.73,24.0],[26.19,25.6],[26.77,26.6],[27.9,27.4]];   // голос 10.5 → время плана
function m6tp(t){const K=M6PK;if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const[a,p]=K[i-1],[b,q]=K[i];return p+(q-p)*(t-a)/(b-a);}
  return Math.min(K[K.length-1][1]-.01,K[K.length-1][1]+(t-K[K.length-1][0])*.9);}
function m6plan(c,tp){const i=DV.idx(tp),S=DV.shots[i],nx=DV.shots[i+1],TA=DV.tr[S.k]||['cut'],TB=nx&&(DV.tr[nx.k]||['cut']);
  if(TB&&nx.k<=15&&TW16[TB[0]]&&tp>nx.a-TW16[TB[0]][0])trDV(c,tp,i+1,nx.a,TB);
  else if(TA&&S.k>9&&TW16[TA[0]]&&tp<S.a+TW16[TA[0]][1])trDV(c,tp,i,S.a,TA);
  else{const x=DV.buf(0);DV.shot(x,i,tp);c.drawImage(x.canvas,0,0);}}
// кадр v14 как в ch15 — мимо подмен ch16 (там свой мусоровоз, звонок и касса — их Андрей браковал); сцены главы 01 — версии v14 (C2A15)
function m6s15(c,i,t){const [t0,t1,kind,name,o0,rate]=S15[i];
  if(kind==='c'){const keep={};for(const n in window.C2A15){keep[n]=C2A[n];C2A[n]=window.C2A15[n];}
    try{c14shot(c,c14idx(name),o0+(t-t0)*(rate||1));}finally{Object.assign(C2A,keep);}return;}
  if(kind==='v'){let u=Math.max(0,Math.min(t-t0,t1-t0-.001));if(name==='rewind')u=Math.min(u,1.49);c.save();window.D13.shot(c,name,u,t1-t0,t);c.restore();return;}
  raiDraw(c,t-t0,t);}
/* ---------- камера: всегда едет; удар на склейке; рука ---------- */
function m6cam(i,t){if(M6S[i].cam===0)return new DOMMatrix();const S=M6S[i],d=S.b-S.a,lt=t-S.a,k=m6c(lt/d),z0=S.z[0],z1=S.z[1];
  let z=m6l(z0,z0+(z1-z0)*1.7,k);                                                  // ровно и быстрее: у Династии 6–13 %/с
  if(S.punch){const P=m6punch(S);for(const p of P)if(lt>=p)z*=1.055;}                 // «слабый · жадный · высокомерный» — три удара
  const pk=i>0?Math.exp(-lt*13):0;z*=1+.055*pk;                                      // удар на склейке
  const fo=S.fo||[540,960];let fx=fo[0],fy=fo[1];
  fx=m6c(fx,W/2/z,W-W/2/z);fy=m6c(fy,H/2/z,H-H/2/z);
  const hx=3.2*Math.sin(t*1.7+i)+1.6*Math.sin(t*3.9),hy=2.6*Math.sin(t*1.3+2*i)+1.2*Math.sin(t*4.7);   // рука оператора
  let kx=0,ky=0,kr=0;if(S.kick&&t>=S.kick){const e=t-S.kick,a=Math.exp(-e*7);kx=a*28*Math.sin(e*55);ky=a*18*Math.sin(e*47+1);kr=a*.012*Math.sin(e*40);}
  const sx=i>0?pk*6*Math.sin(lt*70):0;
  return new DOMMatrix().translate(W/2+hx+kx+sx,H/2+hy+ky).rotate(kr*180/Math.PI).scale(z,z).translate(-fx,-fy);}
let M6B=null;
function m6buf(n){if(!M6B)M6B=[0,1,2].map(()=>mk(W,H));const x=M6B[n].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function m6shot(x,i,t,M){reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);x.setTransform(M||m6cam(i,t));
  try{x.save();m6src(x,i,t);x.restore();}catch(e){console.error('кадр '+i+': '+(e&&e.stack||e));}reset(x);
  const S=M6S[i];if(S.kick)m6kick(x,t-S.kick);}
/* ---------- переходы ---------- */
const M6TW={whip:[.15,.15],whipv:[.15,.15],dive:[.28,.26],flash:[.08,.26],lids:[0,.42],cut:[0,0]};
function m6tr(c,t,i){const S=M6S[i],T=S.tr||['cut'],w=M6TW[T[0]]||[0,0],tb=S.a,pre=t<tb;
  if(T[0]==='whip'||T[0]==='whipv'){const d=w[0],p=m6c((t-(tb-d))/(2*d)),dir=T[1]||1,vert=T[0]==='whipv',D=vert?H:W,e=m6io(p),s=D*e;
    const a=m6buf(0),b=m6buf(1);m6shot(a,i-1,t);m6shot(b,i,Math.max(t,tb));c.fillStyle='#000';c.fillRect(0,0,W,H);
    const v=Math.sin(Math.PI*p),L=v*260,n=v>.05?9:1;
    for(let j=0;j<n;j++){const o=-dir*s+dir*(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);
      if(vert){c.drawImage(a.canvas,0,o);c.drawImage(b.canvas,0,o+dir*H);}else{c.drawImage(a.canvas,o,0);c.drawImage(b.canvas,o+dir*W,0);}}
    c.globalAlpha=1;return;}
  if(T[0]==='dive'){if(pre){const k=m6c((t-(tb-w[0]))/w[0]),z=1+3.2*Math.pow(k,2.2),a=m6buf(0);m6shot(a,i-1,t);
      c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(a.canvas,0,0);c.restore();
      c.fillStyle=`rgba(255,255,255,${.5*Math.pow(k,3)})`;c.fillRect(0,0,W,H);return;}
    const k=m6c((t-tb)/w[1]),b=m6buf(1);m6shot(b,i,t);const z=1+.25*Math.pow(1-k,2);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(b.canvas,0,0);c.restore();
    c.fillStyle=`rgba(255,255,255,${.5*Math.pow(1-k,3)})`;c.fillRect(0,0,W,H);return;}
  const x=m6buf(0);m6shot(x,pre?i-1:i,t);c.drawImage(x.canvas,0,0);
  if(T[0]==='flash'){const k=pre?m6c((t-(tb-w[0]))/w[0]):1-m6c((t-tb)/w[1]);c.save();c.globalCompositeOperation='screen';c.globalAlpha=Math.pow(k,1.3);c.fillStyle=T[1]||'#fff';c.fillRect(0,0,W,H);c.restore();}
  if(T[0]==='lids'&&!pre){const k=m6c((t-tb)/w[1]);c3lids(c,m6o(k));}}
function m6inTr(t,i){const S=M6S[i],nx=M6S[i+1];
  if(nx){const T=nx.tr||['cut'],w=M6TW[T[0]]||[0,0];if(w[0]>0&&t>nx.a-w[0])return i+1;}
  const T=S.tr||['cut'],w=M6TW[T[0]]||[0,0];if(i>0&&t<S.a+w[1]&&(w[0]>0||w[1]>0))return i;return -1;}
/* ---------- субтитры: по 1–3 слова, сказанное — белым, ключевое — жёлтым, реплики героев — курсивом своим цветом ---------- */
const M6KEY=/^(мусоровоза|пресс|работы|друга|денег|недавно|хотят|двадцать|девять|нулей|евро|подпись|пенсией|«?рай|миллионеров|глядя|миша|деньги|месяц|шестьсот|долларов|вадима|триста|платишь|юле|ничего|девятнадцать|краской|мехах|клоуном|больницу|сто|миллионер|сотней|пинок|детей|лысый|химии|лёша|осталось)/i;
const M6WHO={'Макс':['#ffffff',1],'диспетчер':['#9fd8ff',1],'Юля':['#ff9fcb',1],'Лёша':['#a8e1ff',1]};
// реплики героев: слова — по паузам в самом голосе (громкость VO60.env): кусков столько же, сколько слов — слово на кусок;
// столько же, сколько предложений — предложение на кусок, внутри — по слогам; иначе — по слогам на всю реплику
const M6ENV={'Юля':'yu','Лёша':'le','Макс':'mx','диспетчер':'ds'};
function m6segs(w){const E=M6V.env[M6ENV[w.who]];if(!E||Math.abs(E.a-w.a)>.08)return null;const on=E.e.map(x=>x>.25),R=[];let i=0;
  while(i<on.length){if(!on[i]){i++;continue;}let j=i;while(j<on.length&&(on[j]||(j+5<on.length&&on.slice(j,j+5).some(Boolean))))j++;if(j-i>=4)R.push([E.a+i/30,E.a+j/30]);i=j;}return R;}
function m6fit(R,n){if(!R||R.length<n)return null;R=R.slice();while(R.length>n){let bi=0,bg=1e9;for(let i=0;i<R.length-1;i++){const g=R[i+1][0]-R[i][1];if(g<bg){bg=g;bi=i;}}R.splice(bi,2,[R[bi][0],R[bi+1][1]]);}return R;}
const M6W=[];{const syl=s=>Math.max(1,(s.match(/[аеёиоуыэюя]/gi)||[]).length)+.5;
  const spread=(ws,a,b,w,j0,n)=>{const T=ws.reduce((x,s)=>x+syl(s),0);let acc=0;ws.forEach((s,j)=>{const wa=a+(b-a)*acc/T;acc+=syl(s);M6W.push({a:wa,b:a+(b-a)*acc/T,w:s,who:w.who,first:j0+j===0,last:j0+j===n-1});});};
  for(const w of M6V.words){if(!w.who){M6W.push({...w,k:M6KEY.test(w.w.replace(/[«»"]/g,''))});continue;}
    const txt0=w.w.replace(/[«»"]/g,''),ws=txt0.split(/\s+/).filter(Boolean),sent=txt0.split(/(?<=[.!?…])\s+/).filter(Boolean),R=m6segs(w);
    const RW=m6fit(R,ws.length),RS=sent.length>1?m6fit(R,sent.length):null;
    if(RW)ws.forEach((s,j)=>M6W.push({a:RW[j][0],b:RW[j][1],w:s,who:w.who,first:j===0,last:j===ws.length-1}));
    else if(RS){let j0=0;sent.forEach((st,q)=>{const sw=st.split(/\s+/).filter(Boolean);spread(sw,RS[q][0],RS[q][1],w,j0,ws.length);j0+=sw.length;});}
    else spread(ws,w.a,w.b,w,0,ws.length);}}
const M6G=[];{const STOP=/^(и|а|в|во|на|по|за|с|со|к|у|о|от|до|из|не|ни|что|как|перед|под|же|то|ты|вы|все|всё|его|её|ему|тебе|тебя|ведь|ещё|там|ей|она)$/i;let cur=[];
  const fl=()=>{if(cur.length){M6G.push({ids:cur.slice(),a:M6W[cur[0]].a,b:M6W[cur[cur.length-1]].b});cur=[];}};
  M6W.forEach((w,i)=>{if(cur.length&&(M6W[cur[0]].who||'')!==(w.who||''))fl();cur.push(i);const cl=w.w.replace(/[«»"]/g,''),len=cur.map(j=>M6W[j].w).join(' ').length,end=/[.,:—–!?…]$/.test(cl);
    if(end||((cur.length>=3||len>13)&&!STOP.test(cl.replace(/[^А-Яа-яЁё-]/g,''))))fl();});fl();}
function m6sub(c,t,y0){const G=M6G.filter(g=>t>=g.a-.03&&t<g.b+.2).pop();if(!G)return;const lt=t-G.a,sc=1+.06*Math.exp(-lt*18),w0=M6W[G.ids[0]],who=w0.who&&M6WHO[w0.who];
  const F=who?'italic 800 70px Mont':'900 72px Mont';c.save();c.font=F;
  const words=G.ids.map(i=>{const w=M6W[i];let s=w.w.replace(/[«»"]/g,'').replace(/[:,;.—!?…]+$/,'').toUpperCase();if(who&&w.first)s='«'+s;if(who&&w.last)s+='»';return {i,s};});
  const sp=20,lines=[];let line=[],lw=0;for(const w of words){const ww=c.measureText(w.s).width;if(line.length&&lw+sp+ww>900){lines.push([line,lw]);line=[];lw=0;}line.push(Object.assign(w,{ww}));lw+=(line.length>1?sp:0)+ww;}lines.push([line,lw]);
  c.translate(540,y0-(lines.length-1)*42);c.scale(sc,sc);
  lines.forEach(([L,w],li)=>{let x=-w/2;for(const o of L){const W0=M6W[o.i],on=t>=W0.a-.02,col=!on?'rgba(205,210,218,.6)':who?who[0]:W0.k?'#ffd23f':'#ffffff';
    txt(c,o.s,x+o.ww/2,li*84,{font:F,fill:col,sw:13,stroke:'rgba(6,8,12,.95)'});x+=o.ww+sp;}});c.restore();}
/* ---------- пинок: ботинок, вспышка, смаз ---------- */
function m6kick(c,e){if(e<-.22||e>.5)return;const k=m6c((e+.22)/.26),x=m6l(-420,330,m6io(k)),y=m6l(1500,1180,m6io(k)),r=m6l(-.5,.15,k);
  if(e<.08){c.save();c.translate(x,y);c.rotate(r);for(let j=0;j<5;j++){c.globalAlpha=.16*(1-j/5);c.save();c.translate(-j*34,j*10);m6shoe(c);c.restore();}c.globalAlpha=1;m6shoe(c);c.restore();}
  if(e>=0){const a=Math.exp(-e*9);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.55*a;c.fillStyle='#fff6e0';c.fillRect(0,0,W,H);c.restore();
    c.save();c.globalAlpha=.9*a;c.strokeStyle='#fff';c.lineWidth=8;for(let j=0;j<9;j++){const an=-1.2+j*.3,r0=120+80*(1-a),r1=r0+170*a;c.beginPath();c.moveTo(560+Math.cos(an)*r0,1080+Math.sin(an)*r0);c.lineTo(560+Math.cos(an)*r1,1080+Math.sin(an)*r1);c.stroke();}c.restore();}}
function m6shoe(c){c.fillStyle='#c81f2c';c.beginPath();c.moveTo(-170,-40);c.bezierCurveTo(-120,-120,90,-130,200,-60);c.bezierCurveTo(260,-20,250,50,170,62);c.lineTo(-150,62);c.bezierCurveTo(-200,40,-210,-10,-170,-40);c.fill();
  c.fillStyle='#7d0f18';c.fillRect(-160,40,350,26);c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(60,-78,70,16,-.15,0,TAU);c.fill();
  c.fillStyle='#1c1418';c.fillRect(-220,-80,90,60);}
/* ---------- кадр ---------- */
const M6I=CLIP.init;CLIP.init=async()=>{if(M6I)await M6I();};   // init прежних (duh10 грузит модель Макса)
const M6OFF=13.94;   // мусоровоз и звонок вырезаны (Андрей 10.12: «первая сцена под утиль»): ролик с «Ты открываешь глаза»
CLIP.draw=(c,t)=>{t+=M6OFF;const i=m6idx(t),S=M6S[i];reset(c);const ti=m6inTr(t,i);
  if(ti>=0)m6tr(c,t,ti);else{const x=m6buf(0);m6shot(x,i,t);c.drawImage(x.canvas,0,0);}
  if(S.open&&t-S.a<.45)c3lids(c,m6o((t-S.a)/.45));
  if(S.end&&S.end[0]==='lids'){const k=m6c((t-(S.b-.42))/.42);if(k>0)c3lids(c,1-m6io(k));}
  reset(c);if(S.s[1]!=='end'){bloom16(c,.22);vig(c,.45,.3);}grain(c,Math.floor(t*30),.03);
  reset(c);if(S.s[1]!=='end')m6sub(c,t,S.s[0]==='pl'&&m6tp(t)<19?1700:S.sy||1440);};   // на «Личном деле» — ниже анкеты
function m6punch(S){if(S._p)return S._p;const P=[];const L=M6W.filter(w=>w.who==='Юля'&&w.a>=S.a-.1&&w.a<S.b);L.forEach(w=>P.push(w.a-S.a));S._p=P;return P;}
