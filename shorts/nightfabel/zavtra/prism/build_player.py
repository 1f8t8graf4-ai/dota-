"""Embed compiled TypeScript so the review copy works over file://."""

from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "Watch.tpl.html").read_text(encoding="utf-8")
script = (root / ".build/player.js").read_text(encoding="utf-8")
assert html.count("/* PLAYER */") == 1 and "</script" not in script.lower()
(root / "Watch.html").write_text(
    html.replace("/* PLAYER */", script.rstrip()), encoding="utf-8", newline="\n"
)
