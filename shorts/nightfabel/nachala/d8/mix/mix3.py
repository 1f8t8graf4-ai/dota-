"""Люди v3 в нашем кабинете: фон Blender → тень человека на кресле → человек → стол → тень рук на столе → руки.
Человек рисуется дважды (на чёрном и на белом) — так получается его прозрачность для теней и наложения."""
import os, sys, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import lyudi3 as L3
from figure import m, tr, pop
from cam import MID, WIDE
MP = os.environ.get("KAB", os.getcwd())  # папка с рендерами mp/kabinet.py
POSE = dict(max=L3.sit_max3, shef=L3.sit_boss3)


def layer(draw, W, H):
    """Слой с прозрачностью: premult-цвет и альфа (рисуем на чёрном и на белом)."""
    out = []
    for bg in (0, 255):
        m.begin(W, H)
        m.v.C.b[:, :, :3] = bg
        draw()
        out.append(m.v.C.b[:, :, :3].astype(np.float32))
    a = 1 - (out[1] - out[0]).mean(2, keepdims=True) / 255
    return out[0], np.clip(a, 0, 1)


def soft(a, s, dy):
    h, w = a.shape[:2]
    b = cv2.GaussianBlur(a[:, :, 0], (0, 0), s)
    return np.roll(b, int(dy), 0)[:, :, None]


_LD = {}


def load(pre):
    if pre in _LD:
        return tuple(x.copy() for x in _LD[pre])
    bg = cv2.cvtColor(cv2.imread(os.path.join(MP, pre + "_bg.png")), cv2.COLOR_BGR2RGB).astype(np.float32)
    fg = cv2.cvtColor(cv2.imread(os.path.join(MP, pre + "_fg.png"), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32)
    _LD[pre] = (bg, np.ascontiguousarray(fg[:, :, :3]), np.ascontiguousarray(fg[:, :, 3:] / 255))
    return tuple(x.copy() for x in _LD[pre])


def place(who, cam, s):
    """Где рисовать бюст: кисти — на дальнем краю стола, голова — над креслом."""
    hx, hy, _ = cam((0, 1.28, 1.29))
    ex, ey, _ = cam((0, 1.0, 0.815))  # точка на столе у дальнего края, ближе к нам
    hand_y = 470 if who == "max" else 400  # где у позы кисти, в единицах рисунка
    return hx + 4 * s, ey - hand_y * s


def compose(who, st, t=0.0, pre="kab1080", cam=MID, s=1.05, warm="f3c08a", rim="ff8a4a", z=None):
    bg, fgc, fga = load(pre)
    H, W = bg.shape[:2]
    ox, oy = place(who, cam, s)
    f = POSE[who]
    body_c, body_a = layer(lambda: (tr(ox, oy, s), f(t, st, warm, rim), pop()), W, H)
    hand_c, hand_a = layer(lambda: (tr(ox, oy, s), f(t, st, warm, rim, only_hands=True), pop()), W, H)
    if z:  # камера: свой зум у фона и у ближних слоёв
        zb, zp, cx, cy = z
        def zm(a, k):
            M = np.float32([[k, 0, cx - k * cx], [0, k, cy - k * cy]])
            r = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            return r if r.ndim == 3 else r[:, :, None]
        bg = zm(bg, zb)
        body_c, body_a, hand_c, hand_a, fgc, fga = (zm(x, zp) for x in (body_c, body_a, hand_c, hand_a, fgc, fga))
    out = bg * (1 - 0.42 * soft(body_a, 16, 14))  # человек притеняет кресло за собой
    out = body_c + out * (1 - body_a)
    out = fgc * fga + out * (1 - fga)
    out = out * (1 - 0.5 * soft(hand_a, 9, 16) * fga)  # тень рук и рукавов на столе
    out = out * (1 - 0.22 * soft(body_a, 22, 34) * fga * (1 - hand_a))  # общая тень человека на столе
    out = hand_c + out * (1 - hand_a)
    return np.clip(out, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    for who, e, yaw in (("shef", "злится", -0.1), ("max", "ухмылка", 0.15)):
        im = compose(who, dict(L3.EMO3[e], yaw=yaw))
        cv2.imwrite(os.path.join(MP, f"mix3_{who}.jpg"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [1, 92])
    im = compose("shef", dict(L3.EMO3["злится"], yaw=-0.1), pre="kabw", cam=WIDE, s=0.55)
    cv2.imwrite(os.path.join(MP, "mix3w_shef.jpg"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [1, 92])
    print("готово")
