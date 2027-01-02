"""полный скелет (ноги, ступни, носки) для тела в покое + веса → s2p.blend, kosti.json"""
import sys; sys.path.insert(0,".")
from lib import *
import json
bpy.ops.wm.open_mainfile(filepath="s1.blend"); b=bpy.data.objects["GEO-body_male_realistic"]; b.modifiers.clear()
X=np.array([b.matrix_world@v.co for v in b.data.vertices]); c=lambda z,d=.02,k=1:X[(abs(X[:,2]-z)<d)&(X[:,0]*k>.0)&(abs(X[:,0])<.28)].mean(0)
kn,an=c(.47),c(.085); print("колено",kn.round(3),"лодыжка",an.round(3),"рост",X[:,2].max().round(3)); ft=X[(X[:,2]<.05)&(X[:,0]>0)]; print("стопа x",ft[:,0].min().round(3),ft[:,0].max().round(3),"y",ft[:,1].min().round(3),ft[:,1].max().round(3))
A=bpy.data.armatures.new("rig"); R=bpy.data.objects.new("rig",A); bpy.context.scene.collection.objects.link(R); active(R); bpy.ops.object.mode_set(mode="EDIT")
def bn(n,a,c_,p=None):
    e=A.edit_bones.new(n); e.head=a; e.tail=c_
    if p: e.parent=A.edit_bones[p]
bn("hips",(0,0,.88),(0,0,1.03)); bn("spine",(0,0,1.03),(0,.01,1.2),"hips"); bn("chest",(0,.01,1.2),(0,0,1.39),"spine"); bn("neck",(0,0,1.39),(0,-.02,1.48),"chest"); bn("head",(0,-.02,1.48),(0,-.03,1.69),"neck")
for s,k in(("L",1),("R",-1)):
    bn("cl"+s,(.03*k,0,1.36),(.18*k,.005,1.335),"chest"); bn("up"+s,(.18*k,.005,1.335),(.305*k,-.005,1.075),"cl"+s); bn("fo"+s,(.305*k,-.005,1.075),(.405*k,-.105,.835),"up"+s); bn("ha"+s,(.405*k,-.105,.835),(.43*k,-.14,.74),"fo"+s)
    K_=lambda p:(p[0]*k,p[1],p[2]); hp=(.088,.0,.885); a_=(an[0],an[1]+.012,.085); nb_=(an[0]+.012,ft[:,1].min()+.085,.028); nt=(an[0]+.016,ft[:,1].min()+.01,.022)
    bn("th"+s,K_(hp),K_(kn),"hips"); bn("sh"+s,K_(kn),K_(a_),"th"+s); bn("ft"+s,K_(a_),K_(nb_),"sh"+s); bn("to"+s,K_(nb_),K_(nt),"ft"+s)
bpy.ops.object.mode_set(mode="OBJECT"); b.select_set(True); bpy.context.view_layer.objects.active=R; bpy.ops.object.parent_set(type="ARMATURE_AUTO")
json.dump({x.name:[list(x.head_local),list(x.tail_local),x.parent.name if x.parent else None] for x in A.bones},open("kosti.json","w")); bpy.ops.wm.save_as_mainfile(filepath="s2p.blend")
