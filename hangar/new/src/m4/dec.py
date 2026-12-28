# Звёзды и номер: тонкие накладки, повторяющие форму машины. Рисунок лежит в своём чётком листе.
import numpy as np, sys, os; from PIL import Image, ImageDraw, ImageFilter, ImageFont
S=2048; Y=(196,158,58); K=(34,34,30)
def star(d,cx,cy,R,layers):
    for k,c in layers: d.polygon([(cx+(R*k if i%2==0 else R*k*.382)*np.sin(i*np.pi/5),cy-(R*k if i%2==0 else R*k*.382)*np.cos(i*np.pi/5)) for i in range(10)],fill=c)
def oct(x0,y0,x1,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
LAB=dict(head=('24Н1','№15023'),ser=('0474715023',),k1=('I КАНАЛ',),k2=('II КАНАЛ',),o1=('ОТСЕК 1',),o2=('ОТСЕК 2',),pusk=('ДО ПУСКА',),wing=('15023',))   # номер условный
def glyphs(s,h):
    """трафарет: узкие буквы с перемычками, строка высотой h"""
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(h*1.37)); C=[]
    for c in s:
        if c==' ': C.append(None); continue
        m=Image.new('L',(int(h*2.4),int(h*2)),0); ImageDraw.Draw(m).text((int(h*.4),int(h*.2)),c,font=f,fill=255); b=m.getbbox(); m=m.crop((b[0],0,b[2],int(h*2))); y0=int(h*.2)+f.getbbox('Н')[1]; m=m.crop((0,y0,m.width,y0+int(h))); w=int(m.width*(.62 if c not in 'I1' else .72)); m=m.resize((max(4,w),int(h)),Image.LANCZOS); q=ImageDraw.Draw(m); g=max(2,int(h*.055))
        if c in '0468ОАДПС9235БК№Н': x=m.width//2 if c not in 'К' else int(m.width*.36); q.rectangle((x-g//2,0,x+g//2,h),fill=0) if c not in 'Н235КС' else (q.rectangle((0,int(h*.46),m.width,int(h*.46)+g),fill=0) if c in 'КС' else q.rectangle((int(m.width*.30),0,int(m.width*.30)+g,h),fill=0))
        C.append(m)
    sp=int(h*.13); W=sum((int(h*.34) if m is None else m.width+sp) for m in C); o=Image.new('L',(W,int(h)),0); x=0
    for m in C:
        if m is None: x+=int(h*.34); continue
        o.paste(m,(x,0)); x+=m.width+sp
    return o.crop((0,0,x-sp,int(h)))
def labels(o,d,Z):
    import json; J={}; x=int(Z*.01); y=int(Z*.515); rh=0; ink=(38,40,42,255)
    def put(n,m):
        nonlocal x,y,rh
        if x+m.width>Z*.99: x=int(Z*.01); y+=rh+int(Z*.012); rh=0
        o.paste(Image.new('RGBA',m.size,ink),(x,y),m); J[n]=[x/Z,y/Z,(x+m.width)/Z,(y+m.height)/Z,m.width/m.height]; x+=m.width+int(Z*.012); rh=max(rh,m.height); assert y+rh<Z,(n,y+rh,Z)
    H=dict(head=.062,ser=.085,k1=.040,k2=.040,o1=.040,o2=.040,pusk=.040,wing=.062)
    for n,L in LAB.items():
        G=[glyphs(s,int(Z*H[n])) for s in L]; w=max(g.width for g in G); gp=int(Z*H[n]*.32); m=Image.new('L',(w,sum(g.height for g in G)+gp*(len(G)-1)),0); yy=0
        for g in G: m.paste(g,((w-g.width)//2,yy)); yy+=g.height+gp
        put(n,m)
    m=Image.new('L',(int(Z*.012),int(Z*.20)),0); q=ImageDraw.Draw(m); [q.rectangle((0,int(m.height*a),m.width,int(m.height*b)),fill=255) for a,b in((0,.20),(.27,.52),(.60,.66),(.73,1))]; put('dash',m); m=Image.new('L',(int(Z*.05),int(Z*.012)),255); put('bar',m)
    json.dump(J,open('out/dec.json','w')); return J
def missile():
    """надписи ракеты: центр x,z, высота строки в метрах, кусок листа"""
    import json; J=json.load(open('out/dec.json')); o=[]
    def a(n,x,z,h,kz=1): u0,v0,u1,v1,k=J[n]; o.append((x,z,h*k,h*kz,(u0,v0,u1,v1)))
    a('head',.455,.0,.105); a('ser',2.17,.0,.066); [a('wing',3.17,s*.180,.030,.72) for s in(1,-1)]; a('k2',.965,.128,.0135,.72); a('k1',.965,-.128,.0135,.72); a('o1',1.405,.052,.0115); a('o2',1.700,.052,.0115); a('pusk',1.290,.026,.0110); a('bar',1.248,.026,.0022)
    for x in(1.150,1.640,2.900,3.055): a('dash',x,.0,.170)
    return o
def sheet():
    q=4; Z=S*q; o=Image.new('RGBA',(Z,Z),(0,0,0,0)); d=ImageDraw.Draw(o); W=(232,230,222,255); R=(168,30,26,255); star(d,Z*.25,Z*.265,Z*.235,((1,R),(.93,W),(.80,R)))
    # цифры с рублеными углами, как писали трафаретом
    def dig(x0,x1,y0,y1,n,g,col):
        w=(x1-x0)*.30; c=(x1-x0)*.26; m=Image.new('L',(Z,Z),0); e=ImageDraw.Draw(m); e.polygon(oct(x0-g,y0-g,x1+g,y1+g,c+g*.4),fill=255); ci=c*.45
        if n==0: e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,y1-w-g,ci),fill=0)
        else: ym=(y0+y1)/2; e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,ym-w/2-g,ci),fill=0); e.polygon(oct(x0+w+g,ym+w/2+g,x1-w-g,y1-w-g,ci),fill=0)
        o.paste(Image.new('RGBA',(Z,Z),col+(255,)),(0,0),m)
    for g,col in((Z*.010,K),(0,Y)): dig(Z*.545,Z*.725,Z*.06,Z*.44,0,g,col); dig(Z*.775,Z*.955,Z*.06,Z*.44,8,g,col)
    J=labels(o,d,Z)
    a=np.array(o.resize((S,S),Image.LANCZOS)); m=a[...,3:]/255.; c=a[...,:3]*m; bl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))); k=bl(m[...,0]*255)/255.; cb=np.stack([bl(c[...,i]) for i in range(3)],-1)/np.maximum(k,1e-3)[...,None]; a[...,:3]=np.where(m>.6,a[...,:3],np.clip(cb,0,255)); a[...,3]=np.clip((a[...,3].astype(float)),0,255)
    Image.fromarray(a).save('site/dec.webp',quality=92,exact=True)
def patches(z,L=None,far=3):
    """сетки накладок: (v,n,uv) треугольниками"""
    from chk import scene; s=scene(z['v']); V=[];N=[];U=[];Q=[]
    L=L or [(12.02,1.78,.80,.80,(.0,.0,.5,.53)),(4.22,-.02,.98,.80,(.52,.03,.98,.47))]   # звезда на киле, номер у кабины: центр x,z и размеры, кусок листа
    for cx,cz,w,h,(u0,v0,u1,v1) in L:
        for sd in(1,-1):
            n=33 if far>1 else int(min(33,max(4,h/.007,w/.02))); a=np.linspace(0,1,n); A,B=np.meshgrid(a,a); x=cx+(A-.5)*w; zz=cz+(.5-B)*h; o=np.stack([x,np.full_like(x,far*sd),zz],-1).reshape(-1,3).astype(np.float32); d=np.tile(np.array([0,-sd,0],np.float32),(len(o),1)); t=s.run(o,d,query='DISTANCE'); r=s.run(o,d); p=o+d*t[:,None]; tri=z['v'][np.maximum(r,0)]; nn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; G=p.reshape(n,n,3); du=np.gradient(G,axis=1); dv=np.gradient(G,axis=0); m=np.cross(du,dv); m/=np.linalg.norm(m,axis=2,keepdims=True)+1e-9; m*=np.sign(m[...,1:2]*sd+1e-9); G=G+m*(.0016 if far>1 else .0007)
            uu=(u0+(u1-u0)*(A if sd==1 else 1-A)); vv=v0+(v1-v0)*B; skip=np.array([str(q).split('.')[0] in('nozzle','apu') for q in z['P']]); bad=(r<0).reshape(n,n)|(skip[z['p'][np.maximum(r,0)]].reshape(n,n) if far<=1 else False)|(np.abs(du[...,1])>.05)|(np.abs(dv[...,1])>.05)
            for i in range(n-1):
                for j in range(n-1):
                    if bad[i:i+2,j:j+2].any(): continue
                    q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; f=[(0,1,2),(0,2,3)]
                    for k in f: k=k if sd==1 else k[::-1]; V.append([G[q[e]] for e in k]); N.append([m[q[e]] for e in k]); U.append([(uu[q[e]],vv[q[e]]) for e in k]); Q.append(z['p'][r.reshape(n,n)[i,j]])
            print('накладка',round(cx,2),sd,'пропущено',int(bad.sum()),'из',n*n)
    return np.array(V,np.float32),np.array(N,np.float32),np.array(U,np.float32),np.array(Q)
if __name__=='__main__': sheet(); print(os.path.getsize('site/dec.webp'))
