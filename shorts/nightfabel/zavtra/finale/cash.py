from luggage import *
from lens import Mesh


def suite():
    m = Mesh()
    m.loc = pose()
    m.box((0, -7, 0), (164, 12, 164), "d5b993", 1, 4)
    x, z = np.meshgrid(np.linspace(-77, 77, 265), np.linspace(-68, 65, 215))
    y = (
        0.4 * np.sin(0.18 * x + 0.09 * z)
        + 0.27 * np.cos(0.42 * x - 0.22 * z)
        + 0.17 * np.sin(0.44 * z)
    )
    y *= np.clip((x * x + z * z - 185) / 390, 0, 1)
    m.grid(np.stack((x, y - 0.16, z), -1), "ac948a", 1)
    m.box((0, 35, -76), (290, 205, 5), "83503c", 1, 2)
    for k in range(9):
        m.box(((k - 4) * 20, 22, -66), (19.94, 90, 7), "633932", 1, 2.4)
    m.box((0, 0, -46), (165, 22, 32), "ede6d9", 1, 7)
    for side in (-1, 1):
        m.loc = pose(side * 32, 15, -42, rx=-0.53, ry=0.14 * side)
        m.box((0, 0, 0), (58, 29, 18), "ece0cc", 1, 8.35)
        m.box((0, 0.3, 1), (57, 30, 15), "e7d4be", 1, 7)
    return m


g = studio(1080)
g.store("linen", suite())


def frame(i):
    hotel = i < 2700
    day = i >= 3251
    a, b = (
        (2583, 2697)
        if hotel
        else (3251, 3319) if day else (2758, 2814) if i < 2814 else (2993, 3045)
    )
    u = S(i, a - 12, b + 10)
    if hotel:
        cam = A(
            [
                34 - 44 * u,
                40 + 16 * u,
                84 - 68 * u,
                0,
                14 + 4 * u,
                0,
                60 - 13 * u,
                5 - 9 * u,
            ]
        )
    elif day:
        cam = A([-37 + 36 * u, 37 + 5 * u, 56 + 25 * u, 0, 15, 0, 62, 2 - 3 * u])
    elif i < 2814:
        cam = A([32 - 14 * u, 43 - 2 * u, 62 - 21 * u, 0, 15 - 1 * u, 0, 61, 3 - 6 * u])
    else:
        cam = A([3 - 24 * u, 24 + 8 * u, 33 + 26 * u, 0, 15, 4, 58, -4 + 4 * u])
    g.look((i - a) / 30, cam, 0)
    g.vp[2] = g.vp[3] * (301 / 299)
    g.vp[2, 3] -= 600 / 299
    g.p["vp"].write(g.vp.T.copy().tobytes())
    g.p["focus"].value = float(np.linalg.norm(cam[:3] - cam[3:6]) - 3)
    g.p["moveBag"].value = (0.0, 0.0, 0.0)
    g.p["flex"].value = 0.08 * math.sin(13 * u)
    g.p["swing"].value = 0.08 * math.sin(13 * u)
    for k, tex in g.textures.items():
        tex.use(k)
    g.shade.use(4)
    g.p["part"].value = 0
    g.draw("linen" if hotel else "car")
    base = pose(ry=-0.14 if hotel else 0.08)
    g.p["part"].value = 1
    g.draw("bag", base)
    g.p["part"].value = 2
    for name in ["load", "left", "right"]:
        g.draw(name, base)
    im = g.finish(1)
    if day:
        col = np.uint8(
            np.clip(im.astype("f") * [1.34, 1.42, 1.53] + [21, 26, 34], 0, 255)
        )
        return col
    return im


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:])) or [
        *range(2583, 2697),
        *range(2758, 2814),
        *range(2993, 3045),
        *range(3251, 3319),
    ]
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
