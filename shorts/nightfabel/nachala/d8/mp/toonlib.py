# мультяшный свет и контур — общие для людей и мест
import bpy,os
from mathutils import Vector as V
def rgb(h):
    if not isinstance(h,str):return h
    return tuple((int(h[k:k+2],16)/255)**2.2 for k in (0,2,4))+(1,)
# ——— мультяшный свет: один ключевой свет, холодная тень, тёплый край ———
KEY=V(tuple(float(x) for x in os.getenv('KEY','-.55,-.7,.55').split(','))).normalized()
RIM=V(tuple(float(x) for x in os.getenv('RIMD','.75,.45,.35').split(','))).normalized()
RIMC=rgb(os.getenv('RIMC','ffb27a'))
def toon(name,color=None,attr=None,shade=(.55,.5,.62),lite=(1.06,1.0,.93),soft=.06,rim=.35,mid=.47,spec=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;Lk=nt.links;N.clear()
    out=N.new('ShaderNodeOutputMaterial');em=N.new('ShaderNodeEmission');Lk.new(em.outputs[0],out.inputs[0])
    geo=N.new('ShaderNodeNewGeometry')
    d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';Lk.new(geo.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=KEY
    mp=N.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;mp.inputs[2].default_value=1;Lk.new(d.outputs['Value'],mp.inputs[0])
    rr=N.new('ShaderNodeValToRGB');cr=rr.color_ramp;cr.interpolation='EASE'
    e0,e1=cr.elements[0],cr.elements[1];e0.position=mid-soft;e0.color=(*shade,1);e1.position=mid+soft;e1.color=(*lite,1)
    e=cr.elements.new(.88);e.color=(lite[0]*1.06,lite[1]*1.05,lite[2]*1.03,1)
    Lk.new(mp.outputs[0],rr.inputs[0])
    if attr:
        a=N.new('ShaderNodeAttribute');a.attribute_name=attr;base=a.outputs['Color']
    else:
        rgbn=N.new('ShaderNodeRGB');rgbn.outputs[0].default_value=rgb(color);base=rgbn.outputs[0]
    mul=N.new('ShaderNodeMix');mul.data_type='RGBA';mul.blend_type='MULTIPLY';mul.inputs[0].default_value=1
    Lk.new(base,mul.inputs[6]);Lk.new(rr.outputs[0],mul.inputs[7])
    res=mul.outputs[2]
    if rim:
        d2=N.new('ShaderNodeVectorMath');d2.operation='DOT_PRODUCT';Lk.new(geo.outputs['Normal'],d2.inputs[0]);d2.inputs[1].default_value=RIM
        lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.3
        k=N.new('ShaderNodeMath');k.operation='MULTIPLY';Lk.new(lw.outputs['Facing'],k.inputs[0]);Lk.new(d2.outputs['Value'],k.inputs[1])
        rr2=N.new('ShaderNodeValToRGB');c2=rr2.color_ramp;c2.elements[0].position=.32;c2.elements[0].color=(0,0,0,1);c2.elements[1].position=.4;c2.elements[1].color=(RIMC[0]*rim,RIMC[1]*rim,RIMC[2]*rim,1)
        Lk.new(k.outputs[0],rr2.inputs[0])
        ad=N.new('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=1;Lk.new(res,ad.inputs[6]);Lk.new(rr2.outputs[0],ad.inputs[7]);res=ad.outputs[2]
    if spec:
        h=N.new('ShaderNodeVectorMath');h.operation='DOT_PRODUCT';Lk.new(geo.outputs['Normal'],h.inputs[0]);h.inputs[1].default_value=(KEY+V((0,-1,0))).normalized()
        rs=N.new('ShaderNodeValToRGB');c3=rs.color_ramp;c3.elements[0].position=.93;c3.elements[0].color=(0,0,0,1);c3.elements[1].position=.96;c3.elements[1].color=(spec,spec,spec,1)
        Lk.new(h.outputs['Value'],rs.inputs[0])
        ad2=N.new('ShaderNodeMix');ad2.data_type='RGBA';ad2.blend_type='ADD';ad2.inputs[0].default_value=1;Lk.new(res,ad2.inputs[6]);Lk.new(rs.outputs[0],ad2.inputs[7]);res=ad2.outputs[2]
    Lk.new(res,em.inputs[0]);return m
def ink_mat(c='2a1d22'):
    m=bpy.data.materials.new('Тушь');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear()
    out=N.new('ShaderNodeOutputMaterial');g=N.new('ShaderNodeNewGeometry');mx=N.new('ShaderNodeMixShader');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=rgb(c);tr=N.new('ShaderNodeBsdfTransparent')
    nt.links.new(g.outputs['Backfacing'],mx.inputs[0]);nt.links.new(em.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);return m
INK=ink_mat()
def outline(o,w=.0016):
    o.data.materials.append(INK);mi=len(o.data.materials)-1
    md=o.modifiers.new('Тушь','SOLIDIFY');md.thickness=w;md.offset=1;md.use_flip_normals=True;md.material_offset=mi;md.use_rim=False
