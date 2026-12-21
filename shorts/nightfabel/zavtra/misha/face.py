"""Черты лица векторами в плоскости анфаса, натянутые на объём головы.

Координаты анфаса: x вправо по кадру (у героя это левая сторона лица), y вниз,
глаза на y = 0, рот около 66, низ подбородка 118. Каждая черта задана кривыми Безье,
каждая точка кладётся на поверхность head.surf и поворачивается вместе с головой.
"""

import numpy as np
import skia
from rig import col4, mix, gauss, smooth


def bez(spec, n=10):
    """Кривые как в коде Вадима: старт (x, y), дальше (x, y) — отрезок,
    (x1, y1, x2, y2, x, y) — кубическая кривая. Возвращает точки (k, 2)."""
    pts = [np.array(spec[0], float)]
    cur = pts[0]
    for q in spec[1:]:
        if len(q) == 2:
            nxt = np.array(q, float)
            for t in np.linspace(0, 1, 4)[1:]:
                pts.append(cur + (nxt - cur) * t)
            cur = nxt
        else:
            p1, p2, p3 = np.array(q[0:2]), np.array(q[2:4]), np.array(q[4:6])
            for t in np.linspace(0, 1, n + 1)[1:]:
                u = 1 - t
                pts.append(u ** 3 * cur + 3 * u * u * t * p1 + 3 * u * t * t * p2 + t ** 3 * p3)
            cur = p3
    return np.array(pts)


class Mapper:
    """Из анфаса головы — в кадр."""

    def __init__(self, head, part, cam, expr):
        self.h, self.part, self.cam, self.e = head, part, cam, expr

    def __call__(self, xy, lift=0.6):
        xy = np.asarray(xy, float)
        P = self.h.surf(xy[:, 0], xy[:, 1], self.e)
        P[:, 2] += lift
        W = self.part.world(P)
        S = self.cam.proj(W)
        return S[:, :2]

    def scale(self):
        """Пикселей на единицу у лица — для толщины линий."""
        a = self(np.array([[0, 0], [10, 0], [0, 10]]))
        return float(np.linalg.norm(a[2] - a[0])) / 10


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*map(float, pts[0]))
    for q in pts[1:]:
        p.lineTo(*map(float, q))
    if close:
        p.close()
    return p


def fillp(c, pts, color, a=1.0):
    c.drawPath(poly(pts), skia.Paint(AntiAlias=True, Color4f=col4(color, a)))


def strokep(c, pts, color, w, a=1.0, cap=True):
    p = skia.Paint(AntiAlias=True, Color4f=col4(color, a), Style=skia.Paint.kStroke_Style, StrokeWidth=float(w))
    if cap:
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(poly(pts, False), p)


def ribbon(pts, w0, w1, wm=None):
    """Мазок переменной толщины вдоль линии (как кисть): от w0 к w1 через wm."""
    pts = np.asarray(pts, float)
    n = len(pts)
    t = np.linspace(0, 1, n)
    if wm is None:
        w = w0 + (w1 - w0) * t
    else:
        w = np.where(t < 0.5, w0 + (wm - w0) * t * 2, wm + (w1 - wm) * (t - 0.5) * 2)
    d = np.gradient(pts, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    left = pts + nrm * w[:, None] / 2
    right = pts - nrm * w[:, None] / 2
    return np.concatenate([left, right[::-1]])


# ---------- выражения ----------

NEUTRAL = dict(blink=0, open=1.0, squint=0, gx=0, gy=0, brow_in=0, brow_out=0, brow_l=0, brow_r=0,
               smile=0, smirk=0, frown=0, jaw=0, press=0, sneer=0, teeth=0)


def expr(**kw):
    e = dict(NEUTRAL)
    e.update(kw)
    return e


# ---------- глаз ----------

def eye_shapes(e, side, look):
    """Глаз в анфасе вокруг своего центра. side = +1 — правый по кадру."""
    op = max(0.0, e["open"] * (1 - e["blink"]))
    sq = e["squint"] + 0.3 * e["smile"]
    up = look.get("lid", 6.6) * op * (1 - 0.5 * min(sq, 1.2))
    lo = look.get("lower", 4.6) * (1 - 0.75 * min(sq, 1.0)) * min(1, 0.4 + op)
    ew = look.get("ew", 1.0)
    w0, w1 = -15.5 * ew, 17.5 * ew  # внутренний и внешний угол
    tilt = look.get("tilt", -1.0)
    upper = bez([(w0, 1.2), (w0 + 6, -up * 1.05, w1 - 12, -up * 1.15, w1, tilt)], 14)
    lower = bez([(w1, tilt), (w1 - 8, lo * 1.05, w0 + 8, lo * 1.0, w0, 1.2)], 14)
    if side < 0:
        upper = upper * [-1, 1]
        lower = lower * [-1, 1]
    return upper, lower, up, lo


def draw_eye(c, M, e, side, look, pal):
    cx, cy = side * look.get("ex", 31), look.get("ey", 0)
    upper, lower, up, lo = eye_shapes(e, side, look)
    off = np.array([cx, cy])
    s = M.scale()
    U = M(upper + off)
    Lw = M(lower + off)
    # веко над глазом — тень глазницы
    crease = upper * [1, 1.0] + [0, -4.6 - 1.2 * up / 6.6]
    lid_area = np.concatenate([M(upper + off), M((crease + off)[::-1])])
    fillp(c, lid_area, pal["socket"], 0.42)
    if up > 0.7:
        white = np.concatenate([U, Lw])
        fillp(c, white, pal["white"])
        clip = poly(white)
        c.save()
        c.clipPath(clip, doAntiAlias=True)
        gx = side * 0 + e["gx"] * 5.5
        gy = e["gy"] * 3 + 0.3
        r = look.get("iris", 6.1)
        ring = []
        for a in np.linspace(0, 2 * np.pi, 40, endpoint=False):
            ring.append([cx + gx + r * np.cos(a), cy + gy + r * np.sin(a)])
        ring = np.array(ring)
        fillp(c, M(ring), pal["iris_rim"])
        fillp(c, M((ring - [cx + gx, cy + gy]) * 0.86 + [cx + gx, cy + gy]), pal["iris"])
        fillp(c, M((ring - [cx + gx, cy + gy]) * 0.42 + [cx + gx, cy + gy]), pal["pupil"])
        hl = (ring - [cx + gx, cy + gy]) * 0.26 + [cx + gx - 2.4, cy + gy - 2.6]
        fillp(c, M(hl), (1, 0.98, 0.92), 0.95)
        # тень от века на белке
        sh = np.concatenate([U, M((upper * [1, 0.15] + off + [0, 2.6])[::-1])])
        fillp(c, sh, pal["lidshadow"], 0.35)
        c.restore()
    # верхнее веко — главный штрих
    fillp(c, ribbon(U, 1.2 * s, 1.9 * s, 2.9 * s) if side > 0 else ribbon(U, 1.2 * s, 1.9 * s, 2.9 * s), pal["lash"])
    # складка века
    strokep(c, M(crease[2:-3] + off), pal["crease"], 1.1 * s, 0.75)
    # нижнее веко — тонко, только наружная часть
    strokep(c, Lw[2:], pal["lowlid"], 0.9 * s, 0.55)
    # мешки и морщинки — возраст и усталость
    bag = lower * [0.9, 1.0] + [0, 4.2 + 2 * e["squint"]]
    strokep(c, M(bag[3:-2] + off), pal["crease"], 0.9 * s, 0.35 + 0.25 * look.get("age", 0.5))
    if e["smile"] > 0.2 or look.get("crows", 0) > 0:
        k = max(e["smile"], look.get("crows", 0))
        for i in range(3):
            a0 = np.array([side * (17.5 + 2), -2 + i * 3.6]) + off
            a1 = a0 + [side * 7, -2.8 + i * 2.8]
            strokep(c, M(np.array([a0, (a0 + a1) / 2 + [0, 0.6], a1])), pal["crease"], 0.8 * s, 0.45 * k)


def draw_brow(c, M, e, side, look, pal):
    s = M.scale()
    own = e["brow_l"] if side < 0 else e["brow_r"]
    lift_in = e["brow_in"] * 8 + own * 7
    lift_out = e["brow_out"] * 6 + own * 7
    y0 = look.get("brow_y", -19)
    arch = look.get("brow_arch", 2.0)
    x0, x1 = 10.0, 56.0
    pts = bez([(x0, y0 - lift_in), (x0 + 15, y0 - 4 - arch - lift_in * 0.7, x1 - 15, y0 - 4 - arch - lift_out * 0.8, x1, y0 + 1 - lift_out)], 16)
    if e["brow_in"] < 0:  # нахмурился: внутренний край вниз и к носу, внешний чуть вверх
        k = -e["brow_in"]
        w = 1 - np.linspace(0, 1, len(pts))
        pts = pts + np.outer(w, [-3.0 * k, 3.5 * k]) + np.outer(1 - w, [0, -2.0 * k])
    pts = pts * [side, 1]
    th = look.get("brow_th", 5.5)
    rib = ribbon(M(pts), th * s, th * 0.35 * s, th * 0.85 * s)
    fillp(c, rib, pal["brow"], 0.92)
    # лоб: морщины, когда бровь поднята
    lift = max(lift_in, lift_out)
    if lift > 3:
        for i in range(3):
            yy = y0 - 16 - lift * 0.6 - i * 7
            ln = bez([(side * 6, yy + 1.5), (side * 18, yy - 1.5, side * 34, yy - 1.5, side * 46, yy + 2)], 10)
            strokep(c, M(ln), pal["crease"], 0.9 * s, min(0.5, (lift - 3) / 8) * (1 - 0.25 * i))
    # между бровей: две складки, когда нахмурился
    if e["brow_in"] < -0.25:
        k = min(1, -e["brow_in"])
        ln = np.array([[side * 4.5, y0 + 1], [side * 5.5, y0 - 5], [side * 4.8, y0 - 11]])
        strokep(c, M(ln), pal["crease"], 1.1 * s, 0.55 * k)


def draw_mouth(c, M, e, look, pal):
    s = M.scale()
    mw = look.get("mouth_w", 24)
    sm, fr, smk = e["smile"], e["frown"], e["smirk"]
    jaw = e["jaw"]
    ycl = 66.0
    lift_r = 7.0 * sm - 7.0 * fr + 9.0 * max(smk, 0) - 2.0 * max(-smk, 0)
    lift_l = 7.0 * sm - 7.0 * fr + 9.0 * max(-smk, 0) - 2.0 * max(smk, 0)
    wide = mw * (1 + 0.2 * sm - 0.08 * e["press"] + 0.06 * abs(smk))
    xr, xl = wide, -wide
    open_ = jaw * 12 + 1.5 * e["teeth"]
    up_mid = ycl - 0.6 * open_ * 0.35
    lo_mid = ycl + open_
    ul = look.get("ulip", 4.0) * (1 - 0.5 * e["press"])
    ll = look.get("llip", 5.0) * (1 - 0.5 * e["press"])
    # линия смыкания / верхний край рта
    top = bez([(xl, ycl - lift_l), (xl * 0.45, up_mid - 1.2 - sm * 0.6, xr * 0.45, up_mid - 1.2 - sm * 0.6, xr, ycl - lift_r)], 18)
    bot = bez([(xr, ycl - lift_r), (xr * 0.45, lo_mid + 0.4 + sm * 1.2, xl * 0.45, lo_mid + 0.4 + sm * 1.2, xl, ycl - lift_l)], 18)
    # губы
    ulip = np.concatenate([top, bez([(xr, ycl - lift_r), (xr * 0.5, up_mid - ul - 0.5, 4, up_mid - ul, 0, up_mid - ul + 0.8),
                                       (-4, up_mid - ul, xl * 0.5, up_mid - ul - 0.5, xl, ycl - lift_l)], 10)[::-1]])
    llip = np.concatenate([bot, bez([(xl, ycl - lift_l), (xl * 0.55, lo_mid + ll + 1.5, xr * 0.55, lo_mid + ll + 1.5, xr, ycl - lift_r)], 14)[::-1]])
    fillp(c, M(llip), pal["lip_low"], 0.85)
    fillp(c, M(ulip), pal["lip_up"], 0.9)
    if open_ > 1.5:
        hole = np.concatenate([top, bot])
        fillp(c, M(hole), pal["mouth"])
        c.save()
        c.clipPath(poly(M(hole)), doAntiAlias=True)
        if e["teeth"] > 0.2 or sm > 0.3:
            tb = bez([(xl * 0.85, ycl - 2), (xl * 0.4, up_mid + 3.8 + sm, xr * 0.4, up_mid + 3.8 + sm, xr * 0.85, ycl - 2)], 12)
            teeth = np.concatenate([top * [0.92, 1], tb[::-1]])
            fillp(c, M(teeth), pal["teeth"])
        if jaw > 0.35:
            tongue = bez([(xl * 0.6, lo_mid + 1), (xl * 0.3, lo_mid - 5 * jaw, xr * 0.3, lo_mid - 5 * jaw, xr * 0.6, lo_mid + 1)], 10)
            fillp(c, M(tongue), pal["tongue"], 0.9)
        c.restore()
    strokep(c, M(top), pal["mouthline"], (1.7 + 0.8 * e["press"]) * s, 0.95)
    # ямочки в углах рта
    for sd, lift in ((1, lift_r), (-1, lift_l)):
        a = np.array([sd * (wide + 1.5), ycl - lift - 2.5])
        strokep(c, M(np.array([a, a + [sd * 1.8, 2.2], a + [sd * 0.9, 4.6]])), pal["crease"], 1.0 * s, 0.45 + 0.3 * sm)


def draw_nose(c, M, e, look, pal, light_side):
    s = M.scale()
    nw = look.get("nose_w", 13)
    for sd in (-1, 1):
        nos = bez([(sd * (nw - 5.5), 42.5), (sd * (nw - 3), 40.0, sd * (nw - 0.5), 41.8, sd * (nw - 1.5), 44.4),
                   (sd * (nw - 3.5), 45.6, sd * (nw - 6.5), 44.6, sd * (nw - 5.5), 42.5)], 8)
        fillp(c, M(nos), pal["nostril"], 0.8)
        wing = bez([(sd * (nw - 1.5), 33), (sd * (nw + 2.5), 36, sd * (nw + 2.8), 42, sd * (nw - 1.0), 45.5)], 10)
        strokep(c, M(wing), pal["crease"], 1.1 * s, 0.55)
    # мягкая тень под носом — тёплая, размытая (вместо падающей тени из карты)
    sh = bez([(-nw * 0.9, 46.5), (-nw * 0.4, 44.5, nw * 0.4, 44.5, nw * 0.9, 46.5),
              (nw * 0.5, 50.5, -nw * 0.5, 50.5, -nw * 0.9, 46.5)], 10)
    psh = skia.Paint(AntiAlias=True, Color4f=col4(pal["crease"], 0.28),
                     MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.6 * s))
    c.drawPath(poly(M(sh)), psh)
    # блик на спинке носа со стороны света
    hx = -light_side * 2.2
    strokep(c, M(np.array([[hx, -6], [hx * 1.2, 8], [hx * 1.4, 22], [hx * 1.1, 30]])), pal["nosehl"], 2.2 * s, 0.55)
    # носогубные складки
    k = 0.35 + 0.65 * e["smile"] + look.get("folds", 0.0)
    for sd in (-1, 1):
        fold = bez([(sd * (nw + 3), 40), (sd * (nw + 10), 48 + e["smile"] * -2, sd * (nw + 14 + 3 * e["smile"]), 58, sd * (nw + 15 + 4 * e["smile"]), 68)], 12)
        strokep(c, M(fold), pal["crease"], 1.2 * s, 0.45 * k)
    if e["sneer"] > 0:
        for i in range(2):
            strokep(c, M(np.array([[-5 + i * 3, 2 + i * 3], [0, 0 + i * 3], [5 - i * 3, 2 + i * 3]])), pal["crease"], 1.0 * s, 0.5 * e["sneer"])


def face_pal(skin, look, light):
    """Цвета черт лица от тона кожи и света сцены."""
    sk = np.asarray(skin[:3])
    kc = light.key_col
    lit = sk * kc
    dark = lit * np.array([0.62, 0.45, 0.42])
    return dict(
        socket=lit * np.array([0.78, 0.6, 0.6]),
        white=np.array([0.97, 0.94, 0.88]) * kc,
        iris_rim=np.array(look.get("iris_rim", (0.16, 0.16, 0.2))),
        iris=np.array(look.get("iris_col", (0.38, 0.44, 0.48))) * kc,
        pupil=np.array([0.08, 0.07, 0.1]),
        lidshadow=lit * np.array([0.65, 0.5, 0.5]),
        lash=np.array(look.get("lash", (0.14, 0.1, 0.12))),
        crease=dark,
        lowlid=dark,
        brow=np.array(look.get("brow_col", (0.2, 0.14, 0.12))),
        lip_up=lit * np.array([0.72, 0.48, 0.5]),
        lip_low=lit * np.array([0.88, 0.62, 0.62]),
        mouth=np.array([0.2, 0.08, 0.1]),
        mouthline=np.array([0.26, 0.11, 0.13]),
        teeth=np.array([0.95, 0.92, 0.84]) * kc,
        tongue=np.array([0.72, 0.36, 0.38]),
        nostril=lit * np.array([0.42, 0.26, 0.26]),
        nosehl=np.minimum(lit * 1.18 + 0.05, 1),
    )
