"""Run from zavtra. Use a fresh DUET for a clean build or --reuse for the offline edit."""

from pathlib import Path
import os, subprocess, sys


def run(path, *args):
    subprocess.run([sys.executable, path, *map(str, args)], check=True)


if __name__ == "__main__":
    cache = Path(os.environ["DUET"])
    if "--reuse" not in sys.argv:
        for module in [
            "slip/mesh",
            "facet/takes",
            "rush/mirror",
            "finale/street",
            "finale/tower",
            "finale/luggage",
            "finale/bank",
            "finale/cash",
            "finale/pursuit",
        ]:
            run(module + ".py", *(["phone"] if module == "facet/takes" else []))
        run("finale/club.py", 774, 1169)
        for mod, segments in {
            "first": [(79, 99), (598, 774), (1170, 1487), (1487, 1746)],
            "calls": [(1800, 1911), (2010, 2216), (3319, 3492)],
            "road": [(2216, 2278), (3045, 3097), (3158, 3251)],
            "strangers": [(1911, 2010), (2278, 2397), (2873, 2934)],
            "rooms": [(2397, 2466), (2466, 2583)],
            "rain": [(2697, 2758), (2814, 2873), (2934, 2993)],
        }.items():
            for a, b in segments:
                run("finale/" + mod + ".py", a, b)
    import cut

    for j, (a, b) in enumerate([(0, 945), (945, 1800), (1800, 2697), (2697, 3600)]):
        cut.build(a, b, cache / f"seg{j}.mp4")
    run("finale/join.py")
    run("finale/sound.py")
    run("finale/verify.py", cut.dest, cache / "Zavtra-Full-FX.mp4")
