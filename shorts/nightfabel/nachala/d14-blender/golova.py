# голова в своих координатах (лицо смотрит в -Y): волосы, глаза, брови
from lib import *
import bmesh
from mathutils.bvhtree import BVHTree
from mathutils import noise
def golova(hm,C,X=M.Identity(4),faces=950):
    """гранёная голова: тяжёлые брови, узкие глаза в тени, гладкая причёска с пробором"""
    P=np.array([v.co for v in hm.vertices]); F=[tuple(p.vertices) for p in hm.polygons]; tr=BVHTree.FromPolygons([V(p) for p in P],F); N=np.array([v.normal for v in hm.vertices])
    O=[]
    def ray(x,z,y=-.3): h=tr.ray_cast(V((x,y,z)),V((0,1,0))); return h[0],h[1]
    # глазное яблоко: вершины внутри века красим отдельно — тёмным
    hh=obj("head",hm.copy(),C["skin"]); m=hh.modifiers.new("d","DECIMATE"); m.ratio=faces/len(hm.polygons)/2; O.append(hh)
    def strip(nm,k,pts,th,lift,m_,n=5):
        vs=[];c=len(pts)
        for x,z0,z1 in pts:
            for zz in(z0,z1):
                a,b=ray(x*k,zz); vs.append(a+V((0,-1,0))*lift)
        f=[(2*i,2*i+2,2*i+3,2*i+1) if k>0 else (2*i,2*i+1,2*i+3,2*i+2) for i in range(c-1)]
        o=mesh(nm,vs,f,m_); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th; s.offset=0; O.append(o); return o
    for k in(1,-1):
        # глаз — тонкая щель: белок приглушён, радужка тёмная, сверху тяжёлое веко
        strip("white",k,[(.0185,.0180,.0205),(.024,.0145,.0240),(.031,.0130,.0250),(.038,.0140,.0245),(.0445,.0185,.0215)],.0012,.0012,C["white"])
        strip("iris",k,[(.0266,.0180,.0250),(.0285,.0156,.0256),(.0314,.0148,.0258),(.0343,.0156,.0256),(.0362,.0180,.0250)],.0012,.0019,C["iris"])
        strip("blik",k,[(.0300-.0012*k,.0206,.0222),(.0313-.0012*k,.0203,.0224)],.0004,.0030,C["blik"])
        strip("lid",k,[(.0160,.0185,.0270),(.024,.0230,.0332),(.031,.0241,.0352),(.038,.0236,.0347),(.0475,.0188,.0290)],.0016,.0034,C["lid"])
        strip("brow",k,[(.0100,.0312,.0395),(.019,.0332,.0428),(.031,.0365,.0470),(.042,.0395,.0480),(.0530,.0345,.0385)],.0050,.0035,C["brow"])
    # волосы: короткая тёмная основа + пряди зачёсом от пробора
    import random; rn=random.Random(7); c0=V((0,.035,.045)); D=math.radians
    def e0(a):   # линия роста: мыс посередине, залысины, виски
        a=abs(math.degrees(a)); return D(np.interp(a,[0,12,26,38,50,62,72,80],[24,25,33,35,22,2,-22,-30]))
    def nap(a,e): return V((math.sin(a),-math.cos(a)*math.cos(e),math.cos(a)*math.sin(e)))
    def skul(a,e):
        d=nap(a,e); h=tr.ray_cast(c0+d*.35,-d); return (h[0],d) if h[0] else (c0+d*.09,d)
    vis=[]
    for p in P:
        q=V(p)-c0; q.normalize(); a=math.asin(max(-1,min(1,q.x))); e=math.atan2(q.z,-q.y); e=e if e>-math.pi/2 else e+2*math.pi
        back=D(212) if abs(a)<D(50) else D(205); ok=e0(a)<e<back
        if abs(p[0])>.058 and p[2]<.046 and -.008<p[1]<.062: ok=False      # уши
        vis.append(ok)
    vis=np.array(vis); ix=-np.ones(len(P),int); ix[vis]=range(vis.sum()); f=[tuple(ix[list(q)]) for q in F if vis[list(q)].all()]
    o=mesh("hair0",[V(p)+V(n)*.0032 for p,n in zip(P[vis],N[vis])],f); m=o.modifiers.new("s","SOLIDIFY"); m.thickness=.006; m.offset=-1; x=bake(o); bpy.data.objects.remove(o); o=obj("hairbase",x,C["hairb"]); m=o.modifiers.new("d","DECIMATE"); m.ratio=min(1,700/len(x.polygons)); O.append(o)
    PRB=D(21); L_=[]
    for a in np.arange(-66,70,8.2):
        L_.append((D(a)+(D(3) if D(a)>PRB else 0),0))
    for a in np.arange(-60,64,11.): L_.append((D(a+4),1))                    # второй ряд — от макушки назад
    for k,(a0,row) in enumerate(L_):
        side=1 if a0>PRB else -1; low=abs(a0)>D(50); s0=e0(a0)+D(1.5) if not row else D(78+rn.uniform(-6,6)); s1=D(118+rn.uniform(-8,8)) if not row else D(188+rn.uniform(-8,6))
        sw=side*D(15 if not low else 4)*(1 if not row else .5)+D(rn.uniform(-2,2)); wd=D(7.0 if not row else 8.2)*rn.uniform(.9,1.15); H=(.0135 if not low else .0060)*rn.uniform(.85,1.15)*(1 if not row else .72)
        if side>0: H*=.62
        n=9; vs=[]
        for i in range(n):
            s=i/(n-1); e=s0+(s1-s0)*s; a=a0+sw*s; r=min(1,s/.16); up=(1-(1-r)**2)*(1-.55*s)+(.35*math.exp(-((s-.20)/.13)**2) if not row and not low else 0); w_=wd*(.55+.45*min(1,s/.2))*(1 if s<.7 else 1-(s-.7)/.3*.8)
            for u,h in((-1,.0030),(-.45,.0030+H*up*.82),(.20,.0030+H*up),(.75,.0030+H*up*.62),(1,.0028)):
                p,d=skul(a+u*w_/max(math.cos(a),.45),e); vs.append(p+d*h)
        q=[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n-1) for j in range(4)]+[(4,3,2,1,0),tuple((n-1)*5+j for j in range(5))]
        o=mesh("lock",vs,q,C["hair"] if k%3 else C["hair2"]); O.append(o)
    for o in O: o.matrix_world=X@o.matrix_world
    return O
def krasky():
    return dict(skin=mat("skin",hexc("bf8767"),.55,Subsurface_Weight=.08,Subsurface_Radius=(.02,.008,.004),Subsurface_Scale=.2),hair=mat("hair",hexc("a5804f"),.40),hair2=mat("hair2",hexc("8f6b3e"),.42),hairb=mat("hairb",hexc("6e5230"),.6),brow=mat("brow",hexc("4d3520"),.6),
      white=mat("white",hexc("a59a90"),.4),iris=mat("iris",hexc("20262c"),.25),blik=mat("blik",hexc("fff4e0"),.2,Emission_Color=(1,.9,.75,1),Emission_Strength=.5),lid=mat("lid",hexc("9c6a50"),.6))
if __name__=="__main__":
    import sys
    bpy.ops.wm.open_mainfile(filepath="s1.blend"); h=bpy.data.objects["Head - Planar"]; h.modifiers[0].levels=h.modifiers[0].render_levels=4; hm=bake(h)
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    golova(hm,krasky()); w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.25,.25,.35,1); w.node_tree.nodes["Background"].inputs[1].default_value=.5
    area("k",(.5,-.6,.6),(0,0,0),.25,9,(1,.85,.7)); area("r",(-.6,.5,.3),(0,0,0),.3,8,(.6,.7,1))
    cam((0,-.9,.03),(0,0,.02),85,w=800,h=900); rend("g1.png",80,24); cam((.55,-.7,.06),(0,0,.02),85,w=800,h=900); rend("g2.png",80,24)
