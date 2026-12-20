"""An optional stereo Foley pass. No samples, music bed, speech or voice synthesis."""

from pathlib import Path
import numpy as np, os, subprocess as sp
from scipy import signal
from scipy.io.wavfile import write

cache = Path(os.environ["DUET"])
root = Path(__file__).resolve().parent
r = 48000
mix = np.zeros((r * 60, 2))
rand = np.random.default_rng(265)


def grid(d):
    return np.arange(int(d * r)) / r


def n(t, lo, hi):
    a = signal.sosfilt(
        signal.butter(2, [lo, hi], fs=r, btype="bandpass", output="sos"), rand.normal(size=len(t))
    )
    return a / (a.std() + 1.0e-6)


def sine(t, f):
    return np.sin(2 * np.pi * t * f)


def s(t, a, d):
    v = np.clip((t - a) / d, 0, 1)
    return v * v * (3 - 2 * v)


def add(at, y, pan=0):
    i = round(at * r)
    out = mix[i : i + len(y)]
    out += (
        y[: len(out), None]
        * np.column_stack([np.sqrt(0.5 - 0.48 * pan), np.sqrt(0.5 + 0.48 * pan)])[: len(out)]
    )


def tap(at, g=0.12, f=112, pan=0):
    t = grid(0.49)
    add(
        at,
        g
        * (
            sine(t, f + 28 * np.exp(-56 * t)) * 0.65 * np.exp(-16 * t)
            + n(t, 120, 930) * 0.57 * np.exp(-36 * t)
            + n(t, 970, 4100) * 0.24 * np.exp(-99 * t)
        )
        * s(t, 0, 0.0018),
        pan,
    )


def move(at, d=0.3, g=0.025, pan=1, lo=145):
    t = grid(d)
    add(
        at - 0.55 * d,
        g * (n(t, lo, lo * 3) + 0.29 * n(t, lo * 3, lo * 11)) * np.sin(np.pi * t / d) ** 2,
        pan * (1.7 * t / d - 0.85),
    )


def room(a, b, amp, wind=0):
    t = grid(b - a)
    for k in (-1, 1):
        add(
            a,
            amp
            * (n(t, 61, 195) + 0.3 * n(t, 515, 1250) + wind * n(t, 1550, 5900))
            * s(t, 0, 0.22)
            * s(-t, -b + a, 0.5),
            k,
        )


room(0, 9.73, 0.019, 0.41)
for k in range(6):
    tap(0.12 + k * 0.266, 0.08 - 0.009 * k, 143, -0.23)
    move(0.19 + k * 0.266, 0.128, 0.018 - 0.0016 * k, 0.4, 1100)
for k in range(75):
    a = rand.uniform(0, 1.76)
    t = grid(0.042)
    add(
        a,
        0.017 * sine(t, rand.uniform(780, 1460)) * np.exp(-102 * t) * s(t, 0, 0.003),
        rand.uniform(-1, 1),
    )
for k in (1.81, 2.1, 2.56, 3.54, 3.57, 3.68, 3.84):
    move(k, 0.123, 0.024, -0.7, 890)
tap(3.12, 0.115, 121)
tap(3.62, 0.175, 67, 0.3)
tap(3.84, 0.063, 315, 0.4)
# Engine, gearshift, wet tires and passing cars.
t = grid(9.8)
rpm = (
    910
    + 440 * s(t, 0.05, 1.8)
    + 2940 * s(t, 3.05, 2.85)
    - 1360 * s(t, 5.86, 0.19)
    + 1150 * s(t, 6.11, 2.22)
)
phase = np.cumsum(rpm / 60 * 2 * np.pi / r)
power = (
    (0.014 + 0.046 * s(t, 3.03, 1.22))
    * s(-t, -9.6, 2.71)
    * s(t, 0, 0.17)
    * (1 - 0.5 * np.exp(-(((t - 5.89) / 0.15) ** 2)))
)
add(
    0,
    power
    * (
        np.sin(2 * phase)
        + 0.78 * np.sin(4 * phase)
        + 0.22 * np.sin(6 * phase)
        + 0.14 * np.sin(8 * phase)
        + 0.26 * n(t, 84, 290)
    ),
)
for a in [4.85, 5.17, 5.69, 6.52, 7.36, 8.24]:
    move(a, 0.72, 0.027, 1 if a < 6 else -1, 594 if a < 6 else 162)
room(8.67, 25.9, 0.008)
for f in [
    274,
    315,
    346,
    375,
    404,
    460,
    514,
    549,
    598,
    714,
    774,
    825,
    914,
    941,
    982,
    1013,
    1044,
    1103,
    1170,
    1245,
    1375,
    1424,
    1487,
    1547,
    1635,
    1700,
    1746,
]:
    move(f / 30, 0.44 if f in (274, 774, 1103, 1487) else 0.26, 0.021, 1 if f % 2 else -1)
for f in (
    419,
    514,
    552,
    608,
    638,
    693,
    740,
    788,
    819,
    923,
    947,
    978,
    991,
    1028,
    1045,
    1117,
    1138,
    1185,
    1210,
    1325,
    1447,
    1539,
    1596,
    1637,
    1748,
):
    tap(
        f / 30,
        0.1 if f in (552, 693, 819, 1045, 1447, 1596, 1748) else 0.057,
        74 if f % 2 else 127,
    )
for f in [643, 652, 661, 673, 682, 1144, 1389, 1657, 1700, 1723, 1731, 1750, 1775]:
    move(f / 30, 0.26, 0.014, 0.45, 721)
room(25.73, 27.61, 0.021, 0.36)
room(27.0, 41.14, 0.011)
# Sound leaking out through the two doors. Confined to the club.
for j in range(20):
    t = grid(0.42)
    a = 27.17 + 0.48 * j
    gain = 0.065 * (0.45 + 0.55 * s(a, 30.2, 0.89)) * s(-a, -36.8, 1.52)
    add(
        a,
        gain
        * np.sin(2 * np.pi * (56 * t + 1.05 * (1 - np.exp(-65 * t))))
        * np.exp(-10 * t)
        * s(t, 0, 0.002),
    )
    if j % 2:
        move(a + 0.002, 0.17, 0.011, 0.1, 660)
room(40.9, 49.7, 0.006)
for start in (40.43, 40.86):
    t = grid(0.295)
    add(
        start,
        0.021 * (sine(t, 414) + 0.42 * sine(t, 463)) * s(t, 0, 0.029) * s(-t, -0.29, 0.032),
        0.32,
    )
room(49.43, 54.64, 0.016, 0.41)
room(54.35, 60, 0.007)
for a in (51.54, 52.09, 52.36, 52.57):
    tap(a, 0.054, rand.uniform(140, 310), rand.uniform(-0.72, 0.72))
    move(a, 0.28, 0.013, -0.6, 740)
move(59.18, 0.49, 0.038, 0, 361)
tap(59.42, 0.09, 76)
mix += 0.09 * np.roll(mix[:, ::-1], 2560, axis=0)
mix *= s(-grid(60), -60, 0.31)[:, None]
write(cache / "rushfx.wav", r, np.float32(mix))
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        root / "Zavtra-Rush.mp4",
        "-i",
        cache / "rushfx.wav",
        "-c:v",
        "copy",
        "-af",
        "loudnorm=I=-23:TP=-3:LRA=14",
        "-ar",
        "48000",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        cache / "Zavtra-Rush-FX.mp4",
    ],
    check=True,
)
