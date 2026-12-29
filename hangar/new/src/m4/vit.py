# Витрина: тележки, на которых оружие стоит у самолёта, и таблички с именем. Пол в нуле, ось оружия на высоте AX.
from g import *; from sys_ import many,rev,T4,bx
CLR.update(cart=(.040,.085,.150),pad=(.018,.018,.020)); RGH.update(cart=.42,pad=.75)
AX=.64
# оружие: (нос по x, y борта, [(x опоры, радиус)], длина)
ROW=dict(w356=(.35,2.55,[(1.42,.1905),(2.95,.1905)],3.88),x25=(.35,3.55,[(1.32,.1380),(2.50,.1380)],3.72),w439=(.35,4.50,[(2.45,.2235),(3.95,.2235)],4.50),w363=(.35,5.45,[(1.50,.2235),(3.05,.2235)],3.60),w366=(.35,6.40,[(.95,.2060),(2.90,.2060)],3.56),w186=(.35,7.35,[(.78,.2415),(1.36,.2415)],2.05),w348=(.35,8.15,[(.68,.0610),(1.24,.0610)],2.10))
def cart(k):
    nx,y0,S,L=ROW[k]; p=k; I=len(OBJ); xa,xb=S[0][0],S[1][0]; w=.30 if S[0][1]>.1 else .22; hb=.135; rt=.017
    for x,r in S:
        for s in(1,-1):   # ложемент: стальная дуга с резиной
            A=np.linspace(math.radians(270+s*9),math.radians(270+s*44),9); f=lambda r0,r1,e:[np.array([(x-e,q*math.cos(a),q*math.sin(a)) for q in(r0,r1)]+[(x+e,q*math.cos(a),q*math.sin(a)) for q in(r1,r0)]) for a in A]
            for r0,r1,e,m in((r+.0005,r+.010,.034,'pad'),(r+.0100,r+.017,.040,'cart')): v,g=tubes(f(r0,r1,e)); add(mesh(v,g,merge=0),p,m,smooth=30)
            a=math.radians(270+s*26); yl=(r+.012)*math.cos(a); zl=(r+.012)*math.sin(a); tube(p,'cart',[(x,yl,zl+.004),(x,yl,-AX+hb)],rt*.9,n=14); cyl(p,'steel',(x,yl,-AX+hb+.030),rt*1.35,.030,'z',n=16)
        tube(p,'cart',[(x,-w,-AX+hb),(x,w,-AX+hb)],rt,n=14); tube(p,'cart',[(x,-(r+.012)*math.sin(math.radians(26)),-AX+hb+.14),(x,(r+.012)*math.sin(math.radians(26)),-AX+hb+.14)],rt*.6,n=10)
    for s in(1,-1):
        tube(p,'cart',[(xa-.10,s*w,-AX+hb),(xb+.10,s*w,-AX+hb)],rt,n=14)
        for x,q in((xa,1),(xb,-1)): r=S[0][1]; yl=s*(r+.012)*math.sin(math.radians(26)); tube(p,'cart',[(x,yl,-(r*.9+.06)),(x+q*min(.34,(xb-xa)*.42),s*w,-AX+hb)],rt*.62,n=10)
        for x in(xa-.07,xb+.07):   # колёсико на вилке
            cyl(p,'steel',(x,s*w,-AX+hb-.022),.020,.022,'z',n=16); [bx(p,'steel',(x-.013+.012,s*w+q*.017-.002,-AX+.040),(x+.013+.012,s*w+q*.017+.002,-AX+hb-.030),.001) for q in(1,-1)]; lathe(p,'pad',[(-.013,.018),(-.013,.043),(-.009,.049),(.009,.049),(.013,.043),(.013,.018)],(0,0,0),n=30,shut=True); OBJ[-1].data.transform(Matrix.Translation((x+.012,s*w,-AX+.049))@Matrix.Rotation(PI/2,4,'Z')); cyl(p,'steel',(x+.012,s*w,-AX+.049),.018,.030,'y',n=16)
    # дышло спереди
    tube(p,'cart',[(xa-.10,-w,-AX+hb),(xa-.10,w,-AX+hb)],rt,n=14); tube(p,'cart',[(xa-.10,0,-AX+hb),(xa-.42,0,-AX+hb+.02),(xa-.62,0,-AX+hb+.20)],rt*.8,n=12,smooth_path=6); tube(p,'pad',[(xa-.62,-.085,-AX+hb+.20),(xa-.62,.085,-AX+hb+.20)],.013,n=12)
    for o in OBJ[I:]: o.data.transform(Matrix.Translation((nx,y0,AX)))
    return
def build():
    for k in ROW: cart(k)
    import json; json.dump({k:[a[0],a[1]] for k,a in ROW.items()},open('out/vit_row.json','w'))
if __name__=='__main__':
    import json,g
    P=json.load(open('out/pal.json'))
    for k in('cart','pad'): P[k]=[*[round(float(q),4) for q in g.CLR[k]],round(float(g.RGH.get(k,.6)),3),round(float(g.MET.get(k,0)),3)]
    json.dump(P,open('out/pal.json','w')); print('палитра',len(P)); print(json.dumps({k:[a[0],a[1]] for k,a in ROW.items()}))
