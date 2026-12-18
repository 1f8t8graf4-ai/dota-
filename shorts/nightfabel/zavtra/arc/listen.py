from base import *
import trial3, receiver

ARC = True
CRADLE = 2
receive = receiver.receive


def camera(n):
    return 17 + 1.5 * (n - 42)


def paper(n, pull):
    # Rest on the heel of the hand. The index taps once as he says the amount.
    lift = 9 * (S(n, 64, 80) - S(n, 84, 95))
    tr()
    mask = sk.Path()
    mask.moveTo(-95, 285)
    for xy in [(-99, 335), (-99, 380), (110, 380), (110, 240), (-92, 240)]:
        mask.lineTo(*xy)
    mask.close()
    d.g.clipPath(mask, doAntiAlias=True)
    tr(-102 - 3 * pull, 308, 1, 1, r=6)
    glow(58, 22, 82, 20, "1d0d1b", 191)
    el(46, 17, 46, 8, "63190f20")
    el(102, 18, 24, 4, "76331920")
    seg(
        linear(35, -20, 32, 28, "ffe1a0", "efaa73", "ba6250", "864245"),
        0,
        (-8, -17),
        (20, -14, 31, -22, 54, -23),
        (72, -24, 80, -24, 85, -20),
        (102, -11),
        (127, 7 - lift),
        (128, 13 - lift, 121, 16 - lift, 115, 13 - lift),
        (96, 4 - lift * 0.45),
        (107, 15),
        (109, 20, 103, 23, 98, 21),
        (91, 17),
        (92, 23, 86, 26, 80, 23),
        (74, 20),
        (74, 26, 67, 26, 63, 23),
        (46, 16),
        (21, 20, 12, 11, -8, 14),
    )
    seg(
        "c7f7ba7b",
        0,
        (11, -14),
        (54, -23),
        (78, -23),
        (100, -11),
        (126, 7 - lift),
        (120, 8 - lift),
        (98, -4 - lift * 0.43),
        (71, -10),
        (48, -4),
    )
    for j, (x, y) in enumerate([(106, 18), (91, 21), (73, 24)]):
        seg(
            "74ae5746",
            0,
            (x, y),
            (x - 14, y - 13),
            (x - 39, y - 21),
            (x - 17, y - 18),
            (x - 4, y - 8),
        )
        seg(
            "53ffce8b",
            0,
            (x - 7, y - 14),
            (x - 16, y - 18),
            (x - 23, y - 21),
            (x - 15, y - 21),
        )
    seg("6e8d423a", 0, (1, 8), (32, 13), (50, 9), (72, 24), (49, 16), (23, 17), (2, 13))
    back()

    back()


def foreground(c):
    # A portfolio just in front of the desk mat, with a second layer of brass.
    c.table(-85, 12, -486, 0.15)
    for j in range(4):
        box(-156, -216, 294, 221 + j * 2, "231923" if j == 3 else "9e6748", 6)
    box(-152, -210, 286, 212, "af7b59", 5, 1.1)
    box(-135, -208, 10, 212, "382632")
    for j in range(5):
        line(-100, -44 - j * 2, 95, -44 - j * 2, "886845", 0.65)
    back()


def caption(n):
    pass


def frame(i, sub=True):
    n = i - 1209
    a = trial3.render(n, 1, sys.modules[__name__])
    z = 1.025 + 0.15 * S(n, 39, 156)
    a = cv2.warpAffine(
        a,
        np.float32([[z, 0, (1 - z) * 551], [0, z, (1 - z) * 846]]),
        (1080, 1920),
        flags=cv2.INTER_CUBIC,
    )
    words = (
        "МАКС, У МЕНЯ…"
        if n < 81
        else (
            "ВСЕГО"
            if n < 93
            else "ВСЕГО ТРИСТА." if n < 114 else "СЛЫШИШЬ?" if n < 132 else "«ВСЕГО»."
        )
    )
    if sub:
        d.setline(
            a, words, 734, 60, d.amber if n >= 132 or 93 <= n < 114 else d.ivory, 1, 800
        )
    return a


if __name__ == "__main__":
    trial3.init()
    if "preview" in sys.argv:
        proof(frame, [1251, 1274, 1305, 1356], "listen")
    else:
        encode(frame, 1251, 1366, str(cache / "Listen"))
