"""Generate replacement ranges independently. No intermediates from rejected versions."""

from draw import *


def patch(a, b, key):
    job = subprocess.Popen(
        (
            "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 15 -threads 2 -g 60".split()
            + [str(tmp / (key + ".mp4"))]
        ),
        stdin=subprocess.PIPE,
    )
    for i in range(a, b):
        start()
        im = window(i) if key == "glass" else call(i) if key == "talk" else frame(i)
        job.stdin.write(memoryview(im))
        if (i - a) % 45 == 0:
            print(key, i, flush=True)
    job.stdin.close()
    assert job.wait() == 0


if __name__ == "__main__":
    for k, a, b in [
        ("glass", 0, 71),
        ("talk", 1254, 1366),
        ("date", 616, 825),
        ("lounge", 825, 1044),
    ]:
        if k in sys.argv:
            patch(a, b, k)
