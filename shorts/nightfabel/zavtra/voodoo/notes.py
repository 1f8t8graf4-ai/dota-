"""Draw an invented, illustrated dollar for the luggage shot."""
from pathlib import Path
import math as m
import sys
from PIL import Image, ImageDraw, ImageFont

def make(out):
    out.mkdir(parents=True, exist_ok=True)
    cream, ink, blue, mint, gold = '#f7efd1','#102f3a','#267173','#a9ceac','#d89240'
    im = Image.new('RGB',(1400,640),cream)
    d = ImageDraw.Draw(im)
    def label(x,y,t,size,c):
        if t=='★':
            d.polygon([(x+(.72 if j%2==0 else .31)*size*m.sin(j*m.pi/5),
                        y-(.72 if j%2==0 else .31)*size*m.cos(j*m.pi/5)) for j in range(10)],c)
        else:
            d.text((x,y),t,c,font=ImageFont.truetype('georgiab.ttf',size),anchor='mm')
    def flower(x,y,a,b,n):
        for j in range(13):
            pts=[]
            for i in range(721):
                t=m.pi*i/360
                f=.83+.096*m.cos(t*n+j*.42)+.074*m.sin(t*7-j*.4)
                pts.append((x+a*f*m.cos(t),y+b*f*m.sin(t)))
            d.line(pts,blue,2)
    d.rectangle((31,31,1369,609),mint,ink,11)
    for i in range(75):
        d.line([(x,66+i*7+18*m.sin(x*.026+i*.33)) for x in range(45,1360,4)],cream,2)
    for k in [49,57,79]:
        d.rounded_rectangle((k,k,1400-k,640-k),38,outline=blue,width=4)
    for x in [202,1198]:
        flower(x,320,178,296,23)
        for y in [122,513]:
            d.rounded_rectangle((x-124,y-55,x+124,y+56),35,ink,cream,6)
            label(x,y-8,'100',93,cream)
        d.ellipse((x-89,229,x+89,410),cream,ink,7)
        label(x,307,'$',142,blue)
    for x in [435,965]:
        for y in [155,485]:
            flower(x,y,95,79,13)
        d.regular_polygon((x,320,81),8,fill=gold,outline=ink,width=6)
        label(x,317,'★',65,cream)
    flower(700,320,250,284,31)
    d.ellipse((526,77,874,564),ink,cream,10)
    d.ellipse((548,96,852,539),mint,blue,7)
    # Fictional laureate in profile, in broad engraved planes.
    d.polygon([(558,450),(653,392),(647,347),(599,294),(609,182),(691,130),
               (783,178),(778,236),(812,290),(786,299),(782,359),(720,366),
               (726,396),(825,459),(759,516),(673,529),(602,496)],ink)
    d.polygon([(712,176),(770,190),(767,235),(797,281),(771,287),(772,303),
               (749,308),(769,317),(765,340),(705,337),(663,283),(652,244)],cream)
    d.polygon([(774,239),(717,222),(750,250)],ink)
    d.polygon([(696,260),(740,271),(716,320)],blue)
    for j in range(10):
        d.arc((594+j*4,153+j*6,754-j*4,316+j*4),100,278,mint,4)
        d.line((606+j*9,444+j*6,650+j*9,416+j*6),blue,4)
    for y in (71,569):
        d.rounded_rectangle((363,y-32,1037,y+32),22,ink)
        label(700,y-3,'ONE HUNDRED' if y<300 else '•   100   •',46,cream)
    im.save(out/'laureate.png')

if __name__=='__main__':
    make(Path(sys.argv[1]))
