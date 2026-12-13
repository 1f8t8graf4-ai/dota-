"""Общие помощники для сцен «Духless» в Blender (bpy 4.5, Cycles на процессоре).
Всё строится кодом: формы — со сглаживанием и фасками, материалы — процедурные."""
import bpy, bmesh, math
from mathutils import Vector, Matrix

D = bpy.data


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def link(ob, coll=None):
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob


def mesh_obj(name, verts, faces, mat=None, smooth=True):
    me = D.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    ob = link(D.objects.new(name, me))
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return ob


def activate(ob):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def smooth_angle(ob, deg=35):
    activate(ob)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(deg))


def mod(ob, kind, **kw):
    m = ob.modifiers.new(kind.lower(), kind)
    for k, v in kw.items():
        setattr(m, k, v)
    return m


def box(name, size, loc, mat=None, bevel=0.006, segs=3, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.object
    ob.name = name
    ob.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod(ob, 'BEVEL', width=bevel, segments=segs, limit_method='ANGLE')
    smooth_angle(ob)
    if mat:
        ob.data.materials.append(mat)
    return ob


def lathe(name, prof, steps=64, mat=None, loc=(0, 0, 0)):
    """Тело вращения: prof — [(r, z), ...] снизу вверх."""
    vs, fs = [], []
    n = len(prof)
    for i in range(steps):
        a = 2 * math.pi * i / steps
        c, s = math.cos(a), math.sin(a)
        for r, z in prof:
            vs.append((r * c, r * s, z))
    for i in range(steps):
        j = (i + 1) % steps
        for k in range(n - 1):
            fs.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    ob = mesh_obj(name, vs, fs, mat)
    ob.location = loc
    activate(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.remove_doubles(threshold=1e-5)
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    return ob


def tube(name, pts, r, mat=None, sides=16, caps=True):
    """Трубка по точкам (одинаковый радиус или список радиусов)."""
    rs = r if isinstance(r, (list, tuple)) else [r] * len(pts)
    P = [Vector(p) for p in pts]
    vs, fs = [], []
    prev_n = None
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        n0 = prev_n or (Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0)))
        n = (n0 - t * n0.dot(t)).normalized()
        b = t.cross(n)
        prev_n = n
        for k in range(sides):
            a = 2 * math.pi * k / sides
            vs.append(p + (n * math.cos(a) + b * math.sin(a)) * rs[i])
    m = len(P)
    for i in range(m - 1):
        for k in range(sides):
            k2 = (k + 1) % sides
            fs.append((i * sides + k, i * sides + k2, (i + 1) * sides + k2, (i + 1) * sides + k))
    if caps:
        c0 = len(vs); vs.append(P[0])
        c1 = len(vs); vs.append(P[-1])
        for k in range(sides):
            k2 = (k + 1) % sides
            fs.append((c0, k2, k))
            fs.append((c1, (m - 1) * sides + k, (m - 1) * sides + k2))
    return mesh_obj(name, vs, fs, mat)


# ---------- материалы ----------

def pbsdf(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, coat=0.0, coat_r=0.05, sss=0.0,
          sss_r=(1, 0.3, 0.2), sss_s=0.01, sheen=0.0, emit=None, emit_s=0.0, trans=0.0, ior=1.45, spec=0.5):
    m = D.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = coat_r
    b.inputs['Subsurface Weight'].default_value = sss
    b.inputs['Subsurface Radius'].default_value = sss_r
    b.inputs['Subsurface Scale'].default_value = sss_s
    b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['Transmission Weight'].default_value = trans
    b.inputs['IOR'].default_value = ior
    b.inputs['Specular IOR Level'].default_value = spec
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = emit_s
    return m


def nodes(m):
    nt = m.node_tree
    return nt, nt.nodes, nt.links, nt.nodes['Principled BSDF']


def tex_coord(nt, kind='Object', scale=(1, 1, 1)):
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs[kind], mp.inputs['Vector'])
    return mp.outputs['Vector']


def ramp(nt, inp, stops):
    r = nt.nodes.new('ShaderNodeValToRGB')
    cr = r.color_ramp
    cr.elements[0].position, cr.elements[0].color = stops[0][0], (*stops[0][1], 1)
    cr.elements[1].position, cr.elements[1].color = stops[-1][0], (*stops[-1][1], 1)
    for p, c in stops[1:-1]:
        e = cr.elements.new(p)
        e.color = (*c, 1)
    nt.links.new(inp, r.inputs['Fac'])
    return r.outputs['Color']


def bump(nt, height, strength, dist=0.002, normal=None):
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = strength
    bp.inputs['Distance'].default_value = dist
    nt.links.new(height, bp.inputs['Height'])
    if normal is not None:
        nt.links.new(normal, bp.inputs['Normal'])
    return bp.outputs['Normal']


def mat_wood(name='wood', dark=(0.075, 0.028, 0.016), light=(0.20, 0.085, 0.040), scale=(2.5, 40, 2.5)):
    """Красное дерево под лаком: волокна + лак (coat)."""
    m = pbsdf(name, rough=0.32, coat=0.75, coat_r=0.07)
    nt, N, L, b = nodes(m)
    v = tex_coord(nt, 'Object', scale)
    w = N.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'Y'
    w.inputs['Scale'].default_value = 1.6; w.inputs['Distortion'].default_value = 7.0
    w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = 1.8
    L.new(v, w.inputs['Vector'])
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9; no.inputs['Detail'].default_value = 6
    L.new(v, no.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'FLOAT'; mx.inputs['Factor'].default_value = 0.35
    L.new(w.outputs['Fac'], mx.inputs['A']); L.new(no.outputs['Fac'], mx.inputs['B'])
    col = ramp(nt, mx.outputs['Result'], [(0.15, dark), (0.55, tuple(0.5 * (a + c) for a, c in zip(dark, light))), (0.9, light)])
    L.new(col, b.inputs['Base Color'])
    L.new(bump(nt, w.outputs['Fac'], 0.04), b.inputs['Normal'])
    return m


def mat_leather(name, color, rough=(0.38, 0.62), crack=180, strength=0.18, coat=0.25):
    """Кожа: мелкая «шагрень» + потёртости по шероховатости."""
    m = pbsdf(name, color=color, rough=rough[0], coat=coat, coat_r=0.25, sheen=0.15)
    nt, N, L, b = nodes(m)
    v = tex_coord(nt, 'Object')
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = crack
    L.new(v, vo.inputs['Vector'])
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 6; no.inputs['Detail'].default_value = 5
    L.new(v, no.inputs['Vector'])
    r = ramp(nt, no.outputs['Fac'], [(0.35, (rough[0],) * 3), (0.7, (rough[1],) * 3)])
    L.new(r, b.inputs['Roughness'])
    c = ramp(nt, no.outputs['Fac'], [(0.3, tuple(x * 0.7 for x in color)), (0.75, tuple(min(1, x * 1.35) for x in color))])
    L.new(c, b.inputs['Base Color'])
    L.new(bump(nt, vo.outputs['Distance'], strength, 0.001), b.inputs['Normal'])
    return m


def mat_fabric(name, color, rough=0.8, sheen=0.5, scale=900, strength=0.06):
    m = pbsdf(name, color=color, rough=rough, sheen=sheen)
    nt, N, L, b = nodes(m)
    v = tex_coord(nt, 'Object')
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = scale; no.inputs['Detail'].default_value = 2
    L.new(v, no.inputs['Vector'])
    L.new(bump(nt, no.outputs['Fac'], strength, 0.0006), b.inputs['Normal'])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 14
    L.new(v, n2.inputs['Vector'])
    c = ramp(nt, n2.outputs['Fac'], [(0.35, tuple(x * 0.85 for x in color)), (0.7, tuple(min(1, x * 1.12) for x in color))])
    L.new(c, b.inputs['Base Color'])
    return m


def mat_image(name, path, rough=0.6):
    m = pbsdf(name, rough=rough)
    nt, N, L, b = nodes(m)
    t = N.new('ShaderNodeTexImage')
    t.image = D.images.load(path)
    t.interpolation = 'Cubic'
    L.new(t.outputs['Color'], b.inputs['Base Color'])
    return m


def look_at(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
