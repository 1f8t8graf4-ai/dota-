"""Centimetres, Y up. Batched meshes, orthographic key shadows and a depth-aware finishing pass."""

import moderngl as gl, numpy as np, cv2, os, random
from math import *
from functools import lru_cache as memo
from contextlib import contextmanager

cv2.setNumThreads(1)
W = int(os.environ.get("WIDTH", 720))
H = round(W * 16 / 9)
ctx = gl.create_standalone_context()
A = np.array


def norm(x):
    return x / max(1e-8, np.linalg.norm(x))


def xyz(x, y, z):
    return A([x, y, z], float)


def ease(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def view(p, t, up=(0, 1, 0)):
    z = norm(A(p) - t)
    x = norm(np.cross(up, z))
    y = np.cross(z, x)
    v = np.eye(4)
    v[:3, :3] = [x, y, z]
    v[:3, 3] = -v[:3, :3] @ p
    return v


def transform(x=0, y=0, z=0, a=0, b=0, d=0):
    a, b, d = map(radians, (a, b, d))
    c, s = cos(a), sin(a)
    f, g = cos(b), sin(b)
    h, j = cos(d), sin(d)
    return A(
        [
            [c * h + s * g * j, -c * j + s * g * h, s * f, x],
            [f * j, f * h, -g, y],
            [-s * h + c * g * j, s * j + c * g * h, c * f, z],
            [0, 0, 0, 1.0],
        ]
    )


stack = [np.eye(4)]


@contextmanager
def at(*args, **kw):
    stack.append(stack[-1] @ transform(*args, **kw))
    try:
        yield
    finally:
        stack.pop()


def cam(p, t, f=42, light=(0.65, 0.95, 0.6), span=470):
    global vp, lp, eye, ld, focal
    eye = p
    ld = norm(A(light))
    focal = 1 / tan(radians(f * 0.5))
    vp = A(
        [[focal * H / W, 0, 0, 0], [0, focal, 0, 0], [0, 0, -1.0001, -4], [0, 0, -1, 0]]
    ) @ view(p, t)
    lp = np.diag([2 / span, 2 / span, -0.4 / span, 1]) @ view(t + ld * 0.01, t)


def mesh(grid):
    a = A(grid, "f")
    v = [a[:-1, :-1], a[:-1, 1:], a[1:, :-1], a[1:, :-1], a[:-1, 1:], a[1:, 1:]]
    return np.stack(v, axis=2).reshape(-1, 8)


@memo(None)
def geom(k):
    if k[0] == "box":
        r = A(k[1:])
        grids = []
        flat = r[0] == -1
        if flat:
            r = np.zeros(3)
        for axis in ([2] if flat else range(3)):
            i = (axis + 1) % 3
            j = (axis + 2) % 3
            if axis == 2:
                i, j = 0, 1

            def coords(i):
                t = r[i]
                return (
                    [-1, -1 + t * 0.48, -1 + t, 1 - t, 1 - t * 0.48, 1]
                    if t
                    else [-1, 1]
                )

            for sign in ([1] if flat else [-1, 1]):
                grid = []
                for b in coords(j):
                    row = []
                    for a in coords(i):
                        p = np.zeros(3)
                        p[axis] = sign
                        p[i] = a
                        p[j] = b
                        q = p.clip(r - 1, 1 - r)
                        n = norm((p - q) / np.maximum(0.00001, r))
                        if not r[0]:
                            n[axis] = sign
                        row.append([*(q + n * r), *n, (a + 1) * 0.5, (1 - b) * 0.5])
                    grid.append(row)
                grids.append(mesh(grid))
        data = np.vstack(grids)
    else:
        _, rings, N = k
        grid = []
        for i, (y, r) in enumerate(rings):
            y1, r1 = rings[max(i - 1, 0)]
            y2, r2 = rings[min(i + 1, len(rings) - 1)]
            l = hypot(y2 - y1, r2 - r1) or 1
            row = []
            for j in range(N + 1):
                a = (j / N - 0.5) * 2 * pi
                row.append(
                    [
                        r * sin(a),
                        y,
                        r * cos(a),
                        sin(a) * (y2 - y1) / l,
                        (r1 - r2) / l,
                        cos(a) * (y2 - y1) / l,
                        j / N,
                        0.5 - 0.5 * y,
                    ]
                )
            grid.append(row)
        data = mesh(grid)
    return ctx.buffer(data.astype("f").tobytes()), len(data)


cylinder = ((-1, 0), (-1, 0.965), (-0.98, 1), (0.98, 1), (1, 0.965), (1, 0))
sphere = tuple((sin(i * pi / 14), cos(i * pi / 14)) for i in range(-7, 8))
squircle = (
    (-1, 0),
    (-0.99, 0.53),
    (-0.93, 0.79),
    (-0.82, 0.925),
    (-0.65, 0.987),
    (-0.4, 1),
    (0.45, 1),
    (0.7, 0.967),
    (0.85, 0.89),
    (0.96, 0.68),
    (1, 0),
)


@memo(None)
def rgb(c):
    return tuple(q / 255 for q in bytes.fromhex(c))


groups = {}


def put(k, x, y, z, w, h, d, c, m, tex=None, M=None):
    v = stack[-1]
    if M is not None:
        v = v @ M
    p = v[:3, :3]
    b = p @ (x, y, z) + v[:3, 3]
    groups.setdefault((k, tex), []).append(
        (*p[:, 0] * w * 0.5, *p[:, 1] * h * 0.5, *p[:, 2] * d * 0.5, *b, *rgb(c), m)
    )


def box(x, y, z, w, h, d, c, m=0, r=0, tex=None):
    t = min(r * 2, min(w, h, d) * 0.98)
    k = ("box", *(round(t / q, 4) for q in (w, h, d))) if r else ("box", 0, 0, 0)
    if tex is not None:
        k = ("box", -1, 0, 0)
    put(k, x, y, z, w, h, d, c, m, tex)


def ball(x, y, z, w, h, d, c, m=0, shape=sphere, n=20, tex=None):
    put(("lathe", shape, n), x, y, z, w, h, d, c, m, tex)


def tube(p, q, r, c, m=0, shape=cylinder, n=12):
    y = A(q) - p
    h = np.linalg.norm(y)
    if h < 0.0001:
        return
    y = y / h
    x = norm(np.cross(y, (0, 0, 1) if abs(y[2]) < 0.95 else (1, 0, 0)))
    M = np.eye(4)
    M[:3, :3] = A([x, y, np.cross(x, y)]).T
    M[:3, 3] = (A(p) + q) * 0.5
    put(("lathe", shape, n), 0, 0, 0, 2 * r, h, 2 * r, c, m, None, M)


VS = """#version 330
in vec3 P,N,X,Y,Z,T;
in vec2 UV;in vec4 C;
out vec3 p,n,loc;out vec2 uv;out vec4 col;
uniform mat4 vp;
void main(){
p=mat3(X,Y,Z)*P+T; loc=P*vec3(length(X),length(Y),length(Z));
n=normalize(X*N.x/dot(X,X)+Y*N.y/dot(Y,Y)+Z*N.z/dot(Z,Z));
uv=UV;col=C;gl_Position=vp*vec4(p,1);}
"""
FS = """#version 330
in vec3 p,n,loc;in vec2 uv;in vec4 col;
out vec4 outC;uniform vec3 eye,ld,sun,sky,fog;uniform int ink,has;
uniform sampler2DShadow depth;uniform sampler2D tex,grain;
uniform mat4 lp;uniform float haze;
float noise(vec2 v){return texture(grain,v/256.).r-.5;}
void main(){
 vec3 N=normalize(n),V=normalize(eye-p),c=col.rgb;
 int m=int(col.a+.1);if(has==1){vec4 t=texture(tex,uv);if(t.a<.45)discard;c*=t.rgb;}
 if(m==6){outC=vec4(c,1);return;}
 vec3 a=(lp*vec4(p+N*.16,1)).xyz*.5+.5;
 float sh=1.;
 if(max(abs(a.x-.5),abs(a.y-.5))<.496 && a.z>0. && a.z<1.){
 sh=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)sh+=texture(depth,a+vec3(vec2(i,j)/2048.,-.00022))/9.;
 }
 vec2 v=loc.xy+loc.z*vec2(.45,.94);
 float r=noise(v*6.);
 float spec=.035;float power=23.;
 if(m==1){
 float wav=noise(v*vec2(.027,.13))*.55;
 float wood=noise(vec2(v.x*.14,v.y*3.+wav))+noise(vec2(v.x*.061,v.y*.82))*.7;
 c*=1.+wood*(ink==1?.11:.36)+r*.045;spec=.13;power=62.;
 }else if(m==2){spec=.72;power=94.;c*=.75+.28*sin(dot(reflect(-V,N),vec3(3,8,2)))+.10*noise(v*vec2(.4,12.));}
 else if(m==3){spec=.023;c*=1.+.16*r+.07*sin(55.*(v.x+v.y))/(1.+length(fwidth(v))*4.);}
 else if(m==5){spec=.148;power=41.;c*=1.+r*.16;N=normalize(N+r*.046);}
 else if(m==7){c*=1.+noise(vec2(uv.x*1250.+sin(uv.y*5.)*3.,uv.y*2.))*.28;spec=.11;}
 else if(m==8){c*=1.+r*.048;spec=.006;}
 float d=dot(N,ld),rim=pow(1.-clamp(dot(N,V),0.,1.),3.);
 float ao=.8+.2*N.y;
 vec3 diffuse=sky*(.68+.26*N.y)+sun*(max(.0,d)*.73+.12)*(.1+.90*sh);
 float sp=pow(max(0.,dot(normalize(ld+V),N)),power)*spec*sh;
 vec3 lit=c*diffuse+sun*sp+rim*(.1+.31*spec)*sky;
 if(ink==0 && haze==3000. && m!=8){
 float warm=pow(max(0.,dot(N,normalize(vec3(.94,.35,-.67)))),2.);
 lit+=warm*vec3(.39,.21,.08)+pow(max(0.,dot(N,normalize(vec3(-.84,.24,-.57)))),3.)*vec3(.12,.22,.38);
 if(m==3)lit+=c*.06*noise(v*vec2(.31,9.));
 }
 if(ink==0 && haze==3400.){
 vec3 l=vec3(sign(p.x)*298.-p.x,155.-p.y,145.-mod(p.z+363.,291.));
 lit+=vec3(1.,.51,.19)*(.32+c)*clamp(dot(N,normalize(l)),0.,1.)/(1.+dot(l,l)/15054.);
 lit+=vec3(.09,.12,.17)*max(0.,-N.x)*(.4+.4*cos(p.z*.016));
 }
 if(ink==0 && haze==11000. && p.y<1.){
 float beam=pow(.5+.5*cos(p.x*.021-.1+noise(vec2(p.x*.012,p.z*.12))*.65),7.);
 lit+=beam*vec3(.13,.21,.33)+vec3(.5,.12,.07)*smoothstep(600.,0.,abs(p.z-90.))*exp(-abs(abs(p.x)-66.)*.038);
 }
 if(ink==1)lit=c*(vec3(.80,.84,.9)+vec3(.24,.22,.11)*smoothstep(.0,.06,d)*(.38+.62*step(.5,sh)))+.26*sp+.04*rim;
 if(m==8)lit=c*(.81+.16*sh)+.02*sp;
 if(m==4)lit=c*(ink==1?1.06:1.75);
 outC=vec4(mix(lit,fog,smoothstep(.22,1.,length(p-eye)/haze)),1);
}"""
POST = """#version 330
in vec2 uv;out vec4 O;uniform sampler2D im,dep,glow;uniform float focal;uniform int ink;
float z(vec2 p){return 2./(1.00005-texture(dep,p).x);}
void main(){
 vec2 d=1./vec2(textureSize(im,0));float h=z(uv),occ=0.,edge=0.; vec3 c=texture(im,uv).rgb;
 for(int i=0;i<8;i++){
 vec2 u=vec2(cos(.7854*i),sin(.7854*i))*d;
 float k=h-z(uv+u*1.1);edge=max(edge,smoothstep(.016,.038,k/h));
 for(int j=1;j<=3;j++){float b=float(j*j)*1.6;float f=h-z(uv+u*b);
 occ+=smoothstep(.001,.008,f/h)*(1.-smoothstep(.007,.105,f/h));}
 }
 vec3 b=texture(glow,uv).rgb;
 c*=1.-occ*(ink==1?.009:.022)-edge*(ink==1?.54:.17);
 c+=b*(ink==1?.03:.24);c*=1.02-(ink==1?.12:.42)*dot(uv-.5,uv-.5);
 c+=(fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)*.021;O=vec4(c,1);
}"""
prog = ctx.program(vertex_shader=VS, fragment_shader=FS)
shadow = ctx.program(vertex_shader=VS, fragment_shader="#version 330\nvoid main(){}")
quad = """#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2)*2.;gl_Position=vec4(uv*2.-1.,0,1);}"""
post = ctx.program(vertex_shader=quad, fragment_shader=POST)
bloom = ctx.program(
    vertex_shader=quad,
    fragment_shader="""#version 330
in vec2 uv;out vec4 O;uniform sampler2D im;
void main(){vec3 x=vec3(0);for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++)x+=max(texture(im,uv+vec2(i,j)*vec2(.008,.0045),1.).rgb-.75,0.);O=vec4(x*.04,1);}""",
)
sq = ctx.vertex_array(post, [])
glowq = ctx.vertex_array(bloom, [])
noise = ctx.texture(
    (256, 256),
    1,
    np.random.default_rng(552).integers(256, size=(256, 256), dtype="uint8"),
)
noise.build_mipmaps()
sh = ctx.depth_texture((2048, 2048))
sh.repeat_x = sh.repeat_y = False
sf = ctx.framebuffer(depth_attachment=sh)
dep = ctx.depth_texture((W, H))
dep.compare_func = ""
dep.repeat_x = dep.repeat_y = False
im = ctx.texture((W, H), 4, dtype="f2")
im.repeat_x = im.repeat_y = False
gf = ctx.simple_framebuffer((W // 10, H // 10))
glow = ctx.texture((W // 10, H // 10), 4)
glow.repeat_x = glow.repeat_y = False
gf = ctx.framebuffer([glow])
main = ctx.framebuffer([im], dep)
out = ctx.simple_framebuffer((W, H))
for p, names in ((prog, ["depth", "grain", "tex"]), (post, ["im", "dep", "glow"])):
    for i, name in enumerate(names):
        p[name].value = i


def render(
    ink, sun=(1, 0.86, 0.68), sky=(0.76, 0.86, 1), fog=(0.65, 0.78, 0.88), haze=3000
):
    batches = []
    for (key, tex), rows in groups.items():
        v, n = geom(key)
        b = ctx.buffer(A(rows, "f").tobytes())
        a = ctx.vertex_array(
            shadow, [(v, "3f 20x", "P"), (b, "3f 3f 3f 3f 16x /i", "X", "Y", "Z", "T")]
        )
        o = ctx.vertex_array(
            prog,
            [
                (v, "3f 3f 2f", "P", "N", "UV"),
                (b, "3f 3f 3f 3f 4f /i", "X", "Y", "Z", "T", "C"),
            ],
        )
        batches.append((b, a, o, n, len(rows), tex))
    groups.clear()
    ctx.enable(gl.DEPTH_TEST)
    sf.use()
    sf.clear(depth=1)
    shadow["vp"].write(lp.T.astype("f").tobytes())
    for _, a, _, n, k, t in batches:
        if t is None:
            a.render(vertices=n, instances=k)
    main.use()
    main.clear(*fog, 1, depth=1)
    sh.use(0)
    noise.use(1)
    for name, val in zip(
        ("eye", "ld", "sun", "sky", "fog", "haze", "ink"),
        (eye, tuple(ld), sun, sky, fog, haze, int(ink)),
    ):
        prog[name].value = val
    for name, m in [("lp", lp), ("vp", vp)]:
        prog[name].write(m.T.astype("f").tobytes())
    for b, a, o, n, k, tex in batches:
        prog["has"].value = int(tex is not None)
        if tex is not None:
            tex.use(2)
        o.render(vertices=n, instances=k)
        a.release()
        o.release()
        b.release()
    ctx.disable(gl.DEPTH_TEST)
    im.use(0)
    im.build_mipmaps(max_level=3)
    gf.use()
    glowq.render(vertices=3)
    out.use()
    dep.use(1)
    glow.use(2)
    post["ink"].value = int(ink)
    sq.render(vertices=3)
    return (
        np.frombuffer(out.read(components=3, alignment=1), np.uint8)
        .reshape(H, W, 3)[::-1, :, ::-1]
        .copy()
    )
