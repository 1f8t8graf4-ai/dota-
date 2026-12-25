// MAX'S SUIT FRONT: lapels, shirt, tie, buttons and pocket, laid ON the coat's own surface.
// A point is given in the chest frame (x = his left, y = up, head heights); a ray from inside the
// body along the chest's forward axis finds the coat surface, so the V turns with him.
import type { Camera, V3, Blob } from "../../character/math3";
import { add, apply, dot, mul, mv, norm, project, sub, tr, col } from "../../character/math3";
import type { Mark, Part } from "../../character/types";
import type { Rig } from "../../character/human/skeleton";
import { blob, type BodySpec } from "../../character/human/mannequin";
type P = [number, number];
const hitE = (o: V3, d: V3, b: Blob): { t: number; n: V3 } | null => {
  const Rt = tr(b.R), p = mv(Rt, sub(o, b.c)), q = mv(Rt, d), pp: V3 = [p[0] / b.r[0], p[1] / b.r[1], p[2] / b.r[2]], qq: V3 = [q[0] / b.r[0], q[1] / b.r[1], q[2] / b.r[2]];
  const A = dot(qq, qq), B = 2 * dot(pp, qq), C = dot(pp, pp) - 1, D = B * B - 4 * A * C; if (D < 0) return null;
  const t = (-B + Math.sqrt(D)) / (2 * A); if (t < 0) return null;
  const s = add(pp, mul(qq, t)); return { t, n: norm(mv(b.R, [s[0] / b.r[0], s[1] / b.r[1], s[2] / b.r[2]])) };
};
// the whole shirt front as ONE part painted over the coat and the neck: a collar band wrapped round
// the front of the neck, a V down the chest to the button; the tie, lapels and pockets are its marks
export const shirtFront = (r: Rig, spec: BodySpec, inflate: number, cam: Camera): Part | null => {
  const hh = r.dims.hh, F = r.chest, fwd = col(F.R, 2);
  if (dot(fwd, norm(sub(cam.eye, F.p))) < -0.15) return null;
  const blobs = [...spec.torso.map((b) => blob(r, b, "L", inflate)), ...spec.hips.map((b) => blob(r, b, "L", inflate * 1.1))];
  const surf = (x: number, y: number, lift = 0.006) => { const o = add(F.p, mv(F.R, [x * hh, y * hh, -0.2 * hh])); let best: { t: number; n: V3 } | null = null; blobs.forEach((b) => { const h = hitE(o, fwd, b); if (h && (!best || h.t > best.t)) best = h; }); if (!best) return null; const b2 = best as { t: number; n: V3 }; const q = add(add(o, mul(fwd, b2.t)), mul(b2.n, lift * hh)); return { q, vis: dot(b2.n, norm(sub(cam.eye, q))) > 0.05 }; };
  const proj = (q: V3): P => { const p = project(cam, q); return [p.x, p.y]; };
  const dense = (a: [number, number], b: [number, number], n = 8) => Array.from({ length: n + 1 }, (_, i) => [a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n] as [number, number]);
  const chain = (...ps: [number, number][]) => ps.slice(1).flatMap((p, i) => dense(ps[i], p).slice(i ? 1 : 0));
  const run = (pts: [number, number][]) => pts.map(([x, y]) => surf(x, y));
  const fill = (pts: [number, number][], role: string, alpha = 1): Mark[] => { const s = run(pts); if (s.some((v) => !v || !v.vis)) return []; return [{ kind: "fill", pts: s.map((v) => proj(v!.q)), role, alpha }]; };
  const line = (pts: [number, number][], role: string, w: number, alpha = 0.9): Mark[] => { const s = run(pts), out: Mark[] = []; let cur: P[] = []; s.forEach((v) => { if (v && v.vis) cur.push(proj(v.q)); else { if (cur.length > 1) out.push({ kind: "line", pts: cur, role, w, alpha }); cur = []; } }); if (cur.length > 1) out.push({ kind: "line", pts: cur, role, w, alpha }); return out; };
  // the collar band: the front of a ring round the neck, top edge and bottom edge
  const N = r.neck, ring = (y: number, R: number, a: number): V3 => apply(N, [Math.sin(a) * R * hh, y * hh, (0.04 + Math.cos(a) * R) * hh]);
  const A = Array.from({ length: 13 }, (_, i) => (-1 + (2 * i) / 12) * 1.45);
  const top = A.map((a) => ring(0.04 + 0.15 * Math.min(1, Math.abs(a) / 1.3), 0.228, a)).filter((q) => dot(norm(sub(q, apply(N, [0, 0.24 * hh, 0.04 * hh]))), norm(sub(cam.eye, q))) > -0.35);
  const yC = 1.1, yV = 0.42;
  const L0 = surf(0.2, yC), R0 = surf(-0.2, yC), V0 = surf(0, yV);
  if (!L0 || !R0 || !V0 || top.length < 2) return null;
  const poly: P[] = [...top.map(proj), proj(L0.q), proj(V0.q), proj(R0.q)];
  const px = project(cam, F.p).s * hh, w = Math.max(0.8, px * 0.012), marks: Mark[] = [];
  // the tie: a knot at the collar, the blade down the V
  marks.push(...fill(chain([0.05, yC + 0.04], [-0.05, yC + 0.04], [-0.035, yC - 0.08], [0.035, yC - 0.08]), "tie"));
  marks.push(...fill(chain([0.035, yC - 0.08], [-0.035, yC - 0.08], [-0.07, yV + 0.2], [0, yV + 0.08], [0.07, yV + 0.2]), "tie"));
  marks.push(...line(chain([0.035, yC - 0.08], [0.05, yV + 0.5]), "line", w * 0.5, 0.25));
  // the lapels: notch, roll line, down to the button
  [1, -1].forEach((k) => {
    const lap: [number, number][] = [[k * 0.2, yC], [k * 0.36, yC - 0.13], [k * 0.31, yC - 0.2], [k * 0.4, yC - 0.24], [k * 0.17, yV + 0.14], [0, yV]];
    marks.push(...fill(chain(...lap, [k * 0.1, yV + 0.16], [k * 0.13, yC - 0.1], [k * 0.2, yC]), "lapel"));
    marks.push(...line(chain(...lap), "line", w * 0.85, 0.6));
  });
  marks.push(...line(chain([0, yV], [0.03, -0.3], [0.06, -1.05]), "line", w * 0.85, 0.55));
  marks.push(...fill(chain([0.03, yV - 0.06], [-0.03, yV - 0.06], [-0.03, yV - 0.12], [0.03, yV - 0.12]), "button"));
  marks.push(...line(chain([0.28, 0.72], [0.46, 0.74]), "line", w * 0.75, 0.45));
  [1, -1].forEach((k) => marks.push(...line(chain([k * 0.22, -0.72], [k * 0.5, -0.7]), "line", w * 0.75, 0.45)));
  return { id: "shirtFront", role: "shirtW", depth: project(cam, apply(F, [0, 1.0 * hh, 0.5 * hh])).z, polys: [poly], size: px * 0.04, marks, outline: true, over: ["coat", "neck", "torso"] };
};

// the jacket: like clothing.coatBody, but the trapezius barely inflated and set lower, so the
// jacket sits at the base of the neck instead of climbing it like a turtleneck
import { mix3, cross, fromCols } from "../../character/math3";
import { SIDES } from "../../character/human/skeleton";
export const jacket = (r: Rig, spec: BodySpec, o: { role: string; inflate: number; hemBelowHip: number; hemFlare: number }) => {
  const hh = r.dims.hh, P0 = r.pelvis;
  const torso = spec.torso.map((b) => blob(r, b, "L", o.inflate)).reverse(), hips = spec.hips.map((b) => blob(r, b, "L", o.inflate * 1.1));
  const knees = SIDES.map((s) => r.joints["knee" + s]), hipsJ = SIDES.map((s) => r.joints["hip" + s]);
  const mid = mix3(mix3(hipsJ[0], hipsJ[1], 0.5), mix3(knees[0], knees[1], 0.5), Math.min(0.95, o.hemBelowHip / (r.dims.thigh / hh)));
  const spread = Math.hypot(knees[0][0] - knees[1][0], knees[0][2] - knees[1][2]) / hh;
  const hm = mix3(hipsJ[0], hipsJ[1], 0.5), km = mix3(knees[0], knees[1], 0.5), dn = norm(sub(hm, km)), sideA = norm(cross(dn, mv(P0.R, [0, 0, 1]))), fwdA = cross(sideA, dn);
  const hem = { c: mid, R: fromCols(sideA, dn, fwdA), r: [(0.62 + o.hemFlare + spread * 0.25) * hh, 0.05 * hh, (0.46 + o.hemFlare * 0.8 + spread * 0.18) * hh] as V3 };
  const pecs = SIDES.map((s) => blob(r, spec.torsoSided[0], s, o.inflate));
  const trap = SIDES.map((s) => blob(r, ["chest", [0.24, 1.13, -0.08], [0.25, 0.14, 0.17]], s, 0.012));
  // the padded shoulder: one flat line from the collar out over the sleeve head
  const pad = SIDES.map((s) => blob(r, ["chest", [0.6, 1.04, -0.03], [0.28, 0.12, 0.24]], s, 0.02));
  return { id: "coat", role: o.role, groups: [{ blobs: [...torso, hips[1], hem], mode: "chain" as const }, { blobs: [...pecs, ...trap, ...pad], mode: "each" as const }], over: ["torso", "hips", "thighL", "thighR", ...(dn[1] > 0.75 ? ["legL", "legR"] : [])], depthAt: r.joints.lumbar };
};
