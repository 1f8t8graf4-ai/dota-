"""Direct the continuing scenes against one 30Hz edit clock. Use uncaptioned scene geometry."""

from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis")]
from design import *
import design, suite, estate, nightlife, offer, contract, neon, pedal
from scipy.interpolate import PchipInterpolator

# Bank city, hero floors and interiors are built separately. Let the moving
# divider take us up a floor, then enter behind the desk.
prior = suite.begin


def bank(i):
    def aim(eye, look, angle=52, night=0, roll=0):
        eye = np.array(eye)
        if i < 511:
            u = E(i, 455, 510)
            eye += np.array([0.56 * (1 - u), 0.38 * (1 - u), 0.64 * (1 - u) - 0.23 * u])
            roll = 0.062 * (1 - u)
        elif i < 565:
            u = E(i, 511, 564)
            eye += np.array([-0.31, 0.21, 0.39]) * (1 - u)
        elif i >= 1764:
            u = E(i, 1780, 1799)
            eye = mix(eye, [0.023, 1.66, 1.136], u)
            look = mix(look, [0.01, 0.76, 0.756], u)
            angle -= u * 15
        prior(eye, look, angle, night, roll)

    suite.begin = aim
    if i >= 1764:
        suite.office(i, True, True)
    else:
        suite.bank(i)


# The crane rises to the mezzanine, banks over the booths then dives toward
# the print at the rear. Preserve the final wall-to-estimate projection.
sweep = PchipInterpolator(
    [914, 939, 965, 990, 1020, 1044, 1064, 1079],
    [
        [0, 2.46, 11.48, 0, 2.46, -6, 72, 0],
        [-0.37, 3.8, 7.3, 0, 1.8, -7, 77, -0.053],
        [-2.64, 7.58, 4.41, 1.15, 0.85, -6, 75, -0.091],
        [-1.79, 3.25, 4.96, -2.61, 0.71, -0.32, 68, 0.038],
        [1.73, 1.66, 4.04, -0.6, 4.38, -7, 76, 0.095],
        [3.32, 3.48, 1.4, -1.51, 4.65, -9, 80, 0.021],
        [1.6, 5.06, 5.2, 0.0, 3.86, -8, 75, -0.026],
        [0.42, 4.08, 10.06, 0, 3.65, -6, 75, 0],
    ],
)
oldinterior = nightlife.interior


@memo(None)
def details():
    a, b, d, f, g = oldinterior()
    for side in (-1, 1):
        for j in range(7):
            z = 4 - 3 * j
            for k in range(3):
                x = side * (7.52 + k * 0.4)
                b.box((x, 4.94, z), (0.32, 1.17, 0.94), "234450", 0.117, 0.44)
            b.cyl(side * 6.4, 4.85, z, 0.057, 0.96, "b27432", 1)
            b.cyl(side * 6.4, 5.34, z, 0.49, 0.07, "674433", 1)
            b.ball((side * 6.4, 5.52, z), (0.094, 0.166, 0.094), "ffc783", 6.9)
        for j in range(5):
            x = side * (0.8 + j * 0.93)
            g.cyl(x, 0.71, -13.94, 0.075, 1.37, "aa6545", 1)
            g.cyl(x, 0.14, -13.94, 0.34, 0.1, "c59668", 1)
            g.cyl(x, 1.39, -13.94, 0.36, 0.19, "9c3d36", 0.34)
            nightlife.circle(g, 0.26, 0.52, -13.94, "e29848", 0.027, 1, x)
        for j in range(6):
            x = side * 5.11
            a.box((x, 4.18, -16 + 4 * j), (0.23, 0.18, 3.5), "ffc36a", 0.046, 6.52)
    # Permanent work lights, upper gallery and scaffolding under the rig.
    for s in (-1, 1):
        for j in range(5):
            z = -14.4 + 4.9 * j
            for y in (4.72, 5.24):
                a.box((s * 5.17, y, z), (0.085, 0.04, 4.86), "a56b43", m=1)
            for x in [5.4, 6.17]:
                a.cyl(x * s, 2.1, z, 0.061, 4.22, "716254", 1)
                a.tube((x * s, 0, z), (x * s, 4.2, z - 4.9), 0.038, "584537", 1)
            for y in (0.16, 3.98):
                a.box((5.27 * s, y, z), (0.05, 0.037, 4.81), "f29754", m=6.04)
        for k in range(17):
            a.box((s * (2.68 + k * 0.34), 4.47, -18.96), (0.084, 8.77, 0.16), "78534b")
        for j in range(6):
            a.cyl(s * 4.62, 9.91, 6 - 4 * j, 0.25, 1.61, "3b2536")
            a.cyl(s * 4.62, 9.09, 6 - 4 * j, 0.24, 0.05, "ffdb9c", 6.9)
    return a, b, d, f, g


nightlife.interior = details


def club(i):
    def cam(eye, look, angle=52, night=0, roll=0):
        if 914 <= i <= 1079:
            x = sweep(i)
            eye, look, angle, roll = x[:3], x[3:6], x[6], x[7]
        prior(eye, look, angle, night, roll)

    nightlife.begin = cam
    nightlife.club(i)


def land(i):
    def view(eye, look, angle=52, night=0, roll=0):
        if i < 825:
            u = E(i, 765, 823)
            eye = mix([-5.1, 8.9, 14.4], [2.2, 3.68, 10.48], u)
            look = mix([0.1, 1.0, -0.9], [-0.6, 0.7, 0.76], u)
        else:
            t = E(i, 1487, 1523)
            eye = mix([2.2, 3.68, 10.48], eye, t)
            # Finish at the very same riverbank, but inside the perimeter.
            u = E(i, 1568, 1634)
            eye = mix(eye, [2.88, 1.75, 6.26], u)
            look = mix(look, [2.65, 0.71, 3.62], u)
        prior(eye, look, angle, night, roll)

    estate.begin = view
    estate.land(i)


def frame(i):
    if i < 99:
        pedal.throttle(181 + i - 79)
    elif i < 598:
        bank(i + 51)
    elif i < 714:
        contract.paper(i + 51)
    elif i < 774:
        land(i + 51)
    elif i < 825:
        neon.outside(i)
    elif i < 1110:
        club(i)
    elif i < 1487:
        offer.phone(i)
    elif i < 1635:
        land(i)
    elif i < 1764:
        contract.paper(i)
    else:
        bank(i)
    return out()


if __name__ == "__main__":
    arg = sys.argv[1:]
    frames = range(*map(int, arg[:2])) if len(arg) == 2 else map(int, arg)
    for i in frames:
        im = frame(i)
        if not cv2.imwrite(str(cache / f"rbody{i}.jpg"), im, [1, 97]):
            raise IOError(i)
        if i % 60 == 0:
            print(i, flush=True)
