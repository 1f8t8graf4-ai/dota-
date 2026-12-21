# Shared construction namespace of the luggage scene.
rubber=material('Pebbled buckle','1b2029',.61)
ruby=material('Push button','801e16',.54,grain=710)
def clasp(x,y,z,w,d,h,m,b):
    mat=Euler((-.29,.065,-.29)).to_matrix()
    box(m,Vector((-.254,-.162,.059))+mat@Vector((x,y,z)),(w,d,h),b,(-.29,.065,-.29))
clasp(0,0,0,.053,.058,.081,rubber,.009)
clasp(0,0,.037,.047,.051,.008,black,.003)
clasp(0,-.013,.044,.040,.021,.006,ruby,.0027)
clasp(0,.01,.042,.032,.006,.003,steel,.001)
clasp(0,.01,.044,.03,.003,.003,welt,.001)
for i in [-1,0,1]:clasp(0,-.013+.003*i,.047,.024,.00068,.00065,red,.00022)
line(rubber,[(-.303,-.089,-.018),(-.28,-.124,.016),(-.25,-.174,.043)],.016,16)
# Back bolster and sewn load-bearing panel.
for k in [-1,1]:
    def seatline(t):
        return (k*(.15+.12*t),-.602+.586*t,.0128+.004*sin(t*pi))
    line(seam,[seatline(j/60) for j in range(61)],.0026)
    for dx in [-.0055,.0055]:
        stitch(lambda u: Vector(seatline(u))+Vector((dx,0,.0007)),100,m=trim,r=.00057)
for i in range(2):
    line(seam,[(-.306,-.25+i*.005,.011),(.313,-.25+i*.005,.011)],.00125)
stitch(lambda u:(-.306+u*.619,-.256,.014),100,m=thread,r=.00038)
