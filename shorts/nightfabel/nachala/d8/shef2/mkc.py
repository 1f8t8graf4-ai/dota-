# персонажи на основе шефа ChatGPT: голова и корпус параметрами (CHAR=max|lesha|yulia)
exec(open('mk2.py').read().split("# руки:")[0])
src=open('face.py').read()
pairs=[
 ("import os\n","import os\nCH=os.getenv('CHAR','');YOUNG=CH in ('max','yulia','lesha')\nCHP={'max':dict(sk='dca486',hr='2a211f',ash='3d302b',br='2c221f',lp='b87563',lp2='96594c',ir='3f3430'),'lesha':dict(sk='e8b9a0',hr='e0b59a',ash='e0b59a',br='c7a08a',lp='c98678',lp2='a8695c',ir='4b5a64'),'yulia':dict(sk='e9bca2',hr='17131a',ash='2a2228',br='211a1e',lp='bf6c66',lp2='9c5450',ir='3a2b26')}.get(CH)\n"),
 ("head.scale.x*=sel(.974,.97,1.015)","head.scale.x*=sel(.974,.97,1.015)*(float(os.getenv('HX','1')))"),
 ("color(iris,sel('584539','414043','222230'))","color(iris,sel('584539','414043','222230'))\nif CHP:\n color(hair,CHP['hr']);color(ash,CHP['ash']);color(brow,CHP['br']);color(lip,CHP['lp']);color(lip2,CHP['lp2']);color(iris,CHP['ir'])"),
]
for a,b in pairs:
    assert a in src,a[:40];src=src.replace(a,b,1)
# форма головы: нижняя часть уже (без брылей), у ребёнка — круглее
a="def profile(z):"
src=src.replace(a,"""JAW={'max':(.9,.93),'yulia':(.84,.9),'lesha':(.9,.95)}.get(CH)
if JAW:
 prof=[(z,rx*(JAW[0] if z<-3 else 1-(1-JAW[0])*max(0,min(1,(1.5-z)/4.5))),ry*(JAW[1] if z<-3 else 1),cy*(1 if z>-6 else .92)) for z,rx,ry,cy in prof]
"""+a,1)
# рельеф: у молодых нет брылей, мешков и носогубки
a="def relief(x,z):\n u=abs(x)"
src=src.replace(a,"""RK={'max':[1,1,.9,.45,.9,1,.8,1,1,1,.3,.6,.7,1],'yulia':[.9,.5,.7,.35,.8,.75,1.15,.8,.75,.8,.15,.4,.6,1],'lesha':[.8,.45,.6,.3,.9,.7,.9,.6,.65,.7,.1,.3,1.6,.7]}.get(CH,[1]*14)
def relief(x,z):
 u=abs(x);K=RK""",1)
old=src[src.index(" return (1.13*G((u-3.42)/2.0)"):src.index("def fy(x,z):")]
o2=old.rstrip();o2=o2[:-1] if o2.endswith(")") else o2;terms=o2.replace(" return (","",1).split("\n")
terms=[t.strip() for t in terms if t.strip()]
new=" return ("+"\n ".join(("+" if i and not t.startswith(("-","+")) else "")+t[0]+"K[%d]*"%i+t[1:] if t[0] in "+-" else "K[%d]*"%i+t for i,t in enumerate(terms))+")\n"
assert len(terms)==14,len(terms)
src=src.replace(old,new)
# морщины только у шефа
for nm in ["  trace('smile line'","  trace('Jowl'","  trace('Eye bag'","  trace('Glabella'"]:
    assert nm in src,nm
    i=src.index(nm);j=src.index("\n",i)
    line=src[i:j];src=src[:i]+line.replace(nm.lstrip(),"if not YOUNG:"+nm.lstrip(),1)+src[j:]
src=src.replace("for j in range(3):trace('Expression'","for j in range(0 if YOUNG else 3):trace('Expression'")
src=src.replace("for i in range(sel(4,2,1)):\n trace('Forehead'","for i in range(0 if YOUNG else sel(4,2,1)):\n trace('Forehead'")
# глаза: у молодых чуть открытее
src=src.replace("ew=sel(1.63,1.66,1.26);ec=sel(3.43,3.49,3.28);eh=sel(.43,.48,.72)","ew=sel(1.63,1.66,1.26);ec=sel(3.43,3.49,3.28);eh=sel(.43,.48,.72)*{'max':1.12,'yulia':1.3,'lesha':1.38}.get(CH,1);ew*={'yulia':1.04,'lesha':.98}.get(CH,1)")
# волосы: у Макса полная стрижка, у Лёши нет (химия)
a="def hairpt(a,v):\n h=sel(11.84,8.12,12.41)-sel(.296,.66,0)*G(a/.37)+sel(.193,.24,0)*sin(a*5+.16)-sel(11.82,7.17,11.67)/(1+exp(-19*(abs(a)-1.088)))-4.5/(1+exp(-9*(abs(a)-1.84)))"
assert a in src
src=src.replace(a,"""HP={'max':(6.6,5.4,.95),'yulia':(7.1,6.4,1.15)}.get(CH)
def hairpt(a,v):
 if HP:h=HP[0]+.25*sin(a*5+.16)-HP[1]/(1+exp(-9*(abs(a)-1.15)))-4.5/(1+exp(-9*(abs(a)-1.84)))
 else:h=sel(11.84,8.12,12.41)-sel(.296,.66,0)*G(a/.37)+sel(.193,.24,0)*sin(a*5+.16)-sel(11.82,7.17,11.67)/(1+exp(-19*(abs(a)-1.088)))-4.5/(1+exp(-9*(abs(a)-1.84)))""")
src=src.replace("return (x*1.026-.42*v+f*sel(.48,.75,1.8),y*1.034-.095*f,z+.125+v*sel(.335,1.32,.19)+f*sel(.21,1.178,.12))",
 "fk=HP[2] if HP else sel(.48,.75,1.8)\n return (x*1.026-.42*v+f*fk,y*1.034-.095*f*(2.5 if HP else 1),z+.125+v*sel(.335,1.32,.19)+f*sel(.21,1.178,.12)*(3 if HP else 1))")
a="grid('Hairline',lambda u,v:hairpt(u*2*pi-pi,v),119,32,hair,head,closed=True)"
assert a in src
src=src.replace(a,"if CH!='lesha':"+a)
src=src.replace(" for j in range(sel(36,21,6)):"," for j in range(0 if CH=='lesha' else sel(36,21,6)):")
src=src.replace("nlocks=sel(39,44,0)","nlocks=0 if CH=='lesha' else sel(39,44,0)")
open('facec.py','w').write(src)
print('facec ok')
# корпус и одежда по персонажу
s=open('suit2.py').read()
a="tor=[(.5,.19,.17)"
i=s.index(a);j=s.index("\n",i)
s=s[:j]+"""
TK={'max':(.86,.8,.92),'yulia':(.8,.78,.86),'lesha':(.62,.6,.7)}.get(os.getenv('CHAR',''))
if TK:tor=[(z,rx*(TK[0] if z<1.1 else TK[2]),ry*TK[1],*rest) for z,rx,ry,*rest in tor]
SC={'max':('20242c','1c2230','3a4050'),'yulia':('4d5634','2a2f22','6b7448'),'lesha':('d8b54a','b6922c','e8cc6a')}.get(os.getenv('CHAR',''))
if SC:color(navy,SC[0]);color(tie,SC[1]);color(lap,SC[2]) if 'lap' in dir() else None
"""+s[j:]
open('suitc.py','w').write(s)
s=open('gesture2.py').read()
s=s.replace("FT=.9","FT={'max':.86,'yulia':.78,'lesha':.74}.get(os.getenv('CHAR',''),.9)")
s=s.replace("hand=joint('R / Offer' if s==-1 else 'L / Rest',s=.01)","hand=joint('R / Offer' if s==-1 else 'L / Rest',s={'max':.0096,'yulia':.0086,'lesha':.0074}.get(os.getenv('CHAR',''),.01))")
open('gesturec.py','w').write(s)
s=open('motion2.py').read().replace("V((s*.19,0,1.03))","V((s*float(os.getenv('SHW','.19')),0,1.03))")
open('motionc.py','w').write(s)
s=open('build2.py').read().replace("'face','suit2'","'facec','suitc'").replace("'gesture2'","'gesturec'").replace("'motion2'","'motionc'")
open('buildc.py','w').write(s)
print('cast files ok')
