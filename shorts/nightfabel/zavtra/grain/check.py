"""Check exported frames, PTS and original sound and traffic."""

import av, cv2, subprocess as sp, numpy as np, os
from pathlib import Path

root = Path(__file__).resolve().parent
src = root / "Zavtra-Grain.mp4"
old = root.parent / "slip/Zavtra-Slip.mp4"
cache = Path(os.environ["DUET"])
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", src, "-f", "null", "-"], check=True)


def packets(path):
    with av.open(str(path)) as f:
        v = f.streams.video[0]
        a = f.streams.audio[0]
        assert v.width == 1080 and v.height == 1920 and v.frames == 300
        assert v.average_rate == 30 and v.duration * v.time_base == 10
        assert a.duration * a.time_base == 10 and a.rate == 48000
        return {
            (p.stream.index, p.pts): (p.dts, p.duration, bytes(p))
            for p in f.demux()
            if p.dts is not None
        }


a, b = packets(old), packets(src)
assert a.keys() == b.keys()
for k in a:
    if k[0] == 1 or not 60 * 512 <= k[1] < 170 * 512:
        assert a[k] == b[k], k

with av.open(str(src)) as f:
    prev = None
    frames = []
    ds = []
    for i, fr in enumerate(f.decode(video=0)):
        assert abs(fr.time - i / 30) < 0.00001
        im = cv2.resize(fr.to_ndarray(format="bgr24"), (216, 384), interpolation=cv2.INTER_AREA)
        assert 8 < im.mean() < 220, (i, im.mean())
        if prev is not None:
            ds.append(cv2.absdiff(im, prev).mean())
        prev = im
        if i in (
            0,
            59,
            61,
            62,
            63,
            64,
            69,
            76,
            88,
            98,
            103,
            104,
            105,
            106,
            108,
            116,
            124,
            132,
            138,
            150,
            159,
            165,
            168,
            169,
            170,
            174,
            225,
            249,
            277,
            299,
        ):
            frames.append(im)
    assert i == 299 and min(ds) > 0.1
    print(
        len(ds) + 1,
        "frames verified. Audio and frames 0-59, 170-299 are identical to the original bitstream.",
    )
    for j in [0, 1]:
        assert cv2.imwrite(
            str(cache / f"grainQC{j}.jpg"),
            np.vstack([np.hstack(frames[k : k + 5]) for k in range(15 * j, 15 * (j + 1), 5)]),
            [1, 96],
        )
