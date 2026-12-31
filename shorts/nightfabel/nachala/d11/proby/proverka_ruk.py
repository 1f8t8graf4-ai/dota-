"""Проверка рук по всему фильму: проходит сцены по 10 кадров в секунду без рисования и пишет, где запястье за пределом живого.
  python proby/proverka_ruk.py s00 s04 … [--step 0.1] ; код 1, если есть плохие."""
import os, sys, time, json
os.environ.update(NOCAP="1", G14="1")
sys.path[:0] = [os.environ["D11"], os.environ["D11"] + "/proby", os.environ["D9"] + "/pero"]
import lenta, numpy as np
import obem11, ruka17 as R17
st = float(os.environ.get("SHAG", 0.1))
M = [a for a in sys.argv[1:] if a[0] == "s"]
ploho = 0
for m in M:
    C = lenta.G.clip(m)
    T = np.arange(0.02, C.m.DUR, st)
    lenta.schet.build(C, list(T))
    Z, t0 = [], time.time()
    for t in T:
        for f, w, end in C.at(t):
            R17.ZHUR = []
            try:
                f(min(t, end))
            except Exception as e:
                print(m, round(float(t), 2), "ошибка", repr(e)[:90])
            for q in R17.ZHUR:
                Z.append(dict(t=round(float(t), 2), **q))
    json.dump(Z, open(f"{os.environ['S']}/ves/ruki-{m}.json", "w"))
    PER = lambda q: 0.0 if q["tolko"] else max(0.0, abs(q["krut"]) - q["krutpred"])  # перекрут предплечья
    NIZ = lambda q: "стакан" in q["ps"] and q["bolv"] < 0.2  # посуду держат большим пальцем вверх
    B = [q for q in Z if q["sverh"] > 0.5 or q["uvod"] > 50 or PER(q) > 8 or NIZ(q)]
    ploho += len(B)
    K = {}
    for q in B:
        K.setdefault((q["kto"], "Л" if q["sd"] > 0 else "П", q["ps"], q["tolko"]), []).append(q)
    print(f"{m}: рук {len(Z)}, за пределом {len(B)}, {time.time() - t0:.0f} с")
    for k, L in K.items():
        a = max(L, key=lambda q: q["sverh"] + q["uvod"] + PER(q))
        print(f"   {k[0]:7}{k[1]} {k[2][:34]:34} t {L[0]['t']:.1f}–{L[-1]['t']:.1f}  худшее {a['t']:.2f}: сгиб {a['sgib']:.0f}, вбок {a['bok']:.0f}, лишних {a['sverh']:.0f}°, не от зрителя на {a['uvod']:.0f}°, перекрут {PER(a):.0f}° ({a['krut']:.0f})" + (", большой палец внизу" if NIZ(a) else "") + (" (руки от первого лица)" if k[3] else ""))
sys.exit(1 if ploho else 0)
