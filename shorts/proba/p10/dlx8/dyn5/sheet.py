import sys,json,subprocess,numpy as np,cv2
for n in sys.argv[1:]:
    sh=json.load(open(n+'.shots.json'));ims=[]
    for s in sh:
        t=s['t']+s['dur']*.55
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',n+'.mp4','-frames:v','1','-vf','scale=126:224','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        if len(raw)<126*224*3:continue
        im=np.frombuffer(raw,np.uint8).reshape(224,126,3).copy()
        lab=f"{int(s['t']//60)}:{s['t']%60:04.1f}";cam={'стоит':'S','наезд':'Z+','отъезд':'Z-','сдвиг':'P','?':'?','—':'-'}.get(s.get('cam'),'')
        cv2.rectangle(im,(0,0),(126,15),(0,0,0),-1);cv2.putText(im,f"{lab} {cam}",(2,11),cv2.FONT_HERSHEY_SIMPLEX,.36,(0,255,255),1)
        ims.append(im)
    cols=9
    while len(ims)%cols:ims.append(np.zeros_like(ims[0]))
    rows=[np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]
    cv2.imwrite(n+'_sheet.jpg',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,85]);print(n,len(sh))
