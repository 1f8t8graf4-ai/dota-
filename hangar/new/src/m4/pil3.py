from g import *
def pilot(q=1.0):
    z=np.load('pilot.npz'); D=dict(suit=('cloth',.115),glove_l=('leather',.16),glove_r=('leather',.16),boot_l=('boot',.12),boot_r=('boot',.12),helmet=('helmet',.09),visor=('visor',.05),mask=('rubber',.17),face=('skin',.12))
    for k,(m,r) in D.items():
        me=bpy.data.meshes.new(k); v,f=z[k+'_v'],z[k+'_f']; me.from_pydata(v.tolist(),[],f.tolist()); o=add(me,'pilot',m,smooth=70,name=k); w=o.modifiers.new('sm','SMOOTH'); w.factor=.5; w.iterations=2; d=o.modifiers.new('d','DECIMATE'); d.ratio=r*q; bpy.context.view_layer.update(); apply(o)
    # ремни, шланг маски, пряжка
    F=lambda s:[(3.615,s*.085,.455),(3.52,s*.098,.478),(3.425,s*.098,.425),(3.352,s*.085,.31),(3.305,s*.062,.20),(3.262,s*.035,.112)]
    for s in(1,-1): strap(F(s),.042,'webbing'); strap([(3.262,s*.035,.108),(3.255,s*.11,.055),(3.30,s*.178,-.02),(3.36,s*.20,-.09)],.042,'webbing')
    lathe('pilot','steel',[(0,.030),(.010,.032),(.018,.026),(.018,0)],(3.262,0,.108),n=20,rot=(0,math.radians(200),0),bev=.002); box('pilot','red',(3.238,0,.115),(.012,.026,.012),(0,.35,0),bev=.003)
    P=[(3.405,0,.532),(3.375,.012,.49),(3.335,.045,.43),(3.315,.105,.36),(3.345,.165,.29),(3.42,.215,.20),(3.50,.235,.08)]; corr('pilot','rubber',P,.0165)
def strap(P,w,mat,part='pilot',t=.0035,n=10):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*u+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*u*u+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*u**3))
    P=np.array(o+[Q[-2]]); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); c=np.array([3.50,0,.2]); R=[]
    for p,d in zip(P,T): n_=p-c; n_-=d*(n_@d); n_/=np.linalg.norm(n_); s=np.cross(d,n_); R.append(np.array([p+s*w/2,p+s*w/2+n_*t,p-s*w/2+n_*t,p-s*w/2]))
    v,f=tubes(R); return add(mesh(v,f,merge=0),part,mat,smooth=25)
def corr(part,mat,P,r,n=14,per=.009,**k):
    """гофрированный шланг"""
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for u in np.linspace(0,1,24,endpoint=False): o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*u+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*u*u+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*u**3))
    P=np.array(o+[Q[-2]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; m=max(4,int(d[-1]/per))*2; s=np.linspace(0,d[-1],m+1); P=np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1); return tube(part,mat,P,[r*(1 if i%2 else .84) for i in range(m+1)],n=n,smooth=60,**k)
CLR.update(cloth=(.085,.105,.075),boot=(.02,.018,.016),visor=(.015,.02,.018),webbing=(.30,.31,.24)); RGH.update(visor=.06,boot=.45,leather=.55,cloth=.85,webbing=.8)
if __name__=='__main__':
    reset(); pilot(); mats(); print(sum(len(o.data.polygons) for o in OBJ)); import sys
    if 'a' in sys.argv: shot('shots/p_a.png',az=35,el=12,d=2.5,tgt=(3.1,0,.12),res=(900,900),spp=24,lens=60)
    if 'b' in sys.argv: shot('shots/p_b.png',az=88,el=6,d=2.5,tgt=(3.1,0,.12),res=(900,900),spp=24,lens=60)
