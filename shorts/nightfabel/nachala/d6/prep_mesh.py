"""Урезанный набор людей для репозитория: только нужные формы, вещи и рисунки. Исходники — MakeHuman, CC0. python prep_mesh.py"""
import os, shutil, sys
import numpy as np
import chel

used = set()
_t = chel.target
_c = {"telo.npz": 1}  # тело chel.py читает раньше, чем мы начинаем запоминать


def target(V, name, w):
    if abs(w) > 1e-6:
        used.add(name)
    return _t(V, name, w)


chel.target = target
_l = np.load


def load(f, *a, **k):
    _c[os.path.basename(str(f))] = 1
    return _l(f, *a, **k)


np.load = load
import cv2

_i = cv2.imread
pics = set()


def imread(f, *a):
    pics.add(f)
    return _i(f, *a)


cv2.imread = imread
from tolpa import *

E_ = dict(smile=.5, open=.5, sad=.5, press=.5, purse=.5, part=.5, browup=.5, browin=.5, browdn=.5, browL=.5, browR=.5, lid=.5, wide=.5, squint=.5, nose=.5, teeth=.5, down=.5)
tx = Tex(6144, 8192)
L_ = [kto(q, 0) for q in CAST]
for m in L_:  # сперва все лица на лист, потом сетки
    m.look["tk"] = 1.6
    m.tex(tx)
tx.done()
for m in L_:
    m.mesh(tx, stand(m), E_)
T = chel._T
names = [str(n) for n in T["names"]]
small = {n for i, n in enumerate(names) if n.split("/")[0] in ("cheek", "mouth", "eyes", "eyebrows", "nose", "chin", "head", "neck", "ears", "expression", "forehead")}
keep = [i for i, n in enumerate(names) if n in used or n in small]
o, I, D = [0], [], []
for i in keep:
    a, b = T["off"][i], T["off"][i + 1]
    I.append(T["idx"][a:b]), D.append(T["d"][a:b].astype("f2") if T["d"].dtype != np.int16 else T["d"][a:b])
    o.append(o[-1] + b - a)
out = os.path.join(chel.HERE, "mesh")
os.makedirs(os.path.join(out, "tex"), exist_ok=True)
np.savez_compressed(os.path.join(out, "targets.npz"), names=np.array([names[i] for i in keep]), off=np.array(o, T["off"].dtype), idx=np.concatenate(I), d=np.concatenate(D))
for f in _c:
    if f != "targets.npz" and os.path.exists(os.path.join(chel.DATA, f)):
        shutil.copy(os.path.join(chel.DATA, f), out)
for f in pics:
    if f.startswith(os.path.join(chel.DATA, "tex")):
        shutil.copy(f, os.path.join(out, "tex"))
print(len(keep), "форм,", len(used), "в деле;", sorted(_c), sorted(os.path.basename(p) for p in pics))
