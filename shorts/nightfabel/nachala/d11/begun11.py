"""Вадим в полный рост, весь из форм: бежит, машет, сбивается с шага. Одна и та же фигура и со спины (за машиной), и лицом (в зеркале).

Голова, костюм и руки — ../d11/obem11.py, ноги — nogi11.py, шаг — тот же, что у рисунка (../d10/beg10.py): фаза ноги → углы.
Фигура снимается камерой самой сцены отдельной картинкой с прозрачным фоном: место, лужа и дождь кладут её как прежний рисунок.
"""
from forma import *
import ploskiy  # noqa: подключает папку с рисунком людей
import obem11 as Ob, nogi11 as NG, spina11 as Sp, mixkit as MX, go
from obem11 import Obem, MAT, HT, TT, HB, TB, HW, HH, TW, TH, KG, U, LU, LF, _list, _Rovno, _zalit, _norm, _setka, _s, SHEYA
from beg10 import TAZ, BED, GOL, _S, napr, smes
from kist import un
from risunok import mixc

BRU = mat2("44688e", "2b4a70", "101e36", "070f1e", "9cc0e0", "2c4e78", hard=0, hiw=0.06, line=0.20)
VNUT = mat2("16243c", "101a2e", "080e1c", "040810", "3a5070", "14203a", hard=0, hiw=0.0, line=0.05)
VPER = np.array([1.0, -1.0, 1.0])  # шаг у рисунка идёт на зрителя (−y), здесь он бежит в +y
_K = {}


def _spinnye_listy():
    """Рисунок спинки пиджака и затылка — без нарисованного света: свет теперь от сцены."""
    if "л" not in _K:
        b = Ob.TKAN["vadim"]["base"]
        VO, KO = Sp.VOL, Sp.KOJA

        def kost(c):
            c.scale(TT, TT), c.translate(-TB[0], -TB[1])
            Sp.pidjak(c, 1.0, b, b, 0.0, ty=75.0)

        def lico(c):
            c.scale(HT, HT), c.translate(-HB[0], -HB[1] + 98 - SHEYA["vadim"] * KG), c.scale(KG, KG)
            Sp.golova(c, VO[1], VO[1])

        try:
            Sp.VOL = tuple(mixc(VO[1], q, k) for q, k in zip(VO, (0.45, 0, 0.75, 0.75)))
            Sp.KOJA = tuple(mixc(KO[0], q, k) for q, k in zip(KO, (0, 0.35, 0.6)))
            with _Rovno("vadim"):
                Ob.TKAN["vadim"]["edge"] = mixc(b, Ob.TKAN["vadim"]["edge"], 0.22)
                L = [_list(TW, TH, kost), _list(HW, HH, lico)]
        finally:
            Sp.VOL, Sp.KOJA = VO, KO
        out = []
        for a, e in zip(L, (27, 9)):  # край с обводкой не нужен: внутренний цвет продолжен наружу
            q = a.reshape(-1, 4)[_zalit(cv2.erode((a[..., 3] > 250).astype("u1"), np.ones((e, e), "u1")))]
            q[..., 3] = 255
            out.append(q)
        _K["л"] = out
    return _K["л"]


def _tufli():
    if "т" not in _K:
        g = Geo()
        NG.tufla(g, np.eye(4), pod=mat2("3c3440", "241e2a", "100c14", "060408", "8890a8", "342c40", hard=0, hiw=0.2, line=0.3))
        g.lathe([(0.034, 0.055), (0.034, 0.150)], NG.NOSOK, T_(0, 0.040, 0), 18)
        _K["т"] = g.done()
    return _K["т"]


def pola(L):
    """Низ пиджака, единицы костюма: от талии к краю шире и на пять единиц ниже."""
    e = _s(44, 69, L[..., 1])
    return np.stack([L[..., 0] * (1 + 0.15 * e), L[..., 1] + 6.0 * e, (L[..., 2] - 0.6) * (1 + np.where(L[..., 2] > 0, 0.22, 0.16) * e) + 0.6], -1)


class Begun3:
    """p — точка земли под ним (x, y); ph — фаза шага; beg 1 бежит … 0 стоит; mah — машет правой рукой, vz — фаза взмаха."""

    def __init__(s, p, ph, beg=1.0, mah=0.0, vz=0.0, P=None, naklon=0.0, vper=9.0, yaw=0.0, nod=0.0, tilt=0.0, szadi=False, dysh=0.0):
        s.szadi = szadi
        b = 1 - beg
        sw = math.sin(2 * pi * (ph - 0.62)) * beg
        J = []
        for i, sd in enumerate((-1, 1)):
            bd, kl, ns = _S((ph + 0.5 * i) % 1.0) * beg + np.array([(4.0, 6.0, 0.0), (-5.0, 3.0, 0.0)][i]) * b
            h = np.array([sd * 0.092, 0, 0])
            kn = h + napr(sd, bd, mix(1.0, 5.0, b)) * VPER * BED
            g_ = napr(sd, bd - kl, mix(-5.0, 3.0, b)) * VPER
            a = kn + g_ * GOL
            e = rad_(ns)
            f = un(np.array([sd * mix(0.10, 0.42, b), cos(e), -sin(e)]))
            niz = min((a + g_ * 0.03 + f * t)[2] - q for t, q in ((-0.05, 0.030), (0.13, 0.042), (0.19, 0.020)))
            J.append([sd, h, kn, a, f, g_, niz])
        q2 = (ph * 2 - 0.68) % 1.0
        hop = 0.045 * beg * max(0.0, sin(2 * pi * q2 / 0.64)) if q2 < 0.32 else 0.0
        T = np.array([p[0], p[1], -min(j[6] for j in J) + hop])
        s.nogi = []
        for sd, h, kn, a, f, g_, _ in J:
            s.nogi.append((sd, h + T, kn + T, a + T, f, g_))
        lean, roll = vper * beg + 2.0 * b, naklon + 3.2 * sw
        m = s.m = Obem("vadim", (0, 0, 0), {**dict(ty=68.5), **(P or {})}, fwd=(0, 1, 0), lean=lean, roll=roll, yaw=yaw, nod=nod - 0.55 * lean, tilt=tilt - 0.6 * roll)
        nk = T + m.up * (TAZ * U * 0.978 - 0.010 * dysh) + np.array([0, 0.015, 0])
        s.m = m = Obem("vadim", nk, m.P, fwd=(0, 1, 0), lean=lean, roll=roll, yaw=yaw + 7 * sw * 0, nod=nod - 0.55 * lean, tilt=tilt - 0.6 * roll)
        s.T = T
        for sd in (1, -1):  # sd — сторона мира по x; у Obem правая рука — та, что слева, если смотреть ему в лицо
            sO = -sd
            S = m.at(sO * (20.3 * Ob.K10.MK["vadim"]["w"] + 0.9 - 0.0595 / U), 6.7 + 0.0595 / U, 0.6)
            th = 34 * sw * sd - 8
            u, f = napr(sd, th, 13) * VPER, napr(sd, th + 96, -17) * VPER  # локоть согнут, кулак у корпуса спереди
            u0, f0 = napr(sd, 3 + 4 * dysh, 9) * VPER, napr(sd, 13 + 10 * dysh, 1) * VPER
            u, f = un(u * beg + u0 * b), smes(f0, f, beg, (sd * 0.6, 0.5, 0.3))
            fi, ba = smes(np.array([-0.05 * sd, 0.22, -1]), f, beg, (sd * 0.5, 0.5, 0.4)), smes([0.80 * sd, 0.60, 0], [0.86 * sd, 0.1, 0.42], beg)
            g = mah if sd > 0 else 0.0
            if g > 0:
                c_ = sin(2 * pi * vz)
                u, f = smes(u, [sd * 0.62, 0.16, 0.66], g, (sd, 0.35, 0.0)), smes(f, [sd * (0.12 + 0.42 * c_), 0.16, 0.96], g, (sd * 0.9, 0.5, 0.4))
                fi, ba = smes(fi, [sd * (0.05 + 0.60 * c_), 0.10, 0.95], g, (sd * 0.9, 0.5, 0.4)), smes(ba, [0.0, -1.0, 0.12], g, (sd * 0.8, -0.4, 0.4))
            E = S + un(u) * LU * U
            W3 = E + un(f) * LF * U
            ps = [("kulak", beg * (1 - g)), ("relax", b * (1 - g))] + ([("open2", g)] if g > 0 else [])
            m.ruka(sO, W3, ps, un(fi), un(ba), None, E - (S + W3) / 2, h=0.93)
        s._heap()

    def _heap(s):
        m, X = s.m, Heap()
        D = m.detali()
        if s.szadi:
            m.kost, m.lico = _spinnye_listy()
            V, N, u, T, G = D[1]  # затылок: волосы до самой шеи, пряди бороздами
            L = (V - m.H[:3, 3]) @ np.linalg.inv(m.H[:3, :3]).T
            e = _s(84, 74, L[:, 1])
            fi = np.arctan2(L[:, 0], 40 + L[:, 1] - L[:, 1].min())
            pr = (np.abs(np.cos(15 * fi + 0.6 * np.sin(L[:, 1] * 0.05))) ** 0.7 - 0.7 + 0.35 * np.cos(37 * fi)) * 1.5 * _s(-108, -84, L[:, 1])
            V2 = V + N * ((4.2 + pr) * e * np.linalg.norm(m.H[:3, 0]))[:, None]
            n = 81
            N2 = _norm(V2.reshape(-1, n, 3)).reshape(-1, 3)
            N2 *= np.sign(np.einsum("ij,ij->i", N2, N))[:, None]
            G2 = np.where(L[T][:, :, 1].mean(1) < 82, MAT["vadim"]["volos"], G)
            D[1] = V2, N2, u, T, G2
            m._d = D
        for i in range(6, len(D)):  # полы пиджака длиннее и расходятся книзу: они лежат поверх брюк
            V, N, u, T, G = D[i]
            if i >= 6 + 2 + 20 or len(T) and i >= len(D) - 3 * len(m.arms):
                break
            L = (V - m.B[:3, 3]) @ np.linalg.inv(m.B[:3, :3]).T
            if L[:, 1].max() > 42:
                Q = s._poverh(pola(L))
                if i < 8:  # перед и спинка: нормали по новой форме, иначе свет ляжет как на прежней
                    n = len(Q) // 270
                    N2 = _norm(Q.reshape(270, n, 3)).reshape(-1, 3)
                    N = N2 * np.where(np.einsum("ij,ij->i", N2, N) < 0, -1.0, 1.0)[:, None]
                D[i] = Q, N, u, T, G
        m._d = D
        m.v_scenu(X)
        B = m.B
        put = lambda P, mt, zam=False, nar=None, B=B: X.add(s._setka(P, B, mt, zam, nar))
        if s.szadi:  # ворот пиджака сзади облегает шею
            n = Ob.K10.MK["vadim"]["n"]
            a = np.linspace(rad_(72), rad_(288), 60)
            S, C_ = np.sin(a), np.cos(a)
            P = np.array([np.stack([(n + 0.6 + o) * S, np.full(60, y), (7.0 + o) * C_ - 0.8], -1) for o, y in ((0.1, 3.4), (0.3, 0.9), (0.8, 0.35), (1.35, 0.8), (2.2, 3.0), (3.2, 5.6), (3.9, 7.2), (3.7, 7.7))])
            put(P, MAT["vadim"]["tkan"], nar=lambda Q: Q * [1, 0, 1])
        # таз под пиджаком и тёмная подкладка в его низу
        a = np.linspace(0, 2 * pi, 48, endpoint=False)
        e_ = lambda q: np.sign(q) * np.abs(q) ** 0.9
        P = np.array([np.stack([A_ * e_(np.sin(a)), np.full(48, y), D_ * e_(np.cos(a)) + 0.6], -1) for y, A_, D_ in ((56, 15.2, 10.0), (62, 15.8, 10.4), (68, 15.6, 10.2), (73, 14.0, 9.2), (77, 10.0, 7.4), (79.5, 4.0, 4.0), (80, 0.1, 0.1))])
        put(P, BRU, True, lambda Q: Q - [0, 64, 0])
        Pf, Pb = Ob._KT[("vadim", 0, 68.5)][:2] if ("vadim", 0, 68.5) in Ob._KT else (None, None)
        if Pf is not None:
            K_ = pola(np.concatenate([Pf[-1], Pb[-1][1:-1]]))  # край полы и шлицы
            R0 = s._poverh(K_)  # край ткани с толщиной и подкладка: вся глубже полы, наружу не выходит
            vn = (K_ - [0, 0, 0.6]) * [1, 0, 1] @ m.B[:3, :3].T
            vn /= -np.linalg.norm(vn, axis=1, keepdims=True)
            R = np.array([R0 + vn * a + m.up * h for a, h in ((0.0005, 0.0), (0.004, -0.0005), (0.008, 0.002), (0.022, 0.05))])
            put(R, VNUT, True, lambda Q: np.tile(-m.up, (len(Q), 1)), B=np.eye(4))
        for i, (sd, h, kn, a, f, g_) in enumerate(s.nogi):
            g = Geo()
            up = np.array([0, 1.0, 0.25])
            n1, n2 = un(kn - h), un(a - kn)
            v = s._bedro(i)[0]
            NG.shtanina(g, [v, h + n1 * 0.02, mix(h, kn, 0.55), kn - n1 * 0.055, kn + un(n1 - n2) * 0.004, kn + n2 * 0.055, mix(kn, a, 0.55), a - n2 * 0.015], BRU, r=(0.084, 0.062, 0.053, 0.058), seed=i, up=up)
            X.add(g.done())
            z = un(-n2 - f * (-n2 @ f))
            y = -f
            x = np.cross(y, z)
            M = np.eye(4)
            M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, a - z * 0.088 + f * 0.028
            X.add(_tufli(), M)
        s.X = X

    def _bedro(s, i):
        sd, h, kn = s.nogi[i][:3]
        return h * [0, 1, 1] + [mix(h[0], s.T[0], 0.18), 0, 0] + s.m.up * 0.070, h + un(kn - h) * 0.02, kn

    def _poverh(s, L):
        """Точки пиджака (единицы костюма) в мир; где под полой бедро, ткань лежит на нём, а не проходит насквозь."""
        B = s.m.B
        Q = L @ B[:3, :3].T + B[:3, 3]
        r = (L - [0, 0, 0.6]) * [1, 0, 1]
        r = r @ B[:3, :3].T
        r /= np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-9)
        sd = np.zeros(len(Q))
        for i in (0, 1):
            a, b_, c_ = s._bedro(i)
            for p, q, r0, r1 in ((a, b_, 0.084, 0.084), (b_, c_, 0.084, 0.066)):
                d = q - p
                u = np.clip((Q - p) @ d / (d @ d), 0, 1)
                w = Q - (p + u[:, None] * d)
                R_ = r0 + (r1 - r0) * u + 0.011
                k = np.einsum("ij,ij->i", w, r)
                D = k * k - (np.einsum("ij,ij->i", w, w) - R_ * R_)
                t = np.where(D > 0, -k + np.sqrt(np.maximum(D, 0)), 0)
                sd = np.maximum(sd, np.where(np.einsum("ij,ij->i", w, w) < R_ * R_, t, 0))
        return Q + r * (np.minimum(sd, 0.10) * _s(48, 60, L[:, 1]))[:, None]

    @staticmethod
    def _setka(P, B, mt, zam, nar):
        n = _norm(P, zam).reshape(-1, 3)
        Q = P.reshape(-1, 3)
        if nar is not None and np.mean(np.einsum("ij,ij->i", n, nar(Q))) < 0:
            n = -n
        n = n @ np.linalg.inv(B[:3, :3])
        T = _setka(P.shape[0], P.shape[1], zam)
        return dict(V=Q @ B[:3, :3].T + B[:3, 3], N=n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9), U=np.full((len(Q), 2), -1.0), T=T, G=np.full(len(T), mt))


_IM = {}


def snyat(key, mesto, chel, v, kk, sv=(), n=5, line=0.011):
    """Снять фигуру камерой сцены v: картинка с прозрачным фоном во весь кадр. chel() → Begun3, sv — лампы [(где, цвет, радиус, сила)]."""
    w, h = int(round(W * kk)), int(round(H * kk))
    k = key, w, tuple(np.round(np.r_[v[0], v[1], v[2]], 5))
    if k in _IM:
        return _IM[k]
    while len(_IM) > 3:
        _IM.pop(next(iter(_IM)))
    pl = Ob.holst(mesto)  # сначала лист: от него зависит, где на нём лежат лицо и костюм
    f = chel()
    Ob.holst_kadr(("бег",) + k, f.m)
    for q in sv:
        f.X.light(*q)
    G = go.go4
    MT, FL = np.array(go.MATS, "f4"), np.array(go.FLG, "f4")
    full = np.full((h, w), 2, "u1")
    A = np.zeros((h, w, 4), "f4")
    c = f.T + [0, 0, 0.9]
    for i in range(n):
        jit = (G.tent(G.halton(i + 1, 2)) * 0.85, G.tent(G.halton(i + 1, 3)) * 0.85)
        im, mid = G.one((pl, f.X, v, (tuple(c), 1.5)), w, h, jit, (G.halton(i + 1, 5) - 0.5, G.halton(i + 1, 7) - 0.5), MT, FL, "бегун", 2048, full, line, kk)
        z = (mid > 0).astype("f4")
        A[..., :3] += im[..., :3] * z[..., None]
        A[..., 3] += 255 * z
    A = np.clip(A / n + 0.5, 0, 255).astype("u1")
    r = _IM[k] = skia.Image.fromarray(np.ascontiguousarray(A), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
    return r


def stoit3(c, v, p, key, mesto, chel, rost=1.65, sv=(), temno=0.0, ton=None):
    """То же, что p20v.stoit: (картинка, ox, oy, ppm, место, точек в метре, наклон). Фигура снята один раз на key, дальше её двигает камера."""
    kk = c.getTotalMatrix().getScaleX()
    G_ = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    X_, Y_, Z_ = MX.p2(G_, kk, np.array([[p[0], p[1], 0.0], [p[0], p[1], rost]]))
    A, B = np.array([X_[0], Y_[0]], "f8"), np.array([X_[1], Y_[1]], "f8")
    m = float(np.linalg.norm(B - A) / rost)
    ug = math.degrees(math.atan2(B[0] - A[0], A[1] - B[1]))
    k = key, round(kk, 4)
    if k not in _ST3:
        while len(_ST3) > 8:
            _ST3.pop(next(iter(_ST3)))
        im = snyat(k, mesto, chel, v, kk, sv)
        if temno:  # ночь: сверху чуть, к ногам темнее
            a = np.zeros((im.height(), im.width(), 4), "u1")
            sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(im.width(), im.height(), skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
            q = sf.getCanvas()
            f_ = None
            if ton:  # (насыщенность, яркость) — чтобы пиджак со спины был того же цвета, что в зеркале
                z, y = ton
                R_ = [(0.21 * (1 - z)) * y, (0.72 * (1 - z)) * y, (0.07 * (1 - z)) * y]
                f_ = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([R_[0] + z * y, R_[1], R_[2], 0, 0, R_[0], R_[1] + z * y, R_[2], 0, 0, R_[0], R_[1], R_[2] + z * y, 0, 0, 0, 0, 0, 1, 0]))
            q.drawImage(im, 0, 0, skia.SamplingOptions(), f_), q.scale(kk, kk)
            q.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, float(B[1])), (0, float(A[1]))], [C("16245c", 0.20 * temno), C("080c30", temno)])))
            sf.flushAndSubmit()
            im = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
        _ST3[k] = im, float(A[0]) * kk, float(A[1]) * kk, m * kk, ug
    im, ox, oy, ppm, u0 = _ST3[k]
    return im, ox, oy, ppm, A, m, ug - u0


def postavit3(c, v, p, key, mesto, chel, rost=1.75, ten=0.5, otr=0.30, temno=0.0, sv=()):
    """Поставить фигуру в мир, как spina11.postavit: тень и отражение в мокрой дороге под ногами, сверху она сама."""
    f = stoit3(c, v, p, key, mesto, chel, rost, sv, temno)
    im, ox, oy, ppm, A, m, ug = f
    q, sm = m / ppm, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    c.save(), c.translate(*map(float, A))
    if otr:
        c.save(), c.rotate(-ug), c.scale(q, -q)
        c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=otr, ImageFilter=skia.ImageFilters.Blur(0.012 * ppm, 0.045 * ppm)))
        c.restore()
    if ten:
        c.drawOval(skia.Rect.MakeLTRB(-0.32 * m, -0.035 * m, 0.32 * m, 0.05 * m), skia.Paint(AntiAlias=True, Color=skia.Color4f(0.02, 0.03, 0.09, ten).toColor(), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.03 * m, 1))))
    c.rotate(ug), c.scale(q, q), c.drawImage(im, -ox, -oy, sm, None), c.restore()
    return f


_ST3 = {}


def list_(mesto, k=0.25, L=((0.0, 0), (0.17, 0), (0.34, 0), (0.5, 0), (0.67, 1), (0.84, 1)), vid=0.0, d=4.2, h0=1.0, ug=17, sv=(), **kw):
    """Проба: ряд фаз. vid — откуда смотрим, градусов: 0 со спины, 180 в лицо."""
    out = []
    for i, (ph, mah) in enumerate(L):
        a = rad_(vid)
        E = np.array([-sin(a) * d, -cos(a) * d, h0])
        v = (E, np.array([0, 0, 0.98]), ug, 0.0)
        im = snyat(("п", i, vid), mesto, lambda: Begun3((0, 0), ph, mah=mah, vz=0.1 * i, szadi=abs(vid) < 90, P=dict(mouth="sad", open=0.6, bi=-0.55, bo=0.35, furrow=0.5), **kw), v, k, sv)
        q = np.zeros((int(H * k), int(W * k), 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(q.shape[1], q.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), q)
        c = sf.getCanvas()
        c.clear(skia.Color4f(0.17, 0.20, 0.33, 1).toColor()), c.drawImage(im, 0, 0), sf.flushAndSubmit()
        out.append(q[..., :3].copy())
    return np.hstack(out)
