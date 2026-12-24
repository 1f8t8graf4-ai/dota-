"""Chase on A2 joints. Ground effects share each camera's projection."""

from base import *

from stride import shift

r = F.run
D = r.district
os.chdir(Path(r.__file__).parent)
original = d.Clip(master)


@lru_cache(None)
def street():
    D.sources.clear()
    bg, rip, x, y, grain = D.wet(D.street(True))
    for j, z in enumerate([15.8, 10.55, 5.25]):
        car, anchors, _ = D.sedan.run(1.37, parked=(-2.97, z, -0.022 + 0.018 * j, 0))
        c = car[:, :, :3].astype("f")
        a = car[:, :, 3:4].astype("f") / 255
        c *= ([0.72, 0.87, 0.94], [1.13, 0.97, 0.88], [0.94, 1.08, 1.23])[j]
        c += a * [5, 5, 8]
        u, b, _ = anchors[5]
        k = 440 / z
        # Mirrored tail lights on broken water, then underbody and tyre occlusion.
        ry = np.float32((2 * b - y + 0.35 * rip) * 2)
        ref = cv2.remap(c, np.float32((x + rip * 2) * 2), ry, cv2.INTER_LINEAR)
        bg = np.uint8(
            np.clip(
                bg + ref * ((y > b) * 0.32 * np.exp(-np.abs(y - b) / k))[:, :, None],
                0,
                255,
            )
        )
        D.begin(bg)
        for t in range(6):
            D.oval(
                "3b070914",
                u + k * 0.14,
                b - 0.14 * k,
                k * (1.15 - 0.04 * t),
                k * (0.23 - 0.019 * t),
            )
        for wx, wy, _ in anchors[3:5]:
            D.oval("fa050713", wx, wy, 0.19 * k, 0.045 * k)
        bg = np.uint8(np.clip(D.C.output() * (1 - a) + c, 0, 255))
    return bg, rip, x, y, grain


def drops(x, y, age, z=1):
    if not 0 < age < 1:
        return
    q = age
    for j in range(23):
        dx = z * sin(j * 13.72) * (11 + q * 50)
        dy = -q * (1 - q) * z * (22 + (j * 31) % 89)
        v.L(
            "%02x" % int(205 * (1 - q)) + "bcdff9",
            1.45 * z,
            (x + dx, y + dy),
            (x + dx * 1.11, y + dy + z * (5 * q - 2)),
        )
    v.E("91adc8d5", x, y, (10 + 48 * q) * z, (2 + 5 * q) * z, 1.1 * (1 - q))


def rear_ground(p, f):
    for s, leg in p.legs.items():
        sole = leg.shoe
        z = 440 / (sole.x - r.ORIGIN)
        x, y = r.rear_pos((sole.x, 0), s * 21)
        h = max(0, -sole.y - 14)
        for j in range(57):
            u = j / 56
            v.E(
                "%02x" % int(154 * (1 - u)) + "0c1729",
                x + 2 * sin(12 * j + f * 0.42),
                y + z * (h + 1 + 1.6 * j),
                z * (14 + 2 * sin(j)),
                1.54 * z,
            )
        for j in range(6):
            v.E("37040914", x, y + z, z * (35 - j * 3), z * (8 - j * 0.8))
        if sole.fixed:
            v.E("fb040715", x, y + z, z * 18, z * 3)
            v.L("95676c74", 0.8, (x - 8 * z, y - 3 * z), (x + 7 * z, y - 3 * z))
    for index, (start, _, pos, _, _) in enumerate(r.marks):
        if start <= f < start + 10:
            s = 21 if index % 2 == 0 else -21
            drops(*r.rear_pos((pos, 0), s), (f - start) / 10, 440 / (pos - r.ORIGIN))


def side(f):
    p = r.posture(f)
    t = f / 30
    cam = r.dolly(f)
    distance = r.drive(f)
    x = distance - 496 - cam
    # Keep head stacked over the shoulder and release before the pillar passes.
    p.head = shift(p.chest, 180 - p.lean * 0.5, 49)
    p.pitch = p.pitch * 0.48 - 3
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
        for j in range(46):
            age = (j * 0.631 + t * 4) % 1
            u = wx - 9 - age * (50 + 109 * (j % 13) / 13)
            y = 668 - age * (1 - age) * (49 + 80 * sin(j) ** 2)
            v.L(
                "%02x" % int(153 * (1 - age)) + "bcdaec",
                1.3,
                (u, y),
                (u - 5, y + age * 4 - 2),
            )
    v.limousine(x, distance, t, wet=True)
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
                13,
                3.2,
            )
    for index, (start, _, pos, _, _) in enumerate(r.marks):
        drops(pos - cam, 720, (f - start) / 9)
    v.tr(-cam, 720)
    r.profile(p, t)
    v.pop()
    v.glow(x + 31, 519, 179, "ff472b", 83)
    v.glow(654 - cam * 0.66, 253, 379, "ffad66", 50)
    v.drizzle(t, 222)
    return v.grade(v.C.output())


def frame(i):
    if i < 159 or i >= 260:
        return original.at(i)
    f = i - 83
    a = side(f) if f < 140 else r.rear(f, street(), rear_ground)
    a = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    z = 1 + 0.17 * (1 - S(f, 76, 108)) + 0.06 * S(f, 140, 176)
    a = cv2.warpAffine(
        a,
        np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 1100]]),
        (1080, 1920),
        flags=cv2.INTER_CUBIC,
    )
    if i <= 166 or i >= 249:
        a = cv2.resize(d.optics.effects(cv2.resize(a, (720, 1280)), i), (1080, 1920))
    if i < 180:
        for j, w in enumerate(["ЛЕЖАТ У ТЕБЯ", "ЗА СПИНОЙ."]):
            d.setline(a, w, 1060 + 54 * j, 64, d.ivory, 1 - S(i, 174, 177), 775)
        return a
    alpha = S(i, 179, 183) * (1 - S(i, 249, 253))
    for j, w in enumerate(["ТАК ПОЧЕМУ ТЫ", "ЖМЁШЬ НА ГАЗ?"]):
        d.setline(
            a, w, 1060 + 54 * j, 66 + 8 * j, d.ivory if not j else d.amber, alpha, 775
        )
    return a


if __name__ == "__main__":
    if "preview" in sys.argv:
        proof(frame, [159, 171, 180, 197, 208, 222, 223, 246], "street")
    else:
        encode(frame, 150, 270, "Street")
