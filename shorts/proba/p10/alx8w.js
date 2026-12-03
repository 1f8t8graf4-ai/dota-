/* «Александр» v8.1 — походка заново (Андрей: «типы ходят как долбоёбы»).
   Было: старые 2D-позы шага переводились в 3D с полусогнутыми коленями (присед), ступни ехали по земле, часть людей шагала на месте,
   колонна в горах шла 8 кадрами. Стало — одна походка g8walk на всех:
   - опорная нога почти прямая, таз выше всего посередине опоры и ниже всего, когда обе ноги на земле;
   - ступня стоит на земле всю опору (едет назад ровно со скоростью тела — в мире стоит на месте), пятка → стопа → носок;
   - перенос: колено сгибается, носок поднят, ступня проходит низко;
   - руки против ног, плечи против таза, корпус чуть вперёд, голова ровно;
   - фаза шага считается от пройденного пути, а не от часов: шаг не может «скользить»;
   - если человек на самом деле не движется — он стоит (переминается), а не марширует на месте. */
const G8L=HB5.th+HB5.sn;
function g8walk(ph,o={}){const vm=Math.max(.05,o.vm??1),run=!!o.run,C=o.C??(run?cl(1.1+.7*vm,1.4,2.6):cl(.72+.55*vm,.9,1.7)),
  duty=run?.4:.62,S=C*duty,lift=run?.2:.075+.03*vm,P=p5stand({});ph=((ph%1)+1)%1;
  const leg=u=>{u=((u%1)+1)%1;let x,y=-HB5.ank,ta=0;
    if(u<duty){const k=u/duty;x=S/2-S*k;
      if(k<.18)ta=lp(.28,0,ss(0,.18,k));                       // пятка, носок поднят
      if(k>.72){const e=ss(.72,1,k);ta=-.62*e;y=-HB5.ank-HB5.foot*Math.sin(.62*e)*.9;}}   // пятка отрывается, катимся на носок
    else{const k=(u-duty)/(1-duty),e=k*k*(3-2*k);x=-S/2+S*e;y=-HB5.ank-lift*Math.sin(Math.PI*Math.pow(k,.75))-.04*(1-k)*(k<.25?1:0);
      ta=k<.35?lp(-.62,.18,k/.35):lp(.18,.28,(k-.35)/.65);}
    return [x,y,ta];};
  const [xl,yl,tl]=leg(ph),[xr,yr,tr]=leg(ph+.5);P.footL=[xl,yl,-.088];P.footR=[xr,yr,.088];P.toeL=tl;P.toeR=tr;
  // таз: высота от длины ноги — выше всего в середине опоры, ниже всего в двойной опоре
  const hMid=G8L*.985+HB5.ank,hDs=Math.sqrt(Math.max(.1,(G8L*.985)**2-(S/2)**2))+HB5.ank+.012,
    q=.5+.5*Math.cos(TAU*2*(ph-(run?.2:.31))),hh=lp(hDs,hMid,q)-(run?.07:0);
  P.pel=[run?.05:.02,-(hh+.055),0];P.lean=o.lean??(run?.22:.035+.035*vm);P.side=.012*Math.sin(TAU*ph);P.twist=-(run?.2:.1)*Math.sin(TAU*(ph-.25));
  P.hPitch=-P.lean*.6;P.hTilt=0;
  const A=run?.75:.22+.14*vm,sw=A*Math.sin(TAU*(ph-.25));
  if(!o.handL)P.swL=sw;if(!o.handR)P.swR=-sw;P.armL=run?.25:.05;P.armR=run?.25:.05;
  if(run){P.elbL=[-1,.6,-.2];P.elbR=[-1,.6,.2];}
  return P;}
// стоит и переминается (вместо «шага на месте»)
function g8idle(t,o={}){const ph=(o.ph||0),P=p5stand({});const b=Math.sin(t*1.7+ph*3);P.pel[1]+=.004*Math.sin(t*2.4+ph);P.side=-.03+.015*b;P.lean=.03+.01*Math.sin(t*1.1+ph);
  P.footL=[.09,-HB5.ank,-.1];P.footR=[-.05,-HB5.ank,.1];P.toeL=.04;P.armL=.05+.02*b;P.armR=-.04-.02*b;P.hPitch=.02*Math.sin(t*.9+ph);return P;}

/* ---- старые 2D-позы шага: помечаем, чтобы переходник взял новую походку ---- */
const poseWalk_3=poseWalk;
poseWalk=function(t,o){const P=poseWalk_3(t,o);const s=o.s,k=K53*s;
  P._w={t,v:o.v||0,s,floor:o.floor,lean:o.lean||0,x:P.pel[0],dist:o.dist,vm:o.vm,run:(o.lean||0)>=.25,ph0:o.ph0||0};return P;};
const lerpPose_3=lerpPose;lerpPose=function(A,B,u){const R=lerpPose_3(A,B,u);delete R._w;return R;};
// кто идёт со скоростью 0, но сдвигается по экрану (старые сцены двигали x снаружи) — скорость по прошлому кадру; кто стоит — стоит
let G8F={t:-9,i:0,prev:[],cur:[]},G8LT=0;
const CLIPdraw_7=CLIP.draw;CLIP.draw=(c,t,i)=>{if(Math.abs(t-G8F.t)>1e-6){G8F.prev=Math.abs(t-G8F.t)<.25?G8F.cur:[];G8F.cur=[];G8F.t=t;}G8F.i=0;{let si=0;while(si<S3.length-1&&t>=S3[si+1].t0)si++;G8LT=t-S3[si].t0;}return CLIPdraw_7(c,t,i);};
function g8from3(P3,s){const w=P3._w,k=K53*s;let vm,dist;
  if(w.vm!=null){vm=w.vm;dist=w.dist??vm*w.t;}
  else if(w.v){vm=w.v/k;dist=w.x/k;}
  else{const id=G8F.i++,pv=G8F.prev[id];G8F.cur[id]={x:w.x,s,t:G8F.t};
    if(pv&&Math.abs(pv.s-s)/s<.2&&G8F.t>pv.t){vm=(w.x-pv.x)/k/(G8F.t-pv.t);dist=w.x/k;}else{vm=0;dist=0;}}
  if(Math.abs(vm)<.12)return g8idle(w.t,{ph:w.x*.01});
  const C=w.run?cl(1.1+.7*Math.abs(vm),1.4,2.6):cl(.72+.55*Math.abs(vm),.9,1.7);
  const P=g8walk(dist/C+(w.ph0||0),{vm:Math.abs(vm),C,run:w.run,lean:w.lean>0?Math.min(w.lean*.8,.32):undefined});return P;}
const p3to5_8=p3to5;
p3to5=function(P3,s){if(!P3._w)return p3to5_8(P3,s);const k=K53*s,P=g8from3(P3,s);
  if(G8_HOLD){P.handR=[.16,-1.12,.16];P.elbR=[-.6,.4,.3];delete P.swR;}
  return {P,x:P3.pel[0],y:P3._w.floor-2*s,k};};
let G8_HOLD=0;
const man3_6=man3;man3=function(c,P3,s,o={}){G8_HOLD=(o.spear&&P3&&P3._w)?1:0;try{return man3_6(c,P3,s,o);}finally{G8_HOLD=0;}};

/* ---- 3D-шаг p5walk (колонна в горах, «садишься на коня») — та же походка ---- */
p5walk=function(t,o={}){const T=o.T||1,v=o.v??1.3,P=g8walk(t/T,{vm:v,C:v*T,handL:o.handL,handR:o.handR});if(o.lean!=null)P.lean=o.lean;return P;};

/* ---- колонна в пустыне: шла на месте, пока камера ехала, — теперь идёт вместе с Александром ---- */
column=function(c,t,G,n,o={}){const vx=o.vx??.9;for(let i=0;i<n;i++){const X=(o.x0??-6)+i*1.15+vx*G8LT,Z=o.z??8,[x,y,s]=G.P(X,Z),fs=s*1.72/380,
    P=poseWalk(t,{s:fs,x0:x,v:0,floor:y,T:1,vm:vx,dist:X,ph0:i*.37});gsh(c,x,y,fs*50,fs*10,.35);
    manC(c,P,fs,o.cos||'mac',t,{spear:{a:-.06,l:330}});}};

/* ---- горы: колонна ползёт вверх по склону (раньше шагала на месте, а склон уезжал), 24 кадра шага вместо 8 ---- */
function cloakWalker8(c,x,y,h,dist,o={}){const C=.95,ph=((dist/C+(o.ph||0))%1+1)%1,pb=Math.round(ph*24)/24%1,P=p5walk(pb,{T:1,v:C});P.lean=.3;P.hPitch=.3;P.handR=[.3,-1.25,.2];delete P.swR;
  manSpr(c,'cw8'+pb.toFixed(3),x,y,h,Math.PI,P,CLW,{weapon:{type:'spear',hand:'R',dir:[.45,-1,0],l:1.7,back:.4},capeL:.9,wide:1.6});}
const D4march_8=D4.march;
D4.march=(c,t,lt,k)=>{const l3=lt-4.45;if(!(lt>=4.45&&l3<1.05))return D4march_8(c,t,lt,k);setL(.3,-.8,'#e8f2ff','#1a2a4a');
  c.fillStyle=LG(c,0,0,0,H,[[0,'#1a2a5a'],[.5,'#5a7ab8'],[1,'#c8d8f0']]);c.fillRect(0,0,W,H);mount7(c,t,-60-l3*30,1320,1.05);
  const G=gcam({hy:1150,f:1000,hc:2.0,x0:-l3*.25});c.fillStyle=LG(c,0,900,0,H,[[0,'#dfe8fa'],[1,'#9aaed4']]);c.beginPath();c.moveTo(-20,H);c.lineTo(-20,1180);
  for(let i=0;i<=20;i++){const u=i/20,X=lp(5,-7,u),Z=lp(3.2,20,u),[x,y]=G.P(X,Z);c.lineTo(x+40,y-Math.sin(u*9)*6);}c.lineTo(W+40,700);c.lineTo(W+40,H);c.closePath();c.fill();
  const adv=lt*.55,pts=[];for(let i=0;i<16;i++){const u=(i+adv)/15,X=lp(4.2,-6.2,u)+(H1(i*3.7)-.5)*.3,Z=lp(3.6,19,u),[x,y,sc]=G.P(X,Z);pts.push([x,y,sc,i,adv*Math.hypot(10.4,15.4)/15]);}
  for(let j=pts.length-1;j>=0;j--){const [x,y,sc,i,d]=pts[j];if(i===5){const s2=sc*2.3/105;const R=horseF(c,hWalk((d/1.6)%1),x,y-63*s2,s2,-1,t,{blanket:'#c8282e',col:'#2a2230'});riderF(c,R,x,y-63*s2,s2,-1,t,{});continue;}cloakWalker8(c,x,y,1.8*sc,d,{ph:i*.37});}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,0,W,0,[[0,'rgba(230,240,255,.35)'],[1,'rgba(230,240,255,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.strokeStyle='rgba(255,255,255,.6)';c.lineCap='round';for(let i=0;i<90;i++){const x=(H1(i*3.1)*W*1.3+t*(700+H1(i)*500))%(W*1.3)-W*.15,y=(H1(i*7.3)*H+t*(120+H1(i)*80))%H,L=20+H1(i*1.7)*50;c.lineWidth=1.5+H1(i)*3;c.beginPath();c.moveTo(x,y);c.lineTo(x-L,y-L*.12);c.stroke();}c.restore();
  tag3(c,'ГИНДУКУШ · ПЕРЕВАЛЫ 3 500 М',540,520,{s:18,a:cl((l3-.2)/.3)});PST={bloom:.14,motes:0,grade:['#8ab0ff',.05]};};
