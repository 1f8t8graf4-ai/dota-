"""Original short ostinato, contact sounds and phone band. 48 kHz stereo."""

from pathlib import Path
import numpy as np, os, subprocess
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
R = 48000
voice = np.frombuffer(
    subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            here.parent / "vault/Read.flac",
            "-ar",
            str(R),
            "-f",
            "f32le",
            "-",
        ]
    ),
    "f",
).astype(float)
assert len(voice) == 60 * R
music = np.zeros((len(voice), 2))
rng = np.random.default_rng(16)


def clock(d):
    return np.arange(int(R * d)) / R


def place(at, x, pan=0):
    a = round(R * at)
    if a < 0 or a >= len(music):
        return
    n = min(len(x), len(music) - a)
    music[a : a + n] += x[:n, None] * np.sqrt([1 - pan, 1 + pan])


def band(y, a, b):
    return sosfilt(butter(2, [a, b], "bandpass", fs=R, output="sos"), y)


def noise(t, a, b):
    return band(rng.normal(size=len(t)), a, b)


def hz(n):
    return 440 * 2 ** ((n - 69) / 12)


def note(at, n, length, volume, pan=0, tone=0):
    t = clock(length)
    x = t * hz(n) * 2 * np.pi
    if tone == 1:
        s = np.sin(x) + 0.37 * np.sin(x * 2 + 0.09 * np.sin(x)) + 0.19 * np.sin(x * 3)
        s *= np.exp(-3.3 * t / length)
    elif tone == 2:
        s = (np.sin(x) + np.sin(x * 1.005) + 0.6 * np.sin(x * 2.002)) * 0.41
        s *= np.sin(t * np.pi / length) ** 2
    else:
        s = (
            np.sin(x)
            + 0.39 * np.sin(x * 2.004)
            + 0.15 * np.sin(x * 3.011)
            + 0.12 * np.sin(x * 5.045)
        )
        s *= np.exp(-5.4 * t / length)
    s *= np.minimum(1, t / 0.004) * np.minimum(1, (length - t) / 0.019)
    place(at, s * volume, pan)
    if not tone:
        place(at + 0.186, s * volume * 0.185, -pan)
        place(at + 0.372, s * volume * 0.084, pan)


def kick(at, vol):
    t = clock(0.38)
    place(
        at,
        vol
        * np.sin(2 * np.pi * (t * 49 + 2.04 * (1 - np.exp(-58 * t))))
        * np.exp(-16 * t)
        * np.minimum(1, t * 1200),
    )


def tick(at, vol, pan=0, base=1350):
    t = clock(0.14)
    s = (noise(t, base, base * 2.3) + 0.19 * np.sin(t * base * 2.37)) * np.exp(-59 * t)
    place(at, s * vol, pan)


def shift(at, vol=1, down=False):
    t = clock(0.267)
    s = noise(t, 160, 1860) * (0.045 * vol) * np.sin(np.pi * t / 0.267) ** 3
    if down:
        s *= np.exp(-6 * t)
    place(at - 0.164, s, -0.21)
    place(at - 0.141, s * 0.74, 0.36)


# Low ostinato at 124 BPM. The first call and the land reveal interrupt the beat.
step = 60 / 124
for j in range(125):
    at = 0.109 + j * step
    if at > 59.49 or 43.21 < at < 46.68:
        continue
    level = np.interp(
        at,
        [0, 2, 6, 9, 16, 20, 26, 31, 34, 36.8, 40, 43.2, 46.6, 49.57, 51.57, 56, 59.7],
        [
            0.49,
            0.72,
            1.05,
            0.73,
            0.68,
            0.59,
            0.78,
            0.89,
            1.2,
            0.69,
            0.78,
            0.16,
            0.37,
            0.31,
            0.8,
            0.71,
            0.18,
        ],
    )
    club = 31.4 < at < 36.85
    root = [38, 34, 41, 36, 38, 34, 33, 33][(j // 4) % 8]
    if j % 4 == 0:
        for k, offset in enumerate([12, 19, 27 if root in [38, 33] else 28]):
            note(at, root + offset, 2.38, 0.023 * level, (-0.57 + k * 0.57), 2)
    if j % 4 in [0, 2] or club:
        kick(at, level * (0.155 if club else 0.109))
        note(at + 0.04, root, 0.73 if not club else 0.42, 0.079 * level, 0, 1)
    if j % 4 in [1, 3]:
        tick(at, 0.062 * level, 0.13, 790)
        if club:
            tick(at + 0.018, 0.062, 0.36, 1764)
    if j % 4 != 3 or club:
        tick(at + step * 0.5, 0.048 * level, (-1) ** j * 0.47, 4800)
    if j % 2 == 0 or club:
        note(at + 0.031, root + [24, 31, 36, 31][j % 4], 0.64, 0.045 * level, 0.23)
    if j % 4 == 3:
        note(at + step * 0.5, root + 19, 0.31, 0.047 * level, -0.57)
        note(at + step * 0.75, root + 24, 0.22, 0.036 * level, 0.33)
for at in [
    1.8,
    5.8,
    8.0,
    10.89,
    15.25,
    18.86,
    21.88,
    25.48,
    27.51,
    30.04,
    31.43,
    36.99,
    39.01,
    41.53,
    48.61,
    49.57,
    51.59,
    54.46,
    57.22,
    58.74,
]:
    shift(at, 0.63)
    kick(at, 0.119)
t = clock(4.4)
place(
    4.55,
    band(np.tanh(2.4 * np.sin(2 * np.pi * (47 * t + 21 * t * t)) + noise(t, 90, 600)), 81, 1230)
    * np.sin(t * np.pi / 4.4) ** 2
    * 0.052,
)
for at in [5.4, 5.91, 6.21, 6.51, 6.82, 7.11, 7.42]:
    tick(at, 0.103, -0.24, 520)
for at in [23.68, 24.21, 24.59, 24.81, 54.54, 56.04, 57.49, 58.68]:
    t = clock(0.14)
    place(at, noise(t, 1300, 5200) * np.sin(t * np.pi / 0.14) * 0.038, 0.23)
for at in [40.55, 41.06]:
    t = clock(0.19)
    place(
        at,
        0.021
        * (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 487 * t))
        * np.sin(t * np.pi / 0.19) ** 0.5,
    )
for at in [45.84, 46.98, 48.61, 51.51, 58.76]:
    note(at, 38, 0.96, 0.092, 0, 1)
    note(at, 74, 1.1, 0.035, 0.43)
for at in [32.62, 33.73, 34.83, 39.6, 41.13, 42.39, 46.12, 48.03, 55.94, 58.79]:
    tick(at, 0.072, 0.16, 980)
# Single Piper guide take (Denis). Preserve the initial consonant and the breath.
take = np.frombuffer(
    subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            here / "Call.flac",
            "-af",
            "asetrate=21200,aresample=48000,atempo=0.93",
            "-f",
            "f32le",
            "-",
        ]
    ),
    dtype="f",
).astype(float)
voice[int(R * 43.74) : int(R * 46.05)] = 0
for start, chunk in [(43.79, take[: int(0.91 * R)]), (44.90, take[int(0.91 * R) :])]:
    sound = band(chunk, 130, 7600)[: round((46.028 - start) * R)]
    sound *= 0.125 / np.sqrt(np.mean(sound**2))
    sound[:400] *= np.linspace(0, 1, 400)
    sound[-900:] *= np.linspace(1, 0, 900)
    voice[round(R * start) : round(R * start) + len(sound)] = np.tanh(sound)
echo = np.frombuffer(
    subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", here / "Echo.flac", "-ar", str(R), "-f", "f32le", "-"]
    ),
    dtype="f",
).astype(float)
voiced = np.flatnonzero(abs(echo) > 0.006)
echo = echo[max(0, voiced[0] - 960) : voiced[-1] + 1080]
echo = echo[: round(0.58 * R)]
echo[-650:] *= np.linspace(1, 0, 650)
start = round(46.798 * R)
voice[start : round(47.433 * R)] = 0
voice[start : start + len(echo)] = np.tanh(0.134 * echo / np.sqrt(np.mean(echo**2)))
# On puddle, paper and signature, hits follow contacts at 30 fps.
music *= 0.81
for p in [-0.63, 0.65]:
    t = clock(8.35)
    place(
        0,
        noise(t, 2400, 8200)
        * np.interp(
            t,
            [0, 1.66, 2.1, 5.92, 6.83, 7.89, 8.35],
            [0.009, 0.008, 0.002, 0.001, 0.012, 0.008, 0],
        ),
        p,
    )
for i in [
    196,
    207,
    216,
    227,
    568,
    665,
    705,
    744,
    981,
    1014,
    1101,
    1140,
    1216,
    1298,
    1487,
    1599,
    1676,
    1715,
    1766,
    1781,
]:
    at = i / 30
    kick(at, 0.19 if i in (744, 1599, 1766) else 0.087)
    tick(at, 0.107, 0.18, 510)
    t = clock(0.27)
    place(at, 0.12 * noise(t, 49, 1275) * np.exp(-22 * t), -0.22)
for i in [202, 210, 217, 225, 670, 738, 759, 899, 1187, 1704, 1758, 1761]:
    t = clock(0.31)
    place(i / 30, noise(t, 900, 5200) * np.sin(t * np.pi / 0.31) ** 2 * 0.032, 0.46)
for j in range(10):
    t = clock(0.096)
    place(
        23.12 + j * 0.12,
        noise(t, 1600 + 410 * np.sin(j), 4100) * np.sin(np.pi * t / 0.096) * 0.026,
        0.25,
    )
for i in [
    930,
    942,
    979,
    1008,
    1047,
    1099,
    1170,
    1245,
    1305,
    1375,
    1424,
    1486,
    1547,
    1597,
    1634,
    1662,
    1719,
    1764,
]:
    shift(i / 30, 0.54)
for i in [1734, 1752]:
    kick(i / 30, 0.186)
    kick(i / 30 + 0.156, 0.118)
for j in range(8):
    tick(36.76 + j * 0.088, 0.057, -0.26, 1550 - 90 * j)
# Pen underlines, then circles the same signature in the last act.
for when, duration in [(38.14, 0.46), (46.04, 0.43), (57.34, 0.83)]:
    t = clock(duration)
    place(
        when,
        noise(t, 2300, 6400) * (0.042 + 0.018 * np.sin(t * 53)) * np.sin(t * np.pi / duration),
        -0.16,
    )
for at in [10.82, 15.14, 17, 21.6, 27.47, 30.05, 36.78, 39, 41.45, 47.41, 49.52]:
    shift(at, 0.34)
# Silence behind the admission and the last line. Leave air after the final consonant.
music *= np.interp(
    np.arange(len(music)) / R,
    [0, 43.56, 44.65, 46.79, 47.43, 57.56, 58.45, 60],
    [1, 1, 0.005, 0.005, 1, 1, 0, 0],
)[:, None]
mix = music + voice[:, None] * [0.95, 0.95]
for delay, g, p in [
    (0.041, 0.045, -0.41),
    (0.073, 0.037, 0.39),
    (0.112, 0.026, -0.32),
    (0.161, 0.017, 0.32),
]:
    z = round(delay * R)
    mix[z:] += voice[:-z, None] * g * np.array([1 - p, 1 + p])
mix[-480:] *= np.linspace(1, 0, 480)[:, None]
mix = np.pad(mix, ((0, round(R * 0.60)), (0, 0)))
wavfile.write(cache / "mixFacet.wav", R, np.int16(np.tanh(mix) * 32767))
