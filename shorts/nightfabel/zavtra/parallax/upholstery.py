"""Attach UVs in object space before bag starts moving. Poly Haven CC0 materials."""
import bpy,numpy as np
def bind(o,scale):
    me=o.data
    coords=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',coords)
    idx=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',idx)
    points=coords.reshape(-1,3)[idx]/scale
    norm=np.empty(len(me.polygons)*3,'f');me.polygons.foreach_get('normal',norm)
    n=np.empty(len(me.polygons),'i');me.polygons.foreach_get('loop_total',n)
    axis=np.repeat(abs(norm.reshape(-1,3)).argmax(1),n)
    uv=np.column_stack([np.where(axis==0,points[:,1],points[:,0]),np.where(axis==2,points[:,1],points[:,2])])
    uv+=np.array([.037,.19],dtype='f')
    me.uv_layers.new().data.foreach_set('uv',uv.ravel())
def install(e):
    def texture(material,name,scale,strength,low,high,tint):
        nt=material.node_tree
        n=nt.nodes;L=nt.links.new
        a=n.get('Principled BSDF')
        def src(key):
            m=n.new('ShaderNodeTexImage');m.image=bpy.data.images.load(str(e['out']/f'{name}-{key}.jpg'),check_existing=True)
            if key!='Diffuse':m.image.colorspace_settings.name='Non-Color'
            return m.outputs[0]
        normal=n.new('ShaderNodeNormalMap')
        normal.inputs['Strength'].default_value=strength
        L(src('nor_gl'),normal.inputs['Color']);L(normal.outputs[0],a.inputs['Normal'])
        r=n.new('ShaderNodeMapRange')
        r.inputs[3].default_value=low;r.inputs[4].default_value=high
        L(src('Rough'),r.inputs['Value']);L(r.outputs[0],a.inputs['Roughness'])
        color=n.new('ShaderNodeMixRGB');color.blend_type='MULTIPLY';color.inputs[0].default_value=1
        color.inputs[2].default_value=(*tint,1)
        L(src('Diffuse'),color.inputs[1]);L(color.outputs[0],a.inputs['Base Color'])
        a.inputs['Specular IOR Level'].default_value=.31
        for o in e['s'].objects:
            if o.type=='MESH' and o.data.materials[0]==material:bind(o,scale)
    texture(e['seat'],'brown_leather',.44,1.08,.37,.8,(1.9,1.38,1.23))
    texture(e['hide'],'brown_leather',.44,1.2,.29,.72,(.75,.56,.52))
    texture(e['trim'],'fabric_leather_02',.36,1.32,.27,.68,(.69,.55,.42))
    texture(e['lining'],'denim_fabric',.39,1.35,.54,.91,(.29,.135,.091))
    texture(e['black'],'denim_fabric',.25,1.05,.46,.85,(.19,.12,.10))
    texture(e['rubber'],'brown_leather',.22,.86,.37,.77,(.24,.39,.87))
