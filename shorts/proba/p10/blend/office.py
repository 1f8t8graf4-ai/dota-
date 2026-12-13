"""«Духless» — кабинет шефа в Blender, вечер (проба 13.12: может ли Claude в Blender как GPT).
Запуск:  ~/bpyenv/bin/python office.py <выход.png> [ширина высота пробы кадр]
  кадр: wide (шеф за столом) | far (дальний) | mid (по грудь) | face (лицо) | props (предметы) | city
Всё кодом: стол, кожа, лампа, чашка, договор, кресло, окно, Москва-Сити; шеф — chief.py."""
import sys, os, math, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from lib import *

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = argv[0] if argv else '/tmp/office.png'
W = int(argv[1]) if len(argv) > 1 else 540
H = int(argv[2]) if len(argv) > 2 else 960
SPP = int(argv[3]) if len(argv) > 3 else 32
SHOT = argv[4] if len(argv) > 4 else 'wide'
HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.environ.get('TEX', os.path.dirname(OUT))
random.seed(7)
reset()
sc = bpy.context.scene

# ---------- материалы ----------
M = {}
M['wood'] = mat_wood('wood')
M['wood_dark'] = mat_wood('wood_dark', dark=(0.035, 0.016, 0.010), light=(0.10, 0.045, 0.024), scale=(1.5, 30, 1.5))
M['pad'] = mat_leather('pad', (0.016, 0.042, 0.028), rough=(0.55, 0.78), crack=260, strength=0.12, coat=0.04)
M['chair'] = mat_leather('chair', (0.085, 0.030, 0.020), rough=(0.30, 0.55), crack=160, strength=0.2, coat=0.35)
M['brass'] = pbsdf('brass', (0.78, 0.55, 0.27), rough=0.24, metal=1.0)
M['glass_g'] = pbsdf('glass_g', (0.015, 0.20, 0.08), rough=0.06, coat=1.0, coat_r=0.02, emit=(0.05, 0.5, 0.18), emit_s=0.12)
M['shade_in'] = pbsdf('shade_in', (0.95, 0.9, 0.8), rough=0.5, emit=(1.0, 0.78, 0.5), emit_s=6.0)
M['porc'] = pbsdf('porc', (0.90, 0.88, 0.84), rough=0.12, coat=0.6, sss=0.08, sss_s=0.003)
M['coffee'] = pbsdf('coffee', (0.03, 0.012, 0.006), rough=0.04)
M['folder'] = mat_leather('folder', (0.16, 0.025, 0.035), rough=(0.35, 0.55), crack=220, strength=0.1)
M['doc'] = mat_image('doc', os.path.join(TEX, 'doc.png'), rough=0.65)
M['paper'] = pbsdf('paper', (0.86, 0.84, 0.79), rough=0.7)
M['lacq'] = pbsdf('lacq', (0.008, 0.008, 0.010), rough=0.08, coat=1.0)
M['book1'] = mat_fabric('book1', (0.10, 0.12, 0.20), rough=0.7, sheen=0.3, scale=400)
M['book2'] = mat_fabric('book2', (0.22, 0.05, 0.05), rough=0.7, sheen=0.3, scale=400)
M['metal_d'] = pbsdf('metal_d', (0.05, 0.05, 0.055), rough=0.35, metal=1.0)
M['floor'] = mat_wood('floor', dark=(0.02, 0.012, 0.009), light=(0.06, 0.03, 0.018), scale=(1, 6, 1))
M['wall'] = mat_wood('wall', dark=(0.018, 0.010, 0.008), light=(0.05, 0.025, 0.015), scale=(1, 1, 8))
M['ceil'] = pbsdf('ceil', (0.03, 0.03, 0.033), rough=0.9)

# ---------- стол ----------
TOP = 0.76
box('desk_top', (2.0, 0.95, 0.055), (0, 0.15, TOP - 0.0275), M['wood'], bevel=0.012, segs=4)
box('desk_front', (1.96, 0.05, 0.66), (0, -0.30, 0.37), M['wood'], bevel=0.008)
for x in (-0.80, 0.80):
    box('desk_ped', (0.38, 0.85, 0.66), (x, 0.15, 0.37), M['wood'], bevel=0.008)
# вставки-филёнки на передней панели
for x in (-0.45, 0.0, 0.45):
    box('desk_panel', (0.40, 0.02, 0.46), (x, -0.33, 0.36), M['wood_dark'], bevel=0.01)
# кожаный бювар
box('pad', (1.15, 0.62, 0.006), (0.0, 0.08, TOP + 0.003), M['pad'], bevel=0.003, segs=2)

# ---------- папка с договором ----------
def folder():
    rot = math.radians(-6)
    cx, cy = 0.05, -0.02
    z = TOP + 0.007
    # левая (обложка изнутри) и правая (с листом) половинки
    for sx in (-1, 1):
        b = box('folder_' + ('L' if sx < 0 else 'R'), (0.235, 0.325, 0.006), (0, 0, 0), M['folder'], bevel=0.002, segs=2)
        b.location = (cx + sx * 0.120 * math.cos(rot), cy + sx * 0.120 * math.sin(rot), z + 0.003)
        b.rotation_euler = (0, 0, rot)
    # лист договора на правой половине
    bpy.ops.mesh.primitive_plane_add(size=1)
    p = bpy.context.object; p.name = 'doc'
    p.scale = (0.205, 0.29, 1)
    bpy.ops.object.transform_apply(scale=True)
    p.location = (cx + 0.122 * math.cos(rot), cy + 0.122 * math.sin(rot), z + 0.0068)
    p.rotation_euler = (0, 0, rot)
    p.data.materials.append(M['doc'])
    # лёгкий изгиб листа
    mod(p, 'SUBSURF', levels=2, render_levels=3, subdivision_type='SIMPLE')
    # левая: пара пустых листов
    bpy.ops.mesh.primitive_plane_add(size=1)
    q = bpy.context.object; q.scale = (0.20, 0.285, 1)
    bpy.ops.object.transform_apply(scale=True)
    q.location = (cx - 0.118 * math.cos(rot), cy - 0.118 * math.sin(rot), z + 0.0066)
    q.rotation_euler = (0, 0, rot)
    q.data.materials.append(M['paper'])
folder()

# ---------- ручка ----------
def pen(loc, ang):
    prof = [(0.0, 0.0), (0.0025, 0.004), (0.0058, 0.02), (0.0066, 0.07), (0.0066, 0.125), (0.0058, 0.138), (0.0, 0.142)]
    p = lathe('pen', prof, 32, M['lacq'])
    ring = lathe('pen_ring', [(0.0068, 0.068), (0.0071, 0.069), (0.0071, 0.076), (0.0068, 0.077)], 32, M['brass'])
    clip = box('pen_clip', (0.0022, 0.0045, 0.05), (0, 0.0072, 0.105), M['brass'], bevel=0.0008, segs=2)
    tip = lathe('pen_tip', [(0.0, -0.012), (0.0024, -0.002), (0.0026, 0.004)], 24, M['brass'])
    for o in (p, ring, clip, tip):
        o.parent = None
    e = bpy.data.objects.new('pen_root', None); link(e)
    for o in (p, ring, clip, tip):
        o.parent = e
    e.location = loc
    e.rotation_euler = (math.radians(90), 0, ang)
pen((0.38, -0.02, TOP + 0.0072), math.radians(-70))

# ---------- чашка с блюдцем ----------
def cup(x, y):
    sau = lathe('saucer', [(0.0, 0.0), (0.045, 0.0), (0.050, 0.003), (0.072, 0.008), (0.076, 0.011), (0.074, 0.012),
                          (0.050, 0.006), (0.035, 0.0055), (0.0, 0.0055)], 64, M['porc'], loc=(x, y, TOP))
    rim = lathe('saucer_rim', [(0.0745, 0.0112), (0.0762, 0.0118), (0.0760, 0.0124), (0.0742, 0.012)], 64, M['brass'], loc=(x, y, TOP))
    c = lathe('cup', [(0.0, 0.006), (0.024, 0.006), (0.027, 0.010), (0.034, 0.030), (0.039, 0.058), (0.0405, 0.066),
                     (0.0385, 0.066), (0.0370, 0.058), (0.0325, 0.030), (0.0255, 0.012), (0.0, 0.012)], 64, M['porc'], loc=(x, y, TOP))
    r2 = lathe('cup_rim', [(0.0384, 0.0655), (0.0407, 0.0658), (0.0407, 0.0668), (0.0384, 0.0666)], 64, M['brass'], loc=(x, y, TOP))
    cf = lathe('coffee', [(0.0, 0.052), (0.0365, 0.052)], 64, M['coffee'], loc=(x, y, TOP))
    pts = [(0.036 + 0.018 * math.sin(a), 0, 0.045 + 0.016 * math.cos(a)) for a in [i * math.pi / 10 for i in range(11)]]
    h = tube('handle', [(x + p[0] * math.cos(0.7), y + p[0] * math.sin(0.7), TOP + p[2]) for p in pts], 0.0042, M['porc'], 14)
    sp = tube('spoon', [(x + 0.03, y - 0.055, TOP + 0.0125), (x + 0.10, y - 0.085, TOP + 0.016)], 0.0022, M['brass'], 10)
cup(-0.42, -0.08)

# ---------- лампа банкира ----------
def lamp(x, y):
    lathe('lamp_base', [(0.0, 0.0), (0.085, 0.0), (0.088, 0.006), (0.080, 0.014), (0.050, 0.022), (0.022, 0.030), (0.0, 0.031)], 64, M['brass'], loc=(x, y, TOP))
    tube('lamp_stem', [(x, y, TOP + 0.03), (x, y, TOP + 0.30)], 0.0085, M['brass'], 20)
    for sx in (-1, 1):
        tube('lamp_arm', [(x, y, TOP + 0.27), (x + sx * 0.06, y, TOP + 0.33), (x + sx * 0.09, y, TOP + 0.355)], 0.006, M['brass'], 14)
    # зелёный абажур — половина цилиндра, вытянут вдоль x
    L, R = 0.26, 0.085
    vs, fs = [], []
    n = 24
    for i in range(n + 1):
        a = math.pi * i / n
        for t in (-1, 1):
            vs.append((x + t * L / 2, y + R * math.cos(a), TOP + 0.36 + R * 0.62 * math.sin(a)))
    for i in range(n):
        fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    sh = mesh_obj('shade', vs, fs, M['glass_g'])
    mod(sh, 'SOLIDIFY', thickness=0.004, material_offset=1)
    mod(sh, 'SUBSURF', levels=1, render_levels=2)
    sh.data.materials.append(M['shade_in'])
    # торцы абажура
    for t in (-1, 1):
        cap = [(x + t * L / 2, y + R * math.cos(math.pi * i / n), TOP + 0.36 + R * 0.62 * math.sin(math.pi * i / n)) for i in range(n + 1)]
        mesh_obj('shade_cap', cap + [(x + t * L / 2, y, TOP + 0.36)], [tuple(range(n + 1))], M['glass_g'])
    # цепочка выключателя
    for k in range(9):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.003, location=(x + 0.05, y - 0.07, TOP + 0.33 - k * 0.0075), segments=10, ring_count=6)
        bpy.context.object.data.materials.append(M['brass'])
    # свет под абажуром
    li = bpy.data.lights.new('lamp_light', 'AREA'); li.shape = 'RECTANGLE'; li.size = 0.22; li.size_y = 0.08
    li.energy = 26; li.color = (1.0, 0.70, 0.42)
    lo = link(bpy.data.objects.new('lamp_light', li)); lo.location = (x, y, TOP + 0.34); lo.visible_camera = False
lamp(-0.66, 0.30)

# ---------- книги ----------
def books(x, y):
    z = TOP
    for i, (w, d, h, m) in enumerate([(0.24, 0.32, 0.045, M['book1']), (0.23, 0.30, 0.038, M['book2']), (0.22, 0.31, 0.04, M['book1'])]):
        b = box('book', (w, d, h), (x + (i % 2) * 0.01, y, z + h / 2), m, bevel=0.004)
        b.rotation_euler = (0, 0, math.radians(8 - i * 5))
        box('pages', (w - 0.006, d - 0.01, h * 0.75), (x + (i % 2) * 0.01 + 0.004, y - 0.003, z + h / 2), M['paper'], bevel=0.001, segs=1).rotation_euler = (0, 0, math.radians(8 - i * 5))
        z += h
books(0.68, 0.30)

# ---------- кресло (честерфилд с «ушами») ----------
CHY = 1.02
def chair():
    back = box('chair_back', (0.78, 0.20, 0.95), (0, CHY + 0.05, 1.02), M['chair'], bevel=0.07, segs=6)
    mod(back, 'SUBSURF', levels=1, render_levels=2)
    for sx in (-1, 1):
        w = box('chair_wing', (0.12, 0.42, 0.60), (sx * 0.40, CHY - 0.12, 1.12), M['chair'], bevel=0.05, segs=6)
        mod(w, 'SUBSURF', levels=1, render_levels=2)
        tube('chair_roll', [(sx * 0.40, CHY - 0.34, 1.44), (sx * 0.40, CHY + 0.1, 1.46)], 0.07, M['chair'], 24)
        # латунные гвоздики по краю
        for k in range(14):
            zz = 0.86 + k * 0.04
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0055, location=(sx * 0.462, CHY - 0.32, zz), segments=12, ring_count=8)
            bpy.context.object.data.materials.append(M['brass'])
    # стёжка спинки — ромбы кнопками
    for r in range(3):
        for c in range(5):
            xx = -0.28 + c * 0.14 + (0.07 if r % 2 else 0)
            if abs(xx) > 0.32:
                continue
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=(xx, CHY - 0.055, 1.18 + r * 0.11), segments=12, ring_count=8)
            o = bpy.context.object; o.scale = (1, 0.5, 1); o.data.materials.append(M['chair'])
    box('chair_seat', (0.78, 0.6, 0.18), (0, CHY - 0.25, 0.47), M['chair'], bevel=0.05, segs=5)
chair()

# ---------- комната ----------
box('floor', (8, 8, 0.02), (0, 1.5, -0.01), M['floor'], bevel=0)
box('ceil', (8, 8, 0.02), (0, 1.5, 3.2), M['ceil'], bevel=0)
WY = 2.25
for sx in (-1, 1):
    box('wall', (0.05, 5, 3.2), (sx * 2.4, 0.5, 1.6), M['wall'], bevel=0)
box('wall_back', (5, 0.05, 3.2), (0, -2.7, 1.6), M['wall'], bevel=0)
# окно во всю стену: стойки и подоконник
for k in range(-4, 5):
    box('mullion', (0.07, 0.09, 3.2), (k * 0.95, WY, 1.6), M['metal_d'], bevel=0.004)
box('sill', (8, 0.3, 0.12), (0, WY, 0.06), M['metal_d'], bevel=0.004)
box('transom', (8, 0.1, 0.07), (0, WY, 2.75), M['metal_d'], bevel=0.004)

# ---------- город: Москва-Сити в сумерках ----------
def mat_city(name, base, win_col, lit=0.45, scale=(1.0, 1.0, 1.0), haze_d=2600):
    m = pbsdf(name, base, rough=0.12, metal=0.6)
    nt, N, L, b = nodes(m)
    v = tex_coord(nt, 'Object', scale)
    br = N.new('ShaderNodeTexBrick')
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Mortar Size'].default_value = 0.36
    br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = 1.0
    br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (0, 0, 0, 1)
    br.inputs['Mortar'].default_value = (0, 0, 0, 1)
    br.offset = 0.0
    L.new(v, br.inputs['Vector'])
    wn = N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '3D'
    fl = N.new('ShaderNodeVectorMath'); fl.operation = 'SNAP'; fl.inputs[1].default_value = (1, 1, 1)
    L.new(v, fl.inputs[0]); L.new(fl.outputs[0], wn.inputs['Vector'])
    lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = lit
    L.new(wn.outputs['Value'], lt.inputs[0])
    mask = N.new('ShaderNodeMath'); mask.operation = 'MULTIPLY'
    L.new(br.outputs['Fac'], mask.inputs[0]); L.new(lt.outputs[0], mask.inputs[1])
    # mortar fac: brick Fac=1 у раствора → окно = 1-Fac
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    L.new(br.outputs['Fac'], inv.inputs[1])
    m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'
    L.new(inv.outputs[0], m2.inputs[0]); L.new(lt.outputs[0], m2.inputs[1])
    em = N.new('ShaderNodeMath'); em.operation = 'MULTIPLY'; em.inputs[1].default_value = 1.25
    L.new(m2.outputs[0], em.inputs[0])
    b.inputs['Emission Color'].default_value = (*win_col, 1)
    L.new(em.outputs[0], b.inputs['Emission Strength'])
    # дымка по расстоянию: смешиваем с цветом неба
    cam = N.new('ShaderNodeCameraData')
    dv = N.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = haze_d
    L.new(cam.outputs['View Distance'], dv.inputs[0])
    ex = N.new('ShaderNodeMath'); ex.operation = 'EXPONENT'
    ng = N.new('ShaderNodeMath'); ng.operation = 'MULTIPLY'; ng.inputs[1].default_value = -1
    L.new(dv.outputs[0], ng.inputs[0]); L.new(ng.outputs[0], ex.inputs[0])
    hz = N.new('ShaderNodeEmission'); hz.inputs['Color'].default_value = (0.16, 0.10, 0.12, 1); hz.inputs['Strength'].default_value = 1.0
    mix = N.new('ShaderNodeMixShader')
    L.new(ex.outputs[0], mix.inputs['Fac'])
    out = N['Material Output']
    L.new(hz.outputs[0], mix.inputs[1]); L.new(b.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs['Surface'])
    return m

CZ = -190.0  # земля города ниже нас: мы на ~50-м этаже
mc_blue = mat_city('city_blue', (0.03, 0.05, 0.09), (1.0, 0.82, 0.55), lit=0.45, scale=(0.62, 0.62, 0.62))
mc_warm = mat_city('city_warm', (0.06, 0.045, 0.035), (1.0, 0.75, 0.45), lit=0.35, scale=(0.3, 0.3, 0.3))
mc_glass = mat_city('city_glass', (0.05, 0.09, 0.14), (0.85, 0.9, 1.0), lit=0.42, scale=(0.62, 0.62, 0.62))
mc_bronze = mat_city('city_bronze', (0.12, 0.07, 0.04), (1.0, 0.78, 0.5), lit=0.45, scale=(0.62, 0.62, 0.62))

def bld(name, x, y, w, d, h, m, rot=0.0, twist=0.0):
    b = box(name, (w, d, h), (x, y, CZ + h / 2), m, bevel=0)
    b.rotation_euler = (0, 0, rot)
    if twist:
        mod(b, 'SIMPLE_DEFORM', deform_method='TWIST', angle=twist, deform_axis='Z')
        sd = b.modifiers[-1]
        # нужна сетка по высоте для скрутки
        b.modifiers.remove(sd)
        activate(b); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=40); bpy.ops.object.mode_set(mode='OBJECT')
        mod(b, 'SIMPLE_DEFORM', deform_method='TWIST', angle=twist, deform_axis='Z')
    return b

# Москва-Сити кучей, чуть левее центра окна
cx0, cy0 = 80.0, 600.0   # за спиной шефа, чуть левее
bld('fed_w', cx0 - 20, cy0 + 20, 48, 48, 374, mc_glass, rot=0.78)
bld('fed_e', cx0 + 12, cy0 + 35, 42, 42, 242, mc_glass, rot=0.78)
tube('fed_spire', [(cx0 - 20, cy0 + 20, CZ + 374), (cx0 - 20, cy0 + 20, CZ + 400)], 1.6, mc_glass, 8)
bld('mercury', cx0 + 45, cy0 - 5, 44, 44, 338, mc_bronze, rot=0.2)
bld('mercury_top', cx0 + 45, cy0 - 5, 30, 30, 352, mc_bronze, rot=0.2)
bld('evolution', cx0 - 65, cy0 - 15, 40, 40, 246, mc_blue, rot=0.3, twist=math.radians(150))
bld('oko_s', cx0 + 85, cy0 + 30, 46, 46, 354, mc_blue, rot=0.1)
bld('oko_n', cx0 + 115, cy0 + 55, 40, 40, 245, mc_glass, rot=0.1)
bld('imperia', cx0 - 105, cy0 + 25, 50, 36, 239, mc_blue, rot=-0.2)
# сталинская высотка справа, вдали
SX, SY = 420.0, 1050.0
bld('stalin_base', SX, SY, 120, 70, 120, mc_warm)
bld('stalin_mid', SX, SY, 60, 50, 175, mc_warm)
bld('stalin_top', SX, SY, 34, 34, 206, mc_warm)
tube('stalin_spire', [(SX, SY, CZ + 206), (SX, SY, CZ + 250)], 3.0, mc_warm, 8)
# обычный город вокруг и до горизонта
for i in range(420):
    x = random.uniform(-1600, 1600)
    y = random.uniform(300, 3200)
    if abs(x - cx0) < 260 and abs(y - cy0) < 200:
        continue
    h = random.uniform(25, 110) + (40 if random.random() < 0.1 else 0)
    w = random.uniform(25, 70); d = random.uniform(20, 60)
    bld('b', x, y, w, d, h, random.choice([mc_blue, mc_warm, mc_warm]), rot=random.uniform(-0.3, 0.3))

# ---------- небо: сумерки ----------
wd = bpy.data.worlds.new('world'); sc.world = wd; wd.use_nodes = True
nt = wd.node_tree; N = nt.nodes; Lk = nt.links
bg = N['Background']
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ')
Lk.new(tc.outputs['Generated'], sep.inputs[0])
zm = N.new('ShaderNodeMath'); zm.operation = 'MULTIPLY_ADD'; zm.inputs[1].default_value = 0.5; zm.inputs[2].default_value = 0.5
Lk.new(sep.outputs['Z'], zm.inputs[0])
sky = ramp(nt, zm.outputs[0], [(0.42, (0.05, 0.035, 0.05)), (0.50, (0.70, 0.32, 0.18)), (0.54, (0.42, 0.24, 0.30)), (0.60, (0.22, 0.18, 0.36)), (0.72, (0.09, 0.11, 0.27)), (0.88, (0.035, 0.05, 0.14)), (1.0, (0.015, 0.022, 0.07))])
Lk.new(sky, bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.42

# ---------- свет ----------
def area(name, size, loc, target, energy, color, shape='RECTANGLE', size_y=None):
    li = bpy.data.lights.new(name, 'AREA'); li.shape = shape; li.size = size
    if size_y:
        li.size_y = size_y
    li.energy = energy; li.color = color
    o = link(bpy.data.objects.new(name, li)); o.location = loc; look_at(o, target)
    o.visible_camera = False; o.visible_glossy = name != 'window'
    return o
area('window', 6.0, (0, WY - 0.05, 1.6), (0, 0, 1.2), 70, (0.50, 0.62, 1.0), size_y=3.0)   # холодный контровой от окна
area('key', 0.60, (-1.25, 0.25, 1.85), (0.0, 0.78, 1.45), 34, (1.0, 0.74, 0.50))               # тёплый ключ сбоку слева: лицо лепится светотенью
area('fill', 2.0, (1.6, -2.2, 1.4), (0, 0.6, 1.2), 2.5, (0.6, 0.7, 1.0))                        # еле-еле холодная заливка справа
area('rim_r', 0.5, (0.85, 1.55, 1.85), (0, 0.78, 1.45), 22, (0.65, 0.75, 1.0))                    # кромка справа сзади

# ---------- шеф ----------
import chief
HEAD = chief.build(TOP, CHY)

# ---------- камера ----------
cd = bpy.data.cameras.new('cam'); cam = link(bpy.data.objects.new('cam', cd)); sc.camera = cam
cd.sensor_fit = 'AUTO'; cd.sensor_width = 36
SH = {
    'wide': ((-0.34, -1.12, 1.22), (0.0, 0.62, 1.12), 32, 2.0),    # шеф за столом, как у GPT
    'far': ((-0.55, -1.60, 1.06), (0.02, 0.60, 1.14), 30, 1.2),     # дальний план (было «wide» в v1)
    'mid': ((-0.24, -0.55, 1.42), (0.0, 0.72, 1.36), 50, 1.8),     # по грудь
    'face': ((-0.10, 0.05, 1.50), (0.0, 0.80, 1.48), 60, 2.8),     # лицо крупно
    'city': ((0.0, 2.0, 1.1), (250.0, 560.0, 60.0), 24, 16),
    'props': ((-0.70, -0.95, 1.08), (-0.10, 0.10, TOP), 45, 2.8),
}
loc, tgt, lens, fst = SH[SHOT]
cam.location = loc; look_at(cam, tgt); cd.lens = lens
cd.dof.use_dof = True; cd.dof.aperture_fstop = fst
cd.dof.focus_distance = (Vector(HEAD) - Vector((0, 0.10, 0)) - Vector(loc)).length if SHOT != 'props' else (Vector(tgt) - Vector(loc)).length

# ---------- рендер ----------
r = sc.render
ENGINE = os.environ.get('ENGINE', 'CYCLES')
if ENGINE != 'EEVEE':
    r.engine = 'CYCLES'
else:  # Eevee (растеризация на OpenGL; здесь — программный Mesa, без видеокарты)
    for e in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
        try:
            r.engine = e
            break
        except TypeError:
            pass
    ee = sc.eevee
    ee.taa_render_samples = SPP
    for k, v in (('use_raytracing', True), ('use_shadows', True), ('use_gtao', True), ('use_volumetric_shadows', False)):
        if hasattr(ee, k):
            setattr(ee, k, v)
    for o in bpy.data.objects:  # у ламп Eevee своя мягкость: берём размер как есть
        pass
sc.cycles.device = 'CPU'
sc.cycles.samples = SPP; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.02
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 3; sc.cycles.transmission_bounces = 4
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.cycles.blur_glossy = 1.0
r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100
r.film_transparent = False
sc.view_settings.view_transform = 'AgX'
try:
    sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
sc.view_settings.exposure = 0.0
r.filepath = OUT
if os.environ.get('NO_RENDER') != '1':  # anim.py строит сцену этим же файлом и рендерит сам
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print(f'РЕНДЕР {SHOT} {W}x{H} spp={SPP}: {time.time() - t:.1f} с -> {OUT}')
