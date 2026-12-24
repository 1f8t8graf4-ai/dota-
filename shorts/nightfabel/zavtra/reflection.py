"""Car pulling away, as seen in the wing mirror."""
import os,sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'estates'))
import vadim as v, cv2
root=Path(os.environ.get('CACHE','/tmp/zv'))/'reflection'
root.mkdir(exist_ok=True)
for f in range(64):
    u=f/64
    t=2.06+u*.44
    v.alley(t,443+117*u,3)
    v.drizzle(f/30,190)
    v.tr(244+62*u,315+100*u, .49/(1+2.6*u),-3+4*u)
    for s in (-1,1):
        v.L('182239',126,(s*81,350),(s*77,665),(s*116,1022))
        v.L('0b1019',69,(s*116,1022),(s*166,1022))
        a=90*(1-u)*math.sin(u*6)
        v.L('27354a',79,(s*154,169),(s*196,331),(s*219+a,480))
        v.L('d1d2cd',63,(s*219+a,470),(s*219+a,495))
        v.E('e3aa78',s*219+a,524,29,44)
    v.suit(t,'A',.28)
    v.pop()
    v.drizzle(f/30,210)
    frame=v.grade(v.C.output())
    cv2.imwrite(str(root/f'{f}.jpg'),frame[:,:,::-1],[1,96])
