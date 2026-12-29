"""Люди d11 → сетки для Blender. python vygr.py кто выход.npz
Форма та же, что в рисованном движке (obem11), а свет и материал теперь считает Cycles."""
import sys, os
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H.parent / d) for d in ("d11",)]
from f01 import *  # noqa: позы и помощники кадра 1
import f01, cv2

FL = f01.FL


def vykl(m, out, lico=True, FL=FL, dop=()):
    """Части человека с именами материалов: точки в метрах, пол в нуле."""
    M = Ob.MAT["maks" if m.tolko else m.who]
    im = {}
    for k, v in M.items():
        im.setdefault(int(v), k)
    D = {}
    n = 0
    HB, HT, TB, TT = Ob.HB, Ob.HT, Ob.TB, Ob.TT
    for V, Nn, uv, T, G in m.detali():
        g = np.array([im.get(int(x), "kozha") for x in np.atleast_1d(G)]) if len(np.atleast_1d(G)) == len(T) else np.full(len(T), im.get(int(np.atleast_1d(G)[0]), "kozha"))
        for q in np.unique(g):
            if not lico and (q == "volos" or (uv[:, 0].max() >= 0 and uv[:, 0].min() < Ob.TOX - 1)):
                continue  # голова придёт из golova13
            t = T[g == q]
            i, j = np.unique(t, return_inverse=True)
            u = uv[i].copy()
            D[f"v{n}"] = (V[i] - [0, 0, FL]).astype("f4")
            D[f"t{n}"] = j.reshape(-1, 3).astype("i4")
            D[f"n{n}"] = Nn[i].astype("f4")
            est = u[:, 0].max() >= 0
            if est:
                if u[:, 0].min() >= Ob.TOX - 1:  # костюм
                    u = (u - [Ob.TOX, Ob.HOY]) / [Ob.TW, Ob.TH]
                    q = q + "|kost"
                else:
                    u = (u - [0, Ob.HOY]) / [Ob.HW, Ob.HH]
                    q = q + "|lico"
                u[:, 1] = 1 - u[:, 1]
            D[f"u{n}"] = u.astype("f4")
            D[f"m{n}"] = q
            n += 1
    for q, V, Nn, T in dop:  # брюки, туфли и прочее, чего нет в верхней части
        D[f"v{n}"], D[f"t{n}"], D[f"n{n}"] = (V - [0, 0, FL]).astype("f4"), T.astype("i4"), Nn.astype("f4")
        D[f"u{n}"], D[f"m{n}"] = np.full((len(V), 2), -1.0, "f4"), q
        n += 1
    D["n"], D["FL"] = n, FL
    D["H"], D["B"] = m.H, m.B
    for i, a in enumerate(m.arms):
        for k in ("W", "S", "E", "R", "J", "man"):
            D[f"a{i}{k}"] = np.asarray(a[k])
    (np.savez if lico else np.savez_compressed)(out, **D)
    if lico and not m.tolko:
        cv2.imwrite(str(out).replace(".npz", "-lico.png"), cv2.cvtColor(m.lico[..., :3], cv2.COLOR_RGB2BGR))
        cv2.imwrite(str(out).replace(".npz", "-kost.png"), cv2.cvtColor(m.kost[..., :3], cv2.COLOR_RGB2BGR))
    print(out, n, {str(D[f"m{i}"]) for i in range(n)})


FI, DF, DB, HW = (-0.10, -0.99), 0.104, 0.069, 0.050  # куда смотрят пальцы, отступ центра стакана вдоль пальцев и от тыльной стороны, высота


def vadim0(t=2.0, mokr=False):
    f01.init()
    nk = np.array([0.035, 0.520, 5.360])
    P = dict(look=0.02, lookY=0.05, open=0.44, mouth="rovno", bi=-0.10, bo=0.02, by=0.0)
    m = Obem("vadim", nk, P, lean=9, roll=0.0, yaw=0, nod=-1, tilt=0.0, L=(-0.55, -0.40, 0.73))
    # правая кисть: большой палец сверху и к себе, четыре пальца обхватывают стакан слева и спереди
    f = un(np.array([FI[0], FI[1], -0.04]))
    b = un(np.array([f[1], -f[0], 0.10]))
    b = un(b - f * (b @ f))
    W = np.array([f01.SG[0], f01.SG[1], f01.ZT + HW]) - f * DF + b * DB
    m.ruka(-1, W, [("стакан1", 1.0)], f, b, None, (-0.95, 0.35, -0.55))
    m.ruka(1, (0.330, 0.330, f01.FL + 0.60), [("relax", 1.0)], un(np.array([-0.45, -0.80, -0.40])), un(np.array([0.30, -0.30, 0.90])), None, (0.85, 0.50, -0.40))
    return mokro(m, t) if mokr else m


if __name__ == "__main__":
    vykl(vadim0(), sys.argv[1])
