"""LCD artwork for the 2012 handset. Run with the same output directory as receiver12.py."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageFont,ImageDraw

out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
W,H=960,1440
y,x=np.mgrid[0:H,0:W].astype('f')
grain=np.random.default_rng(42).normal(0,2,(H,W))
def label(cx,cy,text,size,face='segoeui',color='#eff7ff',anchor='mm'):
    f=ImageFont.truetype(face+'.ttf',size)
    d.text((cx,cy+3),text,'#01050a',font=f,anchor=anchor)
    d.text((cx,cy),text,color,font=f,anchor=anchor)
def panel(rect,rad,stops,outline='#02070e'):
    l,t,r,b=rect
    a=np.linspace(0,1,b-t+1)
    g=np.array([np.interp(a,*zip(*[(u,v[j]) for u,v in stops])) for j in range(3)]).T
    m=Image.new('L',(r-l+1,b-t+1))
    ImageDraw.Draw(m).rounded_rectangle((0,0,r-l,b-t),rad,255)
    im.paste(Image.fromarray(g.astype('uint8')[:,None]).resize(m.size),(l,t),m)
    d.rounded_rectangle(rect,rad,outline=outline,width=3)
def handset(cx,cy):
    d.arc((cx-60,cy-26,cx+60,cy+50),197,343,'white',17)
    for k in (-1,1):
        u=cx+k*45
        d.rounded_rectangle((u-17,cy-7,u+17,cy+16),6,'white')
for end in (False,True):
    v=np.exp(-((x-430)/640)**2-((y-280)/1040)**2)
    a=np.stack([5+v*22,13+v*39,24+v*54],2)
    a+=(grain+np.sin((x+y)*.86)*1.5)[:,:,None]
    im=Image.fromarray(np.uint8(a.clip(0,255)))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,62),'#03070c')
    for j in range(5):d.rectangle((26+j*14,43-j*7,34+j*14,48),'white')
    label(112,29,'МТС  3G',36,'arialbd',anchor='lm')
    label(480,29,'22:47',37,'arialbd')
    label(815,29,'84%',35,'arialbd')
    d.rounded_rectangle((868,16,933,45),5,outline='white',width=3)
    d.rectangle((937,24,941,37),'white')
    d.rectangle((874,22,920,39),'#e1f8ed')
    panel((0,63,959,340),0,[(0,(63,84,108)),(.49,(31,48,68)),(.5,(25,41,60)),(1,(15,27,42))])
    d.line((0,66,W,66),'#98adc2',2)
    d.line((0,342,W,342),'#54697a',2)
    label(480,165,'Вадим',122,'segoeuib')
    label(480,282,'мобильный' if end else 'Вызов…',54,color='#ccd7e4')
    # Conference / call management keys, with drawn pictograms.
    panel((73,444,887,1010),32,[(0,(52,72,93)),(.49,(22,35,51)),(.502,(47,64,81)),(1,(18,29,44))])
    d.rounded_rectangle((77,448,883,1006),29,outline='#53677a',width=2)
    for i,name in enumerate(('Выкл. звук','Клавиши','Динамик','Добавить','Удержать','Контакты')):
        u=209+i%3*271;v=552+i//3*282
        col='#b9ccdc' if end else '#f7fbff'
        label(u,v+102,name,39,'segoeuib',col)
        if i%3:
            d.line((u-136,447,u-136,1007),'#020913',4)
            d.line((u-132,447,u-132,1007),'#516377',2)
        if i==0:
            d.rounded_rectangle((u-18,v-47,u+18,v+14),18,col)
            d.arc((u-33,v-39,u+33,v+30),0,180,col,7)
            d.line((u,v+30,u,v+46),col,7);d.line((u-22,v+46,u+22,v+46),col,7)
        elif i==1:
            for j in range(9):
                a=u+(j%3-1)*34;b=v+(j//3-1)*34
                d.rounded_rectangle((a-11,b-11,a+11,b+11),4,col)
        elif i==2:
            d.polygon([(u-53,v-18),(u-30,v-18),(u-4,v-43),(u-4,v+43),(u-30,v+18),(u-53,v+18)],col)
            for r in (23,40,58):d.arc((u-r,v-r,u+r,v+r),311,49,col,7)
        elif i==3:
            d.line((u-43,v,u+43,v),col,23);d.line((u,v-43,u,v+43),col,23)
        elif i==4:
            for z in (-22,22):d.line((u+z,v-41,u+z,v+41),col,22)
        else:
            d.ellipse((u-23,v-44,u+23,v+5),col)
            d.pieslice((u-48,v+8,u+48,v+75),180,360,col)
    if end:
        im.paste((1,7,17),(0,350,960,1108),Image.new('L',(960,758),196))
        d=ImageDraw.Draw(im)
        panel((0,611,959,854),0,[(0,(22,32,46)),(1,(6,12,22))])
        d.line((0,613,960,613),'#64758b',2)
        label(480,683,'Разговор завершён',72,'segoeuib')
        label(480,786,'00:04',57,'arial',color='#b9ccdf')
    d.line((0,1110,W,1110),'#596777',2)
    panel((52,1175,908,1378),34,[(0,(114,142,171)),(.48,(54,75,97)),(.5,(35,50,69)),(1,(56,77,102))] if end else [(0,(255,116,104)),(.47,(203,38,38)),(.49,(156,13,16)),(1,(207,29,23))])
    d.rounded_rectangle((57,1180,903,1373),30,outline='#ffffff' if not end else '#92a1b4',width=2)
    if not end:handset(225,1275)
    label(480 if end else 548,1266,'Контакты' if end else 'Завершить',82,'segoeuib')
    im.save(out/('ended.png' if end else 'dial.png'))
