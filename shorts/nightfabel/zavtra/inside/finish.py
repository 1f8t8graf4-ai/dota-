from stage import *
import subprocess
from functools import lru_cache
from PIL import ImageFilter

cues = {
    int(l.split("|")[0]): l.split("|")[1].strip()
    for l in Path("lines.txt").read_text().splitlines()
}


def stamp(i):
    t = round(i * 1000 / 30)
    return f"00:{t//60000:02d}:{t//1000%60:02d},{t%1000:03d}"


def subtitles():
    rows = []
    items = list(cues.items()) + [(1800, "")]
    for (i, t), (j, _) in zip(items, items[1:]):
        if t:
            rows.append(
                f"{len(rows)+1}\n{stamp(i)} --> {stamp(j)}\n"
                + t.replace("*", "").replace("/", "\n")
            )
    Path("Inside.srt").write_text("\n\n".join(rows) + "\n")


def move(im, zoom, x=360, y=640, dx=0, dy=0):
    a = cv2.getRotationMatrix2D((x, y), 0, zoom)
    a[0, 2] += dx
    a[1, 2] += dy
    return cv2.warpAffine(im, a, (720, 1280), borderMode=cv2.BORDER_REPLICATE)


def base(f):
    if 150 <= f < 250:
        return master("a", 76 + (f - 150) * 118 / 99)
    return img(f)


def shot(f):
    im = base(f)
    if 53 <= f < 67:
        q = (f - 53) / 13
        w = round(s(q) * 720)
        a = np.hstack([im if f < 60 else base(59), base(60) if f < 60 else im])
        im = cv2.blur(a, (1 + int(86 * sin(pi * q) ** 3), 1))[:, w : w + 720].copy()
    if 230 < f < 250:
        q = ((f - 230) / 20) ** 3
        im = move(im, 1 + 5 * q, 293, 408, 65 * q, 212 * q)
        glow(im, 293 + 65 * q, 408 + 212 * q, [245 * q, 175 * q, 92 * q], 124 + q * 561)
    if 250 <= f < 260:
        q = 1 - s(f, 250, 260)
        im = move(im, 1 + 0.24 * q, 381, 829, -26 * q, -127 * q)
        glow(im, 470, 410, [170 * q, 141 * q, 106 * q], 1007)
    if 327 <= f < 341:
        z = exp(-abs(f - 332) / 2.6)
        glow(im, 346, 460, [89 * z, 75 * z, 58 * z], 1290)
    if 414 <= f < 426:
        q = 1 - s(abs(f - 419), 0, 7)
        im = cv2.blur(im, (1, int(39 * q) + 1))
    if 473 <= f < 491:
        # Narrow foreground window mullion wipes into the adjoining office
        q = s(f, 473, 490)
        x = round(886 - 1048 * q)
        a = base(min(481, f))
        b = base(max(482, f))
        im = a.copy()
        im[:, max(0, x) :] = b[:, max(0, x) :]
        band = np.exp(-(((np.arange(W, dtype="f") - x) / 76) ** 4))[None, :, None]
        im = (im * (1 - band) + band * [14, 22, 37]).astype("uint8")
    if 650 <= f < 710:
        q = 1 - s(f, 693, 710)
        im = move(im, 1 + 0.17 * q, 325, 783)
    if 830 <= f <= 849:
        q = 1 - s(abs(f - 840), 0, 10)
        im = cv2.blur(im, (int(69 * q) + 1, 1))
    if 1058 <= f <= 1070:
        q = 1 - s(abs(f - 1064), 0, 7)
        im = cv2.blur(im, (1, 1 + int(84 * q)))
    if 1181 <= f <= 1249:
        glow(im, 355, 543, [10, 18, 24], 282)
    if 1360 <= f < 1368:
        im = blend(base(1359), im, s(f, 1359, 1367))
    if 1524 <= f < 1541:
        q = s(f, 1524, 1540)
        a = base(min(1529, f))
        b = base(max(1530, f))
        y, x = np.ogrid[0:H, 0:W]
        r = np.sqrt((x - 360) ** 2 + ((y - 680) / (0.52 + 0.48 * q)) ** 2) - q * 817
        z = np.clip((8 - r) / 16, 0, 1)[:, :, None]
        edge = np.exp(-r * r / 29)[:, :, None]
        im = np.clip(
            a * (1 - z) + move(b, 1.27 - 0.13 * q) * z + edge * [158, 109, 33], 0, 255
        ).astype("uint8")
    if 1541 <= f < 1576:
        im = move(im, 1 + 0.14 * (1 - s(f, 1540, 1576)))
    if 1590 <= f < 1608:
        # Recover the footprint of the parcel from the sales illustration.
        q = (f - 1590) / 17
        a = base(min(1599, f))
        b = base(max(1600, f))
        z = np.clip((q * 1.10 - 0.01 - np.arange(720, dtype="f") / 720) / 0.084, 0, 1)[
            None, :, None
        ]
        im = (a * (1 - z) + b * z).astype("uint8")
    return im


@lru_cache(None)
def overlay(i):
    words = cues[i].upper().split("/")
    title = i in (0, 252, 378)
    yy = {
        0: 792,
        60: 981,
        106: 984,
        591: 242,
        620: 1041,
        1064: 224,
        1095: 216,
        1135: 180,
        1167: 217,
        1202: 1017,
        1386: 993,
        1654: 970,
        252: 878,
        378: 874,
        880: 985,
        935: 975,
        1255: 1004,
        1302: 1004,
        1343: 1005,
        1737: 984,
    }.get(i, 927)
    area = Image.new("RGBA", (720, 254))
    d = ImageDraw.Draw(area)
    sizes = []
    for w in words:
        z = 79 if title and w[0] == "*" else (66 if w.startswith("*") else 56)
        while cabin.font(z, 1).getlength(w.lstrip("*").strip()) > 593:
            z -= 1
        sizes.append(z)
    for n, (w, z) in enumerate(zip(words, sizes)):
        y = 120 + (n - (len(words) - 1) * 0.5) * (sum(sizes) / len(sizes) * 1.12)
        t = w.lstrip("*").strip()
        d.text(
            (339, y),
            t,
            font=cabin.font(z, 1),
            anchor="mm",
            fill="#ffce78" if w.startswith("*") else "#fffaf2",
            stroke_width=4,
            stroke_fill="#0a111f",
        )
    shadow = Image.new("RGBA", area.size, "#030612")
    shadow.putalpha(
        area.getchannel("A")
        .filter(ImageFilter.MaxFilter(9))
        .filter(ImageFilter.GaussianBlur(10))
    )
    a = np.array(Image.alpha_composite(shadow, area))
    return yy - 127, a[:, :, :3].astype("f"), a[:, :, 3:] / np.float32(255)


def frame(f):
    im = shot(f)
    i = max(j for j in cues if j <= f)
    if cues[i] and not os.getenv("CLEAN"):
        y, c, alpha = overlay(i)
        y += round(9 * (1 - s(f - i, 0, 4)))
        a = im[y : y + len(c)]
        a[:] = c * alpha + a * (1 - alpha)
    return im


if __name__ == "__main__":
    subtitles()
    if os.environ.get("STILLS"):
        for f in map(int, os.getenv("STILLS").split()):
            cv2.imwrite(str(tmp / f"p{f}.jpg"), frame(f)[:, :, ::-1])
    else:
        out = os.environ.get("OUT", "/workspace/shared/downloads/Zavtra-Inside.mp4")
        p = subprocess.Popen(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                "720x1280",
                "-r",
                "30",
                "-i",
                "-",
                "-i",
                str(tmp / "temp.wav"),
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-threads",
                "2",
                "-crf",
                "17",
                "-maxrate",
                "6500k",
                "-bufsize",
                "13M",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                out,
            ],
            stdin=subprocess.PIPE,
        )
        for f in range(1800):
            p.stdin.write(frame(f).tobytes())
            if f % 240 == 0:
                print(f, flush=True)
        p.stdin.close()
        assert p.wait() == 0
