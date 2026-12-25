"""Проба: человек из простых объёмов (Body Male - Primitive Stylized) и гранёная голова (Head - Planar), CC0, в рендере танка."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'podpis3d'))
from base import *
from look1 import halton

SKIN = mat('f6c7a0', 'e7a982', '8e6378', '4a2431', 'fff0e0', 'c4848f', hard=1, line=0.85, hiw=0.5)
SHIRT = mat('f6f7fb', 'e2e5f0', '8c8fb6', '373a5a', 'ffffff', 'b5b9d8', hard=1, line=0.85, hiw=0.6)
PANTS = mat('4a4f6a', '363a52', '1a1c2c', '0a0b14', '9aa2c8', '4a5070', hard=1, line=0.85, hiw=0.5)
EYEM = mat('f2eee9', 'e2ddd8', '9a93ac', '3a3448', 'ffffff', 'c9c6dc', hard=0, line=0.6, hiw=0.9)


def flat(g, v, t, m):
    V = v[t].reshape(-1, 3)
    n = np.cross(V[1::3] - V[0::3], V[2::3] - V[0::3])
    N = np.repeat(n, 3, axis=0)
    g.add(V, np.arange(len(V)).reshape(-1, 3), m, N)


def main(npz, out):
    Z = np.load(npz)
    names = sorted({k.split('|')[0] for k in Z.files})
    g = Geo()
    off = None
    for i, nm in enumerate(names):
        if nm == 'Head - Planar':
            continue
        v, t = Z[nm + '|v'].astype('f8'), Z[nm + '|t']
        m = SKIN if any(s in nm for s in ('head', 'neck', 'hand', 'finger', 'thumb', 'nose', 'ear', 'eyelid')) else EYEM if 'eye_' in nm else PANTS if any(s in nm for s in ('leg', 'pelvis', 'foot', 'toe')) else SHIRT
        g.o = 1 + i
        flat(g, v, t, m)
    sc = g.done()
    V = sc['V']
    off = np.array([-(V[:, 0].min() + V[:, 0].max()) / 2, -(V[:, 1].min() + V[:, 1].max()) / 2, -V[:, 2].min()])
    sc['V'] = V + off
    hz = sc['V'][:, 2].max()
    # отдельно гранёная голова рядом
    g2 = Geo(); g2.o = 90
    v, t = Z['Head - Planar|v'].astype('f8'), Z['Head - Planar|t']
    v = v - v.mean(0)
    v = v * (0.26 / (v[:, 2].max() - v[:, 2].min()))
    flat(g2, v + [0.9, 0, hz - 0.13], t, SKIN)
    s2 = g2.done()
    allV = np.concatenate([sc['V'], s2['V']]); allN = np.concatenate([sc['N'], s2['N']])
    T = np.concatenate([sc['T'], s2['T'] + len(sc['V'])]); G = np.concatenate([sc['G'], s2['G']]); O = np.concatenate([sc['O'], s2['O']]); U = np.concatenate([sc['U'], s2['U']])
    s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=np.zeros((8, 8, 4), 'u1'), GT=np.full((64, 64, 3), (40, 52, 90), 'u1'),
             gt=np.array([-20.0, 20.0, 64 / 40.0]), SK=np.full((64, 64, 3), (38, 30, 60), 'u1'), sk=np.array([180.0, 90.0, 64 / 360.0]), fog=np.array([40, 34, 64, 30.0, 80.0]), T=T, G=G, O=O, U=U)
    W_, H_ = 720, 1280
    sh = Shot(W_, H_, 2048)
    L = np.array([-0.55, -0.62, 0.56])
    lamp = np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0])
    ims = []
    for E, at, fov in (((0.25, -3.8, 1.2), (0.25, 0, 1.0), 36), ((0.55, -0.85, hz - 0.08), (0.0, 0, hz - 0.12), 26), ((1.25, -0.75, hz - 0.1), (0.9, 0, hz - 0.13), 24)):
        acc = np.zeros((H_, W_, 4), 'u4'); n = 4
        for i in range(n):
            acc += sh.go(View(E, at, fov, W_, H_), allV, allN, s, L, np.array([0.3, 0, 1.0]), 1.8, None, None,
                         (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, (0, 0, 0, 0))
        ims.append(((acc + n // 2) // n).astype('u1')[..., :3])
    cv2.imwrite(out, np.concatenate(ims, 1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
