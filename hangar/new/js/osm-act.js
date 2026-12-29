// «В действии»: механизмы ходят, горят и звучат. Время идёт от 0 до 1 (или по кругу), всё считается от него, поэтому можно остановить и отмотать.
const cl = (a, b, x) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(0, 1, x); return x * x * (3 - 2 * x); }, TAU = Math.PI * 2, rnd = n => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); };

/* ---------- звук: всё собирается на месте из шума и тонов, чужих записей нет ---------- */
let AC, out, nb; const KEY = 'vk_snd';
export const snd = {
  on: (() => { try { return localStorage.getItem(KEY) !== '0'; } catch { return true; } })(),
  set(v) { this.on = v; try { localStorage.setItem(KEY, v ? '1' : '0'); } catch { } if (out) out.gain.setTargetAtTime(v ? .8 : 0, AC.currentTime, .03); },
  wake() { if (!AC) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return false; AC = new C(); const k = AC.createDynamicsCompressor(); k.threshold.value = -14; k.ratio.value = 5; out = AC.createGain(); out.gain.value = this.on ? .8 : 0; out.connect(k).connect(AC.destination); nb = AC.createBuffer(1, AC.sampleRate * 2, AC.sampleRate); const d = nb.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } if (AC.state === 'suspended') AC.resume(); return true; },
  noise(f, q, g, t, type = 'lowpass', at = 0, f2) { if (!AC || !this.on) return; const s = AC.createBufferSource(), b = AC.createBiquadFilter(), a = AC.createGain(), n = AC.currentTime + at; s.buffer = nb; s.loop = true; b.type = type; b.frequency.setValueAtTime(f, n); if (f2) b.frequency.exponentialRampToValueAtTime(f2, n + t); b.Q.value = q; a.gain.setValueAtTime(0, n); a.gain.linearRampToValueAtTime(g, n + .002); a.gain.exponentialRampToValueAtTime(.0008, n + t); s.connect(b).connect(a).connect(out); s.start(n, Math.random()); s.stop(n + t + .02); },
  tone(f, f2, g, t, type = 'sine', at = 0) { if (!AC || !this.on) return; const s = AC.createOscillator(), a = AC.createGain(), n = AC.currentTime + at; s.type = type; s.frequency.setValueAtTime(f, n); s.frequency.exponentialRampToValueAtTime(f2, n + t); a.gain.setValueAtTime(0, n); a.gain.linearRampToValueAtTime(g, n + .002); a.gain.exponentialRampToValueAtTime(.0008, n + t); s.connect(a).connect(out); s.start(n); s.stop(n + t + .02); },
  shot(fast) { if (fast) { this.tone(150, 48, .5, .07); this.noise(2600, .4, .55, .05); this.noise(500, .5, .4, .09); } else { this.tone(120, 34, .95, .42); this.noise(3800, .3, .9, .11, 'lowpass', 0, 500); this.noise(420, .6, .7, .5, 'lowpass', 0, 90); this.noise(1400, 1.2, .10, 1.1, 'bandpass', .05, 300); } },
  clack() { this.noise(2600, 3, .20, .05, 'bandpass'); this.noise(5200, 5, .10, .03, 'bandpass', .012); this.tone(420, 210, .07, .05, 'triangle'); },
  // длинный звук: шум и два тона, меняются на ходу
  hum(o) { if (!AC) return null; const g = AC.createGain(); g.gain.value = 0; g.connect(out); const s = AC.createBufferSource(), b = AC.createBiquadFilter(), sg = AC.createGain(), lo = AC.createBiquadFilter(), lg = AC.createGain(); s.buffer = nb; s.loop = true; b.type = 'bandpass'; b.Q.value = o.q || .7; lo.type = 'lowpass'; lo.frequency.value = 140; s.connect(b).connect(sg).connect(g); s.connect(lo).connect(lg).connect(g); s.start(); const T = (o.t || []).map(type => { const w = AC.createOscillator(), a = AC.createGain(); w.type = type; a.gain.value = 0; w.connect(a).connect(g); w.start(); return [w, a]; }); return { set(v, f, n, l, tn = []) { const t = AC.currentTime; g.gain.setTargetAtTime(v, t, .06); b.frequency.setTargetAtTime(f, t, .08); sg.gain.setTargetAtTime(n, t, .08); lg.gain.setTargetAtTime(l, t, .08); tn.forEach((q, i) => { T[i][0].frequency.setTargetAtTime(q[0], t, .08); T[i][1].gain.setTargetAtTime(q[1], t, .08); }); }, stop() { g.gain.setTargetAtTime(0, AC.currentTime, .08); setTimeout(() => { try { s.stop(); T.forEach(q => q[0].stop()); g.disconnect(); } catch { } }, 500); } }; }
};

/* ---------- ГШ‑30‑2: выстрел одного ствола перезаряжает другой ---------- */
const GB = [[-.524, .345], [-.596, .285]], XC = 1.952, TR = .24, BELT = [[-.655, .055], [-.647, .089], [-.630, .120], [-.605, .146], [-.574, .163], [-.541, .175], [-.508, .188], [-.482, .212], [-.478, .246]];
const gun = {
  n: 'Пушка стреляет', card: 'pushka', loop: 1, cyc: 1.8, cam: [[1.60, -.60, .25], 62, 25, 2.75], ph: [[1.75, -.62, .3], 46, 28, 6], slow: 'Замедлено в 45 раз', burst: 'Очередь как в бою',
  s: ['Выстрел. Часть пороховых газов двигает механизм.', 'Затворы связаны: один идёт назад, другой вперёд.', 'Затвор вынимает пустую гильзу.', 'Лента подаёт патрон, и стреляет второй ствол.'],
  state: k => /^sys\/(gunbrl|gunblt|gunrnd|guncase|gunbelt)$/.test(k) ? 1 : k === 'sys/gun' ? 2 : /^ext\/(nose|fus1|gunfair)$/.test(k) ? 2 : 0,
  at: T => { const h = T * 2 % 1; return h < .22 ? 0 : h < .55 ? 1 : h < .72 ? 2 : 3; },
  mark: T => Math.floor(T * 2), hit(n, fast, k = 1) { snd.shot(fast); if (fast && k > 1) setTimeout(() => snd.shot(fast), 20); if (!fast) setTimeout(() => snd.clack(), 420); },
  frame(c, T, fast) {
    const p = T % 1, s = T * 2, b = [TR * (.5 - .5 * Math.cos(TAU * p)), TR * (.5 + .5 * Math.cos(TAU * p))], h = s % 1, rc = .010 * Math.exp(-h * 9) * (s >= 0 ? 1 : 0), F = [], sc = fast ? .05 : 1;
    c.off('sys/gunbrl', [rc, 0, 0]); c.off('sys/gun', [rc, 0, 0]);
    for (const i of [0, 1]) {
      c.off(`sys/gunblt.${i + 1}`, [b[i] + rc, 0, 0]); const pi = (T + (i ? .5 : 0)) % 1, show = pi > .42 || pi < .015, e = sm((pi - .42) / .28), L = BELT[8]; c.vis(`sys/gunrnd.${i + 1}`, show); if (show) c.off(`sys/gunrnd.${i + 1}`, pi < .015 ? [rc, 0, 0] : [b[i] + rc + .012 * (1 - e), (L[0] - GB[i][0]) * (1 - e), (L[1] - GB[i][1]) * (1 - e)]);
    }
    const u = sm(((T + .08) * 2 % 1) / .7); BELT.forEach((q, k) => { const a = k ? BELT[k - 1] : [q[0] - .01, q[1] - .036]; c.off(`sys/gunbelt.${k + 1}`, [0, (a[0] - q[0]) * (1 - u), (a[1] - q[1]) * (1 - u)]); });
    const now = Math.floor(s), used = {};
    for (let j = 0; j < 8; j++) {
      const n = now - j, k = ((n % 8) + 8) % 8 + 1, age = (s - n) / 2, i = ((n % 2) + 2) % 2, g = GB[i]; if (n < 0 || age > 2.1) { if (!used[k]) c.vis(`sys/guncase.${k}`, 0); continue; } used[k] = 1; const te = .33, bx = TR * (.5 - .5 * Math.cos(TAU * Math.min(age, te))), t = Math.max(0, age - te); c.vis(`sys/guncase.${k}`, 1);
      const x = XC + bx + t * .12, y = g[0] - t * .14 - t * t * .62, z = g[1] + t * .80; c.off(`sys/guncase.${k}`, [x - 2.30, y + .60, z - .405]); c.turn(`sys/guncase.${k}`, [2.22, -.60, .405], [.25, .45, .86], t * (5.5 + rnd(n) * 3));
      const fl = age * 2 / .16; if (fl < 1) { const o = (1 - fl) ** 1.3, m = [.78, g[0], g[1]]; F.push({ p: m, s: .30 + .55 * o, c: [1, .62, .26], o: 2.6 * o, k: 4, r: n * 1.7 }, { p: m, a: [-.30 - .75 * o, 0, 0], s: .26 * o + .06, c: [1, .58, .20], o: 2.4 * o, k: 2, r: n }, { p: [.9, g[0], g[1]], s: 1.5 * o, c: [1, .55, .22], o: .35 * o, k: 0 }); for (let q = 0; q < 7; q++) { const a = rnd(n * 7 + q) * TAU, w = .10 + .22 * rnd(n * 3 + q); F.push({ p: [.7 - fl * (.5 + rnd(q + n)), g[0] + Math.sin(a) * w * fl, g[1] + Math.cos(a) * w * fl], a: [-.05, Math.sin(a) * .02, Math.cos(a) * .02], s: .006, c: [1, .6, .2], o: 2.2 * o, k: 3 }); } }
      if (j < 7) { const w = age * (fast ? .35 : 1), o = .34 * Math.max(0, 1 - age / 2.1) * sm(age * 9); if (o > .01) for (let q = 0; q < 2; q++) F.push({ p: [.62 - w * (.34 + q * .22), g[0] + w * .10 + q * .02, g[1] + (q - .5) * .05], s: .12 + w * .42 + q * .05, c: [.30, .31, .33], o, k: 1, r: n * 3.3 + q * 5, w: age * .8 + q }); }
    }
    return F;
  },
  note: T => `Ствол ${Math.floor(T * 2) % 2 ? 'нижний' : 'верхний'}`
};

/* ---------- Р‑95Ш: раскрутка, розжиг, рабочий режим ---------- */
const EK = t => t < .22 ? .20 * sm(t / .22) : t < .32 ? .20 + .04 * (t - .22) / .1 : t < .78 ? .24 + .76 * sm((t - .32) / .46) : 1, EA = (() => { const A = [0]; for (let i = 1; i <= 400; i++) A.push(A[i - 1] + EK(i / 400) / 400); return t => A[Math.round(cl(0, 1, t) * 400)]; })();
const ex = x => -.335 - .0295 * (x - 8.12);
const eng = {
  n: 'Двигатель запускается', card: 'dvigatel', dur: 17, hold: 1, cam: [[9.35, -.36, .915], 68, 12, 4.4], slow: 'Время условное, обороты из модели игры',
  s: ['Стартер раскручивает роторы, воздух пошёл внутрь.', 'В жаровых трубах вспыхивает керосин.', 'Турбина берёт энергию газа и крутит компрессор сильнее.', 'Рабочий режим: струя толкает самолёт.'],
  state: k => /^eng\/(rotor1|rotor2|stator|cans|cone)$/.test(k) ? 1 : /^eng\/(eng_case|eng_nose|nozzle|gearbox|eng_pipes|mount)$/.test(k) || /^ext\/nac[123]$/.test(k) ? 2 : 0,
  at: t => t < .22 ? 0 : t < .34 ? 1 : t < .78 ? 2 : 3,
  start(c) { c.hum = snd.hum({ t: ['sawtooth', 'sine', 'sine'], q: .5 }); }, stop(c) { if (c.hum) c.hum.stop(); c.hum = null; },
  frame(c, t, fast, clock, play) {
    const k = EK(t), lit = sm((t - .225) / .05), A = (t < 1 ? (c.z = clock, EA(t) * this.dur) : EA(1) * this.dur + clock - (c.z || 0)) * 9, ax = [1, -.0295, 0], n = Math.hypot(...ax), F = []; for (const [p, r] of [['rotor1', 1], ['rotor2', 1.37]]) c.turn('eng/' + p, [8.12, -.335, .915], ax.map(q => q / n), -A * r);
    if (c.hum) c.hum.set(play ? .85 : 0, 260 + 1900 * k, .05 + .30 * k * k + .18 * lit * k, .25 * k + .75 * lit * k, [[70 + 520 * k, .010 + .018 * k], [340 + 3100 * k, .012 + .030 * k], [470 + 4250 * k, .006 + .020 * k]]);
    if (lit > .01) for (let i = 0; i < 10; i++) { const a = TAU * i / 10 + Math.PI / 10, x = 9.30, y = ex(x) + .243 * Math.sin(a), z = .915 + .243 * Math.cos(a), f = .85 + .3 * Math.sin(clock * 23 + i * 2.1) * rnd(Math.floor(clock * 30) + i); F.push({ p: [x - .04, y, z], a: [.42, -.012, 0], s: .115, c: [1, .46, .13], o: 1.1 * lit * f, k: 12, r: clock * 1.6 + i }, { p: [x + .08, y, z], s: .20, c: [1, .42, .12], o: .32 * lit * f, k: 10 }); }
    const N = 110; for (let i = 0; i < N; i++) { const r = rnd(i), u = ((clock * (.10 + .75 * k) + rnd(i + 300)) % 1), x = 7.15 + u * 5.6, a = TAU * (i * .618 + .25 * u * (x > 8.2 && x < 9.1 ? 1 : 0)), R = x < 8.15 ? .10 + .20 * r : x < 9.15 ? .20 + .07 * r - .02 * (x - 8.15) : x < 9.9 ? .19 + .10 * r : x < 11 ? .11 + .15 * r * (1 - (x - 9.9) * .25) : (.08 + .15 * r) * (1 + (x - 11) * .16), hot = sm((x - 9.15) / .25) * lit, o = sm(u / .06) * sm((1 - u) / (x > 11 ? .45 : .1)) * (.25 + .75 * k) * (hot > .5 ? .5 : .42); F.push({ p: [x, ex(x) + R * Math.sin(a), .915 + R * Math.cos(a)], a: [.10 + .26 * k, -.006, 0], s: .011, c: hot > .5 ? [1, .50 - .1 * r, .18] : [.45, .72, 1], o, k: 3 }); }
    if (lit > .01) F.push({ p: [10.75, ex(10.75), .915], a: [1.0 + 1.6 * k, -.07, 0], s: .52, c: [1, .44, .16], o: .16 * lit * k, k: 2, r: clock * 2.2 }, { p: [10.35, ex(10.35), .915], s: .75, c: [1, .36, .10], o: .30 * lit * k, k: 0 });
    return F;
  },
  note: t => `${(Math.round(9500 * EK(t) / 100) * 100).toLocaleString('ru-RU')} об/мин`
};

/* ---------- «Клён‑ПС»: луч ушёл, вернулся, стала известна дальность ---------- */
const LT = [-7.2, -2.7, 0], LW = [.18, -.365, 0], km = t => 2.4 - 1.2 * t;
const laser = {
  n: 'Лазер меряет дальность', card: 'lazer', loop: 1, cyc: 4.4, cam: [[-2.5, -1.35, 0], 60, 9, 13.5], slow: 'Луч нарисован, глазом его не видно',
  s: ['Станция посылает короткую вспышку.', 'Свет долетает до цели и отражается.', 'Приёмник ловит отражение, прибор считает расстояние.'],
  state: k => k === 'sys/klen' ? 1 : /^ext\/(nose|fus1|canopy1|canopy2|gunfair|klen_win|pitot|center)$/.test(k) || /^ext\/(fus2|wing|lip|nac1)$/.test(k) ? 2 : 0,
  at: T => { const p = T % 1; return p < .08 ? 0 : p < .68 ? 1 : 2; }, mark: T => Math.floor(T), hit() { snd.tone(1900, 1900, .05, .06, 'sine'); snd.tone(1250, 1250, .06, .09, 'sine', 3.1); },
  frame(c, T) { const p = Math.min(1, T % 1 / .7), F = [], P = u => LW.map((a, i) => a + (LT[i] - a) * u), d = LT.map((a, i) => a - LW[i]); F.push({ p: LT, s: .5 + .5 * Math.exp(-Math.abs(p - .5) * 14), c: [1, .16, .10], o: .5 + 1.8 * Math.exp(-Math.abs(p - .5) * 14), k: 0 }, { p: LW, a: d, s: .012, c: [1, .20, .12], o: .16, k: 3 });
    if (p < .5) { const u = p / .5; F.push({ p: P(Math.max(0, u - .10)), a: d.map(a => a * Math.min(.10, 1 - u + .10)), s: .07, c: [1, .30, .16], o: 2.4, k: 3 }, { p: P(u), s: .35, c: [1, .3, .15], o: .9, k: 0 }); } else { const u = 1 - (p - .5) / .5; for (let i = 0; i < 9; i++) { const w = (1 - u) * 13, a = TAU * i / 9, r = i ? .035 * w * (.4 + rnd(i)) : 0, q = P(u); F.push({ p: [q[0], q[1] + Math.sin(a) * r, q[2] + Math.cos(a) * r], a: d.map(a => a * .035), s: i ? .025 : .06, c: [1, .55, .30], o: i ? .7 : 1.6, k: 3 }); } }
    return F; },
  note: T => { const k = 1.2, p = T % 1; return p < .35 ? 'Вспышка летит к цели' : p < .7 ? 'Отражённый свет летит обратно' : `${k.toFixed(1).replace('.', ',')} км. Туда и обратно за ${(2 * k / .299792).toFixed(1).replace('.', ',')} мкс`; }
};

/* ---------- Х‑25МЛ: от пятна до попадания ---------- */
const SP = t => { const a = sm((t - .36) / .1) * (1 - sm((t - .80) / .06)), w = Math.sin((t - .36) * 21); return [-2.9 + 2.6 * sm((t - .88) / .09), -.62 * (1 - sm((t - .88) / .09)), .75 * a * w]; }, YA = t => .11 * sm((t - .38) / .08) * (1 - sm((t - .82) / .06)) * Math.sin((t - .385) * 21);
const fly = {
  n: 'Ракета летит на пятно', card: 'golovka', dur: 17, cam: [[.42, -.28, 0], 62, 14, 9.1], ph: [[1.5, -.15, 0], 38, 16, 16], slow: 'Время условное',
  s: ['Лазер самолёта ставит пятно. Головка видит отражённый свет.', 'Пуск. Газ бьёт из боковых сопел, ракета сходит с направляющей.', 'Пятно сдвинулось. Рули поворачиваются, нос идёт за ним.', 'Топливо кончилось. Ракета летит по инерции, лазер всё ещё на цели.', 'Удар. Срабатывает взрыватель.'],
  state: () => 1, at: t => t < .15 ? 0 : t < .36 ? 1 : t < .66 ? 2 : t < .965 ? 3 : 4,
  start(c) { c.hum = snd.hum({ t: ['sine'], q: .4 }); c.boom = c.ign = 0; }, stop(c) { if (c.hum) c.hum.stop(); c.hum = null; c.tilt(0, [1.9, 0, 0]); },
  frame(c, t, fast, clock, play) {
    const S = SP(t), burn = sm((t - .155) / .015) * (1 - sm((t - .60) / .08)), go = Math.max(0, t - .175), rail = 380 * go * go, F = [], hit = t > .965, yaw = YA(t); c.tilt(yaw, [1.9, 0, 0]);
    if (play && t > .155 && !c.ign && t < .3) { c.ign = 1; snd.noise(1800, .4, .8, .5, 'lowpass', 0, 200); snd.tone(90, 36, .6, .5); } if (play && hit && !c.boom) { c.boom = 1; snd.noise(1500, .4, 1, 2.2, 'lowpass', 0, 60); snd.tone(75, 24, 1, 1.4); } if (t < .9) c.boom = 0; if (t < .1) c.ign = 0; if (c.hum) c.hum.set(play && !hit ? .8 : 0, 420 + 500 * burn, .10 * sm(go * 8) + .42 * burn, .9 * burn, [[60, .03 * burn]]);
    if (hit) c.hideAll(); else { if (c.gone) c.showAll(); c.vis('x25/apu', rail < 7); } c.gone = hit; c.off('x25/apu', [rail, rail * .05, 0]); const vb = burn * .0025 * Math.sin(clock * 140);
    for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + i * Math.PI / 2, y = Math.cos(a), z = -Math.sin(a), u = [0, y, z], dfl = .30 * sm((t - .36) / .05) * (1 - sm((t - .82) / .06)) * Math.cos((t - .36) * 21) * (y > 0 ? 1 : -1); c.turn(`x25/canards.${i + 1}`, [.955, .1375 * y, .1375 * z], u, dfl); }
    if (!hit) { const f = .8 + .4 * rnd(Math.floor(clock * 24)); F.push({ p: S, s: .16, c: [1, .10, .06], o: 2.2 * f, k: 0 }, { p: S, s: .7, c: [1, .12, .07], o: .45 * f, k: 0 }); for (let i = 0; i < 12; i++) { const u = (clock * .55 + rnd(i)) % 1, r = (1 - u) * .10; const p = [S[0] + (.0 - S[0]) * u, S[1] * (1 - u) + r * Math.sin(i * 2.4), S[2] * (1 - u) + (yaw * 1.9) * u + r * Math.cos(i * 2.4)]; F.push({ p, a: [.20, -S[1] * .03, -S[2] * .03], s: .010, c: [1, .30, .18], o: .8 * sm(u / .1) * sm((1 - u) / .12), k: 3 }); } }
    if (burn > .01 && !hit) for (const s of [1, -1]) { const cs = Math.cos(.489), sn = Math.sin(.489) * s, ca = Math.cos(yaw), sa = Math.sin(yaw), rt = (x, z) => [1.9 + (x - 1.9) * ca + z * sa, -(x - 1.9) * sa + z * ca], [x, z] = rt(3.42, s * .165), dx = cs * ca + sn * sa, dz = -cs * sa + sn * ca, f = .9 + .2 * rnd(Math.floor(clock * 40) + s); F.push({ p: [x, vb, z], a: [dx * 2.1 * f, 0, dz * 2.1 * f], s: .34, c: [1, .50, .16], o: 2.3 * burn, k: 2, r: clock * 4 + s }, { p: [x + dx * .12, 0, z + dz * .12], s: .55, c: [1, .55, .2], o: .8 * burn, k: 0 }); for (let i = 0; i < 9; i++) { const u = (clock * 1.5 + i / 9) % 1, l = 1.1 + u * 6; F.push({ p: [x + dx * l * .7 + l * .4, u * .10, z + dz * l * .38], s: .30 + 1.0 * u, c: [.34, .35, .37], o: .26 * burn * sm(u / .15) * (1 - u), k: 1, r: i * 7 + s, w: u + i }); } }
    const wind = sm(go * 9); if (wind > .01 && !hit) for (let i = 0; i < 46; i++) { const u = (clock * (1.1 + .5 * rnd(i)) + rnd(i + 90)) % 1, a = TAU * rnd(i + 40), r = .55 + 2.2 * rnd(i + 7), x = -6 + u * 16; F.push({ p: [x, r * Math.sin(a), r * Math.cos(a)], a: [.5 + .9 * wind, 0, 0], s: .008, c: [.60, .78, 1], o: .22 * wind * sm(u / .1) * sm((1 - u) / .1), k: 3 }); }
    if (hit) { const h = (t - .965) / .035, o = Math.exp(-h * 2.2); F.push({ p: [.1, 0, 0], s: 1.5 + 5 * Math.sqrt(h), c: [1, .62, .28], o: 3.2 * o, k: 0 }, { p: [.1, 0, 0], s: 4 * o + 1, c: [1, .7, .35], o: 2.4 * o, k: 4, r: 2 }); for (let i = 0; i < 16; i++) { const a = TAU * rnd(i), b = rnd(i + 20) * 1.6 - .5, r = (1 + 2.4 * rnd(i + 5)) * Math.sqrt(h) * .8; F.push({ p: [.1 + Math.cos(a) * r, b * r + h * .5, Math.sin(a) * r], s: .7 + 1.5 * h, c: h < .35 ? [1, .45, .14] : [.16, .15, .15], o: (h < .35 ? .9 : .55) * (1 - h * .6), k: 1, r: i * 3, w: i }); } }
    return F;
  },
  note: t => ['Самолёт светит на цель', 'Двигатель работает', 'Двигатель работает', 'Двигатель молчит', ''][fly.at(t)]
};
export const ACT = { su25: { gun, eng, laser }, 355: { fly } };
