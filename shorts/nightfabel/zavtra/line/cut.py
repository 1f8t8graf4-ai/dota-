"""One-minute editorial pass, locked to the original 30 fps dialogue track."""

from room import *
import host, parcel
from draw import Clip, start, out, setline, ivory, amber, captions

signal = Clip(base.parent / "signal" / "Zavtra-Signal.mp4")
drive = Clip(base.parent / "noir" / "Noir-Moscow.mp4")
talk = Clip(base / "Vadim-Quiet.mp4")
review = Path(os.environ["DUET"])


def opening(i):
    frame = cv2.cvtColor(F.knock(i, wide=True), cv2.COLOR_RGB2BGR)
    if i >= 57:
        frame = cv2.resize(
            d.optics.wipe(cv2.resize(frame, (720, 1280)), i), (1080, 1920)
        )
    return captions(i, frame)


def moscow(i):
    # A rear tracking shot continuing the same direction of travel.
    frame = drive.at(i - 260 + 148).copy()
    a = S(i, 259, 267) * (1 - S(i, 318, 328))
    setline(frame, "МОСКВА", 238, 107, ivory, a, 680, "display", 2)
    setline(frame, "2012", 328, 65, amber, a, 630, "display", 15)
    return frame


def misha(i):
    def presenter(t):
        v.c = v.C.c = d.g
        tr(48 - 30 * t, 28 - 76 * S(t, 0.49, 1), 0.83 + 0.08 * t)
        host.host(i - 825, S(i, 830, 868), S(i, 846, 883))
        back()

    start()
    return d.lounge(i, presenter)


def balance(i):
    # Cut on the tap. The last line of the bank statement fills the frame.
    u = S(i, 1321, 1367)
    start()
    d.table(True)
    tr(274, 457 - 48 * u, 0.91 + 0.19 * u, r=-7 + 5 * u)
    box(
        -325, -532, 650, 1080, linear(-320, 0, 320, 0, "492f30", "282438", "101c2c"), 17
    )
    for j in (0, 5):
        box(-308 + j, -512 + j, 616 - 2 * j, 1040 - 2 * j, "83634d", 14, 1)
    for j in (2, 1, 0):
        tr(7 * j, 6 * j, r=j * 1.1)
        box(-266, -372, 536, 757, "8d0d111b")
        box(
            -267,
            -379,
            534,
            750,
            (
                linear(-246, -300, 255, 262, "ffdda0", "f6dab7", "d6b89f", "998084")
                if not j
                else "b7997d"
            ),
        )
        back()
    ink = "3c2b36"
    text("МЕГАПОЛИС", -129, -302, 19, ink, 770, sp=1)
    text("МОСКВА    /    2012", 139, -302, 13, ink, 670, sp=0.7)
    line(-212, -262, 212, -262, ink, 1.3)
    text("ВЫПИСКА ПО СЧЁТУ", 0, -209, 25, ink, 700)
    for j in range(3):
        y = -169 + j * 31
        if j != 1:
            box(-214, y, 428, 29, "13152035")
        for x, w in [(-198, 71), (-83, 122), (116, 84)]:
            for n in range(0, w, 5):
                box(x + n, y + 10, 2.4, 6 + 3 * sin(n * 16 + j), "80503d3c")
    line(-213, -60, 213, -60, ink, 1.5)
    text("ОСТАТОК НА СЧЁТЕ", 0, -12, 18, ink, 680, sp=1.5)
    text("300 000 $", 0, 57, 51, "251e2d", 720, "Unbounded")
    line(-213, 107, 213, 107, ink, 1.2)
    k = S(i, 1328, 1347)
    if k:
        pts = [
            (-183 + j * k * 3.6, 92 + 2 * sin(0.041 * j * k) - j * 0.05 * k)
            for j in range(101)
        ]
        seg("b58e332b", 2.4, *pts)
    for j in range(3):
        box(-202, 162 + j * 14, 139 - j * 12, 2, "90604540")
    tr(112, 202, r=14)
    for r in (56, 51, 39):
        el(0, 0, r, r, "71334462", 1.8)
    text("МЕГАПОЛИС", 0, 0, 10, "45435a", 730)
    for j in range(27):
        el(44 * cos(j * 2 * pi / 27), 44 * sin(j * 2 * pi / 27), 1, 1, "80505c78")
    back()
    back()
    glow(34, 181, 505, 546, "ffaf53", 68)
    box(0, 0, 540, 960, grad(485, 940, "00081322", "920d1428", "e8111122"))
    frame = out()
    a = S(i, 1322, 1327) * (1 - S(i, 1361, 1366))
    setline(frame, "СЛЫШИШЬ?", 924, 63, ivory, a, 780)
    if i >= 1340:
        setline(frame, "«ВСЕГО».", 992, 81, amber, S(i, 1339, 1343) * a, 790)
    return frame


def shot(i):
    if i < 71:
        return opening(i)
    if 260 <= i < 328:
        return moscow(i)
    if 692 <= i < 799:
        start()
        return d.loan(i, True)
    if 825 <= i < 916:
        return misha(i)
    if 1251 <= i < 1323:
        return talk.at(i - 1251)
    if 1323 <= i < 1366:
        return balance(i)
    if 1472 <= i < 1551:
        return parcel.reveal(i)
    if 1551 <= i < 1635:
        return parcel.field(i)
    if 1635 <= i < 1720:
        return parcel.project(i)
    if 1720 <= i < 1800:
        return parcel.signature(i)
    return signal.at(i)


def test(ns, name):
    fs = []
    for i in ns:
        a = shot(i)
        fs.append(cv2.resize(a, (234, 416), interpolation=cv2.INTER_AREA))
    cv2.imwrite(
        str(review / (name + ".jpg")),
        np.vstack([np.hstack(fs[i : i + 5]) for i in range(0, len(fs), 5)]),
        [1, 95],
    )


def proof():
    test([6, 19, 50, 286, 750, 829, 843, 862, 882, 902], "cuts")
    test([1249, 1254, 1266, 1274, 1296, 1317, 1326, 1348, 1369, 1387], "dialogue")


def assemble():
    # Keep one frame per tick, including the music-only beat at VOODOO.
    enc = (
        "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -i".split()
        + [signal.path]
        + (
            "-map 0:v:0 -map 1:a:0 -c:a copy -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 16 -maxrate 2900k -bufsize 4700k -profile:v high -level 4.1 -threads 2 -g 60 -movflags +faststart".split()
        )
        + [str(base / "Zavtra-Quiet.mp4")]
    )
    with subprocess.Popen(enc, stdin=subprocess.PIPE) as w:
        for i in range(1800):
            if i % 90 == 0:
                print(i, flush=True)
            w.stdin.write(memoryview(shot(i)))
        w.stdin.close()
        if w.wait():
            raise RuntimeError("encode failed")


if __name__ == "__main__":
    if "proof" in sys.argv:
        proof()
    else:
        assemble()
