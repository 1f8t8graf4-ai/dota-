"""Silhouette stage. Mesh sections from the CC0 MakeHuman HM08 basemesh."""

from lens import *

BODY_SRC = "https://raw.githubusercontent.com/makehumancommunity/makehuman/master/makehuman/data/3dobjs/base.obj"


def prep():
    import hashlib

    f = cache / "body.obj"
    if (
        hashlib.sha256(f.read_bytes()).hexdigest()
        != "8e761e6624b8f54536409135d1636da63b32486a90d4897f84e121d144f6fb4c"
    ):
        raise ValueError("check HM08 version")
    v = []
    tr = []
    for line in f.read_text().splitlines():
        if line.startswith("v "):
            v.append(list(map(float, line.split()[1:])))
        elif line.startswith("g "):
            g = line.split()[1]
        elif line.startswith("f ") and g == "body":
            ids = [int(p.split("/")[0]) - 1 for p in line.split()[1:]]
            for k in range(2, len(ids)):
                tr.append([ids[0], ids[k - 1], ids[k]])
    p = A(v)
    tri = np.array(tr)
    y = p[tri].mean(1)
    out = {}
    for name, keep in [
        ("head", y[:, 1] > 5.81),
        ("hand", (y[:, 0] > 3.2) & (y[:, 2] > 1.41) & (y[:, 1] < 2.8)),
    ]:
        a, b = np.unique(tri[keep].flatten(), return_inverse=True)
        out[name] = p[a]
        out[name + "tri"] = b.reshape((-1, 3)).astype(np.uint16)
    np.savez_compressed("hm08.npz", **out)


def skin(m, key, col, k=1, wide=False):
    raw = np.load(root / "hm08.npz")
    p = raw[key]
    ix = raw[key + "tri"]
    if key == "hand":
        y = unit(A([0.34, -0.67, 1.22]))
        z = unit(np.cross(A([0.5, -0.4, -0.54]), y))
        B = A([unit(np.cross(y, z)), y, z])
        p = (p - A([4.315, 2.38, 1.763])) @ B.T
        p[:, 2] *= 0.74
        p[:, 0] *= 1.04
    else:
        p = (p - A([0, 5.92, 0.34])) * A([1.13 if wide else 1.055, 1, 0.97])
        # A heavier jaw, inset neck at the front
        p[:, 0] *= 1 + 0.09 * np.exp(-(((p[:, 1] - 0.58) / 0.29) ** 2))
    if key == "head":
        p[:, 0] *= np.where(p[:, 1] < 0.215, 0.875, 1.0)
        p[:, 1] -= 0.43 * np.clip((0.27 - p[:, 1]) / 0.36, 0, 1)
    if key == "hand":
        p[:, 1] = np.maximum(-0.085, p[:, 1])
    norm = np.zeros_like(p)
    a = p[ix]
    n = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0])
    for j in range(3):
        np.add.at(norm, ix[:, j], n)
    q = ix.flatten()
    m.add(p[q], unit(norm)[q], np.zeros((len(q), 2)), col, k)


def head(wide):
    m = Mesh()
    skin(m, "head", "af7752", wide=wide)
    for sign in (-1, 1):
        orb(m, (0.329 * sign, 1.36, 0.913), (0.151, 0.115, 0.134), "211519", 1)
        if wide:
            a = np.linspace(0, 2 * pi, 48)
            pts = np.stack(
                [
                    0.413 * sign
                    + 0.358 * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** 0.81,
                    1.305 + 0.245 * np.sign(np.sin(a)) * np.abs(np.sin(a)) ** 0.8,
                    1.222 - 0.107 * sign * np.cos(a),
                ],
                -1,
            )
            m.pipe(pts, 0.026, "fada96", 3)
            m.pipe(
                [
                    (sign * 0.779, 1.356, 1.116),
                    (sign * 0.826, 1.37, 0.91),
                    (sign * 0.888, 1.431, 0.26),
                    (sign * 0.90, 1.28, 0.12),
                ],
                0.026,
                "ffe6c3",
                3,
            )
    if wide:
        m.pipe(
            [(-0.09, 1.36, 1.24), (0, 1.4, 1.255), (0.09, 1.36, 1.24)],
            0.029,
            "ffe6ac",
            3,
        )
    else:
        # Scalp following the temples and nape. Individual tapered wet locks share its roots.
        def scalp(a, t):
            b = (
                -0.06
                + 0.49 * np.cos(a)
                + 0.11 * np.sin(a * 2.0)
                + 0.042 * np.cos(a * 4)
            )
            w = b + (pi * 0.5 - b) * t
            curl = 0.05 * np.sin(a * 17 + t * 1.94) * np.cos(w)
            return np.stack(
                (
                    0.843 * np.cos(w) * np.sin(a) - 0.11 * t,
                    1.56 + 1.137 * np.sin(w) + curl,
                    0.22 + 1.017 * np.cos(w) * np.cos(a) + 0.055 * t,
                ),
                -1,
            )

        u, v = np.meshgrid(np.linspace(-pi, pi, 86), np.linspace(0, 1, 18))
        m.grid(scalp(u, v), "be8445", 4)
        rng = np.random.default_rng(216)
        for i in range(162):
            a = rng.uniform(-pi, pi)
            t = np.linspace(-rng.uniform(0.01, 0.08), rng.uniform(0.2, 0.7), 8)
            m.pipe(
                scalp(a - 1.6 * t + 0.14 * np.sin(4 * t), t),
                A([0.003, 0.009, 0.014, 0.025, 0.032, 0.024, 0.022, 0.005])[
                    :, None, None
                ],
                "b38b51",
                4,
                4,
            )
    return m


def coat(wide):
    m = Mesh()
    m.turn(
        (0, -0.55, -0.03),
        [(0.54, -0.74), (0.563, 0.43), (0.54, 0.91), (0.45, 1.19)],
        "966754",
        1,
        32,
        1.05,
    )
    m.turn(
        (0, 0, 0),
        [
            (1.54, -5.5),
            (1.6, -4.34),
            (1.96, -2.62),
            (2.28, -1.34),
            (2.26, -0.97),
            (2.16, -0.71),
            (1.89, -0.58),
            (1.02, -0.35),
            (0.68, -0.08),
            (0.57, 0.03),
        ],
        "14213a",
        0,
        50,
        0.476,
    )
    if wide:
        m.turn(
            (0, 0, 0),
            [
                (0.854, -0.45),
                (0.675, -0.22),
                (0.651, -0.06),
                (0.674, 0.02),
                (0.618, 0.184),
                (0.55, 0.21),
            ],
            "100e19",
            0,
            40,
            0.93,
        )
    else:
        for s in (-1, 1):
            m.grid(
                [
                    [(s * 0.52, 0.14, 0.35), (s * 0.006, -0.635, 0.642)],
                    [(s * 0.86, -0.61, 0.64), (s * 0.1, -1.58, 0.878)],
                ],
                "d1dee4",
                5,
            )
            m.grid(
                [
                    [(s * 0.631, 0.084, 0.344), (s * 0.717, 0.006, 0.04)],
                    [(s * 0.542, -0.75, 0.79), (s * 1.28, -0.48, 0.643)],
                    [(s * 0.084, -2.84, 1.069), (s * 1.147, -0.92, 0.851)],
                ],
                "263650",
                0,
            )
        m.turn(
            (0, 0.0, 0),
            [(0.882, -0.38), (0.793, -0.1), (0.591, 0.066)],
            "394459",
            0,
            36,
            0.94,
        )
        m.turn(
            (0, -0.669, 0.719),
            [(0.038, -0.32), (0.19, -0.173), (0.207, 0.109)],
            "233445",
            0,
            8,
        )
    return m


def props():
    m = Mesh()
    m.box((0, 0, 0), (0.103, 1.174, 0.581), "293340", 3, 0.048)
    m.box((0.008, 0, 0), (0.112, 1.131, 0.554), "101422", 0, 0.046)
    return m


def studio():
    m = Mesh()
    m.plane((0, 2, -9), (40, 0, 0), (0, -24, 0), "ffffff", 6)
    return m


def lights(i):
    rng = np.random.default_rng(520 + i)
    W, H = 2400, 1440
    Y, X = np.ogrid[:H, :W]
    base = np.zeros((H, W, 3), np.float32)
    if i == 1:
        palette = [(255, 123, 54), (205, 69, 55), (239, 170, 102), (58, 138, 209)]
        base += A([17, 11, 30])
        base += np.exp(-(((X - 1110) / 440) ** 2 + ((Y - 614) / 305) ** 2))[
            :, :, None
        ] * A([190, 62, 43])
    else:
        palette = [(236, 156, 92), (96, 157, 212), (115, 171, 234), (240, 238, 204)]
        base += A([5, 14, 34])
        base += np.exp(-(((X - 1175) / 466) ** 2 + ((Y - 581) / 380) ** 2))[
            :, :, None
        ] * A([95, 161, 205])
    for j in range(69):
        x = rng.integers(10, W - 55)
        y = rng.integers(123, 780)
        if i != 1:
            y += 394
            cv2.rectangle(base, (x, y), (x + 40, H), (12, 26, 52), -1)
        else:
            cv2.line(base, (x, 0), (x, 1450), (20, 18, 35), rng.integers(1, 8).item())
    for j in range(660):
        x = rng.integers(0, W)
        y = rng.integers(250 if i == 1 else 603, H)
        r = int(rng.uniform(3, 24))
        c = A(palette[rng.integers(0, 4)]) * rng.uniform(0.21, 1.0)
        cv2.circle(base, (x, y), r, tuple(map(float, c)), -1)
    if i == 2:
        for x in [653, 983, 1413, 1760]:
            cv2.rectangle(base, (x, 0), (x + 24, H), (12, 21, 34), -1)
        for y in range(10, 412, 40):
            cv2.line(base, (0, y), (W, y), (6, 20, 45), 12)
    for x, y, col in (
        [(1055, 536, [255, 152, 34]), (1457, 571, [19, 89, 253])]
        if i == 1
        else [(1323, 509, [160, 186, 212]), (928, 480, [221, 118, 40])]
    ):
        base += np.exp(-(((X - x) / 139) ** 2 + ((Y - y) / 156) ** 2))[:, :, None] * A(
            col
        )
        cv2.circle(base, (x, y), 30, (510, 427, 292), -1)
    return Image.fromarray(
        np.uint8(cv2.GaussianBlur(base, (0, 0), 6 if i == 2 else 11).clip(0, 255))
    )


SH = """
void main(){
 vec3 n=normalize(N);vec3 v=normalize(eye-P);
 float f=abs(dot(v,n));
 if(dot(v,n)<0.)n=-n;
 float rim=pow(1.-f,3.8);
 vec3 key=normalize(vec3(-.72,.44,-.64));
 float a=max(0.,dot(n,key)),b=max(0.,dot(n,normalize(vec3(1.,.51,-.47))));
 vec3 gold=vec3(1.,.52,.25),ice=vec3(.39,.73,1.23);
 vec3 l=style==1.?gold:ice;
 vec3 r=style==0.?gold:ice;
 vec3 c=C*.116;
 if(K==6){
   c=texture(ink,uv).rgb;
   c+=.095*l*g((uv.x-.43-.073*sin(time*1.52))/.07);
 }else{
   float side=smoothstep(.72,1.92,P.y);
   c+=l*(.3*a*a+.64*rim*a)+r*(.5*rim*b+.23*b*b);
   c*=.62+.38*side;
   if(K==1 || K==4){
      c=C*.123+(.64*rim+.27*a)*a*l+(.64*rim+.19*b)*b*r;
      c*=.74;
      if(K==4)c+=gold*(a*b*.13+rim*.19);
   }
   if(style==0. && K==1)c*=.72; if(K==3)c+=pow(abs(dot(normalize(v+key),n)),22.)*2.7*gold+rim*.53*r;
   if(K==5)c+=vec3(.09,.12,.17);
   if(style==2.)c+=ice*(.065+.08*rim)*g((P.x-.6)*2.1)*g((P.y-.7)*1.53);
   if(style==0.)c+=vec3(.104,.032,.011)*g((P.y-.02-.44*sin(time*2.3))/.38);
   c+=vec3(.011,.013,.028);
 }
 pix=vec4(c,1.);
}"""


def arm(a, b, c):
    m = Mesh()
    for x, y, r1, r2 in ((a, b, 0.425, 0.322), (b, c, 0.343, 0.231)):
        x, y = A(x), A(y)
        m.pipe(
            np.linspace(x, y, 7), np.linspace(r1, r2, 7)[:, None, None], "1b2b47", 0, 15
        )
    orb(m, b, (0.341, 0.34, 0.34), "13223c")
    m.pipe(np.linspace(A(c) * 0.87 + A(b) * 0.13, c, 3), 0.253, "aebdd7", 5, 16)
    return m


class People(Stage):
    def __init__(self, test):
        super().__init__(SH, 360 if test else 720)
        self.store("back", studio())
        for i in range(3):
            self.tex(i, lights(i))
        for k in [0, 1]:
            self.store("face" + str(k), head(k))
            self.store("coat" + str(k), coat(k))
        m = Mesh()
        skin(m, "hand", "996441")
        self.store("hand", m)
        self.store("phone", props())
        self.store(
            "call", arm((1.72, -1.02, 0), (1.78, -1.76, 1.99), (0.993, 0.524, 0.338))
        )
        self.store(
            "knock",
            arm((-1.77, -0.94, 0.04), (-1.73, -1.9, 1.21), (-0.94, -0.08, 1.982)),
        )

    def frame(self, k, i, j):
        t = i / 30
        u = i / [69, 96, 116][k]
        q = int(k == 1)
        if k == 0:
            tap = S(i, -1, 6) * (1 - S(i, 21, 48))
            angle = -0.25 - 0.16 * u + 0.12 * j
            M = pose(
                0.215 + 0.09 * sin(t * 2),
                -0.17 + 0.21 * tap,
                0.24 * tap,
                rx=0.056,
                ry=angle,
            )
            self.look(
                t,
                [
                    -0.04 + 1.13 * u + 0.34 * j,
                    0.45 + u * 0.44,
                    8.49 + 0.71 * j - 1.11 * u,
                    -0.26,
                    0.50,
                    0.0,
                    52 + 4 * j,
                    3 - j * 5,
                ],
                k,
            )
            self.draw("back", pose(x=-0.72 * u), k)
            self.draw("knock", M)
            self.draw(
                "hand",
                M
                @ pose(-0.94, -0.08, 1.982, rx=-0.98 * (1 - tap), ry=-0.14, rz=0.14)
                @ scale(0.87),
            )
        if k == 1:
            a = -1.291 + 0.51 * S(i, 23, 82) if j == 0 else 1.83 - 0.54 * S(i, 10, 89)
            M = pose(0.19 - 0.21 * j, -0.23, 0.04, ry=a)
            self.look(
                t,
                [
                    (-0.86 + 0.84 * u) * (1 - 2 * j),
                    0.34 + 0.42 * u,
                    8.48 - 2.36 * u + 0.16 * j,
                    0.0,
                    0.39,
                    0.0,
                    49 + 0.5 * j,
                    -3 + 3 * u,
                ],
                k,
            )
            self.draw("back", pose(x=(-2.2 + 2 * u) * (1 - 2 * j)), k)
        if k == 2:
            ang = -2.43 + 0.4 * u if j else -1.08 - 0.36 * u
            M = pose(0.27, -0.12, 0.0, ry=ang)
            self.look(
                t,
                [
                    0.12 - 0.46 * u,
                    0.73 - 0.09 * u,
                    7.06 + 1.56 * j - 0.87 * u,
                    0.12,
                    0.58,
                    0.0,
                    50 + 4 * j,
                    0,
                ],
                k,
            )
            self.draw("back", pose(x=-0.95 * u + 0.52 * j), k)
            self.draw("call", M)
            self.draw("phone", M @ pose(0.887, 1.154, 0.422, rx=-0.29, ry=-0.11))
            self.draw(
                "hand",
                M
                @ pose(1.078, 0.48, 0.54, rx=0.093, ry=1.72, rz=0.017)
                @ scale(0.70, 0.666, 0.91),
            )
        self.draw("coat" + str(q), M)
        self.draw(
            "face" + str(q),
            M
            @ pose(
                rx=0.074 + 0.125 * u + 0.047 * sin(t * 2.1), ry=0.028 * sin(t * 1.7)
            ),
        )
        return self.finish(0.68 if k == 1 else 0.58)


if __name__ == "__main__":
    if "mesh" in sys.argv:
        prep()
    test = "test" in sys.argv
    p = People(test)
    for k, n in enumerate([70, 97, 117]):
        for j in range(2):
            name = f"cast{k}{j}"
            if not test:
                w = Writer(name)
            for i in [0, 14, n - 5] if test else range(n):
                im = p.frame(k, i, j)
                if test:
                    save(name, i, im)
                else:
                    w.put(im)
            if not test:
                w.finish()
            print(name, flush=True)
