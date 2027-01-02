import bpy,math,numpy as np
from mathutils import Vector as V, Matrix as M
def mat(n,c,r=.6,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r
    for a,v in k.items(): b.inputs[a.replace("_"," ")].default_value=v
    return m
def hexc(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
def obj(n,me,m=None,flat=True):
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.clear(); me.materials.append(m)
    for p in me.polygons: p.use_smooth=not flat
    return o
def mesh(n,v,f,m=None,flat=True):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(map(float,x)) for x in v],[],f); me.update(); return obj(n,me,m,flat)
def bake(o,n=None):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg); me.transform(o.matrix_world); return me
def active(o):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o
def area(n,loc,to,size,w,c,sy=None):
    l=bpy.data.lights.new(n,"AREA"); l.energy=w; l.color=c; l.size=size
    if sy: l.shape="RECTANGLE"; l.size_y=sy
    o=bpy.data.objects.new(n,l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat("-Z","Y").to_euler(); return o
def spot(n,loc,to,ang,w,c,r=.05,bl=.5):
    l=bpy.data.lights.new(n,"SPOT"); l.energy=w; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=r
    o=bpy.data.objects.new(n,l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat("-Z","Y").to_euler(); return o
def cam(loc,to,lens,fs=None,foc=None,w=1080,h=1920):
    c=bpy.data.cameras.new("c"); c.lens=lens; c.sensor_fit="VERTICAL"; c.sensor_height=36; o=bpy.data.objects.new("c",c); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat("-Z","Y").to_euler()
    if fs: c.dof.use_dof=True; c.dof.aperture_fstop=fs; c.dof.focus_distance=(V(foc)-V(loc)).length
    s=bpy.context.scene; s.camera=o; s.render.resolution_x=w; s.render.resolution_y=h; return o
def rend(f,pct=40,smp=24,exp=0,look="AgX - Medium High Contrast"):
    s=bpy.context.scene; s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.samples=smp; s.cycles.use_denoising=True; s.cycles.denoiser="OPENIMAGEDENOISE"
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02; s.cycles.max_bounces=8; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.sample_clamp_indirect=4
    s.render.resolution_percentage=pct; s.view_settings.view_transform="AgX"; s.view_settings.look=look; s.view_settings.exposure=exp
    s.render.image_settings.file_format="PNG"; s.render.filepath=__import__("os").path.abspath(f); bpy.ops.render.render(write_still=True)
