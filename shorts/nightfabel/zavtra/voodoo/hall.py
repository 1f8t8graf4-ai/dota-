"""VOODOO | Blender 4.5. Run in background. Metres, Z up, +Y into room."""
import bpy,sys,math,random,os,json
from pathlib import Path
from math import pi,cos,sin,radians,sqrt
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
out=Path(sys.argv[sys.argv.index('--')+1])
rng=random.Random(222)
U=rng.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=int(os.getenv("NF_SAMPLES",8))
s.cycles.use_denoising=True
s.cycles.max_bounces=6
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=3
s.cycles.transmission_bounces=6
s.cycles.transparent_max_bounces=12
s.cycles.sample_clamp_indirect=4
s.render.resolution_x=int(os.getenv('NF_WIDTH',450))
s.render.resolution_y=int(s.render.resolution_x*16/9)
s.render.resolution_percentage=100
s.render.threads_mode='FIXED'
s.render.threads=12
s.view_settings.view_transform="AgX"
s.view_settings.look="AgX - Medium High Contrast"
s.view_settings.exposure=.35
s.world=bpy.data.worlds.new('Night')
s.world.color=(.055,.084,.18)
def rgb(h):return tuple((a/255)**2.2 for a in bytes.fromhex(h))+(1.,)
def mat(name,h,rough=.4,metal=0,emit=0,grain=None,image=None):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    nd=m.node_tree.nodes
    link=m.node_tree.links.new
    p=nd.get("Principled BSDF")
    p.inputs['Base Color'].default_value=rgb(h)
    p.inputs['Roughness'].default_value=rough
    p.inputs['Metallic'].default_value=metal
    if emit:
        p.inputs['Emission Color'].default_value=rgb(h)
        p.inputs['Emission Strength'].default_value=emit
    if image:
        tex=nd.new('ShaderNodeTexImage')
        tex.image=bpy.data.images.load(str(out/image),check_existing=True)
        link(tex.outputs[0],p.inputs['Base Color'])
        if image!='club-plan.png':
            link(tex.outputs[1],p.inputs['Alpha'])
            link(tex.outputs[0],p.inputs['Emission Color'])
            p.inputs['Emission Strength'].default_value=.38
    if grain:
        coord=nd.new('ShaderNodeTexCoord')
        v=nd.new('ShaderNodeVectorMath');v.operation='MULTIPLY'
        v.inputs[1].default_value=grain
        link(coord.outputs['Object'],v.inputs[0])
        t=nd.new('ShaderNodeTexNoise')
        t.inputs['Scale'].default_value=1
        t.inputs['Detail'].default_value=4.5
        t.inputs['Distortion'].default_value=.42
        link(v.outputs[0],t.inputs[0])
        ramp=nd.new('ShaderNodeValToRGB')
        for e,a,b in zip(ramp.color_ramp.elements,[.24,.74],[.21,1.3]):
            e.position=a;e.color=(*[x*b for x in rgb(h)[:3]],1)
        link(t.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],p.inputs[0])
        bump=nd.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.0011
        link(t.outputs[0],bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
    return m

gold=mat('Aged brass','D39A55',.23,.84)
edge=mat('Polished champagne','f6b765',.19,.76,.08)
steel=mat('Chrome','bbcbd7',.18,.92)
oak=mat('Rosewood satin','883d24',.33,grain=(6,48,3))
table=mat('Bookmatched mahogany','733319',.27,grain=(3,103,7))
black=mat('Lacquer','161523',.22,.42)
wal=mat('Fluted walnut','592118',.32,grain=(90,8,2))
teal=mat('Petrol velvet','154449',.62,grain=(234,235,223))
hide=mat('Oxblood leather','581927',.414,grain=(330,310,320))
welt=mat('Piping','a84730',.38)
plaster=mat('Dark teal','142735',.72)
warm=mat('Tungsten','ffae54',.24,.1,2.4)
frost=mat('Opal glass','ffe6ba',.21,0,3.8)
shade=mat('Silk','ffae4f',.56,0,1.21)
cyan=mat('Moonlit haze','193864',.85,0,1)
grid=mat('Inlay','d3a869',.25,.78)
city=[mat('Windows',k,.5,0,e) for k,e in [('ffe1a0',2.2),('7fbcf6',1.7),('5883c0',.69),('ffae68',1.4)]]
facade=[mat('Night building',k,.79,0,.68) for k in ['223962','294774','315789']]
wall=mat('Ceiling','27171a',.6)
# Batch each finish within a set, retaining separate editable bevel widths.
group='Skyline'
batches={}
def poly(m,verts,faces,r=0,smooth=False):
    vs,fs=batches.setdefault((group,m,r,smooth),([],[]))
    i=len(vs);vs.extend(verts);fs.extend(tuple(a+i for a in f) for f in faces)
def obj(name,data):
    a=bpy.data.objects.new(name,data)
    s.collection.objects.link(a)
    return a
def geo(name,m,verts,faces):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces);mesh.update()
    ob=obj(name,mesh);mesh.materials.append(m)
    return ob
def flush():
    for (g,m,r,sm),(vs,fs) in batches.items():
        ob=geo(g+' / '+m.name,m,vs,fs)
        if sm:ob.data.polygons.foreach_set('use_smooth',[True]*len(fs))
        if r:
            mod=ob.modifiers.new('Roundovers','BEVEL')
            mod.width=r;mod.segments=4 if r>.018 else 2
            mod.harden_normals=True
            ob.modifiers.new('Finish','WEIGHTED_NORMAL')
    batches.clear()
def box(m,x,y,z,w,d,h,r=0,a=0):
    poly(m,[(x+dx*cos(a)-dy*sin(a),y+dx*sin(a)+dy*cos(a),z+dz)
      for dz in (-h/2,h/2) for dx,dy in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]],
      [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],r)
def turn(m,x,y,z,profile,n=24):
    vs=[(x+r*cos(j*2*pi/n),y+r*sin(j*2*pi/n),z+h) for h,r in profile for j in range(n)]
    fs=[(i+j,i+(j+1)%n,i+(j+1)%n+n,i+j+n) for i in range(0,len(vs)-n,n) for j in range(n)]
    poly(m,vs,fs,smooth=True)
def tube(m,x,y,z,r,h,n=20):
    turn(m,x,y,z,[(0,0),(0,r),(.02*h,r),(.98*h,r),(h,r),(h,0)],n)
def bead(m,x,y,z,r):
    turn(m,x,y,z,[(r*sin(j*pi/10),r*cos(j*pi/10)) for j in range(-5,6)],16)
def pipe(m,pts,r,n=8):
    verts=[];fs=[]
    for j,p in enumerate(pts):
        d=(Vector(pts[min(j+1,len(pts)-1)])-Vector(pts[max(0,j-1)])).normalized()
        u=d.cross(Vector((0,0,1)) if abs(d.z)<.88 else Vector((0,1,0))).normalized()
        v=d.cross(u)
        verts.extend(tuple(Vector(p)+r*(u*cos(i*2*pi/n)+v*sin(i*2*pi/n))) for i in range(n))
        if j:
            for i in range(n):
                b=j*n; k=(i+1)%n
                fs.append((b+i-n,b+k-n,b+k,b+i))
    poly(m,verts,fs,smooth=True)
def card(m,pts):
    o=geo(m.name,m,pts,[(0,1,2,3)])
    uv=o.data.uv_layers.new()
    for a,b in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):a.uv=b
    return o
def light(pos,color,power,r,target=None):
    a=bpy.data.lights.new('Softbox' if target else 'Practical','AREA' if target else 'POINT')
    a.energy=power;a.color=rgb(color)[:3]
    o=obj(a.name,a);o.location=pos
    if target:
        o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
        a.shape='DISK';a.size=r
    else:a.shadow_soft_size=r
cam=obj('Meeting',bpy.data.cameras.new('Portrait'))
s.camera=cam;cam.location=(0,-1.05,1.34)
cam.rotation_euler=(radians(82.5),0,0)
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
cam.data.lens=30;cam.data.clip_start=.025
box(cyan,0,45,5,55,.05,30)
for j in range(28):
    x=U(-13,13);y=U(17,35);z=U(6.6,13);w=U(1.4,3.8)
    M=rng.choice(facade)
    box(M,x,y,z/2,w,1.2,z)
    box(M,x,y,z+.13,w*.81,1,.26)
    for i in range(int(w/.23)-1):
        for k in range(int(z/.34)):
            if rng.random()<.54:box(rng.choice(city),x-w/2+.24+i*.23,y-.61,.06+k*.34,.12,.02,.165)
    if j%3==0:
        tube(steel,x,y,z,.025,.78)
        bead(warm,x,y,z+.77,.045)
group='Envelope'
for j in range(-10,11):
    x=j*1.05
    box(black,x,11,3.6,.074,.14,7.2,.009)
    box(gold,x,10.919,3.6,.014,.025,7.2)
for z in [.26,2.38,3.23,5.22,6.42]:
    box(black,0,11,z,22,.15,.062)
for x in [-5,-3.3,1.22,4.52]:
    box(wal,x,10.7,3.25,.39,.66,6.5,.04)
    for dx in [-.15,.15]:box(edge,x+dx,10.35,3.25,.022,.03,6.5)
box(wall,0,4,6.53,22,17,.19)
box(plaster,0,4,-.14,18,18,.24)
for i in range(-28,29):
    for j in range(5):box(oak,i*.184,j*2.15+.66+i%3*.714,.0,.182,2.145,.04,.003)
# Gallery with continuous brass handrail, fan-shaped panels and inlaid walnut fascia.
group='Mezzanine'
def xy(t,r=6):return (r*sin(t),1.85+r*cos(t))
def rail(m,h,r,th):
    pipe(m,[(*xy(i*.018,r),h) for i in range(-72,73)],th)
box(wal,0,10.05,2.863,16,3.78,.22)
for i in range(-44,45):
    a=i*.026
    box(oak,*xy(a,8.1),2.94,.298,4.22,.32,0,-a)
    box(wal,*xy(a,5.95),2.91,.158,.09,.38,.006,-a)
for h,r,th,m in [(2.69,5.92,.045,gold),(2.73,5.9,.012,warm),(3.1,5.91,.046,gold),(3.18,5.95,.016,edge),(3.91,5.95,.014,gold),(4.07,5.95,.031,edge),(4.11,5.95,.032,oak)]:
    rail(m,h,r,th)
for j in range(-8,9):
    a=j*.145
    x,y=xy(a,5.95)
    tube(gold,x,y,3.1,.032,.98);tube(edge,x,y,3.12,.065,.09)
    for k in [-2,-1,0,1,2]:
        pipe(gold,[(*xy(a+.0725+k*.029*u*u,5.95),3.16+.75*u) for u in [0,.25,.5,.75,1]],.011)
    bead(edge,*xy(a+.0725,5.95),3.84,.041)
for x in [-3.17,2.95]:
    tube(wal,x,7.25,.02,.23,5.98)
    for z in [.14,2.58,2.66,3.23,5.16]:tube(edge,x,7.25,z,.265,.06)
    for i in range(12):tube(gold,x+.235*sin(i*pi/6),7.25+.235*cos(i*pi/6),.07,.009,2.55)
for x in [-3,-1.5,0,1.5,3]:
    tube(frost,x,8,2.76,.11,.025)
    light((x,7.9,2.6),'ffb261',54,.35)
    light((x,8.45,3.5),'ffc378',42,.28)

f=bpy.data.curves.new('Club sign','FONT')
f.body='V O O D O O';f.size=.295;f.extrude=.016;f.bevel_depth=.003;f.align_x='CENTER';f.align_y='CENTER'
f.font=bpy.data.fonts.load('C:/Windows/Fonts/georgia.ttf')
sign=obj('Embossed signage',f)
sign.location=(0,7.63,2.94);sign.rotation_euler.x=pi/2;f.materials.append(frost)
group='Service'
labels=[mat('Ivory','e5c597'),mat('Bordeaux','861f22'),black,teal,grid]
bottles=[mat('Glass','13372b',.13,.37),mat('Amber','77300d',.13,.28),mat('Glass','162237',.11,.46),mat('Azure','266f80',.18,.4)]
def bottle(x,y,z):
    r=U(.031,.055);h=U(.22,.37)
    turn(rng.choice(bottles),x,y,z,[(0,0),(0,r*.86),(.01,r),(.63*h,r),(.69*h,.86*r),(.76*h,.016),(.98*h,.015),(h,.014),(h,0)],12)
    tube(rng.choice(labels),x,y,z+h*.22,r+.0008,h*.29,12)
    tube(gold,x,y,z+h*.89,.017,.115*h,12)
    tube(edge,x,y,z+h*.26,r+.001,.005,12)
box(wal,.72,9.52,1.31,5.25,.25,2.7,.04)
for j in range(5):
    x=.72+(j-2)*1.034
    box(black,x,9.36,1.65,.96,.08,1.91)
    box(gold,x-.5,9.16,1.7,.026,.29,1.88)
    for k in range(4):
        z=.86+.434*k
        box(gold,x,9.16,z,1.02,.37,.036,.006)
        box(warm,x,9.29,z+.047,.97,.04,.055)
        for i in range(-4,5):
            if rng.random()>.12:bottle(x+i*.103,9.11+U(-.065,.07),z+.019)
for j in range(-45,46):
    a=j*.025
    box(teal,*xy(a,3.98),.535,.1,.11,1.06,.023,-a)
    box(black,*xy(a,4.23),1.08,.127,.9,.084,.013,-a)
    if j%3==0:box(gold,*xy(a,3.92),.54,.014,.025,.9,0,-a)
for h,r,th,m in [(.09,3.94,.04,gold),(.93,3.91,.013,warm),(1.06,3.78,.023,edge),(.26,3.66,.018,gold)]:rail(m,h,r,th)
for i in [-4,-3,-1,0,2,3,4]:
    a=i*.23;x,y=xy(a,3.32)
    turn(gold,x,y,.025,[(0,0),(0,.22),(.025,.22),(.078,.06),(.21,.032),(.68,.032),(.7,.19),(.72,.19)])
    turn(hide,x,y,.727,[(0,.2),(.02,.24),(.088,.24),(.11,.205),(.11,0)])
    tube(edge,x,y,.755,.242,.01)
for j in range(-5,6):
    if j in [-3,-2]:continue
    bottle(*xy(j*.164,4.19),1.12)
box(steel,-1.23,5.93,1.122,.62,.34,.03,.008)
box(black,-1.23,5.93,1.142,.55,.29,.012,.005)
pipe(steel,[(-1.43,6.03,1.12),(-1.43,6.03,1.38),(-1.4,6.01,1.42),(-1.28,5.95,1.42),(-1.25,5.93,1.36)],.018)
def lamp(x,y,z,sc=1):
    turn(gold,x,y,z,[(a*sc,b*sc) for a,b in [(0,.106),(.02,.106),(.06,.029),(.19,.012),(.23,.044),(.29,.027)]])
    turn(shade,x,y,z,[(.231*sc,.151*sc),(.401*sc,.092*sc)],40)
    for h,r in [(.23,.152),(.398,.094)]:tube(gold,x,y,z+h*sc,r*sc,.007*sc)
    if y<1:
        for i in range(72):
            a=pi*i/36
            pipe(warm if i%10==0 else gold,[(x+sc*r*sin(a),y+sc*r*cos(a),z+h*sc) for r,h in [(.151,.231),(.092,.4)]],.00068)
    light((x,y,z+.245*sc),'ffae56',4*sc**2,.108*sc)
for i in [-2,0,2]:lamp(*xy(i*.345,3.98),1.13,1.03)
for i in [-2.4,-1.03,1.38,2.23]:lamp(i,8.5,3.81)
for x,y in [(-1.02,2.67),(1.24,2.34),(-1.72,4.08)]:
    tube(black,x,y,.025,.08,.71);tube(oak,x,y,.735,.45,.055,48)
    tube(edge,x,y,.74,.453,.012,48)
    lamp(x,y,.792)
    for dy in [-.5,.51]:
        box(teal,x,y+dy,.38,.55,.51,.22,.09)
        box(teal,x,y+dy*1.41,.7,.56,.14,.67,.06)
# Art Deco stepped chandelier.
group='Light fittings'
for x,y,z,k in [(-1.25,5.77,3.48,.65),(1.87,6.45,3.21,.43)]:
    tube(gold,x,y,z,.019,3.3)
    for i,(r,h,n) in enumerate([(.21,0,18),(.39,.17,34),(.56,.35,46)]):
        tube(gold,x,y,z+(h+.28)*k,r*k,.046*k,48)
        for j in range(n):
            a=2*pi*j/n
            xx=x+r*k*sin(a);yy=y+r*k*cos(a)
            tube(frost if j%3 else warm,xx,yy,z+h*k,.023*k,.28*k,8)
            tube(edge,xx,yy,z+(h-.024)*k,.024*k,.031*k,8)
    light((x,y,z-.12),'ffc37a',86,.41)
# Riveted channel back, rolls, hand-stitched welt.
group='Booth'
for i in range(-2,10):
    t=i*.133
    x=.198+.964*sin(t);y=-.085+.964*cos(t)
    h=1.034-.05*(1-cos(t))
    box(hide,x,y,.702,.129,.19,h-.37,.059,-t)
    for j in [-1,1]:
        X=x+.043*j*cos(t)-.091*sin(t);Y=y-.043*j*sin(t)-.091*cos(t)
        pipe(welt,[(X,Y,.412),(X,Y,h-.092),(X+.018*sin(t),Y+.018*cos(t),h-.042)],.0018)
    for z in [.79,.925]:
        bead(gold,x-.094*sin(t),y-.094*cos(t),z,.006)
box(hide,.24,.591,.405,1.24,.58,.13,.057)
group='Desk'
box(table,0,-.17,.71,1.57,1.16,.093,.027)
box(edge,0,-.17,.672,1.579,1.169,.012,.004)
box(gold,0,.369,.757,1.47,.002,.001)
for i in [0,1]:
    a=radians(11)
    u=.534;v=.377
    pts=[(.084+dx*cos(a)-dy*sin(a)-i*.007,-.041+dx*sin(a)+dy*cos(a)-i*.008,.758+i*.002)
         for dx,dy in [(-u/2,-v/2),(u/2,-v/2),(u/2,v/2),(-u/2,v/2)]]
    if i:card(mat('VOODOO • plan','ffffff',.59,image='club-plan.png'),pts)
    else:poly(labels[0],pts,[(0,1,2,3)])
lamp(-.338,.263,.757,.88)
# Black fountain pen with barrel bands and clip.
pen=Vector((.345,.134,.764));D=Vector((.23,-.973,0))
for m,t,e,r in [(black,-.12,.025,.006),(edge,.019,.027,.0058),(gold,-.086,-.083,.0064),(gold,-.08,-.079,.0063),(gold,-.118,-.115,.0063)]:
    pipe(m,[tuple(pen+t*D),tuple(pen+e*D)],r,16)
pipe(edge,[(pen+t*D+Vector((0,0,.0068)))[:] for t in [-.116,-.081]],.0012)
for i,(x,y,z,h,flip) in enumerate([
    (-.71,6.83,.022,1.84,1),(-2.39,8.41,3.1,1.73,1),(-1.48,8.34,3.1,1.66,-1),
    (.26,8.2,3.1,1.83,-1),(-.38,8.1,3.1,1.62,1),(1.05,8.3,3.1,1.72,-1),
    (-1.36,3.29,-.38,1.73,1),(-.84,3.33,-.38,1.64,-1),(1.12,3.56,-.39,1.71,-1),
    (2,8.61,3.1,1.78,-1),(.98,4.82,.02,1.81,-1)]):
    name=f'guest{i}.png'
    if (out/name).is_file():
        d=h*.265*flip
        card(mat(f'Guest {i}','111111',.8,image=name),[(x-d,y,z),(x+d,y,z),(x+d,y,z+h),(x-d,y,z+h)])
flush()
if (here/'tumbler.py').exists():
    from tumbler import tumbler
    glass=tumbler(-.258,-.037,.757)
    glass.scale=(1.18,)*3
light((-.83,.11,1.87),'ffd092',13,.84,(0,.38,.72))
light((.92,.49,1.84),'a2ceff',12,.61,(0,.15,.65))
light((0,1.55,3.8),'f4b474',114,2.8,(0,1,0))
light((-2.1,4.5,3.65),'93cfff',164,2.6,(-.7,3,.3))
light((.4,7.23,2.28),'ffd79a',78,2.4,(.4,9.55,1.5))
light((0,10.4,3.98),'74c8ff',385,3.25,(0,6,2))
s.render.filepath=str(out/'hall.png')
s.render.image_settings.file_format='PNG'
bpy.context.view_layer.update()
def screen(p):
    u,v,z=world_to_camera_view(s,cam,Vector(p))
    return (round(u*1080,2),round((1-v)*1920,2))
print('anchors',[(p,screen(p)) for p in [(.11,.58,1.64),(.11,.58,1.35),(.11,.58,1),(.083,.012,.76),(-.232,.057,.857),(.285,.219,.76),(0,.41,.76)]])
if os.getenv('NF_SAVE'):
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"Voodoo.blend"))
bpy.ops.render.render(write_still=True)
