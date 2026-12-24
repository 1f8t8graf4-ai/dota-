import os, sys

sys.path.insert(0, os.getcwd())
import bpy, mathutils
from world import *

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = 4
sc.cycles.max_bounces = 0
sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = False
sc.cycles.use_animated_seed = False
sc.render.film_transparent = True
sc.render.resolution_x = W
sc.render.resolution_y = H
sc.render.resolution_percentage = 100
sc.render.fps = fps
sc.render.use_persistent_data = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.image_settings.compression = 11
sc.view_settings.view_transform = "Standard"
sc.world = bpy.data.worlds.new("Sky")
sc.world.color = (0, 0, 0)


def new(name, data):
    o = bpy.data.objects.new(name, data)
    sc.collection.objects.link(o)
    return o


cam = sc.camera = new("Flight", bpy.data.cameras.new("40mm"))
cam.data.sensor_fit = "HORIZONTAL"
cam.data.sensor_width = 36
cam.data.clip_start = 0.05
sun = new("Last light", bpy.data.lights.new("Sun", "SUN"))
sun.rotation_euler = (
    mathutils.Vector((0.68, 0.74, -1)).to_track_quat("-Z", "Y").to_euler()
)
sun.data.energy = 3.38
sun.data.color = (1, 0.805, 0.6)
sun.data.angle = 0.018
mat = bpy.data.materials.new("Gouache")
mat.use_nodes = True
nodes = mat.node_tree.nodes
L = mat.node_tree.links.new
nodes.clear()


def node(s, x, y):
    n = nodes.new("ShaderNode" + s)
    n.location = (x, y)
    return n


vc = node("VertexColor", -600, 0)
vc.layer_name = "Pigment"
m = node("MixRGB", -360, -170)
m.blend_type = "MULTIPLY"
m.inputs[0].default_value = 1
m.inputs[2].default_value = (0.315, 0.438, 0.625, 1)
L(vc.outputs[0], m.inputs[1])
d = node("BsdfDiffuse", -70, 150)
L(vc.outputs[0], d.inputs[0])
em = node("Emission", -70, -90)
L(m.outputs[0], em.inputs[0])
add = node("AddShader", 200, 70)
L(d.outputs[0], add.inputs[0])
L(em.outputs[0], add.inputs[1])
L(add.outputs[0], node("OutputMaterial", 440, 70).inputs[0])
os.makedirs(root + "/plates", exist_ok=True)
objs = []
for i, (info, v, f, cs) in enumerate(build()):
    mesh = bpy.data.meshes.new("Lot")
    mesh.from_pydata(v, [], f)
    o = new(info[-1] + str(i), mesh)
    col = mesh.color_attributes.new(name="Pigment", type="BYTE_COLOR", domain="CORNER")
    rgba = np.repeat(
        np.column_stack([np.array(cs) / 255, np.ones(len(cs))]),
        list(map(len, f)),
        axis=0,
    ).astype("f")
    col.data.foreach_set("color_srgb", rgba.ravel())
    mesh.materials.append(mat)
    objs.append((info, o))


def setup(i, keys=False):
    sc.frame_set(i)
    t = i / fps
    eye, R, lens = camera(t)
    cam.location = eye
    cam.rotation_euler = mathutils.Matrix((R * [[1], [1], [-1]]).T).to_euler()
    cam.data.lens = 36 * lens
    if keys:
        for obj, p in [(cam, "location"), (cam, "rotation_euler"), (cam.data, "lens")]:
            obj.keyframe_insert(p, frame=i)
    for info, o in objs:
        x, y, z, phi, s, p = trans(info, t)
        o.location = (x, y, z)
        o.rotation_euler[2] = phi
        o.scale = (s, s, p)
        o.hide_render = p < 0.001
        if keys and (i == 0 or info[4] - 0.1 < t < info[4] + info[5] + 0.15):
            for name in ["location", "scale", "hide_render"]:
                o.keyframe_insert(name, frame=i)


if os.getenv("BLEND"):
    sc.frame_start = 0
    sc.frame_end = frames - 1
    for i in range(frames):
        setup(i, True)
    sc.frame_set(127)
    bpy.ops.wm.save_as_mainfile(filepath=root + "/Podpis.blend", compress=True)
else:
    for i in map(int, sys.argv[sys.argv.index("--") + 1 :]):
        setup(i)
        sc.render.filepath = root + "/plates/%03d.png" % i
        bpy.ops.render.render(write_still=True)
