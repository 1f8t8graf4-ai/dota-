interior=set(scene.objects)
sky=emittex('Sunrise','morning.jpg',1.72)
back=uvquad('Sky',[(-252,148,-126),(252,148,-126),(252,148,126),(-252,148,126)],sky)
back.visible_shadow=False
glass=[emittex('Spandrel',f'glass{i}.png',1.23) for i in range(6)]
fog=material('Stone','96a8b5',.7,0,.71)
haze=material('Aerial perspective','bdc7ce',.84,0,.91)
limestone=material('Ivory','c3b5a4',.63,0,.73)
sp=material('Reflectors','93b1bf',.35,.27,.54)
def tower(n,x,y,w,d,z,r,t=0,k=0,bottom=-6,floor=.243):
 # curtain walls, twist follows a single helix
 def point(side,v,u):
  a=r+t*v;X,Y=[(w*(u-.5),-d/2),(w/2,d*(u-.5)),(w*(.5-u),d/2),(-w/2,d*(.5-u))][side]
  return x+X*cos(a)-Y*sin(a),y+Y*cos(a)+X*sin(a),bottom+(z-bottom)*v
 steps=84 if t else 1
 for side in range(4):
  m=glass[k if k>=4 else ([k,3,1,1][side])]
  a=int(max(2,round([w,d][side%2]/(floor*.69))))/20;b=int(max(3,round((z-bottom)/floor)))/64
  o=grid(n,lambda u,v:point(side,v,u),1,steps,m,smooth=False)
  uv=o.data.uv_layers.new()
  for j,l in enumerate(o.data.loops):uv.data[j].uv=((l.vertex_index%2)*a,(l.vertex_index//2)*b/steps)
  if z>4:
   for u in ([0,.055,.94] if t else [0]):
    curve('Mullion',[point(side,j/steps,u) for j in range(steps+1)],.057 if t else .032,sp,poly=True)
 if t:
  for v in range(17):
   curve('Helix',[point(s,v/16,0) for s in range(4)],.035,sp,cyc=True,poly=True)
 box('Roof',(x,y,z),(w,d,.054),sp if k<4 else fog,0,None,(0,0,r+t))
# business district
tower('Empire',-11.2,43,3.8,3.7,4.2,.21,0,3)
tower('Evolution',-8.85,34.8,2.95,2.95,10.18,-.45,2.45,0)
tower('Capital',-1.6,41.4,2.65,2.61,10.3,-.17,0,1)
for j in range(4):tower('Blocks',-2.26+sin(j*3)*.51,37.1,2.68,2.68,1.73+j*2.35,.24-j*.115,0,0,-6 if j==0 else 1.73+(j-1)*2.35)
for i in range(3):tower('Mercury',-6.65+i*.39,48.1,3.27-i*.76,3.07,9.67+1.6*i,-.37,0,2,-6 if not i else 8.07+i*1.6)
tower('North',-13.45,43.72,3.12,3,8.2,-.35,0,1)
tower('Quays',-.87,35,3.51,2.7,4.2,-.33,0,3)
tower('City',-4.9,36,2.1,2.2,2.57,.14,0,1)
tower('West',-2.45,50,2.96,2.97,13.36,.37,0,0)
def spire(X,Y,S):
 a=joint('Hotel Ukraine',(X,Y,-5.7),None,(0,0,-.33),S)
 for s in [-1,1]:
  for j in range(3):
   h=5.1-.63*j
   box('Wing',(s*(1.55+j*.77),0,h/2),(.85,2.4,h),limestone,.043,a)
   for i in range(5):box('Windows',(s*(1.23+j*.77+i*.151),-1.204,h*.47),(.074,.05,h*.9),fog,0,a)
  for j in range(3):box('Tower',(s*2.83,-.27,3.83+j*.56),(.94-.24*j,1.92-.55*j,.92),limestone,.054,a)
  rod('Spike',(s*2.83,-.27,5.27),(s*2.83,-.27,6.1),.124,limestone,a,.007)
 for z,w,h in [(0,2.91,5.18),(5.18,2.56,.74),(5.93,2.16,3.44),(9.37,1.86,.97),(10.34,1.28,.63),(10.97,.75,.91),(11.86,.45,.61)]:
  box('Spire',(0,0,z+h/2),(w,w,h),limestone,.035,a)
  box('Cornice',(0,0,z+h),(w+.11,w+.11,.12),limestone,.027,a)
  if w>1:
   for j in range(11):
    for d in range(2):
     p,q=w*(j-5)/12,-w/2
     box('Flutes',(p if not d else q,q if not d else p,z+h*.5),(.065,.065,h*.9),fog,0,a)
 rod('Needle',(0,0,12.41),(0,0,14.44),.17,limestone,a,.024)
 orb('Crown',(0,0,14.5),(.108,)*3,gold,a)
spire(4.5,35,.996)
spire(17,44,1.24)
for layer in range(3):
 for j in range(27):
  x=-33+j*2.48+un(-.7,.7);y=[60,29,21][layer]+un(-1,1)
  z=un(-2,3) if layer==0 else un(-3.45,.95)-.73*(layer-1)
  tower('Block',x,y,un(1.43,3.01),un(1.2,2.3),z,un(-.49,.5),0,pick([4,5,4,0]),floor=.226)
  box('Penthouse',(x,y,z+.13),(un(.39,1.38),.58,.26),fog)
for i in range(125):
 x=un(-70,70);y=un(70,80);z=un(-2,5)
 box('Distant',(x,y,z-6),(un(.9,4),2,12),haze)
for o in set(scene.objects)-interior:
 o.visible_diffuse=False;o.visible_shadow=False
# casement
frame=material('Bronze','37343b',.33,.65)
box('Floor',(0,0,-.055),(9,9,.11),wood)
box('Rug',(0,-1.34,.005),(3.68,3.74,.01),mat,.004)
box('Sill',(0,1.73,.125),(7,.34,.25),oak,.017)
box('Window ledge',(0,1.73,.263),(7,.41,.035),brass,.009)
for x in [-2.26,-1.27,.702,2.021]:
 box('Reveal',(x,1.79,1.951),(.087,.245,3.564),frame,.005)
 for d in [-1,1]:box('Beading',(x+d*.033,1.659,1.951),(.008,.015,3.564),brass,.002)
for z in [.74,3.31]:box('Transom',(0,1.81,z),(6,.158,.041),frame,.003)
for s in [-1,1]:
 box('Panelling',(s*2.395,1.48,1.875),(1,.429,3.75),oak,.01)
 box('Wall',(s*2.62,-.375,1.875),(.34,4.22,3.75),oak,.01)
 for j in range(16):
  x=s*(1.923+.047*j)
  box('Rib',(x,1.23,1.87),(.028,.073,3.74),brass if j%8==0 else wood,.006)
 box('Skylight',(s*1.881,1.427,1.875),(.016,.017,3.73),warm,.003)
box('Ceiling',(0,-.8,3.742),(7,4.76,.035),oak)
for j in range(3):box('Ceiling strip',(0,.52-j*.248,3.716),(5.3,.014,.026),gold)
# rubber fig
jade2=material('New leaves','376349',.51)
green=material('Laurel','184538',.46)
plant=joint('Ficus',(-1.436,.798,.001))
lathe('Pot',(0,0,0),[(0,.163),(.04,.185),(.44,.237),(.458,.225),(.46,.19)],mat,plant)
cyl('Trim',(0,0,.432),.238,.012,gold,plant)
for j in range(6):
 x=un(-.31,.31);y=un(-.31,.31);h=un(1.22,2.21)
 curve('Branch',[(0,0,.395,1),(.38*x,.41*y,h*.54,.64),(x,y,h,.21)],.025,wood,plant)
 for k in range(15):
  a=2.4*k+j;f=.56+k*.03;W=un(.165,.267)
  def leaf(u,v):
   l=sin(pi*u)**.76*(v-.5)*.136;d=u*W
   return (x*(f-.05)+d*cos(a)-l*sin(a),y*(f-.07)+d*sin(a)+l*cos(a),h*f+.141*sin(u*2.6)-.061*u-abs(l)*.66)
  grid('Leaf',leaf,11,4,pick([green,jade2,green]),plant)
light('Morning',(2.75,1.53,3.31),(0,-.91,.54),'ffdaab',365,1.26)
light('Blue sky',(-1,1.525,2.52),(0,-.99,.53),'d5ebff',158,2.67,sy=1.44)
