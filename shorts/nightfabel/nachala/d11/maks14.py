"""Макс («ты») тем же пером, что новый Вадим: голова нарисована заново, волосы частью головы, а не отдельной сеткой, свет на лице нарисован, у костюма светлые швы.
Раньше он оставался по старой схеме: в списке grafika14.KTO его не было. Подключать после vid14 (и до первого кадра)."""
import numpy as np
import golovy10 as G10, obem11 as Ob, kozha11 as Zh
import grafika14 as GR, volosy14, ty11, lyudi13
from golovy10 import _kontur, kozha, lob
from risunok import *

W = "ty"
SKIN[W].update(hi="ffd0a0", base="eab48c", mid="cc8c6e", shade="96564e", glow="ffd8a2", lip="b0645a")
GR.VOZD[W] = ("ffb45c", "ff4a60", 0.62)
TY = dict(tw=70, cw=71, jw=60, ch=15, jy=66, top=-104, by=98, sq=0.60, jr=0.10)
VT, VS, VG = "6b4632", "3c2419", "b9835a"  # волосы: тон, щель, свет


def golova(p, st, sv):
    T, J, pal = Turn(st["yaw"], 74), 7.0 * st["mo"], lyudi13._pal(W)
    C = path(T.c(*_kontur(TY, J)))
    kozha(p, T, C, {**pal, "shade": mixc(pal["shade"], pal["base"], 0.35)}, TY, J, 1.0 if sv["k"] else 0.02)  # объёмной голове нарисованные уши не нужны: они пятном вылезали на висок
    lob(p, T, C, pal, -78, -22)
    p.clip(C)
    p.P(G(30, 104, "00805048", "3c6c4644"), *T((-90, 30), (-58, 42, -30, 48), (0, 44), (30, 48, 58, 42, 92, 30)), (120, 140), (-120, 140))  # лёгкая щетина без края
    p.P(G(-82, -40, "8c8a4a3c", "008a4a3c"), *T((-72, -90), (72, -90), (68, -44), (40, -58, 0, -60), (-40, -58, -66, -40)))  # тень волос на лбу
    p.c.restore()
    q = dict(ex=30, ez=0.97, iris=("1e1410", "6a4528", "b98a54"), brow="38241c", browL="80573f", bw=0.90, bin=0.4, eo=1.04)
    for s in (-1, 1):
        G10.glaz(p, T, s, st, q, pal)
    nos(p, T, pal, 1.05, -9, 34)
    rot(p, T, 56 + J * 0.2, st, {**pal, "crease": mixc(SKIN[W]["crease"], SKIN[W]["mid"], 0.62)}, 0.92, 1.1)
    G10.podborodok_(p, T, pal, 79 + J, a=0.18)
    G10.shcheki(p, T, pal, a=0.22)
    H = lambda *z: T(*z, h=3)
    # волосы: густые, убраны ото лба вверх и набок, виски короче
    V = path(H((-71, 7), (-80, -30, -83, -80, -68, -104), (-54, -128, -16, -131, 14, -126), (44, -121, 66, -104, 74, -80), (82, -56, 79, -22, 71, 7), (65, 2), (62, -8, 66, -26), (65, -42, 57, -55), (50, -67, 38, -71, 24, -70),
                (14, -78, -4, -80, -20, -70), (-36, -72, -50, -64, -57, -51), (-64, -38, -63, -12, -65, 2)))
    p.P(D(-60, -118, 66, -30, "86583c", VT, "4a2e22", "38221a"), V)
    p.clip(V)
    for s in (-1, 1):  # висок: короткие волосы светлее к уху, край не режет щёку
        p.P(G(-40, 8, "00a87058", "78a87058"), *H((s * 90, -40), (s * 52, -40), (s * 56, 10), (s * 90, 10)))
        if sv["k"]:  # плоская голова в зеркале машины: висок сходит на нет, а не кончается клином
            b_ = pal["base"] if s < 0 else mixc(pal["base"], pal["shade"], 0.30)
            p.P(G(-30, 0, "00" + b_, "ff" + b_), *H((s * 90, -31), (s * 48, -31), (s * 50, 10), (s * 90, 10)))
    p.c.restore()
    for col, w_, a_, z in (  # крупные пряди: тёмные щели и широкие светлые пласты, все идут ото лба вверх и вправо
        (VS, 5.5, 0.62, ((-54, -56), (-62, -88, -46, -110, -14, -122))), (VS, 5.0, 0.60, ((-22, -71), (-34, -92, -20, -112, 16, -122))), (VS, 5.0, 0.58, ((22, -71), (8, -88, 14, -108, 44, -117))), (VS, 4.5, 0.55, ((54, -58), (44, -74, 50, -94, 66, -102))),
        (VG, 7.5, 0.52, ((-40, -66), (-52, -88, -36, -110, -4, -122))), (VG, 7.0, 0.50, ((0, -76), (-12, -94, 0, -110, 30, -120))), (VG, 5.5, 0.38, ((38, -69), (28, -84, 34, -102, 56, -110))), (VG, 5.0, 0.40, ((-66, -46), (-73, -72, -64, -92, -44, -108))),
        ("e0ac7c", 2.4, 0.55, ((-32, -70), (-44, -90, -30, -109, 2, -121))), ("e0ac7c", 2.2, 0.50, ((8, -76), (-3, -93, 8, -109, 36, -118)))):
        p.T(col, w_, *H(*z), t0=0.10, t1=0.15, a=a_)
    # корни прядей: мягкие пологие локоны разной ширины, а не зубцы
    for z in (((-58, -52), (-50, -60, -40, -61, -30, -72), (-40, -76, -52, -70, -58, -52)), ((-31, -71), (-18, -68, -4, -69, 12, -78), (0, -86, -20, -84, -31, -71)), ((10, -77), (24, -67, 40, -64, 54, -58), (46, -76, 24, -84, 10, -77))):
        p.P(mixc(VT, VS, 0.55), *H(*z))
        p.T("b07c56", 1.6, *H(z[0], tuple(v + (3 if i % 2 else 1) for i, v in enumerate(z[2][:4])) + z[1][4:]), t0=0.2, t1=0.3, a=0.0)
    F = G10.soyuz(C, V)
    w = st.get("vet", 0)  # одна прядь выбилась на лоб
    p.P("4a2e22", *H((2, -84), (-14, -78, -30, -66, -33 - w, -42), (-26 - w, -58, -12, -68, 10, -76)))
    p.L("b07c56", 1.3, *H((-32 - w, -48), (-27, -64, -14, -74, 2, -81)))
    return F


_vz = GR._s_vozduhom(W, golova, 72, 45)


def _bez_cherty(p, st, sv):
    """Тот же нарисованный свет, но без яркой черты вдоль щеки: при повороте головы она вставала посреди лица шрамом."""
    L = p.T
    p.T = lambda col, *a, **k: None if col in GR.VOZD[W][:2] else L(col, *a, **k)
    try:
        return _vz(p, st, sv)
    finally:
        del p.T


G10.GOL[W] = _bez_cherty
Ob.PROBOR[W] = (-6, -62, 8.0, 1.3)
Ob.PROF[W] = dict(  # причёска выше, чем у Вадима: со старым профилем макушка выше −114 сходилась в тонкий плавник с тёмной чертой
    y=[-137, -135, -130, -120, -102, -76, -50, -24, 0, 28, 52, 74, 86, 94, 100],
    f=[0, 20, 38, 56, 74, 84, 88, 88, 85, 86, 87, 86, 82, 70, 48],
    b=[0, 30, 52, 71, 89, 101, 106, 105, 99, 86, 72, 58, 50, 45, 40],
)
b_ = SKIN[W]["base"]
GR.ROVNO[W] = Ob.mat2(b_, b_, mixc(b_, "8a5058", 0.12), "6c3844", b_, mixc(b_, "8a5058", 0.08), hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT[W]["kozha"] = GR.ROVNO[W]
Ob.MAT[W]["volos"] = Ob.mat2("7a5038", "7a5038", "4a2e22", "20120e", "c89468", "4a2e22", hard=0, hiw=0.0, line=0.45, tex=1)
for m_, k_ in ((GR.ROVNO[W], (0.96, 0.95, 0.95)), (Ob.MAT[W]["volos"], (0.96, 0.95, 0.95))):
    GR.TEMN[m_] = k_
GR.KTO = (*GR.KTO, W)
SHOV = "7484b4"  # светлый шов по краю лацкана
_dobav = volosy14.dobav
volosy14.dobav = lambda m: [] if m.who == W else _dobav(m)  # прежняя «шапка валиками» больше не надевается
_d = Ob.Obem.detali


def _detali(s):
    D = _d(s)
    if s.who != W or s.tolko or hasattr(s, "_m14"):
        return D
    from lib import Geo
    from forma import lum

    D = list(D)
    V, N, u, T, G_ = D[4]
    D[4] = (V, N, u, T, np.full_like(G_, GR.SHEYA))
    g, A, c = Geo(), s.B, lum(SHOV, 0.0)
    for P, nm in Ob._forma_kostyuma(s.who, s.P)[3]:
        if nm == "tkan":
            for j in (1, -2):
                g.tube([tuple(p) for p in (P[4:-4:4, j] + [0, 0, 0.24]) @ A[:3, :3].T + A[:3, 3]], 0.0013, c, 6)
    e, n = g.done(), len(D) - 3 * len(s.arms)
    D.insert(n, (e["V"], e["N"], np.full((len(e["V"]), 2), -1.0), e["T"], e["G"]))
    s._d, s._m14 = D, 1
    return D


Ob.Obem.detali = _detali


_vkl = Zh.vkl


def vkl(mats, pyatna, kisti=()):
    """Манжеты и рубашка у Макса красятся как раньше: они видны в принятых кадрах с его руками."""
    r = Ob.MAT[W].pop("rub")
    try:
        _vkl(mats, pyatna, kisti)
    finally:
        Ob.MAT[W]["rub"] = r


Zh.vkl = vkl
_f = Ob._forma_golovy


def _forma(who, P):
    """Волосы толщиной 5 единиц были только спереди и у линии ушей сходили на нет: по макушке шла канавка с тёмной чертой. Теперь толщина одна и спереди, и сзади."""
    r = _f(who, P)
    if who != W:
        return r
    Pf, Pb, vv = r[0].copy(), r[1].copy(), r[2].copy()
    n, k = len(Pb), int(0.085 * Pf.shape[1])  # у самого края силуэта маска волос размыта пополам, и по виску шли точки кожи: край берёт соседа
    vv[:, :k], vv[:, -k:] = vv[:, k : k + 1], vv[:, -k - 1 : -k]
    v = vv[:n, [-1, 0]]  # волосы ли у самого края, справа и слева
    y = Pb[:, 0, 1]
    ver = Ob._s(y[0], y[0] + 26, y)[:, None]
    th = np.linspace(0, 1, Pb.shape[1])[None]
    vb = (v[:, :1] * (1 - th) + v[:, 1:] * th) * ver * 5.0 * (1 - Ob._s(20, 46, y))[:, None]
    c = np.array([0.0, -20.0, 0.0])
    Nb = Ob._norm(Pb)
    Nb *= np.sign((Nb * (Pb - c)).sum(-1, keepdims=True).mean())
    Nf = Ob._norm(Pf)
    Nf *= np.sign((Nf * (Pf - c)).sum(-1, keepdims=True).mean())
    m = Pf.shape[1]
    C = np.cos(np.linspace(-np.pi / 2, np.pi / 2, m))[None]
    vf = vv[:n] * ver * 5.0 * (1 - Ob._s(0.05, 0.75, C)) * (1 - Ob._s(20, 46, y))[:, None]
    Pb += Nb * vb[..., None]
    Pf[:n] += Nf[:n] * vf[..., None]
    for i, j in ((-1, 0), (0, -1)):  # край общий: щели нет
        q = (Pf[:n, i] + Pb[:, j]) / 2
        Pf[:n, i] = Pb[:, j] = q
    return (Pf, Pb, vv, *r[3:])


Ob._forma_golovy = _forma


import ruki14

_k = Ob.MAT[W]["kist"]
_STAR = ruki14.KRASKA[_k].copy(), int(ruki14.RUKA[_k])
_NOV = np.array([ruki14.hx(c) for c in ("e6b082", "d6946c", "bd7258", "a0644f", "70404a", "ffd9a8", "e0a488")])


def ruka(novaya):
    """Краска кисти. Рядом с его лицом кисть в тон лица (раньше была рыжей), во всех остальных кадрах прежняя: те руки уже приняты."""
    ruki14.KRASKA[_k], ruki14.RUKA[_k] = (_NOV, 1) if novaya else _STAR


def tolko_v(SHOTS, f):
    """SHOTS, где новая краска кисти включается только в сцене f."""
    R = []
    for g, *x in SHOTS:
        h = (lambda g: lambda t: (ruka(g is f), g(t))[1])(g)
        h.build, h.__name__ = g.build, g.__name__
        R.append((h, *x))
    return R
