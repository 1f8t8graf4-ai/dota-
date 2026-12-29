// Полигон. Один 3D-холст, любой самолёт и любой подвес. Два режима: «Показать» (самолёт летит сам) и «Сам».
window.Sim=(()=>{
const PI=Math.PI,H=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
const km=m=>m>=9950?Math.round(m/1000)+' км':m>=950?(m/1000).toFixed(1).replace('.',',')+' км':Math.max(0,Math.round(m/10)*10)+' м';
const wrap=a=>{a=(a+PI)%(2*PI);return(a<0?a+2*PI:a)-PI},calm=matchMedia('(prefers-reduced-motion:reduce)');
let CFG={},W,T,V3,cl=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sm,canvas,U,S,def,raf=0,last=0,seen=true,fx,TMP;

// ---------- звук: пищалка СПО, пуск, взрыв, двигатель ----------
const Snd=(()=>{let a,g,eng,ef,nz,on=true,next=0;const start=()=>{if(a)return a.resume();const C=window.AudioContext||window.webkitAudioContext;if(!C)return;a=new C();g=a.createGain();g.gain.value=on?.5:0;g.connect(a.destination);
  nz=a.createBuffer(1,a.sampleRate*2,a.sampleRate);const d=nz.getChannelData(0);let l=0;for(let i=0;i<d.length;i++){l=(l+.03*(Math.random()*2-1))/1.03;d[i]=l*3.2}
  const s=a.createBufferSource();s.buffer=nz;s.loop=true;ef=a.createBiquadFilter();ef.type='lowpass';ef.frequency.value=320;eng=a.createGain();eng.gain.value=0;s.connect(ef).connect(eng).connect(g);s.start()};
  const tone=(f,t,d,v,ty='square')=>{const o=a.createOscillator(),q=a.createGain();o.type=ty;o.frequency.value=f;q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(v,t+.006);q.gain.setValueAtTime(v,t+d-.012);q.gain.linearRampToValueAtTime(0,t+d);o.connect(q).connect(g);o.start(t);o.stop(t+d)};
  const hiss=(d,f0,f1,v)=>{if(!a)return;const s=a.createBufferSource(),f=a.createBiquadFilter(),q=a.createGain(),t=a.currentTime;s.buffer=nz;f.type='lowpass';f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(f1,t+d);q.gain.setValueAtTime(v,t);q.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f).connect(q).connect(g);s.start(t);s.stop(t+d)};
  return{start,get on(){return on},toggle(){on=!on;if(a)g.gain.value=on?.5:0;return on},
  rwr(m){if(!a||!m)return;const t=a.currentTime;if(t<next)return;if(m==='ping'){tone(1150,t,.07,.10);next=t+1.1}else if(m==='lock'){tone(1450,t,.07,.11);next=t+.2}else if(m==='launch'){tone(1750,t,.06,.13);tone(1300,t+.07,.06,.13);next=t+.15}else if(m==='tone'){tone(820,t,.12,.07,'sine');next=t+.115}else if(m==='hum'){tone(330,t,.12,.035,'sine');next=t+.115}},
  eng(v){if(a)eng.gain.setTargetAtTime(v*.32,a.currentTime,.2)},boom(){hiss(2.4,2400,60,1.5)},go(){hiss(1.6,5200,300,.6)},pop(){hiss(.35,6000,900,.45)},click(){a&&tone(620,a.currentTime,.035,.08,'triangle')}}})();

// ---------- управление ----------
const inp={px:0,py:0,keys:new Set(),tx:null};
const KEYN={ArrowLeft:'l',ArrowRight:'r',ArrowUp:'u',ArrowDown:'d',KeyA:'l',KeyD:'r'};
const steer=()=>{if(S&&S.demo)return S.cmd||[0,0];const k=inp.keys;let x=(k.has('r')?1:0)-(k.has('l')?1:0),y=(k.has('u')?1:0)-(k.has('d')?1:0);const dz=v=>Math.abs(v)<.09?0:Math.sign(v)*Math.min(1,(Math.abs(v)-.09)/.62);return[x||dz(inp.px),y||dz(inp.py)]};
const act=c=>{if(!S||!S.run||S.demo)return false;const b=(def.btn||[]).find(b=>(b.k===c||b.k2===c)&&!b.off?.(S));if(!b)return false;U.hot(b);b.f(S);return true};
const onKey=e=>{if(!S||!U||!U.host.isConnected)return;const d=e.type==='keydown',t=e.target;if(/INPUT|SELECT|TEXTAREA/.test(t.tagName)&&t.type!=='range')return;
  if(!S.run){if(d&&e.code==='Space'&&U.host.contains(document.activeElement)&&document.activeElement.tagName!=='BUTTON'){e.preventDefault();U.cta?.click()}return}
  if(S.demo){if(['Space','ArrowUp','ArrowDown'].includes(e.code))e.preventDefault();return}
  if(KEYN[e.code]){d?inp.keys.add(KEYN[e.code]):inp.keys.delete(KEYN[e.code]);e.preventDefault();return}
  if(d&&e.code==='Escape'){api.reset();return}
  if(d&&!e.repeat&&act(e.code)||(def.btn||[]).some(b=>b.k===e.code||b.k2===e.code)||e.key==='Alt')e.preventDefault()};
const onMouse=e=>{if(!S||!S.run||e.button<3&&!(e.button===0&&def.lmb))return;const c='m'+e.button;if(e.button>2)e.preventDefault();if(e.type==='mousedown'&&(e.button>2||e.target===canvas))act(c)};
const bindView=v=>{
  v.addEventListener('pointermove',e=>{if(!S)return;const r=v.getBoundingClientRect();if(e.pointerType==='mouse'){inp.px=cl((e.clientX-r.left-r.width/2)/(r.width*.5),-1,1);inp.py=-cl((e.clientY-r.top-r.height/2)/(r.height*.5),-1,1)}else if(inp.tx&&e.pointerId===inp.tx.id){inp.px=cl((e.clientX-inp.tx.x)/78,-1,1);inp.py=-cl((e.clientY-inp.tx.y)/78,-1,1)}});
  v.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'&&S&&S.run&&!e.target.closest('button')){inp.tx={id:e.pointerId,x:e.clientX,y:e.clientY};v.setPointerCapture(e.pointerId)}});
  const up=e=>{if(inp.tx&&e.pointerId===inp.tx.id||e.type==='pointerleave'&&e.pointerType==='mouse'){inp.tx=null;inp.px=inp.py=0}};for(const n of['pointerup','pointercancel','pointerleave'])v.addEventListener(n,up);
  v.addEventListener('contextmenu',e=>{if(S&&S.run)e.preventDefault()});
};

// ---------- подписи над объектами и по краям экрана ----------
const tag=(id,p,txt,cls,edge=true)=>{let e=U.tags[id];if(!p){if(e)e.hidden=true;return}if(!e){e=U.tags[id]=H('div','tag');e.append(H('i'),H('b'));U.lb.append(e)}
  e.hidden=false;if(e._c!==cls){e._c=cls;e.className='tag '+cls}if(e._t!==txt){e._t=txt;e.lastChild.textContent=txt;e._w=txt.length*7.8+22}
  const v=TMP.copy(p).project(W.cam),w=U.w,h=U.h;let x=v.x,y=v.y;const back=v.z>1;if(back){x=-x;y=-y;if(y>-.2)y=-.6}const mx=1-74/w,my=1-64/h,out=back||Math.abs(x)>mx||Math.abs(y)>my;if(out){if(!edge){e.hidden=true;return}const k=Math.min(mx/Math.max(1e-3,Math.abs(x)),my/Math.max(1e-3,Math.abs(y)));if(back||k<1){x*=k;y*=k}}
  e.classList.toggle('out',out);if(out)e.firstChild.style.rotate=Math.atan2(x*w,y*h)+'rad';else e.firstChild.style.rotate='';const X=(x+1)/2*w,hw=e._w/2+8,sh=Math.round(X<hw?hw-X:X>w-hw?w-hw-X:0);if(e._s!==sh){e._s=sh;e.lastChild.style.marginLeft=sh?sh+'px':''}e.style.transform=`translate(${X.toFixed(1)}px,${((1-y)/2*h).toFixed(1)}px)`};

// ---------- круг СПО и карта сверху ----------
const fit=c=>{const d=Math.min(2,devicePixelRatio||1),w=c.clientWidth,h=c.clientHeight;if(c.width!==Math.round(w*d)||c.height!==Math.round(h*d)){c.width=Math.round(w*d);c.height=Math.round(h*d)}const g=c.getContext('2d');g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);return[g,w,h]};
const planeP=new Path2D('M0-13C1.6-9 1.7-6 1.9-3.4L10 3.2v2.2L1.9 3.6l-.3 4.6 3.4 2.6v1.8L0 11.6l-5 1v-1.8l3.400-2.600-.3-4.600L-10 5.400V3.200l8.100-6.600C-1.700-6-1.600-9 0-13z');
const icon=(g,x,y,a,s,c)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle=c;g.fill(planeP);g.restore()};
const G='#4be36b';
// Круг нарисован по файлам игры: буквы стоят по дальности от 5 до 50 км, новый обведён кружком, свой с чёрточкой сверху,
// держит: пунктир от центра и слово ЗАХВАТ, пустил: буквы мигают и слово ПУСК. Жёлтые дуги по краям мои, это подсказка, куда вести буквы.
const GR='#2dff62';
const drawRwr=(c,L,o={})=>{const[g,w,h]=fit(c),f=Math.max(13.5,Math.min(w,h)*.066),top=o.nw?6:f*1.75,R=Math.min(w/2-7,(h-top)/2-5),X=w/2,Y=top+R+1,k=Math.max(1,R/110),now=performance.now()/1000,bl=Math.floor(now*4)%2,mono='"Roboto Mono",ui-monospace,Menlo,monospace';
  g.textAlign='center';g.textBaseline='middle';g.lineCap='butt';g.setLineDash([]);
  if(o.side||o.top){g.strokeStyle='#ffd60a';g.lineWidth=6*k;for(const a of o.top?[-PI/2]:[0,PI]){g.beginPath();g.arc(X,Y,R-1,a-.19,a+.19);g.stroke()}}
  g.strokeStyle=GR;g.lineWidth=2*k;g.beginPath();g.arc(X,Y,R,0,7);g.stroke();
  g.globalAlpha=.6;g.lineWidth=1.4*k;for(let i=0;i<12;i++){const a=i*PI/6;g.beginPath();g.moveTo(X+Math.cos(a)*R,Y+Math.sin(a)*R);g.lineTo(X+Math.cos(a)*R*.92,Y+Math.sin(a)*R*.92);g.stroke()}
  g.globalAlpha=1;g.lineWidth=1.5*k;g.beginPath();g.arc(X,Y,R*.15,0,7);g.moveTo(X-R*.09,Y);g.lineTo(X+R*.09,Y);g.moveTo(X,Y-R*.09);g.lineTo(X,Y+R*.09);g.stroke();
  let word='';
  for(const e of L){const lk=e.m==='lock'||e.m==='launch',r=R*mix(.30,.79,cl((e.d*(o.k||1)-5000)/45000,0,1)),x=X+Math.sin(e.rel)*r,y=Y-Math.cos(e.rel)*r,fs=Math.max(13.5,R*(lk?.165:.15))*(o.z||1);
    if(lk)word=e.m==='launch'||word==='ПУСК'?'ПУСК':'ЗАХВАТ';const dim=e.m==='launch'&&bl&&!calm.matches;if(dim&&!o.k)continue;
    g.globalAlpha=dim?.28:e.m==='lost'?e.a??.35:e.a??1;g.fillStyle=g.strokeStyle=GR;g.font=`${lk?700:600} ${fs}px ${mono}`;
    if(lk){const u=[Math.sin(e.rel),-Math.cos(e.rel)];g.lineWidth=2*k;g.setLineDash([5*k,3.5*k]);g.beginPath();g.moveTo(X+u[0]*R*.16,Y+u[1]*R*.16);const q=Math.max(R*.17,r-fs*.8);g.lineTo(X+u[0]*q,Y+u[1]*q);g.stroke();g.setLineDash([])}
    if(e.n){g.lineWidth=1.6*k;g.beginPath();g.arc(x,y,Math.max(R*.172,fs*1.2),0,7);g.stroke()}
    if(e.f){const tw=g.measureText(e.t).width*.5;g.lineWidth=2*k;g.beginPath();g.moveTo(x-tw/2,y-fs*.78);g.lineTo(x+tw/2,y-fs*.78);g.stroke()}
    if(e.el){g.lineWidth=5*k;g.beginPath();g.arc(X,Y,R*.15,e.el>0?PI:0,e.el>0?2*PI:PI);g.stroke()}
    g.fillText(e.t,x,y+fs*.05);g.globalAlpha=1}
  if(word&&!o.nw&&(word!=='ПУСК'||!bl||calm.matches)){g.font=`700 ${f}px ${mono}`;const tw=g.measureText(word).width+f*.7;g.fillStyle=g.strokeStyle=GR;g.lineWidth=1.6;g.strokeRect(X-tw/2,2,tw,f*1.4);g.fillText(word,X,2+f*.74)}
  return{X,Y,R}};
const gnd=new Image();gnd.src='img/ground.webp';let tile=null;
const mapBg=(cx,cz,r)=>{const n=160,N=480,c=document.createElement('canvas'),q=document.createElement('canvas');c.width=c.height=N;q.width=q.height=n;const g=c.getContext('2d'),e=q.getContext('2d'),I=e.createImageData(n,n);g.fillStyle='#3c4a34';g.fillRect(0,0,N,N);
  if(gnd.complete&&gnd.naturalWidth){if(!tile){tile=document.createElement('canvas');tile.width=tile.height=512;const t=tile.getContext('2d');t.imageSmoothingQuality='high';t.drawImage(gnd,0,0,512,512)}const w=8200/(2*r)*N,ox=((cx+r)/8200%1+1)%1*w,oy=((cz+r)/8200%1+1)%1*w;g.imageSmoothingQuality='high';for(let y=-oy;y<N;y+=w)for(let x=-ox;x<N;x+=w)g.drawImage(tile,x,y,w+.6,w+.6)}
  g.fillStyle='rgba(16,24,20,.62)';g.fillRect(0,0,N,N);
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const x=cx-(i/n*2-1)*r,z=cz-(j/n*2-1)*r,h=W.height(x,z),s=cl((W.height(x+110,z+110)-h)/60,-1,1),k=(j*n+i)*4,m=cl((h-60)/360,0,1),b=1+s*.42;let v=h<0?[22,52,78,255]:m>0?[(112+m*58)*b,(98+m*46)*b,(72+m*36)*b,Math.min(1,m*2.6)*235]:s>0?[255,240,214,s*60]:[0,6,10,-s*90];I.data[k]=v[0];I.data[k+1]=v[1];I.data[k+2]=v[2];I.data[k+3]=v[3]}e.putImageData(I,0,0);g.imageSmoothingQuality='high';g.drawImage(q,0,0,N,N);return c};
const drawMap=(c,o)=>{const[g,w,h]=fit(c),s=Math.min(w,h)/2/o.r,P=p=>[w/2-(p.x-o.cx)*s,h/2-(p.z-o.cz)*s];g.save();g.beginPath();g.roundRect(0,0,w,h,14);g.clip();if(o.bg){const q=o.r*s*3.8;g.imageSmoothingQuality='high';g.drawImage(o.bg,w/2-q/2,h/2-q/2,q,q)}g.lineCap='round';
  for(const l of o.lines||[]){if(l.p.length<2)continue;g.strokeStyle=l.c;g.lineWidth=l.w||2;g.setLineDash(l.dash||[]);g.globalAlpha=l.a??1;g.beginPath();l.p.forEach((p,i)=>{const[x,y]=P(p);i?g.lineTo(x,y):g.moveTo(x,y)});g.stroke()}g.setLineDash([]);g.globalAlpha=1;
  for(const e of o.pts||[]){let[x,y]=P(e.p);x=cl(x,10,w-10);y=cl(y,12,h-12);if(e.plane)icon(g,x,y,-e.a,e.s||1.05,e.c);else{g.fillStyle=e.c;g.beginPath();g.arc(x,y,e.r||4.5,0,7);g.fill()}if(e.t){g.font='600 13px -apple-system,Inter,"Segoe UI",sans-serif';g.textBaseline='middle';const m=g.measureText(e.t).width,L=x+m+20>w;g.textAlign=L?'right':'left';g.lineWidth=3.5;g.strokeStyle='rgba(10,16,18,.85)';const o=e.plane?19:12;g.strokeText(e.t,x+(L?-o:o),y);g.fillStyle='#fff';g.fillText(e.t,x+(L?-o:o),y)}}
  o.extra?.(g,P,s,w,h);g.restore()};

// ---------- общая механика ----------
const own=o=>{S.objs.push(o);W.scene.add(o);return o};
const dirOf=(psi,gam)=>new V3(Math.sin(psi)*Math.cos(gam),Math.sin(gam),Math.cos(psi)*Math.cos(gam));
const rel=(p,q)=>wrap(p.psi-Math.atan2(q.x-p.p.x,q.z-p.p.z));
const mkPlane=(x,y,z,psi,V=285)=>{const o=own(Craft.plane(CFG.p||{id:'su_25',c:'ussr'}));S.sz=cl((o.len||16)/17,.7,2.6);V*=CFG.sp||1;return S.pl={obj:o,p:new V3(x,y,z),psi,gam:0,phi:0,u:0,w:0,V,thr:1,v:new V3(),tr:[],tt:0,trail:[]}};
const fly=(p,dt,cmd)=>{const[x,y]=cmd||steer();p.u+=(x-p.u)*Math.min(1,dt*3.4);p.w+=(y-p.w)*Math.min(1,dt*2.6);p.psi=wrap(p.psi-p.u*.215*dt);p.gam=mix(p.gam,p.w*.5,Math.min(1,dt*2.4));p.phi=mix(p.phi,p.u*1.12,Math.min(1,dt*4));const Vt=((p.thr>.5?290:185)-Math.sin(p.gam)*46)*(CFG.sp||1);for(const q of p.obj.props||[])q.rotation.x+=dt*42;p.V+=(Vt-p.V)*dt*.28;
  p.v.copy(dirOf(p.psi,p.gam)).multiplyScalar(p.V);p.p.addScaledVector(p.v,dt);const g=W.height(p.p.x,p.p.z);p.agl=p.p.y-g;if(p.agl<26){p.p.y=g+26;p.agl=26;p.gam=Math.max(p.gam,0)}if(p.p.y>7600)p.p.y=7600;
  p.obj.position.copy(p.p);p.obj.rotation.set(-p.gam,p.psi,p.phi,'YXZ');for(const f of p.obj.flames){const k=mix(f.scale.x,p.thr>.5?1+Math.random()*.12:.12,.25);f.scale.set(k,Math.max(.35,k),Math.max(.35,k));f.glow.material.opacity=k*.8}
  if((p.tt-=dt)<0){p.tt=.35;p.tr.push({x:p.p.x,z:p.p.z})}};
const mkFoe=(o,x,y,z,psi,V)=>{const e={obj:own(o),p:new V3(x,y,z),psi,gam:0,V,v:new V3(),phi:0};e.obj.position.copy(e.p);e.obj.rotation.set(0,psi,0,'YXZ');return e};
const flyFoe=(e,dt,to,rate=.12)=>{if(to){const a=wrap(Math.atan2(to.x-e.p.x,to.z-e.p.z)-e.psi),q=cl(a,-rate*dt,rate*dt);e.psi=wrap(e.psi+q);e.phi=mix(e.phi,-q/dt*4,dt*2)}e.v.copy(dirOf(e.psi,e.gam)).multiplyScalar(e.V);e.p.addScaledVector(e.v,dt);e.obj.position.copy(e.p);e.obj.rotation.set(-e.gam,e.psi,e.phi,'YXZ')};
const MSL=()=>W.rocket(3.7,.1,'#f0f0ee',[[-1.55,.28,.45],[.25,.3,.4]],{fire:6,nose:'#dcdcd6'});
const launch=(p,d,o={})=>{const m={obj:own(o.obj||MSL()),p:p.clone(),d:d.clone().normalize(),V:o.V||280,Vm:o.Vm||980,burn:o.burn||3.4,g:o.g||24,t:0,on:true,guided:true,trail:new W.Trail({n:170,w0:2.2,w1:20,life:o.life||9,gap:26}),path:[],k:o.k||5};S.trails.push(m.trail);m.obj.scale.setScalar(o.sc||2.6);const gl=m.gl=new T.Sprite(new T.SpriteMaterial({map:W.TX.glow,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false}));gl.renderOrder=7;own(gl);Snd.go();return m};
const guide=(m,dt,tp,tv,lead=.85)=>{m.t+=dt;if(m.t<m.burn)m.V+=(m.Vm-m.V)*dt*1.15;else m.V=Math.max(230,m.V-m.V*m.V*dt*4.4e-5);if(m.guided&&tp){const D=tp.distanceTo(m.p),a=TMP.copy(tp).addScaledVector(tv||m.zero||(m.zero=new V3()),lead*Math.min(9,D/Math.max(300,m.V))).sub(m.p).normalize(),an=Math.acos(cl(a.dot(m.d),-1,1)),mx=m.g*9.81/m.V*dt;if(an>1e-4)m.d.lerp(a,Math.min(1,mx/an)).normalize()}else if(!m.guided)m.d.y-=dt*.018;
  m.p.addScaledVector(m.d,m.V*dt);m.obj.position.copy(m.p);m.obj.lookAt(TMP.copy(m.p).add(m.d));for(const f of m.obj.flames||[])f.visible=m.t<m.burn+.4;{const D=W.cam.position.distanceTo(m.p),b=m.t<m.burn+.4;m.gl.position.copy(m.p);m.gl.scale.setScalar(Math.max(b?16:5,D*(b?.022:.007)));m.gl.visible=m.obj.visible}m.trail.add(m.p);if(!m.path.length||Math.hypot(m.path[m.path.length-1].x-m.p.x,m.path[m.path.length-1].z-m.p.z)>120)m.path.push({x:m.p.x,z:m.p.z})};
const boom=(p,k)=>{fx.boom(p.clone(),k);Snd.boom();S.shake=1};
const see=(a,b)=>{for(let i=1;i<26;i++){const t=i/26,x=mix(a.x,b.x,t),z=mix(a.z,b.z,t);if(W.height(x,z)>mix(a.y,b.y,t))return false}return true};
const chase=(S,dt,o={})=>{const p=S.pl,c=W.cam;let az=p.psi,el=p.gam*.55,D=(o.D||33)*S.sz,h=(o.h||8.5)*S.sz;const m=S.ms&&S.ms.on?S.ms:null,md=S.cam==='auto'?(m&&m.D<(o.near||3600)&&!m.gone?'ms':'back'):S.cam;
  if(!S.run&&!S.over){az=p.psi+2.5+(calm.matches?0:S.it*.11);el=-.02;D=30*S.sz;h=4*S.sz}
  if(md==='top'){const q=S.mid||p.p,r=S.top||13500;c.up.set(0,0,1);c.position.lerp(TMP.set(q.x,r,q.z-1),1-Math.exp(-dt*4));c.fov=52;c.updateProjectionMatrix();c.lookAt(c.position.x,0,c.position.z+.5);S.sc=28;return}
  S.sc=1;c.up.set(0,1,0);if(md==='ms'&&m){const x=m.p.x-p.p.x,z=m.p.z-p.p.z;az=Math.atan2(x,z);el=cl(Math.atan2(m.p.y-p.p.y,Math.hypot(x,z)),-.35,.5);D=30;h=5.5}
  if(S.caz==null){S.caz=az;S.cel=el}const k=1-Math.exp(-dt*(md==='ms'?2.6:3.6));S.caz=wrap(S.caz+wrap(az-S.caz)*k);S.cel=mix(S.cel,el,k);S.cD=mix(S.cD||D,D,k);
  const d=dirOf(S.caz,S.cel);c.position.copy(p.p).addScaledVector(d,-S.cD);c.position.y+=h;const g=W.height(c.position.x,c.position.z)+5;if(c.position.y<g)c.position.y=g;if(S.shake>0){S.shake-=dt*1.4;const q=Math.max(0,S.shake)*1.6;c.position.x+=(Math.random()-.5)*q;c.position.y+=(Math.random()-.5)*q}
  const f=S.run?58+cl((p.V-230)/60,0,1)*5:44;if(Math.abs(c.fov-f)>.05){c.fov=mix(c.fov,f,k);c.updateProjectionMatrix()}const up=S.run||S.over&&S.over.ok?h*.55:h*.55+D*.21;c.lookAt(TMP.copy(p.p).addScaledVector(d,S.run?46:2).add({x:0,y:up,z:0}))};
const end=(ok,title,text,x)=>{if(S.over)return;S.over={ok,title,text,x};S.tsT=.25;S.endT=ok?1.1:1.5};
const rwrSound=L=>{const o={launch:3,lock:2,ping:1};let b='';for(const e of L)if((o[e.m]||0)>(o[b]||0))b=e.m;if(S.run&&!S.over)Snd.rwr(b)};
const flares=(S,ch)=>{if(CFG.p&&CFG.p.x&&!CFG.p.x.cm&&S.nocm)return;if(S.cd>0)return;S.cd=.35;const p=S.pl,v=p.v.clone().multiplyScalar(.55),d=dirOf(p.psi,p.gam),r=new V3(-Math.cos(p.psi),0,Math.sin(p.psi)),b=p.p.clone().addScaledVector(d,-9);if(!ch){for(const s of[-1,1])fx.flare(b.clone(),v.clone().addScaledVector(r,s*26).add({x:0,y:-14,z:0}));S.fl=S.t;S.nf=(S.nf||0)+1}fx.chaff(b,p.v);S.ch=S.t;S.nc=(S.nc||0)+1;Snd.pop()};
const BL={k:'m3',k2:'KeyQ',cap:'Мышь 4',t:'Ловушки',f:S=>flares(S)},BG={k:'KeyS',k2:'KeyW',cap:'S / W',t:'Газ',f:S=>{S.pl.thr=S.pl.thr>.5?0:1},st:S=>S.pl.thr>.5?'полный':'убран'};
const beam=()=>{const g=new T.CylinderGeometry(9,2,1,40,1,true);g.rotateX(PI/2);const m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{o:{value:0}},vertexShader:'varying vec3 n,v;varying float k;void main(){k=position.z+.5;vec4 q=modelViewMatrix*vec4(position,1.);v=normalize(-q.xyz);n=normalize(mat3(modelViewMatrix[0].xyz,modelViewMatrix[1].xyz,normalize(modelViewMatrix[2].xyz))*vec3(normal.xy,0.));gl_Position=projectionMatrix*q;}',fragmentShader:'uniform float o;varying vec3 n,v;varying float k;void main(){float f=pow(abs(dot(normalize(n),normalize(v))),1.6);gl_FragColor=vec4(1.,.27,.2,o*f*mix(1.,.35,smoothstep(.985,1.,k)));}'}));m.renderOrder=6;m.frustumCulled=false;return own(m)};
const setBeam=(b,a,c,o)=>{b.visible=o>.01;b.material.uniforms.o.value=o*2.6;b.position.copy(a).add(c).multiplyScalar(.5);b.lookAt(c);const d=a.distanceTo(c);b.scale.set(1,1,Math.max(1,d));};

const SIMS={};
// ================= оболочка: экран, кнопки, карточки =================
const IC={snd:'<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.500L12 19V5L7.500 9.500zM15 8.500a5 5 0 0 1 0 7M17.600 6a8.500 8.500 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>',mut:'<svg viewBox="0 0 24 24"><path d="M4 9.500v5h3.500L12 19V5L7.500 9.500zM16 9.500l5 5m0-5l-5 5" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>',re:'<svg viewBox="0 0 24 24"><path d="M19 12a7 7 0 1 1-2.200-5.100M19 4v4h-4" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'};
const cap=t=>t.split(' / ').map(x=>`<kbd>${x}</kbd>`).join('');
const store=()=>{try{return JSON.parse(localStorage.poligon||'{}')}catch{return{}}};
const mark=k=>{const d=store();if(d[k])return;d[k]=1;try{localStorage.poligon=JSON.stringify(d)}catch{}dispatchEvent(new CustomEvent('simdone',{detail:k}))};
const build=host=>{
  const id=host.dataset.sim,d=SIMS[id],u={host,id,tags:{},mode:host.dataset.mode||(d.modes?d.modes[0][0]:'')};host.innerHTML='';host.classList.add('sim');
  const v=u.v=H('div','sv'),bar=H('div','tl'),sp=u.sp=H('div','sp');v.tabIndex=-1;
  u.lb=H('div','lb');u.st=H('div','st');u.hn=H('div','hn');u.hd=H('div','hd');u.bt=H('div','bt');u.cd=H('div','cd');u.ar=H('div','ar');u.bg=H('div','bg');u.ld=H('div','ld','<i></i><span>Готовлю полигон</span>');
  u.xr=H('div','xr');u.dm=H('button','dmb','<i></i>Показ. <b>Взять управление</b>');u.dm.type='button';u.dm.onclick=()=>api.go();v.append(u.xr,u.dm);v.append(u.lb,u.ar,u.hd,u.bg,u.st,u.hn,u.bt,bar,u.cd,u.ld);
  if(d.cams){const c=H('div','sgm sm');c.setAttribute('role','group');c.setAttribute('aria-label','Камера');for(const[k,t]of[['auto','Сзади'],['ms','На ракету'],['top','Сверху']]){const b=H('button','',t);b.type='button';b.onclick=()=>{if(S)S.cam=k;u.cam=k;[...c.children].forEach(x=>x.setAttribute('aria-pressed',x===b))};b.setAttribute('aria-pressed',k==='auto');c.append(b)}bar.append(c)}
  const sn=H('button','rb',IC.snd);sn.type='button';sn.setAttribute('aria-label','Звук');sn.onclick=()=>{sn.innerHTML=Snd.toggle()?IC.snd:IC.mut};const re=H('button','rb',IC.re);re.type='button';re.setAttribute('aria-label','Начать заново');re.onclick=()=>api.reset();bar.append(sn,re);u.sn=sn;
  for(const b of d.btn||[]){const e=H('button','ab',`${cap(b.cap)}<span>${b.t}</span>`);e.type='button';e.addEventListener('pointerdown',x=>{x.preventDefault();x.stopPropagation();if(S&&S.run&&!b.off?.(S)){u.hot(b);b.f(S)}});e.addEventListener('click',x=>{if(x.detail===0&&S&&S.run&&!b.off?.(S)){u.hot(b);b.f(S)}});b.el=null;u.bt.append(e);(u.bs=u.bs||[]).push([b,e])}
  u.hot=b=>{const e=(u.bs||[]).find(x=>x[0]===b)?.[1];if(e){e.classList.remove('hot');void e.offsetWidth;e.classList.add('hot')}};
  u.state=(t,c,q)=>{if(u._s!==t+c){u._s=t+c;u.st.className='st '+c;u.st.innerHTML=`<i></i>${t}`}};
  u.hint=(t,a)=>{if(u._h!==t+a){u._h=t+a;for(const[b,e]of u.bs||[])e.classList.toggle('nx',b.cap.split(' / ').some(c=>t.includes('['+c+']')));u.hn.className='hn'+(a==='ok'?' ok':'');u.hn.innerHTML=t.replace(/\[([^\]]+)\]/g,'<kbd>$1</kbd>');u.ar.className='ar '+(['l','r','u','d'].includes(a)?a+' on':'')}};
  u.big=(n,t,c)=>{const k=n+t+c;if(u._b!==k){u._b=k;u.bg.className='bg on '+(c||'');u.bg.innerHTML=`<b>${n}</b><span>${t}</span>`}};
  u.map=o=>{if(u.mp)drawMap(u.mp,{cx:S.map[0],cz:S.map[1],r:S.map[2],bg:S.follow?null:S.bgm||(S.bgm=mapBg(S.map[0],S.map[1],S.map[2]*1.9)),...o})};
  if(d.side)d.side(u);else if(d.side!==false){const f=(t,c)=>{const g=H('figure');const k=H('canvas',c);k.setAttribute('role','img');k.setAttribute('aria-label',t);g.append(k,H('figcaption','',t));sp.append(g);return k};u.rw=f('СПО: ты в центре','rw');u.mp=f('Вид сверху','mp')}
  const box=H('div','sb');box.append(v);if(d.side!==false)box.append(sp);host.append(box);
  if(d.modes){const c=H('div','sgm md');if(d.modes.length<2||d.fixed)c.hidden=true;c.setAttribute('role','group');c.setAttribute('aria-label','Что тренируем');for(const[k,t]of d.modes){const b=H('button','',t);b.type='button';b.dataset.k=k;b.onclick=()=>api.mode(k);b.setAttribute('aria-pressed',k===u.mode);c.append(b)}host.append(c);u.md=c}
  d.ui?.(u);bindView(v);return u;
};
const line=t=>String(t).replace(/\[([^\]]+)\]/g,'<kbd>$1</kbd>');
const card=(cls,h)=>{const u=U;u.cd.className='cd on '+cls;u.cd.innerHTML='<div>'+h+'</div>';u.cta=u.cd.querySelector('.cta');for(const[q,f]of[['.go',()=>api.go()],['.demo',()=>api.demo()],['.xra',()=>api.xray()],['.out',()=>api.onExit?.()]]){const b=u.cd.querySelector(q);if(b)b.onclick=f}};
const two=(a,b)=>`<div class="cdb"><button type="button" class="cta ${a[0]}">${a[1]}</button>${b?`<button type="button" class="alt ${b[0]}">${b[1]}</button>`:''}</div>`;
const intro=()=>{const I=def.intro,q=typeof I==='function'?I(U.mode,CFG):I[U.mode]||I[''],tch=matchMedia('(pointer:coarse)').matches;card('in',`<h3>${line(q[0])}</h3><p>${line(q[1])}</p>${two(['demo','Показать'],['go','Попробовать самому'])}<small>${def.how?def.how(tch):tch?'Веди пальцем по экрану, самолёт поворачивает за ним.':'Веди мышкой, самолёт поворачивает за ней. Можно стрелками.'}</small>`)};
const outro=()=>{const o=S.over,u=U;if(S.demo){card('ok',`<h3>${o.title}</h3><p>${line(o.text)}</p>${two(['go','Теперь ты'],['demo','Показать ещё раз'])}`);return}if(o.ok)mark(u.id+(u.mode?'-'+u.mode:''));card(o.ok?'ok':'bad',`<h3>${o.title}</h3><p>${line(o.text)}</p>${two(['go','Ещё раз'],o.ok?(o.x?['xra','Рентген ещё раз']:null):['demo','Показать, как надо'])}`)};
const fresh=(run,demo)=>{XRay.stop();U.xr.className='xr';U.xr.innerHTML='';U.host.classList.toggle('demo',!!demo);for(const t of S?.trails||[])t.kill();for(const o of S?.objs||[])W.scene.remove(o);fx.clear();inp.keys.clear();for(const k in U.tags)U.tags[k].hidden=true;
  S={run,demo:!!demo,A:CFG.a||{},P:CFG.p||{},def,mode:U.mode,t:0,it:0,ts:1,tsT:1,objs:[],trails:[],over:null,cam:U.cam||'auto',cd:0,map:[0,0,9000]};U._s=U._h=U._b=null;U.bg.className='bg';canvas.style.filter='';W.cam.up.set(0,1,0);W.cam.near=1.5;def.make(S);U.host.classList.toggle('run',run);U.host.classList.remove('xon')};
// показ: самолёт ведёт программа, кнопки сами загораются
const press=c=>{const b=(def.btn||[]).find(b=>(b.k===c||b.k2===c)&&!b.off?.(S));if(!b||S.t-(S.pt0||-9)<(b.fast?.12:.75))return false;S.pt0=S.t;U.hot(b);b.f(S);return true};
const drive=dt=>{S.cmd=(def.ai&&def.ai(S,press,dt))||[0,0];S.cmd=[cl(S.cmd[0],-1,1),cl(S.cmd[1],-1,1)]};
// рентген
const startX=(o,t)=>{for(const k in U.tags)U.tags[k].hidden=true;U.bg.className='bg';S.x=t||-1;const a=o.a||S.A;XRay.start(a,o.spot||'roof',{loop:o.loop});U.host.classList.add('xon');U.xr.className='xr on';U._x='';};
const xhud=()=>{const x=XRay.S;if(!x)return;const L=x.M.parts.filter(m=>m.userData.st).sort((a,b)=>a.userData.t0-b.userData.t0),k=L.map(m=>m.userData.id+m.userData.st).join();if(U._x===k+x.spot)return;U._x=k+x.spot;U.xr.innerHTML=`<div class="xrl">${L.map(m=>`<p class="s${m.userData.st}">${m.userData.n}<i>${m.userData.st===2?(m.userData.crew?'выбыл':m.userData.ammo?'взрыв':'уничтожен'):(m.userData.crew?'ранен':'повреждён')}</i></p>`).join('')}</div><p class="xrt">${x.h.txt}</p>`};
let slow=0,frames=0;
const size=()=>{const w=U.v.clientWidth,h=U.v.clientHeight;if(!w||U.w===w&&U.h===h&&U.pr===api.pr)return;U.w=w;U.h=h;U.pr=api.pr;W.R.setPixelRatio(Math.min(devicePixelRatio||1,2)*api.pr);W.R.setSize(w,h,false);W.cam.aspect=w/h;W.cam.updateProjectionMatrix()};
const paint=dt=>{
  if(S.x){XRay.step(dt*(S.xd?1:1));XRay.camera(U.w/U.h);xhud();W.R.render(XRay.scene,XRay.cam);if(S.x>0&&(S.x-=dt)<=0){S.x=-1;outro()}return}
  S.it+=dt;S.ts=mix(S.ts,S.tsT,1-Math.exp(-dt*4));const d=dt*(S.run?S.ts:1);
  if(S.run){const n=Math.max(1,Math.ceil(d/.02));for(let i=0;i<n;i++){S.t+=d/n;S.cd-=d/n;if(S.demo)drive(d/n);def.step(S,d/n)}}else if(def.idle)def.idle(S,dt);else if(S.pl&&!(S.over&&!S.over.ok))fly(S.pl,dt,S.over?[0,.1]:[.2,0]);
  for(const o of S.trails)o.step(d,null);fx.step(d);(def.cam||chase)(S,dt);W.cam.updateMatrixWorld();
  if(S.run){def.hud(S);if(U.rw&&!api.dry&&U.rw.clientWidth)drawRwr(U.rw,S.L=def.rw(S),{k:1.9,side:U.id==='notch'||U.id==='dodge'&&S.mode==='sarh',top:U.id==='arm'});if(def.rw)rwrSound(def.rw(S));Snd.eng(S.pl&&S.pl.obj.visible?S.pl.thr>.5?1:.45:0);for(const[b,e]of U.bs||[]){if(b.st){const q=b.st(S);if(e._q!==q){e._q=q;e.dataset.s=q}}if(b.off){const q=!!b.off(S);if(e._o!==q){e._o=q;e.classList.toggle('off',q)}}}}
  else{Snd.eng(0);if(U.rw){drawRwr(U.rw,S.over?S.L||[]:[{t:def.who||(S.mode==='sam'?'S1':S.mode==='arh'?'MSL':'F16'),rel:.6,d:26000,m:'ping',n:performance.now()%9000<3000&&!calm.matches}].filter(()=>S.mode!=='ir'),{});if(!S.over)U.map({pts:[{p:S.pl?S.pl.p:{x:0,z:0},c:'#fff',plane:1,a:S.pl?S.pl.psi:0,s:1.3}]})}def.idleHud?.(S)}
  if(S.over&&S.run){S.endT-=dt;if(S.endT<=0){S.run=false;U.host.classList.remove('run');if(S.over.x&&S.over.ok){startX(S.over.x,5.6)}else outro()}}
  if(!api.dry)W.R.render(W.scene,W.cam)};
const frame=t=>{raf=requestAnimationFrame(frame);const real=(t-last)/1000,dt=cl(real,0,.05);last=t;if(!seen||!S||document.hidden||api.hold)return;
  size();if(api.auto&&real<.5){slow=slow*.95+real*.05;if(++frames>50&&slow>.034&&api.pr>.5){api.pr*=.8;frames=0;slow=.02}}paint(dt)};
let ready=null;
const js=u=>new Promise((a,b)=>{const e=document.createElement('script');e.src=u;e.onload=a;e.onerror=()=>b(new Error(u));document.head.append(e)});
const load=()=>ready||(ready=(async()=>{for(const[k,f]of[['THREE','three.min'],['World','world'],['Craft','craft'],['XRay','xray']])if(!window[k])await js('js/'+f+'.js');await new Promise(r=>setTimeout(r,40));canvas=H('canvas','gl');canvas.setAttribute('aria-hidden','true');W=World.init(canvas,'');T=THREE;V3=T.Vector3;({cl,mix,sm}=W);TMP=new V3();fx=new W.FX();XRay.boom=()=>Snd.boom();addEventListener('keydown',onKey);addEventListener('keyup',onKey);for(const n of['mousedown','mouseup','auxclick'])addEventListener(n,onMouse,{capture:true});addEventListener('blur',()=>inp.keys.clear());canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();seen=false});await Promise.race([World.ground,new Promise(r=>setTimeout(r,6000))])})());
const io=new IntersectionObserver(l=>{for(const e of l)if(U&&e.target===U.v)seen=e.isIntersecting},{rootMargin:'120px'});
const units=new Map();let want=null;
const unit=host=>{let u=units.get(host);if(!u){u=build(host);units.set(host,u);u.v.classList.add('wait')}return u};
const near=new IntersectionObserver(l=>{for(const e of l)if(e.isIntersecting){near.unobserve(e.target);if(e.target.offsetParent)api.mount(e.target)}},{rootMargin:'500px'});
const api={
  pr:1,auto:true,
  prep(host){const u=unit(host),m=host.dataset.mode;if(m&&SIMS[u.id].modes){u.mode=m;delete host.dataset.mode;[...u.md.children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===m))}near.unobserve(host);near.observe(host)},
  async mount(host){want=host;const u=unit(host);
    try{await load()}catch(e){u.v.classList.add('nogl');u.ld.innerHTML='<span>3D здесь не запустилось. Открой страницу в Chrome или Edge на компьютере.</span>';return}
    if(want!==host)return;if(U&&U!==u){io.unobserve(U.v);U.host.classList.remove('run');if(U.host.isConnected)U.v.classList.add('wait')}U=u;def=SIMS[u.id];CFG=u.cfg||CFG;u.w=0;u.v.prepend(canvas);u.v.classList.remove('wait');io.observe(u.v);seen=true;fresh(false);if(u.auto){u.auto=0;api[u.start||'demo']()}else intro();if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}},
  stop(){want=null;seen=false;Snd.eng(0);if(U){U.host.classList.remove('run');if(S)S.run=false}},
  go(demo){Snd.start();U.cd.className='cd';fresh(true,demo===true);U.v.classList.remove('fl');void U.v.offsetWidth;U.v.classList.add('fl');U.v.focus({preventScroll:true});const r=U.v.getBoundingClientRect();const dg=U.v.closest('dialog');if(r.top<60||r.bottom>innerHeight)(dg||window).scrollTo({top:(dg?dg.scrollTop:scrollY)+r.top-Math.max(76,(innerHeight-r.height)/2),behavior:calm.matches?'auto':'smooth'})},
  demo(){api.go(true)},reset(){fresh(false);intro()},
  xray(o){U.cd.className='cd';for(const k in U.tags)U.tags[k].hidden=true;startX(o||S.over?.x||{},0);S.xd=1;const b=H('button','xrb','Закрыть рентген');b.type='button';b.onclick=()=>{b.remove();S.x=0;XRay.stop();U.xr.className='xr';U.host.classList.remove('xon');outro()};U.v.append(b)},
  // только рентген: выбрал оружие и место, смотришь по кругу
  look(o){if(!U||!S)return;o=o||{};CFG={...CFG,...o};U.cd.className='cd';fresh(false);S.A=CFG.a||{};startX({a:CFG.a,spot:CFG.spot||'roof',loop:1},0);S.xd=1},
  // открыть полигон в блоке: id тренажёра, самолёт, подвес, сразу показ или своими руками
  open(host,o){host.dataset.sim=o.id;if(o.mode)host.dataset.mode=o.mode;else delete host.dataset.mode;CFG={p:o.p,a:o.a,sp:o.sp||1,spot:o.spot};const u=build(host);units.set(host,u);u.cfg=CFG;u.v.classList.add('wait');u.auto=o.start?1:0;u.start=o.start;return api.mount(host)},
  close(){api.stop();canvas?.remove();U=null;S=null},get cfg(){return CFG},
  mode(k){U.mode=k;U.md&&[...U.md.children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));fresh(false);intro()},
  store,
  skip(sec,ai){const dt=.02;inp.sk=1;for(let i=0;i<sec/dt&&!S.over;i++){const c=ai?ai(S,b=>act(b))||[0,0]:[0,0];inp.px=c[0]*.71;inp.py=c[1]*.71;S.t+=dt;S.cd-=dt;def.step(S,dt);for(const o of S.trails)o.step(dt,null);fx.step(dt);if(i%4===0)(def.cam||chase)(S,dt*4)}inp.sk=0;return S.t},
  pause(v){api.hold=v},
  // один кадр по команде: так снимаются ролики для карточек
  shot(dt,dry){api.dry=!!dry;size();paint(dt);return{t:S.t,over:!!S.over,x:!!S.x}},
  // прогон без картинки: для проверки правил. ai(S) возвращает [вправо, вверх] и может жать кнопки
  test(k,ai,max=60){if(k!=null)U.mode=k;fresh(true,!ai);const dt=.02;let n=0;while(!S.over&&n++<max/dt){S.ts=1;if(ai){const c=ai(S,b=>act(b))||[0,0];inp.keys.clear();inp.px=c[0]*.71;inp.py=c[1]*.71}else drive(dt);S.t+=dt;S.cd-=dt;def.step(S,dt)}const o=S.over;inp.px=inp.py=0;return{ok:o&&o.ok,title:o&&o.title,text:o&&o.text,t:+S.t.toFixed(1),q:S.q}},
};
// для второго файла с остальными тренажёрами
const kit={SIMS,Snd,drawRwr,planeP,km,wrap,H,inp,steer,fit,icon,drawMap,mapBg,own,dirOf,rel,mkPlane,fly,mkFoe,flyFoe,launch,guide,boom,see,chase,end,tag,beam,setBeam,MSL,flares,BL,BG,cap,line,get CFG(){return CFG},get W(){return W},get U(){return U},get S(){return S},get fx(){return fx},get canvas(){return canvas},get T(){return THREE}};
return Object.assign(api,{kit});
})();
