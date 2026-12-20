"""Opt-in opening for Rush. Driver lane is y=-5.4 m. All distances in metres."""

import sys
import random
from math import sin, cos, pi
import cv2
import numpy as np
from fleet_plus import fleet, _PROFILES
import street
import cut

types = []


def flow():
    # Order is intentional. The camera overtakes the yellow cab first.
    types.clear()
    r = random.Random(755)
    palette = "304766 9e3030 687678 b6c0bf 2b394b 937f64 202c3c 315852".split()
    vehicles = []
    for lane, start, speed, sequence in [
        (-1, 10, 8.3, "taxi wagon sedan compact sedan van wagon"),
        (-3, 17, 7.8, "compact sedan van taxi bus wagon sedan"),
        (-2, 91, 10.1, "sedan wagon compact van sedan"),
        (1, 8, -12, "sedan compact wagon taxi sedan wagon"),
        (2, 17, -10.6, "compact van sedan wagon compact taxi"),
        (3, 5, -8.8, "taxi bus wagon compact sedan van"),
    ]:
        x = start
        while x < 298:
            for body in sequence.split():
                paint = {"bus": "366f89", "van": "a7aaac", "taxi": "ec9822"}.get(
                    body, r.choice(palette)
                )
                types.append(body)
                vehicles.append(
                    (
                        x,
                        (
                            lane * 3.6 / 2
                            if abs(lane) == 1
                            else (abs(lane) * 3.6 - 1.8) * np.sign(lane)
                        ),
                        speed + r.uniform(-0.58, 0.58),
                        paint,
                    )
                )
                x += r.uniform(15.8, 23.5) + (4 if body == "bus" else 0)
    # Verify bumper clearance on the entire accelerated shot, including shutter samples.
    for t in np.linspace(-0.01, 4.35, 263):
        lanes = {-5.4: [(t * (6.4 + 3.45 * t), 2.65)]}
        for (x, y, v, _), k in zip(vehicles, types):
            lanes.setdefault(round(y, 1), []).append((x + v * t, _PROFILES[k][0]))
        for line in lanes.values():
            assert all(b - a - h - k > 3.0 for (a, h), (b, k) in zip(line, line[1:]))
    return vehicles


def lamps(idx, s):
    length, beam = _PROFILES[types[idx]][:2]
    return length + 0.083, beam * 0.77, 0.76 if types[idx] == "bus" else 0.66


def vertex(src):
    return src.replace(
        "uniform mat4 proj;", "uniform mat4 proj;uniform float clock;"
    ).replace(
        "gl_Position=proj*vec4(p,1);",
        """
        if(K>=4 && K<=9){
            float dir=K>=7?-1.:1.;
            float phase=clock*6.2 + p.y*7.;
            P.x+=dir*clock*1.14;
            P.z+=.021*cos(phase*2.);
            if(K==5||K==8)P.x+=sin(phase)*max(0.,1.04-p.z)*.37;
            if(K==6||K==9)P.x-=sin(phase)*max(0.,1.04-p.z)*.37;
        }
        gl_Position=proj*vec4(P,1);""",
    )


def facade(src):
    return (
        src.replace(
            "float h=rnd(floor(a)+floor(P.xy/40));",
            """float h=rnd(floor(a)+floor(P.xy/40)+floor(P.z*0.02));
        if(P.x>270.) h*=.86;""",
        )
        .replace("if(h>.655)", "if(h>.70)")
        .replace("else if(h<.13)", "else if(h<.071)")
        .replace(
            "if(q.y>.76",
            """if(h>.6 && q.y>.23+.56*fract(51.*h)) c*=.47;
        if(abs(q.y-.598)<.018)c*=.38;
        if(q.y>.76""",
        )
        .replace(
            "float a=sin(UV.x*7.+P.x);",
            """float a=sin(UV.x*7.+P.x);
        c*=.82+.17*cos(UV.x*3.1);
        if(mod(UV.y,.64)<.041)c*=.34;
        if(fract(UV.x*3.)<.47&&UV.y<1.6)c*=.58;""",
        )
        .replace(
            "fog*=.58;c+=vec3(.39,.18,.044)*smoothstep(20.,90.,P.z);",
            """fog*=.43;
                 c+=vec3(.32,.147,.025)*(.44+.56*cos((P.y-4.)*.52))*smoothstep(19.,76.,P.z);
                 if(K==1)c*=.86+.14*cos(P.y*1.78);""",
        )
    )


def surface(src):
    return (
        src.replace("uniform float run;", "uniform float run;uniform vec4 cars[14];")
        .replace(
            "float grit=hash(floor(p*160.));",
            """float grit=noise(p*vec2(60.,42.));
        float patch=smoothstep(.22,.74,noise(p*vec2(.5,.83))+.26*n);
        float track=1.-smoothstep(.085,.218,abs(abs(mod(p.y,3.6)-1.8)-.8));
        m=mix(m,patch,.42);""",
        )
        .replace("n*.024", "n*(.019+.026*(1.-patch))")
        .replace(
            "c+=img*(.37+.53*m+.11*n);",
            """
        c+=img*(.25+.51*m+.14*n+.10*track);
        c+=vec3(.067,.079,.094)*(grit-.28)*(1.-patch)*max(.0,1.-t/25.);
        c*=1.-.18*track;
        for(int i=0;i<14;i++){
            vec4 car=cars[i];
            vec2 delta=p-car.xy;
            if(abs(delta.y)>3. || abs(delta.x)>14.)continue;
            c*=.39+.61*smoothstep(.74,1.26,length(delta/vec2(abs(car.z),car.w)));
            float d=sign(car.z)*delta.x-abs(car.z);
            if(d>0.){
                float cone=1.-smoothstep(.12,1.1+d*.16,abs(abs(delta.y)-.7));
                c+=vec3(.36,.34,.29)*cone*exp(-d*.26)*(.63+.5*m);
            }
        }""",
        )
    )


def pass_time(scene, autos, t, eye_x):
    scene.city["clock"] = t
    cars = np.full((14, 4), -1000, "f")
    ordered = sorted((a for a in autos if a[-1] >= 0), key=lambda a: abs(a[0] - eye_x))
    for j, (x, y, s, _, _, idx) in enumerate(ordered[:14]):
        L, W = _PROFILES[types[idx]][:2]
        cars[j] = x, y, s * L, W
    scene.road["cars"].write(cars.tobytes())


def cabin(ids):
    sys.path.insert(1, str(street.root / "finale"))
    import luggage

    # Amber pool from a street lamp passing the side window, cut by the B pillar.
    luggage.materials.SH = luggage.materials.SH.replace(
        "float blur=abs",
        """
        float beam=P.x-.46*P.z-.61*(P.y-17.)+ (style<.5? 37.-98.*time:59.-99.*time);
        float key=g(beam/18.)*(1.-.86*g((beam+4.)/3.3));
        float fill=g((beam+26.)/21.);
        c*=vec3(.85,.91,1.)+key*vec3(.54,.24,.035);
        c+=key*vec3(.21,.105,.034)*max(0.,dot(normalize(N),normalize(vec3(-.72,.62,.38))));
        c+=fill*vec3(.006,.021,.054)*smoothstep(4.,24.,P.y);
        float blur=abs""",
    )
    from types import SimpleNamespace

    luggage.rig.interior = SimpleNamespace(
        seat=lambda: luggage.cushion.seat(drive=True)
    )
    g = luggage.studio(540 if ids else 1080)
    for i in ids or [*range(54, 79), *range(99, 143)]:
        save("test" if ids else "rseat", i, luggage.shot(g, i))


def save(name, i, im):
    assert cv2.imwrite(str(street.tmp / f"{name}{i}.jpg"), im, [1, 99])
    if i % 10 == 0:
        print(name, i, flush=True)


def block(box, q, rod, glow, x, s, i, z):
    r = random.Random(310 + i + 55 * s)
    # Iron balconies, side-lit fluting, and shop awnings.
    for j in range(3):
        X = x + 7 * (j - 1)
        if (j + i) % 3 == 0:
            for h in range(7, int(z) - 2, 6):
                box(X, 15.95 * s, h, 4.7, 1.66, 0.19, "778596", "66584d")
                box(X, 15.14 * s, h + 0.93, 4.66, 0.064, 0.08, "bec4bb")
                for k in range(12):
                    box(X - 2.2 + k * 0.4, 15.14 * s, h, 0.042, 0.054, 0.92, "273146")
        if (i + j + s) % 3 != 0:
            c = ("80252b", "194043", "25223d", "323853")[(j + i) % 4]
            for k in range(14):
                a = X - 3.15 + 0.45 * k
                b = a + 0.45
                tone = c if k % 2 else ("e49f66" if i % 2 else "756158")
                q(
                    (a, s * 16.36, 3.27),
                    (b, s * 16.36, 3.27),
                    (b, s * 14.9, 2.77),
                    (a, s * 14.9, 2.77),
                    tone,
                )
                box(a + 0.225, s * 14.9, 2.59, 0.45, 0.08, 0.19, tone)
    for dx in [-9.95, 9.95]:
        box(x + dx, 16 * s, 4.75, 0.46, 1.7, z - 4.45, "777584", "3c455f")
        box(x + dx, 15.14 * s, 4.75, 0.055, 0.05, z - 4.45, "cda879")
    if i % 3 == 0:
        # Cantilevered transit shelter and a backlit street map.
        box(x, s * 12.98, 2.85, 5.4, 2.4, 0.17, "53657a", "777e92")
        box(x, s * 12.98, 2.78, 5.18, 2.23, 0.085, "a4f3fc", "d5ffff")
        for a in [-2.46, 0, 2.46]:
            box(x + a, s * 13.9, 0.2, 0.11, 0.11, 2.7, "131929")
        box(x, s * 13.55, 0.64, 4, 0.46, 0.14, "c0864b")
        box(x - 2.47, s * 12.95, 0.36, 0.15, 1.86, 2.36, "142035", "90cfd4")
        for k in range(11):
            a = s * 12.95 + r.uniform(-0.48, 0.48)
            rod((x - 2.56, a - 0.28, 0.6), (x - 2.56, a + 0.19, 2.55), 0.024, "47739a")
        glow(x - 2.69, 12.95 * s, 1.51, 2.27, "65bded")
    # Uneven autumn trees on the kerb, branches visible through gaps in foliage.
    for dx in [-6.4, 6.6]:
        X, Y = x + dx, 12.28 * s
        box(X, Y, 0.21, 1.28, 1.15, 0.42, "303449")
        rod((X, Y, 0.45), (X + 0.12, Y, 4.25), 0.132, "232135")
        for b in range(10):
            a = b * 2.39
            w = r.uniform(0.53, 2.05)
            u, v, h = (
                X + w * cos(a),
                Y + 0.7 * w * sin(a),
                r.uniform(4.05, 5.1) + b * 0.22,
            )
            rod((X + 0.08, Y, 2.2 + b * 0.19), (u, v, h), 0.046, "252232")
            for _ in range(4):
                U, V, H = (
                    u + r.uniform(-0.63, 0.63),
                    v + r.uniform(-0.48, 0.48),
                    h + r.uniform(-0.55, 0.55),
                )
                rad = r.uniform(0.38, 0.81)
                for k in range(5):
                    a = k * 2 * pi / 5
                    A = (U + rad * cos(a), V + rad * sin(a), H)
                    B = (
                        U + rad * cos(a + 2 * pi / 5),
                        V + rad * sin(a + 2 * pi / 5),
                        H + 0.07,
                    )
                    q(
                        (U, V, H - 0.54),
                        A,
                        (U + 0.11, V, H + 0.67),
                        B,
                        r.choice(
                            [
                                "1c2a39",
                                "233442",
                                "23383c",
                                "394544",
                                "5a5037" if b > 5 else "2c3936",
                            ]
                        ),
                    )
    # People in both directions. Each umbrella stays with its walker through reflection.
    for j in range(6):
        X = x - 9 + j * 3.47
        Y = s * (14.35 + 0.46 * (j % 2))
        K = 4 if j % 2 else 7
        coat = r.choice(["26354a", "182235", "772439", "65503d"])
        box(X, Y, 0.76, 0.44, 0.38, 1.03, coat, coat, coat, K)
        box(X, Y, 1.75, 0.205, 0.24, 0.25, "a26c57", "8f6654", "302134", K)
        for k in range(2):
            box(
                X + (k - 0.5) * 0.16,
                Y,
                0.2,
                0.15,
                0.19,
                0.81,
                "172034",
                "142139",
                "142139",
                K + 1 + k,
            )
        if j % 3:
            tone = r.choice(["bc3d29", "353054", "373947", "be772c"])
            for k in range(10):
                a = k * pi / 5
                q(
                    (X, Y, 2.28),
                    (X + 0.73 * cos(a), Y + 0.73 * sin(a), 1.99),
                    (X + 0.73 * cos(a + pi / 5), Y + 0.73 * sin(a + pi / 5), 1.99),
                    (X, Y, 2.28),
                    tone if k % 3 else "352539",
                    K,
                )


def crown(box, q, rod, glow):
    # Recessed bays, four corner turrets and a lit, narrowing spire.
    def tier(cx, cy, z, w, h, depth, gilt):
        front = cx - depth / 2
        box(cx, cy, z, depth, w, h, "63535c", "a0846b", "63596b", 1)
        for offset in (-0.96, 0):
            box(
                cx, cy, z + h + offset, depth + 1, w + 1, 0.45, "816960", gilt, "916457"
            )
        for a in range(-int(w / 6), int(w / 6) + 1):
            box(front - 0.12, cy + 3 * a, z, 0.82, 0.39, h, "413c51", "956341")
        for side in (-1, 1):
            Y = cy + side * (w * 0.5 - 1.6)
            box(front, Y, z, 3.8, 3.1, h + 1.65, "694439", "b68957")
            box(front - 1.97, Y, z + 2, 0.45, 0.48, h, "79503e", gilt)
            box(front, Y, z + h + 1, 4, 3.1, 1.3, "ab8250", gilt)
            rod((front, Y, z + h + 1.6), (front, Y, z + h + 6.6), 0.32, "f8bc6f")
            glow(front - 2.14, Y, z + h, 7, "ffaf55")

    # Close the reverse angle as well. This end is seen in the door mirror only.
    rng = random.Random(2315)
    for k in range(-6, 7):
        h = rng.uniform(18, 56)
        box(
            -77 + rng.uniform(-7, 7),
            k * 17,
            0,
            17,
            17,
            h,
            "263957",
            "423a3c",
            "243954",
            1,
        )
        if k % 2 == 0:
            rod((-73, 17 * k, h), (-73, 17 * k, h + 6), 0.19, "151d2b")
            glow(-73, 17 * k, h + 6, 3, "fc3a21")
    for s in [-1, 1]:
        for j in range(3):
            box(
                -37 - j * 13,
                23 * s,
                0,
                13,
                14,
                24 + j * 4,
                "344163",
                "28304a",
                "28334a",
                1,
            )
    tier(306, 4, 0, 124, 24, 50, "e9b56b")
    for j in range(-19, 20):
        box(280, 4 + 3 * j, 0, 2.1, 0.94, 24, "ac7251", "ddb173")
        box(278.8, 4 + 3 * j, 0.55, 0.69, 1.56, 4.55, "ac7542", "ffeab3")
    for s in [-1, 1]:
        tier(304, 4 + s * 39, 0, 29, 37, 37, "ffc163")
        tier(304, 4 + s * 33, 37, 15, 12, 25, "ffd593")
        tier(303, 4 + s * 33, 49, 9, 6, 12, "dc9e53")
        tier(307, 4 + s * 22, 0, 16, 62, 43, "ffc685")
    tier(303, 4, 18, 34, 54, 38, "ffcf79")
    tier(303, 4, 72, 25, 26, 29, "ffdb99")
    tier(303, 4, 98, 16, 11, 18, "ffc477")
    tier(303, 4, 109, 9, 8, 10, "ffdf99")
    for j in range(12):

        def pos(k, z, r):
            return 303 + r * cos(k * pi / 6), 4 + r * sin(k * pi / 6), z

        q(
            pos(j, 117, 4.7),
            pos(j + 1, 117, 4.7),
            pos(j + 1, 137, 0.52),
            pos(j, 137, 0.52),
            ("ffd893", "b27643", "764435")[j % 3],
        )
    rod((303, 4, 136), (303, 4, 144), 0.39, "ffce6b")
    for j in range(5):
        a = j * 2 * pi / 5

        def star(offset, r):
            return 303, 4 + r * sin(a + offset), 144 + r * cos(a + offset)

        q(star(0, 0), star(-pi / 5, 1.26), star(0, 3.35), star(pi / 5, 1.26), "ffcf76")
    glow(302, 4, 144, 17, "ff692e")


def plume(layer, P, f, run):
    # Spray carried off the two contact patches. Mist behind, stronger as speed increases.
    h, w = layer.shape[:2]
    rng = np.random.default_rng(358)
    n = 4100
    side = rng.choice([-1, 1], n) if f >= 202 else -np.ones(n)
    v = min(1.0, 0.51 + (f - 169) * 0.008)
    age = (rng.random(n) + (f - 169) / rng.uniform(7.0, 15.0, n)) % 1.0
    rise = rng.gamma(1.62, 0.45, n).clip(0.05, 2.4)
    d = age * rng.uniform(1.8, 6.8, n) * v
    p = (
        np.column_stack(
            (
                run - 1.65 - d,
                -5.4 + side * (0.91 + age * rng.uniform(0.09, 1.45, n) * v),
                0.04 + age * (1.0 - age) * rise * v,
                np.ones(n),
            )
        )
        @ P.T
    )
    uv = ((0.5 + p[:, :2] / p[:, 3:] * [0.5, -0.5]) * [w // 3, h // 3]).astype("i")
    mask = (
        (p[:, 3] > 0.3)
        & (uv[:, 0] > 0)
        & (uv[:, 0] < w // 3)
        & (uv[:, 1] > 0)
        & (uv[:, 1] < h // 3)
    )
    haze = np.zeros((h // 3, w // 3), "f")
    X, Y = uv[mask].T
    np.add.at(haze, (Y, X), np.square(1 - age[mask]) * v)
    haze = cv2.GaussianBlur(haze, (0, 0), w * 0.004)
    val = np.uint8(np.clip(62 * np.sqrt(haze), 0, 49))
    fog = cv2.merge([val, np.uint8(0.81 * val), np.uint8(0.76 * val)])
    cv2.add(layer, cv2.resize(fog, (w, h)), dst=layer)


def car_shader(src):
    return src.replace("uniform float angle;", "uniform float angle, radius;").replace(
        "vec2 pivot=vec2(1.49*axle,.372);",
        "vec2 pivot=radius>0.?vec2(axle,radius):vec2(1.49*axle,.372);",
    )


def wheels(p, idx, travel):
    r = _PROFILES[types[idx]][4] if idx >= 0 else 0
    p["radius"] = r
    p["angle"] = abs(travel) / r if r else travel / 0.373


def reflection(ids):
    import mirror

    scene = street.Scene(960, district=sys.modules[__name__], height=690)
    original = mirror.city

    def city(i, outer):
        if outer:
            return original(i, outer)
        x = 53 + 0.07 * i + 0.0024 * i * i
        eye = np.array([x, -4.41, 1.42 + 0.012 * sin(i * 0.58)])
        im, _, _ = scene.sample(i, (eye, eye + [-1.0, 0.0, 0.0], 64, 0.0, i / 35.0, x))
        im = cv2.cvtColor(im, cv2.COLOR_BGR2RGBA)
        im = cv2.convertScaleAbs(im, alpha=0.93, beta=2.5)
        bloom = cv2.GaussianBlur(cv2.subtract(im, (123, 116, 112, 255)), (0, 0), 12)
        im = cv2.addWeighted(im, 1, bloom, 0.24, 0)
        im[:, :, 3] = 255
        return mirror.blur(im, 5.25 - 3.68 * mirror.S(i, 11, 57))

    mirror.city = city
    for i in ids or range(63):
        save("m" if ids else "rmirror", i, mirror.frame(i))


if __name__ == "__main__":
    mode, *args = sys.argv[1:]
    ids = list(map(int, args))
    if mode == "pedal":
        sys.path.insert(1, str(street.root / "finale"))
        import first

        for i in ids or range(79, 99):
            first.shoe.throttle(i + 102, drive=True)
            save("foot" if ids else "rbody", i, first.out())
    if mode == "mirror":
        reflection(ids)
    if mode == "cabin":
        cabin(ids)
    elif mode == "road":
        scene = street.Scene(486 if ids else 1080, district=sys.modules[__name__])
        for i in ids or range(169, 300):
            save("test" if ids else "rstreet", i, scene.frame(i))
