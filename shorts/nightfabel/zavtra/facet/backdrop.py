from design import *
from functools import lru_cache

# One woodcut for both projections. Keep the sun, summit and lettering
# within the narrow vertical crop where the camera changes coordinate systems.
WALL_H = 3.825
CROP = 0.91
MATCH = 1103
FOV = 50


@lru_cache(None)
def screen():
    pic = Image.new("RGB", (1536, 864))
    d = ImageDraw.Draw(pic)
    for y in range(864):
        d.line((0, y, 1536, y), tuple(map(int, mix([9, 22, 39], [80, 146, 148], y / 660))))
    d.ellipse((604, 96, 974, 466), "#ea593d")
    for x, y, w in [(360, 232, 382), (914, 300, 382), (173, 172, 210), (995, 160, 272)]:
        for j in range(3):
            u = x - j * 38
            d.rounded_rectangle((u, y + j * 14, u + w, y + j * 14 + 5), 2, fill="#edb472")
    # Snow ridge, shadow slopes and bands of receding hills.
    d.polygon(
        [
            (76, 581),
            (498, 422),
            (727, 264),
            (803, 264),
            (1000, 413),
            (1492, 559),
            (1536, 864),
            (0, 864),
        ],
        "#16263c",
    )
    d.polygon(
        [(82, 580), (496, 421), (727, 264), (791, 264), (712, 389), (489, 504), (578, 443)],
        "#476b78",
    )
    d.polygon(
        [
            (569, 373),
            (726, 263),
            (805, 263),
            (952, 379),
            (846, 331),
            (851, 359),
            (793, 310),
            (746, 376),
            (759, 326),
            (683, 391),
            (719, 334),
            (621, 390),
            (664, 340),
        ],
        "#ffdfad",
    )
    for j, c in enumerate(["#964938", "#196169", "#103441", "#0c1e30"]):
        wave = [
            (x, int(450 + 31 * j + 38 * cos(x * 0.006 + j * 1.52) + 21 * sin(x * 0.013 + j)))
            for x in range(1537)
        ]
        d.polygon(wave + [(1536, 864), (0, 864)], c)
        for k in range(4):
            d.line(
                [(x, y + 9 * k) for x, y in wave],
                "#f2bc76" if not k else "#b67d50",
                5 if not k else 1,
            )
    # Seigaiha border on the dark lower margin.
    for row in range(3):
        for x in range(-48 + row % 2 * 48, 1633, 96):
            y = 767 + row * 32
            d.ellipse((x - 48, y - 48, x + 48, y + 48), "#0c1e30")
            for r in (16, 26, 36, 46):
                d.arc((x - r, y - r, x + r, y + r), 180, 360, "#97714e", width=3)
    for j in [9, 25]:
        d.rectangle((j, j, 1535 - j, 863 - j), outline="#edbc76", width=5)
    d.text((768, 629), "VOODOO", font=font(72), fill="#ffe1aa", anchor="mm")
    return pic


@lru_cache(None)
def print_id():
    return texture(screen())


@lru_cache(None)
def art():
    o = Model()
    o.box((0, 0, -0.12), (6.97, 4.04, 0.22), "b47642", 0.06, 1)
    o.panel((0, 0, 0.002), WALL_H * 16 / 9, WALL_H, print_id(), m=5.1)
    return o
