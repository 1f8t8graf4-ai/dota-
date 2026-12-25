"""Проба: стилизованное тело из Blender Studio Human Base Meshes (CC0) в рендере танка (podpis3d/r3.py).
python look1.py <папка сеток npz> <выход.png>
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'podpis3d'))
from base import *   # Geo, mat, View, Shot, sky, …

SKIN = mat('f6c9a4', 'e6aa86', '9b6a80', '4a2633', 'fff2e4', 'c88a96', hard=1, line=0.8, hiw=0.5)
SCL = mat('f4f1ee', 'e6e1dc', '9c97b0', '3a3448', 'ffffff', 'c9c6dc', hard=0, line=0.6, hiw=0.9)
IRIS = mat('6b4a36', '4c3224', '2a1a18', '120a0a', 'c9a184', '6b4a36', hard=0, line=0, hiw=0)
PUP = mat('141016', '0c0a0e', '060508', '000000', '6e6a7e', '141016', hard=0, line=0, hiw=0)


def load(d, n):
    z = np.load(os.path.join(d, n + '.npz'))
    return z['v'].astype('f8'), z['t'].astype('i4')


def vnorm(v, t):
    n = np.zeros_like(v)
    fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
    for k in range(3):
        np.add.at(n, t[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


def eye_mats(v, t, fwd=np.array([0, -1.0, 0])):
    c = v.mean(0)
    cen = (v[t[:, 0]] + v[t[:, 1]] + v[t[:, 2]]) / 3 - c
    cos_ = (cen @ fwd) / np.maximum(np.linalg.norm(cen, axis=1), 1e-9)
    return np.where(cos_ > 0.965, PUP, np.where(cos_ > 0.88, IRIS, SCL))


def main(d, out):
    g = Geo()
    v, t = load(d, 'GEO-body_male_stylized')
    off = np.array([-(v[:, 0].min() + v[:, 0].max()) / 2, -(v[:, 1].min() + v[:, 1].max()) / 2, -v[:, 2].min()])
    g.o = 1
    g.add(v + off, t, SKIN, vnorm(v, t))
    for k, nm in enumerate(('GEO-body_male_stylized.eye.L', 'GEO-body_male_stylized.eye.R')):
        ve, te = load(d, nm)
        g.o = 2 + k
        g.add(ve + off, te, eye_mats(ve, te), vnorm(ve, te))
    sc = g.done()
    s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=np.zeros((8, 8, 4), 'u1'), GT=np.full((64, 64, 3), (40, 52, 90), 'u1'),
             gt=np.array([-20.0, 20.0, 64 / 40.0]), SK=np.full((64, 64, 3), (38, 30, 60), 'u1'), sk=np.array([180.0, 90.0, 64 / 360.0]), fog=np.array([40, 34, 64, 30.0, 80.0]))
    s.update(T=sc['T'], G=sc['G'], O=sc['O'], U=sc['U'])
    W_, H_ = 720, 1280
    sh = Shot(W_, H_, 2048)
    L = np.array([-0.62, -0.55, 0.56])
    lamp = np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0])
    ims = []
    for E, at, fov in (((0, -3.6, 1.15), (0, 0, 1.0), 34), ((1.15, -1.0, 1.62), (0, 0, 1.55), 22), ((0.0, -1.0, 1.58), (0, 0, 1.56), 22)):
        acc = np.zeros((H_, W_, 4), 'u4'); n = 4
        for i in range(n):
            im = sh.go(View(E, at, fov, W_, H_), sc['V'], sc['N'], s, L, np.array([0, 0, 1.0]), 1.6, None, None,
                       (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, (0, 0, 0, 0))
            acc += im
        ims.append(((acc + n // 2) // n).astype('u1')[..., :3])
    cv2.imwrite(out, np.concatenate(ims, 1))


def halton(i, b):
    f, r = 1.0, 0.0
    while i:
        f /= b; r += f * (i % b); i //= b
    return r


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
