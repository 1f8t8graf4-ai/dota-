"""Vadim's run. 30 Hz timeline, distances in half-centimetres, floor y=0.
Both cameras use these same joints. Side 1 is the right side, closest to the tracking camera.
"""

from dataclasses import dataclass
from math import sin, cos, radians, atan2, sqrt, hypot, pi
from functools import lru_cache
import numpy as np
from scipy.interpolate import PchipInterpolator
from vadim import S, bend, beat, pulse

# Frame, distance travelled, first heel, support duration and maximum toe roll.
# After frame 143 he brakes, then brings the trailing foot forward.
marks = [
    (66, -12, -64, 12.7, 34),
    (76, 0, 26, 12.5, 50),
    (89, 98, 142, 7.8, 53),
    (98, 231, 283, 7.45, 54),
    (107, 395, 454, 7.1, 56),
    (116, 576, 634, 7.1, 55),
    (125, 756, 812, 7.2, 54),
    (134, 913, 974, 8.0, 41),
    (143, 1021, 1065, 12, 24),
    (154, 1094, 1151, 60, 0),
    (165, 1120, 1094, 60, 0),
]


# A continuous dolly first lets the runner get ahead, then tracks the departing car.
@lru_cache(None)
def track(points):
    return PchipInterpolator(*zip(*points))


def key(f, *pairs):
    return float(track(pairs)(np.clip(f, pairs[0][0], pairs[-1][0])))


def travel(f):
    return key(f, *[(m[0], m[1]) for m in marks])


def dolly(f):
    return key(
        f,
        (76, -132),
        (84, -124),
        (94, -58),
        (105, 99),
        (116, 282),
        (126, 493),
        (135, 695),
        (147, 919),
        (165, 992),
    )


def drive(f):
    return 335 * max(f / 30 - 2.32, 0) ** 2


def shift(a, angle, d):
    r = radians(angle)
    return (a[0] + sin(r) * d, a[1] + cos(r) * d)


@dataclass
class Sole:
    x: float
    y: float
    angle: float
    fixed: bool

    @property
    def ankle(self):
        return self.x, self.y

    def at(self, x, y=14):
        a = radians(self.angle)
        return self.x + x * cos(a) - y * sin(a), self.y + x * sin(a) + y * cos(a)


def contact(x, angle):
    # heel-first contact, flat support, and a pivot about the ball of the foot
    p = -13 if angle < 0 else 36
    a = radians(angle)
    return Sole(
        x + p - p * cos(a) + 14 * sin(a), -14 * cos(a) - p * sin(a), angle, True
    )


def foot(f, near):
    row = marks[0 if near else 1 :: 2]
    i = max(k for k, m in enumerate(row) if m[0] <= f)
    start, _, x, stance, toe = row[i]
    land = -9 if start > 80 else 0
    if start == 165:
        land = -3
    age = f - start
    if age <= stance or i == len(row) - 1:
        return contact(
            x, land * (1 - S(age, 0, 1.65)) + toe * S(age, stance * 0.52, stance + 0.5)
        )
    end, _, dest, _, _ = row[i + 1]
    u = (age - stance) / (end - start - stance)
    last = contact(x, toe * S(stance, stance * 0.52, stance + 0.5))
    nxt = contact(dest, -3 if end == 165 else -9)
    power = S(dest - x, 42, 328)
    # Fold the heel behind the knee, carry the foot through, and extend for landing.
    angle = key(
        u,
        (0, last.angle),
        (0.20, 30 + 42 * power),
        (0.55, 16 + 18 * power),
        (0.87, nxt.angle - 3),
        (1, nxt.angle),
    )
    run_x = key(
        u,
        (0, last.x),
        (0.21, last.x + 2 + 0.013 * (dest - x)),
        (0.53, last.x + 0.37 * (nxt.x - last.x)),
        (0.86, nxt.x - 0.05 * (dest - x)),
        (1, nxt.x),
    )
    run_y = key(
        u,
        (0, last.y),
        (0.34, -43 - 49 * power),
        (0.59, -39 - 24 * power),
        (0.85, -26 - 6 * power),
        (1, nxt.y),
    )
    return Sole(run_x, run_y, angle, False)


@dataclass
class Leg:
    hip: tuple
    knee: tuple
    shoe: Sole


@dataclass
class Arm:
    shoulder: tuple
    elbow: tuple
    wrist: tuple
    open: float


@dataclass
class Pose:
    hip: tuple
    chest: tuple
    head: tuple
    lean: float
    pitch: float
    twist: float
    speed: float
    legs: dict
    arms: dict


def posture(f):
    x = travel(f)
    speed = pulse(f, 76, 96, 134, 157)
    phase = float(np.interp(f, [m[0] for m in marks], np.arange(len(marks)))) * pi
    twist = cos(phase - 0.22) * (0.28 + 0.72 * speed) * (1 - S(f, 151, 167))
    lean = key(
        f,
        (76, 31),
        (80, 25),
        (88, 21),
        (101, 14),
        (113, 13),
        (123, 18),
        (132, 15),
        (141, 5),
        (147, -4),
        (155, 3),
        (167, 2),
        (185, 8),
        (194, 8),
    )
    # Compression occurs after impact. A straight leg is a hard upper bound on the pelvis.
    h = key(
        f,
        (76, 183),
        (79, 172),
        (85, 195),
        (91, 186),
        (99, 190),
        (138, 190),
        (149, 187),
        (161, 197),
        (169, 199),
        (182, 198),
        (194, 198.8),
    )
    h -= sum(
        (7 + 3 * speed) * beat(f, m[0] + 2.1, 2.4) for m in marks if 80 < m[0] < 160
    )
    h += speed * (4 - 4 * cos(phase * 2 - 1.6))
    soles = {s: foot(f, s == 1) for s in (-1, 1)}
    for s, shoe in soles.items():
        h = min(h, -shoe.y + sqrt(max(0, 185.7**2 - (x + 6 * s * twist - shoe.x) ** 2)))
    legs = {}
    hip = (x, -h)
    for s, shoe in soles.items():
        p = (x + 6 * s * twist, -h)
        legs[s] = Leg(p, bend(p, shoe.ankle, 92, 94), shoe)
    chest = shift(hip, 180 - lean, 113 - 5 * S(f, 168, 186))
    head = shift(chest, 180 - lean * 0.74 - 9, 48)
    nod = key(
        f,
        (76, 8),
        (84, 0),
        (98, -3),
        (116, 2),
        (127, -5),
        (141, -2),
        (164, -3),
        (171, 2),
        (183, 22),
        (194, 21),
    )
    arms = {}
    for s in (-1, 1):
        reach = pulse(f, 111, 120, 128, 146) if s == 1 else 0
        shoulder = (
            chest[0] - s * 13 * twist + 10 * reach,
            chest[1] + s * 3 * twist - 3 * reach + 5,
        )
        # Upper arm and forearm sweep in opposition to the same-side thigh.
        drive_arm = -s * cos(phase - 0.4)
        running = pulse(f, 79, 88, 137, 161)
        upper = (-12 + 51 * drive_arm) * running + (1 - running) * (-8 - 6 * s)
        lower = (76 + 45 * drive_arm) * running + (1 - running) * (5 - 4 * s)
        if s == 1:
            upper += 55 * (1 - S(f, 76, 85))
            lower += 117 * (1 - S(f, 76, 85))
            upper = upper * (1 - reach) + (76 + 3 * sin(f * 0.62)) * reach
            lower = lower * (1 - reach) + (113 + 3 * cos(f * 0.6)) * reach
            upper += 17 * beat(f, 146, 6)
            lower += 22 * beat(f, 146, 6)
        else:
            upper -= 18 * (1 - S(f, 76, 88))
            lower += 19 * (1 - S(f, 76, 89))
        upper += 6 * beat(f, 162, 4) - 3 * beat(f, 170, 4)
        lower += 13 * beat(f, 162, 5) - 5 * beat(f, 170, 4)
        upper += (3 * s - 1) * S(f, 166, 183)
        lower += 5 * S(f, 166, 183)
        el = shift(shoulder, upper, 66)
        wrist = shift(el, lower, 58)
        spread = max(reach, (1 - S(f, 76, 84)) if s == 1 else 0, 0.49 * S(f, 148, 165))
        arms[s] = Arm(shoulder, el, wrist, spread)
    return Pose(
        hip,
        chest,
        head,
        lean,
        nod + speed * 2 * cos(phase * 2 - 0.5),
        twist,
        speed,
        legs,
        arms,
    )
