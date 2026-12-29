# Звёзды и номер: тонкие накладки, повторяющие форму машины. Рисунок лежит в своём чётком листе.
import numpy as np, sys, os; from PIL import Image, ImageDraw, ImageFilter, ImageFont
S=2048; Y=(196,158,58); K=(34,34,30)
def star(d,cx,cy,R,layers):
    for k,c in layers: d.polygon([(cx+(R*k if i%2==0 else R*k*.382)*np.sin(i*np.pi/5),cy-(R*k if i%2==0 else R*k*.382)*np.cos(i*np.pi/5)) for i in range(10)],fill=c)
def oct(x0,y0,x1,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
LAB=dict(head=('24Н1','№15023'),ser=('0474715023',),k1=('I КАНАЛ',),k2=('II КАНАЛ',),o1=('ОТСЕК 1',),o2=('ОТСЕК 2',),pusk=('ДО ПУСКА',),wing=('15023',))   # номер условный
NAME=dict(x25=('Х-25МЛ',1.985,.0,.120),w348=('Р-60М',1.345,.0,.050),w356=('Х-29Л',1.715,.0,.120),w363=('С-25О',2.70,.075,.105),w439=('С-25Л',3.60,.075,.105),w366=('С-13ОФ',2.30,.060,.120),w186=('С-5КП',1.02,.030,.130))   # имя пишем сами, чтобы ракету узнавали; настоящая заводская маркировка мельче
def glyphs(s,h,cut=True):
    """трафарет: узкие буквы с перемычками, строка высотой h"""
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(h*1.37)); C=[]
    for c in s:
        if c==' ': C.append(None); continue
        m=Image.new('L',(int(h*2.4),int(h*2)),0); ImageDraw.Draw(m).text((int(h*.4),int(h*.2)),c,font=f,fill=255); b=m.getbbox(); m=m.crop((b[0],0,b[2],int(h*2))); y0=int(h*.2)+f.getbbox('Н')[1]; m=m.crop((0,y0,m.width,y0+int(h))); w=int(m.width*(.62 if c not in 'I1' else .72)); m=m.resize((max(4,w),int(h)),Image.LANCZOS); q=ImageDraw.Draw(m); g=max(2,int(h*.055))
        if cut and c in '0468ОАДПС9235БК№Н': x=m.width//2 if c not in 'К' else int(m.width*.36); q.rectangle((x-g//2,0,x+g//2,h),fill=0) if c not in 'Н235КС' else (q.rectangle((0,int(h*.46),m.width,int(h*.46)+g),fill=0) if c in 'КС' else q.rectangle((int(m.width*.30),0,int(m.width*.30)+g,h),fill=0))
        C.append(m)
    sp=int(h*.13); W=sum((int(h*.34) if m is None else m.width+sp) for m in C); o=Image.new('L',(W,int(h)),0); x=0
    for m in C:
        if m is None: x+=int(h*.34); continue
        o.paste(m,(x,0)); x+=m.width+sp
    return o.crop((0,0,x-sp,int(h)))
def labels(o,d,Z):
    import json; J={}; x0=x=int(Z*.01); y=int(Z*.410); rh=0; ink=(38,40,42,255)
    def put(n,m):
        nonlocal x,y,rh
        if x+m.width>Z*.99: x=x0; y+=rh+int(Z*.012); rh=0
        o.paste(Image.new('RGBA',m.size,ink),(x,y),m); J[n]=[x/Z,y/Z,(x+m.width)/Z,(y+m.height)/Z,m.width/m.height]; x+=m.width+int(Z*.012); rh=max(rh,m.height); assert y+rh<Z,(n,y+rh,Z)
    H=dict(head=.062,ser=.085,k1=.040,k2=.040,o1=.040,o2=.040,pusk=.040,wing=.062)
    for n,L in LAB.items():
        G=[glyphs(s,int(Z*H[n])) for s in L]; w=max(g.width for g in G); gp=int(Z*H[n]*.32); m=Image.new('L',(w,sum(g.height for g in G)+gp*(len(G)-1)),0); yy=0
        for g in G: m.paste(g,((w-g.width)//2,yy)); yy+=g.height+gp
        put(n,m)
    x0=x=int(Z*.10); y=int(Z*.670); rh=0
    for n,(s,*_) in NAME.items(): put('n_'+n,glyphs(s,int(Z*.062),False))
    x=int(Z*.01); y=int(Z*.6392); rh=0
    m=Image.new('L',(int(Z*.012),int(Z*.20)),0); q=ImageDraw.Draw(m); [q.rectangle((0,int(m.height*a),m.width,int(m.height*b)),fill=255) for a,b in((0,.20),(.27,.52),(.60,.66),(.73,1))]; put('dash',m); m=Image.new('L',(int(Z*.05),int(Z*.012)),255); put('bar',m)
    json.dump(J,open('out/dec.json','w')); return J
BKK=(30,31,33); RDD=(158,32,26)
WL=[('r6a',('№ 7402118','СЕР. 14','II-83'),BKK,.0135),('r6b',('НЕ БРАТЬСЯ',),RDD,.0150),('r6c',('ОТСЕК 2',),BKK,.0150),('bch',('БЧ',),RDD,.0240),('otk',('ОТКР.','ЗАКР.'),BKK,.0125),('x9a',('24Н1','№ 0318','IV-82'),BKK,.0140),('x9b',('64Л','№ 04127','ПАРТИЯ 6','МАССА 657 КГ'),BKK,.0106),('x9c',('ОТСЕК 1',),BKK,.0150),('x9d',('ОТСЕК 3',),BKK,.0150),('x9e',('0412783106',),BKK,.0210),('krug',('ВЗРЫВАТЕЛЬ',),RDD,.0150),
 ('s2a',('С-25О','ПАРТИЯ 7-81','№ 318','МАССА 381 КГ'),BKK,.0106),('s2b',('О-25','№ 2116','ЗАРЯЖЕНО'),BKK,.0140),('s2c',('НЕ УДАРЯТЬ',),RDD,.0150),('s2d',('С-25Л','ПАРТИЯ 3-80','№ 0094'),BKK,.0130),
 ('b1a',('Б-13Л','№ 0734'),RDD,.0170),('b1b',('ПЕРЕД ЗАРЯЖАНИЕМ','ОБЕСТОЧИТЬ'),RDD,.0130),('b1c',('ЗАМОК',),RDD,.0130),('b1d',('ЦЕНТР ТЯЖЕСТИ',),BKK,.0130),
 ('u3a',('УБ-32А','№ 32145'),RDD,.0170),('u3b',('ПЕРЕД ЗАРЯЖАНИЕМ','СНЯТЬ РАЗЪЕМ'),RDD,.0125),('u3c',('КОНТАКТЫ',),BKK,.0130)]
def small(o,Z,J):
    Bx=[[.012,.352,.745,.402],[.012,.936,.992,.996],[.725,.744,.992,.802]]; cur=[[b[0],b[1],0] for b in Bx]
    for n,L,ink,h in WL:
        G=[glyphs(t,int(Z*h)) for t in L]; w=max(g.width for g in G); gp=int(Z*h*.42); m=Image.new('L',(w,sum(g.height for g in G)+gp*(len(G)-1)),0); y=0
        for g in G: m.paste(g,(0,y)); y+=g.height+gp
        ww,hh=m.width/Z,m.height/Z; done=0
        for b,c in zip(Bx,cur):
            if c[0]+ww>b[2]: 
                if c[1]+c[2]+.004+hh<=b[3]: c[0]=b[0]; c[1]+=c[2]+.004; c[2]=0
                else: continue
            if c[0]+ww>b[2] or c[1]+hh>b[3]: continue
            x,y=int(c[0]*Z),int(c[1]*Z); o.paste(Image.new('RGBA',m.size,ink+(255,)),(x,y),m); J['s_'+n]=[x/Z,y/Z,(x+m.width)/Z,(y+m.height)/Z,m.width/m.height]; c[0]+=ww+.008; c[2]=max(c[2],hh); done=1; break
        if not done: print('НЕ ВЛЕЗЛО',n,round(ww,3),round(hh,3))
# куда: надпись, центр x, высота z, высота блока в метрах
WPN=dict(w348=[('s_r6b',.130,.0,.0075),('s_bch',.252,.014,.016),('s_krug',.905,.030,.0070),('s_r6a',1.075,-.004,.040),('s_r6c',.700,.030,.0070),('s_otk',.500,-.022,.012)],
 w356=[('s_x9a',.250,.0,.055),('s_x9c',.560,.0,.016),('s_otk',.860,.106,.030),('s_krug',1.292,.062,.013),('s_x9b',1.425,-.004,.100),('s_x9d',2.080,.075,.016),('s_bch',1.262,-.055,.030),('s_x9e',3.05,.0,.036)],
 w363=[('s_s2c',.970,.060,.018),('s_s2a',1.300,-.010,.120),('s_s2b',2.30,-.060,.090),('s_s2c',3.45,.0,.020)],
 w439=[('s_x9a',.360,-.0,.046),('s_s2d',1.260,.0,.095),('s_krug',.780,.0,.018),('s_s2c',1.700,-.050,.020),('s_s2b',2.90,-.050,.090),('s_s2d',2.18,-.010,.090)],
 w366=[('s_b1a',.760,.100,.044),('s_b1b',1.130,-.020,.034),('s_b1a',2.85,.020,.050),('s_b1c',1.620,-.055,.014),('s_b1c',2.600,-.055,.014),('s_b1d',1.78,.100,.014),('s_b1b',3.33,.040,.030)],
 w186=[('s_u3a',.780,.110,.048),('s_u3b',1.300,.060,.034),('s_u3c',.990,.135,.014),('s_u3a',1.920,-.040,.040),('s_u3b',1.760,.080,.028)])
def missile():
    """надписи ракеты: центр x,z, высота строки в метрах, кусок листа"""
    import json; J=json.load(open('out/dec.json')); o=[]
    def a(n,x,z,h,kz=1): u0,v0,u1,v1,k=J[n]; o.append((x,z,h*k,h*kz,(u0,v0,u1,v1)))
    a('head',.455,.0,.105); a('n_x25',*NAME['x25'][1:]); a('ser',2.485,.0,.046); [a('wing',3.17,s*.180,.030,.72) for s in(1,-1)]; a('k2',.965,.128,.0135,.72); a('k1',.965,-.128,.0135,.72); a('o1',1.405,.052,.0115); a('o2',1.700,.052,.0115); a('pusk',1.290,.026,.0110); a('bar',1.248,.026,.0022)
    for x in(1.150,1.640,2.900,3.055): a('dash',x,.0,.170)
    return o
def name(k):
    import json; J=json.load(open('out/dec.json')); u0,v0,u1,v1,r=J['n_'+k]; _,x,z,h=NAME[k]; return [(x,z,h*r,h,(u0,v0,u1,v1))]+[(a,b,c*J[n][4],c,tuple(J[n][:4])) for n,a,b,c in WPN.get(k,())]
YL=(196,166,62,255); RD=(158,36,28,255); WT=(214,212,200,255); BK=(24,24,22,255); BL=(40,86,150,255)
TXT=[('stan0','НЕ СТАНОВИТЬСЯ',YL),('stan1','СТАНОВИТЬСЯ ЗДЕСЬ',YL),('brat','НЕ БРАТЬСЯ',YL),('zem','ЗАЗЕМЛЕНИЕ',RD),('sliv','СЛИВ ТОПЛИВА',YL),('zapr','ЗАПРАВКА ТОПЛИВОМ',YL),('dom','ДОМКРАТ',YL),('shv','ШВАРТОВКА',YL),('ost','ОСТОРОЖНО',RD),('kisl','КИСЛОРОД',BL),('azot','АЗОТ',BK),('vozd','ВОЗДУХ',BK),('pit','ПИТАНИЕ 27 В',RD),('masl','МАСЛО',YL),('otkr','ОТКРЫТЬ',YL),('zakr','ЗАКРЫТЬ',YL),('podn','ПОДНОЖКА',YL),('zamk','ПРОВЕРЬ ЗАМКИ',YL),('nezak','НЕ ЗАКРЫВАТЬ',YL),('topl','ТОПЛИВО',YL),('gidro','ГИДРОСИСТЕМА',YL),('opas','ОПАСНО',RD),('zagl','СНЯТЬ ЗАГЛУШКУ',RD),('upor','УПОР',YL),('rul','РУЛЬ НЕ ДВИГАТЬ',YL),('kont','КОНТРОЛЬ',BK),('n12','12',BK),('n14','14',BK),('n17','17',BK),('n21','21',BK),('n23','23',BK),('n26','26',BK),('n31','31',BK),('n34','34',BK),('n38','38',BK),('n42','42',BK)]
def craft(o,d,Z):
    """надписи и знаки самолёта. Тексты типовые: на снимках их не прочитать"""
    J={}; x0=x=int(Z*.008); y=int(Z*.850); H=int(Z*.0150); gp=int(Z*.006)
    for n,s,c in TXT:
        m=glyphs(s,H,False)
        if x+m.width>Z*.992: x=x0; y+=H+gp
        assert y+H<Z*.998,(n,y); o.paste(Image.new('RGBA',m.size,c),(x,y),m); J[n]=[x/Z,y/Z,(x+m.width)/Z,(y+H)/Z,m.width/H]; x+=m.width+gp*2
    def sym(n,x,y,w,h,f):
        X,Y0,W0,H0=[int(Z*q) for q in(x,y,w,h)]; m=Image.new('RGBA',(W0,H0),(0,0,0,0)); f(ImageDraw.Draw(m),W0,H0); o.paste(m,(X,Y0),m); J[n]=[x,y,x+w,y+h,w/h]
    # открытый угол у воздухозаборника, вершиной назад
    def chev(q,w,h): t=h*.15; q.polygon([(0,0),(t*1.25,0),(w,h/2),(t*1.25,h),(0,h),(w-t*1.25,h/2)],fill=RD)
    sym('chev',.765,.010,.200,.200,chev)
    dot=lambda c:(lambda q,w,h:q.ellipse((0,0,w-1,h-1),fill=c)); [sym('d'+n,.765+.024*i,.225,.018,.018,dot(c)) for i,(n,c) in enumerate((('r',RD),('b',BL),('y',YL),('k',BK),('w',WT)))]
    def aim(q,w,h): b=w*.10; q.ellipse((w*.1,h*.1,w*.9,h*.9),outline=YL,width=int(b)); q.rectangle((0,h/2-b/2,w,h/2+b/2),fill=YL); q.rectangle((w/2-b/2,0,w/2+b/2,h),fill=YL)
    sym('aim',.900,.222,.046,.046,aim)
    sym('slot',.765,.256,.012,.060,lambda q,w,h:q.rounded_rectangle((0,0,w-1,h-1),radius=w*.45,fill=(9,10,10,255)))
    def lat(q,w,h): q.rounded_rectangle((0,0,w-1,h-1),radius=h*.45,fill=(44,46,44,255)); q.rounded_rectangle((h*.16,h*.16,w-h*.16,h*.84),radius=h*.36,fill=(120,124,118,255)); q.rectangle((w*.18,h*.42,w*.82,h*.58),fill=(26,27,26,255))
    sym('lat',.790,.256,.060,.022,lat)
    def scr(q,w,h): q.ellipse((0,0,w-1,h-1),fill=(40,42,40,255)); q.ellipse((w*.12,h*.12,w*.88,h*.88),fill=(128,132,126,255)); q.rectangle((w*.2,h*.42,w*.8,h*.58),fill=(28,29,28,255))
    sym('scr',.860,.256,.022,.022,scr)
    sym('arr',.790,.290,.060,.026,lambda q,w,h:(q.rectangle((0,h*.38,w*.62,h*.62),fill=YL),q.polygon([(w*.58,0),(w,h/2),(w*.58,h)],fill=YL)))
    sym('tri',.860,.290,.034,.030,lambda q,w,h:q.polygon([(w/2,0),(w,h),(0,h)],fill=YL)); sym('trr',.900,.280,.046,.040,lambda q,w,h:(q.polygon([(w/2,0),(w,h),(0,h)],fill=RD),q.polygon([(w/2,h*.36),(w*.74,h*.86),(w*.26,h*.86)],fill=WT)))
    # табличка завода: серый прямоугольник со строками
    def plate(q,w,h): q.rounded_rectangle((0,0,w-1,h-1),radius=h*.08,fill=(150,152,146,255)); [q.rectangle((w*.08,h*(.16+.17*i),w*(.92-.16*(i%3)),h*(.22+.17*i)),fill=(48,50,48,255)) for i in range(5)]
    sym('plate',.765,.330,.060,.040,plate)
    # полоса прорезей у зализа
    sym('gril',.840,.330,.120,.040,lambda q,w,h:[q.rounded_rectangle((w*(.01+.125*i),h*.04,w*(.085+.125*i),h*.96),radius=w*.03,fill=(10,11,11,255)) for i in range(8)])
    return J
def craft_items():
    """что где: плоскость (s бок, t верх, b низ), борт (0 оба), x, z или |y|, высота в метрах, знак, поворот"""
    L=[]; s=lambda n,x,z,h,sd=0,rot=0: L.append(('s',sd,x,z,h,n,rot)); t=lambda n,x,y,h,sd=0,rot=0: L.append(('t',sd,x,y,h,n,rot)); b=lambda n,x,y,h,sd=0,rot=0: L.append(('b',sd,x,y,h,n,rot)); w=.0165
    s('aim',.55,-.07,.050); s('zagl',1.12,-.345,w*.8); s('zamk',1.10,-.015,w); s('n12',.55,-.375,.022); s('n14',1.86,.045,.022)
    for x in(.92,1.32,1.66,2.02): s('lat',x,-.415,.013); 
    for x in(1.00,1.30,1.68,2.02): s('scr',x,.022,.014)
    for i,x in enumerate((2.262,2.332,2.402,2.472,2.572,2.642,2.712,2.775)): s('slot',x,-.585,.105)
    for x in(3.165,3.235,3.335,3.405): s('slot',x,-.585,.105)
    s('nezak',2.50,-.455,w); s('ost',3.28,-.455,w); s('scr',2.255,-.345,.030)
    for i,n in enumerate(('dr','db','dy')): s(n,2.205,-.262-.032*i,.020); s(n,3.488,-.270-.032*i,.020)
    s('trr',2.62,.30,.080); s('otkr',2.86,.335,w); s('arr',3.02,.335,.018); s('brat',3.42,.375,w)
    s('kisl',3.532,-.020,w,1); s('vozd',3.532,-.020,w,2); s('n17',3.532,.128,.020); s('podn',4.31,.182,w); s('otkr',4.19,-.030,.0125)
    for x in(4.20,4.45): s('lat',x,.232,.013)
    for x,z in((4.055,-.195),(4.17,-.195),(4.17,.125),(4.30,.125)): s('scr',x,z,.013)
    s('shv',4.435,-.455,w); s('n21',4.33,.425,.020); s('plate',4.72,-.42,.050,1); s('ost',5.45,.80,w); s('gidro',5.05,.62,w)
    # мотогондола
    s('chev',5.42,-.005,.400); s('opas',5.255,-.005,.030); s('pit',5.315,-.405,w); s('gidro',5.55,-.355,w*.85); s('zapr',5.84,-.392,w); s('n23',5.735,-.645,.020); s('sliv',6.45,-.70,w); s('arr',6.63,-.70,.018); s('n26',6.875,-.295,.020); s('zem',7.25,-.70,w); s('dr',7.25,-.745,.024); s('zamk',7.60,-.33,w)
    for x,z in((8.71,-.735),(9.41,-.628)): s('zamk',x+.18,z+.004,w*.85)
    s('n31',8.79,-.310,.020); s('masl',9.33,-.120,w); s('masl',9.94,-.030,w*.9); s('n34',9.56,-.190,.018); s('ost',10.55,-.29,w); s('sliv',9.6,-.80,w)
    for x in(8.60,8.80,9.02,9.60,9.80,10.05): s('scr',x,-.215-.02*(x-8.6),.012)
    # хвост и киль
    s('n38',9.39,.575,.020); s('gidro',10.98,.325,w); s('n42',12.33,-.045,.020); s('kont',12.33,.165,w); s('ost',13.55,.30,w); s('zagl',13.6,.12,w); s('n14',11.60,.200,.020); s('azot',10.48,-.085,w)
    s('n21',12.24,2.375,.020); s('rul',12.86,1.36,w); s('n23',12.38,.985,.020); s('gidro',11.28,.785,w)
    # крыло сверху
    for x,y in((8.98,1.75),(8.99,2.75),(9.00,3.95)): t('stan0',x,y,.026)
    for x,y in((9.02,5.35),(9.02,6.25)): t('stan0',x-.03,y-.1,.022)
    for x,y in((6.52,1.95),(6.98,3.35),(7.36,4.55)): t('stan0',x,y,.022,0,.32)
    t('stan1',7.95,1.66,.026); t('gril',6.62,1.52,.090)
    for x,y in((7.56,2.09),(7.80,3.27),(8.03,4.36)): t('topl',x-.02,y-.44,.020); t('scr',x,y,.040)
    for x,y in((7.16,2.11),(7.36,2.97),(7.59,3.85),(7.97,4.79)): t('dr',x+.105,y,.018)
    t('zapr',7.31,.79,.0) if 0 else None; t('topl',7.31,1.12,.020); t('stan1',6.15,.95,.024); t('n12',8.19,1.05,.020); t('stan0',12.80,1.05,.022); t('stan0',12.98,1.80,.020)
    # крыло снизу
    b('dom',7.75,4.42,.024); b('tri',7.82,4.42,.045); b('shv',8.05,5.30,.022); b('stan0',9.0,2.62,.022)
    for x,y in((7.5,1.8),(7.7,2.6),(7.9,3.5),(8.1,4.4)): b('n17' if y<2 else 'n26' if y<3 else 'n31' if y<4 else 'n38',x+.085,y,.018)
    return L
def craft_patches(z):
    """накладки надписей: ложатся на обшивку сеткой"""
    import json; from chk import scene; J=json.load(open('out/dec.json')); s=scene(z['v']); PN=[str(q) for q in z['P']]; V=[];N=[];U=[];Q=[]; miss=0
    ok={'s':{'nose','fus1','fus2','fus3','nac1','nac2','nac3','fin','rudder','fintip','belly','canopy1','canopy2'},'t':{'wing','slat','flap','aileron','nac1','nac2','nac3','center','stab','elev'},'b':{'wing','slat','flap','aileron','stab','elev','center'}}
    for pl,side,cx,cy,h,n,rot in craft_items():
        u0,v0,u1,v1,k=J[n]; w=h*k; e=.5/2048; u0+=e;u1-=e;v0+=e;v1-=e
        for sd in((1,-1) if side==0 else (1,) if side==1 else (-1,)):
            na=int(min(17,max(2,np.ceil(w/.045)+1))); nb=int(min(17,max(2,np.ceil(h/.045)+1))); A,B=np.meshgrid(np.linspace(0,1,na),np.linspace(0,1,nb)); a=(A-.5)*w; b=(B-.5)*h; c,q0=np.cos(rot),np.sin(rot); a,b=a*c-b*q0,a*q0+b*c
            if pl=='s': X=cx+(a if sd==1 else -a); Z0=cy-b; far=np.where(X>11.15,.95,np.where(X>4.9,1.47,1.3)); far=np.where(Z0>.95,.6,far); o=np.stack([X,far*sd,Z0],-1); d=[0,-sd,0]
            elif pl=='t': o=np.stack([cx+b if 1 else 0,sd*cy-a,np.full_like(a,1.05)],-1); d=[0,0,-1]
            else: o=np.stack([cx+b,sd*cy+a,np.full_like(a,-.9)],-1); d=[0,0,1]
            o=o.reshape(-1,3).astype(np.float32); D=np.tile(np.array(d,np.float32),(len(o),1)); tt=s.run(o,D,query='DISTANCE'); rr=s.run(o,D)
            if (rr<0).any() or any(PN[z['p'][i]] not in ok[pl] for i in rr): miss+=1; print('мимо',n,round(cx,2),round(cy,2),sd,set(PN[z['p'][i]] if i>=0 else '-' for i in rr)); continue
            G=(o+D*tt[:,None]).reshape(nb,na,3); du=np.gradient(G,axis=1); dv=np.gradient(G,axis=0); m=np.cross(dv,du); m/=np.linalg.norm(m,axis=2,keepdims=True)+1e-9; m=np.where((m*-np.array(d)).sum(2,keepdims=True)<0,-m,m)
            if np.abs(np.diff(tt.reshape(nb,na),axis=0)).max(initial=0)>.05 or np.abs(np.diff(tt.reshape(nb,na),axis=1)).max(initial=0)>.05: miss+=1; print('ступень',n,round(cx,2),round(cy,2),sd); continue
            uu=u0+(u1-u0)*A; vv=v0+(v1-v0)*B; pp=z['p'][rr.reshape(nb,na)]
            for i in range(nb-1):
                for j in range(na-1):
                    q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; g0=np.cross(G[q[1]]-G[q[0]],G[q[2]]-G[q[0]]); fl=(g0*-np.array(d)).sum()<0
                    for f in((0,1,2),(0,2,3)): f=f[::-1] if fl else f; V.append([G[q[e2]] for e2 in f]); N.append([m[q[e2]] for e2 in f]); U.append([(uu[q[e2]],vv[q[e2]]) for e2 in f]); Q.append(pp[i,j])
    print('надписей',len(craft_items()),'граней',len(V),'не легло',miss); return np.array(V,np.float32),np.array(N,np.float32),np.array(U,np.float32),np.array(Q)
def sheet():
    q=4; Z=S*q; o=Image.new('RGBA',(Z,Z),(0,0,0,0)); d=ImageDraw.Draw(o); W=(232,230,222,255); R=(168,30,26,255); star(d,Z*.1875,Z*.200,Z*.176,((1,R),(.93,W),(.80,R)))
    # цифры с рублеными углами, как писали трафаретом
    def dig(x0,x1,y0,y1,n,g,col):
        w=(x1-x0)*.30; c=(x1-x0)*.26; m=Image.new('L',(Z,Z),0); e=ImageDraw.Draw(m); e.polygon(oct(x0-g,y0-g,x1+g,y1+g,c+g*.4),fill=255); ci=c*.45
        if n==0: e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,y1-w-g,ci),fill=0)
        else: ym=(y0+y1)/2; e.polygon(oct(x0+w+g,y0+w+g,x1-w-g,ym-w/2-g,ci),fill=0); e.polygon(oct(x0+w+g,ym+w/2+g,x1-w-g,y1-w-g,ci),fill=0)
        o.paste(Image.new('RGBA',(Z,Z),col+(255,)),(0,0),m)
    for g,col in((Z*.0075,K),(0,Y)): dig(Z*.40875,Z*.54375,Z*.045,Z*.330,0,g,col); dig(Z*.58125,Z*.71625,Z*.045,Z*.330,8,g,col)
    J=labels(o,d,Z); J.update(craft(o,d,Z)); small(o,Z,J); __import__('json').dump(J,open('out/dec.json','w'))
    a=np.array(o.resize((S,S),Image.LANCZOS)); m=a[...,3:]/255.; c=a[...,:3]*m; bl=lambda x:np.array(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))); k=bl(m[...,0]*255)/255.; cb=np.stack([bl(c[...,i]) for i in range(3)],-1)/np.maximum(k,1e-3)[...,None]; a[...,:3]=np.where(m>.6,a[...,:3],np.clip(cb,0,255)); a[...,3]=np.clip((a[...,3].astype(float)),0,255)
    Image.fromarray(a).save('site/dec.webp',quality=92,exact=True)
def patches(z,L=None,far=3):
    """сетки накладок: (v,n,uv) треугольниками"""
    from chk import scene; s=scene(z['v']); V=[];N=[];U=[];Q=[]
    L=L or [(12.02,1.78,.80,.80,(.0,.0,.375,.3975)),(4.22,-.02,.98,.80,(.39,.0225,.735,.3525))]   # звезда на киле, номер у кабины: центр x,z и размеры, кусок листа
    for cx,cz,w,h,(u0,v0,u1,v1) in L:
        for sd in(1,-1):
            n=33 if far>1 else int(min(49,max(8,h/.0035,w/.011))) if far<1 else int(min(33,max(4,h/.007,w/.02))); a=np.linspace(0,1,n); A,B=np.meshgrid(a,a); x=cx+(A-.5)*w; zz=cz+(.5-B)*h; o=np.stack([x,np.full_like(x,far*sd),zz],-1).reshape(-1,3).astype(np.float32); d=np.tile(np.array([0,-sd,0],np.float32),(len(o),1)); t=s.run(o,d,query='DISTANCE'); r=s.run(o,d); p=o+d*t[:,None]; tri=z['v'][np.maximum(r,0)]; nn=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; G=p.reshape(n,n,3); du=np.gradient(G,axis=1); dv=np.gradient(G,axis=0); m=np.cross(du,dv); m/=np.linalg.norm(m,axis=2,keepdims=True)+1e-9; m*=np.sign(m[...,1:2]*sd+1e-9); G=G+m*(.0016 if far>1 else .0013 if far<1 else .0007)
            uu=(u0+(u1-u0)*(A if sd==1 else 1-A)); vv=v0+(v1-v0)*B; skip=np.array([str(q).split('.')[0] in('nozzle','apu') for q in z['P']]); bad=(r<0).reshape(n,n)|(skip[z['p'][np.maximum(r,0)]].reshape(n,n) if far<=1 else False)|(np.abs(du[...,1])>.05)|(np.abs(dv[...,1])>.05)
            for i in range(n-1):
                for j in range(n-1):
                    if bad[i:i+2,j:j+2].any(): continue
                    q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; f=[(0,1,2),(0,2,3)]
                    for k in f: k=k if sd==1 else k[::-1]; V.append([G[q[e]] for e in k]); N.append([m[q[e]] for e in k]); U.append([(uu[q[e]],vv[q[e]]) for e in k]); Q.append(z['p'][r.reshape(n,n)[i,j]])
            print('накладка',round(cx,2),sd,'пропущено',int(bad.sum()),'из',n*n)
    return np.array(V,np.float32),np.array(N,np.float32),np.array(U,np.float32),np.array(Q)
if __name__=='__main__': sheet(); print(os.path.getsize('site/dec.webp'))
