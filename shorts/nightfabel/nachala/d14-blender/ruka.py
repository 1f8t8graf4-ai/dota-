# пальцы: находит их на готовой сетке, сводит вместе и опускает каждый до опоры (стол, пачка) расчётом
import numpy as np
def rot(p,o,ax,a):
    ax=ax/np.linalg.norm(ax); v=p-o; c=np.cos(a)[:,None] if np.ndim(a) else np.cos(a); s=np.sin(a)[:,None] if np.ndim(a) else np.sin(a)
    return o+v*c+np.cross(ax,v)*s+ax*(v@ax)[:,None]*(1-c)
def comps(ids,nb):
    left=set(ids); out=[]
    while left:
        q=[left.pop()]; c=list(q)
        while q:
            for z in nb[q.pop()]:
                if z in left: left.remove(z); q.append(z); c.append(z)
        out.append(np.array(c))
    return out
def paltsy(P,F,hand,wrist,h,svod=.55,sgib=(.10,.16,.10),gap=.0006,log="",arm=None):
    """P — вершины, hand — маска кисти, wrist — запястье, h(x,y) — высота опоры"""
    P=P.copy(); ids=np.where(hand)[0]; nb=[[] for _ in P]
    for f in F:
        for a,b in zip(f,f[1:]+f[:1]): nb[a].append(b); nb[b].append(a)
    d=np.linalg.norm(P-wrist,axis=1); best=None
    for t in np.arange(.05,.17,.002):
        c=[x for x in comps(ids[d[ids]>t],nb) if len(x)>12]
        if len(c)>=4 and (best is None or len(c)>best[0]): best=(len(c),t,c)
    n,t,c=best; c=sorted(c,key=lambda x:-d[x].max())
    main=c[:4] if n==4 else sorted(c,key=lambda x:d[x].max())[1:]  # самый короткий — большой палец
    th=None if n==4 else min(c,key=lambda x:d[x].max())
    # средняя линия кисти и поверхность
    C=[P[x].mean(0) for x in main]; up=np.array([0,0,1.]); ax_all=np.mean(C,0)-wrist; ax_all/=np.linalg.norm(ax_all)
    info=[]
    for x in main+([th] if th is not None else []):
        big=th is not None and x is th
        q=P[x]; dd=d[x]; root=q[dd<dd.min()+.010].mean(0); tip=q[dd>dd.max()-.008].mean(0); a=tip-root; L=np.linalg.norm(a); a/=L
        side=np.cross(a,up); side/=np.linalg.norm(side)   # ось сгиба
        if not big:                                   # свести пальцы к оси кисти
            b=ax_all-up*(ax_all@up); aa=a-up*(a@up); ang=np.arctan2(up@np.cross(aa,b),aa@b)*svod
            u=(q-root)@a; w=np.clip((u+.004)/.016,0,1); q=rot(q,root,up,ang*w); a=rot((root+a)[None],root,up,ang)[0]-root; side=np.cross(a,up); side/=np.linalg.norm(side)
        for k,(pos,s) in enumerate(zip((.40,.70),sgib[1:])):      # мягкий сгиб в суставах
            if big and k: break
            j=root+(tip-root)*0+a*L*pos; u=(q-root)@a; w=np.clip((u-L*pos+.006)/.012,0,1); q=rot(q,j,side,-s*(0.5 if big else 1)*w)
        def clr(r): return (r[:,2]-h(r[:,0],r[:,1])).min()
        u=(q-root)@a; w=np.clip((u+.006)/.020,0,1); far=w>.5; g=np.linspace(-1.0,1.2,221); v=np.array([clr(rot(q,root,side,z*w)[far]) for z in g])-gap
        ok=np.where(v>=0)[0]; z=g[ok[np.argmin(v[ok]+.002*abs(g[ok]))]] if len(ok) else 0.; q=rot(q,root,side,z*w); P[x]=q; info.append((round(float(z),2),round(float(clr(q)*1000),1)))
    if th is None:     # большой палец: отдельный отросток, сильнее всех отведённый от оси кисти
        al=ax_all-up*(ax_all@up); al/=np.linalg.norm(al); D0=d.copy(); best=None
        m0=np.concatenate(main); pool=np.where(hand|(arm if arm is not None else hand))[0]; rel=P-wrist; f_=rel@al; s_=rel@np.cross(up,al); thr=1e9
        if '--otl' in __import__('sys').argv: print("вершин",len(pool),"вперёд",np.percentile(f_[pool],[0,50,100]).round(3),"вбок",np.percentile(s_[pool],[0,2,50,98,100]).round(3),"вбок кисть",np.percentile(s_[ids],[0,50,100]).round(3),"пальцы вбок",[P[y].mean(0).round(3)@np.cross(up,al)-wrist@np.cross(up,al) for y in main])
        pf=pool[(f_[pool]>.005)]; sg=1 if s_[pf].max()>-s_[pf].min() else -1
        for c_ in np.arange(.034,.060,.002):
            for x in comps([v for v in pool if s_[v]*sg>c_ and f_[v]>-.01],nb):
                if 6<=len(x)<=90 and not np.intersect1d(x,m0).size and (best is None or len(x)>len(best[0])): best=(x,c_)
        if best:
            x=best[0]; q=P[x]; dd=s_[x]*sg;  root=q[dd<dd.min()+.008].mean(0); tip=q[dd>dd.max()-.006].mean(0); a=tip-root; L=np.linalg.norm(a); ah=a-up*(a@up); ah/=np.linalg.norm(ah)
            sm=set(x); near=pool[(np.linalg.norm(P[pool]-root,axis=1)<.022)]; X=np.array(sorted(sm|set(near)-set(m0))); q0=P[X]; u=(q0-root)@(a/L); W=np.clip((u+.010)/.022,0,1)
            turn=np.arctan2(up@np.cross(ah,al),ah@al)*.45; q=rot(q0,root,up,turn*W); ah=rot((root+ah)[None],root,up,np.array([turn]))[0]-root; side=np.cross(ah,up); far=W>.6
            g=np.linspace(-1.1,.6,171); v=np.array([(rot(q,root,side,z*W)[far][:,2]-h(*rot(q,root,side,z*W)[far][:,:2].T)).min() for z in g])-gap; ok=np.where(v>=0)[0]
            z=g[ok[np.argmin(v[ok]+.0015*abs(g[ok]))]]; q=rot(q,root,side,z*W); P[X]=q; r=q[far]; info.append(("большой",round(float(best[1]),3),len(x),round(float(z),2),round(float((r[:,2]-h(r[:,0],r[:,1])).min()*1000),1)))
        else: info.append("большой не найден")
    # всё, что всё ещё ниже опоры (ребро ладони), поднять до неё
    q=P[ids]; c0=q[:,2]-h(q[:,0],q[:,1]); P[ids,2]+=np.clip(gap-c0,0,.012); print(log,"пальцев",n,"порог",round(t,3),"сгиб/зазор мм",info,"ладонь мм",round(float(c0.min()*1000),1)); return P
