"""Additional camera positions, club phone and paperwork on the same wood."""
import bpy,sys,os,json,math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1])
s=bpy.context.scene;c=s.camera
s.render.threads=8
s.cycles.samples=int(os.getenv("NFS",9))
s.render.resolution_x=int(os.getenv("NFW",864))
s.render.resolution_y=s.render.resolution_x*16//9
s.cycles.max_bounces=5
s.cycles.use_denoising=True
s.render.image_settings.file_format='PNG'
def mat(name,col,met=0,rough=.4):
    a=bpy.data.materials.new(name);a.use_nodes=True
    nd=a.node_tree.nodes.get('Principled BSDF')
    nd.inputs[0].default_value=tuple((u/255)**2.2 for u in bytes.fromhex(col))+(1,)
    nd.inputs['Metallic'].default_value=met
    nd.inputs['Roughness'].default_value=rough
    return a
gold=bpy.data.materials['Polished champagne']
ink=mat('Celluloid','161822',.32,.21)
silver=bpy.data.materials['Chrome']
def box(p,d,m,r=.002,angle=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p)
    a=bpy.context.object;a.dimensions=d
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    a.rotation_euler.z=angle
    a.data.materials.append(m)
    mod=a.modifiers.new('Round','BEVEL');mod.segments=5;mod.width=r
    a.modifiers.new('Edges','WEIGHTED_NORMAL')
    return a
def cyl(x,y,z,r,h,m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=(x,y,z+h/2))
    o=bpy.context.object;o.data.materials.append(m)
    mod=o.modifiers.new('Edge','BEVEL');mod.width=.0007;mod.segments=3
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def quad(x,y,z,w,h):return [(x+dx,y+dy,z) for dx,dy in [(-w/2,h/2),(w/2,h/2),(w/2,-h/2),(-w/2,-h/2)]]
def shot(name,eye,aim,lens,plane=None,focus=8):
    c.location=eye;c.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    c.data.lens=lens
    c.data.dof.use_dof=bool(focus)
    c.data.dof.focus_distance=(Vector(aim)-Vector(eye)).length
    c.data.dof.aperture_fstop=focus or 8
    bpy.context.view_layer.update()
    if plane:
        points=[world_to_camera_view(s,c,Vector(p)) for p in plane]
        (out/(name+'.json')).write_text(json.dumps([(x*1080,(1-y)*1920) for x,y,z in points]))
    s.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)

if os.getenv('CLUB'):
    shot('salon',(-.48,1.63,1.34),(.06,6.35,1.94),38,focus=4)
    shot('glass',(-.19,-.45,1.062),(-.243,-.028,.813),80,focus=6)
    shot('sofa',(-.44,.645,.87),(-1.16,2.7,.793),56,focus=3.4)
    shot('ledger',(-.046,-.49,1.65),(-.033,-.047,.762),57,focus=12)
    # 2012 slider-free smartphone. The screen is tracked from its four 3D corners.
    x,y=.022,-.032
    box((x,y,.768),(.078,.149,.014),silver,.006)
    box((x,y,.773),(.0765,.147,.008),ink,.004)
    box((x,y,.777),(.067,.111,.001),ink,.0004)
    box((x,y+.065,.7772),(.017,.002,.001),silver,.00045)
    cyl(x-.017,y+.065,.777,.002,.00065,silver)
    cyl(x,y-.064,.777,.006,.00055,silver);cyl(x,y-.064,.7775,.0054,.0002,ink)
    for i in [0,1]:box((x-.039,y+.024+.016*i,.769),(.002,.012,.003),silver,.0007)
    shot('phone3d',(-.042,-.223,.988),(.022,-.031,.777),56,quad(x,y,.778,.067,.111),0)
else:
    for o in list(s.objects):
        if o.name.startswith(('VOODOO • plan','Rocks','Old fashioned','Desk / Ivory')):o.hide_render=True
        if o.parent and 'Old fashioned' in o.parent.name:o.hide_render=True
    blot=mat('Green hide','163332',0,.56)
    cream=mat('Heavy paper','fff6e2',0,.71)
    hide=mat('Folder','5a251c',0,.45)
    box((0,-.045,.76),(.582,.44,.006),blot,.003)
    for j in [-1,1]:
        box((j*.282,-.045,.763),(.001,.42,.001),gold,.0003)
        box((0,-.045+j*.211,.763),(.565,.001,.001),gold,.0003)
    box((-.02,-.04,.767),(.269,.338,.008),hide,.003)
    for j in range(6):
        box((-.02,-.04,.771+j*.0006),(.233,.304,.0006),cream,.00012,.024*math.sin(13*j))
    box((-.02,-.04,.775),(.233,.304,.001),cream,.00026)
    for xx in [-.079,.039]:
        box((xx,.106,.779),(.016,.017,.007),gold,.002)
    box((-.02,.11,.785),(.143,.012,.008),gold,.002)
    box((-.02,.106,.786),(.129,.01,.006),ink,.001)
    for i in range(5):box((-.142,.001-i*.021,.774),(.014,.009,.006),gold,.001)
    for z,r,h,m in [(.763,.037,.006,ink),(.769,.037,.005,gold),(.774,.033,.005,ink),(.779,.028,.009,gold),(.788,.013,.024,gold),(.812,.016,.004,ink),(.815,.014,.006,gold)]:
        cyl(.171,.066,z,r,h,m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=.027,location=(.171,.066,.843))
    stamp=bpy.context.object;stamp.scale.z=1.28;stamp.data.materials.append(bpy.data.materials['Rosewood satin'])
    bpy.ops.object.shade_smooth()
    for i in range(4):box((.138,-.103,.769+i*.002),(.012,.147,.002),ink if i<3 else gold,.001,-.15)
    shot('folder',(.071,-.326,1.378),(-.018,-.028,.78),39,quad(-.02,-.04,.776,.231,.302),0)
    shot('seal',(.09,-.436,1.19),(.018,-.069,.781),43,quad(-.02,-.04,.776,.231,.302),0)
