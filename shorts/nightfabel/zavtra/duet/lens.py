"""Shared projection, parametric surfaces and high-dynamic-range lens."""

from pathlib import Path
import cv2, os, sys
import moderngl as gl
import numpy as np
from math import sin, cos, pi
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from functools import lru_cache

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
sys.path.insert(0, str(root.parent / "ascent"))
from geometry import A, camera, Mesh, pose, unit
from art import font, type_at, mark

cv2.setNumThreads(1)
W, H = 720, 1280


def S(x, a=0, b=1):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def scale(x, y=None, z=None):
    return np.diag(A((x, x if y is None else y, x if z is None else z, 1)))


def track(*p):
    d = np.array(p)
    return PchipInterpolator(d[:, 0], d[:, 1:])


def orb(m, pos, r, c, k=0, N=16):
    v, u = np.meshgrid(
        np.linspace(-pi / 2, pi / 2, N), np.linspace(0, -2 * pi, 2 * N), indexing="ij"
    )
    xyz = np.stack([np.cos(v) * np.cos(u), np.sin(v), np.cos(v) * np.sin(u)], -1)
    m.grid(A(pos) + xyz * A(r), c, k, unit(xyz / A(r)))


def arc(m, y, r, a, b, w, c, k, n=80, x=0, z=0):
    t = np.linspace(a, b, n)
    m.pipe(np.stack([x + r * np.cos(t), y + t * 0, z + r * np.sin(t)], -1), w, c, k, 7)


VERT = """#version 330
uniform mat4 vp,model;
uniform float time;
in vec3 pos,nrm,col; in vec2 co;in float mat;
out vec3 P,N,C;out vec2 uv;flat out int K;
void main(){
 vec3 p=pos; K=int(mat+.5);
 if(K==8){
    float amp=co.x,beat=time*12.98+co.y;
    p.x+=.125*amp*sin(beat*.5);
    p.y+=amp*(.026+.074*max(0.,sin(beat)));
    p.z+=amp*.09*cos(beat*.5);
 }
 P=(model*vec4(p,1.)).xyz;N=mat3(model)*nrm;C=col;uv=co;
 gl_Position=vp*vec4(P,1.);
}"""
POST = """#version 330
uniform sampler2D screen;
uniform float time,glow;
in vec2 uv; out vec4 pix;
void main(){
 vec2 d=uv-.5;
 vec3 c=textureLod(screen,uv,0.).rgb;
 for(int i=1;i<=5;i++){
 vec3 t=textureLod(screen,uv,float(i)).rgb;
 c+=glow*max(vec3(0.),t-.34)*(.09+float(i)*.047);
 }
 c=max(vec3(.0),c*(1.07-.69*dot(d,d)));
 c=c/(.96+.54*c);
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy+time,vec2(.06711056,.00583715))));
 c+=vec3(.008,.015,.029)+.031*(grain-.5);
 pix=vec4(c,1.);
}"""
BASE = """#version 330
uniform sampler2D ink;
uniform vec3 eye;
uniform float time,style;
in vec3 P,N,C;
in vec2 uv;
flat in int K;
out vec4 pix;
float sq(float a){return a*a;}
float g(float a){return exp(-a*a);}
float noise(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float sat(float x){return clamp(x,0.,1.);}
"""


class Stage:
    def __init__(self, body, width=720, ms=0):
        self.w = width
        self.h = width * 16 // 9
        self.c = c = gl.create_standalone_context(backend="egl")
        self.p = c.program(vertex_shader=VERT, fragment_shader=BASE + body)
        self.screen = c.texture((self.w, self.h), 4, dtype="f2")
        self.screen.repeat_x = self.screen.repeat_y = False
        self.f = c.framebuffer([self.screen], c.depth_renderbuffer(self.screen.size))
        self.scene = (
            self.f
            if not ms
            else c.framebuffer(
                [c.renderbuffer(self.screen.size, 4, samples=ms, dtype="f2")],
                c.depth_renderbuffer(self.screen.size, samples=ms),
            )
        )
        self.post = c.program(
            vertex_shader="""#version 330
    out vec2 uv;
    void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,0.,1.);}""",
            fragment_shader=POST,
        )
        self.lens = c.vertex_array(self.post, [])
        self.dest = c.simple_framebuffer(self.screen.size, components=3)
        self.objects = {}
        self.textures = {}

    def store(self, key, m):
        buf = self.c.buffer(np.vstack(m.items).astype("f").tobytes())
        self.objects[key] = (
            self.c.vertex_array(
                self.p,
                [(buf, "3f 3f 2f 3f 1f", "pos", "nrm", "co", "col", "mat")],
                skip_errors=True,
            ),
            buf,
        )

    def tex(self, key, img):
        a = np.asarray(img)
        im = self.c.texture((a.shape[1], a.shape[0]), a.shape[2], a.tobytes())
        im.build_mipmaps()
        im.repeat_x = im.repeat_y = False
        self.textures[key] = im

    def look(self, t, v, mode=0):
        self.c.enable(gl.DEPTH_TEST)
        self.scene.use()
        self.scene.clear(0.015, 0.02, 0.05, 1)
        self.time = t
        self.vp = camera(A(v[:3]), A(v[3:6]), v[6], v[7] * pi / 180)
        for k, val in [
            ("eye", tuple(v[:3])),
            ("time", float(t)),
            ("style", float(mode)),
        ]:
            if k in self.p:
                self.p[k].value = val
        self.p["vp"].write(self.vp.T.copy().tobytes())

    def project(self, v):
        a = self.vp @ np.r_[v, 1]
        return np.array([W * (0.5 + 0.5 * a[0] / a[3]), H * (0.5 - 0.5 * a[1] / a[3])])

    def draw(self, k, M=None, tex=None):
        if tex is not None:
            self.textures[tex].use(0)
        self.p["model"].write(A(pose() if M is None else M).T.copy().tobytes())
        self.objects[k][0].render()

    def finish(self, glow=1.0):
        if self.scene is not self.f:
            self.c.copy_framebuffer(self.f, self.scene)
        self.c.disable(gl.DEPTH_TEST)
        self.dest.use()
        self.screen.build_mipmaps(max_level=5)
        self.screen.use(0)
        self.post["time"].value = float(self.time)
        self.post["glow"].value = glow
        self.lens.render(vertices=3)
        return (
            np.frombuffer(self.dest.read(components=3, alignment=1), np.uint8)
            .reshape((self.h, self.w, 3))[::-1, :, ::-1]
            .copy()
        )


def save(name, f, im):
    folder = cache / name
    folder.mkdir(exist_ok=True)
    cv2.imwrite(str(folder / f"{f}.jpg"), im, [1, 96])


def load(name, f):
    p = cache / name / f"{f}.jpg"
    a = cv2.imread(str(p))
    if a is None:
        raise FileNotFoundError(p)
    return a


import subprocess


class Writer:
    def __init__(self, name):
        self.name = name
        self.job = subprocess.Popen(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-vcodec",
                "rawvideo",
                "-pix_fmt",
                "bgr24",
                "-r",
                "30",
                "-s",
                "720x1280",
                "-i",
                "-",
                "-filter_threads",
                "1",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-threads",
                "2",
                "-crf",
                "15",
                "-pix_fmt",
                "yuv420p",
                "-g",
                "30",
                str(cache / (name + ".mp4")),
            ],
            stdin=subprocess.PIPE,
        )

    def put(self, a):
        self.job.stdin.write(a.tobytes())

    def finish(self):
        self.job.stdin.close()
        assert self.job.wait() == 0, self.name
