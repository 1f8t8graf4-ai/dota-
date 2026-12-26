# Стоянка: бетон, горизонт, физическое небо. Ракурс под рендеры самолётов из игры: камера на уровне крыла.
import bpy,sys,math,random
name,W,H,S=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
random.seed(7); C=bpy.context; bpy.ops.wm.read_factory_settings(use_empty=True); sc=C.scene
P={ # высота солнца, азимут, сила, пыль, тип
 'dawn':dict(el=4.5,az=-38,st=.16,dust=2.6,air=1.3,oz=2.2,ground='concrete',far='hills',exp=.0),
 'desert':dict(el=13,az=-52,st=.105,dust=4.2,air=1.0,oz=1.0,ground='desert',far='dunes',exp=.0),
 'noon':dict(el=34,az=-60,st=.075,dust=.9,air=1.0,oz=1.4,ground='concrete',far='forest',exp=.0),
 'night':dict(el=-2.6,az=-20,st=.42,dust=1.2,air=1.4,oz=4.0,ground='wet',far='hangars',exp=.2),
 'deck':dict(el=9,az=-44,st=.13,dust=1.4,air=1.1,oz=1.8,ground='deck',far='sea',exp=.0)}[name]
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.use_adaptive_sampling=True; sc.cycles.max_bounces=5; sc.render.threads_mode='AUTO'
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=P['exp']
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; sky=nt.nodes.new('ShaderNodeTexSky'); sky.sky_type='NISHITA'; sky.sun_elevation=math.radians(P['el']); sky.sun_rotation=math.radians(P['az']); sky.air_density=P['air']; sky.dust_density=P['dust']; sky.ozone_density=P['oz']; sky.altitude=120; sky.sun_disc=name!='night'; sky.sun_size=math.radians(1.1); bg.inputs[1].default_value=P['st']
# облака: тонкая пелена поверх неба
tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sep.inputs[0]); m1=nt.nodes.new('ShaderNodeMath'); m1.operation='ADD'; m1.inputs[1].default_value=.12; nt.links.new(sep.outputs[2],m1.inputs[0]); dv=[]
for i in(0,1):
    d=nt.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; nt.links.new(sep.outputs[i],d.inputs[0]); nt.links.new(m1.outputs[0],d.inputs[1]); dv.append(d)
cmb=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(dv[0].outputs[0],cmb.inputs[0]); nt.links.new(dv[1].outputs[0],cmb.inputs[1])
ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.15; ns.inputs['Detail'].default_value=9; ns.inputs['Roughness'].default_value=.58; ns.inputs['Distortion'].default_value=.5; nt.links.new(cmb.outputs[0],ns.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.47 if name!='desert' else .6; cr.color_ramp.elements[1].position=.78; nt.links.new(ns.outputs['Fac'],cr.inputs[0])
mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mul=nt.nodes.new('ShaderNodeMix'); mul.data_type='RGBA'; mul.blend_type='MULTIPLY'; mul.inputs[0].default_value=1; nt.links.new(sky.outputs[0],mul.inputs[6]); mul.inputs[7].default_value=(1.9,1.65,1.5,1) if name in('dawn','deck') else (1.5,1.5,1.5,1); f=nt.nodes.new('ShaderNodeMath'); f.operation='MULTIPLY'; f.inputs[1].default_value=.75; nt.links.new(cr.outputs[0],f.inputs[0]); nt.links.new(f.outputs[0],mx.inputs[0]); nt.links.new(sky.outputs[0],mx.inputs[6]); nt.links.new(mul.outputs[2],mx.inputs[7]); nt.links.new(mx.outputs[2],bg.inputs[0])
def mat(n,fn):
    m=bpy.data.materials.new(n); m.use_nodes=True; fn(m.node_tree,m.node_tree.nodes['Principled BSDF']); return m
def noise(t,sc_,det=8,rough=.6,vec=None):
    x=t.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc_; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rough
    if vec: t.links.new(vec,x.inputs['Vector'])
    return x
def ramp(t,src,a,b,ca,cb):
    r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=b; r.color_ramp.elements[0].color=(*ca,1); r.color_ramp.elements[1].color=(*cb,1); t.links.new(src,r.inputs[0]); return r
def ground(t,b):
    g=t.nodes.new('ShaderNodeNewGeometry'); pos=g.outputs['Position']; k=P['ground']
    base={'concrete':((.24,.235,.225),(.40,.39,.37)),'wet':((.07,.075,.08),(.16,.165,.17)),'desert':((.34,.27,.19),(.52,.43,.31)),'deck':((.11,.115,.12),(.20,.205,.21))}[k]
    n1=noise(t,.09,10,.65,pos); n2=noise(t,3.2,8,.7,pos); r1=ramp(t,n1.outputs[0],.32,.68,*base); mm=t.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='OVERLAY'; mm.inputs[0].default_value=.55; t.links.new(r1.outputs[0],mm.inputs[6]); r2=ramp(t,n2.outputs[0],.3,.72,(.28,.28,.28),(.72,.72,.72)); t.links.new(r2.outputs[0],mm.inputs[7]); col=mm.outputs[2]
    # швы плит
    s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(pos,s.inputs[0]); L=[]
    for i,step in((0,6.),(1,6.)):
        a=t.nodes.new('ShaderNodeMath'); a.operation='PINGPONG'; a.inputs[1].default_value=step/2; t.links.new(s.outputs[i],a.inputs[0]); c=t.nodes.new('ShaderNodeMath'); c.operation='LESS_THAN'; c.inputs[1].default_value=.03; t.links.new(a.outputs[0],c.inputs[0]); L.append(c)
    mxx=t.nodes.new('ShaderNodeMath'); mxx.operation='MAXIMUM'; t.links.new(L[0].outputs[0],mxx.inputs[0]); t.links.new(L[1].outputs[0],mxx.inputs[1]); dk=t.nodes.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs[7].default_value=(.32,.31,.30,1); sf=t.nodes.new('ShaderNodeMath'); sf.operation='MULTIPLY'; sf.inputs[1].default_value=.0 if k=='desert' else .8; t.links.new(mxx.outputs[0],sf.inputs[0]); t.links.new(sf.outputs[0],dk.inputs[0]); t.links.new(col,dk.inputs[6]); col=dk.outputs[2]
    # жёлтая рулёжная линия
    ln=t.nodes.new('ShaderNodeMath'); ln.operation='SUBTRACT'; ln.inputs[1].default_value=-7.5; mxy=t.nodes.new('ShaderNodeMath'); mxy.operation='MULTIPLY_ADD'; mxy.inputs[1].default_value=.42; t.links.new(s.outputs[0],mxy.inputs[0]); t.links.new(s.outputs[1],mxy.inputs[2]); t.links.new(mxy.outputs[0],ln.inputs[0]); ab=t.nodes.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; t.links.new(ln.outputs[0],ab.inputs[0]); lt=t.nodes.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.11; t.links.new(ab.outputs[0],lt.inputs[0]); wr=ramp(t,n2.outputs[0],.38,.5,(0,0,0),(1,1,1)); lm=t.nodes.new('ShaderNodeMath'); lm.operation='MULTIPLY'; t.links.new(lt.outputs[0],lm.inputs[0]); t.links.new(wr.outputs[0],lm.inputs[1]); ym=t.nodes.new('ShaderNodeMix'); ym.data_type='RGBA'; ym.inputs[7].default_value=(.62,.40,.05,1) if k!='deck' else (.62,.62,.6,1); lk=t.nodes.new('ShaderNodeMath'); lk.operation='MULTIPLY'; lk.inputs[1].default_value=.85 if k!='desert' else .5; t.links.new(lm.outputs[0],lk.inputs[0]); t.links.new(lk.outputs[0],ym.inputs[0]); t.links.new(col,ym.inputs[6]); col=ym.outputs[2]
    t.links.new(col,b.inputs['Base Color'])
    rr={'concrete':(.42,.78),'wet':(.03,.42),'desert':(.8,.95),'deck':(.16,.5)}[k]; pn=noise(t,.16,6,.55,pos); r3=ramp(t,pn.outputs[0],.42,.60,(rr[0],)*3,(rr[1],)*3); t.links.new(r3.outputs[0],b.inputs['Roughness'])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12 if k in('wet','deck') else .35; bp.inputs['Distance'].default_value=.02; t.links.new(n2.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=1400 if P['far']!='sea' else 90,location=(0,0,0)); gp=C.object; gp.data.materials.append(mat('g',ground))
def flat(c,r=.9): 
    def f(t,b): b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    return f
import mathutils
from mathutils import noise as N
def ridge(y0,amp,scale,col,seed,xs=2600,base=0,sharp=1.0):
    n=420; vs=[];fs=[]
    for i in range(n):
        x=(i/(n-1)-.5)*xs; h=base+amp*(abs(N.fractal(mathutils.Vector((x*scale+seed,seed*2.1,0)),.9,2.1,7))*sharp+.25)
        vs+=[(x,y0,-6),(x,y0+h*1.5,h)]
        if i: a=2*i; fs.append((a-2,a,a+1,a-1))
    me=bpy.data.meshes.new('r'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('r',me); sc.collection.objects.link(o); me.materials.append(mat('r%d'%seed,flat(col))); return o
if P['far']=='hills': ridge(1500,95,.0016,(.05,.065,.085),3); ridge(1000,38,.0026,(.035,.045,.05),9); ridge(690,17,.012,(.02,.03,.022),5,1800)
if P['far']=='forest': ridge(1700,120,.0015,(.13,.17,.22),4); ridge(1100,40,.0026,(.06,.085,.085),6,2400); ridge(640,5,.012,(.03,.045,.028),8,1600,5,.6)
if P['far']=='dunes': ridge(1800,120,.0017,(.24,.17,.12),3,3000,0,1.2); ridge(1000,26,.0026,(.30,.22,.15),7); ridge(650,10,.006,(.36,.27,.18),2,1700)
if P['far']=='hangars': ridge(1000,50,.0034,(.012,.016,.022),9)
if P['far']=='sea':
    def sea(t,b):
        g=t.nodes.new('ShaderNodeNewGeometry'); b.inputs['Base Color'].default_value=(.008,.03,.05,1); b.inputs['Roughness'].default_value=.08; a=noise(t,.05,10,.65,g.outputs['Position']); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=2.4; t.links.new(a.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=16000,location=(0,0,-18)); C.object.data.materials.append(mat('sea',sea))
    for x in range(-44,45,4):
        bpy.ops.mesh.primitive_cylinder_add(radius=.04,depth=1.1,location=(x,44.6,.55)); C.object.data.materials.append(mat('st%d'%x,flat((.12,.12,.12),.5)))
    for z in(.5,1.05):
        bpy.ops.mesh.primitive_cylinder_add(radius=.025,depth=90,location=(0,44.6,z),rotation=(0,math.pi/2,0)); C.object.data.materials.append(mat('rl%d'%(z*100),flat((.12,.12,.12),.5)))
# ангары-арки вдалеке и мачты
if P['far'] in('hills','hangars','forest','dunes'):
    hm=mat('hang',flat((.02,.024,.026) if name!='desert' else (.06,.045,.035),.7)); dm=mat('door',flat((.06,.07,.08),.5))
    for i,x in enumerate((-250,-200,-150,150,206,262) if name!='night' else (-190,-128,-66,84,146,208)):
        y=330 if name!='night' else 210; bpy.ops.mesh.primitive_cylinder_add(radius=20,depth=46,vertices=48,location=(x,y+20,0),rotation=(math.pi/2,0,0)); o=C.object; o.scale=(1.0,.46,1); o.data.materials.append(hm); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y-3.3,4.2)); d=C.object; d.scale=(27,.4,8.4); d.data.materials.append(dm)
        if name=='night':
            def em(t,b): b.inputs['Emission Color'].default_value=(1,.72,.42,1); b.inputs['Emission Strength'].default_value=.55
            if i in(9,): d.data.materials.clear(); d.data.materials.append(mat('em%d'%i,em))
if name=='night':
    for x,y in((-62,120),(62,120),(-120,160),(120,160),(0,150)):
        bpy.ops.mesh.primitive_cylinder_add(radius=.22,depth=21,location=(x,y,10.5)); C.object.data.materials.append(mat('m%d%d'%(x,y),flat((.08,.08,.09),.5)))
        def em2(t,b): b.inputs['Emission Color'].default_value=(1,.86,.66,1); b.inputs['Emission Strength'].default_value=16
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y-.4,21)); q=C.object; q.scale=(3.4,.25,.8); q.data.materials.append(mat('l%d%d'%(x,y),em2))
        l=bpy.data.lights.new('s','SPOT'); l.energy=30000; l.spot_size=1.5; l.color=(1,.84,.62); l.shadow_soft_size=1.2; lo=bpy.data.objects.new('s',l); lo.location=(x,y-1,21); lo.rotation_euler=(math.radians(62),0,math.atan2(-x,-(y-10))+math.pi if False else math.radians(180)); d=mathutils.Vector((x*.15,4,0))-mathutils.Vector((x,y,21)); lo.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(lo)
    a=bpy.data.lights.new('k','AREA'); a.energy=3000; a.size=16; a.color=(.72,.82,1); ao=bpy.data.objects.new('k',a); ao.location=(-6,-14,15); ao.rotation_euler=(mathutils.Vector((0,6,0))-ao.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(ao)
else:
    # лёгкая воздушная дымка
    pass
cam=bpy.data.cameras.new('c'); cam.lens=34; cam.clip_end=20000; co=bpy.data.objects.new('c',cam); co.location=(0,-17,2.55); co.rotation_euler=(math.radians(90.0),0,0); cam.shift_y=.045; sc.collection.objects.link(co); sc.camera=co
sc.render.image_settings.file_format='PNG'; sc.render.filepath=f'/tmp/claude-0/s/453823779606/scratchpad/bl/{name}_{W}.png'; bpy.ops.render.render(write_still=True)
