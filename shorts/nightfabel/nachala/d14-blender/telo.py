import sys; sys.path.insert(0,".")
from lib import *
import json
bpy.ops.wm.open_mainfile(filepath="s2p.blend"); b=bpy.data.objects["GEO-body_male_realistic"]; n=list(json.load(open("kosti.json"))); g={x.index:x.name for x in b.vertex_groups}; W=np.zeros((len(b.data.vertices),len(n)))
for v in b.data.vertices:
    for q in v.groups:
        if g[q.group] in n: W[v.index,n.index(g[q.group])]=q.weight
print("без веса",(W.sum(1)<1e-4).sum()); W[W.sum(1)<1e-4,0]=1; W/=W.sum(1,keepdims=True)
F=np.full((len(b.data.polygons),5),-1)
for p in b.data.polygons: F[p.index,:len(p.vertices)]=list(p.vertices)[:5]
np.savez("telo.npz",P=np.array([v.co for v in b.data.vertices]),N=np.array([v.normal for v in b.data.vertices]),W=W,n=np.array(n),F=F)
