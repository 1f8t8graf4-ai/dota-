"""Motion on the left, the cast edit on the right. All edit points use 30 fps."""

from track import *
from movie import get
import subprocess as sp
from papers import props
from hall import fly
import movie


def detail(i, key):
    u = ease(i, 1379, 1425) if key == "balance" else ease(i, 1137, 1186)
    if key == "balance":
        begin(
            [-0.9 + 1.23 * u, 7.86 - u * 2.35, 3.8 - 0.66 * u],
            [0, 0.12, 0.43 + 0.39 * u],
            51,
            roll=0.03 - 0.068 * u,
        )
    else:
        begin(
            [1.62 - 1.6 * u, 8.5 - u * 0.99, 3.7],
            [0.02, 0.08, 0.56 + 0.42 * u],
            51,
            roll=-0.067 + 0.091 * u,
        )
    draw(bank.table)
    put(key, 0, 0, -0.013)
    draw(pen, (2.634, 0.156, 2.4), ry(1.462))
    if key == "balance":
        draw(speaker, (-2.87, 0.002, 0.69), ry(0.32))
        if i >= 1387:
            penmark = Model()
            a = np.linspace(1.37, 1.45 + 6.46 * ease(i, 1387, 1412), 68)
            pipe(
                penmark,
                [
                    (1.49 * cos(t) - 0.016, 0.158, 1.00 + 0.408 * sin(t) + 0.027 * cos(t))
                    for t in a
                ],
                0.013,
                "922f2d",
                k=89,
                w=6,
            )
            draw(penmark)
    return caption(finish(9), words(i))


def frame(i):
    if i < 72:
        return window(i)
    if i < 155:
        return get("motion/Zavtra-Motion.mp4", i)
    if i < 226:
        return chase(i)
    if i < 363:
        return get("motion/Zavtra-Motion.mp4", i)
    if i < 417:
        u = ease(i, 363, 416)
        return caption(
            room(i, 2, [3.36 - u, 4.0, 2.37 + 0.53 * u], [0, 2.46, -5.51], 48),
            "ТЫ ВИЦЕ-ПРЕЗИДЕНТ|КРУПНОГО БАНКА.",
        )
    if i < 458:
        return get("motion/Zavtra-Motion.mp4", i)
    if i < 656:
        return office_cut(i)
    if 706 <= i < 757:
        # A macro angle for the nib: the loan number and the line stay on screen.
        t = ease(i, 706, 756)
        im = props(i)
        x = int(27 + 18 * t)
        view = im[228:1860, x : x + 918]
        return caption(cv2.resize(view, (W, H), interpolation=cv2.INTER_CUBIC), words(i))
    if i < 825:
        return movie.shot(i)
    if i < 899:
        return pitch(i)
    if i < 939:
        return movie.shot(i)
    if i < 1116:
        # Keep the crane continuous through the build. Change speed at the light cue.
        at = np.interp(
            i,
            [939, 960, 979, 1008, 1020, 1045, 1063, 1085, 1105, 1115],
            [935, 954, 983, 1004, 1013, 1044, 1060, 1079, 1108, 1115],
        )
        return caption(fly(at), words(i))
    if i < 1140:
        return movie.shot(i)
    if i < 1187:
        return detail(i, "fee")
    if i < 1226:
        u = ease(i, 1187, 1226)
        b = bar()
        begin([3.96 - 1.35 * u, 1.31, 7.13 - 0.68 * u], [0, 0.75, 0.17], 46)
        draw(b)
        actor(
            1,
            [0, 0, 0],
            Y=0.258 + 0.206 * u,
            pitch=0.19 - 0.23 * u,
            rest=True,
            gaze=(-0.03, -0.028 + 0.03 * u),
            smile=0.36 + 0.43 * u,
            brow=0.02,
            say=0.53 * pulse(i, 1196, 3.21) + 0.41 * pulse(i, 1204, 2.57),
        )
        return caption(finish(12), words(i))
    if i < 1267:
        return caption(props(1239 + (i - 1226) * 0.42), words(i))
    if i < 1311:
        u = ease(i, 1267, 1310)
        begin([1.21 - 0.864 * u, 6.11 - u, 2.14], [0, 0.1, 0.132], 53, roll=-0.058 + 0.12 * u)
        draw(bank.table)
        draw(cell, [0.062, 0.003, 0.021], ry(0.194))
        put("half", -3.68, -0.58, -0.06)
        draw(pen, (1.59, 0.16, 2.27), ry(1.34))
        return caption(finish(6), words(i))
    if i < 1379:
        return reaction(i)
    if i < 1426:
        return detail(i, "balance")
    if i < 1459:
        return reaction(i)
    if i < 1487:
        # Recall the original bundles on the stressed word. Remove old captions in the crop.
        src = bankplate(98 + i - 1459)
        img = cv2.resize(src[135:1273, 220:860], (W, H), interpolation=cv2.INTER_LINEAR)
        return caption(img, "ТОЛЬКО «ТРИСТА».|300 000 $")
    if 1580 <= i < 1635:
        from papers import dirt, warning, dump

        t = ease(i, 1580, 1634)
        begin(
            [0.969 - 1.11 * t, 1.56 - 0.24 * t, 4.44 - 0.26 * t],
            [0, 0.52, 0.094],
            50,
            roll=0.022 - 0.04 * t,
        )
        draw(bank.table)
        put("plan", 0, 0)
        draw(dirt)
        draw(warning, [0, 0.153, 0])
        draw(dump, [0, 0.153, 0])
        return caption(finish(12), words(i))
    if i < 1635:
        return movie.shot(i)
    if i < 1676:
        u = ease(i, 1635, 1676)
        return caption(room(i, 2, [-2.15 + 0.95 * u, 4.13, 1.31], [0, 3, -5.4], 47), words(i))
    return movie.shot(i)


bounds = [0, 327, 656, 939, 1187, 1487, 1800]


def part(k):
    lo, hi = bounds[k : k + 2]
    cmd = "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -maxrate 8300k -bufsize 10400k -profile:v high -level 4.1 -threads 5 -g 60".split()
    with sp.Popen(cmd + [str(cache / f"cast{k}.mp4")], stdin=sp.PIPE) as w:
        for i in range(lo, hi):
            if i % 60 == 0:
                print(i, flush=True)
            w.stdin.write(frame(i).tobytes())
        w.stdin.close()
        assert w.wait() == 0


def assemble():
    (cache / "cast.txt").write_text(
        "".join(
            f"file 'cast{k}.mp4'\nduration {(bounds[k+1]-bounds[k])/30:.9f}\n" for k in range(6)
        )
    )
    sp.run(
        "ffmpeg -y -v error -f concat -safe 0 -i cast.txt -i score3d.wav -af loudnorm=I=-14:TP=-1.6:LRA=7 -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart".split()
        + [here / "Zavtra-Cast.mp4"],
        cwd=cache,
        check=True,
    )


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        if arg == "finish":
            assemble()
        else:
            part(int(arg))
