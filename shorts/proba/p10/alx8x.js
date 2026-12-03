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

/* ---- камера как у Династии (пункт 32: «мёртвая или вялый микро-дрейф»): в каждой сцене наезд или отъезд 12–30 %, с панорамой,
   на склейке — короткий толчок; у отдельных сцен — свой ход (отъезд от спины к войску, наезд на лезвие, зум на всадника) ---- */
const CAM8={hero:[1.4,1.0,540,1150],spears:[1.0,1.18,540,900],army:[1.22,1.02,540,1000],plain:[1.0,1.14,540,960],enemy:[1.0,1.2,540,980],horde:[1.18,1.0,540,980],
  chariot:[1.0,1.32,620,1250],elephant:[1.0,1.16,540,900],gens:[1.0,1.14,560,800],hand:[1.0,1.2,560,900],gens2:[1.14,1.24,560,820],rear:[1.0,1.14,540,1000],
  pella:[1.0,1.15,600,1000],ride:[1.1,1.0,540,960],eyes:[1.0,1.16,540,900],philip:[1.0,1.15,400,900],plots:[1.0,1.18,540,960],greece:[1.0,1.15,540,960],
  persia:[1.0,1.12,540,960],spear:[1.0,1.18,540,1100],knot:[1.0,1.22,540,900],cut:[1.15,1.0,540,900],egypt:[1.0,1.08,540,1200],gaug:[1.25,1.0,540,960],
  darius:[1.0,1.18,540,900],horns:[1.0,1.16,600,1150],charge:[1.0,1.2,540,1200],arrows:[1.0,1.3,600,1000],darius2:[1.05,1.3,540,880],flee:[1.15,1.0,540,1100],
  fall:[1.0,1.16,540,1100],march:[1.0,1.14,540,1100],india:[1.0,1.16,540,1000],death:[1.0,1.2,560,1100],ruins:[1.18,1.0,540,1100],heirs:[1.0,1.16,540,1000],caesar:[1.0,1.14,540,1000]};
function cam8(S,si,k,t,lt){const q=CAM8[S.d]||(si%2?[1.16,1.02,540,960]:[1.02,1.16,540,960]),e=k*k*(3-2*k),z0=lp(q[0],q[1],e),kick=.045*Math.exp(-lt*7),z=z0+kick,
  pan=(si%2?1:-1)*lp(-1,1,e)*Math.max(0,(Math.min(q[0],q[1])-1))*420,dx=pan+Math.sin(t*.37+si)*6,dy=Math.cos(t*.29+si*1.7)*5;return {z,cx:q[2],cy:q[3],dx,dy};}
{const src=CLIPdraw_7.toString(),a="const z=1.025+.045*eio(k),dx=Math.sin(t*.37+si)*8,dy=Math.cos(t*.29+si*1.7)*6;c.translate(540+dx,960+dy);c.scale(z,z);c.translate(-540,-960);";
 if(src.includes(a))CLIPdraw_7=(new Function('return '+src.replace(a,"const C8=cam8(S,si,k,t,lt);c.translate(C8.cx+C8.dx,C8.cy+C8.dy);c.scale(C8.z,C8.z);c.translate(-C8.cx,-C8.cy);")))();
 else console.error('cam8: не нашёл строку камеры');}
