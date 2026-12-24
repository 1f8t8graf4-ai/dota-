from design import *
from contract import fountain, flat
from booth import tavern
import design as D


def phone(i):
    if i < 1170:
        tavern(i)
    elif i < 1245:
        ledger(i)
    elif i < 1375:
        n = np.interp(i, [1245, 1294, 1314, 1374], [0, 29, 45, 103])
        im = sample(n)
        z = 1 + 0.09 * E(i, 1245, 1305) if i < 1305 else 1.36 + 0.157 * E(i, 1305, 1375)
        M = cv2.getRotationMatrix2D((594, 725), 0, z)
        M[1, 2] += 71 * (z - 1)
        bg(cv2.warpAffine(im, M, (W, H)))
    elif i < 1424:
        balance(i)
    else:
        ledger(i, True)


@memo(3)
def pose(n):
    return cv2.imread(str(cache / f"v{3000+n}.jpg"))


def sample(n):
    j = int(n)
    if n == j:
        return pose(j)
    # Adjacent poses differ by up to 13 pixels around the handset.
    # Estimate displacement, and sample between poses with occlusion from the nearer one.
    a, b = pose(j), pose(j + 1)
    f = float(n - j)
    src, dst, t = (a, b, f) if f < 0.5 else (b, a, 1 - f)
    grey = lambda im: cv2.cvtColor(
        cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY
    )
    ds = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    flow = ds.calc(grey(src), grey(dst), None)
    x, y = np.meshgrid(np.arange(W, dtype="f"), np.arange(H, dtype="f"))
    dx, dy = cv2.split(cv2.resize(flow, (W, H)))
    return cv2.remap(
        src, x - 3 * t * dx, y - 3 * t * dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE
    )


navy = "#102339"
red = "#9b3327"
goldline = "#ac9564"


@memo(None)
def folio(style):
    im = Image.new("RGB", (1024, 1416), "#efe6cb")
    p = ImageDraw.Draw(im)
    if style == "balance":
        p.rectangle((62, 78, 94, 152), fill=red)
        label(p, (127, 113), "МЕГАПОЛИС    /    ЧАСТНЫЙ БАНК", 32, navy, "lm")
        label(p, (952, 115), "2012", 34, navy, "rm")
        p.line((55, 194, 960, 194), goldline, 3)
        label(p, (512, 319), "ВЫПИСКА ПО СЧЁТУ", 71, navy)
        label(p, (512, 446), "ВАДИМ     /     ••••   3820", 47, red)
        for j, (d, k, w) in enumerate(
            [
                ("01.03", "Зачисление", "+120 000"),
                ("14.04", "Перевод", "+165 000"),
                ("19.05", "Пополнение", "+15 000"),
            ]
        ):
            y = 613 + 111 * j
            label(p, (76, y), d, 35, navy, "lm")
            label(p, (267, y), k, 35, navy, "lm")
            label(p, (945, y), w, 35, navy, "rm")
            p.line((77, y + 52, 946, y + 52), goldline, 2)
        label(p, (512, 1021), "ОСТАТОК НА СЧЁТЕ", 39, navy)
        label(p, (512, 1179), "300 000 $", 141, red)
    else:
        p.rectangle((0, 0, 1024, 263), fill=navy)
        for j in range(7):
            p.arc((644 + j * 15, -148, 1230 + j * 15, 441), 96, 230, "#c09861", 3)
        label(p, (64, 113), "VOODOO", 85, "#ffdea6", "lm")
        label(p, (69, 203), "М О С К В А       /       2 0 1 2", 25, "#efe5c3", "lm")
        label(p, (64, 408), "ВЗНОСЫ", 63, navy, "lm")
        label(p, (948, 408), "СМЕТА   /   02", 31, navy, "rm")
        p.line((64, 486, 948, 486), goldline, 4)
        for j, name in enumerate(["Макс", "Вадим"]):
            y = 610 + 217 * j
            label(p, (62, y), name, 59, navy, "lm")
            if j == 0 or style in ["pair", "total"]:
                label(p, (945, y), "300 000 $", 91, navy, "rm")
            p.line((65, y + 105, 951, y + 105), goldline, 3)
        if style == "total":
            label(p, (66, 1031), "ИТОГО", 34, navy, "lm")
            label(p, (509, 1205), "600 000 $", 144, red)
    obj = Model()
    obj.box((0, 0, 0), (4, 0.019, 5.53), "dcd3b9", 0.008)
    obj.panel((0, 0.012, 0), 4, 5.53, texture(im), flat)
    return obj


@memo(None)
def mobile(call):
    m = Model()
    m.box((0, 0.124, 0), (1.736, 0.245, 3.396), "242536", 0.113, m=0.74)
    m.box((0, 0.142, 0), (1.748, 0.093, 3.408), "c8c0ab", 0.041, m=0.88)
    im = Image.new("RGB", (575, 943))
    p = ImageDraw.Draw(im)
    for y in range(943):
        k = math.exp(-(((y - 234) / 372) ** 2))
        p.line((0, y, 574, y), fill=(int(5 + 35 * k), int(18 + 62 * k), int(31 + 71 * k)))
    p.ellipse((198, 114, 378, 294), fill="#b79459")
    label(p, (288, 199), "В", 99, "#fff2e1")
    label(p, (288, 409), "ВАДИМ", 89, "#fffbef")
    label(p, (288, 528), "вызов…" if call else "мобильный", 44, "#e1ffd9")
    p.ellipse((189, 653, 387, 851), fill="#b83431" if call else "#258969")
    p.arc((221, 718, 358, 812), 197 if call else 0, 344 if call else 156, "#fffcef", 23)
    m.panel((0, 0.254, 0), 1.586, 2.733, texture(im), flat, 5.27)
    m.box((0, 0.247, -1.525), (0.365, 0.009, 0.042), "888991")
    m.cyl(0, 0.248, 1.51, 0.091, 0.012, "494851", 0.8)
    return m


@memo(None)
def surface(bank):
    m = Model()
    m.box((0, -0.335, 0), (32, 0.66, 26), "704837" if bank else "193746", m=3 if bank else 0.55)
    if bank:
        m.box((0, 0, 0), (7.22, 0.066, 8), "182c38", 0.032)
        for x in [-3.45, 3.45]:
            m.box((x, 0.035, 0), (0.016, 0.006, 7.88), "b9956c")
    else:
        for j in range(8):
            m.box((0, 0.002, -3.48 - 0.175 * j), (21, 0.008, 0.014), "83babc", m=5.1)
        m.cyl(2.88, 0.141, -3.238, 1.042, 0.277, "2e231d", 0.5)
        m.cyl(2.88, 0.459, -3.238, 0.94, 0.523, "985222", 0.69)
        m.cyl(2.88, 0.745, -3.238, 0.92, 0.041, "ffac51", m=5.53)
        for j in range(3):
            m.box(
                (2.815 + 0.318 * sin(j * 2.08), 0.77, -3.26 + 0.26 * cos(j * 2.08)),
                (0.41, 0.211, 0.45),
                "dbba87",
                0.051,
                0.66,
                ry(0.42 * j),
            )
    return m


def ledger(i, end=False):
    a = E(i, 1424, 1487) if end else E(i, 1170, 1244)
    page = folio(("total" if i >= 1446 else "pair" if i >= 1431 else "half"))
    table = surface(False)
    phone = mobile(i >= 1215)
    if end:
        eye = mix([-0.61, 9.12, 4.427], [0.17, 7.88, 3.35], a)
        look = mix([-0.05, 0.14, 0.322], [0.005, 0.12, 1.29], a)
    else:
        eye = mix([0.85, 10.96, 5.1], [1.14, 10.43, 3.6], a)
        look = mix([0.77, 0, 0], [0.96, 0.05, 0.38], a)
    begin(eye, look, 50, roll=-0.067 + 0.079 * a)
    draw(table)
    draw(page, [0, 0.034, 0], ry(-0.095))
    draw(phone, [3.028, 0.012, 0.654], ry(0.14))
    bg(finish(6))
    if not end:
        glow(408, 529, 162, "7adddb", 0.26 * hit(i, 1218, 5))
    if end:
        glow(279, 614, 122, "ffca73", 0.22 * hit(i, 1447, 4))


def balance(i):
    a = E(i, 1375, 1424)
    sheet = folio("balance")
    t = surface(True)
    begin(
        mix([0.21, 9.37, 4.28], [-0.46, 6.313, 2.81], a),
        mix([0, 0, 0.27], [0.02, 0.04, 1.67], a),
        51,
        roll=0.087 - 0.11 * a,
    )
    draw(t)
    draw(sheet, [0, 0.063, 0])
    draw(fountain(), [2.293, 0.169, 2.39], ry(1.43))
    if i > 1380:
        q = Model()
        q.tube(
            (-1.37, 0.084, 2.26), (-1.37 + 2.76 * E(i, 1380, 1399), 0.084, 2.214), 0.022, "a9331c"
        )
        draw(q)
    bg(finish(7))
    glow(63, 142, 344, "ffb355", 0.31)
