"""Сборка ролика из кадров Blender: увеличение до 720×1280, зерно, титры как у Династии,
плашка места и года, крупные цифры, звук (синтез: дождь, мотор, удар по стеклу,
пробуксовка, город, низкий гул и удары на склейках).

python3 post.py <папка кадров> <выход.mp4> [--fps 24]
Голоса нет: рассказчик — платно, только с «да» Андрея.
"""

import os, re, sys, math, subprocess, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "tools", "tt_demo_fonts"))
SR = 48000
T_END = 12.6

# Текст рассказчика по кускам (Династия: 1–3 слова, главное — жёлтым)
CAPS = [
    (0.05, 1.20, "— {МАКС!}"),
    (1.30, 1.85, "ЭТО ТВОЙ"),
    (1.85, 2.70, "{ЛУЧШИЙ ДРУГ.}"),
    (2.80, 3.45, "ЕГО ПОСЛЕДНИЕ"),
    (3.45, 4.35, "{ТРИСТА ТЫСЯЧ} ДОЛЛАРОВ"),
    (4.35, 5.00, "ЛЕЖАТ"),
    (5.00, 5.70, "У ТЕБЯ {ЗА СПИНОЙ.}"),
    (5.80, 6.40, "ТАК ПОЧЕМУ"),
    (6.40, 7.40, "ТЫ ЖМЁШЬ {НА ГАЗ?}"),
    (7.55, 8.90, "{МОСКВА.}"),
    (9.00, 9.80, "ДВЕ ТЫСЯЧИ"),
    (9.80, 10.70, "{ДВЕНАДЦАТЫЙ} ГОД."),
    (10.85, 11.30, "ТЕБЕ"),
    (11.30, 12.55, "{ДВАДЦАТЬ ДЕВЯТЬ…}"),
]
CUTS = [1.25, 2.75, 5.75, 6.35, 7.50, 10.80]


def ts(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def ass(path):
    yel = r"{\c&H2FD6FF&}"   # жёлтый (BGR)
    wht = r"{\c&HFFFFFF&}"
    lines = []
    for a, b, txt in CAPS:
        t = re.sub(r"\{(.*?)\}", lambda m_: yel + m_.group(1) + wht, txt)
        pop = r"{\fad(40,60)\t(0,90,\fscx108\fscy108)\t(90,180,\fscx100\fscy100)}"
        lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{pop}{t}")
    # плашка места и года, как у Династии: точка, место оранжевым, год
    hud = r"{\fad(200,0)\an7\pos(40,64)}{\c&H3A3AFF&}●  {\c&HFFFFFF&}{\c&H2F9BFF&}МОСКВА{\c&HFFFFFF&}  ·  "
    lines.append(f"Dialogue: 1,{ts(7.55)},{ts(T_END)},Hud,,0,0,0,,{hud}2012")
    # крупные цифры: белым с жёлтым, без «золота»
    lines.append(f"Dialogue: 1,{ts(3.45)},{ts(5.70)},Big,,0,0,0,,"
                 r"{\an8\pos(360,170)\fad(120,150)\t(0,160,\fscx104\fscy104)\t(160,300,\fscx100\fscy100)}"
                 r"$300{\c&H2FD6FF&} 000")
    lines.append(f"Dialogue: 1,{ts(11.30)},{ts(T_END)},Big,,0,0,0,,"
                 r"{\an9\pos(680,150)\fad(120,0)\fs150}{\c&H2FD6FF&}29")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4.2,2.2,2,40,40,430,1
Style: Hud,Montserrat,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,1.5,0,1,2.4,1.2,7,30,30,30,1
Style: Big,Montserrat,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,5.5,3,8,30,30,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(lines) + "\n")


# ---------------------------------------------------------------- звук
rng = np.random.default_rng(29)


def noise(n):
    return rng.standard_normal(n).astype(np.float32)


def onepole(x, fc, hp=False):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    # быстрый фильтр через lfilter-подобную рекурсию на numpy блоками
    out = _iir(x, a)
    return x - out if hp else out


def _iir(x, a):
    from itertools import accumulate
    b = 1 - a
    y = np.empty_like(x)
    s = 0.0
    xs = (x * b).tolist()
    for i, v in enumerate(xs):
        s = v + a * s
        y[i] = s
    return y


def bp(x, lo, hi):
    return onepole(onepole(x, hi), lo, hp=True)


def env(n, pts):
    """Огибающая по точкам (время, уровень) в секундах."""
    t = np.arange(n) / SR
    tt = [p[0] for p in pts]
    vv = [p[1] for p in pts]
    return np.interp(t, tt, vv).astype(np.float32)


def place(dst, src, t, gain=1.0):
    i = int(t * SR)
    j = min(len(dst), i + len(src))
    if i < len(dst):
        dst[i:j] += src[: j - i] * gain


def audio(path):
    N = int(T_END * SR) + SR // 2
    t = np.arange(N) / SR
    mix = np.zeros(N, np.float32)
    inside = env(N, [(0, 1), (1.24, 1), (1.25, 0), (2.74, 0), (2.75, 1), (5.74, 1), (5.75, 0), (10.79, 0),
                     (10.8, 0.6), (T_END + 0.5, 0.6)])
    # дождь: снаружи — широкий шелест, внутри — глухой стук по крыше
    r = noise(N)
    rain_out = bp(r, 600, 7000) * 0.11
    drops = (rng.random(N) < 0.0009).astype(np.float32) * rng.uniform(0.3, 1.0, N).astype(np.float32)
    drops = onepole(drops, 2500) * 6.0
    rain_in = onepole(r, 900) * 0.16 + onepole(drops, 400) * 1.2
    mix += rain_out * (1 - inside) + rain_in * inside
    # город: далёкий гул машин
    hum = onepole(onepole(noise(N), 180), 180) * 1.4
    mix += hum * env(N, [(0, 0.35), (7.4, 0.35), (7.6, 0.7), (10.8, 0.6), (T_END + 0.5, 0.4)])
    # мотор: холостые, газ на 5,65, уход вдаль
    rpm = env(N, [(0, 800), (5.6, 800), (5.95, 3600), (6.6, 4200), (8.0, 5200), (T_END + 0.5, 3000)])
    f0 = rpm / 60 * 2
    ph = np.cumsum(f0 / SR) * 2 * np.pi
    eng = (np.sin(ph) + 0.6 * np.sin(2 * ph + 0.3) + 0.35 * np.sin(3 * ph + 1.1) + 0.2 * np.sin(4 * ph))
    eng = np.tanh(eng * env(N, [(0, 0.8), (5.6, 0.8), (6.0, 2.2), (T_END + 0.5, 2.0)])) * 0.22
    eng_lvl = env(N, [(0, 0.55), (1.25, 0.55), (1.26, 0.25), (2.74, 0.25), (2.75, 0.5), (5.6, 0.5), (5.8, 1.0),
                      (6.35, 1.0), (7.0, 0.55), (7.5, 0.18), (10.79, 0.12), (10.8, 0.45), (T_END + 0.5, 0.45)])
    mix += onepole(eng, 1800) * eng_lvl
    # удар ладонью по стеклу на 0,20 с
    n = int(0.35 * SR)
    tt = np.arange(n) / SR
    thump = (np.sin(2 * np.pi * 62 * tt) * np.exp(-tt * 22) + 0.5 * np.sin(2 * np.pi * 110 * tt) * np.exp(-tt * 30))
    rattle = bp(noise(n), 1800, 6000) * np.exp(-tt * 40) * 0.6
    place(mix, (thump * 0.9 + rattle).astype(np.float32), 0.20)
    place(mix, (thump * 0.5).astype(np.float32), 0.95)
    # пробуксовка на мокром: шипение воды и визг
    n = int(1.1 * SR)
    tt = np.arange(n) / SR
    hiss = bp(noise(n), 900, 5000) * np.minimum(tt / 0.08, 1) * np.exp(-tt * 2.2) * 0.9
    squeal = np.sin(2 * np.pi * (1150 + 120 * np.sin(2 * np.pi * 7 * tt)) * tt) * np.exp(-tt * 3.0) * 0.18
    place(mix, (hiss + squeal).astype(np.float32), 5.9)
    # низкий гул-музыка: ля и ми, растёт к «Москве»
    drone = (np.sin(2 * np.pi * 55 * t) + 0.55 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110 * t))
    drone *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.18 * t)
    mix += (drone * env(N, [(0, 0.03), (2.75, 0.06), (7.4, 0.12), (7.5, 0.22), (10.8, 0.16), (T_END + 0.5, 0.2)])
            ).astype(np.float32) * 0.35
    # подъём перед «Москвой» и удар на склейке
    n = int(1.6 * SR)
    tt = np.arange(n) / SR
    riser = bp(noise(n), 400, 6000) * (tt / 1.6) ** 2 * 0.35
    place(mix, riser.astype(np.float32), 5.9)
    for tc, g in ((7.5, 1.0), (10.8, 0.6)):
        n = int(1.2 * SR)
        tt = np.arange(n) / SR
        boom = np.sin(2 * np.pi * (45 + 30 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 3.2)
        boom += onepole(noise(n), 300) * np.exp(-tt * 9) * 0.8
        place(mix, (boom * 0.9 * g).astype(np.float32), tc)
    # свист на склейках
    for tc in CUTS:
        n = int(0.4 * SR)
        tt = np.arange(n) / SR
        w = bp(noise(n), 1500, 8000) * np.sin(np.pi * tt / 0.4) ** 2 * 0.25
        place(mix, w.astype(np.float32), tc - 0.22)
    mix = np.tanh(mix * 1.4) * 0.6
    st = np.stack([mix, np.roll(mix, 37)], 1)
    pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    frames, out = sys.argv[1], sys.argv[2]
    fps = 24
    work = tempfile.mkdtemp(prefix="volume-post-")      # титры и звук — во временной папке, не рядом с роликом
    a_path = os.path.join(work, "caps.ass")
    w_path = os.path.join(work, "sound.wav")
    ass(a_path)
    audio(w_path)
    vf = (f"scale=720:1280:flags=lanczos,unsharp=5:5:0.55:5:5:0.0,"
          f"noise=alls=7:allf=t,vignette=PI/5.2,"
          f"ass={a_path}:fontsdir={FONTS}")
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", os.path.join(frames, "%04d.png"),
           "-i", w_path, "-vf", vf, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-c:v", "libx264", "-crf", "17",
           "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print("OK", out)


if __name__ == "__main__":
    main()
