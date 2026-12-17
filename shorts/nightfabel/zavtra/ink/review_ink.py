"""Check both H264 files, make the short performance reel from the final minute."""

from pathlib import Path
import cv2, numpy as np, subprocess as sp, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "onyx"))
from verify import inspect, probe

cv2.setNumThreads(1)
src = here.parent / "onyx" / "Zavtra-Onyx.mp4"
full = here / "Zavtra-Ink.mp4"
small = here / "Zavtra-Ink-phone.mp4"
reel = here / "Zavtra-Ink-cast.mp4"
still = here / "Ink.jpg"


def sound(file):
    return sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(file),
            "-vn",
            "-c:a",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ]
    )


def samples():
    # Keep the intact first sentence and the end of the nightclub joke.
    spans = [(0, 260), (825, 951), (1254, 1366)]
    graphs = []
    for j, (a, b) in enumerate(spans):
        graphs += [
            f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{j}]",
            f"[0:a]atrim=start={a / 30}:end={b / 30},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={(b - a) / 30 - 0.033}:d=0.033[a{j}]",
        ]
    graphs += ["[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]"]
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "2",
            "-y",
            "-i",
            str(small),
            "-filter_complex_threads",
            "1",
            "-filter_complex",
            ";".join(graphs),
        ]
        + "-map [v] -map [a] -c:v libx264 -threads 3 -crf 18 -preset veryfast -maxrate 1760k -bufsize 2700k -profile:v high -level 4.0 -g 60 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart".split()
        + [str(reel)],
        check=True,
    )
    data = probe(reel)
    assert int(data["streams"][0]["nb_frames"]) == sum(b - a for a, b in spans)
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(reel),
            "-f",
            "null",
            "-",
        ],
        check=True,
    )


def contact():
    cap = cv2.VideoCapture(str(small))
    cells = [10, 22, 44, 174, 205, 238, 840, 860, 894, 1265, 1308, 1347]
    check = []
    prior = None
    repeats = []
    for n in range(1800):
        ok, im = cap.read()
        assert ok
        if n in cells:
            check.append(cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA))
        if n < 71 or 159 <= n < 260 or 825 <= n < 904 or 1254 <= n < 1366:
            tmp = cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA)
            if np.array_equal(tmp, prior):
                repeats.append(n)
            prior = tmp
    assert not repeats, repeats
    cap.release()
    sheet = np.vstack([np.hstack(check[i : i + 3]) for i in range(0, len(check), 3)])
    assert cv2.imwrite(str(still), sheet, [1, 95])


if __name__ == "__main__":
    for f, w, h in [(full, 1080, 1920), (small, 720, 1280)]:
        inspect(f, w, h)
        assert sound(f) == sound(src)
    contact()
    samples()
    print("Both masters have the original AAC. Preview reel 498 frames.")
