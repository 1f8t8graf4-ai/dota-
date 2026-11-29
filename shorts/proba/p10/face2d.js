/* face2d.js — лицо-рисунок (вектор с листа Gemini, tools/face_vec.py) вместо головы d3Head (29.11).
   Единицы — см от подбородка, Y вниз (как d3Head). Цвета листа перекрашиваются в «ночь» nightB:
   меньше насыщенности, холодный свет, тени глубже и синее; линии — наша обводка; по краю — холодный контур света.
   d3Head рисует его сам, если в параметрах есть art:'misha' и данные загружены. */
const FACE2D=(()=>{
  const hx=h=>{const v=parseInt(h.slice(1),16);return [(v>>16&255)/255,(v>>8&255)/255,(v&255)/255];};
  const tx=a=>'#'+a.map(v=>Math.round(Math.max(0,Math.min(1,v))*255).toString(16).padStart(2,'0')).join('');
  // «ночь»: G — параметры (можно крутить из QX: fsat, fr, fg, fb, fgam, flift)
  function night(h,G){const c=hx(h),l=.299*c[0]+.587*c[1]+.114*c[2];
    let r=c.map(v=>l+(v-l)*G.sat);r=[r[0]*G.r,r[1]*G.g,r[2]*G.b];
    r=r.map(v=>Math.pow(Math.max(0,v),G.gam));
    const sh=Math.max(0,.55-l)/.55;r=[r[0]-.02*sh,r[1]-.005*sh,r[2]+.035*sh]; // в тени синее
    return tx(r.map(v=>v*(1-G.lift)+G.lift*.12));}
  // flip: тёплые цвета (кожа, волосы) — светлое ↔ тёмное в их же диапазоне: свет приходит с другой стороны лица
  function flipCols(parts){const W=parts.filter(p=>!p.ink).map(p=>{const c=hx(p.f);return {p,c,l:.299*c[0]+.587*c[1]+.114*c[2],w:c[0]-c[2]>.07&&c[0]>=c[1]};}).filter(o=>o.w);
    if(!W.length)return {};const ar=o=>o.p.d.reduce((s,r)=>s+r.length,0);
    const sk=W.filter(o=>o.l>.35).sort((a,b)=>ar(b)-ar(a)).slice(0,6),L0=Math.min(...sk.map(o=>o.l)),L1=Math.max(...sk.map(o=>o.l)),M={};
    W.forEach(o=>{if(o.l<L0-.05||o.l>L1+.05)return;const t=L0+L1-o.l,k=t/Math.max(.05,o.l);M[o.p.f]=tx(o.c.map(v=>v*k));});return M;}
  const ring=(c,rings)=>{c.beginPath();rings.forEach(r=>{c.moveTo(r[0][0],r[0][1]);for(let i=1;i<r.length;i++)c.lineTo(r[i][0],r[i][1]);c.closePath();});};
  const memo={};
  function draw(c,S,name,P={}){const A=SEAT2D_FACE[name];if(!A)return false;
    const q=(k,d)=>typeof v2q==='function'?v2q(k,d):d;
    const G={sat:q('fsat',.62),r:q('fr',.9),g:q('fg',.93),b:q('fb',1.04),gam:q('fgam',1.1),lift:q('flift',.04)},key=name+JSON.stringify(G);
    const fl=P.flip?(memo['fl'+name]||(memo['fl'+name]=flipCols(A.parts))):{},key2=key+(P.flip?'f':'');
    const cols=memo[key2]||(memo[key2]=A.parts.map(p=>p.ink?S.ol:night(fl[p.f]||p.f,G)));
    const sc=P.artScale||1,f0=q('ff0',1.4),f1=q('ff1',3.2);
    // рисуем в отдельный слой с той же матрицей: шея листа плавно уходит в нашу (тело рисует свою шею под ней)
    const cv=c.canvas,o=document.createElement('canvas');o.width=cv.width;o.height=cv.height;const oc=o.getContext('2d');oc.setTransform(c.getTransform());
    // ниже челюсти — только в коридоре нашей шеи (воротник и плечи листа не торчат по бокам)
    {const nk=P.neckX||[-6.3,6.3],y1=f1+1;oc.beginPath();oc.moveTo(-60,-80);oc.lineTo(60,-80);oc.lineTo(60,-7);oc.lineTo(nk[1]+1.6,-2.2);oc.lineTo(nk[1],y1);oc.lineTo(nk[0],y1);oc.lineTo(nk[0]-1.6,-2.2);oc.lineTo(-60,-7);oc.closePath();oc.clip();}
    oc.save();oc.scale(sc,sc);
    A.parts.forEach((p,i)=>{if(p.ink)return;ring(oc,p.d);oc.fillStyle=cols[i];oc.fill('evenodd');});
    // холодный контур света по краю силуэта (со стороны лампы), как gRim у d3Head — под линиями
    if(P.rimDx!==0){const dx=(P.artRim??P.rimDx??-1)*.5;oc.save();ring(oc,A.sil.flat());oc.clip('evenodd');oc.translate(-dx,0);
      oc.lineWidth=q('frw',.7);oc.strokeStyle=`rgba(220,236,255,${q('frim',.3)})`;oc.lineJoin='round';ring(oc,A.sil.flat());oc.stroke();oc.restore();}
    A.parts.forEach((p,i)=>{if(!p.ink)return;ring(oc,p.d);oc.fillStyle=cols[i];oc.fill('evenodd');});
    oc.restore();
    oc.globalCompositeOperation='destination-in';const g=oc.createLinearGradient(0,f0,0,f1);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');oc.fillStyle=g;oc.fillRect(-60,-80,120,120);
    c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(o,0,0);c.restore();return true;}
  return {draw,night};})();
