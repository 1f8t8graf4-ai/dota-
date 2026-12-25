"""Миша в клубе вместо куклы, 45,34–49,54 с: выскакивает, говорит с тобой, очки падают на нос; потом тошнит, ныряет под стойку, очки остаются.

KAM — камера сцены (../kamera.py), OUT — папка кадров, CH=0/3 — часть работы, SH=1 — шаг кадров, W — ширина.
"""
import json
_K = json.load(open(os.environ["KAM"])); T0_, CAM_, FPS6 = _K["t0"], _K["cam"], _K["fps"]
for _k, _v in _K["vremya"].items():
    globals()["t" + _k] = _v
io = lambda t, a, b: sm01((t - a) / max(b - a, 1e-6))
mix = lambda a, b, k: a + (b - a) * k


def back(t, a, b, o=1.7):
    x = min(1, max(0, (t - a) / (b - a))) - 1
    return 1 + (o + 1) * x ** 3 + o * x * x if t > a else 0.0


def zvon(t, t0, f, d):
    """Затухающее дрожание после удара."""
    return math.sin((t - t0) * f) * math.exp(-(t - t0) * d) if t > t0 else 0.0


tOCH = tNEON + .17  # очки пошли вниз
tSN = tFALL - .16  # очки повисли в воздухе
tUP = T0_ - .02


def poza(t, i):
    E = CAM_[min(i, len(CAM_) - 1)]["E"]
    na = math.degrees(math.atan2(E[0], -.10 - E[1]))  # куда смотреть, чтобы в глаза зрителю
    m, telo = {}, Matrix()
    sad = io(t, tT3 + .05, tT3 + .75)  # стало плохо
    n = t - tT3; kach = min(1, max(0, n) * 2.2) * (1 - io(t, tFALL - .30, tFALL - .1))
    # корпус: выскочил — покачивается — его качает — нырнул
    up = back(t, tUP, tUP + .42, 1.5); dn = max(0, (t - (tFALL - .24)) / .24) ** 2.2 if t > tFALL - .24 else 0
    z = -.64 * (1 - up) - .74 * min(1.15, dn) + .0022 * math.sin(t * 2.3)
    telo = Matrix.Translation((.012 * math.sin(t * 1.35) + .030 * math.sin(n * 5.6 + .4) * kach, -.030 * io(t, tSTOP - .2, tNEON) - .05 * min(1, dn), z)) @ Matrix.Translation((0, .02, .80)) @ Matrix.Rotation(radians(12 * (1 - up) + 1.2 * math.sin(t * 1.9) + 20 * min(1, dn) + 3 * sad), 4, "X") @ Matrix.Rotation(radians(.9 * math.sin(t * 1.5) + 6.5 * math.sin(n * 5.6 + .4) * kach), 4, "Y") @ Matrix.Translation((0, -.02, -.80))
    # голова
    g0, g1 = tUP + .46, tNEON - .10  # говорит
    talk = io(t, g0, g0 + .1) * (1 - io(t, g1 - .1, g1))
    yaw = mix(-20, na, io(t, tUP + .16, tUP + .46)) + 5 * math.sin((t - g0) * 5.2) * talk
    pitch = mix(16, -1, io(t, tUP + .10, tUP + .40)) + 2.6 * math.sin((t - g0) * 13.5) * talk
    roll = 4 * math.sin((t - g0) * 4.1 + .6) * talk
    kiv = io(t, tNEON + .04, tNEON + .16) * (1 - io(t, tNEON + .20, tNEON + .30))  # вскинул — уронил очки
    pitch += -13 * kiv + 7 * math.sin(math.pi * io(t, tNEON + .22, tNEON + .50))
    kruto = io(t, tNEON + .34, tNEON + .62) * (1 - sad)
    yaw += 7 * kruto; roll += 5 * kruto; pitch += -4 * kruto
    pitch += 5 * sad + 3 * math.sin(n * 5.6 - .6) * kach; roll += -7 * math.sin(n * 5.6 - .8) * kach; yaw += 5 * math.sin(n * 3.1) * kach
    gl = [math.sin(math.pi * io(t, a, a + .20)) for a in (tSLIP + .16, tFALL - .30)]  # рвотный позыв
    pitch += 9 * gl[0] + 10 * gl[1] + 14 * min(1, dn)
    # очки: лоб — нос — кончик носа
    d = io(t, tOCH, tOCH + .11) ** 1.6 if t > tOCH else 0
    vv = UG * (1 - d) + 3.2 * abs(zvon(t, tOCH + .11, 26, 11)); sl = max(0.0, back(t, tSLIP - .08, tSLIP + .16, 1.3)) if t > tSLIP - .08 else 0
    och = OCH(vv, sl, lob_zazor(UG) * (1 - d))
    # лицо
    m.update(rech(t, g0, g1, seed=2))
    m["улыбка"] = (.18 + .30 * io(t, g1, g1 + .15) + .42 * kruto) * (1 - sad) - .55 * sad
    m["бровь+"] = .75 * math.sin(math.pi * io(t, g0 - .1, g0 + .28)) + .6 * math.sin(math.pi * io(t, g1 - .34, g1)) + .9 * kruto
    m["бровь-"] = .5 * math.sin(math.pi * io(t, g0 - .1, g0 + .28)) + .15 * kruto
    m["домиком"] = 1.25 * sad; m["щёки"] = 1.15 * sad * (1 - .3 * math.sin(n * 9) ** 2) + .9 * sum(gl); m["сжать"] = .7 * sad; m["трубочка"] = m.get("трубочка", 0) + .35 * sad
    mg = morg(t, tUP + .60, tNEON - .02, tT3 + .30, tT3 + .62, tSLIP + .30)
    shir = io(t, tSLIP + .36, tSLIP + .42)  # понял, что сейчас будет
    v_ = max(mg, .34 * sad * (1 - shir)); m["веко+"] = v_; m["веко-"] = v_ * 1.0; m["шире"] = 1.0 * shir
    gaze = (0, 12 * io(t, tNEON - .02, tNEON + .05) * (1 - io(t, tNEON + .16, tNEON + .24)) - 12 * io(t, tSLIP, tSLIP + .10) * (1 - shir))
    kos = 11 * io(t, tSLIP + .04, tSLIP + .12) * (1 - shir)
    return dict(yaw=yaw, pitch=pitch, roll=roll, t=(0, -.016 * sum(gl) - .012 * kruto, 0), gaze=gaze, kosit=kos, mim=m, telo=telo, ochki=och, cvet=("6c9a66", .52 * sad))


def kam(i):
    q = CAM_[min(i, len(CAM_) - 1)]; R = np.array(q["R"])
    M = Matrix(((R[0][0], R[1][0], -R[2][0], q["E"][0]), (R[0][1], R[1][1], -R[2][1], q["E"][1]), (R[0][2], R[1][2], -R[2][2], q["E"][2]), (0, 0, 0, 1)))
    CM.matrix_world = M; CM.data.lens = 36 * q["F"]


scene.render.threads_mode = "FIXED"; scene.render.threads = int(os.environ.get("THR", 4))
CM = camera("Клуб", (0, -1, 1.2), (0, 0, 1.2), 50, 0)
W1 = int(os.environ.get("W", 540)); SMP = int(os.environ.get("SMP", 4)); STEP = int(os.environ.get("SH", 1)); a_, b_ = map(int, os.environ.get("CH", "0/1").split("/"))
OUT_ = os.environ["OUT"]; LIST_ = [int(x) for x in os.environ["KADRY"].split(",")] if os.environ.get("KADRY") else list(range(0, len(CAM_), STEP))[a_::b_]
os.makedirs(os.path.join(OUT_, "misha"), exist_ok=True); os.makedirs(os.path.join(OUT_, "ochki"), exist_ok=True)
glasses = [it["o"] for it in RIG.items if it["kind"] == "очки"]; ost = [o for o, _ in RIG.all if o not in glasses]
VIS = None
for i in LIST_:
    t = T0_ + i / FPS6; kam(i); p = poza(t, i)
    svob = t > tSN
    RIG.kadr(**p)
    if svob:  # очки остались в воздухе: повисли, упали на стойку, подпрыгнули
        if VIS is None or os.environ.get("KADRY"):
            i0 = int(round((tSN - T0_) * FPS6)); RIG.kadr(**poza(tSN, i0)); bpy.context.view_layer.update()
            VIS = []
            for o in glasses:
                q = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3); M = np.array(o.matrix_world); VIS.append(q @ M[:3, :3].T + M[:3, 3])
            RIG.kadr(**p)
        c0 = np.concatenate(VIS).mean(0) + [0, -.055, 0]
        zb = (.05 + 19.7) / 20 + .0205; tp = tSN + .13; dt = .235; u = max(0, t - tp)
        if u < dt:
            k = u / dt; zz = mix(c0[2], zb, k * k); rt = 40 * k
        else:
            w = u - dt; h = [(0, .20, .034), (.20, .13, .012)]; zz = zb; rt = 0
            for a0, L0, hh in h:
                if a0 <= w < a0 + L0:
                    zz = zb + hh * math.sin(math.pi * (w - a0) / L0)
            rt = 10 * zvon(t, tp + dt, 24, 8)
        yy = mix(c0[1], -.300, min(1, u / dt) ** 1.2)
        R = np.array(Matrix.Rotation(radians(rt * .5), 3, "Y") @ Matrix.Rotation(radians(rt), 3, "X") @ Matrix.Rotation(radians(-16 * min(1, u / dt)), 3, "Z"))
        for o, q in zip(glasses, VIS):
            v = (q - c0) @ R.T + [mix(c0[0], -.012, min(1, u / dt)), yy, zz]
            o.matrix_world = Matrix(); o.data.vertices.foreach_set("co", v.ravel()); o.data.update()
        for o in ost:
            o.hide_render = True
        snyat(CM, os.path.join(OUT_, "ochki", "%04d.png" % i), w=W1, h=W1 * 16 // 9, s=SMP)
        for o in ost:
            o.hide_render = False
        for o in glasses:
            o.hide_render = True
    snyat(CM, os.path.join(OUT_, "misha", "%04d.png" % i), w=W1, h=W1 * 16 // 9, s=SMP)
    for o in glasses:
        o.hide_render = False
print("ГОТОВО", len(LIST_))
