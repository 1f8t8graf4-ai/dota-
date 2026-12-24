"""Small 3D set builder. Y is up, the camera looks towards negative Z."""

from pathlib import Path
import math, os, random, functools
import numpy as np, cv2, moderngl as gl
from math import sin, cos, pi, sqrt
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
fontpath = root.parents[3] / "tools/tt_demo_fonts/Montserrat-700.ttf"
cv2.setNumThreads(1)
W, H = 1080, 1920
ctx = gl.create_standalone_context()


def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True).clip(1e-8)


def ease(x, a=0, b=1):
    x = min(1, max(0, (x - a) / (b - a)))
    return x * x * (3 - 2 * x)


def mix(a, b, t):
    return (1 - t) * np.array(a) + t * np.array(b)


def ry(a):
    return np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])


def rx(a):
    return np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])


def rz(a):
    return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])


I = np.eye(3)


@functools.lru_cache(None)
def font(s):
    return ImageFont.truetype(str(fontpath), s)


def label(d, xy, string, size, color, anchor="mm"):
    d.text(xy, string, font=font(size), fill=color, anchor=anchor)


def texture(im):
    textures.append(im.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS).tobytes())
    return len(textures) - 1


textures = []


@functools.lru_cache(None)
def grid(h, w):
    i = np.arange(h * w).reshape(h, w)[:-1, :-1].ravel()
    return np.stack((i, i + w, i + 1, i + 1, i + w, i + w + 1), 1).ravel()


@functools.lru_cache(None)
def color(c):
    return np.array(list(bytes.fromhex(c)), float) / 255


class Model:
    def __init__(self):
        self.mesh = []

    def add(self, p, n, c, m=0, tex=-1, uv=None):
        data = np.empty((*p.shape[:-1], 13), np.float32)
        data[..., :3] = p
        data[..., 3:6] = n
        data[..., 6:9] = color(c)
        data[..., 9] = m
        data[..., 10] = tex
        data[..., 11:] = 0 if uv is None else uv
        self.mesh.append(data.reshape(-1, 13)[grid(*p.shape[:2])])

    def box(self, pos, size, c, r=0, m=0, R=I):
        h = np.array(size) * 0.5
        r = min(r, h.min() * 0.997)
        for k in range(3):
            a, b = (k + 1) % 3, (k + 2) % 3

            def coords(i):
                t = h[i]
                if not r:
                    return [-t, t]
                return [-t, -t + 0.49 * r, -t + r, t - r, t - 0.49 * r, t]

            u, v = np.meshgrid(coords(a), coords(b))
            for s in [-1, 1]:
                p = np.empty((*u.shape, 3))
                p[..., k] = s * h[k]
                p[..., a] = u
                p[..., b] = v
                if r:
                    base = np.clip(p, r - h, h - r)
                    n = unit(p - base)
                    p = base + n * r
                else:
                    n = np.zeros(3)
                    n[k] = s
                self.add(p @ R.T + pos, n @ R.T, c, m)

    def panel(self, pos, w, h, tex, R=I, m=0):
        p = np.array(
            [[[-w / 2, h / 2, 0], [w / 2, h / 2, 0]], [[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0]]]
        )
        self.add(p @ R.T + pos, R[:, 2], "ffffff", m, tex, [[[0, 0], [1, 0]], [[0, 1], [1, 1]]])

    def tube(self, a, b, r, c, m=0, end=None, N=20):
        d = unit(np.subtract(b, a))
        x = unit(np.cross(d, [1, 0, 0] if abs(d[0]) < 0.9 else [0, 0, 1]))
        y = np.cross(d, x)
        t = np.linspace(0, 2 * pi, N + 1)[:, None]
        n = x * np.cos(t) + y * np.sin(t)
        s = r if end is None else end
        pts = np.array([a + n * r, b + n * s])
        self.add(pts, unit(n + (r - s) * d / np.linalg.norm(np.subtract(b, a))), c, m)
        for i, k in enumerate([a, b]):
            self.add(np.array([pts[i], np.broadcast_to(k, n.shape)]), d * (2 * i - 1), c, m)

    def cyl(self, x, y, z, r, h, c, m=0, N=32):
        self.tube((x, y - h / 2, z), (x, y + h / 2, z), r, c, m, N=N)

    def ball(self, p, r, c, m=0, N=14):
        x, y = np.meshgrid(np.linspace(-pi, pi, N + 1), np.linspace(-pi / 2, pi / 2, N // 2 + 1))
        n = np.stack((np.cos(x) * np.cos(y), np.sin(y), np.sin(x) * np.cos(y)), 2)
        self.add(p + n * r, n, c, m)

    def copy(self, other, p, R=I):
        d = np.concatenate(other.mesh)
        d[:, :3] = d[:, :3] @ R.T + p
        d[:, 3:6] = d[:, 3:6] @ R.T
        self.mesh.append(d)

    def build(self):
        if not hasattr(self, "vao"):
            buf = ctx.buffer(np.concatenate(self.mesh).tobytes())
            self.mask = ctx.vertex_array(sun, [(buf, "3f 40x", "p")])
            self.vao = ctx.vertex_array(
                main, [(buf, "3f 3f 3f 1f 1f 2f", "p", "n", "c", "m", "layer", "uv")]
            )
            self.mesh = []
        return self.vao


main = ctx.program(
    vertex_shader="""#version 330
in vec3 p,n,c;in float m,layer; in vec2 uv;
uniform mat4 vp; uniform mat3 rotation; uniform vec3 move;
out vec3 P,N,C;out float M;out vec3 U;
void main(){
 P=rotation*p+move; N=rotation*n; C=c; M=m; U=vec3(uv,layer);
 gl_Position=vp*vec4(P,1);
}""",
    fragment_shader="""#version 330
in vec3 P,N,C,U;in float M;
uniform sampler2DShadow shadows;
uniform mat4 lightVP;
uniform float signedUntil;
uniform vec3 eye; uniform sampler2DArray atlas; uniform float night,ignite,time;
out vec4 outColor;
float sq(float x){return x*x;}
vec3 lamp(vec3 pos,vec3 col,float size, vec3 n,vec3 v,float gloss){
 vec3 d=pos-P; vec3 l=normalize(d);
 return col*(max(dot(n,l),0.)+.09+gloss*2.5*pow(max(dot(n,normalize(l+v)),0.),36.))/(1.+dot(d,d)/size);
}
void main(){
 vec3 n=normalize(N),v=normalize(eye-P),albedo=C;
 if(U.z>-.5) albedo=texture(atlas,U).rgb;
 if(abs(M-2.)<.1 && U.y>.746 && U.y<.832 && U.x<.556 && U.x>.119+signedUntil*.442)albedo=vec3(.973,.941,.851);
 float spec=abs(M-1.)<.1?1.:.09;
 float fres=pow(max(0.,1.-abs(dot(n,v))),4.);
 vec3 l=normalize(vec3(-.6,.89,.38));
 float diff=max(dot(l,n),0.);
 vec3 col=albedo*(vec3(.63,.63,.66)+vec3(.49,.45,.38)*diff+.14*n.y);
 if(night<.5){
 vec3 q=(lightVP*vec4(P+n*.006,1.)).xyz*.5+.5;
 if(max(abs(q.x-.5),abs(q.y-.5))<.49){
  float oc=0.;
  for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++)oc+=texture(shadows,q+vec3(float(x)/2048.,float(y)/2048.,-.00018));
  col*=mix(vec3(.64,.66,.72),vec3(1.),oc/25.);
 }
 }
 if(abs(M-3.)<.1){
  float g=P.z*95.+sin(P.x*5.+sin(P.z*19.))*2.;
  col*=.92+.045*sin(g)+.035*cos(2.4*g)+.065*sin(g*.18);
 }
 if(night>.5){
   vec3 lux=vec3(.39,.36,.48)+.09*n.y;
   for(int j=0;j<5;j++){
    float z=-float(j)*8.+6.;
    lux+=lamp(vec3(-8.,4.,z),vec3(.15,.64,.87),9.,n,v,spec);
    lux+=lamp(vec3(8.,4.,z),vec3(1.,.32,.19),10.,n,v,spec);
    lux+=lamp(vec3(0.,8.,z),vec3(.83,.58,.34),14.,n,v,spec);
   }
   vec3 ref=reflect(-v,n);
   if(abs(M-4.)<.1){
      vec3 q=P+ref*8./max(.01,ref.y);
      float arcs=0.;
      for(int j=0;j<4;j++) arcs+=exp(-sq((length(q.xz-vec2(0.,-13.+float(j)*7.))-3.2)/.48));
      lux+=vec3(1.,.52,.23)*arcs*1.6*ignite;
      vec2 b=vec2(abs(P.x)-7.42,mod(P.z-9.+2.765,5.53)-2.765);
      float dst=min(length(b),length(vec2(abs(P.x)-2.9,min(abs(P.z-6.8),abs(P.z+15.65)))));
      lux*=mix(1.,.24+.76*smoothstep(1.7,2.8,dst),smoothstep(32.20,32.62,time));
      lux+=vec3(.1,.52,.8)*smoothstep(4.,12.,abs(q.x))*(1.+.5*sin(q.z*2.));
   }
   col=albedo*lux+spec*.18*lux;
   col+=vec3(.02,.031,.067)*length(eye-P)*.075;
   for(int j=0;j<4;j++){
     float s=(j%2==0?1.:-1.);
     vec3 o=vec3(9.*s,9.,j<2?-14.:-5.);
     vec3 ray=normalize(P-eye), axis=normalize(vec3(-s*(.78+.3*sin(time*3.+s)),-1.,.24*cos(time*2.+float(j))));
     vec3 q=eye-o;
     float b=dot(ray,axis);
     float t=clamp((dot(axis,q)*b-dot(q,ray))/max(.001,1.-b*b),0.,length(P-eye));
     vec3 near=q+ray*t;
     float h=dot(near,axis);
     float beam=exp(-dot(near-h*axis,near-h*axis)/sq(.15+.089*max(0.,h)));
     col+=ignite*(s>0.?vec3(.43,.11,.08):vec3(.06,.32,.49))*beam*smoothstep(0.,1.,h);
   }
 }
 col+=spec*(vec3(.84,.72,.56)*pow(max(0.,dot(n,normalize(v+l))),48.)+fres*.33);
 // Negative material ids are reserved for the optional miniature character pass.
 if(M<-.5){
   float edge=pow(1.-clamp(dot(n,v),0.,1.),2.);
   float sunward=max(dot(n,normalize(vec3(-.6,.59,.56))),0.);
   float kicker=max(dot(n,normalize(vec3(.86,.43,-.5))),0.);
   vec3 tint=vec3(1.,.72,.45);
   col=mix(col,albedo*(vec3(.69,.694,.784)+vec3(.48,.37,.295)*sunward),.39);
   col+=edge*(.5*kicker*vec3(.57,.74,1.)+tint*sunward*.46);
   col+=tint*.19*pow(kicker,5.);
   if(M< -1.5)col+=vec3(.12,.063,.029)*pow(max(0.,dot(n,normalize(v+l))),18.);
 }
 if(M>=5.)col=albedo*(M-4.)*(M>5.6?mix(.42,.91,ignite):mix(.83,1.,ignite));
 outColor=vec4(col,1./gl_FragCoord.w);
}""",
)
post = ctx.program(
    vertex_shader="""#version 330
out vec2 v;
void main(){v=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(v*2.-1.,0.,1.);}""",
    fragment_shader="""#version 330
uniform sampler2D src,halo;uniform float focus,blur,night; in vec2 v;out vec4 frag;
void main(){
 vec4 raw=texture(src,v);float d=max(.001,raw.a);
 float a=min(15.,abs(1.-focus/d)*blur); vec3 rgb=raw.rgb;
 vec2 dir=vec2(1.,0.); float ao=0.;float weight=1.;
 for(int i=1;i<=24;i++){
   dir=mat2(-.737,.676,-.676,-.737)*dir;
   vec2 df=dir*vec2(1./1080.,1./1920.);
   float k=float(i)/24.;
   if(a>.6){
     vec4 soft=texture(src,v+df*sqrt(k)*a);
     float w=soft.a>=d*.96?1.:.09; rgb+=soft.rgb*w;weight+=w;
   }
   float x=texture(src,v+df*(2.+k*k*34.)).a;
   float t=(d-x)/d;
   ao+=smoothstep(.001,.012,t)*(1.-smoothstep(.03,.125,t));
 }
 rgb/=weight;
 rgb*=1.-.56*ao/24.;
 vec3 light=textureLod(halo,v,1.).rgb*.5+textureLod(halo,v,3.).rgb*.28+textureLod(halo,v,5.).rgb*.22;
 rgb+=light*(night*.58+.13);
 rgb-=max(rgb-.84,0.)*.47;
 rgb*=1.03-.47*dot(v-.5,v-.5);
 frag=vec4(rgb,1.);
}""",
)
bright = ctx.program(
    vertex_shader="""#version 330
out vec2 v;void main(){v=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(v*2.-1.,0.,1.);}""",
    fragment_shader="""#version 330
in vec2 v;uniform sampler2D src;out vec4 frag;
void main(){frag=vec4(max(texture(src,v).rgb-.8,0.),1.);}
""",
)
log = ctx.texture((W, H), 4, dtype="f2")
log.repeat_x = log.repeat_y = False
ms = ctx.framebuffer(
    [ctx.renderbuffer((W, H), 4, samples=4, dtype="f2")],
    ctx.depth_renderbuffer((W, H), samples=4),
)
raw = ctx.framebuffer([log])
light = ctx.texture((W // 2, H // 2), 4, dtype="f2")
light.repeat_x = light.repeat_y = False
glow = ctx.framebuffer([light])
final = ctx.framebuffer([ctx.renderbuffer((W, H), 4)])
pass1 = ctx.vertex_array(bright, [])
pass2 = ctx.vertex_array(post, [])


def mat(name, v):
    main[name].write(np.asarray(v, "f4").T.copy().tobytes())


atlas = None
shadow = ctx.depth_texture((3072, 3072))
shadow.compare_func = "<="
depth = ctx.framebuffer(depth_attachment=shadow)
sun = ctx.program(
    vertex_shader="""#version 330
in vec3 p; uniform mat4 lightVP;uniform mat3 rotation;uniform vec3 move;
void main(){gl_Position=lightVP*vec4(rotation*p+move,1.);}
""",
    fragment_shader="""#version 330
void main(){}""",
)
light_axis = unit(np.array([-0.6, 0.89, 0.38]))
across = unit(np.cross([0, 1, 0], light_axis))
lm = np.eye(4)
lm[:3, :3] = np.array([across / 10.0, np.cross(light_axis, across) / 10.0, -light_axis / 35.0])
mat("lightVP", lm)
sun["lightVP"].write(lm.astype("f4").T.copy().tobytes())
main["shadows"].value = 2
queue = []


def begin(eye, look, angle=52, night=0, roll=0):
    global atlas, dist, dark
    if not atlas or atlas.layers != len(textures):
        if atlas:
            atlas.release()
        atlas = ctx.texture_array((1024, 1024, len(textures)), 3, b"".join(textures))
        atlas.build_mipmaps()
        atlas.anisotropy = 8
    atlas.use(0)
    shadow.use(2)
    queue.clear()
    z = unit(np.subtract(eye, look))
    x = unit(np.cross([0, 1, 0], z))
    y = np.cross(z, x)
    R = rz(roll) @ np.array([x, y, z])
    V = np.eye(4)
    V[:3, :3] = R
    V[:3, 3] = -R @ eye
    f = 1 / math.tan(angle * pi / 360)
    mat(
        "vp",
        np.array([[f * H / W, 0, 0, 0], [0, f, 0, 0], [0, 0, -1.0003, -0.03], [0, 0, -1, 0]]) @ V,
    )
    main["signedUntil"].value = 1.0
    main["eye"].value = tuple(eye)
    main["night"].value = dark = night
    main["ignite"].value = 0.0 if night else 1.0
    dist = np.linalg.norm(np.subtract(eye, look))
    ms.use()
    ms.clear(0.044, 0.045, 0.086, 80)
    ctx.enable(gl.DEPTH_TEST)


def draw(model, p=(0, 0, 0), R=I):
    model.build()
    queue.append((model, p, R))


def finish(blur=13, focus=None):
    if not dark:
        depth.use()
        depth.clear()
        for model, p, R in queue:
            sun["rotation"].write(np.array(R, "f4").T.copy().tobytes())
            sun["move"].value = tuple(p)
            model.mask.render()
        ms.use()
    for model, p, R in queue:
        mat("rotation", R)
        main["move"].value = tuple(p)
        model.vao.render()
    ctx.disable(gl.DEPTH_TEST)
    ctx.copy_framebuffer(raw, ms)
    log.use(0)
    glow.use()
    pass1.render(gl.TRIANGLE_STRIP, vertices=4)
    light.build_mipmaps()
    light.use(1)
    final.use()
    post["halo"].value = 1
    post["focus"].value = dist if focus is None else focus
    post["blur"].value = blur
    post["night"].value = dark
    pass2.render(gl.TRIANGLE_STRIP, vertices=4)
    return (
        np.frombuffer(final.read(components=3), np.uint8).reshape(H, W, 3)[::-1, :, ::-1].copy()
    )
