"""Лист: готовые позы кисти из набора (nabor/pod/mesh) в рендере танка."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'podpis3d'))
from base import *
from look1 import vnorm, halton

SKIN = mat('f6c9a4', 'e6aa86', '9b6a80', '4a2633', 'fff2e4', 'c88a96', hard=1, line=0.8, hiw=0.5)
NAIL = mat('ffe0cc', 'f2c2aa', 'b48a96', '6a4450', 'ffffff', 'f2c2aa', hard=0, line=0.5)
POD = os.environ['POD']


def main(out, names):
    ims = []
    for nm in names:
        z = np.load(f'{POD}/mesh/{nm}.npz')
        v, t, g = z['v'].astype('f8'), z['t'].astype('i4'), z['g']
        G = np.where(g[np.arange(len(t))] if len(g) == len(t) else 0, NAIL, SKIN) if False else np.where(g == 0, SKIN, NAIL)
        gg = Geo(); gg.o = 1
        gg.add(v, t, G, vnorm(v, t))
        sc = gg.done()
        s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=np.zeros((8, 8, 4), 'u1'), GT=np.full((64, 64, 3), (40, 52, 90), 'u1'),
                 gt=np.array([-20.0, 20.0, 64 / 40.0]), SK=np.full((64, 64, 3), (38, 30, 60), 'u1'), sk=np.array([180.0, 90.0, 64 / 360.0]), fog=np.array([40, 34, 64, 30.0, 80.0]))
        s.update(T=sc['T'], G=sc['G'], O=sc['O'], U=sc['U'])
        V = sc['V'] + [0, 0, 1.0]
        c = V.mean(0)
        W_, H_ = 480, 480
        sh = Shot(W_, H_, 1024)
        E = c + np.array([0.12, -0.10, 0.30])
        im = sh.go(View(E, c, 40, W_, H_), V, sc['N'], s, np.array([-0.5, -0.4, 0.8]), c, 0.3, None, None, (0, 0), (0, 0), np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0]), (0, 0, 0, 0))[..., :3].copy()
        cv2.putText(im, nm, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        ims.append(im)
    rows = [np.concatenate(ims[i:i + 4], 1) for i in range(0, len(ims), 4)]
    rows[-1] = np.pad(rows[-1], ((0, 0), (0, rows[0].shape[1] - rows[-1].shape[1]), (0, 0)))
    cv2.imwrite(out, np.concatenate(rows, 0))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2].split(','))
