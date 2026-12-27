import os,sys
from PIL import Image
D='/home/user/dota-/hangar/img'; os.makedirs(D+'/s',exist_ok=True); os.makedirs(D+'/b',exist_ok=True)
import json; ids=[p['id'] for p in json.load(open('site/planes.json'))]
n=0
for i in ids:
    f=f'up/{i}.webp'
    if not os.path.exists(f) or os.path.exists(f'{D}/s/{i}.webp') and os.path.exists(f'{D}/b/{i}.webp'): continue
    im=Image.open(f); im.load()
    im.save(f'{D}/b/{i}.webp',quality=80,alpha_quality=80,method=6); im.resize((440,220),Image.LANCZOS).save(f'{D}/s/{i}.webp',quality=76,alpha_quality=78,method=6); n+=1
print(n,sum(os.path.getsize(D+'/s/'+f) for f in os.listdir(D+'/s'))//1024,sum(os.path.getsize(D+'/b/'+f) for f in os.listdir(D+'/b'))//1024)
