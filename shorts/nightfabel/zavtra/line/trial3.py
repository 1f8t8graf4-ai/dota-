"""Vadim B. Short phone insert with articulated hands."""

from office import render, init
from room import *
import relief

CRADLE = False


@lru_cache(12)
def layer(desk, level, cradle=False, phone_only=False):
    im, crop, M = relief.draw(
        desk, level, scale=4, cradle=cradle, phone_only=phone_only
    )
    im = cv2.resize(im, None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA)
    im = sk.Image.fromarray(
        im,
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kPremul_AlphaType,
    )
    return im, crop, M


def camera(n):
    return 12 + 170 * (n - 42) / 71


def receive(n, grip, head, b):
    level = S(n, 62, 75) - 0.55 * S(n, 79, 98)
    t = 15 - 0.58 * head - 5 * level
    x, y, z = 66, 6 - 3 * level, 0.96
    if CRADLE == 2:
        x, y, t = 63, 5 - 2 * level, 13 - 0.55 * head - 3 * level
    im, crop, M = layer(0, level, CRADLE)
    tr(x, y, z, r=t)
    seg("73301a34", 0, (-14, -29), (-25, 7), (-25, 58), (-12, 76), (13, 72), (20, -15))
    show(im, *crop)
    back()
    dx, dy, _ = M @ np.array([34, 108, 14]) * z
    a = math.radians(t)
    return x + dx * cos(a) - dy * sin(a), y + dx * sin(a) + dy * cos(a)


@lru_cache(6)
def shadow(level, pose=False):
    # Project the actual hand onto y=0 along the lamp rays. Broaden with height.
    M = relief.camera(1, level)
    v = relief.get_model(1, level, pose)[0][:, :3].copy()
    h = -v[:, 1].copy()
    v[:, 0] += h * 0.64
    v[:, 2] -= h * 0.32
    v[:, 1] = 0
    pixels = np.rint(((v @ M.T)[:, :2] + [40, 50]) * 3).astype(int)
    a = np.zeros((300, 615), np.float32)
    for width, strength, maxheight in [(17, 0.38, 120), (6, 0.51, 12), (2.6, 0.68, 3)]:
        plane = np.zeros_like(a)
        x, y = pixels[h < maxheight].T
        plane[y, x] = 1.0
        mask = cv2.dilate(plane, np.ones((5, 5), "uint8"))
        a += cv2.GaussianBlur(mask, (0, 0), width) * strength * (1 - a)
    im = np.empty((*a.shape, 4), "uint8")
    im[:, :, :3] = [38, 18, 35]
    im[:, :, 3] = (a * 255).astype("uint8")
    return sk.Image.fromarray(
        im,
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kUnpremul_AlphaType,
    )


def paper(n, pull, cradle=None):
    if cradle is None:
        cradle = CRADLE
    level = S(n, 65, 84) - S(n, 86, 94)
    im, crop, M = layer(1, level, cradle)
    tr()
    path = sk.Path()
    path.moveTo(-95, 285)
    path.lineTo(-99, 335)
    path.lineTo(-98, 390)
    path.lineTo(120, 390)
    path.lineTo(120, 245)
    path.lineTo(-93, 245)
    path.close()
    d.g.clipPath(path, doAntiAlias=True)
    tr(-98 - 3 * pull, 330, 0.98)
    show(shadow(level, cradle), -40, -50, 205, 100)
    show(im, *crop)
    back()
    back()


def caption(n):
    if n < 81:
        words = "МАКС, У МЕНЯ…"
    else:
        words = "ВСЕГО" if n < 93 else "ВСЕГО ТРИСТА."
    glow(254, 551, 220, 53, "050b19", 190)
    for dy, color in [(3, "151123"), (0, "ffdc92" if n >= 93 else "fffbec")]:
        text(words, 254, 550 + dy, 30, color, 850)


def frame(n):
    return render(n, 1, sys.modules[__name__])


def preview():
    init()
    fs = [frame(n) for n in (57, 65, 87, 96)]
    cv2.imwrite(
        "/tmp/try.jpg",
        np.hstack(
            [cv2.resize(f, (405, 720), interpolation=cv2.INTER_AREA) for f in fs]
        ),
        [1, 97],
    )
    cv2.imwrite(
        "/tmp/zoom.jpg", np.hstack([f[528:1390, 368:862] for f in fs[1:3]]), [1, 98]
    )


def encode(render_frame=frame, output=None):
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-s",
        "1080x1920",
        "-r",
        "30",
        "-pix_fmt",
        "bgr24",
        "-i",
        "-",
        "-ss",
        "41.70",
        "-t",
        "2.40",
        "-i",
        str(base.parent / "ink" / "Zavtra-Ink.mp4"),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-filter_threads",
        "1",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_primaries",
        "bt709",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "15",
        "-maxrate",
        "6200k",
        "-bufsize",
        "6300k",
        "-profile:v",
        "high",
        "-level",
        "4.1",
        "-threads",
        "2",
        "-g",
        "60",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-af",
        "afade=t=in:st=0:d=0.024,afade=t=out:st=2.345:d=0.055",
        "-movflags",
        "+faststart",
        output
        or (
            "Vadim-Quiet.mp4"
            if CRADLE == 2
            else "Vadim-Cradle.mp4" if CRADLE else "Vadim-Grip.mp4"
        ),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as w:
        for n in range(42, 114):
            w.stdin.write(render_frame(n).tobytes())
            if n % 12 == 0:
                print(n, flush=True)
        w.stdin.close()
        assert not w.wait()


if __name__ == "__main__":
    CRADLE = 2 if "quiet" in sys.argv else "cradle" in sys.argv
    if "preview" in sys.argv:
        preview()
    else:
        init()
        encode()
