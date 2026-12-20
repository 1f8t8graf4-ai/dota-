from design import *


@memo(None)
def cabin():
    m = Model()
    m.box((0.13, -0.04, 0), (1, 0.06, 0.86), "131827")
    m.box((0.13, 0.37, -0.29), (1, 0.82, 0.04), "242f46")
    m.box((0.424, 0.42, 0), (0.04, 1, 0.75), "212a3b")
    m.box((0.436, 0.584, 0), (0.28, 0.28, 0.78), "111726", 0.035)
    m.box((0.297, 0.498, 0.0), (0.014, 0.02, 0.72), "543330", 0.005, m=0.72)
    m.box((0.30, 0.454, 0), (0.003, 0.004, 0.62), "ec6537", m=6)
    m.box((0.30, 0.442, 0), (0.012, 0.008, 0.56), "aee4ff", m=6)
    for k in range(31):
        m.box((-0.14 + 0.017 * k, -0.007, 0), (0.01, 0.01, 0.59), "273242", 0.003)
    for k in range(14):
        m.box((0.391, 0.02 * k, 0), (0.014, 0.014, 0.65), "263046", 0.004)
    m.tube((0.347, 0.346, -0.155), (0.218, 0.131, -0.155), 0.016, "151c28")
    m.box((0.211, 0.136, -0.155), (0.1, 0.022, 0.159), "70818d", 0.01, R=rz(0.91))
    for k in range(-2, 3):
        m.box(
            (0.194 + k * 0.011, 0.142 + k * 0.014, -0.155),
            (0.013, 0.015, 0.154),
            "202536",
            0.004,
            R=rz(0.91),
        )
    return m


@memo(None)
def oxford():
    m = Model()
    from scipy.interpolate import PchipInterpolator

    knots = [
        -0.026,
        -0.019,
        0.016,
        0.063,
        0.099,
        0.149,
        0.213,
        0.26,
        0.291,
        0.312,
        0.317,
    ]
    q = np.linspace(-0.026, 0.317, 54)
    X, T = np.meshgrid(q, np.linspace(0, 2 * pi, 41))

    def curve(h):
        return PchipInterpolator(knots, h)(X) / 1000

    width = curve([1, 35, 48, 48, 43, 48, 55, 50, 43, 26, 1])
    top = curve([44, 100, 123, 136, 135, 102, 77, 72, 68, 58, 41])

    def form(x, y, z, c, mix):
        pos = np.stack([x, y, z], 2)
        m.add(
            pos,
            unit(np.cross(np.gradient(pos, axis=1), np.gradient(pos, axis=0))),
            c,
            mix,
        )

    def sq(x):
        return np.sign(x) * np.abs(x) ** 0.61

    heel = curve([20, 20, 20, 20, 32, 28, 21, 21, 24, 31, 37])
    form(
        X,
        (top + heel) / 2 + (top - heel) / 2 * sq(np.sin(T)),
        width * sq(np.cos(T)),
        "20202c",
        0.68,
    )
    form(
        X,
        heel - 0.006 + 0.006 * sq(np.sin(T)),
        (width + 0.0018) * sq(np.cos(T)),
        "151320",
        0.32,
    )
    form(
        X,
        heel + 0.002 + 0.002 * np.sin(T),
        (width + 0.002) * sq(np.cos(T)),
        "26212b",
        0.34,
    )
    m.box((0.013, 0.009, 0), (0.066, 0.022, 0.078), "110e17", 0.008)
    for k in range(5):
        x = 0.106 + k * 0.011
        y = 0.135 - 0.008 * k
        for sign in (-1, 1):
            m.tube(
                (x, y - 0.006, -0.027),
                (x + 0.005 * sign, y - 0.005, 0.027),
                0.0025,
                "11101c",
            )
            m.ball((x, y - 0.005, sign * 0.027), (0.003, 0.003, 0.003), "68697a", 0.67)
    for k in range(17):
        t = k * 0.005
        m.ball(
            (0.204, 0.029 + t * 0.48, 0.055 - 0.013 * (t / 0.08) ** 3),
            (0.0007, 0.001, 0.001),
            "a88066",
        )
    return m


@memo(None)
def leg():
    m = Model()
    # Pleated wool, wide hem over the shoe throat.
    d, t = np.meshgrid(np.linspace(-0.036, 0.49, 78), np.linspace(0, 2 * np.pi, 57))
    rr = (
        0.069
        + 0.054 * d
        + 0.003 * np.sin(7 * t + 3 * d)
        + 0.008 * np.sin(82 * d + 3 * np.cos(t)) * np.exp(-(((d - 0.052) / 0.079) ** 2))
    )
    s = d + 0.011 * np.sin(t + 1) * np.exp(-12 * (d + 0.036))
    v = rr * np.cos(t)
    p = np.stack([-0.77 * s + 0.638 * v, 0.638 * s + 0.77 * v, rr * np.sin(t)], axis=-1)
    m.add(
        p,
        unit(np.cross(np.gradient(p, axis=0), np.gradient(p, axis=1))),
        "233046",
        0.14,
    )
    m.ball((0, 0, 0), (0.057, 0.061, 0.061), "161928")
    m.tube((0, 0, 0), (-0.32, 0.22, 0.036), 0.044, "141822", end=0.068)
    m.tube((-0.064, 0.024, 0), (-0.41, 0.295, 0.015), 0.061, "1c2639", end=0.091, N=40)
    m.tube((-0.052, 0.017, 0), (-0.064, 0.026, 0), 0.061, "1c2639", end=0.062, N=48)
    for k in range(3):
        m.tube(
            (-0.062 - 0.002 * k, 0.024 - 0.004 * k, 0.058),
            (-0.36, 0.25 - 0.02 * k, 0.089),
            0.0007,
            "475267",
        )
    return m


def throttle(i, drive=False):
    k = E(i, 188, 200)
    a = 0.902 - 0.489 * k
    u = E(i, 173, 201)
    begin(
        [0.186 + 0.076 * u, 0.34 - 0.063 * u, 0.702 - 0.063 * u],
        [0.111 + 0.025 * k if drive else 0.092, 0.175 - 0.056 * u, 0],
        (48 - k if drive else 52),
        roll=-0.08 + 0.14 * u,
    )
    draw(cabin())
    panel = Model()
    panel.box((0.13, 0.53, -0.42), (3, 2, 0.07), "191d26")
    if not drive:
        panel.ball((0.018, 0.001, 0), (0.071, 0.001, 0.038), "111326")
    draw(panel)
    # Roll the rounded back edge of the heel along the ribs, keeping contact.
    clearance = 0.012 * sin(a) - 0.006 * cos(a) + 0.008 - 0.002 if drive else 0.034
    hinge = np.array([0, clearance, 0])
    pad = Model()
    if drive:
        pad.box((0, -0.006, 0), (0.178, 0.012, 0.082), "565860", 0.005, m=0.36)
        for edge in (-1, 1):
            pad.tube(
                (-0.081, 0.004, edge * 0.037),
                (0.081, 0.004, edge * 0.037),
                0.0014,
                "bdaba0",
            )
    pad.box((0, 0, 0), (0.173, 0.011, 0.078), "282733", 0.005)
    for rib in range(6):
        pad.box(
            (-0.073 + 0.029 * rib, 0.007, 0), (0.008, 0.003, 0.072), "555964", 0.001
        )
    base = hinge + rz(a) @ [0.211, -0.0005, 0]
    arm = Model()
    arm.tube((0.324, 0.404, -0.054), base + [0, -0.015, 0], 0.011, "4b4d57")
    draw(arm)
    draw(pad, base, rz(a))
    draw(oxford(), hinge, rz(a))
    draw(leg(), hinge + rz(a) @ [0.037, 0.088, 0], rz(0.14 - 0.16 * k))
    im = finish(6)
    bg(cv2.convertScaleAbs(im, alpha=1.62 if drive else 1.38, beta=1))
    if drive:
        glow(300 + 245 * k, 360 - 123 * k, 243, "ff9953", 0.16)
    if not drive:
        glow(455, 194, 249, "ff692e", 0.24 + 0.19 * k)
    glow(155, 552, 310, "458afa", 0.135)
