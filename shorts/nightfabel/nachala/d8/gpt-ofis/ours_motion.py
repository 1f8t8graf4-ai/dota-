# Быстрое действие: шеф уже смотрит на нас, наклоняется, кладёт кисть на папку и резко толкает её.
# Папка отрывается от руки и сама едет по сукну через весь стол — к рукам Макса.
def solve_arm(s,S,W,i):
 idx=int(s>0);t=W-S;L=t.length;b=t.normalized()
 u=(L*L+.306**2-.282**2)/(2*L)
 h=sqrt(max(.00032,.306**2-u*u));out=V((s*.69,.09,-.78));side=(out-b*b.dot(out)).normalized()
 elbow=S+b*u+side*h
 elbow.z=max(elbow.z,.82 if elbow.y>-.266 else .868)
 for p,a,z,l in [(upper[idx],S,elbow,.306),(lower[idx],elbow,W,.282)]:
  diff=z-a
  p.rotation_mode='QUATERNION'
  normal=diff.normalized();xx=V((1,0,0));y=normal.cross(xx).normalized()
  p.rotation_quaternion=Matrix((y.cross(normal),y,normal)).transposed().to_quaternion()
  move(p,a,i);kf(p,'rotation_quaternion',i);size(p,(1,1,diff.length/l),i)
def lin01(i,a,b):return min(1,max(0,(i-a)/(b-a)))
GLIDE=.4
def blocking(i):
 turn=1.
 incline=clock01(i,6,24)-.72*clock01(i,42,70)
 reach=clock01(i,9,24);push=clock01(i,24,33)**1.6
 lookdown=clock01(i,12,22)-clock01(i,30,42)
 release=clock01(i,33,45)
 g=lin01(i,33,52);glide=1-(1-g)**2.4
 p=V((-.014-.025*incline,.037-.118*incline,-.01-.012*incline+.0029*sin(i*.091)))
 r=Euler((-.108+.271*incline,.062-.139*incline,.19*(1-turn)+.155-.264*incline))
 pivot=V((0,0,.963));p+=pivot-r.to_matrix()@pivot
 move(body,p,i);angles(body,r,i)
 angles(head,(.104+.205*lookdown-.169*incline-.075*turn+.028*sin(.122*i),-.086+.097*incline+.044*turn,.921*(1-turn)-.161+.178*incline-.141*lookdown),i)
 move(head,(0,-.013-.018*incline,1.312-.006*lookdown),i)
 xp=-.059+.07*push;yp=-.609-.2*push
 x=xp-.008*glide;y=yp-GLIDE*glide
 move(folio,(x,y,.7962),i);angles(folio,(0,0,.077-.05*glide),i)
 for s in [-1,1]:
  if s<0:
   a=.251+.075*reach+.132*release
   pos=V((xp-.126-.102*(1-reach)-.047*release,yp+.217+.055*(1-reach)+.111*release,.8065+.041*pulse(i,9,17,24)+.044*release-.010*(1-reach)))
   tilt=-.122*pulse(i,9,17,24)-.042*release
  else:
   a=-.582+.049*incline
   pos=V((.232+.021*incline,-.321-.034*incline,.795))
   tilt=0.
  hand=hands[int(s>0)]
  ang=Euler((tilt,0,a))
  move(hand,pos,i);angles(hand,ang,i)
  S=r.to_matrix()@V((s*.226,0,1.034))+p
  W=pos+ang.to_matrix()@V((0,0,.0381))
  solve_arm(s,S,W,i)
for i in range(1,121):blocking(i)
# камеры: А — Макс сидит напротив; Б — сверху на свои руки; В — ближе к шефу
camA=camera('А · напротив',(0,-2.04,1.26),(.0,-.1,.92),24.5,0)
camB=camera('Б · руки',(.02,-1.75,1.33),(.01,-.96,.8),21,0)
camC=camera('В · ближе',(-.07,-1.62,1.25),(.02,-.05,1.2),40,0)
for c_,a_,b_,f0,f1 in [(camA,V((0,-2.04,1.26)),V((0,-1.96,1.255)),1,34),(camB,V((.02,-1.75,1.33)),V((.02,-1.72,1.32)),35,58),(camC,V((-.07,-1.62,1.25)),V((-.05,-1.5,1.245)),59,120)]:
 c_.location=a_;c_.keyframe_insert('location',frame=f0);c_.location=b_;c_.keyframe_insert('location',frame=f1)
q0=camB.rotation_euler.copy()
for f,dz in [(50,0),(52,.012),(54,-.006),(57,0)]:
 camB.rotation_euler=(q0.x+dz,q0.y,q0.z);camB.keyframe_insert('rotation_euler',frame=f)
for nm,f,c_ in [('А',1,camA),('Б',35,camB),('В',59,camC)]:
 mk=scene.timeline_markers.new(nm,frame=f);mk.camera=c_
cam=camA;close=camC
scene.camera=camA
