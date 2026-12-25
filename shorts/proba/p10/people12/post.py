import json,numpy as np
g=json.load(open('gmax2.json'));S=g['SIL']
idx=[i for i,(x,y) in enumerate(S) if .30<y<.80 and x<-.2]
print('front idx',idx[0],idx[-1],len(idx),'contig',idx==list(range(idx[0],idx[-1]+1)))
dec=S[idx[0]][1]>S[idx[-1]][1]
# профиль Козловского: ровный лоб, надбровье без бугра, прямой нос с чётким кончиком, крылья носа
K=[(.80,-.338),(.76,-.341),(.72,-.344),(.68,-.346),(.645,-.348),(.615,-.347),(.59,-.341),(.565,-.331),(.545,-.327),(.52,-.331),(.495,-.343),(.47,-.357),(.445,-.372),(.42,-.387),(.40,-.397),(.385,-.398),(.372,-.391),(.362,-.376),(.354,-.355),(.347,-.337),(.338,-.326),(.31,-.327)]
pts=[[x,y] for y,x in K]
if not dec:pts=pts[::-1]
# плавная сплайн-интерполяция
P=np.array(pts);t=np.linspace(0,1,len(P));tt=np.linspace(0,1,len(P)*4)
P2=np.stack([np.interp(tt,t,P[:,0]),np.interp(tt,t,P[:,1])],1)
for _ in range(2):
  P2=np.concatenate([P2[:1],.25*P2[:-2]+.5*P2[1:-1]+.25*P2[2:],P2[-1:]])
S2=S[:idx[0]]+[[round(a,4),round(b,4)] for a,b in P2]+S[idx[-1]+1:]
g['SIL']=S2
json.dump(g,open('gmax3.json','w'))
print('SIL',len(S),'->',len(S2))
