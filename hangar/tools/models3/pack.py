# npz -> один .bin: Int16 место, Int8 нормаль, Uint16 развёртка, индексы; группы по узлу и материалу
import sys, json, numpy as np
name=sys.argv[1]; O=f'out/{name}/'; ids=json.load(open(O+'ids.json')); PA,MA=ids['parts'],ids['mats']; blob=b''; meta=dict(groups=[],inst=ids.get('inst',{}))
def put(a):
    global blob; blob+=b'\0'*((4-len(blob)%4)%4); o=len(blob); blob+=a.tobytes(); return o
for fn,at in(('ext.npz',1),('inn.npz',0)):
    try: z=np.load(O+fn)
    except FileNotFoundError: continue
    co,nr,uv,pid,mid=z['co'],z['nr'],z['uv'],z['pid'],z['mid']; q=float(np.abs(co).max())/32767; p=np.rint(co[:,[0,2,1]]/q).astype(np.int16); n=np.rint(nr[:,[0,2,1]]*127).astype(np.int8); u=np.rint(np.clip(uv,0,1)*65535).astype(np.uint16)
    rec=np.zeros(len(p),dtype=[('p','<i2',3),('n','i1',3),('u','<u2',2),('g','<i2')]); rec['p']=p; rec['n']=n; rec['u']=u; rec['g']=np.repeat(pid,3)
    un,inv=np.unique(rec,return_inverse=True); f=inv.reshape(-1,3)[:,[0,2,1]].astype(np.uint32); key=pid*1000+mid; o=np.argsort(key,kind='stable'); f=f[o]; key=key[o]; P4=np.zeros((len(un),4),np.int16); P4[:,:3]=un['p']; N4=np.zeros((len(un),4),np.int8); N4[:,:3]=un['n']
    # порядок вершин по первому обращению: лучше жмётся
    fl=f.ravel(); _,fi=np.unique(fl,return_index=True); order=np.empty(len(un),np.int64); order[np.argsort(fi)]=0; rank=np.empty(len(un),np.uint32); rank[np.argsort(np.argsort(fi))]=0; s=np.argsort(fi); rank=np.empty(len(un),np.uint32); rank[s]=np.arange(len(un)); P4=P4[s]; N4=N4[s]; U=un['u'][s]; f=rank[f]
    m=dict(q=q,n=len(un),pos=put(P4),nor=put(N4),uv=put(U) if at else None,atlas=at); I=f.ravel(); m['idx']=put(I.astype(np.uint32)); m['ni']=len(I); m['sub']=[]
    for k in np.unique(key): w=np.flatnonzero(key==k); m['sub'].append([PA[k//1000],MA[k%1000],int(w[0]*3),int(len(w)*3)])
    meta['groups'].append(m)
open(O+name+'.bin','wb').write(blob); json.dump(meta,open(O+name+'.json','w'),separators=(',',':')); print(name,'вершин',[g['n'] for g in meta['groups']],'байт',len(blob),'частей',[len(g['sub']) for g in meta['groups']])
