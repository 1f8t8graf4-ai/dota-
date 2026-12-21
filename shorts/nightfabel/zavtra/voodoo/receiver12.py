"""Blender 4.5 / VOODOO. A machined handset, in millimetres on the existing paper."""
import bpy,sys,os,math
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1])
s=bpy.context.scene
c=s.camera
p=bpy.context.preferences.addons['cycles'].preferences
if any(g.type=='OPTIX' for g in p.get_devices_for_type('OPTIX')):
    p.compute_device_type='OPTIX'
    for g in p.devices:g.use=g.type=='OPTIX'
    s.cycles.device='GPU'
for obj in s.objects:
    if obj.type=='LIGHT':
        obj.visible_glossy=False
        obj.data.energy*=.12 if obj.location.y>1.0 else .7
s.cycles.denoiser='OPENIMAGEDENOISE'
s.render.threads_mode='FIXED'
s.render.threads=6
s.cycles.denoising_use_gpu=True
s.cycles.samples=int(os.getenv('NFS','12'))
s.cycles.use_denoising=True
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=6
s.cycles.sample_clamp_indirect=2
s.render.use_persistent_data=True
s.render.resolution_x=int(os.getenv('NFW','720'))
s.render.resolution_y=s.render.resolution_x*16//9
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.color_depth='8'
s.render.fps=30
origin=Vector((.022,-.032,.76004))
def xyz(x,y,z):return origin+Vector((x,y,z))*.001
def mat(name,color,met,rough,variation=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    nd=m.node_tree.nodes;link=m.node_tree.links.new
    a=nd.get('Principled BSDF')
    a.inputs['Base Color'].default_value=(*( (k/255)**2.2 for k in bytes.fromhex(color)),1)
    a.inputs['Metallic'].default_value=met
    a.inputs['Roughness'].default_value=rough
    if variation:
        n=nd.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=variation
        uv=nd.new('ShaderNodeTexCoord');link(uv.outputs['Object'],n.inputs['Vector'])
        r=nd.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough*.48;r.inputs['To Max'].default_value=rough*1.52
        link(n.outputs['Fac'],r.inputs['Value']);link(r.outputs[0],a.inputs['Roughness'])
    return m
rim=mat('Brushed stainless steel','c6cdd6',.81,.26,3200)
edge=mat('Diamond cut','d1d6de',1,.15,820)
seal=mat('Graphite gasket','151820',.06,.46)
black=mat('Vitreous enamel','090b10',.01,.26)
black.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.06
dark=mat('Recess','04050a',0,.58)
dark.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.04
mesh=mat('Woven grille','828795',.52,.34)
lens=mat('Optical coating','0f365c',.53,.1)
glass=mat('Cover glass','ffffff',0,.012,135)
a=glass.node_tree.nodes.get('Principled BSDF')
a.inputs['IOR'].default_value=1.45
a.inputs['Transmission Weight'].default_value=1
# Optically bonded inner face has no second air interface.
nodes=glass.node_tree.nodes;L=glass.node_tree.links.new
mix=nodes.new('ShaderNodeMixShader')
L(nodes.new('ShaderNodeNewGeometry').outputs['Backfacing'],mix.inputs[0])
L(a.outputs[0],mix.inputs[1]);L(nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2])
L(mix.outputs[0],nodes.get('Material Output').inputs[0])
def shape(name,m,verts,faces,b=0):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new(name,me);s.collection.objects.link(o);me.materials.append(m)
    if b:
        bev=o.modifiers.new('Micro bevel','BEVEL');bev.width=b*.001;bev.segments=3
        bev.limit_method='ANGLE';bev.angle_limit=.46
        o.modifiers.new('Polish','WEIGHTED_NORMAL')
    return o
def slab(name,m,x,y,z,w,h,d,r,b=0):
    r=min(r,w*.4999,h*.4999)
    ring=[]
    for i,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for j in range(13):
            ang=pi*.5*(i+j/12)
            ring.append((x+u*(w*.5-r)+r*cos(ang),y+v*(h*.5-r)+r*sin(ang)))
    n=len(ring)
    return shape(name,m,[xyz(l,k,t) for t in (z,z+d) for l,k in ring],
        [tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],b)
def disk(m,x,y,z,r,h,side=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r*.001,depth=h*.001,location=xyz(x,y,z),rotation=(0,pi/2 if side else 0,0))
    o=bpy.context.object;o.name=m.name;o.data.materials.append(m)
    mod=o.modifiers.new('Lip','BEVEL');mod.segments=3;mod.width=min(h*.38,.09)*.001
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
# Independently rounded corners in plan and chamfers in elevation.
slab('Back',black,0,0,0,65.6,130,1.1,8.35,.24)
slab('Lower seam',seal,0,0,1.05,65.9,130.3,.52,8.45,.09)
slab('Polished bottom edge',edge,0,0,1.56,66.1,130.5,.4,8.55,.12)
slab('Milled band',rim,0,0,1.88,66.25,130.65,7,8.61,.14)
slab('Polished upper edge',edge,0,0,8.82,66.14,130.54,.41,8.56,.15)
slab('Upper seam',seal,0,0,9.21,65.6,130,.49,8.4,.09)
slab('Ink border',black,0,0,9.64,65.2,129.6,.44,8.24,.1)
for yy in (-49.3,36.4):
    slab('Antenna',seal,0,yy,1.6,66.32,1.08,7.53,.12,.05)
for j,yy in enumerate([26.4,14.4]):
    for x,r,h,m in [(-33.15,2.95,.32,dark),(-33.64,2.5,1.06,edge),(-34.19,2.26,.09,rim)]:
        disk(m,x,yy,5.46,r,h,True)
    slab('Minus',seal,-34.25,yy,5.26,.06,2.5,.38,.01)
    if not j:slab('Plus',seal,-34.25,yy,4.2,.06,.37,2.5,.01)
slab('Silence',dark,-33.16,46,3.8,.22,8.5,3.35,.1)
slab('Switch',edge,-33.6,46,5.42,1.14,7.8,1.36,.42,.18)
slab('Orange',mat('Mute','f86b1a',0,.32),-33.31,46,4.16,.19,6.6,.92,.07)
lcd=mat('LCD','030609',0,.54)
nd=lcd.node_tree.nodes;tex=nd.new('ShaderNodeTexImage')
bs=nd.get('Principled BSDF')
bs.inputs['Specular IOR Level'].default_value=.015
bs.inputs['Emission Strength'].default_value=2.15
lcd.node_tree.links.new(tex.outputs['Color'],bs.inputs['Emission Color'])
states=[bpy.data.images.load(str(out/(key+'.png'))) for key in ('dial','ended')]
tex.image=states[1]
screen=shape('Retina',lcd,[xyz(u,v,10.1) for u,v in [(-29,-43.5),(29,-43.5),(29,43.5),(-29,43.5)]],[(0,1,2,3)])
uv=screen.data.uv_layers.new()
for q,pair in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):q.uv=pair
cover=slab('Chemically strengthened glass',glass,0,0,10.2,65.12,129.52,.68,8.18,.16)
cover.visible_shadow=False
for r,z,m in [(2.13,10.11,seal),(1.85,10.13,dark),(1.28,10.15,lens),(.81,10.17,black)]:disk(m,-14.5,54,z,r,.026)
disk(edge,-14.92,54.47,10.189,.23,.015)
slab('Earpiece rim',rim,0,54,10.87,14.4,2.94,.085,1.46,.03)
slab('Earpiece slot',dark,0,54,10.958,13.85,2.4,.025,1.19)
for j in range(-2,3):
    for k in range(-16,17):
        xx=k*.376+(j%2)*.188
        if abs(xx)<6.31-abs(j)*.15:disk(mesh,xx,54+j*.38,10.98,.119,.036)
disk(rim,0,-54,10.868,6.61,.14)
disk(dark,0,-54,10.961,6.31,.1)
disk(black,0,-54,11.02,6.04,.105)
slab('Home mark',mesh,0,-54,11.08,4.37,4.37,.024,1.05)
slab('Inset',black,0,-54,11.11,3.73,3.73,.02,.78)
def light(name,pt,target,w,h,pow,col):
    a=bpy.data.lights.new(name,'AREA');a.shape='RECTANGLE';a.size=w;a.size_y=h;a.energy=pow;a.color=col
    o=bpy.data.objects.new(name,a);s.collection.objects.link(o);o.location=xyz(*pt)
    o.rotation_euler=(xyz(*target)-o.location).to_track_quat('-Z','Y').to_euler()
light('Cool strip',(-190,80,74),(0,0,5),.033,.21,.65,(.51,.73,1))
light('Table bounce',(-105,-200,46),(0,0,5),.19,.04,.5,(1,.72,.48))
light('Window',(75,99,114),(0,0,6),.014,.19,.014,(.51,.73,1))
# Black flag between ceiling practical and cover. Only seen in reflections.
flag=slab('Flag',dark,40,120,123,340,310,.2,2)
flag.visible_camera=flag.visible_shadow=flag.visible_diffuse=False
light('Brass reflection',(-15,82,114),(0,0,9),.012,.26,.009,(1,.56,.27))
def view(i):
    ended=i>=42
    u=(i-42)/28 if ended else i/41
    if tex.image!=states[int(ended)]:tex.image=states[int(ended)]
    eye=(-63+17*u,-166+19*u,219-14*u) if ended else (-77+15*u,-201+23*u,260-34*u)
    aim=(3,1+u*3,10) if ended else (3,2+u*2,10)
    c.location=xyz(*eye);c.rotation_euler=(xyz(*aim)-c.location).to_track_quat('-Z','Y').to_euler()
    c.data.lens=55
    c.data.dof.use_dof=True;c.data.dof.focus_distance=(xyz(0,10,10)-c.location).length
    c.data.dof.aperture_fstop=28
    bpy.context.view_layer.update()
for i in map(int,sys.argv[sys.argv.index('--')+2:]):
    view(i)
    s.render.filepath=str(out/f'tel{i:02}.png')
    bpy.ops.render.render(write_still=True)
