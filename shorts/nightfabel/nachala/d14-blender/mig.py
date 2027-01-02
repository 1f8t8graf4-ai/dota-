"""мигает ли фигура: сравнивает соседние кадры, ищет кадры, которые выбиваются"""
import cv2,numpy as np,glob,sys
for d in sys.argv[1:]:
    f=sorted(glob.glob(d+"/????.png")); A=[]; n=[int(x[-8:-4]) for x in f]; p=None; prev=None
    for x in f:
        a=cv2.resize(cv2.imread(x,-1),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32); A.append(a)
    D=[]
    for i in range(1,len(A)-1):
        if n[i+1]-n[i-1]!=2: continue
        m=(A[i][:,:,3]>250)&(A[i-1][:,:,3]>250)&(A[i+1][:,:,3]>250); e=np.abs(A[i][:,:,:3]-(A[i-1][:,:,:3]+A[i+1][:,:,:3])/2).mean(2)[m].mean(); D.append((round(float(e),2),n[i]))
    if D: print(d,"кадров",len(f),"медиана",np.median([x for x,_ in D]).round(2),"худшие",sorted(D)[::-1][:6])
