import sys; sys.path.insert(0,".")
from lib import *
import bmesh, json
from mathutils.bvhtree import BVHTree
from ruka import paltsy
import golova as G
bpy.ops.wm.open_mainfile(filepath="s2.blend")
T=1.045; b=bpy.data.objects["GEO-body_male_realistic"]; R=bpy.data.objects["rig"]; A=R.data; pb=R.pose.bones
g={x.index:x.name for x in b.vertex_groups}
Wt=[{g[q.group]:q.weight for q in v.groups} for v in b.data.vertices]; rest=np.array([v.co for v in b.data.vertices])
me=bake(b); P=np.array([v.co for v in me.vertices]); F=[tuple(p.vertices) for p in me.polygons]; w=lambda n:np.array([x.get(n,0) for x in Wt])
# --- пальцы на опору
PACK=(.168,-.560,.078,.0332,.025); PA=-.30
def opora(x,y):
    dx,dy=x-PACK[0],y-PACK[1]; a=dx*math.cos(PA)+dy*math.sin(PA); b_=-dx*math.sin(PA)+dy*math.cos(PA)
    return np.where((abs(a)<PACK[2])&(abs(b_)<PACK[3]),T+PACK[4],T)
for s_ in "LR": P=paltsy(P,F,w("ha"+s_)>.5,np.array(R.matrix_world@pb["ha"+s_].head),opora,svod=.80,log=s_,arm=w('fo'+s_)>.3)
for v,p in zip(me.vertices,P): v.co=p
me.update(); No=np.array([v.normal for v in me.vertices])
C=G.krasky()|dict(suit=mat("suit",hexc("172a50"),.72,Sheen_Weight=.2),lap=mat("lap",hexc("1b3058"),.55),shirt=mat("shirt",hexc("d9d6cf"),.75),tie=mat("tie",hexc("7d1220"),.45))
def part(keep,off,n,it=0):
    k=np.where(keep)[0]; ix=-np.ones(len(P),int); ix[k]=range(len(k)); f=[tuple(ix[list(q)]) for q in F if (ix[list(q)]>=0).all()]; Q=P[k].copy()
    if it:
        nb=[set() for _ in k]
        for q in f:
            for a_,b_ in zip(q,q[1:]+q[:1]): nb[a_].add(b_); nb[b_].add(a_)
        for _ in range(it): Q=np.array([.5*Q[i]+.5*Q[list(z)].mean(0) if z else Q[i] for i,z in enumerate(nb)])
    return mesh(n,Q+No[k]*(off if np.isscalar(off) else off[k][:,None]),f)
def solid(o,vox,faces,sm=6):
    active(o); m=o.modifiers.new("s","SOLIDIFY"); m.thickness=.03; m.offset=-1
    m=o.modifiers.new("r","REMESH"); m.mode="VOXEL"; m.voxel_size=vox; m=o.modifiers.new("l","SMOOTH"); m.iterations=sm; m.factor=.5
    x=bake(o); bpy.data.objects.remove(o); o=obj(x.name+"_",x); sm_=tree(o); m=o.modifiers.new("d","DECIMATE"); m.ratio=min(1,faces/len(x.polygons)/2); return o,sm_
def tree(*o):
    vs,fs=[],[]
    for q in o: n=len(vs); vs+=[v.co.copy() for v in q.data.vertices]; fs+=[[n+i for i in p.vertices] for p in q.data.polygons]
    return BVHTree.FromPolygons(vs,fs)
def skinned(o,m,smooth=True):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=smooth
    return o
hand=w("haL")+w("haR"); head=w("head"); arm=w("upL")+w("upR")+w("foL")+w("foR"); nz=rest[:,2]; ry=rest[:,1]; al={}
for s_ in "LR":
    e0,e1=V(A.bones["fo"+s_].head_local),V(A.bones["fo"+s_].tail_local); dd=(e1-e0).normalized(); al[s_]=np.array([(V(x)-e1).dot(dd) for x in rest])
far=((rest[:,0]>.1)&(al["L"]>-.03))|((rest[:,0]<-.1)&(al["R"]>-.03))
# --- пиджак и рубашка
body=(hand<.35)&(head<.05)&(nz>.80)&(nz<1.43)|((arm>.5)&(hand<.35)); body&=~far
off=np.where(arm>.6,.014,.020)+.012*np.clip((1.16-nz)/.2,0,1)*(arm<.3)
j=part(body,off,"jacket",7); j,tj=solid(j,.010,3000,7); j.data.materials.append(C["suit"])
sh=skinned(part((head<.25)&(arm<.35)&(nz>.95)&(nz<1.44),np.full(len(P),.007),"shirt",7),C["shirt"])
ch=(R.matrix_world@pb["chest"].matrix)@A.bones["chest"].matrix_local.inverted(); iv=ch.inverted(); fw=(ch.to_3x3()@V((0,1,0))).normalized()
z0,z1,w1,y0,y1=1.085,1.455,.088,-.30,-.07; v=[(0,y0,z0),(-w1,y0,z1),(w1,y0,z1),(0,y1,z0),(-w1,y1+.06,z1),(w1,y1+.06,z1)]
def norm(o):
    active(o); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT"); return o
c=norm(mesh("cut",[ch@V(q) for q in v],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]))
m=j.modifiers.new("v","BOOLEAN"); m.object=c; m.operation="DIFFERENCE"; m.solver="EXACT"; jb=bake(j); nj=obj("suit",jb); bpy.data.objects.remove(j); bpy.data.objects.remove(c); ts=tree(sh)
# --- накладки: лежат на гладкой поверхности, подобранной по замерам
def lay(n,poly,tr,up,th,m,sub=1,mir=False):
    for k in((1,-1) if mir else (1,)):
        pl=np.array([(x*k,z) for x,z in poly]); lo,hi=pl.min(0),pl.max(0); S_=[]
        for x in np.linspace(lo[0],hi[0],9):
            for z in np.linspace(lo[1],hi[1],13):
                h=tr.ray_cast(ch@V((x,-.235,z)),fw)
                if h[0]: q=iv@h[0]; S_.append((q.x,q.z,q.y))
        S_=np.array(S_); S_=S_[S_[:,2]<np.median(S_[:,2])+.06]; B_=lambda x,z:np.stack([np.ones_like(x),x,z,x*x,x*z,z*z],-1); W_=np.ones(len(S_))
        for _ in range(8):
            c_=np.linalg.lstsq(B_(S_[:,0],S_[:,1])*W_[:,None],S_[:,2]*W_,rcond=None)[0]; r=S_[:,2]-B_(S_[:,0],S_[:,1])@c_; W_=np.where(r<0,1.6,.5)/(1+np.abs(r)/.01)
        bm=bmesh.new(); vs=[bm.verts.new((x,0,z)) for x,z in pl]; f=bm.faces.new(vs); bmesh.ops.triangulate(bm,faces=[f])
        for _ in range(sub): bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1,use_grid_fill=True)
        for v in bm.verts: v.co=ch@V((v.co.x,float(B_(np.array(v.co.x),np.array(v.co.z))@c_)-up,v.co.z))
        x=bpy.data.meshes.new(n); bm.to_mesh(x); bm.free(); o=obj(n,x,m); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th; s.offset=0; norm(o)
lay("lapel",[(.001,1.082),(.030,1.118),(.078,1.215),(.113,1.318),(.080,1.336),(.060,1.342),(.040,1.25),(.018,1.155)],tj,.010,.006,C["lap"],1,True)
lay("tie",[(0,1.085),(-.030,1.115),(-.015,1.380),(.015,1.380),(.030,1.115)],ts,.010,.006,C["tie"])
lay("knot",[(-.015,1.376),(-.0235,1.420),(.0235,1.420),(.015,1.376)],ts,.017,.014,C["tie"],0)
lay("platok",[(.083,1.238),(.120,1.246),(.117,1.262),(.108,1.256),(.100,1.271),(.092,1.256),(.085,1.262)],tj,.0075,.003,C["shirt"],0)
lay("button",[(-.008,1.064),(-.0025,1.0585),(.0055,1.0585),(.011,1.064),(.011,1.072),(.0055,1.0775),(-.0025,1.0775),(-.008,1.072)],tj,.012,.005,C["iris"],0)
# --- манжеты, края рукавов, кисти
def tube(n,s_,a0,a1,off,m,th,flare=0):
    e0,e1=np.array(R.matrix_world@pb["fo"+s_].head),np.array(R.matrix_world@pb["fo"+s_].tail); d=(e1-e0)/np.linalg.norm(e1-e0); a=np.cross(d,[0,0,1.]); a/=np.linalg.norm(a); b_=np.cross(a,d); k=w("fo"+s_)+w("ha"+s_)>.6
    s=(P-e1)@d; N=18; vs=[]; z=k&(abs(s+.03)<.035); c0=P[z]-np.outer(s[z],d)-e1; cc=c0.mean(0); X_=c0-cc; an=np.arctan2(X_@b_,X_@a); ra=np.hypot(X_@b_,X_@a)
    for i_,q in enumerate((a0,a1)):
        for i in range(N):
            t_=2*math.pi*i/N; da=np.abs((an-t_+math.pi)%(2*math.pi)-math.pi); r=np.average(ra,weights=np.exp(-(da/.30)**2))+off+flare*i_
            p=e1+d*q+cc+(a*math.cos(t_)+b_*math.sin(t_))*r; p[2]=max(p[2],T+.0008+th); vs.append(p)
    o=mesh(n,vs,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],m); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=th; q.offset=0; return o
for s_ in "LR":
    tube("cuff",s_,-.07,.008,.0075,C["shirt"],.0028); tube("sleeve",s_,-.115,-.006,.0150,C["suit"],.005,.0015)
    skinned(part((w("fo"+s_)+w("ha"+s_)>.5)&(al[s_]>-.06),0.,"hand"+s_),C["skin"],False)
# --- шея, стойка рубашки, ворот пиджака
nk=(w("neck")+head+w("chest")+w("clL")+w("clR")>.5)
skinned(part(nk&(nz>1.34)&((nz<1.452)|((ry>-.062)&(abs(rest[:,0])<.066)&(nz<1.535))),-.004*np.clip((nz-1.47)/.05,0,1),"neck"),C["skin"])
def ring(n,z0,z1,y0,off,m,th,out=0):
    vs=[];N=28; cy=-.035; q=rest[nk&(nz>1.395)&(nz<1.475)]
    for z in (z0,z1):
        r=q[abs(q[:,2]-max(min(z,1.455),1.43))<.014]; an=np.arctan2(r[:,0],-(r[:,1]-cy)); ra=np.hypot(r[:,0],r[:,1]-cy)
        for i in range(N+1):
            a=y0+(2*math.pi-2*y0)*i/N; da=np.abs((an-a+math.pi)%(2*math.pi)-math.pi); R_=np.average(ra,weights=np.exp(-(da/.22)**2))+off+(out if z==z0 else 0)
            vs.append(ch@V((math.sin(a)*R_,cy-math.cos(a)*R_,z+(.012 if abs(a-math.pi)<1.6 else 0)*(1-abs(a-math.pi)/1.6))))
    o=mesh(n,vs,[(i,i+1,N+2+i,N+1+i) for i in range(N)],m); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th; s.offset=1; return o
def vorot(n,at,ab,zt,zf,zb,uk,off,flare,m,th,tr,up,back):
    """отложной воротник: верх по шее, низ отогнут и лежит на одежде; at/ab - угол переднего края сверху/снизу"""
    cy=-.035; q=rest[nk&(nz>1.395)&(nz<1.475)]; r=q[abs(q[:,2]-1.437)<.018]; an=np.arctan2(r[:,0],-(r[:,1]-cy)); ra=np.hypot(r[:,0],r[:,1]-cy); K=6; N=15
    for k in(1,-1):
        vs=[]
        for t_ in np.linspace(0,1,K):
            for u in np.linspace(0,1,N):
                s0=at+(ab-at)*t_; a=s0+(math.pi-s0)*u; e=min(u/uk,1); e=e*e*(3-2*e); z0=zf+(zb-zf)*e; up_=back*max(0,(a-.9)/2.24); z=(zt+up_)*(1-t_)+(z0+up_)*t_
                da=np.abs((an-a*k+math.pi)%(2*math.pi)-math.pi); R_=np.average(ra,weights=np.exp(-(da/.25)**2))+off+flare*t_**.7
                x,y=math.sin(a)*R_*k,cy-math.cos(a)*R_
                h=tr.ray_cast(ch@V((x,-.30,z)),fw)
                if h[0] and a<1.35: y=min(y,(iv@h[0]).y-up)
                vs.append(ch@V((x,y,z)))
        o=mesh(n,vs,[(r_*N+i,r_*N+i+1,(r_+1)*N+i+1,(r_+1)*N+i) for r_ in range(K-1) for i in range(N-1)],m,n=="coatcollar"); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th; s.offset=0; norm(o)
ring("neckfill",1.40,1.505,0,-.003,C["skin"],.002); ring("stand",1.395,1.449,.0,.003,C["shirt"],.003)
vorot("collar",.05,.50,1.452,1.366,1.412,.40,.0065,.012,C["shirt"],.003,ts,.006,.012)
vorot("coatcollar",.86,.80,1.436,1.340,1.372,.30,.018,.030,C["lap"],.006,tj,.010,.016)
# --- голова
h=bpy.data.objects["Head - Planar"]; h.hide_render=False; h.modifiers[0].render_levels=h.modifiers[0].levels=4; hm=bake(h); bpy.data.objects.remove(h)
HP=(R.matrix_world@pb["head"].matrix)@A.bones["head"].matrix_local.inverted(); G.golova(hm,C,HP@M.Translation((0,-.085,1.556))@M.Scale(1.085,4))
for o in list(bpy.data.objects):
    if o.type=="EMPTY" or o.name=="Hand  - Realistic" or o is b or o is R: bpy.data.objects.remove(o)
json.dump(dict(T=T,PACK=PACK,PA=PA),open("s3.json","w")); bpy.ops.wm.save_as_mainfile(filepath="s3.blend")
if "--noren" not in sys.argv:
    wd=bpy.data.worlds.new("w"); bpy.context.scene.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.5,.5,.55,1); wd.node_tree.nodes["Background"].inputs[1].default_value=.35
    area("k",(1.2,-1.3,2.3),(0,0,1.3),.5,38,(1,.9,.8)); mesh("t",[(-.9,-1.2,T),(.9,-1.2,T),(.9,-.24,T),(-.9,-.24,T)],[(0,1,2,3)],mat("t",(.2,.1,.06)))
    mesh("pk",[(PACK[0]+a*math.cos(PA)-b_*math.sin(PA),PACK[1]+a*math.sin(PA)+b_*math.cos(PA),z) for z in(T,T+PACK[4]) for a,b_ in((-.078,-.0332),(.078,-.0332),(.078,.0332),(-.078,.0332))],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat("pk",(.3,.5,.3)))
    cam((0,-1.7,1.55),(0,-.1,1.33),50,w=900,h=1000); rend("s3a.png",80,16); cam((.5,-1.3,1.55),(.03,-.35,1.13),75,w=900,h=1000); rend("s3b.png",80,16)
