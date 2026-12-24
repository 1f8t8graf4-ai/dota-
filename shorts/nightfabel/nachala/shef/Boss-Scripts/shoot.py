def setup(v):
 scene.render.resolution_x=v;scene.render.resolution_y=v*16//9
def single(camera,number):
 scene.frame_set(number)
 render(camera,style+str(number)+('p' if camera is close else ''))
if os.getenv('SAVE'):
 scene.frame_set(82)
 for space in bpy.context.screen.areas:
  if space.type=='VIEW_3D':
   space.spaces.active.region_3d.view_perspective='CAMERA';space.spaces.active.overlay.show_overlays=False
   space.spaces.active.shading.color_type='MATERIAL'
 bpy.ops.file.pack_all()
 setup(1080)
 scene.cycles.samples=3;scene.render.filepath='//frames/'+style+'-'
 bpy.ops.wm.save_as_mainfile(filepath=str(root/('Boss-'+style+'.blend')),compress=True)
setup(int(os.getenv('W','450')))
scene.cycles.samples=int(os.getenv("S","1"))
for n in os.getenv('N','81').split(','):
 if n.endswith('p'):single(close,int(n[:-1]))
 elif n:single(cam,int(n))
