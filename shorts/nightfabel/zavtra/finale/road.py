from street import *

s = Scene()


def frame(i):
    s.sequence = i
    f = (
        205 + (i - 2216) * 1.25
        if i < 2300
        else 202 + (i - 3045) * 0.81 if i < 3100 else 206 + (i - 3158) * 0.928
    )
    return s.frame(f)


cache = tmp

if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
