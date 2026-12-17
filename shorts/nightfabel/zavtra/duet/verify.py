"""Check deliverables, cut boundaries and the relationship between the side-by-side and verticals."""

from pathlib import Path
import cv2, numpy as np, json, subprocess, os

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)
tags = {
    "AB": (1440, 1536),
    "Phone": (960, 1024),
    "A-ChatGPT": (720, 1280),
    "B-Gemini": (720, 1280),
}
for tag, size in tags.items():
    p = root / ("Zavtra-" + tag + ".mp4")
    t = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(p)]
        )
    )["streams"]
    v, a = t[:2]
    assert (v["width"], v["height"]) == size and v["pix_fmt"] == "yuv420p"
    assert int(v["nb_frames"]) == 1800 and v["avg_frame_rate"] == "30/1"
    assert a["codec_name"] == "aac" and a["channels"] == 2 and v["codec_name"] == "h264"
    assert abs(float(a["duration"]) - 60) < 0.01 and float(v["duration"]) == 60
    with p.open("rb") as f:
        header = f.read(4096)
    assert b"moov" in header and b"mdat" not in header
    print(tag, size, p.stat().st_size, flush=True)
cuts = [
    5,
    70,
    159,
    223,
    259,
    325,
    450,
    511,
    638,
    683,
    729,
    767,
    808,
    856,
    953,
    1015,
    1050,
    1087,
    1140,
    1214,
    1254,
    1296,
    1343,
    1373,
    1413,
    1428,
    1448,
    1457,
    1462,
    1533,
    1608,
    1654,
    1690,
    1755,
    1772,
    1797,
]
points = [
    17,
    115,
    212,
    296,
    373,
    549,
    747,
    842,
    898,
    1032,
    1200,
    1357,
    1498,
    1642,
    1773,
]
thumbnails = {}
checkset = {f + k for f in cuts for k in range(-2, 3)}
r = cv2.VideoCapture(str(root / "Zavtra-AB.mp4"))
imgs = []
count = 0
bad = []
while True:
    ok, a = r.read()
    if not ok:
        break
    f = count
    count += 1
    if f in points:
        imgs.append(cv2.resize(a, (480, 512), interpolation=cv2.INTER_AREA))
    if f in checkset:
        thumbnails[f] = cv2.resize(a, (270, 288), interpolation=cv2.INTER_AREA)
    if a[88:1368:10, ::10, :].std() < 3:
        bad.append(f)
r.release()
assert count == 1800, count
print("Uniform images (intentional wipes):", bad)
for k in range(0, len(cuts), 6):
    rows = [
        np.hstack([thumbnails[f + i] for i in range(-2, 3)]) for f in cuts[k : k + 6]
    ]
    cv2.imwrite(str(cache / f"cuts{k // 6}.jpg"), np.vstack(rows), [1, 91])
cv2.imwrite(
    str(root / "Duet.jpg"),
    np.vstack([np.hstack(imgs[i : i + 3]) for i in range(0, len(imgs), 3)]),
    [1, 94],
)
