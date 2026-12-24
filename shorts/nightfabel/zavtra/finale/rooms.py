import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis", "rush")]
from design import *
import clubhall, lounge


@memo(None)
def unfinished():
    shell = clubhall.build()[0]
    m = Model()
    stone = Image.new("RGB", (1024, 1024))
    rng = np.random.default_rng(1284)
    base = sum(
        cv2.resize(
            rng.standard_normal((r, r)), (1024, 1024), interpolation=cv2.INTER_CUBIC
        )
        * v
        for r, v in [(8, 6), (52, 3), (400, 4), (1024, 8)]
    )
    stone = Image.fromarray(np.uint8(np.clip([84, 91, 93] + base[..., None], 0, 255)))
    d = ImageDraw.Draw(stone)
    for j in range(0, 1024, 128):
        d.line((j, 0, j, 1024), fill="#3e4047", width=1)
        d.line((0, j, 1024, j), fill="#333944", width=1)
    mat = texture(stone)
    m.panel((0, 0.026, -4), 28, 32, mat, rx(-pi / 2))
    m.panel((0, 5, -17.94), 24, 12, mat)
    for x, z in [(-3, -8), (3, -12), (-2.2, -4)]:
        m.tube((x, 10, z), (x, 4, z), 0.02, "1b1a24")
        m.cyl(x, 4, z, 0.14, 0.21, "181d22")
        m.ball((x, 3.8, z), (0.125, 0.216, 0.125), "ffcd8b", 7.9)
    for x in [-4.6, 4.6]:
        for j in range(4):
            z = -12 + j * 4
            for y in range(3):
                m.box((x, 0.16 + y * 0.25, z), (1.6, 0.24, 0.89), "4b3334", 0.02, 3)
                for k in range(4):
                    m.box(
                        (x + 0.4 * k - 0.6, 0.294 + y * 0.25, z),
                        (0.318, 0.04, 0.96),
                        "785846",
                        0.012,
                        3,
                    )
            for k in range(2):
                m.tube(
                    (x + 0.3 * k, 0.1, z - 0.3), (x + 1, 0.1, z + 2), 0.058, "71695e", 1
                )
    for j in range(156):
        x, z = rng.uniform(-6, 6), rng.uniform(-13, 6)
        m.box(
            (x, 0.038, z),
            (rng.uniform(0.06, 0.53), 0.011, rng.uniform(0.09, 0.34)),
            "8b867e" if j % 5 else "c3ad8b",
            R=ry(j * 0.43),
        )
    return shell, m


def empty(i):
    t = (i - 2397) / 69
    shell, m = unfinished()
    begin([0.3, 1.9 + 3.4 * t, 9.3 - 12 * t], [0, 2.4, -12], 74, 1)
    draw(shell)
    draw(m)
    a = finish(5)
    mono = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    a = cv2.addWeighted(a, 0.45, cv2.merge([mono] * 3), 0.52, 2)
    bg(a)
    rect(0, 0, 540, 960, gr(0, 0, 190, 1060, "84548799", "5324526d", "26052233"))
    glow(238, 426, 342, "cadcfb", 0.26)
    particles(i, 255, 427, 310, 47)


@memo(None)
def hotel():
    m = Model()
    m.box((0, -0.116, 1), (4, 0.22, 29), "802f2e")
    m.box((0, 3.5, 1), (4, 0.3, 29), "5b443b")
    m.box((0, 1.7, -8), (4, 3.4, 0.11), "654035", 0.01, 3)
    for s in [-1, 1]:
        m.box((1.7 * s, 1.7, 1), (0.12, 3.6, 29), "ac7355", 0.007)
        for x in [1.32, 1.39]:
            m.box((x * s, 0, 1), (0.019, 0.01, 29), "d1a462")
        for y in [0.08, 1.13, 3.21]:
            m.box((1.61 * s, y, 1), (0.12, 0.09, 29), "70432d", 0.012, 3)
            m.box((1.54 * s, y + 0.04, 1), (0.02, 0.012, 29), "f2b567", 0.004, 1)
        for j in range(8):
            z = -7 + 3 * j
            m.box((1.6 * s, 1.21, z), (0.09, 2.42, 1.28), "3a2526", 0.018, 3)
            m.box((1.46 * s, 2.13, z + 1.5), (0.08, 0.38, 0.14), "cba262", 0.022, 1)
            m.cyl(1.37 * s, 2.31, z + 1.5, 0.117, 0.31, "ffd494", 5.92)
            m.box((1.46 * s, 1.01, z + 0.37), (0.19, 0.035, 0.23), "d4a450", 0.015, 1)
            m.box((1.52 * s, 0.58, z + 1.48), (0.18, 1.14, 1.34), "4d3129", 0.02, 3)
    for j in range(10):
        z = -7 + j * 2.0
        m.box((0, 3.29, z), (3.3, 0.085, 0.085), "8a6547")
        m.cyl(0, 3.188, z, 0.22, 0.077, "ffdeae", 6.64)
        m.box((0, 0.003, z), (1.37, 0.006, 1.37), "9d4c38", R=ry(pi / 4))
        m.box((0, 0.009, z), (1.27, 0.006, 1.27), "752e33", R=ry(pi / 4))
    door = Model()
    door.box((0.0, 1.31, 0), (1.52, 2.64, 0.106), "2c1b22", 0.028, 3)
    for y, h in [(1.74, 1.34), (0.57, 0.71)]:
        door.box((0, y, 0.051), (1.27, h, 0.07), "9e653d", 0.012, 1)
        door.box((0, y, 0.087), (1.24, h - 0.035, 0.027), "593125", 0.012, 3)
    number = Image.new("RGB", (708, 398), "#241f26")
    d = ImageDraw.Draw(number)
    d.rectangle((8, 8, 700, 390), outline="#dabc76", width=7)
    label(d, (354, 92), "H O T E L", 56, "#cba468")
    label(d, (354, 237), "712", 169, "#ffdf95")
    door.panel((0, 1.71, 0.109), 0.53, 0.284, texture(number), m=5.29)
    door.box((0.527, 1.061, 0.12), (0.133, 0.341, 0.072), "d6ab67", 0.028, 1)
    door.tube((0.531, 1, 0.17), (0.237, 1, 0.17), 0.025, "e3ac5e", 1)
    m.box((0, 1.34, -7.927), (1.66, 2.73, 0.11), "ffbd72", 0, m=5.62)
    return m, door


def corridor(i):
    m, door = hotel()
    u = (i - 2466) / 60
    s = 1 - (1 - u) ** 1.68
    begin(
        [0.21 - 0.44 * s, 1.38 + 0.27 * u, 8.2 - 14.48 * s],
        [0, 1.51, -7.55],
        61,
        roll=0.03 * (1 - u),
    )
    draw(m)
    rot = ry(-1.5 * E(i, 2511, 2529))
    draw(door, [-0.76, 0, -7.74] + rot @ [0.76, 0, 0], rot)
    bg(finish(8))
    glow(450, 455, 428, "ffac57", 0.47 * E(i, 2511, 2526))


def room(i):
    u = (i - 2526) / 57
    bg()
    rect(0, 0, 540, 960, gr(0, 0, 507, 0, "211624", "945a45", "473041"))
    for j in range(16):
        x = j * 43 - 46 * u
        ln("55332728", 1, (x, 0), (x, 960))
    rect(267, 45, 272, 402, "221b24", 2)
    rect(275, 51, 255, 386, gr(0, 71, 0, 420, "060f21", "336493", "ba7863"))
    for j in range(95):
        x = 287 + (j * 77.1 + 21 * sin(j * 91)) % 230
        y = 248 + j * 231 % 183
        glow(x, y, 6 + 3 * (j % 3), "ffbb80" if j % 3 else ice, 0.62)
    rect(389, 51, 9, 386, "352d3b")
    for j in range(7):
        x = 197 + j * 17 - 35 * u
        rect(x, 0, 17, 456, gr(x, 0, x + 17, 0, "613530", "bc8454", "754535"))
    rect(0, 432, 540, 316, "633d37", 4)
    glow(44, 297, 253, "ffbb63", 0.77)
    tr(-124 * u, 27, 1 + 0.17 * u)
    lounge.misha(1130 + 39 * u, True, 0.97)
    pop()
    # a tipped boarding card and passport on the bedside table
    rect(0, 583, 540, 377, gr(0, 571, 165, 936, "422222", "1e1219", "081226"))
    tr(295 + 91 * (1 - E(u, 0.14, 0.79)), 615 + 397 * (1 - E(u, 0.09, 0.69)), 1, -9)
    rect(-190, -156, 338, 376, "501f25", 13)
    rect(-184, -150, 325, 363, "ab7553", 10, 2)
    txt("ПАСПОРТ", -18, -89, 24, "f1c788")
    rect(-199, -52, 375, 185, "fff4db", 9)
    rect(-199, -52, 375, 41, "143048", 7)
    txt("ПОСАДОЧНЫЙ ТАЛОН", -12, -32, 17, white)
    txt("МОСКВА    /    06:20", -12, 29, 30, "202d42")
    for j in range(97):
        if j % 7 != 2:
            rect(-171 + 3.26 * j, 72, 1.2 + j % 3, 35, "15243a")
    pop()


def frame(i):
    if i < 2466:
        empty(i)
    elif i < 2526:
        corridor(i)
    else:
        room(i)
    return out()


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
