import bpy,math,sys,os,random,mathutils,time
from math import *
from mathutils import Vector as V, Euler,Quaternion,Matrix
from random import uniform as un,choice as pick
import numpy as np
from pathlib import Path
random.seed(88)
PI=pi
root=Path.cwd()
scene=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=int(os.getenv("S","6"));scene.cycles.use_denoising=False;scene.cycles.use_adaptive_sampling=False
scene.cycles.max_bounces=4;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=3;scene.cycles.transparent_max_bounces=4
scene.cycles.sample_clamp_indirect=4
scene.cycles.blur_glossy=1.0;scene.cycles.use_light_tree=False
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=0
scene.render.resolution_percentage=100
scene.render.resolution_x=int(os.getenv('W','360'));scene.render.resolution_y=scene.render.resolution_x*16//9
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
def rgb(h):
 if type(h)!=str:return h
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,)
def material(n,col,rough=.52,metal=0,emit=0):
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=rgb(col);p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=rgb(col)
 p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if emit:p.inputs['Emission Color'].default_value=rgb(col);p.inputs['Emission Strength'].default_value=emit
 return m
def texture(m,fn):
 nt=m.node_tree;tex=nt.nodes.new("ShaderNodeTexImage");tex.image=bpy.data.images.load(str(root/fn),check_existing=True)
 nt.links.new(tex.outputs['Color'],nt.nodes['Principled BSDF'].inputs['Base Color']);return tex
def grain(m,c1,c2,sc,detail=3,bump=0):
 nt=m.node_tree;N=nt.nodes;L=nt.links;p=N['Principled BSDF'];uv=N.new('ShaderNodeTexCoord');vec=N.new('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=sc
 L.new(uv.outputs['Generated'],vec.inputs[0]);noise=N.new('ShaderNodeTexNoise');L.new(vec.outputs[0],noise.inputs[0]);noise.inputs['Scale'].default_value=1;noise.inputs['Detail'].default_value=detail;noise.inputs['Roughness'].default_value=.6
 r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.24;r.color_ramp.elements[0].color=rgb(c1);r.color_ramp.elements[1].position=.77;r.color_ramp.elements[1].color=rgb(c2)
 L.new(noise.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
 if bump:
  node=N.new('ShaderNodeBump');node.inputs['Strength'].default_value=.25;node.inputs['Distance'].default_value=bump;L.new(noise.outputs['Fac'],node.inputs['Height']);L.new(node.outputs[0],p.inputs['Normal'])
 return m
def put(n,data,pos=(0,0,0),parent=None,rot=None):
 o=bpy.data.objects.new(n,data);scene.collection.objects.link(o);o.parent=parent;o.location=pos
 if rot is not None:
  if isinstance(rot,Quaternion):o.rotation_mode='QUATERNION';o.rotation_quaternion=rot
  else:o.rotation_euler=rot
 return o
def joint(n,p=(0,0,0),par=None,r=None,s=1):
 a=put(n,None,p,par,r);a.scale=(s,s,s);a.empty_display_size=.01;return a
def geo(n,verts,faces,m,par=None,pos=(0,0,0),smooth=False,rot=None):
 d=bpy.data.meshes.new(n);d.from_pydata(verts,[],faces);d.update()
 if m:d.materials.append(m)
 if smooth:d.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
 return put(n,d,pos,par,rot)
def bevel(o,b=0,k=3):
 if b:
  mod=o.modifiers.new('Edges','BEVEL');mod.width=b;mod.segments=k;mod.harden_normals=True
 return o
def box(n,p,dim,m,b=0,par=None,r=None):
 x,y,z=[a/2 for a in dim]
 return bevel(geo(n,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,par,p,False,r),b,4)
def grid(n,f,nu,nv,m,par=None,rev=False,smooth=True,closed=False):
 count=nu if closed else nu+1
 v=[f(i/nu,j/nv) for j in range(nv+1) for i in range(count)];q=[]
 for j in range(nv):
  for i in range(nu):
   a=j*count+i;b=j*count+(i+1)%count;l=(a,b,b+count,a+count);q.append(l[::-1] if rev else l)
 return geo(n,v,q,m,par,smooth=smooth)
def lathe(n,p,rings,m,par=None,rot=None,N=40):
 verts=[];faces=[]
 for z,r in rings:
  for i in range(N):a=i*2*pi/N;verts.append((r*cos(a),r*sin(a),z))
 for j in range(len(rings)-1):
  for i in range(N):
   a=N*j+i;b=N*j+(i+1)%N;faces.append((a,b,b+N,a+N))
 faces.extend([tuple(reversed(range(N))),tuple(range(len(verts)-N,len(verts)))])
 o=geo(n,verts,faces,m,par,p,True,rot)
 for f in o.data.polygons[-2:]:f.use_smooth=False
 return o
def cyl(n,p,r,h,m,par=None,rot=None,b=0,N=32):
 return bevel(lathe(n,p,[(-h*.5,r),(h*.5,r)],m,par,rot,N),b)
def rod(n,a,b,r,m,par=None,r2=None,N=20):
 v=V(b)-V(a);return lathe(n,a,[(0,r),(v.length,r if r2 is None else r2)],m,par,v.to_track_quat('Z','Y'),N)
balls={}
def orb(n,p,dim,m,par=None,r=None,N=28):
 k=(m,N)
 if k in balls:o=put(n,balls[k],p,par,r)
 else:
  o=grid(n,lambda u,v:(sin(pi*v)*cos(2*pi*u),sin(pi*v)*sin(2*pi*u),-cos(pi*v)),N,N//2,m,par,closed=True)
  balls[k]=o.data;o.location=p
  if r is not None:o.rotation_euler=r
 o.scale=dim
 return o
def curve(n,pts,rad,m,par=None,cyc=False,poly=False,res=5):
 d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.resolution_u=res;d.bevel_depth=rad;d.bevel_resolution=2;d.use_fill_caps=True
 s=d.splines.new('POLY' if poly else 'BEZIER');a=s.points if poly else s.bezier_points;a.add(len(pts)-1)
 for q,p in zip(a,pts):
  if poly:q.co=(*p[:3],1)
  else:q.co=p[:3];q.handle_left_type=q.handle_right_type='AUTO'
  if len(p)>3:q.radius=p[3]
 s.use_cyclic_u=cyc;d.materials.append(m);return put(n,d,parent=par)
def loft(n,prof,m,par=None,N=48,sub=2):
 # z rx ry cy cx
 def f(u,v):
  a=u*2*pi;z,rx,ry,cy,cx=(list(prof[round(v*(len(prof)-1))])+[0,0])[:5]
  return cx+rx*sin(a),cy-ry*cos(a),z
 o=grid(n,f,N,len(prof)-1,m,par,closed=True)
 if sub:
  md=o.modifiers.new('Flow','SUBSURF');md.levels=sub;md.render_levels=sub
 return o
def cloth(n,pts,m,par,b=.0016):
 o=geo(n,pts,[tuple(range(len(pts)))],m,par);d=o.modifiers.new('Fabric','SOLIDIFY');d.thickness=b*2;return bevel(o,b,3)
def light(n,pos,target,col,power,size,kind='AREA',sy=None):
 l=bpy.data.lights.new(n,kind);l.color=rgb(col)[:3];l.energy=power
 if kind=='AREA':
  l.shape='DISK' if sy is None else 'RECTANGLE';l.size=size
  if sy is not None:l.size_y=sy
 if kind=='SUN':l.angle=size
 if kind=='POINT':l.shadow_soft_size=size
 return put(n,l,pos,rot=(V(target)-V(pos)).to_track_quat('-Z','Y'))
def camera(n,pos,target,lens,ap,focus=None,near=.008,roll=0):
 d=bpy.data.cameras.new(n);d.clip_start=near;d.clip_end=4000;d.lens=lens;d.sensor_width=36;d.sensor_fit='VERTICAL';d.sensor_height=36
 d.dof.use_dof=ap>0;d.dof.aperture_fstop=ap or 5;d.dof.aperture_blades=9;d.dof.focus_distance=(V(focus or target)-V(pos)).length
 cam=put(n,d,pos,rot=(V(target)-V(pos)).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll));return cam
def render(cam,n):
 scene.camera=cam;scene.render.filepath=str(root/(os.getenv('P','test')+str(n)+'.png'));bpy.ops.render.render(write_still=True)
world=bpy.data.worlds.new('December');scene.world=world;world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=rgb('c5dcff')
world.node_tree.nodes['Background'].inputs[1].default_value=.48
gold=material('Brushed champagne','d6a461',.27,.85);black=material('Obsidian','141927',.22,.28);white=material('Porcelain','edf2ed',.33)
wood=grain(material('Walnut','573831',.34),'2d1620','98593a',(3,78,10),4,.00032)
brass=material('Antique gold','ad7337',.3,.77)
steel=material('Platinum','c7d1dc',.2,.92)
navy=material('Wool','23334a',.74);tie=material('Oxblood','7e2433',.48)
skin=material('Skin','d68f73',.57);skin2=material('Blush','c47b62',.62);fold=material('Warm shadow','87453b',.65)
def uvquad(n,points,m,par=None,uv=((0,0),(1,0),(1,1),(0,1))):
 q=geo(n,points,[(0,1,2,3)],m,par)
 lay=q.data.uv_layers.new()
 for j,v in enumerate(uv):lay.data[j].uv=v
 return q
def emittex(n,fn,strength):
 m=material(n,'ffffff');nt=m.node_tree;t=texture(m,fn)
 q=nt.nodes.new('ShaderNodeEmission');q.inputs[1].default_value=strength;nt.links.new(t.outputs[0],q.inputs[0]);nt.links.new(q.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
 m.cycles.emission_sampling='NONE';return m
