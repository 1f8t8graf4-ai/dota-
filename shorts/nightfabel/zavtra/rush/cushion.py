"""Rear seat cushions. Units are centimetres."""

from lens import Mesh, A, pose, np, pi


def seat(drive=False):
    m = Mesh()
    for x in [-56, 0, 56]:
        m.loc = pose(x, 0, -23, rx=-0.25)
        # Diamond quilting and welts in an otherwise plain black bench.
        m.box((0, 21, -4), (56, 53, 10), "1b2029", 1, 4.85)
        u, t = np.meshgrid(np.linspace(-1, 1, 217), np.linspace(0, 1, 254))

        def panel(u, t):
            h = 44 * t + 1.5
            z = 2.65 + 1.3 * u * u - 0.73 * np.cos(2 * pi * t)
            for s in (-1, 1):
                a = np.sin(pi * (3 * u + s * h / 7.8))
                z -= 0.68 * np.exp(-12 * a * a) - 0.16 * a * a
            return np.stack((16.5 * u, h, z), -1)

        m.grid(panel(u, t), "483637", 6)
        for side in (-1, 1):
            m.box((side * 21.88, 21, 1), (12, 51, 13.3), "362a2b", 1, 5.94)
            m.pipe([(side * 18, 0, 5.82), (side * 18, 43, 5.82)], 0.091, "d49850", 1)
            m.box((side * 8, 49, 0), (1.2, 9, 1.2), "969794", 5, 0.59)
        m.box((0, 56, 1), (34, 16, 15), "3e2e2f", 1, 6.6)
        m.loc = pose(x, 0, 0)
        m.box((0, -7, 2), (55.8, 11, 54), "392621", 1, 5.4)
        q, t = np.meshgrid(np.linspace(-26, 26, 125), np.linspace(-21, 26, 92))

        def pad(q, t):
            # Weight compresses upholstery under the bag.
            d = np.hypot(np.maximum(abs(q) - 17, 0), np.maximum(abs(t) - 8, 0))
            y = -0.34 + 1.4 * (1 - np.exp(-((d / 6.4) ** 2))) + 0.32 * (q / 22) ** 2
            y -= 0.55 * np.exp(-(((abs(q) - 19.9) / 0.66) ** 2)) + 0.087 * np.cos(
                1.33 * q
            ) * np.exp(-0.002 * q * q)
            y -= 0.073 * np.maximum(0, t - 22) ** 2
            return np.stack((q, y, t), -1)

        m.grid(pad(q, t), "392b2c", 1)
        for side in (-1, 1):
            a = np.linspace(-19, 25, 72)
            for k in (19.15, 20.72):
                m.pipe(pad(a * 0 + k * side, a), 0.076, "574134", 1)
        m.loc = pose(x + 24, 1.85, -3, rx=0.22, rz=-0.14)
        m.box((0, 0, 0), (3.4, 6.4, 5.6), "11151b", 1, 0.8)
        m.box((0, 3.2, 0.35), (2.55, 0.29, 3.12), "97181a", 9, 0.12)
        m.box((0, 3.2, -1.63), (2.6, 0.24, 0.68), "55565b", 5, 0.12)
    m.loc = pose()
    m.plane((0, 45, -60), (260, 0, 0), (0, 100, 0), "ffffff", 10)
    for s in (-1, 1):
        m.box((s * 40, 12, 18), (5, 47, 114), "15161c", 1, 2.4)
        m.box((s * 37.15, 30, 18), (1.22, 5.7, 114), "42241a", 13, 0.58)
        for h in (27, 33):
            m.pipe([(s * 36.64, h, -37), (s * 36.64, h, 77)], 0.18, "bfbdb9", 5)
        m.plane((s * 40, 64, 15), (0, 0, 142), (0, 64, 0), "ffffff", 10)
        m.loc = pose(0, 0, 0, rz=0.14 * s)
        if drive:
            m.box((s * 39, 43, -45), (8, 70, 18), "201d20", 1, 3.2)
            m.loc = pose(s*23, 0, -23, rx=-.25)
            m.box((0,24,8),(3.8,48,.26),"191e29",1,.11)
            for dx in [-1.62,1.62]:
                m.pipe([(dx,1,8.15),(dx,47,8.15)],.047,"514844",1)
            m.box((0,39.2,8.4),(4.5,2,.56),"333742",5,.21)
            m.box((0,37.7,8.42),(2.3,1.5,.3),"687077",5,.115)
        else:
            m.box((s * 33, 43, -23), (4.5, 65, 21), "201d20", 1, 2.1)
        m.loc = pose()
    return m
