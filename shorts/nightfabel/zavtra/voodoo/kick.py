"""Acceleration impulse for the new leather bag. Render ten physical poses."""
from pathlib import Path
src=Path(__file__).with_name('luggage.py').read_text(encoding="utf-8")
exec(src.split('bpy.ops.render.render(')[0])
from math import exp
s.render.threads=11
s.render.use_persistent_data=True
s.cycles.samples=4
camera.data.lens=64
aim(camera,(-.22,-.54,.622),(.014,-.023,.196))
camera.data.dof.focus_distance=(camera.location-Vector((.008,-.036,.19))).length
s.render.filepath=str(out/'money.png')
bpy.ops.render.render(write_still=True)
camera.data.lens=41
aim(camera,(.365,-.81,.948),(0,0,.172))
camera.data.dof.focus_distance=(camera.location-Vector((0,-.035,.21))).length
s.render.resolution_percentage=66
for i in range(11):
    t=i/10
    x=t*t*(3-2*t)
    bag.location.x=-.048*(x+.13*sin(3*pi*x))
    bag.location.y=.009*x
    bag.rotation_euler.z=.079*x
    cash.location.x=.016*sin(pi*1.6*x)*exp(-x)
    cash.location.z=.006*abs(sin(pi*2*x))*exp(-x)
    cash.rotation_euler.y=.036*sin(2*pi*x)
    bpy.data.objects['Passing blue'].location.x=.3-x*.4
    s.render.filepath=str(out/f'kick{i}.png')
    bpy.ops.render.render(write_still=True)
