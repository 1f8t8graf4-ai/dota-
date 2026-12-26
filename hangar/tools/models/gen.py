import sys,os,json,time,math; sys.path.insert(0,'.'); from mesh import *; from paint import paint; import paint as PT, types_all, cv2, numpy as np
from PIL import Image
OUT='o4'; os.makedirs(OUT+'/g',exist_ok=True); os.makedirs(OUT+'/t',exist_ok=True); os.makedirs(OUT+'/c',exist_ok=True)
import props1,props2
PROP={k for k in types_all.T if k not in dict.fromkeys(list(__import__('jets1').__dict__) ) }
JETS=set()
for n in('jets1','jets2','jets3','jets4'): pass
def key(t): return t.replace("'",'').replace(':','_').replace('=','').replace(';','_')
def parse(l):
    i,ty,pal,nat,ex=l.rstrip('\n').split('|'); a,_,b=pal.partition('/'); sp=dict(top=a.split(','),bot=b or None,nat=nat,type=ty,seed=sum(map(ord,i))%97+1)
    for e in ex.split():
        k,_,v=e.partition('=')
        if k=='n': c,_,f=v.partition('@'); sp['nz']=(float(f or .09),c)
        elif k=='sp': sp['spin']=v
        elif k=='num': q=v.split(':'); sp['num']=(q[0],q[1],q[2])
        elif k=='band': q=v.split(','); sp.setdefault('bands',[]).append((float(q[0]),float(q[1]),q[2]))
        elif k=='sil': sp['silver']=1
        elif k in('sc','px','fr'): sp[k]=float(v)
        elif k=='line': sp['line']=float(v)
        elif k=='hs': sp['hs']=tuple(float(q) for q in v.split(':'))
        elif k in('shark','mott','inv'): sp[k]=1
        else: sp[k]=v
    return i,sp
SPEC=dict(parse(l) for l in open('liv.txt') if l.strip())
def jetset():
    import jets1
    return {'f2j','mig29','su27','su25','mig23','su17','mig25','jh7a','su15','su11','mig15','mig17','la174','yak30','mig19','q5','yak28','yak38','yak130','l39','j22','su7','hawk','harrier','av8b','f104','f106','f100','f86','f84g','f84f','f89','f11','f4d','a10','a6','a7','a4','b52','mig21','f14','f4','f16','f16xl','f2a_','f18','f5','m2000','jaguar','ja37','lightning','buccaneer','seahawk','mirage3','miragef1','vautour','alphajet','ar234','p16','g91','he162','me262','tornado','md450','amx','ariete','mb326','saab105','strikemaster','t2j','a32','j29','j35','jas39','hunter','marut','meteor','attacker','seavixen','p59','bi','su11e','su24','su34','yak141'}
J=jetset()
import det
from heli import HELI
def bodyF(m):
    B=[(v,x) for t,p,g,v,x in m.K if t=='l' and g in'prs' and abs(v[:,:,1].mean())<.12 and p in(0,)]
    if not B: return []
    v,x=max(B,key=lambda q:(q[1][-1]-q[1][0])*np.ptp(q[0][:,:,1])); xs=np.linspace(x[0],x[-1],18); hw=np.interp(xs,x,np.ptp(v[:,:,1],axis=1)/2); zt=np.interp(xs,x,v[:,:,2].max(1)); zb=np.interp(xs,x,v[:,:,2].min(1)); return [[round(float(q),2) for q in r] for r in zip(xs,hw,zt,zb)]
# первый проход узнаёт, какая плоскость крыло, хвост, киль; второй вырезает рули
MOVE={'su24','su34','yak141','mig29','su27','mig23','su17','mig25','jh7a','su15','su11','su7','mig19','q5','yak28','f104','f100','f14','f4','f16','f16xl','f2j','f18','f5','jaguar','lightning','miragef1','t2j','tornado','buccaneer','a4','a6','a7','mig21','j22','yak130','alphajet','hawk','harrier','av8b','f89','amx','a32'}
NOCUT={'mirage3','m2000','ja37','j35','f106','f4d','f16xl'}
def roles(n,m,F):
    if n in HELI: return [((4,None) if w[3] else (3,None)) for w in m.W0]      # у вертолёта рулей на крыле нет
    hw=lambda x:float(np.interp(x,[q[0] for q in F],[q[1] for q in F])) if F else .5; zt=lambda x:float(np.interp(x,[q[0] for q in F],[q[2] for q in F])) if F else .5
    H=[(i,w) for i,w in enumerate(m.W0) if not w[3]]; ar=lambda w:sum(abs(b[0]-a[0])*(a[2]+b[2])/2 for a,b in zip(w[2][:-1],w[2][1:])); R=[None]*len(m.W0); jet=n in J; V_=np.concatenate(m.V); L_=V_[:,0].max()
    if H:
        bi,big=max(H,key=lambda q:ar(q[1])); far=max([q for q in H if ar(q[1])>.45*ar(big) and q[1][2][-1][0]-q[1][2][0][0]>1.7 and q[1][2][-1][0]>.55*max(z[1][2][-1][0] for z in H)] or [(bi,big)],key=lambda q:q[1][2][-1][0])[0]; bx=np.mean([q[1]+q[2]/2 for q in big[2]]); V=np.concatenate(m.V); L=V[:,0].max()-V[:,0].min()
        for i,w in H:
            st=w[2]; ys=[q[0] for q in st]; ya,yb=ys[0],ys[-1]; x=np.mean([q[1]+q[2]/2 for q in st]); 
            if i==bi or (x-bx<=.17*L and bx-x<=.13*L and ar(w)>.45*ar(big)):
                xr=st[0][1]+st[0][2]*.85; y0=max(ya+.03,hw(xr)+.07); 
                for e in m.E:
                    if abs(e[2])>.8 and not jet and abs(e[2])-e[4]*.6<y0+.25: y0=abs(e[2])+e[4]*.72
                if yb-y0<1.2 or i!=far: R[i]=(3,None); continue
                cm=float(np.interp(y0+(yb-y0)*.45,ys,[q[2] for q in st])); k=.27 if jet else .25
                def cs(st,at_,y0=y0,yb=yb,cm=cm,k=k):
                    cf=lambda y:min(k*at_(y)[1],k*1.12*cm); y1=y0+(yb-y0)*(.52 if jet else .54); return [('flap',y0,y1,cf),('ail',y1+.02,y0+(yb-y0)*.94,cf)]
                R[i]=(3,cs)
            else:
                p=5 if x-bx>.17*L else 11 if bx-x>.13*L and yb>1.0 else 3
                if p==5 and (n in MOVE) or p==11: R[i]=(p,None,lambda st,at_:[float(at_(st[0][0]+(st[-1][0]-st[0][0])*.25)[0]+at_(st[0][0]+(st[-1][0]-st[0][0])*.25)[1]*.52),float(st[0][0]),float(st[0][3]),float(at_(st[0][0]+(st[-1][0]-st[0][0])*.25)[0]+at_(st[0][0]+(st[-1][0]-st[0][0])*.25)[1]*.52),float(st[-1][0]),float(st[0][3])])
                elif p==5:
                    y0=max(ya+.03,hw(st[0][1]+st[0][2]*.9)*.9+.04)
                    R[i]=(5,(lambda st,at_,y0=y0,yb=yb:[('elev',y0,y0+(yb-y0)*.93,lambda y:.36*at_(y)[1])]) if yb-y0>.5 else None)
                else: R[i]=(p,None)
    for i,w in enumerate(m.W0):
        if not w[3]: continue
        st=w[2]; za,zb=st[0][0],st[-1][0]
        if zb<=za or zb-za<.55: R[i]=(4,None); continue      # подфюзеляжные гребни
        x=st[0][1]+st[0][2]*.8; c0=st[0][2]
        if x<.60*L_: R[i]=(4,None); continue      # пилоны моторов
        yc=w[5]; z0=max(za+.06*(zb-za),(zt(x)+.06) if abs(yc)<.15 else za+.10*(zb-za))
        cm=float(np.interp(z0+(zb-z0)*.5,[q[0] for q in st],[q[2] for q in st]))
        R[i]=(4,(lambda st,at_,z0=z0,zb=zb,cm=cm:[('rud',z0,z0+(zb-z0)*.88,lambda y:min(.40 if n not in J else .30,1)*min(at_(y)[1],1.25*cm))]) if zb-z0>.5 else None)
    return R
def make(ty):
    n,_,kw=ty.partition(':'); kw=eval('dict('+kw.replace(';',',')+')') if kw else {}
    m=M(); m.AB=1 if n in det.AB else 0; m.W0=[]; types_all.T[n]['f'](m,**kw); F=bodyF(m); R=roles(n,m,F); Q=[q[0] for q in m.Q]
    m2=M(); m2.AB=m.AB; m2.W0=[]; m2.roles=R; m2.env=dict(Q=Q); types_all.T[n]['f'](m2,**kw); det.detail(n,m2,F,n in J); m2.kw=kw; return n,m2,F
def geom(ty,rays=56):
    k=key(ty); f=f'{OUT}/c/{k}.npz'; n,m,F=make(ty); B=build(m,1024,rays); A=dict(types_all.A.get(n) or getattr(m,'meta',None) or {}); A={a:[round(float(q),2) for q in b] for a,b in A.items()}; r=export(B,f'{OUT}/g/{k}.bin',dict(A=A)); mk=B['mk']
    np.savez(f,map=B['map'][mk].astype(np.float32),mk=np.packbits(mk),g=B['g'][mk].astype(np.int8),ao=(B['ao'][mk]*255).astype(np.uint8),pt=B['pt'][mk].astype(np.int8),V=B['V'].astype(np.float32),P=B['P'].astype(np.float32),L=B['L'],W=np.array(json.dumps([[int(w[0]),int(w[1]),[list(map(float,q)) for q in w[2]],int(w[3]),int(w[4])] for w in B['W']])),C=np.array(json.dumps([[list(map(lambda q:None if q is None else float(q),s)) for s in c] for c in B['C']])),A=np.array(json.dumps(A))); return k,r
def loadg(ty):
    z=np.load(f'{OUT}/c/{key(ty)}.npz'); mk=np.unpackbits(z['mk']).reshape(1024,1024).astype(bool); B=dict(mk=mk,L=float(z['L']),V=z['V'],P=z['P'],W=json.loads(str(z['W'])),C=json.loads(str(z['C'])),A=json.loads(str(z['A'])))
    for k in('map','g','ao','pt'): a=np.zeros((1024,1024)+z[k].shape[1:],np.float32 if k in('map','ao') else np.int8); a[mk]=z[k] if k!='ao' else z[k]/255.; B[k]=a
    return B
def tex(i,q=80):
    sp=dict(SPEC[i]); t=sp['type'].split(':')[0]; sp['prop']=0 if t in J or t in HELI else 1; sp['heli']=t in HELI; B=loadg(sp['type']); L=B['L']; A=B['A']
    if sp['heli']: e=A['exhaust']; sp['soot']=[(e[0]-.02*L,abs(e[1])-.25,e[2]-.05,.16*L,.045*L)]
    elif sp['prop']==0:
        s=[]; 
        for k in('nozzle','nozzle2'):
            if k in A: a=A[k]; s.append((a[0]-.035*L,abs(a[1]),a[2],.13*L,.035*L))
        sp['soot']=s
    elif 'engine' in A: a=A['engine']; s=[(a[0]+.09*L,abs(a[1]) if abs(a[1])>1 else abs(a[1])+.02,a[2]*.35,.28*L,.028*L)]; sp['soot']=s
    im=paint(B,sp); Image.fromarray(im).save(f'{OUT}/t/{i}.webp',quality=q,method=5); return os.path.getsize(f'{OUT}/t/{i}.webp')
if __name__=='__main__':
    m,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t0=time.time()
    if m=='g':
        L=sorted({s['type'] for s in SPEC.values()}) if len(sys.argv)<5 else sys.argv[4].split(',')
        for ty in L[w::n]:
            if os.path.exists(f'{OUT}/c/{key(ty)}.npz') and len(sys.argv)<5: continue
            try: r=geom(ty); print(ty,r[1],round(time.time()-t0),flush=True)
            except Exception as e: print('ОШИБКА',ty,repr(e)[:200],flush=True)
    else:
        L=sorted(SPEC) if len(sys.argv)<5 else sys.argv[4].split(',')
        for i in L[w::n]:
            try: r=tex(i); print(i,r,round(time.time()-t0),flush=True)
            except Exception as e: import traceback; print('ОШИБКА',i,repr(e)[:200],traceback.format_exc()[-300:],flush=True)
