"""Centimetre-scale performance: local jaw, blink, rigid phone with wrapped hand, posed elbow."""

from sets import *
import cast, lens, wardrobe

lens.VERT = lens.VERT.replace(
    "out vec3 P,N,C;",
    """out vec3 P,N,C;out vec3 local;
uniform float mouth,blink;
""",
).replace(
    "vec3 p=pos; K=int(mat+.5);",
    """vec3 p=pos;local=pos; K=int(mat+.5);
if(K==11){
 float jaw=smoothstep(.35,1.,p.z)*(1.-smoothstep(.588,.715,p.y));
 p.y-=mouth*.092*jaw;p.z-=mouth*.024*jaw;
}
if(K==14)p.y+=mouth*(local.y-.67)*2.44-.03*mouth;
if(K==12||K==15||K==16){p.y=mix(p.y,1.321,blink*.826);}
""",
)
SH = """
in vec3 local;
uniform float mouth,blink;
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(K==6){vec3 city=texture(ink,uv).rgb;
  vec3 c=city*(.88+.09*cos(time*2.7+uv.x*62.));
  if(style==1.){
    float x=abs(fract(uv.x*15.)-.5);
    c*=.39+.42*smoothstep(.0,.13,x);
    c+=vec3(.54,.24,.055)*g((x-.10)*106.);
    c+=vec3(1.,.51,.18)*g((x-.11)*32.)*g((uv.y-.23)*11.);
  }
  pix=vec4(c,1);return;}
 if(dot(n,v)<0.)n=-n;
 float rim=pow(1.-abs(dot(n,v)),2.22);
 vec3 gold=vec3(1.,.55,.18),ice=vec3(.3,.72,1.);
 vec3 blue=vec3(.14,.37,.69),sun=normalize(vec3(-.84,.5,.5));
 if(style==2.)sun=normalize(vec3(-.63,.65,-.53));
 vec3 key=style==1.?vec3(1.,.71,.42):vec3(.86,.95,1.);
 vec3 bounce=style==1.?vec3(.24,.58,.68):vec3(.79,.27,.15);
 float a=dot(n,sun);
 float lit=.045+.26*max(a,0.)+.47*smoothstep(-.045,.14,a)+.115*smoothstep(.54,.72,a);
 vec3 L=key*lit+vec3(.145,.141,.182)+bounce*.24*max(0.,dot(n,normalize(vec3(.24,-.86,.55))));
 vec3 r=reflect(-v,n);
 float edge=pow(max(0.,dot(n,normalize(vec3(.86,.61,-.43)))),3.);
 vec3 edgeLight=(style==1.?ice:gold)*edge*(.23+1.24*rim);
 float shine=g((r.x+.37)*8.)*g((r.y-.21)*1.7);
 vec3 c=C*L;
 if(K==0||K==5){
    c+=key*.065*rim+.027*max(0.,n.y)+.015*noise(P.xy*300.);
    c+=edgeLight*.88;if(K==5)c*=.67;
    if(K==0)c*=.91+.09*sin(local.x*99.);
 }else if(K==1||K==11){
    float scatter=.082*g(a*6.);
    c=C*L+scatter*vec3(1.,.27,.1);
    if(K==11){
        vec2 d=local.xy;
        float x=abs(d.x),y=d.y; c*=1.-.72*g((y-.675)*53.)*g(x*4.45)*smoothstep(1.,1.16,local.z);
        float socket=g((x-.328)*4.8)*g((y-1.355)*6.);
        c*=1.-.55*socket;
        c*=1.-.4*g((y-.939)*23.)*g((x-.099)*17.);
        c+=vec3(.21,.039,.037)*g((x-.447)*5.)*g((y-1.105)*9.);
        float beard=(1.-smoothstep(.56,.92,y-.66*x))*smoothstep(.48,.84,local.z);
        beard=max(beard,.8*g((y-.797+.31*x)*27.)*g(x*3.6)*smoothstep(.9,1.,local.z));
        if(style==1.)c=mix(c,c*.185+vec3(.025,.013,.022),beard*(.67+.24*noise(local.xy*350.)));
        else c*=1.-.28*beard;
        c*=.61+.39*smoothstep(.15,.55,y);
        if(style!=1.)c*=1.-.41*smoothstep(1.59,2.1,y);
        c+=.12*key*pow(max(0.,dot(r,sun)),24.);
    }
    c+=edgeLight+rim*.048*ice;
    if(style==0.)c=mix(c*.27*ice,c*.61,smoothstep(.43,.64,a))+.43*edgeLight+ice*.091*max(0.,n.y);
    if(style==2.)c*=vec3(.93,.88,.85);
    if(style==1.&&K==11)c=c*.74+edgeLight*.29;
    if(K==11)c*=1.-.33*g((local.y-.697)*20.)*g(local.x*4.);

 }else if(K==4){
    c=C*(.17+.39*lit)+gold*(.14*lit+.27*shine)*(.85+.069*sin(local.x*133.));
    c=c*.63+edgeLight*.55; c*=.965+.022*sin(82.*local.y-42.*local.x+sin(25.*local.z));
 }else if(K==3){
    c=C*(.225+.46*a+.62*rim+1.2*shine+1.35*g((r.y-.72)*9.));
    c+=.41*ice*g((r.y+.34)*16.);
 }else if(K==12){c=vec3(.49,.46,.39)*(.24+lit*.51);}
 else if(K==15){c=vec3(.036,.024,.022);}
 else if(K==16){c=vec3(1.8,1.4,1.1);}
 else if(K==14){c=vec3(.086,.015,.013);}
 else if(K==20){c=texture(ink,uv).rgb*.8+.1*gold;}
 else if(K==21){c=vec3(.048,.061,.071)+.35*ice*shine+.14*key*rim;}
 else if(K==26){
    c=vec3(.186,.095,.075)*(.54+1.6*max(0.,-.5*local.y));
    c+=gold*.33*g((local.y+.23*local.x+.16)*10.);
    c+=vec3(.87,.66,.42)*g(((local.y-1.305)+.179*local.x+.077*sin(2.*time)-.033)*124.);
    c+=vec3(.69,.58,.35)*g((local.x+.48*sin(2.*time)-.02) *42.)*g((local.y-1.33)*12.);
 }
 else if(K==23)c=C*(.36+.19*sin(46.*P.x)+.33*g((P.z-4.)*2.));
 else if(K==24)c=C*1.75;
 if(style==2.&&K!=6)c+=ice*.21*g(length((P-vec3(.15,.56,.47))*.97))*max(0.,-n.y);
 if(style==0.)c+=gold*.135*g((P.x-2.67*time+.45)*4.)*max(0.,n.z);
 pix=vec4(c,1.);
}"""


def smooth(x):
    return np.clip((x - 0.3) / 0.6, 0.0, 1.0)


def model(wide):
    m = cast.head(wide)
    # Use head base only. Independent eye meshes replace the empty sockets.
    m.items[0][:, 11] = 11
    m.items[0][:, 8:11] = (
        A([0.87, 0.553, 0.374]) if not wide else A([0.82, 0.48, 0.316])
    )
    m.items = [a for a in m.items if a[0, 11] not in (1, 4)]
    if not wide:
        wardrobe.mane(m)
    else:
        for pts in m.items[1:]:
            pts[:, 1] = 1.301 + (pts[:, 1] - 1.301) * 0.771
            pts[:, 2] -= 0.049 * smooth(pts[:, 2])
    for pts in m.items:
        if pts[0, 11] != 11:
            continue
        x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
        y[y < 0.16] = 0.16 + (y[y < 0.16] - 0.16) * 0.59
        pts[:, 0] *= 1 + 0.078 * np.exp(-(((y - 0.52) / 0.36) ** 2))
        pts[:, 1] += 0.024 * (z > 0.6) * np.exp(-(((y - 0.5) / 0.37) ** 2))

    for s in (-1, 1):
        x = 0.332 * s
        orb(m, (x, 1.334, 0.954), (0.141, 0.084, 0.106), "bdb9ac", 12, 18)
        orb(m, (x - 0.004, 1.335, 1.047), (0.058, 0.058, 0.022), "352421", 15, 14)
        orb(m, (x - 0.018, 1.354, 1.07), (0.013, 0.012, 0.007), "efddb1", 16, 8)
        d = np.linspace(-1, 1, 25)
        xx = 0.34 + d * 0.208
        m.pipe(
            np.stack(
                (
                    xx * s,
                    1.460 + 0.059 * (1 - d * d) + (0.041 * d if wide else -0.061 * d),
                    1.165 - 0.452 * xx**2,
                ),
                -1,
            ),
            (0.009 + 0.035 * (1.0 - d**2) ** 0.57)[:, None, None],
            "231c19" if wide else "503022",
            2,
            9,
        )
        xx = 0.34 + 0.155 * d
        m.pipe(
            np.stack((s * xx, 1.331 + 0.057 * (1 - d * d), 1.107 - 0.437 * xx**2), -1),
            0.012,
            "3e211a",
            2,
            6,
        )
        if wide:
            m.loc = pose(s * 0.413, 1.307, 1.168, ry=s * 0.286)
            orb(m, (0, 0, 0), (0.366, 0.185, 0.021), "311814", 26, 18)
            m.loc = pose()
            # Narrow, gold-rimmed spectacles have real temples and hinges.
            orb(m, (s * 0.765, 1.32, 1.097), (0.044, 0.045, 0.054), "ebc285", 3, 8)
    a = np.linspace(0, 2 * pi, 32)
    b = np.linspace(-1, 1, 9)
    u, v = np.meshgrid(b, b)
    y = 0.677 - 0.022 * (1 - u * u) + (0.04 if wide else -0.02) * u * u
    m.grid(
        np.stack(
            (
                0.192 * u,
                0.67 + v * 0.027 * (1.0 - u * u) ** 0.5,
                1.231 - 0.053 * u * u - 0.006 * v * v,
            ),
            -1,
        ),
        "271514",
        14,
    )
    return m


def limb(g, k, m):
    if k in g.objects:
        for x in g.objects.pop(k):
            x.release()
    g.store(k, m)
    g.draw(k)


def finger(m, pts, r=0.076):
    u = np.arange(len(pts))
    p = PchipInterpolator(u, A(pts))(np.linspace(0, u[-1], 18))
    m.pipe(p, np.linspace(1.0, 0.78, len(p))[:, None, None] * r, "c58761", 1, 12)
    orb(m, p[-1], (r * 0.78,) * 3, "c58761", 1, 9)


def receiver():
    m = Mesh()
    m.box((0, 0, 0), (0.108, 1.23, 0.607), "ceb69e", 3, 0.049)
    m.box((0.008, 0, 0), (0.115, 1.182, 0.581), "22252c", 21, 0.047)
    m.box((0.068, 0.474, -0.163), (0.025, 0.1, 0.132), "0d111a", 3, 0.01)
    orb(m, (0.081, 0.476, -0.17), (0.009, 0.041, 0.041), "05080f", 21, 9)
    # Heel and thumb at the chin edge, four fingertips over the rear edge.
    orb(m, (0.19, -0.389, 0.102), (0.172, 0.355, 0.32), "c18462", 1)
    for j, (y, l) in enumerate(
        ((0.156, 0.302), (0.016, 0.338), (-0.116, 0.336), (-0.258, 0.29))
    ):
        finger(
            m,
            [
                (0.231, -0.34 - j * 0.069, 0.17),
                (0.217, y - 0.145, 0.076),
                (0.165, y - 0.032, -l * 0.43),
                (0.125, y, -l * 0.874),
                (0.033, y + 0.024, -l * 0.975),
            ],
            0.075 - 0.005 * j,
        )
    finger(
        m,
        [
            (0.182, -0.46, 0.21),
            (0.13, -0.37, 0.327),
            (0.044, -0.23, 0.366),
            (-0.045, -0.11, 0.329),
        ],
        0.098,
    )
    return m


def table():
    import blueprint

    m = Mesh()
    m.box((0, -2.62, 3.8), (15, 0.26, 6.35), "391b1e", 23, 0.11)
    m.plane((0.25, -2.476, 3.39), (3.8, 0, 0), (0, 0, 4.6), "fdf4cb", 20)
    m.box((0, -2.15, -2.92), (18, 3.38, 0.8), "511929", 23, 0.36)
    for s in (-1, 1):
        for i in range(3):
            m.pipe(
                [
                    (s * (3.92 + i * 0.12), -2.6, -4.21),
                    (s * (3.92 + i * 0.12), 5.0, -4.21),
                ],
                0.024,
                "cf863a",
                24,
            )
    return m


def deskHand(left=True):
    m = Mesh()
    orb(m, (0, 0, 0), (0.311, 0.14, 0.369), "b47855", 1)
    for j in range(4):
        x = (1.5 - j) * 0.153
        if left and j == 0:
            pts = [
                (x, 0.0, 0.13),
                (x, 0.0, 0.43),
                (x + 0.043, -0.102, 0.745),
                (x + 0.045, -0.21, 0.956),
            ]
        else:
            pts = [
                (x, 0.0, 0.1),
                (x, -0.01, 0.36),
                (x + 0.01, -0.156, 0.412),
                (x, -0.219, 0.296),
            ]
        finger(m, pts)
    finger(m, [(0.159, 0.0, 0.015), (0.31, -0.08, 0.116), (0.354, -0.14, 0.236)], 0.094)
    return m


def apply(M, p):
    return (M @ A([*p, 1.0]))[:3]


def play(kind, test=False):
    import blueprint

    g = Stage(SH, 360 if test else 720, ms=4)
    wide = kind == 1
    g.store("head", model(wide))
    g.store("torso", cast.coat(True) if wide else wardrobe.jacket())
    g.store("night", cast.studio())
    g.tex(0, cast.lights(kind))
    if wide:
        g.store("table", table())
        g.tex(1, blueprint.plan())
        g.store("point", deskHand())
        g.store("rest", deskHand(False))
    if kind == 2:
        g.store("grip", receiver())
    if kind == 0:
        palm = Mesh()
        cast.skin(palm, "hand", "d38e66")
        g.store("palm", palm)

    def frame(i):
        t = i / 30
        if kind == 0:
            u = i / 70
            a = (
                S(i, 0, 10)
                - 0.34 * S(i, 13, 20)
                + 0.34 * S(i, 20, 25)
                - 0.51 * S(i, 47, 67)
            )
            shake = sin(i * 1.4) * 0.115 * np.exp(-max(i - 10, 0) / 3.7) * float(i > 9)
            cam = [
                2.02 - 2.19 * u,
                1.28 + shake,
                10.4 - 1.44 * u,
                -0.39,
                0.58,
                0.26,
                46 - 1.0 * u,
                1.7 - 3 * u + shake * 19,
            ]
            body = pose(0.63 - 0.14 * u, -0.74 + 0.5 * a, 0.59 * a, rx=0.107, ry=-0.41)
            face = body @ pose(
                ry=0.09 - 0.47 * S(i, 26, 63),
                rx=0.032 - 0.087 * sin(t * 4.0) + 0.06 * S(i, 21, 51),
            )
            wrist = A([-1.62 + 0.889 * a, -1.42 + 1.23 * a, 0.76 + 2.16 * a])
            thumb = pose(
                *wrist, rx=-0.86 * (1 - a), ry=-0.053, rz=0.009 + 0.083 * (1 - a)
            ) @ scale(-0.776, 0.775, 0.49)
            mid = A([-1.81, -2.19 + 0.45 * a, 1.11 + 0.31 * a])
            say = 0.043 + 0.814 * (1.0 - S(i, 8, 21))
        elif kind == 1:
            u = i / 78
            bend = S(i, 17, 68)
            cam = track(
                (0, 4.83, 1.75, 8.98, 0, 0.47, 0.02, 49, -3),
                (23, 2.57, 1.26, 9.12, -0.06, 0.31, 0.16, 48, -1.2),
                (49, -0.56, 0.86, 9.53, -0.19, -0.01, 0.51, 47, 1.05),
                (63, -1.01, 1.41, 8.82, -0.21, -0.37, 1.04, 51, 2),
                (78, -0.76, 3.74, 7.53, -0.17, -2.02, 2.23, 48, -3),
            )(i)
            body = pose(
                -0.1, -0.354, 0.13 + 0.84 * bend, rx=0.12 + 0.08 * bend, ry=0.053
            )
            face = body @ pose(
                ry=1.13 * (1.0 - S(i, 0, 37)) - 0.42,
                rx=-0.16 + 0.48 * S(i, 36, 64),
                rz=-0.07 + 0.12 * bend,
            )
            wrist = A([-1.4 + 0.98 * bend, -1.64 - 0.55 * bend, 1.61 + 1.09 * bend])
            thumb = pose(*wrist, ry=0.45, rx=0.008)
            mid = A([-2.14, -2.059, 0.89 + 1.12 * bend])
            say = 0.06 + 0.48 * (sin(0.44 * i) ** 2) * (1 - bend)
        else:
            u = i / 111
            tuck = S(i, 23, 76)
            cam = track(
                (0, 7.99, 1.28, 5.75, -0.21, 0.1, 0.38, 48, -1.8),
                (48, 6.14, 1.13, 5.09, 0.02, 0.55, 0.3, 44, 1.15),
                (91, 4.89, 0.94, 5.01, 0.03, 0.77, 0.24, 42, 1.65),
                (111, 4.14, 0.73, 6.27, 0.1, 0.76, 0.32, 43, 0.95),
            )(i)
            body = pose(0, -0.17, 0, ry=-0.38 - 0.12 * u)
            face = body @ pose(
                ry=-0.13 + 0.14 * tuck,
                rx=0.02 + 0.222 * tuck - 0.128 * S(i, 78, 108),
                rz=-0.043,
            )
            thumb = face @ pose(
                0.981 + 0.33 * (1 - S(i, 0, 19)),
                1.186 - 0.72 * (1 - S(i, 0, 19)),
                0.356 + 0.51 * (1 - S(i, 0, 19)),
                rx=-0.34,
                ry=-0.043,
                rz=0.019,
            )
            wrist = apply(thumb, (0.201, -0.654, 0.108))
            mid = apply(body, (1.83, -2.16, 1.91))
            say = 0.41 * sin(0.51 * i) ** 2 * (1.0 - S(i, 60, 67))
        g.look(t, cam, kind)
        g.p["mouth"].value = say
        g.p["blink"].value = max(
            0, 1 - abs(i - [15, 40, 37][kind]) / 3.0, 1 - abs(i - 83) / 3.0
        )
        g.draw("night", pose(x=-cam[0] * 0.78), 0)
        if wide:
            g.draw("table", tex=1)
        g.draw("torso", body @ scale(1.065, 1.0, 1.0))
        g.draw("head", face)
        side = 1 if kind == 2 else -1
        limb(
            g, "sleeve", cast.arm(apply(body, (side * 1.81, -0.97, 0.115)), mid, wrist)
        )
        if wide:
            limb(
                g,
                "right",
                cast.arm(
                    apply(body, (1.79, -0.91, 0)),
                    (2.07, -2.01, 1.5),
                    (1.72, -2.21, 2.52),
                ),
            )
            g.draw("rest", pose(1.72, -2.19, 2.52, ry=-0.94) @ scale(-1, 1, 1))
        if kind == 0:
            joint = Mesh()
            orb(joint, wrist, (0.178, 0.18, 0.184), "c28158", 1)
            limb(g, "joint", joint)
        g.draw(["palm", "point", "grip"][kind], thumb)
        return g.finish(0.45)

    name = ["knock", "host", "call"][kind]
    count = [71, 79, 112][kind]
    if test:
        for i in [3, 14, 38, 61, count - 1]:
            save(name, i, frame(i))
    else:
        output(name, count, frame)


if __name__ == "__main__":
    play(int(sys.argv[1]), "test" in sys.argv)
