# Наш кабинет шефа: банк «Мегаполис», Москва-Сити вечером. С нуля, тем же мультяшным светом.
# Один: blender -b --python kabinet.py ; с человеком MPFB: CH=shef ... --python kabinet.py
import bpy,os,sys,math,random
from math import *
from mathutils import Vector as V, Matrix, Euler
import numpy as np
SRC=os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python')+1])) if '--python' in sys.argv else os.getcwd()
OUT=os.getenv('OUT',os.getcwd())
CHN=os.getenv('CH','')
if CHN:
    src=open(os.path.join(SRC,'chel.py')).read()
    exec(src.split('# ——— фон и камера')[0])
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    exec(open(os.path.join(SRC,'toonlib.py')).read())
scene=bpy.context.scene
random.seed(7)
# свет кабинета: тёплый закат из окна сзади, холодная комната
DUSK=dict(sky0='2b2546',sky1='7a4a6e',sky2='f08a4b',sun='ffd08a')
def emis(name,c,k=1.0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear()
    o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=k;nt.links.new(e.outputs[0],o.inputs[0]);return m
def grad_sky():
    m=bpy.data.materials.new('Небо');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;N.clear()
    o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');L.new(e.outputs[0],o.inputs[0])
    tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0])
    rr=N.new('ShaderNodeValToRGB');cr=rr.color_ramp
    cr.elements[0].position=.0;cr.elements[0].color=rgb('ffb25e');cr.elements[1].position=.18;cr.elements[1].color=rgb(DUSK['sky2'])
    e2=cr.elements.new(.42);e2.color=rgb(DUSK['sky1']);e3=cr.elements.new(1.0);e3.color=rgb(DUSK['sky0'])
    L.new(sp.outputs['Z'],rr.inputs[0])
    # солнце
    tx=N.new('ShaderNodeTexGradient');tx.gradient_type='SPHERICAL'
    mp=N.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(-.18,0,-.06);mp.inputs['Scale'].default_value=(9,1,9)
    L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],tx.inputs[0])
    r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.2;r2.color_ramp.elements[0].color=(0,0,0,1);r2.color_ramp.elements[1].position=.9;r2.color_ramp.elements[1].color=(2.2,1.5,.7,1)
    L.new(tx.outputs['Fac'],r2.inputs[0])
    ad=N.new('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=1;L.new(rr.outputs[0],ad.inputs[6]);L.new(r2.outputs[0],ad.inputs[7])
    L.new(ad.outputs[2],e.inputs[0]);return m
def box(name,loc,size,mat,parent=None,bevel=0,outl=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.scale=size
    bpy.ops.object.transform_apply(scale=True);o.data.materials.append(mat)
    if bevel:
        b=o.modifiers.new('Фаска','BEVEL');b.width=bevel;b.segments=2
    if outl:outline(o,outl)
    return o
# ——— окно и город ———
ALT=250.0
wd=bpy.data.worlds.new('Закат');scene.world=wd;wd.use_nodes=True;nt=wd.node_tree;N=nt.nodes;L_=nt.links;N.clear()
wo=N.new('ShaderNodeOutputWorld');bgn=N.new('ShaderNodeBackground');L_.new(bgn.outputs[0],wo.inputs[0])
tcw=N.new('ShaderNodeTexCoord');spw=N.new('ShaderNodeSeparateXYZ');L_.new(tcw.outputs['Generated'],spw.inputs[0])
rw=N.new('ShaderNodeValToRGB');cw=rw.color_ramp
cw.elements[0].position=.0;cw.elements[0].color=rgb('ffb866');cw.elements[1].position=.07;cw.elements[1].color=rgb(DUSK['sky2'])
for p_,c_ in ((.2,DUSK['sky1']),(.5,DUSK['sky0'])):
    e_=cw.elements.new(p_);e_.color=rgb(c_)
mz=N.new('ShaderNodeMath');mz.operation='MAXIMUM';mz.inputs[1].default_value=0;L_.new(spw.outputs['Z'],mz.inputs[0]);L_.new(mz.outputs[0],rw.inputs[0])
dsun=N.new('ShaderNodeVectorMath');dsun.operation='DOT_PRODUCT';L_.new(tcw.outputs['Generated'],dsun.inputs[0]);dsun.inputs[1].default_value=V((-.45,1,.04)).normalized()
rs=N.new('ShaderNodeValToRGB');rs.color_ramp.elements[0].position=.97;rs.color_ramp.elements[0].color=(0,0,0,1);rs.color_ramp.elements[1].position=.9995;rs.color_ramp.elements[1].color=(3,2.2,1.2,1)
L_.new(dsun.outputs['Value'],rs.inputs[0])
adw=N.new('ShaderNodeMix');adw.data_type='RGBA';adw.blend_type='ADD';adw.inputs[0].default_value=1;L_.new(rw.outputs[0],adw.inputs[6]);L_.new(rs.outputs[0],adw.inputs[7]);L_.new(adw.outputs[2],bgn.inputs[0])
def city_mat(name,body,lit,haze):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;N.clear()
    o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');L.new(e.outputs[0],o.inputs[0])
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.07,.07,.12)
    L.new(tc.outputs['Object'],mp.inputs[0])
    br=N.new('ShaderNodeTexBrick');br.inputs['Mortar Size'].default_value=.22;br.inputs['Scale'].default_value=1;br.offset=0
    br.inputs['Color1'].default_value=rgb(lit);br.inputs['Color2'].default_value=rgb(body);br.inputs['Mortar'].default_value=rgb(body)
    L.new(mp.outputs[0],br.inputs['Vector'])
    br.inputs['Bias'].default_value=-.35;br.inputs['Brick Width'].default_value=.5;br.inputs['Row Height'].default_value=.4;br.inputs['Mortar Size'].default_value=.12
    hz=N.new('ShaderNodeMix');hz.data_type='RGBA';hz.inputs[0].default_value=haze;L.new(br.outputs['Color'],hz.inputs[6]);hz.inputs[7].default_value=rgb('c07a6a')
    L.new(hz.outputs[2],e.inputs[0]);return m
CM=[city_mat('Сити%d'%i,b,l,h) for i,(b,l,h) in enumerate((('3b4a66','ffd59a',.18),('4d3a46','ffcf8a',.25),('2f3b55','ffe0b0',.12),('8a6a4a','ffe6b0',.2),('586a86','fff0c8',.3)))]
def tower(x,y,h,w,d,mat,twist=0,taper=1.0,spire=0,tri=False):
    n=24 if twist else 2
    verts=[];faces=[]
    for k in range(n+1):
        t=k/n;z=-ALT+h*t;ww=w*(1-(1-taper)*t);dd=d*(1-(1-taper)*t);a=twist*t
        pts=[(-ww/2,-dd/2),(ww/2,-dd/2),(ww/2,dd/2),(-ww/2,dd/2)] if not tri else [(-ww/2,-dd/2),(ww/2,-dd/2),(0,dd/2),(0,dd/2)]
        for px,py in pts:
            verts.append((x+px*cos(a)-py*sin(a),y+px*sin(a)+py*cos(a),z))
    for k in range(n):
        for i in range(4):
            a0=k*4+i;a1=k*4+(i+1)%4;faces.append((a0,a1,a1+4,a0+4))
    faces.append(tuple(range(n*4,n*4+4)))
    me=bpy.data.meshes.new('Башня');me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new('Башня',me);scene.collection.objects.link(o);me.materials.append(mat)
    if spire:
        bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=w*.08,depth=spire,location=(x,y,-ALT+h+spire/2));s_=bpy.context.object;s_.data.materials.append(mat)
    return o
# Москва-Сити: свои силуэты (без точной копии)
tower(-330,1500,ALT+120,70,70,CM[2],twist=radians(150),taper=.92)      # закрученная
tower(-120,1700,ALT+150,80,60,CM[3],taper=.75)                          # золотистая ступенчатая
tower(-120,1700,ALT+190,40,34,CM[3],taper=.6)
tower(90,1900,ALT+190,90,90,CM[0],taper=.55,spire=60,tri=True)        # треугольная со шпилем
tower(220,1850,ALT+110,80,80,CM[0],taper=.6,tri=True)
tower(420,1600,ALT+120,70,70,CM[1],taper=.9)                           # блоки
tower(425,1602,ALT+170,50,50,CM[1],taper=.85)
tower(640,2000,ALT+150,75,55,CM[4],taper=.9)
for i in range(44):
    x=random.uniform(-1600,1600);y=random.uniform(2300,4200);h=random.uniform(60,ALT+40)
    tower(x,y,h,random.uniform(40,110),random.uniform(40,110),CM[i%5] if i%3 else CM[4],taper=random.uniform(.85,1))
# река и низ города — тёмная дымка
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,3000,-ALT+1));o=bpy.context.object;o.scale=(12000,6000,1);o.data.materials.append(emis('Низ','3a2a3c',1))
# ——— комната ———
wood=toon('Пол',color='3a2620',shade=(.5,.48,.58),lite=(1.1,1.0,.92),rim=.5)
wall=toon('Стена',color='5a4033',shade=(.5,.48,.58),lite=(1.06,1.0,.94),rim=.3)
metal=toon('Рама',color='2b2826',shade=(.6,.6,.7),lite=(1.2,1.1,1.0),rim=.6)
leather=toon('Кожа кресла',color='3d1f1c',shade=(.5,.45,.55),lite=(1.2,1.06,.98),rim=.6)
desk=toon('Стол',color='4a2f24',shade=(.5,.48,.58),lite=(1.12,1.04,.96),rim=.55)
green=toon('Сукно',color='1f4a3a',shade=(.6,.62,.7),lite=(1.1,1.08,1.0),rim=.3)
brass=toon('Латунь',color='b3843e',shade=(.55,.5,.5),lite=(1.3,1.2,1.0),rim=.8,spec=.5)
glassG=toon('Абажур',color='1f6b4e',shade=(.7,.7,.75),lite=(1.3,1.25,1.1),rim=.5)
paper=toon('Бумага',color='f2ece0',shade=(.72,.72,.8),lite=(1.02,1.0,.98),rim=.2)
WIN_Y=3.2
box('Пол',(0,0,-.05),(12,12,.1),wood)
box('Потолок',(0,0,3.25),(12,12,.1),toon('Потолок',color='2e2a2c',rim=0))
for x in (-3.6,-2.2,-.8,.6,2.0,3.4):box('Импост',(x,WIN_Y,1.6),(.09,.12,3.3),metal,outl=.006)
for z in (.05,3.15):box('Ригель',(0,WIN_Y,z),(8,.14,.12),metal,outl=.006)
box('Стена.л',(-3.7,1.2,1.6),(.2,4.5,3.3),wall)
for i in range(9):box('Панель',(-3.58,-.4+i*.45,1.6),(.04,.02,3.0),toon('Шов',color='2a1c18',rim=0))
for x in (-2.4,-1.2,0,1.2,2.4):
    for y in (-1.5,0,1.5):
        bpy.ops.mesh.primitive_circle_add(radius=.07,fill_type='NGON',location=(x,y,3.19));bpy.context.object.data.materials.append(emis('Светильник','fff1d6',2.5))
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,1.8,.001));o=bpy.context.object;o.scale=(7,2.6,1)
fm=bpy.data.materials.new('Отблеск');fm.use_nodes=True;nt=fm.node_tree;N=nt.nodes;N.clear();o_=N.new('ShaderNodeOutputMaterial');mx_=N.new('ShaderNodeMixShader');tr_=N.new('ShaderNodeBsdfTransparent');em_=N.new('ShaderNodeEmission');em_.inputs[0].default_value=rgb('ff9a55');em_.inputs[1].default_value=.9
tc_=N.new('ShaderNodeTexCoord');sp_=N.new('ShaderNodeSeparateXYZ');nt.links.new(tc_.outputs['Generated'],sp_.inputs[0]);rr_=N.new('ShaderNodeValToRGB');rr_.color_ramp.elements[0].color=(0,0,0,1);rr_.color_ramp.elements[1].color=(.42,.42,.42,1);nt.links.new(sp_.outputs['Y'],rr_.inputs[0])
nt.links.new(rr_.outputs[0],mx_.inputs[0]);nt.links.new(tr_.outputs[0],mx_.inputs[1]);nt.links.new(em_.outputs[0],mx_.inputs[2]);nt.links.new(mx_.outputs[0],o_.inputs[0]);o.data.materials.append(fm)
# стол
DX,DY,DZ=0,.62,.78
box('Столешница',(DX,DY,DZ),(2.2,1.05,.07),desk,bevel=.01,outl=.004)
box('Сукно',(DX,DY,DZ+.037),(1.6,.75,.004),green)
box('Тумба.л',(DX-.82,DY,DZ/2),(.5,.95,DZ-.04),desk,bevel=.008,outl=.004)
box('Тумба.п',(DX+.82,DY,DZ/2),(.5,.95,DZ-.04),desk,bevel=.008,outl=.004)
box('Фасад',(DX,DY-.48,DZ/2+.05),(1.2,.04,DZ-.14),desk,bevel=.006,outl=.004)
# кресло
CY=1.72
box('Спинка',(0,CY+.12,1.02),(.62,.16,.84),leather,bevel=.05,outl=.005)
box('Сиденье',(0,CY-.18,.55),(.74,.6,.14),leather,bevel=.04,outl=.005)
for s_ in (-1,1):box('Подлокотник',(s_*.42,CY-.12,.74),(.12,.6,.12),leather,bevel=.04,outl=.005)
# лампа банкира
bpy.ops.mesh.primitive_cylinder_add(radius=.11,depth=.02,location=(-.72,.5,DZ+.045));o=bpy.context.object;o.data.materials.append(brass);outline(o,.003)
bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=.36,location=(-.72,.5,DZ+.23));o=bpy.context.object;o.data.materials.append(brass)
bpy.ops.mesh.primitive_cylinder_add(radius=.1,depth=.42,location=(-.72,.44,DZ+.42),rotation=(0,radians(90),0));o=bpy.context.object;o.scale=(1,1,1);o.data.materials.append(glassG);outline(o,.003)
bpy.ops.mesh.primitive_plane_add(size=1,location=(-.72,.44,DZ+.33));o=bpy.context.object;o.scale=(.4,.16,1);o.data.materials.append(emis('Свет лампы','ffe2a8',2.2))
# договор и ручка
box('Договор',(.15,.35,DZ+.045),(.3,.4,.006),paper,outl=.002)
box('Папка',(.15,.35,DZ+.04),(.34,.44,.004),toon('Папка',color='5a1820',rim=.3))
bpy.ops.mesh.primitive_cylinder_add(radius=.006,depth=.15,location=(.42,.3,DZ+.05),rotation=(radians(90),0,radians(35)));o=bpy.context.object;o.data.materials.append(toon('Ручка',color='151216',rim=.4,spec=.6))
# макет «Рай миллионеров» на краю стола
MX,MY=.62,.72
box('Макет',(MX,MY,DZ+.06),(.5,.38,.04),toon('Подложка',color='d8d0c0',rim=.2),outl=.002)
lawn=toon('Газон',color='6e9a4e',shade=(.7,.7,.75),rim=.2);pool=toon('Бассейн',color='3fb0d0',rim=.2,spec=.6)
house=toon('Дом',color='f4eee6',shade=(.7,.7,.8),rim=.2);roof=toon('Крыша',color='9a4a3a',rim=.2)
tree=toon('Дерево',color='2f6a3a',shade=(.6,.62,.68),rim=.3)
box('Газон',(MX,MY,DZ+.082),(.46,.34,.004),lawn)
bpy.ops.mesh.primitive_cylinder_add(radius=.07,depth=.004,location=(MX+.1,MY+.06,DZ+.085));o=bpy.context.object;o.scale=(1.4,.8,1);o.data.materials.append(pool)
for i in range(9):
    hx=MX-.19+(i%3)*.09+random.uniform(-.01,.01);hy=MY-.13+(i//3)*.09
    if (hx-(MX+.1))**2/(.1**2)+(hy-(MY+.06))**2/(.06**2)<1:continue
    box('Вилла',(hx,hy,DZ+.095),(.04,.03,.022),house,outl=.0012)
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.03,depth=.018,location=(hx,hy,DZ+.115),rotation=(0,0,radians(45)));o=bpy.context.object;o.scale=(1,.75,1);o.data.materials.append(roof)
for i in range(14):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=.011,location=(MX+random.uniform(-.21,.21),MY+random.uniform(-.15,.15),DZ+.098),subdivisions=1);bpy.context.object.data.materials.append(tree)
# ——— человек MPFB: сидит за столом ———
if CHN:
    for o in list(scene.objects):
        if o.name in ('Фон',):bpy.data.objects.remove(o)
    off=V((0,float(os.getenv('HY','1.5')),float(os.getenv('HZ','-.6'))))
    roots=[o for o in scene.objects if o.parent is None and o.name.split('.')[0] in ('Human','Human.rig','Волосы','Пиджак','Рубашка','Воротник','Галстук','Куб','Cube','Ресницы','Зубы') ]
    for o in list(scene.objects):
        if o.parent is None and (o.name.startswith(('Human','Волосы','Пиджак','Рубашка','Воротник','Галстук','Cube','Ресницы','Зубы','Перемычка','Дужка','Torus','Тор','Бровь','Глаз'))):
            o.location+=off
# ——— камера ———
cd=bpy.data.cameras.new('Кадр');cd.clip_end=20000;cd.lens=float(os.getenv('LENS','32'));cd.sensor_fit='VERTICAL';cd.sensor_height=24
SH=os.getenv('SHOT','wide')
if SH=='wide':cp,tg=V((-.75,-3.9,1.85)),V((0,1.05,1.22))
elif SH=='close':cp,tg=V((-.25,-.7,1.32)),V((0,1.05,1.26))
else:cp,tg=V((-.3,-1.45,1.56)),V((0,1.3,1.22))
cam=bpy.data.objects.new('Кадр',cd);scene.collection.objects.link(cam);cam.location=cp;cam.rotation_euler=(tg-cp).to_track_quat('-Z','Y').to_euler();scene.camera=cam
r=scene.render;r.engine='CYCLES';scene.cycles.samples=int(os.getenv('S','8'));scene.cycles.max_bounces=0;scene.cycles.use_denoising=False;scene.cycles.transparent_max_bounces=8
r.resolution_x=int(os.getenv('W','720'));r.resolution_y=r.resolution_x*16//9;scene.view_settings.view_transform='Standard'
if os.getenv('FG'):  # только стол — передний план для микса
    r.film_transparent=True
    keep=('Столешница','Сукно','Тумба','Фасад','Лампа','Договор','Папка','Макет','Газон','Вилла','Ручка','Cylinder','Cone','Icosphere','Plane')
    for o in scene.objects:
        if o.type in ('MESH','CURVE') and not o.name.startswith(keep):o.hide_render=True
    for o in scene.objects:
        if o.name.startswith('Plane') and o.location.y>100:o.hide_render=True
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as w2c
def proj(p):
    q=w2c(scene,cam,V(p));return (q.x*r.resolution_x,(1-q.y)*r.resolution_y)
FY=float(os.getenv('HY','1.5'))-.14;hp=proj((0,FY,1.29));hp2=proj((.1,FY,1.29))
print('ПРОЕКЦИЯ',round(hp[0],1),round(hp[1],1),'px_m',round((hp2[0]-hp[0])/.1,2))
r.filepath=os.path.join(OUT,os.getenv('P','kab')+'.png');bpy.ops.render.render(write_still=True);print('КАДР',r.filepath)
