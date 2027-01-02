"""пробное видео: скелет идёт -> на ходу одевается в Вадима -> средний план, говорит руками"""
import cv2,numpy as np,json,sys,subprocess,lst,sbor
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; n=lst.n; KS=json.load(open("kosti.json")); B1=cv2.resize(cv2.imread("F1.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); B2=cv2.resize(cv2.imread("F2.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
def podnyat(b,cel=60.):
    """фон до нормальной яркости: кривая, чёрное остаётся чёрным"""
    for g in np.linspace(1,.6,41):
        o=255*(b/255)**g
        if cv2.cvtColor(o.astype(np.uint8),6).mean()>=cel: break
    return o.astype(np.float32)
B1,B2=podnyat(B1,58.),podnyat(B2,62.)
fn="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FT=ImageFont.truetype(fn,46)
def nad(o,s,al):
    if al<=0: return o
    im=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(im); w=d.textlength(s,font=FT); d.text(((W-w)/2,1620),s,font=FT,fill=(255,246,230,int(255*al)),stroke_width=5,stroke_fill=(20,10,8,int(255*al))); a=np.asarray(im).astype(np.float32); k=a[:,:,3:]/255; return o*(1-k)+a[:,:,2::-1]*k
def skelet(f,z,pr):
    """кости как они есть: каждая от сустава до сустава"""
    R,T=z["R"][f],z["T"][f]; a=np.zeros((H,W,3),np.float32); im=np.zeros((H,W,4),np.uint8); q={}
    for i,b in enumerate(n):
        h,t=[pr(R[i]@np.array(x)+T[i]) for x in KS[b][:2]]; q[b]=(h,t)
        if b=="head":      # череп: кольца по голове
            for rx,ry,rz,cy,cz,c in((.078,.0,.118,-.040,1.625,(235,240,245,255)),(.0,.100,.118,-.040,1.625,(235,240,245,255)),(.078,.100,.0,-.040,1.625,(190,200,215,255))):
                u=np.linspace(0,2*np.pi,50); a_,b_=(np.cos(u),np.sin(u)); E=np.stack([rx*a_,cy+(ry*a_ if rx==0 else ry*b_),cz+rz*b_],1); cv2.polylines(im,[np.int32(pr(E@R[i].T+T[i])*16)],True,c,5,cv2.LINE_AA,4)
            continue
        d=t-h; L=np.linalg.norm(d)+1e-6; u=d/L; v=np.array([-u[1],u[0]]); g=min(.13*L,17); m=h+d*.18; c=(120,200,255,255) if b[-1]=="L" else((110,120,255,255) if b[-1]=="R" else(235,240,245,255))
        for P,kk in(([h,m+v*g,t],1.),([h,m-v*g,t],.68)): cv2.fillPoly(im,[np.int32(np.array(P)*16)],tuple(int(x*kk) if i_<3 else 255 for i_,x in enumerate(c)),cv2.LINE_AA,4)
    for b in n:
        for p in q[b][:1]: cv2.circle(im,tuple(np.int32(p*16)),8*16,(250,250,250,255),-1,cv2.LINE_AA,4)
    for a_,b_ in(("hips","thL"),("hips","thR"),("chest","clL"),("chest","clR")): cv2.line(im,tuple(np.int32(q[a_][0]*16)),tuple(np.int32(q[b_][0]*16)),(235,240,245,255),5,cv2.LINE_AA,4)
    return im
def s01(a,b,t): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
RG=None
def main(out,smp=None):
    z1=np.load("dv1/kosti_0.npz"); pr=sbor.kamera("1",W,H); N1,N2=len(z1["R"]),len(np.load("dv2/kosti_0.npz")["R"]); ff=None
    if not smp: ff=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -movflags +faststart {out}".split(),stdin=subprocess.PIPE)
    for i in (smp or RG or range(34,N1+N2)):
        if i<N1:
            f=i; k=s01(62,84,f); c=lst.kd("1",f,B1) if k>0 else None
            if k<1:
                P=lst.pyatna(z1["R"],z1["T"],f); im=skelet(f,z1,pr); b=B1*(1-.5*sbor.ten(pr,P,W,H)[:,:,None])*.62; al=im[:,:,3:]/255.; gl=cv2.GaussianBlur((im[:,:,:3]*al).astype(np.float32),(0,0),14); o=(b+gl*.45)*(1-al)+im[:,:,:3]*al
                hd=pr(z1["R"][f,n.index("head")]@np.array([0,-.03,1.74])+z1["T"][f,n.index("head")])[1]; ft=pr(np.array([*P[0][0][:2],.27]))[1]; y=ft+(hd-60-ft)*k; m=np.clip((np.arange(H)-y)/26,0,1)[:,None,None] if k>0 else 0; lin=np.exp(-((np.arange(H)-y)/5.)**2)[:,None,None] if 0<k<1 else 0
                x=np.arange(W); cx=pr(z1["T"][f,0]+z1["R"][f,0]@np.array([0,0,.9]))[0]; lin=lin*np.exp(-((x-cx)/150.)**4)[None,:,None]; kb=.62+.38*k; c=o*(1-m)+(c*(kb if k<1 else 1))*m if k>0 else o
                c=c+lin*np.array([140,215,255])
            c=nad(c,"запись живого человека",s01(36,42,f)*(1-s01(56,64,f))); c=nad(c,"тот же скелет, уже Вадим",s01(80,88,f)*(1-s01(N1-8,N1-1,f)))
        else: f=i-N1; c=lst.kd("2",f,B2)
        c=np.clip(c,0,255).astype(np.uint8)
        if smp: yield_.append(c)
        else: ff.stdin.write(c.tobytes())
    if ff: ff.stdin.close(); ff.wait()
yield_=[]
if __name__=="__main__":
    if len(sys.argv)>2: main("",[int(x) for x in sys.argv[2].split(",")]); cv2.imwrite(sys.argv[1],cv2.resize(np.hstack(yield_),None,fx=.45,fy=.45,interpolation=3))
    elif len(sys.argv)==2 and sys.argv[1][0]=="p": k=int(sys.argv[1][1]); a=np.linspace(34,237,4).astype(int); RG=range(a[k],a[k+1]); main(f"_p{k}.mp4")
    else: main(sys.argv[1])
