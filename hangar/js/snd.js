/* Звук: записи для двигателя, пушек и взрывов, тоны захвата и СПО считаются на лету */
window.SND = (function () {
'use strict';
var C = null, M = null, N = null, B = {}, L = {}, T = {}, on = X.mem('snd') !== false, F = ['jet', 'ab', 'wind', 'gun1', 'gun2', 'gunend', 'rocket', 'msl', 'sam', 'drop', 'boom', 'boomt', 'booma', 'boomf', 'fire', 'flare', 'ping'];
function boot() {
  if (C) { if (C.state === 'suspended') C.resume(); return; }
  var A = window.AudioContext || window.webkitAudioContext; if (!A) return;
  try { C = new A(); } catch (e) { return; }
  M = C.createDynamicsCompressor(); M.threshold.value = -14; M.ratio.value = 5; M.attack.value = .004; M.release.value = .22; N = C.createGain(); N.gain.value = on ? .8 : 0; M.connect(N); N.connect(C.destination);
  F.forEach(function (f) { fetch('snd/' + f + '.mp3').then(function (r) { return r.arrayBuffer(); }).then(function (b) { return new Promise(function (ok, no) { C.decodeAudioData(b, ok, no); }); }).then(function (b) { B[f] = b; if (L[f] && L[f].want) run(f, L[f]); }).catch(function () {}); });
}
function out(pan) { if (!pan || !C.createStereoPanner) return M; var p = C.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, pan)); p.connect(M); return p; }
/* разовый звук: громкость, высота, сторона, задержка, глухота (дальше — глуше) */
function play(f, v, rate, pan, wait, lp) {
  if (!C || !B[f] || !on) return; var s = C.createBufferSource(), g = C.createGain(); s.buffer = B[f]; s.playbackRate.value = (rate || 1) * (.97 + Math.random() * .06); g.gain.value = v == null ? 1 : v;
  var q = s; if (lp) { var b = C.createBiquadFilter(); b.type = 'lowpass'; b.frequency.value = lp; s.connect(b); q = b; } q.connect(g); g.connect(out(pan)); s.start(C.currentTime + (wait || 0));
}
/* звук издалека: тише, глуше и позже */
function far(f, d, v) { var k = 1 / (1 + d / 420); play(f, Math.min(1, (v || 1) * k * 1.25), 1, 0, Math.min(1.2, d / 1400), Math.max(260, 16000 / (1 + d / 260))); }
var LEN = { jet: 2.6, ab: 4, wind: 2.6, gun1: 1.2, gun2: 1.2 };
function run(f, l) { if (!B[f] || l.s) return; l.s = C.createBufferSource(); l.g = C.createGain(); l.s.buffer = B[f]; l.s.loop = true; l.s.loopStart = .1; l.s.loopEnd = .1 + LEN[f]; l.g.gain.value = 0; l.s.connect(l.g); l.g.connect(M); l.s.start(0, .1); set(f, l.v, l.r); }
function set(f, v, r, fast) { var l = L[f] || (L[f] = {}); l.v = v; l.r = r || 1; l.want = v > .001; if (!C) return; if (l.want && !l.s) run(f, l); if (l.s) { l.g.gain.setTargetAtTime(v, C.currentTime, fast || .12); l.s.playbackRate.setTargetAtTime(l.r, C.currentTime, .15); if (!l.want && fast) { var s = l.s; l.s = null; try { s.stop(C.currentTime + fast * 6); } catch (e) {} } } }
/* тоны. ir — ворчание тепловой головы, lock — ровный тон захвата, rw — СПО, warn — земля */
function tone(id, v, f, am, depth, type) {
  if (!C) return; var t = T[id]; if (v <= .0005) { if (t) t.g.gain.setTargetAtTime(0, C.currentTime, .03); return; }
  if (!t) { t = T[id] = { o: C.createOscillator(), m: C.createOscillator(), mg: C.createGain(), a: C.createGain(), g: C.createGain(), b: C.createBiquadFilter() }; t.o.type = type || 'triangle'; t.m.type = 'square'; t.b.type = 'lowpass'; t.b.frequency.value = 3200; t.a.gain.value = 1; t.g.gain.value = 0; t.m.connect(t.mg); t.mg.connect(t.a.gain); t.o.connect(t.a); t.a.connect(t.b); t.b.connect(t.g); t.g.connect(M); t.o.start(); t.m.start(); }
  t.o.frequency.setTargetAtTime(f, C.currentTime, .03); t.m.frequency.value = am || 0; t.mg.gain.value = depth || 0; t.a.gain.value = 1 - (depth || 0); t.g.gain.setTargetAtTime(v, C.currentTime, .02);
}
/* поршневой мотор: вспышки цилиндров по очереди. n — цилиндров, v — громкость, r — обороты, k — нагрузка */
var PE = null;
function pis(n, v, r, k) {
  if (!C) return; if (!PE || PE.n !== n) { if (PE) try { PE.s.stop(); } catch (e) {} if (v < .002) return; var sr = C.sampleRate, cy = 10, len = Math.round(sr * .1 * cy), b = C.createBuffer(1, len, sr), d = b.getChannelData(0), i, j, sd = 7, rn = function () { sd = (sd * 16807) % 2147483647; return sd / 2147483647; }, amp = [], fq = []; for (i = 0; i < n; i++) { amp.push(.72 + rn() * .5); fq.push(78 + rn() * 46); }
    for (i = 0; i < n * cy; i++) { var c = i % n, t0 = Math.round((i / n * .1 + (rn() - .5) * .0011) * sr), a = amp[c] * (.86 + rn() * .28), w = fq[c] / sr * 6.2832, lp = 0, m = Math.round(sr * .06); for (j = 0; j < m; j++) { var e = Math.exp(-j / (sr * .011)), ns = Math.exp(-j / (sr * .0035)); lp += ((rn() * 2 - 1) - lp) * .35; d[((t0 + j) % len + len) % len] += a * (Math.sin(j * w) * e * .62 + Math.sin(j * w * 2.03 + .6) * e * .22 + lp * ns * .9); } }
    var mx = 0; for (i = 0; i < len; i++) mx = Math.max(mx, Math.abs(d[i])); for (i = 0; i < len; i++) d[i] *= .8 / mx; PE = { n: n, s: C.createBufferSource(), f: C.createBiquadFilter(), g: C.createGain() }; PE.s.buffer = b; PE.s.loop = true; PE.f.type = 'lowpass'; PE.f.frequency.value = 700; PE.g.gain.value = 0; PE.s.connect(PE.f); PE.f.connect(PE.g); PE.g.connect(M); PE.s.start(); }
  PE.g.gain.setTargetAtTime(v, C.currentTime, .08); PE.s.playbackRate.setTargetAtTime(Math.max(.05, r), C.currentTime, .06); PE.f.frequency.setTargetAtTime(500 + 2600 * (k || 0), C.currentTime, .1);
}
function beep(f, d, v, type, to) { if (!C || !on) return; var o = C.createOscillator(), g = C.createGain(), t = C.currentTime; o.type = type || 'sine'; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + d); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v || .12, t + .006); g.gain.setValueAtTime(v || .12, t + Math.max(.007, d - .02)); g.gain.linearRampToValueAtTime(0, t + d); o.connect(g); g.connect(M); o.start(t); o.stop(t + d + .02); }
function good() { beep(659, .11, .10, 'sine'); setTimeout(function () { beep(988, .2, .10, 'sine'); }, 105); }
function bad() { beep(196, .2, .12, 'triangle', 150); }
function quiet() { if (PE) pis(PE.n, 0, .3, 0); Object.keys(L).forEach(function (f) { set(f, 0, 1, .05); }); Object.keys(T).forEach(function (k) { tone(k, 0); }); }
return { boot: boot, play: play, far: far, set: set, pis: pis, tone: tone, beep: beep, good: good, bad: bad, quiet: quiet,
  on: function (v) { if (v !== undefined) { on = v; X.mem('snd', v); if (N) N.gain.setTargetAtTime(v ? .8 : 0, C.currentTime, .03); } return on; },
  hold: function (p) { if (C) { if (p) C.suspend(); else C.resume(); } } };
})();
