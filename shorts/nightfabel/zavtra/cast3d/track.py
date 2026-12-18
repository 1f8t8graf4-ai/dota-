"""Translate the approved stride contact marks to a 3D runner and rotating wheels."""

from scenes import *

sys.path.insert(0, str(here.parents[1] / "estates"))
import stride

sys.path.insert(0, str(here.parents[1] / "overnight"))
import street


def sedan(obj):
    m = Model()
    p = np.concatenate(obj.verts)
    v = np.zeros((len(p), 13), "f")
    v[:, :9] = p[:, :9]
    v[:, 10] = -1
    v[:, 9] = np.select(
        [p[:, 9] == 11, p[:, 9] == 3, p[:, 9] == 7, p[:, 9] == 5], [7, 1, -2, 1], 0
    )
    m.mesh.append(v[np.concatenate(obj.idx)])
    return m


car = sedan(street.sedan("192639"))
wheel = sedan(street.wheel())


@lru_cache(None)
def shoe():
    o = Model()
    o.box((0.055, -0.052, 0), (0.258, 0.036, 0.106), "22191c", 0.016)
    o.ball((0.062, -0.023, 0), (0.119, 0.041, 0.051), "3c2b27", 1, 22)
    o.ball((0.017, 0.006, 0), (0.085, 0.061, 0.052), "422b29")
    return o


def run(f):
    p = stride.posture(f)
    X = p.hip[0]

    def loc(pt, z=0):
        return np.array([(pt[0] - X) * 0.005, -pt[1] * 0.005, z])

    sz = 0.151
    chest = loc(p.chest)
    body = rz(-math.radians(p.lean)) @ ry(pi / 2 + 0.24 * p.twist)
    draw(torso(0), chest, body * sz)
    draw(hips, loc(p.hip), body)
    T = ry(1.33 + 0.17 * ease(f, 81, 120)) @ rx(math.radians(p.pitch) + 0.046)
    face(
        0,
        chest + body @ [0, 0.058, 0.02] + T @ [0, 0.135, 0.017],
        T * 0.156,
        smile=-0.48,
        say=0.62,
        brow=0.077,
    )
    for s in [-1, 1]:
        a = p.arms[s]
        l = p.legs[s]
        b = loc(a.elbow, 0.235 * s)
        c = loc(a.wrist, 0.217 * s)
        sh = chest + body @ [-s * 0.177, -0.061, 0]
        hip = loc(l.hip, 0.076 * s)
        knee = loc(l.knee, 0.082 * s)
        foot = loc(l.shoe.ankle, 0.088 * s)
        for part, u, v in [(0, sh, b), (1, b, c), (2, hip, knee), (3, knee, foot)]:
            obj, _, R = bone(0, part, u / sz, v / sz)
            draw(obj, u, R @ np.diag([1.13, 1, 1.13]) * sz)
        hand = rz(math.atan2(*(c - b)[[1, 0]])) @ ry(pi / 2)
        draw(fist(0, -s, a.open > 0.76), c, hand * sz * 1.25)
        draw(shoe(), foot, rz(-math.radians(l.shoe.angle)))


def chase(i):
    f = 76 + (i - 155) * 1.018
    a = ease(i, 155, 177)
    b = ease(i, 186, 225)
    start = 0.005 * stride.travel(f)
    advance = 0.005 * stride.drive(f)
    gap = 0.11 + advance - start
    eye = [1.134 - 2.37 * b, 0.756 + 0.3 * a, 2.81 + 1.13 * a + 0.783 * b]
    look = [0.061 + 0.53 * b, 0.935 + 0.156 * b, 0]
    if i >= 202:
        eye = [-1.42 - 0.97 * b, 0.56, 3.55 + 0.47 * b]
        look = [0.284 + 0.446 * b, 0.839, -0.29]
    world = streetset()
    begin(eye, look, 45, roll=0.022 * sin(i * 0.27))
    draw(world, (4.28 - start, 1.56, 1.43), np.diag([0.524, 0.47, 0.566]))
    draw(road, (-start, 0, 0))
    R = ry(-pi / 2)
    draw(car, (gap, 0.014, -1.47), R)
    for z in [1.577, -1.518]:
        draw(wheel, (gap - z, 0.354, -1.47), R @ rx(-advance / 0.351))
    run(f)
    frame = finish(6)
    # Sidelit rain in front of the runner, consistent with the car window.
    rng = random.Random(137)
    streaks = frame.copy()
    for _ in range(165):
        x = rng.random() * 1350
        y = rng.random() * 2040
        px = int((x - start * 159 - i * 3) % 1350 - 65)
        py = int((y + i * rng.uniform(29, 55)) % 2040 - 50)
        cv2.line(streaks, (px, py), (px - 6, py + 27), (229, 201, 156), 1, cv2.LINE_AA)
    cv2.addWeighted(streaks, 0.259, frame, 0.741, 0, dst=frame)
    return caption(frame, "ЛЕЖАТ У ТЕБЯ|ЗА СПИНОЙ." if i < 178 else "ТАК ПОЧЕМУ ТЫ|ЖМЁШЬ НА ГАЗ?")


hips = Model()
hips.ball((0, -0.013, 0), (0.171, 0.094, 0.084), "1b2c47")
road = Model()
road.box((1, -0.114, 0), (95, 0.223, 12), "303344")
for j in range(-9, 18):
    road.box((j * 2, -0.001, 0.435), (1.939, 0.009, 0.038), "aa9579")
    road.box((j * 2, 0.031, 0.87), (1.989, 0.083, 0.46), "80777a", 0.023)
    road.box((j * 2, 0.028, 2.07), (1.983, 0.079, 1.98), "6a6765", 0.008)
