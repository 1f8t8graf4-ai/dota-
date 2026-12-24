# Analytic lights in world space with separate tonal curves for each material.
# They are stored as ordinary nodes and evaluated inside Cycles.
def paint(m):
 nt=m.node_tree;P=nt.nodes.get('Principled BSDF')
 if not P or m.name.startswith(('Spandrel','Sunrise')):return
 def node(kind):return nt.nodes.new('ShaderNode'+kind)
 def inp(inlet,v):
  if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,inlet)
  else:inlet.default_value=v
 def vec(op,a,b):
  q=node('VectorMath');q.operation=op;inp(q.inputs[0],a);inp(q.inputs[1],b)
  return q.outputs[1 if op in ['DISTANCE','DOT_PRODUCT'] else 0]
 def ramp(t,stops):
  q=node('ValToRGB');rr=q.color_ramp;rr.interpolation='LINEAR';rr.elements.remove(rr.elements[1])
  for j,(v,c) in enumerate(stops):
   el=rr.elements.new(v) if j else rr.elements[0];el.position=v;el.color=rgb(c) if isinstance(c,str) else (*c,1)
  inp(q.inputs[0],t);return q.outputs[0]
 def mathn(op,v,b):
  q=node('Math');q.operation=op;inp(q.inputs[0],v);inp(q.inputs[1],b);return q.outputs[0]
 def mul(a,b):return vec('MULTIPLY',a,b)
 def add(a,b):return vec('ADD',a,b)
 def dot01(a,b):return mathn('ADD',mathn('MULTIPLY',vec('DOT_PRODUCT',a,b),.5),.5)
 def times(a,b):
  q=node('VectorMath');q.operation='SCALE';inp(q.inputs[0],a);inp(q.inputs['Scale'],b);return q.outputs[0]
 def coords(o):
  q=node('TexCoord');q.object=o;return q.outputs['Object']
 def contact(col,ctr,v,r,k):
  l=vec('LENGTH',mul(vec('SUBTRACT',ctr,v),tuple(1/t for t in r)),(0,0,0))
  l=l.node.outputs['Value']
  return mul(col,ramp(l,[(.05,(1-k,)*3),(.46,(1-k*.7,)*3),(1,(1.,)*3)]))
 def col0():
  if P.inputs[0].is_linked:return P.inputs[0].links[0].from_socket
  return tuple(P.inputs[0].default_value[:3])
 geoN=node('NewGeometry');n=geoN.outputs['Normal'];view=geoN.outputs['Incoming']
 matName=m.name.split('.')[0]
 isSkin=matName in ['Skin','Blush','Nail','Vermilion','Upper lip']
 isWool=matName in ['Wool','Grosgrain','Silk','Oxblood','Seam']
 metal=P.inputs['Metallic'].default_value>.5
 col=col0()
 direct=dot01(n,(.764,-.398,.505))
 rim=dot01(n,(-.867,.335,.37))
 fres=vec('DOT_PRODUCT',n,view)
 if A:
  steps=[(0,(.11,.085,.127)),(.407,(.20,.178,.234)),(.52,(.47,.435,.514)),(.76,(1.13,1.05,.954)),(.92,(1.43,1.265,1.097)),(1,(1.58,1.43,1.18))]
 elif B:
  steps=[(0,(.169,.126,.184)),(.487,(.247,.175,.273)),(.502,(.597,.515,.531)),(.656,(.65,.558,.54)),(.677,(1.25,1.073,.85)),(.853,(1.352,1.135,.91)),(.878,(1.61,1.425,1.217))]
 else:
  steps=[(.05,(.404,.323,.34)),(.406,(.423,.312,.345)),(.416,(1.165,1.09,.944)),(.809,(1.165,1.09,.944)),(.819,(1.41,1.33,1.124))]
 if isWool:
  steps=[(v,tuple(t*(1.15 if not C else 1.06) for t in c)) for v,c in steps]
 if metal:
  steps=[(0,(.25,.25,.29)),(.35,(.61,.51,.5)),(.449,(.225,.212,.233)),(.491,(1.6,1.48,1.21)),(.51,(2.25,2.1,2.0)),(.546,(.53,.48,.41)),(.75,(.95,.87,.8)),(.786,(2.7,2.45,2.31)),(.81,(1.58,1.51,1.52)),(.986,(.48,.41,.38))]
 if matName in ['Stone','Ivory','Aerial perspective','Reflectors']:
  result=add(times(col,.77),(.139,.17,.19))
 elif matName in ['Spark','Opal']:result=times(col,2.05)
 elif matName in ['Ink','Creases','Pupil','Iris','Sclera','Warm shadow','Brow','Part','Optics','Readers']:
  result=times(col,.876 if matName!='Sclera' else .79)
 else:
  result=mul(col,ramp(direct,steps))
  edger=.773 if B else .821
  gain=.324 if isSkin else .14 if isWool or m==leath else .221
  if C:gain*=.61
  shine=ramp(rim,[(.61 if A else edger-.02,(0,0,0)),(.81 if A else edger,(gain*.19,gain*.34,gain*.46)),(.954,(gain*.91,gain*.99,gain))])
  result=add(result,shine)
  # hair light and anti-plastic film response
  if isSkin or isWool:
   frescurve=ramp(fres,[(0,(.96,.736,.47)),(.084,(.93,.75,.49)),(.359 if A else .121,(0,0,0))])
   result=add(result,times(frescurve,mathn('MULTIPLY',mathn('MAXIMUM',mathn('SUBTRACT',direct,.419),0),1.26)))
   if C:result=mul(result,ramp(fres,[(.086,(.38,.36,.47)),(.097,(1,1,1))]))
  if matName=='Agreement':
   result=times(col,.931)
  if matName in ['Walnut' ,'Pine green','Cotton paper','Agreement','Morocco','Burl']:
   pos=geoN.outputs['Position']
   result=contact(result,coords(hands[0]),(0,-7.7,.0),(9.8,13.2,5.3),.82)
   result=contact(result,coords(hands[1]),(0,-7.7,.0),(9.8,13.2,5.3),.82)
   result=contact(result,pos,(-.339,-.641,.795),(.099,.094,.056),.856)
   result=contact(result,pos,(.227,-.637,.795),(.048,.151,.03),.45)
   result=contact(result,pos,(.422,-.49,.79),(.11,.084,.06),.778)
   result=contact(result,pos,(-.525,-.62,.79),(.133,.14,.064),.83)
   for h_ in povhands:result=contact(result,coords(h_),(0,-7.7,.0),(9.8,13.2,5.3),.8)
   if m==deed or matName=='Pine green':
    for k in range(4):
     result=contact(result,coords(hands[0]),((1.42-k)*2.56,-13.1,.0),(1.72,6.98,3.55),.575)
    result=contact(result,coords(hands[0]),(4.44,-7.16,.0),(3.1,4.6,4.9),.61)
    if m==mat:
     result=contact(result,coords(hands[1]),(.0,-8.34,.0),(6,11.81,3.88),.878)
   if m!=deed:
    result=contact(result,coords(folio),(-.019,-.02,-.008),(.247,.284,.034),.861)
  if m==leath:
   result=contact(result,coords(head),(0,15,0),(19,18,21),.9)
  if isSkin:
   result=contact(result,coords(hands[0]),(0,0,1.05),(4.86,5.63,4.81),.744)
   result=contact(result,coords(hands[1]),(0,0,1.05),(4.86,5.63,4.81),.744)
   result=contact(result,coords(head),(0,-5,-12.8),(9,9,3.8),.64)
  if matName in ['Grosgrain','Cotton','Oxblood','Wool']:
   result=contact(result,coords(head),(0,-12,-12.06),(13,15,9),.712)
  if matName in ['Petrol','Jade','Porcelain','Obsidian','Arabica','Oxhide','Burl']:
   spec=dot01(n,(.48,-.795,.37))
   result=add(result,ramp(spec,[(.93,(0,0,0)),(.984,(.065,.077,.081)),(.997,(.415,.377,.32))]))
 if matName in ['Wool','Grosgrain','Silk','Oxblood','Cotton','Oxhide','Porcelain','Pine green']:
  pos=geoN.outputs['Position'];h=vec('DOT_PRODUCT',pos,(0.,0.,1.))
  h=mathn('SUBTRACT',h,.73)
  result=mul(result,ramp(h,[(0,(.42,.51,.64)),(.12,(.62,.75,.86)),(.407,(1,1,1))]))
 if matName=='Oxhide':result=times(result,.755)
 em=node('Emission');inp(em.inputs[0],result);inp(nt.nodes['Material Output'].inputs['Surface'],em.outputs[0]);m.cycles.emission_sampling='NONE'
 # readable node placement
 seen={}
 def arrange(q,z):
  if q in seen and seen[q]>=z:return
  seen[q]=z
  for s in q.inputs:
   for l in s.links:arrange(l.from_node,z+1)
 arrange(nt.nodes['Material Output'],0);yy={}
 for q,z in seen.items():
  q.location=(560-z*268,yy.get(z,240));yy[z]=yy.get(z,240)-415
for material_ in list(bpy.data.materials):
 if material_.use_nodes:paint(material_)
