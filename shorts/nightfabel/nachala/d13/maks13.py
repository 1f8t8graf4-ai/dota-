"""Макс за рулём → сетки: ладони от поднятых (1) до удара по ободу (0). python maks13.py папка"""
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent / "d11")]
from vygr import *  # noqa

NF_ = 13
RC, RR = np.array([0.42, -0.50, 0.835]), 0.183  # руль: середина и радиус обода
RN = un(np.array([0, 0.89, 0.455]))  # смотрит на водителя
RE = np.array([0, -RN[2], RN[1]])  # вверх по рулю


def obod(a):
    a = math.radians(a)
    return RC + RR * (math.sin(a) * np.array([1.0, 0, 0]) + math.cos(a) * RE)


def maks(h, lean, nod=0, yaw=0, tilt=0):
    """h — высота ладоней над ободом, 0…1."""
    f01.init()
    e = lean / 57.3
    nk = np.array([0.42, -0.02 - 0.42 * e, 1.105 - 0.10 * e])
    m = Obem("vadim", nk, dict(look=0, lookY=0, open=0.5, mouth="rovno"), lean=lean, roll=0, yaw=yaw, nod=nod, tilt=tilt)
    for sd in (-1, 1):
        # правая ладонь на экране бьёт чуть выше левой
        p = obod(sd * 47)
        f = un(RE * 0.80 - RN * (0.42 - 0.75 * h) - np.array([sd * 0.30, 0, 0]))
        b = un(RN * (1 - 0.35 * h) + RE * 0.42 * (1 - h) + np.array([0, 0, 0.0]))
        b = un(b - f * (b @ f))
        W = p - f * 0.074 + b * 0.030 + h * (RN * 0.125 + RE * 0.165 + np.array([sd * 0.02, 0, 0]))
        m.ruka(sd, W, [("press", 1 - h), ("open2", h)] if 0 < h < 1 else [("press" if h <= 0 else "open2", 1.0)], f, b, None, (sd * 0.9, 0.35, -0.75))
    return m


if __name__ == "__main__":
    p = Path(sys.argv[1])
    p.mkdir(parents=True, exist_ok=True)
    for i in range(NF_):
        h = i / (NF_ - 1)
        vykl(maks(h, 15 - 12 * h, nod=6 - 12 * h), p / f"rul{i:02d}.npz", lico=False, FL=0.0)
