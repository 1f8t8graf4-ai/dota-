from obsch14 import *
import otdel16 as O6
DUR, TITLES = 6.0, []
k0 = lambda t: O6.stol(t, 0.0, 1.2)
k0.build = O6.init
SHOTS = [(k0, 0.0, None)]
top = lambda c, t: None
