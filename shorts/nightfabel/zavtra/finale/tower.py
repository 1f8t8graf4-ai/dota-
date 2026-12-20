"""Re-render the original glass tower with type printed directly onto the windows."""

import sys, os
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw

z = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(z / "duet"))
import bank, moderngl
from bank import art, shot

if os.name == "nt":
    native = moderngl.create_standalone_context
    moderngl.create_standalone_context = lambda **kwargs: native()
# Keep the original geometry and physical camera path. Remove opaque fascia planes.
oldplane = bank.Mesh.plane


def clear(self, point, u, v, color, mat, *args, **kwargs):
    if mat != 10 or color != "041020":
        return oldplane(self, point, u, v, color, mat, *args, **kwargs)


bank.Mesh.plane = clear
oldtag = bank.tag


def sign(k):
    if k != 1:
        return oldtag(k)
    im = Image.new("RGBA", (2048, 1024))
    d = ImageDraw.Draw(im)
    for y, label in [(295, "ГЛАВА"), (509, "КРЕДИТНОГО"), (723, "ОТДЕЛА")]:
        art.type_at(d, (1024, y), label, 187, "#ffd77d", 740, "Unbounded")
    return im


bank.tag = sign
e = bank.Bank(1080)
e.setup()
e.u = 1
e.textures["boss"].use(5)
for i in (range(325, 455) if len(sys.argv) == 1 else map(int, sys.argv[1:])):
    f = float(
        np.interp(
            i, [325, 339, 360, 394, 416, 445, 454], [330, 341, 358, 389, 412, 435, 441]
        )
    )
    e.f = f
    shot.curve = lambda t: bank.Bcurve(f)
    t = 0.14 + (f - 325) / 44
    e.timecode = t
    im = e.frame(t)
    assert cv2.imwrite(str(Path(os.environ["DUET"]) / f"F{i-51}.jpg"), im, [1, 98])
