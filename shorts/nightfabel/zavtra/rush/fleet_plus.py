"""Procedural Moscow traffic for rush/street. Metres, +X forward, road at Z=0."""

from math import cos, sin, tau

import numpy as np

# Half length, half beam, shoulder, roof, tyre radius, axle centres,
# greenhouse at sill and eaves (rear, front), roof inset.
_PROFILES = {
    "sedan": (
        2.38,
        0.91,
        0.94,
        1.46,
        0.328,
        (-1.39, 1.42),
        (-1.71, 1.13),
        (-0.94, 0.42),
        0.151,
    ),
    "wagon": (
        2.31,
        0.89,
        0.91,
        1.52,
        0.319,
        (-1.36, 1.35),
        (-2.25, 1.12),
        (-1.98, 0.46),
        0.118,
    ),
    "van": (
        2.62,
        0.99,
        1.12,
        2.26,
        0.353,
        (-1.59, 1.68),
        (-2.61, 2.03),
        (-2.56, 1.49),
        0.071,
    ),
    "bus": (
        3.83,
        1.14,
        1.09,
        2.84,
        0.433,
        (-2.13, 1.86),
        (-3.82, 3.82),
        (-3.76, 3.63),
        0.055,
    ),
    "taxi": (
        2.15,
        0.87,
        0.96,
        1.52,
        0.306,
        (-1.27, 1.35),
        (-1.59, 1.09),
        (-1.02, 0.51),
        0.122,
    ),
    "compact": (
        1.84,
        0.83,
        0.91,
        1.49,
        0.293,
        (-1.21, 1.2),
        (-1.78, 1.13),
        (-1.44, 0.39),
        0.148,
    ),
}

# Material indices in noir/motor.py
(
    PAINT,
    GLASS,
    CHROME,
    TRIM,
    RUBBER,
    WHITE,
    RED,
    LENS,
    AMBER,
    GREY,
    BLACK,
    ALLOY,
    MILK,
    TAG,
) = range(14)


class _Mesh:
    def __init__(self):
        self.faces = []
        self.rotor = {}

    def quad(self, a, b, c, d, k):
        self.faces.extend(((a, b, c, k), (a, c, d, k)))

    def bridge(self, a, b, k):
        for i in range(len(a)):
            self.quad(a[i - 1], a[i], b[i], b[i - 1], k)

    def box(self, x, y, z, length, width, height, k):
        # Centre coordinates, including z.
        def layer(h):
            return [
                (x + i * length / 2, y + j * width / 2, h)
                for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ]

        a, b = layer(z - height / 2), layer(z + height / 2)
        self.bridge(a, b, k)
        self.quad(*a, k)
        self.quad(*b, k)

    def vao(self, g, p, name):
        xyz = np.asarray([f[:3] for f in self.faces], dtype="f")
        mat = np.asarray([f[3] for f in self.faces])
        pivot = np.asarray([self.rotor.get(i, 0.0) for i in range(len(xyz))])
        # Tesselate bodywork before rolling in bonnet, bumpers and glass.
        if name not in ("van", "bus"):
            for _ in range(3):
                large = (np.ptp(xyz, axis=1).max(axis=1) > 0.38) & (pivot == 0)
                a, b, c = xyz[large].transpose(1, 0, 2)
                ab, bc, ac = (a + b) / 2, (b + c) / 2, (a + c) / 2
                xyz = np.concatenate(
                    [xyz[~large]]
                    + [
                        np.stack(t, axis=1)
                        for t in ((a, ab, ac), (ab, b, bc), (ac, bc, c), (ab, bc, ac))
                    ]
                )
                mat = np.r_[mat[~large], np.tile(mat[large], 4)]
                pivot = np.r_[pivot[~large], np.tile(pivot[large], 4)]
            L, W, B, R = _PROFILES[name][:4]
            x, y, z = xyz.transpose(2, 0, 1)
            end = np.clip((abs(x) - L + 0.52) / 0.52, 0, 1) ** 2
            top = np.clip((z - 0.64) / 0.63, 0, 1)
            outer = np.minimum(1.0, abs(y) / W) ** 2
            x -= np.sign(x) * (0.135 * end * outer + 0.075 * top * outer)
            y *= 1.0 - 0.071 * end - 0.065 * top**2
            z += top * (0.054 - 0.126 * outer) - end * (
                0.044 + 0.061 * outer
            ) * np.clip(z / 0.67, 0, 1)
        normal = np.cross(xyz[:, 1] - xyz[:, 0], xyz[:, 2] - xyz[:, 0])
        size = np.linalg.norm(normal, axis=1)
        keep = size > 1e-9
        data = np.zeros((len(xyz), 3, 8), dtype="f")
        data[:, :, :3] = xyz
        data[keep, :, 3:6] = (normal[keep] / size[keep, None])[:, None, :]
        data[:, :, 6] = mat[:, None]
        data[:, :, 7] = pivot[:, None]
        return g.vertex_array(
            p, [(g.buffer(data[keep]), "3f 3f 1f 1f", "pos", "nor", "material", "axle")]
        )


def _wheel(m, x, side, w, r, spokes, steel):
    first = len(m.faces)

    def point(a, radius, depth):
        return x + r * radius * cos(a), side * (w + depth), r + r * radius * sin(a)

    # Recessed brake drum, rolled rim, tyre shoulder, tread and inner wall.
    profile = [
        (0, -0.047),
        (0.56, -0.047),
        (0.6, -0.008),
        (0.66, -0.006),
        (0.72, -0.014),
        (0.91, -0.009),
        (1, -0.036),
        (1, -0.205),
        (0.86, -0.224),
        (0, -0.224),
    ]
    rings = [
        [point(i * tau / 24, radius, d) for i in range(24)] for radius, d in profile
    ]
    for a, b, k in zip(
        rings, rings[1:], (BLACK, GREY, ALLOY, TRIM, RUBBER, RUBBER, RUBBER, TRIM, TRIM)
    ):
        m.bridge(a, b, k)
    for i in range(spokes):
        a = i * tau / spokes
        h = (0.39 if steel else 0.22) * tau / spokes
        m.quad(
            point(a - 0.34, 0.18, -0.004),
            point(a - h, 0.6, -0.012),
            point(a + h, 0.6, -0.012),
            point(a + 0.34, 0.18, -0.004),
            GREY if steel else ALLOY,
        )
    for i in range(12):
        a, b = i * tau / 12, (i + 1) * tau / 12
        m.quad(
            point(a, 0.24, -0.006),
            point(b, 0.24, -0.006),
            point(b, 0.12, 0),
            point(a, 0.12, 0),
            ALLOY,
        )
        m.faces.append((point(a, 0.12, 0), point(b, 0.12, 0), point(0, 0, 0), TRIM))

    m.rotor.update(dict.fromkeys(range(first, len(m.faces)), x))


def _build(name):
    m = _Mesh()
    box, q = m.box, m.quad
    l, w, belt, roof, r, axles, sill, eaves, inset = _PROFILES[name]
    bus, van = name == "bus", name == "van"
    utility = bus or van
    hatch = name in ("wagon", "compact")
    cut = 0.105 if utility else 0.155
    base = 0.21 if utility else 0.17
    shoulder = belt - 0.065
    edge = w - 0.047
    top = w - inset
    crown = roof - (0.15 if utility else 0.06)

    def outline(a, b, y, z, bevel):
        return [
            (a, -y + bevel, z),
            (a + bevel, -y, z),
            (b - bevel, -y, z),
            (b, -y + bevel, z),
            (b, y - bevel, z),
            (b - bevel, y, z),
            (a + bevel, y, z),
            (a, y - bevel, z),
        ]

    lower = outline(-l, l, w, base, cut)
    upper = outline(-l, l, w, shoulder, cut)
    deck = outline(-l + 0.009, l - 0.009, edge, belt, 0.096)
    m.bridge(upper, deck, PAINT)
    # Close both ends and corner chamfers. Leave actual openings for the tyres.
    for i in (0, 1, 3, 4, 5, 7):
        q(lower[i - 1], lower[i], upper[i], upper[i - 1], PAINT)
    box(0, 0, base + 0.035, 2 * l - 0.14, 2 * w - 0.53, 0.07, TRIM)
    for i in range(8):
        m.faces.append((deck[i - 1], deck[i], (0, 0, belt), PAINT))

    for s in (-1, 1):
        path = [(-l + cut, base)]
        for x in axles:
            radius = r + 0.046
            path.append((x - radius, base))
            for j in range(13):
                a = tau * (12 - j) / 24
                path.append((x + radius * cos(a), r + radius * sin(a)))
            path.append((x + radius, base))
            _wheel(
                m,
                x,
                s,
                w,
                r,
                {"sedan": 5, "wagon": 7, "compact": 6}.get(name, 10),
                utility or name == "taxi",
            )
        path.append((l - cut, base))
        for (a, za), (b, zb) in zip(path, path[1:]):
            if b - a > 0.0001:
                q(
                    (a, s * w, za),
                    (b, s * w, zb),
                    (b, s * w, shoulder),
                    (a, s * w, shoulder),
                    PAINT,
                )
            q(
                (a, s * w, za),
                (b, s * w, zb),
                (b, s * (w - 0.245), zb),
                (a, s * (w - 0.245), za),
                RUBBER,
            )
        for x in axles:
            box(
                x,
                s * (w - 0.249),
                (shoulder + base) / 2,
                2 * r + 0.12,
                0.012,
                shoulder - base,
                BLACK,
            )
        mid = sum(axles) / 2
        span = axles[1] - axles[0] - 2 * r - 0.1
        box(mid, s * w, base + 0.049, span, 0.019, 0.085, TRIM)
        box(
            mid,
            s * w,
            0.49,
            span,
            0.018,
            0.055 if utility else 0.028,
            TRIM if utility else ALLOY,
        )

    # Interpolate the window frames on the same tapered shell as the glass.
    low = outline(*sill, edge, belt, 0.096)
    high = outline(*eaves, top, crown, 0.115)
    for i in (1, 3, 5, 7):
        q(low[i - 1], low[i], high[i], high[i - 1], PAINT)
    cap = outline(eaves[0] + 0.079, eaves[1] - 0.079, top - 0.084, roof, 0.118)
    m.bridge(high, cap, PAINT)
    for i in range(8):
        m.faces.append((cap[i - 1], cap[i], (sum(eaves) / 2, 0, roof), PAINT))

    def panel(a, b, c, d, k, offset=0):
        q(at(a, c, offset), at(b, c, offset), at(b, d, offset), at(a, d, offset), k)

    for s in (-1, 1):

        def at(x, t, offset):
            return x, s * (edge + (top - edge) * t + offset), belt + (crown - belt) * t

        a, b = sill[0] + 0.096, sill[1] - 0.096
        c, d = eaves[0] + 0.115, eaves[1] - 0.115
        q(at(a, 0, 0), at(b, 0, 0), at(d, 1, 0), at(c, 1, 0), PAINT if van else TRIM)
        start = {"wagon": -0.97, "compact": -0.81, "van": 0.68}.get(name, -0.13)
        panes = {
            "bus": [-2.61, -1.32, -0.08, 1.15, 2.37],
            "van": [start],
            "wagon": [start, -0.14],
            "compact": [start, -0.18],
        }.get(name, [start])
        bottom, upper_t = (0.075, 0.81) if utility else (0.042, 0.948)

        def bounds(t):
            return [
                a + (c - a) * t + (0.16 if hatch else 0.065),
                *panes,
                b + (d - b) * t - 0.046,
            ]

        lo, hi = bounds(bottom), bounds(upper_t)
        for j in range(len(lo) - 1):
            if van and j == 0:
                continue
            q(
                at(lo[j] + 0.044, bottom, 0.009),
                at(lo[j + 1] - 0.044, bottom, 0.009),
                at(hi[j + 1] - 0.044, upper_t, 0.009),
                at(hi[j] + 0.044, upper_t, 0.009),
                GLASS,
            )
        if bus:
            panel(-3.42, 3.35, 0.63, 0.654, TRIM, 0.019)
            panel(-3.48, 3.39, 0.87, 0.99, PAINT, 0.01)
            if s < 0:
                for x in (-1.01, 2.99):
                    box(x, s * (w + 0.006), 1.31, 1.04, 0.025, 2.05, TRIM)
                    for dx in (-0.245, 0.245):
                        for z, h in ((0.755, 0.67), (1.73, 1.05)):
                            box(x + dx, s * (w + 0.022), z, 0.405, 0.012, h, GLASS)
                    box(x, s * (w + 0.024), 0.304, 1, 0.018, 0.039, AMBER)
            else:
                for z in (0.38, 0.45, 0.52, 0.59, 0.66):
                    box(-3.16, s * w, z, 0.72, 0.014, 0.029, BLACK)
        elif van:
            panel(-2.31, 0.55, 0.11, 0.77, TRIM, 0.009)
            panel(-2.28, 0.52, 0.135, 0.745, PAINT, 0.016)
            box(-1.03, s * w, 0.95, 2.82, 0.021, 0.04, TRIM)
        else:
            panel(
                a + 0.09,
                b - 0.08,
                0.003,
                0.035,
                CHROME if name == "sedan" else GREY,
                0.016,
            )
        if not bus:
            for x in (
                [start, -0.69] if van else [panes[-1], max(a + 0.16, axles[0] + 0.34)]
            ):
                z0 = r * 2 + 0.06 if x < axles[0] + r + 0.06 else base + 0.1
                box(x, s * w, (z0 + shoulder) / 2, 0.012, 0.012, shoulder - z0, TRIM)
                box(
                    x + 0.124,
                    s * (w + 0.014),
                    shoulder - 0.083,
                    0.166,
                    0.044,
                    0.044,
                    ALLOY if name in ("sedan", "wagon") else TRIM,
                )
        mx = b - (0.29 if utility else 0.25)
        mz = belt + (0.59 if bus else 0.18 if van else 0.091)
        reach = 0.034 if bus else 0.132
        box(mx, s * edge, mz, 0.062, 0.21, 0.051, TRIM)
        box(
            mx,
            s * (w + reach),
            mz + 0.032,
            0.139,
            0.144 if bus else 0.193,
            0.284 if utility else 0.116,
            TRIM,
        )
        box(
            mx - 0.071,
            s * (w + reach),
            mz + 0.032,
            0.014,
            0.124,
            0.229 if utility else 0.081,
            ALLOY,
        )

    for end in (-1, 1):
        rear = end < 0
        x0, x1 = sill[int(not rear)], eaves[int(not rear)]

        def at(u, t, offset):
            y = edge - 0.096 + (top - 0.115 - edge + 0.096) * t
            return x0 + (x1 - x0) * t + end * offset, u * y, belt + (crown - belt) * t

        panel(-1, 1, 0, 1, PAINT if van and rear else TRIM)
        if van and rear:
            for s in (-1, 1):
                panel(0.062 * s, 0.91 * s, 0.17, 0.81, TRIM, 0.012)
                panel(0.097 * s, 0.875 * s, 0.21, 0.77, GLASS, 0.019)
            panel(-0.017, 0.017, 0, 1, TRIM, 0.018)
        else:
            panel(-0.953, 0.953, 0.064, 0.79 if bus else 0.931, GLASS, 0.012)
            if bus:
                panel(-0.022, 0.022, 0, 0.8, TRIM, 0.022)
                if rear:
                    for t in (0.82, 0.87, 0.92):
                        panel(-0.83, 0.83, t, t + 0.024, GREY, 0.016)
                else:
                    # Amber dot-matrix route number 75.
                    for row, bits in enumerate(
                        ("1110111", "0010100", "0100111", "0100001", "0100111")
                    ):
                        for col, bit in enumerate(bits):
                            if bit == "1":
                                u, t = -0.83 + col * 0.043, 0.948 - row * 0.026
                                panel(u, u + 0.034, t, t + 0.021, AMBER, 0.018)
            if rear:
                panel(-0.26, 0.26, 0.924, 0.968, RED, 0.023)
            else:
                for u in (-0.81, 0.04):
                    q(
                        at(u, 0.103, 0.025),
                        at(u + 0.61, 0.063, 0.025),
                        at(u + 0.61, 0.082, 0.025),
                        at(u, 0.122, 0.025),
                        TRIM,
                    )

        # End faces. Registration UVs are baked into motor.frag.
        def face(y, z, width, height, k, depth):
            x = end * (l + depth)
            q(
                (x, y - width / 2, z - height / 2),
                (x, y + width / 2, z - height / 2),
                (x, y + width / 2, z + height / 2),
                (x, y - width / 2, z + height / 2),
                k,
            )

        box(end * l, 0, 0.323, 0.088, 2 * (w - cut), 0.183 if utility else 0.114, TRIM)
        ztag = 0.518 if rear else 0.394
        face(0, ztag, 0.557, 0.145, BLACK, 0.049)
        face(0, ztag, 0.517, 0.11, TAG, 0.055)
        if rear:
            face(0, 0.623, 0.628, 0.038, ALLOY, 0.022)
            if name == "sedan":
                face(0, 0.713, 1.24, 0.038, CHROME, 0.012)
            if van:
                face(0, 0.859, 0.022, 0.39, TRIM, 0.011)
        else:
            z = 0.715 if utility else 0.631
            grille = 0.97 if utility else 0.74
            face(0, z, grille, 0.32 if utility else 0.208, BLACK, 0.006)
            for i in range(-2, 3):
                face(
                    0,
                    z + i * (0.053 if utility else 0.036),
                    grille - 0.03,
                    0.014,
                    ALLOY if i == 2 or name == "sedan" else GREY,
                    0.012,
                )
            face(0, z, 0.106, 0.067, ALLOY, 0.021)
            if name == "sedan":
                face(0, z, 0.022, 0.201, CHROME, 0.027)

        for s in (-1, 1):
            # Wrap lenses around the chamfer onto the wings.
            vertical = rear and (hatch or utility)
            z = 0.757 if utility else 0.665
            h = (0.44 if utility else 0.299) if vertical else 0.158
            width = 0.162 if vertical else min(0.365, w - cut - 0.36)
            y = s * (w - cut - width / 2)
            face(y, z, width + 0.012, h + 0.036, TRIM, 0.009)
            face(y, z, width, h, LENS if rear else ALLOY, 0.015)
            if vertical:
                face(y, z + 0.15 * h, width * 0.76, h * 0.44, RED, 0.021)
                face(y, z - 0.17 * h, width * 0.76, h * 0.123, MILK, 0.021)
                face(y, z - 0.35 * h, width * 0.76, h * 0.14, AMBER, 0.021)
            elif rear:
                face(y, z + 0.023, width * 0.91, 0.062, RED, 0.022)
                face(y - s * width * 0.26, z - 0.042, width * 0.35, 0.033, MILK, 0.022)
            else:
                for shift, scale in ((-0.23, 0.29), (0.16, 0.42)):
                    face(y + s * width * shift, z, width * scale, 0.095, WHITE, 0.022)
                face(s * (w - cut - 0.121), 0.334, 0.139, 0.051, GREY, 0.051)
            for dz, height, k in (
                (0, h, LENS if rear else GREY),
                (0.018, 0.056, RED if rear else AMBER),
            ):
                off = 0.006 if dz == 0 else 0.012
                a, b = end * (l + off), end * (l - cut + off)
                u, v = s * (w - cut + off), s * (w + off)
                za, zb = z + dz - height / 2, z + dz + height / 2
                q((a, u, za), (b, v, za), (b, v, zb), (a, u, zb), k)
            box(
                end * (l - cut - 0.081),
                s * w,
                z,
                0.162,
                0.019,
                min(0.148, h),
                LENS if rear else AMBER,
            )

    if name == "taxi":
        box(-0.12, 0, roof + 0.019, 0.242, 0.528, 0.038, TRIM)
        box(-0.12, 0, roof + 0.098, 0.191, 0.484, 0.125, AMBER)
        for s in (-1, 1):
            for j in range(10):
                box(
                    -0.12 + s * 0.097,
                    (j - 4.5) * 0.043,
                    roof + 0.087 + 0.043 * (j % 2),
                    0.009,
                    0.043,
                    0.043,
                    BLACK,
                )
            for j in range(20):
                box(
                    (j - 9.5) * 0.078,
                    s * (w + 0.009),
                    0.641 + 0.078 * (j % 2),
                    0.078,
                    0.012,
                    0.078,
                    BLACK,
                )
    elif name == "wagon":
        for s in (-1, 1):
            for x in (-1.68, -0.76, 0.203):
                box(x, s * 0.614, roof + 0.03, 0.113, 0.058, 0.07, TRIM)
            box(-0.74, s * 0.614, roof + 0.071, 2.036, 0.052, 0.042, ALLOY)
    elif name == "compact":
        box(-1.456, 0, roof - 0.031, 0.224, 1.312, 0.048, PAINT)
        box(-1.572, 0, roof - 0.043, 0.013, 0.386, 0.032, RED)
    elif van:
        for i in range(-3, 4):
            box(-0.56, i * 0.212, roof + 0.012, 3.463, 0.067, 0.026, PAINT)
    elif bus:
        for x in (-1.68, 1.48):
            box(x, 0, roof + 0.023, 0.823, 0.861, 0.049, TRIM)
            box(x, 0, roof + 0.064, 0.75, 0.79, 0.043, GREY)
        for s in (-1, 1):
            for x in (-3.31, -0.33, 3.31):
                box(x, s * w, 0.426, 0.105, 0.021, 0.049, AMBER)
    else:
        box(-0.231, 0, roof + 0.004, 0.739, 1.041, 0.012, TRIM)
        box(-0.231, 0, roof + 0.012, 0.699, 1.001, 0.009, GLASS)
    return m


def fleet(g, p):
    """Build one ordinary triangle VAO per body style with street's paint and tag."""
    return {name: _build(name).vao(g, p, name) for name in _PROFILES}
