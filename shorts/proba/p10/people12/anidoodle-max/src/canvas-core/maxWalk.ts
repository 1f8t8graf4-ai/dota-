// MAX WALKS: anidoodle's walk solver (heel strikes, planted feet, IK legs, counter-swinging arms)
// driving Max painted flat. Left: side-on, the camera tracking; right: three-quarter front.
import type { Ctx, Env } from "./core";
import type { Film } from "./film";
import { camera, mul, type V3 } from "./character/math3";
import { planWalk, walkAt } from "./character/human/walk";
import { renderFlat } from "./character/render/flat";
import { max, MAX_PALETTE } from "./characters/max";
import { THEO_DIMS, relaxed } from "./characters/theo/poses";

const W = 1920, H = 1080, N = 180, YAW = 90, DIR: V3 = [1, 0, 0];
const PLAN = planWalk({ t0: 6, s0: 0, step: 0.6, cycle: 32, n: 10, first: "L", lateral: 0.08 });
const ORIGIN: V3 = mul(DIR, -PLAN.rootS(1e6) / 2);
const BGS = ["#c9ccd2", "#c4c7ce"];
export const drawMaxWalk = (ctx: Ctx, f: number, env: Env) => {
  const c = ctx as unknown as CanvasRenderingContext2D;
  c.setTransform(env.scale, 0, 0, env.scale, 0, 0);
  const w = walkAt(THEO_DIMS, PLAN, f, relaxed(YAW), { origin: ORIGIN, dir: DIR }, { armSwing: 0.8 });
  const p = { ...w.pose, joints: { ...w.pose.joints, elbowL: Math.max(w.pose.joints.elbowL ?? 0, 10), elbowR: Math.max(w.pose.joints.elbowR ?? 0, 10) } };
  const x = p.root[0];
  [0, 1].forEach((k) => {
    const x0 = k * W / 2; c.save(); c.beginPath(); c.rect(x0, 0, W / 2, H); c.clip();
    c.fillStyle = BGS[k]; c.fillRect(x0, 0, W / 2, H);
    const yawCam = k ? 125 : 0, a = (yawCam * Math.PI) / 180, d = 9, tgt: V3 = [x, 0.95, 0], eye: V3 = [x + Math.sin(a) * d, 1.15, Math.cos(a) * d];
    const cam = camera(eye, tgt, 760 * d / 1.78, x0 + W / 4, H * 0.5);
    const sc = max.toScene(p, cam);
    if (sc.ground?.shadow.length) { c.fillStyle = "rgba(20,22,28,.22)"; c.beginPath(); sc.ground.shadow.forEach(([sx, sy], i) => (i ? c.lineTo(sx, sy) : c.moveTo(sx, sy))); c.closePath(); c.fill(); }
    renderFlat(c, sc, MAX_PALETTE, { line: "#2a2420" });
    c.fillStyle = "#3a3d44"; c.font = "600 26px Arial"; c.fillText(k ? "3/4 СПЕРЕДИ" : "СБОКУ", x0 + 40, 60);
    c.restore();
  });
};
export const maxWalk: Film = { meta: { title: "Max walk", W, H, fps: 30, bpm: 120, durationFrames: N }, assets: { images: {} }, shots: [{ id: "walk", start: 0, end: N, draw: drawMaxWalk }] };
