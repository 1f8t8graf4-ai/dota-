"""Миша в 3D в стиле танка (25.12; Андрей: «их можно в 3D сделать с руками нормальными, пальцами — по-нормальному»).

Основа — стилизованное мужское тело и глаза из Blender Studio Human Base Meshes v1.4.1 (CC0),
кисти — та же заготовка CC0 с позами пальцев, что у руки с домиком (nachala/nabor/pod/mesh).
Рендер — podpis3d/r3.py: плоские тона, одна чёткая тень, линии на гранях, туман.
Лицо: голова и глаза объёмные, брови, щетина, губы и рот нарисованы краской поверх головы (как у кукол «Чаушеску»).
Скелет: плечо → локоть → запястье (две кости, IK), шея → голова, челюсть.

python misha3d.py <папка сеток npz> <выход.png> [кадр]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'podpis3d'))
from base import *          # Geo, mat, View, Shot, …
from look1 import vnorm, halton, eye_mats, load
from math import sqrt, radians

POD = os.environ['POD']

# ---------------- краски (как в nightB: тёплый свет, холодная лиловая тень)
SKIN = mat('f6c7a0', 'e7a982', '8e6378', '4a2431', 'fff0e0', 'c4848f', hard=1, line=0.75, hiw=0.45)
FACE = mat('f6c7a0', 'e7a982', '8e6378', '4a2431', 'fff0e0', 'c4848f', hard=1, line=0.75, hiw=0.45, tex=1)
SHIRT = mat('f6f7fb', 'e2e5f0', '8c8fb6', '373a5a', 'ffffff', 'b5b9d8', hard=1, line=0.8, hiw=0.6)
BTN = mat('d9dbe6', 'b9bccb', '6d7090', '2c2e44', 'ffffff', 'a9acc4', hard=0, line=0.5, hiw=0.4)
TABLE = mat('3b2a3d', '2a1d2e', '140c18', '07040a', '9a7aa6', '4a3458', hard=1, line=0.6, hiw=0.7)
LEATH = mat('4a2a52', '38203f', '1c0f22', '0c0610', '8f6aa0', '553063', hard=1, line=0.9, hiw=0.5)
BRASS = mat('ffd98a', 'e0a64a', '8a5428', '4a2a14', 'fff4c8', 'ffbf60', hard=0, line=0.5, hiw=0.9)
LAMPW = mat('fffbea', 'fff1c0', 'fff1c0', 'b08040', 'ffffff', 'ffffff', emit=1, line=0, hiw=0)
GLASSM = mat('d8ecff', 'b8d4f0', '6f86b0', '2c3a5c', 'ffffff', 'a8c8f0', hard=0, line=0.7, hiw=1.0)
WHISKY = mat('ffbe5c', 'e08a2a', '8a3f1c', '4a1e0c', 'ffe2a0', 'ffa040', hard=0, line=0.3, hiw=0.9)
ICE = mat('f4fbff', 'dcecfa', '9ab4d6', '5a7096', 'ffffff', 'cfe4ff', hard=0, line=0.5, hiw=1.0)
NAILM = mat('ffe0cc', 'f2c2aa', 'b48a96', '6a4450', 'ffffff', 'f2c2aa', hard=0, line=0.4)

# ---------------- суставы тела (левая рука +x; правая — зеркально)
S0 = np.array([0.185, 0.045, 1.375])     # плечо
E0 = np.array([0.320, 0.070, 1.150])     # локоть
W0 = np.array([0.400, 0.050, 0.947])     # запястье
F0 = np.array([0.400, 0.015, 0.720])     # кончики пальцев
NECK = np.array([0.0, 0.01, 1.47])
JAW = np.array([0.0, 0.015, 1.585])      # ось челюсти (у ушей)


def seg_dist(p, a, b):
    ab = b - a
    t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
    return np.linalg.norm(p - (a + t[:, None] * ab), axis=1), t


def rot_between(a, b):
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b)
    v = np.cross(a, b); c = float(a @ b)
    if np.linalg.norm(v) < 1e-9:
        return np.eye(3)
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + vx + vx @ vx * (1 / (1 + c))


def rx(a):
    c, s = cos(a), sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rz(a):
    c, s = cos(a), sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def ik2(S, T, L1, L2, pole):
    """две кости: где локоть, чтобы кисть пришла в T; локоть смотрит в сторону pole"""
    d = T - S
    D = min(np.linalg.norm(d), (L1 + L2) * 0.999)
    u = d / np.linalg.norm(d)
    a = (L1 * L1 - L2 * L2 + D * D) / (2 * D)
    h = sqrt(max(L1 * L1 - a * a, 0))
    pdir = pole - u * (pole @ u)
    pdir /= np.linalg.norm(pdir)
    return S + u * a + pdir * h, S + u * D


def eye_mats2(v, t, fwd=np.array([0, -1.0, 0])):
    c = v.mean(0)
    cen = (v[t[:, 0]] + v[t[:, 1]] + v[t[:, 2]]) / 3 - c
    cos_ = (cen @ fwd) / np.maximum(np.linalg.norm(cen, axis=1), 1e-9)
    return np.where(cos_ > 0.955, PUP2, np.where(cos_ > 0.835, IRIS2, SCL2))


SCL2 = mat('f2eee9', 'e2ddd8', '9a93ac', '3a3448', 'ffffff', 'c9c6dc', hard=0, line=0.6, hiw=0.9)
IRIS2 = mat('6e4a33', '4f3222', '2a1a16', '120a0a', 'c9a184', '6b4a36', hard=0, line=0, hiw=0)
PUP2 = mat('161016', '0c0a0e', '060508', '000000', '6e6a7e', '141016', hard=0, line=0, hiw=0)


# ---------------- тело Миши
def body(d):
    v, t = load(d, 'GEO-body_male_stylized')
    off = np.array([-(v[:, 0].min() + v[:, 0].max()) / 2, -(v[:, 1].min() + v[:, 1].max()) / 2, -v[:, 2].min()])
    v = v + off
    eyes = []
    for nm in ('GEO-body_male_stylized.eye.L', 'GEO-body_male_stylized.eye.R'):
        ve, te = load(d, nm)
        eyes.append((ve + off, te))
    # лепка: Миша плотнее и шире — плечи, грудь, живот, шея, челюсть, надбровья
    x, y, z = v[:, 0], v[:, 1], v[:, 2]
    tor = np.clip((z - 0.86) / 0.12, 0, 1) * np.clip((1.47 - z) / 0.08, 0, 1)
    v[:, 0] *= 1 + 0.13 * tor
    belly = np.exp(-((z - 1.05) / 0.12) ** 2) * (y < 0)
    v[:, 1] -= 0.035 * belly * np.clip(1 - np.abs(x) / 0.2, 0, 1)
    chest = np.exp(-((z - 1.27) / 0.09) ** 2) * (y < 0)
    v[:, 1] -= 0.015 * chest * np.clip(1 - np.abs(x) / 0.22, 0, 1)
    nk = np.exp(-((z - 1.49) / 0.04) ** 2)
    v[:, 0] *= 1 + 0.18 * nk
    v[:, 1] *= 1 + 0.12 * nk
    jaw = np.clip((1.585 - z) / 0.05, 0, 1) * np.clip((z - 1.49) / 0.03, 0, 1)
    v[:, 0] *= 1 + 0.11 * jaw
    v[:, 1] -= 0.006 * jaw * (y < -0.05)
    head = np.clip((z - 1.50) / 0.04, 0, 1)
    v[:, 0] *= 1 + 0.04 * head
    brow = np.exp(-((z - 1.665) / 0.012) ** 2) * (y < -0.08) * np.clip(1 - np.abs(x) / 0.09, 0, 1)
    v[:, 1] -= 0.007 * brow
    # губы сетки сглаживаем: рот только нарисованный (как у кукол)
    lipz = (v[:, 2] > 1.536) & (v[:, 2] < 1.582) & (np.abs(v[:, 0]) < 0.05)
    outer = lipz & (v[:, 1] < -0.112)
    tt = np.clip((v[:, 2] - 1.532) / (1.582 - 1.532), 0, 1)
    yflat = -0.1196 + (-0.1300 + 0.1196) * tt ** 1.6 - 0.004 * np.sin(np.pi * tt)
    wx = np.clip(1 - (np.abs(v[:, 0]) / 0.05) ** 2, 0, 1)
    v[outer, 1] = v[outer, 1] * (1 - wx[outer]) + yflat[outer] * wx[outer]
    # ноги под столом не нужны
    keep = np.all(v[t][:, :, 2] > 0.62, axis=1)
    t = t[keep]
    return v, t, eyes


def weights(v):
    """веса костей: тело, плечо, предплечье, кисть (обе руки), голова, челюсть"""
    n = len(v)
    W = {}
    for side, sx in (('L', 1), ('R', -1)):
        S, E, Wr, F = (p * [sx, 1, 1] for p in (S0, E0, W0, F0))
        du, tu = seg_dist(v, S, E)
        df, tf = seg_dist(v, E, Wr)
        dh, th = seg_dist(v, Wr, F)
        cap = lambda dd, r: np.maximum(dd - r, 0.002)
        W['u' + side] = np.exp(-cap(du, 0.052) / 0.014)
        W['f' + side] = np.exp(-cap(df, 0.044) / 0.014)
        W['h' + side] = np.exp(-cap(dh, 0.036) / 0.014)
    dt, _ = seg_dist(v, np.array([0, 0, 0.85]), np.array([0, 0, 1.40]))
    W['t'] = np.exp(-np.maximum(dt - 0.15, 0.002) / 0.014)
    side = np.abs(v[:, 0]) < 0.17
    for k in list(W):
        if k[0] in 'ufh':
            W[k] *= np.where(side & (v[:, 2] > 1.0), 0.15, 1.0)
    tot = sum(W.values()) + 1e-12
    for k in W:
        W[k] /= tot
    head = np.clip((v[:, 2] - 1.45) / 0.07, 0, 1)
    head = head * head * (3 - 2 * head)
    for k in W:
        W[k] *= 1 - head
    W['head'] = head
    return W


def pose_body(v, W, P):
    """P: цели запястий, наклон головы, челюсть. Возвращает вершины и место кистей"""
    out = v * W['t'][:, None]
    hands = {}
    for side, sx in (('L', 1), ('R', -1)):
        S, E, Wr = (p * [sx, 1, 1] for p in (S0, E0, W0))
        L1, L2 = np.linalg.norm(E - S), np.linalg.norm(Wr - E)
        T = P['wrist' + side]
        E1, W1 = ik2(S, T, L1, L2, P['pole' + side])
        Ru = rot_between(E - S, E1 - S)
        Rf = rot_between(Ru @ (Wr - E), W1 - E1) @ Ru
        out += W['u' + side][:, None] * ((v - S) @ Ru.T + S)
        out += W['f' + side][:, None] * ((v - E) @ Rf.T + E1)
        # кисть тела прячем: стягиваем к запястью внутри манжеты
        out += W['h' + side][:, None] * (((v - Wr) * 0.12) @ Rf.T + W1)
        hands[side] = (W1, Rf, E1)
    Rh = rz(radians(P.get('yaw', 0))) @ rx(radians(P.get('nod', 0)))
    hv = (v - NECK) @ Rh.T + NECK
    # челюсть: нижняя часть лица чуть опускается
    jw = np.clip((1.556 - v[:, 2]) / 0.02, 0, 1) * np.clip((v[:, 2] - 1.47) / 0.02, 0, 1) * (v[:, 1] < 0.03)
    Rj = rx(radians(P.get('jaw', 0)))
    jv = (v - JAW) @ Rj.T + JAW
    hv = hv * (1 - jw[:, None]) + ((jv - NECK) @ Rh.T + NECK) * jw[:, None]
    out += W['head'][:, None] * hv
    return out, hands, Rh


# ---------------- краска на голове: брови, щетина, губы, рот
UVX, UVZ, UVS, AT = -0.16, 1.82, 2048 / 0.32, 2048


def uv_of(p):
    return np.stack([(p[:, 0] - UVX) * UVS, (UVZ - p[:, 2]) * UVS], 1)


def face_atlas(P, eyeL, eyeR):
    a = np.zeros((AT, AT, 4), 'u1')
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    X = lambda x: (x - UVX) * UVS
    Z = lambda z: (UVZ - z) * UVS
    q = rnd(5)
    # щетина по линии бороды: челюсть, подбородок, усы; скулы чистые
    stub = skia.Path()
    pts = [(-0.120, 1.590), (-0.100, 1.573), (-0.072, 1.566), (-0.047, 1.573), (-0.022, 1.579), (0.0, 1.580), (0.022, 1.579), (0.047, 1.573),
           (0.072, 1.566), (0.100, 1.573), (0.120, 1.590), (0.124, 1.560), (0.104, 1.530), (0.068, 1.511), (0.022, 1.502), (-0.022, 1.502),
           (-0.068, 1.511), (-0.104, 1.530), (-0.124, 1.560)]
    stub.moveTo(X(pts[0][0]), Z(pts[0][1]))
    for i in range(1, len(pts) + 1):
        x0, z0 = pts[i - 1]; x1, z1 = pts[i % len(pts)]
        stub.quadTo(X(x0), Z(z0), X((x0 + x1) / 2), Z((z0 + z1) / 2))
    stub.close()
    p = skia.Paint(AntiAlias=True, Color=skia.Color(70, 52, 78, 92))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 34))
    c.drawPath(stub, p)
    c.save(); c.clipPath(stub, doAntiAlias=True)
    for _ in range(7000):
        x, zz = q.uniform(-0.125, 0.125), q.uniform(1.50, 1.595)
        c.drawCircle(X(x), Z(zz), q.uniform(1.3, 2.4), skia.Paint(AntiAlias=True, Color=skia.Color(48, 34, 46, int(q.uniform(60, 130)))))
    c.restore()
    # брови: толстые, тёмные, к вискам тоньше
    br = P.get('brow', 0.0)
    for e, sgn in ((eyeL, 1), (eyeR, -1)):
        x0, z0 = e[0], e[2] + 0.030 + 0.006 * br
        path = skia.Path()
        inner = (x0 - sgn * 0.030, z0 - 0.002 - 0.004 * P.get('frown', 0))
        top = (x0 + sgn * 0.004, z0 + 0.008)
        outer = (x0 + sgn * 0.036, z0 - 0.004)
        low = (x0 - sgn * 0.002, z0 - 0.004)
        path.moveTo(X(inner[0]), Z(inner[1] + 0.006))
        path.quadTo(X(top[0]), Z(top[1] + 0.004), X(outer[0]), Z(outer[1]))
        path.quadTo(X(low[0]), Z(low[1]), X(inner[0]), Z(inner[1] - 0.004))
        path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color(44, 28, 34, 245)))
    # рот: улыбка; открыт — тёмная щель с зубами
    op = P.get('open', 0.0)
    sm_ = P.get('smile', 0.6)
    mz, mw = 1.560, 0.029 + 0.006 * sm_
    up = 0.010 * sm_
    path = skia.Path()
    path.moveTo(X(-mw), Z(mz + up))
    path.cubicTo(X(-mw * 0.4), Z(mz - 0.002 + up * 0.2), X(mw * 0.4), Z(mz - 0.002 + up * 0.2), X(mw), Z(mz + up))
    if op > 0.02:
        path.cubicTo(X(mw * 0.5), Z(mz - 0.008 - 0.016 * op), X(-mw * 0.5), Z(mz - 0.008 - 0.016 * op), X(-mw), Z(mz + up))
        path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color(70, 24, 34, 255)))
        c.save(); c.clipPath(path, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(X(-mw), Z(mz + 0.02), X(mw), Z(mz - 0.0035)), skia.Paint(AntiAlias=True, Color=skia.Color(250, 246, 240, 255)))
        c.restore()
    line = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color(86, 34, 44, 235))
    lp = skia.Path()
    lp.moveTo(X(-mw), Z(mz + up))
    lp.cubicTo(X(-mw * 0.4), Z(mz - 0.002 + up * 0.2), X(mw * 0.4), Z(mz - 0.002 + up * 0.2), X(mw), Z(mz + up))
    c.drawPath(lp, line)
    # ямочки в уголках и нижняя губа
    for sgn in (-1, 1):
        dp = skia.Path()
        dp.moveTo(X(sgn * (mw + 0.002)), Z(mz + up + 0.004))
        dp.quadTo(X(sgn * (mw + 0.007)), Z(mz + up - 0.002), X(sgn * (mw + 0.003)), Z(mz + up - 0.007))
        c.drawPath(dp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color(120, 60, 70, 170)))
    s.flushAndSubmit()
    f = a[..., 3:].astype('f4') / 255
    a[..., :3] = np.clip(a[..., :3] / np.maximum(f, 1e-3), 0, 255)
    return a


# ---------------- кисти из набора
def hand_mesh(name, left):
    z = np.load(f'{POD}/mesh/{name}.npz')
    v, t, g = z['v'].astype('f8'), z['t'].astype('i4'), z['g']
    keep = np.all(v[t][:, :, 1] > -0.045, axis=1)       # предплечье набора отрезаем у манжеты
    t, g = t[keep], g[keep]
    if left:
        v = v * [-1, 1, 1]
        t = t[:, ::-1]
    return v, t, np.where(g == 0, SKIN, NAILM)


def place_hand(v, W1, Rf, side, roll=0.0, k=1.12):
    """кисть: Y кисти — вдоль предплечья, Z — тыл ладони кверху"""
    y = Rf @ (W0 - E0) * [1 if side == 'L' else -1, 1, 1]
    y = y / np.linalg.norm(y)
    zz = np.array([0, 0, 1.0]) - y * y[2]
    zz /= np.linalg.norm(zz)
    xx = np.cross(y, zz)
    M = np.stack([xx, y, zz], 1) @ rz(radians(roll)) if False else np.stack([xx, y, zz], 1)
    R = M @ np.array([[cos(radians(roll)), 0, sin(radians(roll))], [0, 1, 0], [-sin(radians(roll)), 0, cos(radians(roll))]])
    return (v * k) @ R.T + W1, R


# ---------------- сцена VIP
def vip(g):
    g.o = 60
    g.box((0, -0.40, 1.01), (1.9, 0.78, 0.045), TABLE, ch=0.01)
    # стёганая стена: ромбы-подушки, пуговицы в узлах
    g.o = 61
    y0, cs = 0.55, 0.16
    for i in range(-10, 11):
        for j in range(0, 12):
            cx, cz = i * cs + (cs / 2 if j % 2 else 0), 0.95 + j * cs * 0.5 * 1.15
            P4 = [(cx - cs / 2, y0, cz), (cx, y0, cz + cs * 0.575), (cx + cs / 2, y0, cz), (cx, y0, cz - cs * 0.575)]
            ctr = (cx, y0 - 0.035, cz)
            for k in range(4):
                g.face([P4[k], P4[(k + 1) % 4], ctr], LEATH)
            g.box((cx, y0 - 0.004, cz + cs * 0.575), (0.010, 0.008, 0.010), BRASS)
    # круглая лампа за спиной (как в главе 01)
    g.o = 62
    M = T_(-0.42, y0 - 0.05, 1.78) @ R_('x', 90)
    g.lathe([(0.0, 0.0), (0.16, 0.0), (0.18, 0.02), (0.18, 0.05)], BRASS, M, 32)
    g.lathe([(0.15, 0.021), (0.0, 0.021)], LAMPW, M, 32)
    # стакан виски со льдом
    g.o = 63
    Mg = T_(-0.36, -0.36, 1.032)
    g.lathe([(0.0, 0.0), (0.036, 0.0), (0.040, 0.006), (0.044, 0.085), (0.040, 0.085), (0.036, 0.012), (0.0, 0.012)], GLASSM, Mg, 20)
    g.lathe([(0.0, 0.013), (0.035, 0.013), (0.038, 0.050), (0.0, 0.050)], WHISKY, Mg, 20)
    g.box((-0.367, -0.355, 1.075), (0.03, 0.03, 0.028), ICE, M=R_('z', 20) if False else None, ch=0.004)
    g.box((-0.345, -0.37, 1.082), (0.026, 0.026, 0.024), ICE, ch=0.004)
    # бутылка
    g.o = 64
    g.lathe([(0.0, 0.0), (0.045, 0.0), (0.048, 0.01), (0.048, 0.19), (0.026, 0.25), (0.016, 0.27), (0.016, 0.32), (0.0, 0.32)], GLASSM, T_(0.52, -0.30, 1.032), 18)
    g.lathe([(0.0, 0.004), (0.044, 0.004), (0.045, 0.15), (0.0, 0.15)], WHISKY, T_(0.52, -0.30, 1.032), 18)


def build(d, P):
    v, t, eyes = body(d)
    W = weights(v)
    pv, hands, Rh = pose_body(v, W, P)
    g = Geo()
    # материал: голова (краска), кожа шеи и выреза, остальное — рубашка
    c = pv[t].mean(1)
    rest = v[t].mean(1)
    zz, xx, yy = rest[:, 2], rest[:, 0], rest[:, 1]
    vneck = (zz > 1.385) & (yy < 0) & (np.abs(xx) < 0.012 + 0.36 * (zz - 1.385))
    skin = (zz > 1.47) | vneck
    headt = zz > 1.505
    G = np.where(headt, FACE, np.where(skin, SKIN, SHIRT))
    U = np.full((len(pv), 2), -1.0)
    hv = np.unique(t[headt])
    U[hv] = uv_of(v[hv])       # краска по голове в покое — движется вместе с ней
    g.o = 1
    g.add(pv, t, G, vnorm(pv, t), U)
    # глаза: поворот с головой + взгляд
    look = P.get('look', (0.0, 0.0))
    for k, (ve, te) in enumerate(eyes):
        cen = ve.mean(0)
        R = rz(radians(look[0])) @ rx(radians(look[1]))
        ve2 = (ve - cen) @ R.T + cen
        ve2 = (ve2 - NECK) @ Rh.T + NECK
        g.o = 2 + k
        g.add(ve2, te, eye_mats2(ve, te), vnorm(ve2, te))
        # веки: оболочка чуть больше глаза; верхнее прикрывает треть, нижнее — краешек
        r = np.linalg.norm(ve - cen, axis=1).max()
        lv = (ve - cen) * 1.075 + cen
        cc = lv[te].mean(1) - cen
        upn, fwd = cc[:, 2] / r, -cc[:, 1] / r
        lid = P.get('lid', 0.20)
        sel = ((upn > lid - 0.10 * cc[:, 0] / r * (1 if k == 0 else -1)) | (upn < -0.52)) & (fwd > -0.25)
        lv = (lv - NECK) @ Rh.T + NECK
        g.o = 20 + k
        g.add(lv, te[sel], SKIN, vnorm(lv, te))
    # воротник: стойка вокруг шеи (спереди открыта) и отложенные концы на груди
    g.o = 5
    surf = pv[(pv[:, 2] > 1.30) & (pv[:, 2] < 1.52) & (pv[:, 1] < 0.12)]
    def front(x, z, out=0.006):
        m = (np.abs(surf[:, 0] - x) < 0.012) & (np.abs(surf[:, 2] - z) < 0.012)
        return np.array([x, (surf[m, 1].min() if m.any() else -0.12) - out, z])
    nk = pv[(np.abs(pv[:, 2] - 1.465) < 0.01)]
    rx_, ry_ = np.abs(nk[:, 0]).max() + 0.012, (nk[:, 1].max() - nk[:, 1].min()) / 2 + 0.012
    cy_ = (nk[:, 1].max() + nk[:, 1].min()) / 2
    A, B = [], []
    for a in np.linspace(radians(-145), radians(145), 25):
        A.append((sin(a) * rx_, cy_ + cos(a) * ry_, 1.452))
        B.append((sin(a) * (rx_ + 0.016), cy_ + cos(a) * (ry_ + 0.016), 1.490))
    for i in range(len(A) - 1):
        g.face([A[i], A[i + 1], B[i + 1], B[i]], SHIRT)
        g.face([B[i], B[i + 1], A[i + 1], A[i]], SHIRT)
    for sgn in (-1, 1):
        top_in = np.array([sgn * sin(radians(145)) * (rx_ + 0.016), cy_ + cos(radians(145)) * (ry_ + 0.016), 1.488])
        pts = [top_in, front(sgn * 0.075, 1.455, 0.012), front(sgn * 0.060, 1.395, 0.010), front(sgn * 0.016, 1.400, 0.008)]
        g.face(pts if sgn > 0 else pts[::-1], SHIRT)
        g.face(pts[::-1] if sgn > 0 else pts, SHIRT)
    for k, zb in enumerate((1.33, 1.24, 1.15, 1.06)):
        yb = front(0.0, zb, 0.0)[1] if 1.30 < zb else -0.157 - 0.035 * np.exp(-((zb - 1.05) / 0.12) ** 2)
        g.lathe([(0.0, 0.0), (0.0075, 0.0), (0.0075, 0.0025), (0.0, 0.0035)], BTN, T_(0.0, yb - 0.001, zb) @ R_('x', 90), 14)
    for side in ('L', 'R'):
        W1, Rf, E1 = hands[side]
        dirf = (W1 - E1) / np.linalg.norm(W1 - E1)
        P0, P1 = W1 - dirf * 0.06, W1 + dirf * 0.004
        g.tube([P0, P1], 0.043, SHIRT, 14)
    # кисти
    for side, name, roll in (('L', P.get('handL', 'relax'), P.get('rollL', 0)), ('R', P.get('handR', 'press'), P.get('rollR', 0))):
        hv_, ht_, hg_ = hand_mesh(name, side == 'L')
        W1, Rf, E1 = hands[side]
        dirf = (W1 - E1) / np.linalg.norm(W1 - E1)
        y = dirf
        zz_ = np.array([0, 0, 1.0]) - y * y[2]
        zz_ /= np.linalg.norm(zz_)
        xx_ = np.cross(y, zz_)
        R = np.stack([xx_, y, zz_], 1)
        a = radians(roll)
        R = R @ np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
        hw = (hv_ * 1.32) @ R.T + W1 + dirf * 0.006
        g.o = 10 + (side == 'R')
        g.add(hw, ht_, hg_, vnorm(hw, ht_))
    vip(g)
    return g.done(), face_atlas(P, eyes[0][0].mean(0), eyes[1][0].mean(0))


POSE = dict(wristL=np.array([0.11, -0.30, 1.075]), wristR=np.array([-0.13, -0.31, 1.075]),
            poleL=np.array([1.0, 0.6, -0.6]), poleR=np.array([-1.0, 0.6, -0.6]),
            yaw=-6, nod=4, smile=1.0, open=0.55, look=(-6, -2), handL='open2', handR='relax', rollL=6, rollR=-8, jaw=1.5)


def render(sc, atlas, out, E=(0.34, -1.30, 1.50), at=(0.0, -0.08, 1.38), fov=31, W_=720, H_=1280, n=6):
    s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=atlas, GT=np.full((64, 64, 3), (40, 28, 52), 'u1'),
             gt=np.array([-20.0, 20.0, 64 / 40.0]), SK=np.full((64, 64, 3), (30, 20, 40), 'u1'), sk=np.array([180.0, 90.0, 64 / 360.0]),
             fog=np.array([34, 22, 46, 4.0, 30.0]))
    s.update(T=sc['T'], G=sc['G'], O=sc['O'], U=sc['U'])
    sh = Shot(W_, H_, 2048)
    L = np.array([-0.55, -0.62, 0.56])
    lamp = np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0])
    acc = np.zeros((H_, W_, 4), 'u4')
    for i in range(n):
        im = sh.go(View(E, at, fov, W_, H_), sc['V'], sc['N'], s, L, np.array([0, -0.1, 1.2]), 1.4, None, None,
                   (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, (0, 0, 0, 0))
        acc += im
    im = ((acc + n // 2) // n).astype('u1')[..., :3]
    cv2.imwrite(out, im)
    return im


if __name__ == '__main__':
    sc, atlas = build(sys.argv[1], POSE)
    a = render(sc, atlas, sys.argv[2])
    b = render(sc, atlas, sys.argv[2].replace('.png', '_face.png'), E=(0.16, -0.62, 1.62), at=(0.0, -0.02, 1.60), fov=26, W_=720, H_=900)
    print('ok', len(sc['T']), 'граней')
