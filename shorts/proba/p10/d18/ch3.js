"use strict";
/* d18 · глава 3 «Юля» и «Клоун» (38,1–67,6 с). Юля — со спины и силуэтом в профиль (лица не рисуем), её слова — красные штампы на твоём «личном деле»,
   больница, другой клоун, сотня, туалет, Лёша, рисунок и коридор — готовые кадры v16 через мост (d18/bridge.js). */
window.D8=window.D8||{};
(()=>{const D=window.D8,K=D.k,SC=D.sc;D.after=D.after||{};
  /* ---------- Юля со спины: парка с капюшоном, рюкзак; x,y — ступни, k — пикс/м, ph — фаза шага; o.arm — [dx,dy] кисти правой руки (м) ---------- */
  K.hoodBack=(c,x,y,k,ph,o)=>{o=o||{};const rim=o.rim||[1,.8,.55],ri=o.ri??.8,body=o.body||[.08,.1,.07],X=v=>x+v*k,Y=v=>y-v*k,sw=Math.sin(ph);
    c.save();if(o.blur)c.filter=`blur(${o.blur}px)`;
    const legs=()=>{c.beginPath();for(const [s,ss] of [[-1,sw],[1,-sw]]){c.moveTo(X(s*.13),Y(.8));c.lineTo(X(s*.11+ss*.04),Y(.42));c.lineTo(X(s*.1+ss*.08),Y(.05));c.lineTo(X(s*.1+ss*.08+s*.05),Y(0));c.lineTo(X(s*.1+ss*.08-s*.06),Y(0));c.lineTo(X(s*.05+ss*.035),Y(.42));c.lineTo(X(s*.02),Y(.8));c.closePath();}};
    const parka=dx=>{c.beginPath();c.moveTo(X(-.06)+dx,Y(1.6));c.bezierCurveTo(X(-.17)+dx,Y(1.66),X(-.22)+dx,Y(1.5),X(-.23)+dx,Y(1.4));c.quadraticCurveTo(X(-.27)+dx,Y(1.3),X(-.26)+dx,Y(1.0));
      c.lineTo(X(-.27)+dx,Y(.7));c.quadraticCurveTo(X(0)+dx,Y(.64),X(.27)+dx,Y(.7));c.lineTo(X(.26)+dx,Y(1.0));c.quadraticCurveTo(X(.27)+dx,Y(1.3),X(.23)+dx,Y(1.4));
      c.bezierCurveTo(X(.22)+dx,Y(1.5),X(.17)+dx,Y(1.66),X(.06)+dx,Y(1.6));c.quadraticCurveTo(X(.14)+dx,Y(1.8),X(0)+dx,Y(1.84));c.quadraticCurveTo(X(-.14)+dx,Y(1.8),X(-.06)+dx,Y(1.6));c.closePath();};
    legs();c.fillStyle=css(rim,ri*.8);c.fill();c.save();c.translate(Math.max(1,k*.012),0);legs();c.fillStyle=css([.05,.06,.08]);c.fill();c.restore();
    if(o.arm){const sx=X(.2),sy=Y(1.38),hx=X(o.arm[0]),hy=Y(o.arm[1]);c.lineCap='round';c.strokeStyle=css(rim,ri);c.lineWidth=k*.12;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(sx+k*.05,(sy+hy)/2,hx,hy);c.stroke();
      c.strokeStyle=css(body);c.lineWidth=k*.1;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(sx+k*.05,(sy+hy)/2,hx,hy);c.stroke();}
    parka(0);c.fillStyle=css(rim,ri);c.fill();parka(Math.max(1,k*.014));c.fillStyle=lg(c,X(-.26),0,X(.26),0,[[0,css(mul(body,.7))],[.5,css(body)],[1,css(mul(body,1.35))]]);c.fill();
    // рюкзак: тело, клапан, кромка; складка парки (спереди рюкзака не видно)
    if(!o.front){c.fillStyle=css([.1,.1,.11]);rr(c,X(-.15),Y(1.42),k*.3,k*.38,k*.07);c.fill();c.fillStyle=css([.13,.13,.14]);rr(c,X(-.13),Y(1.42),k*.26,k*.12,k*.05);c.fill();
    c.strokeStyle=css(rim,.4*ri);c.lineWidth=Math.max(1,k*.006);rr(c,X(-.15),Y(1.42),k*.3,k*.38,k*.07);c.stroke();}
    c.strokeStyle=css(mul(body,.45));c.lineWidth=Math.max(1,k*.012);c.beginPath();c.moveTo(X(-.22),Y(1.0));c.quadraticCurveTo(X(-.08),Y(.94),X(-.02),Y(.74));c.stroke();c.restore();};
  /* ---------- клоун со спины: мешковатый костюм, жабо, кудри по бокам лысой шапочки, большие ботинки; o.arm — кисть левой руки ---------- */
  K.clownBack=(c,x,y,k,ph,o)=>{o=o||{};const rim=o.rim||[1,.85,.65],ri=o.ri??.85,X=v=>x+v*k,Y=v=>y-v*k,sw=Math.sin(ph),dark=[.07,.06,.05];
    c.save();const body=dx=>{c.beginPath();c.moveTo(X(-.2)+dx,Y(1.5));c.quadraticCurveTo(X(-.36)+dx,Y(1.48),X(-.38)+dx,Y(1.25));c.lineTo(X(-.42)+dx,Y(.78));c.quadraticCurveTo(X(-.4)+dx,Y(.66),X(-.3)+dx,Y(.66));
      c.lineTo(X(-.3+sw*.03)+dx,Y(.12));c.lineTo(X(-.04)+dx,Y(.12));c.lineTo(X(0)+dx,Y(.55));c.lineTo(X(.04)+dx,Y(.12));c.lineTo(X(.3-sw*.03)+dx,Y(.12));c.lineTo(X(.3)+dx,Y(.66));
      c.quadraticCurveTo(X(.4)+dx,Y(.66),X(.42)+dx,Y(.78));c.lineTo(X(.38)+dx,Y(1.25));c.quadraticCurveTo(X(.36)+dx,Y(1.48),X(.2)+dx,Y(1.5));c.closePath();};
    if(o.arm){const sx=X(-.3),sy=Y(1.38),hx=X(o.arm[0]),hy=Y(o.arm[1]);c.lineCap='round';c.strokeStyle=css(rim,ri);c.lineWidth=k*.16;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(sx-k*.05,(sy+hy)/2,hx,hy);c.stroke();
      c.strokeStyle=css(dark);c.lineWidth=k*.13;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(sx-k*.05,(sy+hy)/2,hx,hy);c.stroke();c.fillStyle=css([.85,.83,.8]);c.beginPath();c.arc(hx,hy,k*.06,0,TAU);c.fill();}
    body(0);c.fillStyle=css(rim,ri);c.fill();body(Math.max(1,k*.014));c.fillStyle=lg(c,X(-.4),0,X(.4),0,[[0,'#16130c'],[.5,'#2a2414'],[1,'#3a321a']]);c.fill();
    // клетка костюма — едва видна в контровом свете
    c.save();body(Math.max(1,k*.014));c.clip();c.strokeStyle='rgba(200,170,60,.16)';c.lineWidth=Math.max(1,k*.012);for(let i=-6;i<=6;i++){c.beginPath();c.moveTo(X(i*.07),Y(1.5));c.lineTo(X(i*.07),Y(.1));c.stroke();}
    for(let j=0;j<14;j++){c.beginPath();c.moveTo(X(-.45),Y(.2+j*.095));c.lineTo(X(.45),Y(.2+j*.095));c.stroke();}c.restore();
    // ботинки
    for(const [s,ss] of [[-1,sw],[1,-sw]]){c.fillStyle=css(rim,ri*.7);c.beginPath();c.ellipse(X(s*.2+ss*.03),Y(.06),k*.2,k*.085,0,0,TAU);c.fill();c.fillStyle='#4a0a0e';c.beginPath();c.ellipse(X(s*.2+ss*.03)+k*.01,Y(.055),k*.19,k*.078,0,0,TAU);c.fill();}
    // жабо
    for(let i=0;i<12;i++){const a=Math.PI+i/11*Math.PI;c.fillStyle=i%2?'#d9d3c6':'#bdb6a8';c.beginPath();c.arc(X(Math.cos(a)*.2),Y(1.52)-Math.sin(a)*k*.05,k*.06,0,TAU);c.fill();}
    // голова: лысая шапочка, кудри по бокам
    c.fillStyle=css(rim,ri);c.beginPath();c.arc(X(0),Y(1.72),k*.135,0,TAU);c.fill();c.fillStyle='#d8cfc2';c.beginPath();c.arc(X(0)+k*.01,Y(1.72),k*.125,0,TAU);c.fill();
    for(const s of [-1,1])for(let i=0;i<5;i++){const px=X(s*(.14+.04*Math.sin(i*1.7))),py=Y(1.64+i*.045);c.fillStyle=i%2?'#ff7a1a':'#e8580c';c.beginPath();c.arc(px+s*k*.04,py,k*.06,0,TAU);c.fill();}
    c.restore();};
  /* ---------- 28 · Юля уходит под фонарём, дождь (улица «Сумки») ---------- */
  SC.yulia_rain=(c,lt,d,t)=>{const C=CAM([1.5,1.5,1.4+lt*.45],-5,-1,980),yz=4.6+lt*1.1,fp=P(C,[1.95,STEP,yz]),k=C.f/fp[2];
    street(c,C,t,{objs:[{d:tc(C,[1.95,1,yz])[2],f:()=>K.hoodBack(c,fp[0],fp[1],k,yz*5.3,{rim:[1,.75,.45],ri:.9})}]});};
  /* ---------- 29 · рюкзак крупно: нашивки, баллончик краски, «19» ---------- */
  SC.yulia_19=(c,lt,d,t)=>{c.fillStyle=lg(c,0,0,W,H,[[0,'#1f2a1c'],[1,'#0b100a']]);c.fillRect(0,0,W,H);
    for(let i=0;i<40;i++){c.strokeStyle=`rgba(0,0,0,${(.1+hsh(i)*.15).toFixed(2)})`;c.lineWidth=6+hsh(i*3)*10;c.beginPath();const y=hsh(i*7)*H;c.moveTo(-50,y);c.quadraticCurveTo(540,y+(hsh(i*5)-.5)*300,1130,y+(hsh(i*9)-.5)*200);c.stroke();}
    const z=1+.05*lt/d;c.save();c.translate(540,1000);c.scale(z,z);c.rotate(-.04);
    // лямки уходят за край
    for(const s of [-1,1]){c.fillStyle='#17191b';c.beginPath();c.moveTo(s*170,-420);c.quadraticCurveTo(s*200,-700,s*150,-1100);c.lineTo(s*230,-1100);c.quadraticCurveTo(s*280,-700,s*260,-400);c.closePath();c.fill();}
    c.fillStyle='rgba(0,0,0,.5)';c.filter='blur(30px)';rr(c,-330,-430,700,900,80);c.fill();c.filter='none';
    c.fillStyle=lg(c,-340,0,340,0,[[0,'#232628'],[.5,'#34383b'],[1,'#1c1f21']]);rr(c,-340,-440,680,880,90);c.fill();
    c.fillStyle=lg(c,0,-440,0,-180,[[0,'#3c4144'],[1,'#2a2e31']]);rr(c,-320,-430,640,260,80);c.fill();c.strokeStyle='#121416';c.lineWidth=8;c.beginPath();c.moveTo(-300,-175);c.quadraticCurveTo(0,-205,300,-175);c.stroke();
    c.strokeStyle='#5a6064';c.lineWidth=5;c.setLineDash([16,10]);c.beginPath();c.moveTo(-300,-150);c.quadraticCurveTo(0,-182,300,-150);c.stroke();c.setLineDash([]);
    c.fillStyle='#16181a';rr(c,-60,-500,120,80,30);c.fill();c.fillStyle='#232628';rr(c,-40,-480,80,40,18);c.fill();
    rr(c,-250,180,500,230,50);c.fillStyle='#2c3033';c.fill();c.strokeStyle='#17191b';c.lineWidth=6;c.stroke();
    // нашивки: пацифик и перечёркнутая шуба
    c.fillStyle='#b8222c';c.beginPath();c.arc(-150,30,95,0,TAU);c.fill();c.strokeStyle='#f1e6d0';c.lineWidth=10;c.beginPath();c.arc(-150,30,62,0,TAU);c.moveTo(-150,-32);c.lineTo(-150,92);c.moveTo(-150,30);c.lineTo(-195,75);c.moveTo(-150,30);c.lineTo(-105,75);c.stroke();
    c.save();c.translate(140,70);c.rotate(.1);c.fillStyle='#e9e1c7';c.beginPath();c.arc(0,0,92,0,TAU);c.fill();
    c.fillStyle='#6b4a2f';c.beginPath();c.moveTo(-16,-58);c.lineTo(16,-58);c.quadraticCurveTo(52,-40,56,10);c.lineTo(46,58);c.lineTo(-46,58);c.lineTo(-56,10);c.quadraticCurveTo(-52,-40,-16,-58);c.fill();
    c.strokeStyle='#d01f2c';c.lineWidth=14;c.beginPath();c.arc(0,0,80,0,TAU);c.moveTo(-56,-56);c.lineTo(56,56);c.stroke();c.restore();
    // баллончик в боковом кармане
    c.fillStyle=lg(c,250,0,345,0,[[0,'#8a8f96'],[.5,'#d8dde3'],[1,'#7d8288']]);rr(c,250,-360,95,250,20);c.fill();c.fillStyle='#d01f2c';rr(c,262,-410,72,60,14);c.fill();
    c.fillStyle='#1b1e20';rr(c,236,-170,124,120,20);c.fill();
    c.restore();
    for(let i=0;i<70;i++){const x=hsh(i*3.3)*W,y=((hsh(i*5.1)*H+t*(120+hsh(i)*200))%H),r=3+hsh(i*7)*7;c.fillStyle='rgba(220,230,255,.35)';c.beginPath();c.ellipse(x,y,r*.7,r,0,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.fillRect(x-r*.2,y-r*.5,r*.35,r*.35);}
    const a=E.outB(clamp((lt-.1)/.35),2);if(a>0){c.save();c.translate(540,330);c.scale(a,a);txt(c,'19',0,0,{font:'900 300px Mont',fill:'#ffd23f',sw:18,stroke:'rgba(0,0,0,.55)'});c.restore();}};
  /* ---------- 30 · у бутика: струя краски летит и течёт по белой шубе ---------- */
  function boutique(c){c.fillStyle=lg(c,0,0,0,H,[[0,'#0d0c10'],[1,'#050405']]);c.fillRect(0,0,W,H);
    c.fillStyle=lg(c,0,240,0,1500,[[0,'#f7e3c0'],[1,'#d9b98a']]);c.fillRect(120,240,840,1260);
    for(const mx of [260,820]){c.fillStyle='rgba(110,80,55,.55)';c.beginPath();c.arc(mx,520,42,0,TAU);c.fill();c.beginPath();c.moveTo(mx-30,565);c.quadraticCurveTo(mx-95,700,mx-70,1000);c.lineTo(mx+70,1000);c.quadraticCurveTo(mx+95,700,mx+30,565);c.fill();c.fillRect(mx-6,1000,12,240);}
    c.fillStyle='#1a1410';c.fillRect(100,200,880,50);txt(c,'BOUTIQUE',540,226,{font:'700 40px Mont',fill:'#e8d3a8',ls:14});glow(c,540,800,700,[1,.85,.6],.3);
    c.fillStyle=lg(c,0,1500,0,H,[[0,'#2a241f'],[1,'#0c0a09']]);c.fillRect(0,1500,W,H);c.save();c.globalAlpha=.22;c.translate(0,3000);c.scale(1,-1);c.drawImage(c.canvas,0,1500,W,420,0,1080,W,420);c.restore();}
  function coatPath(c,x,y,s){c.beginPath();c.moveTo(x-s*.28,y+s*.3);c.quadraticCurveTo(x-s*1.05,y+s*.5,x-s*1.3,y+s*1.0);c.lineTo(x-s*1.48,y+s*2.7);c.quadraticCurveTo(x-s*1.36,y+s*2.9,x-s*1.2,y+s*2.75);
    c.lineTo(x-s*1.5,y+s*4.3);for(let i=0;i<=12;i++){const u=i/12;c.lineTo(x-s*1.5+u*s*3,y+s*4.3+Math.sin(i*2.3)*s*.07+(i%2)*s*.06);}
    c.lineTo(x+s*1.2,y+s*2.75);c.quadraticCurveTo(x+s*1.36,y+s*2.9,x+s*1.48,y+s*2.7);c.lineTo(x+s*1.3,y+s*1.0);c.quadraticCurveTo(x+s*1.05,y+s*.5,x+s*.28,y+s*.3);c.closePath();}
  function furBack(c,x,y,s,t,paint){coatPath(c,x,y,s);c.fillStyle=lg(c,x-s*1.5,0,x+s*1.5,0,[[0,'#bdb5aa'],[.45,'#f3efe8'],[1,'#b4ab9f']]);c.fill();
    c.save();coatPath(c,x,y,s);c.clip();c.strokeStyle='rgba(140,128,115,.45)';c.lineWidth=3;for(let i=0;i<140;i++){const px=x+(hsh(i)-.5)*s*3,py=y+s*.4+hsh(i*3)*s*4;c.beginPath();c.moveTo(px,py);c.quadraticCurveTo(px+(hsh(i*5)-.5)*14,py+10,px+(hsh(i*5)-.5)*10,py+22);c.stroke();}
    c.strokeStyle='rgba(120,110,98,.5)';c.lineWidth=5;c.beginPath();c.moveTo(x-s*1.18,y+s*1.1);c.quadraticCurveTo(x-s*1.1,y+s*2,x-s*1.2,y+s*2.75);c.moveTo(x+s*1.18,y+s*1.1);c.quadraticCurveTo(x+s*1.1,y+s*2,x+s*1.2,y+s*2.75);c.stroke();
    if(paint>0){const k=paint;for(let i=0;i<10;i++){const px=x-s*.95+hsh(i*3)*s*1.7,py=y+s*.6+hsh(i*7)*s*1.2,r=s*(.24+hsh(i*5)*.34)*Math.min(1,k*1.6);
        c.fillStyle='#b0101c';c.beginPath();c.ellipse(px,py,r,r*.8,hsh(i)*3,0,TAU);c.fill();const dl=s*(.5+hsh(i*9)*1.8)*clamp(k-.15);c.fillRect(px-r*.12,py,r*.24,dl);c.beginPath();c.arc(px,py+dl,r*.17,0,TAU);c.fill();}
      c.fillStyle='rgba(255,130,130,.35)';for(let i=0;i<7;i++){c.beginPath();c.ellipse(x-s*.6+hsh(i*11)*s*1.2,y+s*.7+hsh(i*13)*s,s*.07,s*.03,0,0,TAU);c.fill();}}
    c.restore();
    c.fillStyle='#2b1d14';c.beginPath();c.ellipse(x,y-s*.05,s*.34,s*.42,0,0,TAU);c.fill();c.beginPath();c.arc(x+s*.04,y-s*.5,s*.22,0,TAU);c.fill();c.fillStyle='rgba(255,220,170,.25)';c.beginPath();c.ellipse(x-s*.12,y-s*.25,s*.08,s*.2,.3,0,TAU);c.fill();}
  const PS=[[-60,1560],[260,620],[560,1150]];// струя: из-за левого края в спину
  const bz=u=>{const a=PS[0],b=PS[1],e=PS[2],v=1-u;return [v*v*a[0]+2*v*u*b[0]+u*u*e[0],v*v*a[1]+2*v*u*b[1]+u*u*e[1]];};
  function stream(c,u0,u1,w){if(u1<=u0)return;const n=24,L=[],R=[];for(let i=0;i<=n;i++){const u=lerp(u0,u1,i/n),p=bz(u),q=bz(Math.min(1,u+.01)),dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy)||1,hw=w*(.55+.45*Math.sin(i*1.3+u*9))*(1-.35*u);
      L.push([p[0]-dy/l*hw,p[1]+dx/l*hw]);R.push([p[0]+dy/l*hw,p[1]-dx/l*hw]);}
    c.beginPath();L.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));R.reverse().forEach(p=>c.lineTo(p[0],p[1]));c.closePath();c.fillStyle='#c0121f';c.fill();
    c.fillStyle='rgba(255,150,150,.45)';const m=bz((u0+u1)/2);c.beginPath();c.ellipse(m[0]-6,m[1]-8,w*.5,w*.15,-.9,0,TAU);c.fill();
    for(let i=0;i<10;i++){const p=bz(lerp(u0,u1,hsh(i*3))),r=6+hsh(i*5)*12;c.fillStyle='#c0121f';c.beginPath();c.arc(p[0]+(hsh(i*7)-.5)*90,p[1]+(hsh(i*9)-.5)*70,r,0,TAU);c.fill();}}
  SC.paint=(c,lt,d,t)=>{const hit=.5,x0=D.buf(6);boutique(x0);const k=clamp((lt-hit)/.55);furBack(x0,560,960,190,t,k);
    if(lt<hit+.3){const p=clamp(lt/hit);stream(x0,Math.max(0,p-.55),p,46);if(lt>hit){const q=(lt-hit)/.3;stream(x0,.55+q*.4,1,30*(1-q));}}
    if(lt>hit&&lt<hit+.45){const q=(lt-hit)/.45;for(let i=0;i<26;i++){const a=-Math.PI*.95+hsh(i*3)*Math.PI*1.1,v=180+hsh(i*5)*380,px=560+Math.cos(a)*v*q,py=1150+Math.sin(a)*v*q+700*q*q;
      x0.fillStyle=`rgba(192,18,31,${(1-q).toFixed(2)})`;x0.beginPath();x0.arc(px,py,(4+hsh(i*7)*10)*(1-q*.5),0,TAU);x0.fill();}}
    const sh=lt>hit&&lt<hit+.2?(1-(lt-hit)/.2)*16:0;c.drawImage(x0.canvas,Math.sin(lt*80)*sh,Math.cos(lt*65)*sh);};
  /* ---------- 31 · Юля в профиль у VELVET: тёмный силуэт на розовой стене, розовая кромка по лицу ---------- */
  function hoodSil(c,x,y,s){c.beginPath();c.moveTo(x+.9*s,y-.92*s);c.bezierCurveTo(x+.4*s,y-1.18*s,x-.3*s,y-1.15*s,x-.42*s,y-.62*s);
    c.quadraticCurveTo(x-.5*s,y-.45*s,x-.55*s,y-.33*s);c.quadraticCurveTo(x-.62*s,y-.2*s,x-.6*s,y-.1*s);c.quadraticCurveTo(x-.66*s,y+.06*s,x-.76*s,y+.2*s);
    c.quadraticCurveTo(x-.72*s,y+.28*s,x-.62*s,y+.3*s);c.quadraticCurveTo(x-.66*s,y+.36*s,x-.64*s,y+.41*s);c.lineTo(x-.59*s,y+.45*s);c.quadraticCurveTo(x-.65*s,y+.5*s,x-.62*s,y+.55*s);
    c.quadraticCurveTo(x-.56*s,y+.6*s,x-.58*s,y+.66*s);c.quadraticCurveTo(x-.62*s,y+.78*s,x-.45*s,y+.84*s);c.quadraticCurveTo(x-.3*s,y+.9*s,x-.27*s,y+1.08*s);
    c.quadraticCurveTo(x-.5*s,y+1.25*s,x-.95*s,y+1.6*s);c.lineTo(x-1.1*s,y+3.2*s);c.lineTo(x+1.5*s,y+3.2*s);c.lineTo(x+1.3*s,y+1.6*s);c.quadraticCurveTo(x+1.2*s,y+.6*s,x+1.05*s,y+.15*s);c.quadraticCurveTo(x+1.08*s,y-.6*s,x+.9*s,y-.92*s);c.closePath();}
  K.hoodSil=hoodSil;K.kidProf=kidProf;
  SC.yulia_says=(c,lt,d,t)=>{const fl=.88+.12*Math.sin(t*23)*Math.sin(t*7);c.fillStyle=lg(c,0,0,0,H,[[0,'#3a0d2a'],[.5,'#1a0714'],[1,'#07040a']]);c.fillRect(0,0,W,H);
    c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=4;for(let r=0;r<40;r++){const y=r*48;c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();for(let i=0;i<9;i++){const x=(i*140+(r%2)*70)%W;c.beginPath();c.moveTo(x,y);c.lineTo(x,y+48);c.stroke();}}
    glow(c,560,420,760,[1,.2,.65],.45*fl);c.save();c.font='900 210px Mont';c.textAlign='center';c.shadowColor='rgba(255,40,160,.95)';c.shadowBlur=70;c.fillStyle=`rgba(255,110,200,${fl.toFixed(3)})`;c.fillText('VELVET',560,500);c.shadowBlur=0;c.fillStyle=`rgba(255,235,250,${(.7*fl).toFixed(3)})`;c.fillText('VELVET',560,500);c.restore();
    K.rain(c,t,{n:240,a:.8,col:'255,160,215'});const z=1+.05*lt/d,x=430,y=1010,s=290;c.save();c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);
    glow(c,x+170,y-60,620,[1,.3,.72],.5*fl);glow(c,x-120,y+80,380,[1,.45,.8],.22*fl);c.save();c.translate(-7,-4);hoodSil(c,x,y,s);c.fillStyle='rgba(255,90,190,.95)';c.fill();c.restore();hoodSil(c,x,y,s);c.fillStyle=lg(c,x-s,0,x+s*1.4,0,[[0,'#0d0710'],[1,'#050307']]);c.fill();
    c.strokeStyle='rgba(255,150,220,.35)';c.lineWidth=s*.05;c.beginPath();c.moveTo(x+.5*s,y-1.05*s);c.quadraticCurveTo(x-.1*s,y-1.1*s,x-.38*s,y-.62*s);c.stroke();
    const talk=Math.max(0,Math.sin(lt*9));if(talk>.15){c.fillStyle=`rgba(255,225,240,${(.13*talk).toFixed(3)})`;c.beginPath();c.ellipse(x-.95*s-lt*50,y+.42*s,60+lt*35,24+lt*10,-.1,0,TAU);c.fill();}
    c.restore();};
  /* ---------- 32–34 · её слова — красные штампы на твоём «личном деле» ---------- */
  const STP=[['СЛАБЫЙ',300,560,-.18],['ЖАДНЫЙ',720,900,.12],['ВЫСОКОМЕРНЫЙ',540,1250,-.06]];
  function stamp(c,s,x,y,a,k){if(k<=0)return;const sc=k<1?lerp(1.7,1,E.outC(k)):1;c.save();c.translate(x,y);c.rotate(a);c.scale(sc,sc);c.globalAlpha=Math.min(1,k*3);
    c.font='900 96px Mont';const w=c.measureText(s).width+60;c.strokeStyle='rgba(196,18,30,.9)';c.lineWidth=12;rr(c,-w/2,-70,w,140,16);c.stroke();
    c.fillStyle='rgba(196,18,30,.88)';c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,6);
    c.globalCompositeOperation='destination-out';for(let i=0;i<40;i++){c.fillStyle=`rgba(0,0,0,${(.15+hsh(i)*.35).toFixed(2)})`;c.beginPath();c.arc((hsh(i*3)-.5)*w,(hsh(i*5)-.5)*120,2+hsh(i*7)*8,0,TAU);c.fill();}c.restore();}
  ['word1','word2','word3'].forEach((id,n)=>{D.after[id]=(c,lt,d,t)=>{for(let i=0;i<=n;i++)stamp(c,STP[i][0],STP[i][1],STP[i][2],STP[i][3],i<n?1:clamp((lt-.02)/.12));
    if(lt<.12){const sh=(1-lt/.12)*14;const x=D.buf(6);x.drawImage(c.canvas,0,0);c.clearRect(0,0,W,H);c.drawImage(x.canvas,Math.sin(lt*90)*sh,Math.cos(lt*70)*sh);}};});
  /* ---------- 35 · коридор больницы: Юля ведёт клоуна за руку, оба со спины против окна ---------- */
  D.corr=(c,C,t)=>{const L=-1.35,R=1.35,Hc=2.9,ZE=27,z0=C.E[2]-1,wall=[.36,.42,.39],paint=[.2,.32,.29];
    c.fillStyle='#0b0d0c';c.fillRect(0,0,W,H);
    fill3(c,C,[[L,0,ZE],[R,0,ZE],[R,Hc,ZE],[L,Hc,ZE]],'#f4f1e6');const wc=P(C,[0,1.5,ZE]);glow(c,wc[0],wc[1],620,[1,.95,.8],.55);
    fill3(c,C,[[L,Hc,z0],[R,Hc,z0],[R,Hc,ZE],[L,Hc,ZE]],css([.18,.2,.19]));
    for(const x of [L,R]){fill3(c,C,[[x,0,z0],[x,Hc,z0],[x,Hc,ZE],[x,0,ZE]],css(wall));fill3(c,C,[[x,0,z0],[x,1.25,z0],[x,1.25,ZE],[x,0,ZE]],css(paint));
      for(let z=Math.ceil(z0/4)*4+1;z<ZE-1;z+=4){fill3(c,C,[[x,0,z],[x,2.1,z],[x,2.1,z+1.1],[x,0,z+1.1]],css([.55,.5,.4]));fill3(c,C,[[x,1.25,z+.25],[x,1.85,z+.25],[x,1.85,z+.85],[x,1.25,z+.85]],css([.85,.9,.85],.5));}}
    fill3(c,C,[[L,0,z0],[R,0,z0],[R,0,ZE],[L,0,ZE]],css([.14,.16,.15]));
    for(let z=Math.ceil(z0/3)*3;z<ZE;z+=3){fill3(c,C,[[-.35,Hc-.01,z],[.35,Hc-.01,z],[.35,Hc-.01,z+1.2],[-.35,Hc-.01,z+1.2]],'#fbfaf2');const lp=P(C,[0,Hc,z+.6]);if(lp[2]>.2){glow(c,lp[0],lp[1],180/lp[2]*3,[1,.97,.88],.5);
      const rf=P(C,[0,-Hc*.6,z+.6]);glow(c,rf[0],rf[1],120/lp[2]*3,[1,.97,.88],.12);}pool(c,C,[0,.002,z+.6],[1,0,0],[0,0,1],1.5,[1,.96,.85],.18);}
    const a=P(C,[-.8,0,ZE]),b=P(C,[.8,0,ZE]);c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,0,a[1],0,H,[[0,'rgba(255,245,220,.35)'],[1,'rgba(255,245,220,0)']]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(b[0]+420,H);c.lineTo(a[0]-420,H);c.closePath();c.fill();c.restore();
    c.fillStyle=rg(c,540,900,200,540,900,1300,[[0,'rgba(240,235,215,.08)'],[1,'rgba(0,0,0,.5)']]);c.fillRect(0,0,W,H);};
  SC.clown_walk=(c,lt,d,t)=>{const C=CAM([0,1.45,-.4+lt*.5],0,0,900),z=3.2+lt*.75,ph=z*5.6,y=P(C,[-.42,0,z]),k=C.f/y[2],cl=P(C,[.38,0,z]);D.corr(c,C,t);
    const hand=[(y[0]+cl[0])/2,y[1]-.85*k];K.hoodBack(c,y[0],y[1],k,ph,{rim:[1,.95,.82],ri:.95,body:[.06,.07,.06],arm:[(hand[0]-y[0])/k,.85]});
    K.clownBack(c,cl[0],cl[1],k*1.02,ph+1.6,{rim:[1,.95,.82],ri:.95,arm:[(hand[0]-cl[0])/(k*1.02),.85/1.02]});};
  /* ---------- 37 · пинок: красный ботинок другого клоуна влетает справа, удар, тряска, конфетти (поверх кадра v16 K34) ---------- */
  D.after.kick=(c,lt,d,t,S)=>{const W8=window.PLAN18.words.find(w=>w.w.startsWith('пинок')),ti=W8?W8.a-S.a+.04:.7,u=lt-ti,hx=800,hy=1170;
    const shoe=(x,y,a,bl)=>{c.save();c.translate(x,y);c.rotate(a);if(bl)c.filter=`blur(${bl}px)`;c.fillStyle='#14110e';c.beginPath();c.moveTo(60,-60);c.lineTo(700,-900);c.lineTo(860,-780);c.lineTo(150,40);c.closePath();c.fill();
      c.fillStyle='#f1ece4';rr(c,-40,10,330,46,20);c.fill();c.fillStyle=rg(c,40,-40,10,60,0,260,[[0,'#ff6a6a'],[.45,'#d6101c'],[1,'#6a070c']]);c.beginPath();c.ellipse(80,-10,230,92,-.08,0,TAU);c.fill();
      c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(0,-58,90,20,-.15,0,TAU);c.fill();c.restore();};
    if(u<-.42||u>.9)return;
    if(u<0){const k=E.inQ(clamp((u+.42)/.42));shoe(lerp(1450,hx+110,k),lerp(1020,hy,k),lerp(.35,-.15,k),(1-k)*8+1);return;}
    // удар: кадр дёргается вперёд, ботинок уходит, вспышка-звезда, конфетти с пола
    const sh=Math.max(0,1-u/.35)*26,x=D.buf(6);x.drawImage(c.canvas,0,0);c.clearRect(0,0,W,H);c.save();c.translate(540,960);c.rotate(Math.sin(u*60)*.012*sh/26);c.translate(-540,-960);c.drawImage(x.canvas,-E.outC(clamp(u/.12))*40+Math.sin(u*85)*sh,Math.cos(u*70)*sh*.6);c.restore();
    if(u<.4){const r=E.inQ(clamp((u-.1)/.3));shoe(lerp(hx+110,1500,r),lerp(hy,1500,r),-.15,r*10);}
    if(u<.22){const k=u/.22;c.save();c.translate(hx,hy);c.globalAlpha=1-k;c.fillStyle='#fff6c8';c.beginPath();for(let i=0;i<16;i++){const a=i/16*TAU,r=(i%2?70:190)*(.6+k);c.lineTo(Math.cos(a)*r,Math.sin(a)*r);}c.closePath();c.fill();
      c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=10;for(let i=0;i<10;i++){const a=i/10*TAU+.3;c.beginPath();c.moveTo(Math.cos(a)*220*(.5+k),Math.sin(a)*220*(.5+k));c.lineTo(Math.cos(a)*380*(.5+k),Math.sin(a)*380*(.5+k));c.stroke();}c.restore();}
    const CF=['#ffd23f','#ff4d6d','#4dc3ff','#7dff8a','#ffffff'];for(let i=0;i<70;i++){const q=u-hsh(i*3)*.08;if(q<0)continue;const vx=(hsh(i*5)-.5)*900,vy=-900-hsh(i*7)*900,px=hx-60+vx*q,py=1500+vy*q+1500*q*q;if(py>H+40)continue;
      c.save();c.translate(px,py);c.rotate(q*(6+hsh(i)*10));c.fillStyle=CF[i%5];c.fillRect(-12,-6*Math.abs(Math.cos(q*14+i)),24,12*Math.abs(Math.cos(q*14+i))+1);c.restore();}};
  /* ---------- 38 · Лёша против окна туалета: силуэт в профиль, маска под подбородком, пар от батареи ---------- */
  function kidProf(c,x,y,s){c.beginPath();c.moveTo(x+.2*s,y-1.0*s);c.bezierCurveTo(x-.3*s,y-1.05*s,x-.7*s,y-.75*s,x-.78*s,y-.4*s);c.quadraticCurveTo(x-.9*s,y-.2*s,x-.86*s,y-.06*s);
    c.quadraticCurveTo(x-.92*s,y+.08*s,x-1.0*s,y+.2*s);c.quadraticCurveTo(x-.96*s,y+.28*s,x-.87*s,y+.29*s);c.quadraticCurveTo(x-.93*s,y+.36*s,x-.9*s,y+.41*s);c.lineTo(x-.85*s,y+.44*s);
    c.quadraticCurveTo(x-.91*s,y+.49*s,x-.86*s,y+.54*s);c.quadraticCurveTo(x-.82*s,y+.7*s,x-.6*s,y+.76*s);c.quadraticCurveTo(x-.45*s,y+.82*s,x-.42*s,y+1.0*s);c.lineTo(x-.42*s,y+1.18*s);
    c.quadraticCurveTo(x-.62*s,y+1.3*s,x-.82*s,y+1.48*s);c.quadraticCurveTo(x-1.0*s,y+1.62*s,x-1.0*s,y+1.95*s);c.quadraticCurveTo(x-1.02*s,y+2.8*s,x-.95*s,y+3.8*s);c.lineTo(x+1.0*s,y+3.8*s);c.quadraticCurveTo(x+1.06*s,y+2.6*s,x+1.02*s,y+2.0*s);c.quadraticCurveTo(x+.98*s,y+1.5*s,x+.7*s,y+1.3*s);c.quadraticCurveTo(x+.55*s,y+1.2*s,x+.45*s,y+1.12*s);
    c.quadraticCurveTo(x+.55*s,y+.85*s,x+.7*s,y+.6*s);c.bezierCurveTo(x+.95*s,y+.2*s,x+.85*s,y-.75*s,x+.2*s,y-1.0*s);c.closePath();}
  SC.lesha=(c,lt,d,t)=>{c.fillStyle='#c9d6d7';c.fillRect(0,0,W,H);
    c.strokeStyle='rgba(120,150,150,.35)';c.lineWidth=3;for(let y=0;y<H;y+=90){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}for(let x=0;x<W;x+=90){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke();}
    const wx=240,wy=260,ww=640,wh=820;c.fillStyle=lg(c,0,wy,0,wy+wh,[[0,'#ffffff'],[1,'#eef6ff']]);c.fillRect(wx,wy,ww,wh);c.fillStyle='#b9c6c8';c.fillRect(wx+ww/2-9,wy,18,wh);c.fillRect(wx,wy+wh*.45,ww,18);
    c.strokeStyle='#a7b3b5';c.lineWidth=24;c.strokeRect(wx,wy,ww,wh);glow(c,560,640,760,[1,1,.96],.32);c.fillStyle=lg(c,0,1080,0,H,[[0,'#2c4a4a'],[1,'#122222']]);c.fillRect(0,1080,W,H-1080);c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=3;for(let y=1080;y<H;y+=90){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();}for(let x=0;x<W;x+=90){c.beginPath();c.moveTo(x,1080);c.lineTo(x,H);c.stroke();}
    c.fillStyle='#c3cdcf';for(let i=0;i<9;i++)rr(c,280+i*62,1170,44,240,12),c.fill();c.fillStyle='rgba(255,255,255,.5)';for(let i=0;i<9;i++)c.fillRect(288+i*62,1180,10,220);
    for(let i=0;i<7;i++){const q=(t*.35+i/7)%1,px=320+i*80+Math.sin(q*6+i)*30,py=1160-q*700;c.fillStyle=`rgba(255,255,255,${(.22*(1-q)).toFixed(3)})`;c.beginPath();c.ellipse(px,py,50+q*90,30+q*50,0,0,TAU);c.fill();}
    const z=1+.04*lt/d,x=660,y=900,s=205;c.save();c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);
    c.save();c.translate(-8,-3);kidProf(c,x,y,s);c.fillStyle='rgba(255,255,250,.95)';c.fill();c.restore();
    kidProf(c,x,y,s);c.fillStyle=lg(c,x-s,0,x+s*1.2,0,[[0,'#3c4648'],[1,'#252c2e']]);c.fill();
    c.save();kidProf(c,x,y,s);c.clip();c.lineWidth=22;for(let i=-4;i<10;i++){c.strokeStyle=i%2?'rgba(170,110,40,.22)':'rgba(120,40,30,.2)';c.beginPath();c.moveTo(x-1.3*s+i*60,y+1.1*s);c.lineTo(x-1.3*s+i*60,y+3.9*s);c.stroke();}
    for(let j=0;j<11;j++){c.strokeStyle=j%2?'rgba(170,110,40,.22)':'rgba(120,40,30,.2)';c.beginPath();c.moveTo(x-1.3*s,y+1.25*s+j*60);c.lineTo(x+1.4*s,y+1.25*s+j*60);c.stroke();}c.restore();
    c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=4;c.beginPath();c.ellipse(x+.18*s,y+.1*s,.13*s,.2*s,.2,0,TAU);c.stroke();
    c.fillStyle='#9cc8e8';c.beginPath();c.moveTo(x-.72*s,y+.72*s);c.quadraticCurveTo(x-.5*s,y+.98*s,x-.18*s,y+.9*s);c.lineTo(x-.12*s,y+.72*s);c.quadraticCurveTo(x-.45*s,y+.78*s,x-.62*s,y+.6*s);c.closePath();c.fill();
    c.strokeStyle='#9cc8e8';c.lineWidth=5;c.beginPath();c.moveTo(x-.14*s,y+.75*s);c.quadraticCurveTo(x+.08*s,y+.45*s,x+.12*s,y+.18*s);c.stroke();
    c.restore();};
})();
