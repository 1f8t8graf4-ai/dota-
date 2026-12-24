# Render the office skyline and apply a lens blur in the compositor
import os
style='A';A=True;B=C=False
def sel(x,y,z):return x
def readscript(name):exec(compile(open(name+'.py').read(),name+'.py','exec'),globals())
readscript('base');readscript('visual')
oak=wood;mat=navy;warm=white
exec(open('city_s.py').read().split('# casement')[0])
for m in [haze,fog,limestone,sp]:
 t=m.node_tree;P=t.nodes.get('Principled BSDF');q=t.nodes.new('ShaderNodeEmission')
 q.inputs[0].default_value=m.diffuse_color;q.inputs[1].default_value=1.1;t.links.new(q.outputs[0],t.nodes['Material Output'].inputs[0])
skycamera=camera('City',(0,-2.14,1.466),(0,10,1.466),32,0)
scene.cycles.samples=2
scene.render.resolution_x=1440;scene.render.resolution_y=1440
scene.use_nodes=True
nt=scene.node_tree;nt.nodes.clear();q=nt.nodes.new('CompositorNodeRLayers');d=nt.nodes.new('CompositorNodeComposite');b=nt.nodes.new('CompositorNodeBlur');b.filter_type='GAUSS';b.size_x=b.size_y=11
nt.links.new(q.outputs[0],b.inputs[0]);nt.links.new(b.outputs[0],d.inputs[0]);render(skycamera,'City')
