"""Миша способом танка — 4,4 с живого: говорит, считает на пальцах (раз, два, три), моргает, крутит головой.
Камера медленно наезжает. Без звука (голос не записан).

python misha_t_clip.py <выход.mp4>
"""
import os, sys, subprocess
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import misha_t as M

FPS, DUR, W_, H_ = 30, 4.4, 720, 1280


def ss(a, b, x):
    t = min(max((x - a) / (b - a), 0.0), 1.0)
    return t * t * (3 - 2 * t)


def bump(t, c, w):
    return float(np.exp(-((t - c) / w) ** 2))


# поза правой кисти по времени: (время, поза); между соседними — смешиваем
HK = [(0.0, 'relax'), (0.40, 'relax'), (0.80, 'one'), (1.55, 'one'), (1.62, 'two-one-3'), (1.68, 'two-one-2'), (1.74, 'two-one-1'), (1.80, 'two'),
      (2.55, 'two'), (2.62, 'three-two-3'), (2.68, 'three-two-2'), (2.74, 'three-two-1'), (2.80, 'three'), (3.55, 'three'), (4.0, 'relax'), (9.0, 'relax')]


def hpose(t):
    for (t0, a), (t1, b) in zip(HK, HK[1:]):
        if t0 <= t <= t1:
            w = ss(t0, t1, t) if t1 - t0 > 0.1 else (t - t0) / (t1 - t0)
            return a if w <= 0 or a == b else (a, b, w)
    return 'relax'


def pose(t):
    P = dict(M.POSE)
    up = ss(0.35, 0.85, t) * (1 - ss(3.55, 4.05, t))
    beat = sum(bump(t, c, 0.10) for c in (1.0, 1.95, 2.95))
    rest = np.array([-0.12, -0.32, 1.072])
    lift = np.array([-0.075, -0.221, 1.269]) + np.array([0.004, -0.004, 0.012]) * beat
    P['wristR'] = rest * (1 - up) + lift * up
    P['upR'] = up
    P['elbowR'] = np.array([-0.19, -0.08, 1.09])
    P['bendR'] = 0.55 * up
    P['dorsalR'] = tuple(np.array([0, 0, 1.0]) * (1 - up) + np.array([-0.25, 1.0, 0.0]) * up)
    P['rollR'] = -6 * (1 - up)
    P['handR'] = hpose(t)
    # голова: поворот к собеседнику, кивки на счёт
    P['yaw'] = -7 + 4 * np.sin(t * 1.7) * ss(0.3, 1.0, t) - 3 * bump(t, 2.0, 0.35)
    P['nod'] = 3 + 3.5 * beat - 2 * bump(t, 3.8, 0.3)
    P['tilt'] = 2 * np.sin(t * 1.3)
    P['brow'] = 0.2 + 0.7 * beat
    # рот: слоги, пока говорит
    talk = ss(0.25, 0.4, t) * (1 - ss(3.75, 3.95, t))
    syl = 0.5 + 0.5 * np.sin(t * 2 * np.pi * 4.1 + 1.3 * np.sin(t * 5.3))
    P['open'] = 0.08 + talk * (0.15 + 0.75 * syl ** 1.5)
    P['smile'] = 0.55 + 0.35 * (1 - talk) + 0.2 * beat
    # моргание
    bl = max(bump(t, 0.93, 0.055), bump(t, 3.30, 0.055))
    P['lid'] = 0.42 + 0.58 * bl
    P['look'] = (-0.45 + 0.25 * bump(t, 2.2, 0.4), 0.05)
    return P


def frame(i):
    t = i / FPS
    g = M.scene(pose(t))
    k = ss(0, DUR, t)
    E = np.array([0.34, -1.30, 1.52]) * (1 - k) + np.array([0.24, -1.02, 1.55]) * k
    at = np.array([0.0, -0.08, 1.40]) * (1 - k) + np.array([-0.02, -0.10, 1.43]) * k
    return M.render(g, os.path.join(TMP, f'{i:04d}.png'), E=tuple(E), at=tuple(at), fov=31, W_=W_, H_=H_, n=6, atlas=A)


def init(tmp):
    global TMP, A
    TMP, A = tmp, M.stubble_atlas()


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'test':
    init(sys.argv[1]); os.makedirs(sys.argv[1], exist_ok=True)
    for t in (0.6, 1.2, 2.2, 3.2):
        frame(int(t * FPS))
    sys.exit()

if __name__ == '__main__':
    out = sys.argv[1]
    tmp = out + '.frames'
    os.makedirs(tmp, exist_ok=True)
    N = int(DUR * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4, initializer=init, initargs=(tmp,)) as pool:
        for im in pool.imap(frame, range(N)):
            ff.stdin.write(np.ascontiguousarray(im).tobytes())
    ff.stdin.close(); ff.wait()
    print('ok', N)
