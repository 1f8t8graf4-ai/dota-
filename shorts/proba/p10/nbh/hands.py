"""Кисти nightB из готовой 3D-руки (CC0, nachala/nabor/pod): рисуем плоско в два тона nightB с линией и контровым
и ставим туда, где старая gHand рисовала «сосиску».

python nbh/hands.py <папка из shots_h.mjs> <выход-папка> [поза-на-столе] [поза-поднятая]
"""
import os, sys, json, glob
from math import atan2, sin, cos, radians, sqrt, pi
NBH = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(NBH, '..', '..', '..', 'nightfabel', 'podpis3d'))
import numpy as np, cv2
from base import *
HPOD = os.environ.get('HPOD') or os.path.normpath(os.path.join(NBH, '..', '..', '..', 'nightfabel', 'nachala', 'nabor', 'pod'))
OL = (12, 15, 23)          # линия nightB
RIM = '#dcecff'            # контровой nightB
EL = 50.0                  # камера смотрит на стол сверху под этим углом
HM = {}


def mesh(name):
    if name not in HM:
        z = np.load(f'{HPOD}/mesh/{name}.npz')
        v, t, g = z['v'].astype('f8'), z['t'].astype('i4'), z['g']
        HM[name] = (v, t, g)
    return HM[name]


REF = float(mesh('open1')[0][:, 1].max())   # от запястья до кончика среднего пальца


def hexc(s):
    s = s.lstrip('#')
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def mixc(a, b, k):
    return '%02x%02x%02x' % tuple(int(round(x + (y - x) * k)) for x, y in zip(hexc(a), hexc(b)))


def render_hand(pose, left, R, cam_fwd, col, sh, ppm, L, cut=-0.006, ss=2):
    """кисть (поза, левая/правая, поворот R: оси кисти -> мир) с камерой по cam_fwd; ppm — пикселей на метр.
    Возвращает RGBA (без премультипликации) и где в картинке запястье."""
    if isinstance(pose, str):
        v, t, g = mesh(pose)
    else:
        va, t, g = mesh(pose[0])
        v = va * (1 - pose[2]) + mesh(pose[1])[0] * pose[2]
    keep = np.all(v[t][:, :, 1] > cut, axis=1)
    t, g = t[keep], g[keep]
    if left:
        v = v * [-1, 1, 1]
        t = t[:, ::-1]
    P = v @ R.T + np.array([0, 0, 5.0])   # земля рендера далеко внизу: ни горизонта, ни тени на ней
    used = np.unique(t)
    lo, hi = P[used].min(0), P[used].max(0)
    at = (lo + hi) / 2
    f = np.asarray(cam_fwd, 'f8'); f /= np.linalg.norm(f)
    rt = np.cross(f, [0, 0, 1.0]); rt /= np.linalg.norm(rt)
    up = np.cross(rt, f)
    corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) - at
    hw, hh = np.abs(corners @ rt).max() + 0.012, np.abs(corners @ up).max() + 0.012
    W_, H_ = int(2 * hw * ppm * ss) // 2 * 2 + 2, int(2 * hh * ppm * ss) // 2 * 2 + 2
    D = 60.0
    fov = 2 * np.degrees(np.arctan((W_ / (ppm * ss) / 2) / D))   # у View угол — по ширине кадра
    E = at - f * D
    n = np.zeros_like(P)
    fn = np.cross(P[t[:, 1]] - P[t[:, 0]], P[t[:, 2]] - P[t[:, 0]])
    for i in range(3):
        np.add.at(n, t[:, i], fn)
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    del MATS[1:], FLG[1:]
    lit = mixc(col, '#000000', 0.05)   # r3 светлит освещённое на ~5 % (высота) — компенсируем
    m_skin = mat(lit, lit, sh.lstrip('#'), '%02x%02x%02x' % OL, col.lstrip('#'), mixc(sh, RIM, 0.55), hard=0, line=0.7, hiw=0.0)
    m_nail = mat(mixc(col, '#ffffff', 0.25), mixc(col, '#ffffff', 0.25), mixc(sh, '#ffffff', 0.15), '%02x%02x%02x' % OL, col.lstrip('#'), mixc(sh, RIM, 0.55), hard=0, line=0.6, hiw=0.0)
    G = np.where(g == 0, m_skin, m_nail).astype('i4')
    out = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=np.zeros((8, 8, 4), 'u1'), GT=np.full((4, 4, 3), bg, 'u1'), gt=np.array([0, 0, 1.0]),
                 SK=np.full((8, 8, 3), bg, 'u1'), sk=np.array([180.0, 90.0, 8 / 360.0]), fog=np.array([0, 0, 0, 1e5, 1.0]),
                 T=t, G=G, O=np.ones(len(t), 'i4'), U=np.full((len(P), 2), -1.0))
        shot = Shot(W_, H_, 1024)
        im = shot.go(View(tuple(E), tuple(at), fov, W_, H_), P, n, s, np.asarray(L, 'f8'), at + np.array([50.0, 0, 0]), 0.2, None, None, (0, 0), (0, 0),
                     np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0]), (0, 0, 0, 0))
        out.append(im[..., :3].astype('f4'))
    a = 1 - np.clip((out[1] - out[0]).mean(2) / 255.0, 0, 1)
    rgb = np.where(a[..., None] > 1e-3, out[0] / np.maximum(a[..., None], 1e-3), 0)
    rgba = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype('f4')
    rgba = cv2.resize(rgba, (W_ // ss, H_ // ss), interpolation=cv2.INTER_AREA)
    # где запястье (начало координат кисти) в картинке
    o = np.array([0, 0, 5.0]) - at
    ax, ay = (W_ / 2 + (o @ rt) * ppm * ss) / ss, (H_ / 2 - (o @ up) * ppm * ss) / ss
    return rgba, (ax, ay)


def despeck(rgba, S):
    """убрать тёмные крапинки (складки на костяшках): маленькие тёмные пятна внутри кисти закрашиваем соседями"""
    a = rgba[..., 3]
    bgr = np.clip(rgba[..., :3], 0, 255).astype('u1')
    lum = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype('f4')
    inside = cv2.erode((a > 230).astype('u1'), np.ones((3, 3), 'u1'))
    med = cv2.medianBlur(bgr, 7)
    dark = ((lum < cv2.cvtColor(med, cv2.COLOR_BGR2GRAY).astype('f4') * 0.72) & (inside > 0)).astype('u1')
    n, lab, st, _ = cv2.connectedComponentsWithStats(dark, 8)
    small = np.zeros_like(dark)
    lim = max(6, int((0.32 * S) ** 2))
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= lim and max(w, h) <= 0.9 * S:
            small[lab == i] = 1
    if small.any():
        small = cv2.dilate(small, np.ones((3, 3), 'u1'))
        bgr = cv2.inpaint(bgr, small, 3, cv2.INPAINT_TELEA)
    out = rgba.copy()
    out[..., :3] = bgr
    return out


def outline(rgba, w=2.0):
    """линия nightB по краю силуэта (снаружи), как gInk"""
    a = rgba[..., 3] / 255.0
    k = int(np.ceil(w)) * 2 + 1
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    d = cv2.dilate((a * 255).astype('u1'), ker).astype('f4') / 255.0
    d = cv2.GaussianBlur(d, (0, 0), 0.6)
    ring = np.clip(d - a, 0, 1)
    out = rgba.copy()
    for i, c in enumerate(OL[::-1]):
        out[..., i] = (rgba[..., i] * a + c * ring) / np.maximum(a + ring, 1e-3)
    out[..., 3] = np.clip(a + ring, 0, 1) * 255
    return out


def place(frame, rgba, x, y, shadow=None):
    """RGBA в кадр так, чтобы точка (0,0) картинки была в (x, y)"""
    H, W = frame.shape[:2]
    h, w = rgba.shape[:2]
    x0, y0 = int(round(x)), int(round(y))
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb:
        return
    sub = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    a = sub[..., 3:] / 255.0
    if shadow is not None:
        dx, dy, blur, op = shadow
        sa = np.zeros((H, W), 'f4')
        sa[ya:yb, xa:xb] = a[..., 0]
        sa = cv2.GaussianBlur(np.roll(np.roll(sa, dy, 0), dx, 1), (0, 0), blur) * op
        frame[:] = (frame * (1 - sa[..., None]) + np.array([34, 20, 6], 'f4') * sa[..., None])
    frame[ya:yb, xa:xb] = frame[ya:yb, xa:xb] * (1 - a) + sub[..., :3] * a


def sprites(js, outdir, pose_table='open2', pose_up='open1'):
    """спрайты кистей кадра: <t>_<k>.png (кисть + тень) и <t>.json — где их положить (пиксели кадра)"""
    H = json.load(open(js))
    tag = os.path.basename(js)[:-5]
    res = []
    for k, h in enumerate([h for h in H if h['kind'] == 'hand']):
        a_, b_, c_, d_, e_, f_ = h['m']
        S = sqrt(a_ * a_ + b_ * b_)
        ux, uy = a_ * cos(h['ang']) + c_ * sin(h['ang']), b_ * cos(h['ang']) + d_ * sin(h['ang'])
        n_ = sqrt(ux * ux + uy * uy); ux, uy = ux / n_, uy / n_
        wx, wy = a_ * h['x'] + c_ * h['y'] + e_, b_ * h['x'] + d_ * h['y'] + f_
        wx, wy = wx - ux * 1.2 * S, wy - uy * 1.2 * S      # запястье уходит в рукав
        left = h['flip']
        ppm = 1.25 * h['L'] * S / REF
        ang = atan2(uy, ux)
        # лежит на столе (0) … поднята ладонью к камере (1): плавно, без скачка
        x_ = min(max((-sin(ang) - 0.25) / 0.5, 0.0), 1.0)
        up_w = x_ * x_ * (3 - 2 * x_)
        el = radians(EL)
        psi = atan2(-sin(ang) / sin(el), cos(ang))
        Rt = np.stack([np.cross([cos(psi), sin(psi), 0], [0, 0, 1.0]), [cos(psi), sin(psi), 0], [0, 0, 1.0]], 1)
        fu = np.array([cos(ang), 0, -sin(ang)])
        Ru = np.stack([np.cross(fu, [0, 1.0, 0]), fu, [0, 1.0, 0]], 1)
        Rm = Rt * (1 - up_w) + Ru * up_w
        uu, _, vv = np.linalg.svd(Rm)
        R = uu @ vv
        fwd = np.array([0, cos(el), -sin(el)]) * (1 - up_w) + np.array([0, 1.0, -0.02]) * up_w
        table = up_w < 0.5
        pose = pose_table if up_w <= 0 else pose_up if up_w >= 1 else (pose_table, pose_up, up_w)
        L = np.array([-0.75, -0.35, 0.56]) * (1 - up_w) + np.array([-0.75, -0.45, 0.48]) * up_w   # свет из окна слева
        rgba, (ax, ay) = render_hand(pose, left, R, fwd, h['col'], h['sh'], ppm, L, cut=-0.02)
        rgba = outline(despeck(rgba, S), 1.9 * S / 13.7)
        # тень под кистью (как o.cast у старой): мягкая, вниз
        pad = int(3 * S)
        big = np.zeros((rgba.shape[0] + 2 * pad, rgba.shape[1] + 2 * pad, 4), 'f4')
        big[pad:-pad, pad:-pad] = rgba
        if table:
            sa = cv2.GaussianBlur(np.roll(big[..., 3], int(0.8 * S), 0), (0, 0), 0.9 * S) / 255.0 * 0.45
            a = big[..., 3] / 255.0
            out = np.zeros_like(big)
            tot = a + sa * (1 - a)
            for i, cc in enumerate((34, 20, 6)):
                out[..., i] = (big[..., i] * a + cc * sa * (1 - a)) / np.maximum(tot, 1e-4)
            out[..., 3] = tot * 255
            big = out
        f = f'{tag}_{k}.png'
        cv2.imwrite(os.path.join(outdir, f), np.clip(big, 0, 255).astype('u1'))
        res.append(dict(file=f, x=int(round(wx - ax - pad)), y=int(round(wy - ay - pad))))
    json.dump(res, open(os.path.join(outdir, tag + '.json'), 'w'))


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    pt = sys.argv[3] if len(sys.argv) > 3 else 'open2'
    pu = sys.argv[4] if len(sys.argv) > 4 else 'open1'
    for js in sorted(glob.glob(os.path.join(src, '*.json'))):
        sprites(js, dst, pt, pu)
        print(os.path.basename(js))
