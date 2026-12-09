// THEO, the realistic-canon adult (7.5 heads, 1.78 m). He exists to prove the human rig on the
// hard cases (turning, reaching, sitting, gripping, a hand pointed at the lens), so he wears as
// little as a figure-class model would: a T-shirt, shorts to just above the knee and plimsolls, which leave
// shoulders, elbows, knees, calves and hands to be judged.
import type { Camera } from "../../character/math3";
import type { Character, Pose, Scene } from "../../character/types";
import { CANON } from "../../character/human/canon";
import { ADULT_BODY } from "../../character/human/mannequin";
import { ADULT_HEAD, type Ell, type HeadCtx, type HeadSpec, hairCap, onFace } from "../../character/human/head";
import { shirtFront, jacket } from "./suit";
import { blouse, elbowMarks, kneeMarks, neckMarks, neckline, shorts, softSleeve } from "../theo/wardrobe";
import type { P } from "../../core";
import type { Mark } from "../../character/types";
import { dot, mul, mv, norm, project, sub } from "../../character/math3";
import type { V3 } from "../../character/math3";
import { type FigureSpec, assemble, build, checkPose } from "../../character/human/figure";
import { trouserLeg } from "../../character/human/clothing";
import { sleeve, coatBody } from "../../character/human/clothing";
import { SIDES } from "../../character/human/skeleton";
import type { Palette } from "../../character/render/storybook";

export const MAX_HEAD: HeadSpec = {
  ...ADULT_HEAD,
  // a man's head that TAPERS: cheekbones the widest, the jaw angles in from them (0.8 of the cheek
  // width), a chin that comes forward; no box. Lips are their own small part (see lipsPart).
  skull: [
    { c: [0, 0.65, -0.06], r: [0.33, 0.41, 0.45] },
    { c: [0.235, 0.45, 0.16], r: [0.1, 0.09, 0.13] }, { c: [-0.235, 0.45, 0.16], r: [0.1, 0.09, 0.13] },
    { c: [0.2, 0.17, 0.03], r: [0.08, 0.09, 0.1] }, { c: [-0.2, 0.17, 0.03], r: [0.08, 0.09, 0.1] },
    { c: [0, 0.61, 0.34], r: [0.26, 0.05, 0.08] },
    { c: [0, 0.21, 0.27], r: [0.13, 0.12, 0.11] },
    { c: [0.03, 0.045, 0.3], r: [0.06, 0.06, 0.08] }, { c: [-0.03, 0.045, 0.3], r: [0.06, 0.06, 0.08] },
  ],
  nose: [{ c: [0, 0.52, 0.39], r: [0.026, 0.035, 0.03] }, { c: [0, 0.44, 0.425], r: [0.029, 0.045, 0.031] }, { c: [0, 0.365, 0.45], r: [0.036, 0.029, 0.031] }],
  ear: { c: [0.335, 0.43, -0.03], r: [0.058, 0.13, 0.08] },
  eyeW: 0.07, eyeH: 0.033, eyeX: 0.135, browY: 0.6, mouthW: 0.088,
  bridge: false, nasolabial: 0, earMin: 0.5,
};
export const THEO_SPEC: FigureSpec = {
  canon: CANON.adult, height: 1.78, body: ADULT_BODY, head: MAX_HEAD,
  roles: { skin: "skin", torso: "shirt", hips: "shirt", foot: "shoe" },
  inflate: { torso: 0.025, hips: 0.035, foot: 0.03 },
};
// THE CLOTH: a suit sleeve and a trouser leg are TUBES that hang from the shoulder and the hip, not
// the muscles under them: no deltoid bubble, no calf, the trouser falls straight to the shoe.
const CLOTH = {
  ...ADULT_BODY,
  upperArm: [["upper", [0.02, -0.2, 0], [0.19, 0.24, 0.21]], ["upper", [0, -0.68, 0.02], [0.19, 0.44, 0.2]], ["upper", [0, -1.36, -0.01], [0.17, 0.13, 0.17]]],
  foreArm: [["fore", [0.01, -0.3, 0.01], [0.17, 0.32, 0.16]], ["fore", [0, -0.74, 0], [0.155, 0.24, 0.15]], ADULT_BODY.foreArm[2]],
  thigh: [["thigh", [0.04, -0.25, 0], [0.33, 0.38, 0.34]], ["thigh", [0, -0.92, 0.04], [0.29, 0.52, 0.29]], ["thigh", [0, -1.77, 0.02], [0.255, 0.18, 0.255]]],
  shin: [["shin", [0, -0.05, 0.02], [0.25, 0.16, 0.25]], ["shin", [0.01, -0.62, -0.03], [0.245, 0.5, 0.245]], ["shin", [0, -1.6, 0], [0.24, 0.12, 0.24]]],
} as typeof ADULT_BODY;
export const MAX_PALETTE: Palette = {
  skin: { base: "#ecc3a4", shade: "#d2a283", line: "#9a6a52" }, skinSh: { base: "#b7826a", shade: "#b7826a" }, shirt: { base: "#2c3340", shade: "#1b2029" }, shorts: { base: "#262b35", shade: "#161a21" }, suit: { base: "#2c3340", shade: "#1a1f27" },
  shoe: { base: "#26201c", shade: "#110e0c" }, shirtW: { base: "#f1f0ec", shade: "#c9ccd2" }, tie: { base: "#5b1f2a", shade: "#3a121a" }, lapel: { base: "#323a49", shade: "#232a35" }, button: { base: "#14171d", shade: "#0b0d10" }, hair: { base: "#3a2c24", shade: "#2a1f19", line: "#1e1612" }, hairLine: { base: "#2a201c", shade: "#1c1512" }, pupil: { base: "#4a3527", shade: "#2e2118" },
  white: { base: "#f2ebe1", shade: "#e2d8cb" }, blush: { base: "#e39a8e", shade: "#c77c70" }, mouth: { base: "#6e3434", shade: "#4d2222" }, lip: { base: "#c46e6a", shade: "#a0524e" },
  nail: { base: "#f6dccb", shade: "#e2b9a4" }, cup: { base: "#e9eff4", shade: "#9fb0c0" }, coffee: { base: "#6b4430", shade: "#4b2e20" }, stool: { base: "#c9955e", shade: "#94683d" },
};
// HIS HAIR: short at the back and sides with sideburns, longer on top, parted on his left and
// swept up and over to his right in a soft quiff. The volume is three masses above the cap; the
// strands are drawn ON the cap's surface in the direction the hair grows, so they turn with him.
export const QUIFF: Ell[] = [
  { c: [-0.03, 0.95, 0.12], r: [0.3, 0.075, 0.25] },   // the top, swept over
  { c: [-0.13, 0.9, 0.24], r: [0.15, 0.07, 0.1] },     // the front of the sweep, falling to his right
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
// THE SOFT SHADOWS a painter puts on a face (eye sockets, the nose's far side, under the nose and the
// lip, the hair's shadow on the brow) and under the jaw on the neck. Soft fills, clipped to the part.
const faceShade = (h: HeadCtx, cam: Camera): Mark[] => {
  const S = h.spec, px = project(cam, h.M([0, 0.45, 0])).s * h.hh, m: Mark[] = [], soft = px * 0.013;
  const ell = (x: number, y: number, rx: number, ry: number, n = 14): [number, number][] => Array.from({ length: n }, (_, i) => [x + Math.cos((i / n) * Math.PI * 2) * rx, y + Math.sin((i / n) * Math.PI * 2) * ry]);
  const put = (pts: [number, number][], a: number, k = 1, min = 0.08) => { const f = pts.map(([x, y]) => onFace(h, x, y)); if (f.filter((q) => q.facing > min).length < pts.length * 0.6) return; m.push({ kind: "fill", pts: f.map((q) => q.p), role: "skinSh", alpha: a, soft: soft * k }); };
  // the side away from the light (light from upper left on screen): the side whose cheek lands further right
  const sd = onFace(h, 0.2, 0.42).p[0] > onFace(h, -0.2, 0.42).p[0] ? 1 : -1;
  [-1, 1].forEach((s) => put(ell(s * S.eyeX, S.eyeY + 0.014, S.eyeW * 1.7, 0.048), s === sd ? 0.6 : 0.42));
  put([[sd * 0.02, 0.53], [sd * 0.052, 0.5], [sd * 0.062, 0.4], [sd * 0.05, 0.345], [sd * 0.022, 0.36], [sd * 0.026, 0.45]], 0.6, 0.6);
  put(ell(0, S.noseY - 0.028, 0.048, 0.014, 10), 0.6, 0.5);
  put(ell(0, S.mouthY - 0.05, 0.048, 0.016, 10), 0.5, 0.6);
  put(ell(sd * 0.225, 0.27, 0.065, 0.12, 12), 0.2, 2, 0.05);
  put(ell(0, 0.86, 0.3, 0.04, 16), 0.45, 1);
  // in profile the mouth is a short line from the lips back to the corner
  if (onFace(h, 0, S.mouthY).facing < 0.45 && Math.max(onFace(h, 0.07, S.mouthY).facing, onFace(h, -0.07, S.mouthY).facing) > 0.1) { const nz = onFace(h, 0.06, S.mouthY).facing > onFace(h, -0.06, S.mouthY).facing ? 1 : -1, P2 = (q: V3) => { const r = project(cam, h.M(q)); return [r.x, r.y] as [number, number]; }; m.push({ kind: "line", pts: [P2([0, S.mouthY, 0.395]), P2([nz * 0.03, S.mouthY + 0.002, 0.375]), P2([nz * 0.065, S.mouthY + 0.008, 0.335])], role: "line", w: Math.max(0.8, px * 0.009), alpha: 0.75 }); }
  return m;
};
const jawShadow = (h: HeadCtx, cam: Camera): Mark[] => {
  const px = project(cam, h.M([0, 0.2, 0])).s * h.hh, P = (q: V3): [number, number] => { const r = project(cam, h.M(q)); return [r.x, r.y]; };
  return [{ kind: "fill", pts: [[-0.3, 0.2, -0.1], [0.3, 0.2, -0.1], [0.24, -0.12, 0.12], [0, -0.16, 0.2], [-0.24, -0.12, 0.12]].map((q) => P(q as V3)), role: "skinSh", alpha: 0.75, soft: px * 0.04 }];
};
// THE LIPS: a small form of their own, drawn only where it breaks the face's silhouette (in profile)
const lipsPart = (h: HeadCtx) => {
  const B = (c: V3, r: V3) => ({ c: h.M(c), R: h.f.R, r: mul(r, h.hh) });
  const y = h.spec.mouthY;
  return { id: "lips", role: "skin", groups: [{ blobs: [B([0, y + 0.02, 0.37], [0.07, 0.022, 0.032]), B([0, y - 0.022, 0.36], [0.06, 0.022, 0.032])], mode: "each" as const }], over: ["head"], depthAt: h.M([0, y, 0.3]), seams: [] };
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
    { const coat = jacket(r, B, { role: "suit", inflate: 0.045, hemBelowHip: 0.62, hemFlare: 0.03 }) as any; b.parts.push(coat); }
    SIDES.forEach((s) => {
      b.parts.push(sleeve(r, CLOTH, s, { role: "suit", to: 1.94, inflate: 0.012, flare: 0.01 }), trouserLeg(r, CLOTH, s, { role: "shorts", to: 1.97, inflate: 0.012, flare: 0.012 }));
    });
    const neck = b.parts.find((q) => q.id === "neck")!; neck.marksFn = (c) => jawShadow(b.head, c);
    b.parts.push(lipsPart(b.head) as any);
    const sc = assemble(cam, b, p, FACE, { character: "max", version: "1.2.0" }, () => {
      const out = [hairCap(b.head, "hair", { front: 0.86, side: 0.58, back: 0.28, lift: 0.03, sideburn: 0.12, volume: QUIFF })];
      out[0].marks.push(...hairStrands(b.head, cam));
      const sf = shirtFront(r, B, 0.045, cam); if (sf) out.push(sf);
      return out;
    });
    const P = (id: string) => sc.parts.find((q) => q.id === id);
    const hd = P("head"); if (hd) { hd.marks.unshift(...faceShade(b.head, cam)); hd.clipMarks = true; hd.shadeK = 0.16; hd.softK = 0.8; }
    const ns = P("nose"); if (ns) { ns.inkOut = "head"; ns.shadeK = 0.18; ns.softK = 0.8; }
    const lp = P("lips"); if (lp) { lp.inkOut = "head"; lp.paintOut = true; lp.shadeK = 0; }
    const nk = P("neck"); if (nk) { nk.clipMarks = true; nk.shadeK = 0.12; nk.softK = 0.8; }
    ["earL", "earR"].forEach((id) => { const e = P(id); if (e) { e.shadeK = 0.12; e.softK = 0.6; } });
    const hr = P("hair"); if (hr) { hr.shadeK = 0.06; hr.softK = 1; hr.inkOut = "head"; }
    return sc;
  },
};
