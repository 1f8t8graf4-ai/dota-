"""Run from the zavtra directory with DUET pointing at a separate local cache."""

from palette import *

sys.path.insert(0, str(HERE))
import rain_tableau as rain

bounds = [0, 458, 825, 1104, 1487, 1800]


def shot(i):
    if i < 78:
        return swipe(i, 70, lambda: rain.window(i), lambda: rain.bag(i))
    if i < 162:
        return rain.bag(i)
    if i < 176:
        return swipe(i, 169, lambda: rain.bag(i), lambda: rain.chase(i))
    if i < 327:
        return rain.chase(i)
    if i < 458:
        import casefile

        return casefile.bank(i)
    if i < 825 or i >= 1478:
        import casefile

        return casefile.shot(i)
    import club

    return club.shot(i)


def render(j):
    lo, hi = bounds[j : j + 2]
    cmd = "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -maxrate 7600k -bufsize 9500k -profile:v high -level 4.1 -threads 4 -g 60".split()
    with subprocess.Popen(cmd + [str(WORK / f"part{j}.mp4")], stdin=subprocess.PIPE) as w:
        for i in range(lo, hi):
            if i % 60 == 0:
                print(i, flush=True)
            im = shot(i)
            assert im.shape == (1920, 1080, 3) and im.dtype == np.uint8
            w.stdin.write(im.tobytes())
        w.stdin.close()
        assert w.wait() == 0


def finish():
    (WORK / "parts.txt").write_text("".join(f"file 'part{k}.mp4'\n" for k in range(5)))
    subprocess.run(
        "ffmpeg -y -v error -f concat -safe 0 -i parts.txt -i film.wav -af loudnorm=I=-14:TP=-1.7:LRA=8 -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart".split()
        + [str(HERE / "Zavtra-Tableau.mp4")],
        cwd=WORK,
        check=True,
    )


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        if arg == "finish":
            finish()
        else:
            render(int(arg))
