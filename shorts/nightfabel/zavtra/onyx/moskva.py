"""An original stylised view from the river at blue hour. The reflection is a second pass of the actual embankment."""

from sets import *
import lens

citysh = """
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(v,n)<0.)n=-n;
 float d=distance(P,eye);
 vec3 sun=vec3(1.,.51,.19),m=vec3(.12,.21,.38);
 vec3 c=C*(.36+.2*n.y+.27*max(0.,dot(n,normalize(vec3(-.74,.61,.41)))));
 float dust=noise(P.xy*90.)-.5;
 if(K==1){
    vec2 g=fract(uv*vec2(11.,19.));
    float glow=step(.73,noise(floor(uv*vec2(11.,19.))+C.xy*961.));
    c+=vec3(.771,.41,.19)*glow*step(g.x,.57)*step(g.y,.57)*step(abs(n.y),.1);
 }
 if(K==2){
    vec2 b=uv*vec2(16.,32.);
    b.x+=.5*mod(floor(b.y),2.);
    c*=.81+.21*noise(floor(b));
    c+=vec3(.58,.2,.04)*g((fract(P.x/1.82)-.5)*5.)*g((fract(P.y/3.5)-.11)*2.8);
 }
 if(K==3)c=C*(1.34+.16*sin(time+P.x))+.035;
 if(K==4){
   float a=atan(n.z,n.x);
   float b=abs(dot(n,v));
   c=C*(.33+.46*sin(n.y*6.+.55*sin(a*7.))+.4*(1.-n.z)+.75*pow(max(0.,cos(a*3.+P.y*.48)),6.));
   c+=vec3(1.,.66,.35)*(.44*(1.-b)+.71*pow(max(0.,n.y),5.));
 }
 if(K==5){
    c=C*.71+sun*.4*g((P.y-4.)/3.6)*g((fract(P.x*.3)-.5)*2.);
 }
 if(K==6)c=texture(ink,uv).rgb*1.6;
 if(K==7){
    float h=max(-.02,-v.y);
    vec3 sky=mix(vec3(.942,.425,.232),vec3(.256,.288,.486),smoothstep(-.034,.187,h));
    sky=mix(sky,vec3(.019,.059,.168),smoothstep(.056,.364,h));
    sky+=vec3(.264,.092,.03)*g((v.x-.21)*3.3)*g((h-.046)*14.);
    sky+=vec3(.175,.077,.059)*(.36+.14*sin(94.*h+sin(v.x*13.)*2.+time*.21))*g((h-.067)*12.);
    vec2 dp=vec2(v.x-.159,h-.101);
    sky+=vec3(1.,.86,.52)*(1.-smoothstep(.021,.0216,length(dp)))+vec3(.54,.31,.14)*g(length(dp)*18.);
    float k=noise(floor(uv*vec2(1291.,618.)));
    sky+=step(.999,k)*.19*smoothstep(.15,.43,h);
    pix=vec4(sky+dust*.013,1.);return;
 }
 if (K==2 || K==5 || K==4){
   c+=.17*sun*pow(max(0.,n.y),5.);
   c*=.77+.23*smoothstep(3.,7.,P.y);
 }
 if(K==9){
    c+=sun*.27*max(0.,n.y)*g((P.z+6.)*.56);
    c*=.65+.14*sin(P.x*5.+P.y*2.);
    c+=vec3(.118,.142,.066)*(.5+dust)*max(0.,n.y);
    c+=vec3(.48,.22,.07)*pow(max(0.,dot(n,normalize(vec3(-.94,.39,.2)))),4.)*(.46+.47*dust);
 }
 c+=.015*dust;
 if(P.z<-21.)c=mix(c,vec3(.65,.39,.35),.52*g((P.y-8.)*.093));
 if(P.z<1.&&P.z>-21.)c+=sun*.072*g((P.y-5.3)*.65);
 if(P.z>4.&&K==3)c*=.58;
 float air=1.-exp(-.009*max(0.,d-48.));
 c=mix(c,mix(vec3(.51,.28,.24),vec3(.16,.18,.28),smoothstep(66.,138.,d)),air*.84);
 pix=vec4(c,1.);
}"""
iv = "f4cb97"
gold = "ffc66a"
dark = "171928"
brick = "ae3420"
emerald = "246458"


def clockface():
    im = Image.new("RGB", (800, 800), "#8f3925")
    d = ImageDraw.Draw(im)
    for r, col, w in [
        (399, "#dd9e43", 8),
        (383, "#fcdfa7", 5),
        (366, "#ffb938", 7),
        (258, "#db9243", 4),
    ]:
        d.ellipse(
            (400 - r, 400 - r, 400 + r, 400 + r), fill="#100e1a", outline=col, width=w
        )
    for j in range(60):
        ang = 2 * pi * j / 60

        def p(r):
            return 400 + r * sin(ang), 400 - r * cos(ang)

        d.line([p(338), p(361)], "#ffeeac", 9 if j % 5 == 0 else 4)
        if j % 5 == 0:
            type_at(
                d,
                p(298),
                [
                    "XII",
                    "I",
                    "II",
                    "III",
                    "IV",
                    "V",
                    "VI",
                    "VII",
                    "VIII",
                    "IX",
                    "X",
                    "XI",
                ][j // 5],
                57,
                "#ffbe68",
                740,
            )
    for ang, r in [(1.089, 309), (-1.06, 180)]:
        d.line([p(-32), p(r)], "#ffda82", 16)
        d.ellipse(
            (*np.subtract(p(r * 0.68), 18), *np.add(p(r * 0.68), 18)), fill="#ffdb75"
        )
    d.ellipse((380, 380, 420, 420), "#ffffff")
    return im


def mainclock(m):
    m.loc = pose(3.43, 0, -6, ry=-0.225)

    def sq(y, w, h, c, k=0):
        m.box((0, y, 0), (w, h, w), c, k)

    def cornice(y, w):
        sq(y, w, 0.129, iv, 5)
        sq(y + 0.115, w - 0.077, 0.086, gold, 3)
        for side in (-1, 1):
            for x in np.linspace(-w * 0.479, w * 0.479, 17):
                m.box(
                    (x, y - 0.128, side * (w * 0.5 - 0.076)),
                    (0.085, 0.186, 0.115),
                    iv,
                    5,
                )

    sq(4.09, 4.2, 8.18, brick, 2)
    for y in (5.82, 8.22):
        cornice(y, 4.46)
    for x in (-1.88, -1.47, -1.08, -0.69, -0.27, 0.27, 0.69, 1.08, 1.47, 1.88):
        m.box((x, 7.02, 2.117), (0.174, 0.904, 0.045), dark)
        m.box((x, 7.22, 2.15), (0.099, 0.39, 0.02), gold, 3)
    sq(9.92, 3.54, 3.33, "a93321", 2)
    m.plane((0, 9.96, 1.781), (3.02, 0, 0), (0, -3.02, 0), "ffffff", 6)
    for a in range(4):
        m.loc = pose(3.43, 0, -6, ry=-0.225 + a * pi / 2)
        for x in (-1.69, 1.69):
            m.box((x, 9.91, 1.792), (0.164, 3.31, 0.172), iv, 5)
            m.turn(
                (x, 8.3, 1.82),
                [(0.23, 0), (0.125, 0.63), (0.025, 1.438)],
                emerald,
                0,
                6,
            )
            m.turn((x, 11.42, 1.69), [(0.23, 0), (0.19, 0.62), (0.022, 1.42)], iv, 5, 8)
        m.box((0, 12.76, 1.162), (2.28, 1.993, 0.073), dark)
        for x in (-0.99, -0.48, 0, 0.48, 0.99):
            m.box((x, 12.71, 1.28), (0.106, 1.91, 0.123), iv, 5)
        for x in (-0.736, -0.246, 0.246, 0.736):
            m.box((x, 12.61, 1.22), (0.324, 1.32, 0.081), "ff9540", 3)
    cornice(11.64, 3.81)
    cornice(13.71, 2.82)
    m.turn(
        (0, 13.8, 0),
        [(1.836, 0), (0.92, 1.64), (0.49, 3.49), (0.052, 5.08)],
        emerald,
        0,
        8,
    )
    for i in range(8):
        a = i * pi / 4
        m.pipe(
            [
                (cos(a) * r, y, sin(a) * r)
                for r, y in [
                    (1.85, 13.79),
                    (0.95, 15.46),
                    (0.511, 17.29),
                    (0.046, 18.86),
                ]
            ],
            0.027,
            iv,
            3,
            5,
        )
    m.loc = pose(3.43, 19.58, -6)
    m.pipe([(0, -0.96, 0), (0, 0.12, 0)], 0.046, gold, 3)
    for j in range(10):
        a = j * pi / 5
        r = 0.849 if j % 2 == 0 else 0.339
        b = a + pi / 5
        k = 1.188 - r
        p = [sin(a) * r, cos(a) * r, 0]
        q = [sin(b) * k, cos(b) * k, 0]
        m.grid(
            [[(0, 0, 0.1), p], [(0, 0, 0.132), q]],
            "ff1410",
            3,
            n=A([[[0, 0, 1]] * 2] * 2),
        )
        m.pipe([p, q], 0.021, "ff5730", 3, 5)
    m.loc = pose()


def skyline():
    m = Mesh()
    rng = np.random.default_rng(216)
    m.plane((0, 12, -114), (213, 0, 0), (0, -201, 0), "ffffff", 7)
    for j in range(3):
        for x in range(-56, 56, 4):
            h = rng.uniform(3, 10) + (j == 0) * rng.uniform(1, 6)
            m.box(
                (x, h * 0.5, -89 + j * 23),
                (rng.uniform(3, 6), h, 5),
                rng.choice(["303451", "4f455a", "213049"]),
                1,
            )
    m.box((0, 2.57, -7), (84, 5.14, 3), brick, 2)
    m.box((0, 5.16, -5.43), (84, 0.12, 0.17), iv, 5)
    for x in np.arange(-26, 26, 0.544):
        m.box((x, 5.44, -5.57), (0.374, 0.58, 0.452), brick, 2)
    mainclock(m)
    for x, z, h, r in [
        (-9, -16, 10.1, 1.01),
        (-6.42, -20, 11.1, 1.16),
        (-3.52, -15.3, 10.4, 1.016),
        (-1.6, -19.2, 9.98, 0.93),
        (-5.96, -12, 8.65, 1.082),
        (-0.28, -21, 14.4, 0.969),
    ]:
        m.turn(
            (x, 0, z),
            [
                (r * 1.04, 0),
                (r * 1.04, h - 0.62),
                (r * 1.13, h - 0.59),
                (r * 1.04, h),
                (r * 0.49, h + 0.33),
            ],
            "e4bd8c",
            5,
            24,
        )
        for y in (h - 0.86, h - 0.642, h - 0.1):
            arc(m, y, r * 1.106, 0, pi * 2, 0.056, iv, 3, 32, x, z)
        for a in np.arange(0, pi * 2, 0.52359):
            m.box(
                (x + r * 1.047 * cos(a), h - 1.61, z + r * 1.047 * sin(a)),
                (0.121, 1.08, 0.121),
                "572b24",
            )
        m.turn(
            (x, h, z),
            [
                (0.41 * r, 0),
                (r, 0.59 * r),
                (1.095 * r, 1.1 * r),
                (1.028 * r, 1.482 * r),
                (0.89 * r, 1.74 * r),
                (0.315 * r, 2.238 * r),
                (0.049, 2.82 * r),
            ],
            "e1a543",
            4,
        )
        y = h + 2.94 * r
        m.box((x, y, z), (0.046, 0.99, 0.049), gold, 3)
        m.box((x, y + 0.133, z), (0.53, 0.048, 0.054), gold, 3)
    for x in [-14, 12]:
        m.box((x, 4, -5.67), (3.33, 8, 2.8), brick, 2)
        m.turn((x, 8, -5.67), [(2.46, 0), (0.72, 2.03), (0.05, 3.76)], emerald, 0, 4)
        orb(m, (x, 11.9, -5.67), (0.19,) * 3, gold, 3)
    for i in range(205):
        x = rng.uniform(-25, 25)
        z = rng.uniform(-5, -2.61)
        if abs(x - 3) < 2.13:
            continue
        r = rng.uniform(0.33, 1.04) + 0.24 * sin(x * 1.52)
        orb(
            m,
            (x, 2.13 + r * 1.64, z),
            (r * 0.855, r, r * 0.816),
            rng.choice(["192c2c", "132837", "1e3d32"]),
            9,
            5,
        )
    m.box((0, 1.03, -0.21), (68, 2.06, 5.62), "595365", 5)
    m.box((0, 2.11, 2.49), (68, 0.24, 0.294), "ae9180", 5)
    for x in np.arange(-24, 24, 2.31):
        m.box((x, 2.971, 1.9), (0.055, 1.82, 0.064), dark)
        orb(m, (x, 3.93, 1.9), (0.108, 0.146, 0.11), "ffe59f", 3, 5)
        m.box((x, 1.78, 2.642), (0.169, 0.071, 0.079), "ffb260", 3)
    for x in np.arange(-22, 22, 0.213):
        m.box((x, 2.399, 2.38), (0.023, 0.43, 0.033), dark)
    m.box((0, 2.618, 2.38), (65, 0.041, 0.045), "967568")
    for x in np.arange(-22, 22, 1.33):
        m.box((x, 0.916, 2.62), (0.036, 1.851, 0.036), "362835")
    for y in [0.31, 0.73, 1.17, 1.59]:
        m.box((0, y, 2.62), (60, 0.026, 0.031), "403950")
    return m


def carline(s):
    m = Mesh()
    rng = np.random.default_rng(641 + s)
    for x in np.arange(-27, 27, 2.04):
        if rng.random() < 0.39:
            continue
        m.loc = pose(x, 2.11, s * 0.566, ry=pi if s < 0 else 0)
        m.box((0, 0.128, 0), (1.152, 0.18, 0.47), "121a30")
        m.box((-0.041, 0.268, 0), (0.622, 0.151, 0.407), "37455a")
        m.box((0.58, 0.133, 0.16), (0.063, 0.093, 0.149), "fff5d5", 3)
        m.box((-0.582, 0.116, 0.16), (0.1, 0.081, 0.146), "ff150c", 3)
        m.box((0.645, 0.014, 0.28), (0.62, 0.013, 0.162), "ffe4a3", 3)
    return m


def cruise():
    m = Mesh()
    m.box((0, 0.19, 0), (5.5, 0.394, 1.394), "193252")
    for y, w in [(0.42, 5.68), (0.916, 4.42), (1.33, 3.37)]:
        m.box((0, y, 0), (w, 0.073, 1.402), "cfad8c", 5)
        m.box((0, y + 0.183, 0), (w - 1.243, 0.348, 1.18), "17182c", 0)
    for i in range(2):
        for x in np.arange(-2.01 + 0.48 * i, 2.01 - 0.46 * i, 0.306):
            m.box(
                (x, 0.668 + i * 0.439, 0),
                (0.17, 0.254, 1.313),
                "cf8549" if i == 0 else "948a76",
                3,
            )
    m.pipe([(0, 1.33, 0), (0, 1.99, 0)], 0.036, iv)
    m.box((-0.167, 1.91, 0), (0.46, 0.22, 0.043), "f81937", 3)
    return m


def river(test):
    g = Stage(citysh, 720)
    g.store("fort", skyline())
    g.store("ferry", cruise())
    for i in [-1, 1]:
        g.store(i, carline(i))
    g.tex(0, clockface())
    # Water plane in screen space, using the perspective-correct second camera.
    x, y = np.meshgrid(np.arange(W), np.arange(H))
    rng = np.random.default_rng(10)
    r = rng.normal(size=(H, W)).astype("f")
    chop = cv2.GaussianBlur(r, (0, 0), 6.7, 0.7) * 6.5

    def shot(i):
        u = i / 66
        t = i / 30
        v = A(
            [
                -8.1 + 15 * u,
                6.74 + 5.46 * u,
                48 - 7 * u,
                0.02,
                6.7 + 1.13 * u,
                -5,
                42 + 2 * u,
                0,
            ]
        )
        b = pose(-4.1 + 5.8 * u, 0.05 + 0.034 * sin(t * 4.0), 14.0, ry=-0.22)

        def paint(q):
            g.look(t, q)
            g.draw("fort", tex=0)
            for s in [-1, 1]:
                g.draw(s, pose(s * 5 * t, 0, 0))
            g.draw("ferry", b)
            return g.finish(0.95)

        im = paint(v)
        g.look(t, v)
        g.scene.clear(0, 0, 0, 0)
        g.draw("ferry", b)
        boatMask = (
            np.frombuffer(g.scene.read(components=4), np.uint8).reshape((H, W, 4))[
                ::-1, :, 3
            ]
            > 1
        )
        q = v.copy()
        q[1] *= -1
        q[4] *= -1
        ref = paint(q)[::-1]
        shore = int(g.project(A([0, 0, 2.57]))[1])
        shore = H - shore
        water = np.maximum(0, (y - shore) / (H - shore))
        y2 = (
            y
            + (4 + 42 * water) * np.roll(chop, i % 105, 1)
            + np.sin(y * 0.19 - t * 9.0 + x * 0.013) * 4.0
        )
        sub = cv2.remap(
            ref,
            np.float32(x + 3.4 * chop),
            np.float32(y2),
            cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REFLECT,
        )
        c = (
            (sub * [0.79, 0.57, 0.465] + A([27, 15, 8]) + (6 * chop[:, :, None]))
            .clip(0, 255)
            .astype("uint8")
        )
        pts = [g.project(A([x, 0, 2.55])) for x in (-25, 25)]
        boundary = H - np.interp(np.arange(W), [p[0] for p in pts], [p[1] for p in pts])
        # Do not overwrite the hull.
        mask = (y > boundary) & ~boatMask
        im[mask] = c[mask]
        from optics import bright

        for lampX in np.arange(-21, 22, 2.31):
            sx, sy = g.project(A([lampX, 3.93, 1.9]))
            if -22 < sx < W + 22:
                im = bright(im, sx, H - sy, 25, 24, (13, 59, 114), 0.83)
        rx, ry = g.project(A([3.43, 19.58, -6]))
        im = bright(im, rx, H - ry, 54, 49, (3, 11, 105), 0.79)
        im = bright(im, 230, 610, 560, 239, (14, 10, 9), 0.77)
        return im

    if test:
        for i in (0, 32, 66):
            save("river", i, shot(i))
    else:
        output("river", 67, shot)


if __name__ == "__main__":
    river("test" in sys.argv)
