"""Проверочные листы: python sheet.py heads|cast|run <файл>"""

import sys

import cv2
import numpy as np
from figure import m, pop, tr
from heads import HEADS
import body

if __name__ == "__main__":
    if sys.argv[1] == "cast":
        W, H = 1800, 1700
        m.begin(W, H)
        m.R(m.G(0, H, "38506c", "1c2a42"), 0, 0, W, H)
        for x, y, f in ((450, 260, lambda: body.sit_max(0, dict(yaw=0.30, smirk=0.7, cock=0.4, gx=0.2), "ffb46a", "ff8a5a")), (1350, 260, lambda: body.sit_boss(0, dict(yaw=-0.14, angry=0.45, gx=0.15, gy=-0.1), "ffb46a", "ff8a5a")), (450, 1120, lambda: body.stand_misha(0, dict(yaw=0.22, smile=0.7, smirk=0.3, open=0.35, cock=0.6), "ffb46a", "ff4f9a")), (1350, 1120, lambda: body.run_front(0.12, dict(sad=0.8, open=0.6, up=0.4, wide=0.3), reach=1.0, legs=False))):
            m.c.save()
            m.c.clipRect(m.skia.Rect.MakeXYWH(x - 450, y - 260, 900, 850))
            tr(x, y, 1.18)
            f()
            pop()
            m.c.restore()
        cv2.imwrite(sys.argv[2], cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR), [1, 94])
        sys.exit()
    if sys.argv[1] == "run":
        W, H = 2400, 1560
        m.begin(W, H)
        m.R(m.G(0, H, "38506c", "1c2a42"), 0, 0, W, H)
        for i in range(8):
            tr(300 + i % 4 * 600, 110 + i // 4 * 780, 0.56)
            body.run_front(i / 8, dict(sad=0.8, open=0.5, up=0.4), reach=0 if i < 6 else 1)
            pop()
        cv2.imwrite(sys.argv[2], cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR), [1, 94])
        sys.exit()
    W, H = 1600, 1600
    m.begin(W, H)
    m.R(m.G(0, H, "38506c", "1c2a42"), 0, 0, W, H)
    ex = [dict(), dict(yaw=0.42, smirk=0.8, cock=0.5, gx=0.4), dict(yaw=-0.42, angry=0.8, squint=0.3, gx=-0.3), dict(yaw=0.2, open=0.7, sad=0.8, wide=0.5, up=0.4)]
    for r, n in enumerate(("vadim", "max", "boss", "misha")):
        for i, e in enumerate(ex):
            tr(200 + i * 400, 215 + r * 400, 1.55)
            HEADS[n](dict(e, yaw=0 if n == "vadim" else e.get("yaw", 0)))
            pop()
    cv2.imwrite(sys.argv[2], cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR), [1, 94])
