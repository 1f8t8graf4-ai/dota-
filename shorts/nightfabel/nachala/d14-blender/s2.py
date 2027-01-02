import sys; sys.path.insert(0,".")
from lib import *
bpy.ops.wm.open_mainfile(filepath="s1.blend")
b=bpy.data.objects["GEO-body_male_realistic"]; b.modifiers.clear()
A=bpy.data.armatures.new("rig"); R=bpy.data.objects.new("rig",A); bpy.context.scene.collection.objects.link(R); active(R); bpy.ops.object.mode_set(mode="EDIT")
def bn(n,a,c,p=None):
    e=A.edit_bones.new(n); e.head=a; e.tail=c
    if p: e.parent=A.edit_bones[p]; 
    return e
bn("hips",(0,0,.88),(0,0,1.03)); bn("spine",(0,0,1.03),(0,.01,1.2),"hips"); bn("chest",(0,.01,1.2),(0,0,1.39),"spine"); bn("neck",(0,0,1.39),(0,-.02,1.48),"chest"); bn("head",(0,-.02,1.48),(0,-.03,1.69),"neck")
for s,k in(("L",1),("R",-1)):
    bn("cl"+s,(.03*k,0,1.36),(.18*k,.005,1.335),"chest"); bn("up"+s,(.18*k,.005,1.335),(.305*k,-.005,1.075),"cl"+s); bn("fo"+s,(.305*k,-.005,1.075),(.405*k,-.105,.835),"up"+s); bn("ha"+s,(.405*k,-.105,.835),(.43*k,-.14,.74),"fo"+s)
bpy.ops.object.mode_set(mode="OBJECT"); b.select_set(True); bpy.context.view_layer.objects.active=R; bpy.ops.object.parent_set(type="ARMATURE_AUTO")
# поза: сидит, чуть подался вперёд, предплечья на столе
T=1.045  # крышка стола
def emp(n,l): e=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(e); e.location=l; return e
pb=R.pose.bones
for n,a in(("spine",7),("chest",9),("neck",3),("head",-8)):
    pb[n].rotation_mode="XYZ"; pb[n].rotation_euler=(math.radians(a),0,0)
W={"L":(.205,-.455,T+.057),"R":(-.135,-.43,T+.037)}; F={"L":(-.30,-.95,-.06),"R":(.50,-.86,-.04)}; EL={"L":(.55,.35,-.75),"R":(-.55,.35,-.75)}
bpy.context.view_layer.update()
B=np.array([b.matrix_world@v.co for v in b.data.vertices])
def aim(n,d,tw=None):
    p=pb[n]; rest=A.bones[n].matrix_local.to_3x3(); y=V(rest.col[1]).normalized(); d=V(d).normalized()
    q=y.rotation_difference(d).to_matrix()@rest
    if tw is not None:
        a0=(y.rotation_difference(d).to_matrix()@V(tw[0])); a0=(a0-d*a0.dot(d)).normalized(); a1=V(tw[1]); a1=(a1-d*a1.dot(d)).normalized()
        an=math.atan2(d.dot(a0.cross(a1)),a0.dot(a1))*tw[2]; q=M.Rotation(an,3,d)@q
    m=q.to_4x4(); m.translation=p.head; p.matrix=m; bpy.context.view_layer.update()
for s,k in(("L",1),("R",-1)):
    S=pb["up"+s].head.copy(); w=V(W[s]); a=A.bones["up"+s].length; c=A.bones["fo"+s].length; D=w-S; L=min(D.length,a+c-.002); u=D.normalized()
    x=(a*a+L*L-c*c)/(2*L); h=math.sqrt(max(a*a-x*x,0)); o=V(EL[s]); o=(o-u*o.dot(u)).normalized(); E_=S+u*x+o*h
    H0=A.bones["ha"+s]; q=B[np.linalg.norm(B-np.array(H0.tail_local),axis=1)<.055]; q=q-q.mean(0); N=V(np.linalg.svd(q,full_matrices=False)[2][2]); 
    N=N if N.x*k<0 else -N   # ладонь в покое смотрит к телу
    aim("up"+s,E_-S); aim("fo"+s,w-E_,(N,(0,0,-1),.55)); aim("ha"+s,F[s],(N,(0,0,-1),1)); print(s,"локоть",[round(z,3) for z in E_],"ладонь",[round(z,2) for z in N])
bpy.context.view_layer.update()
print({n:[round(x,3) for x in (R.matrix_world@pb[n].head)] for n in("upL","foL","haL","upR","foR","haR","head")})
bpy.ops.wm.save_as_mainfile(filepath="s2.blend")
