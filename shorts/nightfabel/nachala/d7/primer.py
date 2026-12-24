"""Пример новой сцены: на стол падает золотая монета. Кадры: pusk.sh лист primer 0.3,0.55,0.9,1.6 list.jpg 0.4 4"""
from osnova import *
import t01

HIT = 0.55  # в настоящей сцене — от слова: at("деньги")
GOLD = mat2("ffd45c", "e39a1c", "70402a", "2a1418", "fff2b4", "b87a58", tex=1, hiw=0.9)  # свет, середина, тень, линия, блик, отсвет
_D = {}


def face(c):
    """Рисунок лицевой стороны, сантиметры: круг 6 × 6."""
    c.drawRect(skia.Rect.MakeWH(6, 6), pt("f2b437"))
    c.drawCircle(3, 3, 2.5, pt("c8861f", 1, 0.12))
    lab(c, "100", 3, 3, 1.9, BLACK(), pt("8a5416"))


def init():
    if _D:
        return _D
    tx = Tex(1024, 1024)
    tx.add("face", 6, 6, face, 130)  # имя, ширина, высота, рисунок, точек на сантиметр
    g = Geo()
    g.lathe([(0, 0), (0.98, 0), (1.0, 0.03), (1.0, 0.17), (0.97, 0.20), (0.90, 0.20), (0.88, 0.18)], GOLD, None, 64)
    x, y, k, _, _ = tx.r["face"]
    a = np.arange(64) / 64 * 2 * pi
    g.face([(0.88 * cos(b), 0.88 * sin(b), 0.18) for b in a], GOLD, [(x + (3 + 2.9 * cos(b)) * k, y + (3 - 2.9 * sin(b)) * k) for b in a])
    _D["coin"] = g.done()
    gt, gp = t01.desktop()
    sky = grad([(0, "0a1238"), (0.5, "15245c"), (1, "24407e")])
    # L — откуда светит главный свет; fog — цвет дымки, где начинается и где кончается
    _D["pl"] = Place(tx.done(), gt, gp, sky, (180.0, 90.0, 0.02), L=(-0.52, 0.40, 0.75), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.12)
    return _D


def s1(t):
    D, X = init(), Heap()
    X.light((-3.0, 2.0, 5.0), "ffd49a", 16.0, 0.6)
    w = in_(t, HIT - 0.45, HIT, 2.0)  # падение с разгоном
    n = max(0.0, t - HIT)
    tilt = 26 * exp(-n * 4.5) * cos(n * 24) if n else 70 * (1 - w)
    X.add(D["coin"], T_(0, 0, 4.0 * (1 - w) + abs(math.sin(math.radians(tilt))) * 0.9) @ R_("x", tilt) @ R_("z", 40 * (1 - w)))
    if 0 < n < 0.5:  # пыль кольцом
        q = rnd(3)
        for i in range(60):
            a, k = 2 * pi * i / 60, q.uniform(0.7, 1.3)
            X.ball(DST, ((1.0 + 2.2 * n * k) * cos(a), (1.0 + 2.2 * n * k) * sin(a), 0.04 + 0.4 * n * k), 0.07 * k * (1 - 2 * n))
    E, A, f, ro = cam(t, [(0.0, (0.3, -5.4, 2.6), (0, 0, 0.9), 38, 3), (HIT, (0.2, -4.6, 2.2), (0, 0, 0.35), 38, 1), (2.0, (0.0, -3.6, 2.4), (0, 0, 0.15), 38, -1)])
    sh = shake(t, [(HIT, 0.10, 5.0)])
    return D["pl"], X, (E + sh * 0.4, A + sh, f, ro), ((0, 0, 0.5), 5.0), None


SHOTS = [(s1, 0.0, None)]
TITLES = []
DUR = 2.0
