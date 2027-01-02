"""рисунок лица (линии, глаза, брови, рот) поверх объёмной головы: координаты тела в покое, вид спереди. python lico.py out.png глаза рот брови"""
import skia,sys,math,numpy as np
X0,X1,Z0,Z1=-.10,.10,1.43,1.69; W=2600; H=int(W*(Z1-Z0)/(X1-X0)); K=W/(X1-X0)
def col(h,a=1.): return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(a*255))
def lico(out,eye=1.,mouth="m",brow=0.,gx=0.,gz=0.):
    s=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(W,H)); c=s.getCanvas(); c.clear(0); p=lambda x,z:((x-X0)*K,(Z1-z)*K)
    F=lambda h,a=1.,bl=0:skia.Paint(Color=col(h,a),AntiAlias=True,Style=skia.Paint.kFill_Style,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl*K) if bl else None)
    def sm(pts,close=True):
        q=[p(*a) for a in pts]; n=len(q); P=skia.Path(); P.moveTo(*q[0]); r=range(n if close else n-1)
        for i in r:
            a,b,d,e=(q[(i-1)%n],q[i],q[(i+1)%n],q[(i+2)%n]) if close else (q[max(i-1,0)],q[i],q[i+1],q[min(i+2,n-1)])
            P.cubicTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        if close: P.close()
        return P
    def shtrih(pts,w,h,a=1.):
        """линия с нажимом: w - толщины в точках (м)"""
        q=np.array(pts,float); t=np.linspace(0,1,len(q)); T=np.linspace(0,1,60); P_=sm(pts,False); m=skia.PathMeasure(P_,False); L=m.getLength(); C=[];
        for u in T: g=m.getPosTan(L*u); C.append((g[0].x(),g[0].y(),g[1].x(),g[1].y()))
        C=np.array(C); ww=np.interp(T,np.linspace(0,1,len(w)),w)*K/2; l=C[:,:2]+np.c_[-C[:,3],C[:,2]]*ww[:,None]; r=C[:,:2]-np.c_[-C[:,3],C[:,2]]*ww[:,None]; P=skia.Path(); P.addPoly([skia.Point(*map(float,x)) for x in np.r_[l,r[::-1]]],True); c.drawPath(P,F(h,a))
    LN="3a1d18"; SK="8c4a3a"
    # тени и складки, одинаковые при любой мимике
    c.drawPath(sm([(-.004,1.592),(-.0015,1.570),(-.0030,1.548),(-.0015,1.5335),(-.016,1.5285),(-.0185,1.5350),(-.0120,1.5440),(-.0085,1.566),(-.0125,1.5835)]),F("b8664f",.50))      # тень от носа
    c.drawPath(sm([(-.0125,1.5290),(0,1.5262),(.0125,1.5290),(.008,1.5222),(-.008,1.5222)]),F("a85a48",.50))
    shtrih([(.0168,1.5362),(.0176,1.5330),(.0160,1.5296)],[.0002,.0009,.0003],SK,.8); shtrih([(-.0172,1.5362),(-.0180,1.5330),(-.0162,1.5296)],[.0002,.0009,.0003],SK,.8)
    for k in(1,-1):
        shtrih([(k*.0035,1.5300),(k*.0075,1.5312),(k*.0115,1.5296)],[.0006,.0020,.0006],LN,.9)
        shtrih([(k*.0195,1.5300),(k*.0262,1.5200),(k*.0300,1.5075)],[.0002,.0008,.0002],SK,.45)               # носогубная
    # глаза
    for k in(1,-1):
        cx=.0332; up=lambda u:1.5738+(.0076*(1-abs(u-.02)**2.6))*eye-.0030*(1-eye); lo=lambda u:1.5738-.0062*(1-abs(u+.05)**2.2)-.0004; U=np.linspace(-1,1,15); xs=lambda u:(cx+.0152*u)*k; dz=lambda u:.0016*u
        if eye>.12:
            E_=sm([(xs(u),up(u)+dz(u)) for u in U]+[(xs(u),lo(u)+dz(u)) for u in U[::-1][1:-1]]); c.drawPath(E_,F("ece4d8")); c.save(); c.clipPath(E_,True)
            ix,iz=p(cx*k+gx,1.5742+gz); R=.0071*K; c.drawCircle(ix,iz,R,F("1b2a33")); c.drawCircle(ix,iz,R*.86,F("4a6f86")); c.drawCircle(ix,iz+R*.25,R*.60,F("6f9db2",.8)); c.drawCircle(ix,iz,R*.44,F("0c0d10"))
            c.drawPath(sm([(xs(u),up(u)+dz(u)+.002) for u in U]+[(xs(u),up(u)+dz(u)-.0021) for u in U[::-1]]),F("2a1820",.42)); c.drawCircle(ix+R*.36,iz-R*.36,R*.22,F("ffffff")); c.restore()
        shtrih([(xs(u),up(u)+dz(u)) for u in np.linspace(-1.0,1.04,9)],[.0006,.0013,.0017,.0018,.0016,.0005],LN)
        shtrih([(xs(u),lo(u)+dz(u)) for u in np.linspace(-.55,.95,7)],[.0002,.0008,.0011,.0005],LN,.75)
        shtrih([(xs(u),up(u)+dz(u)+.0036-.0012*abs(u)) for u in np.linspace(-.9,1.05,8)],[.0002,.0010,.0010,.0002],SK,.85)
        b=brow; c.drawPath(sm([(k*.0125,1.5925-b*.3),(k*.0135,1.5985-b*.2),(k*.0260,1.6010+b*.5),(k*.0400,1.6010+b),(k*.0520,1.5945+b*.8),(k*.0545,1.5915+b*.6),(k*.0400,1.5955+b),(k*.0255,1.5950+b*.5)]),F("6a3f22"))
        for u in np.linspace(.1,.85,7): x=k*(.0125+.040*u); z=np.interp(u,[0,.35,.7,1],[1.5940,1.5960,1.5970,1.5935])+b*u; shtrih([(x,z),(x+k*.0050,z+.0028)],[.0003,.0008,.0002],"3f2414",.8)
    # рот
    mz=1.4965
    if mouth=="m":
        c.drawPath(sm([(-.0225,mz-.0006),(-.010,mz+.0040),(0,mz+.0030),(.010,mz+.0040),(.0225,mz-.0006),(0,mz-.0010)]),F("a9503f",.55)); c.drawPath(sm([(-.0200,mz-.0012),(0,mz-.0016),(.0200,mz-.0012),(.011,mz-.0068),(-.011,mz-.0068)]),F("d07a62",.40))
        shtrih([(-.0215,mz-.0006),(-.0185,mz-.0002),(-.008,mz+.0002),(0,mz-.0008),(.008,mz+.0004),(.0195,mz+.0016),(.0235,mz+.0036)],[.0005,.0016,.0017,.0013,.0017,.0016,.0005],LN)
    else:
        o=dict(a=(.0195,.0120),o=(.0125,.0115),e=(.0225,.0070))[mouth]; w,h=o; M_=sm([(-w,mz),(-w*.55,mz+h*.34),(0,mz+h*.26),(w*.55,mz+h*.34),(w,mz),(w*.6,mz-h*.72),(0,mz-h),(-w*.6,mz-h*.72)])
        c.drawPath(sm([(-w-.0028,mz),(-w*.5,mz+h*.34+.0036),(0,mz+h*.26+.0028),(w*.5,mz+h*.34+.0036),(w+.0028,mz),(w*.6,mz-h*.72-.0045),(0,mz-h-.0050),(-w*.6,mz-h*.72-.0045)]),F("b85f4c",.55))
        c.drawPath(M_,F("3b1013")); c.save(); c.clipPath(M_,True); c.drawPath(sm([(-w*.8,mz+h*.5),(w*.8,mz+h*.5),(w*.72,mz+h*.02),(-w*.72,mz+h*.02)]),F("efe6da")); x,y=p(0,mz-h*1.02); c.drawOval(skia.Rect.MakeXYWH(x-w*.62*K,y-h*.30*K,w*1.24*K,h*.7*K),F("b5484a")); c.restore()
        st=skia.Paint(Color=col(LN),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.0011*K); c.drawPath(M_,st)
    shtrih([(-.0100,mz-.0155),(0,mz-.0172),(.0100,mz-.0155)],[.0002,.0015,.0002],SK,.75); shtrih([(-.0045,1.4600),(0,1.4585),(.0045,1.4600)],[.0002,.0010,.0002],SK,.5)
    s.makeImageSnapshot().save(out,skia.kPNG)
if __name__=="__main__":
    a=sys.argv; lico(a[1],*(float(a[2]) if len(a)>2 else 1.,a[3] if len(a)>3 else "m",float(a[4]) if len(a)>4 else 0.))
