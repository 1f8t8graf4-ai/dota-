"""Второй этаж детской больницы: камера в конце «привела тебя в детскую больницу» поднимается к вывеске, а над ней была голая стена и дневное небо.
Рустованная стена, окна палат с рамами, занавесками, подоконниками и цветами, две лампы над вывеской, водосток."""
from bolnitsa14 import *
import bolnitsa14, s16_kadry as KC

STENA = mat2("5c7092", "42547a", "26324f", "121a2e", "b0c4e0", "384a68", hard=0, hiw=0.10, line=0.30)
POYAS = mat2("8094b4", "5c7096", "303e60", "18223a", "c8d8f0", "4c5e80", hard=0, hiw=0.25, line=0.30)
BELAYA = mat2("d0dae8", "a4b2c8", "5c6a88", "2c3650", "f4f8ff", "8898b4", hard=0, hiw=0.35, line=0.30)
TEPLO = mat2("ffd48c", "f8bc6c", "d8904c", "a86838", "fff0c8", "ffd08c", hard=0, hiw=0.2, line=0.0)
TEPLO2 = mat2("f0b468", "d89850", "ac703c", "80502c", "ffe4b0", "e8a860", hard=0, hiw=0.2, line=0.0)
NOCH = mat2("3c5478", "2c4060", "1a2840", "0e1626", "90b0d8", "34486c", hard=0, hiw=0.6, line=0.0)
SHTORA = [mat2("e87c94", "c85c78", "80344c", "401828", "ffc0cc", "d8708c", hard=0, hiw=0.15, line=0.25), mat2("6cb8c0", "4894a0", "245460", "102c34", "b8ecf0", "4c9ca8", hard=0, hiw=0.15, line=0.25)]
GORSH = mat2("d07c50", "ac5c38", "643020", "341810", "ffc0a0", "b86840", hard=0, hiw=0.2, line=0.3)
LIST = mat2("5ca45c", "3c8048", "1c4830", "0c2418", "a8dc98", "448850", hard=0, hiw=0.2, line=0.3)
LAMPA = mat2("fff4d0", "ffe8b0", "ffd890", "f0c070", "ffffff", "ffecc0", hard=0, hiw=0.2, line=0.0)
Y = 6.4


def okno(g, x, z, svet, sh, cvety):
    w, h = 1.06, 1.34
    rbox(g, (x, Y - 0.10, z), (w + 0.26, 0.10, h + 0.26), 0.02, POYAS, n=2)  # наличник
    rbox(g, (x, Y - 0.146, z), (w + 0.02, 0.012, h + 0.02), 0.003, svet, n=1)
    if sh is not None:
        for s in (-1, 1):  # занавеска складками, подхвачена к раме
            for i in range(4):
                g.tube([(x + s * (w / 2 - 0.035 - 0.058 * i), Y - 0.168, z + h / 2 - 0.02), (x + s * (w / 2 - 0.030 - 0.046 * i), Y - 0.176, z + 0.05), (x + s * (w / 2 - 0.028 - 0.020 * i), Y - 0.172, z - 0.22), (x + s * (w / 2 - 0.030 - 0.034 * i), Y - 0.168, z - h / 2 + 0.03)], 0.034, sh, 10)
    for s in (-1, 1):
        rbox(g, (x + s * w / 2, Y - 0.19, z), (0.075, 0.09, h + 0.07), 0.012, BELAYA, n=2)
        rbox(g, (x, Y - 0.19, z + s * h / 2), (w + 0.07, 0.09, 0.075), 0.012, BELAYA, n=2)
    rbox(g, (x, Y - 0.195, z), (0.055, 0.08, h), 0.010, BELAYA, n=2)
    rbox(g, (x, Y - 0.195, z + 0.27), (w, 0.08, 0.050), 0.010, BELAYA, n=2)
    rbox(g, (x, Y - 0.25, z - h / 2 - 0.085), (w + 0.34, 0.28, 0.06), 0.014, BELAYA, n=2)  # подоконник снаружи
    for dx in cvety:
        g.lathe([(0, 0), (0.062, 0), (0.082, 0.12), (0.086, 0.13), (0, 0.12)], GORSH, T_(x + dx, Y - 0.29, z - h / 2 - 0.055), 24, 50)
        for i in range(7):
            a = i * 2.4
            r = 0.050 + 0.012 * (i % 3)
            g.lathe([(r * sin(q), -r * cos(q)) for q in np.linspace(0, pi, 9)], LIST if i % 3 else SHTORA[0], T_(x + dx + 0.075 * cos(a), Y - 0.29 + 0.05 * sin(a), z - h / 2 + 0.11 + 0.035 * (i % 3)), 14, 50)


def init():
    bolnitsa14.init()
    if "этаж" in BO._Q:
        return
    BO._Q["этаж"] = 1
    g = Geo()
    rbox(g, (0, Y + 0.12, 5.7), (15.0, 0.36, 5.3), 0.03, STENA, n=1)
    for i in range(13):  # руст: ряды плит с пазами
        z = 3.32 + i * 0.36
        for j in range(-8, 9):
            rbox(g, (j * 0.92 + (0.46 if i % 2 else 0), Y - 0.065, z), (0.900, 0.05, 0.340), 0.014, STENA, n=1)
    rbox(g, (0, Y - 0.12, 3.62), (15.0, 0.22, 0.12), 0.02, POYAS, n=2)
    rbox(g, (0, Y - 0.09, 3.74), (15.0, 0.14, 0.08), 0.02, POYAS, n=2)
    for k, (x, sv, sh, cv) in enumerate(((-2.46, NOCH, None, (0.2,)), (-0.82, TEPLO, SHTORA[0], (-0.26, 0.02)), (0.82, TEPLO2, SHTORA[1], (0.28,)), (2.46, TEPLO, SHTORA[0], ()))):
        okno(g, x, 4.66, sv, sh, cv)
        okno(g, x, 6.60, (NOCH, TEPLO2, NOCH, TEPLO)[k], SHTORA[k % 2] if k % 2 else None, ())
    for s in (-1, 1):  # лампы на гусиной шее светят на вывеску
        x = s * 0.74
        g.tube([(x, Y - 1.00, 3.14), (x, Y - 1.02, 3.42), (x, Y - 1.30, 3.56), (x, Y - 1.72, 3.50), (x, Y - 1.86, 3.40)], 0.022, BO.RAMA, 14)
        g.lathe([(0.03, 0.10), (0.05, 0.08), (0.13, 0.0), (0.12, -0.005), (0, 0.02)], BO.KOZYR, T_(x, Y - 1.88, 3.31) @ R_("x", -18), 28, 50)
        g.lathe([(0.055 * sin(q), -0.055 * cos(q)) for q in np.linspace(0, pi, 12)], LAMPA, T_(x, Y - 1.885, 3.315), 20, 50)
        g.tube([(s * 1.66, Y - 0.17, 3.2), (s * 1.66, Y - 0.17, 8.2)], 0.055, BO.RAMA, 18)  # водосток
        for z in (4.0, 5.6, 7.2):
            rbox(g, (s * 1.66, Y - 0.15, z), (0.16, 0.12, 0.05), 0.01, POYAS, n=1)
    BO._Q["вход"] = KC.sliv(BO._Q["вход"], g.done())
