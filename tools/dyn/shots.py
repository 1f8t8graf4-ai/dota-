# Нарезка на планы: оценка смены сцены по каждому кадру (ffmpeg scene), склейки = пики выше порога.
import subprocess, sys, json, re, os
import numpy as np
from PIL import Image
v, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
fps = 30.0
r = subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',"scale=144:256,select='gte(scene,0)',metadata=print:file=-",'-an','-f','null','-'],capture_output=True,text=True)
sc=[float(x) for x in re.findall(r'lavfi\.scene_score=([0-9.]+)', r.stdout)]
sc=np.array(sc); n=len(sc)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
# пики: выше порога и максимум в окне +-4 кадра
TH=0.28; cuts=[0]
for i in range(1,n):
    if sc[i]>=TH and sc[i]==sc[max(0,i-4):i+5].max() and (i-cuts[-1])>=6: cuts.append(i)
cuts.append(n)
shots=[(cuts[k],cuts[k+1]) for k in range(len(cuts)-1)]
L=np.array([(b-a)/fps for a,b in shots])
# движение внутри планов: средняя оценка смены кадра без склеек
inside=np.concatenate([sc[a+1:b] for a,b in shots if b-a>2]) if shots else np.array([0])
res={'file':os.path.basename(v),'dur':round(dur,2),'frames':n,'shots':len(shots),
     'shot_med':round(float(np.median(L)),2),'shot_mean':round(float(L.mean()),2),
     'shot_p10':round(float(np.percentile(L,10)),2),'shot_p90':round(float(np.percentile(L,90)),2),
     'long_shots_gt4s':int((L>4).sum()),'cuts_per_10s':round(len(shots)/dur*10,2),
     'still_share':round(float((inside<0.004).mean()),3),'motion_med':round(float(np.median(inside)),4),
     'cuts':[round(a/fps,2) for a,b in shots]}
# кадр из середины каждого плана + цвет
frames=[]
for k,(a,b) in enumerate(shots):
    t=(a+b)/2/fps
    p=os.path.join(out,f's{k:03d}.jpg')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf','scale=288:512',p])
    if os.path.exists(p):
        im=np.asarray(Image.open(p).convert('HSV')).astype(float)/255
        frames.append({'k':k,'t':round(t,2),'len':round((b-a)/fps,2),'sat':round(float(im[...,1].mean()),3),'val':round(float(im[...,2].mean()),3),
                       'hue':round(float(np.angle(np.sum(im[...,1]*np.exp(2j*np.pi*im[...,0])))%(2*np.pi)/(2*np.pi)*360),0)})
res['frames_info']=frames
json.dump(res,open(os.path.join(out,'shots.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps({k:res[k] for k in res if k not in ('cuts','frames_info')},ensure_ascii=False))
