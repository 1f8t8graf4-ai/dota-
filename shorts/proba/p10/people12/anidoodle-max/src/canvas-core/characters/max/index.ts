// По мотивам characters/theo/index.ts из anidoodle (Apache-2.0, (c) 2026 Alex Greenshpun), изменено: костюм, голова, причёска.
// THEO, the realistic-canon adult (7.5 heads, 1.78 m). He exists to prove the human rig on the
// hard cases (turning, reaching, sitting, gripping, a hand pointed at the lens), so he wears as
// little as a figure-class model would: a T-shirt, shorts to just above the knee and plimsolls, which leave
// shoulders, elbows, knees, calves and hands to be judged.
import type { Camera } from "../../character/math3";
import type { Character, Pose, Scene } from "../../character/types";
import { CANON } from "../../character/human/canon";
import { ADULT_BODY } from "../../character/human/mannequin";
import { ADULT_HEAD, type Ell, type HeadCtx, type HeadSpec, hairCap } from "../../character/human/head";
import { shirtFront, jacket } from "./suit";
import { blouse, elbowMarks, kneeMarks, neckMarks, neckline, shorts, softSleeve } from "../theo/wardrobe";
import type { P } from "../../core";
import type { Mark } from "../../character/types";
import { dot, mv, norm, project, sub } from "../../character/math3";
import { type FigureSpec, assemble, build, checkPose } from "../../character/human/figure";
import { trouserLeg } from "../../character/human/clothing";
import { sleeve, coatBody } from "../../character/human/clothing";
import { SIDES } from "../../character/human/skeleton";
import type { Palette } from "../../character/render/storybook";

export const MAX_HEAD: HeadSpec = {
  ...ADULT_HEAD,
  skull: [
    { c: [0, 0.64, -0.06], r: [0.34, 0.42, 0.45] },
    { c: [0.24, 0.45, 0.17], r: [0.1, 0.09, 0.13] }, { c: [-0.24, 0.45, 0.17], r: [0.1, 0.09, 0.13] },
    { c: [0.23, 0.14, 0.02], r: [0.08, 0.09, 0.1] }, { c: [-0.23, 0.14, 0.02], r: [0.08, 0.09, 0.1] },
    { c: [0, 0.61, 0.34], r: [0.26, 0.05, 0.08] },
    { c: [0, 0.2, 0.27], r: [0.14, 0.12, 0.11] },
    { c: [0.035, 0.03, 0.29], r: [0.065, 0.06, 0.075] }, { c: [-0.035, 0.03, 0.29], r: [0.065, 0.06, 0.075] },
  ],
  nose: [{ c: [0, 0.54, 0.39], r: [0.028, 0.04, 0.03] }, { c: [0, 0.45, 0.43], r: [0.03, 0.05, 0.032] }, { c: [0, 0.37, 0.455], r: [0.038, 0.03, 0.032] }],
  ear: { c: [0.34, 0.43, -0.03], r: [0.04, 0.12, 0.075] },
  eyeW: 0.072, eyeH: 0.03, eyeX: 0.135, browY: 0.605, mouthW: 0.092,
};
export const THEO_SPEC: FigureSpec = {
  canon: CANON.adult, height: 1.78, body: ADULT_BODY, head: MAX_HEAD,
  roles: { skin: "skin", torso: "shirt", hips: "shirt", foot: "shoe" },
  inflate: { torso: 0.025, hips: 0.035, foot: 0.03 },
};
export const MAX_PALETTE: Palette = {
  skin: { base: "#ecc3a4", shade: "#c99677" }, shirt: { base: "#2c3340", shade: "#1b2029" }, shorts: { base: "#262b35", shade: "#161a21" }, suit: { base: "#2c3340", shade: "#1a1f27" },
  shoe: { base: "#26201c", shade: "#110e0c" }, shirtW: { base: "#f1f0ec", shade: "#c9ccd2" }, tie: { base: "#5b1f2a", shade: "#3a121a" }, lapel: { base: "#323a49", shade: "#232a35" }, button: { base: "#14171d", shade: "#0b0d10" }, hair: { base: "#3a2c24", shade: "#231a15" }, hairLine: { base: "#2a201c", shade: "#1c1512" }, pupil: { base: "#5b4636", shade: "#3a2c22" },
  white: { base: "#fffaf3", shade: "#e8e0d4" }, blush: { base: "#e39a8e", shade: "#c77c70" }, mouth: { base: "#6e3434", shade: "#4d2222" }, lip: { base: "#c46e6a", shade: "#a0524e" },
  nail: { base: "#f6dccb", shade: "#e2b9a4" }, cup: { base: "#e9eff4", shade: "#9fb0c0" }, coffee: { base: "#6b4430", shade: "#4b2e20" }, stool: { base: "#c9955e", shade: "#94683d" },
};
// HIS HAIR: short at the back and sides with sideburns, longer on top, parted on his left and
// swept up and over to his right in a soft quiff. The volume is three masses above the cap; the
// strands are drawn ON the cap's surface in the direction the hair grows, so they turn with him.
export const QUIFF: Ell[] = [
  { c: [-0.02, 0.95, 0.13], r: [0.32, 0.085, 0.26] },
];
const STRANDS: [number, number][][] = [
  ...[-0.24, -0.14, -0.04, 0.06].map((x) => [[0.15 + (x - 0.15) * 0.2, 0.34], [x * 0.95 + 0.01, 0.12], [x * 0.9, -0.12], [x * 0.85, -0.32]] as [number, number][]), // swept back from the part
  ...[0.22, 0.29].map((x) => [[x, 0.3], [x + 0.02, 0.08], [x + 0.03, -0.15]] as [number, number][]),                                                         // the short side
  [[0.16, 0.36], [0.16, 0.1], [0.16, -0.15]],                                                                                                              // the part
];
const hairStrands = (h: HeadCtx, cam: Camera): Mark[] => {
  const c = h.spec.skull[0], R = [c.r[0] + 0.045, c.r[1] + 0.045, c.r[2] + 0.045], px = project(cam, h.M(c.c)).s * h.hh, w = Math.max(0.7, px * 0.009), out: Mark[] = [];
  STRANDS.forEach((st, i) => {
    let cur: P[] = []; const flush = () => { if (cur.length > 1) out.push({ kind: "line", pts: cur, role: i === STRANDS.length - 1 ? "line" : "hairLine", w: i === STRANDS.length - 1 ? w * 0.9 : w, alpha: i === STRANDS.length - 1 ? 0.55 : 0.7 }); cur = []; };
    st.forEach(([x, z]) => {
      const u = x / R[0], v = z / R[2], y = c.c[1] + R[1] * Math.sqrt(Math.max(0, 1 - u * u - v * v)) + 0.012, q = h.M([x, y, c.c[2] + z]), n = norm(mv(h.f.R, [u / R[0], (y - c.c[1]) / R[1] / R[1], v / R[2]]));
      if (dot(n, norm(sub(cam.eye, q))) > 0.12) { const p = project(cam, q); cur.push([p.x, p.y]); } else flush();
    });
    flush();
  });
  return out;
};
const FACE = { line: "line", pupil: "pupil", white: "white", blush: "blush", brow: "hair", mouth: "mouth", lip: "lip" };

export const max: Character = {
  id: "max", name: "Max", version: "1.0.0", canonId: "adult",
  description: "Adult figure model, 7.5 heads, 1.78 m: short dark hair, athletic build, grey vest, blue shorts, white plimsolls.",
  roles: {
    skin: { family: "warm skin", hue: [10, 40], note: "one warm skin tone" }, shirt: { family: "cool grey", hue: [190, 230], note: "" },
    shorts: { family: "blue", hue: [200, 230], note: "" }, shoe: { family: "off-white", hue: [20, 60], note: "" }, hair: { family: "dark brown", hue: [0, 40], note: "" },
  },
  features: [{ id: "shortHair", parts: ["hair"], note: "cropped dark hair", visible: () => true }],
  pose: (p: Pose) => { checkPose(p, "theo"); return p; },
  toScene: (p: Pose, cam: Camera): Scene => {
    const b = build(THEO_SPEC, p, cam), r = b.rig, B = THEO_SPEC.body;
    // the shirt: the body's torso and hips in shirt colour, blousing over the band of the shorts
    { const coat = jacket(r, B, { role: "suit", inflate: 0.045, hemBelowHip: 0.4, hemFlare: 0.01 }) as any; b.parts.push(coat); }
    SIDES.forEach((s) => {
      b.parts.push(sleeve(r, B, s, { role: "suit", to: 1.94, inflate: 0.018, flare: 0.012 }), trouserLeg(r, B, s, { role: "shorts", to: 1.97, inflate: 0.04, flare: 0.02 }));
    });
    const neck = b.parts.find((q) => q.id === "neck")!; neck.marksFn = (c) => neckMarks(r, b.head.M, c);
    return assemble(cam, b, p, FACE, { character: "max", version: "1.1.0" }, () => {
      const out = [hairCap(b.head, "hair", { front: 0.86, side: 0.6, back: 0.28, lift: 0.04, sideburn: 0.12, volume: QUIFF })];
      out[0].marks.push(...hairStrands(b.head, cam));
      const sf = shirtFront(r, B, 0.045, cam); if (sf) out.push(sf);
      return out;
    });
  },
};
