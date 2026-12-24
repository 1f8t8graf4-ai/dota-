def color(m,h):
 m.diffuse_color=rgb(h);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=rgb(h)
color(skin,sel('c58b73','d28c65','e1a877'));color(skin2,sel('a66350','99492e','ac592e'))
color(navy,sel('253241','1b2b3d','203a48'));color(tie,sel('743842','a23824','bc4328'))
color(fold,sel('7f4338','753728','753923'))
deep=material('Ink','1f1c29',.9)
skinshine=material('Top plane',sel('dea78a','f6b787','fbd5ac'))
skyshine=material('Edge light','c6e0e9')
def clock01(i,a,b):
 x=min(1,max(0,(i-a)/(b-a)))
 return x*x*(3-2*x)
def pulse(f,a,b,c):return clock01(f,a,b)*(1-clock01(f,b,c))
def kf(o,prop,i):o.keyframe_insert(data_path=prop,frame=i)
def angles(o,a,i):
 o.rotation_euler=a;kf(o,'rotation_euler',i)
def move(o,p,i):
 o.location=p;kf(o,'location',i)
def size(o,p,i):
 o.scale=p;kf(o,'scale',i)
scene.render.fps=30;scene.frame_start=1;scene.frame_end=120
scene.view_settings.view_transform='Standard';scene.view_settings.look='None'
scene.cycles.max_bounces=0;scene.cycles.pixel_filter_type='BOX';scene.cycles.use_denoising=False;scene.cycles.use_adaptive_sampling=False
scene.render.use_persistent_data=True
scene.render.image_settings.compression=11
scene.cycles.samples=1
