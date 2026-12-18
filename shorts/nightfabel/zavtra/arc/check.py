from pathlib import Path
import cv2, numpy as np, sys, os

cv2.setNumThreads(1)


def check(name, n):
    c = cv2.VideoCapture(str(Path(__file__).parent / (name + ".mp4")))
    assert [int(c.get(i)) for i in [3, 4, 5, 7]] == [1080, 1920, 30, n]
    sheet = []
    last = None
    for i in range(n):
        ok, a = c.read()
        assert ok
        small = cv2.resize(a, (108, 192), interpolation=cv2.INTER_AREA)
        assert small.max() > 50 and not np.array_equal(last, small), i
        last = small
        if name == "Street" or i % 3 == 0:
            sheet.append(small)
    assert not c.read()[0]
    while len(sheet) % 60:
        sheet.append(sheet[-1])
    for i in range(0, len(sheet), 60):
        cv2.imwrite(
            os.environ["DUET"] + "/" + name + str(i) + ".jpg",
            np.vstack([np.hstack(sheet[k : k + 10]) for k in range(i, i + 60, 10)]),
        )
    print(name, n, "frames")


check(sys.argv[1], int(sys.argv[2]))
