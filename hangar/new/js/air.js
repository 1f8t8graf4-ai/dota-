// Воздух и звук истории. Воздух: пыль, снег, дымка на лёгком 2D-холсте. Звук: ветер и двигатель, всё своё, без файлов
const slow = matchMedia('(prefers-reduced-motion:reduce)');
export function makeAir(el, snd) {
  const cv = document.createElement('canvas'); cv.className = 'fair'; cv.setAttribute('aria-hidden', 'true'); el.prepend(cv); const g = cv.getContext('2d');
  let kind = '', want = '', P = [], W = 0, H = 0, raf = 0, last = 0, a = 0, hum = null, off = 0, ctx = null, N = {}, dead = false;
  const KN = { dust: [70, '226,204,164'], snow: [130, '255,255,255'], haze: [26, '236,226,212'] }, rnd = (x, y) => x + Math.random() * (y - x);
  // мягкое облако пыли рисуется один раз и потом только двигается
  const puff = c => { const q = document.createElement('canvas'); q.width = q.height = 128; const x = q.getContext('2d'), r = x.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, `rgba(${c},.34)`); r.addColorStop(.5, `rgba(${c},.12)`); r.addColorStop(1, `rgba(${c},0)`); x.fillStyle = r; x.fillRect(0, 0, 128, 128); return q; };
  const size = () => { const k = Math.min(1, 1100 / Math.max(1, el.clientWidth)); W = cv.width = Math.round(el.clientWidth * k); H = cv.height = Math.round(el.clientHeight * k); };
  function seed() {
    const [n, c] = KN[kind] || [0, '']; P = []; if (!n) return; const s = puff(c), big = kind === 'dust' ? 9 : kind === 'haze' ? 7 : 0;
    for (let i = 0; i < big; i++) P.push({ b: s, x: rnd(0, W), y: rnd(H * .45, H), r: rnd(W * .16, W * .42), v: rnd(5, 17) * (kind === 'dust' ? 2.4 : 1), o: rnd(.25, .7) });
    for (let i = 0; i < n; i++) { const z = Math.random(); P.push(kind === 'snow' ? { x: rnd(0, W), y: rnd(0, H), r: .6 + z * z * 2.6, v: 14 + z * 40, w: 26 + z * 60, o: .35 + z * .6, f: rnd(0, 7) } : { x: rnd(0, W), y: rnd(H * .1, H), r: .4 + z * z * 1.5, v: kind === 'dust' ? 50 + z * 190 : 6 + z * 16, w: rnd(-5, 5), o: .12 + z * .4, f: rnd(0, 7) }); }
  }
  function draw(t) {
    raf = 0; if (dead) return; if (t - last < 30) { raf = requestAnimationFrame(draw); return; } const dt = Math.min(.06, (t - last) / 1000 || .03); last = t;
    if (want !== kind) { a -= dt * 2.4; if (a <= 0) { a = 0; kind = want; seed(); } } else if (kind) a = Math.min(1, a + dt * 1.1);
    g.clearRect(0, 0, W, H); const c = (KN[kind] || [0, '255,255,255'])[1];
    for (const p of P) {
      if (p.b) { p.x += p.v * dt; if (p.x - p.r > W) p.x = -p.r; g.globalAlpha = a * p.o; g.drawImage(p.b, p.x - p.r, p.y - p.r * .5, p.r * 2, p.r); continue; }
      p.f += dt; if (kind === 'snow') { p.x += p.v * dt + Math.sin(p.f * 1.3) * .3; p.y += p.w * dt; } else { p.x += p.v * dt; p.y += Math.sin(p.f) * .12 + p.w * dt * .3; } if (p.x > W + 4) { p.x = -4; p.y = rnd(0, H); } if (p.y > H + 4) { p.y = -4; p.x = rnd(0, W); }
      g.globalAlpha = a * p.o; g.fillStyle = `rgb(${c})`; g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.3); g.fill();
    }
    g.globalAlpha = 1; if (kind || want) run();
  }
  const run = () => { if (!raf && !dead && !slow.matches && !document.hidden) raf = requestAnimationFrame(draw); }, vis = () => { if (document.hidden) mute(); else { run(); play(N); } };
  // звук: ветер из шума с медленным дыханием, двигатель из шума и низкого гула
  function start() {
    if (ctx || !snd.on) return; const C = window.AudioContext || window.webkitAudioContext; if (!C) return; ctx = new C(); const out = ctx.createGain(), L = ctx.sampleRate * 4, b = ctx.createBuffer(1, L, ctx.sampleRate), d = b.getChannelData(0); let q = 0; for (let i = 0; i < L; i++) { q = .985 * q + (Math.random() * 2 - 1) * .13; d[i] = q; } for (let i = 0; i < 2000; i++) d[i] = d[i] * i / 2000 + d[L - 2000 + i] * (1 - i / 2000);
    const src = r => { const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.loopEnd = (L - 2000) / ctx.sampleRate; s.playbackRate.value = r; s.start(0, Math.random() * 3); return s; }, flt = (t, f, Q) => { const x = ctx.createBiquadFilter(); x.type = t; x.frequency.value = f; x.Q.value = Q; return x; }, gn = v => { const x = ctx.createGain(); x.gain.value = v; return x; };
    out.gain.value = 0; out.connect(ctx.destination); const wind = gn(0), wf = flt('bandpass', 420, .7), lfo = ctx.createOscillator(), lg = gn(190); lfo.frequency.value = .13; lfo.connect(lg).connect(wf.frequency); lfo.start(); src(1).connect(wf).connect(wind).connect(out);
    const eng = gn(0), ef = flt('lowpass', 520, .6), s2 = src(.7), o1 = ctx.createOscillator(), og = gn(.05); o1.type = 'sawtooth'; o1.frequency.value = 58; s2.connect(ef).connect(eng); o1.connect(flt('lowpass', 150, .5)).connect(og).connect(eng); const wh = ctx.createOscillator(), wg = gn(.006); wh.frequency.value = 1450; wh.connect(wg).connect(eng); wh.start(); o1.start(); eng.connect(out); hum = { out, wind, eng, ef, o1, wh, s2 };
  }
  const to = (p, v, s) => { p.cancelScheduledValues(ctx.currentTime); p.setTargetAtTime(v, ctx.currentTime, s); };
  function mute() { clearTimeout(off); if (ctx) to(hum.out.gain, 0, .12); }
  function play(n) {
    N = n || {}; clearTimeout(off); if (!snd.on || !N.s) return mute(); start(); if (!ctx) return; if (ctx.state === 'suspended') ctx.resume(); const [w, e, how] = N.s;
    to(hum.out.gain, .5, .5); to(hum.wind.gain, w * .9, 1.2); to(hum.eng.gain, e * .55, 1.1); to(hum.ef.frequency, 260 + e * 520, 1); to(hum.o1.frequency, 40 + e * 34, 1); to(hum.wh.frequency, 700 + e * 1200, 1); to(hum.s2.playbackRate, .7, .5);
    // лётчик глушит двигатель: гул падает, свист уходит вниз, остаётся ветер
    if (how === 'stop') off = setTimeout(() => { to(hum.eng.gain, 0, 1.5); to(hum.o1.frequency, 12, 1.6); to(hum.wh.frequency, 90, 1.5); to(hum.s2.playbackRate, .2, 1.8); to(hum.wind.gain, .16, 2.4); }, 5200);
  }
  size(); addEventListener('resize', size); document.addEventListener('visibilitychange', vis);
  return {
    set(c) { want = c.air || ''; run(); play({ s: c.snd }); },
    toggle() { snd.set(!snd.on); if (snd.on) play(N); else mute(); return snd.on; },
    stop() { dead = true; mute(); cancelAnimationFrame(raf); removeEventListener('resize', size); document.removeEventListener('visibilitychange', vis); const x = ctx; ctx = null; if (x) setTimeout(() => x.close(), 700); cv.remove(); }
  };
}
// схема двух заходов на цель: быстрый самолёт уходит широкой петлёй, медленный разворачивается у самой цели
export const PIC = {
  zahod: `<svg class="fsv" viewBox="0 0 900 620" role="img" aria-label="Схема: быстрый самолёт уходит широкой петлёй, медленный разворачивается рядом с целью"><g fill="none" stroke-linecap="round"><path class="z1" pathLength="1" d="M20 470 L560 400 C860 360 900 90 640 60 C420 36 330 250 440 392"/><path class="z2" pathLength="1" d="M60 560 L400 452 C520 414 560 320 480 292 C410 268 372 352 430 410"/></g><g class="zc"><circle cx="436" cy="430" r="9"/><circle cx="436" cy="430" r="24" fill="none"/></g><text class="t1" x="640" y="40" text-anchor="middle">Новый реактивный</text><text class="t2" x="566" y="330">МиГ‑17</text><text class="t3" x="436" y="486" text-anchor="middle">цель</text><text class="t0" x="880" y="600" text-anchor="end">Схема</text></svg>`
};
