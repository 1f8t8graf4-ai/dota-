"""One fixed clock. Maintain independent projection and full aspect ratio on both sides."""

from finish import *
import json, subprocess
from bisect import bisect_right

deck = [
    (0, "cast0"),
    (70, "bag"),
    (159, "run"),
    (259, "river"),
    (325, "bank"),
    (808, "plots"),
    (856, "cast1"),
    (953, "italy"),
    (1087, "ledger"),
    (1296, "cast2"),
    (1413, "iris"),
    (1533, "plots"),
    (1690, "end"),
]


class Sources:
    def __init__(self, j):
        self.j = j
        self.cap = None
        self.name = ""

    def frame(self, f):
        j = self.j
        start, src = deck[bisect_right(deck, (f, "zz")) - 1]
        if src == "iris":
            room = load("right" if j else "left", f - 1448) if f >= 1448 else None
            return ledger.reveal(f, j, room) if f < 1462 else room
        n = f - start + (48 if start == 1533 else 0)
        if src != "run":
            src += str(j)
        if self.name != src:
            if self.cap is not None:
                self.cap.release()
            self.cap = cv2.VideoCapture(str(cache / (src + ".mp4")))
            self.name = src
            self.k = 0
        if n != self.k:
            self.cap.set(1, n)
        ok, im = self.cap.read()
        assert ok and im.shape == (H, W, 3), (f, src, n)
        self.k = n + 1
        return grade(im, f, j)


bg = "#080e18"


def header():
    im = Image.new("RGB", (1440, 88), bg)
    d = ImageDraw.Draw(im)
    for j, (text, color) in enumerate([("ChatGPT", gold), ("Gemini", blue)]):
        x = 720 * j
        d.rounded_rectangle((x + 30, 17, x + 93, 71), 12, fill=color)
        type_at(d, (x + 62, 44), "АБ"[j], 34, bg, 790, "Montserrat")
        type_at(d, (x + 116, 41), text, 40, snow, 650, "Unbounded", anchor="l")
        type_at(
            d,
            (x + 685, 43),
            "МОЯ ВЕРСИЯ" if j == 0 else "ПО РАСКАДРОВКЕ",
            23,
            color,
            650,
            "Montserrat",
            3,
            anchor="r",
        )
    d.line((719, 9, 719, 79), "#333b4a", 2)
    return np.asarray(im)[:, :, ::-1].copy()


time = json.loads((root / "timing.json").read_text())


def captions():
    out = []
    for k, row in enumerate(time):
        t = row["text"]
        if k == 0 or k == 26:
            t = "— " + t
        if k == 28:
            t = "Слышишь? «Всего»."
        if k == 10:
            t = "Из кабинета шефа — вторую половину."
        if k == 15:
            t = "В залог берёшь землю."
        im = Image.new("RGB", (1440, 168), bg)
        d = ImageDraw.Draw(im)
        size = 54

        def length(x):
            return font(size, "Montserrat", 650).getlength(x)

        text = [t]
        if length(t) > 1360:
            words = t.split()
            i = min(
                range(1, len(words)),
                key=lambda i: abs(
                    length(" ".join(words[:i])) - length(" ".join(words[i:]))
                ),
            )
            text = [" ".join(words[:i]), " ".join(words[i:])]
        while any(length(l) > 1350 for l in text):
            size -= 1
        for m, line in enumerate(text):
            y = 82 + (m - (len(text) - 1) * 0.5) * 65
            type_at(
                d,
                (720, y),
                line,
                size,
                gold if k in [27, 28] else snow,
                650,
                "Montserrat",
            )
        out.append(np.asarray(im)[:, :, ::-1].copy())
    return out


sources = [Sources(0), Sources(1)]
head = header()
subs = captions()
starts = [round(row["start"] * 30) for row in time]


def join(f):
    im = np.zeros((1536, 1440, 3), "uint8")
    im[:88] = head
    for j, src in enumerate(sources):
        im[88:1368, 720 * j : 720 * (j + 1)] = src.frame(f)
    im[88:1368, 718:722] = [25, 14, 9]
    k = max(0, bisect_right(starts, f) - 1)
    im[1368:] = subs[k] if f <= time[k]["end"] * 30 + 6 else [24, 14, 8]
    im[1368:1372] = [53, 45, 38]
    im[1368:1372, : round(1440 * (f + 1) / 1800)] = [144, 199, 241]
    return im


def encode():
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
        "1440x1536",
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
        "-g",
        "60",
        "-profile:v",
        "high",
        "-level",
        "5.0",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=Завтра · Две версии первой минуты",
        str(root / "Zavtra-AB.mp4"),
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(1800):
        im = join(f)
        if f % 45 == 0:
            print(f, flush=True)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    assert p.wait() == 0


if __name__ == "__main__":
    if "test" in sys.argv:
        for s in sys.argv[2:]:
            f = int(s)
            save("qc", f, cv2.resize(join(f), (600, 640), interpolation=cv2.INTER_AREA))
    else:
        encode()
