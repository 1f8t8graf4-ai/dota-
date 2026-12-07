# Обводчик Юли и Лёши (07.12) — как trace_hero.py у шефа/Миши/Вадима, с добавками:
#  - Юля: пряди перед лицом убраны (профиль читается на фоне), парка с капюшоном с листа (JACK), лицо без волос (FACE) — для губ;
#  - Лёша: клетка рубашки (светлые клетки попадали в «кожу»), маска под подбородком (MASK, MASKD, MASKS — лямки за ухо).
# Запуск — в папке с листами Gemini yulia.png, lesha.png (в git их нет): python3 trace_yl.py yulia lesha
#  → g_yulia.json, g_lesha.json, prev_*.png; вшить в d10src/d10_b.js (GMS) и собрать: python3 d10src/asm.py
# Кластеры цвета (k-means, 12 штук, зерно 7) считаются сами, если нет <имя>_km.npy.
import sys,json,numpy as np,cv2
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from v2 import chaikin
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
H={
 'yulia':dict(cl=dict(bg=[0],skin=[5],skinD=[7],hair=[6,11,9],shirt=[2,10],jack=[1,4],ink=[3,8]),
   nose=(243,470),iris=(350,387),cy=660,ear=None,brow=(295,420,315,365),hairlong=True,shl=1,jkx=.66),
 'lesha':dict(cl=dict(bg=[0],skin=[3],skinD=[7],shirt=[5,6,2,1,10,4],mask=[11,9],ink=[8]),
   nose=(241,460),iris=(343,387),cy=670,ear=(550,660,335,505),brow=(290,415,305,360),browc=[10,4,1,2],plaid=(380,600),shx=.56),
}
def km(n):
  if os.path.exists(n+'_km.npy'):return
  im=cv2.imread(n+'.png');lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
  cv2.setRNGSeed(7);_,L,_=cv2.kmeans(lab,12,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,.5),3,cv2.KMEANS_PP_CENTERS)
  np.save(n+'_km.npy',L.reshape(im.shape[:2]))
def run(n):
  km(n)
  h=H[n];im=cv2.imread(n+'.png')[:,:,::-1].astype(np.int32);L=np.load(n+'_km.npy');Hh,Ww=L.shape
  m={c:np.isin(L,ids) for c,ids in h['cl'].items()}
  if h.get('plaid'):
    # клетка рубашки: светлые клетки попали в «кожу» — берём всё, что внутри области клетки
    yy0,xx0=np.mgrid[0:L.shape[0],0:L.shape[1]];pl=(m['shirt']&(yy0>h['plaid'][1])&(xx0>h['plaid'][0])).astype(np.uint8);pl=cv2.morphologyEx(pl,cv2.MORPH_CLOSE,K(31))
    cs,_=cv2.findContours(pl,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);big=max(cs,key=cv2.contourArea)
    fill=np.zeros_like(pl);cv2.drawContours(fill,[big],-1,1,-1);fill=fill>0
    m['shirt']=fill&~m['bg']&~m.get('mask',np.zeros_like(fill));m['skin']&=~fill;m['skinD']&=~fill
  order=['bg','skin','skinD','hair','shirt','jack','mask'];lab=np.zeros(L.shape,np.uint8)
  for i,c in enumerate(order,1):
    if c in m:lab[m[c]]=i
  ink=m['ink'];lab[ink]=0
  _nx,_ny=h['nose'];_k=.4996/(h['cy']-h['iris'][1]);XL0=-.38+(np.mgrid[0:L.shape[0],0:L.shape[1]][1]-_nx)*_k
  for _ in range(25):
    z=lab==0
    if not z.any():break
    d=cv2.dilate(lab,np.ones((3,3),np.uint8));lab[z]=d[z]
  C={c:lab==i for i,c in enumerate(order,1) if c in m}
  nx,ny=h['nose'];cy=h['cy'];k=.4996/(cy-h['iris'][1])
  X=lambda px:-.38+(px-nx)*k;Y=lambda py:.05+(cy-py)*k
  yy,xx=np.mgrid[0:Hh,0:Ww];XL=X(xx);YL=Y(yy)
  def P(mask,eps=1.6,minA=60,allc=False,smooth=True):
    cs,_=cv2.findContours(mask.astype(np.uint8)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cs=[c for c in cs if cv2.contourArea(c)>=minA]
    if not cs:return []
    if not allc:cs=[max(cs,key=cv2.contourArea)]
    out=[]
    for c in cs:
      a=cv2.approxPolyDP(c,eps if smooth else .7,True)[:,0,:].astype(float)
      if smooth and len(a)>4:a=chaikin(a,2)
      out.append([[round(float(X(x)),4),round(float(Y(y)),4)] for x,y in a])
    return out
  sm=lambda mm,r=5:cv2.GaussianBlur(mm.astype(np.float32),(r|1,r|1),0)>.5
  box=lambda x0,x1,y0,y1:(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)
  out={}
  hair0=C['hair'].copy() if 'hair' in C else None
  if h.get('hairlong'):
    fcm=(C['skin']|C['skinD']).astype(np.uint8);fcm=cv2.morphologyEx(fcm,cv2.MORPH_CLOSE,K(9));n_,cc,st,_=cv2.connectedComponentsWithStats(fcm);fcm=cc==(1+np.argmax(st[1:,4]))
    fr=np.full(Hh,-1);rows=np.nonzero(fcm.any(1))[0]
    for y in rows:fr[y]=np.nonzero(fcm[y])[0].min()
    y_top=int(h['brow'][2]);fr[:y_top]=-1
    fr[cy:]=fr[cy-6]
    cut=xx<fr[:,None]+2
    C['hair']=C['hair']&~cut
    C['hair']=sm(cv2.morphologyEx(C['hair'].astype(np.uint8),cv2.MORPH_OPEN,K(11))>0,9)
    n_,cc,st,_=cv2.connectedComponentsWithStats(C['hair'].astype(np.uint8));C['hair']=cc==(1+np.argmax(st[1:,4]))   # оторванные пряди перед шеей — прочь (и из силуэта)
  if 'shirt' in C and h.get('shx'):C['shirt']&=XL0<h['shx']
  body=C['skin']|C['skinD']
  if 'hair' in C:body|=C['hair']
  if 'shirt' in C:body|=C['shirt']
  sil=cv2.morphologyEx(body.astype(np.uint8),cv2.MORPH_OPEN,K(5));sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,K(9))
  sil=sm(sil,9);n_,cc,st,_=cv2.connectedComponentsWithStats(sil.astype(np.uint8));sil=cc==(1+np.argmax(st[1:,4]))
  cs_,_=cv2.findContours(sil.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);_f=np.zeros(sil.shape,np.uint8);cv2.drawContours(_f,[max(cs_,key=cv2.contourArea)],-1,1,-1);sil=_f>0   # без дыр (бровь, глаз)
  out['SIL']=P(sil,1.4)[0]
  fc=(C['skin']|C['skinD']);fc=cv2.morphologyEx(fc.astype(np.uint8),cv2.MORPH_CLOSE,K(9));fc=sm(fc,9)
  n_,cc,st,_=cv2.connectedComponentsWithStats(fc.astype(np.uint8));fc=cc==(1+np.argmax(st[1:,4]))
  out['FACE']=P(fc,1.4)[0]
  eb=box(*h['brow'][:2],*h['brow'][2:])
  if 'hair' in C and C['hair'].any():
    hr=C['hair']&sil&~eb
    hr=sm(cv2.morphologyEx(hr.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0)
    n_,cc,st,_=cv2.connectedComponentsWithStats(hr.astype(np.uint8));hr=cc==(1+np.argmax(st[1:,4]))
    out['HAIR']=P(hr,1.4)[0]
    inner=cv2.erode(hr.astype(np.uint8),K(9))>0
    hs=[s for s in P(ink&inner,.8,12,True,False) if len(s)>6]
    hs=sorted(hs,key=lambda s:-len(s))
    out['HSTR']=hs[:14]
    browm=(hair0|ink)&eb&~(cv2.dilate((~sil).astype(np.uint8),K(5))>0)
  else:
    out['HAIR']=[];out['HSTR']=[]
    browm=np.isin(L,h['browc'])&eb
  browm=sm(cv2.morphologyEx(browm.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['BROW']=(P(browm,1.0,20) or [[]])[0]
  out['EYEC']=[round(float(X(h['iris'][0])),4),round(float(Y(h['iris'][1])),4)]
  hull=None
  if h['ear']:
    x0,x1,y0,y1=h['ear'];er=ink&box(x0,x1,y0,y1)&~C.get('mask',np.zeros_like(er if False else ink))
    n_,cc,st,_=cv2.connectedComponentsWithStats(er.astype(np.uint8));big=1+np.argmax(st[1:,4]);ear1=cc==big
    ys,xs=np.nonzero(ear1);hull=cv2.convexHull(np.stack([xs,ys],1).astype(np.int32))
    out['EAR']=[[round(float(X(x)),4),round(float(Y(y)),4)] for x,y in chaikin(cv2.approxPolyDP(hull,1.5,True)[:,0,:].astype(float),2)]
    out['EARL']=[s for s in P(ear1,.7,8,True,False)]
  else:out['EAR']=[];out['EARL']=[]
  outl=cv2.dilate((~sil).astype(np.uint8),K(7))>0
  inkF=ink&~outl
  if 'mask' in C:inkF&=~(cv2.dilate(C['mask'].astype(np.uint8),K(5))>0)
  nb=(YL>.3)&(YL<.45)&(XL>-.4)&(XL<-.2);mb=(YL>.19)&(YL<.31)&(XL>-.4)&(XL<-.18)
  out['NOSE']=[s for s in P(inkF&nb,.7,6,True,False) if len(s)>4]
  mo=[s for s in P(inkF&mb,.7,6,True,False) if len(s)>4]
  out['MOUTH']=sorted(mo,key=lambda s:-len(s))[:1]
  ehm=np.zeros(L.shape,np.uint8)
  if hull is not None:cv2.fillPoly(ehm,[hull],1)
  shd=C['skinD']&sil&~(ehm>0)
  if 'hair' in C:shd&=~C['hair']
  shd=cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0
  shd=sm(cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['SHD']=P(shd,1.2,40,True)
  nl=inkF&(YL<.12)&(YL>-.35)
  if 'hair' in C:nl&=~(cv2.dilate(C['hair'].astype(np.uint8),K(7))>0)
  if 'shirt' in C:nl&=~(cv2.dilate(C['shirt'].astype(np.uint8),K(7))>0)
  out['NECKL']=[s for s in P(nl,.7,10,True,False) if len(s)>12][:2]
  # ворот (капюшон кофты у Юли, клетка у Лёши)
  sh=C['shirt']&sil&(YL<.12)&(XL<h.get('shx',9));sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0;sh=sm(sh,9)
  out['SHIRT']=P(sh,2.2,60,True)
  cols=[gx for gx in range(Ww) if sh[:,gx].any()]
  ct=[(X(gx),Y(np.nonzero(sh[:,gx])[0].min())) for gx in cols]
  A_=np.polyfit([p[0] for p in ct],[p[1] for p in ct],1);out['CTOP']=[round(float(A_[0]),4),round(float(A_[1]),4)]
  top=(C['jack'] if 'jack' in C else C['shirt']);top=cv2.morphologyEx(top.astype(np.uint8),cv2.MORPH_OPEN,K(9));n_,cc,st,_=cv2.connectedComponentsWithStats(top);top=(cc==(1+np.argmax(st[1:,4])))&(YL<.12)
  JT=[]
  for px in range(Ww-5,0,-4):
    col=np.nonzero(top[:,px])[0]
    if len(col):
      xl=float(X(px));yl=float(Y(col.min()))
      if -.08<=xl<=.7:JT.append([round(xl,4),round(yl,4)])
  out['JTOP']=JT
  shz=cv2.dilate(C['shirt'].astype(np.uint8),K(7))>0
  out['SHL']=sorted([q for q in P(ink&shz&(YL>-.5)&(YL<.12)&~outl,.8,10,True,False) if len(q)>10],key=lambda q:-len(q))[:h.get('shl',6)]
  if 'jack' in C:
    jk=C['jack']&(YL<.2)&(XL<h.get('jkx',9));jk=cv2.morphologyEx(jk.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;jk=cv2.morphologyEx(jk.astype(np.uint8),cv2.MORPH_OPEN,K(9))>0;jk=sm(jk,9)
    out['JACK']=P(jk,2.0,400,True)
    jl=ink&(cv2.erode(jk.astype(np.uint8),K(7))>0)
    out['JACKL']=sorted([q for q in P(jl,.9,10,True,False) if len(q)>14],key=lambda q:-len(q))[:4]
  out['TIE']=[];out['STUB']=[]
  if 'mask' in C:
    mk=C['mask'].astype(np.uint8);body_=cv2.morphologyEx(mk,cv2.MORPH_OPEN,K(15))
    n_,cc,st,_=cv2.connectedComponentsWithStats(body_);body_=cc==(1+np.argmax(st[1:,4]))
    body_=sm(cv2.morphologyEx(body_.astype(np.uint8),cv2.MORPH_CLOSE,K(7))>0,7)
    out['MASK']=P(body_,1.6,200)
    shade=np.isin(L,[9])&body_;shade=sm(cv2.morphologyEx(shade.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0,5)
    out['MASKD']=P(shade,1.4,120,True)
    strap=(mk>0)&~(cv2.dilate(body_.astype(np.uint8),K(7))>0)
    n_,cc,st,cen=cv2.connectedComponentsWithStats(strap.astype(np.uint8));keep=np.zeros_like(strap)
    for j in range(1,n_):
      if st[j,4]>=30 and cen[j][1]<h['cy']-20 and h['ear'][0]-60<cen[j][0]<h['ear'][1]+40 and cen[j][1]>h['ear'][2]-40:keep|=cc==j
    out['MASKS']=[s for s in P(keep,1.0,30,True) if len(s)>5]
    fold=ink&(cv2.erode(body_.astype(np.uint8),K(7))>0)
    out['MASKF']=sorted([s for s in P(fold,.8,10,True,False) if len(s)>8],key=lambda s:-len(s))[:5]
  json.dump(out,open('g_'+n+'.json','w'))
  print(n,{kk:(len(v) if not (v and isinstance(v[0],list) and v[0] and isinstance(v[0][0],list)) else [len(s) for s in v]) for kk,v in out.items()})
  S=500;O=(240,900);cvi=np.full((1000,1000,3),40,np.uint8)
  T=lambda pts:np.array([[O[0]+(x+.5)*S,O[1]-(y+.3)*S] for x,y in pts],np.int32)
  cv2.fillPoly(cvi,[T(out['SIL'])],(150,170,200))
  for s in out['SHD']:cv2.fillPoly(cvi,[T(s)],(115,130,160))
  for s in out['SHIRT']:cv2.fillPoly(cvi,[T(s)],(200,200,200))
  if out['HAIR']:cv2.fillPoly(cvi,[T(out['HAIR'])],(60,70,90))
  for s in out.get('MASK',[]):cv2.fillPoly(cvi,[T(s)],(236,225,185))
  for s in out.get('MASKS',[]):cv2.fillPoly(cvi,[T(s)],(236,225,185))
  if out['BROW']:cv2.fillPoly(cvi,[T(out['BROW'])],(30,30,30))
  if out['EAR']:cv2.polylines(cvi,[T(out['EAR'])],True,(0,0,255),1)
  for kk in ['NOSE','MOUTH','EARL','HSTR','NECKL','MASKF']:
    for s in out.get(kk,[]):cv2.polylines(cvi,[T(s)],False,(0,0,0),1)
  if out.get('JTOP'):cv2.polylines(cvi,[T(out['JTOP'])],False,(255,0,255),2)
  e=out['EYEC'];cv2.circle(cvi,tuple(int(v) for v in T([e])[0]),4,(255,0,0),-1)
  cv2.imwrite('prev_'+n+'.png',cvi)
for n in sys.argv[1:]:run(n)
