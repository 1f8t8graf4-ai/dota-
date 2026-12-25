// Выгрузка скелета anidoodle для Макса v4.1 и Юли v4 (рисуем поверх своим кодом в shorts/proba/p10/m4.js).
// v4.2 (09.12, разбор Gemini): шаг без полуприседа — таз по длине ног, стопа катится, мах рук 30° с локтем.
// v4.1 (09.12, ТЗ Gemini): шаг с живым махом рук (было 0,8°), корпус чуть вперёд, голова качается в такт;
// прогон 5 с: шаг в профиль → поворот в 3/4 → наклон за купюрой → садится. Стопы стоят: каждый кадр — IK ног.
import { planWalk, walkAt } from "./canvas-core/character/human/walk";
import { THEO_DIMS, relaxed, sit, contra } from "./canvas-core/characters/theo/poses";
import { rigFor } from "./canvas-core/character/human/figure";
import { THEO_SPEC } from "./canvas-core/characters/theo";
import { stand, reach, centreOfMass } from "./canvas-core/character/human/balance";
import { fk } from "./canvas-core/character/human/skeleton";
import { dimsFromCanon } from "./canvas-core/character/human/skeleton";
import { DEG, add, mul, type V3 } from "./canvas-core/character/math3";
import type { Pose } from "./canvas-core/character/types";
import * as fs from "node:fs";
const r4 = (v: number) => Math.round(v * 1e4) / 1e4;
const FR = ["pelvis", "lumbar", "chest", "neck", "head"], SFR = ["upper", "fore", "hand", "thigh", "shin", "foot", "toes"];
const mkDump = (spec: any) => (p: Pose) => { const r = rigFor(spec, p) as any; const J: Record<string, number[]> = {}; for (const k in r.joints) J[k] = r.joints[k].map(r4);
  const F: Record<string, number[]> = {}; for (const k of FR) F[k] = [...r[k].R, ...r[k].p].map(r4); for (const k of SFR) for (const s of ["L", "R"]) F[k + s] = [...r[k][s].R, ...r[k][s].p].map(r4);
  return { J, F }; };
const dump = mkDump(THEO_SPEC), D = THEO_DIMS, AH = D.ankleH;
const ease = (u: number) => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
const lv = (a: V3, b: V3, u: number): V3 => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
const mixJ = (A: Record<string, number>, B: Record<string, number>, u: number) => { const o: Record<string, number> = {}; for (const k of new Set([...Object.keys(A), ...Object.keys(B)])) o[k] = lerp(A[k] ?? 0, B[k] ?? 0, u); return o; };
const fwdOf = (yaw: number): V3 => [Math.sin(yaw * DEG), 0, Math.cos(yaw * DEG)], leftOf = (yaw: number): V3 => [Math.cos(yaw * DEG), 0, -Math.sin(yaw * DEG)];
const LEAN = 0; // корпус вперёд в шаге, градусы
// ---------- шаг v4.2 (разбор Gemini 09.12): без «полуприседа» ----------
// Таз больше не едет по прямой с поджатыми коленями: каждый кадр поднимаем его настолько, насколько дают ноги —
// опорная почти прямая (колено KS°), в середине опоры корпус выше, в двойной опоре ниже (синусоида сама из геометрии).
// Стопа: отрыв пятки не круче PUSH° (было 38°), мах рук сильнее, локоть сгибается у руки, что идёт вперёд.
const KS = 9, WS = { armSwing: 16, push: 28, heel: 14, lift: 0.7, twist: 8 };
const legLen = (k: number) => Math.sqrt(D.thigh ** 2 + D.shin ** 2 + 2 * D.thigh * D.shin * Math.cos(k * DEG)), LMAX = legLen(KS);
const PATH = { origin: [0, 0, 0] as V3, dir: [1, 0, 0] as V3 }, PATHS = new Map<any, any>(); // у прогона своя дорожка — ближе к камере, стул позади
const pathOf = (plan: any) => PATHS.get(plan) ?? PATH;
const wBase = (): Pose => ({ ...relaxed(90), joints: { ...relaxed(90).joints, spineBend: LEAN, neckBend: -1 } });
// перекат: пока стопа на носке, пальцы лежат на полу (ботинок гнётся в подъёме, а не стоит «кирпичом»); stand ставит на пол уже согнутую стопу
const wAt = (plan: any, f: number, dy: number) => {
  const w0 = walkAt(D, plan, f, wBase(), pathOf(plan), { ...WS, rootAdd: dy }), r0 = (rigFor(THEO_SPEC, w0.pose) as any).joints, toe: Record<string, number> = {};
  for (const sd of ["L", "R"] as const) { const on = Math.max(0, Math.min(1, (0.095 - r0["ball" + sd][1]) / 0.045)); toe["toe" + sd] = Math.max(0, -w0.pitch[sd]) * on; }
  const b = wBase(); return walkAt(D, plan, f, { ...b, joints: { ...b.joints, ...toe } }, pathOf(plan), { ...WS, rootAdd: dy }); };
const DYM = new Map<any, Map<number, number>>();
const dyRaw = (plan: any, f: number) => { let m = DYM.get(plan); if (!m) DYM.set(plan, (m = new Map())); if (m.has(f)) return m.get(f)!;
  // по настоящим суставам после stand (он ещё ставит фигуру на пол), 4 прохода
  let dy = 0; for (let it = 0; it < 4; it++) {
    const w = wAt(plan, f, dy), r = (rigFor(THEO_SPEC, w.pose) as any).joints; let need = Infinity;
    for (const sd of ["L", "R"] as const) { const H = r["hip" + sd], A = r["ankle" + sd], h = Math.hypot(H[0] - A[0], H[2] - A[2]), v = H[1] - A[1];
      need = Math.min(need, Math.sqrt(Math.max(0, LMAX * LMAX - h * h)) - v); }
    dy += need; if (Math.abs(need) < 0.001) break; }
  m.set(f, dy); return dy; };
const dyAt = (plan: any, f: number) => (dyRaw(plan, f - 1) + 2 * dyRaw(plan, f) + dyRaw(plan, f + 1)) / 4; // двойную опору (ноги не дотягиваются) добирает сам stand: опускает таз ровно на сколько надо
const walkPose = (plan: any, f: number) => {
  const w = wAt(plan, f, dyAt(plan, f));
  const j = w.pose.joints, bob = 1.3 * Math.sin(4 * Math.PI * w.phase) * w.amp, c = Math.cos(2 * Math.PI * w.phase) * w.amp;
  return { ...w.pose, joints: { ...j, headNod: (j.headNod ?? 0) + bob, elbowL: 12 + 16 * Math.max(0, -c), elbowR: 12 + 16 * Math.max(0, c) } } as Pose;
};
const PLAN = planWalk({ t0: 6, s0: 0, step: 0.52, cycle: 30, n: 12, first: "L", lateral: 0.08 });
const walk = []; for (let f = 18; f < 18 + 120; f++) walk.push(dump(walkPose(PLAN, f)));
// ---------- прогон 5 с ----------
const SEQ: any[] = [], MARK: Record<string, number> = {};
const P2 = planWalk({ t0: 6, s0: 0, step: 0.52, cycle: 30, n: 4, first: "L", lateral: 0.08 });
PATHS.set(P2, { origin: [0, 0, 0.32] as V3, dir: [1, 0, 0] as V3 });
const W0 = 26, W1 = Math.ceil(P2.stopAt) + 2;
let last: Pose = walkPose(P2, W0);
for (let f = W0; f <= W1; f++) { last = walkPose(P2, f); SEQ.push(dump(last)); }
MARK.walkEnd = SEQ.length;
// поворот к камере в 3/4: правая нога шагает, левая доворачивается на месте
const r0 = rigFor(THEO_SPEC, last) as any, fL0: V3 = r0.joints.ankleL, fR0: V3 = r0.joints.ankleR;
const Y1 = 32, mid0: V3 = [(fL0[0] + fR0[0]) / 2, 0, (fL0[2] + fR0[2]) / 2];
const piv: V3 = [mid0[0] + 0.05, 0, mid0[2] + 0.02];
const fL1: V3 = add(piv, add(mul(leftOf(Y1), 0.085), [0, AH, 0])), fR1: V3 = add(piv, add(mul(leftOf(Y1), -0.085), [0, AH, 0]));
const relJ = relaxed(Y1).joints, NT = 16, com0 = centreOfMass(fk(D, last)); // поворот начинается с того, где сейчас центр тяжести — без скачка
for (let k = 1; k <= NT; k++) { const u = k / NT, e = ease(u), yaw = lerp(90, Y1, e);
  const uR = ease((u - 0.0) / 0.6), uL = ease((u - 0.45) / 0.55);
  const fR = lv(fR0, fR1, uR), fL = lv(fL0, fL1, uL); fR[1] = AH + 0.05 * Math.sin(Math.PI * Math.min(1, u / 0.6)); fL[1] = AH + 0.025 * Math.sin(Math.PI * Math.max(0, Math.min(1, (u - 0.45) / 0.55)));
  let p: Pose = { ...relaxed(yaw), root: lv(last.root, [piv[0], D.root, piv[2]], e), joints: { ...mixJ(last.joints, relJ, e), headTurn: -8 * Math.sin(Math.PI * u) } };
  p = stand(D, p, { L: fL, R: fR }, [lerp(com0[0], piv[0], e), lerp(com0[2], piv[2], e)], {}, 8);
  last = p; SEQ.push(dump(p)); }
MARK.turnEnd = SEQ.length;
// купюра на полу перед ним, чуть справа
const F1 = fwdOf(Y1), L1 = leftOf(Y1), BILL: V3 = add(piv, add(mul(F1, 0.36), mul(L1, -0.2)));
const feet1 = { L: fL1, R: fR1 }, stood = last;
const bendJ = { ...relJ, spineBend: 50, pelvisTilt: 20, neckBend: 4, headNod: 10, shoulderRaiseL: 22, shoulderSwingL: 30, elbowL: 40 };
const bendAt = (u: number, hold: number) => { // u 0..1 — насколько согнулся, hold — рука у купюры
  const e = ease(u);
  let p: Pose = { ...relaxed(Y1), root: [piv[0] - F1[0] * 0.1 * e, D.root - 0.42 * e, piv[2] - F1[2] * 0.1 * e], joints: mixJ(stood.joints, bendJ, e) };
  p = stand(D, p, feet1, [piv[0] + F1[0] * 0.03 * e, piv[2] + F1[2] * 0.03 * e], {}, 6);
  const tgt = lv(add(BILL, [0, 0.55, 0]), add(BILL, [0, 0.025, 0]), hold);
  if (hold > 0) p = reach(D, { ...p, joints: { ...p.joints, shoulderRaiseR: 40, shoulderSwingR: 60, elbowR: 25 } }, "R", tgt);
  return p; };
const NB = 16, NH = 5;
for (let k = 1; k <= NB; k++) { const u = k / NB; last = bendAt(u, ease((u - 0.3) / 0.7)); SEQ.push(dump(last)); }
MARK.grab = SEQ.length;
for (let k = 1; k <= NH; k++) { last = bendAt(1, 1); SEQ.push(dump(last)); }
// встаёт, купюра в правой руке у пояса, смотрит на неё
const lookJ = { ...relJ, spineBend: 6, neckBend: 6, headNod: 14, shoulderRaiseR: 22, shoulderSwingR: 38, elbowR: 78, pronationR: 60 };
const NU = 16;
// куда придёт кисть, когда он выпрямится (по той же позе «смотрит на купюру»): рука идёт к ней одной дугой, без рывка
const pF = stand(D, { ...relaxed(Y1), root: [piv[0], D.root, piv[2]], joints: { ...lookJ } }, feet1, [piv[0], piv[2]], {}, 6);
const wristF: V3 = (rigFor(THEO_SPEC, pF) as any).joints.wristR, billUp: V3 = add(BILL, [0, 0.03, 0]);
for (let k = 1; k <= NU; k++) { const u = k / NU, e = ease(u);
  let p: Pose = { ...relaxed(Y1), root: [lerp(piv[0] - F1[0] * 0.1, piv[0], e), lerp(D.root - 0.42, D.root, e), lerp(piv[2] - F1[2] * 0.1, piv[2], e)], joints: mixJ(bendJ, lookJ, e) };
  p = stand(D, p, feet1, [lerp(piv[0] + F1[0] * 0.03, piv[0], e), lerp(piv[2] + F1[2] * 0.03, piv[2], e)], {}, 6);
  { const w = ease(u), mid = add(lv(billUp, wristF, w), [0, 0.06 * Math.sin(Math.PI * w), 0]); p = reach(D, { ...p, joints: { ...p.joints, ...(k > 1 ? { shoulderRaiseR: last.joints.shoulderRaiseR, shoulderSwingR: last.joints.shoulderSwingR, elbowR: last.joints.elbowR, shoulderTwistR: last.joints.shoulderTwistR ?? 0 } : {}) } }, "R", u < 1 ? mid : wristF); }
  last = p; SEQ.push(dump(p)); }
MARK.upEnd = SEQ.length;
for (let k = 0; k < 6; k++) SEQ.push(dump(last));
// садится: ноги стоят, таз уходит назад и вниз на сиденье, корпус вперёд на противовес
const SEAT: V3 = add(piv, mul(F1, -0.46)), seatRoot: V3 = [SEAT[0], 0.5 + 0.11, SEAT[2]];
const sitJ = { ...relJ, pelvisTilt: -8, spineBend: 14, neckBend: 4, headNod: -4, shoulderRaiseR: 20, shoulderSwingR: 30, elbowR: 70, pronationR: 60, shoulderRaiseL: 14, shoulderSwingL: 40, elbowL: 60 };
const from = last, NS = 28;
for (let k = 1; k <= NS; k++) { const u = k / NS, e = ease(u), arc = Math.sin(Math.PI * Math.min(1, u * 1.1));
  let p: Pose = { ...relaxed(Y1), plant: false, root: [lerp(from.root[0], seatRoot[0], e), lerp(from.root[1], seatRoot[1], ease(Math.max(0, (u - 0.08) / 0.92))), lerp(from.root[2], seatRoot[2], e)], joints: { ...mixJ(from.joints, sitJ, e), spineBend: lerp(from.joints.spineBend ?? 0, sitJ.spineBend, e) + 26 * arc, headNod: lerp(from.joints.headNod ?? 0, sitJ.headNod, e) - 10 * arc } };
  p = stand(D, p, feet1, null, {}, 1);
  last = p; SEQ.push(dump(p)); }
MARK.sitEnd = SEQ.length;
for (let k = 0; k < 8; k++) SEQ.push(dump(last));
// ---------- Юля: та же «кость», рост 1,65, женская фигура ----------
const YSPEC: any = { ...THEO_SPEC, height: 1.65 };
const YD = dimsFromCanon(YSPEC.canon, 1.65), ydump = mkDump(YSPEC);
const yRel = (yaw: number): Pose => ({ ...relaxed(yaw), root: [0, YD.root, 0], joints: { ...relaxed(yaw).joints, shoulderRaiseL: 5, shoulderRaiseR: 5, shoulderSwingL: 10, shoulderSwingR: 10 } });
const yPose = (yaw: number) => stand(YD, yRel(yaw), { L: add([0, YD.ankleH, 0], mul(leftOf(yaw), 0.075)), R: add([0, YD.ankleH, 0], mul(leftOf(yaw), -0.075)) }, [0, 0], {}, 8);
const yuli = { dims: YD, poses: { front: ydump(yPose(0)), q34: ydump(yPose(40)), side: ydump(yPose(90)), back: ydump(yPose(180)), q34m: ydump(yPose(-35)) } };
const out = { dims: THEO_DIMS, poses: { front: dump(relaxed(0)), q34: dump(relaxed(40)), side: dump(relaxed(90)), contra: dump(contra(-25)), sit: dump(sit(90)), back: dump(relaxed(180)), q34m: dump(relaxed(-35)) }, walk, seq: { frames: SEQ, mark: MARK, bill: BILL.map(r4), seat: SEAT.map(r4), yaw: Y1 }, yuli };
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log("ok walk", walk.length, "seq", SEQ.length, MARK, "bill", BILL.map(r4), "seat", SEAT.map(r4));
