// сжатие: meshopt, порядок вершин под видеокарту
import { MeshoptEncoder as E, MeshoptSimplifier as S } from '/tmp/claude-0/s/453823779606/scratchpad/npm/node_modules/meshoptimizer/index.js'; import fs from 'fs'; await E.ready; await S.ready;
for (const n of process.argv.slice(2)) {
  const j = JSON.parse(fs.readFileSync(`out/${n}.json`)), V = new Uint8Array(fs.readFileSync(`out/${n}.v`)), I = new Uint32Array(fs.readFileSync(`out/${n}.i`).buffer.slice(0)); const st = 20;
  const [remap, u] = E.reorderMesh(I.slice(), true, true).slice(); // порядок треугольников внутри диапазонов сохраняем: цвет среза важен
  const seen = new Int32Array(j.n).fill(-1); let k = 0; const I2 = new Uint32Array(I.length); for (let i = 0; i < I.length; i++) { const a = I[i]; if (seen[a] < 0) seen[a] = k++; I2[i] = seen[a]; } const W = new Uint8Array(k * st); for (let a = 0; a < j.n; a++) if (seen[a] >= 0) W.set(V.subarray(a * st, a * st + st), seen[a] * st);
  const ev = E.encodeVertexBuffer(W, k, st), ei = E.encodeIndexBuffer(new Uint8Array(I2.buffer), I2.length, 4), pad = (4 - ev.length % 4) % 4, b = new Uint8Array(ev.length + pad + ei.length); b.set(ev); b.set(ei, ev.length + pad); j.n = k; j.ev = [0, ev.length]; j.ei = [ev.length + pad, ei.length]; fs.mkdirSync('site', { recursive: true }); fs.writeFileSync(`site/${n}.bin`, b); fs.writeFileSync(`site/${n}.json`, JSON.stringify(j)); console.log(n, k, 'вершин', (b.length / 1e6).toFixed(2), 'МБ');
}
