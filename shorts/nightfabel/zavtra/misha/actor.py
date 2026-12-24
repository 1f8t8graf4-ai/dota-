"""Актёр: голова + шея + корпус в одежде. Одна модель на героя на все кадры.

render() собирает объём, считает видимые области и тени и рисует всё плоско:
1) заливки областей, 2) черты лица и линии одежды, 3) тень от формы и падающая тень
поверх (умножением, поэтому глаза и губы в тени тоже темнеют), 4) контровой свет.
"""

import numpy as np
import cv2, skia
from math import pi
from rig import Frame, Part, Mesh, lathe, superellipse, rot, curve, smooth, gauss, unit, col4, mix
from head import Head
from paint import Light, paint, lin
import face as F

NECK_TOP = np.array([0, 60, -16.0])  # шарнир головы в её координатах
BODY_NECK = np.array([0, -175, -16.0])  # тот же шарнир в координатах корпуса


class Torso:
    """Корпус по пояс: сечения как у головы. y = 0 — линия плеч, вниз — к поясу."""

    def __init__(self, p):
        self.p = p
        self.A = curve(p["ta"])
        self.F = curve(p["tf"])
        self.B = curve(p["tb"])
        self.Nq = curve(p["tn"])

    def mesh(self, y1=420):
        ys = np.linspace(-60, y1, 90)

        def sec(y, t):
            x, z = superellipse(self.A(y), self.F(y), self.B(y), self.Nq(y), t)
            # грудь чуть вперёд, лопатки назад
            z = z + 6 * gauss(y - 70, 60) * (np.cos(t) > 0) * gauss(x, 90)
            return x, z

        return Mesh(lathe(ys, sec, 120), "torso")


class Actor:
    def __init__(self, p, look):
        self.p, self.look = p, look
        self.head = Head(p)
        self.torso = Torso(p)
        self._cache = {}

    # --- сборка ---
    def parts(self, st):
        body_pos = np.asarray(st.get("pos", (0, 0, 0)), float)
        bR = rot(st.get("body_yaw", 0), st.get("body_pitch", 0), st.get("body_roll", 0))
        hy, hp, hr = st.get("yaw", 0), st.get("pitch", 0), st.get("roll", 0)
        Rh = rot(hy, hp, hr)
        Rn = rot(hy * 0.55, hp * 0.5, hr * 0.5)
        e = st["e"]

        drop = np.array([0, self.p.get("neck_drop", 0), 0.0])

        def place(Rrel):
            R = bR @ Rrel
            t = body_pos + bR @ (BODY_NECK + drop - Rrel @ NECK_TOP)
            return R, t

        key = ("skull", round(e.get("jaw", 0), 3), round(e.get("smile", 0), 3))
        if key not in self._cache:
            self._cache[key] = self.head.skull(e)
        skull = self._cache[key]
        if "helmet" not in self._cache:
            self._cache["helmet"] = self.head.helmet()
            self._cache["earR"] = self.head.ear(1)
            self._cache["earL"] = self.head.ear(-1)
            self._cache["neck"] = self.head.neck()
            self._cache["torso"] = self.torso.mesh(st.get("torso_len", 420))
        R, t = place(Rh)
        Rn_, tn = place(Rn)
        out = [
            Part(self._cache["torso"], bR, body_pos, 0, "torso"),
            Part(self._cache["neck"], Rn_, tn, 0, "neck"),
            Part(skull, R, t, 0, "skull"),
            Part(self._cache["earR"], R, t, 0, "earR"),
            Part(self._cache["earL"], R, t, 0, "earL"),
        ]
        if self._cache["helmet"] is not None:
            out.append(Part(self._cache["helmet"], R, t, 0, "hair"))
        return out

    # --- области одежды на корпусе (по точке корпуса в его координатах) ---
    def wardrobe(self, fr, ids):
        p = self.p
        L = fr.L
        x, y, z = L[..., 0], L[..., 1], L[..., 2]
        torso = fr.id == ids["torso"]
        neck = fr.id == ids["neck"]
        front = z > 0
        reg = {}
        if p["dress"] == "suit":
            v = p.get("vneck", 46) * np.clip(1 - (y + 25) / 285, 0, 1)
            lap = p.get("lapel", 32) * np.clip(1 - (y - 170) / 90, 0, 1) * (y > -28) * (0.75 + 0.25 * np.clip((y + 10) / 60, 0, 1))
            shirt = torso & front & (np.abs(x) < v) & (y > -60)
            tie_w = np.where(y < p.get("knot_y", -4), 15 + 0.25 * (y + 14), 12 + 0.06 * (y - 4))
            tie = shirt & (np.abs(x - 0.0) < tie_w) & (y > p.get("knot_top", -30))
            lapel = torso & front & (np.abs(x) >= v) & (np.abs(x) < v + lap) & ~shirt
            jacket = torso & ~shirt & ~lapel
            # воротник рубашки на шее
            nz = np.clip(L[..., 2] / 40, -1, 1)
            collar = neck & (L[..., 1] > 150 + 14 * nz)
            # ворот расстёгнут: под узлом видна кожа
            throat = shirt & (np.abs(x) < 9 * np.clip(1 - (y + 45) / 30, 0, 1)) & (y < -16) & p.get("open_collar", False)
            reg["jacket"] = jacket
            reg["lapel"] = lapel
            reg["shirt"] = (shirt & ~tie & ~throat) | collar
            reg["tie"] = tie & ~throat
            reg["skin_body"] = throat
        else:  # рубашка с расстёгнутым воротом
            v = p.get("vneck", 24) * np.clip(1 - (y + 40) / 120, 0, 1)
            open_ = torso & front & (np.abs(x) < v)
            nz = np.clip(L[..., 2] / 46, -1, 1)
            collar = neck & (L[..., 1] > 160 + 14 * nz) & (nz < 0.35)
            reg["shirt"] = (torso & ~open_) | collar
            reg["skin_body"] = open_
        return reg

    # --- рисование ---
    def shoulder(self, st, side):
        """Точка плечевого сустава в мире (side = +1 — правое плечо по оси x корпуса)."""
        bR = rot(st.get("body_yaw", 0), st.get("body_pitch", 0), st.get("body_roll", 0))
        pos = np.asarray(st.get("pos", (0, 0, 0)), float)
        x = side * (self.torso.A(10) - 34)
        return pos + bR @ np.array([x, 26.0, -6.0])

    def render(self, c, cam, st, light, box, ss=2.0, shadow_res=1400, extra=(), decor=None):
        """extra — меши в мировых координатах: dict(mesh, name, layer[, alb]).
        layer: "skin" — кожа, "sleeve" — рукав в цвет одежды, иначе своя заливка alb.
        decor(c, fr, ids, paths) рисует детали поверх заливок, до теней."""
        e = F.expr(**st.get("expr", {}))
        st = dict(st)
        st["e"] = e
        fr = Frame(cam, box, ss)
        for part in self.parts(st):
            fr.add(part)
        I3 = np.eye(3)
        for x in extra:
            fr.add(Part(x["mesh"], I3, np.zeros(3), 0, x["name"]))
        fr.build(light.key, shadow_res)
        ids = {p.name: p.pid for p in fr.parts}
        xids = {}
        for x in extra:
            xids.setdefault(x["layer"], []).append(ids[x["name"]])
        head_part = fr.parts[ids["skull"]]
        p, look = self.p, self.look
        skin = np.isin(fr.id, [ids["skull"], ids["earR"], ids["earL"]])
        neck = fr.id == ids["neck"]
        reg = self.wardrobe(fr, ids)
        skin_all = skin | (neck & ~reg.get("shirt", np.zeros_like(neck))) | reg.get("skin_body", np.zeros_like(neck))
        if "skin" in xids:
            skin_all = skin_all | np.isin(fr.id, xids["skin"])
        if "sleeve" in xids:
            sl = np.isin(fr.id, xids["sleeve"])
            key_ = "jacket" if p["dress"] == "suit" else "shirt"
            reg[key_] = reg.get(key_, np.zeros_like(sl)) | sl
        hair = fr.id == ids.get("hair", -9)

        layers = []  # (маска, альбедо, оттенок тени)
        flat_layers = set()
        for x in extra:
            if x["layer"] not in ("skin", "sleeve") and not any(l[0] == x["layer"] for l in layers):
                layers.append((x["layer"], np.isin(fr.id, xids[x["layer"]]), x["alb"]))
                if x.get("flat"):
                    flat_layers.add(x["layer"])
        cl = p["cloth"]
        for name in ("jacket", "lapel", "shirt", "tie"):
            if name in reg:
                layers.append((name, reg[name], cl[name]))
        layers.append(("skin", skin_all, p["skin"]))
        if hair.any():
            layers.append(("hair", hair, p["hair_col"]))

        paths = {}
        # 1) заливки
        for name, m, alb in layers:
            if not m.any():
                continue
            mm = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            path = fr.path(mm, 0.8)
            paths[name] = path
            lit = np.asarray(alb[:3]) * light.key_col
            b = path.getBounds()
            Lk = light.key
            dx, dy = -Lk[0], -Lk[1]
            n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
            dx, dy = dx / n, dy / n
            r = max(b.width(), b.height()) / 2
            g = 0.0 if any(x["layer"] == name and x.get("flat") for x in extra) else p.get("grad", 0.07)
            sh = lin(b.centerX() - dx * r, b.centerY() - dy * r, b.centerX() + dx * r, b.centerY() + dy * r,
                     [lit * (1 + g), lit * (1 - g)])
            c.drawPath(path, paint(c, lit, shader=sh))

        # 2) черты лица и детали
        M = F.Mapper(self.head, head_part, cam, e)
        pal = F.face_pal(p["skin"], look, light)
        Lx = fr.L[..., 0]
        Ly = fr.L[..., 1]
        Lz = fr.L[..., 2]
        on_skull = fr.id == ids["skull"]

        def foot(cx, cy, rx, ry):
            return on_skull & (Lz > 15) & (((Lx - cx) / rx) ** 2 + ((Ly - cy) / ry) ** 2 < 1)

        light_side = 1 if (light.key @ head_part.R[:, 0]) > 0 else -1
        if "skin" in paths:
            # щетина и тень бритой кожи
            if look.get("stubble", 0) > 0:
                dens = self.stubble_density(np.abs(Lx), Ly, Lz) * on_skull
                if (dens > 0.2).any():
                    c.save()
                    c.clipPath(paths["skin"], doAntiAlias=True)
                    stc = mix(np.asarray(p["skin"][:3]) * light.amb_col * 0.7, (0.24, 0.24, 0.31), 0.6)
                    for lv, al in ((0.2, 0.5), (0.55, 0.45)):
                        m_ = dens > lv
                        if m_.sum() > 20:
                            pt_ = paint(c, stc, look["stubble"] * al)
                            pt_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3.2 * M.scale()))
                            c.drawPath(fr.path(m_, 2.0), pt_)
                    # точки щетины — гуще там, где гуще щетина
                    rng = np.random.default_rng(11)
                    pts = np.column_stack([rng.uniform(-82, 82, 3200), rng.uniform(0, 122, 3200)])
                    axp, yp = np.abs(pts[:, 0]), pts[:, 1]
                    zp = self.head.front(pts[:, 0], pts[:, 1], e)
                    dp = self.stubble_density(axp, yp, zp)
                    keep = (rng.uniform(0, 1, len(dp)) < dp * 0.9) & (axp < self.head.A(yp) - 2)
                    pts, dp = pts[keep], dp[keep]
                    Sp = M(pts, lift=0.8)
                    dot = paint(c, stc * 0.7, min(1.0, look["stubble"] * 1.4))
                    rr = 0.42 * M.scale()
                    for (px, py) in Sp:
                        c.drawCircle(float(px), float(py), rr, dot)
                    c.restore()
            if look.get("scalp", 0) > 0:
                phi = np.degrees(np.arctan2(Lx, Lz))
                yh = self.head.hairline(phi)
                sc = on_skull & (Ly < yh) & (Ly > -200)
                if sc.any():
                    c.save()
                    c.clipPath(paths["skin"], doAntiAlias=True)
                    c.drawPath(fr.path(sc, 3.0), paint(c, np.asarray(p["hair_col"]) * 1.3, look["scalp"]))
                    c.restore()
            for side in (-1, 1):
                fp = fr.path(foot(side * 31, -6, 30, 26), 0.6)
                c.save()
                c.clipPath(fp, doAntiAlias=True)
                F.draw_eye(c, M, e, side, look, pal)
                F.draw_brow(c, M, e, side, look, pal)
                c.restore()
            fp = fr.path(foot(0, 40, 34, 30), 0.6)
            c.save()
            c.clipPath(fp, doAntiAlias=True)
            F.draw_nose(c, M, e, look, pal, light_side)
            c.restore()
            fp = fr.path(on_skull & (Lz > 15) & (np.abs(Lx) < 46) & (Ly > 44) & (Ly < 100), 0.6)
            c.save()
            c.clipPath(fp, doAntiAlias=True)
            F.draw_mouth(c, M, e, look, pal)
            c.restore()
            self.ears(c, fr, ids, pal)

        if "hair" in paths:
            self.strands(c, fr, paths["hair"], head_part, cam, light)

        self.cloth_lines(c, fr, reg, paths, light)
        if decor is not None:
            decor(c, fr, ids, paths)

        # 3) тень поверх всего — умножением
        for name, m, alb in layers:
            if name not in paths:
                continue
            lit = np.asarray(alb[:3]) * light.key_col
            tint = np.array(p["tint"].get(name, (1, 1, 1)))
            shc = np.asarray(alb[:3]) * light.amb_col * tint
            k = np.clip(shc / np.maximum(lit, 1e-3), 0, 1)
            shm = (m & fr.cast) if name in flat_layers else (m & ~fr.lit())
            if name == "skin":
                # падающая тень носа и губ на лице читается как усы — оставляем только тень формы
                zone = on_skull & (Lz > 10) & (np.abs(Lx) < 60) & (Ly > -30) & (Ly < 118)
                # низ носа под верхним светом — сиреневое пятно-«усы»; его тень рисует face.draw_nose
                nose_cut = zone & (np.abs(Lx) < 26) & (Ly > 18) & (Ly < 58)
                shm = shm & ~(zone & (fr.ndl > -0.12)) & ~nose_cut  # в зоне лица — только явно отвёрнутые от света места
            shm = fr.islands(shm, 80) & m
            if shm.any():
                c.save()
                c.clipPath(paths[name], doAntiAlias=True)
                pt = paint(c, k)
                pt.setBlendMode(skia.BlendMode.kMultiply)
                c.drawPath(fr.path(shm, 1.0), pt)
                # глубокая тень на дальней стороне
                d2 = m & (fr.ndl < -0.42)
                if name == "skin":
                    d2 = d2 & ~nose_cut
                d2 = fr.islands(d2, 40) & m
                if d2.any() and name != "hair" and name not in flat_layers:
                    pt2 = paint(c, np.clip(0.86 + 0.1 * k, 0, 1))
                    pt2.setBlendMode(skia.BlendMode.kMultiply)
                    c.drawPath(fr.path(d2, 2.2), pt2)
                c.restore()

        # 4) контровой свет
        if light.rim is not None and light.rim_k > 0:
            nr = np.einsum("hwk,k->hw", fr.N, light.rim)
            nv = np.einsum("hwk,hwk->hw", fr.N, fr.V)
            for name, m, alb in layers:
                if name not in paths or name in flat_layers:
                    continue
                rr = m & (nr > 0.32) & (nv < (0.3 if name in ("skin", "hair") else 0.16))
                rr = fr.islands(rr, 6) & m
                if rr.any():
                    c.save()
                    c.clipPath(paths[name], doAntiAlias=True)
                    lit = np.asarray(alb[:3]) * light.key_col
                    pt = paint(c, mix(lit, light.rim_col, 0.7), light.rim_k * (1 if name in ("skin", "hair") else 0.45))
                    pt.setBlendMode(skia.BlendMode.kScreen)
                    c.drawPath(fr.path(rr, 0.7), pt)
                    c.restore()
        return fr, paths

    @staticmethod
    def stubble_density(ax, y, z):
        """Плотность щетины 0..1 по точке лица (|x|, y, z в координатах головы)."""
        yb = 12 + 0.95 * np.clip(76 - ax, 0, 60)
        cheek = smooth(y - yb, 0, 16) * smooth(ax, 18, 32)
        mou = smooth(y, 43, 50) * (1 - smooth(y, 56, 60)) * (1 - smooth(ax, 20, 29))
        chin = smooth(y, 75, 86) * (1 - smooth(ax, 34, 46))
        d = np.maximum(np.maximum(cheek, mou), chin)
        d = d * smooth(z, -4, 12) * (1 - smooth(y, 118, 128))
        return d

    def ears(self, c, fr, ids, pal):
        """Раковина уха темнее, завиток по краю — по точке уха в его собственных осях."""
        rx, ry, rz = self.p.get("ear", (6, 30, 17))
        for nm, side in (("earR", 1), ("earL", -1)):
            m = fr.id == ids[nm]
            if m.sum() < 30:
                continue
            P = fr.L - np.array([side * (self.head.A(14) + 4.5), 14, -8])
            a = np.radians(24) * side
            ez = -np.sin(a) * P[..., 0] + np.cos(a) * P[..., 2]
            ey = P[..., 1]
            r2 = (ey / ry) ** 2 + ((ez - 2) / (rz * (1 - 0.25 * smooth(ey, 5, 30)))) ** 2
            concha = m & (r2 < 0.42) & (ey > -16)
            rimk = m & (r2 > 0.6) & (r2 < 0.82) & (ez > -4)
            c.save()
            c.clipPath(fr.path(m, 0.8), doAntiAlias=True)
            if concha.sum() > 12:
                pt = paint(c, pal["crease"], 0.5)
                pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.2 * fr.ss))
                c.drawPath(fr.path(concha, 1.4), pt)
            if rimk.sum() > 12:
                pt = paint(c, pal["crease"], 0.35)
                c.drawPath(fr.path(rimk, 1.0), pt)
            c.restore()

    def strands(self, c, fr, hair_path, head_part, cam, light):
        """Пряди: светлые и тёмные мазки по объёму шапки волос."""
        h = self.head
        rng = np.random.default_rng(self.p.get("seed", 3))
        c.save()
        c.clipPath(hair_path, doAntiAlias=True)
        hl = np.asarray(self.p["hair_col"]) * light.key_col
        s = cam.scale_at(head_part.t) if hasattr(cam, "scale_at") else cam.s
        for k in range(self.look.get("strands", 46)):
            ph0 = rng.uniform(-150, 150)
            y0 = rng.uniform(-112, -70) if abs(ph0) < 70 else rng.uniform(-105, -40)
            # направление: макушка → вперёд и в стороны, виски назад
            dph = np.sign(ph0) * rng.uniform(4, 16) if abs(ph0) > 25 else rng.uniform(-10, 10)
            dy = rng.uniform(14, 30) if abs(ph0) < 60 else rng.uniform(8, 20)
            if abs(ph0) > 60:
                dph = -np.sign(ph0) * rng.uniform(4, 12)
            pts = []
            for t in np.linspace(0, 1, 9):
                pts.append(h.hair_point(ph0 + dph * t, y0 + dy * t * (1 if abs(ph0) < 60 else 0.6)))
            pts = np.array(pts)
            W = head_part.world(pts)
            S = cam.proj(W)[:, :2]
            light_k = rng.uniform(0.0, 1.0)
            colr = mix(hl, (0.95, 0.8, 0.62), 0.32) if light_k > 0.45 else hl * 0.55
            rib = F.ribbon(S, 0.3 * s, 0.3 * s, 2.2 * s)
            c.drawPath(F.poly(rib), paint(c, colr, 0.55 if light_k > 0.45 else 0.6))
        c.restore()

    def cloth_lines(self, c, fr, reg, paths, light):
        """Кромки лацканов, воротника и галстука — тонкими линиями."""
        p = self.p
        if p["dress"] == "suit" and "lapel" in paths:
            c.save()
            c.clipPath(paths["jacket"], doAntiAlias=True) if "jacket" in paths else None
            pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.4,
                            Color4f=col4(np.asarray(p["cloth"]["lapel"]) * light.key_col * 1.6, 0.55))
            c.drawPath(paths["lapel"], pt)
            c.restore()
        if "shirt" in paths:
            pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.1,
                            Color4f=col4(np.asarray(p["cloth"]["shirt"]) * light.key_col * 0.55, 0.45))
            c.drawPath(paths["shirt"], pt)
