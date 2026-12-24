"""NightFabel | rear seat insert, frames 63 through 168. Units in cm."""

import sys, os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "duet"))
import lens
from lens import Mesh, Stage, A, pose, cache, track, S, gl, cv2, np, pi, sin, cos
from PIL import Image, ImageDraw, ImageFont

lin = np.linspace
rng = np.random.default_rng(39)


def label(d, x, y, s, size, col, face="timesbd", w=0):
    d.text(
        (x, y),
        s,
        font=ImageFont.truetype(face + ".ttf", size),
        anchor="mm",
        fill=col,
        stroke_width=w,
        stroke_fill="#e7e6c6",
    )


def engraving():
    # Build a tonal plate, then cut curved lines of varying width into it.
    p = Image.new("L", (640, 760), 35)
    d = ImageDraw.Draw(p)
    for i in range(0, 640, 8):
        d.line((i, 0, i, 760), 90, 2)
    d.polygon([(0, 720), (82, 582), (225, 494), (344, 475), (560, 590), (640, 760)], 28)
    d.polygon([(236, 477), (480, 553), (339, 740), (255, 596)], 225)
    for j in range(11):
        d.arc((230, 478 + j * 8, 507, 595 + j * 8), 40, 145, 86, 3)
        d.line(
            [
                (70 + j * 11, 730),
                (185 + j * 6, 584),
                (138 + j * 7, 569),
                (210 + j * 4, 522),
            ],
            116,
            3,
        )
    for i in range(63):
        x = 206 + int(rng.normal(0, 23))
        d.arc(
            (x - 102, 112 + i * 2, x + 209, 534 + i),
            103,
            298,
            int(rng.integers(60, 220)),
            4,
        )
        d.arc((x + 44, 100 + i, x + 285, 485 + i), -80, 80, int(rng.integers(60, 170)), 3)
    d.ellipse((185, 83, 463, 421), 186)
    d.polygon(
        [
            (204, 257),
            (239, 142),
            (413, 158),
            (452, 231),
            (443, 323),
            (466, 388),
            (439, 473),
            (382, 532),
            (309, 521),
            (237, 460),
            (211, 362),
        ],
        181,
    )
    d.ellipse((174, 287, 238, 394), 155)
    d.arc((180, 308, 220, 375), 145, 335, 54, 9)
    Y, X = np.mgrid[:760, :640]
    a = np.array(p, dtype=float)
    for x, y, w, h, v in [
        (332, 188, 100, 95, 85),
        (246, 405, 54, 114, -93),
        (254, 486, 91, 51, -89),
        (356, 503, 56, 23, 52),
        (340, 456, 41, 20, -72),
        (413, 411, 21, 38, 32),
        (314, 355, 51, 36, 65),
        (385, 348, 22, 55, 72),
        (353, 352, 12, 52, -80),
        (373, 392, 44, 13, -104),
        (312, 293, 46, 26, -100),
        (425, 294, 32, 28, -95),
        (224, 227, 42, 99, -80),
        (327, 398, 21, 24, -80),
    ]:
        a += v * np.exp(-(((X - x) / w) ** 2) - ((Y - y) / h) ** 2)
    p = Image.fromarray(np.uint8(a.clip(0, 255)))
    d = ImageDraw.Draw(p)
    for x, y, w in [(310, 314, 35), (425, 308, 24)]:
        d.arc((x - w - 17, y - 47, x + w + 5, y + 9), 196, 335, 47, 10)
        d.ellipse((x - w, y - 9, x + w, y + 8), 211)
        d.ellipse((x - 5, y - 10, x + 14, y + 8), 14)
        d.ellipse((x + 6, y - 6, x + 10, y - 2), 245)
        for k in range(3):
            d.arc((x - w - 4, y - 13 - 6 * k, x + w + 4, y + 29), 193, 342, 36, 4)
        d.arc((x - w - 5, y - 31, x + w, y + 19), 24, 155, 66, 3)
    for i in range(4):
        d.arc((253, 195 + i * 11, 430, 245 + i * 10), 198, 334, 138, 2)
    d.line([(390, 303), (396, 346), (411, 370), (396, 384), (383, 382)], 54, 4)
    d.arc((341, 361, 375, 388), 77, 260, 52, 5)
    d.ellipse((355, 378, 370, 384), 28)
    d.line([(291, 439), (331, 423), (363, 420), (385, 422), (406, 418), (423, 422)], 33, 6)
    d.line([(330, 435), (378, 432), (404, 427)], 230, 5)
    for i in range(3):
        d.arc((300 - i * 6, 378, 394, 505), 179, 240, 68, 3)
    a = np.array(p) / 255.0
    f = Y + 7 * np.sin(X * 0.032 + Y * 0.018) + 0.09 * X
    v = 0.48 + 0.34 * np.sin(f * 0.96) + 0.135 * np.sin((X - 0.54 * Y) * 1.44)
    q = np.clip((a - v) * 5 + 0.5, 0, 1) * 0.84 + 0.16 * a
    return Image.fromarray(np.uint8([9, 39, 32] + q[:, :, None] * [220, 195, 166]))


def note():
    im = Image.new("RGB", (2400, 1020), "#e2e5c4")
    d = ImageDraw.Draw(im)
    dark = "#123e31"
    green = "#36765c"
    paper = "#efebcb"
    for i in range(54, 970, 7):
        d.line(
            [
                (x, i + 10 * sin(x * 0.05 + i * 0.02) + 9 * cos(x * 0.021 - i * 0.03))
                for x in range(51, 2351, 4)
            ],
            "#a5c1a0",
            2,
        )
    for i in [31, 37, 43, 51, 72, 81, 86]:
        d.rectangle((i, i, 2400 - i, 1020 - i), outline=dark, width=6 if i == 51 else 2)
    for y in [65, 954]:
        for j in range(13):
            d.line(
                [(x, y + 12 * sin(x * 0.11 + 0.4 * j)) for x in range(53, 2347, 2)],
                dark,
                2,
            )
    for x, y, w, h in [
        (279, 502, 150, 151),
        (1816, 502, 179, 174),
        (241, 174, 179, 103),
        (241, 846, 179, 103),
        (2156, 174, 179, 103),
        (2156, 846, 179, 103),
    ]:
        for i in range(32):
            d.line(
                [
                    (
                        x + (w + 17 * sin(t * 42 + i * 0.18) - i * 1.6) * cos(t),
                        y + (h + 14 * sin(t * 42 + i * 0.18) - i * 1.4) * sin(t),
                    )
                    for t in lin(0, 2 * pi, 1200)
                ],
                green,
                3,
            )
        if y != 502:
            label(d, x, y, "100", 163, dark, w=6)
        else:
            label(d, x, y, "$", 174, green)
    for j in range(12):
        d.ellipse((574 + j * 4, 92 + j * 3, 1306 - j * 4, 928 - j * 3), outline=dark, width=3)
    mask = Image.new("L", (640, 760))
    ImageDraw.Draw(mask).ellipse((0, 0, 639, 759), 255)
    im.paste(engraving(), (620, 130), mask)
    label(d, 940, 914, "ONE HUNDRED DOLLARS", 60, dark, w=4)
    label(d, 897, 100, "MOTION   PICTURE   NOTE", 57, dark, w=5)
    label(d, 1724, 315, "NIGHTFABEL", 77, dark, w=4)
    for x, y in [(373, 309), (1798, 728)]:
        label(d, x, y, "NF  071532 B", 49, green, "consolab")
    label(d, 440, 702, "P R O P", 42, dark)
    d.rectangle((1310, 50, 1361, 955), "#48798d")
    for y in range(89, 952, 50):
        label(d, 1335, y, "100", 23, paper)
    return im


def wrap():
    im = Image.new("RGB", (448, 1024), "#fbeed3")
    d = ImageDraw.Draw(im)
    wine = "#96192b"
    for a, b in [(0, 18), (26, 32), (416, 422), (430, 448), (42, 406)]:
        d.rectangle((a, 0, b, 1024 if a != 42 else 143), wine)
    label(d, 224, 79, "USD", 90, "white", "arialbd")
    label(d, 224, 269, "$10,000", 102, wine, "arialbd")
    label(d, 224, 378, "100 × $100", 67, "#312933", "arialbd")
    label(d, 224, 562, "PRIVATE", 74, wine)
    label(d, 224, 638, "B A N K", 74, wine)
    for y in [461, 470, 704, 714]:
        d.line((50, y, 398, y), wine, 4)
    for x in range(55, 395, 6):
        d.line((x, 766, x, 874), "#322e34", int(rng.integers(1, 6)))
    label(d, 224, 932, "MOW  /  0729", 46, "#312933", "consolab")
    return im


def bundle():
    m = Mesh()

    def paper(x, z, y):
        return np.stack(
            [
                x,
                y
                + 0.19 * (x / 7.8) ** 2
                + 0.08 * np.sin(x * 0.72 + z * 0.55)
                + 0.038 * np.cos(1.3 * z),
                z,
            ],
            -1,
        )

    for i in range(10):
        y = -i * 0.165
        a = 7.8 + rng.uniform(-0.046, 0.046)
        b = 3.31 + rng.uniform(-0.05, 0.05)
        x, z = np.meshgrid(lin(-a, a, 42), lin(-b, b, 18))
        m.grid(paper(x, z, y), "ffffff", 2)
        for side in (-1, 1):
            for h in (True, False):
                t, v = np.meshgrid(lin(-1, 1, 42), lin(y, y - 0.165, 2))
                m.grid(
                    paper(
                        t * a if h else side * a + t * 0,
                        side * b + t * 0 if h else t * b,
                        v,
                    ),
                    "e8dcb9",
                    3,
                )
    m.grid(paper(x, z, -1.65), "858471", 9)
    x, z = np.meshgrid(lin(1.2, 4.14, 12), lin(-3.42, 3.42, 25))
    m.grid(paper(x, z, 0.034), "ffffff", 4)
    for s in (-1, 1):
        x, y = np.meshgrid(x[0], lin(0.035, -1.69, 5))
        m.grid(paper(x, 3.42 * s + x * 0, y), "991c29", 7)
    return m


def sp(x, p=0.48):
    return np.sign(x) * abs(x) ** p


bronze = "d6a467"


def stitch(m, p, col="b98964"):
    for a, b in zip(p[:-1], p[1:]):
        m.pipe([a, a + 0.68 * (b - a)], 0.029, col, 9, 4)


def luggage():
    m = Mesh()
    u, t = np.meshgrid(lin(0, 2 * pi, 225), lin(0, 1, 65))

    def shell(u, t):
        x = 21 * sp(np.cos(u))
        z = 11 * sp(np.sin(u))
        f = (
            0.97
            + 0.056 * np.sin(pi * t)
            + 0.009 * np.cos(12 * u + 15 * t)
            + 0.011 * np.sin(7 * u - 14 * t)
            + 0.008 * np.cos(23 * u + 3 * t)
        )
        h = 15.3 + 4.4 * (x / 21) ** 4 - 0.16 * z + 0.38 * np.sin(u * 6)
        return np.stack([x * f, h * t, z * f], -1)

    m.grid(shell(u, t), "55262a", 0)
    edge = shell(u[-1], 1)
    m.pipe(edge, 0.29, "30151a")
    m.pipe(edge + [0, 0.21, 0], 0.094, bronze, 5)
    m.pipe(shell(u[-1], 0.91) * [1.012, 1, 1.012], 0.118, "200f16")
    m.pipe(shell(u[-1], 0.09) * [1.012, 1, 1.012], 0.19, "210e15")
    for s in [-1, 1]:
        for x in [-11, 11]:
            m.box((x, 6.9, s * 11.35), (2.8, 13.4, 0.53), "33161b", 0, 0.24)
            for k in [-1, 1]:
                y = lin(0.6, 13, 39)
                stitch(m, np.stack([x + k * 1.07 + y * 0, y, s * 11.64 + y * 0], -1))
            for y in [2, 11.7]:
                m.box((x, y, s * 11.68), (0.62, 0.62, 0.34), bronze, 5, 0.17)
            a = lin(0, 2 * pi, 48)
            m.pipe(
                np.stack(
                    [
                        x + 1.29 * sp(np.cos(a), 0.69),
                        14.1 + 1.4 * sp(np.sin(a), 0.72),
                        a * 0 + 11.7 * s,
                    ],
                    -1,
                ),
                0.23,
                bronze,
                5,
            )
        m.pipe(shell(s * pi / 2 + lin(-1.35, 1.35, 160), 1) + [0, 0.21, 0], 0.09, bronze, 5)
        a = lin(0, pi, 110)
        p = np.stack(
            [
                -11 * np.cos(a),
                15.45 + (-11 if s == 1 else 15) * np.sin(a),
                s * (11.7 + 1.85 * np.sin(a) ** 0.6),
            ],
            -1,
        )
        m.pipe(p, 0.76, "32141b", 0, 18)
        stitch(m, p + [0, 0.32, s * 0.69])
    for s in [-1, 1]:
        a = lin(0, 2 * pi, 70)
        m.pipe(
            np.stack(
                [
                    s * 21.59 + 0 * a,
                    13.3 + 1.6 * sp(np.sin(a), 0.75),
                    1.55 * sp(np.cos(a), 0.77),
                ],
                -1,
            ),
            0.24,
            bronze,
            5,
        )
        m.box((s * 21.45, 9.43, 0), (0.68, 6.1, 2.52), "32141b", 0, 0.32)
        m.box((s * 21.83, 8.5, 0), (0.27, 0.58, 0.58), bronze, 5, 0.13)
        for k in [-1, 1]:
            y = lin(6.9, 11.91, 17)
            stitch(m, np.stack([s * 21.8 + 0 * y, y, k * 0.92 + 0 * y], -1))
            p = shell((0.68 * k + (pi if s < 0 else 0)) + 0 * y, lin(0.1, 0.93, 17)) * [
                1.008,
                1,
                1.008,
            ]
            m.pipe(p, 0.148, "291119")
            stitch(m, p * [1.008, 1, 1.008])
    m.box((0, 10.26, 11.62), (6.1, 2.38, 0.35), "291117", 0, 0.17)
    m.box((0, 10.26, 11.83), (5.24, 1.9, 0.13), bronze, 5, 0.065)
    m.box((0, 10.26, 11.91), (4.89, 1.56, 0.07), "32191b")
    for x in [-0.53, 0.53]:
        m.loc = pose(x, 10.26, 12, rz=0.785)
        m.box((0, 0, 0), (0.86, 0.86, 0.12), bronze, 5, 0.05)
    return m


def sedan():
    m = Mesh()
    for x in [-57, -3, 51]:
        m.loc = pose(x, 0, -24, rx=-0.235)
        m.box((0, 21, -4), (53, 53, 10), "1b2028", 1, 4.8)
        m.box((0, 22, 1), (37, 44, 4), "252632", 6, 1.94)
        for s in [-1, 1]:
            m.box((s * 21.6, 21, 2), (10, 48, 13), "232531", 1, 4.95)
            m.pipe([(s * 18, 2, 6.2), (s * 18, 41, 6.2)], 0.133, "9f6744", 1)
            m.box((s * 8, 48, 0), (1.2, 8, 1.2), bronze, 5, 0.5)
        m.box((0, 55, 1), (32, 16, 15), "20212a", 1, 6)
        m.loc = pose(x, 0, 0)
        m.box((0, -5, 1), (53.8, 10, 53), "222530", 1, 4.1)
        for s in [-1, 1]:
            m.pipe([(s * 20, 0, -17), (s * 20, 0, 23)], 0.12, "886753", 1)
        m.box((25, 2, 5), (3, 4, 6), "17161b", 1, 0.98)
        m.box((25, 4, 5), (2.53, 0.31, 4), "af0e24", 9, 0.12)
    m.loc = pose()
    m.plane((0, 43, -56), (190, 0, 0), (0, 100, 0), "ffffff", 10)
    m.box((35, 8, 14), (6, 58, 107), "161a21", 1, 2.8)
    for h in [24, 34]:
        m.pipe([(31.92, h, -36), (31.92, h, 68)], 0.25, bronze, 5)
    m.plane((37, 67, 13), (0, 0, 135), (0, 63, 0), "ffffff", 10)
    # Near front seat at frame edge
    m.loc = pose(-97, 0, 46, rx=-0.13)
    m.box((0, 15, 0), (40, 62, 12), "10141b", 1, 5)
    m.box((0, 53, 0), (31, 19, 15), "131820", 1, 6)
    return m


SH = """
uniform sampler2D band;
uniform float focus;
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(v,n)<0.)n=-n;
 vec3 ice=vec3(.29,.64,1.),gold=vec3(1.,.51,.155),red=vec3(1.,.042,.065);
 float h=P.x+.49*P.y+.54*P.z;
 float b=style<.5?g((h-23.+time*17.)/4.):g((mod(h-time*74.+26.,63.)-31.)/9.);
 float rx=g((h+18.-time*22.)/12.);
 float grain=noise(floor(uv*vec2(2100.,1220.)))-.5;
 float ao=1.;
 if(K==6){
   vec2 q=vec2(P.x*.13+P.y*.089,P.x*.13-P.y*.089);
   vec2 d=fract(q+.5)-.5;
   vec2 l=exp(-d*d*280.);
   n=normalize(n+vec3(dot(d,l),dot(d,l*vec2(1,-1)),0.)*12.);
   ao*=1.-.53*max(l.x,l.y);
   ao+=.23*step(.5,fract(P.y*2.7))*g((min(abs(d.x),abs(d.y))-.032)*110.);
   ao*=1.-.36*step(.88,length(fract(P.xy*3.)-.5)*2.);
 }
 n=normalize(n+vec3(grain,noise(uv*1803.)-.5,0.)*.095);
 vec3 r=reflect(-v,n);
 float rim=pow(1.-sat(dot(n,v)),3.);
 float cold=sat(dot(n,normalize(vec3(-.72,.6,-.6))));
 float hot=sat(dot(n,normalize(vec3(.8,.65,.34))));
 float spec=g((r.x-.53+.27*sin(time*4.))*4.)*g((r.y-.53)*2.1);
 float sil=g((r.x+.58)*3.3)*g((r.y-.49)*2.);
 vec3 c=C*(.29+ice*(.34+cold)+gold*(.24+1.07*b)*hot);
 c+=ice*(.018+.28*rim+.26*sil+cold*cold*.13);
 c+=gold*((.17+.87*b)*spec+(.034+.25*b)*rim+.25*b*hot);
 c+=red*rx*(rim*.85+.18*sil+.09);
 c*=1.+grain*.24;
 if(K==1||K==6){
   vec2 shift=vec2(1.8,2.4)*smoothstep(.83,1.03,time);
   vec2 edge=max(vec2(0.),abs(P.xz+shift)-vec2(18.,8.));
   ao*=1.-.97*g(length(edge)/8.)*g(P.y/11.);
   c*=.92;
 }
 if(K==0||K==5)ao*=.4+.6*smoothstep(-1.,8.,P.y);
 if(K==5)c=C*(.2+.65*abs(r.y)+2.5*spec+2.*sil+b*.65)+ice*rim;
 if(K==2||K==3||K==4||K==7){
    vec3 a=C;
    if(K==2)a=texture(ink,uv).rgb;
    if(K==4)a=texture(band,uv).rgb;
    if(K==3)a*=.72+.18*cos(uv.y*50.265)*exp(-9.*fwidth(uv.y))+.09*sin(uv.y*6.28)-.13*g(uv.y*13.);
    if(K==7)a=mix(C,vec3(.91,.82,.67),step(.12,uv.x)*step(uv.x,.88));
    float lit=.65+.35*abs(n.y);
    float fibre=noise(uv*vec2(3504.,1822.))-.5;
    c=pow(a,vec3(1.33))*(vec3(.61,.84,.93)+gold*(.18+1.24*b)+.18*ice*cold)*lit;
    c+=grain*.045+fibre*.083+spec*.065;
    ao*=.31+.69*smoothstep(12.,17.3,P.y);
    ao*=1.-.55*smoothstep(15.,20.,abs(P.x));
    vec2 delta=mat2(.978,.208,-.208,.978)*P.xz;
    float dist=length(max(abs(delta)-vec2(7.7,3.3),vec2(0.)));
    ao*=1.-.68*g(dist/.96)*(1.-smoothstep(17.25,18.05,P.y))*smoothstep(3.2,3.56,max(abs(delta.y),abs(delta.x)-4.5));
    if(K==2)ao*=1.-.55*g((uv.x-.574)*85.);
 }
 if(K==10){
    vec2 p=vec2(P.x+.76*P.z,P.y);
    vec2 q=p*.62;
    vec2 d=fract(q)-.5;
    float rain=g(length((d-.14)*vec2(7.,13.)))*step(.68,noise(floor(q)));
    c=ice*.085;
    for(int i=1;i<=3;i++){
      float j=float(i);
      vec2 a=(p+vec2(time*j*36.,5.*j))/vec2(11.,9.);
      float f=noise(floor(a));a+=.46*(vec2(f,fract(f*26.))-.5);
      float m=length((fract(a)-.5)*vec2(.62,1.));
      c+=(f>.8?gold:(f>.72?red:ice))*(1.-smoothstep(.045,.15,m))*step(.5,f)*1.8;
    }
    c+=rain*.5;
 }
 pix=vec4(c*ao,abs(1.-focus*gl_FragCoord.w)*(style<.5?49.:19.));
}"""
lens.POST = """#version 330
uniform sampler2D screen;
uniform float time,glow;
in vec2 uv;out vec4 pix;
void main(){
 vec4 raw=textureLod(screen,uv,0.);
 float l=clamp(log2(max(1.,raw.a*glow)),0.,5.);
 vec3 c=textureLod(screen,uv,l).rgb;
 vec2 stepv=exp2(l)*.83/vec2(textureSize(screen,0));
 for(int i=0;i<8;i++){
   float t=float(i)*.7854;
   c+=textureLod(screen,uv+stepv*vec2(cos(t),sin(t)),l).rgb;
 }
 c=mix(raw.rgb,c/9.,smoothstep(.05,1.,l));
 for(int i=2;i<=5;i++)c+=.14*max(vec3(0.),textureLod(screen,uv,float(i)).rgb-.58);
 vec2 d=uv-.5;
 c=max(vec3(.0),c*(1.28-1.11*dot(d,d))-.025);
 c=c/(.97+.54*c);
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy+time,vec2(.06711056,.00583715))));
 pix=vec4(c+vec3(.009,.014,.028)+.031*(grain-.5),1.);
}"""


def stage(w):
    create = gl.create_standalone_context
    try:
        if os.name == "nt":
            gl.create_standalone_context = lambda **kwargs: create()
        g = Stage(SH, w, 4 if w == 1080 else 0)
    finally:
        gl.create_standalone_context = create
    g.tex(0, note())
    g.tex(1, wrap())
    g.p["band"].value = 1
    g.store("car", sedan())
    g.store("leather", luggage())
    g.store("paper", bundle())
    return g


def frame(g, i):
    macro = i < 105
    t = (i - (63 if macro else 105)) / 30
    u = t * 30 / (41 if macro else 63)
    j = S(t, 0.83, 1.03)
    kick = j - S(t, 1.03, 1.42)
    if macro:
        cam = track(
            (0, 5, 25.9, 10, 2.4, 18.42, 0.65, 40, -21),
            (0.49, 0.6, 27.7, 8.5, 0.35, 18.45, 0, 40, -9),
            (1, -7, 31, 9, -2.1, 18.45, 0, 46, 9),
        )(u)
    else:
        cam = track(
            (0, -63, 38, 43, -5, 18, 2, 61, 7),
            (0.44, -32, 42, 59, -1, 16, 1, 61, 1),
            (1, 19, 47, 55, 2, 15, -1, 61, -6),
        )(u)
        cam += A(
            [
                kick * 3,
                0.13 * sin(21 * t),
                -kick * 4,
                kick * 2,
                kick * 1.6,
                0,
                0,
                kick * 4,
            ]
        )
    g.look(t, cam, 0 if macro else 1)
    g.p["focus"].value = float(
        np.linalg.norm(cam[:3] - cam[3:6]) + (-0.98 + 1.1 * S(u, 0.0, 0.32) if macro else -1)
    )
    g.textures[1].use(1)
    g.textures[0].use(0)
    g.draw("car")
    base = pose() if macro else pose(-1.8 * j, 0.12, -2.4 * j, ry=0.08 * j, rz=0.022 * kick)
    g.draw("leather", base)
    for x in [-8.1, 8.1]:
        for z in [-6.83, 0, 6.83]:
            for k in range(3):
                g.draw(
                    "paper",
                    base
                    @ pose(
                        x + 0.27 * sin(x + z + k),
                        16.57 - 1.68 * k + 0.37 * cos(z + x),
                        z,
                        ry=0.036 * sin(x + z + k),
                    ),
                )
    g.draw("paper", base @ pose(-0.42 * j, 18.48, -0.54 * kick, ry=0.21, rz=-0.045))
    return g.finish(g.w / 1080)


if __name__ == "__main__":
    g = stage(1080)
    for i in range(63, 169):
        if not cv2.imwrite(str(cache / f"cash{i}.jpg"), frame(g, i), [1, 98]):
            raise OSError(i)
