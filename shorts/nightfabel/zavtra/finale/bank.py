"""Zavtra. Office and two hand-offs, timed on the Rush edit clock."""

if __package__:
    from . import people
else:
    import people
from design import *
from suite import seat, city, room, workstation, proj

wash, arm, place = people.wash, people.arm, people.place


@memo(None)
def desktop(b, insert):
    m = Model()
    m.box(
        (0, 0.701, 0.764), (2.76, 0.102, 1.044), "60362a" if b else "364250", 0.022, 3
    )
    m.box((0, 0.646, 0.764), (2.72, 0.012, 1.018), "af845b", 0.004, 1)
    m.box(
        (0, 0.302, 0.985), (2.14, 0.596, 0.039), "2d2325" if b else "162235", 0.015, 3
    )
    m.box((0, 0.755, 0.678), (1.056, 0.008, 0.762), "15252c", 0.003)
    for z in [0.314, 1.043]:
        m.box((0, 0.761, z), (1.02, 0.001, 0.002), "8d755f")
    for s in (-1, 1):
        m.box((s * 0.509, 0.761, 0.68), (0.001, 0.001, 0.73), "8d755f")
    # Machined monitor, bevel, stand, vents and cable grommet.
    side = -1 if b else 1
    mon = Model()
    mon.box((0, 0.769, 0), (0.253, 0.017, 0.155), "9e9ea0", 0.005, 0.9)

    mon.box((0, 1.048, 0), (0.543, 0.316, 0.044), "313542", 0.017, 0.51, rx(-0.06))
    # Back of the display: a tapered mount, tilt hinge and recessed covers.
    mon.tube((-0.052, 0.997, 0.046), (0.052, 0.997, 0.046), 0.014, "151720", 0.68)
    mon.box((0, 0.899, 0.055), (0.052, 0.191, 0.021), "6a6b75", 0.005, 0.8, rx(-0.09))
    mon.box((0, 0.796, 0.055), (0.063, 0.048, 0.036), "4a4b52", 0.005, 0.87)
    mon.box((0, 1.043, 0.021), (0.381, 0.188, 0.021), "474954", 0.009, 0.8)
    for j in range(40):
        mon.box((0.008 * j - 0.157, 0.981, 0.033), (0.004, 0.023, 0.003), "10151c")
    if not b:
        m.copy(mon, [0.564, 0, 0.535], ry(0.53))
        workstation(m)

    if not insert:
        pic = Image.new("RGB", (1200, 225), "#141e2b")
        d = ImageDraw.Draw(pic)
        d.rectangle((15, 15, 1185, 210), outline="#d7a665", width=4)
        label(d, (600, 85), "КОНДРАТЬЕВ" if b else "М. АНДРЕЕВ", 108, "#ffda92")
        label(
            d,
            (600, 164),
            "ДИРЕКТОР БАНКА" if b else "ГЛАВА КРЕДИТНОГО ОТДЕЛА",
            56,
            "#ead1b3",
        )
        front = 0.977 if b else 0.79
        m.box((0, 0.776, front), (0.388, 0.025, 0.089), "573e30", 0.009)
        m.box((0, 0.808, front), (0.378, 0.078, 0.012), "ce9453", 0.004, 1, rx(-0.41))
        m.panel((0, 0.81, front + 0.007), 0.371, 0.072, texture(pic), rx(-0.41), m=5.1)
    if not b:
        # Porcelain cup, foot, rolled rim and recessed coffee surface.
        x = -0.387 * side
        m.cyl(x, 0.764, 0.418, 0.078, 0.008, "a79079", 0.34)
        m.cyl(x, 0.769, 0.418, 0.072, 0.005, "f2e6cf", 0.25)
        m.tube(
            (x, 0.771, 0.418), (x, 0.849, 0.418), 0.032, "e5d6c3", 0.26, end=0.046, N=48
        )
        m.cyl(x, 0.850, 0.418, 0.046, 0.002, "fff2da", 0.15)
        m.cyl(x, 0.851, 0.418, 0.043, 0.001, "986e50")
        m.cyl(x, 0.8515, 0.418, 0.041, 0.001, "3e241d", 0.45)

        def handle(t):
            return (x - side * (0.036 + 0.032 * sin(t)), 0.812 + 0.025 * cos(t), 0.418)

        for j in range(16):
            m.tube(handle(pi * j / 16), handle(pi * (j + 1) / 16), 0.0045, "e4ded0")

    else:
        # A low brass pen tray and bound planner leave the centre free.
        m.box((-0.36, 0.767, 0.565), (0.195, 0.014, 0.277), "3c2422", 0.006)
        m.box((-0.36, 0.780, 0.565), (0.189, 0.016, 0.27), "d0b78c", 0.006)
        m.box((-0.36, 0.789, 0.565), (0.195, 0.005, 0.277), "6d3028", 0.002)
        m.box((-0.292, 0.793, 0.565), (0.01, 0.003, 0.278), "aa6e42", 0.001)
        m.box((0.342, 0.766, 0.63), (0.079, 0.014, 0.235), "95633e", 0.006, 1)
        m.box((0.342, 0.772, 0.63), (0.072, 0.009, 0.222), "1d1822", 0.003)
        for z, h, r, c in [
            (0.63, 0.167, 0.008, "0e1420"),
            (0.6, 0.006, 0.0085, "d9a962"),
            (0.55, 0.008, 0.0085, "d9a962"),
            (0.711, 0.012, 0.007, "efd08a"),
        ]:
            m.tube((0.342, 0.784, z - h / 2), (0.342, 0.784, z + h / 2), r, c, 0.78)
        m.tube((0.342, 0.793, 0.55), (0.342, 0.793, 0.594), 0.002, "ffe1a3", 1)
    return m


def actor(i, b, final):
    # Animation clock in reel frames. Eyes lead the shoulders.
    t = i - (18 if final else 51)
    if final:
        lean = E(t, 1746, 1766)
        return (
            "chief",
            np.array([-0.018, 1.22 - 0.061 * lean, 0.045 + 0.091 * lean]),
            -0.06,
            3 - 4 * lean,
            0.04,
            0,
            hit(t, 1753, 1.8),
            -0.26,
            0,
            0.6 * lean,
        )
    if not b:
        turn = E(t, 422, 448)
        tilt = E(t, 428, 450)
        return (
            "max",
            np.array(
                [0.042 - 0.076 * turn, 1.192 + 0.054 * tilt, 0.112 - 0.074 * turn]
            ),
            0.15 - 0.29 * turn,
            4 - 9 * turn,
            -0.78 + 1.23 * turn,
            0.08 + 0.51 * tilt,
            hit(t, 422, 1.75),
            0.84 - 1.6 * E(t, 418, 425),
            0,
            0.41 * (1 - tilt),
        )
    if t < 545:
        check = E(t, 466, 485) - E(t, 492, 511)
        lean = E(t, 506, 518)
        rise = E(t, 516, 533)
        leave = E(t, 525, 545)
        return (
            "chief",
            np.array(
                [
                    -0.015 + 0.026 * check - 0.055 * lean - 0.81 * leave,
                    1.24 - 0.045 * check - 0.086 * lean + 0.495 * rise,
                    0.04 + 0.083 * lean - 0.113 * rise,
                ]
            ),
            -0.08 - 0.27 * leave,
            -1 + 8 * check - 5 * lean,
            0.15 - 0.41 * check - 0.75 * lean,
            0,
            max(hit(t, 472, 1.9), hit(t, 508, 2)),
            0.36 - 0.61 * check - 1.04 * E(t, 498, 509),
            0.17 * hit(t, 502, 3),
            check * 0.49 + lean * 0.42,
        )
    sit = E(t, 547, 563)
    settle = E(t, 559, 573)
    return (
        "max",
        np.array(
            [
                0.806 * (1 - E(t, 543, 560)) - 0.038 * settle,
                1.626 - 0.443 * sit + 0.062 * settle,
                0.029 + 0.096 * sit - 0.083 * settle,
            ]
        ),
        0.15 - 0.24 * settle,
        -8 + 11 * settle,
        0.42 - 0.59 * settle,
        0.06 + 0.94 * E(t, 559, 577),
        hit(t, 559, 2),
        -0.79 + 1.12 * E(t, 562, 568),
        0,
        0.42 * (1 - settle),
    )


def limb(shoulder, elbow, wrist, target, side, t, role, fold=0, shadow=1, upper=True):
    # Project a real contact on the desk. Use the same camera for the cast shadow.
    p, q, r, s = map(proj, (shoulder, elbow, wrist, target))
    size = np.linalg.norm(proj(np.add(wrist, [0.096, 0, 0])) - r) / 73
    if shadow > 0:
        u = proj([wrist[0] + 0.014, 0.762, wrist[2]])
        v = proj([target[0] + 0.004, 0.771 if t >= 579 else 0.762, target[2]])
        wash(*mix(u, v, 0.53), 57 * size, 26 * size, "110c16", 0.59 * shadow)
        wash(
            *mix(mix(v, s, 0.75), r, 0.09), 30 * size, 9 * size, "180c10", 0.43 * shadow
        )
    arm(p, q, r, s, size, side, t, role, side == 1 and role == "chief", fold, upper)


def business(t, role, pt):
    x, y, z = pt
    boss = role == "chief"
    for side in (-1, 1):
        shoulder = pt + [side * (0.231 if boss else 0.204), -0.226, 0.005]
        elbow = np.array([0.278 * side, 0.811, 0.237])
        if t < 460:
            lift = E(t, 425, 448)
            tap = hit(t, 408, 2) + hit(t, 417, 2.2)
            if side < 0:
                u = E(t, 406, 419)
                wrist = [-0.238 + 0.022 * u, 0.819 - 0.006 * tap, 0.318 + 0.01 * u]
                target = [-0.235 + 0.025 * u, 0.799 - 0.011 * tap, 0.447]
            else:
                type_key = hit(t, 410, 1.9) + hit(t, 415, 2) + hit(t, 421, 1.8)
                wrist = [
                    0.14 + 0.068 * lift - 0.024 * type_key,
                    0.828 + 0.05 * sin(pi * lift),
                    0.299 - 0.014 * lift,
                ]
                target = [
                    0.075 + 0.054 * lift - 0.025 * type_key,
                    0.794 + 0.01 * lift + 0.052 * sin(pi * lift) - 0.013 * type_key,
                    0.426 - 0.061 * lift,
                ]
            elbow[0] += x * 0.7
            limb(shoulder, elbow, wrist, target, side, t, role, 0.45 + 0.25 * lift)
        elif boss:
            up = E(t, 468, 483) - E(t, 493, 509) if side > 0 else 0
            rise = E(t, 515, 535)
            shift = np.array([x, 0.07 * rise, -0.165 * rise])
            elbow += shift + [0.017 * side, 0.058 * up + 0.202 * rise, 0]
            wrist = mix([0.208 * side, 0.814, 0.339], [0.065, 1.014, 0.378], up) + shift
            target = (
                mix([0.137 * side, 0.768, 0.482], [-0.061, 0.968, 0.419], up) + shift
            )
            limb(
                shoulder,
                elbow,
                wrist,
                target,
                side,
                t,
                role,
                0.22 + 0.76 * up,
                1 - max(up, rise),
            )
        else:
            sit = E(t, 547, 563)
            knot = (E(t, 557, 568) - E(t, 574, 585)) if side < 0 else 0
            shift = np.array([x, 0.125 * (1 - sit), -0.143 * (1 - sit)])
            elbow += shift + [-0.012 * side, 0.067 * knot + 0.149 * (1 - sit), 0]
            wrist = (
                mix(
                    [0.225 * side, 0.813, 0.296],
                    [-0.065, 1.02 + 0.03 * E(t, 568, 573), 0.213],
                    knot,
                )
                + shift
            )
            target = (
                mix(
                    [0.123 * side, 0.771, 0.409],
                    [0.015, 1.059 + 0.033 * E(t, 568, 573), 0.219],
                    knot,
                )
                + shift
            )
            limb(
                shoulder,
                elbow,
                wrist,
                target,
                side,
                t,
                role,
                0.41 + 0.59 * knot,
                sit * (1 - knot),
            )


def office(i, b=None, final=False):
    if b is None:
        b = i >= 511
    t = i - (18 if final else 51)
    insert = final or t >= 579
    chair, setting, skyline, desk = seat(b), room(b), city(b), desktop(b, insert)
    if insert:
        return delivery(t, final, desk, chair, setting, skyline)
    if not b:
        u = E(t, 395, 468)
        eye = mix([0.39, 1.53, 2.24], [0.055, 1.386, 1.923], u)
        look = mix([0.027, 1.012, 0.194], [-0.035, 1.011, 0.125], u)
        angle = 40.5
        swivel = 0.17 - 0.31 * E(t, 425, 454)
    else:
        u = E(t, 448, 538)
        v = E(t, 545, 586)
        eye = mix([-0.119, 1.475, 2.17], [0.051, 1.382, 2.085], u)
        eye = mix(eye, [0.052, 1.275, 1.51], v)
        look = mix([0.024, 1.015, 0.147], [0, 1.042, 0.118], u)
        look = mix(look, [-0.021, 1.113, 0.09], v)
        angle = 40
        swivel = -0.10 + 0.59 * E(t, 517, 540) - 0.56 * E(t, 543, 567)
    begin(eye, look, angle)
    draw(skyline)
    draw(setting)
    draw(chair, [0, 0, -0.074 * (E(t, 515, 532) - E(t, 553, 570))], ry(swivel))
    draw(desk)
    role, pt, angle, *motion = actor(i, b, final)
    down = (
        (1 - E(t, 416, 423)) * 0.56
        if not b
        else (E(t, 468, 483) - E(t, 493, 505)) if t < 545 else 1 - E(t, 557, 567)
    )
    place(pt, 0.00134, angle, role, i, *motion, active=True, down=down)
    bg(finish(6, focus=np.linalg.norm(eye - pt)))
    business(t, role, pt)
    glow(453 if b else 35, 207, 244, "ffba69", 0.184)
    # Thin warm reflected light on leather and on the wall-side shoulder.
    glow(472 if b else 54, 322, 211, "ffb774" if b else "efac94", 0.13, 116)


def frame(i):
    if 404 <= i <= 597:
        office(i + 51)
    elif 1746 <= i <= 1799:
        office(i + 18, True, True)
    else:
        raise ValueError(i)
    return out()


@memo(None)
def dossier(final):
    # Both files share the same oxblood binding and corner guards as the loan.
    m = Model()
    m.box((0, 0.004, 0), (0.322, 0.008, 0.445), "401722", 0.003)
    m.box((0, 0.010, 0), (0.306, 0.006, 0.431), "c6b294", 0.002)
    m.box((0, 0.014, 0), (0.315, 0.003, 0.441), "632129", 0.001)
    for x in (-1, 1):
        for z in (-1, 1):
            m.box(
                (0.15 * x, 0.016, z * 0.207), (0.017, 0.002, 0.025), "c9975b", 0.0009, 1
            )
    rng = np.random.default_rng(128)
    y, x = np.mgrid[:1400, :1000]
    grain = (
        rng.normal(0, 4, x.shape)
        - 16 * np.exp(-x / 68)
        + 1.4 * np.sin(y * 0.6 + x * 0.033)
    )
    page = Image.fromarray(
        np.uint8(np.clip([238, 228, 206] + grain[:, :, None], 0, 255))
    )
    d = ImageDraw.Draw(page)
    navy, wine, rule = "#182536", "#922b25", "#ad9266"
    for j in range(3):
        q = 64 + j * 24
        d.polygon(
            [(q, 134), (q + 19, 134), (q + 19, 90 - j * 13), (q, 97 - j * 13)], wine
        )
    label(d, (154, 90), "МЕГАПОЛИС", 33, navy, "lm")
    label(d, (154, 126), "КОРПОРАТИВНЫЙ БАНК", 18, navy, "lm")
    label(d, (938, 106), "МОСКВА    /    2012", 23, navy, "rm")
    d.line((65, 173, 935, 173), rule, 3)
    if final:
        for j, s in enumerate(
            (
                "Директору банка Кондратьеву",
                "от главы кредитного отдела",
                "Максима Андреева",
            )
        ):
            label(d, (930, 255 + 58 * j), s, 40 if j != 2 else 45, navy, "rm")
        label(d, (500, 546), "ЗАЯВЛЕНИЕ", 86, navy)
        label(d, (500, 669), "ОБ УВОЛЬНЕНИИ", 91, wine)
        d.line((65, 783, 935, 783), rule, 3)
        for j, s in enumerate(
            ("Прошу уволить меня с занимаемой", "должности по собственному желанию.")
        ):
            label(d, (500, 883 + 64 * j), s, 39, navy)
        label(d, (72, 1198), "21 июня 2012 г.", 32, navy, "lm")
        d.line((459, 1213, 676, 1213), navy, 3)
        label(d, (568, 1248), "подпись", 23, navy)
        label(d, (935, 1198), "М. Андреев", 36, navy, "rm")
    else:
        label(d, (500, 372), "КРЕДИТНОЕ ДЕЛО   № 0417-07", 36, wine)
        label(d, (500, 555), "РАЙ", 132, navy)
        label(d, (500, 706), "МИЛЛИОНЕРОВ", 96, navy)
        d.line((65, 829, 935, 829), rule, 4)
        label(d, (500, 911), "Строительство коттеджного посёлка", 36, navy)
        for x, s, align in [(72, "Кредитный комитет", "lm"), (928, "17.04.2012", "rm")]:
            label(d, (x, 1258), s, 28, navy, align)
    m.panel((0, 0.018, 0), 0.288, 0.407, texture(page), rx(-pi / 2), m=5.21)
    return m


def delivery(t, final, desk, chair, setting, skyline):
    packet = dossier(final)
    if final:
        follow = E(t, 1751, 1781)
        push = E(t, 1751, 1772)
        release = E(t, 1771, 1786)
        fov = 49 - 5 * follow
        if t < 1761:
            eye = mix([-0.095, 1.58, 1.67], [-0.054, 1.565, 1.53], follow)
            look = mix([0, 1.052, 0.286], [0, 1.039, 0.292], follow)
        else:
            eye = mix([-0.043, 1.672, 1.219], [0.011, 1.516, 1.006], follow)
            look = mix([0, 0.776, 0.49], [0, 0.776, 0.749], follow)
    else:
        follow = E(t, 576, 602)
        push = E(t, 579, 594)
        release = E(t, 593, 604)
        eye = mix([0.133, 1.746, 1.216], [0.117, 1.621, 1.155], follow)
        look = mix([0.012, 0.775, 0.539], [0.0, 0.775, 0.801], follow)
        fov = 46
    pos = mix([-0.013, 0.761, 0.485], [0.0, 0.761, 0.748], push)
    R = ry(-0.105 + 0.116 * push)
    begin(eye, look, fov)
    draw(skyline)
    draw(setting)
    draw(chair)
    draw(desk)
    draw(packet, pos, R)
    role, pt, angle, *motion = actor(t + 18, True, True)
    place(
        pt,
        0.00134,
        angle,
        role,
        t + 18,
        *motion,
        active=True,
        down=0.74 * E(t, 1750, 1761),
    )
    bg(finish(4, focus=np.linalg.norm(eye - look)))
    # Pin the finger pad to the upper margin, then lift away in a shallow arc.
    tip = pos + R @ [0.067, 0.019, -0.152]
    tip += np.array([0.09 * release, 0.088 * sin(pi * release), -0.304 * release])
    wrist = tip + [0.051, 0.05, -0.141 + 0.035 * release]
    elbow = np.array([0.259, 0.826, 0.21 + 0.152 * push - 0.131 * release])
    if final:
        limb(
            pt + [-0.21, -0.228, 0],
            [-0.317, 0.825, 0.192],
            [-0.267, 0.822, 0.313],
            [-0.219, 0.77, 0.403],
            -1,
            t,
            role,
            0.65,
        )
    limb(
        pt + [0.214, -0.226, 0],
        elbow,
        wrist,
        tip,
        1,
        t,
        role,
        0.13 + 0.74 * release,
        1 - release,
    )
    if not final:
        # Max reaches in from the visitor's side and arrests the slide.
        take = E(t, 579, 592)
        pad = (
            pos
            + R @ [-0.063, 0.02, 0.119]
            + np.array([-0.098, 0.05, 0.403]) * (1 - take)
        )
        wrist = pad + [-0.056, 0.048, 0.145]
        limb(
            [-0.389, 1.14, 1.7],
            [-0.261, 0.809, 1.317],
            wrist,
            pad,
            1,
            t,
            "max",
            0.21,
            take,
            False,
        )


if __name__ == "__main__":
    frames = list(map(int, sys.argv[1:])) or [*range(404, 598), *range(1746, 1800)]
    for i in frames:
        im = frame(i)
        if im.shape != (1920, 1080, 3) or not cv2.imwrite(
            str(cache / f"F{i}.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 97]
        ):
            raise IOError(i)
        if i % 25 == 0:
            print(i, flush=True)
