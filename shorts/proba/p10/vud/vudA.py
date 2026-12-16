#!/usr/bin/env python3
"""«Духless» · проба места: клуб VOODOO — битком → рубильник → голые стены (15.12).
Вариант А: 3D-движок ChatGPT (shorts/nightfabel/overnight/engine.py из main, ModernGL) + наша обработка «как улица»:
несколько ламп с тенями (проход на лампу, сумма), объёмный свет в дымке, отражения на полу, блум, пыль, глубина резкости.
В его шейдер добавлено только три выключателя: конус прожектора, свечение и «небо» в отражениях по проходам.

  python3 vudA.py <папка кадров> [кадры: 0-239 | 30,120,200] [--scale .5] [--jobs 4]
Движок берётся из origin/main (git show) в ~/.cache/vud/nf, либо NF=<папка overnight>.
Нужны: moderngl 5.13, glcontext, numpy, opencv, scipy, Pillow; под Linux — EGL (apt install libegl1 libegl-mesa0)."""
import os, sys, subprocess, time, argparse
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))


def nf_dir():
    d = os.environ.get('NF')
    if d: return d
    d = os.path.expanduser('~/.cache/vud/nf'); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, 'engine.py')
    if not os.path.exists(f):
        src = subprocess.run(['git', '-C', REPO, 'show', 'origin/main:shorts/nightfabel/overnight/engine.py'], capture_output=True, check=True).stdout
        open(f, 'wb').write(src)
    return d


sys.path.insert(0, nf_dir()); sys.path.insert(0, HERE)
import engine as EN


def _patch(s, a, b):
    assert a in s, a
    return s.replace(a, b)


EN.fs = _patch(EN.fs, 'uniform float time,haze;', 'uniform float time,haze,emk,envk,sc0,sc1,fspec;\nuniform vec3 sdir;')
EN.fs = _patch(EN.fs, 'if(K==8){base*=1.+grain.r*.18+cloud*.19;spec=.028;rim=.045;}',
               'if(K==8){base*=1.+grain.r*.18+cloud*(.19+fspec*.4);spec=.028+fspec;hard=18.+fspec*160.;rim=.045;}')
EN.fs = _patch(EN.fs, 'vec3 lit=light*sh*fall;', 'vec3 lit=light*sh*fall*smoothstep(sc0,sc1,dot(normalize(P-key),sdir));')
EN.fs = _patch(EN.fs, ' if(K==3||K==5||K==7){', ' if((K==3||K==5||K==7)&&envk>0.){')
EN.fs = _patch(EN.fs, ' if(K>=10)c=base*(float(K)-9.)*.87;', ' if(K>=10)c=base*(float(K)-9.)*.87*emk;')

import vud_scene as SC

GVS = """#version 330
uniform mat4 vp,model;
in vec3 pos; in float kind;
out vec3 P; flat out float K;
void main(){P=(model*vec4(pos,1)).xyz;K=kind;gl_Position=vp*vec4(P,1);}"""
GFS = """#version 330
in vec3 P; flat in float K; out vec4 o;
void main(){o=vec4(P,K);}"""


class Eng(EN.Engine):
    """Его Engine: та же геометрия и шейдер; кадр — во float с MSAA, плюс G-буфер (положение и материал пикселя)."""

    def __init__(s, w, h, atlas, ms=4):
        super().__init__(w, h, atlas)
        c = s.ctx
        s.cfb = c.framebuffer([c.renderbuffer((w, h), 4, samples=ms, dtype='f4')], c.depth_renderbuffer((w, h), samples=ms))
        s.rfb = c.framebuffer([c.renderbuffer((w, h), 4, dtype='f4')])
        s.gfb = c.framebuffer([c.renderbuffer((w, h), 4, dtype='f4')], c.depth_renderbuffer((w, h)))
        s.gp = c.program(vertex_shader=GVS, fragment_shader=GFS)
        s.gv = {}

    def add(s, key, m):
        super().add(key, m)
        v, i = s.geo[key][2], s.geo[key][3]
        s.gv[key] = s.ctx.vertex_array(s.gp, [(v, '3f 24x f 8x', 'pos', 'kind')], i)

    def alias(s, name, base):
        s.geo[name] = s.geo[base]; s.gv[name] = s.gv[base]

    def setcam(s, eye, tgt, fov, roll):
        s.vp = EN.perspective(fov, s.w / s.h, .03, 120) @ EN.tr(rot=(0, 0, roll)) @ EN.view(eye, tgt)
        s.eye = np.asarray(eye, float)

    def gpass(s, parts):
        s.gfb.use(); s.gfb.clear(0, 0, 0, -1)
        s.gp['vp'].write(s.vp.T.astype('f4').tobytes())
        for n, (m, _) in parts.items():
            s.gp['model'].write(m.T.astype('f4').tobytes()); s.gv[n].render()
        return np.frombuffer(s.gfb.read(components=4, dtype='f4'), np.float32).reshape(s.h, s.w, 4)[::-1]

    def lpass(s, parts, ps, t=0., mirror=False):
        p = s.p
        key = np.asarray(ps['key'], float); focus = np.asarray(ps['focus'], float) + (1e-3, 0, 1e-3)
        Mm = np.diag([1., -1., 1., 1.]) if mirror else np.eye(4)
        sdir = np.asarray(ps.get('sdir', (0, -1, 0)), float)
        if mirror:
            key = key * (1, -1, 1); focus = focus * (1, -1, 1); sdir = sdir * (1, -1, 1)
        sp = EN.perspective(ps.get('cone', 90), 1, ps.get('near', .22), 65) @ EN.view(key, focus)
        s.sh.use(); s.sh.clear()
        for n, (m, _) in parts.items():
            s.s['m'].write((sp @ Mm @ m).T.astype('f4').tobytes()); s.geo[n][1].render()
        s.cfb.use(); s.cfb.clear(0, 0, 0, 1.)
        U = dict(eye=tuple(s.eye), key=tuple(key), light=tuple(np.asarray(ps['light'], float)), fill=tuple(ps.get('fill', (0, 0, 0))),
                 tint=tuple(ps.get('tint', (0, 0, 0))), time=float(t), mode=0, air=(0., 0., 0.), haze=0., envk=float(ps.get('envk', 0)),
                 sdir=tuple(sdir), sc0=float(ps.get('sc0', -2.)), sc1=float(ps.get('sc1', -1.9)), fspec=float(ps.get('fspec', 0.)))
        for k, v in U.items():
            if k in p: p[k].value = v
        p['vp'].write(s.vp.T.astype('f4').tobytes()); p['sp'].write(sp.T.astype('f4').tobytes())
        em = float(ps.get('emk', 0))
        for n, (m, e) in parts.items():
            p['emk'].value = em * float(e)
            p['model'].write((Mm @ m).T.astype('f4').tobytes()); s.geo[n][0].render()
        s.ctx.copy_framebuffer(s.rfb, s.cfb)
        return np.frombuffer(s.rfb.read(components=3, dtype='f4'), np.float32).reshape(s.h, s.w, 3)[::-1].copy()


# ---------------- обработка «как улица» ----------------
def smooth_noise(seed, n=512, k=24):
    rng = np.random.default_rng(seed)
    a = rng.random((k, k)).astype(np.float32)
    a = cv2.resize(np.tile(a, (2, 2)), (2 * n, 2 * n), interpolation=cv2.INTER_CUBIC)[n // 2:n // 2 + n, n // 2:n // 2 + n]
    a = cv2.GaussianBlur(a, (0, 0), n / k * .35)
    return (a - a.min()) / (a.max() - a.min())


NZ = smooth_noise(1)
NZ2 = smooth_noise(2, 512, 60)


def sample(tex, u, v):
    n = tex.shape[0]
    return cv2.remap(tex, ((u * n) % n).astype(np.float32), ((v * n) % n).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


def ssm(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def ign(h, w):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return np.modf(52.9829189 * np.modf(.06711056 * x + .00583715 * y)[0])[0]


def ray_dirs(vp, eye, h, w):
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xs + .5) / w * 2 - 1; ny = 1 - (ys + .5) / h * 2
    q = np.stack([nx, ny, np.ones_like(nx), np.ones_like(nx)], -1) @ np.linalg.inv(vp).T
    d = q[..., :3] / q[..., 3:] - eye
    return (d / np.linalg.norm(d, axis=-1, keepdims=True)).astype(np.float32)


def cone_iv(eye, d, L, D, cos2, tmax):
    """Отрезок луча внутри конуса прожектора (вершина L, ось D): t0, t1; пусто — t1 <= t0."""
    CO = (eye - L).astype(np.float32); D = D.astype(np.float32)
    dD = (d * D).sum(-1); COD = float(CO @ D); dCO = (d * CO).sum(-1); COCO = float(CO @ CO)
    a = dD * dD - cos2; b = 2 * (dD * COD - cos2 * dCO); c = COD * COD - cos2 * COCO
    disc = b * b - 4 * a * c; sq = np.sqrt(np.maximum(disc, 0))
    with np.errstate(divide='ignore', invalid='ignore'):
        r1 = (-b - sq) / (2 * a); r2 = (-b + sq) / (2 * a)
    lo, hi = np.minimum(r1, r2), np.maximum(r1, r2)
    ok = disc >= 0
    v1 = ok & (lo > 0) & ((dD * lo + COD) > 0)
    v2 = ok & (hi > 0) & ((dD * hi + COD) > 0)
    inside = COD > 0 and COD * COD >= cos2 * COCO
    if inside:
        t0 = np.zeros_like(tmax); t1 = np.where(v1, lo, np.where(v2, hi, tmax))
    else:
        t0 = np.where(v1, lo, np.where(v2, hi, np.inf)); t1 = np.where(v1 & v2, hi, tmax)
    t0 = np.clip(np.nan_to_num(t0, nan=np.inf, posinf=np.inf), 0, None); t1 = np.minimum(np.nan_to_num(t1, nan=0), tmax)
    return t0, t1


def dens(X, t, full):
    den = .62 + .7 * sample(NZ, X[..., 0] * .085 + t * .018, X[..., 2] * .07 + X[..., 1] * .03 - t * .008)
    den *= .82 + .36 * sample(NZ2, X[..., 0] * .3 - t * .03, X[..., 2] * .3 + X[..., 1] * .2)
    if full:
        inside = (np.abs(X[..., 0]) < 3.) & (X[..., 2] < -4.) & (X[..., 2] > -23.5)
        den *= np.where(inside, .35 + .65 * ssm(1.25, 2.05, X[..., 1]), 1.)
    return den


def march(eye, dirs, dl, vol, sigma, t, full, steps=32, scat=.024):
    """Свет в дымке: прожектора — точно по отрезку внутри конуса (без «бусин»), лампы — шагами по лучу."""
    h, w, _ = dirs.shape
    acc = np.zeros((h, w, 3), np.float32)
    if not vol: return acc
    L = np.minimum(dl, 50.).astype(np.float32)
    jit = ign(h, w); E = eye.astype(np.float32)

    def add(s, ds, v):
        X = E + dirs * s[..., None]
        d = X - v['pos'].astype(np.float32); r2 = (d * d).sum(-1); r = np.sqrt(r2) + 1e-5
        cosT = -(d * dirs).sum(-1) / r
        k = dens(X, t, full) * np.exp(-sigma * s) * ds * scat * (.55 + 1.7 * np.maximum(cosT, 0) ** 4) * v['k'] / (1 + .32 * r2)
        if v['c0'] > -1.5:
            k *= ssm(v['c0'], v['c1'], (d * v['dir'].astype(np.float32)).sum(-1) / r)
        return k[..., None] * v['col'].astype(np.float32)

    omni = [v for v in vol if v['c0'] <= -1.5 and np.max(v['col']) > 0]
    spot = [v for v in vol if v['c0'] > -1.5 and np.max(v['col']) > 0]
    dt = L / steps
    for i in range(steps if omni else 0):
        s = (i + jit) * dt
        for v in omni: acc += add(s, dt, v)
    for v in spot:
        t0, t1 = cone_iv(E, dirs, v['pos'], v['dir'], v['c0'] ** 2, L)
        span = np.maximum(t1 - t0, 0); live = span > 0
        if not live.any(): continue
        n = 20; ds = span / n
        for k in range(n):
            s = np.where(live, t0 + (k + jit) * ds, 0)
            acc += add(s, ds, v) * live[..., None]
    return acc


def radial(img, lx, ly, n=30, span=.65, decay=.955):
    h, w = img.shape[:2]; out = np.zeros_like(img); tot = 0
    for i in range(n):
        a = span * i / n; M = np.float32([[1 - a, 0, lx * a], [0, 1 - a, ly * a]])
        wgt = decay ** i
        out += cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) * wgt; tot += wgt
    return out / tot


def project(vp, P, W, H):
    q = np.c_[np.asarray(P, np.float64), np.ones(len(P))] @ vp.T
    z = q[:, 3]; xy = q[:, :2] / z[:, None]
    return (xy[:, 0] + 1) * W / 2, (1 - xy[:, 1]) * H / 2, z


DUST0 = np.random.default_rng(4).uniform([-4.8, .1, -26.5], [4.8, 5.9, 3.5], (2600, 3))
DUSTV = np.random.default_rng(5).normal(0, 1, (2600, 3)) * (.035, .02, .035) + (.012, -.004, .0)


def dust(st, dist, W, H, vp):
    t = st['t']; vol = st['vol']
    P = DUST0 + DUSTV * t + .06 * np.sin(t * .7 + DUST0[:, [2, 0, 1]] * 3)
    b = np.zeros((len(P), 3))
    for v in vol:
        d = P - v['pos']; r2 = (d * d).sum(1); r = np.sqrt(r2) + 1e-5
        k = v['k'] / (1 + .32 * r2)
        if v['c0'] > -1.5: k = k * ssm(v['c0'], v['c1'], (d @ v['dir']) / r)
        b += k[:, None] * v['col'][None]
    x, y, z = project(vp, P, W, H)
    ok = (z > .2) & (x >= 0) & (x < W - 1) & (y >= 0) & (y < H - 1)
    x, y, z, b, P = x[ok], y[ok], z[ok], b[ok], P[ok]
    dd = np.linalg.norm(P - st['eye'], axis=1)
    vis = dd < dist[y.astype(int), x.astype(int)] + .05
    x, y, dd, b = x[vis], y[vis], dd[vis], b[vis]
    near = np.zeros((H, W, 3), np.float32); far = np.zeros((H, W, 3), np.float32)
    amp = (.012 * st['fog']['dust']) * (1.6 / np.maximum(dd, .6)) ** 1.15
    for layer, sel in ((far, dd >= 2.2), (near, dd < 2.2)):
        xi = x[sel].astype(int); yi = y[sel].astype(int)
        np.add.at(layer, (yi, xi), (b[sel] * amp[sel, None]).astype(np.float32))
    return cv2.GaussianBlur(far, (0, 0), .9) * 3.2 + cv2.GaussianBlur(near, (0, 0), 7) * 60


def softclip(x, k=.72):
    return np.where(x < k, x, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k))))


GRAIN = np.random.default_rng(8).normal(0, 1, (6, 1920 // 2, 1080 // 2)).astype(np.float32)


def post(st, C, G, Cr, vp, fi):
    H, W = C.shape[:2]
    eye = st['eye']; full = st['full']; t = st['t']; fog = st['fog']
    P = G[..., :3]; K = G[..., 3]
    dv = P - eye; dist = np.sqrt((dv * dv).sum(-1)); dist[K < -.5] = 80.
    # пол: глянец (зал) или лужи (стройка) — отражение отдельным проходом зеркального мира
    fl = cv2.GaussianBlur((np.abs(K - 8) < .1).astype(np.float32), (0, 0), 1.)
    cosv = np.abs(dv[..., 1]) / np.maximum(dist, 1e-3)
    F = .03 + .97 * (1 - cosv) ** 5
    if full and not st.get('dark'):
        gl = .62 * (.72 + .5 * sample(NZ, P[..., 0] * .06, P[..., 2] * .05))
        Rb = cv2.GaussianBlur(Cr, (0, 0), sigmaX=2.2, sigmaY=8)
        C = C + (fl * gl * F * 1.25)[..., None] * Rb
    else:
        # лужи — мокрые пятна с отражением; затемнение слабое, иначе на полу «грязь»
        pud = ssm(.56, .64, sample(NZ, P[..., 0] * .045 + .3, P[..., 2] * .028))
        gl = .12 + .85 * pud
        Rb = cv2.GaussianBlur(Cr, (0, 0), sigmaX=1.0, sigmaY=3.5)
        C = C * (1 - (fl * pud * .16)[..., None]) + (fl * gl * F * 1.5)[..., None] * Rb
    # дымка по глубине
    Tr = np.exp(-fog['sigma'] * np.minimum(dist, 60))
    C = C * Tr[..., None] + fog['col'][None, None].astype(np.float32) * (1 - Tr)[..., None]
    # объёмный свет (лучи прожекторов, ореолы ламп) — в 1/6 разрешения
    h2, w2 = H // 6, W // 6
    dl = dist[:h2 * 6, :w2 * 6].reshape(h2, 6, w2, 6).min((1, 3))
    V = march(eye, ray_dirs(vp, eye, h2, w2), dl, st['vol'], fog['sigma'], t, full and not st.get('dark'))
    V = cv2.GaussianBlur(cv2.resize(V, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 3)
    C = C + np.maximum(V, 0)
    # лучи от сцены сквозь толпу
    if full and not st.get('dark'):
        lx, ly, lz = project(vp, [(0, 3.2, -25.6)], W, H)
        em = np.maximum(C - .3, 0) * (dist > 21)[..., None]
        e4 = cv2.resize(em, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        C = C + cv2.resize(radial(e4, lx[0] / 4, ly[0] / 4), (W, H)) * np.float32((.4, .22, .45))
    # пыль в свете
    if st['fog']['dust'] > 0: C = C + dust(st, dist, W, H, vp)
    # глубина резкости: ближний план мягкий
    coc = np.clip((2.3 - dist) / 1.5, 0, 1).astype(np.float32)
    coc = np.maximum(coc, cv2.GaussianBlur(coc, (0, 0), 14) * 1.3).clip(0, 1)
    if coc.max() > .02:
        B1 = cv2.GaussianBlur(C, (0, 0), 5); B2 = cv2.GaussianBlur(C, (0, 0), 14)
        a = np.clip(coc * 2, 0, 1)[..., None]; b2 = np.clip(coc * 2 - 1, 0, 1)[..., None]
        C = C * (1 - a) + (B1 * (1 - b2) + B2 * b2) * a
    cf = (np.clip((dist - 16) / 22, 0, 1) * .55).astype(np.float32)[..., None]
    C = C * (1 - cf) + cv2.GaussianBlur(C, (0, 0), 1.3) * cf
    # блум
    br = np.maximum(C - .8, 0); acc = np.zeros_like(C)
    for k, w_ in ((2, .55), (4, .42), (8, .32), (16, .24), (32, .16)):
        d = cv2.GaussianBlur(cv2.resize(br, (W // k, H // k), interpolation=cv2.INTER_AREA), (0, 0), 1.6)
        acc += cv2.resize(d, (W, H), interpolation=cv2.INTER_LINEAR) * w_
    C = C + acc * (.55 if full else .45)
    # тон, цвет, виньетка, зерно
    C = softclip(np.maximum(C, 0) * fog.get('exp', 1.))
    lum = (C * (.3, .55, .15)).sum(-1, keepdims=True)
    if full:
        C = lum + (C - lum) * 1.1
        C = C * (1, .97, 1.04) + (.006, .0, .014) * (1 - C)
    else:
        C = lum + (C - lum) * .82
        C = C * np.where(lum > .45, np.float32((1.03, 1., .95)), np.float32((.96, 1., 1.06))) + np.float32((.004, .007, .012)) * (1 - C)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = ((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .47) / (H * .62)) ** 2
    C = C * (1 - .55 * np.clip(rr, 0, 1.6) ** 1.25)[..., None]
    g = cv2.resize(GRAIN[fi % 6], (W, H), interpolation=cv2.INTER_LINEAR)
    g = np.roll(g, (fi * 37) % H, 0)
    C = C + (g * (.016 + .02 * (1 - np.clip(lum[..., 0], 0, 1))))[..., None]
    return np.clip(C * 255 + .5, 0, 255).astype(np.uint8)


# ---------------- рендер ----------------
def setup(W, H):
    e = Eng(W, H, SC.atlas_img())
    for k, m in SC.meshes().items(): e.add(k, m)
    for n, b in SC.aliases().items(): e.alias(n, b)
    return e


def frame(e, fi, W, H):
    t = fi / SC.FPS
    st = SC.state(t)
    e.setcam(st['eye'], st['tgt'], st['fov'], st['roll'])
    if 'ledF' in st['parts']:
        e.atlas.write(SC.led_tile(min(t, SC.T_CUT)).tobytes(), viewport=(1024, 0, 512, 512)); e.atlas.build_mipmaps()
    parts = st['parts']
    G = e.gpass(parts)
    C = np.zeros((H, W, 3), np.float32)
    for i, ps in enumerate(st['passes']):
        if i > 0 and np.max(ps['light']) <= 0: continue
        C += e.lpass(parts, ps, t)
    floor = {k: v for k, v in parts.items() if not k.startswith('floor')}
    Cr = e.lpass(floor, st['passes'][0], t, mirror=True)
    return post(st, C, G, Cr, e.vp, fi)


def run(out, frames, scale, job=None):
    W, H = int(round(1080 * scale)) // 2 * 2, int(round(1920 * scale)) // 2 * 2
    e = setup(W, H)
    for fi in frames:
        t0 = time.time()
        img = frame(e, fi, W, H)
        cv2.imwrite(os.path.join(out, f'f{fi:04d}.png'), img[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 1])
        print(f'[{job}] кадр {fi} — {time.time() - t0:.1f} с', flush=True)


def parse(s):
    if '-' in s and ',' not in s:
        a, b = map(int, s.split('-')); return list(range(a, b + 1))
    return [int(x) for x in s.split(',')]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('frames', nargs='?', default='0-239')
    ap.add_argument('--scale', type=float, default=1.); ap.add_argument('--jobs', type=int, default=1)
    ap.add_argument('--job', type=int, default=-1)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    fr = parse(a.frames)
    if a.job >= 0:
        run(a.out, fr[a.job::a.jobs], a.scale, a.job)
    elif a.jobs > 1:
        ps = [subprocess.Popen([sys.executable, __file__, a.out, a.frames, '--scale', str(a.scale), '--jobs', str(a.jobs), '--job', str(j)],
                               env=dict(os.environ, LP_NUM_THREADS='1')) for j in range(a.jobs)]
        sys.exit(max(p.wait() for p in ps))
    else:
        run(a.out, fr, a.scale)
