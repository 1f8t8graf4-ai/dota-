# office
mat=grain(material('Pine green','123341',.48),'102931','203f48',(250,200,7),2,.00013)
trim=material('Edge','567073',.54)
pap=material('Cotton paper','fdf7e8',.59)
oak=grain(material('Burl','5f382c',.38),'27131a','794433',(28,5,3),4,.00032)
box('Desk',(0,-.949,.746),(2.47,1.228,.088),wood,.017)
box('Inlay',(0,-.949,.704),(2.454,1.21,.012),gold,.004)
box('Desk base',(0,-.949,.667),(2.396,1.17,.071),oak,.009)
for s in [-1,1]:
 for z,h,m,w in [(.33,.63,oak,.398),(.046,.089,black,.413),(.097,.014,gold,.404)]:
  box('Pedestal',(s*.882,-.941,z),(w,.96,h),m,.008)
box('Apron',(0,-1.228,.445),(1.72,.065,.42),wood,.017)
for i in range(35):box('Slat',(-.663+i*.039,-1.263,.445),(.025,.022,.395),oak,.005)
box('Desk blotter',(0,-.852,.793),(1.336,.897,.006),mat,.0028)
for d in [0,.006]:
 for s in [-1,1]:
  box('Blind tooling',(s*(.65-d),-.852,.7961),(.001,.861-2*d,.00036),brass)
  box('Blind tooling',(0,-.852+s*(.43-d),.7961),(1.301-2*d,.001,.00036),brass)
# coffee
coffee=material('Arabica','361612',.16)
crema=material('Crema','ac6c36',.34)
cup=joint('Ristretto',(-.359,-.645,.797),None,(0,0,.32))
lathe('Saucer',(0,0,0),[(0,.035),(.004,.036),(.012,.065),(.015,.065),(.014,.059),(.007,.036),(.006,.001)],white,cup,N=64)
lathe('Piping',(0,0,0),[(.0145,.064),(.0155,.065),(.0154,.062)],gold,cup,N=64)
lathe('Cup',(0,0,0),[(.006,.021),(.009,.022),(.012,.024),(.02,.031),(.038,.037),(.064,.039),(.066,.038),(.066,.036),(.038,.034),(.019,.026)],white,cup,N=64)
lathe('Lip',(0,0,0),[(.063,.0392),(.065,.0392),(.066,.038),(.066,.036)],gold,cup,N=64)
curve('Handle',[(-.035,0,.054),(-.053,0,.056),(-.057,0,.046),(-.048,0,.031),(-.03,0,.026)],.004,white,cup)
cyl('Coffee',(0,0,.055),.036,.002,coffee,cup)
curve('Foam',[(.034*cos(t*pi/16),.034*sin(t*pi/16),.0562,.6+.4*sin(t*4.25)) for t in range(32)],.0016,crema,cup,True)
rod('Spoon',(.01,-.044,.01),(.102,-.017,.017),.0025,steel,cup)
orb('Spoon',(-.009,-.05,.011),(.021,.012,.003),steel,cup,(0,0,.25))
# brass lamp
jade=material('Jade','00654a',.19,.25,.23)
warm=material('Opal','ffe1aa',.28,0,3.8)
L=joint('Banker',(-.477,-.572,.79),None,(0,0,-.27))
lathe('Stem',(0,0,0),[(0,.111),(.009,.112),(.013,.108),(.018,.089),(.02,.087),(.031,.078),(.036,.054),(.04,.053),(.046,.032),(.068,.021),(.076,.03),(.083,.03),(.089,.019),(.251,.012),(.26,.021),(.276,.021),(.286,.013)],gold,L)
for s in [-1,1]:
 curve('Cradle',[(0,0,.28),(s*.039,0,.32),(s*.138,0,.322),(s*.171,0,.349),(s*.171,0,.433)],.008,brass,L)
 rod('Hinge',(s*.109,0,.427),(s*.184,0,.427),.013,gold,L)
 orb('Finial',(s*.185,0,.427),(.012,.019,.019),gold,L)
lamp=joint('Emerald shade',(0,0,.425),L,(.21,0,0))
for m,r in [(jade,.099),(warm,.095)]:
 def shade(u,v):
  a=(v-.5)*3.81;q=u*2-1;rv=r*(1-.085*abs(q)**11);return (.153*q,rv*sin(a),rv*cos(a)-.025)
 grid('Glass',shade,46,48,m,lamp,rev=True)
 for s in [1,-1]:cloth('End cap',[(s*.152,*shade(1,i/34)[1:]) for i in range(35)],jade,lamp)
for s in [0,1]:curve('Rim',[shade(i/22,s) for i in range(23)],.003,gold,lamp)
for j in range(19):orb('Chain',(.123,0,.399-.008*j),(.0038,)*3,gold,L,N=8)
orb('Pull',(.123,0,.245),(.009,.009,.014),brass,L)
light('Lamp',(-.858,-.681,1.116),(-.85,-.68,.78),'ffd293',7,.18)
# correspondence and books
wine=material('Morocco','692435',.49)
khaki=material('Sage','668185',.52)
def book(p,w,d,h,angle,ma):
 a=joint('Volume',p,None,(0,0,angle))
 box('Text block',(0,0,h/2),(w-.009,d-.013,h-.004),pap,.002,a)
 for z in [.002,h-.002]:box('Cover',(0,0,z),(w,d,.004),ma,.0019,a)
 box('Spine',(0,-d/2,h/2),(w,.012,h),ma,.005,a)
 for f in [-.42,-.39,.38,.41]:box('Spine brass',(f*w,-d/2-.006,h/2),(.004,.001,h*.93),gold,.0003,a)
 for j in range(3):box('Spine title',(0,-d/2-.0062,h*(.35+.157*j)),(w*[.21,.38,.29][j],.0004,.0019),gold,0,a)
for j,ma in enumerate([wine,navy,mat]):book((.904,-1.07,.791+j*.047),.367-.014*j,.28,.047,.03+j*.084,ma)
book((-.905,-1.212,.791),.296,.204,.026,-.14,leath)
# desk clock
watch_stand=joint('Clock',(.622,-.63,.79),None,(0,0,.21))
box('Socle',(0,0,.017),(.255,.127,.034),mat,.01,watch_stand)
box('Plinth',(0,0,.037),(.237,.115,.008),gold,.002,watch_stand)
for d,r,h,m in [(0,.106,.066,brass),(-.029,.101,.017,gold),(-.039,.094,.003,mat),(-.041,.079,.002,pap),(-.043,.076,.002,mat)]:
 cyl('Dial',(0,d,.142),r,h,m,watch_stand,(pi/2,0,0),.001,60)
for i in range(60):
 a=pi*i/30;box('Index',(.086*sin(a),-.042,.142+.086*cos(a)),(.003 if i%5==0 else .001,.001,.01 if i%5==0 else .004),gold,.0002,watch_stand,(0,a,0))
for a,b in [(5.18,.05),(1.13,.072)]:rod('Clock hand',(0,-.049,.142),(b*sin(a),-.049,.142+b*cos(a)),.0035,gold,watch_stand,.001)
orb('Hub',(0,-.053,.142),(.006,)*3,gold,watch_stand)
# stationery
lathe('Pencil cup',(.422,-.484,.797),[(0,.041),(.005,.042),(.009,.039),(.116,.039),(.119,.038),(.119,.035),(.011,.035)],brass)
for j in range(7):
 a=j*2*pi/7;rod('Pencil',(.422,-.484,.804),(.422+.049*cos(a),-.484+.049*sin(a),un(.944,1.006)),.004,pick([gold,black,black,mat]))
# open rims
for o in list(scene.objects):
 if o.parent==cup and o.name.split(".")[0] in ("Lip","Piping") and o.type=='MESH':
  import bmesh
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if len(f.verts)>8],context='FACES');bm.to_mesh(o.data);bm.free()
