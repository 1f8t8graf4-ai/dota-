"""Silhouette-first desk poses, shown from the back of the hand."""
from ink import *
def fountain(px,py,angle):
    tr(px,py,1,angle)
    # Vertical shaft, from capped end to the paper.
    rect(X(-4.3,4.3,'171522','484355','1c1620','070b17'),-4.1,-137,8.2,124,3)
    P(X(-4,4,'a36a2d','ffdb8d','885731'),(-4,-15),(4,-15),(1,-2),(0,0),(-1,-2))
    L('654225',.73,(0,0),(0,-9))
    for y in (-135,-106,-103,-16):
        rect(X(-4,4,'7a4819','fff2b7','b47332'),-4.3,y,8.6,2.1,.7)
    L('e4ac55',1.45,(-3,-130),(-5,-128,-5,-108))
    L('aca799',.91,(1,-130),(1,-107))
    pop()
def write(i,b,wx,wy,tx,ty):
    # The pen rotates around the nib. Wrist follows the folder and the small initial stroke.
    beat=S(i,519,526) if b else S(i,386,395)
    ink=.4+.6*sin(pi*beat)
    dx=beat*13-6;dy=2.2*sin(beat*5*pi)*ink
    tx+=dx;ty+=dy+6
    scale=(tx-wx)/94
    height=.94+.15*((ty-wy)/52-.94)
    # Mark is registered to the moving sheet. The dark dot belongs to the nib contact.
    pts=[]
    for j in range(25):
        v=min(beat,j/24)
        pts.append((tx+13*(v-beat),ty-dy+2.2*sin(v*5*pi)*(.4+.6*sin(pi*v))))
    if beat>.025:L('213958',1.22,*pts)
    E('79302825',tx,ty,2.4,1.1)
    tr(wx,wy,scale,0,height)
    dark='632e2b' if b else '643432'
    main=[(-7,-16),(9,-14,18,-25,30,-25),(45,-27,57,-19,72,1),(75,6,74,16,69,18),(67,26),(53,34),(34,33),(21,30,3,21,-9,16)]
    P(dark,*main,w=2.3);P(G(-26,35,'ffcf92','eb9b6b','b85c46'),*main)
    P('bb6c50',(-5,9),(20,21),(32,30),(19,28),(-7,16))
    P('b45b49',(34,1),(67,5),(75,8),(70,21),(54,22))
    P('ffd797',(1,-14),(13,-14,20,-23,34,-23),(25,-15),(15,-12))
    L('aa6546',1,(21,-13),(29,-16,34,-14))
    # Finger pads visible behind the nib.
    P('b05e45',(55,11),(77,8),(79,12,82,17,77,22),(69,26),(56,21))
    a=-degrees(atan2((tx-wx)-65*scale,ty-wy-5*height))+1.4*sin(beat*pi*2)
    pop()
    fountain(tx,ty,max(-39,min(-26,a)))
    tr(wx,wy,scale,0,height)
    # Bent index wraps over the brass barrel. Contours taper into the back of the hand.
    P(G(-24,17,'ffd497','e89d6d','be6a4d'),(25,-21),(36,-26,45,-23,52,-18),(65,-9),(76,7),(79,14,73,18,68,14),(55,2),(39,-4),(28,0))
    L(dark,1.3,(34,-24),(45,-25,52,-19),(65,-9),(76,7),(79,14,73,18,68,14),(55,2),(43,-3))
    L('ffdfa0',1.9,(32,-22),(42,-23,47,-19),(61,-10))
    for j in range(3):
        x=[69,59,48][j];y=[20,27,30][j]
        xx=[43,34,25][j];yy=[-3,6,14][j]
        P(G(yy,y+6,'f8b17a','e58b60','b96149'),(xx-7,yy+1),(xx+4,yy-3,xx+9,yy),(x,y-4),(x+3,y,x-1,y+5,x-6,y+4),(xx-5,yy+13),(xx-9,yy+7))
        L(dark,1.25,(xx,yy),(xx+5,yy-1,xx+9,yy),(x,y-4),(x+3,y,x-1,y+5,x-6,y+4),(xx-4,yy+12))
        L('ffce8a',1.3,(xx+3,yy+1),(xx+10,yy+3))
    L('8e4835',1,(8,8),(13,15))
    L('833d33',1,(56,-4),(60,-6))
    pop()
def resting(i,b,wx,wy,tx,ty):
    tr(wx,wy,(wx-tx)/98,0,(ty-wy)/48)
    f=sin(i*.18)*1.25
    dark='74372e'
    # Continuous hand. Each negative gap is cut with one contour instead of stacked sausages.
    path=[(6,-18),(-14,-16),(-34,-20,-46,-15),(-66,-6),(-79,4),(-98,28+f),(-102,33+f,-96,38+f,-92,35+f),
          (-72,14),(-56,7),(-75,18),(-98,43),(-101,49,-95,53,-89,48),(-66,26),(-49,18),(-68,31),(-84,50),(-86,56,-79,59,-74,54),
          (-54,36),(-42,30),(-55,40),(-65,54-f),(-67,59-f,-60,62-f,-56,58-f),(-39,44),(-20,35),(-7,24),(7,17)]
    P('ad5f46',(-26,-13),(-50,-18,-83,-9,-87,2),(-92,8,-88,11,-83,9),(-63,3),(-37,5))
    P(dark,*path,w=2.15)
    P(G(-19,61,'ffd399','f4aa72','d77b55','b96146'),*path)
    P('53ffd895',(-3,-14),(-36,-21,-44,-13),(-62,-6),(-74,4),(-54,-4),(-41,-5))
    P('6eaa5039',(6,13),(-15,23),(-31,34),(-40,43),(-18,33),(5,17))
    for x,y in [(-70,9),(-65,22),(-56,31),(-41,40)]:
        L('aa5e42',.97,(x-3,y-2),(x+1,y+1))
        L('fad398',1.15,(x+6,y-5),(x+11,y-7))
    L('b76847',1.05,(-15,4),(-28,-1,-38,3))
    if b:
        P(X(-64,-56,'a05429','ffeaae','a56b26'),(-64,28),(-58,24),(-52,33),(-59,37))
        L('fff1aa',1.2,(-62,28),(-58,33))
    pop()
