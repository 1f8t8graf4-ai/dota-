"use strict";
/* «Духless» v18 (13.12; Андрей: «да начинай» — свой ролик на 2 минуты на уже записанном голосе 10.5, без трат).
   Время ролика = время голоса (vo17/d17b-герои, 150 с) + 2,5 с хвоста, как у звука mix17.
   План — d18/plan.js (из d18/plan.py): кадр режется по слову голоса, 1–2 с на кадр.
   Кадры — D8.sc[id]=(c,lt,d,t,S): lt — секунды от начала кадра, d — длина кадра. Нет кадра — карточка-заглушка.
   Здесь — общий клей: переходы, субтитры как в «Сумке» (белый, жёлтый — ключевое, курсив — реплики героев), свечение, виньетка, зерно.
   Кадры: node render.mjs d18 - <папка> shots t1,…   Ролик: N=<кадров> NW=4 node render.mjs d18 - out.mp4 (кусок — F0=<кадр>). */
CLIP.fonts=['900 40px Mont','800 40px Mont','italic 800 40px Mont','700 40px Mont','600 40px Mont','500 40px Mont','800 40px Man','600 40px Man'];
window.D8=window.D8||{};
(()=>{const D=window.D8,P=window.PLAN18,S=P.shots,WD=P.words;D.sc=D.sc||{};D.post=D.post||{};D.sy=D.sy||{};D.nosub=D.nosub||{};D.tr=D.tr||{};
  D.TAIL=2.5;D.T=P.dur+D.TAIL;D.S=S;D.W=WD;
  D.idx=t=>{let i=0;while(i+1<S.length&&t>=S[i+1].a)i++;return i;};
  D.byId=id=>S.find(s=>s.id===id);
  /* ---------- субтитры: куски по 1–3 слова, рвём на знаках ---------- */
  const G=[];let cur=[];const fl=()=>{if(cur.length){G.push({ids:cur.slice(),a:WD[cur[0]].a,b:WD[cur[cur.length-1]].b});cur=[];}};
  const STOP=/^(и|а|в|во|на|по|за|с|со|к|ко|у|о|об|от|до|из|не|ни|что|как|перед|под|над|при|для|без|же|то|ты|все|всё|его|ей|ему|её|тебе|тебя|он|она|вы|мы|я|это|там|кого|кроме|чтобы|какой|через)$/i;
  WD.forEach((w,i)=>{if(cur.length){const p=WD[cur[cur.length-1]];if(p.who!==w.who||w.a-p.b>.45)fl();}
    cur.push(i);const cl=w.w.replace(/[«»"]/g,''),len=cur.map(j=>WD[j].w).join(' ').length,end=/[.,:—–!?…]$/.test(cl);
    if(end||((cur.length>=3||len>15)&&!STOP.test(cl.replace(/[^А-Яа-яЁёA-Za-z-]/g,''))))fl();});fl();
  G.forEach((g,i)=>{const n=G[i+1];g.e=Math.min(g.b+.35,n?n.a-.02:g.b+.6);});D.G=G;
  function subLines(c,ws,maxW){const sp=c.measureText(' ').width,wd=ws.map(w=>c.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);
    if(tot<=maxW)return [[0,ws.length]];let best=1,bd=1e9;for(let k=1;k<ws.length;k++){const a=wd.slice(0,k).reduce((x,y)=>x+y,0)+sp*(k-1),b=tot-a-sp,d=Math.max(a,b);if(d<bd){bd=d;best=k;}}return [[0,best],[best,ws.length]];}
  D.subs=(c,t,y0)=>{const g=G.find(g=>t>=g.a-.03&&t<g.e);if(!g)return;const lt=t-g.a,hero=WD[g.ids[0]].who!=='васян';
    const ws=g.ids.map(i=>({i,s:WD[i].w.replace(/[«»"]/g,'').replace(/[,;:.!?…]+$/,'').replace('Духлесс','Духless').toLowerCase()})),fs=70,lh=fs*1.12,sc0=1+.06*Math.exp(-lt*18);
    c.save();reset(c);c.font=(hero?'italic 800 ':'900 ')+fs+'px Mont';c.textBaseline='middle';const LN=subLines(c,ws.map(w=>w.s),900),sp=c.measureText(' ').width;
    {/* светлый фон под строкой — мягкая тёмная подложка, иначе серые слова не читаются */const yy=y0||1500,hh=LN.length*lh+70,P8=D._lp||(D._lp=mk(60,12)),px=P8.getContext('2d',{willReadFrequently:true});px.clearRect(0,0,60,12);px.drawImage(c.canvas,0,yy-hh/2,W,hh,0,0,60,12);
      const dd=px.getImageData(0,0,60,12).data;let L=0;for(let i=0;i<dd.length;i+=4)L+=.2126*dd[i]+.7152*dd[i+1]+.0722*dd[i+2];L/=dd.length/4*255;
      if(L>.4){const a=clamp((L-.4)/.3)*.62;c.save();c.translate(540,yy);c.scale(1,hh/900);c.fillStyle=rg(c,0,0,30,0,0,560,[[0,`rgba(8,8,10,${a.toFixed(3)})`],[.6,`rgba(8,8,10,${(a*.55).toFixed(3)})`],[1,'rgba(8,8,10,0)']]);c.fillRect(-560,-560,1120,1120);c.restore();}}
    c.translate(540,y0||1500);c.scale(sc0,sc0);
    LN.forEach(([a,b],li)=>{const part=ws.slice(a,b),w=part.reduce((x,y)=>x+c.measureText(y.s).width,0)+sp*(part.length-1);let x=-w/2;const y=(li-(LN.length-1)/2)*lh;
      part.forEach(o=>{const W0=WD[o.i],on=t>=W0.a-.03,ww=c.measureText(o.s).width;c.textAlign='left';c.lineJoin='round';c.lineWidth=10;c.strokeStyle='rgba(0,0,0,.55)';c.strokeText(o.s,x,y);
        c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=18;c.fillStyle=!on?'rgba(205,210,218,.55)':W0.k?'#ffd23f':'#ffffff';c.fillText(o.s,x,y);c.shadowBlur=0;x+=ww+sp;});});c.restore();};
  /* ---------- буферы и кадр ---------- */
  const B=[];D.buf=k=>{if(!B[k])B[k]=mk(W,H);const x=B[k].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;};
  D.ph=(c,lt,d,t,s)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#151a22'],[1,'#07090c']]);c.fillRect(0,0,W,H);
    txt(c,'К'+s.k,540,640,{font:'900 150px Mont',fill:'rgba(255,255,255,.16)'});
    c.save();c.font='600 40px Mont';c.fillStyle='rgba(255,255,255,.55)';c.textAlign='center';const ws=s.kadr.split(' ');let line='',y=800;
    for(const w of ws){if(c.measureText(line+' '+w).width>860){c.fillText(line,540,y);y+=54;line=w;}else line=line?line+' '+w:w;}if(line)c.fillText(line,540,y);c.restore();
    c.fillStyle='rgba(255,210,63,.6)';c.fillRect(140,y+60,800*clamp(lt/d),6);};
  D.shot=(x,i,t,M)=>{const s=S[i];if(!s)return;reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);if(M)x.setTransform(M);
    const f=D.sc[s.id]||D.ph;x.save();try{f(x,t-s.a,s.b-s.a,t,s);if(D.after&&D.after[s.id]){reset(x);if(M)x.setTransform(M);D.after[s.id](x,t-s.a,s.b-s.a,t,s);}}catch(e){console.error('К'+s.k+' '+s.id+': '+(e&&e.stack||e));}x.restore();reset(x);};
  /* ---------- переходы В кадр: s.tr из плана, D.tr[id] — замена ---------- */
  const TW={cut:[0,.2],hard:[0,0],lids:[.34,.42],whip:[.16,.16],whipv:[.16,.16],dive:[.3,.28],flash:[.08,.26],fade:[.25,.25]};
  function lids(c,k){if(k<=0)return;const h=H*.5*k;c.save();c.fillStyle='#000';const a=h+110;
    c.beginPath();c.moveTo(-50,-10);c.lineTo(W+50,-10);c.lineTo(W+50,a*.55);c.quadraticCurveTo(540,a*1.25,-50,a*.55);c.closePath();c.fill();
    c.beginPath();c.moveTo(-50,H+10);c.lineTo(W+50,H+10);c.lineTo(W+50,H-a*.55);c.quadraticCurveTo(540,H-a*1.25,-50,H-a*.55);c.closePath();c.fill();c.restore();}
  function tr(c,t,i,kind,arg){const A=i-1,Bi=i,tb=S[i].a,w=TW[kind],pre=t<tb;
    if(kind==='cut'){const k=clamp((t-tb)/w[1]),z=1+.05*Math.pow(1-k,2),x=D.buf(0);D.shot(x,Bi,t);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();return;}
    if(kind==='lids'){if(pre){const k=Math.pow(clamp((t-(tb-w[0]))/w[0]),1.5),x=D.buf(0);D.shot(x,A,t);c.drawImage(x.canvas,0,0);lids(c,k);return;}
      const k=clamp((t-tb-.03)/w[1]),x=D.buf(1);D.shot(x,Bi,t);const bl=14*(1-k);if(bl>.3){c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(x.canvas,0,0);c.filter='none';}else c.drawImage(x.canvas,0,0);
      lids(c,1-E.outC(k));return;}
    if(kind==='whip'||kind==='whipv'){const d=w[0],p=clamp((t-(tb-d))/(2*d)),dir=arg||1,vert=kind==='whipv',Dd=vert?H:W;
      const sp=E.ioC(p),s=Dd*sp,v=Dd*(E.ioC(clamp(p+.02))-E.ioC(clamp(p-.02)))/.04/(2*d);
      const a=D.buf(0),b=D.buf(1);D.shot(a,A,t);D.shot(b,Bi,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(340,v/30*.6),n=L>6?11:1;
      for(let j=0;j<n;j++){const o=-dir*s+dir*(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);
        if(vert){c.drawImage(a.canvas,0,o);c.drawImage(b.canvas,0,o+dir*H);}else{c.drawImage(a.canvas,o,0);c.drawImage(b.canvas,o+dir*W,0);}}
      c.globalAlpha=1;return;}
    if(kind==='dive'){const p=arg||[540,960];if(pre){const k=clamp((t-(tb-w[0]))/w[0]),z=1+5*Math.pow(k,2.2),cx=lerp(p[0],540,k*k),cy=lerp(p[1],960,k*k),x=D.buf(0);
        D.shot(x,A,t,new DOMMatrix().translate(cx,cy).scale(z,z).translate(-p[0],-p[1]));c.drawImage(x.canvas,0,0);
        if(k>.15){c.save();c.globalAlpha=.26;for(const zz of [1.06,1.13]){c.save();c.translate(540,960);c.scale(zz,zz);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}c.restore();}return;}
      const k=clamp((t-tb)/w[1]),x=D.buf(1);D.shot(x,Bi,t);const z=1+.3*Math.pow(1-k,2);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();
      if(k<.6){c.save();c.globalAlpha=.22*(1-k/.6);c.translate(540,960);c.scale(z*1.08,z*1.08);c.translate(-540,-960);c.drawImage(x.canvas,0,0);c.restore();}return;}
    if(kind==='flash'){const x=D.buf(0);D.shot(x,pre?A:Bi,t);c.drawImage(x.canvas,0,0);const k=pre?clamp((t-(tb-w[0]))/w[0]):1-clamp((t-tb)/w[1]);
      c.save();c.globalCompositeOperation='screen';c.globalAlpha=Math.pow(k,1.4);c.fillStyle=arg||'#fff3df';c.fillRect(0,0,W,H);c.restore();return;}
    if(kind==='fade'){const a=D.buf(0),b=D.buf(1);D.shot(a,A,t);D.shot(b,Bi,t);const k=clamp((t-(tb-w[0]))/(w[0]+w[1]));c.drawImage(a.canvas,0,0);c.globalAlpha=E.ioS(k);c.drawImage(b.canvas,0,0);c.globalAlpha=1;return;}
    const x=D.buf(0);D.shot(x,pre?A:Bi,t);c.drawImage(x.canvas,0,0);}
  const trOf=i=>{const s=S[i];return D.tr[s.id]||[s.tr];};
  /* ---------- мост: готовые кадры старого движка (d18/bridge.js, d18/bridge.sh) ---------- */
  if(window.BR18){D.br={};const ids=Object.keys(window.BR18);
    window.PRE=async i=>{const t=i/30,f=t.toFixed(2);for(const id of ids){const s=D.byId(id);D.br[id]=(!s||t<s.a-.41||t>s.b+.41)?null:await loadImg(`/a/br/${id}/d18x---${f}.jpg`);}};
    for(const id of ids)D.sc[id]=(c,lt,d,t,s)=>{const im=D.br[id];if(!im){D.ph(c,lt,d,t,s);return;}const zm=window.BR18[id][4];
      if(zm){/* наезд внутри готового кадра: [зум в начале, в конце, x, y центра] */const z=lerp(zm[0],zm[1],E.ioS(clamp(lt/d)));c.save();c.translate(540,960);c.scale(z,z);c.translate(-zm[2],-zm[3]);c.drawImage(im,0,0,W,H);c.restore();}else c.drawImage(im,0,0,W,H);};}
  /* ---------- кадр целиком ---------- */
  CLIP.init=async()=>{if(D.init)await D.init();};
  CLIP.draw=(c,t,fi)=>{t=Math.min(t,D.T-1/30);const i=D.idx(t),s=S[i],nx=S[i+1];reset(c);
    const TA=i>0?trOf(i):null,TB=nx?trOf(i+1):null;
    if(TB&&TW[TB[0]]&&t>nx.a-TW[TB[0]][0])tr(c,t,i+1,TB[0],TB[1]);
    else if(TA&&TW[TA[0]]&&t<s.a+TW[TA[0]][1])tr(c,t,i,TA[0],TA[1]);
    else{const x=D.buf(0);D.shot(x,i,t);c.drawImage(x.canvas,0,0);}
    reset(c);const po=D.post[s.id]||{};if(po.bloom!==0)bloom(c,c.canvas,po.bloom??.22,po.bf);vig(c,po.vig??.5,.32);grain(c,fi||Math.floor(t*30),po.grain??.05);
    reset(c);if(!D.nosub[s.id])D.subs(c,t,D.sy[s.id]||1500);};
})();
