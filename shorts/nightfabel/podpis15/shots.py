"""Планы пробы. Кадры общие: 0…449, 30 в секунду. Каждый план сам строит сцену и ставит ключи.

blender -b --factory-startup --python shots.py -- план [кадры] ширина проб папка
"""
import sys, os, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look
from sets import *

PLAN = {}


def shot(a, b):
    def w(fn):
        PLAN[fn.__name__] = (a, b, fn)
        return fn

    return w


# место договора и начало линии подписи одинаковы в первом и последнем плане
PAPER = (0.052, 0.108, 0)
PRZ = radians(-3)
SIG0 = (-0.0835, -0.1030)
CAM0 = ((0.020, -0.262, 0.372), (0.004, 0.024, 0.006))
CUP = (-0.040, 0.350, 0)
CLIPS = [((-0.066, -0.110, 0.0008), 0.5), ((-0.038, -0.128, 0.0008), 1.5), ((0.006, -0.116, 0.0008), 2.5), ((0.072, -0.122, 0.0008), 3.5)]
# скрепки на пустом столе и точка, откуда камера смотрит на участки: конец первого плана совпадает с началом второго
# оттиски «ОДОБРЕНО» на обложке папки: место, наклон, размер
PRINTS = [(-0.040, 0.095, 12), (0.050, 0.060, -9), (-0.045, 0.004, -12), (0.046, -0.036, 8), (-0.042, -0.082, 9), (0.048, -0.124, -8)]
PRINT = (0.112, 0.0358)
CLIPS2 = [((-0.118, 0.17, 0.0008), 0.5), ((0.112, 0.06, 0.0008), 1.9), ((0.105, 0.20, 0.0008), 2.8), ((-0.108, 0.05, 0.0008), 1.2)]
CAM2 = ((0.040, -0.075, 0.330), (0.0, 0.205, 0.0))
WRITE = dict(y=(-0.60, 0.72, -0.34), z=(0.42, 0.02, 0.90))


class Writer:
    """Твоя рука с пером: кисть встаёт так, чтобы кончик пера был в нужной точке."""

    def __init__(self):
        self.h = Hand("you", "R", **YOU)
        self.p = pen()
        self.pi = pen_in_hand()
        self.R = frame(None, WRITE["y"], WRITE["z"])

    def key(self, f, tip, pose="pen", roll=(0, 0, 0), hold=True, arm=(0, 0, 0)):
        R = Euler(roll).to_matrix().to_4x4() @ self.R
        M = Matrix.Translation(Vector(tip) - (R @ self.pi).translation) @ R
        self.h.pose(pose, f, arm)
        self.h.put(M, f)
        if hold:
            key(self.p, f, M=M @ self.pi)
        return M @ self.pi


@shot(0, 54)
def s1():
    """«Тебя уволят за эту подпись»: роспись, удар печатью, перо выпадает."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights()
    F = Folder(PAPER, PRZ)
    F.hinge.rotation_euler = (0, radians(-180), 0)
    bpy.context.view_layer.update()
    W = F.e.matrix_world.copy()
    z = F.z + 0.0002
    sig = Signature(F.e, SIG0, z)
    ctr = W @ Vector((SIG0[0] + 0.041, SIG0[1] + 0.010, z))
    w = Writer()
    st = stamp()
    bh = Hand("boss", "R", **BOSS)
    si = stamp_in_hand(32).inverted()
    pr = sheet("print", tex("uvolen", alpha=True, rough=0.45), 0.094, 0.0376, ctr + Vector((0, 0, 0.0005)))
    PR = radians(9)
    pr.rotation_euler = (0, 0, PR)
    cof, cup, liq = coffee(CUP)
    dr = Drops(mat("coffee drop", "5a2a12", rough=0.1, coat=0.6), (CUP[0], CUP[1], 0.058), 17, 9, (0.55, 1.25), (0.0014, 0.0034), 5, 0.0006, 0.30)
    red = mat("redink", "c81a18", rough=0.25, coat=0.4)
    rd = Drops(red, (ctr.x, ctr.y, z + 0.004), 17, 13, (0.35, 0.95), (0.0005, 0.0011), 21, z, 0.36, stain=red)
    cl = [paperclip(brass(), c, r) for c, r in CLIPS]
    c0 = [tuple(o.location) for o in cl]
    blot = lathe("blot", mat("ink", "10236e", rough=0.16, coat=0.5), [(0.0001, 0.0001), (0.0044, 0.0001), (0.0040, 0.0006), (0.0001, 0.0008)], (ctr.x + 0.062, ctr.y - 0.012, z), 26)
    # папку со всем, что на ней, шеф утаскивает к себе
    pull = empty("pull")
    for o in [F.e, pr, blot, w.p] + [x for d in rd.o for x in (d[0], d[4])]:
        o.parent = pull
    c2 = [paperclip(brass(), c, r) for c, r in CLIPS2]
    cam = camera(42, 13)
    H, J = 17, 14
    rest = None
    for f in range(-1, 56):
        k = min(1, max(0, (f + 1) / 14))
        sig.key(k, f)
        tip = W @ sig.at(k)
        n = f - H
        if f < J:
            w.key(f, tip, roll=(0.03 * sin(f * 0.9), 0, 0.05 * sin(f * 0.55)))
        else:
            # рука отдёргивается за миг до удара, пальцы разжимаются, перо падает и катится
            a = outc(f, J, 20)
            q = tip + Vector((0.050 * a + 0.030 * ease(n, 10, 30), -0.030 * a - 0.035 * ease(n, 10, 30), 0.026 * a + 0.014 * ease(n, 8, 24))) + Vector((0.20, -0.16, 0)) * ease(f, 42, 48)
            q += Vector((sin(f * 2.3), cos(f * 2.9), sin(f * 3.7))) * 0.0009 * ease(n, 5, 9)
            g = ease(n, 5, 9)
            m = w.key(f, q, [("pen", 1 - g), ("relax", g)], roll=(0.10 * a, 0.05 * a, -0.10 * a), hold=n < 6)
            if n == 5:
                rest = m.copy()
            if n >= 6:
                t = T(n - 5)
                l, r, _ = rest.decompose()
                fl = z + 0.0062
                end = Vector((ctr.x + 0.052, ctr.y - 0.016, fl))
                u_ = min(1, t / 0.14)
                ro = ease(n, 9, 30)
                lie = Vector((0.92, -0.38, 0.035)).to_track_quat("Z", "Y")
                L = l.lerp(end, u_)
                L.z = max(fl, l.z + 0.10 * t - 4.9 * t * t) + 0.004 * abs(sin((n - 9) * 0.9)) * exp(-(n - 9) / 3) * (n > 9)
                L += Vector((-0.004, -0.020, 0)) * ro
                key(w.p, f, M=Matrix.Translation(L) @ r.slerp(lie, u_).to_matrix().to_4x4() @ Matrix.Rotation(-ro * 5.0, 4, "Z"))
        key(blot, f, scale=0.00001 if n < 10 else 0.4 + 0.6 * outc(n, 10, 18))
        # печать
        up = Vector((-0.050, 0.150, 0.235))
        if f <= 12:
            a = ease(f, 0, 12)
            p, tl = up + Vector((-0.02, 0.10, 0.03)) * (1 - a), radians(-26 - 8 * a)
        elif f <= H:
            a = inc(f, 12, H)
            p, tl = up * (1 - a), radians(-34) * (1 - a)
        elif f <= 25:
            p, tl = Vector((0, 0, -0.0004)), radians(1.2) * sin(n * 1.5) * exp(-n / 3)
        else:
            a = ease(f, 25, 37)
            p, tl = Vector((-0.07, 0.24, 0.27)) * a + Vector((-0.05, 0.40, 0.25)) * ease(f, 38, 46), radians(-30) * a
        M = TR(ctr + p + Vector((0, 0, 0.0006)), PR, tl)
        key(st, f, M=M)
        bh.pose("fist", f, (0, -14, 0))
        bh.put(M @ si, f)
        key(pr, f, hide=f < H + 2)
        # вещи на столе подпрыгивают
        t = T(n)
        key(cof, f, loc=(CUP[0], CUP[1], hop(t, 0.30)), rot=(0.10 * exp(-max(0, n) / 4) * sin(n * 1.3) if n > 0 else 0, 0.12 * exp(-max(0, n) / 4) * sin(n * 1.1) if n > 0 else 0, 0.6))
        key(liq, f, rot=(0.16 * exp(-max(0, n) / 9) * sin(n * 0.95) if n > 0 else 0, 0.13 * exp(-max(0, n) / 9) * cos(n * 0.85) if n > 0 else 0, 0))
        key(cof, f, scale=1 if f < 46 else 0.00001)
        key(pull, f, loc=Vector((-0.02, 0.92, 0)) * (min(1, max(0, (f - 47) / 7)) ** 2))
        dr.key(f)
        rd.key(f)
        for i, (o, c) in enumerate(zip(cl, c0)):
            v = 0.62 + 0.16 * i
            hh = hop(t, v)
            fly = min(1, max(0, t) / (2 * v / 9.8))
            key(o, f, loc=(c[0] + 0.02 * (i - 1.5) * fly, c[1] + 0.014 * fly, c[2] + hh), rot=(fly * 2 * pi * (1 if i % 2 else -1), 0, 0.5 + i + fly * 1.4), scale=1 if f < 47 else 0.00001)
        for i, o in enumerate(c2):
            key(o, f, loc=CLIPS2[i][0], rot=(0, 0, 0.7 * i), scale=1 if f >= 46 else 0.00001)
        # камера: спокойно, удар, наезд на красный оттиск
        a = ease(f, 0, 17) * 0.08 + 0.80 * ease(f, 21, 40) + 0.12 * ease(f, 36, 54)
        e = Vector(CAM0[0]).lerp(ctr + Vector((0.010, -0.128, 0.176)), a)
        at = Vector(CAM0[1]).lerp(ctr + Vector((0.004, -0.018, 0)), a)
        sh = shake(f, [(H, 1.5)], 0.007, 4.5)
        # папка уезжает, камера поднимается туда, где упадут участки
        b = ease(f, 46, 54)
        e, at = e.lerp(Vector(CAM2[0]), b), at.lerp(Vector(CAM2[1]), b)
        shoot(cam, e + sh, at + sh * 0.5, f, roll=(2.5 * a + sh.x * 260) * (1 - b) - 1.5 * b, focus=(ctr + Vector((0, 0, 0.01))).lerp(Vector((0, 0.24, 0.02)), b), lens=42 + 4 * b, up=0.075 * b)


@shot(54, 93)
def s2():
    """«Смотри внимательно»: на стол по одному падают три участка."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights()
    P = Plots()
    L = (56, 65, 73)
    pf = [Puffs((*c, 0.002), l, 28, 0.0150, 0.080, 0.058, "e8d6b4", i + 2, 16, 0.010, 0.040) for i, (c, l) in enumerate(zip((P1, P2, P3), L))]
    ds = [Drops(m_, (*c, 0.004), l, 14, (0.5, 1.5), (0.0010, 0.0026), 30 + i, 0.0, 0.75) for i, (c, l) in enumerate(zip((P1, P2, P3), L)) for m_ in (soil(),)]
    cl = [paperclip(brass(), c, r) for c, r in CLIPS2]
    c0 = [tuple(o.location) for o in cl]
    cam = camera(46, 13)
    for f in range(53, 95):
        for p, c, l, r, i in zip(P.p, (P1, P2, P3), L, RZ, range(3)):
            drop(p["e"], (*c, HH), f, l, (0.15, 0.36, 0.36)[i], 6, 0.20, r, 0.25 * (-1) ** i)
        P.live(f, tractor=-0.050 + 0.0011 * max(0, f - 57), hops=[hop(T(f - 73 - i), 0.42 + 0.1 * i) for i in range(3)])
        for q in pf + ds:
            q.key(f)
        for i, (o, c) in enumerate(zip(cl, c0)):
            z = sum(hop(T(f - l), 0.40 + 0.08 * ((i + j) % 3)) for j, l in enumerate(L) if f >= l and (j == 2 or f < L[j + 1]))
            key(o, f, loc=(c[0], c[1], c[2] + z), rot=(z * 60, 0, 0.7 * i + z * 40))
        a = ease(f, 54, 80)
        b = ease(f, 76, 94)
        # начинаем близко у первого участка и отъезжаем, пока падают остальные
        e = Vector(path(f, [(54, CAM2[0]), (62, (0.034, -0.110, 0.335)), (72, (0.020, -0.375, 0.440)), (80, (0.026, -0.380, 0.420)), (94, (0.055, -0.340, 0.345))]))
        at = Vector(path(f, [(54, CAM2[1]), (62, (0.0, 0.190, 0.0)), (72, (0.0, 0.066, 0.0)), (94, (0.0, 0.070, 0.010))]))
        sh = shake(f, [(l, 0.8 + 0.25 * i) for i, l in enumerate(L)], 0.006, 3.5)
        shoot(cam, e + sh, at + sh * 0.4, f, roll=-1.5 + 2.5 * a, focus=(0, path(f, [(60, 0.24), (72, 0.09)]), 0.02), up=0.075)


def look_at(frm, to, up="Y"):
    return (Vector(to) - Vector(frm)).to_track_quat("-Z", up)


def over(c, r=0.0):
    """Точка участка в мире."""
    return lambda x, y, z: Vector((c[0] + x, c[1] + y, HH + z))


@shot(93, 123)
def s3a():
    """«На каком из этих»: домик над теплицами, трактор удирает от тени."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, 0.25, 0))
    P = Plots((2, 3))
    H = HouseHand(**YOU)
    cam = camera(43, 11)
    w = over(P1)
    for f in range(92, 125):
        a = outc(f, 93, 103)
        d = ease(f, 116, 124)
        p = w(-0.030 + 0.040 * a, -0.010 + 0.004 * a, 0.150 - 0.094 * a) + Vector((0, -0.05, 0.10)) * d
        p += Vector((0.010 * sin((f - 100) * 0.42), 0, 0.006 * sin((f - 100) * 0.62))) * ease(f, 101, 105) * (1 - d)
        H.key(f, p, rz=0.10 * sin(f * 0.21), rx=0.05 * sin(f * 0.33), ry=0.10 * (1 - a), arm=(6 * sin(f * 0.2), 0, 0))
        x = path(f, [(92, -0.052), (103, -0.020), (107, -0.020), (118, 0.052)])
        P.live(f, tractor=x)
        k = (f - 93) / 30
        shoot(cam, w(0.060 - 0.040 * k, -0.300 + 0.018 * k, 0.215), w(-0.002, -0.016, 0.028), f, roll=1.5 - 2 * k, focus=w(0, -0.02, 0.02), up=0.085)


def burst(c):
    """Вспышка выстрела: колючая звезда."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    r = random.Random(3)
    for v in bm.verts:
        v.co *= 1.25 if r.random() < 0.33 else 0.50
    me = bpy.data.meshes.new("burst")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat("flash", "ffd24a", emit=7.0))
    o = link(bpy.data.objects.new("burst", me))
    o.location = c
    return o


@shot(123, 153)
def s3b():
    """«участков ты бы не стал»: военная часть закрывает шлагбаум и целится в домик."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, 0.12, 0))
    P = Plots((3,))
    H = HouseHand(**YOU)
    cam = camera(43, 11)
    w = over(P2)
    B = 142
    pf = Puffs((P2[0] + 0.036, P2[1] - 0.022, HH + 0.026), B, 10, 0.0085, 0.004, 0.004, "f4ead8", 4, 13, 0.022, 0.018)
    fl = burst(w(0.036, -0.016, 0.0225))
    ball = blob("ball", mat("shell", "2a2c30", rough=0.4, coat=0.4), w(0, 0, 0), 1.0, sub=2)
    lamp0 = w(-0.050, 0.016, 0.037)
    tank = w(0.034, 0.013, 0.0106)
    for f in range(122, 155):
        a = outc(f, 122, 131)
        n = f - B
        j = outc(n, 1, 6) if n > 0 else 0
        p = w(-0.050 + 0.040 * a, -0.012, 0.150 - 0.086 * a)
        p += Vector((0.005 * sin(f * 0.5), 0, 0.005 * sin(f * 0.7))) * a * (1 - j)
        p += Vector((-0.030, 0.010, 0.050)) * j + Vector((sin(f * 2.4), 0, cos(f * 3.1))) * 0.0016 * j
        H.key(f, p, rz=0.06 * sin(f * 0.3) - 0.25 * j, rx=0.18 * j, ry=-0.20 * j, arm=(8 * j, 0, 0))
        q = p - tank
        ta = math.atan2(q.x, -q.y)
        el = math.atan2(q.z, math.hypot(q.x, q.y))
        k = ease(f, 127, 137)
        beam = Quaternion((1, 0, 0), radians(-38)).slerp(look_at(lamp0, p), ease(f, 125, 131))
        P.live(f, barrier=min(1, inc(f, 127, 131) + 0.06 * exp(-max(0, f - 131) / 2) * sin(f)) if f < 131 else 1 - 0.10 * exp(-(f - 131) / 2.5) * abs(sin((f - 131) * 1.2)), turret=ta * k, gun=el * 0.55 * k, recoil=exp(-n / 3) if n >= 0 else 0, beam=beam)
        pf.key(f)
        key(fl, f, scale=0.00001 if n not in (0, 1, 2) else (0.0150, 0.0110, 0.0050)[n])
        if 0 <= n <= 5:
            g = tank + Vector((0.004, -0.024, 0.012))
            key(ball, f, loc=g.lerp(p + Vector((0.03, 0.02, 0.05)), n / 3.0), scale=0.0019)
        else:
            key(ball, f, loc=tank, scale=0.00001)
        kk = (f - 123) / 30
        sh = shake(f, [(131, 0.35), (B, 0.9)], 0.005, 3.5)
        shoot(cam, w(0.066 - 0.036 * kk, -0.292, 0.200) + sh, w(0.0, -0.014, 0.028) + sh * 0.4, f, roll=-2 + 2 * kk, focus=w(0, -0.02, 0.02), up=0.085)


@shot(153, 177)
def s3c():
    """«стал строить»: домик опускают к коровам, все три поднимают головы."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, -0.02, 0))
    P = Plots()
    H = HouseHand(**YOU)
    cam = camera(43, 11)
    w = over(P3)
    for f in range(152, 179):
        a = outc(f, 152, 161)
        d = ease(f, 171, 179)
        p = w(-0.034 + 0.046 * a, 0.000, 0.140 - 0.090 * a) + Vector((0, 0, 0.07)) * d
        p += Vector((0.006 * sin(f * 0.5), 0, 0.004 * sin(f * 0.8))) * a
        H.key(f, p, rz=0.08 * sin(f * 0.27), rx=0.04 * sin(f * 0.4), arm=(4 * sin(f * 0.25), 0, 0))
        hs = [ease(f, 157 + 2 * i, 161 + 2 * i) for i in range(3)]
        mo = 0.35 * max(0, sin((f - 164) * 0.7)) if 164 <= f <= 173 else 0
        P.live(f, barrier=1, heads=[h + (mo if i == 1 else 0) for i, h in enumerate(hs)], turn=(0.35 * hs[0], -0.15 * hs[1], -0.45 * hs[2]), hops=[hop(T(f - 158 - 3 * i), 0.30 + 0.12 * (i == 1)) for i in range(3)])
        k = (f - 153) / 24
        shoot(cam, w(0.060 - 0.030 * k, -0.292, 0.196 - 0.014 * k), w(-0.002, -0.016, 0.026), f, roll=1.5 - 2 * k, focus=w(0, -0.022, 0.018), up=0.085)


CLK = (0.036, 0.372, 0)


def clock_pose(C, f, flips):
    for i, a in enumerate(flips):
        n = f - a
        k = 0.0 if n <= 0 else (inc(n, 0, 5) if n < 5 else 1 - 0.05 * exp(-(n - 5) / 1.6) * abs(cos((n - 5) * 1.1)))
        C.flip(i, k, f)


FL = (208, 233, 257)


@shot(177, 201)
def s3d():
    """«дом?» и тишина: рука мечется над тремя участками, на стол падают часы."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights()
    P = Plots()
    H = HouseHand(yaw=24, **YOU)
    C = Clock()
    ln = 188
    pf = Puffs((CLK[0], CLK[1] + 0.03, 0.002), ln, 14, 0.012, 0.080, 0.050, "f3e4c8", 6, 13, 0.012, 0.050)
    cam = camera(40, 13)
    for f in range(176, 203):
        p = path(f, [(176, (-0.010, P3[1] - 0.020, 0.125)), (182, (0.010, P2[1] - 0.020, 0.095)), (188, (-0.006, P1[1] - 0.030, 0.105)), (194, (0.012, P2[1] - 0.016, 0.095)), (202, (0.0, P3[1] - 0.010, 0.092))])
        H.key(f, Vector(p), rz=0.10 * sin(f * 0.5), rx=0.08 * sin(f * 0.7), ry=0.08 * cos(f * 0.6), arm=(8 * sin(f * 0.4), 0, 0))
        P.live(f, barrier=1, turret=0.5 * sin(f * 0.3), gun=0.2, heads=(1, 1, 1), hops=[hop(T(f - ln - i), 0.35) for i in range(3)])
        drop(C.e, CLK, f, ln, 0.40, 6, 0.12, 0.0, 0.0)
        clock_pose(C, f, FL)
        pf.key(f)
        k = ease(f, 177, 201)
        sh = shake(f, [(ln, 1.0)], 0.006, 4)
        shoot(cam, Vector((0.060 - 0.03 * k, -0.460, 0.430 - 0.05 * k)) + sh, Vector((0, 0.120, 0.030 + 0.02 * k)) + sh * 0.4, f, roll=1.5 - 1.5 * k, focus=(0, 0.12, 0.05), up=0.10)


def slap(h, p, f, lift, back=0.0, lean=0.0):
    """Ладонь шефа сверху: подушечки пальцев приходят в точку p, lift — на сколько рука выше."""
    R = frame(None, (0.16, -0.93, -0.34 - lean), (0.10, 0.0, 1.0))
    c = Vector((-0.030, 0.158, -0.018))
    h.pose("press", f, (-10, 8, 0))
    h.put(Matrix.Translation(Vector(p) + Vector((-0.02 * back, 0.10 * back, lift)) - R @ c) @ R, f)


@shot(201, 221)
def s4a():
    """«Я дал тебе»: шеф хлопает по кнопке часов, 3 перекидывается на 2."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, 0.32, 0.05))
    P = Plots()
    C = Clock()
    bh = Hand("boss", "R", **BOSS)
    cam = camera(50, 4.5)
    H = 206
    for f in range(200, 223):
        n = f - H
        m = f - FL[0] - 5
        q = 0.075 * exp(-max(0, n) / 2.6) * cos(max(0, n) * 1.35) if n >= 0 else 0.0
        z = hop(T(m), 0.10) if m > 0 else 0
        key(C.e, f, loc=(CLK[0], CLK[1], CLK[2] + z), rot=(0, 0, 0.012 * exp(-max(0, m) / 3) * sin(m * 1.7) if m > 0 else 0), scale=(1 + q * 0.4, 1 + q * 0.4, 1 - q))
        clock_pose(C, f, FL)
        P.live(f, barrier=1, heads=(1, 1, 1))
        top = (CLK[0], CLK[1] + 0.026, CLK[2] + z + 0.172 * (1 - q))
        if n < 0:
            k = inc(f, 199, H)
            slap(bh, top, f, 0.105 * (1 - k), 0.7 * (1 - k), -0.45 * (1 - k))
        else:
            k = ease(f, H + 4, H + 13)
            slap(bh, top, f, 0.20 * k, 1.3 * k, -0.45 * k)
        k = ease(f, 201, 224)
        sh = shake(f, [(H, 1.0), (FL[0] + 5, 0.5)], 0.004, 3)
        shoot(cam, Vector((0.095 - 0.05 * k, -0.200 + 0.120 * k, 0.250 - 0.04 * k)) + sh, Vector((CLK[0] - 0.004, 0.352, 0.098 - 0.006 * k)) + sh * 0.4, f, roll=2 - 3 * k, focus=(CLK[0], 0.360, 0.085), up=0.05)


@shot(221, 247)
def s4b():
    """«дал тебе»: домик мечется туда-сюда, 2 перекидывается на 1."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights()
    P = Plots()
    C = Clock()
    C.e.location = CLK
    H = HouseHand(yaw=20, **YOU)
    cam = camera(40, 12)
    for f in range(220, 249):
        clock_pose(C, f, FL)
        q = [(220, (-0.024, P2[1] - 0.016, 0.082)), (225, (0.020, P1[1] - 0.034, 0.092)), (229, (0.0, P2[1] - 0.030, 0.088)), (233, (0.022, P3[1] - 0.012, 0.086)), (238, (-0.020, P2[1] - 0.020, 0.084)), (243, (0.026, P1[1] - 0.035, 0.092)), (248, (0.0, P2[1] - 0.012, 0.088))]
        p = Vector(path(f, q))
        v = Vector(path(f + 1, q)) - Vector(path(f - 1, q))
        H.key(f, p, rz=0.10 * sin(f * 0.8), rx=v.y * 4.0, ry=v.x * 5, arm=(v.y * 180, 0, 0))
        P.live(f, barrier=1, turret=0.6 * sin(f * 0.7), gun=0.2, heads=(1, 1, 1), turn=(0.5 * sin(f * 0.6),) * 3)
        k = (f - 221) / 26
        shoot(cam, Vector((0.070 - 0.05 * k, -0.440 + 0.03 * k, 0.350)), Vector((0, 0.130, 0.045)), f, roll=-3 + 5 * k, focus=(0, 0.12, 0.06), up=0.11)


@shot(247, 268)
def s4c():
    """«три секунды»: единица, потом ноль и звонок."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, 0.32, 0.05))
    P = Plots()
    C = Clock()
    cam = camera(50, 4.5)
    Z = FL[2] + 5
    for f in range(246, 270):
        clock_pose(C, f, FL)
        n = f - FL[2] - 2
        r = 1 if n >= 0 else 0
        key(C.e, f, loc=(CLK[0] + 0.0022 * r * (-1) ** f, CLK[1], 0.003 * r * abs(sin(f * 1.9))), rot=(0, 0.035 * r * (-1) ** (f // 1), 0.03 * r * sin(f * 2.2)))
        P.live(f, barrier=1, heads=(1, 1, 1))
        k = ease(f, 247, 266)
        sh = shake(f, [(FL[2] + 2, 0.8)], 0.004, 6)
        shoot(cam, Vector((-0.055 + 0.080 * k, -0.085 + 0.105 * k, 0.200 - 0.045 * k)) + sh, Vector((CLK[0], 0.352, 0.084)) + sh * 0.4, f, roll=-2 + 2 * k, focus=(CLK[0], 0.360, 0.085), up=0.075)


@shot(268, 282)
def s4d():
    """Ноль: домик выскальзывает и разлетается о ворота части."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights(at=(0, 0.10, 0))
    P = Plots((3,))
    H = HouseHand(**YOU)
    cam = camera(43, 11)
    w = over(P2)
    hit = 273
    top = w(0.004, -0.040, 0.082)
    low = w(0.004, -0.040, -H.bottom + 0.001)
    pf = Puffs((low.x, low.y, HH + 0.002), hit, 16, 0.0100, 0.020, 0.016, "efe2cc", 9, 14, 0.018, 0.038)
    q = random.Random(4)
    # у каждой части своё место, скорость и вращение
    H.key(267, top)
    bpy.context.view_layer.update()
    base = [(o, o.matrix_world.copy()) for o in H.parts]
    fly = []
    for o, M in base:
        d = M.translation - top
        a = math.atan2(d.y, d.x) + q.uniform(-0.5, 0.5)
        sp = q.uniform(0.12, 0.30)
        fly.append((Vector((cos(a) * sp, sin(a) * sp - 0.09, q.uniform(0.45, 0.95))), Vector((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1))).normalized(), q.uniform(6, 15)))
    for o, _ in base:
        o.parent = None
    dr = Drops(mat("brick", "b8593a", rough=0.8), low, hit, 12, (0.4, 1.1), (0.0008, 0.0020), 8, HH + 0.001, 0.40)
    for f in range(267, 284):
        n = f - hit
        go = ease(f, 268, 271)
        for (o, M), (v, ax, om) in zip(base, fly):
            fall = min(1, max(0, (f - 268) / (hit - 268)))
            D_ = Matrix.Translation(Vector((0, 0, (low.z - top.z) * fall * fall)))
            if n <= 0:
                key(o, f, M=D_ @ M)
            else:
                t = T(n) * 0.85
                p = M.translation + Vector((0, 0, low.z - top.z)) + v * t - Vector((0, 0, 4.9 * t * t))
                gz = HH + 0.0035 if abs(p.x - P2[0]) < W / 2 and abs(p.y - P2[1]) < DP / 2 else 0.003
                p.z = max(gz, p.z)
                key(o, f, M=Matrix.Translation(p) @ Matrix.Rotation(om * t, 4, ax) @ M.to_3x3().to_4x4())
        a = outc(f, 270, 277)
        H.key(f, top + Vector((-0.02, 0.02, 0.055)) * a, pose=[("house", 1 - go), ("relax", go)], grip=False, rz=-0.1 * a, arm=(10 * a, 0, 0))
        P.live(f, barrier=1, turret=-0.2, gun=0.1, heads=(1, 1, 1))
        pf.key(f)
        dr.key(f)
        k = (f - 268) / 14
        sh = shake(f, [(hit, 1.1)], 0.005, 4)
        shoot(cam, w(0.045, -0.292 + 0.02 * k, 0.190) + sh, w(0.0, -0.024, 0.022) + sh * 0.4, f, roll=1, focus=w(0, -0.045, 0.012), up=0.075)


# ------------------------------------------------------------- недели
def sky_mix():
    """Одно небо на троих: день, закат, ночь; доли меняются по кадрам."""
    m = bpy.data.materials.new("skymix")
    m.use_nodes = True
    t = Nt(m)
    I = []
    for n in ("day", "dusk", "night"):
        im = bpy.data.images.load(TEX + n + ".png", check_existing=True)
        I.append(t.n("ShaderNodeTexImage", image=im, extension="EXTEND"))
    v = [t.n("ShaderNodeValue") for _ in range(3)]
    a = t.n("ShaderNodeMix", data_type="RGBA")
    b = t.n("ShaderNodeMix", data_type="RGBA")
    t.l(v[0].outputs[0], a.inputs[0])
    t.l(I[0].outputs[0], a.inputs[6])
    t.l(I[1].outputs[0], a.inputs[7])
    t.l(v[1].outputs[0], b.inputs[0])
    t.l(a.outputs[2], b.inputs[6])
    t.l(I[2].outputs[0], b.inputs[7])
    t.p.inputs["Base Color"].default_value = (0, 0, 0, 1)
    t.p.inputs["Specular IOR Level"].default_value = 0
    t.l(b.outputs[2], t.p.inputs["Emission Color"])
    t.l(v[2].outputs[0], t.p.inputs["Emission Strength"])
    m.cycles.emission_sampling = "NONE"

    def k(f, dusk, night, power):
        for x, y in zip(v, (dusk, night, power)):
            x.outputs[0].default_value = y
            x.outputs[0].keyframe_insert("default_value", frame=f)

    return m, k


DAY = 14  # кадров на сутки


@shot(282, 365)
def s5():
    """«А в банке у тебя было несколько недель»: дни мелькают, листы летят, папку никто не открыл."""
    stage(sky="8fa6c8", power=0.42)
    desk(pad=(0.0, 0.09), size=(0.66, 0.50))
    sm, sk = sky_mix()
    o = sheet("city", sm, 4.6, 4.6, (0, 3.4, 0.55))
    o.rotation_euler = (pi / 2, 0, 0)
    fr = mat("frame light", "e9dfce", rough=0.5)
    for x in (-0.62, 0.0, 0.62):
        box("mull", fr, (x, 1.15, 0.6), (0.030, 0.04, 2.2), 0.003)
    box("mulh", fr, (0, 1.15, 0.52), (2.6, 0.04, 0.026), 0.003)
    box("sill", fr, (0, 1.05, -0.02), (2.8, 0.26, 0.05), 0.006)
    lt = lights(0.55, at=(0, 0.1, 0))
    su = sun("sun", (0, 0, -1), "fff0d0", 3.0, 4.0)
    su.visible_glossy = False  # иначе лак стола раз в день вспыхивает белым под титрами
    F = Folder((0.012, 0.030, 0), radians(-7), page=False)
    F.hinge.rotation_euler = (0, radians(-1.5), 0)
    # календарь на подставке
    st = empty("cal", (-0.118, 0.255, 0))
    st.rotation_euler = (radians(74), 0, radians(14))
    wd = wood("calw", "a8602c", "7a4018", (4, 12), 0.35, 0.4)
    box("cb", wd, (0, 0.074, -0.006), (0.126, 0.160, 0.010), 0.003, parent=st)
    box("cc", brass(), (0, 0.146, 0.006), (0.110, 0.012, 0.016), 0.002, parent=st)
    N = 23
    pg = []
    q = random.Random(11)
    bpy.context.view_layer.update()
    S = st.matrix_world.copy()
    for i in range(1, N + 2):
        c = calendar_page(i, bend=0.010)
        c.data.transform(Matrix.Translation((0, -0.0645, 0)))
        base = S @ Matrix.Translation((0, 0.140, 0.0006 + (N + 1 - i) * 0.0003))
        pg.append((c, base, Vector((q.uniform(0.10, 0.50), q.uniform(-1.25, -0.75), q.uniform(0.35, 0.95))), Vector((q.uniform(-1, 1), q.uniform(-0.4, 0.4), q.uniform(-1, 1))).normalized(), q.uniform(5, 11)))
    tear = [286 + i * 3.35 for i in range(N)]
    # чашки: по одной в день, первая — на папку
    spots = [(0.062, 0.110, F.top), (-0.056, -0.052, F.top), (0.165, 0.030, 0), (0.100, -0.078, 0), (-0.150, 0.030, 0), (0.176, 0.175, 0)]
    cups = [coffee(p, tone, 0.92) for p, tone in zip(spots, ("f6f1e8", "2f7f86", "f0c25a", "f6f1e8", "d9584a", "2f7f86"))]
    land_ = [285 + DAY * i for i in range(6)]
    cam = camera(34, 11)
    for f in range(281, 367):
        d = ((f - 282) / DAY) % 1.0  # 0 утро, 0.5 закат, 0.6–1 ночь
        nt = ease(d, 0.52, 0.62) * (1 - ease(d, 0.90, 1.0))
        du = ease(d, 0.30, 0.48) * (1 - ease(d, 0.94, 1.0))
        sk(f, du, nt, 1.0 - 0.25 * nt)
        an = pi * (0.10 + 0.80 * min(1, d / 0.55))
        dr = Vector((-cos(an) * -0.9, -0.55, -max(0.12, sin(an)) * 0.9))
        su.rotation_mode = "QUATERNION"
        key(su, f, rot=tuple(Vector((cos(an) * -1.0 * -1, -0.55, -0.35 - 0.75 * sin(an))).to_track_quat("-Z", "Y")))
        su.data.energy = 4.2 * (1 - nt) * (0.35 + 0.65 * sin(an))
        su.data.keyframe_insert("energy", frame=f)
        c0, c1 = Vector(lin("fff2d8")), Vector(lin("ff9a50"))
        su.data.color = c0.lerp(c1, max(du, ease(d, 0.12, 0.0)))
        su.data.keyframe_insert("color", frame=f)
        for l, e in zip(lt, (4.0, 3.6, 3.4)):
            l.data.energy = e * (1 - 0.35 * nt)
            l.data.keyframe_insert("energy", frame=f)
        for i, (o, B, v, ax, om) in enumerate(pg):
            n = f - (tear[i] if i < N else 9999)
            if n <= 0:
                lift = ease(n, -2.2, 0)
                key(o, f, M=B @ Matrix.Rotation(radians(28) * lift, 4, "X"), hide=None)
                key(o, f, hide=False)
            else:
                t = T(n)
                M = Matrix.Translation(v * t + Vector((0.05 * sin(t * 14), 0, -1.1 * t * t))) @ B @ Matrix.Translation((0, -0.06, 0)) @ Matrix.Rotation(om * t, 4, ax) @ Matrix.Translation((0, 0.06, 0)) @ Matrix.Rotation(radians(28), 4, "X")
                key(o, f, M=M)
                key(o, f, hide=n > 22)
        for (e, cup, lq), p, l in zip(cups, spots, land_):
            drop(e, p, f, l, 0.16, 4, 0.18, 0.7 * l)
            e.scale = [x * (0.92 if f >= l - 4 else 1e-5) for x in e.scale]  # ждущая чашка не бросает тень
            e.keyframe_insert("scale", frame=f)
        k = ease(f, 282, 364)
        shoot(cam, Vector((-0.010, -0.560, 0.395)).lerp(Vector((0.012, -0.450, 0.352)), k), Vector((0.0, 0.215, 0.070)).lerp(Vector((0.008, 0.090, 0.030)), k), f, roll=1.5 - 3 * k, focus=(0, 0.10, 0.03), up=0.14)


# ------------------------------------------------------------- кредитный отдел
STAFF = [
    dict(suit="5c6470", cuff="f4f1ea", tone="eab08c", link_=True),
    dict(suit="7a4a34", cuff="e9d9b8", tone="dca07a", watch=True),
    dict(suit="2e6e62", cuff="f4f1ea", tone="f0b896", nails="c8203a"),
    dict(suit="8c2f3c", cuff="f6f0e6", tone="e6a884", ring="ring"),
    dict(suit="3a3f6c", stripe=("8088b8", 9.0), cuff="cfe0f4", tone="d99a72"),
    dict(suit="b8925a", cuff="ffffff", tone="efb490", watch=True),
]


@shot(365, 418)
def s6():
    """«И целый кредитный отдел»: папка едет по столу, шесть рук по очереди бьют «ОДОБРЕНО»."""
    stage(sky="8fa6c8", power=0.50)
    desk(pad=(0.0, 0.42), size=(0.50, 1.40), green="2b6b86", far=1.3, top="b8844e", dark="8a5a30")
    room(y=3.2)
    lights(1.25, at=(0, 0.25, 0), kp=(-0.80, 0.90, 0.80))
    area("far", (0.3, 1.2, 0.8), (0, 0.7, 0), "ffdcb0", 10, 0.6)
    F = Folder((0, 0.9, 0), 0)
    F.hinge.rotation_euler = (0, 0, 0)
    ys = [0.700, 0.592, 0.469, 0.346, 0.223, 0.100]
    hits = [369, 376, 384, 392, 400, 408]

    def fy(f):
        """Папка едет рывками: под каждой печатью замирает, поэтому оттиск успеваешь прочитать."""
        if f > 410.5:
            return ys[5] - 0.55 * ((f - 410.5) / 8) ** 2
        y = 0.80
        for i, q in enumerate(ys):
            y = mix(y, q, ease(f, hits[i - 1] + 3 if i else 363, hits[i] - 0.3))
        return y

    loc = PRINTS
    A_ = []
    for i, (y, kw) in enumerate(zip(ys, STAFF)):
        sd = -1 if i % 2 == 0 else 1
        hd = Hand(f"w{i}", "R" if sd > 0 else "L", **{"flush": "d96a4c", **kw})
        st = stamp(("b0662c", "8a5a34", "c98a4a")[i % 3], ("8c2f1c", "1f5a54", "2a2a34")[i % 3], "1c6a44")
        pr = sheet("pr", tex("odobreno", alpha=True, rough=0.5), *PRINT, (loc[i][0], loc[i][1], F.top + 0.0006), parent=F.e)
        pr.rotation_euler = (0, 0, radians(loc[i][2]))
        A_.append((sd, hd, st, pr))
    # предплечье уходит вбок и назад
    for f in range(364, 420):
        key(F.e, f, loc=(0.004 * sin(f * 0.9), fy(f), 0), rot=(0, 0, 0.03 * sin(f * 0.5)))
        for i, (sd, hd, st, pr) in enumerate(A_):
            h_ = hits[i]
            n = f - h_
            lx, ly, lr = loc[i]
            tx, ty = lx, fy(h_) + ly
            idle = 0.105 + 0.010 * sin(f * 0.35 + i)
            if n < -6:
                z, tl, bk = idle, -0.32, 1.0
            elif n < 0:
                a = inc(n, -5, 0) if n > -5 else 0
                z, tl, bk = idle * (1 - a) + 0.02 * (n == -6), -0.32 * (1 - a), 1 - a
            elif n <= 1:
                z, tl, bk = 0, 0, 0
            else:
                a = outc(n, 1, 8)
                z, tl, bk = idle * a, -0.32 * a, a
            M = TR((tx + sd * 0.055 * bk, ty + 0.02 * bk, F.top + 0.0008 + z), radians(lr), 0, sd * tl * -1)
            key(st, f, M=M)
            hd.pose("fist", f, (0, -12, 0))
            si = stamp_in_hand(0)
            # для левой руки хват зеркальный
            Y = Matrix.Rotation(radians(-lr) + sd * radians(-62), 4, "Z")
            G = M @ Y
            if sd < 0:
                X = Matrix.Diagonal((-1, 1, 1, 1))
                hd.rig_world = G @ X @ si.inverted() @ X
                hd.put(G @ X @ si.inverted() @ X, f)
            else:
                hd.put(G @ si.inverted(), f)
            key(pr, f, hide=n < 1)
        k = (f - 365) / 53
        sh = shake(f, [(x, 0.45) for x in hits], 0.005, 2.6)
        shoot(CAMS["s6"], Vector((0.05 - 0.07 * k, -0.395, 0.400 - 0.05 * k)) + sh, Vector((0, 0.190 - 0.05 * k, 0.02)) + sh * 0.4, f, roll=-2 + 3 * k, focus=(0, max(0.04, fy(f)), 0.03), up=0.06)


CAMS = {}


@shot(418, 450)
def s7():
    """Тишина: папка шлёпается к тебе на стол, открывается, перо касается строки. Дальше ролик начинается сначала."""
    stage(sky="8fa6c8", power=0.50)
    desk()
    room()
    lights()
    F = Folder(PAPER, PRZ)
    W = TR(PAPER, PRZ)
    prs = []
    for x, y, r in PRINTS:
        pr = sheet("pr", tex("odobreno", alpha=True, rough=0.5), *PRINT, (x + 0.114, y, 0.0026), parent=F.hinge)
        pr.rotation_euler = (0, 0, radians(r))
        prs.append(pr)
    z = F.z + 0.0002
    sig = Signature(F.e, SIG0, z)
    cof = coffee(CUP)[0]
    cl = [paperclip(brass(), c, r) for c, r in CLIPS]
    w = Writer()
    cam = camera(42, 13)
    k0 = 0.0
    for f in range(417, 452):
        n = f - 422
        a = min(1, max(0, (f - 415) / 7))
        key(F.e, f, loc=(PAPER[0] - 0.03 * (1 - a), PAPER[1] + 0.04 * (1 - a), 0.40 * (1 - a * a)), rot=(0.30 * (1 - a), -0.16 * (1 - a), PRZ + 0.40 * (1 - a)))
        o = ease(f, 427, 439)
        fl = 0.10 * sin(min(pi, max(0, n) * pi / 5)) if n > 0 else 0
        key(F.hinge, f, rot=(0, radians(-180) * o - fl * (1 - o), 0))
        for i, (c_, (c, r)) in enumerate(zip(cl, CLIPS)):
            h_ = hop(T(n), 0.34 + 0.06 * (i % 3))
            key(c_, f, loc=(c[0], c[1], c[2] + h_), rot=(h_ * 40, 0, r + (0 if n < 0 else 0)))
        key(cof, f, loc=(CUP[0], CUP[1], hop(T(n), 0.22)), rot=(0.05 * exp(-max(0, n) / 4) * sin(n * 1.3) if n > 0 else 0, 0, 0.6))
        sig.key(max(0, (f - 449) / 14), f)
        tip0 = W @ sig.at(k0)
        b = ease(f, 430, 449)
        p = tip0 + Vector((0.16, -0.13, 0.085)) * (1 - b) + Vector((0, 0, 0.012 * sin(b * pi)))
        w.key(f, p, roll=(0.10 * (1 - b), 0, 0.05 * sin(f * 0.55) * b))
        sh = shake(f, [(422, 0.9)], 0.005, 3.5)
        shoot(cam, Vector(CAM0[0]) + Vector((0, -0.02, 0.03)) * (1 - ease(f, 418, 449)) + sh, Vector(CAM0[1]) + sh * 0.4, f, focus=tip0 + Vector((0, 0, 0.01)))


# ------------------------------------------------------------- запуск
def main():
    A = sys.argv[sys.argv.index("--") + 1 :]
    name, frames, w, spp, out = A[0], A[1], int(A[2]), int(A[3]), A[4]
    a, b, fn = PLAN[name]
    t0 = time.time()
    if name == "s6":
        real = globals()["stage"]

        def st(*x, **k):
            r = real(*x, **k)
            CAMS["s6"] = camera(34, 12)
            return r

        globals()["stage"] = st
    fn()
    linear()
    s = look.s
    s.frame_start, s.frame_end = a, b - 1
    print("TT сцена", name, round(time.time() - t0, 1), "вещей", len(bpy.data.objects), flush=True)
    if frames == "all":
        fr = range(a, b)
    elif frames.startswith("/"):
        fr = range(a, b, int(frames[1:]))
    elif "-" in frames:
        x, y = frames.split("-")
        fr = range(int(x), int(y))
    else:
        fr = [int(x) for x in frames.split(",")]
    s.render.resolution_x, s.render.resolution_y = w, round(w * 16 / 9)
    s.cycles.samples = spp
    s.render.use_motion_blur = os.getenv("BLUR", "0") == "1"
    s.render.motion_blur_shutter = 0.5
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 30
    os.makedirs(out, exist_ok=True)
    for f in fr:
        p = f"{out}/{f:04d}.png"
        if os.path.exists(p) and os.getenv("SKIP", "1") == "1":
            continue
        t = time.time()
        s.frame_set(f)
        s.render.filepath = p + ".tmp.png"
        bpy.ops.render.render(write_still=True)
        os.replace(p + ".tmp.png", p)
        print("TT кадр", f, round(time.time() - t, 1), flush=True)


main()
