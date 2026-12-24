"""The missing architectural project slides away. The real loan signature remains."""

from lens import *
from bank import contract
from ledger import grid, label, G, B


@lru_cache(10)
def stock(k):
    im = Image.new("RGB", (1400, 1880), "#e0dbcf")
    d = ImageDraw.Draw(im)
    if k in ["contract", "marked"]:
        im = contract(351, k == "marked")
    elif k == "cover":
        im = grid().resize(im.size)
        d = ImageDraw.Draw(im)
        label(d, 258, "РАЙ МИЛЛИОНЕРОВ", 56, G, 700, spacing=5)
        label(d, 377, "АРХИТЕКТУРНЫЙ", 51, B, 700, spacing=4)
        label(d, 503, "ПРОЕКТ", 123, "#ffffff", 700, 700, "Unbounded")
        d.rectangle((116, 640, 1284, 1550), outline=B, width=3)
        for x in [116, 1284]:
            for y in [640, 1550]:
                d.line((x - 21, y, x + 21, y), B, 6)
                d.line((x, y - 21, x, y + 21), B, 6)
        d.line((116, 1550, 1284, 640), "#365564", 2)
        d.line((116, 640, 1284, 1550), "#365564", 2)
        label(d, 1689, "ЛИСТ    —     /    —", 40, G, 700, spacing=9)
    elif k == "resign":
        label(d, 265, "ДИРЕКТОРУ БАНКА", 46, "#523d38", 993, spacing=3)
        label(d, 692, "ЗАЯВЛЕНИЕ", 117, "#241f29", 700, 710)
        label(d, 830, "ОБ УВОЛЬНЕНИИ", 79, "#812639", 700, 650)
        d.line((164, 999, 1236, 999), "#967e6e", 3)
        label(d, 1215, "Прошу уволить меня", 65, "#38313a", 700)
    else:
        d.rectangle((60, 65, 1340, 1810), outline="#847d70", width=3)
        d.line((60, 464, 1340, 464), "#847d70", 3)
        label(d, 184, "РАЙ МИЛЛИОНЕРОВ", 53, "#544a49", 700, spacing=7)
        label(d, 335, "ПРОЕКТ", 111, "#161f2b", 700, 710, "Unbounded")
        label(d, 1697, "АРХИТЕКТУРНОЕ РЕШЕНИЕ", 39, "#544a49", 700, spacing=4)
    return np.array(im)[:, :, ::-1].copy()


def paper(bg, k, x, y, w, theta, p=0.04):
    h = w * 1880 / 1400
    poly = A(
        [
            [-w * 0.5 * (1 - p), -h / 2],
            [w * 0.5 * (1 - p), -h / 2],
            [w * 0.5 * (1 + p), h / 2],
            [-w * 0.5 * (1 + p), h / 2],
        ]
    ) @ A([[cos(theta), sin(theta)], [-sin(theta), cos(theta)]]) + A([x, y])
    tr = cv2.getPerspectiveTransform(
        A([[0, 0], [1399, 0], [1399, 1879], [0, 1879]]), A(poly)
    )
    shade = np.zeros((320, 180), np.uint8)
    cv2.fillConvexPoly(shade, np.int32(poly / 4 + [3, 5]), 157)
    shadow = cv2.resize(cv2.GaussianBlur(shade, (0, 0), 3.7), (720, 1280))
    bg = cv2.subtract(
        bg, cv2.multiply(bg, cv2.cvtColor(shadow, cv2.COLOR_GRAY2BGR), scale=1 / 255)
    )
    return cv2.warpPerspective(
        stock(k), tr, (720, 1280), dst=bg, borderMode=cv2.BORDER_TRANSPARENT
    )


yy, xx = np.mgrid[0:1280, 0:720].astype("f")
desk = np.array((31.0, 25.0, 24.0)) + np.exp(
    -0.000002 * ((xx - 530) ** 2 + (yy - 370) ** 2)
)[..., None] * A([8, 17, 26])


def frame(j, f):
    t = f - 1690
    a = S(t, 48 if j else 59, 87 if j else 102)
    w = 627 + (437 if j else 523) * a
    bg = paper(
        desk.astype("uint8"),
        "marked" if t >= 80 else "contract",
        367 + 175 * a,
        635 - 530 * a,
        w,
        -0.09 + 0.112 * a,
    )
    if j:
        for m in range(3):
            q = S(t, 7 + 21 * m, 25 + 21 * m)
            if q < 1:
                bg = paper(
                    bg,
                    "blank",
                    371 - 846 * q,
                    640 + 66 * q,
                    598 + 54 * q,
                    0.034 + 0.026 * m - 0.53 * q,
                )
                if q > 0:
                    x = int(685 - q * 793)
                    if x > 0:
                        cv2.line(
                            bg,
                            (x, 239),
                            (x + 34, 1080),
                            (220, 229, 232),
                            3,
                            cv2.LINE_AA,
                        )
        v = S(t, 84, 108)
        if v > 0:
            bg = paper(
                bg, "resign", 344 + 12 * v, 2111 - 1280 * v, 790, 0.11 - 0.15 * v
            )
    else:
        q = S(t, 63, 82)
        if q < 1:
            bg = paper(
                bg,
                "cover",
                363 + 80 * q,
                647 - 1402 * q,
                613 + 63 * S(t, 0, 58),
                0.074 - 0.12 * S(t, 0, 58) + 0.18 * q,
            )
        if 42 < t < 73:
            im = Image.fromarray(bg[:, :, ::-1])
            d = ImageDraw.Draw(im)
            u = S(t, 42, 49)
            y = 736 - 1290 * q
            d.rounded_rectangle((62, y - 62, 658, y + 62), 11, fill="#a0202f")
            type_at(d, (360, y), "НЕ ЗАКАЗАН", 60, "#fff9e9", 780, "Unbounded", 1)
            bg = cv2.addWeighted(bg, 1 - u, np.asarray(im)[:, :, ::-1], u, 0)
    light = 0.68 + 0.29 * np.exp(
        -(((xx - yy * 0.39 - 80 - 112 * sin(t * 0.036)) / 421) ** 2)
    )
    return np.uint8(bg * light[..., None])


if __name__ == "__main__":
    for j in range(2):
        if "test" in sys.argv:
            for f in [1701, 1740, 1768, 1773, 1799]:
                save("end" + str(j), f, frame(j, f))
        else:
            w = Writer(f"end{j}")
            for f in range(1690, 1800):
                w.put(frame(j, f))
            w.finish()
