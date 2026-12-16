import os, sys, random
from pathlib import Path

src = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(src / "overnight"), str(src / "estates")]
os.environ["FONTS"] = str(src.parents[1] / "tools/tt_demo_fonts")
import engine as eng, cabin
from engine import *
import vadim as v
from vadim import L, G, P, pop
import skia

tmp = Path(os.environ.get("REEL", "/tmp/nf_inside"))
tmp.mkdir(exist_ok=True)
W, H = 720, 1280


def blend(a, b, z):
    return cv2.addWeighted(a, 1 - z, b, z, 0)


def lerp(a, b, u):
    return A(a) * (1 - u) + A(b) * u


def disk(m, x, y, z, r, h, c, k=0, n=48, ri=0.0001):
    a = np.linspace(0, 2 * pi, n + 1)
    yc = np.array([y, y, y + h, y + h])[:, None]
    rr = np.array([ri, r, r, ri])[:, None]
    m.grid(
        np.stack(np.broadcast_arrays(x + rr * np.cos(a), yc, z + rr * np.sin(a)), -1),
        c,
        k,
    )


def hoop(m, p, r, w, c, k=0, n=72):
    a = np.linspace(0, 2 * pi, n + 1)
    m.tube(
        np.c_[r * np.cos(a), 0 * a, r * np.sin(a)] + p, w, c, k, 8, flat=([0, 1, 0], 1)
    )


def card(m, x, y, z, w, h, tex, k=19, c="ffffff"):
    m.panel((x, y, z), (w, 0, 0), (0, 0, -h), c, k, tex)


def pic(f, im):
    assert cv2.imwrite(str(tmp / f"{f:04d}.jpg"), im[:, :, ::-1], [1, 96])


def img(f):
    return cv2.imread(str(tmp / f"{f:04d}.jpg"))[:, :, ::-1].copy()


def master(d, i):
    return cv2.imread(str(tmp / d / f"{round(i)}.jpg"))[:, :, ::-1].copy()


def glow(im, x, y, rgb, w, h=None):
    h = h or w
    x0 = max(0, int(x - w))
    x1 = min(im.shape[1], int(x + w) + 1)
    y0 = max(0, int(y - h))
    y1 = min(im.shape[0], int(y + h) + 1)
    if x0 >= x1 or y0 >= y1:
        return
    q = np.exp(-5 * ((np.arange(x0, x1) - x) / w) ** 2)
    p = np.exp(-5 * ((np.arange(y0, y1) - y) / h) ** 2)
    im[y0:y1, x0:x1] = cv2.add(
        im[y0:y1, x0:x1],
        np.clip(np.outer(p, q)[:, :, None] * rgb, 0, 255).astype("uint8"),
    )


def lens(im, amt=0.52):
    tiny = cv2.resize(im, (144, 256), interpolation=cv2.INTER_AREA)
    hot = cv2.subtract(tiny, (147, 144, 139, 0))
    sh = cv2.addWeighted(
        cv2.GaussianBlur(hot, (0, 0), 2),
        amt,
        cv2.GaussianBlur(hot, (0, 0), 10),
        amt * 0.9,
        0,
    )
    return cv2.add(im, cv2.resize(sh, (W, H)))


def txt(draw, pos, line, sz, color, kind=0, anchor="mm"):
    draw.text(pos, line, fill="#" + color, font=cabin.font(sz, kind), anchor=anchor)


def texture(at, j, bg):
    im = Image.new("RGB", (512, 512), "#" + bg)

    def done():
        at.paste(im, (j % 4 * 512, j // 4 * 512))

    return im, ImageDraw.Draw(im), done


def render(a, b, make, fx=0):
    import time

    start = time.time()
    select = [int(q) for q in os.environ.get("STILLS", "").split()]
    for i in select or range(a, b):
        if not a <= i < b:
            continue
        out = make(i)
        if fx:
            out = lens(out, fx)
        pic(i, out)
        if (i - a) % 60 == 0:
            print(i, round(time.time() - start, 1), flush=True)
