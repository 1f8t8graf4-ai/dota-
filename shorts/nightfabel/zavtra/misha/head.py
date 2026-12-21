"""Голова на объёме: череп с лицом, волосы шапкой, уши, шея.

Форма задаётся сечениями по высоте y (вниз, глаза на y = 0, макушка −118, низ подбородка +118):
a — полуширина, f — глубина лица от оси ушей, b — глубина затылка, n — квадратность сечения.
По центру лица добавлены выпуклости: переносица и нос, губы, подбородок, надбровье, скулы.
Та же функция surf(x, y) даёт точку на лице для векторных черт, поэтому глаза и рот
лежат на той же поверхности, что и тень.
"""

import numpy as np
from math import pi
from rig import curve, gauss, smooth, lathe, superellipse, Mesh, spow


def interp(x, pts):
    xs, ys = zip(*pts)
    return np.interp(x, xs, ys)


class Head:
    def __init__(self, p):
        self.p = p
        self.A = curve(p["a"])
        self.F = curve(p["f"])
        self.B = curve(p["b"])
        self.Nq = curve(p["n"])
        self.noseN = curve([(y, n) for y, n, w in p["nose"]])
        self.noseW = curve([(y, w) for y, n, w in p["nose"]])

    # --- выпуклости лица (только спереди) ---
    def bumps(self, x, y, e):
        p = self.p
        ax = np.abs(x)
        z = self.noseN(y) * gauss(x, self.noseW(y))
        # крылья носа
        z = z + p.get("alae", 8) * gauss(ax - 14, 6) * gauss(y - 38, 5.5)
        # надбровье
        z = z + p.get("brow", 5) * gauss(y + 24, 9) * gauss(ax - 26, 26)
        # глазницы
        z = z - p.get("socket", 6) * gauss(ax - 31, 15) * gauss(y + 1, 10)
        # скулы
        z = z + p.get("cheekbone", 4) * gauss(ax - 46, 14) * gauss(y - 14, 12)
        # впалые щёки
        z = z - p.get("hollow", 3) * gauss(ax - 47, 12) * gauss(y - 50, 14)
        # губы и рот
        z = z + p.get("ulip", 5) * gauss(y - 59, 5) * gauss(x, 24)
        z = z + p.get("llip", 5.5) * gauss(y - 73, 4.5) * gauss(x, 21)
        z = z - 2.5 * gauss(y - 66, 2.2) * gauss(x, 26)
        z = z - 3.0 * gauss(ax - 26, 5) * gauss(y - 66, 6)
        z = z - 3.0 * gauss(y - 84, 4) * gauss(x, 22)
        # подбородок
        z = z + p.get("chin", 6) * gauss(y - 100, 8) * gauss(x, 26)
        # улыбка поднимает щёки
        sm = e.get("smile", 0)
        z = z + sm * 5 * gauss(ax - 34, 13) * gauss(y - 36, 11)
        return z

    def front(self, x, y, e={}):
        """Глубина лица в точке (x, y) анфаса."""
        a = np.maximum(self.A(y), 1e-3)
        f, n = self.F(y), self.Nq(y)
        u = np.clip(np.abs(x) / a, 0, 1)
        z = f * (1 - u ** n) ** (1 / n)
        return z + self.bumps(x, y, e) * smooth(z, 10, 40)

    def jaw(self, y, e):
        """Насколько сдвигается вниз точка лица при открытом рте."""
        return e.get("jaw", 0) * 16 * smooth(y, 64, 76) + e.get("jaw", 0) * 4 * smooth(y, 76, 110)

    def surf(self, x, y, e={}):
        """Точка на лице (в своих координатах головы) для черт в плоскости анфаса."""
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        z = self.front(x, y, e)
        return np.stack([x, y + self.jaw(y, e), z], -1)

    # --- сетки ---
    def skull(self, e={}, R=150, T=160):
        ys = np.concatenate([np.linspace(-118, -100, 14), np.linspace(-100, 108, R - 26), np.linspace(108, 118, 12)])

        def sec(y, t):
            x, z = superellipse(self.A(y), self.F(y), self.B(y), self.Nq(y), t)
            front = np.cos(t) > 0
            zb = self.bumps(x, np.full_like(x, y), e) * front * smooth(z, 10, 40)
            return x, z + zb

        V = lathe(ys, sec, T)
        V[..., 1] += self.jaw(V[..., 1], e)
        return Mesh(V, "skin")

    def hairline(self, phi):
        yh = interp(np.abs(phi), self.p["hairline"])
        tuft = self.p.get("tuft", 0)
        if tuft:
            front = np.clip(1 - np.abs(phi) / 70, 0, 1)
            yh = yh + tuft * front * (np.sin(np.radians(phi) * 23) + 0.6 * np.sin(np.radians(phi) * 41 + 1))
        return yh

    def hair_point(self, phi, y):
        """Точка на поверхности волос: угол вокруг головы (0 — спереди) и высота."""
        t = np.radians(phi)
        def P(tt, yy):
            x, z = superellipse(self.A(yy), self.F(yy), self.B(yy), self.Nq(yy), tt)
            return np.array([x, yy, z], float)
        p0 = P(t, y)
        dt = P(t + 0.01, y) - P(t - 0.01, y)
        dy = P(t, y + 0.5) - P(t, y - 0.5)
        n = np.cross(dt, dy)
        n = n / max(np.linalg.norm(n), 1e-9)
        h = self.hair_thick(np.array(phi, float), np.array(y, float), np.array(t, float))
        return p0 + n * (float(h) + 1.2)

    def hair_thick(self, phi, y, t):
        p = self.p
        base = interp(np.abs(phi), p["hair_side"])
        top = p.get("hair_top", 14) * smooth(-y, 40, 100)
        h = np.maximum(base, top)
        # неровная, взъерошенная макушка
        h = h + p.get("tousle", 3) * smooth(-y, 50, 100) * (
            np.sin(5 * t + 0.11 * y) * np.sin(0.07 * y + 1.3) + 0.5 * np.sin(9 * t - 0.05 * y)
        )
        # чёлка чуть вперёд и вверх
        h = h + p.get("fringe", 6) * gauss(phi, 30) * gauss(y + 72, 14)
        yh = self.hairline(phi)
        edge = np.clip((yh - y) / 7, 0, 1)
        return np.maximum(h, 0.8) * edge

    def helmet(self, e={}):
        if not self.p.get("hair"):
            return None
        sk = self.skull({}, R=110, T=150)
        V, N = sk.V, sk.N
        t = np.linspace(0, 2 * pi, V.shape[1], endpoint=False)[None, :] * np.ones(V.shape[:2])
        phi = np.degrees(np.arctan2(V[..., 0], V[..., 2]))
        h = self.hair_thick(phi, V[..., 1], t)
        # за линией роста волос шапка уходит под кожу: граница получается ровной
        yh = self.hairline(phi)
        inside = np.clip((yh - V[..., 1]) / 3 + 0.5, 0, 1)
        off = (h + 0.9) * inside - 4 * (1 - inside)
        Vh = V + N * off[..., None]
        keep_rows = V[..., 1].min(1) < 75
        return Mesh(Vh[keep_rows], "hair")

    def ear(self, side, e={}):
        p = self.p
        u = np.linspace(-pi / 2, pi / 2, 26)
        v = np.linspace(0, 2 * pi, 28, endpoint=False)
        U, Vv = np.meshgrid(u, v, indexing="ij")
        rx, ry, rz = p.get("ear", (6, 30, 17))
        X = rx * np.cos(U) * np.cos(Vv)
        Y = ry * np.sin(U)
        Z = rz * np.cos(U) * np.sin(Vv)
        # мочка уже, верх шире
        Z = Z * (1 - 0.25 * smooth(Y, 5, 30))
        P = np.stack([X, Y, Z], -1)
        a = np.radians(24) * side
        Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
        P = P @ Ry.T
        ay = 14
        P = P + np.array([side * (self.A(ay) + 4.5), ay, -8])
        m = Mesh(P, "ear")
        m.N = -m.N  # параметризация даёт нормали внутрь
        return m

    def neck(self, e={}):
        p = self.p
        r = p.get("neck", (44, 38, 42))
        ys = np.linspace(40, 240, 40)

        def sec(y, t):
            x, z = superellipse(r[0], r[1], r[2], 2.2, t)
            z = z - 2 - 0.05 * (y - 40)  # шея наклонена вперёд: вверху ближе к лицу, затылок нависает
            front = np.cos(t) > 0
            z = z + p.get("adam", 0) * gauss(y - 150, 10) * gauss(x, 10) * front
            return x, z

        return Mesh(lathe(ys, sec, 72), "neck")
