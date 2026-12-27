# Звуки тренажёра из открытых игр: FlightGear, Warzone 2100, Scorched 3D (GPL-2+), UFO:AI (CC BY-SA 3.0).
# python3 tools/snd_make.py <папка FlightGear f-14b/Sounds> <папка звуков Warzone> <папка sound UFO:AI> <папка wav Scorched3D>
import sys,subprocess,numpy as np,os
from scipy import signal as sg
F,W,U,S=[a.rstrip('/')+'/' for a in sys.argv[1:5]]; SR=44100; O='snd/'; os.makedirs(O,exist_ok=True); rng=np.random.default_rng(5)
def rd(f,sp=1.0):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(b,np.float32).astype(float); x=x-x.mean()
    return x if sp==1 else sg.resample(x,int(len(x)/sp))
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sg.sosfilt(sg.butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sg.sosfilt(sg.butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def mixn(*L):
    n=max(int(t*SR)+len(x) for x,g,t in L); y=np.zeros(n)
    for x,g,t in L: i=int(t*SR); y[i:i+len(x)]+=x*g
    return y
def fade(x,a=.002,b=.3):
    x=x.copy(); n=int(a*SR); m=min(len(x),int(b*SR)); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.6; return x
def comp(x,dr=2.0): x=x/np.abs(x).max(); return np.tanh(x*dr)/np.tanh(dr)
def norm(x,rms,pk=.89): x=x*rms/np.sqrt((x**2).mean()+1e-12); p=np.abs(x).max(); return x if p<pk else np.tanh(x/pk*1.0)*pk
def room(x,t=.9,g=.35): # короткое эхо долины
    n=int(t*SR); h=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6/t); h=filt(h,120,2600); h/=np.sqrt((h**2).sum()); y=np.concatenate([x,np.zeros(n)]); c=sg.fftconvolve(x,h); y[:len(c)]+=g*c; return y
def save(n,x,k=72):
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',f'{k}k',O+n+'.mp3'],input=x.astype(np.float32).tobytes()); print(n,round(len(x)/SR,2),'с',os.path.getsize(O+n+'.mp3')//1024,'КБ')
def loop(x,L,xf=.35): # бесшовная петля длиной L с запасом по 0.12 с по краям
    n=int(L*SR); m=int(xf*SR); a=x[:n+m].copy(); w=np.sin(np.linspace(0,np.pi/2,m)); a[:m]=a[:m]*w+a[n:n+m]*np.cos(np.linspace(0,np.pi/2,m)); a=a[:n]; e=int(.12*SR); return np.concatenate([a[-e:],a,a[:e]])
# двигатель, форсаж, ветер
run=rd(F+'engine-running.wav'); ef=rd(F+'engine-jet-efflux-louder.wav'); wh=rd(F+'jet-whine.wav'); ab=rd(F+'engine-jet-afterburner.wav'); wn=rd(F+'wind.wav'); wn2=rd(F+'wind-noise.wav')
L=2.6; m=int(3*SR); a=filt(np.resize(run,m),40,5200)/run.std(); b=filt(np.resize(ef,m),60,1800)/ef.std(); c=filt(wh[SR*4:SR*4+m],900,7000)/wh.std()
save('jet',norm(loop(a*.8+b*.7+c*.22,L),.16))
save('ab',norm(loop(filt(np.resize(ab,int(4.4*SR)),30,3800),4.0),.2))
save('wind',norm(loop(filt(np.resize(wn/wn.std()+.6*filt(rng.standard_normal(len(wn)),300,3000),m),180,4200),L),.13),64)
# пушки: один выстрел, повторённый с нужным темпом и живым разбросом
sh=rd(W+'smlcan.ogg')[int(.05*SR):int(.30*SR)]; cr=rd(W+'rapdcan.ogg')[:int(.16*SR)]; lo=rd(W+'medcan.ogg')[:int(.22*SR)]
def gun(rate,shot,T=1.2):
    N=round(T*rate); T=N/rate; y=np.zeros(int((T+.5)*SR))
    for r in range(3): # три круга, чтобы петля помнила хвосты
        for i in range(N):
            t=(i+rng.normal(0,.03))/rate; q=sg.resample(shot,int(len(shot)*rng.uniform(.96,1.04)))*rng.uniform(.8,1.1); k=(int(t*SR)+np.arange(len(q)))%int(T*SR); 
            if r==0: np.add.at(y,k,q)
    x=y[:int(T*SR)]; e=int(.12*SR); x=comp(x,1.7); return np.concatenate([x[-e:],x,x[:e]]),T
s1=fade(mixn((sh/np.abs(sh).max(),1,0),(filt(lo,40,260)/np.abs(lo).max(),.9,0),(filt(cr,1500,9000)/np.abs(cr).max(),.6,0)),.0005,.12)
g,T1=gun(25,s1); save('gun1',norm(g,.24)); print('  петля',T1)
s2=fade(mixn((filt(sh,120)/np.abs(sh).max(),.8,0),(filt(cr,900,9000)/np.abs(cr).max(),.9,0),(filt(lo,45,220)/np.abs(lo).max(),.5,0)),.0004,.06)[:int(.075*SR)]
g,T2=gun(65,s2); save('gun2',norm(g,.25)); print('  петля',T2)
save('gunend',norm(fade(room(s1,1.5,.9),.001,1.1),.12))
# пуски
r1=rd(W+'rocket.ogg'); ml=rd(W+'mlaunch.ogg'); rh=rd(U+'weapons/rocket-human.ogg'); la=rd(S+'shoot/launch.wav')
save('rocket',norm(fade(mixn((filt(r1,60)/np.abs(r1).max(),1,0),(rh[:int(1.2*SR)]/np.abs(rh).max(),.45,0)),.001,.5),.2))
save('msl',norm(fade(room(mixn((rh/np.abs(rh).max(),1,.02),(filt(r1,300,7000)/np.abs(r1).max(),.7,0),(filt(la,50,3000)/np.abs(la).max(),.7,.12)),1.0,.25)[:int(3.4*SR)],.001,1.9),.2))
save('sam',norm(fade(filt(room(mixn((rh/np.abs(rh).max(),1,0),(filt(la,50,1500)/np.abs(la).max(),1,.05)),1.4,.6),50,1100)[:int(3*SR)],.02,1.6),.15))
# сброс бомбы: замок и пустота
t=np.arange(int(.5*SR))/SR; cl=sum(np.sin(2*np.pi*f*t+p)*np.exp(-t*d)*g for f,d,g,p in((94,22,1,0),(187,30,.8,1),(431,46,.55,2),(977,70,.35,.5),(2210,120,.2,0)))+filt(rng.standard_normal(len(t)),1200,6000)*np.exp(-t*160)*.5
save('drop',norm(fade(room(cl,.35,.3),.0005,.3),.13))
# взрывы
ge=rd(U+'weapons/explosion-grenade.ogg'); fi=rd(U+'weapons/explosion-fire.ogg'); lr=rd(W+'lrgexpl.ogg'); at=rd(W+'atnkexpl.ogg'); sm=rd(W+'smlexpl.ogg'); ce=rd(U+'geoscape/combat-explosion.ogg'); er=rd(U+'weapons/explosion-rocket.ogg'); fl=rd(W+'flmthrow.ogg'); N=lambda x:x/np.abs(x).max()
hit=lambda x,g=1: mixn((N(filt(rng.standard_normal(int(.05*SR)),900,8000)*np.exp(-np.arange(int(.05*SR))/SR*90)),.5*g,0),(x,1,.002))
save('boom',norm(fade(room(hit(mixn((N(ge),1,0),(N(lr),.8,.01),(N(er),.5,.02))),1.6,.45),.0005,1.8),.24),80)
save('boomt',norm(fade(room(hit(mixn((N(at),1.1,0),(N(fi),.8,.03),(N(lr),.5,.0)),1.4),1.4,.35),.0005,1.6),.24),80)
save('booma',norm(fade(room(hit(mixn((N(sm),1,0),(N(er),.6,0))),1.8,.5)[:int(3.6*SR)],.0005,1.9),.2))
save('boomf',norm(fade(room(filt(mixn((N(ce),1,0),(N(lr),.7,.05)),28,420),2.2,.9)[:int(4.6*SR)],.01,2.4),.2),64)
save('fire',norm(fade(mixn((N(fi),1,0),(N(fl),.8,.15),(N(fl),.6,1.3),(N(filt(fl,60,900)),.5,2.4)),.001,1.8),.2))
# мелочь
st=rd(W+'steam.ogg'); po=rd(S+'shoot/flare.wav')
save('flare',norm(fade(mixn((N(filt(sh,80,2600))[:int(.12*SR)],.8,0),(N(st)[:int(.6*SR)],.6,.01),(N(po)[:int(.5*SR)],.35,.01)),.0005,.45),.13),64)
save('ping',norm(fade(mixn((N(rd(W+'richet1.ogg')),.7,0),(N(sm)[:int(.25*SR)],.8,0)),.0005,.2),.13),64)
print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'КБ всего')
