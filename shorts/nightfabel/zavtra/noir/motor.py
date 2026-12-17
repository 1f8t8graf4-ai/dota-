"""Offline paint renderer. World coordinates, fixed sample pattern and filtered highlights."""

import os, sys, time, subprocess
from pathlib import Path
from math import *
import numpy as np, cv2, moderngl as gl
from PIL import Image, ImageFont, ImageDraw

cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def norm(a):
    return a / np.linalg.norm(a)


def cam(eye, look, fov, w, h):
    eye = np.array(eye, dtype="f")
    f = norm(look - eye)
    r = norm(np.cross(f, [0, 0, 1]))
    u = np.cross(r, f)
    cot = 1 / tan(radians(fov / 2))
    R = np.array([r * cot * h / w, u * cot, 1.001 * f, f])
    p = np.column_stack([R, -R @ eye])
    p[2, 3] -= 0.07
    return eye, p.astype("f")


def plate():
    im = Image.new("RGB", (640, 144), "#f3efe3")
    d = ImageDraw.Draw(im)
    f = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    for x, y, t, size in [
        (204, 69, "М 047 КМ", 77),
        (521, 45, "197", 65),
        (470, 105, "RUS", 27),
    ]:
        d.text((x, y), t, font=ImageFont.truetype(f, size), anchor="mm", fill="#151927")
    d.line((411, 0, 411, 144), fill="#151927", width=7)
    for i, c in enumerate(["white", "#1a4196", "#a63227"]):
        d.rectangle((533, 92 + 10 * i, 602, 101 + 10 * i), fill=c)
    return im


vert = """
#version 330
uniform mat4 proj;
uniform float angle;
uniform float mirror;
in vec3 pos,nor;
in float material,axle;
out vec3 p,n;
flat out int k;
void main(){
 p=pos;n=nor;k=int(material);
 if(abs(axle)>.1){
   float t=angle;mat2 rot=mat2(cos(t),-sin(t),sin(t),cos(t));
   vec2 pivot=vec2(1.49*axle,.372);
   p.xz=rot*(p.xz-pivot)+pivot;n.xz=rot*n.xz;
 }
 gl_Position=proj*vec4(p.xy,p.z*mirror,1);
}
"""
frag = """
#version 330
uniform vec3 eye;
uniform float mirror,road,travel;
uniform sampler2D tag;
in vec3 p,n;
flat in int k;
out vec4 col;
float ramp(float a,float b,float v){return smoothstep(a,b,v);}
float band(float x,float w,float e){return 1.-smoothstep(w,w+e,abs(x));}
void main(){
 vec3 N=normalize(n),V=normalize(eye*vec3(1.,1.,mirror)-p);
 if(dot(N,V)<0.)N=-N;
 vec3 R=reflect(-V,N);
 float h=R.z,inc=1.-abs(dot(N,V));
 float v=clamp(N.z*.51+.5,0.,1.);
 vec3 deep=vec3(.034,.051,.097),slate=vec3(.165,.252,.356);
 vec3 frost=vec3(.47,.711,.874), gold=vec3(1.,.658,.328);
 float f=.5+.5*dot(N,normalize(vec3(.33,-.57,.82)));
 vec3 body=deep+slate*(.18*ramp(.28,.44,f)+.32*ramp(.51,.605,f)+.49*ramp(.78,.89,f));
 float a=h-.11*R.x;
 vec3 refl=vec3(.008,.015,.045)+slate*.7*ramp(-.4,.15,h)+frost*.25*ramp(.25,.62,h);
 float soft=band(a-.315,.09,.078)*ramp(-.46,.33,-R.y+.28);
 float top=band(h-.83,.023,.042)*ramp(-.42,.51,R.x+.14);
 float sunset=band(h-.081,.019,.05);
 float strip=band(R.x-.27,.044,.19)*ramp(.28,.72,abs(R.y))*ramp(-.16,.19,h);
 float wash=band(R.x+.67,.08,.134)*ramp(-.46,.05,h)*ramp(.04,.44,abs(R.y));
 float pulse=sin(travel*.82+p.x*.72+R.x*4.);
 vec3 light=frost*(.32*soft+.72*top+.17*strip)+gold*(sunset*(.14+.66*ramp(-.3,.3,R.y))+.6*wash);
 if(road>.1){
  float tile=cos((p.x+.9*R.x+travel)*2.9);
  light+=gold*.25*ramp(.1,.77,pulse)*ramp(.28,.8,tile)*band(h-.31,.19,.085);
  light+=vec3(.17,.21,.31)*sin(travel*.6+p.x*.4)*.23;
 }
 vec3 rim=mix(frost,gold,ramp(-.37,.23,R.y))*(.15+.72*ramp(.5,1.,v))*inc*inc*inc;
 float contact=.49+.51*ramp(.125,.49,p.z);
 vec3 c=body*.56+refl*.34+light*.58+rim*.61;
 if(k==0){
   c+=vec3(.018,.056,.072)*v;
   c+=vec3(.023,.043,.061)*ramp(.81,.98,N.z)*band(p.y,.62,.22);
   c+=vec3(.15,.024,.021)*band(p.x+2.35,.098,.31)*band(p.z-.72,.004,.094);
 }else if(k==1){
   c=deep*.6+refl*.38+light*.68+rim*.54;
   c+=vec3(.041,.125,.162)*ramp(.95,1.39,p.z);
   c+=vec3(.12,.12,.17)*band(h-.55,.09,.15);
 }else if(k==2 || k==11){
   c=(vec3(.18,.19,.24)+refl*.89+light+vec3(.28)*ramp(.15,.43,a)+rim)*((k==11)?.59:1.);
 }else if(k==3)c=deep*.84+slate*(.22*v)+rim*.32;
 else if(k==4)c=deep*.73+vec3(.06)*ramp(.2,.8,v)+rim*.16;
 else if(k==5)c=vec3(.86,.97,1.);
 else if(k==6)c=vec3(1.,.125,.09);
 else if(k==7)c=vec3(.42,.025,.048)+.18*light+.17*rim;
 else if(k==8)c=gold*.7+light;
 else if(k==9)c=vec3(.178,.196,.24)*(.55+.55*v);
 else if(k==10)c=deep*.51;
 else if(k==12)c=vec3(.67,.79,.93);
 else if(k==13){
  vec2 uv=vec2(.5+sign(p.x)*p.y/.517,.5-(p.z-(p.x>0.?.394:.518))/.11);
  c=texture(tag,uv).rgb*.86;
 }
 col=vec4(clamp(c*contact,.005,1.),1.);
}
"""


class Engine:
    def __init__(self, w, h, ss=1.5, ms=4):
        self.w, self.h = w, h
        w, h = int(w * ss), int(h * ss)
        self.dim = (w, h)
        self.g = g = gl.create_standalone_context(backend="egl")
        self.p = p = g.program(vertex_shader=vert, fragment_shader=frag)
        mesh = np.load(cache / "coupe.npz")["mesh"]
        self.va = g.vertex_array(
            p,
            [
                (
                    g.buffer(mesh.tobytes()),
                    "3f 3f 1f 1f",
                    "pos",
                    "nor",
                    "material",
                    "axle",
                )
            ],
        )
        self.out = g.simple_framebuffer((w, h), components=4)
        self.ms = g.simple_framebuffer((w, h), components=4, samples=ms)
        plate1 = plate()
        self.tag = g.texture(plate1.size, 3, plate1.tobytes())
        self.tag.build_mipmaps()
        self.tag.repeat_x = self.tag.repeat_y = False

    def look(self, e, l, fov):
        self.eye, self.proj = cam(e, np.array(l), fov, self.w, self.h)

    def car(self, travel=0, mirror=1, angle=0, road=0):
        g = self.g
        p = self.p
        self.ms.use()
        self.ms.clear(0, 0, 0, 0)
        g.enable_only(gl.DEPTH_TEST)
        p["proj"].write(self.proj.T.copy().tobytes())
        p["eye"].value = tuple(self.eye)
        p["angle"].value = angle
        p["mirror"].value = mirror
        p["road"].value = road
        p["travel"].value = travel
        self.tag.use(0)
        p["tag"].value = 0
        self.va.render()
        g.copy_framebuffer(self.out, self.ms)
        return self.read()

    def read(self):
        w, h = self.dim
        im = np.frombuffer(self.out.read(components=4, alignment=1), "uint8").reshape(
            h, w, 4
        )
        if self.w != w:
            im = cv2.resize(im, (self.w, self.h), interpolation=cv2.INTER_LANCZOS4)
        return np.ascontiguousarray(im[::-1])

    def projpts(self, x):
        v = np.column_stack((x, np.ones(len(x)))) @ self.proj.T
        return ((v[:, :2] / v[:, 3:]) * [0.5, -0.5] + 0.5) * [self.w, self.h]


def paste(im, fg):
    a = cv2.cvtColor(fg[:, :, 3], cv2.COLOR_GRAY2RGB)
    return cv2.add(
        cv2.multiply(im, cv2.bitwise_not(a), scale=1 / 255),
        cv2.cvtColor(fg, cv2.COLOR_RGBA2RGB),
    )


def finish(im):
    h, w = im.shape[:2]
    sm = cv2.resize(im, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    hot = cv2.subtract(sm, (150, 148, 150, 0))
    hot = cv2.addWeighted(
        cv2.GaussianBlur(hot, (0, 0), 3),
        0.52,
        cv2.GaussianBlur(hot, (0, 0), 10),
        0.73,
        0,
    )
    return cv2.cvtColor(cv2.add(im, cv2.resize(hot, (w, h))), cv2.COLOR_RGB2BGR)


def orbit(en, t):
    a = -0.69 - 2 * pi * t
    r = 8.22 - 0.63 * cos(a) ** 6 + 0.36 * cos(a * 4 + 1)
    z = 1.67 + 0.55 * cos(a * 2 + 1.6) + 0.47 * sin(pi * t) ** 6
    en.look(
        [r * cos(a), r * sin(a), z],
        [0, 0, 0.69 - (z - 0.7) * (0.035 + 0.088 * cos(a) ** 2)],
        24.5,
    )
    w, h = en.w, en.h
    y, x = np.mgrid[0:h, 0:w].astype("f") / h
    v = (
        0.45
        + 0.45 * np.exp(-(((y - 0.395) * 3) ** 2))
        - 0.43 * (y - 0.42) ** 2
        - 0.22 * (x - w / h / 2) ** 2
    )
    bg = np.clip(
        np.array([9, 13, 28], "f") + v[:, :, None] * np.array([78, 107, 133], "f"),
        0,
        255,
    )
    bg += np.exp(-(((x - 0.25) * 2.7) ** 2 + ((y - 0.48) * 7) ** 2))[
        :, :, None
    ] * np.array([84, 47, 18], "f")
    bg = np.uint8(bg)
    ref = en.car(mirror=-1)
    ref = cv2.GaussianBlur(cv2.resize(ref, (w // 4, h // 4)), (0, 0), 0.8, sigmaY=2.4)
    bg = cv2.addWeighted(bg, 0.77, paste(bg, cv2.resize(ref, (w, h))), 0.23, 0)
    shade = np.zeros((h // 3, w // 3), "uint8")
    for a, b, light in [(2.63, 1.12, 97), (2.21, 0.95, 187)]:
        pts = en.projpts(
            [(a * cos(t), b * sin(t), 0) for t in np.arange(0, 2 * pi, 0.1)]
        )
        cv2.fillConvexPoly(shade, np.int32(pts / 3), light)
    for s in [-1, 1]:
        for j in [-1, 1]:
            p = en.projpts(
                [
                    (1.49 * s + 0.23 * cos(t), j * 0.812 + 0.193 * sin(t), 0)
                    for t in np.arange(0, 2 * pi, 0.2)
                ]
            )
            cv2.fillConvexPoly(shade, np.int32(p / 3), 242)
    shadow = cv2.addWeighted(
        cv2.GaussianBlur(shade, (0, 0), h * 0.008),
        0.6,
        cv2.GaussianBlur(shade, (0, 0), h * 0.0016),
        0.4,
        0,
    )
    bg = cv2.multiply(
        bg,
        cv2.cvtColor(255 - cv2.resize(shadow, (w, h)), cv2.COLOR_GRAY2RGB),
        scale=1 / 255,
    )
    return finish(paste(bg, en.car()))


if __name__ == "__main__":
    e = Engine(600, 338, 1.5, 4)
    s = time.time()
    frames = [orbit(e, t) for t in (0, 0.145, 0.29, 0.39, 0.61, 0.89)]
    cv2.imwrite(
        str(cache / "angles.jpg"),
        np.vstack([np.hstack(frames[i : i + 2]) for i in [0, 2, 4]]),
        [1, 96],
    )
    print(time.time() - s)
