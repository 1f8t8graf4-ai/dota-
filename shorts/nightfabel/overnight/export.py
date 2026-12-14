"""Export the cabin geometry to an interchange directory for blend.py."""

from cabin import *
import sys

dest = pathlib.Path(sys.argv[1])
dest.mkdir(exist_ok=True, parents=True)
atlas().save(dest / "atlas.png")
for name, model in [
    ("Bench", cabin()),
    ("Bag", bag()),
    ("Handle", handles("front")),
    ("RearHandle", handles("back")),
    ("Phone", mobile()),
]:
    v, i = model.arrays()
    np.savez(dest / (name + ".npz"), v=v, i=i)
