"""Mirror A2 performance and an original render of the Drive district."""
import os,sys,math
from pathlib import Path
from math import sin,cos,pi,hypot,atan2,degrees
import numpy as np, cv2 as cv
out=Path(os.environ['PARALLAX'])
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'rush'))
import drive,mirror as m
from mirror import P,L,R,G,X,tr,pop
if os.environ.get('BUREAU'):
    if os.environ.get('REVISION'):
        from gesture import palm
    else:
        from fingers import palm
    out=Path(os.environ.get('REVISION') or os.environ['BUREAU'])
else:
    from reach import palm
base_actor=m.actor
def pose(i,**kw):
    global clock,near
    clock=i
    near=[]
    base_actor(i,**kw)
    # A hand reaching toward the mirror is closer than the jaw.
    for matrix,amount in near:
        m.c.save()
        m.c.setMatrix(matrix)
        palm(amount)
        m.c.restore()
m.actor=pose
mouth=m.ramp
def call(i,keys):
    q=mouth(i,keys)
    if keys[0]==(0,.25):
        return q+.48*m.beat(i,39,3.8)+.17*m.beat(i,13,3)
    return q
m.ramp=call
ease=m.S
def pullback(i,a,b):
    if (a,b)==(6,56):
        return .40*ease(i,3,16)+.60*ease(i,11,56)
    return ease(i,a,b)
m.S=pullback
def arm(side,swing,follow):
    tr(0,0,side,0,1)
    f=(1+side*follow)*.5
    k=side*swing
    x=198-18*k-14*k*k
    y=275-21*k-32*k*k
    wx=158-50*f
    wy=345-194*f
    amp=np.interp(clock,[0,6,11,15,21,24,30,34,39,42,49,58,62],[0,0,.80,.91,.31,.23,.42,.29,1,.85,.04,.89,.73])
    reach=m.S(f,.55,.985)*amp
    if os.environ.get('BUREAU'):
        # Hold the reach as the wrist falls. Avoid snapping all the joints
        # shut in the single frame when the upper arm passes the chest.
        for hand,keys in ((-1,[(8,0),(10,.38),(12,.77),(13,.87),(14,.82),(15,.70),(16,.55),(17,.33),(18,.16),(19,0)]),
                          (1,[(34,0),(35,.17),(36,.36),(37,.56),(38,.77),(39,.95),(40,.94),(41,.80),(42,.62),(43,.43),(44,.23),(45,0)]),
                          (1,[(53,0),(54,.19),(55,.35),(56,.55),(57,.73),(58,.88),(59,.91),(60,.83),(61,.69),(62,.50)])):
            if side==hand and keys[0][0]<=clock<=keys[-1][0]:
                reach=float(np.interp(clock,*zip(*keys)))
    wx+=(14-20*(1-m.S(clock,15,29)))*reach
    wy+=21*reach+130*(1-m.S(clock,5,11))*f
    if os.getenv('REVISION'):
        # Run outside the ribcage and extend towards the car instead of the tie.
        if 19<clock<34 or 45<clock<53:reach=0.0
        wx+=16*f+3*reach
        wy+=15*f-35*reach
        if clock<20:
            wx-=14*reach
    warm=side<0
    edge='e7ab73' if warm else '7ab5d3'
    # Continuous shoulder cap flows into the deltoid and ends inside the near sleeve.
    P(X(139,236,'17273d','293f58','1a2e47','0b1429'),
        (136,100),(196,94,211,118,218,162),(x+34,y-10),
        (x+29,y+33,x-22,y+34,x-34,y),(153,180),(157,137,139,112))
    P('75112033',(154,132),(x-22,y-45),(x+11,y-26),(x-18,y-29),(x-34,y-3))
    L(edge,1.9,(149,100),(195,98,210,119,218,162),(x+33,y-16))
    L('4dabbccc',3,(178,113),(207,123,208,161),(193,139))
    # Foreshortening. Keep the cuff on the wrist and move the near hand in front.
    n=hypot(wx-x,wy-y)
    a=-degrees(atan2(wx-x,wy-y))
    tr(x,y,1,a)
    r=25+5*f
    P(X(-38,38,'0e1a2e','263d57','324e68','0b1930'),(-35,3),(-33,-42,27,-44,35,0),(39,12,r,n),(-r,n),(-37,31))
    L('91839eb3',1.8,(34,1),(32,n-16),(14,n-12))
    P('8810192b',(-35,6),(26,16),(-18,10),(25,33),(-28,17))
    L('894b6479',2,(-26,12),(21,19))
    for j in range(3):
        m.E('0a1121',r-9,n-11-j*9,2.7,3.3)
    tr(0,n,r/30,8*k)
    P(G(-5,12,'748393','fff5d5','9fabb7'),(-28,-3),(28,-3),(27,11),(-26,11))
    tr(0,8,1+(.18 if os.getenv('REVISION') else .12)*reach, -a-8*k + (4+9*reach) * f + 122*(1-m.S(f,.06,.58)))
    if reach>.02:
        near.append((m.c.getTotalMatrix(),reach))
    else:
        palm(reach)
    for _ in range(4):pop()
def save(prefix,i,im):
    assert cv.imwrite(str(out/f'{prefix}{i}.jpg'),im,[1,98])
if __name__=='__main__':
    m.sleeve=arm
    drive.save=save
    nums=list(map(int,sys.argv[2:]))
    if sys.argv[1]=='run':
        drive.reflection(nums or list(range(63)))
    else:
        scene=drive.street.Scene(1080,district=drive)
        for i in nums or range(169,300):
            im=scene.frame(i)
            save('road',i,im)
            if i%10==0:print(i,flush=True)
