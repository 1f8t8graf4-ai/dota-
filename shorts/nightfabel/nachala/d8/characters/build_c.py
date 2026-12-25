# characters/build_c.py — сборка героя: инфраструктура ChatGPT (база, свет, стол, руки) + геометрия героя + наш кабинет.
# HERO_FILE=vadim (characters/vadim.py), EXPR=neutral|worry|tense_talk, VIEW=front,q35,profile,talk,office
import os
style='A';A=True;B=False;C=False
def sel(x,y,z):return x
def readscript(name):exec(compile(open(name+'.py').read(),name+'.py','exec'),globals())
readscript('base');readscript('visual')
readscript('characters/'+os.getenv('HERO_FILE','vadim'))
for m in ['characters/expressions','characters/materials','characters/common','characters/suit_c','desk','ours_room']:readscript(m)
# руки ChatGPT (gesture.py) — с размером кисти, толщиной рукава, часами и кольцом героя
g=open('gesture.py').read()
for a,b in [("hand=joint('R / Offer' if s==-1 else 'L / Rest',s=.01)","hand=joint('R / Offer' if s==-1 else 'L / Rest',s=BD['hand'])"),
 ("a=2*pi*u;z,r=profile_[round(v*(len(profile_)-1))];r*=1+","a=2*pi*u;z,r=profile_[round(v*(len(profile_)-1))];r*=BD['sleeve'];r*=1+"),
 ("cyl('Cuff',(0,0,.235),.046,.053,shirt,lo,b=.003)","cyl('Cuff',(0,0,.235),.046*BD['sleeve'],.053,shirt,lo,b=.003)"),
 ("cyl('Cuff trim',(0,0,.2595),.0461,.001,white,lo)","cyl('Cuff trim',(0,0,.2595),.0461*BD['sleeve'],.001,white,lo)"),
 ("orb('Horn button',(s*.048,.033,.212-j*.021)","orb('Horn button',(s*.048*BD['sleeve'],.033*BD['sleeve'],.212-j*.021)"),
 ("if s==1 and j==2:","if s==1 and j==2 and BD['ring']:"),
 ("cyl('Bracelet',(0,.008,3.81),3.493,2.22,brass,hand","cyl('Bracelet',(0,.008,3.81),3.493,2.22,WM2,hand"),
 ("[(2.41,7.19,gold),(2.07,7.45,mat),(.18,7.59,gold)]","[(2.41,7.19,WM),(2.07,7.45,mat),(.18,7.59,WM)]"),
 ("(.104,.104,.104),gold,hand,N=8)","(.104,.104,.104),WM,hand,N=8)"),
 ("curve('Hands',[(-1.307,.63,7.7),(0,0,7.7),(.41,-.839,7.7)],.12,gold,hand,poly=True)","curve('Hands',[(-1.307,.63,7.7),(0,0,7.7),(.41,-.839,7.7)],.12,WM,hand,poly=True)")]:
 assert a in g,a[:50];g=g.replace(a,b)
WM=steel if BD.get('watch')=='steel' else gold;WM2=steel if BD.get('watch')=='steel' else brass
exec(compile(g,'gesture_c','exec'),globals())
# мягкая тёплая кожа героя: тени тёплые и светлее (у шефа ChatGPT — свои, его файлы не меняются)
sh=open('shading.py').read()
a_=" if isWool:\n"
assert a_ in sh
if HERO.get('warmskin'):
 sh=sh.replace(a_," if isSkin:\n  steps=HERO['warmskin']\n"+a_,1)
 r_="  result=add(result,shine)\n"
 assert r_ in sh
 # холодный контровой из окна на коже — только по самому краю лица и мягче (иначе на носу и щеке «синяки»)
 sh=sh.replace(r_,"  if isSkin:shine=ramp(rim,HERO['warmrim'])\n"+r_,1)
exec(compile(sh,'shading_c','exec'),globals())
readscript('characters/pose_c')
