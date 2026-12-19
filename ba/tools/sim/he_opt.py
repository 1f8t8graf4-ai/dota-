import numpy as np
from scipy.optimize import minimize
SH = 8.0
def sf(p): return p * p / (p * p + SH * SH)
T = [('Booker50', 7, 50, 8, 0.0, 13), ('Bradley25', 5, 25, 2, 0.0, 48), ('Epoha57', 7, 60, 8, 2.25, 21),
     ('BMP2_30', 6, 30, 2, 3.0, 204)]
NR = 200
def squad(seed, rho):
    g = np.random.default_rng(seed)
    ang = g.uniform(0, 2 * np.pi, (NR, 8)); rad = rho * np.sqrt(g.uniform(0, 1, (NR, 8)))
    return np.stack([rad * np.cos(ang), rad * np.sin(ang)], -1)
def fire(P, hp, seq, prm, seed, maxs=900, curve=False):
    """seq: список (оружие, сколько выстрелов или None до конца)"""
    rho, sA, kD, R0, q = prm
    g = np.random.default_rng(seed)
    nrun = P.shape[0]; done = np.zeros(nrun, bool); counts = []; cv = []
    for (dmg, pen, aoe, disp), lim in seq:
        A = max(sA * aoe, 0.4); R = kD * disp + R0; d0 = dmg * sf(pen); n = np.zeros(nrun)
        for k in range(lim or maxs):
            alive = hp > 0
            done |= ~alive.any(1)
            if curve: cv.append(hp.clip(0).sum(1).mean() / 40)
            if done.all(): break
            w = np.cumsum(alive, 1) / np.maximum(alive.sum(1, keepdims=True), 1)
            idx = (g.uniform(size=(nrun, 1)) > w).sum(1).clip(0, 7)
            c = P[np.arange(nrun), idx]
            a2 = g.uniform(0, 2 * np.pi, nrun); r2 = R * np.sqrt(g.uniform(size=nrun))
            imp = c + np.stack([r2 * np.cos(a2), r2 * np.sin(a2)], -1)
            x = np.linalg.norm(P - imp[:, None], axis=2)
            f = np.clip(1 - x / A, 0, 1) ** q
            hp = np.where(done[:, None], hp, hp - d0 * f)
            n += ~done
        counts.append(n.mean())
    return counts, cv
def evaluate(prm, verbose=False):
    rho, sA, kD, R0, q = prm
    if rho < 3 or sA < 0.2 or kD < 0 or R0 < 0 or q < 0.3 or q > 4: return 1e9
    e = 0; out = {}
    for i, (nm, dmg, pen, aoe, disp, tgt) in enumerate(T):
        P = squad(10 + i, rho); hp = np.full((NR, 8), 5.0)
        (m,), _ = fire(P, hp, [((dmg, pen, aoe, disp), None)], prm, 100 + i)
        e += np.log(m / tgt) ** 2; out[nm] = round(m, 1)
    P = squad(20, rho); hp = np.full((NR, 8), 5.0)
    _, cv = fire(P, hp, [((15.6, 125, 12, 1.8), 4)], prm, 200, curve=True)
    gcv = cv[1:4]
    e += sum(np.log(max(a, .01) / b) ** 2 for a, b in zip(gcv, [0.76, 0.51, 0.27])); out['T90HE'] = [round(a, 2) for a in gcv]
    if verbose:
        P = squad(30, rho); hp = np.full((NR, 8), 5.0)
        (a, b), _ = fire(P, hp, [((11.5, 100, 15, 3.0), 3), ((6, 30, 2, 2.6), None)], prm, 300)
        out['BMP3 (проверка: 3 и 54–60)'] = (round(a, 1), round(b, 1))
        print(round(e, 3), [round(x, 2) for x in prm], out)
    return e
best = None
for x0 in [(22, 1, 1, 3, 1), (30, 1.5, 2, 3, 1.5), (16, 0.75, 1, 2, 2), (25, 1.2, 1.5, 4, 1.2)]:
    r = minimize(evaluate, x0, method='Nelder-Mead', options=dict(maxiter=160, xatol=0.05, fatol=0.002))
    evaluate(r.x, True)
    if best is None or r.fun < best.fun: best = r
print('BEST'); evaluate(best.x, True)
np.save('he_best.npy', best.x)
