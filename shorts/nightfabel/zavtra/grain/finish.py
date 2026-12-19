"""Join the new shot on IDR boundaries. Preserve the exact old audio and city."""

from pathlib import Path
import cv2, os, sys, subprocess as sp
import av
import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent / "slip"))
import cut

cache = cut.cache
old = root.parent / "slip/Zavtra-Slip.mp4"
out = root / "Zavtra-Grain.mp4"
part = cache / "grain-reel.mp4"


def timed(i):
    if i < 63 or i >= 169:
        key = "mirror" if i < 63 else "avenue"
        if (cache / f"{key}{i}.jpg").is_file():
            return cut.frame(i)
        # A fresh checkout only has the graded original. Keep its captions.
        cap = cv2.VideoCapture(str(old))
        try:
            cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, frame = cap.read()
            if not ok or frame.shape != (1920, 1080, 3):
                raise ValueError(f"Could not recover boundary frame {i}")
            return frame
        finally:
            cap.release()
    im = cv2.imread(str(cache / f"grain{i}.jpg"))
    if im is None or im.shape != (1920, 1080, 3):
        raise ValueError(i)
    for a, strength in [(63, 27), (105, 10), (169, 17)]:
        if abs(i - a + 0.5) < 3:
            k = round(strength * np.exp(-0.51 * (i - a + 0.5) ** 2))
            im = cv2.blur(im, (2 * k + 1, 3))
    im = cv2.convertScaleAbs(im * cut.light, alpha=1.061, beta=-2)
    cut.beat(im, i)
    return im


def encode():
    # The insert overlaps two extra GOPs. Keep the four adjoining frames as shot.
    cmd = "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -an -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset fast -crf 16 -maxrate 13M -bufsize 18M -profile:v high -level 4.1 -g 30".split()
    with sp.Popen(cmd + [part], stdin=sp.PIPE) as w:
        for i in range(60, 170):
            w.stdin.write(timed(i).tobytes())
        w.stdin.close()
        if w.wait():
            raise RuntimeError("encode failed")


def splice():
    with av.open(str(old)) as source, av.open(str(part)) as reel, av.open(
        str(out), "w", options={"movflags": "+faststart", "video_track_timescale": "15360"}
    ) as dst:
        base = source.streams.video[0]
        rep = reel.streams.video[0]
        assert base.codec_context.extradata == rep.codec_context.extradata
        assert base.time_base == rep.time_base
        tick = round(1 / base.time_base / 30)
        mapping = {st.index: dst.add_stream(template=st) for st in source.streams}
        video = mapping[base.index]
        ins = [p for p in reel.demux(rep) if p.dts is not None]
        assert len(ins) == 110
        k = 0
        for pkt in source.demux():
            if pkt.dts is None:
                continue
            if pkt.stream.index == base.index:
                if k in (60, 170):
                    assert pkt.is_keyframe and pkt.pts == k * tick
                if 60 <= k < 170:
                    pkt = ins[k - 60]
                    pkt.dts += 60 * tick
                    pkt.pts += 60 * tick
                pkt.stream = video
                k += 1
            else:
                pkt.stream = mapping[pkt.stream.index]
            dst.mux(pkt)
        assert k == 300


if __name__ == "__main__":
    encode()
    splice()
