# кожа рук: живая неровность цвета — суставы и кончики пальцев теплее, без «пластилина»
handskin=skin.copy();handskin.name='Skin.hand'
nt=handskin.node_tree;P=nt.nodes['Principled BSDF']
tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0])
mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[1].default_value=-17.5;mp.inputs[2].default_value=5.0
nt.links.new(sp.outputs[1],mp.inputs[0])
rr=nt.nodes.new('ShaderNodeValToRGB');cr=rr.color_ramp;cr.interpolation='EASE'
base=sel('c58b73','d28c65','e1a877')
stops=[(0,'d08270'),(.07,'cc8a74'),(.19,'c47d69'),(.27,base),(.36,'c17a67'),(.46,base),(1,base)]
cr.elements[0].position=stops[0][0];cr.elements[0].color=rgb(stops[0][1])
cr.elements[1].position=stops[1][0];cr.elements[1].color=rgb(stops[1][1])
for p,c in stops[2:]:
 e=cr.elements.new(p);e.color=rgb(c)
nt.links.new(mp.outputs[0],rr.inputs[0]);nt.links.new(rr.outputs[0],P.inputs['Base Color'])
handcrease=material('Blush.crease',sel('b27561','a9673f','b86f45'),.62)

# ткань: лёгкая неровность цвета вместо идеально ровной «лепки»
if os.getenv('WEAVE','1')!='0':
 for mm in [navy]:
  base_=tuple(mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)
  n2=mm.node_tree;Pq=n2.nodes['Principled BSDF']
  tq=n2.nodes.new('ShaderNodeTexCoord');nz=n2.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=float(os.getenv('WSC','38'));nz.inputs['Detail'].default_value=6
  n2.links.new(tq.outputs['Object'],nz.inputs[0])
  rq=n2.nodes.new('ShaderNodeValToRGB');rq.name='Wool weave'
  k=float(os.getenv('WK','.13'))
  rq.color_ramp.elements[0].position=.3;rq.color_ramp.elements[0].color=tuple(c*(1-k) for c in base_[:3])+(1,)
  rq.color_ramp.elements[1].position=.7;rq.color_ramp.elements[1].color=tuple(c*(1+k) for c in base_[:3])+(1,)
  n2.links.new(nz.outputs['Fac'],rq.inputs[0]);n2.links.new(rq.outputs[0],Pq.inputs['Base Color'])
