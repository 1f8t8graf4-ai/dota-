"""The call ring opens on the face. The original sound includes the J-cut of the pen."""

from deal import *
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

pitch_clip = d.Clip(cache / "Pitch.mp4")
listening = d.Clip(cache / "Listen.mp4")


@lru_cache(1)
def pickup():
    import listen

    listen.trial3.init()
    return listen.frame(1251, False)


def frame(i):
    if i < 1044:
        return pitch_clip.at(i - 825)
    if i < 1246 or i >= 1366:
        return ledger(i)
    if i >= 1257:
        return listening.at(i - 1251)
    # Reveal follows the outgoing call's expanding line, centred on its avatar.
    a = ledger(i)
    b = listening.at(max(0, i - 1251))
    u = S(i, 1245, 1257)
    radius = 41 + 1230 * u * u
    dx, dy = 700, 985
    # Match the centre of the avatar to the eyes, settle before the words appear.
    k = 1 - S(i, 1248, 1254)
    if i < 1253:
        b = pickup()
    b = cv2.warpAffine(
        b,
        np.float32([[1, 0, 124 * k], [0, 1, 245 * k]]),
        (1080, 1920),
        borderMode=cv2.BORDER_REPLICATE,
    )
    mask = np.zeros(a.shape[:2], np.uint8)
    cv2.circle(mask, (dx, dy), round(radius), 255, -1, cv2.LINE_AA)
    cv2.circle(a, (dx, dy), round(radius), (218, 218, 188), 3, cv2.LINE_AA)
    mask = cv2.GaussianBlur(mask, (0, 0), 4.1)[:, :, None].astype("f") / 255
    return np.uint8(b * mask + a * (1 - mask))


def mix():
    sr = 48000
    y = subprocess.check_output(
        (
            "ffmpeg -v error -ss 27.5 -i".split()
            + [str(master)]
            + "-t 20.1 -ar 48000 -ac 2 -f f32le -".split()
        )
    )
    a = np.frombuffer(y, "f").reshape(-1, 2).copy()
    rng = np.random.default_rng(411)
    for t, dur, amp, lo, hi in [
        (29.06, 0.68, 0.019, 210, 1250),
        (30.21, 0.84, 0.025, 740, 5200),
        (33.79, 0.61, 0.009, 1220, 4320),
        (36.13, 0.62, 0.03, 425, 3800),
        (39.1, 1.05, 0.037, 2300, 6400),
        (45.49, 1.0, 0.026, 2090, 6400),
        (46.65, 0.53, 0.024, 2150, 6500),
    ]:
        n = int(sr * dur)
        u = np.linspace(0, 1, n)
        scratch = sosfilt(
            butter(2, [lo, hi], fs=sr, btype="bandpass", output="sos"),
            rng.normal(size=n),
        )
        q = round((t - 27.5) * sr)
        a[q : q + n] += (
            amp * scratch * np.sin(pi * u) ** 0.6 * (0.68 + 0.31 * np.cos(38 * u))
        )[:, None]
    a[-2400:] *= np.linspace(1, 0, 2400)[:, None]
    wavfile.write(cache / "sound.wav", sr, np.int16(np.clip(a, -1, 1) * 32766))


if __name__ == "__main__":
    if "preview" in sys.argv:
        proof(
            frame,
            [1043, 1044, 1059, 1064, 1245, 1248, 1250, 1253, 1255, 1258, 1365, 1366],
            "joins",
        )
    else:
        mix()
        encode(frame, 825, 1428, "Offer", ["-i", str(cache / "sound.wav")])
