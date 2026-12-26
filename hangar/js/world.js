// Трёхмерный мир для тренажёров: земля, небо, самолёт, ракеты, техника, дым. Нужен THREE.
window.World=(()=>{
const T=THREE,V3=T.Vector3,PI=Math.PI;
const cl=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};

// ---------- рельеф: одна формула и для картинки, и для расчёта «видно ли за холмом» ----------
const hs=(x,y)=>{let h=Math.imul(x,374761393)+Math.imul(y,668265263)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
const noise=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return(hs(i,j)*(1-a)+hs(i+1,j)*a)*(1-b)+(hs(i,j+1)*(1-a)+hs(i+1,j+1)*a)*b};
const fbm=(x,y,o)=>{let s=0,a=.5,n=0;for(let i=0;i<o;i++){s+=a*noise(x,y);n+=a;x=x*2.03+17.1;y=y*2.03+9.2;a*=.5}return s/n};
const HILL=[[-2600,3200],[2600,4200],560,760]; // хребет, за которым прячемся от зенитки: два конца, высота, ширина
const hillD=(x,z)=>{const[[ax,az],[bx,bz]]=HILL,dx=bx-ax,dz=bz-az,t=cl(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz),0,1);return Math.hypot(x-ax-dx*t,z-az-dz*t)};
const height=(x,z)=>{
  let h=30+70*fbm(x/3400,z/3400,3);
  const m=Math.max(sm(17000,28000,Math.abs(z)),sm(15000,26000,x));
  if(m>0){const r=1-Math.abs(2*fbm(x/5200+4,z/5200+8,5)-1);h+=m*(120+2300*r*r*r)}
  const d=hillD(x,z);if(d<2600)h+=HILL[2]*Math.exp(-((d/HILL[3])**2))*(.8+.45*fbm(x/700,z/700,3));
  const s=sm(11500,14500,-x+3800*(fbm(z/5200,x/9000,3)-.5));return s>0?mix(h,-70,s):h;
};

// ---------- холст, свет, небо ----------
let R,scene,cam,ground,sea,skyM,env,cloud;
const SUN=new V3(-.62,.24,.72).normalize();
// предзакатный свет: как на стоянках сайта
const DAY={hor:new T.Color('#f0a262'),mid:new T.Color('#7f8aa0'),zen:new T.Color('#1b2e50'),fog:new T.Color('#b98b70'),sun:new T.Color('#ffbd74')};
const skyShader=()=>new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{uSun:{value:SUN},uH:{value:DAY.hor},uM:{value:DAY.mid},uZ:{value:DAY.zen},uS:{value:DAY.sun},uC:{value:1}},
vertexShader:'varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:`varying vec3 vD;uniform vec3 uSun,uH,uM,uZ,uS;uniform float uC;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+vec2(13.7,7.1);a*=.5;}return s;}
void main(){vec3 d=normalize(vD);float y=max(d.y,0.),k=max(dot(d,uSun),0.);
vec3 c=mix(uH,uM,smoothstep(0.,.26,y));c=mix(c,uZ,smoothstep(.12,.75,y));c+=uS*(.30*pow(k,6.)+.5*pow(k,60.));
if(uC>0.&&d.y>.012){vec2 p=d.xz/(d.y+.16)*1.25+3.;float a=f(p),b=f(p+uSun.xz*.22);float m=smoothstep(.47,.74,a)*smoothstep(.012,.12,d.y);vec3 lit=mix(vec3(.62,.62,.70),vec3(1.05,.97,.88),clamp((a-b)*4.+.62,0.,1.));c=mix(c,lit,m*.86);}
c+=vec3(1.6,1.35,1.)*smoothstep(.9994,.9998,k)*3.;gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`});
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
const TX={};
const init=(canvas,base)=>{
  R=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
  R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.95;R.setClearColor(DAY.fog);
  scene=new T.Scene();scene.fog=new T.Fog(DAY.fog,3500,34000);
  cam=new T.PerspectiveCamera(58,16/9,1.5,70000);
  scene.add(new T.HemisphereLight('#b3c4e0','#6e5844',.92));const sun=new T.DirectionalLight('#ffc583',3.7);sun.position.copy(SUN);scene.add(sun);
  const dome=new T.Mesh(new T.SphereGeometry(52000,48,24),skyM=skyShader());dome.onBeforeRender=()=>{dome.position.copy(cam.position);dome.updateMatrixWorld()};dome.renderOrder=-10;dome.frustumCulled=false;scene.add(dome);World.dome=dome;
  { const s=new T.Scene(),m=skyShader();m.uniforms.uC.value=0;s.add(new T.Mesh(new T.SphereGeometry(50,24,16),m));const f=new T.Mesh(new T.CircleGeometry(49,24),new T.MeshBasicMaterial({color:'#8d8468'}));f.rotation.x=-PI/2;f.position.y=-2;s.add(f);const p=new T.PMREMGenerator(R);env=p.fromScene(s,.02).texture;scene.environment=env;p.dispose()}
  TX.puff=tex(256,256,(g,w)=>{for(let i=0;i<46;i++){const a=i*2.399,r=Math.sqrt(i/46)*70,x=w/2+Math.cos(a)*r,y=w/2+Math.sin(a)*r*.62+8,q=34+hs(i,7)*34,l=g.createRadialGradient(x,y,0,x,y,q);l.addColorStop(0,'rgba(255,255,255,.17)');l.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=l;g.fillRect(0,0,w,w)}});
  TX.spark=tex(32,32,(g,w)=>{const l=g.createRadialGradient(16,16,0,16,16,16);l.addColorStop(0,'rgba(255,255,255,1)');l.addColorStop(.4,'rgba(225,240,255,.8)');l.addColorStop(1,'rgba(200,225,255,0)');g.fillStyle=l;g.fillRect(0,0,w,w)});
  TX.glow=tex(128,128,(g,w)=>{const l=g.createRadialGradient(64,64,0,64,64,64);l.addColorStop(0,'rgba(255,255,255,1)');l.addColorStop(.18,'rgba(255,240,205,.85)');l.addColorStop(.45,'rgba(255,170,80,.28)');l.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=l;g.fillRect(0,0,w,w)});
  land(base);clouds();return World;
};
const land=base=>{
  const n=innerWidth<700?220:300,S=68000,g=new T.PlaneGeometry(S,S,n,n);g.rotateX(-PI/2);const p=g.attributes.position,rk=new Float32Array(p.count);
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),h=height(x,z);p.setY(i,h);rk[i]=cl(sm(300,1100,h)+sm(26,-20,h)*.9,0,1)}
  g.setAttribute('rk',new T.BufferAttribute(rk,1));g.computeVertexNormals();
  let ok;World.ground=new Promise(r=>ok=r);const t=new T.TextureLoader().load(base+'img/ground.webp',()=>{World.dirty=true;ok()},undefined,ok);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());
  const m=new T.MeshStandardMaterial({map:t,roughness:1,envMapIntensity:.35});
  m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float rk;varying float vRk;varying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRk=rk;vW=position;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vRk;varying vec3 vW;').replace('#include <map_fragment>',`vec2 q=vW.xz/3600.;vec3 g1=texture2D(map,q).rgb,g2=texture2D(map,q.yx*.231+.37).rgb;float d=smoothstep(3000.,15000.,-vViewPosition.z*-1.);
vec3 gr=mix(g1,g2,.22+.33*d);float l=dot(g2,vec3(.33));vec3 rock=mix(vec3(.20,.155,.11),vec3(.42,.34,.25),clamp(l*3.2,0.,1.));diffuseColor.rgb*=mix(gr,rock,vRk);`)};
  ground=new T.Mesh(g,m);ground.receiveShadow=false;scene.add(ground);World.ground=ground;
  sea=new T.Mesh(new T.PlaneGeometry(40000,70000),new T.MeshStandardMaterial({color:'#2f6480',roughness:.24,metalness:.1,envMapIntensity:1.1}));sea.rotation.x=-PI/2;sea.position.set(-30000,0,0);scene.add(sea);
  // деревья и дома: только там, где летаем низко
  const N=innerWidth<700?2600:5200,tr=new T.InstancedMesh(new T.ConeGeometry(4.2,13,5),new T.MeshStandardMaterial({color:'#ffffff',roughness:1,envMapIntensity:.3}),N),hN=260,ho=new T.InstancedMesh(new T.BoxGeometry(11,7,8),new T.MeshStandardMaterial({color:'#e7dcc8',roughness:.9}),hN),ro=new T.InstancedMesh(new T.ConeGeometry(8.6,5,4,1),new T.MeshStandardMaterial({color:'#9a4b36',roughness:.9}),hN);
  const M=new T.Matrix4(),q=new T.Quaternion(),s=new V3(),v=new V3(),c=new T.Color();let k=0,i=0;
  while(k<N&&i<N*9){i++;const x=(hs(i,11)-.5)*17000,z=(hs(i,23)-.5)*22000;if(noise(x/420+50,z/420)<.60)continue;const y=height(x,z);if(y<18)continue;const e=.7+hs(i,31)*.9;M.compose(v.set(x,y+5.4*e,z),q.identity(),s.set(e,e*(.8+hs(i,5)*.5),e));tr.setMatrixAt(k,M);tr.setColorAt(k++,c.setHSL(.24+hs(i,9)*.05,.32,.13+hs(i,2)*.09))}
  tr.count=k;for(k=0,i=0;k<hN&&i<9000;i++){const a=hs(i>>5,77)*9000-4500,b=hs(i>>5,78)*14000-7000,x=a+(hs(i,1)-.5)*420,z=b+(hs(i,3)-.5)*420,y=height(x,z);if(y<20||hillD(x,z)<1200)continue;q.setFromAxisAngle(v.set(0,1,0),hs(i>>5,5)*3);M.compose(v.set(x,y+3,z),q,s.set(1,1,1));ho.setMatrixAt(k,M);q.multiply(new T.Quaternion().setFromAxisAngle(new V3(0,1,0),PI/4));M.compose(v.set(x,y+8.6,z),q,s.set(1,1,.78));ro.setMatrixAt(k++,M)}
  ho.count=ro.count=k;for(const o of[tr,ho,ro]){o.frustumCulled=false;scene.add(o)}World.props=[tr,ho,ro];
};
const clouds=()=>{
  const n=innerWidth<700?90:170,b=new T.PlaneGeometry(1,1),g=new T.InstancedBufferGeometry();g.index=b.index;g.attributes.position=b.attributes.position;g.attributes.uv=b.attributes.uv;
  const a=new Float32Array(n*4),h=new Float32Array(n);for(let i=0;i<n;i++){const c=i/8|0,x=(hs(c,41)-.5)*30000,z=(hs(c,43)-.5)*36000,y=3300+hs(c,47)*1500,s=900+hs(i,3)*1300;a.set([x+(hs(i,5)-.5)*2600,y+(hs(i,6)-.35)*420,z+(hs(i,8)-.5)*1900,s],i*4);h[i]=hs(i,6)}
  g.setAttribute('a',new T.InstancedBufferAttribute(a,4));g.setAttribute('h',new T.InstancedBufferAttribute(h,1));g.instanceCount=n;
  cloud=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:TX.puff},uF:{value:DAY.fog}},vertexShader:'attribute vec4 a;attribute float h;varying vec2 u;varying float d,k;void main(){u=uv;k=h;vec4 m=modelViewMatrix*vec4(a.xyz,1.);m.xy+=position.xy*vec2(a.w,a.w*.62);d=-m.z;gl_Position=projectionMatrix*m;}',fragmentShader:'uniform sampler2D t;uniform vec3 uF;varying vec2 u;varying float d,k;void main(){float a=texture2D(t,u).a*smoothstep(150.,1400.,d)*(1.-smoothstep(15000.,24000.,d))*.8;vec3 c=mix(vec3(.60,.60,.68),vec3(1.05,.98,.9),clamp(u.y*.9+k*.35,0.,1.));gl_FragColor=vec4(mix(c,uF,smoothstep(5000.,22000.,d)),a);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'}));
  cloud.frustumCulled=false;cloud.renderOrder=3;scene.add(cloud);World.cloud=cloud;
};

// ---------- сборка моделей из кусков: всё сливается в одну сетку с цветами ----------
const kit=()=>{const P=[],N=[],C=[],Q=[],c=new T.Color();return{pt:0,
  add(g,col,m){if(!g.attributes.normal)g.computeVertexNormals();g=g.index?g.toNonIndexed():g.clone();if(m)g.applyMatrix4(m);const p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);P.push(x,y,z);N.push(n.getX(i),n.getY(i),n.getZ(i));c.set(typeof col==='function'?col(x,y,z):col);C.push(c.r,c.g,c.b);Q.push(this.pt)}return this},
  mesh(o){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setAttribute('pt',new T.Float32BufferAttribute(Q,1));return new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.52,metalness:.12,...o}))}}};
const at=(x,y,z,rx=0,ry=0,rz=0,sx=1,sy=sx,sz=sx)=>new T.Matrix4().compose(new V3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)),new V3(sx,sy,sz));
// тело по сечениям [x, y, z, полуширина, верх, низ, «квадратность»], нос вперёд по +x
const loft=(S,M=60,N=32,capF,capB)=>{
  const P=[],I=[],n=S.length,f=x=>{let i=0;while(i<n-2&&x<S[i+1][0])i++;const a=S[i],b=S[i+1],h=b[0]-a[0],t=cl((x-a[0])/h,0,1),pa=S[Math.max(0,i-1)],pb=S[Math.min(n-1,i+2)];return a.map((v,k)=>{if(!k)return x;let m0=(b[k]-pa[k])/((b[0]-pa[0])||1)*h,m1=(pb[k]-v)/((pb[0]-a[0])||1)*h;const d=b[k]-v;if(!d||m0*d<0)m0=0;if(!d||m1*d<0)m1=0;const l=3*Math.abs(d);m0=cl(m0,-l,l);m1=cl(m1,-l,l);const q=t*t,c=q*t;return(2*c-3*q+1)*v+(c-2*q+t)*m0+(3*q-2*c)*b[k]+(c-q)*m1})};
  for(let i=0;i<=M;i++){const s=f(mix(S[0][0],S[n-1][0],i/M)),e=2/s[6];for(let j=0;j<N;j++){const a=j/N*2*PI,c=Math.cos(a),q=Math.sin(a);P.push(s[0],s[1]+(q>0?s[4]:s[5])*Math.sign(q)*Math.abs(q)**e,s[2]+s[3]*Math.sign(c)*Math.abs(c)**e)}}
  for(let i=0;i<M;i++)for(let j=0;j<N;j++){const a=i*N+j,b=i*N+(j+1)%N,c=a+N,d=b+N;I.push(a,c,b,b,c,d)}
  const cap=(i,fl)=>{const s=S[i?n-1:0],k=P.length/3;P.push(s[0],s[1]+(s[4]-s[5])/2*0,s[2]);const o=i*N;for(let j=0;j<N;j++){const a=o+j,b=o+(j+1)%N;fl?I.push(k,b,a):I.push(k,a,b)}};
  if(capF)cap(0,false);if(capB)cap(M,true);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;
};
// крыло по сечениям [z, x передней кромки, x задней, y, толщина]
const wing=(S,flip)=>{const K=9,P=[],I=[],L=[];for(let k=0;k<=K;k++)L.push([(1-Math.cos(k/K*PI))/2,1]);for(let k=K-1;k>0;k--)L.push([(1-Math.cos(k/K*PI))/2,-1]);const N=L.length;
  for(const[z,a,b,y,th]of S)for(const[t,s]of L){const e=th*(1.4845*Math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.518*t**4);P.push(a+(b-a)*t,y+s*e,flip?-z:z)}
  for(let i=0;i<S.length-1;i++)for(let j=0;j<N;j++){const a=i*N+j,b=i*N+(j+1)%N,c=a+N,d=b+N;flip?I.push(a,c,b,b,c,d):I.push(a,b,c,b,d,c)}
  const o=(S.length-1)*N;for(let j=1;j<N-1;j++)flip?I.push(o,o+j+1,o+j):I.push(o,o+j,o+j+1);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g};
const cyl=(r1,r2,l,n=16,open)=>{const g=new T.CylinderGeometry(r1,r2,l,n,1,!!open);g.rotateZ(-PI/2);return g}; // r1 спереди (+x)
const box=(x,y,z)=>new T.BoxGeometry(x,y,z);
const wrap=(...m)=>{const i=new T.Group(),o=new T.Group();i.rotation.y=-PI/2;m.forEach(a=>i.add(a));o.add(i);o.inner=i;return o}; // нос по +z

const flameTex=()=>TX.flame||(TX.flame=tex(64,256,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'rgba(255,255,255,1)');l.addColorStop(.12,'rgba(210,225,255,.95)');l.addColorStop(.35,'rgba(255,196,120,.6)');l.addColorStop(1,'rgba(255,110,40,0)');g.fillStyle=l;g.fillRect(0,0,w,h);g.globalCompositeOperation='destination-in';const m=g.createLinearGradient(0,0,w,0);m.addColorStop(0,'rgba(0,0,0,0)');m.addColorStop(.5,'rgba(0,0,0,1)');m.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=m;g.fillRect(0,0,w,h)}));
const flame=(r,l)=>{const g=new T.Group(),m=new T.MeshBasicMaterial({map:flameTex(),transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false});for(let i=0;i<3;i++){const p=new T.Mesh(new T.PlaneGeometry(r*2.3,l),m);p.geometry.translate(0,-l/2,0);p.geometry.rotateZ(-PI/2);p.rotation.x=i*PI/3;g.add(p)}const s=new T.Sprite(new T.SpriteMaterial({map:TX.glow,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));s.scale.setScalar(r*4.2);g.add(s);g.glow=s;return g};

const NAVY='#1f3a63',WHITE='#eef0f1',DARK='#2a2c30',RED='#c8202b',STEEL='#8d8f93';
const jh7=()=>{
  const k=kit(),B=[[10.5,-.3,0,.02,.02,.02,2],[9.9,-.28,0,.2,.19,.2,2],[9.1,-.24,0,.41,.39,.41,2],[8.1,-.18,0,.62,.6,.64,2.1],[7.1,-.1,0,.76,.75,.8,2.3],[5.8,-.02,0,.86,.84,.95,2.5],[4.2,0,0,.92,.92,1,2.6],[2,0,0,1.02,.97,1.02,2.8],[-1,0,0,1.18,.96,1.02,3],[-4,0,0,1.28,.92,.98,3],[-6.2,.02,0,1.2,.82,.82,3.2],[-7.1,.04,0,1.12,.66,.64,3.6]];
    k.pt=1;k.add(loft(B,96,40,false,true),WHITE);k.pt=0;
  for(const s of[1,-1]){
    k.add(loft([[3.75,.12,s*1.22,.42,.6,.68,7],[2.6,.12,s*1.24,.44,.62,.72,6],[.5,.1,s*1.22,.5,.64,.72,5],[-2.5,.05,s*1.05,.56,.62,.7,4],[-5.2,.02,s*.8,.5,.55,.6,3],[-6.4,.02,s*.7,.3,.4,.45,2.5]],40,28),WHITE);
    k.add(loft([[3.86,.12,s*1.22,.45,.63,.71,7],[3.68,.12,s*1.22,.455,.635,.715,7]],1,28),RED);k.add(loft([[3.8,.12,s*1.22,.4,.57,.65,7],[3.79,.12,s*1.22,.4,.57,.65,7]],1,28,true),'#0b0c0e');
    k.add(wing([[1.3,1.7,-4.7,.62,.34],[4.0,-1.2,-5.1,.28,.2],[4.02,-.95,-5.1,.28,.2],[6.1,-3.35,-5.45,.02,.1]],s<0),WHITE); // крыло
    k.add(wing([[1.05,-5.9,-8.2,-.36,.16],[3.65,-8.55,-9.95,-.5,.07]],s<0),(x,y,z)=>WHITE); // стабилизатор
    k.add(wing([[.8,-3.6,-6.1,0,.12],[1.78,-4.7,-6.35,0,.07]],false),NAVY,at(0,-.12,s*.42,PI/2+s*.16)); // кили снизу
    k.add(cyl(.56,.5,1.5,24,true),STEEL,at(-7.1,.05,s*.58));k.add(cyl(.5,.47,.5,24,true),'#4a4744',at(-7.75,.05,s*.58));
    k.add(cyl(.45,.45,.02,24),'#1a1512',at(-7.35,.05,s*.58));
    for(const[z,x,y,l]of[[2.55,-1.6,.3,2],[3.75,-2.4,.14,1.7],[4.95,-3.3,.02,1.3]])k.add(box(l,.34,.09),'#dfe2e4',at(x,y-.2,s*z)); // пилоны
    k.add(box(2.4,.08,.1),'#dfe2e4',at(-4.3,.02,s*6.18));
  }
  k.pt=2;k.add(wing([[.55,-2.6,-7.35,0,.26],[1.15,-4.05,-7.45,0,.22],[3.0,-6.75,-8.05,0,.1],[3.12,-7.05,-7.95,0,.05]],false),WHITE,at(0,0,0,-PI/2),k.pt=0); // киль
  k.add(loft([[2.8,.86,0,.5,.2,.2,2],[0,.86,0,.42,.16,.2,2],[-4,.82,0,.3,.14,.2,2]],20,20),NAVY); // гаргрот
  k.add(cyl(.012,.035,1.7,8),x=>(Math.floor(x*4)&1)?RED:'#f4f4f4',at(11.3,-.3,0));k.add(cyl(.03,.03,.5,6),'#d8d8d8',at(2.2,1.3,0,0,0,PI/2));
  for(const x of[5.75,4.62,3.9])k.add(loft([[x+.06,.55,0,.53,x>5?.71:x>4.5?.76:.7,.1,2.1],[x-.06,.55,0,.53,x>5?.71:x>4.5?.76:.7,.1,2.1]],1,24),NAVY); // переплёт фонаря
  const body=k.mesh({roughness:.42,metalness:.15,envMapIntensity:.9,side:T.DoubleSide});
  body.material.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float pt;varying float vP;varying vec3 vO;').replace('#include <begin_vertex>','#include <begin_vertex>\nvP=pt;vO=position;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vP;varying vec3 vO;').replace('#include <color_fragment>',`vec3 pc=vColor.rgb;vec3 nv=vec3(.0137,.0423,.1248),wh=vec3(.855,.871,.879),dk=vec3(.0232,.0252,.0296);
if(vP>.5){float a;if(vP<1.5){float l=vO.x>3.?mix(.36,-.62,smoothstep(5.6,8.05,vO.x)):vO.x>-3.6?mix(.62,.36,smoothstep(-1.,3.,vO.x)):.62;a=smoothstep(-fwidth(vO.y)-.004,fwidth(vO.y)+.004,vO.y-l);pc=mix(wh,nv,a);pc=mix(pc,dk,smoothstep(-fwidth(vO.x)-.004,fwidth(vO.x)+.004,vO.x-8.05));}else{float l=(vO.y-.95)-.30*(-3.4-vO.x);a=smoothstep(-fwidth(l)-.004,fwidth(l)+.004,l);pc=mix(wh,nv,a);}}
{vec3 w=fwidth(vO);float x=abs(mod(vO.x+.55,1.1)-.55),z=abs(mod(abs(vO.z)+.4,.8)-.4);float k=(1.-smoothstep(.004,.004+w.x*1.5,x))*(1.-smoothstep(.03,.09,w.x))+.7*(1.-smoothstep(.004,.004+w.z*1.5,z))*(1.-smoothstep(.02,.07,w.z));pc*=1.-.22*clamp(k,0.,1.);}
diffuseColor.rgb*=pc;`)};
  const glass=new T.Mesh(loft([[7.5,.42,0,.05,.02,.1,2],[6.9,.5,0,.36,.33,.1,2],[6.2,.55,0,.48,.6,.1,2.1],[5.4,.56,0,.51,.72,.1,2.1],[4.5,.56,0,.51,.74,.1,2.1],[3.6,.58,0,.47,.6,.1,2.1],[2.9,.62,0,.3,.36,.1,2]],30,28),new T.MeshStandardMaterial({color:'#16222f',roughness:.06,metalness:.65,envMapIntensity:1.6}));
  const g=wrap(body,glass),F=[];for(const s of[1,-1]){const f=flame(.44,8);f.position.set(-7.9,.05,s*.58);g.inner.add(f);F.push(f)}g.flames=F;
  // цифры и звезда на борту
  const dec=(t,x0,y0,w,h,hw,yc,ht,n)=>{for(const s of[1,-1]){const q=new T.PlaneGeometry(w,h,10,6),p=q.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i)*s+x0,Y=p.getY(i)+y0,u=Math.min(.98,Math.abs(Y-yc)/ht);p.setXYZ(i,X,Y,s*(hw*(1-u**n)**(1/n)+.02))}q.computeVertexNormals();g.inner.add(new T.Mesh(q,new T.MeshStandardMaterial({map:t,transparent:true,roughness:.5,polygonOffset:true,polygonOffsetFactor:-2,side:T.DoubleSide})))}};
  dec(tex(256,128,(c,w,h)=>{c.fillStyle=RED;c.font='900 118px "Arial Narrow",Arial,sans-serif';c.textAlign='center';c.textBaseline='middle';c.save();c.translate(w/2,h/2+6);c.scale(.95,1);c.fillText('811',0,0);c.restore()}),5.3,-.32,1.55,.74,.885,-.02,.95,2.5);
  dec(tex(256,96,(c,w,h)=>{c.fillStyle='#d8222b';c.strokeStyle='#f2c230';c.lineWidth=5;c.fillRect(6,34,244,28);c.strokeRect(6,34,244,28);c.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,r=i%2?18:45;c.lineTo(w/2+Math.cos(a)*r,h/2+3+Math.sin(a)*r)}c.closePath();c.fill();c.stroke()}),-4.6,-.18,1.7,.64,1.31,0,.95,3);
  return g;
};
// чужой истребитель (F-16): один киль, один двигатель
const f16=()=>{const k=kit(),A='#8f99a3',D='#707a85';
  k.add(loft([[7.4,-.05,0,.02,.02,.02,2],[6,0,0,.32,.3,.3,2],[4.4,.05,0,.5,.45,.5,2.2],[2,.05,0,.72,.5,.75,2.4],[-2,.05,0,.85,.5,.7,2.4],[-5,.05,0,.6,.5,.55,2.2],[-6.8,.05,0,.5,.48,.48,2]],44,26,false,true),A);
  k.add(loft([[2.6,-.75,0,.55,.35,.3,3],[-1,-.6,0,.6,.35,.35,3],[-4,-.3,0,.4,.3,.3,2.4]],18,20,true),D);k.add(cyl(.47,.42,1,18,true),'#4a4845',at(-7,.05,0));
  for(const s of[1,-1]){k.add(wing([[.55,3.8,-3,.1,.12],[1.1,1.4,-3.1,.1,.2],[4.7,-1.6,-3.1,.1,.06]],s<0),A);k.add(wing([[.7,-4.6,-7,0,.1],[2.8,-6,-7.3,-.12,.05]],s<0),A);k.add(cyl(.06,.08,2.9,8),'#e8eaec',at(-1.6,.1,s*4.8));k.add(wing([[.3,-4.5,-6,0,.06],[1,-5.2,-6.1,0,.04]],false),D,at(0,-.1,s*.2,PI/2+s*.3))}
  k.add(wing([[.3,-2.4,-6.3,0,.16],[.8,-3.6,-6.5,0,.16],[3.1,-5.9,-7,0,.06]],false),D,at(0,0,0,-PI/2));
  const gl=new T.Mesh(loft([[4.9,.3,0,.05,.05,.1,2],[3.9,.36,0,.36,.52,.1,2],[2.6,.4,0,.38,.62,.1,2],[1.2,.42,0,.2,.2,.1,2]],16,20),new T.MeshStandardMaterial({color:'#2b2417',roughness:.08,metalness:.7}));
  const g=wrap(k.mesh({roughness:.5}),gl),f=flame(.42,6);f.position.set(-7.4,.05,0);g.inner.add(f);g.flames=[f];return g};
// ракета или бомба: длина, радиус, цвет, крылышки [x, размах, хорда]
const rocket=(l,r,col,fins,o={})=>{const k=kit();k.add(cyl(r,r,l*.86,16),o.band?x=>{for(const[a,b,c]of o.band)if(x>a*l&&x<b*l)return c;return col}:col,at(-l*.07,0,0));k.add(loft([[l/2,0,0,.01,.01,.01,2],[l*.45,0,0,r*.6,r*.6,r*.6,2],[l*.36,0,0,r,r,r,2]],8,16),o.nose||col);k.add(cyl(r*.7,r*.7,.02,12),'#222',at(-l/2,0,0));
  for(const[x,s,c,n=4]of fins)for(let i=0;i<n;i++)k.add(wing([[r*.8,x+c/2,x-c/2,0,.035],[r+s,x,x-c/2,0,.02]],false),o.fin||col,at(0,0,0,n===2?i*PI:i*PI/2+PI/4));
  if(o.wings)for(const s of[1,-1])k.add(wing([[.05,.2,-.15,r+.05,.05],[1.35,-.15,-.42,r+.05,.03]],s<0),o.fin||col);
  const g=wrap(k.mesh({roughness:.4}));if(o.fire){const f=flame(r*1.5,o.fire);f.position.x=-l/2;g.inner.add(f);g.flames=[f]}return g};
const wheels=(k,xs,z,r)=>{for(const x of xs)for(const s of[1,-1]){const c=new T.CylinderGeometry(r,r,.5,14);c.rotateX(PI/2);k.add(c,'#1b1c1c',at(x,r,s*z));const h=new T.CylinderGeometry(r*.5,r*.5,.54,10);h.rotateX(PI/2);k.add(h,'#4d5344',at(x,r,s*z))}};
const pantsir=()=>{const k=kit(),G='#66705a',D='#4c5544';wheels(k,[3.9,2.4,-1.6,-3.1],1.1,.62);k.add(box(9.6,.5,2.4),D,at(0,1.25,0));k.add(box(2.1,1.7,2.6),G,at(3.9,2.1,0));k.add(box(.06,.7,2.2),'#1c2833',at(4.97,2.45,0));k.add(box(6,.5,2.6),G,at(-1.4,1.75,0));
  const t=kit();t.add(box(2.2,1.4,1.7),G,at(0,.7,0));t.add(box(.9,1.1,1.5),'#7b8570',at(.7,1.9,0,0,0,-.2));t.add(box(.35,1.3,2.2),'#8a947e',at(-.9,2.2,0,0,0,.12));for(const s of[1,-1]){for(let i=0;i<6;i++)t.add(cyl(.12,.12,3.1,10),'#7b8570',at(.3,.75+(i>>1)*.3,s*(1.15+(i&1)*.3),0,0,.42));t.add(cyl(.05,.05,2.8,8),'#33372f',at(1.2,.35,s*1.05,0,0,.1))}
  const a=k.mesh({roughness:.8}),b=t.mesh({roughness:.75});b.position.set(-1.6,2,0);const g=wrap(a,b);g.turret=b;return g};
const tor=()=>{const k=kit(),G='#5f6b4c',D='#3c4231';for(const s of[1,-1]){k.add(loft([[3.6,.75,s*1.25,.24,.4,.3,3],[2.8,.6,s*1.25,.26,.6,.6,3],[-2.8,.6,s*1.25,.26,.6,.6,3],[-3.6,.75,s*1.25,.24,.4,.3,3]],20,16,true,true),D)}k.add(box(6.6,.9,2.3),G,at(0,1.35,0));k.add(box(1.4,.5,2.6),G,at(2.6,1.6,0,0,0,-.2));
  const t=kit();t.add(box(3,1.7,2.7),G,at(0,.85,0));t.add(box(.3,1.2,1.5),'#7d8866',at(1.7,1.1,0,0,0,.1));t.add(box(.25,.9,2.8),'#8a947e',at(-1.1,2.6,0,0,0,.35));t.add(box(.5,.9,.6),D,at(-1,1.9,0));const a=k.mesh({roughness:.85}),b=t.mesh({roughness:.8});b.position.set(-.2,1.8,0);const g=wrap(a,b);g.turret=b;return g};
const tank=(G='#6d6a4e')=>{const k=kit(),D='#2b2c26';for(const s of[1,-1])k.add(loft([[3.5,.85,s*1.45,.29,.2,.2,3],[2.9,.6,s*1.45,.3,.5,.58,3],[-2.9,.6,s*1.45,.3,.5,.58,3],[-3.5,.85,s*1.45,.29,.2,.2,3]],22,16,true,true),D);k.add(loft([[3.4,.8,0,1.1,.05,.1,6],[2.4,.95,0,1.15,.35,.5,6],[-3.2,.95,0,1.15,.35,.5,6],[-3.4,.95,0,1.1,.3,.4,6]],20,20,true,true),G);k.add(box(5.6,.08,3.5),G,at(-.2,1.28,0));
  const t=kit();t.add(loft([[1.9,.35,0,.5,.18,.25,4],[1.3,.38,0,1.15,.3,.35,4],[-.6,.4,0,1.25,.34,.38,4],[-1.7,.42,0,.95,.28,.3,4]],18,22,true,true),G);t.add(cyl(.075,.1,5.2,10),G,at(4.1,.42,0));t.add(cyl(.12,.12,.8,10),G,at(4.2,.42,0));t.add(box(.5,.35,.5),D,at(-.3,.85,.45));const a=k.mesh({roughness:.85}),b=t.mesh({roughness:.85});b.position.y=1.3;const g=wrap(a,b);g.turret=b;return g};

// ---------- дым, вспышки, фольга ----------
class Trail{ // лента дыма, всегда повёрнута к камере
  constructor(o={}){this.n=o.n||150;this.w0=o.w0||3;this.w1=o.w1||26;this.life=o.life||7;this.a=o.a??.75;this.c=new T.Color(o.color||'#f4efe9');this.gap=o.gap||22;this.q=[];const g=new T.BufferGeometry();this.p=new Float32Array(this.n*6);this.k=new Float32Array(this.n*8);const I=[];for(let i=0;i<this.n-1;i++){const a=i*2;I.push(a,a+1,a+2,a+1,a+3,a+2)}g.setAttribute('position',new T.BufferAttribute(this.p,3));g.setAttribute('color',new T.BufferAttribute(this.k,4));g.setIndex(I);
    this.m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,side:T.DoubleSide}));this.m.frustumCulled=false;this.m.renderOrder=4;scene.add(this.m)}
  add(v){const l=this.q[0];if(l&&l.v.distanceTo(v)<this.gap)return;this.q.unshift({v:v.clone(),t:0});if(this.q.length>this.n-1)this.q.pop()}
  step(dt,head){for(const e of this.q)e.t+=dt;while(this.q.length&&this.q[this.q.length-1].t>this.life)this.q.pop();const A=head?[{v:head,t:0},...this.q]:this.q,d=new V3(),s=new V3(),e=new V3(),n=Math.min(A.length,this.n);
    for(let i=0;i<n;i++){const a=A[i].v,b=A[Math.min(n-1,i+1)].v,c=A[Math.max(0,i-1)].v;d.subVectors(c,b);e.subVectors(cam.position,a);const D=e.length();s.crossVectors(d,e);if(s.lengthSq()<1e-6)s.set(1,0,0);s.normalize();const t=A[i].t/this.life,w=Math.max(mix(this.w0,this.w1,Math.sqrt(t)),D*.0011);this.p.set([a.x+s.x*w,a.y+s.y*w,a.z+s.z*w,a.x-s.x*w,a.y-s.y*w,a.z-s.z*w],i*6);const o=this.a*(1-t)*(1-t)*sm(50,260,D);for(let j=0;j<2;j++)this.k.set([this.c.r,this.c.g,this.c.b,o],i*8+j*4)}
    const g=this.m.geometry;g.setDrawRange(0,Math.max(0,(n-1)*6));g.attributes.position.needsUpdate=g.attributes.color.needsUpdate=true}
  kill(){scene.remove(this.m);this.m.geometry.dispose();this.m.material.dispose()}
}
class FX{ // короткие спрайты: взрывы, ловушки, фольга
  constructor(){this.l=[]}
  s(tx,o){const m=new T.SpriteMaterial({map:TX[tx],transparent:true,depthWrite:false,blending:o.add?T.AdditiveBlending:T.NormalBlending,color:o.c||'#fff',opacity:o.a??1,rotation:Math.random()*6,fog:!o.add}),e=new T.Sprite(m);e.position.copy(o.p);e.scale.setScalar(o.s0);e.renderOrder=5;scene.add(e);this.l.push({e,o,t:0});return e}
  boom(p,k=1){for(let i=0;i<3;i++)this.s('glow',{p,s0:20*k,s1:(90+i*50)*k,life:.35+i*.16,add:1,a:1});for(let i=0;i<14;i++){const v=new V3(Math.random()-.5,Math.random()*.9-.15,Math.random()-.5).multiplyScalar(60*k);this.s('puff',{p:p.clone().addScaledVector(v,.12),v,s0:12*k,s1:(60+Math.random()*50)*k,life:2.4+Math.random()*1.6,c:i%3?'#4a4441':'#8a7a6c',a:.85,drag:1.7})}for(let i=0;i<12;i++){const v=new V3(Math.random()-.5,Math.random()*.8,Math.random()-.5).multiplyScalar(190*k);this.s('glow',{p,v,s0:9*k,s1:2,life:.9+Math.random()*.7,add:1,g:60})}}
  flare(p,v){this.s('glow',{p,v,s0:15,s1:9,life:3.2,add:1,g:22,drag:.55,smoke:1})}
  chaff(p,v){for(let i=0;i<30;i++)this.s('spark',{p:p.clone().add(new V3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(14)),v:v.clone().multiplyScalar(.12).add(new V3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(26)),s0:.5+Math.random()*.7,s1:.4,life:2.6+Math.random()*1.4,c:'#ffffff',drag:1.2,tw:1});this.s('puff',{p,v:v.clone().multiplyScalar(.06),s0:14,s1:70,life:3.4,c:'#eef6ff',a:.42,drag:1})}
  step(dt){this.l=this.l.filter(x=>{const{e,o}=x;x.t+=dt;const t=x.t/o.life;if(t>=1){scene.remove(e);e.material.dispose();return false}if(o.v){o.v.multiplyScalar(Math.exp(-(o.drag||0)*dt));if(o.g)o.v.y-=o.g*dt;e.position.addScaledVector(o.v,dt)}e.scale.setScalar(mix(o.s0,o.s1,Math.sqrt(t))*(o.tw?.5+Math.random():1));e.material.opacity=(o.a??1)*(1-t*t);if(o.smoke&&Math.random()<dt*22)this.s('puff',{p:e.position,s0:3,s1:15,life:1.6,a:.4});return true})}
  clear(){for(const{e}of this.l){scene.remove(e);e.material.dispose()}this.l=[]}
}
return{init,height,hillD,HILL,noise,fbm,cl,mix,sm,SUN,DAY,TX,tex,jh7,f16,rocket,pantsir,tor,tank,Trail,FX,flame,parts:{kit,at,loft,wing,cyl,box,wrap},get R(){return R},get scene(){return scene},get cam(){return cam}};
})();
