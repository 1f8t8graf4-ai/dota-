"""Финал, кадр 23. «Остаётся вернуть Юлю.» Та же сумка на том же месте, пустая, борта осели; по коже проходит синяя мигалка с площади."""
from f18 import *
from f18 import _E, _Q
import f18, cv2

DUR = 1.30


def smyat(e, k=1.0):
    """Пустая сумка оседает: верх ниже, передний борт завалился внутрь."""
    e = dict(e)
    V = np.array(e["V"], "f8")
    sh = V.shape
    V = V.reshape(-1, 3)
    h = np.clip(V[:, 2] / 0.215, 0, 1.6)
    w = np.exp(-((V[:, 0] - 0.03) / 0.13) ** 2)
    V[:, 2] -= k * (0.040 * h ** 1.5 + 0.050 * h ** 2 * w * (V[:, 1] < 0) + 0.022 * h ** 2 * np.exp(-((V[:, 0] + 0.10) / 0.09) ** 2) * (V[:, 1] > 0))
    V[:, 1] += k * 0.030 * h ** 2 * w * (V[:, 1] < 0) - k * 0.018 * h ** 2 * (V[:, 1] > 0)
    e["V"] = V.reshape(sh).astype(np.asarray(e["V"]).dtype)
    return e


def init():
    if "смят" in _E:
        return
    f18.init()
    _E["смят"], _E["смят я"] = smyat(_E["пустая"]), smyat(Sa._K["ярлык"])


def s23(t):
    init()
    D = Sa.init()
    O = lambda x, dy, z: np.array([CX + x, dy, z])
    q = io_(t, 0.0, DUR)
    v = (vlerp(O(-0.010, -0.440, 1.180), O(-0.020, -0.500, 1.150), q), vlerp(O(-0.060, -1.240, 0.596), O(-0.060, -1.240, 0.606), q), 42.0 - 2.0 * q, 0.8)
    M0 = Sa.mesto(-0.034 * 1.06 + 0.006)
    b = max(gorb(t, 0.10, 0.52), gorb(t, 0.62, 1.04), gorb(t, 1.12, 1.6))
    k = gorb(t, 0.38, 0.72)
    x = -0.55 + 1.3 * ((t - 0.10) / 0.52 % 1.0)

    def vesh(X, M):
        X.add(_E["смят"], M @ M0), X.add(_Q["дно"], M @ M0), X.add(_E["смят я"], M @ M0)
        X.light(O(0.1, -0.80, 1.22), "d8dcf0", 1.2, 0.85), X.light(O(x, -0.95, 1.10), "3468ff", 1.0, 2.6 * b), X.light(O(-0.5, -1.0, 1.1), "ff3c4c", 0.8, 0.9 * k)

    kino.look(vin=0.34, con=0.15, sat=1.04, bloom=0.18)
    pl = copy.copy(_E["мост"])
    return [lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("a8b0c4")), lambda c: p17.steklo_szadi(c, v, 0.0, t, 0.5), zad_(t, v, vesh, 1.0, 541, sv=0.55), lambda c: c.drawPaint(skia.Paint(Color=C("2858ff", 0.13 * b), BlendMode=skia.BlendMode.kScreen))]


s23.build = init
SHOTS = [(s23, 0.0, None)]
TITLES = []


def top(c, t):
    pass
