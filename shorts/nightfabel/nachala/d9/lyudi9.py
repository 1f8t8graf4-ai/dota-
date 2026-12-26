"""Общее для плоских людей в сценах: рука по суставам позы, подбородок, свет кабинета, моргание, рот на слогах."""
from osnova import *
from lyudi7 import Poza, kto, pre
from lepka import headH
from tolpa import own, seated
from ploskiy import Chel, Kucha, Ochki, U, cam, shchepot, un

FPS_ = FPS
kadr = lambda t: math.floor(t * FPS_ + 1e-4) / FPS_  # человек рисуется один раз на кадр
gorb = lambda t, a, b: sin(pi * cl((t - a) / (b - a))) if a < t < b else 0.0
morg = lambda t, *T: min([1.0] + [min(1.0, abs(t - x) / 0.085) for x in T])  # 1 — глаза открыты
ODIN = {}


def odin(k, f):
    if k not in ODIN:
        if len(ODIN) > 8:
            ODIN.clear()
        ODIN[k] = f()
    return ODIN[k]


def ruka(p, M, q_, sd, ps, dir_, palm, **k):
    """Рука рисунка по суставам позы: запястье, куда пальцы, куда тыльная сторона."""
    R = M[:3, :3] / np.linalg.norm(M[:3, 0])
    return dict(side=sd, W=(M @ np.r_[p.at("wrist." + q_), 1])[:3], ps=ps, fing=un(R @ np.asarray(dir_, "f8")), back=-un(R @ np.asarray(palm, "f8")), left=q_ == "L", **k)


def podborodok(p, M, dz=0.0):
    """Где у позы подбородок: сюда встаёт рисунок."""
    return (M @ headH(p) @ np.array([0, 0.055, -0.118 + dz, 1]))[:3]


def okna(teplo="ffcf9a", holod="6f7cff", niz="1a1030"):
    """Свет кабинета на рисунке: слева тёплая лампа, справа холодное окно, книзу темнее."""
    h = lambda s, a: skia.Color4f(int(s[:2], 16) / 255, int(s[2:4], 16) / 255, int(s[4:], 16) / 255, a).toColor()

    def f(c, m, nm="telo"):
        if nm == "vesh":
            return
        a = m.M.mapPoints([skia.Point(-24, -26), skia.Point(24, 10), skia.Point(0, 12), skia.Point(0, 70)])
        r = skia.Rect.MakeWH(W, H)
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([a[0], a[1]], [h(teplo, 0.14), h(teplo, 0.0), h(holod, 0.07 if nm == "ruka" else 0.10)], [0, 0.5, 1])))
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([a[2], a[3]], [h(niz, 0.0), h(niz, 0.12 if nm == "ruka" else 0.40)], [0, 1])))

    return f


KANT = ("#c9b8ff", -2.4, 1.6, 0.45)  # холодный край рукава от окна
LL = (-0.62, -0.42, 0.66)  # свет на кистях и рукавах


def mezhdu(A, B, k):
    """Между двумя положениями вещи: место по прямой, поворот по кратчайшей дуге."""
    from scipy.spatial.transform import Rotation, Slerp

    if k <= 0 or k >= 1:
        return A if k <= 0 else B
    R = np.eye(4)
    Z = np.diag([1.0, -1.0, 1.0])  # оси очков — левая тройка: для поворота переворачиваем среднюю
    n = lambda M_: M_[:3, :3] / np.linalg.norm(M_[:3, :3], axis=0) @ Z
    R[:3, :3] = Slerp([0, 1], Rotation.from_matrix([n(A), n(B)]))(k).as_matrix() @ Z
    R[:3, 3] = A[:3, 3] * (1 - k) + B[:3, 3] * k
    return R


def rech(t, S, w=0.075):
    """Рот на слогах: (середина слога, насколько открыт)."""
    return max([0.0] + [a * max(0.0, 1 - ((t - c - 0.05) / (w * 1.35)) ** 2) for c, a in S])


def slogi(*K):
    """Слоги для rech: (слова по at, сколько слогов, сколько длится)."""
    out = []
    for a, n, d in K:
        for i in range(n):
            out.append((a + d * (i + 0.5) / n, (0.75, 0.45, 0.85, 0.35, 0.6)[(i * 3 + n) % 5]))
    return out
