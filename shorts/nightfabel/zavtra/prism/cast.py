"""Ink drawings for three performers. Pose origin at the bridge of the nose."""

from design import *
import design as D


def lid(x, y, w, b, gaze, open_, col, angle, high=0, age=False):
    tr(x, y, 1, angle)
    path(
        gr(0, -18, 0, 10, "905035", "00ace0ea"),
        (-w - 5, -11),
        (-3, -25, w + 6, -9),
        (w + 3, 4),
        (-w, 8),
    )
    t = 4.81 * open_
    z = (1 - open_) * 3
    if t > 0.35:
        path(
            "e6c6ab",
            (-w, z),
            (-0.28 * w, z - 1.8 * t, 0.64 * w, z - 1.27 * t, w, z),
            (w * 0.24, 1.37 * t + z, -0.53 * w, t + z, -w, z),
        )
        p = gaze * w * 0.42
        el(p, z - 0.3, min(5.2, t + 0.72), min(t * 0.92, 5.3), col)
        el(p, z - 0.4, min(3, t), min(t * 0.7, 3), "151422")
        if open_ > 0.53:
            el(p - 1.7, -1.7, 1.33, 1.11, "fffcfa")
    ln("3d2428", 2.45, (-w, z), (-w * 0.26, z - 1.7 * t, w * 0.6, z - 1.37 * t, w + 0.5, z))
    ln("a86254", 1, (-w - 2, -4), (0, -13 * open_ - 4, w - 2, -3))
    ln("fff0bd", 1.14, (-w + 4, 6), (4, 10, w, 3))
    if age:
        ln("865448", 1.3, (-w, 6), (-3, 15, w + 2, 4))
    path(
        b,
        (-w - 4, -11 - high),
        (-w / 3, -14 - high),
        (w * 0.39, -17 - high),
        (w + 6, -11 - high),
        (w + 1, -17 - high),
        (w * 0.36, -21 - high),
        (-w, -19 - high),
    )
    pop()


def lips(cx, y, z, smile, talk, older=False):
    tr(cx, y, z, 0)
    h = 9 * talk
    path(
        "92493c",
        (-23, 0),
        (-9, -4, -7, -4, -3, -2),
        (3, -5, 9, -2, 23, -6 * smile),
        (8, h + 9, -5, h + 11, -23, 0),
    )
    path(
        "461d21",
        (-24, 0),
        (-12, -1, -5, 2, 2, 0),
        (11, 0, 22, -6 * smile),
        (5, 3 + h, -11, 2 + h, -24, 0),
    )
    if talk > 0.2 or smile > 0.46:
        path(
            "fae5c4",
            (-17, 1),
            (-1, 2, 15, -3 * smile),
            (5, 2 + h * 0.41, -9, 3 + h * 0.37, -17, 1),
        )
    ln("eba085", 1.6, (-8, 5 + h * 0.68), (0, 7 + h * 0.64, 7, 4 + h * 0.6))
    ln("885041", 1.7, (-11, 14 + h * 0.61), (-1, 13 + h * 0.61, 6, 14 + h * 0.61))
    if older:
        ln("845241", 1.3, (17, -2), (23, -4, 27, 6))
    pop()


def max_head(r, gaze, blink, s):
    # Deep temples, widow's peak, a short wedge-shaped jaw. Far eye foreshortens on turn.
    ear_x = 61 - r * 10
    el(ear_x, 8, 13, 22, "b76b51")
    el(ear_x + 1, 7, 7, 13, "764138")
    path(
        gr(-63, -54, 51, 42, "fff3c9", "efa676", "c87357", "784139"),
        (-63, -11),
        (-60, -72, -19, -98, 37, -73),
        (62, -61, 62, -7, 51, 27),
        (44, 48, 7 - r * 19, 79, -19 - r * 11, 77),
        (-35 - r * 10, 74),
        (-52 - r * 6, 49),
        (-56 - r * 7, 20),
        (-64, 8),
    )
    path("60ffd693", (-61, -19), (-52, -56), (-23, -68), (14, -64), (21, -24))
    path(
        "728b4340",
        (47, -34),
        (56, -12),
        (48, 26),
        (35, 50),
        (-13 - r * 12, 76),
        (-35 - r * 10, 74),
        (-8 - r * 16, 64),
        (9, 47),
        (21, 19),
        (10, 9),
        (43, -3),
    )
    path("50a0543b", (-55, 9), (-36, 10), (-30, 20), (-50, 39))
    # Angular, dark quiff. Flyaway tips lead the direction of the turn.
    path(
        gr(-29, -106, 42, -5, "78503f", "3c2829", "231c24", "100f19"),
        (-61, -13),
        (-72, -42, -67, -61, -50, -67),
        (-70, -75, -83, -88, -72, -97),
        (-44, -83, -52, -103, -20, -104),
        (-2, -108, 10, -127, 42, -108),
        (63, -94),
        (57, -84),
        (94, -75, 73, -44, 59, 1),
        (50, -5),
        (43, -40),
        (22, -58),
        (-3, -62),
        (-23, -50),
        (-48, -53),
    )
    for j in range(10):
        ln(
            tint("e7a969", 0.48 - 0.029 * j),
            1.5,
            (-65 + j, -85 + j * 2),
            (-35, -76 + j * 3, -7, -131 + j * 6, 36 + j, -99 + j * 4),
        )
    for j in range(5):
        ln("664e41", 1, (46 + j * 3, -77), (74, -77 + j * 4, 64, -39 + j * 4))
    ln("ffce8b", 1.91, (-62, -19), (-69, -50, -60, -58, -51, -67))
    ln("edb370", 1.7, (-70, -98), (-44, -85, -34, -115, -12, -103))
    ln("ffc184", 1.7, (-61, 5), (-54, 48), (-36 - r * 10, 72))
    c = -16 - r * 21
    lid(-39 - 13 * r, -3, 13 - 5 * r, "342328", gaze, 1 - blink, "4b3b30", 8, 3 * s)
    lid(11 - 20 * r, -4, 17, "2e2023", gaze, 1 - blink, "48372b", -10, 6 * s)
    path("a95945", (c, -7), (c - 12 - 5 * r, 26), (c - 4, 31), (c + 12, 26))
    path("fbd099", (c - 2, -4), (c - 10 - 4 * r, 23), (c, 24))
    ln("76372d", 1.4, (c - 11, 26), (c - 5, 30, c + 4, 26))
    path("5bfff2bc", (c + 9, 13), (c + 36, 9), (c + 19, 22))
    lips(c + 3, 45, 0.93, s, 0)
    for j in range(50):
        x = 8 + 25 * sin(71 * j)
        y = 63 + 9 * cos(j * 57) - 0.54 * x
        if x < 23 and y < 70 - 0.39 * x:
            ln("46503b36", 0.92, (x - r * 16, y), (x + 1 - r * 16, y - 2))


def chief_head(r, gaze, blink):
    # Long bridge, heavy lids, high forehead and a low, square chin.
    el(62, 8, 13, 25, "9c5948")
    path(
        gr(-55, -27, 62, 11, "fbe0bc", "d79976", "ac6654", "603438"),
        (-58, -30),
        (-51, -104, -5, -118, 47, -83),
        (64, -63, 63, 0, 60, 37),
        (51, 63),
        (20, 81),
        (-27, 83),
        (-45, 73),
        (-52, 54),
        (-58, 48),
        (-63, 17),
    )
    path(
        "69763831",
        (41, -60),
        (62, -18),
        (54, 50),
        (20, 80),
        (-27, 83),
        (-45, 73),
        (-11, 74),
        (20, 66),
        (32, 34),
        (15, 19),
        (40, 2),
    )
    path(
        gr(-38, -81, 48, -15, "f6ecda", "a5a7b0", "676776", "343446"),
        (-61, -10),
        (-77, -41, -68, -86, -41, -92),
        (-20, -121, 29, -117, 50, -96),
        (67, -96, 82, -68, 65, -4),
        (55, 7),
        (48, -35),
        (28, -67),
        (3, -75),
        (-32, -73),
        (-51, -54),
    )
    for j in range(9):
        ln(
            tint("fff8d5", 0.51 - 0.031 * j),
            1.8,
            (-52 + j, -78 + 1.5 * j),
            (-19, -121 + 4 * j, 42, -112 + 2 * j, 60, -83 + 3 * j),
        )
    for j in range(5):
        ln("a0abae", 1.5, (40 + j * 3, -70), (52 + 3 * j, -53, 51 + 2 * j, -29))
    for j in range(3):
        ln(
            "936051",
            1.25,
            (-45, -43 - j * 6),
            (-24, -40 - 6 * j, -12, -51 - 6 * j, 16, -44 - j * 6),
        )
        ln("80fddda5", 1, (-41, -41 - j * 6), (-21, -37 - j * 6, 4, -47 - j * 6, 16, -43 - j * 6))
    c = -9 - 12 * r
    for j in range(2):
        x = -38 + 55 * j - r * 9
        lid(x, 0, 13 + j * 3, "665147", gaze, 0.87 * (1 - blink), "393641", 4 - 9 * j, -1, True)
        path("6f994136", (x - 15, 13), (x + 13, 11), (x + 5, 20))
    path("af6c50", (c - 4, -2), (c - 16 - r * 3, 31), (c - 7, 37), (c + 12, 31))
    path("f5c69c", (c - 5, -1), (c - 15 - r * 3, 29), (c - 3, 31))
    ln("743931", 2, (c - 15, 32), (c - 10, 38, c - 3, 34), (c + 8, 31))
    ln("905143", 1.7, (c + 9, 31), (c + 22, 37, c + 27, 62))
    lips(c - 3, 52, 0.83, -0.27, 0.0, True)
    # Narrow metal reading glasses, low on his nose.
    for j in range(2):
        x = -39 + 55 * j - r * 9
        rect(x - 20 - j * 4, -6, 39 + j * 9, 26, "2b6b9baf", 8)
        rect(x - 20 - j * 4, -6, 39 + j * 9, 26, "533835", 8, 2.4)
        ln("e1c38f", 1.37, (x - 18, -7), (x + 18, -7))
        ln("70fff5ce", 2, (x - 15, 12), (x - 4, -4))
    ln("6a4b36", 3, (-21 - r * 9, 0), (-15 - r * 9, -4, -7 - r * 9, 0))
    ln("392932", 3, (39 - r * 9, -3), (63, -14))
    ln("ceac79", 1.3, (39 - r * 9, -5), (61, -15))
    ln("efc8a9", 1.4, (-62, 20), (-57, 50), (-40, 73))


def misha_head(r, gaze, blink, s, talk):
    # Shaved crown continues directly into the temple. The off-axis grin lifts one cheek.
    cx = 9 + 22 * r
    jaw = 6 * talk
    el(-58, 4, 14, 24, "a76756")
    ln("efb889", 3, (-64, 17), (-83, -15, -59, -22, -55, 0))
    el(59, 4, 10, 20, "bd795d")
    path(
        gr(-61, -53, 68, 31, "b9b8a5", "f8d3ad", "d79574", "a0604a", "503739"),
        (-59, 1),
        (-71, -62, -41, -102, -9, -105),
        (45, -110, 65, -66, 64, -13),
        (65, 5, 57, 38, 53, 54),
        (42, 71 + jaw),
        (24, 80 + jaw),
        (-2, 78 + jaw),
        (-36, 57),
        (-49, 31),
    )
    path(
        gr(-50, -89, 45, -12, "59fff4c2", "00fff5d5"),
        (-61, -26),
        (-56, -101, -5, -116, 33, -94),
        (54, -56),
        (23, -37),
    )
    path(
        "56a15a4b",
        (-53, 9),
        (-34, 19),
        (-19, 16),
        (-9, 27),
        (-25, 40),
        (-10, 65),
        (17, 77 + jaw),
        (-4, 76 + jaw),
        (-39, 53),
    )
    path("47542732", (53, -52), (64, -22), (61, 15), (47, 35), (38, 17), (54, 5))
    ln("d9fff6", 2.73, (-56, 15), (-79, -76, -26, -123, 25, -100))
    ln("b5dbde", 1.47, (-62, 23), (-45, 34), (-33, 58))
    for j in range(2):
        x = -18 + j * 55 + 14 * r
        lid(
            x,
            -5 + j,
            14.6 - 3 * j * r,
            "705046",
            gaze,
            (1 - blink) * (0.81 - 0.19 * s + 0.11 * talk),
            "334646",
            -1 + 4 * j,
            1 + 6 * s * (1 - j),
            True,
        )
        if j == 0:
            for a in range(3):
                ln("ae7058", 1.2, (x - 17, -2 + a * 3), (x - 27, -4 + a * 5))
    path("8d503c", (cx - 3, -9), (cx + 13 + 4 * r, 24), (cx + 6, 30), (cx - 10, 28))
    path("e6ab83", (cx - 7, -11), (cx + 2, -7), (cx + 9 + 4 * r, 22), (cx - 4, 25))
    ln("733939", 1.8, (cx - 10, 26), (cx - 4, 32, cx + 3, 27), (cx + 12, 26))
    ln("9b6042", 1.42, (cx - 14, 24), (cx - 28, 32 - s * 8, cx - 31, 47))
    ln("9b5948", 1.4, (cx + 12, 26), (cx + 24, 31, cx + 26, 45))
    # Pale stubble on the cheek follows the moving jaw.
    rng = random.Random(741)
    for j in range(285):
        x = rng.uniform(-42, 51)
        y = rng.uniform(21, 76)
        if y > 76 - abs(x - 10) * 0.65 or (y < 56 and abs(x - cx) < 27):
            continue
        ln("4959453d", 1, (x, y + 0.6 * jaw), (x + 0.7, y + 1.2 + 0.6 * jaw))
    tr(cx - 1, 44 - 1.6 * s, -1, 0, 1)
    lips(0, 0, 1.06, 1.7 * s, talk)
    pop()
    path("36ebd8af", (-42, 11), (-17, 12), (-27, 17))
    ln("b07353", 1, (-26, -34), (7, -42, 33, -36))


def costume(role, i, roll, yaw, smile=0, blink=0, gaze=0, talk=0, bend=0):
    host = role == "misha"
    chief = role == "chief"
    jacket = (
        ("f7fbef", "abc5c8", "568096", "23374a")
        if host
        else (
            ("666570", "373442", "221f2e", "110f19")
            if chief
            else ("4a6481", "25334b", "121f33", "0c1221")
        )
    )
    a, b, c, d = jacket
    w = 1.12 if chief else (1.043 if host else 0.984)
    # Counter-rotation of shoulders and head; jacket has its own breathing cycle.
    tr(-bend * 17, 82, w, roll * 0.25, 1)
    path(
        gr(-131, -5, 130, 148, a, b, c, d),
        (-44, -1),
        (-139, 32),
        (-186, 46, -194, 56, -198, 115),
        (-212, 210),
        (-174, 458),
        (177, 456),
        (203, 169),
        (183, 56),
        (150, 34),
        (48, -1),
    )
    for sign in (-1, 1):
        tr(0, 0, sign, 0, 1)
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
        path(tint(d, 0.59), (148, 119), (159, 164), (147, 210), (123, 245), (148, 181))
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
                tint(c, 0.6), (48, 101), (93, 137), (132, 132), (119, 158), (133, 207), (103, 183)
            )
            ln("d2eded", 2, (105, 21), (154, 35), (175, 56))
        pop()
    path(
        gr(-40, 0, 25, 196, "e4eef0", "faf8df", "8cacc0"),
        (-61, 15),
        (49, 13),
        (6, 231 if not host else 184),
    )
    path(
        gr(-57, -18, 33, 27, "8b4739", "b46c52", "eda984"),
        (-46, -66),
        (41, -49),
        (48, 20),
        (-4, 122 if host else 58),
        (-53, 16),
    )
    path("754038", (-44, -26), (-2, -4), (44, -42), (-21, 32))
    if not host:
        tie = "74453a" if chief else "263e61"
        path(tie, (-20, 56), (10, 54), (1, 79), (14, 192), (5, 233), (-14, 185), (-10, 80))
        path("ececdf", (-53, -9), (-6, 54), (-32, 76), (-68, 13))
        path("adc7cf", (43, -12), (-6, 54), (18, 77), (64, 19))
        path("4effefbc", (-18, 60), (-2, 56), (-10, 73))
        path("ecece0", (84, 137), (130, 123), (130, 132))
        ln("6b6b72", 2, (76, 139), (134, 131))
        if chief:
            for j in range(6):
                ln("cea965", 1.45, (-9, 92 + j * 15), (4, 84 + j * 15))
    else:
        path(
            gr(-60, -10, -20, 84, "fffff0", "98c5d3"),
            (-50, -14),
            (-6, 107),
            (-64, 49),
            (-84, 63),
            (-69, 6),
        )
        path("e6f4f2", (46, -13), (69, 29), (73, 84), (40, 62), (-5, 113))
        ln("7e9ca4", 1.53, (-5, 112), (-16, 183), (-10, 235))
        for j in range(3):
            el(-6, 128 + j * 43, 4, 4, "e0ebdf")
        ln("effaf4", 2, (60, 143), (124, 141))
        for sign in (-1, 1):
            tr(0, 0, sign, 0, 1)
            path("2380a1ae", (40, 112), (99, 64), (87, 82))
            path(
                "33557488", (157, 141), (174, 79), (162, 163), (206, 185), (170, 176), (146, 204)
            )
            ln("85112f38", 1, (157, 65), (143, 131, 150, 184))
            pop()
    pop()
    tr(-bend * 13, 1 + 6 * bend + 1.6 * sin(i * 0.16), 1, roll)
    if host:
        misha_head(yaw, gaze, blink, smile, talk)
    elif chief:
        tr(0, 0, -1, 0, 1)
        chief_head(yaw, -gaze, blink)
        pop()
    else:
        max_head(yaw, gaze, blink, smile)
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
            vec2 pt=(tc-vec2(.5,.25))*vec2(512.,704.)*scale;
            gl_Position=vp*vec4(origin+vec3(cos(yaw)*pt.x,-pt.y,-sin(yaw)*pt.x),1.);
        }""",
            fragment_shader="""#version 330
        uniform sampler2D face;in vec2 tc;out vec4 color;
        void main(){
           vec4 c=texture(face,tc);if(c.a<.42) discard;
           color=vec4(c.bgr/c.a,1./gl_FragCoord.w);
        }""",
        )
        self.tex = ctx.texture((1024, 1408), 4)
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
        buf = np.zeros((1408, 1024, 4), "uint8")
        D.c = sk.Canvas(buf)
        D.c.scale(2, 2)
        D.c.translate(256, 176)
        costume(*args)
        D.c.flush()
        self.tex.write(buf)
        self.tex.build_mipmaps()
        self.p["origin"].value = tuple(pt)
        self.p["scale"].value = scale
        self.p["yaw"].value = angle
        queue.append((self, (0, 0, 0), I))


player = Ink()
