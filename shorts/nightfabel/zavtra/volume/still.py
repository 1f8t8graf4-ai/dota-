"""Пробный кадр улицы. Запуск:
blender -b --python still.py -- <выход.png> [масштаб=0.5] [сэмплы=24] [кадр=street]
"""

import sys, os, time, random, math
from math import radians
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import vol, moscow
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/street.png"
SC = float(argv[1]) if len(argv) > 1 else 0.5
SMP = int(argv[2]) if len(argv) > 2 else 24
SHOT = argv[3] if len(argv) > 3 else "street"

t0 = time.time()
sc = vol.reset()
rng = random.Random(2012)
M = moscow.Mats()
city = vol.coll("Город")
street = vol.coll("Улица", city)
blds = vol.coll("Дома", city)
lights = vol.coll("Фонари", city)
life = vol.coll("Жизнь")
hero = vol.coll("Машина Макса")
cams = vol.coll("Камеры")

moscow.street(street, M)
moscow.crossing(street, M, y=150.0)
n_lamps = moscow.lamps(lights, M)
blocks = moscow.buildings(blds, M, rng)
moscow.far_city(blds, M, rng)
moscow.signs(blds, M, blocks, rng)
moscow.billboard(city, M, (-(moscow.RW + 4.5), 96.0, 0.15), radians(13))

protos = [moscow.car_proxy("Седан", M, "sedan"), moscow.car_proxy("Хэтч", M, "hatch"),
          moscow.car_proxy("Внедорожник", M, "suv"), moscow.car_proxy("Седан 2", M, "sedan")]
taxi = moscow.car_proxy("Такси", M, "taxi")
cars = moscow.traffic(life, M, rng, protos + [taxi])
tb = moscow.trolleybus(M)
vol.group_instance(tb, "Троллейбус 1", life, (8.5, 120.0, 0), (0, 0, radians(90)))
vol.group_instance(tb, "Троллейбус 2", life, (-8.5, 260.0, 0), (0, 0, radians(-90)))
people = [moscow.person_proxy("Прохожий A", M), moscow.person_proxy("Прохожий B", M),
          moscow.person_proxy("Прохожий C", M, umbrella=False)]
moscow.walkers(life, M, rng, people)
moscow.parked(life, M, rng, protos, [16.0, 27.0, 62.0, 74.0, 101.0])

root = moscow.hero_car(hero, (moscow.RW - 1.8, 2.0, 0.0), radians(90))

moscow.rain(life, M, (6.0, 16.0, 8.0))

vol.night_sky(sc)
vol.render_setup(sc, int(720 * SC), int(1280 * SC), SMP)
vol.compositor(sc, fog=(0.07, 0.055, 0.075), fog_amt=0.5)

if SHOT == "street":
    cam = vol.camera("Улица", cams, (9.4, -11.0, 1.65), (5.0, 110.0, 12.5), lens=24, dof=14.0, fstop=4.0)
elif SHOT == "high":
    cam = vol.camera("Сверху", cams, (-6.0, -40.0, 34.0), (2.0, 160.0, 6.0), lens=26)
else:
    cam = vol.camera("Машина", cams, (9.0, -4.5, 1.1), (13.2, 2.5, 0.9), lens=32, dof=6.5, fstop=2.8)
sc.camera = cam
sc.frame_set(1)
print("BUILD", round(time.time() - t0, 1), "s, lamps", n_lamps, "cars", len(cars), "objects", len(bpy.data.objects))
sc.render.filepath = OUT
t1 = time.time()
bpy.ops.render.render(write_still=True)
print("RENDER", round(time.time() - t1, 1), "s")
if os.environ.get("SAVE_BLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVE_BLEND"])
