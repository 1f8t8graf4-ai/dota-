def setup(v):
 scene.render.resolution_x=v;scene.render.resolution_y=v*16//9
def camfor(f):
 best=None
 for mk in sorted(scene.timeline_markers,key=lambda m:m.frame):
  if mk.frame<=f:best=mk.camera
 return best
setup(int(os.getenv('W','450')))
scene.cycles.samples=int(os.getenv("S","1"))
if os.getenv('SAVE'):
 scene.frame_set(30);bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str(root/('Ours-'+style+'.blend')),compress=True)
for n in os.getenv('N','30').split(','):
 if n:
  f=int(n);scene.frame_set(f);render(camfor(f),os.getenv('P','q')+str(f))
if os.getenv('SEQ'):
 a,b=map(int,os.getenv('SEQ').split('-'));out=os.getenv('OUT','seq')
 os.makedirs(out,exist_ok=True)
 for f in range(a,b+1):
  scene.frame_set(f);scene.camera=camfor(f)
  scene.cycles.samples=int(os.getenv('SB','32')) if scene.camera.name.startswith('Б') else int(os.getenv('S','16'))
  scene.render.filepath=os.path.abspath(out+'/%03d.png'%f);bpy.ops.render.render(write_still=True)
if os.getenv('TESTS'):
 import time
 fr=int(os.getenv('TF','44'));scene.frame_set(fr);scene.camera=camfor(fr)
 for t in os.getenv('TESTS').split(','):
  s_,sd=map(int,t.split(':'));scene.cycles.samples=s_;scene.cycles.seed=sd
  scene.render.filepath=os.path.abspath('st/f%d_s%d_%d.png'%(fr,s_,sd));t0=time.time()
  bpy.ops.render.render(write_still=True);print('TIME',fr,s_,sd,round(time.time()-t0,2),flush=True)
