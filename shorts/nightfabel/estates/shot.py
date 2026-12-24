from canvas import *
from paper import uv, lake
import sys

cv2.setNumThreads(1)
src = cv2.imread(root + "/plan.png")[:, :, ::-1].copy()
Y, X = np.indices((H, W), dtype="f")
u = X / W - 0.5
v = Y / H - 0.5
vig = (1 - 0.42 * (u * u + v * v)).astype("f")
rng = np.random.default_rng(108)
noise = rng.normal(0, 1, (H, W)).astype("f")


def clip(a):
    return np.clip(a, 0, 255).astype("uint8")


def bgr(a):
    return a[:, :, ::-1]


def blend(x, y, m):
    if isinstance(m, np.ndarray) and m.ndim == 2:
        m = m[:, :, None]
    return x + (y - x) * m


def F(*p):
    return np.array(p, dtype="f")


def hom(cam):
    a = V([(-8, 8, 0), (8, 8, 0), (8, -8, 0), (-8, -8, 0)])
    # analytic homography remains valid while camera is inside the plan
    eye, R, l = cam
    proj = (
        V([[W * l, 0, W * 0.5], [0, -W * l, H * 0.5], [0, 0, 1]])
        @ R
        @ np.column_stack([np.eye(3)[:, :2], -eye])
    )
    return proj @ V([[0.01, 0, -35], [0, -0.01, 18], [0, 0, 1]])


def ground(cam, t):
    mat = hom(cam)
    m = cv2.warpPerspective(
        src,
        mat,
        (W, H),
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=(20, 36, 34) if os.environ.get("DAYLIGHT") == "1" else (22, 51, 49),
    )
    eye, R, l = cam
    rayx = u / l
    rayy = -v * (H / W) / l
    d = R[0, 2] * rayx + R[1, 2] * rayy + R[2, 2]
    dz = -eye[2] / np.minimum(-0.0001, d)
    x = eye[0] + dz * (R[0, 0] * rayx + R[1, 0] * rayy + R[2, 0])
    y = eye[1] + dz * (R[0, 1] * rayx + R[1, 1] * rayy + R[2, 1])
    return m, x, y, dz


def shade(cam, t, sunset=False):
    lx, ly = (-0.40, -1.13) if sunset else (0.68, 0.74)
    S = np.zeros((H // 2, W // 2), "uint8")
    D = S.copy()
    for info, vtx, faces, color in mdls:
        if info[-1] == "roof":
            continue
        x, y, z, a, s, p = trans(info, t)
        if p <= 0.001:
            continue
        if info[-1] == "tree" and len(vtx) > 36:
            w = 0.23 * s
            h = vtx[-1][2] * p
            pts = V([[-w, -w], [w, -w], [h * lx, h * ly], [-w, w]])
        else:
            local = np.array(vtx)
            local = local[:: max(1, len(local) // 150)]
            pts = (
                local[:, :2] @ V([[cos(a), sin(a)], [-sin(a), cos(a)]]) * s
                + local[:, 2:] * [lx, ly] * p
            )
        q = pts + [x, y]
        xy, d = project(cam, np.column_stack([q, np.zeros(len(q))]), W // 2)
        xy = np.int32(xy[d[:, 0] > 0.25])
        if len(xy) > 2:
            cv2.fillConvexPoly(
                S, cv2.convexHull(xy), round(210 * min(1, p * 6)), cv2.LINE_AA
            )
        xy, dist = project(cam, V([x, y, 0.0]), W // 2)
        if dist[0] > 0.6:
            rad = round(
                W / 2 * cam[2] / dist[0] * (0.38 if info[-1] == "tree" else 1.33) * s
            )
            cv2.ellipse(
                D,
                tuple(xy.astype(int)),
                (rad, max(1, int(rad * 0.46))),
                0,
                0,
                360,
                122,
                cv2.FILLED,
            )
    return cv2.resize(cv2.GaussianBlur(S, (5, 5), 0.91), (W, H)) / np.float32(
        255
    ), cv2.resize(cv2.GaussianBlur(D, (0, 0), 7), (W, H)) / np.float32(255)


mdls = build()


def sky(cam, t, style):
    eye, R, l = cam
    r = random.Random(582)
    top, bot, far, mid, near = {
        "day": ("4e7fa8", "efe6d5", "96aab2", "6a8391", "26433a"),
        "a": ("619699", "ffe1a1", "abb9a2", "678d81", "345c53"),
        "b": ("578cae", "fff2cb", "abc1bc", "648479", "294943"),
        "c": ("4a5b84", "ffc07c", "ba7b6d", "78566a", "303954"),
    }[style]
    frac = np.clip((Y / H + 0.1) / 0.49, 0, 1)[:, :, None]
    if style == "day":
        frac = (
            np.clip(Y / H / max(0.10, 0.51 + R[2, 2] * 0.59), 0, 1)[:, :, None] ** 1.25
        )
    im = clip(F(*rgb(top)) + (F(*rgb(bot)) - F(*rgb(top))) * frac)
    sx = W * (0.586 + (R[0, 1] + 0.31) * 1.12)
    sy = H * (0.4 + R[2, 2] * 0.59)
    if style == "day":
        sx, sy = project(cam, eye + V([0.49, 1, 0.155]))[0]
    for k in range(34):
        y = int(sy - r.uniform(0.012, 0.33) * H)
        x = r.uniform(-0.26, 1.22) * W
        w = r.random() * 0.32 * W
        pts = np.int32(
            [(x - w, y), (x - w * 0.25, y - 1), (x, y - 5), (x + w, y), (x, y + 1)]
        )
        cv2.fillConvexPoly(
            im,
            pts,
            tuple(int(j) for j in im[max(0, y), 0] * 0.78 + F(255, 230, 200) * 0.22),
            cv2.LINE_AA,
        )
    cv2.circle(
        im,
        (int(sx), int(sy)),
        round(0.056 * W),
        (255, 253, 237) if style == "day" else (255, 246, 201),
        -1,
        cv2.LINE_AA,
    )
    for j, c in enumerate([far, mid, near]):
        pts = [(-1, H)]
        for x in range(-1, W + 5, 3):
            off = x / W - (R[0, 1] + 0.31) * 0.84
            h = H * (
                0.49
                + R[2, 2] * 0.61
                + 0.022 * j
                + 0.024 * sin(off * 7 + j)
                + 0.01 * cos(off * 15 - j * 2)
                + r.uniform(-0.003, 0.003)
            )
            pts.append((x, h))
            if j >= 1 and r.random() < 0.54:
                z = r.uniform(3, 18)
                pts.extend([(x + 2, h - z), (x + 3, h)])
        pts.append((W, H))
        cv2.fillPoly(im, [np.int32(pts)], rgb(c), cv2.LINE_AA)
    if style == "day":
        dist = ((X - sx) ** 2 + (Y - sy) ** 2) / W**2
        halo = np.exp(-dist * 55) * 0.34 + np.exp(-dist * 139) * 0.52
        return blend(im.astype("f"), F(255, 250, 230), halo)
    return im.astype("f") + np.exp(-7 * ((X - sx) ** 2 + (Y - sy) ** 2) / W**2)[
        :, :, None
    ] * F(68, 44, 13)


def backdrop(g, cam, t, style, shadow, live=None):
    m, x, y, dist = g
    im = m.astype("f")
    into = smooth(t, 4.52, 5.64)
    if t < 5.64:
        d = (
            1
            + 0.026 * np.cos(x * 1.1)
            - 0.087 * np.clip((x + 15) * 0.058, 0, 1)
            + 0.09 * np.clip((y + 6) * 0.079, 0, 1)
        )
        d -= 0.185 * np.exp(-(((x + 11.36) / 0.53) ** 2))
        if style == "day":
            edge = np.maximum(
                np.abs(y) / 16, np.minimum(np.abs(x + 22.72), np.abs(x)) / 10.98
            )
            fold = np.exp(-(((x + 11.36) / 0.68) ** 2))
            d = 1 - 0.116 * np.minimum(1, edge**5) - 0.16 * fold
        im *= ((1 - into) * d + into)[:, :, None]
    if t < 2.1:
        return clip(im)
    water = (
        (
            np.abs(x)
            < 3.05
            + 0.22 * np.sin(y * 0.91)
            + 0.09 * np.sin(1.75 * y)
            - np.maximum(0, np.abs(y + 0.87) - 8) ** 1.85 * 0.35
        )
        & (y > -9.77)
        & (y < 7.98)
    )
    water |= (x * x / 7.9 + ((y - 7.98) / 1.12) ** 2 < 1) | (
        x * x / 7.9 + ((y + 9.75) / 1.7) ** 2 < 1
    )
    if into:
        grass = {
            "day": F(119, 149, 109),
            "a": F(135, 159, 102),
            "b": F(132, 157, 92),
            "c": F(128, 123, 71),
        }[style]
        ground = (
            grass + ((9 * np.sin(x * 5 + 0.05 * y) + 3 * np.sin(3 * y))[:, :, None])
        )
        mask = np.clip((y - 7.3) * 0.65, 0, 1)
        im = blend(
            im, ground, into * np.maximum(mask, np.clip((np.abs(x) - 3.4) * 1.25, 0, 1))
        )
        if style == "day":
            bank = np.abs(x) - (
                3.05 + 0.22 * np.sin(y * 0.91) + 0.09 * np.sin(y * 1.75)
            )
            rim = np.clip((0.18 - bank) * 16, 0, 1) * np.clip((7.97 - y) * 3, 0, 1)
            rocky = blend(ground, F(229, 227, 216), rim)
            im = blend(im, rocky, smooth(t, 4.52, 5.48))
        if t > 4.86:
            sk = sky(cam, t, style)
            im = blend(
                im, sk, np.clip((y - 13.53) * 0.39, 0, 1) * smooth(t, 4.86, 5.26)
            )
    # sun path and short, broken ripples
    amt = smooth(t, 2.24, 4.46)
    if amt:
        if live is not None:
            t = live
        q = x[water]
        r = y[water]
        wind = (
            np.sin(5.62 * q + 11 * r - t * 1.72)
            + np.sin(q * 3.1 - r * 16 + t) * 0.74
            + np.cos(q * 2.7 + r * 3.9 - 2 * t)
        )
        a = 0.48 + 0.48 * np.sin(r * 53 + wind + t * 5 + 3 * np.sin(r * 14))
        ripple = np.sin(q * 14 - r * 27 + t * 3) * np.sin(q * 7 + r * 19 + t * 1.6)
        crest = np.maximum(
            0,
            (
                np.sin(r * 46.5 + t * 3.1 + 1.65 * wind + 0.67 * np.sin(r * 21 + t))
                + 0.48 * ripple
                + 0.32 * np.cos(r * 121 + q * 3 + t * 4)
                - 0.87
            )
            * 1.2,
        )
        far = np.clip((r + 4) * 0.08, 0, 1)
        colors = {
            "day": (F(35, 70, 102), F(59, 110, 145)),
            "a": (F(30, 112, 118), F(117, 182, 156)),
            "b": (F(23, 110, 128), F(99, 178, 180)),
            "c": (F(26, 69, 94), F(148, 130, 131)),
        }[style]
        flicker = (
            2.11 * crest * np.exp(-((q + 0.85 - 0.45 * np.sin(r * 14 + t)) ** 2) * 1.65)
            + 0.15 * crest
        )
        light = (far * 0.69 + a * 0.054 + 0.04 * ripple)[:, None]
        surface = (
            colors[0]
            + (colors[1] - colors[0]) * light
            + F(153, 137, 90) * flicker[:, None]
        )
        surface += (
            F(15, 18, 16)
            * (
                np.sin(r * 9 + t + q * 3) * 0.4
                + np.sin(r * 23 + t * 1.3 + np.sin(q * 4)) * 0.35
            )[:, None]
        )
        surface += F(49, 62, 47) * np.maximum(0, np.abs(q) - 2.15)[:, None]
        if style == "day":
            depth = far * (1 - into) + np.clip((r - cam[0][1]) / 10, 0, 1) * into
            base = colors[0] + (colors[1] - colors[0]) * depth[:, None]
            surface = base + (a * 0.9 + ripple * 0.42 - 0.36)[:, None] * F(10, 14, 16)
            shore = np.clip((np.abs(q) - 2.38) * 1.6, 0, 1)
            surface += shore[:, None] * F(16, 26, 23)
            # Specular highlights follow the azimuth of the sun as the camera turns.
            axis = cam[0][0] + 0.49 * (r - cam[0][1])
            delta = (q - axis) * into + (q + 0.63) * (1 - into)
            path = np.exp(-(((delta + 0.16 * wind) / (0.59 + 0.14 * depth)) ** 2))
            sparkle = np.minimum(1, 1.52 * crest * path)
            surface += crest[:, None] * F(14, 22, 25)
            surface += (F(255, 250, 231) - surface) * sparkle[:, None]
        im[water] = blend(im[water], surface, amt)
    if shadow is not None:
        s, d = shadow
        im *= 1 - (s + d * 0.58)[:, :, None] * F(0.44, 0.364, 0.26)
    if live is not None and into > 0.04:
        e, rot, l = cam
        refl = art(
            (e * [1, 1, -1], rot * [1, 1, -1], l), 7, "day" if style == "day" else True
        )
        if style == "day":
            refl = cv2.GaussianBlur(refl, (5, 5), 0.88)
        rows, cols = np.where(water)
        if style != "day":
            sample = cv2.remap(
                refl,
                (X + np.sin(0.71 * Y + live * 5 + X * 0.025) * 3.2).astype("f"),
                (
                    Y
                    + np.sin(0.156 * Y + np.sin(X * 0.031 + Y * 0.1) + live * 3.2) * 6.8
                    + noise * 2.3
                ).astype("f"),
                cv2.INTER_LINEAR,
            )
        else:
            ripple_y = np.sin(Y * 0.19 + live * 3.1 + np.sin(0.04 * X + Y * 0.1))
            ripple_y += 0.42 * np.sin(0.57 * Y - 0.015 * X - live * 2)
            sample = cv2.remap(
                refl,
                X + np.sin(0.27 * Y + live * 4 + 0.012 * X) * 1.7,
                Y + 3.1 * ripple_y,
                cv2.INTER_LINEAR,
            )
        m = sample[rows, cols]
        a = m[:, 3:] / np.float32(255)
        if style == "day":
            # Reflection is already premultiplied. Preserve the glitter above it.
            gain = into * 0.52 * (1 - 0.82 * sparkle[:, None])
            reflected = m[:, :3] * F(0.62, 0.74, 0.84) + a * F(2, 7, 17)
            im[rows, cols] = im[rows, cols] * (1 - gain * a) + reflected * gain
            return clip(im)
        im[rows, cols] = (
            im[rows, cols] * (1 - a * 0.47 * into)
            + (m[:, :3] * F(0.72, 0.72, 0.84) + a * F(5, 9, 16)) * 0.47 * into
        )
    return clip(im)


def labels(img, cam, t, style):
    if not 2.45 < t < 5.45:
        return img
    C = Canvas(img)
    for k, ((x, y), start) in enumerate(zip(plots, times)):
        a = smooth(t, start + 0.43, start + 0.81) * (
            1 - smooth(t, 4.29 + 0.067 * (6 - k), 4.66 + 0.067 * (6 - k))
        )
        if not a:
            continue
        q, z = project(cam, [(x, y, 1.85), (x, y, 2.52 + a * 1.57)])
        if z.min() < 0.3:
            continue
        (x1, y1), (x2, y2) = q
        r = min(W * 0.059, W * cam[2] * 1.12 / z[1, 0]) * a
        if r < 2:
            continue
        C.path("663a28", [(x1, y1), (x2, y2)], W * 0.003)
        C.oval("fff0cd", x2, y2, r * 1.05, r * 1.05)
        C.oval("9a3426" if style != "c" else "862b25", x2, y2, r * 0.979, r * 0.979)
        C.oval("e8b378", x2, y2, r * 0.86, r * 0.86, max(1, W * 0.0012))
        fnt = skia.Font(typeface, 1.01 * r)
        string = "%02d" % (k + 1)
        C.c.drawString(
            string,
            x2 - fnt.measureText(string) / 2,
            y2 + 0.35 * r,
            fnt,
            C.paint("fff3ce"),
        )
    return C.output()


typeface = skia.Typeface.MakeFromFile("../../../tools/tt_demo_fonts/Montserrat-700.ttf")


def final(img, cam, t, style, obj):
    C = Canvas(img)
    if style == "c" and t > 4.85:
        for j in [-1, 1]:
            for k in range(3):
                pt, z = project(cam, [j * 2.7, 9.5 + 1.67 * k, 0.92])
                r = W * cam[2] / max(0.5, z[0])
                for size, c in [
                    (0.56, "0aff9d48"),
                    (0.34, "16ffae45"),
                    (0.21, "48ffb448"),
                    (0.093, "ffffd48a"),
                ]:
                    C.oval(c, *pt, r * size, r * size)
    if t > 4.94:
        for i in range(5):
            x = W * (0.12 + i * 0.069 + 0.15 * (t - 5.8) + 0.9 * (cam[1][0, 1] + 0.31))
            y = H * (
                0.27 - (i % 3) * 0.016 + cam[1][2, 2] * 0.58 + 0.032 * sin(t * 2 + i)
            )
            a = 5 * sin(6 * t + i)
            C.path(
                "3c3a41",
                [
                    (x - 10, y - a),
                    (x - 3, y - 3, x, y + 2),
                    (x + 4, y - 4, x + 10, y - a),
                ],
                1.9,
            )
    im = C.output().astype("f")
    if style == "day":
        return clip(im + noise[:, :, None] * 1.05)
    if style == "a":
        im = cv2.transform(
            im,
            F(
                [0.95, 0.082, -0.058, 3],
                [0.072, 0.967, -0.031, 3],
                [0.036, 0.081, 0.798, 7],
            ),
        )
    if style == "c":
        # graphic contour, hand-hatched shadows and amber window light
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        e = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0.95), 70, 150)
        edge = cv2.GaussianBlur(e, (3, 3), 0.54) / np.float32(255)
        hatch = ((X + Y * 1.4) % 7 < 1.6) & (gray < 129)
        if t > 2.2:
            mask = obj[:, :, 3] / np.float32(255)
            im *= 1 - 0.115 * hatch[:, :, None] * mask[:, :, None]
            im = blend(im, F(20, 25, 42), edge * (0.17 + 0.46 * mask))
        g = smooth(t, 1.96, 5.85)
        im = im * F(1.01, 0.964, 0.92) + F(1, 1, 6)
        ratio = 1 - gray.astype("f") / 255
        im += ratio[:, :, None] ** 2 * F(1, 2, 22) * g
        im += F(14, 3, -7) * g * (0.5 - v[:, :, None])
        light = np.maximum(0, im - 182)
        bright = cv2.resize(
            cv2.GaussianBlur(cv2.resize(light, (W // 6, H // 6)), (0, 0), 3.7), (W, H)
        )
        im += bright * 0.36
    focus = smooth(t, 4.99, 5.86)
    amt = (1 - smooth(t, 1.04, 1.6)) * 0.8 + smooth(t, 1.04, 1.6) * 0.36
    if t > 1.17 and t < 1.94:
        # directional blur on the fast paper sweep
        L = int(23 * sin(pi * (t - 1.17) / 0.77) ** 3)
        if L > 1:
            im = cv2.blur(im, (L, 2))
    b = cv2.resize(
        cv2.GaussianBlur(cv2.resize(im, (W // 3, H // 3)), (0, 0), 1.45), (W, H)
    )
    im = blend(im, b, np.clip((np.abs(v) - 0.148) * 2.88, 0, 1) ** 2 * amt)
    im = im * (0.25 + 0.75 * vig[:, :, None]) + (
        noise[:, :, None] * (2.7 if style == "c" else 1.48)
    )
    return clip(im)


def frame(i, styles):
    t = i / fps
    cam = camera(t)
    g = ground(cam, t)
    sh = shade(cam, t) if i >= 66 else None
    for style in styles:
        im = backdrop(g, cam, t, style, sh)
        layer = None
        if i >= 66:
            if style == "a":
                layer = art(cam, t)
            else:
                layer = cv2.imread(root + "/plates/%03d.png" % i, -1)[
                    :, :, [2, 1, 0, 3]
                ]
            a = layer[:, :, 3:4] / np.float32(255)
            im = clip(im * (1 - a) + layer[:, :, :3] * (1 if style == "a" else a))
        im = signing(im, cam, t, style)
        im = labels(im, cam, t, style)
        im = final(im, cam, t, style, layer)
        cv2.imwrite(root + "/%s/%03d.jpg" % (style, i), bgr(im), [1, 97])


if __name__ == "__main__":
    for i in map(int, sys.argv[2:]):
        print(i, flush=True)
        frame(i, sys.argv[1])
