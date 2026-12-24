"""Vadim, shot B. A graphic grip in the local frame of the rotating handset."""

import trial3
from room import *

CRADLE = 2
camera = trial3.camera
caption = trial3.caption


def paper(n, pull):
    trial3.paper(n, pull, CRADLE)


def palm(pressure):
    # Pose board coordinates. One continuous silhouette, lit across the whole palm.
    # Slight pressure on the index pad while the other three stay on the rail.
    u = -2.2 * pressure
    shape = [
        (499, 597),
        (489, 557),
        (484, 531, 507, 507, 505, 481),
        (491, 463),
        (472, 459),
        (461, 461, 440, 461, 441, 452),
        (443, 447, 469, 442, 477, 439),
        (501, 441),
        (523, 456),
        (508, 434),
        (484, 427),
        (463, 430),
        (447, 430, 444, 421, 450, 416),
        (479, 406),
        (487, 405),
        (520, 412),
        (530, 420),
        (523, 408),
        (497, 399),
        (476, 400),
        (459, 399, 455, 387, 463, 380),
        (498, 378),
        (534, 391),
        (517 + u, 361),
        (510 + u, 350, 513 + u, 337, 522 + u, 339),
        (542, 365),
        (560, 391),
        (577, 456),
        (579, 465, 561, 519, 557, 552),
        (554, 592),
    ]
    tr(-2, 4)
    seg("66311827", 0, *shape)
    back()
    seg(linear(474, 396, 558, 541, "f6b984", "e99a6e", "d47656", "a24a42"), 0, *shape)
    # Large turned planes, no nail outlines or joint highlights.
    seg(
        linear(493, 471, 523, 540, "20ffd499", "9bfdbd84", "16e78363"),
        0,
        (491, 462),
        (506, 478),
        (505, 509, 482, 532, 491, 562),
        (499, 596),
        (522, 593),
        (500, 559, 524, 509, 520, 484),
        (504, 454),
    )
    seg(
        linear(553, 402, 545, 546, "75ab4943", "2c923044"),
        0,
        (549, 386),
        (569, 446),
        (558, 432),
        (566, 468),
        (543, 551),
        (526, 591),
        (554, 592),
        (557, 552),
        (561, 519, 579, 465, 577, 456),
        (560, 391),
    )
    seg(
        "62ffcd93",
        0,
        (517 + u, 341),
        (522 + u, 339),
        (542, 365),
        (560, 391),
        (568, 427),
        (554, 394),
        (529 + u, 362),
    )
    seg(
        "84a54840",
        0,
        (515 + u, 355),
        (532, 378),
        (545, 398),
        (560, 439),
        (540, 398),
        (533, 391),
    )
    # Three fingertips round the edge. Gaps taper towards the palm.
    seg(
        "59ffcd93",
        0,
        (463, 381),
        (498, 378),
        (536, 392),
        (546, 419),
        (529, 401),
        (498, 392),
        (461, 393),
    )
    seg(
        "89ac4640",
        0,
        (461, 394),
        (497, 393),
        (525, 403),
        (551, 454),
        (521, 413),
        (524, 408),
        (497, 399),
        (475, 400),
    )
    seg(
        "5dffce94",
        0,
        (448, 421),
        (451, 416),
        (483, 405),
        (521, 412),
        (534, 434),
        (516, 423),
        (485, 419),
        (449, 426),
    )
    seg(
        "86aa423e",
        0,
        (449, 426),
        (484, 420),
        (512, 428),
        (533, 465),
        (521, 455),
        (508, 434),
        (484, 427),
        (464, 430),
    )
    seg(
        "64ffcd93",
        0,
        (442, 452),
        (476, 440),
        (501, 442),
        (521, 457),
        (499, 455),
        (474, 452),
        (442, 457),
    )
    seg(
        "79ae5045",
        0,
        (442, 456),
        (473, 453),
        (493, 456),
        (510, 484),
        (491, 462),
        (471, 459),
        (456, 460),
    )
    for x, y, s in [(530, 471, 1), (549, 460, 0.8), (568, 452, 0.57)]:
        tr(x, y, s)
        seg("52ffce97", 0, (0, 0), (6, 2, 8, 7, 5, 14), (1, 10))
        back()


def receive(n, grip, head, b):
    level = S(n, 62, 75) - 0.55 * S(n, 79, 98)
    x, y, t, z = 63, 5 - 2 * level, 13 - 0.55 * head - 3 * level, 0.96
    im, crop, _ = trial3.layer(0, level, CRADLE, phone_only=True)
    tr(x, y, z, r=t)
    seg("73301a34", 0, (-14, -29), (-25, 7), (-25, 58), (-12, 76), (13, 72), (20, -15))
    show(im, *crop)
    # Pose origin = centre of the handset. Account for the varying projected width.
    w = 0.5 * (1 - 0.06 * level)
    tr(0, 18, w, 0.5, r=-12.3)
    tr(-501, -400)
    palm(level)
    back()
    back()
    back()
    # Attach the cuff in the same coordinate system as the palm.
    a = math.radians(-12.3)
    dx = 25 * w * cos(a) - 92 * sin(a)
    dy = 18 + 25 * w * sin(a) + 92 * cos(a)
    a = math.radians(t)
    return x + z * (dx * cos(a) - dy * sin(a)), y + z * (dx * sin(a) + dy * cos(a))


def frame(n):
    return trial3.render(n, 1, sys.modules[__name__])


if __name__ == "__main__":
    trial3.init()
    if "preview" in sys.argv:
        dest = Path(os.environ["DUET"])
        fs = [frame(n) for n in (42, 65, 79, 96, 113)]
        cv2.imwrite(
            str(dest / "poses.jpg"),
            np.hstack(
                [cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA) for f in fs]
            ),
            [1, 97],
        )
        for i, f in enumerate(fs):
            cv2.imwrite(str(dest / f"p{i}.jpg"), f[475:1050, 364:888], [1, 99])
    else:
        trial3.encode(frame, "Vadim-Receiver.mp4")
