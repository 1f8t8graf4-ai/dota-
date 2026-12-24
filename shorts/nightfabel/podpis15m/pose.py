"""Позы кисти для рисунка: перо, кулак, щепоть и счёт на пальцах.

python pose.py               считает позы счёта и дописывает их в poses.json (POD)
blender -b --factory-startup --python pose.py    сохраняет сетки поз в POD/mesh/*.npz
Кисть — та же заготовка, что в ../podpis15: форма CC0, скелет и позы свои.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podpis15"))
import numpy as np

POD = os.environ["POD"]


def count():
    from poses import FING, J, AX, HI, LO, NAILS, OFF, ang, apart, bones, fk, pt, quats, solve, u

    mm = 1000.0
    up = dict(index=(-7, 3, 5, 3), middle=(0, 1, 4, 2), ring=(7, 3, 6, 3), little=(13, 6, 8, 4))
    dn = dict(index=(0, 80, 98, 50), middle=(0, 82, 98, 52), ring=(0, 84, 96, 52), little=(-2, 86, 94, 50))

    def hold(lab, ups, on, th):
        """Большой палец лежит подушечкой на согнутых пальцах on."""
        q0 = ang(thumb=th, **{k: (up if k in ups else dn)[k] for k in FING[1:]})

        def res(q, e):
            x, n = pt("thumb", q)
            c, nn = [], []
            for k in on:
                F = fk(k, q)
                c.append(F[1][:3, :3] @ (J[k][1] * 0.45 + J[k][2] * 0.55) + F[1][:3, 3])
                nn.append(F[1][:3, :3] @ AX[k][1][0])
            c, m = np.mean(c, 0), u(np.sum(nn, 0))
            B = bones(q)
            out = list((x - (c + m * 0.0098)) * mm * 0.6) + [2.0 * (1 + n @ m)]
            return np.array(out + [0.7 * z for z in apart(B, [("thumb", k) for k in FING[1:] if k not in ups] + [("index", "middle"), ("middle", "ring"), ("ring", "little")])])

        # пальцы уже стоят, ищется только большой
        lo, hi = q0 - 0.02, q0 + 0.02
        o = OFF["thumb"]
        lo[o : o + 5], hi[o : o + 5] = LO[o : o + 5], HI[o : o + 5]
        q, _ = solve(res, q0, lab=lab, stay=0.05, starts=6, lo=lo, hi=hi)
        return q

    P = json.load(open(POD + "/poses.json"))
    new = dict(
        three=hold("три", ("index", "middle", "ring"), ("little",), (55, 25, 40, 45, 40)),
        two=hold("два", ("index", "middle"), ("ring",), (52, 20, 36, 40, 40)),
        one=hold("один", ("index",), ("middle", "ring"), (48, 12, 32, 34, 34)),
        zero=hold("кулак", (), ("index", "middle"), (50, 4, 30, 34, 40)),
        four=ang(thumb=(10, 28, 10, 10, 8), **up),
    )
    for n, q in new.items():
        P["poses"][n] = dict(q=np.asarray(q).tolist())
        P["rot"][n] = {k: [R.tolist() for R in quats(k, np.asarray(q))] for k in FING}
    json.dump(P, open(POD + "/poses.json", "w"))


# позы и промежуточные: имя -> смесь
SET = {"pen": [("pen", 1)], "fist": [("fist", 1)], "house": [("house", 1)], "press": [("press", 1)], "relax": [("relax", 1)], "four": [("four", 1)]}
for a, b, n in (("three", "two", 4), ("two", "one", 4), ("one", "zero", 4), ("zero", "three", 5)):
    for i in range(n):
        SET[a if i == 0 else f"{a}-{b}-{i}"] = [(a, 1 - i / n), (b, i / n)] if i else [(a, 1)]
for i in range(1, 4):
    SET[f"house-relax-{i}"] = [("house", 1 - i / 3), ("relax", i / 3)]
    SET[f"pen-relax-{i}"] = [("pen", 1 - i / 3), ("relax", i / 3)]


def dump():
    import bpy
    from look import stage

    stage()
    from hand import FING, Hand, JO, NAIL

    os.makedirs(POD + "/mesh", exist_ok=True)
    h = Hand("h", suit=None, cuff=None, watch=False)
    for nm, mix in SET.items():
        h.pose(mix)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        out = {}
        V, T, G, o = [], [], [], 0
        for i, ob in enumerate(h.parts):
            e = ob.evaluated_get(dg)
            m = e.to_mesh()
            m.calc_loop_triangles()
            v = np.zeros(len(m.vertices) * 3, "f4")
            m.vertices.foreach_get("co", v)
            t = np.zeros(len(m.loop_triangles) * 3, "i4")
            m.loop_triangles.foreach_get("vertices", t)
            V.append(v.reshape(-1, 3))
            T.append(t.reshape(-1, 3) + o)
            G.append(np.full(len(t) // 3, i, "i4"))
            o += len(m.vertices)
            e.to_mesh_clear()
        # суставы и тыл пальцев: по ним рисуются складки
        J, N = [], []
        for k in FING:
            for s in range(3):
                b = h.rig.pose.bones[f"{k}{s}"]
                J.append(list(b.head) + list(b.tail))
                r = (b.matrix.to_3x3() @ b.bone.matrix_local.to_3x3().inverted())
                N.append(list(r @ __import__("mathutils").Vector(NAIL[k])))
        np.savez_compressed(f"{POD}/mesh/{nm}.npz", v=np.concatenate(V), t=np.concatenate(T), g=np.concatenate(G), j=np.array(J, "f4"), n=np.array(N, "f4"), ns=len(V[0]))
        print("СЕТКА", nm, sum(map(len, V)), sum(map(len, T)))


if __name__ == "__main__":
    try:
        import bpy  # noqa
    except ImportError:
        count()
    else:
        dump()
