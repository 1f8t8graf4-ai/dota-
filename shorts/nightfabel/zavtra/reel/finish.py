"""One narration-free mix across three files. Paths and frame numbers are deterministic."""

from pathlib import Path
import numpy as np, cv2, os, subprocess as sp, sys
from scipy.io.wavfile import read, write
from scipy.signal import butter, sosfilt
from PIL import Image, ImageFont, ImageDraw

d = Path(os.environ.get("TEMP", ".")) / "NFMinute"
dest = Path(__file__).resolve().parent


def mix():
    source = d / "zavtrafx.wav"
    if not source.exists():
        script = (
            (dest.parent / "finale/sound.py")
            .read_text("utf8")
            .split('if not (root / "Zavtra-Full.mp4")')[0]
        )
        os.environ["DUET"] = str(d)
        exec(script, {"__file__": str(dest.parent / "finale/sound.py")})
    hz, v = read(source)
    v = v[: hz * 60].copy()

    def sound(frame, dur, f, g, noisy=0, pan=0):
        i = round(hz * frame / 30)
        t = np.arange(int(hz * dur)) / hz
        rng = np.random.default_rng(i)
        x = np.sin(2 * np.pi * f * t) + noisy * sosfilt(
            butter(
                2,
                [max(80, f * 0.48), min(14000, f * 2.7)],
                fs=hz,
                output="sos",
                btype="band",
            ),
            rng.normal(size=len(t)),
        )
        env = np.minimum(1, t / 0.003) * np.exp(-5 * t / dur)
        v[i : i + len(t)] += g * (x * env)[:, None] * np.array([[1 - pan, 1 + pan]])

    for f in (668, 672, 675, 679, 685, 690):
        sound(f, 0.128, 3034, 0.0028, 7, -0.15)
    sound(700, 0.21, 131, 0.133, 1.8)
    sound(701, 0.10, 612, 0.026, 1.1)
    sound(704, 0.07, 177, 0.041)
    for f in [914, 921]:
        sound(f, 0.28, 1720, 0.012, 0, -0.22)
        sound(f, 0.35, 2541, 0.004)
    for f in [1232, 1257]:
        sound(f, 0.44, 435, 0.009)
        sound(f, 0.42, 461, 0.009)
    v[-24000:] *= np.linspace(1, 0, 24000)[:, None]
    write(d / "short.wav", hz, v)
    sp.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-i",
            d / "short.wav",
            "-af",
            "loudnorm=I=-22:TP=-3:LRA=12",
            "-ar",
            "48000",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            d / "mix.m4a",
        ],
        check=True,
    )


def header():
    img = Image.new("RGB", (1440, 60), "#10141e")
    p = ImageDraw.Draw(img)
    for i, (tag, label, col) in enumerate(
        [
            ("A", "БИЛБОРД    /    3D", "#ffce7e"),
            ("Б", "ДЕКАБРЬ    /    РИСУНОК", "#a6dcff"),
        ]
    ):
        x = i * 720 + 21
        p.rounded_rectangle((x, 11, x + 38, 48), 7, fill=col)
        p.text(
            (x + 19, 30),
            tag,
            font=ImageFont.truetype("arialbd.ttf", 21),
            fill="#121722",
            anchor="mm",
        )
        p.text(
            (x + 55, 29),
            label,
            font=ImageFont.truetype("arialbd.ttf", 21),
            fill="#f7f6f1",
            anchor="lm",
        )
    img.save(d / "band.png")


names = ["Zavtra-3D", "Zavtra-Ink", "Zavtra-AB"]


def export():
    for k in range(2):
        for i in range(1800):
            if not (d / f"{k}-{i:04d}.jpg").exists():
                raise ValueError((k, i))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-filter_complex_threads", "5"]
    fc = ""
    for i in range(2):
        cmd += ["-threads", "3", "-framerate", "30", "-i", d / f"{i}-%04d.jpg"]
        fc += f"[{i}:v]scale=720:1280:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1,split=2[a{i}][b{i}];"
    cmd += [
        "-i",
        d / "band.png",
        "-i",
        d / "mix.m4a",
        "-filter_complex",
        fc
        + "[b0][b1]hstack=2,pad=1440:1340:0:60,drawbox=x=719:y=0:w=2:h=ih:c=black:t=fill[b];[b][2:v]overlay=0:0[a2]",
    ]
    for i, n in enumerate(names):
        cmd += [
            "-map",
            f"[a{i}]",
            "-map",
            "3:a",
            "-c:a",
            "copy",
            "-c:v",
            "h264_nvenc",
            "-preset",
            "p5",
            "-rc",
            "vbr",
            "-cq",
            "18",
            "-b:v",
            "0",
            "-g",
            "60",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-movflags",
            "+faststart",
            d / (n + ".mp4"),
        ]
    sp.run(cmd, check=True)


if __name__ == "__main__":
    if "video" not in sys.argv:
        mix()
        header()
    if "audio" not in sys.argv:
        export()
