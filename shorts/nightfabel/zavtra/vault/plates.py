import sys, os, cv2, math
from pathlib import Path

z = Path(__file__).resolve().parents[1]
work = Path(os.environ["DUET"])


def save(i, a):
    assert cv2.imwrite(str(work / f"v{i}.jpg"), a, [1, 98])


if len(sys.argv) != 2 or sys.argv[1] not in {"rain", "chase", "phone", "bag"}:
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
    for n in range(32, 163):
        save(n + 2000, r.frame(n))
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
    original = c.cash

    def bundles(m, p, rot, seed):
        x, y, h = p
        for n in range(3 + (abs(x) < 0.01)):
            original(m, (x, y + 0.024 - 0.022 * n, h), rot, seed + n)

    c.cash = bundles
    e = c.Engine(1080, 1920, atlas)
    c.init(e)
    for i in range(54, 174):
        t = (i - 53) / 120
        u = 0.68 * (1 - (1 - t) ** 4) + 0.32 * c.s(t, 0.49, 1)
        a = {"seat": c.tr()}
        c.luggage(
            c.tr([-0.021, 0.05, 0.058], (0, -0.17, -0.026)), -0.1 - 0.04 * math.sin(11 * t), a
        )
        im = e.draw(
            a,
            [-0.5 + 0.83 * u, 0.59 + 0.27 * u, 1.69 - 0.86 * u],
            [0, 0.24 + 0.068 * u, 0],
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
