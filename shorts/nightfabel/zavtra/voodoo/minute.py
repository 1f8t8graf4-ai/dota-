"""60 s assembly. 30 fps. Use: python minute.py C:/render/Voodoo [review]"""
import cv2 as cv,numpy as np,sys,json,math,os,subprocess
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
import misha as M
import drawing as D
from math import sin,cos,pi
out=Path(sys.argv[1])
root=Path(__file__).resolve().parent
cache=Path(os.environ['TEMP'])/'nfCutB'
os.environ['DUET']=str(cache)
sys.path.insert(0,str(root.parent/'rush'))
import cut
cv.setNumThreads(3)
def step(x,a,b):
    v=max(0,min((x-a)/(b-a),1))
    return v*v*(3-2*v)

@lru_cache(None)
def still(name):
    im=cv.imread(str(out/(name+'.png')))
    assert im is not None,name
    return cv.resize(im,(1080,1920),interpolation=cv.INTER_CUBIC)
def pan(img,zoom=1,x=540,y=960,roll=0):
    a=cv.getRotationMatrix2D((x,y),roll,zoom)
    a[:,2]+=(540-x,960-y)
    return cv.warpAffine(img,a,(1080,1920),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
def caption(img,t,top,bot,y=1360,bottom=cut.warm):
    for j,(s,col) in enumerate([(top,cut.cream),(bot,bottom)]):
        if not s: continue
        sz=86 if top else 112
        layer=cut.label(s,sz,col,'arialbd',6)
        u=step(t,j*2,4+j*2)
        cut.paint(img,layer,y+((j*2-1)*50 if top else 0)+32*(1-u),min(1,905/layer.shape[1])*(.91+.09*u),u,540)
    return img
@lru_cache(None)
def font(size,f='arialbd'):
    return ImageFont.truetype(f+'.ttf',size)
def write(d,p,txt,size,col,face='arialbd',maxw=800):
    while font(size,face).getlength(txt)>maxw:size-=1
    d.text(p,txt,col,anchor='mm',font=font(size,face))
def sheet(kind,t):
    # The ink is projected onto the actual corners of the 3D sheet.
    im=Image.new('RGB',(960,1260),'white')
    d=ImageDraw.Draw(im)
    red='#982335';dark='#172638';gold='#94672d'
    write(d,(480,128),'◆   М Е Г А П О Л И С',35,gold)
    d.line((72,190,887,190),red,5)
    write(d,(480,238),'МОСКВА    /    КРЕДИТНЫЙ ОТДЕЛ    /    2012',24,dark)
    if kind=='club':
        write(d,(480,356),'V O O D O O',94,dark,'georgiab')
        write(d,(480,461),'ВЗНОСЫ УЧРЕДИТЕЛЕЙ',45,gold)
        for j,(name,amt) in enumerate([('МАКС','300 000 $'),('ВАДИМ','300 000 $')]):
            d.line((88,533+151*j,870,533+151*j),dark,2)
            write(d,(230,610+151*j),name,44,dark)
            write(d,(655,610+151*j),amt if not j or t>=11 else '—',64,red)
        d.rectangle((95,857,860,1052),outline=red,width=7)
        write(d,(477,963),'600 000 $' if t>=29 else '300 000 $',107,red)
        write(d,(480,1143),'ДОЛЯ ПАРТНЁРА',32,dark)
    elif kind=='exit':
        write(d,(480,373),'ОТ МАКСА АНДРЕЕВА',39,dark)
        write(d,(480,537),'ЗАЯВЛЕНИЕ',101,red)
        write(d,(480,696),'Прошу уволить меня',55,dark,'georgia')
        write(d,(480,782),'по собственному желанию.',53,dark,'georgia')
        d.line((330,1032,845,1032),dark,3)
        write(d,(581,1081),'Подпись',36,dark,'georgia')
    elif kind=='project':
        write(d,(480,387),'РАЙ МИЛЛИОНЕРОВ',68,dark)
        write(d,(480,503),'ПРОЕКТ ЗАСТРОЙКИ',42,gold)
        d.rectangle((103,638,857,905),outline='#a3a29d',width=3)
        if t>=17:
            d.rectangle((132,682,829,873),outline=red,width=7)
            write(d,(480,786),'НЕ ЗАКАЗАН',83,red)
    else:
        write(d,(480,358),'КРЕДИТНЫЙ ДОГОВОР',72,dark)
        write(d,(480,449),'«РАЙ МИЛЛИОНЕРОВ»',44,gold)
        d.line((78,513,874,513),dark,3)
        write(d,(480,637),'24 000 000 €',109,red)
        write(d,(480,777),'ЗАЛОГ    /    ЗЕМЕЛЬНЫЙ УЧАСТОК',31,dark)
        d.line((78,842,874,842),dark,2)
        write(d,(309,908),'ОТ БАНКА    /    М. АНДРЕЕВ',31,dark)
        d.line((105,1080,645,1080),dark,3)
        u=step(t,3,22)
        pts=[(150,1065),(247,951),(179,1072),(367,970),(260,1052),(349,1017),(326,1059),(396,1020),(418,1053),(455,1024),(470,1048),(608,997),(226,1085)]
        n=int(12*u)
        if n<12:pts=pts[:n+1]+[tuple(a+(b-a)*(u*12-n) for a,b in zip(pts[n],pts[n+1]))]
        d.line(pts,'#1c4191',9,joint='curve')
        if t>24:
            for r in [111,102,73]:d.ellipse((744-r,1016-r,744+r,1016+r),outline=red,width=4)
            write(d,(744,1015),'ОДОБРЕНО',25,red)
            write(d,(744,931),'МСК',16,red)
        if t>50:
            path=[(350+296*cos(k*.04),1031+114*sin(k*.04)) for k in range(1+int(164*step(t,51,69)))]
            d.line(path,red,9)
    return np.asarray(im)[:,:,::-1]
def display(t):
    im=Image.new('RGB',(540,888),'#112338')
    d=ImageDraw.Draw(im)
    for y in range(888):d.line((0,y,540,y),(14+y//39,34+y//31,52+y//27))
    write(d,(267,36),'3G                 22:47                 84%',23,'#f5f4ed')
    d.line((20,67,520,67),'#839eaa',2)
    write(d,(270,181),'Вадим',82,'#fffdfa')
    write(d,(270,273),'мобильный',35,'#ccd5de','arial')
    for j in range(3):
        r=45+((t*3+32*j)%98)
        d.ellipse((270-r,493-r,270+r,493+r),outline='#7aa7b0',width=3)
    d.ellipse((219,442,321,544),fill='#336e74')
    write(d,(270,494),'В',60,'#ffefd2')
    write(d,(270,690),('Разговор завершён' if t>=75 else 'Вызов' + '.'*(1+(t//6)%3)),41,'#f0f3ff','arial')
    d.rounded_rectangle((53,754,487,859),22,'#345e76' if t>=75 else '#ac302d',outline='#e9826f',width=3)
    write(d,(270,806),('Контакты' if t>=75 else 'Завершить'),44,'#ffffff')
    return np.asarray(im)[:,:,::-1]
@lru_cache(None)
def plane(name):
    return np.float32(json.loads((out/(name+'.json')).read_text()))
def mapped(name,im):
    h,w=im.shape[:2]
    A=cv.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),plane(name))
    phone=name=='phone3d'
    img=cv.warpPerspective(im,A,(1080,1920),borderValue=(0,0,0) if phone else (255,255,255))
    if phone:return cv.addWeighted(still(name),1,img,.94,0)
    return cv.multiply(still(name),img,scale=1/255)
@lru_cache(None)
def scene():
    a=still('hall').copy()
    a[:1100]=cv.convertScaleAbs(cv.GaussianBlur(a[:1100],(0,0),2.65),alpha=.74,beta=1)
    return a
def misha(t,returning):
    # Continuous hand pose and head drawing in the lamp's warm light.
    D.start(1080,1920)
    M.shirt();M.sleeve()
    if returning:
        tilt=2-6*step(t,7,23)+3*step(t,23,35)
        gaze=.66-.98*step(t,4,10)
        blink=math.exp(-((t-8)/1.9)**2)
        smile=.11+.51*step(t,20,46)
        rot=-11*step(t,11,30)+10*step(t,30,44)
    else:
        tilt=-6*step(t,11,32)+8*step(t,30,54)
        gaze=-.17+.77*step(t,13,19)-1.0*step(t,45,52)
        blink=math.exp(-((t-21)/2.0)**2)+math.exp(-((t-53)/1.52)**2)
        smile=.9-.86*step(t,21,41)+.89*step(t,51,78)
        rot=-14+14*step(t,8,31)-3.4*step(t,40,47)+3.4*step(t,47,54)
    D.tr(666,859+3*sin(t*.13),tilt);D.tr(-666,-859)
    M.face(gaze,blink,smile);D.pop();D.pop()
    M.hand(rot)
    a=D.surf.makeImageSnapshot().toarray(colorType=D.sk.ColorType.kBGRA_8888_ColorType,alphaType=D.sk.AlphaType.kPremul_AlphaType)
    base=scene().copy()
    m=a[:,:,3]
    sh=cv.resize(m,(270,480))
    sh=cv.GaussianBlur(sh,(13,13),3)
    sh[:260]=0
    sh=cv.resize(sh,(1080,1920))
    base=cv.multiply(base,cv.cvtColor(255-np.roll(sh,(12,10),axis=(0,1))//2,cv.COLOR_GRAY2BGR),scale=1/255)
    im=cv.add(cv.multiply(base,cv.cvtColor(255-m,cv.COLOR_GRAY2BGR),scale=1/255),cv.multiply(a[:,:,:3],(1,.976,.945,1)))
    if returning:
        return pan(im,1.52-.44*step(t,0,40),650-91*step(t,0,40),801+201*step(t,0,40))
    return pan(im,1.035+.16*step(t,0,46)+.21*step(t,54,94),547+63*step(t,0,48),970+119*step(t,49,94))

class Source:
    def __init__(self,path):
        self.cap=cv.VideoCapture(str(root.parent/path))
        assert self.cap.isOpened(),path
        self.last=-1
    def read(self,i):
        if self.last==i:return self.frame.copy()
        if self.last+1!=i:self.cap.set(cv.CAP_PROP_POS_FRAMES,i)
        ok,im=self.cap.read()
        assert ok,i
        self.last=i
        self.frame=cv.resize(im,(1080,1920),interpolation=cv.INTER_CUBIC) if im.shape[1]!=1080 else im
        return self.frame.copy()
drive=Source('rush/Zavtra-Drive.mp4')
full=Source('finale/Zavtra-Full.mp4')
office=Source('optic/NF-Desk.mp4')
vadim=Source('optic/NF-Call.mp4')
def exist(name,backup):
    return still(name if (out/(name+'.png')).exists() else backup)
def bags(i):
    if i<79:
        u=(i-54)/25
        img=pan(exist('money','luggage'),1.3-.22*u,505+35*u,995-90*u,3.8-3.5*u)
    else:
        t=i-99
        n=min(10,max(0,(t-3)/2.6))
        a=int(n)
        img=cv.addWeighted(exist('kick'+str(a),'luggage'),1-n+a,exist('kick'+str(min(a+1,10)),'luggage'),n-a,0)
        img=pan(img,1.18-.13*step(t,0,43),540-40*step(t,3,28)+35*step(t,26,43),983,-1.3+1.6*step(t,5,21))
    # Passing streetlights, subsequent cut to the wet road.
    x=np.arange(1080,dtype=np.float32)
    l=np.exp(-((x-((i-54)*52%1780-320))/238)**2)*.34
    m=np.linspace(.96,.75,1920,dtype=np.float32)[:,None]+l[None,:]
    im=cv.multiply(img,cv.cvtColor(m,cv.COLOR_GRAY2BGR),dtype=cv.CV_8U)
    cut.lines[2]=(54,99,'ТЫ УВОЗИШЬ','ВСЕ ЕГО СБЕРЕЖЕНИЯ.')
    cut.titles(im,i)
    return im

def receiver_frame(index):
    path=out/'receiver12'/f'tel{index:02}.png'
    img=cv.imread(str(path))
    if img is None:raise FileNotFoundError(path)
    return cv.resize(img,(1080,1920),interpolation=cv.INTER_CUBIC)

def raw(i):
    if 54<=i<79 or 99<=i<143:return bags(i)
    if i<274:return drive.read(i)
    if i<579:return full.read(i)
    if i<650:
        t=i-579
        im=office.read(round(77*step(t,-4,76)))
        return caption(im,t,'ШЕФ ПОРУЧАЕТ ТЕБЕ','«РАЙ МИЛЛИОНЕРОВ».',1432)
    if i<714:
        t=i-650
        im=mapped('folder',sheet('loan',min(t,43)))
        zoom=1.09+.35*step(t,2,43)+.052*math.exp(-((t-26)/2.3)**2)
        im=pan(im,zoom,527-60*step(t,7,48),983+101*step(t,0,34),1+5*step(t,0,55))
        return caption(im,t,'ТЫ ВЫДАЁШЬ КРЕДИТ','НА 24 МЛН ЕВРО.',328)
    if i<818:return full.read(i+4-max(0,min(4,(i-714)//9)))
    if i<832:
        return pan(still('salon'),1.06+(i-818)*.029,540,934-(i-818)*9)
    if i<919:
        t=i-832
        img=misha(t,False)
        if i<873:return caption(img,t,'А ЭТО','МИША ВУДУ.',1103)
        return caption(img,t-41,'ЕГО ТОШНИТ','ОТ НОЧНЫХ КЛУБОВ.',1160)
    if i<941:
        return pan(still('glass'),1.17-.16*step(i,917,944),510+30*step(i,919,941),1003)
    if i<1088:return full.read(i)
    if i<1158:
        t=i-1088;u=step(t,-4,67)
        im=pan(still('ledger'),1.09+.61*u,511-121*u,987+112*u,2+5*u)
        return caption(im,t,'ДО ОТКРЫТИЯ МЕСЯЦ.','ПАРТНЁР ЗАБРАЛ ВЗНОС.',303,cut.fever)
    if i<1212:
        t=i-1158
        return caption(misha(t,True),t,'МИША ПРЕДЛАГАЕТ','ТЕБЕ ЕГО ДОЛЮ.',1195)
    if i<1254:
        t=i-1212
        if os.getenv('NF_RECEIVER12'):
            return caption(receiver_frame(t),t,'У ТЕБЯ ЕСТЬ ПОЛОВИНА.','ЗВОНИШЬ ВАДИМУ.',311)
        im=mapped('phone3d',display(t))
        return caption(pan(im,1.04+t*.006,539-t*.9,945,1+t*.055),t,'У ТЕБЯ ЕСТЬ ПОЛОВИНА.','ЗВОНИШЬ ВАДИМУ.',311)
    if i<1366:
        t=i-1254
        im=vadim.read(t)
        if t<66:return caption(im,t,'«МАКС, У МЕНЯ','ВСЕГО ТРИСТА».',1440,cut.aqua)
        return caption(im,t-66,'ОН СКАЗАЛ','«ВСЕГО».',1440,cut.aqua)
    if i<1395:
        t=i-1366
        if os.getenv('NF_RECEIVER12'):
            return caption(receiver_frame(t+42),t,'ЭТО ВСЁ,','ЧТО ОН НАКОПИЛ.',354,cut.fever)
        im=pan(mapped('phone3d',display(t+75)),1.09+.16*step(t,0,31),520,942)
        return caption(im,t,'ЭТО ВСЁ,','ЧТО ОН НАКОПИЛ.',354,cut.fever)
    if i<1440:
        t=i-1395
        im=mapped('folder',sheet('club',t))
        return caption(pan(im,1.13+.34*step(t,0,43),508-t*1.1,980+t*2.7,3+t*.12),t,'А ТЫ УСЛЫШАЛ','ТОЛЬКО «ТРИСТА».',334)
    if i<1487:
        t=i-1440
        im=pan(still('ledger'),1.75-.69*step(t,-5,50),395+135*step(t,0,42),1070-108*step(t,0,44),5-4*step(t,0,47))
        return caption(im,32,'А ТЫ УСЛЫШАЛ','ТОЛЬКО «ТРИСТА».',331)
    if i<1631:return full.read(i+5-min(5,(i-1487)//10))
    if i<1698:
        t=i-1631
        im=mapped('folder',sheet('project',t))
        return caption(pan(im,1.14+.27*step(t,0,60)+.047*math.exp(-((t-17)/2)**2),510,1000,3+t*.095),t,'СТРОИТЬ НИКТО','И НЕ СОБИРАЛСЯ.',325,cut.fever)
    if i<1746:
        t=i-1698
        im=mapped('seal',sheet('loan',47+t))
        return caption(pan(im,1.13+.45*step(t,0,42),495-133*step(t,0,42),1049+t*5,1+5*step(t,0,44)),t,'А ПОД КРЕДИТОМ','ТВОЯ ПОДПИСЬ.',1510,cut.fever)
    if i<1765:return full.read(i+4)
    t=i-1765
    im=mapped('folder',sheet('exit',t))
    return caption(pan(im,1.06+.37*step(t,-4,29),523-32*step(t,0,32),974,1+t*.2),20,'ТЕБЯ УВОЛИЛИ.','ШЕФ ОСТАЛСЯ.',299,cut.fever)

def frame(i):
    im=raw(i)
    # Very short wipes around the entrance, folder change and telephone.
    for at in (54,99,143,579,714,818,832,941,1088,1212,1254,1395,1487,1631,1746):
        d=(i-at+.5)
        if abs(d)>3:continue
        opacity=.38*math.exp(-.62*d*d)
        im=cv.convertScaleAbs(cv.GaussianBlur(im,(0,0),.35+6*opacity),alpha=1-opacity,beta=5)
    return im

def review():
    a=[]
    for i in [3,65,112,210,288,430,516,571,614,649,658,690,746,798,828,834,865,896,917,925,967,1020,1087,1126,1144,1167,1198,1222,1250,1292,1334,1386,1408,1433,1460,1510,1580,1661,1729,1756,1778,1799]:
        im=cv.resize(frame(i),(126,224),interpolation=cv.INTER_AREA)
        cv.putText(im,str(i),(3,17),0,.45,(0,0,0),3,16)
        cv.putText(im,str(i),(3,17),0,.45,(255,255,255),1,16);a.append(im)
    cv.imwrite(str(out/'timeline.jpg'),np.vstack([np.hstack(a[i:i+7]) for i in range(0,len(a),7)]),[1,95])
def foley():
    # Quiet crystal, felt on paper and the last stamp.
    from scipy.io import wavfile
    r,a=wavfile.read(cache/'rushfx.wav')
    assert r==48000
    rng=np.random.default_rng(42)
    for when,hz,length,gain in [(28.79,155,.085,.055),(30.67,1706,.42,.029),(30.728,2187,.31,.017),(30.93,2581,.3,.012),(55.0,98,.24,.14),(57.96,163,.18,.042)]:
        t=np.arange(int(length*r))/r
        wav=(np.sin(2*pi*hz*t)+.25*np.sin(2*pi*hz*1.717*t))*np.exp(-5*t/length)
        if hz<200:wav+=.24*rng.normal(size=len(t))*np.exp(-44*t/length)
        k=round(when*r);a[k:k+len(t)]+=gain*wav[:,None]*[1,.76]
    wavfile.write(out/'fx.wav',r,a)
def render():
    target=out/'Zavtra-Voodoo.mp4'
    foley()
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-r','30','-pix_fmt','bgr24','-i','-', '-i',str(out/'fx.wav'),'-filter_threads','3','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','16','-threads','8','-g','45','-af','loudnorm=I=-23:TP=-3:LRA=14','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(target)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for i in range(1800):
            if i%90==0:print(i,flush=True)
            p.stdin.write(memoryview(frame(i)))
        p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    if 'review' in sys.argv:review()
    else:render()
