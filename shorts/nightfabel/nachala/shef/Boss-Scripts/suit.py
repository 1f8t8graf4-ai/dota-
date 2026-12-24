lap=material('Grosgrain','303f56',.59)
shirt=material('Cotton','e1ebff',.6)
seam=material('Seam','49546b',.68)
leath=grain(material('Oxhide','342427',.45),'170f16','553433',(18,7,24),3,.00044)
pipe=material('Cord','745045',.47)
nail=material('Nail','e9b9a2',.32)
body=joint('Director')
head.parent=body
loft('Neck',[(1.052,.128,.116,.01),(1.173,.081,.082,-.003),(1.207,.073,.079,-.002),(1.264,.078,.073,.005),(1.33,.069,.069,.009)],skin,body)
tor=[(.5,.18,.16),(.74,.214,.188),(.845,.254,.223),(.957,.257,.212),(1.068,.256,.171),(1.11,.26,.144),(1.144,.21,.115),(1.152,.152,.091),(1.19,.08,.066)]
loft('Bespoke',tor,navy,body,64)
def front(x,z):
 for (z0,rx,ry),(z1,xx,yy) in zip(tor,tor[1:]):
  if z<=z1:
   t=(z-z0)/(z1-z0);return -((1-t)*ry+t*yy)*sqrt(max(.02,1-(x/((1-t)*rx+t*xx))**2))
 return -.08
def piece(n,points,ma,d=.006):
 pts=[]
 for j,(x,z) in enumerate(points):
  X,Z=points[(j+1)%len(points)]
  for i in range(6):
   t=i/6;u=x*(1-t)+X*t;v=z*(1-t)+Z*t;pts.append((u,front(u,v)-d,v))
 mx=sum(x for x,z in points)/len(points);mz=sum(z for x,z in points)/len(points)
 def drape(u,v):
  x,_,z=pts[round(u*len(pts))%len(pts)]
  x=x*(1-v)+mx*v;z=z*(1-v)+mz*v
  return (x,front(x,z)-d-.002*sin(v*pi),z)
 o=grid(n,drape,len(pts),8,ma,body,closed=True)
 curve('Binding',pts,.0018,ma,body,True,True)
piece('Shirt',[(-.10,1.15),(-.012,.874),(.1,1.15),(.054,1.169),(-.057,1.169)],shirt,.006)
loft('Spread collar',[(1.106,.096,.099,-.026),(1.128,.104,.108,-.011),(1.18,.086,.084,.002),(1.183,.086,.084,.002)],shirt,body)
for s in [-1,1]:
 piece('Collar point',[(s*.09,1.152),(s*.037,1.084),(s*.009,1.143),(s*.071,1.168)],shirt,.03)
 piece('Lower lapel',[(s*.146,1.112),(s*.159,1.079),(-s*.013,.824),(s*.044,1.019),(s*.085,1.135)],lap,.012 if s==1 else .016)
 piece('Upper lapel',[(s*.152,1.124),(s*.085,1.086),(s*.054,1.155),(s*.089,1.173)],lap,.011)
 curve('Pick stitch',[(x*s,front(x,z)-(.015 if s==1 else .019),z) for x,z in [(.14,1.099),(.153,1.079),(.105,1.003),(.057,.932),(.001,.853)]],.00057,seam,body)
loft('Windsor',[(1.083,.009,.009,-.181),(1.102,.017,.017,-.175),(1.133,.028,.021,-.155),(1.145,.021,.017,-.167),(1.155,.017,.013,-.156),(1.16,.007,.003,-.141)],tie,body)
piece('Silk',[(-.014,1.102),(-.034,.945),(-.006,.865),(.033,.963),(.014,1.102)],tie,.018)
for i in range(6 if not C else 0):
 z=1.061-i*.021;w=.016+.002*i
 curve('Stripes',[(x,front(x,z+x*.53)-.022,z+x*.53) for x in [-w,0,w]],.00111,brass,body)
box('Clip',(.002,-.228,.979),(.052,.006,.007),gold,.001,body,(0,-.08,0))
for z in [.84,.756]:cyl('Horn',(-.005,front(0,z)-.018,z),.011,.008,black,body,(pi/2,0,0),.001)
x=.145;z=1.
piece('Square',[(.098,1.008),(.109,1.044),(.133,1.029),(.159,1.052),(.176,1.011)],shirt,.006)
piece('Welt',[(.094,1.001),(.094,1.017),(.182,1.03),(.182,1.012)],navy,.012)
orb('Pin',(.116,front(.116,1.093)-.023,1.093),(.006,.004,.006),gold,body)
# seat
chair=joint('High-backed chair',(0,.224,1.017),None,(-.11,0,0))
box('Chair shell',(0,.047,-.021),(.653,.152,.987),wood,.074,chair)
box('Leather back',(0,-.01,-.02),(.605,.142,.963),leath,.07,chair)
box('Bolster',(0,-.058,.308),(.47,.092,.271),leath,.044,chair)
for s in [-1,1]:
 box('Side roll',(s*.267,-.077,.034),(.112,.13,.863),leath,.054,chair)
 curve('Piping',[(s*.22,-.084,-.24),(s*.224,-.095,.32),(s*.206,-.089,.413),(s*.15,-.076,.441),(0,-.077,.445)],.0024,pipe,chair)
 for j in range(23):orb('Welt',(s*.288,-.14,.391-j*.029),(.0038,.003,.0038),brass,chair,N=10)
 box('Armrest',(s*.32,-.02,.755),(.11,.468,.092),leath,.044)
box('Seat',(0,.02,.488),(.615,.57,.125),leath,.054)
color(lap,sel('344054','304055','255867'))
color(seam,sel('405469','536781','377688'))
color(shirt,sel('e3e5e7','f5ebd7','ffeed1'))
# Collar band and jacket darts
piece('Spread',[(-.045,1.16),(.052,1.16),(.037,1.12),(-.039,1.12)],shirt,.022)
for s in (-1,1):
 for j in range(2 if C else 4):
  rr=.146+.012*j
  pts=[(x*s,front(x,z)-.003,z,r) for x,z,r in [(rr+.048,.821,.05),(rr,.918,.7),(rr+.008,.96,.78),(rr+.023,1.026,.03)]]
  curve('Fabric tuck',pts,.0009 if A else .0016,deep if not j%2 else seam,body)
 if False:
  for i in range(6 if not C else 0):
   x=.099+i*.013
   curve('Pinstripe',[(x*s,front(x,z)-.0018,z) for z in [.836,.875,.92,.968,1.001]],.00039,seam,body)
