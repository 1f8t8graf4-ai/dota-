"""Сцена 23 в новом виде (30.12): кадры в s23_kadry. Чёрное → небо → полигон и Москва → телефон в мусоре → звонок в руке → отдел → Юля → ботинок на асфальт → нос на ладони → уходит к городу."""
from obsch14 import *
import s23_kadry as KD, vremya14 as VR

DUR = VR.DUR["s23"]
TS, TM, TT, TV, TP1, TP2, TP3, TB_, TPR, TID = 1.46, 2.60, 4.00, 5.90, 7.58, 8.80, 10.26, 11.42, 13.62, 15.46
SL = VR.rot("s23", 10.30, 11.40)


def init():
    KD.init()


g0 = lambda t: KD.neb(t, TS, TM)
g1 = lambda t: KD.mir_(t, TM, TT)
g2 = lambda t: KD.tm(t, TT, TV, 4.42)
g3 = lambda t: KD.vr(t, TV, TP1, 6.86)
g4 = lambda t: KD.ot1(t, TP1, TP2)
g5 = lambda t: KD.ot2(t, TP2, TP3)
g6 = lambda t: KD.yul(t, TP3, TB_, SL)
g7 = lambda t: KD.bot(t, TB_, TPR, 12.52)
g8 = lambda t: KD.pr(t, TPR, TID, 14.46)
g9 = lambda t: KD.idu(t, TID, DUR)
SHOTS = [(g0, 0.0, None), (g1, TM, None), (g2, TT, None), (g3, TV, None), (g4, TP1, None), (g5, TP2, None), (g6, TP3, None), (g7, TB_, None), (g8, TPR, None), (g9, TID, None)]
for g_ in (g0, g1, g2, g3, g4, g5, g6, g7, g8, g9):
    g_.build = init
TITLES = []


def top(c, t):
    b = io_(t, DUR - 0.42, DUR)  # солнце заливает кадр: дальше океан
    if b > 0:
        q = pt("ffd890", 0.95 * b * b)
        q.setBlendMode(__import__("skia").BlendMode.kScreen), c.drawPaint(q)
    k = 1 - io_(t, TS - 0.02, TS + 0.34)
    if k > 0.01:
        c.drawPaint(pt("04040c", k))
        if t < TS:  # сквозь чёрный пакет чуть просвечивает утро
            a = 0.10 * io_(t, 0.7, TS)
            c.drawCircle(700, 620, 620, pt("8c4c5c", a, blur=180))
