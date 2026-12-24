"""Motion on the table is anchored to the blueprint, the chair and the written offer."""

from sets import *
import ledger as l
import blueprint as bp

silver = "#e0f6ff"
gold = "#efc381"
ink = "#0b2534"


def designer():
    im = Image.new("RGB", (1200, 1550), "#eee6d4")
    d = ImageDraw.Draw(im)
    ind = "#102431"
    rd = "#be2e28"

    def label(y, t, z, c=ind, weight=710, tr=0):
        type_at(d, (600, y), t, z, c, weight, "Unbounded", tr)

    d.rectangle((39, 39, 1161, 1511), outline=ind, width=4)
    label(140, "VOODOO    /    МОСКВА", 40, tr=8)
    d.line((113, 222, 1087, 222), ind, 4)
    # A perspective study of the suspended rings, ink lines over the rising sun.
    d.ellipse((397, 301, 803, 707), fill=rd)
    for k in range(5):
        d.arc(
            (126 + k * 35, 408 - 12 * k, 1074 - k * 35, 813 - 12 * k), -12, 182, ind, 4
        )
    for i in range(-9, 10):
        x = i * 52 + 600
        y = int(609 + 204 * (max(0.0, 1 - (i / 9.3) ** 2) ** 0.5))
        d.line((x, y, x, 922 - round(abs(i) * 9)), ind, 4)
    d.line((119, 924, 1081, 924), ind, 4)
    label(1034, "ДИЗАЙНЕР", 104)
    label(1181, "ИЗ ЯПОНИИ", 106, rd)
    label(1390, "ИНТЕРЬЕР    /    01", 38, tr=10)
    return im


def unfurl(g, i):
    t = i / 30
    u = 0.62 + 0.38 * S(i, 0, 24)
    path = track(
        (0, -0.62, 3.46, 2.1, 0.0, 0.0, -0.3, 58, -4),
        (22, -0.18, 3.51, 1.89, 0.02, 0, -0.74, 58, -1),
        (44, 0.16, 4.27, 1.2, 0.0, 0.0, -0.48, 62, -2),
        (59, 0.67, 2.77, 1.86, 0.02, 0.37, 0.025, 58, -4),
        (76, 1.12, 1.45, 2.44, 0, 0.47, 0, 49, 1),
        (96, -0.46, 1.46, 2.64, 0.0, 0.471, 0.0, 49, -2),
        (110, 0.1, 3.26, 0.351, 0, 0, 0.108, 55, -4),
        (137, 0.02, 3.14, 0.28, 0, 0, 0.081, 54, 1.1),
        (139, 0.01, 3.2, 0.28, 0, 0, 0.11, 54, 2.0),
    )
    g.look(t, path(i), 1)
    g.draw("desk")
    if u < 1:
        m = Mesh()
        x, z = np.meshgrid(np.linspace(-1.775, 1.775, 3), np.linspace(-2.26, 2.26, 220))
        crease = -2.26 + 4.52 * u
        r = 0.292 - 0.105 * u
        theta = np.maximum(z - crease, 0) / r
        z1 = np.where(
            z > crease, crease + np.sin(theta) * r * np.exp(-theta * 0.022), z
        )
        y1 = r * (1.0 - np.cos(theta) * np.exp(-theta * 0.022))
        m.grid(np.stack((x, y1, z1), -1), "ffffff", 1)
        g.store("rolling", m)
        g.draw("rolling", pose(0, 0.01, 0, ry=0.121 * (1 - u)), 0)
        for obj in g.objects.pop("rolling"):
            obj.release()
    else:
        g.draw("sheet", pose(0, 0.01, 0), 0)
    if 17 <= i <= 65:
        angle = np.linspace(-pi / 2, -pi / 2 + 2 * pi * S(i, 17, 50), 144)
        r = 0.371 + 0.192 * S(i, 50, 65)
        pts = np.stack(
            (r * np.cos(angle), angle * 0 + 0.019, 0.117 + r * np.sin(angle)), axis=-1
        )
        circle = Mesh()
        if i > 17:
            circle.pipe(pts, 0.012, "ffb64f", 3, 6)
            g.store("focus", circle)
            g.draw("focus")
            for obj in g.objects.pop("focus"):
                obj.release()
    k = S(i, 54, 76) * (1 - S(i, 97, 106))
    if k > 0:
        g.draw(
            "chair0",
            pose(0, 0.027, 0, ry=-0.87 + 0.85 * S(i, 55, 104)) @ scale(1, k, 1),
        )
    if i >= 99:
        q = S(i, 99, 110)
        g.draw(
            "folio",
            pose(
                2.6 * (1.0 - q),
                0.092 + 0.18 * (1.0 - q),
                0.071,
                ry=0.24 * (1.0 - q) + 0.055 * cos(i * 0.077),
            ),
            1,
        )
    return g.finish(0.48)


def printed(f):
    i = f - 1087
    im = l.base(1).copy()
    d = ImageDraw.Draw(im)
    if i > 48:
        d.rectangle((95, 445, 1105, 554), fill=ink)
        l.label(
            d,
            501,
            "СВОБОДНАЯ ДОЛЯ" if i < 89 else "МИША ПРЕДЛАГАЕТ ТЕБЕ",
            43,
            l.B,
            spacing=4,
        )
    if i > 24:
        l.label(
            d,
            706,
            "600 000 $",
            124,
            "#ffb273" if i > 86 else "#ff8264",
            face="Unbounded",
        )
    if i > 85:
        type_at(d, (137, 1013), "ТЫ", 51, silver, 650, anchor="l")
        type_at(
            d,
            (137, 1189),
            "ВАДИМ" if i >= 161 else "ЕЩЁ НУЖНО",
            46,
            silver,
            640,
            anchor="l",
        )
    if i >= 125:
        type_at(d, (1063, 1014), "300 000 $", 76, gold, 710, "Unbounded", anchor="r")
    if i >= 138:
        type_at(
            d,
            (1063, 1189),
            "—" if i >= 161 else "300 000 $",
            75,
            "#9cc3cf",
            640,
            "Unbounded",
            anchor="r",
        )
    return im


def desk():
    bp.SH = bp.SH.replace(
        "c=texture(ink,uv).rgb;", "c=texture(ink,uv).rgb*(.45+.55*abs(n.y));"
    )
    bp.SH = bp.SH.replace(
        "+.015*cos(P.z*47.)",
        "+.016*cos(8.*sin(P.x*5.)+P.z*88.)+.087*gold*g((P.z-P.x*.73-2.)*.85)",
    )
    bp.SH = (
        bp.SH.replace("c*=1.-.56*g", "if(P.y<.04)c*=1.-.56*g")
        .replace(
            "c+=rim*mix(ice,gold,style)*1.12;",
            "c+=rim*mix(ice,gold,style)*.57; c+=.063*ice*max(0.,n.y)+w*.025;",
        )
        .replace("C*.69", "C*.98")
    )
    g = bp.setup(False)
    g.tex(1, designer())
    m = Mesh()
    m.box((0, -0.013, 0), (1.57, 0.026, 2.037), "bdb196", 0)
    m.plane((0, 0.001, 0), (1.566, 0, 0), (0, 0, 2.033), "ffffff", 1)
    g.store("folio", m)
    output("plan", 140, lambda i: unfurl(g, i))


def offer():
    l.plate = lambda j, f: printed(f)
    g = l.stage(False)
    raw = l.phone()

    def bill(i):
        if i >= 156:
            im = raw.copy()
            d = ImageDraw.Draw(im)
            d.rectangle((0, 318, 578, 778), fill="#0a1a2a")
            q = S(i, 172, 184)
            l.label(
                d,
                384,
                "ВЫЗОВ…" if i >= 177 else "ПОЗВОНИТЬ",
                42,
                "#8ee8db",
                289,
                610,
                spacing=5,
            )
            if i >= 177:
                for k in range(3):
                    a = ((i - 177) / 24 + k / 3) % 1.0
                    r = 28 + 105 * a
                    c = "#84d7d4" if a < 0.55 else "#316a75"
                    d.ellipse((289 - r, 612 - r, 289 + r, 612 + r), outline=c, width=6)
            g.textures["phone"].write(im.tobytes())
            g.textures["phone"].build_mipmaps()
        return l.frame(g, 1, 1087 + i)

    output("offer", 210, bill)


if __name__ == "__main__":
    globals()[sys.argv[1]]()
