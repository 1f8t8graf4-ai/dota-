"""«Завтра» · пять секунд начала в стиле билборда (объём, Blender Cycles).

Два плана, одна склейка — на рёве мотора:
  0,00–1,80  глазами Макса: Вадим бьёт ладонью в мокрое стекло       «— МАКС!» · «ЭТО ТВОЙ ЛУЧШИЙ ДРУГ.»
  1,80–2,15  голова резко поворачивается назад (смаз)
  2,15–3,10  раскрытая сумка на заднем сиденье, по пачкам идёт полоса фонаря   «ЕГО $300 000 — У ТЕБЯ ЗА СПИНОЙ.»
  3,10–5,00  заднее колесо срывается в луже, брызги; кран вверх: машина уходит, Вадим остаётся,
             проспект в синий час до высотки                         «ТАК ПОЧЕМУ ТЫ ЖМЁШЬ НА ГАЗ?»

Город, машина и люди — из ../volume. Новое — в props.py: сумка, деньги, стёжка кресел, дверь, плафон,
модели и фото-текстуры Poly Haven (CC0, assets.py), брызги, конусы фонарей, небо синего часа.

blender -b --python bb5.py -- stills <папка> [масштаб=0.5] [сэмплы=16] [время,время…]
blender -b --python bb5.py -- anim <папка> [масштаб=0.75] [сэмплы=16] [кадр_от] [кадр_до]
Готовые кадры пропускает; несколько процессов делят отрезок через файлы .lock.
"""

import sys, os, time, random, math
from math import radians, sin, cos
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "volume"))
sys.path.insert(0, HERE)
import bpy
from mathutils import Vector, Matrix, Quaternion
import vol, moscow, car, money, people, props, assets

FPS = 24
SHOTS = [("in", 0.00, 3.10), ("out", 3.10, 5.00)]
T_END = 5.00
T_GO = 3.12          # рёв мотора, машина срывается
ACC = 6.5


def F(t):
    return 1 + int(round(t * FPS))


argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["stills", "/tmp/bb5"]
MODE, OUT = argv[0], argv[1]
SC = float(argv[2]) if len(argv) > 2 else (0.5 if MODE == "stills" else 0.75)
SMP = int(argv[3]) if len(argv) > 3 else 16
os.makedirs(OUT, exist_ok=True)

t0 = time.time()
sc = vol.reset()
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, F(T_END) - 1
rng = random.Random(2012)
M = moscow.Mats()
PM = props.Mats()


def wet(nb, P, base, rough, nrm):
    """Лужи поверх фото-асфальта: тёмная гладкая вода без рельефа."""
    pud, _ = nb.noise(P, scale=0.09, detail=3, rough=0.55)
    pud2, _ = nb.noise(P, scale=0.9, detail=2, rough=0.5)
    puddle = nb.mul(nb.smooth(0.66, 0.74, nb.add(pud, nb.mul(pud2, 0.12))), 0.6)
    col = nb.mixc(nb.mul(puddle, 0.55), base, (0.035, 0.035, 0.04))
    rr = nb.lerp(puddle, rough, 0.03)
    flat = nb.new("ShaderNodeNewGeometry").outputs["Normal"]
    n = nb.new("ShaderNodeMix", data_type="VECTOR")
    nb.put([i for i in n.inputs if i.name == "Factor" and i.type == "VALUE"][0], puddle)
    nb.L.new(nrm, [i for i in n.inputs if i.name == "A" and i.type == "VECTOR"][0])
    nb.L.new(flat, [i for i in n.inputs if i.name == "B" and i.type == "VECTOR"][0])
    return col, rr, [o for o in n.outputs if o.type == "VECTOR"][0]


M.asph = props.ph_mat("Асфальт Poly Haven", "asphalt_02", scale=1 / 2.6, tint=(0.42, 0.42, 0.45),
                      rough=(0.06, 0.32), bump=0.5, bump_dist=0.004, spec=0.6, detail=wet)
M.walk = props.ph_mat("Плитка Poly Haven", "rectangular_paving", scale=1 / 1.8, tint=(0.55, 0.52, 0.5),
                      rough=(0.08, 0.35), bump=0.6, bump_dist=0.004, spec=0.6, detail=wet)

city = vol.coll("Город")
street = vol.coll("Улица", city)
blds = vol.coll("Дома", city)
lights = vol.coll("Фонари", city)
life = vol.coll("Жизнь")
hero = vol.coll("Машина Макса")
cast = vol.coll("Люди")
cams = vol.coll("Камеры")
near = vol.coll("Тротуар у машины")

# ---------------------------------------------------------------- город (как в volume/opening.py)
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
TB = [(9.75, 70.0), (9.75, 330.0), (-9.75, 120.0), (-9.75, 520.0)]
tbs = []
for i, (x, y) in enumerate(TB):
    e = vol.group_instance(tb, f"Троллейбус {i + 1}", life, (x, y, 0), (0, 0, radians(90 if x > 0 else -90)))
    e["v"] = moscow.LANE_V[x]
    tbs.append(e)
cars = moscow.traffic(life, M, rng, protos + [taxi], n_right=150, n_left=160, busy=[(x, y, 7.0) for x, y in TB])
walk_protos = [moscow.person_proxy("Прохожий A", M), moscow.person_proxy("Прохожий B", M),
               moscow.person_proxy("Прохожий C", M, umbrella=False)]
walkers = moscow.walkers(life, M, rng, walk_protos, n=56, y_max=300)
moscow.parked(life, M, rng, protos, [-8.5, -19.0, -30.5, -52.0])
moscow.parked(life, M, rng, protos, [12.0, 24.0, 35.0, 61.0, 88.0], side=-1)

# конусы света под фонарями (видит только камера)
heads = []
y = moscow.Y0 + 8
while y < 420:
    for s in (-1, 1):
        heads.append((s * (moscow.RW + 0.7) - s * 3.2, y))
    y += 30.0
props.lamp_cones(lights, M, heads, moscow.k2rgb(3100))

# ---------------------------------------------------------------- машина Макса, салон, сумка
X0, Y0 = moscow.RW - 1.8, 2.0
root = moscow.hero_car(hero, (X0, Y0, 0.0), radians(90))
bpy.context.view_layer.update()
print("CABIN OPENED, faces removed:", car.open_cabin(root))
car.interior(hero, root, mats={"seat": PM.seat, "dash": PM.soft})
car.glass_mode(root, "interior")
# суппорты в колёсах были из того же материала, что стоп-сигналы, и светились красным
caliper = vol.simple("Суппорт", (0.32, 0.02, 0.02), rough=0.3, coat=0.6)
for o in root.children_recursive:
    if o.type == "MESH" and o.name.startswith("Cast"):
        for slot in o.material_slots:
            slot.material = caliper
for m in bpy.data.materials:   # светлая обивка потолка («ivory» у модели) — тёмная алькантара
    if m.name.startswith("tmp_ivory"):
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.03, 0.028, 0.027, 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.85
for l in bpy.data.objects:     # подсветка фасадов была белой и дневной: тише и теплее
    if l.type == "LIGHT" and l.name.startswith("Подсветка"):
        l.data.energy = 420
        l.data.color = vol.k2rgb(2500)
roof = bpy.data.materials.get("Потолок")
if roof:   # потолок салона светлым пятном забивал верх кадра
    roof.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.045, 0.042, 0.04, 1)
props.door_card(hero, root, PM)
dome = props.dome_light(hero, root)
bag = props.bag(hero, PM, (-1.1, 0.12, 0.47), rot_z=radians(90), parent=root)
wheels = [bpy.data.objects[n] for n in ("Front L", "Front R", "Rear L", "Rear R")]
WR = 0.372


def car_y(t):
    if t <= T_GO:
        return 0.0
    u = t - T_GO
    return 0.5 * ACC * u * u


def car_v(t):
    return 0.0 if t <= T_GO else ACC * (t - T_GO)


for f in range(1, F(T_END) + 2):
    t = (f - 1) / FPS
    y = car_y(t)
    root.location = (X0, Y0 + y, 0.0)
    root.keyframe_insert("location", frame=f)
    spin = y / WR
    if T_GO - 0.05 < t:  # пробуксовка: колёса крутятся быстрее, чем едет машина
        spin += min(t - (T_GO - 0.05), 0.7) * 34.0
    for w in wheels:
        w.rotation_mode = "XYZ"
        w.rotation_euler = (0, spin, 0)
        w.keyframe_insert("rotation_euler", frame=f)

# ---------------------------------------------------------------- Макс за рулём (его глазами — невидим)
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

# ---------------------------------------------------------------- Вадим
VX, VY = X0 - 1.52, Y0 + 0.3
VD = people.Person("vadim", cast, loc=(VX, VY, 0.0), rot_z=radians(90))
bpy.context.view_layer.update()
VD.rig.location.z = -0.07
max_head_w = lambda: Vector((X0, Y0, 0)) + Matrix.Rotation(radians(90), 3, "Z") @ Vector((-0.18, 0.37, 1.16))


def vkey(t, rh=None, lh=None, look=None, bend=None, twist=0.0, face=None, w=1.0, loc=None, rz=None,
         feet=None):
    f = F(t)
    if loc is not None or rz is not None:
        if loc is not None:
            VD.rig.location = loc
        if rz is not None:
            VD.rig.rotation_euler = (0, 0, radians(rz))
        VD.rig.keyframe_insert("location", frame=f)
        VD.rig.keyframe_insert("rotation_euler", frame=f)
        bpy.context.view_layer.update()
    if feet:
        VD.put("foot_l", feet[0], f)
        VD.put("foot_r", feet[1], f)
        VD.put("knee_l", (feet[0][0] - 0.02, feet[0][1] + 0.6, 0.55), f)
        VD.put("knee_r", (feet[1][0] + 0.02, feet[1][1] + 0.6, 0.55), f)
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


FEET0 = ((-0.11, 0.02, 0.09), (0.11, 0.0, 0.09))
L0 = (VX, VY, -0.07)
# по стеклу бьёт левая ладонь: камера Макса сзади-слева от Вадима, правая рука к стеклу шла бы через грудь,
# а левая, отведённая вбок, торчала «Т-позой». Правая опущена вдоль тела и спрятана дверью.
RH_DOWN = (0.22, 0.1, 0.76)
vkey(0.00, rh=RH_DOWN, lh=(-0.3, 0.38, 1.62), look=max_head_w(), bend=24, face="shout", w=0.35,
     loc=L0, rz=90, feet=FEET0)
vkey(0.13, lh=(0.12, 0.72, 1.18), face="shout", w=1.0)
vkey(0.22, lh=(0.12, 0.7, 1.17))
vkey(0.95, rh=(0.23, 0.12, 0.78), lh=(0.13, 0.71, 1.15), bend=30, face="shout", w=0.6)
vkey(1.55, rh=(0.23, 0.14, 0.8), lh=(0.15, 0.7, 1.12), bend=33, twist=-6, face="plead", w=0.9)
vkey(T_GO, rh=(0.17, 0.71, 1.08), lh=(-0.28, 0.71, 1.15), look=max_head_w(), bend=32, face="plead", w=1.0,
     loc=L0, rz=90, feet=FEET0)
# машина рванула: отшатнулся, тянется вслед, потом руки к голове
vkey(T_GO + 0.3, rh=(0.3, 0.55, 1.25), lh=(-0.3, 0.3, 1.0), bend=10, twist=18, face="shout", w=1.0,
     loc=(VX - 0.25, VY + 0.2, -0.03), rz=110, feet=((-0.12, -0.15, 0.09), (0.12, 0.2, 0.09)),
     look=(VX + 1.0, VY + 6.0, 1.2))
vkey(T_GO + 0.75, rh=(0.22, 0.75, 1.45), lh=(-0.25, 0.2, 1.05), bend=6, twist=22, face="shout", w=1.0,
     loc=(VX - 0.2, VY + 0.7, 0.0), rz=150, feet=((-0.12, 0.25, 0.1), (0.13, -0.2, 0.1)),
     look=(VX + 0.6, VY + 12.0, 1.4))
vkey(T_GO + 1.25, rh=(0.15, 0.04, 1.62), lh=(-0.16, 0.05, 1.62), bend=3, twist=10, face="plead", w=1.0,
     loc=(VX - 0.15, VY + 0.95, 0.0), rz=165, feet=((-0.12, 0.05, 0.09), (0.12, 0.0, 0.09)),
     look=(VX + 0.4, VY + 20.0, 1.5))
vkey(T_END + 0.1, rh=(0.15, 0.05, 1.64), lh=(-0.16, 0.06, 1.63), bend=6, twist=8, face="plead", w=1.0,
     loc=(VX - 0.15, VY + 0.95, 0.0), rz=168, feet=((-0.12, 0.05, 0.09), (0.12, 0.0, 0.09)))

# ---------------------------------------------------------------- поток
for e in cars + tbs + walkers:
    v = e.get("v", 0.0)
    y0 = e.location.y
    for t, f in ((0.0, 1), (T_END + 0.1, F(T_END + 0.1))):
        e.location.y = y0 + v * t
        e.keyframe_insert("location", frame=f)


def fcurves(o):
    ad = o.animation_data
    if not (ad and ad.action):
        return []
    fcs = list(getattr(ad.action, "fcurves", []) or [])
    if not fcs and hasattr(ad.action, "layers"):
        fcs = [fc for layer in ad.action.layers for strip in layer.strips
               for cb in strip.channelbags for fc in cb.fcurves]
    return fcs


def linearize(objs, mode="LINEAR"):
    for o in objs:
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                k.interpolation = mode


linearize(cars + tbs + walkers + [root] + wheels)

# ---------------------------------------------------------------- тротуар у машины: модели Poly Haven
lamp = props.ph_model("street_lamp_01", near, (moscow.RW + 0.75, Y0 - 4.5, 0.15), radians(90), scale=1.3)
lamp_top = Vector((moscow.RW + 0.75, Y0 - 4.5, 0.15 + 3.87 * 1.3 - 0.35))
ld = bpy.data.lights.new("Фонарь у машины", "POINT")
ld.energy = 900
ld.color = moscow.k2rgb(2700)
ld.shadow_soft_size = 0.2
vol.obj("Фонарь у машины", ld, near, tuple(lamp_top))
glow = vol.sphere("Шар фонаря", near, tuple(lamp_top), 0.16, vol.emissive("Шар фонаря", moscow.k2rgb(2700), 40.0))
props.ph_model("metal_trash_can", near, (moscow.RW + 1.0, Y0 + 2.6, 0.15), radians(-70), scale=0.95)
props.ph_model("utility_box_01", near, (moscow.RW + 2.2, Y0 + 7.5, 0.15), radians(-90), scale=1.15)
props.ph_model("water_manhole_cover", near, (X0 - 1.05, Y0 - 2.6, 0.004), radians(20), scale=1.0)
props.ph_model("concrete_road_barrier", near, (moscow.RW + 1.1, Y0 - 11.0, 0.15), radians(90), scale=1.0)
# лужа под задним колесом: в ней отражаются стоп-сигналы
pm, pnb, pout = vol.material("Лужа")
pnb.L.new(pnb.bsdf(base=(0.01, 0.011, 0.013), rough=0.01, spec=0.7), pout.inputs[0])
pd = vol.cyl("Лужа", near, (X0 - 0.75, Y0 - 1.6, 0.0), 1.0, 0.004, pm, verts=40)
pd.scale = (1.05, 1.9, 1.0)

# ---------------------------------------------------------------- брызги из-под заднего левого колеса
bpy.context.view_layer.update()
rl = bpy.data.objects["Rear L"]
rl_local = root.matrix_world.inverted() @ rl.matrix_world.translation


def emit(t):
    c = Vector((X0, Y0 + car_y(t), 0.0)) + Matrix.Rotation(radians(90), 3, "Z") @ rl_local
    return c + Vector((0, -0.25, -WR + 0.04)), car_v(t)


props.spray(life, PM, emit, T_GO, T_GO + 0.75, FPS, n=520)

# ---------------------------------------------------------------- свет в салоне
def only_in(light, t_on, t_off, e):
    f_on, f_off = F(t_on), F(t_off)
    for f, v in ((f_on - 1, 0.0), (f_on, e), (f_off - 1, e), (f_off, 0.0)):
        if f < 1:
            continue
        light.data.energy = v
        light.data.keyframe_insert("energy", frame=f)


shop_l = car.street_glow(hero, root, (2.5, -3.3, 2.0), (0.4, 1.2, 1.45), energy=0, col=vol.k2rgb(3600), size=1.6,
                         name="Витрина на Вадима")
only_in(shop_l, 0.0, 1.95, 230)
glow_v = car.street_glow(hero, root, (0.05, 0.25, 1.22), (0.3, 1.45, 1.4), energy=0, col=(0.55, 0.7, 1.0), size=0.25,
                         name="Экран на Вадима")
only_in(glow_v, 0.0, 1.95, 6)   # ближний холодный свет красил ладонь на стекле в белый
door_l = car.street_glow(hero, root, (0.2, 0.1, 1.3), (0.0, 0.72, 0.68), energy=0, col=vol.k2rgb(3000), size=0.3,
                         name="На дверь")
only_in(door_l, 0.0, 1.95, 4)
for _l in (shop_l, glow_v, door_l):    # иначе в боковом стекле белый прямоугольник-отражение
    _l.visible_glossy = False
bag_l = car.street_glow(hero, root, (-1.25, 1.55, 1.5), (-1.1, 0.1, 0.55), energy=0, col=vol.k2rgb(3400))
only_in(bag_l, 1.8, T_GO, 45)
rim_l = car.street_glow(hero, root, (-2.6, -0.3, 1.2), (-1.1, 0.1, 0.75), energy=0, col=(0.45, 0.6, 1.0),
                        name="Контровой")
only_in(rim_l, 1.8, T_GO, 40)
pass_l = car.street_glow(hero, root, (-2.2, 1.7, 1.05), (-1.1, 0.1, 0.55), energy=0, col=(0.85, 0.9, 1.0), size=0.3,
                         name="Фары мимо")
for t, x, e in ((2.2, -2.6, 0), (2.35, -2.4, 0), (2.45, -2.1, 160), (2.9, -0.2, 160), (3.0, 0.2, 0)):
    pass_l.location = (x, 1.7, 1.05)
    pass_l.rotation_euler = (Vector((-1.1, 0.1, 0.55)) - Vector(pass_l.location)).to_track_quat("-Z", "Y").to_euler()
    pass_l.keyframe_insert("location", frame=F(t))
    pass_l.keyframe_insert("rotation_euler", frame=F(t))
    pass_l.data.energy = e
    pass_l.data.keyframe_insert("energy", frame=F(t))
only_in(dome, 0.0, T_END + 1, 6.0)

# ---------------------------------------------------------------- дождь
rain_near = moscow.rain(life, M, (X0 - 3.0, Y0 + 4.0, 5.0), size=(14, 22, 11), count=4200,
                        near=1.2, alpha=0.2, length=0.6, radius=0.004)
rain_far = moscow.rain(life, M, (4.0, 40.0, 7.0), size=(30, 90, 16), count=9000, near=6.0, far=45.0,
                       alpha=0.17, length=0.9)
rain_cam = moscow.rain(life, M, (X0 - 2.2, Y0 - 3.0, 1.6), size=(5, 6, 3.2), count=700, near=0.5, far=6.0,
                       alpha=0.28, length=0.45, radius=0.006)


# ---------------------------------------------------------------- камеры
def put_keys(cam, keys, lens=None):
    prev = None
    for (t, pos, tgt, *rest) in keys:
        cam.location = pos
        q = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y")
        e = q.to_euler("XYZ", prev) if prev is not None else q.to_euler("XYZ")
        cam.rotation_euler = e
        prev = e.copy()
        cam.keyframe_insert("location", frame=F(t))
        cam.keyframe_insert("rotation_euler", frame=F(t))
        if rest:
            cam.data.lens = rest[0]
            cam.data.keyframe_insert("lens", frame=F(t))


C = {}
c_in = vol.camera_in("Салон", cams, root, (-0.22, 0.3, 1.14), (0.45, 1.25, 1.3), lens=24, dof=0.6, fstop=2.2)
POV0, POVT = Vector((-0.12, 0.40, 1.12)), Vector((0.36, 1.5, 1.17))
POV1, POVT1 = Vector((-0.08, 0.42, 1.13)), Vector((0.38, 1.48, 1.2))
BAG0, BAGT = Vector((-0.66, 0.02, 1.06)), Vector((-1.1, 0.12, 0.56))
BAG1, BAGT1 = Vector((-0.74, 0.04, 0.98)), Vector((-1.1, 0.12, 0.55))
keys = [(0.0, POV0, POVT, 22), (1.80, POV1, POVT1, 22)]
# поворот головы: 0,35 с, разгон и торможение; позиция смещается к проходу между креслами
for k in range(1, 6):
    u = k / 6
    e = u * u * (3 - 2 * u)
    pos = POV1.lerp(BAG0, e)
    d0 = (POVT1 - POV1).normalized()
    d1 = (BAGT - BAG0).normalized()
    a0 = math.atan2(d0.y, d0.x)
    a1 = math.atan2(d1.y, d1.x)
    if a1 < a0:
        a1 += 2 * math.pi
    a = a0 + (a1 - a0) * e
    el = math.asin(d0.z) + (math.asin(d1.z) - math.asin(d0.z)) * e
    d = Vector((cos(a) * cos(el), sin(a) * cos(el), sin(el)))
    keys.append((1.80 + 0.35 * u, pos, pos + d, 22 + 6 * e))
keys += [(2.15, BAG0, BAGT, 30), (T_GO, BAG1, BAGT1, 32)]
put_keys(c_in, keys)
for t, d in ((0.0, 0.42), (0.1, 0.42), (0.2, 0.95), (1.8, 0.95), (2.15, 0.6), (T_GO, 0.5)):
    c_in.data.dof.focus_distance = d
    c_in.data.dof.keyframe_insert("focus_distance", frame=F(t))
C["in"] = c_in

c_out = vol.camera("Улица", cams, (0, 0, 0), (0, 1, 0), lens=22, dof=3.0, fstop=3.5)
put_keys(c_out, [
    (3.10, (X0 - 1.5, Y0 - 2.55, 0.26), (X0 - 0.82, Y0 - 1.45, 0.36), 22),
    (3.40, (X0 - 1.62, Y0 - 2.9, 0.38), (X0 - 0.85, Y0 - 0.6, 0.4), 22),
    (4.05, (X0 - 3.0, Y0 - 6.5, 3.8), (X0 - 1.2, Y0 + 6.0, 0.8), 22),
    (5.00, (X0 - 5.7, Y0 - 14.0, 15.5), (X0 - 2.2, Y0 + 38.0, 0.0), 22),
])
for t, d in ((3.10, 1.3), (3.40, 1.9), (4.05, 9.0), (5.0, 26.0)):
    c_out.data.dof.focus_distance = d
    c_out.data.dof.keyframe_insert("focus_distance", frame=F(t))
for t, fs in ((3.10, 3.5), (3.6, 3.5), (4.2, 10.0), (5.0, 14.0)):   # кран — почти всё резко
    c_out.data.dof.aperture_fstop = fs
    c_out.data.dof.keyframe_insert("aperture_fstop", frame=F(t))
C["out"] = c_out

for name, a, b in SHOTS:
    mk = sc.timeline_markers.new(name, frame=F(a))
    mk.camera = C[name]


# Машина, которая проезжает под краном, пока камера низко, даёт жёлтое пятно на весь низ кадра.
# Потом она остаётся ближе машины Макса и закрывает Вадима. Такие машины убираем из рендера.
def clear_under_crane():
    from bpy_extras.object_utils import world_to_camera_view
    bad = set()
    for f in range(F(3.4), F(4.6) + 1):
        sc.frame_set(f)
        cp = c_out.matrix_world.translation
        if cp.z > 7.0:
            continue
        for e in cars:
            p = e.matrix_world.translation
            if abs(p.x - cp.x) < 3.2 and -6.0 < p.y - cp.y < 10.0:
                bad.add(e)
    for e in bad:
        e.hide_render = True
        seen = []
        for f in range(F(3.10), F(T_END) + 1):   # в каких кадрах уличной камеры она была видна
            sc.frame_set(f)
            v = world_to_camera_view(sc, c_out, e.matrix_world.translation)
            if 0 < v.x < 1 and 0 < v.y < 1 and v.z > 0:
                seen.append(f)
        print("UNDER CRANE", e.name, "seen", seen[:1], seen[-1:], len(seen), flush=True)


clear_under_crane()
if os.environ.get("PROBE"):
    sys.exit(0)

for o in max_meshes:
    for t, v in ((0.0, False), (T_GO - 0.02, True)):
        o.visible_camera = v
        o.keyframe_insert("visible_camera", frame=F(t))
    linearize([o], "CONSTANT")

# ---------------------------------------------------------------- рендер
props.sky_bluehour(sc, hdri_strength=0.22)
EXPO = float(os.environ.get("EXPO", "0.5"))
vol.render_setup(sc, int(720 * SC) // 2 * 2, int(1280 * SC) // 2 * 2, SMP, fps=FPS, mb=True, exposure=EXPO)
vol.compositor(sc, fog=(0.05, 0.07, 0.12), fog_amt=0.42, bloom=0.85)
print("BUILD", round(time.time() - t0, 1), "s, objects", len(bpy.data.objects))
if os.environ.get("SAVE_BLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVE_BLEND"])


def cam_at(f):
    cur = [n for n, a, b in SHOTS if F(a) <= f]
    return C[cur[-1]]


if MODE == "stills":
    times = [float(x) for x in argv[4].split(",")] if len(argv) > 4 else [0.5, 1.95, 2.6, 3.3, 4.0, 4.9]
    for t in times:
        f = F(t)
        sc.frame_set(f)
        sc.camera = cam_at(f)
        sc.render.filepath = os.path.join(OUT, f"t{t:05.2f}.png")
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        print("STILL", t, f, round(time.time() - t1, 1), "s", flush=True)
else:
    if len(argv) > 4 and "," in argv[4]:
        frames = [int(x) for x in argv[4].split(",")]
    else:
        f0 = int(argv[4]) if len(argv) > 4 else sc.frame_start
        f1 = int(argv[5]) if len(argv) > 5 else sc.frame_end
        frames = range(f0, f1 + 1)
    for f in frames:
        p = os.path.join(OUT, f"{f:04d}.png")
        if os.path.exists(p):
            continue
        try:
            os.close(os.open(p + ".lock", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        sc.frame_set(f)
        sc.camera = cam_at(f)
        sc.render.filepath = p
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        os.remove(p + ".lock")
        print("FRAME", f, round(time.time() - t1, 1), "s", flush=True)
