"""Хват стакана: углы пальцев ищутся так, чтобы фаланги легли на стекло, а не висели и не входили в него.
    from hvat13 import hvat; ps, f, b, W = hvat(ось стакана, высота кисти)"""
import numpy as np, math
from scipy.optimize import minimize
import kist10

un = lambda a: np.asarray(a, "f8") / np.linalg.norm(a)
R_ST = 0.0412  # стекло снаружи
H = 0.95
RAD = dict(index=0.0092, middle=0.0095, ring=0.0092, little=0.0082, thumb=0.0108)


def osi(f, b):
    y = un(f)
    z = un(np.asarray(b) - y * (np.asarray(b) @ y))
    return np.stack([np.cross(y, z), y, z], 1)


def reshit(C, W, f, b, bok=1.0):
    """C — точка на оси стакана (вертикальной), W — запястье, f и b — куда пальцы и тыльная сторона. Возвращает позу по углам."""
    R = osi(f, b)
    mir = lambda P: P @ R.T * H + W
    rs = lambda P: np.hypot(P[..., 0] - C[0], P[..., 1] - C[1])
    P0 = dict(index=[2, 30, 40, 25], middle=[0, 30, 40, 25], ring=[-1, 30, 40, 25], little=[-3, 30, 40, 25], thumb=[-10, 40, 5, 10, 15])
    j = kist10._baza()[1]
    out = {}

    def sust(nm, q):
        a = {k: v for k, v in P0.items()}
        a[nm] = q
        # только суставы: повтор хода sobrat без сетки
        fi = ("thumb",) + kist10.FING
        f_ = fi.index(nm)
        P = np.concatenate([j[f_ * 3 : f_ * 3 + 3, :3], j[f_ * 3 + 2 : f_ * 3 + 3, 3:]])
        n = kist10._baza()[2]
        Rm, pos, S = np.eye(3), P[0].copy(), [P[0].copy()]
        rot, u_ = kist10._rot, kist10._un
        for k in range(3):
            i = f_ * 3 + k
            L = P[k + 1] - P[k]
            u, no = u_(L), u_(n[i])
            if f_ == 0:
                Rm = rot((0, 1, 0), -q[1]) @ rot((0, 0, 1), q[0]) @ rot(np.cross(no, u), q[2]) if k == 0 else Rm @ rot(np.cross(no, u), q[2 + k])
            else:
                no = u_(no * [0.25, 1, 1])
                Rm = rot((0, 0, 1), q[0]) @ rot(np.cross(no, u), q[1]) if k == 0 else Rm @ rot(np.cross(no, u), q[1 + k])
            pos = pos + Rm @ L * (1.0 if i == 0 else 0.92 if f_ == 0 else kist10.KOR)
            S.append(pos.copy())
        return mir(np.array(S))

    for nm in kist10.FING:
        c = RAD[nm]

        def e(q):
            S = sust(nm, q)
            T = np.concatenate([S[k] + (S[k + 1] - S[k]) * np.linspace(0.15, 1, 6)[:, None] for k in range(3)])
            d = rs(T) - R_ST - c * np.r_[np.full(6, 1.05), np.full(6, 0.98), np.linspace(0.98, 1.16, 6)]
            w = np.r_[np.full(6, 0.02), np.linspace(0.2, 1.2, 6), np.full(6, 1.6)]  # у костяшки палец дугой отходит от стекла
            return 1e6 * float((w * np.where(d < 0, 6 * d * d, d * d)).sum()) + 0.03 * (q[3] - 0.6 * q[2]) ** 2 + 0.02 * (q[0] - P0[nm][0]) ** 2

        r = min((minimize(e, [P0[nm][0], a, m, t], method="L-BFGS-B", bounds=[(-9, 9), (0, 85), (4, 95), (2, 62)]) for a, m, t in ((20, 30, 18), (45, 45, 25), (10, 60, 35))), key=lambda z: z.fun)
        out[nm] = tuple(np.round(r.x, 1))

    def et(q):
        S = sust("thumb", q)
        T = np.concatenate([S[1] + (S[2] - S[1]) * np.linspace(0.2, 1, 5)[:, None], S[2] + (S[3] - S[2]) * np.linspace(0.1, 1, 6)[:, None]])
        d = rs(T) - R_ST - RAD["thumb"] * np.r_[np.linspace(1.5, 1.3, 5), np.linspace(1.15, 1.0, 6)]
        z = S[3][2] - (C[2] + 0.062)
        # кончик уходит за стакан, к хозяину, напротив пальцев
        return 1e6 * float(np.where(d < 0, 6 * d * d, d * d).sum()) + 4e4 * z * z + 0.0015 * float((np.asarray(q) - [0, 45, 5, 12, 18]) @ (np.asarray(q) - [0, 45, 5, 12, 18]))

    r = min((minimize(et, s, method="L-BFGS-B", bounds=[(-45, 35), (0, 95), (-15, 45), (-5, 55), (-5, 70)]) for s in ([0, 40, 5, 10, 15], [-25, 60, 10, 20, 20], [15, 70, 0, 10, 20], [-35, 20, 0, 10, 20])), key=lambda z: z.fun)
    out["thumb"] = tuple(np.round(r.x, 1))
    # проверка по сетке
    V = mir(kist10.sobrat(out)[0])
    ok = (V[:, 2] > C[2] + 0.002) & (V[:, 2] < C[2] + 0.092)
    d = rs(V[ok]) - R_ST
    print({k: tuple(map(float, v)) for k, v in out.items()}, "в стекле мм", round(float(-d.min() * 1000), 1), "касаний", int((d < 0.0012).sum()), "низ кисти", round(float(V[:, 2].min() - C[2]) * 1000, 1))
    g = kist10._baza()[3][ok].argmax(1)
    print('   глубже 1 мм по частям', {int(i): int(((g == i) & (d < -0.001)).sum()) for i in np.unique(g[d < -0.001])})
    # докуда палец обошёл стекло: градусы от точки, где лежит ладонь
    ug = {}
    for i, nm in enumerate(("thumb",) + kist10.FING):
        k = mir(kist10.sobrat(out)[1][i * 3 + 2, 3:]) - C
        ug[nm] = round(math.degrees(math.atan2(k @ R[:, 1], k @ R[:, 2])))
        ug[nm + " мм"] = round((math.hypot(k[0], k[1]) - R_ST) * 1000, 1)
    print("   обхват", ug)
    return out
