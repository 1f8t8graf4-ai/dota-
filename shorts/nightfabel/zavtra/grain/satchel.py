"""An unlined cut edge is dark, a rubbed fold is lighter. Dimensions in cm."""

import numpy as np
from scipy.interpolate import CubicSpline
from lens import Mesh, A

sin, cos, pi = np.sin, np.cos, np.pi
Y = A([0, 1, 0])


def rgb(code):
    return A(list(bytes.fromhex(code))) / 255.0


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1.0e-9)


def bell(x):
    return np.exp(-x * x)


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def length(p):
    return np.r_[0.0, np.linalg.norm(np.diff(p, axis=0), axis=-1).cumsum()]


def sample(p, d):
    return np.stack([np.interp(d, length(p), c) for c in p.T], -1)


def build(variant=0):
    """0 tobacco, 1 dark Havana with raised kick panel, 2 saddle with wide gussets."""
    m = Mesh()
    variant %= 3
    hide, trim, buff, thread, cloth = map(
        rgb,
        [
            ("713c25", "54291a", "955534", "b78756", "332729"),
            ("593020", "39201a", "80482c", "99724f", "252429"),
            ("85492a", "68321c", "a96338", "cb9966", "383023"),
        ][variant],
    )
    edge = trim * 0.62
    brass, gold = rgb("b08143"), rgb("dbad67")

    def surface(p, c, k=0, normals=None):
        # Like Mesh.grid, with interpolated wear at each vertex.
        h, w = p.shape[:2]
        if normals is None:
            v, u = np.gradient(p, axis=(0, 1))
            normals = unit(np.cross(u, v))
        j = np.arange(h * w).reshape(h, w)[:-1, :-1].ravel()
        ids = (j[:, None] + [0, 1, w, w, 1, w + 1]).ravel()
        uv = np.stack(np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)), -1)

        def take(a):
            return a.reshape(-1, a.shape[-1])[ids]

        m.add(take(p), take(normals), take(uv), take(np.broadcast_to(c, p.shape)), k)

    def stitch(path, col=thread, pitch=0.39, r=0.031):
        # Short waxed stitches, slightly buried at either end.
        l = length(path)[-1]
        d = np.linspace(0.5 * pitch, l - 0.5 * pitch, max(2, round(l / pitch)))
        p = sample(path, d[:, None] + pitch * np.array([-0.37, 0.37]))
        a = unit(p[:, 1] - p[:, 0])
        b = unit(np.cross(a, np.eye(3)[np.argmin(abs(a), axis=1)]))
        t = np.arange(5)[:, None] * pi * 0.5
        n = b[:, None] * cos(t) + np.cross(a, b)[:, None] * sin(t)
        q = p[:, :, None, :] + r * n[:, None]
        ids = np.array([0, 1, 5, 5, 1, 6]) + np.arange(4)[:, None]
        pos = q.reshape(-1, 10, 3)[:, ids].reshape(-1, 3)
        nn = np.tile(n, (1, 2, 1))[:, ids].reshape(-1, 3)
        m.add(pos, nn, [0, 0], col, 9)

    # Arc-length parameter around one half of a soft superellipse.
    u = np.linspace(0, pi / 2, 1201)
    base = np.stack([23.3 * sin(u), 13.45 * np.maximum(0, 1 - sin(u) ** 5.6) ** (1 / 5.6)], -1)
    base[-1] = (23.3, 0)
    arc = length(base)
    arc *= 32 / arc[-1]

    def wall(d, t, side, offset=0):
        d, t = np.broadcast_arrays(d, t)
        x = np.sign(d) * np.interp(abs(d), arc, base[:, 0])
        z = side * np.interp(abs(d), arc, base[:, 1])
        a = (x / 23.3) ** 2
        f = smooth((z + 10) / 20)
        v = x * 0.29 + z * 0.16 + variant * 0.71
        top = (
            18.35
            + 2.45 * a
            - f * (6.55 * (1 - a) ** 1.35)
            + 0.42 * sin(v)
            + 0.23 * sin(0.61 * x - 0.13 * z)
            + 0.27 * sin(z * 0.58 + x * 0.07)
        )
        y = top * t + 0.34 * sin(v + t * 5) * sin(t * pi)
        # Compressed corners, tension radiating from handle roots and long
        # biased cross-folds. The welt at the mouth stiffens the last cm.
        l = abs(x + 0.45) - 11.4
        pin = l + 0.31 * (y - 9) + 0.51 * sin(0.5 * y + v)
        folds = (
            0.62 * bell((pin - 1.6) / 1.44)
            - 0.73 * bell(pin / 0.91)
            - 0.37 * bell((pin + 3.6) / 1.36)
        ) * bell((y - 9) / 6.7)
        bias = y - 4.1 - 0.14 * x - 1.15 * sin(0.2 * x + 0.2 * z)
        folds += (
            0.82 * bell(bias / 1.76)
            - 0.54 * bell((bias - 1.8) / 0.74)
            + 0.39 * sin(0.55 * y - 0.13 * x + v) * sin(0.32 * x + 0.34 * y)
        )
        folds += (
            1.14 * bell((l - 6.4 + 0.22 * y) / 1.58)
            - 0.94 * bell((l - 8 + 0.22 * y) / 0.95)
            + 0.28 * sin(1.33 * x + 0.89 * y)
        ) * bell((y - 4) / 4)
        folds *= 1 - 0.67 * bell(((abs(x) - 11.2 - variant * 0.44) / 2.05) ** 2)
        folds *= (0.24 + 0.76 * sin(pi * t) ** 0.65) * smooth(t * 7)
        outward = unit(np.stack([(x / 23.3) ** 5, 0 * t, (z / 13.45) ** 5], -1))
        toe = 0.89 * bell(y / 1.32)
        tuck = smooth((abs(x) - 16) / 7.3)
        X = x * (1 - 0.055 * t**2) + 0.55 * sin(t * 4 + z * 0.22) * t
        X += (
            np.sign(x)
            * tuck
            * (
                0.61 * sin(0.69 * z + 0.33 * y)
                - (1.2 + 1.3 * t) * bell((z + 0.96 * sin(0.39 * y + x)) / 2.54)
                + 0.98 * t**5
            )
        )
        Z = z * (1 - 0.133 * t**2 * tuck) + 0.47 * t * sin(v + 0.23 * y)
        Z += side * (1 - tuck) * t**3 * (0.68 * sin(0.24 * x + side * 2) + 0.6 * f)
        p = np.stack([X, y, Z], -1)
        p += outward * (folds - toe + offset)[..., None]
        return p, outward

    def mouth(d, side, h=0, w=0):
        p, n = wall(d, 1.0, side)
        return p + Y * np.asarray(h)[..., None] + n * np.asarray(w)[..., None]

    def pipe(path, r, c, k=0, count=7):
        m.pipe(path, r, c, k, count)
        # Mesh.pipe supplies outward normals but clockwise triangles.
        m.items[-1] = m.items[-1].reshape(-1, 3, 12)[:, ::-1].reshape(-1, 12)

    def teeth(path, out):
        # Stamped brass teeth with bevels on both jaws.
        l = length(path)
        d = np.arange(0.52, l[-1] - 0.46, 0.36)
        p = sample(path, d)
        a = unit(sample(path, d + 0.08) - sample(path, d - 0.08))
        out = np.stack([np.interp(d, l, c) for c in out.T], -1)
        b = unit(np.cross(out, a))
        b *= np.sign(b[:, 1:2])
        c = np.cross(b, a)
        s = A(
            [
                [-1, -0.66],
                [-0.65, -1],
                [0.65, -1],
                [1, -0.66],
                [1, 0.66],
                [0.65, 1],
                [-0.65, 1],
                [-1, 0.66],
                [-1, -0.66],
            ]
        )
        ring = a[:, None] * s[:, 0, None] * 0.118 + c[:, None] * s[:, 1, None] * 0.17
        levels = A([[-0.17, 0.82], [-0.06, 1], [0.1, 0.94], [0.148, 0.67], [0.151, 0.04]])
        q = (
            p[:, None, None]
            + b[:, None, None] * levels[:, 0, None, None]
            + ring[:, None] * levels[:, 1, None, None]
        )
        # Independent rows of teeth, without bridging the gaps.
        j = np.arange(45).reshape(5, 9)[:-1, :-1].ravel()
        ids = (j[:, None] + [0, 1, 9, 9, 1, 10]).ravel()
        tri = q.reshape(-1, 45, 3)[:, ids].reshape(-1, 3, 3)
        n = unit(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]))
        m.add(tri.reshape(-1, 3), np.repeat(n, 3, axis=0), [0, 0], brass, 5)

    def panel(side):
        d = np.linspace(-32, 32, 193)[::side]
        t = np.linspace(0, 1, 44)[:, None]
        p, n = wall(d, t, side)
        x, y, z = p.transpose(2, 0, 1)
        gusset = [20.4, 21.6, 18.3][variant] + 1.5 * t - 1.8 * sin(t * pi)
        mottling = (
            0.045 * sin(0.75 * x + 0.3 * y) * sin(y * 0.88)
            + 0.027 * sin(1.7 * x - 0.6 * y)
            + 0.021 * cos(2.4 * y + 0.7 * x)
            + 0.023 * sin(4 * y + 2.6 * x)
        )
        high = 0.3 * smooth((abs(d) - gusset) * 3)
        tone = hide * (1 - high[..., None]) + trim * high[..., None]
        wear = 1 + mottling + 0.12 * bell((y - 1.6) / 1.8) + 0.06 * sin(0.69 * x + 0.81 * y)
        surface(p, tone * wear[..., None])
        # Diamond twill in the lining, muted at the bottom of the well.
        e = np.linspace(-32, 32, 257)[::-side]
        r = np.linspace(0.009, 1, 65)[:, None]
        liner, normal = wall(e, r, side, -0.34)
        weave = cos(e * pi * 0.75 + 15 * r * pi) + cos(e * pi * 0.75 - 15 * r * pi)
        tone = (
            cloth
            * (0.78 + 0.17 * r + 0.135 * weave - 0.075 * weave**2 + 0.045 * cos(e * 2 * pi))[
                ..., None
            ]
        )
        surface(liner, tone, 11)
        # Bottom seam and the wrapped, darker toe.
        h = [1.65, 3.55, 2.1][variant] + 0.33 * cos(0.31 * d) + 0.38 * sin(d * 0.16)
        stop = h / p[-1, :, 1]
        q, _ = wall(d, stop * np.linspace(0, 1, 9)[:, None], side, 0.073)
        surface(q, trim)
        pipe(q[-1], 0.104, edge)
        stitch(wall(d, stop - 0.023, side, 0.115)[0])
        for sign in (-1, 1):
            line = sign * gusset[:, 0]
            seam = wall(line, t[:, 0], side, 0.058)[0][1:]
            pipe(seam, 0.146, trim)
            stitch(wall(line - sign * 0.37, t[:, 0], side, 0.067)[0])
        # Folded facing, hand rubbed bead and exposed dark cotton zipper tape.
        for profile, col, k in [
            (
                [
                    (-1.29, 0.032),
                    (-1.22, 0.13),
                    (-0.39, 0.14),
                    (-0.18, 0.19),
                    (0.02, 0.144),
                    (0.11, 0.04),
                    (0.11, -0.34),
                    (-0.06, -0.44),
                    (-1.33, -0.41),
                ],
                trim,
                0,
            ),
            (
                [
                    (0.04, -0.11),
                    (0.34, -0.21),
                    (0.68, -0.46),
                    (0.66, -0.63),
                    (0.29, -0.39),
                    (0.03, -0.31),
                ],
                edge,
                11,
            ),
        ]:
            h, w = A(profile).T
            surface(mouth(d, side, h[:, None], w[:, None]), col, k)
        pipe(mouth(d, side, -1.23, 0.1), 0.072, edge)
        pipe(mouth(d, side, -0.18, 0.165), 0.083, buff)
        pipe(mouth(d, side, 0.55, -0.49), 0.092, edge, 11)
        stitch(mouth(d, side, -0.85, 0.158))
        stitch(mouth(d, side, -0.51, -0.45), thread * 0.76)
        teeth(mouth(d, side, 0.695, -0.55), n[-1])
        return p[0], liner[0]

    front, back = panel(1), panel(-1)
    for i, colour in enumerate((trim, cloth)):
        path = np.concatenate((front[i][:-1], back[i][:-1]))
        tri = np.stack(
            (path, np.roll(path, -1, axis=0), np.broadcast_to([0, 0.17 * i, 0], path.shape)), 1
        )
        tri = tri[:, ::-1]
        m.add(tri.reshape(-1, 3), (2 * i - 1) * Y, [0, 0], colour, 11 if i else 0)

    def ribbon(curve, width, axis, normal, colour, thick=0.21, patch=None):
        # Convex crown over a flatter backing, burnished edges and saddle stitch.
        def rail(u, h):
            if patch is not None:
                return patch(u) + normal * h
            return curve + normal * h + axis * (u * np.asarray(width)[..., None])

        profile = [
            (-1, -0.38),
            (-1, 0),
            (-0.91, 0.56),
            (-0.68, 0.64),
            (0, 1),
            (0.68, 0.64),
            (0.91, 0.56),
            (1, 0),
            (1, -0.38),
            (0.91, -0.6),
            (-0.91, -0.6),
            (-1, -0.38),
        ]
        q = np.stack([rail(u, h * thick) for u, h in profile])
        colours = np.stack(
            [edge, trim, buff, colour, colour, colour, buff, trim, edge, edge, trim, edge]
        )
        if (
            np.dot(
                np.cross(curve[1] - curve[0], q[4, 0] - q[1, 0]),
                np.broadcast_to(normal, curve.shape)[0],
            )
            < 0
        ):
            q, colours = q[::-1], colours[::-1]
        surface(q, colours[:, None])
        for end in (0, -1):
            ring = q[:, end] if end == 0 else q[::-1, end]
            fan = np.stack([ring[:-1], ring[1:], np.broadcast_to(curve[end], ring[:-1].shape)], 1)
            nn = unit(np.cross(fan[:, 1] - fan[:, 0], fan[:, 2] - fan[:, 0]))
            m.add(fan.reshape(-1, 3), np.repeat(nn, 3, axis=0), [0, 0], trim, 0)
        for i in (-1, 1):
            stitch(rail(0.73 * i, 0.665 * thick), thread * 0.91, 0.38, 0.027)
            pipe(rail(0.96 * i, 0.31 * thick), 0.043, trim, 0, 5)

    def loop(center, ex, ey, w, h, r, wire, col=brass):
        a = np.linspace(0, 2 * pi, 41)

        def corner(f, extent):
            return f * r + np.sign(np.round(f, 6)) * (extent - r)

        pipe(
            center + corner(cos(a), w)[:, None] * ex + corner(sin(a), h)[:, None] * ey,
            wire,
            col,
            5,
            10,
        )

    def stud(center, ex, ey, n):
        a = np.linspace(0, 2 * pi, 17)[:, None]
        rim = cos(a) * ex + sin(a) * ey
        profile = A([[0.26, 0], [0.26, 0.072], [0.20, 0.138], [0.08, 0.168], [0.008, 0.17]])
        surface(
            center + rim * profile[:, 0, None, None] + n * profile[:, 1, None, None], brass, 5
        )

    for side in (1, -1):
        anchors = []
        for sign in (-1, 1):
            d = sign * (11.2 + variant * 0.44)
            top = mouth(d, side)[1]
            y0 = top - (2.53 if side == 1 else 3.0)
            t = np.linspace((y0 - 6.85) / top, y0 / top, 41)
            path, n = wall(d, t, side, 0.135)
            lift = np.zeros_like(path)
            lift[-10:] = n[-10:] * np.linspace(0, 0.64, 10)[:, None] ** 1.4
            path += lift
            axis = A([side, 0, 0])
            center = path[-1] + Y * 0.88
            anchors.append(center)
            loop(center, axis, Y, 1.34, 0.97, 0.66, 0.17)
            width = 1.06 + 0.29 * bell((t * top - y0 + 5.25) / 1.53)
            width[:6] *= [0.32, 0.58, 0.76, 0.88, 0.95, 1]

            def patch(u):
                return wall(d + side * u * width, t, side, 0.135)[0] + lift

            ribbon(path, width, axis, n, trim, patch=patch)
            for j in (7, 31):
                stud(path[j] + n[j] * 0.17, axis, Y, n[j])
        # The two handles flop independently over the outside. Padded
        # handgrip untwists as it settles along the bottom of the bag.
        left, right = anchors
        low = 2.03 if side > 0 else 4.3
        knots = [
            left + Y * 0.77,
            left + Y * 0.3 + A([-0.24, 0, side * 1.12]),
            left + A([-0.88, -2.25, side * 1.79]),
            [-10.7, low + 1.41, side * 15.78],
            [-6.3, low + 0.02, side * 15.65],
            [1.1, low + 0.28, side * 15.16],
            [7.2, low + 1.4, side * 15.45],
            right + A([-1.29, -3.18, side * 1.99]),
            right + Y * 0.27 + A([-0.37, 0, side * 1.22]),
            right + Y * 0.77,
        ]
        knots = A(knots)
        if side < 0:
            knots[3:7, 0] += 2.1
            knots[3:7, 1] += [1.4, 0.69, -0.74, -0.84]
        l = length(knots)
        s = np.linspace(0, l[-1], 139)
        curve = CubicSpline(l, knots)(s)
        tangent = unit(np.gradient(curve, axis=0))
        roll = 0.41 * sin(0.26 * s + 0.4) * sin(pi * s / l[-1])
        flare = 1 - smooth(np.minimum(s, l[-1] - s) / 3.2)
        guide = Y * flare[:, None] + A([0, 0, side]) * (1 - flare[:, None])
        axis = unit(np.cross(tangent, guide))
        normal = np.cross(axis, tangent)
        axis = axis * cos(roll[:, None]) + normal * sin(roll[:, None])
        normal = np.cross(axis, tangent)
        grip = smooth((s - 8) / 5) * smooth((l[-1] - s - 8) / 5)
        ribbon(curve, 0.99 - 0.17 * grip, axis, normal, hide, (0.29 + 0.235 * grip)[:, None])

    # Slider straddles the meeting of the two tapes at the left gusset.
    end = mouth(-32, 1, 0.77, -0.54)
    X, Z = A([1, 0, 0]), A([0, 0, 1])
    for h in (-0.175, 0.15):
        m.box(end + Y * h, [1.78, 0.24, 1.29], brass, 5, 0.115)
    m.box(end + X * 0.43, [0.64, 0.52, 0.65], gold, 5, 0.14)
    m.box(end + Y * 0.42, [1.09, 0.36, 0.33], gold, 5, 0.14)
    # Pierced oblong pull hangs out over the gusset on a small bail.
    loop(end + Y * 0.47 - X * 0.59, X, Z, 0.49, 0.42, 0.32, 0.115, gold)
    pivot = end + Y * 0.46 - X * 1.04
    fall = unit(A([-0.69, -0.74, 0.35]))
    wide = unit(np.cross(fall, Y))
    loop(pivot + fall * 1.38, wide, fall, 0.5, 1.38, 0.35, 0.135)
    pipe([pivot + fall * 1.86 + wide * i for i in (-0.51, 0.51)], 0.161, gold, 5)
    tab = A(
        [
            pivot + fall * 2.7,
            pivot + fall * 3.1,
            pivot + fall * 3.8,
            [-25.52, 16.3, 2.4],
            [-25.05, 14.1, 3.54],
            [-24.87, 12.1, 3.65],
        ]
    )
    l = length(tab)
    q = CubicSpline(l, tab)(np.linspace(0, l[-1], 31))
    tangent = unit(np.gradient(q, axis=0))
    n = unit(np.cross(wide, tangent))
    ribbon(q, np.linspace(0.38, 0.72, len(q)), np.cross(tangent, n), n, trim, 0.145)
    stud(q[9] + 0.115 * n[9], wide, tangent[9], n[9])
    stop = mouth(32, 1, 0.68, -0.54)
    m.box(stop, [0.71, 0.42, 0.92], brass, 5, 0.14)
    return m
