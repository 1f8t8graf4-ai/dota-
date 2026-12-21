"""One scale for Blender geometry and projected drawing. All lengths are in metres."""
from math import sin,cos,atan2,pi,hypot
H=1.80
HEAD=.239
SHOULDERS=.486
EYES=1.2
HAND=.19
TOP=.750
PAD=TOP+.005
SHEET=(.210,.297)
FOLDER=(.230,.318)
PAPER=PAD+.008
F=1120
PITCH=.322
D=1.85
HEIGHT=1.56
NEAR=-.825
BACK=-.14
def point(x,y,z):
    d=D+y
    v=HEIGHT-z
    scale=F/(cos(PITCH)*d+sin(PITCH)*v)
    return 270+x*scale,480+(v*cos(PITCH)-d*sin(PITCH))*scale
def pose(b,u):
    return (.016-.037*u,-.375-.068*u,-.085+.051*u) if b else (-.022+.030*u,-.421+.061*u,.077-.055*u)
def paperpoint(b,u,x,y,z=PAPER):
    cx,cy,r=pose(b,u)
    return cx+x*cos(r)-y*sin(r),cy+x*sin(r)+y*cos(r),z
def step(i,b):
    return max(0,min(15,i-(516 if b else 394)))
def ease(k):
    t=k/15
    return t*t*(3-2*t)
def validate():
    assert 7.4<H/HEAD<7.7 and .46<=SHOULDERS<=.5 and .104<HAND/H<.107
    assert (TOP,EYES,SHEET)==(.75,1.20,(.21,.297))
    assert FOLDER[0]<SHOULDERS*.5 and FOLDER[0]>SHEET[0] and FOLDER[1]>SHEET[1]
    eye=point(0,0,EYES)[1]
    assert .50<(point(0,NEAR,TOP)[1]-point(0,0,EYES+.12)[1])/960<.66
    for b in (0,1):
        for k in range(16):
            u=ease(k)
            for x in (-.115,.115):
                for y in (-.159,.159):
                    X,Y,Z=paperpoint(b,u,x,y,PAD)
                    assert abs(X)<.238 and -.635<Y<-.158 and Z==PAD
            for side in (-1,1):
                wrist,tip=hand(b,u,side)
                assert abs(hypot(tip[0]-wrist[0],tip[1]-wrist[1])-HAND)<.00001
                assert abs(tip[2]-PAPER)<1e-5
                assert point(*wrist)[1]>eye
def hand(b,u,side):
    # The leading hand pushes a sheet. The other steadies the lateral edge.
    moving=side==(1 if b else -1)
    tip=paperpoint(b,u,side*(.033 if moving else .065),.003 if moving else .073)
    angle=.835 if moving else .66
    wrist=(tip[0]+side*HAND*cos(angle),tip[1]+HAND*sin(angle),PAD+.019)
    return wrist,tip
if __name__=='__main__':validate()
