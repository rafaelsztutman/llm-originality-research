"""Shared helper: render an HTML file to a PNG with headless Chrome, then crop."""
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

CHROME = os.environ.get(
    "CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
)
MARGIN_PX = 56  # bottom margin after cropping, in device pixels (28 CSS px x 2)


def render(html_path, out_png, width=800, tall=3000):
    html_path = Path(html_path).resolve()
    out_png = Path(out_png).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.png"
        last = None
        for headless in ("--headless=new", "--headless"):
            cmd = [
                CHROME, headless, "--no-first-run", "--disable-gpu",
                "--hide-scrollbars", "--force-device-scale-factor=2",
                f"--window-size={width},{tall}",
                f"--screenshot={raw}", html_path.as_uri(),
            ]
            last = subprocess.run(cmd, capture_output=True, timeout=120)
            if raw.exists():
                break
        if not raw.exists():
            raise RuntimeError(f"Chrome gave no screenshot: {last.stderr[-500:]!r}")
        im = Image.open(raw).convert("RGB")
    # find last non-white row
    px = im.load()
    w, h = im.size
    bottom = 0
    for y in range(h - 1, -1, -1):
        if any(px[x, y] != (255, 255, 255) for x in range(0, w, 2)):
            bottom = y
            break
    im = im.crop((0, 0, w, min(h, bottom + 1 + MARGIN_PX)))
    out_png.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_png)
    return im.size
