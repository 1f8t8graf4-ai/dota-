# Обводчик героя с листа Gemini → полигоны в координатах головы (как gmax3 у Макса).
# Чёрные обводки и морщины не берём: обводка уходит в соседний цвет, линии — только нос, рот, ухо, пряди.
import sys,json,numpy as np,cv2
sys.path.insert(0,'../gem2')
from v2 import chaikin
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
H={
 'shef':dict(cl=dict(bg=[0],skin=[3,9],skinD=[7],hair=[2,5],shirt=[6],jack=[1],tie=[8],ink=[10,4,11]),
   nose=(239,465),iris=(342,385),cy=665,ear=(545,640,320,520),brow=(270,410,320,365),tie=True,cutj=True),
 'vadim':dict(cl=dict(bg=[1],skin=[3,9],skinD=[10,5],hair=[0,6],jack=[2],tee=[4],ink=[7,11,8]),
   nose=(241,465),iris=(342,382),cy=650,ear=(550,640,330,530),brow=(270,410,325,360),maxcollar=True),
 'misha':dict(cl=dict(bg=[0],skin=[1,11],skinD=[4,5],shirt=[3,6,10,8],ink=[7,2,9]),
   nose=(346,390),iris=(435,312),cy=556,ear=(615,720,280,445),brow=(390,500,255,290),stub=True,shirtline=(.25,-.43)),
}
def run(n):
  h=H[n];im=cv2.imread(n+'.png')[:,:,::-1].astype(np.int32);L=np.load(n+'_km.npy');Hh,Ww=L.shape
  m={c:np.isin(L,ids) for c,ids in h['cl'].items()}
  # обводку — в соседний класс
  order=['bg','skin','skinD','hair','shirt','jack','tie','tee'];lab=np.zeros(L.shape,np.uint8)
  for i,c in enumerate(order,1):
    if c in m:lab[m[c]]=i
  ink=m['ink'];lab[ink]=0
  for _ in range(25):
    z=lab==0
    if not z.any():break
    d=cv2.dilate(lab,np.ones((3,3),np.uint8));lab[z]=d[z]
  C={c:lab==i for i,c in enumerate(order,1)}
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
  body=C['skin']|C['skinD']|C['hair']
  if 'shirt' in C:body|=C['shirt']
  if 'tie' in C:body|=C['tie']
  sil=cv2.morphologyEx(body.astype(np.uint8),cv2.MORPH_OPEN,K(5));sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,K(9))
  sil=sm(sil,9);n_,cc,st,_=cv2.connectedComponentsWithStats(sil.astype(np.uint8));sil=cc==(1+np.argmax(st[1:,4]))
  if h.get('maxcollar'):
    # у Вадима ворот и пиджак как у Макса: обрезаем шею по верху пиджака Макса и добавляем его воротник
    G=json.load(open('../gem2/gmax3.json'));JT=np.array(G['JTOP']);o=np.argsort(JT[:,0]);JT=JT[o]
    jt=np.interp(XL,JT[:,0],JT[:,1],left=JT[0,1],right=JT[-1,1])
    sil&=~((YL<jt)&(XL>JT[0,0]-.02))
    sh=np.zeros(L.shape,np.uint8)
    for s in G['SHIRT']:
      q=np.array([[nx+(x+.38)/k,cy-(y-.05)/k] for x,y in s],np.int32);cv2.fillPoly(sh,[q],1)
    sil|=sh>0
    out['SHIRT']=G['SHIRT'];out['CTOP']=G['CTOP'];out['JTOP']=G['JTOP']
  if h.get('cutj'):
    jk=cv2.morphologyEx(C['jack'].astype(np.uint8),cv2.MORPH_OPEN,K(9));n_,cc,st,_=cv2.connectedComponentsWithStats(jk);top=(cc==(1+np.argmax(st[1:,4])))&(YL<.12);pts=[]
    for px in range(Ww-5,0,-3):
      col=np.nonzero(top[:,px])[0]
      if len(col):pts.append((float(X(px)),float(Y(col.min()))))
    pts=[p for p in pts if -.03<=p[0]<=.7];ys=[p[1] for p in pts];cl=[]
    for i,p in enumerate(pts):
      nb=sorted(ys[max(0,i-3):i+4])
      if abs(p[1]-nb[len(nb)//2])<.03:cl.append(p)
    JT=np.array(sorted(cl));jt=np.interp(XL,JT[:,0],JT[:,1],left=JT[0,1],right=JT[-1,1])
    sil&=~((YL<jt)&(XL>JT[0,0]-.2))
  if h.get('shirtline'):
    a,b0=h['shirtline'];jt=a*XL+b0
    keep=C['skin']|C['skinD']|(C['shirt']&(YL>jt))
    sil&=keep|(cv2.dilate(keep.astype(np.uint8),K(5))>0)
  out['SIL']=P(sil,1.4)[0]
  # волосы и брови
  eb=box(*h['brow'][:2],*h['brow'][2:])
  if 'hair' in C and C['hair'].any():
    hr=C['hair']&sil&~eb
    hr=sm(cv2.morphologyEx(hr.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0)
    n_,cc,st,_=cv2.connectedComponentsWithStats(hr.astype(np.uint8));hr=cc==(1+np.argmax(st[1:,4]))
    out['HAIR']=P(hr,1.4)[0]
    inner=cv2.erode(hr.astype(np.uint8),K(9))>0
    hs=[s for s in P(ink&inner,.8,12,True,False) if len(s)>6]
    out['HSTR']=hs[:14]
    browm=(C['hair']|ink)&eb&~(cv2.dilate((~sil).astype(np.uint8),K(5))>0)
  else:
    out['HAIR']=[];out['HSTR']=[]
    br=np.isin(L,[5,4])&eb;browm=br
  browm=sm(cv2.morphologyEx(browm.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['BROW']=(P(browm,1.0,20) or [[]])[0]
  # глаз: центр радужки
  out['EYEC']=[round(float(X(h['iris'][0])),4),round(float(Y(h['iris'][1])),4)]
  # ухо: оболочка линий уха
  x0,x1,y0,y1=h['ear'];er=ink&box(x0,x1,y0,y1)
  n_,cc,st,_=cv2.connectedComponentsWithStats(er.astype(np.uint8));big=1+np.argmax(st[1:,4]);ear1=cc==big
  ys,xs=np.nonzero(ear1);hull=cv2.convexHull(np.stack([xs,ys],1).astype(np.int32))
  out['EAR']=[[round(float(X(x)),4),round(float(Y(y)),4)] for x,y in chaikin(cv2.approxPolyDP(hull,1.5,True)[:,0,:].astype(float),2)]
  out['EARL']=[s for s in P(ear1,.7,8,True,False)]
  # нос и рот — линии внутри лица (без обводки по краю силуэта)
  outl=cv2.dilate((~sil).astype(np.uint8),K(7))>0
  inkF=ink&~outl
  nb=(YL>.3)&(YL<.45)&(XL>-.4)&(XL<-.2);mb=(YL>.19)&(YL<.31)&(XL>-.4)&(XL<-.18)
  out['NOSE']=[s for s in P(inkF&nb,.7,6,True,False) if len(s)>4]
  mo=[s for s in P(inkF&mb,.7,6,True,False) if len(s)>4]
  out['MOUTH']=sorted(mo,key=lambda s:-len(s))[:1]
  # тени кожи (без уха)
  ehm=np.zeros(L.shape,np.uint8);cv2.fillPoly(ehm,[hull],1)
  shd=C['skinD']&sil&~(ehm>0)
  shd=cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0
  shd=sm(cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['SHD']=P(shd,1.2,40,True)
  out['NECKL']=[s for s in P(inkF&(YL<.12)&(YL>-.35),.7,10,True,False) if len(s)>12][:2]
  # ворот
  if not h.get('maxcollar'):
    if 'shirt' in C and C['shirt'].any():
      sh=(C['shirt']|(C['tie'] if 'tie' in m else False))&sil;sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0;sh=sm(sh,9)
      if h.get('shirtline'):a,b0=h['shirtline'];sh=(C['shirt']&(YL>a*XL+b0-.05));sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;sh=sm(sh,9)
      cv2.imwrite('dbg_sh_'+n+'.png',(np.stack([sil*255,sh*255,C['shirt']*255],2)).astype(np.uint8)[400:1024,200:1024]);out['SHIRT']=P(sh,2.2,60,True)
      cols=[gx for gx in range(Ww) if sh[:,gx].any()]
      ct=[(X(gx),Y(np.nonzero(sh[:,gx])[0].min())) for gx in cols]
      A_=np.polyfit([p[0] for p in ct],[p[1] for p in ct],1);out['CTOP']=[round(float(A_[0]),4),round(float(A_[1]),4)]
    else:out['SHIRT']=[];out['CTOP']=[.25,-.12]
    # верх пиджака (или ворота рубашки у Миши)
    top=(C['jack'] if 'jack' in m else C['shirt']);top=cv2.morphologyEx(top.astype(np.uint8),cv2.MORPH_OPEN,K(9));n_,cc,st,_=cv2.connectedComponentsWithStats(top);top=(cc==(1+np.argmax(st[1:,4])))&(YL<.12)
    JT=[]
    for px in range(Ww-5,0,-4):
      col=np.nonzero(top[:,px])[0]
      if len(col):
        xl=float(X(px));yl=float(Y(col.min()))
        if -.08<=xl<=.7:JT.append([round(xl,4),round(yl,4)])
    out['JTOP']=JT
    if h.get('shirtline'):a,b0=h['shirtline'];out['JTOP']=[[round(x,4),round(a*x+b0+.02,4)] for x in np.linspace(.66,-.05,30)]
  shz=cv2.dilate(C['shirt'].astype(np.uint8),K(7))>0 if 'shirt' in m else np.zeros(L.shape,bool)
  out['SHL']=[q for q in P(ink&shz&(YL>-.5)&(YL<.12)&~outl,.8,10,True,False) if len(q)>10][:6]
  if 'tie' in C and C['tie'].any():
    tm=cv2.morphologyEx((C['tie']&~(YL>.0)).astype(np.uint8),cv2.MORPH_OPEN,K(9));out['TIE']=P(sm(tm>0,15),2.0,40)
  else:out['TIE']=[]
  if h.get('stub'):
    Lf=(im[...,0]*299+im[...,1]*587+im[...,2]*114)/1000.;Lf=Lf.astype(np.float32)
    mu=cv2.blur(Lf,(7,7));sd=np.sqrt(np.maximum(cv2.blur(Lf*Lf,(7,7))-mu*mu,0))
    skA=(C['skin']|C['skinD'])&~(cv2.dilate(m['ink'].astype(np.uint8)&(~box(0,Ww,0,0)).astype(np.uint8),K(3))>0)
    stb=(sd>3)&(C['skin']|C['skinD'])&(YL<.33)&(YL>-.02)&(XL<.3)
    stb=cv2.morphologyEx(stb.astype(np.uint8),cv2.MORPH_CLOSE,K(25));stb=cv2.morphologyEx(stb,cv2.MORPH_OPEN,K(9))
    out['STUB']=P(sm(stb>0,15)&sil,2.0,400,False)
  else:out['STUB']=[]
  json.dump(out,open('g_'+n+'.json','w'))
  print(n,{kk:(len(v) if not (v and isinstance(v[0],list) and v[0] and isinstance(v[0][0],list)) else [len(s) for s in v]) for kk,v in out.items()})
  # предпросмотр полигонов
  S=500;O=(240,900);cv=np.full((1000,1000,3),40,np.uint8)[:,:,::-1].copy()
  T=lambda pts:np.array([[O[0]+(x+.5)*S,O[1]-(y+.3)*S] for x,y in pts],np.int32)
  cv2.fillPoly(cv,[T(out['SIL'])],(200,170,150))
  for s in out['SHD']:cv2.fillPoly(cv,[T(s)],(160,130,115))
  for s in out['SHIRT']:cv2.fillPoly(cv,[T(s)],(240,240,240))
  if out['HAIR']:cv2.fillPoly(cv,[T(out['HAIR'])],(90,90,90))
  if out['BROW']:cv2.fillPoly(cv,[T(out['BROW'])],(40,40,40))
  cv2.polylines(cv,[T(out['EAR'])],True,(0,0,255),1)
  for kk in ['NOSE','MOUTH','EARL','HSTR','NECKL']:
    for s in out[kk]:cv2.polylines(cv,[T(s)],False,(0,0,0),1)
  for s in out['STUB']:cv2.polylines(cv,[T(s)],True,(0,200,0),1)
  if out.get('JTOP'):cv2.polylines(cv,[T(out['JTOP'])],False,(255,0,255),2)
  e=out['EYEC'];cv2.circle(cv,tuple(T([e])[0]),4,(255,0,0),-1)
  cv2.imwrite('prev_'+n+'.png',cv)
for n in sys.argv[1:]:run(n)
