"""Decode and check a 60-second cut. Save an inspection sheet per 15 seconds."""

from pathlib import Path
import cv2, os, numpy as np, av, sys
from traffic import flow

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def verify(path, fx, report=False):
    with av.open(str(path)) as f:
        v = f.streams.video[0]
        v.thread_count = 4
        v.thread_type = "AUTO"
        assert v.average_rate == 30 and v.frames == 1800 and v.duration * v.time_base == 60
        assert (v.width, v.height) in [(1080, 1920), (720, 1280)]
        assert len(f.streams.audio) == int(fx)
        if fx:
            sound = f.streams.audio[0]
            assert sound.rate == 48000 and abs(sound.duration * sound.time_base - 60) < 0.01
        prev = None
        ds = []
        frames = []
        for i, fr in enumerate(f.decode(video=0)):
            assert abs(fr.time - i / 30) < 0.00001
            im = fr.reformat(width=162, height=288, format="bgr24").to_ndarray()
            assert 5 < im.mean() < 246, (i, im.mean())
            if prev is not None:
                ds.append(cv2.absdiff(im, prev).mean())
            prev = im
            if report and i % 15 == 6:
                cv2.putText(im, str(i), (6, 19), 0, 0.47, (17, 244, 238), 1, cv2.LINE_AA)
                frames.append(im)
                if len(frames) == 30:
                    assert cv2.imwrite(
                        str(cache / f"reviewRush{i//450}.jpg"),
                        np.vstack([np.hstack(frames[k : k + 6]) for k in range(0, 30, 6)]),
                        [1, 95],
                    )
                    frames = []
        assert i == 1799
        still = np.nonzero(np.array(ds) < 0.1)[0].tolist()
        assert len(still) < 3, still
        print(path.name, "1800 frames, audio", fx, "low motion", still, flush=True)


def road():
    columns = flow()
    clearance = 999
    for i in range(169, 300):
        t = (i - 169) / 30
        hero = t * (6.4 + 3.45 * t)
        for x, y, v, _ in columns:
            if abs(y + 5.4) < 2.1:
                clearance = min(clearance, abs(hero - x - v * t) - 5.6)
    assert clearance > 0
    print("Minimum longitudinal clearance to same-lane traffic (m)", round(clearance, 1))


if __name__ == "__main__":
    road()
    verify(root / "Zavtra-Rush.mp4", False, True)
    if "exports" in sys.argv:
        downloads = Path.home() / "Downloads"
        verify(downloads / "Zavtra-Rush-720.mp4", False)
        verify(downloads / "Zavtra-Rush-FX.mp4", True)
