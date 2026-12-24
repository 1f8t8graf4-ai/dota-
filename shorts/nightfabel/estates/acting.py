"""Upper body puppet. Coordinates in a 720 x 1280 set, depth positive toward camera."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import pairwise
from math import sin, sqrt

import numpy as np
from scipy.interpolate import PchipInterpolator

V = np.array


def curve(t, *keys):
    return float(_track(keys)(t))


@lru_cache(120)
def _track(keys):
    return PchipInterpolator(*np.array(keys).T, extrapolate=False)


def ease(t, a, b):
    x = max(0, min(1, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


@dataclass(frozen=True)
class Build:
    half_shoulders: float = 185
    upper_arm: float = 257
    forearm: float = 242
    neck: float = 182
    head: float = 1.0


@dataclass
class Arm:
    shoulder: np.ndarray
    elbow: np.ndarray
    wrist: np.ndarray


def reach(start, end, pole, body):
    """Two rigid bones. Project pole onto elbow circle and solve by cosine rule."""
    d = end - start
    n = np.linalg.norm(d)
    a, b = body.upper_arm, body.forearm
    assert abs(a - b) < n < a + b, (n, start, end)
    u = d / n
    v = pole - u * np.dot(pole, u)
    x = (n * n + a * a - b * b) / (2 * n)
    elbow = start + x * u + sqrt(max(0, a * a - x * x)) * v / np.linalg.norm(v)
    return Arm(start, elbow, end)


# horizontal lip span, opening, upper teeth, protrusion
MOUTHS = {
    "-": (1, 0, 0, 0),
    "m": (0.92, 0, 0, 0),
    "v": (0.91, 0.16, 0.78, 0.08),
    "i": (1.13, 0.28, 0.66, 0),
    "e": (1.06, 0.53, 0.42, 0),
    "a": (0.94, 1, 0.20, 0.1),
    "o": (0.65, 0.77, 0.1, 0.76),
    "u": (0.49, 0.46, 0.05, 1),
    "s": (0.96, 0.21, 0.9, 0.13),
    "l": (1, 0.43, 0.48, 0),
    "d": (0.95, 0.31, 0.52, 0.1),
}
# Вы куда смотрели, когда подписывали?
PHRASE = [
    (0, "-"),
    (0.82, "-"),
    (0.91, "v"),
    (1.05, "i"),
    (1.17, "d"),
    (1.26, "u"),
    (1.36, "d"),
    (1.49, "a"),
    (1.61, "s"),
    (1.68, "m"),
    (1.77, "o"),
    (1.87, "d"),
    (1.99, "e"),
    (2.12, "l"),
    (2.22, "i"),
    (2.37, "-"),
    (2.76, "-"),
    (2.88, "d"),
    (2.99, "o"),
    (3.13, "d"),
    (3.25, "a"),
    (3.37, "m"),
    (3.46, "o"),
    (3.55, "d"),
    (3.61, "m"),
    (3.71, "i"),
    (3.81, "s"),
    (3.91, "i"),
    (4, "v"),
    (4.09, "a"),
    (4.19, "l"),
    (4.29, "i"),
    (4.45, "-"),
    (7, "-"),
]


def speak(t, score=PHRASE):
    for (a, l), (b, r) in pairwise(score):
        if t <= b:
            k = ease(t, a, b)
            return (1 - k) * V(MOUTHS[l]) + k * V(MOUTHS[r])
    return V(MOUTHS["-"])


class Boss:
    def __init__(self, t, body=Build()):
        def k(*pairs):
            return curve(t, (0, pairs[0][1]), *pairs, (7, pairs[-1][1]))

        self.t = t
        self.lips = speak(t)
        self.close = max(
            1 - ease(abs(t - a), 0.008, 0.104) for a in [0.46, 2.50, 4.71, 6.21]
        )
        self.eyes = k(
            (0.24, 1),
            (0.4, 0),
            (2.28, 0),
            (2.44, 1),
            (3.36, 1),
            (3.53, 0),
            (6.1, 0),
            (6.32, 0.12),
        )
        self.brow = k(
            (0.65, 0),
            (1.32, 1),
            (1.65, 0.72),
            (2.25, 0.25),
            (2.6, -0.3),
            (3.5, -0.35),
            (4.20, 0.6),
            (4.65, 0.32),
            (5.5, 0.16),
            (6.5, 0.3),
        )
        self.pitch = k(
            (0.29, 0.71),
            (0.8, -0.25),
            (1.27, -0.32),
            (1.57, 0.05),
            (2.08, -0.09),
            (2.35, 0.04),
            (2.94, 1),
            (3.35, 0.95),
            (3.89, 0.16),
            (4.15, 0.34),
            (4.55, -0.06),
            (5.3, -0.24),
            (6.55, -0.16),
        )
        self.yaw = k(
            (0.2, 0.3),
            (1.05, 0.94),
            (2.29, 1),
            (3.03, 0.18),
            (3.32, 0.21),
            (4.23, 0.84),
            (5.4, 0.95),
            (6.5, 0.83),
        )
        self.roll = k(
            (0.26, 6),
            (1, -4),
            (1.57, -1),
            (2.15, -3),
            (3.08, 4),
            (4.26, -5),
            (5.13, -2),
            (6.49, -3),
        )
        self.lean = f = k(
            (0.35, 0),
            (1.12, 0.14),
            (2.15, 0.23),
            (2.48, 0.24),
            (3.44, 0.95),
            (3.99, 1),
            (4.45, 0.90),
            (5.52, 0.46),
            (6.48, 0.50),
        )
        self.push = ease(t, 3.10, 3.90)
        self.release = ease(t, 4.08, 5.21)
        self.lift = k(
            (0.15, 0),
            (0.62, 0.4),
            (1.18, 0),
            (2.28, 0),
            (2.73, 1),
            (3.08, 0),
            (4, 0),
            (4.54, 0.9),
            (5.23, 0),
        )
        self.breath = 4 * sin(3 * t - 0.7)
        self.chest = V([405 - 55 * f, 592 + 49 * f + self.breath, 105 * f])
        self.scale = 1 + 0.106 * f
        self.neck = self.chest + V([-17 - 8 * f, -72 * self.scale, 37])
        self.head = self.neck + V(
            [
                13 - 26 * self.yaw - 8 * f,
                72 * self.scale - body.neck + 17 * self.pitch + 9 * f,
                16 + 63 * f,
            ]
        )
        self.size = body.head * (1 + 0.18 * f)
        self.paper = V([205 - 68 * self.push, 907 + 104 * self.push])
        self.arms = []
        # The sliding hand and the file share a target throughout the contact interval.
        hand = self.paper + V(
            [
                -63 * (1 - ease(t, 2.31, 3.03)) - 8 * self.release,
                -19 * (1 - ease(t, 2.31, 3.03)) - 147 * self.release - 54 * self.lift,
            ]
        )
        self.contact = hand
        for sign in (-1, 1):
            s = self.chest + V(
                [
                    sign * body.half_shoulders * self.scale,
                    sign * (9 + 6 * self.yaw) + 23,
                    sign * 34,
                ]
            )
            if sign < 0:
                w = V([*hand, 267 + 72 * self.push - 140 * self.release])
            else:
                w = V([614 - 34 * f, 890 + 8 * f + 1.3 * sin(3 * t), 306])
            self.arms.append(reach(s, w, V([sign * 0.87, 1.0, -0.64]), body))
