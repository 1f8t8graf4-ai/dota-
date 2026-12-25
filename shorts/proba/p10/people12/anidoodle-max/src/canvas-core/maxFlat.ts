// MAX on the anidoodle skeleton, painted flat (render/flat.ts): same joints, balance, grips; new skin.
import type { Ctx, Env } from "./core";
import type { Film } from "./film";
import { add, camera, lensPx, mix3, mul, norm, sub } from "./character/math3";
import type { Camera, V3 } from "./character/math3";
import { handModel, resolveHand } from "./character/human/hands";
import type { Pose, Scene } from "./character/types";
import { renderFlat } from "./character/render/flat";
import { max, MAX_PALETTE } from "./characters/max";
import { THEO_DIMS, contra, holdCup, mug, pointAtCamera, relaxed, sit, stool, withProps, reachUp } from "./characters/theo/poses";
import { rigFor } from "./character/human/figure";
import { THEO_SPEC } from "./characters/theo";

const W = 3200, H = 3560, BG = "#d6d8dc", INK = "#3a3d44", MUTED = "#7b7f88";
const PAL = { ...MAX_PALETTE, stool: { base: "#7a5a3e", shade: "#4e3826" }, cup: { base: "#eef1f4", shade: "#aab4bf" } } as typeof MAX_PALETTE;
const only = (s: Scene, re: RegExp): Scene => ({ ...s, parts: s.parts.filter((p) => re.test(p.id)), ground: null });
const fullCam = (cx: number, floorY: number, figPx: number, yawCam = 0, height = 1.78): Camera => { const d = 14, f = (figPx * d) / height, a = (yawCam * Math.PI) / 180; return camera([Math.sin(a) * d, height * 0.52, Math.cos(a) * d], [0, height * 0.52, 0], f, cx, floorY - figPx * 0.52); };
const shadow = (c: CanvasRenderingContext2D, x: number, y: number, w: number) => { const g = c.createRadialGradient(x, y, 0, x, y, w); g.addColorStop(0, "rgba(20,22,28,.28)"); g.addColorStop(1, "rgba(20,22,28,0)"); c.save(); c.translate(x, y); c.scale(1, 0.16); c.translate(-x, -y); c.fillStyle = g; c.beginPath(); c.arc(x, y, w, 0, Math.PI * 2); c.fill(); c.restore(); };

export const drawMaxFlat = (ctx: Ctx, _frame: number, env: Env) => {
  const c = ctx as unknown as CanvasRenderingContext2D;
  c.setTransform(env.scale, 0, 0, env.scale, 0, 0); c.fillStyle = BG; c.fillRect(0, 0, W, H);
  const label = (t: string, x: number, y: number, size = 26, color = INK, align: CanvasTextAlign = "left") => { c.save(); c.fillStyle = color; c.font = `600 ${size}px Arial, sans-serif`; c.textAlign = align; c.fillText(t, x, y + size); c.restore(); };
  label("MAX  /  СКЕЛЕТ ANIDOODLE, СВОЯ РИСОВКА", 90, 56, 44);
  label("суставы, равновесие, хват — из движка; силуэт гладкий, костюм, лицо и причёска — свои", 90, 118, 22, MUTED);
  const draw = (s: Scene) => renderFlat(c, s, PAL, { line: "#2a2420" });
  label("1  ПОВОРОТ", 90, 190, 28);
  [0, 45, 90, 180].forEach((yaw, i) => { const cx = 480 + i * 720, cam = fullCam(cx, 1100, 860); shadow(c, cx, 1100, 190); draw(max.toScene(relaxed(yaw), cam)); label(["АНФАС", "3/4", "ПРОФИЛЬ", "СПИНА"][i], cx, 1130, 22, MUTED, "center"); });
  label("2  ВЕС, СТУЛ, РУКА ВВЕРХ", 90, 1210, 28);
  { const cx = 520, cam = fullCam(cx, 2130, 860); shadow(c, cx, 2130, 190); draw(max.toScene(contra(-30), cam)); label("ВЕС НА ЛЕВОЙ НОГЕ", cx, 2160, 20, MUTED, "center"); }
  { const cx = 1560, cam = fullCam(cx, 2130, 860); shadow(c, cx, 2130, 190); draw(max.toScene(reachUp(-35), cam)); label("ТЯНЕТСЯ ВВЕРХ", cx, 2160, 20, MUTED, "center"); }
  { const cx = 2620, cam = fullCam(cx, 2130, 860, 0); shadow(c, cx, 2130, 210); draw(withProps(max.toScene(sit(-40), cam), cam, stool(-40))); label("СИДИТ НА СТУЛЕ", cx, 2160, 20, MUTED, "center"); }
  label("3  КРУПНО: КРУЖКА И ЛИЦО", 90, 2240, 28);
  const cell = (x: number, y: number, w: number, h: number, fn: () => void) => { c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.fillStyle = "#c9ccd2"; c.fillRect(x, y, w, h); fn(); c.restore(); };
  cell(120, 2300, 1000, 1180, () => { const p = holdCup(), r = rigFor(THEO_SPEC, p), t = mix3(r.joints.wristR, r.joints.head, 0.5), cam = camera(add(t, [-0.24, 0.06, 1.15]), t, 1250, 620, 2880); draw(withProps(max.toScene(p, cam), cam, mug(p))); });
  [[0, 0], [35, 0], [90, 0]].forEach(([yaw], i) => {
    const x = 1160 + i * 680;
    cell(x, 2300, 640, 1180, () => { const p: Pose = { ...relaxed(0), joints: { ...relaxed(0).joints, headTurn: 0 }, expression: i === 1 ? { smile: 0.2 } : {} }, r = rigFor(THEO_SPEC, p), t = add(r.joints.head, [0, -0.04, 0]), a = (yaw * Math.PI) / 180, cam = camera(add(t, [Math.sin(a) * 1.4, 0, Math.cos(a) * 1.4]), t, 3000, x + 320, 2880); draw(only(max.toScene(p, cam), /^(head|nose|lips|earL|earR|hair|neck|neckSkin|coat|torso|shirtFront|sleeveL|sleeveR|upperArmL|upperArmR)$/)); });
  });
};
export const maxFlat: Film = { meta: { title: "Max flat", W, H, fps: 30, bpm: 120, durationFrames: 1 }, assets: { images: {} }, shots: [{ id: "sheet", start: 0, end: 1, draw: drawMaxFlat }] };
