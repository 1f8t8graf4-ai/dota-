"""Все герои «Духless» на анатомической основе: формы, краски, рисунок лица. kto('vadim') — готовый человек."""
from geroi6 import *
from poza import *
from chel import JH, PAR

F_K = lambda g, h=0.55, **k: mat2(*g, hard=0, hiw=h, **k)
NAVY = F_K(("5468b4", "33448a", "171f50", "070a20", "aebffa", "566cc4"))
BLCK = F_K(("4c4a6a", "2c2a48", "131228", "05050e", "a8a4d8", "50507c"), 0.7)
GREYS = F_K(("8c96b8", "5c6690", "2a3058", "10142c", "dfe6ff", "7c8cc4"))
WHITE = F_K(("ffffff", "e8ecf8", "96a2ce", "2c3560", "ffffff", "b8c8f0"))
CREAM = F_K(("fff4e2", "f0dcc2", "a88a94", "3e2a48", "ffffff", "ffd0a0"))
YELL = F_K(("ffdc6e", "f6b92e", "b0702a", "54300f", "fff3c4", "ffb050"))
JEANS = F_K(("6d8cc4", "46639e", "232f62", "0e1434", "b8ccf4", "5a7cc0"))
JEAND = F_K(("4a5c90", "2e3c6c", "161c40", "080c20", "a0b4e8", "4a62a0"))
DARK = F_K(("4c4a6a", "2a2844", "121126", "05050e", "a8a4d8", "50507c"))
REDT = F_K(("e05a5c", "b42e42", "621832", "2a0816", "ffc0c0", "c04a5c"))
BLUT = F_K(("5a7ad8", "3450a8", "1a2560", "0a1030", "c0d0ff", "5a7ad8"))
PLUM = F_K(("6a3a78", "44234f", "200f2c", "0c0414", "d0a0e8", "7a4a90"))
PAJ = F_K(("d8f0f4", "a4d0dc", "5a86a8", "203a58", "ffffff", "a0d0f0"))
WINE = F_K(("a04a6a", "742f52", "34142f", "140616", "ffb8cc", "9c4c74"))
HBLK = F_K(("4a4664", "26243c", "100f20", "05050c", "a09cd0", "4a4a74"), 0.95)
HBRN = F_K(("6e4a48", "452b32", "1f1322", "0a0610", "d8a490", "765470"), 0.9)
HFAIR = F_K(("f7d692", "d6a45c", "80553f", "3a2028", "fff2c8", "e08a5a"), 0.9)
HGREY = F_K(("f0f2fa", "c4cade", "747ca6", "282c4a", "ffffff", "b8c4ec"), 0.8)
HGOLD = F_K(("ffeab4", "eac47a", "96683f", "3e2430", "fffbe0", "f0a870"), 0.9)
SUITC = "male_elegantsuit01"
SNOWB = F_K(("f0eefa", "cfcde6", "8886b4", "4a4878", "ffffff", "c8c8f0"), 0.1)
SABLB = F_K(("7a4e42", "50302e", "22121e", "160a12", "d8a088", "8a5a58"), 0.1)


def P_(c, w, *pts, close=False, al=1.0, fill=False):
    """Мягкая линия по точкам (мм)."""
    p = skia.Path()
    p.moveTo(*pts[0])
    if len(pts) == 2:
        p.lineTo(*pts[1])
    else:
        for i in range(1, len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            m = b if i == len(pts) - 2 else ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            p.quadTo(*a, *m)
    if close:
        p.close()
    return p


def soft(c, x, y, rx, ry, col, al, hard=0.35):
    """Пятно с мягким краем."""
    c.save()
    c.translate(x, y)
    c.scale(1, ry / rx)
    k = skia.Color(*[int(col[i : i + 2], 16) for i in (0, 2, 4)], int(255 * al))
    k0 = skia.Color(*[int(col[i : i + 2], 16) for i in (0, 2, 4)], 0)
    c.drawCircle(0, 0, rx, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), rx, [k, k, k0], [0, hard, 1])))
    c.restore()


def line(c, pts, col, w, al=1.0):
    c.drawPath(P_(c, w, *pts), pt(col, sw=w, st="s", a=al) if False else skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color(*[int(col[i : i + 2], 16) for i in (0, 2, 4)], int(255 * al))))


CHK = (11761, 11761)  # щека


def cheeks(col, al, r=17):
    def f(c, lm):
        for v in (11926, int(MIR[11926])):
            x, y = lm(v)
            soft(c, x, y, r, r * 0.72, col, al)

    return f


def lids(col, al=0.8, w=1.1):
    """Тёплая тень на веке и линия складки."""

    def f(c, lm):
        for m in (False, True):
            q = [lm(int(MIR[v]) if m else v) for v in (6897, 6935, 6934, 6933, 6930, 6929, 6931, 6876, 6923)]
            line(c, q, col, w, al)

    return f


def stubble(col, al):
    """Небритость: ровный тёплый тон по челюсти и над губой, рот остаётся чистым."""

    def f(c, lm):
        k = lambda v: (lm(v), lm(int(MIR[v])))
        (cx, cy), (mx, my) = lm(5337), lm(5072)
        q = [lm(v) for v in (6988, 7604, 11770, 7129)]
        w = abs(q[2][0] - cx)
        p = skia.Path()
        lo = cy + 46
        p.moveTo(cx - w * 3.1, cy - 26)
        p.quadTo(cx - w * 2.0, cy - 8, cx - w * 1.25, cy - 22)
        p.quadTo(cx - w * 0.75, my + 3, cx, my + 6)
        p.quadTo(cx + w * 0.75, my + 3, cx + w * 1.25, cy - 22)
        p.quadTo(cx + w * 2.0, cy - 8, cx + w * 3.1, cy - 26)
        p.lineTo(cx + w * 3.1, lo)
        p.lineTo(cx - w * 3.1, lo)
        p.close()
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i : i + 2], 16) for i in (0, 2, 4)], int(255 * al)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3.0)))

    return f


def lines(col, al):
    """Возраст: две складки от носа, лоб, под глазами."""

    def f(c, lm):
        for m in (False, True):
            g = lambda v: lm(int(MIR[v]) if m else v)
            line(c, [g(11750), g(11934), g(7136), g(7138)], col, 1.3, al)
            line(c, [g(6920), g(6863), g(6862), g(6861), g(6916)], col, 1.0, al * 0.7)
            line(c, [g(6966), g(6986), g(7022)], col, 0.9, al * 0.6)
        x, y = lm(MIRC)
        for k, (dy, w) in enumerate(((44, 34), (53, 38), (62, 32))):
            line(c, [(x - w, y - dy + 2), (x - w * 0.4, y - dy - 1.5), (x + w * 0.4, y - dy - 1.5), (x + w, y - dy + 2)], col, 1.1, al * 0.55)

    return f


def many(*f):
    def g(c, lm):
        for q in f:
            q(c, lm)

    return g


SOFTJ = {"head/head-oval": 0.4}
CAST = dict(
    yulia=dict(
        b=dict(sex=0, age=17.5, muscle=0.42, weight=0.42, height=0.62, prop=0.8, mods={"head/head-oval": 0.55, "пара:eyes/l-eye-scale-incr": 0, "пара:eyes/eye-scale-incr": 0.6, "пара:eyes/eye-height2-incr": 0.35, "nose/nose-scale-horiz-decr": 0.45, "nose/nose-volume-decr": 0.5, "nose/nose-point-up": 0.25, "nose/nose-scale-depth-decr": 0.25, "mouth/mouth-upperlip-volume-incr": 0.35, "mouth/mouth-lowerlip-volume-incr": 0.35, "mouth/mouth-scale-horiz-decr": 0.15, "chin/chin-width-decr": 0.45, "chin/chin-height-decr": 0.25, "пара:cheek/cheek-bones-incr": 0.2, "пара:cheek/cheek-volume-incr": 0.2}),
        wear=[("male_casualsuit05", [YELL, WHITE, YELL, JEAND]), ("shoes05", [WHITE, WHITE])],
        hair=("long01", HBLK),
        look=dict(tone=("ffeedd", "fbd9c2", "d6968f"), lips="df7478", iris="4f8a6a", brow=("eyebrow010", "3a2834"), lash=2, ir=28, calm=9, draw=many(cheeks("f58a86", 0.42), lids("c07a72", 0.55, 0.9))),
        rest=dict(smile=0.34, lid=0.03, browup=0.12),
    ),
    vadim=dict(
        b=dict(sex=1, age=29, muscle=0.36, weight=0.97, height=0.52, mods={"stomach/stomach-pregnant-incr": 0.35, "head/head-round": 0.55, "head/head-fat-incr": 0.55, "neck/neck-double-incr": 0.45, "пара:cheek/cheek-volume-incr": 0.35, "chin/chin-prominent-decr": 0.2, "nose/nose-volume-incr": 0.2}),
        wear=[(SUITC, [NAVY, WHITE, REDT, NAVY]), ("shoes03", [DARK, DARK])],
        hair=("short01", HFAIR),
        look=dict(tone=("ffe8d2", "f7caa9", "c5827c"), iris="5a86b4", brow=("eyebrow001", "a87444"), lash=1, calm=9, draw=many(cheeks("f08070", 0.34, 18), lids("b87068", 0.5))),
        rest=dict(lid=0.1, browin=0.25),
    ),
    misha=dict(
        b=dict(sex=1, age=36, muscle=0.6, weight=0.62, height=0.33, mods={"head/head-square": 0.15, "chin/chin-prominent-incr": 0.15}),
        wear=[("male_casualsuit01", [PLUM, JEAND, DARK]), ("shoes03", [DARK, DARK])],
        hair=None,
        look=dict(tone=("f8d0a8", "e6aa80", "a4625a"), iris="6a4a30", brow=("eyebrow009", "2c1c22"), lash=1, calm=9, draw=many(stubble("9a5e58", 0.42), lids("8a4a44", 0.6), cheeks("e08060", 0.18))),
        rest=dict(smile=0.45, browL=0.55, lid=0.22),
    ),
    shef=dict(
        b=dict(sex=1, age=60, muscle=0.45, weight=1.0, height=0.52, mods={"stomach/stomach-pregnant-incr": 0.45, "head/head-fat-incr": 0.35, "neck/neck-double-incr": 0.5}),
        wear=[(SUITC, [BLCK, WHITE, BLUT, BLCK]), ("shoes03", [DARK, DARK])],
        hair=("short04", HGREY),
        look=dict(tone=("ffdfc6", "efbd9e", "b4736c"), iris="5a7088", brow=("eyebrow012", "8c8ca4"), lash=1, calm=9, draw=many(lines("8a4a50", 0.5), cheeks("e07a68", 0.28, 18), lids("8a4a50", 0.6))),
        rest=dict(browdn=0.25, lid=0.2),
    ),
    lesha=dict(
        form=dict(head=1.33, slim=0.90, scale=0.86),
        b=dict(sex=1, age=8, muscle=0.4, weight=0.4, height=0.5, mods={"head/head-round": 0.4, "пара:eyes/eye-scale-incr": 0.75, "пара:eyes/eye-height2-incr": 0.3, "nose/nose-scale-vert-decr": 0.35, "nose/nose-scale-horiz-decr": 0.3, "nose/nose-scale-depth-decr": 0.4, "mouth/mouth-scale-horiz-decr": 0.25, "chin/chin-width-decr": 0.35, "chin/chin-height-decr": 0.3, "chin/chin-prominent-decr": 0.3, "пара:cheek/cheek-volume-incr": 0.5}),
        wear=[("male_casualsuit04", [PAJ, PAJ])],
        hair=None,
        look=dict(tone=("fff0e4", "f8dccb", "c09aa4"), iris="5a86a8", brow=("eyebrow006", "b89a8c"), lash=1, ir=29, calm=9, draw=many(cheeks("f09a94", 0.3, 15), lids("b88a90", 0.6, 1.0))),
        rest=dict(smile=0.55, browin=0.3),
    ),
    lady=dict(
        b=dict(sex=0, age=48, muscle=0.5, weight=0.7, height=0.55, mods={"mouth/mouth-lowerlip-volume-incr": 0.4, "mouth/mouth-upperlip-volume-incr": 0.5}),
        wear=[("male_casualsuit05", [SNOWB, WINE, SNOWB, DARK]), ("shoes03", [DARK, DARK])],
        fur=("male_casualsuit05", "snow", 0.050, 0.028),
        hair=("ponytail01", HGOLD),
        look=dict(tone=("ffe8d6", "f6ccb2", "c08884"), lips="cc3448", iris="5a6a80", brow=("eyebrow006", "7a5440"), lash=2, calm=9, draw=many(cheeks("f07a84", 0.5, 16), lids("7a5a9a", 0.9, 2.2))),
        rest=dict(lid=0.18, sad=0.15),
    ),
    gent=dict(
        b=dict(sex=1, age=55, muscle=0.5, weight=0.88, height=0.6, mods={"head/head-fat-incr": 0.3, "neck/neck-double-incr": 0.3}),
        wear=[(SUITC, [SABLB, WHITE, REDT, BLCK]), ("shoes03", [DARK, DARK])],
        fur=(SUITC, "sable", 0.050, 0.030),
        hair=("short04", HBRN),
        look=dict(tone=("ffdcc2", "eeb898", "b26e68"), iris="5a6a60", brow=("eyebrow009", "4a3230"), lash=1, calm=9, draw=many(lines("8a4a50", 0.35), stubble("a86a60", 0.3), cheeks("e07a68", 0.3, 18))),
        rest=dict(lid=0.15, sad=0.15),
    ),
    max=dict(
        b=dict(sex=1, age=29, muscle=0.55, weight=0.5, height=0.62, prop=0.8, mods={"head/head-oval": 0.3, "chin/chin-prominent-incr": 0.15, "пара:cheek/cheek-bones-incr": 0.35}),
        wear=[(SUITC, [GREYS, WHITE, DARK, GREYS]), ("shoes03", [DARK, DARK])],
        hair=("short04", HBRN),
        look=dict(tone=("ffe2c8", "f3c4a2", "b87a74"), iris="4a7a9c", brow=("eyebrow001", "3a2428"), lash=1, calm=9, draw=many(stubble("a86c64", 0.34), lids("9a5a56", 0.55), cheeks("e88070", 0.2))),
        rest=dict(lid=0.12, smile=0.1),
    ),
)
FUR = {  # тона меха: светлый, основной, тёмный
    "snow": [F_K(("ffffff", "e6e4f2", "9c9ac4", "4a4878", "ffffff", "c8c8f0"), 0.2, line=0.35), F_K(("fbf8ff", "d6d4ea", "8a88b8", "4a4878", "ffffff", "c8c8f0"), 0.2, line=0.35), F_K(("ffffff", "f2f0fa", "aeacd2", "4a4878", "ffffff", "c8c8f0"), 0.2, line=0.35)],
    "sable": [F_K(("9a6a52", "6a4238", "2e1a26", "160a12", "e8b898", "8a5a58"), 0.3, line=0.4), F_K(("7a4e42", "50302e", "22121e", "160a12", "d8a088", "8a5a58"), 0.3, line=0.4), F_K(("b07c5e", "7c5040", "38202a", "160a12", "f0c8a8", "8a5a58"), 0.3, line=0.4)],
}


def furhat(k, tone, z=0.066, r=(0.092, 0.112), h=0.088, seed=3):
    """Меховая шапка: сетка в осях головы (от сустава головы)."""
    g = Geo()
    m = FUR[tone]
    rr = np.random.default_rng(seed)
    n, rows = 30, 9
    prof = [(1.00, 0.0), (1.10, 0.02), (1.13, 0.05), (1.10, 0.08), (1.0, 0.105), (0.82, 0.125), (0.58, 0.138), (0.30, 0.145), (0.06, 0.147)]
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    V = np.array([[r[0] * q * cos(x), r[1] * q * sin(x), z + h * p / 0.105] for q, p in prof for x in a])
    N = np.array([[cos(x) * (1 - p / 0.16), sin(x) * (1 - p / 0.16), p / 0.11 - 0.2] for q, p in prof for x in a])
    N /= np.linalg.norm(N, axis=1, keepdims=True)
    T = []
    for i in range(rows - 1):
        for j in range(n):
            p, q, s_, t = i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j
            T += [[p, q, s_], [p, s_, t]]
    g.add(V, np.array(T), m[1], N)
    for i in range(rows - 1):
        for j in range(n):
            for _ in range(2):
                u, w = rr.random(2)
                x = 2 * pi * (j + u) / n
                q = prof[i][0] * (1 - w) + prof[i + 1][0] * w
                p = prof[i][1] * (1 - w) + prof[i + 1][1] * w
                c = np.array([r[0] * q * cos(x), r[1] * q * sin(x), z + h * p / 0.105])
                nn = np.array([cos(x) * (1 - p / 0.16), sin(x) * (1 - p / 0.16), p / 0.11 - 0.2])
                nn /= np.linalg.norm(nn)
                dn = np.array([0, 0, -1.0]) + rr.normal(0, 0.45, 3)
                dn -= nn * (dn @ nn)
                dn /= np.linalg.norm(dn) + 1e-9
                sd = np.cross(nn, dn)
                L = 0.026 * rr.uniform(0.7, 1.3)
                b = 0.0095
                g.add(np.array([c - sd * b, c + sd * b, c + dn * L + nn * L * 0.45, c + nn * L * 0.3]), np.array([[0, 3, 2], [3, 1, 2]]), m[rr.integers(0, 3)], np.array([nn - sd * 0.5, nn + sd * 0.5, nn + dn * 0.6, nn]))
    return g.done()


def onhead(man, g, X, M=None, **kw):
    """Поставить вещь g (в осях головы) на голову человека в последней позе."""
    A = np.eye(4)
    i = BONES["head"]
    A[:3, :3] = man.G[i]
    A[:3, 3] = man.G[i] @ man.sk.h[i] + man.O[i]
    X.add(g, A if M is None else M @ A, **kw)


def kidform(V, head=1.0, slim=1.0, scale=1.0):
    """Детские пропорции: голова крупнее, плечи и бока уже, рост меньше. Веса — по костям головы, шея переходит плавно."""
    H = {BONES["head"]}
    for i in range(len(PAR)):
        j = i
        while j >= 0 and j not in H:
            j = PAR[j]
        if j >= 0:
            H.add(i)
    w = (np.isin(WI, list(H)) * WV).sum(1)
    j = JH[BONES["head"]].reshape(2, -1)[0]
    c = V[j[j >= 0]].mean(0)
    V = V + ((V - c) * (w * (head - 1))[:, None])
    V[:, 0] *= 1 - (1 - slim) * (1 - w)
    return V * scale


_K = {}


def kto(k, sub=1):
    if (k, sub) not in _K:
        q = CAST[k]
        V = body(**q["b"])
        if "form" in q:
            V = kidform(V, **q["form"])
        _K[k, sub] = m = Kto(k + ("" if sub else "-"), V, q["wear"], q["hair"], q["look"], q["rest"], sub)
        if "fur" in q:
            n, t, L, f = q["fur"]
            m.furry(n, FUR[t], L, f)
    return _K[k, sub]
