// сжатие: meshopt, порядок вершин под видеокарту, облегчённые копии (уровни) на общих вершинах
import { MeshoptEncoder as E, MeshoptSimplifier as S } from '/tmp/claude-0/s/453823779606/scratchpad/npm/node_modules/meshoptimizer/index.js'; import fs from 'fs'; await E.ready; await S.ready;
const LVS = { big: [.0015, .005, .014], arm: [.0009, .003, .008] }, KEEP = /^(tank1|tank2|wtank|ctank)$/;   // на сколько метров копия может отойти от настоящей формы; баки вложены вплотную, их не трогаем
for (const n of process.argv.slice(2)) {
  const j = JSON.parse(fs.readFileSync(`out/${n}.json`)), V = new Uint8Array(fs.readFileSync(`out/${n}.v`)), I = new Uint32Array(fs.readFileSync(`out/${n}.i`).buffer.slice(0)); const st = 20;
  // порядок треугольников внутри диапазонов сохраняем: цвет среза важен
  const seen = new Int32Array(j.n).fill(-1); let k = 0; const I2 = new Uint32Array(I.length); for (let i = 0; i < I.length; i++) { const a = I[i]; if (seen[a] < 0) seen[a] = k++; I2[i] = seen[a]; } const W = new Uint8Array(k * st); for (let a = 0; a < j.n; a++) if (seen[a] >= 0) W.set(V.subarray(a * st, a * st + st), seen[a] * st);
  const u16 = new Uint16Array(W.buffer), i16 = new Int16Array(W.buffer), P = new Float32Array(k * 3), A = new Float32Array(k * 6), pid = new Uint16Array(k), glass = new Set(j.mats.map((m, i) => /^(glass|lens2|reflector)$/.test(m[0]) ? i : -1));
  for (let i = 0; i < k; i++) {
    const a = i * 10; for (let q = 0; q < 3; q++) P[i * 3 + q] = u16[a + q] / 65535 * j.size[q] + j.lo[q]; pid[i] = u16[a + 3];
    let x = i16[a + 4] / 32767, y = i16[a + 5] / 32767, z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) { const t = x; x = (1 - Math.abs(y)) * (t >= 0 ? 1 : -1); y = (1 - Math.abs(t)) * (y >= 0 ? 1 : -1); } const l = Math.hypot(x, y, z) || 1; A.set([x / l, y / l, z / l, W[i * 20 + 12] / 255, u16[a + 8] / 65535, u16[a + 9] / 65535], i * 6);
  }
  // вид куска: 0 обычный, 1 стекло, 2 надпись; внутри вида по цвету среза, потом по детали
  const kind = t => W[t * 20 + 15] === 3 ? 2 : glass.has(W[t * 20 + 13]) ? 1 : 0, key = t => kind(t) * 1e8 + W[t * 20 + 14] * 1e5 + pid[t];
  const pack = T => { const m = T.length / 3, K = new Float64Array(m), O = new Uint32Array(m); for (let i = 0; i < m; i++) { K[i] = key(T[i * 3]); O[i] = i; } O.sort((a, b) => K[a] - K[b] || a - b); const Q = new Uint32Array(T.length), seg = []; let last = -1; for (let i = 0; i < m; i++) { const o = O[i]; Q.set(T.subarray(o * 3, o * 3 + 3), i * 3); if (K[o] !== last) { last = K[o]; seg.push([kind(T[o * 3]), pid[T[o * 3]], i * 3, 0]); } seg[seg.length - 1][3] += 3; } return [Q, seg]; };
  // облегчить один кусок: форма, свет, тень и рисунок краски уходят не дальше e
  const thin = (r, e) => { if (r.length < 37) return r; const u = [...new Set(r)], ix = new Map(u.map((a, i) => [a, i])), pp = new Float32Array(u.length * 3), aa = new Float32Array(u.length * 6); u.forEach((a, i) => { pp.set(P.subarray(a * 3, a * 3 + 3), i * 3); aa.set(A.subarray(a * 6, a * 6 + 6), i * 6); }); const sc = S.getScale(pp, 3) || 1, wn = e / .45 / sc, wa = e / .30 / sc, wu = 11 / sc, [q] = S.simplifyWithAttributes(r.map(a => ix.get(a)), pp, 3, aa, 6, [wn, wn, wn, wa, wu, wu], null, 0, e, ['ErrorAbsolute', 'Prune']); return q.map(a => u[a]); };
  const L = [[0, I2]], by = {}; for (let i = 0; i < I2.length; i += 3) (by[pid[I2[i]]] = by[pid[I2[i]]] || []).push(I2[i], I2[i + 1], I2[i + 2]);
  for (const e of LVS[/^(x25|w\d+)$/.test(n) ? 'arm' : 'big']) {
    const O = []; let tot = 0; for (const p in by) {
      const T = Uint32Array.from(by[p]), D = [], R = []; for (let i = 0; i < T.length; i += 3) (W[T[i] * 20 + 15] === 3 ? D : R).push(T[i], T[i + 1], T[i + 2]); let r = Uint32Array.from(R);
      if (!KEEP.test(j.parts[p])) r = thin(r, e); O.push(r, thin(Uint32Array.from(D), e * .4)); tot += r.length + O[O.length - 1].length;
    }
    const T = new Uint32Array(tot); let o = 0; for (const a of O) { T.set(a, o); o += a.length; } L.push([e, T]);
  }
  // витрина стоит далеко: её основой становится уже облегчённая копия. Проход первый пишет её вместо исходной, второй сжимает
  if (n === 'vit' && !process.env.PASS2) { const T = L[1][1]; fs.writeFileSync('out/vit.v', W); fs.writeFileSync('out/vit.i', new Uint8Array(T.buffer, T.byteOffset, T.byteLength)); fs.writeFileSync('out/vit.json', JSON.stringify({ ...j, n: k })); console.log('витрина облегчена до', Math.round(T.length / 3000), 'тыс. треугольников'); continue; }
  const QF = `out/${n}.q`, QS = fs.existsSync(QF) ? new Uint32Array(fs.readFileSync(QF).buffer.slice(0)) : null; let QN = null; if (QS) { if (QS.length !== j.n) throw new Error('ряды: ' + QS.length + ' против ' + j.n); QN = new Uint32Array(k); for (let a = 0; a < j.n; a++) if (seen[a] >= 0) QN[seen[a]] = QS[a]; }
  const parts = [E.encodeVertexBuffer(W, k, st)], lod = []; let off = parts[0].length; const add = b => { const pad = (4 - off % 4) % 4; if (pad) { parts.push(new Uint8Array(pad)); off += pad; } const r = [off, b.length]; parts.push(b); off += b.length; return r; };
  for (const [e, T] of L) { const [Q, seg] = pack(T); lod.push({ e, n: Q.length, seg, ei: add(E.encodeIndexBuffer(new Uint8Array(Q.buffer), Q.length, 4)) }); }
  j.eq = QN ? add(E.encodeVertexBuffer(new Uint8Array(QN.buffer), k, 4)) : undefined;
  const b = new Uint8Array(off); let o = 0; for (const a of parts) { b.set(a, o); o += a.length; }
  j.n = k; j.ev = [0, parts[0].length]; j.lod = lod; delete j.ranges; delete j.ei; fs.mkdirSync('site', { recursive: true }); fs.writeFileSync(`site/${n}.bin`, b); fs.writeFileSync(`site/${n}.json`, JSON.stringify(j)); console.log(n, k, 'вершин', (b.length / 1e6).toFixed(2), 'МБ, тысяч треугольников:', L.map(q => (q[1].length / 3000).toFixed(1)).join(' / '));
}
