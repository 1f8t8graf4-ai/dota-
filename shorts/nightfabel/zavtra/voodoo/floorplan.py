"""Original printed club floor plan, for the tabletop prop."""
from PIL import Image, ImageFont, ImageDraw
from pathlib import Path
import math,sys

def make(out):
    w,h=1800,1270
    im=Image.new("RGB",(w,h),"#112f3c")
    d=ImageDraw.Draw(im)
    gold,blue,cream="#ffca7e","#76b1b8","#f3eddc"
    def label(x,y,t,k,c=cream,font="arialbd"):
        d.text((x,y),t,c,ImageFont.truetype(f'C:/Windows/Fonts/{font}.ttf',k),anchor="mm")
    def box(x,y,a,b,c=blue,k=3):
        d.rectangle((x,y,a,b),outline=c,width=k)
    def line(*p,c=blue,k=3):d.line(p,c,width=k)
    for i in range(0,w,30):
        line(i,0,i,h,c='#274953',k=1)
        if i<h:line(0,i,w,i,c='#274953',k=1)
    box(30,30,w-30,h-30,gold,5)
    box(47,47,w-47,h-47,blue,2)
    cx,cy=1140,639
    def arc(r,a=0,b=360,c=blue,k=3):d.arc((cx-r,cy-r,cx+r,cy+r),a,b,c,k)
    def pt(r,j):return (cx+r*math.cos(math.radians(j)),cy+r*math.sin(math.radians(j)))
    for r in [151,169,189,321,334,398,456,497,506]:
        for j in [0,90,180,270]:arc(r,j+6,j+84,gold if r in [151,321,506] else blue,5 if r in [151,321,506] else 3)
    for j in range(0,360,5):
        if j%90<8 or j%90>82: continue
        x,y=pt(366,j)
        d.ellipse((x-11,y-11,x+11,y+11),outline=cream,width=3)
        if j%15==0:line(*pt(397,j),*pt(497,j),c=gold)
        if j%10==0:
            x,y=pt(219,j)
            d.ellipse((x-10,y-10,x+10,y+10),outline=gold,width=4)
    for j in range(0,360,90):
        for i in range(-1,2,2):
            line(*pt(345,j+8*i),*pt(525,j+5.25*i),c=cream,k=5)
        for r in range(355,510,15):line(*pt(r,j-5),*pt(r,j+5))
    label(cx,cy,"БАР",70,gold)
    label(cx,cy+260,"Т А Н Ц П О Л",28)
    label(313,215,"VOODOO",109,gold,"georgiab")
    label(313,312,"M  O  S  C  O  W",41)
    line(78,395,560,395,c=gold)
    label(320,493,"ГЛАВНЫЙ ЗАЛ",47)
    label(320,558,"П Л А Н    /    0 1",30,blue)
    box(92,660,540,799,gold)
    label(316,734,"600 000 $",79,gold)
    for i,s in enumerate(["01     БАРНАЯ СТОЙКА","02     ЛОЖИ БАЛКОНА","03     ГЛАВНЫЙ ВХОД"]):
        d.text((110,876+82*i),s,cream,ImageFont.truetype('C:/Windows/Fonts/arial.ttf',31))
    label(1568,1145,"01   /   2012",35)
    im.save(Path(out)/"club-plan.png")

if __name__=="__main__":make(sys.argv[1])
