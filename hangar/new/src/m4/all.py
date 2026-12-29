# Сборка и выгрузка: наружная часть, каркас, начинка, двигатель (один, второй ставится сдвигом), ракета
import sys,time; from g import *; import g; T=time.time()
def dump(name):
    L=finish(); P=sorted(set(l[0] for l in L)); M=sorted(set(l[1] for l in L)); C=sorted(set(str(l[2] or '') for l in L)); V=[];N=[];F=[];p=[];m=[];c=[];n0=0
    for part,mat,cap,me in L:
        me.calc_loop_triangles(); nt=len(me.loop_triangles)
        if not nt: continue
        co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(nt*3,int); me.loop_triangles.foreach_get('vertices',vi); li=np.empty(nt*3,int); me.loop_triangles.foreach_get('loops',li); cn=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
        V.append(co[vi]); N.append(cn[li]); p.append(np.full(nt,P.index(part))); m.append(np.full(nt,M.index(mat))); c.append(np.full(nt,C.index(str(cap or ''))))
    np.savez('out/'+name+'.npz',v=np.concatenate(V),n=np.concatenate(N),p=np.concatenate(p),m=np.concatenate(m),c=np.concatenate(c),P=P,M=M,C=C); print(name,'треугольников',sum(map(len,p)),'частей',len(P),round(time.time()-T,1),flush=True)
if __name__=='__main__':
    import os; os.makedirs('out',exist_ok=True)
    for k in sys.argv[1:]:
        reset()
        if k=='ext': import ext; ext.build()
        if k=='fr': import struct_; struct_.build()
        if k=='cab': import cab; cab.build()
        if k=='eng': import eng; eng.build(False)
        if k=='sys': import sys_; sys_.build()
        if k=='gz': import gz; gz.build()
        if k=='vit': import vit; vit.build()
        if k=='x25': import x25; x25.build()
        if k[0]=='w' and k[1:].isdigit(): import arms2; arms2.build(k)
        dump(k)
