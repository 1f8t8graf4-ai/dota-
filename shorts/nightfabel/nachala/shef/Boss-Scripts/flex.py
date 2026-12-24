# Flexion at the proximal finger joints. A spread grip while pressing the folder,
# each fingertip relaxing at a different rate above the desk.
def flexRight():
 hand=hands[0]
 mesh=next(o for o in hand.children if o.name.startswith('Anatomy'))
 nails=sorted((o for o in hand.children if o.name.startswith('Nail')),key=lambda o:-o.location.x)
 assert len(nails)==4
 mesh.shape_key_add(name='Basis')
 verts=np.empty(len(mesh.data.vertices)*3,dtype=np.float32);mesh.data.vertices.foreach_get('co',verts);verts=verts.reshape(-1,3)
 x,y,z=verts.T
 def fade(dx):
  r=np.clip(dx,0,1)
  return r*r*(3-2*r)
 weight=fade((-y-8.95)/3.3)
 centers=np.array([(1.42-j)*2.22-(j-1.18)*.68 for j in range(4)])[:,None]
 d=np.abs(x[None,:]-centers)
 w=np.exp(-2.28*d*d)
 w=w/(w.sum(axis=0)+.00003)*weight
 for j,obj in enumerate(nails):
  cy,cz=-10.34+.31*j,2.52
  turn=[.329,.382,.469,.558][j]
  key=mesh.shape_key_add(name=['Index','Middle','Ring','Little'][j])
  deformed=verts.copy()
  deformed[:,1]+=w[j]*((y-cy)*(cos(turn)-1)-(z-cz)*sin(turn))
  deformed[:,2]+=w[j]*((y-cy)*sin(turn)+(z-cz)*(cos(turn)-1))
  key.data.foreach_set('co',deformed.ravel())
  norig=obj.location.copy(); rot0=obj.rotation_euler.copy()
  for f,val in [(1,0),(40,0),(52+j, .6+j*.103),(64+j,0),(99,0),(104+j,.14),(115+j,1),(120,.91)]:
   key.value=val;key.keyframe_insert(data_path='value',frame=f)
   py=norig.y-cy;pz=norig.z-cz
   dloc=V((0,py*(cos(turn)-1)-pz*sin(turn),py*sin(turn)+pz*(cos(turn)-1)))
   move(obj,norig+val*dloc,f)
   angles(obj,(rot0.x+turn*val,rot0.y,rot0.z),f)
flexRight()
