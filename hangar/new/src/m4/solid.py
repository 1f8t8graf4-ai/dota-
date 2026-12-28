# проверка замкнутости и направления граней: объём каждой детали должен быть положительным
import sys; from g import *
def vol(me): me.calc_loop_triangles(); v=np.array([p.co for p in me.vertices]); t=np.array([q.vertices for q in me.loop_triangles]); return float(np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum()/6)
for k in sys.argv[1:]:
    reset(); m=__import__({'fr':'struct_','sys':'sys_'}.get(k,k)); m.build(*([False] if k=='eng' else [])); bad={}; op={}
    for part,mat,cap,me in finish():
        b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-6); e=sum(1 for q in b.edges if len(q.link_faces)!=2); b.free(); w=vol(me)
        if w<-1e-12: bad.setdefault((part,mat),[]).append(round(w*1e6,2))
        if e: op.setdefault((part,mat),[]).append(e)
    print(k,'вывернуты:',{a:(len(b),b[:3]) for a,b in bad.items()}); print(k,'не замкнуты:',{a:(len(b),max(b)) for a,b in op.items()})
