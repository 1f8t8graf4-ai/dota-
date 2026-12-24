"""One model, two cameras, two passes of time. Variant D before and after the archive."""

from lens import *

os.environ.update(CACHE=str(cache), DAYLIGHT="1", WIDTH="720")
sys.path.insert(0, str(root.parents[1] / "estates"))
os.chdir(root.parents[1] / "estates")
import world as m, canvas, shot as sky

villa = m.villa


def build(i, x, y, phi, t):
    start = len(m.models)
    villa(i, x, y, phi, t)
    h = [0.58, 1.08, 0.88, 0.69, 1.21, 0.84, 1][i - 1]
    mult = [1.11, 0.87, 1.08, 0.98, 0.83, 1.06, 1][i - 1]
    for model in m.models[start:]:
        info, p, faces, cols = model
        if i in (1, 3, 6) and info[-1] == "roof":
            m.obj = model
            faces.clear()
            cols.clear()
            m.box("374d63", 0, 0, 0.0, 4.22, 2.77, 0.157)
            m.box("bdc5cc", 0, 0, 0.157, 4.12, 2.64, 0.077)
            m.box("293844", 0.6, 0, 0.24, 1.65, 1.24, 0.15)
        model[1] = [(a * mult, b, c * h) for a, b, c in p]
        model[0] = tuple(list(info[:2]) + [info[2] * h] + list(info[3:]))
    m.group(x, y, 0.0, phi, t + 0.15, 0.5)
    if i in [1, 2, 4, 7]:
        x0 = 1.44 if i % 2 else -1.42
        m.box("ab926b", x0, -1.13, 0.08, 1.23, 1.92, 0.88)
        m.box("304856", x0, -2.116, 0.19, 1.077, 0.026, 0.55)
        m.box("ffcf71", x0, -2.134, 0.59, 1.06, 0.02, 0.08)
        m.box("38465b", x0, -1.13, 0.96, 1.42, 2.11, 0.12)
        if i in (2, 7):
            m.roof("6a3530", x0, -1.11, 1.08, 1.52, 2.11, 0.47)
    if i in (3, 5, 6):
        m.box("d1c4a8", -0.26, -1.99, 0.1, 3.8, 1.54, 0.12)
        for k in range(13):
            m.box("76422c", -0.26 + (k - 6) * 0.29, -1.87, 0.94, 0.062, 1.62, 0.052)
        for dx in [-1.94, 1.42]:
            m.box("844526", dx, -2.55, 0.18, 0.085, 0.084, 0.78)


m.villa = build


def archive(u):
    im = Image.new("RGBA", (1200, 1640))
    d = ImageDraw.Draw(im)
    red = "#d53234"
    d.rounded_rectangle(
        (56, 61, 1144, 1579), 18, fill=(60, 4, 16, 56), outline=red, width=8
    )
    for i in range(-19, 22):
        x = 600 + i * 89
        a = max(72, 72 - x + 820)
        b = min(1568, 1130 - x + 820)
        if a < b:
            d.line((x + a - 820, a, x + b - 820, b), (179, 30, 39, 86), 5)
    for j in [130, 220, 313]:
        d.ellipse(
            (605 - j, 776 - j, 605 + j, 776 + j), outline=(186, 12, 23, 182), width=4
        )
    for z in range(13):
        d.line((58, 122 + 115 * z, 102, 122 + 115 * z), red, 4)
        d.line((1102, 122 + 115 * z, 1142, 122 + 115 * z), red, 4)
    type_at(d, (600, 188), "АРХИВ   /   ГРАНИЦА УЧАСТКА", 34, "#651d27", 690, track=5)
    if u:
        d.rectangle((120, 682, 1080, 872), fill="#881923")
        type_at(d, (600, 751), "ХИМПОЛИГОН", 81, "#fff5ed", 830, "Unbounded")
        type_at(d, (600, 831), "СТРОИТЕЛЬСТВО ЗАПРЕЩЕНО", 40, "#ffded1", 710, track=3)
    return np.asarray(im)


def getcam(u, k):
    eye, R, l = m.camera(k)
    if u == 0:
        rot = np.radians(26 - 9 * (k - 2))
        b = A([[cos(rot), sin(rot), 0], [-sin(rot), cos(rot), 0], [0, 0, 1]])
        R = R @ b
        eye = b.T @ eye
        l = l * 0.91
    return eye, R, l * 0.96


def shoot(j, u):
    # 0..47 first appearance, 48..204 return
    i = j - 48
    if i < 0:
        t = 2.06 + 2.34 * S(j, -8, 46)
        k = 2.01 + 2.31 * S(j, -4, 52)
        p = 0
    else:
        t = 4.37 - 2.32 * S(i, 65, 112)
        k = 4.32 + 0.51 * S(i, 0, 49) - 1.87 * S(i, 49, 116) + 0.46 * S(i, 116, 169)
        p = S(i, 54, 102)
    cam = getcam(u, k)
    sh = sky.shade(cam, t, True)
    im = sky.backdrop(sky.ground(cam, t), cam, t, "day", sh, t)
    layer = sky.art(cam, t, "day")
    a = layer[:, :, 3:] / np.float32(255)
    im = sky.clip(im * (1 - a) + layer[:, :, :3])
    im = sky.final(im, cam, t, "day", layer)
    if i >= 40:
        g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
        im = cv2.addWeighted(
            im,
            1 - 0.94 * p,
            cv2.merge([g * 0.77, g * 0.83, g * 0.92]).astype("uint8"),
            p,
            0,
        )
        pts = np.float32(
            [[-10.6, 14.1, 0], [10.6, 14.1, 0], [10.6, -14.5, 0], [-10.6, -14.5, 0]]
        )
        if u:
            pts[:, 2] += 6.9 * (1 - S(i, 45, 105))
            pts[:, 1] += 19 * (1 - S(i, 46, 89))
        dst = m.project(cam, pts)[0].astype("f")
        tr = cv2.getPerspectiveTransform(
            A([[0, 0], [1200, 0], [1200, 1640], [0, 1640]]), dst
        )
        ov = cv2.warpPerspective(ar[u], tr, (W, H))
        a = ov[:, :, 3:] * (S(i, 44, 74) / np.float32(255))
        if u == 0:
            edge = int(1280 * S(i, 47, 105))
            a[edge:] = 0
            if edge < 1266:
                cv2.line(im, (0, edge), (720, edge), (255, 43, 20), 4)
        im = sky.clip(im * (1 - a) + ov[:, :, :3] * a)
    return im[:, :, ::-1].copy()


ar = [archive(j) for j in range(2)]
if __name__ == "__main__":
    test = "test" in sys.argv
    for u in range(2):
        key = f"plots{u}"
        if not test:
            output = Writer(key)
        for j in [1, 30, 47, 112, 139, 161, 203] if test else range(205):
            im = shoot(j, u)
            if test:
                save(key, j, im)
            else:
                output.put(im)
            if j % 48 == 0:
                print(key, j, flush=True)
        if not test:
            output.finish()
