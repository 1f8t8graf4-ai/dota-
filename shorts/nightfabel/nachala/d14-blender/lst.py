import cv2,numpy as np,sbor,json,sys
n=list(json.load(open("kosti.json")))
def pyatna(R,T,f):
    P=[]
    for s,k in(("L",1),("R",-1)): q=R[f,n.index("ft"+s)]@np.array([.19*k,-.03,0])+T[f,n.index("ft"+s)]; P.append((q,.075,.075,max(0,1-(q[2]-.3)/.16)))
    P.append(((P[0][0]+P[1][0])/2,.30,.20,.45)); return P
def kd(sh,f,bg,d=None):
    d=d or "dv"+sh; a=cv2.imread(f"{d}/{f:04d}.png",-1); h,w=a.shape[:2]; z=np.load(f"{d}/kosti_0.npz"); return sbor.kadr(cv2.resize(bg,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32),a,sbor.kamera(sh,w,h),pyatna(z["R"],z["T"],f))
if __name__=="__main__":
    b1,b2=cv2.imread("f1.png"),cv2.imread("f2.png"); L=[kd("1",60,b1),kd("1",118,b1),kd("2",12,b2),kd("2",45,b2),kd("2",80,b2)]; cv2.imwrite("t1.jpg",cv2.resize(np.hstack(L),None,fx=.62,fy=.62,interpolation=3).astype(np.uint8))
