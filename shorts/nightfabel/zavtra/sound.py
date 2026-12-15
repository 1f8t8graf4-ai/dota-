"""Instrumental & effects. All events follow edit.txt's pre-conform clock."""
import os
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
out=Path(os.environ.get("CACHE","/tmp/zv"))
sr=44100
rng=np.random.default_rng(815)
pi=np.pi
sin=np.sin
D=8/9
M=np.zeros((sr*160,2),np.float32)
F=M.copy()
def clock(s):return np.arange(int(sr*s))/sr
def noise(n,lo,hi):
    x=sosfilt(butter(2,[lo,hi],fs=sr,btype='band',output='sos'),rng.normal(size=n))
    return x/(x.std()+1e-8)
def put(buf,at,s,vol,pan=0,echo=0):
    start=round(at*sr*D)
    if start>=len(buf):return
    s=s[:len(buf)-start].copy()
    if not len(s):return
    s[-min(300,len(s)):]*=np.linspace(1,0,min(300,len(s)))
    buf[start:start+len(s),0]+=s*vol*np.sqrt(1-pan)
    buf[start:start+len(s),1]+=s*vol*np.sqrt(1+pan)
    if echo>.07:put(buf,at+.3333,s,vol*echo,-pan+.1,echo*.71)
def env(t,atk,dec):return np.minimum(t/atk,1)*np.exp(-t/dec)
def note(at,midi,vol,kind,pan=0,dur=1.6):
    t=clock(dur);w=2*pi*440*2**((midi-69)/12)*t
    if kind=='felt':
        y=(sin(w)+.28*sin(w*1.003)+.31*sin(2.003*w)*np.exp(-t*3)+.21*sin(w*3.007)*np.exp(-t*6)+.051*sin(5.2*w)*np.exp(-t*20))*env(t,.007,.65)
    if kind=='sub':
        y=np.tanh(1.3*sin(w)+.37*sin(2*w)+.15*sin(3*w))*env(t,.024,.52)*np.minimum(1,(dur-t)*15)
    if kind=='pad':
        y=(.56*sin(w)+.28*sin(.995*w)+.16*sin(w*2.002)+.13*sin(3.008*w))*np.sin(pi*t/dur)**1.3
    if kind=='bell':
        y=sin(w+1.6*sin(2.003*w)*np.exp(-t*16))*env(t,.004,.215)
    put(M,at,y,vol,pan,.35 if kind in ('felt','bell') else 0)
def kit(at,voice,v,pan=0):
    t=clock(.48)
    if voice=='kick':x=(sin(2*pi*(48*t+2.85*(1-np.exp(-43*t))))+.3*noise(len(t),1500,5400)*np.exp(-160*t))*env(t,.002,.117)
    if voice=='snare':x=(.59*noise(len(t),730,7200)+.7*sin(2*pi*183*t))*env(t,.002,.071)
    if voice=='hat':x=noise(len(t),7080,14100)*env(t,.001,.025)
    put(M,at,x,v,pan)
ch=[(38,[53,57,60,64]),(34,[53,57,62,65]),(41,[53,57,60,67]),(36,[52,55,60,62])]
for j in range(50):
    a=9+j*8/3;root,c=ch[j%4]
    for i,p in enumerate(c):note(a+i*.014,p,.053,'pad',[-.7,.3,-.25,.7][i],3.7)
    for i in [0,3,6,9,10,14]:
        if (j%4==3 and i>10) or (i==10 and j%2):continue
        note(a+i/6,c[[0,2,1,3,1,2,1,3][(i+j)%8]]+(12 if j%4!=3 else 0),.059 if i%2 else .081,'bell' if j%8>=4 else 'felt',.48*sin(i+j))
    if 73<a<85 or 120<a<126:continue
    for i in [0,6,10] if j%2==0 else [0,7,12]:
        note(a+i/6,root-12 if root>37 else root,.18,'sub',0,.52)
        kit(a+i/6,'kick',.31)
    for i in [4,12]:kit(a+i/6,'snare',.099,.02)
    for i in range(0,16,2):kit(a+i/6,'hat',.025 if i%4==0 else .046,.36*sin(i+j))
    if j%2:kit(a+15/6,'hat',.023,-.4)
for a in [1.1,2.4,5.9,7.3]:note(a,38,.22,'sub');note(a,65,.09,'felt',-.22)
for a,p in [(165.5,53),(166,57),(166.9,64),(173.7,62),(176.6,50),(177.2,57),(177.7,60)]:note(a,p,.125,'felt',.35*sin(p),3)
m=np.interp(np.arange(len(M))/sr/D,
 [0,8.95,9,25.1,25.7,28,30,54.7,55,59.8,60,63.4,64,76.8,77.25,85.98,86.25,104,104.37,106,108,121.1,121.25,122.7,122.86,123.4,123.62,125.9,126.25,133.4,133.6,165.4,165.5,178.5,180],
 [1,1,1,1,.21,.23,1,.93,.16,.13,1.08,1.08,.7,.66,0,0,1,1,.04,.05,.97,1,0,0,1,1,0,0,.78,.85,0,0,1,1,0])
M*=m[:,None]
def air(at,d,lo,hi,v,pan=0,shape='soft'):
    t=clock(d*D)
    y=noise(len(t),lo,hi)
    e=np.sin(pi*t/d/D)**1.7 if shape=='soft' else np.minimum(1,t*18)*np.minimum(1,(d*D-t)*17)
    put(F,at,y*e,v,pan)
def tone(at,d,hz,v,pan=0,dec=.31):
    t=clock(d);put(F,at,sin(2*pi*hz*t)*env(t,.004,dec),v,pan)
def hit(at,v=.5,pan=0,hz=93):
    t=clock(.42);x=(sin(2*pi*hz*t)+.43*sin(2*pi*hz*1.72*t)+noise(len(t),240,1600)*.62)*env(t,.002,.052)
    put(F,at,x,v,pan)
def sweep(at,v=.057):
    air(at-.33,.63,120,1100,v,-.28);air(at-.21,.47,1100,5300,v*.42,.4)
def clang(a):
    for i in [684,1207,2436]:tone(a,.91,i,.107,0,.15)
def room(at,d,v):
    for p in [-.76,.76]:
        air(at,d,90,320,v,p,'flat')
        air(at,d,1200,5200,v*.39,p,'flat')
def shower(a,b,v):
    for p in [-.85,.85]:
        air(a,b-a,400,3200,.028*v,p,'flat');air(a,b-a,3100,10300,.015*v,p,'flat')
    for x in rng.uniform(a,b,round(10*(b-a))):
        t=clock(.043);put(F,x,noise(len(t),850,5400)*env(t,.001,.009),rng.uniform(.016,.09)*v,rng.uniform(-.91,.91))
def motor(a):
    t=clock(3.5);z=2*pi*(55*t+15*t*t-21*np.maximum(0,t-1.6))
    put(F,a,(sin(z)+.5*sin(2*z)+.27*sin(4*z)+.25*noise(len(t),70,330))*np.sin(pi*t/3.5),.117)
    air(a+.1,2.8,400,3900,.064,.24)
    for i in range(8):hit(a+.26+i*.29,.11,-.5,115)
for a in [0,133.6,142.53]:
    hit(a+.02,.38,-.16);hit(a+.23,.27,-.23,97);tone(a+.02,.22,533,.072,-.27,.052)
for a,b,v in [(0,9,.94),(51.93,55,.54),(65.9,69.7,.26),(115.4,122.95,.71),(133.4,153.9,.97),(153.9,165.45,.43)]:shower(a,b,v)
for a in [5.82,150.16]:motor(a)
for a in [2.4,5.9,8.95,16.3,18.3,23.6,28,33.5,37.4,40.5,42.9,46.6,48.8,59.9,61.42,63.5,66.3,69.7,75.1,77.3,86.3,95,98,100.5,104.4,106.1,112.2,113.1,114.2,115.4,123.6,126,133.6,140.5,145.8,150.2,165.5]:sweep(a)
for a in [13,13.07,24.8,59.2,59.89,60.68,66.47,73.6,83.8,84.6,85.12,97.96,104.45,127.6,130.23,149.5,165.43]:hit(a,.17)
for a in [13,33.7,37.4,61.5,81.7,95,109.88]:clang(a)
for a in [25.9,26.24,26.6,26.93,27.15]:air(a,.26,1500,7500,.061)
for a in [46.9,70.1,71,71.8,77.67,78.2,79.7,84.6,84.81,85,85.2,85.4,85.7,98.2,128.33,140.95,141.59,148.72,149.19]:air(a,.52,360,3600,.055)
for a in [86.32,86.76,87.2,87.64,88.08,88.52,126.19,126.68,127.17]:hit(a,.147,.05,129)
for a in [89,90.23]:
    for j,p in enumerate([659,831,988,1318]):tone(a+j*.138,.39,p,.095,.15,.13)
for a in [124.06,124.81,125.54]:
    t=clock(.26);put(F,a,sin(2*pi*(690*t+1763*t*t))*env(t,.004,.048),.17,.18);tone(a,.35,307,.13,0,.079)
for a in [107.16,168.3,170.81]:tone(a,1,425,.082,0,5)
for at,d in [(9,15),(33.5,15),(77.1,9.1),(95,11),(123.56,6),(165.5,9.3)]:room(at,d,.013)
tone(172.47,.15,712,.053);hit(172.48,.08)
for name,a in [('score',M),('foley',F),('mix',M+F)]:
    s=np.tanh(a*1.76)*.92
    write(out/(name+'.wav'),sr,(32767*s).astype('int16'))
