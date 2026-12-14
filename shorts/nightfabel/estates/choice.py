"""The seven plots remain fully readable during the three-second decision."""

from shot import *
from subtitles import save


def pace(t):
    if t < 3.86:
        return t
    if t < 4.38:
        return 3.86 + (t - 3.86) * (1 - (t - 3.86) / 1.04)
    if t < 7.86:
        return 4.12
    if t < 8.38:
        return 4.12 + (t - 7.86) ** 2 / 1.04
    return t - 4


def marker(im, cam, t, now):
    if t < 2.6 or t > 5:
        return im
    c = Canvas(im)
    for j, ((x, y), start) in enumerate(zip(plots, times)):
        z = smooth(t, start + 0.38, start + 0.78) * (
            1 - smooth(t, 4.24 + 0.043 * (6 - j), 4.58 + 0.043 * (6 - j))
        )
        if z < 0.04:
            continue
        pin = project(cam, [(x, y, 1.95), (x, y, 2.1 + 1.94 * z)])[0]
        x1, y1 = pin[0]
        x2, y2 = pin[1]
        x2 = x2 + (min(W * 0.739, x2) - x2) * z
        r = W * 0.044 * z
        c.path("843929", [(x1, y1), (x2, y2)], 2.3)
        c.oval("68241617", x2 + 1, y2 + 3, r + 2, r + 2)
        c.oval("fff0c8", x2, y2, r + 2, r + 2)
        c.oval("8f3324", x2, y2, r, r)
        f = skia.Font(typeface, 1.065 * r)
        string = "%02d" % (j + 1)
        c.c.drawString(
            string, x2 - f.measureText(string) / 2, y2 + 0.37 * r, f, c.paint("fff5de")
        )
    if 5.1 <= now < 8.1:
        interval = now - 5.1
        rem = 3 - int(interval + 1e-8)
        x, y = W * 0.473, H * 0.188
        radius = 48 + 4 * math.exp(-(((interval % 1) / 0.11) ** 2))
        c.oval("ee12262a", x, y, radius + 4, radius + 4)
        c.oval("585d5b", x, y, radius, radius, 3)
        c.c.drawArc(
            skia.Rect.MakeXYWH(x - radius, y - radius, 2 * radius, 2 * radius),
            -90,
            360 * (1 - interval / 3),
            False,
            c.paint("ffd180", 5),
        )
        fnt = skia.Font(typeface, 59)
        s = str(rem)
        c.c.drawString(s, x - fnt.measureText(s) / 2, y + 20, fnt, c.paint("fff7e2"))
    return c.output()


def words(t):
    if t < 1.46:
        return "ТЕБЯ УВОЛЯТ/*ЗА ЭТУ ПОДПИСЬ."
    if t < 2.42:
        return "СМОТРИ/*ВНИМАТЕЛЬНО."
    if t < 3.62:
        return "НА КАКОМ ИЗ ЭТИХ/*УЧАСТКОВ"
    if t < 5.1:
        return "ТЫ БЫ НЕ СТАЛ/*СТРОИТЬ ДОМ?"
    if t < 8.1:
        return ""
    if t < 9.78:
        return "Я ДАЛ ТЕБЕ/*ТРИ СЕКУНДЫ."
    return ""


def frame(i):
    now = i / fps
    t = pace(now)
    eye, R, l = camera(t)
    cam = (eye, R, l * (1 - 0.067 * smooth(t, 2.1, 3.8) * (1 - smooth(t, 4.4, 5.48))))
    g = ground(cam, t)
    layer = None
    im = backdrop(g, cam, t, "c", shade(cam, t, True) if t >= 2.19 else None, now)
    if t >= 2.19:
        layer = art(cam, t, True)
        a = layer[:, :, 3:] / np.float32(255)
        im = clip(im * (1 - a) + layer[:, :, :3])
    im = signing(im, cam, t, "c")
    im = final(im, cam, t, "c", layer)
    im = marker(im, cam, t, now)
    save(root + "/choice", i, im, words(now), 0.718, 46)


if __name__ == "__main__":
    for i in map(int, sys.argv[1:]):
        print(i, flush=True)
        frame(i)
