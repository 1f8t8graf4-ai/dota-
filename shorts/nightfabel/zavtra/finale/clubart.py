"""Shared Japanese print, rendered as linen and as a proof on the estimate."""

from design import *
from backdrop import screen


@memo(None)
def print_image():
    a = screen().copy()
    p = ImageDraw.Draw(a, "RGBA")
    rng = random.Random(746)
    # Sumi firs on the banks, wind streaks across the sun, birds in flight.
    for j in range(285):
        x = rng.randint(35, 1500)
        y = rng.randint(52, 249)
        p.line(
            (x, y, min(x + rng.randrange(9, 115), 1500), y),
            (255, 214, 155, rng.randrange(5, 68)),
            1,
        )
    for x, y, z in [
        (863, 198, 16),
        (917, 211, 12),
        (950, 245, 8),
        (634, 303, 13),
        (592, 292, 9),
    ]:
        p.polygon(
            [(x - z, y - z * 0.6), (x, y - 2), (x + z, y - z * 0.9), (x, y + 3)],
            "#281e26",
        )
    for s in (-1, 1):
        for j in range(65):
            x = 768 + s * rng.randint(245, 725)
            h = rng.randint(9, 87) * (abs(x - 768) / 320)
            y = 597 + 22 * sin(x / 38)
            p.line((x, y, x, y - h), "#101e2b", 3)
            for k in range(17):
                b = y - h * (1 - k / 21)
                w = (k + 1) * h / 108
                p.polygon(
                    [
                        (x, b - 6),
                        (x - w, b + rng.random() * 13),
                        (x, b + 6),
                        (x + w, b + rng.random() * 10),
                    ],
                    "#101e2b",
                )
    yy, xx = np.mgrid[:864, :1536].astype("f")
    noise = np.random.default_rng(814).normal(0, 5, xx.shape)
    light = (
        1
        + 0.031 * np.sin(xx * 2.7)
        + 0.032 * np.cos(yy * 2.1)
        + 0.016 * np.cos(xx * 0.05 + yy * 0.013)
    )
    return Image.fromarray(
        np.uint8(np.clip(np.asarray(a) * light[:, :, None] + noise[:, :, None], 0, 255))
    )


@memo(None)
def artpanel():
    m = Model()
    m.panel((0, 0, 0), 7.68, 4.32, texture(print_image()), m=5.0)
    for s in (-1, 1):
        for d, r, c, l in [
            (0.01, 0.04, "ffbc66", 5.1),
            (0.09, 0.125, "44252c", 0.48),
            (0.18, 0.059, "ba8449", 1),
            (0.25, 0.08, "201725", 0.36),
        ]:
            m.box(
                (0, s * (2.16 + d), 0),
                (7.68 + 2 * d + r, r, 0.19 + d * 0.28),
                c,
                r * 0.23,
                l,
            )
            m.box(
                (s * (3.84 + d), 0, 0),
                (r, 4.32 + 2 * d, 0.19 + d * 0.28),
                c,
                r * 0.23,
                l,
            )
    return m
