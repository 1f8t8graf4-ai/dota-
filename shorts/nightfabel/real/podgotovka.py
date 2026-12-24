"""Собрать с нуля всё, чего нет в git для реалистичных сцен: Blender, фактуры, модели, шрифты, рисованные бумаги, купюру и город.

    pip install numpy opencv-python-headless skia-python scipy numba OpenEXR pillow moderngl fonttools
    export NF_ASSETS=/путь/к/папке NF_OUT=/путь/к/папке/R
    python podgotovka.py              # всё сразу; что уже скачано, второй раз не качает
    python podgotovka.py proba        # пробный кадр кабинета, 540 × 960

Фактуры и модели — Poly Haven (CC0), шрифты — Google Fonts (OFL). Купюра и город нарисованы кодом проекта.
"""
import json, os, subprocess, sys, tarfile, time
import concurrent.futures as cf
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
NF = HERE.parent
A = Path(os.environ["NF_ASSETS"]).resolve()
OUT = Path(os.environ.get("NF_OUT", A / "R")).resolve()
P, M, F = A / "P", A / "M", A / "fonts"
BL = os.environ.get("BLENDER") or str(A / "blender/blender")
BLURL = "https://download.blender.org/release/Blender4.5/blender-4.5.18-linux-x64.tar.xz"

TEX = """american_walnut_veneer black_walnut_veneer_02 european_walnut_veneer_05 rosewood_veneer_02 smoked_walnut_veneer oak_veneer_01
grey_oak_veneer_01 wood_table_001 herringbone_parquet brown_leather fabric_leather_01 fabric_leather_02 leather_red_03 leather_white
velour_velvet crepe_satin floral_jacquard quatrefoil_jacquard_fabric poly_wool_herringbone rough_linen gingham_check knitted_fleece
cotton_jersey denim_fabric ribbed_corduroy waffle_pique_cotton wool_boucle dirty_carpet marble_01 granite_tile_02 long_white_tiles
concrete_floor_02 concrete_wall_008 worn_brick_wall worn_plaster_wall painted_plaster_wall patterned_clay_plaster asphalt_02
brown_mud_dry brown_mud_leaves_01 excavated_soil_wall forest_ground_04 leafy_grass""".split()
MOD = """Barrel_01 barrel_03 book_encyclopedia_set_01 bull_head cardboard_box_01 cement_bag Chandelier_03 chess_set clipboard
desk_lamp_arm_01 flood_lights horse_statue_01 magnifying_glass_01 mantel_clock_01 measuring_tape_01 pocket_watch potted_plant_04
sofa_02 standing_picture_frame_01 stationery_supplies vintage_electric_kettle vintage_lighter wicker_basket_01""".split()
FONT = {
    "oranienbaum": ["Oranienbaum-Regular.ttf"], "marckscript": ["MarckScript-Regular.ttf"], "caveat": ["Caveat[wght].ttf"],
    "badscript": ["BadScript-Regular.ttf"], "rubik": ["Rubik[wght].ttf"], "russoone": ["RussoOne-Regular.ttf"],
    "playfairdisplay": ["PlayfairDisplay[wght].ttf"], "oswald": ["Oswald[wght].ttf"], "oldstandardtt": ["OldStandardTT-Bold.ttf", "OldStandardTT-Regular.ttf"],
    "ptmono": ["PTM55FT.ttf"],
    "ptsans": ["PT_Sans-Web-Bold.ttf", "PT_Sans-Web-Regular.ttf"], "ptserif": ["PT_Serif-Web-Bold.ttf", "PT_Serif-Web-Regular.ttf"],
}


def get(url, to, size=None):
    to = Path(to)
    if to.exists() and (to.stat().st_size == size if size else to.stat().st_size > 1000):
        return
    to.parent.mkdir(parents=True, exist_ok=True)
    tmp = to.with_name(to.name + ".part")
    subprocess.run(["curl", "-fsSL", "-m", "300", "--retry", "3", "-o", str(tmp), url], check=True)
    tmp.replace(to)


def files(a):
    r = subprocess.run(["curl", "-fsSL", "-m", "40", "--retry", "3", f"https://api.polyhaven.com/files/{a}"], capture_output=True, check=True)
    return json.loads(r.stdout)


def tex(a):
    d = files(a)
    return [(d[t]["2k"]["jpg"]["url"], P / f"{a}-{t}.jpg", None) for t in ("nor_gl", "Rough", "Diffuse", "Metal") if "jpg" in d.get(t, {}).get("2k", {})]


def mod(a):
    d = files(a)["blend"]
    b = d["2k" if "2k" in d else sorted(d)[0]]["blend"]
    return [(b["url"], M / a / f"{a}.blend", b["size"])] + [(f["url"], M / a / p, f["size"]) for p, f in b.get("include", {}).items()]


def load():
    """Фактуры, модели, шрифты."""
    with cf.ThreadPoolExecutor(8) as ex:
        jobs = [j for l in list(ex.map(tex, TEX)) + list(ex.map(mod, MOD)) for j in l]
        jobs += [(f"https://raw.githubusercontent.com/google/fonts/main/ofl/{k}/{quote(n)}", F / n, None) for k, v in FONT.items() for n in v]
        list(ex.map(lambda j: get(*j), jobs))
    print("файлов", len(jobs))


def blender():
    if Path(BL).exists():
        return
    get(BLURL, A / "blender.tar.xz")
    with tarfile.open(A / "blender.tar.xz") as t:
        t.extractall(A, filter="data")
    next(A.glob("blender-4.5*")).rename(A / "blender")
    (A / "blender.tar.xz").unlink()


def means():
    """Средняя яркость фактур: по ней kit.py красит дерево и кожу в нужный цвет."""
    import cv2, numpy as np

    o = {}
    for f in sorted(P.glob("*-Diffuse.jpg")):
        a = cv2.resize(cv2.imread(str(f)), (256, 256), interpolation=cv2.INTER_AREA).astype("f4") / 255
        a = np.where(a < 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
        o[f.name[:-12]] = float((a * [0.0722, 0.7152, 0.2126]).sum(2).mean())
    (P / "means.json").write_text(json.dumps(o, indent=1))


ENV = dict(os.environ, NF_ASSETS=str(A), NF_OUT=str(OUT), DUET=str(A / "duet"), PARALLAX=str(P), FONTS=str(F))


def py(*a, **k):
    subprocess.run([sys.executable, *map(str, a)], check=True, env=ENV, **k)


def bl(script, *a):
    subprocess.run([BL, "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(script), "--", *map(str, a)], check=True, env=ENV, stdout=subprocess.DEVNULL)


def money():
    """Купюра рисунком проекта. Сканов в проекте нет и не нужно."""
    import cv2

    t = A / "note"
    t.mkdir(exist_ok=True)
    py(NF / "nachala/d6/risunki.py", t, stdout=subprocess.DEVNULL)
    for a, b in (("note_f.png", "period.jpg"), ("note_b.png", "period_back.jpg")):
        cv2.imwrite(str(P / b), cv2.imread(str(t / a)), [1, 95])


def city():
    """Москва на закате за окном: рисунок из parallax/waterfront.py."""
    sys.path[:0] = [str(NF / "zavtra/parallax"), str(NF / "zavtra/drive2")]
    os.environ.update(ENV)
    import figure  # noqa: контекст рисования
    import cv2, numpy as np, skia
    import waterfront as w

    bg, m = w.setup(), w.m
    m.begin(3300, 2200)
    m.c.scale(2, 2)
    m.c.translate(20, 40)
    w.river(0.4, 825, 0.33)
    m.c.drawImageRect(bg, skia.Rect.MakeXYWH(-20, -40, 1650, 1100), skia.SamplingOptions(skia.FilterMode.kLinear))
    w.traffic(0.4, 1, True), w.traffic(0.4, -1), w.traffic(0.4, 1), w.foreground(), w.launch(0.4)
    cv2.imwrite(str(P / "moscow.png"), cv2.cvtColor(np.ascontiguousarray(m.v.C.b), cv2.COLOR_RGBA2BGR))


def proba():
    bl(NF / "zavtra/minuta/boss.py", "preview", "wide", 540, 24)
    print("пробный кадр:", OUT / "boss-wide.png")


STEPS = [
    ("blender", blender, lambda: Path(BL).exists()),
    ("load", load, lambda: (P / "means.json").exists()),
    ("means", means, lambda: (P / "means.json").exists()),
    ("agx", lambda: bl(NF / "zavtra/minuta/lut.py", P / "agx.npy"), lambda: (P / "agx.npy").exists()),
    ("docs", lambda: py(NF / "zavtra/minuta/docs.py", "contract", "credit", "dismissal", "survey", "plan", "seal", "savings"), lambda: (P / "savings.png").exists()),
    ("money", money, lambda: (P / "period.jpg").exists()),
    ("city", city, lambda: (P / "moscow.png").exists()),
    ("proba", proba, lambda: (OUT / "boss-wide.png").exists()),
]

if __name__ == "__main__":
    for d in (P, M, F, OUT, A / "duet"):
        d.mkdir(parents=True, exist_ok=True)
    want = sys.argv[1:]
    for n, f, ok in STEPS:
        if n in want or (not want and not ok()):
            t = time.time()
            f()
            print(f"{n}: готово, {time.time() - t:.0f} с", flush=True)
