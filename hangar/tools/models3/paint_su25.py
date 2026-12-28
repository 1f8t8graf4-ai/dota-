n1=fbm(.55,1); n2=fbm(4,11); n3=fbm(24,21,3); say('шум')
paint=ism('paint','steel_p'); up3=NR[:,2]
# камуфляж: зелёный, тёмно-зелёный, песочный; низ серо-голубой
g1,g2,g3,bl=hx('#555c42'),hx('#333a2d'),hx('#8b7858'),hx('#939fa3')
def patch(f,seed,sc): 
    a=fbm(f,seed,2,sc); b=(fbm(3.2,seed+50,2)-.5)*.10; return a+b
c1=patch(.40,131,(1,1,1.3)); c2=patch(.36,171,(1.1,1,1.2)); 
mix(g1,1.*paint); mix(g3,paint*sm(.545,.555,c1)); mix(g2,paint*sm(.535,.545,c2))
wingp=isp('wing','stab','pylons'); fus=~wingp
low=np.where(wingp|isp('brake'),1-sm(-.12,-.02,up3),1-sm(-.50,-.40,up3+(n2-.5)*.10)*1.0); low=np.where(fus&~isp('brake')&~isp('fin'),1-sm(-.31,-.25,z+(n2-.5)*.10+(fbm(.9,7,2)-.5)*.16),low); low[isp('fin')]=0; low[isp('pylons')]=1
mix(bl,paint*low); C*=(1+(n1-.5)*.14+(n2-.5)*.09)[:,None]
mix(hx('#8f9180'),paint*sm(.55,.85,n1)*.10*np.clip(up3,0,1)); RO[:]=.58+(n2-.5)*.20
for k,c,r,me in(('steel','#8b8a86',.36,.95),('rubber','#232326',.86,0),('dark','#191b1b',.5,.15),('glass','#0c1413',.05,.2),('lamp','#cfd4d2',.08,.2),('dielectric','#53584f',.55,0),('duct','#b9bdb8',.45,.1),('hot','#5a4a40',.42,.95),('red','#a01818',.1,0),('green','#0f6a2a',.1,0)):
    m=ism(k); C[m]=hx(c)*(1+(n2[m]-.5)*.2)[:,None]; RO[m]=r+(n3[m]-.5)*.14*(r>.2); ME[m]=me
# побежалость на соплах
m=ism('hot'); q=np.clip((x-11.4)/.55,0,1); mix(hx('#7a6352'),m*sm(.0,.5,q)*.6); mix(hx('#39404f'),m*sm(.45,.62,q)*(1-sm(.70,.85,q))*.55); mix(hx('#231d1a'),m*sm(.75,1,q)*.7); a=np.arctan2(z+.01,np.abs(y)-.81); line(m,np.abs(((a/(2*np.pi)*24)%1)-.5)*.075,.0035,.0016,.45)
stp=ism('steel_p'); mix(hx('#17181a'),stp*.9); RO[stp]=.34; ME[stp]=.8
# --- швы и клёпка
ay=np.abs(y); hull=isp('hull')&paint
FR=(1.62,2.38,3.02,4.46,5.05,5.75,6.55,7.45,8.35,9.25,10.2,11.05,11.9,12.7,13.6,14.45)
for a in FR: line(hull,np.abs(x-a)); rivets(hull,x-a,np.where(ay>.35,z,y),.040)
for h in(.28,-.18): line(hull&(np.abs(NR[:,1])>.55)&(x>1.62)&(x<14.4),np.abs(z-h))
line(hull&(up3<-.6)&(x>1.6),np.abs(ay-.24)); line(hull&(up3>.6)&(x>4.5)&(x<14),np.abs(ay-.17))
for (xa,xb,za,zb) in((1.70,2.28,-.52,-.14),(2.46,2.92,-.60,-.24),(5.15,5.65,.36,.62),(9.35,9.95,.02,.30),(12.0,12.55,.06,.36)):   # лючки
    d=np.maximum(np.maximum(xa-x,x-xb),np.maximum(za-z,z-zb)); line(hull&(np.abs(NR[:,1])>.3),np.abs(d),.002,.0014,.5); rivets(hull&(np.abs(NR[:,1])>.3),d+.030,x+z,.05,.0,.0042)
nac=isp('nacelle')&paint
for a in(5.10,5.95,6.9,7.9,8.9,9.8,10.7): line(nac,np.abs(x-a)); rivets(nac,x-a,np.where(np.abs(up3)<.7,z,y),.040)
for h in(.12,-.30): line(nac&(np.abs(NR[:,1])>.5),np.abs(z-h))
# крыло: предкрылок, закрылки, элерон, поперечные стыки
W=isp('wing')&paint; le=5.82+(ay-1)*.352-np.where(ay>3.62,.10,0); ch=3.48-(ay-1)*.325+np.where(ay>3.62,.10,0); u=(x-le)/ch
for k,w0 in((.115,.0035),(.33,.002),(.56,.002),(.735,.0045)): line(W&(ay>1.02),np.abs(u-k)*ch,w0,.0020,.6)
for k in(.33,.56): rivets(W&(ay>1.02),(u-k)*ch,ay,.045)
for a in(1.55,2.32,3.18,3.62,4.35,5.05,5.75,6.4): line(W&(u>.115)&(u<.735),np.abs(ay-a)); rivets(W&(u>.115)&(u<.735),ay-a,x,.045)
for a in(1.12,3.02,4.78,6.45): line(W&(u>.735),np.abs(ay-a),.004,.002,.65)
for a in(1.9,2.9,4.1,5.2,6.2): line(W&(u<.115),np.abs(ay-a),.003,.002,.6)
st=isp('stab')&paint; sl=12.72+(ay-.1)*.395; sc=2.0-(ay-.1)*.44; line(st,np.abs((x-sl)/sc-.62)*sc,.004,.002,.6); line(st,np.abs((x-sl)/sc-.22)*sc); 
for a in(.75,1.35,1.95): line(st,np.abs(ay-a)); rivets(st,ay-a,x,.045)
fn=isp('fin')&paint; fl=11.75+(z-.95)*.773; fc=2.85-(z-.95)*.739; line(fn&(z>1.0),np.abs((x-fl)/fc-.70)*fc,.0045,.002,.6); line(fn&(z>1.0),np.abs((x-fl)/fc-.30)*fc); line(fn&(z>1.0)&((x-fl)/fc>.70),np.abs(z-2.05),.004,.002,.6)
for a in(1.35,1.85,2.4): line(fn&((x-fl)/fc<.7),np.abs(z-a)); rivets(fn&((x-fl)/fc<.7),z-a,x,.045)
bk=isp('brake')&paint; line(bk,np.abs(x-9.35),.003); line(bk,np.abs(x-10.42),.003); line(bk&(x>9.35)&(x<10.42),np.abs(z-(.44-.047*5.8)),.0035)
cn=isp('canopy')&paint; rivets(cn,x-4.03,y+z,.045,.0,.004); rivets(cn,x-3.33,y+z,.045,.022,.0035)
# --- знаки: звёзды на киле и крыле, номер, трафареты
wear=(1-.35*sm(.58,.8,n3)); fm=isp('fin')&(np.abs(NR[:,1])>.7); 
star(12.72,1.72,.30,x,z,fm,wear); star(7.95,5.05,.42,x,ay,isp('wing')&(np.abs(up3)>.8),wear)
for s,fl_ in((1,False),(-1,True)):
    m=isp('hull')&(y*s>0)&(np.abs(NR[:,1])>.45); text('07',2.06,-.02,.30,x,z,hx('#a3231c'),m*wear,fl_,hx('#dcdad0'))
    text('НЕ СТАНОВИТЬСЯ',7.55,5.65,.030,x,ay,hx('#a3231c'),(isp('wing')&(up3>.8)&(y*s>0))*wear*.9,not fl_)
    text('ОПАСНО',4.95,.10,.055,x,z,hx('#c23a22'),(nac&(y*s>.95))*wear,fl_); text('ГРУНТ',5.62,-.42,.022,x,z,hx('#d8d8cc'),(nac&(y*s>.95))*wear,fl_)
q=isp('nacelle')&(ay>.95)&(np.abs(x-4.72)<.018); mix(hx('#a3231c'),q*.9)
# --- износ
ed=1-edge; chp=sm(.05,.18,ed)*sm(.56,.76,n3)*paint; mix(hx('#6f7461'),chp*.45); mt=sm(.12,.30,ed)*sm(.64,.80,fbm(40,61,2))*paint; mix(hx('#a3a49f'),mt*.75); setv(ME,.85,mt*.75); setv(RO,.38,mt*.75)
wk=isp('wing')&(up3>.8)&(ay<2.2)&(u>.1)&(u<.7); mix(hx('#7f8272'),wk*sm(.60,.84,fbm(12,71,3))*.28)                                       # где ходят техники
# потёки по потоку: копоть пушки, масло на гондолах, дым за соплами, грязь снизу
g=(y>0)&(np.abs(y-.215)<.16)&(z<-.45)&(x>2.2)&(x<5.6); mix(hx('#17150f'),g*np.exp(-np.clip(x-2.2,0,9)/1.7)*(.45+.5*n2)*.8)
s1=noise(1,81,np.stack([x*1.2,y*22,z*22],1)); mix(hx('#2a2a22'),paint*sm(.62,.95,s1)*np.where(up3<-.2,.42,.20)); mix(hx('#1d1a15'),nac*sm(9.9,11.3,x)*(.25+.35*n2)); mix(hx('#211d18'),(isp('hull')&(x>11.6)&(z<.25))*sm(.4,.8,n1)*.28)
cv=(1-ao)**1.5; mix(hx('#2c2c24'),cv*.45*paint); setv(RO,.78,cv*.5*paint); C*=(.66+.34*ao)[:,None]
m=ism('duct'); C[m]*=np.clip(1.05-(x[m]-4.65)/2.4,.12,1)[:,None]
finish((4096,2048) if S>=4096 else (S,))
