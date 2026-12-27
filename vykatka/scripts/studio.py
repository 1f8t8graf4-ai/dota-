"""Render transparent catalogue photos from the procedural Three.js meshes using Cycles."""
import math,sys,os,json,gzip,base64,bpy,tempfile
from mathutils import Vector
src,dst,angle,pitch,res,samples=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=int(samples)
sc.cycles.use_denoising=False
sc.cycles.max_bounces=4
sc.render.resolution_x=int(res)
sc.render.resolution_y=int(int(res)*.645)
sc.render.resolution_percentage=100
sc.render.film_transparent=True
sc.render.image_settings.file_format='WEBP'
sc.render.image_settings.quality=95
sc.render.image_settings.color_mode='RGBA'
sc.render.filepath=dst
sc.world=bpy.data.worlds.new('Studio');sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.51,.57,.67,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.55
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=.42
def obj(name,data):
 o=bpy.data.objects.new(name,data);sc.collection.objects.link(o);return o
def aim(o,pos,target=(0,0,0)):
 o.location=pos;o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
for pos,power,size,col in [((-6,-6,12),2350,8,(1,.951,.857)),((5,5,8),3300,6,(.905,.966,1)),((-6,6,3),1330,5,(.823,.91,1)),((6,-3,1),250,8,(1,.946,.89))]:
 l=bpy.data.lights.new('Softbox','AREA');l.energy=power;l.size=size;l.color=col
 aim(obj('Softbox',l),pos)
a,b=map(float,[angle,pitch]);toward=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b)))
cam=bpy.data.cameras.new('Studio');cam.type='ORTHO'
sc.camera=obj('Camera',cam);aim(sc.camera,toward*36)
rot=sc.camera.rotation_euler.to_matrix().inverted()
allpos=[]
for j,r in enumerate(json.load(gzip.open(src))):
 mesh=bpy.data.meshes.new(str(j))
 mesh.from_pydata(r['v'],[],r['i']);mesh.update()
 ob=obj('Element',mesh)
 mesh.polygons.foreach_set('use_smooth',[True]*len(mesh.polygons))
 mesh.normals_split_custom_set_from_vertices(r['n'])
 allpos.extend(rot@Vector(v) for v in r['v'])
 m=bpy.data.materials.new(name=r['c']);m.use_nodes=True;mesh.materials.append(m)
 tree=m.node_tree;pbs=tree.nodes['Principled BSDF']
 def node(t):return tree.nodes.new('ShaderNode'+t)
 rgb=[(c/255)**2.2 for c in bytes.fromhex(r['c'])]
 pbs.inputs['Base Color'].default_value=rgb+[1]
 pbs.inputs['Metallic'].default_value=.65 if r['spec']>=50 else .21 if sum(rgb)>.04 else .02
 pbs.inputs['Roughness'].default_value=.147 if r['spec']>=95 else .33 if r['spec']>=50 else .52
 if r.get('map'):
  tex=node('TexImage')
  with tempfile.NamedTemporaryFile(suffix='.png') as f:
   f.write(base64.b64decode(r['map']));f.flush()
   tex.image=bpy.data.images.load(f.name);tex.image.pack()
  uv=mesh.uv_layers.new()
  uv.data.foreach_set('uv',[v for i in mesh.loops for v in r['uv'][i.vertex_index]])
  tree.links.new(tex.outputs['Color'],pbs.inputs['Base Color'])
 n=node('TexNoise');n.inputs['Scale'].default_value=83;n.inputs['Detail'].default_value=2
 tree.links.new(node('TexCoord').outputs['Object'],n.inputs['Vector'])
 bump=node('Bump');bump.inputs['Strength'].default_value=.16;bump.inputs['Distance'].default_value=.002
 tree.links.new(n.outputs['Fac'],bump.inputs['Height']);tree.links.new(bump.outputs[0],pbs.inputs['Normal'])
mi=Vector([min(p[k] for p in allpos) for k in range(3)])
ma=Vector([max(p[k] for p in allpos) for k in range(3)])
sc.camera.location+=rot.inverted()@((mi+ma)*.5)
cam.ortho_scale=max(ma.x-mi.x,(ma.y-mi.y)/.645)*1.045
bpy.ops.render.render(write_still=True)
