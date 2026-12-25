// FLAT (Restless/Duhless test): the same Scene, painted as clean cel shapes. Each part's blob
// polygons are rasterised, blurred and re-thresholded so the sausage bumps melt into one smooth
// silhouette; a thin outline in the part's own dark colour, a shade band on the far side, no paper.
import type { Mark, Part, Scene } from "../types";
import type { Palette } from "./storybook";
type P = [number, number];
const pathPolys = (c: CanvasRenderingContext2D, polys: P[][], dx = 0, dy = 0) => { c.beginPath(); polys.forEach((s) => { s.forEach(([x, y], i) => (i ? c.lineTo(x + dx, y + dy) : c.moveTo(x + dx, y + dy))); c.closePath(); }); };
const mk = (w: number, h: number) => { const cv = document.createElement("canvas"); cv.width = Math.max(1, w); cv.height = Math.max(1, h); return cv; };
const hexA = (hex: string) => hex;
// one smooth alpha mask of the part, at device resolution, thresholded at `cut`
const maskOf = (polys: P[][], bx: number, by: number, w: number, h: number, sc: number, blur: number, cut: number) => {
  const a = mk(w, h), ca = a.getContext("2d")!; ca.setTransform(sc, 0, 0, sc, -bx * sc, -by * sc); ca.fillStyle = "#fff"; pathPolys(ca, polys); ca.fill("nonzero");
  const b = mk(w, h), cb = b.getContext("2d")!; cb.filter = `blur(${blur}px)`; cb.drawImage(a, 0, 0); cb.filter = "none";
  const id = cb.getImageData(0, 0, w, h), d = id.data, t = cut * 255;
  for (let i = 3; i < d.length; i += 4) { const v = d[i]; d[i] = v >= t + 24 ? 255 : v <= t - 24 ? 0 : Math.round(((v - (t - 24)) / 48) * 255); d[i - 1] = d[i - 2] = d[i - 3] = 255; }
  cb.putImageData(id, 0, 0); return b;
};
const tint = (m: HTMLCanvasElement, col: string) => { const o = mk(m.width, m.height), c = o.getContext("2d")!; c.drawImage(m, 0, 0); c.globalCompositeOperation = "source-in"; c.fillStyle = col; c.fillRect(0, 0, o.width, o.height); return o; };
export type FlatOpts = { line?: string; lineK?: number; smooth?: number; shade?: number; rim?: string; soft?: number };
export const drawFlatMarks = (c: CanvasRenderingContext2D, marks: Mark[], col: (r: string) => string, k = 1) => {
  marks.forEach((m) => {
    c.globalAlpha = (m as { alpha?: number }).alpha ?? 1;
    if (m.kind === "line") { c.lineCap = "round"; c.lineJoin = "round"; c.strokeStyle = col(m.role); c.lineWidth = m.w * k; c.beginPath(); m.pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); if (m.closed) c.closePath(); c.stroke(); }
    else if (m.kind === "fill" && m.soft) { c.save(); c.filter = `blur(${m.soft * c.getTransform().a}px)`; c.fillStyle = col(m.role); c.beginPath(); m.pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); c.restore(); }
    else if (m.kind === "fill") { c.fillStyle = col(m.role); c.beginPath(); m.pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); if (m.line) { c.strokeStyle = "rgba(30,24,22,.7)"; c.lineWidth = m.line * k; c.stroke(); } }
    else { c.fillStyle = col(m.role); c.beginPath(); c.ellipse(m.at[0], m.at[1], Math.max(0.3, m.rx), Math.max(0.3, m.ry), m.rot, 0, Math.PI * 2); c.fill(); }
    c.globalAlpha = 1;
  });
};
export const renderFlat = (ctx: CanvasRenderingContext2D, scene: Scene, pal: Palette, o: FlatOpts = {}) => {
  const T = ctx.getTransform(), sc = T.a, L = scene.light, sw = (r: string) => pal[r] ?? { base: "#ff00ff", shade: "#990099" };
  const col = (r: string) => (r === "line" ? (o.line ?? "#2b211d") : sw(r).base);
  const byId = new Map(scene.parts.map((p) => [p.id, p]));
  for (const part of scene.parts) {
    if (part.fill !== false && part.polys.length) {
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; part.polys.forEach((q) => q.forEach(([x, y]) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); }));
      const pad = 14, bx = x0 - pad, by = y0 - pad, w = Math.ceil((x1 - x0 + pad * 2) * sc), h = Math.ceil((y1 - y0 + pad * 2) * sc);
      const blur = Math.max(1.2, Math.min(7, part.size * sc * (o.smooth ?? 0.16)));
      const s = sw(part.role), lw = Math.max(1, Math.min(3.2, 0.6 + part.size * 0.03)) * sc * (o.lineK ?? 1);
      const fillM = maskOf(part.polys, bx, by, w, h, sc, blur, 0.5), host = part.inkOut ? byId.get(part.inkOut) : undefined;
      let lineM = part.outline === false || (part.keepLine && !host) ? null : maskOf(part.polys, bx, by, w, h, sc, blur + lw * 0.6, 0.5 - Math.min(0.42, lw / (blur * 2.2 + 1)));
      if (lineM && host) { // ink only where the form breaks out of its host's silhouette (a nose, lips in profile)
        const e = lineM.getContext("2d")!; e.save(); e.setTransform(sc, 0, 0, sc, -bx * sc, -by * sc); e.globalCompositeOperation = "destination-out"; e.fillStyle = "#000"; pathPolys(e, host.polys as P[][]); e.fill("nonzero"); e.restore();
      }
      const k = part.size * sc * (part.shadeK ?? o.shade ?? 0.3), sb = Math.max(0, k * (part.softK ?? o.soft ?? 0));
      // paint: shade everywhere, base where the form is lit (the mask shifted toward the light, clipped back to the form); soft: the terminator blurred
      const paint = mk(w, h), cp = paint.getContext("2d")!; cp.drawImage(tint(fillM, s.shade), 0, 0); cp.globalCompositeOperation = "source-atop";
      if (sb > 0.5) { cp.filter = `blur(${sb}px)`; cp.drawImage(tint(fillM, s.base), L[0] * k, L[1] * k); cp.filter = "none"; cp.globalAlpha = 0.55; cp.drawImage(tint(fillM, s.base), L[0] * k * 1.6, L[1] * k * 1.6); cp.globalAlpha = 1; }
      else cp.drawImage(tint(fillM, s.base), L[0] * k, L[1] * k);
      if (o.rim) { cp.globalAlpha = 0.35; cp.drawImage(tint(fillM, o.rim), -L[0] * k * 0.12, -L[1] * k * 0.12); cp.globalAlpha = 1; cp.drawImage(tint(fillM, s.base), L[0] * k * 0.95, L[1] * k * 0.95); }
      if (host && part.paintOut) { const e = cp; e.save(); e.globalCompositeOperation = "destination-out"; e.setTransform(sc, 0, 0, sc, -bx * sc, -by * sc); e.fillStyle = "#000"; pathPolys(e, host.polys as P[][]); e.fill("nonzero"); e.restore(); }
      const clip = part.clipTo ? byId.get(part.clipTo)?.polys : undefined;
      ctx.save(); if (clip?.length) { pathPolys(ctx, clip as P[][]); ctx.clip("nonzero"); }
      ctx.setTransform(1, 0, 0, 1, T.e, T.f);
      if (lineM) ctx.drawImage(tint(lineM, s.line ?? darker(s.shade)), bx * sc, by * sc);
      ctx.drawImage(paint, bx * sc, by * sc);
      ctx.restore();
    }
    ctx.save(); if (part.clipMarks && part.polys.length) { pathPolys(ctx, part.polys as P[][]); ctx.clip("nonzero"); } drawFlatMarks(ctx, part.marks, col, 0.85); ctx.restore();
  }
};
const darker = (hex: string) => { const n = parseInt(hex.slice(1), 16), f = 0.55; return `rgb(${Math.round(((n >> 16) & 255) * f)},${Math.round(((n >> 8) & 255) * f)},${Math.round((n & 255) * f)})`; };
