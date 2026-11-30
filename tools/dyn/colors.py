# Цвет кадра по секундам: средний цвет насыщенных и не чёрных пикселей (без полосы субтитров и HUD).
import subprocess, sys, json, numpy as np, colorsys
out={}
for v in sys.argv[1:]:
    W,H=72,128
    raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'fps=1,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    f=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
    keep=np.ones(H,bool); keep[:int(H*.1)]=False; keep[int(H*.52):int(H*.76)]=False; keep[int(H*.9):]=False
    cols=[]
    for fr in f:
        px=fr[keep].reshape(-1,3); mx=px.max(1); mn=px.min(1); sat=(mx-mn)/(mx+1e-6)
        m=(mx>0.18)
        if m.sum()<30: cols.append('#0b0b0f'); continue
        sel=px[m]; s=sat[m]; top=sel[s>=np.percentile(s,50)]
        c=top.mean(0); h,l,ss=colorsys.rgb_to_hls(*c); c=colorsys.hls_to_rgb(h,min(max(l,0.32),0.62),min(1,ss*1.15))
        cols.append('#%02x%02x%02x'%tuple(int(x*255) for x in c))
    out[v.split('/')[-1][:-4]]=cols
json.dump(out,open('colors.json','w'))
for k,c in out.items(): print(k,len(c),' '.join(c[:12]))
