"use strict";
/* «Духless» v16 — весь ролик 2:05 по плану dlx8/сценарий-v16-06.12.md (06.12, ночь; Андрей + Gemini: «каждая сцена — свой файл
   + один общий стиль», «сначала голос», «70 % мир и предметы», «центр кадра живой каждые 0,5–1 с»).
   Картинка живёт во времени плана (PLAN16 из d16/plan.py), голос — в своём (VO16): DV.toPlan сводит их по началам и концам строк,
   поэтому после записи голоса всё встаёт само.
   Кадры (места) — d16/a.js, b.js, c.js: DV.sc[номер кадра]=(c,u,S,tp) — u — секунды от начала кадра по плану.
   Здесь — общий клей: переходы, субтитры (белый · жёлтый · розовый · курсив Макса), свечение, виньетка, зерно.
   Кадры: node render.mjs d16 - <папка> shots t1,…   Ролик: N=<кадров> NW=4 node render.mjs d16 - out.mp4 */
const DV=window.DV;
{const P=window.PLAN16,V=window.VO16;DV.P=P;DV.V=V;DV.shots=P.shots.slice().sort((a,b)=>a.a-b.a);
  DV.endPlan=Math.max(...P.shots.map(s=>s.b));const A=[[0,0]];
  if(V){P.lines.forEach((l,i)=>{const r=V.lines[i];if(r)A.push([r.a,l.a],[r.b,l.b]);});A.push([V.dur,DV.endPlan+.4]);}
  DV.A=A;DV.T=V?V.dur:DV.endPlan+.4;DV.words=V?V.words:P.words;}
DV.toPlan=t=>{if(!DV.V)return t;const A=DV.A;for(let i=1;i<A.length;i++)if(t<=A[i][0]){const[r0,p0]=A[i-1],[r1,p1]=A[i];return r1>r0?p0+(p1-p0)*(t-r0)/(r1-r0):p1;}return A[A.length-1][1];};
DV.idx=tp=>{const S=DV.shots;let i=0;while(i+1<S.length&&tp>=S[i+1].a)i++;return i;};
DV.byK=k=>DV.shots.findIndex(s=>s.k===k);
/* ---------- буферы и кадр ---------- */
DV.B=[];DV.buf=k=>{if(!DV.B[k])DV.B[k]=mk(W,H);const x=DV.B[k].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;};
DV.ph=(c,u,S)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#151a22'],[1,'#07090c']]);c.fillRect(0,0,W,H);
  txt(c,'К'+S.k,540,820,{font:'900 160px Mont',fill:'rgba(255,255,255,.18)'});txt(c,S.w.replace(/[«»]/g,''),540,1000,{font:'700 40px Man',fill:'rgba(255,255,255,.5)'});
  const k=u/(S.b-S.a);c.fillStyle='rgba(255,210,63,.6)';c.fillRect(140,1080,800*Math.min(1,k),6);};
DV.shot=(x,i,tp,M)=>{const S=DV.shots[i];if(!S)return;reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);if(M)x.setTransform(M);
  const f=DV.sc[S.k]||DV.ph;x.save();try{f(x,tp-S.a,S,tp);}catch(e){console.error('К'+S.k+': '+(e&&e.stack||e));}x.restore();reset(x);};
/* ---------- переходы: DV.tr[k]=[вид, аргумент] — переход В кадр k ---------- */
const TW16={portal:[.2,.2],cut:[0,.22],hard:[0,0],lids:[.38,.45],whip:[.17,.17],whipv:[.17,.17],dive:[.32,.3],flash:[.1,.28],train:[.22,.22],fade:[.25,.25]};
function trDV(c,tp,i,tb,T){const A=i-1,B=i,[kind,arg]=T,w=TW16[kind],pre=tp<tb;
  if(kind==='cut'){const k=c1cl((tp-tb)/w[1]),z=1+.06*Math.pow(1-k,2),x=DV.buf(0);DV.shot(x,B,tp);const sh=6*(1-k)*Math.sin(tp*90);
    c.save();c.translate(540+sh,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();return;}
  if(kind==='lids'){if(pre){const op=1-Math.pow(c1cl((tp-(tb-w[0]))/w[0]),1.6),x=DV.buf(0);DV.shot(x,A,tp);c.drawImage(x.canvas,0,0);c3lids(c,op);return;}
    const k=c1cl((tp-tb-.04)/w[1]),x=DV.buf(1);DV.shot(x,B,tp);const bl=12*(1-k);if(bl>.3){c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.filter='none';}else c.drawImage(x.canvas,0,0);c3lids(c,c1out(k));return;}
  if(kind==='whip'||kind==='whipv'){const d=w[0],p=c1cl((tp-(tb-d))/(2*d)),dir=arg||1,vert=kind==='whipv',D=vert?H:W;
    const sp=p<.8?eio(p/.8)*1.035:1.035-.035*c1out((p-.8)/.2),s=D*sp,v=D*(eio(c1cl(p+.02))-eio(c1cl(p-.02)))/.04/(2*d);
    const a=DV.buf(0),b=DV.buf(1);DV.shot(a,A,tp);DV.shot(b,B,tp);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(320,v/30*.55),n=L>6?11:1;
    for(let j=0;j<n;j++){const o=-dir*s+dir*(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(a.canvas,0,o);c.drawImage(b.canvas,0,o+dir*H);}else{c.drawImage(a.canvas,o,0);c.drawImage(b.canvas,o+dir*W,0);}}
    c.globalAlpha=1;return;}
  if(kind==='dive'){const p=arg||[540,960];if(pre){const k=c1cl((tp-(tb-w[0]))/w[0]),z=1+5*Math.pow(k,2.2),cx=lp(p[0],540,k*k),cy=lp(p[1],960,k*k),x=DV.buf(0);
      DV.shot(x,A,tp,new DOMMatrix().translate(cx,cy).scale(z,z).translate(-p[0],-p[1]));c.drawImage(x.canvas,0,0);
      if(k>.15){c.save();c.globalAlpha=.26;for(const zz of [1.06,1.13]){c.save();c.translate(540,960);c.scale(zz,zz);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}c.restore();}return;}
    const k=c1cl((tp-tb)/w[1]),x=DV.buf(1);DV.shot(x,B,tp);const z=1+.3*Math.pow(1-k,2);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();
    if(k<.6){c.save();c.globalAlpha=.22*(1-k/.6);c.translate(540,960);c.scale(z*1.08,z*1.08);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}return;}
  if(kind==='portal'){const d=w[0],p=c1cl((tp-(tb-d))/(2*d)),e=eio(p),a=DV.buf(0),b=DV.buf(1);DV.shot(a,A,tp);DV.shot(b,B,tp);   // шторка из центра: кадр расходится створками
    const z=lp(1.16,1,c1out(p));c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(b.canvas,0,0);c.restore();const g=e*580;
    c.save();c.beginPath();c.rect(0,0,Math.max(0,540-g),H);c.clip();c.drawImage(a.canvas,-g,0);c.restore();c.save();c.beginPath();c.rect(540+g,0,W,H);c.clip();c.drawImage(a.canvas,g,0);c.restore();
    if(p>0&&p<1){c.save();c.globalCompositeOperation='screen';for(const x of [540-g,540+g]){c.fillStyle=lg(c,x-40,0,x+40,0,[[0,'rgba(0,0,0,0)'],[.5,`rgba(255,226,170,${.7*(1-p)})`],[1,'rgba(0,0,0,0)']]);c.fillRect(x-40,0,80,H);}c.restore();}return;}
  if(kind==='flash'){const x=DV.buf(0);DV.shot(x,pre?A:B,tp);c.drawImage(x.canvas,0,0);const k=pre?c1cl((tp-(tb-w[0]))/w[0]):1-c1cl((tp-tb)/w[1]);
    c.save();c.globalCompositeOperation='screen';c.globalAlpha=Math.pow(k,1.4);c.fillStyle=arg||'#3d6bff';c.fillRect(0,0,W,H);c.restore();return;}
  if(kind==='fade'){const a=DV.buf(0),b=DV.buf(1);DV.shot(a,A,tp);DV.shot(b,B,tp);const k=c1cl((tp-(tb-w[0]))/(w[0]+w[1]));c.drawImage(a.canvas,0,0);c.globalAlpha=eio(k);c.drawImage(b.canvas,0,0);c.globalAlpha=1;return;}
  if(kind==='train'){const k=c1cl((tp-(tb-w[0]))/(w[0]+w[1])),a=DV.buf(0),b=DV.buf(1);DV.shot(a,A,tp);DV.shot(b,B,tp);c.drawImage((k<.5?a:b).canvas,0,0);
    const x0=lp(-1500,1400,k);c.save();c.filter='blur(6px)';c.fillStyle='#0c1012';c.fillRect(x0,-40,1500,H+80);c.fillStyle='#2a6a3c';c.fillRect(x0,1180,1500,90);
    for(let j=0;j<4;j++){c.fillStyle='rgba(255,226,170,.85)';c.fillRect(x0+90+j*360,560,250,330);}c.filter='none';c.restore();return;}
  const x=DV.buf(0);DV.shot(x,pre?A:B,tp);c.drawImage(x.canvas,0,0);}
/* ---------- субтитры ---------- */
DV.groups=[];{const Wd=DV.words,STOP=/^(и|а|в|во|на|по|за|с|со|к|ко|у|о|об|от|до|из|не|ни|что|как|перед|под|над|при|для|без|же|то|ты|вы|все|всё|его|её|их|твои|твою|твой|тебе|тебя|ведь|ещё|в|я)$/i;let cur=[];
  const fl=()=>{if(cur.length){DV.groups.push({ids:cur.slice(),a:Wd[cur[0]].a,b:Wd[cur[cur.length-1]].b});cur=[];}};
  Wd.forEach((w,i)=>{if(cur.length&&Wd[cur[0]].li!==w.li)fl();cur.push(i);const clean=w.w.replace(/[«»"]/g,''),len=cur.map(j=>Wd[j].w).join(' ').length,end=/[.,:—–!?…]$/.test(clean);
    if(end||((cur.length>=3||len>14)&&!STOP.test(clean.replace(/[^А-Яа-яЁёA-Za-z-]/g,''))))fl();});fl();}
function subDV(c,t,y0){const Wd=DV.words,S=DV.groups.filter(s=>t>=s.a-.02&&t<s.b+.22).pop();if(!S)return;const lt=t-S.a,sc=1+.05*Math.exp(-lt*20);
  const m=Wd[S.ids[0]].m,F=m?'italic 800 70px Mont':'900 72px Mont';
  const words=S.ids.map(i=>({i,s:Wd[i].w.replace(/[«»"]/g,'').replace(/[:,;.—!?…]+$/,'').replace('Духlesс','Духless').toUpperCase()}));c.save();c.font=F;
  const sp=20,lines=[];let line=[],lw=0;for(const w of words){const ww=c.measureText(w.s).width;if(line.length&&lw+sp+ww>900){lines.push([line,lw]);line=[];lw=0;}line.push(Object.assign(w,{ww}));lw+=(line.length>1?sp:0)+ww;}lines.push([line,lw]);
  c.translate(540,y0-(lines.length-1)*42);c.scale(sc,sc);
  lines.forEach(([L,w],li)=>{let x=-w/2;for(const o of L){const W0=Wd[o.i],on=t>=W0.a-.02,col=!on?'rgba(205,210,218,.62)':W0.p?'#ff86b8':W0.k?'#ffd23f':'#ffffff';
    txt(c,o.s,x+o.ww/2,li*84,{font:F,fill:col,sw:13,stroke:'rgba(6,8,12,.95)'});x+=o.ww+sp;}});c.restore();}
/* ---------- кадр ---------- */
CLIP.draw=(c,t)=>{const tp=DV.toPlan(t),i=DV.idx(tp),S=DV.shots[i],nx=DV.shots[i+1],TA=DV.tr[S.k]||['cut'],TB=nx&&(DV.tr[nx.k]||['cut']);reset(c);
  if(TB&&TW16[TB[0]]&&tp>nx.a-TW16[TB[0]][0])trDV(c,tp,i+1,nx.a,TB);
  else if(TA&&TW16[TA[0]]&&tp<S.a+TW16[TA[0]][1]&&i>0)trDV(c,tp,i,S.a,TA);
  else{const x=DV.buf(0);DV.shot(x,i,tp);c.drawImage(x.canvas,0,0);}
  reset(c);const P=DV.post[S.k]||{};bloom16(c,P.bloom??.28);vig(c,P.vig??.5,.3);grain(c,Math.floor(t*30),.032);
  reset(c);if(!DV.hide[S.k])subDV(c,t,DV.sy[S.k]||1440);};
DV.frames=()=>Math.round(DV.T*30);
