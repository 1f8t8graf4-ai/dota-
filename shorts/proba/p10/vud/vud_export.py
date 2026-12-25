#!/usr/bin/env python3
"""«Духless» · клуб VOODOO — выгрузка сцены для варианта Б (three.js, vudB.js), 15.12.
Та же геометрия и то же время, что у варианта А (vud_scene.py): сетки, атлас, по кадрам — камера, части, свет, дымка.
  python3 vud_export.py <папка>      → geo.bin, geo.json, atlas.png, frames.json
Рендер Б: P10A=<папка> N=240 NW=4 node ../render.mjs vudB - out.mp4"""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vudA import nf_dir  # noqa: E402  (движок ChatGPT нужен только ради класса Mesh)
sys.path.insert(0, nf_dir())
import vud_scene as SC  # noqa: E402


def r4(a):
    return [round(float(x), 4) for x in np.asarray(a, float).ravel()]


def main(out):
    os.makedirs(out, exist_ok=True)
    M = SC.meshes()
    fbuf, ibuf, man = [], [], {}
    fo = io = 0
    for name, m in M.items():
        v, i = m.arrays()
        v = v.astype(np.float32); i = i.astype(np.uint32).reshape(-1, 3)
        k = np.round(v[i[:, 0], 9]).astype(int)
        tex = (v[i[:, 0], 10] > 0).astype(int)
        key = k * 2 + tex
        order = np.argsort(key, kind='stable'); i = i[order]; key = key[order]
        groups = []
        for kk in np.unique(key):
            idx = np.nonzero(key == kk)[0]
            groups.append([int(kk // 2), int(kk % 2), int(idx[0] * 3), int(len(idx) * 3)])
        man[name] = dict(voff=fo, vcount=len(v), ioff=io, icount=i.size, groups=groups)
        fbuf.append(v.ravel()); ibuf.append(i.ravel())
        fo += v.size; io += i.size
    fb = np.concatenate(fbuf).astype('<f4'); ib = np.concatenate(ibuf).astype('<u4')
    with open(os.path.join(out, 'geo.bin'), 'wb') as f:
        f.write(fb.tobytes()); f.write(ib.tobytes())
    json.dump(dict(meshes=man, floats=int(fb.size), aliases=SC.aliases()), open(os.path.join(out, 'geo.json'), 'w'))
    SC.atlas_img().save(os.path.join(out, 'atlas.png'))
    frames = []
    for fi in range(int(SC.DUR * SC.FPS)):
        st = SC.state(fi / SC.FPS)
        parts = [[n, r4(m.T), round(float(e), 3)] for n, (m, e) in st['parts'].items()]
        P = []
        for ps in st['passes']:
            P.append(dict(key=r4(ps['key']), focus=r4(ps['focus']), cone=float(ps.get('cone', 90)), light=r4(ps['light']),
                          tint=r4(ps.get('tint', (0, 0, 0))), fill=r4(ps.get('fill', (0, 0, 0))), sdir=r4(ps.get('sdir', (0, -1, 0))),
                          sc0=float(ps.get('sc0', -2)), sc1=float(ps.get('sc1', -1.9)), emk=float(ps.get('emk', 0))))
        V = [dict(pos=r4(v['pos']), dir=r4(v['dir']), c0=float(v['c0']), c1=float(v['c1']), col=r4(v['col']), k=float(v['k'])) for v in st['vol']]
        fg = st['fog']
        frames.append(dict(t=round(st['t'], 4), eye=r4(st['eye']), tgt=r4(st['tgt']), fov=float(st['fov']), roll=float(st['roll']),
                           full=bool(st['full']), dark=bool(st.get('dark')), parts=parts, passes=P, vol=V,
                           fog=dict(sigma=fg['sigma'], col=r4(fg['col']), dust=fg['dust'], exp=fg.get('exp', 1.))))
    json.dump(dict(frames=frames, cut=SC.T_CUT, bpm=SC.BPM), open(os.path.join(out, 'frames.json'), 'w'), separators=(',', ':'))
    print('ok', out, round(os.path.getsize(os.path.join(out, 'geo.bin')) / 1e6, 1), 'МБ геометрии,',
          round(os.path.getsize(os.path.join(out, 'frames.json')) / 1e6, 1), 'МБ кадров')


if __name__ == '__main__':
    main(sys.argv[1])
