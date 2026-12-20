"""Original office cast. World positions in metres, ink coordinates relative to the eyes."""

from pathlib import Path
import sys

root_dir = Path(__file__).resolve().parents[1]
for directory in ("pulse", "vault", "axis", "facet"):
    folder = str(root_dir / directory)
    if folder not in sys.path:
        sys.path.append(folder)
from design import *
import design as D


def wash(x, y, w, h, color, strength):
    """Soft light on a plane, with the hard contours kept in ink."""
    tr(x, y, 1, 0, h / w)
    shader = sk.GradientShader.MakeRadial(
        (0, 0), w, [col(tint(color, strength * k)) for k in (1, 0.72, 0.24, 0)]
    )
    el(0, 0, w, w, shader)
    pop()


def ear(x, y, s, rim):
    tr(x, y, s, -8 * s, 1)
    path(
        gr(-7, 0, 14, 8, "693c3c", "be7159", "e9ad83"),
        (-9, -17),
        (3, -33, 19, -21, 13, 0),
        (11, 15, 4, 26, -6, 19),
    )
    ln(rim, 1.6, (0, -21), (11, -26, 18, -15, 11, 6))
    path("904932", (-2, -11), (8, -21, 12, -10, 5, 0), (3, 13, -2, 13, -5, 7))
    ln("df946e", 2, (6, -11), (2, -7, 7, -4, -1, 1))
    pop()


def lid(x, y, w, b, gaze, open_, col, angle, high=0, age=False, down=0):
    tr(x, y, 1, angle)
    wash(0, -5, w * 1.6, 18, "512834", 0.62)
    wash(1, 6, w * 1.37, 9, "723944", 0.36)
    t = 3.95 * max(0, open_)
    z = (1 - open_) * 3
    if t > 0.35:
        eye = sk.Path()
        eye.moveTo(-w, z)
        eye.cubicTo(-0.45 * w, z - 1.6 * t, 0.46 * w, z - 1.44 * t, w, z - 0.32 * t)
        eye.cubicTo(0.35 * w, z + 1.23 * t, -0.34 * w, z + 1.1 * t, -w, z)
        D.c.save()
        D.c.clipPath(eye, doAntiAlias=True)
        rect(-w, -9, 2 * w, 18, gr(0, -5, 0, 4, "875c56", "ead7bb", "fff4d8"))
        D.c.translate(0, 2.95 * down)
        p = gaze * w * 0.41
        el(p, -0.63, 4.55, 4.8, gr(0, -3, 0, 4, "14131e", col, "ab9981"))
        el(p, -0.9, 2.62, 2.98, "14141d")
        el(p - 1.6, -2, 1.22, 1.07, "fffdf4")
        pop()
    ln(
        "38222a",
        2.22,
        (-w, z),
        (-0.45 * w, z - 1.6 * t, 0.46 * w, z - 1.44 * t, w, z - 0.32 * t),
    )
    ln("9f653e39", 1.15, (-w + 2, -2), (-2, -4 - 10 * open_, w, -3))
    ln("a7734134", 1.2, (-w + 1, z + 1), (0, z + t * 1.52, w, z))
    ln("9cffe2ac", 1.22, (-w + 4, 6), (0, 8, w - 1, 2))
    if age:
        ln("9b78443c", 1.26, (-w, 5), (-1, 12, w + 2, 4))
    tr(0, -high + 1, 1 if x > 0 else -1, 0, 1)
    path(
        b,
        (-w - 2, -9),
        (-0.32 * w, -12, 0.34 * w, -16, w + 6, -10),
        (0.83 * w, -19, 0.29 * w, -19, -w, -15),
        (-w - 2, -12),
    )
    ln(tint(b, 0.67), 0.87, (-w, -16), (0.3 * w, -21, w, -14))
    pop()
    pop()


def coiffure(chief, t):
    # Broken silhouette, receding corners and a different part for each man.
    if chief:
        path(
            gr(-58, -68, 58, -6, "fff2d6", "c4beb6", "757584", "393442"),
            (-61, 1),
            (-73, -39, -67, -70, -52, -76),
            (-56, -70),
            (-42, -93, -17, -103, 10, -103),
            (0, -106),
            (45, -105, 68, -90, 69, -55),
            (73, -61),
            (71, -25, 60, 8),
            (53, 13),
            (49, -28, 43, -42, 33, -47),
            (25, -43),
            (10, -67, -31, -69, -42, -51),
            (-51, -56),
            (-59, -39, -61, 1),
        )
        path(
            "73756569",
            (64, -73),
            (62, -32, 58, -16, 53, 7),
            (48, -43, 32, -53, 18, -57),
            (35, -56, 50, -51, 55, -32),
            (51, -60),
        )
        for j in range(13):
            ln(
                tint("fff4db", 0.62 - j * 0.037),
                1.25,
                (-51 + j * 1.6, -71 + j * 0.9),
                (-19, -112 + j * 3, 45, -112 + j * 2, 62, -75 + j * 1.6),
            )
        for j in range(6):
            ln(
                "6af7dfb4",
                1.07,
                (28 + j * 4, -53 - j * 3),
                (52 + j * 3, -36, 53 + j * 1.5, -11),
            )
        ln("f7dfae", 2, (-65, -25), (-68, -69, -41, -87))
    else:
        path(
            gr(-60, -90, 35, -11, "6f4a3c", "39282a", "171722", "0c1320"),
            (-56, -4),
            (-65, -14, -65, -43, -58, -58),
            (-65, -51),
            (-61, -76, -46, -80),
            (-59, -79),
            (-42, -97, -26, -95, -16, -98),
            (-26, -100),
            (-3, -109, 22, -104, 36, -95),
            (32, -100),
            (52, -94, 64, -72, 62, -64),
            (67, -69),
            (70, -42, 61, -6, 51, 13),
            (46, 10),
            (44, -17, 40, -37, 32, -47),
            (26, -46),
            (23, -58),
            (0, -63, -19, -53, -40, -55),
            (-30, -58),
            (-52, -58, -55, -33, -56, -4),
        )
        for j in range(11):
            ln(
                tint("d7a47a", 0.09 + 0.019 * j),
                1.1,
                (-56 + j * 1.9, -56 - j * 2.7),
                (-37, -83 - j * 2, 5, -58 - j * 4, 32, -79 - j * 1.2),
            )
        for j in range(7):
            ln(
                "405e514f",
                1.4,
                (35 + 2 * j, -56 - j * 3),
                (53 + j * 2, -45 - j * 3, 50 + j, -11 - j),
            )
        ln("ffcd86", 1.6, (-62, -32), (-61, -64, -49, -81))
        ln("e9ab6a", 1.4, (-55, -81), (-25, -100, -15, -95, 2, -99))


def portrait(yaw, gaze, blink, smile, talk, chief, down=0):
    t = min(0.86, max(-0.82, yaw))
    f = -5 - 17 * t
    jaw = f * 0.71
    k = 6 * talk
    tr(0, 0, 1.135 if chief else 1, 0, 1.01 if chief else 1)
    ear(-58 - t * 5, 6, -1, "e59767")
    ear(57 - 7 * t, 7, 1, "ffd798")
    shape = [(-59, -12), (-61, -77, -30, -90, 9, -86), (53, -82, 64, -48, 59, 1)]
    if chief:
        shape += [
            (64, 39, 51, 62, 32, 74),
            (14, 87, jaw - 10, 90, jaw - 24, 82 + k),
            (-54, 74, -63, 43, -59, -12),
        ]
    else:
        shape += [
            (53, 33, 49, 49, 42, 55),
            (jaw + 19, 83 + k),
            (jaw + 9, 86 + k, jaw - 12, 86 + k, jaw - 20, 81 + k),
            (-51 - 3 * t, 55),
            (-59, 21),
            (-59, -12),
        ]
    path("341f26", *shape, w=3.0)
    path(gr(-57, -29, 56, -3, "ffe3b8", "f1bb8f", "db906c", "a75846", "5e333b"), *shape)
    wash(-14, -38, 42, 33, "ffdb9c", 0.62)
    wash(37, -16, 19, 42, "5d2431", 0.4)
    wash(f + 27, 15, 28, 14, "ffc888", 0.68)
    wash(f + 26, 29, 25, 14, "97352d", 0.33)
    wash(f - 28, 19, 15, 12, "ffd6a2", 0.56)
    path(
        "40482533", (53, -23), (41, 7), (27, 27), (34, 46), (12, 76), (42, 54), (53, 32)
    )
    if not chief:
        path(
            gr(0, 30, 4, 87, "00533f3f", "7045363d", "a1262636"),
            (-54, 23),
            (-31, 43),
            (f, 39),
            (19, 45),
            (47, 20),
            (41, 54),
            (jaw + 18, 82 + k),
            (jaw - 12, 86 + k),
            (jaw - 21, 79 + k),
            (-51 - 3 * t, 54),
        )
        rng = random.Random(93)
        for j in range(235):
            x, y = rng.uniform(-50, 44), rng.uniform(34, 84)
            if (abs(x - f) < 21 and y < 62) or y > 83 - 0.74 * abs(x - jaw):
                continue
            ln("544c3534", 0.9, (x, y + k * 0.5), (x + 0.7, y - 1.6 + k * 0.5))
    else:
        for j in range(2):
            ln(
                "78652e2b",
                1.25,
                (f - 29, -31 - j * 7),
                (f - 10, -27 - j * 7, f + 5, -36 - j * 7, f + 27, -32 - j * 7),
            )
        ln("805f3333", 1.6, (-26, 73), (1, 84, 21, 71))
        ln("8e743432", 1.4, (f + 16, 27), (f + 27, 31, f + 30, 52))
        ln("83ffcb89", 1.35, (f + 18, 27), (f + 29, 31, f + 32, 52))
    wash(jaw, 70, 23, 11, "fad5a5", 0.53)
    coiffure(chief, t)
    for side in (-1, 1):
        x = f + side * 25.8 + (5 * t if side < 0 else 1.5 * t)
        lid(
            x,
            0,
            12.5 + side * (0.7 + 1.6 * t),
            "53403b" if chief else "2c1c23",
            gaze,
            (0.82 if chief else 0.95) * (1 - blink) * (1 - 0.24 * down),
            "51605b" if chief else "63422f",
            -side * (2 if chief else 4),
            (0 if chief else 1.6) + smile * (2 + side),
            chief,
            down,
        )
        if chief:
            ln("94652a26", 1.02, (x + side * 12, 2), (x + side * 18, 6))
    tr(f, 0)
    # Continuous bridge. The nasal tip leads the chin on a turn.
    x = -5 - 6 * t
    wash(0, 27, 17, 10, "703234", 0.51)
    path(
        gr(x, 8, 10, 5, "f0b37e", "b46248", "00944934"),
        (-3, -9),
        (x - 4, 23),
        (x, 30),
        (10, 28),
        (5, 17),
        (1, -7),
    )
    path(
        gr(0, -6, 0, 25, "00ffdda1", "e6ffe2ab"),
        (-4, -7),
        (x - 6, 23),
        (x + 2, 25),
        (-1, 15),
    )
    ln("954b38", 1.35, (x - 5, 25), (x + 1, 31, 0, 29, 4, 27))
    path("652e2a", (0, 28), (3, 24, 7, 24, 9, 27))
    ln("a3553e", 1.1, (9, 21), (14, 27, 9, 28))
    ln("87ffd69f", 1.3, (-2, 32), (-3, 38))
    pop()
    tr(f + 1, 47 if not chief else 48, 1, 0)
    u = 2.3 if chief else -4 * smile
    wash(2, 6, 26, 13, "743533", 0.41)
    path(
        "9a5041",
        (-22, u),
        (-6, -4, -4, -3, 0, -2),
        (6, -4, 12, 0, 22, u),
        (6, 9 + k, -9, 10 + k, -22, u),
    )
    path(
        "461e22",
        (-22, u),
        (-10, 0, -7, 0, 0, 0.7),
        (12, 0, 22, u),
        (8, 2.4 + k, -11, 2 + k, -22, u),
    )
    ln("542329", 1.4, (-22, u), (-13, 0, -6, 0, 0, 0.7), (11, 0, 22, u))
    ln("ec9f7d", 1.65, (-8, 5 + k), (1, 6 + k, 8, 4 + k))
    ln("95624a", 1.7, (-10, 13 + k), (0, 11 + k, 9, 13 + k))
    pop()
    ln("ffe2aa", 1.9, (-59, -11), (-60, 14, -56, 37, -51, 49))
    pop()


def costume(
    role, i, roll, yaw, smile=0, blink=0, gaze=0, talk=0, bend=0, active=False, down=0
):
    host = role == "misha"
    chief = role == "chief"
    jacket = (
        ("f7fbef", "c4d6d5", "88a9bb", "47647a")
        if host
        else (
            ("726776", "373442", "221f2e", "110f19")
            if chief
            else ("557698", "25334b", "121f33", "0c1221")
        )
    )
    a, b, c, d = jacket
    w = 1.12 if chief else (1.043 if host else 0.984)
    # Counter-rotation of shoulders and head; jacket has its own breathing cycle.
    tr(-bend * 17, 82, w, roll * 0.25, 1)
    if active:
        # Keep the jacket hem and both trouser legs behind the desk even as he stands.
        for side in (-1, 1):
            tr(0, 0, side, 0, 1)
            path(
                gr(2, 472, 150, 510, d, b, c, d),
                (-3, 371),
                (147, 382),
                (159, 690),
                (142, 798),
                (16, 798),
                (9, 548),
                (-6, 462),
            )
            ln(tint(a, 0.26), 1.7, (74, 446), (67, 612), (83, 719))
            pop()
    path(
        gr(-131, -5, 130, 148, a, b, c, d),
        (0, -28),
        (-60, -7),
        (-139, 32),
        (-186, 46, -194, 56, -198, 115),
        (-172 if active else -212, 210),
        (-174, 458),
        (177, 456),
        (172 if active else 203, 169),
        (183, 56),
        (150, 34),
        (60, -7),
    )
    if active:
        # Split tails and a welt pocket on either side of the button stand.
        path(
            gr(-94, 301, 143, 424, c, d, c),
            (-175, 405),
            (-174, 458),
            (-54, 464),
            (-23, 456, 0, 428, 3, 382),
            (17, 453, 39, 459, 76, 463),
            (177, 456),
            (174, 374),
            (152, 416),
            (129, 439),
            (30, 428),
            (0, 322),
            (-56, 436),
        )
        path(tint(b, 0.40), (-163, 149), (-105, 220), (-40, 302), (-151, 234))
        ln(
            tint(a, 0.26),
            1.65,
            (3, 232),
            (-14, 313),
            (-12, 408),
            (-32, 448),
            (-68, 456),
        )
        for y in (269, 337):
            el(-5, y, 8, 7, d)
            el(-6, y - 1, 6.7, 5.6, gr(-7, y - 7, -3, y + 3, a, c, d))
            ln(tint(a, 0.37), 1.4, (2, y), (20, y))
        for x in (-142, 70):
            rect(x, 326, 77, 24, d, 3)
            rect(x, 323, 77, 22, gr(x, 319, x + 5, 343, b, c), 3)
            ln(tint(a, 0.52), 1.5, (x, 323), (x + 77, 323))
    for sign in (-1, 1):
        tr(0, 0, sign, 0, 1)
        if not active:
            path(
                gr(140, 90, 201, 101, b, c, d),
                (162, 42),
                (197, 48, 191, 97, 208, 147),
                (223, 275),
                (209, 433),
                (140, 428),
                (152, 197),
                (137, 119),
            )
            path(
                tint(d, 0.59),
                (148, 119),
                (159, 164),
                (147, 210),
                (123, 245),
                (148, 181),
            )
            ln(tint(a, 0.43), 1.4, (150, 35), (180, 41, 188, 61, 195, 102))
        if not host:
            for j in range(10):
                x = 60 + j * 10
                ln(tint(a, 0.087), 0.83, (x, 39), (x - 25, 260))
            path(
                gr(64, 22, 18, 192, a, b, c),
                (53, -6),
                (117, 31),
                (94, 55),
                (119, 53),
                (10, 242),
                (31, 101),
            )
            ln(tint(a, 0.72), 1.7, (95, 55), (119, 53), (17, 231))
            path(d, (58, 2), (96, 52), (89, 58), (114, 60), (11, 235))
        else:
            path(
                tint(c, 0.6),
                (48, 101),
                (93, 137),
                (132, 132),
                (119, 158),
                (133, 207),
                (103, 183),
            )
            ln("d2eded", 2, (105, 21), (154, 35), (175, 56))
        pop()
    # Continuous collar stand behind the neck and cast shadow under the chin.
    path(
        gr(-57, -6, 39, 80, "b6c1bd", "f0e9d8", "b0bec3"),
        (-67, 15),
        (-46, -27),
        (36, -26),
        (65, 16),
        (5, 222 if not host else 156),
    )
    depth = 74 if host else 32
    path(
        gr(-45, 0, 45, 19, "8b4c42", "b76f55", "e8a77a", "b16c51"),
        (-43, -60),
        (40, -57),
        (44, 9),
        (0, depth + 6),
        (-49, 8),
    )
    path(
        gr(2, -28, 3, depth, "562d2c", "b2683432", "00693432"),
        (-43, -43),
        (40, -45),
        (43, 2),
        (4, depth),
        (-43, 6),
    )
    ln("64ffd492", 1.3, (36, -10), (26, 16, 5, depth - 7))
    if not host:
        tie = "8f302b" if chief else "234f70"
        path(
            gr(-13, 50, 12, 53, "100f19", tie, "130f1a"),
            (-8, 56),
            (4, 56),
            (16, 192),
            (5, 226),
            (-12, 184),
        )
        path(
            gr(-18, 37, 11, 56, tie, "462620" if chief else "14233e"),
            (-21, 38),
            (0, 33),
            (15, 39),
            (4, 62),
            (-9, 62),
        )
        path("68575867", (-57, -4), (-4, 39), (-30, 73), (-66, 19))
        path("6350515e", (45, -3), (-3, 38), (24, 75), (66, 16))
        path(
            gr(-58, -9, -18, 53, "b8b2a7", "fff9ea", "e0d9ce"),
            (-47, -17),
            (-18, 27, -3, 34),
            (-29, 66),
            (-66, 9),
        )
        path(
            gr(39, -15, 21, 64, "a39e9a", "eee9dc", "cdcac0"),
            (42, -17),
            (30, 14, -3, 34),
            (23, 65),
            (65, 9),
        )
        ln("faf4ed", 1.5, (43, -13), (63, 9), (23, 64))
        ln("67ffebae", 1.4, (-15, 43), (-9, 54))
        path("ecece0", (84, 137), (130, 123), (130, 132))
        ln("6b6b72", 2, (76, 139), (134, 131))
        if chief:
            for j in range(6):
                ln("cea965", 1.45, (-9, 92 + j * 15), (4, 84 + j * 15))
    else:
        path(
            gr(-60, -10, -20, 84, "fffff0", "98c5d3"),
            (-50, -14),
            (-4, 79),
            (-64, 49),
            (-84, 63),
            (-69, 6),
        )
        path(
            gr(45, 0, 26, 68, "afc4ce", "fffef5", "ccdadb"),
            (46, -13),
            (69, 29),
            (73, 84),
            (40, 62),
            (-4, 79),
        )
        ln("7e9ca4", 1.53, (-4, 79), (-16, 183), (-10, 235))
        for j in range(3):
            el(-6, 128 + j * 43, 4, 4, "e0ebdf")
        ln("effaf4", 2, (60, 143), (124, 141))
        for sign in (-1, 1):
            tr(0, 0, sign, 0, 1)
            path("2380a1ae", (40, 112), (99, 64), (87, 82))
            path(
                "33557488",
                (157, 141),
                (174, 79),
                (162, 163),
                (206, 185),
                (170, 176),
                (146, 204),
            )
            ln("85112f38", 1, (157, 65), (143, 131, 150, 184))
            pop()
    pop()
    tr(-bend * 11, 1 + 8 * bend + 1.4 * sin(i * 0.13), 1.06, roll, 1.04)
    if host:
        from cast import misha_head

        misha_head(yaw, gaze, blink, smile, talk)
    elif chief:
        tr(0, 0, -1, 0, 1)
        portrait(yaw, -gaze, blink, smile, talk, True, down)
        pop()
    else:
        portrait(yaw, gaze, blink, smile, talk, False, down)
    pop()


class Ink:
    """Premultiplied Skia ink at the seat, depth tested against physical furniture."""

    def __init__(self):
        self.p = ctx.program(
            vertex_shader="""#version 330
        uniform mat4 vp;uniform vec3 origin;uniform float scale,yaw;
        out vec2 tc;
        void main(){
            tc=vec2(gl_VertexID%2,gl_VertexID/2);
            vec2 pt=(tc-vec2(.5,.171875))*vec2(512.,1024.)*scale;
            gl_Position=vp*vec4(origin+vec3(cos(yaw)*pt.x,-pt.y,-sin(yaw)*pt.x),1.);
        }""",
            fragment_shader="""#version 330
        uniform sampler2D face;in vec2 tc;out vec4 color;
        void main(){
           vec4 c=texture(face,tc);if(c.a<.42) discard;
           color=vec4(c.bgr/c.a,1./gl_FragCoord.w);
        }""",
        )
        self.tex = ctx.texture((1024, 2048), 4)
        self.p["face"].value = 4
        self.v = ctx.vertex_array(self.p, [])
        self.vao = self

        class Empty:
            def render(self):
                pass

        self.mask = Empty()

    def render(self):
        self.tex.use(4)
        self.p["vp"].write(main["vp"].read())
        self.v.render(gl.TRIANGLE_STRIP, vertices=4)

    def place(self, pt, scale, angle, *args):
        buf = np.zeros((2048, 1024, 4), "uint8")
        previous = getattr(D, "c", None)
        D.c = sk.Canvas(buf)
        D.c.scale(2, 2)
        D.c.translate(256, 176)
        costume(*args)
        D.c.flush()
        D.c = previous
        self.tex.write(buf)
        self.tex.build_mipmaps()
        self.p["origin"].value = tuple(pt)
        self.p["scale"].value = scale
        self.p["yaw"].value = angle
        queue.append((self, (0, 0, 0), I))


player = Ink()


def place(
    pt,
    scale,
    angle,
    role,
    i,
    roll=0,
    yaw=0,
    smile=0,
    blink=0,
    gaze=0,
    talk=0,
    bend=0,
    active=False,
    down=0,
):
    """Queue one actor between begin() and finish(). pt is the eye line in metres.
    For Max use role="max" and scale=.00134. roll in degrees, angle in radians.
    active=True omits baked sleeves for a separate projected arm pass. down=1
    lowers the pupils. Leave both at zero for the standalone seated portrait.
    """
    player.place(
        pt,
        scale,
        angle,
        role,
        i,
        roll,
        yaw,
        smile,
        blink,
        gaze,
        talk,
        bend,
        active,
        down,
    )


def wristwatch(t):
    # Polished case, chamfer, winding crown and dark leather.
    rect(-29, -6, 58, 18, gr(-29, 0, 29, 0, "180f18", "643830", "170f1b"), 5)
    for y in (-4, 9):
        ln("ab8155", 0.65, (-25, y), (24, y))
    for x in (-17, 12):
        rect(x, -8, 5, 21, gr(x, 0, x + 5, 0, "915330", "ffe6a3", "926341"), 1.1)
    rect(-1, -14, 5, 6, "eabe7a", 1)
    el(0, 4, 15, 14, "48242a")
    el(0, 2, 15, 14, gr(-11, -9, 10, 14, "fffcd4", "ad6430", "ffe6ac", "8f4f28"))
    el(0, 2, 12.5, 11.8, "261e26")
    el(0, 2, 11.6, 11, gr(-8, -8, 4, 11, "385865", "1a2c39", "0d1122"))
    for j in range(12):
        tr(0, 2, 1, j * 30, 0.94)
        ln("ffe6ae", 1 if j % 3 == 0 else 0.7, (0, 8.4), (0, 10.6))
        pop()
    ln("fff5cb", 1.3, (-5, -2), (0, 2), (7, -4))
    a = t * pi / 900
    ln("ef7744", 0.7, (0, 2), (9 * cos(a), 2 + 9 * sin(a)))
    el(0, 2, 1.3, 1.3, "fff8bd")
    ln("fffbd3", 1.35, (-14, -1), (-12, -10, -4, -11))
    glow(-10, -8, 10, "ffba67", 0.38 + 0.53 * hit(t, 589, 3))


def hand(t, fold=0, pinch=0):
    # Local +y runs towards the fingertips. Thumb is on the radial side.
    k = fold
    silhouette = [
        (-23, -10),
        (-23, 9, -35, 16, -38, 30),
        (-41, 40, -49, 48 - k * 5, -43, 53 - k * 5),
        (-37, 57 - k * 5, -30, 49 - k * 6, -25, 43 - k * 7),
        (-26, 58 - k * 11, -29, 72 - k * 17, -23, 76 - k * 17),
        (-19, 79 - k * 17, -14, 77 - k * 17, -12, 71 - k * 17),
        (-11, 80 - k * 17, -7, 84 - k * 17, -2, 83 - k * 17),
        (4, 83 - k * 17, 6, 79 - k * 17, 6, 74 - k * 17),
        (10, 80 - k * 17, 18, 78 - k * 17, 20, 71 - k * 17),
        (21, 66 - k * 13),
        (26, 71 - k * 13, 33, 68 - k * 13, 33, 63 - k * 13),
        (33, 49 - k * 6, 33, 29, 23, -9),
    ]
    if pinch:
        for j, pt in enumerate(
            [
                (-23, 9, -29, 16, -32, 24),
                (-35, 31, -31, 39, -24, 42),
                (-21, 45, -19, 42, -17, 39),
                (-18, 48, -23, 54, -18, 59),
            ]
        ):
            silhouette[1 + j] = tuple(mix(silhouette[1 + j], pt, pinch))
    path("4f2b2c", *silhouette, w=2.1)
    path(
        gr(-41, 25, 33, 22, "a35740", "e6a077", "f0b384", "cc7b5c", "8f4d43"),
        *silhouette
    )
    path(
        "5669322f",
        (-22, 2),
        (-7, 7),
        (-19, 28),
        (-25, 43 - k * 7),
        (-37 + 13 * pinch, 52 - k * 5 - 6 * pinch),
        (-30 + 6 * pinch, 34),
    )
    path("44ffe3a3", (-12, 10), (10, 5), (21, 26), (4, 33), (-19, 30))
    ln(
        "814236",
        1.2,
        (-31 + 6 * pinch, 34),
        (-26 + 5 * pinch, 34, -23 + 4 * pinch, 39, -25 + 6 * pinch, 45 - k * 7),
    )
    ln("ffd89e", 1.7, (-22, 6), (-26, 13, -34 + 3 * pinch, 19, -37 + 5 * pinch, 31))
    for x, y, dx in [(-12, 71, -1), (6, 74, -2), (21, 66, -4)]:
        ln(
            "774238",
            1.45,
            (x, y - k * 17),
            (x + dx, y - 14 - k * 14, x + dx, 35 - k * 4),
        )
        ln("7affe2a2", 1.15, (x + 2, y - k * 17), (x + dx + 2, 46 - k * 8))
    for x, y in [(-20, 76), (-3, 82), (13, 77), (27, 67)]:
        y -= k * (17 if x < 23 else 13)
        ln("95864c39", 1.1, (x - 4, y - 18), (x - 1, y - 20, x + 3, y - 19))
        ln("bbffd996", 1.2, (x - 4, y - 21), (x + 1, y - 23))
        path(
            "87ecad8a",
            (x - 4, y - 4),
            (x - 4, y - 13, x + 4, y - 12, x + 4, y - 4),
            (x, y - 1, x - 4, y - 4),
        )
        ln("a6ffdfad", 1, (x - 3, y - 4), (x, y - 2, x + 3, y - 4))
    ln(
        "9054362b",
        1,
        (-40 + 15 * pinch, 48 - k * 5 - 5 * pinch),
        (-37 + 14 * pinch, 44 - k * 5 - 4 * pinch),
    )


def segment(a, b, ra, rb, palette, upper=False):
    # Join both sleeve halves with overlapping curved seams at the elbow.
    delta = b - a
    l = np.linalg.norm(delta)
    tr(*a, 1, math.degrees(math.atan2(delta[1], delta[0])) - 90)
    hi, mid, lo = palette
    cap = 1.28 if upper else 0.99
    path(
        gr(-ra * 1.27, 0, ra * 0.9, 0, hi, mid, lo),
        (-ra, 0),
        (-ra, -cap * ra, ra, -cap * ra, ra, 0),
        (ra, 0.35 * l, rb + 3, 0.52 * l, rb, l),
        (rb, l + rb, -rb, l + rb, -rb, l),
        (-rb, 0.58 * l, -ra - 3, 0.29 * l, -ra, 0),
    )
    ln(tint(lo, 0.74), 1.55, (ra, 0), (ra, 0.35 * l, rb + 3, 0.52 * l, rb, l))
    if upper:
        path(
            tint(lo, 0.34),
            (ra * 0.88, 0.04 * l),
            (ra * 0.42, 0.23 * l),
            (ra * 0.04, 0.48 * l),
            (ra * 0.54, 0.34 * l),
            (rb * 0.9, 0.76 * l),
        )
        ln(
            tint(hi, 0.44),
            1.35,
            (-ra * 0.78, -ra * 0.49),
            (-ra * 0.39, -ra * 1.06, ra * 0.74, -ra * 0.93, ra * 0.95, -ra * 0.27),
        )
        ln(
            tint(lo, 0.52),
            1.57,
            (-ra * 0.7, l * 0.53),
            (-ra * 0.47, l * 0.61, ra * 0.42, l * 0.73),
        )
        path(tint(lo, 0.48), (-rb, 0.74 * l), (rb * 0.63, 0.82 * l), (-rb, 0.79 * l))
    else:
        for j in range(3):
            el(
                rb * 0.6,
                l * (0.45 + j * 0.137),
                rb * 0.095,
                rb * 0.103,
                tint(lo, E(l, ra, 2 * ra)),
            )
            el(
                rb * 0.57,
                l * (0.45 + j * 0.137),
                rb * 0.064,
                rb * 0.057,
                tint("968374", E(l, ra, 2 * ra)),
            )
        path(
            tint(lo, 0.32),
            (-ra, 0),
            (-ra * 0.2, -ra * 0.68),
            (ra * 0.5, -ra * 0.24),
            (-ra * 0.29, -ra * 0.42),
        )
    ln(
        tint(hi, 0.92),
        1.75,
        (-ra * 0.83, -ra * 0.3),
        (-ra * 0.87, l * 0.4, -rb * 0.85, l * 0.97),
    )
    path(
        tint(lo, 0.51),
        (rb, l * 0.68),
        (rb * 0.05, l * 0.85),
        (rb * 0.63, l * 0.8),
        (rb, l * 0.91),
    )
    ln(
        tint(hi, 0.54),
        1.4,
        (-rb * 0.97, l * 0.79),
        (-rb * 0.29, l * 0.73, rb * 0.21, l * 0.81),
    )
    pop()


def arm(
    shoulder,
    elbow,
    wrist,
    tip,
    r,
    side,
    t,
    style="max",
    watch=False,
    fold=0,
    upper=True,
):
    colors = {
        "chief": ("625766", "342f40", "171622"),
        "max": ("486583", "263651", "101b30"),
        "review": ("3b575e", "212f39", "101922"),
    }[style]
    if upper:
        segment(shoulder, elbow, 52 * r, 40 * r, colors, True)
    v = tip - wrist
    length = np.linalg.norm(v)
    angle = math.degrees(math.atan2(v[1], v[0])) - 90
    n = v / max(length, 0.01)
    cuff = wrist - n * 19 * r
    if upper:
        wash(*elbow, 45 * r, 32 * r, "0e0b13", 0.41)
    segment(elbow, cuff, 39 * r, 34 * r, colors)
    tr(*wrist, r * side, angle, r)
    path(
        gr(-32, 0, 34, 0, *colors),
        (-34, -21),
        (-29, -36, 27, -34, 34, -20),
        (32, -15),
        (6, -9, -30, -12, -34, -16),
    )
    path(
        gr(-29, -13, 28, -14, "a5b1bf", "fff6e2", "d5dce1", "71788d"),
        (-30, -18),
        (4, -13, 30, -18),
        (28, -5),
        (11, 0, -13, 0, -28, -5),
    )
    ln("ffeed3", 1.35, (-27, -5), (-1, 0, 27, -5))
    el(21, -10, 3.8, 3.2, "744632")
    el(20, -11, 2.7, 2.4, "ffe0a6")
    tr(0, 0, 1, 0, max(0.52, length / ((83 - 17 * fold) * r)))
    hand(t, fold, E(fold, 0.72, 0.99) if style == "max" and side < 0 else 0)
    pop()
    if watch:
        wristwatch(t)
    pop()
