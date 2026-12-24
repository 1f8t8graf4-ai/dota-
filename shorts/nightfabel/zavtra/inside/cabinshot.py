from stage import *


# Replace warm leather palette with blue-black automotive leather and oxblood duffel.
def paint(m, pairs):
    a = np.concatenate(m.verts)
    for old, new in pairs.items():
        sel = np.linalg.norm(a[:, 6:9] - col(old), axis=1) < 0.002
        a[sel, 6:9] = col(new)
    m.verts = [a]
    return m


def bags():
    eng.fs = (
        eng.fs.replace("float d=max", "if(K==4)base*=.63; float d=max")
        .replace("grain.r*.36", "grain.r*.11")
        .replace("grain.r*.48", "grain.r*.22")
        .replace("grain*.115", "grain*.045")
    )
    e = eng.Engine(W, H, cabin.atlas())
    e.add(
        "seat",
        paint(
            cabin.cabin(),
            {
                "352b2a": "334051",
                "312625": "273548",
                "392c29": "334357",
                "282328": "222d40",
                "94705b": "788496",
                "29282a": "1f2737",
            },
        ),
    )
    e.add(
        "bag",
        paint(
            cabin.bag(),
            {
                "232e35": "513a38",
                "334046": "513633",
                "634631": "986548",
                "231e1a": "39242a",
            },
        ),
    )
    e.add("strap", cabin.handles("front"))
    e.add("loop", cabin.handles("back"))

    def frame(f):
        t = (f - 60) / 90
        u = s(t, -0.12, 1.25)
        parts = {"seat": tr()}
        cabin.luggage(
            tr([-0.02, 0.052, 0.04], [0, -0.17, -0.017]),
            -0.11 - 0.46 * damp(t * 3 - 0.07, 11),
            parts,
            -0.28 * damp(t * 3 - 0.19),
        )
        eye = [-0.34 + 0.62 * u, 0.71 + 0.23 * u, 1.15 - 0.49 * u]
        aim = [-0.12 + 0.155 * s(t, -0.1, 0.4), 0.28 - 0.06 * u, 0.02]
        a = e.draw(
            parts,
            eye,
            aim,
            60 - 5 * u,
            [-0.89 + 1.65 * t, 0.93, 0.35],
            [1.04, 0.92, 0.78],
            [0.41, 0.56, 0.77],
            [0.65, 0.74, 0.92],
            mode=1,
            time=t * 3,
            focus=[0, 0.18, 0],
            cone=104,
            roll=-0.089 + 0.2 * u,
        )
        glow(a, 710 - 745 * t, 234, [68, 48, 22], 130, 722)
        y, x = np.ogrid[0:H, 0:W]
        shift = np.exp(-(((x + 0.41 * y - 1350 + 1470 * t) / 213) ** 2))
        return np.clip(
            a * (0.78 + 0.29 * shift[:, :, None]) + shift[:, :, None] * [14, 10, 5],
            0,
            255,
        ).astype("uint8")

    render(60, 150, frame, 0.45)


if __name__ == "__main__":
    bags()
