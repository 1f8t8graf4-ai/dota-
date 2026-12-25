"""Шеф и Миша для 2D-способа ChatGPT от 21.12 («Миша в клубе», zavtra/misha).

Его файлы не меняются: здесь только надстройки и новые герои.
- Head2: лысина «подковой» (поле crown — верхний край волос по углу вокруг головы),
  второй подбородок (dchin) — валик на шее под челюстью.
- Actor2: пиджак без галстука с открытым воротом (notie, vopen), пряди назад у подковы,
  постоянные морщины на лбу и мешки под глазами, блеск лысины, полоски на галстуке, платок в кармане.
"""

import os, sys
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
GPT = os.path.normpath(os.path.join(HERE, "../../../zavtra/misha"))
sys.path.insert(0, GPT)
os.environ.setdefault("RIG_CACHE", os.environ.get("TMPDIR", "/tmp"))

from rig import gauss, smooth, Mesh, lathe, superellipse, col4, mix, unit  # noqa: E402
from head import Head, interp  # noqa: E402
from actor import Actor, NECK_TOP, BODY_NECK  # noqa: E402
from rig import rot  # noqa: E402
import arms as A  # noqa: E402
from paint import paint  # noqa: E402
import face as F  # noqa: E402
import people  # noqa: E402


class Head2(Head):
    def hairline(self, phi):
        yh = super().hairline(phi)
        sw = self.p.get("sweep")
        if sw:
            # чёлка набок: по одну сторону от пробора волосы спускаются на лоб косой прядью
            yh = yh + sw["drop"] * gauss(np.asarray(phi, float) - sw["c"], sw["w"])
        return yh

    def crown(self, phi):
        return interp(np.abs(phi), self.p["crown"])

    def hair_thick(self, phi, y, t):
        h = super().hair_thick(phi, y, t)
        if self.p.get("crown"):
            h = h * np.clip((y - self.crown(phi)) / 6, 0, 1)
        sw = self.p.get("sweep")
        if sw:
            h = h + sw.get("vol", 5) * gauss(np.asarray(phi, float) - sw["c"] * 0.6, sw["w"] * 1.3) * gauss(y + 62, 22)
        return h

    def helmet(self, e={}):
        if not self.p.get("hair"):
            return None
        sk = self.skull({}, R=110, T=150)
        V, N = sk.V, sk.N
        t = np.linspace(0, 2 * np.pi, V.shape[1], endpoint=False)[None, :] * np.ones(V.shape[:2])
        phi = np.degrees(np.arctan2(V[..., 0], V[..., 2]))
        h = self.hair_thick(phi, V[..., 1], t)
        yh = self.hairline(phi)
        inside = np.clip((yh - V[..., 1]) / 3 + 0.5, 0, 1)
        if self.p.get("crown"):
            inside = inside * np.clip((V[..., 1] - self.crown(phi)) / 3 + 0.5, 0, 1)
        off = (h + 0.9) * inside - 4 * (1 - inside)
        Vh = V + N * off[..., None]
        keep_rows = V[..., 1].min(1) < 75
        return Mesh(Vh[keep_rows], "hair")

    def neck(self, e={}):
        p = self.p
        r = p.get("neck", (44, 38, 42))
        dc = p.get("dchin", 0.0)
        ys = np.linspace(40, 240, 44)

        def sec(y, t):
            x, z = superellipse(r[0], r[1], r[2], 2.2, t)
            z = z - 2 - 0.05 * (y - 40)
            front = np.cos(t) > 0
            z = z + p.get("adam", 0) * gauss(y - 150, 10) * gauss(x, 10) * front
            # второй подбородок: мягкий валик сразу под челюстью, шире к бокам
            z = z + dc * gauss(y - 126, 13) * gauss(x, 44) * front
            x = x * (1 + 0.006 * dc * gauss(y - 124, 18))
            return x, z

        return Mesh(lathe(ys, sec, 72), "neck")


class Actor2(Actor):
    def __init__(self, p, look):
        super().__init__(p, look)
        self.head = Head2(p)

    # --- голова в мире (как в Actor.parts) ---
    def head_xform(self, st):
        body_pos = np.asarray(st.get("pos", (0, 0, 0)), float)
        bR = rot(st.get("body_yaw", 0), st.get("body_pitch", 0), st.get("body_roll", 0))
        Rh = rot(st.get("yaw", 0), st.get("pitch", 0), st.get("roll", 0))
        drop = np.array([0, self.p.get("neck_drop", 0), 0.0])
        R = bR @ Rh
        t = body_pos + bR @ (BODY_NECK + drop - Rh @ NECK_TOP)
        return R, t, bR, body_pos

    def long_hair(self, st):
        """Прямые волосы ниже ушей: занавесь по бокам и сзади (спереди открыта)."""
        lh = self.p.get("long_hair")
        if not lh:
            return []
        R, t, bR, body_pos = self.head_xform(st)
        h = self.head
        ys = np.linspace(lh.get("y0", -30), lh["y1"], 46)
        o = lh.get("open", 70)
        ph = np.radians(np.linspace(o, 360 - o, 64))
        rows = []
        for y in ys:
            yc = min(y, lh.get("yc", 62))
            a, f, b, n = float(h.A(yc)), float(h.F(yc)), float(h.B(yc)), float(h.Nq(yc))
            x, z = superellipse(a, f, b, n, ph)
            r = np.hypot(x, z)
            k = 1 + (lh.get("th", 7) + lh.get("flare", 10) * smooth(y, 40, lh["y1"])) / np.maximum(r, 1)
            rows.append(np.stack([x * k, np.full_like(x, y), z * k], -1))
        V = np.stack(rows)
        Vw = V @ R.T + t
        m = Mesh(Vw, "hairlong", closed=False)
        cen = t + R @ np.array([0, 60.0, -20])
        if np.mean(np.sum(m.N * (Vw - cen), -1) > 0) < 0.5:
            m.N = -m.N
        self._curtain = (Vw, ys)
        return [dict(mesh=m, name="hairlong", layer="hairlong", alb=self.p["hair_col"])]

    def hood(self, st):
        """Меховой капюшон парки: валик за шеей на плечах."""
        hd = self.p.get("hood")
        if not hd:
            return []
        bR = rot(st.get("body_yaw", 0), st.get("body_pitch", 0), st.get("body_roll", 0))
        pos = np.asarray(st.get("pos", (0, 0, 0)), float)
        a = np.radians(np.linspace(hd.get("open", 58), 360 - hd.get("open", 58), 40))
        P = np.stack([hd["rx"] * np.sin(a), np.full_like(a, hd["y"]) - hd.get("rise", 26) * np.cos(a) ** 2,
                      hd["rz"] * np.cos(a) + hd.get("z", -30)], -1)
        Pw = P @ bR.T + pos
        m = A.tube(Pw, hd["r"], hd["r"] * 0.85, up=bR @ np.array([0, -1.0, 0]), caps=(True, True), name="hood")
        return [dict(mesh=m, name="hood", layer="fur", alb=hd["col"])]

    # --- одежда ---
    def wardrobe(self, fr, ids):
        p = self.p
        L = fr.L
        x, y, z = L[..., 0], L[..., 1], L[..., 2]
        torso = fr.id == ids["torso"]
        neck = fr.id == ids["neck"]
        if p.get("parka"):
            # парка застёгнута, стойка воротника закрывает низ шеи
            collar = neck & (y > p.get("collar_y", 140))
            zipl = torso & (z > 0) & (np.abs(x) < 2.2)
            return {"jacket": (torso & ~zipl) | collar, "shirt": zipl, "skin_body": np.zeros_like(torso)}
        reg = super().wardrobe(fr, ids)
        if not p.get("notie"):
            return reg
        shirt = reg.get("shirt", np.zeros(x.shape, bool))
        if "tie" in reg:
            shirt = shirt | reg.pop("tie")
        v = p.get("vopen", 30) * np.clip(1 - (y + 40) / 125, 0, 1)
        open_ = shirt & torso & (z > 0) & (np.abs(x) < v)
        # ворот рубашки на шее спереди расстёгнут
        nz = np.clip(z / 40, -1, 1)
        cfront = shirt & neck & (nz > 0.15) & (np.abs(x) < 42)
        reg["shirt"] = shirt & ~open_ & ~cfront
        reg["skin_body"] = reg.get("skin_body", np.zeros_like(open_)) | open_ | cfront
        return reg

    # --- пряди: у подковы зачёсаны назад ---
    def strands(self, c, fr, hair_path, head_part, cam, light):
        sw = self.p.get("sweep")
        if not self.p.get("crown"):
            super().strands(c, fr, hair_path, head_part, cam, light)
            if sw and sw.get("strokes", 0):
                self.sweep_strands(c, hair_path, head_part, cam, light, sw)
            return
        h = self.head
        rng = np.random.default_rng(self.p.get("seed", 3))
        c.save()
        c.clipPath(hair_path, doAntiAlias=True)
        hl = np.asarray(self.p["hair_col"]) * light.key_col
        s = cam.scale_at(head_part.t) if hasattr(cam, "scale_at") else cam.s
        for k in range(self.look.get("strands", 70)):
            side = 1 if k % 2 else -1
            ph0 = rng.uniform(58, 160)
            yt = float(h.crown(ph0))
            yb = float(h.hairline(ph0))
            if yb - yt < 10:
                continue
            y0 = rng.uniform(yt + 3, yb - 3)
            dph = rng.uniform(18, 34)
            pts = np.array([h.hair_point(side * (ph0 + dph * u), y0 + 5 * u) for u in np.linspace(0, 1, 9)])
            S = cam.proj(head_part.world(pts))[:, :2]
            lk = rng.uniform(0, 1)
            colr = mix(hl, (1, 1, 1), 0.45) if lk > 0.5 else hl * 0.62
            rib = F.ribbon(S, 0.3 * s, 0.3 * s, 2.0 * s)
            c.drawPath(F.poly(rib), paint(c, colr, 0.5 if lk > 0.5 else 0.55))
        c.restore()

    def sweep_strands(self, c, hair_path, head_part, cam, light, sw):
        """Чёлка набок: от пробора через лоб косыми прядями."""
        h = self.head
        rng = np.random.default_rng(self.p.get("seed", 3) + 3)
        c.save()
        c.clipPath(hair_path, doAntiAlias=True)
        hl = np.asarray(self.p["hair_col"]) * light.key_col
        s = cam.scale_at(head_part.t) if hasattr(cam, "scale_at") else cam.s
        part = sw.get("part", -sw["c"] * 1.5)
        for k in range(sw["strokes"]):
            u0 = rng.uniform(0, 1)
            a0 = part + rng.uniform(-6, 6)
            y0 = -104 + 26 * u0
            a1 = sw["c"] - 22 + 36 * u0 + rng.uniform(-5, 5)
            y1 = float(h.hairline(a1)) - rng.uniform(1, 5)
            pts = []
            for u in np.linspace(0, 1, 11):
                a = a0 + (a1 - a0) * u
                y = y0 + (y1 - y0) * (u ** 1.6)
                pts.append(h.hair_point(a, y))
            S = cam.proj(head_part.world(np.array(pts)))[:, :2]
            lk = rng.uniform(0, 1)
            colr = mix(hl, (1, 0.97, 0.88), 0.45) if lk > 0.5 else hl * 0.6
            c.drawPath(F.poly(F.ribbon(S, 0.4 * s, 0.3 * s, 2.2 * s)), paint(c, colr, 0.55))
        c.restore()

    def render(self, c, cam, st, light, box, ss=2.0, shadow_res=1400, extra=(), decor=None):
        p, look = self.p, self.look
        e = F.expr(**st.get("expr", {}))
        extra = list(extra) + self.long_hair(st) + self.hood(st)

        def deco(c, fr, ids, paths):
            head_part = fr.parts[ids["skull"]]
            M = F.Mapper(self.head, head_part, cam, e)
            pal = F.face_pal(p["skin"], look, light)
            s = M.scale()
            Lx, Ly, Lz = fr.L[..., 0], fr.L[..., 1], fr.L[..., 2]
            on_skull = fr.id == ids["skull"]
            if "skin" in paths:
                c.save()
                c.clipPath(paths["skin"], doAntiAlias=True)
                # морщины на лбу — всегда, у шефа возраст
                wr = look.get("wr", 0)
                if wr > 0:
                    lift = max(e["brow_l"], e["brow_r"], 0) * 4
                    for i in range(3):
                        yy = -44 - i * 8 - lift
                        ln = F.bez([(-40 + 4 * i, yy + 2), (-16, yy - 1.5, 16, yy - 1.5, 40 - 4 * i, yy + 2)], 14)
                        F.strokep(c, M(ln), pal["crease"], 1.0 * s, wr * (0.42 - 0.08 * i))
                # мешки под глазами: второй полукруг и мягкая тень
                bg = look.get("bags", 0)
                if bg > 0:
                    for side in (-1, 1):
                        up, lo, _, _ = F.eye_shapes(e, side, look)
                        off = np.array([side * look.get("ex", 31), look.get("ey", 0)])
                        b1 = lo * [0.95, 1.0] + [0, 5.0] + off
                        b2 = lo * [0.85, 1.0] + [0, 10.5] + off
                        area = np.concatenate([M(b1[2:-2]), M(b2[2:-2][::-1])])
                        pt = paint(c, pal["crease"], 0.16 * bg)
                        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.6 * s))
                        c.drawPath(F.poly(area), pt)
                        F.strokep(c, M(b2[3:-3]), pal["crease"], 0.9 * s, 0.4 * bg)
                # блеск лысины на стороне света
                sh = look.get("shine", 0)
                if sh > 0:
                    Hh = unit(np.asarray(light.key, float)[None, None, :] + fr.V)
                    nh = np.einsum("hwk,hwk->hw", fr.N, Hh)
                    top = on_skull & (Ly < -40) & ~(fr.id == ids.get("hair", -9))
                    for lv, al in ((0.955, 0.28), (0.985, 0.4)):
                        m_ = top & (nh > lv)
                        if m_.sum() > 30:
                            pt = paint(c, (1, 0.97, 0.92), sh * al)
                            pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4 * fr.ss))
                            pt.setBlendMode(skia.BlendMode.kScreen)
                            c.drawPath(fr.path(m_, 3.0), pt)
                c.restore()
            # ресницы: верхнее веко толще к наружному углу, короткий хвостик
            if look.get("lashes", 0) > 0 and "skin" in paths:
                c.save()
                c.clipPath(paths["skin"], doAntiAlias=True)
                for side in (-1, 1):
                    up, lo, uh, _ = F.eye_shapes(e, side, look)
                    if uh < 0.8:
                        continue
                    off = np.array([side * look.get("ex", 31), look.get("ey", 0)])
                    U = M(up + off)
                    k = look["lashes"]
                    c.drawPath(F.poly(F.ribbon(U, 0.6 * s, 3.4 * k * s, 2.0 * k * s)), paint(c, pal["lash"], 0.95))
                    tip = up[-1] + off
                    wing = np.array([tip, tip + [side * 5.5 * k, -3.2 * k]])
                    c.drawPath(F.poly(F.ribbon(M(wing), 2.6 * k * s, 0.4 * s)), paint(c, pal["lash"], 0.95))
                c.restore()
            # пряди по длинным волосам
            if "hairlong" in paths and getattr(self, "_curtain", None) is not None:
                Vw, ys = self._curtain
                rng = np.random.default_rng(p.get("seed", 3) + 9)
                c.save()
                c.clipPath(paths["hairlong"], doAntiAlias=True)
                hl = np.asarray(p["hair_col"]) * light.key_col
                ncol = Vw.shape[1]
                for kk in range(70):
                    j = rng.integers(1, ncol - 1)
                    r0 = rng.integers(0, len(ys) // 3)
                    r1 = rng.integers(len(ys) // 2, len(ys))
                    S = cam.proj(Vw[r0:r1, j])[:, :2]
                    if len(S) < 3:
                        continue
                    lk = rng.uniform(0, 1)
                    colr = mix(hl, (0.85, 0.8, 0.9), 0.35) if lk > 0.55 else hl * 0.55
                    c.drawPath(F.poly(F.ribbon(S, 0.4 * s, 0.3 * s, 1.6 * s)), paint(c, colr, 0.5))
                c.restore()
            # мех капюшона: рваный край короткими штрихами
            if "fur" in paths:
                b = paths["fur"]
                c.save()
                c.clipPath(b, doAntiAlias=True)
                rng = np.random.default_rng(5)
                bb = b.getBounds()
                fc = np.asarray(p["hood"]["col"]) * light.key_col
                for kk in range(260):
                    x0 = rng.uniform(bb.left(), bb.right())
                    y0 = rng.uniform(bb.top(), bb.bottom())
                    ang = rng.uniform(-0.6, 0.6) - np.pi / 2
                    L_ = rng.uniform(5, 13) * s
                    pts = np.array([[x0, y0], [x0 + np.cos(ang) * L_ * 0.5, y0 + np.sin(ang) * L_ * 0.5 + 1],
                                    [x0 + np.cos(ang) * L_, y0 + np.sin(ang) * L_]])
                    colr = mix(fc, (1, 0.96, 0.9), 0.4) if kk % 3 else fc * 0.6
                    F.strokep(c, pts, colr, 1.1 * s, 0.6)
                c.restore()
            # полоски на галстуке
            if look.get("stripes") and "tie" in paths:
                b = paths["tie"].getBounds()
                c.save()
                c.clipPath(paths["tie"], doAntiAlias=True)
                gap = 15 * s
                pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.0 * s,
                                Color4f=col4(np.array((0.9, 0.68, 0.32)) * light.key_col, 0.85))
                hgt = b.height() + b.width()
                for k in range(-2, int(hgt / gap) + 3):
                    y0 = b.top() + k * gap
                    c.drawLine(b.left() - 5, y0, b.right() + 5, y0 + 0.75 * (b.width() + 10), pt)
                c.restore()
            # платок в нагрудном кармане и латунный значок
            if look.get("pocket") and "jacket" in paths:
                torso = fr.id == ids["torso"]
                px, py = look.get("pocket_xy", (104, 150))
                welt = torso & (Lz > 0) & (np.abs(Lx - px) < 30) & (np.abs(Ly - py) < 2.6)
                sq = torso & (Lz > 0) & (Ly < py) & (Ly > py - 30) & (np.abs(Lx - px - 2) < (Ly - (py - 30)) * 0.9) \
                    & (np.abs(Lx - px) < 26)
                if sq.sum() > 10:
                    c.drawPath(fr.path(sq, 0.7), paint(c, np.array((0.97, 0.97, 0.95)) * light.key_col))
                if welt.sum() > 5:
                    c.drawPath(fr.path(welt, 0.6), paint(c, np.asarray(p["cloth"]["jacket"]) * 0.55, 0.9))
                pin = torso & (Lz > 0) & ((Lx + px - 6) ** 2 + (Ly - 92) ** 2 < 36)
                if pin.sum() > 4:
                    c.drawPath(fr.path(pin, 0.6), paint(c, np.array((0.95, 0.75, 0.36)) * light.key_col))
            if decor is not None:
                decor(c, fr, ids, paths)

        return super().render(c, cam, st, light, box, ss=ss, shadow_res=shadow_res, extra=extra, decor=deco)


# ---------------- герои ----------------

SHEF = dict(
    name="Шеф",
    # тяжёлое лицо: щёки и брыли шире лба, мягкий подбородок
    a=[(-118, 0), (-113, 30), (-102, 50), (-84, 64), (-55, 74), (-25, 77), (0, 79), (20, 84), (45, 89),
       (68, 90), (86, 86), (98, 78), (107, 66), (113, 50), (117, 28), (118, 0)],
    f=[(-118, 0), (-113, 40), (-102, 64), (-84, 82), (-58, 91), (-32, 93), (-12, 89), (10, 88), (40, 94),
       (66, 96), (88, 94), (102, 89), (110, 79), (115, 62), (118, 14)],
    b=[(-118, 0), (-113, 48), (-102, 74), (-84, 92), (-55, 102), (-25, 106), (5, 101), (35, 86), (65, 64),
       (95, 50), (118, 36)],
    n=[(-118, 2.0), (-95, 2.0), (-45, 2.3), (20, 2.45), (80, 2.5), (118, 2.2)],
    nose=[(-26, 0, 13), (-14, 6, 12), (4, 12, 12), (22, 21, 14), (32, 28, 16), (39, 24, 19), (44, 8, 23), (48, 0, 23)],
    brow=5, socket=6, cheekbone=2, hollow=0, chin=4, ulip=4, llip=5, alae=9,
    hair=True,
    # подкова: верхний край волос по углу вокруг головы (спереди волос нет)
    crown=[(0, 400), (52, 400), (60, -24), (74, -50), (90, -60), (120, -72), (150, -80), (180, -82)],
    hairline=[(0, -40), (52, -40), (60, -14), (74, 2), (84, -12), (96, -18), (106, 8), (122, 34), (150, 52), (180, 58)],
    hair_side=[(0, 5), (60, 5.5), (90, 5), (120, 6), (180, 6.5)], hair_top=0, tousle=0.6, fringe=0,
    ear=(7, 33, 19), neck=(64, 58, 54), adam=0, neck_drop=30, dchin=12,
    skin=(0.94, 0.68, 0.56), hair_col=(0.6, 0.6, 0.62), seed=4,
    ta=[(-60, 62), (-44, 82), (-30, 128), (-16, 176), (0, 210), (12, 222), (30, 230), (60, 232), (120, 232),
        (200, 236), (300, 242), (420, 244)],
    tf=[(-60, 36), (-40, 42), (-20, 54), (0, 64), (30, 78), (70, 94), (150, 108), (300, 124), (420, 126)],
    tb=[(-60, 40), (-40, 48), (-20, 64), (0, 76), (40, 90), (150, 90), (300, 88), (420, 88)],
    tn=[(-60, 2.0), (0, 2.3), (60, 2.5), (420, 2.4)],
    dress="suit", open_collar=False, knot_y=4, knot_top=-14, vneck=56, lapel=72,
    cloth=dict(jacket=(0.15, 0.19, 0.27), lapel=(0.17, 0.21, 0.3), shirt=(0.94, 0.94, 0.95), tie=(0.5, 0.1, 0.15)),
    tint=dict(skin=(1, 0.86, 0.84), hair=(1, 1, 1), jacket=(0.92, 0.96, 1.08), lapel=(0.92, 0.96, 1.08),
              shirt=(0.88, 0.92, 1.0), tie=(1, 1, 1)),
)

SHEF_LOOK = dict(lid=6.7, lower=5.4, iris=6.9, ew=1.05, iris_col=(0.33, 0.24, 0.17), brow_th=5.4, brow_y=-20,
                 brow_arch=1.2, brow_col=(0.42, 0.4, 0.4), mouth_w=25, ulip=3.0, llip=4.2, stubble=0.0, age=1.0,
                 folds=0.55, crows=0.55, nose_w=15.5, strands=80, wr=0.85, bags=0.9, shine=0.55, stripes=True,
                 pocket=True)

# Миша: модель ChatGPT, белый костюм и тёмная рубашка без галстука, щетина, тяжёлые веки
MISHA2 = dict(people.MISHA)
MISHA2.update(
    name="Миша",
    dress="suit", notie=True, vopen=30, open_collar=True, knot_y=4, knot_top=-14, vneck=60, lapel=70,
    cloth=dict(jacket=(0.92, 0.91, 0.87), lapel=(0.95, 0.94, 0.9), shirt=(0.15, 0.15, 0.18), tie=(0.15, 0.15, 0.18)),
    tint=dict(skin=(1, 0.86, 0.84), jacket=(1.04, 1.06, 0.98), lapel=(1.04, 1.06, 0.98), shirt=(0.9, 0.95, 1.1), tie=(1, 1, 1)),
    dchin=8,
)
MISHA2_LOOK = dict(people.MISHA_LOOK)
MISHA2_LOOK.update(lid=6.0, lower=5.0, stubble=0.26, scalp=0.0, brow_th=4.8, brow_col=(0.2, 0.15, 0.13), crows=0.45)

# Вадим: светлые волосы с чёлкой набок, мягкое круглое лицо, синий костюм, голубая рубашка, красный галстук
VADIM = dict(
    name="Вадим",
    a=[(-118, 0), (-113, 32), (-102, 52), (-84, 66), (-55, 74), (-25, 75), (0, 75), (20, 78), (45, 78),
       (68, 73), (86, 64), (98, 54), (107, 42), (113, 30), (117, 16), (118, 0)],
    f=[(-118, 0), (-113, 38), (-102, 60), (-84, 78), (-58, 89), (-32, 94), (-12, 90), (10, 88), (40, 91),
       (66, 92), (88, 91), (102, 86), (110, 76), (115, 56), (118, 10)],
    b=[(-118, 0), (-113, 46), (-102, 72), (-84, 90), (-55, 101), (-25, 104), (5, 98), (35, 82), (65, 58),
       (95, 42), (118, 28)],
    n=[(-118, 2.0), (-95, 2.1), (-45, 2.4), (20, 2.3), (80, 2.2), (118, 2.1)],
    nose=[(-26, 0, 12), (-14, 5, 11), (4, 10, 11), (22, 18, 12), (32, 24, 13), (39, 20, 16), (44, 6, 19), (48, 0, 19)],
    brow=4, socket=5, cheekbone=3, hollow=1, chin=5, ulip=4.5, llip=5.5, alae=7,
    hair=True,
    hairline=[(0, -70), (18, -69), (32, -62), (45, -55), (58, -46), (66, -36), (69, 4), (76, 4), (79, -24),
              (104, -24), (110, -6), (118, 30), (140, 56), (180, 64)],
    hair_side=[(0, 9), (40, 8), (70, 4), (80, 3), (104, 3), (115, 5), (180, 7)],
    hair_top=14, tousle=1.2, fringe=3, tuft=1.0,
    sweep=dict(c=-26, w=24, drop=30, vol=9, strokes=46, part=40),
    ear=(6, 30, 17), neck=(50, 44, 44), adam=3, neck_drop=20,
    skin=(0.96, 0.75, 0.63), hair_col=(0.8, 0.63, 0.36), seed=6,
    ta=people.MAX["ta"], tf=people.MAX["tf"], tb=people.MAX["tb"], tn=people.MAX["tn"],
    dress="suit", open_collar=False, knot_y=4, knot_top=-14, vneck=56, lapel=70,
    cloth=dict(jacket=(0.2, 0.32, 0.55), lapel=(0.23, 0.36, 0.6), shirt=(0.74, 0.83, 0.94), tie=(0.72, 0.12, 0.14)),
    tint=people.MAX["tint"],
)
VADIM_LOOK = dict(lid=8.0, lower=5.0, iris=7.4, ew=1.05, iris_col=(0.32, 0.42, 0.55), brow_th=5.0, brow_y=-19,
                  brow_arch=1.8, brow_col=(0.55, 0.42, 0.26), mouth_w=23, stubble=0.0, age=0.3, folds=0.05,
                  strands=50, nose_w=12.5, ulip=3.6, llip=4.8)

# Лёша: мальчик лет восьми, лысый после химии, худой, бледный, больничная пижама
LESHA = dict(
    name="Лёша",
    a=[(-118, 0), (-113, 34), (-102, 55), (-84, 68), (-55, 77), (-25, 79), (0, 78), (20, 78), (45, 76),
       (68, 70), (86, 62), (98, 53), (107, 42), (113, 30), (117, 16), (118, 0)],
    f=[(-118, 0), (-113, 40), (-102, 64), (-84, 82), (-58, 90), (-32, 92), (-12, 88), (10, 85), (40, 86),
       (66, 84), (88, 80), (102, 74), (110, 64), (115, 48), (118, 10)],
    b=[(-118, 0), (-113, 50), (-102, 76), (-84, 94), (-55, 104), (-25, 106), (5, 100), (35, 85), (65, 62),
       (95, 46), (118, 32)],
    n=[(-118, 2.0), (-95, 2.0), (-45, 2.2), (20, 2.2), (80, 2.1), (118, 2.0)],
    nose=[(-26, 0, 11), (-14, 3, 10), (4, 7, 10), (22, 13, 11), (32, 18, 12), (39, 15, 14), (44, 5, 16), (48, 0, 16)],
    brow=2, socket=4, cheekbone=2, hollow=2, chin=3, ulip=3.5, llip=4.5, alae=5,
    hair=False,
    hairline=[(0, -40), (40, -38), (70, -30), (82, -24), (100, -22), (108, 20), (140, 46), (180, 56)],
    ear=(7, 31, 18), neck=(39, 34, 36), adam=0, neck_drop=12,
    skin=(0.95, 0.82, 0.75), hair_col=(0.5, 0.4, 0.32), seed=12,
    ta=[(-60, 36), (-46, 48), (-34, 84), (-22, 118), (-10, 138), (0, 146), (14, 150), (30, 152), (60, 150),
        (120, 146), (200, 140), (300, 134), (420, 130)],
    tf=[(-60, 24), (-40, 28), (-20, 36), (0, 44), (30, 54), (70, 62), (150, 66), (300, 66), (420, 64)],
    tb=[(-60, 28), (-40, 32), (-20, 44), (0, 52), (40, 60), (150, 58), (300, 56), (420, 56)],
    tn=[(-60, 2.0), (0, 2.3), (60, 2.4), (420, 2.3)],
    dress="shirt", vneck=16,
    cloth=dict(shirt=(0.62, 0.72, 0.82)),
    tint=dict(skin=(1, 0.86, 0.84), shirt=(0.92, 0.95, 1.05)),
)
LESHA_LOOK = dict(lid=8.8, lower=5.6, iris=8.2, ew=1.12, ey=4, iris_col=(0.36, 0.3, 0.24), brow_th=3.0, brow_y=-16,
                  brow_arch=2.5, brow_col=(0.62, 0.52, 0.44), mouth_w=20, stubble=0.0, age=0.0, folds=0.0,
                  crows=0.0, nose_w=10.5, ulip=3.2, llip=4.2, bags=0.35)

# Юля: девятнадцать, прямые чёрные волосы ниже плеч, оливковая парка с меховым капюшоном
YULIA = dict(
    name="Юля",
    a=[(-118, 0), (-113, 30), (-102, 49), (-84, 62), (-55, 70), (-25, 71), (0, 70), (20, 70), (45, 66),
       (68, 58), (86, 48), (98, 39), (107, 30), (113, 22), (117, 12), (118, 0)],
    f=[(-118, 0), (-113, 38), (-102, 60), (-84, 78), (-58, 88), (-32, 92), (-12, 88), (10, 86), (40, 88),
       (66, 86), (88, 83), (102, 77), (110, 66), (115, 48), (118, 10)],
    b=[(-118, 0), (-113, 46), (-102, 72), (-84, 90), (-55, 99), (-25, 102), (5, 96), (35, 80), (65, 58),
       (95, 44), (118, 30)],
    n=[(-118, 2.0), (-95, 2.0), (-45, 2.2), (20, 2.2), (80, 2.1), (118, 2.0)],
    nose=[(-26, 0, 11), (-14, 4, 10), (4, 9, 10), (22, 16, 10.5), (32, 22, 11.5), (39, 18, 13), (44, 5, 15), (48, 0, 15)],
    brow=3, socket=5, cheekbone=4, hollow=2, chin=4, ulip=5.0, llip=6.0, alae=5,
    hair=True,
    hairline=[(0, -76), (14, -74), (28, -68), (42, -58), (54, -44), (63, -26), (70, -4), (78, 8), (88, -6),
              (100, -12), (112, 10), (130, 40), (160, 56), (180, 60)],
    hair_side=[(0, 7), (40, 7), (70, 6), (90, 6), (120, 7), (180, 8)], hair_top=8, tousle=0.4, fringe=0,
    long_hair=dict(y0=-84, y1=235, open=74, th=13, flare=7, yc=60),
    ear=(6, 28, 16), neck=(40, 36, 38), adam=0, neck_drop=14,
    skin=(0.96, 0.78, 0.68), hair_col=(0.11, 0.09, 0.1), seed=9,
    ta=[(-60, 44), (-46, 58), (-34, 100), (-22, 140), (-10, 164), (0, 174), (14, 180), (30, 182), (60, 178),
        (120, 170), (200, 160), (300, 156), (420, 158)],
    tf=[(-60, 30), (-40, 34), (-20, 44), (0, 54), (30, 70), (70, 86), (150, 90), (300, 84), (420, 84)],
    tb=[(-60, 34), (-40, 40), (-20, 54), (0, 64), (40, 76), (150, 74), (300, 72), (420, 72)],
    tn=[(-60, 2.0), (0, 2.3), (60, 2.5), (420, 2.4)],
    dress="suit", parka=True, collar_y=136,
    hood=dict(rx=150, rz=118, y=-30, z=-40, r=42, open=62, rise=20, col=(0.6, 0.5, 0.38)),
    cloth=dict(jacket=(0.36, 0.38, 0.24), lapel=(0.36, 0.38, 0.24), shirt=(0.18, 0.18, 0.17), tie=(0.18, 0.18, 0.17)),
    tint=dict(skin=(1, 0.86, 0.84), hair=(1, 1, 1), jacket=(0.95, 1.0, 1.02), lapel=(0.95, 1.0, 1.02),
              shirt=(1, 1, 1), tie=(1, 1, 1)),
)
YULIA_LOOK = dict(lid=8.6, lower=5.2, iris=7.6, ew=1.08, iris_col=(0.3, 0.22, 0.16), brow_th=3.8, brow_y=-21,
                  brow_arch=3.6, brow_col=(0.12, 0.1, 0.1), mouth_w=21, stubble=0.0, age=0.1, folds=0.0, crows=0.0,
                  nose_w=11.5, ulip=4.4, llip=5.6, lashes=1.0, tilt=-1.6, lash=(0.08, 0.06, 0.08))

MAX = people.MAX
MAX_LOOK = people.MAX_LOOK
