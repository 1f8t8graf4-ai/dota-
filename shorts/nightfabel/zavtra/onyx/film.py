"""60 seconds. Sequential relative frames from the current render directory only."""

from sets import *
from optics import effects, contributions, bright
from words import captions, cue

src = {}


def get(key, idx):
    if key not in src:
        src[key] = [cv2.VideoCapture(str(cache / f"{key}.mp4")), 0]
    cap, n = src[key]
    if idx != n:
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
    ok, im = cap.read()
    assert ok and im.shape == (1280, 720, 3), (key, idx)
    src[key][1] = idx + 1
    return im


def cut(f):
    if f < 71:
        return get("knock", f)
    if f < 159:
        return get("bag", f - 71)
    if f < 260:
        return get("run", min(99, f - 159))
    if f < 327:
        return get("river", f - 260)
    if f < 459:
        im = get("facade", f - 327)
        if f >= 452:
            q = S(f, 452, 459)
            room = get("executive", 0)
            im = cv2.addWeighted(im, 1 - q, room, q, 0.0)
        return im
    if f < 616:
        return get("executive", f - 459)
    if f < 786:
        return get("loan", f - 616)
    if f < 825:
        return get("land", f - 786)
    if f < 904:
        return get("host", f - 825)
    if f < 1044:
        return get("plan", f - 904)
    if f < 1254:
        return get("offer", f - 1044)
    if f < 1366:
        return get("call", f - 1254)
    if f < 1415:
        return contributions(f - 1366, get("club", f - 1401) if f >= 1401 else None)
    if f < 1487:
        return get("club", f - 1401)
    if f < 1634:
        return get("land", 39 + f - 1487)
    return get("file", f - 1634)


# Consistent print curve. Retain the cool blacks, diffuse gold, off-white stock.
def colortable():
    a = np.array([0, 10, 38, 86, 158, 218, 255], float)
    vals = [
        [14, 19, 49, 94, 163, 215, 244],
        [8, 14, 39, 89, 158, 219, 251],
        [6, 10, 33, 86, 165, 227, 255],
    ]
    return np.stack([np.interp(np.arange(256), a, v) for v in vals], -1)[None].astype(
        "uint8"
    )


lut = colortable()


def frame(f):
    im = cut(f)
    im = effects(im, f)
    im = cv2.LUT(im, lut)
    if 20 < f < 62:
        im = bright(im, 303, 516, 314, 277, (12, 14, 17), 0.64)
    if 1044 <= f < 1254 or 904 <= f < 1044 or 616 <= f < 786 or 1634 <= f:
        im = bright(im, 86, 54, 332, 459, (3, 11, 26), 0.65)
    im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    im = cue(f, im)
    return captions(f, im)


def build():
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgr24",
        "-s",
        "1080x1920",
        "-r",
        "30",
        "-i",
        "-",
        "-i",
        str(cache / "mix.m4a"),
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-filter_threads",
        "1",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-c:v",
        "libx264",
        "-threads",
        "3",
        "-preset",
        "veryfast",
        "-crf",
        "18",
        "-maxrate",
        "8500k",
        "-bufsize",
        "12000k",
        "-g",
        "60",
        "-profile:v",
        "high",
        "-level",
        "4.1",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=Завтра · Первая минута · NightFabel",
        str(here / "Zavtra-Onyx.mp4"),
    ]
    job = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(1800):
        job.stdin.write(frame(f).tobytes())
        if f % 45 == 0:
            print(f, flush=True)
    job.stdin.close()
    assert job.wait() == 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for i in sys.argv[1:]:
            a = frame(int(i))
            save("comp", i, cv2.resize(a, (477, 848), interpolation=cv2.INTER_AREA))
    else:
        build()
