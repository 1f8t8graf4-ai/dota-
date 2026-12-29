"""Настоящий бег на зрителя: обе руки ходят вразрез с ногами, корпус подпрыгивает; под конец встаёт и опускает руки.
Лицо, пиджак и ноги — из ../d10/beg10.py."""
import math
import numpy as np
import skia
import ploskiy  # noqa: подключает папку с рисунком людей
import beg10
from beg10 import *
from beg10 import Begun, Zerk, napr, smes, podnyata, proyma, un, U, LU, LF
from kostyum10 import MK
from risunok import mix
from ruki10 import Ruka10


class Beg(Begun):
    def __init__(s, v, ph, b=0.0, P=None, rim="8fb4ff", warm="ffd9a8", naklon=0.0, vdoh=0.0, zadyh=0.0, mah=0.0, vz=0.0):
        super().__init__(v, ph, b=b, mah=0.0, op=1.0, P=P, rim=rim, warm=warm, naklon=naklon, vdoh=vdoh)
        sw = math.sin(2 * math.pi * (ph - 0.62)) * (1 - b)
        m, sc = MK["vadim"], s.sc
        tlr = 0.92 * U / 0.0092
        r = tuple(x * tlr for x in (0.060, 0.0525, 0.0425))
        ru = r[0] / U
        s.ruki, s.shov = [], []
        for sd in (1, -1):
            x, y = sd * (20.3 * m["w"] + 0.9 - ru), 6.7 + ru
            S2 = s.M.mapXY(x, y)
            S3 = v.mir(S2.x(), S2.y(), -0.06 - 0.05 * sw * sd)
            th = 34 * sw * sd - 10  # рука навстречу своей ноге
            u1, f1 = napr(sd, th, 16), napr(sd, th + 98, -20)
            u2, f2 = napr(sd, 3 + 4 * zadyh, 9), napr(sd, 13 + 10 * zadyh, 1)
            u, f = un(u1 * (1 - b) + u2 * b), smes(f1, f2, b)
            fi, ba = smes(f1, [-0.05 * sd, -0.22, -1], b), smes([0.80 * sd, -0.1, 0.55], [0.80 * sd, -0.60, 0], b)
            g = mah if sd > 0 else 0.0  # машет одной рукой над головой, vz — фаза взмаха
            if g > 0:
                c_ = math.sin(2 * math.pi * vz)
                fw = [sd * (0.10 + 0.42 * c_), -0.16, 0.96]
                u, f = smes(u, [sd * 0.62, -0.10, 0.62], g, (sd, -0.35, 0.0)), smes(f, fw, g, (sd * 0.9, -0.5, 0.4))
                fi, ba = smes(fi, [sd * (0.05 + 0.62 * c_), -0.10, 0.95], g, (sd * 0.9, -0.5, 0.4)), smes(ba, [0.0, 1.0, 0.12], g, (sd * 0.8, 0.4, 0.4))
            E3 = S3 + u * LU
            W3 = E3 + f * LF
            s.ruki.append(Ruka10(v, "vadim", S3, E3, W3, ([("kulak", (1 - b) * (1 - g)), ("relax", b * (1 - g))] + ([("open2", g)] if g > 0 else [])), fi, ba, left=sd > 0, k=1.0, kist_=0.93 * U / 0.0092, r=r, dark=0.40 if sd > 0 else 0.0, sc=sc, rim=rim, warm=warm))
            s.shov.append(proyma(s.M, sc, x, y, ru, sd, "vadim")[:2] if u[2] < -0.35 else podnyata(s.M, sc, x, y, ru, sd, u))


def proba(ppm=300, d=5.0, **k):
    w, h = int(1.7 * ppm), int(2.5 * ppm)
    a = np.zeros((h, w, 4), "u1")
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
    c = sf.getCanvas()
    c.clear(argb("2c3454"))
    Beg(Zerk(d, ppm, w, h), **k).draw(c)
    sf.flushAndSubmit()
    return a[..., :3].copy()


if __name__ == "__main__":
    import sys, cv2

    P = dict(mouth="sad", open=0.6, bi=-0.55, bo=0.35, furrow=0.5)
    cv2.imwrite(sys.argv[1], np.hstack([proba(ph=x, P=P) for x in (0.0, 0.17, 0.34, 0.5, 0.67, 0.84)] + [proba(ph=0.2, b=0.5, P=P), proba(ph=0.2, b=1.0, P=P, zadyh=1.0)]), [1, 90])
