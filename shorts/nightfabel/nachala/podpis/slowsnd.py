"""Звук растянутой «Подписи»: шумы из ../../podpis15m/sound.py на новых местах, ритм в прежнем темпе.

Каждый шум встаёт так, чтобы его самый громкий миг совпал с тем же действием в новом времени.

python slowsnd.py выход.wav [голос.wav]     голос — чистая запись прежних 15 секунд, фразы разъезжаются сами
"""
import importlib.util, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import slow

_s = importlib.util.spec_from_file_location("snd15m", os.path.join(HERE, "..", "..", "podpis15m", "sound.py"))
A = importlib.util.module_from_spec(_s)
_s.loader.exec_module(A)
B, R, FPS, db = A.B, A.R, A.FPS, A.db
B.DUR = slow.DUR
N = B.N = int(R * slow.DUR)
B.fx, B.mu, B.send = (np.zeros((N + R, 2)) for _ in range(3))
raw = B.put


def put(x, f, g, pan=0.0, rev=-14, bus=None, t=None):
    """Место шума в новом времени — по его самому громкому мигу."""
    w = int(R * 0.004)
    e = np.convolve(np.abs(x), np.ones(w) / w, "same")
    k = int(np.argmax(e > 0.92 * e.max())) / R
    raw(x, slow.back(f + k * FPS) - k * FPS, g, pan, rev, bus)


def longer(fn, z):
    return lambda d, *a, **k: fn(d * z, *a, **k)


A.put = put
A.pencil, A.tractor, A.marker, A.slurp, A.moo = longer(A.pencil, 1.9), longer(A.tractor, 1.6), longer(A.marker, 1.3), longer(A.slurp, 1.4), longer(A.moo, 1.12)
A.cup = lambda p=1.0: np.r_[1e-6, np.zeros(R // 100)]

# прежние фразы: от, до, где начинаются теперь
VO = [(0.00, 1.80), (1.80, 3.04), (3.04, 6.62), (7.12, 9.20), (9.24, 12.10), (12.20, 14.05)]


def speech(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(R), "-af", "highpass=f=75", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(b, "f4").astype("f8")
    y = np.zeros(N + R)
    for a, b in VO:
        s = x[int(a * R) : int(b * R)]
        i = int(slow.late(a + 1e-4) * R)
        y[i : i + len(s)] += B.soft(s, 0.004, 0.10)
    return y


def master(voice=None):
    A.effects()
    g = B.put
    A._groove(29, round(slow.back(203)))
    A._tension(slow.back(209), slow.back(265))
    A._groove(round(slow.back(283)), round(slow.back(409)), 1.2, 1)
    q = B.q
    ir, ir2 = (B.noise(0.55) * np.exp(-B.tt(0.55) / 0.075) for _ in range(2))
    fx, mu, send = B.fx, B.mu, B.send
    wet = np.stack([fftconvolve(send[:, 0], B.band(ir, 220, 6500))[: len(send)], fftconvolve(send[:, 1], B.band(ir2, 220, 6500))[: len(send)]], 1) / np.sqrt((ir**2).sum())
    v, duck, dip = np.zeros((N + R, 2)), np.zeros(N + R), np.zeros(N + R)
    if voice:
        x = speech(voice)
        x = B.shelf(B.shelf(x, 4200, 5.5), 8500, 3.5)
        v[: len(x)] = x[:, None]
        v *= db(-13.0) / np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2))
        lp = lambda fc, y: sosfiltfilt(butter(1, fc, "low", fs=R, output="sos"), y)
        e = np.sqrt(lp(14, v[:, 0] ** 2).clip(0)) + 1e-5
        v *= ((np.maximum(e, db(-20)) / db(-20)) ** (-0.38) * 1.45)[:, None]
        duck = np.clip(lp(3.0, (np.abs(v[:, 0]) > 0.02).astype("f8")).clip(0, 1) * 1.8, 0, 1)
        for a, b, k in ((5.15, 5.85, -2.5), (10.45, 11.75, -6.0)):
            dip[int(slow.late(a) * R) : int(slow.late(b) * R)] = k
        dip = lp(5.0, dip)
    m = B.shelf(mu, 5000, 7.0) * db(5.5) * db(-5.0 * duck)[:, None]
    s = B.shelf(B.shelf(fx + wet * 0.9, 3800, 6.5), 70, 4.5, False) * db(-3.5 * duck + dip)[:, None]
    return v[:N], s[:N], m[:N]


if __name__ == "__main__":
    out, voice = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    v, s, m = master(voice)
    x = v + s + m
    for _ in range(3):
        i, p = B.loud(x)
        x = B.limit(x * db((-15.0 if voice else -18.0) - i))
    B.write(out, x)
    print("громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))
    if os.getenv("PARTS"):
        for n, y in (("v", v), ("s", s), ("m", m)):
            B.write(f"{os.environ['PARTS']}_{n}.wav", y)
