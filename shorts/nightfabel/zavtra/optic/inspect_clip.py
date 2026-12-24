from pathlib import Path
import cv2 as cv, numpy as np, sys, os

root = Path(os.environ["TEMP"]) / "nfStudy"
root.mkdir(exist_ok=True)
file = (
    Path.home()
    / "Downloads/Telegram Desktop/tiktok_zapiskiseregi_7720489160313752846.mp4"
)


def load():
    cap = cv.VideoCapture(str(file))
    old = None
    data = []
    n = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        q = cv.resize(fr, (144, 256), interpolation=cv.INTER_AREA)
        if n % 15 == 0:
            cv.imwrite(str(root / f"t{n}.jpg"), q)
        if not n % 3:
            cv.imwrite(
                str(root / f"p{n}.jpg"),
                cv.resize(fr, (288, 512), interpolation=cv.INTER_AREA),
            )
        y = cv.cvtColor(q, cv.COLOR_BGR2GRAY)
        fine = cv.absdiff(y, cv.GaussianBlur(y, (7, 7), 1.25))
        if old is not None:
            dif = cv.absdiff(q, old)
            mask = np.full(y.shape, True)
            mask[166:198, :] = False
            data.append(
                [
                    n,
                    np.mean(dif[mask]),
                    np.mean(dif[166:198]),
                    np.mean(dif.max(axis=2)[mask] > 42),
                    np.mean(y),
                    np.mean(fine),
                    np.mean(fine > 16),
                ]
            )
        old = q
        n += 1
    print(n)
    np.save(root / "dat.npy", data)
    for a in range(0, n, 900):
        sheet(range(a, min(a + 900, n), 15), 10, f"t{a}", 112)


def sheet(ids, cols, name, w=124):
    rows = []
    for i in ids:
        im = cv.imread(str(root / f"t{i}.jpg"))
        if im is None:
            continue
        im = cv.resize(im, (w, int(w * 16 / 9)))
        cv.rectangle(im, (0, 0), (44, 16), (8, 12, 16), -1)
        cv.putText(im, f"{i/30:g}", (2, 13), 0, 0.41, (20, 244, 253), 1, cv.LINE_AA)
        rows.append(im)
    while len(rows) % cols:
        rows.append(np.zeros_like(rows[0]))
    cv.imwrite(
        str(root / f"{name}-sheet.jpg"),
        np.vstack([np.hstack(rows[k : k + cols]) for k in range(0, len(rows), cols)]),
    )


if __name__ == "__main__":
    load()
