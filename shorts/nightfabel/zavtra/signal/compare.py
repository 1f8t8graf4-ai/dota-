"""One path, two visits. Footfalls recorded synthetically in a short stereo room."""

import subprocess as sp
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from finish import ink, root, cache, count

rate = 48000
n = 72 * rate // 30
rng = np.random.default_rng(47)


def noise(samples, hz):
    a = sosfilt(butter(2, hz, fs=rate, output="sos"), rng.normal(size=samples))
    return a / a.std()


def room():
    # A heel, low body of the sole, then the short scuff of the toe.
    dry = np.zeros(n)
    for k, at in enumerate((0.17, 0.789, 1.424)):
        offset = round(rate * at)
        t = np.arange(round(0.36 * rate)) / rate
        strike = (
            0.35
            * np.sin(2 * np.pi * ((105 + k * 5) * t - 0.53 * np.exp(-78 * t)))
            * np.exp(-29 * t)
        )
        strike += 0.15 * noise(len(t), 2800) * np.exp(-125 * t)
        strike += 0.082 * noise(len(t), 465) * np.exp(-22 * t)
        strike += 0.043 * noise(len(t), 4100) * np.exp(-(((t - 0.086) / 0.023) ** 2))
        dry[offset : offset + len(t)] += (1 - 0.08 * k) * strike
    stereo = []
    for side in (-1, 1):
        t = np.arange(rate * 2) / rate
        ir = noise(len(t), 1900) * 0.007 * np.exp(-t * 5.2) * np.minimum(1, t / 0.052)
        ir[0] = 1
        for delay, gain in (
            (0.021, 0.23),
            (0.047, 0.16),
            (0.087, -0.125),
            (0.14, 0.08),
        ):
            ir[int(rate * delay * (1 + 0.08 * side))] = gain
        stereo.append(fftconvolve(dry, ir)[:n] + 0.0013 * noise(n, 240))
    a = np.stack(stereo, axis=1)
    a[-4800:] *= np.linspace(1, 0, 4800)[:, None]
    return a * (0.63 / np.max(abs(a)))


def comparison():
    sound = sp.check_output(
        "ffmpeg -v error -ss 47.166667 -i".split()
        + [str(ink)]
        + "-t 2.4 -vn -ac 2 -ar 48000 -f f32le -".split()
    )
    warm = np.frombuffer(sound, "<f4").copy().reshape(n, 2)
    warm[:240] *= np.linspace(0, 1, 240)[:, None]
    warm[-310:] *= np.linspace(1, 0, 310)[:, None]
    track = np.vstack([warm, room()]).astype("<f4")
    target = root / "Voodoo-Signal.mp4"
    video = (
        "[0:v]trim=start_frame=5:end_frame=77,setpts=PTS-STARTPTS,"
        "scale=720:1280:flags=lanczos,setsar=1[a];"
        "[1:v]trim=start_frame=14:end_frame=86,setpts=PTS-STARTPTS,setsar=1[b];"
        "[a][b]concat=n=2:v=1:a=0[v]"
    )
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-ss",
            "47",
            "-threads",
            "1",
            "-i",
            str(ink),
            "-threads",
            "1",
            "-i",
            str(cache / "empty.mp4"),
        ]
        + "-f f32le -ar 48000 -ac 2 -i - -filter_complex_threads 1 -filter_complex".split()
        + [video, "-map", "[v]", "-map", "2:a"]
        + (
            "-r 30 -fps_mode cfr -c:v libx264 -preset veryfast -crf 18 -maxrate 6200k -bufsize 7500k -g 72 -threads 2 -pix_fmt yuv420p "
            "-colorspace bt709 -color_trc bt709 -color_primaries bt709 "
            "-c:a aac -b:a 192k -movflags +faststart"
        ).split()
        + [str(target)],
        input=track.tobytes(),
        check=True,
    )
    assert count(target) == 144


if __name__ == "__main__":
    comparison()
