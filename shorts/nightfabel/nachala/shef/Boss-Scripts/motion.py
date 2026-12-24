def solve_arm(s,S,W,i):
 idx=int(s>0);t=W-S;L=t.length;b=t.normalized()
 u=(L*L+.306**2-.282**2)/(2*L)
 h=sqrt(max(.00032,.306**2-u*u));out=V((s*.69,.09,-.78));side=(out-b*b.dot(out)).normalized()
 elbow=S+b*u+side*h
 elbow.z=max(elbow.z,.82 if elbow.y>-.266 else .868)
 for p,a,z,l in [(upper[idx],S,elbow,.306),(lower[idx],elbow,W,.282)]:
  diff=z-a
  p.rotation_mode='QUATERNION'
  # regularised forearm twist
  normal=diff.normalized();xx=V((1,0,0));y=normal.cross(xx).normalized()
  p.rotation_quaternion=Matrix((y.cross(normal),y,normal)).transposed().to_quaternion()
  move(p,a,i);kf(p,'rotation_quaternion',i);size(p,(1,1,diff.length/l),i)
def blocking(i):
 turn=clock01(i,19,45);incline=clock01(i,38,78)-.32*clock01(i,101,120)
 reach=clock01(i,40,67);push=clock01(i,68,99)
 lookdown=clock01(i,43,61)-clock01(i,80,104)
 release=clock01(i,100,119)
 p=V((-.014-.025*incline,.037-.118*incline,-.01-.012*incline+.0029*sin(i*.091)))
 r=Euler((-.108+.271*incline,.062-.139*incline,.19*(1-turn)+.155-.264*incline))
 pivot=V((0,0,.963));p+=pivot-r.to_matrix()@pivot
 move(body,p,i);angles(body,r,i)
 angles(head,(.104+.205*lookdown-.169*incline-.075*turn+.028*sin(.122*i),-.086+.097*incline+.044*turn,.921*(1-turn)-.161+.178*incline-.141*lookdown),i)
 move(head,(0,-.013-.018*incline,1.312-.006*lookdown),i)
 x=-.059+.062*push;y=-.609-.178*push
 move(folio,(x,y,.7962),i);angles(folio,(0,0,.077),i)
 for s in [-1,1]:
  if s<0:
   a=.251+.075*reach+.132*release
   pos=V((x-.126-.102*(1-reach)-.047*release,y+.217+.055*(1-reach)+.111*release,.8065+.041*pulse(i,40,51,67)+.044*release-.010*(1-reach)))
   tilt=-.122*pulse(i,40,51,67)-.042*release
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
cam=camera('Кабинет',(-.111,-2.14,1.505),(-.019,-.197,1.101),43,0)
close=camera('Портрет',(.245,-1.283,1.386),(-.035,-.095,1.243),64,0)
scene.camera=cam
