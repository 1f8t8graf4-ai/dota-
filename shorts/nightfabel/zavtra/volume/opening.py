"""«Завтра» · начало в объёме, 12,6 с.

Кадры (время рассказчика примерное, 2,6 слова/с):
  0,00 «— Макс!»                       из машины глазами Макса: Вадим бьёт ладонью в мокрое стекло
  1,25 «Это твой лучший друг.»          общий план через проспект: машина, Вадим, поток, люди
  2,75 «Его последние триста тысяч…»    салон: раскрытая сумка с пачками на заднем сиденье
  5,75 «Так почему ты жмёшь на газ?»   заднее колесо срывается в лужу
  6,35                                  машина уходит, Вадим остаётся под дождём
  7,50 «Москва. Две тысячи двенадцатый» кран вверх: проспект, поток, высотка
 10,80 «Тебе двадцать девять…»          Макс за рулём сквозь лобовое, по лицу идут полосы света

blender -b --python opening.py -- stills <папка> [масштаб=0.5] [сэмплы=16]
blender -b --python opening.py -- anim <папка> [масштаб=0.6] [сэмплы=16] [кадр_от] [кадр_до]
blender -b --python opening.py -- anim <папка> 0.6 12 1,67,139        (отдельные кадры)
  Готовые кадры пропускает. Можно запустить 2 процесса на один отрезок: кадр, который рисует
  один, второй пропускает (файл .lock). Убили процесс — удалить его .lock, иначе кадр пропадёт.
"""

import sys, os, time, random, math
from math import radians, sin, cos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
import vol, moscow, car, money, people

FPS = 24
SHOTS = [
    ("s1_window", 0.00, 1.25),
    ("s2_street", 1.25, 2.75),
    ("s3_bag", 2.75, 5.75),
    ("s4_wheel", 5.75, 6.35),
    ("s4_away", 6.35, 7.50),
    ("s5_city", 7.50, 10.80),
    ("s6_max", 10.80, 12.60),
]
T_END = 12.60
T_GO = 5.95          # машина трогается


def F(t):
    return 1 + int(round(t * FPS))


argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["stills", "/tmp/op"]
MODE, OUT = argv[0], argv[1]
SC = float(argv[2]) if len(argv) > 2 else (0.5 if MODE == "stills" else 0.6)
SMP = int(argv[3]) if len(argv) > 3 else 16
os.makedirs(OUT, exist_ok=True)

t0 = time.time()
sc = vol.reset()
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, F(T_END) - 1
rng = random.Random(2012)
M = moscow.Mats()
city = vol.coll("Город")
street = vol.coll("Улица", city)
blds = vol.coll("Дома", city)
lights = vol.coll("Фонари", city)
life = vol.coll("Жизнь")
hero = vol.coll("Машина Макса")
cast = vol.coll("Люди")
cams = vol.coll("Камеры")

# ---------------------------------------------------------------- город
moscow.street(street, M)
moscow.crossing(street, M, y=150.0)
moscow.lamps(lights, M)
blocks = moscow.buildings(blds, M, rng)
moscow.far_city(blds, M, rng)
moscow.signs(blds, M, blocks, rng)
moscow.billboard(city, M, (-(moscow.RW + 4.5), 96.0, 0.15), radians(13))
protos = [moscow.car_proxy("Седан", M, "sedan"), moscow.car_proxy("Хэтч", M, "hatch"),
          moscow.car_proxy("Внедорожник", M, "suv"), moscow.car_proxy("Седан 2", M, "sedan")]
taxi = moscow.car_proxy("Такси", M, "taxi")
tb = moscow.trolleybus(M)
TB = [(9.75, 60.0), (9.75, 330.0), (-9.75, 210.0), (-9.75, 520.0)]       # в крайних полосах, со скоростью полосы
tbs = []
for i, (x, y) in enumerate(TB):
    e = vol.group_instance(tb, f"Троллейбус {i + 1}", life, (x, y, 0), (0, 0, radians(90 if x > 0 else -90)))
    e["v"] = moscow.LANE_V[x]
    tbs.append(e)
cars = moscow.traffic(life, M, rng, protos + [taxi], n_right=150, n_left=160, busy=[(x, y, 7.0) for x, y in TB])
walk_protos = [moscow.person_proxy("Прохожий A", M), moscow.person_proxy("Прохожий B", M),
               moscow.person_proxy("Прохожий C", M, umbrella=False)]
walkers = moscow.walkers(life, M, rng, walk_protos, n=56, y_max=300)
moscow.parked(life, M, rng, protos, [-8.5, -19.0, -30.5, -52.0])          # за машиной Макса: путь вперёд свободен
moscow.parked(life, M, rng, protos, [6.0, 18.0, 29.0, 61.0, 88.0], side=-1)

# ---------------------------------------------------------------- машина Макса, салон, сумка
X0, Y0 = moscow.RW - 1.8, 2.0
root = moscow.hero_car(hero, (X0, Y0, 0.0), radians(90))
bpy.context.view_layer.update()
print("CABIN OPENED, faces removed:", car.open_cabin(root))
car.interior(hero, root)
car.glass_mode(root, "interior")
bag = money.bag(hero, (-1.12, 0.1, 0.47), rot_z=radians(90))
bag.parent = root
bag.matrix_parent_inverse.identity()
bag.location = (-1.12, 0.1, 0.47)
wheels = [bpy.data.objects[n] for n in ("Front L", "Front R", "Rear L", "Rear R")]


def car_y(t):
    """Положение машины вдоль проспекта: стоит, рывок с пробуксовкой, разгон до 17 м/с."""
    if t <= T_GO:
        return 0.0
    u = t - T_GO
    a, vmax = 4.2, 17.0
    tm = vmax / a
    return 0.5 * a * u * u if u < tm else 0.5 * a * tm * tm + vmax * (u - tm)


for f in range(1, F(T_END) + 1):
    t = (f - 1) / FPS
    y = car_y(t)
    root.location = (X0, Y0 + y, 0.0)
    root.keyframe_insert("location", frame=f)
    spin = y / 0.372
    if T_GO - 0.25 < t:  # пробуксовка в начале
        spin += min(t - (T_GO - 0.25), 0.9) * 26.0
    for w in wheels:
        w.rotation_mode = "XYZ"
        w.rotation_euler = (0, spin, 0)
        w.keyframe_insert("rotation_euler", frame=f)

# ---------------------------------------------------------------- Макс за рулём
MX = people.Person("max", cast)
bpy.context.view_layer.update()
rig = MX.rig
pel = rig.data.bones["pelvis"].head_local.copy()
R90 = Matrix.Rotation(radians(90), 3, "Z")
hip = Vector((-0.22, 0.37, 0.53))
rig.parent = root
rig.matrix_parent_inverse.identity()
rig.rotation_euler = (0, 0, radians(90))
rig.location = hip - R90 @ pel
for e in MX.T.values():
    e.parent = root
    e.matrix_parent_inverse.identity()
bpy.context.view_layer.update()
c_w = Vector((0.42, 0.37, 0.92))
x_ax = Vector((cos(radians(-62)), 0, -sin(radians(-62))))
y_ax = Vector((0, 1, 0))
n_ax = Vector((sin(radians(-62)), 0, cos(radians(-62))))
for s, sgn in (("l", 1), ("r", -1)):
    d = cos(radians(58)) * x_ax + sgn * sin(radians(58)) * y_ax
    MX.T[f"hand_{s}"].location = c_w + 0.19 * d + n_ax * 0.05 - x_ax * 0.02
    MX.T[f"elbow_{s}"].location = Vector((0.0, 0.37 + sgn * 0.34, 0.62))
MX.T["foot_r"].location = Vector((0.74, 0.29, 0.34))
MX.T["knee_r"].location = Vector((0.5, 0.27, 0.95))
MX.T["foot_l"].location = Vector((0.7, 0.56, 0.3))
MX.T["knee_l"].location = Vector((0.5, 0.58, 0.95))
MX.T["look"].location = Vector((3.0, 0.37, 1.12))
MX.spine(bend=-6)
people.set_face(MX, "cold")
max_meshes = [o for o in MX.objs if o.type == "MESH"]

# ---------------------------------------------------------------- Вадим у окна водителя
VX, VY = X0 - 1.52, Y0 + 0.3
VD = people.Person("vadim", cast, loc=(VX, VY, 0.0), rot_z=radians(90))
bpy.context.view_layer.update()
VD.rig.location.z = -0.07          # колени чуть согнуты: склонился к окну
max_head_w = lambda: root.matrix_world @ Vector((-0.18, 0.37, 1.16))


def vkey(t, rh=None, lh=None, look=None, bend=None, twist=0.0, face=None, w=1.0):
    f = F(t)
    if rh:
        VD.put("hand_r", rh, f)
    if lh:
        VD.put("hand_l", lh, f)
    if look is not None:
        VD.put("look", look, f, world=True)
    if bend is not None:
        VD.spine(bend=bend, twist=twist, frame=f)
    if face:
        people.set_face(VD, face, frame=f, w=w)


vkey(0.00, rh=(0.2, 0.42, 1.42), lh=(-0.36, 0.8, 1.4), look=max_head_w(), bend=26, face="shout", w=0.3)
vkey(0.20, rh=(0.14, 0.72, 1.16), face="shout", w=1.0)
vkey(0.30, rh=(0.14, 0.7, 1.15))
vkey(1.10, rh=(0.13, 0.71, 1.13), lh=(-0.36, 0.8, 1.4), bend=30, face="shout", w=0.55)
vkey(1.70, rh=(0.18, 0.7, 1.1), lh=(-0.3, 0.72, 1.18), bend=33, twist=-6, face="plead", w=0.9)
vkey(2.70, rh=(0.17, 0.71, 1.08), lh=(-0.28, 0.71, 1.15), look=max_head_w(), bend=32, face="plead", w=1.0)
vkey(T_GO + 0.05, rh=(0.17, 0.71, 1.08), lh=(-0.28, 0.71, 1.15), look=max_head_w(), bend=32, face="plead", w=0.8)
vkey(T_GO + 0.35, rh=(0.3, 0.45, 1.05), lh=(-0.3, 0.42, 1.1), bend=12, face="shout", w=0.8)
vkey(6.75, rh=(0.25, 0.6, 1.45), lh=(-0.28, 0.12, 1.05), bend=10, twist=25,
     look=(VX + 2.0, VY + 9.0, 1.3), face="shout", w=1.0)
vkey(7.45, rh=(0.14, 0.05, 1.6), lh=(-0.16, 0.06, 1.6), bend=4, twist=15,
     look=(VX + 1.0, VY + 22.0, 1.4), face="plead", w=1.0)

# ---------------------------------------------------------------- прохожие, поток, троллейбусы
for e in cars + tbs + walkers:
    v = e.get("v", 0.0)
    y0 = e.location.y
    for t, f in ((0.0, 1), (T_END, F(T_END))):
        e.location.y = y0 + v * t
        e.keyframe_insert("location", frame=f)


def fcurves(o):
    ad = o.animation_data
    if not (ad and ad.action):
        return []
    fcs = list(getattr(ad.action, "fcurves", []) or [])
    if not fcs and hasattr(ad.action, "layers"):  # Blender 4.4+: слои и слоты
        fcs = [fc for layer in ad.action.layers for strip in layer.strips
               for cb in strip.channelbags for fc in cb.fcurves]
    return fcs


def linearize(objs, mode="LINEAR"):
    for o in objs:
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                k.interpolation = mode


linearize(cars + tbs + walkers + [root] + wheels)

# ---------------------------------------------------------------- свет в салоне
bag_l = car.street_glow(hero, root, (-1.25, 1.55, 1.5), (-1.1, 0.1, 0.55), energy=80, col=vol.k2rgb(3400))
rim_l = car.street_glow(hero, root, (-2.6, -0.3, 1.2), (-1.1, 0.1, 0.75), energy=45, col=(0.45, 0.6, 1.0), name="Контровой")


def only_in(light, t_on, t_off, e):
    """Свет горит только в своём кадре: включается и гаснет ровно на склейке, без плавного угасания."""
    f_on, f_off = F(t_on), F(t_off)
    for f, v in ((f_on - 1, 0.0), (f_on, e), (f_off - 1, e), (f_off, 0.0)):
        if f < 1:
            continue
        light.data.energy = v
        light.data.keyframe_insert("energy", frame=f)


shop_l = car.street_glow(hero, root, (2.5, -3.3, 2.0), (0.4, 1.2, 1.45), energy=0, col=vol.k2rgb(3600), size=1.6,
                         name="Витрина на Вадима")
only_in(shop_l, 1.25, 2.75, 120)
only_in(bag_l, 2.75, 5.75, 80)
only_in(rim_l, 2.75, 5.75, 45)
pass_l = car.street_glow(hero, root, (-2.2, 1.7, 1.05), (-1.1, 0.1, 0.55), energy=0, col=(0.8, 0.88, 1.0), size=0.3,
                         name="Фары мимо")
for t, x, e in ((2.75, -2.6, 0), (3.6, -2.6, 0), (3.75, -2.2, 140), (4.45, -0.2, 140), (4.6, 0.2, 0)):
    pass_l.location = (x, 1.7, 1.05)
    pass_l.rotation_euler = (Vector((-1.1, 0.1, 0.55)) - Vector(pass_l.location)).to_track_quat("-Z", "Y").to_euler()
    pass_l.keyframe_insert("location", frame=F(t))
    pass_l.keyframe_insert("rotation_euler", frame=F(t))
    pass_l.data.energy = e
    pass_l.data.keyframe_insert("energy", frame=F(t))
face_l = car.street_glow(hero, root, (1.15, -0.25, 1.62), (-0.12, 0.37, 1.16), energy=0, name="Фонарь на лице")
only_in(face_l, 10.8, T_END + 1.0, 70)
# слабый тёплый свет спереди сквозь лобовое (как встречные фары, но всё время): лицо читается между вспышками.
# Свет сверху и face_l до видимой стороны лица не доходят — их закрывает крыша
fill_l = car.street_glow(hero, root, (1.6, -0.9, 1.0), (-0.15, 0.37, 1.15), energy=0, col=vol.k2rgb(3200),
                         name="Город сквозь лобовое")
only_in(fill_l, 10.8, T_END + 1.0, 45)
glow_v = car.street_glow(hero, root, (0.05, 0.25, 1.22), (0.3, 1.45, 1.4), energy=0, col=(0.55, 0.7, 1.0), size=0.25,
                         name="Экран на Вадима")
only_in(glow_v, 0.0, 1.25, 9)
sweep = car.street_glow(hero, root, (1.6, -0.9, 1.0), (-0.15, 0.37, 1.15), energy=0, col=(0.85, 0.9, 1.0),
                        name="Встречные фары")
for t, e in ((10.8, 0), (11.2, 0), (11.55, 160), (11.9, 0), (12.25, 0), (12.45, 120), (12.6, 40)):
    sweep.data.energy = e
    sweep.data.keyframe_insert("energy", frame=F(t))

bands = []
for k in range(2):
    bl = car.street_glow(hero, root, (2.5, 0.2, 2.3), (2.5, 0.3, 0.8), energy=0, col=vol.k2rgb(2400), size=0.9,
                         name=f"Полоса фонаря {k}")
    bands.append(bl)
    period, t = 0.95, 10.8 + k * 0.47
    while t < T_END + period:
        fa, fb = F(t), F(t + period)
        # полоса проходит спереди назад и гаснет за 2 кадра до следующей: ключи не попадают в один кадр,
        # иначе свет на долю секунды метался назад по лицу
        for f, x, e in ((fa, 2.6, 0.0), (fa + 3, 1.9, 220.0), (fb - 4, -1.9, 220.0), (fb - 2, -2.6, 0.0)):
            if f < F(10.8) or f > F(T_END) + 12:
                continue
            bl.location.x = x
            bl.keyframe_insert("location", frame=f)
            bl.data.energy = e
            bl.data.keyframe_insert("energy", frame=f)
        t += period

# ---------------------------------------------------------------- дождь вокруг машины
rain_near = moscow.rain(life, M, (X0 - 3.0, Y0 + 4.0, 5.0), size=(14, 22, 11), count=4200,
                        near=1.2, alpha=0.18, length=0.6, radius=0.004)
rain_far = moscow.rain(life, M, (4.0, 40.0, 7.0), size=(30, 90, 16), count=9000, near=6.0, far=45.0,
                       alpha=0.16, length=0.9)

# ---------------------------------------------------------------- камеры
def cam_keys(cam, keys, lens=None):
    for (t, pos, tgt, *rest) in keys:
        cam.location = pos
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        cam.keyframe_insert("location", frame=F(t))
        cam.keyframe_insert("rotation_euler", frame=F(t))
        if rest:
            cam.data.lens = rest[0]
            cam.data.keyframe_insert("lens", frame=F(t))


C = {}
# 1 · глазами Макса: стекло с каплями, Вадим. Фокус с капель на лицо в момент удара.
c1 = vol.camera_in("1 Окно", cams, root, (-0.16, 0.36, 1.15), (0.45, 1.25, 1.3), lens=28, dof=0.45, fstop=2.0)
cam_keys(c1, [(0.0, (-0.2, 0.33, 1.13), (0.42, 1.25, 1.3)), (1.25, (-0.1, 0.42, 1.15), (0.5, 1.22, 1.33))])
for t, d in ((0.0, 0.5), (0.18, 0.5), (0.34, 1.0), (1.25, 0.98)):
    c1.data.dof.focus_distance = d
    c1.data.dof.keyframe_insert("focus_distance", frame=F(t))
C["s1_window"] = c1
# 2 · с тротуара перед капотом, длинный объектив: Вадим у окна, за ним огни проспекта
c2 = vol.camera("2 Вадим", cams, (15.6, 7.2, 1.5), (12.0, 2.35, 1.33), lens=85, dof=6.0, fstop=2.2)
cam_keys(c2, [(1.25, (15.6, 7.2, 1.5), (12.0, 2.35, 1.33), 85), (2.75, (15.35, 6.4, 1.48), (12.0, 2.4, 1.33), 95)])
for t, d in ((1.25, 6.0), (2.75, 5.2)):
    c2.data.dof.focus_distance = d
    c2.data.dof.keyframe_insert("focus_distance", frame=F(t))
C["s2_street"] = c2
# 3 · салон: между передними креслами к сумке
c3 = vol.camera_in("3 Сумка", cams, root, (-0.7, 0.18, 1.0), (-1.12, 0.1, 0.53), lens=32, dof=0.62, fstop=2.8)
cam_keys(c3, [(2.75, (-0.7, 0.18, 1.0), (-1.12, 0.1, 0.53)), (5.75, (-0.84, 0.13, 0.9), (-1.13, 0.1, 0.54))])
for t, d in ((2.75, 0.62), (5.75, 0.45)):
    c3.data.dof.focus_distance = d
    c3.data.dof.keyframe_insert("focus_distance", frame=F(t))
C["s3_bag"] = c3
# 4а · заднее колесо водителя срывается
c4 = vol.camera("4 Колесо", cams, (X0 - 1.8, Y0 - 2.6, 0.32), (X0 - 0.8, Y0 - 1.4, 0.38), lens=26, dof=1.7, fstop=2.8)
cam_keys(c4, [(5.75, (X0 - 1.8, Y0 - 2.6, 0.32), (X0 - 0.8, Y0 - 1.3, 0.38)),
              (6.35, (X0 - 1.75, Y0 - 2.2, 0.34), (X0 - 0.8, Y0 + 0.2, 0.4))])
C["s4_wheel"] = c4
# 4б · машина уходит, Вадим остаётся
c5 = vol.camera("4 Уходит", cams, (X0 - 1.9, Y0 - 7.5, 1.05), (X0 - 0.8, Y0 + 6.0, 1.2), lens=28, dof=6.5, fstop=4.0)
cam_keys(c5, [(6.35, (X0 - 1.9, Y0 - 7.5, 1.05), (X0 - 0.8, Y0 + 6.0, 1.25)),
              (7.5, (X0 - 1.8, Y0 - 6.6, 1.15), (X0 - 1.0, Y0 + 14.0, 1.6))])
C["s4_away"] = c5
# 5 · кран: от машины вверх над проспектом к высотке
c6 = vol.camera("5 Москва", cams, (0, 0, 0), (0, 1, 0), lens=24)
keys = []
for i in range(9):
    t = 7.5 + i * (10.8 - 7.5) / 8
    u = i / 8
    e = u * u * (3 - 2 * u)
    yc = Y0 + car_y(t)
    pos = (X0 - 6.0 - 4.0 * e, yc - 14.0 - 36.0 * e, 2.4 + 58.0 * e)
    tgt = (X0 - 1.0 - 9.0 * e, yc + 6.0 + 340.0 * e, 1.0 + 36.0 * e)
    keys.append((t, pos, tgt))
cam_keys(c6, keys)
C["s5_city"] = c6
# 6 · Макс сквозь лобовое; камера едет вместе с машиной
c7 = vol.camera_in("6 Макс", cams, root, (0.42, 1.42, 1.16), (-0.14, 0.37, 1.17), lens=45, dof=1.15, fstop=2.0)
cam_keys(c7, [(10.8, (0.46, 1.44, 1.15), (-0.14, 0.37, 1.17)), (12.6, (0.3, 1.36, 1.18), (-0.15, 0.37, 1.18))])
C["s6_max"] = c7

for name, a, b in SHOTS:
    mk = sc.timeline_markers.new(name, frame=F(a))
    mk.camera = C[name]

# Макс невидим для камеры, пока мы смотрим его глазами
for o in max_meshes:
    for t, v in ((0.0, False), (1.25, True)):
        o.visible_camera = v
        o.keyframe_insert("visible_camera", frame=F(t))
    linearize([o], "CONSTANT")

linearize([c6])

# ---------------------------------------------------------------- рендер
vol.night_sky(sc)
vol.render_setup(sc, int(720 * SC) // 2 * 2, int(1280 * SC) // 2 * 2, SMP, fps=FPS, mb=True)
vol.compositor(sc, fog=(0.07, 0.055, 0.075), fog_amt=0.45)
print("BUILD", round(time.time() - t0, 1), "s, objects", len(bpy.data.objects))
if os.environ.get("SAVE_BLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVE_BLEND"])

ONLY = argv[4].split(",") if MODE == "stills" and len(argv) > 4 else None
if MODE == "stills":
    for name, a, b in SHOTS:
        if ONLY and name not in ONLY:
            continue
        f = F((a + b) / 2)
        sc.frame_set(f)
        sc.camera = C[name]
        sc.render.filepath = os.path.join(OUT, f"{name}.png")
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        print("STILL", name, f, round(time.time() - t1, 1), "s")
else:
    if len(argv) > 4 and "," in argv[4]:  # отдельные кадры через запятую: 1,67,139
        frames = [int(x) for x in argv[4].split(",")]
    else:
        f0 = int(argv[4]) if len(argv) > 4 else sc.frame_start
        f1 = int(argv[5]) if len(argv) > 5 else sc.frame_end
        frames = range(f0, f1 + 1)
    for f in frames:
        p = os.path.join(OUT, f"{f:04d}.png")
        if os.path.exists(p):
            continue
        try:  # кадр уже рисует другой процесс: несколько процессов делят один отрезок
            os.close(os.open(p + ".lock", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        sc.frame_set(f)
        cur = [n for n, a, b in SHOTS if F(a) <= f]
        sc.camera = C[cur[-1]]
        sc.render.filepath = p
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        os.remove(p + ".lock")
        print("FRAME", f, round(time.time() - t1, 1), "s", flush=True)
