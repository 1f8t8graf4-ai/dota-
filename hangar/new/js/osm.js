// Осмотр на весь экран: снаружи, разрез, рентген, по частям, чертёж. Модель и обзорщик новые, старые файлы не нужны.
import { V4 } from './v4.js';
import { OSM } from './osm-data.js';
import { HUE, OSMW } from './osm-arms.js';
import { CARD, partCard } from './osm-card.js';
import { ARMS } from './data.js';
import { ACT, snd } from './osm-act.js';
const BASE = 'm4/', MEM = {}, $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)], clamp = (a, b, x) => Math.min(b, Math.max(a, x)), sm = x => x * x * (3 - 2 * x);
const MODES = [['out', 'Снаружи'], ['cut', 'Разрез'], ['xray', 'Рентген'], ['apart', 'По частям'], ['draw', 'Чертёж']];
const wide = matchMedia('(min-width:900px)'), touch = matchMedia('(pointer:coarse)').matches, slow = matchMedia('(prefers-reduced-motion:reduce)');
const tex = (n, srgb) => new Promise((ok, no) => new V4.TL().load(BASE + n + (window.VKH && VKH[n] ? '?v=' + VKH[n] : ''), t => { if (srgb) t.colorSpace = 'srgb'; ok(t); }, undefined, no));

const vitOn = () => { let k = null; try { k = localStorage.getItem('vk_vit'); } catch (e) { } return k === null ? (wide.matches ? 1 : 0) : +k; };
const GRP = { 355: 'x25' }, grp = w => GRP[w] || 'w' + w, ARMN = Object.fromEntries(Object.keys(ARMS).map(w => [grp(w), w]));   // оружие: номер в игре и имя файла модели
// app: куда вставить. api.pane(): сколько места занимает панель страницы, api.head(): ширина названия слева сверху
export function osm(app, id, part, api) {
  // размеры панели и названия меряем не чаще четырёх раз в секунду: на каждый кадр это дорого
  const memo = f => { let x, t = 0; const g = () => { const n = performance.now(); if (x === undefined || n - t > 250) { x = f(); t = n; } return x; }; g.off = () => { x = undefined; }; return g; };
  const pane = memo(() => api.pane ? api.pane() : { r: 0, b: 0 }), headW = memo(() => api.head ? api.head() : 350);
  const D = OSM[id], S = MEM[id] = MEM[id] || { mode: 'out', arms: 1, sys: 'all', z: D.cut.at, pre: wide.matches ? 2 : 0, T: 0, vit: vitOn() }, plane = id === 'su25';
  const CD = CARD[id] || {}, P = D.parts.map(p => ({ id: p[0], k: p[1], n: p[2], v: p[3], c: CD[p[0]] || { t: '' } })), byId = Object.fromEntries(P.map(p => [p.id, p]));
  const inside = k => k !== 'x25/*' && !k.startsWith('ext/') && !(k.startsWith('x25/') && /(dome|head|ctl|canards|fwd|motor|aft|wings|tailcap|lugs|apu|nozzle|hatch|band|conduit)$/.test(k)) && !(k[0] === 'w' && D.wpn && D.ext.includes(k.split('/')[1])) && !/^w\d+\/\*$/.test(k);
  let v, full = 0, alive = true, sel = null, step = -1, lab = [], ready = 0, play = 0, idle = 0, drawn = 0, sub = -1, held = 0, drift = 0, lost = null, pv = null, G = null, act = null, flm = null, fwas = null, aT = 0, ap = 0, fast = 0, clock = 0, mk = 0, st0 = -1, hung = [], mark = null;
  const AC = ACT[id] || {}, X = {};   // X: ручки к деталям для сцен «в действии»
  app.innerHTML = `<div class="oz" data-id="${id}"><div class="oc">${D.wpn ? `<img class="op" src="m4/${D.img}.webp" alt="">` : `<picture class="op pz"><source media="(max-aspect-ratio:1/1)" srcset="img/zal-${id}-v.webp"><img src="img/zal-${id}.webp" alt="" fetchpriority="high"></picture>`}<div class="ow" role="status">Загружаю модель</div></div><svg class="ol" aria-hidden="true"></svg><div class="onm"></div><div class="od" hidden></div>
<div class="ob4"><button type="button" class="btn" data-x="list" aria-expanded="false">Детали</button>${ACT[id] ? '<button type="button" class="btn" data-x="acts">В действии</button>' : ''}<button type="button" class="btn" data-x="fit">Вернуть вид</button><button type="button" class="btn gx" data-x="gfx" aria-expanded="false" aria-label="Графика"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/></svg><span>Графика</span></button><div class="gq" hidden></div></div>
<aside class="oa" hidden aria-live="polite"></aside>
<div class="of"><div class="ox4"></div><div class="om" role="group" aria-label="Режим осмотра">${MODES.filter(m => m[0] !== 'draw' || !D.wpn).map(m => `<button type="button" data-m="${m[0]}">${m[1]}</button>`).join('')}</div></div></div>`;
  const oz = $('.oz', app), aside = $('.oa', oz), ctx = $('.ox4', oz), svg = $('.ol', oz), names = $('.onm', oz), wait = $('.ow', oz), dr = $('.od', oz);

  /* ---------- состояние модели ---------- */
  const has = (L, k) => L.includes(k) || L.includes(k.split('/')[0] + '/*'), key = q => (q.g.o.eng2 ? 'eng' : q.g.n) + '/' + q.p.split('.')[0], spare = k => k === 'sys/gunrnd' || k === 'sys/guncase' || k === 'sys/gunbelt' || k === 'cab/pilot' && S.mode !== 'xray', sysOf = Object.fromEntries(D.sys.map(s => [s[0], s]));
  const css = c => `rgb(${c.map(q => Math.round(255 * q ** .6)).join()})`, hues = () => D.sys.flatMap(s => [[s[2], (s[5] ? s[5][3] : s[1]) + (s[2] === HUE.bang ? s[5] ? ': могут взорваться' : ': может взорваться' : s[2] === HUE.burn ? ': может гореть' : '')], ...(s[5] ? [[s[5][1], s[5][2]]] : [])]);
  const ghostGlass = k => k === 'ext/glass1' || k === 'ext/glass2';
  const skin = q => { const p = q.p.split('.')[0]; return /^(seeker|seek|gyro|noz|nozzle|ctl)$/.test(p) || /^w(366|186)$/.test(q.g.n) || (q.g.n === 'x25' ? !inside('x25/' + p) : (OSMW[q.g.n.slice(1)] || { ext: [p] }).ext.includes(p)); };
  // белый зал: горит, пока смотрим машину; для рентгена, действия и чертежа свет гаснет
  function lamp() { const dk = S.mode === 'xray' || act, on = !flm || flm.hall; if (v) { v.Mo.uniforms.uHl.value.x = on && v.hl ? 1 : 0; v.glow(dk ? 0 : 1, slow.matches); } const day = on && !flm && !dk && S.mode !== 'draw', x = oz.closest('.mx'); oz.classList.toggle('day', day); x && x.classList.toggle('day', day); }
  // надпись на дальней стене: с одной стороны заводской номер, с другой прозвище
  // главная: машина медленно поворачивается, пока её не тронули. Сначала картинка становится резкой, потом начинается поворот
  let spin = 0; const hm = () => !!(api.home && api.home());
  const hyaw = (D.home[0] - 90) * Math.PI / 180;   // стена с надписью стоит напротив исходного вида
  async function letters() { const W = D.wall || [D.n || '', D.n || '']; if (!W[0]) return; try { await document.fonts.load('600 200px Geo', W.join('')); } catch (e) { } if (!alive || !v) return; const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'alphabetic'; W.forEach((t, i) => { let s = 460; do { x.font = `600 ${s}px Geo,sans-serif`; } while (x.measureText(t).width > 1960 && (s -= 10) > 60); x.fillText(t, 1024, 512 * i + 256 + s * .36); }); const s = plane ? 1 : 1.75 / D.stand[2]; v.hall({ x: D.stand[0], y: floor(), s, yaw: hyaw, tx: c, tw: 27, ty: 1.1 }); lamp(); }
  // на чём стоит машина: 0 подставка, 1 выпущенное шасси, 2 лежит на брюхе (глава истории)
  let base = -1, gz = 0; const floor = () => base === 1 ? D.gear.y : base === 2 ? D.gear.b : plane ? D.stand[1] - 2.15 : D.stand[1] - D.stand[2];
  const onleg = () => plane && D.gear && S.mode === 'out' && !act && (flm ? flm.gnd === 'wheels' : S.whl) ? 1 : 0;
  function ground(f) {
    if (!v || !D.stand || !ready) return; let g = flm && flm.gnd === 'belly' && S.mode === 'out' ? 2 : onleg(); if (g === 1 && gz < 2) { if (!gz) { gz = 1; v.add(BASE, 'gz', { axis: D.axis }).then(() => { gz = 2; if (alive) { paint(); see(); } }); } g = 0; } if (g === base && !f) return; const old = base; base = g; const s = D.stand, y = floor();
    if (plane) { v.stand(g ? { x: s[0], y1: y + .1, y0: y, r: .085, R: 4.3, F: 15, bare: 1 } : { x: s[0], y1: s[1], y0: y, r: .085, R: 4.3, T: .46, F: 15 }); v.fl = g ? y + .10 : null; v.Mo.uniforms.uHl.value.z = y; for (const q of v.G) if (q.o.show) q.at.y = q.n === 'vit' ? y : y + D.row.y; }
    if (old >= 0 && old !== g) { measure(); if (g && !flm) { const n = v.angles(); if (n.e < 3) v.look(v.k.target.clone(), n.a, 3, n.r, slow.matches ? 0 : .5); } }
  }
  // витрина: оружие на тележках рядом с машиной. Грузим после самой машины, по одному
  let vit = 0, hov = 0; const row = () => D.row && S.vit && S.mode === 'out' && !act && !flm && !hm() ? 1 : 0;
  async function shelf() {
    if (!D.row || vit || !v || ready < 2 || !row()) return; vit = 1; await v.add(BASE, 'vit', { axis: D.axis, own: false, show: 1, at: [0, floor(), 0] }); if (!alive) return; paint();
    for (const [w, x, z] of D.row.L) { const g = await v.add(BASE, grp(w), { axis: D.axis, own: false, show: w, at: [x, floor() + D.row.y, z] }); if (!g || !alive) return; paint(); }
    vit = 2; see();
  }
  let tip = null, hq = 0; const over = e => { if (e.pointerType === 'touch' || hq) return; const x = e.clientX, y = e.clientY, b = e.buttons; hq = requestAnimationFrame(() => { hq = 0; if (!alive || !v) return; const w = b || e.target !== v.r.domElement ? 0 : under({ clientX: x, clientY: y }); if (w) { if (!tip) { tip = document.createElement('div'); tip.className = 'otip'; oz.append(tip); } const q = oz.getBoundingClientRect(); tip.textContent = ARMS[w].n; tip.style.transform = `translate(${x - q.left}px,${y - q.top}px)`; tip.hidden = false; } else if (tip) tip.hidden = true; if (w !== hov) { hov = w; v.r.domElement.style.cursor = w ? 'pointer' : ''; paint(); } }); };
  oz.addEventListener('pointermove', over); oz.addEventListener('pointerleave', () => { if (tip) tip.hidden = true; if (hov) { hov = 0; paint(); } });
  // под указателем: какое оружие витрины
  function under(e) {
    if (!vit || !row()) return 0; const r = oz.getBoundingClientRect(), H = 30; let k = 0, best = H; for (const [w, x, z] of D.row.L) { const L = ARMS[w] && OSMW[w] ? OSMW[w].fit[1][0] : 3.7, y = floor() + D.row.y; const s = [v.vec([x, y, z]), v.vec([x + L, y, z])].map(q => { q.project(v.c); return [(q.x + 1) / 2 * r.width, (1 - q.y) / 2 * r.height, q.z]; }); if (s[0][2] > 1) continue; const px = e.clientX - r.left - s[0][0], py = e.clientY - r.top - s[0][1], dx = s[1][0] - s[0][0], dy = s[1][1] - s[0][1], t = clamp(0, 1, (px * dx + py * dy) / (dx * dx + dy * dy || 1)), d = Math.hypot(px - dx * t, py - dy * t); if (d < best) { best = d; k = w; } } return k;
  }
  function paint() { ground(); lamp(); if (row()) shelf(); if (v && v.std) v.std.on = S.mode === 'out' && !act && (!flm || flm.hall || flm.gnd) ? 1 : 0;
    if (!v) return; if (act) { v.state(q => q.g.o.eng2 || q.g.o.arm || q.g.o.show || q.g.n === 'gz' ? 0 : act.state(key(q))); v.tint(() => null); v.flag(() => [1, 0, 0, 0]); v.cut(null); v.U.uGk.value = plane ? .32 : .7; v.move(() => [0, 0, 0]); return marks(); } const m = S.mode, sk = sel ? sel.k : [], hw = step >= 0 ? D.how[step][2] : null;
    v.state(q => {
      const k = key(q), g = q.g; if (g.o.show) return row() && q.p !== 'apu' && (g.n === 'vit' ? v.G.some(a => a.o.show && a.n === q.p) : skin(q)) ? 1 : 0; if (g.n === 'gz') return base === 1 ? 1 : 0; if (spare(k)) return 0; if (g.o.eng2 && /^(duct|shield|extinguisher)$/.test(q.p)) return 0; if (g.o.arm && (!g.on || !S.arms)) return 0; if (!plane && k === 'x25/apu' && m === 'cut' && 0) return 0;
      if (m === 'out') return !plane ? 1 : g.o.arm ? skin(q) ? 1 : 0 : !inside(k) || g.n === 'cab' || g.n === 'eng' && /^(eng_nose|duct|rotor1|rotor2|stator|nozzle|cone)$/.test(q.p) ? 1 : 0;
      if (m === 'cut') return 1;
      if (m === 'apart') return S.T > .001 && has(D.apartHide, k) ? 0 : 1;
      if (m === 'xray') { if (sel && has(sk, k)) return 1; if (g.o.arm) return S.sys === 'gun' || S.sys === 'all' ? 1 : 2; if (S.sys === 'all') { const s = D.sys.some(s => has(s[3], k)); return s ? 1 : inside(k) || g.n === 'fr' ? 0 : ghostGlass(k) ? 0 : 2; } if (has(sysOf[S.sys][3], k)) return 1; return inside(k) || g.n === 'fr' || ghostGlass(k) ? 0 : 2; }
      return 1;
    });
    v.tint(q => { const k = key(q); if (q.g.o.show) { const me = q.g.n === 'vit' ? 0 : q.g.o.show, c = mark !== null && (hung.find(a => a.n === mark) || {}).w; return me && (me === hov || me === +c) ? [1, .62, .18, .24] : null; } if (mark !== null && !sel && m === 'out') return q.g.o.arm && q.g.n === (v.G.find(g => g.on && g.node === mark) || {}).n ? [1, .62, .18, .30] : null; if (hw) return hw.includes(k) ? [1, .58, .14, .42] : [.012, .015, .018, .74]; if (sel && has(sk, k)) { const L = sub >= 0 && sel.c.p ? sel.c.p[sub][1] : null; if (L) return has(L, k) ? [1, .60, .14, .62] : [.012, .015, .018, .46]; return m === 'xray' ? [1, .74, .30, .52] : [1, .62, .18, .30]; } if (flm && flm.raw) return null; if (sel && m === 'cut') return [.012, .015, .018, .48]; if (m === 'xray') { const ar = q.g.o.arm, s = S.sys === 'all' ? D.sys.find(s => has(s[3], k) || ar && s[0] === 'gun') : sysOf[S.sys]; if (s && (has(s[3], k) || ar && s[0] === 'gun')) return [...(s[5] && has(s[5][0], k) ? s[5][1] : s[2]), S.sys === 'all' ? .84 : .74]; } return null; });
    v.flag(q => { const k = key(q), sym = m === 'apart' && q.sym ? 1 : 0; return [m === 'cut' && D.cut.keep.includes(k) || m !== 'cut' ? 1 : 0, 0, sym, 0]; });
    v.cut(m === 'cut' ? S.z : null); v.U.uGk.value = plane ? .50 : .7; split(); marks();
  }
  // разлёт
  const AP = D.apart.map(a => ({ k: a[0], o: a[1], t: a[2] }));
  function plan() { for (const q of v.names) if (q) { const k = key(q), a = AP.find(a => a.k.includes(k)) || AP.find(a => a.k.includes(k.split('/')[0] + '/*')); q.ap = a || null; const f = a && a.o[3] || 0, s = q.g.at.z < -.5 ? -1 : 1; q.sym = f === 1 && q.g.n !== 'eng' || f === 1 && q.g.n === 'eng' && /^(duct|shield|extinguisher)$/.test(q.p); q.zs = f ? s : 1; } }
  function split() { if (!v) return; const T = S.mode === 'apart' ? S.T : 0; v.move(q => { if (q.g.n === 'vit') { const c = D.row.L.find(c => grp(c[0]) === q.p); return [c[1] - c[3], 0, c[2] - c[4]]; } const a = q.g.o.show ? null : q.ap; if (!a || !T) return [0, 0, 0]; const e = sm(clamp(0, 1, (T - a.t) / .55)); return [a.o[0] * e, a.o[1] * e, a.o[2] * e * (q.sym ? 1 : q.zs)]; }); }

  /* ---------- камера ---------- */
  const mid = () => { const f = D.fit, a = [0, 1, 2].map(i => (Math.min(...f.map(p => p[i])) + Math.max(...f.map(p => p[i]))) / 2); return a; };
  const air = () => wide.matches ? 1.14 : 1.01;
  let R0 = 20; const room = () => { if (flm) { const P = pane(), x = P.r / 2, y = P.b / 2; v.tm = 0; if (ready < 2 || slow.matches) { G = null; v.pad(x, y); } else G = [x, y]; return { w: oz.clientWidth, h: oz.clientHeight, bx: x, by: y }; } const w = oz.clientWidth, h = oz.clientHeight, a = !aside.hidden && !aside.classList.contains('mini'), P = pane(), bx = wide.matches ? (P.r - (a ? aside.offsetWidth + 24 : 0)) / 2 : 0, top = wide.matches ? 58 : P.b ? 34 : 138, of = h - $('.of', oz).offsetTop + 8, bot = P.b ? Math.max(P.b + 22, of) : of, by = !wide.matches && a ? Math.max(0, h - aside.offsetTop - bot) : 0, y = (bot + by - top) / 2; v.tm = wide.matches ? 0 : Math.min(top, bot + by); if (ready < 2 || slow.matches) { G = null; v.pad(bx, y); } else G = [bx, y]; return { w, h, bx, by: (bot + by + top) / 2 }; };
  // центр кадра едет плавно, когда панель выехала или ушла
  const glide = dt => { if (!G) return false; const k = 1 - Math.exp(-dt * 9), x = v.px + (G[0] - v.px) * k, y = v.py + (G[1] - v.py) * k; if (Math.abs(G[0] - x) + Math.abs(G[1] - y) < .4) { v.pad(...G); G = null; } else v.pad(x, y); return true; };
  function measure() { if (!v) return; const f = D.fit.map(p => v.vec(p)), c = mid(); const vr = plane && row(); v.bounds(plane ? [vr ? Math.min(...D.row.L.map(c => c[1])) - .6 : -.9, vr ? floor() : base === 1 ? D.gear.y : -1.1, vr ? Math.min(-7.2, ...D.row.L.map(c => c[2] - .5)) : -7.2] : [0, D.wpn ? -D.fit[2][1] : -.32, D.wpn ? -D.fit[2][1] : -.32], plane ? [14.5, 3.3, vr ? Math.max(7.2, ...D.row.L.map(c => c[2] + .5)) : 7.2] : [D.fit[1][0], D.wpn ? D.fit[2][1] + .15 : .4, D.wpn ? D.fit[2][1] : .32]); v.mid = v.vec(c); const q = room(), px = v.px, py = v.py, tm = v.tm; v.px = q.bx; v.py = q.by; v.tm = 0; R0 = v.fitR(f, 1.05); v.px = px; v.py = py; v.tm = tm; v.k.maxDistance = R0 * 2.2; v.k.minDistance = plane ? 1.1 : .35; v.view(); }
  const whole = (d = .9) => { const c = S.mode === 'apart' && S.T > .3 ? D.apartMid : mid(), k = S.mode === 'apart' ? 1 + (D.apartFit - 1) * S.T : 1, n = v.angles(); v.look(c, n.a, n.e, S.mode === 'apart' ? R0 * k : Math.min(R0, near(c, n.a, n.e) * (plane ? air() : 1.05)), slow.matches ? 0 : d); };
  const refit = () => { if (flm) { measure(); return frame(flm, 0); } if (!v || ready < 2) return measure(); const n = v.angles(), far = n.r > R0 * D.home[2] * .8; measure(); if (!far || held || S.mode === 'cut' && S.pre !== 2) return; if (S.mode === 'apart') return whole(.7); const c = mid(); v.look(c, n.a, n.e, near(c, n.a, n.e) * (plane ? air() : 1.05), slow.matches ? 0 : .6); };   // карточка открылась или закрылась: машина целиком в свободном месте
  const near = (c, a, e) => { const m = v.mid, r = room(), x = v.px, y = v.py, tm = v.tm; v.mid = v.vec(c); v.px = r.bx; v.py = r.by; v.tm = 0; const R = v.fitAt(D.fit.filter(f => S.mode !== 'cut' || Math.abs(f[2]) < 1.2).map(f => v.vec(f)), 1.06, a, e); v.mid = m; v.px = x; v.py = y; v.tm = tm; return R; };
  // машину ещё не трогали: держим её целиком в свободном месте, даже если окно или шрифты встали позже
  const snug = () => { if (!v || ready < 1 || idle || flm || act || sel || S.mode !== 'out') return; pane.off(); headW.off(); measure(); const c = mid(), n = v.angles(), r = near(c, n.a, n.e) * (plane ? air() : 1.05); if (Math.abs(r / n.r - 1) > .03) v.look(c, n.a, n.e, r, ready < 2 || slow.matches ? 0 : .5); };
  function preset(i, d = 1.1) { held = 0; drift = 0; const p = D.cut.p[i]; S.pre = i; S.z = p[1]; v.cut(S.z); const r = p[5] || near(p[2], p[3], p[4]); const rr = r * (wide.matches || !p[5] ? 1 : 1.7); v.look(p[2], p[3], p[4], rr, slow.matches ? 0 : d); if (p[5]) held = rr; control(); marks(); }
  const box = q => { const b = q.box, o = q.off, g = q.g.at; return [[0, 1, 2].map(i => b[0][i] + o.getComponent(i) * (i === 2 && q.sym ? 0 : 1) + g.getComponent(i)), [0, 1, 2].map(i => b[1][i] + o.getComponent(i) + g.getComponent(i))]; };
  function focus(p) {
    const Q = v.names.filter(q => q && !q.g.o.show && (q.g.n !== 'gz' || base === 1) && has(p.k, key(q)) && !(q.g.o.eng2) && q.pts && !(q.g.o.arm && (!q.g.on || q.g.at.z < 0))); if (!Q.length) return; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    const main = Q.filter(q => has([p.k[0]], key(q))).concat(Q.filter(q => !has([p.k[0]], key(q)) && !/fr\//.test(key(q))).slice(0, p.k.length > 6 ? 20 : 3)); for (const q of main) { const two = q.pts[0], b = box(q); if (two) b[0][2] = Math.max(b[0][2], Math.min(...q.pts.slice(1).map(a => a[2])) + (q.sym ? q.off.z : 0)); for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], b[0][i]); hi[i] = Math.max(hi[i], b[1][i]); } }
    const c = lo.map((a, i) => (a + hi[i]) / 2), s = Math.hypot(...lo.map((a, i) => hi[i] - a)); let [a, e] = p.v; if (S.mode === 'cut') { a = clamp(40, 140, Math.abs(a)); e = Math.abs(e); }
    const nar = Math.min(1, (oz.clientWidth - pane().r) / Math.max(200, oz.clientHeight - pane().b)); held = clamp(plane ? 2.2 : .75, R0, s * 2.5 / Math.pow(nar, .7)); drift = 0; v.look(c, a, e, held, slow.matches ? 0 : 1.15);
  }

  /* ---------- подписи: точка на самой детали, текст в столбце сбоку, линии не пересекаются ---------- */
  const MK = () => S.mode === 'draw' || S.mode === 'apart' && play || S.mode === 'out' && !(api.names && api.names()) ? [] : S.mode === 'xray' ? (S.sys === 'all' ? [] : P.filter(p => p.k.some(k => has(sysOf[S.sys][3], k)) && !/^(krylo|korpus|gondola)$/.test(p.id)).slice(0, 7).map(p => p.id)) : S.mode === 'cut' ? D.marks[plane && S.z > .35 ? 'cut1' : 'cut0'] : S.mode === 'apart' ? S.T > .85 ? D.marks.apart : [] : plane && S.arms && hung.length ? D.marks.out.map((m, i) => i === 4 ? top1() : m) : D.marks.out;
  function marks() { const L = hm() || flm || step >= 0 || act ? [] : sel && S.mode !== 'draw' ? [sel] : MK().map(i => byId[i]).filter(Boolean); lab = L.map(p => ({ p, at: null })); names.innerHTML = lab.map((l, i) => `<button type="button" class="oq${sel === l.p ? ' cur' : ''}" data-p="${l.p.id}" data-i="${i}" hidden><i></i><span>${l.p.n}</span></button>`).join(''); svg.innerHTML = ''; clearTimeout(marks.t); marks.t = setTimeout(see, 60); }
  let seeN = 0;
  async function see() {
    if (!v || !alive || !ready || v.fly) return; const my = ++seeN, st = v.stamp, tint = S.mode === 'xray', id = lab.length && !tint ? await v.ids() : null; if (!alive || my !== seeN || st !== v.stamp) return; const cz = v.c.position.z - v.k.target.z, w = oz.clientWidth - pane().r, h = oz.clientHeight - pane().b;
    for (const l of lab) {
      l.at = null; const C = []; for (const k of l.p.k) for (const q of v.names) if (q && q.pts && q.st === 1 && has([k], key(q))) { const two = q.pts[0]; if (S.mode === 'cut' && q.box[0][2] + q.g.at.z < S.z && q.box[1][2] + q.g.at.z > S.z) for (const a of q.pts.slice(1, 5)) C.push(v.vec([a[0], a[1], S.z])); for (const s of two ? cz >= 0 ? [1, -1] : [-1, 1] : [1]) for (const a of q.pts.slice(1, 8)) C.push(v.vec([a[0] + q.off.x + q.g.at.x, a[1] + q.off.y + q.g.at.y, a[2] * s + (q.sym ? q.off.z * s : q.off.z) + q.g.at.z])); if (C.length > 34) break; }
      if (S.mode === 'xray') { l.at = C[0] || null; continue; } let n = 0; for (const c of C) { const s = v.project(c); if (s[2] > 1 || s[0] < 8 || s[1] < 40 || s[0] > w - 8 || s[1] > h - 60) continue; if (++n > 34) break; const q = id(s[0], s[1]); if (q && q.some(q => has(l.p.k, key(q)))) { l.at = c; break; } }
    }
    place();
  }
  function place() {
    if (!v || !lab.length) return; const w = oz.clientWidth - pane().r, H = oz.clientHeight, h = H - pane().b, hw = headW(), B = $$('.oq', names), big = wide.matches, A = []; let x0 = 1e9, x1 = -1e9; lab.forEach((l, i) => { const b = B[i]; if (!b) return; if (!l.at) { b.hidden = true; return; } const s = v.project(l.at); if (s[2] > 1 || s[0] < 0 || s[0] > w || s[1] < 30 || s[1] > h - (h < H ? 10 : 90)) { b.hidden = true; return; } b.hidden = false; if (!l.w) l.w = b.lastChild.offsetWidth; A.push({ l, b, x: s[0], y: s[1] }); x0 = Math.min(x0, s[0]); x1 = Math.max(x1, s[0]); });
    if (!big) { for (const a of A) a.b.style.transform = `translate(${a.x.toFixed(1)}px,${a.y.toFixed(1)}px)`; svg.innerHTML = ''; return; }
    const lb = aside.hidden ? 0 : aside.offsetWidth + 40, right = w - 24; A.sort((a, b) => a.x - b.x); const half = Math.ceil(A.length / 2), L = A.slice(0, half), Rr = A.slice(half), xl = clamp(lb + 235, Math.max(lb + 235, w * .42 + lb / 2), x0 - 60), xr = clamp(w * .5 + lb / 2, right - 190, x1 + 60); let out = '';
    if (A.length > 1 && (x0 - 60 < lb + 235 || x1 + 60 > right - 190 || S.mode === 'cut')) {   // длинный бок: подписи рядами над и под машиной
      const F = S.mode === 'apart' ? A.flatMap(a => [a.y - 62, a.y + 62]) : D.fit.filter(f => S.mode !== 'cut' || Math.abs(f[2]) < 1.2).map(f => v.project(v.vec(f))[1]), ya = clamp(84, Math.max(90, h * .4), Math.min(...F) - 46), yb = clamp(h * .5, h - $('.of', oz).offsetHeight - 58, Math.max(...F) + 46), T = [], U = []; const my = A.map(a => a.y).sort((a, b) => a - b)[A.length >> 1];
      const tall = Math.max(...A.map(a => a.y)) - Math.min(...A.map(a => a.y)) > 170 && S.mode !== 'cut'; A.forEach(a => { const top = tall ? a.y < my : T.length > U.length ? false : U.length > T.length ? true : a.y <= my; (top ? T : U).push(a); });
      for (const [G, y] of [[T, ya], [U, yb]]) { let x = y < 225 ? Math.max(hw, lb + 14) : lb + 14; const W = G.map(a => a.l.w + 10), X = G.map((a, i) => { x = Math.max(x + W[i] / 2, a.x); const q = x; x += W[i] / 2; return q; }); let r = right + 10; for (let i = X.length - 1; i >= 0; i--) { X[i] = Math.min(X[i], r - W[i] / 2); r = X[i] - W[i] / 2; } G.forEach((a, i) => { a.b.dataset.s = 'c'; a.b.style.transform = `translate(${X[i].toFixed(1)}px,${y.toFixed(1)}px)`; const e = y < a.y ? 17 : -17; out += `<path d="M${X[i].toFixed(1)} ${(y + e).toFixed(1)}L${a.x.toFixed(1)} ${a.y.toFixed(1)}"/><circle cx="${a.x.toFixed(1)}" cy="${a.y.toFixed(1)}" r="3.500"${sel === a.l.p ? ' class="cur"' : ''}/>`; }); }
      svg.innerHTML = out; return;
    }
    for (const [G, x, s] of [[L, xl, -1], [Rr, xr, 1]]) { G.sort((a, b) => a.y - b.y); const gap = 34; let y = -1e9; const Y = G.map(a => (y = Math.max(y + gap, a.y))); const over = Y.length ? Math.max(0, Y[Y.length - 1] - (h - 150)) : 0, mean = G.length ? G.reduce((n, a, i) => n + Y[i] - a.y, 0) / G.length : 0; G.forEach((a, i) => { const yy = Math.max((s < 0 ? 240 : 44) + i * gap, Y[i] - Math.max(over, mean)); a.b.style.transform = `translate(${x}px,${yy.toFixed(1)}px)`; a.b.dataset.s = s < 0 ? 'l' : 'r'; out += `<path d="M${x + s * -6} ${yy.toFixed(1)}L${a.x.toFixed(1)} ${a.y.toFixed(1)}"/><circle cx="${a.x.toFixed(1)}" cy="${a.y.toFixed(1)}" r="3.500"${sel === a.l.p ? ' class="cur"' : ''}/>`; }); }
    svg.innerHTML = out;
  }

  /* ---------- кнопки под моделью ---------- */
  const chip = (a, b, on) => `<button type="button" ${a} aria-pressed="${!!on}">${b}</button>`;
  function control() {
    const m = S.mode; $$('[data-m]', oz).forEach(b => b.setAttribute('aria-pressed', !act && b.dataset.m === m)); let h = '';
    if (act) { ctx.innerHTML = `<button type="button" class="btn w" data-g="play">${ap ? 'Пауза' : 'Пуск'}</button><label class="osl"><span>${act.loop ? 'Цикл' : 'Время'}</span><input type="range" min="0" max="1" step=".002" value="${act.loop ? aT % 1 : aT}" aria-label="Перемотка"></label>${act.burst ? chip('data-g="burst"', wide.matches ? act.burst : 'Очередь', fast) : ''}${chip('data-g="snd"', wide.matches ? snd.on ? 'Звук включён' : 'Звук выключен' : 'Звук', snd.on)}<span class="ogn"></span>`; return; }
    if (m === 'out' && plane) h = chip(`data-a="${S.arms ? 0 : 1}"`, 'С ракетами', S.arms) + (D.gear ? chip(`data-l="${S.whl ? 0 : 1}"`, 'На колёсах', S.whl) : '') + (D.row ? chip(`data-w="${S.vit ? 0 : 1}"`, 'Оружие рядом', S.vit) : '');
    if (m === 'cut') h = D.cut.p.map((p, i) => chip(`data-c="${i}"`, p[0], S.pre === i)).join('') + `<label class="osl"><span>Где режем</span><input type="range" min="${D.cut.a}" max="${D.cut.b}" step="${(D.cut.b - D.cut.a) / 400}" value="${S.z}" aria-label="Где проходит срез"></label>`;
    if (m === 'xray') h = chip('data-y="all"', 'Все системы', S.sys === 'all') + D.sys.map(s => chip(`data-y="${s[0]}" style="--c:${css(s[2])}"`, `<i></i>${s[1]}`, S.sys === s[0])).join('');
    if (m === 'apart') h = `<button type="button" class="btn w" data-t="go">${play ? 'Пауза' : S.T >= .999 ? 'Собрать' : S.T <= .001 ? 'Разобрать' : S.dir < 0 ? 'Собрать' : 'Дальше'}</button><label class="osl"><span>Разлёт</span><input type="range" min="0" max="1" step=".002" value="${S.T}" aria-label="Насколько разобрана модель"></label>`;
    if (m === 'draw') h = `<p class="onote">${D.note}</p>`;
    ctx.innerHTML = h; const cur = $('[aria-pressed=true]', ctx); if (cur && ctx.scrollWidth > ctx.clientWidth) ctx.scrollLeft = cur.offsetLeft - ctx.clientWidth / 2 + cur.offsetWidth / 2;
  }
  function card(keep) {
    let h = ''; const x = '<button type="button" class="oxx" data-x="off" aria-label="Закрыть описание">×</button>';
    if (act) h = `<div class="ohd"><div><h2>${act.n}</h2><span class="ogn"></span></div>${x}</div><ol class="ost act">${act.s.map((s, i) => `<li style="counter-reset:s ${i}">${s}</li>`).join('')}</ol><p class="osr">${act.slow}</p>${id === '355' ? '<a class="btn" href="#/poligon/laser">Попробовать на полигоне</a>' : ''}`;
    else if (lost && !sel && wide.matches) h = `<button type="button" class="btn obk" data-p="${lost.id}">Вернуться: ${lost.n}</button>`;
    else if (S.mode === 'xray' && wide.matches) { h = S.sys === 'all' ? oz.clientWidth - pane().r < 1150 ? '' : `<div class="ohd"><h2>Что какого цвета</h2></div><ul class="hue">${hues().map(q => `<li style="--c:${css(q[0])}"><i></i>${q[1]}</li>`).join('')}</ul>` : `<div class="ohd"><h2>${sysOf[S.sys][1]}</h2></div><p>${sysOf[S.sys][4]}</p>`; }
    aside.innerHTML = h; aside.hidden = !h; aside.classList.toggle('mini', !act && !!h); oz.classList.toggle('act', !!act); aside.style.bottom = act && !wide.matches ? oz.clientHeight - $('.of', oz).offsetTop + 10 + 'px' : ''; if (!keep) aside.scrollTop = 0; if (v) room();
  }

  /* ---------- в действии ---------- */
  const actOf = p => Object.keys(AC).find(k => AC[k].card === p.id), nm = {}, exact = k => v.names.filter(q => q && !q.g.o.eng2 && (`${q.g.n}/${q.p}` === k));
  Object.assign(X, { hum: null,
    off: (k, o) => { for (const q of nm[k] || (nm[k] = exact(k))) { v.pd[q.i * 4] = o[0]; v.pd[q.i * 4 + 1] = o[1]; v.pd[q.i * 4 + 2] = o[2]; } },
    vis: (k, on) => { for (const q of nm[k] || (nm[k] = exact(k))) v.pd[q.i * 4 + 3] = on ? 1 : 0; },
    turn: (k, c, ax, a) => { for (const q of nm[k] || (nm[k] = exact(k))) v.turn(q, c, ax, a); },
    hideAll: () => { for (const q of v.names) if (q) v.pd[q.i * 4 + 3] = 0; }, showAll: () => { for (const q of v.names) if (q) v.pd[q.i * 4 + 3] = q.st; },
    tilt: (a, c) => { const r = v.root; r.rotation.y = a; r.position.set(c[0] - c[0] * Math.cos(a) - c[2] * Math.sin(a), 0, c[2] + c[0] * Math.sin(a) - c[2] * Math.cos(a)); r.updateMatrixWorld(true); } });
  function begin(k) {
    if (!v || ready < 2 || !AC[k]) return; if (act) end(1); act = AC[k]; sel = null; lost = null; step = -1; play = 0; held = 0; drift = 0; fast = 0; aT = 0; clock = 0; mk = 0; st0 = -1; ap = 1; sheet(false); v.vis = true; snd.wake(); act.start && act.start(X); paint(); control(); card();
    const c = !wide.matches && act.ph || act.cam, w = oz.clientWidth / oz.clientHeight; room(); v.look(c[0], c[1], c[2], c[3] * (wide.matches ? 1.12 : act.ph ? 1 : clamp(1, 2.5, 1.28 / w)), slow.matches ? 0 : 1.2); if (api.url) api.url('act-' + k);
  }
  function end(quiet) { if (!act) return; act.stop && act.stop(X); act = null; ap = 0; v.fire([]); v.straight(); v.root.rotation.set(0, 0, 0); v.root.position.set(0, 0, 0); v.root.updateMatrixWorld(true); if (quiet) return; paint(); control(); card(); if (api.url) api.url(''); whole(.9); }
  function run(dt) {   // один шаг сцены
    if (ap) { clock += dt; if (act.loop) { aT += dt / act.cyc * (fast ? act.cyc * 25 : 1); if (fast && (fast -= dt) <= 0) { fast = 0; aT = Math.ceil(aT) + .3; mk = act.mark(aT); control(); } } else if (aT < 1) { aT = Math.min(1, aT + dt / act.dur); if (aT >= 1 && !act.hold) { ap = 0; control(); } } }
    if (act.mark) { const n = act.mark(aT); if (n !== mk) { if (ap && n > mk) act.hit(n, fast, Math.min(3, n - mk)); mk = n; } }
    v.fire(act.frame(X, aT, !!fast, clock, !!ap)); v.pt.needsUpdate = true; const i = act.at(aT); if (i !== st0 && !fast) { st0 = i; $$('.ost.act li', aside).forEach((l, k) => l.classList.toggle('on', k === i)); }
    const r = $('.osl input', ctx); if (r && document.activeElement !== r || r && ap) r.value = act.loop ? aT % 1 : aT; const tx = act.note(aT); for (const nt of $$('.ogn', oz)) if (nt.textContent !== tx) nt.textContent = tx;
  }

  /* ---------- действия ---------- */
  function mode(m, quiet) { if (act) end(1); const was = S.mode; S.mode = m; play = 0; step = -1; if (m !== 'apart') S.T = 0; sheet(m === 'draw'); if (m === 'draw') sel = null; if (v) v.vis = m !== 'draw'; paint(); control(); card(); if (!v || quiet) return; if (m === 'cut') preset(D.cut.p[S.pre] ? S.pre : wide.matches ? 2 : 0); else if (m === 'apart') { whole(.9); if (!slow.matches) { S.dir = 1; play = 1; control(); } else { S.T = 1; split(); whole(0); control(); marks(); } } else if (was !== 'draw' && was !== m && m !== 'draw') whole(.9); }
  // запоминаем вид до детали и возвращаем его, когда её закрыли
  function back() { const q = pv; pv = null; if (act) return end(); if (!sel) return; choose(null); if (!v) return; if (!q) return whole(.9); S.mode = q.mode; S.z = q.z; S.pre = q.pre; S.T = q.T; S.sys = q.sys; paint(); control(); card(); const c = mid(); if (q.far && S.mode === 'cut' && S.pre >= 0 && S.pre < 2) preset(S.pre); else if (q.far && S.mode !== 'apart') v.look(c, q.a, q.e, near(c, q.a, q.e) * (plane ? air() : 1.05), slow.matches ? 0 : .9); else v.look(q.t, q.a, q.e, q.r, slow.matches ? 0 : .9); }
  function choose(p, quiet) { if (act) end(1); if (p && !sel && v && ready > 1) { const n = v.angles(); pv = { t: v.k.target.clone(), a: n.a, e: n.e, r: n.r, mode: S.mode, z: S.z, pre: S.pre, T: S.T, sys: S.sys, far: n.r > R0 * .5 }; } sel = p; sub = -1; lost = null; step = -1; if (!p) held = 0; if (p) { const inn = inside(p.k[0]); if (S.mode === 'draw') mode('out', 1); if (S.mode === 'apart' && inn && v && !v.names.some(q => q && q.ap && key(q) === p.k[0])) { S.mode = 'cut'; S.T = 0; play = 0; } if (S.mode === 'apart' && S.T < 1) { S.T = 1; S.dir = -1; play = 0; } if (p.k[0] === 'cab/pilot') { S.mode = 'xray'; S.T = 0; play = 0; } else if (inn && S.mode === 'out') S.mode = 'cut'; if (S.mode === 'cut' && p.w && v) { S.z = Math.max(...v.G.filter(g => g.on && g.n === grp(p.w)).map(g => g.at.z)); S.pre = -1; } else if (S.mode === 'cut' && (inn || plane)) { const q = v && v.names.find(q => q && key(q) === p.k[0] && q.pts); if (q) { const z = q.pts[0] || Math.abs(q.pts[1][2]) > .3 ? Math.max(...q.pts.slice(1).map(a => a[2] + q.g.at.z)) * .5 + Math.min(...q.pts.slice(1).map(a => a[2] + q.g.at.z)) * .5 : 0; S.z = Math.abs(z) < (plane ? .28 : .09) ? 0 : z; S.pre = -1; } } if (S.mode === 'xray') { const s = D.sys.find(s => p.k.some(k => s[3].includes(k))) || D.sys.find(s => p.k.some(k => has(s[3], k))); if (s) S.sys = s[0]; } }
    paint(); control(); card(); if (p && v && !quiet) focus(p); if (api && api.url) api.url(p ? p.id : ''); }
  function sheet(on) { dr.hidden = !on; oz.classList.toggle('dr', on); if (on && !drawn) { drawn = 1; dr.innerHTML = drawing(); } }
  function drawing() {
    const pl = plane, W = pl ? { side: [15.5, 4.38], top: [15.5, 14.5], front: [14.5, 4.38] } : { side: [3.79, .62], top: [3.79, .62], front: [.62, .62] }, f = pl ? 'su25' : 'x25', fig = (k, n, dim) => `<figure class="d-${k}" style="--w:${W[k][0]};--h:${W[k][1]}"><div class="dg"><img src="${BASE}d-${f}-${k}.webp" srcset="${BASE}d-${f}-${k}-3.webp ${Math.round(W[k][0] * (pl ? 37.5 : 162))}w, ${BASE}d-${f}-${k}-2.webp ${Math.round(W[k][0] * (pl ? 75 : 325))}w, ${BASE}d-${f}-${k}.webp ${Math.round(W[k][0] * (pl ? 150 : 650))}w" sizes="calc(${W[k][0]}*${wide.matches ? pl ? "min((100dvh - 300px)/14.5,(100vw - 220px)/31.5)" : "min((100dvh - 420px)/1.5,(100vw - 200px)/4.7)" : pl ? "(100vw - 76px)/15.5" : "(100vw - 40px)/3.79"})" alt="${n}">${dim}</div><figcaption>${n}</figcaption></figure>`;
    const hd = (x0, x1, y, t, tot) => `<span class="dh" style="left:${x0 / tot * 100}%;width:${(x1 - x0) / tot * 100}%;${y}"><b>${t}</b></span>`, vd = (y0, y1, x, t, tot) => `<span class="dv" style="top:${y0 / tot * 100}%;height:${(y1 - y0) / tot * 100}%;${x}"><b>${t}</b></span>`;
    return `<div class="dw${pl ? '' : ' x'}">${pl ? fig('top', 'Сверху', vd(.07, 14.43, 'left:-30px', '14,36 м', 14.5)) + `<div class="dc">${fig('side', 'Сбоку, шасси убрано', hd(.08, 15.38, 'bottom:-30px', '15,3 м со штангой', 15.5))}${fig('front', 'Спереди', '')}</div>` : fig('side', 'Сбоку', hd(.03, 3.75, 'bottom:-30px', '3,72 м', 3.79)) + fig('top', 'Сверху', '') + fig('front', 'Спереди, размах крыльев 0,82 м', '')}</div>`;
  }
  // отдалил камеру: деталь отпускаем, взгляд плавно возвращается к целой машине
  const loose = () => { if (flm || !held || !v || v.fly || v.c.position.distanceTo(v.k.target) < held * 1.45) return; held = 0; drift = 1; if (sel) { const p = sel; pv = null; choose(null, 1); if (wide.matches) { lost = p; card(); } } };
  const tick = dt => { const g = glide(dt); if (spin === 1 && hm() && ready > 1 && !v.fly && !flm && S.mode === 'out') { const n = v.angles(); v.place(n.a + Math.min(dt, .05) * 5, n.e, n.r); return true; } return live(dt) || g; };
  const live = dt => { if (act) { if (ap || st0 < 0) { run(dt); return true; } return false; } if (drift && !v.fly) { const c = v.vec(S.mode === 'apart' && S.T > .3 ? D.apartMid : mid()).sub(v.k.target); if (c.length() < .02) drift = 0; else { c.multiplyScalar(1 - Math.exp(-dt * 4.5)); v.k.target.add(c); v.c.position.add(c); } return true; } if (!play || S.mode !== 'apart') return false; const was = S.T; S.T = clamp(0, 1, S.T + S.dir * dt / 9); split(); const k = 1 + (D.apartFit - 1) * S.T; if (!v.fly && !idle) { const n = v.angles(), c = mid(), t = v.vec(c).lerp(v.vec(D.apartMid), S.T); v.k.target.lerp(t, .08); v.place(n.a + dt * 4, n.e, n.r + (R0 * k - n.r) * .05); } const r = $('.osl input', ctx); if (r) r.value = S.T; if (S.T >= 1 || S.T <= 0) { play = 0; paint(); control(); } else if ((was <= .001) !== (S.T <= .001)) paint(); return true; };

  app.onclick = e => {
    const b = e.target.closest('button,a'); if (!b || !oz.contains(b)) return; const d = b.dataset;
    if (d.x === 'off') return back(); if (d.gq) { gq = d.gq; mem('vk_gq', gq); if (v) { v.quality(gq); if (!v.Q.auto) sheets(); } gfx(1); $(`[data-gq=${gq}]`, gp).focus({ preventScroll: true }); return; } if (d.x === 'gfx') return gfx(gp.hidden); if (d.x === 'fit') return home(); if (d.x === 'list' || d.x === 'acts') { if (act) end(); return api.tab(d.x === 'list' ? 'u' : 'd'); }
    if (d.g === 'play') { snd.wake(); if (!ap && !act.loop && aT >= 1) { aT = 0; clock = 0; } ap = ap ? 0 : 1; run(0); return control(); } if (d.g === 'snd') { snd.wake(); snd.set(!snd.on); return control(); } if (d.g === 'burst') { snd.wake(); fast = .9; ap = 1; return control(); }
    if (!v && d.m !== 'draw') return; if (d.m) { sel = null; pv = null; lost = null; if (api.url) api.url(''); return mode(d.m); } if (d.a !== undefined) { S.arms = +d.a; paint(); return control(); } if (d.l !== undefined) { S.whl = +d.l; paint(); return control(); } if (d.w !== undefined) { S.vit = +d.w; mem('vk_vit', d.w); measure(); paint(); return control(); } if (d.c !== undefined) { if (sel) { sel = null; paint(); card(); } return preset(+d.c); } if (d.y) { S.sys = d.y; sel = null; paint(); control(); return card(); }
    if (d.t === 'go') { if (play) play = 0; else { if (S.T >= .999) S.dir = -1; else if (S.T <= .001) S.dir = 1; play = 1; idle = 0; } marks(); return control(); }
    if (d.k !== undefined) { sub = sub === +d.k ? -1 : +d.k; paint(); $$('[data-k]', aside).forEach(q => q.setAttribute('aria-pressed', sub === +q.dataset.k)); return; }
    if (d.p) return choose(sel === byId[d.p] ? null : byId[d.p]);
  };
  ctx.oninput = e => { const x = +e.target.value; if (act) { ap = 0; fast = 0; aT = act.loop ? Math.floor(Math.max(1, aT)) + Math.min(x, .999) : x; mk = act.mark ? act.mark(aT) : 0; run(0); const b = $('[data-g=play]', ctx); if (b) b.textContent = 'Пуск'; return; } if (S.mode === 'cut') { S.z = x; S.pre = -1; v.cut(x); $$('[data-c]', ctx).forEach(b => b.setAttribute('aria-pressed', 'false')); marks(); } else if (S.mode === 'apart') { const z = S.T <= .001; play = 0; S.T = x; if (z !== (x <= .001)) paint(); split(); const b = $('[data-t]', ctx); b.textContent = x >= .999 ? 'Собрать' : 'Разобрать'; S.dir = x >= .999 ? -1 : 1; marks(); } };
  const keys = e => { if (flm || e.key !== 'Escape' || $('#dlg', document)?.open) return; if (!gp.hidden) { gfx(0); return gx.focus(); } if (act) return end(); if (sel) back(); else api.close(); }; addEventListener('keydown', keys);
  const re = () => { if (!v) return; measure(); room(); card(); control(); marks(); }; wide.addEventListener('change', re);

  /* ---------- графика: качество и счётчик кадров ---------- */
  const GQ = [['auto', 'Авто', 'Подбирает под твою видеокарту'], ['low', 'Низкая', 'Для слабого ноутбука'], ['mid', 'Средняя', 'Плавно почти везде'], ['high', 'Высокая', 'Чётко на экране 4К'], ['ultra', 'Ультра', 'Всё на максимум, нужна мощная видеокарта']], mem = (k, x) => { try { if (x === undefined) return localStorage.getItem(k); localStorage.setItem(k, x); } catch (e) { } return null; };
  let gq = GQ.some(q => q[0] === mem('vk_gq')) ? mem('vk_gq') : 'auto', fpsOn = mem('vk_fps') === '1' || /[?&]fps/.test(location.search), mt = null; const gx = $('.gx', oz), gp = $('.gq', oz);
  const gfx = on => { gp.hidden = !on; gx.setAttribute('aria-expanded', !!on); gx.parentNode.classList.toggle('up', !!on); if (on) gp.innerHTML = `<div role="radiogroup" aria-label="Качество картинки">${GQ.map(q => `<button type="button" role="radio" data-gq="${q[0]}" aria-checked="${q[0] === gq}"><b>${q[1]}</b><span>${q[2]}</span></button>`).join('')}</div><label><input type="checkbox" id="gfps"${fpsOn ? ' checked' : ''}>Показывать кадры в секунду</label>`; };
  gp.addEventListener('change', e => { if (e.target.id === 'gfps') { fpsOn = e.target.checked; mem('vk_fps', fpsOn ? '1' : ''); meter(); } });
  const out = e => { if (!gp.hidden && !e.target.closest('.gq,.gx')) gfx(0); }; addEventListener('pointerdown', out, true);
  // полные листы краски: сразу, если их просят, в «Авто» после первой готовой картинки
  const sheets = () => { if (!plane || full || !v || !v.Q.tex || ready < 1) return; full = 1; (async () => { for (const i of [0, 1]) for (const [a, b, c] of [['uT', 'col', 1], ['uD', 'det', 0]]) { await new Promise(r => setTimeout(r, v.Q.auto ? 300 : 30)); if (!alive) return; const x = await tex(`${b}${i}.webp`, c); if (!alive) return x.dispose(); v.tex({ [a + i]: x }); } })().catch(() => { full = 0; }); };
  // строка со скоростью. Никуда не отправляется
  function meter() {
    if (mt) { mt.remove(); mt = null; } if (!fpsOn) return; const e = mt = document.createElement('div'); e.className = 'fpsl'; e.setAttribute('aria-hidden', 'true'); document.body.append(e); let f = 0, t0 = performance.now();
    const go = () => { if (mt !== e) return; if (!alive) return e.remove(); f++; const n = performance.now(); if (n - t0 > 500 && v && v.ra) { const g = v.r.getContext(), x = g.getExtension('WEBGL_debug_renderer_info'), c = v.r.domElement; e.textContent = `${Math.round(f * 1000 / (n - t0))} к/с, ${c.width}×${c.height}, на ходу ${v.ra.width}×${v.ra.height}, кадр ${v.cost ? v.cost.toFixed(1) : '?'} мс, ${x ? g.getParameter(x.UNMASKED_RENDERER_WEBGL) : ''}`; f = 0; t0 = n; } requestAnimationFrame(go); }; go();
  }
  meter();

  /* ---------- загрузка ---------- */
  (async () => {
    try {
      const q = 's';
      v = new V4($('.oc', oz), { quality: gq, on: (k, a) => { if (k === 'frame') { loose(); place(); if (S.mode === 'xray' && !act) v.U.uGk.value = (plane ? .50 : .7) * clamp(.42, 1, Math.pow(v.c.position.distanceTo(v.k.target) / R0, .55)); } if (k === 'rest') see(); if (k === 'start') { idle = 1; spin = -1; oz.classList.add('mv'); } if (k === 'still' && hm() && !spin && !slow.matches) spin = 1; if (k === 'still' && (!v.Q.auto || (v.cost || 99) < 60 && v.r.domElement.width > 2300)) sheets(); if (k === 'size') { pane.off(); headW.off(); measure(); snug(); } if (k === 'pick') hit(a); } }); v.tick = tick; v.r.domElement.style.touchAction = 'none';
      const first = D.groups.filter(g => !g[1]).map(g => g[0]), rest = D.groups.filter(g => g[1]).map(g => g[0]); const T = {}; const tx = [tex('dec.webp', 1).then(t => { T.uT2 = t; })]; if (plane) for (const i of [0, 1]) tx.push(tex(`col${i}${q}.webp`, 1).then(t => { T['uT' + i] = t; }), tex(`det${i}${q}.webp`).then(t => { T['uD' + i] = t; }));
      const put = (n, o = {}) => v.add(BASE, n, { axis: D.axis, inner: n !== 'ext' && n !== 'x25' && !D.wpn, own: n === 'ext', ...o }); await Promise.all([...tx, ...first.map(n => put(n))]); if (!alive) return; v.tex(T); plan(); control(); pane.off(); headW.off(); measure(); room(); v.look(mid(), D.home[0], D.home[1], near(mid(), D.home[0], D.home[1]) * air()); { const s = D.stand; if (s) v.stand(plane ? { x: s[0], y1: s[1], y0: s[1] - 2.15, r: .085, R: 4.3, T: .46, F: 15 } : { x: s[0], y1: s[1], y0: s[1] - s[2], r: s[2] * .042, R: s[2] * 1.5, T: s[2] * .16, F: s[2] * 7.6 }); v.std && (v.std.on = S.mode === 'out' && !act && !flm); if (s) { v.hl = 1; v.hall({ x: s[0], y: plane ? s[1] - 2.15 : s[1] - s[2], s: plane ? 1 : 1.75 / s[2], yaw: hyaw }); lamp(); letters(); } } ready = 1; if (v.Q.tex && !v.Q.auto) sheets(); oz.classList.add('ok'); wait.textContent = rest.length ? S.mode === 'out' && plane ? 'Загрузка подвесок' : 'Догружаю начинку' : ''; if (flm) film(flm); else { paint(); control(); }
      await Promise.all(rest.map(n => put(n))); if (!alive) return; if (plane) { await put('eng', { at: D.eng2, eng2: 1 }); await hang(want); if (!alive) return; }
      setTimeout(() => { if (alive && row()) shelf(); }, 900); wait.textContent = ''; ready = 2; plan(); if (flm) film(flm); else if (part && byId[part]) choose(byId[part]); else if (part && part.startsWith('act-') && AC[part.slice(4)]) { mode(S.mode, 1); begin(part.slice(4)); } else { mode(S.mode, 1); snug(); } if (mark !== null) aim();
    } catch (e) { if (alive) { wait.textContent = 'Модель не открылась. Обнови страницу или открой в другом браузере.'; console.error(e); } }
  })();
  // подвеска: [{n узел, w номер оружия, at место}]; лишние модели остаются про запас
  let want = api.arms || [], busy = 0;
  async function hang(L) {
    want = L; if (!v || busy) return; busy = 1;
    try { do { L = want; const free = v.G.filter(g => g.o.arm), G = []; for (const a of L) { const n = grp(a.w); let i = free.findIndex(g => g.n === n && g.at.x === a.at[0] && g.at.z === a.at[2]); if (i < 0) i = free.findIndex(g => g.n === n && !L.some(b => grp(b.w) === n && b.at[0] === g.at.x && b.at[2] === g.at.z)); const g = i >= 0 ? free.splice(i, 1)[0] : await v.add(BASE, n, { axis: D.axis, own: false, arm: 1 }); if (!g || !alive) return; G.push([g, a]); if (want !== L) break; }
      if (want === L) { for (const g of v.G) if (g.o.arm) g.on = 0; for (const [g, a] of G) { g.on = 1; g.node = a.n; g.at.set(...a.at); } hung = L; } } while (want !== L); } finally { busy = 0; }
    for (const w of new Set(hung.map(a => String(a.w)))) { const n = grp(w); if (!byId[n]) { const a = ARMS[w]; P.push(byId[n] = { id: n, w, k: [n + '/*'], n: a.n, v: [46, -8], c: CD[n] || { t: a.lead, n: [[a.kg.toLocaleString('ru') + ' кг', a.pod ? 'масса одной' : 'масса'], [String(a.e).replace('.', ',') + ' кг', 'взрывчатки'], [a.d, 'дальность']], u: a.use } }); } }
    plan(); paint();
  }
  const top1 = () => { const L = hung.filter(a => String(a.w) !== '348').concat(hung); return L[0] ? grp(L[0].w) : 'pilony'; };
  function hit(q) { if (ready < 2 || act || flm) return; if (hm()) return location.hash = D.back; oz.classList.add('mv'); if (!q) { if (sel) choose(null); return; } const k = key(q); if (q.g.o.show) return location.hash = '#/o/' + (q.g.n === 'vit' ? q.p === 'x25' ? 355 : q.p.slice(1) : q.g.o.show); if (q.g.o.arm) return api.arm(q.g.node); const p = P.find(p => p.k.includes(k)); if (p) choose(p); }
  control(); if (S.mode === 'draw') sheet(true);
  if (/^127\.|^localhost/.test(location.hostname)) window.OZ = { hung: () => hung, act: () => act, at: x => { ap = 0; aT = x; mk = act.mark ? act.mark(x) : 0; run(0); }, v: () => v, ready: () => ready, see, S, sel: () => sel && sel.id, now: () => { if (v && v.fly) { const f = v.fly; v.k.target.copy(f.t1); v.place(f.a0 + f.da, f.e1, f.r1); v.fly = null; v.k.update(); } if (G) { v.pad(...G); G = null; } } };
  // исходный вид: машина целиком, снаружи, носом к тебе
  function home() { if (!v || ready < 1) return; if (sel) { pv = null; choose(null); } lost = null; if (S.mode !== 'out') mode('out', 1); card(); const c = mid(); measure(); v.look(c, D.home[0], D.home[1], near(c, D.home[0], D.home[1]) * air(), slow.matches ? 0 : .9); }
  function aim() { paint(); if (mark !== null) { if (S.mode !== 'out') mode('out', 1); const c = mid(); const e = D.stand ? 4 : -9; v.look(c, 52, e, near(c, 52, e) * 1.04, slow.matches ? 0 : 1); } else whole(.9); }
  // история: режим и камера для одной главы. null возвращает осмотр как был
  // место за самолётом: картинка под прозрачным холстом, прежняя тает, новая чуть плывёт
  let fon = '';
  function place4(n) { n = n || ''; if (n === fon) return; fon = n; let b = $('.obg', oz); if (!b) { b = document.createElement('div'); b.className = 'obg'; oz.prepend(b); } const old = [...b.children]; old.forEach(q => { q.classList.add('go'); setTimeout(() => q.remove(), slow.matches ? 0 : 1500); }); oz.dataset.fon = n; if (!n) return; const q = document.createElement('i'); q.className = 'f-' + n; if (n !== 'stol') q.style.backgroundImage = `url(img/fon/${n}.webp)`; b.append(q); }
  function film(s) {
    if (!s) { if (!flm) return; const w = fwas; flm = fwas = null; place4(''); oz.classList.remove('nov', 'gnd'); pane.off(); headW.off(); oz.classList.remove('flm'); sel = null; held = 0; if (!v || !w) return; Object.assign(S, w); sheet(false); v.vis = true; if (S.mode === 'draw') S.mode = 'out'; paint(); control(); card(); measure(); const c = mid(); v.look(c, D.home[0], D.home[1], near(c, D.home[0], D.home[1]) * air(), slow.matches ? 0 : 1.4); return; }
    if (act) end(1); if (!fwas) fwas = { mode: S.mode, arms: S.arms, sys: S.sys, z: S.z, pre: S.pre, T: 0 };
    const was = flm; flm = s; place4(s.hall ? '' : s.bg); pane.off(); headW.off(); oz.classList.add('flm'); lost = pv = null; step = -1; play = 0; held = 0; drift = 0; if (!v || ready < 1) return;
    const need = s.m && s.m !== 'out' && s.m !== 'draw'; if (need && ready < 2) { S.mode = 'out'; } else S.mode = s.m || 'out';
    S.arms = s.arms ? 1 : 0; S.sys = s.sys || 'all'; S.T = 0; if (S.mode === 'cut') { S.z = s.z || 0; S.pre = -1; } sel = S.mode === 'xray' && s.p ? byId[s.p] : null;
    sheet(S.mode === 'draw'); v.vis = S.mode !== 'draw'; oz.classList.toggle('nov', !!s.hide); oz.classList.toggle('gnd', !!s.gnd); paint(); control(); card(); if (S.mode !== 'draw') frame(s, was && was.m === 'draw' || slow.matches ? 0 : s.d || 2.2);
  }
  function frame(s, d) {
    room(); if (!wide.matches && s.ph) s = { ...s, ...s.ph }; const c = s.c || mid(), n = Math.min(1, (oz.clientWidth - pane().r) / Math.max(200, oz.clientHeight - pane().b) / 1.35), r = s.r ? s.r / Math.pow(n, .8) : near(c, s.a, s.e) * (s.k || 1); v.k.maxDistance = Math.max(R0 * 2.2, r * 1.1); v.look(c, s.a, s.e, r, d);
  }
  function pickId(a) { const k = a && a.startsWith('act-') ? a.slice(4) : ''; if (k && AC[k]) { if (act !== AC[k]) begin(k); return; } const p = byId[a] || null; if (ready > 1) { if (p !== sel) choose(p); } else part = a; }
  return { osm: 1, sel: pickId, back, film, home(on) { if (on) spin = 0; if (sel) { sel = null; pv = null; } if (S.mode !== 'out') mode('out', 1); if (act) end(1); paint(); control(); }, pane() { pane.off(); headW.off(); if (!v || ready < 1) return; if (S.mode === 'xray') card(1); if (flm) frame(flm, slow.matches ? 0 : 1.2); else if (held || act) room(); else refit(); marks(); }, hang, sub(i) { sub = i; paint(); }, arms(n) { mark = n; if (v && ready > 1) aim(); }, stop() { alive = false; if (act && act.stop) act.stop(X); if (window.OZ) window.OZ = null; if (v) v.stop(); if (mt) mt.remove(); mt = null; removeEventListener('pointerdown', out, true); removeEventListener('keydown', keys); wide.removeEventListener('change', re); app.onclick = null; } };
}
