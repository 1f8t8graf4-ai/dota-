"""Рты по буквам, взгляд прямо в кадр, акценты бровей и головы на словах (сцены 1–8, 30.12).
Рисунок рта остаётся прежним (risunok.rot): к раскрытию добавлена ширина. А широко, О кругло, У узко и вперёд, И/Е шире и с зубами, М/Б/П сжаты."""
import math
import numpy as np
import golovy10 as G10, kostyum10 as K10, risunok as RS, muzh12, ty11

_mim, _rot = K10.mimika, RS.rot


def mimika(P):
    st = _mim(P)
    st["wi"], st["szh"] = float(P.get("wi", 0) or 0), float(P.get("szh", 0) or 0)
    return st


def rot(p, T, y, st, pal, w=1.0, lipH=1.0, us=False):
    f, zh = st.get("wi", 0.0), st.get("szh", 0.0)
    if f or zh:
        st = dict(st)
        o = st.get("mo", 0)
        if f < 0:
            w, lipH = w * (1 + 0.46 * f), lipH * (1 - 0.75 * f)
            st["sm"], st["sk"] = st.get("sm", 0) * (1 + f), st.get("sk", 0) * (1 + f)
        else:
            w = w * (1 + 0.13 * f)
            if o > 0.12:
                st["z"] = max(st.get("z", 0), 0.45 * f)
        w, lipH = w * (1 - 0.06 * zh), lipH * (1 - 0.35 * zh)
    _rot(p, T, y, st, pal, w, lipH, us)


K10.mimika = mimika
G10.rot = muzh12.rot = ty11.rot = rot


def vzglyad(m, E, golova=1.0):
    """Глаза смотрят в точку E (камера). Считается по положению головы; дальше края глаза зрачок не уходит."""
    H = m.H
    A = np.linalg.inv(H)
    e = A[:3, :3] @ np.asarray(E, "f8") + A[:3, 3] - np.array([0.0, 0.0, 78.0])
    e /= np.linalg.norm(e)
    m.P["look"] = float(np.clip(2.35 * e[0], -0.62, 0.62)) * golova
    m.P["lookY"] = float(np.clip(2.0 * e[1], -0.40, 0.45)) * golova
    return m


GL = dict(а=(1.00, 0.0), я=(0.95, 0.15), о=(0.72, -0.80), ё=(0.72, -0.75), у=(0.36, -1.0), ю=(0.36, -0.95), е=(0.55, 0.55), э=(0.62, 0.40), и=(0.34, 0.95), ы=(0.38, 0.70))
GUB, SOGL = "бпм", "вфжшчщ"


def rech(t, slova):
    """Рот в момент t по словам (слово, начало, конец) → (раскрыт 0…1, ширина −1…1, сжат 0…1)."""
    o = f = v = 0.0
    zh = 0.0
    for w, a, b in slova:
        if not a - 0.08 < t < b + 0.10:
            continue
        w = w.lower()
        n = len(w)
        sg = max(0.045, min(0.075, 0.55 * (b - a) / max(1, sum(ch in GL for ch in w))))
        for i, ch in enumerate(w):
            c = a + (b - a) * (i + 0.5) / n
            k = math.exp(-(((t - c) / sg) ** 2))
            if ch in GL:
                o = max(o, GL[ch][0] * k)
                f, v = f + GL[ch][1] * k, v + k
            elif ch in GUB:
                zh = max(zh, math.exp(-(((t - c) / 0.036) ** 2)))
            elif ch in SOGL:
                o, f, v = max(o, 0.16 * k), f - 0.45 * k, v + k
            elif ch not in "-ьъ":
                o = max(o, 0.14 * k)
    return o * (1 - 0.95 * zh), (f / v if v > 0.25 else f / 0.25) * (1 - 0.6 * zh), zh


def akcent(t, slova, kakie):
    """Упор на слово: быстро набрал, плавно отпустил. kakie — {слово: сила}."""
    s = 0.0
    for w, a, b in slova:
        k = kakie.get(w)
        if k and a - 0.12 < t < b + 0.45:
            q = min(1.0, (t - a + 0.12) / 0.16)
            s = max(s, k * q * q * (3 - 2 * q) * (1.0 if t < b else math.exp(-(t - b) * 6.5)))
    return s
