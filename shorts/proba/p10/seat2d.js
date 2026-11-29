/* seat2d.js — заготовки рук «сидит за столом» в чистом 2D nightB (29.11).
   Поза снята по точкам с картинки Gemini (вип: «вот он сделал то, что нужно») и перенесена в единицы фигуры:
   сантиметры от подбородка человека, ось Y вниз — как голова и торс (gTorsoN, d3Head).
   Рука — одна форма: плечо вдоль бока → локоть у края стола → предплечье (сужается, складки) → манжета → кисть.
   Кисти нарисованы от руки (не 3D): лежащая «тыльной стороной» и толкающая предмет; пальцы чуть согнуты.
   Использование: SEAT2D.arms(c,S,{p,cloth,F,pose:'fold',side:'R'|'L'|'both'}); p — точка подбородка на экране
   [x,y,_,s] (s — пикселей в см). mirror:true — отразить позу (левое ↔ правое). */
const SEAT2D=(()=>{
  // гладкий замкнутый/открытый контур через точки (Катмулл–Ром)
  function path(c,a,closed=true){const n=a.length,q=i=>a[(i+n)%n],e=i=>a[Math.max(0,Math.min(n-1,i))];c.beginPath();c.moveTo(a[0][0],a[0][1]);
    const m=closed?n:n-1;for(let i=0;i<m;i++){const p0=closed?q(i-1):e(i-1),p1=closed?q(i):e(i),p2=closed?q(i+1):e(i+1),p3=closed?q(i+2):e(i+2);
      c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}if(closed)c.closePath();}
  const mir=(a,m)=>m?a.map(q=>[-q[0],q[1]]):a;
  const ink=(c,S,w=1)=>{c.lineWidth=w*S.lw/S.s;c.strokeStyle=S.ol;c.lineJoin='round';c.lineCap='round';c.stroke();};
  const line=(c,S,a,w,col)=>{path(c,a,false);c.lineWidth=w*S.lw/S.s;c.strokeStyle=col;c.lineJoin='round';c.lineCap='round';c.stroke();};
  const rg=(col,a)=>{const h=col.replace('#','');const v=parseInt(h.length===3?h.split('').map(x=>x+x).join(''):h,16);return `rgba(${v>>16&255},${v>>8&255},${v&255},${a})`;};

  // ---- позы. Сторона L — рука справа на экране (у героя — левая), R — слева на экране.
  const POSE={
    fold:{ // руки сложены на столе: L лежит поперёк, кисть поверх другой руки; R — кисть ладонью вниз подвигает предмет к зрителю
      L:{up:{out:[[23.2,10.4],[25.3,15.8],[27.0,22.6],[28.1,28.3],[28.5,31.2]],inn:[[18.4,28.7],[16.7,24.4],[15.1,19.8],[14.0,15.2],[15.0,11.6],[18.6,9.4],[21.6,9.7]]},
        fore:{top:[[23.0,26.7],[18.1,28.5],[12.4,31.3],[8.5,34.1],[6.2,35.8]],end:[[5.9,38.2],[6.5,40.6],[7.6,42.3]],
              bot:[[9.2,42.3],[12.6,41.8],[18.1,40.7],[23.7,39.4],[26.6,37.4],[28.3,34.3],[28.7,31.4],[27.7,28.6]]},
        seam:[[8.5,34.2],[9.4,38.4],[9.7,42.2]],folds:[[[24.9,30.2],[23.8,33.4],[24.6,36.6]],[[21.4,31.0],[20.6,33.6],[21.3,36.3]],[[12.6,34.6],[11.9,37.2],[12.7,39.9]]],
        hand:'restL'},
      R:{up:{out:[[-23.2,10.4],[-25.3,15.8],[-27.0,22.6],[-28.1,28.3],[-28.6,31.4]],inn:[[-19.0,30.2],[-16.7,24.4],[-15.1,19.8],[-14.0,15.2],[-15.0,11.6],[-18.6,9.4],[-21.6,9.7]]},
        fore:{top:[[-25.0,30.8],[-21.5,33.0],[-15.8,33.5],[-10.2,35.4],[-7.0,37.3]],end:[[-6.6,40.2],[-6.8,44.2],[-7.6,47.4]],
              bot:[[-10.2,45.6],[-15.8,44.4],[-21.5,43.2],[-25.6,40.8],[-28.2,36.6],[-28.8,32.8],[-27.9,29.8]]},
        seam:[[-9.3,35.9],[-9.0,40.6],[-9.6,45.9]],folds:[[[-24.4,33.0],[-23.6,36.6],[-24.5,40.4]],[[-14.0,36.4],[-13.4,38.8],[-14.1,41.6]]],
        hand:'pushR'}}};
  // ---- кисти (тыльная сторона, вид сверху-спереди)
  const HAND={
    restL:{out:[[8.9,35.8],[6.0,35.9],[3.4,36.1],[1.1,36.4],[-1.1,36.6],[-2.7,37.2],[-4.1,37.9],[-5.2,38.9],[-5.7,40.0],[-5.2,40.9],[-4.0,41.7],[-3.0,42.6],[-1.9,43.5],[-0.6,43.85],[1.2,43.45],[3.0,42.75],[5.6,42.25],[8.9,42.4]],
      lines:[[[-0.85,37.6],[-2.6,38.7],[-4.5,40.1]],[[-0.1,39.4],[-1.8,40.5],[-3.3,41.6]],[[1.7,40.5],[0,41.8],[-1.9,43.0]]],
      knuck:[[0.2,37.8],[1.3,39.3],[2.7,40.6]],tend:[[[5.5,37.4],[1.7,37.9]],[[5.7,39.7],[2.6,40.4]]],shade:[[-5.7,40],[-1.9,43.5],[3,42.75],[5.6,42.25]]},
    pushR:{out:[[-9.4,38.6],[-6.6,38.7],[-3.2,41.2],[0.4,43.6],[2.6,45.8],[4.6,46.1],[6.0,46.4],[6.9,47.1],[6.7,47.9],[6.0,48.4],[6.6,49.8],[6.9,51.6],[6.5,53.4],[5.4,54.9],[3.7,55.4],[1.9,55.6],[0.2,55.3],[-1.4,54.6],[-2.8,53.6],[-4.7,52.2],[-6.4,50.4],[-7.4,48.9],[-7.9,47.4],[-9.4,47.9]],
      lines:[[[-1.3,50.4],[-0.9,52.6],[-0.6,54.8]],[[1.2,50.6],[1.6,53.0],[1.9,55.4]],[[3.6,50.4],[4.1,52.8],[4.4,55.0]]],
      thumb:[[2.4,47.0],[3.9,47.8],[5.6,48.2]],knuck:[[-2.2,48.4],[0.4,48.8],[2.9,48.8],[5.2,48.9]],nails:[[-1.9,54.0],[0.6,54.6],[3.0,54.6],[5.1,54.1]],
      shade:[[6.9,51.6],[6.5,53.4],[5.4,54.9],[3.7,55.4],[1.9,55.6],[0.2,55.3],[-1.4,54.6],[-2.8,53.6]]}};

  function upper(c,S,A,cl,m,lit){const out=mir(A.up.out,m),inn=mir(A.up.inn,m),poly=[...out,...inn];
    c.save();path(c,poly);c.fillStyle=lit?cl.c:cl.s;c.fill();c.clip();
    // объём: к локтю и к краю тела темнее, у плеча светлее
    const x0=out[0][0],xe=out[out.length-1][0],y0=out[0][1],ye=out[out.length-1][1];
    let g=c.createLinearGradient(0,y0,0,ye+2);g.addColorStop(0,rg(cl.d,0));g.addColorStop(.75,rg(cl.d,.12));g.addColorStop(1,rg(cl.d,.35));c.fillStyle=g;c.fillRect(-40,0,80,50);
    g=c.createLinearGradient(inn[2][0],0,out[2][0],0);g.addColorStop(0,rg(cl.d,lit?.28:.4));g.addColorStop(.35,rg(cl.d,0));g.addColorStop(.85,rg(cl.d,0));g.addColorStop(1,rg('#dcecff',lit?.22:.12));c.fillStyle=g;c.fillRect(-40,0,80,50);
    c.restore();
    // контур — только снаружи (рука выходит за силуэт торса) и короткая складка у подмышки
    path(c,out.slice(1),false);ink(c,S,1);
    line(c,S,inn.slice(0,3).reverse(),.7,rg(S.ol,.65));}
  function fore(c,S,A,cl,m,shadowOnly){const F=A.fore,poly=mir([...F.top,...F.end,...F.bot],m);
    if(shadowOnly){c.save();c.translate(0,1.1);c.filter=`blur(${Math.max(1,S.s*.9)}px)`;path(c,poly);c.fillStyle='rgba(3,6,12,.5)';c.fill();c.restore();return;}
    path(c,poly);c.fillStyle=cl.c;c.fill();
    c.save();path(c,poly);c.clip();
    // низ предплечья — в тени, верх — на свету
    const bot=mir(F.bot,m),top=mir(F.top,m);
    c.beginPath();c.moveTo(bot[0][0],bot[0][1]);bot.forEach(q=>c.lineTo(q[0],q[1]));for(let i=bot.length-1;i>=0;i--){const q=bot[i],t=top[Math.min(top.length-1,Math.round((1-i/(bot.length-1))*(top.length-1)))];c.lineTo(q[0]+(t[0]-q[0])*.42,q[1]+(t[1]-q[1])*.42);}c.closePath();
    c.filter=`blur(${Math.max(1,S.s*.55)}px)`;c.fillStyle=rg(cl.s,.8);c.fill();c.filter='none';
    path(c,mir(F.bot,m),false);c.lineWidth=2.2;c.strokeStyle=rg(cl.d,.55);c.stroke();
    path(c,top,false);c.lineWidth=1.6;c.strokeStyle=rg('#ffffff',.22);c.stroke();
    // манжета чуть светлее
    const sm=mir(A.seam,m),end=mir(F.end,m);c.beginPath();path(c,[...sm,...end.slice().reverse(),top[top.length-1]]);c.fillStyle=rg('#ffffff',.08);c.fill();
    c.restore();
    path(c,poly);ink(c,S,1);
    line(c,S,mir(A.seam,m),.6,rg(S.ol,.8));
    A.folds.forEach(f=>line(c,S,mir(f,m),.55,rg(cl.d,.85)));}
  function hand(c,S,H,F,m,dy=0){const out=mir(H.out,m).map(q=>[q[0],q[1]+dy]),sh=a=>mir(a,m).map(q=>[q[0],q[1]+dy]);
    c.save();c.translate(0,.9);c.filter=`blur(${Math.max(1,S.s*.7)}px)`;path(c,out);c.fillStyle='rgba(3,6,12,.45)';c.fill();c.restore();
    path(c,out);c.fillStyle=F.sk;c.fill();
    c.save();path(c,out);c.clip();
    if(H.shade){c.filter=`blur(${Math.max(1,S.s*.45)}px)`;path(c,sh(H.shade),false);c.lineWidth=2.4;c.strokeStyle=rg(F.sd,.55);c.stroke();c.filter='none';}
    const ys=out.map(q=>q[1]),y0=Math.min(...ys),y1=Math.max(...ys),g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'rgba(255,240,232,.16)');g.addColorStop(.6,'rgba(255,240,232,0)');g.addColorStop(1,rg(F.sd,.3));c.fillStyle=g;c.fillRect(-40,y0-2,80,y1-y0+4);
    (H.knuck||[]).forEach(k=>{const q=sh([k])[0];c.fillStyle='rgba(255,242,234,.1)';c.beginPath();c.ellipse(q[0],q[1],.6,.32,0,0,Math.PI*2);c.fill();});
    (H.nails||[]).forEach(k=>{const q=sh([k])[0];c.fillStyle='rgba(240,214,208,.9)';c.beginPath();c.ellipse(q[0],q[1],.55,.42,0,0,Math.PI*2);c.fill();c.lineWidth=.08;c.strokeStyle=rg(F.sd,.6);c.stroke();});
    c.restore();
    path(c,out);ink(c,S,1);
    H.lines.forEach(a=>line(c,S,sh(a),.75,S.ol));
    if(H.thumb)line(c,S,sh(H.thumb),.6,rg(S.ol,.75));
    (H.tend||[]).forEach(a=>line(c,S,sh(a),.35,rg(F.sd,.5)));}
  // одна рука: плечо → тень на столе → кисть → рукав поверх запястья
  function arm(c,S,o,side){const P=POSE[o.pose||'fold'],m=!!o.mirror,key=m?(side==='L'?'R':'L'):side,A=P[key],lit=(o.mirror?side==='L':side==='R');
    upper(c,S,A,o.cloth,m,lit);fore(c,S,A,o.cloth,m,true);hand(c,S,HAND[A.hand],o.F,m);fore(c,S,A,o.cloth,m,false);}
  // обе руки (или одна) в координатах фигуры; before(side) — нарисовать что-то под рукой (телефон)
  function arms(c,S0,o){const p=o.p,S={...S0,s:p[3]},order=o.side==='both'||!o.side?['R','L']:[o.side];
    order.forEach(sd=>{if(o.before)o.before(sd);c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);arm(c,S,o,sd);c.restore();});}
  // точка позы на экране
  const at=(p,q)=>[p[0]+q[0]*p[3],p[1]+q[1]*p[3]];
  // руки целиком с листа-эскиза (SEAT2D_ART[name], см фигуры): рукав светлый/тень, кожа светлая/тень, линии.
  // o: {p, name, cloth:{L,D}, F, fade:[y0,y1] — сверху рукав растворяется в плечах, shadow — тень на столе и на животе}
  let AC=null;
  function art(c,S0,o){const A=SEAT2D_ART[o.name];if(!A)return;const p=o.p,W=c.canvas.width,H=c.canvas.height;
    if(!AC)AC=document.createElement('canvas');AC.width=W;AC.height=H;const x=AC.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);
    const tr=cc=>{cc.translate(p[0],p[1]);cc.scale(p[3],p[3]);cc.translate(o.dx||0,o.dy||0);cc.scale(o.sx||1,o.sy||1);};
    const ring=(cc,rings)=>{cc.beginPath();rings.forEach(r=>{cc.moveTo(r[0][0],r[0][1]);for(let i=1;i<r.length;i++)cc.lineTo(r[i][0],r[i][1]);cc.closePath();});};
    const col={slvL:o.cloth.L,slvD:o.cloth.D,skinL:o.F.sk,skinD:o.F.ss,ink:S0.ol};
    if(o.shadow!==false){x.save();tr(x);x.translate(0,1.2);x.filter=`blur(${Math.max(1,p[3]*1.1)}px)`;A.sil.forEach(r=>{ring(x,r);x.fillStyle='rgba(3,6,12,.5)';x.fill('evenodd');});x.restore();
      x.save();tr(x);x.translate(0,-1.2);x.filter=`blur(${Math.max(1,p[3]*1.2)}px)`;A.sil.forEach(r=>{ring(x,r);x.fillStyle='rgba(20,26,40,.22)';x.fill('evenodd');});x.restore();x.filter='none';}
    x.save();tr(x);A.parts.forEach(pt=>{ring(x,pt.d);x.fillStyle=col[pt.c];x.fill('evenodd');});x.restore();
    // ночной свет: книзу и к краям темнее, сверху лёгкий холодный блик
    x.save();x.globalCompositeOperation='source-atop';const y0=p[1]+(o.lit0??26)*p[3],y1=p[1]+(o.lit1??44)*p[3],g=x.createLinearGradient(0,y0,0,y1);
    g.addColorStop(0,'rgba(220,236,255,.08)');g.addColorStop(.5,'rgba(6,8,14,0)');g.addColorStop(1,'rgba(6,8,14,.28)');x.fillStyle=g;x.fillRect(0,0,W,H);
    // бок в тени — как у торса (свет слева)
    if(o.shadeX){const a0=p[0]+o.shadeX[0]*p[3],a1=p[0]+o.shadeX[1]*p[3],g3=x.createLinearGradient(a0,0,a1,0);g3.addColorStop(0,'rgba(6,8,14,0)');g3.addColorStop(1,`rgba(6,8,14,${o.shadeX[2]??.4})`);x.fillStyle=g3;x.fillRect(0,0,W,H);}
    x.restore();
    if(o.fade){const f0=p[1]+o.fade[0]*p[3],f1=p[1]+o.fade[1]*p[3];x.save();x.globalCompositeOperation='destination-in';const g2=x.createLinearGradient(0,f0,0,f1);g2.addColorStop(0,'rgba(0,0,0,0)');g2.addColorStop(1,'rgba(0,0,0,1)');x.fillStyle=g2;x.fillRect(0,0,W,H);x.restore();}
    c.drawImage(AC,0,0);}
  return {POSE,HAND,arms,arm,at,path,art};})();
