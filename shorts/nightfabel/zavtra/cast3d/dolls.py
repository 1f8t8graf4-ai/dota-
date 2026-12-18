"""Parametric heads and tailoring. Local coordinates in half-heads, +Y up, +Z forwards."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "motion"))
from stage import *
from scipy.interpolate import CubicSpline, PchipInterpolator
from functools import lru_cache

skin = ["f1bb98", "edb28a", "e4a178", "d99b7d"]
hair = ["ad7548", "492c27", "45241c", "888183"]
suit = ["203654", "e2e1d9", "1b2b42", "30313c"]
trim = ["334e70", "f3f0e2", "293e5b", "484956"]
cream = "fff4e6"
gold = "cf9453"


def mesh(o, p, c, mat=0, out=None):
    n = unit(np.cross(np.gradient(p, axis=1), np.gradient(p, axis=0)))
    if out is not None and np.mean(np.sum(n * out, axis=2)) < 0:
        n = -n
    o.add(p, n, c, mat)


def steps(n):
    return np.linspace(0, 1, n)


def pipe(o, points, r, c, m=0, k=20, w=10):
    pts = np.array(points)
    s = steps(len(pts))
    u = steps(k)
    P = CubicSpline(s, pts)(u)
    d = unit(np.gradient(P, axis=0))
    ref = np.eye(3)[np.argmin(np.max(abs(d), axis=0))]
    a = unit(np.cross(d, ref))
    b = unit(np.cross(d, a))
    t = steps(w + 1)[None, :, None] * pi * 2
    n = a[:, None] * np.cos(t) + b[:, None] * np.sin(t)
    rr = np.interp(u, steps(len(r)), r)[:, None, None] if isinstance(r, (list, tuple)) else r
    o.add(P[:, None] + n * rr, n, c, m)


def lathe(o, rows, c, N=48):
    y, w, d, z = CubicSpline(steps(len(rows)), rows)(steps(len(rows) * 5)).T
    t = steps(N + 1) * pi * 2
    p = np.stack(
        [w[:, None] * np.sin(t), y[:, None] + t * 0, z[:, None] + d[:, None] * np.cos(t)], 2
    )
    mesh(o, p, c, out=p - [0, np.mean(y), 0])


def patch(o, coords, c):
    # Convex fabric panels, attached to suit front.
    p = np.array(coords + [coords[0]], float)
    o.add(np.array([p, p * 0 + p[:-1].mean(0)]), unit([0.04, 0.18, 1]), c)


prof = PchipInterpolator(
    [-1.01, -0.96, -0.85, -0.68, -0.47, -0.15, 0.15, 0.4, 0.66, 0.84, 0.96, 1.016],
    [
        [0.01, 0.013, 0.26],
        [0.235, 0.32, 0.217],
        [0.44, 0.52, 0.144],
        [0.588, 0.684, 0.049],
        [0.685, 0.777, 0.006],
        [0.75, 0.834, 0],
        [0.767, 0.855, -0.018],
        [0.752, 0.835, -0.031],
        [0.66, 0.768, -0.054],
        [0.516, 0.615, -0.064],
        [0.322, 0.399, -0.051],
        [0.01, 0.01, -0.047],
    ],
)


def shape(x, y, z):
    # Sculpt sockets, cheeks, chin, ridge and tip continuously into the mesh.
    def g(cx, cy, w, h):
        return np.exp(-(((abs(x) - cx) / w) ** 2 + ((y - cy) / h) ** 2))

    return (
        z
        + 0.064 * g(0.39, -0.255, 0.259, 0.16)
        - 0.078 * g(0.307, -0.041, 0.203, 0.116)
        + 0.04 * g(0.286, 0.158, 0.24, 0.082)
        + 0.146 * g(0, -0.154, 0.09, 0.237)
        + 0.168 * g(0, -0.298, 0.122, 0.091)
        + 0.061 * g(0.11, -0.318, 0.058, 0.046)
        + 0.058 * g(0, -0.551, 0.34, 0.17)
        + 0.058 * g(0, -0.792, 0.249, 0.107)
    )


def front(x, y):
    w, d, z = np.moveaxis(prof(y), -1, 0)
    return shape(x, y, z + d * np.sqrt(np.maximum(0.001, 1 - (x / w) ** 2)))


def on(x, y, extra=0.014):
    return np.stack(np.broadcast_arrays(x, y, front(x, y) + extra), -1)


def cap(o, id):
    col = hair[id]
    t, u = np.meshgrid(np.linspace(-pi, pi, 101), steps(44))
    edge = (
        0.55
        - 0.83 * (1 - np.cos(t))
        - 0.19 * np.exp(-(((abs(t) - 1.21) / 0.176) ** 2))
        + 0.09 * np.sin(t * 2.7)
    )
    edge = np.clip(edge, -0.62, 0.64)
    y = edge + (1.014 - edge) * u
    w, d, z = np.moveaxis(prof(y), -1, 0)
    p = np.stack(((w + 0.035) * np.sin(t), y + 0.053 * u, z + (d + 0.037) * np.cos(t)), 2)
    mesh(o, p, col, out=p)
    # Swept volumes follow the parting, with narrower raised ridges along the sweep.
    if id == 2:
        for j in range(13):
            x = (j - 6) / 6
            pipe(
                o,
                [
                    (0.686 * x, 0.57 - 0.267 * x * x, 0.646 - 0.352 * x * x),
                    (0.61 * x, 0.893 - 0.356 * x * x, 0.597 - 0.187 * x * x),
                    (0.56 * x + 0.099, 1.008 - 0.38 * x * x, 0.09),
                    (0.519 * x, 0.804 - 0.23 * x * x, -0.5),
                ],
                [0.035, 0.133, 0.122, 0.083],
                col,
                k=28,
            )
        return
    if id == 3:
        return
    for sign, count in [(-1, 7), (1, 4)]:
        for j in range(count):
            u = j / (count - 1)
            if sign < 0:
                pts = [
                    (0.404 - 0.024 * u, 0.673 + 0.18 * u, 0.538 - 0.17 * u),
                    (0.135, 0.662 + 0.317 * u, 0.747 - 0.42 * u),
                    (-0.302, 0.526 + 0.464 * u, 0.769 - 0.48 * u),
                    (-0.63, 0.32 + 0.487 * u, 0.51 - 0.47 * u),
                    (-0.748, 0.102 + 0.344 * u, 0.094 - 0.41 * u),
                ]
                r = [0.054, 0.129, 0.124, 0.084, 0.013]
                c = (
                    ["9c642d", "b97c41", "d79851", "dca85c", "d7a156", "c98c44", "b87538"][j]
                    if id == 0
                    else col
                )
            else:
                pts = [
                    (0.383, 0.65 + 0.16 * u, 0.508 - 0.14 * u),
                    (0.59, 0.536 + 0.195 * u, 0.51 - 0.33 * u),
                    (0.739, 0.323 + 0.17 * u, 0.266 - 0.32 * u),
                    (0.744, 0.09 + 0.116 * u, 0.081 - 0.39 * u),
                ]
                r = [0.034, 0.095, 0.074, 0.019]
                c = "b07a39" if id == 0 else col
            pipe(o, pts, r, c, k=33, w=14)
    for s in [-1, 1]:
        pipe(
            o,
            [(0.718 * s, 0.403, 0.227), (0.732 * s, 0.134, 0.226), (0.724 * s, -0.104, 0.196)],
            [0.056, 0.059, 0.022],
            col,
        )


@lru_cache(None)
def head(id):
    o = Model()
    t, y = np.meshgrid(np.linspace(-pi, pi, 161), np.linspace(-1.01, 1.016, 123))
    w, d, z = np.moveaxis(prof(y), -1, 0)
    x = w * np.sin(t)
    z = z + d * np.cos(t)
    z = np.where(np.cos(t) > 0, shape(x, y, z), z)
    p = np.stack([x, y, z], 2)
    mesh(o, p, skin[id], out=p)
    for s in [-1, 1]:
        o.ball((s * 0.745, -0.193, -0.014), (0.137, 0.224, 0.117), skin[id], N=28)
        o.ball(
            (s * 0.788, -0.187, 0.069),
            (0.068, 0.137, 0.039),
            "b76349" if id != 1 else "904539",
            N=22,
        )
        o.ball((s * 0.742, -0.245, 0.087), (0.056, 0.097, 0.053), skin[id], N=18)
        o.ball(on(0.095 * s, -0.342, 0.001), (0.031, 0.012, 0.017), "883f31", N=16)
    if id != 1:
        cap(o, id)
    if id == 3:
        for s in [-1, 1]:
            t = np.linspace(0, 2 * pi, 54)
            pipe(
                o,
                [on(s * 0.307 + 0.253 * cos(a), -0.063 + 0.159 * sin(a), 0.101) for a in t],
                0.014,
                "59301c",
                1,
                62,
            )
        pipe(
            o,
            [on(-0.063, -0.025, 0.11), on(0, 0, 0.123), on(0.063, -0.025, 0.11)],
            0.014,
            "59301c",
            1,
        )
    return o


def features(id, gaze, blink, say, smile, brow):
    o = Model()
    for s in (-1, 1):
        cx = 0.298 * s
        cy = -0.036
        width = 0.17 if id != 1 else 0.159
        h = (0.076 if id == 0 else 0.071) * (1 - 0.98 * blink)
        t, q = np.meshgrid(np.linspace(-1, 1, 44), np.linspace(-1, 1, 19))

        def eyelid(t, q):
            return cy + h * (0.12 + q) * np.maximum(0, 1 - abs(t) ** 1.74) ** 0.77 + 0.008 * s * t

        def eye(x, y):
            return on(x, y, 0.014 + 0.082 * (1 - ((x - cx) / 0.22) ** 2 - ((y - cy) / 0.23) ** 2))

        if blink < 0.94:
            p = eye(cx + width * t, eyelid(t, q))
            mesh(o, p, "fff4de", out=[0, 0, 1])
            xx = cx + 0.995 * width * t
            for r, c, d in [
                (0.076, "231b21", 0.002),
                (0.063, "446377" if id < 2 else "844423", 0.004),
                (0.044, "16151a", 0.006),
                (0.017, "fffbea", 0.009),
            ]:
                dx = gaze[0] - 0.012 * s - (0.025 if d > 0.008 else 0)
                dy = gaze[1] + (0.026 if d > 0.008 else 0)
                xx = cx + dx + r * t
                edge = np.sqrt(np.clip(1 - t * t, 0, 1)) * r
                yy = np.clip(
                    cy + dy + q * edge,
                    eyelid((xx - cx) / width, -1),
                    eyelid((xx - cx) / width, 1),
                )
                p = eye(xx, yy)
                p[..., 2] += d
                mesh(o, p, c, 5.25 if d > 0.008 else 0, out=[0, 0, 1])
        for side in (-1, 1):
            t = np.linspace(-1, 1, 17)
            pipe(
                o,
                eye(cx + width * t, eyelid(t, side)),
                [0.005, 0.014 if side > 0 else 0.006, 0.009],
                "492628" if side > 0 else "a45a46",
                k=34,
            )
        bold = 0.025 if id == 1 else 0.033
        pipe(
            o,
            [
                on(s * x, y + brow * a, 0.033)
                for x, y, a in [
                    (0.128, 0.155, 1),
                    (0.264, 0.194, 0.86),
                    (0.393, 0.198, 0.32),
                    (0.523, 0.144, -0.3),
                ]
            ],
            [bold * 0.64, bold, bold * 0.89, 0.009],
            ["815537", "9e704c", "352322", "5a4843"][id],
        )
    # Lip contour and opening are projected onto the muzzle, not a floating object.
    width = 0.212 + 0.061 * max(0, smile) + 0.014 * say
    t, q = np.meshgrid(np.linspace(-1, 1, 51), steps(11))

    def lips(t, q):
        return (
            -0.541
            + 0.067 * smile * t * t
            + 0.004 * cos(t.mean())
            - (0.012 + 0.167 * say) * (1 - t * t) * (q - 0.22)
        )

    p = on(width * t, lips(t, q), 0.023)
    mesh(o, p, "4d2022", out=[0, 0, 1])
    if say > 0.25:
        mesh(o, on(width * t, lips(t, q * 0.243), 0.028), "fff1dd", out=[0, 0, 1])
    for j in [0, 1]:
        t = np.linspace(-1, 1, 25)
        pipe(
            o,
            on(width * t, lips(t, j) + (0.009 if not j else -0.014) * (1 - t * t), 0.021),
            [0.005, 0.017 if not j else 0.016, 0.005],
            "9f4d3a" if not j else "c67256",
            k=29,
        )
    return o


def satin(o, kind=-1):
    for a in o.mesh:
        a[a[:, 9] == 0, 9] = kind
    return o


@lru_cache(None)
def torso(id):
    o = Model()
    c = suit[id]
    lathe(
        o,
        [
            (-3.76, 0.018, 0.021, 0),
            (-3.71, 1.21, 0.65, -0.08),
            (-3.32, 1.226, 0.651, -0.06),
            (-2.51, 1.155, 0.619, 0),
            (-1.57, 1.257, 0.684, 0),
            (-0.89, 1.334, 0.696, 0),
            (-0.38, 1.409, 0.61, 0),
            (-0.161, 1.236, 0.514, 0),
            (0.058, 0.54, 0.42, 0),
            (0.078, 0.08, 0.08, 0),
        ],
        c,
    )
    lathe(
        o,
        [
            (-0.243, 0.42, 0.421, 0.143),
            (0.145, 0.402, 0.388, 0.139),
            (0.755, 0.392, 0.373, 0.067),
        ],
        skin[id],
    )
    collar = "ebe9e3" if id != 1 else "273244"
    if id != 1:
        patch(
            o,
            [
                (-0.409, 0.049, 0.491),
                (0.409, 0.049, 0.491),
                (0.413, -0.69, 0.768),
                (0, -1.96, 0.726),
                (-0.413, -0.69, 0.768),
            ],
            collar,
        )
    if id != 1:
        patch(
            o,
            [
                (-0.397, 0.088, 0.455),
                (0.397, 0.088, 0.455),
                (0.167, -0.313, 0.821),
                (-0.167, -0.313, 0.821),
            ],
            "f6f5eb",
        )
        tie = ["8b2f36", "", "9b382c", "364961"][id]
        patch(
            o,
            [
                (0, -0.624, 0.83),
                (-0.072, -0.633, 0.829),
                (-0.155, -1.72, 0.781),
                (0, -1.976, 0.77),
                (0.15, -1.72, 0.781),
                (0.072, -0.633, 0.829),
            ],
            tie,
        )
        patch(
            o,
            [
                (-0.19, -0.256, 0.898),
                (0.19, -0.256, 0.898),
                (0.089, -0.676, 0.84),
                (-0.089, -0.676, 0.84),
            ],
            tie,
        )
        pipe(
            o,
            [(-0.112, -1.28, 0.815), (0, -1.272, 0.82), (0.108, -1.26, 0.815)],
            0.022,
            gold,
            1,
            k=7,
        )
    else:
        patch(
            o,
            [
                (-0.341, 0.13, 0.387),
                (0.341, 0.13, 0.387),
                (0.257, -0.381, 0.861),
                (0, -0.926, 0.822),
                (-0.257, -0.381, 0.861),
            ],
            skin[id],
        )

    for s in [-1, 1]:
        patch(
            o,
            [
                ((0.242 if id == 1 else 0) * s, -0.35, 0.879),
                (0.38 * s, 0.187, 0.233),
                (0.552 * s, -0.119, 0.633),
                (0.351 * s, -0.717, 0.812),
            ],
            "fffaf1" if id != 1 else "fffef7",
        )
        if id == 1:
            continue
        patch(
            o,
            [
                (0.408 * s, 0.151, 0.323),
                (0.97 * s, -0.307, 0.536),
                (0.769 * s, -0.425, 0.675),
                (0.49 * s, -0.714, 0.788),
            ],
            trim[id],
        )
        patch(
            o,
            [
                (0.767 * s, -0.421, 0.694),
                (1.079 * s, -0.653, 0.514),
                (0.04 * s, -2.16, 0.727),
                (0.456 * s, -0.62, 0.789),
            ],
            trim[id],
        )
        pipe(
            o,
            [(1.069 * s, -0.662, 0.517), (0.562 * s, -1.397, 0.681), (0.037 * s, -2.144, 0.731)],
            0.009,
            "647288",
            k=11,
        )
    if id == 1:
        pipe(
            o,
            [(0, -0.89, 0.776), (0, -1.36, 0.74), (0, -2.62, 0.65), (0, -3.48, 0.61)],
            0.024,
            "c5beb4",
        )
        for y in [-1.04, -1.64, -2.24, -2.84]:
            o.ball((0, y, 0.789 + 0.062 * (y + 1)), 0.047, "fff9e6")
        return satin(o)
    pipe(
        o,
        [(0.719, -1.214, 0.597), (0.879, -1.18, 0.526), (1.055, -1.146, 0.422)],
        0.025,
        trim[id],
    )
    patch(o, [(0.771, -1.2, 0.592), (0.8, -1.081, 0.586), (0.99, -1.145, 0.471)], cream)
    for y in [-2.276, -2.865]:
        o.ball((0, y, 0.665), (0.068, 0.064, 0.03), "131722", N=20)
    return satin(o)


@lru_cache(None)
def limb(id, part):
    # Local +Y along the limb. Rounded elbows overlap inside the sleeve.
    o = Model()
    r = [0.362, 0.295, 0.489, 0.351][part]
    end = [0.3, 0.222, 0.355, 0.261][part]
    c = suit[id]
    lathe(
        o,
        [
            (-0.188, 0.009, 0.009, 0),
            (-0.122, 0.713 * r, 0.713 * r, 0),
            (0, r, r, 0),
            (0.34, r * 0.97, r * 0.98, 0.01),
            (0.827, end * 1.07, end * 1.07, 0),
            (0.985, end, end, 0),
            (1.01, 0.018, 0.018, 0),
        ],
        c,
        28,
    )
    if part == 1:
        o.cyl(0, 0.987, 0, 0.199, 0.13, "e9e9ea" if id != 1 else trim[id])
        for j in range(3):
            o.ball((0, 0.737 + j * 0.069, 0.242 - j * 0.008), 0.033, "b9935a", 1)
    return satin(o)


def bone(id, part, a, b):
    d = np.subtract(b, a)
    x = unit(np.cross(d, [0, 0, 1] if abs(unit(d)[2]) < 0.94 else [1, 0, 0]))
    return limb(id, part), np.array(a), np.stack([x, d, unit(np.cross(x, d))], 1)


@lru_cache(None)
def fist(id, side, loose):
    # Local wrist at origin, fingers curl along +Z and down.
    o = Model()
    c = skin[id]
    o.ball((0, 0, 0.181), (0.212, 0.137, 0.269), c, N=26)
    for j in range(4):
        x = (j - 1.5) * 0.099 * side
        z = 0.546 - 0.042 * abs(j - 1) - 0.034 * (j == 3)
        pts = (
            [
                (x * 0.84, 0.034, 0.226),
                (x, 0.039, 0.368),
                (x, -0.004, z),
                (x, -0.101, z + 0.074),
                (x, -0.141, z + 0.079),
            ]
            if loose
            else [
                (x * 0.85, 0.04, 0.203),
                (x, 0.062, 0.357),
                (x, -0.016, 0.45),
                (x, -0.14, 0.42),
                (x, -0.161, 0.316),
            ]
        )
        pipe(o, pts, [0.069, 0.061, 0.057, 0.048, 0.009], c, k=14)
    pipe(
        o,
        [
            (-0.087 * side, -0.024, 0.09),
            (-0.202 * side, -0.044, 0.24),
            (-0.239 * side, -0.108, 0.397),
            (-0.185 * side, -0.142, 0.444),
        ],
        [0.086, 0.082, 0.065, 0.028],
        c,
        k=13,
    )
    return satin(o)


def face(id, base, R, gaze=(0, 0), blink=0, say=0, smile=0, brow=0):
    draw(satin_head(id), base, R)
    draw(satin(features(id, gaze, blink, say, smile, brow)), base, R)


@lru_cache(None)
def satin_head(id):
    return satin(head(id))


def pulse(t, center, width):
    return math.exp(-(((t - center) / width) ** 2))


def actor(id, base, size=1, Y=0, pitch=0, roll=0, body=0, lean=0, rest=False, **expr):
    base = np.array(base)
    R = ry(body) @ rx(lean) * size
    draw(torso(id), base, R)

    def world(v):
        return base + R @ v

    for s in [-1, 1]:
        a = (s * 1.193, -0.434, 0)
        b = (s * 1.482, -1.982, 0.223 if rest else -0.12)
        c = (s * 1.094, -1.999, 1.72) if rest else (s * 1.505, -3.315, 0.338)
        for part, p, q in [(0, a, b), (1, b, c)]:
            obj, x, k = bone(id, part, p, q)
            draw(obj, world(x), R @ k)
        if rest:
            draw(fist(id, s, True), world(c), R @ ry(-s * 0.422))
    T = ry(Y) @ rx(pitch) @ rz(roll)
    center = world((0, 0.41, 0.109)) + T @ [0, 0.841 * size, 0.081 * size]
    scale = [(1.018, 1.052, 1), (1.007, 0.987, 1), (0.968, 1.053, 1), (1.092, 0.959, 1)][id]
    face(id, center, T @ np.diag(scale) * size, **expr)
