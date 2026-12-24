"""Moscow at dusk. All geometry, lighting and water are painted here in world space."""
from ink import *

SHORE = 508
SLOPE = -.104
SPAN = 208
LAMPS = range(-28, 1660, 105)
BANK_LIGHTS = range(-18, 1650, 38)
ANGLE = degrees(atan(SLOPE))


def deck(x):
    return 599 + (x-660)*SLOPE


def lamp_strength(x,bank):
    # Stable pools of light, including a few dimmer lamps on the embankment.
    return .76+.28*sin(.043*x+.8)+.20*cos(.131*x) if bank else .82+.23*sin(.064*x)+.12*cos(.145*x)


def light(x,y,size=1):
    glow(x,y,24*size,'ff8538',120)
    glow(x,y,9*size,'ffb44c',182)
    E('fff2bf',x,y,1.95*size,1.26*size)


def block(r,x,b,w,h,far=False):
    y=b-h
    face=r.choice(['514657','483f53','3b394d','34364a','453e51'])
    if far:face=r.choice(['755b68','655567','645369','80646a'])
    R(G(y,b,face,'92614e' if far else '735053'),x,y,x+w,b)
    R('76162237',x+w*.74,y,x+w,b)
    R('865c4651',x-1,y-3,x+w+1,y+1)
    R('6bffb980',x,y-2,x+w,y-1)
    R(face,x+w*.16,y-6,x+w*.53,y)
    if r.random()<.54:L(face,1,(x+w*.56,y-19),(x+w*.56,y))
    n=max(3,round(w/(6 if far else 7.6)))
    dx=w/n
    house=.22+.105*sin(x*1.35)
    for j in range(n):
        xx=x+j*dx
        R('37111a32',xx+1,y+2,xx+dx-.5,b)
        R('35ffc181',xx,y,xx+.72,b)
        for k in range(5,h-3,7 if far else 8):
            apartment=sin(7*(j//2)+13*(k//15)+.15*x)
            c=r.choice(['ffbc68','ffde9e','fff2c8','d6d6ee']) if r.random()<house+.17*apartment else '9020283e'
            R(c,xx+dx*.24,y+k,xx+dx*(.7+.12*cos(j+x)),y+k+2.7+.68*apartment)
            if (j+int(x))%4==0:R('93403548',xx+.45*dx,y+k,xx+.55*dx,y+k+4)
            if c=='fff2c8':glow(xx+dx*.5,y+k,6,'ffc878',93)
    for k in range(4,h,32):
        R('58402c42',x,y+k-3,x+w,y+k-1)
        R('5ef7ae7a',x,y+k-1,x+w,y+k)
    R('75e49976',x,y,x+1.35,b)


def highrise(x,b,s,r):
    tr(x,b,s)
    def crown(u,y,w,h):
        R('473242',u-w,y,u+w,y+8)
        P(X(u-w,u+w,'ffc471','604048','34283a'),(u-w,y),(u,y-h),(u+w,y))
        L('ffcf83',.85,(u-w,y),(u,y-h))
        R('f6b868',u-w-.45,y-1,u+w+.45,y+.6)

    def tier(cx,w,top,base,cols,lit=True):
        a,c=cx-w*.5,cx+w*.5
        R(G(top,base,'735051','473444','694244','442f40'),a,top,c,base)
        R(X(a,c,'f5b86d','875648','c79363','8e6150','473747'),a,top,c,base)
        R('88332138',c-w*.18,top,c,base)
        for j in range(cols):
            dx=(w-5)/cols
            u=a+2.5+j*dx
            R(G(top,base,'483043','936353','493345'),u+.65,top+3,u+dx-.55,base)
            R('92ffd08a',u,top+1,u+1.05,base)
            for k in range(top+6,base-3,7):
                ink=r.choice(['ffe7a2','ffc05e','fff4c4']) if r.random()<.19 else '382534'
                R(ink,u+1.55,k,u+dx-1.1,k+3.9)
                R('89ffd497',u+1.4,k+4,u+dx-.9,k+4.65)
            if lit:
                R(G(base-45,base,'00ffae39','acffb957'),u,base-45,u+dx,base)
        for u in [a,c-2.7]:
            R(G(top,base,'fedb93','9c6555','fcb769'),u,top,u+2.5,base)
            L('533747',.8,(u+2.7,top),(u+2.7,base))
        for v in range(top+34,base-8,35):
            R('68453240',a,v,c,v+2)
            R('85ffbd72',a,v+2,c,v+2.65)
        R('382738',a-1,top-5,c+1,top+2)
        for j in range(cols+1):
            u=a+1+j*(w-3)/cols
            R('ffd988',u,top-4,u+1.55,top)
        R('ffce76',a-1.6,top-6,c+1.6,top-4.4)
        R('e8a05a',a-1,top+1,c+1,top+2.2)
        if lit:glow(cx,base-6,w*.79,'ffac3a',106)

    for side in (-1,1):
        tier(93*side,46,-101,-9,7)
        tier(53*side,46,-143,-27,7)
        tier(54*side,23,-175,-141,3,False)
        for d in (-10,-4,4,10):crown(side*54+d,-181,2.4,8)
        for d in (34,69):
            tier(d*side,8,-151,-65,1,False)
            crown(d*side,-157,3.8,11)
        tier(95*side,25,-110,-91,3,False)
    tier(0,59,-182,-42,9)
    tier(0,29,-171,-76,4)
    for dx in [-52,52]:glow(dx,-93,70,'ffb13e',97)
    for k in [-1,1]:
        tier(24*k,11,-195,-179,1,False)
        crown(24*k,-201,4.2,17)
    tier(0,32,-202,-177,5,False)
    tier(0,23,-226,-200,3,False)
    for j in (-13,-8,8,13):crown(j,-207,2.5,11)
    R('fff0a1',-12,-232,12,-228)
    glow(0,-230,28,'ffc45c',154)
    P(X(-9,9,'ffe18b','513342','2e2332'),(-9,-232),(0,-273),(9,-232))
    for j in (-8,-4,3):L('a2d09a68',.9,(j,-232),(0,-271))
    for yy in (-237,-244,-251):
        w=(yy+273)*.22
        R('956344',-w,yy,w,yy+1)
    L('4b2932',1,(0,-270),(0,-281))
    P('703738',*[(sin(i*pi/5)*[4.4,2][i%2],-280-cos(i*pi/5)*[4.4,2][i%2]) for i in range(10)])
    E('ffce71',0,-281,1,1)
    pop()


def kremlin(x,b):
    tr(x,b)
    R('823d35',-37,-24,175,0)
    for j in range(-37,175,6):R('813e36',j,-29,j+4,-23)
    for cx,k in [(70,.68),(0,1)]:
        tr(cx,0,k)
        R(X(-19,19,'b9663c','914431','4b2830'),-19,-72,19,0)
        for y in [-71,-57,-11]:R('cd8553',-21,y,21,y+2)
        for u in range(-17,18,6):
            R('4b2a2a',u,-68,u+2.7,-61)
            R('b15534',u,-77,u+3.7,-70)
        R('6f3a32',-13,-90,13,-72)
        for u in range(-11,12,5):rect('2f2632',u,-88,2.8,11,1.4)
        P(X(-14,14,'796c43','224442','192632'),(-14,-90),(0,-149),(14,-90))
        for u in [-12,-6,5,12]:L('ce944c',.85,(u,-90),(0,-148))
        L('51303b',1.2,(0,-148),(0,-161))
        E('e69958',0,-150,2,2)
        pop()
    pop()


def city():
    r=random.Random(222)
    R(G(-40,438,'212d49','41405a','87565d','e78252','ffca76'),-25,-45,1640,520)
    glow(656,392,300,'ffac4f',171)
    for _ in range(68):
        x=r.uniform(-20,1620); y=r.uniform(51,312); w=r.uniform(57,263)
        P(r.choice(['15443450','1e47344c','11ffa679']),
          (x-w,y),(x-w*.53,y-r.uniform(2,18),x-.12*w,y-3,x,y-6),
          (x+w,y+5),(x+.35*w,y+2,x,y+6))
    x=-38
    while x<1650:
        w=r.randint(34,68)
        block(r,x,469,w,r.randint(116,172),True)
        x+=w-2
    R(G(250,475,'00885a67','94de9469'),-30,235,1640,480)
    highrise(288,481,.82,r)
    highrise(667,481,1,r)
    for x,w,h in [(386,90,120),(467,68,143),(544,53,92),(745,72,154),(814,79,119),
                  (918,116,181),(1041,68,137),(1192,128,245),(1340,100,188),(1448,108,197)]:
        block(r,x,481,w,h)
    for x in range(-18,1640,73):
        block(r,x,484,76,r.randint(37,76))
    R(G(360,492,'006e4860','61683741'),-24,334,1640,495)
    for j in range(205):
        x=j*8-4; y=r.gauss(455,5)
        E('302737',x,y+14,16,19)
        for k in range(10):
            E(r.choice(['342c33','292831','493136','242534']),x+r.uniform(-11,11),y+r.uniform(1,20),r.uniform(4,10),r.uniform(6,13))
    for _ in range(1200):
        x=r.uniform(-20,1635)
        y=r.uniform(449,480)
        E(r.choice(['40241f2e','43342d30','343d302d']),x,y,r.uniform(2,6),r.uniform(2,5))
    kremlin(883,484)
    R(G(481,508,'735051','322b38','212739'),-25,481,1640,508)
    for j in range(0,1640,19):R('70492e37',j,494,j+1,508)
    for y,c in [(481,'ffbf84'),(489,'67464a'),(492,'e4a775'),(503,'4d4350')]:
        R(c,-25,y,1640,y+1)
    for j in BANK_LIGHTS:
        L('242134',1,(j,482),(j,463))
        power=lamp_strength(j,True)
        light(j,462,1.18*power)
        glow(j,486,14*power,'ef782e',int(130*power))

def bridge():
    # The far arch is offset in depth. Vertical masonry stays vertical.
    for x in range(-206,1660,SPAN):
        tr(x,deck(x))
        m.c.skew(0,SLOPE)
        for dx,y,c in [(-45,-13,'131b2b'),(0,0,'273044')]:
            tr(dx,y)
            P('152134',(0,18),(SPAN,18),(SPAN,59),(161,16,49,16,0,59))
            P(c,(0,18),(SPAN,18),(SPAN,55),(161,13,49,13,0,55))
            for j in range(8,SPAN,9):
                h=23+27*((j-104)/104)**2
                R('161e30',j,21,j+1.6,h)
                L('504753',.8,(j+1.6,22),(j+1.6,h))
            L('574f56',1.45,(0,55),(49,13,161,13,SPAN,55))
            L('0e1725',2,(0,59),(49,16,161,16,SPAN,59))
            pop()
        # A deep paired pier with a rectangular light opening.
        P('101a29',(-58,15),(10,32),(8,52),(-58,41))
        P('151c2d',(-27,43),(-6,46),(-8,105),(-27,93))
        P(G(20,103,'151d2b','37313b','191f2c'),(-58,22),(-35,32),(-38,94),(-62,85))
        P('42404a',(-63,84),(-14,102),(12,99),(13,111),(-12,114),(-64,93))
        P('222231',(-64,83),(-12,102),(-12,114),(-64,93))
        P('2d303c',(-57,35),(-12,47),(-12,60),(-57,45))
        P('272b39',(-42,73),(-13,82),(-12,106),(-46,94))
        P('101825',(-40,42),(-34,44),(-34,78),(-41,77))
        P('151827',(-40,43),(-25,47),(-25,50),(-40,46))
        P(X(-16,14,'202434','393745','42404a'),(-8,51),(8,51),(13,110),(-13,113))
        P('222532',(-17,47),(-8,52),(-13,112),(-22,105))
        for yy in (59,73,88,102):
            w=8+.087*(yy-51)
            R('93202937',-w,yy,w,yy+1)
        for yy,w in [(48,11),(51,13),(104,14),(109,15)]:
            R('171e2b',-w,yy,w,yy+4)
            R('5c5051',-w,yy,w,yy+1)
        pop()
    tr(0,deck(0))
    m.c.skew(0,SLOPE)
    R(G(-19,15,'423342','a87054','594451','6d4b44'),-40,-19,1680,16)
    for y in [-16,0,14]:
        R('c58660',-30,y,1660,y+1)
    for a in range(-30,1680,18):R('bbb08e7a',a,1,a+10,1.8)
    R(G(15,24,'a26547','443b44','111b2d'),-30,15,1680,24)
    for x in range(-30,1660,7):
        R('181c2c',x,-25,x+1,-18)
    L('242131',1.4,(-30,-25),(1660,-25))
    L('d79462',.75,(-30,-26),(1660,-26))
    pop()


def waves(city_pixels, structure):
    """Project two separate mirror planes using their waterline, then refract.
    The random fields are generated only once, never indexed by frame number.
    """
    r=np.random.default_rng(216)
    n,w=2*(1060-SHORE),3300
    x=np.arange(w,dtype='f')[None,:]/2-20
    h=np.arange(n,dtype='f')[:,None]/2

    def noise(sx,sy):
        return cv.resize(r.standard_normal((int(n/sy),int(w/sx)),dtype='f'),
                         (w,n),interpolation=cv.INTER_CUBIC)
    fine=noise(19,2.6)*.49+noise(37,3.8)*.47+noise(64,6)*.27
    swell=noise(65,13)*.75+noise(120,25)*.37
    v=fine+.33*swell
    spread=.78+np.minimum(h/190,1.4)
    xx=x+(noise(38,5)*2.8+v*1.6)*spread
    d=h+v*(2.45+np.minimum(h*.115,14))
    row=np.clip(SHORE-2.45*d,-39,507)
    def sample(buf,u,y):
        return cv.remap(buf,(u+20)*2,(y+40)*2,cv.INTER_LINEAR,
                        borderMode=cv.BORDER_REPLICATE).astype('f')
    view=sample(cv.GaussianBlur(city_pixels,(7,9),2),xx,row)
    deep=np.clip((h-45)/312,0,1)
    sunset=np.exp(-((h-104)/85)**2)
    water=view[:,:,:3]*(.55-.42*deep[:,:,None])
    water+=(np.array([34,33,49],'f')+sunset[:,:,None]*np.array([29,12,8],'f'))
    water+=v[:,:,None]*(5+2*sunset[:,:,None])
    # Mirror the underside and all masonry in the near plane.
    feet=deck(x)+110
    y=SHORE+h
    sy=2*feet-y+v*9
    reflected=sample(structure,xx,sy)
    cover=reflected[:,:,3]/255*np.clip((y-feet+19)/14,0,1)
    shadow=np.exp(-((y-feet-20+v*11)/74)**2)
    water*=(1-.45*shadow)[:,:,None]
    water=water*(1-.50*cover[:,:,None])+reflected[:,:,:3]*.35*cover[:,:,None]
    # The city lamps and bridge lamps stretch from their reflected positions.
    noise_light=noise(18,2.4)
    for lamps,base,reach,level in [(BANK_LIGHTS,19,27,.88),(LAMPS,None,57,1.04)]:
        for pos in lamps:
            lx=pos+(11 if base is None else 0)
            power=lamp_strength(pos,base is not None)
            mid=base if base is not None else deck(pos)+222+24-SHORE
            a=max(0,int(2*(lx+20-58))); b=min(w,int(2*(lx+20+58)))
            if b<=a:continue
            u=xx[:,a:b]-lx
            rip=v[:,a:b]
            along=(h-mid+rip*10)/(reach*(.54+.61*power))
            radius=(6 if base else 10)*(.55+.55*power)+np.abs(along)*3
            fall=np.exp(-along**2-(u/radius)**2)
            flash=np.clip(.51+fine[:,a:b]*.53+noise_light[:,a:b]*.23,0,1.28)
            water[:,a:b]+=((fall*flash*level*power)[:,:,None]*np.array([172,96,39],'f'))
    # Floodlit stone and crown stretch vertically. Sample the same façade
    # at a grazing angle, retaining its recessed bays in the golden path.
    a,b=2*(528+20),2*(810+20)
    ripple=v[:,a:b]
    offset=xx[:,a:b]-667+ripple*(4+h*.032)
    facade=sample(city_pixels,667+offset*.67,np.clip(435-h*.54-18*ripple,235,435))
    gold=np.clip((facade[:,:,0]-69)/100,.04,1.25)
    streak=np.exp(-(offset/(32+.074*h))**2)*np.exp(-((h-148)/170)**2)
    flecks=np.clip(.75+.53*ripple+.38*noise_light[:,a:b],.08,1.6)
    water[:,a:b]+=(streak*flecks*(.44+.56*gold)*(1-.68*shadow[:,a:b]))[:,:,None]*np.array([117,66,21],'f')
    # Fine, nearly horizontal broken wavelets in the troughs. Fade out
    # the far end of the reflected deck to avoid a second hard horizon.
    crest=noise(38,2.35)
    water+=noise(12,2.2)[:,:,None]*2.05
    water+=np.maximum(crest-1.08,0)[:,:,None]*np.array([21,17,14],'f')
    distance=np.clip((y-feet-65)/150,0,1)[:,:,None]
    water=water*(1-.45*distance)+distance*np.array([17,19,29],'f')
    return cv.GaussianBlur(np.clip(water,0,255).astype('uint8'),(5,3),.81)


def setup():
    global _water
    m.begin(3300,2200)
    m.c.scale(2,2)
    m.c.translate(20,40)
    city()
    skyline=m.v.C.b.copy()
    m.c.clear(0)
    bridge()
    # Premultiplied edge coverage is retained when storing the bridge layer.
    _water=waves(skyline,m.v.C.b)
    m.c.clear(0)
    m.v.C.b[:2*(SHORE+40)]=skyline[:2*(SHORE+40)]
    bridge()
    return skia.Image.fromarray(cv.GaussianBlur(m.v.C.b,(5,5),.63),
        colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)


def river(t,center,z):
    # Advect the continuous world-space ripple field before the camera moves.
    a=max(0,int((center-280/z+20)*2))
    b=min(3300,int((center+280/z+20)*2))
    x=np.arange(a,b,dtype='f')[None,:]
    y=np.arange(_water.shape[0],dtype='f')[:,None]
    phase=x*.024+y*.091
    u=x+2.9*np.sin(phase+t*1.8)+2*np.sin(.043*y-.012*x-1.6*t)
    v=y+.94*np.sin(.015*x+.083*y-2.3*t)+.64*np.sin(.035*x+.16*y+1.83*t)
    img=cv.remap(_water,u,v,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    m.image(cv.cvtColor(img,cv.COLOR_RGB2RGBA),a/2-20,SHORE,(b-a)/2,len(img)/2)

def vehicles(t,k,far):
    step=27 if far else 47
    # Fixed order and no per-frame randomness, even through the wrap.
    count=76 if far else 48
    for j in range(count):
        shift=(5 if far else 9)*sin(11*j+2.7*k)+5*cos(j*2.7)
        x=(j*step+shift+k*t*(47 if far else 72 if k==1 else 67))%(count*step)-155
        if not -45<x<1660:continue
        bus=(j+3*k)%17==2 and (k==1 or j%3==0)
        scale=.37 if far else 1.01
        length=33 if bus else 19+2*sin(4*j)
        yield x,length,scale,bus,j


def lane(x,k,far):
    return 487 if far else deck(x)+k*7


def traffic(t,k,far=False):
    for x,w,scale,bus,j in vehicles(t,k,far):
        tr(x,lane(x,k,far))
        if not far:m.c.skew(0,SLOPE)
        tr(0,0,k*scale,0,scale)
        c='8f3426' if bus else ['4b4650','a99e98','354052','683935','243040','898795','2c2d3e'][(j+k)%7]
        E('92121422',0,0,w*.68,2)
        tr(-w/2,0)
        if bus:
            rect(c,0,-12,w,10.9,1.9)
            R('c27045',1,-12,w-1,-11)
            for a in range(2,31,5):
                R('392d37',a,-10,a+4,-5)
                R('ffbd73',a,-9,a+3,-6)
        else:
            P(c,(0,-2),(0,-5),(3,-6),(6,-9),(w-7,-9),(w-3,-5),(w,-4),(w,-1),(1,-1))
            L('e6aa73',.78,(0,-5),(3,-6),(6,-9),(w-7,-9),(w-3,-5),(w,-4))
            P('1c2335',(4,-5),(6.5,-8.4),(w-7,-8.4),(w-4,-5))
            L('8e8990',.7,(9,-8),(9,-5))
            L('91716b',.72,(1,-4),(w-1,-3))
        for a in [3.6,w-3.5]:
            E('171926',a,-1.7,1.8,1.7)
            E('6b6365',a,-1.7,.76,.76)
        E('ff4824',0,-3,1.4,1)
        glow(0,-3,6,'ff4824',124)
        E('fff3c8',w,-3,1.7,1)
        glow(w,-3,9,'ffcb65',149)
        P('69ffd283',(w,-2),(w+12,-1),(w+13,1),(w,0))
        pop();pop();pop()


def foreground():
    for j in LAMPS:
        y=deck(j)
        L('22202d',1.8,(j,y+12),(j,y-23),(j,y-31,j+11,y-31))
        L('bc855a',.64,(j+1,y+10),(j+1,y-22))
        R('202234',j-2,y+5,j+2,y+13)
        E('2a2330',j+11,y-32,4,1.7)
        light(j+11,y-30.5,1.45*lamp_strength(j,False))
        glow(j+10,y,22,'ff9c45',79)
    tr(0,deck(0))
    m.c.skew(0,SLOPE)
    for x in range(-20,1660,5):
        R('1c1e2d',x,9,x+1,17)
    for y,c in [(8,'29202a'),(9,'a3795d'),(16,'171927')]:
        R(c,-20,y,1660,y+1.3)
    pop()


def launch(t):
    tr(600+t*45,812+sin(2.4*t),1.04,-6)
    r=random.Random(384)
    for j in range(480):
        x=r.uniform(-95,78)
        h=r.random()**1.6*40
        dx=5*sin(2*t+.45*h)
        L(r.choice(['55192031','80303040','64142031','50ffbd79'] if h<16 else
                   ['4226344d','32293344','32d78f5a']),r.uniform(.6,2.4),
          (x+dx,h+6),(x+dx+r.uniform(2,13),h+6))
    for j in range(650):
        d=r.uniform(0,225)
        y=7+d*r.choice([.034,.095,.15])+r.gauss(0,1+d*.018)+sin(d*.13+t*3)
        x=-62-d+5*cos(t*2+y)
        a=int((1-d/260)*r.uniform(24,142))
        L(f'{a:02x}e5d6c1',r.uniform(.6,1.65),(x,y),(x+r.uniform(2,14),y-.7))
    P('121e2c',(-80,-9),(85,-9),(68,7),(-71,7))
    P('404452',(-73,2),(66,2),(84,-8),(69,5),(-70,6))
    L('f19c51',1.65,(-76,-5),(69,-5),(84,-9))
    L('f5dcc0',1.6,(-79,-9),(72,-9),(84,-11))
    P('d2c0a3',(-70,-10),(-61,-23),(41,-23),(57,-10))
    for j in range(14):
        a=-61+7.7*j
        R('1b3148',a,-20,a+6.6,-12)
        R('e8ab65' if j%5 else '8e6455',a,-18,a+5.9,-14)
    R('4b4142',-68,-25,44,-22)
    R('dbb991',-63,-32,37,-25)
    for a in range(-60,37,8):
        R('28354a',a,-31,a+7,-25)
        R('b37c4a' if a%3 else 'ffe1a2',a,-30,a+5,-28)
    P('e4c69e',(-67,-32),(-61,-36),(30,-36),(39,-32))
    L('f8d6a1',1,(23,-34),(18,-45))
    L('6a4b41',.7,(20,-44),(44,-21))
    for u in range(51,80,6):L('d6ae80',.82,(u,-15),(u,-9))
    L('ffdca1',.8,(47,-15),(80,-15))
    for a in range(-73,70,10):E('ffd894',a,-7,1,.75)
    for a in [-71,43,78]:light(a,-10,.6)
    for j in range(50):
        a=r.uniform(49,75)
        L('70f3deb6',1,(a,5+r.uniform(-1,4)),(a+5,4+r.uniform(-2,3)))
    pop()


def panorama(i,bg,center,z,dy=0):
    t=(i-384)/30
    tr(270,476+dy,z)
    tr(-center,-476)
    river(t,center,z)
    m.c.drawImageRect(bg,skia.Rect.MakeXYWH(-20,-40,1650,1100),
                      skia.SamplingOptions(skia.FilterMode.kLinear))
    traffic(t,1,True)
    traffic(t,-1)
    traffic(t,1)
    foreground()
    launch(t)
    pop();pop()


def check_motion():
    """Check all 156 frames without rendering the offices."""
    for i in range(384,540):
        t=(i-384)/30
        for k,far in [(1,True),(-1,False),(1,False)]:
            previous=-1000
            for x,length,scale,bus,j in sorted(vehicles(t,k,far)):
                assert x-length*scale/2>previous, (i,j,'overlap')
                previous=x+length*scale/2
                for wheel in (3.6,length-3.5):
                    dx=(wheel-length/2)*k*scale
                    contact=lane(x,k,far)+(0 if far else SLOPE*dx)
                    assert abs(contact-lane(x+dx,k,far))<1e-5
                    edge=481 if far else deck(x+dx)-19
                    assert edge<=contact<=edge+(11 if far else 34)
    print('Wheel contacts and spacing OK, frames 384-539')


if __name__=='__main__':
    check_motion()
    bg=setup()
    for i in list(map(int,sys.argv[1:])) or [424,445,455,470,487]:
        center=384+254*S(i,404,446)+54*S(i,433,479)+491*S(i,464,511)
        z=1.04+.20*(1-S(i,405,437))+.25*S(i,475,509)
        begin(2)
        panorama(i,bg,center,z,-11-18*sin((i-384)/39))
        save(i)
