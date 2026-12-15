"""zv1 · звук первой минуты: музыка и шумы GPT (shorts/nightfabel/zavtra/sound.py → mix.wav, время то же, что в монтажном листе)
+ свои шумы на события кадров 23–59 с: бумага, карандаш, печать, телефон, стук в стекло, нырок в ноль и клуб за стеной.
Время событий считается так же, как в zv1/b.js (по словам plan.js).
python3 zv1/mix.py <mix.wav GPT> <выход.wav> [длина, с]"""
import json,os,re,sys
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
here=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(here,'plan.js'),encoding='utf8').read();P=json.loads(s[s.index('=')+1:].strip().rstrip(';'))
S={x['id']:x for x in P['shots']};WD=P['words']
def A(i):return S[i]['a']
def WT(i,pre):
  sh=S[i]
  for w in WD:
    if sh['a']-.05<=w['a']<sh['b'] and re.sub(r'[«»"—]','',w['w'].lower()).startswith(pre):return w['a']
  return sh['a']
src,out=sys.argv[1],sys.argv[2];DUR=float(sys.argv[3]) if len(sys.argv)>3 else P['dur']+.9
sr,M=wavfile.read(src);M=M.astype(np.float32)/32768;n=int(DUR*sr);M=M[:n]
if len(M)<n:M=np.vstack([M,np.zeros((n-len(M),2),np.float32)])
F=np.zeros_like(M);rng=np.random.default_rng(15)
def clock(d):return np.arange(int(sr*d))/sr
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],fs=sr,btype='band',output='sos'),x)
def lp(x,hi):return sosfilt(butter(2,hi,fs=sr,btype='low',output='sos'),x)
def noise(d,lo,hi):x=bp(rng.normal(size=int(sr*d)),lo,hi);return x/(x.std()+1e-9)
def put(at,x,v,pan=0):
  a=int(at*sr)
  if a>=n or a+len(x)<=0:return
  if a<0:x=x[-a:];a=0
  x=x[:n-a].copy();k=min(200,len(x));x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
  F[a:a+len(x),0]+=x*v*np.sqrt(1-pan);F[a:a+len(x),1]+=x*v*np.sqrt(1+pan)
def env(t,atk,dec):return np.minimum(t/atk,1)*np.exp(-t/dec)
def thud(at,v=.5,hz=70):t=clock(.5);put(at,(np.sin(2*np.pi*hz*t*(1+.6*np.exp(-30*t)))+.5*noise(.5,200,1800)*np.exp(-40*t))*env(t,.002,.09),v)
def paper(a,b,v=.12,pan=0):
  d=max(.05,b-a);t=clock(d);x=noise(d,700,6000)*(np.sin(np.pi*t/d)**.8)*(1+.6*np.sin(2*np.pi*13*t));put(a,x,v,pan)
def scribble(a,b,v=.1,soft=False):
  d=max(.05,b-a);t=clock(d);am=np.abs(np.sin(2*np.pi*(7+3*np.sin(t*5))*t))**.6;x=noise(d,1500 if soft else 2200,7000 if soft else 9000)*am*np.minimum(1,t*20)*np.minimum(1,(d-t)*20);put(a,x,v*(.6 if soft else 1),.15)
def click(at,v=.15,hz=2400):t=clock(.05);put(at,np.sin(2*np.pi*hz*t)*env(t,.0005,.006)+noise(.05,2000,8000)*env(t,.0005,.004),v)
def tone(at,d,hz,v,pan=0):t=clock(d);put(at,np.sin(2*np.pi*hz*t)*np.minimum(1,t*80)*np.minimum(1,(d-t)*80),v,pan)
def knock(at,v=.5):
  t=clock(.25);x=(np.sin(2*np.pi*180*t)+.6*np.sin(2*np.pi*420*t)+.8*noise(.25,500,3000)*np.exp(-60*t))*env(t,.001,.04);put(at,x,v,-.1)
def whoosh(a,d,v=.2,up=True):
  t=clock(d);f=np.linspace(300,3000,len(t)) if up else np.linspace(3000,300,len(t));x=noise(d,200,6000);x=x*(np.sin(np.pi*t/d)**1.5);put(a,x,v)
def boom(at,v=.6):t=clock(1.6);put(at,np.tanh(1.6*np.sin(2*np.pi*(38*t+18*(1-np.exp(-6*t))/6)))*env(t,.01,.5),v)
# 23–29 с: перо и посёлок — у GPT уже есть; 29,8 — ресторан: стакан скользит по столу
tz=WT('dinner','тошнит');paper(tz-.1,tz+.45,.08,.2);tone(tz+.5,.25,2100,.025)
# чертёж: падает, хлопок, раскрывается
tr0=A('reveal');whoosh(tr0,.33,.12,False);thud(tr0+.32,.42,85);paper(tr0+.32,tr0+.5,.1);paper(tr0+.55,tr0+1.2,.16,.3)
# бархат въезжает, печать бьёт
tb=A('blueprint');paper(tb+.08,tb+.5,.06,.5);hit=WT('blueprint','японец')-.15;whoosh(hit-.35,.35,.06);thud(hit,.55,110);click(hit+.01,.12,900)
# смета въезжает, визитку уводят, карандаш
paper(A('offer')+.07,A('offer')+.52,.12,-.2);tz=WT('offer','забрал');paper(tz-.15,tz+.35,.1,-.5);scribble(tz+.3,tz+.55,.09)
t6=WT('offer','шестьсот');scribble(t6-.1,A('share')-.25,.11)
ts=A('share');t=clock(.9);put(ts+.35,noise(.9,300,2500)*(np.abs(np.sin(2*np.pi*9*t))**2)*np.sin(np.pi*t/.9),.07,.4);thud(ts+1.25,.12,300)
tv=A('vadcall');scribble(tv+.05,tv+.3,.08);scribble(tv+.3,tv+.8,.1);scribble(tv+.85,tv+1.15,.08);scribble(tv+1.2,tv+1.65,.1)
# телефон: экран, касание, гудки (425 Гц, 1 с / 4 с — как в России)
t0=WT('vadcall','звонишь')-.25;click(t0,.08,1800);click(t0+.3,.12,2600);g=t0+.65
while g<A('answer')-.2:tone(g,min(1,A('answer')-.2-g),425,.06,-.4);g+=5
# стук в стекло — тот самый Вадим (кадры «recall»)
for k in [.35,1.1,1.85]:knock(A('recall')+k,.42)
for k in [.35,1.1,1.85]:put(A('recall')+k-.02,noise(.05,3000,9000)*np.exp(-np.arange(int(.05*sr))/sr*90),.05)
# ответ: соединение, карандаш «Вадим ✓»
click(A('answer'),.1,1200);tw3=WT('answer','триста');scribble(tw3-.1,tw3+.45,.1)
tw=WT('word','всего');scribble(tw-.1,tw+.4,.09,True)
ts=A('sum');scribble(ts+.12,ts+.32,.1);scribble(ts+.38,ts+.62,.08);scribble(ts+.65,ts+1.25,.11);scribble(ts+1.3,ts+1.7,.1)
# нырок в ноль → клуб за стеной → тишина над землёй
td=A('dream');whoosh(td-.55,.6,.22);boom(td,.6)
t=clock(A('land')-td+.4);bt=60/124;kick=np.zeros(len(t))
for j in range(int(len(t)/sr/bt)+1):
  a=int(j*bt*sr);d=clock(.3)[:max(0,len(t)-a)];kick[a:a+len(d)]+=np.sin(2*np.pi*(50*d+40*(1-np.exp(-30*d))/30))*env(d,.002,.11) if len(d) else 0
bass=np.sin(2*np.pi*55*t)*(.5+.5*np.sign(np.sin(2*np.pi*t/bt*2)))*.3
club=lp(kick+bass+.15*noise(len(t)/sr,200,1800),900)*np.minimum(1,t*4)*np.minimum(1,(t[-1]-t+.01)*3);put(td,club,.35)
tl=A('land');t=clock(3.3);put(tl,np.sin(2*np.pi*41*t)*np.sin(np.pi*t/3.3)**2*.7+.2*noise(3.3,60,300)*np.sin(np.pi*t/3.3),.25)
# свести: шумы поверх музыки GPT, мягкий потолок, затухание в конце
mix=M+F;e=np.ones(n);fo=int(.9*sr);e[-fo:]=np.linspace(1,0,fo)**1.5;mix*=e[:,None]
mix=np.tanh(mix*1.15)*.95
wavfile.write(out,sr,(mix*32767).astype(np.int16))
print('готово',out,round(n/sr,2),'с')
