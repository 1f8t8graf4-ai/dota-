/* «Александр» v8.1 — остальное по 505 пунктам Gemini: тряска сильнее, трубы без «вайфая», пыль и обломки Персеполя,
   поклон волной в Египте, Александр в Египте идёт, а не скользит. */
// ---- тряска камеры: вдвое сильнее на ударах (шаг слона, удар мечом, рога, атака, обрушение, финал) + новые удары ----
KICK.push([73.5,22,.5],[86.4,20,.6],[87.6,18,.6]);
const shake7_7=shake7;shake7=function(t){const [x,y]=shake7_7(t);return [x*2.1,y*2.1];};
// ---- 1:11 рога: вместо белых дужек-«вайфая» — мягкая волна звука и жар из раструба ----
{const src=D4.horns.toString(),i0=src.indexOf('for(let q=0;q<3;q++){const r=((lt*1.8'),i1=src.indexOf('c.stroke();}',i0)+'c.stroke();}'.length;
 if(i0>0)D4.horns=(new Function('return '+src.slice(0,i0)+"{c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,0,-L-30,0,300,[[0,'rgba(255,236,170,.55)'],[.35,'rgba(255,200,120,.2)'],[1,'rgba(255,190,110,0)']]);c.fillRect(-320,-L-330,640,620);for(let q=0;q<3;q++){const r=((lt*2.2+ph+q/3)%1);c.fillStyle=RG(c,0,-L-30-r*200,0,90+r*170,[[0,'rgba(255,230,170,0)'],[.7,'rgba(255,226,160,'+(.2*(1-r))+')'],[1,'rgba(255,220,150,0)']]);c.fillRect(-300,-L-330-r*200,600,600);}c.restore();}"+src.slice(i1)))();}
// ---- 1:26 Персеполь: колонны падают с пылью, крошкой и обломками ----
const D4fall_7=D4.fall;
D4.fall=(c,t,lt,k)=>{D4fall_7(c,t,lt,k);const a=ss(1.3,1.9,lt);if(a<=0)return;c.save();
  for(let i=0;i<26;i++){const u=H1(i*7.3),x=lp(80,1000,u),age=cl(lt-1.3-H1(i*3.1)*.6,0,3),r=60+age*150+H1(i)*60,y=1460-age*90-H1(i*5.7)*120;
    c.globalAlpha=a*cl(1-age/3,0,1)*.55;c.fillStyle=RG(c,x,y,0,r,[[0,'rgba(196,150,110,.9)'],[.6,'rgba(170,120,90,.35)'],[1,'rgba(150,100,80,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
  c.globalAlpha=1;for(let i=0;i<40;i++){const u=H1(i*11.3),age=lt-1.35-H1(i*2.7)*.5;if(age<0||age>1.4)continue;const vx=(u-.5)*700,vy=-300-H1(i*4.1)*500,x=540+(H1(i*6.1)-.5)*800+vx*age,y=1380+vy*age+900*age*age,s2=4+H1(i*9.9)*10;
    c.fillStyle=i%3?'#d9b98a':'#8a6a4a';c.save();c.translate(x,y);c.rotate(age*8+i);c.fillRect(-s2/2,-s2/2,s2,s2*.7);c.restore();}
  c.restore();};
// ---- 0:59 Египет: поклон волной — те, к кому Александр подходит, склоняются; он идёт, а не скользит ----
const D4egypt_7=D4.egypt;
D4.egypt=(c,t,lt,k)=>{const pk=poseKneel,pw=poseWalk,az=lp(5.2,10,ss(0,5,lt)),vm=lt<5?Math.max(.35,4.8*6*(ss(0,5,lt+.05)-ss(0,5,lt-.05))):0;
  poseKneel=function(x,y,s,bow){const Z=2200/Math.max(1,y-980)+lt*.4,near=ss(az+7,az+1.2,Z);return pk(x,y,s,lp(.08,1,near)+(bow-.75)*.5);};
  poseWalk=function(tt,o){return pw(tt,Object.assign({},o,{vm,dist:az}));};
  try{D4egypt_7(c,t,lt,k);}finally{poseKneel=pk;poseWalk=pw;}};
