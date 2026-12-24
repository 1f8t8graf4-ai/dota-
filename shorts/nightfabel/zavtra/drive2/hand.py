"""Кисти рук. Форма хранится в hands.npz, краски и плоскости света те же, что у лица Вадима."""

from functools import lru_cache
from pathlib import Path

import cv2
import moderngl
import numpy as np

DATA = np.load(Path(__file__).with_name("hands.npz"))
_gl = None
SKIN = dict(hi="ffd6a4", base="efba8e", mid="d99777", shade="ad6858", deep="7a3a38", rim="ff9a62")


def rgb(h):
    return np.array([int(h[-6:][j : j + 2], 16) for j in (0, 2, 4)], "f4")


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def gl():
    global _gl
    if _gl is None:
        c = moderngl.create_standalone_context()
        p = c.program(
            vertex_shader="#version 330\nuniform mat3 R;uniform vec2 o;uniform float s;in vec3 p,n;out vec3 N;out float z,ly;void main(){ly=p.y;vec3 q=R*p;N=R*n;z=q.z;gl_Position=vec4((q.xy-o)*s,-q.z*2.,1.);}",
            fragment_shader="#version 330\nin vec3 N;in float z,ly;out vec4 c;void main(){if(ly<0.)discard;c=vec4(normalize(N),z);}",
        )
        _gl = c, p, {}
    return _gl


@lru_cache(12)
def _maps(pose, side, key, px, w):
    c, p, cache = gl()
    if (pose, side) not in cache:
        v, n, i = DATA[pose + "_p"].copy(), DATA[pose + "_n"].copy(), DATA[pose + "_i"].astype("i4")
        v += n * 0.0011
        if side < 0:
            v[:, 0] *= -1
            n[:, 0] *= -1
        cache[pose, side] = c.vertex_array(p, [(c.buffer(np.hstack([v, n]).astype("f4").tobytes()), "3f 3f", "p", "n")], c.buffer(i.tobytes()))
    R = np.array(key, "f4").reshape(3, 3)
    tex, dep = c.texture((w, w), 4, dtype="f4"), c.depth_renderbuffer((w, w))
    fb = c.framebuffer([tex], dep)
    fb.use()
    c.enable_only(moderngl.DEPTH_TEST)
    fb.clear(0, 0, 0, -9)
    p["R"].write(R.T.astype("f4").tobytes())
    p["o"].value = (0.0, 0.0)
    p["s"].value = 2 * px / w
    cache[pose, side].render()
    a = np.frombuffer(fb.read(components=4, dtype="f4"), "f4").reshape(w, w, 4)[::-1].copy()
    for x in (fb, tex, dep):
        x.release()
    return a


def sprite(pose, side, R, px, skin=SKIN, light=(-0.55, 0.62, 0.56), rim=(0.85, 0.15, -0.3), rim_k=0.55):
    """RGBA кисти. Начало координат запястья в центре картинки. px — точек на метр."""
    px = min(px, 1500)
    ss_ = 3 if px < 500 else 2
    w = int(np.ceil(px * 0.50 / 8)) * 8
    a = _maps(pose, side, tuple(np.round(np.asarray(R).ravel(), 3)), float(px * ss_), w * ss_)
    ys, xs = np.where(a[:, :, 3] > -8)
    g0 = 12 * ss_
    y0, y1 = max(0, ys.min() - g0) // ss_ * ss_, min(w * ss_, (ys.max() + g0) // ss_ * ss_)
    x0, x1 = max(0, xs.min() - g0) // ss_ * ss_, min(w * ss_, (xs.max() + g0) // ss_ * ss_)
    a = a[y0:y1, x0:x1]
    N, z = a[:, :, :3], a[:, :, 3]
    m = (z > -8).astype("f4")
    # внутри силуэта немного сглаживаем формы: плоскости света читаются как рисунок
    k = ss_ * px / 700
    Nb = cv2.GaussianBlur(N, (0, 0), 4.6 * k + 0.1)
    Nb /= np.linalg.norm(Nb, axis=2, keepdims=True) + 1e-6
    L = np.array(light, "f4") / np.linalg.norm(light)
    d = Nb @ L
    c = {q: rgb(v) for q, v in skin.items()}
    t = lambda x: x[:, :, None]
    col = c["shade"] + (c["mid"] - c["shade"]) * t(ss(-0.12, 0.10, d))
    col += (c["base"] - col) * t(ss(0.16, 0.40, d))
    col += (c["hi"] - col) * t(ss(0.72, 0.93, d))
    r = np.array(rim, "f4") / np.linalg.norm(rim)
    e = ss(0.55, 0.86, 1 - Nb[:, :, 2]) * ss(0.25, 0.7, Nb @ r)
    col += (c["rim"] - col) * t(e * rim_k)
    # складки между пальцами: перепад глубины и вогнутые места
    zz = np.where(m > 0, z, -0.2).astype("f4")
    rad = max(1, int(round(2.3 * k)))
    near = cv2.dilate(zz, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rad + 1, 2 * rad + 1)))
    edge = ss(0.0028, 0.0060, near - zz) * m
    g = 2.0 * k
    Ns = cv2.GaussianBlur(N, (0, 0), g)
    div = (cv2.Sobel(Ns[:, :, 0], cv2.CV_32F, 1, 0) - cv2.Sobel(Ns[:, :, 1], cv2.CV_32F, 0, 1)) * k
    er = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(3 * k)))
    fold = ss(0.16, 0.50, -div) * er
    col += (c["deep"] - col) * t(np.clip(edge * 0.9 + fold * 0.5, 0, 0.92))
    out = np.dstack([col * t(m), m * 255])
    out = cv2.resize(out, (out.shape[1] // ss_, out.shape[0] // ss_), interpolation=cv2.INTER_AREA)
    # картинка, её сдвиг от запястья и точек на метр
    return np.clip(out, 0, 255).astype(np.uint8).copy(), (x0 // ss_ - w / 2, y0 // ss_ - w / 2), px


def basis(y, palm):
    """Матрица кисти: y — вдоль пальцев, palm — куда смотрит ладонь (x вправо, y вверх, z к зрителю)."""
    y = np.array(y, "f8") / np.linalg.norm(y)
    z = np.array(palm, "f8")
    z = z - y * z.dot(y)
    z /= np.linalg.norm(z)
    return np.column_stack([np.cross(y, z), y, z])


if __name__ == "__main__":
    import sys

    rows = []
    for palm in ((0, 0, 1), (0, 0, -1), (-0.8, 0, 0.5)):
        row = []
        for q in ("rest", "flat", "open", "reach", "fist", "loose", "table", "phone", "glass", "give"):
            s, (x, y), _ = sprite(q, 1, basis((0.1, 1, 0.25), palm), 900)
            bg = np.full((450, 330, 3), (60, 74, 100), "f4")
            x, y = int(x + 165), int(y + 300)
            al = s[:, :, 3:] / 255.0
            v = bg[y : y + s.shape[0], x : x + s.shape[1]]
            v[:] = v * (1 - al) + s[:, :, :3]
            row.append(bg)
        rows.append(np.hstack(row))
    cv2.imwrite(sys.argv[1], np.vstack(rows)[:, :, ::-1])
