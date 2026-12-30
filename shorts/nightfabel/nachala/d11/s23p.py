"""Проба полигона: виды с разных мест."""
from obsch14 import *
import svalka23 as SV
from svalka23 import *
def p1(t):
    SV.init()
    X=Kucha(); SV.vid(X,t); Y=Kucha(); Y.add(SV._S["земля"]).add(SV._S["вещи"])
    if t<1: v=(np.array([0,0.0,2.35]),np.array([0.4,9,2.6]),52.0,0.0)
    elif t<2: v=(np.array([0.75,3.0,1.5]),np.array([0.75,14,3.0]),44.0,0.0)
    else: v=(np.array([0.1,-0.5,2.1]),np.array([0.15,1.2,0.95]),40.0,0.0)
    kino.look(vin=0.24, con=0.12, sat=1.08, bloom=0.24)
    vorony(Y,t,[(-1.9,4.6,float(H(-1.9,4.6))+0.1,40,None)])
    return [Far((SV._S["pl"],X,v,((0.75,20,3),18.0)),soft=0.6,dim=1.0), lambda c,*_: stai(c,t,v), Near((SV._S["pl"],Y,v,((0.3,4,1.0),6.0)),line=0.004,key=901)]
p1.build=SV.init
SHOTS=[(p1,0.0,None)]; DUR=3.0; TITLES=[]
def top(c,t): pass
