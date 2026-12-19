import sys, os, cv2, math
from pathlib import Path

z = Path(__file__).resolve().parents[1]
work = Path(os.environ["DUET"])


def save(i, a):
    assert cv2.imwrite(str(work / f"take{i}.jpg"), a, [1, 98])


if len(sys.argv) < 2 or sys.argv[1] not in {"chase", "phone"}:
    raise SystemExit("takes.py chase|phone")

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
    # Slim pen, raised grip on the papers, time the jaw to the new speech take.
    import goods, call_pose, actor

    pen = goods.fountain

    def slim(c):
        flag = c.arc
        c.arc = True
        pen(c)
        c.arc = flag

    goods.fountain = slim

    def on_paper(n, pull):
        r.trial3.paper(n, pull, 1)

    r.paper = on_paper
    call_pose.F.words_phone = [
        (-80, 0, 0.8, 0),
        (0, 0, 0.65, 0),
        (4, 0.9, 1, 0),
        (7, 0.22, 0.93, 0.6),
        (10, 0.52, 0.56, 0),
        (14, 0.14, 0.8, 0),
        (18, 0.51, 0.86, 0.27),
        (22, 0.95, 0.93, 0),
        (24, 0.05, 0.79, 0),
        (32, 0, 0.83, 0),
        (34, 0.23, 0.91, 0.7),
        (38, 0.74, 0.96, 0.6),
        (42, 0.72, 0.56, 0),
        (45, 0.08, 0.72, 0.4),
        (49, 0.55, 0.99, 0.43),
        (51, 0.24, 0.8, 0.67),
        (55, 0.7, 0.83, 0),
        (58, 0, 0.78, 0),
        (90, 0, 0.7, 0),
    ]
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
    for n in (range(0, 104) if len(sys.argv) == 2 else [0, 29, 60, 89]):
        save(n + 3000, r.frame(n))
else:
    sys.path[:0] = [str(z / "tableau"), str(z / "motion")]
    import glass as g
    import rain_tableau as R

    g.title = lambda *args: None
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
        p.head = shift(p.chest, 180 - p.lean * 0.15, 33)
        p.pitch = p.pitch * 0.21
        arm = p.arms[1]
        q = S(f, 106, 114) * (1 - S(f, 117, 127))
        reach = shift(arm.shoulder, 53 + 18 * q, 62)
        arm.elbow = tuple((1 - q) * a + q * b for a, b in zip(arm.elbow, reach))
        tip = shift(reach, 120 - 23 * q, 54)
        arm.wrist = tuple((1 - q) * a + q * b for a, b in zip(arm.wrist, tip))
        arm.open = max(q, arm.open * (1 - S(f, 118, 123)))
        rows = np.arange(v.H) / v.K
        offset = (290 + cam * (0.66 + 0.34 * np.clip((rows - 622) / 98, 0, 1))) * v.K
        img = v.street()[
            np.arange(v.H)[:, None], np.arange(v.W)[None, :] + offset.astype(int)[:, None]
        ]
        v.start(
            cv2.GaussianBlur(img, (0, 0), 1.1 + abs(cam - r.dolly(f - 0.45)) * 0.17, sigmaY=1.28)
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
