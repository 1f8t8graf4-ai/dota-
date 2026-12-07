# Реплики героев «Духless» 10.5 (07.12) — голосами из библиотеки ElevenLabs, каждая реплика отдельным запросом (mp3 + время букв).
# python3 d16/cast17.py <папка> — записать, чего нет (≈ 0,43 кредита за знак; голос из библиотеки работает по id, добавлять не надо).
# Андрей: «Юля — женским голосом, и другие герои тоже, если говорят». Сборка с начиткой — dlx8/asm17c.py, звук целиком — d16/mix17.py.
import json,sys,os,base64,urllib.request,urllib.error
API='https://api.elevenlabs.io';H={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY') or 'proxy-injected','Content-Type':'application/json'}
CAST={}
def req(url,body=None,method=None):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body is not None else None,headers=H,method=method or ('POST' if body is not None else 'GET'))
    with urllib.request.urlopen(r,timeout=120) as f:return f.read(),dict(f.headers)
def add(vid):
    raise SystemExit('голос не найден: '+vid)
    name,owner=CAST[vid][0],CAST[vid][1]
    b,_=req(f'{API}/v1/voices/add/{owner}/{vid}',{'new_name':name[:40]});print('добавлен',vid,b[:120])
def tts(key,vid,text,stab=.35,sim=.75):
    if os.path.exists(key+'.mp3'):print('есть',key);return
    body={'text':text,'model_id':'eleven_v4','voice_settings':{'stability':stab,'similarity_boost':sim}}
    url=f'{API}/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_192'
    try:b,h=req(url,body)
    except urllib.error.HTTPError as e:
        msg=e.read()[:300];print('ошибка',key,e.code,msg)
        if e.code in (400,404) and b'voice' in msg.lower():add(vid);b,h=req(url,body)
        else:raise
    d=json.loads(b);open(key+'.mp3','wb').write(base64.b64decode(d['audio_base64']))
    json.dump(d.get('alignment'),open(key+'.align.json','w'),ensure_ascii=False)
    print(key,'кредитов',h.get('character-cost') or h.get('Character-Cost'),'|',text)
V={'larisa':'AB9XsbSA4eLG12t2myjN','nadia':'gedzfqL7OGdPbwm0ynTP','alisa':'t6lBrEl93uCiLR1Lgm8v',   # Юля
   'lunya':'rSfuQoQ3FY8SVKeraMAp','nastya':'YjESejviApN7SHrbfnA2',                                         # Лёша (+ детский тон при сборке)
   'alexei':'AcvYIdxAokX5Ipfbi2t0','sergey':'XuEV9VY3VUASYgJVNBh0','mariia':'EDpEYNf6XIeKYRzYcx4I',         # шеф, диспетчер
   'evgeniy':'ws3YyKFd5whKb21yaXES','egor':'BXpVl3OTz6ZGDqlYtXXB'}                                         # Макс
LINES=[('y1','[angry] Слабый. Жадный. Высокомерный.',['larisa','nadia','alisa']),('y2','[serious] В твоём идеальном мире есть место больным?',['larisa','nadia','alisa']),
 ('y3','[serious] По-моему, калека — это ты, Макс.',['larisa','nadia','alisa']),('y4','[angry] Твоё место на помойке.',['larisa','nadia','alisa']),
 ('y5','[sad] Заберёшь меня?',['larisa','nadia','alisa']),('l1','[cheerfully] А ты смешной. Хороший клоун должен много зарабатывать.',['lunya','nastya']),
 ('b1','[serious] Вы уволены, Макс.',['alexei','sergey']),('d1','[calm] Дышите глубже.',['mariia']),
 ('m1','[shouting] Помогите! Давит!',['evgeniy','egor']),('m2','[angry] Получишь завтра. Помучайся.',['evgeniy','egor']),('m3','Буду.',['evgeniy','egor'])]
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True);os.chdir(sys.argv[1])
    for k,t,who in LINES:
        for n in who:tts(f'{k}_{n}',V[n],t)
