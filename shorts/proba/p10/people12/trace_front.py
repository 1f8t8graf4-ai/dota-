# Обводчик портрета анфас (08.12, шеф для «Вы уволены» / «Шеф хочет твою подпись»): плоские пятна цвета → контуры, без чёрной обводки.
# Портрет Gemini — в приватном my-skills (assets/duhless/gemini-v4/shef-front.jpg), в git dota- его нет; в репо — только контуры.
# Запуск: python3 trace_front.py <портрет.jpg> <выход.js> [имя=SHEF_F]
#  — уменьшает до 900×1200, k-means по Lab (18 цветов, зерно 7), фон — то, что цвета фона и касается краёв; остальное — фигура.
#  Слои: от больших пятен к мелким, большие чуть расширены (без щелей на стыках). Координаты — целые в 900×1200.
#  Точки для движения (глаза, брови, рот) — в EX ниже, в тех же координатах; код (d16/std.js) двигает их кусками картинки.
import sys,json,numpy as np,cv2
src,out=sys.argv[1],sys.argv[2];NAME=sys.argv[3] if len(sys.argv)>3 else 'SHEF_F'
im=cv2.resize(cv2.imread(src),(900,1200),interpolation=cv2.INTER_AREA)
lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
cv2.setRNGSeed(7);_,L,C=cv2.kmeans(lab,18,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,40,.3),3,cv2.KMEANS_PP_CENTERS)
L=L.reshape(1200,900).astype(np.uint8);L=cv2.medianBlur(L,3)
rgb=cv2.cvtColor(C.astype(np.uint8).reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(-1,3)
bgc=int(np.bincount(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]])).argmax())
n,cc=cv2.connectedComponents((L==bgc).astype(np.uint8),connectivity=4)
edge=set(np.unique(np.concatenate([cc[0],cc[:,0],cc[:,-1]])).tolist())-{0}
bg=np.isin(cc,list(edge));fig=~bg
def chaikin(a,k=1):
  for _ in range(k):a=np.concatenate([np.stack([.75*a+.25*np.roll(a,-1,0),.25*a+.75*np.roll(a,-1,0)],1).reshape(-1,2)])
  return a
def paths(mask,eps=1.1,minA=6):
  cs,_=cv2.findContours(mask.astype(np.uint8)*255,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
  P=[]
  for c in cs:
    if abs(cv2.contourArea(c))<minA:continue
    a=cv2.approxPolyDP(c,eps,True)[:,0,:].astype(float)
    if len(a)>4:a=chaikin(a,1)
    P.append([int(round(v)) for xy in a for v in xy])
  return P
layers=[['#%02x%02x%02x'%tuple(rgb[bgc]),paths(cv2.morphologyEx(fig.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0,1.0,40)]]
order=sorted([i for i in range(18) if i!=bgc],key=lambda i:-int(((L==i)&fig).sum()))
for i in order:
  m=(L==i)&fig;a=int(m.sum())
  if a<20:continue
  if a>20000:m=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;m&=fig
  layers.append(['#%02x%02x%02x'%tuple(rgb[i]),paths(m)])
EX={'eyes':[[355,454,46,15],[537,454,42,15]],'iris':[[361,454,21],[539,454,21]],'white':'#eceef1','lid':'#e6b593','lash':'#4e2a20',
    'brows':[[351,412,82,30],[544,416,80,28]],'mouth':[450,656,84],'chinY':800,'face':[465,520,250,330]}
js='window.%s=%s;'%(NAME,json.dumps({'w':900,'h':1200,'L':layers,'X':EX},separators=(',',':')))
open(out,'w').write('"use strict";\n/* портрет анфас — контуры с портрета Gemini (people12/trace_front.py) */\n'+js+'\n')
print(len(layers),sum(len(p) for _,ps in layers for p in ps)//2,'точек',len(js)//1024,'КБ')
