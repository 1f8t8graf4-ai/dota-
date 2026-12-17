"""Our VOODOO. A round bar at the centre of a double-height converted theatre."""

from lens import *

SH = """
vec3 blue=vec3(.11,.59,1.12),rose=vec3(1.,.092,.47),amber=vec3(1.,.51,.18);
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);float d=length(eye-P);
 float edge=pow(1.-abs(dot(n,v)),3.);
 float beat=.64+.36*pow(max(0.,cos(12.98*time)),4.);
 float h=length(P.xz);
 float w=sin(P.x*5.-time*2.7+P.z*.35);
 vec3 c=C*(.084+edge*.2+(.18+.075*w)*max(n.y,0.));
 if(K==1)c+=edge*.32*vec3(.9,.58,.36)+.18*amber*abs(n.y);
 if(K==2)c=C*1.14;
 if(K==3)c=C*(.68+1.25*beat);
 if(K==4){
   vec4 tx=texture(ink,uv);
   if(tx.a<.32)discard;
   c=tx.rgb*1.96;
 }
 if(K==5){
    vec2 grid=abs(fract(P.xz*.6)-.5);
    c=vec3(.021,.028,.052)+.04*step(.49,max(grid.x,grid.y));
    c+=mix(blue,rose,.5+.5*w)*.45*g((h-3.98)*1.3);
    vec3 r=reflect(-v,n);
    float z=-17.4;
    vec3 p=P+(-17.4-P.z)/min(-.02,r.z)*r;
    c+=rose*(.46+.2*w)*g(p.x*.31)*g((p.y-5.)*.26)*.67;
    c+=.58*amber*g((h-2.85)*3.3);
    c*=.81+noise(floor(P.xz*vec2(4.,38.)))*.32;
 }
 if(K==6)c=C*(1.2+.65*sin(uv.x*68.+time*3.2))*beat*2.;
 if(K==8)c=C*.12+edge*mix(blue,rose,.5+.5*sin(P.z))*max(0.,-n.z)*.7;
 float air=exp(-d*.024);
 c=mix(vec3(.066,.06,.134)+rose*.28*g((P.z+17.)*.085),c,air);
 vec3 dir=-v;
 for(int i=0;i<8;i++){
   float j=float(i);
   vec3 o=vec3((mod(j,2.)-.5)*12.,8.15,-13.+5.55*floor(j*.5));
   vec3 beam=normalize(vec3(-o.x*.59+2.55*sin(time*1.65+j*3.),-8.,3.*cos(time*1.82+j*1.6)+1.));
   vec3 a=eye-o;float k=dot(dir,beam),b=dot(a,beam);
   float t=clamp((k*b-dot(a,dir))/max(.001,1.-k*k),0.,d);
   float u=t*k+b;
   float dist=length(a+t*dir-u*beam)/max(.012,.065+u*.125);
   float spot=length(normalize(P-o)-beam);
   vec3 col=mod(j,2.)==0.?blue:rose;
   float f=step(.0,u)*smoothstep(0.,1.4,u);
   c+=col*((g(dist*.91)*.35+.052*g(dist*.36)+g(dist*2.8)*.16)*f*(.49+.33*beat)+g(spot*8.)*.68*abs(dot(n,beam)));
 }
 for (int j=0;j<4;j++){float x=(float(j)-1.5);vec3 src=vec3(x*3.1,1.1,-13.8);vec3 ax=normalize(vec3(-x*.53+1.6*sin(time*1.63+x),3.7,3.8));vec3 q=eye-src;float v1=dot(dir,ax),t1=clamp((dot(q,ax)*v1-dot(q,dir))/max(.01,1.-v1*v1),0.,d);float s=dot(q+t1*dir,ax);float r=length(q+dir*t1-ax*s);c+=mix(blue,rose,step(.0,x))*.65*g(r/(.08+.076*abs(s)))*step(0.,s);}
 float life=.5+.5*sin(P.y*.48+time*2.4+P.z*.2);
 c+=vec3(.25,.075,.39)*life*(1.-air)+.005;
 pix=vec4(c,1.);
}"""


def stage():
    m = Mesh()
    b = m.box
    ink = "14162d"
    gold = "dd9649"
    pink = "fc165e"
    teal = "20bdf8"
    b((0, -0.16, 0), (26, 0.32, 37), ink, 5)
    b((0, 9, 0), (26, 0.25, 37), ink)
    b((0, 4.5, -18), (26, 10, 0.5), "170d24")
    for side in (-1, 1):
        b((side * 12.3, 4, 0), (0.35, 10, 37), ink)
        b((side * 10.4, 4, 0), (4, 0.38, 35), "463136", 1)
        for y in [3.84, 4.22, 5.08]:
            b((side * 8.33, y, 0), (0.074, 0.042, 35), gold, 2 if y != 4.22 else 1)
        for j in range(35):
            b((side * 8.39, 4.55, j - 17), (0.045, 1.08, 0.04), gold, 1)
        for z in np.arange(-15.0, 16, 5.55):
            x = side * 8.21
            for y in [0, 4.2]:
                m.turn(
                    (x, y, z),
                    [
                        (0.61, 0),
                        (0.49, 0.26),
                        (0.35, 0.66),
                        (0.34, 3.55),
                        (0.5, 3.8),
                        (0.58, 4.67),
                    ],
                    "592538",
                    1,
                    22,
                )
                for r in [-0.165, 0.165]:
                    b(
                        (x - side * 0.326, y + 2.0, z + r),
                        (0.02, 3.28, 0.032),
                        teal if y == 0 else pink,
                        2,
                    )
                for dy in [0.38, 3.46]:
                    arc(m, y + dy, 0.435, 0, 2 * pi, 0.038, gold, 2, 24, x, z)
        for j in range(24):
            b((side * 6.66, 0.08 + j * 0.17, 6.65 + 0.37 * j), (2.6, 0.165, 0.37), ink)
            b(
                (side * 6.66, 0.14 + j * 0.17, 6.47 + 0.37 * j),
                (2.6, 0.023, 0.04),
                gold,
                2,
            )
        for j in range(17):
            b(
                (side * (4.4 + j * 0.44), 4.0, -17.45),
                (0.15, 7 - 0.18 * j, 0.16),
                pink if j % 2 else teal,
                3,
            )
        for j in range(13):
            b(
                (side * (3.25 + j * 0.68), 8.65, 0),
                (0.037, 0.045, 33),
                gold if j % 4 else teal,
                2 if j % 4 == 0 else 1,
            )
    for z in np.arange(-13.0, 7, 5.55):
        for y in [8.35, 8.57]:
            b((0, y, z), (17, 0.07, 0.07), ink, 1)
        for x in [-6, 6]:
            m.turn((x, 8.1, z), [(0.17, 0), (0.18, 0.31)], ink)
            m.turn(
                (x, 8.06, z),
                [(0, 0), (0.148, 0), (0.148, 0.06)],
                teal if x < 0 else pink,
                3,
            )
    # The bar, illuminated foot rail, stone lip and suspended gold rings.
    m.turn(
        (0, 0, 0),
        [(2.66, 0), (2.69, 0.99), (2.87, 1.04), (2.9, 1.18), (2.83, 1.23), (0, 1.23)],
        "6c4856",
        1,
        96,
    )
    m.turn(
        (0, 1.232, 0),
        [(2.21, 0), (2.02, 0.04), (0.8, 0.17), (0.7, 0.63), (0, 0.68)],
        "2a192b",
        0,
        96,
    )
    for y, r, t, c in [
        (1.245, 2.77, 0.035, gold),
        (0.93, 2.74, 0.043, pink),
        (0.14, 2.75, 0.044, gold),
        (0.22, 0.51, 0.03, gold),
        (1.28, 1.96, 0.032, teal),
        (1.91, 0.73, 0.021, pink),
    ]:
        arc(m, y, r, 0, 2 * pi, t, c, 2, 110)
    for i in range(88):
        a = 2 * pi * i / 88
        b((2.72 * cos(a), 0.58, 2.72 * sin(a)), (0.052, 0.7, 0.052), gold, 1)
    # Recess the counter for the bartenders. Amber bottle silhouettes read against the ring.
    rng = np.random.default_rng(16)
    for i in range(48):
        a = 2 * pi * i / 48
        for radius, y in [(1.985, 1.278), (0.53, 1.91)]:
            if rng.random() < 0.31:
                continue
            h = rng.uniform(0.19, 0.36)
            m.turn(
                (radius * cos(a), y, radius * sin(a)),
                [(0.052, 0), (0.053, h * 0.62), (0.021, h * 0.78), (0.021, h)],
                rng.choice(["161626", "d37537", "895642", "4c7785"]),
                1,
                6,
            )
            if i % 4 == 0:
                m.turn(
                    (radius * cos(a), y + h * 0.35, radius * sin(a)),
                    [(0.056, 0), (0.056, 0.067)],
                    "9a5223",
                    2,
                    6,
                )
    for i in [0, 2, 3, 5, 8]:
        a = 2 * pi * i / 9
        x, z = 2.32 * cos(a), 2.32 * sin(a)
        orb(m, (x, 1.427, z), (0.23, 0.275, 0.16), "171222")
        orb(m, (x, 1.797, z), (0.107, 0.145, 0.12), "131320")
    for j in range(3):
        r = 2.14 + j * 0.21
        y = 5.69 + j * 0.26
        arc(m, y, r, 0, 2 * pi, 0.029, [gold, teal, pink, gold][j], 2, 128)
        for i in range(8):
            a = i * pi / 4
            b(
                (r * cos(a), (y + 8.87) / 2, r * sin(a)),
                (0.013, 8.87 - y, 0.013),
                "976537",
                1,
            )
    for j in range(4):
        b((0, 0.14 + 0.233 * j, -15.99 - 0.34 * j), (13 - 0.34 * j, 0.28, 4), ink)
        b(
            (0, 0.24 + 0.233 * j, -13.98 - 0.34 * j),
            (13 - 0.34 * j, 0.024, 0.016),
            teal,
            3,
        )
    for i in range(-23, 24):
        b(
            (i * 0.18, 1.74, -16.0),
            (0.113, 1.4 + 0.22 * cos(i * 0.7), 0.12),
            "e1126d",
            6,
        )
    m.plane((0, 4.87, -16.2), (9.56, 0, 0), (0, -3.32, 0), "fff6d8", 4)
    return m


def crowd():
    m = Mesh()
    rng = np.random.default_rng(358)
    for j in range(315):
        x, z = rng.uniform(-7.3, 7.3), rng.uniform(-13.65, 6.3)
        if (
            x * x + z * z < 12.5
            or (abs(x) < 1.14 and z > 0)
            or (abs(x) < 1.1 and z < -4.0 and z > -8.2)
        ):
            continue
        y = rng.uniform(1.46, 1.78)
        a = rng.uniform(-1.5, 1.5) + pi
        m.loc = pose(x, 0, z, ry=a)
        p = len(m.items)
        c = rng.choice(["170e24", "0e0a1e", "080610", "253451", "49203e"])
        w = rng.uniform(0.17, 0.24)
        m.turn(
            (0, 0, 0),
            [
                (w, 0.77),
                (w * 0.76, y - 0.53),
                (w, y - 0.17),
                (w * 0.83, y - 0.08),
                (0.072, y - 0.045),
                (0.073, y + 0.03),
            ],
            c,
            8,
            11,
            0.59,
        )
        orb(m, (0, y + 0.089, 0.01), (0.102, 0.132, 0.11), c, 8, 6)
        if rng.random() < 0.42:
            orb(m, (0, y + 0.015, -0.068), (0.12, 0.218, 0.088), c, 8, 6)
        for side in [-1, 1]:
            k = rng.uniform(0.7, 1.4)
            raise_arm = rng.random() < 0.34
            m.pipe(
                [
                    (side * 0.09, 0.86, 0),
                    (side * 0.104 * k, 0.41, 0.068),
                    (side * 0.146 * k, 0.013, 0),
                ],
                0.074,
                c,
                8,
                6,
            )
            elbow = (side * (w + 0.136 * k), y + (0.094 if raise_arm else -0.453), 0.09)
            hand = (
                side * (0.29 * k if raise_arm else 0.18),
                y + (0.414 * k if raise_arm else -0.456),
                0.216,
            )
            m.pipe(
                [(side * (w - 0.027), y - 0.154, 0), elbow, hand],
                A([0.073, 0.052, 0.033])[:, None, None],
                c,
                8,
                6,
            )
            orb(m, hand, (0.044, 0.068, 0.04), c, 8, 4)
        ph = rng.uniform(-0.74, 0.74)
        for q in m.items[p:]:
            q[:, 6] = np.clip(q[:, 1] / 1.8, 0, 1.5) ** 2
            q[:, 7] = ph
    return m


def film(test):
    g = Stage(SH, 360 if test else 720)
    g.store("hall", stage())
    g.store("guests", crowd())
    title = Image.new("RGBA", (1920, 670))
    d = ImageDraw.Draw(title)
    type_at(d, (960, 330), "VOODOO", 286, "#ffb9cf", 520, "Unbounded", 5)
    type_at(d, (960, 533), "M O S C O W", 83, "#ffd9a3", 550, track=12)
    g.tex(0, title)
    cameraA = track(
        (0, 0.1, 8.1, 1.2, 0, 1, 0, 82, -13),
        (0.33, 4.55, 5.17, 4.65, 0.05, 1.47, -1.05, 77, -6),
        (0.72, 5.8, 3.8, -1.1, -0.3, 1.57, -9.6, 79, 2),
        (1, 1.91, 2.76, -4.06, 0.0, 2.65, -16.2, 79, 0),
    )
    cameraB = track(
        (0, 0, 8.2, 0.08, 0, 1, 0, 73, 0),
        (0.35, -0.28, 6.57, 5.44, 0, 1.64, 0.01, 72, 1.5),
        (0.65, -1.34, 4.44, 10.1, 0, 1.86, -2.36, 77, 2.2),
        (1, -0.54, 3.18, 7.92, 0.0, 2.1, -11.88, 63, 0),
    )
    for name, fn in [("left", cameraA), ("right", cameraB)]:
        for i in [0, 20, 45, 65, 84] if test else range(85):
            g.look(i / 30, fn(i / 84))
            g.draw("hall", tex=0)
            g.draw("guests")
            save(name, i, g.finish(0.62))
            if i % 15 == 0:
                print(name, i, flush=True)


if __name__ == "__main__":
    film("test" in sys.argv)
