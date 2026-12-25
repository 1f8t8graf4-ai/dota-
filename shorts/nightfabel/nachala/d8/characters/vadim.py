# characters/vadim.py — Вадим, лучший друг Макса. Молодой, светловолосый, мягкий.
# Ориентир — рисованный Вадим ChatGPT (zavtra/line/Vadim-Receiver.jpg): круглое мягкое лицо, полные щёки, короткий
# мягкий подбородок, большие тёмные глаза, светлая чёлка с пробором сбоку уходит на лоб, синий костюм, голубая рубашка,
# красный галстук. Вся геометрия своя (профиль, рельеф, глаза, брови, губы, волосы, корпус). Кожа тёплая и мягкая
# (warmskin — свои ступени света только для кожи героя). v1 был худым и угловатым — читался пугалом.
# v4 (по разбору Gemini): тёплые тени и золотой контровой, нормали лица мягче, тень века на белке, второй блик,
# бакенбарды, тень от чёлки на лбу, тёмный пробор и корни, плоские пряди, компактный узел, воротник прижат к груди.
def vadim_relief(x,z):
 u=abs(x);s=1 if x>0 else -1
 a=1+.03*tanh(x/1.5)  # лёгкая асимметрия, плавная (ступенька по центру давала «ямочку» на подбородке)
 face=a*(.7*G((u-3.2)/1.5)*G((z-.3)/1.1)              # глазница мягкая
 -.85*G((u-3.3)/2.25)*G((z-1.95+.09*u)/.72)           # надбровье невысокое
 -.7*G((u-4.6)/2.2)*G((z+2.3)/1.8)                    # скула мягкая
 -.25*G((u-3.4)/1.25)*G((z+3.0)/1.05)                 # «яблочки» щёк
 -.3*G((u-4.4)/2.1)*G((z+5.6)/1.9)                    # щёки
 -.32*G((u-5.2)/1.0)*G((z+7.5+.45*(u-5.2))/.75)       # линия челюсти — чистая тень под ней отделяет лицо от шеи
 -.8*G(u/2.9)*G((z+4.55)/1.8)                         # рот вперёд
 -1.3*G(u/2.3)*G((z+8.5)/1.15)                        # подбородок мягкий, короче, но вперёд
 -.36*G(u/2.7)*G((z+5.85)/.95)                        # нижняя губа
 +.26*G((z+7.15)/.4)*G(u/2.2)                         # ямка под губой
 -.18*G((z+1.15+.05*x)/.55)*G((u-3.4)/1.8)            # под глазом — без мешков
 -.12*G((u-.34)/.2)*G((z+4.15)/.6))                   # фильтрум
 nose=(-2.1*G((x-.06)/.95)*G((z+.9)/2.8)              # спинка носа
 -2.2*G((x-.07)/1.05)*G((z+2.75)/.92)                 # кончик мягкий
 -.8*G((u-1.3)/.55)*G((z+3.07)/.6)                    # крылья
 +.06*G((u-2.35+(z+3.8)*.46)/.34)*G((z+4.6)/2))       # носогубка — почти нет
 return face+nose

def vh_wrap(a):return (a+pi)%(2*pi)-pi
VH_AP=-.62  # пробор справа у героя (в кадре слева), чёлка уходит направо и вниз на лоб
VH_HL=[(0,6.5),(.42,6.4),(.8,5.7),(1.05,4.6),(1.3,2.6),(1.55,.9),(1.8,-.9),(2.2,-3.0),(2.7,-5.3),(3.1416,-6.0)]
def vh_fr(a):a=vh_wrap(a);return sm(-.5,.7,a)*(1-sm(.95,1.4,a))      # чёлка: по диагонали от пробора к виску
def vh_sb(a):return G((abs(vh_wrap(a))-1.4)/.075)                       # бакенбард перед ухом
def vh_line(a):return cosi(VH_HL,abs(vh_wrap(a)))-2.9*vh_fr(a)-2.3*vh_sb(a)
def vadim_hairshade(x,y,z):
 # тень от чёлки и края волос на лбу (свет без теней от предметов — тень рисуем в цвете кожи)
 rx,ry,cy=profile(z)
 if y>cy or rx<.5:return 0
 a=asin(max(-1,min(1,x/rx)));d=vh_line(a)-z
 if d>1.7:return 0
 d=max(d,0)   # над краем волос — та же тень (иначе по краю светлая «пила»)
 return min(.7,.6*vh_fr(a)*(1-d/1.7)**1.3+.28*max(0,1-d/.9))

def vadim_hair():
 AP=VH_AP;fr=vh_fr
 def hline(a):return vh_line(a)
 def thick(a,z,v):
  top=sm(4.0,9.2,z);back=sm(1.6,2.6,abs(a))
  t=.26+(1.05-.26)*top*(1-.45*back)
  t+=.35*G((wrap(a-AP)-.62)/.6)*top*(1-back)          # объём справа от пробора
  t+=.4*fr(a)*sm(2.5,7.0,z)                           # чёлка стоит над лбом
  t*=1-.5*G(wrap(a-AP)/.07)*sm(5.5,8,z)               # бороздка пробора
  return t*max(.6*fr(a),min(1,v*5)**.6)               # край чёлки висит над лбом, а не прилип
 def hpt(a,v,extra=0):
  h=hline(a);z=h+(Z1-.05-h)*sin(v*pi/2)
  return shellpt(a,z,thick(a,z,v)+extra)
 hs=grid('Hair shell',lambda u,v:hpt(u*2*pi-pi,v),180,40,hair,head,closed=True)
 at=hs.data.color_attributes.new(name='Roots',type='FLOAT_COLOR',domain='POINT')
 cH=V(rgb(HERO['colors']['hair'])[:3]);cD=V(rgb(HERO['colors']['hairD'])[:3]);cA=V(rgb(HERO['colors']['ash'])[:3])
 for vt in hs.data.vertices:
  x,y,z=vt.co;cy_=profile(max(Z0,min(Z1,z)))[2];a=atan2(x,-(y-cy_))
  part=G(wrap(a-AP)/.13)*sm(5.0,8.0,z)                        # пробор
  root=max(0,1-(z-vh_line(a))/1.1)                             # у края — корни
  crown=sm(7.5,11.5,z)*(1-sm(1.4,2.4,abs(a)))*G(wrap(a-AP-.75)/.6)  # блик на макушке справа от пробора
  c=cH.lerp(cD,min(.75,.8*part+.45*root)).lerp(cA,.35*crown)
  at.data[vt.index].color=(*c,1)
 mh=hair.copy();nh=mh.node_tree.nodes.new('ShaderNodeVertexColor');nh.layer_name=at.name;mh.node_tree.links.new(nh.outputs['Color'],mh.node_tree.nodes['Principled BSDF'].inputs['Base Color']);hs.data.materials[0]=mh
 # пряди — крупные пучки, как на рисунке ChatGPT: несколько светлых прядей, без «расчёски»
 def ribbon(a0,v0,L,w,lift,ma):
  def f(u,t):
   return hpt(a0+L*t+(u-.5)*w*(1-.7*t),max(0,v0*(1-t)**1.35),.05+lift*t*t)
  grid('Lock',f,3,16,ma,head)
 for i in range(14):   # чёлка лентами
  ribbon(AP+.03+un(-.02,.02),.42+.52*i/13,un(1.0,1.65),un(.1,.16),un(.12,.3),pick([hair,hair,ash,hairD]))
 for i in range(10):   # макушка и затылок лентами назад
  a0=AP+un(-.2,1.2);ribbon(a0,un(.95,1),un(.9,1.5)*(1 if a0>AP+.5 else -1),un(.12,.18),un(.1,.22),pick([hair,hairD,hair]))
 for i in range(6):   # чёлка: от пробора через макушку направо и вниз на лоб
  v0=.45+.5*i/15+un(-.02,.02);L=un(1.0,1.7)
  pts=[hpt(AP+.04+L*f,max(.0,v0*(1-f)**1.4),.08+.05*f) for f in [j/12 for j in range(13)]]
  strand(pts,un(.13,.2),pick([hair,hair,hair,ash]),(.15,.35))
 for i in range(6):   # короткая сторона за пробором
  v0=.1+.8*i/9;L=un(.5,.75)
  pts=[hpt(AP-.04-L*f,max(.02,v0*(1-.6*f)),.05) for f in [j/9 for j in range(10)]]
  strand(pts,un(.1,.14),pick([hair,hair,hairD]))
 for i in range(10):   # затылок
  a0=pick([1,-1])*un(1.5,3.14);v0=un(.75,.95)
  pts=[hpt(a0+.08*f*(1 if a0>0 else -1),max(.03,v0*(1-.95*f)),.04) for f in [j/10 for j in range(11)]]
  strand(pts,un(.1,.14),pick([hair,hair,hairD]))

HERO=dict(
 name='vadim',
 prof=[(-10.6,.03,.03,-6.8),(-10.45,2.1,.6,-6.6),(-10.05,3.4,1.45,-6.45),(-9.0,4.6,2.55,-6.05),(-7.3,5.85,4.3,-4.6),(-4.9,7.15,7.0,-2.0),(-2.3,7.75,8.6,-.6),(.5,7.55,9.25,.1),(3.75,7.8,9.5,.1),(6.1,7.65,9.15,.22),(8.2,7.15,8.4,.47),(10,5.95,6.8,.75),(11.3,4.1,5.0,.85),(12.1,1.8,2.3,.8),(12.35,.02,.02,.78)],
 ex=2.35,relief=vadim_relief,rot=(.02,-.03,.05),k=.0106,
 colors=dict(skin='e0a47e',skin2='bb735a',fold='a05e4b',hair='a67d4c',ash='bb9a68',hairD='6e5035',brow='6b4d33',lip='b8695b',lip2='9a574b',dark='3f2b25',sclera='e4dacd',iris='3b4656'),
 skintone=dict(hshade='93533f',blush=.62,sock=.22,jaw=.0,crease=.14,planes=0,stubble=0),
 warmrim=[(.78,(0,0,0)),(.87,(.1,.06,.025)),(.97,(.34,.22,.09))],
 warmskin=[(0,(.26,.13,.09)),(.407,(.42,.24,.17)),(.555,(.72,.48,.36)),(.615,(1.06,.96,.84)),(.86,(1.24,1.12,.97)),(1,(1.45,1.31,1.1))],nsmooth=.4,hairshade=vadim_hairshade,
 ear=dict(x=7.45,k=.8,z=-1.15),
 nose=dict(w=.95,dz=.18,dx=.06,line=.08),
 mouth=dict(z=-5.75,w=2.55,lu=.34,ll=.52,pro=.22,tilt=.04,smile=.15,open=0,corner=0),
 eyes={-1:dict(ec=3.22,ew=1.52,eh=.6,z=0,slant=.07,lidh=.95,bulge=.9,lash=.22,crease=.07,creasev=.9,lowcrease=0,lowline=.03,iris=1.4,catch=1.6,catch2=1,lidshadow=.12),
        1:dict(ec=3.26,ew=1.54,eh=.62,z=.03,slant=.07,lidh=.97,bulge=.88,lash=.22,crease=.07,creasev=.92,lowcrease=0,lowline=.03,iris=1.4,catch=1.6,catch2=1,lidshadow=.12)},
 gaze=(.06,-.02),verge=.02,
 brows={-1:dict(path=[(1.15,1.7,.35),(1.65,1.9,.95),(3.1,2.0,1),(4.4,1.96,.85),(5.2,1.76,.5),(5.8,1.38,.05)],w=.42,strokes=9),
         1:dict(path=[(1.15,1.77,.35),(1.65,1.97,.95),(3.1,2.08,1),(4.4,2.03,.85),(5.2,1.82,.5),(5.8,1.43,.05)],w=.42,strokes=9)},
 folds=[],forehead=0,hair=vadim_hair,
 body=dict(neck=(.8,.82),collar=.74,tor=[(.5,.168,.15),(.74,.198,.176),(.845,.222,.195),(.957,.228,.192),(1.068,.226,.158),(1.11,.228,.135),(1.144,.19,.108),(1.152,.138,.086),(1.19,.074,.06)],
  shoulder=.205,sleeve=.86,neckup=0,hand=.0094,suit='2f4566',lapel='35507a',shirt='bcd3ec',tie='a3262f',cs=.82,ts=.8,seam='1e2a3d',bindcol='22324a',bind=.0012,cpd=.019,knot='slim',ring=False,watch='steel'),
)
