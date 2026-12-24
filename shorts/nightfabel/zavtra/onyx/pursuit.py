"""Use the same hair, features, and key light for the runner; keep the A2 ground contact."""

from sets import *
import players
import ride
from players import model, SH

g = Stage(
    SH.replace(
        "pix=vec4(c,1.);",
        "if(K==11) c+=vec3(.31,.17,.086)*(.45+.55*abs(n.y))+.23*rim*gold; pix=vec4(c,1.);",
    ),
    180,
    ms=4,
)
g.store("runner", model(False))


def scalp(yaw, pitch):
    g.look(0, [0, 1.27, 7, 0, 1.27, 0, 45, 0], 0)
    g.scene.clear(0, 0, 0, 0)
    g.p["mouth"].value = 0.17
    g.p["blink"].value = 0.03
    g.draw("runner", pose(ry=yaw, rx=pitch))
    g.c.copy_framebuffer(g.f, g.scene)
    z = (
        np.frombuffer(g.f.read(components=4, alignment=1), np.uint8)
        .reshape((320, 180, 4))[::-1]
        .copy()
    )
    a = ride.skia.Image.fromarray(z, colorType=ride.skia.ColorType.kRGBA_8888_ColorType)
    ride.v.c.drawImageRect(
        a,
        ride.skia.Rect.MakeXYWH(-46, -80, 92, 163),
        ride.skia.SamplingOptions(ride.skia.FilterMode.kLinear),
    )


ride.scalp = scalp


def step(i):
    frame = ride.run.frame(i + 76)[:, :, ::-1].copy()
    k = 1.0 + 0.38 * (1.0 - S(i, 0, 29)) + 0.08 * S(i, 65, 99)
    return cv2.warpAffine(
        frame,
        A([[k, 0, (1 - k) * 392], [0, k, (1 - k) * 672]]),
        (W, H),
        flags=cv2.INTER_CUBIC,
    )


output("run", 100, step)
