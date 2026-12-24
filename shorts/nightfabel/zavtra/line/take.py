from actor import *
from desk import *


def render(n):
    c = Camera(n)
    d.start()
    c.window()
    c.chair()
    c.flat(0, 302, 0)
    v.c = v.C.c = d.g
    pose = body(n)
    back()
    tabletop(c, snapshot())
    c.flat(0, 302, 0)
    support(pose)
    back()
    hand(c, n)
    # Studio key and falloff. The shade is closer to the lens than the subject.
    x, y = c.p(0, 302, 0)
    box(
        0,
        0,
        540,
        960,
        linear(
            x - 112,
            y - 8,
            x + 168,
            y + 27,
            "05ff9b4c",
            "0f551b36",
            "36112750",
            "100e1835",
        ),
    )
    glow(x - 182, y + 148, 281, 307, "ffa14e", 39)
    box(0, 0, 540, 960, grad(626, 954, "00050925", "22050925", "8c060d25"))
    d.g.saveLayer(None, sk.Paint(ImageFilter=sk.ImageFilters.Blur(1.7, 1.7)))
    lamp(c)
    back()
    glow(x - 170, y - 80, 227, 213, "ff7449", 26)
    box(0, 0, 540, 960, ring(274, 435, 632, "00081124", "000c1026", "65040922"))
    return d.out()


def init():
    distance()
    library()
    v.start(np.zeros((v.H, v.W, 3), "uint8"))


if __name__ == "__main__":
    init()
    cv2.imwrite(
        str(base / "preview.jpg"),
        np.hstack(
            [
                cv2.resize(render(n), (360, 640), interpolation=cv2.INTER_AREA)
                for n in (0, 79, 201)
            ]
        ),
        [1, 97],
    )
