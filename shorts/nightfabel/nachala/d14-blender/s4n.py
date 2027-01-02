import sys; sys.path.insert(0,".")
from lib import *
import json, random, os
bpy.ops.wm.open_mainfile(filepath=(K0:=dict(a.split("=") for a in sys.argv[1:] if "=" in a)).get("src","s3.blend")); FIG=[o for o in bpy.data.objects if o.type=='MESH']; J=json.load(open("s3n.json")); T,PACK,PA=J["T"],J["PACK"],J["PA"]; random.seed(4)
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
# ---- стол: толстая крышка с латунной кромкой
box("top",(0,-.86,T-.022),(1.9,1.24,.044),stol,.006,2); box("kant",(0,-.86,T-.022),(1.904,1.244,.010),gold,0)
# ---- диван: вертикальные валики тёмно-красной кожи
n=11; wv=2.1/n
for i in range(n):
    x=-1.05+wv*(i+.5); pr=[]
    o=mesh("val",[(wv*.5*.985*math.sin(a),-.055*math.cos(a)**.6 if abs(a)<1.5 else 0,z) for z in(0,.50,.545,.56) for a in np.linspace(-math.pi/2+.02,math.pi/2-.02,9)],[(k*9+j,k*9+j+1,(k+1)*9+j+1,(k+1)*9+j) for k in range(3) for j in range(8)],koz,False)
    for v in o.data.vertices:
        if v.co.z>.52: v.co.y=v.co.y*.55+ (.02 if v.co.z>.55 else 0)
    o.location=(x,.36,T-.30)
box("spinka",(0,.44,T-.06),(2.1,.14,.60),koz,.03,3); box("kromka",(0,.43,T+.262),(2.14,.19,.045),drv,.008,2); box("kl",(0,.332,T+.262),(2.14,.006,.012),gold,0)
# ---- барная стойка и полки с бутылками сзади
Y=3.0
box("stoika",(0,2.1,.60),(4.4,.5,1.60),drv,.01); box("stoika2",(0,2.05,1.415),(4.5,.66,.05),stol,.01,2); box("st_l",(0,1.845,1.36),(4.4,.01,.02),gold,0)
box("stena",(0,Y+.28,2.0),(5,.06,3.4),drv,0)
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
    lathe("plaf",[(.015,.16),(.05,.15),(.13,.0),(.125,.0),(.045,.14)],10,gold,(x,2.0,2.02),cap=False); lathe("lmp",[(.01,-.03),(.032,0),(.03,.04),(.01,.07)],10,em("bulb",(1,.62,.28),28),(x,2.0,2.04)); box("prov",(x,2.0,2.7),(.006,.006,1.1),dark,0)
# ---- подвес над столом (верх кадра)
lathe("abaz",[(.02,.20),(.075,.19),(.215,.0),(.208,.0),(.07,.182)],12,mat("abaz",hexc("5c1018"),.35,Coat_Weight=.5),(0,-.62,T+.95),cap=False); lathe("abk",[(.217,.0),(.217,.012),(.209,.012),(.209,0)],12,gold,(0,-.62,T+.95),cap=False); lathe("lmp2",[(.01,-.04),(.04,0),(.035,.05),(.01,.08)],10,em("bulb2",(1,.66,.34),14),(0,-.62,T+1.0))
# ---- бутылка «Старый друг»
def decal(n,pic,rad,z0,z1,ang,loc,rz,off=.0006,N=24):
    me=bpy.data.meshes.new(n); vs=[];uv=[]
    for i in range(N+1):
        a=-math.pi/2-ang/2+ang*i/N
        for z in(z0,z1): vs.append(((rad+off)*math.cos(a),(rad+off)*math.sin(a),z)); uv.append((i/N,0 if z==z0 else 1))
    me.from_pydata(vs,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)]); l=me.uv_layers.new()
    for q in me.loops: l.data[q.index].uv=uv[q.vertex_index]
    o=obj(n,me,tmat(n,pic,r=.55,uv=True),False); o.location=loc; o.rotation_euler[2]=rz; return o
BL=(-.187,-.655,T); RB=.0392; steklo=mat("steklo",(1,.98,.95),.02,Transmission_Weight=1.,IOR=1.48); viski=mat("viski",(.86,.36,.06),.0,Transmission_Weight=1.,IOR=1.36)
lathe("but",[(.030,.0005),(RB-.002,.002),(RB,.008),(RB,.180),(.034,.200),(.020,.222),(.0155,.235),(.0150,.285),(.0175,.287),(.0175,.298),(.0130,.298),(.0125,.235),(.030,.198),(RB-.0035,.178),(RB-.0035,.020),(.010,.017)],20,steklo,BL,False,False)
lathe("vis",[(.010,.0175),(RB-.0038,.0205),(RB-.0038,.150),(.005,.150)],20,viski,BL,False,True)
lathe("prob",[(.0125,.286),(.0125,.300),(.0190,.301),(.0190,.322),(.0165,.325)],14,mat("prob",hexc("7a4a22"),.5),BL); lathe("prg",[(.0194,.303),(.0194,.309)],14,gold,BL,cap=False)
decal("etik","tx/etik.png",RB,.034,.034+.096,.084/RB,BL,.12); decal("gorlo","tx/gorlo.png",.0153,.244,.266,5.9,BL,.12)
# ---- стаканы с гранями, виски и льдом
def stakan(x,y,lv,rz=0,ice=2):
    l=(x,y,T); q=1.0
    o=lathe("st",[(.034,.0005),(.0375,.004),(.0400,.088),(.0378,.088),(.0352,.014),(.004,.012)],10,steklo,l,True,False); o.rotation_euler[2]=rz
    o=lathe("sv",[(.004,.0125),(.0350,.0145),(.0350+.0026*lv/.074,.014+lv),(.003,.014+lv)],10,viski,l,True); o.rotation_euler[2]=rz
    for i in range(ice):
        c=box("led",(x+(-.011,.012)[i%2],y+(.004,-.009)[i%2],T+.014+lv-.004+.006*i),(.024,.024,.022),mat("ice",(1,1,1),.08,Transmission_Weight=1.,IOR=1.31),.003); c.rotation_euler=(.4+i,.5-i,.7*i)
stakan(-.020,-.665,.030,.2); stakan(-.075,-.905,.034,.5)
# ---- деньги: две пачки, на верхней рука; третья рядом
bill=tmat("bill","tx/bill.png",r=.75,uv=True); bok=tmat("bok","tx/stack.png",r=.85,uv=True); strp=tmat("strp","tx/strap.png",r=.6,uv=True)
def pachka(cx,cy,z,a,h=.0120):
    hx,hy=.078,.0332; C_,S_=math.cos(a),math.sin(a); g=lambda u,v,w:(cx+u*C_-v*S_,cy+u*S_+v*C_,z+w)
    def q(n,P4,m,uvs=((0,0),(1,0),(1,1),(0,1))):
        me=bpy.data.meshes.new(n); me.from_pydata(P4,[],[(0,1,2,3)]); l=me.uv_layers.new(); [setattr(l.data[i],"uv",uvs[i]) for i in range(4)]; obj(n,me,m)
    q("bi",[g(-hx,-hy,h),g(hx,-hy,h),g(hx,hy,h),g(-hx,hy,h)],bill); e=.0002
    for (a0,b0),(a1,b1) in(((-hx,-hy),(hx,-hy)),((hx,-hy),(hx,hy)),((hx,hy),(-hx,hy)),((-hx,hy),(-hx,-hy))): q("bo",[g(a0,b0,0),g(a1,b1,0),g(a1,b1,h),g(a0,b0,h)],bok)
    s=.019; k=.0005; q("sr",[g(-s,-hy-k,h+k),g(s,-hy-k,h+k),g(s,hy+k,h+k),g(-s,hy+k,h+k)],strp); q("sp",[g(-s,-hy-k,0),g(s,-hy-k,0),g(s,-hy-k,h+k),g(-s,-hy-k,h+k)],strp,((0,0),(1,0),(1,.18),(0,.18)))
pachka(PACK[0],PACK[1],T+.0002,PA+.05); pachka(PACK[0],PACK[1],T+.0124,PA); pachka(.085,-.800,T+.0002,.20)
# ---- свет
w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.16,.10,.14,1); w.node_tree.nodes["Background"].inputs[1].default_value=.35
K=dict(a.split("=") for a in sys.argv[1:] if "=" in a); g=lambda k,d:float(K.get(k,d))
spot("stol",(0,-.62,T+.94),(0,-.45,T),118,g("top",26),(1,.70,.42),.06,.8)
area("lico",(.62,-1.15,T+.62),(.0,-.12,T+.45),.35,g("lico",7),(1,.74,.50)); area("kontur",(-.75,.55,T+.85),(-.05,.0,T+.40),.30,g("kon",16),(1,.28,.20)); area("kontur2",(.85,.60,T+.75),(.1,.0,T+.35),.25,g("kon2",9),(1,.62,.32))
area("bar",(0,1.3,2.7),(0,3.1,1.7),1.6,g("bar",34),(1,.60,.32)); area("stoy",(0,1.2,2.3),(0,1.9,1.3),1.2,8,(1,.6,.35))
fc=bpy.data.collections.new('fig'); [fc.objects.link(o) for o in FIG]
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.name.startswith('kontur'): o.light_linking.receiver_collection=fc
cam((.045,-1.60,T+.50),(-.005,-.10,T+.190),g("f",39.5),g("fs",3.6),(0,-.24,T+.43))
if 'bord' in K:
    r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=map(float,K['bord'].split(','))
rend(K.get("o","s4.png"),int(g("pct",35)),int(g("smp",32)),g("exp",0))
