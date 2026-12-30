"""Общее для сцен 9–26 нового вида: бирка «ЛЁШЕ», руки от первого лица, рисунок клоуна без злых бровей, красный нос не в фокусе."""
from vid14 import *
import vid14, maks14, mashina14 as M14, vremya14 as VR, salon11 as Sa, f20 as _f20
import kozha14, lica14

_bir = Sa.birka


def birka(c, kto=None, *a, **k):
    if kto != "ТВОИ":
        return _bir(c, *(() if kto is None else (kto,)), *a, **k)
    import salon11
    o = salon11.lab

    def lab_(c_, s, *q, **kk):  # та же карточка, другая сумма: теперь здесь обе половины
        return o(c_, "600 000 $" if "300" in s else s, *q, **kk)

    salon11.lab = lab_
    try:
        return _bir(c, "ЛЁШЕ", *a, **k)
    finally:
        salon11.lab = o


Sa.birka = birka
_kl = _f20.kloun


def kloun(c):
    """Тот же детский рисунок, но брови домиком: прежние смотрели зло."""
    o = _f20.put_

    def put(P):
        P = list(P)
        if len(P) == 3 and abs(P[0][1] - 3.65) < 1e-6:
            s = 1 if P[0][0] > 5 else -1
            P = [(5 + s * 0.6, 3.40), (5 + s * 1.2, 3.18), (5 + s * 1.8, 3.62)]
        return o(P)

    _f20.put_ = put
    try:
        return _kl(c)
    finally:
        _f20.put_ = o


_f20.kloun = kloun


def pov(E, fwd=(0, 1, 0), dz=-0.15, dy=-0.06, lean=6, who="ty"):
    """Плечи под камерой: к ним крепятся твои руки."""
    f = un(np.asarray(fwd, "f8") * [1, 1, 0])
    m = Obem(who, np.asarray(E, "f8") + f * dy + np.array([0, 0, dz]), dict(open=0.5), fwd=tuple(f), lean=lean)
    m.tolko = True
    return m


def v_sloy(pl, X, v, c_, key, line=0.004, L=None, tn=None):
    """Руки и вещи одним слоем; кожа и рукава нового вида."""
    q = Ob.holst(pl)
    q.L = np.array(L if L is not None else pl.L, "f8")
    if tn is not None:
        q.tn = np.array(tn, "f8")
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"], Ob.MAT["ty"]["kist"]))
    return Near((q, X, v, c_), line=line, key=key)


def nos_blur(c, x, y, r, a=1.0, bl=26):
    """Красный нос на тебе самом: внизу кадра, вне фокуса."""
    c.drawCircle(x, y, r, pt(sh=skia.GradientShader.MakeRadial(skia.Point(x - r * 0.35, y - r * 0.45), r * 1.5, [C("ff7460", a), C("d8201c", a), C("6c0810", a)], [0, 0.35, 1]), blur=bl))
    c.drawCircle(x - r * 0.35, y - r * 0.5, r * 0.16, pt("ffe0d8", 0.55 * a, blur=bl * 0.7))


def otrezki(P):
    """Ломаная карта времени: P — [(здесь, там), …]."""
    a, b = np.array(P, "f8").T
    return lambda t: float(np.interp(t, a, b)) if t <= a[-1] else float(b[-1] + (t - a[-1]))
