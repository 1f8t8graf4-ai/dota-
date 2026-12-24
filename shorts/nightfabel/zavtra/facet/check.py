"""Decode the delivery, check timestamps, count black frames and export edit points."""

from pathlib import Path
import cv2, json, os, re, subprocess as sp
import numpy as np

root = Path(__file__).resolve().parent
mp4 = root / "Zavtra-Facet.mp4"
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
assert all(abs(float(s["duration"]) - 60.6) < 0.002 for s in streams)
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
assert len(pts) == 1818 and np.abs(np.sort(pts) - np.arange(1818) / 30).max() < 0.001
srt = (root.parent / "tableau" / "Zavtra-Tableau.srt").read_text(encoding="utf-8")
t = [float(q.replace(",", ".")) for q in re.findall(r"00:00:(\d\d,\d\d\d)", srt)]
assert len(t) == 76 and all(x < y for x, y in zip(t, t[1:]))
selected = [
    10,
    23,
    54,
    78,
    132,
    169,
    186,
    198,
    206,
    214,
    220,
    236,
    262,
    304,
    339,
    375,
    430,
    480,
    529,
    572,
    605,
    663,
    717,
    743,
    790,
    842,
    875,
    924,
    978,
    994,
    1027,
    1084,
    1129,
    1166,
    1197,
    1248,
    1286,
    1320,
    1370,
    1408,
    1469,
    1507,
    1567,
    1617,
    1688,
    1749,
    1771,
    1791,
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
    if n < 1812:
        assert f.mean() > 5, (n, f.mean())
        previous = f.mean()
    else:
        # The last six frames intentionally fade to black.
        assert 0 < f.mean() < previous, (n, previous, f.mean())
        previous = f.mean()
    if n % 45 == 0:
        first = f.copy()
    if n % 45 == 44:
        assert cv2.absdiff(first, f).mean() > 1.5, n
    if n in selected:
        frames.append(f.copy())
    n += 1
assert proc.wait() == 0 and n == 1818
for k in range(3):
    sheet = np.vstack([np.hstack(frames[j : j + 4]) for j in range(16 * k, 16 * k + 16, 4)])
    cv2.imwrite(str(w / f"qcfacet{k}.jpg"), sheet, [1, 95])
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", mp4, "-vn", "-f", "null", "-"], check=True)
print(n, "frames,", len(t) // 2, "speech cues, start and duration verified")
