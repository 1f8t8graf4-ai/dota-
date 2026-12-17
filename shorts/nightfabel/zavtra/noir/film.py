"""Two independent camera tests. Units are metres and seconds."""

from motor import *
from scipy.signal import butter, sosfilt

root = Path(__file__).parent.resolve()


def foley(mode, n):
    rate = 48000
    t = np.arange(n * 1600) / rate
    gen = np.random.default_rng(311)

    def noise(lo, hi):
        a = sosfilt(
            butter(2, [lo, hi], fs=rate, btype="bandpass", output="sos"),
            gen.normal(size=t.size),
        )
        return a / a.std()

    def rise(a, b):
        v = np.clip((t - a) / (b - a), 0, 1)
        return v * v * (3 - 2 * v)

    if mode == "orbit":
        rev = 778 + 13 * np.sin(5.2 * t) + 125 * rise(2.7, 3.8) - 123 * rise(3.9, 5.1)
        vol = 0.42 - 0.15 * np.sin(2 * pi * t / 9 + 0.37)
        pan = 0.4 * np.sin(2 * pi * t / 9 + 0.7)
    else:
        rev = (
            1470
            + 1230 * rise(0, 2.1)
            - 851 * rise(2.07, 2.36)
            + 1072 * rise(2.4, 4.7)
            - 931 * rise(4.65, 4.98)
            + 750 * rise(5, 7.95)
        )
        vol = 0.75 + 0.2 * rise(0, 2.1) - 0.83 * rise(5, 7.92)
        pan = 0.5 * np.cos(t * 1.1)
    phase = np.cumsum(rev * 2 * pi / (60 * rate))
    motor = sum(
        k * np.sin(j * phase + 0.3 * j + np.sin(0.5 * phase) * 0.07)
        for j, k in [
            (2, 0.063),
            (4, 0.126),
            (6, 0.048),
            (8, 0.043),
            (12, 0.021),
            (16, 0.014),
            (24, 0.005),
        ]
    )
    motor += 0.024 * noise(53, 217) * (0.7 + 0.24 * np.sin(phase * 4)) + 0.005 * noise(
        680, 1220
    )
    left = []
    for side in (-1, 1):
        room = noise(250, 1280) * 0.0032 + noise(90, 453) * 0.005
        if mode != "orbit":
            room += noise(1300, 6200) * (0.005 + vol * 0.006) + noise(
                400, 2000
            ) * vol * (0.012 + 0.009 * np.sin(t * 5))
            for j, d in enumerate([1.13, 3.34, 4.69, 5.7]):
                room += (
                    noise(420, 8300)
                    * np.exp(-abs(t - d - 0.06 * side) * 9)
                    * (0.05 if j % 2 == 0 else 0.03)
                )
        left.append(room + motor * vol * (1 + pan * side))
    a = np.stack(left, axis=1) * (
        (rise(0, 0.27) * (1 - rise(t[-1] - 0.37, t[-1])))[:, None]
    )
    return np.float32(a * 0.71 / np.max(abs(a)))


def movie(mode):
    if mode == "orbit":
        n, w, h, ss = 270, 1280, 720, 2
        frame = orbit
        name = "Noir-360"
    else:
        from quay import street

        n, w, h, ss = 240, 1080, 1920, 1.5
        frame = street
        name = "Noir-Moscow"
    e = Engine(w, h, ss)
    dest = root / (name + ".mp4")
    snd = cache / (mode + ".pcm")
    snd.write_bytes(foley(mode, n).tobytes())
    cmd = (
        "ffmpeg -v error -y -f rawvideo -s".split()
        + [f"{w}x{h}"]
        + "-r 30 -pix_fmt bgr24 -i - -f f32le -ar 48000 -ac 2 -i".split()
        + [str(snd)]
        + (
            "-filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset fast -crf 15 -maxrate 7600k -bufsize 9200k -threads 2 -g 60 -c:a aac -b:a 160k -movflags +faststart"
        ).split()
        + [str(dest)]
    )
    stamp = time.time()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as job:
        for i in range(n):
            im = frame(e, i / n)
            job.stdin.write(im.tobytes())
            if i % 30 == 0:
                print(i, round(time.time() - stamp, 1), flush=True)
    assert job.returncode == 0
    snd.unlink()


if __name__ == "__main__":
    movie(sys.argv[1])
