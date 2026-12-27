/* Полёт с весом. Сначала крен, потом тянет. Нос идёт впереди, траектория догоняет: между ними угол атаки.
   Чем больше угол, тем сильнее поворот и тем быстрее уходит скорость. Числа у каждого самолёта свои, из файлов игры. */
window.FLY = (function () {
'use strict';
const T = THREE, V3 = T.Vector3, PI = Math.PI, G0 = 9.81, DG = PI / 180, UP = new V3(0, 1, 0);
const v3 = (x, y, z) => new V3(x || 0, y || 0, z || 0), cl = (v, a, b) => v < a ? a : v > b ? b : v, mix = (a, b, k) => a + (b - a) * k, sm = (a, b, x) => { x = cl((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const PROP = /^(v12|i12|h24|r9|r14|r18|r28|tp)$/;

/* ---------- чего ждать от самолёта ----------
   vs — скорость срыва, vmax — у земли, G — предел перегрузки, roll — крен рад/с, tr и tp — вес по крену и по тангажу,
   T0 — разгон от мотора, k0 и k1 — сопротивление прямого полёта и виража, as — угол срыва */
const OWN = { su_25tm: { G: 7 }, a_10a_early: { G: 6.8, roll: 2.3 }, mig_29_9_12_sniper: { G: 9.2 }, j_15: { G: 9 }, jh_7a_prototype: { G: 7.5 } };
const perf = (p, mt) => {
  if (K.heli(p)) return { heli: 1, prop: 1, ab: false, G: 3, vs: 6, vmax: (p.spd || 300) / 3.6, roll: 1.2, size: 12, as: .3, tr: .2, tp: .2, kp: 1.5, vt: 40, gs: 2, k0: 0, k1: 0, T0: 0, Pw: 0 };
  const e = K.eng(p), et = e ? e.e[5] : 'tj', prop = PROP.test(et), ab = /^(ab|fa)$/.test(et), S = mt.S || 11, L = mt.L || 14, bomb = p.cls === 'exp_bomber', hit = p.cls === 'exp_assault', heavy = S > 24 && !/^(f_14|tornado|su_24)/.test(p.id);
  const top = (p.spd || 700) / 3.6, hi = (p.spa || 0) / 1000, turn = p.turn || 26, climb = Math.max(4, p.climb || 15);
  const vmax = prop ? top * (1 - .02 * hi) : hi > 7 && top > 330 ? Math.min(top * .6, 408) : top * (1 - .006 * hi);
  const vs = prop ? top < 125 ? 30 : heavy ? 48 : bomb ? 46 : 42 : heavy ? 62 : hit ? 57 : vmax < 300 ? 56 : turn < 24 ? 61 : turn < 30 ? 67 : 73;
  const G = heavy ? 3.2 : bomb ? prop ? 5 : 4.8 : hit ? 7 : prop ? 8 : turn < 24 ? 9 : 8;
  const roll = cl((prop ? 21 : 34) / S, .55, 3.9), size = (S + L) / 2, vt = vs * (prop ? 1.9 : hit || heavy ? 2.35 : 2.85), gs = Math.sqrt(1 + (2 * PI / turn * vt / G0) ** 2);
  const o = { prop, ab, G, vs, vmax, roll, size, as: (prop ? 16 : ab && turn < 30 ? 23 : 19) * DG, tr: .09 + .045 * Math.pow(S / 10, 1.5), tp: .05 + .125 * Math.pow(L / 12, .8), kp: cl(3.2 - L * .032, 1.2, 2.9) };
  if (prop) { o.Pw = 13.4 * climb; o.T0 = heavy ? 2.4 : 4.4; o.k0 = o.Pw / vmax ** 3; } else { o.T0 = Math.min(11.5, G0 * climb / (.62 * vmax) * 1.15 + 1.2); o.k0 = o.T0 / vmax ** 2; }
  const Tt = prop ? Math.min(o.T0, o.Pw / vt) : o.T0; o.k1 = Math.max(600, (Tt - o.k0 * vt * vt) * vt * vt / (gs * gs)); o.vt = vt; o.gs = gs;
  return Object.assign(o, OWN[p.id]);
};

/* ---------- один шаг. o: P место, d нос, u верх, w куда летит, v скорость. want — куда смотрит кружок ---------- */
const bx = v3(), A = v3(), L = v3(), tU = v3(), lu = v3(), ls = v3(), ac = v3(), q1 = new T.Quaternion(), tq = v3(), ff = v3(), v3l = v3();
const spin = (o, ax, a) => { if (Math.abs(a) < 1e-7) return; q1.setFromAxisAngle(ax, a); o.d.applyQuaternion(q1); o.u.applyQuaternion(q1); };
const start = o => { o.w = o.d.clone(); o.rr = 0; o.pq = 0; o.yq = 0; o.eng = o.thr; o.n = 1; o.aoa = 0; o.black = 0; o.V = o.d.clone().multiplyScalar(o.v); };
const step = (o, want, dt) => {
  const f = o.f, v = Math.max(18, o.v), q = (v / (f.vs * (o.flap ? .88 : 1))) ** 2; if (!o.w) start(o);
  bx.crossVectors(o.u, o.d).normalize(); // влево
  const wd = o.w.dot(o.d), al = Math.atan2(-o.w.dot(o.u), wd), be = Math.atan2(o.w.dot(bx), wd), n0 = .82 * sm(1.05, 4.5, q) + (o.flap ? .25 : 0);
  const e = Math.acos(cl(o.d.dot(want), -1, 1)), gm = Math.min(f.G, q + n0), wm = Math.sqrt(Math.max(.04, gm * gm - .95)) * G0 / v;
  // куда должна смотреть подъёмная сила: в сторону кружка и немного вверх, чтобы держать вес
  A.crossVectors(o.d, want); if (A.lengthSq() < 1e-9) A.copy(e > 1 ? UP : bx).addScaledVector(o.d, -(e > 1 ? UP : bx).dot(o.d)); A.normalize(); L.crossVectors(A, o.d).normalize();
  // цель едет — нос едет вместе с ней, а не волочится сзади
  tU.copy(L).multiplyScalar(e * f.kp * sm(.004, .085, e)); L.multiplyScalar(e * f.kp); // мелочь доводит рулём, в крен ложится на заметный угол
  const eL = v3l.copy(L); ff.set(0, 0, 0); if (o.om) { ff.crossVectors(o.om, o.d).multiplyScalar(.98); L.add(ff); tU.add(ff); } if (tU.length() > wm) tU.setLength(wm); const rr = L.length(); if (rr > 1e-6) L.multiplyScalar(1 / rr); const er = rr / f.kp;
  tU.multiplyScalar(v / G0).add(UP); tU.addScaledVector(o.d, -tU.dot(o.d));
  if (er < .4 && o.u.y > -.2) { tq.copy(UP).addScaledVector(o.d, -o.d.y); const c = tq.length(); if (c > .3) { tq.multiplyScalar(1 / c); const k = tU.dot(tq); if (k < .35) { tU.addScaledVector(tq, -k); if (tU.length() > .26) tU.setLength(.26); tU.addScaledVector(tq, .35); } } }
  if (tU.lengthSq() < 1e-5) tU.copy(o.u); tU.normalize();
  let ra = Math.acos(cl(o.u.dot(tU), -1, 1)); if (tq.crossVectors(o.u, tU).dot(o.d) < 0) ra = -ra; if (Math.abs(ra) > 2.7 && Math.sign(o.rr) !== Math.sign(ra) && Math.abs(o.rr) > .3) ra = -ra;
  const au = f.roll * cl(v / f.vt * 1.05, .3, 1) * (f.prop ? cl(1.75 - v / f.vmax * .85, .5, 1) : 1), pc = o.rc ? o.rc * au * .92 : cl(ra * cl(.5 / f.tr, .6, 5), -au, au);
  o.rr += (pc - o.rr) * (1 - Math.exp(-dt / f.tr)); spin(o, o.d, o.rr * dt); bx.crossVectors(o.u, o.d).normalize();
  // тангаж: пускаем нос вперёд, пока угол атаки не упрётся в срыв или в предел перегрузки
  const aL = f.as * Math.min(1, (f.G - n0) / q), way = o.wr || 0, ey = er * L.dot(o.u), ex = eL.dot(bx) / f.kp * 1.15 + ff.dot(bx), hi = Math.max(.02, way + (aL - al) / .2), lo = -2.1 * G0 / v - .03;
  let pq = cl(ey * f.kp, lo, Math.min(hi, 1.5 / (.6 + f.tp * 2))), yq = cl(ex, -.04 / f.tp, .04 / f.tp);
  if (o.rc) pq = Math.max(0, way * .4);
  o.pq += (pq - o.pq) * (1 - Math.exp(-dt / f.tp)); o.yq += (yq - o.yq) * (1 - Math.exp(-dt / (f.tp * 1.25)));
  spin(o, bx, -o.pq * dt); spin(o, o.u, o.yq * dt); o.d.normalize(); o.u.addScaledVector(o.d, -o.u.dot(o.d)).normalize();
  // силы
  const x = al / f.as, lift = Math.abs(x) <= 1 ? x : Math.sign(x) * Math.max(.45, 1 - (Math.abs(x) - 1) * .8), n = cl(n0 + q * lift, -2.4, f.G + 1.2), nb = cl(-be * q * 1.7, -1.6, 1.6);
  lu.copy(o.u).addScaledVector(o.w, -o.u.dot(o.w)).normalize(); ls.copy(bx).addScaledVector(o.w, -bx.dot(o.w)).normalize();
  const tt = 1 - Math.exp(-dt / (f.prop ? .35 : o.thr > o.eng ? 1.05 : .7)); o.eng += (o.thr - o.eng) * tt; const burn = f.ab && o.thr > .9; o.hot = (o.hot || 0) + ((burn ? 1 : 0) - (o.hot || 0)) * (1 - Math.exp(-dt / .28));
  const dry = f.ab ? .62 * Math.min(1, o.eng / .9) : o.eng, push = f.prop ? Math.min(f.T0, f.Pw / v) * o.eng : f.T0 * mix(dry, 1, o.hot);
  const mach = v / 340, wave = f.prop ? 0 : .55 * sm(.93, 1.04, mach) * (1 - .6 * sm(1.05, 1.3, mach)), drag = f.k0 * v * v * (1 + wave + (o.brk ? 2.6 : 0) + (o.flap ? .55 : 0)) + f.k1 * n * n / (v * v) + (Math.abs(x) > 1 ? 5 * (Math.abs(x) - 1) : 0) + be * be * 30;
  ac.copy(lu).multiplyScalar(n * G0).addScaledVector(ls, nb * G0).addScaledVector(UP, -G0);
  tq.copy(ac).addScaledVector(o.w, -ac.dot(o.w)); o.wr = Math.max(0, tq.dot(lu)) / v; // с какой угловой скоростью поворачивает сама траектория
  ac.addScaledVector(o.w, push - drag); (o.A || (o.A = v3())).copy(ac);
  o.V.copy(o.w).multiplyScalar(v).addScaledVector(ac, dt); o.v = Math.max(15, o.V.length()); o.w.copy(o.V).normalize(); o.P.addScaledVector(o.V, dt);
  o.g += (n - o.g) * Math.min(1, dt * 9); o.aoa = al; o.shk = sm(.72, 1.05, Math.abs(x)) + .7 * sm(1.02, 1.2, v / f.vmax); // дрожь у срыва и на предельной скорости
  o.black = cl(o.black + (Math.max(0, o.g - (f.prop ? 5.2 : 6.4)) * .08 - (o.g < 4.6 ? .5 : 0)) * dt, 0, 1); // кровь отливает от глаз
  // рули: что двинул лётчик
  o.ail = cl(-pc / au, -1, 1) || 0; o.elv = cl(-(pq - o.pq) * 1.4 - al / f.as * .55, -1, 1); o.rud = cl(yq * 3.2, -1, 1);
};

/* ---------- вертолёт. Куда наклонился винт, туда и едет. c: курс h, скорость vx vz vy, которую хочет лётчик ---------- */
const heli = (o, c, dt) => {
  if (!o.tl) { o.tl = v3(); o.yr = 0; o.wb = Math.random() * 9; } o.wb += dt; const V = o.V, lim = 5.2;
  A.set(c.vx - V.x, 0, c.vz - V.z).multiplyScalar(.85); if (A.length() > lim) A.setLength(lim); A.x += Math.sin(o.wb * .9) * .10; A.z += Math.cos(o.wb * .7 + 1) * .10; o.tl.lerp(A, 1 - Math.exp(-dt / .38));
  const h = Math.atan2(o.d.x, o.d.z), dh = Math.atan2(Math.sin(c.h - h), Math.cos(c.h - h)); o.yr += (cl(dh * 2.4, -1.15, 1.15) - o.yr) * (1 - Math.exp(-dt / .22)); const h1 = h + o.yr * dt, up = cl((c.vy - V.y) * 1.8, -7.5, 6);
  V.x += o.tl.x * dt; V.z += o.tl.z * dt; V.y += up * dt; o.P.addScaledVector(V, dt);
  o.u.set(o.tl.x, G0, o.tl.z).normalize(); bx.set(Math.cos(h1), 0, -Math.sin(h1)); o.u.addScaledVector(bx, -o.yr * .06).normalize(); o.d.set(Math.sin(h1), 0, Math.cos(h1)); o.d.addScaledVector(o.u, -o.u.dot(o.d)).normalize();
  o.v = V.length(); if (o.v > 1) o.w.copy(V).multiplyScalar(1 / o.v); else o.w.copy(o.d); (o.A || (o.A = v3())).set(o.tl.x, up * .6, o.tl.z); o.g = 1; o.aoa = 0; o.black = 0; o.shk = 0; o.hot = 0; o.thr = o.eng = cl(.5 + up * .05 + V.y * .03, .08, 1); o.ail = o.elv = o.rud = 0;
};

/* ---------- джойстик под большим пальцем: появляется там, где коснулся ---------- */
const pad = (box, on) => {
  const el = document.createElement('div'), s = { x: 0, y: 0, on: false }; el.className = 'jp'; el.innerHTML = '<div class="jb"><i></i><b></b></div>'; box.appendChild(el);
  const base = el.firstChild, kn = base.lastChild; let id = null, X0 = 0, Y0 = 0; const R = 46;
  const home = () => { base.style.left = ''; base.style.top = ''; base.classList.remove('on'); kn.style.transform = ''; };
  s.show = (x, y) => { if (id == null) kn.style.transform = 'translate(' + (x * R).toFixed(1) + 'px,' + (-y * R).toFixed(1) + 'px)'; };
  const down = e => { if (id != null) return; e.preventDefault(); e.stopPropagation(); id = e.pointerId; const r = el.getBoundingClientRect(); X0 = cl(e.clientX, r.left + 62, r.right - 40); Y0 = cl(e.clientY, r.top + 40, r.bottom - 62); base.style.left = X0 - r.left + 'px'; base.style.top = Y0 - r.top + 'px'; base.classList.add('on'); try { el.setPointerCapture(id); } catch (_) {} s.on = true; if (on) on(); move(e); };
  const move = e => { if (e.pointerId !== id) return; let x = (e.clientX - X0) / R, y = -(e.clientY - Y0) / R; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } kn.style.transform = 'translate(' + (x * R).toFixed(1) + 'px,' + (-y * R).toFixed(1) + 'px)'; const m = Math.min(1, l), k = m < .1 ? 0 : Math.pow((m - .1) / .9, 1.6) / m * (l > 1 ? 1 : m / Math.max(.001, l)); s.x = x * k; s.y = y * k; };
  const up = e => { if (e.pointerId !== id) return; id = null; s.x = s.y = 0; s.on = false; s.off = 1; home(); };
  el.addEventListener('pointerdown', down); el.addEventListener('pointermove', move); el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up); s.el = el; s.reset = () => { id = null; s.x = s.y = 0; s.on = false; home(); }; return s;
};
/* ползунок газа у правого края */
const lever = (box, get, set) => {
  const el = document.createElement('div'); el.className = 'jt'; el.innerHTML = '<b></b><i></i><span>Газ</span>'; box.appendChild(el); let id = null; const f = el.firstChild, k = f.nextSibling;
  const at = e => { const r = el.getBoundingClientRect(); set(cl(1 - (e.clientY - r.top - 14) / (r.height - 28), 0, 1)); };
  el.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); id = e.pointerId; try { el.setPointerCapture(id); } catch (_) {} at(e); }); el.addEventListener('pointermove', e => { if (e.pointerId === id) at(e); }); const up = e => { if (e.pointerId === id) id = null; }; el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  let last = -1; return { el, draw() { const v = get(); if (Math.abs(v - last) < .004) return; last = v; f.style.transform = 'scaleY(' + v.toFixed(3) + ')'; k.style.bottom = 'calc(4px + ' + v.toFixed(3) + ' * (100% - 40px))'; el.classList.toggle('ab', v > .9); } };
};
return { perf, step, heli, start, pad, lever, G0 };
})();
