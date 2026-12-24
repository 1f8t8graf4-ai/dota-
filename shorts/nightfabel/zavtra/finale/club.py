"""VOODOO, 30 fps. python finale/club.py 774 1169 (both ends included)."""

import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis", "rush")]
from design import *
import lounge


def frame(i):
    if not 774 <= i <= 1169:
        raise ValueError(i)
    if i < 825:
        from clubdoor import outside

        outside(i)
    elif i < 914 or i >= 1110:
        lounge.tavern(i)
    else:
        from clubhall import floor

        floor(i)
    return out()


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[0] == "test":
        import cut

        tiles = []
        for i in map(int, args[2:]):
            im = frame(i)
            cut.titles(im, i)
            tiles.append(cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA))
        assert cv2.imwrite(str(cache / f"club{args[1]}.jpg"), np.hstack(tiles), [1, 97])
    else:
        a, b = map(int, args)
        for i in range(a, b + 1):
            im = frame(i)
            if not cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]):
                raise IOError(i)
            if i % 30 == 0 or i == b:
                print(i, flush=True)
