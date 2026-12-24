from pathlib import Path
import sys, os, subprocess

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"]).resolve()
sys.path.insert(0, str(root.parent / "line"))
from room import *

sys.path.insert(0, str(root))

master = root.parent / "line" / "Zavtra-Receiver.mp4"


def proof(fn, ids, name, cols=4):
    a = [cv2.resize(fn(i), (270, 480), interpolation=cv2.INTER_AREA) for i in ids]
    cv2.imwrite(
        str(cache / (name + ".jpg")),
        np.vstack([np.hstack(a[i : i + cols]) for i in range(0, len(ids), cols)]),
        [1, 96],
    )


def encode(fn, lo, hi, name, sound=None):
    if sound is None:
        sound = ["-ss", str(lo / 30), "-i", str(master)]
    cmd = (
        "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i -".split()
        + sound
        + ["-t", str((hi - lo) / 30)]
        + "-map 0:v -map 1:a -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -maxrate 7600k -bufsize 9000k -profile:v high -level 4.1 -threads 2 -g 60 -c:a aac -b:a 192k -movflags +faststart".split()
        + [str(root / (name + ".mp4"))]
    )
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as w:
        for i in range(lo, hi):
            if i % 30 == 0:
                print(i, flush=True)
            w.stdin.write(fn(i).tobytes())
        w.stdin.close()
        assert not w.wait()
