"use strict";
/* «Духless» · проба клуба VOODOO, вариант Б (15.12): тот же зал, что в варианте А (геометрия, люди, камера, свет и время —
   из vud_scene.py, выгрузка vud_export.py), но в нашем конвейере на three.js: материалы PBR, прожекторы и лампы с мягкими тенями,
   отражение пола — зеркальным проходом, дымка и лучи — шейдером по глубине, лучи сцены сквозь толпу, пыль, блум, резкость, зерно.
   Данные — /a/ (P10A=<папка выгрузки>):  P10A=<папка> N=240 NW=4 node render.mjs vud/vudB - out.mp4 */
const T3 = THREE, WW = 1080, HH = 1920;
let R, GL, SCN, CAM, CAMM, GD, FR, ATL, LEDC, LEDT, DUST, GMAT, VMAT, CMAT, FMAT, QUAD, QCAM, BLOOM;
const PART = {}, LT = {}, RT = {};
const KIND = {0: [.62, 0, 0], 1: [.5, 0, .36], 2: [.92, 0, .48], 3: [.24, .35, 0], 4: [.95, 0, .16], 5: [.2, 0, 0], 6: [.88, 0, .31], 7: [.42, 0, 0], 8: [.4, 0, .06]};
const NOISE = `
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`;

function stdMat(k, tex, floorE) {
  const [ro, me, gr] = KIND[k] || KIND[0];
  const m = new T3.MeshStandardMaterial({vertexColors: true, roughness: floorE ? .78 : ro, metalness: me, side: T3.DoubleSide, map: tex ? ATL : null});
  m.onBeforeCompile = sh => {
    sh.uniforms.uGrain = {value: floorE ? .3 : gr};
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;')
      .replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWP=(modelMatrix*vec4(transformed,1.)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;\nuniform float uGrain;' + NOISE)
      .replace('#include <color_fragment>', `#include <color_fragment>
        float gA=vn(vWP*41.)-.5, gB=vn(vWP*3.3+7.)-.5;
        diffuseColor.rgb*=1.+uGrain*(gA*.9+gB*.8);`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        normal=faceforward(normal,-normalize(vViewPosition),normal);
        if(uGrain>0.){normal=normalize(normal+uGrain*.28*vec3(vn(vWP*37.)-.5,vn(vWP*37.+3.)-.5,vn(vWP*37.+9.)-.5));}`);
  };
  m.customProgramCacheKey = () => 'vud' + k + '_' + tex + (floorE ? 'e' : '');
  return m;
}

function emMat(k, tex) {
  const m = new T3.MeshBasicMaterial({vertexColors: true, side: T3.DoubleSide, map: tex ? ATL : null});
  m.userData.base = (k - 9) * .87;
  return m;
}

function mkLed() {
  LEDC = document.createElement('canvas'); LEDC.width = LEDC.height = 512;
  LEDT = new T3.CanvasTexture(LEDC); LEDT.flipY = false; LEDT.encoding = T3.LinearEncoding;
  LEDT.repeat.set(4, 4); LEDT.offset.set(-2, 0);
}

function drawLed(t) {
  const x = LEDC.getContext('2d'), d = x.createImageData(512, 512), b = t * FR.bpm / 60;
  const pulse = .75 + .25 * Math.pow(Math.max(0, Math.cos(2 * Math.PI * b)), 6);
  for (let j = 0; j < 512; j++) {
    const y = j / 511, band = .5 + .5 * Math.sin((y * 3.2 - b * .5) * 2 * Math.PI);
    for (let i = 0; i < 512; i++) {
      const u = i / 511, band2 = .5 + .5 * Math.sin((u * 1.3 + y * .6 + b * .25) * 2 * Math.PI);
      let r = (.35 + .65 * band) * pulse, g = (.05 + .18 * band2 * band) * pulse, bl = (.45 + .45 * band2) * pulse;
      if (j % 64 < 3 || i % 64 < 3) { r *= .25; g *= .25; bl *= .25; }
      const o = (j * 512 + i) * 4; d.data[o] = r * 255; d.data[o + 1] = g * 255; d.data[o + 2] = bl * 255; d.data[o + 3] = 255;
    }
  }
  x.putImageData(d, 0, 0); LEDT.needsUpdate = true;
}

function spot(sh, size) {
  const l = new T3.SpotLight(0xffffff, 0, 0, .5, .5, 2);
  if (sh) { l.castShadow = true; l.shadow.mapSize.set(size, size); l.shadow.bias = -.0004; l.shadow.normalBias = .02; l.shadow.camera.near = .3; }
  SCN.add(l); SCN.add(l.target); return l;
}

function point(sh) {
  const l = new T3.PointLight(0xffffff, 0, 0, 2);
  if (sh) { l.castShadow = true; l.shadow.mapSize.set(512, 512); l.shadow.bias = -.002; l.shadow.normalBias = .03; l.shadow.camera.near = .25; }
  SCN.add(l); return l;
}

const quadVS = `varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`;

CLIP.init = async () => {
  GL = document.createElement('canvas'); GL.width = WW; GL.height = HH;
  R = new T3.WebGLRenderer({canvas: GL, antialias: false, preserveDrawingBuffer: true});
  R.setPixelRatio(1); R.setSize(WW, HH, false);
  R.physicallyCorrectLights = true; R.outputEncoding = T3.LinearEncoding; R.toneMapping = T3.NoToneMapping;
  R.shadowMap.enabled = true; R.shadowMap.type = T3.PCFSoftShadowMap;
  const [gj, bin, fj, atl] = await Promise.all([fetch('/a/geo.json').then(r => r.json()), fetch('/a/geo.bin').then(r => r.arrayBuffer()),
    fetch('/a/frames.json').then(r => r.json()), loadImg('/a/atlas.png')]);
  FR = fj;
  ATL = new T3.Texture(atl); ATL.flipY = false; ATL.encoding = T3.LinearEncoding; ATL.anisotropy = 4; ATL.needsUpdate = true;
  mkLed();
  SCN = new T3.Scene(); SCN.background = new T3.Color(0, 0, 0);
  CAM = new T3.PerspectiveCamera(60, WW / HH, .03, 120);
  CAMM = new T3.PerspectiveCamera(60, WW / HH, .03, 120); CAMM.matrixAutoUpdate = false;
  CAMM.updateMatrixWorld = function () { this.matrixWorldInverse.copy(this.matrixWorld).invert(); };
  const F = new Float32Array(bin, 0, gj.floats), I = new Uint32Array(bin, gj.floats * 4);
  GD = {};
  for (const [name, m] of Object.entries(gj.meshes)) {
    const ib = new T3.InterleavedBuffer(F.subarray(m.voff, m.voff + m.vcount * 12), 12), g = new T3.BufferGeometry();
    g.setAttribute('position', new T3.InterleavedBufferAttribute(ib, 3, 0));
    g.setAttribute('normal', new T3.InterleavedBufferAttribute(ib, 3, 3));
    g.setAttribute('color', new T3.InterleavedBufferAttribute(ib, 3, 6));
    g.setAttribute('kind', new T3.InterleavedBufferAttribute(ib, 1, 9));
    g.setAttribute('uv', new T3.InterleavedBufferAttribute(ib, 2, 10));
    g.setIndex(new T3.BufferAttribute(I.subarray(m.ioff, m.ioff + m.icount), 1));
    m.groups.forEach((gr, j) => g.addGroup(gr[2], gr[3], j));
    GD[name] = {g, groups: m.groups};
  }
  const shared = {};
  const matsFor = (name, own) => GD[name].groups.map(([k, tex]) => {
    if (k >= 10) { const m = emMat(k, tex); if (name === 'ledF') { m.map = LEDT; } return m; }
    const key = k + '_' + tex + (name === 'floorE' ? 'e' : '');
    return shared[key] || (shared[key] = stdMat(k, tex, name === 'floorE'));
  });
  const names = Object.keys(gj.meshes).filter(n => !n.startsWith('body_') && !n.startsWith('arm_'));
  for (const n of names) addPart(n, n, matsFor(n));
  for (const [n, base] of Object.entries(gj.aliases)) addPart(n, base, matsFor(base));
  function addPart(n, base, mats) {
    const ms = new T3.Mesh(GD[base].g, mats);
    ms.matrixAutoUpdate = false; ms.frustumCulled = false; ms.visible = false;
    ms.castShadow = !(n.startsWith('bulb') || n === 'floodL' || n.startsWith('fluo') || n === 'neonF' || n === 'ceilF' || n === 'dotsF');
    ms.receiveShadow = true; SCN.add(ms); PART[n] = ms;
  }
  // свет: клуб — сцена, 6 голов, заливка сверху, бар; пустой зал — прожектор, 4 лампы, трубки
  LT.hemi = new T3.HemisphereLight(0, 0, 1); SCN.add(LT.hemi);
  LT.fill = new T3.DirectionalLight(0, 1); LT.fill.position.set(-.75, .65, -.45).multiplyScalar(10); SCN.add(LT.fill); SCN.add(LT.fill.target);
  LT.stage = spot(true, 1024); LT.wash = spot(false); LT.heads = [0, 1, 2, 3, 4, 5].map(() => spot(true, 512)); LT.bar = point(false);
  LT.flood = spot(true, 1024); LT.bulbs = [0, 1, 2, 3].map(() => point(true)); LT.fluo = point(false);
  // пыль
  const rnd = rng(4), N = 2600, pos = new Float32Array(N * 3), col = new Float32Array(N * 3);
  DUST = {p0: [], v: [], N};
  for (let i = 0; i < N; i++) {
    DUST.p0.push([-4.8 + 9.6 * rnd(), .1 + 5.8 * rnd(), -26.5 + 30 * rnd()]);
    const g = () => (rnd() + rnd() + rnd() - 1.5) * 1.4;
    DUST.v.push([g() * .035 + .012, g() * .02 - .004, g() * .035]);
  }
  const dg = new T3.BufferGeometry(); dg.setAttribute('position', new T3.BufferAttribute(pos, 3)); dg.setAttribute('color', new T3.BufferAttribute(col, 3));
  const spr = document.createElement('canvas'); spr.width = spr.height = 64; const sx = spr.getContext('2d');
  sx.fillStyle = rg(sx, 32, 32, 0, 32, 32, 32, [[0, 'rgba(255,255,255,1)'], [.35, 'rgba(255,255,255,.5)'], [1, 'rgba(255,255,255,0)']]); sx.fillRect(0, 0, 64, 64);
  DUST.obj = new T3.Points(dg, new T3.PointsMaterial({size: .022, vertexColors: true, map: new T3.CanvasTexture(spr), transparent: true, depthWrite: false, blending: T3.AdditiveBlending, sizeAttenuation: true}));
  DUST.obj.frustumCulled = false; SCN.add(DUST.obj);
  // цели и проходы
  const opt = (w, h, x = {}) => Object.assign({type: T3.HalfFloatType, minFilter: T3.LinearFilter, magFilter: T3.LinearFilter, depthBuffer: true}, x);
  RT.b = new T3.WebGLRenderTarget(WW, HH, opt(WW, HH, {samples: 4}));
  RT.g = new T3.WebGLRenderTarget(WW, HH, {type: T3.FloatType, minFilter: T3.NearestFilter, magFilter: T3.NearestFilter});
  RT.m = new T3.WebGLRenderTarget(WW / 2, HH / 2, opt());
  RT.v = new T3.WebGLRenderTarget(WW / 4, HH / 4, opt({depthBuffer: false}));
  RT.c = new T3.WebGLRenderTarget(WW, HH, opt({depthBuffer: false, generateMipmaps: true, minFilter: T3.LinearMipmapLinearFilter}));
  GMAT = new T3.ShaderMaterial({side: T3.DoubleSide, vertexShader: `attribute float kind;varying vec3 vW;varying float vK;
    void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vK=kind;gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `varying vec3 vW;varying float vK;void main(){gl_FragColor=vec4(vW,vK);}`});
  QCAM = new T3.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  QUAD = new T3.Mesh(new T3.PlaneGeometry(2, 2)); QUAD.frustumCulled = false;
  VMAT = new T3.ShaderMaterial({uniforms: {tG: {value: RT.g.texture}, tB: {value: RT.b.texture}, eye: {value: new T3.Vector3()}, invVP: {value: new T3.Matrix4()},
      nL: {value: 0}, lp: {value: Array.from({length: 8}, () => new T3.Vector3())}, ld: {value: Array.from({length: 8}, () => new T3.Vector3())},
      lc: {value: Array.from({length: 8}, () => new T3.Vector3())}, lc0: {value: new Array(8).fill(-2)}, lc1: {value: new Array(8).fill(-1.9)}, lk: {value: new Array(8).fill(0)},
      sigma: {value: .03}, time: {value: 0}, full: {value: 0}, sun: {value: new T3.Vector2()}, rays: {value: 0}, px: {value: new T3.Vector2(1 / WW, 1 / HH)}},
    vertexShader: quadVS, fragmentShader: `precision highp float;varying vec2 vUv;
    uniform sampler2D tG,tB;uniform vec3 eye;uniform mat4 invVP;uniform int nL;uniform vec3 lp[8],ld[8],lc[8];uniform float lc0[8],lc1[8],lk[8];
    uniform float sigma,time,rays;uniform int full;uniform vec2 sun,px;${NOISE}
    float dens(vec3 X){float d=(.62+.7*vn(vec3(X.x*.34+time*.07,X.z*.28+X.y*.12-time*.03,1.7)))*(.82+.36*vn(X*1.1+vec3(-time*.1,0.,time*.05)));
      if(full==1&&abs(X.x)<3.&&X.z<-4.&&X.z>-23.5)d*=.35+.65*smoothstep(1.25,2.05,X.y);return d;}
    vec3 lightAt(int j,vec3 X,vec3 dir,float ds,float s){vec3 d=X-lp[j];float r2=dot(d,d),r=sqrt(r2)+1e-5;float cosT=-dot(d,dir)/r;
      float k=dens(X)*exp(-sigma*s)*ds*.024*(.55+1.7*pow(max(cosT,0.),4.))*lk[j]/(1.+.32*r2);
      if(lc0[j]>-1.5)k*=smoothstep(lc0[j],lc1[j],dot(d,ld[j])/r);return k*lc[j];}
    void main(){float dist=1e9;for(int a=0;a<4;a++){vec2 o=vec2(float(a&1),float(a>>1))*2.-1.;vec4 g=texture2D(tG,vUv+o*px*1.5);dist=min(dist,length(g.xyz-eye));}
      vec4 q=invVP*vec4(vUv*2.-1.,1.,1.);vec3 dir=normalize(q.xyz/q.w-eye);float L=min(dist,50.);
      float jit=fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))));vec3 acc=vec3(0.);
      for(int j=0;j<8;j++){if(j>=nL)break;
        if(lc0[j]>-1.5){vec3 CO=eye-lp[j];float c2=lc0[j]*lc0[j],dD=dot(dir,ld[j]),COD=dot(CO,ld[j]);
          float A=dD*dD-c2,B=2.*(dD*COD-c2*dot(dir,CO)),C=COD*COD-c2*dot(CO,CO),D=B*B-4.*A*C;float t0=1e9,t1=0.;
          if(D>=0.){float sq=sqrt(D),r1=(-B-sq)/(2.*A),r2=(-B+sq)/(2.*A),lo=min(r1,r2),hi=max(r1,r2);
            bool v1=lo>0.&&dD*lo+COD>0.,v2=hi>0.&&dD*hi+COD>0.;bool ins=COD>0.&&COD*COD>=c2*dot(CO,CO);
            if(ins){t0=0.;t1=v1?lo:(v2?hi:L);}else{t0=v1?lo:(v2?hi:1e9);t1=(v1&&v2)?hi:L;}}
          else if(COD>0.&&COD*COD>=c2*dot(CO,CO)){t0=0.;t1=L;}
          t1=min(t1,L);if(t1>t0){float ds=(t1-t0)/20.;for(int k=0;k<20;k++){float s=t0+(float(k)+jit)*ds;acc+=lightAt(j,eye+dir*s,dir,ds,s);}}}
        else{float ds=L/28.;for(int k=0;k<28;k++){float s=(float(k)+jit)*ds;acc+=lightAt(j,eye+dir*s,dir,ds,s);}}}
      if(rays>0.){vec3 rr=vec3(0.);float tw=0.;for(int k=0;k<30;k++){float a=.65*float(k)/30.;vec2 uv=mix(vUv,sun,a);vec4 g=texture2D(tG,uv);
          float far=step(21.,length(g.xyz-eye));float w=pow(.955,float(k));rr+=max(texture2D(tB,uv).rgb-.3,0.)*far*w;tw+=w;}
        acc+=rr/tw*vec3(.4,.22,.45)*rays;}
      gl_FragColor=vec4(acc,1.);}`});
  CMAT = new T3.ShaderMaterial({uniforms: {tB: {value: RT.b.texture}, tG: {value: RT.g.texture}, tM: {value: RT.m.texture}, tV: {value: RT.v.texture},
      eye: {value: new T3.Vector3()}, sigma: {value: .03}, fogc: {value: new T3.Vector3()}, full: {value: 1}},
    vertexShader: quadVS, fragmentShader: `precision highp float;varying vec2 vUv;uniform sampler2D tB,tG,tM,tV;uniform vec3 eye,fogc;uniform float sigma;uniform int full;${NOISE}
    void main(){vec3 C=texture2D(tB,vUv).rgb;vec4 g=texture2D(tG,vUv);vec3 P=g.xyz,dv=P-eye;float dist=length(dv);
      if(abs(g.w-8.)<.5){float cv=abs(dv.y)/max(dist,1e-3),F=.03+.97*pow(1.-cv,5.);vec3 Rb=vec3(0.);float ws=0.;float sy=full==1?.0042:.0018;
        for(int k=-7;k<=7;k++){float w=exp(-float(k*k)/20.);Rb+=w*texture2D(tM,vUv+vec2(float(k)*.0006*(full==1?1.:.6),float(k)*sy)).rgb;ws+=w;}Rb/=ws;
        if(full==1){float gl=.45*(.72+.5*vn(vec3(P.x*.33,P.z*.28,0.)));C+=gl*F*1.25*Rb;}
        else{float pd=smoothstep(.56,.64,vn(vec3(P.x*.26+.3,P.z*.16,3.)));float gl=.05+.9*pd;C=C*(1.-.35*pd)+gl*F*1.4*Rb;}}
      float T=exp(-sigma*min(dist,60.));C=C*T+fogc*(1.-T);C+=texture2D(tV,vUv).rgb;gl_FragColor=vec4(C,1.);}`});
  FMAT = new T3.ShaderMaterial({uniforms: {tC: {value: RT.c.texture}, tG: {value: RT.g.texture}, eye: {value: new T3.Vector3()}, expo: {value: 1}, full: {value: 1}, fr: {value: 0}},
    vertexShader: `out vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`, glslVersion: T3.GLSL3, fragmentShader: `precision highp float;in vec2 vUv;out vec4 oc;uniform sampler2D tC,tG;uniform vec3 eye;uniform float expo,fr;uniform int full;
    float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
    vec3 sc(vec3 x){vec3 k=vec3(.72);return mix(x,k+(1.-k)*(1.-exp(-(x-k)/(1.-k))),step(k,x));}
    void main(){float dist=length(texture(tG,vUv).xyz-eye);float coc=clamp((2.3-dist)/1.5,0.,1.);
      for(int a=0;a<8;a++){float an=float(a)*.785;vec2 o=vec2(cos(an),sin(an))*vec2(.035,.02);float d2=length(texture(tG,vUv+o).xyz-eye);coc=max(coc,clamp((2.3-d2)/1.5,0.,1.)*.8);}
      float lod=coc*4.2+clamp((dist-16.)/22.,0.,1.)*.7;vec3 C=textureLod(tC,vUv,lod).rgb;
      vec3 C2=C*expo;vec3 lum=vec3(dot(C2,vec3(.3,.55,.15)));C2=sc(max(C2,0.));lum=vec3(dot(C2,vec3(.3,.55,.15)));
      if(full==1){C2=lum+(C2-lum)*1.1;C2=C2*vec3(1.,.97,1.04)+vec3(.006,0.,.014)*(1.-C2);}
      else{C2=lum+(C2-lum)*.82;C2=C2*(lum.x>.45?vec3(1.03,1.,.95):vec3(.96,1.,1.06))+vec3(.004,.007,.012)*(1.-C2);}
      vec2 q=(vUv-vec2(.5,.53))/vec2(.62,.62);float rr=dot(q,q);C2*=1.-.55*pow(clamp(rr,0.,1.6),1.25);
      float gn=(hs(floor(vUv*vec2(540.,960.))+fr*1.37)+hs(floor(vUv*vec2(540.,960.))*1.3+fr*2.11)-1.)*1.7;C2+=gn*(.016+.02*(1.-clamp(lum.x,0.,1.)));
      oc=vec4(clamp(C2,0.,1.),1.);}`});
  BLOOM = new T3.UnrealBloomPass(new T3.Vector2(WW / 2, HH / 2), .55, .62, .8);
};

function setLight(l, ps, mode) {
  const c = ps.light, k = 7.6;
  l.color.setRGB(c[0], c[1], c[2]); l.intensity = k; l.visible = Math.max(...c) > 0;
  l.position.set(...ps.key);
  if (mode === 'spot') {
    l.target.position.set(...ps.focus);
    if (ps.sc0 > -1.5) { const o = Math.acos(ps.sc0), i = Math.acos(ps.sc1); l.angle = o; l.penumbra = 1 - i / o; }
    else { l.angle = Math.min(1.45, ps.cone * Math.PI / 360); l.penumbra = .45; }
  }
}

function update(i) {
  const f = FR.frames[Math.min(i, FR.frames.length - 1)], t = f.t;
  for (const n in PART) PART[n].visible = false;
  for (const [n, m, e] of f.parts) {
    const p = PART[n]; if (!p) continue;
    p.visible = true; p.matrix.fromArray(m); p.matrixWorldNeedsUpdate = true;
    for (const mt of p.material) if (mt.userData.base !== undefined) mt.color.setScalar(mt.userData.base * e);
  }
  if (PART.ledF && PART.ledF.visible) drawLed(Math.min(t, FR.cut));
  CAM.fov = f.fov; CAM.updateProjectionMatrix(); CAM.position.set(...f.eye); CAM.up.set(0, 1, 0); CAM.lookAt(...f.tgt); CAM.rotateZ(-f.roll); CAM.updateMatrixWorld();
  CAMM.projectionMatrix.copy(CAM.projectionMatrix); CAMM.projectionMatrixInverse.copy(CAM.projectionMatrixInverse);
  CAMM.matrixWorld.copy(new T3.Matrix4().makeScale(1, -1, 1).multiply(CAM.matrixWorld));
  for (const l of [LT.stage, LT.wash, LT.bar, LT.flood, LT.fluo, ...LT.heads, ...LT.bulbs]) l.visible = false;
  const P = f.passes, base = P[0];
  LT.hemi.color.setRGB(...base.tint.map(x => x * Math.PI)); LT.hemi.groundColor.setRGB(...base.tint.map(x => x * Math.PI * .24));
  LT.fill.color.setRGB(...base.fill.map(x => x * Math.PI * .5));
  if (f.full) {
    setLight(LT.stage, base, 'spot');
    if (!f.dark) {
      setLight(LT.wash, P[1], 'spot'); P.slice(2, 8).forEach((ps, j) => setLight(LT.heads[j], ps, 'spot')); setLight(LT.bar, P[8], 'point');
    }
  } else {
    setLight(LT.flood, base, 'spot'); P.slice(1, 5).forEach((ps, j) => setLight(LT.bulbs[j], ps, 'point'));
    if (P[5]) setLight(LT.fluo, P[5], 'point');
  }
  // пыль: светится тем, что рядом с лампами и в лучах
  const pos = DUST.obj.geometry.attributes.position.array, col = DUST.obj.geometry.attributes.color.array, amp = .55 * f.fog.dust;
  for (let k = 0; k < DUST.N; k++) {
    const p0 = DUST.p0[k], v = DUST.v[k];
    const x = p0[0] + v[0] * t + .06 * Math.sin(t * .7 + p0[2] * 3), y = p0[1] + v[1] * t + .06 * Math.sin(t * .7 + p0[0] * 3), z = p0[2] + v[2] * t + .06 * Math.sin(t * .7 + p0[1] * 3);
    pos[k * 3] = x; pos[k * 3 + 1] = y; pos[k * 3 + 2] = z;
    let r = 0, g = 0, b = 0;
    for (const L of f.vol) {
      const dx = x - L.pos[0], dy = y - L.pos[1], dz = z - L.pos[2], r2 = dx * dx + dy * dy + dz * dz, rr = Math.sqrt(r2) + 1e-5;
      let kk = L.k / (1 + .32 * r2);
      if (L.c0 > -1.5) { const c = (dx * L.dir[0] + dy * L.dir[1] + dz * L.dir[2]) / rr, u = Math.min(1, Math.max(0, (c - L.c0) / (L.c1 - L.c0))); kk *= u * u * (3 - 2 * u); }
      r += kk * L.col[0]; g += kk * L.col[1]; b += kk * L.col[2];
    }
    col[k * 3] = r * amp; col[k * 3 + 1] = g * amp; col[k * 3 + 2] = b * amp;
  }
  DUST.obj.geometry.attributes.position.needsUpdate = true; DUST.obj.geometry.attributes.color.needsUpdate = true;
  return f;
}

function pass(mat, target) { QUAD.material = mat; R.setRenderTarget(target); R.render(QUAD, QCAM); }

CLIP.draw = (c, t, i) => {
  const f = update(i);
  const floor = [PART.floorF, PART.floorE];
  R.shadowMap.autoUpdate = true; R.shadowMap.needsUpdate = true;
  R.setClearColor(0x000000, 1); R.setRenderTarget(RT.b); R.clear(); R.render(SCN, CAM);
  R.shadowMap.autoUpdate = false;
  DUST.obj.visible = false; SCN.overrideMaterial = GMAT; R.setClearColor(0x000000, 0); R.setRenderTarget(RT.g); R.clear(); R.render(SCN, CAM); SCN.overrideMaterial = null;
  const fv = floor.map(p => p && p.visible); floor.forEach(p => p && (p.visible = false));
  R.setClearColor(0x000000, 1); R.setRenderTarget(RT.m); R.clear(); R.render(SCN, CAMM);
  floor.forEach((p, k) => p && (p.visible = fv[k])); DUST.obj.visible = true;
  const vp = new T3.Matrix4().multiplyMatrices(CAM.projectionMatrix, CAM.matrixWorldInverse);
  const U = VMAT.uniforms, vol = f.vol.filter(v => Math.max(...v.col) > 0).slice(0, 8);
  U.eye.value.set(...f.eye); U.invVP.value.copy(vp).invert(); U.nL.value = vol.length; U.time.value = f.t; U.sigma.value = f.fog.sigma;
  vol.forEach((v, j) => { U.lp.value[j].set(...v.pos); U.ld.value[j].set(...v.dir); U.lc.value[j].set(...v.col); U.lc0.value[j] = v.c0; U.lc1.value[j] = v.c1; U.lk.value[j] = v.k; });
  U.full.value = f.full && !f.dark ? 1 : 0;
  if (U.full.value) { const s = new T3.Vector3(0, 3.2, -25.6).project(CAM); U.sun.value.set(s.x * .5 + .5, s.y * .5 + .5); U.rays.value = 1; } else U.rays.value = 0;
  pass(VMAT, RT.v);
  const C = CMAT.uniforms; C.eye.value.set(...f.eye); C.sigma.value = f.fog.sigma; C.fogc.value.set(...f.fog.col); C.full.value = f.full && !f.dark ? 1 : 0;
  pass(CMAT, RT.c);
  BLOOM.strength = f.full ? .55 : .45; BLOOM.render(R, null, RT.c, 0, false);
  const Fu = FMAT.uniforms; Fu.eye.value.set(...f.eye); Fu.expo.value = f.fog.exp; Fu.full.value = f.full ? 1 : 0; Fu.fr.value = i;
  pass(FMAT, null);
  c.drawImage(GL, 0, 0);
};
