# characters/silhouette.py — проверка из гайда ChatGPT: без волос, цвета кожи и одежды герои должны различаться
# силуэтом головы и профилем. WHO=boss (шеф ChatGPT из face.py как есть) или имя героя.
import os
style='A';A=True;B=False;C=False
def sel(x,y,z):return x
def readscript(name):exec(compile(open(name+'.py').read(),name+'.py','exec'),globals())
readscript('base');readscript('visual')
WHO=os.getenv('WHO','vadim')
if WHO=='boss':
 readscript('face')
else:
 readscript('characters/'+WHO);HERO['hair']=None
 for m in ['characters/expressions','characters/materials','characters/common']:readscript(m)
head.rotation_euler=(0,0,0)
clay=material('Clay','b9b3aa',.6)
for o in list(bpy.data.objects):
 if o.type in ('MESH','CURVE'):
  if o.name.startswith(('Hairline','Temple','Comb')):o.hide_render=True;continue
  o.data.materials.clear();o.data.materials.append(clay)
hands=[joint('nohand0',(0,0,-9)),joint('nohand1',(0,0,-9))];folio=joint('nofolio',(0,0,-9));deed=None;mat=None;leath=None
readscript('shading')
w=bpy.data.worlds.new('bg');scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.045,.05,.06,1)
scene.render.resolution_x=int(os.getenv('W','540'));scene.render.resolution_y=scene.render.resolution_x*16//9
scene.cycles.samples=int(os.getenv('S','12'))
for v,pos,tg in [('front',(0,-1.2,1.3),(0,0,1.3)),('side',(1.2,-.025,1.3),(0,-.025,1.3))]:
 d=bpy.data.cameras.new(v);d.type='ORTHO';d.ortho_scale=.5;d.sensor_fit='VERTICAL'
 c=put(v,d,pos,rot=(V(tg)-V(pos)).to_track_quat('-Z','Y'))
 render(c,'_'+WHO+'_'+v)
