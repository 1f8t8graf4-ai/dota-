"""Quays on the Moskva, an arched bridge, two angles at blue hour."""

from lens import *
import art

SH = """
void main(){
 vec3 n=normalize(N);vec3 v=normalize(eye-P);
 float dist=length(eye-P);
 vec3 c=C*(.52+.22*max(0.,n.y)+.11*dot(n,normalize(vec3(-1.,1.,.5))));
 if(K==1 || K==3){
    vec2 grid=uv*vec2(max(4.,round(length(dFdy(uv))*.0+8.)),11.);
    vec2 cell=fract(grid);
    float h=noise(floor(grid)+vec2(C.r*173.,C.g*362.));
    float lit=step(.24,cell.x)*step(cell.x,.76)*step(.25,cell.y)*step(cell.y,.9);
    c*=1.-.21*step(.91,cell.y);
    c=mix(c,mix(vec3(.135,.15,.22),vec3(1.,.61,.26)*1.14,smoothstep(.72,.86,h)),lit*abs(1.-n.y));
    if(K==3)c+=vec3(.69,.31,.09)*g(uv.y*1.72);
 }
 if(K==4)c=C*2.7;
 if(K==6)c=texture(ink,uv).rgb*.95;
 if(K==7){
    float z=noise(P.xz*vec2(2.6,17.)+time*.6)-.5;
    float x=P.x+z*.55;
    c=vec3(.075,.105,.191)+vec3(.21,.125,.11)*g((x+3.)*.087);
    c+=vec3(1.,.53,.14)*g((abs(x)-7.62)*.91)*(.36+.51*noise(floor(P.zx*vec2(42.,2.))));
    c+=vec3(1.,.37,.11)*(.34+.6*z)*g((P.z-1.+.7*z)*.62);
    c+=vec3(1.,.53,.21)*(.72+.81*z)*g((x+2.9+z)*1.4)*g((P.z+18.)*.047);
    c+=z*.042;
 }
 if(K==10)c=C*(.91+.28*sin(P.y*.7));
 c=mix(c,vec3(.49,.39,.49),K==6?0.:1.-exp(-dist*.006));
 pix=vec4(c,1.);
}"""


def town():
    m = Mesh()
    b = m.box
    m.plane((-49, 25, -118), (358, 0, 0), (0, -171, 0), "ffffff", 6)
    b((0, -0.21, 0), (26, 0.4, 142), "2a4563", 7)
    rng = np.random.default_rng(445)
    for side in (-1, 1):
        b((side * 31, 0.38, 0), (46, 1.1, 126), "364056")
        for sx in [8.14, 11.42]:
            b((side * sx, 1.05, 0), (0.07, 0.37, 126), "c38b63")
            b((side * sx, 1.23, 0), (0.09, 0.043, 126), "ee8f49", 4)
        for z in np.arange(-46, 33, 1.99):
            for x in [8.31, 11.54]:
                b((side * x, 1.59, z), (0.041, 1.25, 0.04), "182434")
                orb(m, (side * x, 2.25, z), (0.075, 0.087, 0.07), "ffac53", 4, 4)
            h = rng.uniform(0.31, 0.77)
            orb(m, (side * 12.38, 1.5, z), (0.64, h, 0.81), "183439", 0, 4)
        for i in range(4):
            for j in range(20):
                z = -51 + j * 4.52 + 1.23 * (i % 2)
                x = side * (15.9 + 5.88 * i)
                if (side < 0 and z < -14 and z > -40 and i < 2) or abs(z) < 3.0:
                    continue
                h = rng.uniform(2.1, 4.87) + 1.4 * i
                col = rng.choice(
                    ["ac8873", "d3b88a", "505879", "816859", "5d6a80", "7784a6"]
                )
                b((x, h * 0.5 + 0.9, z), (4.33, h, 4.12), col, 1)
                b((x, h + 1.02, z), (4.49, 0.28, 4.22), "282d49")
                b((x + 1.2, h + 1.51, z), (0.71, 1, 0.43), "35405b")
    # high-rise with stepped wings and a crown
    x, z = -17.32, -26.44
    for s in [-1, 1]:
        for j in range(4):
            xx = x + s * (3.0 + j * 1.31)
            h = 11.0 - j * 2.0
            b((xx, h * 0.5 + 0.8, z), (2.37, h, 4.39), "ead1ab", 3)
            b((xx, h + 0.94, z), (2.44, 0.15, 4.49), "f4b65f", 4)
            if j == 0:
                m.turn(
                    (xx, h + 1.0, z),
                    [(0.82, 0), (0.4, 1.3), (0.04, 3.54)],
                    "d8b073",
                    3,
                    4,
                )
    for y1, y2, w in [
        (1, 12, 5.19),
        (12, 15, 4.51),
        (15, 17, 3.91),
        (17, 18.3, 2.57),
        (18.3, 19.5, 1.87),
    ]:
        b((x, (y1 + y2) * 0.5, z), (w, y2 - y1, w), "f4d2a3", 3)
        b((x, y2, z), (w + 0.11, 0.12, w + 0.11), "ffd086", 4)
        for dx in np.linspace(-w / 2, w / 2, int(w * 1.34)):
            b(
                (x + dx, (y1 + y2) * 0.5, z + w / 2),
                (0.104, y2 - y1, 0.23),
                "f4c578",
                10,
            )
    m.turn(
        (x, 19.5, z),
        [(0.95, 0), (0.421, 1.5), (0.09, 3.81), (0.033, 5.0)],
        "ffb84f",
        4,
        6,
    )
    orb(m, (x, 24.45, z), (0.15, 0.16, 0.15), "ffe681", 4, 5)
    for j in range(102):
        xx = rng.uniform(-22, -12.1)
        zz = rng.uniform(-20, -8.0)
        orb(m, (xx, 1.79, zz), (0.75, rng.uniform(0.64, 1.68), 0.85), "152937", 0, 4)
    for zc in np.arange(-52, 39, 2.4):
        b((-9.8, 0.949, zc), (0.029, 0.012, 0.69), "96968c")
        b((9.8, 0.949, zc), (0.029, 0.012, 0.69), "96968c")
    # bridge deck above the quay, uninterrupted lanes below
    for z in [-6, -4.04]:
        for j in range(3):
            a = -7.99 + j * 5.333
            t = np.linspace(0, pi, 24)
            p = np.stack(
                [a + 2.665 + 2.66 * np.cos(t), 0.1 + 2.94 * np.sin(t), t * 0 + z], -1
            )
            m.grid(np.stack([p, p * A([1, 0, 1]) + A([0, 3.38, 0])]), "373140")
            if z > -5.0:
                m.pipe(p, 0.049, "efa454", 4, 6)
                m.grid(np.stack([p, p - A([0, 0, 1.96])]), "442939")
            b((a, 0.68, z), (0.47, 1.25, 0.23), "2c2d39")
        b((0, 3.58, z), (45, 0.08, 0.07), "ffb257", 4)
    b((0, 3.4, -5.01), (45, 0.34, 1.98), "2b3240")
    for x in np.arange(-20, 21, 2.82):
        b((x, 4.03, -4.1), (0.038, 1, 0.035), "111827")
        orb(m, (x, 4.57, -4.1), (0.08, 0.071, 0.074), "ffb64b", 4, 5)
    return m


def cars(left):
    rng = np.random.default_rng(22 + left)
    m = Mesh()
    for x in [-10.45, 9.12] if left else [-9.12, 10.45]:
        for z in np.arange(-55.0, 38.0, 2.97):
            z = z + rng.uniform(-0.72, 0.72)
            m.box(
                (x, 1.115, z),
                (0.37, 0.23, 0.875),
                rng.choice(["16182a", "adaaaa", "6a1a1b"]),
            )
            for side in [-1, 1]:
                m.box(
                    (x, 1.124, z + 0.45 * side),
                    (0.28, 0.11, 0.031),
                    "ff1709" if side == (1 if left else -1) else "e6f4ff",
                    4,
                )
    return m


if __name__ == "__main__":
    test = "test" in sys.argv
    g = Stage(SH, 360 if test else W)
    g.store("city", town())
    g.tex(0, art.city())
    g.store(0, cars(0))
    g.store(1, cars(1))
    for k in range(2):
        if not test:
            w = Writer(f"river{k}")

        for f in [0, 27, 64] if test else range(66):
            p = f / 66
            if k:
                v = [
                    5.0 - 4.7 * p,
                    11.2 + 1.5 * p,
                    23.0 - 12 * p,
                    -9.8 - 2.2 * p,
                    5.3 + p * 3,
                    -18,
                    53,
                    -3 + 3 * p,
                ]
            else:
                v = [
                    -2.26 + 5.8 * p,
                    5.31 + 5.1 * p,
                    10.36 - 8.1 * p,
                    -11.0 - 4.21 * p,
                    6.1 + 2.02 * p,
                    -21.0,
                    60,
                    2 - 5 * p,
                ]
            g.look(f / 30, v)
            g.draw("city", tex=0)
            g.draw(k, pose(z=p * (9 if k else -9)))
            g.draw(1 - k, pose(z=p * (-9 if k else 9)))
            im = g.finish(0.85)
            if test:
                save("river" + str(k), f, im)
            else:
                w.put(im)
        if not test:
            w.finish()
