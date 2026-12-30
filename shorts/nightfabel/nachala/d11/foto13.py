"""Снимок пары для финала: ты и Юля, головами друг к другу; твоё лицо закроет наклейка «ТЫ», потом снимок рвётся между вами.
Кадр считается сценой, вырез → foto_para.jpg: MOD=foto13 bash pr.sh имя 1.0 0.5 ; python foto13.py кадр.jpg"""
import sys

if __name__ == "__main__":
    import cv2

    a = cv2.imread(sys.argv[1])
    k = a.shape[1] / 1080
    x, y, w = 151 * k, 612 * k, 778 * k
    h = w * 18.8 / 18
    cv2.imwrite("foto_para.jpg", cv2.resize(a[round(y) : round(y + h), round(x) : round(x + w)], (900, 940), interpolation=cv2.INTER_AREA), [1, 94])
else:
    from u02 import *
    import copy, figury15, yulya11 as YU
    from u01 import _D

    DUR = 1.0
    _M = {}
    Ob.K10.MOUTH["para"] = (1.45, 0.0)

    def lyudi():
        L = (-0.45, -0.62, 0.64)
        ty = Obem("ty", np.array([-0.112, 0.60, 5.392]), dict(look=0, lookY=0, open=0.4, mouth="smile", tag=0), lean=2, roll=5.0, yaw=9, nod=-1, tilt=5, L=L)
        yu = Obem("yulya", np.array([0.106, 0.46, 5.322]), dict(look=0.0, lookY=0.0, open=0.50, mouth="para", talk=0.14, teeth=1, bi=-0.36, bo=0.10, by=-0.26, tag=0), lean=2, roll=-7.0, yaw=-10, nod=-1, tilt=-8, k=0.93, L=L)
        ty.ruka(-1, (-0.40, 0.55, 4.86), [("relax", 1.0)], un(np.array([0.05, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.6, 0.6, -0.3))
        yu.ruka(1, (0.36, 0.42, 4.80), [("relax", 1.0)], un(np.array([-0.05, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.6, -0.3))
        return ty, yu

    def park(c):
        """Летний вечер: тёплое небо, деревья, гирлянды."""
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 480, 0, 1560, ["ffc890", "ff9c80", "c86c8c"], [0, 0.55, 1])))
        q = rnd(9)
        for i in range(15):
            c.drawPath(ell(q.uniform(-60, 1140), q.uniform(1050, 1500), q.uniform(120, 220), q.uniform(120, 230)), pt(("5c4a7c", "6c5488", "4c4070")[i % 3], 0.85, blur=22))
        for j in range(3):
            for i in range(13):
                x = 60 + 85 * i + 20 * j
                y = 640 + 105 * j + 60 * sin(pi * (i / 12)) + 8 * sin(i * 2.1)
                r = 17 + 7 * q.random()
                c.drawPath(ell(x, y, 2.1 * r, 2.1 * r), pt("ffe8a0", 0.22, blur=9)), c.drawPath(ell(x, y, r, r), pt("fff4cc", 0.85, blur=4))

    def s(t):
        init()
        if not _M:
            _M["л"] = lyudi()
            _M["п"] = [copy.copy(_D["пл"]) for _ in range(2)]
        v = (np.array([0.02, -1.55, 5.45]), np.array([0.020, 0.5, 5.356]), 23.0, 0.0)
        kino.look(vin=0.05, con=0.10, sat=1.06, bloom=0.05)
        out_ = [park]
        for i in (0, 1):
            m = _M["л"][i]
            pl = Ob.holst(_M["п"][i])
            pl.L = np.array([-0.45, -0.62, 0.64])
            Ob.holst_kadr(("фото2", i), m)
            Zh.vkl((), (), (Ob.MAT[m.who]["kist"],))
            Y = Kucha()
            m.v_scenu(Y)
            if i:
                YU.pryadi(Y, m, 0.4)
            Y.light((-0.9, -0.6, 5.9), "fff4e4", 2.2, 1.25), Y.light((0.9, 0.9, 5.8), "ffc890", 1.6, 0.7), Y.light((0.0, -1.0, 5.4), "fff0e4", 1.8, 0.85)
            out_.append(Near((pl, Y, v, ((0, 0.4, 5.2), 0.9)), line=0.006, key=150 + i))
        return out_

    s.build = init
    SHOTS = [(s, 0.0, None)]
    TITLES = []
    top = lambda c, t: None
