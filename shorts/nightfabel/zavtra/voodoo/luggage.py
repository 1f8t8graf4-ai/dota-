"""Rear seat hero still. Blender 4.5 -b --python luggage.py -- OUTPUT_DIRECTORY"""
import os
import sys
import subprocess
from pathlib import Path
from math import sin, cos, pi, tau, copysign, atan2
from random import Random
import bpy
from mathutils import Vector, Euler

out = Path(sys.argv[sys.argv.index('--')+1])
out.mkdir(parents=True, exist_ok=True)
if not (out/'laureate.png').exists():
    env = dict(os.environ, PYTHONPATH=str(Path(os.environ['TEMP'])/'nfCutB/lib'))
    subprocess.run(['py','-3.12','-B',str(Path(__file__).with_name('notes.py')),str(out)],
                   check=True, env=env)

rng = Random(541)
U = rng.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = 'CYCLES'
s.render.threads_mode = 'FIXED'
s.render.threads = 6
s.cycles.device = 'CPU'
s.cycles.samples = int(os.getenv('BAG_SAMPLES',8))
s.cycles.use_denoising = True
s.cycles.max_bounces = 4
s.cycles.diffuse_bounces = 2
s.cycles.glossy_bounces = 2
s.cycles.sample_clamp_indirect = 3
s.render.resolution_x = 1080
s.render.resolution_y = 1920
s.render.resolution_percentage = int(os.getenv('BAG_SCALE',100))
s.view_settings.view_transform = 'AgX'
s.view_settings.look = 'AgX - Medium High Contrast'
s.world = bpy.data.worlds.new('Night')
s.world.color = (.042,.066,.15)

def rgb(h):
    return tuple((v/255)**2.2 for v in bytes.fromhex(h))+(1,)

def material(name,h,r=.42,metal=0,grain=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = rgb(h)
    p.inputs['Metallic'].default_value = metal
    p.inputs['Roughness'].default_value = r
    if grain:
        tex = nt.nodes.new('ShaderNodeTexNoise')
        nt.links.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Object'],tex.inputs[0])
        tex.inputs['Scale'].default_value = grain
        tex.inputs['Detail'].default_value = 3
        bump = nt.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = .24
        bump.inputs['Distance'].default_value = .00055
        nt.links.new(tex.outputs[0],bump.inputs['Height'])
        nt.links.new(bump.outputs[0],p.inputs['Normal'])
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        for elem,f in zip(ramp.color_ramp.elements,(.32,1.52)):
            elem.color = tuple(c*f for c in rgb(h)[:3])+(1,)
        nt.links.new(tex.outputs[0],ramp.inputs[0])
        nt.links.new(ramp.outputs[0],p.inputs[0])
    return m

hide = material('Chocolate nappa','532718',.39,grain=540)
trim = material('Burnished saddle hide','78391e',.32,grain=390)
welt = material('Edge paint','301817',.36)
lining = material('Twill lining','341b1d',.78)
brass = material('Brass','d59647',.24,.81)
bright = material('Zip teeth','fac174',.22,.71)
thread = material('Waxed linen','dfa063',.65)
seat = material('Cognac hide','ad5733',.43,grain=470)
seam = material('Piping','73301f')
black = material('Seatbelt','131625',.59,grain=380)
steel = material('Buckle','9aabc3',.22,.85)
red = material('Release','b62d16')
paper = material('Cotton','e3deb9',.8)
sheets = material('Cut edges','a1a182',.86)
band = material('Counting bands','ffce7b',.64)
stripe = material('Carmine stripe','af4929')
printmat = material('Laureate print','ffffff',.72)
nt = printmat.node_tree
tex = nt.nodes.new('ShaderNodeTexImage')
tex.image = bpy.data.images.load(str(out/'laureate.png'))
nt.links.new(tex.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])

def obj(name,data=None,parent=None):
    o = bpy.data.objects.new(name,data)
    s.collection.objects.link(o)
    o.parent = parent
    return o

bag = obj('FOLEY | duffel')
cash = obj('Contents',parent=bag)
group = bag
batches = {}
def poly(m,v,f,bevel=0,smooth=False):
    vs,fs = batches.setdefault((group,m,bevel,smooth),([],[]))
    n = len(vs)
    vs.extend(v)
    fs.extend([tuple(n+i for i in face) for face in f])

def box(m,p,d,b=0,rot=(0,0,0)):
    basis = Euler(rot).to_matrix()
    verts = [Vector(p)+basis@Vector((i*d[0]/2,j*d[1]/2,k*d[2]/2))
             for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    poly(m,verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],b)

def grid(m,fn,n,k,flip=False):
    v=[fn(i/n,j/k) for j in range(k+1) for i in range(n+1)]
    f=[]
    for j in range(k):
        for i in range(n):
            a=j*(n+1)+i
            q=(a,a+1,a+n+2,a+n+1)
            f.append(q[::-1] if flip else q)
    poly(m,v,f,smooth=True)

def line(m,pts,r,sides=7):
    pts=list(map(Vector,pts))
    v,f=[],[]
    up=Vector((0,0,1))
    for j,p in enumerate(pts):
        tangent=(pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)]).normalized()
        if abs(tangent.dot(up))>.999:
            up=Vector((1,0,0))
        side=tangent.cross(up).normalized()
        up=side.cross(tangent)
        for k in range(sides):
            a=tau*k/sides
            v.append(p+r*(up*cos(a)+side*sin(a)))
            if j:
                i=(j-1)*sides+k
                h=(j-1)*sides+(k+1)%sides
                f.append((i,h,h+sides,i+sides))
    poly(m,v,f,smooth=True)

def stitch(fn,n,m=thread,r=.00043):
    for i in range(n):
        line(m,[fn(i/n),fn((i+.59)/n)],r,5)

def sp(v,p=.53):
    return copysign(abs(v)**p,v)

def shell(t,h,offset=0):
    # The front gusset is pushed down under the weight of the handle.
    a,b=sp(cos(t)),sp(sin(t))
    fold=.006*sin(6*t+h*4)*sin(pi*h)+.0035*sin(15*t-5*h)
    fold+=.004*sin(18*h+5*t+2*sin(4*t))*sin(pi*h)**2
    z=.007+h*(.218+.048*b+.016*sin(3*t+.9)+.009*cos(7*t)+.004*sin(13*t))
    x=a*(.233+.023*sin(pi*h)+.014*h+fold+offset)
    y=b*(.111+.032*sin(pi*h)+.016*h+fold+offset)
    return Vector((x+.009*sin(2*t+h*4)*h,y+.007*sin(t*4)*h,z))

grid(hide,lambda a,h:shell(a*tau,h),256,50)
grid(lining,lambda a,h:shell(a*tau,h,-.005),256,14,True)
box(lining,(0,0,.026),(.432,.218,.048),.023)
for h,r,m in [(.037,.003,welt),(.92,.003,trim),(1,.004,welt)]:
    line(m,[shell(i*tau/400,h) for i in range(401)],r)
grid(trim,lambda a,b:shell(tau*a,.025+b*.108,.0018),240,5)
grid(welt,lambda a,b:shell(tau*a,.934+b*.068,.0014),240,4)

def rim(t,h=1):
    return shell(t,h,.002)

# Resample by arc length for evenly spaced teeth around the pinched ends.
def spaced(fn,step):
    prev=fn(0)
    pts=[prev]
    for i in range(1,3601):
        p=fn(i/3600)
        if (p-prev).length>=step:
            pts.append(p)
            prev=p
    return pts

teeth=spaced(lambda u:rim(u*tau),.0042)
for p,q in zip(teeth,teeth[1:]):
    d=q-p
    box(bright,p+Vector((0,0,.0027)),(.00295,.007,.004),.00065,
        (0,-atan2(d.z,d.xy.length),atan2(d.y,d.x)))
for h in [.903,.12]:
    pts=spaced(lambda u:shell(tau*u,h,.0028),.0035)
    for p,q in zip(pts[::2],pts[1::2]):
        line(thread,[p,q],.00049,5)

# Piped, inset end panels.
for t in [0,pi]:
    for j in [-1,1]:
        fn=lambda u:shell(t+j*(.61+.15*sin(pi*u)),u,.002)
        line(trim,[fn(i/70) for i in range(71)],.003)
        stitch(lambda u:shell(t+j*(.67+.15*sin(pi*u)),u,.0028),32)

# Saddle tabs and rounded handles, one flopped toward camera.
for side in [-1,1]:
    def tab(j,u,h):
        return shell(side*(pi/2-j*(.25+u*.065)),h,.005)
    ends=[]
    for j in [-1,1]:
        grid(trim,lambda a,b:tab(j,a*2-1,.03+.81*b),12,48,side*j<0)
        for u in (-1,1):
            line(welt,[tab(j,u,.03+i*.81/55) for i in range(56)],.0018)
            stitch(lambda b:tab(j,.78*u,.048+.78*b)+Vector((0,side*.001,0)),28)
        p=tab(j,0,.82)
        box(brass,p,(.028,.012,.025),.004)
        ring=p+Vector((0,side*.009,.019))
        line(brass,[ring+Vector((.018*sp(cos(a),.73),0,.017*sp(sin(a),.73)))
                    for a in [tau*i/48 for i in range(49)]],.0035,10)
        box(trim,p+Vector((0,side*.008,-.017)),(.024,.009,.048),.004)
        for dz in [-.028,-.012]:
            box(bright,p+Vector((0,side*.014,dz)),(.006,.004,.006),.0019)
        ends.append(ring+Vector((0,side*.003,.017 if side==1 else -.012)))
    def grip(t):
        k=sin(pi*t)
        p=ends[0].lerp(ends[1],t)
        p.x-=.024*sin(tau*t)
        p.y+=side*(.04*k**.5+.009*sin(tau*t))
        p.z+=(.126 if side==1 else -.107)*k**.85+.006*sin(tau*t)
        return p
    line(trim,[grip(i/100) for i in range(101)],.0105,14)
    stitch(lambda u:grip(u)+Vector((0,-.009,.0054)),62,r=.00057)
    for j in [0,1]:
        line(welt,[grip(abs(j-i*.006)) for i in range(16)],.0118,12)

p=rim(5.3)+Vector((0,-.004,.005))
box(brass,p,(.025,.016,.009),.003,(0,0,.21))
line(bright,[p+Vector((.008*cos(i*tau/40),-.012+.015*sin(i*tau/40),.004+.005*sin(i*tau/40)))
             for i in range(41)],.0024)
box(brass,p+Vector((.004,-.031,-.018)),(.015,.006,.052),.0025,(-.49,-.16,0))
box(trim,p+Vector((.009,-.038,-.038)),(.011,.008,.024),.002,(-.49,-.16,0))

# Banded stacks. Separate face stock and layers of cut paper at the edges.
group=cash
def bundle(center,angles):
    mat=Euler(angles).to_matrix()
    def at(x,y,z):
        return Vector(center)+mat@Vector((x,y,z))
    box(sheets,center,(.14,.063,.0178),.0008,angles)
    for k in range(7):
        box(paper,at(U(-.0006,.0006),U(-.0006,.0006),-.0076+.0025*k),
            (.141,.064,.0021),0,angles)
    for k in range(2):
        box(paper,at(.0008*k,-.00045*k,.0086+.00042*k),(.142,.065,.00038),0,angles)
    poly(printmat,[at(x,y,.00926) for x,y in [(-.0702,-.0328),(.0718,-.0328),
                                             (.0718,.032),(-.0702,.032)]],[(0,1,2,3)])
    x=rng.choice([-.0275,.0275])+U(-.002,.002)
    box(band,at(x,0,0),(.018,.0668,.0191),.00055,angles)
    for dx in [-.007,.007]:
        box(stripe,at(x+dx,0,0),(.00155,.0671,.01938),0,angles)

for row in range(3):
    for col in range(3):
        for k in range(6+row+(col==1)):
            bundle(((col-1)*.144+U(-.004,.004),(row-1)*.069+U(-.003,.003),
                    .075+k*.0196),(U(-.042,.042),U(-.023,.023),U(-.076,.076)))
for x,y,z,rz in [(-.12,-.042,.198,-.25),(.055,-.059,.207,.12),
                 (.121,.035,.225,-.25),(-.045,.038,.246,.22)]:
    bundle((x,y,z),(.155,.043,rz))

group=None
# Backrest with actual puffed diamonds, recessed channels and twin cord.
def quilt(u,v):
    x=(u-.5)*1.14
    z=.72*v
    a,b=x/.091+z/.127,x/.091-z/.127
    puff=abs(sin(pi*a)*sin(pi*b))**.45
    return (x,.151+.23*z-.014*puff,z)
grid(seat,quilt,340,235)
for j in range(-13,14):
    for d in (-1,1):
        def joint(t):
            z=t*.72
            return (.091*(j+d*z/.127),.146+.23*z,z)
        line(seam,[joint(0),joint(1)],.00125)
        stitch(joint,135,m=thread,r=.00065)
box(seat,(0,-.214,-.054),(1.4,.784,.11),.048)
for x in [-.37,.37]:
    box(seat,(x,.164,.292),(.14,.16,.71),.064,(-.23,0,0))
    line(trim,[(x,.082,0),(x,.235,.67)],.004)
for x in [-.28,.28]:
    line(seam,[(x,-.55,.002),(x,.14,.002)],.0026)
    stitch(lambda u:(x+.006,-.55+.67*u,.002),100)
box(black,(-.241,-.213,.025),(.061,.108,.056),.012,(0,0,-.38))
box(red,(-.228,-.187,.052),(.044,.045,.009),.004,(0,0,-.38))
box(steel,(-.247,-.223,.054),(.04,.01,.004),.001,(0,0,-.38))

# Webbing descending over the outer bolster.
box(black,(-.323,.091,.4),(.05,.009,.78),.003,(-.218,.145,.08))
for dx in [-.021,.021]:
    axis=Euler((-.218,.145,.08)).to_matrix()
    stitch(lambda u:Vector((-.323,.091,.4))+axis@Vector((dx,-.0046,.77*u-.385)),122,m=welt)
for (parent,m,b,sm),(vs,fs) in batches.items():
    data=bpy.data.meshes.new(m.name)
    data.from_pydata(vs,[],fs)
    data.materials.append(m)
    data.update()
    o=obj(m.name,data,parent)
    if sm:
        data.polygons.foreach_set('use_smooth',[True]*len(fs))
    if m==printmat:
        uv=data.uv_layers.new()
        uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]*len(fs))
    if b:
        mod=o.modifiers.new('Rolled edge','BEVEL')
        mod.width=b
        mod.segments=3
        mod.harden_normals=True
        o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')

def aim(o,pos,target):
    o.location=pos
    o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()

def light(name,pos,color,power,size,depth,target=(0,0,.12)):
    data=bpy.data.lights.new(name,'AREA')
    o=obj(name,data)
    data.energy=power
    data.color=color
    data.shape='RECTANGLE'
    data.size=size
    data.size_y=depth
    aim(o,pos,target)

light('Dash glow',(-.48,-.41,.63),(1,.51,.22),4.4,.43,.22)
light('Moon',(.46,-.085,.66),(.1,.34,1),9.2,.32,.49)
light('Streetlamp',(-.37,.095,.64),(1,.49,.19),1.45,.13,.16)
light('Bounce',(.15,-.68,.22),(.38,.57,1),1.1,.43,.3)
camera=obj('Rear seat insert',bpy.data.cameras.new('Portrait'))
s.camera=camera
light('Passing blue',(.245,.007,.58),(.06,.32,1),3.7,.19,.38,(.05,.27,.39))
aim(camera,(.365,-.81,.948),(0,0,.172))
camera.data.lens=41
camera.data.dof.use_dof=True
camera.data.dof.focus_distance=(camera.location-Vector((0,-.035,.21))).length
camera.data.dof.aperture_fstop=4.5
s.render.filepath=str(out/('luggage.png' if s.render.resolution_percentage==100 else 'luggage-preview.png'))
bpy.ops.render.render(write_still=True)
