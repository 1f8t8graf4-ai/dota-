// «Духless» — вокзал с Юлей (09.12): позы для трёх вариантов сцены у поезда (рисует shorts/proba/p10/vok.js).
// Скелет anidoodle: Макс 1,78 м и Юля 1,65 м. Каждый кадр — своя поза: дыхание, взгляд, жест, сидят на скамейке
// (таз на сиденье, стопы на полу — IK ног), руки на коленях — reach. 30 к/с, 150 кадров на вариант.
import { THEO_DIMS, relaxed } from "./canvas-core/characters/theo/poses";
import { rigFor } from "./canvas-core/character/human/figure";
import { THEO_SPEC } from "./canvas-core/characters/theo";
import { stand, reach } from "./canvas-core/character/human/balance";
import { dimsFromCanon, fk } from "./canvas-core/character/human/skeleton";
import { DEG, add, type V3 } from "./canvas-core/character/math3";
import type { Pose } from "./canvas-core/character/types";
import * as fs from "node:fs";
const r4 = (v: number) => Math.round(v * 1e4) / 1e4;
const FR = ["pelvis", "lumbar", "chest", "neck", "head"], SFR = ["upper", "fore", "hand", "thigh", "shin", "foot", "toes"];
const mkDump = (spec: any) => (p: Pose) => { const r = rigFor(spec, p) as any; const J: Record<string, number[]> = {}; for (const k in r.joints) J[k] = r.joints[k].map(r4);
  const F: Record<string, number[]> = {}; for (const k of FR) F[k] = [...r[k].R, ...r[k].p].map(r4); for (const k of SFR) for (const s of ["L", "R"]) F[k + s] = [...r[k][s].R, ...r[k][s].p].map(r4);
  return { J, F }; };
const MD = THEO_DIMS, mdump = mkDump(THEO_SPEC);
const YSPEC: any = { ...THEO_SPEC, height: 1.65 }, YD = dimsFromCanon(YSPEC.canon, 1.65), ydump = mkDump(YSPEC);
const ease = (u: number) => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
const bump = (t: number, a: number, b: number, f = 0.25) => ease((t - a) / f) * (1 - ease((t - (b - f)) / f)); // 0 → 1 на [a, b], края по f секунд
const turnOf = (yaw: number) => (v: V3): V3 => [Math.cos(yaw * DEG) * v[0] + Math.sin(yaw * DEG) * v[2], v[1], -Math.sin(yaw * DEG) * v[0] + Math.cos(yaw * DEG) * v[2]];
const SEAT_H = 0.47; // сиденье скамейки
// стоит: стопы под тазом, joints поверх
const standAt = (D: any, at: V3, yaw: number, j: Record<string, number>) => {
  const T = turnOf(yaw), b = relaxed(yaw);
  let p: Pose = { ...b, root: [at[0], D.root, at[2]], joints: { ...b.joints, shoulderRaiseL: 6, shoulderRaiseR: 6, shoulderSwingL: 10, shoulderSwingR: 10, ...j } };
  return stand(D, p, { L: add(at, add(T([0.08, D.ankleH, 0]), [0, 0, 0])), R: add(at, T([-0.08, D.ankleH, 0])) }, [at[0], at[2]], {}, 8);
};
// сидит на скамейке: таз на сиденье, стопы чуть вперёд, кисти на коленях (если рука не занята жестом)
const sitAt = (D: any, at: V3, yaw: number, j: Record<string, number>, free: { L?: boolean; R?: boolean } = {}) => {
  const T = turnOf(yaw), k = D.root / MD.root, b = relaxed(yaw);
  let p: Pose = { ...b, plant: false, root: add(at, T([0, SEAT_H + 0.11 * k, -0.04 * k])), joints: { ...b.joints, pelvisTilt: -10, spineBend: 12, neckBend: 4, headNod: -6, ...j } };
  p = stand(D, p, { L: add(at, T([0.13 * k, D.ankleH, 0.42 * k])), R: add(at, T([-0.13 * k, D.ankleH, 0.45 * k])) }, null, {}, 1);
  const r = fk(D, p);
  if (!free.L) p = reach(D, p, "L", add(r.joints.kneeL, T([-0.02, 0.07, -0.1 * k])));
  if (!free.R) p = reach(D, p, "R", add(r.joints.kneeR, T([0.03, 0.08, -0.11 * k])));
  return p;
};
const N = 150, FPS = 30;
// ---------- Вариант 1: перрон в рост. Юля стоит у вагона и говорит, жест рукой; Макс сидит на скамейке, смотрит на неё, отвечает ----------
const v1 = { max: [] as any[], yu: [] as any[], bench: [0.42, 0, 0.05] as V3, yawM: -38, yawY: 32 };
for (let i = 0; i < N; i++) { const t = i / FPS, br = Math.sin(2 * Math.PI * t / 3.6);
  const g = bump(t, 0.9, 2.9, 0.4), g2 = bump(t, 3.2, 4.6, 0.35);
  const yj = { spineBend: 1 + 0.6 * br, headNod: -3 + 4 * Math.sin(2 * Math.PI * t / 2.3) * 0.3 - 4 * g, headTurn: 6 * g, neckBend: 1,
    shoulderRaiseR: 6 + 34 * g, shoulderSwingR: 10 + 48 * g, elbowR: 12 + 72 * g, pronationR: 50 * g, shoulderRaiseL: 6, shoulderSwingL: 6, elbowL: 18 };
  v1.yu.push(ydump(standAt(YD, [-0.5, 0, 0.18], v1.yawY, yj)));
  const mj = { spineBend: 12 + 0.8 * br, headNod: -14 + 4 * g2, headTurn: 8 - 4 * g2, shoulderRaiseL: 10 + 24 * g2, shoulderSwingL: 20 + 40 * g2, elbowL: 40 + 50 * g2, pronationL: 40 * g2 };
  v1.max.push(mdump(sitAt(MD, v1.bench, v1.yawM, mj, { L: g2 > 0.02 })));
}
// ---------- Вариант 3: сидят рядом на скамейке по грудь. Юля слева, Макс справа, в полуоборот друг к другу ----------
const v3 = { max: [] as any[], yu: [] as any[], benchY: [-0.3, 0, 0.25] as V3, benchM: [0.32, 0, -0.18] as V3, yawM: -22, yawY: 30 };
for (let i = 0; i < N; i++) { const t = i / FPS, br = Math.sin(2 * Math.PI * t / 3.4), br2 = Math.sin(2 * Math.PI * (t + 1.1) / 3.9);
  const ys = bump(t, 0.3, 2.4, 0.3), ms = bump(t, 2.6, 4.8, 0.3); // кто говорит
  const look = bump(t, 1.4, 5.2, 0.5); // Юля поворачивается к нему
  const yj = { spineBend: 10 + 0.9 * br, headTurn: -4 + 14 * look, headNod: -4 - 3 * ys, neckBend: 3,
    shoulderRaiseR: 10 + 22 * ys, shoulderSwingR: 22 + 30 * ys, elbowR: 60 + 30 * ys, pronationR: 40 * ys };
  v3.yu.push(ydump(sitAt(YD, v3.benchY, v3.yawY, yj, { R: ys > 0.02 })));
  const mj = { spineBend: 14 + 0.9 * br2, headTurn: 10 - 14 * bump(t, 0.4, 2.6, 0.4), headNod: -8 + 6 * ms };
  v3.max.push(mdump(sitAt(MD, v3.benchM, v3.yawM, mj)));
}
const out = { fps: FPS, n: N, seatH: SEAT_H, v1, v3, mdims: MD, ydims: YD };
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log("ok", N, "кадров; размер", (JSON.stringify(out).length / 1e6).toFixed(2), "МБ");
