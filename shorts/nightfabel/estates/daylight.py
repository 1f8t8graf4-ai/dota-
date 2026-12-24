"""Daylight proof. Surface colours in sRGB, no tint on the composite."""

import numpy as np


def colour(s):
    return np.array(tuple(bytes.fromhex(s)), dtype="f")


def stationery(image):
    # Re-ink only the selected paper and plan materials before projection.
    inks = {
        "1c3735": "142422",
        "633326": "3b1f19",
        "9c5035": "714339",
        "864e36": "502f22",
        "f6efdb": "f2efe9",
        "f3eddb": "e6e3df",
        "c9b797": "aba7a3",
        "c7af91": "aaa49d",
        "3e9196": "4a7a94",
        "80bbb1": "8faec1",
        "66aaa5": "7197ab",
        "388b90": "446f87",
        "4e9995": "58849e",
        "fcf2d3": "f6f2e9",
        "e1e3cc": "dfe4db",
        "ced6c2": "c5d0c8",
        "b7c6a1": "a3b8a3",
        "c4cca9": "b2c3ad",
        "bdc9a0": "a3b8a3",
        "fdf4d7": "f7f5ec",
        "faf2de": "f2efe9",
        "e1d8b8": "e8ddcf",
    }
    px = image.astype("uint32")
    codes = (px[:, :, 0] << 16) + (px[:, :, 1] << 8) + px[:, :, 2]
    out = image.copy()
    for key, val in inks.items():
        out[codes == int(key, 16)] = colour(val)
    return out


def materials(info, colors, n):
    base = colors.astype("f")
    light = np.clip(n @ [0.52, 0.72, 0.57], 0, 1)[:, None]
    sky = np.clip(n[:, 2:3], 0, 1)
    # Indirect light from the water lifts the front wall, leaving recesses cool.
    bounce = np.clip(n @ [-0.09, -0.96, 0.14], 0, 1)[:, None]
    value = np.minimum(1, light * 1.25 + 0.28 * bounce + 0.12 * sky)
    lit = base * ([0.57, 0.66, 0.79] + value * [0.52, 0.40, 0.22])
    rgb = (colors @ [65536, 256, 1]).astype(int)

    def is_ink(s):
        return np.isin(rgb, [int(c, 16) for c in s.split()])

    walls = is_ink(
        "ebdebf dcc3a4 ebdbbf f0dfc4 e7ded2 f6e8cd ffe9c9 f1dabc f3e7d4 e7d1ad e4d6be d6c6a9 d5c7ae f0d7b0 fff3da"
    )
    cool = colour("9aa9bc")
    plaster = cool + (colour("f6f2e9") - cool) * value
    lit[walls] = plaster[walls]
    lit[is_ink("9aa9bc")] = colour("8598ac")
    glass = {
        "6a8391": "829fb2",
        "37535d": "304861",
        "769099": "527392",
        "edac56": "819ba7",
        "ffdb8d": "42647c",
        "ffeeae": "ced9dd",
        "a2b9ba": "91b0c3",
        "55737d": "486881",
        "c69455": "547389",
        "facf77": "829db0",
    }
    for k, c in glass.items():
        pick = rgb == int(k, 16)
        lit[pick] = colour(c) * (0.93 + 0.13 * light[pick])
    if info[-1] == "roof":
        roof = (base[:, 0] > base[:, 1] * 1.65) & (base[:, 0] > 90)
        lit[roof] = (
            colour("9c442e")
            * (base[roof, 0:1] / 179)
            * ([0.80, 0.84, 0.99] + light[roof] * [0.50, 0.42, 0.29])
        )
    if info[-1] == "tree":
        leaf = base[:, 1] > base[:, 0]
        lit[leaf] = (
            colour("26433a")
            * (base[leaf, 1:2] / 80)
            * ([0.62, 0.75, 0.88] + value[leaf] * [0.63, 0.43, 0.27])
        )
    return lit
