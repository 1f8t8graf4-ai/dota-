"""An empty section turns over the spine of the book. Match the signature stroke-for-stroke."""

from sets import *
import closing as c, models
from bank import contract
from PIL import ImageFont
from scipy.interpolate import PchipInterpolator

SH = """
uniform float shade,drop;
void main(){
 vec3 n=normalize(N),v=normalize(eye-P);
 float nv=dot(n,v);
 vec3 c=texture(ink,uv).rgb;
 float l=.52+.66*abs(dot(n,normalize(vec3(-.25,1.,.36))));
 float shadow=.8+.24*g(length((P.xz-vec2(.36,.1))*.99));
 float y=P.y;
 float focus=1.-.145*g((P.z+.72*P.x+1.86-.48*time)*4.5);
 float fiber=noise(uv*vec2(2083.,2540.))-.5;
 if(K==4){
   c=vec3(.076,.056,.055)+.016*fiber+.009*vec3(.53,.44,.28)*sin(P.x*173.+sin(P.z*3.1));
   c+=vec3(.165,.084,.026)*g((P.x+1.34+.42*P.z)*1.2);
   c*=1.-.74*g(9.*max(0.,max(abs(P.x-.1)-1.,abs(P.z-.05)-1.34)));
 }else if(K==1){
   float edge=pow(1.-abs(nv),4.);
   c=C*(.52+.64*abs(n.y))+.18*edge+.41*pow(max(0.,dot(n,normalize(vec3(.4,.8,-.4)))),23.);
 }else{
   if(K==3 && nv>0.)c=vec3(.79,.81,.82);
   c=c*(l*focus*shadow-.34*g((P.x+1.)*7.));
   if(y<.09)c*=1.-.39*shade*g((P.x*.15-P.z+.83-time*.39)*1.45);
   c+=.015*fiber;
   c*=1.-.79*drop*g((P.x-.71+(P.z-.25)*.46)*15.)*g((P.z-.25)*2.1);
 }
 pix=vec4(c,1.);
}"""
path = track(
    (0, -0.26, 3.82, 0.88, 0, 0, -0.09, 55, -4),
    (33, 0.37, 3.28, 0.97, 0.0, 0, -0.22, 57, 1.9),
    (60, 0.71, 3.66, 1.07, -0.03, 0, 0.03, 56, 4.7),
    (77, 0.18, 3.32, 1.31, -0.03, 0, 0.43, 57, 1.7),
    (95, -0.25, 1.99, 1.55, -0.33, 0, 0.76, 52, -3.3),
    (117, -0.45, 1.99, 1.39, -0.35, 0, 0.91, 55, -1.7),
    (130, -0.36, 2.1, 1.36, -0.29, 0, 0.73, 55, -1.7),
    (143, -0.04, 3.54, 1.1, 0.01, 0, -0.04, 55, 1.8),
    (165, -0.18, 3.04, 0.96, 0.0, 0, -0.08, 58, 2.2),
)


def render():
    g = Stage(SH)
    m = Mesh()
    m.plane((0, -0.008, 0), (13, 0, 0), (0, 0, 15), "ffffff", 4)
    g.store("walnut", m)
    m = Mesh()
    m.plane((0, 0, 0), (2, 0, 0), (0, 0, 2.686), "ffffff", 2)
    g.store("leaf", m)
    g.store("pen", models.pen())
    for key in ["blank", "resign", "contract", "marked"]:
        img = Image.fromarray(c.stock(key)[:, :, ::-1])
        if key == "blank":
            img = Image.fromarray(
                cv2.add(np.asarray(img), np.full((1880, 1400, 3), (7, 13, 22), "uint8"))
            )
        g.tex(key, img)

    def page(i):
        t = i / 30
        g.look(t, path(i))
        g.p["shade"].value = 1.0 - S(i, 62, 81)
        g.p["drop"].value = S(i, 147, 153)
        g.draw("walnut", tex="contract")
        g.draw("leaf", pose(0, 0.01, 0, ry=0.049), "marked" if i >= 96 else "contract")
        # The figures flip away from right to left, progressively exposing the page below.
        for k in range(4):
            q = S(i, 4 + 16 * k, 31 + 16 * k)
            if q >= 1:
                continue
            X, Z = np.meshgrid(np.linspace(0, 2, 70), np.linspace(-1.343, 1.343, 12))
            bend = (
                np.clip(q - 0.18 * np.sin(pi * q) * X + 0.05 * np.sin(pi * q) * Z, 0, 1)
                * pi
            )
            z = 0.005 + Z
            x = -1.0 + X * np.cos(bend)
            y = X * np.sin(bend) * 0.73
            m = Mesh()
            m.grid(np.stack((x, y, z), -1), "ffffff", 3)
            g.store("turn", m)
            g.draw(
                "turn",
                pose(-0.017, 0.041 + (4 - k) * 0.009, -0.043, ry=-0.035),
                "blank",
            )
            for o in g.objects.pop("turn"):
                o.release()
        s = S(i, 125, 144)
        if s > 0:
            g.draw(
                "leaf",
                pose(
                    -0.015 + 2.84 * (1 - s),
                    0.045,
                    0.04 - 0.38 * (1.0 - s),
                    ry=-0.037 + 0.23 * (1 - s),
                ),
                "resign",
            )
        if i >= 138:
            u = S(i, 138, 150)
            bounce = (
                0.062 * abs(sin((i - 150) * 0.589)) * np.exp(-0.166 * max(i - 150, 0))
                if i >= 150
                else 0
            )
            g.draw(
                "pen",
                pose(
                    0.714,
                    0.098 + 0.94 * (1.0 - u) + bounce,
                    0.25,
                    ry=-0.406 - 0.4 * (1 - u),
                    rx=pi / 2,
                )
                @ scale(6.6),
            )
        return g.finish(0.165)

    output("file", 166, page)


if __name__ == "__main__":
    render()
