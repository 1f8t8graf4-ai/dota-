# characters/suit_c.py — корпус и костюм героя по устройству suit.py ChatGPT, со своими пропорциями плеч, груди и шеи.
BD=HERO['body']
lap=material('Grosgrain',BD['lapel'],.59)
shirt=material('Cotton',BD['shirt'],.6)
seam=material('Seam',BD['seam'],.68)
bindm=material('Seam',BD['bindcol'],.68) if BD.get('bindcol') else None
leath=grain(material('Oxhide','342427',.45),'170f16','553433',(18,7,24),3,.00044)
pipe=material('Cord','745045',.47)
nail=material('Nail',BD.get('nail','eab9a0'),.32)
color(navy,BD['suit']);color(tie,BD['tie'])
body=joint('Director')
head.parent=body
k,ky=BD['neck'];ck=BD.get('collar',(k+1)/2)
loft('Neck',[(1.052,.128*k,.116*ky,.01),(1.173,.081*k,.082*ky,-.003),(1.207,.073*k,.079*ky,-.002),(1.264,.078*k,.073*ky,.005),(1.33,.069*k,.069*ky,.009)],skin,body)
tor=BD['tor']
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
 curve('Binding',pts,BD.get('bind',.0018),bindm if (bindm and ma==lap) else ma,body,True,True)
w=BD.get('vw',.09)  # ширина выреза пиджака
piece('Shirt',[(-w,1.15),(-.012,.874),(w,1.15),(.05,1.169),(-.053,1.169)],shirt,.006)
loft('Spread collar',[(1.106,.096*ck,.099*ck,-.026),(1.128,.104*ck,.108*ck,-.011),(1.18,.086*ck,.084*ck,.002),(1.183,.086*ck,.084*ck,.002)],shirt,body)
for s in [-1,1]:
 cs=BD.get('cs',1);piece('Collar point',[(s*.083*cs,1.152+.012*(1-cs)),(s*.034*cs,1.084+.05*(1-cs)),(s*.009*cs,1.143),(s*.066*cs,1.168)],shirt,BD.get('cpd',.03))
 piece('Lower lapel',[(s*.136,1.112),(s*.148,1.079),(-s*.013,.824),(s*.041,1.019),(s*.079,1.135)],lap,.012 if s==1 else .016)
 piece('Upper lapel',[(s*.142,1.124),(s*.079,1.086),(s*.05,1.155),(s*.083,1.173)],lap,.011)
 curve('Pick stitch',[(x*s,front(x,z)-(.015 if s==1 else .019),z) for x,z in [(.13,1.099),(.143,1.079),(.098,1.003),(.053,.932),(.001,.853)]],.00057,seam,body)
if BD.get('tie',''):
 ts=BD.get('ts',1)
 if BD.get('knot')=='slim':
  # компактный узел — перевёрнутая трапеция, плоский спереди
  loft('Windsor',[(1.12,.006,.004,-.156),(1.13,.01,.006,-.158),(1.145,.016,.009,-.156),(1.158,.021,.01,-.152),(1.164,.019,.008,-.146),(1.166,.008,.004,-.14)],tie,body,sub=1)
  piece('Silk',[(-.011,1.122),(-.027,.945),(-.005,.865),(.026,.963),(.011,1.122)],tie,.018)
 else:
  loft('Windsor',[(1.083,.008*ts,.008*ts,-.172),(1.102,.015*ts,.015*ts,-.166),(1.133,.025*ts,.019*ts,-.147),(1.145,.019*ts,.015*ts,-.158),(1.155,.015*ts,.012*ts,-.148),(1.16,.006*ts,.003*ts,-.134)],tie,body)
  piece('Silk',[(-.012*ts,1.102),(-.03*ts,.945),(-.005*ts,.865),(.029*ts,.963),(.012*ts,1.102)],tie,.018)
for z in [.84,.756]:cyl('Horn',(-.005,front(0,z)-.018,z),.011,.008,black,body,(pi/2,0,0),.001)
# кресло — то же, что у ChatGPT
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
piece('Spread',[(-.042,1.16),(.048,1.16),(.034,1.12),(-.036,1.12)],shirt,.022)
for s in (-1,1):
 for j in range(4):
  rr=.136+.011*j
  pts=[(x*s,front(x,z)-.003,z,r) for x,z,r in [(rr+.044,.821,.05),(rr,.918,.7),(rr+.008,.96,.78),(rr+.021,1.026,.03)]]
  curve('Fabric tuck',pts,.0009,deep if not j%2 else seam,body)
