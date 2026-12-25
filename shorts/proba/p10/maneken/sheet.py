import json,sys
from PIL import Image,ImageDraw,ImageFont
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out')+'/'
M={m['name']:m for m in json.load(open(D+'meta.json'))}
F='/home/user/dota-/shorts/fonts/'
import glob
fp=(glob.glob('/home/user/dota-/shorts/proba/p10/**/*Manrope*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True))[0]
f1=ImageFont.truetype(fp,30);f2=ImageFont.truetype(fp,22)
cells=[('stand_side','Стоит · сбоку'),('stand_front','Стоит · спереди'),('sit_start','Садится'),('sit','Сидит'),
 ('sit_table','Локти на столе'),('lean_table','Опирается рукой'),('pick_up','Поднимает с пола'),('walk_0.12','Шаг · опора'),
 ('walk_0.00','Шаг 1 · пятка на пол'),('walk_0.24','Шаг 2 · проносит ногу'),('walk_0.48','Шаг 3 · другая нога'),('walk_0.72','Шаг 4 · проносит')]
CW,CH=540,760
sheet=Image.new('RGB',(CW*4,CH*3+90),(246,244,240));d=ImageDraw.Draw(sheet)
d.text((30,25),'Манекен с настоящей анатомией · позы сбоку · точки — суставы',font=f1,fill=(30,30,30))
CH_=['Hips','Spine2','Neck','Head','HeadTop_End','LeftArm','LeftForeArm','LeftHand','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightArm','RightForeArm','RightHand','RightUpLeg','RightLeg','RightFoot','RightToeBase']
BONES=[('Hips','Spine2'),('Spine2','Neck'),('Neck','Head'),('Head','HeadTop_End'),('LeftArm','LeftForeArm'),('LeftForeArm','LeftHand'),('RightArm','RightForeArm'),('RightForeArm','RightHand'),('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot'),('LeftFoot','LeftToeBase'),('RightUpLeg','RightLeg'),('RightLeg','RightFoot'),('RightFoot','RightToeBase'),('Hips','LeftUpLeg'),('Hips','RightUpLeg'),('Spine2','LeftArm'),('Spine2','RightArm')]
for i,(n,t) in enumerate(cells):
  m=M[n];im=Image.open(D+n+'.png').convert('RGB');W,H=im.size
  ov=Image.new('RGBA',im.size,(0,0,0,0));o=ImageDraw.Draw(ov)
  close=n.startswith('neck')
  if not close:
    for a,b in BONES:
      o.line([tuple(m['j'][a]['s']),tuple(m['j'][b]['s'])],fill=(220,60,40,170),width=4)
    for k in CH_:
      x,y=m['j'][k]['s'];o.ellipse([x-6,y-6,x+6,y+6],fill=(220,60,40,230))
  if n in('stand_side','stand_front'):
    Ht=M['stand_side']['meta']['H'];hh=Ht/7.5;ppm=m['ppm'];fy=m['floor'][1]
    for k in range(9):
      y=fy-k*hh*ppm;o.line([(0,y),(W,y)],fill=(60,90,200,110),width=2);o.text((8,y-28),str(k),font=f2,fill=(60,90,200,255))
  im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
  s=min(CW/W,(CH-60)/H);im=im.resize((int(W*s),int(H*s)),Image.LANCZOS)
  x0=(i%4)*CW;y0=90+(i//4)*CH
  sheet.paste(im,(x0+(CW-im.size[0])//2,y0+50))
  d.text((x0+20,y0+10),t,font=f1,fill=(30,30,30))
  d.rectangle([x0,y0,x0+CW-1,y0+CH-1],outline=(210,206,198),width=2)
sheet.save(sys.argv[1],quality=90)
