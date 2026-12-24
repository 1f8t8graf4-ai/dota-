"""Open the exported model with native Blender materials and animation."""

import bpy, sys, math, pathlib
from mathutils import Matrix, Vector, Euler
import numpy as np
from math import sin, exp

root, dest = map(pathlib.Path, sys.argv[-2:])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = 48
sc.cycles.use_denoising = False
sc.render.resolution_x = 720
sc.render.resolution_y = 1280
sc.render.fps = 30
sc.frame_end = 78
sc.world = bpy.data.worlds.new("Blue hour")
sc.world.color = (0.045, 0.074, 0.134)
sc.view_settings.look = "AgX - Medium High Contrast"
swatch = bpy.data.images.load(str(root / "atlas.png"))
swatch.pack()
mats = {}


def material(rgb, k, tex):
    key = (tuple(rgb), k, tex)
    if key in mats:
        return mats[key]
    names = {
        1: "Leather",
        2: "Webbing",
        3: "Hardware",
        4: "Paper",
        5: "Glass",
        19: "Light",
    }
    name = names.get(k, "Trim")
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tree = m.node_tree
    link = tree.links.new
    nodes = tree.nodes
    p = nodes.get("Principled BSDF")
    rgba = (*[float(x) ** 2.12 for x in rgb], 1)
    p.inputs["Base Color"].default_value = rgba
    m.diffuse_color = rgba
    p.inputs["Roughness"].default_value = {
        1: 0.59,
        2: 0.78,
        3: 0.23,
        4: 0.83,
        5: 0.18,
    }.get(k, 0.52)
    if k == 3:
        p.inputs["Metallic"].default_value = 0.79
    if k == 19:
        p.inputs["Emission Color"].default_value = rgba
        p.inputs["Emission Strength"].default_value = 0.8
    if k in [1, 2]:
        bump = nodes.new("ShaderNodeBump")
        bump.location = (-245, -145)
        noise = nodes.new("ShaderNodeTexNoise")
        noise.location = (-560, -168)
        texcoord = nodes.new("ShaderNodeTexCoord")
        texcoord.location = (-850, -160)
        link(texcoord.outputs["Object"], noise.inputs["Vector"])
        noise.inputs["Scale"].default_value = 510 if k == 2 else 240
        noise.inputs["Detail"].default_value = 2.0
        link(noise.outputs["Fac"], bump.inputs["Height"])
        bump.inputs["Strength"].default_value = 0.37
        bump.inputs["Distance"].default_value = 0.00047
        link(bump.outputs[0], p.inputs["Normal"])
    if tex:
        im = nodes.new("ShaderNodeTexImage")
        im.location = (-350, 290)
        im.image = swatch
        link(im.outputs[0], p.inputs["Base Color"])
        if k == 19:
            link(im.outputs[0], p.inputs["Emission Color"])
    mats[key] = m
    return m


objs = {}
for name in ["Bench", "Bag", "Handle", "RearHandle", "Phone"]:
    data = np.load(root / (name + ".npz"))
    v = data["v"]
    idx = data["i"].reshape(-1, 3)
    x = v[:, [0, 2, 1]] * [1, -1, 1]
    n = v[:, [3, 5, 4]] * [1, -1, 1]
    a, b, c = x[idx[:, 0]], x[idx[:, 1]], x[idx[:, 2]]
    face = np.cross(b - a, c - a)
    valid = np.linalg.norm(face, axis=1) > 1.0e-13
    flip = np.sum(face * n[idx].mean(axis=1), axis=1) < 0
    idx[flip] = idx[flip, ::-1]
    idx = idx[valid]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(x.tolist(), [], idx.tolist())
    mesh.update()
    ob = bpy.data.objects.new(name, mesh)
    sc.collection.objects.link(ob)
    objs[name] = ob
    colors = v[idx[:, 0], 6:10]
    tex = v[idx[:, 0], 10] > 0
    kinds, ids = np.unique(np.c_[colors, tex], axis=0, return_inverse=True)
    for q in kinds:
        mesh.materials.append(material(q[:3], int(q[3]), bool(q[4])))
    mesh.polygons.foreach_set("material_index", ids.reshape(-1).astype("i"))
    mesh.polygons.foreach_set("use_smooth", np.ones(len(idx), bool))
    mesh.normals_split_custom_set_from_vertices(n.tolist())
    uv = mesh.uv_layers.new()
    uvv = v[idx.ravel(), 10:12].copy()
    uvv[:, 1] = 1 - uvv[:, 1]
    uv.data.foreach_set("uv", uvv.ravel())
objs["Phone"].hide_render = True
objs["Phone"].hide_set(True)
objs["Phone"].location = (0.422, -0.136, 0.054)
objs["Phone"].rotation_euler.z = 0.24
for k, z in [("Handle", 0.115), ("RearHandle", -0.115)]:
    ob = objs[k]
    ob.parent = objs["Bag"]
    ob.data.transform(Matrix.Translation((0, z, -0.26)))
    ob.location = (0, -z, 0.26)


def point(ob, t):
    ob.rotation_euler = (Vector(t) - ob.location).to_track_quat("-Z", "Y").to_euler()


def lamp(name, p, s, c, w):
    d = bpy.data.lights.new(name, "AREA")
    d.shape = "DISK"
    d.size = s
    d.energy = w
    d.color = c
    q = bpy.data.objects.new(name, d)
    sc.collection.objects.link(q)
    q.location = p
    point(q, (0, 0, 0.17))
    return q


key = lamp("Passing light", (-0.75, -0.568, 0.945), 0.419, (1, 0.61, 0.36), 27)
lamp("Street", (0.55, 0.21, 0.902), 0.36, (0.38, 0.67, 1), 16)
lamp("Bounce", (0.15, -0.98, 0.49), 1.0, (0.61, 0.74, 1), 6)
cam = bpy.data.cameras.new("Rear bench")
sc.camera = bpy.data.objects.new("Rear bench", cam)
sc.collection.objects.link(sc.camera)
cam.sensor_fit = "VERTICAL"
cam.lens = cam.sensor_height / (2 * math.tan(math.pi / 6))
cam.clip_start = 0.015


def damp(t, f=13):
    return sin(t * f) * exp(-t * 4) if t > 0 else 0


def s(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


for frame in range(1, 79):
    t = (frame - 1) / 30.0
    u = s(t / 2.55)
    pulse = damp(t - 0.31, 12)
    ob = objs["Bag"]
    ob.location = (-0.021 + 0.011 * pulse, -0.046 - 0.022 * s((t - 0.21) / 0.32), 0.05)
    ob.rotation_euler = (0, 0.026, -0.112 + 0.04 * pulse)
    objs["Handle"].rotation_euler.x = -0.083 - 0.19 * damp(t - 0.38)
    objs["RearHandle"].rotation_euler.x = -0.11 * pulse
    key.location.x = -0.75 + t * 0.611
    point(key, (0, 0, 0.18))
    sc.camera.location = (0.225 - 0.381 * u, -0.898 - 0.914 * u, 0.816 - 0.272 * u)
    point(sc.camera, (0, -0.003, 0.209 + 0.043 * u))
    for o in [sc.camera, ob, objs["Handle"], objs["RearHandle"], key]:
        o.keyframe_insert("location", frame=frame)
        o.keyframe_insert("rotation_euler", frame=frame)
sc.frame_set(31)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.shading.color_type = "MATERIAL"
bpy.ops.wm.save_as_mainfile(filepath=str(dest.absolute()), compress=True)
