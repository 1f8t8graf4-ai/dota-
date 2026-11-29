"use strict";
/* «Духless» — вип в чистом 2D nightB (29.11; Андрей: «сделай как считаешь нужным» на разбор Gemini «откатываем 3D»).
   База — принятый кадр GV11.night (28.11): та же капсула, лампа, диван, свет; люди — из dl3d.js (тень на лице по форме, разные лица).
   Правки по Андрею и Gemini:
   - плечи и рукава — один силуэт торса; предплечья лежат на столе, без светлых «полукругов» у локтя;
   - кисть со стаканом — один узел: манжета → запястье → пальцы огибают стекло, большой палец виден сквозь стекло, тень кисти;
   - вторая рука Миши лежит на телефоне: кончики пальцев на стекле телефона, тени касания;
   - предметы на столе в той же рисовке, под каждым — мягкая тень; бутылки нет (её было некуда поставить, кроме щели между локтями);
   - полумрак клуба, диван тёмный; в HUD нет красной точки.
   Кадр:  node render.mjs vip2d vip <папка> shots 1 */
CLIP.fonts=['900 84px Mont','700 30px Man','800 40px Man','600 24px Man','700 40px Play'];
const V2={},V2TY=-66,V2TC=[0,-66,70],V2TR=44;
CLIP.init=async()=>{};
CLIP.draw=(c,t)=>{(V2[Q.get('style')||'vip']||V2.vip)(c,t);};

/* ---------- стакан на столе: где он на экране и как сплюснуты круги ---------- */
function v2at(cam,x,z,r=4){const b=cam.P(x,V2TY,z),L=cam.P(x-r,V2TY,z),R=cam.P(x+r,V2TY,z),Fr=cam.P(x,V2TY,z-r),Bk=cam.P(x,V2TY,z+r),T=cam.P(x,V2TY-10,z);
  const s=(R[0]-L[0])/(2*r);return {x:b[0],y:b[1],s,e:((Fr[1]-Bk[1])/2)/(s*r),kv:(b[1]-T[1])/(10*s)};}

/* ---------- обводка одна на группу: сначала все контуры двойной толщины, потом все заливки ---------- */
function v2trace(c,a,smooth){c.beginPath();if(!smooth){c.moveTo(a[0][0],a[0][1]);for(let i=1;i<a.length;i++)c.lineTo(a[i][0],a[i][1]);c.closePath();return;}
  const m0=[(a[a.length-1][0]+a[0][0])/2,(a[a.length-1][1]+a[0][1])/2];c.moveTo(m0[0],m0[1]);for(let i=0;i<a.length;i++){const b=a[(i+1)%a.length];c.quadraticCurveTo(a[i][0],a[i][1],(a[i][0]+b[0])/2,(a[i][1]+b[1])/2);}c.closePath();}
function v2union(c,shapes,lw,col){c.save();c.lineJoin='round';c.lineCap='round';c.strokeStyle=col;c.lineWidth=2*lw;shapes.forEach(s=>{v2trace(c,s.p,s.sm);c.stroke();});
  shapes.forEach(s=>{v2trace(c,s.p,s.sm);c.fillStyle=s.fill;c.fill();if(s.shade){c.save();v2trace(c,s.p,s.sm);c.clip();s.shade();c.restore();}});c.restore();}
const v2line=(c,a,w,col)=>{c.beginPath();a.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.lineWidth=w;c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';c.stroke();};

/* ---------- стакан виски и кисть вокруг него — одним узлом ----------
   локальные единицы — см на глубине стакана, начало — центр дна, y вниз; sd: +1 — рука справа, −1 — слева, 0 — без руки.
   Пальцы — от костяшек за краем стакана до середины передней стенки (длина как у настоящих, ~9 см), кончики разной длины;
   кисть, пальцы и запястье — одна обводка; пальцы разделены только у кончиков. Свет: ключевой слева спереди, контровой — лампа сзади. */
function v2glass(c,G,o){if(o.dry){const r=o.r??4,e=G.e,kv=G.kv,sd=o.side,R=r+.85,a0=-.36,FP=(R,H,ph)=>[sd*R*Math.cos(ph),-H*kv+R*e*Math.sin(ph)],Kt=FP(R+.1,7.0+.87+.1,a0),Kb=FP(R+.05,1.98-.73-.05,a0),Kc=[(Kt[0]+Kb[0])/2,(Kt[1]+Kb[1])/2],d=o.fd,Wc=[Kc[0]+d[0]*5.6,Kc[1]+d[1]*5.6];return {hem:[Wc[0]+d[0]*1.45,Wc[1]+d[1]*1.45]};}
  const r=o.r??4,h=o.h??9.4,lv=o.lv??4.3,e=G.e,kv=G.kv,sd=o.side||0,F=o.F,S=o.S,t=o.t||0;
  const FP=(R,H,ph)=>[sd*R*Math.cos(ph),-H*kv+R*e*Math.sin(ph)];
  c.save();c.translate(G.x,G.y);c.scale(G.s,G.s);const lw=S.lw/G.s;
  // тень на столе от стакана и кисти; свет лампы сквозь виски — янтарное пятно перед стаканом
  c.save();c.globalCompositeOperation='multiply';c.translate(sd*2.4,r*e*.6);c.scale(1,e*1.05);
  c.fillStyle=RG(c,0,0,0,r*(sd?2.4:1.5),[[0,'rgba(4,7,12,.82)'],[.55,'rgba(4,7,12,.5)'],[1,'rgba(4,7,12,0)']]);c.fillRect(-14,-14,28,28);c.restore();
  c.save();c.globalCompositeOperation='screen';c.translate(-sd*.3,r*e*2.2);c.scale(1,e);c.fillStyle=RG(c,0,0,0,r*1.15,[[0,'rgba(255,165,70,.3)'],[1,'rgba(255,165,70,0)']]);c.fillRect(-8,-8,16,16);c.restore();
  const sil=()=>{c.beginPath();c.moveTo(-r,-h*kv);c.lineTo(-r,0);c.ellipse(0,0,r,r*e,0,Math.PI,0,true);c.lineTo(r,-h*kv);c.ellipse(0,-h*kv,r,r*e,0,0,Math.PI,true);c.closePath();};
  sil();c.fillStyle='rgba(150,180,210,.10)';c.fill();
  c.strokeStyle='rgba(180,205,228,.42)';c.lineWidth=lw*.7;c.beginPath();c.ellipse(0,-h*kv,r,r*e,0,Math.PI,TAU);c.stroke();
  const R=r+.85,a0=-.36,fk=o.fk||1,FG=[[7.0,1.74,1.42],[5.28,1.8,1.66],[3.56,1.7,1.5],[1.98,1.46,1.1]].map(g=>[g[0],g[1],a0+(g[2]-a0)*fk]);
  // большой палец — сзади, сквозь стекло: от верха кисти по задней стенке
  if(sd){const Ht=6.15,tw=1.9,Rt=r+.7,b0=a0+.1,b1=-1.05,N=12,top=[],bot=[];
    for(let i=0;i<=N;i++){const ph=b0+(b1-b0)*i/N,k=1-.15*i/N;top.push(FP(Rt,Ht+tw/2*k,ph));bot.push(FP(Rt,Ht-tw/2*k,ph));}
    const cap=[];for(let j=1;j<6;j++){const a=Math.PI*j/6;cap.push(FP(Rt-.2*Math.sin(a),Ht+tw/2*.85*Math.cos(a),b1-.22*Math.sin(a)));}
    const th=[...top,...cap,...bot.reverse()];
    v2trace(c,th);c.fillStyle=F.sk;c.fill();c.save();v2trace(c,th);c.clip();c.fillStyle=F.ss;c.fillRect(-12,-Ht*kv+.1,24,4);
      c.fillStyle='rgba(235,205,198,.6)';const na=FP(Rt,Ht+.15,b1+.12);c.beginPath();c.ellipse(na[0],na[1],.55,.32,0,0,TAU);c.fill();c.restore();
    c.save();sil();c.clip();v2trace(c,th);c.fillStyle='rgba(110,140,180,.32)';c.fill();c.restore();
    v2trace(c,th);c.strokeStyle=rgba(S.ol,.7);c.lineWidth=lw*.85;c.stroke();}
  // виски: тело, поверхность, лёд
  const rl=r*.9,bt=1.05;
  c.beginPath();c.moveTo(-rl,-lv*kv);c.lineTo(-rl,-bt*kv);c.ellipse(0,-bt*kv,rl,rl*e,0,Math.PI,0,true);c.lineTo(rl,-lv*kv);c.ellipse(0,-lv*kv,rl,rl*e,0,0,Math.PI,false);c.closePath();
  c.fillStyle=LG(c,-rl,0,rl,0,[[0,'#4a2a10'],[.3,'#8a5420'],[.55,'#a5682a'],[1,'#4a2a10']]);c.fill();
  c.save();c.beginPath();c.ellipse(0,-lv*kv,rl,rl*e,0,0,TAU);c.clip();c.fillStyle=LG(c,0,-lv*kv-rl*e,0,-lv*kv+rl*e,[[0,'#e2b263'],[.55,'#bf8738'],[1,'#8e5a22']]);c.fillRect(-r,-lv*kv-r,2*r,2*r);
  [[-1.25,-.5,.35],[1.35,.3,-.5]].forEach(([u,w,rot],k)=>{const cx=u,cy=-lv*kv+w*rl*e-.15,q=1.05+.1*k,bob=Math.sin(t*2.2+k*2)*.08;
    c.save();c.translate(cx,cy+bob);c.rotate(rot);c.fillStyle='rgba(222,236,246,.82)';c.beginPath();c.moveTo(-q,-q*.55);c.lineTo(q*.25,-q*.95);c.lineTo(q,-q*.2);c.lineTo(q*.2,q*.5);c.lineTo(-q*.9,q*.2);c.closePath();c.fill();
    c.fillStyle='rgba(165,190,210,.7)';c.beginPath();c.moveTo(-q*.9,q*.2);c.lineTo(q*.2,q*.5);c.lineTo(q,-q*.2);c.lineTo(q*.95,q*.25);c.lineTo(q*.15,q*.85);c.lineTo(-q*.8,q*.55);c.closePath();c.fill();
    c.fillStyle='rgba(255,255,255,.9)';c.fillRect(-q*.55,-q*.55,q*.5,q*.16);c.restore();});
  c.restore();
  c.strokeStyle='rgba(255,225,170,.55)';c.lineWidth=lw*.55;c.beginPath();c.ellipse(0,-lv*kv,rl,rl*e,0,0,TAU);c.stroke();
  // толстое дно
  c.beginPath();c.moveTo(-r,-bt*kv);c.lineTo(-r,0);c.ellipse(0,0,r,r*e,0,Math.PI,0,true);c.lineTo(r,-bt*kv);c.ellipse(0,-bt*kv,r,r*e,0,0,Math.PI,false);c.closePath();c.fillStyle='rgba(185,210,232,.22)';c.fill();
  c.strokeStyle='rgba(230,242,252,.5)';c.lineWidth=lw*.5;c.beginPath();c.ellipse(0,-bt*kv,rl,rl*e,0,.15,Math.PI-.15);c.stroke();
  // стенки, обод, блики (ключевой свет слева — полоса слева)
  c.strokeStyle='rgba(205,225,242,.8)';c.lineWidth=lw*.85;c.beginPath();c.moveTo(-r,-h*kv);c.lineTo(-r,0);c.ellipse(0,0,r,r*e,0,Math.PI,0,true);c.lineTo(r,-h*kv);c.stroke();
  c.strokeStyle='rgba(238,246,255,.95)';c.lineWidth=lw*1.05;c.beginPath();c.ellipse(0,-h*kv,r,r*e,0,0,Math.PI);c.stroke();
  c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-r*.8,-(h-1.1)*kv,r*.14,(h-2.6)*kv);c.fillStyle='rgba(255,255,255,.22)';c.fillRect(-r*.56,-(h-1.6)*kv,r*.06,(h-3.8)*kv);
  c.fillStyle='rgba(255,255,255,.28)';c.fillRect(r*.66,-(h-1.4)*kv,r*.08,(h-3.4)*kv);
  if(sd){
    // тень кисти на стекле — под мизинцем
    c.save();sil();c.clip();c.fillStyle='rgba(6,10,18,.32)';c.beginPath();for(let i=0;i<=16;i++){const p=FP(R,1.2,a0+1.5*i/16);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);}
      for(let i=16;i>=0;i--){const p=FP(R,.25,a0+1.5*i/16);c.lineTo(p[0],p[1]);}c.closePath();c.fill();c.restore();
    // тыльная сторона и запястье: от столбика костяшек к запястью по направлению предплечья fd
    const d=o.fd,n0=[-d[1],d[0]],nn=n0[1]<0?n0:[-n0[0],-n0[1]],Kt=FP(R+.1,FG[0][0]+FG[0][1]/2+.1,a0),Kb=FP(R+.05,FG[3][0]-FG[3][1]/2-.05,a0),
      Kc=[(Kt[0]+Kb[0])/2,(Kt[1]+Kb[1])/2],Wc=[Kc[0]+d[0]*5.6,Kc[1]+d[1]*5.6],wt=2.2,WT=[Wc[0]+nn[0]*wt,Wc[1]+nn[1]*wt],WB=[Wc[0]-nn[0]*wt,Wc[1]-nn[1]*wt],
      Wx=[Wc[0]+d[0]*1.6,Wc[1]+d[1]*1.6];
    o.wrist=Wc;o.hem=[Wc[0]+d[0]*1.45,Wc[1]+d[1]*1.45];
    const mid=(A,B,k,off)=>[A[0]+(B[0]-A[0])*k+nn[0]*off,A[1]+(B[1]-A[1])*k+nn[1]*off];
    const dor=[Kt,mid(Kt,WT,.45,.55),WT,[Wx[0]+nn[0]*wt,Wx[1]+nn[1]*wt],[Wx[0]-nn[0]*wt,Wx[1]-nn[1]*wt],WB,mid(Kb,WB,.5,-.8),Kb,mid(Kb,Kt,.5,-sd*.0)];
    const finger=(Hc,w,a1)=>{const N=18,top=[],bot=[];for(let i=0;i<=N;i++){const ph=a0-.06+(a1+.06-a0)*i/N,tp=1-.12*Math.pow(i/N,1.6);top.push(FP(R,Hc+w/2*tp,ph));bot.push(FP(R,Hc-w/2*tp,ph));}
      const cap=[],ca=(w*.5*.9)/R;for(let j=1;j<8;j++){const a=Math.PI*j/8;cap.push(FP(R-.3*Math.sin(a),Hc+(w/2)*.88*Math.cos(a),a1+ca*Math.sin(a)));}
      return {top,bot,p:[...top,...cap,...bot.slice().reverse()]};};
    const FF=FG.map(g=>finger(...g)),litX=.3;
    const shDor=()=>{c.fillStyle=sd>0?F.ss:F.sk;c.fillRect(-30,-30,60,60);if(sd<0){c.fillStyle=F.ss;c.beginPath();c.moveTo(Kb[0]-4,Kb[1]+3);c.lineTo(WB[0]-4,WB[1]+3);c.lineTo(WB[0]+nn[0]*1.5,WB[1]+nn[1]*1.5);c.lineTo(Kb[0]+nn[0]*1.7,Kb[1]+nn[1]*1.7);c.closePath();c.fill();}
      c.fillStyle=rgba(F.rim,.45);c.beginPath();c.moveTo(Kt[0],Kt[1]);c.lineTo(WT[0],WT[1]);c.lineTo(WT[0]-nn[0]*.5,WT[1]-nn[1]*.5);c.lineTo(Kt[0]-nn[0]*.4,Kt[1]-nn[1]*.4);c.closePath();c.fill();};
    const shF=(f,w)=>()=>{c.fillStyle=F.sk;c.fillRect(-30,-30,30+litX,60);c.fillStyle=rgba(F.sd,.38);c.beginPath();f.bot.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=f.bot.length-1;i>=0;i--)c.lineTo(f.bot[i][0],f.bot[i][1]-w*.3);c.closePath();c.fill();
      c.fillStyle='rgba(255,238,228,.2)';c.beginPath();f.top.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=f.top.length-1;i>=0;i--)c.lineTo(f.top[i][0],f.top[i][1]+w*.2);c.closePath();c.fill();};
    // снизу вверх: мизинец, безымянный, средний, указательный — верхний палец ложится на нижний
    v2union(c,[{p:dor,sm:true,fill:sd>0?F.ss:F.sk,shade:shDor},...FF.map((f,k)=>({p:f.p,fill:F.ss,shade:shF(f,FG[k][1])})).reverse()],lw,S.ol);
    // пальцы разделены у кончиков; ногти; сгибы
    FG.forEach(([Hc,w,a1],k)=>{if(k<3){const g=FG[k+1],ae=Math.min(a1,g[2]),pts=[];for(let i=0;i<=10;i++){const ph=ae-.95+.95*i/10;pts.push(FP(R,Hc-w/2*(1-.12*Math.pow((ph-a0)/(a1-a0),1.6)),ph));}v2line(c,pts,lw*.8,S.ol);}
      const pn=FP(R+.02,Hc+w*.06,a1-.08);c.fillStyle='rgba(238,210,204,.85)';c.beginPath();c.ellipse(pn[0]+sd*.05,pn[1],.42,w*.26,0,0,TAU);c.fill();c.strokeStyle=rgba(F.sd,.55);c.lineWidth=lw*.4;c.stroke();
      [.5,.76].forEach(kk=>{const ph=a0+(a1-a0)*kk,p0=FP(R,Hc+w*.4,ph),p1=FP(R,Hc-w*.1,ph+.04);v2line(c,[p0,[(p0[0]+p1[0])/2-sd*.18,(p0[1]+p1[1])/2],p1],lw*.42,rgba(F.sd,.8));});});
    // костяшки
    FG.forEach(([Hc,w])=>{const p=FP(R+.25,Hc,a0+.04);c.beginPath();c.arc(p[0],p[1],w*.4,sd>0?-1.2:Math.PI-1.95,sd>0?1.2:Math.PI+1.95);c.strokeStyle=rgba(F.sd,.7);c.lineWidth=lw*.45;c.stroke();});
    // манжета — поверх запястья
    const cw=2.65,C0=[Wc[0]+d[0]*.1,Wc[1]+d[1]*.1],C1=o.hem,cuff=[[C0[0]+nn[0]*cw,C0[1]+nn[1]*cw],[C1[0]+nn[0]*cw*1.03,C1[1]+nn[1]*cw*1.03],[C1[0]-nn[0]*cw*1.03,C1[1]-nn[1]*cw*1.03],[C0[0]-nn[0]*cw,C0[1]-nn[1]*cw]];
    v2union(c,[{p:cuff,fill:o.cuff[0],shade:()=>{c.fillStyle=o.cuff[1];c.beginPath();c.moveTo(C0[0],C0[1]);c.lineTo(C1[0],C1[1]);c.lineTo(C1[0]-nn[0]*4,C1[1]-nn[1]*4);c.lineTo(C0[0]-nn[0]*4,C0[1]-nn[1]*4);c.closePath();c.fill();
      c.fillStyle=rgba(F.rim,.35);c.fillRect(-30,-30,0,0);}}],lw*.9,S.ol);
  }
  c.restore();return o;}

/* ---------- рукав от локтя до края манжеты (экранные точки, ширины в px): у локтя без контура — уходит в тень торса ---------- */
function v2sleeve(c,S,pts0,ws0,col,shd,o={}){
  // кривая через точки (Катмулл — Ром), ширина плавно: у локтя шире, к манжете уже
  const K=[],n0=pts0.length;for(let i=0;i<n0-1;i++){const a=pts0[Math.max(0,i-1)],b=pts0[i],q=pts0[i+1],e=pts0[Math.min(n0-1,i+2)];
    for(let k=0;k<8;k++){const u=k/8,u2=u*u,u3=u2*u,f=j=>.5*(2*b[j]+(-a[j]+q[j])*u+(2*a[j]-5*b[j]+4*q[j]-e[j])*u2+(-a[j]+3*b[j]-3*q[j]+e[j])*u3);K.push([f(0),f(1),d3lp(ws0[i],ws0[i+1],u)]);}}
  K.push([pts0[n0-1][0],pts0[n0-1][1],ws0[n0-1]]);
  const n=K.length,pts=K.map(k=>[k[0],k[1]]),ws=K.map((k,i)=>k[2]*(1+.08*Math.sin(Math.PI*Math.min(1,i/(n*.55)))));
  const Lp=[],Rp=[];for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,w=ws[i]/2;
    Lp.push([pts[i][0]+nx*w,pts[i][1]+ny*w]);Rp.push([pts[i][0]-nx*w,pts[i][1]-ny*w]);}
  const e0=pts[0],e1=pts[3],ex=e0[0]-e1[0],ey=e0[1]-e1[1],el=Math.hypot(ex,ey)||1,r0=ws[0]/2;
  const path=()=>{c.beginPath();c.moveTo(Lp[0][0],Lp[0][1]);for(let i=1;i<n;i++)c.lineTo(Lp[i][0],Lp[i][1]);for(let i=n-1;i>=0;i--)c.lineTo(Rp[i][0],Rp[i][1]);
    c.quadraticCurveTo(e0[0]+ex/el*r0*1.25,e0[1]+ey/el*r0*1.25,Lp[0][0],Lp[0][1]);c.closePath();};
  if(o.cast){c.save();c.globalCompositeOperation='multiply';c.shadowColor='rgba(3,6,12,.8)';c.shadowBlur=30;c.shadowOffsetY=22;path();c.fillStyle='rgba(20,28,40,.55)';c.fill();c.restore();}
  if(o.castOnly)return;
  c.save();c.beginPath();c.rect(0,0,W,H);c.arc(e0[0],e0[1],r0*2.1,0,TAU,true);c.clip('evenodd');path();c.strokeStyle=S.ol;c.lineWidth=2*S.lw;c.lineJoin='round';c.stroke();c.restore();
  path();c.fillStyle=col;c.fill();
  const band=(A,k0,k1,fill)=>{c.beginPath();A.forEach((p,i)=>{const q=[d3lp(pts[i][0],A[i][0],k0),d3lp(pts[i][1],A[i][1],k0)];i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]);});
    for(let i=n-1;i>=0;i--)c.lineTo(d3lp(pts[i][0],A[i][0],k1),d3lp(pts[i][1],A[i][1],k1));c.closePath();c.fillStyle=fill;c.fill();};
  c.save();path();c.clip();const sd=o.lit>0?Rp:Lp,lt=o.lit>0?Lp:Rp;
    band(sd,1.2,.05,shd);band(sd,1.2,.62,rgba(o.deep||'#05070c',.28));
    if(o.rim)band(lt,1.2,.78,rgba(o.rim,.34));
    band(lt,.62,.35,'rgba(255,255,255,.07)');
    // складки ткани у локтя и у манжеты
    if(o.fold){c.strokeStyle=rgba(o.fold,.85);c.lineWidth=2;c.lineCap='round';[[.18,.22],[.3,-.18],[.72,.12]].forEach(([k,off])=>{const i=Math.floor(k*(n-1)),m=pts[i],w=ws[i],dx=pts[Math.min(n-1,i+1)][0]-pts[Math.max(0,i-1)][0],dy=pts[Math.min(n-1,i+1)][1]-pts[Math.max(0,i-1)][1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,tx=dx/dd,ty=dy/dd;
      c.beginPath();c.moveTo(m[0]+nx*w*(.42+off*.3),m[1]+ny*w*(.42+off*.3));c.quadraticCurveTo(m[0]+tx*w*.18+nx*w*off,m[1]+ty*w*.18+ny*w*off,m[0]-nx*w*.05+tx*w*.05,m[1]-ny*w*.05+ty*w*.05);c.stroke();});}
    {const g=LG(c,e0[0],e0[1],d3lp(e0[0],pts[n-1][0],.5),d3lp(e0[1],pts[n-1][1],.5),[[0,rgba(o.deep||'#05070c',.78)],[.4,rgba(o.deep||'#05070c',.26)],[1,rgba(o.deep||'#05070c',0)]]);c.fillStyle=g;c.fillRect(0,0,W,H);}
  c.restore();
  if(o.cuffSeam){const i=Math.floor(n*.86),a=Lp[i],b=Rp[i];v2line(c,[a,b],S.lw*.8,o.cuffSeam);}}

/* ---------- телефон на столе (айфон 4S) ---------- */
function v2phone(c,cam,P0,ang,o={}){const ca=Math.cos(ang),sa=Math.sin(ang),hw=2.93,hl=5.76,th=.93,y0=V2TY,y1=V2TY-th;
  const pt=(u,v,y)=>{const q=cam.P(P0[0]+u*ca-v*sa,y,P0[1]+u*sa+v*ca);return [q[0],q[1]];};
  const rr=y=>{const a=[],R=.86;[[hw-R,hl-R,0],[-(hw-R),hl-R,Math.PI/2],[-(hw-R),-(hl-R),Math.PI],[hw-R,-(hl-R),Math.PI*1.5]].forEach(([cu,cv,a0])=>{for(let k=0;k<=5;k++){const a1=a0+k/5*Math.PI/2;a.push(pt(cu+R*Math.cos(a1),cv+R*Math.sin(a1),y));}});return a;};
  const poly=a=>{c.beginPath();a.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();};
  {const q=cam.P(P0[0],y0,P0[1]-1.2),s=q[3];c.save();c.globalCompositeOperation='multiply';c.translate(q[0],q[1]);c.rotate(-ang*.5);c.scale(1,.5);c.fillStyle=RG(c,0,0,0,hl*s*1.15,[[0,'rgba(3,6,12,.8)'],[.6,'rgba(3,6,12,.42)'],[1,'rgba(3,6,12,0)']]);c.fillRect(-hl*s*1.3,-hl*s*1.3,hl*s*2.6,hl*s*2.6);c.restore();}
  const lo=rr(y0),hi=rr(y1),hs=cam.P(P0[0],y1,P0[1])[3];
  c.strokeStyle='#0c0f17';c.lineWidth=4.6;c.lineJoin='round';poly(lo);c.stroke();poly(hi);c.stroke();
  poly(lo);c.fillStyle='#59636e';c.fill();
  for(let i=0;i<lo.length;i++){const j=(i+1)%lo.length;c.beginPath();c.moveTo(lo[i][0],lo[i][1]);c.lineTo(lo[j][0],lo[j][1]);c.lineTo(hi[j][0],hi[j][1]);c.lineTo(hi[i][0],hi[i][1]);c.closePath();c.fillStyle='#69737e';c.fill();}
  poly(hi);c.fillStyle='#07090d';c.fill();
  const sc=[pt(-2.55,-3.75,y1),pt(2.55,-3.75,y1),pt(2.55,3.75,y1),pt(-2.55,3.75,y1)];poly(sc);c.fillStyle='#0c1118';c.fill();
  if(o.screen){const cv=o.screen,tv=o.toViewer,p00=tv?pt(-2.55,3.75,y1):pt(2.55,-3.75,y1),p10=tv?pt(2.55,3.75,y1):pt(-2.55,-3.75,y1),p01=tv?pt(-2.55,-3.75,y1):pt(2.55,3.75,y1);c.save();poly(sc);c.clip();
    c.transform((p10[0]-p00[0])/cv.width,(p10[1]-p00[1])/cv.width,(p01[0]-p00[0])/cv.height,(p01[1]-p00[1])/cv.height,p00[0],p00[1]);c.drawImage(cv,0,0);c.restore();}
  c.save();poly(hi);c.clip();const g0=pt(-hw,hl,y1),g1=pt(hw,-hl,y1);c.fillStyle=LG(c,g0[0],g0[1],g1[0],g1[1],[[0,'rgba(170,200,235,0)'],[.4,'rgba(170,200,235,0)'],[.5,'rgba(190,215,245,.2)'],[.6,'rgba(170,200,235,0)']]);c.fillRect(0,0,W,H);c.restore();
  const fl=o.screen&&!o.toViewer?-1:1,hb=pt(0,-4.95*fl,y1),ep=pt(0,5.0*fl,y1);c.strokeStyle='#3b4450';c.lineWidth=Math.max(1,hs*.12);c.beginPath();c.ellipse(hb[0],hb[1],hs*.45,hs*.45*.5,0,0,TAU);c.stroke();
  c.fillStyle='#2a313a';c.beginPath();c.ellipse(ep[0],ep[1],hs*.55,hs*.1,0,0,TAU);c.fill();
  poly(hi);c.strokeStyle='#b9c4cf';c.lineWidth=Math.max(1,hs*.13);c.stroke();
  if(o.screen){const q=cam.P(P0[0],y1,P0[1]);o.glowAt=[q[0],q[1],q[3]];}
  return {pt,top:y1};}

/* ---------- ладонь на столе (вид сверху-спереди): одна обводка на ладонь, пальцы и большой палец ----------
   W — запястье (x,z), fd — куда смотрят пальцы, hand — 'L' | 'R'; onP(x,z) — подъём над столом (телефон) */
function v2flatHand(c,cam,o){const F=o.F,S=o.S,W0=o.W,f=V3.n([o.fd[0],0,o.fd[1]]),vL=[f[2],-f[0]],v=o.hand==='L'?vL:[-vL[0],-vL[1]];
  const onP=o.onPhone||(()=>0),P=(u,w,hgt)=>{const x=W0[0]+u*f[0]+w*v[0],z=W0[1]+u*f[2]+w*v[1],q=cam.P(x,V2TY-hgt-onP(x,z),z);return [q[0],q[1]];};
  const sz=cam.P(W0[0],V2TY,W0[1])[3],lw=S.lw;
  const finger=(bu,bw,a,L,wd,h0,h1)=>{const du=Math.cos(a),dw=Math.sin(a),nu=-dw,nw=du,N=10,top=[],bot=[];
    for(let i=0;i<=N;i++){const k=i/N,u=bu+du*L*k,w=bw+dw*L*k,hh=d3lp(h0,h1,Math.pow(k,1.3)),hw=wd/2*(1-.1*k);top.push([u+nu*hw,w+nw*hw,hh]);bot.push([u-nu*hw,w-nw*hw,hh]);}
    const cap=[];for(let j=1;j<7;j++){const a2=Math.PI*j/7,cu=bu+du*L,cw=bw+dw*L;cap.push([cu+du*wd*.46*Math.sin(a2)+nu*wd/2*.9*Math.cos(a2),cw+dw*wd*.46*Math.sin(a2)+nw*wd/2*.9*Math.cos(a2),h1]);}
    return [...top,...cap,...bot.reverse()];};
  // пальцы вместе, чуть веером; указательный и средний — кончиками на телефоне
  const FING=[[9.3,2.7,.04,6.0,1.8,3.1,.9],[9.75,.9,.01,6.7,1.88,3.2,.9],[9.6,-.9,-.02,6.2,1.78,3.1,.85],[9.0,-2.65,-.06,4.9,1.58,2.8,.85]];
  const thumb=finger(2.4,3.3,.5,5.0,2.15,3.6,1.7);
  const palm=[[-.6,-2.55,4.4],[4.6,-3.4,4.0],[8.9,-3.6,3.2],[9.7,-1.85,3.3],[10.0,.1,3.4],[9.75,2.05,3.3],[9.1,3.55,3.2],[5.6,3.8,3.8],[2.4,3.35,4.2],[-.6,2.65,4.4]];
  const proj=a=>a.map(q=>P(q[0],q[1],q[2])),base=a=>a.map(q=>P(q[0],q[1],q[2]*.55));
  // тень ладони на столе и телефоне
  {const q=P(7,0,0);c.save();c.globalCompositeOperation='multiply';c.translate(q[0],q[1]+sz*1.5);c.scale(1,.5);c.fillStyle=RG(c,0,0,0,sz*11,[[0,'rgba(3,6,12,.8)'],[.5,'rgba(3,6,12,.45)'],[1,'rgba(3,6,12,0)']]);c.fillRect(-sz*12,-sz*12,sz*24,sz*24);c.restore();}
  const FP2=FING.map(F2=>finger(...F2));
  const shTop=pa=>()=>{const xs=pa.map(p=>p[0]),x0=Math.min(...xs),x1=Math.max(...xs),ys=pa.map(p=>p[1]),y0=Math.min(...ys),y1=Math.max(...ys);
    c.fillStyle=F.ss;c.fillRect(x0+(x1-x0)*.66,y0-5,(x1-x0),y1-y0+10);c.fillStyle=LG(c,0,y0,0,y1,[[0,'rgba(255,238,228,.16)'],[.5,'rgba(255,238,228,0)'],[1,rgba(F.sd,.28)]]);c.fillRect(x0-5,y0-5,x1-x0+10,y1-y0+10);};
  const sh=[];
  // толщина: основание (бок к камере) — в тени, поверх — верх кисти
  [thumb,palm,...FP2].forEach(a=>sh.push({p:base(a),sm:true,fill:F.ss,shade:()=>{c.fillStyle=rgba(F.sd,.45);c.fillRect(0,0,W,H);}}));
  const pt=proj(thumb),pp=proj(palm);sh.push({p:pt,sm:true,fill:F.sk,shade:shTop(pt)});sh.push({p:pp,sm:true,fill:F.sk,shade:shTop(pp)});
  FP2.slice().reverse().forEach(a=>{const pa=proj(a);sh.push({p:pa,sm:true,fill:F.sk,shade:shTop(pa)});});
  v2union(c,sh,lw,S.ol);
  // пальцы разделены линиями у кончиков, ногти, сгибы, костяшки
  FING.forEach((F2,k)=>{const [bu,bw,an,L,wd,h0,h1]=F2,du=Math.cos(an),dw=Math.sin(an),nu=-dw,nw=du;
    if(k<3){const pts=[];for(let i=0;i<=6;i++){const kk=.35+.65*i/6,u=bu+du*L*kk-nu*wd/2*.95,w=bw+dw*L*kk-nw*wd/2*.95;pts.push(P(u,w,d3lp(h0,h1,Math.pow(kk,1.3))+.05));}v2line(c,pts,lw*.85,S.ol);}
    const nb=P(bu+du*(L-1.45),bw+dw*(L-1.45),h1+.3),ne=P(bu+du*(L-.2),bw+dw*(L-.2),h1+.22);
    c.save();c.translate((nb[0]+ne[0])/2,(nb[1]+ne[1])/2);c.rotate(Math.atan2(ne[1]-nb[1],ne[0]-nb[0]));c.fillStyle='rgba(236,208,202,.9)';c.beginPath();c.ellipse(0,0,Math.hypot(ne[0]-nb[0],ne[1]-nb[1])/2,wd*sz*.28,0,0,TAU);c.fill();c.strokeStyle=rgba(F.sd,.6);c.lineWidth=1;c.stroke();c.restore();
    [.4,.68].forEach(kk=>{const p=P(bu+du*L*kk,bw+dw*L*kk,d3lp(h0,h1,kk)+.3),s=sz*wd*.34,ang=Math.atan2(P(bu+du*L*kk+nu,bw+dw*L*kk+nw,1)[1]-p[1],P(bu+du*L*kk+nu,bw+dw*L*kk+nw,1)[0]-p[0]);
      c.save();c.translate(p[0],p[1]);c.rotate(ang);v2line(c,[[-s,0],[0,s*.25],[s,0]],1.3,rgba(F.sd,.7));c.restore();});
    const kp=P(bu-.1,bw,h0+.25);c.beginPath();c.ellipse(kp[0],kp[1],sz*wd*.34,sz*wd*.18,Math.atan2(f[2],f[0])*0,Math.PI*1.05,Math.PI*1.95);c.strokeStyle=rgba(F.sd,.65);c.lineWidth=1.2;c.stroke();});
  // сухожилия на тыльной стороне
  [[2.75,2.9],[.9,.95],[-.9,-.92]].forEach(([w0,w1])=>v2line(c,[P(3.4,w0*.6,4.0),P(8.6,w1,3.3)],1.1,rgba(F.sd,.45)));
  return {wrist:P(-.4,0,4.4),half:Math.hypot(P(-.4,2.7,4.4)[0]-P(-.4,-2.7,4.4)[0],P(-.4,2.7,4.4)[1]-P(-.4,-2.7,4.4)[1])/2,dir:(()=>{const a=P(-.4,0,4.4),b=P(-4,0,4.4);return Math.atan2(b[1]-a[1],b[0]-a[0]);})(),cuffP:(k)=>P(-.4-k,0,4.4),cuffW:(k,w)=>[P(-.4-k,w,4.4),P(-.4-k,-w,4.4)]};}

/* ---------- HUD без красной точки ---------- */
function v2hud(c,loc){c.save();c.fillStyle=LG(c,0,0,0,190,[[0,'rgba(4,6,10,.55)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,190);
  txt(c,loc,62,92,{font:'700 30px Man',fill:'rgba(255,255,255,.9)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});c.restore();}

/* ---------- общее: капсула, люди, стол ---------- */
function v2room(c,t,cam,o={}){const S={ol:'#0c0f17',lw:2.3,flat:true},TY=V2TY,V2TR=o.TR||44,V2TC=o.TC||[0,-66,70];
  const MIp=cam.P(...(o.MI||[-24.5,-101,124])),VAp=cam.P(...(o.VA||[26.5,-103,136])),LPp=cam.P(2,-130,252),LP=[LPp[0],LPp[1]];
  capsuleN(c,cam,LP);
  [MIp,VAp].forEach(p=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,p[0],p[1]+26*p[3],0,38*p[3],[[0,'rgba(10,14,24,.75)'],[1,'rgba(10,14,24,0)']]);c.fillRect(0,0,W,H);c.restore();});
  const rimY=x=>{const dx=Math.max(-V2TR+.5,Math.min(V2TR-.5,x));return cam.P(dx,TY,V2TC[2]+Math.sqrt(V2TR*V2TR-dx*dx))[1];};
  const wx=X=>{let lo=-60,hi=60;for(let i=0;i<30;i++){const m=(lo+hi)/2;if(cam.P(m,TY,100)[0]<X)lo=m;else hi=m;}return lo;};
  // люди — слоем: торс и голова, низ уходит за стол; у края стола тело темнеет
  const L=mk(W,H),lc=L.getContext('2d');
  const draw=(cc,p,fn,P)=>{cc.save();cc.translate(p[0],p[1]);cc.scale(p[3],p[3]);fn(cc,{...S,s:p[3]},P);cc.restore();};
  const tyM=(rimY(-48)-MIp[1])/MIp[3],tyV=(rimY(46)-VAp[1])/VAp[3];
  const bl=((t+.4)%3.4)<.12,bv=((t+1.7)%3.9)<.12;
  const PM={F:D3FM,dx:1.0+.25*Math.sin(t*1.1),tilt:.05,ty:tyM,open:bl?.05:.44,look:.14,talk:0,browsUp:0,...(o.PM||{})};
  const PV={F:D3FV,dx:-1.3,tilt:-.07,ty:tyV,open:bv?.05:.5,look:-.42,talk:0,...(o.PV||{})};
  draw(lc,VAp,d3Vadim,PV);draw(lc,MIp,d3Misha,PM);
  lc.save();lc.globalCompositeOperation='source-atop';for(let x=0;x<W;x+=3){const y=rimY(wx(x+1.5));lc.fillStyle=LG(lc,0,y-160,0,y,[[0,"rgba(6,8,14,0)"],[1,"rgba(6,8,14,.66)"]]);lc.fillRect(x,y-160,3,160);}lc.restore();
  c.drawImage(L,0,0);
  // стол: матовое стекло в стальном кольце
  const rim=[];for(let i=0;i<=120;i++){const a=i/120*TAU;rim.push(cam.P(V2TC[0]+Math.cos(a)*V2TR,TY,V2TC[2]+Math.sin(a)*V2TR));}
  const fy=rimY(0);
  PP(c,rim);c.fillStyle='#22333e';c.fill();
  c.save();PP(c,rim);c.clip();c.fillStyle=LG(c,0,fy,0,fy+480,[[0,'#34495a'],[.35,'#25384a'],[1,'#111a23']]);c.fillRect(0,0,W,H);
  {const rl=cam.P(2,TY,104);c.save();c.translate(rl[0],rl[1]);c.scale(1.8,.34);c.fillStyle=RG(c,0,0,0,170,[[0,'rgba(220,238,255,.4)'],[.4,'rgba(220,238,255,.11)'],[1,'rgba(220,238,255,0)']]);c.fillRect(-180,-180,360,360);c.restore();}
  [MIp,VAp].forEach(p=>{const q=[p[0],rimY(wx(p[0]))+10];c.save();c.globalCompositeOperation='multiply';c.translate(q[0],q[1]);c.scale(1,.28);c.fillStyle=RG(c,0,0,0,300,[[0,'rgba(4,7,12,.7)'],[1,'rgba(4,7,12,0)']]);c.fillRect(-320,-320,640,640);c.restore();});
  c.restore();
  c.strokeStyle='#8fa3b4';c.lineWidth=7;PP(c,rim);c.stroke();c.strokeStyle='rgba(226,238,248,.85)';c.lineWidth=2;c.beginPath();rim.slice(66,112).forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();c.strokeStyle='#0c0f17';c.lineWidth=2;PP(c,rim);c.stroke();
  const rimS=X=>rimY(wx(X));
  return {S,LP,MIp,VAp,rimS};}
/* ---------- рука целиком: плечо → вдоль бока вниз → локоть на краю стола → предплечье → край манжеты ----------
   одна трубка; у плеча растворяется в торсе (контура вокруг плеча нет), со стороны груди — только короткая складка у подмышки;
   контур целиком — у предплечья, которое лежит на столе перед телом. who: {p — человек на экране, side −1/+1 — бок, cloth}. */
let V2AC=null;
function v2arm(c,S,o){const p=o.p,s=p[3],sd=o.side,cl=o.cloth,Hm=o.hem,E=o.elbow;
  const P0=[p[0]+sd*19.2*s,p[1]+11*s],P1=[p[0]+sd*20.3*s,d3lp(P0[1],E[1],.55)],dH=Math.hypot(Hm[0]-E[0],Hm[1]-E[1]),F1=[d3lp(E[0],Hm[0],.5),d3lp(E[1],Hm[1],.5)-.04*dH];
  const P=[P0,P1,E,F1,Hm],WS=[10.4*s,10.2*s,9.2*s,d3lp(8.6*s,o.hw*1.15,.5),o.hw];
  const K=[],N=10;for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],q=P[i+1],e=P[Math.min(P.length-1,i+2)];
    for(let k=0;k<N;k++){const u=k/N,u2=u*u,u3=u2*u,f=j=>.5*(2*b[j]+(-a[j]+q[j])*u+(2*a[j]-5*b[j]+4*q[j]-e[j])*u2+(-a[j]+3*b[j]-3*q[j]+e[j])*u3);K.push([f(0),f(1),d3lp(WS[i],WS[i+1],u*u*(3-2*u))]);}}
  K.push([Hm[0],Hm[1],WS[4]]);const n=K.length,iE=2*N;
  const Lp=[],Rp=[];for(let i=0;i<n;i++){const a=K[Math.max(0,i-1)],b=K[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,w=K[i][2]/2;
    Lp.push([K[i][0]+nx*w,K[i][1]+ny*w]);Rp.push([K[i][0]-nx*w,K[i][1]-ny*w]);}
  // на сгибе внутренний край не должен идти назад (иначе петля и зигзаг): такие точки прижимаем к последней верной
  [Lp,Rp].forEach(A=>{let j=0;for(let i=1;i<n;i++){const a=K[Math.max(0,i-1)],b=K[Math.min(n-1,i+1)],tx=b[0]-a[0],ty=b[1]-a[1];
    if((A[i][0]-A[j][0])*tx+(A[i][1]-A[j][1])*ty<=0)A[i]=[A[j][0],A[j][1]];else j=i;}});
  const out=sd>0?Rp:Lp,inn=sd>0?Lp:Rp;
  const path=(cc,from=0)=>{cc.beginPath();cc.moveTo(Lp[from][0],Lp[from][1]);for(let i=from+1;i<n;i++)cc.lineTo(Lp[i][0],Lp[i][1]);for(let i=n-1;i>=from;i--)cc.lineTo(Rp[i][0],Rp[i][1]);cc.closePath();};
  const line=(cc,A,i0,i1,w,col)=>{cc.beginPath();for(let i=i0;i<=i1;i++){i>i0?cc.lineTo(A[i][0],A[i][1]):cc.moveTo(A[i][0],A[i][1]);}cc.lineWidth=w;cc.strokeStyle=col;cc.lineCap='round';cc.lineJoin='round';cc.stroke();};
  if(o.castOnly){c.save();c.globalCompositeOperation='multiply';c.shadowColor='rgba(3,6,12,.8)';c.shadowBlur=30;c.shadowOffsetY=20;path(c,iE-2);c.fillStyle='rgba(20,28,40,.55)';c.fill();c.restore();return;}
  if(!V2AC)V2AC=mk(W,H);const ac=V2AC.getContext('2d');ac.setTransform(1,0,0,1,0,0);ac.clearRect(0,0,W,H);ac.globalCompositeOperation='source-over';
  // контур: снаружи — весь, со стороны груди — от локтя; поперёк — край рукава
  ac.lineJoin='round';ac.lineCap='round';line(ac,out,0,n-1,2*S.lw,S.ol);line(ac,inn,iE-3,n-1,2*S.lw,S.ol);ac.beginPath();ac.moveTo(Lp[n-1][0],Lp[n-1][1]);ac.lineTo(Rp[n-1][0],Rp[n-1][1]);ac.lineWidth=2*S.lw;ac.strokeStyle=S.ol;ac.stroke();
  path(ac);ac.fillStyle=sd>0?cl.s:cl.c;ac.fill();
  ac.save();path(ac);ac.clip();
    const band=(A,k0,k1,fill)=>{ac.beginPath();A.forEach((q,i)=>{const r=[d3lp(K[i][0],A[i][0],k0),d3lp(K[i][1],A[i][1],k0)];i?ac.lineTo(r[0],r[1]):ac.moveTo(r[0],r[1]);});for(let i=n-1;i>=0;i--)ac.lineTo(d3lp(K[i][0],A[i][0],k1),d3lp(K[i][1],A[i][1],k1));ac.closePath();ac.fillStyle=fill;ac.fill();};
    band(inn,1.3,.5,sd>0?cl.d:cl.s);band(inn,1.3,.82,rgba(cl.d,.5));
    if(sd>0)band(out,1.3,.8,rgba(o.rim||'#dcecff',.3));else band(out,1.3,.55,'rgba(255,255,255,.06)');
    // сгиб локтя — одна короткая дуга со стороны груди
    {const q=K[iE+2],w=q[2],m=inn[iE+2];ac.beginPath();ac.moveTo(m[0],m[1]);ac.quadraticCurveTo(d3lp(m[0],q[0],.55),d3lp(m[1],q[1],.55)-w*.12,d3lp(m[0],q[0],.9),d3lp(m[1],q[1],.9));ac.strokeStyle=rgba(cl.d,.9);ac.lineWidth=2.2;ac.lineCap='round';ac.stroke();}
    // ниже, у стола, рука в тени тела
    {const g=ac.createLinearGradient(0,P0[1],0,E[1]+.05*dH);g.addColorStop(0,'rgba(6,8,14,0)');g.addColorStop(.75,'rgba(6,8,14,.12)');g.addColorStop(1,'rgba(6,8,14,.35)');ac.fillStyle=g;ac.fillRect(0,0,W,H);}
  ac.restore();
  // складка у подмышки — коротко, со стороны груди
  line(ac,inn,1,6,S.lw*.75,rgba(S.ol,.8));
  if(o.cuffSeam){const i=Math.floor(n-1-(n-iE)*.16);ac.beginPath();ac.moveTo(Lp[i][0],Lp[i][1]);ac.lineTo(Rp[i][0],Rp[i][1]);ac.lineWidth=S.lw*.8;ac.strokeStyle=o.cuffSeam;ac.stroke();}
  // у плеча рука растворяется в торсе
  ac.globalCompositeOperation='destination-in';{const q=[d3lp(P0[0],E[0],.17),d3lp(P0[1],E[1],.17)],g=ac.createLinearGradient(P0[0],P0[1],q[0],q[1]);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,1)');ac.fillStyle=g;ac.fillRect(0,0,W,H);}
  ac.globalCompositeOperation='source-over';c.drawImage(V2AC,0,0);}
/* ---------- рука двумя кусками: плечо (почти невидимо, тело и так его показывает) и предплечье от локтя ----------
   плечо → локоть на краю стола: растворяется в торсе, контур только снаружи; предплечье — свой контур, локоть скруглён. */
function v2tube(P,WS,N=10){const K=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],q=P[i+1],e=P[Math.min(P.length-1,i+2)];
    for(let k=0;k<N;k++){const u=k/N,u2=u*u,u3=u2*u,f=j=>.5*(2*b[j]+(-a[j]+q[j])*u+(2*a[j]-5*b[j]+4*q[j]-e[j])*u2+(-a[j]+3*b[j]-3*q[j]+e[j])*u3);K.push([f(0),f(1),d3lp(WS[i],WS[i+1],u*u*(3-2*u))]);}}
  K.push([P[P.length-1][0],P[P.length-1][1],WS[WS.length-1]]);const n=K.length,Lp=[],Rp=[];
  for(let i=0;i<n;i++){const a=K[Math.max(0,i-1)],b=K[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dd=Math.hypot(dx,dy)||1,nx=-dy/dd,ny=dx/dd,w=K[i][2]/2;Lp.push([K[i][0]+nx*w,K[i][1]+ny*w]);Rp.push([K[i][0]-nx*w,K[i][1]-ny*w]);}
  [Lp,Rp].forEach(A=>{let j=0;for(let i=1;i<n;i++){const a=K[Math.max(0,i-1)],b=K[Math.min(n-1,i+1)],tx=b[0]-a[0],ty=b[1]-a[1];if((A[i][0]-A[j][0])*tx+(A[i][1]-A[j][1])*ty<=0)A[i]=[A[j][0],A[j][1]];else j=i;}});
  return {K,Lp,Rp,n};}
function v2cap(E,B,S0){const r=Math.hypot(S0[0]-E[0],S0[1]-E[1])||1,nx=(S0[0]-E[0])/r,ny=(S0[1]-E[1])/r,bx=E[0]-B[0],by=E[1]-B[1],bl=Math.hypot(bx,by)||1,dx=bx/bl,dy=by/bl,P=[];
  for(let j=0;j<=10;j++){const th=Math.PI*j/10,cs=Math.cos(th),sn=Math.sin(th);P.push([E[0]+r*(-nx*cs+dx*sn),E[1]+r*(-ny*cs+dy*sn)]);}return P;}
function v2up(c,S,o){const p=o.p,s=p[3],sd=o.side,cl=o.cloth,E=o.elbow,P0=[p[0]+sd*19.4*s,p[1]+11*s],P1=[p[0]+sd*20.4*s,d3lp(P0[1],E[1],.6)];
  const T=v2tube([P0,P1,E],[10.2*s,10*s,9.4*s]),{K,Lp,Rp,n}=T,out=sd>0?Rp:Lp,inn=sd>0?Lp:Rp;
  if(!V2AC)V2AC=mk(W,H);const ac=V2AC.getContext('2d');ac.setTransform(1,0,0,1,0,0);ac.clearRect(0,0,W,H);ac.globalCompositeOperation='source-over';
  const capE=v2cap(K[n-1],K[n-4],Rp[n-1]);
  const path=()=>{ac.beginPath();ac.moveTo(Lp[0][0],Lp[0][1]);for(let i=1;i<n;i++)ac.lineTo(Lp[i][0],Lp[i][1]);capE.forEach(q=>ac.lineTo(q[0],q[1]));for(let i=n-1;i>=0;i--)ac.lineTo(Rp[i][0],Rp[i][1]);ac.closePath();};
  ac.beginPath();out.forEach((q,i)=>i?ac.lineTo(q[0],q[1]):ac.moveTo(q[0],q[1]));ac.lineWidth=2*S.lw;ac.strokeStyle=S.ol;ac.lineJoin='round';ac.stroke();
  path();ac.fillStyle=sd>0?cl.s:cl.c;ac.fill();
  ac.save();path();ac.clip();{const g=ac.createLinearGradient(0,P0[1],0,E[1]+.5*K[n-1][2]);g.addColorStop(0,'rgba(6,8,14,0)');g.addColorStop(.7,'rgba(6,8,14,.1)');g.addColorStop(1,'rgba(6,8,14,.4)');ac.fillStyle=g;ac.fillRect(0,0,W,H);}
    if(sd>0){ac.beginPath();out.forEach((q,i)=>{const r=[d3lp(K[i][0],q[0],1.3),d3lp(K[i][1],q[1],1.3)];i?ac.lineTo(r[0],r[1]):ac.moveTo(r[0],r[1]);});for(let i=n-1;i>=0;i--)ac.lineTo(d3lp(K[i][0],out[i][0],.8),d3lp(K[i][1],out[i][1],.8));ac.closePath();ac.fillStyle=rgba(o.rim||'#dcecff',.28);ac.fill();}
  ac.restore();
  // складка у подмышки — коротко
  ac.beginPath();for(let i=2;i<=7;i++){const q=inn[i];i>2?ac.lineTo(q[0],q[1]):ac.moveTo(q[0],q[1]);}ac.lineWidth=S.lw*.75;ac.strokeStyle=rgba(S.ol,.75);ac.lineCap='round';ac.stroke();
  ac.globalCompositeOperation='destination-in';{const q=[d3lp(P0[0],E[0],.2),d3lp(P0[1],E[1],.2)],g=ac.createLinearGradient(P0[0],P0[1],q[0],q[1]);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,1)');ac.fillStyle=g;ac.fillRect(0,0,W,H);}
  ac.globalCompositeOperation='source-over';c.drawImage(V2AC,0,0);}
// предплечье: от локтя (скруглён) до края рукава; shade — 'L'|'R' сторона в тени; cast — тень на столе
function v2fore(c,S,o){const E=o.elbow,Hm=o.hem,d=Math.hypot(Hm[0]-E[0],Hm[1]-E[1]),M=[d3lp(E[0],Hm[0],.5)+(o.bow||0)*(Hm[1]-E[1])/d*d*.06,d3lp(E[1],Hm[1],.5)-(o.bow||0)*(Hm[0]-E[0])/d*d*.06];
  const T=v2tube([E,M,Hm],[o.we,d3lp(o.we,o.hw,.45),o.hw]),{K,Lp,Rp,n}=T,cl=o.cloth;
  const cap=v2cap(K[0],K[3],Lp[0]);
  const path=cc=>{cc.beginPath();cc.moveTo(Lp[0][0],Lp[0][1]);for(let i=1;i<n;i++)cc.lineTo(Lp[i][0],Lp[i][1]);for(let i=n-1;i>=0;i--)cc.lineTo(Rp[i][0],Rp[i][1]);cap.forEach(q=>cc.lineTo(q[0],q[1]));cc.closePath();};
  if(o.cast){c.save();c.globalCompositeOperation='multiply';c.shadowColor='rgba(3,6,12,.8)';c.shadowBlur=26;c.shadowOffsetY=18;path(c);c.fillStyle='rgba(20,28,40,.5)';c.fill();c.restore();}
  if(o.castOnly)return;
  c.save();path(c);c.lineWidth=2*S.lw;c.strokeStyle=S.ol;c.lineJoin='round';c.stroke();c.fillStyle=o.base||cl.c;c.fill();
  path(c);c.clip();const sdA=o.shade==='L'?Lp:Rp,ltA=o.shade==='L'?Rp:Lp;
  const band=(A,k0,k1,fill)=>{c.beginPath();A.forEach((q,i)=>{const r=[d3lp(K[i][0],q[0],k0),d3lp(K[i][1],q[1],k0)];i?c.lineTo(r[0],r[1]):c.moveTo(r[0],r[1]);});for(let i=n-1;i>=0;i--)c.lineTo(d3lp(K[i][0],A[i][0],k1),d3lp(K[i][1],A[i][1],k1));c.closePath();c.fillStyle=fill;c.fill();};
  if(o.soft){const ax=Hm[0]-E[0],ay=Hm[1]-E[1],al=Math.hypot(ax,ay)||1,nx=-ay/al,ny=ax/al,m=K[Math.floor(n/2)],w=o.we*.6,sdv=(sdA[Math.floor(n/2)][0]-m[0])*nx+(sdA[Math.floor(n/2)][1]-m[1])*ny>0?1:-1;
    const g=c.createLinearGradient(m[0]-sdv*nx*w,m[1]-sdv*ny*w,m[0]+sdv*nx*w,m[1]+sdv*ny*w);
    g.addColorStop(0,rgba(o.rim||'#dcecff',.2));g.addColorStop(.3,rgba(cl.c,0));g.addColorStop(.62,rgba(cl.s,.45));g.addColorStop(1,rgba(cl.d,.75));c.fillStyle=g;c.fillRect(0,0,W,H);}
  else{band(sdA,1.4,.12,cl.s);band(sdA,1.4,.72,rgba(cl.d,.55));band(ltA,1.4,.8,rgba(o.rim||'#dcecff',.22));}
  {const e=K[0],g=c.createRadialGradient(e[0],e[1],0,e[0],e[1],e[2]*.9);g.addColorStop(0,rgba(cl.d,.45));g.addColorStop(1,rgba(cl.d,0));c.fillStyle=g;c.fillRect(e[0]-e[2],e[1]-e[2],e[2]*2,e[2]*2);}
  // складки ткани: у сгиба локтя и у манжеты — короткие дуги поперёк
  c.strokeStyle=rgba(cl.d,.85);c.lineWidth=2;c.lineCap='round';[[.22,.55],[.62,.4],[.8,.5]].forEach(([k,len])=>{const i=Math.floor(k*(n-1)),q=K[i],A=sdA[i],B=ltA[i];c.beginPath();c.moveTo(A[0],A[1]);c.quadraticCurveTo(d3lp(A[0],B[0],len*.5)+(K[Math.min(n-1,i+2)][0]-q[0])*.6,d3lp(A[1],B[1],len*.5)+(K[Math.min(n-1,i+2)][1]-q[1])*.6,d3lp(A[0],B[0],len),d3lp(A[1],B[1],len));c.stroke();});
  c.restore();
  if(o.cuffSeam){const i=Math.floor(n-1-(n-1)*.12);v2line(c,[Lp[i],Rp[i]],S.lw*.8,o.cuffSeam);}}
function v2elbow(R,who,k=18.8){const p=who.p,s=p[3],x=p[0]+who.side*k*s;return [x,R.rimS(x)-1.6*s];}
// рука со стаканом: плечо → локоть на столе → предплечье поперёк стола → кисть со стаканом
function v2armGlass(c,cam,S,t,o){const G=v2at(cam,o.g[0],o.g[1]),sd=o.sd,el=v2elbow(o.R,o.who,o.ek);
  const k0=[G.x+sd*4.6*G.s,G.y-(4.6*G.kv+1.6*G.e)*G.s],dx=el[0]-k0[0],dy=el[1]-k0[1],dd=Math.hypot(dx,dy),fd=[dx/dd,dy/dd];
  const r=v2glass(c,G,{side:sd,F:o.F,S,fd,cuff:o.cuff,t,lv:o.lv,dry:true}),hem=[G.x+r.hem[0]*G.s,G.y+r.hem[1]*G.s];
  const FA={elbow:el,hem,we:8.6*o.who.p[3],hw:o.hw*G.s,cloth:o.who.cloth,shade:o.shade||'R',base:o.base,rim:'#dcecff'};
  v2up(c,S,{p:o.who.p,side:o.who.side,cloth:o.who.cloth,elbow:el});
  v2fore(c,S,{...FA,cast:true,castOnly:true});v2fore(c,S,FA);
  v2glass(c,G,{side:sd,F:o.F,S,fd,cuff:o.cuff,t,lv:o.lv,fk:o.fk});return G;}
/* ---------- айфон в руке экраном к зрителю: ладонь за телефоном, кончики пальцев на левом ребре, большой палец — на правом ---------- */
function v2phoneHand(c,S,o){const F=o.F,sc=o.s;c.save();c.translate(o.x,o.y);c.rotate(o.ang||0);c.scale(sc,sc);const lw=S.lw/sc,hw=2.95,hh=5.78;
  const rr=(x0,y0,x1,y1,r)=>{c.beginPath();c.moveTo(x0+r,y0);c.arcTo(x1,y0,x1,y1,r);c.arcTo(x1,y1,x0,y1,r);c.arcTo(x0,y1,x0,y0,r);c.arcTo(x0,y0,x1,y0,r);c.closePath();};
  const mx=o.flip?-1:1;
  // ладонь и запястье за телефоном
  c.save();c.scale(mx,1);
  const palm=[[-4.0,-.6],[-.2,-1.6],[4.2,-.7],[4.55,2.6],[4.0,5.9],[2.9,8.4],[2.75,10.6],[-2.75,10.6],[-2.9,8.4],[-3.8,5.9],[-4.3,2.6]];
  v2union(c,[{p:palm,sm:true,fill:F.sk,shade:()=>{c.fillStyle=F.ss;c.fillRect(mx>0?1.2:-7.2,-3,6,16);c.fillStyle=rgba(F.sd,.35);c.fillRect(-6,7.6,12,4);}}],lw,S.ol);c.restore();
  // телефон: ребро справа (чуть повёрнут), стекло, экран
  rr(-hw+.18,-hh,hw+.3,hh,.95);c.fillStyle='#8e9aa6';c.fill();c.lineWidth=2*lw;c.strokeStyle=S.ol;c.stroke();rr(-hw+.18,-hh,hw+.3,hh,.95);c.fillStyle='#8e9aa6';c.fill();
  rr(-hw,-hh,hw,hh,.9);c.fillStyle='#07090d';c.fill();c.strokeStyle='#c3ccd6';c.lineWidth=lw*.7;c.stroke();
  if(o.screen){c.save();rr(-2.6,-3.78,2.6,3.78,.05);c.clip();c.drawImage(o.screen,-2.6,-3.78,5.2,7.56);c.restore();}
  c.save();rr(-hw,-hh,hw,hh,.9);c.clip();c.fillStyle='rgba(200,220,245,.08)';c.beginPath();c.moveTo(-hw,-hh);c.lineTo(hw*.2,-hh);c.lineTo(-hw,hh*.2);c.closePath();c.fill();c.restore();
  c.strokeStyle='#3b4450';c.lineWidth=lw*.5;c.beginPath();c.arc(0,hh-.95,.45,0,TAU);c.stroke();c.fillStyle='#2a313a';rr(-.6,-hh+.75,.6,-hh+.95,.1);c.fill();
  // кончики пальцев из-за левого ребра и большой палец на правом (у левой руки — наоборот)
  c.save();c.scale(mx,1);
  const tip=(y,w,L)=>{const x0=-hw-.75,x1=-hw+L;return [[x0,y-w/2],[x1-.35,y-w/2*.92],[x1,y-w*.2],[x1,y+w*.2],[x1-.35,y+w/2*.92],[x0,y+w/2]];};
  const T=[tip(-1.9,1.55,.55),tip(-.2,1.62,.62),tip(1.55,1.55,.55),tip(3.2,1.4,.4)];
  const th=[[4.6,4.4],[4.3,2.2],[3.3,.6],[2.45,.1],[2.25,.75],[2.7,1.8],[3.2,3.4],[3.6,5.2]];
  v2union(c,[...T.map(q=>({p:q,sm:true,fill:F.sk,shade:()=>{c.fillStyle=rgba(F.sd,.3);c.fillRect(-6,0,12,0);}})),{p:th,sm:true,fill:F.ss,shade:()=>{c.fillStyle=rgba(F.rim,.35);c.fillRect(2.2,-1,.5,2.4);}}],lw*.9,S.ol);
  T.forEach(q=>{const y=(q[0][1]+q[5][1])/2;c.fillStyle='rgba(238,210,204,.9)';c.beginPath();c.ellipse(q[2][0]-.32,y,.3,.42,0,0,TAU);c.fill();});
  c.fillStyle='rgba(238,210,204,.9)';c.beginPath();c.ellipse(2.62,.62,.32,.42,-.6,0,TAU);c.fill();c.restore();
  // свет экрана
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,0,0,9,[[0,'rgba(140,180,240,.2)'],[1,'rgba(140,180,240,0)']]);c.fillRect(-10,-10,20,20);c.restore();
  c.restore();const ca=Math.cos(o.ang||0),sa=Math.sin(o.ang||0),L=(x,y)=>[o.x+(x*ca-y*sa)*sc,o.y+(x*sa+y*ca)*sc];return {hem:L(0,10.3),hw:5.7*sc};}
// рука с айфоном: плечо → локоть на столе → предплечье вверх → айфон в руке
function v2armPhone(c,cam,S,o){const p=o.who.p,s=p[3],ex=p[0]+o.who.side*(o.ek||15)*s,el=[ex,o.R.rimS(ex)+(o.ef??9)*s],q=[p[0]+o.ph[0]*s,p[1]+o.ph[1]*s],ps=s*(o.k||1.35);
  const dry=(()=>{const ca=Math.cos(o.ang||0),sa=Math.sin(o.ang||0);return [q[0]+(-10.3*sa)*ps,q[1]+(10.3*ca)*ps];})();
  v2up(c,S,{p,side:o.who.side,cloth:o.who.cloth,elbow:el});
  const FA={elbow:el,hem:dry,we:8.4*s,hw:6.0*ps,cloth:o.who.cloth,shade:o.shade||'R',rim:'#dcecff',cuffSeam:o.cuffSeam,bow:o.bow};
  v2fore(c,S,{...FA,cast:true,castOnly:true});v2fore(c,S,FA);
  v2phoneHand(c,S,{x:q[0],y:q[1],s:ps,ang:o.ang,F:o.F,screen:o.screen,flip:o.flip});}
function v2air(c,t,LP){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,LP[0],LP[1],0,900,[[0,'rgba(120,160,220,.12)'],[1,'rgba(120,160,220,0)']]);c.fillRect(0,0,W,H);c.restore();
  fin10(c,t,{warm:'#9fb8d8',cool:'#14203a',ga:.12,vig:.66,bloom:.2});}

/* ---------- вариант 1 — строго по списку Gemini ---------- */
V2.vip=(c,t)=>{const cam=cam3({...lookAt([0,-122,0],[0,-95,200],1520,0),cy:HH/2-150});
  const R=v2room(c,t,cam),{S,LP}=R,CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  // Вадим: правая рука держит стакан (рука слева от стакана)
  v2armGlass(c,cam,S,t,{g:[22.5,93],R,who:{p:R.VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L'});
  // Миша: левая рука — стакан, правая лежит на телефоне (кончики пальцев на стекле)
  v2armGlass(c,cam,S,t,{g:[-24,99],R,who:{p:R.MIp,side:-1,cloth:CM},sd:-1,F:D3FM,cuff:['#c3ccd8','#7d889c'],hw:6.3,lv:4.5,shade:'L'});
  v2armPhone(c,cam,S,{R,who:{p:R.MIp,side:1,cloth:CM},ph:[8.5,19.5],ang:-.08,k:1.3,flip:true,F:D3FM,cuffSeam:'#7d889c',shade:'L',screen:v2lockScreen()});
  v2air(c,t,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,2],[2,3],[3,5]]}],1570);};

/* ---------- вариант 2 — как сделал бы сам ----------
   поверх списка Gemini: камера ниже и ближе — сидишь напротив; Миша подался к тебе и двигает телефон: «Счёт клуба −600 000 $»
   (партнёр снял деньги за месяц до открытия — 19:34 фильма); экран светит ему на пальцы; Вадим сзади косится на Мишу;
   сбоку — розовый свет клуба из-за двери; внизу слева — твой стакан, ближе всего к камере; на одежде — складки. */
let V2SCR=null;
function v2bankScreen(){if(V2SCR)return V2SCR;const cv=mk(240,350),x=cv.getContext('2d');
  x.fillStyle='#0e131a';x.fillRect(0,0,240,350);x.fillStyle='#8a95a3';x.font='600 15px Man';x.textAlign='left';x.fillText('23:40',14,22);x.textAlign='right';x.fillText('82%',226,22);
  x.textAlign='center';x.fillStyle='#ffffff';x.font='700 24px Man';x.fillText('Счёт клуба',120,72);x.fillStyle='#2a3240';x.fillRect(16,90,208,2);
  x.fillStyle='#8a95a3';x.font='600 19px Man';x.fillText('Остаток',120,134);
  x.fillStyle='#ff4a4a';x.font='800 50px Man';x.fillText('−600 000',120,196);x.font='800 40px Man';x.fillText('$',120,240);
  x.fillStyle='#8a95a3';x.font='600 17px Man';x.fillText('снятие наличных',120,300);
  V2SCR=cv;return cv;}
let V2LOCK=null;
function v2lockScreen(){if(V2LOCK)return V2LOCK;const cv=mk(240,350),x=cv.getContext('2d');const g=x.createLinearGradient(0,0,0,350);g.addColorStop(0,'#1b2c45');g.addColorStop(1,'#0b1220');x.fillStyle=g;x.fillRect(0,0,240,350);
  x.fillStyle='rgba(255,255,255,.9)';x.textAlign='center';x.font='300 64px Man';x.fillText('23:40',120,104);x.font='600 16px Man';x.fillText('суббота, 14 апреля',120,134);
  x.fillStyle='rgba(20,26,36,.82)';x.fillRect(14,170,212,74);x.fillStyle='#ffffff';x.font='700 16px Man';x.textAlign='left';x.fillText('Сообщения',26,196);x.fillStyle='#c9d1dc';x.font='600 15px Man';x.fillText('Макс, ты где? Мы в випе',26,222);
  V2LOCK=cv;return cv;}
function v2folds(c,S,P,who){c.save();c.translate(P.p[0],P.p[1]);c.scale(P.p[3],P.p[3]);const lw=S.lw/P.p[3];
  if(who==='m'){const a=[['M',-15,21,'Q',-11,26,-6.5,29],['M',15,21,'Q',11.5,25,7,27.5],['M',-12,33,'Q',-8,35,-4,35.4],['M',13.5,32,'Q',10,34.5,5.5,35]];
    a.forEach(q=>gLine(c,{...S,s:P.p[3]},q,.55,rgba('#454d60',.55)));}
  else{const a=[['M',-14,22,'Q',-12,27,-12.5,33],['M',16,20,'Q',13,25,13.5,31],['M',-16,36,'Q',-13,38,-9,38.5]];a.forEach(q=>gLine(c,{...S,s:P.p[3]},q,.6,'rgba(4,6,10,.7)'));}
  c.restore();}
V2.vipc=(c,t)=>{const cam=cam3({...lookAt([0,-114,0],[0,-100,200],1640,0),cy:HH/2-200});
  const MI=[-19,-99,115],VA=[30,-104,140];
  const R=v2room(c,t,cam,{MI,VA,PM:{dx:.4,tilt:.035,look:.05,browsUp:.25},PV:{dx:-1.6,look:-.5,tilt:-.05}}),{S,LP,MIp,VAp}=R,CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  v2folds(c,S,{p:VAp},'v');v2folds(c,S,{p:MIp},'m');
  // розовый свет клуба из-за двери слева — по стене, плечу и затылку Миши
  {const pu=.85+.15*Math.sin(t*5.5);c.save();c.globalCompositeOperation='screen';const pg=mk(W,H),px=pg.getContext('2d');px.fillStyle=LG(px,0,0,520,0,[[0,`rgba(255,62,168,${.3*pu})`],[.45,`rgba(255,62,168,${.08*pu})`],[1,'rgba(255,62,168,0)']]);px.fillRect(0,0,W,H);px.globalCompositeOperation='destination-in';px.fillStyle=LG(px,0,0,0,1700,[[0,'rgba(0,0,0,1)'],[.7,'rgba(0,0,0,.8)'],[1,'rgba(0,0,0,0)']]);px.fillRect(0,0,W,H);c.drawImage(pg,0,0);c.restore();
}
  // Вадим: стакан на столе, косится на Мишу
  v2armGlass(c,cam,S,t,{g:[25,100],R,who:{p:VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L'});
  // Миша: левая рука держит стакан, правая двигает к тебе телефон
  v2armGlass(c,cam,S,t,{g:[-17,101],R,who:{p:MIp,side:-1,cloth:CM},sd:-1,F:D3FM,cuff:['#c3ccd8','#7d889c'],hw:6.3,lv:4.5,shade:'L'});
  v2armPhone(c,cam,S,{R,who:{p:MIp,side:1,cloth:CM},ph:[8.5,19],ang:-.1,k:1.38,flip:true,F:D3FM,cuffSeam:'#7d889c',shade:'L',screen:v2bankScreen()});
  // твой стакан — ближе всех к камере, в тени
  {const G=v2at(cam,-20.5,61);c.save();v2glass(c,G,{side:0,F:D3FM,S,t,lv:3.6});c.restore();
    c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,G.x,G.y-4*G.s,0,10*G.s,[[0,'rgba(30,40,56,.8)'],[.7,'rgba(30,40,56,.6)'],[1,'rgba(30,40,56,0)']]);c.fillRect(G.x-10*G.s,G.y-14*G.s,20*G.s,20*G.s);c.restore();}
  v2air(c,t,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,2],[2,3],[3,5]]}],1590);};

/* ---------- вариант 3 (29.11) — по отзыву Андрея и Gemini: без айфона и без сложных рук ----------
   база — композиция варианта 1; камера выше и ближе — по грудь; руки уходят под край кадра;
   на столе только стаканы; тени лиц мягкие (граница по боку носа, без треугольника на щеке);
   −600 000 $ — отдельной перебивкой V2.vipi (айфон на столе крупно). */
const v2q=(k,d)=>{const v=Q.get(k);return v==null?d:+v;};
V2.vipb=(c,t)=>{const cam=cam3({...lookAt([v2q('ex',0),v2q('ey',-112),v2q('ez',-40)],[v2q('tx',0),v2q('ty',-106),v2q('tz',200)],v2q('f',2950),0),cy:HH/2+v2q('cy',-250)});
  const MI=[v2q('mx',-15.5),-101,124],VA=[v2q('vx',17.5),-103,134];
  const R=v2room(c,t,cam,{MI,VA,PM:{soft:1,dx:1.0,look:.1},PV:{soft:1,look:-.45}}),{S,LP}=R;
  // стаканы на столе — без рук
  [[v2q('g1x',-13),v2q('g1z',101),4.2],[v2q('g2x',16),v2q('g2z',105),3.8]].forEach(([x,z,lv])=>{const G=v2at(cam,x,z);v2glass(c,G,{side:0,F:D3FM,S,t,lv});});
  v2air(c,t,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,2],[2,3],[3,5]]}],v2q('sy',1780));};

/* ---------- перебивка: айфон крупно на столе экраном к тебе — «Счёт клуба · −600 000 $» (без рук) ---------- */
V2.vipi=(c,t)=>{const cam=cam3({...lookAt([v2q('ex',1),v2q('ey',-92),v2q('ez',70)],[v2q('tx',2),v2q('ty',-66),v2q('tz',92)],v2q('f',2300),0),cy:HH/2+v2q('cy',40)}),TY=V2TY;
  c.fillStyle='#0b1018';c.fillRect(0,0,W,H);
  // стекло стола: свет иллюминатора отражается полосой, к краям темнее
  const rim=[];for(let i=0;i<=120;i++){const a=i/120*TAU;rim.push(cam.P(V2TC[0]+Math.cos(a)*V2TR,TY,V2TC[2]+Math.sin(a)*V2TR));}
  PP(c,rim);c.fillStyle='#1d2c38';c.fill();c.save();PP(c,rim);c.clip();
  c.fillStyle=LG(c,0,0,0,H,[[0,'#2d4253'],[.45,'#1f3141'],[1,'#0e1720']]);c.fillRect(0,0,W,H);
  {const q=cam.P(-14,TY,118);c.save();c.translate(q[0],q[1]);c.rotate(-.5);c.scale(2.2,.42);c.fillStyle=RG(c,0,0,0,260,[[0,'rgba(220,238,255,.32)'],[.5,'rgba(220,238,255,.08)'],[1,'rgba(220,238,255,0)']]);c.fillRect(-300,-300,600,600);c.restore();}
  c.restore();c.strokeStyle='#8fa3b4';c.lineWidth=9;PP(c,rim);c.stroke();c.strokeStyle='#0c0f17';c.lineWidth=2;PP(c,rim);c.stroke();
  const S={ol:'#0c0f17',lw:2.3,flat:true};
  // стакан — сзади справа
  {const G=v2at(cam,v2q('gx',10.5),v2q('gz',108));v2glass(c,G,{side:0,F:D3FM,S,t,lv:4.2});}
  // айфон: лёг на стол, чуть повёрнут к тебе; экран светит на стекло
  const P0=[v2q('px',2),v2q('pz',90)],ang=v2q('pa',.16);
  const o={screen:v2bankScreen(),toViewer:1};v2phone(c,cam,P0,ang,o);
  if(o.glowAt){const [gx,gy,gs]=o.glowAt;c.save();c.globalCompositeOperation='screen';c.translate(gx,gy);c.scale(1,.55);c.fillStyle=RG(c,0,0,0,gs*11,[[0,'rgba(255,90,90,.13)'],[.4,'rgba(140,170,230,.08)'],[1,'rgba(140,170,230,0)']]);c.fillRect(-gs*12,-gs*12,gs*24,gs*24);c.restore();}
  fin10(c,t,{warm:'#9fb8d8',cool:'#14203a',ga:.12,vig:.7,bloom:.2});
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[1,0,1],g:[[0,1],[1,3]]}],v2q('sy',1720));};

/* ---------- вариант 4 (29.11) — поза с картинки Gemini, которую принёс Андрей ----------
   Миша: предплечья лежат на столе почти горизонтально; правая кисть ладонью вниз подвигает айфон к тебе,
   левая лежит поперёк стола; Вадим держит стакан; посередине — стакан Миши, внизу слева — твой. */
// кисть ладонью вниз на столе (вид сверху-спереди): рисуется в плоскости стола, затем проецируется камерой.
// W — запястье (x,z), a — куда смотрят пальцы (угол в плане), th — +1 правая рука, −1 левая; onP(x,z) — подъём (телефон)
function v2handTop(c,cam,S,o){const F=o.F,a=o.a,f=[Math.cos(a),Math.sin(a)],L=[-f[1],f[0]],th=o.th||1,onP=o.onP||(()=>0),hb=o.h||2.0;
  const W=(u,w)=>[o.W[0]+u*f[0]+w*th*L[0],o.W[1]+u*f[1]+w*th*L[1]];
  const P=(u,w,h)=>{const q=W(u,w),r=cam.P(q[0],V2TY-h-onP(q[0],q[1]),q[1]);return [r[0],r[1]];};
  const cap=(b,an,len,wd,k0)=>{const du=Math.cos(an),dw=Math.sin(an),nu=-dw,nw=du,N=8,A=[],B=[];
    for(let i=0;i<=N;i++){const k=i/N,u=b[0]+du*len*k,w=b[1]+dw*len*k,hw=wd/2*(1-.12*k);A.push([u+nu*hw,w+nw*hw,k]);B.push([u-nu*hw,w-nw*hw,k]);}
    const T=[];for(let j=1;j<8;j++){const t2=Math.PI*j/8,cu=b[0]+du*len,cw=b[1]+dw*len,hw=wd/2*.88;T.push([cu+du*hw*.95*Math.sin(t2)+nu*hw*Math.cos(t2),cw+dw*hw*.95*Math.sin(t2)+nw*hw*Math.cos(t2),1]);}
    return [...A,...T,...B.reverse()];};
  const curl=o.curl||0,FG=[[8.5,2.15,.07,6.4*(1-curl*.35),1.82],[8.85,.25,.01,7.2*(1-curl*.35),1.9],[8.6,-1.65,-.05,6.7*(1-curl*.35),1.8],[8.0,-3.3,-.12,5.2*(1-curl*.35),1.55]];
  const palm=[[0,-2.75],[3.2,-3.45],[6.6,-3.8],[8.3,-3.6],[8.95,-1.7],[9.25,.25],[9.0,2.1],[8.4,3.2],[6.2,3.6],[3.4,3.55],[.6,3.0],[0,2.75]].map(q=>[q[0],q[1],0]);
  const thumb=cap([3.0,3.0],.4,5.9,2.2);
  const fingers=FG.map(g=>cap([g[0],g[1]],g[2],g[3],g[4]));
  const hgt=(q,base)=>base?0:(q[2]===undefined?hb:d3lp(hb-.3,1.15,q[2]));
  const proj=(A,base,hm=1)=>A.map(q=>P(q[0],q[1],hgt(q,base)*hm));
  // тень кисти на столе
  {const q=P(6,0,0),s=cam.P(o.W[0],V2TY,o.W[1])[3];c.save();c.globalCompositeOperation='multiply';c.translate(q[0],q[1]+s*.8);c.rotate(Math.atan2(P(10,0,0)[1]-P(0,0,0)[1],P(10,0,0)[0]-P(0,0,0)[0]));c.scale(1,.42);
    c.fillStyle=RG(c,0,0,0,s*10,[[0,'rgba(3,6,12,.7)'],[.6,'rgba(3,6,12,.35)'],[1,'rgba(3,6,12,0)']]);c.fillRect(-s*12,-s*12,s*24,s*24);c.restore();}
  const sh=[],dark=()=>{c.fillStyle=rgba(F.sd,.35);c.fillRect(0,0,W_,H_);};
  const W_=c.canvas.width,H_=c.canvas.height;
  // бок кисти (толщина) — темнее, сверху — тыльная сторона
  [thumb,palm,...fingers].forEach(A=>sh.push({p:proj(A,true),sm:true,fill:F.ss,shade:dark}));
  const lightTop=pa=>()=>{const ys=pa.map(p=>p[1]),y0=Math.min(...ys),y1=Math.max(...ys);c.fillStyle=LG(c,0,y0,0,y1,[[0,'rgba(255,236,226,.18)'],[.55,'rgba(255,236,226,0)'],[1,rgba(F.sd,.22)]]);c.fillRect(0,y0-4,W_,y1-y0+8);};
  const pT=proj(thumb,false,.75);sh.push({p:pT,sm:true,fill:F.sk,shade:lightTop(pT)});
  const pP=proj(palm,false);sh.push({p:pP,sm:true,fill:F.sk,shade:lightTop(pP)});
  fingers.slice().reverse().forEach(A=>{const pa=proj(A,false);sh.push({p:pa,sm:true,fill:F.sk,shade:lightTop(pa)});});
  v2union(c,sh,S.lw,S.ol);
  // пальцы разделены у кончиков; ногти; костяшки; сухожилия
  FG.forEach((g,k)=>{const [u0,w0,an,len,wd]=g,du=Math.cos(an),dw=Math.sin(an),nu=-dw,nw=du;
    if(k>0){const A=[];for(let i=0;i<=6;i++){const kk=.42+.56*i/6,u=u0+du*len*kk+nu*wd/2*.98,w=w0+dw*len*kk+nw*wd/2*.98;A.push(P(u,w,d3lp(hb-.3,1.15,kk)+.02));}v2line(c,A,S.lw*.8,S.ol);}
    const nb=P(u0+du*(len-1.55),w0+dw*(len-1.55),1.4),ne=P(u0+du*(len-.25),w0+dw*(len-.25),1.2),nl=Math.hypot(ne[0]-nb[0],ne[1]-nb[1]),nwp=Math.hypot(P(u0+du*(len-.9)+nu*wd*.28,w0+dw*(len-.9)+nw*wd*.28,1.3)[0]-P(u0+du*(len-.9)-nu*wd*.28,w0+dw*(len-.9)-nw*wd*.28,1.3)[0],P(u0+du*(len-.9)+nu*wd*.28,w0+dw*(len-.9)+nw*wd*.28,1.3)[1]-P(u0+du*(len-.9)-nu*wd*.28,w0+dw*(len-.9)-nw*wd*.28,1.3)[1]);
    c.save();c.translate((nb[0]+ne[0])/2,(nb[1]+ne[1])/2);c.rotate(Math.atan2(ne[1]-nb[1],ne[0]-nb[0]));c.fillStyle='rgba(236,210,204,.85)';c.beginPath();c.ellipse(0,0,nl/2,Math.max(1.5,nwp/2),0,0,TAU);c.fill();c.strokeStyle=rgba(F.sd,.55);c.lineWidth=1;c.stroke();c.restore();
    const kp=P(u0-.15,w0,hb+.05),kq=P(u0-.15+nu*wd*.4,w0+nw*wd*.4,hb+.05),kr=Math.hypot(kq[0]-kp[0],kq[1]-kp[1]);c.fillStyle=rgba('#fff2ea',.18);c.beginPath();c.ellipse(kp[0],kp[1],kr,kr*.55,Math.atan2(kq[1]-kp[1],kq[0]-kp[0])+Math.PI/2,0,TAU);c.fill();});
  [[2.15,2.15],[.25,.25],[-1.65,-1.65]].forEach(([w0,w1])=>v2line(c,[P(3.2,w0*.55,hb+.02),P(8.2,w1,hb+.02)],1.1,rgba(F.sd,.4)));
  return {wrist:P(0,0,hb),hem:P(o.hem??.9,0,hb+.2),half:Math.hypot(P(0,2.75,hb)[0]-P(0,-2.75,hb)[0],P(0,2.75,hb)[1]-P(0,-2.75,hb)[1])/2};}
// подъём над столом там, где лежит телефон
function v2onPhone(P0,ang){const ca=Math.cos(ang),sa=Math.sin(ang);return (x,z)=>{const dx=x-P0[0],dz=z-P0[1],u=dx*ca+dz*sa,v=-dx*sa+dz*ca;return Math.abs(u)<2.93&&Math.abs(v)<5.76?.93:0;};}
// рука: плечо → локоть на столе (E — точка на столе) → предплечье → кисть ладонью вниз
function v2armFlat(c,cam,S,o){const who=o.who,E3=o.el?null:cam.P(o.E[0],V2TY-3.2,o.E[1]),el=o.el||[E3[0],E3[1]];
  v2up(c,S,{p:who.p,side:who.side,cloth:who.cloth,elbow:el});
  const Hd=v2handTop(c,cam,S,{...o.hand,F:o.F,dry:1});
  const FA={elbow:el,hem:Hd.hem,we:8.4*who.p[3],hw:6.4*cam.P(o.hand.W[0],V2TY,o.hand.W[1])[3],cloth:who.cloth,shade:o.shade||'L',rim:'#dcecff',cuffSeam:o.cuffSeam,bow:o.bow,soft:1};
  v2fore(c,S,{...FA,cast:true,castOnly:true});
  if(!o.hideHand)v2handTop(c,cam,S,{...o.hand,F:o.F});
  v2fore(c,S,FA);}
V2.vipd=(c,t)=>{const cam=cam3({...lookAt([v2q('ex',0),v2q('ey',-122),v2q('ez',v2q('ez0',-50))],[0,v2q('ty',-95),200],v2q('f',2600),0),cy:HH/2+v2q('cy',-330)});
  const MI=[v2q('mx',-22),-101,124],VA=[v2q('vx',24),-103,136],TR=v2q('tr',120),TC=[0,-66,v2q('tcz',-12)];
  const tm=v2q('tm',t);
  const R=v2room(c,tm,cam,{MI,VA,TR,TC,PM:{soft:1,dx:.6,look:.05,talk:v2q('talk',.5),browsUp:-.35},PV:{soft:1,look:-.5}}),{S,LP}=R,MIp=R.MIp,ms=MIp[3];
  const rimZ=x=>TC[2]+Math.sqrt(Math.max(0,TR*TR-x*x));
  const CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  const pol=(P,a,L)=>[P[0]+Math.cos(a)*L,P[1]+Math.sin(a)*L],FL=25,HL=15.6;
  // Вадим держит стакан, пальцы короче
  {const x=v2q('gvx',19);v2armGlass(c,cam,S,tm,{g:[x,rimZ(x)-v2q('gvd',8)],R,who:{p:R.VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L',fk:v2q('fk',.72)});}
  // стакан Миши посередине — перед локтем Вадима, без руки
  {const x=v2q('gmx',1),G=v2at(cam,x,rimZ(x)-v2q('gmd',11));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:4.3});}
  // Миша, левая рука: локоть у правого (по экрану) бока, предплечье поперёк, кисть у другого локтя
  const leftArm=()=>{const ex=MI[0]+v2q('lek',14),E=[ex,rimZ(ex)-v2q('led',-1)],W=pol(E,v2q('lfa',Math.PI+.1),v2q('lfl',FL));
    v2armFlat(c,cam,S,{who:{p:MIp,side:1,cloth:CM},E,F:D3FM,shade:'L',cuffSeam:'#7d889c',hand:{W,a:v2q('la',Math.PI+.25),th:-1,curl:.3}});};
  if(!v2q('lafter',0))leftArm();
  // Миша, правая рука: локоть у левого бока, предплечье к середине, кисть ладонью вниз подвигает айфон к тебе
  const ex=MI[0]-v2q('rek',15),E=[ex,rimZ(ex)-v2q('red',-1)],Wr=pol(E,v2q('rfa',-.3),FL),ra=v2q('ra',-.8),tip=pol(Wr,ra,HL),pa=v2q('pa',.35);
  const P0=[tip[0]+Math.cos(ra)*v2q('pin',2.4)+Math.sin(pa)*3.4,tip[1]+Math.sin(ra)*v2q('pin',2.4)-Math.cos(pa)*3.4],ph={screen:v2bankScreen(),toViewer:1};
  v2phone(c,cam,P0,pa,ph);
  v2armFlat(c,cam,S,{who:{p:MIp,side:-1,cloth:CM},E,F:D3FM,shade:'R',cuffSeam:'#7d889c',hand:{W:Wr,a:ra,th:1,onP:v2onPhone(P0,pa)}});
  if(v2q('lafter',0))leftArm();
  // твой стакан — внизу слева, ближе всех
  {const G=v2at(cam,v2q('yx',-22),v2q('yz',58));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:3.6});
    c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,G.x,G.y-4*G.s,0,10*G.s,[[0,'rgba(30,40,56,.75)'],[.7,'rgba(30,40,56,.55)'],[1,'rgba(30,40,56,0)']]);c.fillRect(G.x-10*G.s,G.y-14*G.s,20*G.s,20*G.s);c.restore();}
  v2air(c,tm,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,3],[3,5]]}],v2q('sy',1800));};

/* ---------- вариант 5 (29.11) — поза Gemini по точкам, руки заготовкой seat2d.js ----------
   камера как на картинке Gemini (= вариант 1); руки Миши — SEAT2D 'fold': левая поперёк, кисть поверх правой,
   правая кисть подвигает айфон (кончики пальцев на верхней рамке, экран открыт); лица мягкие, рот закрыт;
   у Вадима лицо круглее (пухлый) и второй подбородок — не клон Миши; пальцы на стакане короче. */
const VADIM_ROUND=['M',-3.6,.6,'L',3.6,.6,'C',5.9,.5,7.9,-1.4,8.9,-3.6,'C',9.8,-5.8,10.1,-8.2,10.1,-10.6,'C',10.1,-13.4,9.8,-15.8,9.4,-17.8,'C',8.6,-22.2,4.9,-24.4,0,-24.4,'C',-4.9,-24.4,-8.6,-22.2,-9.4,-17.8,'C',-9.8,-15.8,-10.1,-13.4,-10.1,-10.6,'C',-10.1,-8.2,-9.8,-5.8,-8.9,-3.6,'C',-7.9,-1.4,-5.9,.5,-3.6,.6,'Z'];
// точка на столе под точкой экрана T
function v2solve(cam,T,y=V2TY){let x=0,z=95;for(let i=0;i<30;i++){const a=cam.P(x,y,z),bx=cam.P(x+.5,y,z),bz=cam.P(x,y,z+.5),j11=(bx[0]-a[0])/.5,j12=(bz[0]-a[0])/.5,j21=(bx[1]-a[1])/.5,j22=(bz[1]-a[1])/.5,d=j11*j22-j12*j21,ex=T[0]-a[0],ey=T[1]-a[1];
  x+=(j22*ex-j12*ey)/d;z+=(-j21*ex+j11*ey)/d;}return [x,z];}
V2.vipe=(c,t)=>{const cam=cam3({...lookAt([0,-122,0],[0,-95,200],v2q('f',1520),0),cy:HH/2+v2q('cy',-150)});
  const tm=v2q('tm',t),CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  const R=v2room(c,tm,cam,{PM:{soft:1,dx:.6,look:.1,talk:0,browsUp:-.15},PV:{soft:1,look:-.45,head:VADIM_ROUND,chin2:1}}),{S,LP}=R;
  // Вадим держит стакан, пальцы короче
  v2armGlass(c,cam,S,tm,{g:[v2q('gvx',22.5),v2q('gvz',93)],R,who:{p:R.VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L',fk:v2q('fk',.72)});
  // руки Миши; под правой кистью — айфон: верхняя рамка под кончиками пальцев, экран открыт
  SEAT2D.arms(c,S,{p:R.MIp,cloth:CM,F:D3FM,pose:'fold',before:sd=>{if(sd!=='R')return;
    const T=SEAT2D.at(R.MIp,[v2q('tfx',2.2),v2q('tfy',54.6)]),Q=v2solve(cam,T),pa=v2q('pa',.32),k=5.76-v2q('ov',.3);
    const P0=[Q[0]+k*Math.sin(pa),Q[1]-k*Math.cos(pa)];v2phone(c,cam,P0,pa,{screen:v2bankScreen(),toViewer:1});}});
  // стакан Миши — перед локтями, ближе к камере
  {const G=v2at(cam,v2q('gmx',5),v2q('gmz',92));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:4.3});}
  // твой стакан — внизу слева
  {const G=v2at(cam,v2q('yx',-26),v2q('yz',63));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:3.6});
    c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,G.x,G.y-4*G.s,0,10*G.s,[[0,'rgba(30,40,56,.75)'],[.7,'rgba(30,40,56,.55)'],[1,'rgba(30,40,56,0)']]);c.fillRect(G.x-10*G.s,G.y-14*G.s,20*G.s,20*G.s);c.restore();}
  v2air(c,tm,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,3],[3,5]]}],v2q('sy',1800));};

/* ---------- вариант 6 (29.11) — руки Миши с листа рук Gemini («начинай братик»), рисунок 3 «руки скрещены» ----------
   рисунок снят в контуры (tools/hand_vec.py → seat2d_art.js, отражён), нарисован нашими цветами и обводкой;
   рукава на тон темнее рубашки, сверху растворяются в плечах; под нижней кистью — айфон, кончики пальцев на рамке. */
V2.vipf=(c,t)=>{const cam=cam3({...lookAt([0,-122,0],[0,-95,200],v2q('f',1520),0),cy:HH/2+v2q('cy',-150)});
  const tm=v2q('tm',t),CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  const R=v2room(c,tm,cam,{PM:{soft:1,dx:.6,look:.1,talk:0,browsUp:-.15},PV:{soft:1,look:-.45,head:VADIM_ROUND,chin2:1}}),{S,LP}=R;
  v2armGlass(c,cam,S,tm,{g:[v2q('gvx',22.5),v2q('gvz',93)],R,who:{p:R.VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L',fk:v2q('fk',.72)});
  // айфон под нижней кистью: верхняя рамка под кончиками пальцев
  {const T=SEAT2D.at(R.MIp,[v2q('tfx',15.2),v2q('tfy',38.6)+v2q('ady',6.5)]),Q=v2solve(cam,T),pa=v2q('pa',-.25),k=5.76-v2q('ov',.4);
    const P0=[Q[0]+k*Math.sin(pa),Q[1]-k*Math.cos(pa)];v2phone(c,cam,P0,pa,{screen:v2bankScreen(),toViewer:1});}
  SEAT2D.art(c,S,{p:R.MIp,name:'cross',cloth:{L:v2s('slvL','#a6b1c1'),D:v2s('slvD','#6f7b8f')},F:D3FM,dy:v2q('ady',6.5),fade:[v2q('fa0',21),v2q('fa1',28)],shadeX:[v2q('sx0',9),v2q('sx1',24),v2q('sxa',.42)],lit0:30,lit1:50});
  {const G=v2at(cam,v2q('gmx',3),v2q('gmz',91));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:4.3});}
  {const G=v2at(cam,v2q('yx',-26),v2q('yz',63));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:3.6});
    c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,G.x,G.y-4*G.s,0,10*G.s,[[0,'rgba(30,40,56,.75)'],[.7,'rgba(30,40,56,.55)'],[1,'rgba(30,40,56,0)']]);c.fillRect(G.x-10*G.s,G.y-14*G.s,20*G.s,20*G.s);c.restore();}
  v2air(c,tm,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,3],[3,5]]}],v2q('sy',1800));};
/* вариант 7 — vipg (29.11): лица с листа Gemini (face2d.js) вместо наших голов, всё остальное — как vipf */
V2.vipg=(c,t)=>{const cam=cam3({...lookAt([0,-122,0],[0,-95,200],v2q('f',1520),0),cy:HH/2+v2q('cy',-150)});
  const tm=v2q('tm',t),CM={c:'#b5bfcd',s:'#6b778b',d:'#454d60'},CV={c:'#1e2434',s:'#121722',d:'#0b0e16'};
  const R=v2room(c,tm,cam,{PM:{soft:1,dx:.6,look:.1,talk:0,browsUp:-.15,art:'misha',artScale:v2q('ams',1.22),flip:v2q('mfl',1),artRim:1.1},PV:{soft:1,look:-.45,head:VADIM_ROUND,chin2:1,art:'vadim',artScale:v2q('avs',1.24),flip:v2q('vfl',1),artRim:-1.1}}),{S,LP}=R;
  v2armGlass(c,cam,S,tm,{g:[v2q('gvx',22.5),v2q('gvz',93)],R,who:{p:R.VAp,side:-1,cloth:CV},sd:-1,F:D3FV,cuff:['#9db4d2','#6f86a6'],hw:6.8,lv:4.0,shade:'L',fk:v2q('fk',.72)});
  // айфон под нижней кистью: верхняя рамка под кончиками пальцев
  {const T=SEAT2D.at(R.MIp,[v2q('tfx',15.2),v2q('tfy',38.6)+v2q('ady',6.5)]),Q=v2solve(cam,T),pa=v2q('pa',-.25),k=5.76-v2q('ov',.4);
    const P0=[Q[0]+k*Math.sin(pa),Q[1]-k*Math.cos(pa)];v2phone(c,cam,P0,pa,{screen:v2bankScreen(),toViewer:1});}
  SEAT2D.art(c,S,{p:R.MIp,name:'cross',cloth:{L:v2s('slvL','#a6b1c1'),D:v2s('slvD','#6f7b8f')},F:D3FM,dy:v2q('ady',6.5),fade:[v2q('fa0',21),v2q('fa1',28)],shadeX:[v2q('sx0',9),v2q('sx1',24),v2q('sxa',.42)],lit0:30,lit1:50});
  {const G=v2at(cam,v2q('gmx',3),v2q('gmz',91));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:4.3});}
  {const G=v2at(cam,v2q('yx',-26),v2q('yz',63));v2glass(c,G,{side:0,F:D3FM,S,t:tm,lv:3.6});
    c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,G.x,G.y-4*G.s,0,10*G.s,[[0,'rgba(30,40,56,.75)'],[.7,'rgba(30,40,56,.55)'],[1,'rgba(30,40,56,0)']]);c.fillRect(G.x-10*G.s,G.y-14*G.s,20*G.s,20*G.s);c.restore();}
  v2air(c,tm,LP);
  v2hud(c,'23:40 · КЛУБ, ВИП');
  if(Q.get('subs')!=='0')d3subs(c,t,[{a:.3,b:3,w:['ДРУГ','МИША','ХОЧЕТ','ТВОИ','ДЕНЬГИ'],k:[0,0,1,0,1],g:[[0,3],[3,5]]}],v2q('sy',1800));};
const v2s=(k,d)=>{const v=Q.get(k);return v==null?d:'#'+v;};
