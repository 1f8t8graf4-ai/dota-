import numpy as np,cv2,json,sys
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
def seg(path):
  im=cv2.imread(path)[:,:,::-1].astype(np.int32);R,G,B=im[...,0],im[...,1],im[...,2];L=(R*299+G*587+B*114)//1000
  bg=(abs(R-G)<12)&(abs(G-B)<12)&(L>175)&(L<232)&(abs(R-B)<10)
  shirt=(L>=228)&(B>=R-4)&~bg
  skin=(R-B>40)&(L>168)
  skinD=(R-B>28)&(L>95)&(L<=168)&~skin
  jack=(B-R>12)&(L<110)
  ink=(L<38)&~jack
  hair=(L>=38)&(L<95)&(R-B>10)&~skinD
  lab=np.zeros(L.shape,np.uint8)
  for i,m in enumerate([bg,shirt,skin,skinD,hair,jack],1):lab[m]=i
  return dict(im=im,L=L,bg=bg,shirt=shirt,skin=skin,skinD=skinD,jack=jack,ink=ink,hair=hair,lab=lab)
def fill_ink(lab,keep0=None):
  lab=lab.copy()
  for it in range(20):
    m=lab==0
    if not m.any():break
    d=cv2.dilate(lab,np.ones((3,3),np.uint8));lab[m]=d[m]
  return lab
def landmarks(S,eyebox,chinx):
  fg=~(S['bg']|S['jack']|S['shirt'])
  face=(S['skin']|S['skinD']|S['ink'])
  # нос: самая левая точка лица в полосе между глазом и ртом
  y0,y1=eyebox[3],eyebox[3]+150
  ys,xs=np.nonzero(fg[y0:y1,:]);nose=(int(xs.min()),int(y0+ys[xs.argmin()]))
  cm=(S['skin']|S['skinD']);cm=cm.copy();cm[:,chinx:]=0
  # подбородок: самая нижняя точка кожи левее chinx, над воротником (до первой рубашки снизу)
  rows=np.nonzero(cm.any(1))[0];cy=int(rows.max())
  x0,y0,x1,y1=eyebox;sub=(S['L'][y0:y1,x0:x1]<60).astype(np.uint8)
  n,cc,st,cen=cv2.connectedComponentsWithStats(sub)
  i=1+np.argmax(st[1:,4]);iris=(x0+cen[i][0],y0+cen[i][1])
  return nose,cy,iris
def tf(nose,cy,iris,d=.4996):
  k=d/(cy-iris[1]);return k,(lambda px:-.38+(px-nose[0])*k),(lambda py:.05+(cy-py)*k)
def chaikin(P,n=2):
  P=np.asarray(P,float)
  for _ in range(n):
    Q=np.roll(P,-1,0);P=np.stack([.75*P+.25*Q,.25*P+.75*Q],1).reshape(-1,2)
  return P
def polys(mask,X,Y,eps=1.6,minA=40,allc=False,smooth=True):
  cs,_=cv2.findContours(mask.astype(np.uint8)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
  cs=[c for c in cs if cv2.contourArea(c)>=minA]
  if not cs:return []
  if not allc:cs=[max(cs,key=cv2.contourArea)]
  out=[]
  for c in cs:
    a=cv2.approxPolyDP(c,eps if smooth else .7,True)[:,0,:].astype(float)
    if smooth and len(a)>4:a=chaikin(a,2)
    out.append([[round(X(x),4),round(Y(y),4)] for x,y in a])
  return out
