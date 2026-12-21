"""Hybrid cabinet shot. Same pinhole projection for geometry, drawing, and shadow mattes."""
from ink import *
from bank import jacket
if os.getenv('REVISION'):
    from bank_portraits import face
else:
    from cast import face
from measure import *
from grip import write,resting
import waterfront
folder=Path(os.environ['BUREAU'])
def screen_arm(i,b,side):
    if not b and os.getenv('TAILOR'):
        from tailor import arm
        return arm(i,side)
    u=ease(step(i,b))
    wrist,finger=hand(b,u,side)
    x,y=point(*wrist);xx,yy=point(*finger)
    if side<0: y+=5 if not b else -2
    # Mirror both forearms to a common local coordinate frame.
    tr(270,0,-side,0,1)
    geometry=x,y,xx,yy
    x=(x-270)*-side;xx=(xx-270)*-side
    elbow=-168-4*side*(1 if b else -1)+.41*(x+116)
    ey=620+.18*(y-628)
    c='262535' if b else '18283e'
    s='453d4b' if b else '35506c'
    P(X(elbow-35,-80,'0d1323',s,c,'111a28'),(-100,447),(-139,454,-157,490,elbow-21,554),(elbow-33,ey-23,elbow-41,ey+24,elbow-4,ey+30),(elbow+40,ey+29,elbow+51,ey-17,-105,556),(-99,511,-103,465,-100,447))
    L('d9aa77' if side<0 else '7897b3',1.9,(-110,450),(-139,461,-157,490,elbow-20,554),(elbow-32,ey-15))
    P('63131b2c',(-121,503),(-108,554),(elbow-17,584),(elbow+20,555),(elbow-2,564))
    L('807286a3',1.2,(elbow-13,578),(-111,545),(-135,558))
    tr(elbow,ey,1,degrees(atan2(y-ey,x-elbow)))
    n=hypot(y-ey,x-elbow)
    assert 23<n<86,(i,side,n)
    # Taper, vent and cuff follow the elbow–wrist line.
    P(G(-32,31,s,c,'0d1021'),(-27,19),(-46,4,-28,-36,-4,-34),(n-10,-24),(n-7,24),(-9,33,-17,30,-27,19))
    L('7296adc3',1.45,(-32,8),(-34,-20,-16,-35,-5,-34),(n-11,-24))
    L('b20f182c',1,(-22,13),(n-14,12),(n-18,23))
    for j in range(3):
        q=n-18-j*9
        if q<-21:continue
        E('0a1120',q,17,3.55,3.15);L('86a7ad',1,(q-2,16),(q+1,15))
    P(X(n-11,n+6,'7b8390','fff2d6','bbad98'),(n-14,-23),(n+4,-21),(n+5,20),(n-10,23))
    E('ae853f',n-4,14,2.4,2.7)
    pop()
    pop()
    if side<0:write(i,b,*geometry)
    else:resting(i,b,*geometry)
@lru_cache(4)
def back(b):
    im=cv.imread(str(folder/f'back{b}.png'),-1)
    im=cv.resize(im,(1080,1920),interpolation=cv.INTER_AREA)
    return cv.GaussianBlur(cv.cvtColor(im,cv.COLOR_BGRA2RGBA),(5,5),.88)
@lru_cache(6)
def props(b,k):
    deskdir=Path(os.environ.get('REVISION',folder))
    src=cv.imread(str(deskdir/f'desk{b}-{k}.png'),-1)
    if k:
        # Keep the unmoving set pixel-stable. Only the patch with the moving paper is resampled.
        still=cv.imread(str(deskdir/f'desk{b}-0.png'),-1)
        h,w=src.shape[:2]
        bounds=np.s_[int(.63*h):int(.82*h),int(.207*w):int(.793*w)]
        still[bounds]=src[bounds];src=still
    img=cv.cvtColor(cv.resize(src,(1080,1920),interpolation=cv.INTER_AREA),cv.COLOR_BGRA2RGBA)
    return img
def plate(im):
    pic=skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType)
    m.c.drawImageRect(pic,skia.Rect.MakeXYWH(0,0,540,960),skia.SamplingOptions(skia.FilterMode.kLinear))
def frames(i,b):
    # Forearms are a separate anti-aliased matte. Reflections, occlusion and light falloff
    # are derived from that exact matte rather than drawn as detached ellipses.
    begin(2);m.c.clear(0)
    for side in (-1,1):screen_arm(i,b,side)
    arms=m.v.C.b.copy()
    begin(2);m.c.clear(0)
    tr(270,334+sin(i*.21)*1.6,.982,0,1.065)
    if not b and os.getenv('TAILOR'):
        from tailor import suit
        suit()
    else:
        jacket(i,b,raised=True)
        # The collar stands behind the jaw with a real four-in-hand knot.
        P(G(60,106,'6a3033','c9784c'),(-40,25),(40,25),(40,75),(1,100),(-41,72))
        P('833e2935',(-40,35),(39,45),(34,75),(13,85),(-26,73))
        for k in (-1,1):
            tr(0,0,k,0,1)
            P('b49781',(0,99),(44,66),(59,98),(23,145))
            P(G(62,139,'e2d9c8','fff5e0','d0cfc6'),(0,97),(41,66),(57,96),(22,134))
            L('fffce6',1.4,(2,96),(40,66))
            pop()
        P(X(-17,17,'481f32' if b else '142339','a03235' if b else '355a76','5f1429' if b else '112944'),(-17,106),(-10,97),(10,97),(18,106),(9,127),(-9,127))
        L('d98967' if b else '8eb0bf',1.5,(-13,103),(-8,99),(7,99))
        L('3f121e' if b else '112437',1.5,(-8,128),(9,127))
    pop()
    tr(270,337+sin(i*.21)*1.6,.836,0,.805)
    face(i,b)
    pop()
    # Ambient occlusion on the base of the jacket.
    polyclip((138,532),(402,532),(405,622),(136,622))
    R(G(550,618,'00131b22','83111321'),137,530,405,622)
    pop()
    sheet=props(b,step(i,b))
    plate(sheet)
    # Project arms toward the table and soften the umbra with distance from the finger pads.
    y0=1180;y1=1510
    mask=arms[y0:y1,:,3]
    height=mask.shape[0]
    contact=cv.GaussianBlur(mask,(0,0),2.6)
    broad=cv.GaussianBlur(mask,(0,0),14)

    opacity=(.40*cv.warpAffine(broad,np.float32([[1,0,8 if b else -4],[0,1,16]]),(1080,height))+
              .68*cv.warpAffine(contact,np.float32([[1,0,1.2],[0,1,4]]),(1080,height)))
    alpha=sheet[y0:y1,:,3:4]/255.
    rgb=m.v.C.b[y0:y1,:,:3]
    rgb[:]=rgb*(1-alpha*np.minimum(.79,opacity[:,:,None]/255.)*np.array([.88,1,.97]))
    # The lamp is closer to the lens than the left elbow.
    if b:
        mask=sheet[:1230,:201,3:4].astype('f')/255
        arms[:1230,:201]=(arms[:1230,:201]*(1-mask)).astype('uint8')
    # skia's in-memory canvas already uses premultiplied RGBA.
    pic=skia.Image.fromarray(arms,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    m.c.drawImageRect(pic,skia.Rect.MakeXYWH(0,0,540,960))
    return skia.Image.fromarray(m.v.C.b.copy(),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def render(i,bg):
    leave=S(i,405,437);arrive=1-S(i,475,509)
    center=384+254*S(i,404,446)+54*S(i,433,479)+491*S(i,464,511)
    focus=max(1-leave,1-arrive)
    b=int(i>466)
    side=2*b-1
    q=1-focus
    z=1.008+.60*q+.00175*max(0,i-(507 if b else 384))
    post=270+side*(q*920-270*z-25)
    seen=focus and (post<540 if b else post>0)
    if seen: actor=frames(i,b)
    begin(2)
    waterfront.panorama(i,bg,center,1.04+.20*(1-leave)+.25*(1-arrive),-11-18*sin((i-384)/39))
    if focus>.01:
        tmp=cv.GaussianBlur(m.v.C.b,(0,0),max(.1,focus*3.1))
        m.v.C.b[:]=tmp
    if seen:
        m.c.save()
        m.c.clipRect(skia.Rect.MakeLTRB(post if b else 0,0,540 if b else post,960))
        # As the lens passes the window, the nearer desk leaves the field first.
        tr(270+side*q*753,464,1.014+q*.5)
        tr(-270,-464)
        plate(back(b))
        pop();pop()

        tr(270+side*920*q,473-59*q,z)
        m.c.drawImageRect(actor,skia.Rect.MakeXYWH(-270,-473,540,960),skia.SamplingOptions(skia.FilterMode.kLinear))
        pop()
        glow(526 if b else 74,265,233,'ffa74f',21*focus)
        m.c.restore()
    if -38<post<578:
        tr(post,0)
        R(X(-37,37,'324459','182237','071522','122339','7d7572'),-37,0,37,960)
        R('c99869',-30,0,-27,970)
        pop()
    R(G(790,964,'00041122','70050b1c'),0,790,540,960)
    assert cv.imwrite(str(Path(os.getenv('TAILOR') or os.getenv('REVISION',folder))/f'art{i}.jpg'),finish(),[1,99])
if __name__=='__main__':
    validate()
    waterfront.check_motion()
    bg=waterfront.setup()
    for i in list(map(int,sys.argv[1:])) or range(384,540):
        render(i,bg)
        if i%10==0:print(i,flush=True)
