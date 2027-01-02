# детальное тело: низкая сетка b (поза покоя или любая поза) + скульпт из набора
from lib import *
def podrobno(verts=None,lev=3):
    """verts - 10582 вершины в нужной позе (или None - покой); -> вершины и четырёхугольники детальной сетки"""
    with bpy.data.libraries.load("s1.blend") as (s,d): d.objects=["GEO-body_male_realistic"]
    b=d.objects[0]; bpy.context.scene.collection.objects.link(b); b.parent=None; b.matrix_world=M(); me=b.data
    if verts is not None: me.vertices.foreach_set("co",np.asarray(verts,float).ravel()); me.update()
    for m in b.modifiers: m.show_render=m.show_viewport=m.type=="MULTIRES"; 
    for m in b.modifiers:
        if m.type=="MULTIRES": m.levels=m.render_levels=lev
    dg=bpy.context.evaluated_depsgraph_get(); e=b.evaluated_get(dg); x=e.to_mesh(); n=len(x.vertices); P=np.empty(n*3); x.vertices.foreach_get("co",P); q=np.empty(len(x.loops),int); x.loops.foreach_get("vertex_index",q); assert len(q)==4*len(x.polygons)
    bpy.data.objects.remove(b); return P.reshape(-1,3),q.reshape(-1,4)
def kusok(P,F,keep):
    """часть сетки по маске вершин"""
    f=F[keep[F].all(1)]; u=np.unique(f); ix=-np.ones(len(P),int); ix[u]=np.arange(len(u)); return P[u],ix[f],u
def setka(n,P,F,m=None,flat=False):
    me=bpy.data.meshes.new(n); me.vertices.add(len(P)); me.vertices.foreach_set("co",np.asarray(P,float).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set("vertex_index",F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start",np.arange(len(F),dtype=np.int32)*4); me.update(calc_edges=True); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    me.polygons.foreach_set("use_smooth",np.full(len(F),not flat)); return o
