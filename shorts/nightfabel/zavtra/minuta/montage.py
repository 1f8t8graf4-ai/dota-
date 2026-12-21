"""Минута целиком: 1800 кадров, 30 к/с, 1080 × 1920.
python montage.py plan                — план: начало, длина, склейка
python montage.py sheet 0,30,60…      — кадры с титрами для проверки в R/m/
python montage.py part max,river      — чистые кадры планов в R/c/ (готовые пропускает, --force заново)
python montage.py final 0-600         — склейки и титры поверх чистых кадров 0…599, в R/f/
python montage.py encode [звук.wav]   — сборка MP4"""
import os, sys, subprocess, time
from pathlib import Path
from functools import lru_cache
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

A = Path(os.environ["NF_ASSETS"])
OUT = Path(os.environ["NF_OUT"])
W, H, FPS = 1080, 1920, 30
FONTS = Path(__file__).resolve().parents[4] / "tools/tt_demo_fonts"

GOLD = ("fff5c3", "ffce66", "f7aa39")
IVORY = ("ffffff", "fffdf3", "f6e8d0")
BLUE = ("feffff", "bbf1ff", "87d7ff")
FEVER = ("ffe3d2", "ff9a72", "f05a3c")


def S(t, a=0.0, b=1.0):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- планы
def ret(first):
    """Кадры, которые Андрей уже одобрил в Return, берутся без изменений."""
    def f(n):
        im = cv2.imread(str(A / f"ret/f{first + n + 1:04d}.png"))
        assert im is not None, first + n + 1
        return im
    return f


def new(name, **kw):
    def f(n):
        import shots

        im = getattr(shots, name)(n / FPS, **kw)
        return shots.finish(im, f.start + n)[..., ::-1].copy()
    f.name = name
    f.start = 0
    return f


def street(n):
    import arrive, shots

    im = arrive.frame(n / FPS)
    a = np.empty((H, W, 4), "f4")
    a[..., :3] = im[..., ::-1].astype("f4") / 255
    a[..., 3] = 1
    a = shots.rain(a, n / FPS, 0.26, 130, 5, 0.06)
    a = shots.bloom(a, 0.5, 0.70, 24)
    return shots.finish(a, n)[..., ::-1].copy()


PLAN = [
    # имя, длина в кадрах, источник, склейка на входе
    ("arrive", 48, street, None),
    ("money", 89, ret(54), "side"),
    ("mirror", 54, ret(0), "side"),
    ("drive", 241, ret(143), "side"),
    ("max", 57, new("max_wide"), "rise"),
    ("river", 51, new("river"), "flow"),
    ("boss", 86, new("boss_wide"), "flow"),
    ("cover", 32, new("cover"), "dive:0.80"),
    ("sign", 74, new("sign"), "flow"),
    ("paradise", 72, new("paradise"), "drop"),
    ("voodoo", 114, new("voodoo"), "side"),
    ("neon", 46, new("neon"), "side"),
    ("italy", 32, new("italy"), "side"),
    ("japan", 34, new("japan"), "drop"),
    ("vault", 58, new("vault"), "dive"),
    ("offer", 46, new("offer"), "side"),
    ("half", 60, new("half"), "drop"),
    ("vadim", 98, new("three_hundred"), "dive:0.76"),
    ("savings", 50, new("savings"), "drop"),
    ("full", 56, new("half", second=True), "side"),
    ("poison", 116, new("poison"), "cut"),
    ("night", 62, new("boss_night"), "cut"),
    ("ink", 50, new("sign_night"), "drop"),
    ("fired", 54, new("fired"), "cut"),
    ("farewell", 44, new("farewell"), "flow"),
    ("stays", 76, new("stays"), "flow"),
]
START = {}
_n = 0
for _name, _len, _fn, _j in PLAN:
    START[_name] = _n
    if hasattr(_fn, "start"):
        _fn.start = _n
    _n += _len
TOTAL = _n


def at(name, k=0):
    return START[name] + k


def cues():
    """Титры: начало, конец, высота центра, строки (текст, размер, цвет)."""
    two = lambda a, b, c=GOLD, s=(70, 84): [(a, s[0], IVORY), (b, s[1], c)]
    return [
        (at("arrive", 7), at("money"), 330, two("ТЫ ПРИЕХАЛ", "К ВАДИМУ.")),
        (at("max", 3), at("river", 24), 250, two("ИЗ ТВОЕГО КАБИНЕТА", "ВИДНО ПОЛ-МОСКВЫ.", s=(65, 73))),
        (at("river", 24), at("boss", 24), 250, two("ИЗ КАБИНЕТА ШЕФА —", "ВТОРУЮ ПОЛОВИНУ.", s=(67, 73))),
        (at("boss", 24), at("boss", 58), 250, two("ШЕФ СОБРАЛСЯ", "НА ПЕНСИЮ.")),
        (at("boss", 58), at("boss", 84), 250, [("УЖЕ МЕТИШЬ В ШЕФЫ.", 82, GOLD)]),
        (at("cover"), at("sign", 8), 1440, two("ШЕФ ПОРУЧАЕТ ТЕБЕ", "«РАЙ МИЛЛИОНЕРОВ».", s=(67, 78))),
        (at("sign", 8), at("paradise"), 1440, two("ТЫ ВЫДАЁШЬ КРЕДИТ", "НА 24 МЛН ЕВРО.", s=(67, 84))),
        (at("paradise", 2), at("voodoo"), 300, two("В ЗАЛОГ БЕРЁШЬ", "ЗЕМЛЮ ПОД ПОСЁЛОК.", s=(70, 74))),
        (at("voodoo", 2), at("voodoo", 53), 1455, two("А ЭТО", "МИША ВУДУ.", s=(74, 102))),
        (at("voodoo", 53), at("neon"), 1455, two("ЕГО ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ.", s=(70, 78))),
        (at("neon", 1), at("italy"), 1440, two("ПОЭТОМУ ОН ОТКРЫВАЕТ", "ЕЩЁ ОДИН.", s=(62, 98))),
        (at("italy", 1), at("japan"), 1440, [("МЕБЕЛЬ ИЗ ИТАЛИИ.", 82, IVORY)]),
        (at("japan", 1), at("vault"), 1455, [("ДИЗАЙНЕР — ЯПОНЕЦ.", 80, IVORY)]),
        (at("vault", 2), at("offer"), 1455, two("ДО ОТКРЫТИЯ МЕСЯЦ.", "ПАРТНЁР ЗАБРАЛ ВЗНОС.", FEVER, (67, 70))),
        (at("offer", 1), at("half"), 225, two("МИША ПРЕДЛАГАЕТ", "ТЕБЕ ЕГО ДОЛЮ.", s=(68, 82))),
        (at("half", 3), at("vadim"), 290, two("У ТЕБЯ ЕСТЬ ПОЛОВИНА.", "ЗВОНИШЬ ВАДИМУ.", s=(62, 78))),
        (at("vadim", 2), at("vadim", 49), 1440, two("«МАКС, У МЕНЯ", "ВСЕГО ТРИСТА».", BLUE, (70, 88))),
        (at("vadim", 49), at("savings"), 1440, two("ОН СКАЗАЛ", "«ВСЕГО».", BLUE, (72, 112))),
        (at("savings", 2), at("full"), 1440, two("ЭТО ВСЁ,", "ЧТО ОН НАКОПИЛ.", FEVER, (76, 80))),
        (at("full", 3), at("poison"), 290, two("А ТЫ УСЛЫШАЛ", "ТОЛЬКО «ТРИСТА».", s=(70, 80))),
        (at("poison", 3), at("poison", 52), 290, two("ПОМНИШЬ ЗЕМЛЮ", "ПОД ПОСЁЛОК?", s=(70, 86))),
        (at("poison", 58), at("night"), 330, two("ТАМ БЫЛ ПОЛИГОН", "ХИМИЧЕСКОГО ОРУЖИЯ.", FEVER, (68, 74))),
        (at("night", 6), at("ink"), 250, two("ПРОЕКТА НЕТ.", "ШЕФ ЗНАЛ.", FEVER, (74, 104))),
        (at("ink", 3), at("fired"), 1440, two("А ПОД КРЕДИТОМ", "ТВОЯ ПОДПИСЬ.", FEVER, (70, 86))),
        (at("fired", 4), at("farewell", 18), 250, [("ТЕБЯ УВОЛИЛИ.", 98, FEVER)]),
        (at("farewell", 28), TOTAL + 1, 250, [("ШЕФ ОСТАЛСЯ.", 104, GOLD)]),
    ]


# ---------------------------------------------------------------- титры в стиле Return
@lru_cache(None)
def label(words, size, colors):
    font = ImageFont.truetype(str(FONTS / "Montserrat-700.ttf"), size)
    l, t, r, b = font.getbbox(words)
    pad = 24
    w, h = r - l + 2 * pad, b - t + 2 * pad
    img = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(img)
    x, y = pad - l, pad - t
    depth = 10 if size >= 115 else 6
    for dy in (depth, 0):
        d.text((x, y + dy), words, font=font, fill="#111424", stroke_width=7, stroke_fill="#0a111d")
    edge = {GOLD: "#94522c", FEVER: "#7c2a22"}.get(colors, "#425573")
    for dy in range(depth, 0, -1):
        d.text((x, y + dy), words, font=font, fill=edge, stroke_width=1, stroke_fill=edge)
    mask = Image.new("L", (w, h))
    ImageDraw.Draw(mask).text((x, y), words, font=font, fill=255, stroke_width=1, stroke_fill=255)
    grad = np.array([list(bytes.fromhex(c)) for c in colors], np.uint8)
    strip = cv2.resize(grad[:, None, :], (w, h - 2 * pad), interpolation=cv2.INTER_LINEAR)
    img.paste(Image.fromarray(np.pad(strip, ((pad, pad), (0, 0), (0, 0)), mode="edge")), (0, 0), mask)
    a = cv2.cvtColor(np.array(img), cv2.COLOR_RGBA2BGRA)
    if w > 962:
        a = cv2.resize(a, (962, round(h * 962 / w)), interpolation=cv2.INTER_AREA)
    return a


def put(im, tile, y, z, alpha):
    if alpha <= 0:
        return
    q = cv2.resize(tile, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    h, w = q.shape[:2]
    x, y = 540 - w // 2, round(y - h * 0.5)
    a = q[:, :, 3:].astype("f") * (alpha / 255)
    roi = im[y : y + h, x : x + w]
    roi[:] = roi * (1 - a) + q[:, :, :3] * a


def titles(im, i):
    for lo, hi, y, lines in cues():
        if not lo <= i < hi:
            continue
        n = i - lo
        tl = [label(*l) for l in lines]
        st = [a.shape[0] - 21 for a in tl]
        y -= sum(st) / 2
        for j, (step, t) in enumerate(zip(st, tl)):
            e = S((n + 1 - 2.2 * j) / 4)
            put(im, t, y + step / 2 + (1 - e) * 24, 0.90 + 0.10 * e + 0.035 * np.exp(-(((n - 4.5 - 2.2 * j) / 1.6) ** 2)), e)
            y += step


# ---------------------------------------------------------------- склейки
def join(im, d, kind):
    """d — расстояние до склейки в кадрах, со знаком: −0,5 последний кадр до, +0,5 первый после."""
    k = abs(d)
    kind, _, c = kind.partition(":")
    if kind == "side" and k < 2:
        w = 1.0 if k < 1 else 0.30
        im = cv2.blur(im, (int(47 * w) | 1, 1))
        return cv2.convertScaleAbs(im, alpha=1 - 0.10 * w)
    if kind in ("rise", "drop") and k < 3:
        w = {0: 1.0, 1: 0.5, 2: 0.18}[int(k)]
        s = -1 if kind == "rise" else 1
        im = cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, -s * np.sign(d) * -90 * w]]), (W, H), borderMode=cv2.BORDER_REFLECT)
        return cv2.convertScaleAbs(cv2.blur(im, (1, int(110 * w) | 1)), alpha=1 - 0.10 * w)
    if kind == "dive" and k < 4:
        w = {0: 1.0, 1: 0.62, 2: 0.30, 3: 0.12}[int(k)]
        z = 1 + (0.62 * w if d < 0 else 0.0)
        cy = H / 2 * (float(c or 0.54) if d < 0 else 0.5)
        q = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA).astype("f4")
        o, n = 0, 24
        for j in range(n):
            s = z * (1 + 0.16 * w * j / (n - 1))
            o = o + cv2.warpAffine(q, np.float32([[s, 0, W / 4 * (1 - s)], [0, s, cy * (1 - s)]]), (W // 2, H // 2), borderMode=cv2.BORDER_REPLICATE)
        o = cv2.resize((o / n).astype("u1"), (W, H), interpolation=cv2.INTER_LINEAR)
        return cv2.addWeighted(o, min(1, 0.35 + w), im, max(0, 0.65 - w), 0) if d > 0 else o
    if kind == "cut" and -1 < d < 0:
        return cv2.convertScaleAbs(im, alpha=0.55)
    if kind == "cut" and 0 < d < 2:
        return cv2.convertScaleAbs(im, alpha=1.0 + 0.35 * (1 if d < 1 else 0.4), beta=6)
    return im


def clean(i):
    """Кадр плана без титров и склейки: из папки R/c или посчитанный заново."""
    for name, ln, fn, _ in PLAN:
        s = START[name]
        if s <= i < s + ln:
            if not hasattr(fn, "start") and name != "arrive":
                return fn(i - s)
            im = cv2.imread(str(OUT / f"c/{name}-{i - s:03d}.png")) if "--fresh" not in sys.argv else None
            return fn(i - s) if im is None else im


def frame(i):
    im = clean(i)
    for name, ln, fn, kind in PLAN:
        s = START[name]
        d = i + 0.5 - s
        if kind and kind != "flow" and abs(d) < 4 and s:
            im = join(im, d, kind)
    titles(im, i)
    return im


def encode(wav=None, dst=None):
    dst = dst or OUT / "Zavtra-Minuta.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(OUT / "f/%04d.png")]
    if wav:
        cmd += ["-i", str(wav), "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-c:v", "libx264", "-preset", "medium", "-crf", os.getenv("NF_CRF", "21"), "-tune", "film", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst, round(dst.stat().st_size / 2**20, 1), "MB")


if __name__ == "__main__":
    job = sys.argv[1]
    if job == "plan":
        for name, ln, _, j in PLAN:
            print(f"{START[name]:5d} {START[name] / 30:6.2f} {ln:4d} {name} {j}")
        print(TOTAL, TOTAL / 30)
    elif job == "sheet":
        (OUT / "m").mkdir(exist_ok=True)
        for i in map(int, sys.argv[2].split(",")):
            t0 = time.time()
            cv2.imwrite(str(OUT / f"m/{i:04d}.jpg"), frame(i), [1, 95])
            print(i, round(time.time() - t0, 1), flush=True)
    elif job == "part":
        (OUT / "c").mkdir(exist_ok=True)
        names = sys.argv[2].split(",")
        step = int(os.getenv("NF_STEP", 1))
        for name, ln, fn, _ in PLAN:
            if name in names:
                t0 = time.time()
                for n in range(0, ln, step):
                    p = OUT / f"c/{name}-{n:03d}.png"
                    if not p.exists() or "--force" in sys.argv:
                        q = p.with_suffix(".tmp.png")
                        cv2.imwrite(str(q), fn(n), [cv2.IMWRITE_PNG_COMPRESSION, 1])
                        q.rename(p)
                print(name, ln, round(time.time() - t0), "s", flush=True)
    elif job == "final":
        (OUT / "f").mkdir(exist_ok=True)
        k, n = map(int, sys.argv[2].split("-"))
        t0 = time.time()
        for i in range(k, min(n, TOTAL)):
            cv2.imwrite(str(OUT / f"f/{i:04d}.png"), frame(i), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        print("final", k, n, round(time.time() - t0), "s", flush=True)
    elif job == "board":  # лист кадров для просмотра
        k = [int(x) for x in sys.argv[2].split(",")]
        n = 8
        a = [cv2.resize(cv2.imread(str(OUT / f"f/{i:04d}.png")), (270, 480), interpolation=cv2.INTER_AREA) for i in k]
        a += [a[0] * 0] * (-len(a) % n)
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(a[j : j + n]) for j in range(0, len(a), n)]), [1, 90])
    elif job == "encode":
        encode(sys.argv[2] if len(sys.argv) > 2 else None)
