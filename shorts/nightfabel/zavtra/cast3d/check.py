"""Decode both masters and verify video/audio timeline and side ordering."""

from pathlib import Path
import cv2, subprocess as sp, numpy as np, os, json

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def test(name, width, height):
    f = here / name
    info = json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", f])
    )
    v, a = info["streams"]
    assert v["width"] == width and v["height"] == height and v["r_frame_rate"] == "30/1"
    assert all(
        abs(float(s["duration"]) - 60) < 0.002 and float(s["start_time"]) == 0 for s in (v, a)
    )
    pts = np.fromstring(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "packet=pts_time",
                "-of",
                "csv=p=0",
                f,
            ]
        )
        .decode()
        .strip(),
        sep="\n",
    )
    assert len(pts) == 1800 and abs(np.sort(pts) - np.arange(1800) / 30).max() < 0.001
    sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", f, "-vn", "-f", "null", "-"], check=True)
    stream = cv2.VideoCapture(str(f))
    for k in range(1800):
        ok, x = stream.read()
        assert ok and x[::16, ::16].mean() > 5, k
        if width == 1440 and k in [10, 168, 483, 852, 1356, 1449, 1657]:
            for j, source in enumerate(
                [here.parent / "motion/Zavtra-Motion.mp4", here / "Zavtra-Cast.mp4"]
            ):
                s = cv2.VideoCapture(str(source))
                s.set(1, k)
                ok, im = s.read()
                s.release()
                assert ok
                half = x[80:, 720 * j : 720 * (j + 1)]
                error = cv2.absdiff(
                    cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA), half
                ).mean()
                assert error < 6, (k, j, error)
            cv2.imwrite(
                str(cache / f"pair{k}.jpg"),
                cv2.resize(x, (640, 604), interpolation=cv2.INTER_AREA),
            )
    assert not stream.read()[0]
    stream.release()
    print(name, "60s, 1800 frames, audio OK")


test("Zavtra-Cast.mp4", 1080, 1920)
test("Motion-vs-Cast.mp4", 1440, 1360)
