import sys, os, cv2, math
from pathlib import Path

z = Path(__file__).resolve().parents[1]
work = Path(os.environ["DUET"])


def save(i, a):
    assert cv2.imwrite(str(work / f"p{i}.jpg"), a, [1, 98])


if sys.argv[1] == "bag":
    sys.path.insert(0, str(z.parent / "overnight"))
    os.environ["FONTS"] = str(z.parents[2] / "tools/tt_demo_fonts")
    import cabin as c
    import moderngl as gl

    # The Linux set defaults to EGL.
    if os.name == "nt":
        create = gl.create_context
        gl.create_context = lambda **kw: create(standalone=True)
    e = c.Engine(1080, 1920, c.atlas())
    c.init(e)
    for i in range(53, 174):
        t = (i - 53) / 120
        u = 0.68 * (1 - (1 - t) ** 4) + 0.32 * c.s(t, 0.49, 1)
        a = {"seat": c.tr()}
        c.luggage(
            c.tr([-0.021, 0.05, 0.058], (0, -0.17, -0.026)), -0.1 - 0.04 * math.sin(11 * t), a
        )
        im = e.draw(
            a,
            [-0.5 + 0.83 * u, 0.52 + 0.24 * u, 1.69 - 0.86 * u],
            [0, 0.24 + 0.034 * u, 0],
            58,
            [-0.65 + 1.23 * t, 0.98, 0.46],
            [1.68, 1.46, 1.1],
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
    for i in range(54):
        save(i, g.window(i))
    for i in range(202, 241):
        f = 93 + 1.64 * (i - 202)
        save(i, R.street.side(f)[:, :, ::-1])
