import os,bpy,math
from mathutils import Vector
s=bpy.context.scene
print('SETTINGS',s.render.fps,s.frame_start,s.frame_end,s.camera.name,s.render.engine,s.cycles.device,s.render.resolution_x,s.render.resolution_y,s.cycles.samples)
print('TEX',[(i.name,i.size[:],bool(i.packed_file)) for i in bpy.data.images])
assert all(im.packed_file for im in bpy.data.images if im.source=='FILE')
hand=bpy.data.objects['R / Offer']
obj=next(x for x in hand.children if x.name.startswith('Anatomy'))
folder=bpy.data.objects['Кредитное дело']
print('FORM',list(obj.data.shape_keys.key_blocks.keys()))
shift=[];res=[]
for f in [39,53,67,68,78,89,99,110,120]:
 s.frame_set(f)
 dg=bpy.context.evaluated_depsgraph_get()
 o=obj.evaluated_get(dg)
 rel=folder.matrix_world.inverted()@o.matrix_world
 a=sorted((rel@p.co for p in o.data.vertices if p.co.y < -12.00),key=lambda p:p.z)
 h=[p.z-.0101 for p in a if abs(p.x)<.12 and abs(p.y)<.17]
 print('POSITION',f,'gap mm',round(min(h)*1000,2) if h else '-', 'nearest mm',tuple(round(x*1000,2) for x in a[0]))
 if 68<=f<=99:shift.append(a[0])
 if 68<=f<=99:res.append(min(h)*1000)
print('DRIFT mm', max((p-shift[0]).length*1000 for p in shift),'CONTACT mm',sum(res)/len(res))
