"""Blender 4.3. All dimensions in metres. Car points along +X."""

import bpy, math, sys, os
import numpy as np
from math import sin, cos, pi, sqrt, exp
from pathlib import Path

C = Path(os.environ["CACHE"])
C.mkdir(exist_ok=True, parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
(
    PAINT,
    GLASS,
    ALU,
    TRIM,
    RUBBER,
    LED,
    STOP,
    RED,
    BRASS,
    DISC,
    BLACK,
    REFL,
    WHITE,
    TAG,
) = range(14)
colors = [
    "233957",
    "192537",
    "cbd0d9",
    "1d2434",
    "20202a",
    "ddffff",
    "ff1826",
    "872034",
    "f2bd6d",
    "636376",
    "080b15",
    "617593",
    "dddfe8",
    "edeeec",
]
mats = []
for i, h in enumerate(colors):
    m = bpy.data.materials.new(
        (
            "enamel",
            "smoke",
            "nickel",
            "gasket",
            "tyre",
            "xenon",
            "brake",
            "ruby",
            "bronze",
            "alloy",
            "recess",
            "inlay",
            "ivory",
            "registration",
        )[i]
    )
    m.diffuse_color = tuple((int(h[k : k + 2], 16) / 255) ** 2.2 for k in (0, 2, 4)) + (
        1,
    )
    mats.append(m)
rot = 0


def surface(name, verts, faces, mat, smooth=True, bev=0):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    me.materials.append(mats[mat])
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    ob["kind"] = mat
    ob["axle"] = rot
    if smooth:
        me.polygons.foreach_set("use_smooth", np.ones(len(faces), bool))
    if bev:
        b = ob.modifiers.new("Edge fillet", "BEVEL")
        b.width = bev
        b.segments = 3
        b.harden_normals = True
        w = ob.modifiers.new("Panel normals", "WEIGHTED_NORMAL")
        w.keep_sharp = True
    return ob


def grid(name, rows, mat, sm=True):
    n = len(rows[0])
    f = [
        (a, a + 1, a + n + 1, a + n)
        for j in range(len(rows) - 1)
        for a in range(j * n, (j + 1) * n - 1)
    ]
    return surface(name, [p for row in rows for p in row], f, mat, sm)


def pipe(points, r, m, n=7):
    a = np.array(points, dtype=float)
    t = np.gradient(a, axis=0)

    def unit(v):
        return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-10)

    t = unit(t)
    ref = np.eye(3)[np.argmin(np.max(abs(t), axis=0))]
    b = unit(np.cross(t, ref))
    k = np.cross(t, b)
    rows = [a + r * (b * cos(x) + k * sin(x)) for x in np.linspace(0, 2 * pi, n + 1)]
    grid("Brightwork", rows, m)


def oval(p, sc, m, n=22):
    grid(
        "Lens",
        [
            [
                np.array(p) + sc * np.array((cos(a) * cos(b), sin(a) * cos(b), sin(b)))
                for a in np.linspace(0, 2 * pi, n + 1)
            ]
            for b in np.linspace(-pi / 2, pi / 2, 11)
        ],
        m,
    )


def block(p, sz, m, r=0.008, ang=0):
    vs = []
    for i in range(8):
        a, b, c = [sz[j] * (((i >> j) & 1) - 0.5) for j in range(3)]
        vs.append(
            (
                p[0] + a * cos(ang) - c * sin(ang),
                p[1] + b,
                p[2] + a * sin(ang) + c * cos(ang),
            )
        )
    surface(
        "Cast",
        vs,
        [
            (0, 2, 3, 1),
            (4, 5, 7, 6),
            (0, 1, 5, 4),
            (2, 6, 7, 3),
            (0, 4, 6, 2),
            (1, 3, 7, 5),
        ],
        m,
        False,
        r,
    )


def blend(x):
    return min(1, max(0, x)) ** 2 * (3 - 2 * min(1, max(0, x)))


def curve(a, x):
    return float(np.interp(x, *zip(*a)))


def bell(x, c, w):
    return exp(-(((x - c) / w) ** 2))


def shoulder(x):
    return (
        0.861
        + 0.057 * bell(x, 1.53, 0.61)
        + 0.074 * bell(x, -1.62, 0.75)
        - 0.122 * blend((x - 1.70) / 0.78)
        + 0.034 * blend((-x - 1.88) / 0.65)
    )


def width(x):
    return (
        0.924
        + 0.049 * bell(x, 1.5, 0.57)
        + 0.06 * bell(x, -1.56, 0.62)
        - 0.066 * blend((abs(x) - 2.01) / 0.46)
    )


def inset(x, y):
    return x - (1 if x > 0 else -1) * blend((abs(x) - 1.83) / 0.64) * (
        0.14 * y * y + 0.159 * y**6
    )


def sill(x):
    r = abs(abs(x) - 1.49)
    return 0.151 + (0.193 + sqrt(max(0, 0.419**2 - r * r))) * blend((0.449 - r) / 0.036)


def wy(x, z):
    v = shoulder(x) - z
    return (
        width(x)
        - 0.038 * exp(-max(v, 0) * 45)
        - 0.035 * blend((v - 0.16) / 0.39)
        + 0.016 * bell(v, 0.07, 0.042)
        + 0.021 * bell(v, 0.66, 0.05)
    )


def point(x, z, s):
    y = wy(x, z)
    return inset(x, y), s * y, z


xs = np.unique(
    np.r_[
        np.linspace(-2.47, 2.47, 155),
        [
            s * (1.49 + j * t)
            for s in (-1, 1)
            for j in (-1, 1)
            for t in np.arange(0.396, 0.461, 0.004)
        ],
    ]
)


def top(x, k):
    z = shoulder(x)
    a = k * (width(x) - 0.038)
    return (
        inset(x, a),
        a,
        z
        + (0.062 + 0.019 * bell(x, -2, 0.45)) * (1 - k * k)
        + 0.017 * bell(abs(k), 0.73, 0.133),
    )


grid(
    "Bonnet and deck", [[top(x, k) for k in np.linspace(-1, 1, 45)] for x in xs], PAINT
)
for s in [-1, 1]:
    grid(
        "Pressed wing",
        [
            [
                point(x, shoulder(x) - u * (shoulder(x) - sill(x)), s)
                for u in [
                    0,
                    0.013,
                    0.028,
                    0.05,
                    0.077,
                    0.11,
                    0.15,
                    0.19,
                    0.25,
                    0.39,
                    0.53,
                    0.73,
                    0.85,
                    0.92,
                    0.975,
                    1,
                ]
            ]
            for x in xs
        ],
        PAINT,
    )
    for j in [-1, 1]:
        arch = [point(x, sill(x), s) for x in xs if abs(x - 1.49 * j) < 0.46]
        grid("Liner", [[p, (p[0], s * 0.71, p[2] - 0.03)] for p in arch], BLACK)
        pipe(arch, 0.009, REFL)
        block((1.49 * j, s * 0.65, 0.425), (0.9, 0.15, 0.59), BLACK)
    for z, m in [(0.181, TRIM), (0.212, ALU)]:
        pipe(
            [point(x, z, s) for x in np.linspace(-1.04, 1.04, 40)],
            0.008 if m == ALU else 0.022,
            m,
        )
    for a, b in [(-1.30, -0.95), (-0.28, -0.346), (0.943, 0.875)]:
        pipe(
            [
                point(a + (b - a) * blend(t * 1.3), shoulder(a) * (1 - t) + 0.21 * t, s)
                for t in np.linspace(0, 1, 50)
            ],
            0.006,
            BLACK,
        )
    for x in [-1.025, -0.054]:
        z = shoulder(x) - 0.109
        oval((x, s * wy(x, z), z), (0.131, 0.012, 0.033), TRIM)
        block((x, s * (wy(x, z) + 0.011), z), (0.192, 0.036, 0.027), ALU, 0.012)
    pipe([point(x, shoulder(x) - 0.068, s) for x in xs], 0.004, REFL)
    pipe(
        [top(x, s * (0.634 + 0.086 * (2.47 - x))) for x in np.linspace(1.02, 2.46, 54)],
        0.005,
        TRIM,
    )
    pipe(
        [top(x, s * (0.599 + 0.086 * (2.47 - x))) for x in np.linspace(1.02, 2.41, 54)],
        0.005,
        REFL,
    )
for s in [-1, 1]:
    pipe(
        [
            point(x, 0.34 + 0.06 * (1 - cos((x + 0.85) * 1.2)), s)
            for x in np.linspace(-1, 1, 25)
        ],
        0.006,
        REFL,
    )
    for j in [0, 1, 2]:
        x = 0.726 + 0.05 * j
        pipe([point(x, 0.59, s), point(x + 0.05, 0.659, s)], 0.011, TRIM)
    for j in [-1, 1]:
        pipe(
            [point(x, sill(x) + 0.024, s) for x in xs if abs(x - 1.49 * j) < 0.46],
            0.005,
            PAINT,
        )
block((0, 0, 0.22), (4.45, 1.35, 0.20), BLACK)


# Upper cabin. Glass and roof follow one continuous set of lofts.
def cabin(u, k):
    a = abs(k)
    x = curve([(0, -2.015), (0.285, -0.84), (0.46, -0.44), (0.65, 0.16), (1, 1.236)], u)
    z = curve(
        [
            (0, 0.982),
            (0.1, 1.122),
            (0.22, 1.301),
            (0.285, 1.375),
            (0.36, 1.416),
            (0.46, 1.435),
            (0.56, 1.429),
            (0.65, 1.394),
            (0.695, 1.355),
            (0.87, 1.136),
            (1, 0.919),
        ],
        u,
    )
    bow = sin(pi * u) ** 0.6
    x += a**2 * (0.235 * (1 - u) ** 4 - 0.192 * u**5)
    return x, k * (0.798 - 0.128 * bow), z - 0.059 * a * a - 0.027 * a**6


for a, b, m in [(0, 0.275, GLASS), (0.275, 0.667, PAINT), (0.667, 1, GLASS)]:
    grid(
        "Greenhouse",
        [[cabin(u, k) for k in np.linspace(-1, 1, 35)] for u in np.linspace(a, b, 37)],
        m,
    )
    for u in [a, b]:
        pipe([cabin(u, k) for k in np.linspace(-1, 1, 39)], 0.009, TRIM)


def side(s, u, t):
    x, y, z = cabin(u, s)
    return (
        x,
        y + (s * (width(x) - 0.056) - y) * t,
        z * (1 - t) + (shoulder(x) - 0.008) * t,
    )


for s in [-1, 1]:

    def ribbon(a, b, m):
        grid(
            "Cabin surround",
            [
                [side(s, u, t) for t in [0, 0.1, 0.25, 0.55, 0.81, 0.94, 1]]
                for u in np.linspace(a, b, 49)
            ],
            m,
        )

    for a, b, m in [
        (0, 0.111, PAINT),
        (0.111, 0.211, GLASS),
        (0.211, 0.224, TRIM),
        (0.224, 0.48, GLASS),
        (0.48, 0.507, TRIM),
        (0.507, 0.969, GLASS),
        (0.969, 1, PAINT),
    ]:
        ribbon(a, b, m)
    for t in (0, 0.985):
        path = [side(s, u, t) for u in np.linspace(0.103, 0.986, 107)]
        pipe(path, 0.019, TRIM)
        pipe([(x, y + s * 0.012, z + 0.003) for x, y, z in path], 0.010, ALU)
    for u in (0.105, 0.985):
        pipe([side(s, u, t) for t in [0, 0.5, 1]], 0.013, ALU)
    pipe([side(s, u, 0) for u in np.linspace(0, 1, 121)], 0.016, PAINT)
    pipe(
        [(0.81, s * 0.86, 0.903), (0.795, s * 0.987, 0.958), (0.77, s * 1.033, 0.982)],
        0.031,
        TRIM,
    )
    oval((0.78, s * 1.044, 0.992), (0.109, 0.13, 0.057), PAINT)
    oval((0.712, s * 1.05, 0.99), (0.05, 0.103, 0.044), GLASS)
    pipe(
        [
            (0.834, s * 1.155, 0.985),
            (0.875, s * 1.103, 0.987),
            (0.885, s * 1.034, 0.986),
        ],
        0.007,
        WHITE,
    )


# Front and back surfaces with wrapped insets.
def fascia(s, y, z, d=0):
    return (
        inset(s * 2.47, y)
        + s * (d - 0.045 * blend((0.33 - z) / 0.16) - 0.012 * blend((z - 0.74) / 0.17)),
        y,
        z,
    )


for s in [-1, 1]:
    grid(
        "Endcap",
        [
            [
                fascia(s, y, z)
                for z in [
                    0.15,
                    0.21,
                    0.25,
                    0.31,
                    0.52,
                    0.70,
                    top(s * 2.47, y / (width(s * 2.47) - 0.038))[2],
                ]
            ]
            for y in np.linspace(-width(s * 2.47) + 0.038, width(s * 2.47) - 0.038, 69)
        ],
        PAINT,
    )
    for z in [0.23]:
        pipe(
            [fascia(s, y, z, 0.008) for y in np.linspace(-0.85, 0.85, 72)],
            0.008,
            TRIM if z != 0.23 else ALU,
        )
    for j in [-1, 1]:
        grid(
            "Corner",
            [
                [point(s * 2.47, z, j), fascia(s, j * (width(s * 2.47) - 0.039), z)]
                for z in np.linspace(0.152, shoulder(s * 2.47), 15)
            ],
            PAINT,
        )


def panel(s, pts, m, off=0.015):
    grid(
        "Fascia insert", [[fascia(s, y, z, off) for z in (a, b)] for y, a, b in pts], m
    )


def grille(s, cs, mat, border, r=0.008):
    panel(s, cs, mat)
    p = [fascia(s, y, b, 0.018) for y, a, b in cs] + [
        fascia(s, y, a, 0.019) for y, a, b in cs[::-1]
    ]
    pipe(p + [p[0]], r, border)


grille(
    1,
    [
        (-0.498, 0.539, 0.625),
        (-0.474, 0.497, 0.677),
        (-0.38, 0.438, 0.69),
        (0, 0.422, 0.694),
        (0.38, 0.438, 0.69),
        (0.474, 0.497, 0.677),
        (0.498, 0.539, 0.625),
    ],
    BLACK,
    ALU,
    0.014,
)
for z in [0.465, 0.498, 0.531, 0.564, 0.597, 0.63, 0.663]:
    w = min(0.475, 0.389 + (z - 0.47) * 1.12)
    pipe([fascia(1, y, z, 0.022) for y in np.linspace(-w, w, 31)], 0.006, REFL)
grille(
    1,
    [
        (-0.444, 0.293, 0.345),
        (-0.39, 0.256, 0.374),
        (0, 0.247, 0.37),
        (0.39, 0.256, 0.374),
        (0.444, 0.293, 0.345),
    ],
    BLACK,
    TRIM,
)
for s in (-1, 1):

    def f(y, z, d=0.023):
        return fascia(1, s * y, z, d)

    grille(
        1,
        [
            (s * y, a, b)
            for y, a, b in [
                (0.503, 0.556, 0.641),
                (0.557, 0.537, 0.689),
                (0.704, 0.563, 0.727),
                (0.785, 0.601, 0.733),
                (0.834, 0.68, 0.728),
            ]
        ],
        TRIM,
        ALU,
    )
    for y in [0.603, 0.732]:
        x, w, z = f(y, 0.638)
        oval((x, w, z), (0.013, 0.053, 0.049), BLACK)
        oval((x + 0.008, w, z), (0.012, 0.031, 0.029), LED)
    pipe(
        [
            f(a, b, 0.033)
            for a, b in [
                (0.532, 0.623),
                (0.589, 0.564),
                (0.705, 0.587),
                (0.78, 0.639),
                (0.81, 0.698),
            ]
        ],
        0.009,
        LED,
    )
    grille(
        1,
        [
            (s * y, a, b)
            for y, a, b in [
                (0.526, 0.287, 0.345),
                (0.579, 0.261, 0.404),
                (0.78, 0.28, 0.463),
                (0.821, 0.33, 0.442),
            ]
        ],
        TRIM,
        BLACK,
    )
    for z in [0.307, 0.34, 0.373]:
        pipe([f(0.59, z), f(0.765, z + 0.036)], 0.005, ALU)
    grille(
        -1,
        [
            (s * y, a, b)
            for y, a, b in [
                (0.314, 0.679, 0.785),
                (0.424, 0.635, 0.805),
                (0.612, 0.632, 0.82),
                (0.814, 0.698, 0.828),
            ]
        ],
        RED,
        TRIM,
    )
    for z in [0.66, 0.708]:
        pipe(
            [
                fascia(-1, s * y, z + k, 0.023)
                for y, k in [
                    (0.349, 0.069),
                    (0.427, 0.016),
                    (0.584, 0.01),
                    (0.69, 0.025),
                    (0.79, 0.069),
                ]
            ],
            0.011,
            STOP,
        )
    pipe(
        [
            fascia(-1, s * 0.803, 0.738, 0.025),
            (-2.26, s * 0.857, 0.736),
            (-2.226, s * 0.893, 0.749),
            (-2.09, s * 0.929, 0.791),
        ],
        0.027,
        RED,
    )
    pipe(
        [
            fascia(-1, s * 0.806, 0.749, 0.041),
            (-2.26, s * 0.878, 0.748),
            (-2.226, s * 0.914, 0.761),
            (-2.11, s * 0.947, 0.799),
        ],
        0.009,
        STOP,
    )
    oval((-2.384, s * 0.636, 0.239), (0.106, 0.122, 0.066), ALU)
    oval((-2.422, s * 0.636, 0.24), (0.080, 0.109, 0.052), BLACK)
    pipe(
        [fascia(-1, s * 0.519, 0.376, 0.013), fascia(-1, s * 0.766, 0.392, 0.013)],
        0.011,
        STOP,
    )
for s in [-1, 1]:
    pipe(
        [
            fascia(s, y, 0.165 + 0.021 * y * y, 0.02)
            for y in np.linspace(-0.81, 0.81, 64)
        ],
        0.027,
        TRIM,
    )
    pipe(
        [
            fascia(s, y, 0.156 + 0.021 * y * y, 0.046)
            for y in np.linspace(-0.81, 0.81, 64)
        ],
        0.005,
        REFL,
    )
for s in [-1, 1]:
    pipe(
        [
            fascia(-1, s * y, z, 0.003)
            for y, z in [
                (0.584, 0.895),
                (0.596, 0.814),
                (0.589, 0.632),
                (0.537, 0.452),
                (0.49, 0.421),
                (0, 0.421),
            ]
        ],
        0.006,
        BLACK,
    )
    pipe(
        [
            fascia(-1, s * y, z, 0.006)
            for y, z in [
                (0, 0.624),
                (0.265, 0.623),
                (0.293, 0.595),
                (0.337, 0.48),
                (0.397, 0.425),
                (0.489, 0.423),
            ]
        ],
        0.009,
        TRIM,
    )
    pipe(
        [
            fascia(-1, s * y, z, 0.011)
            for y, z in [(0, 0.622), (0.265, 0.621), (0.293, 0.593)]
        ],
        0.006,
        ALU,
    )
    pipe(
        [fascia(-1, s * y, 0.339 + 0.035 * y, 0.005) for y in np.linspace(0, 0.82, 21)],
        0.007,
        TRIM,
    )
    pipe(
        [
            fascia(1, s * y, 0.505 + 0.047 * y, 0.005)
            for y in np.linspace(0.48, 0.84, 19)
        ],
        0.006,
        TRIM,
    )
    pts = [
        (2.47, 0.828, 0.728),
        (2.412, 0.845, 0.747),
        (2.318, 0.868, 0.759),
        (2.206, 0.898, 0.77),
        (2.11, 0.914, 0.777),
    ]
    grid(
        "Lamp return",
        [
            [
                (inset(x, y), s * (y + 0.017), z),
                (inset(x, y), s * (y + 0.02), z - 0.111 * (1 - i / 4)),
            ]
            for i, (x, y, z) in enumerate(pts)
        ],
        TRIM,
    )
    pipe(
        [
            (inset(x, y), s * (y + 0.026), z - 0.052 * (1 - i / 4))
            for i, (x, y, z) in enumerate(pts)
        ],
        0.006,
        BRASS,
    )
for s, z in [(1, 0.394), (-1, 0.518)]:
    block((s * 2.494, 0, z), (0.038, 0.549, 0.135), TRIM, 0.014)
    block((s * 2.515, 0, z), (0.013, 0.512, 0.11), TAG, 0.005)
    for j in (-1, 1):
        pipe(
            [
                fascia(s, j * 0.05, 0.575 if s > 0 else 0.761, 0.044),
                fascia(s, 0, 0.548 if s > 0 else 0.734, 0.054),
                fascia(s, -j * 0.05, 0.575 if s > 0 else 0.761, 0.044),
            ],
            0.012,
            ALU,
        )
pipe([fascia(-1, y, 0.868, 0.019) for y in np.linspace(-0.82, 0.82, 80)], 0.011, ALU)
# Tyres, machined split spokes, rotors.
for rot in [-1, 1]:
    for sideY in [-1, 1]:

        def at(r, d, t):
            return (1.49 * rot + r * cos(t), sideY * (0.812 + d), 0.372 + r * sin(t))

        def spin(seq, m, k=72):
            grid(
                "Wheel",
                [[at(r, d, t) for r, d in seq] for t in np.linspace(0, 2 * pi, k + 1)],
                m,
            )

        spin(
            [
                (0.25, -0.11),
                (0.34, -0.126),
                (0.368, -0.098),
                (0.374, -0.073),
                (0.374, 0.073),
                (0.369, 0.092),
                (0.353, 0.109),
                (0.33, 0.121),
                (0.289, 0.126),
                (0.266, 0.121),
                (0.249, 0.105),
                (0.25, -0.11),
            ],
            RUBBER,
        )
        spin(
            [
                (0.232, 0.105),
                (0.248, 0.119),
                (0.258, 0.119),
                (0.266, 0.112),
                (0.265, 0.088),
                (0.239, 0.081),
            ],
            ALU,
        )
        spin(
            [
                (0.04, 0.053),
                (0.207, 0.053),
                (0.211, 0.06),
                (0.21, 0.067),
                (0.04, 0.068),
            ],
            DISC,
        )
        spin([(0.215, 0.054), (0.236, 0.104), (0.241, 0.102)], TRIM)
        for r in [0.293, 0.339]:
            spin([(r - 0.002, 0.122), (r + 0.002, 0.124)], TRIM)
        for i in range(5):
            a = 2 * pi * i / 5
            for j in [-1, 1]:

                def spoke(dep, m):
                    pts = [
                        (0.036, a + 0.43 * j),
                        (0.1, a + 0.128 * j),
                        (0.249, a + 0.245 * j),
                        (0.249, a + 0.141 * j),
                        (0.133, a + 0.023 * j),
                        (0.04, a - 0.12 * j),
                    ]
                    vs = [at(r, dep - 0.04 + w, t) for w in [0, 0.04] for r, t in pts]
                    surface(
                        "Split spoke",
                        vs,
                        [tuple(range(6)), tuple(range(11, 5, -1))]
                        + [(l, (l + 1) % 6, (l + 1) % 6 + 6, l + 6) for l in range(6)],
                        m,
                        False,
                        0.004,
                    )

                spoke(0.126, ALU)
            oval(at(0.039, 0.133, a), (0.009, 0.005, 0.009), TRIM, 9)
        oval(at(0, 0.122, 0), (0.056, 0.016, 0.056), TRIM)
        oval(at(0, 0.134, 0), (0.028, 0.009, 0.028), ALU)
        rot0 = rot
        rot = 0
        block(
            (rot0 * 1.49 - 0.151, sideY * 0.89, 0.373), (0.068, 0.045, 0.18), RED, 0.021
        )
        rot = rot0
# Export evaluated geometry with split normals and wheel grouping for animation.
dg = bpy.context.evaluated_depsgraph_get()
arrays = []
for ob in bpy.context.scene.objects:
    eo = ob.evaluated_get(dg)
    mesh = eo.to_mesh()
    mesh.calc_loop_triangles()
    verts = np.empty((len(mesh.vertices), 3), "f")
    mesh.vertices.foreach_get("co", verts.ravel())
    normals = np.empty((len(mesh.loops), 3), "f")
    mesh.corner_normals.foreach_get("vector", normals.ravel())
    loops = np.empty(len(mesh.loops), "i")
    mesh.loops.foreach_get("vertex_index", loops)
    tris = np.empty((len(mesh.loop_triangles), 3), "i")
    mesh.loop_triangles.foreach_get("loops", tris.ravel())
    flat = tris.ravel()
    arrays.append(
        np.column_stack(
            (
                verts[loops[flat]],
                normals[flat],
                np.full(len(flat), ob["kind"]),
                np.full(len(flat), ob["axle"]),
            )
        ).astype("f")
    )
    eo.to_mesh_clear()
mesh = np.concatenate(arrays)
if "--asset-only" not in sys.argv:
    np.savez_compressed(C / "coupe.npz", mesh=mesh)
if "--save-blend" in sys.argv:
    # Make the file easy to position and spin independently of the offline renderer.
    from mathutils import Vector

    scene = bpy.context.scene

    def group(title, loc, parent=None):
        obj = bpy.data.objects.new(title, None)
        scene.collection.objects.link(obj)
        obj.empty_display_size = 0.18
        obj.location = loc
        obj.parent = parent
        return obj

    items = list(scene.objects)
    root = group("NOIR | 2012", (0, 0, 0))
    wheels = {
        (x, y): group(
            ("Front" if x > 0 else "Rear") + (" L" if y > 0 else " R"),
            (1.49 * x, 0.812 * y, 0.372),
            root,
        )
        for x in [-1, 1]
        for y in [-1, 1]
    }
    body = group("Body", (0, 0, 0), root)
    for ob in items:
        a = ob["axle"]
        par = wheels[a, 1 if ob.data.vertices[0].co.y > 0 else -1] if a else body
        ob.parent = par
        ob.location = -par.location
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            space = area.spaces.active
            space.region_3d.view_distance = 7.1
            space.region_3d.view_location = (0, 0, 0.65)
            space.region_3d.view_rotation = Vector((7, -6, 2.1)).to_track_quat("Z", "Y")
            space.overlay.show_overlays = False
            space.shading.color_type = "MATERIAL"
            space.shading.show_cavity = True
    scene.unit_settings.system = "METRIC"
    scene.render.fps = 30
    bpy.ops.wm.save_as_mainfile(filepath=str(C / "Noir-Car.blend"), compress=True)
print("triangles", len(mesh) // 3)
