"""Final edit, 18 seconds at 30 Hz. No duplicate frames, stills or retimed video."""
from pathlib import Path
import cv2 as cv,numpy as np,os,sys,subprocess
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
from math import *
cv.setNumThreads(3)
out=Path(os.environ['PARALLAX'])
bureau=Path(os.environ['BUREAU']) if os.environ.get('BUREAU') else None
revision=Path(os.environ['REVISION']) if os.environ.get('REVISION') else None
def source(i):
    if revision and (i<54 or 274<=i<420 or i>=481):
        return revision/name(i)
    # Share the approved vehicle, luggage and facade shots with the original 18s edit.
    return (bureau if bureau and (i<54 or i>=384) else out)/name(i)
fonts=Path(__file__).resolve().parents[4]/'tools'/'tt_demo_fonts'
gold=('fff5c3','ffce66','f7aa39')
ivory=('ffffff','fffdf3','f6e8d0')
blue=('feffff','bbf1ff','87d7ff')
def S(t):
    x=min(1,max(0,t))
    return x*x*(3-2*x)
@lru_cache(None)
def label(words,size,colors):
    font=ImageFont.truetype(str(fonts/'Montserrat-700.ttf'),size)
    l,t,r,b=font.getbbox(words)
    pad=24
    w=r-l+2*pad;h=b-t+2*pad
    img=Image.new('RGBA',(w,h))
    dr=ImageDraw.Draw(img)
    x=pad-l;y=pad-t
    depth=10 if size>=115 else 6
    for dy in (depth,0):
        dr.text((x,y+dy),words,font=font,fill='#111424',stroke_width=7,stroke_fill='#0a111d')
    for dy in range(depth,0,-1):
        col='#94522c' if colors==gold else '#425573'
        dr.text((x,y+dy),words,font=font,fill=col,stroke_width=1,stroke_fill=col)
    mask=Image.new('L',(w,h));ImageDraw.Draw(mask).text((x,y),words,font=font,fill=255,stroke_width=1,stroke_fill=255)
    grad=np.array([list(bytes.fromhex(c)) for c in colors],np.uint8)
    strip=cv.resize(grad[:,None,:],(w,h-2*pad),interpolation=cv.INTER_LINEAR)
    img.paste(Image.fromarray(np.pad(strip,((pad,pad),(0,0),(0,0)),mode='edge')),(0,0),mask)
    a=cv.cvtColor(np.array(img),cv.COLOR_RGBA2BGRA)
    if w>962:a=cv.resize(a,(962,round(h*962/w)),interpolation=cv.INTER_AREA)
    return a
def put(im,tile,y,z,alpha):
    if alpha<=0:return
    q=cv.resize(tile,None,fx=z,fy=z,interpolation=cv.INTER_CUBIC)
    h,w=q.shape[:2];x=540-w//2;y=round(y-h*.5)
    assert 20<=x and 0<=y and y+h<=1880
    a=q[:,:,3:].astype('f')*(alpha/255)
    roi=im[y:y+h,x:x+w]
    roi[:]=roi*(1-a)+q[:,:,:3]*a
def titles(im,i):
    if revision and 274<=i<384:
        # Age, position and pay already live in 3D on the glazing.
        if 274<=i<302:
            put(im,label('ТЫ — МАКС АНДРЕЕВ.',76,ivory),1612,1,S((i-273)/4)*S((302-i)/4))
        return
    cues=[
      (0,17,1417,[('МАКС!',141,blue)]),
      (17,54,1435,[('ВАДИМ — ТВОЙ',76,ivory),('ЛУЧШИЙ ДРУГ.',91,gold)]),
      (54,106,1416,[('ТЫ УВОЗИШЬ',77,ivory),('ВСЕ ЕГО ДЕНЬГИ.',86,gold)]),
      (106,143,1425,[('300 000 $',151,gold)]),
      (143,176,1452,[('ТАК ПОЧЕМУ ТЫ',89,ivory)]),
      (176,213,1474,[('ЖМЁШЬ НА ГАЗ?',98,gold)]),
      (213,274,905,[('М О С К В А',102,ivory),('2 0 1 2',75,gold)]),
      (274,309,862,[('ТЫ — МАКС АНДРЕЕВ.',76,ivory),('29 ЛЕТ',150,gold)]),
      (309,344,862,[('ГЛАВА',90,ivory),('КРЕДИТНОГО',104,gold),('ОТДЕЛА',105,gold)]),
      (344,384,867,[('ТВОЙ ДОХОД',77,ivory),('500 000 €',161,gold),('В ГОД',75,ivory)]),
      (384,460,284,[('ИЗ ТВОЕГО КАБИНЕТА',65,ivory),('ВИДНО ПОЛ-МОСКВЫ.',73,gold)]),
      (460,514,284,[('ИЗ КАБИНЕТА ШЕФА —',67,ivory),('ВТОРУЮ ПОЛОВИНУ.',73,gold)]),
      (514,540,284,[('ШЕФ УХОДИТ',71,ivory),('НА ПЕНСИЮ.',84,gold)])]
    lo,hi,y,lines=next(c for c in cues if c[0]<=i<c[1])
    if lo==54:y+=85*S((i-76)/5)
    if lo in (384,460,514):y-=34
    n=i-lo
    big=213<=lo<384
    if big:y+=90*S(n/(hi-lo))
    labels=[label(*l) for l in lines]
    steps=[a.shape[0]-21 for a in labels]
    y-=sum(steps)/2
    for j,(step,t) in enumerate(zip(steps,labels)):
        e=S((n+1-1.6*j)/(6 if big else 4))
        a=e if lo else 1
        if big:a*=S((hi-i)/4)
        z=.945+.055*e if lo else 1+.08*(1-e)
        if big:z+=.016*S(n/(hi-lo))
        put(im,t,y+step/2+(1-e)*(59 if big else 24),z,a)
        y+=step
def name(i):
    if i<54:return 'm%d.jpg'%round(i*62/53)
    if 54<=i<80 or 106<=i<143:return 'case%d.png'%i
    if 143<=i<274:return 'road%d.jpg'%(i+26)
    return 'art%d.jpg'%i
def image(i):
    im=cv.imread(str(source(i)))
    assert im is not None and im.shape==(1920,1080,3),i
    for cut in [54,80,106,143,274,384]:
        d=i+.5-cut
        if abs(d)>2:continue
        w=1 if abs(d)<1 else .27
        if cut in (274,384):
            im=cv.blur(im,(1,int(w*73)))
        else:
            im=cv.blur(im,(int((43 if cut==143 else 19)*w),1))
        im=cv.convertScaleAbs(im,alpha=1-.12*w)
    if revision and 240<=i<274:
        # Drive's accelerating push into the tower before the vertical cut.
        factor=1+.32*S((i-240)/34)**2
        im=cv.warpAffine(im,cv.getRotationMatrix2D((525,530),0,factor),(1080,1920),flags=cv.INTER_CUBIC)
    if not os.getenv('RUSHES'):titles(im,i)
    return im
def encode():
    assert len(set(map(name,range(540))))==540
    assert all(source(i).exists() for i in range(540))
    path=bureau/'Zavtra-Bureau-18.mp4' if bureau else out/'Zavtra-Parallax-18.mp4'
    if revision:path=revision/'Zavtra-Return-18.mp4'
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',str(out/'foley.wav'),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-threads','7','-crf','15','-c:a','aac','-b:a','192k','-movflags','+faststart',str(path)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for i in range(540):
            p.stdin.write(image(i).data)
            if i%60==0:print(i,flush=True)
        p.stdin.close()
        if p.wait():raise RuntimeError('ffmpeg')
if __name__=='__main__':
    if len(sys.argv)>1:
        for i in map(int,sys.argv[1:]):cv.imwrite(str((revision or bureau or out)/f'test{i}.jpg'),image(i))
    else:encode()
