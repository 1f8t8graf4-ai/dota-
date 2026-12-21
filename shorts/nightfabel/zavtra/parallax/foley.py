"""Zavtra, first 18 s. Rebuild the stereo effects print from CC0 field takes."""
import hashlib
import json
from pathlib import Path
import subprocess as sp
from urllib.request import urlopen

import numpy as np
from scipy import signal, ndimage
from scipy.io import wavfile

OUT = Path("C:/render/Parallax")
CACHE = OUT / "sound"
SR = 48000
N = SR * 18


def read_take(number, seconds):
    name = f"{number:04d}.wav"
    path = CACHE / name
    url = "https://bigsoundbank.com/UPLOAD/bwf-en/" + name
    if not path.exists():
        with urlopen(url, timeout=60) as response:
            data = response.read()
        if data[:4] != b"RIFF":
            raise ValueError(url)
        path.write_bytes(data)
    raw = sp.check_output([
        "ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-t", str(seconds),
        "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, "<f4").reshape(-1, 2)


def frames(sec):
    return round(sec * SR)


def meter(path):
    report = sp.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
        "-af", "loudnorm=I=-20:TP=-2:LRA=11:print_format=json", "-f", "null", "-"
    ], check=True, stderr=sp.PIPE).stderr.decode(errors="replace")
    stats = json.loads(report[report.rindex("{"):report.rindex("}")+1])
    return float(stats["input_i"]), float(stats["input_tp"])


def render():
    CACHE.mkdir(exist_ok=True, parents=True)
    master = np.zeros((N, 2), dtype=np.float64)
    sources = {}
    cues = []

    def cut(take, at, source, duration, level, fade_in=.015, fade_out=.065,
            pan=0, hp=55, lp=9500, speed=1, end_pan=None):
        """Level is the strongest 70 ms stereo RMS in dBFS before the master gain."""
        stop = source + duration * speed
        if take not in sources or len(sources[take]) < frames(stop):
            sources[take] = read_take(take, round(stop+3, 3))
        x = sources[take][frames(source):frames(stop)]
        length = frames(duration)
        if abs(len(x) - length*speed) > 2:
            raise ValueError((take, "short take", len(x)/SR, duration))
        if speed != 1:
            x = signal.resample_poly(x, 100, round(100*speed), axis=0)[:length]
        eq = signal.butter(2, (hp, lp), btype="bandpass", fs=SR, output="sos")
        x = signal.sosfilt(eq, x, axis=0)
        t = np.arange(len(x))/SR
        fades = np.minimum(t/fade_in, (t[-1]-t)/fade_out)
        x *= np.sin(np.clip(fades, 0, 1)*np.pi/2)[:, None]**2
        rms2 = ndimage.uniform_filter1d(np.mean(x*x, axis=1), frames(.07), mode="constant")
        x *= 10**(level/20) / np.sqrt(rms2.max())
        balance = np.linspace(pan, pan if end_pan is None else end_pan, len(x))
        x *= np.sqrt(np.column_stack((1-balance, 1+balance)))
        i = frames(at)
        master[i:i+len(x)] += x
        cues.append(dict(take=take, at=at, source=source, duration=duration,
                         peak_5ms=round(at+np.argmax(ndimage.uniform_filter1d(
                             np.mean(x*x, axis=1), frames(.005)))/SR, 4)))

    # Through the mirror. Keep a little windshield rain under the interior cuts.
    cut(1295, 0, 10.1, 4.93, -30, .032, .31, lp=4100)
    cut(1290, 0, 1.7, 1.91, -28, .026, .18, hp=160, lp=7900)
    cut(1319, .012, 3.075, 1.809, -22.5, .05, .114, -.34, 86, 4900, 1.13, .22)
    # Interior, banknotes shifting against the bag.
    cut(3099, 1.725, 6.35, 3.2, -28.5, .103, .23, hp=43, lp=1450)
    cut(576, 1.767, 2.419, .507, -25, .038, .15, -.15, 70, 2200)
    cut(785, 1.84, .19, .705, -25.5, .026, .13, .12, 160, 6600)
    cut(575, 2.13, 1.025, .49, -32, .03, .11, -.23, 270, 5250)
    # Sole settles, then the short latch stroke and engine pickup.
    cut(514, 2.715, 1.277, .34, -30, .04, .065, -.13, 64, 1900)
    cut(514, 2.970, .261, .383, -20.5, .045, .12, -.08, 46, 2100, .90)
    cut(3100, 3.003, .33, .319, -25, .019, .13, .08, 100, 4300)
    cut(291, 3.145, .09, 1.72, -23.6, .16, .33, hp=43, lp=1200)
    # Buckle trails the weight by a few milliseconds, then settles.
    cut(575, 3.483, 3.453, .689, -29, .06, .105, -.14, 220, 5600, .93, .26)
    cut(576, 3.587, 4.028, .87, -19.8, .055, .16, -.25, 50, 3750, .85, .36)
    cut(575, 3.678, .403, .519, -24, .04, .11, .16, 200, 5950)
    cut(785, 3.898, 2.523, .62, -30, .045, .14, .29, 180, 5200)
    # Wheel spray and drive-by, with the perspective opening out to the skyline.
    cut(574, 4.691, 6.84, 1.697, -22, .149, .58, -.35, 105, 8700, 1.03, .38)
    cut(1519, 4.739, .055, 1.16, -24, .061, .5, .12, 105, 7100, 1.13)
    cut(1290, 4.77, 11.6, 4.59, -32, .096, .55, hp=310, lp=7200)
    cut(291, 5.784, 2.45, 1.447, -26.5, .182, .59, -.29, 59, 1950, 1, -.14)
    cut(600, 5.593, .18, 3.94, -18.5, .34, .71, -.48, 48, 6600, 1, .53)
    cut(574, 6.12, 21.41, 3.25, -27, .61, .57, -.31, 170, 6600, 1, .6)
    cut(3027, 8.717, 18.75, 4.265, -26.6, .59, .25, hp=60, lp=3500)
    cut(389, 9.16, 13.04, 3.7, -31.8, .39, .51, .41, 90, 2300, 1, -.4)
    # Through glass. The same distant traffic perspective binds both rooms.
    cut(3027, 12.675, 31.7, 5.325, -38, .239, .18, hp=72, lp=690)
    cut(785, 13.047, 1.46, .856, -27.6, .103, .138, -.16, 150, 6700)
    cut(164, 13.212, 0, .513, -31, .03, .119, .08, 130, 5800)
    cut(3027, 14.326, 7.72, 2.054, -26, .215, .179, hp=58, lp=6950)
    cut(389, 14.385, 14.082, 1.947, -24.4, .275, .24, -.55, 75, 6650, 1, .52)
    cut(2214, 16.958, 0, 1.009, -29.5, .126, .22, .09, 120, 6400)
    cut(785, 17.173, 2.425, .756, -33.4, .076, .17, -.07, 130, 4750)

    (CACHE/"cues.json").write_text(json.dumps(cues, indent=2))
    (CACHE/"sources.sha256").write_text("".join(
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
        for p in (CACHE/f"{i:04d}.wav" for i in sorted(sources))))
    # One global loudness trim. Tame exceptional transients with linked gain,
    # leaving the quiet offices and the street at their relative levels.
    work = CACHE/"pre.wav"
    wavfile.write(work, SR, master.astype("float32"))
    integrated, _ = meter(work)
    master *= 10**((-20-integrated)/20)
    peaks = ndimage.maximum_filter1d(np.max(abs(master),axis=1), frames(.015))
    trim = np.minimum(1, .72/np.maximum(peaks, 1e-10))
    master *= ndimage.uniform_filter1d(trim, frames(.012))[:, None]
    wavfile.write(work, SR, master.astype("float32"))
    integrated, true_peak = meter(work)
    master *= 10**(min(-20-integrated, -2-true_peak)/20)
    dest = OUT/"foley.wav"
    wavfile.write(dest, SR, np.rint(master*32767).astype("<i2"))
    print(dest, master.shape, meter(dest))
    for a,b in zip([0,1.8,2.67,3.54,4.77,5.87,9.13,12.8,14.4,16.3],
                   [1.8,2.67,3.54,4.77,5.87,9.13,12.8,14.4,16.3,18]):
        y=master[frames(a):frames(b)]
        print(a, round(10*np.log10(np.mean(y*y)), 1), round(20*np.log10(abs(y).max()), 1))


if __name__ == "__main__":
    render()
