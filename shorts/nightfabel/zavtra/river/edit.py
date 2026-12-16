"""Use the Inside negative for unchanged shots and its caption compositor."""

from moscow import *
import finish as old
import subprocess, wave

river = Path(os.environ.get("RIVER", "/tmp/river"))
original = old.base
cut = old.shot
overlay = old.overlay


def base(f):
    if 250 <= f < 650 or 943 <= f < 1064:
        return cv2.imread(str(river / f"{f:04d}.jpg"))[:, :, ::-1].copy()
    return original(f)


def shot(f):
    if 1094 <= f < 1165:
        v.start(base(f))
        q = s(f, 1094, 1106) * (1 - s(f, 1152, 1165))
        tr(270 + 550 * (1 - q), 557, 1, -5)
        rr(-202, -71, 404, 149, 10, "60040813")
        rr(-202, -78, 404, 148, 10, "10182b")
        label("ВЗНОС ПАРТНЁРА", 0, -40, 17, "c2cadd", 1)
        v.c.clipRect(skia.Rect.MakeXYWH(-201, -16, 402, 83))
        tr(-535 * s(f, 1109, 1136), 0)
        label("−600 000 $", 0, 28, 47, "ff977e", 1)
        pop()
        tr(535 * (1 - s(f, 1109, 1136)), 0)
        label("ДОЛЯ СВОБОДНА", 0, 27, 28, "ffdb97", 1)
        pop()
        pop()
        return v.C.output()
    if 250 <= f < 473:
        im = base(f)
        if f < 258:
            im = blend(
                im, np.full_like(im, [255, 215, 155]), 0.37 * (1 - s(f, 250, 258))
            )
        return im
    return cut(f)


def position(i):
    y, c, a = overlay(i)
    return (
        {578: 1035, 610: 1041, 979: 1035, 1025: 1040, 959: 1040, 924: 1015}.get(
            i, y + 127
        )
        - 127,
        c,
        a,
    )


old.base = base
old.shot = shot
old.overlay = position


def sound():
    with wave.open(str(tmp / "temp.wav")) as w:
        params = w.getparams()
        rate = w.getframerate()
        audio = (
            np.frombuffer(w.readframes(w.getnframes()), "<i2")
            .astype("f")
            .reshape(-1, 2)
        )
    rng = np.random.default_rng(42)
    for f, d, amp, width in [
        (250, 2.7, 480, 100),
        (286, 1.24, 410, 40),
        (337, 0.6, 330, 4),
        (422, 0.41, 270, 4),
        (519, 0.6, 420, 48),
        (579, 1.25, 340, 16),
        (949, 0.54, 315, 4),
        (1023, 0.37, 310, 4),
    ]:
        n = int(rate * d)
        t = np.arange(n) / n
        a = np.convolve(rng.normal(size=n), np.ones(width) / sqrt(width), "same")
        if width == 4:
            a = np.diff(a, prepend=0) * (0.62 + 0.38 * np.cos(t * 22))
        a *= amp * np.sin(pi * t) ** 2
        i = int(f * rate / 30)
        audio[i : i + n] += np.column_stack([a * (1.3 - 0.6 * t), a * (0.7 + 0.6 * t)])
    with wave.open(str(river / "river.wav"), "wb") as w:
        w.setparams(params)
        w.writeframes(np.clip(audio, -32767, 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    old.subtitles()
    Path("Inside.srt").replace("River.srt")
    if os.getenv("STILLS"):
        for f in map(int, os.getenv("STILLS").split()):
            cv2.imwrite(str(river / f"p{f}.jpg"), old.frame(f)[:, :, ::-1])
    else:
        sound()
        with subprocess.Popen(
            "ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 30 -i - -i".split()
            + [str(river / "river.wav")]
            + "-threads 3 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart Zavtra-River.mp4".split(),
            stdin=subprocess.PIPE,
        ) as p:
            for f in range(1800):
                p.stdin.write(old.frame(f).tobytes())
                if not f % 300:
                    print(f, flush=True)
        if p.returncode:
            raise SystemExit(p.returncode)
