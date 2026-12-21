"""Run in Blender. Rebuild the VOODOO leather pattern, with new stacks, lighting & inertia."""
from pathlib import Path
import math,sys,os
root=Path(__file__).resolve().parents[1]
src=(root/'voodoo/luggage.py').read_text('utf-8')
src=src[:src.index("if not (out/")]+src[src.index("rng = Random"):]
src=src.replace('laureate.png','period.jpg').replace('Laureate print','2006A obverse')
src=src.replace('ad5733','68382c').replace('532718','301e20').replace('78391e','603628').replace('ffce7b','e9dfc2').replace('af4929','b57736')
src=src.replace('.016*sin(3*t+.9)+.009*cos(7*t)+.004*sin(13*t)', '.013*sin(2*t+.9)+.005*cos(5*t)-.021*max(0,-b)**5*(1-a*a)')
src=src.replace('.004*sin(18*h+5*t+2*sin(4*t))','.006*sin(16*h+5*t+2*sin(4*t))')
src=src[:src.index('box(black,(-.241')]+(root/'parallax/belt.py').read_text('utf-8-sig')+src[src.index('# Webbing'):]
src=src.replace('.014*puff','.008*puff')
exec(src[:src.index('def bundle(')])
# 30 straps x 100 bills. Stock sits above a soft liner; two stacks follow the crest.
sys.path.insert(0,str(root/'parallax'))
from stock import pile
stack=pile(globals())
box(lining,(0,0,.082),(.421,.192,.106),.023)
for row in range(3):
    for col in range(3):
        for k in range(3):
            stack(((col-1)*.155+U(-.002,.002),(row-1)*.069+U(-.002,.002),.142+.0128*k+.007*row),
                  (.094,U(-.017,.017),U(-.039,.039)))
for j,(x,y,z,a) in enumerate([(-.109,-.031,.190,-.29),(.083,-.031,.192,.14),(-.017,.033,.2025,-.18)]):
    stack((x,y,z),(.14,.014,a))
exec(src[src.index("group=None\n# Backrest"):src.index('bpy.ops.render.render(')])
p=bpy.context.preferences.addons['cycles'].preferences
if any(g.type=='OPTIX' for g in p.get_devices_for_type('OPTIX')):
    p.compute_device_type='OPTIX'
    for g in p.devices:g.use=g.type=='OPTIX'
    s.cycles.device='GPU'
s.render.use_persistent_data=True
s.cycles.denoising_use_gpu=True
s.cycles.samples=int(os.getenv("BS","12"))
s.render.resolution_percentage=int(os.getenv('BP','84'))
s.cycles.use_adaptive_sampling=False
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.view_settings.exposure=-.6
for name,power,hue in [('Moon',7,(.24,.5,1)),('Dash glow',1.45,(1,.55,.24)),('Streetlamp',2.2,(1,.6,.35)),('Bounce',1.15,(.46,.63,1)),('Passing blue',2.4,(.25,.48,1))]:
    lt=s.objects[name];lt.data.energy=power;lt.data.color=hue
# Bottom shell embeds in a depressed cushion; elastic response increases toward handles.
for o in list(bag.children):
    if o.type!='MESH':continue
    base=o.shape_key_add(name='Rest')
    flex=o.shape_key_add(name='Brake')
    for v in flex.data:
        x,y,z=v.co
        w=max(0,z/.34)
        v.co.x+=.028*w*w
        v.co.y+=.007*w*sin(14*x)
        v.co.z-=w*(.013+.011*cos(9*x+6*y))
for o in list(s.objects):
    if o.type=='MESH' and o.parent==None and o.data.materials[0]==seat:
        for v in o.data.vertices:
            x,y,z=v.co
            if abs(z-.001)<.00001 and abs(x)>.4:v.co.z+=.003
# A separate cushion surface with a continuous depressed centre.
group=None
def pad(u,v):
    x=.72*(u-.5);y=.745*v-.60
    f=1/(1+math.exp((abs(x+.021)-.245)/.012))/(1+math.exp((abs(y)-.122)/.011))
    feather=min(1.,min(u,1-u,v,1-v)*25)
    return (x,y,.0009+feather*(.0124-.011*f+.0006*sin(87*x)*f))
vs=[pad(i/120,j/90) for j in range(91) for i in range(121)]
fs=[(k,k+1,k+122,k+121) for j in range(90) for i in range(120) for k in [j*121+i]]
me=bpy.data.meshes.new('Seats');me.from_pydata(vs,[],fs);me.materials.append(seat)
obj('Load depression',me)
for m in me.polygons:m.use_smooth=True
from upholstery import install
install(globals())
camera.data.dof.aperture_fstop=8.5
# Cold light through the side window sweeps over the welt and quilt.
moving=obj('Street / window',bpy.data.lights.new('Window slit','SPOT'))
moving.data.color=(.28,.6,1)
moving.data.energy=31
moving.data.spot_size=.54
moving.data.spot_blend=.86
moving.data.shadow_soft_size=.046
frames=list(map(int,sys.argv[sys.argv.index('--')+2:])) or [*range(54,80),*range(106,143)]
for i in frames:
    close=i<80
    t=(i-54)/25 if close else (i-106)/36
    u=0 if close else min(1,t*3.2)
    hit=u*u*(3-2*u)
    kick=0 if close else sin(t*11.7)*math.exp(-3.3*t)
    bag.location=(-.041*hit-.009*kick,.008*hit,-.001)
    bag.rotation_euler.z=.063*hit+.028*kick
    cash.location=(.017*kick,0,.007*abs(kick))
    cash.rotation_euler.y=.046*kick
    for o in bag.children:
        if o.type=='MESH':o.data.shape_keys.key_blocks['Brake'].value=max(0,.35*hit+kick)
    if close:
        pos=(-.082+t*.14,-.27-t*.085,.455+t*.104)
        target=(-.029+.052*t,.018-.031*t,.200)
        camera.data.lens=57
    else:
        pos=(.25-.218*t,-.844-.045*t,.84+.093*t)
        target=(-.032*hit,-.014,.178)
        camera.data.lens=38
    camera.data.dof.focus_distance=(Vector(pos)-Vector(target)).length
    aim(camera,pos,target)
    aim(moving,(.62,-.51,.64),(-.49+.96*t,.11,.4-.25*t))
    lt=s.objects['Passing blue']
    lt.location.x=.51-.8*t;lt.data.energy=2.1+2.7*sin(pi*t)
    s.objects['Streetlamp'].data.energy=0.35+1.34*sin(t*pi)
    s.render.filepath=str(out/f'case{i}.png')
    bpy.ops.render.render(write_still=True)
