import sys;sys.path.insert(0,'.')
from comp import *   # A,B,W,LA,LB,kA,kB,gX,gY,GW,GH,RES
G=lambda k:W[k]
yy,xx=np.mgrid[0:GH,0:GW];XL=GX0+xx/RES;YL=GY1-yy/RES
# линия раздела: выше — голова с A, ниже — шея/ворот/спина с B
c0,c1=(-.1,.033),(.5,.183);sl=(c1[1]-c0[1])/(c1[0]-c0[0])
above=YL>c0[1]+sl*(XL-c0[0])
Afg=G('Askin')|G('Ask'+'inD')|G('Ahair')|G('Aink')
Bb=G('Bskin')|G('BskinD')|G('Bhair')|G('Bshirt')
Bfg=Bb|(G('Bink')&(cv2.dilate(Bb.astype(np.uint8),K(7))>0)&(cv2.erode(cv2.dilate(Bb.astype(np.uint8),K(15)),K(9))>0))
Bfg&=~(G('Bshirt')&(YL<-.165)&(XL>-.02))
sil=(Afg&above)|(Bfg&~above)
sil=cv2.morphologyEx(sil.astype(np.uint8),cv2.MORPH_OPEN,K(7));sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,K(9))
sil=cv2.GaussianBlur(sil.astype(np.float32),(9,9),0)>.5
n,cc,st,_=cv2.connectedComponentsWithStats(sil.astype(np.uint8));sil=cc==(1+np.argmax(st[1:,4]))
def P(mask,eps=1.6,minA=60,allc=False,smooth=True):
  return polys(mask,lambda gx:gX(gx),lambda gy:gY(gy),eps,minA,allc,smooth)
out={}
out['SIL']=P(sil,1.4)[0]
box=lambda x0,x1,y0,y1:(XL>x0)&(XL<x1)&(YL>y0)&(YL<y1)
sm=lambda m,r=5:cv2.GaussianBlur(m.astype(np.float32),(r,r),0)>.5
# волосы A (+ обводка вокруг волос)
hair=(G('Ahair')|(G('Aink')&(cv2.dilate(G('Ahair').astype(np.uint8),K(9))>0)))&above&sil
hair=sm(cv2.morphologyEx(hair.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0)
hair=(cv2.dilate(hair.astype(np.uint8),K(5))>0)&sil&above
brow=hair&box(-.34,-.06,.57,.68)
hairM=hair&~box(-.34,-.06,.55,.68)
n,cc,st,_=cv2.connectedComponentsWithStats(hairM.astype(np.uint8));hairM=cc==(1+np.argmax(st[1:,4]))
out['HAIR']=P(hairM,1.4)[0]
out['BROW']=P(brow,1.0,20)[0]
# пряди: тёмные линии внутри волос
outl=cv2.dilate((~sil).astype(np.uint8),K(5))>0
inkA=G('Aink')&~outl
hs=inkA&(cv2.erode(hairM.astype(np.uint8),K(7))>0)
out['HSTR']=P(hs,.8,15,True,False)
# глаз
eb=box(-.3,-.08,.5,.59)
BW=warp(B['L']>228,MB)
out['EYEW']=P(BW&eb,.8,8,True)
dk=G('Bink')&eb&~(cv2.dilate(BW.astype(np.uint8)*0,K(3))>0)
n,cc,st,cen=cv2.connectedComponentsWithStats(dk.astype(np.uint8))
out['EYEL']=P(dk,.7,6,True,False)
# ухо: оболочка линий уха
er=box(.17,.40,.33,.64)&G('Aink')
n,cc,st,_=cv2.connectedComponentsWithStats(er.astype(np.uint8));big=1+np.argmax(st[1:,4]);ear1=cc==big
ys,xs=np.nonzero(ear1);hull=cv2.convexHull(np.stack([xs,ys],1).astype(np.int32))
out['EAR']=[[round(gX(x),4),round(gY(y),4)] for x,y in chaikin(cv2.approxPolyDP(hull,1.5,True)[:,0,:].astype(float),2)]
hm=np.zeros((GH,GW),np.uint8);cv2.fillPoly(hm,[hull],1)
earin=G('Aink')&(cv2.erode(hm,K(5))>0)
out['EARL']=P(ear1|earin,.7,8,True,False)
out['NOSE']=P(inkA&box(-.42,-.18,.33,.47),.7,6,True,False)
out['MOUTH']=P(inkA&box(-.42,-.18,.2,.33),.7,6,True,False)
# тени: выше раздела — с A, ниже (под челюстью) — с B
Lf0=A['L'].astype(np.float32);mu0=cv2.blur(Lf0,(7,7));sd0=np.sqrt(np.maximum(cv2.blur(Lf0*Lf0,(7,7))-mu0*mu0,0))
stz=cv2.morphologyEx(((sd0>2.2)&(A['skin']|A['skinD'])).astype(np.uint8),cv2.MORPH_CLOSE,K(25))
stz=warp(cv2.dilate(stz,K(9))>0,MA)
shd=(G('AskinD')&above&~(stz&~box(.15,.45,.3,.7)))|(G('BskinD')&~above)|(G('BskinD')&box(-.2,.42,-.2,.3))   # тень под челюстью — со строгого профиля
shd=cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0
shd=sm(cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)&sil
out['SHD']=P(shd,1.2,25,True)
out['NECKL']=P(G('Bink')&~above&box(-.1,.5,-.2,.25)&~(cv2.dilate((~sil).astype(np.uint8),K(9))>0),.7,10,True,False)
# воротник B
sh=G('Bshirt')&~above&(YL>-.17)
sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0;sh=sm(sh,13);out['SHIRT']=P(sh,2.2,60,True)
# линия верха воротника (для веса)
cols=[gx for gx in range(GW) if sh[:,gx].any()]
ct=[(gX(gx),gY(np.nonzero(sh[:,gx])[0].min())) for gx in cols]
A_=np.polyfit([p[0] for p in ct],[p[1] for p in ct],1);out['CTOP']=[round(A_[0],4),round(A_[1],4)]
print('CTOP',A_)
# щетина: точечная текстура на коже A (локальный разброс яркости)
Lf=A['L'].astype(np.float32);mu=cv2.blur(Lf,(7,7));sd=np.sqrt(np.maximum(cv2.blur(Lf*Lf,(7,7))-mu*mu,0))
skA=(A['skin']|A['skinD'])&~(cv2.dilate(A['ink'].astype(np.uint8),K(9))>0)
st_=(sd>2.2)&skA&(mu<186)
st_=cv2.morphologyEx(st_.astype(np.uint8),cv2.MORPH_CLOSE,K(21));st_=cv2.morphologyEx(st_,cv2.MORPH_OPEN,K(9))
SW=warp(st_>0,MA)&above&sil
SW=sm(SW,15)
out['STUB']=P(SW,2.0,400,False)
# верх пиджака B — в координатах туловища duh10
nB,cyB,irB=LB;jk=B['jack']
pts=[]
for px in range(1000,200,-5):
  col=np.nonzero(jk[600:1000,px])[0]
  if len(col):pts.append((px,600+col.min()))
JT=[]
for px,py in pts:
  xl=-.38+(px-nB[0])*kB;yl=.05+(cyB-py)*kB
  if -.06<=xl<=.67:JT.append([round(xl,4),round(yl,4)])
out['JTOP']=JT
print('JTOP',JT[:2],JT[-2:],len(JT))
BL=warp(B['L']<40,MB)
tie=G('Bjack')&BL&~above&(XL<.12)&(YL>-.40)
tie=sm(cv2.morphologyEx(tie.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0,7)
out['TIE']=[]
json.dump(out,open('gmax2.json','w'))
print({k:(len(v) if (not v or not isinstance(v[0],list) or not isinstance(v[0][0],list)) else [len(s) for s in v]) for k,v in out.items()})
