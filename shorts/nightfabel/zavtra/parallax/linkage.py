"""One contact tangent for the convex toe and pivoting pedal. Coordinates in shoe space."""
from ink import *
def linkage(toe):
    rad=radians(toe)
    # Sole from (460,0) to (540,-30), quadratic tangent at u=.80
    u=.8; x=460+80*u;y=-30*u*u
    angle=toe+degrees(atan(-60*u/80))
    hit=(x*cos(rad)-y*sin(rad),x*sin(rad)+y*cos(rad))
    assert 490<x<540 and abs(y+30*((x-460)/80)**2)<1e-5
    pivot=(480,-811)
    tx=hit[0]+sin(radians(angle))*24
    ty=hit[1]-cos(radians(angle))*24
    tr(0,0)
    for w,col in [(38,'060915'),(29,'192332'),(19,'253344'),(2,'8697a8')]:
        L(col,w,pivot,(468,-546,tx+15,ty-56,tx,ty+37))
    pop()
    tr(hit[0]-1.7,hit[1]-1,1,angle)
    rect('080d17',-170,-2,217,73,11)
    rect(G(-1,66,'ffedc8','948777','564f50','877767'),-171,0,215,64,9)
    rect('252329',-168,1,210,61,7,2.4)
    rect(G(1,63,'4b4442','928378','726760'),-164,4,202,55,6)
    for j in range(11):
        a=-156+17.45*j
        rect('262023',a,8,10,46,3)
        rect('100f14',a+.5,9,6.6,43,2)
        L('bcb0a3',1.45,(a+11,11),(a+11,51))
    L('ffe8b3',1.5,(-158,63),(35,63))
    R(G(0,12,'ad160e15','000a0614'),-134,0,39,13)
    for j in range(3):
        L('aa111b26',2,(14-j*32,71),(14-j*32,81))
    pop()
