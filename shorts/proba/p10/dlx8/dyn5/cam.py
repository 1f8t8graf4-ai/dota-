# Сколько камера сдвинулась/приблизилась за весь план: подобие между первым и последним кадром плана (ORB + RANSAC)
import sys,json,subprocess,numpy as np,cv2
def frames(p,w=288,h=512,fps=15):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'fps={fps},scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w)
orb=cv2.ORB_create(1500);bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def sim(a,b):
    ka,da=orb.detectAndCompute(a,None);kb,db=orb.detectAndCompute(b,None)
    if da is None or db is None or len(ka)<12 or len(kb)<12:return None
    m=sorted(bf.match(da,db),key=lambda x:x.distance)[:400]
    if len(m)<12:return None
    pa=np.float32([ka[x.queryIdx].pt for x in m]);pb=np.float32([kb[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(pa,pb,ransacReprojThreshold=3)
    if M is None or inl.sum()<10:return None
    s=float(np.hypot(M[0,0],M[1,0]));return s,float(M[0,2]),float(M[1,2]),int(inl.sum())
for n in sys.argv[1:]:
    F=frames(n+'.mp4');sh=json.load(open(n+'.shots.json'));fps=15;res=[]
    for s in sh:
        a=int(round(s['t']*fps))+1;b=a+int(round(s['dur']*fps))-3
        if b-a<4:s['cam']='—';res.append(s);continue
        r=sim(F[a],F[b])
        if r is None:s['cam']='?';res.append(s);continue
        sc,tx,ty,k=r;dz=(sc-1)*100;dt=np.hypot(tx/288,ty/512)*100
        s['dz']=round(dz,1);s['dt']=round(dt,1)
        s['cam']='стоит' if abs(dz)<1.5 and dt<1.5 else ('наезд' if dz>=1.5 and abs(dz)*1.2>=dt else ('отъезд' if dz<=-1.5 and abs(dz)*1.2>=dt else 'сдвиг'))
        res.append(s)
    json.dump(res,open(n+'.shots.json','w'))
    from collections import Counter
    c=Counter(s['cam'] for s in res);tot=sum(s['dur'] for s in res)
    dur=lambda k:sum(s['dur'] for s in res if s['cam']==k)/tot*100
    print(n,{k:f"{c[k]} пл. / {dur(k):.0f}% времени" for k in ['стоит','наезд','отъезд','сдвиг','?','—']})
    zs=[s['dz'] for s in res if s.get('cam') in('наезд','отъезд')];print('   наезды/отъезды, % за план: медиана',round(float(np.median(np.abs(zs))),1) if zs else '-')
