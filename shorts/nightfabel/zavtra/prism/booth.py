from design import *
from cast import player


@memo(None)
def lounge():
    m = Model()
    # Polished, fluted wall with circular light reflected in the metal.
    x, y = np.meshgrid(np.linspace(-2, 2, 641), np.linspace(-1.22, 1.22, 411))
    r = np.hypot(x, y)
    a = np.arctan2(y, x)
    v = (np.abs(np.sin(a * 7)) ** 0.35) * (0.89 + 0.11 * np.sin(r * 32))
    light = np.clip(
        0.37
        + 0.29 * np.sin(14 * a + r * 3)
        + 0.21 * np.cos(38 * r + 4 * v)
        + 0.19 * np.sin(28 * a + 5 * v)
        + 0.39 * np.exp(-(((r - 0.4) / 0.073) ** 2)),
        0,
        1.3,
    )
    s = np.stack((36 + 120 * light**2.52, 79 + 145 * light**1.57, 97 + 134 * light**1.36), 2)
    s *= 0.73 + 0.27 * v[:, :, None]
    foil = texture(Image.fromarray(np.uint8(s.clip(0, 255))))
    m.panel((-0.755, 1.52, -1.23), 4, 2.44, foil, m=5.1)
    for n in range(14):
        a = n * pi / 7
        m.tube(
            (-0.755, 1.52, -1.196),
            (-0.36 + 1.5 * cos(a), 1.53 + 1.5 * sin(a), -1.196),
            0.004,
            "acced1",
            0.84,
            N=8,
        )
    for rad, k, l in [
        (0.526, "699899", 0.8),
        (0.507, "d4eff5", 5.38),
        (0.482, "135d6c", 0),
        (0.441, "8baca9", 1),
        (0.41, "1b4450", 0),
        (0.31, "436875", 1),
        (0.286, "cef3f2", 5.38),
    ]:
        m.tube((-0.755, 1.52, -1.19), (-0.755, 1.52, -1.19 + 0.23 - 0.38 * rad), rad, k, l, N=96)
    for x in [-1.77, 1.05]:
        for j in range(4):
            m.box((x + 0.05 * j, 1.31, -0.86), (0.021, 3, 0.18), "97f5ff", m=6)
    for j in range(20):
        x = j * 0.139 - 1.34
        m.box((x, 0.71, -0.25), (0.138, 0.703, 0.20), "497981", 0.045)
        m.box((x, 0.839, -0.168), (0.135, 0.47, 0.088), "78a1a1", 0.036)
    m.box((0, 1.093, -0.237), (2.86, 0.031, 0.18), "b5e3db", 0.014, m=0.7)
    m.box((0, 0.384, -0.04), (3, 0.183, 0.66), "32525b", 0.06)
    m.box((0, 0.7, 0.692), (2.65, 0.085, 0.976), "173749", 0.042, m=0.78)
    m.box((0, 0.675, 0.69), (2.67, 0.008, 0.98), "d5b585", 0.003, m=1)
    for j in range(5):
        m.box((0, 0.746, 0.28 + j * 0.083), (2.5, 0.001, 0.002), "389197")
    # Heavy-bottom glass and amber reflections.
    for sign in (-1, 1):
        cx = 0.32 * sign
        z = 0.443 if sign == 1 else 0.635
        m.cyl(cx, 0.747, z, 0.085, 0.008, "15242c")
        m.cyl(cx, 0.752, z, 0.081, 0.003, "b09562", 1)
        m.cyl(cx, 0.784, z, 0.052, 0.059, "94451b", 0.73)
        m.cyl(cx, 0.767, z, 0.053, 0.015, "afc6c6", 1)
        m.cyl(cx, 0.813, z, 0.051, 0.003, "f6a541", 5.5)
        for k in range(3):
            m.box(
                (cx + 0.018 * sin(k * 2), 0.818, z + 0.019 * cos(k * 2)),
                (0.027, 0.024, 0.021),
                "eebb7a",
                0.003,
                m=1,
                R=ry(k),
            )
        for k in range(49):
            a = k * 2 * pi / 49
            b = (k + 1) * 2 * pi / 49
            m.tube(
                (cx + 0.055 * cos(a), 0.888, z + 0.055 * sin(a)),
                (cx + 0.055 * cos(b), 0.888, z + 0.055 * sin(b)),
                0.0016,
                "dae8de",
                5.26,
                N=5,
            )
        for k in [0.21, 2.56, 2.73]:
            m.tube(
                (cx + 0.051 * cos(k), 0.778, z + 0.051 * sin(k)),
                (cx + 0.055 * cos(k), 0.888, z + 0.055 * sin(k)),
                0.00145,
                "deefea",
                5.4,
            )
    return m


@memo(None)
def slip(deal):
    pic = Image.new("RGB", (1100, 826), "#efe7cf" if deal else "#122637")
    p = ImageDraw.Draw(pic)
    if deal:
        label(p, (550, 130), "VOODOO     /     СМЕТА", 56, "#142338")
        p.line((85, 242, 1015, 242), "#97694a", 5)
        label(p, (550, 357), "ВЗНОС ПАРТНЁРА", 69, "#223343")
        label(p, (550, 564), "−600 000 $", 151, "#882717")
    else:
        p.rectangle((42, 42, 1058, 784), outline="#e1ae62", width=4)
        label(p, (550, 313), "П Р О Е К Т", 59, "#f4c989")
        label(p, (550, 517), "VOODOO", 166, "#fff4d9")
    o = Model()
    o.box((0, -0.006, 0), (0.52, 0.012, 0.39), "e0c3a7" if deal else "182332", 0.004)
    o.panel((0, 0.001, 0), 0.518, 0.389, texture(pic), rx(-pi / 2))
    return o


def tavern(i):
    deal = i >= 1110
    t = E(i, 1110, 1170) if deal else E(i, 825, 902)
    room = lounge()
    page = slip(deal)
    if deal:
        eye = mix([-0.21, 1.55, 1.711], [0.27, 1.764, 1.564], t)
        look = mix([0, 0.994, 0.22], [0.015, 0.934, 0.444], t)
    else:
        eye = mix([0.24, 1.22, 1.925], [-0.408, 1.3, 1.571], t)
        look = mix([0.085, 1.12, 0.03], [0.036, 1.086, 0.1], t)
    begin(eye, look, 50 if deal else 46, roll=0.034 - 0.065 * t)
    draw(room)
    p = [0, 0.754, 0.346 if deal else 0.533]
    R = ry(-0.07 if deal else 0.24)
    draw(page, p, R if deal else R @ np.diag([0.8, 1, 0.8]))
    if deal and i > 1142:
        u = E(i, 1142, 1159)
        q = Model()
        q.tube(
            (-0.226, 0.004, 0.119), (-0.226 + 0.45 * u, 0.004, 0.119 - 0.083 * u), 0.007, "b92f1e"
        )
        draw(q, p, R)
    lean = E(i, 856, 879) if not deal else 0.69 + 0.31 * E(i, 1110, 1140)
    smile = E(i, 870, 893) if not deal else 0.53 * (1 - t)
    look_up = E(i, 859, 872) if not deal else 1 - E(i, 1129, 1141)
    blink = hit(i, 858, 2.1) + hit(i, 1134, 2.6)
    yaw = -0.25 + 0.68 * look_up
    talk = (0.15 + 0.62 * sin(i * 0.431) ** 2) * (
        (1 - E(i, 844, 855)) + 0.95 * E(i, 879, 896) if not deal else 1 - E(i, 1134, 1146)
    )
    player.place(
        [-0.014 + 0.064 * lean, 1.217 - 0.058 * lean + 0.03 * look_up, -0.03 + 0.132 * lean],
        0.00146,
        0.096 - 0.34 * t,
        "misha",
        i,
        8 - 15 * look_up + 2.6 * sin(i * 0.19),
        yaw,
        smile,
        blink,
        -0.33 + 0.87 * look_up,
        talk,
        lean,
    )
    bg(finish(11))
    glow(71, 218, 285, "5ed5de", 0.2)
    glow(461, 483, 143, "ecac68", 0.083)
    # Reverse shoulder of Max, outside the focus plane.
    glow(143, 389, 191, "8aeaf4", 0.106)
    if not deal:
        x = 413 + 154 * t
        path(
            gr(x, 516, x + 62, 525, "500e1c29", "f1101e31"),
            (x - 60, 978),
            (x - 34, 702, x - 61, 522, x + 46, 488),
            (x + 141, 405),
            (790, 978),
        )
