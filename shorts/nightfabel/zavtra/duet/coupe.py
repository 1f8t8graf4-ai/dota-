"""Soft travel bag, twin bucket seats and passing headlights. Centimetres."""

from lens import *

SH = """
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(v,n)<0.)n=-n;
 float rim=pow(1.-abs(dot(n,v)),2.65);
 float fleck=noise(uv*vec2(1780.,1080.))-.5;
 float lamp=22.-time*14.+style*4.;
 float brightness=g((P.x+.35*P.z+P.y*.32-lamp)/6.7);
 vec3 key=normalize(vec3(.05,.71,.29));
 vec3 r=reflect(-v,n);
 float a=max(0.,dot(n,key));
 float top=sat(dot(n,normalize(vec3(-.25,.84,-.64))));
 vec3 gold=vec3(1.,.61,.3),ice=vec3(.33,.64,1.);
 vec3 c=C*(.18+.63*top+.39*a)+ice*(.026+.16*rim+.17*top*top*top);
 c+=vec3(.016)*fleck;
 c+=gold*((.17+.28*brightness)*pow(max(0.,dot(key,r)),12.)+.27*brightness*a);
 if(K==1){
   float ao=1.-.85*g(length(P.xz*vec2(1.,1.61))/22.)*g(P.y/8.);
   c*=ao;
   c+=.52*gold*g((P.z+18.-P.x*.27)/6.)*g((P.y-25.+time*3.)/3.);
   c+=.24*ice*g((P.x-42.+time*7.)/8.);
 }
 if(K==2){
    vec3 cash=texture(ink,uv).rgb;
    c=cash*(.53+.48*brightness+.09*time)*(.68+.32*g((uv.y-.44)*3.));
 }
 if(K==3)c+=gold*(.18+.89*brightness)+ice*.24*rim;
 if(K==4)c=texture(ink,uv).rgb;
 if(K==0)c*=.63+.37*smoothstep(.03,9.,P.y);
 c+=vec3(.45,.024,.004)*g((P.x+P.z*.7-29.+time*16.)/11.)*(.06+2.*rim);
 pix=vec4(c,1.);
}"""


def bill():
    # Partial prop inside the bag. Decorative linework only.
    im = Image.new("RGB", (1400, 582), "#c4cfb3")
    d = ImageDraw.Draw(im)
    for j in range(12, 65, 6):
        d.rectangle((j, j, 1400 - j, 582 - j), outline="#435f52", width=j % 4 + 1)
    for x in range(75, 1330, 13):
        d.ellipse((x - 21, 75, x + 46, 514), outline="#859e89", width=2)
    for i in range(20):
        d.ellipse(
            (422 + i * 3, 40 + i * 3, 964 - i * 3, 560 - i * 3),
            outline="#415e50",
            width=2,
        )
    d.rectangle((971, 51, 1032, 535), fill="#638793")
    for x in [206, 1177]:
        type_at(d, (x, 313), "100", 157, "#234336", 850)
    # A stylised engraved hall on the reverse, partly obscured by the seam.
    d.ellipse((461, 79, 926, 505), fill="#b5bca3", outline="#405c47", width=7)
    for y in range(110, 467, 4):
        x = 222 * (max(0.0, 1 - ((y - 292) / 211) ** 2)) ** 0.5
        d.line((698 - x, y, 698 + x, y), "#80917a", 1)
    d.rectangle((452, 256, 943, 397), fill="#718373", outline="#324f43", width=6)
    for x in range(482, 942, 43):
        for y in [276, 336]:
            d.rectangle(
                (x, y, x + 19, y + 44), fill="#304638", outline="#b2b999", width=3
            )
    d.polygon([(433, 252), (700, 204), (955, 252)], "#335341")
    d.rectangle((646, 174, 745, 396), fill="#5a7463", outline="#344836", width=5)
    d.polygon([(635, 172), (691, 68), (755, 172)], "#344c45")
    d.ellipse((667, 192, 721, 247), fill="#849c84", outline="#31453c", width=6)
    for y in range(280, 400, 5):
        d.line((647, y, 745, y), "#3c5343", 1)
    type_at(d, (700, 445), "ONE HUNDRED", 34, "#1c3220", 800, track=4)
    for x in [206, 1177]:
        for j in range(6):
            d.rounded_rectangle(
                (x - 119 - j * 4, 206 - j * 5, x + 119 + j * 4, 426 + j * 5),
                27,
                outline="#557157",
                width=2,
            )
    return im


def signpow(a, p=0.64):
    return np.sign(a) * np.abs(a) ** p


def duffel():
    m = Mesh()
    k = "4a241b"
    trim = "805034"

    def skin(u, t):
        # Draw the fabric up to each zipper tape, leaving the slot actually open.
        y = 10.1 + 10.2 * signpow(np.cos(u), 0.82)
        z = 10.6 * signpow(np.sin(u), 0.69)
        bulge = (1 - 0.31 * t**8) * (
            1 + 0.036 * np.sin(2.4 * u + 16 * t) + 0.028 * np.cos(u * 6.0 - t * 9)
        )
        return np.stack(
            (
                22 * t,
                10.3 + (y - 10.1) * bulge - (1.0 - t * t) * 0.81 + 1.25 * t,
                z * bulge,
            ),
            -1,
        )

    t = np.linspace(-1, 1, 118)
    gap = 0.024 + 0.163 * np.exp(-(((t - 0.18) * 1.59) ** 4))
    u = np.linspace(0.0, 1.0, 100)[:, None]
    a = gap + (2 * pi - 2 * gap) * u
    m.grid(skin(a, t + u * 0), k, 0)
    for s in [-1, 1]:
        p = skin(s * gap, t)
        m.pipe(p, 0.258, trim)
        m.pipe(p + A([0, 0.16, 0.03 * s]), 0.093, "b8996a", 3, 6)
        for j in range(1, len(t), 2):
            m.box(p[j] + A([0, 0.225, 0.054 * s]), (0.13, 0.096, 0.32), "b48b55", 3)
        v = skin(a, a * 0 + s)
        edge = v[:, 0]
        m.pipe(edge, 0.224, trim)
        m.grid(
            np.stack([v[:, 0], np.broadcast_to([s * 22.3, 9.0, 0], v[:, 0].shape)]), k
        )
        for x in [-12, 11]:
            pg = skin(np.linspace(0.64, 2.1, 28) * s, np.full(28, x / 22))
            m.pipe(pg, 0.45, "2b1516")
            for d in [-0.42, 0.42]:
                m.pipe(pg + A([d, 0.26, 0.23 * s]), 0.044, "c6975b")
            ang = np.linspace(0, 2 * pi, 36)
            m.pipe(
                np.stack(
                    (
                        x + 1.05 * np.cos(ang),
                        17.02 + 0.98 * np.sin(ang),
                        s * (7.31 + 0.3 * np.sin(ang)),
                    ),
                    -1,
                ),
                0.177,
                "aa875a",
                3,
                6,
            )
    m.plane((3.0, 18.65, 0), (15.88, -1.23, 0.25), (0.4, 0, 6.1), "ffffff", 2)
    for i in range(6):
        m.plane(
            (3.0, 18.58 - i * 0.075, 0.11 * i),
            (15.88, -1.23, 0.25),
            (0.4, 0, 6.1),
            "d5d6b7",
        )
    m.pipe(
        [
            (-12, 17, -7.41),
            (-10, 19, -9.6),
            (-7, 20.2, -10.65),
            (-3, 20.9, -10.61),
            (3, 21.2, -10.38),
            (7, 20.67, -10.12),
            (11, 18, -7.31),
        ],
        0.68,
        "3a1a14",
    )
    return m


def strap():
    m = Mesh()
    t = np.linspace(0, pi, 50)
    p = np.stack(
        [
            -0.5 - 11.5 * np.cos(t),
            17.5 - 9.83 * np.sin(t),
            7.3 + 4.66 * np.power(np.sin(t), 0.51),
        ],
        -1,
    )
    m.grid(np.stack([p + [0, 0.61, 0], p - [0, 0.61, 0]]), "23100e")
    m.pipe(p, 0.655, "381c16", 0, 10)
    for i in [-1, 1]:
        m.pipe(p + [0, 0.36 * i, 0.54], 0.044, "bd8a55", 0, 5)
    return m


def cabin():
    m = Mesh()
    for x in (0, -58):
        m.box((x, -4.3, 3), (57, 8.35, 47), "1b2132", 1, 3)
        m.loc = pose(x, 18.3, -24.95, rx=-0.26)
        m.box((0, 3, -0.48), (54, 53, 9), "1c2330", 1, 4.35)
        m.box((0, 36, -1.5), (24, 17, 11), "242630", 1, 5.25)
        for s in [-1, 1]:
            m.box((s * 24.0, 4, 4), (8.35, 52, 10), "202430", 1, 3.8)
            m.pipe([(s * 20.0, -21, 5.84), (s * 20.0, 23, 5.84)], 0.095, "b89867", 1)
            for k in range(4):
                m.pipe(
                    [(s * (6.0 + 3 * k), -20, 4.0), (s * (6.0 + 3 * k), 24, 4.0)],
                    0.18,
                    "303242",
                    1,
                )
        m.loc = pose()
    m.plane((-22, 54, -58), (290, 0, 0), (0, -106, 0), "ffffff", 4)
    return m


if __name__ == "__main__":
    from cast import lights

    test = "test" in sys.argv
    g = Stage(SH, 360 if test else 720)
    g.store("lounge", cabin())
    g.tex(0, lights(0))
    g.store("leather", duffel())
    g.tex(1, bill())
    g.store("strap", strap())
    ca = track(
        (0, 24, 53, 44, 0, 11, 0, 61, 6),
        (0.6, 9, 47, 19, 3, 14, 0, 54, -5),
        (1, -5, 45, 17, 2, 16, 0, 52, -11),
    )
    cb = track(
        (0, -49, 36, 64, -13, 15, 0, 66, -9),
        (0.45, -22, 35, 48, -2, 11, 1, 63, -7),
        (0.87, -7, 44, 25, 2, 13, 0, 61, 2),
        (1, 0, 45, 24, 3, 14, 0, 59, 3),
    )
    for j in range(2):
        if not test:
            w = Writer("bag" + str(j))
        for f in [0, 27, 54, 78, 88] if test else range(89):
            g.look(f / 30, (cb if j else ca)(f / 88), j)
            g.draw("lounge", tex=0)
            M = pose(-0.4 * S(f, 66, 85), 0.37, 0, ry=0.085)
            g.draw("leather", M, 1)
            drop = S(f, 61, 80)
            g.draw("strap", M @ pose(-drop * 0.722, -drop * 0.62, 0.05, rz=0.06 * drop))
            im = g.finish(0.38)
            if test:
                save("bag" + str(j), f, im)
            else:
                w.put(im)
        if not test:
            w.finish()
