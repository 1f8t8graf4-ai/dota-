"""Планы минуты. Каждый план отдаёт готовый кадр RGB без титров: frame(t) -> uint8 (1920, 1080, 3)."""
from comp import *
from people import *
import people as pp
from ink import m


@lru_cache(6)
def shot(name):
    return Shot(name)


def place(cam, neck_, hands=None, dy=435.0, k=1.0):
    """Привязка рисунка к миру. hands — точка, где кисти касаются стола: рукав тянется за ней."""
    x, y = cam.project(neck_)
    s = cam.scale(neck_) / 1000 * k
    a = skia.Matrix()
    if hands is None:
        a.setAll(s, 0, x, 0, s, y, 0, 0, 1)
    else:
        hx, hy = cam.project(hands)
        a.setAll(s, (hx - x) / dy, x, 0, (hy - y) / dy, y, 0, 0, 1)
    m.c.save()
    m.c.concat(a)


def draw(cam, neck_, fn, hands=None, dy=435.0, k=1.0):
    canvas()
    place(cam, neck_, hands, dy, k)
    fn()
    m.c.restore()
    return grab()


def shade(img, top, dx=4, dy=12, near=3.0, far=16.0, a=0.62, b=0.34):
    """Тень слоя top на кадре img: плотная у касания, мягкая дальше."""
    q = cv2.resize(top[..., 3], (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    c = cv2.GaussianBlur(q, (0, 0), near / 2)
    f = cv2.GaussianBlur(q, (0, 0), far / 2)
    c = cv2.warpAffine(c, np.float32([[1, 0, dx * 0.25], [0, 1, dy * 0.18]]), (W // 2, H // 2))
    f = cv2.warpAffine(f, np.float32([[1, 0, dx * 0.5], [0, 1, dy * 0.5]]), (W // 2, H // 2))
    d = 1 - np.clip(c * a + f * b, 0, 0.85)
    d = cv2.resize(d, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    img[..., :3] *= d
    return img


def relight(a, grad=None, tint=None):
    """Свет сцены на рисунке: вертикальный или боковой перепад яркости."""
    if tint is not None:
        a[..., :3] *= np.asarray(tint, "f4")
    if grad is not None:
        a[..., :3] *= grad
    return a


# ---------------------------------------------------------------- Москва за окном
import waterfront as wf
from math import sin, cos, pi, exp


@lru_cache(1)
def _moscow():
    return wf.setup()


CITY = {
    # щит в 9 м за окном: x0, доля u0 у края, точек на метр, высота набережной
    "boss": (-7.4, -0.028, 330, 0.25),
    "max": (-5.0, -0.146, 300, 0.25),
}


def city(cam, who, t, gain=1.12, blur=2.2, night=0.0):
    """Та же панорама, что в утверждённом пролёте: машины едут, вода живая, теплоход идёт."""
    x0, u0, q, bank = CITY[who]
    # Точки рисунка панорамы → мир → кадр. На таком удалении хватает аффинной привязки.
    def world(px, py):
        u, v = (px + 20) * 2, (py + 40) * 2  # холст панорамы 3300×2200
        return (x0 + (u / 3300 - u0) * 3300 / q, 9.0, bank + ((1 - v / 2200) - 0.545) * 2200 / q)

    c = np.array([cam.project(world(*p)) for p in ((600, 300), (1000, 300), (600, 620))])
    a = (c[1] - c[0]) / 400
    b = (c[2] - c[0]) / 320
    o = c[0] - a * 600 - b * 300
    inv = np.linalg.inv(np.array([[a[0], b[0]], [a[1], b[1]]]))
    xs = [float((inv @ (np.array(p) - o))[0]) for p in ((0, 0), (W, 0), (0, H), (W, H))]
    lo, hi = min(xs), max(xs)
    bg = _moscow()
    canvas()
    M_ = skia.Matrix()
    M_.setAll(a[0], b[0], o[0], a[1], b[1], o[1], 0, 0, 1)
    m.c.save()
    m.c.concat(M_)
    wf.river(t, (lo + hi) / 2, 560 / max(60.0, hi - lo))
    m.c.drawImageRect(bg, skia.Rect.MakeXYWH(-20, -40, 1650, 1100), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    wf.traffic(t, 1, True)
    wf.traffic(t, -1)
    wf.traffic(t, 1)
    wf.foreground()
    wf.launch(t)
    m.c.restore()
    z = m.v.C.b.astype("f4") / 255
    z[..., 3] = 1
    if night:
        l = z[..., :3].mean(2, keepdims=True)
        lamps = np.clip((l - 0.52) / 0.3, 0, 1)
        z[..., :3] = lerp(z[..., :3], z[..., :3] * np.float32([0.16, 0.24, 0.52]) * (1 - lamps) + z[..., :3] * lamps, night)
    if blur:
        z[..., :3] = cv2.GaussianBlur(z[..., :3], (0, 0), blur)
    z[..., :3] = np.clip(z[..., :3] * gain, 0, 1)
    return z


def city_at(M_, t, gain=1.12, blur=2.2, night=0.0, pad=1.0):
    """Панорама с явной привязкой: M_ = (ax, ay, bx, by, ox, oy) — точки рисунка в точки кадра."""
    ax, ay, bx, by, ox, oy = M_
    lo, hi = (0 - ox) / ax, (W - ox) / ax
    bg = _moscow()
    canvas()
    q = skia.Matrix()
    q.setAll(ax, bx, ox, ay, by, oy, 0, 0, 1)
    m.c.save()
    m.c.concat(q)
    wf.river(t, (lo + hi) / 2, 560 / max(60.0, (hi - lo) * pad))
    m.c.drawImageRect(bg, skia.Rect.MakeXYWH(-20, -40, 1650, 1100), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    wf.traffic(t, 1, True)
    wf.traffic(t, -1)
    wf.traffic(t, 1)
    wf.foreground()
    wf.launch(t)
    m.c.restore()
    z = m.v.C.b.astype("f4") / 255
    # За краем рисунка продолжаем небо и воду, а не оставляем чёрное.
    for ax_ in (0, 1):
        r = np.flatnonzero((z[..., 3] > 0.98).mean(1 - ax_) > 0.97)
        if len(r) and (r[0] > 0 or r[-1] < z.shape[ax_] - 1):
            n = np.clip(np.arange(z.shape[ax_]), r[0] + (2 if r[0] else 0), r[-1] - (2 if r[-1] < z.shape[ax_] - 1 else 0))
            z = np.take(z, n, ax_)
    z[..., 3] = 1
    return _dusk(z, gain, blur, night)


def _dusk(z, gain, blur, night):
    if night:
        l = z[..., :3].mean(2, keepdims=True)
        lamps = np.clip((l - 0.52) / 0.3, 0, 1)
        z[..., :3] = lerp(z[..., :3], z[..., :3] * np.float32([0.16, 0.24, 0.52]) * (1 - lamps) + z[..., :3] * lamps, night)
    if blur > 0.25:
        z[..., :3] = cv2.GaussianBlur(z[..., :3], (0, 0), blur)
    z[..., :3] = np.clip(z[..., :3] * gain, 0, 1)
    return z


def city_map(cam, who):
    x0, u0, q, bank = CITY[who]

    def world(px, py):
        u, v = (px + 20) * 2, (py + 40) * 2
        return (x0 + (u / 3300 - u0) * 3300 / q, 9.0, bank + ((1 - v / 2200) - 0.545) * 2200 / q)

    c = np.array([cam.project(world(*p)) for p in ((600, 300), (1000, 300), (600, 620))])
    a, b = (c[1] - c[0]) / 400, (c[2] - c[0]) / 320
    o = c[0] - a * 600 - b * 300
    return np.array([a[0], a[1], b[0], b[1], o[0], o[1]])


def quad(img, tex, pts, alpha=1.0, mul=False):
    """Картинка tex (премножённый RGBA) на четырёхугольник pts: лево-верх, право-верх, право-низ, лево-низ."""
    h, w = tex.shape[:2]
    q = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(pts))
    s = max(1.0, h / max(1.0, np.linalg.norm(np.float32(pts[3]) - np.float32(pts[0]))))
    if s > 1.6:
        tex = cv2.GaussianBlur(tex, (0, 0), 0.38 * s)
    t = cv2.warpPerspective(tex, q, (img.shape[1], img.shape[0]), flags=cv2.INTER_CUBIC if s <= 1.6 else cv2.INTER_LINEAR)
    t = np.clip(t, 0, 1)
    if mul:
        img[..., :3] *= 1 - t[..., 3:] * alpha + t[..., :3] * alpha
        return img
    t = t * alpha
    img[..., :3] = t[..., :3] + img[..., :3] * (1 - t[..., 3:])
    img[..., 3] = np.maximum(img[..., 3], t[..., 3])
    return img


def shift(a, dx, dy=0.0):
    if abs(dx) >= a.shape[1] or abs(dy) >= a.shape[0]:
        return np.zeros_like(a)
    return cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR)


def smear(a, vx=0.0, vy=0.0):
    """Смаз движения вдоль одной оси, точки за кадр."""
    k = int(abs(vx) * 0.55)
    if k >= 3:
        a = cv2.blur(a, (k | 1, 1))
    k = int(abs(vy) * 0.55)
    if k >= 3:
        a = cv2.blur(a, (1, k | 1))
    return a


def zoomblur(im, k, cx=W / 2, cy=H * 0.47, n=9):
    """Рывок вперёд: k — доля приближения за время выдержки."""
    if k < 0.004:
        return im
    q = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    o = np.zeros_like(q)
    for i in range(n):
        s = 1 + k * (i / (n - 1))
        o += cv2.warpAffine(q, np.float32([[s, 0, cx / 2 * (1 - s)], [0, s, cy / 2 * (1 - s)]]), (W // 2, H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    o = cv2.resize(o / n, (W, H), interpolation=cv2.INTER_LINEAR)
    a = min(1.0, k / 0.03)
    return im * (1 - a) + o * a


NECK = (0.0, 0.66, 1.050)
HANDS = (0.0, 0.165, 0.785)
NIGHT = dict(window=(0.05, 0.085, 0.20), shelf=0.42, ceiling=(0.030, 0.035, 0.055), fill=(0.10, 0.15, 0.30), lamp=1.55)


def boss_set(cam, t, w, ex=0.35, night=0.0, city_=True, face=None, near=True, arms_on=True, ct=3.6):
    """Кабинет шефа целиком. Без города — премножённый слой с прозрачным окном."""
    sh = shot("boss-wide")
    nr = shot("boss-near") if near else sh
    if city_:
        im = city(cam, "boss", t + ct, night=night, gain=lerp(1.12, 0.95, night))
        im = over(tone(sh.warp("room", cam, w), ex), im)
    else:
        im = tone(sh.warp("room", cam, w), ex)
    im = over(tone(sh.warp("chair", cam, w), ex), im)
    br = sin(t * 1.9)
    body = draw(cam, NECK, lambda: boss_body(t, br, **(face or {})))
    if night:
        body = lamp_side(body, cam, night)
    im = shade(im, body, 14, 10, 8, 30, 0.35, 0.30)
    im = over(body, im)
    d = tone(nr.warp("desk", cam, w), ex)
    f = tone(nr.warp("file", cam, w), ex)
    d = shade(d, f, 3, 5, 2.5, 8, 0.5, 0.3)
    d = over(f, d)
    if arms_on:
        arms = draw(cam, NECK, lambda: boss_arms(t), HANDS)
        if night:
            arms = lamp_side(arms, cam, night)
        d = shade(d, arms, 4, 16, 3, 18, 0.62, 0.42)
        im = over(d, im)
        im = over(arms, im)
    else:
        im = over(d, im)
    return over(tone(nr.warp("stuff", cam, w), ex), im)


@lru_cache(1)
def _grid():
    y, x = np.mgrid[0:H, 0:W].astype("f4")
    return x, y


def lamp_side(a, cam, k=1.0, src=(-0.335, 0.10, 1.05), warm=(1.0, 0.72, 0.42), cool=(0.20, 0.27, 0.46), r=520):
    """Ночь: рисунок освещён настольной лампой с одной стороны, дальняя сторона синеет."""
    x, y = _grid()
    lx, ly = cam.project(src)
    d = np.hypot((x - lx) / 1.0, (y - ly) / 1.25)
    g = np.clip(1.12 - d / (r * 1.55), 0, 1)[..., None] ** 1.35
    col = np.float32(cool) * (1 - g) + np.float32(warm) * 1.08 * g
    o = a.copy()
    o[..., :3] = a[..., :3] * (1 - k + k * col)
    return o


def boss_cam(k, a=((0.29, -1.96, 1.452), (0.045, 0.55, 1.03)), b=((0.13, -1.74, 1.418), (0.02, 0.55, 1.035)), fov=40):
    return Cam(lerp(np.array(a[0]), np.array(b[0]), k), lerp(np.array(a[1]), np.array(b[1]), k), fov)


def boss_wide(t, T=2.9, night=0.0, push=0.0):
    k = S(t, -0.3, T)
    cam = boss_cam(k)
    w = dict(window=1.0, shelf=1.0, ceiling=1.0, fill=1.0, lamp=1.0 + 0.02 * sin(t * 9))
    face = dict(gaze=0.9 - 1.2 * S(t, 1.45, 1.62), bl=blink(t, 0.55, 1.5), nod=S(t, 0.9, 1.2) - S(t, 1.4, 1.7), brow=0.35 * S(t, 1.5, 1.8), smile=0.25 * S(t, 1.7, 2.1))
    im = boss_set(cam, t, w, face=face)
    return bloom(im, 0.40)


def boss_night(t, T=2.1):
    """Проекта нет. Шеф знал: та же комната, только лампа."""
    k = ease(t, -0.2, T, 2.2)
    cam = boss_cam(k, ((0.10, -1.80, 1.415), (0.02, 0.55, 1.05)), ((0.02, -1.36, 1.36), (0.0, 0.60, 1.10)))
    fl = 1 - 0.75 * beat(t, 0.10, 0.03) - 0.5 * beat(t, 0.20, 0.025)
    w = dict(NIGHT, lamp=NIGHT["lamp"] * fl * (1 + 0.03 * sin(t * 11)))
    face = dict(gaze=0.55 - 0.75 * S(t, 0.55, 0.75), bl=blink(t, 0.62), nod=0.6 - 0.9 * S(t, 0.5, 0.85), smile=0.9 * S(t, 0.95, 1.35), brow=-0.3)
    im = boss_set(cam, t, w, ex=0.55, night=1.0, face=face)
    return bloom(im, 0.55, 0.62, 30)


# ---------------------------------------------------------------- Макс
MNECK = (0.0, 0.64, 1.052)
MW = dict(window=1.0, shelf=1.0, ceiling=0.85, fill=0.9, lamp=1.0)


def max_cam(k):
    return Cam(lerp(np.array((-0.05, -2.02, 1.415)), np.array((-0.17, -1.76, 1.40)), k), lerp(np.array((0.0, 0.55, 1.04)), np.array((-0.03, 0.55, 1.045)), k), 40)


def mirror(d, cam, neck_, fn, top, poly_, k=0.5, dim=0.45, tint=(1, 1, 1), blur=2.2):
    """Отражение рисунка в полированной столешнице. poly_ — открытая часть зеркала в мире."""
    x, y = cam.project(neck_)
    s_ = cam.scale(neck_) / 1000
    _, y2 = cam.project((neck_[0], neck_[1], 2 * top - neck_[2]))
    canvas()
    q = skia.Matrix()
    q.setAll(s_, 0, x, 0, -s_, y2, 0, 0, 1)
    m.c.save()
    m.c.concat(q)
    fn()
    m.c.restore()
    r = cv2.GaussianBlur(grab(), (0, 0), blur)
    a = np.zeros((H, W), "f4")
    cv2.fillConvexPoly(a, np.int32([[int(c * 16) for c in cam.project(p_)] for p_ in poly_]), 1.0, cv2.LINE_AA, 4)
    a = cv2.GaussianBlur(a, (0, 0), 1.2)[..., None] * d[..., 3:]
    d[..., :3] *= 1 - a * (1 - dim)
    r[..., :3] *= np.float32(tint)
    d[..., :3] = d[..., :3] * (1 - a * r[..., 3:] * k) + r[..., :3] * a * k
    return d


def max_set(cam, t, w=MW, ex=0.32, city_=True, face=None, who=True, name="max-wide"):
    sh = shot("max-wide")
    ds = shot(name)
    if city_:
        im = city(cam, "max", t)
        im = over(tone(sh.warp("room", cam, w), ex), im)
    else:
        im = tone(sh.warp("room", cam, w), ex)
    im = over(tone(sh.warp("chair", cam, w), ex), im)
    if who:
        br = sin(t * 2.1)

        def fig():
            max_body(t, br, **(face or {}))
            max_crossed(t, br)

        body = draw(cam, MNECK, fig)
        im = shade(im, body, -14, 10, 8, 30, 0.35, 0.30)
        im = over(body, im)
    d = tone(ds.warp("desk", cam, w), ex)
    if who:
        d = mirror(d, cam, MNECK, fig, 0.755, ((-0.95, 0.45, 0.755), (0.95, 0.45, 0.755), (0.95, 0.086, 0.755), (-0.95, 0.086, 0.755)), 0.42, 0.30, (0.80, 0.86, 1.0))
    if "file" in ds.names:
        f = tone(ds.warp("file", cam, w), ex)
        d = over(f, shade(d, f, 3, 5, 2.5, 8, 0.4, 0.25))
    im = over(d, im)
    return over(tone(ds.warp("stuff", cam, w), ex), im)


def max_face(t):
    return dict(gaze=-0.7 + 1.5 * S(t, 0.75, 0.95), bl=blink(t, 0.80, 1.9), smile=0.35 + 0.65 * S(t, 0.9, 1.25), brow=0.4 * S(t, 0.9, 1.1), nod=0.5 * sin(t * 1.3), turn=1.2 * S(t, 0.7, 1.0))


def max_wide(t, T=1.9):
    im = max_set(max_cam(S(t, -0.4, T + 0.6)), t, face=max_face(t))
    return bloom(im, 0.38)


# ---------------------------------------------------------------- проезд через реку
def post(x, w=104):
    """Стойка между окнами: тёмный металл с латунной кромкой."""
    a = np.zeros((H, W, 4), "f4")
    l, r = int(round(x)), int(round(x + w))
    if r <= 0 or l >= W:
        return a
    u = (np.arange(max(l, 0), min(r, W)) - x) / w
    base = np.float32([0.045, 0.055, 0.085])[None] + np.float32([0.10, 0.12, 0.17])[None] * np.exp(-(((u - 0.24) / 0.10) ** 2))[:, None] + np.float32([0.42, 0.22, 0.10])[None] * np.exp(-(((u - 0.985) / 0.012) ** 2))[:, None]
    base[(u > 0.055) & (u < 0.075)] = (0.62, 0.42, 0.20)
    base[(u > 0.90) & (u < 0.915)] = (0.36, 0.25, 0.13)
    g = 0.82 + 0.18 * np.cos((np.arange(H) - 500) / 1100)[:, None, None]
    a[:, max(l, 0) : min(r, W), :3] = base[None] * g
    a[:, max(l, 0) : min(r, W), 3] = 1
    return a


def crossing(t, T, left, right, night=0.0, dwell=0.42):
    """Левый кабинет уезжает, за стойкой живая река, справа въезжает правый кабинет."""
    x = t / T
    k = S(x)
    # Кабинеты быстрые, город медленный: разная глубина.
    a, b = S(x, 0.0, 0.60), S(x, 0.40, 1.0)
    P_ = 118
    xl = -(W + P_ + 30) * a
    xr = (W + P_ + 30) * (1 - b)
    dt = 1 / 30 / T
    vl = (W + P_) * (S(x + dt, 0, 0.60) - S(x - dt, 0, 0.60)) / 2
    vr = (W + P_) * (S(x + dt, 0.40, 1) - S(x - dt, 0.40, 1)) / 2
    c0, c1 = left["cam"](t), right["cam"](t)
    M0, M1 = city_map(c0, "max"), city_map(c1, "boss")
    M_ = lerp(M0, M1, S(x, 0.02, 0.98))
    z = S(x, 0.04, 0.30) - S(x, 0.70, 0.96)
    if z > 0:  # между кабинетами панорама чуть ближе и закрывает кадр целиком
        g = 1 + z * max(0.0, 1.80 / M_[3] - 1)
        cy = M_[3] * 470 + M_[5]
        M_ = np.array([M_[0] * g, M_[1] * g, M_[2] * g, M_[3] * g, W / 2 + (M_[4] - W / 2) * g, cy + (M_[5] - cy) * g])
        top, bot = M_[5] - 38 * M_[3], M_[5] + 1056 * M_[3]
        M_[5] += z * (min(0, -top) + max(0, H - bot))
        l_, r_ = M_[4] - 18 * M_[0], M_[4] + 1626 * M_[0]
        M_[4] += z * (min(0, -l_) + max(0, W - r_))
    im = city_at(M_, t + left.get("ct", 0), blur=2.2 * (1 - S(x, 0.10, 0.34) + S(x, 0.66, 0.92)), night=night, pad=1.6)
    if xl > -W - P_:
        l = left["set"](c0, t)
        im = over(smear(shift(l, xl), vl), im)
        im = over(smear(post(xl + W + 8), vl), im)
    if xr < W + P_:
        r = right["set"](c1, t)
        im = over(smear(shift(r, xr), vr), im)
        im = over(smear(post(xr - P_ + 6), vr), im)
    return bloom(im, 0.40)


def river(t, T=1.7, t0=1.9):
    L_ = dict(cam=lambda u: max_cam(S(t0 + u, -0.4, 2.5)), set=lambda c, u: max_set(c, t0 + u, face=max_face(t0 + u), city_=False), ct=t0)
    R_ = dict(cam=lambda u: boss_cam(S(u - T, -0.3, 2.9)), set=lambda c, u: boss_set(c, u - T, dict(window=1.0, shelf=1.0, ceiling=1.0, fill=1.0, lamp=1.0), face=dict(gaze=0.9), city_=False))
    return crossing(t, T, L_, R_)


# ---------------------------------------------------------------- папка и договор
TOP = 0.765
SHEET = (0.105, -0.115, -0.045)


def on_sheet(px, py, z=0.0072):
    """Точка листа (метры от центра) → мир."""
    x, y, a = SHEET
    return (x + px * cos(a) - py * sin(a), y + px * sin(a) + py * cos(a), TOP + z)


def doc_xy(u, v):
    """Точка картинки договора 2480 × 3508 → метры листа."""
    return ((u / 2480 - 0.5) * 0.210, (0.5 - v / 3508) * 0.297)


SW = dict(window=0.55, shelf=0.8, ceiling=0.52, fill=0.42, lamp=1.35)


def signature():
    """Подпись одной линией: точки листа и моменты времени 0…1."""
    raw = [(330, 2812), (372, 2700), (452, 2560), (520, 2500), (548, 2560), (520, 2700), (500, 2800), (530, 2840), (566, 2770), (430, 2716), (560, 2706), (640, 2690), (664, 2760), (668, 2806), (700, 2740), (742, 2700), (752, 2790), (800, 2720), (842, 2560), (850, 2520), (828, 2690), (800, 2800), (850, 2806), (900, 2730), (930, 2710), (922, 2800), (962, 2806), (1010, 2720), (1000, 2790), (1050, 2800), (1096, 2716), (1090, 2800), (1160, 2796), (1262, 2700), (1392, 2612), (1330, 2690), (1130, 2840), (900, 2902)]
    p = np.array(raw, "f8")
    out_ = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for j in range(12):
            s = j / 12
            out_.append(0.5 * (2 * b + (c - a) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (3 * b - a - 3 * c + d) * s**3))
    out_.append(p[-1])
    q = np.array(out_)
    ln = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    return q, ln / ln[-1]


@lru_cache(1)
def _sig():
    return signature()


def ink_layer(k, col=(0.07, 0.10, 0.34)):
    """Чернила на листе договора, k — доля написанного. Возвращает вырез листа и его прямоугольник."""
    q, s = _sig()
    x0, y0, x1, y1 = 220, 2380, 1480, 2980
    z = 1.0
    a = np.zeros((y1 - y0, x1 - x0), "u1")
    n = int(np.searchsorted(s, k))
    for i in range(1, n):
        v = np.hypot(*(q[i] - q[i - 1]))
        w = 9.5 + 7.0 * max(0.0, (q[i][1] - q[i - 1][1]) / max(v, 1e-6)) + 1.6 * sin(i * 0.7)
        cv2.line(a, tuple(int(c) for c in (q[i - 1] - (x0, y0)) * 16), tuple(int(c) for c in (q[i] - (x0, y0)) * 16), 255, max(3, int(round(w))), cv2.LINE_AA, 4)
    a = cv2.GaussianBlur(a, (0, 0), 1.1).astype("f4") / 255
    o = np.zeros((*a.shape, 4), "f4")
    o[..., :3] = np.float32(col) * a[..., None]
    o[..., 3] = a
    return o, (x0, y0, x1, y1)


def doc_quad(cam, r):
    x0, y0, x1, y1 = r
    return [cam.project(on_sheet(*doc_xy(u, v))) for u, v in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]


def sign_cam(k, k2=0.0):
    e = lerp(np.array((0.110, -0.62, 1.255)), np.array((0.092, -0.50, 1.175)), k)
    g = lerp(np.array((0.098, -0.140, 0.77)), np.array((0.088, -0.165, 0.77)), k)
    e, g = lerp(e, np.array((0.052, -0.475, 1.05)), k2), lerp(g, np.array((0.052, -0.205, 0.77)), k2)
    return Cam(e, g, 34, roll=lerp(-1.6, 1.2, k) + 1.5 * k2)


@lru_cache(1)
def _cover_tex():
    """Крышка папки, вырезанная из рендера закрытого состояния."""
    sh = shot("boss-cover")
    cam = Cam(sh.eye, rot=sh.R, f=sh.f, w=sh.w, h=sh.h)
    im = tone(sh.layer("file").mix(SW), 0.30)
    w, h = 750, 1020
    P_ = [cam.project(on_sheet(px * 0.125, py * 0.170, 0.0105)) for px, py in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    q = cv2.getPerspectiveTransform(np.float32(P_), np.float32([[0, 0], [w, 0], [w, h], [0, h]]))
    a = np.clip(cv2.warpPerspective(im, q, (w, h), flags=cv2.INTER_CUBIC), 0, 1)
    m = _brass()
    n = m.shape[0]
    for x0, y0, f in ((0, 0, 1), (w - n, 0, 0), (0, h - n, 1), (w - n, h - n, 0)):
        a[y0 : y0 + n, x0 : x0 + n] = m if f else m[:, ::-1]
    return a


@lru_cache(1)
def _brass(n=44):
    """Латунный уголок: шлифовка по диагонали, кромка и заклёпка."""
    y, x = np.mgrid[0:n, 0:n] / (n - 1.0)
    r = np.random.default_rng(3).normal(0, 1, (n, n)).astype("f4")
    r = cv2.GaussianBlur(r, (0, 0), 4.0, sigmaY=0.6) * 0.10
    l = 0.62 + 0.36 * np.cos((x + y - 0.55) * 4.2) + r
    a = np.stack([0.95 * l, 0.72 * l, 0.36 * l, np.ones_like(l)], 2).astype("f4")
    d = np.minimum(np.minimum(x, y), np.minimum(1 - x, 1 - y))[..., None]
    a[..., :3] *= 1 - 0.45 * np.clip(1 - d * 14, 0, 1)
    q = np.hypot(x - 0.5, y - 0.5)[..., None]
    a[..., :3] = np.where(q < 0.15, a[..., :3] * (1.25 - 2.2 * (q - 0.03)), np.where(q < 0.20, a[..., :3] * 0.45, a[..., :3]))
    a[..., :3] = np.clip(a[..., :3], 0, 1)
    return a


def corners(im, cam):
    """Уголки закрытой папки: в рендере они отражают чёрный потолок и выглядят дырами."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            P_ = [cam.project(on_sheet(sx * 0.1245 - 0.0072 + 0.0144 * u, sy * 0.1695 + 0.0072 - 0.0144 * v, 0.0108)) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
            im = quad(im, _brass() if sx < 0 else _brass()[:, ::-1].copy(), P_)
    return im


def cover(t, T=0.95):
    """Крышка «Рай миллионеров» распахивается, под ней договор. Последний кадр = sign(0)."""
    cam = sign_cam(-0.55 + 0.55 * S(t, 0, T))
    a, b = shot("boss-cover"), shot("boss-sign")
    ex = 0.30
    th = pi * S(t, 0.42, T - 0.06)
    if th <= 0.001:
        im = tone(a.warp("desk", cam, SW), ex)
        f = tone(a.warp("file", cam, SW), ex)
        im = corners(over(f, shade(im, f, 5, 8, 3, 12, 0.55, 0.35)), cam)
        return bloom(over(tone(b.warp("stuff", cam, SW), ex), im), 0.35)
    o = tone(b.warp("desk", cam, SW), ex)
    if th < pi - 0.001:
        c = tone(a.warp("desk", cam, SW), ex)
        # Левее корешка пока пустой стол: там крышка ещё не легла.
        x, y = _grid()
        p, q = np.array(cam.project(on_sheet(-0.131, 0.30))), np.array(cam.project(on_sheet(-0.131, -0.30)))
        side = (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0])
        k = np.clip(0.5 + side / (np.hypot(*(q - p)) * 6), 0, 1)[..., None]
        k = k if q[1] > p[1] else 1 - k
        land = S(th, 2.7, pi)
        o = o * (1 - k * (1 - land)) + c * k * (1 - land)
        # Крышка: прямоугольник вращается вокруг корешка.
        sp = -0.131
        R_ = 0.253

        def edge(py, s_):
            r_ = R_ * s_
            px = sp + r_ * cos(th)
            z = 0.0085 + r_ * sin(th)
            return cam.project(on_sheet(px, py, z))

        P_ = [edge(0.170, 0.02), edge(0.170, 1), edge(-0.170, 1), edge(-0.170, 0.02)]
        tex = _cover_tex()
        if th > pi / 2:  # изнанка: золотистый муар
            back = np.empty_like(tex)
            back[..., :3] = np.float32([0.42, 0.30, 0.17]) * (0.86 + 0.14 * np.sin(np.linspace(0, 60, tex.shape[0]))[:, None, None] * 0.25)
            back[..., 3] = 1
            cv2.rectangle(back, (14, 14), (tex.shape[1] - 14, tex.shape[0] - 14), (0.30, 0.07, 0.08, 1), 26)
            tex = back
        lit = 0.62 + 0.55 * abs(cos(th)) if th < pi / 2 else 0.55 + 0.45 * abs(cos(th))
        tx = tex.copy()
        tx[..., :3] *= lit
        # Тень крышки на листе и столе.
        sq = [np.array(q_) + np.array((26, 60)) * sin(th) for q_ in P_]
        sh_ = np.zeros((H, W), "f4")
        cv2.fillConvexPoly(sh_, np.int32(np.round(sq)), 1.0, cv2.LINE_AA)
        sh_ = cv2.GaussianBlur(sh_, (0, 0), 8 + 34 * sin(th))
        o[..., :3] *= 1 - 0.42 * sh_[..., None]
        lay = quad(np.zeros((H, W, 4), "f4"), tx, P_)
        o = over(smear(lay, 26 * sin(th)), o)
    o = over(tone(b.warp("stuff", cam, SW), ex), o)
    return bloom(o, 0.35)


def sign(t, T=2.3, w=SW, ex=0.30, write=(0.55, 1.75), k2=0.0, mark=True):
    """Перо пишет подпись, золотой маркер ложится на сумму."""
    cam = sign_cam(S(t, 0, T + 0.4), k2)
    sh = shot("boss-sign")
    im = tone(sh.warp("desk", cam, w), ex)
    if mark:
        r = (600, 1672, 1880, 1902)
        k = S(t, 0.12, 0.42)
        if k > 0:
            b = np.zeros((230, 1280, 4), "f4")
            n = int(1280 * k)
            b[14:216, :n] = (1.0, 0.80, 0.30, 1)
            b = cv2.GaussianBlur(b, (0, 0), 3)
            im = quad(im, b, doc_quad(cam, r), 0.62, mul=True)
    q, s = _sig()
    k = min(1.0, max(0.0, (t - write[0]) / (write[1] - write[0])))
    k = k + 0.035 * sin(k * 6 * pi) * (1 - k)
    if k > 0:
        a, r = ink_layer(k)
        im = quad(im, a, doc_quad(cam, r), 0.93)
    # Перо: до письма подлетает, после отходит вправо.
    i = min(len(q) - 1, int(np.searchsorted(s, k)))
    tip = np.array(on_sheet(*doc_xy(*q[i]), 0.0068))
    base = np.array(on_sheet(-0.080, -0.086, 0.0068))
    up = 0.26 * (1 - S(t, write[0] - 0.50, write[0] - 0.02)) + 0.085 * S(t, write[1] + 0.02, write[1] + 0.40)
    d = tip - base + np.array((0.55 * up, -0.35 * up, up))
    if 0 < k < 1:
        d += np.array((0, 0, 0.0012 * abs(sin(k * 40))))
    pen = tone(sh.warp("hero", cam, w, move=d, spin=2.2 * sin(k * 17) * (0 < k < 1), pivot=tuple(base)), ex)
    h = up / 0.05
    ps = shift(pen, -16 - 46 * h, 12 + 40 * h)
    im = shade(im, ps, 2, 4, 3 + 7 * h, 10 + 16 * h, 0.46 / (1 + 0.8 * h), 0.30 / (1 + h))
    im = over(pen, im)
    im = over(tone(sh.warp("stuff", cam, w), ex), im)
    return bloom(im, 0.35)


def sign_night(t, T=1.7):
    """Под кредитом твоя подпись: холод, лампа мигает, камера падает на росчерк."""
    k2 = ease(t, -0.1, T, 2.4)
    w = dict(window=(0.10, 0.15, 0.34), shelf=0.15, ceiling=(0.05, 0.07, 0.13), fill=(0.13, 0.19, 0.40), lamp=1.25 * (1 - 0.6 * beat(t, 0.12, 0.03)))
    cam = sign_cam(1.0, k2)
    sh = shot("boss-sign")
    im = tone(sh.warp("desk", cam, w), 0.45)
    a, r = ink_layer(1.0, (0.09, 0.08, 0.22))
    im = quad(im, a, doc_quad(cam, r), 0.95)
    # Красная черта подчёркивает подпись.
    k = S(t, 0.50, 0.85)
    if k > 0:
        b = np.zeros((70, 1260, 4), "f4")
        for i in range(int(1200 * k)):
            y = 34 + 6 * sin(i * 0.011) - i * 0.010
            cv2.circle(b, (28 + i, int(y)), 9 + int(3 * sin(i * 0.05)), (0.80, 0.07, 0.07, 1), -1, cv2.LINE_AA)
        im = quad(im, cv2.GaussianBlur(b, (0, 0), 1.0), doc_quad(cam, (230, 2905, 1490, 2975)), 0.92)
    im = over(tone(sh.warp("stuff", cam, w), 0.45), im)
    return bloom(im, 0.5, 0.64, 28)



# ---------------------------------------------------------------- макет
MQ = dict(window=0.55, ceiling=0.42, fill=0.62, front=0.24)


def behind(cam, t, blur=11, gain=0.75, y0=3.6, z0=-2.15, wide=7.4):
    """Дальний план за макетом: та же вечерняя панорама, сильно не в фокусе."""
    s_ = 1650 / wide
    f = lambda px, py: (-wide / 2 + (px + 20) / s_, y0, z0 + (1060 - py) / s_)
    c = np.array([cam.project(f(*p)) for p in ((600, 300), (1000, 300), (600, 620))])
    a, b = (c[1] - c[0]) / 400, (c[2] - c[0]) / 320
    o = c[0] - a * 600 - b * 300
    return city_at(np.array([a[0], a[1], b[0], b[1], o[0], o[1]]), t, gain, blur, pad=1.5)


def villas(t, at, base=0.10, top=1.0):
    r = {}
    for i, a in enumerate(at):
        on = S(t, a, a + 0.10)
        fl = 1 - 0.55 * beat(t, a + 0.13, 0.025)
        r[f"villa{i}"] = (base + (top - base) * on * fl)
    return r


def paradise(t, T=2.4):
    """Пролёт над макетом: огни вилл зажигаются группами."""
    k = ease(t, -0.25, T + 0.5, 1.9)
    e = lerp(np.array((0.15, -1.50, 0.93)), np.array((0.02, -1.36, 0.77)), k)
    g = lerp(np.array((0.02, 0.200, 0.040)), np.array((-0.01, 0.075, 0.025)), k)
    cam = Cam(e, g, 40, roll=lerp(1.4, -0.8, k))
    sh = shot("maq-over")
    w = dict(MQ, toxic=0.0, **villas(t, (0.28, 0.62, 0.95)))
    im = behind(cam, t)
    for n in ("case", "model", "soil"):
        im = over(tone(sh.warp(n, cam, w), 0.25), im)
    im = over(tone(sh.warp("file", cam, w), 0.25), im)
    return bloom(im, 0.50, 0.66, 24)


def rotx(a):
    c, s_ = cos(a), sin(a)
    return np.array([[1, 0, 0], [0, c, -s_], [0, s_, c]])


def poison(t, T=3.8, drop=1.72):
    """«Помнишь землю под посёлок?» — передняя доска падает, под виллами бочки."""
    k = S(t, 0, drop)
    k2 = ease(t, drop, T, 2.6)
    e = lerp(np.array((0.055, -2.10, 0.455)), np.array((0.02, -1.98, 0.40)), k)
    g = lerp(np.array((0.0, -0.27, -0.045)), np.array((0.0, -0.32, -0.085)), k)
    if t > drop + 0.22:  # доска уже закрыла кадр: дальше нижний ракурс из своего рендера
        e = lerp(np.array((-0.010, -1.95, 0.170)), np.array((-0.040, -1.70, 0.132)), k2)
        g = lerp(np.array((0.0, -0.50, -0.14)), np.array((-0.01, -0.55, -0.195)), k2)
    j = beat(t, drop + 0.30, 0.05)
    cam = Cam(e + np.array((0, 0, 0.012 * j * sin(t * 90))), g, 36, roll=0.5 * j * sin(t * 70))
    sh = shot("maq-cut" if t <= drop + 0.22 else "maq-low")
    tox = S(t, drop + 0.10, drop + 0.55) * (0.92 + 0.14 * sin(t * 7.5) + 0.06 * sin(t * 17))
    lights = villas(t, (-1, -1, -1), 0.1, 0.85 - 0.5 * S(t, drop + 0.2, drop + 0.8))
    w = dict(MQ, toxic=0.95 * tox, **lights)
    q = S(t, drop + 0.1, drop + 0.9)
    w.update(window=tuple(0.55 * c for c in lerp(np.array((1, 1, 1.0)), np.array((0.42, 0.50, 0.72)), q)), ceiling=0.42 - 0.20 * q, front=0.24 + 0.12 * q)
    im = behind(cam, t, gain=lerp(0.75, 0.42, q))
    for n in ("case", "model", "soil"):
        im = over(tone(sh.warp(n, cam, w), 0.25), im)
    if t < drop + 0.42:
        u = max(0.0, (t - drop) / 0.36)
        a = 1.45 * u * u
        hinge = np.array((0, -0.755, -0.40))
        R_ = rotx(a)
        mv = hinge - R_ @ hinge + np.array((0, -0.06 * u, -0.22 * u * u))
        f = tone(shot("maq-cut").warp("file", cam, w, move=mv, rot=R_), 0.25)
        im = over(smear(f, 0, 95 * u if u > 0.05 else 0), im)
    if t > drop + 0.22:
        im = brew(im, t, cam, tox)
    if t > drop:  # пыль от удара
        im = dust(im, t - drop - 0.06, cam.project((0, -0.80, -0.36)))
    return bloom(im, 0.55, 0.60, 26)


def brew(im, t, cam, k):
    """Ядовитая вода живёт: по ней ходит рябь, над ней поднимается зелёный пар."""
    y0 = cam.project((0, -0.74, -0.345))[1]
    x, y = _grid()
    a = im[..., :3]
    u = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2])) * 5, 0, 1) * np.clip((y - y0 + 160) / 60, 0, 1)
    w = np.sin(x * 0.019 + t * 5.2 + 1.9 * np.sin(y * 0.045 - t * 3.1)) * np.sin(x * 0.007 - t * 2.3 + y * 0.03)
    a *= 1 + (0.30 * k * u * w)[..., None]
    r = random.Random(17)
    q = np.zeros((H // 8, W // 8), "f4")
    for _ in range(15):
        p = (r.uniform(0, 1) + t * r.uniform(0.22, 0.40)) % 1
        px = r.uniform(-20, W + 20) + 46 * sin(3 * p + r.uniform(0, 6))
        cv2.circle(q, (int(px / 8), int((y0 + 40 - 470 * p) / 8)), int((46 + 100 * p) / 8), 0.30 * sin(pi * p) ** 1.3, -1)
    q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 6.5), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * k * 1.15
    im[..., :3] = a + (1 - a) * np.clip(q, 0, 1) * np.float32([0.36, 0.62, 0.10])
    return im


def dust(im, t, c, n=46, col=(0.62, 0.50, 0.36)):
    if t <= 0 or t > 1.1:
        return im
    r = random.Random(4)
    a = np.zeros((H // 4, W // 4), "f4")
    for i in range(n):
        x = r.uniform(-1, 1)
        v = r.uniform(0.3, 1)
        px = (c[0] + x * 620 + x * 150 * t) / 4
        py = (c[1] - v * 330 * (1 - exp(-3.2 * t)) + 150 * t * t) / 4
        cv2.circle(a, (int(px), int(py)), int(8 + 26 * t * v), 0.22 * (1 - t / 1.1) * v, -1)
    a = cv2.GaussianBlur(a, (0, 0), 9)
    a = np.clip(cv2.resize(a, (W, H)), 0, 0.5)[..., None]
    im[..., :3] = im[..., :3] * (1 - a) + np.float32(col) * a
    return im


# ---------------------------------------------------------------- VOODOO
VN = (0.0, 0.60, 1.050)
VTIP = (0.030, 0.150, 0.804)


def stage_misha(cam, a, k=1.0):
    """Привязка рисунка Миши: ямка на шее и кончик пальца стоят в мире."""
    x1, y1 = cam.project(VN)
    x2, y2 = cam.project(VTIP)
    s_ = cam.scale(VN) / 1668 * k
    sy = (y2 - y1) / 660
    sh_ = (x2 - x1 - s_ * 13) / 660
    M_ = np.float32([[s_, sh_, x1 - s_ * 680 - sh_ * 905], [0, sy, y1 - sy * 905]])
    return cv2.warpAffine(a, M_, (W, H), flags=cv2.INTER_AREA if s_ < 0.8 else cv2.INTER_LINEAR)


def misha_mirror(d, cam, a, k=0.40, dim=0.30):
    """Миша в чёрном мраморе: перевёрнутый рисунок вместо грубой тени-заместителя."""
    x1, y1 = cam.project(VN)
    _, y2 = cam.project((VN[0], VN[1], 2 * 0.80 - VN[2]))
    s_ = cam.scale(VN) / 1668
    r = cv2.warpAffine(a, np.float32([[s_, 0, x1 - s_ * 680], [0, -s_, y2 + s_ * 905]]), (W, H), flags=cv2.INTER_AREA)
    r = cv2.GaussianBlur(r, (0, 0), 3.0)
    g = np.zeros((H, W), "f4")
    P_ = [cam.project(q) for q in ((-0.74, 0.64, 0.80), (0.74, 0.64, 0.80), (0.74, 0.205, 0.80), (-0.74, 0.205, 0.80))]
    cv2.fillConvexPoly(g, np.int32([[int(c * 16) for c in q] for q in P_]), 1.0, cv2.LINE_AA, 4)
    x, _ = _grid()
    mid = np.exp(-(((x - x1) / (0.36 * cam.scale(VN))) ** 4))[..., None]
    _, y = _grid()
    y0 = cam.project((0.0, 0.64, 0.80))[1]
    r *= np.clip(1.15 - (y - y0) / (0.30 * cam.scale(VN)), 0.0, 1.0)[..., None]  # дальше от края стола отражение гаснет
    g = cv2.GaussianBlur(g, (0, 0), 1.5)[..., None] * d[..., 3:]
    d[..., :3] *= 1 - g * mid * (1 - dim)
    d[..., :3] = d[..., :3] * (1 - g * r[..., 3:] * k) + r[..., :3] * g * k
    # Голова заместителя из рендера отражается светлым пятном перед чертежом: гасим только телесный тон.
    cx, cy = cam.project((0.0, 0.60, 1.6 - 1.22))
    s_ = cam.scale((0.0, 0.60, 0.38))
    e = np.clip(1.6 - np.hypot((x - cx) / (0.17 * s_), (y - cy) / (0.30 * s_)), 0, 1)
    u = np.clip((d[..., 0] - d[..., 2]) / 0.10, 0, 1) * np.clip((d[..., 0] - 0.10) / 0.08, 0, 1)
    pl = np.zeros((H, W), "f4")  # сам чертёж не трогаем
    c_, sn = cos(-0.05), sin(-0.05)
    P_ = [cam.project((0.020 + px * c_ - py * sn, 0.050 + px * sn + py * c_, 0.8010)) for px, py in ((-0.212, 0.152), (0.212, 0.152), (0.212, -0.152), (-0.212, -0.152))]
    cv2.fillConvexPoly(pl, np.int32([[int(c * 16) for c in q] for q in P_]), 1.0, cv2.LINE_AA, 4)
    d[..., :3] *= 1 - (0.80 * e * cv2.GaussianBlur(u, (0, 0), 4) * (1 - pl))[..., None]
    return d


def club_set(cam, t, w, pose, ex=0.25, neon_=1.0):
    sh = shot("club-wide")
    ww = dict(w)
    for i in range(6):
        ww[f"n{i}"] = neon_ * (1 - 0.35 * (sin(t * 37 + i * 2.1) > 0.985))
    im = tone(sh.warp("room", cam, ww), ex)
    im = over(tone(sh.warp("sign", cam, ww), ex), im)
    im = over(tone(sh.warp("chair", cam, ww), ex), im)
    pose = dict(pose, t=t)
    raw = misha(**dict(pose, hands=False))
    b = stage_misha(cam, raw)
    h = stage_misha(cam, misha(**dict(pose, body=False)))
    im = shade(im, b, 10, 12, 8, 30, 0.40, 0.32)
    im = over(b, im)
    d = tone(sh.warp("desk", cam, ww), ex)
    # Рубашка отражается в чёрном мраморе.
    lift = pose.get("lift", 0)
    d = misha_mirror(d, cam, raw)
    d = shade(d, h, 5, 14 + 26 * lift, 3 + 4 * lift, 18, 0.60, 0.42)
    im = over(d, im)
    im = over(h, im)
    return over(tone(sh.warp("stuff", cam, ww), ex), im)


CW = dict(key=1.0, rim=0.9, bar=0.9, lamp=0.9)


def voodoo(t, T=3.85):
    """А это Миша Вуду. Его тошнит от ночных клубов."""
    k = S(t, -0.3, T + 0.2)
    k2 = S(t, 1.75, 2.35)
    e = lerp(np.array((0.16, -2.06, 1.80)), np.array((0.0, -1.66, 1.72)), k)
    g = lerp(np.array((0.03, 0.5, 0.985)), np.array((0.0, 0.52, 0.945)), k)
    e, g = lerp(e, np.array((-0.03, -1.36, 1.62)), k2), lerp(g, np.array((0.01, 0.55, 0.955)), k2)
    cam = Cam(e, g, 37, roll=lerp(-0.8, 0.9, k))
    p = dict(
        tilt=-5 * S(t, 0.55, 0.95) + 7 * S(t, 1.8, 2.3) - 2 * S(t, 3.0, 3.4),
        gaze=-0.2 + 0.85 * S(t, 0.45, 0.62) - 1.15 * S(t, 1.95, 2.10) + 0.5 * S(t, 2.9, 3.05),
        bl=blink(t, 0.50, 2.02, 3.1),
        smile=0.9 - 0.95 * S(t, 1.80, 2.15),
        lift=1 - S(t, 0.10, 0.55) + 0.45 * (S(t, 1.55, 1.75) - S(t, 1.9, 2.1)),
        press=S(t, 0, 0.5),
    )
    return bloom(club_set(cam, t, CW, p), 0.5, 0.62, 26)


def offer(t, T=1.5):
    """Миша предлагает тебе его долю."""
    k = ease(t, -0.15, T, 2.4)
    e = lerp(np.array((-0.10, -1.42, 1.62)), np.array((-0.02, -1.10, 1.50)), k)
    g = lerp(np.array((0.0, 0.50, 0.985)), np.array((0.02, 0.52, 0.960)), k)
    cam = Cam(e, g, 37, roll=lerp(1.2, -0.4, k))
    p = dict(tilt=3 - 6 * S(t, 0.15, 0.5), gaze=0.66 - 1.0 * S(t, 0.10, 0.25), bl=blink(t, 0.16), smile=0.15 + 0.75 * S(t, 0.45, 0.95), lift=0.8 * (S(t, 0.2, 0.55) - S(t, 0.70, 0.95)), press=1.0)
    return bloom(club_set(cam, t + 7, CW, p), 0.5, 0.62, 26)


def rain(im, t, a=0.30, n=150, seed=2, slant=0.10):
    """Дождь перед камерой: тонкие длинные капли в три глубины."""
    r = random.Random(seed)
    q = np.zeros((H // 2, W // 2), "f4")
    for i in range(n):
        d = r.choice((0.55, 0.8, 1.25))
        v = 2100 * d
        x0, ph = r.uniform(-60, W // 2 + 60), r.uniform(0, 1)
        y = ((ph + t * v / (H // 2 + 200)) % 1) * (H // 2 + 200) - 100
        ln = 34 * d
        cv2.line(q, (int(x0 + slant * y), int(y)), (int(x0 + slant * (y + ln)), int(y + ln)), 0.35 + 0.4 * d, 1 if d < 1 else 2, cv2.LINE_AA)
    q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 0.7), (W, H))[..., None] * a
    im[..., :3] = im[..., :3] + (1 - im[..., :3]) * q * np.float32([0.75, 0.85, 1.0])
    return im


def neon(t, T=1.5):
    """Поэтому он открывает ещё один: буквы вспыхивают по одной."""
    k = ease(t, -0.1, T, 2.2)
    e = lerp(np.array((0.42, -5.75, 0.80)), np.array((0.05, -5.0, 1.22)), k)
    g = lerp(np.array((0.05, 0, 1.50)), np.array((0.0, 0, 1.80)), k)
    cam = Cam(e, g, 47, roll=lerp(2.2, 0.0, k))
    w = dict(fill=0.95, lamp=0.9)
    for i in range(6):
        a = 0.16 + 0.095 * i
        on = S(t, a, a + 0.03) * (1 - 0.85 * beat(t, a + 0.07, 0.014) - 0.6 * beat(t, a + 0.12, 0.012))
        if i == 3:
            on *= 1 - 0.7 * beat(t, 1.12, 0.03)
        w[f"n{i}"] = 0.012 + 1.15 * on
    im = tone(shot("neon").warp("room", cam, w), 0.75)
    im = rain(im, t)
    return bloom(im, 0.75, 0.55, 34)


def italy(t, T=1.07):
    k = ease(t, -0.1, T, 2.0)
    cam = Cam(lerp(np.array((0.62, -1.86, 1.16)), np.array((0.22, -1.62, 1.02)), k), lerp(np.array((0.12, 0.35, 0.50)), np.array((0.02, 0.35, 0.545)), k), 42, roll=lerp(-2.0, 0.4, k))
    sh = shot("italy")
    w = dict(key=1.0 + 0.25 * beat(t, 0.25, 0.18), fill=1.0, rim=1.0)
    im = tone(sh.warp("room", cam, w), 0.2)
    for n in ("desk", "stuff"):
        im = over(tone(sh.warp(n, cam, w), 0.2), im)
    return bloom(im, 0.4)


HANKO = (0.096, -0.098)


@lru_cache(1)
def _seal():
    a = cv2.imread(str(A / "P/seal.png"), -1).astype("f4") / 255
    a = a[..., [2, 1, 0, 3]]
    a[..., :3] *= a[..., 3:]
    return a


def japan(t, T=1.1):
    """Дизайнер — японец: печать падает на лист и оставляет красный оттиск."""
    k = ease(t, -0.1, T, 2.0)
    cam = Cam(lerp(np.array((0.10, -0.70, 1.02)), np.array((0.055, -0.52, 0.80)), k), lerp(np.array((0.0, -0.03, 0)), np.array((0.030, -0.060, 0)), k), 40, roll=lerp(4.5, 1.0, k))
    sh = shot("board")
    w = dict(key=0.75, lamp=0.85)
    im = tone(sh.warp("desk", cam, w), 0.05)
    hit = 0.40
    h = 0.16 * (1 - S(t, 0.10, hit)) ** 1.6 + 0.20 * S(t, hit + 0.12, hit + 0.40)
    ofs = 0.22 * S(t, hit + 0.12, hit + 0.45)
    if t > hit:
        s_ = 0.0150
        c_, sn = cos(0.04), sin(0.04)
        P_ = [cam.project((HANKO[0] + (x * c_ - y * sn) * s_, HANKO[1] + (x * sn + y * c_) * s_, 0.0009)) for x, y in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
        im = quad(im, _seal(), P_, 0.94)
    st = tone(sh.warp("hero", cam, w, move=(ofs, -ofs * 0.25, h)), 0.05)
    im = shade(im, shift(st, 30 + 330 * h, 14 + 260 * h), 3, 4, 3 + 60 * h, 10 + 90 * h, 0.5 / (1 + 9 * h), 0.3 / (1 + 6 * h))
    im = over(smear(st, 0, 70 * (S(t, 0.10, hit) - S(t, hit - 0.04, hit)) if t < hit else 0), im)
    return bloom(im, 0.3)


def vault(t, T=1.9):
    """Партнёр забрал взнос: сейф пуст."""
    k = ease(t, -0.1, T, 2.0)
    cam = Cam(lerp(np.array((-0.36, -1.80, 0.25)), np.array((-0.10, -1.16, 0.06)), k), lerp(np.array((0.13, 0.10, -0.085)), np.array((0.02, 0.12, -0.135)), k), 42, roll=lerp(-1.6, 0.6, k))
    sh = shot("safe")
    w = dict(key=0.9, fill=0.9, inner=0.9 * (1 - 0.7 * beat(t, 0.5, 0.03) - 0.4 * beat(t, 0.62, 0.02)))
    im = tone(sh.warp("room", cam, w), 0.35)
    im = over(tone(sh.warp("desk", cam, w), 0.35), im)
    return bloom(im, 0.4)


SKW = dict(key=0.92, rim=0.75, fill=0.9, lamp=0.9, screen=1.0)
# Купюры: свет слабее и холоднее, чтобы гравюра читалась, как на одобренных пачках из Return.
CASH = dict(key=(0.40, 0.47, 0.58), rim=(0.16, 0.10, 0.12), fill=(0.80, 0.95, 1.05), lamp=0.45, screen=1.0)


def crisp(a, g=1.22):
    """Контраст печати: тёмные линии темнее, бумага на месте."""
    k = np.maximum(a[..., 3:], 1e-4)
    c = np.clip(a[..., :3] / k, 0, 1)
    a = a.copy()
    a[..., :3] = np.where(c < 0.86, 0.86 * (c / 0.86) ** g, c) * k
    return a


def half(t, T=2.0, second=False):
    """Половина суммы на столе и звонок. second — вторая половина падает рядом."""
    k = ease(t, -0.1, T, 2.0)
    if second:
        cam = Cam(lerp(np.array((-0.10, -0.80, 0.60)), np.array((0.04, -0.62, 0.44)), k), lerp(np.array((0.0, 0.05, 0.035)), np.array((0.012, 0.060, 0.045)), k), 42, roll=lerp(-1.5, 1.0, k))
        hit = 0.62
        buzz = 0
    else:
        cam = Cam(lerp(np.array((0.16, -0.84, 0.66)), np.array((-0.02, -0.66, 0.47)), k), lerp(np.array((0.0, 0.05, 0.030)), np.array((-0.018, 0.020, 0.035)), k), 42, roll=lerp(2.0, -0.6, k))
        hit = 0.16
        buzz = 1
    sh = shot("stack")
    j = beat(t, hit + 0.05, 0.035)
    ring = S(t, 0.95, 1.0) * (0.5 + 0.5 * (sin(t * 2 * pi * 2.2) > 0))
    w = dict(SKW, screen=1.0 if second else 0.05 + 1.1 * S(t, 0.92, 0.98))
    im = tone(sh.warp("desk", cam, w), 0.2)
    im = over(tone(sh.warp("room", cam, w), 0.2), im)
    cw = dict(CASH, screen=w["screen"])
    if second:
        im = over(crisp(tone(sh.warp("stuff", cam, cw), 0.2)), im)
        h = 0.55 * (1 - min(1.0, t / hit) ** 2) if t < hit else 0.010 * abs(sin((t - hit) * 26)) * exp(-(t - hit) * 11)
        if t > 0.12:
            f = crisp(tone(sh.warp("file", cam, cw, move=(0, 0, h)), 0.2))
            im = shade(im, shift(f, -10 - 260 * h, 20 + 420 * h), 3, 5, 3 + 70 * h, 12 + 120 * h, 0.55 / (1 + 7 * h), 0.35 / (1 + 4 * h))
            im = over(smear(f, 0, 130 * min(1, t / hit) if t < hit else 0), im)
        im = shift(im, 0, 7 * j * sin(t * 80))
        im[..., 3] = 1
    else:
        im = over(crisp(tone(sh.warp("stuff", cam, cw), 0.2)), im)
        # Экран бросает свет на план, корпус дрожит от вибрации.
        x, y = cam.project((0.006, -0.118, 0.012))
        gx, gy = _grid()
        g = np.exp(-(((gx - x) / 330) ** 2 + ((gy - y) / 300) ** 2))[..., None] * 0.10 * w["screen"] * (0.7 + 0.3 * ring)
        im[..., :3] += (1 - im[..., :3]) * g * np.float32([0.45, 0.72, 1.0])
    return bloom(im, 0.45, 0.66, 24)


# ---------------------------------------------------------------- Вадим
HN = (0.0, 0.60, 1.055)


def suit_weave(a, k=0.55):
    """Сукно на пиджаке: переплетение только на синих плоскостях."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    al = np.maximum(a[..., 3], 1e-4)
    u = np.clip(((b - r) / al - 0.03) / 0.05, 0, 1) * np.clip((0.55 - b / al) / 0.12, 0, 1)
    u = cv2.GaussianBlur(u, (0, 0), 1.5)[..., None]
    q = pp._weave("wool").toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., 0].astype("f4") / 255
    q = cv2.resize(q, (430, 430), interpolation=cv2.INTER_AREA)
    q = np.tile(q, (H // 430 + 1, W // 430 + 1))[:H, :W, None]
    q = q / q.mean()
    a = a.copy()
    a[..., :3] *= 1 + (q - 1) * u * k * 1.6
    return a


def three_hundred(t, T=3.3):
    """«Макс, у меня всего триста». Он сказал «всего»."""
    f = 1254 + min(110, t * 30 * 1.10)
    canvas()
    m.c.save()
    q_, ox, oy = 1.12, 262, 40  # холст шире исходного рисунка: видны плечи и рукав
    m.c.scale(q_, q_)
    m.c.translate(ox, oy)
    pp.vadim_call(f)
    m.c.restore()
    a = grab()
    al = a[..., 3:]
    a *= np.clip((al - 0.30) / 0.70, 0, 1) / np.maximum(al, 1e-3)  # цветные отсветы остаются только на самом Вадиме
    a = suit_weave(a)
    k = S(t, -0.2, T)
    cam = Cam(lerp(np.array((0.10, -1.28, 1.36)), np.array((-0.03, -0.96, 1.33)), k), lerp(np.array((0.02, 0.5, 1.15)), np.array((0.0, 0.5, 1.19)), k), 38, roll=lerp(0.8, -0.6, k))
    sh = shot("home-wide")
    w = dict(window=0.9, fill=0.8, lamp=0.95 + 0.02 * sin(t * 8))
    x0, u0 = 0, 0
    im = home_city(cam, t)
    im = over(tone(sh.warp("room", cam, w), 0.15), im)
    x, y = cam.project(HN)
    s_ = cam.scale(HN) / 2750 * 1.02 * 2 / q_
    M_ = np.float32([[s_, 0, x - s_ * (252.5 + ox) * q_], [0, s_, y - s_ * (582.5 + oy) * q_]])
    b = cv2.warpAffine(a, M_, (W, H), flags=cv2.INTER_AREA)
    im = shade(im, b, -12, 12, 9, 34, 0.35, 0.30)
    im = over(b, im)
    im = over(tone(sh.warp("desk", cam, w), 0.15), im)
    im = over(tone(sh.warp("stuff", cam, w), 0.15), im)
    return bloom(im, 0.4)


def home_city(cam, t):
    """Ночная Москва за кухонным окном."""
    f = lambda px, py: (-6.2 + (px + 20) / 1650 * 11.0, 8.0, -2.0 + (1060 - py) / 1100 * 7.3)
    c = np.array([cam.project(f(*p)) for p in ((600, 300), (1000, 300), (600, 620))])
    a, b = (c[1] - c[0]) / 400, (c[2] - c[0]) / 320
    o = c[0] - a * 600 - b * 300
    return city_at(np.array([a[0], a[1], b[0], b[1], o[0], o[1]]), t, 0.9, 5.0, 1.0)


def savings(t, T=1.7):
    """Это всё, что он накопил."""
    k = ease(t, -0.1, T, 1.9)
    cam = Cam(lerp(np.array((0.055, -0.565, 0.61)), np.array((-0.05, -0.44, 0.46)), k), lerp(np.array((-0.030, -0.010, 0.0)), np.array((-0.045, -0.045, 0.0)), k), 42, roll=lerp(2.0, -0.5, k))
    sh = shot("home-tin")
    w = dict(lamp=0.95, window=0.9)
    im = tone(sh.warp("desk", cam, w), 0.1)
    im = over(tone(sh.warp("stuff", cam, w), 0.1), im)
    return bloom(im, 0.35)



# ---------------------------------------------------------------- после увольнения
FW = dict(window=0.95, shelf=0.18, ceiling=0.42, fill=0.62, lamp=1.0)


def fired_cam(u):
    k = S(u, -0.3, 3.4)
    return Cam(lerp(np.array((-0.20, -1.96, 1.44)), np.array((-0.10, -1.66, 1.36)), k), lerp(np.array((0.0, 0.50, 1.00)), np.array((0.02, 0.45, 0.985)), k), 40)


def fired(t, T=1.8):
    """Тебя уволили: пустое кресло и коробка."""
    return bloom(max_set(fired_cam(t), t + 9, FW, 0.32, who=False, name="max-fired"), 0.36)


def stays_face(u):
    return dict(gaze=0.9 - 1.3 * S(u, 0.30, 0.48), bl=blink(u, 0.36, 1.7), smile=1.0 * S(u, 0.70, 1.20), nod=0.5 * S(u, 0.2, 0.5) - 0.7 * S(u, 0.6, 1.0), brow=0.5 * (S(u, 0.75, 0.95) - S(u, 1.5, 1.8)))


def stays_cam(u):
    return boss_cam(S(u, -1.6, 2.4), ((0.24, -1.98, 1.45), (0.04, 0.55, 1.03)), ((0.02, -1.44, 1.38), (0.0, 0.60, 1.09)))


BW = dict(window=1.0, shelf=1.0, ceiling=1.0, fill=1.0, lamp=1.0)


def farewell(t, T=1.45, t0=1.8):
    """Тот же проезд, что и в начале: слева пусто, справа шеф на месте."""
    L_ = dict(cam=lambda u: fired_cam(t0 + u), set=lambda c, u: max_set(c, t0 + u, FW, 0.32, city_=False, who=False, name="max-fired"), ct=t0 + 9)
    R_ = dict(cam=lambda u: stays_cam(u - T), set=lambda c, u: boss_set(c, u - T, BW, face=stays_face(u - T), city_=False))
    return crossing(t, T, L_, R_)


def stays(t, T=2.3):
    """Шеф остался."""
    return bloom(boss_set(stays_cam(t), t, BW, face=stays_face(t), ct=1.8 + 9 + 1.45), 0.40)


if __name__ == "__main__":
    import sys, time

    fn = globals()[sys.argv[1]]
    for q in sys.argv[2:]:
        t0 = time.time()
        im = finish(fn(float(q)), int(float(q) * 30))
        cv2.imwrite(str(OUT / f"{sys.argv[1]}-{q}.png"), im[..., ::-1])
        print(q, round(time.time() - t0, 2), "s")
