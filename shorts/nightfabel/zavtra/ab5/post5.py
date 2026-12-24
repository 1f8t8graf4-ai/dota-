"""«Завтра» · пять секунд начала: сборка обоих вариантов — титры, звук (синтез), сравнение рядом.

python3 post5.py 3d   <папка кадров Blender> <выход.mp4>     кадры 0001.png… 24 к/с → 720×1280
python3 post5.py flat <папка кадров canvas>  <выход.mp4>     кадры 0001.png… 30 к/с → 1080×1920
python3 post5.py side <3d.mp4> <flat.mp4> <выход.mp4>         рядом: слева объём, справа рисунок

Голоса нет: рассказчик и крик Вадима — платно, только с «да» Андрея.
Звук — синтез (дождь, удар ладонью, смаз, мотор, визг и брызги, кран), без чужих записей.
"""

import os, re, sys, math, subprocess, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "volume"))
from post import noise, onepole, bp, env, place, ts, SR   # те же фильтры, что у «Объёма»

FONTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "tools", "tt_demo_fonts"))
T_END = 5.0
T_SLAM, T_WHIP0, T_WHIP1, T_CUT2, T_GO = 0.13, 1.80, 2.15, 3.10, 3.12

# куски текста по 1–3 слова, главное жёлтым; одинаковые у обоих вариантов
CAPS = [
    (0.10, 0.86, "— {МАКС!}"),
    (0.90, 1.36, "ЭТО ТВОЙ"),
    (1.36, 1.92, "{ЛУЧШИЙ ДРУГ.}"),
    (2.00, 2.56, "ЕГО {$300 000}"),
    (2.56, 3.08, "У ТЕБЯ {ЗА СПИНОЙ.}"),
    (3.16, 3.62, "ТАК ПОЧЕМУ ТЫ"),
    (3.62, 4.16, "ЖМЁШЬ {НА ГАЗ?}"),   # кончается на смазе: кран — чистый, титр не ложится на Вадима и машину
]


def ass(path, hud_from):
    yel, wht = r"{\c&H2FD6FF&}", r"{\c&HFFFFFF&}"
    lines = []
    for a, b, txt in CAPS:
        t = re.sub(r"\{(.*?)\}", lambda m_: yel + m_.group(1) + wht, txt)
        pop = r"{\fad(40,60)\t(0,90,\fscx108\fscy108)\t(90,180,\fscx100\fscy100)}"
        lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{pop}{t}")
    hud = r"{\fad(200,0)\an7\pos(40,64)}{\c&H3A3AFF&}●  {\c&HFFFFFF&}{\c&H2F9BFF&}МОСКВА{\c&HFFFFFF&}  ·  "
    lines.append(f"Dialogue: 1,{ts(hud_from)},{ts(T_END)},Hud,,0,0,0,,{hud}2012")
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4.2,2.2,2,40,40,430,1
Style: Hud,Montserrat,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,1.5,0,1,2.4,1.2,7,30,30,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(lines) + "\n")


def tone(n, f, dec):
    tt = np.arange(n) / SR
    return np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec)


def audio(path, kind):
    """kind: '3d' — кран сразу из колеса (3,4–5,0), 'flat' — склейка на кран в 4,10."""
    rng = np.random.default_rng(5)
    N = int((T_END + 0.05) * SR)
    t = np.arange(N) / SR
    mix = np.zeros(N, np.float32)
    inside = env(N, [(0, 1), (T_WHIP1, 1), (T_CUT2 - 0.01, 1), (T_CUT2, 0), (T_END + 1, 0)])
    # дождь: в салоне — глухой стук по крыше и капли по стеклу у уха; снаружи — широкий шелест
    r = noise(N)
    drops = (rng.random(N) < 0.0012).astype(np.float32) * rng.uniform(0.3, 1.0, N).astype(np.float32)
    rain_in = onepole(r, 700) * 0.14 + onepole(onepole(drops, 2500), 500) * 9.0
    glass = bp(onepole(drops, 6000), 1500, 7000) * 3.0 * env(N, [(0, 1), (1.8, 1), (2.0, 0.3), (T_END + 1, 0.3)])
    rain_out = bp(r, 500, 7500) * 0.13
    mix += (rain_in + glass) * inside + rain_out * (1 - inside)
    # город: низкий гул машин, снаружи громче
    hum = onepole(onepole(noise(N), 160), 160) * 1.3
    mix += hum * (0.25 + 0.45 * (1 - inside))
    # мотор: холостые в салоне, рёв на газу, машина уходит
    rpm = env(N, [(0, 760), (T_GO, 780), (T_GO + 0.25, 3800), (T_GO + 0.7, 4600), (T_END + 1, 5600)])
    ph = np.cumsum(rpm / 60 * 2 / SR) * 2 * np.pi
    eng = np.sin(ph) + 0.6 * np.sin(2 * ph + 0.3) + 0.35 * np.sin(3 * ph + 1.1) + 0.2 * np.sin(4 * ph + 0.4)
    eng = np.tanh(eng * env(N, [(0, 0.8), (T_GO, 0.8), (T_GO + 0.15, 2.4), (T_END + 1, 2.0)])) * 0.24
    away = [(T_GO + 0.6, 1.0), (4.1, 0.5), (T_END + 1, 0.16)] if kind == "flat" else [(T_GO + 0.6, 1.0), (4.0, 0.42), (T_END + 1, 0.12)]
    lvl = env(N, [(0, 0.42), (T_WHIP0, 0.42), (T_WHIP1, 0.3), (T_CUT2 - 0.01, 0.3), (T_CUT2, 0.8), (T_GO + 0.1, 1.15)] + away)
    mix += onepole(eng, 2000) * lvl
    # удар ладонью в стекло: глухой низ + дребезг стекла
    n = int(0.45 * SR)
    tt = np.arange(n) / SR
    thump = tone(n, 58, 20) + 0.55 * tone(n, 104, 28) + 0.25 * tone(n, 190, 40)
    rattle = bp(noise(n), 1700, 6500) * np.exp(-tt * 36) * 0.7
    place(mix, (thump * 1.0 + rattle).astype(np.float32), T_SLAM)
    place(mix, (thump * 0.35).astype(np.float32), T_SLAM + 0.09)      # ладонь прилипла, второй мягкий
    # смаз головой назад: свист воздуха
    n = int(0.55 * SR)
    tt = np.arange(n) / SR
    wh = bp(noise(n), 900, 7000) * np.sin(np.pi * tt / 0.55) ** 3 * 0.55
    place(mix, wh.astype(np.float32), T_WHIP0 - 0.12)
    # сумка: два удара сердца и тихий звон полосы света по пачкам
    for tc, g in ((2.18, 1.0), (2.62, 0.8)):
        n = int(0.4 * SR)
        hb = tone(n, 48, 14) + 0.4 * tone(n, 70, 18)
        place(mix, (hb * 0.8 * g).astype(np.float32), tc)
    n = int(0.9 * SR)
    tt = np.arange(n) / SR
    shim = (np.sin(2 * np.pi * 1760 * tt) + 0.5 * np.sin(2 * np.pi * 2637 * tt)) * np.sin(np.pi * tt / 0.9) ** 2 * 0.025
    place(mix, shim.astype(np.float32), 2.2)
    # рёв: удар низа на склейке, визг шин и вода из-под колеса
    n = int(1.3 * SR)
    tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (42 + 34 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 3.0)
    boom += onepole(noise(n), 280) * np.exp(-tt * 8) * 0.9
    place(mix, (boom * 1.0).astype(np.float32), T_CUT2)
    n = int(1.2 * SR)
    tt = np.arange(n) / SR
    hiss = bp(noise(n), 800, 6000) * np.minimum(tt / 0.05, 1) * np.exp(-tt * 2.0) * 1.0
    squeal = np.sin(2 * np.pi * (1180 + 140 * np.sin(2 * np.pi * 9 * tt)) * tt) * np.exp(-tt * 3.4) * 0.16
    place(mix, (hiss + squeal).astype(np.float32), T_GO + 0.04)
    # кран: «3d» — подъём из колеса, воздух нарастает; «flat» — смаз вверх и удар на склейке
    if kind == "flat":
        n = int(0.5 * SR)
        tt = np.arange(n) / SR
        place(mix, (bp(noise(n), 700, 8000) * np.sin(np.pi * tt / 0.5) ** 3 * 0.6).astype(np.float32), 3.92)
        n = int(1.0 * SR)
        tt = np.arange(n) / SR
        b2 = np.sin(2 * np.pi * (38 + 26 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 3.6)
        place(mix, (b2 * 0.75).astype(np.float32), 4.10)
        crane0 = 4.1
    else:
        n = int(1.7 * SR)
        tt = np.arange(n) / SR
        place(mix, (bp(noise(n), 500, 7000) * (np.minimum(tt / 1.1, 1) ** 2) * np.exp(-np.maximum(tt - 1.1, 0) * 4) * 0.42).astype(np.float32), 3.35)
        crane0 = 3.5
    # низкая нота под масштаб: ля и ми, вырастает на кране
    drone = np.sin(2 * np.pi * 55 * t) + 0.55 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110 * t)
    drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t)
    mix += (drone * env(N, [(0, 0.02), (T_WHIP1, 0.05), (T_CUT2, 0.06), (crane0, 0.1), (T_END, 0.24), (T_END + 1, 0.24)])).astype(np.float32) * 0.4
    mix *= env(N, [(0, 1), (T_END - 0.2, 1), (T_END + 0.05, 0.2)])
    mix = np.tanh(mix * 1.4) * 0.6
    st = np.stack([mix, np.roll(mix, 31)], 1)
    pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def loudnorm2(wav):
    """Два прохода loudnorm: на 5 секундах один проход не доходит до −14 LUFS."""
    import json
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    return ("loudnorm=I=-14:TP=-1.5:LRA=7:linear=true:measured_I={input_i}:measured_TP={input_tp}:"
            "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}").format(**m)


def build(kind, frames, out):
    work = tempfile.mkdtemp(prefix="ab5-post-")
    a_path, w_path = os.path.join(work, "caps.ass"), os.path.join(work, "sound.wav")
    ass(a_path, 4.2 if kind == "flat" else 3.9)
    audio(w_path, kind)
    if kind == "3d":    # кадры 66 % — увеличение, резкость и лёгкое зерно
        fps, size, extra = 24, "720:1280", "unsharp=5:5:0.5:5:5:0.0,noise=alls=5:allf=t,"
    else:               # у рисунка зерно уже в кадре (post в z5core.js)
        fps, size, extra = 30, "1080:1920", ""
    vf = f"scale={size}:flags=lanczos,{extra}ass={a_path}:fontsdir={FONTS}"
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", os.path.join(frames, "%04d.png"),
           "-i", w_path, "-vf", vf, "-af", loudnorm2(w_path), "-c:v", "libx264", "-crf", "18",
           "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(T_END),
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print("OK", out)


def side(a, b, out):
    font = os.path.join(FONTS, "Montserrat-700.ttf")     # жирный статический: у переменного drawtext берёт самый тонкий
    fc = ("[0:v]fps=30,scale=540:960:flags=lanczos,setsar=1,drawtext=fontfile=" + font +
          ":text='ОБЪЁМ':fontsize=34:fontcolor=white:borderw=3:x=24:y=24[l];"
          "[1:v]scale=540:960:flags=lanczos,setsar=1,drawtext=fontfile=" + font +
          ":text='РИСУНОК':fontsize=34:fontcolor=white:borderw=3:x=24:y=24[r];[l][r]hstack=inputs=2[v]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a, "-i", b, "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
           "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-t", str(T_END), "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print("OK", out)


if __name__ == "__main__":
    k = sys.argv[1]
    if k == "side":
        side(*sys.argv[2:5])
    else:
        build(k, sys.argv[2], sys.argv[3])
