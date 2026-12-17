"""An overlapping collar, lapels and a swept hairline that follow the head and chest."""

from sets import *
import cast


def jacket():
    src = cast.coat(True)
    m = Mesh()
    m.items = src.items[:2]

    # The panels are sampled from the jacket's changing radius.
    def patch(coords, col, k):
        q = []
        for row in coords:
            line = []
            for x, y, z in row:
                radius = np.interp(
                    y,
                    [
                        -5.5,
                        -4.34,
                        -2.62,
                        -1.34,
                        -0.97,
                        -0.71,
                        -0.58,
                        -0.35,
                        -0.08,
                        0.03,
                    ],
                    [1.54, 1.6, 1.96, 2.28, 2.26, 2.16, 1.89, 1.02, 0.68, 0.57],
                )
                depth = 0.476 * (max(0.04, radius**2 - x**2) ** 0.5)
                line.append([x, y, 0.046 + z + max(depth, 0.525)])
            q.append(line)
        m.grid(q, col, k)

    yy = [
        -0.078,
        -0.27,
        -0.35,
        -0.52,
        -0.58,
        -0.71,
        -0.97,
        -1.34,
        -1.61,
        -2.27,
        -2.87,
        -3.39,
    ]

    def width(y):
        return (0.628 + 0.116 * min(1, -y / 0.37)) * max(0.012, (1 + y / 3.39))

    patch(
        [[(-width(y), y, 0.02), (0, y, 0.041), (width(y), y, 0.02)] for y in yy],
        "c3cfda",
        5,
    )
    patch(
        [
            [(-w, y, 0.12), (0, y, 0.153), (w, y, 0.12)]
            for y, w in zip(
                yy,
                [
                    0.1,
                    0.19,
                    0.207,
                    0.124,
                    0.087,
                    0.09,
                    0.104,
                    0.116,
                    0.128,
                    0.145,
                    0.085,
                    0,
                ],
            )
        ],
        "69252b",
        0,
    )
    for s in [-1, 1]:
        patch(
            [
                [(s * 0.49, 0.14, -0.121), (s * 0.43, 0.14, -0.16)],
                [(s * 0.69, -0.32, 0.08), (s * 0.032, -0.19, 0.075)],
                [(s * 0.63, -0.58, 0.075), (s * 0.172, -0.49, 0.18)],
                [(s * 0.43, -0.814, 0.095), (s * 0.42, -0.8, 0.10)],
            ],
            "f9f6ec",
            5,
        )
        patch(
            [
                [(s * width(y), y, 0.084), (s * w, y, 0.059)]
                for y, w in zip(
                    yy,
                    [
                        0.645,
                        0.812,
                        0.878,
                        1.15,
                        1.24,
                        0.947,
                        1.178,
                        1.05,
                        0.916,
                        0.613,
                        0.27,
                        0.03,
                    ],
                )
            ],
            "344860",
            0,
        )
        m.pipe(
            [
                (s * 0.52, -0.122, 0.41),
                (s * 0.64, 0.049, 0.26),
                (s * 0.68, -0.08, -0.14),
                (s * 0.56, -0.1, -0.38),
            ],
            0.088,
            "edf1ff",
            5,
        )
    return m


def mane(m):
    # Scalp in angular patches, rooted at a single side part. No detached hair strands.
    def curve(a, t):
        b = (
            -0.087
            + 0.67 * np.cos(a)
            + 0.082 * np.sin(2 * a)
            - 0.101 * np.cos(5 * a + 0.86)
            + 0.114 * np.exp(-(((a + 0.16) / 0.592) ** 2))
        )
        w = b + (pi * 0.5 - b) * t
        d = 0.063 * np.cos(a - 1) * np.sin(pi * t) + 0.012 * np.cos(
            a * 15 + t * 6
        ) * np.cos(w)
        return np.stack(
            (
                (0.912 + d) * np.cos(w) * np.sin(a) - 0.121 * t,
                1.51 + (1.24 + d) * np.sin(w),
                0.173 + (1.092 + d) * np.cos(w) * np.cos(a) + 0.092 * t,
            ),
            -1,
        )

    u, v = np.meshgrid(np.linspace(-pi, pi, 130), np.linspace(0, 1, 29))
    m.grid(curve(u, v), "be8445", 4)
    for i, a in enumerate(np.linspace(-2.87, 2.4, 87)):
        t = np.linspace(0.005, 0.91, 18)
        pts = curve(a + 0.12 * np.sin(t * pi) - 1.81 * t, t)
        m.pipe(
            pts,
            0.003 + (0.012 + 0.006 * sin(i * 8)) * np.sin(pi * t)[:, None, None],
            "deae66" if i % 4 == 0 else "815728",
            4,
            5,
        )
