"""Общее для планов: комната, свет, оживление участков, хваты."""
from props import *
from hand import *

T = lambda f: f / FPS
POSES = D["poses"]


def room(y=2.6, bright=0.95):
    """Окно в пол с вечерним городом: стоит далеко и мягко размыто."""
    m = tex("view", emit=bright, rough=1.0)
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Specular IOR Level"].default_value = 0
    p.inputs["Base Color"].default_value = (0, 0, 0, 1)
    for l in list(m.node_tree.links):
        if l.to_socket.name == "Base Color":
            m.node_tree.links.remove(l)
    o = sheet("city", m, 5.6, 2.8, (0.1, y + 1.6, -0.62))
    o.rotation_euler = (pi / 2, 0, 0)
    fr = mat("frame dark", "2e2834", rough=0.5)
    for x in (-1.30, -0.36, 0.58, 1.52):
        box("mull", fr, (x, y, 0.0), (0.045, 0.06, 5.0), 0.004)
    return o


def lights(k=1.0, key="ffd2a0", fill="9fd6ff", kp=(-0.62, 0.62, 0.72), kw=15, fw=5.5, tw=5.0, at=(0, 0.08, 0)):
    """Тёплый свет окна сзади-слева, холодный справа, мягкий сверху."""
    return (
        area("key", kp, at, key, kw * k, 0.42),
        area("fill", (0.72, -0.30, 0.48), at, fill, fw * k, 0.75),
        area("top", (0.05, -0.25, 0.95), at, "fff3e2", tw * k, 0.85),
    )


# ------------------------------------------------------------- хваты
def pen_in_hand():
    q = POSES["pen"]["pen"]
    z = Vector(q["d"]).normalized()
    y = Vector((0.45, 0.35, -0.6))
    y = (y - z * y.dot(z)).normalized()
    return Matrix.Translation(Vector(q["p"])) @ Matrix((y.cross(z), y, z)).transposed().to_4x4()


def stamp_in_hand(yaw=0.0):
    """Печать в кулаке. yaw — поворот предплечья вокруг ручки, градусы."""
    q = POSES["fist"]["rod"]
    d = Vector(q["d"]).normalized()
    z = -d
    x = Vector((0, 0, -1))
    x = (x - z * x.dot(z)).normalized()
    M = Matrix((x, z.cross(x), z)).transposed().to_4x4()
    return Matrix.Translation(Vector(q["p"]) + d * (0.070 - 0.004)) @ M @ Matrix.Rotation(radians(yaw), 4, "Z")


HOLD = Matrix(POSES["house"]["hold"])


def TR(p, rz=0.0, rx=0.0, ry=0.0):
    return Matrix.Translation(p) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(rx, 4, "X") @ Matrix.Rotation(ry, 4, "Y")


# ------------------------------------------------------------- мелочи движения
def shake(f, hits, amp=0.006, dec=4.0):
    """Толчок камеры после ударов: hits = [(кадр, сила), ...]."""
    x = y = z = 0.0
    for h, a in hits:
        if f >= h:
            k = amp * a * exp(-(f - h) / dec)
            n = f - h
            x += k * sin(n * 2.6 + h)
            y += k * sin(n * 3.1 + 1 + h) * 0.6
            z += k * cos(n * 2.9)
    return Vector((x, y, z))


def hop(t, v, g=9.8, bounce=0.35):
    """Высота подпрыгнувшей вещи через t секунд."""
    if t <= 0:
        return 0.0
    for i in range(4):
        d = 2 * v / g
        if t < d:
            return v * t - g * t * t / 2
        t -= d
        v *= bounce
    return 0.0


def drop(o, base, f, land, h=0.34, fall=6, squash=0.16, rz=0.0, tilt=0.0):
    """Вещь падает на стол и пружинит."""
    if f < land - fall:
        key(o, f, hide=None, loc=(base[0], base[1], base[2] + h * 3), rot=(0, 0, rz), scale=1)
        return
    if f < land:
        k = (f - (land - fall)) / fall
        z = h * (1 - k * k)
        key(o, f, loc=(base[0], base[1], base[2] + z), rot=(tilt * (1 - k), tilt * 0.6 * (1 - k), rz), scale=(0.98, 0.98, 1.05))
        return
    n = f - land
    q = squash * exp(-n / 3.2) * cos(n * 1.25)
    key(o, f, loc=base, rot=(0, 0, rz), scale=(1 + q * 0.45, 1 + q * 0.45, 1 - q))


class Puffs:
    """Клубы пыли: шарики растут, разлетаются и тают."""

    def __init__(self, c, at, n=12, r=0.008, rx=0.085, ry=0.062, col="efe2cc", seed=1, life=13, up=0.012, spread=0.045):
        q = random.Random(seed)
        def soft(t):
            w = t.n("ShaderNodeLayerWeight", i_Blend=0.5)
            a = t.n("ShaderNodeMath", operation="SUBTRACT", i_0=1.0)
            t.l(w.outputs["Facing"], a.inputs[1])
            b = t.n("ShaderNodeMath", operation="POWER", i_1=1.5)
            t.l(a.outputs[0], b.inputs[0])
            c_ = t.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.34)
            t.l(b.outputs[0], c_.inputs[0])
            t.l(c_.outputs[0], t.p.inputs["Alpha"])

        m = mat(f"puff {col}", col, rough=1.0, spec=0.0, emit=0.25, fn=soft)
        self.at, self.life = at, life
        self.o = []
        for i in range(n):
            a = 2 * pi * (i + q.uniform(-0.3, 0.3)) / n
            s0 = Vector((c[0] + rx * cos(a), c[1] + ry * sin(a), c[2] + 0.002))
            d = Vector((cos(a) * spread, sin(a) * spread, up * q.uniform(0.5, 1.5)))
            o = blob("puff", m, s0, 1.0, sub=3)
            o.visible_shadow = False
            self.o.append((o, s0, d, r * q.uniform(0.9, 1.7)))

    def key(self, f):
        k = (f - self.at) / self.life
        for o, a, d, r in self.o:
            if k < 0 or k >= 1:
                key(o, f, loc=a, scale=0.00001)
            else:
                e = 1 - (1 - k) ** 3
                g = r * (1 - (1 - min(1, k * 5)) ** 2) * (1 - k**2.2)
                key(o, f, loc=a + d * e, scale=(g, g, g * 0.72))


class Drops:
    """Капли и осколки по баллистике."""

    def __init__(self, m, src, at, n=6, v=(0.5, 1.1), r=(0.0012, 0.003), seed=2, floor=0.0, out=0.35, g=9.8, stain=None):
        q = random.Random(seed)
        self.at, self.floor, self.g = at, floor, g
        self.o = []
        for i in range(n):
            a = q.uniform(0, 2 * pi)
            w = Vector((cos(a) * q.uniform(0.3, 1) * out, sin(a) * q.uniform(0.3, 1) * out, q.uniform(*v)))
            rr = q.uniform(*r)
            st = None
            if stain:
                st = lathe("stain", stain, [(0.0001, 0.0001), (rr * 1.9, 0.0001), (rr * 1.7, 0.0005), (0.0001, 0.0006)], n=18)
            self.o.append((blob("drop", m, src, 1.0, sub=2), Vector(src), w, rr, st))

    def key(self, f):
        t = T(f - self.at)
        for o, a, w, r, st in self.o:
            tl = (w.z + math.sqrt(max(0, w.z**2 + 2 * self.g * (a.z - self.floor)))) / self.g
            if t <= 0:
                key(o, f, loc=a, scale=0.00001)
            elif t < tl:
                key(o, f, loc=a + w * t - Vector((0, 0, self.g * t * t / 2)), scale=(r, r, r * 1.25))
            else:
                key(o, f, loc=(a.x + w.x * tl, a.y + w.y * tl, self.floor), scale=0.00001)
            if st:
                st.location = (a.x + w.x * tl, a.y + w.y * tl, self.floor)
                key(st, f, scale=0.00001 if t < tl else min(1, 0.5 + (t - tl) * 8))


# ------------------------------------------------------------- участки живут
P1, P2, P3 = (-0.004, 0.252), (0.006, 0.118), (-0.004, -0.016)
RZ = (0.05, -0.04, 0.03)


class Plots:
    def __init__(self, hide=()):
        """hide — какие участки не показывать в крупном плане, чтобы низ кадра был чистым."""
        self.a, self.b, self.c = plot1(), plot2(), plot3()
        for p, c, r in zip((self.a, self.b, self.c), (P1, P2, P3), RZ):
            p["e"].location = (*c, HH)
            p["e"].rotation_euler = (0, 0, r)
        self.p = (self.a, self.b, self.c)
        for i in hide:
            for o in self.p[i - 1]["e"].children_recursive:
                o.hide_render = True

    def live(self, f, tractor=None, barrier=None, turret=0.0, gun=0.0, recoil=0.0, beam=None, heads=(0, 0, 0), turn=(0, 0, 0), hops=(0, 0, 0)):
        t = T(f)
        # трактор ездит вдоль грядок
        x = tractor if tractor is not None else -0.044 + 0.030 * t % 0.10
        tr = self.a["tractor"]
        key(tr, f, loc=(x, -0.0140, 0.0002 + 0.0003 * abs(sin(t * 30))))
        for w, r in self.a["wheels"]:
            key(w, f, rot=(0, x / r, 0))
        b = self.b
        key(b["dish"], f, rot=(0, 0, 2.2 * t))
        a = radians(74) if barrier is None else radians(74 * (1 - barrier))
        key(b["barrier"], f, rot=(0, a, 0))
        key(b["turret"], f, rot=(0, 0, turret))
        key(b["gun"], f, loc=(0, -0.0070 + 0.006 * recoil, 0.0030), rot=(-gun, 0, 0))
        if beam is None:
            key(b["lamp"], f, rot=(radians(-38), 0, 0.75 * sin(t * 1.7)))
        else:
            b["lamp"].rotation_mode = "QUATERNION"
            key(b["lamp"], f, rot=tuple(beam))
        for i, c in enumerate(self.c["cows"]):
            q = 0.10 * sin(t * 3 + i * 2)
            key(c["head"], f, rot=(0, radians(26) * (1 - heads[i]) - radians(34) * heads[i] + q * (1 - heads[i]), turn[i]))
            l = c["e"].get("base")
            if l is None:
                c["e"]["base"] = tuple(c["e"].location)
                l = c["e"]["base"]
            key(c["e"], f, loc=(l[0], l[1], l[2] + hops[i]))


class HouseHand:
    """Домик в пальцах: рука держит его за торцы."""

    def __init__(self, name="you", yaw=62, **k):
        self.h = Hand(name, "R", **k)
        self.house, self.parts = house()
        self.yaw = radians(yaw)
        self.bottom = self.house["bottom"]

    def key(self, f, p, rz=0.0, rx=0.0, ry=0.0, pose="house", grip=True, arm=(0, 0, 0)):
        M = TR(p, self.yaw + rz) @ Matrix.Rotation(rx, 4, "X") @ Matrix.Rotation(ry, 4, "Y")
        if grip:
            key(self.house, f, M=M)
        self.h.pose(pose, f, arm)
        self.h.put(M @ HOLD.inverted(), f)
        return M


YOU = dict(suit="2450a4", cuff="f7f4ec", tone="eba680", flush="dd6e50")
BOSS = dict(suit="35323c", stripe=("6a6674", 9.0), cuff="f2efe8", tone="dda07c", flush="c9654a", age=1.0, nails="e2ab8c", link_=True, ring="little")
