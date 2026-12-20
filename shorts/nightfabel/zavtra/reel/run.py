import sys, os, subprocess as sp, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

dest = Path(os.environ.get("TEMP", ".")) / "NFMinute"
dest.mkdir(exist_ok=True)


def task(r):
    a, b = r
    with open(dest / f"job{a}.txt", "w") as log:
        sp.run(
            [sys.executable, "-u", "run.py", "part", str(a), str(b)],
            stdout=log,
            stderr=sp.STDOUT,
            check=True,
        )
    print(a, b, "ready", flush=True)


if sys.argv[1:2] == ["part"]:
    from minute import *

    start = time.monotonic()
    for i in range(int(sys.argv[2]), int(sys.argv[3])):
        for k in (0, 1):
            path = dest / f"{k}-{i:04d}.jpg"
            if path.exists() and len(sys.argv) < 5:
                continue
            img = frame(i, k)
            assert img.shape == (H, W, 3)
            assert cv2.imwrite(
                str(path),
                img,
                [
                    cv2.IMWRITE_JPEG_QUALITY,
                    97,
                    cv2.IMWRITE_JPEG_SAMPLING_FACTOR,
                    cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444,
                ],
            )
        if i % 20 == 0:
            print(i, round(time.monotonic() - start, 1))
else:
    points = [
        0,
        54,
        101,
        176,
        226,
        277,
        406,
        500,
        587,
        714,
        825,
        905,
        940,
        995,
        1050,
        1113,
        1274,
        1375,
        1547,
        1640,
        1800,
    ]
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(task, zip(points, points[1:])))
