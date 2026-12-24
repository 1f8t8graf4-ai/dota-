import os,bpy,time
s=bpy.context.scene
v=os.getenv('V')
s.render.resolution_x=1080;s.render.resolution_y=1920;s.cycles.samples=1
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG';s.render.image_settings.compression=19
clock=time.time()
for i in range(1,121):
 s.frame_set(i)
 s.render.filepath=os.path.abspath('hd%s/%03d.png'%(v,i))
 bpy.ops.render.render(write_still=True)
print('WALL',time.time()-clock)
