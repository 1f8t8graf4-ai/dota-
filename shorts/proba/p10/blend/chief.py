"""Шеф банка для кабинета (Blender, кодом): грузный, седой, волосы назад, сидит, руки на столе.
Тело — «лофт» из сечений (живот, широкие плечи костюма), рукава — трубки, кисти — hand.py,
голова — сфера, черты лица сдвигом точек (нос со спинкой, тяжёлые веки, тонкие губы, брыли).
v2 (13.12): шире плечи, короче и толще шея, глаза под надбровьем, веки и линия ресниц,
брови полосой по коже, седые волосы с объёмом и зачёсом, галстук лежит на рубашке."""
import bpy, bmesh, math
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
from lib import *
from hand import hand as hand2

D = bpy.data


def smooth01(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def g2(dx, dz, sx, sz):
    return math.exp(-((dx / sx) ** 2 + (dz / sz) ** 2))


# ---------- голова: размеры ----------
AX, AY, AZ = 0.090, 0.106, 0.122
HS = 1.12        # голова чуть крупнее (стилизация, как у мультфильмов)
EX, EZ = 0.0325, 0.0150   # центр глаза на лице
ER = 0.0134      # радиус глазного яблока
MZ, MW = -0.0470, 0.0245  # рот: высота и полуширина
HL = 0.084       # линия волос надо лбом


# ---------- материалы ----------
def materials():
    M = {}
    M['suit'] = mat_fabric('suit', (0.022, 0.026, 0.040), rough=0.60, sheen=0.06, scale=1100, strength=0.05)
    M['lapel'] = mat_fabric('lapel', (0.018, 0.021, 0.032), rough=0.45, sheen=0.10, scale=1100, strength=0.04)
    M['shirt'] = mat_fabric('shirt', (0.70, 0.71, 0.74), rough=0.75, sheen=0.2, scale=1400, strength=0.03)
    M['tie'] = mat_fabric('tie', (0.20, 0.020, 0.030), rough=0.30, sheen=0.35, scale=900, strength=0.03)
    skin = pbsdf('skin', (0.62, 0.38, 0.28), rough=0.44, sss=0.07, sss_r=(1.0, 0.35, 0.22), sss_s=0.004, spec=0.5)
    nt, N, L, b = nodes(skin)
    v = tex_coord(nt, 'Object')
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 60; no.inputs['Detail'].default_value = 4
    L.new(v, no.inputs['Vector'])
    pores = N.new('ShaderNodeTexNoise'); pores.inputs['Scale'].default_value = 900; pores.inputs['Detail'].default_value = 2
    L.new(v, pores.inputs['Vector'])
    hh = N.new('ShaderNodeMath'); hh.operation = 'MULTIPLY_ADD'; hh.inputs[1].default_value = 0.35
    L.new(pores.outputs['Fac'], hh.inputs[0]); L.new(no.outputs['Fac'], hh.inputs[2])
    L.new(bump(nt, hh.outputs[0], 0.08, 0.0004), b.inputs['Normal'])
    c = ramp(nt, no.outputs['Fac'], [(0.3, (0.54, 0.32, 0.23)), (0.7, (0.66, 0.41, 0.30))])
    L.new(c, b.inputs['Base Color'])
    M['skin'] = skin
    # кожа головы: умножаем на цвет точек «tone» (румянец, губы, щетина)
    sh = skin.copy(); sh.name = 'skin_head'
    nt, N, L, b = nodes(sh)
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'tone'
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1.0
    col_in = b.inputs['Base Color'].links[0].from_socket
    L.new(col_in, mul.inputs['A']); L.new(at.outputs['Color'], mul.inputs['B'])
    L.new(mul.outputs['Result'], b.inputs['Base Color'])
    M['skin_head'] = sh
    # седые волосы «соль с перцем», зачёс назад: полосы вдоль затылка
    M['hair'] = pbsdf('hair', (0.40, 0.40, 0.41), rough=0.42, sheen=0.25)
    nt, N, L, b = nodes(M['hair'])
    v = tex_coord(nt, 'Object', (420, 5, 60))
    w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 1.0; w.inputs['Detail'].default_value = 4
    L.new(v, w.inputs['Vector'])
    L.new(bump(nt, w.outputs['Fac'], 0.45, 0.0012), b.inputs['Normal'])
    c = ramp(nt, w.outputs['Fac'], [(0.28, (0.07, 0.07, 0.075)), (0.48, (0.26, 0.26, 0.27)), (0.66, (0.50, 0.50, 0.51)), (0.86, (0.78, 0.78, 0.79))])
    L.new(c, b.inputs['Base Color'])
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'he'
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 900; L.new(tex_coord(nt, 'Object'), nz.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.6
    L.new(nz.outputs['Fac'], ad.inputs[0]); L.new(at.outputs['Fac'], ad.inputs[2])
    st = N.new('ShaderNodeMapRange'); st.inputs['From Min'].default_value = 0.64; st.inputs['From Max'].default_value = 0.80
    st.clamp = True
    L.new(ad.outputs[0], st.inputs['Value'])
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    L.new(st.outputs[0], mx.inputs['Fac']); L.new(tr.outputs[0], mx.inputs[1]); L.new(b.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N['Material Output'].inputs['Surface'])
    # брови: тёмно-седые волоски поперёк полосы
    M['brow'] = pbsdf('brow', (0.10, 0.095, 0.09), rough=0.55, sheen=0.4)
    nt, N, L, b = nodes(M['brow'])
    v = tex_coord(nt, 'Object', (1800, 300, 300))
    w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 1.0; L.new(v, w.inputs['Vector'])
    L.new(bump(nt, w.outputs['Fac'], 0.5, 0.0006), b.inputs['Normal'])
    c = ramp(nt, w.outputs['Fac'], [(0.35, (0.030, 0.027, 0.026)), (0.75, (0.17, 0.16, 0.155))])
    L.new(c, b.inputs['Base Color'])
    M['lash'] = pbsdf('lash', (0.025, 0.018, 0.016), rough=0.6)
    M['sclera'] = pbsdf('sclera', (0.74, 0.69, 0.64), rough=0.06, coat=1.0, coat_r=0.0)
    # зрачок и радужка по координатам глаза (вперёд = -Y)
    e = M['sclera']; nt, N, L, b = nodes(e)
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0])
    r2 = N.new('ShaderNodeMath'); r2.operation = 'MULTIPLY'; L.new(sp.outputs['X'], r2.inputs[0]); L.new(sp.outputs['X'], r2.inputs[1])
    z2 = N.new('ShaderNodeMath'); z2.operation = 'MULTIPLY'; L.new(sp.outputs['Z'], z2.inputs[0]); L.new(sp.outputs['Z'], z2.inputs[1])
    s2 = N.new('ShaderNodeMath'); s2.operation = 'ADD'; L.new(r2.outputs[0], s2.inputs[0]); L.new(z2.outputs[0], s2.inputs[1])
    rr0 = N.new('ShaderNodeMath'); rr0.operation = 'SQRT'; L.new(s2.outputs[0], rr0.inputs[0])
    rr = N.new('ShaderNodeMath'); rr.operation = 'DIVIDE'; rr.inputs[1].default_value = ER; L.new(rr0.outputs[0], rr.inputs[0])
    front = N.new('ShaderNodeMath'); front.operation = 'LESS_THAN'; front.inputs[1].default_value = 0.0
    L.new(sp.outputs['Y'], front.inputs[0])
    col = ramp(nt, rr.outputs[0], [(0.0, (0.008, 0.008, 0.008)), (0.20, (0.008, 0.008, 0.008)), (0.235, (0.17, 0.14, 0.09)),
                                   (0.42, (0.27, 0.24, 0.17)), (0.52, (0.12, 0.10, 0.075)), (0.56, (0.05, 0.045, 0.04)),
                                   (0.60, (0.72, 0.67, 0.62)), (1.0, (0.70, 0.62, 0.58))])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    mx.inputs['A'].default_value = (0.70, 0.62, 0.58, 1)
    L.new(front.outputs[0], mx.inputs['Factor']); L.new(col, mx.inputs['B'])
    L.new(mx.outputs['Result'], b.inputs['Base Color'])
    M['gold'] = pbsdf('gold', (0.85, 0.62, 0.28), rough=0.2, metal=1.0)
    M['strap'] = mat_leather('strap', (0.06, 0.03, 0.02), rough=(0.4, 0.6), crack=400, strength=0.1)
    M['button'] = pbsdf('button', (0.02, 0.02, 0.022), rough=0.25, coat=0.6)
    return M


# ---------- тело ----------
LV = [  # z, yc, rx, ry, n (квадратность сечения)
    (0.55, 0.86, 0.215, 0.200, 2.3),
    (0.70, 0.80, 0.236, 0.240, 2.3),
    (0.86, 0.785, 0.240, 0.242, 2.4),
    (1.00, 0.80, 0.234, 0.190, 2.6),
    (1.12, 0.815, 0.238, 0.160, 2.8),
    (1.22, 0.83, 0.250, 0.146, 3.3),
    (1.285, 0.84, 0.240, 0.128, 3.6),
    (1.330, 0.85, 0.172, 0.112, 2.6),
    (1.360, 0.855, 0.104, 0.098, 2.0),
]


def lv_at(z):
    if z <= LV[0][0]:
        return LV[0][1:]
    for a, b in zip(LV, LV[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            t = t * t * (3 - 2 * t)
            return tuple(a[i] + (b[i] - a[i]) * t for i in range(1, 5))
    return LV[-1][1:]


def sect(z, th):
    yc, rx, ry, n = lv_at(z)
    c, s = math.cos(th), math.sin(th)
    e = 2.0 / n
    return (rx * math.copysign(abs(c) ** e, c), yc + ry * math.copysign(abs(s) ** e, s), z)


def front_y(x, z):
    yc, rx, ry, n = lv_at(z)
    u = min(0.999, abs(x) / rx)
    return yc - ry * (1 - u ** n) ** (1 / n)


def wrinkle(ob, strength, size):
    tx = D.textures.get('folds_%g' % size) or D.textures.new('folds_%g' % size, 'CLOUDS')
    tx.noise_scale = size; tx.noise_depth = 2
    d = ob.modifiers.new('folds', 'DISPLACE'); d.texture = tx; d.strength = strength; d.mid_level = 0.5
    d.texture_coords = 'GLOBAL'


def torso(M):
    zs = [0.55 + i * (1.36 - 0.55) / 64 for i in range(65)]
    ns = 80
    vs, fs = [], []
    for z in zs:
        for k in range(ns):
            vs.append(sect(z, 2 * math.pi * k / ns))
    for i in range(len(zs) - 1):
        for k in range(ns):
            k2 = (k + 1) % ns
            fs.append((i * ns + k, i * ns + k2, (i + 1) * ns + k2, (i + 1) * ns + k))
    ob = mesh_obj('jacket', vs, fs, M['suit'])
    mod(ob, 'SUBSURF', levels=1, render_levels=2)
    wrinkle(ob, 0.0045, 0.07)
    return ob


def surf(x, z, off=0.0):
    """Точка на передней поверхности пиджака (+ отступ наружу, к камере)."""
    return Vector((x, front_y(x, z) - off, z))


def strip(name, left, right, mat, thick=0.004, sub=2):
    """Полоса между двумя ломаными (одинаковой длины)."""
    vs = [tuple(p) for p in left] + [tuple(p) for p in right]
    n = len(left)
    fs = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]
    ob = mesh_obj(name, vs, fs, mat)
    if thick:
        mod(ob, 'SOLIDIFY', thickness=thick, offset=0)
    if sub:
        mod(ob, 'SUBSURF', levels=sub, render_levels=sub)
    return ob


ZB = 0.975  # пуговица


def front_parts(M):
    # рубашка в вырезе
    L_, R_ = [], []
    for i in range(16):
        t = i / 15
        z = 1.352 - t * (1.352 - ZB + 0.02)
        hw = 0.088 * (1 - t) ** 1.1 + 0.008
        L_.append(surf(-hw, z, 0.0050)); R_.append(surf(hw, z, 0.0050))
    strip('shirt_front', L_, R_, M['shirt'], thick=0.002, sub=1)
    # галстук лежит на рубашке: узкий под узлом, шире книзу, уходит под пиджак у пуговицы
    tl, tr = [], []
    for i in range(18):
        t = i / 17
        z = 1.316 - t * (1.316 - ZB - 0.01)
        hw = 0.0120 + 0.0200 * t ** 0.8
        o = 0.0078 + 0.0012 * t
        tl.append(surf(-hw, z, o)); tr.append(surf(hw, z, o))
    strip('tie', tl, tr, M['tie'], thick=0.0035)
    tie_knot(M, surf(0, 1.322, 0.013))
    # лацканы: от воротника вниз к пуговице, ширина растёт к груди, «зубец» на ~1.23
    for sx in (-1, 1):
        a, b = [], []
        for i in range(20):
            t = i / 19
            z = 1.35 - t * (1.35 - ZB)
            inner = sx * (0.090 * (1 - t) ** 1.1 + 0.004)
            w = 0.026 + 0.060 * math.sin(math.pi * min(1, t * 1.35)) * (1 - 0.35 * t)
            if 0.20 < t < 0.27:
                w *= 0.5  # вырез лацкана
            outer = inner + sx * w
            off = 0.0095 + 0.007 * math.sin(math.pi * t)
            a.append(surf(inner, z, off)); b.append(surf(outer, z, off - 0.002))
        strip('lapel', a, b, M['lapel'], thick=0.006)
    # пуговицы и платок
    for z in (ZB, ZB - 0.105):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.0100, depth=0.004, location=tuple(surf(0.0, z, 0.006)), rotation=(math.pi / 2, 0, 0))
        bpy.context.object.data.materials.append(M['button'])
    sq = [surf(0.11, 1.12, 0.004), surf(0.178, 1.13, 0.004), surf(0.162, 1.157, 0.007), surf(0.13, 1.162, 0.007)]
    mesh_obj('pocket_sq', [tuple(p) for p in sq], [(0, 1, 2, 3)], M['shirt'])
    strip('pocket', [surf(0.10, 1.115, 0.003), surf(0.188, 1.125, 0.003)], [surf(0.10, 1.108, 0.003), surf(0.188, 1.118, 0.003)], M['lapel'], thick=0.003, sub=0)


def tie_knot(M, c):
    """Узел: трапеция шире сверху, скруглена, верх наклонён к шее."""
    vs = []
    for y, sc in ((0.0, 1.0), (0.020, 0.80)):
        vs += [(-0.024 * sc, y, 0.020), (0.024 * sc, y, 0.020), (0.012 * sc, y, -0.021), (-0.012 * sc, y, -0.021)]
    fs = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    k = mesh_obj('tie_knot', vs, fs, M['tie'])
    mod(k, 'BEVEL', width=0.006, segments=3)
    mod(k, 'SUBSURF', levels=2, render_levels=2)
    k.location = c
    k.rotation_euler = (math.radians(-14), 0, 0)
    return k


# ---------- рукава и кисти ----------
def arm(M, sx, shoulder, elbow, wrist):
    sh, el, wr = Vector(shoulder), Vector(elbow), Vector(wrist)
    pts, rs = [], []
    for i in range(9):
        t = i / 8
        pts.append(sh.lerp(el, t)); rs.append(0.080 - 0.011 * t)
    for i in range(1, 9):
        t = i / 8
        pts.append(el.lerp(wr, t)); rs.append(0.068 - 0.016 * t)
    s = tube('sleeve', pts, rs, M['suit'], 24)
    mod(s, 'SUBSURF', levels=2, render_levels=2)
    wrinkle(s, 0.009, 0.040)
    d = (wr - el).normalized()
    tube('cuff', [wr - d * 0.004, wr + d * 0.022], 0.046, M['shirt'], 24)
    return d


def watch(M, wr, d):
    up = Vector((0, 0, 1))
    w = Vector(wr) - d * 0.012
    tube('watch_band', [w - d * 0.009, w + d * 0.009], 0.036, M['strap'], 28)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=0.008, location=tuple(w + up * 0.033))
    bpy.context.object.data.materials.append(M['gold'])
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0155, depth=0.002, location=tuple(w + up * 0.0375))
    bpy.context.object.data.materials.append(pbsdf('dial', (0.02, 0.05, 0.04), rough=0.1, coat=1.0))


# ---------- голова ----------
def nose_h(X, Z):
    """Насколько нос выступает вперёд (м) в точке лица."""
    zb = smooth01(0.034, -0.006, Z)               # 0 у переносицы → 1 у кончика
    wb = 0.0078 + 0.0042 * zb                       # спинка: узкая сверху, шире к кончику
    hb = 0.0040 + 0.0185 * zb
    if Z < -0.010:
        hb *= math.exp(-((Z + 0.010) / 0.0085) ** 2)
    bridge = hb * math.exp(-abs(X / wb) ** 3) * smooth01(0.050, 0.030, Z)
    tip = 0.0085 * g2(X, Z + 0.0110, 0.0105, 0.0095)
    return bridge + tip


def head_shape(p):
    """p — точка единичной сферы (x, y, z), лицо смотрит в -y. Возвращает точку и цвет «tone»."""
    x, y, z = p
    X, Y, Z = x * AX, y * AY, z * AZ
    jaw = smooth01(0.0, -0.10, Z)
    X *= 1 + 0.07 * jaw + 0.045 * smooth01(0.0, 0.08, Z)   # тяжёлая челюсть, широкий лоб
    if Y < 0:
        Y *= 1 + 0.05 * jaw
    if Z > 0.07:
        Z = 0.07 + (Z - 0.07) * 0.88  # макушка площе
    if Y < -0.050:
        Y = -0.050 + (Y + 0.050) * 0.70  # плоскость лица
    if Y > 0.03 and Z > 0:
        Y *= 1.03
    n = Vector((X / AX ** 2, Y / AY ** 2, Z / AZ ** 2)).normalized()
    fr = smooth01(-0.02, -0.065, Y)  # насколько точка на лице
    dsp = 0.0
    dv = Vector((0, 0, 0))
    ax = abs(X)
    nose = nose_h(X, Z) * fr
    dv += Vector((0, -1, 0)) * nose
    dsp -= 0.0030 * g2(X, Z - 0.036, 0.010, 0.0055) * fr          # переносица чуть вглубь
    for s in (-1, 1):
        # крылья носа и бороздка вокруг них
        dv += Vector((0, -1, 0)) * 0.0085 * g2(X - s * 0.0150, Z + 0.0190, 0.0070, 0.0066) * fr
        rr = math.hypot((X - s * 0.0150) / 0.0095, (Z + 0.0190) / 0.0090)
        dsp -= 0.0020 * math.exp(-((rr - 1.0) / 0.25) ** 2) * smooth01(-0.003, 0.004, s * (X - s * 0.0150)) * fr
        ex = X - s * EX
        dsp -= 0.0125 * g2(ex, Z - EZ, 0.0165, 0.0115) * fr                 # глазница
        dsp += 0.0078 * g2(X - s * 0.031, Z - 0.0345, 0.025, 0.0075) * fr   # надбровная дуга низко над глазом
        dsp += 0.0060 * g2(X - s * 0.053, Z + 0.004, 0.015, 0.010) * fr     # скула
        dsp += 0.0095 * g2(X - s * 0.046, Z + 0.032, 0.021, 0.022) * fr     # щека
        dsp += 0.0070 * g2(X - s * 0.056, Z + 0.076, 0.018, 0.022)          # брыли
        dsp += 0.0034 * g2(ex, Z - (EZ - 0.0145), 0.0125, 0.0040) * fr      # мешок под глазом
        dsp -= 0.0026 * g2(ex + s * 0.002, Z - (EZ - 0.0205), 0.0120, 0.0020) * fr
        # складка верхнего века дугой над глазом
        dsp -= 0.0022 * math.exp(-(ex / 0.0125) ** 2 - ((Z - (EZ + 0.0105) - 0.0030 * (ex / 0.0125) ** 2) / 0.0017) ** 2) * fr
        # носогубная складка: борозда и нависающая над ней щека
        u = (Z + 0.020) / -0.040
        if -0.15 <= u <= 1.45:
            cx = s * (0.0205 + 0.0110 * u + 0.004 * u * u)
            e = smooth01(-0.15, 0.10, u) * smooth01(1.45, 1.0, u)
            dsp -= 0.0024 * math.exp(-((X - cx) / 0.0030) ** 2) * e * fr
            dsp += 0.0022 * math.exp(-((X - cx - s * 0.0058) / 0.0048) ** 2) * e * fr
        dsp -= 0.0016 * g2(X - s * 0.0055, Z - 0.041, 0.0014, 0.0065) * fr   # морщинка между бровей
    # рот: тонкие губы, уголки вниз
    mz = MZ - 0.0035 * (ax / MW) ** 2
    if ax < MW * 1.25:
        k = max(0.0, 1 - (ax / (MW * 1.2)) ** 2) ** 0.6
        dsp -= 0.0040 * math.exp(-((Z - mz) / 0.0012) ** 2) * k * fr
        dsp += 0.0020 * math.exp(-((Z - (mz + 0.0042)) / 0.0028) ** 2) * k * fr
        dsp += 0.0032 * math.exp(-((Z - (mz - 0.0052)) / 0.0036) ** 2) * k * fr
        dsp -= 0.0030 * math.exp(-((Z - (mz - 0.0150)) / 0.0036) ** 2) * k * fr
    for s in (-1, 1):
        dsp -= 0.0018 * g2(X - s * MW, Z - (MZ - 0.0035), 0.0030, 0.0035) * fr
        dsp += 0.0008 * g2(X - s * 0.0045, Z + 0.035, 0.0018, 0.0060) * fr   # края фильтрума
    dsp -= 0.0014 * g2(X, Z + 0.035, 0.0032, 0.0060) * fr                   # фильтрум
    if ax < 0.045:  # морщины на лбу
        for zw in (0.060, 0.070, 0.080):
            dsp -= 0.0010 * math.exp(-((Z - zw - 0.004 * (ax / 0.045) ** 2) / 0.0015) ** 2) * (1 - ax / 0.045) * fr
    # подбородок и второй подбородок
    dsp += 0.0105 * g2(X, Z + 0.086, 0.021, 0.015) * fr
    if Z < -0.075:
        dv += Vector((0, -0.55, -1)).normalized() * 0.014 * g2(X, Z + 0.108, 0.050, 0.020) * smooth01(0.06, -0.06, Y)
    P = Vector((X, Y, Z)) + n * dsp + dv
    # цвет: румянец, красноватый нос, губы, тени век, ноздри, синеватая щетина
    r = Vector((1.0, 1.0, 1.0))
    for s in (-1, 1):
        r = r.lerp(Vector((1.10, 0.82, 0.78)), 0.55 * g2(X - s * 0.046, Z + 0.024, 0.022, 0.020) * fr)
        r = r.lerp(Vector((0.86, 0.72, 0.74)), 0.45 * g2(X - s * EX, Z - (EZ - 0.009), 0.016, 0.008) * fr)
        r = r.lerp(Vector((0.90, 0.78, 0.78)), 0.40 * g2(X - s * EX, Z - (EZ + 0.008), 0.016, 0.006) * fr)
        r = r.lerp(Vector((0.30, 0.20, 0.20)), 0.85 * g2(X - s * 0.0080, Z + 0.0245, 0.0042, 0.0026) * fr)
    r = r.lerp(Vector((1.12, 0.80, 0.76)), 0.75 * min(1.0, nose / 0.026))
    if ax < MW:
        lip = math.exp(-((Z - (mz - 0.001)) / 0.0075) ** 2) * (1 - (ax / MW) ** 2) * fr
        r = r.lerp(Vector((0.84, 0.58, 0.56)), 0.75 * lip)
    stub = smooth01(-0.03, -0.09, Z) * smooth01(0.03, -0.04, Y) * (1 - math.exp(-((Z - mz) / 0.01) ** 2))
    r = r.lerp(Vector((0.82, 0.82, 0.88)), 0.28 * stub)
    return P, r


def _bm_of(me):
    bm = bmesh.new(); bm.from_mesh(me)
    return bm


def head(M, center, yaw, pitch):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=192, v_segments=144, radius=1.0)
    col = bm.loops.layers.color.new('tone')
    vcol = {}
    for v in bm.verts:
        P, c = head_shape(tuple(v.co))
        v.co = P
        vcol[v.index] = c
    for f in bm.faces:
        for l in f.loops:
            c = vcol[l.vert.index]
            l[col] = (c.x, c.y, c.z, 1.0)
    me = D.meshes.new('head'); bm.to_mesh(me); bm.free()
    ob = link(D.objects.new('head', me))
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(M['skin_head'])
    rot = Euler((pitch, 0, yaw), 'XYZ').to_matrix().to_4x4()
    ob.matrix_world = Matrix.Translation(center) @ rot @ Matrix.Scale(HS, 4)
    mw = ob.matrix_world
    # точка на лице (в координатах головы) лучом спереди
    bvh = BVHTree.FromBMesh(_bm_of(me))

    def on_face(x, z, off=0.0):
        hit = bvh.ray_cast(Vector((x, -0.5, z)), Vector((0, 1, 0)))
        if hit[0] is None:
            return None
        return hit[0] - Vector((0, off, 0))

    for s in (-1, 1):
        hp = on_face(s * EX, EZ)
        cl = hp + Vector((0, 0.0064, 0))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=ER, location=(0, 0, 0), segments=40, ring_count=24)
        eye = bpy.context.object; eye.name = 'eye'; eye.data.materials.append(M['sclera'])
        for p in eye.data.polygons:
            p.use_smooth = True
        eye.matrix_world = mw @ Matrix.Translation(cl) @ Euler((math.radians(-4), 0, math.radians(-5)), 'XYZ').to_matrix().to_4x4()
        # веки: верхнее тяжёлое (закрывает треть радужки), нижнее чуть подтянуто
        for top in (True, False):
            R = ER + 0.0013
            cut = 0.0054 if top else -0.0072
            tilt = math.radians(7 if top else -5)
            bm2 = bmesh.new()
            bmesh.ops.create_uvsphere(bm2, u_segments=48, v_segments=32, radius=R)
            for v in list(bm2.verts):
                keep = (v.co.z > cut) if top else (v.co.z < cut)
                if not keep or v.co.y > 0.003:
                    bm2.verts.remove(v)
            me2 = D.meshes.new('lid'); bm2.to_mesh(me2); bm2.free()
            lid = link(D.objects.new('lid', me2))
            lm = mw @ Matrix.Translation(cl) @ Euler((tilt, 0, 0), 'XYZ').to_matrix().to_4x4()
            lid.matrix_world = lm
            lid.data.materials.append(M['skin'])
            for p in me2.polygons:
                p.use_smooth = True
            mod(lid, 'SOLIDIFY', thickness=0.0024, offset=1)
            mod(lid, 'SUBSURF', levels=1, render_levels=2)
            if top:
                # линия ресниц по краю верхнего века
                rho = math.sqrt(max(1e-9, (R + 0.0012) ** 2 - cut ** 2))
                pts = []
                for i in range(13):
                    a = math.radians(-72 + 144 * i / 12)
                    pts.append(lm @ Vector((rho * math.sin(a), -rho * math.cos(a), cut - 0.0003)))
                rad = [0.00062 * HS * (0.55 + 0.45 * math.sin(math.pi * i / 12)) for i in range(13)]
                tube('lash', pts, rad, M['lash'], 8)
        # бровь — сетка по коже над надбровной дугой (5 рядов поперёк, чтобы не проваливалась в кожу);
        # внутренний край ниже (хмурится), к виску тоньше
        rows = 5
        grid = []
        for i in range(11):
            t = i / 10
            xx = s * (0.009 + 0.046 * t)
            zc = 0.0335 + 0.0058 * math.sin(math.pi * min(1.0, t * 1.1) * 0.9) - 0.0026 * t
            hw = 0.0058 * (1 - t) ** 0.6 + 0.0022 * t + 0.0010 * math.sin(math.pi * t)
            col_ = []
            for j in range(rows):
                q = -0.9 + 1.9 * j / (rows - 1)
                pp = on_face(xx, zc + hw * q, 0.0016)
                col_.append(None if pp is None else mw @ pp)
            if None not in col_:
                grid.append(col_)
        if len(grid) >= 3:
            vs, fs = [], []
            for c_ in grid:
                vs += [tuple(v) for v in c_]
            for i in range(len(grid) - 1):
                for j in range(rows - 1):
                    a = i * rows + j
                    fs.append((a, a + 1, a + rows + 1, a + rows))
            br = mesh_obj('brow', vs, fs, M['brow'])
            mod(br, 'SOLIDIFY', thickness=0.0012, offset=0)
            mod(br, 'SUBSURF', levels=2, render_levels=2)
        # ухо
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0), segments=24, ring_count=16)
        ear = bpy.context.object; ear.name = 'ear'
        ear.scale = (0.0085 * HS, 0.020 * HS, 0.032 * HS)
        ear.location = mw @ Vector((s * (AX * 1.02 + 0.004), 0.004, -0.002))
        ear.rotation_euler = (0, s * math.radians(14), yaw)
        ear.data.materials.append(M['skin'])
        for p in ear.data.polygons:
            p.use_smooth = True
    hair(M, mw)
    return ob


def hair(M, mw):
    """Седые волосы зачёсом назад: объём над лбом, коротко на висках, кромка мягкая (атрибут he)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=128, v_segments=96, radius=1.0)
    HE = {}
    for v in list(bm.verts):
        x, y, z = v.co
        P, _ = head_shape((x, y, z))
        X, Y, Z = P
        hl = HL - 0.016 * (abs(X) / 0.04) ** 2  # залысины у висков
        keep = (Z > hl if Y < -0.02 else True) and (Z > -0.030 + 0.05 * max(0.0, -Y) / 0.1) and not (abs(X) > 0.068 and Z < 0.012 and Y < 0.025)
        if not keep:
            bm.verts.remove(v)
            continue
        nrm = Vector((X / AX ** 2, Y / AY ** 2, Z / AZ ** 2)).normalized()
        edge = smooth01(hl - 0.002, hl + 0.032, Z) if Y < -0.02 else 1.0
        alpha = smooth01(hl, hl + 0.008, Z) if Y < -0.02 else 1.0
        th = 0.004 + 0.016 * smooth01(-0.01, 0.10, Z)
        th += 0.013 * math.exp(-((Z - (hl + 0.022)) / 0.022) ** 2) * smooth01(0.03, -0.06, Y) * math.exp(-(X / 0.05) ** 2)  # зачёс надо лбом
        th *= 1 - 0.35 * smooth01(0.060, 0.090, abs(X)) * smooth01(0.05, 0.0, Z)                                  # виски короче
        th *= 0.03 + 0.97 * edge * edge
        v.co = Vector((X, Y, Z)) + nrm * th
        HE[v.index] = (alpha * (smooth01(hl - 0.03, hl + 0.005, Z) if Y >= -0.02 else 1.0)) if Z < hl + 0.03 else 1.0
    he = bm.loops.layers.color.new('he')
    for f in bm.faces:
        for l in f.loops:
            e = HE.get(l.vert.index, 1.0)
            l[he] = (e, e, e, 1.0)
    me3 = D.meshes.new('hair'); bm.to_mesh(me3); bm.free()
    h = link(D.objects.new('hair', me3)); h.matrix_world = mw.copy()
    me3.materials.append(M['hair'])
    for p in me3.polygons:
        p.use_smooth = True
    mod(h, 'SOLIDIFY', thickness=0.003, offset=-1)
    mod(h, 'SUBSURF', levels=1, render_levels=1)
    return h


def collar(M, neck_c):
    c = Vector(neck_c)
    n = 56
    vs, fs = [], []
    for k in range(n):
        th = 2 * math.pi * k / n
        fr = max(0.0, -math.sin(th))  # перед — к камере (-y)
        r = 0.103 + 0.004 * fr
        x, y = r * math.cos(th), r * math.sin(th)
        vs.append((c.x + x, c.y + y, c.z - 0.022 - 0.020 * fr))
        vs.append((c.x + x, c.y + y, c.z + 0.034 - 0.026 * fr))
    for k in range(n):
        k2 = (k + 1) % n
        fs.append((2 * k, 2 * k2, 2 * k2 + 1, 2 * k + 1))
    t = mesh_obj('collar', vs, fs, M['shirt'])
    mod(t, 'SOLIDIFY', thickness=0.004)
    mod(t, 'SUBSURF', levels=1, render_levels=2)
    for s in (-1, 1):
        pts = [c + Vector((s * 0.012, -0.106, 0.006)), c + Vector((s * 0.068, -0.086, 0.012)),
               c + Vector((s * 0.040, -0.100, -0.050)), c + Vector((s * 0.010, -0.106, -0.034))]
        o = mesh_obj('collar_pt', [tuple(p) for p in pts], [(0, 1, 2, 3)], M['shirt'])
        mod(o, 'SOLIDIFY', thickness=0.002)
        mod(o, 'SUBSURF', levels=1, render_levels=2)


def build(TOP, CHY):
    M = materials()
    torso(M)
    front_parts(M)
    neck_c = Vector((0, 0.852, 1.372))
    tube('neck', [Vector((0, 0.862, 1.30)), Vector((0, 0.838, 1.445))], [0.099, 0.094], M['skin'], 40)
    collar(M, neck_c)
    # руки: плечо → локоть у края стола → запястье на столе
    for sx in (-1, 1):
        sh = (sx * 0.228, 0.84, 1.232)
        el = (sx * 0.330, 0.66, TOP + 0.076)
        wr = (sx * 0.208, 0.31, TOP + 0.052)
        d = arm(M, sx, sh, el, wr)
        hw = Vector(wr) + d * 0.035
        hand2('hand', (hw.x, hw.y, TOP + 0.03), (d.x - sx * 0.15, d.y, 0), -sx, M['skin'], TOP, s=1.10)
        if sx > 0:
            watch(M, wr, d)
    HC = Vector((0, 0.802, 1.502))
    head(M, HC, yaw=math.radians(-10), pitch=math.radians(-4))
    return tuple(HC)
