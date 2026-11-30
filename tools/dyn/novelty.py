# Как часто меняется картинка: кадры каждые 0,2 с, разница между соседними (без субтитров — берём верх и середину кадра).
import subprocess, sys, numpy as np
v=sys.argv[1]; fps=5; W,H=64,114
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'fps={fps},scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
# маска: без нижних 40 % (субтитры, HUD снизу) и без верхних 6 % (HUD)
m=f[:,int(H*.06):int(H*.55),:]
d=np.abs(np.diff(m,axis=0)).mean(axis=(1,2))
# событие «новая картинка»: разница выше 2,5× медианы и выше 6 из 255, не чаще раза в 0,6 с
th=max(6.0,2.5*np.median(d)); ev=[]
for i in range(len(d)):
    if d[i]>=th and d[i]==d[max(0,i-2):i+3].max() and (not ev or i-ev[-1]>=3): ev.append(i)
dur=len(f)/fps; gaps=np.diff([0]+ev+[len(d)])/fps
print(f"{v.split('/')[-1][:-4]} events={len(ev)} per10s={len(ev)/dur*10:.1f} med_gap={np.median(gaps):.2f}s still_frac={(d<1.0).mean():.2f} med_diff={np.median(d):.2f}")
