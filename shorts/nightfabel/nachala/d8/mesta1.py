"""Мусоровоз изнутри, телефон, Москва-Сити ночью."""
from math import cos, pi, sin

import numpy as np
import skia

import lyudi as Ly
from kit import (H, W, Cam, E3, Layer, S, bokeh, bump, col, gold, lerpc, m, noise, poly, radial, ray, rect, specks, tag, text, vgrad)


# ——— мусоровоз ———

def truck_room(c, t, cam, press=0.0, light=1.0, focus=0.0):
    """Кузов изнутри: рёбра стенок сходятся в глубину, сверху щели со светом, гора мешков.

    press 0…1 — плита пресса наезжает из глубины. focus 0…1 — кадр из расфокуса в резкость.
    """
    blur = 22 * (1 - focus)
    vx, vy = W / 2 + 40, H * 0.40

    def back():
        cc = m.c
        vgrad(cc, -200, -200, W + 200, H + 200, ["0b100c", "141a10", "07090a"], [0, 0.55, 1])
        # дальняя стенка — тёмный прямоугольник в глубине
        rect(cc, vx - 230, vy - 300, vx + 230, vy + 260, "0f140e")
        # рёбра на стенах и потолке сходятся к точке схода
        for i in range(-9, 10):
            x = vx + i * 260
            poly(cc, [(vx + i * 26, vy - 300), (vx + i * 26 + 10, vy - 300), (x + 60, -300), (x - 20, -300)], "1c2418")
            poly(cc, [(vx + i * 26, vy + 260), (vx + i * 26 + 10, vy + 260), (x + 70, H + 300), (x - 10, H + 300)], "10160e")
        for k in range(-4, 5):
            y = vy + k * 70
            poly(cc, [(vx - 230, y), (vx - 230, y + 12), (-200, vy + k * 700 + 120), (-200, vy + k * 700)], "1a2216")
            poly(cc, [(vx + 230, y), (vx + 230, y + 12), (W + 200, vy + k * 700 + 120), (W + 200, vy + k * 700)], "182014")
        # щели сверху: тонкие яркие полосы и лучи вниз
        for j, x in enumerate((250, 470, 690, 860)):
            a = light * (0.75 + 0.25 * sin(t * 1.7 + j))
            poly(cc, [(x - 60, 70 + j * 18), (x + 60, 64 + j * 18), (x + 60, 74 + j * 18), (x - 60, 80 + j * 18)], lerpc("6a7448", "f6f0c0", a))
            ray(cc, x, 76 + j * 18, pi / 2 + 0.08 * (j - 1.5), 0.10, 1500, "e8e6a8", 0.16 * a)

    cam.push(0.5)
    if blur > 1:
        Lb = Layer()
        with Lb:
            back()
        Lb.put(blur * 0.7)
    else:
        back()
    Cam.pop()
    # плита пресса из глубины
    if press > 0:
        cam.push(0.7)
        k = 0.25 + 1.6 * press ** 1.6
        cx, cy = vx, vy + 40
        x0, y0, x1, y1 = cx - 520 * k, cy - 620 * k, cx + 520 * k, cy + 560 * k
        pl = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [col("4a4f46"), col("2a2e28"), col("15170f")]))
        m.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pl)
        m.c.save()
        m.c.clipRect(skia.Rect.MakeLTRB(x0, y1 - 160 * k, x1, y1))
        for s in range(-12, 13):
            xx = cx + s * 90 * k
            poly(m.c, [(xx, y1 - 160 * k), (xx + 45 * k, y1 - 160 * k), (xx - 115 * k, y1), (xx - 160 * k, y1)], "e8b318")
        m.c.restore()
        rect(m.c, x0, y1 - 168 * k, x1, y1 - 160 * k, "0c0c0a")
        for s in (-1, 1):
            rect(m.c, cx + s * 380 * k - 30 * k, y0 + 90 * k, cx + s * 380 * k + 30 * k, y1 - 200 * k, "202420")
        for s in range(5):
            radial(m.c, x0 + (s + 0.5) * (x1 - x0) / 5, y0 + 60 * k, 30 * k, "fff2b0", 0.4 * light)
        Cam.pop()
    # гора мусора у камеры
    cam.push(1.0)
    rng = np.random.default_rng(3)
    for i in range(38):
        x = rng.uniform(-200, W + 200)
        y = H * 0.62 + rng.uniform(0, 900) + 16 * sin(t * 0.8 + i) * press
        r = rng.uniform(110, 260)
        base = ["10140e", "0c100c", "1a1e16", "141c18", "1e1a12"][i % 5]
        m.c.drawOval(skia.Rect.MakeXYWH(x - r, y - r * 0.7, 2 * r, 1.4 * r), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x - r * 0.3, y - r * 0.4), r * 1.3, [col(lerpc(base, "5a6a48", 0.5 * light)), col(base), col("050605")])))
        # блик на плёнке пакета
        p = skia.Path()
        p.moveTo(x - r * 0.5, y - r * 0.35)
        p.quadTo(x - r * 0.1, y - r * 0.62, x + r * 0.3, y - r * 0.4)
        m.c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=(int(90 * light) << 24) + 0xd8e8b0, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3)))
    # бутылка, банка — блестят
    for (x, y, a) in ((260, 1380, -0.5), (780, 1460, 0.4), (520, 1640, 0.1)):
        m.c.save()
        m.c.translate(x, y)
        m.c.rotate(a * 57)
        m.c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-40, -110, 40, 110), 30, 30), skia.Paint(AntiAlias=True, Color=col("a0587a4a")))
        rect(m.c, -12, -100, -2, 90, "70e8f0c8")
        m.c.restore()
    Cam.pop()
    # пыль в лучах
    specks(m.c, t, 70, 11, (0, 0, W, H * 0.8), "eef0c0", 1.2, 3.2, 0.5 * light, drift=(4, 12))


def eyelids(c, k):
    """Веки: k=0 закрыты, k=1 открыты."""
    if k >= 1:
        return
    h = (1 - k) * H * 0.55
    pa = skia.Paint(AntiAlias=True, Color=col("000000"), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
    p = skia.Path()
    p.moveTo(-300, -300)
    p.lineTo(W + 300, -300)
    p.lineTo(W + 300, h - 40)
    p.quadTo(W / 2, h + 160, -300, h - 40)
    p.close()
    c.drawPath(p, pa)
    p = skia.Path()
    p.moveTo(-300, H + 300)
    p.lineTo(W + 300, H + 300)
    p.lineTo(W + 300, H - h + 40)
    p.quadTo(W / 2, H - h - 160, -300, H - h + 40)
    p.close()
    c.drawPath(p, pa)


def truck_open(c, t, u, d, cam):
    """«Представь: ты открываешь глаза в темноте» — веки дважды открываются, кадр из расфокуса."""
    k = 0.55 * S(t, 0.25, 0.7) - 0.25 * bump(t, 0.95, 0.12) + 0.7 * S(t, 1.1, 1.9)
    truck_room(c, t, cam, 0.0, light=0.5 + 0.5 * S(t, 0.4, 2.0), focus=S(t, 0.9, 2.2))
    eyelids(c, min(1, k))


def truck_trash(c, t, u, d, cam):
    truck_room(c, t + 2.4, cam, 0.06 * u, light=1.0, focus=1.0)


def truck_press(c, t, u, d, cam):
    truck_room(c, t + 4.2, cam, 0.15 + 0.55 * E3(u), light=1.0, focus=1.0)
    # искры у направляющих
    rng = np.random.default_rng(int(t * 30) % 9)
    for i in range(16):
        x, y = 540 + rng.uniform(-420, 420), 620 + rng.uniform(-80, 80)
        a = rng.uniform(-pi, 0)
        L = rng.uniform(30, 120)
        m.c.drawLine(x, y, x + cos(a) * L, y + sin(a) * L + 40, skia.Paint(AntiAlias=True, StrokeWidth=3, Color=col("ffd27a"), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5)))


def truck_suit(c, t, u, d, cam):
    """Взгляд вниз на свой костюм: лацкан, галстук, грязь; цена золотом."""
    vgrad(c, 0, 0, W, H, ["0a0e0a", "121812", "060806"])
    cam.push(1.0)
    Ly.bust("maxd", dict(), 540, -560, 3.3, warm="d8e0a0", rim="9fd0a8", body=True, hem=760)
    # голова за кадром — закрываем верх тенью
    vgrad(m.c, -200, -400, W + 200, 260, ["ff060806", "00060806"])
    Cam.pop()
    radial(c, 820, 300, 520, "e8e6a8", 0.12)
    k = S(t, 0.35, 0.9)
    if k > 0:
        gold(c, "€ 5 000", 540, 1120, 190 * (0.9 + 0.1 * k), alpha=k)
        tag(c, "КОСТЮМ", 540, 1200, 34, alpha=k)


def truck_max(c, t, u, d, cam):
    """Ты кричишь в телефон: лицо снизу светит экран, вокруг мусор и тьма."""
    vgrad(c, 0, 0, W, H, ["0a0e0a", "10160e", "040504"])
    cam.push(0.4)
    radial(m.c, 540, 300, 700, "5a6a40", 0.25)
    for x in (200, 520, 860):
        ray(m.c, x, -40, pi / 2 + 0.1, 0.06, 1200, "d8dca0", 0.10)
    Cam.pop()
    sh = noise(t * 9) * 6
    shout = S(t, 1.0, 1.25) * (1 - S(t, 2.4, 2.8))
    st = dict(Ly.EX["shout"]) if shout > 0.5 else dict(Ly.EX["shock"])
    st["open"] = 0.35 + 0.65 * shout * (0.75 + 0.25 * abs(sin(t * 9)))
    st["yaw"] = -0.08 + 0.05 * sin(t * 1.3)
    st["nod"] = -0.08
    cam.push(1.0)
    Ly.bust("maxd", st, 540 + sh, 820, 3.6, warm="bfe0ff", rim="a6c890", rk=1.3, hem=520)
    Cam.pop()
    # экран снизу
    radial(c, 560, 1820, 760, "cfe6ff", 0.55)
    rect(c, 300, 1700, 780, 2100, "e8f2ff")
    # капли пота блестят
    for (x, y) in ((420, 640), (690, 700)):
        radial(c, x + sh, y + 30 * (t % 1.2), 10, "ffffff", 0.6)


def phone_screen(c, x, y, s, title, sub, timer, k=1.0, call=True, glow=1.0, avatar=None, incoming=False, t=0.0):
    """Экран iPhone 4S (2012): вызов. Рисуется в (x, y) — центр экрана."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    radial(c, 0, 0, 900, "9ec8ff", 0.25 * glow)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-330, -640, 330, 640), 70, 70), skia.Paint(AntiAlias=True, Color=col("0d0f12")))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-330, -640, 330, 640), 70, 70), skia.Paint(AntiAlias=True, Color=col("5a6470"), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
    radial(c, 0, 560, 40, "222831", 1.0)
    c.drawCircle(0, 560, 34, skia.Paint(AntiAlias=True, Color=col("30363e"), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    sr = skia.Rect.MakeLTRB(-290, -470, 290, 470)
    c.drawRect(sr, skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, -470), (0, 470)], [col("2a3646"), col("101820"), col("06080c")])))
    c.save()
    c.clipRect(sr)
    rect(c, -290, -470, 290, -260, "a0000000")
    text(c, title, 0, -380, 54, "ffffff", "Manrope-SemiBold.ttf", shadow=0.3)
    text(c, sub, 0, -312, 36, "c8d0da", "Manrope-SemiBold.ttf", shadow=0)
    if timer:
        text(c, timer, 0, -200, 40, "ffffff", "Manrope-SemiBold.ttf", shadow=0)
    if avatar:
        avatar()
    if incoming:
        rect(c, -290, 230, 290, 470, "b0000000")
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-250, 300, 250, 400), 22, 22), skia.Paint(AntiAlias=True, Color=col("2a2e34")))
        kk = (t * 0.8) % 1
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-240 + 380 * S(kk, 0, 0.6), 310, -150 + 380 * S(kk, 0, 0.6), 390), 18, 18), skia.Paint(AntiAlias=True, Color=col("4ad05a")))
        text(c, "сдвиньте для ответа", 30, 362, 30, "d8dce0", "Manrope-SemiBold.ttf", shadow=0)
    elif call:
        for i, lab in enumerate(("выкл. звук", "клавиши", "динамик", "добавить", "FaceTime", "контакты")):
            cx, cy = -190 + (i % 3) * 190, -60 + (i // 3) * 170
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 84, cy - 70, cx + 84, cy + 70), 16, 16), skia.Paint(AntiAlias=True, Color=col("5a2a3440")))
            text(c, lab, cx, cy + 50, 22, "c8d0da", "Manrope-SemiBold.ttf", shadow=0)
            radial(c, cx, cy - 12, 22, "e6eef8", 0.5)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-250, 300, 250, 400), 22, 22), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 300), (0, 400)], [col("f05a50"), col("c42a22")])))
        text(c, "Завершить", 0, 366, 40, "ffffff", "Manrope-SemiBold.ttf", shadow=0)
    c.restore()
    # блик на стекле
    p = skia.Path()
    p.moveTo(-330, -640)
    p.lineTo(120, -640)
    p.lineTo(-330, 100)
    p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=col("14ffffff")))
    c.restore()


def phone_call(c, t, u, d, cam):
    """«Дышите глубже» — экран вызова 112, волна голоса, спокойный ответ."""
    vgrad(c, 0, 0, W, H, ["080b08", "0e140e", "050605"])
    bokeh(c, t, 14, 4, (0, 0, W, H), ["8ea870", "c8d8a0"], 30, 90, 0.18)
    cam.push(1.0)
    sec = 47 + int(t)
    phone_screen(m.c, 540, 900, 1.25, "Экстренный вызов", "112", f"00:{sec:02d}", glow=1.0)
    # волна голоса оператора
    for i in range(40):
        x = 540 - 330 + i * 17
        a = (0.3 + 0.7 * abs(sin(t * 7 + i * 0.7)) * bump((t * 2.2 + i * 0.03) % 2, 1, 0.5)) * S(t, 0.6, 0.9)
        rect(m.c, x, 760 - 90 * a, x + 9, 760 + 90 * a, "8fe0a0")
    Cam.pop()


# ——— Москва-Сити ———

TOWERS = [  # x, ширина, высота, тип — силуэты башен Сити (без точной копии)
    (180, 150, 980, "spire"), (330, 120, 1180, "gold"), (470, 170, 1420, "fed"), (640, 140, 1290, "twist"), (790, 160, 1080, "box"), (930, 130, 900, "box"), (80, 110, 720, "box"), (1040, 120, 760, "box"),
]


def tower(c, x, w, h, kind, base_y, lit, t, seed):
    top = base_y - h
    cols = dict(gold=("b48a4c", "6a4a2a", "2a1c12"), fed=("3e5a78", "1e2c40", "0c121c"), twist=("4a6a80", "22344a", "0e1622"), spire=("3c5268", "1c2838", "0a1018"), box=("2c3c50", "182230", "0a0e16"))[kind]
    p = skia.Path()
    if kind == "spire":
        p.moveTo(x - w / 2, base_y)
        p.lineTo(x - w / 2, top + 120)
        p.lineTo(x, top - 90)
        p.lineTo(x + w / 2, top + 120)
        p.lineTo(x + w / 2, base_y)
    elif kind == "fed":
        p.moveTo(x - w / 2, base_y)
        p.lineTo(x - w / 2 + 20, top + 60)
        p.lineTo(x, top - 160)
        p.lineTo(x + w / 2 - 20, top + 60)
        p.lineTo(x + w / 2, base_y)
    elif kind == "twist":
        p.moveTo(x - w / 2, base_y)
        p.cubicTo(x - w / 2 - 30, base_y - h * 0.4, x - w / 2 + 40, base_y - h * 0.7, x - w / 2 + 10, top)
        p.lineTo(x + w / 2 - 10, top + 30)
        p.cubicTo(x + w / 2 + 30, base_y - h * 0.7, x + w / 2 - 40, base_y - h * 0.4, x + w / 2, base_y)
    else:
        p.moveTo(x - w / 2, base_y)
        p.lineTo(x - w / 2, top + (40 if kind == "gold" else 0))
        p.lineTo(x - w / 4, top)
        p.lineTo(x + w / 2, top + (60 if kind == "gold" else 0))
        p.lineTo(x + w / 2, base_y)
    p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - w / 2, top), (x + w / 2, base_y)], [col(cols[0]), col(cols[1]), col(cols[2])])))
    c.save()
    c.clipPath(p, True)
    rng = np.random.default_rng(seed)
    for r in range(int(h / 26)):
        for q in range(int(w / 22)):
            if rng.random() < lit:
                fl = 0.6 + 0.4 * sin(t * rng.uniform(0.2, 1.4) + r)
                cc = "ffd890" if rng.random() < 0.7 else "c8e4ff"
                rect(c, x - w / 2 + 6 + q * 22, base_y - 20 - r * 26, x - w / 2 + 18 + q * 22, base_y - 8 - r * 26, f"{int(200 * fl):02x}" + cc)
    # блик по грани
    poly(c, [(x - w / 2, top), (x - w / 2 + w * 0.18, top), (x - w / 2 + w * 0.18, base_y), (x - w / 2, base_y)], "26ffffff")
    c.restore()
    radial(c, x, top - (90 if kind in ("spire", "fed") else 0), 26, "ff4a3a", 0.8 * (0.5 + 0.5 * sin(t * 3 + seed)))


def city(c, t, cam, lit=0.35, dusk=0.0, fog=0.5, base=1400):
    """Ночной Сити: небо, дальние огни, башни, река с отражением, туман."""
    cam.push(0.15)
    vgrad(c, -300, -300, W + 300, base + 200, [lerpc("0a1428", "2a2040", dusk), lerpc("1a2c52", "a25a46", dusk), lerpc("3a3a5a", "f0a060", dusk)], [0, 0.65, 1])
    for i in range(60):
        rng = np.random.default_rng(i)
        radial(c, rng.uniform(-200, W + 200), rng.uniform(0, base * 0.5), 2, "ffffff", 0.5 * (1 - dusk) * rng.random())
    Cam.pop()
    cam.push(0.35)
    rng = np.random.default_rng(5)
    for i in range(40):
        x = -300 + i * 45
        h = rng.uniform(120, 360)
        rect(c, x, base - h, x + 40, base + 10, "101a2c")
        for q in range(int(h / 30)):
            if rng.random() < 0.4:
                rect(c, x + 8, base - h + q * 30 + 8, x + 16, base - h + q * 30 + 16, "c0ffc880")
    Cam.pop()
    cam.push(0.6)
    for j, (x, w, h, kind) in enumerate(TOWERS):
        tower(c, x, w, h, kind, base, lit, t, j + 7)
    Cam.pop()
    cam.push(0.8)
    vgrad(c, -400, base, W + 400, H + 400, ["101a30", "070a14"])
    for j, (x, w, h, kind) in enumerate(TOWERS):
        for q in range(14):
            y = base + 30 + q * 34
            rect(c, x - w / 2 + 20 + 14 * sin(t * 1.6 + q), y, x + w / 2 - 20 + 14 * sin(t * 1.3 + q * 1.4), y + 8, f"{int(110 * (1 - q / 14)):02x}ffd08a")
    Cam.pop()
    vgrad(c, -400, base - 360, W + 400, base + 120, ["00203050", f"{int(150 * fog):02x}6a7a9a", "00203050"])


def city_fly(c, t, u, d, cam):
    """«А ведь месяц назад тебе завидовала вся Москва» — пролёт к Сити, огни зажигаются."""
    city(c, t, cam, lit=0.15 + 0.45 * S(u, 0.0, 0.7), dusk=0.15, fog=0.6)
    text(c, "МЕСЯЦ НАЗАД", 80, 200, 34, "f6c14d", "Oswald-Medium.ttf", align="l", shadow=0.6, alpha=S(t, 0.1, 0.5))
    radial(c, 64, 188, 9, "ff4a3a", S(t, 0.1, 0.5))
