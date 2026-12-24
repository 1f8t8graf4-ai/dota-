"""Desk camera in the original frontal blocking and a leftward three-quarter pose."""

from take import init
from room import *
import desk, actor


class Lens(Camera):
    def __init__(self, n, b):
        super().__init__(n)
        self.n = n
        self.turn = b
        self.r = 0.365 * b
        u = S(n, -24, 213)
        self.x = -77 + 46 * u - 28 * u * b
        self.z = 1068 - 171 * u + 32 * b
        self.y = 252 - 21 * u + 43 * b
        self.a = 302 + 16 * b - 15 * u + 920 * self.x / self.z
        self.b = 371 - 19 * u + 920 * (302 - self.y) / self.z
        self.foot = self.world(-218, -169 if not b else -199)

    def world(self, x, z):
        return x * cos(self.r) + z * sin(self.r), z * cos(self.r) - x * sin(self.r)

    def table(self, x, y, z, r=0):
        a, b = self.world(x, z)
        self.plane(a, y, b, r + self.r)

    def chair(self):
        self.flat(6 + 39 * self.turn, 302, 90)
        tr(0, 0, 1 - 0.1 * self.turn, 1)
        box(
            -193,
            -151,
            386,
            563,
            linear(-193, 0, 193, 0, "804a3b", "422937", "2b2030", "151526", "272838"),
            45,
        )
        for j in (5, 8, 12):
            box(
                -193 + j,
                -151 + j,
                386 - 2 * j,
                563 - 2 * j,
                "6dc38762" if j != 8 else "9a14121c",
                45 - j,
                1,
            )
        box(-155, -122, 310, 460, grad(-126, 165, "3b2530", "1d1926", "141624"), 41)
        box(-153, -120, 306, 454, "58b17755", 39, 1)
        back()
        back()

    def desk_edge(self, x):
        return self.p(*[self.world(x, 18)[0], 0, self.world(x, 18)[1]])


def render(n, b, hands=None):
    c = Lens(n if hands is None else hands.camera(n), b)
    c.arc = getattr(hands, "ARC", False)
    d.start()
    c.window()
    c.chair()
    c.flat(0, 302, 0)
    v.c = v.C.c = d.g
    pose = actor.body(n, b, hands)
    back()
    tabletop(c, snapshot(), fixed_shadow=hands is None)
    c.flat(0, 302, 0)
    actor.support(pose, b, hands is not None, getattr(hands, "CRADLE", 0) == 2)
    back()
    desk.hand(c, n, hands)
    x, y = c.p(0, 302, 0)
    glow(x - 192, y + 187, 290, 271, "ffac60", 29)
    box(0, 0, 540, 960, grad(630, 990, "00050925", "13050925", "88060d25"))
    desk.lamp(c)
    if c.arc:
        hands.foreground(c)
    box(0, 0, 540, 960, ring(274, 435, 632, "00081124", "000c1026", "65040922"))
    if hands is not None:
        hands.caption(n)
    return d.out()


tabletop = desk.tabletop
if __name__ == "__main__":
    init()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 79
    frames = [render(n, b) for b in [0, 1]]
    cv2.imwrite(
        "/tmp/office.jpg",
        np.hstack(
            [cv2.resize(f, (459, 816), interpolation=cv2.INTER_AREA) for f in frames]
        ),
        [1, 97],
    )
    cv2.imwrite(
        "/tmp/grips.jpg", np.hstack([f[498:1008, 357:895] for f in frames]), [1, 98]
    )
