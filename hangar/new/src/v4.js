// Обзорщик 4. Оси: X назад, Y вверх, Z левый борт, метры. Все детали лежат в одной геометрии на группу,
// положение, видимость и подсветка каждой детали приходят через маленькую текстуру, срез считается в шейдере.
import { InstancedBufferGeometry, InstancedBufferAttribute, WebGLRenderer, Scene, PerspectiveCamera, OrthographicCamera, BufferGeometry, BufferAttribute, InterleavedBuffer, InterleavedBufferAttribute, Mesh, ShaderMaterial, DataTexture, WebGLRenderTarget, DepthTexture, PMREMGenerator, PlaneGeometry, SphereGeometry, LatheGeometry, CircleGeometry, TextureLoader, Vector2, Vector3, Vector4, Matrix4, Group, FloatType, HalfFloatType, UnsignedIntType, RGBAFormat, DepthFormat, NearestFilter, LinearFilter, LinearMipmapLinearFilter, ClampToEdgeWrapping, RepeatWrapping, DoubleSide, FrontSide, BackSide, AdditiveBlending, CustomBlending, OneFactor, OneMinusSrcAlphaFactor, NoBlending, NoToneMapping, LinearSRGBColorSpace, SRGBColorSpace, LessEqualCompare, GLSL3, Sphere, CanvasTexture } from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';

/* ---------- студия: мягкие панели света. Одна и та же формула в шейдере и здесь ---------- */
// [ось плоскости, знак, центр a, b, полуразмер a, b, цвет, сила]
const PANEL = [[1, 1, -.35, .30, .95, .42, [1, .97, .92], 15], [2, 1, -.25, .55, .55, .26, [1, .94, .86], 7.5], [2, -1, .35, .40, .75, .20, [.80, .89, 1], 7], [0, -1, .15, .35, .55, .28, [.86, .92, 1], 6], [0, 1, -.1, .55, .5, .16, [1, .9, .78], 5], [1, -1, 0, 0, 1.1, 1.1, [.82, .92, 1], .55]];
const ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const envBase = (x, y, z) => { const t = y * .5 + .5, k = .30 + .30 * Math.pow(Math.max(0, 1 - Math.abs(y - .08) * 1.15), 3) + .24 * t * t, f = y < 0 ? 1 + y * .12 : 1; return [k * f * .93, k * f * .98, k * f * 1.06]; };
const envPanel = (P, x, y, z) => { const v = [x, y, z], q = v[P[0]] * P[1]; if (q < .08) return 0; const o = P[0] === 1 ? [0, 2] : P[0] === 2 ? [0, 1] : [2, 1], a = v[o[0]] / q - P[2], b = v[o[1]] / q - P[3], s = .10; return (1 - ss(P[4] - s, P[4] + s, Math.abs(a))) * (1 - ss(P[5] - s, P[5] + s, Math.abs(b))) * P[7]; };
const env = (x, y, z) => { const c = envBase(x, y, z); for (const P of PANEL) { const k = envPanel(P, x, y, z); if (k) for (let i = 0; i < 3; i++) c[i] += P[6][i] * k; } return c; };
const F = x => { const s = Number(x).toFixed(4); return s; }, AX = 'xyz';
const ENV_GLSL = `vec3 envL(vec3 d){float t=d.y*.5+.5,k=.30+.30*pow(max(0.,1.-abs(d.y-.08)*1.15),3.)+.24*t*t,f=d.y<0.?1.+d.y*.12:1.;vec3 c=k*f*vec3(.93,.98,1.06);float q,a,b;${PANEL.map(P => { const o = P[0] === 1 ? 'xz' : P[0] === 2 ? 'xy' : 'zy'; return `q=d.${AX[P[0]]}*${F(P[1])};if(q>.08){a=abs(d.${o[0]}/q-(${F(P[2])}));b=abs(d.${o[1]}/q-(${F(P[3])}));c+=vec3(${P[6].map(F)})*(1.-smoothstep(${F(P[4] - .1)},${F(P[4] + .1)},a))*(1.-smoothstep(${F(P[5] - .1)},${F(P[5] + .1)},b))*${F(P[7])};}`; }).join('')}return c;}`;
// мягкий свет по шести осям (для быстрого кадра) и список направлений (для готового)
function light(N) {
  const W = 128, H = 64, cdf = new Float64Array(W * H), D = [], sh = Array.from({ length: 9 }, () => [0, 0, 0]); let S = 0;
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const th = (j + .5) / H * Math.PI, ph = (i + .5) / W * 2 * Math.PI, y = Math.cos(th), s = Math.sin(th), x = s * Math.cos(ph), z = s * Math.sin(ph), dw = s * Math.PI / H * 2 * Math.PI / W, L = env(x, y, z), l = (L[0] + L[1] + L[2]) / 3; S += l * dw; cdf[j * W + i] = S; D.push([x, y, z, L, l]);
    const B = envBase(x, y, z); for (let p = 1; p < PANEL.length; p++) { const k = envPanel(PANEL[p], x, y, z); for (let q = 0; q < 3; q++) B[q] += PANEL[p][6][q] * k; }
    const Y = [x, -x, y, -y, z, -z]; for (let k = 0; k < 6; k++) if (Y[k] > 0) for (let q = 0; q < 3; q++) sh[k][q] += B[q] * Y[k] * dw;
  }
  const dirs = [];
  let g = .5; for (let n = 0; n < N; n++) { g = (g + .6180339887) % 1; const u = (g) * S; let a = 0, b = W * H - 1; while (a < b) { const m = a + b >> 1; if (cdf[m] < u) a = m + 1; else b = m; } const d = D[a], jx = (Math.random() - .5) * .05, jz = (Math.random() - .5) * .05, v = new Vector3(d[0] + jx, d[1], d[2] + jz).normalize(); dirs.push({ d: v, c: new Vector3(...d[3]).multiplyScalar(S / d[4]) }); }
  const e0 = dirs.reduce((s, q) => s + Math.max(0, q.d.y) * (q.c.x + q.c.y + q.c.z) / 3, 0) / N;
  // главная панель как одно направление с жёсткой энергией
  const kc = [0, 0, 0], kd = new Vector3(); for (const d of D) { const k = envPanel(PANEL[0], d[0], d[1], d[2]); if (k) { const dw = Math.sqrt(1 - d[1] * d[1]) * Math.PI / H * 2 * Math.PI / W; for (let q = 0; q < 3; q++) kc[q] += PANEL[0][6][q] * k * dw; kd.addScaledVector(new Vector3(d[0], d[1], d[2]), k * dw); } }
  return { e0, sh: sh.map(a => new Vector3(...a)), dirs, key: { d: kd.normalize(), c: new Vector3(...kc) } };
}

/* ---------- шейдеры ---------- */
const VERT = `precision highp float;precision highp int;precision highp sampler2D;
in float aId;in vec2 aN;in vec4 aM;in vec2 aU;in vec2 aQ;out float vQ;uniform vec3 uS,uL,uAt;uniform float uBase,uTurn;uniform sampler2D uPart;uniform vec4 uSpin;uniform vec3 uAx0,uAx1;
out vec3 vW,vN,vO;out vec2 vU;out float vA;flat out ivec4 vI;flat out vec4 vT,vG;
vec3 oct(vec2 e){vec3 v=vec3(e,1.-abs(e.x)-abs(e.y));if(v.z<0.)v.xy=(1.-abs(v.yx))*vec2(v.x>=0.?1.:-1.,v.y>=0.?1.:-1.);return normalize(v);}
vec3 rot(vec3 p,vec3 k,float a){float c=cos(a),s=sin(a);return p*c+cross(k,p)*s+k*dot(k,p)*(1.-c);}
void main(){int id=int(aId+.5)+int(uBase);vec4 a=texelFetch(uPart,ivec2(id,0),0);vT=texelFetch(uPart,ivec2(id,1),0);vG=texelFetch(uPart,ivec2(id,2),0);
vec3 p=position*uS+uL,n=oct(aN);vO=p;if(abs(vG.y)>0.){p=uAx0+rot(p-uAx0,uAx1,uTurn*vG.y);n=rot(n,uAx1,uTurn*vG.y);}
vec4 rq=texelFetch(uPart,ivec2(id,3),0);if(abs(rq.w)>1e-5){vec3 rx=texelFetch(uPart,ivec2(id,4),0).xyz;p=rq.xyz+rot(p-rq.xyz,rx,rq.w);n=rot(n,rx,rq.w);}vec3 of=a.xyz;if(vG.z>.5&&vO.z<0.)of.z=-of.z;p+=uAt+of;vec4 w=modelMatrix*vec4(p,1.);vW=w.xyz;vN=mat3(modelMatrix)*n;vU=aU;vA=aM.x/255.;vQ=aQ.x*8.;vI=ivec4(id,int(aM.y+.5),int(aM.z+.5),int(aM.w+.5));vG.w=a.w;
if(vI.w==3&&dot(vN,cameraPosition-w.xyz)>0.)w.xyz+=(cameraPosition-w.xyz)*.0006;gl_Position=projectionMatrix*viewMatrix*w;if(a.w<.5||abs(a.w-uPassState())>.6)gl_Position=vec4(0.,0.,2.,1.);}`;
const vert = (st) => VERT.replace('uPassState()', st).replace('in float aId', 'in float aId');
const CUT = `uniform vec4 uPl;uniform float uCut;bool cutaway(vec3 P,out bool cap,out vec3 Q){cap=false;Q=P;if(uCut>.5&&vG.x<.5){if(dot(P,uPl.xyz)>uPl.w)discard;if(!gl_FrontFacing){vec3 r=P-cameraPosition;float t=(uPl.w-dot(uPl.xyz,cameraPosition))/dot(uPl.xyz,r);if(t>0.&&t<1.){cap=true;Q=cameraPosition+r*t;}}}return cap;}`;
const HEADF = `precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DShadow;in vec3 vW,vN,vO;in vec2 vU;in float vA;flat in ivec4 vI;flat in vec4 vT,vG;`;
const DEPTHF = HEADF + CUT + `out vec4 o;void main(){if(vI.w==3)discard;bool c;vec3 Q;cutaway(vW,c,Q);o=vec4(1.);}`;
const DEPTH0 = HEADF + `out vec4 o;void main(){o=vec4(1.);}`;
const IDF = HEADF + CUT + `out vec4 o;void main(){if(vI.w==3)discard;bool c;vec3 Q;cutaway(vW,c,Q);int i=vI.x+1;o=vec4(float(i&255)/255.,float(i>>8)/255.,float(vI.y+(c?128:0))/255.,1.);}`;
const PBR = `uniform samplerCube envMap;uniform vec3 uSH[9];uniform vec3 uLd,uLc;uniform float uAcc,uExp;uniform sampler2DShadow uSh;uniform mat4 uShM;uniform float uShT,uShN,uSoft;uniform int uTap;uniform vec4 uMat[80];uniform vec2 uMat2[80];uniform vec3 uCap[24];uniform float uSeed;
#define saturate(a) clamp(a,0.,1.)
#define PI 3.14159265
MAXLOD
vec3 refl(vec3 d,float r){r=clamp(r,0.,1.);return textureLod(envMap,d,MAXL*r*(2.-r)).rgb;}
vec3 irr(vec3 n){vec3 q=n*n;return q.x*(n.x>0.?uSH[0]:uSH[1])+q.y*(n.y>0.?uSH[2]:uSH[3])+q.z*(n.z>0.?uSH[4]:uSH[5]);}
float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float nf(vec3 p,float px,float f){float k=smoothstep(.22,.62,px*f);return k>=1.?.5:mix(n3(p*f),.5,k);}
float nv(vec3 p,float px,vec3 f){float k=smoothstep(.22,.62,px*max(f.x,max(f.y,f.z)));return k>=1.?.5:mix(n3(p*f),.5,k);}
float shadow(vec3 P,vec3 N){vec4 q=uShM*vec4(P+N*uShN,1.);if(any(greaterThan(abs(q.xy-.5),vec2(.5))))return 1.;if(uSoft<.5)return texture(uSh,vec3(q.xy,q.z));float s=0.;for(int i=0;i<20;i++){if(i>=uTap)break;float r=sqrt((float(i)+.5)/float(uTap))*uSoft*uShT,t=float(i)*2.39996;s+=texture(uSh,vec3(q.xy+r*vec2(cos(t),sin(t)),q.z));}return s/float(uTap);}
vec2 dfg(float r,float nv){vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04),q=r*c0+c1;float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y;return vec2(-1.04,1.04)*a+q.zw;}
vec3 bump(vec3 P,vec3 N,float h){vec3 dx=dFdx(P),dy=dFdy(P),r1=cross(dy,N),r2=cross(N,dx);float det=dot(dx,r1);det*=gl_FrontFacing?1.:-1.;vec3 g=sign(det)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(det)*N-g);}
float px0(){return length(fwidth(vO));}
vec3 lit(vec3 P,vec3 N,vec3 G,vec3 V,vec3 alb,float ro,float me,float ao,float so){float nv=max(1e-3,dot(N,V)),nl=dot(N,uLd);float sh=nl>0.&&dot(G,uLd)>-.15?shadow(P,G):0.;vec3 E=(1.-uAcc)*irr(N)*ao+uLc*max(0.,nl)*sh*mix(1.,ao,uAcc>.5?.35:.5);vec3 F0=mix(vec3(.04),alb,me);vec2 ab=dfg(ro,nv);vec3 pre=refl(reflect(-V,N),ro);float oc=clamp(pow(nv+ao,exp2(-16.*ro-1.))-1.+ao,0.,1.);return alb*(1.-me)*E/PI+pre*(F0*ab.x+ab.y)*oc*so;}`;
const MAINF = HEADF + CUT + PBR + `uniform sampler2D uT0,uT1,uT2,uD0,uD1;uniform float uTex,uOwn,uDec,uIn,uPx;uniform vec3 uGlow;in float vQ;out vec4 o;
// ряд заклёпок: d до линии, s вдоль ряда. У стыка листов ряды идут парой по обе стороны
float riv(float d,float ln,float s,float px,out float sh){float p=d<ln+.0015?.036:.048,r=d<ln+.0015?.0042:.0038,e=d<ln+.0015?abs(d-.0125):d,a=(fract(s/p)-.5)*p,q=length(vec2(e,a)),w=max(px*.7,.0002),dk=1.-smoothstep(r-w,r+w,q),rg=dk*smoothstep(r-.0013-w,r-.0003,q),cv=min(1.,r*r*7./(px*px));sh=dk*(1.-smoothstep(.0009,.0022,px));float far=(1.-smoothstep(0.,.0045+px*.6,e))*smoothstep(.0022,.006,px)*.16;return max(mix(rg*.62+dk*.06,dk*.40,smoothstep(.0006,.0018,px))*cv,far);}
void main(){bool cap;vec3 P;cutaway(vW,cap,P);vec3 V=normalize(cameraPosition-P),N,G;vec3 c;float ro,me,ao=vA,so=1.;
if(cap){N=G=uPl.xyz;c=uCap[vI.z];ro=.62;me=0.;ao=1.;float px=length(fwidth(P)),g=nf(P,px,90.);
if(vI.z==10){float f=1.;vec2 g0=abs(uPl.z)>.5?P.xy:P.zy;if(px<.007){f=0.;for(int k=0;k<2;k++){vec2 gq=g0*(k==0?46.:97.)+float(k)*7.3,gi=floor(gq),gf=fract(gq);float dm=9.;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){vec2 e=vec2(a,b),h=vec2(h12(gi+e),h12(gi+e+17.3));dm=min(dm,length(e+h*.85-gf));}f+=(k==0?.6:.4)*smoothstep(.16,.42,dm);}}c*=mix(.42+.66*f,.90,smoothstep(.0025,.007,px))*(.90+.05*nf(P,px,9.))*(.80+.40*nf(P,px*.55,210.));c=mix(c,vec3(dot(c,vec3(.33))),.20);vec2 bq=P.xy*vec2(3.1,3.6)+vec2(.2,.35),b=abs(fract(bq)-.5);c*=.88+.24*h12(floor(bq)+3.7);float w=max(.006,px*2.2),sm=smoothstep(.5-w*2.,.5-w*.4,max(b.x,b.y));c*=1.-.42*sm;ro=.95;}
else if(vI.z==15||vI.z==13){c*=.96+.07*g;ro=.46;}else if(vI.z==1){c*=.94+.10*g;}
else{c*=.90+.16*g;}}
else{G=normalize(vN);if(!gl_FrontFacing)G=-G;N=G;vec4 m=uMat[vI.y];c=m.rgb;ro=m.a;me=uMat2[vI.y].x;
if(vI.w==3){vec4 t=texture(uT2,vU);if(uDec<.5||t.a<.5||!gl_FrontFacing)discard;c=mix(vec3(dot(t.rgb,vec3(.3,.59,.11))),t.rgb,.88)*(.78+.14*nv(vO,px0(),vec3(9.,26.,26.)));ro=.55;}
else if(vI.w>0&&uTex*uOwn>.5){vec4 t=vI.w==1?texture(uT0,vU):texture(uT1,vU);vec4 d=vI.w==1?texture(uD0,vU):texture(uD1,vU);c=mix(vec3(dot(t.rgb,vec3(.3,.59,.11))),t.rgb,.80)*.92;DETAIL}
else{float px=px0(),g=nf(vO,px,38.),h=nf(vO,px,260.);c*=.90+.20*g;ro=clamp(ro*(.86+.30*h*g+.1*g),.04,1.);MATDETAIL}
if(uIn>.5)so=.75;}
if(!cap){vec3 nx=dFdx(vN),ny=dFdy(vN);float va=dot(nx,nx)+dot(ny,ny);ro=sqrt(clamp(ro*ro+min(va*.7,.32),0.,1.));}
vec3 L=lit(P,N,G,V,c,ro,me,ao,so);
{float hot=step(.05,max(vT.r,max(vT.g,vT.b)));L=mix(L,L*mix(.42,.07,hot)+vT.rgb*(.34+hot*min(.55,.62*dot(L,vec3(.3,.6,.1)))+1.25*pow(1.-max(0.,dot(N,V)),2.)),vT.a);}
o=vec4(L*uExp,1.);}`;
const MAIN0 = MAINF.replace('cutaway(vW,cap,P);', 'cap=false;P=vW;').replace('if(uDec<.5||t.a<.5||!gl_FrontFacing)discard;', '');   // целая машина: без среза видеокарта сразу отбрасывает закрытое
const GLASSF = HEADF + CUT + PBR + `out vec4 o;void main(){bool cap;vec3 P;cutaway(vW,cap,P);if(cap&&distance(P,vW)>.022){cap=false;P=vW;}vec3 V=normalize(cameraPosition-P),N=normalize(vN);if(!gl_FrontFacing)N=-N;if(cap){o=vec4(uCap[3]*.8*uExp,.9)*vec4(vec3(.9),1.);return;}float nv=max(1e-3,dot(N,V)),f=.04+.96*pow(1.-nv,5.);vec3 r=min(refl(reflect(-V,N),.12),vec3(3.2))*min(f,.55)*(gl_FrontFacing?1.:.25);float a=clamp(.10+.55*pow(1.-nv,3.),0.,.8)*(gl_FrontFacing?1.:.4);vec3 t=uMat[vI.y].rgb;o=vec4((r+t*a*.25)*uExp,a);}`;
// подставка и пол: свой простой каркас, свет и тени те же, что у машины
const STV = `precision highp float;precision highp int;out vec3 vW,vN,vO;out vec2 vU;out float vA;flat out ivec4 vI;flat out vec4 vT,vG;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vO=position;vN=mat3(modelMatrix)*normal;vU=uv;vA=1.;vI=ivec4(0);vT=vec4(0.);vG=vec4(0.);gl_Position=projectionMatrix*viewMatrix*w;}`;
const STF = HEADF + PBR + `uniform vec4 uSm,uSk;uniform float uFade,uE0;out vec4 o;void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 c=uSm.rgb;float ro=uSm.a,q=length(vO.xz),a=1.,ao=1.,so=1.;
if(uSk.y>1.5){float k=q/uSk.z;float nl=max(0.,uLd.y),l=dot(uLc,vec3(1./3.)),sh=nl>0.?shadow(vW,vec3(0.,1.,0.)):1.,e=uAcc>.5?uE0:l*nl+dot(irr(vec3(0.,1.,0.)),vec3(1./3.));a=l*nl*(1.-sh)/max(e,1e-3);a+=(1.-a)*(1.-smoothstep(uSk.w*.97,uSk.w*1.16,q))*.55;a*=smoothstep(1.,.55,k)*.92*uFade;o=vec4(vec3(.012,.013,.016)*a,a);return;}
else if(uSk.y>.5){float px=px0(),R=uSk.w,s=1./R,A=degrees(atan(vO.z,vO.x));if(N.y>.5){float d=abs(fract(A/5.+.5)-.5)*5.*.0174533*q,L=abs(fract(A/30.+.5)-.5)<.05?.045:.022,k=smoothstep(R*.0016+px,R*.0016,d)*smoothstep(px,0.,abs(q-R*.925+R*L*.5)-R*L*.5);c*=1.-.72*k;c*=1.-.35*smoothstep(R*.0014+px,R*.0014,abs(q-R*.945));}else ro+=.05;}
vec3 L=lit(vW,N,N,V,c,ro,uSk.x,ao,so);a*=uFade;o=vec4(L*uExp*a,a);}`;
const GHOSTF = HEADF + CUT + `uniform vec3 uGh;uniform float uGk;out vec4 o;void main(){if(vI.w==3)discard;bool c;vec3 Q;cutaway(vW,c,Q);vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float f=1.-abs(dot(N,V));f=.012+.30*pow(f,2.6)+.12*pow(f,8.);if(c)f=.5;o=vec4(uGh*f*uGk,0.);}`;
// огонь, дым, искры, пятно лазера: квадраты, повёрнутые к камере или вытянутые вдоль оси
const FXV = `precision highp float;in vec3 iP,iA;in vec4 iC;in vec4 iK;out vec2 vUv;out vec4 vC;flat out vec4 vK;out float vZ;void main(){vUv=uv;vC=iC;vK=iK;vec3 p;float L=length(iA);if(L>1e-5){vec3 a=iA/L,s=normalize(cross(a,cameraPosition-(iP+iA*.5)));p=iP+iA*uv.y+s*(uv.x-.5)*iK.x;}else{vec3 rt=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),up=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);float c=cos(iK.w),s=sin(iK.w);vec2 q=(uv-.5)*iK.x;q=vec2(q.x*c-q.y*s,q.x*s+q.y*c);p=iP+rt*q.x+up*q.y;}gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);if(vK.y>9.5){vK.y-=10.;gl_Position.z=-gl_Position.w*.98;}}`;
const FXF = `precision highp float;in vec2 vUv;in vec4 vC;flat in vec4 vK;out vec4 o;uniform float uExp;float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return n2(p)*.55+n2(p*2.1+7.)*.28+n2(p*4.3+3.)*.17;}
void main(){vec2 q=vUv*2.-1.;float k=vK.y,sd=vK.z,a=0.;vec3 c=vC.rgb;bool add=true;
if(k<.5){float d=length(q);a=pow(max(0.,1.-d),2.2);}
else if(k<1.5){float d=length(q),n=fb(q*1.7+sd);a=smoothstep(1.,.15,d+(.5-n)*.95)*.9;c*=.55+.75*fb(q*2.4+sd+vec2(.35,-.5));add=false;}
else if(k<2.5){float v=vUv.y,w=mix(.30,1.,smoothstep(0.,.35,v))*(1.-.35*v),n=fb(vec2(q.x*1.6,v*3.2-sd*3.));a=pow(max(0.,1.-abs(q.x)/w),1.6)*pow(1.-v,1.15)*(.55+.9*n)*smoothstep(0.,.04,v);c=mix(c,vec3(1.,.93,.80)*max(c.r,max(c.g,c.b)),pow(max(0.,1.-abs(q.x)/w),4.)*(1.-v)*.8);}
else if(k<3.5){a=pow(max(0.,1.-abs(q.x)),2.)*smoothstep(0.,.25,vUv.y)*smoothstep(1.,.75,vUv.y);}
else{float r=length(q),g=atan(q.y,q.x);a=pow(max(0.,1.-r),2.6)+.9*pow(max(0.,1.-r),1.1)*pow(abs(cos(g*2.5+sd)),14.)*smoothstep(1.,.2,r);}
a*=vC.a;if(a<.002)discard;o=vec4(c*a*uExp*1.6,add?0.:a);}`;
const QV = 'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const OUTF = `precision highp float;in vec2 v;out vec4 o;uniform sampler2D t,uTx;uniform float uDim;uniform mat4 uPi,uCw;uniform vec4 uHl,uHb;uniform vec3 uTr;uniform vec2 uYw;vec3 neutral(vec3 c){const float S=.8-.04,D=.15;float x=min(c.r,min(c.g,c.b)),f=x<.08?x-6.25*x*x:.04;c-=f;float p=max(c.r,max(c.g,c.b));if(p<S)return c;float d=1.-S,n=1.-d*d/(p+d-S);c*=n/p;float g=1.-1./(D*(p-n)+1.);return mix(c,vec3(n),g);}
vec3 enc(vec3 c){return mix(1.055*pow(max(c,0.),vec3(1./2.4))-.055,c*12.92,lessThan(c,vec3(.0031308)));}float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
// музей без краёв: ряды колонн уходят во все стороны и тают в мягком свете. uHl [включён, свет 0..1, пол, масштаб], uHb [центр x, z, шаг колонн, высота]
// край каждой колонны и стены сглажен по расстоянию, поэтому ступенек нет; из‑под пола пол не виден
uniform float uPxA;const vec3 FOG=vec3(.800,.815,.820);
float fogk(float t){float q=max(t,0.)/74.;return exp(-q*sqrt(q));}
float bx(float x,float w,float s){return smoothstep(w+s,w-s,abs(x));}
vec3 sky_(vec3 d){return FOG*(1.+.12*clamp(d.y*2.2,-.6,1.));}
vec3 roof(vec2 p,float s){vec2 g=abs(mod(p,16.)-8.);float m=max(g.x,g.y),q=smoothstep(5.6+s,5.0-s,m),e=smoothstep(7.4,5.3,m);return mix(vec3(.50,.515,.52)+.16*e,vec3(1.30,1.31,1.28),q);}
// отдельная стена с надписью: стоит между колонн, дальше зал продолжается
vec4 pane(vec3 o,vec3 d,float s){float zs=sign(d.z);if(zs==0.)return vec4(0.);float T=(30.*zs-o.z)/d.z;if(T<=0.)return vec4(0.);vec3 p=o+d*T;float w=max(T*uPxA*1.2,.012)+s*T*.02,c=bx(p.x,23.,w)*smoothstep(-w,w,p.y+w)*smoothstep(w,-w,p.y-12.5);if(c<.002)return vec4(0.);
float y=max(p.y,0.),k=.60+.13*clamp(y/12.5,0.,1.)-.20*exp(-y*.7);k*=1.-.08*smoothstep(10.,23.,abs(p.x));vec3 q=vec3(.985,1.,1.005)*k;if(s<.2&&uTr.z>0.){vec2 u=vec2(.5-p.x*zs/uTr.x,(p.y-uTr.y)/uTr.z);if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){u.y=u.y*.5+(zs<0.?.5:0.);float a=texture(uTx,u).a,a2=texture(uTx,u+vec2(-.0012,.004)).a;q*=1.-.34*a;q+=.13*clamp(a2-a,-1.,1.);}}
float f=fogk(T);return vec4(mix(FOG,q,f),c);}
// M: дальше этого расстояния луч уже упёрся в пол
vec3 trace(vec3 o,vec3 d,float s,int N,float near,float M,vec3 bg){float H=uHb.w;if(d.y>1e-4&&o.y<H){float ty=(H-o.y)/d.y;vec3 p=o+d*ty;bg=mix(FOG*1.05,roof(p.xz,s*2.+ty*uPxA*4.),fogk(ty));}
float A=1.;vec3 C=vec3(0.);vec2 D=d.xz;D+=vec2(equal(D,vec2(0.)))*1e-5;float dd=dot(D,D);vec4 W=pane(o,d,s);float tw=abs(30.*sign(d.z)-o.z)/max(abs(d.z),1e-5);if(tw>M+.02)W.a=0.;bool wd=W.a<=0.;
vec2 st=sign(D),c=floor(o.xz/16.)*16.+8.,inv=1./abs(D);vec2 side=(st*8.+(c-o.xz))*st*inv,dl=16.*inv;
for(int i=0;i<N;i++){float tc=dot(c-o.xz,D)/dd;vec2 e=abs(c);if(tc>near&&max(e.x,e.y)>20.&&!(abs(e.y-30.)<9.&&e.x<18.)){float ds=length(o.xz+D*tc-c),w=max(tc*uPxA*1.1,.004)+s*.55,cv=smoothstep(.70+w,.70-w,ds);if(cv>.002){float th=tc-sqrt(max(.49-ds*ds,0.)/dd);if(!wd&&th>tw){C+=A*W.a*W.rgb;A*=1.-W.a;wd=true;}float y=o.y+d.y*th;if(y<H&&th<M){vec2 n=(o.xz+D*th-c)/max(ds,.70);float k=.60+.15*dot(n,vec2(.55,.835))+.05*n.x-.20*exp(-max(y,0.)*.7)+.10*exp((y-H)*.35);k*=1.-.24*smoothstep(.50,.70,ds);vec3 q3=mix(FOG,vec3(.985,1.,1.005)*k,fogk(th));C+=A*cv*q3;A*=1.-cv;if(A<.01)break;}}}
if(side.x<side.y){side.x+=dl.x;c.x+=st.x*16.;}else{side.y+=dl.y;c.y+=st.y*16.;}}
if(!wd){C+=A*W.a*W.rgb;A*=1.-W.a;}return C+A*bg;}
vec3 hall(){vec4 q=uPi*vec4(v*2.-1.,1.,1.);vec3 d=normalize(mat3(uCw)*(q.xyz/q.w)),o=uCw[3].xyz;o=(o-vec3(uHb.x,uHl.z,uHb.y))*uHl.w;d.xz=vec2(d.x*uYw.x-d.z*uYw.y,d.x*uYw.y+d.z*uYw.x);o.xz=vec2(o.x*uYw.x-o.z*uYw.y,o.x*uYw.y+o.z*uYw.x);float nr=length(o.xz)*.8;vec3 bg=sky_(d);float M=1e6;
if(o.y>0.&&d.y<-1e-4){M=-o.y/d.y;vec3 p=o+d*M;float f=fogk(M),r=length(p.xz);vec2 fw=clamp(fwidth(p.xz),vec2(1e-4),vec2(9.)),g=abs(mod(p.xz+2.,4.)-2.);float far=smoothstep(.5,.04,max(fw.x,fw.y)),j=max(bx(g.x-2.,.007,fw.x),bx(g.y-2.,.007,fw.y));
float k=.56+.11*exp(-r*r*.0045);k*=1.-.20*j*far;k*=1.+.030*(h(floor((p.xz+2.)/4.))-.5)*far;
vec2 cc=floor(p.xz/16.)*16.+8.;if(max(abs(cc.x),abs(cc.y))>20.)k*=1.-.36*exp(-max(length(p.xz-cc)-.70,0.)*1.1);k*=1.-.26*exp(-abs(abs(p.z)-30.)*.8)*bx(p.x,23.,1.5);
vec3 rd=vec3(d.x,-d.y,d.z),rc=trace(p,rd,.5+.012*M,5,.5,1e6,sky_(rd));float F=.05+.50*pow(1.-min(1.,-d.y),5.);bg=mix(FOG,vec3(.99,1.,1.)*k*(1.-F)+rc*F*.95,f);}
vec3 c=trace(o,d,0.,9,nr,M,bg);return c.x>=0.&&c.x<9.?c:FOG;}
void main(){vec4 c=texture(t,v);float a=clamp(c.a,0.,1.);if(uHl.x>.5){vec3 b=hall();float L=uHl.y;b=mix(vec3(dot(b,vec3(.33)))*vec3(.020,.027,.036),b,L*L);vec3 k=enc(neutral(c.rgb+b*(1.-a)))+(h(gl_FragCoord.xy)-.5)/255.;o=vec4(k,1.);return;}vec3 k=neutral(c.rgb);k=enc(k)+(h(gl_FragCoord.xy)-.5)/255.;o=vec4(k,max(a,max(k.r,max(k.g,k.b))*step(a,.999)));}`;
const MIXF = 'precision highp float;in vec2 v;out vec4 o;uniform sampler2D a,b;uniform float k;void main(){o=mix(texture(a,v),texture(b,v),k);}';

/* ---------- загрузка ---------- */
const CACHE = new Map();
const hv = n => (globalThis.VKH && VKH[n]) ? '?v=' + VKH[n] : '';   // метка версии: новая модель не путается со старой из памяти браузера
const grab = (base, n) => { const k = base + n; if (!CACHE.has(k)) CACHE.set(k, Promise.all([fetch(`${base}${n}.json${hv(n)}`).then(r => r.json()), fetch(`${base}${n}.bin${hv(n)}`).then(r => r.arrayBuffer()), MeshoptDecoder.ready]).then(([j, b]) => {
  const u = new Uint8Array(b), V = new Uint8Array(j.n * 20); MeshoptDecoder.decodeVertexBuffer(V, j.n, 20, u.subarray(j.ev[0], j.ev[0] + j.ev[1]));
  const n = j.n, A = new Uint16Array(n * 4), N = new Int16Array(n * 2), M = new Uint8Array(n * 4), U = new Uint16Array(n * 2), v16 = new Uint16Array(V.buffer), i16 = new Int16Array(V.buffer); for (let i = 0; i < n; i++) { const a = i * 10; A[i * 4] = v16[a]; A[i * 4 + 1] = v16[a + 1]; A[i * 4 + 2] = v16[a + 2]; A[i * 4 + 3] = v16[a + 3]; N[i * 2] = i16[a + 4]; N[i * 2 + 1] = i16[a + 5]; const m = i * 20 + 12; M[i * 4] = V[m]; M[i * 4 + 1] = V[m + 1]; M[i * 4 + 2] = V[m + 2]; M[i * 4 + 3] = V[m + 3]; U[i * 2] = v16[a + 8]; U[i * 2 + 1] = v16[a + 9]; }
  let aQ = null; if (j.eq) { const q = new Uint8Array(n * 4); MeshoptDecoder.decodeVertexBuffer(q, n, 4, u.subarray(j.eq[0], j.eq[0] + j.eq[1])); aQ = new BufferAttribute(new Uint16Array(q.buffer), 2, true); }
  const ib = new InterleavedBuffer(A, 4), aP = new InterleavedBufferAttribute(ib, 3, 0, true), aI = new InterleavedBufferAttribute(ib, 1, 3, false), aN = new BufferAttribute(N, 2, true), aM = new BufferAttribute(M, 4, false), aU = new BufferAttribute(U, 2, true), IX = [], subs = new Map();
  const idx = l => { if (!IX[l]) { const L = j.lod[l]; IX[l] = new Uint32Array(L.n); MeshoptDecoder.decodeIndexBuffer(new Uint8Array(IX[l].buffer), L.n, 4, u.subarray(L.ei[0], L.ei[0] + L.ei[1])); } return IX[l]; };
  // только видимые детали нужного уровня: l уровень, k вид (op обычное, dc надписи, gl стекло, gh контур), on какие детали, sig метка набора
  const KD = { op: [0], dc: [2], gl: [1], gh: [0, 1] };
  const sub = (l, k, on, sig) => { const key = l + k + sig; let g = subs.get(key); if (g !== undefined) { if (subs.size > 40) { subs.delete(key); subs.set(key, g); } } else { const S = j.lod[l].seg.filter(s => KD[k].includes(s[0]) && on[s[1]]), T = S.reduce((a, s) => a + s[3], 0); if (!T) g = null; else { const I = idx(l), Q = new Uint32Array(T); let o = 0; for (const s of S) { Q.set(I.subarray(s[2], s[2] + s[3]), o); o += s[3]; } g = new BufferGeometry(); g.setAttribute('position', aP); g.setAttribute('aId', aI); g.setAttribute('aN', aN); g.setAttribute('aM', aM); g.setAttribute('aU', aU); if (aQ) g.setAttribute('aQ', aQ); g.setIndex(new BufferAttribute(Q, 1)); g.boundingSphere = new Sphere(new Vector3(), 1e6); } subs.set(key, g); if (subs.size > 90) { const [a, b] = subs.entries().next().value; subs.delete(a); if (b) { for (const n in b.attributes) b.deleteAttribute(n); b.dispose(); } } } return g; };
  return { j, sub, kinds: ['op', 'dc', 'gl'].filter(k => j.lod[0].seg.some(s => KD[k].includes(s[0]))) };
})); return CACHE.get(k); };
const CAPC = [[.30, .30, .30], [.52, .035, .018], [.40, .33, .10], [.10, .42, .42], [.62, .60, .55], [.40, .20, .09], [.62, .58, .50], [.10, .26, .30], [.016, .016, .016], [.02, .02, .02], [.42, .245, .075], [.55, .55, .53], [.05, .04, .03], [.125, .092, .066], [.24, .25, .27], [.80, .56, .20], [.62, .40, .12], [.10, .10, .11], [.16, .18, .19], [.035, .085, .045], [.08, .20, .26], [.45, .48, .50]];

// качество: rest и move, сколько точек рисуем в покое и на ходу; tex полные листы краски; N кадров света; B резких кадров сразу после остановки
export const QUAL = {
  low: { rest: 2.1e6, move: 1.1e6, tex: 0, N: 28, sh: 1024, an: 4, err: 1.5, B: 0, slow: 1, pr: 2 },
  mid: { rest: 4.2e6, move: 2.1e6, tex: 0, N: 48, sh: 2048, an: 8, err: 1, B: 3, slow: 1, pr: 2 },
  high: { rest: 8.4e6, move: 4.2e6, tex: 1, N: 64, sh: 2048, an: 8, err: 1, B: 4, slow: 1, pr: 3 },
  ultra: { rest: 34e6, move: 8.4e6, tex: 1, N: 96, sh: 4096, an: 16, err: .6, B: 4, slow: 0, pr: 3 },
  auto: { rest: 8.4e6, move: 2.6e6, tex: 1, N: 64, sh: 2048, an: 8, err: 1, B: 4, slow: 1, pr: 2, auto: 1 },
  phone: { rest: 2.6e6, move: 1.5e6, tex: 0, N: 40, sh: 1536, an: 4, err: 1, B: 0, slow: 1, pr: 2 }
};
// новый размер быстрого кадра: старую картинку переносим, чтобы не мигало
const mxCopy = (v, f) => { if (!f) return; v.Mm.uniforms.a.value = v.Mm.uniforms.b.value = f.texture; v.Mm.uniforms.k.value = 1; v.quad(v.Mm, v.fast); f.dispose(); };
export class V4 {
  constructor(el, o = {}) {
    this.el = el; this.o = o; const coarse = matchMedia('(pointer:coarse)').matches; this.lite = o.lite ?? (coarse || innerWidth < 900);
    const r = this.r = new WebGLRenderer({ antialias: false, alpha: true, powerPreference: 'high-performance', premultipliedAlpha: true }); this.Q = this.pickQ(o.quality); this.pr = o.dpr || Math.min(devicePixelRatio || 1, this.Q.pr); this.q1 = 1; r.setPixelRatio(this.pr); r.toneMapping = NoToneMapping; r.outputColorSpace = LinearSRGBColorSpace; r.autoClear = false; r.setClearColor(0, 0); r.domElement.className = 'v4c'; el.appendChild(r.domElement);
    this.s = new Scene(); this.root = new Group(); this.s.add(this.root); this.c = new PerspectiveCamera(o.fov || 26, 1, .05, 120); this.N = o.samples || this.Q.N; this.L = light(this.N);
    // отражения
    const es = new Scene(), pm = new PMREMGenerator(r); es.add(new Mesh(new SphereGeometry(50, 64, 32), new ShaderMaterial({ side: BackSide, vertexShader: 'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 p;${ENV_GLSL}void main(){gl_FragColor=vec4(envL(normalize(p)),1.);}` }))); this.envRT = pm.fromScene(es, 0, .1, 100); this.env = this.envRT.texture; pm.dispose();
    const mip = Math.log2(this.env.image[0]?.width || this.env.image.width || this.envRT.width) - 3; this.cube = `#define MAXL ${mip.toFixed(1)}\n`;
    // детали: строка 0 сдвиг и состояние, 1 подсветка, 2 [не режется, вращение, -, -]
    this.pd = new Float32Array(1024 * 5 * 4); this.pt = new DataTexture(this.pd, 1024, 5, RGBAFormat, FloatType); this.pt.minFilter = this.pt.magFilter = NearestFilter; this.names = []; this.np = 0;
    this.shade(this.Q.sh); this.sc = new OrthographicCamera(-1, 1, 1, -1, .1, 100);
    const U = this.U = { uPart: { value: this.pt }, uPl: { value: new Vector4(0, 0, 1, 99) }, uCut: { value: 0 }, envMap: { value: this.env }, uSH: { value: this.L.sh }, uLd: { value: new Vector3(0, 1, 0) }, uLc: { value: new Vector3() }, uAcc: { value: 0 }, uExp: { value: o.exp || .62 }, uSh: { value: this.sh.depthTexture }, uShM: { value: new Matrix4() }, uShT: { value: 1 / this.Q.sh }, uShN: { value: .01 }, uSoft: { value: 9 }, uTap: { value: 12 }, uCap: { value: CAPC.concat([[.3, .3, .3], [.3, .3, .3]]).slice(0, 24).map(a => new Vector3(...a)) }, uSeed: { value: 0 }, uT0: { value: null }, uT1: { value: null }, uT2: { value: null }, uD0: { value: null }, uD1: { value: null }, uTex: { value: 0 }, uDec: { value: 0 }, uTurn: { value: 0 }, uGh: { value: new Vector3(.34, .62, .82) }, uGk: { value: 1 }, uPx: { value: 1 } };
    const V0 = new Vector3(), one = () => ({ uS: { value: V0 }, uL: { value: V0 }, uAt: { value: V0 }, uBase: { value: 0 }, uAx0: { value: V0 }, uAx1: { value: V0 }, uMat: { value: [] }, uMat2: { value: [] }, uIn: { value: 0 }, uOwn: { value: 1 } });
    const mk = (st, f, e = {}) => { const m = new ShaderMaterial({ glslVersion: GLSL3, vertexShader: vert(st).replace(/^precision[^\n]*\n/, m0 => m0), fragmentShader: f.replace('MAXLOD', this.cube).replace('DETAIL', DETAIL).replace('MATDETAIL', MATD), side: DoubleSide, ...e }); const loc = one(); m.uniforms = { ...U, ...loc }; m.uniformsGroups = []; m.loc = loc; return m; };
    const pre = { premultipliedAlpha: true, transparent: true, depthWrite: false, blending: CustomBlending, blendSrc: OneFactor, blendDst: OneMinusSrcAlphaFactor };
    this.M = { depth: mk('1.', DEPTHF, { colorWrite: false }), id: mk('1.', IDF, { blending: NoBlending }), main: mk('1.', MAINF, { blending: NoBlending }), main0: mk('1.', MAIN0, { blending: NoBlending, side: FrontSide }), depth0: mk('1.', DEPTH0, { colorWrite: false, side: FrontSide }), glass: mk('1.', GLASSF, pre), ghost: mk('2.', GHOSTF, { transparent: true, depthWrite: false, blending: CustomBlending, blendSrc: OneFactor, blendDst: OneFactor }) };
    const fg = this.fg = new InstancedBufferGeometry(), pl = new PlaneGeometry(1, 1); fg.setAttribute('position', pl.attributes.position); fg.setAttribute('uv', pl.attributes.uv); fg.setIndex(pl.index); this.fa = {}; for (const [k, n] of [['iP', 3], ['iA', 3], ['iC', 4], ['iK', 4]]) { this.fa[k] = new Float32Array(600 * n); fg.setAttribute(k, new InstancedBufferAttribute(this.fa[k], n)); } fg.instanceCount = 0; const fm = this.fm = new Mesh(fg, new ShaderMaterial({ glslVersion: GLSL3, vertexShader: FXV, fragmentShader: FXF, uniforms: { uExp: U.uExp }, side: DoubleSide, ...pre })); fm.frustumCulled = false; this.fs = new Scene(); this.fs.add(fm);
    this.qs = new Scene(); this.qc = new OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new Mesh(new PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.qs.add(this.q); const qm = (f, u) => new ShaderMaterial({ glslVersion: GLSL3, vertexShader: QV, fragmentShader: f, uniforms: u, depthTest: false, depthWrite: false, blending: NoBlending }); this.Mo = qm(OUTF, { t: { value: null }, uTx: { value: null }, uDim: { value: 0 }, uPi: { value: new Matrix4() }, uCw: { value: new Matrix4() }, uHl: { value: new Vector4(0, 1, 0, 1) }, uHb: { value: new Vector4(0, 0, 30, 15) }, uTr: { value: new Vector3() }, uYw: { value: new Vector2(1, 0) }, uPxA: { value: .001 } }); this.lt = 1; this.Mm = qm(MIXF, { a: { value: null }, b: { value: null }, k: { value: 1 } });
    this.idt = new WebGLRenderTarget(1, 1); this.parts = {}; this.G = []; this.n = 0; this.need = 3; this.stamp = 0; this.next = 0; this.quiet = 0; this.ema = 16; this.fc = 0; this.alive = true; this.vis = true;
    const k = this.k = new OrbitControls(this.c, r.domElement); k.enableDamping = true; k.dampingFactor = .085; k.rotateSpeed = .8; k.zoomSpeed = .9; k.enablePan = false; k.minPolarAngle = .05; k.maxPolarAngle = Math.PI - .05; k.addEventListener('change', () => this.dirty()); k.addEventListener('start', () => { this.fly = null; o.on && o.on('start'); });
    if (coarse) r.domElement.style.touchAction = 'pan-y';
    let dx, dy, dt; const cv = r.domElement; cv.addEventListener('pointerdown', e => { dx = e.clientX; dy = e.clientY; dt = performance.now(); }); cv.addEventListener('pointerup', e => { if (Math.hypot(e.clientX - dx, e.clientY - dy) < 7 && performance.now() - dt < 450) { const b = cv.getBoundingClientRect(); o.on && o.on('pick', this.pick(e.clientX - b.left, e.clientY - b.top)); } });
    cv.addEventListener('webglcontextlost', e => { e.preventDefault(); this.lost = 1; }); cv.addEventListener('webglcontextrestored', () => { this.lost = 0; this.dirty(); });
    // пока человек водит мышью или печатает, дорисовка ждёт: кнопкам видеокарта нужнее
    this.hush = () => { this.quiet = performance.now(); }; this.hv = ['pointermove', 'pointerdown', 'wheel', 'keydown', 'scroll', 'touchstart']; for (const n of this.hv) addEventListener(n, this.hush, { passive: true, capture: true });
    this.ro = new ResizeObserver(() => this.size()); this.ro.observe(el); this.io = new IntersectionObserver(q => { this.vis = q[0].isIntersecting; this.dirty(); }); this.io.observe(el); this.size(); this.loop = this.loop.bind(this); if (!o.manual) requestAnimationFrame(this.loop);
  }
  pickQ(n) { return QUAL[n === 'auto' && this.lite ? 'phone' : n] || QUAL[this.lite ? 'phone' : 'auto']; }
  shade(SZ) { if (this.sh) { this.sh.depthTexture.dispose(); this.sh.dispose(); } const s = this.sh = new WebGLRenderTarget(SZ, SZ, { depthBuffer: true }), d = s.depthTexture = new DepthTexture(SZ, SZ, UnsignedIntType); d.format = DepthFormat; d.compareFunction = LessEqualCompare; d.minFilter = d.magFilter = LinearFilter; }
  // сменить качество на ходу
  quality(n) { const Q = this.Q = this.pickQ(n); this.pr = this.o.dpr || Math.min(devicePixelRatio || 1, Q.pr); this.q1 = 1; this.kr = 1; this.mv = 0; this.cost = 0; this.top = 0; this.fc = 0; this.ema = 16; this.sy = null; if (this.N !== Q.N) { this.N = Q.N; this.L = light(Q.N); this.U.uSH.value = this.L.sh; } if (this.sh.width !== Q.sh) { this.U.uSh.value = null; this.shade(Q.sh); } for (const k of ['uT0', 'uT1', 'uT2', 'uD0', 'uD1']) { const x = this.U[k].value; if (x && x.anisotropy !== Q.an) { x.anisotropy = Q.an; x.needsUpdate = true; } } this.size(); }
  // сколько кадров до готовой картинки
  get last() { return Math.min(this.N, this.top || this.N) + this.B; }
  dirty() { this.need = 2; this.n = 0; this.stamp++; }
  size(q) {
    const w = this.el.clientWidth, h = this.el.clientHeight; if (!w || !h) return; const r = this.r, cap = Math.sqrt(this.Q.rest * (this.kr || 1) / (w * h)); r.setPixelRatio(Math.min(this.pr, cap)); r.setSize(w, h, false); this.c.aspect = w / h; this.view(); const W = r.domElement.width, H = r.domElement.height;
    this.B = this.Q.B; for (const a of ['rs', 'rb', 'rc', 'rd']) { this[a] && this[a].dispose(); this[a] = null; if (a !== 'rd' || this.B) this[a] = new WebGLRenderTarget(W, H, { type: HalfFloatType, depthBuffer: a === 'rs', minFilter: LinearFilter, magFilter: LinearFilter, generateMipmaps: false }); } this.small(); this.dirty(); this.o.on && this.o.on('size');
  }
  // кадр для движения: сколько точек, решает качество; «Авто» подбирает по видеокарте
  small() { const W = this.r.domElement.width, H = this.r.domElement.height, k = Math.min(1, Math.sqrt((this.mv || this.Q.move) / (W * H))) * this.q1, x = Math.max(2, Math.round(W * k)), y = Math.max(2, Math.round(H * k)); this.ra && this.ra.dispose(); this.fast && this.fast.dispose(); const o = { type: HalfFloatType, minFilter: LinearFilter, magFilter: LinearFilter, generateMipmaps: false }; this.ra = new WebGLRenderTarget(x, y, { ...o, samples: 4, depthBuffer: true }); this.fast = new WebGLRenderTarget(x, y, { ...o, depthBuffer: false }); }
  // сдвиг картинки, чтобы модель не пряталась под карточками; jx, jy дрожат на долю точки, пока картинка дорисовывается
  view(jx = 0, jy = 0) { const w = this.el.clientWidth, h = this.el.clientHeight, x = this.px || 0, y = this.py || 0; if (x || y || jx || jy) this.c.setViewOffset(w, h, x + jx, y + jy, w, h); else this.c.clearViewOffset(); if (this.mid) { const d = this.c.position.distanceTo(this.mid), r = this.c.position.distanceTo(this.k.target); this.c.near = Math.max(.02, r * .05, d - this.Rm * 1.9); this.c.far = d + this.Rm * 3; } this.c.updateProjectionMatrix(); }
  pad(x = 0, y = 0) { this.px = x; this.py = y; this.view(); this.dirty(); }
  /* --- группы деталей --- */
  async add(base, n, o = {}) {
    const d = await grab(base, n); if (!this.alive) return null; const j = d.j, g = { n, base: this.np, parts: {}, ms: [], at: new Vector3(...(o.at || [0, 0, 0])), tag: o.tag || n, o, j }; if (o.reuse) g.base = o.reuse.base; else this.np += j.parts.length;
    j.parts.forEach((p, i) => { const q = g.parts[p] = { p, i: g.base + i, g, box: j.box[i] || j.box[p], st: 1, off: new Vector3(), pts: (j.pts || {})[p] || null }; this.names[g.base + i] = q; const a = (g.base + i) * 4; this.pd[a + 3] = 1; });
    const ax = o.axis || [[0, 0, 0], [1, 0, 0]], L = { uS: new Vector3(...j.size), uL: new Vector3(...j.lo), uAt: g.at, uBase: g.base, uAx0: new Vector3(...ax[0]), uAx1: new Vector3(...ax[1]).normalize(), uMat: j.mats.map(m => new Vector4(m[1], m[2], m[3], m[4])), uMat2: j.mats.map(m => new Vector2(m[5], /^(white|railp)/.test(m[0]) ? 1 : 0)), uIn: o.inner ? 1 : 0, uOwn: o.own === false ? 0 : 1 }; while (L.uMat.length < 80) { L.uMat.push(L.uMat[0]); L.uMat2.push(L.uMat2[0]); }
    g.L = L; g.d = d; g.m = {}; g.mid = new Vector3(...j.lo).addScaledVector(new Vector3(...j.size), .5); g.rad = Math.hypot(...j.size) / 2;
    for (const k of [...d.kinds, 'gh']) { const m = new Mesh(d.sub(0, 'op', [], '') || new BufferGeometry(), this.M.main); m.frustumCulled = false; m.renderOrder = o.inner ? 1 : 0; m.onBeforeRender = (_, s, c, q, mat) => { const l = mat.loc; if (!l) return; for (const x in L) l[x].value = L[x]; mat.uniformsNeedUpdate = true; }; this.root.add(m); g.m[k] = m; }
    this.sets(g); this.G.push(g); this.pt.needsUpdate = true; this.dirty(); return g;
  }
  // деталь целиком на срезанной стороне: её не рисуем
  gone(q) { const U = this.U; if (U.uCut.value < .5 || !q.box || this.pd[(2048 + q.i) * 4] > .5) return false; return q.box[0][2] + q.g.at.z + Math.min(0, q.off.z) > U.uPl.value.w + .002; }
  // какие детали группы рисовать: сплошные и контуром
  sets(g) { const n = g.j.parts.length, a = new Uint8Array(n), b = new Uint8Array(n); let s = 0, h = 0; for (const p in g.parts) { const q = g.parts[p], i = q.i - g.base; if (q.st === 1) { if (this.gone(q)) continue; a[i] = s = 1; } else if (q.st === 2) b[i] = h = 1; } g.solid = s; g.ghost = h; g.v1 = a; g.v2 = b; g.s1 = a.join(''); g.s2 = b.join(''); }
  // белый зал: x, z где стоит машина, y пол, s масштаб (мелкое оружие стоит в таком же зале, только ближе), tx картинка надписи на стене
  hall(o) { const u = this.Mo.uniforms; u.uHl.value.x = o ? 1 : 0; if (o) { u.uHl.value.z = o.y; u.uHl.value.w = o.s || 1; u.uHb.value.set(o.x, o.z || 0, o.w || 30, o.h || 18); u.uYw.value.set(Math.cos(o.yaw || 0), Math.sin(o.yaw || 0)); if (o.tx) { const x = new CanvasTexture(o.tx); x.anisotropy = 8; x.generateMipmaps = true; x.minFilter = LinearMipmapLinearFilter; x.premultiplyAlpha = false; u.uTx.value = x; u.uTr.value.set(o.tw, o.ty, o.tw * o.tx.height / o.tx.width / 2); } } this.dirty(); }
  // свет в зале: 1 горит, 0 погас
  glow(k, now) { this.lt = k; if (now) this.Mo.uniforms.uHl.value.y = k; this.dirty(); }
  // fl: ниже этой высоты камера не опускается (машина стоит на полу)
  // подставка (bare: без неё, только тень на полу): x, z место, y1 низ машины, y0 пол, r стойка, R основание, F пятно пола
  stand(o) {
    if (this.std) { this.std.s.traverse(m => m.geometry && m.geometry.dispose()); this.std = null; } if (!o) return this.dirty(); const { x, z = 0, y1, y0, r, R, F } = o, s = new Scene(), fade = { value: 1 }, h = y1 - y0, t = o.T || R * .062, P = L => new LatheGeometry(L.map(p => new Vector2(p[0], p[1])), 96);
    const put = (g, c, k, floor) => { const m = new ShaderMaterial({ glslVersion: GLSL3, vertexShader: STV, fragmentShader: STF.replace('MAXLOD', this.cube), side: DoubleSide, premultipliedAlpha: true, transparent: true, depthWrite: !floor, blending: CustomBlending, blendSrc: OneFactor, blendDst: OneMinusSrcAlphaFactor }); m.uniforms = { ...this.U, uSm: { value: new Vector4(...c) }, uSk: { value: new Vector4(...k) }, uFade: fade, uE0: { value: this.L.e0 } }; const q = new Mesh(g, m); q.position.set(x, y0, z); q.frustumCulled = false; q.renderOrder = floor ? 2 : 1; s.add(q); };
    if (!o.bare) {
    // белый круглый подиум: верх с делениями, блестящий ободок, под ним тёмная щель, чтобы плита будто парила
    put(P([[0, t * .985], [R * .965, t * .985], [R * .974, t * .975], [R * .978, t * .95]]), [.38, .38, .377, .36], [0, 1, 0, R]); put(P([[R * .978, t * .95], [R * .981, t * .99], [R * .990, t], [R * .997, t * .97], [R, t * .92], [R, t * .87]]), [.80, .80, .81, .14], [1, 0, 0, R]);
    put(P([[R, t * .87], [R * .996, t * .84], [R * .994, t * .30], [R * .985, t * .22], [R * .93, t * .20]]), [.36, .36, .357, .42], [0, 1, 0, R]); put(P([[R * .93, t * .20], [R * .925, 0]]), [.03, .03, .035, .8], [0, 0, 0, R]);
    put(P([[r * 3.1, t * .98], [r * 3.1, t * 1.25], [r * 2.9, t * 1.45], [r * 1.5, t * 1.62], [r * 1.16, t * 2.1], [r * 1.02, t * 3.2], [r, h * .5], [r, h - r * 2.6], [r * 1.5, h - r * 1.9], [r * 1.9, h - r * .9], [r * 1.9, h + r * .5], [0, h + r * .5]]), [.80, .80, .81, .09], [1, 0, 0, R]);
    }
    const f = new CircleGeometry(F, 64); f.rotateX(-Math.PI / 2); put(f, [.036, .041, .048, .42], [0, 2, F, o.bare ? .001 : R], 1); this.std = { s, fade, y0, on: 1, o }; this.dirty();
  }
  drop(g) { for (const k in g.m) this.root.remove(g.m[k]); this.G = this.G.filter(q => q !== g); this.dirty(); }
  // состояние детали: 0 нет, 1 есть, 2 стеклянный контур
  state(f) { for (const q of this.names) if (q) { q.st = f(q); this.pd[q.i * 4 + 3] = q.st; } for (const g of this.G) this.sets(g); this.pt.needsUpdate = true; this.dirty(); }
  tint(f) { for (const q of this.names) if (q) { const t = f(q), a = (1024 + q.i) * 4; this.pd.set(t || [0, 0, 0, 0], a); } this.pt.needsUpdate = true; this.dirty(); }
  flag(f) { for (const q of this.names) if (q) this.pd.set(f(q), (2048 + q.i) * 4); this.pt.needsUpdate = true; this.dirty(); }
  move(f) { for (const q of this.names) if (q) { const v = f(q); q.off.set(...(v || [0, 0, 0])); this.pd.set([q.off.x, q.off.y, q.off.z], q.i * 4); } this.pt.needsUpdate = true; this.dirty(); }
  // огни (k + 10: видно сквозь стенки): [{p, a вытянуть вдоль, s размер, c цвет, o сила, k вид: 0 свечение, 1 дым, 2 пламя, 3 луч, 4 вспышка, r зерно, w поворот}]
  fire(L) { const f = this.fa, n = Math.min(600, L.length); for (let i = 0; i < n; i++) { const q = L[i]; f.iP.set(q.p, i * 3); f.iA.set(q.a || [0, 0, 0], i * 3); f.iC.set([q.c[0], q.c[1], q.c[2], q.o], i * 4); f.iK.set([q.s, q.k || 0, q.r || 0, q.w || 0], i * 4); } this.fg.instanceCount = n; for (const k in f) this.fg.attributes[k].needsUpdate = true; this.dirty(); }
  // поворот детали: [точка x,y,z], [ось], угол в радианах
  turn(q, c, ax, a) { this.pd.set([c[0], c[1], c[2], a], (3072 + q.i) * 4); this.pd.set([ax[0], ax[1], ax[2], 0], (4096 + q.i) * 4); this.pt.needsUpdate = true; this.dirty(); }
  straight() { this.pd.fill(0, 3072 * 4); this.pt.needsUpdate = true; this.dirty(); }
  cut(z) { this.U.uCut.value = z == null ? 0 : 1; if (z != null) this.U.uPl.value.set(0, 0, 1, z); for (const g of this.G) this.sets(g); this.dirty(); }
  center(q) { const b = q.box; if (!b) return new Vector3(); return new Vector3((b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2, (b[0][2] + b[1][2]) / 2).add(q.off).add(q.g.at); }
  tex(t) { const U = this.U; for (const k in t) { const x = t[k]; x.anisotropy = this.Q.an; x.flipY = false; x.wrapS = x.wrapT = ClampToEdgeWrapping; x.minFilter = LinearMipmapLinearFilter; U[k].value = x; } if (t.uT0) U.uTex.value = 1; if (t.uT2) U.uDec.value = 1; this.dirty(); }
  /* --- кадр --- */
  // e: на сколько метров форма может отличаться в этом месте
  lod(g, e) { let l = 0; const L = g.j.lod; while (l + 1 < L.length && L[l + 1].e <= e) l++; return l; }
  pass(mat, kinds, err) { for (const g of this.G) { let l = -1; for (const k in g.m) { const m = g.m[k], on = k === 'gh' ? g.ghost : g.solid; m.visible = false; if (!on || !kinds.includes(k)) continue; if (l < 0) l = this.lod(g, err(g)); const q = g.d.sub(l, k, k === 'gh' ? g.v2 : g.v1, k === 'gh' ? g.s2 : g.s1); if (!q) continue; m.geometry = q; m.material = mat; m.visible = true; } } }
  // точка экрана в метрах у ближнего края группы
  near(H, k) { const f = 2 * Math.tan(this.c.fov * Math.PI / 360) / H * k, c = this.c.position, p = new Vector3(); return g => Math.max(.05, p.copy(g.mid).add(g.at).distanceTo(c) - g.rad) * f * this.Q.err * (g.o.show ? 1.8 : 1); }
  shadow(d) { const c = this.sc, D = this.c.position.distanceTo(this.k.target), Rx = this.Rm || 9, R0 = Math.min(Rx, Math.max(1.1, D * .42)), R = Math.min(Rx, Math.pow(1.35, Math.ceil(Math.log(R0) / Math.log(1.35)))), tg = R < Rx * .9 ? this.k.target : this.mid || this.k.target, sn = R / 6, t = R < Rx * .9 ? new Vector3(Math.round(tg.x / sn) * sn, Math.round(tg.y / sn) * sn, Math.round(tg.z / sn) * sn) : tg; c.left = c.bottom = -R; c.right = c.top = R; c.near = .1; c.far = 60; c.position.copy(t).addScaledVector(d, 30); c.up.set(Math.abs(d.y) > .95 ? 1 : 0, Math.abs(d.y) > .95 ? 0 : 1, 0); c.lookAt(t); c.updateProjectionMatrix(); c.updateMatrixWorld(); const r = this.r; r.setRenderTarget(this.sh); r.clear(); const cut = this.U.uCut.value > .5; this.U.uShN.value = R / this.sh.width * (this.lite ? 5 : 2.8) + .0012; const e = this.U.uShN.value * .42, lim = cut ? .0051 : 1; this.pass(cut ? this.M.depth : this.M.depth0, ['op'], () => Math.min(lim, e)); r.render(this.s, c); this.U.uShM.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse); this.U.uShT.value = 1 / this.sh.width; }
  draw(final) {
    const r = this.r, U = this.U, B = this.B, i0 = this.n, n = Math.max(0, i0 - B), full = i0 > 0, acc = n > 0, k = this.L; U.uSh.value = null; const l = acc ? k.dirs[(n - 1) % k.dirs.length] : k.key; U.uAcc.value = acc ? 1 : 0; U.uLd.value.copy(l.d); U.uLc.value.copy(l.c); U.uSoft.value = acc ? 0 : 8; U.uTap.value = this.lite ? 8 : 10; U.uSeed.value = i0; this.shadow(l.d); U.uSh.value = this.sh.depthTexture;
    if (full) { const a = (i0 * .7548776662) % 1, b = (i0 * .5698402909) % 1; this.view((a - .5) / r.getPixelRatio() , (b - .5) / r.getPixelRatio()); } else this.view(); U.uPx.value = r.getPixelRatio();
    const to = full ? this.rs : this.ra, M = this.M, cut = U.uCut.value > .5, er0 = this.near(to.height, full ? .7 : .9), err = cut ? g => g.o.arm ? er0(g) : Math.min(g.o.inner ? .0055 : .0016, er0(g)) : er0; r.setRenderTarget(to); r.clear(); if (cut) { this.pass(M.main, ['op', 'dc'], err); r.render(this.s, this.c); } else { this.pass(M.main0, ['op'], err); r.render(this.s, this.c); this.pass(M.main, ['dc'], err); r.render(this.s, this.c); }
    if (this.std && this.std.on) { const d = this.c.position, e = (d.y - this.std.y0) / Math.max(.1, Math.hypot(d.x - this.std.o.x, d.z)); this.std.fade.value = ss(.0, .07, e); if (e > 0) r.render(this.std.s, this.c); }
    this.pass(M.glass, ['gl'], err); r.render(this.s, this.c); if (this.G.some(g => g.ghost)) { this.pass(M.ghost, ['gh'], this.near(to.height, 1.4)); r.render(this.s, this.c); }
    if (this.fg.instanceCount) r.render(this.fs, this.c);
    const mx = (a, b, q, o) => { this.Mm.uniforms.a.value = a.texture; this.Mm.uniforms.b.value = b.texture; this.Mm.uniforms.k.value = q; this.quad(this.Mm, o); };
    let t;
    if (!full) { mx(this.ra, this.ra, 1, this.fast); t = this.ra.texture; }
    else {
      mx(this.rb, to, 1 / (acc ? n : i0), this.rc); [this.rb, this.rc] = [this.rc, this.rb]; t = this.rb.texture;
      if (!acc) { if (i0 === B) mx(this.rb, this.rb, 1, this.rd); if (i0 < B) { mx(this.fast, this.rb, i0 / B, this.rc); t = this.rc.texture; } }   // резкость появляется сразу
      else if (n < 28 && !final) { const q = n / 28; mx(B ? this.rd : this.fast, this.rb, q * q * (3 - 2 * q), this.rc); t = this.rc.texture; }   // первые кадры света шумные: подмешиваем резкий
    }
    if (full) this.view(); const mo = this.Mo.uniforms; mo.t.value = t; mo.uPi.value.copy(this.c.projectionMatrixInverse); mo.uCw.value.copy(this.c.matrixWorld); mo.uPxA.value = 2 / (this.c.projectionMatrix.elements[5] * Math.max(200, this.r.domElement.height)); this.quad(this.Mo, null); this.n++;
  }
  quad(m, t) { this.q.material = m; this.r.setRenderTarget(t); if (!t) this.r.clear(); this.r.render(this.qs, this.qc); }
  loop(t) {
    if (!this.alive) return; requestAnimationFrame(this.loop); if (!this.vis || this.lost || document.hidden || !this.ra) return; const raw = Math.min(100, t - (this.t || t)), dt = Math.min(.05, raw / 1000); this.t = t;
    if (this.fly) { const f = this.fly; f.t = Math.min(1, f.t + dt / f.d); const e = f.t < .5 ? 4 * f.t ** 3 : 1 - (-2 * f.t + 2) ** 3 / 2; this.k.target.lerpVectors(f.t0, f.t1, e); this.place(f.a0 + f.da * e, f.e0 + (f.e1 - f.e0) * e, f.r0 * (f.r1 / f.r0) ** e); this.dirty(); if (f.t >= 1) { this.fly = null; f.ok && f.ok(); } }
    { const u = this.Mo.uniforms.uHl.value; if (u.y !== this.lt) { const d = this.lt - u.y, e = Math.sign(d) * dt * 1.7; u.y = Math.abs(d) <= Math.abs(e) ? this.lt : u.y + e; this.dirty(); } }
    if (this.tick && this.tick(dt)) this.dirty(); { const f = this.fl, y = this.k.target.y; this.k.maxPolarAngle = f == null ? Math.PI - .05 : Math.acos(Math.max(-.98, Math.min(.98, (f - y) / Math.max(.1, this.c.position.distanceTo(this.k.target))))); } this.k.update();
    const now = performance.now(), gl = this.r.getContext();
    // не успеваем в движении: кадр помельче. Раз понизили, до смены окна не прыгаем туда‑сюда
    if (this.need > 0) { this.ema += (raw - this.ema) * .12; if (++this.fc > 14 && this.Q.slow && this.ema > 25 && this.q1 > .5) { this.q1 *= .82; this.small(); this.fc = 0; this.ema = 16; } } else { this.fc = 0; this.ema = 16; }
    if (this.need > 0) { this.need--; this.n = 0; this.draw(); this.o.on && this.o.on('frame'); this.rest = t; this.asked = 0; } else if (!this.asked && t - this.rest > 160) { this.asked = 1; this.o.on && this.o.on('rest'); }
    else if (this.sy) {   // ждём, пока видеокарта закончит прошлый кадр, и даём ей передохнуть
      if (gl.getSyncParameter(this.sy, gl.SYNC_STATUS) === gl.SIGNALED) { gl.deleteSync(this.sy); this.sy = null; const d = now - this.sa; this.cost = this.cost ? this.cost * .7 + d * .3 : d; this.next = now + (d > 10 ? Math.min(120, d * .8) : 0); if (this.n > 3) this.top = this.Q.slow ? this.cost > 60 ? 18 : this.cost > 34 ? 30 : this.N : this.N; if (this.Q.auto) this.fit(); }
    } else if (this.n <= this.last && t - this.rest > (this.n <= this.B ? 60 : 90) && now >= this.next && now - this.quiet > (this.n <= this.B || this.cost && this.cost < 12 ? 0 : 220)) { this.sa = now; this.draw(); this.sy = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); gl.flush(); if (this.n === this.last) this.o.on && this.o.on('still'); }
  }
  // «Авто»: по цене кадра покоя решаем, сколько точек потянет движение и не много ли их в покое
  fit() {
    if (this.n < this.B + 6 || this.mv && Math.abs(Math.log(this.cost / this.mc)) < .5) return; const W = this.r.domElement.width, H = this.r.domElement.height, c = this.mc = this.cost, m = Math.max(1.6e6, Math.min(8.4e6, W * H * 8 / c)), was = this.mv || this.Q.move; this.mv = m;
    if (c > 70 && (this.kr || 1) > .4) { this.kr = Math.max(.4, (this.kr || 1) * Math.max(.5, 55 / c)); this.mv = 0; this.cost = 0; this.size(); } else if (Math.abs(Math.log(m / was)) > .2 && this.q1 === 1) { const f = this.fast; this.fast = null; this.small(); mxCopy(this, f); }
  }
  // для проверки: сразу готовая картинка
  still(N = this.N) { this.n = 0; N += this.B; for (let i = 0; i <= N; i++) this.draw(i === N); }
  /* --- камера --- */
  dir(a, e) { a *= Math.PI / 180; e *= Math.PI / 180; return new Vector3(-Math.cos(a) * Math.cos(e), Math.sin(e), Math.sin(a) * Math.cos(e)); }   // 0 нос, 90 левый борт
  angles() { const v = this.c.position.clone().sub(this.k.target), r = v.length(); return { a: Math.atan2(v.z, -v.x) * 180 / Math.PI, e: Math.asin(v.y / r) * 180 / Math.PI, r }; }
  place(a, e, r) { if (this.fl != null) e = Math.max(e, Math.asin(Math.max(-1, Math.min(1, (this.fl - this.k.target.y) / r))) * 180 / Math.PI); this.c.position.copy(this.k.target).add(this.dir(a, Math.max(-88, Math.min(88, e))).multiplyScalar(r)); this.c.lookAt(this.k.target); }
  look(t, a, e, r, d = 0, ok) { const n = this.angles(), T = t.isVector3 ? t : new Vector3(...t); if (!d) { this.k.target.copy(T); this.place(a, e, r); this.k.update(); this.dirty(); return ok && ok(); } let da = ((a - n.a) % 360 + 540) % 360 - 180; this.fly = { t: 0, d, t0: this.k.target.clone(), t1: T, a0: n.a, da, e0: n.e, e1: e, r0: n.r, r1: r, ok }; }
  // расстояние, с которого машина помещается при любом повороте
  bounds(lo, hi) { this.lo = new Vector3(...lo); this.hi = new Vector3(...hi); this.mid = this.lo.clone().add(this.hi).multiplyScalar(.5); this.Rm = this.hi.distanceTo(this.lo) / 2 * 1.02; }
  fitAt(pts, m, a, e) { return this.fitR(pts, m, [a], [e]); }
  fitR(pts, m = 1.04, As = Array.from({ length: 24 }, (_, i) => i * 15), Es = [-15, 0, 18, 32]) { const ty = Math.tan(this.c.fov * Math.PI / 360), w = this.el.clientWidth, h = this.el.clientHeight, tx = ty * (w - 2 * Math.abs(this.px || 0)) / h, ty2 = ty * (h - 2 * Math.abs(this.py || 0) - 2 * (this.tm || 0)) / h; let R = 0; for (const a of As) for (const e of Es) { const f = this.dir(a, e).negate(), rt = new Vector3(0, 1, 0).cross(f).normalize(), up = f.clone().cross(rt); for (const p of pts) { const d = p.clone().sub(this.mid), z = d.dot(f); R = Math.max(R, Math.abs(d.dot(rt)) * m / tx - z, Math.abs(d.dot(up)) * m / ty2 - z); } } return R; }
  probe(x, y) { const r = this.r, w = this.el.clientWidth, h = this.el.clientHeight; this.c.setViewOffset(w, h, (this.px || 0) + x - .5, (this.py || 0) + y - .5, 1, 1); this.c.updateProjectionMatrix(); r.setRenderTarget(this.idt); r.clear(); this.pass(this.M.id, ['op', 'gl'], this.near(h, 1)); r.render(this.s, this.c); const b = new Uint8Array(4); r.readRenderTargetPixels(this.idt, 0, 0, 1, 1, b); this.view(); const i = b[0] + b[1] * 256 - 1; return i >= 0 ? this.names[i] : null; }
  // карта деталей всего кадра одним проходом: для подписей
  async ids() { const r = this.r, w = this.el.clientWidth, h = this.el.clientHeight, k = Math.min(1, 640 / Math.max(w, h)), W = Math.max(2, Math.round(w * k)), H = Math.max(2, Math.round(h * k)); if (!this.idf) this.idf = new WebGLRenderTarget(W, H, { minFilter: NearestFilter, magFilter: NearestFilter }); else if (this.idf.width !== W || this.idf.height !== H) this.idf.setSize(W, H); this.view(); r.setRenderTarget(this.idf); r.clear(); this.pass(this.M.id, ['op', 'gl'], this.near(H, 1)); r.render(this.s, this.c); r.setRenderTarget(null); const b = new Uint8Array(W * H * 4); await r.readRenderTargetPixelsAsync(this.idf, 0, 0, W, H, b); this.raw = { b, W, H }; return (x, y) => { const X = Math.min(W - 1, Math.max(0, Math.floor(x * k))), Y = Math.min(H - 1, Math.max(0, H - 1 - Math.floor(y * k))); let best = null; for (const [i, j] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = (Math.min(H - 1, Math.max(0, Y + j)) * W + Math.min(W - 1, Math.max(0, X + i))) * 4, q = b[a] + b[a + 1] * 256 - 1; if (q >= 0 && !best) best = []; if (q >= 0) best.push(this.names[q]); } return best; }; }
  pick(x, y) { const q = this.probe(x, y); this.dirty(); return q; }
  project(v) { const p = v.clone().project(this.c), w = this.el.clientWidth, h = this.el.clientHeight; return [(p.x + 1) / 2 * w, (1 - p.y) / 2 * h, p.z]; }
  stop() { this.alive = false; this.ro.disconnect(); this.io.disconnect(); this.k.dispose(); for (const n of this.hv) removeEventListener(n, this.hush, { capture: true }); for (const a of ['ra', 'rs', 'rb', 'rc', 'rd', 'fast', 'sh', 'idt', 'idf']) this[a] && this[a].dispose(); this.std && this.stand(null); this.r.dispose(); this.r.domElement.remove(); }
}
V4.prototype.vec = a => new Vector3(...a);
V4.TL = TextureLoader;
const DETAIL = `float px=max(length(dFdx(P)),length(dFdy(P))),aa=max(px*.75,.0002),ln=d.r*.016,po=px0(),hv,hs;
float li=(1.-smoothstep(.0014-aa*.6,.0014+aa,ln))*clamp(.0062/px,0.,1.),rx=riv(d.g*.032,ln,vO.x,px,hv),rs=riv(d.b*.032,ln,vQ,px,hs);if(d.g>.97)rx=hv=0.;if(d.b>.97)rs=hs=0.;float rv=max(rx,rs);
float gr=n3(vO*7.),fi=nv(vO,po,vec3(60.,420.,420.)),pe=nf(vO,po,620.);ro=.54+.16*(gr-.5)+.10*(fi-.5)+.08*(pe-.5);me=0.;
float le=smoothstep(.0085,.0015,ln),cz=n3(vO*vec3(46.,62.,62.))*.62+nf(vO,po,170.)*.38,ag=n3(vO*vec3(1.7,2.1,2.1)),br=smoothstep(.0,.03,cz-(.93-.235*le*smoothstep(.45,.75,ag)))*(1.-li);
c*=.955+.09*nf(vO,po,95.);c*=1.-.80*li;c*=1.-rv;c=mix(c,vec3(.27,.28,.27),br*.55);ro=mix(ro,.42,br);me=br*.6;ro+=.18*li;
if(px<.0045){float wv=n3(vO*vec3(5.2,6.5,6.5));N=bump(P,N,((-.0012*li+.00045*max(hv,hs))*(1.-smoothstep(.0024,.0045,px))+.0011*wv*(1.-smoothstep(.003,.0045,px))));}`;
const MATD = `if(uMat2[vI.y].y>.5){float a=n3(vO*vec3(2.6,15.,15.)),b=nv(vO,px,vec3(24.,70.,70.)),q=smoothstep(.62,1.05,a*.75+b*.42);c*=mix(vec3(1.),vec3(.86,.835,.79),q*.30);ro+=.08*q;c*=.975+.03*n3(vO*vec3(1.3,5.,5.));}{float w=nf(vO,px,900.);c*=.95+.10*w;}`;
