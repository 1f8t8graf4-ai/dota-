"""DirectX-free tangent normals, separate roughness, patina. Mapping in real metres."""
from pathlib import Path
import bpy
from upholstery import bind
def surface(scene,m,base,key,repeat,strength,lo,hi,tint,spec=.26):
    n=m.node_tree.nodes
    link=m.node_tree.links.new
    p=n.get("Principled BSDF")
    def channel(s):
        tex=n.new('ShaderNodeTexImage')
        tex.image=bpy.data.images.load(str(Path(base)/f'{key}-{s}.jpg'),check_existing=True)
        if s!='Diffuse':tex.image.colorspace_settings.name='Non-Color'
        return tex.outputs[0]
    normal=n.new('ShaderNodeNormalMap')
    normal.inputs['Strength'].default_value=strength
    link(channel('nor_gl'),normal.inputs['Color']);link(normal.outputs[0],p.inputs['Normal'])
    r=n.new('ShaderNodeMapRange')
    r.inputs[3].default_value=lo;r.inputs[4].default_value=hi
    link(channel('Rough'),r.inputs['Value']);link(r.outputs[0],p.inputs['Roughness'])
    color=n.new('ShaderNodeMixRGB');color.blend_type='MULTIPLY';color.inputs[0].default_value=1
    color.inputs[2].default_value=(*tint,1)
    link(channel('Diffuse'),color.inputs[1]);link(color.outputs[0],p.inputs['Base Color'])
    p.inputs['Specular IOR Level'].default_value=spec
    for ob in scene.objects:
        if ob.type=='MESH' and ob.data.materials[0]==m:
            bind(ob,repeat)
def brushed(m,low=.19,high=.48,amount=.13):
    nodes=m.node_tree.nodes
    link=m.node_tree.links.new
    p=nodes.get("Principled BSDF")
    geom=nodes.new('ShaderNodeTexCoord')
    v=nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY'
    v.inputs[1].default_value=(105,212,1900)
    link(geom.outputs['Object'],v.inputs[0])
    t=nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1
    t.inputs['Detail'].default_value=3
    link(v.outputs[0],t.inputs[0])
    r=nodes.new('ShaderNodeMapRange')
    r.inputs[1].default_value=.23;r.inputs[2].default_value=.76
    r.inputs[3].default_value=low;r.inputs[4].default_value=high
    link(t.outputs[0],r.inputs[0]);link(r.outputs[0],p.inputs['Roughness'])
    b=nodes.new('ShaderNodeBump')
    b.inputs['Distance'].default_value=.000062
    b.inputs['Strength'].default_value=amount
    link(t.outputs[0],b.inputs['Height']);link(b.outputs[0],p.inputs['Normal'])
    if p.inputs.get('Anisotropic'):p.inputs['Anisotropic'].default_value=.22
