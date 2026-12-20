"""Материалы и модели Poly Haven (CC0) для начала в стиле билборда.

Файлы в git не кладём: скрипт сам скачивает их в кэш (PH_CACHE, по умолчанию ~/.cache/polyhaven)
и пишет список происхождения в assets.json рядом с кэшем.

    python3 assets.py            # скачать всё из списка
    python3 assets.py --list     # что и откуда

Лицензия всех файлов — CC0 (https://polyhaven.com/license): без подписи, можно в коммерции.
Генераторов изображений тут нет: текстуры — сканы и фото, модели сделаны художниками Poly Haven.
"""

import json, os, sys, hashlib, urllib.request

CACHE = os.environ.get("PH_CACHE", os.path.expanduser("~/.cache/polyhaven"))
RES = "1k"

# имя → (тип, зачем)
WANT = {
    "brown_leather": ("tex", "сумка с деньгами: кожа"),
    "fabric_leather_02": ("tex", "кресла и дверь салона: кожа"),
    "quatrefoil_jacquard_fabric": ("tex", "подкладка сумки"),
    "asphalt_02": ("tex", "проспект: асфальт"),
    "rectangular_paving": ("tex", "тротуар: плитка"),
    "street_lamp_01": ("model", "фонарь у машины"),
    "metal_trash_can": ("model", "урна на тротуаре"),
    "water_manhole_cover": ("model", "люк у заднего колеса"),
    "concrete_road_barrier": ("model", "блок у тротуара"),
    "utility_box_01": ("model", "шкаф на тротуаре"),
    "modern_evening_street": ("hdri", "только отражения и общий свет, камера его не видит"),
}

API = "https://api.polyhaven.com/files/"
UA = {"User-Agent": "nightfabel-assets/1.0"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fetch(url, path, md5=None):
    if os.path.exists(path) and (md5 is None or hashlib.md5(open(path, "rb").read()).hexdigest() == md5):
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = get(url)
    if md5 and hashlib.md5(data).hexdigest() != md5:
        raise RuntimeError(f"md5 не совпал: {url}")
    open(path, "wb").write(data)
    return True


def files_of(name, kind):
    """Список (url, относительный путь, md5) для одного ассета."""
    d = json.loads(get(API + name))
    out = []
    if kind == "tex":
        for key, local in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")):
            if key in d and RES in d[key]:
                f = d[key][RES]["jpg"]
                out.append((f["url"], f"{name}/{name}_{local}_{RES}.jpg", f["md5"]))
    elif kind == "model":
        g = d["gltf"][RES]["gltf"]
        out.append((g["url"], f"{name}/{name}.gltf", g["md5"]))
        for rel, f in g["include"].items():
            out.append((f["url"], f"{name}/{rel}", f["md5"]))
    elif kind == "hdri":
        f = d["hdri"][RES]["hdr"]
        out.append((f["url"], f"{name}/{name}_{RES}.hdr", f["md5"]))
    return out


def tex(name, part):
    return os.path.join(CACHE, name, f"{name}_{part}_{RES}.jpg")


def model(name):
    return os.path.join(CACHE, name, f"{name}.gltf")


def hdri(name):
    return os.path.join(CACHE, name, f"{name}_{RES}.hdr")


def main():
    log = {}
    for name, (kind, why) in WANT.items():
        fl = files_of(name, kind)
        new = 0
        for url, rel, md5 in fl:
            new += fetch(url, os.path.join(CACHE, rel), md5)
        log[name] = {"type": kind, "why": why, "page": f"https://polyhaven.com/a/{name}", "license": "CC0",
                     "files": [u for u, _, _ in fl]}
        print(f"{name:28s} {kind:5s} файлов {len(fl)}, скачано {new}")
    json.dump(log, open(os.path.join(CACHE, "assets.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for n, (k, w) in WANT.items():
            print(f"{n:28s} {k:5s} {w}  https://polyhaven.com/a/{n}")
    else:
        main()
