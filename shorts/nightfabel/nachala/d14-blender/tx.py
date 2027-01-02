import sys,os
sys.path[:0]=[os.path.abspath(p) for p in(".","../d5","../d10","../d9","../d7")]
import skia
def sav(f,w,h,fn,k):
    s=skia.Surface(int(w*k),int(h*k)); c=s.getCanvas(); c.clear(0xFFFFFFFF); c.scale(k,k); fn(c); s.makeImageSnapshot().save(f,skia.kPNG); print(f,int(w*k),int(h*k))
O=os.environ["S"]+"/bl/tx/"
import butylka14 as B
sav(O+"etik.png",84,96,B.etik,12); sav(O+"gorlo.png",90,22,B.gorlo,10)
import dengi as D
sav(O+"bill.png",1560,664,D.note,1); sav(O+"stack.png",1560,130,D.stack,1); sav(O+"strap.png",380,664,D.strap,1)
