import json,re,subprocess,sys,numpy as np,soundfile as sf
SR=44100;S='/tmp/claude-0/-home-user/fbfd03f4-be76-5754-a04e-5f81a7d30e6b/scratchpad';CA=S+'/cast17';OUT=S+'/vo18'
def load(p,af=None):
    cmd=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac','1','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).copy()
def lufs(y):
    sf.write(OUT+'/_m.wav',y,SR);r=subprocess.run(['ffmpeg','-v','info','-nostats','-i',OUT+'/_m.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
def norm(y,t=-16.0):return y*10**((t-lufs(y))/20)
def trim(y,th=.012):
    i=np.where(np.abs(y)>th)[0];return y[max(0,i[0]-int(.02*SR)):i[-1]+int(.06*SR)] if len(i) else y
def fade(y,ms=6):
    n=min(int(ms/1000*SR),len(y)//2);y=y.copy()
    if n:y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    return y
gap=lambda s:np.zeros(int(s*SR),np.float32)
PHONE='highpass=f=320,lowpass=f=3300,acompressor=threshold=-20dB:ratio=4,volume=2'
def clip(n,af=None,l=-16.0):return fade(norm(trim(load(f'{CA}/{n}.mp3',af)),l))
def quiet(y,lo,hi):
    lo,hi=int(lo*SR),int(hi*SR)
    if hi-lo<int(.02*SR):return (lo+hi)//2
    w=int(.01*SR);st=int(.002*SR);e=[np.sqrt(np.mean(y[k:k+w]**2)) for k in range(lo,hi-w,st)];return lo+int(np.argmin(e))*st+w//2
def find(W,s):
    cl=lambda x:re.sub(r'[^\wё-]','',x.lower());ws=[cl(w['w']) for w in W];q=[cl(x) for x in s.split()]
    for i in range(len(ws)-len(q)+1):
        if ws[i:i+len(q)]==q:return i,i+len(q)-1
    raise SystemExit('нет: '+s)
def splice(y,W,reps):
    y=norm(y);sp=sorted([(*find(W,s),c) for s,c in reps]);out=[];pos=0
    for i,j,c in sp:
        s0=quiet(y,W[i-1]['b'],W[i]['a']) if i>0 else int((W[i]['a']-.03)*SR)
        s1=quiet(y,W[j]['b'],W[j+1]['a']) if j+1<len(W) else int((W[j]['b']+.15)*SR)
        out+=[fade(y[pos:s0]),gap(.09),c,gap(.11)];pos=s1
    out.append(fade(y[pos:]));return np.concatenate(out)
def cut_after(y,W,word):   # обрезать часть после слова word (включительно)
    i=[k for k,w in enumerate(W) if w['w'].lower().startswith(word)][0];return y[:int((W[i]['b']+.35)*SR)]
def breathe(y,W,target=.34,minp=.3):   # передышка в конце фразы: пауза после «. ! ? …» не короче minp (добиваем тишиной)
    out=[];pos=0;shift=0;W2=[]
    for i,w in enumerate(W):
        W2.append(dict(w,a=round(w['a']+shift,3),b=round(w['b']+shift,3)))
        if i+1<len(W) and re.search(r'[.!?…]$',w['w']):
            g=W[i+1]['a']-w['b']
            if g<minp:
                k=quiet(y,w['b'],W[i+1]['a']) if g>.02 else int((w['b']+g/2)*SR);add=target-g
                out+=[fade(y[pos:k]),gap(add)];pos=k;shift+=add
    out.append(fade(y[pos:]));return np.concatenate(out),W2
reps=lambda:[('Помогите! Давит!',clip('m1_evgeniy',None,-15)),('Дышите глубже',clip('d1_mariia',PHONE,-17))]
for v in ['t1','t2']:
    A=load(f'{OUT}/{v}_A.wav');WA=json.load(open(f'{OUT}/{v}_A.words.json'))['words']
    B=load(f'{OUT}/{v}_B.wav');WB=json.load(open(f'{OUT}/{v}_B.words.json'))['words']
    A,WA=breathe(A,WA);B,WB=breathe(B,WB)
    y=np.concatenate([splice(A,WA,reps()),gap(.36),norm(B)]);y=y/max(1,np.abs(y).max()/.97);sf.write(f'{OUT}/{v}.wav',y,SR);print(v,round(len(y)/SR,2),'с')
# нынешний вариант того же куска
C=load(S+'/vo17c/d17b-герои.wav');WC=json.load(open(S+'/vo17c/d17b-герои.words.json'))['words']
i=[k for k,w in enumerate(WC) if w['w'].startswith('долларов')][0];c=C[:int((WC[i]['b']+.35)*SR)];c=c/max(1,np.abs(c).max()/.97);sf.write(OUT+'/now.wav',c,SR);print('now',round(len(c)/SR,2),'с')
