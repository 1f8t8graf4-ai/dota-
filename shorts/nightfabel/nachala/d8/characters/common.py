# characters/common.py — общий конструктор героя по устройству face.py ChatGPT (сам face.py не меняется).
# Персонаж (characters/<имя>.py) задаёт словарь HERO: свой профиль черепа, рельеф, глаза и веки по сторонам,
# брови, губы, складки, кожу, линию волос и объём. Выражение (characters/expressions.py) правит HERO до сборки.
def G(s):return exp(-s*s)
def sm(a,b,x):
 t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
def cosi(T,x):
 if x<=T[0][0]:return T[0][1]
 for (x0,y0),(x1,y1) in zip(T,T[1:]):
  if x<=x1:
   t=(x-x0)/(x1-x0);t=t*t*(3-2*t);return y0+(y1-y0)*t
 return T[-1][1]
H_=HERO
head=joint('01 / Head',(0,0,1.309),None,H_.get('rot',(0,0,0)),H_.get('k',.0104))
head.scale.x*=H_.get('sx',1)
prof=H_['prof'];EX=H_['ex']
def relief(x,z):return H_['relief'](x,z)
def profile(z):
 for i in range(len(prof)-1):
  a,b=prof[i],prof[i+1]
  if z<=b[0]+1e-6:
   v=max(0,(z-a[0])/(b[0]-a[0]));t=(1-v)
   left=prof[max(0,i-1)];right=prof[min(len(prof)-1,i+2)]
   return tuple((1+2*v)*t*t*a[j]+(1+2*t)*v*v*b[j]+t*v*(b[0]-a[0])*(t*(b[j]-left[j])/(b[0]-left[0]+1e-9)-v*(right[j]-a[j])/(right[0]-a[0]+1e-9)) for j in (1,2,3))
 return prof[-1][1:]
def fy(x,z):
 rx,ry,cy=profile(z)
 return cy-ry*max(.0001,1-min(1,abs(x)/max(rx,.01))**EX)**(1/EX)+relief(x,z)
def pp(a,z):
 rx,ry,cy=profile(z);x=rx*sin(a)
 return (x,fy(x,z) if cos(a)>0 else cy-ry*cos(a),z)
Z0,Z1=prof[0][0],prof[-1][0]
fmesh=grid('Continuous sculpt',lambda u,v:pp((2*u-1)*pi,Z0+(Z1-Z0)*v),148,137,skin,head,closed=True)
attr=fmesh.data.color_attributes.new(name="Skin tone",type='FLOAT_COLOR',domain='POINT')
SK=H_['skintone'];MO=H_['mouth']
for v in fmesh.data.vertices:
 x,y,z=v.co;u=abs(x)
 blush=.39*G((u-5)/2.3)*G((z+2.6)/2.2)+.32*G(x/2)*G((z+3)/1.7)
 shadow=SK['sock']*G((u-3.4)/2.0)*G((z-.15)/1.32)
 base=V(rgb(H_['colors']['skin'])[:3]).lerp(V(rgb('be5542')[:3]),blush*SK['blush']).lerp(V(rgb('8c433b')[:3]),shadow).lerp(V(rgb('7a6562')[:3]),SK['jaw']*G((z+9.1)/3.0))
 base=base.lerp(V(rgb('793d32')[:3]),SK['crease']*(.30*G((z+4.08)/.75)*G(u/2)+.246*G((z+1.39)/.75)*G((u-3.5)/1.56)+.19*G((u-3.3+.36*(z+5))/.41)*G((z+5.25)/1.75)))
 # плоскости лица: чуть холоднее по краю челюсти и висков, теплее по скуле (рисованная «лепка», не поры)
 base=base.lerp(V(rgb(SK.get('cool','8a6a66'))[:3]),SK.get('planes',0)*(G((u-6.2)/1.3)*G((z+6.5)/3.2)+.7*G((u-6.6)/1.2)*G((z-3.5)/2.5)))
 base=base.lerp(V(rgb(SK.get('warm','e39a78'))[:3]),SK.get('planes',0)*.8*G((u-4.6)/1.5)*G((z+1.9)/1.2))
 if SK.get('stubble'):
  rxz=profile(z)[0]
  beard=sm(-2.6,-4.4,z)*(1-sm(.9,1.02,u/max(rxz,.1)))
  beard=max(beard,sm(.72,.86,u/max(rxz,.1))*sm(2.5,-1.0,z)*sm(-12,-9,z))
  beard*=1-.92*G(x/(MO['w']*1.05))*G((z-MO['z'])/.62)
  beard*=1-.8*G(x/1.9)*G((z+3.75)/.5)*sm(-4.2,-3.6,z)
  base=base.lerp(V(rgb('4e4a4d')[:3]),SK['stubble']*beard)
 if H_.get('hairshade'):base=base.lerp(V(rgb(SK.get('hshade','8f4f3c'))[:3]),H_['hairshade'](x,y,z))
 attr.data[v.index].color=(*base,1)
if H_.get('nsmooth'):
 # нормали лица частично к гладкому эллипсоиду: чистые тени без грязи у носа и щёк (как перенос нормалей)
 k_=H_['nsmooth'];A_,B_,C_=H_.get('ellip',(7.6,9.3,12.0));ns_=[]
 for vt in fmesh.data.vertices:
  x,y,z=vt.co;cy_=profile(max(Z0,min(Z1,z)))[2]
  e=V((x/A_**2,(y-cy_)/B_**2,z/C_**2)).normalized()
  ns_.append(V(vt.normal).lerp(e,k_).normalized())
 fmesh.data.normals_split_custom_set_from_vertices(ns_)
m=skin.copy();n=m.node_tree.nodes.new('ShaderNodeVertexColor');n.layer_name=attr.name;m.node_tree.links.new(n.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);fmesh.data.materials[0]=m
def trace(n,points,d,ma,off=.012):
 return curve(n,[(x,fy(x,z)-off,z,w) for x,z,w in points],d,ma,head)
NS=H_['nose']
def nose(pts):return [(x*NS['w']+NS.get('dx',0),z+NS['dz'],w) for x,z,w in pts]
EAR=H_['ear']
for side in [-1,1]:
 s=side
 if EAR:
  ex=EAR['x'];k=EAR['k'];dx=ex-8.46
  orb('Auricle',(s*ex,-.08,EAR.get('z',-1.3)),(1.32*k,1.27*k,2.53*k),skin,head,(.08,s*.18,-s*.2))
  orb('Concha',(s*(8.73+dx),-1.064,EAR.get('z',-1.3)+.04),(.72*k,.22*k,1.53*k),skin2,head,(.07,s*.27,-s*.26))
  curve('Helix',[(s*(8.16+dx),-1.27,-1.9,.2),(s*(8.32+dx),-1.36,-.54,.9),(s*(9.17+dx),-1.1,.19,1),(s*(9.42+dx),-.8,-.4,.55),(s*(9.22+dx),-1.16,-1.82,.22)],.185*k,skin,head)
 trace('nostril',nose([(s*.43,-3.68,.04),(s*.9,-3.51,1.14),(s*1.35,-3.49,.95),(s*1.64,-3.56,.04)]),NS.get('line',.129)*NS['w'],dark)
 trace('ala',nose([(s*1.75,-2.79,.05),(s*2.03,-3.21,.6),(s*1.92,-3.65,.3),(s*1.56,-3.83,.05)]),.07,fold)
 for f in H_.get('folds',[]):
  nm,pts,d,mk=f
  trace(nm,[(s*x,z,w) for x,z,w in pts],d,{'fold':fold,'skin2':skin2,'dark':dark}[mk])
 # глаза: у каждой стороны своя посадка, размер и вес века
 E=H_['eyes'][s]
 lid=joint('Blink',par=head);globe=joint('Gaze',par=lid)
 ew,ec,eh,ez=E['ew'],E['ec'],E['eh'],E.get('z',0)
 def eyept(t,v,ec=ec,ew=ew,eh=eh,ez=ez,s=s):
  x=ec+t*ew;z=ez+.035-.07*t-E.get('slant',.105)*t*t-E.get('tilt',0)*t+eh*v*(1-t*t)
  dep=(1-t*t)*(1-v*v)*.36
  return (s*x,fy(s*x,z)-.153-dep,z)
 grid('Visible sclera',lambda u,v:eyept(2*u-1,v*2-1),30,12,eye,lid,rev=s<0)
 for name,ma,r,ofs in [('Iris edge',dark,.615*E.get('iris',1),.023),('Iris',iris,.53*E.get('iris',1),.041),('Pupil',pupil,.347*E.get('iris',1),.068)]:
  def ring(u,v,r=r,ofs=ofs):
   a=2*pi*u;cx=ec-.064;x=cx+r*v*cos(a);z=ez+.116+r*v*sin(a);t=(x-ec)/ew
   a=z-(ez+.035-.07*t-E.get('slant',.105)*t*t-E.get('tilt',0)*t)
   q=eyept(t,max(-1,min(1,a/(eh*(1-t*t)))))
   return q[0],q[1]-ofs,q[2]
  grid(name,ring,32,8,ma,globe,rev=s>0,closed=True)
 a=eyept(-.047+.12*s,.46)
 cs_=E.get('catch',1);orb('Catch',(a[0],a[1]-.071,a[2]),(.081*cs_,.061*cs_,.084*cs_),glint,globe,N=10)
 if E.get('catch2'):
  b_=eyept(-.042-.13*s,-.12);orb('Catch',(b_[0],b_[1]-.072,b_[2]),(.042*cs_,.032*cs_,.044*cs_),glint,globe,N=8)
 if E.get('lidshadow'):
  # тень верхнего века на белке и верхе радужки
  curve('Lid shadow',[(lambda q:(q[0],q[1]-.076,q[2]))(eyept(t,.8))+(.2+sin(pi*(t+1)/2),) for t in [i/10-1 for i in range(21)]],E['lidshadow'],eyeshade,lid)
 for d in [1,-1]:
  def edge(u,v,d=d):
   t=2*u-1;x,_,z=eyept(t,d)
   z+=v*d*(1-t*t)**.54*((.84*E.get('lidh',1)) if d==1 else .741)
   dy=(.079+.17*sin(pi*v)*(E.get('bulge',1) if d==1 else E.get('lowbulge',1)))*(1-v**3)*(1-t*t)**.54
   return x,fy(x,z)-dy-.089,z
  grid('Eyelid',edge,32,8,skin,lid,rev=d*s<0)
  curve('Lid edge',[(*edge(i/20,0),.14+sin(pi*i/20)) for i in range(21)],(E.get('lash',.106) if d==1 else E.get('lowline',.062)),dark if d==1 else fold,lid)
  if d==1 or E.get('lowcrease',1):curve('Lid crease',[(*edge(i/20,E.get('creasev',.85) if d==1 else .85),.05+sin(pi*i/20)) for i in range(21)],(E.get('crease',.068) if d==1 else .05*E.get('lowcrease',1)),fold if d==1 else skin2,head)
 # взгляд: зрачки сдвинуты к точке, на которую герой смотрит (не «стеклянный» прямой взгляд)
 gx,gz=H_.get('gaze',(0,0))
 globe.location=(gx+s*H_.get('verge',0),-.025,gz)
 browset=joint('Brow',par=head)
 BR=H_['brows'][s]
 o=trace('Eyebrow',[(s*x,z,w) for x,z,w in BR['path']],BR['w'],brow,.132);o.parent=browset
 for i in range(BR.get('strokes',7)):
  o=trace('Brow stroke',[(s*x,z+i*.06-.24+.05*sin(x+4*i),w) for x,z,w in BR['path']],.032,pick(BR.get('strokemats',[hairD,ash,brow])),.39);o.parent=browset
 for f in [1,26,29,34,65,68,71,94,97,100,120]:
  close_=max(pulse(f,26,29,34),pulse(f,65,68,71),pulse(f,94,97,100))
  size(lid,(1,1,1-close_*.95),f)
for i in range(H_.get('forehead',0)):
 trace('Forehead',[(x,3.9+i*.75+.027*x*x+.08*sin(1.28*x+.44*i),max(.01,.6-abs(x/7))) for x in range(-4,5)],.05,skin2)
# губы: своя ширина, толщина, выступ, наклон уголков; open — рот приоткрыт на реплике
MZ=MO['z']
def lips(t,v,smile=0,low=None):
 op=MO.get('open',0);low=(v<0) if low is None else low
 x=(MO['w']+.28*smile)*t;z=MZ-.064*t*t+MO['tilt']*t+.04*cos(t*5)+smile*(.683+.26*t)*t*t+MO.get('corner',0)*t*t
 if not low:z+=v*(1-t**2)*(MO['lu']-.086*G(t/.14))+op*.16*(1-t*t)
 else:z+=v*(1-t**2)*MO['ll']-op*.62*(1-t*t)**.8
 return x,fy(x,z)-.092-(.08+MO['pro']*cos(v*2.1-.24))*(1-t*t),z
def mouth(o,to):
 o.shape_key_add(name='Basis')
 key=o.shape_key_add(name='Half smile')
 for i,v in enumerate(key.data):v.co=to(i)
 key.value=MO.get('smile',0)
for d in [1,-1]:
 mouth(grid('Lip',lambda u,v:lips(u*2-1,v*d,0,d<0),40,8,lip2 if d==1 else lip,head,rev=d<0),lambda i:lips((i%41)/20-1,(i//41)/8*d,1,d<0))
def line(u,v,t):
 x,y,z=lips(2*u-1,0,t);op=MO.get('open',0)
 return x,y-.027+op*.25*sin(pi*u),z+(v-.5)*(.156+op*.74)*(.18+sin(pi*u))-op*.23*sin(pi*u)
mouth(grid('Mouth',lambda u,v:line(u,v,0),44,1,dark,head),lambda i:line((i%45)/44,i//45,1))
if MO.get('open',0)>.05:
 # верхние зубы за губой — видны, когда рот открыт
 def tooth(u,v):
  t=2*u-1;x=MO['w']*.6*t;z=MZ+.13-v*.3*MO['open']-.07*t*t
  return x,fy(x,z)-.21+.3*t*t,z
 grid('Teeth',tooth,24,3,ivory,head)
trace('Under lip',[(-1.5,MZ-1.04,.02),(-.34,MZ-1.16,.7),(.84,MZ-1.12,.6),(1.6,MZ-1.0,.03)],.055,fold)
# волосы — у каждого героя своя функция (линия роста, объём, пряди)
def headn(a,z):
 z=min(z,Z1-.6);e=.01
 P_=V(pp(a,z));Pa=V(pp(a+e,z))-V(pp(a-e,z));Pz=V(pp(a,z+e))-V(pp(a,z-e))
 n=Pz.cross(Pa)
 if n.length<1e-6:return V((0,0,1))
 n.normalize()
 cy=profile(z)[2]
 if n.dot(P_-V((0,cy,0)))<0:n=-n
 return n
def shellpt(a,z,T):
 x,y,zz=pp(a,min(z,Z1));n=headn(a,z)
 if z>Z1-.6:
  k=sm(Z1-.6,Z1,z);n=(n*(1-k)+V((0,0,1))*k).normalized()
 return (x+n.x*T,y+n.y*T,zz+n.z*T)
def wrap(a):return (a+pi)%(2*pi)-pi
def strand(pts,rad,ma,taper=(.18,.55)):
 n=len(pts);out=[]
 for i,p in enumerate(pts):
  f=i/(n-1);w=min(1,(f+.02)/taper[0])**.6*min(1,(1-f+.02)/taper[1])**.8
  out.append((*p,max(.02,w)))
 return curve('Strand',out,rad,ma,head)
if H_.get('hair'):H_['hair']()
