"""One stripped version of the club. Read only the camera keys from the original shot."""

import ast, sys
from pathlib import Path

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "onyx"))
import opera
from sets import *


def path():
    tree = ast.parse(Path(opera.__file__).read_text())
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "cam":
            return track(*(ast.literal_eval(a) for a in n.value.args))
    raise RuntimeError("Club camera keys have changed")


frag = """
float n2(vec2 a){
 vec2 x=floor(a),t=fract(a);t=t*t*(3.-2.*t);
 return mix(mix(noise(x),noise(x+vec2(1,0)),t.x),mix(noise(x+vec2(0,1)),noise(x+1.),t.x),t.y);
}
void main(){
 vec3 p=P,v=normalize(eye-P);
 vec2 u=abs(N.y)>.5?p.xz:vec2(abs(N.x)>.5?p.z:p.x,p.y);
 float d=distance(eye,p),r=length(p.xz);
 float f=.6*n2(u*.55)+.23*n2(4.*u)+.14*n2(9.*u)+.11*n2(60.*u);
 float seam=min(abs(fract(u.x/2.5+.5)-.5),abs(fract(u.y/2.)-.5));
 float ao=smoothstep(.0,.32,min(17.46+p.z,10.8-abs(p.x)));
 float l=exp(-abs(p.x)*.22)+.1;
 vec3 c=vec3(.29,.34,.39)*(.41+f)*(.52+.3*l)*(.53+.45*ao)*(.77+.23*smoothstep(0.,.005,seam));
 float h=max(0.,p.y);
 if(K==1){
  float wet=smoothstep(.53,.69,f);
  vec2 q=vec2(p.x-1.6,p.z+17.);
  float light=(.23+.77*g((p.x-.89)*.47))*exp(-abs(q.y)*.048);
  c*=.81+.24*wet;
  c+=vec3(.68,.87,1.)*light*(.15+.34*wet+.25*g(q.x*.62));
  c+=vec3(.7,.82,.97)*g((r-1.91)*36.)*(.35+.4*f);
  c*=1.-.44*g((r-1.84)*9.);
  c+=vec3(.64,.42,.27)*g((p.x+.9*p.z+1.)*.7)*(.3+f*.42);
 }else c*=.55+.45*smoothstep(0.,1.3,h);
 if(K==2)c=vec3(1.,1.22,1.42)*2.;
 if(K==3)c*=.23;
 if(K==4)c=vec3(4.,1.32,.42);
 if(K==5)c*=.58;
 float fog=1.-exp(-d*.021);
 c=mix(c,vec3(.48,.62,.75),fog*.75);
 c+=vec3(.42,.65,.88)*g((p.x+.3)*.25)*g((p.y-4.)*.29)*smoothstep(8.,18.,d);
 c+=.04*(noise(uv+gl_FragCoord.xy)-.5);
 pix=vec4(c,1.);
}"""


def skeleton():
    m = Mesh()

    def box(p, d, k=0):
        m.box(p, d, "777777", k)

    box((0, -0.11, 0), (24, 0.22, 40), 1)
    box((0, 6, -17.35), (26, 16, 0.22))
    box((0, 12.76, -1), (26, 0.4, 41))
    for s in (-1, 1):
        box((s * 10.88, 5.4, -1), (0.1, 15, 37))
        for j in range(9):
            z = -14 + j * 3.61
            x = s * (7.73 - 0.72 * cos(j * 1.21))
            box((x, 6, z), (0.54, 13, 0.64))
            for k in (1, 2, 3):
                box((x + s * 1.61, 0.078 + 3.46 * k, z), (3.44, 0.378, 3.668))
        for j in range(3):
            box((s * (6.25 + j * 1.26), 6, -17.18), (1, 8, 0.1), 2)
    for j in range(-2, 3):
        box((j * 1.32, 4.76, -17.18), (1.19, 7.36, 0.1), 2)
    for j in range(5):
        box((0, 1.1 + 1.79 * j, -16.97), (21, 0.12, 0.19), 3)
    for j in range(10):
        box((0, 11.38, -17 + j * 3.61), (23, 0.9, 0.61), 5)
    for j in range(22):
        t = j * 2 * pi / 22
        x, z = 1.86 * cos(t), 1.86 * sin(t)
        box((x, 0.128, z), (0.024, 0.26, 0.024), 3)
    for i in range(3):
        x = 3.1 * i - 3.1
        y = 6.9 - 0.83 * (i % 2)
        box((x, (11.5 + y) / 2, -7), (0.025, 11.5 - y, 0.025), 3)
        orb(m, (x, y, -7), (0.078, 0.11, 0.078), "cccccc", 4, 9)
    for j in range(3):
        pts = [
            (0.42 * sin(t * 9 + j * 0.21) + t * 5 - 6, 0.022, -7 * t + 1.4 * sin(6 * t))
            for t in np.linspace(0, 1, 80)
        ]
        m.pipe(pts, 0.021, "111111", 3, 6)
    return m


if __name__ == "__main__":
    import subprocess as sp

    g = Stage(frag, 720)
    g.store("room", skeleton())
    cam = path()
    cmd = "ffmpeg -v error -y -f rawvideo -s 720x1280 -pix_fmt bgr24 -r 30 -i - -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p".split()
    with sp.Popen(cmd + [str(cache / "empty.mp4")], stdin=sp.PIPE) as w:
        for i in range(86):
            g.look(i / 30, cam(i))
            g.draw("room")
            im = g.finish(0.38)
            w.stdin.write(im.tobytes())
    assert w.returncode == 0
