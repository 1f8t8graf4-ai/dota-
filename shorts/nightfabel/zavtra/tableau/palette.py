"""Drawing coordinates in portrait points. All artwork comes from procedural project sources."""

import sys, os, math, random, json, subprocess
from math import sin, cos, pi
from pathlib import Path
from functools import lru_cache
import cv2, numpy as np, skia as sk

HERE = Path(__file__).resolve().parent
Z = HERE.parent
WORK = Path(os.environ["DUET"]).resolve()
sys.path.insert(0, str(Z / "arc"))
import deal as a
import room
from draw import tr, back, box, el, line, seg, text, glow, show, grad, linear, ring, S, clip

d = a.d
v = a.v
F = a.F
cv2.setNumThreads(1)


def start():
    d.start()
    v.c = v.C.c = d.g


def alpha(k):
    d.g.saveLayerAlpha(None, int(255 * min(1, max(0, k))))


def tint(col, k):
    return f"{round(min(1,max(0,k))*255):02x}" + col


def title(l1, l2="", y=769):
    box(0, y - 116, 540, 1100 - y, grad(y - 116, y + 119, "00040a17", "a3080e1c", "ed080e1c"))
    for j, s in enumerate([l1, l2]):
        if not s:
            continue
        size = min(25, 474 * 1.48 / len(s))
        for dy, c in [(2, "130f19"), (0, "ffcc7b" if j else "fff6e3")]:
            text(s, 270, y + dy + j * 34, size, c, 820)


def cap(i, rows, y=769):
    for start, l in reversed(rows):
        if i >= start:
            if l:
                title(*l.split("|"), y=y)
            break


def poly(c, *pts):
    seg(c, 0, *pts)


def frame():
    return d.out()


def wood(t=0):
    tr(-15, -45, 1.12)
    a.wood(t)
    back()


def button(x, y, w, h):
    box(x + 3, y + 6, w, h, "69071122", 7)
    box(x, y, w, h, linear(x, y, x + w, y + h, "fbd391", "865033", "ebbd73"), 7)
    box(x + 2, y + 2, w - 4, h - 4, "192538", 5)


@lru_cache(10)
def video(path):
    c = cv2.VideoCapture(str(Z / path))
    assert c.isOpened(), path
    return c


def get(path, index):
    c = video(path)
    if round(c.get(1)) != index:
        c.set(1, index)
    ok, im = c.read()
    assert ok, (path, index)
    return im


def raw(i):
    return get("line/Zavtra-Receiver.mp4", i)


def lay(a):
    start()
    show(d.img(a), 0, 0, 540, 960)


def swipe(i, mid, x, y):
    # Pass a foreground upright across the lens, leaving sound continuous.
    w = S(i, mid - 6, mid + 6)
    if w == 0:
        return x()
    if w == 1:
        return y()
    xx = round(1370 * w) - 145
    r = x()
    s = y()
    r[:, : max(0, xx)] = s[:, : max(0, xx)]
    lay(r)
    box(
        xx / 2 - 68,
        0,
        136,
        960,
        linear(
            xx / 2 - 68,
            0,
            xx / 2 + 68,
            0,
            "00060813",
            "ff060813",
            "ff080f1c",
            "ff0b1220",
            "0009121d",
        ),
    )
    return frame()


# Avoid the overloaded keyword constructor per stroke (especially costly on Windows).
def brush(c, width=0):
    p = sk.Paint()
    p.setAntiAlias(True)
    if isinstance(c, str):
        p.setColor(d.col(c))
    else:
        p.setShader(c)
    if width:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


d.paint = brush


def vb(self, c, w=0):
    if isinstance(c, list):
        c = linear(*c[:4], *c[4])
    p = brush(c, w)
    if w:
        p.setStrokeJoin(sk.Paint.kMiter_Join)
    return p


v.Canvas.paint = vb


# Only the two-dimensional render target changes. Keep the CPU path for headless builds.
if os.environ.get("TABLEAU_GL") == "1":
    import moderngl, atexit

    ctx = moderngl.create_standalone_context()
    gpu = sk.GrDirectContext.MakeGL()
    assert gpu
    atexit.register(gpu.releaseResourcesAndAbandonContext)

    def gl_start():
        d.surf = sk.Surface.MakeRenderTarget(
            gpu, sk.Budgeted.kNo, sk.ImageInfo.MakeN32Premul(1080, 1920), 4
        )
        d.g = d.surf.getCanvas()
        d.g.clear(d.col("0a1120"))
        d.g.scale(2, 2)

    d.start = gl_start
