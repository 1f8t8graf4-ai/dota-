# Звёзды и номер: тонкие накладки, повторяющие форму машины. Рисунок лежит в своём чётком листе.
import numpy as np, sys, os; from PIL import Image, ImageDraw, ImageFilter, ImageFont
S=1024; Y=(196,158,58); K=(34,34,30)
def star(d,cx,cy,R,layers):
    for k,c in layers: d.polygon([(cx+(R*k if i%2==0 else R*k*.382)*np.sin(i*np.pi/5),cy-(R*k if i%2==0 else R*k*.382)*np.cos(i*np.pi/5)) for i in range(10)],fill=c)
def oct(x0,y0,x1,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
def sheet():
    q=4; Z=S*q; o=Image.new('RGBA',(Z,Z),(0,0,0,0)); d=ImageDraw.Draw(o); W=(232,230,222,255); R=(168,30,26,255); star(d,Z*.25,Z*.265,Z*.235,((1,R),(.93,W),(.80,R)))
    # цифры с рублеными углами, как писали трафаретом
    def dig(x0,x1,y0,y1,n,g,col):
        w=(x1-x0)*.30; c=(x1-x0)*.26; m=Image.new('L',(Z,Z),0); e=ImageDraw.Draw(m); e.polygon(oct(x0-g,y0-g,x1+g,y1+g,c+g*.4),fill=255); ci=c*.45
        if n==0: e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,y1-w-g,ci),fill=0)
        else: ym=(y0+y1)/2; e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,ym-w/2-g,ci),fill=0); e.polygon(oct(x0+w+g,ym+w/2+g,x1-w-g,y1-w-g,ci),fill=0)
        o.paste(Image.new('RGBA',(Z,Z),col+(255,)),(0,0),m)
    for g,col in((Z*.010,K),(0,Y)): dig(Z*.545,Z*.725,Z*.06,Z*.44,0,g,col); dig(Z*.775,Z*.955,Z*.06,Z*.44,8,g,col)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(Z*.12)); m=Image.new('L',(int(Z*.62),int(Z*.16)),0); ImageDraw.Draw(m).text((int(Z*.02),0),'Х-25МЛ',font=f,fill=255); bb=m.getbbox(); m=m.crop(bb).resize((int(Z*.46),int(Z*.10)),Image.LANCZOS); o.paste(Image.new('RGBA',m.size,(38,40,42,255)),(int(Z*.02),int(Z*.62)),m)
    a=np.array(o.resize((S,S),Image.LANCZOS)); m=a[...,3:]/255.; c=a[...,:3]*m; bl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))); k=bl(m[...,0]*255)/255.; cb=np.stack([bl(c[...,i]) for i in range(3)],-1)/np.maximum(k,1e-3)[...,None]; a[...,:3]=np.where(m>.6,a[...,:3],np.clip(cb,0,255)); a[...,3]=np.clip((a[...,3].astype(float)),0,255)
    Image.fromarray(a).save('site/dec.webp',quality=92,exact=True)
def patches(z,L=None,far=3):
    """сетки накладок: (v,n,uv) треугольниками"""
    from chk import scene; s=scene(z['v']); V=[];N=[];U=[]
    L=L or [(12.02,1.78,.80,.80,(.0,.0,.5,.53)),(4.22,-.02,.98,.80,(.52,.03,.98,.47))]   # звезда на киле, номер у кабины: центр x,z и размеры, кусок листа
    for cx,cz,w,h,(u0,v0,u1,v1) in L:
        for sd in(1,-1):
            n=33; a=np.linspace(0,1,n); A,B=np.meshgrid(a,a); x=cx+(A-.5)*w; zz=cz+(.5-B)*h; o=np.stack([x,np.full_like(x,far*sd),zz],-1).reshape(-1,3).astype(np.float32); d=np.tile(np.array([0,-sd,0],np.float32),(len(o),1)); t=s.run(o,d,query='DISTANCE'); r=s.run(o,d); p=o+d*t[:,None]; tri=z['v'][np.maximum(r,0)]; nn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; G=p.reshape(n,n,3); du=np.gradient(G,axis=1); dv=np.gradient(G,axis=0); m=np.cross(du,dv); m/=np.linalg.norm(m,axis=2,keepdims=True)+1e-9; m*=np.sign(m[...,1:2]*sd+1e-9); G=G+m*(.0016 if far>1 else .0007)
            uu=(u0+(u1-u0)*(A if sd==1 else 1-A)); vv=v0+(v1-v0)*B; bad=(r<0).reshape(n,n)|(np.abs(du[...,1])>.05)|(np.abs(dv[...,1])>.05)
            for i in range(n-1):
                for j in range(n-1):
                    if bad[i:i+2,j:j+2].any(): continue
                    q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; f=[(0,1,2),(0,2,3)]
                    for k in f: k=k if sd==1 else k[::-1]; V.append([G[q[e]] for e in k]); N.append([m[q[e]] for e in k]); U.append([(uu[q[e]],vv[q[e]]) for e in k])
            print('накладка',cx,sd,'пропущено',int(bad.sum()))
    return np.array(V,np.float32),np.array(N,np.float32),np.array(U,np.float32)
if __name__=='__main__': sheet(); print(os.path.getsize('site/dec.webp'))
