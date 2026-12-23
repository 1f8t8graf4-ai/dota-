"""Герои ролика на анатомической основе (chel.py): лицо, глаза, брови, волосы, одежда, мимика. Смотрят в +y, метры."""
from lib import *
import chel
from chel import AX, BONES, DATA, FB, GB, GN, Man, WI, WV, body, both, cloth, rot, skin
import numba as nb

NJ_ = nb.njit(cache=True, fastmath=True)


@NJ_
def _skin(P, wi, wv, G, O, out):
    for i in range(P.shape[0]):
        x = y = z = 0.0
        for k in range(wi.shape[1]):
            w = wv[i, k]
            if w <= 0:
                continue
            g, o = G[wi[i, k]], O[wi[i, k]]
            a, b, c = P[i, 0], P[i, 1], P[i, 2]
            x += w * (g[0, 0] * a + g[0, 1] * b + g[0, 2] * c + o[0])
            y += w * (g[1, 0] * a + g[1, 1] * b + g[1, 2] * c + o[1])
            z += w * (g[2, 0] * a + g[2, 1] * b + g[2, 2] * c + o[2])
        out[i, 0], out[i, 1], out[i, 2] = x, y, z


@NJ_
def _nrm(V, T, N):
    N[:] = 0
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        ux, uy, uz = V[b, 0] - V[a, 0], V[b, 1] - V[a, 1], V[b, 2] - V[a, 2]
        vx, vy, vz = V[c, 0] - V[a, 0], V[c, 1] - V[a, 1], V[c, 2] - V[a, 2]
        x, y, z = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        for k in (a, b, c):
            N[k, 0] += x
            N[k, 1] += y
            N[k, 2] += z
    for i in range(N.shape[0]):
        s = 1 / (math.sqrt(N[i, 0] ** 2 + N[i, 1] ** 2 + N[i, 2] ** 2) + 1e-12)
        N[i, 0] *= s
        N[i, 1] *= s
        N[i, 2] *= s


# ------------------------------------------------------------ разметка сетки
_L = np.load(os.path.join(DATA, "lico0.npz"))
LIPS, MIR = _L["lips"], _L["mir"]
F_ = FB[chel.BODY_Q]
_pz = chel.V0[F_].mean(1)
for _i in np.nonzero(WV.sum(1) < 0.5)[0][:0]:
    pass


def _fixw():
    """У служебных точек (ресницы, зубы) весов нет: берём у ближайшей точки тела."""
    from scipy.spatial import cKDTree

    b = np.zeros(len(chel.V0), bool)
    b[13380:] = (chel.WI[13380:, 0] == 0) & (chel.WV[13380:, 1] < 1e-6)
    i = np.nonzero(b)[0]
    _, k = cKDTree(chel.V0[:13380]).query(chel.V0[i])
    chel.WI[i], chel.WV[i] = chel.WI[k], chel.WV[k]
    for g, b_ in (("helper-upper-teeth", "head"), ("helper-lower-teeth", "jaw"), ("helper-tongue", "jaw")):
        q = chel.grp(g)
        chel.WI[q], chel.WV[q] = BONES[b_], np.array([1.0, 0, 0, 0])


_fixw()
SKIN, LIP, RTT, FACE, NAIL = 0, 1, 2, 3, 4  # участки кожи
REG = np.zeros(len(F_), "i4")
_e = chel.V0[chel.grp("helper-l-eye")].mean(0)
REG[(_pz[:, 2] > 0.55) & (_pz[:, 1] > 6.05) & (np.abs(_pz[:, 0]) < 0.72)] = FACE
REG[LIPS] = LIP
_slit = _pz[LIPS]
REG[LIPS[(_slit[:, 2] < 1.33)]] = RTT
SOCK = np.zeros(len(F_), bool)
for _s in (-1, 1):
    _d = _pz - _e * [_s, 1, 1]
    SOCK |= (np.linalg.norm(_d, axis=1) < 0.146) & (_d[:, 2] < 0.12)


# ------------------------------------------------------------ краски
def tone(lt, md, sd, ink="5a2a35", hi="fff6e8", bk="ff9a7e", **k):
    """Кожа: своя, с рисунком лица, губы."""
    return mat2(lt, md, sd, ink, hi, bk, hard=0, hiw=0.35, line=0.75, **k)


MOUTHM = mat2("5a1a28", "3c0f1c", "240812", "1a060c", "5a1a28", "5a1a28", hard=0, hiw=0, line=0.3)
TEETHM = mat2("fffdf8", "f8f3ee", "e2dae6", "6a5a70", "ffffff", "ece4e4", hard=0, line=0.25, hiw=0)
TONGM = mat2("e88a80", "cf6662", "8e3644", "4a1422", "ffc8b8", "e88a80", hard=0, line=0.2, hiw=0)
WHTM = mat2("fbf9f8", "f1eef0", "c3bcd2", "4a3348", "ffffff", "dcd8e8", hard=0, line=0.0, hiw=0)
PUPM = mat2("161420", "0e0c16", "08070e", "05040a", "161420", "161420", hard=0, line=0, hiw=0)
GLNT = lum("ffffff", glow=0.0)
LASH = mat2("3a2430", "2a1822", "1a0e16", "120910", "5a4050", "3a2430", hard=0, line=0, hiw=0)
IRIS = {}


def iris(c):
    if c not in IRIS:
        IRIS[c] = (mat2(cmix(c, "ffffff", 0.35), c, cmix(c, "0a0a20", 0.45), cmix(c, "000000", 0.6), "ffffff", c, hard=0, line=0, hiw=0), mat2(cmix(c, "0a0a20", 0.45), cmix(c, "0a0a20", 0.55), cmix(c, "0a0a20", 0.7), "05040a", "ffffff", c, hard=0, line=0, hiw=0))
    return IRIS[c]


def ball(c, r=0.0144, ir=25.5, pu=9.5):
    """Глазное яблоко в нуле, смотрит в +y."""
    g = Geo()
    A, B = iris(c)
    n = 28
    a = np.linspace(0, 2 * pi, n, endpoint=False)

    def cap(t0, t1, m, k=1.0, k1=None, M=None):
        k1 = k if k1 is None else k1
        R0, R1 = ([np.array([r * q * sin(rad_(t)) * cos(x), r * q * cos(rad_(t)), r * q * sin(rad_(t)) * sin(x)]) for x in a] for t, q in ((t0, k), (t1, k1)))
        V = np.array(R0 + R1)
        i = np.arange(n)
        j = (i + 1) % n
        T = np.concatenate([np.stack([i, j, n + j], 1), np.stack([i, n + j, n + i], 1)])
        N = V / np.linalg.norm(V, axis=1, keepdims=True)
        g.add(V, T, m, N, None, M)

    cap(0.0, pu, PUPM, 1.004)
    cap(pu, ir * 0.86, A, 1.002)
    cap(ir * 0.86, ir, B, 1.002)
    for t in np.linspace(ir, 120, 8)[:-1]:
        cap(t, t + (120 - ir) / 7, WHTM)
    G_ = g.done()
    # блик: маленький кружок чуть впереди, вверх и к свету
    q = Geo()
    t0 = 0.0
    M = R_("z", 11) @ R_("x", 13)
    V = np.array([[0, r * 1.02, 0]] + [[r * 1.02 * sin(rad_(4.6)) * cos(x), r * 1.02 * cos(rad_(4.6)), r * 1.02 * sin(rad_(4.6)) * sin(x)] for x in np.linspace(0, 2 * pi, 14, endpoint=False)])
    T = np.array([[0, 1 + i, 1 + (i + 1) % 14] for i in range(14)])
    q.add(V, T, GLNT, (0, 1, 0), None, M)
    return G_, q.done()


_SG = np.load(os.path.join(DATA, "seg.npz"))


def seg_paint(n, m):
    """Краска вещи: одна или список по частям (см. prep_seg.py)."""
    if isinstance(m, (list, tuple)):
        return np.array([m[min(i, len(m) - 1)] for i in range(4)])[_SG[n]]
    return m


def calm(T, n, it, k=0.5):
    """Матрица, которая успокаивает нормали: граница тени выходит чистой."""
    from scipy.sparse import coo_matrix, diags, identity

    a, b = np.concatenate([T[:, 0], T[:, 1], T[:, 2]]), np.concatenate([T[:, 1], T[:, 2], T[:, 0]])
    A = coo_matrix((np.ones(2 * len(a)), (np.concatenate([a, b]), np.concatenate([b, a]))), (n, n)).tocsr()
    A.data[:] = 1
    d = np.asarray(A.sum(1)).ravel()
    A = diags(1 / np.maximum(d, 1)) @ A
    return (identity(n) * (1 - k) + A * k).tocsr(), it


# ------------------------------------------------------------ человек с лицом
EXPR = {
    "smile": {"mouth-corner-puller": 1.0},
    "open": {"mouth-open": 1.0},
    "sad": {"mouth-depression": 0.8},
    "press": {"mouth-compression": 1.0},
    "purse": {"mouth-pursing": 1.0},
    "part": {"mouth-parling": 1.0},
    "browup": {"eyebrows-left-up": 1.0, "eyebrows-right-up": 1.0},
    "browin": {"eyebrows-left-inner-up": 1.0, "eyebrows-right-inner-up": 1.0},
    "browdn": {"eyebrows-left-down": 1.0, "eyebrows-right-down": 1.0},
    "browL": {"eyebrows-left-extern-up": 1.0, "eyebrows-left-up": 0.5},
    "browR": {"eyebrows-right-extern-up": 1.0, "eyebrows-right-up": 0.5},
    "lid": {"eye-left-closure": 1.0, "eye-right-closure": 1.0},
    "wide": {"eye-left-opened-up": 1.0, "eye-right-opened-up": 1.0},
    "squint": {"eye-left-slit": 1.0, "eye-right-slit": 1.0},
    "nose": {"nose-left-elevation": 1.0, "nose-right-elevation": 1.0},
    "teeth": {"mouth-upward-retraction": 1.0},
    "down": {"mouth-depression-retraction": 1.0},
}
_TX = {}
LONG = {"male_elegantsuit01", "male_casualsuit01", "male_casualsuit04", "male_casualsuit05", "female_casualsuit01"}  # брюки до щиколотки


class Kto(Man):
    """look: tone=(свет, середина, тень), lips, iris, brow=(номер, цвет), lash (0…2 ряда), draw(c, lm) — рисунок поверх лица; rest — мимика покоя."""

    def __init__(s, name, V, wear=(), hair=None, look=None, rest=None, sub=1):
        s.name, s.look, s.rest = name, dict(look or {}), dict(rest or {})
        lt, md, sd = s.look.get("tone", ("ffe6cc", "f2c4a0", "bf7a72"))
        s.mskin = tone(lt, md, sd)
        s.mface = tone(lt, md, sd, tex=1)
        lp = s.look.get("lips", cmix(md, "c04a50", 0.42))
        s.mlip = mat2(cmix(lp, "ffffff", 0.16), lp, cmix(lp, "5a1a3a", 0.42), "6a2430", "ffe0d8", lp, hard=0, hiw=0.5, line=0.35)
        w = [(n, seg_paint(n, m)) for n, m in wear]
        if hair:
            w.append(hair)
        s.nwear = len(w)
        super().__init__(V, w, None, sub)
        if hair:
            i = len(w)
            q = s.parts[i]
            zj = s.sk.h[BONES["jaw"]][2]
            k = np.clip((zj - 0.03 - q[1][:, 2]) / 0.22, 0, 1) * 0.75
            wi = np.tile([BONES["head"], BONES["neck01"], BONES["spine01"], 0], (len(k), 1))
            wv = np.stack([1 - k, k * 0.5, k * 0.5, k * 0], 1)
            s.parts[i] = q[:2] + (wi, wv) + q[4:]
        # участки кожи по граням основы
        keep = np.isin(np.arange(len(F_)), np.nonzero(~s._gone(V, w)[F_].any(1) & ~SOCK)[0])
        if any(q_[0] in LONG for q_ in w):  # кожа ног под брюками: в сидячей позе колено протыкает ткань
            leg = [i for b_, i in BONES.items() if b_.startswith(("upperleg", "lowerleg"))]
            d_ = np.isin(chel.WI[np.arange(len(V)), np.argmax(chel.WV, 1)], leg) & (s.P[:, 2] > s.sk.h[BONES["foot.L"]][2] + 0.10)
            keep &= ~d_[F_].any(1)
        n, p, wi, wv, M, Q, src, F, m = s.parts[0]
        F = F_[keep]
        M, Q, src = chel.ccmat(F, len(V)) if sub else (None, F, np.arange(len(F)))
        reg = REG[keep]
        mm = np.array([s.mskin, s.mlip, MOUTHM, s.mface, s.mskin])[reg]
        s.parts[0] = (n, p, chel.WI, chel.WV, M, Q, src, F, mm)
        s.P0 = s.P if M is None else M @ s.P
        s.eyes = []
        for g, sd_ in (("helper-l-eye", -1), ("helper-r-eye", 1)):
            q = s.P[chel.grp(g)]
            c = (q.max(0) + q.min(0)) / 2
            r = (q.max(0) - q.min(0)).mean() / 2
            s.eyes.append((c, ball(s.look.get("iris", "5a7a9c"), r * s.look.get("eyek", 0.985), s.look.get("ir", 25.5)), sd_))
        # ресницы, зубы, язык — служебные куски сетки
        for g, mt, k in (("helper-l-eyelashes-2", LASH, s.look.get("lash", 1)), ("helper-r-eyelashes-2", LASH, s.look.get("lash", 1)), ("helper-l-eyelashes-1", LASH, s.look.get("lash1", 0)), ("helper-r-eyelashes-1", LASH, s.look.get("lash1", 0)), ("helper-upper-teeth", TEETHM, 9), ("helper-lower-teeth", TEETHM, 9), ("helper-tongue", TONGM, 9)):
            f = FB[GB == GN.index(g)]
            if k <= 0:
                continue
            if "lash" in g and k == 1:
                f = f[: len(f) // 2]
            s.parts.append((g, s.P, chel.WI, chel.WV, None, f, np.arange(len(f)), f, mt))
        s.tri, s.sm = [], []
        for q in s.parts:
            T, ok = chel.quads(q[5])
            g = np.concatenate([q[6], q[6]])[ok]
            m = q[8]
            s.tri.append((T[ok].astype("i4"), np.full(len(g), m) if np.isscalar(m) else np.asarray(m)[g]))
            nv = q[4].shape[0] if q[4] is not None else len(q[1])
            it = s.look.get("calm", 7) if q[0] == "кожа" else 0 if q[0].startswith(("helper", "brow")) else s.look.get("calmw", 3)
            s.sm.append(calm(s.tri[-1][0], nv, it) if it else None)
        s.memo, s.memo0 = {}, {}
        s.fur = {}

    def furry(s, name, mats, L=0.045, infl=0.02, segs=(0,), seed=1):
        """Меховая вещь: пряди по каждой клетке сетки. mats — 2–3 тона меха."""
        for i, q in enumerate(s.parts):
            if q[0] == name:
                Q, src = q[5], q[6]
                sg = _SG[name][src] if name in _SG else np.zeros(len(Q), int)
                k = np.nonzero(np.isin(sg, segs) & (Q[:, 2] != Q[:, 3]))[0]
                r = np.random.default_rng(seed)
                s.fur[i] = (Q[k], np.array(mats)[r.integers(0, len(mats), len(k))], L * r.uniform(0.7, 1.35, len(k)), r.normal(0, 0.35, (len(k), 3)), infl, np.unique(Q[k]))
        return s

    @staticmethod
    def _gone(V, w):
        de = np.zeros(len(V), bool)
        for n, _ in w:
            de[cloth(n).de] = True
        return de

    def only(s, g, fn, key):
        """Оставить от сетки g (из mesh) только место, где fn(точки в исходной позе, имя вещи) истинно: одна рука, голова…"""
        k = ("only", key)
        if k not in s.memo0:
            q = []
            for p in s.parts:
                P = p[1] if p[4] is None else p[4] @ p[1]
                q.append(np.asarray(fn(P, p[0])))
            for c, (b, gl), sd in s.eyes:
                for b_ in (b, gl):
                    q.append(np.asarray(fn(b_["V"] + c, "глаз")))
            q = np.concatenate(q)
            s.memo0[k] = q[g["T"]].all(1)
        m = s.memo0[k]
        return dict(g, T=g["T"][m], G=g["G"][m], O=g["O"][m])

    # --- рисунок лица
    def tex(s, tx):
        """Положить рисунок лица и бровей на лист tx."""
        x0, z0 = -0.085, s.P[MIRC][2] + 0.075  # левый край и верх, м
        s.fr = (x0, z0)
        fn = s.look.get("draw")

        def go(c):
            if fn:
                fn(c, s.lm)
            if s.look.get("brow"):
                s.browdraw(c)

        tx.add("лицо-" + s.name, 170, 235, go, s.look.get("tk", 5.0))

    def browdraw(s, c):
        """Бровь: рисунок волосков ложится на кожу по полоске сетки."""
        b, col = s.look["brow"][:2]
        q = cloth(b)
        a = _alpha(os.path.join(DATA, "tex", b + ".png"))
        a = cv2.resize(a, (512, 512), interpolation=cv2.INTER_AREA)
        a = np.clip(cv2.GaussianBlur(a, (0, 0), 3.2).astype("f4") * s.look.get("browk", 1.5), 0, 255 * s.look.get("browa", 0.95))
        rgb = [int(col[i : i + 2], 16) for i in (0, 2, 4)]
        im = skia.Image.fromarray(np.ascontiguousarray(np.dstack([(r * (a / 255.0)).astype("u1") for r in rgb] + [a.astype("u1")])), colorType=skia.kRGBA_8888_ColorType)
        p = q.fit(s.V) @ AX.T
        X = np.stack([(-p[:, 0] - s.fr[0]) * 1000, (s.fr[1] - p[:, 2]) * 1000], 1)
        T, ok = chel.quads(q.F)
        TT, _ = chel.quads(q.FT)
        T, TT = T[ok].ravel(), TT[ok].ravel()
        pos = [skia.Point(float(x), float(y)) for x, y in X[T]]
        uv = [skia.Point(float(u * 512), float((1 - v) * 512)) for u, v in q.T[TT]]
        vs = skia.Vertices(skia.Vertices.kTriangles_VertexMode, pos, uv, [skia.ColorWHITE] * len(pos))
        sh = im.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        c.drawVertices(vs, skia.Paint(AntiAlias=True, Shader=sh), skia.BlendMode.kModulate)

    def lm(s, v):
        """Точка сетки на рисунке лица, мм: слева направо, если смотреть человеку в лицо, и сверху вниз."""
        p = s.P[v]
        return ((-p[0] - s.fr[0]) * 1000, (s.fr[1] - p[2]) * 1000)

    def uvs(s, tx):
        k = id(tx)
        if k not in _TX.setdefault(s.name, {}):
            x, y, z, w, h = tx.r["лицо-" + s.name]
            U = [np.stack([x + np.clip((-s.P0[:, 0] - s.fr[0]) * 1000, 1, w - 1) * z, y + np.clip((s.fr[1] - s.P0[:, 2]) * 1000, 1, h - 1) * z], 1)]
            for q in s.parts[1:]:
                n = q[0]
                if True:
                    U.append(np.full(((q[4].shape[0] if q[4] is not None else len(q[1])), 2), -1.0))
            _TX[s.name][k] = U
        return _TX[s.name][k]

    # --- поза
    def expr(s, e):
        """Точки тела с мимикой: {имя из EXPR или форма: сила}."""
        if not e:
            return s.P
        V = s.V.copy()
        for n, w in e.items():
            if n in EXPR:
                for a, b in EXPR[n].items():
                    both(V, "expression/units/caucasian/" + a, b * w)
            else:
                both(V, n, w)
        return V @ AX.T

    def mesh(s, tx, R=None, e=None, gaze=(0, 0), root=None, key=None):
        if hasattr(R, "out"):
            R, root = R.R, R.root
        # сетка в позе. gaze — взгляд (вправо от зрителя, вверх), градусы; key — имя позы для повторов
        if key is not None:
            key = (id(tx), key)
            if key in s.memo:  # вместе с сеткой вернуть позу: по ней ставятся вещи в руках
                r, s.G, s.O = s.memo[key]
                return r
        R = {(BONES[k] if isinstance(k, str) else k): v for k, v in (R or {}).items()}
        ee = dict(s.rest)
        for k, v in (e or {}).items():
            ee[k] = v
        P = s.expr({k: v for k, v in ee.items() if v})
        G, O = s.sk.fk(R, root)
        O = O + np.array([0, 0, -s.low])
        s.G, s.O = G, O
        U = s.uvs(tx)
        V_, N_, U_, T_2, G_, O_, k0 = [], [], [], [], [], [], 0
        for i, (n, p, wi, wv, M, Q, src, F, m) in enumerate(s.parts):
            if len(p) == len(P):
                p = P
            v = np.empty_like(p)
            _skin(p, wi, wv, G, O, v)
            if M is not None:
                v = M @ v
            T, g = s.tri[i]
            N = np.empty_like(v)
            _nrm(v, T, N)
            if s.sm[i] is not None:
                A, it = s.sm[i]
                for _ in range(it):
                    N = A @ N
                N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
            if i in s.fur:
                Q, fm, L, rn, infl, uq = s.fur[i]
                v[uq] += N[uq] * infl
                c = v[Q].mean(1)
                n_ = N[Q].mean(1)
                n_ /= np.linalg.norm(n_, axis=1, keepdims=True) + 1e-9
                dn = np.array([0, 0, -1.0]) + rn * 0.6
                dn = dn - n_ * (dn * n_).sum(1, keepdims=True)
                dn /= np.linalg.norm(dn, axis=1, keepdims=True) + 1e-9
                sd = np.cross(n_, dn)
                w = np.linalg.norm(v[Q[:, 0]] - v[Q[:, 2]], axis=1)[:, None] * 0.62
                b0, b1 = c - sd * w - dn * w * 0.35, c + sd * w - dn * w * 0.35
                t = c + dn * L[:, None] + n_ * (L[:, None] * 0.42)
                m_ = c + n_ * (L[:, None] * 0.30)
                m0 = len(c)
                fv = np.concatenate([b0, b1, t, m_])
                a = np.arange(m0)
                fT = np.concatenate([np.stack([a, m_ * 0 + 0, a], 1).astype("i4")[:0], np.stack([a, 3 * m0 + a, 2 * m0 + a], 1), np.stack([3 * m0 + a, m0 + a, 2 * m0 + a], 1), np.stack([a, m0 + a, 3 * m0 + a], 1)]) if False else np.concatenate([np.stack([a, 3 * m0 + a, 2 * m0 + a], 1), np.stack([3 * m0 + a, m0 + a, 2 * m0 + a], 1), np.stack([a, m0 + a, 3 * m0 + a], 1)])
                fN = np.concatenate([n_ - sd * 0.5, n_ + sd * 0.5, n_ + dn * 0.7, n_])
                fN /= np.linalg.norm(fN, axis=1, keepdims=True)
                V_.append(fv)
                N_.append(fN)
                U_.append(np.full((len(fv), 2), -1.0))
                T_2.append(fT.astype("i4") + k0)
                G_.append(np.concatenate([fm, fm, fm]))
                O_.append(np.full(len(fT), i + 1))
                k0 += len(fv)
            V_.append(v)
            N_.append(N)
            U_.append(U[i])
            T_2.append(T + k0)
            G_.append(g)
            O_.append(np.full(len(g), i + 1))
            k0 += len(v)
        h = BONES["head"]
        for c, (b, gl), sd in s.eyes:
            q = G[h] @ c + O[h]
            A = np.eye(4)
            A[:3, :3] = G[h]
            A[:3, 3] = q
            for j, (b_, M_) in enumerate(((b, A @ R_("z", gaze[0]) @ R_("x", gaze[1])), (gl, A @ R_("z", gaze[0] * 0.7) @ R_("x", gaze[1] * 0.7)))):
                V_.append(b_["V"] @ M_[:3, :3].T + M_[:3, 3])
                N_.append(b_["N"] @ M_[:3, :3].T)
                U_.append(b_["U"])
                T_2.append(b_["T"] + k0)
                G_.append(b_["G"])
                O_.append(np.full(len(b_["T"]), 60 + j))
                k0 += len(b_["V"])
        r = dict(V=np.concatenate(V_), N=np.concatenate(N_), U=np.concatenate(U_), T=np.concatenate(T_2).astype("i4"), G=np.concatenate(G_), O=np.concatenate(O_))
        if key is not None:
            if len(s.memo) > 16:
                s.memo.pop(next(iter(s.memo)))
            s.memo[key] = r, s.G, s.O
        return r


MIRC = 5063  # переносица


def _alpha(f):
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED)
    return a[..., 3] if a.ndim == 3 and a.shape[2] == 4 else 255 - cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
