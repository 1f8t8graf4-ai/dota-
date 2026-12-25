# собирает вторую версию шефа из файлов ChatGPT точечными заменами
import re
def rep(src,dst,pairs):
    s=open(src).read()
    for a,b in pairs:
        assert a in s,(src,a[:60])
        s=s.replace(a,b)
    open(dst,'w').write(s)
# руки: тоньше пальцы, суставы, без ногтей, меньше «пластилина», рукава не «качок»
rep('gesture.py','gesture2.py',[
 # пальцы: тоньше, с утолщением в суставах и сужением между ними
 ("shape([(x,-7.3,2.91,r*1.3),(x,-9.2,2.77,r*1.068),(x*.48+.52*fx,-11.8+.36*j,2.56,r*1.05),(fx,-l+2,1.568,r*.928),(fx,-l,r*.831,r*.833),(fx,-l-.544,r*.741,.5),(fx,-l-.723,r*.7,.075)])",
  "r*=FT;m1=x*.74+.26*fx;m2=x*.24+.76*fx\n  shape([(x,-7.3,2.91,r*1.22),(x,-9.0,2.8,r*1.0),(m1,-10.4+.18*j,2.7,r*.9),(x*.48+.52*fx,-11.8+.36*j,2.56,r*.98),(m2,(-11.8+.36*j-l+2)/2,2.06,r*.84),(fx,-l+2,1.568,r*.9),(fx,-l+.9,1.2,r*.8),(fx,-l,r*.831,r*.74),(fx,-l-.544,r*.741,.46),(fx,-l-.723,r*.7,.075)])"),
 ("hands=[];upper=[];lower=[]","hands=[];upper=[];lower=[];FT=.9"),
 ("mod.factor=.76;mod.iterations=6","mod.factor=.5;mod.iterations=3"),
 ("dec.ratio=.246","dec.ratio=.42"),
 ("o.data.materials.clear();o.data.materials.append(skin)","o.data.materials.clear();o.data.materials.append(handskin)"),
 # ногти прячем (по ним считается сгиб пальцев)
 ("  orb('Nail',(fx,-l+.36,1.615*r+.26),(.643*r,.78*r,.128),nail,hand,(.42,0,0),N=16)",
  "  orb('Nail',(fx,-l+.36,1.615*r+.26),(.643*r,.78*r,.128),nail,hand,(.42,0,0),N=16).hide_render=True"),
 (" orb('Thumb nail',(-s*7.146,-9.68,1.958),(.68,.77,.214),nail,hand,(.29,-s*.35,-s*.55),N=16)",
  " orb('Thumb nail',(-s*7.146,-9.68,1.958),(.68,.77,.214),nail,hand,(.29,-s*.35,-s*.55),N=16).hide_render=True"),
 # складки на суставах — цветом кожи в тени, не линией
 ("curve('Crease',[(k-.65,-11.73+.36*j+q*.206,2.38+r,.05),(k,-11.82+.36*j+q*.206,2.56+r*1.053,.88),(k+.65,-11.71+.36*j+q*.206,2.39+r,.04)],.053,skin2,hand)",
  "curve('Crease',[(k-.5,-11.73+.36*j+q*.206,2.3+r,.05),(k,-11.82+.36*j+q*.206,2.48+r*1.0,.7),(k+.5,-11.71+.36*j+q*.206,2.31+r,.04)],.036,handcrease,hand)"),
 # рукава уже: было как у качка
 ("  def sleeve(u,v):\n   a=2*pi*u;z,r=profile_[round(v*(len(profile_)-1))];r*=1+",
  "  def sleeve(u,v):\n   a=2*pi*u;z,r=profile_[round(v*(len(profile_)-1))];r*=(float(os.getenv('SLV','.72')) if part=='Jacket' else float(os.getenv('SLV2','.8')))*(1+.0*v);r*=1+"),
 ("cyl('Cuff',(0,0,.235),.046,.053,shirt,lo,b=.003)","cyl('Cuff',(0,0,.235),.043,.053,shirt,lo,b=.003)"),
 ("cyl('Cuff trim',(0,0,.2595),.0461,.001,white,lo)","cyl('Cuff trim',(0,0,.2595),.0431,.001,white,lo)"),
 ("orb('Horn button',(s*.048,.033,.212-j*.021),(.008,.009,.009),black,lo,N=16)","orb('Horn button',(s*.041,.03,.212-j*.021),(.007,.008,.008),black,lo,N=16)"),
])
# корпус: плечи покатые, грудь не «бочкой», вес в живот
rep('suit.py','suit2.py',[
 ("tor=[(.5,.18,.16),(.74,.214,.188),(.845,.254,.223),(.957,.257,.212),(1.068,.256,.171),(1.11,.26,.144),(1.144,.21,.115),(1.152,.152,.091),(1.19,.08,.066)]",
  "tor=[(.5,.19,.17),(.74,.232,.214),(.845,.24,.222),(.957,.226,.196),(1.068,.214,.16),(1.11,.2,.136),(1.144,.172,.11),(1.152,.13,.088),(1.19,.08,.066)]"),
])
rep('motion.py','motion2.py',[("S=r.to_matrix()@V((s*.226,0,1.034))+p","S=r.to_matrix()@V((s*.19,0,1.03))+p"),("out=V((s*.69,.09,-.78))","out=V((s*.48,.22,-.85))")])
rep('build.py','build2.py',[("'suit','desk','room','gesture','flex','motion','shading','hcam','shoot'","'suit2','desk','room','skin2','gesture2','flex','motion2','fix2','shading','hcam','shoot'")])
# меньше «восковой» плёнки на коже
rep('shading.py','shading2.py',[
 ("gain=.324 if isSkin else","gain=float(os.getenv('SKG','.2')) if isSkin else"),
 ("mathn('MULTIPLY',mathn('MAXIMUM',mathn('SUBTRACT',direct,.419),0),1.26)","mathn('MULTIPLY',mathn('MAXIMUM',mathn('SUBTRACT',direct,.419),0),(float(os.getenv('SKF','.6')) if isSkin else 1.26))"),
])
s=open('build2.py').read().replace("'fix2','shading','hcam'","'fix2','shading2','look2','hcam'");open('build2.py','w').write(s)
s=open('shading2.py').read()
a=" if isWool:\n  steps=[(v,tuple(t*(1.15 if not C else 1.06) for t in c)) for v,c in steps]"
assert a in s
s=s.replace(a," if os.getenv('CEL') and A:\n  steps=[(0,(.2,.178,.234)),(.44,(.24,.21,.27)),(.475,(.56,.52,.6)),(.7,(.98,.92,.86)),(.735,(1.25,1.13,1.0)),(.9,(1.33,1.2,1.06)),(1,(1.45,1.3,1.1))]\n"+a)
open('shading2.py','w').write(s)
s=open('skin2.py').read()
if 'Wool weave' not in s:
 s+="""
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
"""
open('skin2.py','w').write(s)
# вечер в кабинете: Сити на закате, тёплый свет из окна, холодные тени
rep('room.py','room2.py',[
 ("tone.inputs[0].default_value=sel(.115,.23,.365)","tone.inputs[0].default_value=(1.0 if os.getenv('DUSK') else sel(.115,.23,.365))\nif os.getenv('DUSK'):tone.blend_type='MULTIPLY';node.nodes.get('Emission').inputs[1].default_value=float(os.getenv('DUSKE','.95'))"),
 ("tone.inputs[2].default_value=rgb(sel('c9e2f8','89cee7','dae7dd'))","tone.inputs[2].default_value=rgb(os.getenv('DUSKC','ffa070') if os.getenv('DUSK') else sel('c9e2f8','89cee7','dae7dd'))"),
])
s=open('build2.py').read().replace("'desk','room',","'desk','room2',");open('build2.py','w').write(s)
s=open('shading2.py').read()
a=" if isWool:\n  steps=[(v,tuple(t*(1.15 if not C else 1.06) for t in c)) for v,c in steps]"
s=s.replace(a,a+"""
 if os.getenv('DUSK'):
  dk=float(os.getenv('DUSK'))
  def _w(c,i,n):
   k=i/(n-1);sh=(1-dk*.16,1-dk*.12,1+dk*.06);li=(1+dk*.12,1-dk*.02,1-dk*.16)
   return tuple(c[j]*(sh[j]*(1-k)+li[j]*k) for j in range(3))
  steps=[(v,_w(c,i,len(steps))) for i,(v,c) in enumerate(steps)]""",1)
b="shine=ramp(rim,[(.61 if A else edger-.02,(0,0,0)),(.81 if A else edger,(gain*.19,gain*.34,gain*.46)),(.954,(gain*.91,gain*.99,gain))])"
assert b in s
s=s.replace(b,"shine=ramp(rim,[(.61 if A else edger-.02,(0,0,0)),(.81 if A else edger,((gain*.5,gain*.28,gain*.14) if os.getenv('DUSK') else (gain*.19,gain*.34,gain*.46))),(.954,((gain*1.5,gain*.8,gain*.38) if os.getenv('DUSK') else (gain*.91,gain*.99,gain)))])")
open('shading2.py','w').write(s)
