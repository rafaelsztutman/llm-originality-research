"""Render the two HTML diagrams in figures/diagrams/ to PNGs in figures/.

Run from the repo root:  python figures/make_diagrams.py
Needs Chrome (set CHROME to override the macOS default) and Pillow.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_util import render  # noqa: E402

for name in ("fig-01-study-map", "fig-02-how-original-is-scored"):
    size = render(HERE / "diagrams" / f"{name}.html", HERE / f"{name}.png")
    print(name, size)
