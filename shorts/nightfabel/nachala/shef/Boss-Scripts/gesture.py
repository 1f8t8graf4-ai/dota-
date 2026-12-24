def shape(points):
 a=[V(p) for p in points];seq=[]
 for j in range(len(a)-1):
  A,B,C,D=a[max(0,j-1)],a[j],a[j+1],a[min(len(a)-1,j+2)]
  for i in range(6):
   t=i/6;seq.append(B+(C-A)*.5*t+(A*2-B*5+C*4-D)*.5*t*t+(-A+B*3-C*3+D)*.5*t**3)
 seq.append(a[-1]);verts=[];faces=[];n=20
 X=V((0,1,0))
 for j,T in enumerate(seq):
  Z=(seq[min(j+1,len(seq)-1)]-seq[max(0,j-1)]).xyz.normalized();Y=Z.cross(X).normalized();X=Y.cross(Z)
  for i in range(n):
   u=i*2*pi/n;verts.append(T.xyz+(X*cos(u)+Y*sin(u))*max(.022,T.w))
   if j>0:
    l=(j-1)*n+i;k=(j-1)*n+(i+1)%n;faces.append((l,k,k+n,l+n))
 faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
 return geo('Anatomy',verts,faces,skin,None,smooth=True)
# a fused, palm-down hand with four articulated finger profiles and opposed thumb
hands=[];upper=[];lower=[]
for s in [-1,1]:
 hand=joint('R / Offer' if s==-1 else 'L / Rest',s=.01);hands.append(hand)
 meshes=set(scene.objects)
 # wrist to knuckles
 for j in range(4):
  x=s*(j-1.42)*2.22
  shape([(x*.5,4.7,3.98,.83),(x*.59,1.4,3.95,1.74),(x*.71,-1.62,3.68,1.81),(x*.93,-5.7,3.12,1.85),(x,-8.66+j*.24,2.77,1.41),(x,-9.41,2.37,1.0)])
  l=[16.18,16.98,16.23,14.61][j]
  fx=x+s*(j-1.18)*(.68 if s==-1 else .34)
  r=[1.09,1.12,1.062,.951][j]
  shape([(x,-7.3,2.91,r*1.3),(x,-9.2,2.77,r*1.068),(x*.48+.52*fx,-11.8+.36*j,2.56,r*1.05),(fx,-l+2,1.568,r*.928),(fx,-l,r*.831,r*.833),(fx,-l-.544,r*.741,.5),(fx,-l-.723,r*.7,.075)])
 shape([(-s*1.4,.15,3.64,1.75),(-s*3.4,-3.41,2.84,1.99),(-s*4.42,-6.03,1.93,1.46),(-s*5.87,-7.85,1.54,1.24),(-s*7.31,-9.88,1.059,1.03),(-s*7.7,-10.51,.94,.33)])
 orb('Palm breadth',(0,-3.56,3.78),(4.06,5.63,1.85),skin,None,(.155,0,0))
 objs=list(set(scene.objects)-meshes)
 bpy.ops.object.select_all(action='DESELECT')
 for o in objs:o.select_set(True)
 bpy.context.view_layer.objects.active=next(o for o in objs if o.name.startswith('Anatomy'))
 bpy.ops.object.join();o=bpy.context.object;o.data.remesh_voxel_size=.123
 bpy.ops.object.voxel_remesh()
 o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),dtype=bool))
 o.data.materials.clear();o.data.materials.append(skin)
 mod=o.modifiers.new('Skin','SMOOTH');mod.factor=.76;mod.iterations=6
 dec=o.modifiers.new('Economy','DECIMATE');dec.ratio=.246
 for modif in list(o.modifiers):bpy.ops.object.modifier_apply(modifier=modif.name)
 o.parent=hand
 for j in range(4):
  x=s*(j-1.42)*2.22;fx=x+s*(j-1.18)*(.68 if s==-1 else .34)
  l=[16.18,16.98,16.23,14.61][j];r=[1.09,1.12,1.062,.951][j]
  orb('Nail',(fx,-l+.36,1.615*r+.26),(.643*r,.78*r,.128),nail,hand,(.42,0,0),N=16)
  if not C:
   for q in range(2):
    k=x*.48+.52*fx
    curve('Crease',[(k-.65,-11.73+.36*j+q*.206,2.38+r,.05),(k,-11.82+.36*j+q*.206,2.56+r*1.053,.88),(k+.65,-11.71+.36*j+q*.206,2.39+r,.04)],.053,skin2,hand)
  if s==1 and j==2:
   cyl('Signet',(x+.13,-10.42,2.71),1.24,.806,gold,hand,(1.67,.04,.16),.09)
   box('Onyx',(x+.13,-10.42,3.875),(1.4,1.043,.31),black,.112,hand)
 orb('Thumb nail',(-s*7.146,-9.68,1.958),(.68,.77,.214),nail,hand,(.29,-s*.35,-s*.55),N=16)
 # tapered sleeves point in local Z
 up=joint('Shoulder');lo=joint('Elbow');upper.append(up);lower.append(lo)
 for part,profile_,parent in [('Jacket', [(-.095,.008),(-.081,.059),(-.046,.086),(.018,.096),(.065,.092),(.173,.083),(.213,.079),(.227,.082),(.235,.083),(.241,.073),(.253,.076),(.266,.081),(.298,.077),(.333,.068),(.359,.027),(.36,.001)],up),('Forearm',[(-.071,.002),(-.052,.049),(-.019,.073),(.025,.079),(.055,.078),(.073,.073),(.084,.076),(.109,.072),(.124,.065),(.132,.066),(.135,.069),(.151,.068),(.21,.059),(.237,.057),(.242,.057),(.242,.053),(.235,.049)],lo)]:
  def sleeve(u,v):
   a=2*pi*u;z,r=profile_[round(v*(len(profile_)-1))];r*=1+.028*cos(3*a+5*v)+.02*sin(7*a-2.1*v)
   return (r*sin(a),-r*.963*cos(a),z+sin(2*a+.53)*.012*sin(pi*v))
  o=grid(part,sleeve,26,len(profile_)-1,navy,parent,closed=True)
  md=o.modifiers.new('Fold','SUBSURF');md.render_levels=2;md.levels=1
 cyl('Cuff',(0,0,.235),.046,.053,shirt,lo,b=.003)
 cyl('Cuff trim',(0,0,.2595),.0461,.001,white,lo)
 for j in range(3):orb('Horn button',(s*.048,.033,.212-j*.021),(.008,.009,.009),black,lo,N=16)
 if s==1:
  cyl('Bracelet',(0,.008,3.81),3.493,2.22,brass,hand,(pi/2,0,0),.14)
  for rad,h,ma in [(2.41,7.19,gold),(2.07,7.45,mat),(.18,7.59,gold)]:cyl('Timepiece',(0,.008,h),rad,.36,ma,hand,b=.095)
  for a in range(12):orb('Hour',(1.808*cos(a*pi/6),1.808*sin(a*pi/6),7.65),(.104,.104,.104),gold,hand,N=8)
  curve('Hands',[(-1.307,.63,7.7),(0,0,7.7),(.41,-.839,7.7)],.12,gold,hand,poly=True)
# contract and folio
folio=joint('Кредитное дело')
box('Cover',(0,0,.003),(.291,.358,.006),wine,.0027,folio)
box('Leaves',(0,0,.0078),(.267,.344,.0041),pap,.0013,folio)
for s in [-1,1]:
 for j in [-1,1]:box('Corners',(s*.1345,j*.1695,.0067),(.019,.017,.0018),gold,.0006,folio)
box('Spine',(-.136,0,.008),(.012,.349,.013),wine,.003,folio)
deed=material('Agreement','f7f3e8',.8);texture(deed,'loan.png')
uvquad('Loan',[(-.12,-.17,.0101),(.12,-.17,.0101),(.12,.17,.0101),(-.12,.17,.0101)],deed,folio)
# pen within reach
rest=joint('Pen',(.226,-.702,.80294),None,(0,pi/2,1.15),.01)
lathe('Enamel',(0,0,0),[(0,.025),(.23,.398),(.55,.493),(2.62,.571),(9.57,.596),(9.8,.662),(11.77,.689),(13.27,.604),(13.54,.52),(13.71,.295),(13.76,.04)],black,rest,N=32)
for z,r,h in [(.6,.525,.16),(2.63,.589,.053),(9.76,.687,.08),(9.93,.696,.154),(10.15,.696,.052),(13.24,.62,.121)]:cyl('Band',(0,0,z),r,h,gold,rest,b=.011)
curve('Clip',[(-.51,-.47,13.18),(-.57,-.61,13.031),(-.63,-.69,11.688),(-.55,-.56,10.63),(-.51,-.5,10.58)],.081,gold,rest)
