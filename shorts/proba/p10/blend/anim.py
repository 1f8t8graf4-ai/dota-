"""Ролик-проба (Blender, Cycles на процессоре): камера подъезжает к шефу, шеф поднимает взгляд и моргает.
Сцену строит office.py (NO_RENDER=1), дальше кадры рендерятся в цикле, сцена не пересобирается.
Запуск:  ~/bpyenv/bin/python anim.py <папка кадров> [ширина высота пробы кадров fps]
         (в папке кадров или в TEX должен лежать doc.png — его делает tex_doc.py)
Склейка: ffmpeg -framerate 24 -i <папка>/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 out.mp4"""
import os, sys, math, time

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUTD = os.path.abspath(argv[0])
W = int(argv[1]) if len(argv) > 1 else 540
H = int(argv[2]) if len(argv) > 2 else 960
SPP = int(argv[3]) if len(argv) > 3 else 16
NF = int(argv[4]) if len(argv) > 4 else 72
FPS = int(argv[5]) if len(argv) > 5 else 24
os.makedirs(OUTD, exist_ok=True)
os.environ['NO_RENDER'] = '1'
os.environ.setdefault('TEX', OUTD)
sys.argv = ['office.py', os.path.join(OUTD, 'still.png'), str(W), str(H), str(SPP), 'wide']
G = {'__file__': os.path.join(HERE, 'office.py'), '__name__': '__main__'}
exec(compile(open(os.path.join(HERE, 'office.py'), encoding='utf-8').read(), 'office.py', 'exec'), G)

import bpy
from mathutils import Vector, Matrix, Euler

sc = bpy.context.scene
cam = sc.camera
HC = Vector(G['HEAD'])
look_at = G['look_at']
sc.render.use_persistent_data = True


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ---------- голова на шарнире у основания шеи ----------
PRE = ('head', 'eye', 'lid', 'lash', 'brow', 'ear', 'hair')
parts = [o for o in bpy.data.objects if o.name.split('.')[0] in PRE]
piv = bpy.data.objects.new('head_pivot', None)
sc.collection.objects.link(piv)
piv.location = (0.0, 0.835, 1.40)
bpy.context.view_layer.update()
for o in parts:
    mw = o.matrix_world.copy()
    o.parent = piv
    o.matrix_parent_inverse = piv.matrix_world.inverted()
    o.matrix_world = mw

# ---------- моргание: верхнее веко и ресницы крутятся вокруг центра глаза ----------
head_ob = bpy.data.objects['head']
hrot = head_ob.matrix_world.to_3x3().normalized()
eyes = [o for o in parts if o.name.split('.')[0] == 'eye']
blinks = []
bpy.context.view_layer.update()
for e in eyes:
    c = e.matrix_world.translation.copy()
    # верхнее веко — ближайшее «lid» выше центра глаза; ресницы — ближайшие «lash»
    def near(kind, above=None):
        best, bd = None, 1e9
        for o in parts:
            if o.name.split('.')[0] != kind:
                continue
            p = o.matrix_world.translation if kind == 'lid' else Vector(o.bound_box[0])
            if kind == 'lid':
                # центр сетки века: по вершинам
                vs = [o.matrix_world @ v.co for v in o.data.vertices]
                p = sum(vs, Vector()) / len(vs)
                up = (hrot @ Vector((0, 0, 1)))
                if (p - c).dot(up) <= 0:
                    continue
            else:
                vs = [v.co for v in o.data.vertices]
                p = sum(vs, Vector()) / len(vs)
            d = (p - c).length
            if d < bd:
                best, bd = o, d
        return best
    lid, lash = near('lid'), near('lash')
    hinge = bpy.data.objects.new('blink', None)
    sc.collection.objects.link(hinge)
    hinge.matrix_world = Matrix.Translation(c) @ hrot.to_4x4()
    hinge.parent = piv
    hinge.matrix_parent_inverse = piv.matrix_world.inverted()
    hinge.matrix_world = Matrix.Translation(c) @ hrot.to_4x4()
    bpy.context.view_layer.update()
    for o in (lid, lash):
        if o is None:
            continue
        mw = o.matrix_world.copy()
        o.parent = hinge
        o.matrix_parent_inverse = hinge.matrix_world.inverted()
        o.matrix_world = mw
    blinks.append(hinge)


def blink_angle(t):
    """Моргание на 1,7 с: закрыть за 0,08, держать 0,05, открыть за 0,13 (градусы)."""
    t0 = 1.70
    if t < t0 or t > t0 + 0.26:
        return 0.0
    u = t - t0
    if u < 0.08:
        k = ease(u / 0.08)
    elif u < 0.13:
        k = 1.0
    else:
        k = 1.0 - ease((u - 0.13) / 0.13)
    return 50.0 * k


# ---------- камера: общий план → по грудь ----------
A = (Vector((-0.34, -1.12, 1.22)), Vector((0.0, 0.62, 1.12)), 32.0)
B = (Vector((-0.24, -0.70, 1.34)), Vector((0.0, 0.70, 1.30)), 40.0)
cd = cam.data
cd.dof.aperture_fstop = 2.0

times = []
T0 = time.time()
for i in range(NF):
    t = i / FPS
    k = ease(t / ((NF - 1) / FPS))
    cam.location = A[0].lerp(B[0], k)
    look_at(cam, A[1].lerp(B[1], k))
    cd.lens = A[2] + (B[2] - A[2]) * k
    # шеф поднимает взгляд на тебя и чуть разворачивается
    h = ease((t - 0.6) / 1.6)
    piv.rotation_euler = Euler((math.radians(3.0 * h), 0.0, math.radians(-3.5 * h)), 'XYZ')
    for b in blinks:
        b.rotation_euler = Euler((math.radians(blink_angle(t)), 0, 0), 'XYZ')
    bpy.context.view_layer.update()
    cd.dof.focus_distance = (HC - Vector((0, 0.10, 0)) - cam.location).length
    sc.render.filepath = os.path.join(OUTD, 'f%04d.png' % i)
    t1 = time.time()
    bpy.ops.render.render(write_still=True)
    times.append(time.time() - t1)
    print('КАДР %d/%d: %.1f с' % (i + 1, NF, times[-1]), flush=True)
print('ГОТОВО: %d кадров %dx%d spp=%d, среднее %.1f с/кадр, всего %.1f мин' % (NF, W, H, SPP, sum(times) / len(times), (time.time() - T0) / 60), flush=True)
