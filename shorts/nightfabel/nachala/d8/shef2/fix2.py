# часы садятся на запястье между манжетой и кистью, по форме руки
head.scale*=1.035
hand=hands[1]
for o in list(hand.children):
 if o.name.split('.')[0] in ('Bracelet','Timepiece','Hour','Hands'):bpy.data.objects.remove(o,do_unlink=True)
scene.frame_set(89);bpy.context.view_layer.update()
mesh=next(o for o in hand.children if o.name.startswith('Anatomy'))
Mi=hand.matrix_world.inverted()
W=V((0,0,3.81))
d=(Mi@lower[1].matrix_world.translation-W).normalized()
c=W+d*float(os.getenv('WATCH_OFF','1.1'))
up=V((0,0,1));e2=(up-d*up.dot(d)).normalized();e1=d.cross(e2).normalized()
vs=np.empty(len(mesh.data.vertices)*3);mesh.data.vertices.foreach_get('co',vs);vs=vs.reshape(-1,3)
rel=vs-np.array(c);ax=rel@np.array(d)
sl=rel[np.abs(ax)<.6]
nb=48;R=np.zeros(nb)
if len(sl):
 x=sl@np.array(e1);y=sl@np.array(e2);th=np.arctan2(y,x);rad=np.hypot(x,y)
 b=((th+pi)/(2*pi)*nb).astype(int)%nb
 for i in range(nb):
  m=rad[b==i]
  if len(m):R[i]=m.max()
ok=R>0
print('ЧАСЫ: точек в срезе',len(sl),'секторов',int(ok.sum()),'макс',R.max() if ok.any() else 0)
if ok.sum()<nb*.5:R[:]=0;ok=R>0
ang=np.arange(nb)/nb*2*pi-pi+pi/nb
fb=np.sqrt(1/((np.cos(ang)/3.0)**2+(np.sin(ang)/2.15)**2))
R=np.where(ok,R,fb)
for _ in range(3):R=np.maximum(R,(np.roll(R,1)+np.roll(R,-1)+R)/3)
R=np.maximum(R,(np.roll(R,1)+np.roll(R,-1))/2)
R+=.22
def band(u,v):
 a=u*2*pi-pi;r=np.interp(a,ang,R,period=2*pi)
 p=c+d*((v-.5)*1.7)+(e1*cos(a)+e2*sin(a))*r
 return tuple(p)
bo=grid('Bracelet',band,72,2,brass,hand,closed=True)
so=bo.modifiers.new('Steel','SOLIDIFY');so.thickness=.32;so.offset=1
topR=float(np.interp(pi/2,ang,R,period=2*pi))
q=up.rotation_difference(e2)
face=c+e2*(topR+.25)
cyl('Timepiece',face,1.72,.42,gold,hand,q,b=.08)
cyl('Timepiece',face+e2*.2,1.45,.2,mat,hand,q,b=.03)
for k in range(12):
 a=k*pi/6;orb('Hour',face+e2*.31+(e1*cos(a)+d*sin(a))*1.2,(.1,.1,.1),gold,hand,N=8)
curve('Hands',[tuple(face+e2*.34+e1*-.75+d*.35),tuple(face+e2*.34),tuple(face+e2*.34+e1*.3+d*-.85)],.09,gold,hand,poly=True)
