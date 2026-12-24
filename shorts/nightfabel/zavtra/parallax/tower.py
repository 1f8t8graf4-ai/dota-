"""Curtain wall, reflected skyline and bronze signage. 4x drawing units."""
from moskva import *
def floor_grid():
    m.begin(2048,3200)
    m.c.scale(2,2)
    R(G(0,1600,'233450','101e37','192a3a'),0,0,1024,1600)
    r=random.Random(44)
    for k in range(14):
        y=k*125
        for j in range(13):
            x=j*80
            hot=r.random()>.68
            R(X(x,x+80,*(['b87751','d59061','714039'] if hot else ['223554','192c46','213453'])),x,y,x+80,y+124)
            if hot:
                glow(x+31,y+36,80,'ffb34f',102)
                for dy in (13,24,32):R('ffe799',x+6,y+dy,x+72,y+dy+1.55)
            if r.random()<.39:
                for n in range(r.randint(7,22)):
                    R('684c4647',x,y+n*4,x+80,y+n*4+1.2)
            for a in range(2):
                u=x+6+34*a
                R('112037',u,y+79,u+28,y+97)
                R('516478',u+8,y+81,u+26,y+87)
                R('142134',u-4,y+91,u+34,y+112)
            R('0c1a2e',x,y+105,x+80,y+126)
            R('39516c',x,y+106,x+80,y+109)
            R('0b172b',x,y,x+5,y+125)
            R('516481',x+4,y,x+5,y+125)
            R('583e6187',x,y,x+80,y+4)
    return skia.Image.fromarray(m.v.C.b,colorType=skia.kRGBA_8888_ColorType)
def show(i,bg,glass):
    t=(i-274)/109
    begin(4)
    R(G(0,960,'31435b','948084','ee9968','554a5d'),0,0,540,960)
    tr(272,470,.84+.20*t+.85*S(t,.77,1),-3+4*t)
    m.c.skew(-.008,.012)
    m.c.drawImageRect(glass,skia.Rect.MakeXYWH(-512,-1090+404*t,1024,1600),skia.SamplingOptions(skia.FilterMode.kLinear))
    for k in range(6):
        x=-143+146*k-68*t;y=64+404*t-(k%4)*125
        E('0b1321',x,y-42,6,6)
        P('0a1121',(x-7,y-35),(x+6,y-35),(x+8,y-7),(x-8,y-7))
    m.c.drawImageRect(bg,skia.Rect.MakeXYWH(-834+102*t,-532+222*t,1402,935),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=.38))
    R(G(-604,537,'77334f70','3c203c56','78051227','34082444'),-550,-604,550,602)
    for k in range(-4,6):
        y=-485+404*t+k*125
        R('940c1629',-528,y,528,y+8)
        R('ab8099ad',-528,y+8,528,y+9.75)
    for k in range(-5,7):
        x=-32+k*80
        R(X(x,x+5,'223c5a','091626','728293'),x,-650,x+6,641)
        R('80c39f88',x,-600,x+.88,610)
    for side in [-1,1]:
        tr(0,0,side,0,1)
        R(X(204,321,'3a484f','968274','263241','111929','364256'),203,-662,331,628)
        for x in [206,216,248,255,269,289]:
            R('0d1729',x,-650,x+3,641)
            R('d6ae81',x+3,-650,x+4.4,641)
        for j in range(5):
            y=-670+j*289+410*t
            R('343745',198,y-31,237,y+19)
            L('ffe8ac',4,(206,y-27),(206,y+18));glow(206,y,98,'ff9448',119)
            glow(206,y,30,'ffd493',130)
        pop()
    pop()
    R(G(0,960,'6a081227','00071735','61061525'),0,0,540,960)
    save(i)
if __name__=='__main__':
    bg=setup();glass=floor_grid()
    nums=list(map(int,sys.argv[1:])) or range(274,384)
    for i in nums:show(i,bg,glass)
