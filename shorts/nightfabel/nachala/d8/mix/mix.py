"""2D-люди (рисунок «Драйва 2») в нашем 3D-кабинете: фон из Blender → бюст → стол → руки на столе."""
import os, sys, numpy as np, cv2, skia
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lyudi2d as L2
import body
from figure import m, tr, pop
from cam import MID, WIDE
MP = os.environ.get("KAB", os.getcwd())  # папка с рендерами kabinet.py
def stage(rgb):
    m.v.C = m.Layer(np.ascontiguousarray(rgb))
    m.E = m.v.E = m.v.C.oval
    m.c = m.v.c = m.v.C.c
def put(rgba):
    img = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    m.v.c.drawImage(img, 0, 0)
def frame(who, st, out, s=1.05, warm="f3c08a", rim="ff8a4a", dx=0, dy=0, pre="kab1080", cam=MID):
    bg = cv2.cvtColor(cv2.imread(os.path.join(MP, pre + "_bg.png")), cv2.COLOR_BGR2RGB)
    fg = cv2.cvtColor(cv2.imread(os.path.join(MP, pre + "_fg.png"), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    hx, hy, _ = cam((0, 1.28, 1.29))
    ox, oy = hx + 4 * s + dx, hy - 4 * s + dy
    f = body.sit_boss if who == "shef" else body.sit_max
    stage(bg)
    tr(ox, oy, s); f(0, st, warm, rim); pop()
    put(fg)
    tr(ox, oy, s); f(0, st, warm, rim, only_hands=True); pop()
    im = m.v.C.b[:, :, :3]
    cv2.imwrite(out, cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [1, 92])
if __name__ == "__main__":
    frame("shef", dict(L2.EMO["злится"], yaw=-.1), os.path.join(MP, "mix_shef.jpg"))
    frame("max", dict(L2.EMO["ухмылка"], yaw=.2), os.path.join(MP, "mix_max.jpg"), dy=-10)
    frame("shef", dict(L2.EMO["злится"], yaw=-.1), os.path.join(MP, "mixw_shef.jpg"), s=.55, pre="kabw", cam=WIDE)
    print("готово")
