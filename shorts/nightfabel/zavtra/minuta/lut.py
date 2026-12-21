"""Таблица AgX из самого Blender: кадр из слоёв тонируется так же, как обычный рендер.
blender -b --python lut.py -- <файл.npy>"""
import bpy, sys, os, tempfile
import numpy as np

N = 48
out = sys.argv[sys.argv.index("--") + 1]
t = np.linspace(0, 1, N)
x = 2.0 ** (t * 17 - 12)
b, g, r = np.meshgrid(x, x, x, indexing="ij")
a = np.stack([r, g, b, np.ones_like(r)], -1).reshape(N, N * N, 4).astype("f")
s = bpy.context.scene
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
im = bpy.data.images.new("lattice", N * N, N, float_buffer=True, alpha=False)
im.colorspace_settings.name = "Linear Rec.709"
im.pixels.foreach_set(a.ravel())
im.update()
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGB"
s.render.image_settings.color_depth = "16"
p = os.path.join(tempfile.mkdtemp(), "l.png")
im.save_render(p, scene=s)
q = bpy.data.images.load(p)
q.colorspace_settings.name = "Non-Color"
v = np.empty(N * N * N * 4, "f")
q.pixels.foreach_get(v)
np.save(out, v.reshape(N, N, N, 4)[..., :3])
print("lut", v.min(), v.max())
