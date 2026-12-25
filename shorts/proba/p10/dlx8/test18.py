# (07.12) Тест голоса: python3 dlx8/test18.py в папке теста (запись t1/t2 + сборка), потом dlx8/asm18.py (передышки + реплики героев). Аудио — приватно в my-skills/assets/duhless/vo18-тест/.
# Тестовый голос (07.12): начало ролика (часть A + начало B) — эмоции тегами, передышки в конце фраз; 2 варианта стабильности.
import json,os,re,base64,subprocess,urllib.request,numpy as np,soundfile as sf
API='https://api.elevenlabs.io';H={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY') or 'proxy-injected','Content-Type':'application/json'}
VOICE='NCdPEnWxp9Z5u5FCMZUA';SR=44100;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE)
TXT={'A':'[tense] Ты открываешь глаза в кузове мусоровоза — и на тебя ползёт пресс! [panicked] Ты кричишь в трубку: «Помогите! Давит!» — [bitterly] а тебе: «Дышите глубже». [serious] Ни работы. Ни лучшего друга. Ни денег. [thoughtful] А ведь ещё недавно…',
     'B':'[excited] Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят! Тебе двадцать девять, доход — пять нулей в евро. [confident] Шеф хочет твою подпись: последний кредит перед пенсией, посёлок «Рай миллионеров». [casually] Ты подписываешь не глядя. [tense] Друг Миша хочет твои деньги: до открытия клуба месяц, а партнёр снял шестьсот тысяч долларов!'}
VAR={'t1':.35,'t2':.2}
def rec(k,var):
    fn=f'{var}_{k}'
    if os.path.exists(fn+'.mp3'):return
    body={'text':TXT[k],'model_id':'eleven_v4','voice_settings':{'stability':VAR[var],'similarity_boost':.75}}
    r=urllib.request.Request(f'{API}/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_192',data=json.dumps(body).encode(),headers=H,method='POST')
    with urllib.request.urlopen(r,timeout=180) as f:d=json.loads(f.read());c=f.headers.get('character-cost')
    open(fn+'.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(fn+'.align.json','w'),ensure_ascii=False);print(fn,'кредитов',c,flush=True)
def words(al):   # слова из выравнивания букв (теги в скобках выкидываем)
    ch,a,b=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds'];W=[];cur='';t0=None;t1=None;br=0
    for c,s,e in zip(ch,a,b):
        if c=='[':br=1;continue
        if c==']':br=0;continue
        if br:continue
        if c.isspace():
            if cur.strip():W.append([t0,t1,cur])
            cur='';t0=None;continue
        if t0 is None:t0=s
        cur+=c;t1=e
    if cur.strip():W.append([t0,t1,cur])
    return [w for w in W if re.search(r'[\wё]',w[2])]
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def build(fn,end_pause=.42,mid_pause=.2,tempo=1.1):
    al=json.load(open(fn+'.align.json'));W=words(al);y=load(fn+'.mp3');cuts=[];prev=0
    for i,w in enumerate(W):
        if i:
            gap=w[0]-prev;P=end_pause if re.search(r'[.!?…:»—]$',W[i-1][2]) else mid_pause
            if gap>P+.02:cuts.append((prev+P/2,w[0]-P/2))
        prev=w[1]
    cuts.insert(0,(0,max(0,W[0][0]-.1)));keep=[];t=0
    for a,b in cuts:
        if b>a:keep.append((t,a));t=b
    keep.append((t,len(y)/SR))
    def mapt(x):
        acc=0
        for a,b in keep:
            if x<=b:return acc+max(0,x-a)
            acc+=b-a
        return acc
    seg=[]
    for a,b in keep:
        s=y[int(a*SR):int(b*SR)].copy();n=min(len(s)//2,int(.006*SR))
        if n:s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
        seg.append(s)
    z=np.concatenate(seg);z=z/(np.abs(z).max() or 1)*.9;sf.write(fn+'.raw.wav',z,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',fn+'.raw.wav','-af',f'atempo={tempo}','-ar',str(SR),fn+'.wav'],check=True)
    out=[{'a':round(mapt(w[0])/tempo,3),'b':round(mapt(w[1])/tempo,3),'w':w[2]} for w in W]
    json.dump({'dur':round(len(z)/SR/tempo,3),'words':out},open(fn+'.words.json','w'),ensure_ascii=False)
    return out
if __name__=='__main__':
    for var in VAR:
        for k in TXT:rec(k,var)
    for var in VAR:
        for k in TXT:build(f'{var}_{k}')
    print('ok')
