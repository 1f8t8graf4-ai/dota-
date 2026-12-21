"""Two offices share a city. Camera crosses east embankment and the river."""
from ink import *
def building(r,x,y,w,h,near):
    palette=['303347','414459','4f4b60','283246'] if near else ['80737a','776e7a','645e70','8c7880']
    color=r.choice(palette)
    R(color,x,y,x+w,y+h)
    R('4b0d1d39',x+w*.74,y,x+w,y+h)
    R('96ffbe85',x,y,x+2,y+h)
    R('4c1c2435',x-1,y,x+w+1,y+3)
    if r.random()<.54:R(color,x+w*.25,y-6,x+w*.72,y)
    if r.random()<.4:L('72626a',.9,(x+w*.3,y-17),(x+w*.3,y))
    spacing=9 if near else 6
    for j in range(6,int(h)-3,spacing):
        for u in range(4,int(w)-3,spacing):
            hot=r.random()<.24
            if hot:col=r.choice(['eccaa0','e29a5d','fee7b5','b3bbd1'])
            else:col='7d141e39'
            R(col,x+u,y+j,x+u+spacing*.48,y+j+spacing*.46)
        if j%(spacing*5)==6:R('42fdc58e',x,y+j-2,x+w,y+j-1)
def spire(x,y,s,r):
    tr(x,y,s)
    for k in [-1,1]:
        tr(0,0,k,0,1)
        for xx,w,h in [(88,67,86),(60,42,123),(54,26,155),(30,28,186)]:
            building(r,xx,-h,w,h,True)
            R('d79a5e',xx-1,-h-3,xx+w,-h)
            for dx in [0,w-4]:
                R(G(-h,0,'ffc581','745253'),xx+dx,-h,xx+dx+3,0)
        pop()
    for w,h in [(94,204),(72,236),(48,264),(29,289)]:
        building(r,-w/2,-h,w,h,True)
        R('ffbe78',-w/2-3,-h-2,w/2+3,-h+1)
        for a in range(-int(w/2),int(w/2)+1,9):
            R(G(-h,0,'ecae6d','655054'),a,-h,a+2.6,0)
        if w==94:
            for j in range(5):
                yy=-196+39*j
                R('aa402f39',-44,yy+1,45,yy+5)
                for k in range(10):
                    u=-44+k*9
                    R(G(yy,yy+24,'d99b60','584048'),u,yy+3,u+1.6,yy+32)
            for k in range(9):
                u=-42+k*10
                R('9b6b48',u,-48,u+8,-7)
                R('342937',u+1,-42,u+7,-7)
                R('ffbd65',u+1,-43,u+7,-40)
            break
    for w,h,b in [(73,240,204),(46,264,240),(26,287,264),(14,300,287)]:
        R(X(-w/2,w/2,'edb779','8d6951','443b44'),-w/2,-h,w/2,-b)
        for u in range(-int(w/2),int(w/2),7):
            R('ffcf86',u,-h,u+2,-b)
            R('392631',u+2,-h+3,u+5,-b-3)
        R('ffd89b',-w/2-2,-h-2,w/2+2,-h)
    for k in (-1,1):
        for a,b in [(46,204),(80,155),(132,86)]:
            x=a*k
            P('503745',(x-5,-b),(x,-b-30),(x+5,-b))
            L('fbc981',1,(x,-b-31),(x-4,-b))
        glow(54*k,-145,123,'f3973a',66)
        glow(19*k,-50,89,'ffa842',61)
    P('895747',(-5,-300),(0,-357),(5,-300));L('ffeeaf',1.8,(0,-355),(-4,-299))
    P('e3a34f',*[(sin(i*pi/5)*[9,4][i%2],-357-cos(i*pi/5)*[9,4][i%2]) for i in range(10)])
    glow(0,-355,46,'ffcc75',107)
    pop()
def domes(x,y):
    tr(x,y,.73)
    R('73443c',-140,-48,171,1)
    for k in range(-136,170,7):R('884e3a',k,-53,k+4,-46)
    for a,h in [(-123,61),(77,92),(152,63)]:
        R('843e32',a-15,-h,a+15,-10)
        R('f3b583',a-16,-h,a+17,-h+5)
        P('344b4d',(a-17,-h),(a,-h-52),(a+17,-h))
        L('fbc083',2,(a-15,-h),(a,-h-52))
        L('90452d',1,(a,-h-49),(a,-h-65))
        for j in [-9,0,9]:R('352935',a+j-2,-h+8,a+j+2,-h+21)
    for a,h in [(-68,87),(-13,89),(19,96),(-42,129)]:
        R('dfc9ac',a-14,-h,a+14,-45)
        R('b18765',a-14,-h+23,a+14,-h+25)
        for u in (-8,0,8):
            rect('865d47',a+u-2,-h+29,4,19,1.8)
            L('e6b581',1,(a+u-3,-h+29),(a+u-3,-h+52))
        for u in [-7,0,7]:R('745953',a+u,-h+4,a+u+3,-h+18)
        P(X(a-19,a+18,'8b4e22','fff1a8','d2953b','874122'),(a-13,-h),(a-28,-h-25,a-3,-h-25,a,-h-44),(a+4,-h-25,a+28,-h-25,a+13,-h))
        L('ffdb78',1.2,(a,-h-45),(a,-h-57));L('ffdb78',1.3,(a-4,-h-52),(a+4,-h-52))
    pop()
def setup():
    m.begin(3300,2200)
    m.c.scale(2,2);m.c.translate(20,40)
    r=random.Random(222)
    R(G(-50,552,'1d324f','54405c','b05451','ff8945','ffc37e'),-40,-60,1650,1100)
    glow(657,376,416,'ffb454',207)
    glow(617,320,177,'ff9746',162)
    for k in range(45):
        x=r.uniform(0,1600);y=r.uniform(60,347)
        E('16fff2d6',x,y,r.uniform(31,142),r.uniform(1,4))
    for j in range(2):
        x=-30
        while x<1640:
            w=r.uniform(21,59);h=r.uniform(42,112)+j*27
            building(r,x,429+41*j-h,w,h,False)
            x+=w-2
        R(G(245,471,'0054556f','728e7882'),-30,235,1650,480)
    spire(293,508,.98,r);spire(648,492,.84,r)
    for x in [57,118,1232,1316,1400,1494]:
        w=r.randint(52,91);h=r.randint(224,319)
        building(r,x,480-h,w,h,True)
        R(X(x,x+w,'4dffffff','0a79d8ec','66f4bd99'),x,480-h,x+w,480)
        for k in range(5):R('29332f48',x+15*k,480-h,x+15*k+4,470)
    domes(943,487)
    for k in range(3):
        building(random.Random(67+k),1031+66*k,339+20*k,64,151-20*k,True)
    for x in range(-20,1632,64):
        if 530<x<1140 or 190<x<380:continue
        h=r.randint(24,60)
        building(r,x,508-h,62,h,True)
    R(G(370,527,'00dab3b0','5a674a68'),-30,351,1650,527)
    R(G(509,1100,'855c58','393447','1d2537','10172b'),-30,508,1650,1100)
    for x in range(4,1630,19):
        h=r.uniform(25,139)
        for j in range(50):
            y=r.random()**1.7
            E('47ffbe7a' if j%2 else '2dfd864a',x+r.uniform(-4,4),512+h*y,r.uniform(.5,7),r.uniform(.35,1.15))
    for _ in range(4300):
        x=r.uniform(-20,1650);y=r.uniform(511,940)
        hot=abs(x-650)<20+(y-510)*.16 or abs(x-306)<46 or abs(x-960)<61
        col=r.choice(['62ffb462','4dffe0af','42645658']) if hot else r.choice(['3286aecc','30232940','31744747'])
        E(col,x,y,r.uniform(1,12),r.uniform(.43,1.58))
    for x in range(-20,1640,22):
        R('414551',x,484,x+24,507)
        R('272b3b',x,500,x+24,507)
        for j in range(3):E('d4a675',x+7*j,503,1.35,1.3)
        if x%3:
            L('453c41',1.3,(x,487),(x,470));E('ffdda2',x,470,2.4,1.7)
            glow(x,470,16,'ff923a',154)
    for x in range(0,1640,11):
        y=r.uniform(486,488)
        E('1b2931',x,y-8,8,10)
        E('2b2729',x+3,y-14,6,9)
        if x%4==0:
            E('fff4cc',x,y,2,2)
            glow(x,y,14,'ff7e33',205)
    # Embankment and elevated bridge, road lies on the upper edge.
    for x in range(-135,1650,184):
        y=630-.087*x
        tr(x,y,1,-5)
        P(G(20,136,'0b172a','33404c','b19a89'),(-12,10),(19,10),(24,112),(-16,113))
        P('162339',(0,15),(185,15),(185,84),(164,12,23,9,0,82))
        P('222231',(-12,10),(-6,30),(-6,107),(-16,113))
        R('372e40',-20,106,26,114)
        for j in range(12):
            xx=sin(j*3+x)*8
            L('6e0e1b31',2,(-17+xx,116+4*j),(20+xx,116+4*j))
        E('90324154',1,112,30,4)
        pop()
    tr(0,630,1,-5)
    R(G(-6,35,'333043','455267','111f34','101822'),-72,-6,1690,34)
    for y in [4,13,16,27]:
        R('b99c7a',-70,y,1690,y+1.4)
    for x in range(-60,1680,8):R('293444',x,18,x+1.4,28)
    pop()
    return skia.Image.fromarray(cv.GaussianBlur(m.v.C.b,(5,5),.72),colorType=skia.kRGBA_8888_ColorType)
def traffic(x,y,t,k,scale):
    tr(x,y,scale,0 if y<500 else -5)
    for j in range(36 if scale==1 else 60):
        xx=((j*52+2.7*sin(j*114)+k*t*(86 if k>0 else 76))%(1872 if scale==1 else 3120))-145
        if not -80<xx*scale<1660:continue
        tr(xx,0,k,0,1)
        bus=j%13==0
        length=42 if bus else 21
        col=['ae5b37','989caf','253046','403640','343e51','566176'][j%6] if not bus else 'ba593b'
        E('70161a2a',length/2,1,length*.65,2.5)
        rect(col,0,-6 if not bus else -14,length,6 if not bus else 14,1.8)
        if bus:
            for a in range(2,40,6):R('ffe1a0',a,-12,a+4,-7)
        else:
            P(col,(2,-5),(6,-10),(13,-10),(18,-5))
            P('152736',(4,-6),(7,-9),(13,-9),(16,-6))
        L('b3e4ad85',1,(0,-5),(length,-5))
        R('8c0e1a2a',1,-2,length-1,-1)
        if not bus:L('ddc495',.84,(11,-9),(11,-6))
        for a in [4,length-4]:E('131826',a,0,2,2)
        E('ff613b',0,-4,1.7,1.4);E('fff1c8',length,-4,2,1.4)
        glow(length,-4,9,'ffcb65',109)
        L('60ffc478',1.2,(length,-2),(length+8,0))
        pop()
    pop()
def panorama(i,bg,center,z,dy=0):
    t=(i-384)/30
    tr(270,476+dy,z)
    tr(-center,-476)
    m.c.drawImageRect(bg,skia.Rect.MakeXYWH(-20,-40,1650,1100),skia.SamplingOptions(skia.FilterMode.kLinear))
    traffic(0,495,t,1,.6)
    traffic(0,626,t,-1,1)
    traffic(0,640,t,1,1)
    tr(0,630,1,-5)
    for j in range(0,1620,96):
        L('354154',2,(j,17),(j,-24),(j+3,-30,j+13,-30))
        E('ffdf98',j+11,-30,4.7,1.1);glow(j+11,-30,29,'ffac57',162)
    pop()
    # River launch under the bridge, bow wave and broken wake.
    tr(482+t*51,748+3*sin(3*t),.96,-3)
    for j in range(17):
        L('90f9dbac' if j%3 else '88cbdce8',1.4,(-74+j*9,8+sin(j*3+t*8)*3),(-78-j*8,9+j*.63))
    E('63203750',-3,13,80,5)
    P('1e293c',(-76,-10),(84,-10),(61,6),(-70,6))
    P('eee2ce',(-70,-9),(81,-9),(68,-3),(-68,-3))
    rect('d7cabe',-57,-24,108,14,2)
    for j in range(11):R('305071',-53+j*9,-21,-46+j*9,-13)
    R('fff0d6',-18,-34,34,-23);R('3d4a5e',-14,-32,29,-26)
    L('f4dec4',2,(4,-34),(4,-46));L('ffa038',3,(-73,2),(64,2))
    L('f7af5f',1.8,(-66,-6),(65,-6),(81,-9))
    for j in range(20):
        x1=j*6-63
        E('f9c48b',x1,-6,1.4,1.1)
        E('38ffc882',x1,14+4*sin(2*t+j),4,1)
    for j in range(6):L('46dee4ec',1.5,(-70,6+j),(-162-j*15,14+3*j))
    pop()
    for x in range(384,1020,96):
        for j in range(34):
            y=671-x*.087+3.1*j
            xc=x+12*sin(2*t+j*31)+3*cos(4*t+j)
            L('4bc77e4b' if j%2 else '2bffde94',1.8,(xc-6,y),(xc+9,y+.5))
    for k in range(115):
        x=440+k*4.2
        y=529+(k*47%222)
        L('45efbaa1',1,(x+6*sin(3*t+k),y),(x+18+4*cos(2*t+k),y))
    pop();pop()
    for j in range(6):
        x=460-t*98+31*j;y=238-36*sin(.64*j)+4*cos(2*t+j)
        q=6*cos(j+t*8)
        L('87412d3a',1.6,(x-8,y+q),(x-3,y-2,x,y+2),(x+3,y-2,x+8,y+q))
