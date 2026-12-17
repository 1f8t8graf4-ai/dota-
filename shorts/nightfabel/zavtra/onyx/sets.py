"""Source render for the facade, contract, expanding model, booth table and nightclub."""

from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "duet"))
from lens import *


def output(name, n, fn):
    w = Writer(name)
    for i in range(n):
        im = fn(i)
        if i % 16 == 0 or i == n - 1:
            print(name, i, flush=True)
            save(name, i, cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA))
        w.put(im)
    w.finish()


def tower():
    import bank as b

    s = b.shot
    fx = cache / "office"
    fx.mkdir(exist_ok=True)
    for name in ["stage.vert", "lens.frag", "stage.frag"]:
        txt = (root.parent / "ascent" / name).read_text()
        if name == "stage.frag":
            txt = txt.replace(
                "float shade=.29*exp(-max(0.,fd)*33.)+.38*exp(-max(0.,fd)*146.);",
                "float shade=(.29*exp(-max(0.,fd)*33.)+.38*exp(-max(0.,fd)*146.))*smoothstep(5.24,5.37,time);",
            ).replace("shade+=.24*exp", "shade+=.24*smoothstep(5.24,5.37,time)*exp")
        (fx / name).write_text(txt)
    s.ROOT = fx
    e = b.Bank(720)
    e.setup()
    e.u = 1
    e.textures["boss"].use(5)
    path = track(
        (0, -5.7, -28, 20.8, 0, -24.95, 4.7, 66, -5),
        (11, -1.7, -25, 17.4, 0, -23.9, 4.7, 59, -1),
        (27, -0.78, -23.86, 17.5, 0, -23.47, 4.7, 59, 0),
        (39, 0.38, -15.58, 18.1, 0, -15.2, 4.7, 58, 0.8),
        (74, 1.08, -14.92, 16.9, 0, -15.05, 4.7, 59, 0),
        (87, -1.2, -7.2, 17.18, 0, -6.84, 4.7, 60, -0.5),
        (114, -0.98, -6.1, 16.8, 0, -6.42, 4.7, 59, 0),
        (126, 0.09, 2.1, 15, 0, 3.54, 4.6, 58, 0.3),
        (131, 0.11, 3.7, 11.02, 0.04, 3.76, 4.7, 56, 0),
    )

    def facade(i):
        e.f = 325 + min(i, 124)
        t = 0.14 + i / 44
        s.curve = lambda _: path(i)
        e.timecode = t
        return e.frame(t)

    output("facade", 132, facade)

    def executive(i):
        if i < 54:
            u = i / 54
            x = [
                2.09 - 2.67 * u,
                1.36 + 0.29 * u,
                0.02 - 0.85 * u,
                -4.88 + 6.6 * u,
                1.36 - 0.62 * u,
                -15,
                53 - 7 * u,
                1.8 - 2 * u,
            ]
            t = 5.16
            e.f = 450 + i
        else:
            u = (i - 54) / 102
            a = track(
                (0, -1.47, 1.63, 3.98, 0.16, 1.23, 0.36, 52, -3),
                (0.37, -0.59, 1.37, 3.39, 0.015, 1.16, 0.09, 48, -1.48),
                (0.82, 0.34, 1.24, 2.60, 0.022, 1.10, -0.27, 46, 1.09),
                (1, 0.19, 1.38, 2.19, 0.04, 1.02, 0.04, 44, 0),
            )
            x = a(u)
            e.f = 511 + round(126 * u)
            t = 3.54 + 1.54 * u
        s.curve = lambda _: x
        e.timecode = t
        return e.frame(t)

    output("executive", 157, executive)

    def folder(i):
        f = 638 + i
        e.f = f
        t = np.interp(
            f,
            [638, 652, 686, 700, 721, 735, 779, 807],
            [5.11, 5.42, 5.91, 6.095, 6.76, 6.98, 7.23, 7.33],
        )
        x = b.original(t).copy()
        # Save screen space for the amount, then move focus to the land below it.
        q = S(f, 721, 741) * (1 - S(f, 754, 792))
        x[4] -= 0.016 * q
        x[5] += 0.057 * q
        x[1] -= 0.033 * q
        x[1] += 0.019 * S(f, 741, 770)
        x[7] -= 2.8 * (1 - S(f, 643, 740))
        if 729 <= f <= 768:
            e.textures["paper"].write(
                b.contract(1 + round(S(f, 729, 767) * 350)).tobytes()
            )
            e.textures["paper"].build_mipmaps()
        s.curve = lambda _: x
        e.timecode = t
        return e.frame(t)

    output("loan", 170, folder)


def land():
    import plots

    output(
        "land",
        186,
        lambda f: plots.shoot(
            round(1 + 46 * f / 38) if f < 39 else round(48 + 156 * (f - 39) / 146), 1
        ),
    )


if __name__ == "__main__":
    globals()[sys.argv[1]]()
