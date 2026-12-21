"""Проба людей: зеркало, дорога, Макс, Кондратьев, Миша. python clip.py <план> <папка> [кадры через запятую]"""

import os
import sys
from functools import lru_cache
from math import cos, exp, pi, sin
from pathlib import Path

import cv2
import numpy as np
import skia
import body

from figure import G, HERE, L, P, R, S, X, glow, m, mix, paint, pop, spath, tr, v

FONT = HERE.parents[3] / "tools/tt_demo_fonts/Montserrat-700.ttf"
PLAN = dict(mirror=63, road=72, max=54, boss=54, misha=60)


@lru_cache(None)
def face():
    return skia.Typeface.MakeFromFile(str(FONT))


def title(rows, i, y=1330, size=74):
    """Титр по строкам: белый и жёлтый капс, обводка."""
    for k, (w, col, a) in enumerate(rows):
        t = (i - a) / 5
        if t <= 0:
            continue
        z = 1 + 0.28 * (1 - S(t)) if t < 1 else 1
        f = skia.Font(face(), size)
        n = f.measureText(w)
        if n > 960:
            f.setSize(size * 960 / n)
            n = f.measureText(w)
        tr(540, y + k * size * 1.16, z)
        for c, st in (("0c0a12", size * 0.21), (col, 0)):
            q = paint(c, 0, st)
            q.setAlphaf(min(1, t * 1.6))
            m.c.drawString(w, -n / 2, size * 0.34, f, q)
        pop()


def finish(i, k=0.38):
    buf = m.v.C.b[:, :, :3].copy()
    bl = m.blur(cv2.subtract(cv2.resize(buf, (270, 480)), (164, 156, 145)), 5.4)
    buf = cv2.addWeighted(buf, 1, cv2.resize(bl, (1080, 1920)), k, 0)
    nz = np.empty((1920, 1080), np.int16)
    cv2.setRNGSeed(i + 1)
    cv2.randn(nz, 0, 2.1)
    return cv2.add(buf, cv2.merge([nz] * 3), dtype=cv2.CV_8U)


# ——— зеркало ———


def lips(i):
    return m.ramp(i, [(0, 0.25), (5, 0.72), (10, 0.34), (16, 0.10), (24, 0.40), (30, 0.22), (38, 0.62), (51, 0.30), (62, 0.40)])


def runner(i, *, wet=True):
    """Место, масштаб и ритм из «Драйва», тело и руки новые."""
    ph = (0.36 * i + 0.36) / (2 * pi)
    sc = 2.84 / (1 + 0.007 * i + 0.00018 * i * i)
    x = -63 - 52 * S(i, 12, 58)
    y = -47 - 9 * sc * m.beat(i, 6, 6) + 26 * S(i, 26, 44)
    tr(x, y, sc, -3 + 3 * S(i, 8, 35))
    st = dict(open=lips(i), sad=0.55 + 0.35 * S(i, 20, 50), up=0.35, wide=0.25 + 0.25 * m.beat(i, 5, 7), blink=max(m.beat(i, 17, 1.05), m.beat(i, 51, 1.1)), gx=0.12)
    body.run_front(ph, st, reach=S(i, 25, 37), legs=False)
    pop()


@lru_cache(None)
def avenue(w, h):
    import drive

    return drive.street.Scene(w, district=drive, height=h)


def mirror(i):
    sc = avenue(960, 690)
    original = m.city

    def city(k, outer):
        if outer:
            return original(k, outer)
        x = 53 + 0.07 * k + 0.0024 * k * k
        eye = np.array([x, -4.41, 1.42 + 0.012 * sin(k * 0.58)])
        im, _, _ = sc.sample(k, (eye, eye + [-1.0, 0.0, 0.0], 64, 0.0, k / 35.0, x))
        im = cv2.convertScaleAbs(cv2.cvtColor(im, cv2.COLOR_BGR2RGBA), alpha=0.93, beta=2.5)
        im = cv2.addWeighted(im, 1, m.blur(cv2.subtract(im, (123, 116, 112, 255)), 12), 0.24, 0)
        im[:, :, 3] = 255
        return m.blur(im, 5.25 - 3.68 * S(k, 11, 57))

    old = m.actor
    m.city, m.actor = city, runner
    try:
        a = cv2.cvtColor(m.frame(i), cv2.COLOR_BGR2RGB)
    finally:
        m.city, m.actor = original, old
    m.begin(1080, 1920)
    m.image(cv2.cvtColor(a, cv2.COLOR_RGB2RGBA), 0, 0, 1080, 1920)
    if i < 27:
        title([("МАКС!", "9fe8ff", 2)], i, 1420, 104)
    else:
        title([("ВАДИМ — ТВОЙ", "ffffff", 28), ("ЛУЧШИЙ ДРУГ.", "ffce4a", 33)], i, 1330)
    return m.v.C.b[:, :, :3].copy()


# ——— дорога: Вадим в полный рост ———


def layer(w, h, f):
    old = m.v.C, m.v.E, m.v.c
    m.begin(w, h)
    m.v.C.b[:] = 0
    f()
    a = m.v.C.b.copy()
    # холст хранит цвет без умножения на прозрачность
    a[:, :, :3] = (a[:, :, :3].astype(np.uint16) * a[:, :, 3:] // 255).astype(np.uint8)
    m.v.C, m.v.E, m.v.c = old
    m.E, m.c = old[1], old[2]
    return a


def road(i):
    sc = avenue(1080, 1920)
    sc.traffic = [q for q in sc.traffic if abs(q[1] + 5.0) > 1.9 or q[0] + q[2] * 2 > 60 or q[0] < 8]
    t = i / 30
    x = 53 + 2.2 * t + 0.9 * t * t
    eye = np.array([x, -5.0, 1.12 + 0.010 * sin(i * 0.9)])
    im, Pm, _ = sc.sample(i, (eye, eye + [-1.0, 0.0, 0.005], 66, 0.012 * sin(i * 0.21), 2 + i / 30, x))
    d = 2.75 + 0.62 * t + 0.62 * t * t
    side = -0.12 + 0.04 * sin(t * 2.4)

    def at(z):
        p = Pm @ np.array([x - d, -5.0 + side, z, 1.0])
        return (0.5 + 0.5 * p[0] / p[3]) * 1080, (0.5 - 0.5 * p[1] / p[3]) * 1920

    # держим Вадима у середины кадра: подбираем полосу
    a0, side = at(0.0)[0], side + 0.1
    side = side - 0.1 + (548 + 26 * sin(t * 2.2) - a0) * 0.1 / (at(0.0)[0] - a0 + 1e-6)
    (gx, gy), (_, ty) = at(0.0), at(1.80)
    k = (gy - ty) / 1262
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGBA)
    im = cv2.convertScaleAbs(im, alpha=0.95, beta=2)
    im = m.blur(im, 3.6 - 1.4 * S(i, 0, 60))
    im = cv2.addWeighted(im, 1, m.blur(cv2.subtract(im, (123, 116, 112, 255)), 12), 0.26, 0)
    im[:, :, 3] = 255
    ph = i * 0.36 / (2 * pi) + 0.12
    st = dict(open=m.ramp(i, [(0, 0.3), (8, 0.8), (14, 0.35), (22, 0.7), (32, 0.25), (44, 0.6), (56, 0.2), (72, 0.3)]), sad=0.9, up=0.4, wide=0.3, blink=m.beat(i, 27, 1.1))
    m.begin(1080, 1920)
    m.image(im, 0, 0, 1080, 1920)
    R(G(0, 1900, "30081a38", "00101a30", "50050c1c"), 0, 0, 1080, 1920)

    def man():
        tr(gx, gy, k)
        tr(0, -1150)
        body.run_front(ph, st, reach=m.v.pulse(i, 30, 42, 200, 201), k=1 - 0.25 * S(i, 40, 72))
        pop()
        pop()

    # отражение и тень под ногами
    a = layer(1080, 1920, man)
    rf = cv2.warpAffine(a, np.float32([[1, 0, 0], [0, -0.92, gy * 1.92]]), (1080, 1920))
    rng = np.random.default_rng(i // 2)
    Y, Xg = np.mgrid[:1920, :1080].astype("f")
    wob = cv2.GaussianBlur(rng.normal(0, 1, (1920, 1)).astype("f"), (0, 0), 3) * 26
    rf = cv2.remap(rf, (Xg + wob * np.clip((Y - gy) / 500, 0, 1)).astype("f4"), Y, cv2.INTER_LINEAR)
    rf = cv2.GaussianBlur(rf, (0, 0), 7)
    fade = (0.42 * np.clip(1 - (Y - gy) / 620, 0, 1) * (Y > gy - 6))[:, :, None]
    rf = (rf * fade).astype(np.uint8).copy()
    m.c.drawImage(skia.Image.fromarray(rf, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType), 0, 0)
    m.c.drawPath(m.path([(gx - 150 * k, gy), (gx - 140 * k, gy - 30 * k, gx + 140 * k, gy - 30 * k, gx + 150 * k, gy), (gx + 140 * k, gy + 32 * k, gx - 140 * k, gy + 32 * k, gx - 150 * k, gy)]), paint("70040712", 16 * k + 2))
    for cx, cy, q, w0 in body.contact(ph):
        if w0:
            x0, y0, r = gx + cx * k, gy + (cy - 1150) * k, 66 * k * q
            m.c.drawPath(m.path([(x0 - r, y0), (x0 - r, y0 - r * 0.24, x0 + r, y0 - r * 0.24, x0 + r, y0), (x0 + r, y0 + r * 0.26, x0 - r, y0 + r * 0.26, x0 - r, y0)]), paint("c0030610", 5 * k + 1))
    m.rain(i, 260, 1100, 1920)
    m.c.drawImage(skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType), 0, 0)
    # брызги из-под подошвы
    for s0 in range(-1, 7):
        t0 = s0 * 8.73 - 1.0
        u = (i - t0) / 11
        if 0.10 < u < 1:
            rg = np.random.default_rng(40 + s0)
            for _ in range(46):
                vx, vy = rg.normal(0, 1), rg.uniform(0.25, 1.1)
                px, py = gx + (-1 if s0 % 2 else 1) * 46 * k + vx * 210 * k * u, gy + 62 * k - k * (330 * vy * u - 420 * u * u)
                if py < gy + 76 * k:
                    m.E("%02xcfe2f5" % int(190 * (1 - u)), px, py, 3.2 * k * (1.4 - vy) + 0.7, 5.5 * k * (1.4 - vy) + 0.8)
    # корма машины Макса впереди, не в фокусе
    q = 10 * sin(i * 0.33)
    glow(150, 1880 + q, 520, "ff1c22", 120)
    glow(930, 1880 + q, 520, "ff1c22", 120)
    m.c.drawPath(m.path([(-40, 1960), (-40, 1786 + q), (240, 1716 + q, 540, 1712 + q), (840, 1716 + q, 1120, 1786 + q), (1120, 1960)]), paint("0b1120", 11))
    m.c.drawPath(m.path([(-40, 1792 + q), (240, 1722 + q, 540, 1718 + q), (840, 1722 + q, 1120, 1792 + q), (1120, 1806 + q), (840, 1738 + q, 540, 1732 + q), (240, 1738 + q, -40, 1806 + q)]), paint("b07f95b4", 6))
    for s in (-1, 1):
        m.c.drawPath(m.path([(540 + s * 330, 1812 + q), (540 + s * 560, 1850 + q), (540 + s * 560, 1900 + q), (540 + s * 345, 1862 + q)]), paint("ff3a34", 9))
    m.rain(i + 40, 90, 1100, 1920)
    R(G(1000, 1920, "00050a18", "00050a18", "66050a18"), 0, 1000, 1080, 1920)
    title([("ТЫ УВОЗИШЬ", "ffffff", 6), ("ВСЕ ЕГО ДЕНЬГИ.", "ffce4a", 14)], i, 1590)
    return finish(i)


# ——— кабинеты и бар ———


def skyline(seed, zoom, lit):
    rng = np.random.default_rng(seed)
    R(G(0, 1150, "4b4a78", "a5688a", "f0986c", "ffc987"), 0, 0, 1080, 1200)
    glow(820, 900, 560, "ffd38a", 120)
    for d, (y0, col, lo, hi, win) in enumerate(((1100, "8a6286", 160, 420, 0), (1130, "5b4a74", 260, 640, 1), (1160, "2f3052", 330, 860, 1))):
        x = -60
        while x < 1140:
            w = rng.integers(90, 190)
            h = rng.integers(lo, hi)
            R(col, x, y0 - h, x + w, 1300)
            if win:
                for yy in range(int(y0 - h + 26), 1200, 34):
                    for xx in range(int(x + 14), int(x + w - 18), 30):
                        if rng.random() < lit * (0.5 + 0.5 * d / 2):
                            R(("ffd68c", "ffb868", "ffe9ba")[rng.integers(3)], xx, yy, xx + 16, yy + 17)
            x += w + rng.integers(4, 40)


@lru_cache(None)
def office(kind):
    m.begin(1080, 1920)
    skyline(3 if kind == "max" else 11, 1, 0.45)
    a = m.blur(m.v.C.b.copy(), 7)
    m.begin(1080, 1920)
    m.image(a, 0, 0, 1080, 1920)
    for x in (92, 992) if kind == "max" else (140, 960):
        R(X(x - 22, x + 22, "0b0d18", "2a2c42", "0a0b14"), x - 22, 0, x + 22, 1300)
        L("d0ffb77a", 2.5, (x + 21, 0), (x + 21, 1300))
    R(G(1170, 1300, "2a1d2a", "120d18"), 0, 1170, 1080, 1420)
    L("90ffb77a", 3, (0, 1171), (1080, 1171))
    # кресло
    c = ("1b2a3c", "31475e", "0c1420", "5a7a94") if kind == "max" else ("6b3a26", "93573a", "331a16", "d39a68")
    P(G(420, 1400, c[1], c[0], c[2]), (250, 1420), (228, 560, 250, 470, 356, 446), (540, 418, 724, 446), (830, 470, 852, 560, 830, 1420))
    for y in (640, 800, 960):
        L("a0" + c[2], 6, (262, y), (540, y + 24, 820, y))
        L("70" + c[3], 2, (264, y + 7), (540, y + 31, 818, y + 7))
    L("c0" + c[3], 3.5, (252, 700), (240, 500, 360, 452), (540, 426, 700, 450))
    return m.v.C.b.copy()


@lru_cache(None)
def bar():
    rng = np.random.default_rng(5)
    m.begin(1080, 1920)
    R(G(0, 1300, "2a1020", "5a1f30", "2c1024"), 0, 0, 1080, 1920)
    for y in (330, 560, 790, 1020):
        glow(540, y - 40, 720, "ff9a4a", 90)
        x = -10
        while x < 1090:
            w = rng.integers(26, 44)
            h = rng.integers(110, 168)
            col = ("9a3d2c", "3f7a72", "c98a3a", "6a2f56", "d9b27a", "2e4f7a")[rng.integers(6)]
            P(X(x, x + w, "2a1420", col, "2a1420"), (x, y), (x, y - h * 0.62), (x + w * 0.34, y - h * 0.74), (x + w * 0.36, y - h), (x + w * 0.64, y - h), (x + w * 0.66, y - h * 0.74), (x + w, y - h * 0.62), (x + w, y))
            R("e8d3b0", x + 3, y - h * 0.42, x + w - 3, y - h * 0.2)
            x += w + rng.integers(4, 14)
        R(G(y, y + 22, "e8a35e", "6a3222"), 0, y, 1080, y + 18)
    a = m.blur(m.v.C.b.copy(), 9)
    m.begin(1080, 1920)
    m.image(a, 0, 0, 1080, 1920)
    for x in (170, 900):
        L("20141c", 6, (x, 0), (x, 250))
        glow(x, 300, 330, "ffb45a", 210)
        m.E("fff0c8", x, 300, 46, 52)
    glow(1010, 760, 520, "ff2f8a", 120)
    glow(40, 980, 460, "7a3cff", 70)
    return m.v.C.b.copy()


def table(kind, i):
    y = 1470 if kind == "misha" else 1392
    c = dict(max=("1c4a4c", "0f2f33", "caa25a"), boss=("1c4638", "0e2a22", "caa25a"), misha=("7a3a26", "3a1a16", "e2a060"))[kind]
    P(G(y, 1920, c[0], c[1], "070b10"), (-20, y + 22), (1100, y + 22), (1100, 1940), (-20, 1940))
    R(G(y, y + 34, "9a5a36", "5a2d20"), -20, y, 1100, y + 30)
    L("b0ffc890", 2.4, (-20, y + 1), (1100, y + 1))
    L("90" + c[2], 3, (-20, y + 66), (1100, y + 66))


def portrait(kind, i):
    n = PLAN[kind]
    t = i / 30
    u = i / n
    z = 1.0 + 0.075 * S(u)
    m.begin(1080, 1920)
    bg = office(kind) if kind != "misha" else bar()
    tr(540, 800, 1 + 0.03 * S(u))
    m.image(bg, -560, -830, 1120, 1991)
    pop()
    bl = max(m.beat(i, 19, 1.1), m.beat(i, 46, 1.1))
    if kind == "max":
        a = S(i, 8, 22)
        st = dict(yaw=mix(-0.26, 0.20, a), smirk=0.8 * S(i, 20, 32), smile=0.55 * S(i, 18, 30), cock=0.7 * S(i, 20, 32), gx=mix(-0.5, 0.15, S(i, 5, 15)), blink=bl, roll=mix(2, -4, a))
        tr(520, 690, 1.70 * z)
        body.sit_max(t, st, "ffbf78", "ff9a62")
    elif kind == "boss":
        a = S(i, 10, 26)
        st = dict(yaw=mix(0.16, -0.10, a), angry=0.25 + 0.55 * S(i, 14, 28), squint=0.2 * a, open=0.5 * max(0, sin(i * 0.55)) * m.v.pulse(i, 24, 27, 42, 45), gx=mix(0.4, 0.05, S(i, 8, 16)), blink=bl, roll=mix(-1, 3, a))
        tr(545, 710, 1.72 * z)
        body.sit_boss(t, st, "ffbf78", "ff9a62")
    else:
        w = 0.5 - 0.5 * cos(i * 0.26)
        st = dict(yaw=0.16 * sin(i * 0.07), smile=0.75, smirk=0.25, cock=0.5, up=0.2, open=0.15 + 0.4 * abs(sin(i * 0.42)) * m.v.pulse(i, 6, 10, 48, 54), blink=bl, roll=4 + 3 * sin(i * 0.13))
        tr(585, 720, 1.52 * z)
        body.stand_misha(t, st, "ffbf78", "ff4f9a", w * m.v.pulse(i, 4, 14, 52, 60))
    pop()
    front = kind in ("max", "boss")
    if front:
        table(kind, i)
        # кисти лежат на столе: рисуются поверх столешницы
        m.c.save()
        m.c.clipRect(skia.Rect.MakeLTRB(0, 1392, 1080, 1920))
        tr(*((520, 690) if kind == "max" else (545, 710)), (1.70 if kind == "max" else 1.72) * z)
        (body.sit_max if kind == "max" else body.sit_boss)(t, dict(st), "ffbf78", "ff9a62", only_hands=True)
        pop()
        m.c.restore()
    else:
        table(kind, i)
    cap = dict(max=[("ТЫ — МАКС АНДРЕЕВ.", "ffffff", 4), ("ТЕБЕ 29.", "ffce4a", 22)], boss=[("ШЕФ СОБРАЛСЯ", "ffffff", 4), ("НА ПЕНСИЮ.", "ffce4a", 14)], misha=[("А ЭТО", "ffffff", 4), ("МИША ВУДУ.", "ffce4a", 10)])[kind]
    title(cap, i, 1735)
    return finish(i, 0.30)


def frame(shot, i):
    return dict(mirror=mirror, road=road).get(shot, lambda k: portrait(shot, k))(i)


if __name__ == "__main__":
    shot, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    ids = [int(q) for q in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(PLAN[shot])
    for i in ids:
        cv2.imwrite(str(out / f"{shot}{i:03d}.jpg"), cv2.cvtColor(frame(shot, i), cv2.COLOR_RGB2BGR), [1, 97])
