"""One offer, two contributions. Coordinates of the opening come from the printed zero."""

from lens import *
from bank import contract
from blueprint import plan, G, WHT, B
from PIL import ImageFilter
import math

fontface = "Unbounded"
nav = "#092436"
DARK = "#041623"
scarlet = "#ff7664"
green = "#65ebe7"


def label(d, y, t, size, color=WHT, x=600, weight=650, face="Montserrat", spacing=0):
    type_at(d, (x, y), t, size, color, weight, face, spacing)


def grid():
    im = Image.new("RGB", (1200, 1540), nav)
    d = ImageDraw.Draw(im)
    for i in range(0, 1600, 38):
        d.line((0, i, 1200, i), "#123144", 1)
        d.line((i, 0, i, 1540), "#14354a", 1)
    d.rectangle((24, 23, 1176, 1517), outline="#a98857", width=3)
    d.rectangle((35, 35, 1165, 1505), outline="#475456", width=2)
    for j in [0, 1]:
        for k in range(62):
            x = 54 if j == 0 else 1146
            y = 57 + k * 23
            d.line((x, y, x + (1 - 2 * j) * (14 if k % 4 else 28), y), "#567583", 2)
    return im


@lru_cache(2)
def base(j):
    im = grid()
    d = ImageDraw.Draw(im)
    label(d, 178, "VOODOO", 136, G, face=fontface)
    label(d, 302, "МОСКВА    /    СМЕТА" if j else "ДО ОТКРЫТИЯ", 43, B, spacing=6)
    d.line((118, 394, 1082, 394), G, 3)
    if not j:
        for r in [368, 352, 299]:
            d.ellipse((600 - r, 847 - r, 600 + r, 847 + r), outline="#286079", width=3)
        for k in range(60):
            a = k * pi / 30
            d.line(
                (
                    600 + 326 * cos(a),
                    847 + 326 * sin(a),
                    600 + 343 * cos(a),
                    847 + 343 * sin(a),
                ),
                B,
                4 if k % 5 == 0 else 2,
            )
    else:
        label(d, 501, "ВЗНОС ПАРТНЁРА", 43, B, spacing=7)
        d.rounded_rectangle(
            (112, 574, 1088, 827), 14, fill=DARK, outline="#407185", width=4
        )
        d.line((112, 914, 1088, 914), B, 2)
        for y in [1014, 1189]:
            d.line((112, y + 87, 1088, y + 87), "#42697e", 2)
    label(d, 1418, "ПЛАН  01      /      ИНВЕСТИЦИИ", 31, B, spacing=7)
    return im


def plate(j, f):
    im = base(j).copy()
    d = ImageDraw.Draw(im)
    if j:
        label(d, 706, "600 000 $", 127, scarlet, face=fontface)
        if f > 1153:
            type_at(d, (137, 1013), "ТЫ", 51, WHT, 640, anchor="l")
            type_at(
                d,
                (137, 1189),
                "ВАДИМ" if f > 1251 else "ЕЩЁ НУЖНО",
                46,
                WHT,
                640,
                anchor="l",
            )
            if f > 1211:
                type_at(
                    d, (1063, 1014), "300 000 $", 72, G, 660, "Unbounded", anchor="r"
                )
            if f > 1224:
                type_at(
                    d,
                    (1063, 1189),
                    "300 000 $" if f < 1252 else "—",
                    72,
                    scarlet if f < 1252 else B,
                    650,
                    "Unbounded",
                    anchor="r",
                )
    else:
        t = f - 1087
        d.arc(
            (282, 529, 918, 1165), -90, -89 + 358 * (1 - S(t, 21, 56)), fill=G, width=28
        )
        if f < 1128:
            label(d, 801, "1", 208, WHT, face=fontface)
            label(d, 994, "МЕСЯЦ", 53, G, spacing=9)
        elif f < 1214:
            label(d, 796, "−600 000 $", 72, scarlet, face=fontface)
            label(
                d,
                918,
                "ПАРТНЁР ВЫШЕЛ" if f < 1169 else "ТВОЯ ДОЛЯ?",
                37,
                WHT,
                spacing=2,
            )
        else:
            d.arc(
                (280, 527, 920, 1167),
                -90,
                -89 + 179 * S(f, 1214, 1231),
                fill=G,
                width=27,
            )
            d.arc((280, 527, 920, 1167), 91, 268, fill=B, width=4)
            label(d, 805, "300 000 $", 80, G, face=fontface)
            label(d, 921, "У ТЕБЯ ЕСТЬ", 38, WHT, spacing=4)
        label(
            d,
            1333,
            "НУЖНО ЕЩЁ   300 000 $" if f >= 1220 else "ДОЛЯ  /  ВХОД",
            47,
            B,
            spacing=3,
        )
    return im


def phone():
    im = Image.new("RGB", (578, 1000), "#0a1a2a")
    d = ImageDraw.Draw(im)
    label(d, 260, "ВАДИМ", 99, WHT, 289, 720)
    label(d, 375, "ВЫЗОВ…", 48, green, 289, 600, spacing=6)
    for i in range(-14, 15):
        y = 17 + 44 * cos(i * 0.56) ** 4
        d.line((289 + 13 * i, 612 - y, 289 + 13 * i, 612 + y), B, 5)
    d.rounded_rectangle((182, 832, 396, 859), 12, fill=scarlet)
    return im


def offerCard():
    im = Image.new("RGB", (1200, 292), "#251c26")
    d = ImageDraw.Draw(im)
    d.rectangle((14, 14, 1185, 278), outline=G, width=3)
    label(d, 142, "ПАРТНЁР", 82, G, face=fontface, spacing=12)
    return im


SH = """
void main(){
 float a=.82+.17*g((P.z-P.x*.49+.2-time*.15)*1.6);
 vec3 c=texture(ink,uv).rgb*a;
 vec3 n=normalize(N);vec3 v=normalize(eye-P);
 float dust=noise(uv*vec2(1780.,1080.))-.5;
 if(K==1){
   float dx=P.x+.08+style*2.7;
   float t=(time-1.10);
   float shadow=g(max(0.,abs(dx+t*.11)-.82)*18.)*g(max(0.,abs(P.z+.16)-.20)*35.)*(1.-smoothstep(1.05,1.63,time));
   c*=1.-.77*shadow;
 }
 if(K==2)c=C*.72+.24*pow(1.-abs(dot(v,n)),3.);
 if(K==3)c+=vec3(.11,.18,.21)*g((uv.x-.83*uv.y-time*.3+1.9)*5.);
 if(K==5)c=vec3(.046,.032,.048)+.038*dust+vec3(.09,.046,.023)*g((P.x-1.)*2.);
 if(K==6)c*=.58;
 c+=dust*.023;
 pix=vec4(c,1.);
}"""


def stage(test):
    g = Stage(SH, 360 if test else W)
    m = Mesh()
    m.plane((0, -0.045, 0), (13, 0, 0), (0, 0, 12), "ffffff", 5)
    g.store("wood", m)
    m = Mesh()
    m.plane((0, -0.013, 0), (2.89, 0, 0), (0, 0, 3.8), "ffffff", 6)
    g.store("map", m)
    m = Mesh()
    m.box((0, -0.007, 0), (2, 0.009, 2.567), "0c2838", 2)
    m.plane((0, 0, 0), (2.0, 0, 0), (0, 0, 2.567), "ffffff", 1)
    g.store("offer", m)
    m = Mesh()
    m.box((0, 0.027, 0), (1.72, 0.023, 0.416), "ad9160", 2, 0.008)
    m.plane((0, 0.039, 0), (1.713, 0, 0), (0, 0, 0.409), "ffffff", 3)
    g.store("card", m)
    m = Mesh()
    m.box((0, 0.005, 0), (0.635, 0.059, 1.231), "8897a5", 2, 0.025)
    m.box((0, 0.028, 0), (0.624, 0.029, 1.215), "080a12", 2, 0.014)
    m.plane((0, 0.043, 0), (0.59, 0, 0), (0, 0, 1.014), "ffffff", 3)
    m.box((0, 0.043, -0.55), (0.12, 0.007, 0.013), "4b4951", 2)
    g.store("phone", m)
    g.tex("map", plan())
    g.tex("card", offerCard())
    g.tex("phone", phone())
    g.tex("offer", base(1))
    return g


def frame(g, j, f):
    t = (f - 1087) / 30
    if j:
        c = track(
            (0, 0.52, 3.25, 1.68, 0, 0, -0.29, 64, 7),
            (1, -0.17, 2.77, 1.31, 0, 0, -0.25, 60, 2),
            (2.57, -0.16, 2.46, 1.23, 0.019, 0, 0.05, 60, 3),
            (4.36, 0.1, 2.72, 0.84, 0.019, 0, 0.12, 61, -4),
            (5.5, 0.18, 2.47, 0.85, 0.03, 0, 0.37, 61, -7),
            (6.37, 1.58, 2.13, 0.91, 1.23, 0, 0.67, 51, -6),
            (7, 1.47, 1.8, 0.81, 1.31, 0, 0.75, 51, -5),
        )
    else:
        c = track(
            (0, -0.83, 3.11, 1.42, 0.0, 0.0, -0.05, 60, -11),
            (1.45, -0.08, 2.68, 0.64, 0.0, 0.0, 0.13, 59, -3),
            (3.25, 0.25, 2.7, 0.33, 0.0, 0.0, 0.168, 60, 5),
            (5.40, 0.1, 2.47, 0.31, 0.0, 0.0, 0.21, 61, 1),
            (7, -0.12, 2.93, 1.07, 0, 0, 0.29, 63, -4),
        )
    g.look(t, c(t), 1 - j)
    g.draw("wood", tex="map")
    g.draw("map", pose(-1.75, 0, -0.48, ry=-0.36), "map")
    g.textures["offer"].write(plate(j, f).tobytes())
    g.textures["offer"].build_mipmaps()
    g.draw("offer", pose(ry=0.055 * sin(0.89 * t)), "offer")
    if j:
        u = S(f, 1112, 1138)
        g.draw(
            "card",
            pose(-2.51 * u, 0.074 * sin(pi * u), -0.113 + 0.47 * u, ry=0.21 * u),
            "card",
        )
        if f >= 1243:
            g.draw("phone", pose(1.343, 0.021, 0.64, ry=0.097), "phone")
    return g.finish(0.46)


def under(im, fore, alpha):
    return cv2.addWeighted(im, 1 - alpha, fore, alpha, 0.0)


def sumcard(t):
    im = grid()
    d = ImageDraw.Draw(im)
    label(d, 300, "ВЗНОСЫ", 53, B, spacing=9)
    v = S(t, 0, 15)
    for i, person in enumerate(["ТЫ", "ВАДИМ"]):
        y = 530 + 238 * i
        type_at(d, (130, y), person, 59, WHT, 660, anchor="l")
        string = "300 000 $" if i == 0 else "+ 300 000 $"
        type_at(d, (1062, y), string, 89, G, 700, "Unbounded", anchor="r")
        if i == 1:
            x = 410 + 662 * v
            if v < 1:
                d.rectangle((x, 674, 1124, 868), nav)
                d.polygon([(x, y + 43), (x + 31, y - 32), (x + 78, y - 3)], "#d39c5d")
                d.line((x + 49, y - 19, x + 365, y - 403), "#b58343", 49)
                d.line((x + 49, y - 19, x + 365, y - 403), "#192328", 38)
        d.line((112, y + 96, 1088, y + 96), B, 3)
    if t >= 15:
        label(d, 1102, "600 000 $", 146, G, face=fontface)
    return im


def portal_left(t):
    im = base(0).copy()
    d = ImageDraw.Draw(im)
    d.arc((282, 529, 918, 1165), -90, 89, fill=G, width=31)
    d.arc((282, 529, 918, 1165), 90, 91 + 178 * S(t, 0, 15), fill=B, width=31)
    label(d, 846, "300 000 $" if t < 15 else "600 000 $", 80, G, face=fontface)
    for j, k in enumerate(["ТЫ", "ВАДИМ"]):
        label(d, 475 + j * 771, k + "   /   300 000 $", 41, [G, B][j], spacing=3)
    return im


@lru_cache(1)
def zero():
    im = np.array(sumcard(28))
    mask = (im[1000:1200, :, 0] > 190).astype("uint8")
    cont, h = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    # The rightmost inner contour inside a digit (the dollar sign has no counter).
    holes = [
        p for p, par in zip(cont, h[0]) if par[3] >= 0 and cv2.contourArea(p) > 850
    ]
    p = max(holes, key=lambda p: p[:, :, 0].mean())
    x, y, w, h = cv2.boundingRect(p)
    return (x + w * 0.5, 1000 + y + h * 0.5), (w * 0.48, h * 0.48)


def reveal(f, j, club):
    t = f - 1413
    im = np.array(sumcard(t) if j else portal_left(t))[:, :, ::-1].copy()
    (x, y), (rx, ry) = zero() if j else ((600, 847), (281, 281))
    z = S(t, 28, 49)
    d = np.exp(z * (3.92 if j else 1.92))
    factor = 0.52 * d
    theta = (1 - z) * (-0.113 if j else 0.091)
    c, s = cos(theta) * factor, sin(theta) * factor
    cx = 600 + (x - 600) * z
    cy = 810 + (y - 810) * z
    a = A([[c, -s, 360 - cx * c + cy * s], [s, c, 636 - cx * s - cy * c]])
    out = cv2.warpAffine(
        im, a, (720, 1280), borderMode=cv2.BORDER_CONSTANT, borderValue=(29, 13, 9)
    )
    p = a @ A([x, y, 1])
    if t >= 35:
        r = rx * factor * S(t, 34, 41)
        edge = ry * factor * S(t, 34, 41)
        if t >= 49:
            return club
        mask = np.zeros((H, W), np.uint8)
        cv2.ellipse(
            mask,
            tuple(p.round().astype(int)),
            (int(r), int(edge)),
            theta * 57.2958,
            0,
            360,
            255,
            -1,
            cv2.LINE_AA,
        )
        mask = cv2.GaussianBlur(mask, (0, 0), 3.1)
        if t < 45:
            shift = A([[1, 0, p[0] - 360], [0, 1, p[1] - 640]])
            club = cv2.warpAffine(club, shift, (W, H))
        out = cv2.blendLinear(
            out, club, 1 - mask.astype("f") / 255, mask.astype("f") / 255
        )
    return out


if __name__ == "__main__":
    test = "test" in sys.argv
    g = stage(test)
    print("Aperture", zero())
    for j in range(2):
        if not test:
            w = Writer(f"ledger{j}")
        for f in [1095, 1137, 1192, 1242, 1280] if test else range(1087, 1296):
            im = frame(g, j, f)
            if test:
                save(f"ledger{j}", f, im)
            else:
                w.put(im)
        if not test:
            w.finish()
        for f in [1424, 1439, 1450, 1454, 1458, 1461]:
            save(
                f"zoom{j}",
                f,
                reveal(f, j, load("right" if j else "left", max(0, f - 1448))),
            )
