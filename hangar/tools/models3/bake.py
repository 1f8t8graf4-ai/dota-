# Сборка: наружная часть в один атлас, внутренняя без атласа. Запекаем место, нормаль, узел, материал, тень, кромки.
import sys, time, json, os; from b3 import *; import b3
name=sys.argv[1]; SZ=int(sys.argv[2]); SA=int(sys.argv[3]); O=f'out/{name}/'; os.makedirs(O,exist_ok=True); T0=time.time(); say=lambda *a: print(*a,round(time.time()-T0),flush=True)
reset(); mod=__import__(name); 
mod.build(); INNER=set(getattr(mod,'INNER',())); L=bake_mods()
parts=sorted(set(p for p,_,_ in L)); mats=sorted(set(m for _,m,_ in L)); 
INST=getattr(mod,'INST',{})
def join(items,nm):
    B=bmesh.new(); pid=B.faces.layers.int.new('pid'); mid=B.faces.layers.int.new('mid')
    for p,m,me in items:
        n=len(B.faces); B.from_mesh(me); B.faces.ensure_lookup_table()
        for f in B.faces[n:]: f[pid]=parts.index(p); f[mid]=mats.index(m)
    bmesh.ops.triangulate(B,faces=B.faces[:]); me=bpy.data.meshes.new(nm); B.to_mesh(me); B.free(); o=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(o); return o
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
ex=[q for q in L if q[0] not in INNER]; inn=[q for q in L if q[0] in INNER]
E=join(ex,'ext'); I=join(inn,'inn') if inn else None; say('граней',len(E.data.polygons),len(I.data.polygons) if I else 0)
# грани, которых снаружи не видно, выбрасываем
from mathutils.bvhtree import BVHTree
B=bmesh.new(); B.from_mesh(E.data); B.faces.ensure_lookup_table(); tr=BVHTree.FromBMesh(B); rg=np.random.default_rng(3); D=rg.normal(size=(26,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); D=[Vector(d) for d in D]; kill=[]; keep=set(parts.index(p) for p in getattr(mod,'KEEP',()) if p in parts); pl=B.faces.layers.int['pid']; mg=mats.index('glass') if 'glass' in mats else -1; ml=B.faces.layers.int['mid']
gl=set(f.index for f in B.faces if f[ml]==mg)
for f in B.faces:
    if f[pl] in keep or f[ml]==mg: continue
    n=f.normal; vs=[f.calc_center_median()]+([v.co*.7+f.calc_center_median()*.3 for v in f.verts] if f.calc_area()>4e-4 else []); see=False
    for c in vs:
        for d in D:
            k=d.dot(n)
            if abs(k)<.08: continue
            e=d if k>0 else -d; h=tr.ray_cast(c+n*.0015,e,6)
            if h[0] is None or h[2] in gl: see=True; break
        if see: break
    if not see: kill.append(f)
bmesh.ops.delete(B,geom=kill,context='FACES'); B.to_mesh(E.data); B.free(); say('невидимых',len(kill),'осталось',len(E.data.polygons))
bpy.context.view_layer.objects.active=E; E.select_set(True); E.data.uv_layers.new(name='uv')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(58),island_margin=.0012,area_weight=.3,correct_aspect=True,scale_to_bounds=False); 
bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True,margin=.0011,shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); say('развёртка')
def dump(o,fn,uv=True):
    me=o.data; n=len(me.polygons); lp=np.empty(n*3,int); me.loops.foreach_get('vertex_index',lp); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[lp]
    nr=np.empty(n*9,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3); U=np.zeros((n*3,2),np.float32)
    if uv: q=np.empty(n*6,np.float32); me.uv_layers[0].data.foreach_get('uv',q); U=q.reshape(-1,2)
    P=np.empty(n,int); me.attributes['pid'].data.foreach_get('value',P); M=np.empty(n,int); me.attributes['mid'].data.foreach_get('value',M); np.savez(O+fn,co=co,nr=nr,uv=U,pid=P,mid=M)
dump(E,'ext.npz'); 
if I: dump(I,'inn.npz',False)
json.dump(dict(parts=parts,mats=mats,inst=INST),open(O+'ids.json','w')); say('геометрия')
a=E.data.attributes.new('idc','FLOAT_VECTOR','FACE'); q=np.empty(len(E.data.polygons)*3,np.float32); P=np.empty(len(E.data.polygons),int); E.data.attributes['pid'].data.foreach_get('value',P); M=P.copy(); E.data.attributes['mid'].data.foreach_get('value',M); q[0::3]=P; q[1::3]=M; q[2::3]=1; a.data.foreach_set('vector',q)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','4')); s.cycles.use_denoising=False
m=bpy.data.materials.new('b'); m.use_nodes=True; N=m.node_tree; N.nodes.clear(); out=N.nodes.new('ShaderNodeOutputMaterial'); em=N.nodes.new('ShaderNodeEmission'); N.links.new(em.outputs[0],out.inputs[0]); geo=N.nodes.new('ShaderNodeNewGeometry'); at=N.nodes.new('ShaderNodeAttribute'); at.attribute_name='idc'; E.data.materials.clear(); E.data.materials.append(m); 
for f in E.data.polygons: f.material_index=0
def bake(nm,sz,sp,src=None,typ='EMIT'):
    im=bpy.data.images.new(nm,sz,sz,float_buffer=True,alpha=True); im.colorspace_settings.name='Non-Color'; t=N.nodes.new('ShaderNodeTexImage'); t.image=im; N.nodes.active=t
    if src is not None: N.links.new(src,em.inputs[0])
    s.cycles.samples=sp; s.render.bake.margin=max(4,sz//512); s.render.bake.margin_type='EXTEND'; s.render.bake.use_clear=True; bpy.ops.object.bake(type=typ,margin=s.render.bake.margin)
    a=np.empty(sz*sz*4,np.float32); im.pixels.foreach_get(a); np.save(O+nm+'.npy',a.reshape(sz,sz,4)[...,:3].astype(np.float32)); bpy.data.images.remove(im); N.nodes.remove(t); say(nm)
bake('pos',SZ,1,geo.outputs['Position']); bake('nor',SZ,1,geo.outputs['Normal']); bake('ids',SZ,1,at.outputs['Vector'])
if name in('bmp1','marder'):
    fl=bpy.data.objects.new('fl',mesh([(-9,-9,0),(16,-9,0),(16,9,0),(-9,9,0)],[(0,1,2,3)])); bpy.context.collection.objects.link(fl)
w=bpy.data.worlds.new('W'); s.world=w; w.light_settings.distance=1.6 if name!='su25' else 2.2
bake('ao',SA,int(sys.argv[4]) if len(sys.argv)>4 else 24,None,'AO')
bv=N.nodes.new('ShaderNodeBevel'); bv.samples=4; bv.inputs['Radius'].default_value=.018; dt=N.nodes.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; N.links.new(bv.outputs[0],dt.inputs[0]); N.links.new(geo.outputs['Normal'],dt.inputs[1]); bake('edge',SA,4,dt.outputs['Value'])
