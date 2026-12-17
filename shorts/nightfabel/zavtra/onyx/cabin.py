"""Soft holdall photographed from the driver's shoulder. An open mouth and staggered currency bands."""

from sets import *
from coupe import signpow, strap, cabin, bill, SH
import cast


def duffel():
    m = Mesh()
    k = "4a241b"
    trim = "805034"

    def skin(u, t):
        # Draw the fabric up to each zipper tape, leaving the slot actually open.
        y = 10.1 + 10.2 * signpow(np.cos(u), 0.82)
        z = 10.6 * signpow(np.sin(u), 0.69)
        bulge = (1 - 0.31 * t**8) * (
            1 + 0.036 * np.sin(2.4 * u + 16 * t) + 0.028 * np.cos(u * 6.0 - t * 9)
        )
        return np.stack(
            (
                22 * t,
                10.3 + (y - 10.1) * bulge - (1.0 - t * t) * 0.81 + 1.25 * t,
                z * bulge,
            ),
            -1,
        )

    t = np.linspace(-1, 1, 118)
    gap = 0.057 + 0.343 * np.exp(-(((t - 0.04) * 1.42) ** 4))
    u = np.linspace(0.0, 1.0, 100)[:, None]
    a = gap + (2 * pi - 2 * gap) * u
    m.grid(skin(a, t + u * 0), k, 0)
    for s in [-1, 1]:
        p = skin(s * gap, t)
        m.pipe(p, 0.258, trim)
        m.pipe(p + A([0, 0.16, 0.03 * s]), 0.093, "b8996a", 3, 6)
        for j in range(1, len(t), 2):
            m.box(p[j] + A([0, 0.225, 0.054 * s]), (0.13, 0.096, 0.32), "b48b55", 3)
        v = skin(a, a * 0 + s)
        edge = v[:, 0]
        m.pipe(edge, 0.224, trim)
        m.grid(
            np.stack([v[:, 0], np.broadcast_to([s * 22.3, 9.0, 0], v[:, 0].shape)]), k
        )
        for x in [-12, 11]:
            pg = skin(np.linspace(0.64, 2.1, 28) * s, np.full(28, x / 22))
            m.pipe(pg, 0.45, "2b1516")
            for d in [-0.42, 0.42]:
                m.pipe(pg + A([d, 0.26, 0.23 * s]), 0.044, "c6975b")
            ang = np.linspace(0, 2 * pi, 36)
            m.pipe(
                np.stack(
                    (
                        x + 1.05 * np.cos(ang),
                        17.02 + 0.98 * np.sin(ang),
                        s * (7.31 + 0.3 * np.sin(ang)),
                    ),
                    -1,
                ),
                0.177,
                "aa875a",
                3,
                6,
            )
    m.plane((3.0, 18.51, 0), (15.88, -1.23, 0.25), (0.4, 0, 6.1), "ffffff", 2)
    for i in range(6):
        m.plane(
            (3.0, 18.45 - i * 0.075, 0.11 * i),
            (15.88, -1.23, 0.25),
            (0.4, 0, 6.1),
            "d5d6b7",
        )
    m.pipe(
        [
            (-12, 17, -7.41),
            (-10, 19, -9.6),
            (-7, 20.2, -10.65),
            (-3, 20.9, -10.61),
            (3, 21.2, -10.38),
            (7, 20.67, -10.12),
            (11, 18, -7.31),
        ],
        0.68,
        "3a1a14",
    )
    return m


def pile():
    m = Mesh()
    for x, z, h, r in [
        (-10.45, 0.4, 17.87, 0.03),
        (5.4, 3.54, 16.56, 0.082),
        (1.0, -3.85, 16.54, 0.034),
    ]:
        m.loc = pose(x, h, z, ry=r)
        m.box((0, -0.8, 0), (14.6, 1.58, 5.6), "bfb490", 0, 0.085)
        m.plane((0, 0.02, 0), (14.6, 0, 0), (0, 0, 5.6), "eeeeee", 2)
        m.box((-0.25, -0.68, 0), (1.99, 1.45, 5.73), "cec89a", 0, 0.033)
    return m


def bag():
    g = Stage(
        SH.replace("(.53+.48*brightness+.09*time)", "(.74+.31*brightness+.04*time)")
        .replace("22.-time*14.", "21.-time*14.")
        .replace("c*=.63+.37", "c*=.5+.34")
    )
    g.store("lounge", cabin())
    g.tex(0, cast.lights(0))
    g.store("leather", duffel())
    g.tex(1, bill())
    g.store("strap", strap())
    g.store("stack", pile())
    path = track(
        (0, -44, 45, 68, -7, 14, 0, 57, -8),
        (20, -29, 49, 47, -2, 12, 0, 61, -5),
        (52, -4, 42, 19, 2, 16, 0, 55, 4),
        (73, 4, 39, 11, 3, 17, 0, 56, 6),
        (87, 11, 41, 12, 3, 16, 0, 56, 8),
    )

    def render(f):
        g.look(f / 30, path(f), 1)
        g.draw("lounge", tex=0)
        q = S(f, 67, 86)
        M = pose(-q * 1.25, 0.25, 0, ry=0.11 - 0.16 * q)
        g.draw("stack", M, 1)
        g.draw("leather", M, 1)
        g.draw("strap", M @ pose(-q * 0.72, -q * 0.49, 0.0, rz=0.092 * q))
        return g.finish(0.46)

    output("bag", 88, render)


if __name__ == "__main__":
    bag()
