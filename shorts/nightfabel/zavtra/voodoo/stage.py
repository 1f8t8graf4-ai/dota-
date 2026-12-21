"""Blender | install the editable 2.5D performance in the real set.
Run after hall.py and misha.py. No baked photo or camera-locked backdrop.
"""
import bpy,sys,os
from pathlib import Path
from mathutils import Vector
from math import radians
out=Path(sys.argv[sys.argv.index('--')+1])
s=bpy.context.scene
cam=s.camera
controls=bpy.data.objects.new('MISHA • controls',None)
s.collection.objects.link(controls)
controls.empty_display_type='CIRCLE'
s.cycles.samples=18
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=1.45
cam.data.dof.aperture_fstop=3.8
controls.empty_display_size=.055
controls['face']=0
controls['lift']=0.
controls.id_properties_ui('face').update(min=0,max=3,description='0 offer   1 blink   2 look right   3 squint')
controls.id_properties_ui('lift').update(min=0.,max=1.,description='Raise the index finger from the club plan')
def driver(channel,key,prop,expr,index=None):
    f=channel.driver_add(key) if index is None else channel.driver_add(key,index)
    d=f.driver
    var=d.variables.new();var.name='v';var.type='SINGLE_PROP'
    var.targets[0].id=controls;var.targets[0].data_path='["'+prop+'"]'
    d.expression=expr
def world(x,y,dist):
    d=Vector(((x-540)/1600,(960-y)/1600,-1))
    return cam.matrix_world@(d*dist)
def material(name,files):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    nd=m.node_tree.nodes;nd.clear()
    link=m.node_tree.links.new
    def N(t,x,y):
        a=nd.new('ShaderNode'+t);a.location=(x,y);return a
    for j,f in enumerate(files):
        im=N('TexImage',-1250,-j*335)
        im.image=bpy.data.images.load(str(out/f))
        if j==0:
            rgb,alpha=im.outputs[0],im.outputs[1]
        else:
            m0=N('MixRGB',-930+202*j,90-j*150)
            link(rgb,m0.inputs[1]);link(im.outputs[0],m0.inputs[2])
            driver(m0.inputs[0],'default_value','face',f'v=={j}')
            rgb=m0.outputs[0]
    glow=N('Emission',0,230);link(rgb,glow.inputs[0]);glow.inputs[1].default_value=1.02
    transparent=N('BsdfTransparent',0,40)
    mix=N('MixShader',230,160)
    link(alpha,mix.inputs[0]);link(transparent.outputs[0],mix.inputs[1]);link(glow.outputs[0],mix.inputs[2])
    link(mix.outputs[0],N('OutputMaterial',440,160).inputs[0])
    m.cycles.emission_sampling='NONE'
    return m

def layer(name,files,bounds,origin):
    x0,x1,steps=bounds
    vs=[];fs=[];uv=[]
    # Linear screen coordinates need inverse depth subdivision to prevent
    # perspective shear across each long triangle near the tabletop.
    rows=[]
    for (a,u),(b,v) in zip(steps,steps[1:]):
        for y in range(a,b,3):
            t=(y-a)/(b-a)
            rows.append((y,1/((1-t)/u+t/v)))
    rows.append(steps[-1])
    for j,(y,d) in enumerate(rows):
        for x in (x0,x1):
            vs.append(tuple(world(x,y,d)-origin))
            uv.append((x/x1 if x1==1240 else x/1080,1-y/1920))
        if j:fs.append((j*2-2,j*2,j*2+1,j*2-1))
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vs,[],fs);mesh.update()
    tex=mesh.uv_layers.new()
    for loop in mesh.loops:tex.data[loop.index].uv=uv[loop.vertex_index]
    obj=bpy.data.objects.new(name,mesh);s.collection.objects.link(obj)
    obj.location=origin;mesh.materials.append(material(name,files))
    obj.parent=controls
    return obj

layer('01 • torso and resting hand',['shirt.png'],(149,1240,[
    (795,1.66),(1050,1.62),(1240,1.52),(1330,1.46),(1380,1.421),(1420,1.372),(1460,1.29),(1514,1.215),(1535,1.18)]),world(655,1080,1.62))
layer('02 • expression',[f'face{i}.png' for i in range(4)],(440,868,[(460,1.56),(952,1.59)]),world(655,809,1.58))
arm=layer('03 • watch and pointing hand',['arm.png'],(320,800,[(1230,1.38),(1364,1.32),(1450,1.224),(1510,1.174),(1565,1.14),(1610,1.055)]),world(450,1364,1.32))
driver(arm,'rotation_euler','lift','v * -0.164',1)
bpy.context.view_layer.objects.active=controls
controls.select_set(True)
s.render.filepath='//Voodoo-stage.png'
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        sp=area.spaces.active
        sp.region_3d.view_perspective='CAMERA'
        sp.shading.type='MATERIAL'
        sp.shading.color_type='TEXTURE'
        sp.overlay.show_overlays=False
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Voodoo-Stage.blend'))
if os.getenv('NF_CHECK'):
    s.render.resolution_percentage=35;s.cycles.samples=4
    for pose in [0,1]:
        controls['lift']=float(pose);controls['face']=pose
        cam.location.x+=pose*.03
        controls.update_tag();bpy.context.view_layer.update()
        print('CHECK',pose,arm.rotation_euler.y)
        s.render.filepath=str(out/f'check{pose}.png')
        bpy.ops.render.render(write_still=True)
