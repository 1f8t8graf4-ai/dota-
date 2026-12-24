"""Verify the encoded result, including motion across all ten seconds."""

from pathlib import Path
import cv2, numpy as np, subprocess as sp, json, os

src = Path(__file__).with_name("Zavtra-Slip.mp4")
probe = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", src])
)
v, a = probe["streams"]
assert (v["codec_name"], v["width"], v["height"], v["r_frame_rate"], v["nb_frames"]) == (
    "h264",
    1080,
    1920,
    "30/1",
    "300",
)
assert a["codec_name"] == "aac" and int(a["sample_rate"]) == 48000
assert all(abs(float(s["duration"]) - 10) < 0.005 for s in (v, a))
p = sp.check_output(
    [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v",
        "-show_entries",
        "frame=pts_time",
        "-of",
        "json",
        src,
    ]
)
times = np.array([float(i["pts_time"]) for i in json.loads(p)["frames"]])
assert np.max(np.abs(times - np.arange(300) / 30)) < 0.00001
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", src, "-f", "null", "-"], check=True)
cap = cv2.VideoCapture(str(src))
previous = None
frames = []
diff = []
for i in range(300):
    ok, pic = cap.read()
    assert ok
    thumb = cv2.resize(pic, (180, 320), interpolation=cv2.INTER_AREA)
    assert 8 < thumb.mean() < 220, (i, thumb.mean())
    if previous is not None:
        diff.append(cv2.absdiff(thumb, previous).mean())
    previous = thumb
    if i in (
        0,
        10,
        20,
        30,
        41,
        52,
        60,
        62,
        63,
        65,
        84,
        102,
        104,
        105,
        107,
        117,
        129,
        147,
        166,
        168,
        169,
        172,
        184,
        199,
        201,
        202,
        206,
        222,
        239,
        247,
        258,
        270,
        280,
        289,
        295,
        299,
    ):
        frames.append(thumb)
cap.release()
assert min(diff) > 0.1
print(
    "300 frames / 10 s; max frame delta at",
    np.argmax(diff) + 1,
    "minimum delta",
    round(min(diff), 2),
)
for k in range(2):
    rows = [np.hstack(frames[i : i + 6]) for i in range(k * 18, k * 18 + 18, 6)]
    assert cv2.imwrite(str(Path(os.environ["DUET"]) / f"slipqc{k}.jpg"), np.vstack(rows), [1, 96])
