"""Титры и звук поверх готовой чистовой картинки, без пересчёта объёма.

python titry.py модуль выход.mp4 звук.wav кусок1.mp4 [кусок2.mp4 …]

Кусок с «@N» на конце — только первые N кадров (z_16.mp4@159). Куски считает go.py с NOCAP=1. TITLES берутся из модуля или, если задано WORDS, из json: [[[["слово", начало], …], конец], …].
Если в модуле есть svet(картинка BGR 0…1, время), она правит свет готового кадра до титров.
Переменные: CRF (15), OUT (1080), FROM/TO — секунды, если нужен только кусок.
"""
import importlib, json, os, subprocess, sys

MY = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [MY, os.path.join(MY, "..", "d4"), os.path.join(MY, "..", "d3"), os.path.join(MY, "..")]
from lib import *

sys.path.insert(0, MY)  # lib ставит свои папки вперёд
import go

G = go.go4

cv2.setNumThreads(1)
_M = {}


def one(a):
    k, t, b = a
    m = _M.get(k) or _M.setdefault(k, importlib.import_module(k))
    im = np.frombuffer(b, "u1").reshape(H, W, 3)
    if hasattr(m, "svet"):
        im = np.clip(m.svet(im.astype("f4") / 255, t) * 255 + 0.5, 0, 255).astype("u1")
    im = np.ascontiguousarray(np.dstack([im, np.full((H, W), 255, "u1")]))
    sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
    c = _M.get("caps") or _M.setdefault("caps", G.Caps(json.load(open(os.environ["WORDS"])) if os.environ.get("WORDS") else m.TITLES))
    c.draw(sf.getCanvas(), t)
    sf.flushAndSubmit()
    return im[..., :3].tobytes()


def main():
    from multiprocessing import Pool

    k, out_, wav, parts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    a, b = float(os.environ.get("FROM", 0)), float(os.environ.get("TO", 1e9))
    ow = int(os.environ.get("OUT", 1080))

    def frames():
        i = 0
        for p in parts:
            p, _, m = p.partition("@")
            m = i + int(m) if m else 1 << 60
            d = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
            while True:
                q = d.stdout.read(W * H * 3)
                if len(q) < W * H * 3 or i >= m:
                    break
                if a <= i / FPS < b:
                    yield k, i / FPS, q
                i += 1
            d.stdout.close()
            d.wait()
            print(os.path.basename(p), "до кадра", i, flush=True)

    vf = "scale=out_color_matrix=bt709:out_range=tv" if ow == W else f"scale={ow}:{ow * 16 // 9}:flags=lanczos:out_color_matrix=bt709:out_range=tv"
    au = [] if wav == "-" else ["-ss", str(a), "-i", wav]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *au, "-vf", vf, "-c:v", "libx264", "-crf", os.environ.get("CRF", "15"), "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", *([] if wav == "-" else ["-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest"]), "-movflags", "+faststart", out_], stdin=subprocess.PIPE)
    n = 0
    with Pool(3) as p:
        for q in p.imap(one, frames(), 2):
            ff.stdin.write(q)
            n += 1
    ff.stdin.close()
    ff.wait()
    print("готово", n, "кадров", round(n / FPS, 3), "с")


if __name__ == "__main__":
    main()
