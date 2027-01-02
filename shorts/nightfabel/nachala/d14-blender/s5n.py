import sys; sys.path.insert(0,".")
from lib import *
import json, random, os
bpy.ops.wm.read_factory_settings(use_empty=True); K0=dict(a.split("=") for a in sys.argv[1:] if "=" in a); FIG=[]; T=1.045; random.seed(4)
ab=os.path.abspath
def img(p,nc=False):
    i=bpy.data.images.load(ab(p),check_existing=True)
    if nc: i.colorspace_settings.name="Non-Color"
    return i
def tmat(n,col,rough=None,nor=None,sc=(1,1,1),r=.5,box=True,tint=None,rk=1,coat=0,spec=.5,uv=False,nstr=.6):
    """материал с картинками: цвет, шершавость, рельеф"""
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N["Principled BSDF"]
    c=N.new("ShaderNodeTexCoord"); q=N.new("ShaderNodeMapping"); q.inputs["Scale"].default_value=sc; L.new(c.outputs["UV" if uv else "Object"],q.inputs[0])
    def T_(p,nc):
        t=N.new("ShaderNodeTexImage"); t.image=img(p,nc); t.projection="FLAT" if uv else "BOX"; t.projection_blend=.15; L.new(q.outputs[0],t.inputs[0]); return t
    t=T_(col,False); out=t.outputs[0]
    if tint:
        x=N.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs["Factor"].default_value=1; L.new(out,x.inputs[6]); x.inputs[7].default_value=(*tint,1); out=x.outputs[2]
    L.new(out,b.inputs["Base Color"])
    if rough:
        t=T_(rough[0],True); s=N.new("ShaderNodeSeparateColor"); L.new(t.outputs[0],s.inputs[0]); k=N.new("ShaderNodeMath"); k.operation="MULTIPLY"; k.inputs[1].default_value=rk; L.new(s.outputs[rough[1]],k.inputs[0]); L.new(k.outputs[0],b.inputs["Roughness"])
    else: b.inputs["Roughness"].default_value=r
    if nor:
        t=T_(nor,True); k=N.new("ShaderNodeNormalMap"); k.inputs["Strength"].default_value=nstr; L.new(t.outputs[0],k.inputs["Color"]); L.new(k.outputs[0],b.inputs["Normal"])
    b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.08; b.inputs["Specular IOR Level"].default_value=spec; return m
def box(n,c,s,m,bev=.004,seg=1,rz=0):
    x,y,z=[v/2 for v in s]; o=mesh(n,[(a*x,b*y,d*z) for d in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m); o.location=c; o.rotation_euler[2]=rz
    if bev: q=o.modifiers.new("b","BEVEL"); q.width=bev; q.segments=seg
    return o
def lathe(n,prof,N,m,loc=(0,0,0),flat=True,cap=True,uv=None):
    vs=[(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z) for r,z in prof for i in range(N)]; K=len(prof)
    f=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(K-1) for i in range(N)]
    if cap: f+=[tuple(range(N))[::-1],tuple((K-1)*N+i for i in range(N))]
    o=mesh(n,vs,f,m,flat); o.location=loc; return o
def em(n,c,s):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(0,0,0,1); b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=s; return m
W="a/walnut_veneer/textures/walnut_veneer_"; DP="a/dark_paneled_wood/textures/dark_paneled_wood_"; LR="a/leather_red_02/textures/leather_red_02_"
def fnd(p,k): return [f for f in sorted(os.listdir(os.path.dirname(p))) if k in f][0]
def tx(d,k): return f"a/{d}/textures/"+fnd(f"a/{d}/textures/x",k)
stol=tmat("stol","a/walnut_veneer/textures/walnut_veneer_diff_2k.jpg",("a/walnut_veneer/textures/walnut_veneer_arm_2k.jpg",1),None,(1.1,1.1,1.1),tint=(.55,.36,.27),rk=.55,coat=.7)
drv=tmat("drv",DP+"diff_2k.jpg",(DP+"arm_2k.jpg",1),DP+"nor_gl_2k.jpg",(.6,.6,.6),tint=(1.0,.62,.48),rk=.8)
koz=tmat("koz",LR+"coll1_2k.jpg",(LR+"rough_2k.jpg",0),LR+"nor_gl_2k.jpg",(2.2,2.2,2.2),tint=(.62,.30,.30),rk=.85)
gold=mat("gold",hexc("b98a3c"),.28,Metallic=1.); dark=mat("dark",hexc("15100e"),.6)
# ---- барная стойка и полки с бутылками сзади
Y=3.0
box("stoika",(0,2.1,.60),(4.4,.5,1.60),drv,.01); box("stoika2",(0,2.05,1.415),(4.5,.66,.05),stol,.01,2); box("st_l",(0,1.845,1.36),(4.4,.01,.02),gold,0)
box("stena",(0,Y+.28,2.4),(7,.06,4.6),drv,0); ZF=.30
# пол: доски ёлочкой, плинтус, подножка, верх стены, потолочные балки
pol=tmat("pol","a/walnut_veneer/textures/walnut_veneer_diff_2k.jpg",("a/walnut_veneer/textures/walnut_veneer_arm_2k.jpg",1),None,(1.3,1.3,1.3),tint=(.50,.33,.25),rk=.6,coat=.5); pol2=tmat("pol2","a/walnut_veneer/textures/walnut_veneer_diff_2k.jpg",("a/walnut_veneer/textures/walnut_veneer_arm_2k.jpg",1),None,(1.1,1.1,1.1),tint=(.36,.23,.18),rk=.6,coat=.5)
for i in range(-22,22):
    for j_ in range(-3,3):
        for k_ in(0,1):
            a_=math.pi/4*(1 if k_ else -1); L_,w_=.62,.103; s_=w_*math.sqrt(2); x=j_*L_*math.sqrt(2)+(L_/math.sqrt(2) if k_ else 0); y=i*s_+(0); o=box("doska",(x,y,ZF-.01+random.uniform(-.0006,.0006)),(L_,w_-.0025,.02),random.choice((pol,pol,pol2)),.0015,1,a_)
box("pod_pol",(0,0,ZF-.012),(8,8,.02),mat("vst",hexc("3a1c10"),.4,Coat_Weight=.4),0); box("plint",(0,1.84,ZF+.05),(4.4,.02,.10),dark,.004); tr_=lathe("podn",[(.022,-2.2),(.022,2.2)],14,gold,(0,1.66,ZF+.17)); tr_.rotation_euler=(0,math.pi/2,0)
for x in(-1.7,-.57,.57,1.7): box("kr",(x,1.75,ZF+.17),(.03,.20,.03),gold,.004)
for i in range(8): box("fil",(-1.925+.55*i,1.842,ZF+.60),(.46,.022,.74),drv,.010,2); box("filk",(-1.925+.55*i,1.836,ZF+.60),(.40,.012,.68),drv,.006,2)
box("karniz",(0,Y+.02,2.98),(7,.44,.10),drv,.02,2); box("karz",(0,Y-.21,2.95),(7,.012,.02),gold,0)
for x in(-1.2,0,1.2): box("balka",(x,1.3,3.9),(.18,5,.22),drv,.01)
# табуреты
ks=tmat("ks",LR+"coll1_2k.jpg",(LR+"rough_2k.jpg",0),LR+"nor_gl_2k.jpg",(3,3,3),tint=(.75,.32,.32),rk=.8)
for x in(-1.28,-.62,1.02):
    l=(x,1.42,ZF); lathe("nog",[(.19,0),(.19,.012),(.05,.035),(.026,.06),(.026,.66),(.05,.68)],24,gold,l,False); lathe("kol_",[(.150,.235),(.164,.235),(.164,.252),(.150,.252)],28,gold,l,False,False); lathe("sid",[(.165,.68),(.185,.70),(.19,.735),(.175,.768),(.10,.785),(.001,.787)],28,ks,l,False); lathe("kn",[(.191,.694),(.196,.700),(.191,.706)],28,gold,l,False,False)
    for a_ in range(4): q=box("sp",(x+.09*math.cos(a_*math.pi/2+.4),1.42+.09*math.sin(a_*math.pi/2+.4),ZF+.243),(.13,.012,.012),gold,0,1,a_*math.pi/2+.4)
# на стойке: стаканы, шейкер, подставка с салфетками
sk_=mat("stk",(1,1,1),.02,Transmission_Weight=1.,IOR=1.45)
for x in(-.95,-.82,.28,.40,1.25): lathe("stk",[(.030,0),(.036,.10),(.034,.10),(.028,.008)],12,sk_,(x,2.02,1.44),False)
lathe("sheik",[(.038,0),(.045,.13),(.036,.16),(.030,.20),(.016,.215),(.016,.24)],20,mat("hrom",(.8,.8,.82),.12,Metallic=1.),(-.30,2.05,1.44),False)
glz=[("2c5a34",.15),("7a3c12",.12),("8a5a1c",.1),("20384e",.15),("5c1a1c",.15),("c8b48c",.08),("3c2414",.15)]; GM=[mat("bt%d"%i,hexc(c),r,Transmission_Weight=.35,Coat_Weight=.6) for i,(c,r) in enumerate(glz)]; LB=[mat("lb%d"%i,hexc(c),.7) for i,c in enumerate(("e8dcc0","1c1c20","b8964c","a03030"))]
lamp=em("lenta",(1,.55,.22),9)
for k,z in enumerate((1.46,1.84,2.22,2.60)):
    if k: box("polka",(0,Y+.10,z-.015),(3.6,.30,.025),drv,.003); box("led",(0,Y+.23,z-.034),(3.4,.02,.008),lamp,0)
    x=-1.66
    while x<1.66:
        h=random.uniform(.24,.31); r=random.uniform(.032,.043); i=random.randrange(7); sl=random.uniform(.55,.7)
        o=lathe("b",[(r,0),(r,h*sl),(r*.75,h*(sl+.08)),(.013,h*(sl+.17)),(.012,h*.94),(.015,h*.95),(.015,h)],8,GM[i],(x,Y+.09+random.uniform(-.03,.03),z)); o.rotation_euler[2]=random.random()*6
        lathe("l",[(r*1.02,h*.14),(r*1.02,h*.46)],8,LB[random.randrange(4)],o.location,cap=False).rotation_euler[2]=o.rotation_euler[2]; x+=r*2+random.uniform(.012,.05)
for x in(-1.86,-.62,.62,1.86): box("kol",(x,Y+.05,2.1),(.12,.36,2.6),drv,.01); box("kg",(x,Y-.135,2.1),(.035,.012,2.5),gold,0)
# бокалы над стойкой и три подвеса
gl=mat("gl",(1,1,1),.02,Transmission_Weight=1.,IOR=1.45)
for x in(-.50,.47,1.45):
    lathe("plaf",[(.015,.16),(.05,.15),(.13,.0),(.125,.0),(.045,.14)],10,gold,(x,2.0,2.34),cap=False); lathe("lmp",[(.01,-.03),(.032,0),(.03,.04),(.01,.07)],10,em("bulb",(1,.62,.28),28),(x,2.0,2.36)); box("prov",(x,2.0,3.2),(.006,.006,1.4),dark,0)
# ---- свет
w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.16,.10,.14,1); w.node_tree.nodes["Background"].inputs[1].default_value=.35
K=dict(a.split("=") for a in sys.argv[1:] if "=" in a); g=lambda k,d:float(K.get(k,d))
area("bar",(0,1.3,2.7),(0,3.1,1.7),1.6,g("bar",34),(1,.60,.32)); area("stoy",(0,1.2,2.3),(0,1.9,1.3),1.2,8,(1,.6,.35))
for x in(-.50,.47,1.45): spot("pod",(x,1.9,2.33),(x,1.55,ZF),105,g("pod",46),(1,.68,.38),.04,.7)
spot("zal",(-.3,-.6,3.7),(.0,.35,ZF),62,g("zal",150),(1,.66,.40),.12,.9); area("zalr",(-2.2,.2,2.4),(0,1.6,1.0),.8,g("zalr",26),(1,.22,.16)); area("front",(.8,-2.6,2.6),(0,1.9,1.0),1.2,g("front",22),(1,.72,.5))
import kamery; loc,to,le,fs,foc=kamery.KAM[K.get("kam","1")]; cam(loc,to,le,fs,foc); bpy.context.scene.render.resolution_x=720; bpy.context.scene.render.resolution_y=1280

if 'bord' in K:
    r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=map(float,K['bord'].split(','))
rend(K.get("o","s4.png"),int(g("pct",35)),int(g("smp",32)),g("exp",0))
