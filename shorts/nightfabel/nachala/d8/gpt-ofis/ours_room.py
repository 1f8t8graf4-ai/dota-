# Наш кабинет: банк «Мегаполис», последний этаж в Москва-Сити, закат.
# Стекло до пола, тонкие бронзовые стойки, орех, латунь; у окна — макет «Рай миллионеров».
backmat=emittex('Sunrise · закат','sunsetCity.png',.95)
node=backmat.node_tree;tex=node.nodes.get('Image Texture');tone=node.nodes.new('ShaderNodeMixRGB')
tone.inputs[0].default_value=.2
tone.inputs[2].default_value=rgb('ff9a62')
node.links.new(tex.outputs[0],tone.inputs[1]);node.links.new(tone.outputs[0],node.nodes.get('Emission').inputs[0])
y=29;d=(y+2.14)*.5625;z=1.466
uvquad('Skyline through the window',[(-d,y,z-d),(d,y,z-d),(d,y,z+d),(-d,y,z+d)],backmat)
bronze=material('Bronze','2a262c',.33,.65)
parq=grain(material('Parquet','4b2d25',.36),'24120f','7d4c33',(3,58,8),4,.00028)
carpet=material('Carpet','3a2a34',.86)
walnut=grain(material('Panel','5a3a2e',.4),'2a1712','8a5638',(4,70,9),4,.0003)
box('Floor',(0,0,-.055),(9,9,.11),parq)
box('Rug',(0,-1.05,.005),(3.3,3.5,.01),carpet,.004)
for s in [-1,1]:box('Rug border',(0,-1.05+s*1.73,.011),(3.3,.05,.004),gold)
for s in [-1,1]:box('Rug border',(s*1.63,-1.05,.011),(.05,3.5,.004),gold)
# стекло до пола: тонкие стойки, нижняя решётка, верхний карниз
for x in [-2.42,-1.31,1.02,2.18]:
 box('Mullion',(x,1.86,1.7),(.055,.09,3.4),bronze,.004)
 box('Mullion light',(x+.03,1.81,1.7),(.006,.01,3.4),brass,.001)
box('Sill grille',(0,1.8,.07),(7,.2,.14),bronze,.006)
for j in range(70):box('Grille slot',(-3.45+j*.1,1.69,.07),(.04,.01,.09),black,.002)
box('Soffit',(0,1.5,3.42),(7,.8,.12),walnut,.01)
box('Cove light',(0,1.12,3.355),(6.6,.03,.012),warm)
# стены: ореховые панели с латунными швами
for s in [-1,1]:
 box('Wall',(s*2.95,-.2,1.75),(.2,4.6,3.5),walnut,.01)
 for j in range(9):box('Seam',(s*2.84,-2.0+j*.45,1.75),(.008,.012,3.3),brass,.002)
box('Ceiling',(0,-.6,3.48),(7,5,.04),walnut)
# комод у окна и макет «Рай миллионеров» под стеклом
box('Credenza',(1.18,1.42,.36),(1.5,.46,.72),walnut,.02)
box('Credenza top',(1.18,1.42,.725),(1.54,.5,.02),black,.004)
for j in range(3):box('Credenza line',(.69+j*.49,1.181,.36),(.006,.004,.6),brass,.001)
mq=joint('Рай миллионеров',(1.13,1.42,.745),None,(0,0,-.08))
board=material('Model board','ece6da',.6)
lawn=material('Lawn','7ea35c',.7)
lake=material('Lagoon','3e8db0',.22)
villa=material('Villa','f4efe6',.5)
roof=material('Roof','8c4a3a',.5)
treem=material('Laurel','2f6a48',.6)
box('Board',(0,0,.012),(.86,.4,.024),board,.004,mq)
box('Lawn',(0,0,.026),(.82,.36,.004),lawn,.001,mq)
for k in range(9):orb('Lake',(-.06+.035*sin(k),-.02+.02*cos(k*1.7),.029),(.1+.02*sin(k*2),.06,.003),lake,mq)
for k,(x,yy) in enumerate([(-.33,.12),(-.24,-.11),(-.14,.13),(.04,.13),(.15,-.12),(.25,.12),(.33,-.1),(-.33,-.1),(.08,-.12)]):
 a=joint('Villa',(x,yy,.028),mq,(0,0,.3*sin(k*3.1)))
 box('House',(0,0,.012),(.052,.038,.024),villa,.002,a)
 box('Roof',(0,0,.026),(.058,.044,.006),roof,.001,a)
 box('Pool',(.0,-.032*(1 if yy>0 else -1),.029),(.03,.014,.002),lake,.0005,a)
import random as _r
_r.seed(5)
for k in range(30):orb('Tree',(_r.uniform(-.4,.4),_r.uniform(-.17,.17),.04),(.013,.013,.016),treem,mq,N=10)
for sx in [-1,1]:
 for sy in [-1,1]:rod('Case edge',(sx*.44,sy*.21,.004),(sx*.44,sy*.21,.2),.002,brass,mq)
 rod('Case edge',(sx*.44,-.21,.2),(sx*.44,.21,.2),.002,brass,mq)
for sy in [-1,1]:rod('Case edge',(-.44,sy*.21,.2),(.44,sy*.21,.2),.002,brass,mq)
light('Model spot',(1.13,1.2,1.4),(1.13,1.42,.75),'ffd6a0',40,.2)
