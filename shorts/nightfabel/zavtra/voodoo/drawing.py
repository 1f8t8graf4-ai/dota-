"""Path drawing shared between the extras and the foreground cast."""
import skia as sk
import numpy as np
import re,sys,math
from pathlib import Path
from PIL import Image
out=Path(sys.argv[1])
def start(w,h,k=1):
    global surf,c
    surf=sk.Surface(w*k,h*k)
    c=surf.getCanvas()
    c.clear(0);c.scale(k,k)
def col(s):return int(s,16)+(0xff000000 if len(s)==6 else 0)
def paint(k,w=0,b=0):
    p=sk.Paint(AntiAlias=True)
    if isinstance(k,str):p.setColor(col(k))
    else:p.setShader(k)
    if w:
        p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
    if b:p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,b))
    return p
def g(x,y,a,b,*ks):return sk.GradientShader.MakeLinear([(x,y),(a,b)],list(map(col,ks)))
def path(s):
    p=sk.Path()
    for op,t in re.findall('([MLCQZ])([^MLCQZ]*)',s):
        v=list(map(float,t.split()))
        if op=='Z':p.close();continue
        n={'M':2,'L':2,'C':6,'Q':4}[op]
        for j in range(0,len(v),n):
            if op=='M' and j:op='L'
            {'M':p.moveTo,'L':p.lineTo,'C':p.cubicTo,'Q':p.quadTo}[op](*v[j:j+n])
    return p
def P(k,s,b=0):c.drawPath(path(s),paint(k,b=b))
def L(k,w,s,b=0):c.drawPath(path(s),paint(k,w,b))
def E(k,x,y,r,h,b=0):c.drawOval(sk.Rect.MakeXYWH(x-r,y-h,r*2,h*2),paint(k,b=b))
def tr(x=0,y=0,a=0,w=1,h=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(w,h)
def clip(s):
    c.save();c.clipPath(path(s),True)
def pop():c.restore()
def image():
    return Image.fromarray(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType))

def guest(i):
    start(212,400,2)
    lady=i in [2,4,5,7,10]
    skin=g(84,26,145,50,'4d2730','a85835','ffc27d')
    hair=['22171d','37221d','5b2b1d','201924','a75e2f'][i%5]
    coat=['101622','3a2634','421629','172333','11555a','a0312e'][i%6]
    P(skin if lady else '1c1a28','M71 184L145 184 132 378 151 397 105 397 99 222 85 384 100 399 57 398Z')
    if lady:P(hair,'M93 8Q53 13 53 131L109 115 119 23')
    P(skin,'M86 34L113 41 119 68 139 77 103 134 63 77 84 60')
    tr(104,31,[12,-4,7,5,-11,2][i%6]);tr(-104,-31)
    P(skin,'M87 49Q64 10 101 7Q132 3 133 26L140 36 134 37 132 50Q132 55 119 54L109 59')
    P(hair,'M81 47Q57 3 94 4Q113 -3 138 8L128 19 112 18 105 37 100 32 91 45')
    if lady:E(hair,73,28,16,24);E('f2cd88',103,44,2,6)
    L('f4bb72',1.8,'M81 12Q96 -1 129 8')
    L('412127',2,'M116 25L130 26M120 30L126 30M126 43L133 42');pop();pop()
    P(coat,'M62 75L83 61 110 86 119 63 145 79 136 148 157 226 55 226 76 149')
    if lady:
        P(skin,'M65 76L74 71Q88 95 120 98L131 71 140 74 119 121')
        L('f8ae64',1.6,'M80 76Q92 95 119 94')
    else:
        P('dfcfb7','M83 61L116 78 120 63 123 67 114 136')
        P('131827','M110 76L122 74 116 84 119 117 113 135 106 88')
        P('393546','M84 60L65 86 82 90 76 99 113 141')
    if lady:P(coat,'M58 171L146 167 151 278 63 286Z')
    if i in (6,7,8):
        P('182431','M58 168Q42 198 82 206L131 213 161 279 175 277 151 186 122 163Z')
        P('1a3033','M19 157Q19 151 27 151L51 151 51 215 137 215 137 237 25 237Z')
        L('79533e',7,'M31 221L27 322M125 221L129 322')
    arm=skin if lady else '212234'
    if i==0:
        arm='ece2ce'
        L(arm,17,'M66 86L50 135 97 158M141 88L153 148 111 157')
        P('171726','M99 77L124 87 124 73 99 88')
    elif i in [3,5,6,9]:
        L(arm,19,'M71 86L87 143 149 108M139 92L136 149')
    elif i in (2,7):
        L(arm,18,'M71 88L72 142 122 185M134 85L145 146 117 181')
    else:
        L(arm,19,'M70 87L59 146 99 172M140 85L157 142 175 103')
        E(skin,177,98,8,11)
        L('ffe8ac',2,'M178 103L178 84M172 104L184 104M163 70Q178 102 192 70Z')
    L('f3b77f',2,'M61 114L60 84 78 67')
    image().save(out/f'guest{i}.png')
if __name__=='__main__':
    for i in range(11):guest(i)
