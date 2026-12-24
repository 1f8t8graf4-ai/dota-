# characters/expressions.py — выражения: правки параметров героя до сборки (брови, веки, взгляд, рот, наклон головы).
EXPR=os.getenv('EXPR','neutral')
def brows_inner(up,knit=0,outer=0):
 for s in (-1,1):
  P_=HERO['brows'][s]['path'];x0,x1=P_[0][0],P_[-1][0]
  out=[]
  for x,z,w in P_:
   k=max(0,1-(x-x0)/(x1-x0))**1.6;q=(x-x0)/(x1-x0)
   out.append((x-knit*k,z+up*k-outer*q*q,w))
  HERO['brows'][s]['path']=out
def eyes_open(f,lid=1):
 for s in (-1,1):HERO['eyes'][s]['eh']*=f;HERO['eyes'][s]['lidh']=HERO['eyes'][s].get('lidh',1)*lid
POSE=dict(lean=0,head=(0,0,0))
if EXPR=='worry':      # живые тревожные глаза даже в покое
 brows_inner(.22,.05);eyes_open(1.04)
if EXPR=='tense_talk': # напряжённый разговор: брови домиком и сведены, глаза шире, рот на полуслове, взгляд в сторону
 brows_inner(.5,.18,.1);eyes_open(1.14,1.04)
 HERO['mouth'].update(open=.85,corner=-.1,smile=0)
 HERO['gaze']=(-.15,.02);HERO['verge']=.015
 POSE=dict(lean=.55,head=(.06,.05,-.22))
