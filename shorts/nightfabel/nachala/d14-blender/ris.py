"""рисованный человек в объёмной сцене: тона по направлению света + линии, без пересвета и шума"""
from hi import *
from mathutils.bvhtree import BVHTree
CAMP=V((.045,-1.60,1.545)); KEY=V((.62,-.62,.50)).normalized()
_O=np.load("obr.npz"); _OX,_OY=_O["X"],_O["Y"]
def lin(h):
    """цвет как на экране -> свет, который даст ровно его после цветокоррекции сцены"""
    c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); d=((_OY-c)**2).sum(1); k=np.argsort(d)[:6]; w=1/(d[k]+1e-7); return (_OX[k]*w[:,None]).sum(0)/w.sum()
def rebra(me):
    e=np.empty(len(me.edges)*2,int); me.edges.foreach_get("vertices",e); return e.reshape(-1,2)
def gladko(P,E,n,lam=.5,w=None):
    d=np.zeros(len(P)); np.add.at(d,E.ravel(),1); d=np.maximum(d,1)
    for _ in range(n):
        A=np.zeros_like(P); np.add.at(A,E[:,0],P[E[:,1]]); np.add.at(A,E[:,1],P[E[:,0]]); D=lam*(A/d[:,None]-P); P=P+(D if w is None else D*w[:,None])
    return P
def normali(me,P):
    o=np.empty(len(P)*3); me.vertices.foreach_get("co",o); me.vertices.foreach_set("co",P.astype(float).ravel()); me.update(); n=np.empty(len(P)*3); me.vertex_normals.foreach_get("vector",n); me.vertices.foreach_set("co",o); me.update(); return n.reshape(-1,3)
def vek(me,n,v): a=me.attributes.get(n) or me.attributes.new(n,"FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",np.asarray(v,np.float32).ravel())
def chis(me,n,v): a=me.attributes.get(n) or me.attributes.new(n,"FLOAT","POINT"); a.data.foreach_set("value",np.asarray(v,np.float32).ravel())
def ton(n,tona,rim=("ff6a45","ffd9a0"),img=None,sila=1.,maska=None,rimw=.5):
    """tona: [(порог, цвет)] от тени к свету; порог - косинус угла к свету"""
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.remove(N["Principled BSDF"]); mt=lambda op,a,b=None,c=None:_m(N,L,op,a,b,c)
    at=N.new("ShaderNodeAttribute"); at.attribute_name="nn"; dt=N.new("ShaderNodeVectorMath"); dt.operation="DOT_PRODUCT"; L.new(at.outputs["Vector"],dt.inputs[0]); dt.inputs[1].default_value=KEY
    sh=N.new("ShaderNodeAttribute"); sh.attribute_name="ten"; d=mt("SUBTRACT",dt.outputs["Value"],mt("MULTIPLY",sh.outputs["Fac"],1.6)); u=mt("MULTIPLY_ADD",d,.5,.5)
    r=N.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=0; e[0].color=(*lin(tona[0][1]),1); e[1].position=1; e[1].color=(*lin(tona[-1][1]),1)
    for i in range(1,len(tona)):
        p=.5+.5*tona[i][0]; a=e.new(p-.006); a.color=(*lin(tona[i-1][1]),1); b=e.new(p+.006); b.color=(*lin(tona[i][1]),1)
    L.new(u,r.inputs[0]); c=r.outputs[0]
    if img:
        q=N.new("ShaderNodeAttribute"); q.attribute_name="uvl"; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(__import__("os").path.abspath(img),check_existing=True); t.extension="CLIP"; L.new(q.outputs["Vector"],t.inputs[0]); z=N.new("ShaderNodeSeparateXYZ"); L.new(q.outputs["Vector"],z.inputs[0]); x=N.new("ShaderNodeMix"); x.data_type="RGBA"; L.new(mt("MULTIPLY",t.outputs["Alpha"],z.outputs[2]),x.inputs["Factor"]); L.new(c,x.inputs[6])
        k=N.new("ShaderNodeMix"); k.data_type="RGBA"; k.blend_type="MULTIPLY"; k.inputs["Factor"].default_value=1; L.new(t.outputs[0],k.inputs[6]); g=N.new("ShaderNodeMapRange"); L.new(u,g.inputs[0]); g.inputs[1].default_value=.35; g.inputs[2].default_value=.60; g.inputs[3].default_value=.66; g.inputs[4].default_value=1; L.new(g.outputs[0],k.inputs[7]); L.new(k.outputs[2],x.inputs[7]); c=x.outputs[2]
    rma=N.new("ShaderNodeAttribute"); rma.attribute_name="rm"; lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5
    for h,dr in zip(rim or (),(V((-.85,.25,.45)),V((.85,.35,.40)))):      # цветной контур света: слева бар красный, справа лампа
        v=N.new("ShaderNodeVectorMath"); v.operation="DOT_PRODUCT"; L.new(at.outputs["Vector"],v.inputs[0]); v.inputs[1].default_value=dr.normalized(); g=mt("MULTIPLY",mt("SMOOTH",v.outputs["Value"],.52,.56),mt("SMOOTH",lw.outputs["Facing"],rimw,rimw+.05)); x=N.new("ShaderNodeMix"); x.data_type="RGBA"; L.new(mt("MULTIPLY",g,mt("MULTIPLY",rma.outputs["Fac"],.78)),x.inputs["Factor"]); L.new(c,x.inputs[6]); x.inputs[7].default_value=(*lin(h),1); c=x.outputs[2]
    em=N.new("ShaderNodeEmission"); em.inputs[1].default_value=sila; L.new(c,em.inputs[0]); out=em.outputs[0]
    if maska:
        a=N.new("ShaderNodeAttribute"); a.attribute_name=maska; x=N.new("ShaderNodeMixShader"); tr=N.new("ShaderNodeBsdfTransparent"); L.new(mt("SMOOTH",a.outputs["Fac"],-.0003,.0003),x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(out,x.inputs[2]); out=x.outputs[0]
    L.new(out,N["Material Output"].inputs[0]); return m
def _m(N,L,op,a,b=None,c=None):
    if op=="SMOOTH": q=N.new("ShaderNodeMapRange"); q.interpolation_type="SMOOTHSTEP"; L.new(a,q.inputs[0]); q.inputs[1].default_value=b; q.inputs[2].default_value=c; return q.outputs[0]
    q=N.new("ShaderNodeMath"); q.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if isinstance(v,(int,float)): q.inputs[i].default_value=v
        else: L.new(v,q.inputs[i])
    return q.outputs[0]
def ploskiy(n,h,sila=1.):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.remove(N["Principled BSDF"]); e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(*lin(h),1); e.inputs[1].default_value=sila; L.new(e.outputs[0],N["Material Output"].inputs[0]); return m
def kontur_mat(h="1d0f14"):
    m=ploskiy("kontur_"+h,h); N=m.node_tree.nodes; L=m.node_tree.links; e=[x for x in N if x.type=="EMISSION"][0]; g=N.new("ShaderNodeNewGeometry"); t=N.new("ShaderNodeBsdfTransparent"); x=N.new("ShaderNodeMixShader"); L.new(g.outputs["Backfacing"],x.inputs[0]); L.new(e.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],N["Material Output"].inputs[0]); return m
def narisovat(o,m,it=4,w=None,lin_=.0011,KM=None,bvh=None,nn=None,ten=True,rm=None,sgl=5):
    """готовит сетку: сглаженные нормали, падающая тень, контур"""
    me=o.data; P=np.empty(len(me.vertices)*3); me.vertices.foreach_get("co",P); P=P.reshape(-1,3); E=rebra(me); n=normali(me,gladko(P,E,it,.5,w)) if nn is None else nn; vek(me,"nn",n)
    if bvh is not None and ten:
        s=np.array([1. if bvh.ray_cast(V(p)+V(q)*.006+KEY*.004,KEY,.6)[0] else 0. for p,q in zip(P,n)]); s=gladko(s[:,None],E,sgl)[:,0]; s=np.clip((s-.42)/.16,0,1); chis(me,"ten",s)
    else: chis(me,"ten",np.zeros(len(P)))
    chis(me,"rm",np.ones(len(P)) if rm is None else rm)
    me.materials.clear(); me.materials.append(m); me.polygons.foreach_set("use_smooth",np.ones(len(me.polygons),bool)); me.polygons.foreach_set("material_index",np.zeros(len(me.polygons),np.int32))
    if lin_:
        r=normali(me,P); h=o.copy(); h.data=me.copy(); h.name=o.name+"_k"; bpy.context.scene.collection.objects.link(h); h.data.vertices.foreach_set("co",(P+r*lin_).ravel()); h.data.flip_normals(); h.data.update(); h.data.materials.clear(); h.data.materials.append(KM); h.visible_shadow=False; h.visible_diffuse=False
    return o
