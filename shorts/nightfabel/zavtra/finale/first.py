import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis", "rush")]
from design import *
import shoe, desk, lake, loan


def frame(i):
    if i < 99:
        shoe.throttle(i + 102)
    elif i < 714 or i >= 1635:
        loan.paper(i + 51 if i < 714 else round(1635 + (i - 1635) * 128 / 110))
    elif i < 774 or 1487 <= i < 1635:

        def camera(eye, look, angle=52, night=0, roll=0):
            if i < 774:
                e = E(i, 710, 781)
                eye = mix([-4.4, 8.3, 14.4], [2.2, 3.68, 10.48], e)
                look = mix([0.1, 1, -0.9], [-0.6, 0.7, 0.76], e)
            else:
                e = E(i, 1487, 1578)
                eye = mix([2.2, 3.68, 10.48], [-0.94, 1.98, 5.63], e)
                look = mix([-0.6, 0.7, 0.76], [0.03, 0.36, 1.44], e)
                e = E(i, 1565, 1635)
                eye = mix(eye, [2.88, 1.75, 6.26], e)
                look = mix(look, [2.65, 0.71, 3.62], e)
            begin(eye, look, angle, night, roll)

        lake.begin = camera
        lake.land(i + 51 if i < 774 else i)
    else:
        desk.phone(i)
    return out()


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
