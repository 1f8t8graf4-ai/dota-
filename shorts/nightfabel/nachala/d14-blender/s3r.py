import sys; sys.path.insert(0,".")
from lib import *
import bmesh, json
from mathutils.bvhtree import BVHTree
from ruka import paltsy
import golova as G
import golova2 as G2
from hi import *
from ris import *
KR=dict(a.split("=") for a in sys.argv if "=" in a)
bpy.ops.wm.open_mainfile(filepath=KR.get("src","s2.blend"))
POK="src" in KR; T=-9. if POK else 1.045; b=bpy.data.objects["GEO-body_male_realistic"]; R=bpy.data.objects["rig"]; A=R.data; pb=R.pose.bones
g={x.index:x.name for x in b.vertex_groups}
Wt=[{g[q.group]:q.weight for q in v.groups} for v in b.data.vertices]; rest=np.array([v.co for v in b.data.vertices])
me=bake(b); P=np.array([v.co for v in me.vertices]); F=[tuple(p.vertices) for p in me.polygons]; w=lambda n:np.array([x.get(n,0) for x in Wt])
# --- пальцы на опору
PACK=(.168,-.560,.078,.0332,.025); PA=-.30
def opora(x,y):
    dx,dy=x-PACK[0],y-PACK[1]; a=dx*math.cos(PA)+dy*math.sin(PA); b_=-dx*math.sin(PA)+dy*math.cos(PA)
    return np.where((abs(a)<PACK[2])&(abs(b_)<PACK[3]),T+PACK[4],T)
for s_ in ("" if POK else "LR"): P=paltsy(P,F,w("ha"+s_)>.5,np.array(R.matrix_world@pb["ha"+s_].head),opora,svod=.80,log=s_,arm=w('fo'+s_)>.3)
for v,p in zip(me.vertices,P): v.co=p
me.update(); No=np.array([v.normal for v in me.vertices])
def sukno(n,h,r,sh=.35):
    """шерсть: тонкая нитка рельефом, лёгкая неровность цвета, ворс по краю"""
    m=mat(n,hexc(h),r,Sheen_Weight=sh,Sheen_Roughness=.4,Specular_IOR_Level=.3); N=m.node_tree.nodes; L=m.node_tree.links; b=N["Principled BSDF"]; c=N.new("ShaderNodeTexCoord"); q=N.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value=900; q.inputs["Detail"].default_value=2; L.new(c.outputs["Object"],q.inputs["Vector"]); u=N.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.25; u.inputs["Distance"].default_value=.0006; L.new(q.outputs[0],u.inputs["Height"]); L.new(u.outputs[0],b.inputs["Normal"])
    x=N.new("ShaderNodeMapRange"); x.inputs[1].default_value=.3; x.inputs[2].default_value=.7; x.inputs[3].default_value=.78; x.inputs[4].default_value=1.2; L.new(q.outputs[0],x.inputs[0]); y=N.new("ShaderNodeVectorMath"); y.operation="SCALE"; y.inputs[0].default_value=hexc(h); L.new(x.outputs[0],y.inputs["Scale"]); L.new(y.outputs[0],b.inputs["Base Color"]); return m
C=G.krasky()|dict(suit=sukno("suit","16264a",.78),lap=sukno("lap","182a52",.70),shirt=mat("shirt",hexc("d9d6cf"),.75),tie=sukno("tie","7d1220",.42,.05))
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
zj=np.load("pidzhak_r.npz" if POK else "pidzhak.npz"); Pj,Fj=zj["P"],zj["F"]
E_=np.unique(np.sort(np.concatenate([Fj[:,[0,1]],Fj[:,[1,2]],Fj[:,[2,3]],Fj[:,[3,0]]]),1),axis=0); dg_=np.zeros(len(Pj)); np.add.at(dg_,E_.ravel(),1)
for lam in (.5,-.52)*7:        # мелкую мятость убрать, крупные складки оставить
    A_=np.zeros_like(Pj); np.add.at(A_,E_[:,0],Pj[E_[:,1]]); np.add.at(A_,E_[:,1],Pj[E_[:,0]]); Pj=Pj+lam*(A_/dg_[:,None]-Pj)
j=setka("jacket",Pj,Fj); m=j.modifiers.new("u","SUBSURF"); m.levels=m.render_levels=1 if POK else 2; x_=bake(j); bpy.data.objects.remove(j); j=obj("jacket_",x_,None,False); tj=tree(j); j.data.materials.append(C["suit"]); print("пиджак",len(j.data.polygons))
sh=skinned(part((head<.25)&(arm<.35)&(nz>.95)&(nz<1.44)&(abs(rest[:,0])<.098),np.full(len(P),.007),"shirt",7),C["shirt"])
ch=(R.matrix_world@pb["chest"].matrix)@A.bones["chest"].matrix_local.inverted(); iv=ch.inverted(); fw=(ch.to_3x3()@V((0,1,0))).normalized()
z0,z1,w1,y0,y1=1.085,1.455,.088,-.30,-.07; v=[(0,y0,z0),(-w1,y0,z1),(w1,y0,z1),(0,y1,z0),(-w1,y1+.06,z1),(w1,y1+.06,z1)]
def norm(o):
    active(o); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT"); return o
iw=np.array(iv); xj=np.empty(len(j.data.vertices)*3); j.data.vertices.foreach_get("co",xj); xj=xj.reshape(-1,3)@iw[:3,:3].T+iw[:3,3]; W_c=.099*(xj[:,2]-z0)/(z1-z0); kill=(xj[:,2]>z0)&(abs(xj[:,0])<W_c)&(xj[:,1]<-.02)
bm=bmesh.new(); bm.from_mesh(j.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(kill)[0]],context="VERTS"); bm.to_mesh(j.data); bm.free(); m=j.modifiers.new("t","SOLIDIFY"); m.thickness=.0035; m.offset=-1; nj=j; ts=tree(sh)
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
        W0=(pl[:,0].max()-pl[:,0].min())/2
        for v in bm.verts:
            X_,Z_=v.co.x,v.co.z; puh=0
            if n=="tie": hw=np.interp(Z_,[1.115,1.380],[.030,.015]); puh=.0045*(1-min(1,abs(X_)/hw)**2)-.0035*math.exp(-(X_/.004)**2)*max(0,min(1,(Z_-1.325)/.05))
            if n=="knot": hw=np.interp(Z_,[1.376,1.412],[.015,.0205]); puh=.0070*(1-min(1,abs(X_)/hw)**2.5)
            v.co=ch@V((X_,float(B_(np.array(X_),np.array(Z_))@c_)-up-puh,Z_))
        x=bpy.data.meshes.new(n); bm.to_mesh(x); bm.free(); o=obj(n,x,m); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th; s.offset=0; norm(o)
lay("lapel",[(.001,1.082),(.030,1.118),(.078,1.215),(.113,1.318),(.083,1.334),(.080,1.372),(.058,1.385),(.040,1.25),(.018,1.155)],tj,.010,.006,C["lap"],1,True)
lay("tie",[(0,1.085),(-.030,1.115),(-.015,1.380),(.015,1.380),(.030,1.115)],ts,.008,.004,C["tie"],3)
lay("knot",[(-.015,1.376),(-.0205,1.412),(.0205,1.412),(.015,1.376)],ts,.014,.010,C["tie"],2)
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
    tube("cuff",s_,-.07,.008,.0075,C["shirt"],.0028)
Ph,Fh=podrobno(P,2); Pr,_=podrobno(rest,2); HX=(R.matrix_world@pb["head"].matrix)@A.bones["head"].matrix_local.inverted(); H3=np.array(HX.to_3x3()); kg=Pr[:,2]>1.44
chk=(Pr[:,2]>1.55); er=np.linalg.norm((Pr[chk]@H3.T+np.array(HX.translation))-Ph[chk],axis=1); print("голова жёсткая, мм:",(er.max()*1000).round(2))
zz=Pr[:,2]+.55*np.maximum(0,-Pr[:,1]-.055)-.25*np.maximum(0,Pr[:,1]); kr=G2.sm(1.465,1.500,zz)[:,None]*(abs(Pr[:,0])<.12)[:,None]; Ph=Ph*(1-kr)+(Pr@H3.T+np.array(HX.translation))*kr   # голова жёсткая целиком
D=G2.lepka(Pr[kg]); Pr2=Pr.copy(); Pr2[kg]+=D
# рисованная голова: закрытый гладкий глаз (глаза рисуются), крупнее на 7 %
e_=np.c_[abs(Pr2[:,0]),Pr2[:,1:]]-np.array(G2.GLC); re_=np.linalg.norm(e_,axis=1); 
UV=Pr2.copy(); sc_=1+.075*G2.sm(1.455,1.50,zz)*(abs(Pr[:,0])<.12); Pr2=(Pr2-np.array([0,-.035,1.475]))*sc_[:,None]+np.array([0,-.035,1.475]); kg=kg&(abs(Pr[:,0])<.125); Ph[kg]=Ph[kg]+(Pr2[kg]-Pr[kg])@H3.T
keep=(Pr[:,2]>1.385)&(abs(Pr[:,0])<.13)
for s_ in "LR":
    e1=np.array(A.bones["fo"+s_].tail_local); e0=np.array(A.bones["fo"+s_].head_local); dd_=(e1-e0)/np.linalg.norm(e1-e0); sg=1 if e1[0]>0 else -1; keep|=((Pr-e1)@dd_>-.055)&(Pr[:,0]*sg>.30)
p_,f_,u_=kusok(Ph,Fh,keep); ko=setka("kozha",p_,f_); uv=UV[u_]; U0=uv
# --- шея, стойка рубашки, ворот пиджака
nk=(w("neck")+head+w("chest")+w("clL")+w("clR")>.5)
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
ring("stand",1.395,1.449,.0,.003,C["shirt"],.003)
vorot("collar",.05,.50,1.452,1.366,1.412,.40,.0065,.012,C["shirt"],.003,ts,.006,.012)
ring("coatfill",1.372,1.436,.86,.013,C["lap"],.004,.052)
vorot("coatcollar",.86,.80,1.436,1.340,1.372,.30,.018,.030,C["lap"],.006,tj,.010,.016)
# --- голова
bpy.data.objects.remove(bpy.data.objects["Head - Planar"])
for o in list(bpy.data.objects):
    if o.type=="MESH" and o.name.split(".")[0] in("lapel","tie","knot","collar","coatcollar","cuff","platok","stand","button"):
        q=o.modifiers.new("sb","BEVEL"); q.width=.0011; q.segments=2; q.limit_method="ANGLE"; q.angle_limit=.9; x=bake(o); n_=o.name; bpy.data.objects.remove(o); o=obj(n_,x,None,False); active(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(62))
for o in list(bpy.data.objects):
    if o.type=="EMPTY" or o.name=="Hand  - Realistic" or o is b or o is R: bpy.data.objects.remove(o)
exec(open('ris_sbor.py').read())
POK or json.dump(dict(T=T,PACK=PACK,PA=PA),open("s3n.json","w")); bpy.ops.wm.save_as_mainfile(filepath=KR.get("dst","s3r.blend"))
if "--noren" not in sys.argv:
    wd=bpy.data.worlds.new("w"); bpy.context.scene.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.5,.5,.55,1); wd.node_tree.nodes["Background"].inputs[1].default_value=.35
    area("k",(1.2,-1.3,2.3),(0,0,1.3),.5,38,(1,.9,.8)); mesh("t",[(-.9,-1.2,T),(.9,-1.2,T),(.9,-.24,T),(-.9,-.24,T)],[(0,1,2,3)],mat("t",(.2,.1,.06)))
    mesh("pk",[(PACK[0]+a*math.cos(PA)-b_*math.sin(PA),PACK[1]+a*math.sin(PA)+b_*math.cos(PA),z) for z in(T,T+PACK[4]) for a,b_ in((-.078,-.0332),(.078,-.0332),(.078,.0332),(-.078,.0332))],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat("pk",(.3,.5,.3)))
    cam((0,-1.7,1.55),(0,-.1,1.33),50,w=900,h=1000); rend("s3a.png",80,16); cam((.5,-1.3,1.55),(.03,-.35,1.13),75,w=900,h=1000); rend("s3b.png",80,16)
