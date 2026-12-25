# Руки Макса от первого лица: та же лепка кистей, что у шефа (gesture.py), моложе кожа, синий костюм, стальные часы слева.
maxskin=material('Skin','d9a184',.57)
maxnail=material('Nail','f0c4ae',.32)
maxwool=material('Wool','24395c',.74)
steelface=material('Platinum','dfe5ec',.2,.92)
povhands=[]
def max_hand(s,W,E,yaw):
 global skin,nail
 keep=(skin,nail);skin,nail=maxskin,maxnail
 hand=joint('Макс · '+('правая' if s==-1 else 'левая'),s=.01);povhands.append(hand)
 meshes=set(scene.objects)
 for j in range(4):
  x=s*(j-1.42)*2.22
  shape([(x*.5,4.7,3.98,.83),(x*.59,1.4,3.95,1.74),(x*.71,-1.62,3.68,1.81),(x*.93,-5.7,3.12,1.85),(x,-8.66+j*.24,2.77,1.41),(x,-9.41,2.37,1.0)])
  l=[16.18,16.98,16.23,14.61][j];fx=x+s*(j-1.18)*.5;r=[1.04,1.07,1.01,.9][j]
  shape([(x,-7.3,2.91,r*1.3),(x,-9.2,2.77,r*1.068),(x*.48+.52*fx,-11.8+.36*j,2.56,r*1.05),(fx,-l+2,1.568,r*.928),(fx,-l,r*.831,r*.833),(fx,-l-.544,r*.741,.5),(fx,-l-.723,r*.7,.075)])
 shape([(-s*1.4,.15,3.64,1.75),(-s*3.4,-3.41,2.84,1.99),(-s*4.42,-6.03,1.93,1.46),(-s*5.87,-7.85,1.54,1.24),(-s*7.31,-9.88,1.059,1.03),(-s*7.7,-10.51,.94,.33)])
 orb('Palm breadth',(0,-3.56,3.78),(3.96,5.5,1.8),skin,None,(.155,0,0))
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
  x=s*(j-1.42)*2.22;fx=x+s*(j-1.18)*.5
  l=[16.18,16.98,16.23,14.61][j];r=[1.04,1.07,1.01,.9][j]
  orb('Nail',(fx,-l+.36,1.615*r+.26),(.643*r,.78*r,.128),nail,hand,(.42,0,0),N=16)
  for q in range(2):
   k=x*.48+.52*fx
   curve('Crease',[(k-.65,-11.73+.36*j+q*.206,2.38+r,.05),(k,-11.82+.36*j+q*.206,2.56+r*1.053,.88),(k+.65,-11.71+.36*j+q*.206,2.39+r,.04)],.05,skin2,hand)
 orb('Thumb nail',(-s*7.146,-9.68,1.958),(.68,.77,.214),nail,hand,(.29,-s*.35,-s*.55),N=16)
 if s==1:  # часы на левой руке
  cyl('Bracelet',(0,.008,3.81),3.493,2.22,steelface,hand,(pi/2,0,0),.14)
  for rad,h,ma in [(2.41,7.19,steelface),(2.07,7.45,black),(.18,7.59,steelface)]:cyl('Timepiece',(0,.008,h),rad,.36,ma,hand,b=.095)
  for a in range(12):orb('Hour',(1.808*cos(a*pi/6),1.808*sin(a*pi/6),7.65),(.104,.104,.104),white,hand,N=8)
  curve('Hands',[(-1.307,.63,7.7),(0,0,7.7),(.41,-.839,7.7)],.12,white,hand,poly=True)
 skin,nail=keep
 # предплечье в рукаве: от локтя к запястью
 lo=joint('Макс · рукав')
 prof=[(-.071,.002),(-.052,.049),(-.019,.073),(.025,.079),(.055,.078),(.073,.073),(.084,.076),(.109,.072),(.124,.065),(.132,.066),(.135,.069),(.151,.068),(.21,.059),(.237,.057),(.242,.057),(.242,.053),(.235,.049)]
 def sleeve(u,v):
  a=2*pi*u;z,r=prof[round(v*(len(prof)-1))];r*=1+.028*cos(3*a+5*v)+.02*sin(7*a-2.1*v)
  return (r*sin(a),-r*.963*cos(a),z+sin(2*a+.53)*.012*sin(pi*v))
 so=grid('Forearm',sleeve,26,len(prof)-1,maxwool,lo,closed=True)
 md=so.modifiers.new('Fold','SUBSURF');md.render_levels=2;md.levels=1
 cyl('Cuff',(0,0,.235),.046,.053,shirt,lo,b=.003)
 cyl('Cuff trim',(0,0,.2595),.0461,.001,white,lo)
 for j in range(3):orb('Horn button',(s*.048,.033,.212-j*.021),(.008,.009,.009),black,lo,N=16)
 diff=W-E;nrm=diff.normalized();y_=nrm.cross(V((1,0,0))).normalized()
 lo.rotation_mode='QUATERNION';lo.rotation_quaternion=Matrix((y_.cross(nrm),y_,nrm)).transposed().to_quaternion()
 lo.location=E;lo.scale=(1,1,diff.length/.282)
 ang=Euler((0,0,yaw));pos=W-ang.to_matrix()@V((0,0,.0381))
 hand.rotation_euler=ang;hand.location=pos
 for f in [1,60,120]:  # лёгкое дыхание
  hand.location=pos+V((0,0,.002*sin(f*.07)));hand.keyframe_insert('location',frame=f)
 return hand
# правая (x>0) и левая (x<0): пальцы к шефу (+y)
max_hand(-1,V((.22,-1.47,.833)),V((.31,-1.73,.79)),pi-.22)
max_hand(1,V((-.22,-1.47,.833)),V((-.31,-1.73,.79)),pi+.22)
