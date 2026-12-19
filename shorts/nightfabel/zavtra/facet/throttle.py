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

    knots = [-0.026, -0.019, 0.016, 0.063, 0.099, 0.149, 0.213, 0.26, 0.291, 0.312, 0.317]
    q = np.linspace(-0.026, 0.317, 54)
    X, T = np.meshgrid(q, np.linspace(0, 2 * pi, 41))

    def curve(h):
        return PchipInterpolator(knots, h)(X) / 1000

    width = curve([1, 35, 48, 48, 43, 48, 55, 50, 43, 26, 1])
    top = curve([44, 100, 123, 136, 135, 102, 77, 72, 68, 58, 41])

    def form(x, y, z, c, mix):
        pos = np.stack([x, y, z], 2)
        m.add(pos, unit(np.cross(np.gradient(pos, axis=1), np.gradient(pos, axis=0))), c, mix)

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
        X, heel - 0.006 + 0.006 * sq(np.sin(T)), (width + 0.0018) * sq(np.cos(T)), "151320", 0.32
    )
    form(X, heel + 0.002 + 0.002 * np.sin(T), (width + 0.002) * sq(np.cos(T)), "684033", 0.34)
    m.box((0.013, 0.009, 0), (0.066, 0.022, 0.078), "110e17", 0.008)
    for k in range(5):
        x = 0.106 + k * 0.011
        y = 0.135 - 0.008 * k
        for sign in (-1, 1):
            m.tube((x, y - 0.006, -0.027), (x + 0.005 * sign, y - 0.005, 0.027), 0.0025, "11101c")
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
    m.tube((0, 0, 0), (-0.32, 0.22, 0.036), 0.044, "141822", end=0.068)
    m.tube((-0.064, 0.024, 0), (-0.41, 0.295, 0.015), 0.061, "1c2639", end=0.091, N=40)
    m.tube((-0.052, 0.017, 0), (-0.064, 0.026, 0), 0.061, "36435a", end=0.062, N=48)
    for k in range(3):
        m.tube(
            (-0.062 - 0.002 * k, 0.024 - 0.004 * k, 0.058),
            (-0.36, 0.25 - 0.02 * k, 0.089),
            0.0007,
            "475267",
        )
    return m


def throttle(i):
    k = E(i, 188, 200)
    a = 0.902 - 0.489 * k
    u = E(i, 173, 201)
    begin(
        [0.362 + 0.076 * u, 0.46 - 0.113 * u, 0.713 - 0.063 * u],
        [0.092, 0.175 - 0.056 * u, 0],
        52,
        roll=-0.08 + 0.14 * u,
    )
    draw(cabin())
    hinge = np.array([0, 0.034, 0])
    pad = Model()
    pad.box((0, 0, 0), (0.173, 0.011, 0.078), "282733", 0.005)
    for k in range(6):
        pad.box((-0.073 + 0.029 * k, 0.007, 0), (0.008, 0.003, 0.072), "555964", 0.001)
    base = hinge + rz(a) @ [0.211, -0.0005, 0]
    arm = Model()
    arm.tube((0.324, 0.404, -0.054), base + [0, -0.015, 0], 0.011, "4b4d57")
    draw(arm)
    draw(pad, base, rz(a))
    draw(oxford(), hinge, rz(a))
    draw(leg(), hinge + rz(a) @ [0.037, 0.088, 0], rz(0.14 - 0.16 * k))
    im = finish(6)
    bg(cv2.convertScaleAbs(im, alpha=1.38, beta=1))
    glow(455, 194, 249, "ff692e", 0.24 + 0.19 * k)
    glow(155, 552, 310, "458afa", 0.135)


@memo(None)
def sedan():
    return get("noir/Noir-360.mp4", 41)


def wheel(i):
    f = i - 202
    im = sedan().copy()
    center = (328, 448)
    r = cv2.getRotationMatrix2D(center, -((f + 1) ** 1.51) * 9, 1.0)
    img = cv2.warpAffine(im, r, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC)
    m = np.zeros(im.shape[:2], "uint8")
    cv2.circle(m, center, 70, 255, -1)
    cv2.copyTo(img, m, im)
    z = 5.62 - f * 0.115
    bg(
        cv2.warpAffine(
            im,
            np.float32([[z, 0, 540 - 328 * z + 11 * f], [0, z, 985 - 448 * z]]),
            (W, H),
            flags=cv2.INTER_CUBIC,
        )
    )
    el(264, 681, 261, 23, "95050a15")
    for j in range(21):
        t = (j * 0.618 + i * 0.073) % 1
        x = 285 - 406 * t + 7 * f + 22 * cos(j * 57)
        y = 672 - t * (1 - t) * (72 + 105 * sin(j) ** 2)
        ln(tint(ice, 0.35 * (1 - t)), 1.12, (x, y), (x + 9, y + 3 * (1 - 2 * t)))
