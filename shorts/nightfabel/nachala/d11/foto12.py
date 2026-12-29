"""Снимок двух друзей для финала: Вадим улыбается и обнимает тебя за плечи; твоё лицо закроет наклейка «ТЫ».
Кадр считается сценой, вырез → foto_druzya.jpg: MOD=foto12 bash pr.sh имя 1.0 0.5 ; python foto12.py кадр.jpg"""
import sys

if __name__ == "__main__":
    import cv2

    a = cv2.imread(sys.argv[1])
    k = a.shape[1] / 1080
    x, y, w = 151 * k, 612 * k, 778 * k
    h = w * 18.8 / 18
    cv2.imwrite("foto_druzya.jpg", cv2.resize(a[round(y) : round(y + h), round(x) : round(x + w)], (900, 940), interpolation=cv2.INTER_AREA), [1, 94])
else:
    from u02 import *
    import copy
    from u01 import _D

    DUR = 1.0
    _M = {}
    Ob.K10.MOUTH["druzh"] = (1.15, 0.10)
    Ob.ZHIV["vadim"] = ((-0.2, 0.0, 0.1, 1.0), (0.2, 0.0, 0.0, 1.0))

    def lyudi():
        L = (-0.45, -0.62, 0.64)
        a = Obem("vadim", np.array([-0.135, 0.50, 5.372]), dict(look=0.0, lookY=0.0, open=0.40, mouth="druzh", talk=0.30, teeth=1, bi=0.05, bo=0.0, by=-0.10, tag=0), lean=3, roll=5.0, yaw=9, nod=-2, tilt=5, L=L)
        b = Obem("ty", np.array([0.190, 0.62, 5.392]), dict(look=0, lookY=0, open=0.4, mouth="smile", tag=0), lean=2, roll=-4.0, yaw=-8, nod=-1, tilt=-4, L=L)
        a.ruka(-1, (-0.33, 0.47, 4.86), [("relax", 1.0)], un(np.array([0.05, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.6, 0.6, -0.3))
        b.ruka(1, (0.43, 0.57, 4.86), [("relax", 1.0)], un(np.array([-0.05, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.6, -0.3))
        return a, b

    def nebo(c):
        """Солнечный вечер за спиной: небо, дома, круги света."""
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 480, 0, 1560, ["9cd0f8", "ffd9a8", "ffb078"], [0, 0.55, 1])))
        q = rnd(5)
        for i in range(9):
            w = q.uniform(90, 190)
            x, h = 125 * i - 60, q.uniform(330, 720)
            c.drawRect(skia.Rect.MakeXYWH(x, 1500 - h, w, h + 400), pt(("7c90c8", "6c80bc", "8c9cd0")[i % 3], 1, blur=7))
            for a in range(int(w / 34)):
                for b in range(int(h / 46)):
                    if q.random() < 0.6:
                        c.drawRect(skia.Rect.MakeXYWH(x + 14 + 34 * a, 1520 - h + 46 * b, 17, 24), pt("ffe8b0", 0.8, blur=4))
        for i in range(16):
            c.drawPath(ell(q.uniform(0, 1080), q.uniform(520, 1200), 26 + 30 * q.random(), 26 + 30 * q.random()), pt(("fff0c0", "ffd0a0", "ffffff")[i % 3], 0.20, blur=3))

    def s(t):
        init()
        if not _M:
            _M["л"] = lyudi()
            _M["п"] = [copy.copy(_D["пл"]) for _ in range(2)]
        v = (np.array([0.02, -1.55, 5.45]), np.array([0.020, 0.5, 5.335]), 27.0, 0.0)
        kino.look(vin=0.05, con=0.10, sat=1.06, bloom=0.05)
        out_ = [nebo]
        for i in (1, 0):
            m = _M["л"][i]
            pl = Ob.holst(_M["п"][i])
            pl.L = np.array([-0.45, -0.62, 0.64])
            Ob.holst_kadr(("фото", i), m)
            Zh.vkl((), (), (Ob.MAT["vadim"]["kist"],))
            Y = Kucha()
            m.v_scenu(Y)
            Y.light((-0.9, -0.6, 5.9), "fff4e4", 2.2, 1.25), Y.light((0.9, 0.9, 5.8), "ffc890", 1.6, 0.7), Y.light((0.0, -1.0, 5.4), "fff0e4", 1.8, 0.85)
            out_.append(Near((pl, Y, v, ((0, 0.4, 5.2), 0.9)), line=0.006, key=140 + i))
        return out_

    s.build = init
    SHOTS = [(s, 0.0, None)]
    TITLES = []
    top = lambda c, t: None
