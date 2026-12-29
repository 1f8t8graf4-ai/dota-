# Упаковка: сварка вершин, тень в щелях, раскладка по цветам среза, сырой файл для meshopt
import sys,json,time; from chk import *; import subprocess
PAL=json.load(open('out/pal.json'))
CAPS=['','skin','frame','glasscut','duct','case','armor','panel','protector','rubber','foam','steelcut','liner','grain','warsteel','he','brass','gunsteel','avio','pcb','battery','gearp']
def rays(s,o,n,D,N,seed=5,nr=.006):
    """доля открытого неба над точкой: лучи по косинусу, не дальше D"""
    rg=np.random.default_rng(seed); a=np.where(np.abs(n[:,:1])<.8,np.array([[1.,0,0]]),np.array([[0,1.,0]])); u=np.cross(a,n); u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9; w=np.cross(n,u); t=np.zeros(len(o)); near=np.zeros(len(o)); o=(o+n*.0012).astype(np.float32)
    for i in range(N):
        r=np.sqrt((i+rg.random(len(o)))/N); f=2*np.pi*((i*.618034+rg.random(len(o))*.25)%1); d=u*(r*np.cos(f))[:,None]+w*(r*np.sin(f))[:,None]+n*np.sqrt(np.maximum(0,1-r*r))[:,None]; h=s.run(o,d.astype(np.float32),query='DISTANCE'); near+=h<nr; t+=np.where(h<D,np.clip(h/D,0,1)**1.5,1)
    return t/N,near/N
def refine(v,n,U,ex,L):
    """длинные рёбра пополам, пока не короче L: тень считается по всей длине, а не только на концах"""
    for _ in range(9):
        e=np.linalg.norm(v-v[:,[1,2,0]],axis=2)>L; c=e.sum(1)
        if not c.any(): break
        mid=lambda a,i,j:(a[:,i]+a[:,j])/2
        def cat(a):
            O=[a[c==0]]
            for r in range(3):
                q=np.array([r,(r+1)%3,(r+2)%3]); k=(c==1)&e[:,r]; b=a[k][:,q]; m=mid(b,0,1); O+= [np.stack([b[:,0],m,b[:,2]],1),np.stack([m,b[:,1],b[:,2]],1)]
                k=(c==2)&~e[:,r]; b=a[k][:,q]; m1=mid(b,1,2); m2=mid(b,2,0); O+= [np.stack([b[:,0],b[:,1],m1],1),np.stack([b[:,0],m1,m2],1),np.stack([m2,m1,b[:,2]],1)]
            b=a[c==3]; x,y,w=mid(b,0,1),mid(b,1,2),mid(b,2,0); O+= [np.stack([b[:,0],x,w],1),np.stack([x,b[:,1],y],1),np.stack([w,y,b[:,2]],1),np.stack([x,y,w],1)]; return np.concatenate(O)
        ix=np.arange(len(v)); O=[ix[c==0]]
        for r in range(3): k=(c==1)&e[:,r]; O+=[ix[k]]*2; k=(c==2)&~e[:,r]; O+=[ix[k]]*3
        O+=[ix[c==3]]*4; ix=np.concatenate(O); v,n,U=cat(v),cat(n),cat(U); ex=[a[ix] for a in ex]
    return v,n/(np.linalg.norm(n,axis=2,keepdims=True)+1e-12),U,ex
def spread(P,F,ao,bad):
    """точка закрыта вплотную другой деталью: тень берём с соседей по поверхности"""
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); a=np.where(bad,np.nan,ao)
    for _ in range(60):
        k=np.isnan(a)
        if not k.any(): break
        q=E[k[E[:,0]]&~k[E[:,1]]]
        if not len(q): break
        s=np.bincount(q[:,0],a[q[:,1]],len(a)); c=np.bincount(q[:,0],minlength=len(a)); a[c>0]=s[c>0]/c[c>0]
    return np.where(np.isnan(a),.8,a)
def pack(name,z,occ,D,N=40,uv=None,vis=None,at=None,Lm=None,Lp=None):
    v=z['v'].copy(); n=z['n'].copy(); P=[str(a) for a in z['P']]; M=[str(a) for a in z['M']]; C=[str(a) for a in z['C']]; p=z['p']; m=z['m']; c=np.array([CAPS.index(x) for x in C])[z['c']]
    n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-12; A=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1); ok=A>1e-10; v,n,p,m,c=v[ok],n[ok],p[ok],m[ok],c[ok]; U=np.zeros((len(v),3,2),np.float32) if uv is None else uv[ok]; S=np.zeros(len(v),int) if vis is None else np.where(vis[ok],at[ok]+1,0)
    if Lm: k=np.isin(p,[P.index(x) for x in Lp]) if Lp else np.ones(len(p),bool); w=refine(v[k],n[k],U[k].astype(np.float64),[p[k],m[k],c[k],S[k]],Lm); v=np.concatenate([v[~k],w[0]]); n=np.concatenate([n[~k],w[1]]); U=np.concatenate([U[~k],w[2]]); p,m,c,S=[np.concatenate([a[~k],b]) for a,b in zip((p,m,c,S),w[3])]; print('после деления',len(v))
    lo=v.reshape(-1,3).min(0); hi=v.reshape(-1,3).max(0); q=np.round((v-lo)/(hi-lo)*65535).astype(np.int64); nq=np.round(n*500).astype(np.int64); uq=np.round(U*65535).astype(np.int64)
    K=np.concatenate([q,nq,uq,np.repeat(p[:,None,None],3,1),np.repeat(m[:,None,None],3,1),np.repeat(c[:,None,None],3,1),np.repeat(S[:,None,None],3,1)],2).reshape(-1,12); _,i,inv=np.unique(np.ascontiguousarray(K).view([('',K.dtype)]*12).ravel(),return_index=True,return_inverse=True); K=K[i]; F=inv.reshape(-1,3)
    vv=v.reshape(-1,3)[i]; nn=n.reshape(-1,3)[i]; ao=np.ones(len(vv)); bad=np.zeros(len(vv),bool)
    for ids,(occl,d) in occ(P):
        k=np.isin(K[:,8],ids); 
        if k.any(): ao[k],q=rays(scene(occl),vv[k],nn[k],d,N); bad[k]=q>.62
    if name=='ext':   # длина вдоль обвода или размаха: по ней видеокарта ставит заклёпки с ровным шагом
        from paint5 import arc,KD; tb=dict(np.load('out/tab.npz')); kk=np.array([KD.get(x,8) for x in P])[K[:,8]]; sv=np.zeros(len(vv))
        for a in range(len(vv)):
            q0=kk[a]; X,Y0,Z0=vv[a]
            if q0 in(0,6,7): u,per,_=arc(X,Y0,Z0,tb['fx'],tb['fr'],0); sv[a]=min(u,1-u)*per
            elif q0==1: u,per,_=arc(X,abs(Y0),Z0,tb['nx'],tb['nr'],0); sv[a]=min(u,1-u)*per
            elif q0 in(2,4,5): sv[a]=abs(Y0)
            elif q0==3: sv[a]=max(0,Z0)
            elif q0==10: sv[a]=Z0+2
        np.stack([np.round(np.clip(sv/8,0,1)*65535),np.zeros(len(sv))],1).astype('<u2').tofile('out/ext.q'); print('шаг рядов',round(float(sv.max()),2))
    if Lm: ao=spread(vv,F,ao,bad); print('закрытых точек',int(bad.sum()))
    # оси сайта: x назад, y вверх, z левый борт; порядок вершин меняем
    out=np.zeros(len(vv),dtype=[('p','<u2',3),('id','<u2'),('n','<i2',2),('ao','u1'),('mat','u1'),('cap','u1'),('s','u1'),('uv','<u2',2)]); out['p']=K[:,[0,2,1]]; out['id']=K[:,8]; o=nn[:,[0,2,1]]; o=o/np.abs(o).sum(1,keepdims=True); e=np.where(o[:,2:3]>=0,o[:,:2],(1-np.abs(o[:,[1,0]]))*np.where(o[:,:2]>=0,1,-1)); out['n']=np.round(e*32767); out['ao']=np.round(np.clip(ao,0,1)*255); out['mat']=K[:,9]; out['cap']=K[:,10]; out['s']=K[:,11]; out['uv']=K[:,6:8]
    F=F[:,[0,2,1]]; g=S; J=[]; R=[]; 
    for s in sorted(set(g)):
        glass=np.isin(m,[M.index(x) for x in M if x in('glass','lens2','reflector')])
        for gl in(0,1):
            k=np.where((g==s)&(glass==gl))[0]
            if not len(k): continue
            k=k[np.lexsort((p[k],c[k]))]; R.append([int(s),gl,sum(map(len,J))*3,len(k)*3]); J.append(F[k])
    I=np.concatenate(J).astype('<u4').ravel(); out.tofile(f'out/{name}.v'); I.tofile(f'out/{name}.i'); bb={}
    for a in range(len(P)): w=vv[K[:,8]==a]; bb[P[a]]=[[round(float(x),3) for x in w.min(0)[[0,2,1]]],[round(float(x),3) for x in w.max(0)[[0,2,1]]]] if len(w) else None
    pts={}; rg=np.random.default_rng(3)
    for a in range(len(P)):
        k=np.where(K[:,8]==a)[0]
        if not len(k): continue
        w=vv[k]; two=w[:,1].min()<-.05 and w[:,1].max()>.05 and abs(w[:,1].min()+w[:,1].max())<.06 and (np.abs(w[:,1])<.02).mean()<.004; w=w[w[:,1]>0] if two else w; w=w[rg.permutation(len(w))[:1500]]; q=[int(np.linalg.norm(w-(w.min(0)+w.max(0))/2,axis=1).argmin())]
        for _ in range(8): d=np.min([np.linalg.norm(w-w[i],axis=1) for i in q],axis=0); q.append(int(d.argmax()))
        pts[P[a]]=[int(two)]+[[round(float(x),3) for x in w[i][[0,2,1]]] for i in q]
    miss=[x for x in M if x not in PAL]; assert not miss,miss
    json.dump(dict(n=len(out),ni=len(I),lo=[float(x) for x in lo[[0,2,1]]],size=[float(x) for x in (hi-lo)[[0,2,1]]],parts=P,box=bb,pts=pts,mats=[[x,*PAL[x]] for x in M],ranges=R),open(f'out/{name}.json','w')); print(name,'вершин',len(out),'треугольников',len(I)//3,'тень в среднем',round(float(ao.mean()),2),R,flush=True)
if __name__=='__main__':
    import os; k=sys.argv[1]; t=time.time()
    if k=='x25':
        import dec; z=L(k); dv,dn,du,dp=dec.patches(z,dec.missile(),.6); P=[str(a) for a in z['P']]; nn=len(dv); m0=len(z['v']); uv=np.concatenate([np.zeros((m0,3,2),np.float32),du]); vis=np.concatenate([np.zeros(m0,bool),np.ones(nn,bool)]); at=np.concatenate([np.zeros(m0,int),np.full(nn,2)]); z=dict(z,v=np.concatenate([z['v'],dv]),n=np.concatenate([z['n'],dn]),p=np.concatenate([z['p'],dp]),m=np.concatenate([z['m'],np.full(nn,[str(a) for a in z['M']].index('white'))]),c=np.concatenate([z['c'],np.zeros(nn,int)])); OUT={'dome','head','ctl','fwd','motor','aft','tailcap','screws','band','canards','wings','nozzle','hatch','lugs','conduit','apu'}; o=np.array([str(z['P'][a]).split('.')[0] in OUT for a in z['p']])
        pack(k,z,lambda P:[([i for i,x in enumerate(P) if x.split('.')[0] in OUT],(z['v'][o&(z['p']!=P.index('apu'))],.30)),([i for i,x in enumerate(P) if x.split('.')[0] not in OUT],(z['v'][~o],.07))],0,uv=uv,vis=vis,at=at,Lm=.075,Lp=['head','ctl','fwd','motor','aft'])
    elif k[0]=='w' and k[1:].isdigit():
        z=L(k); OUT={'head','ctls','fuzs','whs','mots','screws','fins','wings','lugs','cont','pod','hatch','fuse','apu'}; E=lambda x:x.split('.')[0]; o=np.array([E(str(z['P'][a])) in OUT for a in z['p']]); ap=[i for i,x in enumerate(z['P']) if str(x)=='apu']; pods=k in('w366','w186')
        import dec; m0=len(z['v']); dv,dn,du,dp=dec.patches(z,dec.name(k),.9); nn=len(dv); uv=np.concatenate([np.zeros((m0,3,2),np.float32),du]); vis=np.concatenate([np.zeros(m0,bool),np.ones(nn,bool)]); at=np.full(m0+nn,2); mm=[str(a) for a in z['M']]; cc=[str(a) for a in z['C']]; pm=np.array([z['m'][z['p']==q][0] for q in dp]); o=np.concatenate([o,np.zeros(nn,bool)]); pods0=pods; pods=np.concatenate([np.full(m0,pods),np.zeros(nn,bool)]); z=dict(z,v=np.concatenate([z['v'],dv]),n=np.concatenate([z['n'],dn]),p=np.concatenate([z['p'],dp]),m=np.concatenate([z['m'],pm]),c=np.concatenate([z['c'],np.full(nn,cc.index('skin'))]))
        pack(k,z,lambda P:[([i for i,x in enumerate(P) if E(x) in OUT],(z['v'][(o|pods)&~np.isin(z['p'],ap)],.30)),([i for i,x in enumerate(P) if E(x) not in OUT],(z['v'] if pods0 else z['v'][~o],.30 if pods0 else .07))],0,N=240,uv=uv,vis=vis,at=at,Lm=.17,Lp=[x for x in map(str,z['P']) if x in('head','ctls','fuzs','whs','mots','cont','pod')])
    elif k=='vit':   # витрина: тележки и наружная часть всего оружия одним файлом; части c<номер> тележка, w<номер> само оружие
        import dec; z=L(k); ROW=json.load(open('out/vit_row.json')); AX=.64; P=[('c'+str(a)[1:]) if str(a)!='x25' else 'cx25' for a in z['P']]; M=[str(a) for a in z['M']]; C=[str(a) for a in z['C']]; V,N,U,p,m,c,vis,at=[z['v']],[z['n']],[np.zeros((len(z['v']),3,2),np.float32)],[z['p']],[z['m']],[z['c']],[np.zeros(len(z['v']),bool)],[np.zeros(len(z['v']),int)]
        OUT={'head','ctls','fuzs','whs','mots','screws','fins','wings','lugs','cont','pod','hatch','fuse','dome','ctl','fwd','motor','aft','tailcap','band','canards','nozzle','conduit','tubes','rk'}
        for w,(nx,y0) in ROW.items():
            q=L(w); E=np.array([str(a).split('.')[0] for a in q['P']]); ok=OUT-({'ctl'} if w!='x25' else set())-(set() if w in('w366','w186') else {'tubes','rk'})|({'noz'} if w in('w363','w439','w356') else set())|({'tubes','rk'} if w in('w366','w186') else set()); keep=np.isin(E,list(ok))[q['p']]
            if w in('w366','w186'): pass
            q={a:(q[a][keep] if a in 'vnpmc' else q[a]) for a in('v','n','p','m','c','P','M','C')}; dv,dn,du,dp=dec.patches(q,dec.missile() if w=='x25' else dec.name(w),.9); sh=np.array([nx,y0,AX],np.float32); P.append(w); pi=len(P)-1
            def ix(L0,names): 
                for a in names:
                    if str(a) not in L0: L0.append(str(a))
                return np.array([L0.index(str(a)) for a in names])
            mm=ix(M,q['M']); cc=ix(C,q['C']); nn=len(dv); t=len(q['v']); wi=[str(a) for a in q['M']].index('white') if 'white' in [str(a) for a in q['M']] else 0
            V+=[q['v']+sh,dv+sh]; N+=[q['n'],dn]; U+=[np.zeros((t,3,2),np.float32),du]; p+=[np.full(t,pi),np.full(nn,pi)]; m+=[mm[q['m']],np.full(nn,mm[wi])]; c+=[cc[q['c']],np.zeros(nn,int)]; vis+=[np.zeros(t,bool),np.ones(nn,bool)]; at+=[np.zeros(t,int),np.full(nn,2)]
        z=dict(v=np.concatenate(V).astype(np.float32),n=np.concatenate(N).astype(np.float32),p=np.concatenate(p),m=np.concatenate(m),c=np.concatenate(c),P=np.array(P),M=np.array(M),C=np.array(C)); g0=np.array([[[-9,0,-.001],[12,0,-.001],[-9,12,-.001]],[[12,12,-.001],[-9,12,-.001],[12,0,-.001]]],np.float32); print('витрина',len(z['v']),flush=True)
        pack(k,z,lambda P:[(list(range(len(P))),(np.concatenate([z['v'],g0]),.40))],0,N=110,uv=np.concatenate(U),vis=np.concatenate(vis),at=np.concatenate(at),Lm=.17,Lp=[a for a in P if a[0]!='c'])
    elif k=='gz':
        z=L(k); e=L('ext')['v']; e=e[(e[:,:,2].max(1)<.0)&(np.abs(e[:,:,1]).max(1)<3)]; pack(k,z,lambda P:[(list(range(len(P))),(np.concatenate([z['v'],e]),.55))],0,N=48,Lm=.16)
    elif k=='ext':
        import dec; z=L(k); e=L('eng')['v']; dv,dn,du,dp=[np.concatenate(q) for q in zip(dec.patches(z),dec.craft_patches(z))]; uv=np.concatenate([np.load('out/ext_uv.npy'),du]); vis=np.concatenate([np.load('out/ext_vis.npy'),np.ones(len(dv),bool)]); at=np.concatenate([np.load('out/ext_at.npy'),np.full(len(dv),2)]); P=[str(a) for a in z['P']]; fin=dv[:,:,0].mean(1)>9
        z=dict(z,v=np.concatenate([z['v'],dv]),n=np.concatenate([z['n'],dn]),p=np.concatenate([z['p'],dp]),m=np.concatenate([z['m'],np.full(len(dv),[str(a) for a in z['M']].index('paint'))]),c=np.concatenate([z['c'],np.full(len(dv),[str(a) for a in z['C']].index('skin'))]))
        # изнанка обшивки в грунтовке, камуфляж только снаружи
        MM=[str(a) for a in z['M']]+['primer']; FU={'nose','fus1','fus2','fus3','belly','chute'}; NA={'nac1','nac2','nac3'}; pn=np.array(P)[z['p']]; q=z['v'].mean(1); fn=z['n'].mean(1); cy=np.where(np.isin(pn,list(NA)),np.sign(q[:,1])*.915,0.); xb=np.clip((q[:,0]/.25).astype(int),0,79); zc=np.zeros(len(q))
        for fam in(FU-{'belly'},NA):   # середина корпуса по высоте своя на каждом участке длины
            kf=np.isin(pn,list(fam)); hi_=np.full(80,-9.); lo_=np.full(80,9.); np.maximum.at(hi_,xb[kf],q[kf,2]); np.minimum.at(lo_,xb[kf],q[kf,2]); zc=np.where(kf|((pn=='belly')&(fam is not NA)),((hi_+lo_)/2)[xb],zc)
        rad=np.stack([q[:,1]-cy,q[:,2]-zc],1); rad/=np.linalg.norm(rad,axis=1,keepdims=True)+1e-9; back=(np.isin(pn,list(FU|NA))&((rad*fn[:,1:]).sum(1)<-.45)|np.isin(pn,list(NA))&(q[:,0]>8.3)&(np.abs(q[:,1])<.62)&(np.sign(q[:,1])*fn[:,1]<-.2)&(np.abs(q[:,2])<.45))&(np.arange(len(q))<len(vis)-len(dv)); print('поправлено изнанки',int((vis&back).sum())); vis=vis&~back; ins=~vis&np.isin(z['m'],[i for i,x in enumerate(MM) if x in('paint','belly')])&(z['c']==[str(a) for a in z['C']].index('skin'))&~(np.isin(pn,list(FU|NA))&(np.abs(fn[:,0])>.8))
        # что всё же видно снаружи, оставляем в краске
        S0=scene(np.concatenate([z['v'],*[L(x)['v'] for x in('eng','cab','sys','fr')],L('eng')['v']-np.array([0,1.83,0])]).astype(np.float32)); kk=np.where(ins)[0]; rr=np.random.default_rng(4); esc=np.zeros(len(kk)); gn=np.cross(z['v'][kk,1]-z['v'][kk,0],z['v'][kk,2]-z['v'][kk,0]); gn/=np.linalg.norm(gn,axis=1,keepdims=True)+1e-12; oo=(z['v'][kk].mean(1)+gn*.002).astype(np.float32)
        for _ in range(48): dd=rr.normal(size=(len(kk),3)); dd/=np.linalg.norm(dd,axis=1,keepdims=True); dd*=np.sign((dd*gn).sum(1,keepdims=True)); esc+=S0.run(oo,dd.astype(np.float32))<0
        ins[kk[esc/48>.07]]=False; ins&=~((pn=='nac1')&(q[:,0]<5.6)&(np.abs(q[:,1])<.8)); print('видно снаружи, оставлено в краске',int((esc/48>.07).sum()))
        z=dict(z,M=np.array(MM),m=np.where(ins,len(MM)-1,z['m'])); print('изнанка в грунтовке',int(ins.sum()))
        pack(k,z,lambda P:[(list(range(len(P))),(np.concatenate([z['v'],e,e-np.array([0,1.83,0])]),1.4))],0,uv=uv,vis=vis,at=at,Lm=.45)
    else:
        z=L(k); O=[L(x)['v'] for x in('fr','cab','eng','sys')]; O.append(O[2]-np.array([0,1.83,0])); O=np.concatenate(O); D=.10 if k=='cab' else .16; big={'duct','eng_nose'}; pack(k,z,lambda P:[([i for i,x in enumerate(P) if x not in big],(O,D)),([i for i,x in enumerate(P) if x in big],(O,2.6))],0,N=32)
    print(k,round(time.time()-t))
