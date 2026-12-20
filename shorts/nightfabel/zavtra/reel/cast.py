from art import *

gold = "d69a4e"
metal = "bac7cd"
black = "161822"
ivory = "fdf6e7"


def phone():
    box(0, 0, 0, 6.6, 13, 0.85, metal, 2, 0.34)
    box(0, 0, 0.4, 6.45, 12.95, 0.18, "13151b", 5, 0.08)
    box(0, 0.15, 0.51, 5.94, 9, 0.04, "ffffff", 6, tex=paper("call"))
    box(0, 5.51, 0.51, 1.42, 0.19, 0.07, "7c838c", 2)
    ball(-1.3, 5.48, 0.5, 0.31, 0.31, 0.08, "587899", 2)
    ball(0, -5.43, 0.5, 1.28, 1.28, 0.06, "444952", 2)
    box(0, -5.43, 0.55, 0.49, 0.49, 0.04, "e6e2d9", 2)
    box(0, -5.43, 0.58, 0.40, 0.4, 0.04, "242a30")
    for j in (1, 2.4):
        box(-3.33, j, 0, 0.12, 0.66, 0.54, metal, 2)
    box(0, 0, -0.43, 6.44, 12.93, 0.12, "202735", 2)
    ball(0, 0.87, -0.57, 1.65, 2, 0.08, metal, 2)
    ball(0.48, 2, -0.57, 0.51, 0.73, 0.11, metal, 2)
    ball(2.17, 5.1, -0.54, 0.72, 0.72, 0.15, "05080e")


def arm(p, e, w, cloth, skin, side, style="desk"):
    light = "dedfda" if cloth != "ede2cd" else "fff9f2"
    tube(p, e, 7.8, cloth, 3, squircle, 18)
    ball(*e, 13, 13, 13, cloth, 3)
    v = norm(A(w) - e)
    end = A(w) - v * 2.7
    tube(
        e,
        end,
        6.35,
        cloth,
        3,
        (
            (-1, 0),
            (-0.98, 0.83),
            (-0.83, 1),
            (-0.4, 1.02),
            (0.12, 0.95),
            (0.72, 0.86),
            (0.97, 0.83),
            (1, 0),
        ),
        18,
    )
    tube(end - v * 0.95, w, 4.91, light, 3)
    if side == 1 and style == "desk":
        tube(A(w) - v * 0.71, A(w) + v * 1.1, 4.42, black, 5)
        ball(*A(w) + xyz(0, 4, 0.3), 5, 1.8, 5, gold, 2)
        ball(*A(w) + xyz(0, 4.85, 0.3), 4, 0.2, 4, black, 2)
    with at(
        *w,
        a=-side * 47 if style == "desk" else 0,
        b=-72 if style == "ear" else 0,
        d=side * 6
    ):
        ball(0, 0, 3.8, 8.5, 4.24, 10.4, skin, 0, squircle)
        for j in range(4):
            x = side * (j - 1.5) * 1.97
            z = [13.5, 14.4, 13.4, 11.8][j]
            tube((x, -0.15, 5.5), (x * 1.13, -1.05, z), 1.01, skin, 0, squircle)
            ball(x * 1.11, -0.14, z - 1.39, 1.29, 0.34, 1.56, "f1be9e")
        tube((-side * 2, 1.14, 2), (-side * 5.61, 0.62, 8.04), 1.54, skin, 0, squircle)


def man(k, t, ink, speak=False, mood=False, call=False, action=0, run=False):
    # Seated at origin, writing surface y=0, face y=46
    v = k == "v"
    m = k == "m"
    boss = k == "b"
    cloth = {"x": "213553", "b": "303545", "v": "294963", "m": "ede2cd"}[k]
    hair = {"x": "382425", "b": "b6b9b9", "v": "bf772c", "m": "9d6044"}[k]
    skin = "f3b583" if not m else "ecaa79"
    tie = "982a3a" if k in "vb" else "23304b"
    blink = (t + 0.25) % 2.11 < 0.10
    talk = int(1.6 + 1.29 * sin(24 * t)) if speak else 0
    lift = sin(t * 3) * 0.51
    ball(
        0,
        4,
        0,
        52 if boss or m else 48,
        52,
        29,
        cloth,
        3,
        (
            (-1, 0),
            (-1, 0.94),
            (-0.5, 0.9),
            (0.1, 0.94),
            (0.58, 1),
            (0.78, 0.93),
            (0.9, 0.61),
            (1, 0),
        ),
    )
    tube((0, 22, 0), (0, 35, 0), 6.2, skin)
    with at(0, 16, 12, b=9):
        box(0, 0, 0, 15, 20, 3, "f3eee1", 3)
        if not m:
            box(0, -4, 2, 4, 23, 1, tie, 3)
            with at(0, 6, 2, d=45):
                box(0, 0, 0, 5, 5, 2, tie, 3, 0.6)
        for l in (-1, 1):
            with at(l * 7, 8, 2, d=l * 31):
                box(0, 0, 0, 8, 9, 1, ivory, 3, 0.15)
            with at(l * 10, 0, 2, d=-l * 23):
                box(0, 0, 0, 8, 25, 2, cloth, 3, 0.55)
                box(-l * 3.55, 0, 1.05, 0.17, 24, 0.12, "fffcdf" if m else "697184", 3)
                with at(l * 3, 6, 1, d=29 * l):
                    box(0, 0, 0, 6, 9, 1.3, cloth, 3, 0.42)
        box(16, 0, 0, 8, 1, 1.5, ivory, 3)
    with at(
        0,
        46 + lift,
        2,
        a=sin(t * 2) * 3 + (-3 if call else 0),
        b=(6 if mood else -1) + sin(t * 5) * 2,
        d=4 * sin(t * 2.2),
    ):
        if ink:
            box(0, 1, 6, 38, 43, 1, "ffffff", 6, tex=face(k, blink, talk, int(mood)))
        else:
            ball(0, 1, 0, 36, 35, 33, skin, 0, squircle, 44)
            for l in (-1, 1):
                ball(l * 17, -2, 0, 5, 8, 5, skin)
                ball(l * 18, -2, 1.7, 2.2, 5, 2, "be7555")
                with at(a=l * 21):
                    ball(
                        0,
                        -1.46,
                        16.23,
                        1.88,
                        0.52 if blink else 3.84,
                        1.19,
                        "271d21",
                        0,
                        squircle,
                    )
                    if not blink:
                        ball(-0.24, -0.56, 16.83, 0.51, 0.51, 0.22, "efdfbd")
                    with at(0, 3.09, 16.28, d=l * (18 if mood else -6)):
                        box(
                            0,
                            0,
                            0,
                            5.62,
                            1.24,
                            0.99,
                            hair if boss else "4a281a",
                            3,
                            0.44,
                        )
            for j in range(9):

                def pt(j):
                    return (
                        j - 4,
                        -8.6 + (0.79 if not mood else -0.68) * ((j - 4) / 4) ** 2,
                        16.55 - 0.53 * ((j - 4) / 4) ** 2,
                    )

                if j:
                    tube(pt(j - 1), pt(j), 0.43, "542117")
            if talk:
                ball(0, -8.95, 16.51, 6, talk * 1.68, 1.07, "522123")
            if k in "mx":
                for j in range(44):
                    a = radians((j % 15 - 7) * 6 + 1)
                    y = -10.8 - (j // 15) * 1.44 + abs(sin(a)) * 2
                    ball(
                        16.55 * sin(a),
                        y,
                        15.4 * cos(a) - 0.36 * (j // 15),
                        0.41,
                        0.4,
                        0.4,
                        "864f39",
                        0,
                        sphere,
                        6,
                    )
            if not m:
                ball(0, 12, -2, 38, 17, 34, hair, 7, squircle, 42)
                ball(0, 3, -10, 36, 23, 17, hair, 7, squircle)
                for j in (-1, 1):
                    ball(j * 16.99, 5, 1, 4, 15, 10, hair, 7, squircle)
                with at(-4, 13, 9, d=14):
                    ball(0, 0, 0, 30, 13, 18, hair, 7, squircle, 32)
                    for j in range(-5, 6):
                        tube(
                            (j * 1.65 - 3, -3, 6.04),
                            (j * 1.65 + 1, 3, 6.05),
                            1.09,
                            hair,
                            7,
                            squircle,
                        )
                with at(12, 11, 8, d=-23):
                    ball(0, 0, 0, 13, 12, 16, hair, 7, squircle)
            if m:
                for j in range(13):
                    a = radians((j - 6) * 4)
                    ball(
                        16.1 * sin(a),
                        -6.9 - 0.76 * abs(j - 6) / 6,
                        16.3 * cos(a),
                        1.41,
                        0.84,
                        0.83,
                        "6f4533",
                    )
            if boss:
                for l in (-1, 1):
                    for j in range(24):

                        def rim(a):
                            return (
                                l * 6.6 + 5.25 * cos(a * pi / 12),
                                -1.4 + 4.54 * sin(a * pi / 12),
                                17.6,
                            )

                        tube(rim(j), rim(j + 1), 0.23, black, 2)
                box(0, -1, 17.6, 3, 0.4, 0.4, black, 2)
    for l in (-1, 1):
        p = (l * 19, 18, 1)
        if call and l == 1:
            with at(
                14.6 if not ink else 11.6, 46, 15 if not ink else 9, a=-28, b=-7, d=10
            ):
                with at(0, 0, 0, a=180):
                    stack[-1] = stack[-1] @ np.diag([1.52, 1.52, 1.52, 1])
                    phone()
            arm(
                p,
                (35, 10, 19),
                (17 if not ink else 13, 32, 16 if not ink else 10),
                cloth,
                skin,
                l,
                "ear",
            )
        elif run:
            a = sin(16 * t) * l
            e = (l * 27, -3, 8 * a)
            w = (l * 19, 7 + 14 * a, 22 + 10 * a)
            tube(p, e, 7.3, cloth, 3, squircle)
            tube(e, w, 5.9, cloth, 3, squircle)
            with at(*w, d=l * 31):
                ball(0, 2, 1, 10, 10, 9, skin, 0, squircle)
                for j in range(4):
                    ball((j - 1.5) * 2, 2, 4.52, 2.1, 6, 2.9, skin, 0, squircle)
                with at(-l * 2.5, 4, 5, d=l * 57):
                    ball(0, 0, 0, 2.8, 7.3, 2.9, skin, 0, squircle)
        else:
            lead = action if l < 0 else 0
            arm(
                p,
                (l * 32, 7, 18),
                (l * (21 - 7 * lead), 3.37 + 1.3 * sin(lead * pi), 33 + 16 * lead),
                cloth,
                skin,
                l,
            )
