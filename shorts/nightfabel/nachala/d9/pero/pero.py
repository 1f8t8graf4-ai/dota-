"""Перо nightB в объёмных сценах: люди рисуются тем же кодом, что в главе 01 (shorts/proba/p10), а команды холста повторяет skia.

ask("shef", s, P) — команды рисунка (s — точек кадра в единице рисунка, P — поворот головы, взгляд, рот, брови…);
play(c, команды) — нарисовать на холсте c. Node нужен один на процесс, запускается сам.
"""
import atexit, json, math, os, re, subprocess
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = "lib.js,dlx5a.js,gv11.js,ch01.js,ch01v2.js"
_N, _C = {}, {}


def _node():
    k = os.getpid()
    if k not in _N:
        _N.clear()
        p = subprocess.Popen(["node", os.path.join(HERE, "pero.js")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=dict(os.environ, PERO_FILES=FILES), text=True, bufsize=1)
        _N[k] = p
        atexit.register(p.kill)
    return _N[k]


def ask(who, s, P, **S):
    q = json.dumps({"who": who, "S": {"s": round(float(s), 3), **S}, "P": P}, default=float, sort_keys=True)
    if q not in _C:
        if len(_C) > 200:
            _C.clear()
        p = _node()
        p.stdin.write(q + "\n")
        p.stdin.flush()
        r = json.loads(p.stdout.readline())
        if isinstance(r, dict):
            raise RuntimeError(r["err"])
        _C[q] = r
    return _C[q]


_K = {}


def color(v, a=1.0):
    """Цвет холста → skia."""
    if v not in _K:
        if v[0] == "#":
            h = v[1:]
            h = "".join(x * 2 for x in h) if len(h) == 3 else h
            _K[v] = tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)) + ((int(h[6:8], 16) / 255) if len(h) == 8 else 1.0,)
        else:
            m = [float(x) for x in re.findall(r"[-\d.eE]+", v[v.index("(") :])]
            _K[v] = (m[0] / 255, m[1] / 255, m[2] / 255, m[3] if len(m) > 3 else 1.0)
    r, g, b, q = _K[v]
    return skia.Color4f(r, g, b, max(0.0, min(1.0, q * a)))


BM = {"source-over": skia.BlendMode.kSrcOver, "screen": skia.BlendMode.kScreen, "lighter": skia.BlendMode.kPlus, "multiply": skia.BlendMode.kMultiply, "overlay": skia.BlendMode.kOverlay, "soft-light": skia.BlendMode.kSoftLight, "destination-out": skia.BlendMode.kDstOut, "source-atop": skia.BlendMode.kSrcATop}
JN = {"round": skia.Paint.kRound_Join, "miter": skia.Paint.kMiter_Join, "bevel": skia.Paint.kBevel_Join}
CP = {"round": skia.Paint.kRound_Cap, "butt": skia.Paint.kButt_Cap, "square": skia.Paint.kSquare_Cap}


def _paint(v, st):
    p = skia.Paint(AntiAlias=True)
    if isinstance(v, dict):
        a = v["a"]
        ps, cs = [q[0] for q in v["st"]], [color(q[1]) for q in v["st"]]
        if v["k"] == "L":
            p.setShader(skia.GradientShader.MakeLinear([(a[0], a[1]), (a[2], a[3])], [c.toColor() for c in cs], ps))
        else:
            p.setShader(skia.GradientShader.MakeTwoPointConical((a[0], a[1]), max(a[2], 0), (a[3], a[4]), max(a[5], 1e-3), [c.toColor() for c in cs], ps))
        p.setAlphaf(st["ga"])
    else:
        p.setColor4f(color(v, st["ga"]))
    p.setBlendMode(BM.get(st["op"], skia.BlendMode.kSrcOver))
    return p


def _arc(P, x, y, rx, ry, rot, a, b, ccw):
    t = 2 * math.pi
    d = b - a
    if not ccw:
        d = d if abs(d) <= t else math.copysign(t, d)
        if d < 0:
            d = d % t
    else:
        if d > 0:
            d = d % t - t
        d = max(d, -t)
    r = skia.Rect.MakeLTRB(-rx, -ry, rx, ry)
    q = skia.Path()
    if abs(d) >= t - 1e-6:
        q.addOval(r)
    else:
        q.addArc(r, math.degrees(a), math.degrees(d))
    q.transform(skia.Matrix().setRotate(math.degrees(rot)).postTranslate(x, y))
    if abs(d) >= t - 1e-6 or P.isEmpty():
        P.addPath(q)
    else:
        P.addPath(q, skia.Path.kExtend_AddPathMode)


def play(c, ops):
    """Повторить команды холста."""
    n0 = c.save()
    st = dict(fs="#000000", ss="#000000", lw=1.0, lj="miter", lc="butt", ga=1.0, op="source-over")
    stack, P = [], skia.Path()
    for o in ops:
        k = o[0]
        if k in st:
            st[k] = o[1]
        elif k == "M":
            P.moveTo(o[1], o[2])
        elif k == "L":
            P.lineTo(o[1], o[2]) if not P.isEmpty() else P.moveTo(o[1], o[2])
        elif k == "C":
            P.cubicTo(*o[1:])
        elif k == "Q":
            P.quadTo(*o[1:])
        elif k == "b":
            P = skia.Path()
        elif k == "z":
            P.close()
        elif k == "E":
            _arc(P, *o[1:])
        elif k == "re":
            P.addRect(skia.Rect.MakeXYWH(*o[1:]))
        elif k == "rr":
            P.addRoundRect(skia.Rect.MakeXYWH(*o[1:5]), o[5], o[5])
        elif k in ("f", "c"):
            P.setFillType(skia.PathFillType.kEvenOdd if o[1] else skia.PathFillType.kWinding)
            if k == "f":
                c.drawPath(P, _paint(st["fs"], st))
            else:
                c.clipPath(P, skia.ClipOp.kIntersect, True)
        elif k == "s":
            p = _paint(st["ss"], st)
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(st["lw"])
            p.setStrokeJoin(JN[st["lj"]])
            p.setStrokeCap(CP[st["lc"]])
            c.drawPath(P, p)
        elif k == "fr":
            c.drawRect(skia.Rect.MakeXYWH(*o[1:]), _paint(st["fs"], st))
        elif k == "save":
            stack.append(dict(st))
            c.save()
        elif k == "restore":
            if stack:
                st = stack.pop()
                c.restore()
        elif k == "tr":
            c.translate(o[1], o[2]), P.offset(-o[1], -o[2])
        elif k == "sc":
            c.scale(o[1], o[2])
            if o[1] and o[2]:
                P.transform(skia.Matrix().setScale(1 / o[1], 1 / o[2]))
        elif k == "ro":
            c.rotate(math.degrees(o[1])), P.transform(skia.Matrix().setRotate(-math.degrees(o[1])))
        elif k == "tf":
            m = skia.Matrix().setAll(o[1], o[3], o[5], o[2], o[4], o[6], 0, 0, 1)
            c.concat(m)
            i = skia.Matrix()
            if m.invert(i):
                P.transform(i)
    c.restoreToCount(n0)
