"""Хват по касанию (30.12). Пальцы сами закрываются по предмету: сустав гнётся, пока кожа не дойдёт до поверхности, и там останавливается.
Раньше кисть брала готовую позу и ставилась рядом с вещью: пальцы то проходили сквозь обод, то висели в воздухе.

  h = Hvat("имя", рука, W, f, b, sdf)   — всё в осях предмета: запястье, куда смотрят пальцы, куда тыл кисти, расстояние до поверхности (м, внутри меньше нуля)
  h.ruka(m, M, pole)                    — рука человека m держит предмет, который стоит в мире матрицей M
  h.otchet                              — насколько самая глубокая точка кожи ушла в предмет и сколько подушечек его касаются"""
import numpy as np
import kist10, kist
from kist10 import _baza, _rot, _un
from obem11 import axes

FI = ("thumb", "index", "middle", "ring", "little")
_C = {}


# ------------------------------------------------------------ предметы: расстояние до поверхности
def shar(c, r):
    c = np.asarray(c, "f8")
    return lambda P: np.linalg.norm(P - c, axis=1) - r


def palka(T, r):
    """Трубка вдоль ломаной T (n × 3), радиус r — число или по точкам."""
    T = np.asarray(T, "f8")
    A, B = T[:-1], T[1:]
    rr = np.broadcast_to(np.asarray(r, "f8"), (len(T),))

    def f(P):
        d = np.full(len(P), 9.0)
        for a, b, ra, rb in zip(A, B, rr[:-1], rr[1:]):
            u = b - a
            s = np.clip((P - a) @ u / max(u @ u, 1e-12), 0, 1)
            d = np.minimum(d, np.linalg.norm(P - a - s[:, None] * u, axis=1) - (ra + (rb - ra) * s))
        return d

    return f


def kolco(R, r, M=None):
    """Обод: кольцо радиуса R в плоскости xy, толщина r."""
    Mi = np.linalg.inv(np.eye(4) if M is None else M)

    def f(P):
        P = P @ Mi[:3, :3].T + Mi[:3, 3]
        return np.hypot(np.hypot(P[:, 0], P[:, 1]) - R, P[:, 2]) - r

    return f


def korob(a, b, c, M=None, s=0.0):
    """Коробка a × b × c со скруглением s."""
    Mi = np.linalg.inv(np.eye(4) if M is None else M)
    h = np.array([a, b, c]) / 2 - s

    def f(P):
        q = np.abs(P @ Mi[:3, :3].T + Mi[:3, 3]) - h
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - s

    return f


def stolb(r, z0, z1, M=None):
    """Стоячий цилиндр."""
    Mi = np.linalg.inv(np.eye(4) if M is None else M)

    def f(P):
        P = P @ Mi[:3, :3].T + Mi[:3, 3]
        q = np.stack([np.hypot(P[:, 0], P[:, 1]) - r, np.abs(P[:, 2] - (z0 + z1) / 2) - (z1 - z0) / 2], 1)
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)

    return f


def vmeste(*F):
    return lambda P: np.min([f(P) for f in F], axis=0)


# ------------------------------------------------------------ палец по углам
def _tochki(f):
    if ("т", f) not in _C:
        v, j, n, W = _baza()
        S = W.argmax(1)
        i = np.where((S >= f * 3 + 1) & (S <= f * 3 + 3))[0]
        i = i[:: max(1, len(i) // 700)]
        _C["т", f] = i, S[i] - f * 3 - 1
    return _C["т", f]


def palec(f, q):
    """Точки кожи пальца f при углах q и номер фаланги каждой точки."""
    v, j, n, W = _baza()
    i, sg = _tochki(f)
    kor, tol = kist10.sobrat.__defaults__
    P = np.concatenate([j[f * 3 : f * 3 + 3, :3], j[f * 3 + 2 : f * 3 + 3, 3:]])
    R, pos = np.eye(3), P[0].copy()
    V = (1 - W[i][:, f * 3 + 1 : f * 3 + 4].sum(1))[:, None] * v[i]
    for b in range(3):
        k = f * 3 + b
        L = P[b + 1] - P[b]
        u, no = _un(L), _un(n[k])
        if f == 0:
            R = _rot((0, 1, 0), -q[1]) @ _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[2]) if b == 0 else R @ _rot(np.cross(no, u), q[2 + b])
        else:
            no = _un(no * [0.25, 1, 1])
            R = _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[1]) if b == 0 else R @ _rot(np.cross(no, u), q[1 + b])
        kl = 1.0 if k == 0 else 0.92 if f == 0 else kor
        to = 1.03 if k == 0 else kist10.TOLB if f == 0 else tol * (1.0 if b else 0.98)
        M = R @ (to * np.eye(3) + (kl - to) * np.outer(u, u))
        V = V + W[i, k + 1 : k + 2] * ((v[i] - P[b]) @ M.T + pos)
        pos = pos + R @ L * kl
    return V, sg


LADON = None


def _ladon():
    global LADON
    if LADON is None:
        v, j, n, W = _baza()
        i = np.where((W[:, 0] > 0.40) & (v[:, 1] > 0.004))[0]  # вместе с основаниями пальцев
        LADON = v[i[:: max(1, len(i) // 1500)]]
    return LADON


class Hvat:
    # пределы сгиба: пясть, середина, кончик
    MAX = np.array([92.0, 108.0, 72.0])

    def __init__(s, imya, sd, W, f, b, sdf, k=1.0, h=0.95, prizhat=True, razv=(3, 0, -2, -6), start=(-10, 0, 0), bolshoy=None, zazor=0.0002, maxi=None, vmyat=0.0012, tolko=None):
        """prizhat — подвинуть ладонь к предмету до касания; bolshoy — задать угол большого самому; vmyat — на сколько подушечка вминается; tolko — какие пальцы брать (остальные подобраны)."""
        s.sd, s.imya, s.sdf, s.hk = sd, "хв-" + imya, sdf, h * k
        s.f, s.b = _un(np.asarray(f, "f8")), None
        s.R = axes(s.f, _un(np.asarray(b, "f8")))
        s.b = s.R[:, 2]
        s.mir = np.array([-1.0 if sd > 0 else 1.0, 1, 1])
        s.W = np.asarray(W, "f8").copy()
        s.d = lambda V: sdf((V * s.mir) @ s.R.T * s.hk + s.W)
        if prizhat:  # ладонь ложится на предмет: ни щели, ни прохода
            L = _ladon()
            for _ in range(24):
                g = float(s.d(L).min()) - zazor
                if abs(g) < 1e-4:
                    break
                s.W -= s.b * np.clip(g, -0.01, 0.02) * (1 if g < 0 else 0.9)
        MX = s.MAX if maxi is None else np.asarray(maxi, "f8")
        A, s.kas = {}, 0
        for n_, sp in zip(range(1, 5), razv):
            if tolko is not None and FI[n_] not in tolko:
                A[FI[n_]] = (sp, 62.0 + 4 * n_, 78.0, 44.0)
                continue
            q, svob = np.array(start, "f8"), [True] * 3
            sh = MX / 60.0
            while any(svob):
                for b_ in range(3):
                    if not svob[b_]:
                        continue
                    p = q.copy()
                    p[b_:] = np.where([svob[x] for x in range(b_, 3)], p[b_:], p[b_:])
                    p[b_] = min(MX[b_], p[b_] + sh[b_])
                    V, sg = palec(n_, (sp, *p))
                    dd = s.d(V)
                    if dd[sg >= b_].min() < zazor - vmyat:  # что-то за этим суставом дошло до вещи
                        svob[b_] = False
                        if dd[sg == b_].min() < zazor - vmyat:  # сама фаланга легла: прежние суставы дальше не гнутся
                            for x in range(b_):
                                svob[x] = False
                    else:
                        q = p
                        if q[b_] >= MX[b_] - 1e-6:
                            svob[b_] = False
            V, sg = palec(n_, (sp, *q))
            s.kas += int(abs(s.d(V[sg == 2]).min()) < 0.002)
            A[FI[n_]] = (sp, *q)
        A["thumb"] = tuple(bolshoy) if bolshoy is not None else s._bolshoy(zazor - vmyat)
        s.A = A
        kist10.POZY[s.imya] = A
        s.M = np.eye(4)
        s.M[:3, :3], s.M[:3, 3] = s.R, s.W
        s.otchet = s._proverka()

    def _bolshoy(s, por):
        """Большой: из всех разворотов берём тот, где подушечка легла на вещь, а палец не выкручен."""
        l = None
        for a in (-26, -16, -6, 4):
            for c in (0, 14, 28, 42, 56, 68):
                q = None
                for t in np.linspace(0, 1, 17):
                    p = (a, c, 10 * t, 46 * t, 52 * t)
                    V, sg = palec(0, p)
                    d = s.d(V)
                    if d.min() < por:
                        break
                    q = p, d, sg
                if q is None:
                    continue
                p, d, sg = q
                e = max(0.0, d[sg == 2].min()) * 60 + 0.25 * max(0.0, d[sg == 1].min()) * 60 + 0.010 * abs(a + 12) + 0.006 * abs(c - 26) + 0.25 * (p[3] / 46 - 0.45) ** 2
                if l is None or e < l[0]:
                    l = e, p, d[sg == 2].min()
        if l is None:
            return (-26, 0, 0, 0, 0)
        s.kas += int(l[2] < 0.002)
        return l[1]

    def _proverka(s):
        from ruki14 import kist_14

        V, J, N = kist_14(s.imya)
        V = V[V[:, 1] > 0.0]
        d = s.d(V)
        return dict(vnutri_mm=round(-1000 * float(d.min()), 1), kasayutsya=s.kas, ladon_mm=round(1000 * float(s.d(_ladon()).min()), 1))

    def mir_(s, M):
        """Запястье и оси в мире: предмет стоит матрицей M."""
        R = M[:3, :3] / np.linalg.norm(M[:3, 0])
        return M[:3, :3] @ s.W + M[:3, 3], R @ s.f, R @ s.b

    def ruka(s, m, M, pole=None, doli=None, dW=0.0, **k):
        W, f, b = s.mir_(M)
        return m.ruka(s.sd, W + dW, [(s.imya, 1.0)] if doli is None else doli, f, b, None, pole, **k)
