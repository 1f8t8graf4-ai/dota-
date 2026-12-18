"""Decode the delivery, check timestamps, count black frames and export edit points."""

from pathlib import Path
import cv2, json, os, re, subprocess as sp
import numpy as np

root = Path(__file__).resolve().parent
mp4 = root / "Zavtra-Motion.mp4"
w = Path(os.environ["DUET"])
streams = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", mp4])
)["streams"]
v, a = streams
assert (v["width"], v["height"], v["r_frame_rate"], v["codec_name"], a["codec_name"]) == (
    1080,
    1920,
    "30/1",
    "h264",
    "aac",
)
assert all(abs(float(s["duration"]) - 60) < 0.002 for s in streams)
assert all(float(s["start_time"]) == 0 for s in streams)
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
            mp4,
        ]
    )
    .decode()
    .strip(),
    sep="\n",
)
assert len(pts) == 1800 and np.abs(np.sort(pts) - np.arange(1800) / 30).max() < 0.001
srt = (root.parent / "tableau" / "Zavtra-Tableau.srt").read_text(encoding="utf-8")
t = [float(q.replace(",", ".")) for q in re.findall(r"00:00:(\d\d,\d\d\d)", srt)]
assert len(t) == 76 and all(x < y for x, y in zip(t, t[1:]))
selected = [
    0,
    13,
    22,
    55,
    72,
    115,
    171,
    202,
    225,
    226,
    256,
    326,
    327,
    420,
    457,
    458,
    518,
    599,
    645,
    688,
    761,
    804,
    824,
    825,
    910,
    950,
    951,
    999,
    1032,
    1082,
    1118,
    1119,
    1159,
    1254,
    1286,
    1311,
    1351,
    1405,
    1450,
    1478,
    1485,
    1490,
    1528,
    1561,
    1611,
    1682,
    1748,
    1785,
]
frames = []
proc = sp.Popen(
    [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-i",
        mp4,
        "-an",
        "-s",
        "180x320",
        "-pix_fmt",
        "bgr24",
        "-f",
        "rawvideo",
        "-",
    ],
    stdout=sp.PIPE,
)
n = 0
while True:
    b = proc.stdout.read(180 * 320 * 3)
    if not b:
        break
    f = np.frombuffer(b, dtype=np.uint8).reshape((320, 180, 3))
    assert f.mean() > 5, n
    if n in selected:
        frames.append(f.copy())
    n += 1
assert proc.wait() == 0 and n == 1800
for k in range(3):
    sheet = np.vstack([np.hstack(frames[j : j + 4]) for j in range(16 * k, 16 * k + 16, 4)])
    cv2.imwrite(str(w / f"motion{k}.jpg"), sheet, [1, 95])
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", mp4, "-vn", "-f", "null", "-"], check=True)
print(n, "frames,", len(t) // 2, "speech cues, start and duration verified")
