"""Repaint only four shots at their original frame numbers. Preserve the AAC stream."""

from stage import *
import friend, host
import subprocess as sp

spans = [
    (0, 71, friend.knock),
    (159, 260, friend.chase),
    (825, 904, host.offer),
    (1254, 1366, friend.answer),
]
paint = {i: fn for a, b, fn in spans for i in range(a, b)}
targets = [here / "Zavtra-Ink.mp4", here / "Zavtra-Ink-phone.mp4"]
nbytes = 1080 * 1920 * 3 // 2


def frame(i):
    im = cv2.cvtColor(paint[i](i), cv2.COLOR_RGB2BGR)
    if (
        i >= 57
        and i < 71
        or i < 260
        and (159 <= i <= 166 or i >= 249)
        or 825 <= i < 835
        or 898 <= i <= 903
        or 1254 <= i < 1258
    ):
        # Keep the transition already used on the other side of the edit, at its own resolution.
        small = cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA)
        if i < 71:
            out = optics.wipe(small, i)
        elif i >= 1254:
            out = optics.soften(small, 0.7 * sin(pi * (i - 1250) / 8))
        else:
            out = optics.effects(small, i)
        im = cv2.resize(out, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    if 825 <= i < 866:
        words.setline(
            im,
            "МИША ВУДУ",
            694 - 77 * S(i, 851, 862),
            56,
            words.ivory,
            words.ramp(i, 825, 862),
            580,
            "marker",
            4,
        )
        return im
    if 866 <= i < 904:
        fade = words.ramp(i, 865, 902)
        for k, line in enumerate(["ЕГО УЖЕ ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ."]):
            words.setline(
                im,
                line,
                996 + 53 * k - 74 * S(i, 866, 884),
                61,
                words.ivory,
                fade,
                770,
                "text",
                1,
            )
        return im
    return words.captions(i, words.cue(i, im))


def read_patches():
    # Keep one range per file so changes to a gesture can be checked in isolation.
    for a, b, fn in spans:
        yield a, b, cache / f"take-{fn.__name__}.yuv"


def render(names=()):
    for a, b, p in read_patches():
        if names and paint[a].__name__ not in names:
            continue
        command = (
            "ffmpeg -v error -y -f rawvideo -pixel_format bgr24 -video_size 1080x1920 -framerate 30 -i - -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -f rawvideo -threads 1".split()
            + [str(p)]
        )
        with sp.Popen(command, stdin=sp.PIPE) as job:
            for i in range(a, b):
                im = frame(i)
                job.stdin.write(memoryview(im))
                if i % 20 == 0 or i in [a, b - 1]:
                    proof(i, im)
                    print(i, flush=True)
        assert not job.returncode and p.stat().st_size == nbytes * (b - a)


def edit():
    # Original frames stay in YUV with no intervening RGB conversion or resizing.
    reader = (
        "ffmpeg -v error -threads 2 -i".split()
        + [str(source)]
        + "-an -pix_fmt yuv420p -f rawvideo -threads 1 -".split()
    )
    output = (
        "ffmpeg -v error -y -f rawvideo -pixel_format yuv420p -video_size 1080x1920 -framerate 30 -i - -i".split()
        + [str(source)]
        + (
            "-map 0:v:0 -map 1:a:0 -c:a copy -c:v libx264 -threads 3 -preset fast -crf 17 -maxrate 3860k -bufsize 5850k -g 60 -pix_fmt yuv420p -profile:v high -level 4.1 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart -metadata"
        ).split()
        + ["title=Завтра · Вадим · NightFabel", str(targets[0])]
    )
    takes = {a: (b, p) for a, b, p in read_patches()}
    with (
        sp.Popen(reader, stdout=sp.PIPE) as old,
        sp.Popen(output, stdin=sp.PIPE) as new,
    ):
        for i in range(1800):
            pixels = old.stdout.read(nbytes)
            assert len(pixels) == nbytes
            if i in takes:
                b, p = takes[i]
                shot = p.open("rb")
            if i in paint:
                pixels = shot.read(nbytes)
                assert len(pixels) == nbytes
                if i + 1 == b:
                    shot.close()
            new.stdin.write(pixels)
            if i % 150 == 0:
                print("edit", i, flush=True)
        assert not old.stdout.read(1)
    assert old.returncode == new.returncode == 0


if __name__ == "__main__":
    if len(sys.argv) == 1:
        render()
        edit()
    elif sys.argv[1] == "edit":
        edit()
    elif sys.argv[1] == "draw":
        render(sys.argv[2:])
    else:
        for n in sys.argv[1:]:
            proof(int(n), frame(int(n)))
