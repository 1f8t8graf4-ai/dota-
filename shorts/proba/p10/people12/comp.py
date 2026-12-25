import sys;sys.path.insert(0,'.')
from v2 import *
RES=600;GX0,GX1,GY0,GY1=-.6,1.1,-.7,1.35
GW,GH=int((GX1-GX0)*RES),int((GY1-GY0)*RES)
def gridM(nose,cy,iris,d=.4996):
  k=d/(cy-iris[1])
  # grid -> image: x_l=GX0+gx/RES ; px=nose_x+(x_l+.38)/k ; y_l=GY1-gy/RES ; py=cy-(y_l-.05)/k
  a=1/(RES*k);bx=nose[0]+(GX0+.38)/k;by=cy-(GY1-.05)/k
  return np.float32([[a,0,bx],[0,a,by]]),k
def warp(mask,M):return cv2.warpAffine(mask.astype(np.uint8)*255,M,(GW,GH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)>127
def gX(gx):return GX0+gx/RES
def gY(gy):return GY1-gy/RES
A=seg('ref_stub.png');B=seg('ref.png')
LA=landmarks(A,(330,380,430,440),340);LB=landmarks(B,(300,360,420,430),330)
MA,kA=gridM(*LA);MB,kB=gridM(*LB)
def prep(S):
  lab=S['lab'].copy();lab[S['ink']]=0;lab=fill_ink(lab)
  return lab
labA=prep(A);labB=prep(B)
W={}
for nm,S,lab,M in [('A',A,labA,MA),('B',B,labB,MB)]:
  for c,i in [('bg',1),('shirt',2),('skin',3),('skinD',4),('hair',5),('jack',6)]:W[nm+c]=warp(lab==i,M)
  W[nm+'ink']=warp(S['ink'],M)
np.savez_compressed('grid.npz',**W)
# предпросмотр наложения
v=np.zeros((GH,GW,3),np.uint8)+30
fa=~(W['Abg']|W['Ajack']|W['Ashirt']);fb=~(W['Bbg']|W['Bjack'])
v[fb]=(0,0,180);v[fa]=(200,120,60);v[fa&fb]=(200,200,200)
for y in np.arange(-.6,1.3,.1):
  gy=int((GY1-y)*RES);v[gy:gy+1,:]=(70,70,70)
for x in np.arange(-.6,1.1,.1):
  gx=int((x-GX0)*RES);v[:,gx:gx+1]=(70,70,70)
cv2.imwrite('overlay.png',v[:,:,::-1])
print('k',kA,kB,'grid',GW,GH)
