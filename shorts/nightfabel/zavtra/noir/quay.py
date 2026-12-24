"""Rain after sunset, Moscow. A fictional embankment, two tracking shots."""

from motor import *
from random import Random
from functools import lru_cache

texts = [
    "КОФЕЙНЯ",
    "КНИГИ",
    "АТЕЛЬЕ",
    "АПТЕКА",
    "МОСКВА",
    "БАНК",
    "ЦВЕТЫ",
    "РЕСТОРАН",
    "ГОСТИНИЦА  УКРАИНА",
    "Б. НИКИТСКАЯ",
    "М",
    "КАФЕ",
]


def sign_atlas():
    im = Image.new("L", (1024, 128 * 16))
    d = ImageDraw.Draw(im)
    for j, word in enumerate(texts):
        f = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            min(106, round(1380 / len(word))),
        )
        d.text((512, 128 * j + 61), word, anchor="mm", font=f, fill=255)
    return im


@lru_cache(None)
def rgb(h):
    return tuple(bytes.fromhex(h))


def build():
    rng = Random(47)
    pick = rng.choice
    leafrng = Random(18)
    buf = []
    lights = []

    def quad(a, b, c, d, h, k=-1):
        r = rgb(h) + (k,)
        A = (*a, *r, 0, 1)
        B = (*b, *r, 1, 1)
        C = (*c, *r, 1, 0)
        D = (*d, *r, 0, 0)
        buf.extend((A, B, C, A, C, D))

    def wall(x, y, z, w, h, c, k=-1):
        quad(
            (x - w / 2, y, z),
            (x + w / 2, y, z),
            (x + w / 2, y, z + h),
            (x - w / 2, y, z + h),
            c,
            k,
        )

    def box(x, y, z, w, d, h, c, s="343248", lid="585064"):
        x1 = x - w / 2
        x2 = x + w / 2
        y1 = y - d / 2
        y2 = y + d / 2
        wall(x, y1, z, w, h, c)
        for a in [x1, x2]:
            quad((a, y1, z), (a, y2, z), (a, y2, z + h), (a, y1, z + h), s)
        quad((x1, y1, z + h), (x2, y1, z + h), (x2, y2, z + h), (x1, y2, z + h), lid)
        wall(x, y2, z, w, h, c)

    def tube(a, b, r, c, q=None, n=6):
        a, b = np.array(a), np.array(b)
        axis = norm(b - a)
        u = norm(np.cross(axis, [1, 0, 0] if abs(axis[0]) < 0.9 else [0, 1, 0]))
        v = np.cross(u, axis)
        ring = [u * cos(2 * pi * j / n) + v * sin(2 * pi * j / n) for j in range(n)]
        for j, t in enumerate(ring):
            h = ring[j - 1]
            rr = q if q is not None else r
            quad(a + r * t, a + r * h, b + rr * h, b + rr * t, c)

    def dot(x, y, z, sz, h):
        lights.append((x, y, z, sz, *rgb(h)))

    def leaf(x, y, z, r, h):
        pts = []
        yaw = leafrng.random() * pi
        for j in range(18):
            t = j * 2 * pi / 18
            rr = r * leafrng.uniform(0.73, 1.08)
            pts.append(
                (
                    x + cos(t) * rr * cos(yaw),
                    y + cos(t) * rr * sin(yaw),
                    z + sin(t) * rr * 0.91,
                )
            )
        for j in range(0, 18, 2):
            quad((x, y, z), pts[j - 1], pts[j], pts[j + 1], h)

    def tree(x, y, z, ht):
        tube((x, y, z), (x + 0.11, y, z + ht * 0.72), 0.19, "222333", 0.056)
        for j in range(13):
            dx = rng.uniform(-0.4, 0.4) * ht
            zz = z + ht * rng.uniform(0.6, 0.95) - abs(dx) * 0.54
            a = (x + 0.1, y, z + ht * 0.34)
            b = (x + dx * 0.53, y + 0.1, zz - 0.9)
            end = (x + dx, y + 0.03, zz)
            tube(a, b, 0.059, "252434", 0.035, 4)
            tube(b, end, 0.035, "242638", 0.012, 4)
            for k in range(8):
                leaf(
                    x + dx + rng.uniform(-0.69, 0.69),
                    y - 0.09 * k + rng.uniform(-1.3, 1.3),
                    zz + rng.uniform(-0.5, 0.4),
                    rng.uniform(0.34, 0.85),
                    pick(
                        [
                            "232f3b",
                            "202939",
                            "323c44",
                            "3d4941",
                            "353d3c",
                            "18293a",
                            "273240",
                        ]
                    ),
                )

    def pole(x, y, sign):
        for z, r, h, q in [
            (0, 0.18, 0.39, 0.166),
            (0.39, 0.133, 1, 0.09),
            (1.39, 0.075, 4.55, 0.058),
            (5.94, 0.104, 0.18, 0.071),
            (6.12, 0.048, 0.42, 0.028),
        ]:
            tube((x, y, z), (x, y, z + h), r, "1b2132", q)
        for j in [-1, 1]:
            points = [
                (x + j * k, y, z)
                for k, z in [
                    (0, 5.25),
                    (0.4, 5.67),
                    (0.96, 5.81),
                    (1.31, 5.73),
                    (1.37, 5.54),
                ]
            ]
            for a, b in zip(points, points[1:]):
                tube(a, b, 0.038, "242437", n=5)
            X = x + j * 1.37
            for zz, r, h, q, c in [
                (5.48, 0.21, 0.17, 0.042, "25283b"),
                (5.41, 0.2, 0.08, 0.2, "151829"),
                (5.03, 0.12, 0.38, 0.174, "fff0b7"),
                (4.95, 0.056, 0.09, 0.16, "29273a"),
            ]:
                tube((X, y, zz), (X, y, zz + h), r, c, q)
            dot(X, y - 0.02 * sign, 5.24, 2.25, "ffc37b")
        tube((x, y, 5.93), (x + 9, y, 5.78), 0.025, "2a293c", n=4)
        tube((x + 9, y, 5.78), (x + 18, y, 5.93), 0.025, "2a293c", n=4)

    # Parked stone facades, recessed windows, arched shopfronts and stepped cornices.
    light = ["835450", "f7aa63", "ffe1a0", "e69054", "ffc778", "ffc687"]
    cold = ["313044", "21273b", "443c4e", "50445a", "213049", "38445a"]
    box(0, 9, 0.014, 430, 5, 0.155, "786576", "534955", "494354")
    for i in range(-9, 12):
        x = 21 * i
        y = 11.2 + rng.random() * 0.92
        levels = pick([3, 3, 4, 5, 4])
        top = 4.94 + levels * 3.27
        c = pick(["876264", "776070", "9a746b", "88665c", "615365", "645168", "886f6b"])
        lintel = pick(["b99682", "ca9a79", "ad897e", "bda28c"])
        box(x, y + 5, 0.1, 20.8, 10, top, c)
        box(x, y + 3, top, 19.5, 6.1, 1.44, "3f3647")
        for j in [-1, 1]:
            box(x + j * 7.5, y + 1, top, 1, 1, 2.35, "5e4d59")
        for z, w, h, col in [
            (4.31, 0.29, 0.26, "524453"),
            (4.62, 0.45, 0.21, lintel),
            (4.89, 0.36, 0.15, "69505b"),
            (top - 0.32, 0.38, 0.22, lintel),
            (top + 0.03, 0.73, 0.32, "443742"),
            (top + 0.27, 0.83, 0.21, lintel),
        ]:
            box(x, y - 0.07, z, 20.91, w, h, col)
        for k in [-10, -6, 6, 10]:
            box(x + k, y - 0.055, 0.15, 0.55, 0.3, top - 0.46, lintel, "674e56")
            for j in range(6):
                box(x + k, y - 0.16, 0.44 + j * 0.62, 0.84, 0.27, 0.54, lintel)
        for k in range(-3, 4):
            X = x + 2.687 * k
            for j in range(levels):
                z = 5.56 + j * 3.26
                wall(X, y - 0.05, z - 0.08, 1.58, 2.4, "453745")
                wall(
                    X,
                    y - 0.072,
                    z,
                    1.35,
                    2.14,
                    pick(light if rng.random() < 0.36 else cold),
                )
                for off in [-0.73, 0, 0.73]:
                    wall(X + off, y - 0.105, z, 0.102, 2.26, "3b3443")
                wall(X, y - 0.115, z + 1.54, 1.51, 0.095, "2d2939")
                box(X, y - 0.19, z - 0.18, 1.87, 0.42, 0.158, lintel)
                if i % 2 == 0:
                    box(X, y - 0.135, z + 2.27, 1.72, 0.35, 0.17, lintel)
                if j == 0 and abs(k) <= 1:
                    box(X, y - 0.36, z - 0.23, 2.41, 0.72, 0.24, "645769")
                    for b in range(10):
                        wall(X - 1.144 + 0.255 * b, y - 0.77, z, 0.054, 0.78, "29283a")
                    wall(X, y - 0.79, z + 0.74, 2.39, 0.082, "1f2033")
        for k in range(-2, 3):
            X = x + k * 3.98
            wall(X, y - 0.05, 0.26, 3.54, 3.8, "151a2e")
            for j in range(-1, 2):
                u = X + j * 1.105
                wall(u, y - 0.107, 0.59, 1.024, 2.84, pick(light))
                wall(u, y - 0.14, 2.75, 1.1, 0.09, "272135")
                wall(
                    u,
                    y - 0.133,
                    0.57,
                    1.036,
                    rng.uniform(0.65, 1.36),
                    pick(["553542", "643f44", "362835"]),
                )
                if j == 0:
                    dot(u, y - 0.3, 2.2, 3.1, "d3672b")
            box(X, y - 0.42, 3.25, 3.91, 0.92, 0.19, "44243b")
            wall(X, y - 0.92, 3.03, 3.86, 0.34, "58293c")
        wall(x, y - 0.5, 3.54, 9.43, 0.88, "242034")
        wall(x, y - 0.54, 3.555, 8.75, 0.85, "ffca87", i % 8)
        for j in [-1, 1]:
            dot(x + j * 6, y - 0.49, 3.13, 3.05, "f5a447")
            box(x + j * 6.01, y - 0.29, 0.33, 0.2, 0.26, 3.1, "d89051")
        if i % 3 != 0:
            tree(x + pick([-7, 7]), 8, 0.14, rng.uniform(6, 9))
        if i % 2 == 0:
            for j in [-1, 1]:
                X = x + j * 8.01
                box(X, y - 0.49, 3.83, 0.32, 0.54, 0.11, "1c1d2c")
                box(X, y - 0.82, 3.53, 0.61, 0.18, 0.7, "242131")
                wall(X, y - 0.93, 3.62, 0.49, 0.5, "ffcd76")
                dot(X, y - 0.98, 3.85, 1.3, "ff9c45")
        if i % 3 == 1:
            X = x + 7.82
            box(X, y - 0.23, 4.92, 1.43, 1, top - 5, "936e65")
            for k in range(levels):
                z = 5.45 + k * 3.25
                wall(X, y - 0.78, z, 0.94, 2.26, "372537")
                wall(X, y - 0.82, z + 0.12, 0.73, 1.97, "e9a365")
                box(X, y - 0.35, z + 2.5, 2.16, 1.18, 0.19, "c09a79")
            tube(
                (X, y - 0.23, top), (X, y - 0.23, top + 3.45), 1.35, "393544", 0.032, 8
            )
            tube((X, y - 0.23, top + 3.45), (X, y - 0.23, top + 4.42), 0.042, "d79759")
        if i % 2:
            for X in (x - 2, x + 2):
                for j in range(7):
                    wall(X - 1.42 + j * 0.46, y - 0.42, 1.44, 0.32, 0.31, "34233b")
                    tube(
                        (X - 1.42 + j * 0.46, y - 0.3, 2.8),
                        (X - 1.42 + j * 0.46, y - 0.3, 2.31),
                        0.019,
                        "292038",
                    )
                    tube(
                        (X - 1.42 + j * 0.46, y - 0.3, 2.18),
                        (X - 1.42 + j * 0.46, y - 0.3, 2.33),
                        0.134,
                        "fff4c4",
                        0.029,
                    )
                wall(X, y - 0.37, 1.27, 3.42, 0.12, "2c2131")
        for X in [x - 8, x, x + 8]:
            box(X, 8, 0.164, 2.55, 0.65, 0.52, "413c46")
            for j in [-1, 0, 1]:
                leaf(X + j * 0.82, 7.89, 0.8, 0.55, "30373b")
        for j in [-1, 1]:
            X = x + 6 * j
            box(X, y - 0.47, 2.81, 0.27, 0.39, 0.61, "242737")
            wall(X, y - 0.69, 2.94, 0.18, 0.36, "ffcc80")
            dot(X, y - 0.73, 3.12, 1.9, "ef9954")
        if i % 3 == 0:
            box(x, y - 0.89, 4.39, 3.19, 0.47, top - 4.45, "5c515b")
            for k in range(levels):
                z = 5.48 + 3.26 * k
                box(x, y - 1.06, z - 0.19, 3.44, 0.65, 0.19, "c5a187")
                wall(x, y - 1.135, z, 2.77, 2.31, "352839")
                for j in [-1, 0, 1]:
                    wall(
                        x + 0.86 * j,
                        y - 1.16,
                        z + 0.14,
                        0.77,
                        2.06,
                        "ffbc73" if k % 2 == 0 else "303346",
                    )

    for i in range(-10, 11):
        pole(18 * i, 6.98, 1)
        pole(18 * i + 6, -7.21, -1)
        if i % 2 == 0:
            for j in range(1):
                a = 18 * i + j * 0.35
                for b in range(13):

                    def cable(beta):
                        return (
                            a + 6 * beta,
                            6.98 - 14.19 * beta,
                            6.09 - 0.91 * sin(pi * beta),
                        )

                    tube(cable(b / 13), cable((b + 1) / 13), 0.019, "262637", n=4)
    # Embankment granite and iron railings
    box(0, -8.25, 0.014, 435, 3.5, 0.16, "817174", "696377", "61596b")
    for x in range(-168, 193, 6):
        box(x, -9.6, 0.15, 0.52, 0.56, 1.06, "68606d", "48445b")
        box(x, -9.6, 1.2, 0.65, 0.68, 0.11, "907777")
        for k in range(15):
            box(x + k * 0.4, -9.6, 0.155, 0.052, 0.065, 0.875, "20243a")
    for h in [0.38, 0.9, 1.02]:
        box(0, -9.6, h, 395, 0.068, 0.07, "2f3041")

    # Opposite embankment. The tower looks diagonally toward the avenue.
    def tower(X, Y, sz):
        def pt(x, y, z):
            return (
                X + sz * (0.74 * x - 0.672 * y),
                Y + sz * (0.672 * x + 0.74 * y),
                sz * z,
            )

        def front(x, y, z, w, h, c):
            quad(
                pt(x - w / 2, y, z),
                pt(x + w / 2, y, z),
                pt(x + w / 2, y, z + h),
                pt(x - w / 2, y, z + h),
                c,
            )

        def tier(x, y, z, w, d, h, c, cols, rows):
            front(x, y, z, w, h, c)
            for side in [-1, 1]:
                a = x + side * w / 2
                quad(
                    pt(a, y, z),
                    pt(a, y - d, z),
                    pt(a, y - d, z + h),
                    pt(a, y, z + h),
                    "514357",
                )
            for i in range(cols):
                a = x + ((i + 0.5) / cols - 0.5) * w
                front(a, y + 0.11, z + 0.45, w / cols * 0.6, h - 0.9, "574557")
                for j in range(rows):
                    front(
                        a,
                        y + 0.26,
                        z + 0.92 + j * (h - 1.43) / rows,
                        w / cols * 0.37,
                        (h - 1.43) / rows * 0.59,
                        pick(light if rng.random() < 0.49 else cold),
                    )
                if i % 3 == 0:
                    front(
                        a + w / cols * 0.44,
                        y + 0.33,
                        z + 0.16,
                        0.39,
                        h - 0.23,
                        "eaba78",
                    )
            front(x, y + 0.42, z + h - 0.29, w + 0.68, 0.47, "ffd68c")
            for i in range(1, int(d / 3.5)):
                for side in (-1, 1):
                    xx = x + side * (w * 0.5 + 0.1)
                    yy = y - 3.5 * i
                    for r in range(rows):
                        zz = z + 1.2 + r * (h - 1.43) / rows
                        quad(
                            pt(xx, yy, zz),
                            pt(xx, yy - 1.6, zz),
                            pt(xx, yy - 1.6, zz + 1.85),
                            pt(xx, yy, zz + 1.85),
                            pick(light if rng.random() < 0.35 else cold),
                        )
            if z < 0.1:
                for s in [-1, 1]:
                    front(x + s * (w / 2 - 3), y + 0.51, z, 4.26, h, "a47a67")
                    front(x + s * (w / 2 - 3), y + 0.52, z + 2, 1.8, h - 1, "deae6c")
                for j in range(int(w / 4)):
                    front(x - w / 2 + 2 + 4 * j, y + 0.57, z + 2, 2.09, 6.33, "ffbd64")
                front(x, y + 0.44, z + 9, w + 0.22, 1.65, "78554d")
                front(x, y + 0.44, z + 10.66, w + 0.22, 0.47, "ffdf89")
            for x1 in (x - w / 2, x + w / 2):
                dot(*pt(x1, y + 0.67, z + h), sz * 11, "d76b30")

        for s in [-1, 1]:
            tier(s * 58, 7, 0, 66, 20, 37, "b78864", 22, 10)
            tier(s * 31, 9, 0, 20, 19, 51, "db9a62", 7, 14)
            tier(s * 31, 8, 51, 13, 16, 6, "d58c59", 5, 1)
            for j in [-1, 1]:
                front(s * 31 + j * 6.8, 9, 51, 1.2, 10, "ffda89")
        for z, w, h, n in [
            (0, 46, 54, 14),
            (54, 39, 33, 12),
            (87, 31, 12, 10),
            (99, 23, 10, 7),
            (109, 15, 7, 5),
            (116, 8, 5, 3),
        ]:
            tier(
                0, 5 - z * 0.068, z, w, w * 0.68, h, "ca9269", n, max(1, int(h * 0.275))
            )
            if z > 0:
                for s in [-1, 1]:
                    a = s * (w / 2 - 0.6)
                    front(a, 6 - z * 0.068, z, 1.53, h + 3, "efb774")
                    tube(
                        pt(a, 6 - z * 0.068, z + h),
                        pt(a, 6 - z * 0.068, z + h + 7.4),
                        sz * 0.75,
                        "f6cf84",
                        0.04,
                    )
        tube(pt(0, -3, 120), pt(0, -3, 149), sz * 2.7, "ffc474", 0.15)
        p = pt(0, -3, 149)
        dot(*p, 12 * sz, "ff9860")
        for j in range(5):
            a = pi * 0.5 + 2 * pi * j / 5
            star = [pt(0, -3, 149)] + [
                pt(r * cos(t), -3, 149 + r * sin(t))
                for t, r in [(a - 0.628, 1.29), (a, 3.22), (a + 0.628, 1.29)]
            ]
            quad(*star, "ffda95")

    tower(189, -68, 0.52)
    for side in [-1, 1]:
        for j in range(31):
            X = rng.uniform(-90, 98)
            height = rng.uniform(8, 28)
            x = side * 346
            box(x, X, 0, 14, 9, height, "665269", "514962")
            for k in range(int(height / 3)):
                for m in (-1, 0, 1):
                    w = X + 2.55 * m
                    xx = x - side * 7.1
                    z = k * 3
                    quad(
                        (xx, w, z),
                        (xx, w + 1.12, z),
                        (xx, w + 1.12, z + 1.7),
                        (xx, w, z + 1.7),
                        pick(light + cold),
                    )
    for x in range(-60, 171, 13):
        if x > 118:
            tree(x, -35, 0.22, 6.92)
        if x > 115:
            box(x, -35, 0, 13, 1.8, 1.5, "524d58")

    for x in range(-250, 292, 13):
        ht = rng.uniform(7, 24)
        box(x, -107, 0, 13, 10, ht, "554557")
        for j in range(3):
            for k in range(4):
                wall(
                    x - 4 + k * 2.5,
                    -101.86,
                    ht - 3 - 3 * j,
                    1.3,
                    1.86,
                    pick(light + cold),
                )
    for x in range(-189, 241, 15):
        dot(x, -95, 3, 3, "ffbb6c")
        tree(x, -94, 0, rng.uniform(5, 9))
    box(0, -97, -3, 550, 2, 4, "6a5660")
    return np.array(buf, "f"), np.array(lights, "f")


wv = """#version 330
uniform mat4 proj;uniform vec3 eye;uniform float travel,mirror;
in vec3 pt,clr;in vec2 uv0;in float lab;
out vec3 c,p;out vec2 uv;flat out float k;
void main(){
 p=pt-vec3(travel,0,0);
 c=clr/255.;uv=uv0;k=lab;
 gl_Position=proj*vec4(p.xy,p.z*mirror,1.);
}"""
wf = """#version 330
uniform sampler2D letters;uniform vec3 eye;uniform float mirror,travel;
in vec3 c,p;in vec2 uv;flat in float k;
out vec4 col;
void main(){
 float d=distance(eye*vec3(1.,1.,mirror),p);
 vec3 a=c;
 if(k>-.5){
   float g=texture(letters,vec2(uv.x,(uv.y+k)/16.)).r;
   a=mix(vec3(.132,.12,.19),c,g);
 }
 float fog=1.-exp(-.0038*max(0.,d-10.));
 vec3 haze=mix(vec3(.53,.43,.54),vec3(.99,.623,.414),smoothstep(8.,137.,p.z));
 float lamp=pow(max(0.,cos((p.x+travel+3.)*.349)),4.);
 if(abs(p.y)<28. && k<0. && c.r<.84){
  a*=vec3(.64,.76,.98)*(1.-.39*smoothstep(3.,16.,p.z));
  a+=vec3(.40,.16,.03)*lamp*exp(-abs(p.z-5.)*.41);
 }
 a=mix(a,haze,fog*.72);
 col=vec4(a,1.);
}"""
sv = """#version 330
out vec2 st;
void main(){
 st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 gl_Position=vec4(st*2.-1.,0.,1.);
}"""
sky = """#version 330
uniform mat4 inv;uniform vec3 eye;uniform float mirror;
in vec2 st;out vec4 col;
void main(){
 vec4 v=inv*vec4(st*2.-1.,.98,1.);
 vec3 D=normalize(v.xyz/v.w-eye)*vec3(1.,1.,mirror);
 vec3 sky=mix(vec3(1.,.64,.405),vec3(.673,.443,.511),smoothstep(-.04,.136,D.z));
 sky=mix(sky,vec3(.22,.269,.455),smoothstep(.055,.37,D.z));
 sky=mix(sky,vec3(.064,.112,.245),smoothstep(.26,.65,D.z));
 float s=distance(D,normalize(vec3(.88,-.36,.097)));
 float w=D.z+.008*sin(D.y*15.);
 float streak=(.5+.5*cos(D.y*19.7))*(1.-smoothstep(.0,.004,abs(w-.129)))+.62*(1.-smoothstep(.0,.003,abs(w-.14)));
 sky+=vec3(.112,.062,.032)*streak;
 float moon=distance(D,normalize(vec3(.846,-.54,.414)));
 sky+=vec3(1.,.863,.604)*(.51*(1.-smoothstep(.011,.012,moon))+.16*exp(-moon*18.));
 sky+=vec3(.35,.211,.098)*exp(-s*5.);
 col=vec4(sky,1.);
}"""
ground = """#version 330
in vec2 st;uniform sampler2D ref;uniform mat4 proj;
uniform mat4 inv;uniform vec3 eye;uniform float travel;
out vec4 col;
float line(float x,float w,float e){return 1.-smoothstep(w,w+e,abs(x));}
void main(){
 vec4 v=inv*vec4(st*2.-1.,.985,1.);vec3 D=normalize(v.xyz/v.w-eye);
 if(D.z>=-.0005)discard;
 vec3 p=eye-D*eye.z/D.z;
 vec2 u=p.xy+vec2(travel,0.); vec4 projected=proj*vec4(p,1.);gl_FragDepth=.5+.5*projected.z/projected.w;
 float l=length(p.xy-eye.xy);
 float q=1.-smoothstep(11.,45.,l);
 float d=length(p.xy);
 float y=abs(u.y);
 bool water=u.y< -9.83;
 if(u.y>6.49 || (u.y< -6.49 && !water) || l>400.)discard;
 float aa=max(.002,fwidth(u.x));
 float z=.65*sin(u.x*2.+sin(u.y*2.3))*sin(u.y*4.1+u.x*.32)+.24*sin(u.y*11.+u.x*3.);
 float m=.54+.17*sin(u.x*1.14+sin(u.y*1.6))+.144*z*q;
 vec2 at=st+vec2(.001,.002)*z*q;
 vec3 mirror=texture(ref,at).rgb;
 float k=water?.004:.004+.003*m;
 for(int i=1;i<=3;i++){
  vec2 dx=vec2(.001*(m-.46),k)*float(i);
  mirror+=texture(ref,at+dx).rgb+texture(ref,at-dx).rgb;
 }
 mirror/=7.;
 vec3 road=vec3(.043,.061,.096)+mix(.177,.645,m)*mirror;
 float lane=line(y-2.04,.05,max(.025,fwidth(u.y)))*smoothstep(.12,.19,cos(u.x*.86));
 lane+=line(y-6.02,.067,.024);lane*=1.-smoothstep(17.,65.,l);
 road=mix(road,vec3(.77,.701,.588),.54*lane);
 float pool=smoothstep(.72,1.,cos(.349*(u.x-3.)))*smoothstep(2.8,7.4,y);
 road+=vec3(.32,.147,.027)*pool;
 vec3 fl=vec3(.31,.43,.57)*exp(-abs(p.x-3.53)*.39-abs(y-.75)*1.5)*smoothstep(2.2,2.77,p.x);
 vec3 rl=vec3(.47,.027,.01)*exp(-abs(p.x+2.7)*1.09-abs(y-.59)*3.)*(1.-smoothstep(-2.87,-2.16,p.x));
 road+=fl+rl;
 float rel=eye.x>0.?-19.-.24*travel:24.-.14*travel;
 float dy=abs(u.y-3.98),dx=p.x-rel;
 road*=mix(.32,1.,smoothstep(.85,1.4,length(vec2(dx,dy)/vec2(2.46,1.08))));
 road+=(eye.x>0.?vec3(.194,.254,.286):vec3(.32,.021,.007))*exp(-abs(dx-(eye.x>0.?3.:-3.))*.66-abs(dy-.62)*2.5);

 float occ=smoothstep(.84,1.37,length(p.xy/vec2(2.62,1.19)));
 road*=mix(.19,1.,occ);
 road*=mix(.36,1.,smoothstep(.16,.42,distance(abs(p.xy),vec2(1.49,.812))));
 if(water)road=vec3(.088,.16,.27)+.49*mirror;
 col=vec4(mix(road,vec3(.472,.411,.526),smoothstep(36.,270.,l)*.73),1.);
}"""
lv = """#version 330
uniform mat4 proj;uniform float mirror,travel;
in vec3 a,col;in float sz;in vec2 off;out vec3 c;out vec2 uv;
void main(){
 vec4 p=proj*vec4(a.x-travel,a.y,mirror*a.z,1.);
 gl_Position=p;
 gl_Position.xy+=vec2(proj[0][0]*0.+3.45,1.97)*off*sz;
 c=col/255.;uv=off;
}"""
lf = """#version 330
in vec3 c;in vec2 uv;out vec4 fragColor;
void main(){
 float r=length(uv);
 float a=pow(max(0.,1.-r),3.)*.35+.385*exp(-14.*r);
 fragColor=vec4(c*a,0.);
}"""


class Street:
    def __init__(self, e):
        g = e.g
        mesh, pts = build()
        self.base = g.program(vertex_shader=wv, fragment_shader=wf)
        self.bg = g.program(vertex_shader=sv, fragment_shader=sky)
        self.rd = g.program(vertex_shader=sv, fragment_shader=ground)
        self.lp = g.program(vertex_shader=lv, fragment_shader=lf)
        self.world = g.vertex_array(
            self.base,
            [(g.buffer(mesh.tobytes()), "3f 3f 1f 2f", "pt", "clr", "lab", "uv0")],
        )
        offs = np.array([[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]], "f")
        self.lights = g.vertex_array(
            self.lp,
            [
                (g.buffer(pts.tobytes()), "3f 1f 3f /i", "a", "sz", "col"),
                (g.buffer(offs.tobytes()), "2f", "off"),
            ],
        )
        self.count = len(pts)
        mesh = np.load(cache / "coupe.npz")["mesh"].reshape(-1, 3, 8)
        m = mesh[:, 0, 6]
        lod = mesh[
            (mesh[:, 0, 7] == 0)
            & (
                (m == 0)
                | (m == 1)
                | (m == 5)
                | (m == 6)
                | (m == 7)
                | (m == 10)
                | (m == 13)
            )
        ]
        tire = mesh[(mesh[:, 0, 7] != 0) & (m == 4)]
        self.traffic = g.vertex_array(
            e.p,
            [
                (
                    g.buffer(np.concatenate([lod, tire]).tobytes()),
                    "3f 3f 1f 1f",
                    "pos",
                    "nor",
                    "material",
                    "axle",
                )
            ],
        )
        self.sky = g.vertex_array(self.bg, [])
        self.ground = g.vertex_array(self.rd, [])
        self.refl = g.simple_framebuffer((e.w // 2, e.h // 2), components=4)
        self.tex = g.texture(self.refl.size, 4)
        self.tex.repeat_x = self.tex.repeat_y = False
        atlas = sign_atlas()
        self.sign = g.texture(atlas.size, 1, atlas.tobytes())
        self.sign.build_mipmaps()

    def paint(self, e, travel, mirror):
        g = e.g
        fbo = self.refl if mirror < 0 else e.ms
        fbo.use()
        fbo.clear(0, 0, 0, 0)
        g.enable_only(0)
        for p in (self.base, self.bg, self.rd, self.lp):
            if "proj" in p:
                p["proj"].write(e.proj.T.copy().tobytes())
            if "inv" in p:
                p["inv"].write(np.linalg.inv(e.proj).T.copy().tobytes())
            if "eye" in p:
                p["eye"].value = tuple(e.eye)
            if "travel" in p:
                p["travel"].value = travel
            if "mirror" in p:
                p["mirror"].value = mirror
        self.sky.render(vertices=3)
        g.enable_only(gl.DEPTH_TEST)
        self.sign.use(0)
        self.world.render()
        if mirror == 1:
            g.enable(gl.DEPTH_TEST)
            self.tex.use(0)
            self.ground.render(vertices=3)
            g.enable(gl.DEPTH_TEST)
        fbo.depth_mask = False
        g.enable(gl.BLEND)
        g.blend_func = gl.ONE, gl.ONE
        self.lights.render(vertices=6, instances=self.count)
        g.disable(gl.BLEND)
        fbo.depth_mask = True
        p = e.p
        p["proj"].write(e.proj.T.copy().tobytes())
        p["eye"].value = tuple(e.eye)
        p["angle"].value = travel / 0.372
        p["mirror"].value = mirror
        p["road"].value = 1.0
        p["travel"].value = travel
        e.tag.use(0)
        e.va.render()
        traffic = (
            [
                (-19 - 0.24 * travel, 3.98, 1.0),
                (-41 + 0.18 * travel, -3.96, 2.0),
                (-66 - 0.16 * travel, 3.96, 1.0),
            ]
            if e.eye[0] > 0
            else [
                (24 - 0.14 * travel, 3.94, 1.0),
                (47 + 0.1 * travel, -3.96, 2.0),
                (60 - 0.1 * travel, 0.0, 1.0),
                (97 - 0.17 * travel, 3.98, 1.0),
            ]
        )
        for x, y, size in traffic:
            mat = np.eye(4, dtype="f")
            mat[:2, -1] = [x, y]
            mat[:3, :3] *= 0.91 if size == 1 else 1.03
            p["proj"].write((e.proj @ mat).T.copy().tobytes())
            p["eye"].value = tuple(e.eye - mat[:3, -1])
            p["angle"].value = 0
            self.traffic.render()
        if mirror < 0:
            self.tex.write(self.refl.read(components=4, alignment=1))
        else:
            g.copy_framebuffer(e.out, e.ms)


def smooth(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def street(e, t):
    if not hasattr(e, "set"):
        e.set = Street(e)
    u = t * 8
    travel = -33 + 6.6 * u + 0.28 * u * u
    if u < 3.6:
        q = smooth(u / 3.6)
        e.look(
            (10.62 - 1.92 * q, -5.64 + 4.01 * q, 1.72 - 0.88 * q),
            (0, 0, 1.61 - 0.27 * q),
            45.5,
        )
    else:
        q = smooth((u - 3.6) / 4.4)
        d = max(0, u - 5)
        e.look(
            (
                -9.83 - 1.09 * d * d,
                4.30 + 2.06 * q - 1.87 * smooth((u - 6.0) / 1.32),
                1.42 + 1.71 * q,
            ),
            (0, -1.19 * smooth((u - 6.0) / 1.42), 2.22 + 1.72 * q),
            49,
        )
    # Push the near plane out for sub-centimetre precision at the tower.
    e.proj[2] = e.proj[3] * 1.003
    e.proj[2, 3] -= 1.54
    e.set.paint(e, travel, -1)
    e.set.paint(e, travel, 1)
    im = cv2.cvtColor(e.read(), cv2.COLOR_RGBA2RGB)
    # Integrate the projected discs over a fraction of a frame, retaining the fixed brake.
    for axle in [-1, 1]:
        side = 1 if e.eye[1] > 0 else -1

        def hoop(phi, n=4):
            return np.float32(
                e.projpts(
                    [
                        (
                            1.49 * axle + 0.248 * cos(phi + j * 2 * pi / n),
                            side * 0.937,
                            0.372 + 0.248 * sin(phi + j * 2 * pi / n),
                        )
                        for j in range(n)
                    ]
                )
            )

        ring = hoop(0.0, 36)
        x, y, w, h = cv2.boundingRect(ring)
        x -= 2
        y -= 2
        w += 4
        h += 4
        if min(w, h) < 7 or x < 0 or y < 0 or x + w >= e.w or y + h >= e.h:
            continue
        take = im[y : y + h, x : x + w]
        offset = np.float32([x, y])
        src = hoop(0) - offset
        mask = np.zeros((h, w), "uint8")
        cv2.fillConvexPoly(mask, np.int32(ring - offset), 255, lineType=cv2.LINE_AA)
        mask = cv2.GaussianBlur(mask, (5, 5), 1)[:, :, None].astype("f") / 255
        total = np.float32(take)
        for sample in [-3, -2, -1, 1, 2, 3]:
            mat = cv2.getPerspectiveTransform(
                src, hoop(sample * (6.6 + 0.56 * u) / (0.372 * 30) * 0.064) - offset
            )
            total += cv2.warpPerspective(
                take, mat, (w, h), borderMode=cv2.BORDER_REPLICATE
            )
        take[:] = np.uint8(total * (mask / 7) + take * (1 - mask))
    return finish(im)


if __name__ == "__main__":
    e = Engine(336, 600, 1.5)
    stamp = time.time()
    images = [street(e, t / 8) for t in (0, 1.9, 3.54, 3.6, 5.75, 7.9)]
    print(time.time() - stamp)
    cv2.imwrite(
        str(cache / "quay.jpg"),
        np.vstack([np.hstack(images[:3]), np.hstack(images[3:])]),
        [1, 95],
    )
