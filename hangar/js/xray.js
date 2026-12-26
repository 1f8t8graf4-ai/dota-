// Рентген попадания, как камера попадания в игре: прозрачный танк, экипаж, боекомплект, двигатель. И самолёт для ракет по воздуху.
window.XRay = (() => {
const T = THREE, V3 = T.Vector3, PI = Math.PI, { kit, at, wing, cyl, box, wrap } = World.parts;
const loft = (S, ...r) => World.parts.loft(S.map(q => q.length < 7 ? [...q, 2] : q), ...r);
const cl = (v, a, b) => v < a ? a : v > b ? b : v, mix = (a, b, t) => a + (b - a) * t, sm = t => { t = cl(t, 0, 1); return t * t * (3 - 2 * t); };
const V = (x, y, z) => new V3(x, y, z);
const COL = { ok: '#8fa7bd', hit: '#ff9f2e', dead: '#ff3b30', fire: '#ff6a1f' };
let scene, cam, env, root, S = null, hot;

// стеклянный корпус: светится по краям
const shell = c => new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { c: { value: new T.Color(c) }, o: { value: 1 } },
  vertexShader: 'varying vec3 n,v;void main(){vec4 q=modelViewMatrix*vec4(position,1.);v=normalize(-q.xyz);n=normalMatrix*normal;gl_Position=projectionMatrix*q;}',
  fragmentShader: 'uniform vec3 c;uniform float o;varying vec3 n,v;void main(){float f=1.-abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(c*(.55+f*1.1),(.045+.62*pow(f,2.4))*o);\n#include <colorspace_fragment>\n}' });
const part = (g, id, n, o = {}) => { const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: COL.ok, roughness: .55, metalness: .25, envMapIntensity: 1.1, emissive: '#000' })); m.userData = { id, n, st: 0, ...o }; return m; };
const man = () => { const k = kit(), C = '#fff'; const s = new T.SphereGeometry(.13, 16, 12); s.translate(0, .62, 0); k.add(s, C); k.add(new T.CapsuleGeometry(.17, .34, 6, 14).translate(0, .22, 0), C); k.add(new T.CapsuleGeometry(.08, .36, 4, 10).rotateZ(PI / 2.3).translate(.26, -.04, .1), C); k.add(new T.CapsuleGeometry(.08, .36, 4, 10).rotateZ(PI / 2.3).translate(.26, -.04, -.1), C); return k.mesh().geometry; };

// ---------- танк ----------
const mkTank = () => {
  const g = new T.Group(), P = [], add = (geo, id, n, x, y, z, o = {}) => { const m = part(geo, id, n, o); m.position.set(x, y, z); if (o.ry) m.rotation.y = o.ry; g.add(m); P.push(m); return m; };
  const hull = kit(); hull.add(loft([[3.6, 1, 0, 1.55, .06, .12, 8], [2.5, 1.02, 0, 1.75, .38, .55, 8], [-3.2, 1.02, 0, 1.75, .42, .55, 8], [-3.5, 1.05, 0, 1.7, .36, .4, 8]], 26, 28, true, true), '#fff');
  for (const s of [1, -1]) hull.add(loft([[3.7, .8, s * 1.52, .3, .22, .2, 3], [3.1, .55, s * 1.52, .31, .5, .53, 3], [-3, .55, s * 1.52, .31, .5, .53, 3], [-3.7, .85, s * 1.52, .3, .22, .2, 3]], 22, 16, true, true), '#fff');
  const tur = kit(); tur.add(loft([[2.3, 1.85, 0, .7, .22, .3, 5], [1.5, 1.88, 0, 1.45, .34, .42, 6], [-.9, 1.9, 0, 1.5, .38, .44, 6], [-2.6, 1.95, 0, 1.25, .3, .28, 6]], 24, 28, true, true), '#fff'); tur.add(cyl(.07, .1, 5.4, 16), '#fff', at(4.6, 1.92, 0)); tur.add(cyl(.13, .13, .9, 16), '#fff', at(4.9, 1.92, 0));
  const mk = (k, c) => { const m = k.mesh(); m.material = shell(c); m.renderOrder = 4; return m; };
  const H = mk(hull, '#9ec3e6'), U = mk(tur, '#b4d2ee'); g.add(H, U); g.shell = [H, U];
  for (const s of [1, -1]) for (let i = 0; i < 7; i++) { const w = part(new T.CylinderGeometry(.33, .33, .3, 20).rotateX(PI / 2), 'trk', 'Гусеницы'); w.position.set(2.6 - i * .87, .4, s * 1.52); w.material.color.set('#5b6d80'); w.material.transparent = true; w.material.opacity = .55; g.add(w); if (!i) P.push(w); }
  const m = man();
  add(m, 'cmd', 'Командир', -.25, 1.5, .62, { crew: 1 }); add(m, 'gun', 'Наводчик', .75, 1.42, .62, { crew: 1 }); add(m, 'ldr', 'Заряжающий', .2, 1.5, -.68, { crew: 1 }); add(m, 'drv', 'Мехвод', 2.45, .62, .35, { crew: 1 });
  { const k = kit(); k.add(box(1.3, .42, .46), '#fff'); k.add(cyl(.16, .16, 1.2, 16), '#fff', at(1.1, .04, 0)); add(k.mesh().geometry, 'brc', 'Казённик пушки', 1, 1.86, 0); }
  { const k = kit(); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) k.add(cyl(.06, .075, .86, 12), '#fff', at(0, j * .17, i * .2 - .4)); add(k.mesh().geometry, 'amt', 'Снаряды в башне', -1.85, 1.75, 0, { ammo: 1 }); }
  { const k = kit(); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) k.add(cyl(.06, .075, .9, 12), '#fff', at(0, j * .18, i * .2 - .3)); add(k.mesh().geometry, 'amh', 'Снаряды в корпусе', 2.2, .72, -.62, { ammo: 1 }); }
  { const k = kit(); k.add(box(1.35, .62, 1.15), '#fff'); for (let i = 0; i < 4; i++) for (const s of [1, -1]) k.add(cyl(.1, .1, .3, 10), '#fff', at(.45 - i * .3, .36, s * .3, 0, 0, PI / 2)); add(k.mesh().geometry, 'eng', 'Двигатель', -2.25, .95, 0); }
  add(box(.5, .5, 1.5), 'trn', 'Коробка передач', -3.1, .85, 0); add(box(1.4, .5, .42), 'fl1', 'Топливный бак', -.9, .85, 1.02, { fuel: 1 }); add(box(1.4, .5, .42), 'fl2', 'Топливный бак', -.9, .85, -1.02, { fuel: 1 });
  g.parts = P; g.box = [V(-3.6, 0, -1.85), V(3.7, 2.3, 1.85)]; return g;
};
// ---------- зенитка: колёсная, радар и ракеты снаружи ----------
const mkSam = () => {
  const g = new T.Group(), P = [], add = (geo, id, n, x, y, z, o = {}) => { const m = part(geo, id, n, o); m.position.set(x, y, z); g.add(m); P.push(m); return m; };
  const k = kit(); k.add(box(7.4, 1.1, 2.6), '#fff', at(0, 1.35, 0)); k.add(box(1.8, 1.5, 2.5), '#fff', at(2.9, 2.3, 0)); k.add(box(2.4, 1.3, 1.9), '#fff', at(-1.2, 2.6, 0)); const b = k.mesh(); b.material = shell('#9ec3e6'); b.renderOrder = 4; g.add(b); g.shell = [b];
  for (const s of [1, -1]) for (let i = 0; i < 4; i++) { const w = part(new T.CylinderGeometry(.5, .5, .36, 20).rotateX(PI / 2), 'trk', 'Колёса'); w.position.set([2.8, 1.5, -1.5, -2.8][i], .5, s * 1.2); w.material.color.set('#5b6d80'); g.add(w); if (!i) P.push(w); }
  const m = man(); add(m, 'drv', 'Водитель', 2.9, 1.9, .5, { crew: 1 }); add(m, 'cmd', 'Командир', 2.9, 1.9, -.5, { crew: 1 }); add(m, 'gun', 'Оператор', -1, 2.2, 0, { crew: 1 });
  add(box(.24, 1.3, 1.6), 'rad', 'Радар', .15, 3.7, 0, { rad: 1 }); add(box(.2, .7, 2.4), 'ra2', 'Радар поиска', -2.3, 4, 0, { rad: 1 });
  for (const s of [1, -1]) { const q = kit(); for (let i = 0; i < 6; i++) q.add(cyl(.12, .12, 3, 12), '#fff', at(0, (i >> 1) * .3, (i & 1) * .3)); const w = add(q.mesh().geometry, 'ms' + s, 'Ракеты', -.6, 2.7, s * 1.25 - (s < 0 ? .3 : 0), { ammo: 1 }); w.rotation.z = .35; }
  add(box(1.4, .6, 1), 'eng', 'Двигатель', .9, 1.35, 0); g.parts = P; g.box = [V(-3.7, 0, -1.6), V(3.8, 4.4, 1.6)]; return g;
};
// ---------- самолёт ----------
const mkPlane = () => {
  const g = new T.Group(), P = [], add = (geo, id, n, x, y, z, o = {}) => { const m = part(geo, id, n, o); m.position.set(x, y, z); g.add(m); P.push(m); return m; };
  const f = Craft.foe('f16', 'usa', 'grey').inner; const mm = shell('#b4d2ee'); const h = f.children[0]; const b = new T.Mesh(h.geometry, mm); b.renderOrder = 4; g.add(b); g.shell = [b];
  add(man(), 'plt', 'Пилот', 3.3, -.15, 0, { crew: 1 }); add(cyl(.36, .42, 4.4, 20), 'eng', 'Двигатель', -4.4, .05, 0); add(cyl(.4, .4, 2, 16), 'fl1', 'Топливный бак', .8, .1, 0, { fuel: 1 });
  add(box(1.7, .12, 2.4), 'fw1', 'Топливо в крыле', -1.4, .1, 2.2, { fuel: 1 }); add(box(1.7, .12, 2.4), 'fw2', 'Топливо в крыле', -1.4, .1, -2.2, { fuel: 1 });
  add(cyl(.34, .1, .8, 16), 'rad', 'Радар', 5.6, 0, 0, { rad: 1 }); add(box(.9, .06, .1), 'ctl', 'Рули хвоста', -5.8, .1, 1.7); add(box(.9, .06, .1), 'ct2', 'Рули хвоста', -5.8, .1, -1.7);
  g.parts = P; g.box = [V(-7, -1, -4.8), V(7.6, 3, 4.8)]; return g;
};

// ---------- чем бьём ----------
// t: heat струя · he фугас · cl кассета · nap огонь · gun очередь · frag осколки (ракета по самолёту или ПРР)
const kindOf = a => { const k = a.k; if (k === 'gun') return 'gun'; if (k === 'np') return 'nap'; if (k === 'cl') return 'cl'; if (/^(ir|sarh|arh|cmd_aa)$/.test(k)) return 'air'; if (k === 'arm') return 'frag'; if (a.pen && a.pen > 200 && (a.e || 0) < 60) return 'heat'; return 'he'; };
const SPOTS = { roof: { n: 'Крыша', p: V(.1, 2.28, .35), d: V(-.34, -.92, .05), cam: [.75, .5, 11.5] }, side: { n: 'Борт', p: V(-.6, 1.15, 1.85), d: V(-.05, -.18, -1), cam: [.35, .3, 11.5] }, rear: { n: 'Корма', p: V(-3.6, 1.15, .3), d: V(1, -.3, 0), cam: [-2.2, .4, 11.5] }, front: { n: 'Лоб', p: V(2.25, 1.9, .55), d: V(-1, -.2, 0), cam: [1.15, .3, 11.5] }, near: { n: 'Рядом, 3 м', p: V(.6, .1, 4.9), d: V(-.1, -.95, -.2), cam: [.5, .32, 14] } };
const hitList = (k, a, spot) => { // кого задело: [id, когда, насколько]
  const big = (a.e || 0) >= 75, mid = (a.e || 0) >= 15;
  if (k === 'air') return { hit: [['eng', .05, 2], ['ctl', .1, 2], ['ct2', .12, 2], ['fl1', .3, 1], ['fw1', .2, 2]], txt: 'Ракета не втыкается, а взрывается рядом. Осколки режут рули, двигатель и баки.' };
  if (k === 'frag') return { hit: [['rad', .05, 2], ['ra2', .1, 2], ['ms1', .3, 2], ['gun', .2, 2], ['cmd', .3, 1]], txt: 'Осколки сносят антенну. Зенитка без радара слепая, даже если корпус цел.' };
  if (k === 'heat') { const H = { roof: [['cmd', .06, 2], ['brc', .1, 1], ['ldr', .14, 1], ['fl1', .3, 1], ['gun', .2, 2]], side: [['fl1', .05, 2], ['gun', .15, 1], ['cmd', .12, 2], ['ldr', .22, 2], ['fl2', .26, 1]], rear: [['trn', .05, 2], ['eng', .1, 2], ['fl1', .3, 1]], front: (a.pen || 0) > 700 ? [['gun', .1, 2], ['brc', .06, 2], ['cmd', .18, 1]] : [['brc', .06, 1]], near: [['trk', .05, 1]] }[spot]; return { hit: H, txt: { roof: 'Тонкая струя прошивает крышу, а она тонкая. Что лежит на пути струи, то и выбыло.', side: 'Борт тоньше лба. Струя проходит внутрь и задевает экипаж и баки.', rear: 'Сзади двигатель. Танк встал и горит, добивай вторым заходом.', front: (a.pen || 0) > 700 ? 'Такая ракета берёт и лоб, но не каждый раз. В крышу надёжнее.' : 'Лоб слишком толстый. Почти весь заряд пропал зря.', near: 'Струе нужно попадание. Рядом с танком она бесполезна, максимум порвёт гусеницу.' }[spot] }; }
  if (k === 'he') { const all = [['cmd', .04, 2], ['gun', .06, 2], ['ldr', .08, 2], ['drv', .14, 2], ['brc', .1, 1], ['amt', .3, 2], ['eng', .2, 1]]; if (big) return { hit: spot === 'near' ? [['trk', .03, 2], ['drv', .1, 2], ['gun', .12, 2], ['cmd', .14, 2], ['ldr', .16, 2], ['fl1', .2, 1]] : all, txt: spot === 'near' ? 'Целиться точно не обязательно: волна проламывает тонкие места корпуса и достаёт экипаж.' : 'Тяжёлый фугас. От прямого попадания не спасает ничего.' };
    if (mid) return { hit: spot === 'near' ? [['trk', .05, 1]] : spot === 'front' ? [['brc', .1, 1], ['trk', .1, 1]] : [['cmd', .06, 2], ['gun', .1, 2], ['ldr', .1, 2], ['brc', .2, 1]], txt: spot === 'near' ? 'Взрыв рядом слабоват: гусеницы и всё, что снаружи. Лёгкую технику убьёт.' : spot === 'front' ? 'В лоб мало толку. Заходи так, чтобы ракета шла в крышу.' : 'Взрыв на крыше или борту проламывает тонкую броню и достаёт экипаж.' };
    return { hit: spot === 'near' ? [] : spot === 'roof' ? [['cmd', .1, 1]] : [['trk', .1, 1]], txt: 'Слабый заряд. Это против грузовиков, зениток и лёгкой брони, а не танков.' }; }
  if (k === 'cl') return { hit: [['cmd', .5, 2], ['eng', .7, 1], ['ldr', .9, 1], ['amt', 1.1, 1]], txt: 'Десятки маленьких кумулятивных бомбочек сыплются на крышу. Какая-нибудь да попадёт.' };
  if (k === 'nap') return { hit: [['eng', .8, 1], ['fl1', 1.4, 1]], txt: 'Огонь. Танк с закрытыми люками выдержит, а открытые зенитки и лёгкая техника сгорят.' };
  if (k === 'gun') { const st = (a.pen || 0) > 60; return { hit: { roof: st ? [['cmd', .4, 2], ['eng', .8, 1], ['gun', .9, 1]] : [], side: st ? [['fl1', .4, 1], ['eng', .7, 1]] : [], rear: st ? [['eng', .3, 2], ['trn', .5, 2]] : [['eng', .8, 1]], front: [], near: [] }[spot], txt: { roof: st ? 'С пикирования снаряды идут в крышу. Это лучшее место для пушки.' : 'Мелкий калибр крышу танка не берёт. Бей грузовики и зенитки.', side: st ? 'В борт — если повезёт, загорится бак.' : 'Искры, и только.', rear: 'Заход сзади: двигатель и коробка передач почти без брони.', front: 'В лоб из пушки — потратишь ленту и ничего не добьёшься.', near: 'Мимо.' }[spot] }; }
  return { hit: [], txt: '' };
};

const init = () => {
  if (scene) return; scene = new T.Scene(); cam = new T.PerspectiveCamera(32, 16 / 9, .1, 200);
  const g = World.tex(16, 512, (c, w, h) => { const l = c.createLinearGradient(0, 0, 0, h); l.addColorStop(0, '#0c121b'); l.addColorStop(.55, '#1b2838'); l.addColorStop(.62, '#24344a'); l.addColorStop(1, '#070a10'); c.fillStyle = l; c.fillRect(0, 0, w, h); }); scene.background = g; scene.environment = World.scene.environment;
  const L = new T.DirectionalLight('#dbe9ff', 2.2); L.position.set(4, 9, 6); scene.add(L); const B = new T.DirectionalLight('#ff9a5a', 1.4); B.position.set(-7, 3, -6); scene.add(B);
  const fl = new T.Mesh(new T.CircleGeometry(26, 64), new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 p;void main(){vec2 g=abs(fract(p-.5)-.5)/fwidth(p);float l=1.-min(min(g.x,g.y),1.);float r=length(p);gl_FragColor=vec4(.42,.6,.8,(l*.22+.05)*smoothstep(20.,3.,r));}' })); fl.rotation.x = -PI / 2; scene.add(fl); World.xfloor = fl;
  root = new T.Group(); scene.add(root); hot = new T.PointLight('#ffb070', 0, 16); scene.add(hot);
};
const spr = (tx, s, o = {}) => { const m = new T.Sprite(new T.SpriteMaterial({ map: World.TX[tx], transparent: true, depthWrite: false, blending: o.add ? T.AdditiveBlending : T.NormalBlending, color: o.c || '#fff', opacity: o.a ?? 1, rotation: Math.random() * 6 })); m.scale.setScalar(s); return m; };

// ---------- показ ----------
const start = (arm, spot = 'roof', o = {}) => {
  init(); stop(); const k = kindOf(arm), tg = k === 'air' ? 'plane' : k === 'frag' ? 'sam' : 'tank'; if (k === 'air' || k === 'frag') spot = k;
  const M = tg === 'plane' ? mkPlane() : tg === 'sam' ? mkSam() : mkTank(); root.add(M); World.xfloor.visible = tg !== 'plane';
  const sp = SPOTS[spot] || (k === 'air' ? { p: V(-4.6, -.2, 2.4), d: V(1, .06, -.35), cam: [-.95, .3, 19] } : { p: V(.6, 3.9, .5), d: V(-.72, -.68, -.05), cam: [.7, .3, 14] }), h = hitList(k, arm, spot);
  S = { k, tg, spot, arm, M, sp, h, t: 0, T: 7.5, az: sp.cam[0], el: sp.cam[1], D: sp.cam[2], az0: sp.cam[0], obj: [], fx: [], done: new Set(), slow: 1, loop: o.loop !== false, drag: 0 };
  for (const p of M.parts) p.userData.st = 0;
  const wa = k === 'gun' ? null : arm; if (wa) { const w = S.w = Craft.arm(wa, { fire: /^(bm|np|cl|gb)/.test(arm.k) ? 0 : 1.6 }); const q = arm.k === 'rk' && (arm.C || 200) < 150 ? 1 : 1; if (arm.k === 'rk' && (arm.C || 200) < 150) { root.add(S.w = Craft.arm({ ...arm, C: Math.max(arm.C || 80, 151) }, { fire: 1.2 })); S.w.scale.setScalar(.55); S.wl = .5 * (arm.L || 1.4); } else { root.add(w); S.wl = (arm.L || 2.4) / 2; } }
  const d = sp.d.clone().normalize(); S.d = d; S.from = sp.p.clone().addScaledVector(d, -15);
  if (k === 'heat') { const m = new T.Mesh(new T.CylinderGeometry(.035, .1, 1, 14, 1, true).translate(0, .5, 0), new T.MeshBasicMaterial({ color: '#ffd27a', transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); m.position.copy(sp.p); m.quaternion.setFromUnitVectors(V(0, 1, 0), d); root.add(m); S.jet = m; }
  S.wave = new T.Mesh(new T.SphereGeometry(1, 40, 24), new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { o: { value: 0 } }, vertexShader: 'varying vec3 n,v;void main(){vec4 q=modelViewMatrix*vec4(position,1.);v=normalize(-q.xyz);n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*q;}', fragmentShader: 'uniform float o;varying vec3 n,v;void main(){float f=1.-abs(dot(n,v));gl_FragColor=vec4(1.,.72,.42,pow(f,3.)*o);}' })); S.wave.visible = false; root.add(S.wave);
  // струя осколков / пули / бомбочки: прямые линии от точки удара
  const N = k === 'gun' ? 26 : k === 'cl' ? 34 : 64, R = (i, q) => World.parts ? (Math.sin(i * 127.1 + q * 311.7) * 43758.5453 % 1 + 1) % 1 : .5; S.R = R; S.N = N;
  const lg = new T.BufferGeometry(); lg.setAttribute('position', new T.BufferAttribute(new Float32Array(N * 6), 3)); S.ln = new T.LineSegments(lg, new T.LineBasicMaterial({ color: k === 'gun' ? '#ffd45e' : '#ffb35c', transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending })); S.ln.frustumCulled = false; root.add(S.ln);
  S.rays = [...Array(N)].map((_, i) => { const u = V(R(i, 1) - .5, R(i, 2) - .5, R(i, 3) - .5).normalize(); if (k === 'heat') return { d: d.clone().addScaledVector(u, .42 * R(i, 4) + .05).normalize(), l: 1.2 + R(i, 5) * 2.4 }; if (k === 'air' || k === 'frag') return { d: d.clone().multiplyScalar(.7).addScaledVector(u, 1).normalize(), l: 4 + R(i, 5) * 6 }; if (k === 'gun') return { o: V((R(i, 1) - .5) * 1.5, 0, (R(i, 2) - .5) * 1.1), t: i / N * 1.1 }; if (k === 'cl') return { o: V((R(i, 1) - .5) * 10, 0, (R(i, 2) - .5) * 8), t: R(i, 3) * .9 }; return { d: u, l: 2 + R(i, 5) * 3.5 }; });
  if (k === 'cl') { S.sub = [...Array(N)].map(() => { const m = new T.Mesh(new T.CapsuleGeometry(.05, .16, 4, 8), new T.MeshStandardMaterial({ color: '#d7dde0', roughness: .4 })); m.visible = false; root.add(m); return m; }); }
  return S;
};
const stop = () => { if (!S) return; S = null; root.traverse(o => { o.geometry?.dispose?.(); }); root.clear(); if (hot) hot.intensity = 0; };
const boomFx = (p, s, n = 12) => { for (let i = 0; i < n; i++) { const c = i < 3, m = spr(c ? 'glow' : 'puff', s * (.4 + Math.random() * .5), { add: c, c: c ? '#fff' : i % 2 ? '#3a3632' : '#77685a', a: c ? 1 : .75 }); m.position.copy(p); const v = V(Math.random() - .5, Math.random() * .8, Math.random() - .5).multiplyScalar(s * 1.4); root.add(m); S.fx.push({ m, v, t: 0, l: c ? .45 : 1.6 + Math.random(), s: s * (c ? 1.7 : 1.3), c }); } };
const step = dt => {
  if (!S) return; const T0 = 1.5, k = S.k, h = S.h, p = S.sp.p, before = S.t; const sl = S.t > T0 - .12 && S.t < T0 + 1.5 ? .42 : 1; S.t += dt * sl; const t = S.t - T0, big = Math.min(5.5, 1.1 + Math.cbrt(S.arm.e || .4) * .82);
  if (!S.drag) S.az = S.az0 + Math.sin(S.t * .32) * .34;
  // подлёт
  const F = (v, a) => { v.position.copy(a); v.lookAt(a.clone().add(S.d)); };
  if (S.w) { const q = k === 'cl' || k === 'nap' ? 1 : 1; S.w.visible = t < 0; if (t < 0) { const u = 1 + t / T0, a = S.from.clone().lerp(p, u * u * .3 + u * .7).addScaledVector(S.d, -S.wl - (k === 'air' ? 1.2 : k === 'frag' ? .8 : 0)); if (k === 'cl') a.y += 5 * (1 - 0); F(S.w, a); } }
  // удар
  if (before < T0 && S.t >= T0) { if (k !== 'gun') { boomFx(k === 'cl' ? p.clone().add(V(0, 6, 0)) : p, k === 'heat' ? 1.6 : k === 'cl' ? 1 : big, k === 'nap' ? 6 : 13); S.shake = .5; o_boom && o_boom(k); } }
  if (S.jet) { const u = sm(t / .16), f = 1 - sm((t - .7) / .5); S.jet.material.opacity = t > 0 ? .95 * f : 0; S.jet.scale.set(1, Math.max(.001, 3.1 * u), 1); }
  hot.position.copy(p); hot.intensity = t > 0 && k !== 'gun' ? 260 * Math.exp(-t * 3.5) * (big / 3) : 0;
  if (k === 'he' || k === 'frag' || k === 'air') { const u = cl(t / .9, 0, 1); S.wave.visible = t > 0 && u < 1; S.wave.position.copy(p); S.wave.scale.setScalar(.2 + big * 1.6 * Math.sqrt(u)); S.wave.material.uniforms.o.value = 1.1 * (1 - u); }
  const A = S.ln.geometry.attributes.position; let on = 0;
  S.rays.forEach((r, i) => { let a, b; if (k === 'gun') { const u = (t + 1.1 - r.t) / .22; if (u > 0 && u < 1.25) { const e = p.clone().add(r.o); if (S.spot === 'side') e.set(p.x + r.o.x, p.y + r.o.z * .6, p.z); if (S.spot === 'rear' || S.spot === 'front') e.set(p.x, p.y + r.o.x * .4, p.z + r.o.z); a = e.clone().addScaledVector(S.d, -14 * (1 - Math.min(1, u))); b = a.clone().addScaledVector(S.d, -1.3); on = 1; if (u >= 1 && !r.h) { r.h = 1; boomFx(e, .32, 3); } } else a = b = p; } else if (k === 'cl') a = b = p; else { const u = cl(t / .5, 0, 1); a = p.clone().addScaledVector(r.d, r.l * Math.sqrt(u)); b = p.clone().addScaledVector(r.d, r.l * Math.sqrt(u) * .55); on = 1; } A.setXYZ(i * 2, a.x, a.y, a.z); A.setXYZ(i * 2 + 1, b.x, b.y, b.z); }); A.needsUpdate = true;
  S.ln.material.opacity = k === 'gun' ? 1 : t > 0 ? .95 * (1 - sm((t - .35) / .7)) * on : 0;
  if (S.sub) S.rays.forEach((r, i) => { const m = S.sub[i], u = (t - r.t * .5) / .8; m.visible = u > 0 && u < 1; if (m.visible) m.position.set(p.x + r.o.x * (.1 + .9 * u), 8 - 7.9 * u * u + (Math.abs(r.o.x) < 3 && Math.abs(r.o.z) < 1.6 ? 1.6 * u : 0), r.o.z * (.1 + .9 * u)); if (u >= 1 && !r.h) { r.h = 1; boomFx(V(p.x + r.o.x, Math.abs(r.o.x) < 3 && Math.abs(r.o.z) < 1.6 ? 1.8 : .15, r.o.z), .6, 4); } });
  if (k === 'nap' && t > 0 && t < 4 && Math.random() < dt * 34) { const m = spr('glow', .8, { add: 1, c: '#ff8a3a' }); m.position.set(p.x + (Math.random() - .5) * 8, .1, (Math.random() - .5) * 6); root.add(m); S.fx.push({ m, v: V(0, 2.2 + Math.random() * 2, 0), t: 0, l: .9, s: 1.7, c: 1 }); }
  for (const [id, at, lv] of h.hit) if (t > at * 1.4 && !S.done.has(id)) { S.done.add(id); for (const m of S.M.parts) if (m.userData.id === id) { m.userData.st = lv; m.userData.t0 = S.t; } }
  const ammo = h.hit.some(q => q[2] === 2 && S.M.parts.some(m => m.userData.id === q[0] && m.userData.ammo)); if (ammo && t > 1.15 && !S.blow) { S.blow = 1; boomFx(V(S.tg === 'tank' ? -1.8 : -.6, 2, 0), 3, 14); S.shake = .7; o_boom && o_boom('he'); }
  for (const m of S.M.parts) { const u = m.userData, c = u.st === 2 ? COL.dead : u.st === 1 ? COL.hit : u.id === 'trk' ? '#5b6d80' : COL.ok; m.material.color.lerp(new T.Color(c), Math.min(1, dt * 9)); const e = u.st ? .55 + .35 * Math.sin((S.t - u.t0) * 7) * Math.exp(-(S.t - u.t0) * .8) : 0; m.material.emissive.set(c).multiplyScalar(e * .8); }
  S.fx = S.fx.filter(e => { e.t += dt * sl; const u = e.t / e.l; if (u >= 1) { root.remove(e.m); e.m.material.dispose(); return false; } e.v.multiplyScalar(Math.exp(-dt * 1.6)); e.m.position.addScaledVector(e.v, dt * sl); e.m.scale.setScalar(e.s * (.35 + .65 * Math.sqrt(u))); e.m.material.opacity = (e.c ? 1 : .7) * (1 - u * u); return true; });
  if (S.t > S.T && S.loop) { const q = S; start(q.arm, q.spot); S.az0 = q.az0; }
  if (S.shake > 0) S.shake -= dt * 1.3;
};
let o_boom = null;
const camera = asp => { if (!S) return; const D = S.D * Math.max(1, 1.15 / asp), c = S.tg === 'plane' ? V(-.4, .2, 0) : V(0, S.tg === 'sam' ? 2 : 1.15, 0), q = Math.max(0, S.shake || 0) * .16; cam.aspect = asp; cam.position.set(c.x + Math.sin(S.az) * Math.cos(S.el) * D + (Math.random() - .5) * q, c.y + Math.sin(S.el) * D + (Math.random() - .5) * q, c.z + Math.cos(S.az) * Math.cos(S.el) * D); cam.lookAt(c); cam.updateProjectionMatrix(); };
return { init, start, stop, step, camera, kindOf, hitList, SPOTS, get S() { return S; }, get scene() { return scene; }, get cam() { return cam; }, set boom(f) { o_boom = f; } };
})();
