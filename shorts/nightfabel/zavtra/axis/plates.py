import sys, os, cv2, math
from pathlib import Path

z = Path(__file__).resolve().parents[1]
work = Path(os.environ["DUET"])


def save(i, a):
    assert cv2.imwrite(str(work / (f"g{i}.jpg" if 54 <= i < 174 else f"v{i}.jpg")), a, [1, 98])


if len(sys.argv) < 2 or sys.argv[1] not in {"rain", "chase", "phone", "bag"}:
    raise SystemExit("plates.py rain|chase|phone|bag")

if sys.argv[1] == "phone":
    sys.path.insert(0, str(z / "line"))
    import moderngl as gl

    if os.name == "nt":
        native = gl.create_standalone_context
        gl.create_standalone_context = lambda **kw: native()
    import receiver as r

    if os.name == "nt":
        import ctypes as ct, knuckles, subprocess

        so = work / "vault_hand.dll"
        if not so.exists():
            source = work / "vault_hand.cpp"
            source.write_text(
                (z / "line/surface.cpp")
                .read_text(encoding="utf-8")
                .replace('extern "C" int skin', 'extern "C" __declspec(dllexport) int skin'),
                encoding="utf-8",
            )
            subprocess.run(
                [
                    work / "zig/ziglang/zig.exe",
                    "c++",
                    "-std=c++17",
                    "-O2",
                    "-shared",
                    source,
                    "-o",
                    so,
                ],
                check=True,
            )
        fn = ct.CDLL(str(so)).skin
        fn.argtypes = [
            ct.c_void_p,
            ct.c_int,
            ct.c_float,
            ct.c_void_p,
            ct.c_void_p,
            ct.c_int,
            ct.POINTER(ct.c_int),
        ]
        knuckles.kernel = lambda: fn
    r.caption = lambda *args: None
    r.trial3.init()
    hold = r.receive

    def answer(n, grip, head, b):
        u = 1 - r.S(n, 3, 31)
        dx = 16 * u + 17 * math.sin(math.pi * u)
        dy = 126 * u
        r.tr(dx, dy)
        x, y = hold(n, grip, head, b)
        r.back()
        return x + dx, y + dy

    r.receive = answer
    for n in range(0, 115):
        save(n + 3000, r.frame(n))
elif sys.argv[1] == "bag":
    sys.path.insert(0, str(z.parent / "overnight"))
    os.environ["FONTS"] = str(z.parents[2] / "tools/tt_demo_fonts")
    import cabin as c
    import moderngl as gl

    # The Linux set defaults to EGL.
    if os.name == "nt":
        create = gl.create_context
        gl.create_context = lambda **kw: create(standalone=True)
    atlas = c.atlas()
    pen = c.ImageDraw.Draw(atlas)
    pen.ellipse((193, 112, 321, 387), fill="#acb79c", outline="#455949", width=4)
    for n in range(5):
        pen.ellipse((197 + n * 2, 117 + n * 3, 317 - n * 2, 382 - n * 3), outline="#596854")
    pen.polygon(
        [
            (211, 334),
            (221, 280),
            (239, 265),
            (232, 238),
            (226, 211),
            (232, 172),
            (251, 149),
            (271, 154),
            (286, 171),
            (284, 209),
            (291, 221),
            (285, 227),
            (283, 250),
            (265, 256),
            (269, 278),
            (295, 308),
            (298, 332),
            (262, 362),
        ],
        fill="#435546",
    )
    pen.polygon(
        [
            (242, 183),
            (264, 160),
            (282, 182),
            (280, 209),
            (289, 220),
            (280, 229),
            (276, 244),
            (251, 231),
        ],
        fill="#8d9f85",
    )
    for n in range(16):
        pen.line((214, 310 + n * 2, 284, 295 + n * 2), fill="#78856b")
    pen.text((445, 335), "100", fill="#355b43", font=c.font(59, 1), anchor="mm")
    import numpy as np

    # Soft leather, wide base, curved gussets, raised opening and two saddle seams.
    def weekender():
        m = c.Mesh()
        rng = np.random.default_rng(108)

        def cloth(x, t):
            a = x / 0.314
            b = np.sin(t)
            y = 0.126 + 0.125 * c.signed(b, 0.78)
            z = 0.145 * c.signed(np.cos(t), 0.67)
            h = np.abs(a) ** 5
            z *= 1 - 0.175 * h - 0.069 * b
            y += 0.041 * h * np.maximum(0, b) + 0.002 * np.sin(36 * x + 4 * t)
            z += 0.002 * np.sin(19 * x + 9 * t) + 0.002 * np.cos(11 * t + 41 * x)
            return np.stack(np.broadcast_arrays(x, y, z), -1)

        x = np.linspace(-0.314, 0.314, 124)
        edge = 0.94 - 0.79 * (x / 0.314) ** 6
        m.grid(
            cloth(x, np.linspace(0, 1, 86)[:, None] * (2 * np.pi - 2 * edge) + np.pi / 2 + edge),
            "512b26",
            1,
        )
        for side in (-1, 1):
            t = np.linspace(0, 2 * np.pi, 80)
            q = cloth(side * 0.314, t)
            mid = np.array([0.324 * side, 0.123, 0])
            m.grid(mid + (q - mid) * np.linspace(0.002, 1, 18)[:, None, None], "40211f", 1)
            m.tube(q, 0.004, "945a37", 1)
            rim = cloth(x, np.pi / 2 + side * edge)
            m.tube(rim, 0.005, "27131a", 1)
            m.tube(cloth(x, np.pi / 2 + side * (edge + 0.066)), 0.0013, "d5a467", 1)
            for point in rim:
                m.box(point + [0, 0.004, 0], (0.003, 0.0028, 0.006), "cea461", 3)
            for u in (-0.194, 0.194):
                m.box((u, 0.174, 0.141 * side), (0.041, 0.125, 0.014), "321817", 1, 0.006)
                for k in (-1, 1):
                    m.tube(
                        [
                            (u + 0.015 * k, 0.127, 0.149 * side),
                            (u + 0.015 * k, 0.227, 0.149 * side),
                        ],
                        0.00075,
                        "ad784c",
                        1,
                    )
                m.tube(
                    [
                        (u - 0.017, 0.221, side * 0.138),
                        (u - 0.018, 0.262, side * 0.116),
                        (u + 0.018, 0.262, side * 0.116),
                        (u + 0.017, 0.221, side * 0.138),
                        (u - 0.017, 0.221, side * 0.138),
                    ],
                    0.0035,
                    "cc9857",
                    3,
                )
                for sy in [0.13, 0.209]:
                    m.box((u, sy, side * 0.15), (0.009, 0.009, 0.005), "d5af6f", 3, 0.002)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    c.cash(
                        m,
                        (
                            (i - 1) * 0.164,
                            0.137 + 0.022 * k + 0.004 * np.cos(i * 2 + j),
                            0.072 * (j - 1),
                        ),
                        (0.03 * rng.normal(), 0.024 * rng.normal(), 0.014 * rng.normal()),
                        i + j + k,
                    )
        for n, (x, y, z, rot) in enumerate(
            [
                (-0.156, 0.2, 0.025, -0.39),
                (0.129, 0.202, -0.011, 0.54),
                (-0.012, 0.219, -0.024, -0.23),
            ]
        ):
            c.cash(m, (x, y, z), (0.15, rot, 0.087 * (-1) ** n), n)
        return m

    c.bag = weekender
    from PIL import ImageEnhance

    atlas = ImageEnhance.Brightness(atlas).enhance(0.67)
    e = c.Engine(1080, 1920, atlas)
    c.init(e)
    for i in (range(54, 174) if len(sys.argv) == 2 else [60, 89, 136, 172]):
        t = (i - 53) / 120
        u = 0.68 * (1 - (1 - t) ** 4) + 0.32 * c.s(t, 0.49, 1)
        a = {"seat": c.tr()}
        c.luggage(
            c.tr([-0.021, 0.05, 0.058], (0, -0.38, -0.026)), -0.1 - 0.04 * math.sin(11 * t), a
        )
        im = e.draw(
            a,
            [0.67 - 0.32 * u, 0.69 + 0.275 * u, 1.66 - 0.84 * u],
            [0, 0.225 + 0.03 * u, 0],
            58,
            [-0.65 + 1.23 * t, 0.98, 0.46],
            [1.11, 1.01, 0.79],
            [0.39, 0.51, 0.73],
            [0.51, 0.64, 0.85],
            mode=1,
            time=2.3 * t,
            focus=[0, 0.18, 0],
            cone=95,
            roll=0.058 - 0.125 * u,
        )
        save(i, im[:, :, ::-1])
else:
    sys.path[:0] = [str(z / "tableau"), str(z / "motion")]
    import glass as g
    import rain_tableau as R

    g.title = lambda *args: None
    if sys.argv[1] == "rain":
        for i in range(54):
            save(i, g.window(i))
    else:
        import skia as sk, numpy as np
        from street import v, r, S, shift, drops
        from math import sin, cos

        decoder = cv2.VideoCapture(str(z / "noir/Noir-360.mp4"))
        decoder.set(1, 41)
        raw = decoder.read()[1]
        decoder.release()
        car = sk.Image.fromarray(
            cv2.cvtColor(raw, cv2.COLOR_BGR2RGBA), colorType=sk.ColorType.kRGBA_8888_ColorType
        )
        contour = sk.Path()
        contour.moveTo(132, 314)
        for x, y in [
            (144, 302),
            (252, 295),
            (434, 234),
            (509, 215),
            (559, 210),
            (629, 213),
            (690, 222),
            (790, 263),
            (849, 295),
            (938, 293),
            (991, 302),
            (1137, 343),
            (1146, 376),
            (1135, 478),
            (1021, 485),
            (908, 479),
            (380, 484),
            (265, 490),
            (153, 490),
            (131, 401),
        ]:
            contour.lineTo(x, y)
        contour.close()
        for x, y in [(328, 448), (973, 442)]:
            contour.addCircle(x, y, 74)

        def limousine(x, d, t):
            c = v.c
            c.save()
            c.translate(x - 106, 211)
            c.scale(0.884, 0.872)
            for x, y in [(328, 448), (973, 442)]:
                v.E("c9060810", x, y + 74, 142, 12)
            c.clipPath(contour, True)
            c.drawImage(car, 0, 0)
            for x, y in [(328, 448), (973, 442)]:
                c.save()
                path = sk.Path()
                path.addCircle(x, y, 59)
                c.clipPath(path, True)
                c.rotate(d * 0.89, x, y)
                c.drawImage(car, 0, 0)
                c.restore()
            c.restore()

        def side(f):
            p = r.posture(f)
            t = f / 30
            cam = r.dolly(f)
            distance = r.drive(f)
            x = distance - 496 - cam
            # Keep head stacked over the shoulder and release before the pillar passes.
            p.head = shift(p.chest, 180 - p.lean * 0.24, 43)
            p.pitch = p.pitch * 0.21
            arm = p.arms[1]
            q = S(f, 106, 114) * (1 - S(f, 117, 127))
            reach = shift(arm.shoulder, 65 + 22 * q, 66)
            arm.elbow = tuple((1 - q) * a + q * b for a, b in zip(arm.elbow, reach))
            tip = shift(reach, 104 - 25 * q, 58)
            arm.wrist = tuple((1 - q) * a + q * b for a, b in zip(arm.wrist, tip))
            arm.open = max(q, arm.open * (1 - S(f, 118, 123)))
            rows = np.arange(v.H) / v.K
            offset = (290 + cam * (0.66 + 0.34 * np.clip((rows - 622) / 98, 0, 1))) * v.K
            img = v.street()[
                np.arange(v.H)[:, None], np.arange(v.W)[None, :] + offset.astype(int)[:, None]
            ]
            v.start(
                cv2.GaussianBlur(
                    img, (0, 0), 1.1 + abs(cam - r.dolly(f - 0.45)) * 0.17, sigmaY=1.28
                )
            )
            v.drizzle(t, 274)
            r.pavement(f, cam, p)
            for wx in (x + 179, x + 739):
                for j in range(7):
                    v.E("5504050c", wx, 668, 112 - j * 11, 14 - j * 1.6)
                for j in range(48):
                    v.E(
                        "%02x" % int(148 * (1 - j / 48)) + "0b1220",
                        wx + 3 * sin(j * 15 + t * 3),
                        670 + j * 1.6,
                        22 + 5 * math.sqrt(j),
                        1.6,
                    )
            limousine(x, distance, t)
            for leg in p.legs.values():
                sole = leg.shoe
                # Mirror the animated shoe around the actual plane of the street.
                v.tr(-cam, 720, 1, 0, -1)
                v.c.saveLayerAlpha(None, 104)
                r.shoe(sole, False)
                v.c.restore()
                v.pop()
                for u in range(-12, 36, 4):
                    a, h = sole.at(u)
                    v.E(
                        "%02x" % int(170 * math.exp(-abs(h) / 10)) + "030918",
                        a - cam,
                        721,
                        19,
                        5.2,
                    )
            for index, (start, _, pos, _, _) in enumerate(r.marks):
                drops(pos - cam, 720, (f - start) / 9)
            v.E("90030911", p.hip[0] - cam, 723, 88, 10)
            v.tr(-cam, 720)
            r.profile(p, t)
            v.pop()
            v.glow(x + 31, 519, 83, "ef493a", 38)
            v.glow(654 - cam * 0.66, 253, 379, "ffad66", 50)
            v.drizzle(t, 222)
            return v.grade(v.C.output())

        for i in range(202, 241):
            f = 97 + 1.32 * (i - 202)
            save(i, side(f)[:, :, ::-1])
