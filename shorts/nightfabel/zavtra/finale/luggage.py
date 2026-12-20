"""Inertial luggage rig. Measurements in cm. Refer to the edit for the pedal insert."""

from pathlib import Path
import sys, math

root = Path(__file__).resolve().parents[1]
sys.path.insert(1, str(root / "grain"))
import insert as rig
from insert import materials, lens, notes, S, A, pose, track, cv2, np, cache

sys.path.insert(1, str(root / "rush"))
import cushion

rig.interior = cushion

# The fictional bank of Max runs through the whole film.
letter = notes._type


def currency(d, x, y, text, size, *args, **kw):
    text = {
        "PROP": "NF",
        "MOTION  PICTURE  /  PROP": "O N E   H U N D R E D",
        "F I L M   •   S E R I E S   X V": "S E R I E S   •   2 0 0 6",
    }.get(text, text)
    letter(d, x, y, text, size, *args, **kw)


notes._type = currency

# One damped body, with a second spring for piping and handles. The lid
# contracts at the corners, the load settles later than the leather.
lens.VERT = lens.VERT.replace(
    "uniform float time;", "uniform float time, flex, swing;uniform int part;"
).replace(
    "if(K==8){",
    """
 if(part==1){
   float rim=smoothstep(10.,20.,p.y);
   float hand=smoothstep(14.,15.4,abs(p.z))*(1.-smoothstep(5.,13.,p.y));
   p.x+=swing*hand*2.7+.6*flex*rim;
   p.y+=rim*(.76*sin(p.x*.37+p.z*.21)-.37+flex*cos(.24*p.x)) + abs(swing)*hand*1.56;
   p.z+=rim*sign(p.z)*(.53*sin(.55*p.x)+.54*flex)+hand*abs(swing)*.92;
 }
 if(part==2){
    float lift=smoothstep(16.6,18.,p.y);
    p.x+=swing*lift*.83;
    p.y+=abs(flex)*lift*.47;
 }
 if(K==8){""",
)
materials.SH = (
    materials.SH.replace("19.:16.", "6.3:7.")
    .replace("vec3(.86,.95,.90)", "vec3(.74,.91,.85)")
    .replace("1.22))*glow", "1.45))*glow")
    .replace(
        "if(seat)c+=base*cold*(.42+.48*pass)*ao;",
        """
 if(seat){
    c+=base*cold*(.54+.36*pass)*ao;
    float run=g((P.x+.46*P.y-79.*time+43.)/12.);
    c+=vec3(1.,.51,.22)*(.15+.62*run)*pow(max(dot(n,normalize(vec3(-.72,.59,.65))),0.),4.);
    c+=sunset*(.042+.076*pass)*smoothstep(2.,33.,P.y);
    if(K==6) {
      vec2 uv=vec2(P.x/5.5,P.y/7.55);
      float seam=min(abs(sin((uv.x+uv.y)*3.1416)),abs(sin((uv.x-uv.y)*3.1416)));
      c*=.47+.57*smoothstep(.04,.44,seam);
    }
 }
""",
    )
    .replace(
        "g(dst*4.)*.18+1.66*(1.-smoothstep(.14,.16,dst))",
        "g(dst*3.)*.085+.47*g(length(q*vec2(3.1,8.)))",
    )
    .replace(
        "c=vec3(.022,.048,.095);",
        "c=vec3(.033,.077,.156)+vec3(.16,.095,.03)*g((pt.y-49.)/12.);",
    )
    .replace(
        "float j=style<.5?0.:smoothstep(.83,1.08,time);",
        "float j=style<.5?0.:smoothstep(.035,.38,time);",
    )
    .replace(
        "float a=.042*j,b=.015*(j-smoothstep(1.08,1.38,time));", "float a=.155*j,b=0.;"
    )
)
macro = track(
    (0, -15, 25.0, 20.0, 2.4, 17.4, 1.6, 54, -13),
    (0.67, -2, 31.0, 17.0, 0.25, 17.4, 0.15, 54, -2),
    (1, 5, 39.0, 20.0, -0.8, 17.0, 0, 58, 4),
)
wide = track(
    (0, -21.0, 42.0, 76.0, 1.6, 16.3, 0.0, 67, 5),
    (0.34, -11.0, 44.0, 76.0, -2.0, 16.8, 1.0, 68, 1.4),
    (0.77, 5.0, 51.0, 72.0, -2.0, 15.1, -1.7, 66, -2.0),
    (1, 13.0, 61.0, 58.0, -2.8, 14.0, -3.0, 65, -6.0),
)


def shot(g, i):
    close = i < 79
    f = i - (54 if close else 99)
    t = f / 30
    u = f / (24 if close else 43)
    cam = (macro if close else wide)(u)
    j = 0 if close else S(t, 0.035, 0.38)
    hit = 0 if close else j - S(t, 0.38, 0.54)
    a = max(0, t - 0.32)
    flex = 0 if close else j * math.cos(15 * a) * math.exp(-3.2 * a)
    swing = 0 if close else S(t, 0.11, 0.39) * math.cos(10 * a) * math.exp(-2.2 * a)
    cam += A(
        [
            hit * 2,
            0.24 * math.sin(21 * t),
            -hit * 2.7,
            hit * 1.1,
            1.83 * flex,
            0,
            hit * 1.9,
            -2.2 * flex,
        ]
    )
    g.look(t, cam, 0 if close else 1)
    g.vp[2] = g.vp[3] * (301 / 299)
    g.vp[2, 3] -= 600 / 299
    g.p["vp"].write(g.vp.T.copy().tobytes())
    g.p["focus"].value = float(
        np.linalg.norm(cam[:3] - cam[3:6]) - (0.3 if close else 2.6)
    )
    delta = A(
        [
            2.4 - 5.8 * j - 0.83 * flex,
            -0.06 + 0.18 * abs(flex),
            3.7 - 7.9 * j - 0.57 * flex,
        ]
    )
    g.p["moveBag"].value = tuple(delta)
    g.p["flex"].value = flex
    g.p["swing"].value = swing
    for k, tex in g.textures.items():
        tex.use(k)
    g.shade.use(4)
    g.p["part"].value = 0
    g.draw("car")
    base = pose(*delta, rz=0.012 * flex, ry=0.155 * j + 0.018 * flex)
    g.p["part"].value = 1
    g.draw("bag", base)
    g.p["part"].value = 2
    g.draw("load", base)
    for n, key in enumerate(("left", "right")):
        lag = max(0, t - 0.064 - 0.065 * n)
        rebound = max(0, lag - 0.27)
        slip = 0 if close else S(lag, 0, 0.27) * math.exp(-3.9 * rebound)
        shift = slip * math.cos(12 * rebound)
        g.draw(
            key,
            base
            @ pose(
                (1.38 - 0.6 * n) * shift,
                0.64 * slip + 0.09 * abs(flex),
                1.22 * shift,
                ry=(0.13 - 0.23 * n) * shift,
                rz=(0.033 - 0.058 * n) * slip,
            ),
        )
    return g.finish(g.w / 1080)


def studio(w):
    g = rig.studio(w, 1)
    block = rig.stacks()
    for key in ("left", "right"):
        part = rig.Mesh()
        part.items = [block.items.pop()]
        g.store(key, part)
    g.store("load", block)
    return g


if __name__ == "__main__":
    ids = list(map(int, sys.argv[1:]))
    g = studio(540 if ids else 1080)
    for i in ids or [*range(54, 79), *range(99, 143)]:
        assert cv2.imwrite(
            str(cache / f"{'L' if ids else 'F'}{i}.jpg"), shot(g, i), [1, 99]
        )
        if i % 10 == 0:
            print(i, flush=True)
