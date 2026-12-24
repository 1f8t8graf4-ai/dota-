"""Decode the delivered file and sample the story every half second."""

import av, cv2, numpy as np, os, sys
from pathlib import Path

cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def check(path, boards=True):
    with av.open(str(path)) as f:
        v = f.streams.video[0]
        v.thread_count = 4
        v.thread_type = "AUTO"
        assert (
            v.average_rate == 30
            and v.frames == 3600
            and v.duration * v.time_base == 120
        )
        assert (v.width, v.height) in [(1080, 1920), (720, 1280)]
        assert len(f.streams.audio) == int("FX" in path.name)
        prev = None
        ds = []
        frames = []
        for i, fr in enumerate(f.decode(video=0)):
            assert abs(fr.time - i / 30) < 0.00001
            im = fr.reformat(width=135, height=240, format="bgr24").to_ndarray()
            if i < 3492:
                assert 4 < im.mean() < 246, (i, im.mean())
            if prev is not None:
                ds.append(cv2.absdiff(im, prev).mean())
            prev = im
            if boards and i % 15 == 6:
                cv2.putText(
                    im, str(i), (6, 15), 0, 0.41, (17, 244, 238), 1, cv2.LINE_AA
                )
                frames.append(im)
                if len(frames) == 30:
                    assert cv2.imwrite(
                        str(cache / f"final{i//450}.jpg"),
                        np.vstack(
                            [np.hstack(frames[k : k + 6]) for k in range(0, 30, 6)]
                        ),
                        [1, 95],
                    )
                    frames = []
        assert i == 3599
        still = np.nonzero(np.array(ds[:3490]) < 0.1)[0].tolist()
        print(
            path.name,
            v.frames,
            "frames",
            v.width,
            v.height,
            len(f.streams.audio),
            "audio, low motion before the intentional final blackout",
            still[:30],
        )
        assert len(still) < 20


if __name__ == "__main__":
    for j, path in enumerate(sys.argv[1:]):
        check(Path(path), not j)
