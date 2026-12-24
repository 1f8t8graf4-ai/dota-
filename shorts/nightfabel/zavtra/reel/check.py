"""Decode both halves, compare the released intercut, check timestamps and shot transitions."""

from finish import *
import json

cv2.setNumThreads(1)


def check():
    for k, n in enumerate(names):
        f = d / (n + ".mp4")
        probe = json.loads(
            sp.check_output(
                ["ffprobe", "-v", "error", "-show_streams", "-of", "json", f]
            )
        )
        v, a = probe["streams"]
        print(
            n,
            v["width"],
            v["height"],
            v["nb_frames"],
            v["avg_frame_rate"],
            a["duration"],
            flush=True,
        )
        assert (
            v["avg_frame_rate"] == "30/1"
            and v["nb_frames"] == "1800"
            and abs(float(a["duration"]) - 60) < 0.04
        )
        assert (v["width"], v["height"]) == ((1440, 1340) if k == 2 else (720, 1280))
    reader = [cv2.VideoCapture(str(d / (n + ".mp4"))) for n in names]
    seq = []
    diff = []
    old = None
    err = []
    for i in range(1800):
        l, r, b = [x.read()[1] for x in reader]
        pair = cv2.resize(b[60:], (180, 160), interpolation=cv2.INTER_AREA)
        assert 4 < pair.mean() < 250 and pair.std() > 9
        if old is not None:
            diff.append((cv2.absdiff(pair, old).mean(), i))
        old = pair
        if i % 15 == 0:
            ref = np.hstack(
                [cv2.resize(x, (90, 160), interpolation=cv2.INTER_AREA) for x in [l, r]]
            )
            err.append(cv2.absdiff(ref, pair).mean())
        if i in (
            0,
            49,
            89,
            145,
            175,
            180,
            216,
            268,
            306,
            369,
            444,
            507,
            635,
            668,
            682,
            693,
            695,
            697,
            700,
            702,
            705,
            709,
            740,
            786,
            820,
            859,
            911,
            969,
            1013,
            1081,
            1111,
            1140,
            1207,
            1250,
            1278,
            1306,
            1337,
            1364,
            1386,
            1469,
            1502,
            1585,
            1627,
            1679,
            1729,
            1799,
        ):
            seq.append(cv2.resize(b, (286, 266), interpolation=cv2.INTER_AREA))
    for f in reader:
        f.release()
    for j in [0, 24]:
        q = seq[j : j + 24]
        while len(q) % 4:
            q.append(np.zeros_like(q[0]))
        cv2.imwrite(
            str(d / f"review{j}.jpg"),
            np.vstack([np.hstack(q[i : i + 4]) for i in range(0, len(q), 4)]),
        )
    print("lowest movement", sorted(diff)[:4], "max mean error", max(err))
    assert max(err) < 6


if __name__ == "__main__":
    check()
