# characters/pose_c.py — поза героя за столом (руки по IK, как в motion.py ChatGPT) и 5 кадров для проверки.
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
def pose(i,lean=0,hd=(0,0,0)):
 p=V((0,.012-.1*lean,-.006*lean))
 r=Euler((-.08+.26*lean,0,.0))
 pivot=V((0,0,.963));p+=pivot-r.to_matrix()@pivot
 move(body,p,i);angles(body,r,i)
 angles(head,(.06-.16*lean+hd[0],hd[1],hd[2]),i)
 move(head,(0,-.013-.018*lean,1.312+BD.get('neckup',0)),i)
 move(folio,(.03,-.66,.7962),i);angles(folio,(0,0,.05),i)
 for s in [-1,1]:
  a=.34 if s<0 else -.42
  pos=V((s*.185+.01,-.43-.06*lean,.7962 if s<0 else .795))
  hand=hands[int(s>0)];ang=Euler((0,0,a))
  move(hand,pos,i);angles(hand,ang,i)
  S=r.to_matrix()@V((s*BD['shoulder'],0,1.034))+p
  W=pos+ang.to_matrix()@V((0,0,.0381))
  solve_arm(s,S,W,i)
pose(1,POSE['lean'],POSE['head'])
c0=V((0,-.02-.1*POSE['lean'],1.255))
SHOTS={
 'front':((0,-1.06,1.33),(0,-.02,1.25),62),
 'q35':((.6,-.86,1.33),(0,-.02,1.255),62),
 'profile':((1.22,-.04,1.31),(0,-.04,1.265),62),
 'talk':((-.34,-1.0,1.36),(.01,-.12,1.255),64),
 'office':((-.09,-1.8,1.42),(-.01,-.2,1.12),45),
}
scene.cycles.samples=int(os.getenv('S','8'));scene.frame_set(1)
scene.render.resolution_x=int(os.getenv('W','540'));scene.render.resolution_y=scene.render.resolution_x*16//9
for v in os.getenv('VIEW','front,q35,profile').split(','):
 pos,tg,ln=SHOTS[v];c=camera(v,pos,tg,ln,0)
 render(c,'_'+HERO['name']+'_'+v)
