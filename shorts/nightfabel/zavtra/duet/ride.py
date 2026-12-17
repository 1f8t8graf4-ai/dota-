"""Reproject the running pose at native 30 fps. No pre-rendered plates."""

from lens import *
import random

os.environ.update(CACHE=str(cache), WIDTH="720")
sys.path.insert(0, str(root.parents[1] / "estates"))
os.chdir(root.parents[1] / "estates")
import vadim as v, vadim_run as run, skia
from vadim import district, P, G, L, tr, glow, pop, wheel, beat
from vadim_run import (
    marks,
    E,
    segment,
    side_leg,
    arm,
    posture,
    rear_pos,
    travel,
    ORIGIN,
    K,
    rear_arm,
)
from cast import head

SH = """
void main(){
 vec3 n=normalize(N);
 float f=pow(1.-abs(n.z),2.1);
 float a=abs(n.x*.4+n.y*.67-n.z*.12);
 vec3 c=C*(.24+.19*a)+.038+f*vec3(.4,.31,.15)*a;
 if(K==4)c=C*(.22+.26*a)+.38*vec3(.89,.64,.27)*a*f;
 pix=vec4(c,1.);
}"""
stage = Stage(SH, 144)
stage.store("runner", head(False))


def scalp(yaw, pitch):
    stage.look(0, [0, 1.31, 7, 0, 1.31, 0, 43, 0])
    stage.scene.clear(0, 0, 0, 0)
    stage.draw("runner", pose(ry=yaw, rx=pitch))
    a = (
        np.frombuffer(stage.scene.read(components=4, alignment=1), np.uint8)
        .reshape((256, 144, 4))[::-1]
        .copy()
    )
    im = skia.Image.fromarray(a, colorType=skia.ColorType.kRGBA_8888_ColorType)
    v.c.drawImageRect(
        im,
        skia.Rect.MakeXYWH(-46, -80, 92, 163),
        skia.SamplingOptions(skia.FilterMode.kLinear),
    )


def new_head(p, t):
    tr(*p.head, 0.94, p.pitch)
    P("42343a", (-21, 6), (-19, 47), (8, 46), (11, 19))
    scalp(1.45 + 0.054 * cos(7 * t), 0.04)
    pop()


run.head = new_head


def limousine(x, d, t):
    E = v.E
    tr(x, 669)
    E("9c09101e", 459, -12, 480, 34)
    for wx in (179, 739):
        wheel(wx, d)
    sq = 5 * beat(t, 2.64, 0.18)
    tr(0, sq, 1, -sq * 0.12)
    P(
        G(
            -294,
            -35,
            "668196",
            "1e283b",
            "141f32",
            "45516a",
            "121926",
            "262d40",
            "0d1320",
        ),
        (4, -58),
        (-4, -112),
        (9, -159),
        (20, -183),
        (127, -195),
        (240, -269, 296, -276, 350, -282),
        (420, -292, 537, -286, 572, -277),
        (622, -265, 674, -218, 726, -187),
        (857, -180, 913, -166, 923, -139),
        (940, -65),
        (929, -50),
        (815, -46),
        (819, -165, 666, -177, 662, -49),
        (255, -48),
        (251, -172, 103, -172, 100, -51),
    )
    P(
        G(-278, -184, "363e52", "182236", "253754"),
        (167, -196),
        (249, -252, 276, -260, 328, -269),
        (411, -282, 514, -275, 555, -269),
        (586, -266, 637, -228, 690, -190),
        (447, -191),
    )
    L(
        "d1b08a",
        3,
        (166, -196),
        (249, -252, 276, -260, 328, -269),
        (412, -282, 514, -275, 555, -269),
        (586, -266, 637, -228, 690, -190),
    )
    L("101929", 13, (445, -272), (453, -190))
    L("111829", 8, (274, -255), (232, -193))
    P("0d1523", (464, -269), (557, -266), (629, -236, 675, -193), (459, -192))
    for j in [0, 1]:
        k = 463 + (154 - d * 0.37 + j * 97) % 181
        if k < 585:
            P(
                "3757789e",
                (k, -257 + 0.18 * (k - 463)),
                (k + 11, -251 + 0.19 * (k - 463)),
                (k - 1, -195),
                (k - 21, -195),
            )
    for u in (282, 456, 702):
        L("101a2b", 2, (u, -189), (u - 11, -138), (u - 12, -70))
    L("999da8", 2, (14, -178), (184, -190), (717, -185))
    L("e5bc7e", 1.8, (18, -179), (180, -190), (385, -188))
    L("6e7c96", 1.7, (26, -155), (257, -155), (719, -155))
    for u in [296, 476]:
        L("0c1022", 13, (u, -163), (u + 37, -163))
        L("aea9a8", 5, (u, -165), (u + 36, -165))
    L("707886", 3, (260, -62), (653, -62))
    P("101723", (628, -188), (624, -211), (654, -217, 671, -206, 661, -189))
    L("8f9099", 3, (630, -209), (647, -217, 660, -206))
    # Streetlight catches the paint and glass
    for w in [202, 639, 1098, 1567]:
        u = w - d * 0.74
        if 110 < u < 741:
            glow(u, -160, 99, "ffd18d", 47)
            L("94f4d8ac", 2, (u - 60, -188), (u + 25, -188))
        if 283 < u < 422:
            P("4281b4dd", (u, -257), (u + 24, -261), (u - 27, -195), (u - 53, -195))
    P("87192e", (7, -164), (112, -170), (87, -132), (2, -125))
    L("ef3631", 10, (13, -153), (92, -158), (78, -144), (7, -139))
    L("ff9c6a", 3, (7, -154), (92, -158))
    L("a23337", 4, (4, -63), (64, -67))
    L("62687a", 5, (3, -83), (72, -82))
    glow(43, -149, 114, "ff2e1a", 179)
    glow(4, -142, 56, "ff331e", 124)
    E("39ff5045", 36, -149, 138, 2)
    pop()
    rng = random.Random(23)
    for j in range(110):
        age = (rng.random() + t * 3) % 1
        E("37fbe0d5", 35 + rng.gauss(0, 22), 30 + j * 2, rng.uniform(3, 34), 0.6)
        for ax in (168, 735):
            u = ax - age * rng.uniform(45, 180) * S(d, 0, 350)
            E(
                "40bad4ea",
                u,
                -sin(pi * age) * rng.uniform(1, 33) * S(d, 0, 300),
                1 + 1.6 * age,
                1,
            )
    pop()


# Planted soles are specified in world coordinates. Hip moves past the support,
# knee is solved on the forward side of the hip-ankle segment.
plants = [
    (2.42, -35),
    (2.65, 33),
    (3.01, 123),
    (3.34, 241),
    (3.66, 369),
    (3.98, 501),
    (4.31, 623),
    (4.67, 723),
    (5.09, 780),
    (5.49, 797),
]


def rear_actor(f):
    v.C = district.C
    v.c = v.C.c
    v.E = v.C.oval
    tr(0, 0, K)
    p = posture(f)
    x, y = p.hip
    scale = 440 / (x - ORIGIN)
    sway = 5 * p.twist - 10 * S(f, 169, 184)
    base = rear_pos((x, 0), sway)
    for i in range(50):
        E(
            "18090e1e",
            base[0] + sin(i) * 4,
            base[1] + i * 1.7,
            scale * (42 - 0.58 * i),
            1.2,
        )
    E("860d121f", *base, scale * 64, scale * 8)
    for s, leg in p.legs.items():
        ankle = rear_pos(leg.shoe.ankle, s * 21)
        st = rear_pos((leg.shoe.x, 0), s * 21)
        knee = rear_pos(leg.knee, s * 19 + sway * 0.5)
        hh = rear_pos(leg.hip, s * 17 + sway)
        E("73070b12", *st, scale * 18, scale * 3)
        E(
            "0a101d",
            ankle[0],
            ankle[1] + 6 * scale,
            scale * 13,
            scale * (10 + leg.shoe.angle * 0.17),
        )
        segment(hh, knee, scale * 19, scale * 13, "1e2b40", "111c2c", "616f81", True)
        segment(knee, ankle, scale * 14, scale * 11, "172438", "0e1728", "4f607b")
        for start, _, pos, _, _ in marks:
            if abs(leg.shoe.x - pos) > 26:
                continue
            u = (f - start) / 9
            if 0 < u < 1:
                for j in range(10):
                    E(
                        "58d1ebfa",
                        st[0] + u * scale * 43 * sin(j * 6.92),
                        st[1] - u * (1 - u) * ((j * 23) % 74) * scale,
                        0.91,
                        1.3,
                    )
    # Drop shoulders as his momentum dies. Forearm passes behind the jacket when reaching.
    fall = S(f, 164, 185)
    chest = rear_pos(p.chest, sway)
    hip = rear_pos(p.hip, sway)
    for s, a in p.arms.items():
        if a.wrist[0] > a.shoulder[0]:
            rear_arm(a, s, scale, sway, fall)
    tr(*hip, scale, -2 * p.twist - 3 * fall)
    shoulder_y = (chest[1] - hip[1]) / scale
    P(
        [-49, 0, 49, 0, ["162232", "31435c", "25344d", "162337"]],
        (-51, 28),
        (-42, -32),
        (-53, shoulder_y + 26),
        (-58, shoulder_y + 3, -47, shoulder_y - 2, -26, shoulder_y - 11),
        (23, shoulder_y - 11),
        (49, shoulder_y - 4, 56, shoulder_y - 1, 52, shoulder_y + 23),
        (41, -31),
        (52, 28),
        (6, 31),
        (-2, 17),
        (-6, 31),
    )
    L("586278", 1, (-2, shoulder_y - 3), (-1, -18), (-2, 17))
    P(
        "19273b",
        (-42, shoulder_y - 2),
        (1, shoulder_y + 6),
        (42, shoulder_y - 2),
        (20, shoulder_y - 10),
        (-19, shoulder_y - 10),
    )
    L("7e644f", 1.8, (24, shoulder_y - 11), (49, shoulder_y - 3))
    P(
        "bfcedd",
        (-23, shoulder_y - 10),
        (-22, shoulder_y - 21),
        (20, shoulder_y - 21),
        (25, shoulder_y - 10),
    )
    pop()
    hx, hy = rear_pos(p.head, sway + 6 - 5 * fall)
    tr(hx, hy + fall * 13 * scale, scale, 3 + 9 * fall)
    E("4a3634", -3, 18, 19, 20)
    scalp(3.14 - 0.14 * p.twist, 0.1)
    pop()
    for s, a in p.arms.items():
        if a.wrist[0] <= a.shoulder[0]:
            rear_arm(a, s, scale, sway, fall)
    pop()


v.limousine = limousine
run.rear_actor = rear_actor
if __name__ == "__main__":
    test = "test" in sys.argv
    if not test:
        w = Writer("run")
    for i in [0, 18, 38, 61, 64, 76, 98] if test else range(100):
        im = run.frame(i + 76)[:, :, ::-1].copy()
        if test:
            save("run", i, im)
        else:
            w.put(im)
    if not test:
        w.finish()
