"""Production set, Blender 4.5 Cycles. Props, chair and window are modelled in metres."""
import sys,os
from pathlib import Path
srcdir=Path(__file__).resolve().parent
sys.path.insert(0,str(srcdir))
from measure import *
from finishes import surface,brushed
validate()
# Reuse the VOODOO finish library, batching and actual brasswork tools.
hall=srcdir.parent/'voodoo/hall.py'
exec(compile(hall.read_text('utf-8').split("cam=obj('Meeting'")[0],str(hall),'exec'))
boss=int(sys.argv[sys.argv.index('--')+2])
layer=sys.argv[sys.argv.index('--')+3]
out.mkdir(parents=True,exist_ok=True)
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
s.render.image_settings.file_format='PNG'
s.world.color=(.102,.145,.24)
s.view_settings.exposure=-.80
s.cycles.samples=int(os.getenv('SAMPLES',20))
s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.055
s.cycles.adaptive_min_samples=4
s.render.resolution_x=int(os.getenv('WIDTH',1440))
s.render.resolution_y=int(s.render.resolution_x*16/9)
prefs=bpy.context.preferences.addons['cycles'].preferences
if any(g.type=='OPTIX' for g in prefs.get_devices_for_type('OPTIX')):
    prefs.compute_device_type='OPTIX'
    for g in prefs.devices:g.use=g.type=='OPTIX'
    s.cycles.device='GPU'
cam=obj('Office',bpy.data.cameras.new('Office portrait'))
s.camera=cam;cam.location=(0,-D,HEIGHT)
cam.rotation_euler=(pi*.5-PITCH,0,0)
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
cam.data.lens=36*F/960
bpy.context.view_layer.update()
for pt in [(0,0,EYES),(-.21,-.37,TOP),(.10,-.57,PAPER)]:
    uv=world_to_camera_view(s,cam,Vector(pt))
    x,y=point(*pt)
    assert abs(x-uv.x*540)+abs(y-(1-uv.y)*960)<.01
caps=bpy.data.fonts.load('C:/Windows/Fonts/georgiab.ttf')
serif=bpy.data.fonts.load('C:/Windows/Fonts/georgia.ttf')
def letters(words,m,loc,size,rot=(0,0,0),font=None,extr=.00014):
    f=bpy.data.curves.new(words,'FONT')
    f.font=font or caps;f.body=words;f.align_x='CENTER';f.align_y='CENTER'
    f.size=size;f.extrude=extr;f.bevel_depth=extr*.24
    f.materials.append(m)
    o=obj(words,f);o.location=loc;o.rotation_euler=rot
    return o
def supported(name,material,x,y,bottom,w,d,h,under,r=.0007,a=0):
    assert abs(bottom-under)<.0001,name
    box(material,x,y,bottom+h/2,w,d,h,r,a)
    return bottom+h
def rim(m,x,y,z,w,d,r,thickness):
    pts=[]
    for j in range(4):
        for k in range(9):
            a=pi*.5*(j+k/8)
            pts.append((x+(1 if j in [0,3] else -1)*(w/2-r)+r*cos(a),y+(1 if j<2 else -1)*(d/2-r)+r*sin(a),z))
    pipe(m,pts+[pts[0]],thickness)
ebony=mat('Piano black','131824',.205,.14)
bronze=mat('Bronze','a25b22',.28,.76)
ink=mat('Ink','171d30',.5)
dark=mat('Macassar','4b231a',.28,grain=(6,132,9))
mahogany=mat('Mahogany','743019' if boss else '643519',.22,grain=(9,128,45))
mid=mat('Chesterfield','4a201f' if boss else '172239',.42,grain=(510,520,510))
pad=mat('Goatskin','203632' if boss else '1c2b43',.65,grain=(440,461,470))
ivory=mat('Ivory paper','fff2da',.84)
tea=mat('Brushed lines','f8cd7d',.25,.62,.09)
glowstrip=mat('Source','ffb85a',.27,0,3.8)
# Camera-side fill, broad window light, a small kick on the edges, and a strip for metal reflections.
light((.4,.51,1.93),'bdd3ff',28,1.29,(0,-.38,.73))
light((-.83,-1.16,1.68),'ffce95' if boss else 'ffe0b9',33,.91,(0,-.1,.87))
light((.88,-1.18,1.14),'c1cfff',17,.58,(0,-.34,.83))
light((-.41,.42,1.32),'ffbd7d',9,.48,(.13,-.25,.78))
def shade(x,y):
    # Lathed foot with a channel for a pull chain, fluted upright and double yoke.
    z=TOP
    turn(bronze,x,y,z,[(0,0),(0,.067),(.004,.070),(.008,.07),(.012,.065),(.014,.059),(.016,.054),(.022,.048),(.025,.038),(.027,.018),(.033,.014),(.033,0)],80)
    for h,r,d in [(.005,.070,.003),(.015,.059,.002),(.032,.023,.005),(.045,.018,.006),(.207,.018,.006),(.224,.022,.005)]:
        tube(edge,x,y,z+h,r,d,64)
    tube(gold,x,y,z+.03,.013,.201,64)
    for j in range(12):
        a=j*pi/6
        tube(tea,x+.013*cos(a),y+.013*sin(a),z+.056,.0013,.145,10)
    bead(gold,x,y,z+.219,.022)
    for k in [-1,1]:
        pipe(gold,[(x,y,z+.215),(x+.072*k,y,z+.215),(x+.092*k,y,z+.235),(x+.099*k,y,z+.280)],.006,16)
        bead(edge,x+.098*k,y,z+.28,.013)
    # Curved emerald glass shell and warm opal insert.
    green=mat('Verdigris green glass','05573b',.22,.04,.055,grain=(9,11,7))
    shader=green.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Coat Weight'].default_value=.33
    shader.inputs['Coat Roughness'].default_value=.084
    shader.inputs['Transmission Weight'].default_value=.08
    shader.inputs['IOR'].default_value=1.48
    vs=[];fs=[]
    for j in range(33):
        a=pi*j/32
        for k in range(19):
            u=(k-9)/9
            h=.074-.008*u**6
            vs.append((x+.093*u,y-h*cos(a),z+.258+h*sin(a)))
            if k*j:
                p=len(vs)-1
                fs.append((p-20,p-19,p,p-1))
    poly(green,vs,fs,smooth=True)
    for a in (0,32):
        pipe(edge,vs[a*19:a*19+19],.0024,14)
    for a in (0,18):
        pipe(gold,[vs[i*19+a] for i in range(33)],.0026,12)
        poly(green,[(x+(a-9)*.0103,y,z+.26)]+[vs[i*19+a] for i in range(33)],[(0,j+1,j+2) for j in range(32)])
    box(frost,x,y,z+.263,.175,.120,.009,.004)
    for j in range(18):bead(gold,x+.065,y-.045,z+.25-j*.005,.0021)
    bead(tea,x+.065,y-.045,z+.158,.006)
    light((x,y,z+.232),'ffbc61',1.33,.055)
    light((x,y,z+.219),'ffbf6b',1.45,.14,(x+.18,y-.03,z))
def pen(x,y):
    a=.49
    def line(m,p,q,r,h):
        pipe(m,[(x+v*sin(a),y+v*cos(a),PAD+h) for v in [p,q]],r,18)
    line(ebony,-.055,.073,.006,.006)
    for k in range(10):
        line(tea,-.072+.0017*k,-.0703+.0017*k,.0007+.00048*k,.006)
    line(steel,-.074,-.072,.00055,.006)
    for q in (-.055,.009,.012,.07):
        line(tea,q,q+.002,.0062,.0062)
    line(tea,.026,.067,.0017,.013)
    line(edge,.065,.069,.0024,.011)
def nameplate():
    # Foot supports a black enamel body inset into a brass surround.
    y=-.683;x=-.028
    v=supported('name foot',dark,x,y,TOP,.254,.067,.012,TOP,.003)
    z=supported('plaque',gold,x,y,v,.241,.021,.063,v,.003)
    box(ebony,x,y-.0108,z-.0315,.235,.002,.057,.001)
    for side in (-1,1):bead(tea,x+side*.109,y-.012,z-.032,.0023)
    letters('КОНДРАТЬЕВ',tea,(x,y-.012,z-.025),.029,(pi/2,0,0))
    letters('ДИРЕКТОР БАНКА',tea,(x,y-.012,z-.046),.012,(pi/2,0,0),serif)
def laptop():
    x,y=.393,-.45
    body=mat('Anodized graphite','455565',.26,.66)
    brushed(body,.21,.39,.17)
    z=supported('laptop',body,x,y,TOP,.302,.211,.012,TOP,.004)
    for j in range(6):
        for k in range(14):box(black,x-.126+k*.019,y+.084-j*.018,z+.0008,.017,.016,.0016,.00055)
    box(black,x,y-.057,z+.0002,.117,.074,.0004,.0002)
    box(body,x,y-.057,z+.0006,.116,.073,.0004,.0002)
    pipe(black,[(x-.13,y-.102,z),(x+.13,y-.102,z)],.006)
    lid=box(body,x,y-.122,z+.092,.302,.008,.189,.0035)
    for i in range(-1,-9,-1):
        a,b,c=batches[(group,body,.0035,False)][0][i]
        batches[(group,body,.0035,False)][0][i]=(a,b-.19*(c-z-.092),c)
    for j in range(2):
        box(black,x-.115+j*.034,y-.1057,TOP+.005,.022,.001,.004,.00035)
        box(steel,x-.115+j*.034,y-.106,TOP+.0044,.018,.0008,.0012)
    for j in range(3):bead(cyan,x-.13+.004*j,y-.106,TOP+.005,.0008)
def paper_stack():
    global group
    group='Project'
    cover=mat('Folder','732324' if boss else '314665',.39,grain=(200,210,310))
    z=supported('file',cover,0,0,PAD,*FOLDER,.004,PAD,.0013)
    for j in range(5):
        h=.0008
        z=supported('folio',ivory,0,0,z,*SHEET,h,z,.00023,(j%2)*.003)
    assert abs(z-PAPER)<1e-6
    box(gold,-.111,0,z-.003,.003,.304,.004,.0005)
    box(tea,-.106,.084,z-.002,.005,.063,.003,.0006)
    # Printed ink sits directly on the top sheet.
    red=mat('Bordeaux ink','70281d',.77)
    blue=mat('Bank blue','20446f',.78)
    letters('РАЙ МИЛЛИОНЕРОВ' if boss else 'КРЕДИТНЫЙ КОМИТЕТ',ink,(0,.107,z+.00004),.011,extr=.000015)
    letters('МОСКВА     •     2012',red,(0,.089,z+.00004),.006,extr=.000015)
    letters('№  421 / 12',ink,(.062,-.117,z+.00004),.005,extr=.000015)
    box(red,0,.079,z+.00005,.16,.001,.00009)
    for j in range(19):
        for k in range(9):
            if j in (5,13):continue
            w=rng.uniform(.009,.017)
            box(ink,-.081+k*.018+w*.5,.068-j*.008,z+.000065,w,.00125,.0001)
    for r in (.021,.017):
        pipe(blue,[(-.055+r*cos(a*.09817),-.107+r*sin(a*.09817),z+.00006) for a in range(65)],.00058)
    letters('БАНК',blue,(-.055,-.107,z+.00018),.007,extr=.000018)
    pipe(blue,[(-.019+j*.002,-.107+.009*sin(j*1.72)*sin(j*.37),z+.00014) for j in range(27)],.00052)
    pipe(steel,[(.058,.14,z+.0008),(.058,.112,z+.0008),(.061,.108,z+.0008),(.064,.112,z+.0008),(.064,.154,z+.0008),(.061,.156,z+.0008),(.056,.154,z+.0008),(.056,.117,z+.0008)],.00065)
    flush()
def desktop():
    global group
    group='Walnut desk'
    supported('top',mahogany,0,(NEAR+BACK)*.5,TOP-.078,1.66,BACK-NEAR,.078,TOP-.078,.005)
    for z in [TOP-.013,TOP-.061]:
        box(gold,0,NEAR-.0004,z,1.64,.0015,.002,.00065)
    box(dark,0,NEAR+.045,TOP-.376,1.53,.036,.60,.004)
    for j in range(31):box(wal,-.52+.034*j,NEAR+.024,TOP-.352,.028,.015,.52,.002)
    v=supported('blotter',pad,0,-.396,TOP,.482,.478,.005,TOP,.0024)
    assert abs(v-PAD)<1e-7
    rim(gold,0,-.396,PAD,.465,.456,.013,.00083)
    rim(bronze,0,-.396,PAD,.459,.450,.011,.00033)
    if boss:
        group='Emerald lamp'
        shade(-.315,-.345)
        group='Nameplate'
        nameplate()
        if not os.getenv('REVISION'):pen(.180,-.516)
    else:
        group='Notebook'
        laptop()
        if not os.getenv('REVISION'):pen(-.181,-.518)
    # Use the same cut-glass mesh as VOODOO, with clear water for the office.
    code=(hall.parent/'tumbler.py').read_text('utf8').replace('cube(1, (-16','return root\n    cube(1, (-16')
    code=code.replace("_optic('Whisky')","_optic('Water')").replace('1.355 if drink','1.333 if kind=="Water" else 1.355 if drink')
    ns={};exec(code,ns)
    cup=ns['tumbler'](.306 if boss else -.309,-.518,TOP)
    cup.scale=(.91,.91,.095/.103)
    flush()
    paper_stack()
    surface(s,mahogany,out,'rosewood_veneer_02' if boss else 'american_walnut_veneer',1.18,.72,.15,.35,(.249,.121,.113) if boss else (.617,.309,.184),.25)
    surface(s,pad,out.parent/'Parallax','fabric_leather_02',.336,1.15,.42,.76,(.14,.36,.33) if boss else (.10,.19,.32),.16)
    surface(s,dark,out,'american_walnut_veneer',.64,.52,.20,.43,(.61,.25,.17))
    for m in (gold,bronze,edge,tea,steel):brushed(m)
    for a in range(2):
        light((-.73+.083*a,.02,1.47),'ffe4be',.67,.054,(-.31,-.34,1))
    # Narrow returns in the curved glass and the fluted brass.
    for o in s.objects:
        if o.type=='LIGHT' and o.data.type=='AREA':
            o.data.shape='RECTANGLE';o.data.size_y=o.data.size*1.41
            o.data.size*=.35 if o.data.size<.1 else .68
            if o.location.y<-.7:o.visible_glossy=False

def verify_supports():
    """Check physical contacts on the meshes after batching and parenting."""
    bpy.context.view_layer.update()
    refs={'Walnut desk / Goatskin':TOP,'Project / Folder':PAD,
          'Crystal | cut flutes and rolled lip':TOP+.004*.095/.103,
          'Coaster | padded leather':TOP}
    if boss:
        refs.update({'Nameplate / Macassar':TOP,'Emerald lamp / ':TOP})
    else:
        refs['Notebook / Anodized graphite']=TOP
    if not os.getenv('REVISION'):refs[('Nameplate' if boss else 'Notebook')+' / Piano black']=PAD
    for name,height in refs.items():
        objs=[o for o in s.objects if o.type=='MESH' and o.name.startswith(name)]
        assert objs,name
        low=min((o.matrix_world@v.co).z for o in objs for v in o.data.vertices)
        print(name,round(1000*(low-height),3),'mm')
        assert abs(low-height)<.0002,(name,low,height)
def props():
    desktop()
    # Group only the moving folder and its printing.
    carrier=obj('Dossier',None)
    for o in list(s.objects):
        if o.name.startswith('Project /') or (o.type=='FONT' and o.location.z>PAPER-.001 and abs(o.location.y)<.2):
            o.parent=carrier
    s.render.use_border=True
    s.render.border_max_y=.60
    s.render.use_crop_to_border=False
    s.render.use_persistent_data=True
    for k in list(map(int,sys.argv[sys.argv.index('--')+4:])) or range(16):
        if k>0:
            s.render.border_min_x=.20;s.render.border_max_x=.80
            s.render.border_min_y=.17;s.render.border_max_y=.38
        x,y,a=pose(boss,ease(k))
        carrier.location=(x,y,0);carrier.rotation_euler.z=a
        s.render.filepath=str(Path(os.getenv('REVISION',out))/f'desk{boss}-{k}.png')
        bpy.ops.render.render(write_still=True)
if layer=='check':
    desktop()
    verify_supports()
if layer=='desk':props()


def room():
    global group
    group='Joinery'
    frame=mat('Blackened steel','192635',.34,.52)
    bookcase=mat('Walnut bookcase','593423',.35)
    suede=mat('Leather chair','452a27' if boss else '1c2a38',.49)
    for x in (-1.09,-.367,.371,1.08):
        box(frame,x,.82,1.6,.049,.10,3.2,.003)
        box(gold,x-.015,.766,1.59,.002,.003,3.1)
    for z in (.64,1.715):
        box(frame,0,.817,z,2.4,.09,.062,.003)
        box(gold,0,.77,z+.022,2.4,.005,.002)
    for j in range(13):
        box(bookcase,0,.726,1.98-j*.036,2.48,.06,.008,.0015)
    box(bookcase,0,.716,.594,2.4,.233,.065,.005)
    box(dark,0,.792,.29,2.4,.112,.58,.004)
    # The backs of the shelf, recessed spot and volumes are offset in Y.
    if boss:
        group='Library'
        x=.761
        box(bookcase,x,.791,1.32,.93,.046,2.64,.002)
        for q in [.29,.323,.97]:
            box(bookcase,q,.587,1.31,.031,.45,2.62,.0025)
            box(gold,q-.008,.359,1.31,.002,.004,2.62,.0008)
        cloths=[mat('Binding '+str(j),c,.51,grain=(280,255,318)) for j,c in enumerate(['4d1f24','54291f','303436','212634','6c3220','24272c','3c463c'])]
        for row,z in enumerate([.471,.855,1.25,1.647,2.052]):
            box(bookcase,x,.56,z-.016,.848,.41,.032,.002)
            box(tea,x,.353,z-.014,.826,.004,.002)
            box(glowstrip,x,.405,z-.036,.755,.013,.004)
            if row:
                light((.503,.355,z-.058),'ffb25f',.94,.18,(.49,.571,z-.294))
            start=.344
            if row==1:
                for j in range(3):
                    w=.219-.009*j
                    base=z+.044*j
                    for k in (0,.040):
                        box(cloths[3+j],start+w/2,.567,base+.002+k,w,.248,.004,.0013,a=-.025*j)
                    box(ivory,start+w/2,.567,base+.022,w-.007,.24,.036,.0008,a=-.025*j)
                    box(cloths[3+j],start+w/2,.445,base+.022,w,.011,.044,.004,a=-.025*j)
                tube(gold,start+.102,.542,z+.132,.068,.011,48)
                bead(bronze,start+.102,.542,z+.204,.063)
                start+=.256
            while start<.889:
                depth=U(.164,.236)
                width=U(.031,.055);height=U(.211,.319)
                m=rng.choice(cloths)
                cx=start+width/2
                y=.694-depth
                assert z+height<z+.333
                supported('volume',ivory,cx,y+depth*.5,z+.002,width-.006,depth-.011,height-.004,z+.002,.0008)
                for side in (-1,1):
                    box(m,cx+side*(width*.5-.00115),y+depth/2,z+height*.5,.0023,depth,height,.0007)
                supported('spine',m,cx,y,z,width,.014,height,z,.003)
                for h in (.014,.019,height-.023,height-.07):
                    box(gold,cx,y-.0071,z+h,width-.004,.0005,.0013,.00024)
                letters(rng.choice(['I','II','IV','XI','V','III']),tea,(cx,y-.0075,z+.046),.014,(pi/2,0,0))
                for h in range(3):
                    box(tea,cx,y-.0075,z+height-.041-h*.004,U(.012,.024),.0005,.0014)
                start+=width+.001
    group='Chair'
    supported('seat',suede,0,.056,.365,.552,.48,.085,.365,.025)
    box(suede,0,.202,.878,.555,.108,.82,.051)
    for k in range(7):
        x=(k-3)*.07
        box(suede,x,.149,.894,.071,.062,.748,.029)
        for y in (.976,1.135):
            bead(mid,x,.117,y,.008)
    for side in (-1,1):
        box(suede,side*.26,.147,.878,.05,.106,.773,.024)
        pipe(welt,[(side*.261,.092,.52),(side*.261,.092,1.224),(side*.248,.109,1.25)],.0014)
    flush()
    surface(s,bookcase,out,'american_walnut_veneer',.82,.52,.22,.46,(.88,.41,.19))
    surface(s,suede,out.parent/'Parallax','brown_leather',.43,1.07,.33,.68,(.81,.49,.43) if boss else (.124,.294,.49))
    light((-.77,.12,1.71),'ff925f',11,.42,(.05,.165,1.05))
    if boss:light((-.31,-.27,1.14),'ffb75a',2,.16)
    s.render.filepath=str(out/f'back{boss}.png')
    bpy.ops.render.render(write_still=True)
if layer=='room':room()
