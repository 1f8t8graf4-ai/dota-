import numpy as np
def make(cp, tg, lens=32, W=1080, H=1920, sh=24):
    cp, tg = np.array(cp, float), np.array(tg, float)
    f = tg - cp; f /= np.linalg.norm(f)
    r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r)
    u = np.cross(r, f)
    k = lens / (sh / 2) * (H / 2)
    def proj(p):
        d = np.array(p, float) - cp
        x, y, z = d @ r, d @ u, d @ f
        return W / 2 + x / z * k, H / 2 - y / z * k, z
    return proj
MID = make((-.3, -1.45, 1.56), (0, 1.3, 1.22))
if __name__ == "__main__":
    for p in ((0, 1.28, 1.29), (.1, 1.28, 1.29), (0, 1.145, .815), (-.5, 1.145, .815), (.5, 1.145, .815), (0, .095, .815), (0, 1.0, .815), (0, 1.84, 1.44)):
        print(p, [round(v, 1) for v in MID(p)])
WIDE = make((-.75, -3.9, 1.85), (0, 1.05, 1.22))
