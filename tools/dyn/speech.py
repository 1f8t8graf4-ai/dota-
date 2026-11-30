# Метрики подачи по словам распознавания: темп, паузы, длина фраз, где реклама, подложка под голосом, высота голоса.
import json, sys, os, re, subprocess, numpy as np
V='аеёиоуыэюяАЕЁИОУЫЭЮЯ'
def audio(v):
    pcm=subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32)/32768
def f0(seg,sr=16000):
    # грубая высота голоса: автокорреляция окнами 40 мс, 70–350 Гц
    out=[]; n=int(.04*sr); h=int(.02*sr)
    for i in range(0,len(seg)-n,h):
        x=seg[i:i+n]; x=x-x.mean()
        if np.sqrt((x*x).mean())<0.02: continue
        r=np.correlate(x,x,'full')[n-1:]; lo,hi=int(sr/350),int(sr/70)
        k=lo+np.argmax(r[lo:hi]);
        if r[k]>0.45*r[0]: out.append(sr/k)
    return np.array(out)
res=[]
for jf in sorted(sys.argv[2:]):
    d=json.load(open(jf)); W=[w for s in d['segs'] for w in s['w'] if w[2]]
    v=os.path.join(sys.argv[1],d['id']+'.mp4'); a=audio(v); sr=16000; dur=len(a)/sr
    t0,t1=W[0][0],W[-1][1]; span=t1-t0
    words=len(W); syl=sum(sum(ch in V for ch in w[2]) for w in W)
    gaps=np.array([W[i+1][0]-W[i][1] for i in range(len(W)-1)])
    # фразы: разрыв ≥0,3 с или точка/вопрос/восклицание
    ph=[];cur=0
    for i,w in enumerate(W):
        cur+=1
        if (i<len(W)-1 and gaps[i]>=0.3) or re.search(r'[.!?…]$',w[2]): ph.append(cur);cur=0
    if cur: ph.append(cur)
    # подложка: громкость в паузах ≥0,35 с против громкости во время слов
    def rms(x): return float(np.sqrt((x*x).mean())+1e-9)
    sp=np.concatenate([a[int(w[0]*sr):int(w[1]*sr)] for w in W])
    ps=[a[int(W[i][1]*sr)+800:int(W[i+1][0]*sr)-800] for i in range(len(W)-1) if gaps[i]>=0.35]
    ps=[p for p in ps if len(p)>1600]
    bed_db=20*np.log10(rms(np.concatenate(ps))/rms(sp)) if ps else None
    F=f0(sp); st=None
    # фразы по разрывам ≥0,3 с
    bounds=[0]+[i+1 for i in range(len(gaps)) if gaps[i]>=0.3]+[len(W)]
    pm=[]
    for b0,b1 in zip(bounds[:-1],bounds[1:]):
        seg=a[int(W[b0][0]*sr):int(W[b1-1][1]*sr)]; ff=f0(seg)
        if len(ff)>=15: pm.append(np.median(ff))
    if len(pm)>=6: st=12*np.log2(np.percentile(pm,90)/np.percentile(pm,10))
    txt=' '.join(w[2] for w in W).lower()
    ad=[ (W[i][0],w[2]) for i,w in enumerate(W) if re.search(r'skin|скин|switz|свиц|свитс|vpn|впн|ркн|эркан|промокод|ссылк|подписыва',w[2].lower())]
    res.append({'id':d['id'],'dur':round(dur,1),'first_word':round(t0,2),'tail_after_last':round(dur-t1,2),
      'words':words,'wps':round(words/span,2),'sps':round(syl/span,2),
      'pauses_ge_0.3':int((gaps>=0.3).sum()),'pauses_ge_0.6':int((gaps>=0.6).sum()),'max_pause':round(float(gaps.max()),2),
      'speech_share':round(float(np.sum([w[1]-w[0] for w in W])/span),2),
      'phrase_med':float(np.median(ph)),'phrase_p90':float(np.percentile(ph,90)),
      'bed_vs_voice_db':None if bed_db is None else round(bed_db,1),
      'f0_med':None if not len(F) else round(float(np.median(F)),0),'f0_range_st':None if st is None else round(float(st),1),
      'ad_hits':[(round(t,1),x) for t,x in ad][:6],'start':' '.join(w[2] for w in W[:14])})
for r in res: print(json.dumps(r,ensure_ascii=False))
