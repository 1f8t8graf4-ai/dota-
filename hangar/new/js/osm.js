// Осмотр на весь экран: снаружи, разрез, рентген, по частям, чертёж. Модель и обзорщик новые, старые файлы не нужны.
import { V4 } from './v4.js';
import { OSM } from './osm-data.js';
const BASE = 'm4/', MEM = {}, $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)], clamp = (a, b, x) => Math.min(b, Math.max(a, x)), sm = x => x * x * (3 - 2 * x);
const MODES = [['out', 'Снаружи'], ['cut', 'Разрез'], ['xray', 'Рентген'], ['apart', 'По частям'], ['draw', 'Чертёж']];
const wide = matchMedia('(min-width:900px)'), touch = matchMedia('(pointer:coarse)').matches, slow = matchMedia('(prefers-reduced-motion:reduce)');
const tex = (n, srgb) => new Promise((ok, no) => new V4.TL().load(BASE + n, t => { if (srgb) t.colorSpace = 'srgb'; ok(t); }, undefined, no));

export function osm(app, id, part, api) {
  const D = OSM[id], S = MEM[id] = MEM[id] || { mode: 'out', arms: 1, sys: D.sys[0][0], z: D.cut.at, pre: wide.matches ? 2 : 0, T: 0 }, plane = id === 'su25';
  const P = D.parts.map(p => ({ id: p[0], k: p[1], n: p[2], d: p[3], w: p[4], v: p[5] })), byId = Object.fromEntries(P.map(p => [p.id, p]));
  const inside = k => k !== 'x25/*' && !k.startsWith('ext/') && !(k.startsWith('x25/') && /(dome|head|ctl|canards|fwd|motor|aft|wings|tailcap|lugs|apu|nozzle|hatch|band|conduit)$/.test(k));
  let v, alive = true, sel = null, story = null, step = -1, lab = [], ready = 0, play = 0, idle = 0, drawn = 0;
  document.body.classList.add('oz1');
  app.innerHTML = `<div class="oz" data-id="${id}"><div class="oc"><img class="op" src="m4/${D.img}.webp" alt=""><div class="ow" role="status">Загружаю модель</div></div><svg class="ol" aria-hidden="true"></svg><div class="onm"></div><div class="od" hidden></div>
<header class="oh4"><button type="button" class="btn" data-x="close">Закрыть</button><h1>${D.n}<span>${D.nick}</span></h1></header>
<div class="ob4"><button type="button" class="btn" data-x="list" aria-expanded="false">Детали</button><button type="button" class="btn" data-x="story" aria-expanded="false">История</button>${D.how ? '<button type="button" class="btn" data-x="how" aria-expanded="false">Как работает</button>' : ''}</div>
<aside class="oa" hidden aria-live="polite"></aside>
<div class="of"><div class="ox4"></div><div class="om" role="group" aria-label="Режим осмотра">${MODES.map(m => `<button type="button" data-m="${m[0]}">${m[1]}</button>`).join('')}</div></div></div>`;
  const oz = $('.oz', app), aside = $('.oa', oz), ctx = $('.ox4', oz), svg = $('.ol', oz), names = $('.onm', oz), wait = $('.ow', oz), dr = $('.od', oz);

  /* ---------- состояние модели ---------- */
  const has = (L, k) => L.includes(k) || L.includes(k.split('/')[0] + '/*'), key = q => (q.g.o.eng2 ? 'eng' : q.g.n) + '/' + q.p, sysOf = Object.fromEntries(D.sys.map(s => [s[0], s]));
  const ghostGlass = k => k === 'ext/glass1' || k === 'ext/glass2';
  function paint() {
    if (!v) return; const m = S.mode, sk = sel ? sel.k : [], hw = step >= 0 ? D.how[step][2] : null;
    v.state(q => {
      const k = key(q), g = q.g; if (g.o.eng2 && /^(duct|shield|extinguisher)$/.test(q.p)) return 0; if (g.n === 'x25' && plane && !S.arms && m !== 'xray') return 0; if (!plane && k === 'x25/apu' && m === 'cut' && 0) return 0;
      if (m === 'out') return inside(k) && plane ? (/^(cab|eng)\//.test(k) || g.n === 'x25' ? 1 : 0) : 1;
      if (m === 'cut') return 1;
      if (m === 'apart') return S.T > .001 && has(D.apartHide, k) ? 0 : 1;
      if (m === 'xray') { if (g.n === 'x25' && plane && !S.arms) return 0; if (sel && has(sk, k)) return 1; if (S.sys === 'all') { const s = D.sys.some(s => has(s[3], k)); return s ? 1 : inside(k) || g.n === 'fr' ? 0 : ghostGlass(k) ? 0 : 2; } if (has(sysOf[S.sys][3], k)) return 1; return inside(k) || g.n === 'fr' || ghostGlass(k) ? 0 : 2; }
      return 1;
    });
    v.tint(q => { const k = key(q); if (hw) return hw.includes(k) ? [1, .58, .14, .42] : [.012, .015, .018, .74]; if (sel && has(sk, k)) return m === 'xray' ? [1, .74, .30, .52] : [1, .62, .18, .30]; if (sel && m === 'cut') return [.012, .015, .018, .48]; if (m === 'xray') { const s = S.sys === 'all' ? D.sys.find(s => has(s[3], k)) : sysOf[S.sys]; if (s && has(s[3], k)) return [...s[2], S.sys === 'all' ? .62 : .58]; } return null; });
    v.flag(q => { const k = key(q), sym = m === 'apart' && q.sym ? 1 : 0; return [m === 'cut' && D.cut.keep.includes(k) || m !== 'cut' ? 1 : 0, 0, sym, 0]; });
    v.cut(m === 'cut' ? S.z : null); v.U.uGk.value = plane ? .50 : .7; for (const g of v.G) if (g.n === 'x25') g.skin = plane && m === 'out'; split(); marks();
  }
  // разлёт
  const AP = D.apart.map(a => ({ k: a[0], o: a[1], t: a[2] }));
  function plan() { for (const q of v.names) if (q) { const k = key(q), a = AP.find(a => a.k.includes(k)) || AP.find(a => a.k.includes(k.split('/')[0] + '/*')); q.ap = a || null; const f = a && a.o[3] || 0, s = q.g.at.z < -.5 ? -1 : 1; q.sym = f === 1 && q.g.n !== 'eng' || f === 1 && q.g.n === 'eng' && /^(duct|shield|extinguisher)$/.test(q.p); q.zs = f ? s : 1; } }
  function split() { if (!v) return; const T = S.mode === 'apart' ? S.T : 0; v.move(q => { const a = q.ap; if (!a || !T) return [0, 0, 0]; const e = sm(clamp(0, 1, (T - a.t) / .55)); return [a.o[0] * e, a.o[1] * e, a.o[2] * e * (q.sym ? 1 : q.zs)]; }); }

  /* ---------- камера ---------- */
  const mid = () => { const f = D.fit, a = [0, 1, 2].map(i => (Math.min(...f.map(p => p[i])) + Math.max(...f.map(p => p[i]))) / 2); return a; };
  let R0 = 20; const room = () => { const w = oz.clientWidth, h = oz.clientHeight, a = !aside.hidden && !aside.classList.contains('mini'), bx = wide.matches && a ? (aside.offsetWidth + 24) / 2 : 0, top = wide.matches ? 64 : 104, bot = $('.of', oz).offsetHeight + 12, by = !wide.matches && a ? Math.max(0, h - aside.getBoundingClientRect().top - bot) : 0; v.pad(bx, (bot + by - top) / 2); return { w, h, bx, by: (bot + by + top) / 2 }; };
  function measure() { if (!v) return; const f = D.fit.map(p => v.vec(p)), c = mid(); v.bounds(plane ? [-.9, -1.1, -7.2] : [0, -.32, -.32], plane ? [14.5, 3.3, 7.2] : [3.73, .4, .32]); v.mid = v.vec(c); const q = room(), px = v.px, py = v.py; v.px = q.bx; v.py = q.by; R0 = v.fitR(f, 1.05); v.px = px; v.py = py; v.k.maxDistance = R0 * 2.2; v.k.minDistance = plane ? 1.1 : .35; v.view(); }
  const whole = (d = .9) => { const c = S.mode === 'apart' && S.T > .3 ? D.apartMid : mid(), k = S.mode === 'apart' ? 1 + (D.apartFit - 1) * S.T : 1, n = v.angles(); v.look(c, n.a, n.e, R0 * k, slow.matches ? 0 : d); };
  const ang = () => { const n = v.angles(); S.cam = { t: v.k.target.toArray(), a: n.a, e: n.e, r: n.r }; };
  const near = (c, a, e) => { const m = v.mid, r = room(), x = v.px, y = v.py; v.mid = v.vec(c); v.px = r.bx; v.py = r.by; const R = v.fitAt(D.fit.filter(f => S.mode !== 'cut' || Math.abs(f[2]) < 1.2).map(f => v.vec(f)), 1.06, a, e); v.mid = m; v.px = x; v.py = y; return R; };
  function preset(i, d = 1.1) { const p = D.cut.p[i]; S.pre = i; S.z = p[1]; v.cut(S.z); const r = p[5] || near(p[2], p[3], p[4]); v.look(p[2], p[3], p[4], r * (wide.matches || !p[5] ? 1 : 1.7), slow.matches ? 0 : d); control(); marks(); }
  const box = q => { const b = q.box, o = q.off, g = q.g.at; return [[0, 1, 2].map(i => b[0][i] + o.getComponent(i) * (i === 2 && q.sym ? 0 : 1) + g.getComponent(i)), [0, 1, 2].map(i => b[1][i] + o.getComponent(i) + g.getComponent(i))]; };
  function focus(p) {
    const Q = v.names.filter(q => q && has(p.k, key(q)) && !(q.g.o.eng2) && q.pts && !(q.g.n === 'x25' && plane && q.g.at.z < 0)); if (!Q.length) return; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    const main = Q.filter(q => has([p.k[0]], key(q))).concat(Q.filter(q => !has([p.k[0]], key(q)) && !/fr\//.test(key(q))).slice(0, p.k.length > 6 ? 20 : 3)); for (const q of main) { const two = q.pts[0], b = box(q); if (two) b[0][2] = Math.max(b[0][2], Math.min(...q.pts.slice(1).map(a => a[2])) + (q.sym ? q.off.z : 0)); for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], b[0][i]); hi[i] = Math.max(hi[i], b[1][i]); } }
    const c = lo.map((a, i) => (a + hi[i]) / 2), s = Math.hypot(...lo.map((a, i) => hi[i] - a)); let [a, e] = p.v; if (S.mode === 'cut') { a = clamp(40, 140, Math.abs(a)); e = Math.abs(e); }
    const nar = Math.min(1, oz.clientWidth / oz.clientHeight); v.look(c, a, e, clamp(plane ? 2.2 : .75, R0, s * 2.5 / Math.pow(nar, .7)), slow.matches ? 0 : 1.15);
  }

  /* ---------- подписи: точка на самой детали, текст в столбце сбоку, линии не пересекаются ---------- */
  const MK = () => S.mode === 'draw' || S.mode === 'apart' && play ? [] : S.mode === 'xray' ? (S.sys === 'all' ? [] : P.filter(p => p.k.some(k => has(sysOf[S.sys][3], k)) && !/^(krylo|korpus|gondola)$/.test(p.id)).slice(0, 7).map(p => p.id)) : S.mode === 'cut' ? D.marks[plane && S.z > .35 ? 'cut1' : 'cut0'] : S.mode === 'apart' ? S.T > .85 ? D.marks.apart : [] : D.marks.out;
  function marks() { const L = step >= 0 ? [] : sel && S.mode !== 'draw' ? [sel] : MK().map(i => byId[i]).filter(Boolean); lab = L.map(p => ({ p, at: null })); names.innerHTML = lab.map((l, i) => `<button type="button" class="oq${sel === l.p ? ' cur' : ''}" data-p="${l.p.id}" data-i="${i}" hidden><i></i><span>${l.p.n}</span></button>`).join(''); svg.innerHTML = ''; clearTimeout(marks.t); marks.t = setTimeout(see, 60); }
  function see() {
    if (!v || !alive || !ready || v.fly) return; const cz = v.c.position.z - v.k.target.z, w = oz.clientWidth, h = oz.clientHeight; let id = null;
    for (const l of lab) {
      l.at = null; const C = []; for (const k of l.p.k) for (const q of v.names) if (q && q.pts && q.st === 1 && has([k], key(q))) { const two = q.pts[0]; if (S.mode === 'cut' && q.box[0][2] + q.g.at.z < S.z && q.box[1][2] + q.g.at.z > S.z) for (const a of q.pts.slice(1, 5)) C.push(v.vec([a[0], a[1], S.z])); for (const s of two ? cz >= 0 ? [1, -1] : [-1, 1] : [1]) for (const a of q.pts.slice(1, 8)) C.push(v.vec([a[0] + q.off.x + q.g.at.x, a[1] + q.off.y + q.g.at.y, a[2] * s + (q.sym ? q.off.z * s : q.off.z) + q.g.at.z])); if (C.length > 34) break; }
      if (S.mode === 'xray') { l.at = C[0] || null; continue; } let n = 0; for (const c of C) { const s = v.project(c); if (s[2] > 1 || s[0] < 8 || s[1] < 60 || s[0] > w - 8 || s[1] > h - 60) continue; if (++n > 34) break; id = id || v.ids(); const q = id(s[0], s[1]); if (q && q.some(q => has(l.p.k, key(q)))) { l.at = c; break; } }
    }
    place();
  }
  function place() {
    if (!v || !lab.length) return; const w = oz.clientWidth, h = oz.clientHeight, B = $$('.oq', names), big = wide.matches, A = []; let x0 = 1e9, x1 = -1e9; lab.forEach((l, i) => { const b = B[i]; if (!b) return; if (!l.at) { b.hidden = true; return; } const s = v.project(l.at); if (s[2] > 1 || s[0] < 0 || s[0] > w || s[1] < 50 || s[1] > h - 90) { b.hidden = true; return; } b.hidden = false; A.push({ l, b, x: s[0], y: s[1] }); x0 = Math.min(x0, s[0]); x1 = Math.max(x1, s[0]); });
    if (!big) { for (const a of A) a.b.style.transform = `translate(${a.x.toFixed(1)}px,${a.y.toFixed(1)}px)`; svg.innerHTML = ''; return; }
    const right = w - (aside.hidden || aside.classList.contains('mini') ? 0 : aside.offsetWidth + 24) - 24; A.sort((a, b) => a.x - b.x); const half = Math.ceil(A.length / 2), L = A.slice(0, half), Rr = A.slice(half), xl = clamp(250, w * .42, x0 - 60), xr = clamp(w * .5, right - 190, x1 + 60); let out = '';
    if (A.length > 1 && (x0 - 60 < 250 || x1 + 60 > right - 190 || S.mode === 'cut')) {   // длинный бок: подписи рядами над и под машиной
      const F = S.mode === 'apart' ? A.flatMap(a => [a.y - 62, a.y + 62]) : D.fit.filter(f => S.mode !== 'cut' || Math.abs(f[2]) < 1.2).map(f => v.project(v.vec(f))[1]), ya = clamp(96, h * .4, Math.min(...F) - 46), yb = clamp(h * .5, h - $('.of', oz).offsetHeight - 58, Math.max(...F) + 46), T = [], U = []; const my = A.map(a => a.y).sort((a, b) => a - b)[A.length >> 1];
      const tall = Math.max(...A.map(a => a.y)) - Math.min(...A.map(a => a.y)) > 170 && S.mode !== 'cut'; A.forEach(a => { const top = tall ? a.y < my : T.length > U.length ? false : U.length > T.length ? true : a.y <= my; (top ? T : U).push(a); });
      for (const [G, y] of [[T, ya], [U, yb]]) { let x = 20; const W = G.map(a => a.b.lastChild.offsetWidth + 10), X = G.map((a, i) => { x = Math.max(x + W[i] / 2, a.x); const q = x; x += W[i] / 2; return q; }); let r = right + 10; for (let i = X.length - 1; i >= 0; i--) { X[i] = Math.min(X[i], r - W[i] / 2); r = X[i] - W[i] / 2; } G.forEach((a, i) => { a.b.dataset.s = 'c'; a.b.style.transform = `translate(${X[i].toFixed(1)}px,${y.toFixed(1)}px)`; const e = y < a.y ? 17 : -17; out += `<path d="M${X[i].toFixed(1)} ${(y + e).toFixed(1)}L${a.x.toFixed(1)} ${a.y.toFixed(1)}"/><circle cx="${a.x.toFixed(1)}" cy="${a.y.toFixed(1)}" r="3.500"${sel === a.l.p ? ' class="cur"' : ''}/>`; }); }
      svg.innerHTML = out; return;
    }
    for (const [G, x, s] of [[L, xl, -1], [Rr, xr, 1]]) { G.sort((a, b) => a.y - b.y); const gap = 34; let y = -1e9; const Y = G.map(a => (y = Math.max(y + gap, a.y))); const over = Y.length ? Math.max(0, Y[Y.length - 1] - (h - 150)) : 0, mean = G.length ? G.reduce((n, a, i) => n + Y[i] - a.y, 0) / G.length : 0; G.forEach((a, i) => { const yy = Math.max(84 + i * gap, Y[i] - Math.max(over, mean)); a.b.style.transform = `translate(${x}px,${yy.toFixed(1)}px)`; a.b.dataset.s = s < 0 ? 'l' : 'r'; out += `<path d="M${x + s * -6} ${yy.toFixed(1)}L${a.x.toFixed(1)} ${a.y.toFixed(1)}"/><circle cx="${a.x.toFixed(1)}" cy="${a.y.toFixed(1)}" r="3.500"${sel === a.l.p ? ' class="cur"' : ''}/>`; }); }
    svg.innerHTML = out;
  }

  /* ---------- кнопки под моделью ---------- */
  const chip = (a, b, on) => `<button type="button" ${a} aria-pressed="${!!on}">${b}</button>`;
  function control() {
    const m = S.mode; $$('[data-m]', oz).forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m)); let h = '';
    if (step >= 0) { const s = D.how[step]; ctx.innerHTML = `<div class="ohow"><b>${step + 1}. ${s[0]}</b><p>${s[1]}</p><div><button type="button" class="btn" data-h="-1" ${step ? '' : 'disabled'}>Назад</button><button type="button" class="btn w" data-h="1">${step < D.how.length - 1 ? 'Дальше' : 'Готово'}</button>${step === D.how.length - 1 && D.ex ? `<a class="btn" href="${D.ex[0]}">${D.ex[1]}</a>` : ''}</div></div>`; return; }
    if (m === 'out' && plane) h = chip('data-a="1"', 'С ракетами', S.arms) + chip('data-a="0"', 'Без ракет', !S.arms);
    if (m === 'cut') h = D.cut.p.map((p, i) => chip(`data-c="${i}"`, p[0], S.pre === i)).join('') + `<label class="osl"><span>Где режем</span><input type="range" min="${D.cut.a}" max="${D.cut.b}" step="${(D.cut.b - D.cut.a) / 400}" value="${S.z}" aria-label="Где проходит срез"></label>`;
    if (m === 'xray') h = D.sys.map(s => chip(`data-y="${s[0]}" style="--c:rgb(${s[2].map(c => Math.round(255 * c ** .6)).join()})"`, `<i></i>${s[1]}`, S.sys === s[0])).join('') + chip('data-y="all"', 'Все системы', S.sys === 'all');
    if (m === 'apart') h = `<button type="button" class="btn w" data-t="go">${play ? 'Пауза' : S.T >= .999 ? 'Собрать' : S.T <= .001 ? 'Разобрать' : S.dir < 0 ? 'Собрать' : 'Дальше'}</button><label class="osl"><span>Разлёт</span><input type="range" min="0" max="1" step=".002" value="${S.T}" aria-label="Насколько разобрана модель"></label>`;
    if (m === 'draw') h = `<p class="onote">${D.note}</p>`;
    ctx.innerHTML = h; const cur = $('[aria-pressed=true]', ctx); if (cur && ctx.scrollWidth > ctx.clientWidth) ctx.scrollLeft = cur.offsetLeft - ctx.clientWidth / 2 + cur.offsetWidth / 2;
  }
  function card() {
    let h = ''; const x = '<button type="button" class="oxx" data-x="off" aria-label="Закрыть описание">×</button>';
    if (sel) { const s = S.mode === 'xray' && 0; h = `<div class="ohd"><h2>${sel.n}</h2>${x}</div><p class="lead">${sel.d}</p><p>${sel.w}</p>${s || ''}`; if (plane && (sel.id === 'pilony' || sel.id === 'x25')) h += '<a class="btn" href="#/o/355/3d">Осмотреть ракету</a>'; }
    else if (story === 'list') h = `<div class="ohd"><h2>Детали</h2>${x}</div><div class="olst">${P.filter(p => p.id !== 'x25').map(p => `<button type="button" data-p="${p.id}">${p.n}</button>`).join('')}</div>`;
    else if (story === 'story') h = `<div class="ohd"><h2>История</h2>${x}</div>${D.story.map(s => `<h3>${s[0]}</h3><p>${s[1]}</p>`).join('')}<p class="osr">${D.src.map(s => `<a href="${s[1]}" target="_blank" rel="noopener">${s[0]}</a>`).join(', ')}</p><p class="osr">${D.note}</p>`;
    else if (S.mode === 'xray' && wide.matches) { h = S.sys === 'all' ? '' : `<div class="ohd"><h2>${sysOf[S.sys][1]}</h2></div><p>${sysOf[S.sys][4]}</p>`; }
    aside.innerHTML = h; aside.hidden = !h; aside.classList.toggle('mini', !sel && !story && !!h); aside.scrollTop = 0; $$('[data-x=list],[data-x=story]', oz).forEach(b => b.setAttribute('aria-expanded', story === b.dataset.x && !sel)); const hb = $('[data-x=how]', oz); if (hb) hb.setAttribute('aria-expanded', step >= 0); if (v) room();
  }

  /* ---------- действия ---------- */
  function mode(m, quiet) { const was = S.mode; S.mode = m; play = 0; step = -1; if (m !== 'apart') S.T = 0; sheet(m === 'draw'); if (m === 'draw') { sel = null; story = null; } if (v) v.vis = m !== 'draw'; paint(); control(); card(); if (!v || quiet) return; if (m === 'cut') preset(D.cut.p[S.pre] ? S.pre : wide.matches ? 2 : 0); else if (m === 'apart') { whole(.9); if (!slow.matches) { S.dir = 1; play = 1; control(); } else { S.T = 1; split(); whole(0); control(); marks(); } } else if (was !== 'draw' && was !== m && m !== 'draw') whole(.9); }
  function choose(p, quiet) { sel = p; step = -1; if (p) { story = null; const inn = inside(p.k[0]); if (S.mode === 'draw') mode('out', 1); if (S.mode === 'apart' && inn && v && !v.names.some(q => q && q.ap && key(q) === p.k[0])) { S.mode = 'cut'; S.T = 0; play = 0; } if (S.mode === 'apart' && S.T < 1) { S.T = 1; S.dir = -1; play = 0; } if (inn && S.mode === 'out') S.mode = 'cut'; if (!inn && S.mode === 'cut') S.mode = 'out'; if (S.mode === 'cut') { const q = v && v.names.find(q => q && key(q) === p.k[0] && q.pts); if (q) { const z = q.pts[0] || Math.abs(q.pts[1][2]) > .3 ? Math.max(...q.pts.slice(1).map(a => a[2] + q.g.at.z)) * .5 + Math.min(...q.pts.slice(1).map(a => a[2] + q.g.at.z)) * .5 : 0; S.z = Math.abs(z) < (plane ? .28 : .09) ? 0 : z; S.pre = -1; } } if (S.mode === 'xray') { const s = D.sys.find(s => p.k.some(k => has(s[3], k))); if (s) S.sys = s[0]; } }
    paint(); control(); card(); if (p && v && !quiet) focus(p); if (api && api.url) api.url(p ? p.id : ''); }
  function sheet(on) { dr.hidden = !on; oz.classList.toggle('dr', on); if (on && !drawn) { drawn = 1; dr.innerHTML = drawing(); } }
  function drawing() {
    const pl = plane, W = pl ? { side: [15.5, 4.38], top: [15.5, 14.5], front: [14.5, 4.38] } : { side: [3.79, .62], top: [3.79, .62], front: [.62, .62] }, f = pl ? 'su25' : 'x25', fig = (k, n, dim) => `<figure class="d-${k}" style="--w:${W[k][0]};--h:${W[k][1]}"><div class="dg"><img src="${BASE}d-${f}-${k}.webp" srcset="${BASE}d-${f}-${k}-3.webp ${Math.round(W[k][0] * (pl ? 37.5 : 162))}w, ${BASE}d-${f}-${k}-2.webp ${Math.round(W[k][0] * (pl ? 75 : 325))}w, ${BASE}d-${f}-${k}.webp ${Math.round(W[k][0] * (pl ? 150 : 650))}w" sizes="calc(${W[k][0]}*${wide.matches ? pl ? "min((100dvh - 300px)/14.5,(100vw - 220px)/31.5)" : "min((100dvh - 420px)/1.5,(100vw - 200px)/4.7)" : pl ? "(100vw - 76px)/15.5" : "(100vw - 40px)/3.79"})" alt="${n}">${dim}</div><figcaption>${n}</figcaption></figure>`;
    const hd = (x0, x1, y, t, tot) => `<span class="dh" style="left:${x0 / tot * 100}%;width:${(x1 - x0) / tot * 100}%;${y}"><b>${t}</b></span>`, vd = (y0, y1, x, t, tot) => `<span class="dv" style="top:${y0 / tot * 100}%;height:${(y1 - y0) / tot * 100}%;${x}"><b>${t}</b></span>`;
    return `<div class="dw${pl ? '' : ' x'}">${pl ? fig('top', 'Сверху', vd(.07, 14.43, 'left:-30px', '14,36 м', 14.5)) + `<div class="dc">${fig('side', 'Сбоку, шасси убрано', hd(.08, 15.38, 'bottom:-30px', '15,3 м со штангой', 15.5))}${fig('front', 'Спереди', '')}</div>` : fig('side', 'Сбоку', hd(.03, 3.75, 'bottom:-30px', '3,72 м', 3.79)) + fig('top', 'Сверху', '') + fig('front', 'Спереди, размах крыльев 0,82 м', '')}</div>`;
  }
  const tick = dt => { if (!play || S.mode !== 'apart') return false; const was = S.T; S.T = clamp(0, 1, S.T + S.dir * dt / 9); split(); const k = 1 + (D.apartFit - 1) * S.T; if (!v.fly && !idle) { const n = v.angles(), c = mid(), t = v.vec(c).lerp(v.vec(D.apartMid), S.T); v.k.target.lerp(t, .08); v.place(n.a + dt * 4, n.e, n.r + (R0 * k - n.r) * .05); } const r = $('.osl input', ctx); if (r) r.value = S.T; if (S.T >= 1 || S.T <= 0) { play = 0; paint(); control(); } else if ((was <= .001) !== (S.T <= .001)) paint(); return true; };

  app.onclick = e => {
    const b = e.target.closest('button,a'); if (!b || !oz.contains(b)) return; const d = b.dataset;
    if (d.x === 'close') return api.close(); if (d.x === 'off') { story = null; return choose(null); }
    if (d.x === 'list' || d.x === 'story') { story = story === d.x && !sel ? null : d.x; if (sel) choose(null); step = -1; if (story && S.mode === 'draw') mode('out'); paint(); control(); return card(); }
    if (d.x === 'how') { if (step >= 0) { step = -1; paint(); control(); return card(); } return how(0); } if (d.h) return how(step + +d.h);
    if (!v && d.m !== 'draw') return; if (d.m) { sel = null; story = null; if (api.url) api.url(''); return mode(d.m); } if (d.a !== undefined) { S.arms = +d.a; paint(); return control(); } if (d.c !== undefined) { if (sel) { sel = null; paint(); card(); } return preset(+d.c); } if (d.y) { S.sys = d.y; sel = null; paint(); control(); return card(); }
    if (d.t === 'go') { if (play) play = 0; else { if (S.T >= .999) S.dir = -1; else if (S.T <= .001) S.dir = 1; play = 1; idle = 0; } marks(); return control(); }
    if (d.p) return choose(sel === byId[d.p] ? null : byId[d.p]);
  };
  function how(i) { if (i >= D.how.length || i < 0) { step = -1; paint(); control(); return card(); } sel = null; story = null; S.mode = 'cut'; S.z = 0; S.pre = -1; sheet(false); v.vis = true; step = i; const s = D.how[i]; paint(); control(); card(); v.look(s[3], s[4], s[5], s[6] * (wide.matches ? 1 : 1.9), slow.matches ? 0 : 1.1); }
  ctx.oninput = e => { const x = +e.target.value; if (S.mode === 'cut') { S.z = x; S.pre = -1; v.cut(x); $$('[data-c]', ctx).forEach(b => b.setAttribute('aria-pressed', 'false')); marks(); } else if (S.mode === 'apart') { const z = S.T <= .001; play = 0; S.T = x; if (z !== (x <= .001)) paint(); split(); const b = $('[data-t]', ctx); b.textContent = x >= .999 ? 'Собрать' : 'Разобрать'; S.dir = x >= .999 ? -1 : 1; marks(); } };
  const keys = e => { if (e.key !== 'Escape' || $('#dlg', document)?.open) return; if (sel || story || step >= 0) { story = null; step = -1; choose(null); } else api.close(); }; addEventListener('keydown', keys);
  const re = () => { if (!v) return; measure(); room(); card(); control(); marks(); }; wide.addEventListener('change', re);

  /* ---------- загрузка ---------- */
  (async () => {
    try {
      const lite = matchMedia('(pointer:coarse)').matches || innerWidth < 900, q = lite ? 's' : '';
      v = new V4($('.oc', oz), { on: (k, a) => { if (k === 'frame') { place(); if (S.mode === 'xray') v.U.uGk.value = (plane ? .50 : .7) * clamp(.42, 1, Math.pow(v.c.position.distanceTo(v.k.target) / R0, .55)); } if (k === 'rest') { ang(); see(); } if (k === 'start') { idle = 1; oz.classList.add('mv'); } if (k === 'size') measure(); if (k === 'pick') hit(a); } }); v.tick = tick;
      const first = D.groups.filter(g => !g[1]).map(g => g[0]), rest = D.groups.filter(g => g[1]).map(g => g[0]); const T = {}; const tx = [tex('dec.webp', 1).then(t => { T.uT2 = t; })]; if (plane) for (const i of [0, 1]) tx.push(tex(`col${i}${q}.webp`, 1).then(t => { T['uT' + i] = t; }), tex(`det${i}${q}.webp`).then(t => { T['uD' + i] = t; }));
      const put = (n, o = {}) => v.add(BASE, n, { axis: D.axis, inner: n !== 'ext' && n !== 'x25', own: n === 'ext', ...o }); await Promise.all([...tx, ...first.map(n => put(n))]); if (!alive) return; v.tex(T); plan(); measure(); room(); const c = S.cam; if (c) v.look(c.t, c.a, c.e, c.r); else v.look(mid(), D.home[0], D.home[1], near(mid(), D.home[0], D.home[1]) * 1.14); ready = 1; oz.classList.add('ok'); wait.textContent = rest.length ? 'Догружаю начинку' : ''; paint(); control();
      await Promise.all(rest.map(n => put(n))); if (!alive) return; if (plane) { await put('eng', { at: D.eng2, eng2: 1 }); for (const a of D.arms) await put('x25', { at: a, inner: false }); if (!alive) return; P.push(byId.x25 = { id: 'x25', k: ['x25/*'], n: 'Х‑25МЛ', d: 'Ракета с лазерной головкой, на самолёте четыре.', w: 'Летит на пятно лазера. Пока она в воздухе, пятно на цели держишь ты.', v: [46, -8] }); D.marks.out[4] = 'x25'; }
      wait.textContent = ''; ready = 2; plan(); if (part && byId[part]) choose(byId[part]); else mode(S.mode, 1);
    } catch (e) { if (alive) { wait.textContent = 'Модель не открылась. Обнови страницу или открой в другом браузере.'; console.error(e); } }
  })();
  function hit(q) { if (ready < 2) return; oz.classList.add('mv'); if (!q) { if (sel) choose(null); return; } const k = key(q); if (q.g.n === 'x25' && plane) return choose(byId.x25); const p = P.find(p => p.k.includes(k)); if (p) choose(p); }
  control(); if (S.mode === 'draw') sheet(true);
  if (/^127\.|^localhost/.test(location.hostname)) window.OZ = { v: () => v, ready: () => ready, see, S };
  return { osm: 1, sel(a) { const p = byId[a] || null; if (ready > 1 && p !== sel) choose(p); }, stop() { alive = false; if (window.OZ) window.OZ = null; if (v) { ang(); v.stop(); } removeEventListener('keydown', keys); wide.removeEventListener('change', re); app.onclick = null; document.body.classList.remove('oz1'); } };
}
