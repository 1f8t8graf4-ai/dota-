"""Small indexed-mesh stage. Right-handed coordinates, metres, Y up."""

import numpy as np, cv2, moderngl as gl, os
from math import *
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import CubicSpline
from functools import lru_cache

cv2.setNumThreads(1)
A = np.asarray


def norm(x):
    return x / (np.linalg.norm(x, axis=-1, keepdims=True) + 1e-12)


def sat(x):
    return min(1, max(x, 0))


def s(x, a=0, b=1):
    t = sat((x - a) / (b - a))
    return t * t * (3 - 2 * t)


def damp(t, f=13):
    return sin(t * f) * exp(-t * 4) if t > 0 else 0


def R(a=0, b=0, c=0):
    i, j = cos(a), sin(a)
    k, l = cos(b), sin(b)
    u, v = cos(c), sin(c)
    return (
        A([[u, -v, 0], [v, u, 0], [0, 0, 1]])
        @ A([[k, 0, l], [0, 1, 0], [-l, 0, k]])
        @ A([[1, 0, 0], [0, i, -j], [0, j, i]])
    )


def tr(p=(0, 0, 0), rot=(0, 0, 0), scale=1):
    m = np.eye(4)
    m[:3, :3] = R(*rot) * scale
    m[:3, 3] = p
    return m


def view(e, t):
    z = norm(A(e) - t)
    x = norm(np.cross([0, 1, 0], z))
    y = np.cross(z, x)
    m = np.eye(4)
    m[:3, :3] = [x, y, z]
    m[:3, 3] = -m[:3, :3] @ e
    return m


def perspective(fov, aspect=0.5625, near=0.025, far=220):
    f = 1 / tan(radians(fov / 2))
    q = (far + near) / (near - far)
    return A(
        [
            [f / aspect, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, q, near * (q - 1)],
            [0, 0, -1, 0.0],
        ]
    )


def col(hex):
    return A(list(bytes.fromhex(hex))) / 255.0


def signed(x, n):
    return np.sign(x) * np.abs(x) ** n


def normalgrid(x):
    n = norm(np.cross(np.gradient(x, axis=1), np.gradient(x, axis=0)))
    for a in range(2):
        u = n.swapaxes(0, a)
        if np.max(abs(x.take(0, a) - x.take(-1, a))) < 1e-5:
            u[0] = u[-1] = norm(u[0] + u[-1])
    return n


@lru_cache(None)
def quads(h, w):
    q = np.arange(w * h).reshape(h, w)[:-1, :-1].ravel()
    return (q[:, None] + [0, 1, w + 1, 0, w + 1, w]).ravel()


class Mesh:
    def __init__(self):
        self.verts = []
        self.idx = []
        self.count = 0
        self.m = np.eye(4)

    def grid(self, x, c, kind=0, n=None, uv=None):
        x = A(x)
        h, w, _ = x.shape
        if n is None:
            n = normalgrid(x)
        if uv is None:
            uv = np.zeros((h, w, 2))
        cc = col(c) if isinstance(c, str) else c
        z = np.empty((h, w, 12), np.float32)
        z[:, :, :3] = x @ self.m[:3, :3].T + self.m[:3, 3]
        z[:, :, 3:6] = n @ self.m[:3, :3].T
        z[:, :, 6:9] = cc
        z[:, :, 9] = kind
        z[:, :, 10:] = uv
        self.verts.append(z.reshape(-1, 12))
        self.idx.append(quads(h, w) + self.count)
        self.count += h * w

    def box(self, p, size, c, k=0, r=0, rot=None):
        x = A(size) * 0.5
        r = min(r, min(x) * 0.999)
        corners = A([[-1, -1], [1, -1], [-1, 1], [1, 1]])
        a = np.zeros((6, 2 if not r else 6, 2 if not r else 6, 3))
        for j in range(3):
            u, v = (j + 1) % 3, (j + 2) % 3

            def axis(i):
                d = x[i]
                return (
                    [-d, -d + 0.55 * r, -d + r, d - r, d - 0.55 * r, d]
                    if r
                    else [-d, d]
                )

            for i in range(2):
                b = a[2 * j + i]
                b[:, :, j] = (2 * i - 1) * x[j]
                b[:, :, u] = axis(u)
                b[:, :, v] = np.array(axis(v))[:, None]
        if r:
            b = np.clip(a, -x + r, x - r)
            n = norm(a - b)
            a = b + n * r
        else:
            n = np.broadcast_to(
                np.repeat(np.eye(3), 2, 0)[:, None, None, :]
                * np.tile([-1, 1], 3)[:, None, None, None],
                a.shape,
            )
        if rot is not None:
            a = a @ rot.T
            n = n @ rot.T
        for b, d in zip(a, n):
            self.grid(b + p, c, k, d)

    def tube(self, pts, r, c, k=0, n=8, steps=0, flat=None):
        a = A(pts)
        if steps:
            a = CubicSpline(np.linspace(0, 1, len(a)), a)(np.linspace(0, 1, steps))
        d = norm(np.gradient(a, axis=0))
        ref = np.eye(3)[np.argmin(np.max(abs(d), axis=0))]
        if flat is not None:
            ref = A(flat[0])
        u = norm(np.cross(d, ref))
        v = np.cross(u, d)
        t = np.linspace(0, 2 * pi, n + 1)[None, :, None]
        nn = u[:, None] * np.cos(t) + v[:, None] * np.sin(t) * (flat[1] if flat else 1)
        self.grid(a[:, None] + nn * A(r).reshape(-1, 1, 1), c, k, None if flat else nn)

    def panel(self, p, u, v, c, k, tex):
        p, u, v = map(A, (p, u, v))
        x, y = tex % 4, tex // 4
        xy = A([[[-1, -1], [1, -1]], [[-1, 1], [1, 1]]])
        self.grid(
            p + xy[:, :, 0, None] * u / 2 + xy[:, :, 1, None] * v / 2,
            c,
            k,
            uv=(xy * [0.498, -0.498] + [x + 0.5, y + 0.5]) / 4,
        )

    def arrays(self):
        return np.concatenate(self.verts), np.concatenate(self.idx).astype("u4")


vs = """#version 330
uniform mat4 vp,model,sp;
in vec3 pos,nor,color;
in float kind;
in vec2 uv;
out vec3 P,N,C,Q;
out vec4 S;
out vec2 UV;
flat out int K;
void main(){
 P=(model*vec4(pos,1)).xyz;N=mat3(model)*nor;C=color;K=int(kind);Q=pos;UV=uv;
 S=sp*vec4(P,1);gl_Position=vp*vec4(P,1);
}"""
fs = """#version 330
in vec3 P,N,C,Q;
in vec4 S;
in vec2 UV;
flat in int K;
uniform sampler2DShadow shadow;
uniform sampler2D noiseMap,atlas;
uniform vec3 eye,key,light,tint,fill,air;
uniform float time,haze;
uniform int mode;
out vec4 frag;
void main(){
 vec3 n=normalize(N),v=normalize(eye-P),l=normalize(key-P);
 if(dot(v,n)<0.)n=-n;
 float dist=length(P-eye),nv=max(0.,dot(n,v)),f=pow(1.-nv,3.);
 vec3 sc=S.xyz/S.w*.5+.5;
 float sh=1.;
 if(S.w>0. && all(lessThan(abs(sc-.5),vec3(.497)))){
 sc.z-=.00065+.0007*(1.-abs(dot(n,l)));
 vec2 a=vec2(.00052,0);
 sh=.25*(texture(shadow,sc+a.xyx)+texture(shadow,sc-a.xyx)+texture(shadow,sc+a.yxx)+texture(shadow,sc-a.yxx));
 }
 vec2 tx=Q.xy+Q.z*vec2(.42,.91);
 vec3 grain=texture(noiseMap,tx*1.65).rgb-.5;
 float cloud=texture(noiseMap,tx*.16).g-.5;
 vec3 base=C;
 if(UV.x>0.)base*=texture(atlas,UV).rgb;
 float spec=.075,hard=18.,rim=.13;
 if(K==1){base*=1.+grain.r*.36+cloud*.3;n=normalize(n+grain*.115);spec=.105;hard=32.;rim=.23;}
 if(K==2){base*=1.+grain.r*.48+grain.g*.22+cloud*.19;n=normalize(n+grain*.09);spec=.052;hard=13.;rim=.20;}
 if(K==3){spec=.59;hard=90.;rim=.43;}
 if(K==4){base*=1.+grain.r*.16;spec=.016;rim=.045;}
 if(K==5){spec=.6;hard=80.;rim=.24;}
 if(K==6){base*=.94+grain.g*.23+cloud*.23+grain.r*.31;spec=.026;rim=.07;}
 if(K==7){spec=.16;hard=38.;rim=.11;}
 if(K==8){base*=1.+grain.r*.18+cloud*.19;spec=.028;rim=.045;}
 float d=max(0.,dot(n,l)),g=pow(max(0.,dot(n,normalize(l+v))),hard);
 float fall=1./(1.+.32*pow(length(key-P),2.));
 vec3 lit=light*sh*fall;
 vec3 c=base*(tint*(.62+.38*n.y)+lit*d+fill*max(0.,dot(n,normalize(vec3(-.75,.65,-.45)))));
 c+=spec*g*lit+rim*f*fill*(.65+.35*n.y);
 if(K==3||K==5||K==7){
 vec3 r=reflect(-v,n);
 float h=pow(max(0.,1.-abs(r.y-.32)),9.);
 c+=vec3(.26,.39,.56)*(.25+.75*f)*max(0.,r.y)+vec3(.93,.68,.44)*h*(.06+.32*f);
 c+=vec3(.76,.87,1.)*pow(max(0.,1.-abs(r.y-.57)),110.)*(.25+.75*f);
 }
 if(mode==1 && P.y<.15)c*=.65+.35*smoothstep(-.4,.15,P.z);
 if(mode==1)c*=1.-.49*exp(-pow(abs(P.y-.051)*28.,2.))*exp(-pow(abs(P.x)*2.65,4.));
 if(mode==2)c*=.5+.5*smoothstep(.03,1.1,P.y);
 if(mode==3)c*=.58+.42*smoothstep(.0,.6,P.y);
 if(K>=10)c=base*(float(K)-9.)*.87;
 if(K==18)c=base*(.68+.26*sin(time*4.));
 if(K==19)c=base;
 if(K==19 && mode==1 && Q.z<-.70){
 c=vec3(.06,.095,.15)+.04*sin(Q.x*5.+time);
 for(int i=1;i<=29;i++){
 float a=float(i);vec2 pt=vec2(fract(sin(a*32.)*176.+time*.045)*1.8-.9,.635+fract(sin(a*183.)*323.)*.22);
 if(i<=2)pt=vec2(.17*a-.32+.04*time,.741);
 float z=length(pt-Q.xy);vec3 tc=i<3?vec3(.9,.95,1.):(i%3==0?vec3(.52,.14,.08):vec3(.33,.25,.135));
 float r=i<3?.021:.007+.017*fract(sin(a*18.)*3.);
 c+=tc*(.47*(1.-smoothstep(.42*r,r,z))+.36*exp(-z*22.));
 }
 }
 if(mode==1 && P.y<.3 && Q.z<-.05 && P.z<-.2)c*=.65;
 if(mode==1 && P.y<.051 && abs(P.x)<.38)c*=.45+.55*smoothstep(.15,.26,P.z);
 c=mix(c,air,1.-exp(-dist*haze));
 frag=vec4(c,K==9 ? .25 : 1.);
}"""


class Engine:
    def __init__(self, w, h, atlas):
        ctx = self.ctx = gl.create_context(standalone=True, backend="egl")
        self.p = ctx.program(vertex_shader=vs, fragment_shader=fs)
        self.s = ctx.program(
            vertex_shader="#version 330\nuniform mat4 m;in vec3 pos;void main(){gl_Position=m*vec4(pos,1);}",
            fragment_shader="#version 330\nvoid main(){}",
        )
        self.depth = ctx.depth_texture((1536, 1536))
        self.depth.repeat_x = False
        self.depth.repeat_y = False
        self.sh = ctx.framebuffer(depth_attachment=self.depth)
        self.fb = ctx.simple_framebuffer((w, h))
        self.w = w
        self.h = h
        self.geo = {}
        rng = np.random.default_rng(42)
        a = rng.integers(0, 256, (512, 512, 3), dtype="uint8")
        a[:, :, 1] = cv2.resize(
            rng.integers(0, 256, (90, 90), dtype="uint8"),
            (512, 512),
            interpolation=cv2.INTER_CUBIC,
        )
        self.noise = ctx.texture((512, 512), 3, a.tobytes())
        self.atlas = ctx.texture(atlas.size, 3, atlas.tobytes())
        for i, t in enumerate((self.depth, self.noise, self.atlas)):
            if i:
                t.build_mipmaps()
                t.anisotropy = 4
            t.use(i)
        for i, k in enumerate(["shadow", "noiseMap", "atlas"]):
            self.p[k] = i
        ctx.enable(gl.DEPTH_TEST)

    def add(self, key, m):
        a, b = m.arrays()
        v = self.ctx.buffer(a)
        i = self.ctx.buffer(b)
        self.geo[key] = (
            self.ctx.vertex_array(
                self.p, [(v, "3f 3f 3f f 2f", "pos", "nor", "color", "kind", "uv")], i
            ),
            self.ctx.vertex_array(self.s, [(v, "3f 36x", "pos")], i),
            v,
            i,
        )

    def draw(
        self,
        parts,
        eye,
        target,
        fov,
        key,
        light,
        fill,
        tint,
        time=0,
        mode=0,
        air=(0.05, 0.08, 0.13),
        haze=0.01,
        focus=(0, 0, 0),
        cone=76,
        roll=0,
    ):
        vp = (
            perspective(fov, self.w / self.h) @ tr(rot=(0, 0, roll)) @ view(eye, target)
        )
        self.vp = vp
        sp = perspective(cone, 1, 0.22, 65) @ view(key, focus)
        self.sh.use()
        self.sh.clear()
        for name, m in parts.items():
            self.s["m"].write((sp @ m).T.astype("f").tobytes())
            self.geo[name][1].render()
        self.fb.use()
        self.fb.clear(*air)
        for name in [
            "eye",
            "key",
            "light",
            "fill",
            "tint",
            "time",
            "mode",
            "air",
            "haze",
        ]:
            if name in self.p:
                self.p[name].value = locals()[name]
        for name in ["vp", "sp"]:
            self.p[name].write(locals()[name].T.astype("f").tobytes())
        for name, m in parts.items():
            self.p["model"].write(m.T.astype("f").tobytes())
            self.geo[name][0].render()
        out = np.frombuffer(self.fb.read(components=4, alignment=1), np.uint8).reshape(
            self.h, self.w, 4
        )[::-1]
        self.road = out[:, :, 3] < 100
        return out[:, :, :3].copy()

    def project(self, pts):
        b = A(pts) @ self.vp[:, :3].T + self.vp[:, 3]
        return (b[..., :2] / b[..., 3:] * [1, -1] + 1) * [self.w / 2, self.h / 2]
