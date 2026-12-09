// Выгрузка скелета anidoodle для Макса v4 (рисуем поверх своим кодом в shorts/proba/p10/m4.js).
import { planWalk, walkAt } from "./canvas-core/character/human/walk";
import { THEO_DIMS, relaxed, sit, contra } from "./canvas-core/characters/theo/poses";
import { rigFor } from "./canvas-core/character/human/figure";
import { THEO_SPEC } from "./canvas-core/characters/theo";
import { mul, type V3 } from "./canvas-core/character/math3";
import type { Pose } from "./canvas-core/character/types";
import * as fs from "node:fs";
const r4 = (v: number) => Math.round(v * 1e4) / 1e4;
const FR = ["pelvis", "lumbar", "chest", "neck", "head"], SFR = ["upper", "fore", "hand", "thigh", "shin", "foot", "toes"];
const dump = (p: Pose) => { const r = rigFor(THEO_SPEC, p) as any; const J: Record<string, number[]> = {}; for (const k in r.joints) J[k] = r.joints[k].map(r4);
  const F: Record<string, number[]> = {}; for (const k of FR) F[k] = [...r[k].R, ...r[k].p].map(r4); for (const k of SFR) for (const s of ["L", "R"]) F[k + s] = [...r[k][s].R, ...r[k][s].p].map(r4);
  return { J, F }; };
const PLAN = planWalk({ t0: 6, s0: 0, step: 0.6, cycle: 32, n: 12, first: "L", lateral: 0.08 }), DIR: V3 = [1, 0, 0];
const walk = []; for (let f = 18; f < 18 + 120; f++) { const w = walkAt(THEO_DIMS, PLAN, f, relaxed(90), { origin: [0, 0, 0], dir: DIR }, { armSwing: 0.8 }); const p = { ...w.pose, joints: { ...w.pose.joints, elbowL: Math.max(w.pose.joints.elbowL ?? 0, 12), elbowR: Math.max(w.pose.joints.elbowR ?? 0, 12) } }; walk.push(dump(p)); }
const out = { dims: THEO_DIMS, poses: { front: dump(relaxed(0)), q34: dump(relaxed(40)), side: dump(relaxed(90)), contra: dump(contra(-25)), sit: dump(sit(90)) }, walk };
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log("ok", walk.length, Object.keys(out.poses));
