"""Furniture from the pitch and the two investor positions. Curves match the actual bar."""

from lens import *

SH = """
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(v,n)<0.)n=-n;
 float rim=pow(1.-abs(dot(n,v)),2.65);
 float w=noise(vec2(uv.x*1798.,uv.y*1265.))-.5;
 vec3 ice=vec3(.11,.83,.97),gold=vec3(1.,.61,.25);
 float a=max(0.,dot(n,normalize(vec3(-.72,.87,.96))));
 vec3 c=C*(.225+a*.71)+ice*.35*rim+vec3(.04)*w;
 if(K==1){
   c=texture(ink,uv).rgb;
   c*=.93+.26*g((P.z-P.x*.33+1.6-time*.7)*3.);
   c+=.025*w;
   c*=1.-.56*g(length(P.xz)*1.76)*smoothstep(1.13,1.76,time);
 }
 if(K==3)c=C*(1.71+.28*sin(time*4.+P.y*6.));
 if(K==5){
    c=mix(vec3(.02,.091,.11),C*.69,style);
    c*=.58+.46*abs(n.y);
    c+=rim*mix(ice,gold,style)*1.12;
    if(style==1.)c+=a*.084*gold;
    else c+=ice*.34*step(.91,fract(P.y*28.));
 }
 if(K==7)c=vec3(.08,.048,.067)+w*.025+.015*cos(P.z*47.);
 pix=vec4(c,1.);
}"""
G = "#f0c181"
B = "#6fc4d6"
WHT = "#edfaff"


def plan():
    im = Image.new("RGB", (1800, 2300), "#0a2939")
    d = ImageDraw.Draw(im)
    for i in range(0, 2300, 40):
        c = "#1d4551" if i % 200 == 0 else "#123748"
        d.line((0, i, 1800, i), c, 2)
        d.line((i, 0, i, 2300), c, 2)
    d.rectangle((39, 49, 1760, 2250), outline=G, width=4)
    type_at(d, (900, 284), "VOODOO", 232, G, 780, "Unbounded", 5)
    type_at(d, (900, 490), "M O S C O W", 68, WHT, 600, track=12)
    d.line((102, 615, 1698, 615), G, 4)
    for r in [188, 211, 247, 480, 492, 653]:
        d.ellipse(
            (900 - r, 1225 - r, 900 + r, 1225 + r),
            outline=G if r in [188, 247] else B,
            width=5,
        )
    for j in range(55):
        a = j * 2 * pi / 55
        x = 900 + 459 * cos(a)
        y = 1225 + 459 * sin(a)
        d.ellipse((x - 17, y - 17, x + 17, y + 17), outline=B, width=3)
        if j % 5 == 0:
            d.line(
                (
                    900 + 252 * cos(a),
                    1225 + 252 * sin(a),
                    900 + 433 * cos(a),
                    1225 + 433 * sin(a),
                ),
                B,
                2,
            )
    type_at(d, (900, 1225), "БАР", 73, G, 670, track=10)
    for j in range(9):
        for x in [125, 1532]:
            y = 691 + j * 134
            d.rectangle((x, y, x + 147, y + 87), outline=B, width=4)
    d.line((102, 1945, 1698, 1945), G, 4)
    type_at(d, (900, 2070), "ГЛАВНЫЙ ЗАЛ   /   ПЛАН 01", 51, WHT, 620, track=8)
    return im


def chair(wire):
    m = Mesh()
    brass = "e4b46a"
    gold = "f4b65c"
    blue = "24c6e8"
    # Wrapped leather shell with a curved lowering arm.
    t = np.linspace(-2.01, 2.01, 72)
    for x in [-0.29, 0.29]:
        for z in [-0.265, 0.27]:
            m.pipe(
                [(x * 1.25, 0, z * 1.23), (x, 0.286, z), (x * 0.55, 0.36, z * 0.52)],
                0.018 if not wire else 0.009,
                brass,
                3 if wire else 0,
            )
    for y in [0.321, 0.465]:
        m.turn(
            (0, y, 0),
            [
                (0, -0.078),
                (0.363, -0.075),
                (0.483, -0.047),
                (0.491, 0.018),
                (0.458, 0.069),
                (0.355, 0.079),
                (0, 0.083),
            ],
            "86452d" if y < 0.4 else "a6552c",
            5,
            52,
            0.93,
        )
        arc(m, y, 0.491, 0, 2 * pi, 0.0058, gold, 3, 72)
    h = 0.718 + 0.426 * (1 + np.cos(t * 1.55)) * 0.5

    def contour(r, y):
        return np.stack([r * np.sin(t), y + t * 0, -r * np.cos(t)], -1)

    shape = np.stack(
        [
            contour(r, y)
            for r, y in [
                (0.438, 0.297),
                (0.498, 0.322),
                (0.568, 0.453),
                (0.572, h - 0.07),
                (0.545, h - 0.021),
                (0.506, h),
                (0.474, h - 0.022),
                (0.458, h - 0.072),
                (0.411, 0.386),
            ]
        ]
    )
    m.grid(shape, "a6502a", 5)
    for j in [1, 5, 7]:
        m.pipe(shape[j], 0.007, gold if j != 7 else blue, 3 if wire or j == 5 else 0)
    for i in [0, -1]:
        m.grid(
            np.stack(
                [
                    shape[:, i, :],
                    np.broadcast_to([shape[4, i, 0], 0.49, shape[4, i, 2]], (9, 3)),
                ]
            ),
            "854529",
            5,
        )
        m.pipe(shape[:, i, :], 0.007, gold, 3)
    if wire:
        for j in range(0, 72, 5):
            m.pipe(shape[:, j, :], 0.0035, blue, 3)
    return m


def canopy():
    m = Mesh()
    for r, y, c in [
        (0.85, 0.16, "eabc75"),
        (0.84, 0.21, "31c0c6"),
        (0.81, 0.075, "da395c"),
        (0.65, 1.36, "edc37c"),
        (0.68, 1.45, "5cdaff"),
        (0.72, 1.54, "ffa05f"),
    ]:
        arc(m, y, r, 0, 2 * pi, 0.009, c, 3, 86)
    for i in range(24):
        a = i * 2 * pi / 24
        x, z = cos(a), sin(a)
        m.pipe(
            [(x * 0.81, 0.05, z * 0.81), (x * 0.844, 0.21, z * 0.844)],
            0.006,
            "b07c46",
            3,
        )
        if i % 4 == 0:
            m.pipe(
                [
                    (x * 0.65, 1.36, z * 0.65),
                    (x * 0.72, 1.54, z * 0.72),
                    (x * 0.72, 1.99, z * 0.72),
                ],
                0.003,
                "e2ad62",
                3,
            )
    return m


def setup(test):
    g = Stage(SH, 360 if test else 720)
    m = Mesh()
    m.box((0, -0.06, 0), (17, 0.085, 14), "291d21", 7)
    g.store("desk", m)
    m = Mesh()
    m.plane((0, 0.0, 0), (3.55, 0, 0), (0, 0, 4.52), "ffffff", 1)
    g.store("sheet", m)
    g.tex(0, plan())
    for i in range(2):
        g.store("chair" + str(i), chair(i))
    g.store("halo", canopy())
    return g


def frame(g, j, i):
    z = i / 135
    t = i / 30
    if j:
        path = track(
            (0, -0.45, 4.3, 1.68, 0, 0.0, -1.24, 54, 10),
            (0.25, 0.03, 4.27, 0.79, 0.05, 0.0, -0.86, 60, -1),
            (0.48, 0.83, 2.16, 2.11, 0.0, 0.39, 0.0, 57, -5),
            (0.69, 1.58, 1.46, 2.48, 0, 0.46, 0.0, 55, 0),
            (0.9, -0.51, 1.94, 3.47, 0, 0.72, 0.0, 54, 3),
            (1, -0.28, 3.75, 1.91, 0, 0.17, 0.1, 56, -3),
        )
    else:
        path = track(
            (0, 2.53, 2.61, 4, -0.14, 0.0, -0.11, 63, 5),
            (0.33, -0.43, 3.45, 2.68, 0.0, 0, -0.65, 60, -4),
            (0.5, -1.19, 1.36, 2.37, 0, 0.24, 0.0, 55, 0),
            (0.72, 0.79, 1.13, 2.28, 0, 0.48, 0.0, 56, 5),
            (0.91, 2.61, 1.79, 1.82, 0.0, 0.74, 0.0, 57, -4),
            (1, 1.82, 2.8, 1.8, 0, 0.16, 0.1, 56, -2),
        )
    g.look(t, path(z), 1 - j)
    g.draw("desk")
    g.draw(
        "sheet",
        pose(0, 0.01, 1.76 * (1.0 - S(i, -9, 21)), ry=0.16 * (1.0 - S(i, 0, 42))),
        0,
    )
    grow = S(i, 47, 70) * (1 - S(i, 99, 116))
    if grow > 0:
        g.draw(
            "chair" + str(j), pose(0, 0.026, 0, ry=0.46 - 0.66 * z) @ scale(1, grow, 1)
        )
    k = S(i, 92, 111) * (1 - S(i, 125, 138))
    if k > 0:
        g.draw(
            "halo",
            pose(0, 0.025, 0, ry=2 * z) @ scale(0.61 + 0.39 * k, k, 0.61 + 0.39 * k),
        )
    return g.finish(0.59)


if __name__ == "__main__":
    test = "test" in sys.argv
    g = setup(test)
    for j in range(2):
        if not test:
            w = Writer(f"italy{j}")
        for f in [0, 27, 48, 73, 91, 117, 131] if test else range(135):
            im = frame(g, j, f)
            if test:
                save(f"italy{j}", f, im)
            else:
                w.put(im)
        if not test:
            w.finish()
