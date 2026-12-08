# Обводчик портретов Gemini без чёрного контура (08.12, промты v4: строгий профиль на тёмно-синем, плоский цвет, как наши головы).
# В trace_yl.py черты брались по чёрной обводке; тут обводки нет — черты нарисованы оттенками:
#   пряди — тёмные полосы в волосах (HSD), складки парки (JACKD) и кофты (SHL) — тёмные пятна,
#   тени кожи (SHD) — вместе с раковиной уха, губы (LIPS) — своим цветом, нос и рот — тёмной кожей (NOSE, MOUTH),
#   линии уха и век (LN) — самой тёмной кожей. Глаз рисует код (headG), по центру радужки (EYEC).
# Запуск — в папке с портретами <имя>.png 1280×1280 (2048 с Gemini, уменьшенные ×0,625): python3 trace_v4.py yulia lesha
#  → g_<имя>.json, prev_<имя>.png (рядом: портрет и обводка в тех же координатах); вшить в d10src/d10_b.js (GMS) и собрать asm.py.
# Кластеры цвета (k-means по Lab, 14 штук, зерно 7) считаются сами, если нет <имя>_km.npy; номера кластеров ниже — для этих картинок.
# Точки привязки: nose — самая передняя точка носа, iris — центр радужки, cy — низ подбородка
#   (в координатах головы нос на X=−0,38, глаз на Y=0,55, подбородок на Y=0,05 — как у шефа, Миши и Вадима).
import sys,json,numpy as np,cv2,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from v2 import chaikin
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
H={
 'yulia':dict(cl=dict(bg=[0,8,12],skin=[2],skinD=[5],lip=[11],line=[13],hair=[3,10],hairD=[9],shirt=[6],shirtD=[7],jack=[1],jackD=[4]),
   nose=(338,536),iris=(449,462),cy=736,brow=(392,505,388,428),browc=['hairD','hair'],earbox=(650,760,410,590),jkx=1.2,jky=.2,eyecl=['hairD','hair','shirt','shirtD','line','jack','jackD']),
 'lesha':dict(cl=dict(bg=[0,9],skin=[1],skinD=[5],line=[8],eye=[12],shirt=[2,3,4,11],mask=[7,6,13,10]),maskD=[6,13],shirtY=.12,
   nose=(301,650),iris=(424,561),cy=894,brow=(372,495,462,500),browc=[],browL=212,earbox=(720,850,495,730),shx=.5,eyecl=['eye','line','mask','shirt','bg']),
}
def km(n,k=14):
  if os.path.exists(n+'_km.npy'):return
  im=cv2.imread(n+'.png');lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
  cv2.setRNGSeed(7);_,L,_=cv2.kmeans(lab,k,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,40,.3),3,cv2.KMEANS_PP_CENTERS)
  np.save(n+'_km.npy',L.reshape(im.shape[:2]))
def run(n):
  km(n);h=H[n];im=cv2.imread(n+'.png');L=np.load(n+'_km.npy');Hh,Ww=L.shape
  k0=.4996/(h['cy']-h['iris'][1])
  cls=list(h['cl']);lab=np.zeros(L.shape,np.uint8)
  for i,c in enumerate(cls,1):lab[np.isin(L,h['cl'][c])]=i
  if h.get('shirtY'):   # цвет клетки на лице (линия улыбки у Лёши) — это черта, а не рубашка
    _Y=.05+(h['cy']-np.mgrid[0:L.shape[0],0:L.shape[1]][0])*k0;lab[(lab==cls.index('shirt')+1)&(_Y>h['shirtY'])]=cls.index('line')+1
  # тонкие «полутона» на краях (сглаживание границ) — к соседу: линия, касающаяся фона, — это край, а не черта
  ln_i=cls.index('line')+1;bgi=cls.index('bg')+1
  edge=(lab==ln_i)&(cv2.dilate((lab==bgi).astype(np.uint8),K(3))>0);lab[edge]=0
  for _ in range(6):
    z=lab==0
    if not z.any():break
    d=cv2.dilate(lab,np.ones((3,3),np.uint8));lab[z]=d[z]
  C={c:lab==i for i,c in enumerate(cls,1)}
  nx,ny=h['nose'];cy=h['cy'];k=.4996/(cy-h['iris'][1])
  X=lambda px:-.38+(px-nx)*k;Y=lambda py:.05+(cy-py)*k
  yy,xx=np.mgrid[0:Hh,0:Ww];XL=X(xx);YL=Y(yy)
  def P(mask,eps=1.6,minA=60,allc=False,smooth=True,ch=2):
    cs,_=cv2.findContours(mask.astype(np.uint8)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cs=[c for c in cs if cv2.contourArea(c)>=minA]
    if not cs:return []
    if not allc:cs=[max(cs,key=cv2.contourArea)]
    out=[]
    for c in cs:
      a=cv2.approxPolyDP(c,eps if smooth else .7,True)[:,0,:].astype(float)
      if smooth and len(a)>4:a=chaikin(a,ch)
      out.append([[round(float(X(x)),4),round(float(Y(y)),4)] for x,y in a])
    return out
  sm=lambda mm,r=5:cv2.GaussianBlur(mm.astype(np.float32),(r|1,r|1),0)>.5
  big1=lambda mm:(lambda r:(r[1]==(1+np.argmax(r[2][1:,4]))) if r[0]>1 else mm)(cv2.connectedComponentsWithStats(mm.astype(np.uint8)))
  box=lambda x0,x1,y0,y1:(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)
  Z=np.zeros(L.shape,bool);g=lambda c:C.get(c,Z)
  out={}
  ix0,iy0=h['iris'];eyeb0=box(ix0-int(.035/k0),ix0+int(.08/k0),iy0-int(.032/k0),iy0+int(.03/k0))
  if 'mask' in C:C['mask']=C['mask']&~eyeb0
  skinA=g('skin')|g('skinD')|g('line')|g('lip')|g('eye')|(g('mask') if 'mask' in C else Z)
  # силуэт головы: кожа, волосы, кофта/рубашка у шеи (парка — отдельно, позади)
  shirt=g('shirt')|g('shirtD')
  if h.get('shx'):shirt&=XL<h['shx']
  if h.get('shy'):shirt&=YL>h['shy']   # ниже — тело рисует код
  body=skinA|g('hair')|g('hairD')|shirt
  sil=cv2.morphologyEx(body.astype(np.uint8),cv2.MORPH_OPEN,K(5));sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,K(9));sil=big1(sm(sil,9))
  cs_,_=cv2.findContours(sil.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);_f=np.zeros(sil.shape,np.uint8);cv2.drawContours(_f,[max(cs_,key=cv2.contourArea)],-1,1,-1);sil=_f>0
  out['SIL']=P(sil,1.4)[0]
  fc=big1(sm(cv2.morphologyEx(skinA.astype(np.uint8),cv2.MORPH_CLOSE,K(9)),9))
  out['FACE']=P(fc,1.4)[0]
  # волосы и пряди
  hr=(g('hair')|g('hairD'))&sil
  eb=box(*h['brow'][:2],*h['brow'][2:])
  if hr.any():
    hr=big1(sm(cv2.morphologyEx(hr.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0))
    out['HAIR']=P(hr,1.2)[0]
    hs=g('hairD')&(cv2.erode(hr.astype(np.uint8),K(3))>0)
    hs=sm(cv2.morphologyEx(hs.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3)
    out['HSD']=P(hs,.9,25,True,True,1)
  else:out['HAIR']=[];out['HSD']=[]
  out['HSTR']=[]
  # бровь
  bm=np.zeros(L.shape,bool)
  for c in h['browc']:bm|=g(c)
  if h.get('browL'):bm|=(cv2.cvtColor(im,cv2.COLOR_BGR2LAB)[...,0]<h['browL'])&(g('skin')|g('skinD'))
  bm&=eb&~hr if hr.any() else eb
  bm=sm(cv2.morphologyEx(bm.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['BROW']=(P(bm,1.0,20) or [[]])[0]
  out['EYEC']=[round(float(X(h['iris'][0])),4),round(float(Y(h['iris'][1])),4)]
  # уха нет отдельной формой: края у Gemini нет — ухо читается тенями (SHD) и линиями (LN), как на портрете
  out['EAR']=[];out['EARL']=[]
  ebx=box(*h['earbox'])
  # глаз — свой у кода: всё рисованное в зоне глаза из черт выкидываем
  ix,iy=h['iris'];eyeb=box(ix-int(.035/k),ix+int(.08/k),iy-int(.032/k),iy+int(.03/k))
  eyez=np.zeros(L.shape,bool)
  for c in h['eyecl']:eyez|=g(c)
  eyez=cv2.dilate((eyez&eyeb).astype(np.uint8),K(5))>0
  inside=cv2.erode(sil.astype(np.uint8),K(7))>0
  # нос, рот, губы
  dkF=g('line')&inside&~eyez
  nb=(YL>.3)&(YL<.46)&(XL>-.4)&(XL<-.18);mb=(YL>.2)&(YL<.3)&(XL>-.4)&(XL<-.15)
  out['NOSE']=[s for s in P(sm(cv2.morphologyEx((dkF&nb).astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3),.7,12,True,False) if len(s)>4]
  ml=g('line')&mb&inside
  mo=[s for s in P(sm(ml,3),.7,8,True,False) if len(s)>4]
  out['MOUTH']=sorted(mo,key=lambda s:-len(s))[:1]
  if 'lip' in C:
    lp=g('lip')&(cv2.dilate(mb.astype(np.uint8),K(25))>0)
    lp=sm(cv2.morphologyEx(lp.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
    out['LIPS']=P(lp,1.0,30,True)
  # тени кожи (вместе с раковиной уха, впадиной у глаза), линии
  shd=g('skinD')&sil&~eyez
  if hr.any():shd&=~hr
  shd=cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0
  shd=sm(cv2.morphologyEx(shd.astype(np.uint8),cv2.MORPH_CLOSE,K(5))>0,5)
  out['SHD']=P(shd,1.1,40,True)
  lnm=g('line')&inside&~eyez&~nb&~mb
  if hr.any():lnm&=~hr
  lnm=sm(cv2.morphologyEx(lnm.astype(np.uint8),cv2.MORPH_CLOSE,K(3))>0,3)
  out['LN']=[s for s in P(lnm,.8,14,True,True,1) if len(s)>4]
  out['NECKL']=[]
  # ворот: кофта у Юли, клетка у Лёши
  sh=shirt&sil&(YL<.12)&(YL>h.get('shy',-9));   # ниже shy — тело рисует код (клетка та же, шва нет)
  sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,K(5))>0;sh=sm(sh,9)
  out['SHIRT']=P(sh,2.0,60,True)
  cols=[gx for gx in range(Ww) if sh[:,gx].any()]
  ct=[(X(gx),Y(np.nonzero(sh[:,gx])[0].min())) for gx in cols]
  A_=np.polyfit([p[0] for p in ct],[p[1] for p in ct],1);out['CTOP']=[round(float(A_[0]),4),round(float(A_[1]),4)]
  top=(g('jack')|g('jackD')) if 'jack' in C else shirt
  top=big1(cv2.morphologyEx(top.astype(np.uint8),cv2.MORPH_OPEN,K(9)))&(YL<.12)
  JT=[]
  for px in range(Ww-5,0,-4):
    col=np.nonzero(top[:,px])[0]
    if len(col):
      xl=float(X(px));yl=float(Y(col.min()))
      if -.08<=xl<=.75:JT.append([round(xl,4),round(yl,4)])
  out['JTOP']=JT
  if 'shirtD' in C:
    sd=g('shirtD')&(cv2.erode(sh.astype(np.uint8),K(3))>0);sd=sm(cv2.morphologyEx(sd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3)
    out['SHL']=P(sd,1.0,30,True)
  else:out['SHL']=[]
  if 'jack' in C:
    jk=(g('jack')|g('jackD'))&(YL<h.get('jky',.2))&(XL<h.get('jkx',9));jk=cv2.morphologyEx(jk.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0;jk=cv2.morphologyEx(jk.astype(np.uint8),cv2.MORPH_OPEN,K(9))>0;jk=sm(jk,9)
    out['JACK']=P(jk,1.6,400,True)
    jd=g('jackD')&(cv2.erode(jk.astype(np.uint8),K(3))>0);jd=sm(cv2.morphologyEx(jd.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3)
    out['JACKD']=P(jd,1.0,40,True)
    out['JACKL']=[]
  out['TIE']=[];out['STUB']=[]
  if 'mask' in C:
    mk=cv2.morphologyEx(g('mask').astype(np.uint8),cv2.MORPH_CLOSE,K(5));body_=big1(cv2.morphologyEx(mk,cv2.MORPH_OPEN,K(9)))
    body_=sm(cv2.morphologyEx(body_.astype(np.uint8),cv2.MORPH_CLOSE,K(9))>0,7)
    out['MASK']=P(body_,1.4,200)
    shade=np.isin(L,h['maskD'])&body_;shade=sm(cv2.morphologyEx(shade.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3)
    out['MASKD']=P(shade,1.0,60,True)
    strap=(mk>0)&~(cv2.dilate(body_.astype(np.uint8),K(5))>0)&(YL>.15)
    n_,cc,st,cen=cv2.connectedComponentsWithStats(strap.astype(np.uint8));keep=np.zeros_like(strap)
    for j in range(1,n_):
      if st[j,4]>=30:keep|=cc==j
    out['MASKS']=[s for s in P(keep,1.0,30,True) if len(s)>5]
    hl=np.isin(L,[10])&(cv2.erode(body_.astype(np.uint8),K(3))>0);hl=sm(cv2.morphologyEx(hl.astype(np.uint8),cv2.MORPH_OPEN,K(3))>0,3)
    out['MASKH']=P(hl,1.0,40,True)
    out['MASKF']=[]
  json.dump(out,open('g_'+n+'.json','w'))
  print(n,'k=%.5f'%k,{kk:(len(v) if not (v and isinstance(v[0],list) and v[0] and isinstance(v[0][0],list)) else [len(s) for s in v]) for kk,v in out.items()})
  # проверка: справа — обводка поверх тех же координат, что и портрет слева
  T=lambda pts:np.array([[nx+(x+.38)/k,cy-(y-.05)/k] for x,y in pts],np.int32)
  pv=np.zeros_like(im);pv[:]=(47,36,29)
  avg=lambda m_:tuple(int(v) for v in im[m_].mean(0)) if m_.any() else (128,128,128)
  def F(key,c):
    for s in (out.get(key) or []):
      if s and isinstance(s[0],list):cv2.fillPoly(pv,[T(s)],c,cv2.LINE_AA)
  if out.get('JACK'):F('JACK',avg(g('jack')));F('JACKD',avg(g('jackD')))
  cv2.fillPoly(pv,[T(out['SIL'])],avg(g('skin')),cv2.LINE_AA)
  F('SHD',avg(g('skinD')))
  for s in out['LN']:cv2.fillPoly(pv,[T(s)],avg(g('line')),cv2.LINE_AA)
  F('SHIRT',avg(g('shirt')));F('SHL',avg(g('shirtD')))
  if 'mask' in C:F('MASK',avg(np.isin(L,[7])));F('MASKD',avg(np.isin(L,h['maskD'])));F('MASKH',avg(np.isin(L,[10])));F('MASKS',avg(np.isin(L,[10])))
  if out['HAIR']:cv2.fillPoly(pv,[T(out['HAIR'])],avg(g('hair')),cv2.LINE_AA);F('HSD',avg(g('hairD')))
  if out['BROW']:cv2.fillPoly(pv,[T(out['BROW'])],(40,48,60),cv2.LINE_AA)
  F('LIPS',avg(g('lip')));F('NOSE',avg(g('line') if g('line').any() else g('skinD')));F('MOUTH',(60,70,120))
  e=out['EYEC'];cv2.circle(pv,tuple(int(v) for v in T([e])[0]),int(.014/k),(30,30,40),-1,cv2.LINE_AA)
  cv2.imwrite('prev_'+n+'.png',np.hstack([cv2.resize(im,(800,800),interpolation=cv2.INTER_AREA),cv2.resize(pv,(800,800),interpolation=cv2.INTER_AREA)]))
for n in sys.argv[1:]:run(n)
