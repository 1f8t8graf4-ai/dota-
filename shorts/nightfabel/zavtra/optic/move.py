"""One continuous move around the same 3D desk. Run after office.py with DETAIL and SAVE."""

import bpy as b
from mathutils import Vector
from math import sin, pi
from pathlib import Path
import os

d = Path(os.environ["TEMP"]) / "nfStudy"
b.ops.wm.open_mainfile(filepath=str(d / "Desk.blend"))
sc = b.context.scene
c = sc.camera
work = b.data.objects["Desk"]
p = b.context.preferences.addons["cycles"].preferences
try:
    p.compute_device_type = "OPTIX"
except TypeError:
    p.compute_device_type = "NONE"
p.get_devices()
for dev in p.devices:
    dev.use = dev.type == "OPTIX"
sc.cycles.device = "GPU" if any(dev.use for dev in p.devices) else "CPU"
sc.render.use_persistent_data = True
sc.render.fps = 30
sc.frame_start = 1
sc.frame_end = 78
test = bool(os.getenv("PROOF"))
sc.render.resolution_x = 360 if test else 720
sc.render.resolution_y = 640 if test else 1280
sc.cycles.samples = 6 if test else 19
sc.cycles.max_bounces = 4
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.compression = 8
sc.render.filepath = str(d / ("try/" if test else "desk-move/")) + os.sep


def pose(t):
    u = t * t * (3 - 2 * t)
    u = 1 - (1 - u) ** 1.39
    a = 1 - u
    start = Vector((-0.385, -3.45, 1.54))
    initial = Vector((-0.594, 0.04, 1.385))
    pos = lambda v: work.matrix_world @ Vector(v)
    # A gentle horizontal arc, lifting above the lamp and passing over the pen nib.
    c.location = start.lerp(pos((0.110, -0.245, 1.445)), u) + Vector(
        (0.29 * sin(pi * u), 0, 0.32 * sin(pi * u))
    )
    look = initial.lerp(pos((0.068, -0.087, 0.777)), 1 - a**1.84)
    c.rotation_euler = (look - c.location).to_track_quat("-Z", "Y").to_euler()
    c.data.lens = 46 - 5 * sin(pi * u) - 1 * u
    c.data.dof.aperture_fstop = 4.5 + 5 * u
    c.data.dof.focus_object.location = initial.lerp(
        pos((0.069, -0.104, 0.777)), 1 - a**3
    )


for i in range(1, 79):
    sc.frame_set(i)
    pose((i - 1) / 77)
    for attr in ("location", "rotation_euler"):
        c.keyframe_insert(data_path=attr)
    c.data.keyframe_insert(data_path="lens")
    c.data.dof.keyframe_insert(data_path="aperture_fstop")
    c.data.dof.focus_object.keyframe_insert(data_path="location")
sc.frame_set(1)
if test:
    for i in [1, 22, 40, 52, 64, 78]:
        sc.frame_set(i)
        sc.render.filepath = str(d / f"try{i}.jpg")
        sc.render.image_settings.file_format = "JPEG"
        sc.render.image_settings.quality = 93
        b.ops.render.render(write_still=True)
else:
    b.ops.wm.save_as_mainfile(filepath=str(d / "Move.blend"), compress=True)
    b.ops.render.render(animation=True)
