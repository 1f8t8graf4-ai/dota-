"""VOODOO • A new amphitheatre with a torn eclipse above the stage, brass galleries and moving light."""

from sets import *
import lens
from blueprint import chair

lens.VERT = (
    lens.VERT.replace("12.98", "12.56637")
    .replace("beat=time*12.56637+co.y;", "beat=time*12.56637+co.y;")
    .replace(
        " P=(model",
        """ if(K==12){
    p.y+=.31*sin(time*4.+p.x*.5);
    p.x+=.12*cos(time*2.7+p.y*.41);
 }
 P=(model""",
    )
)
GL = """
const vec3 Au=vec3(1.,.51,.157),rose=vec3(1.,.069,.074),ice=vec3(.11,.77,1.),smoke=vec3(.04,.101,.124);
float line(float u,float spacing,float size){return g((fract(u*spacing)-.5)*size);}
float scatter(vec3 ori,vec3 ray,vec3 a,vec3 axis,float len,float blur){
    float ca=dot(axis,ray),d=max(.001,1.-ca*ca);
    vec3 rel=ori-a;
    float t=clamp((ca*dot(rel,axis)-dot(ray,rel))/d,0.,len);
    vec3 point=rel+ray*t;
    float s=dot(axis,point);
    float r=.031+max(0.,s)*blur;
    vec3 e=point-axis*s;
    return exp(-dot(e,e)/(r*r))*smoothstep(-.33,.16,s)*(1.-smoothstep(8.,24.,s))*(.083+1./(.89+s*s*.044));
}
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(v,n)<0.)n=-n;
 float df=length(P-eye),radius=length(P.xz);
 float rim=pow(1.-abs(dot(n,v)),2.5);
 float beat=pow(.5+.5*cos(time*12.56637+.42),5.);
 float bottom=g((P.y-1.6)*.481);
 float flash=pow(.5+.5*cos(time*6.283-1.38),11.);
 float key=.5+.5*sin(P.z*.84-4.*time+P.x*.42);
 float dust=noise(gl_FragCoord.xy*.8+sin(P.x*42.))-.5;
 vec3 c=C*(.113+.14*key+.074*max(0.,n.y)+rim*.12);
 if(K==1){
    float d=distance(P.xz,vec2(0,-12.1));
    float spec=pow(max(0.,n.y),21.);
    c+=Au*(.072+.116*key+.41*rim*rim+.06*spec);
    c+=ice*(.14+.15*key)*rim*max(.1,-n.x);
 }
 if(K==2){
    c=C*(.69+.66*key+.3*beat);
 }
 if(K==3)c=C*(1.71+beat*.9);
 if(K==4){
    vec4 tx=texture(ink,uv);
    if(tx.a<.32)discard;
    c=tx.rgb*2.65;
 }
 if(K==5){
    c=C*(.14+.18*n.y+.6*rim)*(.53+.45*key)+.21*Au*rim;
 }
 if(K==6){
    vec2 p=uv*2.-1.;
    float d=length(p);
    c=vec3(.008,.015,.024);
    float strip=.84+.16*step(.29,fract(uv.y*98.));
    float dither=.63+.37*pow(abs(cos(p.x*128.)),.5);
    float u=atan(p.y,p.x);
    c+=rose*(d<.738?1.:0.)*(1.04+.57*p.y+.4*beat)*strip*dither;
    c+=Au*(.155+.41*beat)*g((d-.732)*22.);
    c+=rose*.35*g((d-.73)*4.);
    c*=1.-.91*g((p.y+.15)*3.1);
    c+=Au*.94*g((d-.805)*401.);
 }
 if(K==7){
    float sheen=(.66+.21*sin(126.*P.z+sin(112.*P.x))+dust*.15);
    c=vec3(.012,.017,.024);
    c+=Au*.81*g((radius-2.27)*3.16);
    c+=vec3(.76,.044,.014)*g(P.x*.46)*(.37+.53*beat);
    c+=ice*(.12+.39*flash)*g((abs(P.x)-4.5-2.*sin(P.z*.16+time))*.69);
    c*=sheen;
    c+=Au*.38*g((radius-3.04)*54.);
    c+=Au*.39*g((radius-3.16)*54.);
    c+=Au*.11*line(P.z,.42,151.)+Au*.062*line(P.x,.62,161.);
 }
 if(K==8){
    float tone=.055+.19*key;
    c=C*tone;
    c+=rim*(.61*rose*max(0.,-n.z)+.48*ice*key+.164*Au);
    c+=.24*ice*max(0.,n.y)*key;
    c+=.13*Au*max(0.,n.y);
    c+=.25*rose*g((P.z+11.)*.73);
    c*=.29+.79*smoothstep(.02,1.56,P.y);
 }
 if(K==9){
    c=C*.17+.21*ice*rim+.28*Au*g((radius-1.6)*3.);
    c+=Au*.23*line(atan(P.z,P.x),13.,24.);
 }
 if(K==10){
   float band=step(.51,fract(uv.y*11.))*.31+.69;
   c=C*(1.19+.57*beat+.46*sin(P.y*.8+P.x*1.6+time*4.))*band;
 }
 if(K==11){
   float h=length(uv-.5);
   if(h>.497)discard;
   c=Au*(.32+.54*key);
   if(h<.436)c=vec3(.013,.031,.04);
   if(h<.396)c=Au*(.47+key)*(.66+.24*sin(49.*uv.y));
 }
 if(K==12)c=C*1.5;
 float decay=exp(-.027*df);
 c=mix(smoke*(.45+.16*beat),c,decay);
 // Each visible surface terminates the integral along the ray through the haze.
 float x=P.x;
 float air=0.;
 float crossLight=0.;
 for(int i=-1;i<=1;i+=2){
    float s=float(i);
    vec3 source=vec3(s*4.8,7.86,-12.95);
    for(int j=0;j<3;j++){
       float k=float(j)-1.;
       vec3 axis=normalize(vec3(-s*(.47+.235*k+.19*sin(time*3.48+1.6)), -.44+.16*k+.11*cos(time*3.3),1.));
       air+=scatter(eye,-v,source+vec3(.25*k,0,0),axis,df,.035+.017*k);
    }
    crossLight+=scatter(eye,-v,vec3(s*7.,4.8,-1.),normalize(vec3(-s*.89,-.27,.41*cos(time*3.1)-.054)),df,.054);
 }
 c+=ice*air*(.68+.64*flash);
 c+=Au*crossLight*(.254+.32*beat);
 c+=rose*(.089+.057*beat)*g((P.z+12.)*.133)*g((P.y-4.)*.31);
 c+=dust*.018;
 pix=vec4(c,1.);
}"""
brass = "ecb668"
night = "121420"
sun = "ff3929"
blue = "32b6f3"


def hall():
    m = Mesh()
    m.plane((0, 0, -1), (26, 0, 0), (0, 0, 40), night, 7)
    m.box((0, 6, -17.35), (26, 16, 0.22), night)
    m.box((0, 12.76, -1), (26, 0.4, 41), night)
    m.plane((0, 5.87, -16.77), (12.48, 0, 0), (0, -12.48, 0), night, 6)
    m.plane((0, 4.87, -13.7), (8.44, 0, 0), (0, -2.61, 0), "ffffff", 4)
    for j in range(3):
        m.box((0, 0.176 + j * 0.31, -14.5 - j * 0.31), (13, 0.344, 5.0), "1c0c14")
        m.box((0, 0.308 + j * 0.31, -11.97 - j * 0.31), (12.9, 0.029, 0.03), brass, 2)
    m.box((0, 1.61, -14.27), (6.44, 1.21, 0.86), "18202c")
    m.box((0, 2.25, -14.27), (6.47, 0.051, 0.91), brass, 2)
    m.box((0, 1.4, -13.82), (6.36, 0.71, 0.043), sun, 3)
    for s in (-1, 1):
        m.box((s * 10.88, 5.4, -1), (0.1, 13.0, 35.0), "3b1319")
        for j in range(57):
            z = -16.4 + j * 0.524
            m.box(
                (s * 10.77, 5.4, z), (0.096, 12, 0.419), "45131c" if j % 2 else "2b1019"
            )
            m.box((s * 10.67, 5.4, z), (0.041, 12, 0.032), brass, 1)
        for k in (0, 1, 2):
            y = 0.078 + 3.46 * k
            for r in range(9):
                z = -14 + r * 3.61
                x = s * (7.73 - 0.72 * cos(r * 1.21) + 0.05 * k)
                m.box((x + s * 1.61, y, z), (3.44, 0.378, 3.668), "401424")
                for dy in (-0.113, 0.146, 0.976):
                    m.box(
                        (x - s * 0.119, y + dy, z),
                        (0.043, 0.029, 3.66),
                        brass,
                        2 if dy > 0.04 else 1,
                    )
                for a in range(16):
                    m.box(
                        (x, y + 0.577, z - 1.69 + a * 0.218),
                        (0.053, 0.761, 0.025),
                        brass,
                        1,
                    )
                m.box(
                    (x + 1.27 * s, y + 0.49, z), (1.6, 0.68, 2.56), "641926", 5, 0.089
                )
                if r % 2 == 0:
                    m.box((x + 1.96 * s, y + 1.43, z), (0.33, 3.96, 0.29), night)
                    for d in (-1, 1):
                        m.box(
                            (x + 1.75 * s, y + 1.61, z + d * 0.1),
                            (0.047, 3.95, 0.027),
                            brass,
                            2,
                        )
                else:
                    m.turn(
                        (x + 1.32 * s, y + 1.981, z),
                        [
                            (0.04, 0),
                            (0.32, 0.44),
                            (0.38, 0.82),
                            (0.17, 0.91),
                            (0.02, 1.38),
                        ],
                        "ffad53",
                        10,
                        24,
                    )
        for j in range(23):
            x = s * (5.07 + 0.229 * j)
            h = 6.9 + 3.47 * cos(j * 0.31)
            m.box((x, 5.6, -15.27), (0.128, h, 0.11), brass, 1)
            m.box((x, 5.6, -15.21), (0.046, h - 0.06, 0.04), sun if j % 4 else brass, 2)
        for a in range(5):
            d = np.linspace(0.0, pi * 0.85, 76)
            r = 5.81 + 0.22 * a
            m.pipe(
                np.stack(
                    (s * r * np.cos(d), 5.87 + r * np.sin(d), d * 0.0 - 16.49), -1
                ),
                0.027,
                brass,
                2 if a in (0, 4) else 1,
                6,
            )
        for j in range(3):
            orb(
                m,
                (s * (4.8 + 0.26 * (j - 1)), 7.86, -12.95),
                (0.115,) * 3,
                "b3efff",
                3,
                6,
            )
    # Central sunken bar and glass flutes in the brass trim.
    m.turn(
        (0, 0, 0),
        [
            (1.52, 0),
            (1.52, 0.88),
            (1.92, 0.88),
            (1.92, 1.09),
            (1.36, 1.12),
            (1.34, 0.0),
        ],
        "45252b",
        9,
        120,
    )
    for y, r, rad, k in [
        (0.09, 1.53, 0.042, 3),
        (0.77, 1.532, 0.036, 2),
        (0.855, 1.58, 0.015, 2),
        (0.89, 1.91, 0.039, 2),
        (1.11, 1.91, 0.018, 3),
        (1.112, 1.36, 0.023, 2),
    ]:
        arc(m, y, r, 0, 2 * pi, rad, brass, k, 122)
    for j in range(96):
        x = cos(j * pi / 48)
        z = sin(j * pi / 48)
        m.pipe(
            [(x * 1.53, 0.115, z * 1.53), (x * 1.53, 0.77, z * 1.53)], 0.01, brass, 1, 5
        )
        if j % 6 == 0:
            m.turn(
                (x * 1.646, 1.1, z * 1.646),
                [(0.043, 0), (0.06, 0.172), (0.042, 0.23)],
                "ffd491",
                3,
                9,
            )
    # Inner workspace, stock rails, two bartenders and the booth in the distance.
    m.turn(
        (0, 0, 0),
        [(0, 0.02), (0.5, 0.02), (0.433, 0.91), (0.61, 0.95), (0.6, 1.01), (0, 1.01)],
        "46202a",
        1,
    )
    for i in range(13):
        x, z = 0.447 * cos(i * 0.483), 0.447 * sin(i * 0.483)
        m.turn(
            (x, 1.01, z),
            [(0.045, 0), (0.049, 0.21), (0.02, 0.24), (0.02, 0.325)],
            "72b290" if i % 2 else "b86e42",
            1,
            9,
        )
        m.turn((x, 1.1, z), [(0.051, 0), (0.051, 0.058)], "fff1cc", 2, 9)
    for j, (x, z, a, y) in enumerate(
        [(0, 0.832, pi, 0), (0.69, -0.74, 0.47, 0), (0.14, -14.92, 0.1, 1.02)]
    ):
        m.loc = pose(x, y, z, ry=a)
        m.turn(
            (0, 0.0, 0),
            [
                (0.16, 0.33),
                (0.17, 0.976),
                (0.246, 1.371),
                (0.206, 1.427),
                (0.08, 1.47),
                (0.074, 1.561),
            ],
            "2a303f",
            0,
            14,
            0.67,
        )
        orb(m, (0, 1.63, 0.02), (0.114, 0.152, 0.118), "a4613b", 0, 9)
        orb(m, (0, 1.72, -0.02), (0.129, 0.099, 0.134), "130f18", 0, 10)
        for k in (-1, 1):
            m.pipe(
                [
                    (k * 0.19, 1.39, 0),
                    (k * 0.295, 1.15, 0.244),
                    (k * 0.193, 1.17, 0.54),
                ],
                A([0.086, 0.072, 0.052])[:, None, None],
                "364454",
                0,
                8,
            )
            orb(m, (k * 0.182, 1.176, 0.58), (0.047, 0.048, 0.077), "bb8961", 0, 6)
        if j == 2:
            for i in range(-8, 9):
                m.box((0.13 * i, 1.26, 0.55), (0.072, 0.038, 0.045), "fbac6d", 3)
    m.loc = pose()
    # Suspension follows the draft on the Japanese designer's page.
    for ring in range(5):
        r = 2.34 + 0.35 * ring
        y = 8.09 + 0.30 * ring
        arc(m, y, r, 0, 2 * pi, 0.052, brass, 3, 155, z=-0.49)
        arc(m, y + 0.122, r, 0, 2 * pi, 0.035, "f29248", 2, 155, z=-0.49)
        for a in np.linspace(0, 2 * pi, 108, endpoint=False):
            x, z = cos(a) * r, -0.49 + sin(a) * r
            h = 1.39 + 0.65 * cos(a * 3 + ring * 0.8) + 0.22 * cos(a * 17)
            m.box((x, y - h * 0.51, z), (0.025, h, 0.025), brass, 1)
            m.box(
                (x, y - h * 0.81, z),
                (0.038, h * 0.354, 0.036),
                "ffbe78" if ring % 2 else "f18044",
                10,
            )
            if ring == 4 and int(a * 129) % 2 == 0:
                m.box((x, 10.39, z), (0.017, 3.92, 0.017), brass, 1)
    # A few broken highlights on the upholstery, not a row of identical props.
    seat = chair(False)
    for s in (-1, 1):
        for i in range(4):
            M = pose(
                6.7 * s, 0, 7 - i * 4.32, ry=-1.52 * s + 0.39 * sin(i * 1.76)
            ) @ scale(0.93)
            for t in seat.items:
                a = t.copy()
                a[:, :3] = a[:, :3] @ M[:3, :3].T + M[:3, 3]
                a[:, 3:6] = a[:, 3:6] @ M[:3, :3].T
                if a[0, 11] == 3:
                    a[:, 11] = 1
                m.items.append(a)
    rng = np.random.default_rng(42)
    for i in range(890):
        x, y, z = rng.uniform([-9.0, 0.52, -14.5], [9.0, 10.1, 8.0])
        m.plane((x, y, z), (0.019, 0, 0), (0, 0.021, 0), brass, 12)
    return m


def play(test):
    import atrium

    g = Stage(GL, 450 if test else 720)
    g.store("building", hall())
    actors = atrium.crowd()
    for tri in actors.items:
        tri[:, 7] = tri[:, 7] * 3.22 + np.floor(tri[0, 0]) * 0.65
        c = np.mean(tri[:, :3], axis=0)
        if c[1] < 0.71:
            tri[:, 8:11] *= 0.66
    g.store("guests", actors)
    im = Image.new("RGBA", (2000, 629))
    d = ImageDraw.Draw(im)
    type_at(d, (1000, 251), "VOODOO", 287, "#fff0c8", 680, "Unbounded", 5)
    type_at(d, (1000, 502), "M O S C O W", 79, "#fff7dd", 600, track=12)
    g.tex(0, im)
    cam = track(
        (0, 0.001, 7.33, 0.08, 0, 1.0, 0, 63, -7),
        (12, -1.03, 6.45, 3.12, -0.38, 0.9, -0.51, 67, -5),
        (26, -2.79, 4.55, 5.51, -0.14, 1.37, -2.0, 73, 2.84),
        (44, -2.59, 3.78, 7.24, -0.14, 2.827, -9.6, 76, 2.07),
        (61, 0.63, 3.79, 6.18, 0.032, 3.787, -13.44, 74, -1.41),
        (75, 1.96, 3.23, 2.44, -0.68, 3.747, -12.67, 65, -0.79),
        (85, 1.65, 2.5, -1.62, 0.02, 3.75, -13.4, 69, 1.51),
    )

    def step(i):
        g.look(i / 30, cam(i))
        g.draw("building", tex=0)
        g.draw("guests")
        return g.finish(0.82)

    if test:
        for i in [3, 14, 30, 46, 61, 75, 85]:
            save("club", i, step(i))
    else:
        output("club", 86, step)


if __name__ == "__main__":
    play("test" in sys.argv)
