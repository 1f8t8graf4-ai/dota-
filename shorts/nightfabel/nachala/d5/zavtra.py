"""«Завтра», объём, заново: лицо Вадима, сумка, газ, зеркало, Москва 2012, башня, два кабинета. Голос — запись «b» с паузой после «на газ?»."""
import z1, z2, z3, z4, z5, z6
from lib import *

A2, A3, A4, A5 = 3.05, 6.41, 7.91, 9.56
PAUSE = A5 - z5.T4  # на столько сдвинут голос после паузы
A6, A7, A8 = z5.T5 + PAUSE, z5.T6 + PAUSE, z6.T7 + PAUSE
VO = [(0.0, 7.93, 0.0), (7.93, 20.0, PAUSE)]


def at(f, a):
    g = lambda t: f(t - a)
    if hasattr(f, "build"):
        g.build = f.build
    return g


SHOTS = [(z1.s1, 0.0, None), (at(z2.s2, A2), A2, None), (at(z3.s3, A3), A3, None), (at(z4.s4, A4), A4, None), (at(z5.msk, PAUSE), A5, None), (at(z5.bash, PAUSE), A6, ("рывок", 24, 60, 0.18)), (at(z6.mine6, PAUSE), A7, None), (at(z6.boss7, PAUSE), A8, None)]
CUT = [(A2, 1, 0.12, 0.13, 0.17), (A3, 0, -1, 0.10, 0.14), (A4, -1, 0.0, 0.10, 0.15), (A5, 0, 1, 0.08, 0.12)]  # смаз: когда, куда, сколько до и после
_w = lambda s, d: [([(w, a + d) for w, a in ws], e + d) for ws, e in s]
q = lambda w: z5.Q[w] + PAUSE
TITLES = (
    z1.TITLES
    + _w(z2.TITLES, A2)
    + _w(z3.TITLES, A3)
    + _w(z4.TITLES, A4)
    + [
        ([("Москва,", q("москва")), ("|две", q("две")), ("тысячи", q("тысячи"))], q("двенадцатый") - 0.03),
        ([("двенадцатый.", q("двенадцатый"))], q("тебе") - 0.12),
        ([("Тебе", q("тебе")), ("двадцать", q("двадцать")), ("|девять.", q("девять"))], q("в") - 0.08),
        ([("В", q("в")), ("банке", q("банке")), ("ты", q("ты2")), ("|зарабатываешь", q("зарабатываешь"))], q("полмиллиона") - 0.04),
        ([("полмиллиона", q("полмиллиона")), ("|евро", q("евро")), ("в", q("в2")), ("год.", q("год"))], A7),
    ]
    + _w(z6.TITLES, PAUSE)
)
DUR = z6.END + PAUSE


def smaz(im, dx, dy):
    """Сдвиг картинки со следом: от dx[0], dy[0] до dx[1], dy[1] точек."""
    h, w = im.shape[:2]
    n = int(cl(max(abs(dx[1] - dx[0]), abs(dy[1] - dy[0])) / 2.5, 6, 90))
    s = np.zeros((h, w, 3), "f4")
    for i in range(n):
        k = i / (n - 1)
        M = np.float32([[1, 0, dx[0] + (dx[1] - dx[0]) * k], [0, 1, dy[0] + (dy[1] - dy[0]) * k]])
        s += cv2.warpAffine(im.astype("f4"), M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    return s / n


def post(im, t, z):
    h, w = im.shape[:2]
    for T, ax, ay, a, b in CUT:
        L = 0.95 * max(abs(ax) * w, abs(ay) * h)
        f = lambda q: (L * cl((q - T + a) / a) ** 3) if q < T else -L * (1 - cl((q - T) / b)) ** 3.2
        if T - a < t < T + b:
            e = min(t + 0.55 / 30, T - 1e-4) if t < T else t + 0.55 / 30
            p, r = f(t), f(e)
            if abs(p) + abs(r) > 1:
                return smaz(im, (-ax * p, -ax * r), (-ay * p, -ay * r))
    return im
