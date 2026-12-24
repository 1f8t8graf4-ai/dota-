import os
# the director
head=joint('01 / Head',(0,0,1.309),None,(.051,-.045,.082),.0104)
hair=material('Temples','686160',.64); ash=material('Silver','a99e91',.52);hairD=material('Part','413838',.53);brow=material('Brow','543b36',.67)
lip=material('Vermilion','b26756',.54);lip2=material('Upper lip','96574a',.68);dark=material('Creases','512d29',.7)
eye=material('Sclera','e0d4c2',.29);iris=material('Iris','496467',.36);pupil=material('Pupil','171922',.26)
glint=material('Spark','fefff8',.22,0,1.6)
color(hair,('3a3234' if os.getenv('OBR') else sel('767477','433538','74727b')));color(ash,('aaa4a2' if os.getenv('OBR') else sel('b8aaa0','9b9997','c1c6c3')))
color(brow,sel('57443a','33252a','282733'));color(dark,sel('4a2826','391f21','2b2030'))
color(lip,sel('b07059','ae5842','d29365'));color(lip2,sel('834b42','874333','91432d'))
color(iris,sel('584539','414043','222230'))
color(eye,sel('dbccbe','ecd4ba','fff5cf'))
head.scale.x*=sel(.974,.97,1.015)
head.scale.z*=sel(1,1.048,1.055)
# chin to crown
prof=[(-12.2,.03,.03,-3.8),(-11.82,3,3.8,-3.8),(-11.25,4.87,5.84,-2.62),(-10,6.83,7.53,-1.47),(-8.2,8.22,8.51,-.67),(-5,8.75,9.25,-.07),(-2.2,8.88,9.54,.21),(.65,8.38,9.82,.46),(3.75,8.5,10.06,.53),(6.1,8.2,9.68,.64),(8.2,7.55,8.82,.84),(10,6.25,7.1,1.05),(11.3,4.3,5.25,1.01),(12.2,1.9,2.4,.85),(12.45,.02,.02,.8)]
if B:
 prof=[(-12.2,.03,.03,-5),(-11.82,3.8,4.35,-4.58),(-11.25,4.82,5.92,-3.18),(-10,6.38,7.69,-1.47),(-9.57,7.38,8.52,-.65),(-7,8.36,8.96,-.24),(-4.3,8.41,9.34,.1),(-1.6,8.47,9.49,.18),(.4,8.01,9.83,.41),(3.75,8.26,10.06,.53),(7.13,7.89,9.48,.69),(9,7.29,8.16,.83),(10,6.44,7.27,.92),(11.3,4.93,5.59,.77),(12.2,2.1,2.6,.6),(12.45,.02,.02,.55)]
if C:
 prof=[(-12.2,.03,.03,-3.95),(-11.79,4.5,4.92,-3.81),(-11.08,7.04,7.52,-1.14),(-9.4,8.73,8.86,-.56),(-6.48,9.05,9.52,-.17),(-3.74,8.55,9.73,.11),(-.32,7.72,9.34,.31),(4,7.41,9.34,.41),(7.84,7.24,8.88,.75),(10,6.11,7.2,.49),(11.9,3.79,4.46,.92),(12.45,.02,.02,.81)]
if A:
 prof[1:8]=[(-11.82,3.36,5,-3.43),(-11.25,5.02,6.74,-2.14),(-10,7.17,8.11,-.86),(-8.2,8.58,8.78,-.32),(-5.4,8.72,9.31,.16),(-2.51,8.28,9.7,.26),(.5,8.09,9.64,.42)]
def profile(z):
 for i in range(len(prof)-1):
  a,b=prof[i],prof[i+1]
  if z<=b[0]+1e-6:
   v=max(0,(z-a[0])/(b[0]-a[0]));t=(1-v)
   left=prof[max(0,i-1)];right=prof[min(len(prof)-1,i+2)]
   return tuple((1+2*v)*t*t*a[j]+(1+2*t)*v*v*b[j]+t*v*(b[0]-a[0])*(t*(b[j]-left[j])/(b[0]-left[0])-v*(right[j]-a[j])/(right[0]-a[0])) for j in (1,2,3))
 return prof[-1][1:]
def G(s):return exp(-s*s)
def relief(x,z):
 u=abs(x)
 if C:
  return (-1.88*G(u/1.09)*G((z+1)/3.3)-3.33*G(u/1.58)*G((z+3.68)/1.44)-.83*G((u-1.6)/.62)*G((z+3.79)/.73)-.83*G(x/3.16)*G((z+6.01)/1.65)-.72*G(u/4)*G((z+9.65)/1.66))
 return (1.13*G((u-3.42)/2.0)*G((z-.2)/1.32)
 -1.1*G((u-3.4)/2.6)*G((z-2.03+.09*u)/.92)
 -.8*G((u-4.52)/2.25)*G((z+2.25)/1.85)
 -1.04*G((u-5.0)/2.1)*G((z+7.13)/2.39)
 -.9*G(u/3.5)*G((z+5)/2.09)
 -1.02*G(u/3.48)*G((z+9.3)/1.52)
 -.38*G(u/3.14)*G((z+6.46)/1.1)
 -1.91*G(u/1.10)*G((z+1)/3.08)
 -2.34*G(u/1.35)*G((z+2.92)/.98)
 -.94*G((u-1.42)/.64)*G((z+3.2)/.67)
 +.43*G((u-2.48+(z+4.0)*.46)/.37)*G((z+4.85)/2)
 +.34*G((z+7.86)/.44)*G(u/2.63)
 -.45*G((z+1.24+.05*x)/.61)*G((u-3.51)/1.96)
 -.12*G((u-.38)/.21)*G((z+4.6)/.7))
def fy(x,z):
 rx,ry,cy=profile(z)
 return cy-ry*max(.0001,1-(abs(x)/rx)**sel(2.2,2.61,2.43))**(1/sel(2.2,2.61,2.43))+relief(x,z)
def pp(a,z):
 rx,ry,cy=profile(z);x=rx*sin(a)
 return (x,fy(x,z) if cos(a)>0 else cy-ry*cos(a),z)
fmesh=grid('Continuous sculpt',lambda u,v:pp((2*u-1)*pi,24.65*v-12.2),148,137,skin,head,closed=True)
attr=fmesh.data.color_attributes.new(name="Skin tone",type='FLOAT_COLOR',domain='POINT')
for v in fmesh.data.vertices:
 x,y,z=v.co;u=abs(x);blush=.39*G((u-5)/2.3)*G((z+2.6)/2.2)+.32*G(x/2)*G((z+3)/1.7)
 shadow=sel(.62,.67,.15)*G((u-3.5)/2.0)*G((z-.15)/1.32)
 base=V(rgb(sel('c58b73','d28c65','e1a877'))[:3]).lerp(V(rgb('be5542')[:3]),blush*sel(.77,.5,.13)).lerp(V(rgb('8c433b')[:3]),shadow).lerp(V(rgb('7a6562')[:3]),sel(.33,.31,.05)*G((z+9.1)/3.0))
 if not C:
  base=base.lerp(V(rgb('793d32')[:3]),.30*G((z+4.08)/.75)*G(u/2)+.246*G((z+1.39)/.75)*G((u-3.5)/1.56)+.19*G((u-3.3+.36*(z+5))/.41)*G((z+5.25)/1.75))
  if B and (z< -6.21-.25*u and u>2.65 or z < -8.13+.14*u):base=base*.83
 attr.data[v.index].color=(*base,1)
m=skin.copy();n=m.node_tree.nodes.new('ShaderNodeVertexColor');n.layer_name=attr.name;m.node_tree.links.new(n.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);fmesh.data.materials[0]=m
def trace(n,points,d,ma,off=.012):
 return curve(n,[(x,fy(x,z)-off,z,w) for x,z,w in points],d,ma,head)
for side in [-1,1]:
 s=side
 orb('Auricle',(s*8.46,-.08,-1.3),(1.32,1.27,2.53),skin,head,(.08,s*.18,-s*.2))
 orb('Concha',(s*8.73,-1.064,-1.26),(.72,.22,1.53),skin2,head,(.07,s*.27,-s*.26))
 curve('Helix',[(s*8.16,-1.27,-1.9,.2),(s*8.32,-1.36,-.54,.9),(s*9.17,-1.1,.19,1),(s*9.42,-.8,-.4,.55),(s*9.22,-1.16,-1.82,.22)],.185,skin,head)
 if not C:
  trace('nostril',[(s*.43,-3.68,.04),(s*.9,-3.51,1.14),(s*1.35,-3.49,.95),(s*1.64,-3.56,.04)],.129,dark)
  trace('ala',[(s*1.75,-2.79,.05),(s*2.03,-3.21,.6),(s*1.92,-3.65,.3),(s*1.56,-3.83,.05)],.07,fold)
  trace('smile line',[(s*2.17,-3.52,.04),(s*2.82,-4.58,.72),(s*3.47,-5.75,.9),(s*3.61,-6.76,.14)],.071,fold)
  trace('Jowl',[(s*6.86,-5.8,.01),(s*5.7,-8.25,.84),(s*3.45,-10.51,.06)],.067,skin2)
  trace('Eye bag',[(s*1.98,-.84,.01),(s*2.77,-1.41,.7),(s*4.68,-1.51,.9),(s*5.43,-1.12,.01)],.085,fold)
  if B:
   trace('Cheek light',[(s*3.47,-1.98,.01),(s*5.61,-2.08,.91),(s*6.43,-1.52,.08)],.208,skinshine)
   trace('Nose plane',[(s*.71,-1.23,.035),(s*.65,-2.52,1),(s*.49,-2.94,.04)],.123,skinshine)
 else:
  trace('Base of nose',[(s*.12,-4.85,.2),(s*.94,-4.79,.85),(s*1.71,-4.25,.14)],.107,fold)
 # eyelids scale separately, pupils lead the turn
 lid=joint('Blink',par=head);globe=joint('Gaze',par=lid)
 ew=sel(1.63,1.66,1.26);ec=sel(3.43,3.49,3.28);eh=sel(.43,.48,.72)
 def eyept(t,v):
  x=ec+t*ew;z=.035-.07*t-.105*t*t+eh*v*(1-t*t)
  dep=(1-t*t)*(1-v*v)*.36
  return (s*x,fy(s*x,z)-.153-dep,z)
 grid('Visible sclera',lambda u,v:eyept(2*u-1,v*2-1),30,12,eye,lid,rev=s<0)
 for name,ma,r,ofs in [('Iris edge',dark,.615,.023),('Iris',iris,.53,.041),('Pupil',pupil,.347,.068)]:
  def ring(u,v):
   a=2*pi*u;cx=ec-.064;x=cx+r*v*cos(a);z=.116+r*v*sin(a);t=(x-ec)/ew
   a=z-(.035-.07*t-.105*t*t)
   q=eyept(t,max(-1,min(1,a/(eh*(1-t*t)))))
   return q[0],q[1]-ofs,q[2]
  grid(name,ring,32,8,ma,globe,rev=s>0,closed=True)
 a=eyept(-.047+.12*s,.46)
 orb('Catch',(a[0],a[1]-.071,a[2]),(.081,.061,.084),glint,globe,N=10)
 for d in [1,-1]:
  def edge(u,v):
   t=2*u-1;x,_,z=eyept(t,d)
   z+=v*d*(1-t*t)**.54*(.84 if d==1 else .741)
   dy=(.079+.17*sin(pi*v))*(1-v**3)*(1-t*t)**.54
   return x,fy(x,z)-dy-.089,z
  if not C:grid('Eyelid',edge,32,8,skin,lid,rev=d*s<0)
  curve('Lid edge',[(*edge(i/20,0),.14+sin(pi*i/20)) for i in range(21)],(sel(.106,.164,.13) if d==1 else .062),dark if d==1 else fold,lid)
  if not C:curve('Lid crease',[(*edge(i/20,.85),.05+sin(pi*i/20)) for i in range(21)],.068 if d==1 else .054,fold if d==1 else skin2,head)
 browset=joint('Brow',par=head)
 path=[(1.23,1.58,.18),(1.72,1.73,.95),(3.28,1.91,1),(4.55,2.015,.82),(5.45,1.77,.52),(6.16,1.26,.025)]
 if B:path=[(1.061,1.52,.4),(1.48,1.67,.88),(3.48,1.94,.934),(4.75,2.19,.84),(5.49,1.84,.55),(6.29,1.23,.035)]
 if C:path=[(1.38,1.93,.31),(2.14,2.02,.86),(3.83,2.24,1),(5.41,1.83,.047)]
 o=trace('Eyebrow',[(s*x,z+.16*s,w) for x,z,w in path],sel(.331,.49,.59),brow,.132);o.parent=browset
 if not C:
  for i in range(8):
   o=trace('Brow stroke',[(s*x,z+.16*s+i*.063-.25+.053*sin(x+4*i),w) for x,z,w in path],.034,pick([hairD,ash,brow]),.39);o.parent=browset
  for j in range(3):trace('Expression',[(s*5.1,-.12,.01),(s*5.74,-.16-.16*j,1),(s*6.31,.13-.49*j,.1)],.056,fold)
  trace('Glabella',[(s*.52,1.52,.03),(s*.84,2.56,.95),(s*.91,3.25,.01)],.069,skin2)
 for f in [1,16,19,23,26,29,31,34,41,46,49,55,60,65,68,71,77,82,86,90,94,97,100,104,111,118,120]:
  close=max(pulse(f,26,29,34),pulse(f,65,68,71),pulse(f,94,97,100))
  size(lid,(1,1,1-close*.95),f)
  move(globe,(-.32+.51*clock01(f,16,23)-.16*clock01(f,34,41)-.21*pulse(f,46,55,94),-.025,-.174*pulse(f,41,65,94)),f)
  move(browset,(0,-.045, (.12+.308*s)*pulse(f,23,41,60)-.14*pulse(f,60,77,94)+(.21+.14*s)*clock01(f,97,111)),f)
for i in range(sel(4,2,1)):
 trace('Forehead',[(x,3.56+i*.69+.027*x*x+.08*sin(1.28*x+.44*i),max(.01,1-abs(x/4.2))) for x in range(-4,5)],.058 if A else .085,skin2)
def lips(t,v,smile=0):
 x=(sel(3.14,3.23,2.88)+.28*smile)*t;z=-6.37-.064*t*t+.13*t+.065*cos(t*5)+smile*(.683+.26*t)*t*t
 z+=v*(1-t**2)*(.29-.086*G(t/.14) if v>=0 else .44)
 return x,fy(x,z)-.092-(.08+.21*cos(v*2.1-.24))*(1-t*t),z
def mouth(o,to):
 o.shape_key_add(name='Basis')
 key=o.shape_key_add(name='Half smile')
 for i,v in enumerate(key.data):v.co=to(i)
 for f,x in [(1,.013),(39,.38),(56,.088),(85,.06),(106,.96),(120,.76)]:
  key.value=x;key.keyframe_insert(data_path='value',frame=f)
if not C:
 for d in [1,-1]:
  mouth(grid('Lip',lambda u,v:lips(u*2-1,v*d),40,8,lip2 if d==1 else lip,head,rev=d<0),lambda i:lips((i%41)/20-1,(i//41)/8*d,1))
def line(u,v,t):
 x,y,z=lips(2*u-1,0,t)
 return x,y-.027,z+(v-.5)*sel(.156,.216,.33)*(.18+sin(pi*u))
mouth(grid('Mouth',lambda u,v:line(u,v,0),44,1,dark,head),lambda i:line((i%45)/44,i//45,1))
if not C:trace('Under lip',[(-1.57,-7.41,.02),(-.34,-7.55,.86),(.84,-7.51,.76),(1.67,-7.37,.03)],.069,fold)
# Recessed temples, combed silver streaks
def hairpt(a,v):
 h=sel(11.84,8.12,12.41)-sel(.296,.66,0)*G(a/.37)+sel(.193,.24,0)*sin(a*5+.16)-sel(11.82,7.17,11.67)/(1+exp(-19*(abs(a)-1.088)))-4.5/(1+exp(-9*(abs(a)-1.84)))
 z=h+(12.44-h)*sin(v*pi*.5)
 x,y,z=pp(a,z);f=sin(pi*v)*G(a/.92)
 return (x*1.026-.42*v+f*sel(.48,.75,1.8),y*1.034-.095*f,z+.125+v*sel(.335,1.32,.19)+f*sel(.21,1.178,.12))
grid('Hairline',lambda u,v:hairpt(u*2*pi-pi,v),119,32,hair,head,closed=True)
for s in [-1,1]:
 for j in range(sel(36,21,6)):
  a=1.09+j*sel(.036,.054,.137)
  pts=[(*hairpt(s*(a+.77*f),min(.96,.002+.374*f)),(.02+sin(pi*f)**.52)) for f in [0,.16,.41,.69,.88,1]]
  curve('Temple',pts,un(.038,.145) if A else .208,pick([hairD,ash,ash,hair]),head)
nlocks=sel(39,44,0)
for j in range(nlocks):
 a=-1.05+2.10*j/(nlocks-1);pts=[]
 for i in range(13):
  t=i/12;x,y,z=hairpt(a-.626*t,.016+t*.954)
  pts.append((x+(.48 if not B else 1.53)*sin(t*pi),y-.07*sin(pi*t),z+.142*sin(t*pi),.02+sin(t*pi)**.65))
 curve('Comb',pts,un(.046,.136) if A else sel(.22,.16,.46),(ash if j in (6,8,33) else hairD if j%4 else hair) if B else pick([hair,hair,hair,ash,hairD] if not C else [hair, hair, hairD]),head)
if B or os.getenv('OBR'):
 tort=material('Readers','14121a' if os.getenv('OBR') else '39212a',.31)
 specroot=joint('Glasses',(0,-.55,(.55 if os.getenv('OBR') else -1.23)),head)
 for s in [-1,1]:
  def spec(t):
   q=.28 if os.getenv('OBR') else .45; x=(3.7 if os.getenv('OBR') else 3.96)+(2.55 if os.getenv('OBR') else 2.99)*copysign(abs(cos(t))**q,cos(t)); z=-1.11+(1.55 if os.getenv('OBR') else 1.31)*copysign(abs(sin(t))**(.3 if os.getenv('OBR') else .54),sin(t))+.16*cos(t)
   return s*x,-11.62+.23*(x-3.98)-.19*z,z
  curve('Readers',[spec(i*pi/20) for i in range(40)],(.2 if os.getenv('OBR') else .113),tort,specroot,True)
  curve('Frame',[(*spec(i*pi/20),.77+.34*sin(i*pi/20)) for i in range(21)],.212,tort,specroot)
  curve('Temple earpiece',[(s*6.86,-10.72,-.78),(s*7.57,-10.28,-.64),(s*8.15,-7,.14),(s*8.47,-1.2,.96),(s*8.53,.61,.43)],.168,tort,specroot)
  box('Hinge',(s*7.24,-10.76,-.77),(.48,.34,.26),gold,.08,specroot)
 curve('Bridge',[(-1.32,-12.38,-.44),(-.83,-12.79,-.05),(0,-13.14,.12),(.83,-12.79,-.05),(1.32,-12.38,-.44)],.143,gold,specroot)
