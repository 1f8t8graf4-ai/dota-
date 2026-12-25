// Перо nightB вне браузера: код людей из shorts/proba/p10 (gv11, ch01, ch01v2) рисует в «запись», команды холста уходят строкой JSON.
// Запуск из pero.py: на каждую строку {"who","P","S"} — строка [[команда, …], …].
"use strict";
const fs = require("fs"), vm = require("vm"), path = require("path");
const P10 = path.join(__dirname, "..", "..", "..", "..", "proba", "p10");

const noop = () => {};
const r3 = v => typeof v === "number" ? Math.round(v * 1e4) / 1e4 : v;
class Grad {
  constructor(k, a) { this.k = k; this.a = a; this.st = []; }
  addColorStop(p, c) { this.st.push([r3(p), c]); }
}
class Rec {
  constructor() { this.o = []; this.canvas = { width: 1080, height: 1920 }; }
  _p(...a) { this.o.push(a.map(r3)); }
  save() { this._p("save"); } restore() { this._p("restore"); }
  translate(x, y) { this._p("tr", x, y); } rotate(a) { this._p("ro", a); } scale(x, y) { this._p("sc", x, y); }
  transform(a, b, c, d, e, f) { this._p("tf", a, b, c, d, e, f); }
  beginPath() { this._p("b"); } closePath() { this._p("z"); }
  moveTo(x, y) { this._p("M", x, y); } lineTo(x, y) { this._p("L", x, y); }
  quadraticCurveTo(a, b, x, y) { this._p("Q", a, b, x, y); } bezierCurveTo(a, b, c, d, x, y) { this._p("C", a, b, c, d, x, y); }
  arc(x, y, r, a, b, ccw) { this._p("E", x, y, r, r, 0, a, b, ccw ? 1 : 0); }
  ellipse(x, y, rx, ry, rot, a, b, ccw) { this._p("E", x, y, rx, ry, rot, a, b, ccw ? 1 : 0); }
  rect(x, y, w, h) { this._p("re", x, y, w, h); }
  roundRect(x, y, w, h, r) { this._p("rr", x, y, w, h, Array.isArray(r) ? r[0] : r || 0); }
  fill(r) { this._p("f", r === "evenodd" ? 1 : 0); } stroke() { this._p("s"); } clip(r) { this._p("c", r === "evenodd" ? 1 : 0); }
  fillRect(x, y, w, h) { this._p("fr", x, y, w, h); }
  createLinearGradient(...a) { return new Grad("L", a); } createRadialGradient(...a) { return new Grad("R", a); }
}
const paint = v => v instanceof Grad ? { k: v.k, a: v.a.map(r3), st: v.st } : v;
for (const [n, k] of [["fillStyle", "fs"], ["strokeStyle", "ss"], ["lineWidth", "lw"], ["lineJoin", "lj"], ["lineCap", "lc"], ["globalAlpha", "ga"], ["globalCompositeOperation", "op"], ["shadowColor", "shc"], ["shadowBlur", "shb"], ["shadowOffsetX", "shx"], ["shadowOffsetY", "shy"], ["filter", "flt"]])
  Object.defineProperty(Rec.prototype, n, { set(v) { this["_" + n] = v; this.o.push([k, paint(v)]); }, get() { return this["_" + n]; } });

// заглушки браузера: файлы проб при загрузке заводят холсты
const fake = () => { const c = { width: 0, height: 0, style: {}, getContext: () => new Proxy({}, { get: (t, k) => k in t ? t[k] : k === "createImageData" || k === "getImageData" ? (w, h) => ({ data: new Uint8ClampedArray(4) }) : k === "measureText" ? () => ({ width: 0 }) : () => new Grad("L", []), set: (t, k, v) => (t[k] = v, true) }) }; return c; };
const box = { console: { log: noop, error: noop, warn: noop }, Math, Date, URLSearchParams, setTimeout, clearTimeout, Uint8ClampedArray, Float32Array, Float64Array, Uint8Array, performance };
box.window = box; box.globalThis = box; box.self = box;
box.location = { search: "" }; box.document = { getElementById: fake, createElement: fake, fonts: { load: async () => {}, ready: Promise.resolve() }, addEventListener: noop }; box.Image = function () {}; box.CLIP = {};
box.addEventListener = noop; box.requestAnimationFrame = noop; box.Path2D = function () {};
vm.createContext(box);
const load = f => vm.runInContext(fs.readFileSync(path.join(P10, f), "utf8"), box, { filename: f });
// из stage.html каждый клип тянет свои общие файлы; здесь — только то, что нужно людям
for (const f of (process.env.PERO_FILES || "lib.js,gv11.js,ch01.js,ch01v2.js").split(",")) load(f);
for (const f of ["lyudi.js", "golovy.js"]) vm.runInContext(fs.readFileSync(path.join(__dirname, f), "utf8"), box, { filename: f });

require("readline").createInterface({ input: process.stdin }).on("line", l => {
  let out;
  try {
    const q = JSON.parse(l), c = new Rec();
    box.__c = c; box.__q = q;
    vm.runInContext("LYUDI[__q.who](__c,__q.S,__q.P)", box);
    out = JSON.stringify(c.o);
  } catch (e) { out = JSON.stringify({ err: String(e && e.stack || e) }); }
  process.stdout.write(out + "\n");
});
